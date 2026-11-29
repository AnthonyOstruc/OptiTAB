# -*- coding: utf-8 -*-
"""Déplace des exercices d'une notion vers une autre SANS les recréer (même Id : images, progression et
statuts des élèves suivent l'exercice). Sert au découpage des chapitres (maths expertes, 26/11/2026).

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','<notion_cible>','<id>','<id>',…]; exec(open(r'<chemin>', encoding='utf-8').read())"        (simulation)
  manage.py shell -c "import sys; sys.argv=['x','<notion_cible>','<id>',…,'--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"
Sauvegarde JSON (notion d'origine de chaque exercice) dans format_v1/sauvegardes/.
Après le déplacement : relancer exporter.py pour les notions d'origine et de destination.
"""
import datetime
import json
import pathlib
import sys

from django.db import transaction

from curriculum.models import Exercice, Notion

args = [a for a in sys.argv[1:] if not a.startswith("--")]
cible = Notion.objects.get(id=int(args[0]))
ids = [int(a) for a in args[1:]]
exos = list(Exercice.objects.filter(id__in=ids))
assert len(exos) == len(ids), "exercice introuvable"
print(f"Notion cible {cible.id} « {cible.titre} » (active : {cible.est_actif})")
for e in exos:
    print(f"  {e.id} « {e.titre} » : notion {e.notion_id} -> {cible.id}")
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    racine = pathlib.Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
    horo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    s = racine / f"deplacer_exercices_{cible.id}_{horo}.json"
    s.write_text(json.dumps({str(e.id): e.notion_id for e in exos}, indent=1), encoding="utf-8")
    with transaction.atomic():
        for e in exos:
            e.notion = cible
            e.save(update_fields=["notion"])
    print("APPLIQUÉ ; sauvegarde :", s)
