# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_145.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : symétriques calculés par sym(), distances et axes recontrôlés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig145", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def proches(a, b, tol=1e-6):
    return len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b))


C.ok(proches(T["cours_equerre_compas"], (3, 3)) and proches(T["cours_diagonale"], (5, 2)), "cours : PH = HP' = 3 ; (2 ; 5) → (5 ; 2)")
C.ok(proches(T["cours_triangle_conserve"], (4, 6, 5)), "cours : triangle 4, 6, 5")
C.ok(T["cours_coeur"] == [(0, 0), (3, 3), (4, 5), (2, 6), (0, 5)], "cours : cœur complété")
C.ok(T["3524_q1"] == (8, 6) and T["3524_q5"] == 4, "3524 : A' (8 ; 6) ; AA' = 4 carreaux")
C.ok(T["3530_q1"] == (2.0, 2.0, True) and T["3530_q2"] == (1.5, 2.5) and T["3530_q3"] is True, "3530 : A/A' oui ; B/B' 1,5 ≠ 2,5 ; C/C' penché")
C.ok(T["3543_q3"] is True and T["3543_q5"] == [True, False], "3543 : croix 4 axes ; H 2 axes, pas les diagonales")
C.ok(T["3527_q1"] == ["S", "F"] and T["3527_q5"] == 8, "3527 : S et F fixes ; CC' = 8")
C.ok(T["3533_q1"] == (1, -1) and proches(T["3533_q2"], (3, 1)), "3533 : direction (1 ; −1) ; B' (3 ; 1)")
C.ok(proches(T["3525_q3"], (2.5, 2.5)), "3525 : HM = HM' = 2,5")
C.ok(T["3536_q4"] == 6 and proches(T["3536_q5"], (2.5, 2.5)), "3536 : aire 6 ; B'M' = M'C' = 2,5")
C.ok(proches(T["3539_q1"][0], (2.5, 2.4)) and T["3539_q1"][1] == 1.5 and proches(T["3539_q2"], (5, 3)), "3539 : O' ; 5 > 3")
C.ok(abs(T["3540_q3"]) < 1e-9 and T["3540_q4"] is True, "3540 : milieu de [CC'] sur (d) ; médiatrice de [AB'] ≠ axe")
C.ok(abs(T["3538_q4"]) < 1e-9 and T["3538_q5"] == (6, 4), "3538 : BR + RT = BT' ; 6 et 4 diagonales")
C.fin()
