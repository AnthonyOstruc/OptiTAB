# -*- coding: utf-8 -*-
r"""Figures du quiz « Translations, agrandissements et réductions » (4e, notion 288).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : quadrillage pâle, figure de départ et
données en bleu marine, image et traits de construction en vert (corrigés seulement), pièce repère ou piège en
orange. Les longueurs sont dessinées à l'échelle ; DONNEES garde les coordonnées et les nombres, relus par
verif_quiz.py. Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig288_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, P, tr, homo, Fig = _c.f, _c.P, _c.tr, _c.homo, _c.Fig
angle_droit, codage, etiq_cote, arc_autour = _c.angle_droit, _c.codage, _c.etiq_cote, _c.arc_autour
V, N, O_ = _c.V, _c.N, _c.O_

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  boite/.style={otNavy,line width=.8pt,rounded corners=3pt,fill=otSky},
  boiteV/.style={otGreenDark,line width=.9pt,rounded corners=3pt,fill=otGreen!14},
}
"""

FIGURES = {}
TOLERE = {}
DONNEES = {}   # coordonnées et nombres réels, relus par verif_quiz.py


def note(F, p, txt, st="noteV"):
    F.brut(r"\node[%s] at %s {%s};" % (st, P(p), txt), haut=True)


def legende(F, p, txt, coul=N, anchor="north"):
    F.brut(r"\node[txt,text=%s,anchor=%s,align=center] at %s {%s};" % (coul, anchor, P(p), txt), haut=True)


def arcs(F, S, p, q, r, n, coul):
    """n arcs concentriques marquant l'angle de sommet S entre S→p et S→q."""
    a1 = math.degrees(math.atan2(p[1] - S[1], p[0] - S[0]))
    a2 = math.degrees(math.atan2(q[1] - S[1], q[0] - S[0]))
    d = (a2 - a1) % 360
    if d > 180:
        a1, d = a2, 360 - d
    for k in range(n):
        rr = r + .14 * k
        F.brut(r"\draw[%s,line width=.7pt] %s ++(%s:%s) arc (%s:%s:%s);" % (coul, P(S), f(a1), f(rr), f(a1), f(a1 + d), f(rr)))


# ================================================================== épreuve : la frise de la cantine
MAISON = [(0, 0), (2, 0), (2, 2), (1, 4), (0, 2)]        # P, Q, S, T, U
NOMS = ["P", "Q", "S", "T", "U"]
ANGS = [225, 315, 45, 135, 135]    # étiquettes dans les carreaux, hors des lignes du quadrillage
PAS = (5, 0)
M2 = tr(MAISON, PAS)
DONNEES["maison"] = {"pts": MAISON, "pas": PAS, "nb": 8}


def deux_maisons(F, style2="depart", c2=N, noms=True):
    F.poly(MAISON, "depart")
    F.poly(M2, style2)
    if noms:
        for p, n, a in zip(MAISON, NOMS, ANGS):
            F.point(p, n, ang=a)
        for p, n, a in zip(M2, NOMS, ANGS):
            F.point(p, n + "'", c2, ang=a)
    F.texte((1, 1), "1", "center", N, "num")
    F.texte((6, 1), "2", "center", c2, "num")


F = Fig(.55)
F.grille(-1, -1, 8, 5)
deux_maisons(F)
FIGURES["x_contexte"] = F.code()

F = Fig(.55)
F.grille(-1, -1, 8, 5)
deux_maisons(F)
F.seg((0, 0), (0, -1.7), "constr")
F.seg((5, 0), (5, -1.7), "constr")
F.fleche((0, -1.5), (5, -1.5), "vectv")
legende(F, (2.5, -1.62), r"$5$ carreaux", V)
FIGURES["x1_corrige"] = F.code()

