# -*- coding: utf-8 -*-
"""Affiche, pour chaque exercice d'un chapitre, l'en-tête, l'énoncé complet et la solution courte (sans les étapes),
avec les [IMAGE_N] des étapes et leur fichier : de quoi réécrire les corrigés sans relire 40 ko de texte.

    python enonces.py <dossier> [Id ...]
"""
import json
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
ids = set(sys.argv[2:])
t = (d / "exercices.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
corr = json.loads((d / "figures" / "correspondance.json").read_text(encoding="utf-8"))["exercices"]
for b in t.split("\n===\n"):
    m = re.search(r"^Id: (\S+)$", b, re.M)
    if not m or "Énoncé:" not in b or (ids and m.group(1) not in ids):
        continue
    tete, reste = b.split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    titre = re.search(r"^=== (.+)$", tete, re.M)
    print("#####", m.group(1), "—", titre.group(1) if titre else "")
    print(tete.split("Énoncé:", 1)[1].replace("<!-- optitab:1 -->", "").strip())
    imgs = re.findall(r"\[IMAGE_(\d+)\]", et)
    table = corr.get(m.group(1), {})
    if imgs:
        print("  images des étapes :", ", ".join(f"IMAGE_{k} = {table.get(k, {}).get('fichier')}" for k in imgs))
    secs = re.findall(r"^## (.+)$", et, re.M)
    print("  sections :", " | ".join(secs))
    print("  SOLUTION :", sol.replace("<!-- optitab:1 -->", "").strip().replace("\n", " / "))
    print()
