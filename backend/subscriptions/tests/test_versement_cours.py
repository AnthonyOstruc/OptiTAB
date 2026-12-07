"""Versement pour un cours particulier (/paiement).

Le retour du client et le webhook peuvent arriver dans n'importe quel ordre :
le payeur et l'administration doivent recevoir chacun UN courriel, quel que
soit celui des deux qui confirme le paiement.
"""
from datetime import date, timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from subscriptions.lesson_payment_views import handle_lesson_payment_completed
from subscriptions.models import LessonPayment

ADMIN = 'admin@example.com'
VUES = 'subscriptions.lesson_payment_views'
# Carte lue chez Stripe pour le reçu OptiTAB (le reçu Stripe, en anglais, n'est plus demandé).
INTENTION = {'id': 'pi_essai', 'latest_charge': {'payment_method_details': {'card': {'brand': 'visa', 'last4': '4242'}}}}


def _session_payee(session_id='cs_essai'):
    return {
        'id': session_id,
        'payment_status': 'paid',
        'payment_intent': 'pi_essai',
        'customer_details': {'email': 'autre@example.com', 'name': 'Titulaire Carte'},
    }


@override_settings(ADMIN_NOTIFICATION_EMAIL=ADMIN)
class CreationSessionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.jour = date.today() + timedelta(days=3)

    def _donnees(self, **autres):
        donnees = {'amount': '25', 'payer_name': 'Léa Martin', 'email': 'parent@example.com',
                   'date_cours': self.jour.isoformat(), 'heure_cours': '14:00', 'label': '1 h 30'}
        donnees.update(autres)
        return donnees

    def _creer(self, **autres):
        faux = SimpleNamespace(id='cs_nouveau', url='https://checkout.stripe.com/c/pay/cs_nouveau')
        with patch(f'{VUES}.stripe.checkout.Session.create', return_value=faux) as creer:
            reponse = self.client.post('/api/subscriptions/lesson-payment/create-session/',
                                       self._donnees(**autres), format='json')
        return reponse, creer

    def test_champs_obligatoires_refuses_avant_stripe(self):
        for champ, message in (('payer_name', "nom de l'élève"), ('email', 'adresse e-mail'),
                               ('date_cours', 'date du cours'), ('heure_cours', "l'heure du cours")):
            reponse, creer = self._creer(**{champ: ''})
            self.assertEqual(reponse.status_code, 400, champ)
            self.assertIn(message, reponse.json()['error'], champ)
            creer.assert_not_called()

    def test_valeurs_aberrantes_refusees(self):
        for champs in ({'email': 'pas-une-adresse'}, {'heure_cours': '25:00'},
                       {'date_cours': (date.today() + timedelta(days=800)).isoformat()}):
            reponse, creer = self._creer(**champs)
            self.assertEqual(reponse.status_code, 400, champs)
            creer.assert_not_called()

    def test_libelle_avec_date_et_heure_et_adresse_transmise(self):
        reponse, creer = self._creer()
        self.assertEqual(reponse.status_code, 200)
        versement = LessonPayment.objects.get()
        self.assertTrue(versement.label.startswith('Cours du '))
        self.assertIn(f' {self.jour.year} à 14 h 00 — 1 h 30', versement.label)
        self.assertEqual(versement.payer_name, 'Léa Martin')
        self.assertEqual(versement.payer_email, 'parent@example.com')
        arguments = creer.call_args.kwargs
        self.assertEqual(arguments['customer_email'], 'parent@example.com')
        self.assertTrue(arguments['cancel_url'].endswith('/paiement?annule=1'))
        self.assertEqual(arguments['line_items'][0]['price_data']['unit_amount'], 2500)
        self.assertEqual(arguments['line_items'][0]['price_data']['product_data']['description'], versement.label)

    def test_premier_du_mois(self):
        from subscriptions.lesson_payment_views import _parse_cours
        libelle, erreur = _parse_cours('2026-12-01', '9:05')
        self.assertIsNone(erreur)
        self.assertEqual(libelle, 'Cours du mardi 1er décembre 2026 à 9 h 05')


