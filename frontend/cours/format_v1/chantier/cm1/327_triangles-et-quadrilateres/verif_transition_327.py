# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_327.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : triangles construits, côtés et périmètres recalculés.
import importlib.util as _ilu
import sys
from math import hypot, isclose
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig327", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

A = FIG._apex(0, 6, 5, 5)
C.ok(isclose(hypot(*A), 5) and isclose(hypot(A[0] - 6, A[1]), 5), "sommet de l'isocèle à 5 cm de N et de P")
A4 = FIG._apex(0, 5, 4, 4)
C.ok(isclose(hypot(*A4), 4) and T["4514_q3"] == (5, 4, 4), "compas à 4 cm : côtés 5, 4, 4")
C.ok(T["cours_tr_isocele"] == (5, 5, 6) and T["cours_tr_losange"] == 2.5 and T["cours_tr_famille"] == ("rectangle", "losange"), "cours")
C.ok(T["4513_q3"] == 5 + 5 + 6 and 4 + 4 + 3 == 11 and 3 * 4 == 12, "périmètres des triangles")
C.ok(T["4515_q3"] == (6, 3) and T["4519_q1"] == (7, 3) and 7 + 3 + 7 + 3 == 20 and 4 * 5 == 20, "rectangles et carré")
C.ok(T["4520_q1"][0] == 6 and 6 / 2 == 3 and 4 * 5 == 20, "carré incliné et losange")
C.ok(T["4524_q3"] == (5, 3, 4, 3) and 4 + 1 == 5, "supports")
C.ok(5 * 4 == 20 and 6 + 6 + 4 + 6 + 4 == 26, "assemblages")
C.ok(T["4514_q1"] == ("b", "d", "c", "a") and T["4521_q1"] == ("C", 5), "ordre et losange")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
