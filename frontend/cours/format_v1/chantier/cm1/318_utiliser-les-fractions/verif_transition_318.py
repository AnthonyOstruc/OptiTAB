# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_318.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : abscisses, fractions égales, comparaisons et calculs recalculés exactement.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig318", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_soustraire"] == F(3, 6) and T["cours_tr_dixiemes"] == F(27, 10), "cours : retrait, dixièmes")
C.ok(T["cours_tr_ordre"] == [F(1, 3), F(2, 3), 1, F(4, 3)], "cours : rangement des tiers")
C.ok(T["4377_q3"] == (True, True) and T["4378_q2"] == (True, True), "4377 et 4378 : deux écritures")
C.ok(T["4390_q2"] == (True, 28, True), "4390 : sept moitiés en huitièmes")
C.ok(T["4386_q2"] == (True, True) and T["4386_q3"] == [F(1, 5), F(4, 5), 1, F(7, 5)], "4386 : comparaisons")
C.ok(T["4382_q2"] == (1, F(1, 2), 1) and T["4382_q3"] == (True, F(13, 4), True), "4382 : sommes")
C.ok(T["4383_q1"] == F(4, 9), "4383 : complément")
C.ok(T["4381_q2"] == (50, 500) and T["4381_q3"] == (5, 2.5), "4381 : farine et corde")
C.ok(T["4387_q3"] == (F(13, 4), True) and T["4389_q3"] == (2, True), "4387 et 4389")
C.ok(T["4391_q3"] == (6, 6, 12, 24), "4391 : après le don")
C.ok(F(5, 6) - F(1, 12) == F(9, 12) and F(11, 4) - F(7, 20) == F(48, 20) == 2 + F(8, 20), "4383 : changements de partage")
C.ok(F(3, 2) == F(6, 4) == F(9, 6) == F(15, 10) and F(2, 3) != F(3, 2) and F(5, 4) != F(3, 2), "4390 : égales à 3/2")
C.ok(F(12, 6) - F(7, 6) - F(2, 6) == F(1, 2) and 1 - F(4, 6) == F(1, 3), "4389 : restes")
C.ok(5 + F(7, 10) == F(57, 10) and F(37, 10) == 3 + F(7, 10) and 4 + F(3, 10) == F(43, 10), "4378 : dixièmes")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
