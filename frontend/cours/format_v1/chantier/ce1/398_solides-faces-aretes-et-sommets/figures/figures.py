# -*- coding: utf-8 -*-
"""Figures « album » de la notion 398 « Solides : faces, arêtes et sommets » (CE1), refonte du 23/11.
Perspective cavalière : arêtes visibles en trait plein bleu nuit, arêtes cachées en tirets. Code couleur constant :
FACE = violet clair, ARÊTE = bleu épais, SOMMET = point rouge ; résultat en vert."""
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
NAVY = "otNavy"
DX, DY = 0.5, 0.38          # fuyante (par unité de profondeur)


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def sommets_pave(x, y, L, H, P):
    d = (DX * P, DY * P)
    A, B, C, D = (x, y), (x + L, y), (x + L, y + H), (x, y + H)
    A2, B2, C2, D2 = [(q[0] + d[0], q[1] + d[1]) for q in (A, B, C, D)]
    return A, B, C, D, A2, B2, C2, D2


def pave(x, y, L, H, P, faces=(), aretes=False, sommets=False, numeros=False, cachees=True, col_a="colD", fond=True, ep=1.5):
    """faces : sous-ensemble de {"avant", "dessus", "droite"} coloriées en violet ; aretes / sommets : mise en couleur."""
    A, B, C, D, A2, B2, C2, D2 = sommets_pave(x, y, L, H, P)
    o = ""
    if fond:
        o += poly([A, B, C, D], NAVY, "otSky", 0.01) + poly([D, C, C2, D2], NAVY, "otSky!60", 0.01) + poly([B, B2, C2, C], NAVY, "colD!20", 0.01)
    for nom, pts in (("avant", [A, B, C, D]), ("dessus", [D, C, C2, D2]), ("droite", [B, B2, C2, C])):
        if nom in faces:
            o += poly(pts, NAVY, "colG!35", 0.01)
    ca = col_a if aretes else NAVY
    epa = 2.4 if aretes else ep
    vis = [(A, B), (B, C), (C, D), (D, A), (D, D2), (C, C2), (B, B2), (D2, C2), (C2, B2)]
    cach = [(A, A2), (A2, B2), (A2, D2)]
    o += "".join(seg(p, q, ca, epa) for p, q in vis)
    if cachees:
        o += "".join(seg(p, q, ca, 1.2 if not aretes else 1.8, True) for p, q in cach)
    if sommets:
        for k, q in enumerate((A, B, C, D, A2, B2, C2, D2)):
            o += f"\\fill[{R_ if k != 4 else 'red!40'}] {_f(q)} circle (0.09);\n"
        if numeros:
            dec = [(-0.25, -0.22), (0.25, -0.22), (0.3, -0.2), (-0.28, 0.12), (-0.25, 0.2), (0.28, -0.12), (0.25, 0.22), (-0.25, 0.22)]
            for k, (q, dd) in enumerate(zip((A, B, C, D, A2, B2, C2, D2), dec)):
                o += t(q[0] + dd[0], q[1] + dd[1], str(k + 1), "petit,text=red!70!black")
    return o


def cube(x, y, a, **kw):
    return pave(x, y, a, a, a, **kw)


def pyramide(x, y, a, h, P=None, base=False, triangles=False, aretes=False, sommets=False, col_a="colD"):
    P = P if P is not None else a
    A, B = (x, y), (x + a, y)
    A2, B2 = (x + DX * P, y + DY * P), (x + a + DX * P, y + DY * P)
    S = ((A[0] + B2[0]) / 2, (A[1] + B2[1]) / 2 + h)
    o = ""
    if base:
        o += poly([A, B, B2, A2], NAVY, "colG!45", 0.01)
    f1, f2 = ("colD!30", "colD!45") if triangles else ("otSky", "colD!20")
    op = 0.55 if base else 1.0
    o += f"\\fill[{f1},fill opacity={op}] {_f(A)} -- {_f(B)} -- {_f(S)} -- cycle;\n"
    o += f"\\fill[{f2},fill opacity={op}] {_f(B)} -- {_f(B2)} -- {_f(S)} -- cycle;\n"
    ca = col_a if aretes else NAVY
    epa = 2.4 if aretes else 1.5
    o += "".join(seg(p, q, ca, epa) for p, q in ((A, B), (B, B2), (A, S), (B, S), (B2, S)))
    o += "".join(seg(p, q, ca, 1.2 if not aretes else 1.8, True) for p, q in ((A, A2), (A2, B2), (A2, S)))
    if sommets:
        for q in (A, B, B2, S):
            o += f"\\fill[{R_}] {_f(q)} circle (0.09);\n"
        o += f"\\fill[red!40] {_f(A2)} circle (0.09);\n"
    return o, (A, B, B2, A2, S)


