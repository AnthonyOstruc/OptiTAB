# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_269.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici ; les deux développements démontrés sont revérifiés
# avec sympy. verif_269_origine.py recalcule déjà chaque résultat des textes.
import importlib.util as _ilu
import sys
from pathlib import Path

from sympy import expand, symbols

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig269", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)
x, n, p, q = symbols("x n p q")

C.ok(T["cours_6x13"] == (60, 18, 78) and T["cours_8x103"] == (800, 24, 824) and T["cours_reduire"] == (6, 3), "cours : aires et réduction")
C.ok(T["cours_balance"] == ((5, 5), (7, 10)) and T["cours_pairs"] == (10, 10) and expand(2 * p + 2 * q - 2 * (p + q)) == 0, "cours : test et pairs")
C.ok(T["2875_q5"] == (84, 84, 25, 25), "2875")
C.ok(T["2873_q4"] == (32, 32) and T["2873_q5"] == (32, 23), "2873")
C.ok(T["2877_q1"] == (8, 7, 5) and T["2877_q2"] == (7, 7) and T["2877_q6"] == ((7, 7), (11, 14)), "2877 q1 q2 q6")
C.ok(T["2877_q5"][:4] == (4, 8, 7, 19) and T["2877_q5"][4:] == (4.0, 7.0), "2877 q5 : triangle tracé à l'échelle")
C.ok(T["2880_q4"] == (73, 73) and expand(3 * (2 * x + 1) + x) == 7 * x + 3, "2880")
C.ok(T["2882_q3"] == (6, 18, 3) and expand(6 * (x + 3)) == 6 * x + 18 and expand(5 * (2 * x + 1)) == 10 * x + 5, "2882")
C.ok(T["2881_q3"] == (360, 360) and T["2881_q4"] == (84, 84), "2881")
C.ok(T["2874_x2"] == [(1, 10, 10), (2, 18, 10), (3, 6, 6), (4, 8, 8), (5, 8, 5)]
     and T["2874_x5"] == [(1, 16, 16), (3, 15, 15), (4, 14, 11)], "2874")
C.ok(T["2893_q1"] == [(2, 20, 20), (5, 38, 38)] and T["2893_q5"] == (8, 24) and T["2893_q6"] == (25, 21, 7, 50)
     and expand(2 * (3 * x + 4) - (6 * (x + 1) + 2)) == 0, "2893")
C.ok(T["2887_q1"] == [(7, 24, 24), (12, 39, 39), (30, 93, 93)] and T["2887_q4"] == (47, 141)
     and T["2887_q5"] == ([96, 99, 102], 1) and expand(n + (n + 1) + (n + 2) - 3 * (n + 1)) == 0, "2887")
C.ok(T["2888_q4"] == (55, 32, 32) and T["2888_q5"] == (95, 110) and expand(2 * 5 + 2 * (2 * x + 3) - 4 * (x + 4)) == 0, "2888")
C.fin()
