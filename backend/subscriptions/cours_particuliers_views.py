"""Cours particuliers déclarés par le professeur.

Le professeur tient un carnet d'élèves (nom, adresse du payeur, tarif) et
déclare chaque cours : date, heure, durée, bilan. Le montant se calcule
(durée × tarif) et reste modifiable. Le payeur reçoit un courriel avec le
bilan et un bouton, ou le professeur lui envoie lui-même le lien
/paiement/<code> : la page montre le récapitulatif, il n'a plus qu'à payer.

Le paiement passe par `ouvrir_paiement` (lesson_payment_views) : même session
Stripe, même confirmation, mêmes courriels que le versement libre.
"""
import logging
import secrets
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from django.contrib.auth import get_user_model
from django.db.models import Sum
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from core import courriels
from stripe_config import FRONTEND_BASE_URL
from users.acces_suivi import est_professeur
from . import recu_cours
from .cours_format import duree_fr, heure_fr, jour_fr, lire_date_heure, moment_paris
from .lesson_payment_views import (
    MAX_AMOUNT, MIN_AMOUNT, LessonPaymentThrottle, _parse_email, ouvrir_paiement,
)
from .models import CoursParticulier, EleveParticulier

logger = logging.getLogger(__name__)

BILAN_MAX = 4000
DUREE_MIN, DUREE_MAX = 15, 480
TARIF_MIN, TARIF_MAX = Decimal('5'), Decimal('300')


# ---------------------------------------------------------------- outils
def _refus(message, status=400):
    return Response({'error': message}, status=status)


def _interdit():
    return _refus('Espace réservé aux professeurs.', 403)


def lien_paiement(cours):
    return f'{FRONTEND_BASE_URL}/paiement/{cours.code}'


def _decimal(raw):
    try:
        valeur = Decimal(str(raw).strip().replace(',', '.').replace(' ', ''))
    except (InvalidOperation, ValueError):
        return None
    return valeur.quantize(Decimal('0.01')) if valeur.is_finite() else None


def _eleve_json(eleve):
    return {
        'id': eleve.id,
        'nom': eleve.nom,
        'email': eleve.email,
        'tarif_horaire': float(eleve.tarif_horaire),
        'compte_id': eleve.compte_id,
        'actif': eleve.actif,
    }


def _cours_json(cours, prof=True):
    debut = timezone.localtime(cours.debut)
    donnees = {
        'libelle': cours.libelle,
        'jour': jour_fr(debut.date()),
        'date': debut.date().isoformat(),
        'heure': f'{debut:%H:%M}',
        'heure_fr': heure_fr(debut.hour, debut.minute),
        'duree_minutes': cours.duree_minutes,
        'duree_fr': duree_fr(cours.duree_minutes),
        'format': cours.format,
        'format_fr': cours.get_format_display(),
        'eleve': cours.eleve.nom,
        'bilan': cours.bilan,
        'montant': float(cours.montant),
        'statut': cours.statut,
        'statut_fr': cours.get_statut_display(),
    }
    if prof:
        donnees.update({
            'id': cours.id,
            'eleve_id': cours.eleve_id,
            'lien': lien_paiement(cours),
            'email_envoye_le': cours.email_envoye_le.isoformat() if cours.email_envoye_le else None,
            'paye_le': cours.paye_le.isoformat() if cours.paye_le else None,
            'recu': _jeton_recu(cours),
        })
    return donnees


def _jeton_recu(cours):
    """Jeton du reçu OptiTAB d'un cours payé (ou remboursé), sinon None."""
    if cours.statut not in ('paye', 'rembourse'):
        return None
    # .all() profite du prefetch_related de la liste des cours.
    versement = next((v for v in cours.versements.all() if v.status in ('paid', 'refunded')), None)
    return recu_cours.jeton_recu(versement) if versement else None


