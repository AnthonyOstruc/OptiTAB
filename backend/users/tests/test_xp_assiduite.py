"""XP, objectif du jour, série, niveaux et badges (users/xp.py, consigne du 2026-12-02)."""
from __future__ import annotations

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from curriculum.models import Exercice, Matiere, Notion, Theme
from suivis.models import SuiviExercice
from users import xp as X
from users.models import GainXP, UserNotification
from users.views.progression_views import build_progression

STATUS = "/api/suivis/status/"
QUIZ = "/api/users/me/quiz-resultats/"
JEU = "/api/users/me/update-xp/"
CONNEXION = "/api/users/me/daily-login/"


class Base(TestCase):
    def setUp(self):
        User = get_user_model()
        self.eleve = User.objects.create_user(
            email="eleve-xp@example.com", first_name="Lina", last_name="Test",
            password="test-password", is_active=True, role="student",
        )
        self.api = APIClient(HTTP_ACCEPT="application/json")
        self.api.force_authenticate(user=self.eleve)
        matiere = Matiere.objects.create(titre="Mathématiques")
        theme = Theme.objects.create(matiere=matiere, titre="Analyse")
        self.notion = Notion.objects.create(theme=theme, titre="Suites")
        self.exos = [
            Exercice.objects.create(notion=self.notion, titre=f"Exercice {i}", question="?", reponse_correcte="!")
            for i in range(15)
        ]

    def xp(self):
        self.eleve.refresh_from_db(fields=["xp"])
        return self.eleve.xp

    def marquer(self, exo, compris=True):
        corps = {"exercice": exo.id, "reponse_donnee": "acquired" if compris else "not_acquired",
                 "est_correct": compris, "points_obtenus": 1 if compris else 0, "temps_seconde": 0}
        existant = SuiviExercice.objects.filter(user=self.eleve, exercice=exo).first()
        if existant:
            return self.api.patch(f"{STATUS}{existant.id}/", corps, format="json")
        return self.api.post(STATUS, corps, format="json")

    def quiz(self, bonnes, total=5, numero=1):
        return self.api.post(QUIZ, {"notion": self.notion.id, "bonnes": bonnes, "total": total, "quiz": numero,
                                    "parties": []}, format="json").json()["data"]


class NiveauxTests(TestCase):
    def test_paliers_et_noms(self):
        self.assertEqual((X.niveau(0)["numero"], X.niveau(0)["nom"]), (0, "Débutant"))
        self.assertEqual((X.niveau(40)["numero"], X.niveau(40)["nom"]), (2, "Apprenti"))
        self.assertEqual((X.niveau(39)["numero"]), 1)
        self.assertEqual((X.niveau(250)["numero"], X.niveau(250)["nom"]), (5, "Confirmé"))
        self.assertEqual((X.niveau(1000)["numero"], X.niveau(1000)["nom"]), (10, "Avancé"))
        self.assertEqual(X.niveau(2250)["nom"], "Expert")
        self.assertEqual(X.niveau(4000)["nom"], "Maître")
        n = X.niveau(60)  # niveau 2 : de 40 à 90 XP
        self.assertEqual((n["xp_debut"], n["xp_suivant"], n["xp_restants"], n["progression"]), (40, 90, 30, 40))


class SerieTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(email="s@example.com", first_name="S", last_name="T", password="x")
        self.j = timezone.localdate()

    def jours(self, *ecarts):
        return {self.j - timedelta(days=e) for e in ecarts}

    def s(self, *ecarts):
        return X.serie(self.user, jours=self.jours(*ecarts), jusqu_a=self.j)

    def test_jours_consecutifs(self):
        self.assertEqual(self.s(0, 1, 2)["serie"], 3)

    def test_aujourd_hui_pas_encore_fait_ne_casse_pas(self):
        self.assertEqual(self.s(1, 2, 3)["serie"], 3)

    def test_un_jour_manque_pardonne_par_le_joker(self):
        r = self.s(0, 1, 3, 4)  # jour -2 manqué
        self.assertEqual(r["serie"], 4)
        self.assertFalse(r["joker_disponible"])

    def test_deux_jours_manques_de_suite_arretent(self):
        self.assertEqual(self.s(0, 1, 4, 5)["serie"], 2)

    def test_un_seul_joker_par_semaine(self):
        # manqués : -5 (pardonné) puis -2, trois jours plus tard → la série repart de -1
        r = self.s(0, 1, 3, 4, 6, 7)
        self.assertEqual((r["serie"], r["meilleure_serie"]), (2, 4))

    def test_joker_de_nouveau_apres_sept_jours(self):
        jours = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10]  # manqué : -8, il y a plus de 7 jours
        r = self.s(*jours)
        self.assertEqual(r["serie"], 10)
        self.assertTrue(r["joker_disponible"])

    def test_meilleure_serie(self):
        r = self.s(0, 10, 11, 12, 13, 14)
        self.assertEqual((r["serie"], r["meilleure_serie"]), (1, 5))

    def test_aucun_jour(self):
        self.assertEqual(X.serie(self.user, jours=set())["serie"], 0)


class ObjectifEtPlafondsTests(Base):
    def test_cle_unique(self):
        X.ajouter_xp(self.eleve, "exercice", 2, cle="exercice:1:compris")
        g = X.ajouter_xp(self.eleve, "exercice", 2, cle="exercice:1:compris")
        self.assertEqual(g["xp_gagnes"], 0)
        self.assertEqual(self.xp(), 2)

    def test_objectif_du_jour_une_seule_fois(self):
        g = X.ajouter_xp(self.eleve, "quiz", 15)
        self.assertFalse(g["objectif_atteint"])
        g = X.ajouter_xp(self.eleve, "quiz", 6)
        self.assertTrue(g["objectif_atteint"])
        self.assertEqual(g["bonus_objectif"], X.BONUS_OBJECTIF)
        g = X.ajouter_xp(self.eleve, "quiz", 10)
        self.assertFalse(g["objectif_atteint"])
        self.assertEqual(self.xp(), 15 + 6 + 5 + 10)
        self.assertEqual(GainXP.objects.filter(user=self.eleve, raison="objectif").count(), 1)
        self.assertTrue(UserNotification.objects.filter(user=self.eleve, title="Objectif du jour atteint").exists())

    def test_bilan_de_la_semaine(self):
        X.ajouter_xp(self.eleve, "quiz", 21)
        b = X.bilan_assiduite(self.eleve)
        self.assertEqual(b["objectif"], 20)
        self.assertEqual(b["xp_jour"], 21)
        self.assertTrue(b["objectif_atteint"])
        self.assertEqual(b["serie"], 1)
        self.assertEqual(len(b["semaine"]), 7)
        self.assertEqual(sum(1 for j in b["semaine"] if j["aujourd_hui"]), 1)
        self.assertEqual(b["jours_atteints_semaine"], 1)
        self.assertEqual(b["xp_semaine"], 26)
        self.assertEqual(b["niveau"]["numero"], 1)

    def test_passage_de_niveau_notifie(self):
        X.ajouter_xp(self.eleve, "quiz", 12)
        self.assertTrue(UserNotification.objects.filter(user=self.eleve, type="level_up").exists())


