# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_321.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : sommes, différences, produits et compléments recalculés en centièmes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig321", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_estimer"] == (2070, 2100) and T["cours_tr_complement"] == 280, "cours : estimation, complément")
C.ok(T["4424_q2"] == (4425, 14567) and T["4424_q3"] == (554, 42), "4424 : rangs")
C.ok(T["4422_q3"] == 29155 and 57 + 234 + 1 == 292, "4422 : trois nombres")
C.ok(T["4423_q3"] == (565, 800) and 635 + 235 != 800, "4423 : erreur de Noé")
C.ok(T["4425_q2"] == (452, 6) and T["4425_q3"] == 3700, "4425 : par 10")
C.ok(T["4428_q3"] == (13840, 136) and 345 * 6 == 2070 and 235 * 4 == 940, "4428 : produits")
C.ok(T["4427_q2"] == (300, 785) and T["4427_q3"] == (24, 560), "4427 : regroupements")
C.ok(T["4431_q3"] == (1100, 255) and 2000 - 1380 == 620, "4431 : monnaies")
C.ok(T["4435_q3"] == (5, 275) and 350 - 3 * 105 == 35, "4435 : rubans")
C.ok(T["4433_q3"] == (280, 1000) and 280 + 125 == 405, "4433 : distances")
C.ok(T["4436_q2"] == (735, 265) and 245 * 4 == 980 and 560 * 2 + 214 == 1334, "4436 : achats")
C.ok(470 + 285 == 755 and 1000 - 348 == 652 and 658 + 270 == 928 and 700 - 264 == 436, "opérations posées")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
