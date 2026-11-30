# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_240.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_235.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_155.txt').read_text(encoding='utf-8')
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

_ok(2 * 3 + 1 == 7 and 2 * 0 + 1 == 1 and 2 * (-1) + 1 == -1 and 2 * 4 + 1 == 9, "cours : flèches")
_ok((-2) ** 2 - 3 * (-2) == 10 and (9 - 1) / 2 == 4, "cours : image et antécédent")
_ok([x * x - 4 * x + 1 for x in (1, 2, 3, 4, 5)] == [-2, -3, -2, 1, 6], "cours : tableau")
_ok(3 * 0 - 4 == -4 and 3 * 2 - 4 == 2 and 3 * (-3) - 4 == -13, "2275")
_ok(3 ** 2 - 2 == 7 and (-2) ** 2 - 2 == 2 and (-3) ** 2 - 2 == 7, "2278")
_ok((17 - 2) / 5 == 3 and (0 - 2) / 5 == -0.4, "2279")
_ok((2 + 3) ** 2 == 25 and (-8 + 3) ** 2 == 25, "2282 Q5")
_ok(4 ** 2 == 16 and (-4) ** 2 == 16, "2284")
_ok(abs(0.8 * 1.2 - 0.96) < 1e-12 and abs(0.8 * 1.5 - 1.2) < 1e-12, "2289")
_ok([min(2 * n, 10) for n in range(1, 11)] == [2, 4, 6, 8, 10, 10, 10, 10, 10, 10] and 7 not in [min(2 * n, 10) for n in range(13)], "2290")
_ok(3 * 17 == 17 * 3 == 51, "2291")
_ok((2 - 2) * (3 * 2 + 6) == 0 and (-2 - 2) * (3 * (-2) + 6) == 0, "2293")
_ok([80 - 5 * t * t for t in range(5)] == [80, 75, 60, 35, 0], "2294")

print(f'{_N[0]} contrôles de la transition')
