"""Libellés des cours particuliers, au même format partout.

Page Stripe, reçu, courriels, espace professeur et page de paiement du parent
affichent la même phrase : « Cours du samedi 12 décembre 2026 à 14 h 00 ».
"""
import re
from datetime import date, datetime

from django.utils import timezone

from core.courriels import MOIS

JOURS = ('lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche')


def jour_fr(jour):
    """« samedi 12 décembre 2026 » (« 1er » le premier du mois)."""
    numero = '1er' if jour.day == 1 else str(jour.day)
    return f'{JOURS[jour.weekday()]} {numero} {MOIS[jour.month - 1]} {jour.year}'


def heure_fr(heure, minute):
    return f'{int(heure)} h {int(minute):02d}'


def duree_fr(minutes):
    """« 45 min », « 1 h », « 1 h 30 »."""
    minutes = int(minutes or 0)
    heures, reste = divmod(minutes, 60)
    if not heures:
        return f'{reste} min'
    return f'{heures} h {reste:02d}' if reste else f'{heures} h'


def libelle_cours(jour, heure, minute, duree_minutes=None):
    texte = f'Cours du {jour_fr(jour)} à {heure_fr(heure, minute)}'
    return f'{texte} ({duree_fr(duree_minutes)})' if duree_minutes else texte


def libelle_moment(moment, duree_minutes=None):
    """Même libellé à partir d'une date-heure enregistrée (heure de Paris)."""
    local = timezone.localtime(moment)
    return libelle_cours(local.date(), local.hour, local.minute, duree_minutes)


def lire_date_heure(raw_date, raw_heure):
    """Lit « AAAA-MM-JJ » et « HH:MM ». Renvoie ((jour, heure, minute), erreur)."""
    try:
        jour = date.fromisoformat(str(raw_date or '').strip())
    except ValueError:
        return None, 'Indiquez la date du cours.'
    # Garde-fou contre une faute de frappe (2062 pour 2026), pas une règle métier.
    if abs((jour - timezone.localdate()).days) > 366:
        return None, 'La date du cours semble erronée.'

    heure = re.fullmatch(r'([01]?\d|2[0-3]):([0-5]\d)(:\d\d)?', str(raw_heure or '').strip())
    if not heure:
        return None, "Indiquez l'heure du cours."
    return (jour, int(heure.group(1)), int(heure.group(2))), None


def moment_paris(jour, heure, minute):
    """Date-heure enregistrable, à l'heure de Paris (fuseau du site)."""
    return timezone.make_aware(datetime(jour.year, jour.month, jour.day, heure, minute))