class ExercicesTests(Base):
    def test_compris_rapporte_deux_xp_une_seule_fois(self):
        r = self.marquer(self.exos[0])
        self.assertEqual(r.status_code, 201, r.content)
        self.assertEqual(r.json()["xp_gagne"], 2)
        # le décocher puis le recocher ne redonne rien
        SuiviExercice.objects.filter(user=self.eleve).delete()
        self.assertEqual(self.marquer(self.exos[0]).json()["xp_gagne"], 0)
        self.assertEqual(self.xp(), 2)

    def test_a_revoir_ne_rapporte_rien(self):
        r = self.marquer(self.exos[0], compris=False)
        self.assertEqual(r.json()["xp_gagne"], 0)
        self.assertEqual(self.xp(), 0)

    def test_erreur_reprise_le_meme_jour_sans_bonus(self):
        self.marquer(self.exos[0], compris=False)
        r = self.marquer(self.exos[0])
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["xp_gagne"], 2)

    def test_erreur_reprise_un_autre_jour_bonus(self):
        self.marquer(self.exos[0], compris=False)
        SuiviExercice.objects.filter(user=self.eleve).update(date_modification=timezone.now() - timedelta(days=2))
        r = self.marquer(self.exos[0])
        self.assertEqual(r.json()["xp_gagne"], X.EXERCICE_COMPRIS + X.EXERCICE_CORRIGE)

    def test_plafond_et_objectif(self):
        gains = [self.marquer(e).json() for e in self.exos[:12]]
        self.assertEqual(sum(g["xp_gagne"] for g in gains), X.PLAFOND_EXERCICES_JOUR)
        self.assertEqual(gains[9]["xp_gagne"], 2)
        self.assertTrue(gains[9]["objectif_atteint"])
        self.assertEqual(gains[10]["xp_gagne"], 0)
        self.assertEqual(self.xp(), X.PLAFOND_EXERCICES_JOUR + X.BONUS_OBJECTIF)


class QuizEtBadgesTests(Base):
    def test_progres_seulement(self):
        self.assertEqual(self.quiz(3)["xp_gagnes"], 6)
        d = self.quiz(3)
        self.assertEqual((d["xp_gagnes"], d["progres"]), (0, False))
        d = self.quiz(5)
        self.assertEqual(d["xp_gagnes"], 2 * 2 + X.QUIZ_XP_SANS_FAUTE)
        self.assertTrue(d["progres"])
        self.assertEqual(self.quiz(5)["xp_gagnes"], 0)

    def test_epreuve_maitrisee_donne_un_badge_une_fois(self):
        d = self.quiz(6, total=8, numero=4)  # 15/20
        self.assertEqual(d["badge"]["titre"], "Chapitre maîtrisé")
        self.assertIsNone(self.quiz(7, total=8, numero=4)["badge"])
        self.assertEqual(X.bilan_assiduite(self.eleve)["chapitres_maitrises"], 1)

    def test_epreuve_insuffisante_pas_de_badge(self):
        self.assertIsNone(self.quiz(5, total=8, numero=4)["badge"])  # 12,5/20

    def test_badges_de_serie(self):
        j = timezone.localdate()
        for e in range(7):
            GainXP.objects.create(user=self.eleve, raison="objectif", xp=5, jour=j - timedelta(days=e), cle=f"objectif:{e}")
        titres = [b["titre"] for b in X.bilan_assiduite(self.eleve)["badges"]]
        self.assertEqual(titres, ["Série de 3 jours", "Série de 7 jours"])


class FaillesTests(Base):
    def test_le_site_ne_choisit_plus_le_nombre_d_xp(self):
        r = self.api.post(JEU, {"xp_delta": 100000, "reason": "math_run"}, format="json")
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(self.xp(), X.JEUX["math_run"])

    def test_raison_inconnue_refusee(self):
        r = self.api.post(JEU, {"xp_delta": 50, "reason": "cadeau"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = self.api.post(JEU, {"xp_delta": -50, "reason": "unknown"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(self.xp(), 0)

    def test_plafond_des_jeux(self):
        for _ in range(15):
            self.api.post(JEU, {"xp_delta": 1, "reason": "math_run"}, format="json")
        self.assertEqual(self.xp(), X.PLAFOND_JEUX_JOUR)

    def test_se_connecter_ne_rapporte_plus_d_xp(self):
        r = self.api.post(CONNEXION, format="json")
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["data"]["xp_awarded"], 0)
        self.assertEqual(r.json()["data"]["streak_count"], 1)
        self.assertEqual(self.xp(), 0)


class ProgressionTests(Base):
    def test_progression_contient_l_assiduite(self):
        self.marquer(self.exos[0])
        a = build_progression(self.eleve)["assiduite"]
        self.assertEqual(a["xp_jour"], 2)
        self.assertEqual(a["objectif"], X.OBJECTIF_JOUR)
        self.assertIn("niveau", a)
        r = self.api.get("/api/users/me/progression/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["data"]["assiduite"]["xp_jour"], 2)
