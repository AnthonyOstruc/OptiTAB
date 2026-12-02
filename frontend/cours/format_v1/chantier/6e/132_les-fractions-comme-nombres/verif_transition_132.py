# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_132.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : fractions recalculées exactement).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig132", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_egal_1"] == (True, True, True) and T["cours_decimal"] and T["cours_non_decimal"] == 3,
     "cours : 3/4 < 1 = 4/4 < 5/4 ; 75/100 = 3/4 ; 1/3")
C.ok(T["3272_q3"] == [True, True, True, False] and T["3272_q5"] == F(1, 2), "3272 : comparaisons à 1 ; moitié")
C.ok(T["3274_q2"] == F(3, 5) and T["3274_q5"] == (True, F(3, 5)), "3274 : 3/5 = 6/10")
C.ok(T["3273_q5"] == F(5, 3), "3273 : B(5/3)")
C.ok(T["3275_q1"] == 3 and T["3275_q5"] == (2, F(25, 2)), "3275 : 4 × 3/4 = 3 ; 5 × 2/5 = 2, 5 × 5/2 = 12,5")
C.ok(T["3285_q2"] == F(1, 4) and T["3279_q5"], "3285 : 9/4 = 2 + 1/4 ; 3279 : 9/12 = 3/4")
C.ok(T["3278_q3"] == (3, 4, F(5, 8), F(13, 20), F(7, 3)) and T["3278_q5"] == F("4.9999999998"), "3278 : classement ; 6 × 0,83…")
C.ok(T["3280_q1"] == (4, 2) and T["3280_q4"] == (F(1, 7), F(4, 7), F(12, 7)), "3280 : 30 = 7 × 4 + 2 ; AM4 = 12/7")
C.ok(T["3286_q2"] == F(15, 2) and T["3286_q4"] == (18, 27), "3286 : 7,5 m ; 18 € et 27 €")
C.ok(T["3291_q4"] == F(5, 4) and T["3291_q5"] == (F(2, 3), 1.667), "3291 : 5/4 L ; 5/3 km = 1 + 2/3")
C.fin()
