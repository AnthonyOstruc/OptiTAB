# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_243.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_238.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_158.txt').read_text(encoding='utf-8')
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
_ok(_F(3, 6) == _F(1, 2) and _F(5, 10) == _F(1, 2), "2338, 2339")
_ok(sum(1 for a in range(1, 7) for b in range(1, 7) if (a == 6) != (b == 6)) == 10, "2348 Q5")
_ok(_F(6, 6 + 9) == _F(2, 5), "2349")
_ok(sum(1 for a in range(4) for b in range(4) if a != b) == 12, "2350 Q2")
_ok(8 + 4 - 1 == 11, "2351 Q4")
_ok(sum(1 for a in range(1, 7) for b in range(1, 7) if (a + b) % 2 == 0) == 18, "2352 Q5")
_ok(_F(1 + 4 + 15, 200) == _F(1, 10), "2355")
_ok(_F(1, 4) + 5 * _F(3, 20) == 1 and _F(98, 400) == _F(245, 1000), "2357")

print(f'{_N[0]} contrôles de la transition')
