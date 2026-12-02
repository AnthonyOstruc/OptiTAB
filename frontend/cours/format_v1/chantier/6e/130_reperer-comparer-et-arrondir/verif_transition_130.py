# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_130.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py, positions et comparaisons en fractions exactes ; énoncés sans réponse).
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig130", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_ranger"] and T["cours_intercaler"] and T["cours_unite"], "cours : rangement, intercalage, arrondi 8")
C.ok(all(T["cours_symboles"]) and T["cours_non_decimal"] == (True, True), "cours : symboles ; 1/3 ≈ 0,3 et 0,33")
C.ok(T["3213_enonce"] and T["3211_enonce"] and T["3212_enonce"] and T["3215_enonce"] == 47 and T["3214_enonce"] == 4,
     "énoncés sans la réponse")
C.ok(T["3209_q1"] == Fr(1, 10) and T["3209_q4"], "3209 : 0,1 ; 1,05 milieu de 1 et 1,1")
C.ok(all(T["3210_q1"]), "3210 : 2,5 > 2,15 ; 12,09 < 12,1 ; 0,305 < 0,35")
C.ok(T["3213_q1"] == (True, True) and T["3213_q3"] == (True, True), "3213 : 9,96 → 10 et 10,0 ; 2/3 → 0,7 et 0,67")
C.ok(T["3216_q3"] and T["3216_q4"], "3216 : R milieu ; M plus proche de 5,4")
C.ok(T["3217_q3"] == ["30,98", "31,05", "31,4", "31,45"] and T["3217_q4"], "3217 : qualifiés ; ordre décroissant")
C.ok(T["3211_q2"] and T["3211_q4"] == 9, "3211 : 4,65 ; 9 nombres")
C.ok(T["3215_q3"] == (Fr(4701, 100), Fr(4698, 100)) and T["3215_q5"] == 47, "3215 : 47,01 ; 46,98 ; total 47")
C.ok(T["3214_q4"] == Fr(39, 100) and T["3214_q5"] == (True, True), "3214 : il manque 0,39 € ; 29,40 < 30 < 35")
C.ok(T["3212_q2"] == (10, str(Fr(645, 100)), str(Fr(654, 100))) and T["3212_q3"] == (5, str(Fr(645, 100)), str(Fr(649, 100))),
     "3212 : de 6,45 à 6,54 (10 nombres) ; de 6,45 à 6,49 (5 nombres)")
C.ok(T["3229_q5"] == [Fr(348, 100), Fr(349, 100)], "3229 : 3,48 ou 3,49")
C.fin()
