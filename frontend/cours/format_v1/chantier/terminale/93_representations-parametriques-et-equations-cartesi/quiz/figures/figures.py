# -*- coding: utf-8 -*-
"""Figures du quiz « Représentations paramétriques et équations cartésiennes » (Terminale, notion 93).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outil commun : ../../figures/espace.py (parties cachées CALCULÉES, étiquettes placées hors des traits).
Règles 3D (consigne du 30/11) : arêtes cachées, côtés de section posés sur une face cachée et segments
intérieurs en pointillés ; coordonnées exactes de l'énoncé (cube d'arête 1, repère (A ; AB, AD, AE)) ;
étiquettes jamais sur un trait ; énoncé sans réponse, corrigé en vert.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
import espace as es  # noqa: E402

PREAMBULE_EXTRA = es.STYLES
FIGURES = {}
POINTS = {}

CUBE = es.sommets_pave(1, 1, 1)


def noms_cube(f, pref=None):
    cx, cy = f.p((0.5, 0.5, 0.5))
    for k in "ABCDEFGH":
        x, y = f.p(CUBE[k])
        f.label(CUBE[k], f"${k}$", pref=(pref or {}).get(k, math.degrees(math.atan2(y - cy, x - cx))))


# --------------------------------------------------------------- b1 : (AB) et (CG) dans le cube
for nom, style in (("b1_enonce", "eDroiteO"), ("b1_corrige", "eDroiteV")):
    f = es.Fig(3.6)
    es.pave(f, CUBE, noms=False)
    f.ligne([CUBE["A"], CUBE["B"]], style, dessus=True)
    f.ligne([CUBE["C"], CUBE["G"]], style, dessus=True)
    noms_cube(f)
    FIGURES[nom] = f.tikz()

# --------------------------------------------------------------- c2 : projeté de O sur le plan 2x - y + 2z - 18 = 0 (schéma de principe)
f = es.Fig(1.0)
coins = [(0, 0, 0), (4.6, 0, 0), (4.6, 3.2, 0), (0, 3.2, 0)]
es.plan(f, coins, nom=r"$\mathcal{P}$", pos_nom=(3.9, 2.55, 0))
Hc, Oc = (2.1, 1.5, 0), (2.1, 1.5, 2.3)
f.ligne([Oc, Hc], "eRep", dessus=True)
f.angle_droit(Hc, Oc, (3.1, 1.5, 0), 0.22, "eAngleV")
f.point(Oc)
f.point(Hc, "ptV")
f.label(Oc, "$O$", pref=90)
f.label(Hc, "$H$", style="eLblV", pref=-60)
f.texte((2.35, 1.5, 1.15), r"$OH = 6$", style="eLblV", anchor="west", n=5)
FIGURES["c2_corrige"] = f.tikz()

# --------------------------------------------------------------- c4 : section du cube par le plan 2x + z - 2 = 0
I_, J_ = (0.5, 0, 1), (0.5, 1, 1)          # milieux de [EF] et de [HG]
POINTS["c4"] = {"I": I_, "J": J_, "B": CUBE["B"], "C": CUBE["C"]}
f = es.Fig(3.8)
f.fill([CUBE["B"], CUBE["C"], J_, I_], "eSection")
es.pave(f, CUBE, noms=False)
f.ligne([CUBE["B"], I_], "eRep", dessus=True)        # face avant ABFE (vue)
f.ligne([I_, J_], "eRep", dessus=True)                # face du dessus EFGH (vue)
f.ligne([J_, CUBE["C"]], "eRepC", dessus=True)        # face du fond DCGH (cachée) : pointillés
f.ligne([CUBE["C"], CUBE["B"]], "eRep", dessus=True)  # arête [BC] (vue)
f.point(I_, "ptV")
f.point(J_, "ptV")
noms_cube(f)
f.label(I_, "$I$", style="eLblV", pref=100)
f.label(J_, "$J$", style="eLblV", pref=80)
FIGURES["c4_corrige"] = f.tikz()

# --------------------------------------------------------------- épreuve : plan (ACF) et droite (HB) dans le cube
K = (2 / 3, 1 / 3, 1 / 3)
POINTS["ex"] = {"K": K}


def cube_acf(avec_k):
    f = es.Fig(3.8)
    f.fill([CUBE["A"], CUBE["C"], CUBE["F"]], "ePlanB")
    es.pave(f, CUBE, noms=False)
    f.ligne([CUBE["A"], CUBE["F"]], "eDroite", dessus=True)       # face avant ABFE (vue)
    f.ligne([CUBE["F"], CUBE["C"]], "eDroite", dessus=True)       # face de droite BCGF (vue)
    f.ligne([CUBE["A"], CUBE["C"]], "eDroiteC", dessus=True)      # face du dessous ABCD (cachée)
    f.ligne([CUBE["H"], CUBE["B"]], "eDroiteOC", dessus=True)     # diagonale intérieure (cachée)
    if avec_k:
        f.point(K, "ptV")
        f.label(K, "$K$", style="eLblV", pref=-30)
    noms_cube(f, pref={"D": 180})
    return f.tikz()


FIGURES["ex_contexte"] = cube_acf(False)
FIGURES["x4_corrige"] = cube_acf(True)