F = Fig(.55)
F.grille(-1, -1, 8, 5)
deux_maisons(F)
PAR = [MAISON[0], M2[0], M2[3], MAISON[3]]               # P, P', T', T
F.brut(r"\fill[otGreen,fill opacity=.2] %s -- cycle;" % " -- ".join(P(p) for p in PAR))
F.fleche(MAISON[0], M2[0], "vectv")
F.fleche(MAISON[3], M2[3], "vectv")
F.seg(MAISON[0], MAISON[3], "constr")
F.seg(M2[0], M2[3], "constr")
FIGURES["x2_corrige"] = F.code()

F = Fig(.55)
F.grille(-1, -1, 8, 5)
deux_maisons(F, "image", V)
F.seg((0, 2), (2, 2), "constr", memo=False)
for a, b in ((MAISON[2], MAISON[3]), (M2[2], M2[3])):
    F.brut(r"\draw[otGreenDark,line width=1.9pt] %s -- %s;" % (P(a), P(b)))
codage(F, MAISON[0], MAISON[1], 2, N, .22)
codage(F, M2[0], M2[1], 2, V, .22)
F.texte((1, 2.65), "2", "center", N, "num")
legende(F, (3.5, -1.12), r"aire : $4 + 2 = 6$ cm² pour les deux", V)
FIGURES["x3_corrige"] = F.code()

# x4 : les 8 maisons
F = Fig(.16)
F.brut(r"\draw[otMuted,line width=.8pt] (-1,0) -- (38,0);")
for i in range(8):
    F.poly(tr(MAISON, (5 * i, 0)), "depart")
    F.texte((5 * i + 1, 4.3), str(i + 1), "south", N, "num")
F.seg((0, 0), (0, -4.6), "constr", memo=False)
F.seg((35, 0), (35, -4.6), "constr", memo=False)
F.fleche((0, -3.6), (35, -3.6), "vectv")
for i in range(7):
    F.brut(r"\draw[otGreenDark,line width=.7pt,-{Stealth[length=1.6mm]}] (%s,7.6) -- (%s,7.6);" % (f(5 * i + 1.6), f(5 * i + 5.4)))
legende(F, (17.5, -4.6), r"$7$ décalages de $5$ carreaux : $7 \times 5 = 35$ carreaux", V)
FIGURES["x4_corrige"] = F.code()
DONNEES["x4"] = {"decalages": 7, "carreaux": 35, "longueur_frise": 7 * 5 + 2}

# x5 : l'affiche (k = 7,6 / 2 = 3,8)
K5 = 7.6 / 2
G5 = homo(MAISON, K5, dest=(4, 0))
DONNEES["x5"] = {"k": K5, "grande": G5}
F = Fig(.25)
F.poly(MAISON, "depart")
F.poly(G5, "image")
legende(F, (1, -.5), r"$2$ cm")
F.texte((-.5, 2), r"$4$ cm", "east", N, "txt")
legende(F, (4 + 3.8, -.5), r"$7{,}6$ cm")
F.texte((4 + 7.6 + .5, 7.6), r"$15{,}2$ cm", "west", V, "txt")
note(F, (-3.5, -3.2), r"$k = \dfrac{7{,}6}{2} = 3{,}8$")
FIGURES["x5_corrige"] = F.code()

# x6 : l'échelle (barres à l'échelle 1/20 l'une de l'autre)
F = Fig(1)
L_MUR = 6.0
F.brut(r"\draw[otNavy,line width=2.4pt] (0,1.5) -- (%s,1.5);" % f(L_MUR / 20))
F.brut(r"\draw[otNavy,line width=2.4pt] (0,0) -- (%s,0);" % f(L_MUR))
F.texte((L_MUR / 20 + .25, 1.5), r"dessin : $37$ cm", "west", N, "txt")
F.texte((L_MUR / 2, .25), r"mur : $7{,}4$ m $= 740$ cm", "south", N, "txt")
note(F, (0, -.35), r"$\dfrac{37}{740} = \dfrac{1}{20}$ : $1$ cm représente $20$ cm")
FIGURES["x6_corrige"] = F.code()
DONNEES["x6"] = {"barres": (L_MUR / 20, L_MUR)}

