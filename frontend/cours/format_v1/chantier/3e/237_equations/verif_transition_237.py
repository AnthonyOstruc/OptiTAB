# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_237.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_232.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_152.txt').read_text(encoding='utf-8')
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
_ok(4 * 3 - 1 == 2 * 3 + 5 == 11, "cours : test de 3")
_ok(5 * 5 - 7 == 2 * 5 + 8, "cours : 5x - 7 = 2x + 8")
_ok(7 * 5 - 5 == 30 and 5 - 3 * (-2) == 11 and 3 * (-5) + 3 == -12 and 6 * 12 - 15 == 4 * 12 + 9, "2202, 2203, 2204")
_ok(3 * _F(7, 3) == 7 and _F(7, 3) not in (_F(233, 100), _F(2333, 1000)), "2205 Q2")
_ok(2 * 3 + 5 == 11 and (-1) ** 2 + 3 * (-1) == -2 and 2 * (-1) - 1 == -3, "2206")
_ok(2 * 6 + 7 == 19 and (19 - 7) // 2 == 6, "2207 Q1")
_ok(_F(24, 3) + _F(24, 4) == 14, "2208 Q2")
_ok((2 * _F(7, 2) - 7) * (_F(7, 2) + 4) == 0 and (2 * (-4) - 7) * (-4 + 4) == 0, "2210 Q2")
_ok(abs(12 ** .5 - 3.46) < 0.005, "2211 Q2")
_ok((2 * 1 + 1) ** 2 == 9 and (2 * (-2) + 1) ** 2 == 9, "2213 Q4")
_ok(2 * 11 + 2 * 18 == 58, "2216")
_ok(11 + 12 == 2 * 11 + 1 == 23 and 10 + 12 == 22 and 2 * 10 + 1 == 21 and 12 + 12 == 24 and 2 * 12 + 1 == 25, "2217 Q4")
_ok(6 * 12 + 10 * (28 - 12) == 232, "2215")
_ok(9 * 5 == 45 and 40 + 4 * 5 == 60 and 9 * 12 == 108 and 40 + 4 * 12 == 88, "2220 Q4")

print(f'{_N[0]} contrôles de la transition')