def cylindre(cx, y, r, h, bases=False):
    ry = 0.32 * r
    f = "colG!35" if bases else "otSky!60"
    o = f"\\fill[otSky] ({cx - r:.3f},{y:.3f}) -- ({cx - r:.3f},{y + h:.3f}) -- ({cx + r:.3f},{y + h:.3f}) -- ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=-180,x radius={r:.3f},y radius={ry:.3f}] -- cycle;\n"
    if bases:
        o += f"\\fill[colG!35] ({cx:.3f},{y:.3f}) ellipse[x radius={r:.3f},y radius={ry:.3f}];\n"
    o += f"\\filldraw[fill={f},draw={NAVY},line width=1.5pt] ({cx:.3f},{y + h:.3f}) ellipse[x radius={r:.3f},y radius={ry:.3f}];\n"
    o += f"\\draw[{NAVY},line width=1.5pt] ({cx - r:.3f},{y:.3f}) -- ({cx - r:.3f},{y + h:.3f}) ({cx + r:.3f},{y:.3f}) -- ({cx + r:.3f},{y + h:.3f});\n"
    o += f"\\draw[{NAVY},line width=1.5pt] ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=-180,x radius={r:.3f},y radius={ry:.3f}];\n"
    o += f"\\draw[{NAVY},line width=1.1pt,dash pattern=on 3pt off 2pt] ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=180,x radius={r:.3f},y radius={ry:.3f}];\n"
    return o


def cone(cx, y, r, h):
    ry = 0.32 * r
    o = f"\\fill[otSky] ({cx - r:.3f},{y:.3f}) -- ({cx:.3f},{y + h:.3f}) -- ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=-180,x radius={r:.3f},y radius={ry:.3f}] -- cycle;\n"
    o += f"\\draw[{NAVY},line width=1.5pt] ({cx - r:.3f},{y:.3f}) -- ({cx:.3f},{y + h:.3f}) -- ({cx + r:.3f},{y:.3f});\n"
    o += f"\\draw[{NAVY},line width=1.5pt] ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=-180,x radius={r:.3f},y radius={ry:.3f}];\n"
    o += f"\\draw[{NAVY},line width=1.1pt,dash pattern=on 3pt off 2pt] ({cx + r:.3f},{y:.3f}) arc[start angle=0,end angle=180,x radius={r:.3f},y radius={ry:.3f}];\n"
    return o


def boule(cx, cy, r):
    o = f"\\shade[ball color=otSky] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"
    o += f"\\draw[{NAVY},line width=1.5pt] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"
    o += f"\\draw[{NAVY},line width=0.9pt] ({cx + r:.3f},{cy:.3f}) arc[start angle=0,end angle=-180,x radius={r:.3f},y radius={0.3 * r:.3f}];\n"
    o += f"\\draw[{NAVY},line width=0.8pt,dash pattern=on 3pt off 2pt] ({cx + r:.3f},{cy:.3f}) arc[start angle=0,end angle=180,x radius={r:.3f},y radius={0.3 * r:.3f}];\n"
    return o


def nom(x, y, txt, col=NAVY, st="a"):
    return t(x, y, txt, f"{st},text={col}", "north")


