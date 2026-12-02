# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_135.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs recalculées en fractions exactes).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig135", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def D(s):
    return F(s.replace(",", "."))


C.ok(T["cours_convertir"] == (4200, D("0,58")) and T["cours_m_cm"] == (D("3,06"), D("0,6")) and T["cours_comparer"] == 22
     and T["cours_triangle_equi"] == D("9,6") and T["cours_reperes"] == 4, "cours : 4 200 m, 0,58 m, 3,06 m, 22 cm, 9,6 cm")
C.ok(T["3378_enonce"] == 7 and T["3381_enonce"] == 2 and T["3384_enonce"] == 1, "énoncés 3378, 3381, 3384")
C.ok(T["3377_q4"] == D("6,5") and T["3377_q5"] == (D("14,2"), True), "3377 : 6,5 cm ; triangle 5 ; 6,5 ; 2,7 → 14,2 cm")
C.ok(T["3378_q3"] == 4 and T["3378_q4"] == 3 and T["3378_q5"] == 2, "3378 : unités, corrections, porte de 2 m")
C.ok(T["3380_q3"] == (20, 26) and T["3380_q4"] == 20, "3380 : 20 cm et non 26 cm ; carré 20 cm")
C.ok(T["3381_q4"] == D("2,35") and T["3381_q5"] == (260, D("1,05")), "3381 : 2,35 m ; 260 cm ; 1,05 km")
C.ok(T["3384_q1"] == [342, 335, 308, 345, 339] and T["3384_q4"] == (D("3,08"), D("3,8")) and T["3384_q5"] == 55,
     "3384 : sauts en cm ; 3,08 m ; 55 cm")
C.ok(T["3385_q4"] == D("4,7") and T["3385_q5"] == D("4,5"), "3385 : 4,7 cm ; 4,5 cm")
C.ok(abs(T["3387_q1"][0] - 2.5) < 1e-12 and T["3387_q5"] is True, "3387 : écartement AB = 2,5 cm ; CD > AB")
C.ok(T["3390_q3"] == D("98,5") and T["3390_q5"] == (D("376,2"), D("0,5")), "3390 : 98,5 m ; 376,20 € ; reste 0,5 m")
C.ok(T["3391_q2"] == [950, 1700, 1800, 2400, 3150] and T["3391_q5"] == (2, 17000), "3391 : étapes rangées ; 17 000 pas")
C.ok(T["3396_q2"] == [75, 80, 95, 110, 120] and T["3396_q4"] == ([550, 1100, 1650, 2200], True), "3396 : côtés rangés ; 4 tours")
C.fin()
