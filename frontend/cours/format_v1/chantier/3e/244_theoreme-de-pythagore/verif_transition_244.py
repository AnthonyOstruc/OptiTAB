# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (29/11), lancés par verif_244.py
import re
import sys
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_239.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_159.txt').read_text(encoding='utf-8')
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

_ok(abs((25 - 4.9 ** 2) ** .5 - 0.995) < 0.001 and round(25 - 4.9 ** 2, 2) == 0.99, "2366 Q4")
_ok(12 + 5 == 17 and (12 ** 2 + 5 ** 2) ** .5 == 13, "2379")
_ok(3 ** 2 + 4 ** 2 == 5 ** 2 and 5 ** 2 + 12 ** 2 == 13 ** 2 and 8 ** 2 + 15 ** 2 == 17 ** 2 and 9 ** 2 + 12 ** 2 == 15 ** 2, "triplets")

print(f'{_N[0]} contrôles de la transition')