def squelette_cube(x, y, a, tige=None, boule_=None, trois=False):
    """Tiges marron (arêtes) et boules orange (sommets) ; tige / boule_ : indice mis en vert."""
    A, B, C, D, A2, B2, C2, D2 = sommets_pave(x, y, a, a, a)
    P = (A, B, C, D, A2, B2, C2, D2)
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    o = ""
    for k, (i, j) in enumerate(E):
        cl = V if (tige is not None and k == tige) or (trois and 2 in (i, j) and k in (1, 2, 10)) else "brown!70!black"
        o += seg(P[i], P[j], cl, 3.2 if cl == V else 2.4)
    for k, q in enumerate(P):
        cl = V if (boule_ is not None and k == boule_) or (trois and k == 2) else "otOrange!85"
        o += f"\\filldraw[fill={cl},draw=otInk!60,line width=0.6pt] {_f(q)} circle (0.15);\n"
    return o


def squelette_pyr(x, y, a, h, base=False, cotes=False, boules_base=False, boules_tout=False):
    P_ = a
    A, B = (x, y), (x + a, y)
    A2, B2 = (x + DX * P_, y + DY * P_), (x + a + DX * P_, y + DY * P_)
    S = ((A[0] + B2[0]) / 2, (A[1] + B2[1]) / 2 + h)
    o = ""
    for p, q in ((A, B), (B, B2), (B2, A2), (A2, A)):
        o += seg(p, q, V if base else "brown!70!black", 3.2 if base else 2.4)
    for p in (A, B, B2, A2):
        o += seg(p, S, "colG" if cotes else "brown!70!black", 3.2 if cotes else 2.4)
    for q in (A, B, B2, A2):
        cl = V if (boules_base or boules_tout) else "otOrange!85"
        o += f"\\filldraw[fill={cl},draw=otInk!60,line width=0.6pt] {_f(q)} circle (0.15);\n"
    cl = V if boules_tout else "otOrange!85"
    o += f"\\filldraw[fill={cl},draw=otInk!60,line width=0.6pt] {_f(S)} circle (0.15);\n"
    return o


# ====================================================================== cours
o = cube(0, 0, 1.6) + nom(1.2, -0.2, "cube") + pave(3.0, 0, 2.4, 1.2, 1.2) + nom(4.5, -0.2, "pavé droit")
o += pyramide(6.6, 0, 1.6, 2.0)[0] + nom(7.8, -0.2, "pyramide")
FIGURES["c_solides"] = tikz(o)
o = boule(0.9, 0.9, 0.9) + nom(0.9, -0.2, "boule") + cylindre(3.5, 0.3, 0.8, 1.5) + nom(3.5, -0.2, "cylindre") + cone(6.1, 0.3, 0.8, 1.9) + nom(6.1, -0.2, "cône")
FIGURES["c_ronds"] = tikz(o)
FIGURES["c_face"] = T(cube(0, 0, 2.0, faces=("avant",)), ["une face :", "une surface plate"], -0.25, "colG", 1.5)
FIGURES["c_arete"] = T(cube(0, 0, 2.0, aretes=True), ["une arête : là où", "deux faces se touchent"], -0.25, "colD", 1.5)
FIGURES["c_sommet"] = T(cube(0, 0, 2.0, sommets=True), ["un sommet : un coin", "où se rejoignent les arêtes"], -0.25, R_, 1.5)
o = cube(0, 0.2, 1.6)
o += carte(4.4, 1.75, "6 faces", 2.9, 0.75, "colG", "a,text=colG", 10) + carte(4.4, 0.85, "12 arêtes", 2.9, 0.75, "colD", "a,text=colD", 10)
o += carte(4.4, -0.05, "8 sommets", 2.9, 0.75, "red!70!black", "a,text=red!70!black", 7)
FIGURES["c_compter"] = tikz(o)
FIGURES["c_pave"] = T(pave(0, 0, 3.0, 1.4, 1.4, faces=("avant", "dessus", "droite")), ["pavé : 6 faces rectangulaires"], -0.25, "colG", 1.8)
p_, S_ = pyramide(0, 0, 2.0, 2.4, base=True)
FIGURES["c_pyramide"] = T(p_, ["pyramide à base carrée :", "5 faces, 5 sommets"], -0.25, NAVY, 1.5)
FIGURES["c_cache"] = T(pave(0, 0, 2.6, 1.4, 1.4), ["en tirets : les arêtes cachées"], -0.25, NAVY, 1.65)
o = cube(0, 0, 1.3, cachees=False) + "".join(f"\\fill[otInk] ({0.3 + 0.35 * i:.3f},{0.3 + 0.35 * j:.3f}) circle (0.08);\n" for i, j in ((0, 0), (1, 1), (2, 2)))
o += nom(0.9, -0.2, "dé : cube") + pave(2.5, 0, 2.2, 1.0, 0.9) + nom(3.6, -0.2, "boîte : pavé") + cylindre(7.0, 0.3, 0.6, 1.3) + nom(7.0, -0.2, "conserve :") + nom(7.0, -0.72, "cylindre")
FIGURES["c_objets"] = tikz(o)

