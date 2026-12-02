# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_136.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : périmètres recalculés avec π ≈ 3,14 en fractions exactes).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig136", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
FG = FIG.FIGURES
C = Controle(ICI)
C.structure(nb=10)


def D(s):
    return F(s.replace(",", "."))


C.ok(T["cours_demi_perimetre"] == (D("19,5"), 39) and T["cours_retrouver"] == (D("7,5"), 9) and T["cours_proportionnel"]
     and T["cours_pi_valeur"] == 3.14 and T["cours_dalles"] == (D("18,5"), D("18,84"), 19),
     "cours : 39 m ; 7,5 cm et 9 m ; π ≈ 3,14 ; 18,5 < 18,84 < 19")
C.ok(T["3762_enonce"] == 2 and T["3767_enonce"] == 20, "énoncés 3762 et 3767")
C.ok(all("otGreenDark" not in FG[n] for n in ("tr3762_enonce", "tr3767_enonce")), "énoncés sans vert")
C.ok(T["3761_q3"] == (36, 26) and T["3761_q4"] == 2, "3761 : aire 36, périmètre 26 ; écart 2")
C.ok(T["3762_q1"] == [3.15, 3.15, 3.14] and T["3762_q3"] == D("150,8"), "3762 : quotients ; 150,8 cm")
C.ok(T["3765_q1"] == (6, D("3,5")) and T["3765_q4"] == (D("9,42"), D("18,84")) and T["3765_q5"] == (D("37,68"), D("37,68")),
     "3765 : 6 et 3,5 ; 9,42 et 18,84 ; 37,68")
C.ok(T["3763_q2"] == 9 and T["3763_q3"] == 32, "3763 : 9 m ; 32 cm")
C.ok(T["3764_q4"] == (D("2,28"), D("2,28")), "3764 : 2,28 cm de plus")
C.ok(T["3766_q3"] == (100, D("107,4"), D("17,6")), "3766 : 107,4 m ; reste 17,6 m")
C.ok(T["3767_q1"] == 10, "3767 : demi-périmètre 10 cm")
C.ok(T["5572_q3"] == (D("15,7"), D("25,7")), "5572 : 15,7 et 25,7 cm")
C.ok(T["5573_q4"] == D("1538,6") and T["5573_q5"] == (2, 200), "5573 : 1 538,6 m ; 200 tours")
C.ok(T["3760_q3"] == (D("399,22"), D("401,104")), "3760 : 399,22 m et 401,104 m")
C.fin()
