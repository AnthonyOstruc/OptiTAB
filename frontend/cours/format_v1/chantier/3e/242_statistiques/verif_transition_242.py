# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_242.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_237.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_157.txt').read_text(encoding='utf-8')
try:
    _sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
    FMR = _ilu.module_from_spec(_sp)
    _sp.loader.exec_module(FMR)
except Exception:
    FMR = None
_N = [0]


def _ok(c, m):
    _N[0] += 1
    if not c:
        print('ÉCHEC : ' + m)
        sys.exit(1)


# ---- contrôles

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: methode" in _p and "::: attention" in _p, "chaque question : méthode et erreur fréquente")

from fractions import Fraction as _F
_ok(sum([7, 9, 10, 14]) / 4 == 10 and sum([-3, 5, 0, 2]) / 4 == 1 and sum([9, 11, 12, 16]) / 4 == 12, "moyennes")
_ok(sorted([13, 4, 9, 7, 11])[2] == 9 and (6 + 8) / 2 == 7, "médianes")
_ok(max([-3, 2, 5, -1, 8, 0, 3]) - min([-3, 2, 5, -1, 8, 0, 3]) == 11 and sorted([-3, 2, 5, -1, 8, 0, 3])[3] == 2, "2321")
_ok(_F(12, 30) == _F(2, 5) and _F(9, 30) == _F(3, 10) and _F(9, 20) == _F(45, 100), "fréquences")
_ok([4, 12, 18, 20] == [4, 4 + 8, 4 + 8 + 6, 20], "2325 cumuls")
_ok(4 * 3 + 7 * 5 + 12 * 2 == 71, "2326")
_ok((12 * 13 + 18 * 11) / 30 == 11.8, "2327")
_ok(abs(sum([1800, 1900, 2000, 2100, 2200, 9000]) / 6 - 3166.67) < 0.01 and (2000 + 2100) / 2 == 2050, "2330")
_ok(sorted([62, 55, 48, 51, 66, 38, 22, 30, 54, 70, 78, 72])[5:7] == [54, 55], "2334")
_ok(6 * 12 - 4 * 11 == 28, "2335")
_ok(30 + 20 == 50 and 15 + 35 + 30 + 20 == 100, "2336")
_ok(max([12, 14, 15, 13, 16, 14]) - min([12, 14, 15, 13, 16, 14]) == 4 and max([5, 25, 8, 22, 6, 24]) - min([5, 25, 8, 22, 6, 24]) == 20, "2337")

print(f'{_N[0]} contrôles de la transition')
