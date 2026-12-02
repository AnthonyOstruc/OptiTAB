from __future__ import annotations

from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from curriculum.models import Matiere, Notion, Theme
from suivis.models import ResultatQuizChapitre
from users.models import GainXP
from users.views.progression_views import _bilan_quiz_chapitre

URL = "/api/users/me/quiz-resultats/"


class QuizChapitreXPTests(TestCase):
    """Chaque chapitre a 3 quiz de 5 questions et une épreuve de synthèse. XP (users/xp.py) :
    2 par bonne réponse de plus que la meilleure note du quiz (toutes au premier passage),
    +5 au premier sans-faute ; refaire un quiz sans progresser ne rapporte rien."""

    def setUp(self):
        self.client_api = APIClient()
        User = get_user_model()
        self.eleve = User.objects.create_user(
            email="eleve-quiz@example.com", first_name="Lina", last_name="Test",
            password="test-password", is_active=True, role="student",
        )
        self.client_api.force_authenticate(user=self.eleve)
        matiere = Matiere.objects.create(titre="Mathématiques")
        theme = Theme.objects.create(matiere=matiere, titre="Analyse")
        self.notion = Notion.objects.create(theme=theme, titre="Fonction exponentielle")
        self.autre = Notion.objects.create(theme=theme, titre="Fonction logarithme")

    def envoyer(self, notion, bonnes, total=5, quiz=1):
        corps = {"notion": notion.id, "bonnes": bonnes, "total": total, "parties": []}
        if quiz is not None:
            corps["quiz"] = quiz
        return self.client_api.post(URL, corps, format="json", HTTP_ACCEPT="application/json")

    def xp(self):
        self.eleve.refresh_from_db(fields=["xp"])
        return self.eleve.xp

    def test_premier_passage_rapporte_deux_xp_par_bonne_reponse(self):
        r = self.envoyer(self.notion, 4)
        self.assertEqual(r.status_code, 200, r.content)
        data = r.json()["data"]
        self.assertTrue(data["premier"])
        self.assertEqual(data["quiz"], 1)
        self.assertEqual(data["xp_gagnes"], 8)
        self.assertEqual(data["note"], 16.0)
        self.assertEqual(self.xp(), 8)
        self.assertEqual(data["xp"], 8)
        self.assertTrue(GainXP.objects.filter(user=self.eleve, raison="quiz", xp=8).exists())

    def test_sans_faute_ajoute_un_bonus(self):
        data = self.envoyer(self.notion, 5).json()["data"]
        self.assertEqual(data["xp_gagnes"], 2 * 5 + 5)
        self.assertEqual(data["note"], 20.0)

    def test_chaque_quiz_du_chapitre_a_son_premier_passage(self):
        self.envoyer(self.notion, 3, quiz=1)
        d2 = self.envoyer(self.notion, 4, quiz=2).json()["data"]
        d3 = self.envoyer(self.notion, 5, quiz=3).json()["data"]
        self.assertTrue(d2["premier"] and d3["premier"])
        # 29 XP de travail dans la journée : objectif du jour atteint, +5
        self.assertTrue(d3["objectif_atteint"])
        self.assertEqual(self.xp(), 6 + 8 + 15 + 5)

    def test_exercice_complet_numero_4(self):
        data = self.envoyer(self.notion, 8, total=8, quiz=4).json()["data"]
        self.assertTrue(data["premier"])
        self.assertEqual(data["quiz"], 4)
        self.assertEqual(data["xp_gagnes"], 2 * 8 + 5)

    def test_second_passage_seuls_les_progres_rapportent(self):
        self.envoyer(self.notion, 3, quiz=2)
        data = self.envoyer(self.notion, 3, quiz=2).json()["data"]
        self.assertFalse(data["premier"])
        self.assertEqual(data["xp_gagnes"], 0)
        data = self.envoyer(self.notion, 5, quiz=2).json()["data"]
        self.assertTrue(data["progres"])
        self.assertEqual(data["xp_gagnes"], 2 * 2 + 5)
        self.assertEqual(self.xp(), 6 + 9)
        self.assertEqual(ResultatQuizChapitre.objects.filter(user=self.eleve, notion=self.notion, numero=2).count(), 3)

    def test_sans_numero_compte_comme_quiz_1(self):
        data = self.envoyer(self.notion, 2, quiz=None).json()["data"]
        self.assertEqual(data["quiz"], 1)
        self.assertEqual(ResultatQuizChapitre.objects.get().numero, 1)

    def test_chaque_chapitre_a_ses_quiz(self):
        self.envoyer(self.notion, 5, quiz=1)
        data = self.envoyer(self.autre, 1, quiz=1).json()["data"]
        self.assertTrue(data["premier"])
        self.assertEqual(self.xp(), 15 + 2)

    def test_aucune_bonne_reponse_aucun_xp(self):
        data = self.envoyer(self.notion, 0).json()["data"]
        self.assertEqual(data["xp_gagnes"], 0)
        self.assertEqual(self.xp(), 0)

    def test_numero_de_quiz_invalide_refuse(self):
        for numero in (0, 5, -1):
            r = self.envoyer(self.notion, 3, quiz=numero)
            self.assertEqual(r.status_code, 400)
        self.assertEqual(self.xp(), 0)
        self.assertFalse(ResultatQuizChapitre.objects.exists())

    def test_resultat_trop_grand_refuse(self):
        r = self.envoyer(self.notion, 90, total=90)
        self.assertEqual(r.status_code, 400)
        self.assertEqual(self.xp(), 0)
        self.assertFalse(ResultatQuizChapitre.objects.exists())

    def test_chapitre_inactif_refuse(self):
        self.notion.est_actif = False
        self.notion.save(update_fields=["est_actif"])
        r = self.envoyer(self.notion, 3)
        self.assertEqual(r.status_code, 404)
        self.assertEqual(self.xp(), 0)


class BilanQuizChapitreTests(TestCase):
    def test_moyennes_et_parties_a_revoir(self):
        quizs = {
            1: {"derniere": 12.0, "meilleure": 16.0, "essais": 2, "quand": "2026-12-01T10:00:00", "a_revoir": ["Limites"]},
            3: {"derniere": 20.0, "meilleure": 20.0, "essais": 1, "quand": "2026-12-02T09:00:00", "a_revoir": []},
        }
        b = _bilan_quiz_chapitre(quizs)
        self.assertEqual(b["derniere"], 16.0)
        self.assertEqual(b["meilleure"], 18.0)
        self.assertEqual(b["essais"], 3)
        self.assertEqual(b["faits"], [1, 3])
        self.assertEqual(b["quand"], "2026-12-02T09:00:00")
        self.assertEqual(b["a_revoir"], ["Limites"])
        self.assertEqual(set(b["par_quiz"]), {"1", "3"})

    def test_moyenne_arrondie_au_dixieme(self):
        quizs = {n: {"derniere": v, "meilleure": v, "essais": 1, "quand": "x", "a_revoir": []}
                 for n, v in ((1, 12.0), (2, 16.0), (3, 20.0))}
        self.assertEqual(_bilan_quiz_chapitre(quizs)["derniere"], 16.0)
        quizs[3]["derniere"] = 17.0
        self.assertEqual(_bilan_quiz_chapitre(quizs)["derniere"], 15.0)
        quizs[2]["derniere"] = 16.4
        self.assertEqual(_bilan_quiz_chapitre(quizs)["derniere"], 15.1)
