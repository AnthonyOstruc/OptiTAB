# -*- coding: utf-8 -*-
"""Repère, dans les corrigés d'un ou plusieurs chapitres, les questions qui demandent un tracé ou une
représentation mais ne contiennent aucune figure [IMAGE_N] (consigne du 2026-11-23 : un schéma dans la
correction partout où c'est utile).

Usage : python questions_sans_schema.py <dossier_chapitre> [...]
"""
import re
import sys
from pathlib import Path

MOTS = re.compile(r"représent|tracer|trace |dessin|construi|schématis|diagramme|placer sur|compléter le schéma|flèche|vecteur|"
                  r"courbe|graphique|montage|chronophoto|légender|repérer sur|positions? successives", re.I)

for d in sys.argv[1:]:
    d = Path(d)
    t = (d / "exercices.txt").read_text(encoding="utf-8")
    for bloc in t.split("\n===\n"):
        m = re.search(r"^=== (.+)$", bloc, re.M)
        if not m:
            continue
        titre = m.group(1)
        enonce = bloc.split("Étapes:")[0]
        questions = dict(re.findall(r"^(\d)\. (.+)$", enonce, re.M))
        etapes = bloc.split("Étapes:")[1].split("Solution:")[0] if "Étapes:" in bloc else ""
        parties = re.split(r"^## Question (\d) ", etapes, flags=re.M)
        for k in range(1, len(parties) - 1, 2):
            num, corps = parties[k], parties[k + 1]
            q = questions.get(num, "")
            if MOTS.search(q) and "[IMAGE_" not in corps:
                print(f"{d.name} | {titre} | Q{num} : {q[:110]}")
