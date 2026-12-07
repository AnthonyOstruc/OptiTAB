# -*- coding: utf-8 -*-
"""Adapte un fichier de vérification d'un chapitre après le passage à 10 exercices (consigne du 2026-12-07) :
ses contrôles relisent la copie complète d'avant le retrait (sauvegardes/exercices_avant_10_*.txt), et un contrôle
ajouté vérifie que exercices.txt n'en garde que des blocs IDENTIQUES (10 au plus). Les exercices gardés restent donc
vérifiés en entier, même par les contrôles qui repèrent les exercices par leur position (ex1 … ex12).

Remplace chaque ligne « <VAR> = (ICI / "exercices.txt").read_text(encoding="utf-8") » (ICI ou _ICI).

    python verif_apres10.py <fichier.py> [...]
"""
import re
import sys
from pathlib import Path

MOTIF = re.compile(r'^(\w+) = \((_?ICI) / "exercices\.txt"\)\.read_text\(encoding="utf-8"\)$', re.M)


def nouveau(m):
    var, ici = m.group(1), m.group(2)
    return f'''{var}_GARDES = ({ici} / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT10 = sorted(({ici} / "sauvegardes").glob("exercices_avant_10_*.txt"))
{var} = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else {var}_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", {var}_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in {var} for b in _BLOCS_GARDES), \\
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"'''


for f in map(Path, sys.argv[1:]):
    s = f.read_text(encoding="utf-8")
    if "_AVANT10" in s or "EXOS_GARDES" in s:
        print(f"{f.name} : déjà adapté")
        continue
    s2, n = MOTIF.subn(nouveau, s)
    if n:
        f.write_text(s2, encoding="utf-8")
    print(f"{f.parent.name[:4]}{f.name} : {n} lecture(s) adaptée(s)")
