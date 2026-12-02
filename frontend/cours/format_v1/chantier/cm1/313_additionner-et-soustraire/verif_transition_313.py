# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_313.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : sommes, différences et écarts recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig313", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_verifier"] == (384, 742) and T["cours_completer"] == (532, 1000), "cours : vérification et complément")
C.ok(T["cours_zeros"] == (4000, 4000), "cours : l'échange garde 4 000")
C.ok(T["4302_q3"] == (71000, 71411, 62435), "4302 : estimation et contrôle")
C.ok(T["4303_q3"] == (5003, 80000), "4303 : vérifications par addition")
C.ok(T["4305_q3"] == (445, 445), "4305 : même écart")
C.ok(T["4307_q1"] == (200, 568), "4307 : regroupement")
C.ok(T["4306_q1"] == (8000, 8049) and T["4306_q3"] == 49, "4306 : estimation et écart de 49")
C.ok(T["4311_q1"] == (6200, 6400, 6323) and 6200 < 6223 < 6400, "4311 : bornes insuffisantes")
C.ok(T["4310_q3"] == (366, 16) and 834 + 350 + 16 == 1200, "4310 : 16 places restent")
C.ok(T["4313_q3"] == (893, 79), "4313 : total et écart")
C.ok(T["4312_q3"] == (9805, 12480), "4312 : remonter l'histoire")
C.ok(T["4315_q3"] == (1800, 10) and 2000 - (700 + 580) == 720, "4315 : parcours et nouveau parcours")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
