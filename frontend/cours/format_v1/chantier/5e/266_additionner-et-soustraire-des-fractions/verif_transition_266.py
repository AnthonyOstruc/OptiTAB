# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_266.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici. Les égalités écrites dans les textes sont déjà
# recalculées une à une par verif_266_origine.py.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig266", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["2812"] == (F(2, 3), F(9, 11), 1, F(2, 3), F(3, 5), F(7, 10), F(3, 5)), "2812")
C.ok(T["2814"] == (F(5, 8), F(9, 10), F(1, 5), F(1, 3), F(5, 4)), "2814")
C.ok(T["2810"] == (F(2, 3), F(1, 3), 20, 15, 25) and 15 + 25 + 20 == 60, "2810")
C.ok(T["2817"] == (F(1, 2), 1, F(3, 5), F(15, 14), F(1, 6), F(10, 9), F(2, 3), F(9, 8), F(7, 4), F(1, 3)), "2817")
C.ok(T["2818"] == (F(1, 2), F(1, 2), F(4, 5), F(2, 5), F(5, 8), F(5, 6)) and F(1, 2) + F(3, 4) == F(5, 4), "2818")
C.ok(T["2819"] == (F(7, 8), F(1, 2), F(7, 10), F(7, 6), F(4, 7)) and F(7, 6) > 1, "2819")
C.ok(T["2830"] == (F(7, 8), F(5, 8), F(1, 8), F(25, 2)), "2830")
C.ok(T["2824"] == (F(3, 4), 180, F(1, 6), F(1, 12)) and 240 // 12 == 20, "2824")
C.ok(T["2815"] == (F(7, 8), F(1, 8), F(1, 4), (20, 10, 5, 5)) and sum((20, 10, 5, 5)) == 40, "2815")
C.ok(T["2811"] == (F(7, 9), F(2, 9), 8, F(4, 5), F(1, 5), True) and F(2, 9) * 18 == 4 and F(1, 4) * 100 == 25, "2811")
# cours : figures
C.ok(F(7, 8) - F(3, 8) == F(1, 2) and 1 - F(3, 10) == F(7, 10) and 2 - F(3, 4) == F(5, 4), "cours soustractions")
C.ok(F(2, 5) + F(1, 5) == F(3, 5) and F(3, 10) < F(2, 5) and F(3, 4) + F(2, 4) == 1 + F(1, 4) and F(6, 9) == F(2, 3), "cours")
C.fin()
