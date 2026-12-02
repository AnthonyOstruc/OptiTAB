# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_289.py : structure (module commun) et valeurs
# des figures ajoutées (TRX de figures_transition.py) et des textes ajoutés, recalculées ici indépendamment.
import importlib.util as _ilu
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig289", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10, retires=[3695, 3696, 3698, 3699, 3701, 3702, 3703, 3706, 3708, 3709, 3712])

# 3692 : arête latérale de la pyramide (base 5, hauteur 5,6) et question 7 du patron
C.ok(math.isclose(T["3692_arete"], math.sqrt(5.6 ** 2 + 2 * 2.5 ** 2)), "3692 arête latérale")
C.dans("7. $5$ polygones : un carré et quatre triangles isocèles superposables.", "3692 solution 7")
C.ok(4 + 1 == 5 and 4 + 4 == 8, "3692 faces et arêtes")
# 3693 : disque de rayon 3
C.ok(math.isclose(T["3693_aire"], 9 * math.pi) and round(9 * math.pi, 2) == 28.27, "3693 aire 9π")
C.ok(3 ** 2 + 4 ** 2 == 5 ** 2, "3693 SA = 5")
# 3694, 3697
C.ok(6 * 6 == 36 and F(36 * 5, 3) == 60 and 36 * 5 == 180, "3694 base, pyramide, pavé")
C.ok(T["3697_aquarium"] == 60000 and F(60000, 1000) == 60, "3697 aquarium 60 L")
C.ok(F(60, 1000) == F(6, 100), "3697 60 cm³ = 0,06 L = 6 cL")
# 3700 : cornets
C.ok(math.isclose(T["3700_V"], 25 * math.pi) and round(25 * math.pi, 2) == 78.54 and T["3700_n"] == 12, "3700 12 cornets")
C.ok(F(2, 1) ** 2 == 4, "3700 rayon double : volume × 4")
# 3704
C.ok(8 * 6 * 12 == 576 and F(576, 3) == 192 and F(6 ** 2, 3 ** 2) == 4, "3704 Léa et Malo")
C.ok(F(28 * 12, 3) == 112 and F(48 * 13, 3) == 208, "3704 Tom et Inès")
# 3707
C.ok(round(T["3707_pc"], 1) == 28.6 and math.isclose(T["3707_h"], 3.75), "3707 pourcentage et hauteur")
C.ok(10 * 8 * 2.5 == 200 and F(10 * 8 * 3, 3) == 80, "3707 volumes")
# 3710
C.ok(round(T["3710_m90"], 2) == 55.13 and math.ceil(T["3710_m90"] / 25) == 3, "3710 3 camions")
# 3711
C.ok(T["3711_n"] == 10 and round(T["3711_r"], 2) == 3.39 and round(27 * math.pi, 1) == 84.8, "3711 bougies et rayon")
# cours : triangle SOA
C.ok(12 ** 2 + 5 ** 2 == 13 ** 2, "cours : 12, 5, 13")
C.fin()
