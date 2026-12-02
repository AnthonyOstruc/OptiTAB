# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_131.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : chaque nombre dessiné recalculé en fraction exacte).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig131", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def q(s):
    return F(s.replace(",", "."))


C.ok(T["cours_complements"] == 1 and T["cours_virgules"] == (q("15,3"), 15300), "cours : 0,65 + 0,35 = 1 ; 15,3")
C.ok(T["3230_enonce"] == 319 and T["3238_enonce"] == (85, 75, 350) and T["3239_enonce"] == 1504, "énoncés : données")
C.ok(T["3241_enonce"] == q("9,8") and T["3250_enonce"] == 4 and T["3244_enonce"] == 5, "énoncés : sans la réponse")
C.ok(T["3231_q6"] == (15, 120), "3231 : 1,5 × 10 = 15 ; 12 × 10 = 120")
C.ok(T["3232_q5"] == (312, q("3,12")), "3232 : 312 mm² = 3,12 cm²")
C.ok(T["3238_q3"] == q("0,72") and T["3238_q5"] == (q("0,85"), q("0,75"), q("0,35")), "3238 : 0,72 ; conversions")
C.ok(T["3239_q1"] == (q("150,4"), q("15,04"), q("1,504"), q("0,1504")) and T["3239_q4"] == 4, "3239 : virgules ; 8 × 0,5")
C.ok(T["3240_q2"] == (32, 32) and T["3240_q4"] == (q("35,2"), q("40,5")), "3240 : × 5 ; × 11 et × 9")
C.ok(T["3241_q4"] == q("2,45") and T["3250_q4"] == (q("6,51"), q("9,3")), "3241 : 2,45 ; 3250 : 6,51 < 9,30")
C.ok(T["3249_q2"] == q("28,6") and T["3249_q5"] == (36, q("30,6")), "3249 : 28,6 m ; 36 kg, 30,60 €")
C.ok(T["3244_q4"] == (96, q("70,17")) and T["3244_q5"] == q("23,39") and T["3244_q6"] == (q("5,4"), q("0,6")),
     "3244 : recette, bénéfice, partage, lait")
C.fin()