# ====================================================================== 5209 : six solides
o = cube(0, 3.0, 1.3) + nom(0.95, 2.85, "A", st="moy") + pave(2.4, 3.0, 2.0, 1.0, 1.0) + nom(3.65, 2.85, "B", st="moy")
o += boule(6.4, 3.7, 0.75) + nom(6.4, 2.85, "C", st="moy")
o += cylindre(0.75, 0.3, 0.7, 1.3) + nom(0.75, -0.2, "D", st="moy") + cone(3.3, 0.3, 0.75, 1.7) + nom(3.3, -0.2, "E", st="moy")
o += pyramide(5.5, 0, 1.5, 1.8)[0] + nom(6.6, -0.2, "F", st="moy")
FIGURES["en1"] = tikz(o)
FIGURES["ex1_q1"] = tikz(cube(0, 0, 1.5) + nom(1.1, -0.2, "A : un cube", V) + pave(3.4, 0, 2.2, 1.1, 1.1) + nom(4.6, -0.2, "B : un pavé droit", V))
FIGURES["ex1_q2"] = T(boule(0, 0, 1.0), ["C : une boule"], -1.2, x=0.0)
FIGURES["ex1_q3"] = T(cylindre(0, 0, 0.9, 1.7), ["D : un cylindre"], -0.45, x=0.0)
FIGURES["ex1_q4"] = T(cone(0, 0, 0.9, 2.0), ["E : un cône"], -0.45, x=0.0)
p_, _ = pyramide(0, 0, 2.0, 2.3, base=True)
FIGURES["ex1_q5"] = T(p_, ["F : une pyramide", "à base carrée"], -0.25, x=1.4)

# ====================================================================== 5210 : compter sur un cube
FIGURES["en2"] = tikz(cube(0, 0, 2.0))
FIGURES["ex2_q1"] = T(cube(0, 0, 2.0, faces=("avant",)), ["une face : un carré"], -0.25, x=1.5)
FIGURES["ex2_q2"] = T(cube(0, 0, 2.0, faces=("avant", "dessus", "droite")), ["3 faces vues + 3 cachées", "= 6 faces"], -0.25, x=1.5)
FIGURES["ex2_q3"] = T(cube(0, 0, 2.0, aretes=True), ["12 arêtes"], -0.25, "colD", 1.5)
FIGURES["ex2_q4"] = T(cube(0, 0, 2.0, sommets=True, numeros=True), ["8 sommets"], -0.4, R_, 1.5)
o = cube(0, 0, 2.0)
A_, B_, C_, D_, A2_, B2_, C2_, D2_ = sommets_pave(0, 0, 2.0, 2.0, 2.0)
o += seg(A_, B_, V, 3.0) + seg(B_, C_, V, 3.0) + seg(C_, D_, V, 3.0) + "".join(coche((p[0] + q[0]) / 2 + 0.25, (p[1] + q[1]) / 2 + 0.25, 0.6) for p, q in ((A_, B_), (B_, C_)))
FIGURES["ex2_q5"] = T(o, ["je marque en vert", "ce que j’ai compté"], -0.25, x=1.5)

