# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_267.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici en nombres exacts.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig267", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def d(s):
    return F(s.replace(",", "."))


def egal(valeurs, exactes):
    return len(valeurs) == len(exactes) and all(F(str(v)) == e for v, e in zip(valeurs, exactes))


C.ok(T["2831"] == (7 * 7, 10 * 10, 3 * 3 * 3, 10 * 10 * 10, 4 * 4), "2831")
C.ok(T["2833"] == (121, 8, 81, 125, 1000, 49, 14, 27, 9, 9, 64, 1000) and d("0,3") ** 2 == d("0,09")
     and d("1,2") ** 2 == d("1,44") and 3 * 2 != 9 and 4 * 3 != 64, "2833")
C.ok(T["2835"] == [n * n for n in range(1, 13)] and 25 - 16 == 9 and 49 < 50 < 64, "2835")
C.ok(T["2842_q1"] == [25, 49, 100, 144] and 25 < 30 < 36 and 64 < 80 < 81, "2842 q1")
C.ok(T["2842_q3"] == [64] and 8 * 8 == 4 * 4 * 4 == 64, "2842 q3")
C.ok(T["2842_q5"] == sorted([1 ** 3, 2 ** 3, 3 ** 2, 10 ** 2, 5 ** 3]) == [1, 8, 9, 100, 125] and 9 + 16 == 25 and 4 + 9 == 13, "2842 q5")
C.ok(T["2838"] == (2 * 36 - 9, 144 - 9, 2 + 16, 36, 4 + 16, 1000 - 4 * 27, 2 * 9 + 5 * 8, 125 - 25), "2838")
C.ok(T["2840_q3"] == [(x, x * x, 2 * x, x * x == 2 * x) for x in (0, 2, 3)], "2840 q3")
C.ok(egal(T["2840"], (5 * 4 - 4, 100 - 4, d("2,25"), d("3,375"), 2 * d("2,25") + 3, d("3,14") * 25))
     and d("3,14") * 25 == d("78,5"), "2840")
C.ok(T["2845_q4"] == (5, 19) and 4 * 20 < 81 <= 5 * 20, "2845 q4")
C.ok(egal(T["2845"], (d("4,5") / d("0,5"), 81, d("4,5") ** 2, d("0,5") ** 2, 100, 19, 25 - d("20,25")))
     and 81 * d("0,25") == d("20,25") and d("4,75") == 25 - d("20,25"), "2845")
C.ok(T["2851"] == (6, 36, 216, 27000, 125, 216 * 125, 180, 180 * 125) and F(27000, 1000) == 27 and F(22500, 1000) == d("22,5"), "2851")
C.ok(T["2849"] == (9, 8, 36, 4, 64, 8, 9, 27, 144, 1000) and 12 * 12 == 144 and 10 ** 3 == 1000, "2849")
C.ok(egal(T["2847"], (68, 218, d("11,75"), d("49,25"), -7, 293, 893)) and d("2,5") ** 2 == d("6,25")
     and (293 + 7) / 3 == 100 == 10 ** 2 and 893 + 7 == 900 == 30 ** 2 and 30 / 3 == 10, "2847")
# cours et fiche : figures ajoutées
C.ok(5 * 5 == 25 and 5 * 2 == 10 and d("0,5") ** 2 == d("0,25") == F(1, 4), "cours : carré et double, 0,5²")
C.ok([n * n for n in range(11)] == [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100] and [n ** 3 for n in (1, 2, 3)] == [1, 8, 27], "cours : carrés et cubes")
C.ok(2 * 2 == 4 and 4 * 4 == 16 == 4 * 4 and 4 * 3 ** 2 == 36 and (4 * 3) ** 2 == 144, "cours : agrandir, priorités")
C.fin()
