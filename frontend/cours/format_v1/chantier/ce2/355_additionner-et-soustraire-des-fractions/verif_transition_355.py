# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_355.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : sommes et différences recalculées indépendamment avec Fraction.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig355", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_reunir"] == Q(5, 10) and T["cours_tr_quart"] == Q(3, 8) and T["cours_tr_reste"] == Q(5, 8), "cours : réunir et compléter")
C.ok(T["cours_tr_erreur"] == Q(2, 5) and T["cours_tr_verif"] == Q(7, 10), "cours : erreur et vérification")
C.ok(T["4806_q3"] == Q(2, 3) and Q(8, 12) + Q(2, 12) == Q(5, 6), "4806")
C.ok(T["4807_q2"] == Q(9, 10) and T["4807_q3"] == Q(1, 2) and Q(5, 10) - Q(3, 10) == Q(1, 5), "4807")
C.ok(T["4808_q1"] == Q(1, 3) and T["4808_q2"] == Q(1, 2) and Q(2, 3) + Q(1, 6) == Q(5, 6), "4808")
C.ok(T["4809_q1"] == (Q(1, 2), Q(3, 4)) and T["4809_q2"] == Q(1, 8) and Q(7, 8) - Q(1, 4) == Q(5, 8), "4809")
C.ok(T["4810_q1"] == (Q(1, 3), Q(1, 4)) and Q(1, 6) + Q(1, 12) + Q(1, 4) == Q(1, 2), "4810")
C.ok(T["4811_q1"] == 1 and T["4811_q2"] == Q(1, 4) and 1 - Q(2, 3) == Q(2, 6), "4811")
C.ok(T["4812_q1"] == Q(5, 8) and T["4812_q3"] == 1 and Q(3, 8) - Q(1, 8) == Q(1, 4), "4812")
C.ok(T["4813_q3"] == Q(1, 2) and 1 - Q(1, 4) - Q(1, 2) == Q(1, 4), "4813")
C.ok(T["4814_q1"] is True and T["4814_q3"] is True and Q(1, 3) + Q(1, 6) == Q(1, 2), "4814")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
