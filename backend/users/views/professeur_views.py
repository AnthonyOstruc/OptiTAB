"""
Espace professeur.

Un professeur (administrateur, ou personne autorisée par un administrateur)
suit le travail des élèves et peut corriger le statut d'un exercice.

GET    /api/users/prof/eleves/?q=&acces=&niveau=&inscrit=&activite=&tri=&limite=
                                                                   -> liste des élèves (filtres, tri)
GET    /api/users/prof/eleves/<id>/chapitres/<notion_id>/          -> exercices du chapitre + statut de l'élève
PUT    /api/users/prof/eleves/<id>/exercices/<exercice_id>/statut/ -> { status: acquired | not_acquired | null }
GET    /api/users/prof/exercices/<exercice_id>/                    -> énoncé, corrigé et figures d'un exercice

Réservé aux administrateurs :
GET    /api/users/prof/acces/            -> personnes ayant l'espace professeur
POST   /api/users/prof/acces/            -> { email } ouvre l'espace à ce compte
DELETE /api/users/prof/acces/<user_id>/  -> retire l'accès
"""
import logging
from datetime import timedelta

from django.db.models import Count, F, Max, Q
from django.db.models.functions import Lower
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.views import APIView

from core.services import ResponseService
from curriculum.models import Exercice, Notion
from pays.models import Niveau
from suivis.models import SuiviExercice
from users.acces_suivi import est_admin, est_professeur
from users.models import CustomUser, Professeur

logger = logging.getLogger(__name__)

ELEVES_MAX = 60       # élèves renvoyés par défaut
ELEVES_LIMITE = 300   # au plus, avec « Afficher plus »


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


def ids_avec_acces(eleves):
    """Identifiants des élèves qui ont un accès payant ou offert en cours.

    Même règle que `acces_local_actif` (fiche parent), calculée en quelques
    requêtes pour toute la liste : pass en cours, abonnement actif (propriété
    `is_active` : statut ET dates), accès offert par l'administration.
    """
    from subscriptions.models import AccessPass, UserSubscription
    from subscriptions.permissions import user_has_manual_access_for_level

    ids = set(
        AccessPass.objects.filter(user__in=eleves, ends_at__gt=timezone.now(), is_revoked=False)
        .values_list('user_id', flat=True)
    )
    ids |= {
        s.user_id
        for s in UserSubscription.objects.filter(user__in=eleves).exclude(user_id__in=ids)
        .only('user_id', 'status', 'cancel_at_period_end', 'current_period_start', 'current_period_end')
        if s.is_active
    }
    offerts = eleves.filter(Q(has_complimentary_access=True) | Q(complimentary_access_levels__isnull=False)).distinct()
    ids |= {u.id for u in offerts.exclude(id__in=ids) if user_has_manual_access_for_level(u)}
    return ids


# Tris proposés : clé reçue -> ordre SQL (l'activité, inconnue pour un élève
# qui n'a encore rien fait, passe toujours en dernier).
TRIS = {
    'activite': (F('derniere').desc(nulls_last=True), '-date_joined'),
    'inscription': ('-date_joined',),
    'nom': (Lower('first_name'), Lower('last_name'), 'id'),
    'exercices': ('-faits', F('derniere').desc(nulls_last=True)),
}


def _entier(valeur, defaut=None):
    try:
        return int(valeur)
    except (TypeError, ValueError):
        return defaut


class ProfElevesView(APIView):
    """Liste des élèves, avec recherche, filtres et tri.

    Paramètres (tous facultatifs) :
      q        nom, prénom ou e-mail
      acces    actif | sans          (abonnement, pass ou accès offert en cours)
      niveau   id de la classe
      inscrit  7 | 30 | 365          (inscrits depuis moins de N jours)
      activite 7 | 30 | inactifs | jamais
      tri      activite (défaut) | inscription | nom | exercices
      limite   nombre d'élèves renvoyés (60 par défaut, 300 au plus)
    """
    permission_classes = [IsAuthenticated, EstProfesseur]

    def get(self, request):
        p = request.query_params
        maintenant = timezone.now()
        tous = CustomUser.objects.filter(is_active=True, is_staff=False, is_superuser=False).exclude(role='parent')
        eleves = tous

        q = (p.get('q') or '').strip()
        for mot in q.split()[:4]:
            eleves = eleves.filter(
                Q(first_name__icontains=mot) | Q(last_name__icontains=mot) | Q(email__icontains=mot)
            )

        niveau = _entier(p.get('niveau'))
        if niveau:
            eleves = eleves.filter(niveau_pays_id=niveau)

        inscrit = _entier(p.get('inscrit'))
        if inscrit in (7, 30, 365):
            eleves = eleves.filter(date_joined__gte=maintenant - timedelta(days=inscrit))

        eleves = eleves.annotate(
            faits=Count('suiviexercice', distinct=True),
            acquis=Count('suiviexercice', filter=Q(suiviexercice__est_correct=True), distinct=True),
            derniere=Max('suiviexercice__date_modification'),
        )
        activite = p.get('activite') or ''
        if activite in ('7', '30'):
            eleves = eleves.filter(derniere__gte=maintenant - timedelta(days=int(activite)))
        elif activite == 'inactifs':
            eleves = eleves.filter(Q(derniere__lt=maintenant - timedelta(days=30)) | Q(derniere__isnull=True))
        elif activite == 'jamais':
            eleves = eleves.filter(derniere__isnull=True)

        # L'accès se lit en Python (règle de dates de l'abonnement) : on calcule
        # l'ensemble des élèves concernés une fois, puis on filtre par identifiant.
        avec_acces = ids_avec_acces(tous)
        acces = p.get('acces') or ''
        if acces == 'actif':
            eleves = eleves.filter(id__in=avec_acces)
        elif acces == 'sans':
            eleves = eleves.exclude(id__in=avec_acces)

        total = eleves.count()
        limite = min(max(_entier(p.get('limite'), ELEVES_MAX), 1), ELEVES_LIMITE)
        tri = TRIS.get(p.get('tri') or 'activite', TRIS['activite'])
        eleves = eleves.select_related('niveau_pays').order_by(*tri)[:limite]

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
                'inscrit_le': _iso(e.date_joined),
                'has_access': e.id in avec_acces,
            }
            for e in eleves
        ]
        # Classes présentes parmi les élèves, pour la liste « Classe » du filtre.
        niveaux = (
            Niveau.objects.filter(id__in=tous.exclude(niveau_pays=None).values('niveau_pays_id'))
            .select_related('pays').order_by('pays__nom', 'ordre', 'nom')
        )
        plusieurs_pays = len({n.pays_id for n in niveaux}) > 1
        return ResponseService.success(message="Élèves récupérés", data={
            'eleves': data,
            'total': total,
            'niveaux': [
                {'id': n.id, 'nom': f'{n.nom} · {n.pays.nom}' if plusieurs_pays else n.nom}
                for n in niveaux
            ],
        })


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
