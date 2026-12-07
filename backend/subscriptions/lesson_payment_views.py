"""Versements ponctuels pour cours particuliers.

Le professeur envoie un lien, la personne saisit le montant et paie.
Pas de compte, pas d'abonnement, pas d'acces plateforme : un encaissement.

Le montant provient du navigateur : il est donc revalide ici avant toute
creation de session Stripe. Aucune borne cote client ne fait autorite.
"""
import logging
import os
from decimal import Decimal, InvalidOperation

from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle

from core import courriels
from stripe_config import FRONTEND_BASE_URL
from . import recu_cours
from .cours_format import libelle_cours, lire_date_heure
from .models import LessonPayment
from .stripe_client import stripe, stripe_error

logger = logging.getLogger(__name__)

# Bornes de securite. Un endpoint public qui accepte n'importe quel montant
# invite aux essais de carte volee (petits montants) comme aux erreurs de
# saisie (un zero de trop). Ajustables par variables d'environnement.
MIN_AMOUNT = Decimal(os.getenv('LESSON_PAYMENT_MIN_EUR', '5'))
MAX_AMOUNT = Decimal(os.getenv('LESSON_PAYMENT_MAX_EUR', '500'))

SUCCESS_PATH = '/paiement/merci'
# Abandon chez Stripe : retour au formulaire avec un message, et non sur la
# page d'abandon des abonnements (« Revoir les formules » n'a pas de sens ici).
CANCEL_PATH = '/paiement?annule=1'

OBJET_MAX = 80  # le libelle complet (date + objet) tient dans les 140 caracteres du modele


class LessonPaymentThrottle(AnonRateThrottle):
    """Limite les creations de session par IP.

    Un endpoint de paiement ouvert sans authentification est une cible pour
    valider des numeros de carte voles en masse. Les bornes de montant ne
    suffisent pas : c'est le nombre de tentatives qu'il faut brider.

    30/heure et non 10 : une saisie maladroite (montant hors bornes, virgule
    mal placee) consomme un jeton alors qu'elle n'atteint jamais Stripe. Trop
    bas, on bloque un client legitime qui tatonne. Ce qu'on veut arreter, ce
    sont des centaines de tentatives, pas une dizaine.

    Attention : avec LocMemCache, le compteur est par processus. Sous gunicorn
    avec N workers, la limite reelle est de 30 x N. Un cache partage (Redis)
    serait necessaire pour une limite stricte.
    """

    scope = 'lesson_payment'
    rate = '30/hour'


def _recu_pdf(payment):
    """Reçu OptiTAB en PDF, joint au courriel du payeur : (nom, octets) ou None.

    Remplace le reçu Stripe (en anglais, hors de notre charte), qu'on ne
    demande plus : le payeur ne reçoit qu'un reçu, le nôtre. Le paiement est
    encaissé : un PDF raté ne doit rien casser, le courriel part sans lui.
    """
    try:
        return recu_cours.nom_fichier(payment), recu_cours.pdf_recu(payment)
    except Exception:
        logger.exception('Versement cours : reçu PDF non fabriqué (%s)', payment.pk)
        return None


def _parse_amount(raw):
    """Renvoie (montant, erreur). Le montant est arrondi au centime."""
    if raw is None or str(raw).strip() == '':
        return None, 'Indiquez le montant à régler.'

    normalized = str(raw).strip().replace(',', '.').replace(' ', '')
    try:
        amount = Decimal(normalized)
    except (InvalidOperation, ValueError):
        return None, 'Montant invalide.'

    if not amount.is_finite():
        return None, 'Montant invalide.'

    amount = amount.quantize(Decimal('0.01'))

    if amount < MIN_AMOUNT:
        return None, f'Le montant minimum est de {MIN_AMOUNT:.0f} €.'
    if amount > MAX_AMOUNT:
        return None, f'Le montant maximum est de {MAX_AMOUNT:.0f} €.'

    return amount, None


def _parse_email(raw):
    """Renvoie (adresse, erreur). Le recu et la confirmation partent ici."""
    email = str(raw or '').strip()
    if not email:
        return None, 'Indiquez votre adresse e-mail pour recevoir le reçu.'
    try:
        validate_email(email)
    except ValidationError:
        return None, 'Adresse e-mail invalide.'
    return email[:254], None


def _parse_cours(raw_date, raw_heure):
    """Renvoie (libelle, erreur) : « Cours du lundi 7 décembre 2026 à 14 h 00 »."""
    moment, erreur = lire_date_heure(raw_date, raw_heure)
    if erreur:
        return None, erreur
    return libelle_cours(*moment), None


