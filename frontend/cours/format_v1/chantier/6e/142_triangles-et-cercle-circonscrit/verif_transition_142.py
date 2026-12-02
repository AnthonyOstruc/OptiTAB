# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_142.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs et angles mesurés sur les coordonnées tracées).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig142", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def proches(a, b, tol=1e-6):
    return len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b))


C.ok(proches(T["cours_isocele_angles"], (36, 72, 72)), "cours : isocèle 36°, 72°, 72°")
C.ok(abs(T["3509_q3"] - 90) < 1e-6 and T["3509_q5"] == (True, True), "3509 : angle droit en H ; équilatéral et rectangle isocèle")
C.ok(proches(T["3503_q1"], (4.5, 5)) and proches(T["3503_q3"], (4.5, 5)) and proches(T["3503_q5"], (6, 6)),
     "3503 : KM = 4,5 ; LM = 5 (M et M') ; RS = RT = 6")
C.ok(T["3506_q1"] == (7, 1) and T["3506_q3"] == [5, 9] and T["3506_q4"] == (6, True), "3506 : 3 + 4 = 7 ; 5 et 9 ; aplati")
C.ok(T["3515_q1"] == 55 and T["3515_q6"] == (True, True), "3515 : 180 − (48 + 77) = 55 ; pas deux obtus")
C.ok(T["3521_q4"] == (10, 20), "3521 : rayon 10 cm, diamètre 20 cm")
C.ok(proches(T["3517_q3"], (60, 120)), "3517 : EFG = 60°, GFI = 120° sur la figure")
C.ok(proches(T["3520_q2"], (65, 50)), "3520 : 65° en T, 50° en R")
C.fin()
