# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_339.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : produits, facteurs manquants, multiples et parité recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig339", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_ordre"] == (12, 12) and T["cours_tr_addition"] == (18, 18), "cours : rectangles")
C.ok(T["cours_tr_facteur"] == 7 and T["cours_tr_moinsun"] == 36 == 4 * 9, "cours : facteur et produit retrouvé")
C.ok(T["cours_tr_multiples5"] == [0, 5, 10, 15, 20, 25, 30] and T["cours_tr_zero"] == (0, 6, 60), "cours : multiples et zéro")
C.ok(T["cours_tr_unites"] == ([0, 2, 4, 6, 8], [1, 3, 5, 7, 9]), "cours : parité")
C.ok(T["4662_q2"] == 28 and T["4662_q3"] == (4, 7, 28), "4662")
C.ok(T["4663_q1"] == (56, 54, 64, 63), "4663")
C.ok(T["4664_q2"] == (9, 8) and T["4664_q3"] == (49, 8), "4664")
C.ok(T["4665_q2"] == [30, 42, 66] and T["4665_q3"] == 0, "4665")
C.ok(T["4666_q1"] == (47, 0) and T["4666_q3"] == (83, 0), "4666")
C.ok(T["4667_q2"] == (0, 0), "4667 : 36 multiple de 9 et de 4")
C.ok(T["4668_q3"] == (63, 72, 9), "4668")
C.ok(T["4669_q3"] == [3, 9, 15], "4669 : multiples impairs de 3")
C.ok(T["4670_q1"] == (50, 56) and T["4670_q3"] == (63, 63), "4670")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
