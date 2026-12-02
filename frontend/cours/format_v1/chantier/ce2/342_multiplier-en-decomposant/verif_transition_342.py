# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_342.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : produits partiels, totaux et encadrements recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig342", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_35_4"] == (120, 20, 140) and T["cours_tr_62_3"] == (180, 6, 186), "cours : décompositions")
C.ok(T["cours_tr_oubli"] == (201, 205) and T["cours_tr_encadre"] == (120, 148, 160) and 120 < 148 < 160, "cours : oubli et encadrement")
C.ok(T["4689_q3"] == (238, 238), "4689")
C.ok(T["4690_q1"] == [(20, 3), (40, 2), (60, 1), (90, 9)] and T["4690_q3"] == (244, 240, 4), "4690")
C.ok(T["4691_q1"] == (210, 42) and T["4691_q3"] == (240, 48, 288), "4691")
C.ok(T["4694_q1"] == (300, 72, 135) and T["4694_q3"] == (0, 27), "4694")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