# x7 : les quatre étapes
F = Fig(1)
ETAPES7 = [r"$7{,}4$ m $= 740$ cm", r"échelle : $\dfrac{37}{740} = \dfrac{1}{20}$", r"$1$ cm $\to$ $20$ cm",
           r"$4 \times 20 = 80$ cm"]
for k, t in enumerate(ETAPES7):
    y = -1.25 * k
    st = "boiteV" if k == 3 else "boite"
    F.brut(r"\draw[%s] (0,%s) rectangle (4.6,%s);" % (st, f(y - .45), f(y + .45)))
    F.brut(r"\node[lab,text=%s] at (2.3,%s) {%s};" % ("otGreenDark" if k == 3 else "otInk", f(y), t), haut=True)
    F.brut(r"\node[num,text=otNavy,anchor=east] at (-.2,%s) {%d};" % (f(y), k + 1), haut=True)
    if k < 3:
        F.brut(r"\draw[vect] (2.3,%s) -- (2.3,%s);" % (f(y - .48), f(y - .77)))
FIGURES["x7_corrige"] = F.code()

# x8 : un carreau de 1 cm² devient un carré de 20 cm sur 20 cm
F = Fig(1)
F.brut(r"\draw[depart] (0,1.2) rectangle (.6,1.8);")
legende(F, (.3, 1.05), r"$1$ cm²")
F.brut(r"\draw[vectv] (.9,1.5) -- (2.3,1.5);")
F.texte((1.6, 1.68), r"$\times 20$", "south", V, "txt")
F.brut(r"\draw[otGreen!45,line width=.2pt,step=.15] (2.6,0) grid (5.6,3);")
F.brut(r"\draw[image,fill=none] (2.6,0) rectangle (5.6,3);")
legende(F, (4.1, -.12), r"$20$ cm", V)
F.texte((5.75, 1.5), r"$20$ cm", "west", V, "txt")
note(F, (0, -.7), r"$20 \times 20 = 400$ carrés de $1$ cm²")
note(F, (0, -1.25), r"$6 \times 400 = 2\,400$ cm²")
FIGURES["x8_corrige"] = F.code()

# ================================================================== quiz 1 : translation, parallélogramme
A1 = {"N": (0, 0), "N'": (5, 1), "W": (3, 2), "X": (8, 3), "Y": (8, 1), "Z": (8, 2), "U": (-2, 1)}
DONNEES["a1"] = A1


def a1(corrige):
    F = Fig(.5)
    F.grille(-3, -1, 8, 5)
    F.fleche(A1["N"], A1["N'"], "vect")
    if corrige:
        F.seg(A1["W"], A1["Z"], "constr")
        F.seg(A1["Z"], A1["X"], "constr")
        F.fleche(A1["W"], A1["X"], "vectv")
        F.texte((5.5, 1.88), r"$5$", "north", V, "txt")
    for n, a in (("N", 225), ("N'", 315), ("W", 135)):
        F.point(A1[n], n, ang=a)
    for n in ("X", "Y", "Z"):
        F.point(A1[n], n, V if (corrige and n == "X") else N, ang=0)
    F.point(A1["U"], "U", ang=135)
    return F.code()


FIGURES["a1"] = a1(False)
FIGURES["a1_corrige"] = a1(True)

# a2 : VV'T'T parallélogramme, VV'TT' croisé
Q2 = {"V": (0, 0), "V'": (4, 1), "T'": (5, 3.5), "T": (1, 2.5)}
F = Fig(.5)
pts = [Q2[k] for k in ("V", "V'", "T'", "T")]
F.brut(r"\fill[otGreen!16] %s -- cycle;" % " -- ".join(P(p) for p in pts))
F.poly(pts, "image")
F.brut(r"\draw[otGreenDark,fill=none,line width=1pt] %s -- cycle;" % " -- ".join(P(p) for p in pts))
for k in ("V", "V'", "T'", "T"):
    F.point(Q2[k], k, V)
