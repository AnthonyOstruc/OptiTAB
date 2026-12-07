"""Reçu OptiTAB d'un cours particulier : PDF, page du site, liste du professeur."""
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from subscriptions import recu_cours
from subscriptions.models import CoursParticulier, EleveParticulier, LessonPayment
from users.models import Professeur

RECU = '/api/subscriptions/lesson-payment/recu/'
CARTE = {'latest_charge': {'payment_method_details': {'card': {'brand': 'visa', 'last4': '4242'}}}}
LEGAL_JS = Path(__file__).resolve().parents[3] / 'frontend' / 'src' / 'config' / 'legalInfo.js'


class RecuCoursTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.prof = get_user_model().objects.create_user(
            email='prof@example.com', password='x', first_name='Ana', last_name='Prof')
        Professeur.objects.create(user=cls.prof)
        eleve = EleveParticulier.objects.create(professeur=cls.prof, nom='Léa Martin', email='parent@example.com',
                                                tarif_horaire=Decimal('30'))
        debut = timezone.make_aware(datetime(2026, 12, 5, 14, 0))
        cls.cours = CoursParticulier.objects.create(
            professeur=cls.prof, eleve=eleve, debut=debut, duree_minutes=90, montant=Decimal('45'),
            code='code-essai', statut='paye', paye_le=timezone.now())
        cls.a_regler = CoursParticulier.objects.create(
            professeur=cls.prof, eleve=eleve, debut=debut, duree_minutes=60, montant=Decimal('30'), code='code-2')
        cls.paye = LessonPayment.objects.create(
            amount=Decimal('45.00'), label=cls.cours.libelle, payer_name='Léa Martin',
            payer_email='parent@example.com', stripe_session_id='cs_paye', stripe_payment_intent_id='pi_paye',
            status='paid', paid_at=timezone.make_aware(datetime(2026, 12, 7, 14, 13)), cours=cls.cours)
        cls.en_attente = LessonPayment.objects.create(
            amount=Decimal('30.00'), payer_name='Léa Martin', payer_email='parent@example.com',
            stripe_session_id='cs_attente', cours=cls.a_regler)

    def setUp(self):
        cache.clear()
        self.client = APIClient(HTTP_ACCEPT='application/json')

    def _get(self, url):
        with patch('subscriptions.stripe_client.stripe.PaymentIntent.retrieve', return_value=CARTE) as lire:
            return self.client.get(url), lire

    def test_numero_et_nom_de_fichier(self):
        numero = recu_cours.numero_recu(self.paye)
        self.assertEqual(numero, f'OPT-2026-{self.paye.pk:05d}')
        self.assertEqual(recu_cours.nom_fichier(self.paye), f'Recu-OptiTAB-{numero}.pdf')

    def test_page_du_recu(self):
        reponse, _ = self._get(f'{RECU}{recu_cours.jeton_recu(self.paye)}/')
        self.assertEqual(reponse.status_code, 200)
        recu = reponse.json()['recu']
        self.assertEqual(recu['montant'], '45,00 €')
        self.assertEqual(recu['paye_le'], '7 décembre 2026 à 14 h 13')
        self.assertEqual(recu['details'], ['Samedi 5 décembre 2026, de 14 h 00 à 15 h 30 (1 h 30)', 'En ligne (visio)'])
        self.assertEqual(recu['professeur'], 'Ana Prof')
        self.assertEqual(recu['moyen'], 'Carte Visa •••• 4242')
        self.assertFalse(recu['rembourse'])
        self.assertNotIn('emetteur', recu)

    def test_pdf_a_telecharger(self):
        reponse, lire = self._get(f'{RECU}{recu_cours.jeton_recu(self.paye)}/pdf/')
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse['Content-Type'], 'application/pdf')
        self.assertIn(f'attachment; filename="Recu-OptiTAB-OPT-2026-{self.paye.pk:05d}.pdf"',
                      reponse['Content-Disposition'])
        self.assertTrue(reponse.content.startswith(b'%PDF'))
        lire.assert_called_once_with('pi_paye', expand=['latest_charge'])
        # La carte est gardée en cache : un second téléchargement ne réinterroge pas Stripe.
        _, relire = self._get(f'{RECU}{recu_cours.jeton_recu(self.paye)}/pdf/')
        relire.assert_not_called()

    def test_logo_illisible_le_pdf_sort_quand_meme(self):
        """Ex. : logo resté pointeur Git LFS sur le serveur en ligne."""
        import tempfile
        with tempfile.TemporaryDirectory() as dossier:
            pointeur = Path(dossier) / 'logo.png'
            pointeur.write_text('version https://git-lfs.github.com/spec/v1\noid sha256:abc\nsize 1\n')
            with patch.object(recu_cours, '_LOGO', pointeur), self.assertLogs('subscriptions.recu_cours', 'WARNING'):
                contenu = recu_cours.pdf_recu(self.paye, carte='Carte Visa •••• 4242')
        self.assertTrue(contenu.startswith(b'%PDF'))

    def test_jeton_faux_ou_versement_non_paye_refuses(self):
        jeton = recu_cours.jeton_recu(self.paye)
        autre = jeton.split(':')[0] + ':' + 'x' * 20
        for mauvais in (autre, str(self.paye.pk), recu_cours.jeton_recu(self.en_attente), 'n-importe-quoi'):
            for suite in ('', 'pdf/'):
                reponse, _ = self._get(f'{RECU}{mauvais}/{suite}')
                self.assertEqual(reponse.status_code, 404, (mauvais, suite))

    def test_recu_d_un_versement_rembourse(self):
        LessonPayment.objects.filter(pk=self.paye.pk).update(status='refunded')
        reponse, _ = self._get(f'{RECU}{recu_cours.jeton_recu(self.paye)}/')
        self.assertTrue(reponse.json()['recu']['rembourse'])
        reponse, _ = self._get(f'{RECU}{recu_cours.jeton_recu(self.paye)}/pdf/')
        self.assertEqual(reponse.status_code, 200)

    def test_versement_libre_sans_cours(self):
        libre = LessonPayment.objects.create(
            amount=Decimal('25.00'), label='Cours du lundi 7 décembre 2026 à 18 h 30 — contrôle', payer_name='Hugo',
            payer_email='hugo@example.com', stripe_session_id='cs_libre', status='paid', paid_at=timezone.now())
        reponse, lire = self._get(f'{RECU}{recu_cours.jeton_recu(libre)}/')
        recu = reponse.json()['recu']
        self.assertEqual(recu['details'], ['Cours du lundi 7 décembre 2026 à 18 h 30 — contrôle'])
        self.assertEqual(recu['professeur'], '')
        self.assertEqual(recu['moyen'], 'Carte bancaire')  # pas de paiement Stripe connu
        lire.assert_not_called()

    def test_liste_du_professeur_donne_le_lien_du_recu(self):
        self.client.force_authenticate(self.prof)
        cours = {c['id']: c for c in self.client.get('/api/subscriptions/prof/cours-particuliers/').json()['cours']}
        self.assertEqual(cours[self.cours.pk]['recu'], recu_cours.jeton_recu(self.paye))
        self.assertIsNone(cours[self.a_regler.pk]['recu'])

    def test_emetteur_identique_aux_pages_legales(self):
        """Le reçu et les mentions légales du site disent la même chose."""
        if not LEGAL_JS.exists():
            self.skipTest('frontend absent')
        source = LEGAL_JS.read_text(encoding='utf-8')

        def valeur(cle):
            return re.search(rf"\b{cle}:\s*'([^']*)'", source).group(1)

        em = recu_cours.EMETTEUR
        self.assertEqual(em['raison_sociale'], valeur('raisonSociale'))
        self.assertEqual(em['adresse'], valeur('adresse'))
        self.assertEqual(em['tva'], valeur('tva'))
        self.assertEqual(em['email'], valeur('email'))
        self.assertEqual(em['site'], valeur('site'))
        self.assertEqual(em['marque'], valeur('marque'))
        self.assertTrue(valeur('siren').startswith(em['siren']))
