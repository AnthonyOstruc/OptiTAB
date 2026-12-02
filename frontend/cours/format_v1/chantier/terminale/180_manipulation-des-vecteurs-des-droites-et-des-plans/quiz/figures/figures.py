# -*- coding: utf-8 -*-
"""Figures du quiz « Manipulation des vecteurs, des droites et des plans de l'espace » (Terminale, notion 180).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outil commun : ../../figures/espace.py (perspective cavalière, étiquettes placées hors des traits).
Règles 3D (consigne du 30/11) : arêtes cachées, côtés de section posés sur une face cachée et segments
intérieurs en pointillés ; cube d'arête 1 dans le repère (A ; AB, AD, AE) ; énoncé sans réponse, corrigé en vert.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
import espace as es  # noqa: E402

PREAMBULE_EXTRA = es.STYLES
FIGURES = {}
POINTS = {}
C = es.sommets_pave(1, 1, 1)


def noms(f, pref=None):
    cx, cy = f.p((0.5, 0.5, 0.5))
    for k in "ABCDEFGH":
        x, y = f.p(C[k])
        f.label(C[k], f"${k}$", pref=(pref or {}).get(k, math.degrees(math.atan2(y - cy, x - cx))))


def cube(s=3.6, uy=es.UY):
    f = es.Fig(s, uy=uy)
    es.pave(f, C, noms=False)
    return f


# --------------------------------------------------------------- a1 : EF + FG + GC = EC
# La diagonale [AG] passait presque par F sur le dessin (coïncidence de perspective, quelle que soit la fuite) :
# on utilise [EC], qui passe loin de tous les sommets (contrôlé par le calcul dans verif_quiz.py).
POINTS["a1_vue"] = es.UY
f = cube()
noms(f)
FIGURES["a1_enonce"] = f.tikz()
f = cube()
f.vec(C["E"], C["F"], "eVecV")
f.vec(C["F"], C["G"], "eVecV")
f.vec(C["G"], C["C"], "eVecV")
f.vec(C["E"], C["C"], "eVecVC")          # diagonale intérieure : pointillés
noms(f)
FIGURES["a1_corrige"] = f.tikz()

# --------------------------------------------------------------- b4 : (EF) et (CG)
for nom, st in (("b4_enonce", "eDroiteO"), ("b4_corrige", "eDroiteV")):
    f = cube()
    f.ligne([C["E"], C["F"]], st, dessus=True)
    f.ligne([C["C"], C["G"]], st, dessus=True)
    noms(f)
    FIGURES[nom] = f.tikz()

# --------------------------------------------------------------- c2 : section par le plan (IJE), I milieu de [AB], J milieu de [AD]
I2, J2 = (0.5, 0, 0), (0, 0.5, 0)
POINTS["c2"] = {"I": I2, "J": J2, "E": C["E"]}
# Fuite (0,5 ; 0,34) : avec la fuite standard, D semblait à 0,3 cm du côté [EI] (contrôlé dans verif_quiz.py)
UY_C2 = (0.5, 0.34)
POINTS["c2_vue"] = UY_C2
f = cube(3.8, uy=UY_C2)
f.point(I2); f.point(J2)
noms(f, pref={"D": 180})
f.label(I2, "$I$", pref=-90)
f.label(J2, "$J$", pref=170)
FIGURES["c2_enonce"] = f.tikz()
f = es.Fig(3.8, uy=UY_C2)
f.fill([I2, J2, C["E"]], "eSection")
es.pave(f, C, noms=False)
f.ligne([C["E"], I2], "eRep", dessus=True)          # face avant ABFE : vue
f.ligne([I2, J2], "eRepC", dessus=True)             # face du dessous ABCD : cachée
f.ligne([J2, C["E"]], "eRepC", dessus=True)         # face de gauche ADHE : cachée
f.point(I2, "ptV"); f.point(J2, "ptV")
noms(f, pref={"D": 180})
f.label(I2, "$I$", style="eLblV", pref=-90)
f.label(J2, "$J$", style="eLblV", pref=170)
FIGURES["c2_corrige"] = f.tikz()

# --------------------------------------------------------------- épreuve : I milieu de [EF], J milieu de [FG], plan (ACJ)
IE, JE = (0.5, 0, 1), (1, 0.5, 1)
POINTS["ex"] = {"I": IE, "J": JE}
# Fuite (0,35 ; 0,35) : avec la fuite standard, I tombait à 0,3 cm de l'arête cachée [DH] (contrôlé dans verif_quiz.py)
UY_EX = (0.35, 0.35)
POINTS["ex_vue"] = UY_EX
f = cube(3.8, uy=UY_EX)
f.point(IE); f.point(JE)
noms(f, pref={"D": 180})
f.label(IE, "$I$", pref=90)
f.label(JE, "$J$", pref=0)
FIGURES["ex_contexte"] = f.tikz()

f = es.Fig(3.8, uy=UY_EX)
f.fill([C["A"], C["C"], JE, IE], "eSection")
es.pave(f, C, noms=False)
f.ligne([C["A"], C["C"]], "eRepC", dessus=True)     # face du dessous ABCD : cachée
f.ligne([C["C"], JE], "eRep", dessus=True)          # face de droite BCGF : vue
f.ligne([JE, IE], "eRep", dessus=True)              # face du dessus EFGH : vue
f.ligne([IE, C["A"]], "eRep", dessus=True)          # face avant ABFE : vue
f.point(IE, "ptV"); f.point(JE, "ptV")
noms(f, pref={"D": 180})
f.label(IE, "$I$", style="eLblV", pref=90)
f.label(JE, "$J$", style="eLblV", pref=0)
FIGURES["x7_corrige"] = f.tikz()

# x6 : (EG) parallèle à (AC), donc au plan (ACJ) ; E hors du plan (la section coupe le dessus suivant [IJ])
f = es.Fig(3.8, uy=UY_EX)
f.fill([C["A"], C["C"], JE, IE], "ePlanB")
es.pave(f, C, noms=False)
f.ligne([C["C"], JE], "eDroite", dessus=True)       # face de droite : vue
f.ligne([JE, IE], "eDroite", dessus=True)           # face du dessus : vue
f.ligne([IE, C["A"]], "eDroite", dessus=True)       # face avant : vue
f.ligne([C["A"], C["C"]], "eDroiteVC", dessus=True)  # face du dessous : cachée
f.ligne([C["E"], C["G"]], "eDroiteV", dessus=True)   # face du dessus : vue
f.point(IE); f.point(JE)
noms(f, pref={"D": 180})
f.label(IE, "$I$", pref=90)
f.label(JE, "$J$", pref=0)
FIGURES["x6_corrige"] = f.tikz()
