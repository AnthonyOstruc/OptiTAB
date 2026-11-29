"""
Espace professeur.

Un professeur (administrateur, ou personne autorisée par un administrateur)
suit le travail des élèves et peut corriger le statut d'un exercice.

GET    /api/users/prof/eleves/?q=                                  -> liste des élèves
GET    /api/users/prof/eleves/<id>/chapitres/<notion_id>/          -> exercices du chapitre + statut de l'élève
PUT    /api/users/prof/eleves/<id>/exercices/<exercice_id>/statut/ -> { status: acquired | not_acquired | null }
GET    /api/users/prof/exercices/<exercice_id>/                    -> énoncé, corrigé et figures d'un exercice

Réservé aux administrateurs :
GET    /api/users/prof/acces/            -> personnes ayant l'espace professeur
POST   /api/users/prof/acces/            -> { email } ouvre l'espace à ce compte
DELETE /api/users/prof/acces/<user_id>/  -> retire l'accès
"""
import logging

from django.db.models import Count, F, Max, Q
from rest_framework import status
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.views import APIView

from core.services import ResponseService
from curriculum.models import Exercice, Notion
from suivis.models import SuiviExercice
from users.acces_suivi import est_admin, est_professeur
from users.models import CustomUser, Professeur

logger = logging.getLogger(__name__)

ELEVES_MAX = 60


class EstProfesseur(BasePermission):
    message = "Espace réservé aux professeurs."

    def has_permission(self, request, view):
        return est_professeur(request.user)


class EstAdministrateur(BasePermission):
    message = "Réservé aux administrateurs."

    def has_permission(self, request, view):
        return est_admin(request.user)


def _iso(value):
    return value.isoformat() if value else None


def _eleve(child_id):
    return (
        CustomUser.objects.select_related('niveau_pays')
        .filter(id=child_id, is_staff=False, is_superuser=False)
        .exclude(role='parent')
        .first()
    )


class ProfElevesView(APIView):
    """Liste des élèves, les plus récemment actifs d'abord. Recherche par nom ou e-mail."""
    permission_classes = [IsAuthenticated, EstProfesseur]

    def get(self, request):
        q = (request.query_params.get('q') or '').strip()
        eleves = CustomUser.objects.filter(is_active=True, is_staff=False, is_superuser=False).exclude(role='parent')
        for mot in q.split()[:4]:
            eleves = eleves.filter(
                Q(first_name__icontains=mot) | Q(last_name__icontains=mot) | Q(email__icontains=mot)
            )
        total = eleves.count()
        eleves = (
            eleves.select_related('niveau_pays')
            .annotate(
                faits=Count('suiviexercice', distinct=True),
                acquis=Count('suiviexercice', filter=Q(suiviexercice__est_correct=True), distinct=True),
                derniere=Max('suiviexercice__date_modification'),
            )
            .order_by(F('derniere').desc(nulls_last=True), '-date_joined')[:ELEVES_MAX]
        )
        avec_email = est_admin(request.user)
        data = [
            {
                'id': e.id,
                'first_name': e.first_name,
                'last_name': e.last_name,
                'email': e.email if avec_email else None,
                'niveau': getattr(e.niveau_pays, 'nom', None),
                'faits': e.faits,
                'acquis': e.acquis,
                'a_revoir': max(0, e.faits - e.acquis),
                'derniere_activite': _iso(e.derniere),
            }
            for e in eleves
        ]
        return ResponseService.success(message="Élèves récupérés", data={'eleves': data, 'total': total})


class ProfChapitreView(APIView):
    """Exercices d'un chapitre, avec le statut de l'élève pour chacun."""
    permission_classes = [IsAuthenticated, EstProfesseur]

    def get(self, request, child_id: int, notion_id: int):
        if not _eleve(child_id):
            return ResponseService.error(message="Élève introuvable", status_code=status.HTTP_404_NOT_FOUND)
        notion = Notion.objects.filter(id=notion_id).first()
        if not notion:
            return ResponseService.error(message="Chapitre introuvable", status_code=status.HTTP_404_NOT_FOUND)
        exercices = list(
            Exercice.objects.filter(notion_id=notion_id, est_actif=True)
            .order_by('id')
            .values('id', 'titre', 'difficulty')
        )
        suivis = {
            s['exercice_id']: s
            for s in SuiviExercice.objects.filter(user_id=child_id, exercice__notion_id=notion_id)
            .values('exercice_id', 'est_correct', 'date_modification')
        }
        from users.views.devoirs_views import devoirs_par_exercice
        devoirs = devoirs_par_exercice(child_id, [ex['id'] for ex in exercices])
        data = []
        for numero, ex in enumerate(exercices, start=1):
            s = suivis.get(ex['id'])
            data.append({
                'a_faire': devoirs.get(ex['id']),
                'id': ex['id'],
                'numero': numero,
                'titre': ex['titre'],
                'difficulty': ex['difficulty'],
                'status': None if s is None else ('acquired' if s['est_correct'] else 'not_acquired'),
                'quand': _iso(s['date_modification']) if s else None,
            })
        return ResponseService.success(
            message="Exercices récupérés",
            data={'notion': {'id': notion.id, 'titre': notion.titre}, 'exercices': data},
        )


