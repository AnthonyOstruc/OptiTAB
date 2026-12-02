"""
XP, objectif du jour, série, niveaux et badges — LE barème du site, écrit une seule fois.

Consigne du propriétaire (2026-12-02) : des XP qui récompensent le vrai travail
(réussir, corriger ses erreurs, revenir chaque jour), jamais les clics ni le temps
passé ; calculés seulement par le serveur ; site simple et professionnel.

- Quiz de chapitre : 2 XP par bonne réponse de PLUS que sa meilleure note (donc
  tout au premier passage), +5 au premier sans-faute du quiz.
- Exercice corrigé marqué « compris » : +2 la première fois ; +3 de plus quand un
  exercice « à revoir » est repris un AUTRE jour et compris. Les exercices sont
  auto-évalués par l'élève : plafond de 20 XP par jour.
- Mini-jeux : XP fixés ici (le site ne choisit pas le montant), 10 XP par jour au plus.
- Objectif du jour : 20 XP gagnés en travaillant → +5 XP et le jour compte dans la série.
- Série : jours consécutifs avec l'objectif atteint ; un jour manqué par semaine est
  pardonné (« joker »). Se connecter seulement ne rapporte plus rien.
- Niveaux : niveau N à partir de N² × 10 XP (inchangé), avec un nom.
- Badges : « Chapitre maîtrisé » (épreuve de synthèse ≥ 14/20), séries de 3, 7, 30 jours.
"""
from datetime import timedelta

from django.db import transaction
from django.db.models import F, Sum
from django.utils import timezone

from users.models import GainXP

OBJECTIF_JOUR = 20
BONUS_OBJECTIF = 5
QUIZ_XP_PAR_BONNE = 2
QUIZ_XP_SANS_FAUTE = 5
EXERCICE_COMPRIS = 2
EXERCICE_CORRIGE = 3
PLAFOND_EXERCICES_JOUR = 20
JEUX = {'math_run': 1}
PLAFOND_JEUX_JOUR = 10
JOKER_TOUS_LES = 7  # un jour manqué pardonné au plus tous les 7 jours
EPREUVE_NUMERO = 4
EPREUVE_MAITRISE = 14
SERIES_BADGES = (3, 7, 30)
NIVEAUX = ((20, 'Maître'), (15, 'Expert'), (10, 'Avancé'), (5, 'Confirmé'), (2, 'Apprenti'), (0, 'Débutant'))

# Gains qui comptent pour l'objectif du jour (le bonus d'objectif lui-même n'y compte pas)
RAISONS_TRAVAIL = ('quiz', 'exercice', 'exercice_corrige', 'jeu')
GROUPES_PLAFONNES = {
    'exercices': (('exercice', 'exercice_corrige'), PLAFOND_EXERCICES_JOUR),
    'jeux': (('jeu',), PLAFOND_JEUX_JOUR),
}


def aujourd_hui():
    return timezone.localdate()


def niveau(xp_total):
    """Niveau N à partir de N² × 10 XP, avec son nom et la progression vers le suivant."""
    xp_total = max(0, int(xp_total or 0))
    n = 0
    while (n + 1) * (n + 1) * 10 <= xp_total:
        n += 1
    debut, suivant = n * n * 10, (n + 1) * (n + 1) * 10
    return {
        'numero': n,
        'nom': next(nom for seuil, nom in NIVEAUX if n >= seuil),
        'xp': xp_total,
        'xp_debut': debut,
        'xp_suivant': suivant,
        'xp_restants': suivant - xp_total,
        'progression': round(100 * (xp_total - debut) / (suivant - debut)),
    }


def _xp_du_jour(user_id, jour, raisons):
    return GainXP.objects.filter(user_id=user_id, jour=jour, raison__in=raisons).aggregate(s=Sum('xp'))['s'] or 0


