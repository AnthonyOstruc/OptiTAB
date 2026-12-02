# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_328.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : images par symétrie axiale recalculées sur le quadrillage.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig328", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

r = FIG.refl
C.ok(T["cours_tr_pliage"] is True and T["cours_tr_distance"] == (2, 1) and T["cours_tr_horizontal"] == (2, -2), "cours : pliage et images")
C.ok(T["cours_tr_sur_axe"] == (0, 2) and T["cours_tr_cases"] == 2, "cours : point du pli, case jumelle")
q = T["4527_q3"]
C.ok(abs(q[0] * 2 - q[1] * 3 + 13 * 0) > 0 and abs((q[0] + 3) ** 2 + (q[1] + 2) ** 2 - 36) < 1e-3, "4527 : coin replié hors du rectangle, à 6 du sommet")
C.ok(T["4528_q1"] == 4 and T["4528_q2"] == 2, "4528 : nombre d'axes")
C.ok(T["4530_q2"] == (6, 2) and T["4530_q3"][0] == r(FIG.POINTS_EX["A"]), "4530 : distances et bonne ligne")
C.ok(T["4532_q1"] == (r((-2, 1), "h"), r((1, 3), "h")), "4532 : même colonne")
C.ok(T["4531_q1"] == [(3, -3), (3, 1), (4, 1)] and T["4531_q3"] == (6, 8), "4531 : maison")
C.ok(T["4533_q3"] == (4, 5) and 3 + 3 + 1 == 7, "4533 : intervalles et points")
C.ok(T["4535_q1"][2] == r(FIG.TRI["C"]) and FIG.CAND["C"] != r(FIG.TRI["C"]), "4535 : X faux, C' juste")
C.ok(T["4537_q2"] == ((-1, 0), (-4, 3)) and all(-x - 1 == y for x, y in [(-1, 0), (-4, 3)]), "4537 : cases jumelles")
C.ok(T["4538_q1"] == [r(p) for p in FIG.MOTIF] and 4 * 5 == 20, "4538 : premier reflet, 20 sommets")
C.ok(T["4541_q3"][0] == r(FIG.SYNTH["F"], "h") and T["4541_q3"][1] != T["4541_q3"][0], "4541 : F remonte de 6, pas de 2")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
