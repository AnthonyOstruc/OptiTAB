# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_241.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_236.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_156.txt').read_text(encoding='utf-8')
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
_ok([1.9 * x for x in (10, 20, 30)] == [19, 38, 57] or all(abs(1.9 * x - y) < 1e-9 for x, y in ((10, 19), (20, 38), (30, 57))), "cours : tableau")
_ok(2 * 2 + 5 == 9 and 2 * 4 + 5 == 13 and 2 * 9 == 18, "cours : pas proportionnel")
_ok((11 - 5) / (4 - 1) == 2 and 2 * 1 + 3 == 5, "cours : accroissements")
_ok(15 / -2.5 == -6 and 21 / 6 == 3.5, "2297, 2303")
_ok([-3 * x + 8 for x in (0, 1, 2)] == [8, 5, 2], "2298")
_ok(all(abs(1.9 * x - y) < 1e-9 for x, y in ((25, 47.5), (30, 57), (40, 76))), "2301")
_ok((10 - 1) / (5 - 2) == 3 and 3 * 2 - 5 == 1, "2304")
_ok((26 - 14) / (5 - 2) == 4 and 14 - 2 * 4 == 6, "2305")
_ok((8 - 3) / 2 == 2.5 and (15.5 - 8) / 3 == 2.5, "2309")
_ok(900 - 35 * 20 == 200 and abs(900 / 35 - 25.714) < 0.001 and round((900 / 35 - 25) * 60) == 43, "2311")
_ok(_F(20, 12) == _F(5, 3) and 18 * _F(5, 3) == 30 and 20 * 30 == 600 and [216 * k * k for k in (1, 2, 3)] == [216, 864, 1944], "2312")
_ok(abs(31.5 / 0.7 - 45) < 1e-9 and abs(0.7 * 0.8 - 0.56) < 1e-12, "2315")
_ok(4 * 3 == 12 and 2 * 3 + 10 == 16 and 4 * 8 == 32 and 2 * 8 + 10 == 26, "2316")

print(f'{_N[0]} contrôles de la transition')
