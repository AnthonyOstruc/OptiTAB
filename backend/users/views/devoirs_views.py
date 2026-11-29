"""
Exercices à faire : le professeur choisit des exercices pour un élève, qui
reçoit une notification sur le site et un e-mail, et les retrouve sur son
accueil.

POST   /api/users/prof/eleves/<id>/devoirs/                -> { exercice_ids: [...], message? }
DELETE /api/users/prof/eleves/<id>/devoirs/<exercice_id>/  -> retire un exercice de la liste
GET    /api/users/prof/eleves/<id>/devoirs/                -> exercices donnés à cet élève
GET    /api/users/me/devoirs/                              -> exercices à faire de l'élève connecté

Un exercice est « fait » dès qu'un statut (acquis / à revoir) lui est donné
après la date où il a été demandé.
"""
import logging
from datetime import timedelta
from html import escape

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from core.services import ResponseService
from curriculum.models import Exercice
from suivis.models import SuiviExercice
from users.models import ExerciceAFaire, UserNotification
from users.views.professeur_views import EstProfesseur, _eleve, _iso

logger = logging.getLogger(__name__)

DEVOIRS_MAX = 30
FAITS_VISIBLES_JOURS = 7


def _faits(eleve_id, devoirs):
    """Ids des exercices dont le statut a été donné après la demande."""
    suivis = dict(
        SuiviExercice.objects.filter(user_id=eleve_id, exercice_id__in=[d.exercice_id for d in devoirs])
        .values_list('exercice_id', 'date_modification')
    )
    return {
        d.exercice_id: suivis[d.exercice_id]
        for d in devoirs
        if d.exercice_id in suivis and suivis[d.exercice_id] and suivis[d.exercice_id] >= d.donne_le
    }


def devoirs_par_exercice(eleve_id, exercice_ids):
    """Pour la vue professeur : exercice_id -> { donne_le, fait }."""
    devoirs = list(ExerciceAFaire.objects.filter(eleve_id=eleve_id, exercice_id__in=exercice_ids))
    faits = _faits(eleve_id, devoirs)
    return {d.exercice_id: {'donne_le': _iso(d.donne_le), 'fait': d.exercice_id in faits} for d in devoirs}


def _lien_exercice(notion_id, exercice_id):
    base = getattr(settings, 'FRONTEND_BASE_URL', None) or getattr(settings, 'FRONTEND_URL', '') or ''
    return f"{base.rstrip('/')}/chapitre/{notion_id}?onglet=exercices&ex={exercice_id}"


def _envoyer_email(eleve, professeur, exercices, message):
    """E-mail à l'élève : la liste des exercices, chacun avec son lien. Jamais bloquant."""
    try:
        prenom_prof = (professeur.first_name or 'Ton professeur').strip()
        n = len(exercices)
        sujet = f"{prenom_prof} t'a donné {n} exercice{'s' if n > 1 else ''} à faire sur OptiTAB"
        base = (getattr(settings, 'FRONTEND_BASE_URL', None) or getattr(settings, 'FRONTEND_URL', '') or '').rstrip('/')

        lignes_txt, lignes_html = [], []
        for ex in exercices:
            lien = _lien_exercice(ex.notion_id, ex.id)
            chapitre = getattr(ex.notion, 'titre', '') or ''
            lignes_txt.append(f"- {ex.titre} ({chapitre})\n  {lien}")
            lignes_html.append(
                f'<tr><td style="padding:12px 0;border-bottom:1px solid #e3e7ef;">'
                f'<a href="{escape(lien)}" style="font-weight:700;color:#1b3c8e;text-decoration:none;">{escape(ex.titre)}</a>'
                f'<br><span style="font-size:13px;color:#667085;">{escape(chapitre)}</span></td></tr>'
            )
        mot_txt = f"\nSon message : {message}\n" if message else ''
        mot_html = (
            f'<p style="margin:0 0 20px;padding:12px 14px;border-radius:12px;background:#eef1f8;color:#1b3c8e;">'
            f'{escape(message)}</p>' if message else ''
        )
        texte = (
            f"Bonjour {eleve.first_name},\n\n{prenom_prof} t'a donné {n} exercice{'s' if n > 1 else ''} à faire :\n\n"
            + "\n".join(lignes_txt) + f"\n{mot_txt}\nTu les retrouves aussi sur ton accueil : {base}/dashboard\n\nL'équipe OptiTAB"
        )
        html = f"""<div style="font-family:Arial,Helvetica,sans-serif;max-width:560px;margin:0 auto;padding:24px;color:#172033;">
<p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#1b3c8e;">OptiTAB</p>
<h1 style="margin:0 0 14px;font-size:22px;">Bonjour {escape(eleve.first_name or '')},</h1>
<p style="margin:0 0 18px;font-size:16px;line-height:1.5;">{escape(prenom_prof)} t’a donné <strong>{n} exercice{'s' if n > 1 else ''} à faire</strong>.</p>
{mot_html}
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin:0 0 24px;font-size:15px;">{''.join(lignes_html)}</table>
<p style="margin:0 0 24px;"><a href="{escape(base)}/dashboard" style="display:inline-block;padding:13px 22px;border-radius:12px;background:#1b3c8e;color:#fff;font-weight:700;text-decoration:none;">Voir mes exercices à faire</a></p>
<p style="margin:0;font-size:13px;color:#667085;">L’équipe OptiTAB</p>
</div>"""
        mail = EmailMultiAlternatives(sujet, texte, settings.DEFAULT_FROM_EMAIL, [eleve.email])
        mail.attach_alternative(html, "text/html")
        mail.send(fail_silently=False)
        return True
    except Exception:
        logger.exception("E-mail « exercices à faire » non envoyé à l'élève %s", getattr(eleve, 'id', '?'))
        return False


