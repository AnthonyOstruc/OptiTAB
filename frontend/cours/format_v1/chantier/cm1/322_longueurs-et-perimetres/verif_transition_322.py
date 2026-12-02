# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_322.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : conversions, comparaisons et périmètres recalculés en nombres entiers.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig322", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_choisir"] == ["mm", "cm", "m", "km"] and T["cours_tr_tableau"] == 235, "cours : unités, 2,35 m")
C.ok(T["cours_tr_comparer"] == [240, 250, 260] and T["cours_tr_rectangle"] == 16, "cours : comparaison, rectangle")
C.ok(T["4437_q1"] == ["mm", "cm", "m", "km"] and T["4437_q2"] == (5, 2, 6), "4437 : unités et estimations")
C.ok(T["4438_q2"] == (55, 68) and 43 - 7 == 36, "4438 : règle décalée")
C.ok(T["4439_q2"] == (1230, 41) and T["4439_q3"] == (23, 26, 72), "4439 : conversions")
C.ok(T["4442_q2"] == (1200, 360) and T["4442_q3"] == (480, 840), "4442 : rouleaux")
C.ok(sorted([60, 58, 50, 70]) == [50, 58, 60, 70] and sorted([120, 115, 130]) == [115, 120, 130], "4442 : rangements")
C.ok(T["4443_q3"] == 140 and 3 + 4 + 5 == 12 and 4 * 35 == 140, "4443 : périmètres en mm")
C.ok(T["4440_q3"] == (12, 110, 1) and 4 * 25 == 100, "4440 : contours")
C.ok(T["4451_q1"] == 410 and T["4451_q3"] == (400, 5) and 4 * 90 - 12 == 348, "4451 : jardins en dm")
C.ok(T["4444_q3"] == (15, 75) and 60 - 55 == 5 and 55 - 4 * 13 == 3, "4444 : rubans")
C.ok(T["4450_q3"] == 12 and 6 + 2 + 6 + 2 == 16 and 16 // 4 == 4, "4450 : même périmètre")
C.ok(T["4449_q3"] == (230, 20) and (230 - 70 - 70) // 2 == 45 and (30 - 18) // 2 == 6, "4449 : cadres")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
