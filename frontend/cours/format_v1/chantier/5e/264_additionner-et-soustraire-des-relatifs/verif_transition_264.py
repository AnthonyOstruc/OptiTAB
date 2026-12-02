# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_264.py : structure (module commun), valeurs des
# figures ajoutées (TRX de figures_transition.py) et nombres des corrigés réécrits, recalculés ici indépendamment.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig264", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def d(s):
    return F(str(s).replace(",", "."))


# 2772
C.ok(-3 + 5 == 2 and 2 + -6 == -4 and -1 + -4 == -5 and T["2772_q2"] == 0, "2772 Q1, Q2")
C.ok(T["2772_q3"] == (-21, -8, d("4,7")) and T["2772_q4"] == -10, "2772 Q3, Q4")
# 2773
C.ok(7 - (-4) == 11 and -6 - 2 == -8 and T["2773_q2"] == (5, d("-3,5"), 0, -5), "2773 Q1, Q2")
C.ok(1 - (-4) == 5 and 1 - 4 == -3 and T["2773_q4"] == (-5, 5), "2773 Q3, Q4")
# 2768
C.ok(-4 + 7 == 3 and 3 - 5 == -2 and -2 - (-4) == 2 and T["2768_q5"] == -4 and T["2768_q6"] == 9, "2768")
C.ok(-6 - 2 == -8, "2768 erreur fréquente -8")
# 2779
C.ok(5 - 8 + 3 == 0 and -4 - 6 - 2 + 9 == -3 and d("2,5") - 4 - d("1,5") + 7 == 4, "2779 A, B, C")
C.ok(T["2779_D"] == -2 == 17 - 19 and T["2779_E"] == -6 and (-3) - (-5) == 2, "2779 D, E, Mila")
# 2780
C.ok(T["2780"] == (10, 13, -6, 5, 11) and 8 - 3 - 5 == 0 and 5 - 8 == -3, "2780")
# 2769
C.ok(T["2769_q4"] == (7, 5, -4) and -10 - 6 == -16 and -2 - 4 == -6 and -14 - (-10) == -4, "2769")
# 2787
alt = [-15]
for dep in (-12, 7, -18):
    alt.append(alt[-1] + dep)
C.ok(alt == [-15, -27, -20, -38] and -15 - 12 == -27, "2787 altitudes")
C.ok(T["2787_q4"] == (37, -23) and -38 - (-15) == -23 and T["2787_q5"] == 46 and 0 - (-38) == 38, "2787 Q3 → Q6")
# 2786
ops = [d("18,75"), d("-9,40"), d("-14,60"), d("6,25")]
soldes = [d("-12,50")]
for o in ops:
    soldes.append(soldes[-1] + o)
C.ok(soldes[1:] == [d("6,25"), d("-3,15"), d("-17,75"), d("-11,50")] and T["2786_soldes"] == soldes, "2786 soldes")
C.ok(min(soldes) == d("-17,75") and soldes[-1] - soldes[0] == 1 == sum(ops), "2786 Q3, Q4")
C.ok(T["2786_q6"] == (d("11,5"), d("31,5")) and d("-11,50") - d("12,50") == -24, "2786 Q5, Q6")
# 2770
C.ok(T["2770_ampl"] == [11, d("10,5"), d("9,5"), d("8,5"), 8], "2770 amplitudes")
C.ok(d("-11,5") - (-8) == d("-3,5") and -5 - d("-11,5") == d("6,5") and T["2770_sam"] == (d("-10,5"), d("-1,5")), "2770 Q4, Q6")
# 2771
C.ok(T["2771"] == (1, -6, 3) and T["2771_q3"] == 4 and -6 - (-2) == -4, "2771")
C.ok(sorted([4, -7, -2, 6]) == sorted([-7, 4, 6, -2]) and sum([4, -7, -2, 6]) == 1, "2771 ordre des cartes")
# cours
C.ok(-6 + -3 == -9 and -9 + 4 == -5 and 3 - (-4) == 7 and 10 - (2 - 6) == 14 and 35 - (-20) == 55, "cours")
C.ok(9 - 4 - 7 + 3 == 1 and -5 + 8 - 3 + 5 - 6 == -1 and 2 - d("-3,5") == d("5,5") and -10 + 6 == -4, "cours 2")
C.fin()
