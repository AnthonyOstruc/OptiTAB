# -*- coding: utf-8 -*-
"""Figures « album » de la notion 396 « Alignements, milieux et cercles » (CE1), refonte du 23/11.
Points bleu nuit, règle posée (orange pâle), compas (pointe grise, mine orange), milieu M en violet,
mêmes longueurs = mêmes petits traits bleus, résultat en vert, erreur en rouge. Longueurs écrites = longueurs réelles
(sauf mention « dessin réduit »)."""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403
from album_ce1 import _f  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
V = "otGreenDark"
R_ = "red!70!black"


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def cercle(O, r, col="otNavy", ep=1.6, fond=None):
    if fond:
        return f"\\filldraw[fill={fond},draw={col},line width={ep}pt] {_f(O)} circle ({r:.3f});\n"
    return f"\\draw[{col},line width={ep}pt] {_f(O)} circle ({r:.3f});\n"


def cote(a, b, txt, col="colD", d=0.32, st="a"):
    """Texte de longueur au milieu de [ab], décalé perpendiculairement (au-dessus si le segment est horizontal)."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    u = vec(a, b)
    w = (-u[1], u[0])
    if w[1] < 0:
        w = (-w[0], -w[1])
    return t(m[0] + d * w[0], m[1] + d * w[1], txt, f"{st},text={col}", "south")


def bande(x0, x1, y=0.0, h=1.1):
    return f"\\filldraw[fill=otOrange!6,draw=otMuted,line width=0.8pt] ({x0:.3f},{y - h / 2:.3f}) rectangle ({x1:.3f},{y + h / 2:.3f});\n"


def segment_M(A, B, noms=("A", "B"), M=None, col="otNavy"):
    o = seg(A, B, col, 1.8) + point(A, noms[0], 90, 0.36) + point(B, noms[1], 90, 0.36)
    if M:
        o += point(M, "M", 40, 0.5, col="colG")
    return o


# ====================================================================== cours (exemples : AB = 4 cm, cercles sans mesure)
P1, P2, P3 = (0, 0), (2.2, 0.9), (4.4, 1.8)
FIGURES["c_aligne"] = T(regle_bord(P1, P3, 0.8, 0.6) + point(P1, "A", 120, 0.36) + point(P2, "B", 120, 0.36) + point(P3, "C", 120, 0.36),
                        ["A, B et C sont alignés"], -0.9, x=2.2)
FIGURES["c_pas_aligne"] = T(regle_bord(P1, P3, 0.8, 0.6) + point(P1, "A", 120, 0.36) + point((2.2, 1.6), "B", 90, 0.36, col=R_)
                            + point(P3, "C", 120, 0.36) + seg((2.2, 0.9), (2.2, 1.5), R_, 1.0, True),
                            ["B n’est pas sur le bord :", "pas alignés"], -0.9, R_, 2.2)
A_, B_, M_ = (0, 0), (4.0, 0), (2.0, 0)
FIGURES["c_milieu"] = T(segment_M(A_, B_, M=M_) + tiret(A_, M_, 1) + tiret(M_, B_, 1), ["M est le milieu :", "AM = MB"], -0.45, x=2.0)
FIGURES["c_pliage"] = T(bande(-0.5, 4.5) + segment_M(A_, B_) + seg((2.0, -0.75), (2.0, 0.75), "colG", 1.4, True)
                        + f"\\draw[fl,draw=colC] (0.2,0.35) .. controls (1.2,1.2) and (2.8,1.2) .. (3.8,0.35);\n",
                        ["je plie : A sur B,", "le pli donne le milieu"], -0.85, "otNavy", 2.0)
O_ = (0, 0)
FIGURES["c_compas"] = T(cercle(O_, 1.6, "otNavy!35", 1.2) + compas(O_, (1.6, 0), 1.9) + point(O_, "O", 225, 0.36),
                        ["pointe sur le centre O,", "la mine trace le cercle"], -1.95, "otNavy", 0.0)
pts_c = [pol(O_, a, 1.6) for a in (20, 140, 250)]
FIGURES["c_cercle"] = T(cercle(O_, 1.6) + "".join(seg(O_, q, "colD", 1.2) + tiret(O_, q, 1) for q in pts_c) + point(O_, "O", 300, 0.36),
                        ["tous les points du cercle :", "même distance de O"], -1.95, x=0.0)
FIGURES["c_rayon"] = T(cercle(O_, 2.0) + seg(O_, (2.0, 0), "colG", 1.8) + point(O_, "O", 180, 0.36) + point((2.0, 0), "A", 0, 0.36)
                       + t(0.85, -0.15, "ouverture", "petit,text=colG", "north"), ["l’ouverture du compas = OA"], -2.35, "otNavy", 0.0)
FIGURES["c_disque"] = tikz(cercle((0, 0), 1.3) + t(0, -1.55, "cercle :", "a,text=otNavy", "north") + t(0, -2.1, "le contour", "a,text=otNavy", "north")
                           + cercle((3.6, 0), 1.3, "colG", 1.6, "colG!25") + t(3.6, -1.55, "disque :", "a,text=colG", "north")
                           + t(3.6, -2.1, "contour et intérieur", "a,text=colG", "north"))
spi = " -- ".join(_f(pol((0.25 * math.cos(math.radians(a)) * (a / 360), 0), a, 1.2 + 0.25 * a / 360)) for a in range(0, 361, 15))
FIGURES["c_glisse"] = tikz(f"\\draw[{R_},line width=1.6pt] {spi};\n" + croix(0, 0, 1.0) + t(0, -1.75, "pointe qui glisse", "a,text=red!70!black", "north")
                           + cercle((3.8, 0), 1.3, V, 1.8) + point((3.8, 0), "O", 225, 0.36) + t(3.8, -1.75, "pointe fixe", "a,text=otGreenDark", "north"))
A2, B2, M2 = (0, 0), (4.0, 0), (2.0, 0)
FIGURES["c_mesure"] = T(
    segment_M(A2, B2) + point(M2, "M", 90, 0.42, col="colG") + regle_bord((0, -0.05), (4.0, -0.05), 0.3, 0.6) + cote(A2, M2, "2 cm") + cote(M2, B2, "2 cm"),
    ["AB = 4 cm : M à 2 cm de A"], -0.95, x=2.0)

# ====================================================================== 5191 : trois points alignés
Q1, Q2, Q3 = (0, 0), (2.4, 1.0), (4.8, 2.0)
NOMS1 = point(Q1, "A", 120, 0.36) + point(Q2, "B", 120, 0.36) + point(Q3, "C", 120, 0.36)


def regle_seule():
    return regle_bord((0, 0), (4.6, 0), 0.0, 0.7) + t(2.3, -1.0, "la règle", "moy,text=otGreenDark", "north")


FIGURES["en1"] = tikz(NOMS1)
FIGURES["ex1_q1"] = tikz(regle_seule())
FIGURES["ex1_q2"] = T(regle_bord(Q1, Q3, 0.7, 0.6) + NOMS1, ["la règle contre A et C"], -0.95, "otNavy", 2.4)
FIGURES["ex1_q3"] = T(regle_bord(Q1, Q3, 0.7, 0.6) + point(Q1, "A", 120, 0.36) + point(Q2, "B", 120, 0.36, col=V) + point(Q3, "C", 120, 0.36),
                      ["B touche le même bord"], -0.95, x=2.4)
FIGURES["ex1_q4"] = T(seg((-0.5, -0.21), (5.3, 2.21), V, 1.2, True) + NOMS1, ["A, B et C sont alignés"], -0.75, x=2.4)
FIGURES["ex1_q5"] = T(seg((-0.5, -0.21), (5.3, 2.21), "otNavy!50", 1.2, True) + NOMS1 + point((3.4, 0.2), "D", -60, 0.38, col=R_),
                      ["D est hors du trait :", "pas alignés"], -0.75, R_, 2.4)

# ====================================================================== 5192 : le milieu par pliage (AB = 6 cm)
A3, B3, M3 = (0, 0), (6.0, 0), (3.0, 0)
FIGURES["en2"] = T(bande(-0.5, 6.5) + segment_M(A3, B3) + cote(A3, B3, "6 cm", d=0.12), [], 0)
FIGURES["ex2_q1"] = T(bande(-0.5, 6.5) + segment_M(A3, B3) + f"\\draw[fl,draw=colC] (0.35,0.45) .. controls (1.8,1.7) and (4.2,1.7) .. (5.55,0.5);\n",
                      ["je plie : A sur B"], -0.8, "otNavy", 3.0)
FIGURES["ex2_q2"] = T(bande(-0.5, 6.5) + segment_M(A3, B3, M=M3) + seg((3.0, -0.75), (3.0, 0.75), "colG", 1.4, True), ["le pli coupe en M :", "le milieu"],
                      -0.8, "colG", 3.0)
FIGURES["ex2_q3"] = T(segment_M(A3, B3, M=M3) + seg(A3, M3, V, 3.0) + cote(A3, M3, "3 cm", V, 0.5), ["AM = 3 cm"], -0.45, x=3.0)
FIGURES["ex2_q4"] = T(segment_M(A3, B3, M=M3) + seg(M3, B3, V, 3.0) + cote(M3, B3, "3 cm", V, 0.5), ["MB = 3 cm"], -0.45, x=3.0)
FIGURES["ex2_q5"] = T(segment_M(A3, B3, M=M3) + tiret(A3, M3, 1) + tiret(M3, B3, 1) + cote(A3, M3, "3 cm", d=0.5) + cote(M3, B3, "3 cm", d=0.5),
                      ["3 + 3 = 6 cm"], -0.45, x=3.0)

# ====================================================================== 5193 : cercle de centre O passant par A (OA = 3 cm)
O3, A3c = (0, 0), (3.0, 0)
FIGURES["en3"] = T(point(O3, "O", 180, 0.36) + point(A3c, "A", 0, 0.36) + seg(O3, A3c, "otMuted", 1.0, True) + cote(O3, A3c, "3 cm", d=0.15),
                   ["cercle de centre O", "passant par A"], -0.45, "otNavy", 1.5)
FIGURES["ex3_q1"] = T(compas(O3, A3c, 2.0) + point(O3, "O", 225, 0.36, col=V) + point(A3c, "A", -45, 0.36), ["la pointe sur O"], -0.6, x=1.5)
FIGURES["ex3_q2"] = T(compas(O3, A3c, 2.0) + seg(O3, A3c, "colG", 1.6) + point(O3, "O", 225, 0.36) + point(A3c, "A", -45, 0.36)
                      + t(1.5, -0.12, "3 cm", "a,text=colG", "north"), ["ouverture : de O à A"], -0.75, x=1.5)
FIGURES["ex3_q3"] = T(f"\\draw[otNavy,line width=1.6pt] (3.0,0) arc[start angle=0,end angle=140,radius=3.0];\n"
                      + f"\\draw[fl,draw=colC] ({pol(O3, 150, 3.0)[0]:.3f},{pol(O3, 150, 3.0)[1]:.3f}) arc[start angle=150,end angle=175,radius=3.0];\n"
                      + point(O3, "O", 270, 0.38, col=V), ["la pointe reste sur O"], -0.75, x=0.0)
FIGURES["ex3_q4"] = T(f"\\draw[otNavy,line width=1.6pt] (2.4,0) arc[start angle=0,end angle=160,radius=2.4];\n"
                      + f"\\draw[{R_},line width=1.6pt,dash pattern=on 3pt off 2pt] (1.6,0) arc[start angle=0,end angle=160,radius=1.6];\n"
                      + point(O3, "O", 270, 0.38), ["je ne change pas", "l’ouverture"], -0.6, R_, 0.0)
FIGURES["ex3_q5"] = T(cercle(O3, 3.0) + "".join(seg(O3, pol(O3, a, 3.0), "colD", 1.2) + tiret(O3, pol(O3, a, 3.0), 1) for a in (30, 150, 270))
                      + point(O3, "O", 90, 0.36), ["chaque point du cercle :", "à 3 cm de O"], -3.25, x=0.0)

# ====================================================================== 5194 : centre et point du cercle
O4, A4 = (0, 0), pol((0, 0), 40, 1.7)
BASE4 = cercle(O4, 1.7)
FIGURES["en4"] = tikz(BASE4 + point(O4, "O", 225, 0.36) + point(A4, "A", 40, 0.5))
FIGURES["ex4_q1"] = T(BASE4 + point(O4, "O", 225, 0.36, col=V) + point(A4, "A", 40, 0.5), ["le centre : O"], -1.95)
FIGURES["ex4_q2"] = T(BASE4 + point(O4, "O", 225, 0.36) + point(A4, "A", 40, 0.5, col=V) + f"\\draw[{V},line width=1.4pt] {_f(A4)} circle (0.2);\n",
                      ["A est sur le contour"], -1.95)
FIGURES["ex4_q3"] = T(BASE4 + point(O4, "O", 225, 0.36, col="colG") + point(A4, "A", 40, 0.5), ["O est à l’intérieur,", "pas sur le contour"], -1.95, "colG")
FIGURES["ex4_q4"] = T(BASE4 + "".join(seg(O4, pol(O4, a, 1.7), "colD", 1.2) + tiret(O4, pol(O4, a, 1.7), 1) for a in (40, 160, 280))
                      + point(O4, "O", 100, 0.36), ["toutes les distances", "sont égales"], -1.95)
FIGURES["ex4_q5"] = T(cercle(O4, 1.7, "otNavy!35", 1.2) + compas(O4, A4, 1.8) + point(O4, "O", 225, 0.36), ["le compas"], -1.95)

# ====================================================================== 5195 : alignés ou non alignés
Q5 = [(0, 0), (2.0, 0.8), (4.0, 1.6)]
D5 = (2.6, -0.4)
N5 = point(Q5[0], "A", 120, 0.36) + point(Q5[1], "B", 120, 0.36) + point(Q5[2], "C", 120, 0.36)
FIGURES["en5"] = T(regle_bord((0, 0), (4.6, 0), 0.0, 0.7) + t(2.3, 0.15, "A, B, C alignés ; D en dehors", "a,text=otNavy", "south"), [], 0)
FIGURES["ex5_q1"] = T(seg((-0.4, -0.16), (4.6, 1.84), "otNavy!50", 1.2, True) + N5, ["sur un même trait droit"], -0.75, x=2.0)
FIGURES["ex5_q2"] = T(seg((-0.4, -0.16), (4.6, 1.84), "otNavy!50", 1.2, True) + N5 + point(D5, "D", -45, 0.38, col="colG"), ["D en dehors du trait"],
                      -0.9, "colG", 2.0)
FIGURES["ex5_q3"] = T(regle_bord(Q5[0], Q5[2], 0.7, 0.6) + point(Q5[0], "A", 120, 0.36, col=V) + point(Q5[2], "C", 120, 0.36, col=V)
                      + point(Q5[1], "B", 120, 0.36), ["A et C suffisent", "pour poser la règle"], -0.95, x=2.0)
FIGURES["ex5_q4"] = T(regle_bord(Q5[0], Q5[2], 0.7, 0.6) + point(Q5[0], "A", 120, 0.36, col=V) + point(Q5[1], "B", 120, 0.36, col=V)
                      + point(Q5[2], "C", 120, 0.36, col=V) + point((2.6, 1.9), "D", 90, 0.38, col=R_),
                      ["le bord touche A, B, C", "mais pas D"], -0.95, x=2.0)
FIGURES["ex5_q5"] = T(regle_bord(Q5[0], Q5[2], 0.7, 0.6) + N5 + coche(4.6, 2.5, 1.0), ["je contrôle à la règle"], -0.95, x=2.0)

# ====================================================================== 5196 : du cercle au disque
O6 = (0, 0)
FIGURES["en6"] = tikz(cercle(O6, 1.6))
FIGURES["ex6_q1"] = T(cercle(O6, 1.6, "colD", 3.0), ["le cercle : le contour"], -1.95, "colD")
FIGURES["ex6_q2"] = T(f"\\fill[colG!25] (0,0) circle (1.6);\n" + cercle(O6, 1.6), ["je colorie", "tout l’intérieur"], -1.95, "colG")
FIGURES["ex6_q3"] = T(cercle(O6, 1.6, "colG", 1.8, "colG!25"), ["un disque"], -1.95, "colG")
FIGURES["ex6_q4"] = T(cercle(O6, 1.6, "colG", 1.8, "colG!25") + point(O6, "O", 270, 0.36), ["le centre O", "est dans le disque"], -1.95)
FIGURES["ex6_q5"] = FIGURES["c_disque"]

# ====================================================================== 5197 : le milieu de dix centimètres (dessin réduit)
k7 = 0.6
A7, B7, M7 = (0, 0), (10 * k7, 0), (5 * k7, 0)
FIGURES["en7"] = T(segment_M(A7, B7, M=M7) + cote(A7, B7, "AB = 10 cm", d=0.75), ["dessin réduit"], -0.4, "otMuted", 3.0)
FIGURES["ex7_q1"] = T(segment_M(A7, B7, M=M7) + seg(A7, M7, "colD", 3.0) + seg(M7, B7, "colG", 3.0) + tiret(A7, M7, 1, "otNavy") + tiret(M7, B7, 1, "otNavy"),
                      ["deux parties", "de même longueur"], -0.45, x=3.0)
FIGURES["ex7_q2"] = T(segment_M(A7, B7, M=M7) + seg(A7, M7, V, 3.0) + cote(A7, M7, "5 cm", V, 0.55), ["AM = 5 cm"], -0.45, x=3.0)
FIGURES["ex7_q3"] = T(segment_M(A7, B7, M=M7) + seg(M7, B7, V, 3.0) + cote(M7, B7, "5 cm", V, 0.55), ["MB = 5 cm"], -0.45, x=3.0)
FIGURES["ex7_q4"] = T(segment_M(A7, B7, M=M7) + cote(A7, M7, "5 cm", d=0.55) + cote(M7, B7, "5 cm", d=0.55), ["5 + 5 = 10 cm"], -0.45, x=3.0)
P7 = (4 * k7, 0)
FIGURES["ex7_q5"] = T(seg(A7, B7, "otNavy", 1.8) + point(A7, "A", 90, 0.36) + point(B7, "B", 90, 0.36) + point(P7, "P", 90, 0.36, col=R_)
                      + t(2 * k7, -0.15, "4 cm", "a,text=red!70!black", "north") + t(7 * k7, -0.15, "6 cm", "a,text=red!70!black", "north"),
                      ["4 cm et 6 cm :", "P n’est pas le milieu"], -0.75, R_, 3.0)

# ====================================================================== 5198 : deux cercles de même centre (2 cm et 3 cm)
O8 = (0, 0)
FIGURES["en8"] = tikz(point(O8, "O", 225, 0.36) + carte(2.4, 0.5, "2 cm", 1.8, 0.8, "otNavy", "moy,text=otNavy", 7)
                      + carte(2.4, -0.6, "3 cm", 1.8, 0.8, "otNavy", "moy,text=otNavy", 7))
FIGURES["ex8_q1"] = T(point(O8, "O", 225, 0.55, col=V) + f"\\draw[{V},line width=1.4pt] (0,0) circle (0.2);\n", ["le même centre O", "pour les deux"], -0.6)
FIGURES["ex8_q2"] = T(cercle(O8, 2.0) + seg(O8, (2.0, 0), "colG", 1.6) + t(1.0, 0.12, "2 cm", "a,text=colG", "south") + point(O8, "O", 225, 0.36),
                      ["d’abord 2 cm"], -2.3, x=0.0)
FIGURES["ex8_q3"] = T(cercle(O8, 2.0) + cercle(O8, 3.0, "colG") + seg(O8, pol(O8, -30, 3.0), "colG", 1.6)
                      + t(pol(O8, -30, 3.15)[0], pol(O8, -30, 3.15)[1], "3 cm", "a,text=colG", "north west") + point(O8, "O", 150, 0.36),
                      ["puis 3 cm, même O"], -3.3, x=0.0)
FIGURES["ex8_q4"] = T(cercle(O8, 2.0) + cercle(O8, 3.0) + seg((2.0, 0), (3.0, 0), V, 2.6) + t(3.2, 0, "1 cm", "a,text=otGreenDark", "west")
                      + point(O8, "O", 225, 0.36), ["ils ne se touchent pas"], -3.3, x=0.0)
FIGURES["ex8_q5"] = T(cercle(O8, 2.0) + cercle(O8, 3.0) + seg(O8, pol(O8, 150, 2.0), "colD", 1.6) + seg(O8, pol(O8, 30, 3.0), "colG", 1.6)
                      + t(-0.95, 0.25, "2 cm", "a,text=colD", "north")
                      + t(*pol(O8, 30, 3.12), "3 cm", "a,text=colG", "south west") + point(O8, "O", 270, 0.36),
                      ["je mesure : 2 cm et 3 cm"], -3.3, x=0.0)

# ====================================================================== 5199 : la pointe qui glisse
O9, O9b = (0, 0), (0.6, 0.15)
GLISSE = (f"\\draw[{R_},line width=1.6pt] (1.6,0) arc[start angle=0,end angle=180,radius=1.6];\n"
          f"\\draw[{R_},line width=1.6pt] (-1.0,0.15) arc[start angle=180,end angle=360,radius=1.6];\n")
FIGURES["en9"] = tikz(GLISSE + point(O9, "O", 120, 0.36) + t(0, -2.0, "le tracé de Noé", "moy,text=otNavy", "north"))
FIGURES["ex9_q1"] = T(cercle(O9, 1.6, "otNavy!35", 1.2) + point(O9, "O", 225, 0.55, col=V) + f"\\draw[{V},line width=1.4pt] (0,0) circle (0.2);\n",
                      ["O devait rester fixe"], -1.95)
FIGURES["ex9_q2"] = T(GLISSE + point(O9, "O", 150, 0.36) + point(O9b, "O’", 30, 0.38, col=R_) + f"\\draw[fl,draw={R_}] (0.1,0.03) -- (0.5,0.13);\n",
                      ["la pointe bouge :", "le centre change"], -2.0, R_)
FIGURES["ex9_q3"] = T(GLISSE + croix(0, 0.6, 1.1), ["ce n’est pas", "le cercle demandé"], -2.0, R_)
FIGURES["ex9_q4"] = T(cercle(O9, 1.6, "otNavy!35", 1.2) + compas(O9, (1.6, 0), 1.9) + point(O9, "O", 225, 0.36, col=V), ["pointe fixe sur O"], -1.95)
FIGURES["ex9_q5"] = T(cercle(O9, 1.6) + "".join(seg(O9, pol(O9, a, 1.6), "colD", 1.2) + tiret(O9, pol(O9, a, 1.6), 1) for a in (30, 150, 270))
                      + point(O9, "O", 90, 0.36), ["même distance à O", "en plusieurs points"], -1.95)

# ====================================================================== 6463 : un milieu et un cercle (AB = 8 cm, dessin réduit)
k10 = 0.7
A10, B10, M10 = (0, 0), (8 * k10, 0), (4 * k10, 0)
FIGURES["en10"] = T(segment_M(A10, B10) + cote(A10, B10, "AB = 8 cm", d=0.75), ["dessin réduit"], -0.4, "otMuted", 2.8)
FIGURES["ex10_q1"] = T(segment_M(A10, B10, M=M10) + seg(A10, M10, V, 3.0) + cote(A10, M10, "4 cm", V, 0.55), ["AM = 4 cm"], -0.45, x=2.8)
FIGURES["ex10_q2"] = T(segment_M(A10, B10, M=M10) + seg(M10, B10, V, 3.0) + cote(M10, B10, "4 cm", V, 0.55), ["MB = 4 cm"], -0.45, x=2.8)
FIGURES["ex10_q3"] = T(segment_M(A10, B10, M=M10) + f"\\draw[{V},line width=1.4pt] {_f(M10)} circle (0.2);\n", ["le centre : M"], -0.45, x=2.8)
FIGURES["ex10_q4"] = T(seg(A10, B10, "otNavy", 1.8) + point(A10, "A", 180, 0.4) + point(B10, "B", 0, 0.4) + point(M10, "M", 300, 0.42, col="colG") + compas(M10, A10, 1.7) + t(1.4, -0.15, "4 cm", "a,text=colG", "north"),
                       ["ouverture : 4 cm"], -0.75, x=2.8)
FIGURES["ex10_q5"] = T(cercle(M10, 4 * k10) + seg(A10, B10, "otNavy", 1.8) + point(A10, "A", 180, 0.38) + point(B10, "B", 0, 0.38)
                       + point(M10, "M", 270, 0.38, col="colG") + cote(A10, M10, "4 cm", d=0.12) + cote(M10, B10, "4 cm", d=0.12),
                       ["MA = MB = 4 cm :", "le cercle passe par B"], -3.15, x=2.8)
