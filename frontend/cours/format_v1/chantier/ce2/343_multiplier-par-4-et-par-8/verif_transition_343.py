# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_343.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : chaînes de doubles et produits recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig343", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_16_4"] == [16, 32, 64] and T["cours_tr_14_8"] == [14, 28, 56, 112], "cours : chaînes")
C.ok(T["cours_tr_groupes5"] == [5, 10, 20, 40] and T["cours_tr_30_8"] == [30, 60, 120, 240], "cours : groupes et dizaines")
C.ok(T["cours_tr_ordre"] == (68, 68), "cours : ordre")
C.ok(T["4698_q1"] == 36 and T["4698_q3"] == (36, 72), "4698")
C.ok(T["4699_q1"] == (32, 70, 150), "4699")
C.ok(T["4703_q1"] == (32, 240, 104) and T["4703_q3"] == (104, 104), "4703")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
