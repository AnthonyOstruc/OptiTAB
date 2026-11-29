# -*- coding: utf-8 -*-
"""Renomme une notion, ses cours et ses fiches (titre de fiche : « Résumé : <titre> »).

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','<id_notion>','<nouveau titre>']; exec(open(r'<chemin>', encoding='utf-8').read())"          (simulation)
  … sys.argv=['x','<id_notion>','<nouveau titre>','--appliquer'] …
Sauvegarde JSON des anciens titres dans format_v1/sauvegardes/. Attention : si la notion a une page gratuite,
son adresse vient du titre : figer l'ancienne adresse (SLUGS_FIGES, scripts/ressources/catalogue.mjs) AVANT.
"""
import datetime
import json
import pathlib
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import Notion
from synthesis.models import SynthesisSheet

nid, titre = int(sys.argv[1]), sys.argv[2]
n = Notion.objects.get(id=nid)
cours = list(Cours.objects.filter(notion=n))
fiches = list(SynthesisSheet.objects.filter(notion=n))
print(f"notion {n.id} : « {n.titre} » -> « {titre} »")
for c in cours:
    print(f"  cours {c.id} : « {c.titre} » -> « {titre} »")
for f in fiches:
    print(f"  fiche {f.id} : « {f.titre} » -> « Résumé : {titre} »")
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    racine = pathlib.Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
    s = racine / f"renommer_notion_{nid}_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    s.write_text(json.dumps({"notion": n.titre, "cours": {c.id: c.titre for c in cours},
                             "fiches": {f.id: f.titre for f in fiches}}, ensure_ascii=False, indent=1), encoding="utf-8")
    with transaction.atomic():
        n.titre = titre
        n.save(update_fields=["titre"])
        for c in cours:
            c.titre = titre
            c.save(update_fields=["titre"])
        for f in fiches:
            f.titre = f"Résumé : {titre}"
            f.save(update_fields=["titre"])
    print("APPLIQUÉ ; sauvegarde :", s)
