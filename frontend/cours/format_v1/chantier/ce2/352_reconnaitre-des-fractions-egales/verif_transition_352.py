# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_352.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : fractions recalculées indépendamment avec fractions.Fraction.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig352", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_recouper"] == (Q(1, 5), Q(2, 10)) and Q(1, 5) == Q(1 * 2, 5 * 2), "cours : un cinquième recoupé")
C.ok(T["cours_tr_regrouper"] == (Q(10, 12), Q(5, 6)) and 12 // 2 == 6 and 10 // 2 == 5, "cours : regrouper par deux")
C.ok(T["cours_tr_comparer"][1] < T["cours_tr_comparer"][0], "cours : trois dixièmes plus petits que trois cinquièmes")
C.ok(T["4779_q1"] == (Q(1, 2), Q(5, 10)) and T["4779_q2"] == 10 and Q(1, 2) == Q(4, 8), "4779")
C.ok(T["4780_q1"] == (2, 4, 8) and T["4780_q3"][0] < T["4780_q3"][1] == Q(1, 2) and Q(3, 4) == Q(6, 8), "4780")
C.ok(T["4781_q1"] == (Q(1, 4), Q(3, 12)) and T["4781_q2"] == (Q(2, 3), Q(6, 9)) and Q(3, 4) == Q(9, 12), "4781")
C.ok(T["4782_q3"] == Q(1, 2) and Q(1, 3) == Q(2, 6) == Q(3, 9) == Q(4, 12), "4782")
C.ok(T["4783_q2"] == (Q(3, 5), Q(6, 10)) and 1 - Q(2, 5) == Q(3, 5) and Q(4, 5) == Q(8, 10), "4783")
C.ok(T["4784_q1"] == (3, 2) and T["4784_q2"] == (Q(8, 12), Q(2, 3)) and Q(9, 12) == Q(3, 4), "4784")
C.ok(T["4785_q1"] == (Q(1, 2), Q(1, 2)) and Q(1, 2) == Q(2, 4), "4785")
C.ok(T["4786_q1"] == (1, 1, 1) and T["4786_q3"] == 1 and Q(5, 10) == Q(1, 2), "4786")
C.ok(T["4787_q3"] == (Q(3, 4), Q(6, 8)) and Q(2, 4) == Q(4, 8), "4787")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
