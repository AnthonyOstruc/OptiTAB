# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_268.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici. Les égalités écrites dans les textes sont déjà
# recalculées une à une par verif_268_origine.py.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig268", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

prog_A = lambda v: v * 4 + 3
prog_B = lambda v: (v + 3) * 4
C.ok(T["cours_escalade"] == 55 and T["cours_calcul_E"] == (45, 6, 40), "cours : escalade et E")
C.ok(T["2854_q2"] == 28, "2854")
C.ok(T["2861_q1"] == (17, 18, 6, 80) and T["2861_q4"] == ((17, 17), (11, 5)), "2861")
C.ok(T["2852_q2"] == [3, 5, 7, 9, 11] and T["2852_q5"] == (21, 41, 42) and 41 != 42, "2852")
C.ok(T["2856_q3"] == (24, 36, 25, 34, 21, 21) and T["2856_q4"] == ((16, 16), (24, 36)), "2856")
C.ok(T["2853_q12"] == (prog_A(5), prog_B(5), prog_A(F(5, 2)), prog_B(F(5, 2))) == (23, 32, 13, 22), "2853 q1-q2")
C.ok(T["2853_q5"] == (F(9, 4), F(33, 4)), "2853 q5")
C.ok(T["2859_q3"] == "=3*A5+4", "2859")
C.ok(T["2872_q1"] == (20, 24) and T["2872_q4"] == (30, 30) and T["2872_q6"] == (75, 57, 18), "2872")
C.ok(T["2866_q5"] == (60, 15, 64) and T["2866_q6"] == [44, 48, 52, 56] and 50 not in T["2866_q6"], "2866")
C.ok(T["2867_q4"] == (10, 8) and T["2867_q5"] == 62 and T["2867_q7"] == (48, 24, 50), "2867")
C.ok(T["2868_q5"] == 34 and T["2868_q6"] == (50, 30), "2868")
C.fin()
