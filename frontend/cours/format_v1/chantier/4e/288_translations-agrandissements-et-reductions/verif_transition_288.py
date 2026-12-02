# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_288.py : structure (module commun) et valeurs
# des figures ajoutées (TRX de figures_transition.py), recalculées ici indépendamment des données DONNEES.
import importlib.util as _ilu
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig288", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T, D = FIG.TRX, FIG.DONNEES
C = Controle(ICI)
C.structure(nb=10, retires=[3674, 3676, 3677, 3678, 3680, 3682, 3683, 3685, 3688, 3689, 3690])

# 3671 : la forme et son image glissée ont les mêmes côtés
s71 = D["ex3671"]["S"]
img = FIG.tr(s71, (6, 0))
C.ok(all(math.isclose(math.dist(img[i], img[i - 1]), math.dist(s71[i], s71[i - 1])) for i in range(len(s71))), "3671 longueurs conservées")
# 3673 : aires 6 et parallélogramme ABB'A'
A, B, Cc = D["ex3673"]["ABC"]
A2, B2, _ = D["ex3673"]["A'B'C'"]
C.ok(T["3673_aire"] == 6 and abs((B[0] - A[0]) * (Cc[1] - A[1])) / 2 == 6, "3673 aire 6")
C.ok((B2[0] - A2[0], B2[1] - A2[1]) == (B[0] - A[0], B[1] - A[1]) and (A2[0] - A[0], A2[1] - A[1]) == (B2[0] - B[0], B2[1] - B[1]),
     "3673 parallélogramme")
# 3675 : coefficient 2,5, largeur 5
C.ok(math.isclose(T["3675_k"], 2.5) and math.isclose(T["3675_l"], 5), "3675 coefficient et largeur")
# 3672 : AA' = racine de 13
a, a2 = D["ex3672"]["A"], D["ex3672"]["A'"]
C.ok(math.isclose(T["3672_AA"], math.sqrt(13)) and (a2[0] - a[0], a2[1] - a[1]) == (3, 2) and round(math.sqrt(13), 1) == 3.6, "3672")
# 3679 : de A à E, 5 vers le bas puis 8 vers la droite
A79, E79 = D["ex3679"]["F"]["A"], D["ex3679"]["E"]
C.ok((E79[0] - A79[0], E79[1] - A79[1]) == (8, -5), "3679 déplacement (8 ; -5)")
# 3684 : quotients 2, 2, 2,2 ; réduction 0,5 (3 ; 4 ; 2,5)
C.ok([round(q, 2) for q in T["3684_q"]] == [2, 2, 2.2], "3684 quotients")
C.ok([F(x) * F(1, 2) for x in (6, 8, 5)] == [3, 4, F(5, 2)], "3684 JKL")
# 3681 : échelle 1/50
C.ok(T["3681"] == (4.5, 3.5, 90, 4, 3.2), "3681 dimensions réelles, porte, lit")
C.ok(9 * 7 * 50 * 50 == 450 * 350 and 450 * 350 == 157500, "3681 aires")
# 3686 : longueurs des trajets
l1, l2, l3 = T["3686"]
C.ok(round(l1, 2) == 3.61 and round(l2, 2) == 4.47 and round(l3, 2) == 5.39 and round(l1 + l2 - l3, 2) == 2.69, "3686 trajets")
R, R2 = D["ex3686"]["R"], D["ex3686"]["R_2"]
C.ok((R[0] - R2[0], R[1] - R2[1]) == (-5, 2), "3686 retour : 5 à gauche, 2 en haut")
# 3687 : aires 12 et 27
C.ok(T["3687"] == (12, 27) and F(27, 12) == F(9, 4) and F(75, 12) == F(25, 4), "3687 aires")
# 3691 : ombres
C.ok(math.isclose(T["3691_q5"], 10) and math.isclose(T["3691_q6"], 6), "3691 ombres de 1 m et 60 cm")
C.ok(F(200, 20) == 10 and F(300, 50) == 6, "3691 coefficients")
C.fin()