def _lire_eleve(data, eleve=None):
    """Valide les champs d'un élève du carnet. Renvoie (champs, erreur)."""
    champs = {}
    if eleve is None or 'nom' in data:
        nom = str(data.get('nom') or '').strip()[:120]
        if not nom:
            return None, "Indiquez le nom de l'élève."
        champs['nom'] = nom
    if eleve is None or 'email' in data:
        email, erreur = _parse_email(data.get('email'))
        if erreur:
            return None, "Indiquez l'e-mail du payeur (élève ou parent)." if not data.get('email') else erreur
        champs['email'] = email
    if eleve is None or 'tarif_horaire' in data:
        tarif = _decimal(data.get('tarif_horaire'))
        if tarif is None or not TARIF_MIN <= tarif <= TARIF_MAX:
            return None, f'Indiquez un tarif horaire entre {TARIF_MIN:.0f} € et {TARIF_MAX:.0f} €.'
        champs['tarif_horaire'] = tarif
    if 'compte_id' in data:
        compte_id = data.get('compte_id') or None
        if compte_id and not get_user_model().objects.filter(pk=compte_id).exists():
            return None, 'Compte OptiTAB introuvable.'
        champs['compte_id'] = compte_id
    return champs, None


def _lire_cours(data, professeur):
    """Valide une déclaration de cours. Renvoie (champs, erreur)."""
    try:
        eleve = EleveParticulier.objects.get(pk=data.get('eleve_id'), professeur=professeur, actif=True)
    except (EleveParticulier.DoesNotExist, ValueError, TypeError):
        return None, 'Choisissez un élève.'

    moment, erreur = lire_date_heure(data.get('date'), data.get('heure'))
    if erreur:
        return None, erreur

    try:
        duree = int(data.get('duree_minutes'))
    except (TypeError, ValueError):
        return None, 'Indiquez la durée du cours.'
    if not DUREE_MIN <= duree <= DUREE_MAX or duree % 5:
        return None, 'Durée invalide (de 15 min à 8 h).'

    bilan = str(data.get('bilan') or '').strip()
    if len(bilan) > BILAN_MAX:
        return None, f'Le bilan dépasse {BILAN_MAX} caractères.'

    if data.get('montant') in (None, ''):
        # Montant par défaut : durée × tarif de l'élève, au centime.
        montant = (eleve.tarif_horaire * duree / 60).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    else:
        montant = _decimal(data.get('montant'))
        if montant is None:
            return None, 'Montant invalide.'
    if not MIN_AMOUNT <= montant <= MAX_AMOUNT:
        return None, f'Le montant doit être entre {MIN_AMOUNT:.0f} € et {MAX_AMOUNT:.0f} €.'

    return {
        'eleve': eleve,
        'debut': moment_paris(*moment),
        'duree_minutes': duree,
        'bilan': bilan,
        'montant': montant,
    }, None


def _envoyer(cours, relance=False):
    if not courriels.cours_a_regler(cours, lien_paiement(cours), relance=relance):
        return False
    cours.email_envoye_le = timezone.now()
    cours.save(update_fields=['email_envoye_le'])
    return True


# ---------------------------------------------------------------- professeur : carnet d'élèves
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def eleves_particuliers(request):
    if not est_professeur(request.user):
        return _interdit()
    if request.method == 'GET':
        eleves = EleveParticulier.objects.filter(professeur=request.user, actif=True)
        return Response({'eleves': [_eleve_json(e) for e in eleves]})

    champs, erreur = _lire_eleve(request.data)
    if erreur:
        return _refus(erreur)
    eleve = EleveParticulier.objects.create(professeur=request.user, **champs)
    return Response({'eleve': _eleve_json(eleve)}, status=201)


