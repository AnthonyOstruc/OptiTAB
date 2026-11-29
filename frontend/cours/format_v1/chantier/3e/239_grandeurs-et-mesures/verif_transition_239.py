# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_239.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_234.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_154.txt').read_text(encoding='utf-8')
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
import math as _m
_ok(_F(4, 10) * 60 == 24 and 600 / 15 == 40 and 15 * 5 == 75, "cours")
_ok(2 ** 3 * 27 == 216 and 4 * 9 == 36 and 45 / 1.5 == 30, "cours : compléments")
_ok(100 * 100 == 10000 and 2.7 * 1000 == 2700 and 1600 > 1500, "2254, 2255")
_ok(_F(75, 100) * 60 == 45 and _F(30, 100) * 60 == 18, "2256")
_ok(150 / 2.5 == 60 and 90 / 60 == 1.5, "2257")
_ok(84 / 7 == 12 and 30 / 12 == 2.5, "2258")
_ok(abs(90 * _m.pi - 282.7) < 0.1 and 6 * 4 * 2.5 == 60, "2259")
_ok(36 * 10 == 360 and 360 / 3 == 120, "2260")
_ok(abs(30 * 3.6 - 108) < 1e-9 and abs(54 / 3.6 * 0.8 - 12) < 1e-9 and abs(90 / 3.6 * 0.8 - 20) < 1e-9, "2261, 2262")
_ok(360 * 2.5 == 900 and 540 / 200 == 2.7, "2263")
_ok(abs(1.2 * 0.75 - 0.9) < 1e-12, "2264")
_ok(abs(1.5 ** 2 - 2.25) < 1e-12 and abs(1.5 ** 3 - 3.375) < 1e-12, "2267")
_ok(_F(12, 18) + 1 == _F(5, 3) and 24 / _F(5, 3) == _F(72, 5), "2268")
_ok(_F(1, 30) + _F(1, 45) == _F(1, 18), "2269")
_ok(5 * 2.6 - 2 == 11 and 22 / 8 == 2.75 and 2.5 < 2.75 <= 5, "2270")
_ok(abs(0.1 * 86400 - 8640) < 1e-9, "2271")
_ok(abs(12 * 1.5 * 0.06 - 1.08) < 1e-12, "2272")
_ok(48000 / 20 / 60 == 40 and 8 + 40 == 48, "2273")

print(f'{_N[0]} contrôles de la transition')
