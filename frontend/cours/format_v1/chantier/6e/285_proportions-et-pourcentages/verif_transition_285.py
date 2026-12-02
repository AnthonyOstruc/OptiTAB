# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_285.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : pourcentages et quantités en fractions exactes).
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig285", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_ligne_case"] == (Fr(1, 10), Fr(1, 100)) and T["cours_remise"] == (18, 42), "cours : ligne 10 %, case 1 % ; remise 18 €, prix 42 €")
C.ok(T["cours_decomposer"] == 84 and T["cours_piege_moyenne"] == (58, 70) and T["cours_bande_10cm"] == Fr(7, 2),
     "cours : 35 % de 240 = 84 ; 58 % et non 70 % ; 3,5 cm")
C.ok(T["3315_enonce"] == 100 and T["3320_enonce"] == (600, 15) and T["3317_enonce"] == (25, 12) and T["3314_enonce"] == 200,
     "énoncés : grille, collège, classe, enquête")
C.ok(T["3322_enonce"] == ((18, 40), (14, 28), (33, 60)) and T["3327_enonce"] == 4 and T["3321_enonce"] == 4, "énoncés : clubs, étiquettes, situations")
C.ok(T["3333_enonce"] == (2000, 80) and T["3323_enonce"] == ((15, 20), (18, 30)) and T["3324_enonce"] == (400, 70), "énoncés : budget, classes, déchets")
C.ok(T["3315_q3"] == (40, 15) and T["3315_q4"] == (8, 60), "3315 : 40 % et 15 % ; 8 % et 60 %")
C.ok(T["3320_q1"] == (9, 23) and T["3317_q2"] == 45, "3320 : 9 et 23 ; 3317 : 45 %")
C.ok(T["3314_q2"] == 45 and T["3314_q5"] == 55, "3314 : 45 % ; 55 %")
C.ok(T["3322_q1"] == "C" and T["3322_q3"] == (50, 55), "3322 : C ; 50 % et 55 %")
C.ok(T["3327_q1"] == (24, 56) and T["3327_q2"] == 25, "3327 : 24 € et 56 € ; 25 %")
C.ok(T["3321_q1"] == 210 and T["3321_q2"] == 12, "3321 : 210 m² ; 12 élèves")
C.ok(T["3333_q1"] == 20 and T["3333_q5"] == (200, 340, True), "3333 : 20 % ; 200 < 340 ≤ 400")
C.ok(T["3323_q1"] == (75, 60) and T["3323_q4"] == (66, Fr(135, 2)), "3323 : 75 % et 60 % ; 66 % contre 67,5 %")
C.ok(T["3324_q2"] == (140, 80, 60, 120) and T["3324_q5"] == 90, "3324 : 140, 80, 60, 120 kg ; 90 kg")
C.fin()