# ====================================================================== 5211 : compter sur un pavé droit
PV = (0, 0, 3.0, 1.4, 1.4)
FIGURES["en3"] = tikz(pave(*PV))
FIGURES["ex3_q1"] = T(pave(*PV, faces=("avant", "dessus")), ["des rectangles"], -0.25, "colG", 1.8)
FIGURES["ex3_q2"] = T(pave(*PV, faces=("avant", "dessus", "droite")), ["3 faces vues + 3 cachées", "= 6 faces"], -0.25, x=1.8)
FIGURES["ex3_q3"] = T(pave(*PV, aretes=True), ["12 arêtes"], -0.25, "colD", 1.8)
FIGURES["ex3_q4"] = T(pave(*PV, sommets=True, numeros=True), ["8 sommets"], -0.4, R_, 1.8)
FIGURES["ex3_q5"] = tikz(cube(0, 0, 1.5, faces=("avant", "dessus", "droite")) + nom(1.1, -0.2, "cube :") + nom(1.1, -0.72, "6 carrés égaux")
                         + pave(3.6, 0, 2.4, 1.0, 1.1, faces=("avant", "dessus", "droite")) + nom(5.1, -0.2, "pavé :") + nom(5.1, -0.72, "des rectangles"))

# ====================================================================== 5212 : faces d’une pyramide
FIGURES["en4"] = tikz(pyramide(0, 0, 2.2, 2.6)[0])
p_, (pA, pB, pB2, pA2, pS) = pyramide(0, 0, 2.2, 2.6, base=True)
FIGURES["ex4_q1"] = T(p_, ["la base : un carré"], -0.25, "colG", 1.6)
SQB = rect_pts(4.4, 0.4, 1.7, 1.7)
FIGURES["ex4_q2"] = T(p_ + f"\\draw[fl] (3.35,1.25) -- (3.85,1.25);\n" + poly(SQB, NAVY, "colG!45") + numeros_cotes(SQB, "colG", 0.3),
                      ["la base à plat :", "4 côtés"], -0.4, "colG", 2.6)
p2_, _ = pyramide(0, 0, 2.2, 2.6, triangles=True)
FIGURES["ex4_q3"] = T(p2_, ["4 faces triangulaires", "(2 vues, 2 cachées)"], -0.25, "colD", 1.6)
p3_, _ = pyramide(0, 0, 2.2, 2.6, base=True, triangles=True)
FIGURES["ex4_q4"] = T(p3_, ["4 triangles + 1 carré", "= 5 faces"], -0.25, x=1.6)
FIGURES["ex4_q5"] = T(p3_ + seg(pA, pB, R_, 2.4) + seg(pB, pB2, R_, 2.4), ["ne pas oublier", "la base carrée"], -0.25, R_, 1.6)

# ====================================================================== 5213 : squelette de cube
FIGURES["en5"] = tikz(squelette_cube(0, 0, 2.0))
FIGURES["ex5_q1"] = T(squelette_cube(0, 0, 2.0, tige=0), ["une tige = une arête"], -0.35, x=1.5)
FIGURES["ex5_q2"] = T(squelette_cube(0, 0, 2.0, boule_=0), ["une boule = un sommet"], -0.35, x=1.5)
FIGURES["ex5_q3"] = T(squelette_cube(0, 0, 2.0), ["12 tiges"], -0.35, "brown!70!black", 1.5)
FIGURES["ex5_q4"] = T(squelette_cube(0, 0, 2.0), ["8 boules"], -0.35, "otOrange!80!black", 1.5)
FIGURES["ex5_q5"] = T(squelette_cube(0, 0, 2.0, trois=True), ["3 tiges à chaque boule"], -0.35, x=1.5)

