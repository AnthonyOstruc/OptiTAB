# -*- coding: utf-8 -*-
"""Déplace le dernier encadré « ::: retenir » d’un corrigé à la fin des étapes quand une question
a été ajoutée après lui. Usage : python retenir_a_la_fin.py <exercices.txt> [--ecrire]"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
ecrire = "--ecrire" in sys.argv
s = p.read_text(encoding="utf-8")
blocs = s.split("\n===\n")
n = 0
for i, bl in enumerate(blocs):
    if "Étapes:" not in bl or "Solution:" not in bl:
        continue
    avant, reste = bl.split("Étapes:", 1)
    etapes, apres = reste.split("Solution:", 1)
    retenirs = list(re.finditer(r"::: retenir\n.*?\n:::\n", etapes, re.S))
    if not retenirs:
        continue
    m = retenirs[-1]
    suite = etapes[m.end():]
    if "## Question" not in suite:
        continue
    bloc_ret = m.group(0)
    nouv = etapes[:m.start()] + suite
    nouv = nouv.rstrip("\n") + "\n\n" + bloc_ret + "\n"
    blocs[i] = avant + "Étapes:" + nouv + "Solution:" + apres
    ident = re.search(r"Id: (\d+)", bl)
    print("déplacé :", ident.group(1) if ident else "?")
    n += 1
if ecrire and n:
    p.write_text("\n===\n".join(blocs), encoding="utf-8")
print(p.parent.name, ":", n, "déplacement(s)", "(écrit)" if ecrire else "(simulation)")
