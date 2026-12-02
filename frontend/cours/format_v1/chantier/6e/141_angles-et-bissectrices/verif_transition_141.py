# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_141.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py). Les arcs des nouvelles figures (val=…) et leurs horloges sont en plus
# recalculés par verif_141_origine.py, avec ceux des figures d'origine.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig141", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_reperes"] is True, "cours : 45° < 50° < 90°")
C.ok(T["3482_q1"] == ("O", "[OA)", "[OB)") and T["3482_q4"] == (90, 180, 360), "3482 : sommet, côtés ; 90°, 180°, 360°")
C.ok(T["3483_q3"] is True and T["3483_q5"] is True, "3483 : A < B ; A = C < B < D (ouvertures des figures)")
C.ok(T["3485_q5"] is True, "3485 : 110° > 90° > 70°")
C.ok(T["3488_q4"] is True, "3488 : 32 < 72 < 132 < 166")
C.ok(T["3491_q4"] == (67, 134), "3491 : 134 ÷ 2 = 67")
C.ok(T["3494_q4"] == (138, 138), "3494 : 180 − 42 = 63 + 75 = 138")
C.ok(T["3497_q5"] == 90, "3497 : 360 ÷ 4 = 90")
C.ok(T["3500_q1"] == [30, 90, 180, 360] and T["3500_q2"] == [90, 180, 0], "3500 : rotations et angles des aiguilles")
C.ok(T["3502_q5"] == (64, 64), "3502 : yOz' = xOz = 64°")
C.fin()
