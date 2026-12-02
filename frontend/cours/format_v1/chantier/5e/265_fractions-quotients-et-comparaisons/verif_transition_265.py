# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_265.py : structure (module commun), valeurs des
# figures ajoutées (TRX de figures_transition.py) et nombres des corrigés réécrits, recalculés ici indépendamment.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig265", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

# 2789
C.ok(T["2789"] == (F(5, 4), F(7, 5), F(201, 100), 5, 2, 4) and F(5, 4) == F(125, 100) and F(7, 5) == F(14, 10), "2789")
C.ok(3 * F(2, 3) == 2 and 3 * F(67, 100) != 2, "2789 tablettes, Mona")
# 2803
C.ok(F(3, 4) * 24 == 18 and 24 - 18 == 6 and T["2803_q2"] == (14, 25, 60), "2803 Q1, Q2")
C.ok(24 * 3 // 4 == 18 and T["2803_q4"] == (45, 75), "2803 Q3, Q4")
# 2794
C.ok(F(3, 4) == F(6, 8) and F(2, 3) == F(10, 15) and F(5, 8) == F(25, 40) and F(7, 2) == F(28, 8) and F(36, 48) == F(3, 4), "2794 Q1, Q2")
C.ok(T["2794_q3"] == [F(3, 4), F(3, 7), F(3, 4), F(4, 3)] and F(18, 24) == F(9, 12), "2794 Q3")
C.ok(F(1, 2) == F(4, 8) and F(4, 5) == F(8, 10) and F(1, 3) == F(4, 12) and F(5, 6) == F(10, 12), "2794 Q4")
C.ok(F(1, 2) != F(3, 4) and F(1, 2) == F(2, 4), "2794 Q5")
# 2790
C.ok(F(7, 9) > F(5, 9) and F(11, 6) < F(13, 6) and all(T["2790"]), "2790 Q1, Q3, Q4")
C.ok([F(9, 8) > 1, F(7, 10) < 1, F(12, 12) == 1, F(15, 14) > 1, F(99, 100) < 1] == [True] * 5, "2790 Q2")
# 2800
C.ok(sorted([F(5, 8), F(3, 4), F(1, 2), F(7, 16), F(9, 8)]) == [F(7, 16), F(1, 2), F(5, 8), F(3, 4), F(9, 8)], "2800 Q1")
C.ok(sorted([F(4, 3), F(5, 6), F(7, 12), 1, F(3, 2)], reverse=True) == [F(3, 2), F(4, 3), 1, F(5, 6), F(7, 12)], "2800 Q2")
a, b, c = T["2800_q3"]
C.ok(3 < a < 4 and 5 < b < 6 and 3 < c < 4 and all(T["2800_q4"]), "2800 Q3, Q4")
# 2801
C.ok(T["2801"] == (F(1, 4), F(3, 4)) and F(6, 4) == F(3, 2) and 2 < F(11, 4) < 3, "2801 Q1, Q3")
C.ok(sorted([F(3, 4), F(3, 2), F(9, 4), F(5, 4), F(11, 4), F(1, 2)]) == [F(1, 2), F(3, 4), F(5, 4), F(3, 2), F(9, 4), F(11, 4)], "2801 Q4")
# 2793
C.ok(T["2793"] == (F(3, 4), F(5, 8), 6) and F(3, 4) > F(5, 8) and F(3, 4) == F(75, 100) and F(5, 8) == F(625, 1000), "2793")
# 2808
C.ok(T["2808"] == (40, 70, 10, 30, 80) and F(4, 5) > F(7, 10), "2808")
# 2807
C.ok(T["2807"] == (60, 30, F(3, 5), F(1, 5), 60) and 60 < 75, "2807")
# 2809
C.ok(T["2809_q2"] == (300, F(2, 5)) and T["2809"] == (1250, F(3, 2), True) and T["2809_q7"] and T["2809_q8"] == (F(5, 8), F(125, 2)), "2809")
# cours
C.ok(F(24, 36) == F(12, 18) == F(6, 9) == F(2, 3) and F(83, 100) < F(5, 6) < F(84, 100) and 6 * F(83, 100) == F(498, 100), "cours")
C.ok(F(3, 10) < F(7, 20) < F(2, 5) < F(1, 2) and F(2, 3) * 60 == 40 and F(1, 2) * 100 > F(3, 4) * 50, "cours 2")
C.fin()
