"""Liste « Mes élèves » de l'espace professeur : filtres et tris."""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from pays.models import Niveau, Pays
from subscriptions.models import AccessPass, SubscriptionPlan, UserSubscription
from users.models import Professeur

URL = '/api/users/prof/eleves/'


class FiltresElevesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        france = Pays.objects.create(nom='France', code_iso='FRA')
        cls.seconde = Niveau.objects.create(pays=france, nom='Seconde', ordre=10)
        cls.terminale = Niveau.objects.create(pays=france, nom='Terminale', ordre=12)
        # Administrateur : il voit les e-mails des élèves (le test s'en sert pour les reconnaître).
        cls.prof = User.objects.create_user(email='prof@example.com', password='x', first_name='Ana', last_name='Prof',
                                            is_staff=True)
        cls.prof_simple = User.objects.create_user(email='prof2@example.com', password='x', first_name='Bob', last_name='Prof')
        Professeur.objects.create(user=cls.prof_simple)

        def eleve(email, prenom, niveau, jours):
            u = User.objects.create_user(email=email, password='x', first_name=prenom, last_name='Test', niveau_pays=niveau)
            User.objects.filter(pk=u.pk).update(is_active=True, date_joined=timezone.now() - timedelta(days=jours))
            return u

        cls.abonne = eleve('abonne@example.com', 'Zoé', cls.terminale, 3)
        cls.avec_pass = eleve('pass@example.com', 'bruno', cls.seconde, 40)
        cls.offert = eleve('offert@example.com', 'Chloé', cls.seconde, 400)
        cls.expire = eleve('expire@example.com', 'Adam', cls.terminale, 100)
        cls.libre = eleve('libre@example.com', 'Élise', None, 1)
        User.objects.create_user(email='parent@example.com', password='x', first_name='P', last_name='P', role='parent')

        mensuel = SubscriptionPlan.objects.create(
            name='Mensuel', plan_type='basic', plan_mode='subscription', billing_period='monthly',
            price=Decimal('7.99'), stripe_price_id='price_f_sub', features=[])
        jour = SubscriptionPlan.objects.create(
            name='Pass 1 jour', plan_type='basic', plan_mode='one_time', billing_period='daily',
            price=Decimal('3.99'), stripe_price_id='price_f_pass', features=[], access_days=1)
        maintenant = timezone.now()
        UserSubscription.objects.create(
            user=cls.abonne, plan=mensuel, status='active', stripe_subscription_id='sub_f_1',
            current_period_start=maintenant, current_period_end=maintenant + timedelta(days=30))
        # « active » sur le papier mais période finie depuis 10 jours : pas d'accès.
        UserSubscription.objects.create(
            user=cls.expire, plan=mensuel, status='active', stripe_subscription_id='sub_f_2',
            current_period_start=maintenant - timedelta(days=40), current_period_end=maintenant - timedelta(days=10))
        AccessPass.objects.create(user=cls.avec_pass, plan=jour, ends_at=maintenant + timedelta(hours=5))
        User.objects.filter(pk=cls.offert.pk).update(has_complimentary_access=True)

    def setUp(self):
        self.client = APIClient(HTTP_ACCEPT='application/json')
        self.client.force_authenticate(self.prof)

    def _liste(self, **params):
        reponse = self.client.get(URL, params)
        self.assertEqual(reponse.status_code, 200, reponse.content)
        return reponse.json()['data']

    def _emails(self, **params):
        return [e['email'] for e in self._liste(**params)['eleves']]

    def test_reserve_aux_professeurs(self):
        self.client.force_authenticate(self.libre)
        self.assertEqual(self.client.get(URL).status_code, 403)

    def test_professeur_non_administrateur_filtre_sans_voir_les_emails(self):
        self.client.force_authenticate(self.prof_simple)
        data = self._liste(acces='actif')
        self.assertEqual(data['total'], 3)
        self.assertTrue(all(e['email'] is None for e in data['eleves']))

    def test_sans_filtre_tous_les_eleves_mais_pas_les_parents(self):
        data = self._liste()
        self.assertEqual(data['total'], 5)
        self.assertNotIn('parent@example.com', self._emails())
        self.assertEqual([n['nom'] for n in data['niveaux']], ['Seconde', 'Terminale'])

    def test_filtre_abonnement(self):
        self.assertEqual(sorted(self._emails(acces='actif')),
                         ['abonne@example.com', 'offert@example.com', 'pass@example.com'])
        self.assertEqual(sorted(self._emails(acces='sans')), ['expire@example.com', 'libre@example.com'])
        acces = {e['email']: e['has_access'] for e in self._liste()['eleves']}
        self.assertTrue(acces['abonne@example.com'])
        self.assertFalse(acces['expire@example.com'])

    def test_filtre_classe_et_inscription(self):
        self.assertEqual(sorted(self._emails(niveau=self.seconde.id)), ['offert@example.com', 'pass@example.com'])
        self.assertEqual(sorted(self._emails(inscrit=7)), ['abonne@example.com', 'libre@example.com'])
        self.assertEqual(len(self._emails(inscrit=365)), 4)
        # Filtres combinés.
        self.assertEqual(self._emails(niveau=self.terminale.id, acces='actif'), ['abonne@example.com'])

    def test_filtre_activite(self):
        self.assertEqual(len(self._emails(activite='jamais')), 5)
        self.assertEqual(self._emails(activite='7'), [])
        self.assertEqual(len(self._emails(activite='inactifs')), 5)

    def test_tris(self):
        self.assertEqual(self._emails(tri='inscription')[:2], ['libre@example.com', 'abonne@example.com'])
        # Nom : sans tenir compte des majuscules (« bruno » entre Adam et Chloé).
        noms = [e['first_name'] for e in self._liste(tri='nom')['eleves']]
        self.assertEqual(noms[:3], ['Adam', 'bruno', 'Chloé'])

    def test_limite(self):
        data = self._liste(limite=2)
        self.assertEqual(len(data['eleves']), 2)
        self.assertEqual(data['total'], 5)
        self.assertEqual(len(self._liste(limite='n importe quoi')['eleves']), 5)
