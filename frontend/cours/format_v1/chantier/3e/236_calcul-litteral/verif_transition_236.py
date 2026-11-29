# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_236.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_231.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_151.txt').read_text(encoding='utf-8')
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

for _x in (-3, -1, 0, 2, 5):
    _ok(7 * _x - 4 + 3 * _x ** 2 + 9 - 2 * _x == 3 * _x ** 2 + 5 * _x + 5, "cours : réduire")
    _ok(7 * _x - 4 + 3 * _x + 9 - 2 * _x == 8 * _x + 5, "2197 Q1")
    _ok((3 * _x + 2) * (_x - 5) == 3 * _x ** 2 - 13 * _x - 10, "2163 Q1")
    _ok((_x + 4) * (_x + 2) == _x ** 2 + 6 * _x + 8, "2163 Q2")
    _ok(14 * _x + 21 == 7 * (2 * _x + 3) and 4 * (3 * _x + 7) == 12 * _x + 28 and _x * (_x + 6) == _x ** 2 + 6 * _x, "2164, 2166")
    _ok(_x ** 2 - 81 == (_x + 9) * (_x - 9), "2167 Q1")
    _ok((_x + 6) ** 2 == _x ** 2 + 12 * _x + 36, "2198")
    _ok(3 * _x * (_x - 2) + 5 * (_x - 2) == (_x - 2) * (3 * _x + 5), "2170 Q1")
    _ok((2 * _x + 1) * (3 * _x - 4) == 6 * _x ** 2 - 5 * _x - 4 and (2 * _x + 1) * (3 * _x - 4) - 6 * _x ** 2 == -5 * _x - 4, "2172")
    _ok(4 * (_x + 5) - 8 == 4 * _x + 12, "2174")
    _ok((_x + 1) ** 2 - _x * (_x + 2) == 1, "2178")
    _ok((_x - 2) * (_x + 5) + 3 * (_x - 2) == _x ** 2 + 6 * _x - 16 == (_x - 2) * (_x + 8), "2179")
    _ok(_x + (_x + 1) + (_x + 2) == 3 * (_x + 1), "2200")
_ok(2 * (-2) ** 2 - 3 * (-2) + 1 == 15, "2160 Q1")
_ok(103 * 97 == 100 ** 2 - 3 ** 2 == 9991 and 55 ** 2 - 45 ** 2 == 100 * 10 == 1000, "2169")
_ok(8 * 2 + 5 == 21 and 13 * 2 == 26, "2197 Q5")
_ok((-8 - 2) * (-8 + 8) == 0 and (2 - 2) * (2 + 8) == 0, "2179 Q4")

print(f'{_N[0]} contrôles de la transition')
