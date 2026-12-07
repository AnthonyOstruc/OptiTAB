"""Reçu de paiement OptiTAB d'un cours particulier (PDF et résumé).

Remplace le reçu Stripe, en anglais et sans mise en page à nos couleurs.
Un seul calcul (`donnees_recu`) nourrit le PDF, la page /paiement/recu/<jeton>
du site et le courriel au payeur : les trois disent toujours la même chose.

Le lien du reçu porte un jeton signé (identifiant du versement + signature) :
impossible de deviner celui d'un autre payeur, et rien à enregistrer en base.
"""
import logging
from datetime import timedelta
from pathlib import Path

from django.core import signing
from django.core.cache import cache
from django.utils import timezone

from core.courriels import date_fr, euros, site

from .cours_format import duree_fr, heure_fr, jour_fr

logger = logging.getLogger(__name__)

# Émetteur du reçu. MÊME TEXTE que frontend/src/config/legalInfo.js (source des
# pages légales) : le test test_recu_cours.py vérifie qu'ils ne divergent pas.
EMETTEUR = {
    'marque': 'OptiTAB',
    'raison_sociale': 'Anthony Tabet EI',
    'adresse': '68 rue Haute de Reculée, 49100 Angers, France',
    'siren': '952 986 966',
    'tva': 'TVA non applicable, art. 293 B du CGI',
    'email': 'contact@optitab.net',
    'site': 'www.optitab.net',
}

_SEL = 'optitab.recu-cours'
_DOSSIER_CORE = Path(__file__).resolve().parent.parent / 'core'
_POLICES = _DOSSIER_CORE / 'polices'
_LOGO = _DOSSIER_CORE / 'images' / 'logo-optitab.png'

MARQUES_CARTE = {
    'visa': 'Visa', 'mastercard': 'Mastercard', 'amex': 'American Express',
    'cartes_bancaires': 'CB', 'discover': 'Discover', 'diners': 'Diners Club',
    'jcb': 'JCB', 'unionpay': 'UnionPay',
}


# ---------------------------------------------------------------- jeton et lien
def jeton_recu(paiement):
    return signing.Signer(salt=_SEL).sign(str(paiement.pk))


def paiement_du_jeton(jeton):
    """Versement payé (ou remboursé) désigné par le jeton, sinon None."""
    from .models import LessonPayment

    try:
        identifiant = int(signing.Signer(salt=_SEL).unsign(str(jeton or '')))
    except (signing.BadSignature, ValueError):
        return None
    return (LessonPayment.objects.select_related('cours__eleve', 'cours__professeur')
            .filter(pk=identifiant, status__in=('paid', 'refunded')).first())


def lien_recu(paiement):
    return f'{site()}/paiement/recu/{jeton_recu(paiement)}'


def numero_recu(paiement):
    moment = timezone.localtime(paiement.paid_at or paiement.created_at)
    return f'OPT-{moment.year}-{paiement.pk:05d}'


def nom_fichier(paiement):
    return f'Recu-OptiTAB-{numero_recu(paiement)}.pdf'


# ---------------------------------------------------------------- carte bancaire
def carte_du_paiement(paiement):
    """« Carte Visa •••• 4242 », lu chez Stripe (gardé une journée), ou ''."""
    intention = paiement.stripe_payment_intent_id
    if not intention:
        return ''
    cle = f'recu-carte:{intention}'
    texte = cache.get(cle)
    if texte is not None:
        return texte
    from .stripe_client import stripe, stripe_error

    try:
        pi = stripe.PaymentIntent.retrieve(intention, expand=['latest_charge'])
        carte = (((pi.get('latest_charge') or {}).get('payment_method_details') or {}).get('card') or {})
    except (stripe_error.StripeError, AttributeError, TypeError) as exc:
        logger.info('Reçu cours : carte illisible chez Stripe (%s) : %s', intention, exc)
        return ''
    marque = MARQUES_CARTE.get(carte.get('brand') or '', 'bancaire')
    texte = f'Carte {marque} •••• {carte["last4"]}' if carte.get('last4') else ''
    cache.set(cle, texte, 86400)
    return texte


# ---------------------------------------------------------------- contenu
def _majuscule(texte):
    return texte[:1].upper() + texte[1:]


