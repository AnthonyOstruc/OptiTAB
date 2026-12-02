"""Mesure de l'assiduité des élèves — LECTURE SEULE (consigne du 2026-12-02 :
mesurer avant / après l'objectif du jour et la série).

    python manage.py assiduite            # 8 dernières semaines
    python manage.py assiduite --semaines 12

Un élève est « actif » un jour s'il a marqué un exercice, terminé un quiz de
chapitre ou gagné des XP ce jour-là. Rien n'est écrit : sur PostgreSQL la
transaction est déclarée en lecture seule.
"""
from collections import defaultdict
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import connection, transaction
from django.utils import timezone

from suivis.models import ResultatQuizChapitre, SuiviExercice
from users.models import GainXP


def _jour(dt):
    return timezone.localdate(dt) if dt else None


class Command(BaseCommand):
    help = "Assiduité des élèves (lecture seule) : actifs par semaine, jours actifs, retour à 7 et 30 jours."

    def add_arguments(self, parser):
        parser.add_argument('--semaines', type=int, default=8)

    def handle(self, *args, **opts):
        with transaction.atomic():
            if connection.vendor == 'postgresql':
                with connection.cursor() as c:
                    c.execute('SET TRANSACTION READ ONLY')
            self._mesurer(max(2, opts['semaines']))

    def _mesurer(self, semaines):
        aujourd = timezone.localdate()
        debut = aujourd - timedelta(days=max(7 * semaines, 61))
        actifs = defaultdict(set)  # jour -> élèves
        for uid, d in SuiviExercice.objects.filter(date_modification__date__gte=debut).values_list('user_id', 'date_modification'):
            actifs[_jour(d)].add(uid)
        for uid, d in ResultatQuizChapitre.objects.filter(date_creation__date__gte=debut).values_list('user_id', 'date_creation'):
            actifs[_jour(d)].add(uid)
        for uid, j in GainXP.objects.filter(jour__gte=debut).exclude(raison='objectif').values_list('user_id', 'jour'):
            actifs[j].add(uid)
        objectifs = defaultdict(int)
        for j in GainXP.objects.filter(jour__gte=debut, raison='objectif').values_list('jour', flat=True):
            objectifs[j] += 1

        def eleves(du, au):
            s = set()
            d = du
            while d <= au:
                s |= actifs.get(d, set())
                d += timedelta(days=1)
            return s

        out = self.stdout.write
        out(f"Assiduité au {aujourd.strftime('%d/%m/%Y')} (lecture seule)\n")
        out(f"{'Semaine':<22}{'Actifs':>8}{'Jours actifs / élève':>23}{'Objectifs atteints':>21}")
        lundi = aujourd - timedelta(days=aujourd.weekday())
        for k in range(semaines - 1, -1, -1):
            du = lundi - timedelta(days=7 * k)
            au = min(du + timedelta(days=6), aujourd)
            qui = eleves(du, au)
            jours = sum(len(actifs.get(du + timedelta(days=i), set())) for i in range((au - du).days + 1))
            obj = sum(objectifs.get(du + timedelta(days=i), 0) for i in range((au - du).days + 1))
            moyenne = f"{jours / len(qui):.1f}" if qui else '-'
            out(f"{du.strftime('%d/%m') + ' – ' + au.strftime('%d/%m'):<22}{len(qui):>8}{moyenne:>23}{obj:>21}")

        def retour(cohorte_du, cohorte_au, retour_du, retour_au):
            cohorte = eleves(cohorte_du, cohorte_au)
            if not cohorte:
                return '-'
            revenus = cohorte & eleves(retour_du, retour_au)
            return f"{100 * len(revenus) / len(cohorte):.0f} % ({len(revenus)}/{len(cohorte)})"

        out('')
        out("Retour à 7 jours  : élèves actifs il y a 8 à 14 jours, revenus ces 7 derniers jours : "
            + retour(aujourd - timedelta(days=14), aujourd - timedelta(days=8), aujourd - timedelta(days=6), aujourd))
        out("Retour à 30 jours : élèves actifs il y a 31 à 60 jours, revenus ces 30 derniers jours : "
            + retour(aujourd - timedelta(days=60), aujourd - timedelta(days=31), aujourd - timedelta(days=29), aujourd))
