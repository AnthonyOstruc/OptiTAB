"""
Progression par chapitre (lecture seule) pour le nouvel espace élève et parent.

GET /api/users/me/progression/                    -> élève connecté
GET /api/users/children/<child_id>/progression/   -> parent d'un enfant lié (lien accepté)
                                                     ou professeur

Pour chaque chapitre (notion) de la classe de l'élève : nombre d'exercices
publiés, exercices faits, acquis et à revoir, date de la dernière activité.
Ajoute la liste des derniers exercices « à revoir » et le dernier chapitre
travaillé, pour proposer « Reprendre où tu t'es arrêté ».

Quiz de chapitre : chaque chapitre a 3 quiz de 5 questions (numéros 1, 2, 3) et
un exercice complet (numéro 4) ; consigne du 2026-12-02. Pour chaque chapitre, `quiz` donne la note de chaque
quiz (`par_quiz` : dernière, meilleure, passages) et, pour le chapitre, la
moyenne des dernières notes des quiz passés (`derniere`) et des meilleures
(`meilleure`) ; `quiz_recents` liste les derniers quiz passés.
POST /api/users/me/quiz-resultats/  -> enregistre la note d'un quiz complet.
XP (barème dans users/xp.py) : 2 par bonne réponse de PLUS que la meilleure note
du quiz (donc toutes au premier passage), +5 au premier sans-faute ; refaire un
quiz sans progresser ne rapporte rien. `assiduite` : objectif du jour, série,
semaine, niveau et badges (élève, parents, professeur).
"""
from decimal import Decimal, ROUND_HALF_UP

from django.db import transaction
from django.db.models import Count, Max, Q
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from core.services import ResponseService
from curriculum.models import Exercice, Notion
from suivis.models import ResultatQuizChapitre, SuiviExercice
from users.acces_suivi import peut_suivre
from users.models import CustomUser, UserNotification
from users.xp import (
    EPREUVE_MAITRISE, EPREUVE_NUMERO, QUIZ_XP_PAR_BONNE, QUIZ_XP_SANS_FAUTE, ajouter_xp, bilan_assiduite,
)

A_REVOIR_MAX = 8
QUIZ_RECENTS_MAX = 6
# Taille d'un quiz de chapitre (consigne du 2026-12-02, frontend/cours/format_v1/QUIZ.md) :
# quiz 1 à 3 = 5 questions, épreuve de synthèse (n° 4) = 6 à 10 questions. Les quiz sont
# corrigés dans le navigateur : le serveur refuse au-delà, pour qu'un envoi trafiqué ne
# rapporte jamais plus d'XP qu'un passage honnête.
QUIZ_QUESTIONS_MAX = {1: 5, 2: 5, 3: 5, 4: 10}
QUIZ_NUMEROS = tuple(QUIZ_QUESTIONS_MAX)


def _iso(value):
    return value.isoformat() if value else None