def donnees_recu(paiement, carte=None):
    """Tout ce qu'affiche le reçu, en texte prêt à l'emploi."""
    cours = paiement.cours
    lignes = []
    professeur = ''
    if cours:
        debut = timezone.localtime(cours.debut)
        fin = debut + timedelta(minutes=cours.duree_minutes)
        lignes = [
            f'{_majuscule(jour_fr(debut.date()))}, de {heure_fr(debut.hour, debut.minute)} '
            f'à {heure_fr(fin.hour, fin.minute)} ({duree_fr(cours.duree_minutes)})',
            cours.get_format_display(),
        ]
        prof = cours.professeur
        professeur = f'{prof.first_name} {prof.last_name}'.strip() if prof else ''
    elif paiement.label:
        lignes = [paiement.label]
    if carte is None:
        carte = carte_du_paiement(paiement)
    return {
        'numero': numero_recu(paiement),
        'montant': euros(paiement.amount),
        'paye_le': date_fr(paiement.paid_at or paiement.created_at, heure=True),
        'rembourse': paiement.status == 'refunded',
        'eleve': paiement.payer_name,
        'payeur': paiement.payer_email,
        'designation': 'Cours particulier',
        'details': lignes,
        'professeur': professeur,
        'moyen': carte or 'Carte bancaire',
        'reference': paiement.stripe_payment_intent_id or '',
        'emetteur': EMETTEUR,
    }


# ---------------------------------------------------------------- PDF
MARINE = (27, 60, 142)
ENCRE = (23, 32, 51)
GRIS = (102, 112, 133)
FILET = (227, 231, 239)
FOND = (245, 247, 251)
FOND_MARINE = (238, 241, 248)
VERT = (59, 133, 68)
ORANGE, FOND_ORANGE = (168, 98, 15), (253, 243, 230)


