# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_314.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : produits et décompositions recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig314", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_ordre_facteurs"] == (15, 15) and T["cours_estimer"] == (3300, 3288), "cours : ordre des facteurs, estimation")
C.ok(T["4318_q2"] == (56, 36, 7) and T["4318_q3"] == (144, 144), "4318 : tables et ordre")
C.ok(T["4319_q2"] == (580, 500) and T["4319_q3"] == (320, 4200, 1800), "4319 : valeurs de position")
C.ok(T["4321_q2"] == (680, 390), "4321 : par 5")
C.ok(T["4320_q3"] == (3288, 3288), "4320 : recomposition de 548 × 6")
C.ok(T["4322_q3"] == (140000, 141588, 6156), "4322 : estimation et erreur de Lina")
C.ok(T["4323_q2"] == (966, 966) and T["4323_q3"] == (112, 136), "4323 : distributivité et parenthèses")
C.ok(T["4326_q3"] == (292, 149), "4326 : fois autant et de plus")
C.ok(T["4329_q2"] == (12, 24), "4329 : 12 couples, 24 formules")
C.ok(T["4331_q3"] == [[True, True, True], [False, True, False], [True, False, False]], "4331 : multiples de 2, 5, 10")
C.ok(18 * 125 + 24 * 36 == 3114 and 3114 + 12 * 50 == 3714, "4327 : commandes")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
