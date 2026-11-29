# -*- coding: utf-8 -*-
"""Consigne les seules publications déjà vérifiées (fichiers locaux uniquement)."""
import datetime
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

BASE=Path(__file__).resolve().parent.parent
FILE=BASE.parents[1]/'FILE_CE1.md'
date=datetime.datetime.now(ZoneInfo('Europe/Paris')).strftime('%Y-%m-%d à %H h %M (Paris)')
texte=FILE.read_text(encoding='utf-8')
for nid in map(int,sys.argv[1:]):
    assert 370<=nid<=401
    d=next(BASE.glob(f'{nid}_*'))
    bilan=json.loads((d/f'{nid}_relecture_publication.json').read_text(encoding='utf-8'))
    assert bilan['statut']=='publication_verifiee'
    assert json.loads((d/'etat.json').read_text(encoding='utf-8'))['statut']=='importe'
    simulation=json.loads((d/f'{nid}_simulation.json').read_text(encoding='utf-8'))
    meta=json.loads((d/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
    nom=meta['titre']
    nouveau=f"| {nid} {nom} | IMPORTÉ — {bilan['exercices']} exercices, {bilan['figures_distinctes']} figures ; contrôlé en production |"
    texte,n=re.subn(rf'^\| {nid} [^\n]+$',nouveau,texte,flags=re.M)
    assert n==1,f'ligne de file unique {nid}'
    marqueur=f'### Publication vérifiée — {nid}'
    rapport=d/'RAPPORT.md'
    r=rapport.read_text(encoding='utf-8')
    if marqueur not in r:
        r+=f"\n\n{marqueur}\n\nMis en ligne et relu le {date}. {bilan['cours']} cours, {bilan['fiches']} fiche(s), {bilan['exercices']} exercices ; {bilan['figures_distinctes']} figures distinctes à {bilan['images_en_base']} emplacements. **{bilan['controles']} contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.\n\nSauvegarde intégrale avant écriture : `{Path(simulation['sauvegarde']).name}` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de {len(simulation['retires'])} variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {simulation['cascade']}. Journaux : `{nid}_simulation.log`, `{nid}_publication.log`, `{nid}_retrait.log`, `{nid}_relecture_publication.log` et JSON de preuve.\n"
        rapport.write_text(r,encoding='utf-8')
        texte+=f"\n- {date} : **{nid} IMPORTÉ** ({nom}), {bilan['exercices']} exercices, {bilan['figures_distinctes']} figures ; {len(simulation['retires'])} variantes retirées avec sauvegarde. Relecture production : {bilan['controles']} contrôles réussis.\n"
    print(f"{nid} terminé : {bilan['exercices']} exercices, {bilan['figures_distinctes']} figures, {bilan['controles']} contrôles de production.")
FILE.write_text(texte,encoding='utf-8')