def pdf_recu(paiement, carte=None):
    """Le reçu en PDF (A4), à nos couleurs. Renvoie des octets."""
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos

    d = donnees_recu(paiement, carte)
    em = d['emetteur']

    pdf = FPDF(format='A4', unit='mm')
    pdf.set_auto_page_break(False)
    pdf.set_margins(18, 18, 18)
    pdf.add_font('M', '', str(_POLICES / 'Montserrat-Medium.ttf'))
    pdf.add_font('M', 'B', str(_POLICES / 'Montserrat-Bold.ttf'))
    pdf.add_font('MS', '', str(_POLICES / 'Montserrat-SemiBold.ttf'))
    pdf.set_title(f'Reçu de paiement {d["numero"]}')
    pdf.set_author(f'{em["marque"]} ({em["raison_sociale"]})')
    pdf.set_creator(em['marque'])
    pdf.set_lang('fr')
    pdf.add_page()

    G, L = 18, 174  # marge gauche, largeur utile
    D = G + L

    def texte(x, y, contenu, taille, couleur=ENCRE, police='M', style='', largeur=0, align='L'):
        pdf.set_font(police, style, taille)
        pdf.set_text_color(*couleur)
        pdf.set_xy(x, y)
        pdf.cell(largeur, taille * 0.45, contenu, align=align)

    def etiquette(x, y, contenu):
        pdf.set_char_spacing(0.6)
        texte(x, y, contenu.upper(), 7.5, GRIS, 'M', 'B')
        pdf.set_char_spacing(0)

    def filet(y, x1=G, x2=D):
        pdf.set_draw_color(*FILET)
        pdf.set_line_width(0.3)
        pdf.line(x1, y, x2, y)

    # Bandeau marine en haut de page.
    pdf.set_fill_color(*MARINE)
    pdf.rect(0, 0, 210, 3, style='F')

    # En-tête : logo à gauche, titre et numéro à droite. Sans logo lisible
    # (fichier absent, ou simple pointeur Git LFS non téléchargé), le nom écrit
    # le remplace : le reçu doit sortir quoi qu'il arrive.
    try:
        pdf.image(str(_LOGO), x=G, y=15, w=46)
    except Exception:
        logger.warning('Reçu cours : logo illisible (%s), nom écrit à la place', _LOGO)
        texte(G, 18, em['marque'], 20, MARINE, 'M', 'B')
    texte(G, 17, 'Reçu de paiement', 19, ENCRE, 'M', 'B', L, 'R')
    texte(G, 27, f'N° {d["numero"]}', 10, GRIS, 'M', '', L, 'R')
    filet(38)

    # Encadré du montant.
    y = 44
    pdf.set_fill_color(*FOND_MARINE)
    pdf.rect(G, y, L, 26, style='F', round_corners=True, corner_radius=3)
    etiquette(G + 8, y + 6, 'Montant payé')
    texte(G + 8, y + 12.5, d['montant'], 22, MARINE, 'M', 'B')
    etiquette(G + 66, y + 6, 'Date du paiement')
    texte(G + 66, y + 13.5, d['paye_le'], 11, ENCRE, 'MS')
    # Pastille d'état, blanc sur couleur pleine : lisible même imprimée.
    statut, couleur = ('REMBOURSÉ', ORANGE) if d['rembourse'] else ('PAYÉ', VERT)
    pdf.set_font('M', 'B', 8.5)
    pdf.set_char_spacing(0.8)
    largeur = pdf.get_string_width(statut) + 10
    pdf.set_fill_color(*couleur)
    # Rayon < moitié de la hauteur : au-delà, fpdf2 le divise (coins presque carrés).
    pdf.rect(D - 8 - largeur, y + 9, largeur, 8, style='F', round_corners=True, corner_radius=3.9)
    texte(D - 8 - largeur, y + 11.1, statut, 8.5, (255, 255, 255), 'M', 'B', largeur, 'C')
    pdf.set_char_spacing(0)

    # Émis par / Payé par.
    y = 80
    colonne = (L - 10) / 2
    etiquette(G, y, 'Émis par')
    etiquette(G + colonne + 10, y, 'Payé par')
    emis = [(em['marque'], 'B'), (em['raison_sociale'], ''), *[(ligne.strip(), '') for ligne in em['adresse'].split(',', 1)],
            (f'SIREN {em["siren"]}', ''), (em['email'], '')]
    paye = [(d['payeur'] or 'Adresse non communiquée', 'B')]
    if d['eleve']:
        paye.append((f'Élève : {d["eleve"]}', ''))
    if d['professeur']:
        paye.append((f'Professeur : {d["professeur"]}', ''))
    for i, (ligne, style) in enumerate(emis):
        texte(G, y + 6 + i * 5.2, ligne, 9.5, ENCRE if style else GRIS, 'M', style, colonne)
    for i, (ligne, style) in enumerate(paye):
        texte(G + colonne + 10, y + 6 + i * 5.2, ligne, 9.5, ENCRE if style else GRIS, 'M', style, colonne)

    # Détail.
    y = 124
    pdf.set_fill_color(*FOND)
    pdf.rect(G, y, L, 9, style='F', round_corners=True, corner_radius=2)
    etiquette(G + 5, y + 3, 'Désignation')
    pdf.set_char_spacing(0.6)
    texte(G, y + 3, 'MONTANT', 7.5, GRIS, 'M', 'B', L - 5, 'R')
    pdf.set_char_spacing(0)
    y += 14
    texte(G + 5, y, d['designation'], 11, ENCRE, 'MS')
    texte(G, y, d['montant'], 11, ENCRE, 'MS', '', L - 5, 'R')
    pdf.set_font('M', '', 9.5)
    pdf.set_text_color(*GRIS)
    pdf.set_xy(G + 5, y + 6.5)
    for ligne in d['details']:
        pdf.multi_cell(L - 50, 5, ligne, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_x(G + 5)
    y = max(pdf.get_y(), y + 8) + 5
    filet(y)

    # Totaux.
    y += 7
    texte(G + 92, y, 'Total payé', 11, ENCRE, 'M', 'B')
    texte(G, y, d['montant'], 13, MARINE, 'M', 'B', L - 5, 'R')
    texte(G, y + 8, em['tva'], 8.5, GRIS, 'M', '', L - 5, 'R')

    # Paiement.
    y += 22
    etiquette(G, y, 'Moyen de paiement')
    texte(G, y + 6, f'{d["moyen"]} · paiement en ligne sécurisé par Stripe', 9.5, ENCRE)
    if d['reference']:
        texte(G, y + 11.5, f'Référence de la transaction : {d["reference"]}', 8.5, GRIS)
    if d['rembourse']:
        y += 22
        pdf.set_fill_color(*FOND_ORANGE)
        pdf.rect(G, y, L, 11, style='F', round_corners=True, corner_radius=2)
        texte(G + 5, y + 3.6, 'Ce paiement a été remboursé en totalité.', 9.5, ORANGE, 'MS')

    # Pied de page.
    filet(265)
    texte(G, 270, 'Merci pour votre confiance !', 10, MARINE, 'MS', '', L, 'C')
    texte(G, 277, f'{em["marque"]} · {em["raison_sociale"]} · {em["adresse"]} · SIREN {em["siren"]}', 7.5, GRIS, 'M', '', L, 'C')
    texte(G, 281.5, f'{em["tva"]} · {em["site"]} · {em["email"]}', 7.5, GRIS, 'M', '', L, 'C')

    return bytes(pdf.output())
