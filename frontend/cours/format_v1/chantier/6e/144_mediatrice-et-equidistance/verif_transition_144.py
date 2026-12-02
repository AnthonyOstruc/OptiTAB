# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_144.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : distances et positions mesurées sur les coordonnées tracées).
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig144", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def proches(a, b, tol=1e-6):
    return len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b))


C.ok(T["cours_reconnaitre"] == [True, False, False], "cours : seule (d1) est la médiatrice")
C.ok(proches(T["cours_equerre"], (2.5, 2.5)) and T["cours_regions"] == (True, True), "cours : 2,5 cm ; régions")
C.ok(proches(T["cours_test_points"], (4, 4, 3, 3.5)) and T["cours_isocele_base"] == 0, "cours : R et S ; GE = GF")
C.ok(proches([T[k] for k in ("3462_enonce", "3467_enonce", "3470_enonce", "3468_enonce", "3476_enonce")], [7, 9, 8, 7, 8]),
     "énoncés : longueurs données seulement")
C.ok(T["3461_q1"] == (1, 2) and T["3461_q2"] is True and T["3461_q5"] == 2, "3461 : 1 et 2 cm ; penchée ; deux codages")
C.ok(T["3462_q1"] == 3.5 and T["3462_q4"] == (4.6, 4.6) and T["3462_q5"] == (3, 4), "3462 : 3,5 ; 4,6 ; 3 et 4")
C.ok(proches(T["3464_q3"], (5, 5, 6)) and T["3464_q4"] is True, "3464 : 5, 5, 6 ; PA < PB")
C.ok(proches(T["3467_q3"], (6, 6, 6, 6)) and T["3467_q5"] is True, "3467 : quatre rayons de 6 ; mêmes droites")
C.ok(proches(T["3470_q3"], (6, 6, 6, 6.5)) and proches(T["3470_q4"], (5, 5)), "3470 : F et G ; CA = CB = 5")
C.ok(proches(T["3468_q3"], (6, 6, 6)) and T["3468_q4"] == 4.9, "3468 : A et A' à 6 cm ; AH ≈ 4,9")
C.ok(T["3473_q5"] is True and abs(T["3473_q6"] - 3) < 1e-9, "3473 : médiatrice sécante à la route ; milieu à 3 cm")
C.ok(T["3476_q4"] == 1 and T["3476_q5"] == 0, "3476 : un point pour 4 cm, aucun pour 3 cm")
C.ok(T["3479_q3"] == (True, True) and T["3479_q5"] == (9.0, 22.0), "3479 : (CD) ⊥ (AB) au milieu ; CD ≈ 9, périmètre 22")
C.ok(proches(T["3475_q4"], (math.sqrt(18),) * 4) and proches(T["3475_q5"], (5, 5, 4)), "3475 : OA ≈ 4,2 ; S à 5 cm, 4 cm de [AB]")
C.fin()
