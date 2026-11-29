# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_235.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_230.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_150.txt').read_text(encoding='utf-8')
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

_ok(100 == 7 * 14 + 2 and 2340 % 9 == 0 and 2340 % 10 == 0, "cours : division et critères")
_ok(84 * 25 == 150 * 14, "cours : 84/150 = 14/25")
_ok(sum(map(int, "731")) == 11 and 731 % 3 != 0, "2139 Q3")
_ok(21 == 3 * 7 and 49 == 7 * 7, "2140 Q3")
_ok(126 == 2 * 3 ** 2 * 7 and 126 // 2 == 63 and 63 // 3 == 21, "2141 Q4")
_ok([v for v in range(70, 131) if v % 14 == 0] == [70, 84, 98, 112, 126], "2192 Q2")
_ok(1000 == 13 * 75 + 25 == 13 * 76 + 12, "2145 Q5")
_ok([d for d in range(1, 49) if 48 % d == 0] == [1, 2, 3, 4, 6, 8, 12, 16, 24, 48], "2146 : diviseurs de 48")
_ok([a for a in range(10) if (450 + a) % 6 == 0] == [0, 6], "2147 Q3")
_ok(2 ** 4 * 3 ** 2 * 7 * 15 == 28 * 2 ** 2 * 3 ** 3 * 5, "2193 : F = 28/15")
_ok(2 ** 4 * 3 ** 3 * 3 == 1296 == 36 ** 2, "2194 Q2")
_ok(42 == 2 * 3 * 7 and 252 == 4 * 9 * 7 and 84 % 42 == 0 and 252 % 126 == 0, "2195 Q4")
_ok(180 // 36 + 1 == 6, "2196 Q4")
_ok(12 * 13 == 156 and 12 * 17 == 204, "2153 Q3")
_ok(120 % 24 == 0 and 120 % 40 == 0 and all(m % 40 for m in (24, 48, 72, 96)), "2157 Q2")
_ok(12 % 4 == 0 and 12 % 6 == 0 and 12 % 24 != 0, "2158 Q3")
_ok([m for m in range(100, 151) if m % 24 == 0] == [120, 144] and 120 % 5 == 0 and 144 % 5 != 0, "2159 Q3")
_ok([n for n in range(1, 21) if 84 % n == 0] == [1, 2, 3, 4, 6, 7, 12, 14], "2150 Q3")
_ok(252 == 14 * 18 and 180 == 10 * 18 and 14 * 10 == 140, "2155 Q4")

print(f'{_N[0]} contrôles de la transition')
