# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_152.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : tracés issus de l'exécution des scripts, chemins issus des flèches).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
sys.path.insert(0, str(ICI / "figures"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig152", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_orientation"] == (90, 0, -90, 180) and T["cours_repere"] == (60, 40), "cours : orientations ; point (60 ; 40)")
C.ok(T["cours_variable"] == [0, 5, 10, 15] and T["cours_compter"] == 8, "cours : x = 0, 5, 10, 15 ; 4 × 2 = 8 instructions")
C.ok(T["3608_enonce"] == 5 and T["3608_q3"] == ("bd", "ad") and T["3608_q5"] == (1, 3), "3608 : 5 cartes ; b-d échangeables ; beurre avant la confiture")
C.ok(T["3611_q3"] == 11, "3611 : 11 instructions")
C.ok(T["3609_q2"] == 19 and T["3609_q3"] == (4, 11.5), "3609 : 19 ; 4 et 11,5 (exécution du script)")
C.ok(T["3613_q1"] == (20, 40, 90) and T["3613_q5"] == (20, 40, 4), "3613 : départ (20 ; 40) ; rectangle fermé, retour en (20 ; 40)")
C.ok(T["3615_q3"] == (8, 4, (0, 0)), "3615 : 8 instructions, 4 côtés, retour en (0 ; 0)")
C.ok(T["3616_q2"] == [(60, 20), (60, 60), (20, 60)] and T["3616_q4"] == (20, 20, 180), "3616 : positions ; Ninon : (20 ; 20) vers le bas")
C.ok(T["3612_q4"] == 28 and T["3612_q5"] == 100, "3612 : 7 × 4 = 28 ; 20e valeur 100")
C.ok(T["3617_q1"] == (20, 20, 90) and T["3617_q4"] == (120, 120, 12) and T["3617_q5"] == (80, 120), "3617 : (20 ; 20) ; 6 marches (120 ; 120) ; (80 ; 120)")
C.ok(T["3623_q1"] == (12, (8, 4)) and T["3623_q5"] == 12, "3623 : 12 instructions, arrivée sur A ; 12 sans répétition")
C.ok(T["3628_q1"] == (0, 0, 90) and T["3628_q5"] == (150, 0), "3628 : carré, retour au départ ; 5 carrés, arrivée (150 ; 0)")
C.fin()
