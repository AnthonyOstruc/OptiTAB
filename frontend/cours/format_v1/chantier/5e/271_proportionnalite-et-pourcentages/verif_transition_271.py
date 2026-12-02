# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_271.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes. verif_271_origine.py
# recalcule déjà chaque égalité écrite dans les textes.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig271", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_cent"] == 36 and T["cours_comparer"] == (60, 56) and T["cours_remise"] == (12, 68), "cours")
q = T["2920_q1"]
C.ok(len(set(q["A"])) == 1 and q["A"][0] == F(5, 2) and len(set(q["B"])) == 4 and len(set(q["C"])) == 3
     and round(float(q["B"][2]), 2) == 3.67, "2920 q1")
C.ok(T["2920_q3"] == (17, 32, 34), "2920 q3")
C.ok(T["2921"] == (750, 150, 16, F(125, 2)), "2921")
C.ok(T["2917_q2"] == (F(7, 20), F(7, 20), 35), "2917")
C.ok(T["2915"] == (F(9, 5), F(378, 5), 30, 27), "2915")
C.ok(T["2927_q1"] == [8, 4, 40, 20, 60], "2927")
C.ok(T["2924"] == (200, 90, F(12, 5), 80), "2924")
C.ok(T["2934_q4"] == (18, 21, 12, 10) and 18 <= 20 < 21 and 2 * 7 <= 20, "2934")
C.ok(T["2918_q4"] == (52, 28, 11 * 60 + 35) and F(52 + 28) == 80, "2918")
C.ok(T["2935_q2"] == (3, F(36, 5)) and T["2935_q3"] == (F(9, 5), F(27, 5), F(27, 100)), "2935")
C.ok(T["2931_q4"] == (108, 42) and T["2931_q5"] == (63, F(63, 5), F(252, 5)), "2931")
C.fin()
