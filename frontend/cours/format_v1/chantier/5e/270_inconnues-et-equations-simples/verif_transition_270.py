# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_270.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes. verif_270_origine.py
# recalcule déjà chaque résultat des textes.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig270", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours"] == (17, 2, 10) and 17 - 6 == 11 and 3 * F(2, 3) == 2, "cours")
C.ok(T["2897"] == (15, 33, [21, 28, 35], 0, 6, 0) and 4 * F(5, 2) - 1 == 9, "2897")
C.ok(T["2896_q3"] == (28, F(13, 10), 23) and T["2896_q4"] == (-7, 4, 23), "2896")
C.ok(T["2898"] == (7, 12, F(13, 5), F(3, 4), F(3, 7)) and 4 * F(9, 2) == 18 and 3 * 4 == 12, "2898")
C.ok(T["2903"] == (F(9, 4), F(-13, 10), -10, F(7, 2), 4, F(15, 2), F(1, 2), F(3, 5), F(7, 12), F(7, 3))
     and T["2903_q4"] == (6, 9, 2.33) and 2 < F(7, 3) < 3, "2903")
C.ok(T["2901"] == (F(47, 10), F(9, 4), F(3, 2), -5, 50), "2901")
C.ok(T["2908"] == (26, F(11, 2), F(3, 5), 12, -2, F(13, 2)) and F(3, 4) / 4 != 3, "2908")
C.ok(T["2914"] == (F(18, 5), F(9, 20), 450, 500, F(9, 2), F(9, 10)), "2914")
C.ok(T["2900"] == (F(15, 2), F(-3, 2), 27, [39, 43, 47], 9, F(1, 2), 0) and 4 * F(1, 2) + 7 == 9, "2900")
C.ok(T["2902"] == (30, 540, F(11, 2), F(7, 2)) and T["2902_q5"] == (F(15, 2), 64, 4) and 30 * 2 == 60, "2902")
C.fin()
