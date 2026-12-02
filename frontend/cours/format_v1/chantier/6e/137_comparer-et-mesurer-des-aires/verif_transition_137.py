# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_137.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : aires et conversions recalculées en fractions exactes).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig137", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def D(s):
    return F(s.replace(",", "."))


C.ok(T["cours_reperes_aires"] == 5 and T["cours_conversion"] == 10000 and T["cours_etagere"] == (80, D("0,8"))
     and T["cours_largeur"] == 4, "cours : repères, × 100, 80 dm² = 0,8 m², largeur 4 m")
C.ok(T["3398_q4"] == (8, 8) and T["3399_q5"] == [5, 6, 6, 7], "3398 : 8 = 8 carreaux ; 3399 : B < C = D < A")
C.ok(T["3402_q4"] == [24, 12, 6, 3] and T["3402_q5"] == 18, "3402 : 24, 12, 6, 3 ; 18 u")
C.ok(T["3401_q1"] == 5 and T["3401_q3"] == (400, D("8,5")) and T["3401_q4"] == (100, 500) and T["3401_q5"] is True,
     "3401 : 400 cm², 8,5 dm², 500 cm², rangement")
C.ok(T["3404_q3"] == D("8,4") and T["3404_q5"] == 5 and T["3404_q6"] == 49, "3404 : 8,4 m² ; 5 cm ; 49 cm²")
C.ok(T["3406_q1"] == (6, 4), "3406 : 6 m et 4 m")
C.ok(T["3411_q2"] == [12, 12, 10, 8] and T["3411_q3"] == [14, 16, 14, 18], "3411 : aires et périmètres")
C.ok(T["3417_q2"] == 25 and T["3417_q5"] == (4, D("113,40")), "3417 : 25 dm² ; 4 restent ; 113,40 €")
C.ok(T["3403_q2"] == (D("1,89"), D("1,2")) and T["3403_q4"] == (D("19,82"), 15, 20), "3403 : 1,89 et 1,2 m² ; 4 pots")
C.ok(T["3400_q5"] == (60, 80) and T["3400_q6"] == (60, 60), "3400 : 4 sachets ; 60 salades")
C.fin()
