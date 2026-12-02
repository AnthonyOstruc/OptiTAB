# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_319.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : fractions décimales, rangs et écritures à virgule recalculés exactement.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig319", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_bande"] == "0{,}7" and T["cours_tr_tableau"] == F(2347, 100), "cours : 0,7 et 23,47")
C.ok(T["cours_tr_echanges"] == (1, 1) and T["cours_tr_monnaie"] == 275, "cours : échanges, 2,75 euros")
C.ok(T["cours_tr_compteur"] == ["0{,}98", "0{,}99", "1", "1{,}01"], "cours : compteur")
C.ok(T["4392_q1"] == (F(7, 10), F(38, 100)) and T["4394_q3"] == (210, True), "4392 et 4394")
C.ok(T["4395_q2"] == (F(609, 100), F(143, 10)), "4395 : décompositions")
C.ok(T["4398_q2"] == F(5836, 100) and T["4398_q3"] == (583, 6, F(5836, 100)), "4398 : rangs et dixièmes")
C.ok(T["4397_q2"] == (True, F(604, 100)) and T["4397_q3"] == (F(417, 100),) * 3, "4397 : écritures")
C.ok(T["4401_q2"] == (True, False) and T["4401_q3"] == (True, True), "4401 : zéros")
C.ok(T["4400_q3"] == (305, 350, 45) and T["4402_q1"] == F(143, 100), "4400 et 4402")
C.ok(T["4403_q3"] == ["3{,}01", "3", "2{,}99", "2{,}98"] and T["4393_q1"] == (F(24, 10), F(28, 10)), "4403 et 4393")
C.ok(F(458, 10) + F(1, 10) == F(459, 10) and F(459, 10) + F(1, 10) == 46 and F(98, 10) + F(2, 10) == 10, "compteurs A et 9,8")
C.ok(4 * 100 + 30 == 430 and 200 - 150 == 50 and F(125, 100) == F(5, 4), "4400 et 4402 : centimes et cases")
C.ok(2 + F(5, 10) + F(3, 100) == F(253, 100) and 4 + F(1, 10) + F(7, 100) == F(417, 100), "4395 : bouliers")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
