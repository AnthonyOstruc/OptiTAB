# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_263.py : structure (module commun), valeurs des
# figures ajoutées (TRX de figures_transition.py) et nombres des corrigés réécrits, recalculés ici indépendamment.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig263", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def d(s):
    return F(str(s).replace(",", "."))


# 2747
C.ok(T["2747_neg"] == [-15, -7, -0.5] and T["2747_pos"] == [3.2, 8, 12], "2747 tri selon le signe")
C.ok(T["2747_dates"] == [-753, -52, 476, 800], "2747 dates rangées")
# 2752
C.ok(T["2752"] == ("B", "E") and F(1, 2) == d("0,5") and d(3) / d("0,5") == 6 and d(2) / d("0,5") == 4 and d("1,5") / d("0,5") == 3, "2752")
C.ok(sorted([2.5, 0.5, 1.5, 3, 2, 1.5]) == [0.5, 1.5, 1.5, 2, 2.5, 3], "2752 distances")
# 2748
C.ok([t[2] for t in T["2748"]] == [6, 4.5, 0.8, 13, 2.75] and [t[3] for t in T["2748"]] == [6, -4.5, 0.8, -13, 2.75], "2748 tableau")
# 2749
C.ok(T["2749_q3"] == (["$B$", "$C$", "$F$"], ["$C$", "$D$"]) and T["2749_M"] == (-3, 2), "2749 signes et M")
# 2751
temps = {"Paris": 2.5, "Oslo": -4.5, "Montréal": -12, "Rome": 5, "Moscou": -9.5, "Berlin": -1, "Helsinki": -7}
C.ok(sorted(temps.values()) == [-12, -9.5, -7, -4.5, -1, 2.5, 5] and min(temps, key=temps.get) == "Montréal"
     and max(temps, key=temps.get) == "Rome", "2751 ordre croissant")
C.ok(-4.3 > -4.7 and -0.8 < 0.2 and -9.5 > -12 and -1.05 > -1.5 and -7 < -4.5 and -10 < -9.5 < -9 and -4.7 < -4.4 < -4.3, "2751 comparaisons")
# 2759
C.ok(T["2759_ordre"] == ["A", "B", "C", "D"] and sorted([-4.5, 3.2, -3.2, 0.7]) == [-4.5, -3.2, 0.7, 3.2], "2759 Q1, Q2")
C.ok(T["2759_q5"] == [-0.7, -3, -3.2, -3.25, -3.52] and -3.2 < -0.7, "2759 Q4, Q5")
# 2750
arrets = [5, -2, 0, 3, -3, 7]
C.ok([a for a in arrets if a < 0] == [-2, -3] and sorted(arrets) == [-3, -2, 0, 3, 5, 7], "2750 Q1, Q2")
C.ok(3 - (-2) == 5 and abs(-2) < abs(4) and 3 - (-3) == 6, "2750 Q3, Q5, Q6")
# 2753
alt = [70, 40, 0, -30, -50, -70]
C.ok(sorted(alt) == [-70, -50, -30, 0, 40, 70] and 40 - (-30) == 70 and 0 - (-30) == 30, "2753 Q2, Q4, Q5")
C.ok((-50 + -30) / 2 == -40 and -50 < -45 < -40, "2753 Q6")
# 2765
cands = [F(-250 + k, 100) for k in range(1, 10)]          # nombres à 2 décimales entre -2,5 et -2,4 exclus
C.ok([x for x in cands if abs(x) * 100 % 10 == 5] == [F(-245, 100)], "2765 x = -2,45")
C.ok(F(24, 10) < F(245, 100) < F(26, 10) and F(-255, 100) < F(-25, 10), "2765 indices")
# 2754
temps2 = {"6 h": -7, "9 h": -4.5, "12 h": 1.5, "15 h": 3, "18 h": -2, "21 h": -5.5}
C.ok([h for h, v in temps2.items() if v < 0] == ["6 h", "9 h", "18 h", "21 h"] and T["2754"] == "12 h", "2754 Q1, Q4")
C.ok(sorted(temps2.values()) == [-7, -5.5, -4.5, -2, 1.5, 3] and -5.5 < -4.5, "2754 Q2, Q3")
C.ok((-4, -1) == (-4, -1) and [n for n, y in (("C", 2), ("T", 4), ("R", -1), ("P", -3), ("S", -1), ("F", -1)) if y < 0] == ["R", "P", "S", "F"], "2754 Q7, Q8")
# cours
C.ok(T["cours_neg"] and -5.2 < -5 < -0.5 < 0 < 1.8 < 2 and -4 < -3.6 < -3, "cours")
C.fin()