def _confirmer_versement(payment, session):
    """Confirme un versement paye : courriel au payeur (recu OptiTAB joint), alerte admin.

    Appele par le retour du client (/paiement/merci) ET par le webhook : le
    premier arrive confirme, l'autre ne fait rien (mark_paid ne renvoie True
    qu'une fois). Avant, seul le webhook prevenait l'administration ; or le
    client revient presque toujours avant lui, et l'alerte ne partait jamais.
    """
    details = session.get('customer_details') or {}
    if not payment.mark_paid(
        payment_intent_id=session.get('payment_intent'),
        payer_email=details.get('email') or '',
        payer_name=details.get('name') or '',
    ):
        return False
    if payment.cours_id:
        # Le cours declare par le professeur passe a « Paye ». Un cours annule
        # entre-temps reste annule : l'administration voit le versement.
        type(payment.cours).objects.filter(pk=payment.cours_id, statut='a_regler').update(
            statut='paye', paye_le=payment.paid_at
        )
    courriels.versement_cours_client(
        payment, lien_recu=recu_cours.lien_recu(payment), numero=recu_cours.numero_recu(payment),
        recu_pdf=_recu_pdf(payment),
    )
    courriels.versement_cours(payment)
    logger.info('Versement cours confirme : %s€ (%s)', payment.amount, payment.stripe_session_id)
    return True


def ouvrir_paiement(*, amount, label, payer_name, email, cancel_path, cours=None):
    """Cree la session Stripe Checkout et le versement en attente.

    Partage par le versement libre (/paiement) et le cours declare par le
    professeur (/paiement/<code>). Renvoie la reponse a donner au navigateur.
    """
    # Sur la page Stripe, le nom du produit s'affiche au-dessus du montant et
    # la description en dessous. Mettre la saisie du client en nom donnait
    # « esssss » en titre et un texte generique en sous-titre : on inverse.
    product_name = 'Cours particulier — OptiTAB'

    try:
        session = stripe.checkout.Session.create(
            mode='payment',
            payment_method_types=['card'],
            line_items=[{
                'quantity': 1,
                'price_data': {
                    'currency': 'eur',
                    # Stripe raisonne en centimes : un arrondi flottant ici
                    # ferait payer un centime de trop ou de moins.
                    'unit_amount': int(amount * 100),
                    'product_data': {
                        'name': product_name,
                        # Pas de description generique quand le client n'a rien
                        # precise : mieux vaut rien qu'une ligne sans contenu.
                        **({'description': label} if label else {}),
                    },
                },
            }],
            success_url=(
                f'{FRONTEND_BASE_URL}{SUCCESS_PATH}?session_id={{CHECKOUT_SESSION_ID}}'
            ),
            cancel_url=f'{FRONTEND_BASE_URL}{cancel_path}',
            # Adresse deja saisie sur notre page : Stripe la pre-remplit.
            customer_email=email,
            locale='fr',
            # Le bouton affiche « Payer » plutot que le libelle par defaut.
            submit_type='pay',
            metadata={
                # Marqueur lu par le webhook pour ne pas confondre ce
                # versement avec l'achat d'un pass ou d'un abonnement.
                'kind': 'lesson_payment',
                'label': product_name,
                'payer_name': payer_name,
                **({'cours': str(cours.pk)} if cours else {}),
            },
            custom_text={
                'submit': {'message': 'Un reçu vous sera envoyé par email.'}
            },
        )
    except stripe_error.StripeError as exc:
        logger.error('Versement cours : creation de session refusee par Stripe : %s', exc)
        return JsonResponse(
            {'error': "Le paiement n'a pas pu être initialisé. Réessayez dans un instant."},
            status=502,
        )

    LessonPayment.objects.create(
        amount=amount,
        label=label,
        payer_name=payer_name,
        payer_email=email,
        stripe_session_id=session.id,
        cours=cours,
    )

    return JsonResponse({'url': session.url, 'session_id': session.id})


@api_view(['GET'])
@permission_classes([AllowAny])
def lesson_payment_config(request):
    """Bornes affichees par le formulaire. La verification reste serveur."""
    return Response({
        'min_amount': float(MIN_AMOUNT),
        'max_amount': float(MAX_AMOUNT),
        'currency': 'EUR',
    })


