# -*- coding: utf-8 -*-
"""Figures « album » de la notion 397 « Construire avec les instruments » (CE1), refonte du 23/11.
Constructions pas à pas : le trait qu’on vient de tracer est VERT, ce qui est déjà tracé est bleu nuit, ce qui reste à
tracer est en tirets gris. Angles droits vérifiés = petit carré vert ; équerre orange ; compas (pointe grise, mine orange).
Quadrillages : carreaux de 0,5 cm ; déplacements en flèches (bleu = horizontal, violet = vertical).
Les longueurs en cm sont dessinées en vraie grandeur."""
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
G = "otMuted!60"
CAR = 0.5


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def lg(a, b, txt, col="colD", cote=1, d=0.3):
    """Longueur écrite au milieu de [ab], à l’extérieur (cote = 1 : à gauche du sens a → b, -1 : à droite)."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    u = vec(a, b)
    w = (-u[1] * cote, u[0] * cote)
    anc = "south" if w[1] > 0.5 else ("north" if w[1] < -0.5 else ("west" if w[0] > 0 else "east"))
    return t(m[0] + d * w[0], m[1] + d * w[1], txt, f"a,text={col}", anc)


def quadrillage(nx, ny, x0=0.0, y0=0.0, s=CAR):
    o = f"\\draw[{G},line width=0.5pt] ({x0:.3f},{y0:.3f}) grid[step={s}] ({x0 + nx * s:.3f},{y0 + ny * s:.3f});\n"
    return o


def gp(x0, y0, i, j, s=CAR):
    return (x0 + i * s, y0 + j * s)


def deplacement(a, di, dj, s=CAR, txt=True):
    """Flèche horizontale (bleue, di carreaux) puis verticale (violette, dj carreaux) depuis a."""
    b = (a[0] + di * s, a[1])
    c = (b[0], b[1] + dj * s)
    o = ""
    if di:
        o += f"\\draw[fl,draw=colD,line width=1.6pt] {_f(a)} -- {_f(b)};\n"
        if txt:
            o += t((a[0] + b[0]) / 2, a[1] - 0.12, f"{abs(di)}", "a,text=colD,fill=white,inner sep=0.5pt", "north")
    if dj:
        o += f"\\draw[fl,draw=colG,line width=1.6pt] {_f(b)} -- {_f(c)};\n"
        if txt:
            o += t(b[0] + 0.15, (b[1] + c[1]) / 2, f"{abs(dj)}", "a,text=colG,fill=white,inner sep=0.5pt", "west")
    return o


def rect4(x, y, w, h):
    A = (x, y)
    B = (x + w, y)
    C = (x + w, y + h)
    D = (x, y + h)
    return A, B, C, D


GST = "a,fill=white,inner sep=0.5pt"          # étiquette sur quadrillage : fond blanc, la grille ne passe pas sous les lettres


def noms(pts, lettres="ABCD", angs=(225, 315, 45, 135), st="a"):
    return "".join(point(p, n, a, 0.36, st=st) for p, n, a in zip(pts, lettres, angs))


def plan_rect(A, B, C, D, lx, ly):
    """Plan à main levée : tirets gris, longueurs bleues, angles droits codés."""
    o = "".join(seg(p, q, "otMuted", 1.2, True) for p, q in ((A, B), (B, C), (C, D), (D, A)))
    o += codes_poly([A, B, C, D], "otGreenDark", 0.25) + noms((A, B, C, D))
    return o + lg(A, B, lx, cote=-1) + lg(D, A, ly, cote=-1)


# ====================================================================== cours (exemples : rectangle 6 × 3, triangle 5 × 2, rectangle 3 × 2 carreaux)
qx, qy = 0.0, 0.0
o = quadrillage(5, 4, qx, qy) + poly([gp(qx, qy, 1, 1), gp(qx, qy, 4, 1), gp(qx, qy, 4, 3), gp(qx, qy, 1, 3)], "otNavy", "otSky")
o += t(1.25, -0.15, "modèle", "a,text=otNavy", "north")
o += quadrillage(5, 4, 3.6, qy) + point(gp(3.6, qy, 1, 1), "A", 225, 0.32, st=GST) + deplacement(gp(3.6, qy, 1, 1), 3, 2)
o += t(4.85, -0.15, "je compte", "a,text=otNavy", "north") + t(4.85, -0.65, "les carreaux", "a,text=otNavy", "north")
FIGURES["c_quadrillage"] = tikz(o)
A0, B0, C0, D0 = rect4(0, 0, 6, 3)
FIGURES["c_etape1"] = T(seg(A0, B0, V, 2.2) + point(A0, "A", 225, 0.36) + point(B0, "B", 315, 0.36) + lg(A0, B0, "6 cm", V, -1, 0.35),
                        ["1. AB à la règle"], -1.0, x=3.0)
FIGURES["c_etape2"] = T(seg(A0, B0) + equerre(A0, 0, 2.6, 3.4) + seg(A0, D0, V, 2.2) + noms((A0, B0), "AB") + point(D0, "D", 135, 0.36)
                        + lg(A0, D0, "3 cm", V, 1, 0.35), ["2. angle droit en A, AD = 3 cm"], -0.85, x=3.0)
FIGURES["c_etape3"] = T(seg(A0, B0) + seg(A0, D0) + equerre(B0, 90, 3.4, 2.6) + seg(B0, C0, V, 2.2) + noms((A0, B0, C0, D0))
                        + lg(B0, C0, "3 cm", V, -1, 0.35), ["3. angle droit en B, BC = 3 cm"], -0.85, x=3.0)
FIGURES["c_fermer"] = T(seg(A0, B0) + seg(A0, D0) + seg(B0, C0) + seg(C0, D0, V, 2.2) + noms((A0, B0, C0, D0)), ["4. je relie C et D"], -0.85, x=3.0)
FIGURES["c_controle"] = T(poly([A0, B0, C0, D0], fond="otSky") + codes_poly([A0, B0, C0, D0]) + noms((A0, B0, C0, D0))
                          + lg(A0, B0, "6 cm", cote=-1, d=0.35) + lg(B0, C0, "3 cm", cote=-1, d=0.35), ["5. je contrôle :", "4 angles droits, les longueurs"],
                          -0.85, x=3.0)
TA0, TB0, TC0 = (0, 0), (5.0, 0), (0, 2.0)
FIGURES["c_triangle"] = T(poly([TA0, TB0, TC0], fond="otSky") + code_droit(TA0, TB0, TC0) + noms((TA0, TB0, TC0), "ABC", (225, 315, 135))
                          + lg(TA0, TB0, "5 cm", cote=-1, d=0.35) + lg(TA0, TC0, "2 cm", cote=1, d=0.35), ["triangle rectangle en A"], -0.85, x=2.5)
RA, RB, RC, RD = rect4(0, 0, 4.0, 1.5)
FIGURES["c_cercle"] = T(poly([RA, RB, RC, RD], fond="otSky") + codes_poly([RA, RB, RC, RD]) + f"\\draw[colG,line width=1.6pt] {_f(RA)} circle (1.5);\n"
                        + compas(RA, RD, 1.4) + noms((RA, RB, RC, RD), angs=(225, 315, 45, 60)), ["cercle de centre A", "passant par D"], -1.85, x=1.4)
o = regle_bord((0, 0), (3.0, 0), 0.0, 0.6) + t(1.5, -0.95, "règle", "a,text=otNavy", "north")
o += equerre((3.9, -0.6), 0, 1.8, 1.4) + t(4.8, -0.95, "équerre", "a,text=otNavy", "north")
o += compas((6.6, -0.6), (7.8, -0.6), 1.5) + t(7.2, -0.95, "compas", "a,text=otNavy", "north")
FIGURES["c_outils"] = tikz(o)
FIGURES["c_verifier"] = T(poly([A0, B0, C0, D0], fond="otSky") + equerre(C0, 180, 1.8, 1.3) + code_droit(A0, B0, D0) + code_droit(B0, C0, A0)
                          + code_droit(D0, A0, C0) + noms((A0, B0, C0, D0)), ["j’ai fini : je vérifie", "chaque angle à l’équerre"], -0.85, x=3.0)

# ====================================================================== 5200 : carré oblique sur quadrillage
def carre_obl(x0, y0, col="otNavy", fond="otSky"):
    P = [gp(x0, y0, 0, 2), gp(x0, y0, 2, 4), gp(x0, y0, 4, 2), gp(x0, y0, 2, 0)]
    return P, poly(P, col, fond)


P1, C1 = carre_obl(0.5, 0.5)
P1b, C1b = carre_obl(4.0, 0.5)
LET1 = noms(P1, "ABCD", (180, 90, 0, 270), st=GST)
o = quadrillage(5, 5, 0, 0) + C1 + LET1 + t(1.25, -0.15, "modèle", "a,text=otNavy", "north")
o += quadrillage(5, 5, 3.5, 0) + point(P1b[0], "A", 180, 0.36, st=GST) + t(4.75, -0.15, "à reproduire", "a,text=otNavy", "north")
FIGURES["en1"] = tikz(o)
FIGURES["ex1_q1"] = T(quadrillage(5, 5, 0, 0) + C1 + LET1 + deplacement(P1[0], 2, 2), ["de A à B :", "2 à droite, 2 en haut"], -0.25, x=1.25)
FIGURES["ex1_q2"] = T(quadrillage(5, 5, 0, 0) + C1 + LET1 + deplacement(P1[1], 2, -2), ["de B à C :", "2 à droite, 2 en bas"], -0.25, x=1.25)
FIGURES["ex1_q3"] = T(quadrillage(5, 5, 0, 0) + seg(P1[0], P1[1]) + seg(P1[1], P1[2]) + seg(P1[2], P1[3], V, 2.2) + seg(P1[3], P1[0], V, 2.2) + LET1,
                      ["mêmes déplacements,", "retour à A"], -0.25, x=1.25)
FIGURES["ex1_q4"] = T(quadrillage(5, 5, 0, 0) + C1 + equerre(P1[3], 45, 1.3, 1.3) + codes_poly(P1, s=0.22) + LET1, ["l’équerre à", "chaque sommet"], -0.25, x=1.25)
FIGURES["ex1_q5"] = T(quadrillage(5, 5, 0, 0) + C1 + codes_poly(P1, s=0.22) + "".join(tiret(P1[k], P1[(k + 1) % 4], 1, "colD") for k in range(4)) + LET1,
                      ["4 côtés égaux,", "4 angles droits"], -0.25, x=1.25)

# ====================================================================== 5201 : rectangle 5 × 3
A2, B2, C2, D2 = rect4(0, 0, 5, 3)
N2 = noms((A2, B2, C2, D2))
FIGURES["en2"] = T(plan_rect(A2, B2, C2, D2, "5 cm", "3 cm"), ["le plan du rectangle"], -0.8, "otNavy", 2.5)
FIGURES["ex2_q1"] = T(seg(A2, B2, V, 2.2) + point(A2, "A", 225, 0.36) + point(B2, "B", 315, 0.36) + lg(A2, B2, "5 cm", V, -1, 0.35), ["AB = 5 cm"], -1.0, x=2.5)
FIGURES["ex2_q2"] = T(seg(A2, B2) + equerre(A2, 0, 2.4, 3.3) + seg(A2, D2, V, 2.2) + point(A2, "A", 225, 0.36) + point(B2, "B", 315, 0.36)
                      + point(D2, "D", 135, 0.36) + lg(A2, D2, "3 cm", V, 1, 0.35), ["AD = 3 cm, angle droit en A"], -0.85, x=2.5)
FIGURES["ex2_q3"] = T(seg(A2, B2) + seg(A2, D2) + equerre(B2, 90, 3.3, 2.4) + seg(B2, C2, V, 2.2) + N2 + lg(B2, C2, "3 cm", V, -1, 0.35),
                      ["BC = 3 cm, angle droit en B"], -0.85, x=2.5)
FIGURES["ex2_q4"] = T(seg(A2, B2) + seg(A2, D2) + seg(B2, C2) + seg(C2, D2, V, 2.2) + N2, ["je relie C et D"], -0.85, x=2.5)
FIGURES["ex2_q5"] = T(poly([A2, B2, C2, D2], fond="otSky") + codes_poly([A2, B2, C2, D2]) + N2 + lg(A2, B2, "5 cm", cote=-1, d=0.35)
                      + lg(C2, D2, "5 cm", cote=-1, d=0.35) + lg(B2, C2, "3 cm", cote=-1, d=0.35) + lg(D2, A2, "3 cm", cote=-1, d=0.35),
                      ["2 côtés de 5 cm, 2 de 3 cm,", "4 angles droits"], -0.85, x=2.5)

# ====================================================================== 5202 : compléter un rectangle 4 × 2
A3, B3, C3, D3 = rect4(0, 0, 4, 2)
N3 = noms((A3, B3, C3, D3))
DEB3 = seg(A3, B3) + seg(A3, D3) + code_droit(A3, B3, D3) + noms((A3, B3, D3), "ABD", (225, 315, 135))
FIGURES["en3"] = T(DEB3 + lg(A3, B3, "4 cm", cote=-1, d=0.35) + lg(A3, D3, "2 cm", cote=1, d=0.35), ["le début du rectangle"], -0.85, "otNavy", 2.0)
FIGURES["ex3_q1"] = T(seg(A3, B3, V, 2.4) + seg(A3, D3, V, 2.4) + code_droit(A3, B3, D3) + noms((A3, B3, D3), "ABD", (225, 315, 135)),
                      ["déjà tracés : AB et AD"], -0.85, x=2.0)
FIGURES["ex3_q2"] = T(DEB3 + seg(B3, C3, V, 1.8, True) + lg(B3, C3, "2 cm", V, -1, 0.35) + point(C3, "C", 45, 0.36), ["BC = AD = 2 cm"], -0.85, x=2.0)
FIGURES["ex3_q3"] = T(DEB3 + seg(B3, C3, "otMuted", 1.2, True) + seg(C3, D3, V, 1.8, True) + lg(C3, D3, "4 cm", V, -1, 0.35) + point(C3, "C", 45, 0.36),
                      ["CD = AB = 4 cm"], -0.85, x=2.0)
FIGURES["ex3_q4"] = T(DEB3 + equerre(B3, 90, 2.6, 1.8) + seg(B3, C3, V, 2.2) + point(C3, "C", 45, 0.36) + lg(B3, C3, "2 cm", V, -1, 0.35),
                      ["C : à 2 cm de B,", "à angle droit"], -0.85, x=2.0)
FIGURES["ex3_q5"] = T(poly([A3, B3, C3, D3], fond="otSky") + codes_poly([A3, B3, C3, D3]) + N3 + lg(A3, B3, "4 cm", cote=-1, d=0.35)
                      + lg(B3, C3, "2 cm", cote=-1, d=0.35), ["4 angles droits,", "4 cm et 2 cm"], -0.85, x=2.0)

# ====================================================================== 5203 : triangle rectangle 4 × 3
A4, B4, C4 = (0, 0), (4.0, 0), (0, 3.0)
N4 = noms((A4, B4, C4), "ABC", (225, 315, 135))
FIGURES["en4"] = T("".join(seg(p, q, "otMuted", 1.2, True) for p, q in ((A4, B4), (A4, C4), (B4, C4))) + code_droit(A4, B4, C4) + N4
                   + lg(A4, B4, "4 cm", cote=-1, d=0.35) + lg(A4, C4, "3 cm", cote=1, d=0.35), ["le plan du triangle"], -0.85, "otNavy", 2.0)
FIGURES["ex4_q1"] = T(seg(A4, B4, V, 2.2) + point(A4, "A", 225, 0.36) + point(B4, "B", 315, 0.36) + lg(A4, B4, "AB = 4 cm", V, -1, 0.35), [], 0)
FIGURES["ex4_q2"] = T(seg(A4, B4) + equerre(A4, 0, 2.4, 3.3) + point(A4, "A", 225, 0.36, col=V) + point(B4, "B", 315, 0.36), ["le coin droit sur A"],
                      -0.85, x=2.0)
FIGURES["ex4_q3"] = T(seg(A4, B4) + equerre(A4, 0, 2.4, 3.3) + seg(A4, C4, V, 2.2) + N4 + lg(A4, C4, "3 cm", V, 1, 0.35), ["C à 3 cm de A"], -0.85, x=2.0)
FIGURES["ex4_q4"] = T(seg(A4, B4) + seg(A4, C4) + seg(B4, C4, V, 2.2) + N4, ["je relie B et C"], -0.85, x=2.0)
FIGURES["ex4_q5"] = T(poly([A4, B4, C4], fond="otSky") + equerre(A4, 0, 1.5, 1.2) + code_droit(A4, B4, C4, 0.3) + N4, ["l’angle en A est droit"],
                      -0.85, x=2.0)

# ====================================================================== 5204 : carré de 3 cm et diagonale AC
A5, B5, C5, D5 = rect4(0, 0, 3, 3)
N5 = noms((A5, B5, C5, D5))
SQ5 = [A5, B5, C5, D5]
FIGURES["en5"] = T("".join(seg(SQ5[k], SQ5[(k + 1) % 4], "otMuted", 1.2, True) for k in range(4)) + seg(A5, C5, "otMuted", 1.2, True) + N5
                   + lg(A5, B5, "3 cm", cote=-1, d=0.35), ["carré de 3 cm", "et segment AC"], -0.85, "otNavy", 1.5)
FIGURES["ex5_q1"] = T(poly(SQ5, fond="otSky") + N5 + lg(A5, B5, "3 cm", cote=-1, d=0.35) + lg(B5, C5, "3 cm", cote=-1, d=0.35)
                      + lg(C5, D5, "3 cm", cote=-1, d=0.35) + lg(D5, A5, "3 cm", cote=-1, d=0.35), ["4 côtés de 3 cm"], -0.85, x=1.5)
FIGURES["ex5_q2"] = T(poly(SQ5, fond="otSky") + codes_poly(SQ5) + N5, ["les 4 angles droits"], -0.85, x=1.5)
FIGURES["ex5_q3"] = T(poly(SQ5, fond="otSky") + seg(A5, C5, V, 2.2) + point(A5, "A", 225, 0.36, col=V) + point(C5, "C", 45, 0.36, col=V)
                      + point(B5, "B", 315, 0.36) + point(D5, "D", 135, 0.36), ["je relie A et C"], -0.85, x=1.5)
FIGURES["ex5_q4"] = T(poly([A5, B5, C5], "otNavy", "colD!20") + poly([A5, C5, D5], "otNavy", "colG!20") + code_droit(B5, A5, C5) + code_droit(D5, C5, A5) + N5,
                      ["deux triangles", "rectangles"], -0.85, x=1.5)
FIGURES["ex5_q5"] = T(poly([A5, B5, C5], "otNavy", "colD!20") + poly([A5, C5, D5], "otNavy", "colG!20") + N5
                      + f"\\draw[fl,draw=colC] (2.3,0.5) .. controls (3.0,1.9) and (2.2,2.9) .. (0.8,2.4);\n", ["plié sur AC :", "ils se superposent"], -0.85, x=1.5)

# ====================================================================== 5205 : copier un triangle sur quadrillage (4 et 3 carreaux)
x6, y6 = 0.0, 0.0
TA6, TB6, TC6 = gp(x6, y6, 1, 1), gp(x6, y6, 5, 1), gp(x6, y6, 1, 4)
x6b = 3.5
TA6b, TB6b, TC6b = gp(x6b, y6, 1, 1), gp(x6b, y6, 5, 1), gp(x6b, y6, 1, 4)
MOD6 = quadrillage(6, 5, x6, y6) + poly([TA6, TB6, TC6], "otNavy", "otSky") + noms((TA6, TB6, TC6), "ABC", (225, 315, 135), st=GST)
FIGURES["en6"] = tikz(MOD6 + t(1.5, -0.15, "modèle", "a,text=otNavy", "north") + quadrillage(6, 5, x6b, y6) + point(TA6b, "A", 225, 0.36, st=GST)
                      + t(5.0, -0.15, "à reproduire", "a,text=otNavy", "north"))
FIGURES["ex6_q1"] = T(MOD6 + deplacement(TA6, 4, 0, txt=False), ["de A à B :", "4 carreaux"], -0.25, "colD", 1.5)
FIGURES["ex6_q2"] = T(MOD6 + f"\\draw[fl,draw=colG,line width=1.6pt] {_f(TA6)} -- {_f(TC6)};\n", ["de A à C :", "3 carreaux"], -0.25, "colG", 1.5)
FIGURES["ex6_q3"] = T(quadrillage(6, 5, 0, 0) + point(TA6, "A", 225, 0.36, st=GST) + deplacement(TA6, 4, 0) + point(TB6, "B", 315, 0.36, col=V, st=GST),
                      ["B : 4 carreaux", "à droite de A"], -0.25, x=1.5)
FIGURES["ex6_q4"] = T(quadrillage(6, 5, 0, 0) + seg(TA6, TB6) + f"\\draw[fl,draw=colG,line width=1.6pt] {_f(TA6)} -- {_f(TC6)};\n"
                      + seg(TB6, TC6, V, 2.2) + noms((TA6, TB6, TC6), "ABC", (225, 315, 135), st=GST), ["C : 3 carreaux en haut,", "puis je relie"], -0.25, x=1.5)
FIGURES["ex6_q5"] = tikz(MOD6 + t(1.5, -0.15, "modèle", "a,text=otNavy", "north") + quadrillage(6, 5, x6b, y6)
                         + poly([TA6b, TB6b, TC6b], V, "otGreenDark!10") + t(5.0, -0.15, "ma copie", "a,text=otGreenDark", "north")
                         + coche(5.0, -0.95, 0.9))

# ====================================================================== 5206 : rectangle 6 × 2 et cercle de centre A passant par D
A7, B7, C7, D7 = rect4(0, 0, 6, 2)
N7 = noms((A7, B7, C7, D7), angs=(225, 315, 45, 60))
R7 = [A7, B7, C7, D7]
FIGURES["en7"] = T(plan_rect(A7, B7, C7, D7, "6 cm", "2 cm") + f"\\draw[colG,line width=1.2pt,dash pattern=on 3pt off 2pt] {_f(A7)} circle (2.0);\n",
                   ["rectangle, puis cercle", "de centre A passant par D"], -2.25, "otNavy", 2.5)
FIGURES["ex7_q1"] = T(poly(R7, fond="otSky") + N7 + lg(A7, B7, "6 cm", cote=-1, d=0.35) + lg(B7, C7, "2 cm", cote=-1, d=0.35)
                      + lg(C7, D7, "6 cm", cote=-1, d=0.35) + lg(D7, A7, "2 cm", cote=-1, d=0.35), ["6 cm, 2 cm, 6 cm, 2 cm"], -0.85, x=3.0)
FIGURES["ex7_q2"] = T(poly(R7, fond="otSky") + codes_poly(R7) + N7, ["4 angles droits"], -0.85, x=3.0)
FIGURES["ex7_q3"] = T(poly(R7, fond="otSky") + compas(A7, D7, 1.5) + N7, ["la pointe sur A"], -0.85, x=3.0)
FIGURES["ex7_q4"] = T(poly(R7, fond="otSky") + compas(A7, D7, 1.5) + seg(A7, D7, "colG", 2.6) + N7 + lg(A7, D7, "2 cm", "colG", -1, 0.35),
                      ["ouverture : de A à D"], -0.85, x=3.0)
FIGURES["ex7_q5"] = T(poly(R7, fond="otSky") + codes_poly(R7) + f"\\draw[colG,line width=1.6pt] {_f(A7)} circle (2.0);\n" + N7,
                      ["rectangle contrôlé ;", "cercle de centre A par D"], -2.25, x=2.5)

# ====================================================================== 5207 : des côtés égaux, mais quels angles ?
L8 = [(1.5, 0), (3.0, 1.25), (1.5, 2.5), (0, 1.25)]          # 4 côtés égaux, angles presque droits : impossible à juger à l’œil
FIGURES["en8"] = T(poly(L8, fond="otSky") + "".join(tiret(L8[k], L8[(k + 1) % 4], 1) for k in range(4)), ["le tracé de Lina"], -0.3, "otNavy", 1.6)
FIGURES["ex8_q1"] = T(poly(L8, fond="otSky") + "".join(tiret(L8[k], L8[(k + 1) % 4], 1, V, 0.3) for k in range(4)), ["4 côtés de même longueur"], -0.3, x=1.6)
FIGURES["ex8_q2"] = T(poly(L8, fond="otSky") + "".join(t(*pol(L8[k], math.degrees(math.atan2(centre(L8)[1] - L8[k][1], centre(L8)[0] - L8[k][0])), 0.45),
                                                         "?", "moy,text=red!70!black") for k in range(4)),
                      ["les 4 angles droits ?"], -0.3, R_, 1.6)
FIGURES["ex8_q3"] = T(equerre((0, 0), 0, 3.0, 2.0), ["une équerre"], -0.3, "otNavy", 1.5)
FIGURES["ex8_q4"] = T(poly(L8, fond="red!6", col=R_) + croix(1.6, 1.3, 1.1), ["pas encore :", "angles non vérifiés"], -0.3, R_, 1.6)
SQ8 = tourne(rect_pts(0, 0, 1.9, 1.9), (0.95, 0.95), 28)
FIGURES["ex8_q5"] = T(poly(SQ8, fond="otSky") + codes_poly(SQ8, s=0.24) + "".join(tiret(SQ8[k], SQ8[(k + 1) % 4], 1) for k in range(4)),
                      ["4 angles droits vérifiés :", "c’est un carré"], min(q[1] for q in SQ8) - 0.3, x=0.95)

# ====================================================================== 5208 : dicter un rectangle 5 × 2
A9, B9, C9, D9 = rect4(0, 0, 5, 2)
N9 = noms((A9, B9, C9, D9))
R9 = [A9, B9, C9, D9]
FIGURES["en9"] = tikz(bulle(2.6, 1.3, "trace un rectangle\\\\de 5 cm sur 2 cm", w=4.6, h=1.45) + t(0.55, 0.15, "moi", "aG", "north")
                      + regle_bord((5.7, 0.9), (7.7, 0.9), 0.0, 0.5) + t(6.7, 0.25, "mon camarade", "aG", "north"))
FIGURES["ex9_q1"] = tikz(carte(1.2, 0, "5 cm", 2.2, 0.95, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
                         + carte(3.8, 0, "2 cm", 2.2, 0.95, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3))
FIGURES["ex9_q2"] = T(poly(R9, fond="otSky") + codes_poly(R9) + N9, ["et 4 angles droits"], -0.85, x=2.5)
FIGURES["ex9_q3"] = T(seg(A9, B9, V, 2.2) + point(A9, "A", 225, 0.36) + point(B9, "B", 315, 0.36) + lg(A9, B9, "5 cm", V, -1, 0.35), ["1. trace AB de 5 cm"],
                      -0.85, x=2.5)
FIGURES["ex9_q4"] = T(seg(A9, B9) + seg(A9, D9, V, 2.2) + seg(B9, C9, V, 2.2) + seg(C9, D9, V, 1.8, True) + code_droit(A9, B9, D9) + code_droit(B9, C9, A9)
                      + N9 + lg(A9, D9, "2 cm", V, 1, 0.35) + lg(B9, C9, "2 cm", V, -1, 0.35), ["2. deux côtés de 2 cm", "à angle droit, puis fermer"],
                      -0.85, x=2.5)
FIGURES["ex9_q5"] = tikz(poly(rect4(0, 0, 3.6, 1.44), fond="otSky") + t(1.8, -0.15, "le mien", "a,text=otNavy", "north")
                         + poly(rect4(4.2, 0, 3.6, 1.44), fond="otSky") + t(6.0, -0.15, "le sien", "a,text=otNavy", "north")
                         + t(3.9, -0.75, "mêmes mesures à la règle et à l’équerre", "a,text=otGreenDark", "north") + coche(3.9, 2.0, 0.9))

# ====================================================================== 6464 : compléter le carré de 4 cm
A10, B10, C10, D10 = rect4(0, 0, 4, 4)
DEB10 = seg(A10, B10) + seg(A10, D10) + code_droit(A10, B10, D10) + noms((A10, B10, D10), "ABD", (225, 315, 135))
FIGURES["en10"] = T(DEB10 + lg(A10, B10, "4 cm", cote=-1, d=0.35) + lg(A10, D10, "4 cm", cote=1, d=0.35), ["le début du carré"], -0.85, "otNavy", 2.0)
FIGURES["ex10_q1"] = T(DEB10 + seg(B10, C10, V, 1.8, True) + point(C10, "C", 45, 0.36) + lg(B10, C10, "4 cm", V, -1, 0.35), ["BC = 4 cm"], -0.85, x=2.0)
FIGURES["ex10_q2"] = T(DEB10 + seg(B10, C10, "otMuted", 1.2, True) + seg(C10, D10, V, 1.8, True) + point(C10, "C", 45, 0.36)
                       + lg(C10, D10, "4 cm", V, -1, 0.35), ["CD = 4 cm"], -0.85, x=2.0)
FIGURES["ex10_q3"] = T(DEB10 + equerre(B10, 90, 3.0, 2.2) + seg(B10, C10, V, 2.2) + point(C10, "C", 45, 0.36) + lg(B10, C10, "4 cm", V, -1, 0.35),
                       ["C : 4 cm au-dessus de B,", "angle droit en B"], -0.85, x=2.0)
SQ10 = [A10, B10, C10, D10]
FIGURES["ex10_q4"] = T(poly(SQ10, fond="otSky") + codes_poly(SQ10) + noms(SQ10), ["les 4 angles droits"], -0.85, x=2.0)
C10f = (4.0, 3.0)
FIGURES["ex10_q5"] = T(DEB10 + seg(B10, C10f, R_, 2.0) + point(C10f, "", 0, col=R_) + t(4.3, 1.5, "3 cm", "a,text=red!70!black", "west")
                       + croix(4.75, 3.0, 0.9) + seg(B10, C10, "otGreenDark", 1.0, True) + point(C10, "C", 45, 0.36, col=V),
                       ["non : BC doit", "mesurer 4 cm"], -0.85, R_, 2.0)