def _liste_devoirs(eleve_id):
    """Exercices donnés à un élève : ceux qui restent, puis ceux faits ces derniers jours."""
    devoirs = list(
        ExerciceAFaire.objects.filter(eleve_id=eleve_id, exercice__est_actif=True)
        .select_related('exercice', 'exercice__notion', 'donne_par')
    )
    faits = _faits(eleve_id, devoirs)
    limite = timezone.now() - timedelta(days=FAITS_VISIBLES_JOURS)
    data = []
    for d in devoirs:
        fait_le = faits.get(d.exercice_id)
        if fait_le and fait_le < limite:
            continue
        data.append({
            'exercice_id': d.exercice_id,
            'titre': d.exercice.titre,
            'difficulty': d.exercice.difficulty,
            'notion_id': d.exercice.notion_id,
            'notion': getattr(d.exercice.notion, 'titre', None),
            'professeur': (getattr(d.donne_par, 'first_name', '') or '').strip() or None,
            'message': d.message,
            'donne_le': _iso(d.donne_le),
            'fait': bool(fait_le),
            'fait_le': _iso(fait_le),
        })
    data.sort(key=lambda x: (x['fait'], x['notion_id'] or 0, x['exercice_id']))
    return {'devoirs': data, 'restants': sum(1 for x in data if not x['fait'])}


class ProfDevoirsView(APIView):
    """Le professeur voit les exercices donnés à un élève, et lui en donne."""
    permission_classes = [IsAuthenticated, EstProfesseur]

    def get(self, request, child_id: int):
        if not _eleve(child_id):
            return ResponseService.error(message="Élève introuvable", status_code=status.HTTP_404_NOT_FOUND)
        return ResponseService.success(message="Exercices donnés récupérés", data=_liste_devoirs(child_id))

    def post(self, request, child_id: int):
        eleve = _eleve(child_id)
        if not eleve:
            return ResponseService.error(message="Élève introuvable", status_code=status.HTTP_404_NOT_FOUND)
        try:
            ids = list(dict.fromkeys(int(i) for i in (request.data.get('exercice_ids') or [])))
        except (TypeError, ValueError):
            ids = []
        if not ids:
            return ResponseService.error(message="Choisissez au moins un exercice.", status_code=status.HTTP_400_BAD_REQUEST)
        if len(ids) > DEVOIRS_MAX:
            return ResponseService.error(
                message=f"Pas plus de {DEVOIRS_MAX} exercices à la fois.", status_code=status.HTTP_400_BAD_REQUEST
            )
        message = str(request.data.get('message') or '').strip()[:500]

        exercices = list(
            Exercice.objects.filter(id__in=ids, est_actif=True).select_related('notion').order_by('notion_id', 'id')
        )
        if not exercices:
            return ResponseService.error(message="Exercices introuvables.", status_code=status.HTTP_404_NOT_FOUND)

        maintenant = timezone.now()
        for ex in exercices:
            ExerciceAFaire.objects.update_or_create(
                eleve=eleve,
                exercice=ex,
                defaults={'donne_par': request.user, 'message': message, 'donne_le': maintenant},
            )

        n = len(exercices)
        prenom_prof = (request.user.first_name or 'Ton professeur').strip()
        premier = exercices[0]
        UserNotification.objects.create(
            user=eleve,
            type='homework',
            title=f"{n} exercice{'s' if n > 1 else ''} à faire",
            message=(
                f"{prenom_prof} t'a donné {n} exercice{'s' if n > 1 else ''} à faire."
                + (f" « {message} »" if message else '')
            ),
            data={
                'lien': '/dashboard#a-faire',
                'exercice_ids': [ex.id for ex in exercices],
                'notion_id': premier.notion_id,
                'professeur': prenom_prof,
            },
        )
        email_envoye = _envoyer_email(eleve, request.user, exercices, message)
        logger.info("Professeur %s : %s exercice(s) donné(s) à l'élève %s", request.user.id, n, eleve.id)
        return ResponseService.success(
            message="Exercices envoyés",
            data={'nombre': n, 'email_envoye': email_envoye},
            status_code=status.HTTP_201_CREATED,
        )


class ProfDevoirDetailView(APIView):
    permission_classes = [IsAuthenticated, EstProfesseur]

    def delete(self, request, child_id: int, exercice_id: int):
        supprimes, _ = ExerciceAFaire.objects.filter(eleve_id=child_id, exercice_id=exercice_id).delete()
        if not supprimes:
            return ResponseService.error(message="Cet exercice n'était pas donné à faire.", status_code=status.HTTP_404_NOT_FOUND)
        return ResponseService.success(message="Exercice retiré de la liste")


class MesDevoirsView(APIView):
    """Exercices à faire de l'élève : ceux qui restent, puis ceux faits ces derniers jours."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return ResponseService.success(message="Exercices à faire récupérés", data=_liste_devoirs(request.user.id))