@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LessonPaymentThrottle])
def lesson_payment_create_session(request):
    """Cree une session Stripe Checkout au montant saisi."""
    amount, error = _parse_amount(request.data.get('amount'))
    if error:
        return JsonResponse({'error': error}, status=400)

    payer_name = str(request.data.get('payer_name') or '').strip()[:120]
    if not payer_name:
        return JsonResponse({'error': "Indiquez le nom de l'élève."}, status=400)

    email, error = _parse_email(request.data.get('email'))
    if error:
        return JsonResponse({'error': error}, status=400)

    cours, error = _parse_cours(request.data.get('date_cours'), request.data.get('heure_cours'))
    if error:
        return JsonResponse({'error': error}, status=400)

    # Un seul libelle, repris partout (page Stripe, recu, courriels, admin) :
    # la date et l'heure du cours, puis la precision libre du payeur.
    objet = str(request.data.get('label') or '').strip()[:OBJET_MAX]
    label = f'{cours} — {objet}' if objet else cours

    return ouvrir_paiement(
        amount=amount, label=label, payer_name=payer_name, email=email, cancel_path=CANCEL_PATH
    )


@api_view(['GET'])
@permission_classes([AllowAny])
def lesson_payment_status(request):
    """Etat d'un versement, pour la page de confirmation.

    On interroge Stripe plutot que de se fier a notre base : le webhook peut
    n'etre pas encore arrive quand le client revient de la page de paiement.
    """
    session_id = str(request.GET.get('session_id') or '').strip()
    if not session_id:
        return JsonResponse({'error': 'Session manquante.'}, status=400)

    try:
        payment = LessonPayment.objects.get(stripe_session_id=session_id)
    except LessonPayment.DoesNotExist:
        return JsonResponse({'error': 'Versement introuvable.'}, status=404)

    if payment.status != 'paid':
        try:
            session = stripe.checkout.Session.retrieve(session_id)
            if session.get('payment_status') == 'paid':
                _confirmer_versement(payment, session)
        except stripe_error.StripeError as exc:
            logger.warning('Versement cours : statut Stripe illisible (%s) : %s', session_id, exc)

    return JsonResponse({
        'status': payment.status,
        'paid': payment.status == 'paid',
        'amount': float(payment.amount),
        'label': payment.label,
        'payer_name': payment.payer_name,
        # Jeton du reçu OptiTAB (page /paiement/recu/<jeton>), une fois payé.
        'recu': recu_cours.jeton_recu(payment) if payment.status == 'paid' else None,
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def recu_versement(request, jeton):
    """Reçu d'un versement, pour la page /paiement/recu/<jeton> du site."""
    payment = recu_cours.paiement_du_jeton(jeton)
    if not payment:
        return JsonResponse({'error': 'Reçu introuvable.'}, status=404)
    donnees = recu_cours.donnees_recu(payment)
    donnees.pop('emetteur')  # le site l'affiche depuis sa propre source (legalInfo.js)
    return JsonResponse({'recu': donnees})


@api_view(['GET'])
@permission_classes([AllowAny])
def recu_versement_pdf(request, jeton):
    """Le même reçu en PDF, à télécharger."""
    payment = recu_cours.paiement_du_jeton(jeton)
    if not payment:
        return JsonResponse({'error': 'Reçu introuvable.'}, status=404)
    reponse = HttpResponse(recu_cours.pdf_recu(payment), content_type='application/pdf')
    reponse['Content-Disposition'] = f'attachment; filename="{recu_cours.nom_fichier(payment)}"'
    reponse['Cache-Control'] = 'private, no-store'
    return reponse


def handle_lesson_payment_completed(session):
    """Appele par le webhook sur checkout.session.completed."""
    session_id = session.get('id')
    if not session_id:
        return

    try:
        payment = LessonPayment.objects.get(stripe_session_id=session_id)
    except LessonPayment.DoesNotExist:
        logger.warning('Versement cours : session %s inconnue en base.', session_id)
        return

    _confirmer_versement(payment, session)


@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_lesson_payments(request):
    """Liste des versements, pour le suivi cote administration."""
    queryset = LessonPayment.objects.all()[:200]

    total_paid = sum(
        (p.amount for p in LessonPayment.objects.filter(status='paid')),
        Decimal('0'),
    )

    return Response({
        'total_paid': float(total_paid),
        'payments': [
            {
                'id': p.id,
                'amount': float(p.amount),
                'label': p.label,
                'payer_name': p.payer_name,
                'payer_email': p.payer_email,
                'status': p.status,
                'status_display': p.get_status_display(),
                'created_at': p.created_at.isoformat(),
                'paid_at': p.paid_at.isoformat() if p.paid_at else None,
            }
            for p in queryset
        ],
    })
