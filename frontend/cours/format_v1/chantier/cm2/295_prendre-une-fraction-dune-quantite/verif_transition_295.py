# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_295.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig295", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def de(f, n):
    return f * n


C.ok(T["cours_classe"] == (9, de(Fr(2, 3), 27), 27 - de(Fr(2, 3), 27)), "cours : 2/3 de 27 = 18, reste 9")
C.ok(T["cours_kg"] == (125, de(Fr(3, 8), 1000)), "cours : 3/8 de 1 000 g = 375 g")
C.ok(T["cours_touts"] == (de(Fr(1, 2), 12), de(Fr(1, 2), 30), True), "cours : moitiés de 12 m et 30 m, barres proportionnelles")
C.ok(T["cours_cinq_quarts"] == (5, de(Fr(5, 4), 20)), "cours : 5/4 de 20 m = 25 m")
C.ok(T["cours_moitie_quart"] == (de(Fr(1, 2), 80), de(Fr(1, 4), 80), de(Fr(3, 4), 80)), "cours : moitié, quart, trois quarts de 80")
C.ok(T["cours_pommes"] == (de(Fr(4, 5), 35), de(Fr(1, 5), 35)), "cours : 4/5 de 35 = 28, reste 7")
C.ok(T["3927_q1"] == de(Fr(1, 3), 24), "3927 : un tiers de 24 = 8")
C.ok(T["3931_q3"] == (8, 3, (2, 2)) and 4 * Fr(2, 3) == Fr(8, 3) == 2 + Fr(2, 3), "3931 : 4 × 2/3 = 8/3 = 2 + 2/3")
C.ok(T["3937_q3"] == (de(Fr(3, 4), 24), de(Fr(3, 4), 32)), "3937 : 3/4 de 24 et de 32")
C.ok(T["3935_q3"] == (de(Fr(1, 2), 600), de(Fr(1, 4), 600), de(Fr(3, 4), 600)), "3935 : 300, 150, 450 g")
C.ok(T["3942_q3"] == (de(Fr(7, 12), 72), (72 - de(Fr(7, 12), 72)) / 6), "3942 : 42 L et 5 arrosoirs de 6 L")
C.ok(T["3947_q1"] == (de(Fr(3, 5), 120), de(Fr(2, 5), 120)), "3947 : 72 réservées, 48 non réservées")
C.fin()
