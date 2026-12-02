# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_284.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : fractions exactes recalculées).
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig284", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_simplifier"] is True and T["cours_meme_num"] is True and T["cours_mixte"] is True, "cours : 6/9 = 2/3 ; 2/3 > 2/5 ; 7/4 = 1 + 3/4")
C.ok(T["cours_soustraire_entier"] == Fr(5, 8) and T["cours_duree"] == 45, "cours : 1 − 3/8 = 5/8 ; 3/4 h = 45 min")
C.ok(T["3294_enonce"] == (3, 12) and T["3296_enonce"] == (6, 3, 4, 12) and T["3293_enonce"] == 60, "énoncés : bandes, réservoir de 60 L")
C.ok(T["3299_enonce"] == (1, 2, 4, 8, 3, 6) and T["3301_enonce"] == 4 and T["3306_enonce"] == (6, Fr(3, 4)), "énoncés : mur, quarts, bouteilles")
C.ok(T["3295_enonce"] == (80, Fr(3, 8), Fr(1, 4), Fr(1, 8)) and T["3297_enonce"] == (500, Fr(2, 5), Fr(3, 10)), "énoncés : arrosage, serres")
C.ok(T["3300_enonce"] == (Fr(1, 2), Fr(3, 4)) and T["3312_enonce"] == 18, "énoncés : 1/2 et 3/4 ; 18 km")
C.ok(T["3294_q3"] == (True, 2, 3) and T["3296_q4"] == (True, True), "3294 : 24/36 = 2/3 ; 3296 : 2/3 = 8/12 > 7/12")
C.ok(T["3293_q4"] == (40, 45) and T["3299_q5"] == (Fr(3, 4), True), "3293 : 40 et 45 L ; 3299 : 3/4 et 2/6 < 1/2")
C.ok(T["3301_q1"] == (True, True) and T["3301_q5"] == (True, True), "3301 : 6/4 et 9/4 ; 7/4 < 8/4 = 2 < 9/4")
C.ok(T["3306_q4"] == (Fr(9, 2), 4.5) and T["3295_q5"] == (Fr(1, 4), True), "3306 : 4,5 L ; 3295 : il reste 1/4 < 3/8")
C.ok(T["3297_q5"] == (Fr(21, 20), True) and T["3312_q4"] == (Fr(2, 3), True, 12), "3297 : 21/20 > 1 ; 3312 : 2/3, 12 km")
C.fin()
