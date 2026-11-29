# -*- coding: utf-8 -*-
"""Figures « album » de la notion 395 « Formes et angles » (CE1), refonte du 23/11.
Traits bleu nuit ; angle droit vérifié = petit carré VERT ; angle non droit = arc violet ; équerre orange translucide ;
mêmes longueurs = même nombre de petits traits bleus ; erreur en rouge."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403
from album_ce1 import _f  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
V = "otGreenDark"
R_ = "red!70!black"


def T(corps, textes=(), y=None, col=V, x=None):
    """Ajoute une ou deux lignes de texte sous le dessin (x, y donnés)."""
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def A_droit(S=(0, 0), L=1.9, code=False, ang0=0):
    o = angle_fig(S, ang0, ang0 + 90, L)
    return o + (code_droit(S, pol(S, ang0, 1), pol(S, ang0 + 90, 1), 0.32) if code else "")


def A_ouv(S, ouv, L=1.9, arc=True, col_arc="colG"):
    o = angle_fig(S, 0, ouv, L)
    return o + (arc_angle(S, pol(S, 0, 1), pol(S, ouv, 1), 0.5, col_arc) if arc else "")


# figures types
CARRE = rect_pts(0, 0, 2.2, 2.2)
RECT = rect_pts(0, 0, 3.4, 1.9)
TRI = [(0, 0), (3.0, 0), (0, 2.1)]
LOS = [(1.7, 0), (3.4, 1.0), (1.7, 2.0), (0, 1.0)]          # losange : 4 côtés égaux, aucun angle droit
PENTA = [(0.2, 0), (2.6, 0.1), (3.2, 1.6), (1.6, 2.7), (0, 1.7)]


def carre_code(pts):
    return poly(pts, fond="otSky") + codes_poly(pts) + "".join(tiret(pts[k], pts[(k + 1) % 4], 1) for k in range(4))


def rect_code(pts):
    return (poly(pts, fond="otSky") + codes_poly(pts) + tiret(pts[0], pts[1], 1) + tiret(pts[2], pts[3], 1)
            + tiret(pts[1], pts[2], 2) + tiret(pts[3], pts[0], 2))


# ====================================================================== cours
S0 = (0, 0)
FIGURES["c_angle"] = tikz(angle_fig(S0, 0, 50, 2.6) + arc_angle(S0, (1, 0), pol(S0, 50, 1), 0.6)
                          + t(-0.15, -0.15, "sommet", "a,text=colG", "north east") + t(1.6, -0.12, "côté", "a,text=otNavy", "north")
                          + t(pol(S0, 50, 1.6)[0] - 0.15, pol(S0, 50, 1.6)[1] + 0.1, "côté", "a,text=otNavy", "south east"))
FIGURES["c_droit"] = T(A_droit(code=True) + equerre((0, 0), 0, 2.4, 1.6), ["angle droit : l’équerre", "colle aux deux côtés"], -0.45, x=1.2)
o = A_ouv((0, 0), 45) + t(0.9, -0.3, "aigu", "moy,text=colG", "north")
o += A_droit((2.8, 0), code=True) + t(3.7, -0.3, "droit", "moy,text=otGreenDark", "north")
o += A_ouv((6.0, 0), 130) + t(6.0, -0.3, "obtus", "moy,text=colG", "north")
FIGURES["c_trois"] = tikz(o)
FIGURES["c_longueur"] = T(A_ouv((0, 0), 60, 1.2) + A_ouv((3.0, 0), 60, 2.4), ["traits plus longs :", "même angle"], -0.45, "otNavy", 2.0)
FIGURES["c_carre"] = T(carre_code(CARRE), ["carré : 4 côtés égaux,", "4 angles droits"], -0.4, x=1.1)
FIGURES["c_rectangle"] = T(rect_code(RECT), ["rectangle : 4 angles droits,", "côtés opposés égaux"], -0.4, x=1.7)
FIGURES["c_triangle"] = T(poly(TRI, fond="otSky") + code_droit(TRI[0], TRI[1], TRI[2]) + numeros_sommets(TRI), ["triangle rectangle :", "3 côtés, 1 angle droit"],
                          -0.65, x=1.5)
FIGURES["c_polygone"] = T(poly(PENTA, fond="otSky") + numeros_sommets(PENTA), ["5 côtés, 5 sommets"], -0.6, "otNavy", 1.6)
SQ_T = tourne(rect_pts(0, 0, 2.0, 2.0), (1.0, 1.0), 30)
FIGURES["c_tourne"] = T(carre_code(SQ_T), ["tourné : toujours un carré"], -0.75, x=1.0)
FIGURES["c_losange"] = T(poly(LOS, fond="red!6", col=R_) + "".join(tiret(LOS[k], LOS[(k + 1) % 4], 1) for k in range(4))
                         + arc_angle(LOS[0], LOS[1], LOS[3], 0.45, R_), ["4 côtés égaux, pas d’angle droit :", "ce n’est pas un carré"],
                         -0.4, R_, 1.7)

# ====================================================================== 5182 : trois ouvertures
o = A_droit((0, 0), 1.6) + t(0, -0.3, "A", "moy,text=otNavy", "north")
o += A_ouv((2.6, 0), 50, 1.6, arc=False) + t(2.6, -0.3, "B", "moy,text=otNavy", "north")
o += A_ouv((6.0, 0), 130, 1.6, arc=False) + t(6.0, -0.3, "C", "moy,text=otNavy", "north")
FIGURES["en1"] = tikz(o)
FIGURES["ex1_q1"] = T(A_droit(code=True) + equerre((0, 0), 0, 2.4, 1.6), ["A : angle droit"], -0.45, x=1.2)
FIGURES["ex1_q2"] = T(A_ouv((0, 0), 50) + gabarit((0, 0), 0, 1.9), ["B : aigu,", "moins ouvert"], -0.45, "colG", 1.0)
FIGURES["ex1_q3"] = T(A_ouv((1.6, 0), 130) + gabarit((1.6, 0), 0, 1.9), ["C : obtus,", "plus ouvert"], -0.45, "colG", 1.6)
FIGURES["ex1_q4"] = T(A_ouv((0, 0), 50, 1.2) + A_ouv((2.8, 0), 50, 2.4), ["traits allongés :", "même angle"], -0.45, "otNavy", 2.0)
FIGURES["ex1_q5"] = T(A_droit(code=True), ["le petit carré :", "angle droit vérifié"], -0.45, x=0.95)

# ====================================================================== 5183 : figures tournées
SQA = tourne(rect_pts(0, 0, 1.8, 1.8), (0.9, 0.9), 40)
RB = rect_pts(2.6, 0, 2.8, 1.5)
TC = [(6.3, 0), (8.2, 0), (6.3, 1.6)]
o = poly(SQA, fond="otSky") + t(0.9, -0.55, "A", "moy,text=otNavy", "north")
o += poly(RB, fond="otSky") + t(4.0, -0.55, "B", "moy,text=otNavy", "north")
o += poly(TC, fond="otSky") + t(7.1, -0.55, "C", "moy,text=otNavy", "north")
FIGURES["en2"] = tikz(o)
FIGURES["ex2_q1"] = T(carre_code(tourne(rect_pts(0, 0, 2.0, 2.0), (1.0, 1.0), 40)), ["A : un carré"], -0.75, x=1.0)
FIGURES["ex2_q2"] = T(rect_code(rect_pts(0, 0, 3.0, 1.6)), ["B : un rectangle", "pas carré"], -0.4, x=1.5)
FIGURES["ex2_q3"] = T(poly([(0, 0), (2.4, 0), (0, 2.0)], fond="otSky") + code_droit((0, 0), (1, 0), (0, 1)), ["C : un triangle", "rectangle"], -0.4, x=1.2)
FIGURES["ex2_q4"] = tikz(carre_code(tourne(rect_pts(0, 0, 1.8, 1.8), (0.9, 0.9), 40)) + f"\\draw[fl] (2.2,0.9) -- (3.2,0.9);\n"
                         + carre_code(rect_pts(3.6, 0, 1.8, 1.8)) + t(2.7, -0.75, "tourné : toujours un carré", "moy,text=otGreenDark", "north"))
FIGURES["ex2_q5"] = T(equerre((0, 0), 0, 3.0, 2.0) + code_droit((0, 0), (1, 0), (0, 1), 0.3, "colC!80!black"), ["l’équerre contrôle", "les angles droits"],
                      -0.45, "otNavy", 1.5)

# ====================================================================== 5184 : décrire un rectangle
R3 = rect_pts(0, 0, 3.4, 1.9)
FIGURES["en3"] = tikz(poly(R3, fond="otSky"))
FIGURES["ex3_q1"] = T(poly(R3, fond="otSky") + numeros_cotes(R3, couleurs=["colD", "colG", "colD", "colG"]), ["4 côtés"], -0.65, x=1.7)
FIGURES["ex3_q2"] = T(poly(R3, fond="otSky") + numeros_sommets(R3), ["4 sommets"], -0.65, x=1.7)
FIGURES["ex3_q3"] = T(poly(R3, fond="otSky") + codes_poly(R3), ["4 angles droits"], -0.4, x=1.7)
FIGURES["ex3_q4"] = T(rect_code(R3), ["côtés opposés :", "même longueur"], -0.4, x=1.7)
FIGURES["ex3_q5"] = T(carre_code(rect_pts(0, 0, 2.0, 2.0)), ["un carré : un rectangle", "aux 4 côtés égaux"], -0.4, x=1.0)

# ====================================================================== 5185 : tracer et coder un angle droit
A4 = (0, 0)
B4 = (3.0, 0)


def regle_sous(x0, y0, L=3.4):
    o = f"\\filldraw[fill=otOrange!8,draw=otMuted,line width=0.8pt,rounded corners=2pt] ({x0:.3f},{y0 - 0.55:.3f}) rectangle ({x0 + L:.3f},{y0:.3f});\n"
    for k in range(int(L / 0.5) + 1):
        x = x0 + 0.1 + k * 0.5
        if x < x0 + L - 0.05:
            o += f"\\draw[otInk,line width=0.7pt] ({x:.3f},{y0:.3f}) -- ({x:.3f},{y0 - 0.2:.3f});\n"
    return o


FIGURES["en4"] = T(point(A4, "A", 135) + regle_sous(-0.3, -0.25) + equerre((4.2, -0.6), 0, 1.8, 1.2), ["règle, équerre, point A"], -1.1, "otNavy", 2.6)
FIGURES["ex4_q1"] = T(regle_sous(-0.2, -0.12) + seg(A4, B4) + point(A4, "A", 135), ["1. le premier côté,", "à la règle"], -0.9, x=1.5)
FIGURES["ex4_q2"] = T(seg(A4, B4) + equerre(A4, 0, 2.4, 1.6) + point(A4, "A", 180, 0.4, col="otGreenDark"), ["2. le coin droit", "sur A"], -0.55, x=1.5)
FIGURES["ex4_q3"] = T(seg(A4, B4) + equerre(A4, 0, 2.4, 1.6) + seg(A4, (2.4, 0), "otGreenDark", 3.0) + point(A4, "A", 180, 0.4),
                      ["3. un bord sur", "le premier côté"], -0.55, x=1.5)
FIGURES["ex4_q4"] = T(seg(A4, B4) + equerre(A4, 0, 2.4, 1.6) + seg(A4, (0, 2.2), "otGreenDark", 2.4) + point(A4, "A", 180, 0.4),
                      ["4. le second côté,", "le long de l’équerre"], -0.55, x=1.5)
FIGURES["ex4_q5"] = T(seg(A4, B4) + seg(A4, (0, 2.2)) + code_droit(A4, (1, 0), (0, 1), 0.34) + point(A4, "A", 180, 0.4), ["5. le petit carré"], -0.55, x=1.5)

# ====================================================================== 5186 : quatre côtés égaux ne suffisent pas
L5 = LOS
FIGURES["en5"] = tikz(poly(L5, fond="otSky") + "".join(tiret(L5[k], L5[(k + 1) % 4], 1) for k in range(4)))
FIGURES["ex5_q1"] = T(poly(L5, fond="otSky") + numeros_cotes(L5), ["4 côtés"], -0.55, x=1.7)
FIGURES["ex5_q2"] = T(poly(L5, fond="otSky") + "".join(tiret(L5[k], L5[(k + 1) % 4], 1, "otGreenDark", 0.3) for k in range(4)),
                      ["4 côtés égaux,", "comme le carré"], -0.4, x=1.7)
FIGURES["ex5_q3"] = tikz(carre_code(rect_pts(0, 0.4, 2.2, 2.2)) + t(1.1, -0.2, "carré", "moy,text=otGreenDark", "north")
                         + poly([(q[0] + 3.0, q[1]) for q in L5], fond="red!6", col=R_)
                         + arc_angle((4.7, 0), (6.4, 1.0), (3.0, 1.0), 0.45, R_) + arc_angle((6.4, 1.0), (4.7, 2.0), (4.7, 0), 0.4, R_)
                         + t(4.7, -0.2, "pas d’angle droit", "moy,text=red!70!black", "north"))
FIGURES["ex5_q4"] = T(poly(L5, fond="red!6", col=R_) + croix(1.7, 1.0, 1.1), ["ce n’est pas", "un carré"], -0.4, R_, 1.7)
FIGURES["ex5_q5"] = T(poly(L5, fond="otSky") + gabarit(L5[3], -45, 1.4)
                      + arc_angle(L5[3], L5[0], L5[2], 0.45, R_), ["l’équerre ne colle pas"], -0.4, R_, 1.7)

# ====================================================================== 5187 : triangle rectangle ABC (AB = 4 cm, AC = 3 cm)
A6, B6, C6 = (0, 0), (4.0, 0), (0, 3.0)
NOMS6 = point(A6, "A", 225) + point(B6, "B", -45) + point(C6, "C", 135)
FIGURES["en6"] = T(seg(A6, B6, tirets=True) + seg(A6, C6, tirets=True) + seg(B6, C6, tirets=True) + code_droit(A6, B6, C6) + NOMS6
                   + t(2.0, -0.12, "4 cm", "a,text=colD", "north") + t(-0.15, 1.5, "3 cm", "a,text=colD", "east"), [], 0, x=0)
FIGURES["ex6_q1"] = T(seg(A6, B6, "otGreenDark", 2.2) + point(A6, "A", 225) + point(B6, "B", -45) + t(2.0, -0.12, "AB = 4 cm", "a,text=otGreenDark", "north"),
                      [], 0, x=0)
FIGURES["ex6_q2"] = T(seg(A6, B6) + equerre(A6, 0, 3.0, 3.4) + point(A6, "A", 225, col="otGreenDark") + point(B6, "B", -45),
                      ["le coin droit en A"], -0.8, x=2.0)
FIGURES["ex6_q3"] = T(seg(A6, B6) + equerre(A6, 0, 3.0, 3.4) + seg(A6, C6, "otGreenDark", 2.2) + NOMS6 + t(-0.15, 1.5, "3 cm", "a,text=otGreenDark", "east"),
                      ["C à 3 cm de A"], -0.8, x=2.0)
FIGURES["ex6_q4"] = T(seg(A6, B6) + seg(A6, C6) + seg(B6, C6, "otGreenDark", 2.2) + NOMS6, ["je relie B et C"], -0.8, x=2.0)
FIGURES["ex6_q5"] = T(poly([A6, B6, C6], fond="otSky") + code_droit(A6, B6, C6, 0.36) + NOMS6, ["angle droit en A"], -0.8, x=2.0)

# ====================================================================== 5188 : cinq côtés
P5 = PENTA
FIGURES["en7"] = tikz(poly(P5, fond="otSky"))
FIGURES["ex7_q1"] = T(poly(P5, fond="otSky") + numeros_cotes(P5), ["5 côtés"], -0.55, x=1.6)
FIGURES["ex7_q2"] = T(poly(P5, fond="otSky") + numeros_sommets(P5), ["5 sommets"], -0.6, x=1.6)
FIGURES["ex7_q3"] = T(poly(P5, fond="otSky"), ["un polygone", "à 5 côtés"], -0.4, x=1.6)
P5T = tourne(P5, centre(P5), 70)
FIGURES["ex7_q4"] = T(poly(P5T, fond="otSky") + numeros_sommets(P5T), ["tourné : toujours", "5 sommets"], min(q[1] for q in P5T) - 0.6, x=centre(P5T)[0])
FIGURES["ex7_q5"] = T(poly(P5, fond="otSky") + numeros_sommets(P5) + f"\\draw[colC,line width=1.4pt] {_f(P5[0])} circle (0.22);\n"
                      + t(P5[0][0] - 0.75, P5[0][1] + 0.05, "départ", "a,text=colC!80!black", "east"),
                      ["je suis le contour"], -0.95, "otNavy", 1.6)

# ====================================================================== 5189 : angles autour de soi
FEUILLE = rect_pts(0, 0, 1.6, 2.2)
CAHIER = rect_pts(2.4, 0, 1.9, 2.4)


def ciseaux(S, ouv, L=2.0):
    """Ciseaux ouverts : deux lames (gris) depuis l’axe S, anneaux orange de l’autre côté."""
    a1, a2 = 90 - ouv / 2, 90 + ouv / 2
    o = seg(S, pol(S, a1, L), "otInk!70", 2.6) + seg(S, pol(S, a2, L), "otInk!70", 2.6)
    for a in (a1, a2):
        c = pol(S, a + 180, 0.55)
        o += f"\\draw[colC,line width=1.6pt] {_f(c)} circle (0.22);\n"
    return o + point(S, "", r=0.08)


def cahier(pts):
    return poly(pts, fond="colD!18", col="colD") + seg(pts[0], pts[3], "colD", 3.0)


FIGURES["en8"] = tikz(poly(FEUILLE, fond="white", col="otMuted") + cahier(CAHIER) + ciseaux((6.0, 0.6), 50)
                      + t(0.8, -0.2, "feuille", "a,text=otNavy", "north") + t(3.35, -0.2, "cahier", "a,text=otNavy", "north")
                      + t(6.0, -0.2, "ciseaux", "a,text=otNavy", "north"))
FIGURES["ex8_q1"] = T(poly(FEUILLE, fond="white", col="otMuted") + code_droit(FEUILLE[0], FEUILLE[1], FEUILLE[3], 0.32), ["coin de feuille :", "angle droit"], -0.4, x=0.8)
FIGURES["ex8_q2"] = T(cahier(rect_pts(0, 0, 1.9, 2.4)) + code_droit((1.9, 0), (0, 0), (1.9, 1), 0.32), ["coin de cahier :", "angle droit"], -0.4, x=0.95)
FIGURES["ex8_q3"] = T(ciseaux((1.2, 0.6), 50) + gabarit((1.2, 0.6), 65, 1.8),
                      ["les ciseaux ne collent pas :", "angle non droit"], -0.3, R_, 1.2)
FIGURES["ex8_q4"] = tikz(ciseaux((1.0, 0.6), 40) + arc_angle((1.0, 0.6), pol((1.0, 0.6), 70, 1), pol((1.0, 0.6), 110, 1), 0.7)
                         + t(1.0, -0.2, "moins ouvert :", "a,text=colG", "north") + t(1.0, -0.72, "aigu", "moy,text=colG", "north")
                         + ciseaux((4.6, 0.6), 130) + arc_angle((4.6, 0.6), pol((4.6, 0.6), 25, 1), pol((4.6, 0.6), 155, 1), 0.7)
                         + t(4.6, -0.2, "plus ouvert :", "a,text=colG", "north") + t(4.6, -0.72, "obtus", "moy,text=colG", "north"))
FIGURES["ex8_q5"] = T(poly(rect_pts(0, 0, 2.6, 1.8), fond="white", col="otMuted") + gabarit((0, 0), 0, 1.3), ["je contrôle avec", "le gabarit"],
                      -0.4, "otNavy", 1.3)

# ====================================================================== 5190 : un rectangle reste un rectangle
R9 = tourne(rect_pts(0, 0, 3.0, 1.6), (1.5, 0.8), 25)
y9 = min(q[1] for q in R9)
FIGURES["en9"] = tikz(poly(R9, fond="otSky") + bulle(2.4, 3.75, "il est penché :\\\\plus un rectangle ?", w=4.6, h=1.45) + t(-0.15, 2.7, "Lina", "aG", "north"))
FIGURES["ex9_q1"] = tikz(poly(R9, fond="otSky") + f"\\draw[fl] (3.6,0.8) -- (4.5,0.8);\n" + poly(rect_pts(4.9, 0, 3.0, 1.6), fond="otSky")
                         + t(4.0, y9 - 0.25, "mêmes côtés", "moy,text=otGreenDark", "north"))
FIGURES["ex9_q2"] = T(poly(R9, fond="otSky") + codes_poly(R9), ["4 angles droits"], y9 - 0.25, x=1.5)
FIGURES["ex9_q3"] = T(poly(R9, fond="otSky") + codes_poly(R9) + t(1.5, 0.8, "rectangle", "a,text=otGreenDark"), ["un rectangle"], y9 - 0.25, x=1.5)
FIGURES["ex9_q4"] = T(rect_code(R9), ["côtés opposés égaux"], y9 - 0.25, x=1.5)
FIGURES["ex9_q5"] = tikz(faux_vrai("penché :\\\\pas rectangle", "tourné :\\\\rectangle", w=3.6, h=1.4, ecart=0.8)
                         .replace("bigR", "a,text=red!70!black").replace("bigV", "a,text=otGreenDark"))

# ====================================================================== 6450 : deux triangles
TA = [(0, 0), (2.6, 0), (0, 2.0)]                   # rectangle en (0, 0)
TB = [(3.6, 0), (6.4, 0), (4.6, 2.1)]               # aucun angle droit
o = poly(TA, fond="otSky") + t(0.8, 0.6, "A", "moy,text=otNavy") + poly(TB, fond="otSky") + t(4.85, 0.65, "B", "moy,text=otNavy")
FIGURES["en10"] = tikz(o)
FIGURES["ex10_q1"] = T(poly(TA, fond="otSky") + numeros_cotes(TA) + poly(TB, fond="otSky") + numeros_cotes(TB),
                       ["3 côtés : deux triangles"], -0.55, x=3.2)
FIGURES["ex10_q2"] = T(poly(TA, fond="otSky") + equerre((0, 0), 0, 1.6, 1.2) + code_droit((0, 0), (1, 0), (0, 1), 0.3), ["A : triangle rectangle"],
                       -0.4, x=1.3)
FIGURES["ex10_q3"] = T(poly(TB, fond="red!6", col=R_) + gabarit(TB[0], 0, 1.4)
                       + arc_angle(TB[0], TB[1], TB[2], 0.45, R_) + arc_angle(TB[1], TB[2], TB[0], 0.45, R_) + arc_angle(TB[2], TB[0], TB[1], 0.4, R_),
                       ["B : aucun angle droit"], -0.4, R_, 5.0)
FIGURES["ex10_q4"] = T(poly(TA, fond="otSky") + code_droit((0, 0), (1, 0), (0, 1), 0.3) + t(0.8, 0.6, "A", "moy,text=otNavy")
                       + poly(TB, fond="otSky") + t(4.85, 0.65, "B", "moy,text=otNavy"), ["le code : seulement en A"], -0.4, x=3.2)
TAT = tourne(TA, (1.0, 0.7), 35)
FIGURES["ex10_q5"] = T(poly(TAT, fond="otSky") + code_droit(TAT[0], TAT[1], TAT[2], 0.3), ["tourné : toujours", "triangle rectangle"],
                       min(q[1] for q in TAT) - 0.3, x=1.0)
