# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_341.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : changements de rang et produits par des dizaines recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig341", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_x10"] == 630 and T["cours_tr_boites"] == 500 and T["cours_tr_chaine"] == (24, 240), "cours")
C.ok(T["4680_q1"] == (400, 20, 7, 427), "4680")
C.ok(T["4681_q2"] == 4060 and str(4060)[1] == "0", "4681 : zéro intérieur")
C.ok(T["4683_q1"] == (3, 7, 4), "4683")
C.ok(T["4684_q2"] == 4700, "4684")
C.ok(T["4685_q2"] == (56, 560), "4685")
C.ok(T["4686_q3"] == 2300 == 23 * 100, "4686")
C.ok(T["4688_q1"] == (5, 5, 50) and 305 * 10 == 3050, "4688")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
