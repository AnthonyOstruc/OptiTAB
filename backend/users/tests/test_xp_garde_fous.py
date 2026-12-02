"""Garde-fous des XP (relecture du 2026-12-02) : les quiz sont corrigés dans le
navigateur, donc le serveur borne ce qu'il accepte pour qu'un envoi trafiqué ne
rapporte jamais plus d'XP qu'un passage honnête."""
from __future__ import annotations

from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from curriculum.models import Matiere, MatiereContexte, Notion, Theme
from pays.models import Niveau, Pays
from quiz.models import Quiz
from suivis.models import ResultatQuizChapitre
from users.models import GainXP

URL_QUIZ_CHAPITRE = "/api/users/me/quiz-resultats/"
URL_ANCIEN_QUIZ = "/api/suivis/quiz/"


class GardeFousQuizTests(TestCase):
    def setUp(self):
        pays = Pays.objects.create(nom="France", code_iso="FRA")
        self.terminale = Niveau.objects.create(nom="Terminale", pays=pays)
        premiere = Niveau.objects.create(nom="Première", pays=pays)
        maths = Matiere.objects.create(titre="Mathématiques")
        theme_tle = Theme.objects.create(
            matiere=maths, titre="Analyse", contexte=MatiereContexte.objects.create(matiere=maths, niveau=self.terminale),
        )
        theme_1re = Theme.objects.create(
            matiere=maths, titre="Analyse", contexte=MatiereContexte.objects.create(matiere=maths, niveau=premiere),
        )
        self.notion = Notion.objects.create(theme=theme_tle, titre="Fonction exponentielle")
        self.autre_classe = Notion.objects.create(theme=theme_1re, titre="Dérivation")
        self.eleve = get_user_model().objects.create_user(
            email="eleve-garde-fous@example.com", first_name="Lina", last_name="Test",
            password="test-password", is_active=True, role="student", niveau_pays=self.terminale,
        )
        self.api = APIClient(HTTP_ACCEPT="application/json")
        self.api.force_authenticate(user=self.eleve)

    def envoyer(self, notion, bonnes, total, quiz=1):
        return self.api.post(
            URL_QUIZ_CHAPITRE, {"notion": notion.id, "quiz": quiz, "bonnes": bonnes, "total": total, "parties": []},
            format="json",
        )

    def xp(self):
        self.eleve.refresh_from_db(fields=["xp"])
        return self.eleve.xp

    def test_quiz_de_plus_de_5_questions_refuse(self):
        r = self.envoyer(self.notion, 6, 6, quiz=1)
        self.assertEqual(r.status_code, 400)
        self.assertFalse(ResultatQuizChapitre.objects.exists())
        self.assertEqual(self.xp(), 0)

    def test_epreuve_jusqu_a_10_questions(self):
        r = self.envoyer(self.notion, 10, 10, quiz=4)
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["data"]["xp_gagnes"], 2 * 10 + 5)
        self.assertEqual(self.envoyer(self.notion, 11, 11, quiz=4).status_code, 400)

    def test_maximum_par_chapitre_egal_au_passage_honnete(self):
        for numero in (1, 2, 3):
            self.envoyer(self.notion, 5, 5, quiz=numero)
            self.envoyer(self.notion, 5, 5, quiz=numero)  # rejouer ne rapporte rien
        self.envoyer(self.notion, 10, 10, quiz=4)
        # 3 quiz × (10 + 5) + épreuve (20 + 5), plus le bonus de l'objectif du jour
        self.assertEqual(self.xp(), 3 * 15 + 25 + 5)

    def test_chapitre_d_une_autre_classe_note_gardee_sans_xp(self):
        r = self.envoyer(self.autre_classe, 5, 5)
        self.assertEqual(r.status_code, 200, r.content)
        data = r.json()["data"]
        self.assertEqual(data["xp_gagnes"], 0)
        self.assertEqual(data["note"], 20.0)
        self.assertTrue(ResultatQuizChapitre.objects.filter(notion=self.autre_classe).exists())
        self.assertEqual(self.xp(), 0)
        self.assertFalse(GainXP.objects.exists())

    def test_ancien_quiz_de_16_questions_ne_bloque_pas_les_xp(self):
        ResultatQuizChapitre.objects.create(
            user=self.eleve, notion=self.notion, numero=1, bonnes=16, total=16, note=Decimal("20.0"), parties=[],
        )
        data = self.envoyer(self.notion, 5, 5).json()["data"]
        self.assertFalse(data["premier"])
        self.assertEqual(data["xp_gagnes"], 2 * 5 + 5)


class AncienQuizTests(TestCase):
    """Route /api/suivis/quiz/ (anciens quiz) : score ramené au nombre réel de questions."""

    def setUp(self):
        maths = Matiere.objects.create(titre="Mathématiques")
        notion = Notion.objects.create(theme=Theme.objects.create(matiere=maths, titre="Analyse"), titre="Suites")
        self.quiz = Quiz.objects.create(
            notion=notion, titre="Quiz suites", contenu="-", difficulty="hard",
            questions_data=[{"q": 1}, {"q": 2}, {"q": 3}],
        )
        self.eleve = get_user_model().objects.create_user(
            email="eleve-ancien-quiz@example.com", first_name="Lina", last_name="Test",
            password="test-password", is_active=True, role="student",
        )
        self.api = APIClient(HTTP_ACCEPT="application/json")
        self.api.force_authenticate(user=self.eleve)

    def envoyer(self, score, total):
        return self.api.post(
            URL_ANCIEN_QUIZ, {"quiz": self.quiz.id, "score": score, "total_points": total, "temps_total_seconde": 60},
            format="json",
        )

    def test_score_trafique_ramene_au_nombre_de_questions(self):
        r = self.envoyer(1_000_000, 1_000_000)
        self.assertEqual(r.status_code, 201, r.content)
        self.eleve.refresh_from_db(fields=["xp"])
        # difficile : 3 XP par bonne réponse × 3 questions + 3 de bonus sans faute
        self.assertEqual(self.eleve.xp, 3 * 3 + 3)
        self.assertEqual(GainXP.objects.filter(user=self.eleve, raison="quiz").count(), 1)

    def test_deuxieme_tentative_sans_xp(self):
        self.envoyer(3, 3)
        self.envoyer(3, 3)
        self.eleve.refresh_from_db(fields=["xp"])
        self.assertEqual(self.eleve.xp, 12)
