# -*- coding: utf-8 -*-
"""Figures du quiz « Orthogonalité et distances dans l'espace » (Terminale, notion 92).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outil commun : ../../figures/espace.py (parties cachées CALCULÉES, étiquettes placées hors des traits).
Règles 3D (consigne du 30/11) : arêtes cachées et segments intérieurs en pointillés, mêmes données que l'énoncé,
proportions exactes (coordonnées réelles), étiquettes jamais sur un trait ; énoncé sans réponse, corrigé en vert.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
import espace as es  # noqa: E402

PREAMBULE_EXTRA = es.STYLES
FIGURES = {}
POINTS = {}

CUBE = es.sommets_pave(1, 1, 1)


def cube(s=3.6):
    f = es.Fig(s)
    es.pave(f, CUBE, noms=False)
    return f


def noms_cube(f, pref=None):
    centre = (0.5, 0.5, 0.5)
    import math
    cx, cy = f.p(centre)
    for k in "ABCDEFGH":
        x, y = f.p(CUBE[k])
        f.label(CUBE[k], f"${k}$", pref=(pref or {}).get(k, math.degrees(math.atan2(y - cy, x - cx))))


# --------------------------------------------------------------- a3 : (AE) et (BC) dans le cube
f = cube()
f.ligne([CUBE["A"], CUBE["E"]], "eDroiteO", dessus=True)
f.ligne([CUBE["B"], CUBE["C"]], "eDroiteO", dessus=True)
noms_cube(f)
FIGURES["a3_enonce"] = f.tikz()

f = cube()
f.ligne([CUBE["A"], CUBE["E"]], "eDroiteV", dessus=True)
f.ligne([CUBE["B"], CUBE["C"]], "eDroiteV", dessus=True)
f.ligne([CUBE["A"], CUBE["D"]], "eDroiteVC", dessus=True)          # (AD) // (BC), arête cachée
f.angle_droit(CUBE["A"], CUBE["E"], CUBE["D"], 0.16, "eAngleV")
noms_cube(f)
FIGURES["a3_corrige"] = f.tikz()

# --------------------------------------------------------------- a4 : (DF) orthogonale au plan (BEG), qu'elle coupe en K
K = (2 / 3, 1 / 3, 2 / 3)
POINTS["a4"] = {"K": K}
# énoncé : le plan (BEG) et la droite (DF), sans le point K ni le vert (pas de réponse)
f = es.Fig(3.8)
f.fill([CUBE["B"], CUBE["E"], CUBE["G"]], "ePlanB")
es.pave(f, CUBE, noms=False)
for a, b in (("B", "E"), ("E", "G"), ("G", "B")):
    f.ligne([CUBE[a], CUBE[b]], "eDroite", dessus=True)          # côtés sur des faces vues : traits pleins
f.ligne([CUBE["D"], CUBE["F"]], "eDroiteOC", dessus=True)            # diagonale intérieure : pointillés
noms_cube(f, pref={"D": 180})
FIGURES["a4_enonce"] = f.tikz()
f = es.Fig(3.8)
f.fill([CUBE["B"], CUBE["E"], CUBE["G"]], "ePlanV")
es.pave(f, CUBE, noms=False)
f.ligne([CUBE["B"], CUBE["E"]], "eRep", dessus=True)                 # face avant ABFE : vue
f.ligne([CUBE["E"], CUBE["G"]], "eRep", dessus=True)                 # face du dessus EFGH : vue
f.ligne([CUBE["G"], CUBE["B"]], "eRep", dessus=True)                 # face de droite BCGF : vue
f.ligne([CUBE["D"], CUBE["F"]], "eDroiteOC", dessus=True)            # diagonale intérieure : pointillés
f.point(K, "ptV")
noms_cube(f, pref={"D": 180})
f.label(K, "$K$", style="eLblV", pref=200)
FIGURES["a4_corrige"] = f.tikz()

# --------------------------------------------------------------- b4 : plan (ABC), A(1;0;0), B(0;2;0), C(0;0;3)
TA = {"O": (0, 0, 0), "A": (1, 0, 0), "B": (0, 2, 0), "C": (0, 0, 3)}


def tetra_repere(T, s, face_verte=None, extra=None, axes=(1.6, 2.7, 3.6)):
    """Tétraèdre OABC (A, B, C sur les axes), repère des manuels ; la face ABC est vue, O est derrière."""
    f = es.Fig(s, repere=True)
    f.opaque([T["A"], T["B"], T["C"]])
    for a, b in (("O", "A"), ("O", "B"), ("O", "C")):
        f.seg(T[a], T[b], "eArete", "eCachee")
    f.poly([T["A"], T["B"], T["C"]], "eArete")
    if face_verte:
        f.fill([T[k] for k in face_verte], "ePlanV")
    if extra:
        extra(f)
    for k in T:
        f.point(T[k])
        f.label(T[k], f"${k}$")
    return f


f = tetra_repere(TA, 1.25, face_verte="ABC")
FIGURES["b4_corrige"] = f.tikz()

# --------------------------------------------------------------- c2 : projeté de M sur un plan (schéma de principe)
f = es.Fig(1.0)
coins = [(0, 0, 0), (4.6, 0, 0), (4.6, 3.2, 0), (0, 3.2, 0)]
es.plan(f, coins, nom=r"$\mathcal{P}$", pos_nom=(4.3, 2.9, 0))
Hc, Mc = (2.1, 1.5, 0), (2.1, 1.5, 2.3)
f.ligne([Mc, Hc], "eRep", dessus=True)
f.angle_droit(Hc, Mc, (3.1, 1.5, 0), 0.22, "eAngleV")
f.point(Mc)
f.point(Hc, "ptV")
f.label(Mc, "$M$", pref=90)
f.label(Hc, "$H$", style="eLblV", pref=-60)
f.texte((2.35, 1.5, 1.15), r"$2\sqrt{3}$", style="eLblV", anchor="west", n=3)
FIGURES["c2_corrige"] = f.tikz()

# --------------------------------------------------------------- c4 : tétraèdre O(0;0;0), A(3;0;0), B(0;3;0), C(0;0;6)
TC = {"O": (0, 0, 0), "A": (3, 0, 0), "B": (0, 3, 0), "C": (0, 0, 6)}
f = tetra_repere(TC, 0.62, face_verte="OAB",
                 extra=lambda g: g.ligne([TC["O"], TC["C"]], "eRepC", dessus=True))   # hauteur [OC], arête cachée
FIGURES["c4_corrige"] = f.tikz()

# --------------------------------------------------------------- épreuve : A(3;0;0), B(0;6;0), C(0;0;3), plan 2x + y + 2z - 6 = 0
TE = {"O": (0, 0, 0), "A": (3, 0, 0), "B": (0, 6, 0), "C": (0, 0, 3)}
HE = (4 / 3, 2 / 3, 4 / 3)
POINTS["ex"] = {**TE, "H": HE}
# Perspective cavalière (x à droite, y en profondeur, z en haut) avec une fuite (0,6 ; 0,3) : dans le repère
# « des manuels », H se projetait juste au-dessus de O, sur l'arête [OC] (coïncidence de perspective).
# Ici [OH] fait un angle de 15° avec [OB] : aucun segment ne se confond avec un autre.
UY_E = (0.6, 0.3)
POINTS["ex_vue"] = UY_E


def tetra_cav(T, s, extra=None):
    """Tétraèdre OABC vu de face : faces OCA et ABC vues (opaques), arête [OB] cachée, calculée."""
    f = es.Fig(s, uy=UY_E)
    f.opaque([T["O"], T["C"], T["A"]])
    f.opaque([T["A"], T["B"], T["C"]])
    for a, b in (("O", "A"), ("O", "C"), ("A", "C"), ("A", "B"), ("B", "C"), ("O", "B")):
        f.seg(T[a], T[b], "eArete", "eCachee")
    if extra:
        extra(f)
    for k in T:
        f.point(T[k])
        f.label(T[k], f"${k}$")
    return f


FIGURES["ex_contexte"] = tetra_cav(TE, 0.95).tikz()


def avec_h(f):
    f.ligne([TE["O"], HE], "eRepC", dessus=True)                 # [OH] à l'intérieur du tétraèdre : pointillés
    f.point(HE, "ptV")
    f.label(HE, "$H$", style="eLblV")


FIGURES["x4_corrige"] = tetra_cav(TE, 0.95, extra=avec_h).tikz()
