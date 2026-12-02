# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_354.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : longueurs et conversions recalculées indépendamment.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig354", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_intervalles"] == (5, 4), "cours : cinq traits, quatre intervalles")
C.ok(T["cours_tr_zero"] == Q(5, 8) and T["cours_tr_unites"] == Q(11, 4), "cours : tracés")
C.ok(T["4797_q1"] == 4 and T["4797_q3"] is True and 1 < Q(7, 4) < 2, "4797")
C.ok(T["4798_q1"] == 4 and T["4798_q3"] == (1, 3) and Q(1, 4) * 4 == 1, "4798")
C.ok(T["4799_q3"] == (8, 9) and (1 + Q(3, 4)) * 4 == 7, "4799")
C.ok(T["4800_q1"] == Q(1, 10) and T["4800_q2"] is True and 2 * Q(1, 5) == Q(4, 10), "4800")
C.ok(T["4801_q1"] is True and T["4801_q3"] is True and Q(1, 2) == Q(5, 10), "4801")
C.ok(T["4802_q3"] is True and Q(1, 4) == Q(2, 8), "4802")
C.ok(T["4803_q1"] == (Q(7, 10), Q(8, 10)) and Q(7, 10) < Q(74, 100) < Q(8, 10), "4803")
C.ok(T["4804_q3"] == (8, 4) and 2 * 3 == 6, "4804")
C.ok(T["4805_q3"] == (1, 3) and Q(2, 4) * 4 == 2, "4805")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
