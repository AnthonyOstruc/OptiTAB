# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_261.py : structure (module commun), valeurs des
# figures ajoutées (TRX de figures_transition.py) et nombres des corrigés réécrits, recalculés ici indépendamment.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig261", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def d(s):
    return F(s.replace(",", "."))


# arbres des corrigés (Python suit les mêmes priorités que le cours)
C.ok(T["2709_A"] == 15 + 5 * 4 == 35 and (15 + 5) * 4 == 80, "2709 A = 35 (erreur : 80)")
C.ok(T["2709_B"] == 40 - F(12, 4) * 2 == 34, "2709 B = 34")
C.ok(T["2709_C"] == F(30, 5) * 3 == 18 and T["2709_lea"] == (18, F(30, 15)) and F(30, 15) == 2, "2709 C = 18, Léa 2")
C.ok(T["2709_D"] == 50 - 20 - 8 + 3 == 25 and 50 - 20 - (8 + 3) == 19, "2709 D = 25 (erreur : 19)")
C.ok(7 * 8 - 6 * 9 + 4 == 6 and 7 * 8 == 56 and 6 * 9 == 54, "2709 E = 6")
C.ok(T["2710_AB"] == (3 * (8 + 2), 3 * 8 + 2) == (30, 26), "2710 A = 30, B = 26")
C.ok(T["2710_C"] == F(25 - 5, 6 - 2) == 5 and T["2710_D"] == 2 * (15 - (4 + 3)) == 16, "2710 C, D")
C.ok(T["2710_E"] == F((9 - 3) * 4 + 6, 5) == 6 and F(20 - 2 * 3, 7) == 2, "2710 E = 6, arbre 2")
C.ok(T["2710_a"] == (4 + 6) * 5 - 2 == 48 and T["2710_b"] == (4 + 6) * (5 - 2) == 30 and 4 + 6 * 5 - 2 == 32, "2710 parenthèses")
C.ok(T["2716_FG"] == (5 + 3 * 6, (5 + 3) * 6) == (23, 48), "2716 F, G")
C.ok(T["2716_HK"] == (40 - F(20, 4), F(40 - 20, 4)) == (35, 5), "2716 H, K")
C.ok(T["2716_ab"] == (6 * (4 + 5), 6 + 4 * 5) == (54, 26) and 100 - F(36, 4) == 91 and F(50 - 14, 4) == 9, "2716 phrases")
C.ok(T["2716_LM"] == (3 * (12 - 7), F(20, 4) + 6) == (15, 11) and 45 - 18 == 27 and F(36, 4) == 9, "2716 L, M, mots")
C.ok(8 + 2 * 5 == 18 and (8 + 2) * 5 == 50, "2716 Tom")
# 2717
C.ok(T["2717"] == (23 * 101, 37 * 10) == (2323, 370) and 34 * 99 == 3400 - 34 == 3366 and 15 * 12 == 180, "2717 distributivité")
C.ok(4 * 17 * 25 == 1700 and 37 + 48 + 63 + 52 == 200 and d("2,5") * 13 * 4 == 130, "2717 regrouper")
C.ok(8 * 105 == 840 and 8 * 100 + 5 == 805 and d("4,7") * 13 - d("4,7") * 3 == 47, "2717 aire, facteur commun")
C.ok(18 * d("0,5") == 9 and 46 * d("0,25") == d("11,5") and 46 * 99 == 4554 and 46 * 100 - 1 == 4599, "2717 0,5 ; Inès")
C.ok(10 - 3 - 2 != 10 - (3 - 2), "2717 erreur : regrouper une soustraction")
# 2706
C.ok(d("8,4") / d("0,7") == 12 and d("8,4") / 7 == d("1,2"), "2706 Q1 (erreur 1,2)")
C.ok(d("9,12") / d("2,4") == d("3,8") and d("5,4") / d("0,45") == 12 and d("5,4") * 100 == 540, "2706 Q2, Q3")
C.ok(T["2706"] == (d("9,4"), d("9,4")) and 9 * 25 == 225 and 235 - 225 == 10 and 100 / F(25) == 4, "2706 Q4 posée")
C.ok(d("2,35") - 9 * d("0,25") == d("0,1") and d("0,4") * d("0,25") == d("0,1"), "2706 reste 0,1 L = 0,4 bouteille")
# 2714
C.ok(abs(d("49,7") * d("3,1") - d("154,07")) == 0 and abs(F(798) / d("3,8") - 210) == 0, "2714 Q1 a, b")
C.ok(d("19,8") + d("0,98") * 102 == d("119,76") and (d("19,8") + d("0,98")) * 102 == d("2119,56"), "2714 Q1 c et l'erreur")
C.ok(3 * d("4,95") + 2 * d("12,1") == d("39,05") and 3 * 5 + 2 * 12 == 39, "2714 Nora")
C.ok(36 + F(24, 4) + 2 == 44 and F(36 + 24, 4 + 2) == 10 and F(36 + 24, 4) + 2 == 17, "2714 Hugo")
C.ok(T["2714"] == (4, 9), "2714 trait de fraction")
C.ok(T["2714_q5"] == d("39,52") and 76 * 52 == 3952 and 8 * 5 == 40, "2714 Maëlle")
# 2705
C.ok(4 * (3 + 2) == 20 and 4 * 3 + 2 == 14 and (3 + 2) * d("2,5") + d("4,6") == d("17,1"), "2705 Q1, Q2")
C.ok(4 * ((3 + 2) * d("2,5") + d("4,6")) + 6 == d("74,4") and 20 * d("2,5") + 4 * 5 + 6 == 76, "2705 Q3, Q4")
C.ok(4 * 5 * d("2,5") + d("4,6") + 6 == d("60,6") and d("74,4") - d("60,6") == d("13,8") == 3 * d("4,6"), "2705 Q5")
C.ok(T["2705"] == (d("91,5"), d("11,5")), "2705 Q6 : 91,50 €, 11,50 € de trop")
# 2723
pa, pb = T["2723"]
C.ok(pa[18] == 91 and pb[18] == d("90,6") and pa[20] == 98 and pb[20] == 99, "2723 18 et 20 personnes")
C.ok(pa[17] == d("87,5") and pb[17] == d("86,4") and pa[19] == d("94,5") and pb[19] == d("94,8"), "2723 tableau")
C.ok(T["2723_q4"] == (d("12,6"), d("13,3")) and d("12,6") < 13 < d("13,3"), "2723 Q4")
C.ok(min(n for n in range(1, 60) if pa.get(n, 28 + n * d("3,5")) < 15 + n * d("4,2")) == 19, "2723 à partir de 19")
C.ok(95 - 28 == 67 and 19 * d("3,5") == d("66,5") and 20 * d("3,5") == 70, "2723 Q5 : 19 personnes")
# 2724
C.ok(6 * d("1,75") == d("10,5") and 6 * 1 + d("0,75") == d("6,75"), "2724 Q1")
C.ok(4 * 6 * d("1,75") - 3 + 5 == 44 and 42 - (3 + 5) == 34 and 24 * 2 - 3 + 5 == 50, "2724 Q2")
C.ok(T["2724_V"] == 35 and 44 - 35 == 9 and 4 * 3 - 3 == 9, "2724 vendeur")
C.ok(5 * 6 * d("1,75") - 3 + 5 == d("54,5") and F(50 - 5 + 3, 30) == d("1,6"), "2724 Q5, Q6")
# 2707
C.ok(2 * 26 + 24 == 76 and 76 + 6 == 82 and 76 * d("12,5") == 950 and 82 * d("6,5") == 533, "2707 Q1 → Q3")
C.ok(420 + 950 + 533 == 1903 and T["2707"][1] == d("15,5") and F(1903 - 725, 76) == d("15,5"), "2707 Q5")
C.ok(round(float(T["2707"][0])) == 1893 and round(1903 / 76) == 25 and round(725 / 76) == 10, "2707 Zoé")
# cours
C.ok(T["cours_nature"] == (24, 42) and T["cours_gd"] == (16, 4) and T["cours_C"] == 27 and T["cours_calc"] == 12, "cours")
C.ok(F(18 - 6, 3 + 1) * 5 == 15 and 18 - F(6, 3) + 1 * 5 == 21 and 13 * 99 == 1287, "cours B, 13 × 99")
C.fin()
