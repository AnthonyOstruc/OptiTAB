# -*- coding: utf-8 -*-
"""Renomme 3 chapitres de Terminale (spécialité) selon les intitulés du programme officiel (audit du 25/11/2026).

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x']; exec(open(r'<chemin>', encoding='utf-8').read())"              (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

- Titre du chapitre (Notion), du cours et de la fiche ; la ligne « Titre: » des fichiers du chantier est mise à jour
  pour que les réimports gardent le nouveau titre.
- Les pages gratuites gardent leur adresse : SLUGS_FIGES dans frontend/scripts/ressources/catalogue.mjs (commit 69d983fb).
- La progression des élèves est liée aux numéros (chapitre, exercices), qui ne changent pas.
Sauvegarde JSON des anciens titres dans format_v1/sauvegardes/.
"""
import datetime
import json
import sys
from pathlib import Path

from django.db import transaction

from cours.models import Cours
from curriculum.models import Notion
from synthesis.models import SynthesisSheet

BASE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1")
RENOMMER = {
    81: ("Suites : récurrence, limites et convergence", "81_limites-et-convergence-des-suites-numeriques"),
    85: ("Fonction exponentielle : rappels et compléments", "85_fonction-exponentielle"),
    179: ("Probabilités conditionnelles et succession d’épreuves", "179_probabilites-conditionnelles-et-independance"),
}
appliquer = "--appliquer" in sys.argv
avant = {"notions": [], "cours": [], "fiches": []}
plan = []
for nid, (titre, dossier) in RENOMMER.items():
    n = Notion.objects.get(id=nid)
    d = BASE / "chantier" / "terminale" / dossier
    fc, ff = next(d.glob("cours_*.txt")), next(d.glob("fiche_*.txt"))
    c = Cours.objects.get(id=int(fc.stem.split("_")[1]))
    f = SynthesisSheet.objects.get(id=int(ff.stem.split("_")[1]))
    assert c.notion_id == nid and f.notion_id == nid, nid
    avant["notions"].append({"id": n.id, "titre": n.titre})
    avant["cours"].append({"id": c.id, "titre": c.titre})
    avant["fiches"].append({"id": f.id, "titre": f.titre})
    print(f"chapitre {nid} : « {n.titre} » -> « {titre} » | cours {c.id} « {c.titre} » | fiche {f.id} « {f.titre} »")
    plan.append((n, c, f, titre, fc, ff))

if not appliquer:
    print("Simulation : rien n'a été écrit.")
else:
    p = BASE / "sauvegardes" / f"avant_renommage_tle_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    p.write_text(json.dumps(avant, ensure_ascii=False, indent=1), encoding="utf-8")
    with transaction.atomic():
        for n, c, f, titre, fc, ff in plan:
            Notion.objects.filter(id=n.id).update(titre=titre)
            Cours.objects.filter(id=c.id).update(titre=titre)
            SynthesisSheet.objects.filter(id=f.id).update(titre=f"Résumé : {titre}")
    for n, c, f, titre, fc, ff in plan:
        for fichier, nouveau in ((fc, titre), (ff, f"Résumé : {titre}")):
            t = fichier.read_text(encoding="utf-8")
            premiere, reste = t.split("\n", 1)
            assert premiere.startswith("Titre: "), fichier
            fichier.write_text(f"Titre: {nouveau}\n" + reste, encoding="utf-8")
    print("Sauvegarde :", p)
    for nid in RENOMMER:
        print(nid, Notion.objects.get(id=nid).titre)