def _moyenne(valeurs):
    return float((Decimal(str(sum(valeurs))) / Decimal(len(valeurs))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


def _bilan_quiz_chapitre(quizs):
    """Résumé d'un chapitre à partir de ses quiz passés ({numéro: {...}})."""
    numeros = sorted(quizs)
    a_revoir = []
    for num in numeros:
        for nom in quizs[num]['a_revoir']:
            if nom not in a_revoir:
                a_revoir.append(nom)
    return {
        'derniere': _moyenne([quizs[num]['derniere'] for num in numeros]),
        'meilleure': _moyenne([quizs[num]['meilleure'] for num in numeros]),
        'essais': sum(quizs[num]['essais'] for num in numeros),
        'quand': max(quizs[num]['quand'] for num in numeros),
        'a_revoir': a_revoir,
        'faits': numeros,
        'par_quiz': {str(num): quizs[num] for num in numeros},
    }


def build_progression(user):
    niveau = getattr(user, 'niveau_pays', None)
    pays = getattr(user, 'pays', None)

    notions_qs = Notion.objects.filter(est_actif=True, theme__est_actif=True)
    if niveau:
        notions_qs = notions_qs.filter(theme__contexte__niveau=niveau)
    elif pays:
        notions_qs = notions_qs.filter(theme__contexte__niveau__pays=pays)
    else:
        notions_qs = notions_qs.none()

    notions = list(
        notions_qs
        .order_by('theme__matiere__ordre', 'theme__ordre', 'theme__titre', 'ordre', 'titre')
        .values('id', 'titre', 'ordre', 'theme_id', 'theme__titre', 'theme__ordre',
                'theme__matiere_id', 'theme__matiere__titre')
    )
    notion_ids = [n['id'] for n in notions]

    totals = dict(
        Exercice.objects
        .filter(notion_id__in=notion_ids, est_actif=True)
        .values('notion_id')
        .annotate(n=Count('id'))
        .values_list('notion_id', 'n')
    )

    suivis = SuiviExercice.objects.filter(user=user, exercice__notion_id__in=notion_ids)
    stats = {
        row['exercice__notion_id']: row
        for row in suivis.values('exercice__notion_id').annotate(
            faits=Count('id'),
            acquis=Count('id', filter=Q(est_correct=True)),
            derniere=Max('date_modification'),
        )
    }

    # Quiz de chapitre : pour chaque quiz (1, 2, 3), dernière note, meilleure note,
    # passages ; pour le chapitre, moyennes des quiz passés.
    par_notion = {}
    resultats = (
        ResultatQuizChapitre.objects.filter(user=user, notion_id__in=notion_ids)
        .order_by('-date_creation')
        .values('notion_id', 'numero', 'note', 'date_creation', 'parties')
    )
    for r in resultats:
        quizs = par_notion.setdefault(r['notion_id'], {})
        q = quizs.get(r['numero'])
        note = float(r['note'])
        if q is None:
            quizs[r['numero']] = {
                'derniere': note,
                'meilleure': note,
                'essais': 1,
                'quand': _iso(r['date_creation']),
                'a_revoir': [p.get('nom') for p in (r['parties'] or []) if p.get('etat') != 'acquis'],
            }
        else:
            q['meilleure'] = max(q['meilleure'], note)
            q['essais'] += 1
    quiz = {nid: _bilan_quiz_chapitre(quizs) for nid, quizs in par_notion.items()}
    titres = {n['id']: n['titre'] for n in notions}
    quiz_recents = [
        {'notion_id': r['notion_id'], 'notion': titres.get(r['notion_id']), 'numero': r['numero'],
         'note': float(r['note']), 'quand': _iso(r['date_creation'])}
        for r in resultats[:QUIZ_RECENTS_MAX]
    ]

    chapitres = []
    for n in notions:
        s = stats.get(n['id'], {})
        faits = s.get('faits', 0)
        acquis = s.get('acquis', 0)
        chapitres.append({
            'id': n['id'],
            'titre': n['titre'],
            'theme_id': n['theme_id'],
            'theme': n['theme__titre'],
            'matiere_id': n['theme__matiere_id'],
            'matiere': n['theme__matiere__titre'],
            'exercices': totals.get(n['id'], 0),
            'faits': faits,
            'acquis': acquis,
            'a_revoir': max(0, faits - acquis),
            'derniere_activite': _iso(s.get('derniere')),
            'quiz': quiz.get(n['id']),
        })

    a_revoir = [
        {
            'exercice_id': s.exercice_id,
            'exercice': s.exercice.titre,
            'notion_id': s.exercice.notion_id,
            'notion': getattr(s.exercice.notion, 'titre', None),
            'quand': _iso(s.date_modification),
        }
        for s in (
            suivis.filter(est_correct=False)
            .select_related('exercice', 'exercice__notion')
            .order_by('-date_modification')[:A_REVOIR_MAX]
        )
    ]

    derniere = suivis.select_related('exercice', 'exercice__notion').order_by('-date_modification').first()
    derniere_activite = None
    if derniere and derniere.exercice:
        derniere_activite = {
            'notion_id': derniere.exercice.notion_id,
            'notion': getattr(derniere.exercice.notion, 'titre', None),
            'exercice_id': derniere.exercice_id,
            'quand': _iso(derniere.date_modification),
        }

    # Objectif du jour, série, semaine, niveau, badges : jamais bloquant pour la page
    try:
        assiduite = bilan_assiduite(user)
    except Exception:
        assiduite = None

    return {
        'niveau': getattr(niveau, 'nom', None),
        'chapitres': chapitres,
        'a_revoir': a_revoir,
        'derniere_activite': derniere_activite,
        'quiz_recents': quiz_recents,
        'assiduite': assiduite,
    }


class MyProgressionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            return ResponseService.success(message="Progression récupérée", data=build_progression(request.user))
        except Exception:
            return ResponseService.error(
                message="Erreur lors du calcul de la progression",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class ChildProgressionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, child_id: int):
        if not peut_suivre(request.user, child_id):
            return ResponseService.error(message="Enfant non lié à ce compte parent", status_code=status.HTTP_404_NOT_FOUND)
        try:
            child = CustomUser.objects.select_related('pays', 'niveau_pays').get(id=child_id)
            return ResponseService.success(message="Progression récupérée", data=build_progression(child))
        except CustomUser.DoesNotExist:
            return ResponseService.error(message="Enfant introuvable", status_code=status.HTTP_404_NOT_FOUND)
        except Exception:
            return ResponseService.error(
                message="Erreur lors du calcul de la progression",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class MyQuizResultView(APIView):
    """Enregistre la note d'un quiz de chapitre passé en entier par l'élève."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data or {}
        try:
            notion_id = int(data.get('notion'))
            bonnes = int(data.get('bonnes'))
            total = int(data.get('total'))
            numero = 1 if data.get('quiz') in (None, '') else int(data.get('quiz'))
        except (TypeError, ValueError):
            return ResponseService.error(message="Résultat incomplet", status_code=status.HTTP_400_BAD_REQUEST)
        if numero not in QUIZ_NUMEROS or not (0 < total <= QUIZ_QUESTIONS_MAX[numero] and 0 <= bonnes <= total):
            return ResponseService.error(message="Résultat invalide", status_code=status.HTTP_400_BAD_REQUEST)
        chapitre = Notion.objects.filter(id=notion_id, est_actif=True).values('theme__contexte__niveau_id').first()
        if chapitre is None:
            return ResponseService.error(message="Chapitre introuvable", status_code=status.HTTP_404_NOT_FOUND)
        # XP seulement pour un chapitre de la classe de l'élève (ceux de son tableau de bord
        # et de son bulletin) : la note d'un autre chapitre est gardée, sans XP.
        classe = getattr(request.user, 'niveau_pays_id', None)
        xp_permis = not classe or chapitre['theme__contexte__niveau_id'] == classe
        parties = []
        for p in (data.get('parties') or [])[:20]:
            if isinstance(p, dict):
                parties.append({
                    'nom': str(p.get('nom', ''))[:120],
                    'bonnes': int(p.get('bonnes') or 0),
                    'total': int(p.get('total') or 0),
                    'etat': str(p.get('etat', ''))[:12],
                })
        note = (Decimal(20 * bonnes) / Decimal(total)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        with transaction.atomic():
            # Verrou sur l'élève : deux envois simultanés ne peuvent pas donner deux fois les XP.
            eleve = CustomUser.objects.select_for_update().only('id', 'xp').get(pk=request.user.pk)
            precedents = list(
                ResultatQuizChapitre.objects.filter(user=eleve, notion_id=notion_id, numero=numero).values_list('bonnes', 'total')
            )
            premier = not precedents
            # Meilleur résultat d'avant au format actuel, ramené au nombre de questions
            # d'aujourd'hui. Un passage à l'ancien quiz de 16 questions (pilote de novembre)
            # ne compte pas : il n'empêche pas de gagner les XP du nouveau quiz.
            actuels = [(b, t) for b, t in precedents if 0 < t <= QUIZ_QUESTIONS_MAX[numero]]
            meilleur = max((round(b * total / t) for b, t in actuels), default=0)
            sans_faute_avant = any(b == t for b, t in actuels)
            maitrise_avant = numero == EPREUVE_NUMERO and ResultatQuizChapitre.objects.filter(
                user=eleve, notion_id=notion_id, numero=numero, note__gte=EPREUVE_MAITRISE,
            ).exists()
            resultat = ResultatQuizChapitre.objects.create(
                user=eleve, notion_id=notion_id, numero=numero, bonnes=bonnes, total=total, note=note, parties=parties,
            )
            donnees = {'notion': notion_id, 'quiz': numero}
            par_bonne = QUIZ_XP_PAR_BONNE if xp_permis else 0
            gains = [ajouter_xp(eleve, 'quiz', par_bonne * max(0, bonnes - meilleur), donnees=donnees)]
            if xp_permis and bonnes == total and not sans_faute_avant:
                gains.append(ajouter_xp(
                    eleve, 'quiz', QUIZ_XP_SANS_FAUTE, cle=f'quiz:{notion_id}:{numero}:sans_faute', donnees=donnees,
                ))
            badge = None
            if numero == EPREUVE_NUMERO and note >= EPREUVE_MAITRISE and not maitrise_avant:
                titre = Notion.objects.filter(id=notion_id).values_list('titre', flat=True).first() or ''
                badge = {'type': 'chapitre', 'titre': 'Chapitre maîtrisé', 'detail': titre}
                try:
                    UserNotification.objects.create(
                        user=eleve, type='achievement', title='Chapitre maîtrisé',
                        message=titre, data={'reason': 'chapitre_maitrise', 'notion': notion_id},
                    )
                except Exception:
                    pass
        dernier = gains[-1]
        xp = sum(g['xp_gagnes'] for g in gains)
        return ResponseService.success(
            message="Note enregistrée",
            data={
                'id': resultat.id, 'quiz': numero, 'note': float(note), 'quand': _iso(resultat.date_creation),
                'premier': premier, 'progres': not premier and xp > 0,
                'xp_gagnes': xp,
                'bonus_objectif': sum(g['bonus_objectif'] for g in gains),
                'objectif_atteint': any(g['objectif_atteint'] for g in gains),
                'xp': dernier['xp'], 'level': dernier['niveau']['numero'], 'niveau_nom': dernier['niveau']['nom'],
                'xp_to_next': dernier['niveau']['xp_restants'], 'badge': badge,
            },
        )