legende(F, (2.5, -.7), r"$VV'T'T$ :\\parallélogramme", V)
D = 7
cr = [tr([Q2[k]], (D, 0))[0] for k in ("V", "V'", "T", "T'")]
F.brut(r"\draw[%s,line width=1pt,line join=round] %s -- cycle;" % (O_, " -- ".join(P(p) for p in cr)))
F.segs += [(cr[i], cr[(i + 1) % 4]) for i in range(4)]
for p, k in zip(cr, ("V", "V'", "T", "T'")):
    F.point(p, k, O_)
legende(F, (D + 2.5, -.7), r"$VV'TT'$ :\\croisé", O_)
FIGURES["a2_corrige"] = F.code()

# a3 : translation (+4 ; −2) dans un repère
T3 = (4, -2)
A3 = {"S": (-1, 2), "N": (2, 5), "U": (0, -1), "W": (-3, 1), "Z": (5, 2)}
DONNEES["a3"] = {"t": T3, **A3}
F = Fig(.4)
F.grille(-5, -4, 10, 6)
F.seg((-5, 0), (10.3, 0), "otMuted,line width=.7pt,-{Stealth[length=2mm]}")
F.seg((0, -4), (0, 6.3), "otMuted,line width=.7pt,-{Stealth[length=2mm]}")
F.fleche(A3["S"], tr([A3["S"]], T3)[0], "vect")
F.point(A3["S"], "S")
F.point(tr([A3["S"]], T3)[0], "S'")
for k in ("N", "U", "W", "Z"):
    im = tr([A3[k]], T3)[0]
    F.fleche(A3[k], im, "fl")
    F.point(A3[k], k)
    F.point(im, k + "'", V, ang=0 if k == "W" else None)
FIGURES["a3_corrige"] = F.code()

# a4 : parallélogramme NN'W'W, NN' = 6,5 cm, NW = 4,2 cm (à l'échelle)
a_t, a_w = math.radians(8), math.radians(68)
N4 = (0, 0)
N4b = (6.5 * math.cos(a_t), 6.5 * math.sin(a_t))
W4 = (4.2 * math.cos(a_w), 4.2 * math.sin(a_w))
W4b = (W4[0] + N4b[0], W4[1] + N4b[1])
DONNEES["a4"] = {"N": N4, "N'": N4b, "W": W4, "W'": W4b}
F = Fig(.55)
F.brut(r"\fill[otGreen!14] %s -- %s -- %s -- %s -- cycle;" % (P(N4), P(N4b), P(W4b), P(W4)))
F.fleche(N4, N4b, "vect")
F.fleche(W4, W4b, "vectv")
F.seg(N4, W4, "otNavy,line width=1pt")
F.seg(N4b, W4b, "otGreenDark,line width=1.3pt")
etiq_cote(F, N4, N4b, r"$6{,}5$ cm", .45, "otInk", False)
etiq_cote(F, W4, W4b, r"$6{,}5$ cm", .45, V, True)
etiq_cote(F, N4, W4, r"$4{,}2$ cm", .45, "otInk", True)
etiq_cote(F, N4b, W4b, r"$4{,}2$ cm", .45, V, False)
for p, n, c in ((N4, "N", N), (N4b, "N'", N), (W4, "W", N), (W4b, "W'", V)):
    F.point(p, n, c)
FIGURES["a4_corrige"] = F.code()

