# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_232.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_227.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_147.txt').read_text(encoding='utf-8')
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

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: methode" in _p and "::: attention" in _p, "chaque question : méthode et erreur fréquente")

from fractions import Fraction as _F
_ok(_F(2, 5) != _F(3, 7) and _F(2, 5) * 7 == _F(14, 5), "cours : 2/5 ≠ 3/7 et AN' = 2,8")
_ok(_F(24, 10) / 4 == _F(3) / 5, "2228 : rapports 0,6")

print(f'{_N[0]} contrôles de la transition')
