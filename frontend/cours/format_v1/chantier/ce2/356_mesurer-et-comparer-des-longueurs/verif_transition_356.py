# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_356.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : longueurs recalculées indépendamment en millimètres.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig356", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
MM = {"mm": 1, "cm": 10, "dm": 100, "m": 1000, "km": 1000000}

C.ok(T["4815_q1"] == 53 and T["4815_q3"] == 19 and 71 - 25 == 46, "4815")
C.ok(T["4816_q1"] * MM["mm"] == 6 * MM["cm"] and T["4816_q2"] * MM["cm"] == 3 * MM["dm"] and 7 * MM["dm"] == 700, "4816")
C.ok(T["4817_q1"] * MM["m"] == 7 * MM["km"] and T["4817_q3"] == 3750 and 7000 - 5080 == 1920, "4817")
C.ok(T["4818_q1"] == (2, 48) and 3 * MM["m"] + MM["dm"] + 5 * MM["cm"] == 315 * MM["cm"], "4818")
C.ok(T["4819_q1"] == 85 > 84 and T["4819_q2"] == 200 > 195 and 4 * MM["km"] < 4050 * MM["m"], "4819")
C.ok(T["4820_q1"] == 57 and T["4820_q3"] == 11 and 68 - 49 == 19, "4820")
C.ok(T["4821_q3"] * MM["cm"] == MM["m"] and 200 - 75 - 60 == 65, "4821")
C.ok(T["4822_q1"] == "2 mm" and 4 * 30 == 120, "4822")
C.ok(T["4823_q2"] == 54 and 3 * 10 + 7 == 37, "4823")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
