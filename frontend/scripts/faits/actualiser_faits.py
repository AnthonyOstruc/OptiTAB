"""Relève les « faits » du site dans la base (LECTURE SEULE) et écrit
frontend/src/config/faits.js, la source unique des chiffres et des prix :

- chapitres et exercices actifs, par matière et par classe ;
- formules en vente (nom, type, période, prix).

Toutes les pages les lisent (vitrine, pages publicitaires, ressources gratuites,
blog, données pour Google et pour les IA). Après un import de chapitres, un retrait
d'exercices ou un changement de prix :

    backend\\venv\\Scripts\\python.exe frontend\\scripts\\faits\\actualiser_faits.py

puis `npm run build` dans frontend/ : le contrôle de cohérence
(scripts/coherence/verifier.mjs) refuse la construction si une page dit autre chose.
"""
import datetime
import json
import os
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parent.parent
BACKEND = FRONT.parent / 'backend'
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backendAPI.settings')
import django  # noqa: E402

django.setup()

from curriculum.models import Exercice, Notion  # noqa: E402
from subscriptions.models import SubscriptionPlan  # noqa: E402

# Matière en base → matière du site. L'option maths expertes compte avec les maths
# de Terminale (même page, même abonnement).
MATIERES = {
    'Mathématiques': 'maths',
    'Option maths expertes': 'maths',
    'Physique-Chimie': 'physique-chimie',
}

SORTIE = FRONT / 'src' / 'config' / 'faits.js'


def relever_classes():
    classes = defaultdict(lambda: defaultdict(lambda: {'chapitres': 0, 'exercices': 0}))
    niveaux_actifs = {}
    ignorees = defaultdict(int)
    notions = (Notion.objects.filter(est_actif=True, theme__est_actif=True)
               .select_related('theme__matiere', 'theme__contexte__niveau'))
    matiere_de = {}
    for n in notions:
        ctx = n.theme.contexte
        if ctx is None:
            continue
        cle = MATIERES.get(n.theme.matiere.titre)
        if cle is None:
            ignorees[n.theme.matiere.titre] += 1
            continue
        niveau = ctx.niveau.nom
        niveaux_actifs[niveau] = bool(ctx.niveau.est_actif)
        # Classe désactivée (le CP depuis le 01/12/2026) : ni achetable ni annoncée.
        if not ctx.niveau.est_actif:
            continue
        classes[cle][niveau]['chapitres'] += 1
        matiere_de[n.id] = (cle, niveau)
    for notion_id in Exercice.objects.filter(est_actif=True, notion_id__in=list(matiere_de)).values_list('notion_id', flat=True):
        cle, niveau = matiere_de[notion_id]
        classes[cle][niveau]['exercices'] += 1
    if ignorees:
        print('Matières non publiées sur la vitrine (ignorées) :', dict(ignorees))
    return {m: dict(sorted(v.items())) for m, v in classes.items()}, niveaux_actifs


def relever_formules():
    formules = []
    for p in SubscriptionPlan.objects.filter(is_active=True).order_by('price'):
        formules.append({
            'nom': p.name,
            'type': p.plan_type,
            'mode': p.plan_mode,
            'periode': p.billing_period,
            'prix': float(Decimal(p.price)),
            'joursAcces': p.access_days,
        })
    return formules


def main():
    classes, niveaux_actifs = relever_classes()
    formules = relever_formules()
    faits = {
        'releve': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
        'classes': classes,
        'niveauxActifs': dict(sorted(niveaux_actifs.items())),
        'formules': formules,
    }
    entete = (
        '// FICHIER GÉNÉRÉ par scripts/faits/actualiser_faits.py : ne pas le modifier à la main.\n'
        '// Source unique des chiffres et des prix affichés sur tout le site (relevé de la base).\n'
        '// Mise à jour : backend\\venv\\Scripts\\python.exe frontend\\scripts\\faits\\actualiser_faits.py\n'
    )
    corps = json.dumps(faits, ensure_ascii=False, indent=2)
    SORTIE.write_text(f'{entete}export const FAITS = {corps}\n\nexport default FAITS\n', encoding='utf-8', newline='\n')
    total_ch = sum(c['chapitres'] for m in classes.values() for c in m.values())
    total_ex = sum(c['exercices'] for m in classes.values() for c in m.values())
    print(f'Écrit : {SORTIE}')
    for m, liste in classes.items():
        print(f'  {m} : ' + ', '.join(f"{n} {c['chapitres']}/{c['exercices']}" for n, c in liste.items()))
    print(f'  total : {total_ch} chapitres, {total_ex} exercices')
    print('  niveaux inactifs :', [n for n, a in niveaux_actifs.items() if not a] or 'aucun')
    print('  formules :', ', '.join(f"{f['nom']} {f['prix']} € ({f['mode']}, {f['periode']})" for f in formules))


if __name__ == '__main__':
    main()
