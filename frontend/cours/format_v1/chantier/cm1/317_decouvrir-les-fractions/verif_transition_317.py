# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_317.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : fractions, décompositions et encadrements recalculés exactement.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig317", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_droite"] == (F(11, 4), True) and T["cours_entier"] == 2, "cours : onze quarts, huit quarts")
C.ok(T["4362_q2"] == (F(3, 4), F(8, 6)) and T["4362_q3"] == F(5, 8), "4362 : lecture et partie blanche")
C.ok(T["4363_q3"] == (F(3, 5), 3), "4363 : ce qui reste")
C.ok(T["4365_q1"][1] == F(1, 3) and T["4365_q2"] == (F(1, 2), F(1, 4)) and F(1, 2) + 2 * F(1, 4) == 1, "4365 : aires")
C.ok(T["4366_q3"] == [">", "<", "=", ">"], "4366 : comparaison à 1")
C.ok(T["4368_q2"] == ((3, 5), True) and T["4368_q3"] == (3, 0), "4368 : décompositions")
C.ok(T["4369_q2"] == ((F(17, 5), True), (F(16, 3), True)), "4369 : encadrements")
C.ok(T["4370_q3"] == (7, 28), "4370 : sept galettes distribuées")
C.ok(T["4373_q3"] == (15, True), "4373 : quinze vingtièmes")
C.ok(T["4376_q3"] == (6, 3), "4376 : moitié et quart de B")
C.ok(T["4374_q3"] == (F(23, 4), True, 2), "4374 : ruban et erreur de Noé")
C.ok(F(3, 8) + F(1, 8) == F(1, 2) and 3 + F(2, 5) == F(17, 5) and 2 + F(3, 4) == F(11, 4) and F(9, 2) == 4 + F(1, 2),
     "décompositions des questions 4")
C.ok(2 + F(1, 4) == F(9, 4) and 5 + F(3, 4) == F(23, 4) and F(5, 2) == 2 + F(1, 2), "rubans et galettes")
C.ok(F(12, 4) == 3 and not (3 < F(12, 4) < 4) and 3 <= F(12, 4) < 4, "proposition d'Inès")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
