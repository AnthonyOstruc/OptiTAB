# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_238.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_233.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_153.txt').read_text(encoding='utf-8')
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
_ok(250 * _F(30, 100) == 75 and 480 * _F(5, 100) == 24 and 60 * _F(150, 100) == 90, "pourcentages")
_ok(_F(1080, 4) == 270 and 7 * _F(270, 100) == _F(1890, 100), "2233")
_ok(_F(72, 9) == 8 and 4 * 8 == 32 and 5 * 8 == 40, "2237 Q4")
_ok(_F(45, 10) / 10 == _F(45, 100) and 6 * _F(45, 100) == _F(27, 10) and 3 * _F(45, 100) == _F(135, 100), "2242 Q2")
_ok(2400 / 500 == 4.8 and 1500000 / 5 == 300000, "2244")
_ok(120 - 30 == 90 and 120 * _F(8, 10) - 10 == 86, "2247")
_ok(_F(2) / _F(16, 100) == _F(25, 2) and _F(25, 2) - 10 == _F(5, 2), "2248 Q3")
_ok(_F(45, 100) * _F(2, 9) == _F(1, 10) and 720 * _F(45, 100) == 324 and 324 * _F(2, 9) == 72, "2249")
_ok(800 * _F(12, 100) == 96 and 800 * _F(15, 100) == 120 and _F(24, 96) == _F(1, 4), "2250")
_ok(240 * _F(12, 10) == 288 and 288 * _F(7, 10) == _F(20160, 100) and _F(12, 10) * _F(7, 10) == _F(84, 100), "2251")
_ok(_F(480, 150) == _F(32, 10) and _F(713, 230) == _F(31, 10), "2252")

_ok("Exprimer une part en pourcentage" in _COURS and "1}{50\\,000}" in _COURS, "238 : cours complété")
_ok(64 * 3 // 4 == 48 and 64 // 4 == 16, "2236 Q2")

print(f'{_N[0]} contrôles de la transition')