@override_settings(ADMIN_NOTIFICATION_EMAIL=ADMIN)
class ConfirmationTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.versement = LessonPayment.objects.create(
            amount=Decimal('25.00'), label='Cours du lundi 7 décembre 2026 à 14 h 00',
            payer_name='Léa Martin', payer_email='parent@example.com', stripe_session_id='cs_essai')

    def _retour_client(self):
        with patch(f'{VUES}.stripe.checkout.Session.retrieve', return_value=_session_payee()), \
                patch(f'{VUES}.stripe.PaymentIntent.retrieve', return_value=INTENTION), \
                patch(f'{VUES}.stripe.PaymentIntent.modify') as recu_stripe:
            reponse = self.client.get('/api/subscriptions/lesson-payment/status/', {'session_id': 'cs_essai'})
        return reponse, recu_stripe

    def _destinataires(self):
        return sorted(m.to[0] for m in mail.outbox)

    def test_retour_client_puis_webhook_un_courriel_chacun(self):
        from subscriptions.recu_cours import jeton_recu, numero_recu
        reponse, recu_stripe = self._retour_client()
        self.assertTrue(reponse.json()['paid'])
        # Plus de reçu Stripe en anglais : seul le reçu OptiTAB part.
        recu_stripe.assert_not_called()
        self.assertEqual(self._destinataires(), [ADMIN, 'parent@example.com'])
        self.versement.refresh_from_db()
        self.assertEqual(reponse.json()['recu'], jeton_recu(self.versement))

        handle_lesson_payment_completed(_session_payee())
        self.assertEqual(len(mail.outbox), 2)

        client = next(m for m in mail.outbox if m.to == ['parent@example.com'])
        self.assertIn('Votre paiement OptiTAB est bien reçu', client.subject)
        self.assertIn('25,00 €', client.body)
        self.assertIn('Cours du lundi 7 décembre 2026 à 14 h 00', client.body)
        self.assertIn('Léa Martin', client.body)
        self.assertIn('Votre reçu est joint à ce courriel.', client.body)
        self.assertIn(f'Reçu n° : {numero_recu(self.versement)}', client.body)
        self.assertIn(f'/paiement/recu/{jeton_recu(self.versement)}', client.body)
        (nom, contenu, type_mime), = client.attachments
        self.assertEqual(nom, f'Recu-OptiTAB-{numero_recu(self.versement)}.pdf')
        self.assertEqual(type_mime, 'application/pdf')
        self.assertTrue(contenu.startswith(b'%PDF'))
        admin = next(m for m in mail.outbox if m.to == [ADMIN])
        self.assertIn('Versement reçu (cours particulier) : 25,00 €', admin.subject)
        self.assertIn('Élève : Léa Martin', admin.body)
        self.assertFalse(admin.attachments)

    def test_webhook_puis_retour_client_un_courriel_chacun(self):
        # Stripe injoignable pour lire la carte : le reçu part quand même
        # (« Carte bancaire » au lieu de « Carte Visa •••• 4242 »).
        from subscriptions.stripe_client import stripe_error
        with patch(f'{VUES}.stripe.PaymentIntent.retrieve', side_effect=stripe_error.StripeError('panne')):
            handle_lesson_payment_completed(_session_payee())
        self.assertEqual(self._destinataires(), [ADMIN, 'parent@example.com'])
        client = next(m for m in mail.outbox if m.to == ['parent@example.com'])
        self.assertEqual(len(client.attachments), 1)
        reponse, _ = self._retour_client()
        self.assertTrue(reponse.json()['paid'])
        self.assertEqual(len(mail.outbox), 2)

    def test_pdf_rate_le_courriel_part_quand_meme(self):
        with patch('subscriptions.recu_cours.pdf_recu', side_effect=RuntimeError('police absente')), \
                self.assertLogs('subscriptions.lesson_payment_views', 'ERROR'):
            self._retour_client()
        client = next(m for m in mail.outbox if m.to == ['parent@example.com'])
        self.assertFalse(client.attachments)
        self.assertNotIn('joint à ce courriel', client.body)
        self.assertIn('/paiement/recu/', client.body)

    def test_adresse_saisie_sur_notre_page_gardee(self):
        self._retour_client()
        self.versement.refresh_from_db()
        self.assertEqual(self.versement.status, 'paid')
        self.assertEqual(self.versement.payer_email, 'parent@example.com')
        self.assertEqual(self.versement.payer_name, 'Léa Martin')
        self.assertEqual(self.versement.stripe_payment_intent_id, 'pi_essai')

    def test_mark_paid_ne_confirme_qu_une_fois_meme_sur_un_objet_perime(self):
        perime = LessonPayment.objects.get(pk=self.versement.pk)
        self.assertTrue(self.versement.mark_paid(payment_intent_id='pi_essai'))
        self.assertFalse(perime.mark_paid(payment_intent_id='pi_essai'))