# a5 : VV'X'X, diagonales de même milieu, arc de rayon VV'
Q5 = {"V": (0, 0), "V'": (4, 1), "X": (1, 2.6), "X'": (5, 3.6)}
DONNEES["a5"] = Q5
F = Fig(.75)
pts = [Q5[k] for k in ("V", "V'", "X'", "X")]
F.brut(r"\fill[otGreen!14] %s -- cycle;" % " -- ".join(P(p) for p in pts))
F.fleche(Q5["V"], Q5["V'"], "vect")
F.fleche(Q5["X"], Q5["X'"], "vectv")
F.seg(Q5["V"], Q5["X"], "otNavy,line width=1pt")
F.seg(Q5["V'"], Q5["X'"], "otGreenDark,line width=1pt")
F.seg(Q5["V"], Q5["X'"], "constr")
F.seg(Q5["V'"], Q5["X"], "constr")
Mi = (2.5, 1.8)
F.point(Mi, None, V)
codage(F, Q5["V"], Mi, 1, V, .14)
codage(F, Mi, Q5["X'"], 1, V, .14)
codage(F, Q5["V'"], Mi, 2, V, .14)
codage(F, Mi, Q5["X"], 2, V, .14)
arc_autour(F, Q5["X"], math.hypot(4, 1), math.degrees(math.atan2(1, 4)), 7)
for k in ("V", "V'", "X"):
    F.point(Q5[k], k)
F.point(Q5["X'"], "X'", V)
etiq_cote(F, Q5["X"], Q5["X'"], r"rayon $VV'$", .3, V, True, .45)
FIGURES["a5_corrige"] = F.code()

# ================================================================== quiz 2 : symétries, frises, pavages
FAN = [(1, 1), (2, 1), (2, 3), (4, 3), (2, 5), (1, 5)]   # mât et fanion, aire 6 carreaux
TR5 = (4, 1)
DONNEES["fanion"] = {"pts": FAN, "axiale": [(9 - x, y) for x, y in FAN], "centrale": [(9 - x, 6 - y) for x, y in FAN],
                     "translation": tr(FAN, TR5)}


def panneau(s, ox, U, img, extra, titre, coul=V):
    s.append(r"\begin{scope}[shift={(%s,0)}]" % f(ox))
    s.append(r"\draw[grille] (0,0) grid (9,6);")
    s.append(r"\draw[depart] %s -- cycle;" % " -- ".join(P(p) for p in FAN))
    s.append(r"\draw[image] %s -- cycle;" % " -- ".join(P(p) for p in img))
    s.extend(extra)
    s.append(r"\node[txt,text=%s,anchor=north,align=center] at (4.5,-.5) {%s};" % (coul, titre))
    s.append(r"\end{scope}")


def planche(U, panneaux, fin=None):
    s = [r"\begin{tikzpicture}[x=%scm,y=%scm,line cap=round,line join=round]" % (f(U), f(U))]
    for ox, img, extra, titre in panneaux:
        panneau(s, ox, U, img, extra, titre)
    if fin:
        s.append(fin)
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


AXE = [r"\draw[axe] (4.5,-.2) -- (4.5,6.2);", r"\draw[constr] (4,3) -- (5,3);", r"\draw[constr] (2,5) -- (7,5);"]
CENTRE = [r"\draw[constr] (4,3) -- (5,3);", r"\draw[constr] (1,5) -- (8,1);", r"\fill[otNavy] (4.5,3) circle (2.6pt);"]
GLISSE = [r"\draw[vectv] (1,.5) -- (5,1.5);"]
FIGURES["b1_corrige"] = planche(.42, [(0, DONNEES["fanion"]["axiale"], AXE, r"symétrie axiale :\\la figure est retournée")])
FIGURES["b2_corrige"] = planche(.32, [(0, DONNEES["fanion"]["translation"], GLISSE, r"translation :\\même orientation"),
                                      (11, DONNEES["fanion"]["centrale"], CENTRE, r"symétrie centrale :\\demi-tour")])
