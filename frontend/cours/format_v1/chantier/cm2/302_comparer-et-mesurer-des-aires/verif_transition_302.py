# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_302.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig302", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def aire(p):
    return abs(sum(Q(x) * v - Q(u) * y for (x, y), (u, v) in zip(p, p[1:] + p[:1]))) / 2


C.ok(T["cours_superposer"] == (4, 6) and 4 < 6, "cours : A (4 carreaux) tient dans B (6 carreaux)")
C.ok(T["cours_decouper"] == 8 and aire([(0, 0), (4, 0), (5, 2), (1, 2)]) == 8, "cours : parallélogramme 4 × 2 = rectangle 8")
C.ok(T["cours_demi"] == (3, 3, Q(9, 2)) and aire([(0, 0), (3, 0), (0, 3)]) == Q(9, 2), "cours : triangle 4,5 u")
C.ok(T["cours_L"] == (42, 42) and aire(FIG.L_SHAPE) == 42, "cours : pièce en L 42 m²")
C.ok(T["cours_conversion"] == 320 and T["cours_unite4"] == 20 and T["cours_m2"] == 100, "cours : conversions et unités")
C.ok(T["4076_enonce"] == 3, "énoncé 4076")
C.ok(T["4078_q2"] == (6, 6) and T["4078_q3"] == (6, 6), "4078 : 6 carreaux conservés")
C.ok(T["4085_q3"] == 6 and T["4074_q3"] == 32 and T["4076_q3"] == 270, "4085, 4074, 4076")
C.ok(T["4083_q3"] == (8, 21, True), "4083 : encadrement 8 à 21")
C.ok(T["4077_q1"] == 42, "4077 : 48 − 6 = 42")
C.ok(T["4093_q1"] == (2500, 4, 12) and T["4093_q3"] == (10, 2) and 48 == (400 // 50) * (300 // 50), "4093 : dalles et boîtes")
C.ok("otGreenDark" not in FIG.FIGURES["tr4076_enonce"], "énoncé 4076 sans réponse")
C.fin()