def ajouter_xp(user, raison, xp, cle=None, plafond=None, donnees=None):
    """Ajoute un gain d'XP (une seule fois par `cle`), dans la limite du plafond du jour.

    Vérifie ensuite l'objectif du jour. Renvoie
    {'xp_gagnes', 'bonus_objectif', 'objectif_atteint', 'xp', 'niveau', 'niveau_avant'}.
    """
    from users.models import CustomUser, UserNotification

    jour = aujourd_hui()
    resultat = {'xp_gagnes': 0, 'bonus_objectif': 0, 'objectif_atteint': False}
    with transaction.atomic():
        # Verrou sur l'élève : deux envois simultanés ne peuvent pas compter deux fois.
        eleve = CustomUser.objects.select_for_update().only('id', 'xp').get(pk=user.pk)
        avant = eleve.xp or 0
        xp = max(0, int(xp or 0))
        if cle and GainXP.objects.filter(user_id=eleve.pk, cle=cle).exists():
            xp = 0
        if xp and plafond:
            raisons, maximum = GROUPES_PLAFONNES[plafond]
            xp = min(xp, max(0, maximum - _xp_du_jour(eleve.pk, jour, raisons)))
        if xp:
            GainXP.objects.create(user_id=eleve.pk, raison=raison, xp=xp, jour=jour, cle=cle, donnees=donnees)
            resultat['xp_gagnes'] = xp
            if raison in RAISONS_TRAVAIL:
                cle_objectif = f'objectif:{jour.isoformat()}'
                if (_xp_du_jour(eleve.pk, jour, RAISONS_TRAVAIL) >= OBJECTIF_JOUR
                        and not GainXP.objects.filter(user_id=eleve.pk, cle=cle_objectif).exists()):
                    GainXP.objects.create(user_id=eleve.pk, raison='objectif', xp=BONUS_OBJECTIF, jour=jour, cle=cle_objectif)
                    resultat['bonus_objectif'] = BONUS_OBJECTIF
                    resultat['objectif_atteint'] = True
            total = xp + resultat['bonus_objectif']
            CustomUser.objects.filter(pk=eleve.pk).update(xp=F('xp') + total)
            eleve.refresh_from_db(fields=['xp'])

        apres = eleve.xp or 0
        n_avant, n_apres = niveau(avant), niveau(apres)
        # Notifications : seulement les moments qui comptent (pas une par gain)
        try:
            if resultat['objectif_atteint']:
                s = serie(eleve)
                UserNotification.objects.create(
                    user=eleve, type='achievement', title='Objectif du jour atteint',
                    message=f"+{BONUS_OBJECTIF} XP · série de {s['serie']} jour{'s' if s['serie'] > 1 else ''}",
                    data={'reason': 'objectif_jour', 'xp_delta': BONUS_OBJECTIF, 'serie': s['serie']},
                )
            if n_apres['numero'] > n_avant['numero']:
                UserNotification.objects.create(
                    user=eleve, type='level_up', title=f"Niveau {n_apres['numero']} : {n_apres['nom']}",
                    message=f"{apres} XP", data={'level': n_apres['numero']},
                )
        except Exception:
            pass
    resultat.update({'xp': apres, 'niveau': n_apres, 'niveau_avant': n_avant})
    return resultat


def jours_objectif(user, depuis=None):
    """Jours où l'objectif a été atteint (ensemble de dates)."""
    q = GainXP.objects.filter(user_id=user.pk, raison='objectif')
    if depuis:
        q = q.filter(jour__gte=depuis)
    return set(q.values_list('jour', flat=True))


def serie(user, jours=None, jusqu_a=None):
    """Série en cours, meilleure série et joker, à partir des jours d'objectif atteint.

    Un jour manqué est pardonné si la série est en cours et qu'aucun autre ne l'a été
    dans les 7 jours précédents ; deux jours manqués de suite l'arrêtent. Aujourd'hui
    ne casse jamais la série (la journée n'est pas finie).
    """
    jusqu_a = jusqu_a or aujourd_hui()
    jours = jours_objectif(user) if jours is None else set(jours)
    if not jours:
        return {'serie': 0, 'meilleure_serie': 0, 'joker_disponible': True, 'joker_utilise': None}
    d = min(jours)
    courante = meilleure = 0
    dernier_joker = None
    hier_atteint = False
    while d <= jusqu_a:
        if d in jours:
            courante += 1
            hier_atteint = True
        elif d < jusqu_a:
            joker_libre = dernier_joker is None or (d - dernier_joker).days >= JOKER_TOUS_LES
            if courante and hier_atteint and joker_libre:
                dernier_joker = d
            else:
                courante = 0
            hier_atteint = False
        meilleure = max(meilleure, courante)
        d += timedelta(days=1)
    joker_disponible = dernier_joker is None or (jusqu_a - dernier_joker).days >= JOKER_TOUS_LES
    return {
        'serie': courante,
        'meilleure_serie': meilleure,
        'joker_disponible': joker_disponible,
        'joker_utilise': dernier_joker.isoformat() if dernier_joker and (jusqu_a - dernier_joker).days < JOKER_TOUS_LES else None,
    }