FIGURES["b5_corrige"] = planche(.24, [(0, DONNEES["fanion"]["axiale"], AXE, "retournée"),
                                      (10.5, DONNEES["fanion"]["centrale"], CENTRE, "demi-tour"),
                                      (21, DONNEES["fanion"]["translation"], GLISSE, "glissée")],
                                fin=r"\node[txt,text=otGreenDark,anchor=north,align=center] at (15,-2.6) {mêmes longueurs, mêmes angles,\\même aire : $6$ carreaux};")

# b3 : frise de 9 motifs, pas de 2,8 cm (à l'échelle)
F = Fig(.25)
FL = [(0, 0), (1.8, .9), (0, 1.8)]
for i in range(9):
    F.poly(tr(FL, (2.8 * i, 0)), "repere" if i == 0 else "depart")
F.texte((.6, -.5), "1", "north", O_, "num")
F.texte((22.4 + .6, -.5), "9", "north", N, "num")
F.seg((0, 1.8), (0, 3.4), "constr", memo=False)
F.seg((22.4, 1.8), (22.4, 3.4), "constr", memo=False)
F.fleche((0, 3), (22.4, 3), "vectv")
legende(F, (11.2, 3.5), r"$8$ décalages : $8 \times 2{,}8 = 22{,}4$ cm", V, "south")
FIGURES["b3_corrige"] = F.code()
DONNEES["b3"] = {"pas": 2.8, "motifs": 9}

# b4 : pavage de parallélogrammes ; translations (4 ; 0) et (2 ; 3) ; pièce 2 = pièce 1 + (6 ; 3)
TUILE = [(0, 0), (4, 0), (6, 3), (2, 3)]
DONNEES["b4"] = {"t1": (4, 0), "t2": (2, 3), "piece2": (1, 1)}


def b4(corrige):
    F = Fig(.36)
    F.grille(0, 0, 16, 6)
    for j in range(2):
        for i in range(3):
            o = (4 * i + 2 * j, 3 * j)
            st = "repere" if (i, j) == (0, 0) else ("image" if (corrige and (i, j) == (1, 1)) else "depart")
            F.poly(tr(TUILE, o), st)
    F.texte((2.6, 2.3), "1", "center", O_, "num")
    F.texte((8.6, 5.3), "2", "center", V if corrige else N, "num")
    if corrige:
        F.fleche((0, 0), (4, 0), "vectv")
        F.fleche((4, 0), (6, 3), "vectv")
        F.brut(r"\draw[otGreenDark,line width=1.6pt,-{Stealth[length=2.8mm]}] (0,0) -- (6,3);")
        legende(F, (8, -.5), r"$4 + 2 = 6$ carreaux vers la droite\\$0 + 3 = 3$ carreaux vers le haut", V)
    return F.code()


FIGURES["b4"] = b4(False)
FIGURES["b4_corrige"] = b4(True)

# ================================================================== quiz 3 : agrandissement, échelle, aires
T1 = [(0, 0), (4, 0), (1, 2.5)]
T1b = homo(T1, 1.4, dest=(5, 0))
DONNEES["c1"] = {"depart": T1, "agrandi": T1b}
F = Fig(.5)
F.poly(T1, "depart")
F.poly(T1b, "image")
for t, c in ((T1, N), (T1b, V)):
    arcs(F, t[0], t[1], t[2], .55, 1, c)
    arcs(F, t[1], t[2], t[0], .5, 2, c)
    arcs(F, t[2], t[0], t[1], .45, 3, c)
legende(F, (2, -.4), "départ")
legende(F, (5 + 2.8, -.4), r"$\times 1{,}4$ : mêmes angles", V)
FIGURES["c1_corrige"] = F.code()


def pentagone(c, s):
    R = s / (2 * math.sin(math.radians(36)))
    return [(c[0] + R * math.cos(math.radians(270 - 36 + 72 * k)), c[1] + R * math.sin(math.radians(270 - 36 + 72 * k))) for k in range(5)]


