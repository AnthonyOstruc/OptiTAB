# -*- coding: utf-8 -*-
"""Extrait toutes les formules ($…$ et $$…$$) des textes d’un ou plusieurs dossiers de chapitre,
pour les faire tester par MathJax (outils/chaine/test_mathjax.cjs), le moteur réellement utilisé par le site.

Usage : python extraire_formules.py <sortie.txt> <dossier_chapitre> [<dossier_chapitre> …]
Chaque ligne de la sortie : <fichier>\t<formule>.
"""
import re
import sys
from pathlib import Path

sortie = Path(sys.argv[1])
lignes = []
for d in sys.argv[2:]:
    d = Path(d)
    for f in sorted(list(d.glob("cours_*.txt")) + list(d.glob("fiche_*.txt")) + list(d.glob("exercices.txt"))):
        t = f.read_text(encoding="utf-8")
        t = re.sub(r"```.*?```", " ", t, flags=re.S)           # code : pas de formules
        t = re.sub(r"`[^`\n]*`", " ", t)
        for m in re.finditer(r"\$\$(.+?)\$\$|\$([^$\n]+?)\$", t, flags=re.S):
            tex = (m.group(1) or m.group(2)).strip().replace("\n", " ")
            if tex:
                lignes.append(f"{d.name}/{f.name}\t{tex}")
sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8")
print(len(lignes), "formules extraites")