# ====================================================================== 5214 : patron d’une pyramide (carré de 4 cm, triangles de hauteur 4 cm, modèle réduit)
k6 = 0.4
a6 = 4 * k6
SQ = rect_pts(0, 0, a6, a6)
TRI6 = [[SQ[0], SQ[1], (a6 / 2, -a6)], [SQ[1], SQ[2], (2 * a6, a6 / 2)], [SQ[2], SQ[3], (a6 / 2, 2 * a6)], [SQ[3], SQ[0], (-a6, a6 / 2)]]


def patron(base=False, num=False, bords=False):
    o = poly(SQ, NAVY, "colG!35" if base else "otSky")
    for k, tr in enumerate(TRI6):
        o += poly(tr, NAVY, "colD!20")
        if num:
            c = centre(tr)
            o += t(c[0], c[1], str(k + 1), "a,text=colD")
    if bords:
        o += "".join(seg(tr[0], tr[1], V, 2.6) for tr in TRI6)
    return o


FIGURES["en6"] = T(patron(), ["modèle réduit : carré de 4 cm,", "triangles de hauteur 4 cm"], -1.85, NAVY, 0.8)
FIGURES["ex6_q1"] = T(patron(base=True), ["la base : le carré"], -1.85, "colG", 0.8)
FIGURES["ex6_q2"] = T(patron(num=True), ["4 triangles"], -1.85, "colD", 0.8)
FIGURES["ex6_q3"] = T(patron(bords=True), ["les bases des triangles", "contre les côtés du carré"], -1.85, x=0.8)
p6_, (qA, qB, qB2, qA2, qS) = pyramide(0, 0, 2.0, 2.4)
FIGURES["ex6_q4"] = T(p6_ + f"\\draw[{V},line width=1.6pt] {_f(qS)} circle (0.22);\n", ["les 4 pointes", "au sommet"], -0.25, x=1.4)
p6b_, _ = pyramide(0, 0, 2.0, 2.4, base=True)
FIGURES["ex6_q5"] = T(p6b_ + coche(2.9, 2.6, 1.0), ["un carré en base,", "4 triangles au sommet"], -0.25, x=1.4)

# ====================================================================== 5215 : boîte de conserve et balle
def conserve(cx, y, r=0.8, h=1.6, bases=False):
    return cylindre(cx, y, r, h, bases) + f"\\draw[colC,line width=4pt] ({cx - r:.3f},{y + 0.55 * h:.3f}) arc[start angle=180,end angle=360,x radius={r:.3f},y radius={0.32 * r:.3f}];\n"


FIGURES["en7"] = tikz(conserve(1.0, 0.3) + nom(1.0, -0.2, "boîte de conserve") + boule(4.6, 1.1, 0.9) + nom(4.6, -0.2, "balle pleine"))
FIGURES["ex7_q1"] = T(conserve(0, 0), ["un cylindre"], -0.45)
FIGURES["ex7_q2"] = T(boule(0, 0, 1.0), ["une boule"], -1.2)
FIGURES["ex7_q3"] = T(boule(0, 0, 1.0), ["aucune face plate"], -1.2, R_)
FIGURES["ex7_q4"] = T(conserve(0, 0, bases=True), ["2 bases plates :", "des disques"], -0.45, "colG")
FIGURES["ex7_q5"] = tikz(conserve(1.0, 0.3) + nom(1.0, -0.2, "cylindre", V, "moy") + boule(4.6, 1.1, 0.9) + nom(4.6, -0.2, "boule", V, "moy")
                         + t(2.8, -0.95, "formes différentes", "a,text=otNavy", "north"))

