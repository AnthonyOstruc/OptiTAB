# -*- coding: utf-8 -*-
"""Répare les commandes LaTeX abîmées par une tabulation : « \\theta », « \\times », « \\text » dont
le « \\t » était devenu un caractère TAB (piège des heredocs bash), en base ET dans les fichiers du chantier.

Depuis backend/ :
    PYTHONUTF8=1 venv/Scripts/python.exe manage.py shell -c "exec(open(r'../frontend/cours/format_v1/outils/reparer_tabulations.py', encoding='utf-8').read())"
Variable d'environnement APPLIQUER=1 pour écrire (sinon simulation). Sauvegarde JSON des anciennes valeurs.
"""
import datetime
import glob
import json
import os
import re
from pathlib import Path

from cours.models import Cours
from curriculum.models import Exercice

TAB = "\t"
MOTIF = re.compile(TAB + r"(?=(heta|imes|ext\{|frac|au\b|ilde|op|riangle|o\b))")
RACINE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1")
APPLIQUER = os.environ.get("APPLIQUER") == "1"
BS = chr(92)


def reparer(v):
    return MOTIF.sub(lambda m: BS + "t", v)  # fonction : une chaîne « \t » serait relue comme TAB par re.sub


sauvegarde = {"exercices": {}, "cours": {}}
changements = []
for e in Exercice.objects.all().only("id", "contenu", "etapes", "reponse_correcte", "question", "titre"):
    for c in ("contenu", "etapes", "reponse_correcte", "question", "titre"):
        v = getattr(e, c) or ""
        if TAB in v and MOTIF.search(v):
            sauvegarde["exercices"].setdefault(str(e.id), {})[c] = v
            changements.append(("exo", e, c, reparer(v)))
for co in Cours.objects.all().only("id", "contenu"):
    v = co.contenu or ""
    if TAB in v and MOTIF.search(v):
        sauvegarde["cours"][str(co.id)] = {"contenu": v}
        changements.append(("cours", co, "contenu", reparer(v)))

for genre, obj, champ, nouveau in changements:
    reste = nouveau.count(TAB)
    print(genre, obj.id, champ, "tabulations réparées :", (getattr(obj, champ) or "").count(TAB) - reste, "| restantes :", reste)

fichiers = []
for f in glob.glob(str(RACINE / "chantier" / "*" / "*" / "*.txt")):
    t = Path(f).read_text(encoding="utf-8")
    if TAB in t and MOTIF.search(t):
        fichiers.append((f, reparer(t)))
        print("fichier", f, MOTIF.findall(t)[:5])

if APPLIQUER:
    horo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    s = RACINE / "outils" / f"sauvegarde_tabulations_{horo}.json"
    s.write_text(json.dumps(sauvegarde, ensure_ascii=False, indent=1), encoding="utf-8")
    for genre, obj, champ, nouveau in changements:
        setattr(obj, champ, nouveau)
        obj.save(update_fields=[champ])
    for f, nouveau in fichiers:
        Path(f).write_text(nouveau, encoding="utf-8")
    print("APPLIQUÉ ; sauvegarde :", s)
else:
    print("SIMULATION (APPLIQUER=1 pour écrire)")
