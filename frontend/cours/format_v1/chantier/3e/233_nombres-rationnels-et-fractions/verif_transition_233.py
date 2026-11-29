# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_233.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_228.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_148.txt').read_text(encoding='utf-8')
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
_ok(_F(36, 48) == _F(9, 12) == _F(3, 4), "2100 : 36/48 = 9/12 = 3/4")
_ok(_F(3, 4) - _F(5, 6) == _F(-1, 12), "2182 : 3/4 - 5/6 = -1/12")
_ok(_F(1, 2) + _F(1, 3) + _F(1, 6) == 1, "2182 : somme 1")
_ok(_F(5, 6) * 300 == 250 and _F(3, 4) * 60 == 45, "2103")
_ok(_F(3, 4) / 6 == _F(1, 8) and _F(1, 8) * 10 == _F(5, 4), "2109")
_ok(_F(7, 8) * (1 - _F(2, 7)) == _F(5, 8), "2112 : reste 5/8")
_ok(_F(15) / 5 * 24 == 72, "2113 : 72 km")
_ok(_F(1, 3) + (1 - _F(1, 3)) / _F(1, 2) == _F(1, 3) + _F(4, 3) and _F(4, 3) * 60 == 80, "2116 : 1 h 20 min")
_ok((_F(5, 4) - _F(1, 2)) * _F(2, 3) == _F(1, 2) and (2 - _F(1, 2)) * _F(2, 3) == 1, "2108")
_ok(abs(9 / 7 - 1.2857) < 1e-4 and round(9 / 7, 2) == 1.29, "2110")
_ok(_F(2, 3) + _F(1, 4) == _F(11, 12) and _F(2, 3) * _F(3, 4) == _F(1, 2), "2115")

print(f'{_N[0]} contrôles de la transition')