# ====================================================================== 5216 : ce que le dessin cache
PV8 = (0, 0, 3.0, 1.4, 1.4)
FIGURES["en8"] = T(pave(*PV8, cachees=False), ["on voit 3 faces"], -0.25, NAVY, 1.8)
FIGURES["ex8_q1"] = T(pave(*PV8), ["le pavé réel :", "6 faces"], -0.25, x=1.8)
FIGURES["ex8_q2"] = T(pave(*PV8, faces=("avant", "dessus", "droite"), cachees=False), ["3 faces vues"], -0.25, "colG", 1.8)
A8, B8, C8, D8, A28, B28, C28, D28 = sommets_pave(*PV8)
o = pave(*PV8) + f"\\fill[red!12,fill opacity=0.8] {_f(A8)} -- {_f(A28)} -- {_f(B28)} -- {_f(B8)} -- cycle;\n"
o += f"\\fill[red!12,fill opacity=0.8] {_f(A8)} -- {_f(A28)} -- {_f(D28)} -- {_f(D8)} -- cycle;\n" + pave(*PV8, fond=False)
FIGURES["ex8_q3"] = T(o, ["3 faces cachées", "(derrière, dessous, à gauche)"], -0.25, R_, 1.8)
FIGURES["ex8_q4"] = T(pave(*PV8), ["elles existent :", "on ne les voit pas"], -0.25, x=1.8)
FIGURES["ex8_q5"] = T(pave(*PV8) + f"\\draw[fl,draw=colC,line width=1.6pt] (4.1,0.3) .. controls (4.9,1.0) and (4.9,1.8) .. (4.1,2.3);\n",
                      ["je tourne la boîte", "pour voir les 6 faces"], -0.25, x=2.2)

# ====================================================================== 5217 : trois cubes
a9 = 1.2


def tas(gauche=True, ok_=None, col_haut=None):
    o = cube(0, 0, a9, cachees=False) + cube(a9, 0, a9, cachees=False)
    xh = 0 if gauche else a9
    o += cube(xh, a9, a9, faces=("avant", "dessus", "droite") if col_haut else (), cachees=False)
    return o


FIGURES["en9"] = T(tas(), ["le modèle"], -0.25, NAVY, 1.4)
FIGURES["ex9_q1"] = T(cube(0, 0, a9, cachees=False) + cube(2.0, 0, a9, cachees=False) + cube(4.0, 0, a9, cachees=False), ["3 cubes"], -0.25, x=2.6)
FIGURES["ex9_q2"] = T(cube(0, 0, a9, cachees=False) + cube(a9, 0, a9, cachees=False), ["deux cubes côte à côte"], -0.25, x=1.4)
FIGURES["ex9_q3"] = T(tas(col_haut=True), ["le troisième", "sur celui de gauche"], -0.25, "colG", 1.4)
FIGURES["ex9_q4"] = T(tas(gauche=False, col_haut=True) + croix(3.4, 2.4, 1.1), ["à droite :", "ce n’est plus le modèle"], -0.25, R_, 1.4)
FIGURES["ex9_q5"] = tikz(tas() + nom(1.4, -0.2, "modèle") + "\\begin{scope}[xshift=4.2cm]\n" + tas() + "\\end{scope}\n"
                         + nom(5.6, -0.2, "copie") + coche(3.6, 2.9, 1.0))

# ====================================================================== 6477 : squelette d’une pyramide
FIGURES["en10"] = tikz(squelette_pyr(0, 0, 2.2, 2.5))
FIGURES["ex10_q1"] = T(squelette_pyr(0, 0, 2.2, 2.5, base=True), ["4 tiges autour", "de la base"], -0.35, x=1.6)
FIGURES["ex10_q2"] = T(squelette_pyr(0, 0, 2.2, 2.5, cotes=True), ["4 tiges vers", "la pointe"], -0.35, "colG", 1.6)
FIGURES["ex10_q3"] = T(squelette_pyr(0, 0, 2.2, 2.5, base=True, cotes=True), ["4 + 4 = 8 tiges"], -0.35, x=1.6)
FIGURES["ex10_q4"] = T(squelette_pyr(0, 0, 2.2, 2.5, boules_base=True), ["4 boules", "pour la base"], -0.35, x=1.6)
FIGURES["ex10_q5"] = T(squelette_pyr(0, 0, 2.2, 2.5, boules_tout=True), ["4 + 1 = 5 boules"], -0.35, x=1.6)