class ProfExerciceView(APIView):
    """Énoncé, corrigé et figures d'un exercice : le professeur le lit avant de le donner."""
    permission_classes = [IsAuthenticated, EstProfesseur]

    def get(self, request, exercice_id: int):
        from curriculum.serializers import ExerciceSerializer
        exercice = (
            Exercice.objects.filter(id=exercice_id, est_actif=True)
            .select_related('notion').prefetch_related('images').first()
        )
        if not exercice:
            return ResponseService.error(message="Exercice introuvable", status_code=status.HTTP_404_NOT_FOUND)
        data = dict(ExerciceSerializer(exercice, context={'request': request}).data)
        data['notion_titre'] = getattr(exercice.notion, 'titre', None)
        return ResponseService.success(message="Exercice récupéré", data=data)


class ProfStatutExerciceView(APIView):
    """Le professeur fixe le statut d'un exercice pour un élève (ou l'efface)."""
    permission_classes = [IsAuthenticated, EstProfesseur]

    def put(self, request, child_id: int, exercice_id: int):
        statut = request.data.get('status')
        if statut not in ('acquired', 'not_acquired', None, ''):
            return ResponseService.error(message="Statut invalide", status_code=status.HTTP_400_BAD_REQUEST)
        eleve = _eleve(child_id)
        if not eleve:
            return ResponseService.error(message="Élève introuvable", status_code=status.HTTP_404_NOT_FOUND)
        if not Exercice.objects.filter(id=exercice_id).exists():
            return ResponseService.error(message="Exercice introuvable", status_code=status.HTTP_404_NOT_FOUND)

        if not statut:
            SuiviExercice.objects.filter(user=eleve, exercice_id=exercice_id).delete()
        else:
            acquis = statut == 'acquired'
            SuiviExercice.objects.update_or_create(
                user=eleve,
                exercice_id=exercice_id,
                defaults={
                    'reponse_donnee': statut,
                    'est_correct': acquis,
                    'points_obtenus': 1 if acquis else 0,
                },
            )
        logger.info(
            "Professeur %s : exercice %s de l'élève %s -> %s",
            request.user.id, exercice_id, eleve.id, statut or 'effacé',
        )
        return ResponseService.success(message="Statut enregistré", data={'exercice_id': exercice_id, 'status': statut or None})


def _acces_payload(acces: Professeur):
    u = acces.user
    return {
        'user_id': u.id,
        'first_name': u.first_name,
        'last_name': u.last_name,
        'email': u.email,
        'depuis': _iso(acces.created_at),
    }


class ProfAccesView(APIView):
    """Administrateur : qui a l'espace professeur ? Ouvrir l'accès à un compte par son e-mail."""
    permission_classes = [IsAuthenticated, EstAdministrateur]

    def get(self, request):
        acces = Professeur.objects.select_related('user')
        admins = CustomUser.objects.filter(Q(is_staff=True) | Q(is_superuser=True), is_active=True).order_by('first_name')
        return ResponseService.success(
            message="Accès récupérés",
            data={
                'professeurs': [_acces_payload(a) for a in acces],
                'administrateurs': [
                    {'user_id': a.id, 'first_name': a.first_name, 'last_name': a.last_name, 'email': a.email}
                    for a in admins
                ],
            },
        )

    def post(self, request):
        email = str(request.data.get('email') or '').strip()
        if not email or '@' not in email:
            return ResponseService.error(message="Indiquez une adresse e-mail valide.", status_code=status.HTTP_400_BAD_REQUEST)
        user = CustomUser.objects.filter(email__iexact=email).first()
        if not user:
            return ResponseService.error(
                message="Aucun compte OptiTAB avec cette adresse. La personne doit d'abord créer son compte, puis vous pourrez lui ouvrir l'espace professeur.",
                status_code=status.HTTP_404_NOT_FOUND,
            )
        if est_admin(user):
            return ResponseService.error(
                message="Ce compte est administrateur : il a déjà l'espace professeur.",
                status_code=status.HTTP_400_BAD_REQUEST,
            )
        acces, cree = Professeur.objects.get_or_create(user=user, defaults={'ajoute_par': request.user})
        if not cree:
            return ResponseService.error(
                message="Ce compte a déjà l'espace professeur.", status_code=status.HTTP_400_BAD_REQUEST
            )
        if user.role != 'teacher':
            user.role = 'teacher'
            user.save(update_fields=['role'])
        return ResponseService.success(
            message="Espace professeur ouvert", data=_acces_payload(acces), status_code=status.HTTP_201_CREATED
        )


class ProfAccesDetailView(APIView):
    permission_classes = [IsAuthenticated, EstAdministrateur]

    def delete(self, request, user_id: int):
        acces = Professeur.objects.select_related('user').filter(user_id=user_id).first()
        if not acces:
            return ResponseService.error(message="Accès introuvable", status_code=status.HTTP_404_NOT_FOUND)
        user = acces.user
        acces.delete()
        if user.role == 'teacher':
            user.role = 'student'
            user.save(update_fields=['role'])
        return ResponseService.success(message="Accès retiré")
