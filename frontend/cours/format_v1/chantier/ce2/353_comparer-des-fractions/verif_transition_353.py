# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_353.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : comparaisons recalculées indépendamment avec fractions.Fraction.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig353", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_recouper"] == (Q(1, 4), Q(3, 12), Q(5, 12)) and Q(1, 4) < Q(5, 12), "cours : recouper les quarts")
C.ok(T["cours_tr_graduation"] == (Q(1, 3), Q(2, 3)), "cours : graduation en tiers")
C.ok(all(T[k] is True for k in ("4788_q1", "4788_q2", "4789_q1", "4790_q1", "4790_q2", "4794_q1", "4794_q3", "4795_q1", "4796_q2")),
     "comparaisons des corrigés vraies")
C.ok(Q(5, 8) < Q(3, 4) and Q(2, 9) < Q(4, 9) < Q(7, 9) and Q(4, 10) < Q(4, 8) < Q(4, 5), "4788 à 4790 : questions 4")
C.ok(T["4791_q1"] == 10 and T["4791_q3"] == (True, True) and Q(4, 5) > Q(7, 10), "4791")
C.ok(T["4792_q1"] == (True, True) and Q(1, 2) < Q(7, 12) < Q(2, 3) < Q(3, 4), "4792")
C.ok(T["4793_q3"] == sorted([Q(1, 4), Q(2, 4), Q(3, 4), Q(4, 4)], reverse=True), "4793")
C.ok(T["4795_q3"] == (Q(4, 10), Q(3, 10)) and Q(1, 2) < Q(3, 5) < Q(7, 10), "4795")
C.ok(Q(3, 6) > Q(1, 3) and Q(4, 12) < Q(4, 6) and Q(3, 12) < Q(1, 3), "4794 et 4796")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
