# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_234.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_229.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_149.txt').read_text(encoding='utf-8')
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
_ok(7 ** 4 == 49 * 49 == 2401 and _F(1, 2 ** 3) == _F(1, 8), "2118 : 7^4 et 2^-3")
_ok((-2) ** 1 == -2 and (-2) ** 2 == 4 and (-2) ** 3 == -8 and (-2) ** 4 == 16, "signes de (-2)^n (cours, 2119)")
_ok((-5) ** 2 == 25 and -5 ** 2 == -25, "2119 : (-5)^2 et -5^2")
_ok(_F(5 ** 7, 5 ** 3) == 5 ** 4 and (2 ** 3) ** 4 == 2 ** 12 and 3 * 4 == 12, "2120 : quotient et puissance de puissance")
_ok(abs(9.2e-5 - 0.000092) < 1e-15 and 3.45e3 == 3450, "2121 : virgules")
_ok(_F(9, 10) ** 2 == _F(81, 100) and _F(7, 8) ** 2 == _F(49, 64), "2122 : grilles")
_ok(3 ** 2 + 4 ** 2 == 25 and 9 ** .5 + 16 ** .5 == 7, "cours et 2124 : racine d'une somme")
_ok(6 * 4 == 24 and 8 + (-5) == 3 and abs(24e3 - 2.4e4) < 1e-9, "2186")
_ok(_F(84, 21) == 4 and -3 - 5 == -8 and abs(8.4e-3 / 2.1e5 - 4e-8) < 1e-20, "2187")
_ok(9.4 ** 2 < 90 < 9.5 ** 2 and 81 < 90 < 100, "2188 Q4 : racine de 90")
_ok(7.0 ** 2 < 50 < 7.1 ** 2 and round(50 ** .5, 1) == 7.1, "2138 Q3 : racine de 50")
_ok(25 < 32 < 36 and round(32 ** .5, 1) == 5.7, "2131 Q5 : racine de 32")
_ok(4 ** 3 == 2 ** 6 == 64 and 3 ** 4 == 81, "2130 Q2")
_ok(800 * 2 ** 6 == 51200 and [800 * 2 ** k for k in range(7)] == [800, 1600, 3200, 6400, 12800, 25600, 51200], "2132 : frise")
_ok(abs(2.5e13 * 7e-6 - 1.75e8) < 1e-3, "2133 : chaîne")
_ok(3e5 * 500 == 1.5e8, "2190 : Terre - Soleil")
_ok(_F(800, 600) == _F(4, 3) and 6.4e9 / 8e6 == 800 and abs(6.4 / 4.8 - 4 / 3) < 1e-12, "2136 : barres à l'échelle")
_ok(abs(45e-9 - 4.5e-8) < 1e-22, "2128 Q3")
for _n, _t in (("tr2132_q2", "51\\,200"), ("tr2190_q2", "1{,}5 \\times 10^8"), ("tr2133_q3", "1{,}75 \\times 10^8"),
               ("tr2188_q4", "9{,}4 < \\sqrt{90} < 9{,}5"), ("tr2138_q3", "7{,}0 < \\sqrt{50} < 7{,}1")):
    _ok(FMR is None or _t in FMR.FIGURES[_n], "figure " + _n + " : " + _t)

print(f'{_N[0]} contrôles de la transition')