def badges(user, meilleure_serie=0):
    from suivis.models import ResultatQuizChapitre

    maitrises = (
        ResultatQuizChapitre.objects.filter(user_id=user.pk, numero=EPREUVE_NUMERO, note__gte=EPREUVE_MAITRISE)
        .values('notion_id', 'notion__titre').distinct()
    )
    vus, chapitres = set(), []
    for r in maitrises:
        if r['notion_id'] not in vus:
            vus.add(r['notion_id'])
            chapitres.append({'notion_id': r['notion_id'], 'titre': r['notion__titre']})
    liste = [
        {'cle': f"chapitre:{c['notion_id']}", 'type': 'chapitre', 'titre': 'Chapitre maîtrisé', 'detail': c['titre']}
        for c in chapitres
    ]
    liste += [
        {'cle': f'serie:{n}', 'type': 'serie', 'titre': f'Série de {n} jours', 'detail': f'Objectif du jour atteint {n} jours de suite'}
        for n in SERIES_BADGES if meilleure_serie >= n
    ]
    return liste


def bilan_assiduite(user):
    """Résumé affiché à l'élève, à ses parents et à son professeur."""
    jour = aujourd_hui()
    lundi = jour - timedelta(days=jour.weekday())
    gains = (
        GainXP.objects.filter(user_id=user.pk, jour__gte=lundi)
        .values('jour', 'raison').annotate(s=Sum('xp'))
    )
    xp_par_jour, travail_par_jour, atteints = {}, {}, set()
    for g in gains:
        xp_par_jour[g['jour']] = xp_par_jour.get(g['jour'], 0) + g['s']
        if g['raison'] in RAISONS_TRAVAIL:
            travail_par_jour[g['jour']] = travail_par_jour.get(g['jour'], 0) + g['s']
        if g['raison'] == 'objectif':
            atteints.add(g['jour'])
    s = serie(user)
    semaine = []
    for i in range(7):
        d = lundi + timedelta(days=i)
        semaine.append({
            'jour': d.isoformat(),
            'xp': xp_par_jour.get(d, 0),
            'atteint': d in atteints,
            'aujourd_hui': d == jour,
            'futur': d > jour,
        })
    liste_badges = badges(user, s['meilleure_serie'])
    return {
        'objectif': OBJECTIF_JOUR,
        'xp_jour': travail_par_jour.get(jour, 0),
        'objectif_atteint': jour in atteints,
        'serie': s['serie'],
        'meilleure_serie': s['meilleure_serie'],
        'joker_disponible': s['joker_disponible'],
        'semaine': semaine,
        'jours_atteints_semaine': len(atteints),
        'xp_semaine': sum(xp_par_jour.values()),
        'niveau': niveau(type(user).objects.filter(pk=user.pk).values_list('xp', flat=True).first() or 0),
        'badges': liste_badges,
        'chapitres_maitrises': sum(1 for b in liste_badges if b['type'] == 'chapitre'),
    }



def combiner(gains):
    """Résumé de plusieurs gains enregistrés ensemble."""
    gains = [g for g in gains if g]
    if not gains:
        return None
    dernier = gains[-1]
    return {
        'xp_gagnes': sum(g['xp_gagnes'] for g in gains),
        'bonus_objectif': sum(g['bonus_objectif'] for g in gains),
        'objectif_atteint': any(g['objectif_atteint'] for g in gains),
        'xp': dernier['xp'],
        'niveau': dernier['niveau'],
    }


def xp_exercice(user, suivi, ancien_correct=None, ancien_jour=None):
    """Exercice marqué « compris » par l'élève : +2 la première fois ; +3 de plus s'il
    était « à revoir » depuis un autre jour (l'élève est revenu sur son erreur).
    Auto-évalué : plafond de 20 XP par jour pour les exercices."""
    if not getattr(suivi, 'est_correct', False):
        return None
    eid = suivi.exercice_id
    gains = [ajouter_xp(user, 'exercice', EXERCICE_COMPRIS, cle=f'exercice:{eid}:compris',
                        plafond='exercices', donnees={'exercice': eid})]
    if ancien_correct is False and ancien_jour and ancien_jour < aujourd_hui():
        gains.append(ajouter_xp(user, 'exercice_corrige', EXERCICE_CORRIGE, cle=f'exercice:{eid}:corrige',
                                plafond='exercices', donnees={'exercice': eid}))
    return combiner(gains)
