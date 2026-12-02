# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_325.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : horaires, durées et conversions recalculés en minutes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig325", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def hm(h, m):
    return 60 * h + m


C.ok(T["cours_tr_jour"] == 15 and T["cours_tr_avancer"] == "10 h 35" and T["cours_tr_comparer"] == (70, 5), "cours")
C.ok(T["4482_q1"] == (9, 25) and T["4482_q3"] == ("09:25", "21:25", 21) and hm(3, 50) + hm(12, 0) == hm(15, 50), "4482")
C.ok(T["4487_q3"] == (-60, -85.0), "4487 : aiguille sur 5 contre presque sur 6")
C.ok(T["4483_q3"] == (28, (2, 4)) and divmod(250, 60) == (4, 10) and divmod(185, 60) == (3, 5), "4483 : conversions")
C.ok(T["4488_q2"] == (15, 100) and T["4488_q3"] == (100, (1, 40)) and hm(2, 5) - 120 == 5, "4488 : comparaisons")
C.ok(T["4484_q1"] == (hm(8, 52), hm(11, 37)) and T["4484_q3"] == (165, 5) and hm(12, 15) - hm(10, 48) == 87, "4484 : durées")
C.ok(T["4489_q1"] == "9 h 14" and hm(9, 14) + 48 == hm(10, 2) and hm(15, 35) + hm(2, 40) == hm(18, 15), "4489 : arrivées")
C.ok(T["4494_q3"] == ("9 h 12", True) and hm(9, 0) - 37 == hm(8, 23) and hm(14, 0) - 25 == hm(13, 35), "4494 : départs")
C.ok(T["4495_q3"] == ("16 h 50", True) and hm(20, 30) + hm(1, 50) + 8 == hm(22, 28), "4495 : cinéma")
C.ok(T["4491_q3"] == ("7 h 50", 8) and (hm(8, 30) - hm(7, 10)) // 20 + 1 == 5 and 60 // 15 + 1 == 5, "4491 : plannings")
C.ok(T["4496_q3"] == (75, (1, 15)) and (hm(23, 40) + 35) % (24 * 60) == 15 and (hm(22, 50) + 95) % 1440 == 25, "4496 : minuit")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
