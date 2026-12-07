"""Cours particuliers déclarés par le professeur, réglés via /paiement/<code>."""
from datetime import date, timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from subscriptions.handlers import _appliquer_remboursement
from subscriptions.lesson_payment_views import handle_lesson_payment_completed
from subscriptions.models import CoursParticulier, EleveParticulier, LessonPayment
from users.models import Professeur

ADMIN = 'admin@example.com'
VUES = 'subscriptions.lesson_payment_views'
PROF = '/api/subscriptions/prof/'


@override_settings(ADMIN_NOTIFICATION_EMAIL=ADMIN)
class CoursParticuliersTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.prof = User.objects.create_user(email='prof@example.com', password='x', first_name='Ana', last_name='Prof')
        Professeur.objects.create(user=cls.prof)
        cls.autre_prof = User.objects.create_user(email='prof2@example.com', password='x', first_name='Bob', last_name='Prof')
        Professeur.objects.create(user=cls.autre_prof)
        cls.simple = User.objects.create_user(email='eleve@example.com', password='x', first_name='Eli', last_name='Simple')

    def setUp(self):
        cache.clear()
        self.client = APIClient(HTTP_ACCEPT='application/json')
        self.client.force_authenticate(self.prof)
        self.jour = date.today() - timedelta(days=1)

    # ------------------------------------------------------------ outils
    def _eleve(self, **autres):
        donnees = {'nom': 'Léa Martin', 'email': 'parent@example.com', 'tarif_horaire': '30'}
        donnees.update(autres)
        return self.client.post(f'{PROF}eleves-particuliers/', donnees, format='json')

    def _declarer(self, eleve_id, **autres):
        donnees = {'eleve_id': eleve_id, 'date': self.jour.isoformat(), 'heure': '14:00', 'duree_minutes': 90,
                   'bilan': 'Chapitres : fonctions affines.\nÀ travailler : le signe.'}
        donnees.update(autres)
        return self.client.post(f'{PROF}cours-particuliers/', donnees, format='json')

    def _cours(self, **autres):
        eleve_id = self._eleve().json()['eleve']['id']
        reponse = self._declarer(eleve_id, **autres)
        self.assertEqual(reponse.status_code, 201, reponse.content)
        return CoursParticulier.objects.get(pk=reponse.json()['cours']['id'])

    def _payer(self, code):
        faux = SimpleNamespace(id='cs_cours', url='https://checkout.stripe.com/c/pay/cs_cours')
        anonyme = APIClient(HTTP_ACCEPT='application/json')
        with patch(f'{VUES}.stripe.checkout.Session.create', return_value=faux) as creer:
            reponse = anonyme.post(f'/api/subscriptions/lesson-payment/cours/{code}/payer/', {}, format='json')
        return reponse, creer

    # ------------------------------------------------------------ accès
    def test_reserve_aux_professeurs(self):
        self.client.force_authenticate(self.simple)
        self.assertEqual(self.client.get(f'{PROF}cours-particuliers/').status_code, 403)
        self.assertEqual(self._eleve().status_code, 403)
        self.client.force_authenticate(None)
        self.assertIn(self.client.get(f'{PROF}eleves-particuliers/').status_code, (401, 403))

    def test_chaque_professeur_ne_voit_que_les_siens(self):
        cours = self._cours()
        self.client.force_authenticate(self.autre_prof)
        self.assertEqual(self.client.get(f'{PROF}cours-particuliers/').json()['cours'], [])
        self.assertEqual(self.client.get(f'{PROF}eleves-particuliers/').json()['eleves'], [])
        self.assertEqual(self.client.post(f'{PROF}cours-particuliers/{cours.id}/annuler/').status_code, 409)
        self.assertEqual(self._declarer(cours.eleve_id).status_code, 400)

    # ------------------------------------------------------------ carnet
    def test_carnet_validation(self):
        self.assertIn('nom', self._eleve(nom='').json()['error'])
        self.assertIn('e-mail du payeur', self._eleve(email='').json()['error'])
        self.assertIn('invalide', self._eleve(email='pas-une-adresse').json()['error'])
        self.assertIn('tarif', self._eleve(tarif_horaire='0').json()['error'])
        self.assertEqual(EleveParticulier.objects.count(), 0)

    def test_modifier_un_eleve(self):
        cours = self._cours()  # 1 h 30 à 30 € = 45 €
        url = f'{PROF}eleves-particuliers/{cours.eleve_id}/'
        reponse = self.client.patch(url, {'nom': 'Léa Martin-Durand', 'email': 'nouveau@example.com',
                                          'tarif_horaire': '35,50'}, format='json')
        self.assertEqual(reponse.status_code, 200, reponse.content)
        eleve = reponse.json()['eleve']
        self.assertEqual((eleve['nom'], eleve['email'], eleve['tarif_horaire']),
                         ('Léa Martin-Durand', 'nouveau@example.com', 35.5))
        # Un cours déjà déclaré garde son montant ; le suivant prend le nouveau tarif.
        cours.refresh_from_db()
        self.assertEqual(cours.montant, Decimal('45.00'))
        nouveau = self._declarer(cours.eleve_id, duree_minutes=60).json()['cours']
        self.assertEqual(nouveau['montant'], 35.5)
        # Champ vide ou invalide : refusé, rien ne change.
        self.assertEqual(self.client.patch(url, {'email': 'faux'}, format='json').status_code, 400)
        self.assertEqual(self.client.patch(url, {'nom': ''}, format='json').status_code, 400)
        # Un autre professeur ne peut pas le modifier.
        self.client.force_authenticate(self.autre_prof)
        self.assertEqual(self.client.patch(url, {'nom': 'Pirate'}, format='json').status_code, 404)

    def test_retirer_un_eleve_qui_a_des_cours_le_garde_dans_l_historique(self):
        cours = self._cours()
        self.assertEqual(self.client.delete(f'{PROF}eleves-particuliers/{cours.eleve_id}/').status_code, 204)
        cours.eleve.refresh_from_db()
        self.assertFalse(cours.eleve.actif)
        self.assertEqual(self.client.get(f'{PROF}eleves-particuliers/').json()['eleves'], [])
        sans_cours = self._eleve(nom='Noé').json()['eleve']['id']
        self.client.delete(f'{PROF}eleves-particuliers/{sans_cours}/')
        self.assertFalse(EleveParticulier.objects.filter(pk=sans_cours).exists())

    # ------------------------------------------------------------ déclaration
    def test_montant_calcule_et_libelle(self):
        cours = self._cours()
        self.assertEqual(cours.montant, Decimal('45.00'))  # 1 h 30 × 30 €
        self.assertTrue(cours.libelle.startswith('Cours du '))
        self.assertTrue(cours.libelle.endswith('à 14 h 00 (1 h 30)'))
        self.assertGreaterEqual(len(cours.code), 12)
        self.assertEqual(len(mail.outbox), 0)  # rien n'est envoyé sans le demander

    def test_montant_modifiable_et_borne(self):
        self.assertEqual(self._cours(montant='40').montant, Decimal('40.00'))
        eleve_id = EleveParticulier.objects.first().id
        self.assertIn('entre', self._declarer(eleve_id, montant='900').json()['error'])
        self.assertIn('Durée', self._declarer(eleve_id, duree_minutes=7).json()['error'])
        self.assertIn('date', self._declarer(eleve_id, date='').json()['error'])
        self.assertIn('heure', self._declarer(eleve_id, heure='').json()['error'])

    def test_envoi_au_parent_avec_bilan_et_bouton(self):
        cours = self._cours(envoyer=True)
        self.assertEqual([m.to for m in mail.outbox], [['parent@example.com']])
        message = mail.outbox[0]
        self.assertIn('Cours de Léa Martin du', message.subject)
        self.assertIn('bilan et règlement', message.subject)
        self.assertIn('BILAN DU COURS', message.body)
        self.assertIn('À travailler : le signe.', message.body)
        self.assertIn(f'/paiement/{cours.code}', message.body)
        self.assertIn('Régler le cours (45,00 €)', message.body)
        self.assertIn('Bilan du cours', message.alternatives[0][0])
        cours.refresh_from_db()
        self.assertIsNotNone(cours.email_envoye_le)

        # Second envoi = rappel.
        mail.outbox.clear()
        self.assertEqual(self.client.post(f'{PROF}cours-particuliers/{cours.id}/envoyer/').status_code, 200)
        self.assertIn('rappel de règlement', mail.outbox[0].subject)

    # ------------------------------------------------------------ côté payeur
    def test_recapitulatif_public_sans_donnees_privees(self):
        cours = self._cours()
        anonyme = APIClient(HTTP_ACCEPT='application/json')
        recap = anonyme.get(f'/api/subscriptions/lesson-payment/cours/{cours.code}/').json()['cours']
        self.assertEqual(recap['montant'], 45.0)
        self.assertEqual(recap['eleve'], 'Léa Martin')
        self.assertEqual(recap['duree_fr'], '1 h 30')
        for prive in ('id', 'lien', 'eleve_id', 'email'):
            self.assertNotIn(prive, recap)
        self.assertEqual(anonyme.get('/api/subscriptions/lesson-payment/cours/inconnu/').status_code, 404)

    def test_paiement_complet(self):
        cours = self._cours()
        reponse, creer = self._payer(cours.code)
        self.assertEqual(reponse.status_code, 200)
        arguments = creer.call_args.kwargs
        self.assertEqual(arguments['customer_email'], 'parent@example.com')
        self.assertEqual(arguments['line_items'][0]['price_data']['unit_amount'], 4500)
        self.assertEqual(arguments['line_items'][0]['price_data']['product_data']['description'], cours.libelle)
        self.assertTrue(arguments['cancel_url'].endswith(f'/paiement/{cours.code}?annule=1'))
        self.assertEqual(arguments['metadata']['cours'], str(cours.id))
        versement = LessonPayment.objects.get()
        self.assertEqual(versement.cours, cours)
        self.assertEqual(versement.payer_name, 'Léa Martin')

        with patch(f'{VUES}.stripe.PaymentIntent.modify', return_value={'latest_charge': {'receipt_url': 'https://r'}}):
            handle_lesson_payment_completed({'id': 'cs_cours', 'payment_intent': 'pi_cours',
                                             'customer_details': {'email': 'parent@example.com'}})
        cours.refresh_from_db()
        self.assertEqual(cours.statut, 'paye')
        self.assertIsNotNone(cours.paye_le)
        self.assertEqual(sorted(m.to[0] for m in mail.outbox), [ADMIN, 'parent@example.com'])

        # Déjà réglé : plus de paiement possible, plus de modification.
        reponse, creer = self._payer(cours.code)
        self.assertEqual(reponse.status_code, 409)
        creer.assert_not_called()
        modif = self.client.patch(f'{PROF}cours-particuliers/{cours.id}/', {'eleve_id': cours.eleve_id}, format='json')
        self.assertEqual(modif.status_code, 409)
        totaux = self.client.get(f'{PROF}cours-particuliers/').json()['totaux']
        self.assertEqual(totaux['a_regler'], 0)

        # Remboursement total : le cours passe à « Remboursé ».
        _appliquer_remboursement({'refunded': True, 'amount': 4500, 'amount_refunded': 4500}, 'pi_cours')
        cours.refresh_from_db()
        self.assertEqual(cours.statut, 'rembourse')

    def test_cours_annule_ne_se_paie_plus(self):
        cours = self._cours()
        self.assertEqual(self.client.post(f'{PROF}cours-particuliers/{cours.id}/annuler/').status_code, 200)
        reponse, creer = self._payer(cours.code)
        self.assertEqual(reponse.status_code, 409)
        creer.assert_not_called()
        totaux = self.client.get(f'{PROF}cours-particuliers/').json()['totaux']
        self.assertEqual(totaux['a_regler_nombre'], 0)

    def test_modifier_un_cours_a_regler(self):
        cours = self._cours()
        reponse = self.client.patch(f'{PROF}cours-particuliers/{cours.id}/', {
            'eleve_id': cours.eleve_id, 'date': self.jour.isoformat(), 'heure': '9:30', 'duree_minutes': 60, 'bilan': ''},
            format='json')
        self.assertEqual(reponse.status_code, 200, reponse.content)
        cours.refresh_from_db()
        self.assertEqual(cours.montant, Decimal('30.00'))
        self.assertTrue(cours.libelle.endswith('à 9 h 30 (1 h)'))
