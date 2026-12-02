# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_323.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : masses, contenances, équilibres et restes recalculés en nombres entiers.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig323", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_masse"] == 2400 and T["cours_tr_contenance"] == 150, "cours : 2,4 kg et 1,5 L")
C.ok(T["4452_q1"] == ["mg", "g", "kg", "t"] and T["4452_q3"] == (150, 10, 20), "4452 : unités et estimations")
C.ok(T["4454_q2"] == 720 and T["4454_q3"] == (770, 770) and 200 + 100 + 50 == 350, "4454 : balance")
C.ok(T["4453_q1"] == 250 and 300 - 250 == 50, "4453 : transvasements")
C.ok(T["4457_q1"] == (305, 1230, 41, 21) and T["4457_q3"] == [330, 350, 400], "4457 : conversions de masses")
C.ok(T["4458_q3"] == (95, 5) and sorted([65, 80, 70, 90]) == [65, 70, 80, 90] and sorted([150, 120, 140]) == [120, 140, 150],
     "4458 : contenances")
C.ok(T["4460_q3"] == 250 and 200 // 4 == 50 and 200 - 50 == 150, "4460 : graduations")
C.ok(T["4466_q1"] == (288, 353) and 3 * 72 + 2 * 65 == 346, "4466 : charges")
C.ok(T["4464_q1"] == 870 and 870 + 230 + 180 == 1280 and 1400 - 250 == 1150, "4464 : pesées")
C.ok(T["4465_q3"] == (10, 230) and 150 - 7 * 20 == 10, "4465 : bouteilles et verres")
C.ok(T["4463_q3"] == (30, 5) and 1200 - 8 * 75 - 250 == 350 and 800 - 6 * 75 == 350, "4463 : citernes en dL")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