@api_view(['PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def eleve_particulier(request, eleve_id):
    if not est_professeur(request.user):
        return _interdit()
    try:
        eleve = EleveParticulier.objects.get(pk=eleve_id, professeur=request.user, actif=True)
    except EleveParticulier.DoesNotExist:
        return _refus('Élève introuvable.', 404)

    if request.method == 'DELETE':
        # Un élève qui a des cours reste dans l'historique : il est seulement
        # retiré du carnet.
        if eleve.cours.exists():
            eleve.actif = False
            eleve.save(update_fields=['actif'])
        else:
            eleve.delete()
        return Response(status=204)

    champs, erreur = _lire_eleve(request.data, eleve)
    if erreur:
        return _refus(erreur)
    for nom, valeur in champs.items():
        setattr(eleve, nom, valeur)
    eleve.save()
    return Response({'eleve': _eleve_json(eleve)})


# ---------------------------------------------------------------- professeur : cours déclarés
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def cours_particuliers(request):
    if not est_professeur(request.user):
        return _interdit()

    if request.method == 'GET':
        tous = (CoursParticulier.objects.filter(professeur=request.user)
                .select_related('eleve').prefetch_related('versements'))
        debut_mois = timezone.localtime().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        a_regler = tous.filter(statut='a_regler')
        return Response({
            'cours': [_cours_json(c) for c in tous[:200]],
            'totaux': {
                'a_regler': float(a_regler.aggregate(s=Sum('montant'))['s'] or 0),
                'a_regler_nombre': a_regler.count(),
                'paye_mois': float(tous.filter(statut='paye', paye_le__gte=debut_mois)
                                   .aggregate(s=Sum('montant'))['s'] or 0),
            },
        })

    champs, erreur = _lire_cours(request.data, request.user)
    if erreur:
        return _refus(erreur)
    cours = CoursParticulier.objects.create(
        professeur=request.user, code=secrets.token_urlsafe(9), **champs
    )
    envoye = _envoyer(cours) if request.data.get('envoyer') else False
    return Response({'cours': _cours_json(cours), 'email_envoye': envoye}, status=201)


def _cours_du_prof(request, cours_id):
    return CoursParticulier.objects.select_related('eleve').get(pk=cours_id, professeur=request.user)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def cours_particulier(request, cours_id):
    """Corrige un cours tant qu'il n'est pas réglé."""
    if not est_professeur(request.user):
        return _interdit()
    try:
        cours = _cours_du_prof(request, cours_id)
    except CoursParticulier.DoesNotExist:
        return _refus('Cours introuvable.', 404)
    if cours.statut != 'a_regler':
        return _refus('Ce cours est déjà réglé ou annulé : il ne peut plus être modifié.', 409)

    champs, erreur = _lire_cours(request.data, request.user)
    if erreur:
        return _refus(erreur)
    for nom, valeur in champs.items():
        setattr(cours, nom, valeur)
    cours.save()
    envoye = _envoyer(cours) if request.data.get('envoyer') else False
    return Response({'cours': _cours_json(cours), 'email_envoye': envoye})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cours_particulier_envoyer(request, cours_id):
    """Envoie (ou renvoie, en rappel) le bilan et le lien au payeur."""
    if not est_professeur(request.user):
        return _interdit()
    try:
        cours = _cours_du_prof(request, cours_id)
    except CoursParticulier.DoesNotExist:
        return _refus('Cours introuvable.', 404)
    if cours.statut != 'a_regler':
        return _refus('Ce cours est déjà réglé ou annulé.', 409)
    if not _envoyer(cours, relance=bool(cours.email_envoye_le)):
        return _refus("Le courriel n'a pas pu partir. Copiez le lien et envoyez-le vous-même.", 502)
    return Response({'cours': _cours_json(cours), 'email_envoye': True})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cours_particulier_annuler(request, cours_id):
    if not est_professeur(request.user):
        return _interdit()
    modifies = CoursParticulier.objects.filter(
        pk=cours_id, professeur=request.user, statut='a_regler'
    ).update(statut='annule')
    if not modifies:
        return _refus('Ce cours ne peut pas être annulé (déjà réglé, ou introuvable).', 409)
    return Response({'cours': _cours_json(_cours_du_prof(request, cours_id))})


# ---------------------------------------------------------------- payeur : /paiement/<code>
def _cours_public(code):
    return CoursParticulier.objects.select_related('eleve').get(code=str(code)[:32])


@api_view(['GET'])
@permission_classes([AllowAny])
def cours_a_payer(request, code):
    """Récapitulatif montré au payeur. Le code est le seul accès."""
    try:
        cours = _cours_public(code)
    except CoursParticulier.DoesNotExist:
        return _refus('Ce lien de paiement est introuvable.', 404)
    return Response({'cours': _cours_json(cours, prof=False)})


@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LessonPaymentThrottle])
def cours_payer(request, code):
    """Ouvre le paiement Stripe du cours, au montant déclaré par le professeur."""
    try:
        cours = _cours_public(code)
    except CoursParticulier.DoesNotExist:
        return _refus('Ce lien de paiement est introuvable.', 404)
    if cours.statut == 'paye':
        return _refus('Ce cours est déjà réglé. Merci !', 409)
    if cours.statut != 'a_regler':
        return _refus("Ce cours n'est plus à régler.", 409)

    return ouvrir_paiement(
        amount=cours.montant,
        label=cours.libelle,
        payer_name=cours.eleve.nom,
        email=cours.eleve.email,
        cancel_path=f'/paiement/{cours.code}?annule=1',
        cours=cours,
    )
