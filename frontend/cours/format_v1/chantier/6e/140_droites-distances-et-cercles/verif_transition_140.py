# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_140.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs, distances, positions recalculées sur les coordonnées tracées).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig140", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def egal(a, b, tol=1e-9):
    return abs(a - b) < tol


C.ok(egal(T["3452_enonce"], 7.4), "3452 énoncé : AB = 7,4 cm, sans le milieu")
C.ok(T["3440_q1"] == (120, 2.0), "3440 : [BE) dans la direction de B vers E (120°)")
C.ok(egal(T["3440_q5"], 5.2), "3440 : EC = 5,2 cm")
C.ok(T["3446_q3"] == ((7, 1), 1.0), "3446 : (d4) coupe (d1) au nœud (7 ; 1), en biais (pente 1)")
C.ok(T["3446_q4"] == [2.0, 3.0, 4.0, 0.0], "3446 : écarts 2, 3, 4 carreaux, nul 12 carreaux à gauche")
C.ok(T["3455_q4"] == (True, True, True), "3455 : 1,8 < 2,5 ; 2,5 = 2,5 ; 3,1 > 2,5")
C.ok(T["3455_q5"] == 2, "3455 : deux arcs")
C.ok(egal(T["3447_q2"], 0), "3447 : B sur la perpendiculaire à (d) en H")
C.ok(T["3447_q5"] is True and T["3448_q1"] == ("//", "⊥", "//"), "3447 / 3448 : propriétés des droites")
C.ok(T["3448_q3"] is True, "3448 : (AB) ⊥ (BC) et (DE) ⊥ (BC) sur les coordonnées")
C.ok(egal(T["3452_q1"][0], 3.7) and egal(T["3452_q1"][1], 3.7), "3452 : AM = MB = 3,7 cm")
C.ok(egal(T["3452_q4"][0], 7.4) and egal(T["3452_q4"][1], 8.0), "3452 : 3 + 4,4 = 7,4 ; 3 + 5 = 8")
C.ok(egal(T["3452_q5"][0], 2.8) and egal(T["3452_q5"][1], 5.6), "3452 : RI = 2,8 ; RS = 5,6")
C.ok(T["3451_q1"] == [3, 3.4, 5] and egal(T["3451_q3"], 0.2), "3451 : 3 < 3,4 < 5 ; le cercle de 2,8 cm reste à 0,2 cm de (d)")
C.ok(T["3458_q2"] == [4, 5, 3], "3458 : 4, 5 et 3 cm sur la carte")
C.ok(egal(T["3456_q2"][0], 6) and T["3456_q2"][1], "3456 : PA = 6 m > 5 m")
C.ok(egal(T["3456_q4"][0], 8) and T["3456_q4"][1], "3456 : PQ = 8 m > 5 m")
C.ok(egal(T["3456_q5"][0], 6) and egal(T["3456_q5"][1], 6) and T["3456_q5"][2], "3456 : PA = PB = 6 m ; 6 < 8")
C.ok(egal(T["3457_q3"][0], 6) and egal(T["3457_q3"][1], 6), "3457 : AB = CD = 6 cm")
C.ok(egal(T["3457_q6"][0], 3) and T["3457_q6"][1] > 3, "3457 : OC = 3 cm, OM > 3 cm")
C.fin()