PG = pentagone((0, 0), 3.4)
PGb = pentagone((5.6, -1.15), 3.4 * .6)
DONNEES["c2"] = {"grand": PG, "petit": PGb}
F = Fig(.4)
F.poly(PG, "depart")
F.poly(PGb, "image")
etiq_cote(F, PG[0], PG[1], r"$3{,}4$ cm", .45, "otInk", False)
etiq_cote(F, PGb[0], PGb[1], r"$2{,}04$ cm", .45, V, False)
legende(F, (0, PG[0][1] - 1.5), r"périmètre :\\$5 \times 3{,}4 = 17$ cm")
legende(F, (6.3, PGb[0][1] - 1.5), r"$\times 0{,}6$ :\\$10{,}2$ cm", V)
FIGURES["c2_corrige"] = F.code()

# c3 : la carte au 1/25 000 (7 cm sur la carte)
F = Fig(.75)
F.brut(r"\draw[otMuted,line width=.8pt] (0,0) -- (7,0);")
for k in range(8):
    F.brut(r"\draw[otMuted,line width=.8pt] (%d,-.12) -- (%d,.12);" % (k, k))
F.brut(r"\draw[otGreenDark,line width=2.2pt] (0,0) -- (1,0);")
F.texte((.5, -.3), r"$1$ cm", "north", V, "txt")
F.texte((.5, -.85), r"$250$ m", "north", V, "txt")
F.brut(r"\draw[constr,otNavy] (0,1.2) -- (7,1.2);")
for x in (0, 7):
    F.brut(r"\fill[otNavy] (%d,1.2) circle (2.6pt);" % x)
F.texte((3.5, 1.42), r"$7$ cm sur la carte", "south", N, "txt")
note(F, (1.6, -.35), r"$7 \times 25\,000 = 175\,000$ cm")
note(F, (1.6, -.95), r"soit $1{,}75$ km")
FIGURES["c3_corrige"] = F.code()

# c4 : triangle agrandi 4 fois, découpé en 16 triangles de départ
T4 = [(0, 0), (1.3, 0), (.5, 1)]
G4 = homo(T4, 4, dest=(2.3, 0))
DONNEES["c4"] = {"depart": T4, "agrandi": G4}
F = Fig(.75)
F.poly(T4, "depart")
F.poly(G4, "image")
A_, B_, C_ = G4
for t in (.25, .5, .75):
    for p, q, r in ((A_, B_, C_), (B_, C_, A_), (C_, A_, B_)):
        u = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        v = (p[0] + t * (r[0] - p[0]), p[1] + t * (r[1] - p[1]))
        F.brut(r"\draw[otGreenDark,line width=.5pt] %s -- %s;" % (P(u), P(v)))
legende(F, (.65, -.25), r"$3{,}25$ cm²")
legende(F, (2.3 + 2.6, -.25), r"$4 \times 4 = 16$ triangles\\$3{,}25 \times 16 = 52$ cm²", V)
FIGURES["c4_corrige"] = F.code()

# c5 : la maquette au 1/87
F = Fig(.85)
F.brut(r"\draw[boite] (0,.45) rectangle (5,1.35);")
F.brut(r"\draw[boite] (3.6,1.35) rectangle (5,2.15);")
F.brut(r"\draw[boite] (.7,1.35) rectangle (1.15,1.85);")
for x in (.7, 1.7, 2.7, 4.3):
    F.brut(r"\draw[otNavy,line width=.8pt,fill=white] (%s,.45) circle (.32);" % f(x))
F.brut(r"\draw[cote] (0,-.25) -- (5,-.25);")
F.texte((2.5, -.42), r"maquette : $2\,000 \div 87 \approx 23$ cm", "north", V, "txt")
note(F, (-.3, -1.05), r"porte : $2{,}1 \times 87 = 182{,}7$ cm, soit $1{,}8$ m")
note(F, (-.3, -1.65), r"aires : divisées par $87 \times 87 = 7\,569$", "noteO")
FIGURES["c5_corrige"] = F.code()
