# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_344.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : produits posés, retenues et rangs recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig344", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_214_4"] == 856 and T["cours_tr_406_3"] == 1218, "cours : produits posés")
C.ok(T["cours_tr_rangs312"] == (900, 30, 6, 936) and T["cours_tr_encadre"] == (1200, 1300, 1600), "cours : rangs et encadrement")
C.ok(T["4707_q1"] == "3", "4707 : facteur sous les unités")
C.ok(T["4708_q3"] == (28, 18, 9), "4708 : retenues")
C.ok(T["4709_q3"] == (15, 1544), "4709")
C.ok(T["4710_q1"] == (507, 57) and T["4710_q3"] == 3042, "4710")
C.ok(T["4711_q2"] == (3500, 7000) and T["4711_q3"] == (7000, 7008), "4711")
C.ok(T["4712_q3"] == 200 and T["4713_q3"] == 1500, "4712 et 4713")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
