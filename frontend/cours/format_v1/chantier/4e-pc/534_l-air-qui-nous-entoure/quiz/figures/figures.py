# -*- coding: utf-8 -*-
r"""Figures du quiz « L'air qui nous entoure » (physique-chimie 4e, notion 534).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Molécules de l'air, cuve à eau, balance, ballon, casserole repris du cours (../../figures/figures.py).
Rigueur : une bille = une molécule ; air = environ 4 molécules de diazote pour 1 de dioxygène, partout et à toute
altitude ; gaz : molécules éloignées dans tout le récipient ; un récipient fermé garde les MÊMES molécules (positions
transformées, nombres relus par verif_quiz.py dans COMPTES) ; plus de molécules par litre = plus de chocs = pression
plus grande ; nombres de molécules proportionnels aux pressions ou aux solubilités comparées. Valeurs définies une fois
(DONNEES). Énoncés sans vert et sans la réponse ; aucun texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig534_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
COMPTES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"
N2C, O2C, AUT = _c.DIAZOTE, _c.DIOXYGENE, _c.CO2_
R = _c.R

# Données relues par verif_quiz.py
DONNEES = {
    "altitudes": [(0, "bord de mer", 1013), (500, "village", 955), (1500, "", 846), (2500, "lac", 747), (3500, "", 658)],
    "c1": {0: 1013, 5500: 505},
    "c2": [("mer Morte", -430), ("plage", 0), ("Chamonix", 1035), ("pic du Midi", 2877)],
    "c5": {12: 10.8, 22: 8.7},
    "manometre": 6.5,
    "b5": (1100, 1800),
    "x7": {6: 12.45, 25: 8.26},          # mg/L de dioxygène au plus (eau au contact de l'air, pression normale)
}


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def vchaine(items, ops, larg=4.6, dy=1.15):
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches vertes, opération à droite."""
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, vert=(k == len(items) - 1))
    for k, op in enumerate(ops):
        y0, y1 = -dy * k - 0.32, -dy * (k + 1) + 0.32
        s += fleche(0, y0, 0, y1, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
        s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def dans_disque(n, cx, cy, rint, graine, dmin=0.42):
    """n molécules éloignées les unes des autres dans un disque de rayon rint (centres)."""
    rnd = random.Random(graine)
    for _ in range(400):
        pts = []
        for _ in range(4000):
            if len(pts) == n:
                break
            a, rr = rnd.uniform(0, 2 * math.pi), rint * math.sqrt(rnd.random())
            p = (cx + rr * math.cos(a), cy + rr * math.sin(a))
            if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= dmin for q in pts):
                pts.append(p)
        if len(pts) == n:
            return pts
    raise AssertionError("place insuffisante")


def chocs(pts, paroi, seuil=0.55):
    """Flèches orange vers la paroi la plus proche (choc) ; paroi(p) -> (ux, uy, distance)."""
    s = ""
    for px, py in pts:
        ux, uy, d = paroi((px, py))
        if d < seuil and d - R - 0.06 >= 0.145:
            s += f"\\draw[agit] ({f(px + ux * (R + 0.03))},{f(py + uy * (R + 0.03))}) -- ({f(px + ux * (d - 0.03))},{f(py + uy * (d - 0.03))});\n"
    return s


def paroi_disque(cx, cy, rr):
    def p(q):
        dx, dy = q[0] - cx, q[1] - cy
        n = math.hypot(dx, dy) or 1e-9
        return dx / n, dy / n, rr - n
    return p


def paroi_boite(x0, y0, x1, y1):
    def p(q):
        d = {(-1, 0): q[0] - x0, (1, 0): x1 - q[0], (0, -1): q[1] - y0, (0, 1): y1 - q[1]}
        (ux, uy), dist = min(d.items(), key=lambda kv: kv[1])
        return ux, uy, dist
    return p


def molecules_air(n2, o2):
    return _c.billes(n2, R, N2C) + _c.billes(o2, R, O2C)


def legende(x, y, pas=0.5):
    return (_c.bille(x, y, R, N2C) + noeud(x + 0.2, y, "diazote", "leg", "west")
            + _c.bille(x, y - pas, R, O2C) + noeud(x + 0.2, y - pas, "dioxygène", "leg", "west"))


# ====================================================================== QUIZ 1 : composition et masse
def a1():
    s, k = "", 0
    cols = [N2C] * 78 + [O2C] * 21 + [AUT]
    for i in range(10):
        for j in range(10):
            s += (f"\\filldraw[fill={cols[k]},draw=white,line width=0.6pt] ({f(0.27 * j)},{f(2.7 - 0.27 * (i + 1))}) "
                  f"rectangle ({f(0.27 * (j + 1))},{f(2.7 - 0.27 * i)});\n")
            k += 1
    for t, (c, txt, st) in enumerate(((N2C, "diazote : $78$ \\%", LV), (O2C, "dioxygène : $21$ \\%", "leg"),
                                      (AUT, "autres gaz : $1$ \\%", "leg"))):
        y = 2.45 - 0.55 * t
        s += f"\\filldraw[fill={c},draw=white] (3.0,{f(y - 0.12)}) rectangle (3.24,{f(y + 0.12)});\n"
        s += noeud(3.35, y, txt, st, "west")
    s += notes(2.95, 0.75, [("$1$ carré $= 1$ \\%", LG)])
    s += notes(-0.1, -0.15, [("le diazote : presque $4$ cinquièmes de l’air,", LV), ("c’est le gaz le plus abondant.", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()

_A2_N, _A2_O = _c.air_pts(4, 16, 0.0, 0.0, 3.0, 2.0, 170, dmin=0.47)
_A2_PTS = _A2_N + _A2_O


def a2(corrige):
    s = _c.boite_fermee(0, 0, 3.0, 2.0)
    if not corrige:
        s += molecules_air(_A2_N, _A2_O) + legende(3.4, 1.3)
        COMPTES["a2_enonce"] = (len(_A2_N), len(_A2_O))
        return fig(s)
    s += molecules_air(_A2_N, _A2_O) + noeud(1.5, -0.08, "le dessin : $4$ diazote, $16$ dioxygène", LO, "north")
    # même dessin, couleurs remises dans le bon rapport : 16 diazote, 4 dioxygène (mêmes places)
    y0 = -3.1
    s += _c.boite_fermee(0, y0, 3.0, 2.0)
    n2 = [(x, y + y0) for x, y in _A2_O]
    o2 = [(x, y + y0) for x, y in _A2_N]
    s += molecules_air(n2, o2) + noeud(1.5, y0 - 0.08, "l’air : $16$ diazote, $4$ dioxygène", LV, "north")
    s += legende(3.4, 1.3) + notes(3.25, y0 + 1.75, [("$4$ diazote", LV), ("pour $1$", LV), ("dioxygène", LV)])
    COMPTES["a2_corrige"] = (len(n2), len(o2))
    return fig(s)


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)

FIGURES["a3_corrige"] = fig(vchaine(["$450$ L d’air", "$450 \\times 0{,}21 = 94{,}5$ L", "$94{,}5$ L de dioxygène"],
                                    ["$21$ \\% $= 0{,}21$", "même unité : le litre"], larg=4.2))


def a4():
    code, yg = _c.recueil(120, v_max=250, lecture=False, cours=False)
    s = code + f"\\draw[{VD},line width=0.8pt] (2.92,{f(yg)}) -- (3.25,{f(yg + 0.45)});\n"
    s += noeud(3.27, yg + 0.45, "$120$ mL\\\\de gaz", LV, "west")
    s += noeud(1.9, -0.06, "cuve à eau", LG, "north")
    s += notes(-1.75, -0.6, [("1. remplir d’eau l’éprouvette ;", LV), ("2. la retourner dans la cuve ;", LV),
                             ("3. amener le gaz avec le tube ;", LV), ("4. lire le volume (zéro en haut).", LV)])
    return fig(s)


FIGURES["a4_corrige"] = a4()

FIGURES["a5_corrige"] = fig(vchaine(["$5 \\times 4 \\times 2{,}4 = 48$ m³", "$48$ m³ $= 48\\,000$ L",
                                     "$48\\,000 \\times 1{,}2 = 57\\,600$ g", "$57{,}6$ kg"],
                                    ["$1$ m³ $= 1\\,000$ L", "$1$ L d’air : $1{,}2$ g", "$1$ kg $= 1\\,000$ g"], larg=4.4))

# ====================================================================== QUIZ 2 : compressibilité et pression
# b1 : placées à la main ; les 5 premières vont heurter la paroi la plus proche (gauche, haut, droite, bas, bas)
_B1 = [(0.55, 1.35), (1.45, 1.5), (2.45, 1.0), (0.9, 0.5), (2.0, 0.45),
       (1.05, 1.0), (1.75, 0.95), (2.4, 1.65), (0.35, 0.35), (2.7, 0.35)]


def b1():
    s = _c.boite_fermee(0, 0, 3.0, 2.0) + _c.billes(_B1, R, N2C) + chocs(_B1[:5], paroi_boite(0, 0, 3.0, 2.0), seuil=0.7)
    s += notes(3.25, 1.9, [("flèches :", LG), ("molécules qui", LG), ("vont heurter", LG), ("une paroi", LG)])
    s += notes(-0.1, -0.15, [("les chocs des molécules sur les parois", LV), ("font la pression du gaz.", LV)])
    COMPTES["b1"] = len(_B1)
    return fig(s)


FIGURES["b1_corrige"] = b1()


def manometre(v, corrige):
    """Cadran de 0 à 10 bar sur 270° ; aiguille à v bar."""
    ang = lambda u: math.radians(225 - 27 * u)  # noqa: E731
    s = "\\filldraw[fill=otInk!18,draw=otInk!70,line width=0.8pt] (0,0) circle (1.45);\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (0,0) circle (1.3);\n"
    for k in range(21):
        u = k / 2
        r0 = 1.12 if k % 2 == 0 else 1.2
        a = ang(u)
        s += f"\\draw[otInk!80,line width={0.7 if k % 2 == 0 else 0.45}pt] ({f(r0 * math.cos(a))},{f(r0 * math.sin(a))}) -- ({f(1.3 * math.cos(a))},{f(1.3 * math.sin(a))});\n"
        if k % 4 == 0:
            s += noeud(0.9 * math.cos(a), 0.9 * math.sin(a), f"${int(u)}$", "legP")
    s += noeud(0, -0.62, "bar", "legP")
    a = ang(v)
    col = VD if corrige else "red!70!black"
    s += f"\\draw[{col},line width=1.3pt,-{{Stealth[length=2.2mm]}}] (0,0) -- ({f(1.05 * math.cos(a))},{f(1.05 * math.sin(a))});\n"
    s += "\\filldraw[fill=otInk!70,draw=otInk] (0,0) circle (0.07);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.15,-1.45) rectangle (0.15,-1.85);\n"
    return s


FIGURES["b2_enonce"] = fig(manometre(DONNEES["manometre"], False))
FIGURES["b2_corrige"] = fig(manometre(DONNEES["manometre"], True)
                            + notes(1.75, 1.0, [("aiguille entre $6$ et $7$,", LV), ("au milieu :", LV),
                                                ("$6{,}5$ bar ;", LV), ("$6{,}5 \\times 1\\,000$", LV), ("$= 6\\,500$ hPa.", LV)]))

# b3 : le ballon de gymnastique, rond puis aplati (mêmes molécules, abscisses × KX, ordonnées × KY)
KX, KY = 1.12, 0.8
_B3 = dans_disque(9, 0, 0, 1.0 - R - 0.06, 1, dmin=0.5)


def b3():
    s = "\\draw[otOrange!70!black,line width=1pt] (0,0) circle (1.0);\n" + _c.billes(_B3, R, N2C)
    s += noeud(0, -1.1, "avant", LG, "north")
    cx = 3.6
    pts = [(cx + x * KX, y * KY) for x, y in _B3]
    s += f"\\draw[otOrange!70!black,line width=1pt] ({cx},0) ellipse ({KX} and {KY});\n" + _c.billes(pts, R, N2C)
    s += fleche(cx, 1.55, cx, KY + 0.08, "flR") + noeud(cx + 0.12, 1.3, "on s’assoit", "legR", "west")
    s += noeud(cx, -KY - 0.1, "après : volume plus petit", LG, "north")
    s += notes(-1.0, -1.65, [("les mêmes molécules, plus serrées :", LV), ("plus de chocs sur la paroi,", LV),
                             ("la pression augmente.", LV)])
    COMPTES["b3"] = (len(_B3), len(pts))
    COMPTES["b3_pts"] = pts
    return fig(s)


FIGURES["b3_corrige"] = b3()

_t, _w, _b = tableau([["situation", "ce qui change", "pression"],
                      ["pomper\\\\de l’air", "plus de\\\\molécules", "augmente"],
                      ["enfoncer\\\\le piston", "volume\\\\plus petit", "augmente"],
                      ["ouvrir\\\\la valve", "moins de\\\\molécules", "diminue"],
                      ["tirer\\\\le piston", "volume\\\\plus grand", "diminue"]],
                     [2.2, 2.6, 2.1], h=0.88, verts={(i, 1) for i in range(1, 5)} | {(i, 2) for i in range(1, 5)})
FIGURES["b4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("plus de molécules par litre :", LG), ("plus de chocs, pression plus grande.", LG)]))

_B5 = dans_disque(10, 0, 0, 1.0 - R - 0.06, 2, dmin=0.45)


def b5():
    p0, p1 = DONNEES["b5"]
    n0 = 6
    s = ""
    for k, (cx, pts, txt, st) in enumerate(((0, _B5[:n0], f"$1\\,100$ hPa :\\\\${n0}$ molécules", LG),
                                            (3.6, _B5, f"$1\\,800$ hPa $= 1{{,}}8$ bar :\\\\${len(_B5)}$ molécules", LV))):
        q = [(x + cx, y) for x, y in pts]
        s += f"\\draw[otInk!75,line width=1pt] ({cx},0) circle (1.0);\n" + _c.billes(q, R, N2C)
        s += chocs(q, paroi_disque(cx, 0, 1.0), seuil=0.5)
        s += noeud(cx, -1.1, txt, st, "north")
    s += fleche(1.2, 0, 2.4, 0, "flR") + noeud(1.8, 0.1, "pompe", "legR", "south")
    s += notes(-1.0, -2.25, [("même volume, plus de molécules :", LV), ("plus de chocs, pression plus grande.", LV)])
    COMPTES["b5"] = (n0, len(_B5))
    return fig(s)


FIGURES["b5_corrige"] = b5()

# ====================================================================== QUIZ 3 : pression atmosphérique et gaz dissous
_C1_N, _C1_O = _c.air_pts(8, 2, 0, 0, 2.2, 2.2, 2, dmin=0.5)


def c1():
    s = ""
    hauts = DONNEES["c1"]
    k0 = 0.5                                       # à 5 500 m, la moitié des molécules (505 ≈ 1 013 ÷ 2)
    n2_h = _C1_N[:round(len(_C1_N) * k0)]
    o2_h = _C1_O[:round(len(_C1_O) * k0)]
    for cx, n2, o2, alt in ((0, _C1_N, _C1_O, 0), (4.2, n2_h, o2_h, 5500)):
        s += _c.boite_fermee(cx, 0, 2.2, 2.2) + molecules_air([(x + cx, y) for x, y in n2], [(x + cx, y) for x, y in o2])
        alt_t = "$0$ m" if alt == 0 else "$5\\,500$ m"
        p = f"{hauts[alt]:,}".replace(",", "\\,")
        s += noeud(cx + 1.1, -0.08, f"{alt_t} : ${p}$ hPa", LV if alt else LG, "north")
    s += fleche(2.4, 1.1, 4.0, 1.1, "flN") + noeud(3.2, 1.2, "on monte", "legN", "south")
    s += notes(-0.1, -0.7, [("en altitude, moins de molécules par litre :", LV), ("moins de chocs, pression plus faible.", LV)])
    COMPTES["c1"] = ((len(_C1_N), len(_C1_O)), (len(n2_h), len(o2_h)))
    return fig(s)


FIGURES["c1_corrige"] = c1()


def c2():
    ech = 0.001                                    # cm par mètre
    s = fleche(0, -0.75, 0, 3.35, "otMuted,line width=0.7pt,-{Stealth[length=2mm]}") + noeud(0, 3.4, "altitude", LG, "south")
    for k, (nom, h) in enumerate(sorted(DONNEES["c2"], key=lambda t: t[1])):
        y = h * ech
        s += f"\\fill[{VD}] (0,{f(y)}) circle (2.2pt);\n"
        hh = f"{abs(h):,}".replace(",", "\\,")
        s += noeud(0.25, y, f"{k + 1}. {nom} (${'-' if h < 0 else ''}{hh}$ m)", LV, "west")
    s += f"\\draw[{VD},line width=1pt,-{{Stealth[length=2.4mm]}}] (-0.6,3.0) -- (-0.6,-0.45);\n"
    s += noeud(-0.72, 1.3, "pression\\\\plus forte", LV, "east")
    return fig(s)


FIGURES["c2_corrige"] = c2()

FIGURES["c3_corrige"] = fig(vchaine(["$11{,}3$ mg dans $1$ L", "$400 \\times 11{,}3 = 4\\,520$ mg", "$4{,}52$ g"],
                                    ["pour $400$ L : $\\times\\ 400$", "$1$ g $= 1\\,000$ mg"], larg=4.2))


def c4():
    s = _c.casserole(0, 0, larg=2.2, haut=1.1, eau=0.8)
    for x, y, r in ((-0.95, 0.12, 0.035), (-0.6, 0.08, 0.03), (-0.2, 0.09, 0.04), (0.25, 0.08, 0.03), (0.7, 0.09, 0.035),
                    (0.96, 0.25, 0.035), (-0.97, 0.45, 0.03), (0.97, 0.55, 0.03), (-0.97, 0.66, 0.035)):
        s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({f(x)},{f(y)}) circle ({r});\n"
    s += f"\\draw[rappel] (1.0,0.28) -- (1.5,0.4);\n" + noeud(1.52, 0.4, "petites bulles au fond\\\\et sur les parois", LG, "west")
    s += notes(-1.3, -0.75, [("bien avant $100$ °C : l’eau qui chauffe", LV), ("garde moins de gaz dissous ; le gaz", LV),
                             ("en trop forme ces petites bulles.", LV)])
    return fig(s)


FIGURES["c4_corrige"] = c4()


def riviere():
    s = f"\\fill[{_c.EAU}] (0,0) rectangle (6.4,0.8);\n"
    s += "\\draw[cyan!50!black,line width=0.6pt] (0,0) -- (6.4,0);\n\\draw[cyan!50!black,line width=0.6pt] (0,0.8) -- (6.4,0.8);\n"
    s += fleche(0.3, 0.4, 1.5, 0.4, "flB") + noeud(0.9, -0.08, "courant", "legB", "north")
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (2.45,1.15) rectangle (3.95,1.95);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] (3.45,1.95) rectangle (3.7,2.45);\n"
    s += noeud(3.2, 1.55, "centrale", "legP")
    s += "\\draw[red!60!black,line width=1.4pt] (3.2,1.15) -- (3.2,0.85);\n"
    s += f"\\fill[red!25,opacity=0.8] (3.25,0.05) rectangle (6.35,0.75);\n"
    s += noeud(1.2, 1.05, "amont : $12$ °C", "leg", "south")
    s += noeud(5.1, 1.05, "aval : $22$ °C", "leg", "south")
    return s


FIGURES["c5_enonce"] = fig(riviere())

_C5 = DONNEES["c5"]


def c5():
    k = 0.22
    s = ""
    for x, t, col, st in ((0.6, 12, "cyan!45!blue!55", "leg"), (2.4, 22, "red!45", "leg")):
        h = _C5[t] * k
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.6pt] ({f(x - 0.4)},0) rectangle ({f(x + 0.4)},{f(h)});\n"
        s += noeud(x, -0.08, ("amont" if t == 12 else "aval") + f"\\\\${t}$ °C\\\\${_c.fr(_C5[t])}$ mg/L", st, "north")
    s += "\\draw[otMuted,line width=0.6pt] (-0.1,0) -- (3.1,0);\n"
    h1, h2 = _C5[12] * k, _C5[22] * k
    s += f"\\draw[{VD},line width=0.9pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (3.15,{f(h2)}) -- (3.15,{f(h1)});\n"
    s += f"\\draw[{VD},line width=0.5pt,dash pattern=on 2pt off 1.5pt] (1.0,{f(h1)}) -- (3.15,{f(h1)});\n"
    s += noeud(3.3, (h1 + h2) / 2, "$-2{,}1$ mg/L", LV, "west")
    s += notes(-0.1, -1.6, [("l’eau plus chaude garde", LV), ("moins de dioxygène ;", LV),
                            ("$1\\,000 \\times 8{,}7 = 8\\,700$ mg $= 8{,}7$ g ;", LV),
                            ("le gaz dissous est invisible.", LG)])
    return fig(s)


FIGURES["c5_corrige"] = c5()

# ====================================================================== épreuve : de la mer au lac de montagne
_ALT = DONNEES["altitudes"]


def _tab_alt(verts=(), oranges=()):
    lignes = [["altitude", "lieu", "pression"]]
    for h, lieu, p in _ALT:
        hh = f"{h:,}".replace(",", "\\,")
        pp = f"{p:,}".replace(",", "\\,")
        lignes.append([f"${hh}$ m", lieu or "—", f"${pp}$ hPa"])
    return tableau(lignes, [1.9, 2.4, 2.2], h=0.5, verts=verts, oranges=oranges)


_t, _w, _b = _tab_alt()
FIGURES["x_contexte"] = fig(_t)

_X1_N, _X1_O = _c.air_pts(20, 5, 0, 0, 3.0, 2.2, 144, dmin=0.42)


def x1():
    s = _c.boite_fermee(0, 0, 3.0, 2.2) + molecules_air(_X1_N, _X1_O) + legende(3.35, 1.4)
    s += notes(-0.1, -0.15, [("$25 \\div 5 = 5$ : $5$ molécules de dioxygène", LV), ("et $20$ de diazote ($4$ pour $1$).", LV)])
    COMPTES["x1"] = (len(_X1_N), len(_X1_O))
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = _c.ballon_foot(0, 1.19, col="white") + _c.balance(0, 0, "$m_1$", "avant")
    s += _c.ballon_foot(3.6, 1.19, col="white") + _c.balance(3.6, 0, "$m_2$", "après", col=VD)
    s += _c.pompe(1.8, 0.0)
    s += "\\draw[otInk!70,line width=1.2pt] (1.92,0.45) .. controls (2.4,0.45) and (2.42,0.9) .. (2.35,1.22);\n"
    s += "\\draw[otInk!85,line width=2.2pt] (2.35,1.2) -- (2.33,1.38);\n"
    s += notes(-1.0, -0.65, [("$m_2$ est plus grand que $m_1$ :", LV), ("l’air ajouté a une masse.", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x2()

FIGURES["x3_corrige"] = fig(vchaine(["$1$ L d’air : $1{,}2$ g", "$4{,}5 \\times 1{,}2 = 5{,}4$ g"],
                                    ["pour $4{,}5$ L : $\\times\\ 4{,}5$"], larg=4.0))

KB = 1.3                                           # le ballon de baudruche au lac : dimensions × 1,3
_X4 = dans_disque(8, 0, 0, 0.75 - R - 0.05, 3, dmin=0.36)


def ballon_baudruche(cx, cy, r):
    s = f"\\filldraw[fill=red!12,draw=red!55!black,line width=0.9pt] ({f(cx)},{f(cy)}) circle ({f(r)});\n"
    s += f"\\filldraw[fill=red!45,draw=red!55!black,line width=0.6pt] ({f(cx - 0.08)},{f(cy - r - 0.12)}) -- ({f(cx + 0.08)},{f(cy - r - 0.12)}) -- ({f(cx)},{f(cy - r + 0.01)}) -- cycle;\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(cx)},{f(cy - r - 0.12)}) .. controls ({f(cx - 0.15)},{f(cy - r - 0.4)}) and ({f(cx + 0.15)},{f(cy - r - 0.55)}) .. ({f(cx)},{f(cy - r - 0.75)});\n"
    return s


def x4():
    s = ballon_baudruche(0, 0, 0.75) + _c.billes(_X4, R, N2C)
    cx = 3.4
    pts = [(cx + x * KB, y * KB) for x, y in _X4]
    s += ballon_baudruche(cx, 0, 0.75 * KB) + _c.billes(pts, R, N2C)
    s += noeud(0, 0.85, "village :\\\\dehors $955$ hPa", LG, "south")
    s += noeud(cx, 0.75 * KB + 0.1, "lac :\\\\dehors $747$ hPa", LG, "south")
    s += notes(-1.0, -1.85, [(f"les mêmes ${len(_X4)}$ molécules,", LV),
                             ("plus espacées : le ballon gonfle.", LV)])
    COMPTES["x4"] = (len(_X4), len(pts))
    COMPTES["x4_pts"] = (_X4, pts)
    return fig(s)


FIGURES["x4_corrige"] = x4()

_ia, _ib = 2, 4                                     # lignes du village et du lac dans le tableau
_t, _w, _b = _tab_alt(verts={(_ib, 0), (_ib, 1), (_ib, 2)}, oranges={(_ia, 0), (_ia, 1), (_ia, 2)})
FIGURES["x5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("$955 - 747 = 208$ hPa :", LV), ("la pression diminue en montant.", LV)]))

# x6 : la bouteille bouchée au lac, puis écrasée au village (mêmes molécules, abscisses × KX6 autour de l'axe)
KX6 = 0.62
_X6 = _c.disperse(7, -0.42, 0.12, 0.42, 1.75, 13, dmin=0.4)


def bouteille(cx, k):
    """Bouteille bouchée : corps de demi-largeur 0.55 ; k < 1 : flancs écrasés (creusés vers l'axe)."""
    w = 0.55
    wc = w * k                                      # demi-largeur au plus creux
    s = (f"\\draw[otInk!70,line width=0.8pt,rounded corners=2pt] ({f(cx - 0.18)},2.35) -- ({f(cx - 0.18)},2.15) -- ({f(cx - w)},1.9) "
         f".. controls ({f(cx - wc)},1.3) and ({f(cx - wc)},0.6) .. ({f(cx - w)},0) -- ({f(cx + w)},0) "
         f".. controls ({f(cx + wc)},0.6) and ({f(cx + wc)},1.3) .. ({f(cx + w)},1.9) -- ({f(cx + 0.18)},2.15) -- ({f(cx + 0.18)},2.35);\n")
    s += f"\\filldraw[fill=otOrange!70,draw=otOrange!50!black,line width=0.5pt] ({f(cx - 0.22)},2.35) rectangle ({f(cx + 0.22)},2.55);\n"
    return s


def x6():
    s = bouteille(0, 1.0) + _c.billes(_X6, 0.1, N2C)
    cx = 3.6
    pts = [(cx + x * KX6, y) for x, y in _X6]
    s += bouteille(cx, KX6) + _c.billes(pts, 0.1, N2C)
    for (x0, L, st) in ((0, 0.35, "flB"), (cx, 0.7, "flB")):
        w = 0.55 if x0 == 0 else 0.55 * KX6 * 0.85
        s += fleche(x0 - w - 0.12 - L, 1.0, x0 - w - 0.12, 1.0, st) + fleche(x0 + w + 0.12 + L, 1.0, x0 + w + 0.12, 1.0, st)
    s += noeud(0, -0.08, "au lac : bouchée,\\\\dehors $747$ hPa", LG, "north")
    s += noeud(cx, -0.08, "au village :\\\\dehors $955$ hPa", LV, "north")
    s += notes(-1.0, -1.05, [("mêmes molécules dans la bouteille ;", LV), ("dehors, plus de chocs au village :", LV),
                             ("l’air extérieur appuie plus fort.", LV)])
    COMPTES["x6"] = (len(_X6), len(pts))
    COMPTES["x6_pts"] = pts
    return fig(s)


FIGURES["x6_corrige"] = x6()

_X7 = DONNEES["x7"]
N_X7 = (9, 6)                                       # molécules de dioxygène dessinées (froid, tiède) : rapport ≈ 12,45 / 8,26


def x7():
    s = ""
    for k, (cx, n, titre, st) in enumerate(((0, N_X7[0], "lac : $6$ °C", LV), (2.8, N_X7[1], "étang : $25$ °C", LG))):
        s += _c.becher(cx, 0, [(1.2, _c.EAU)], larg=1.7, haut=1.5)
        pts = _c.disperse(n, cx - 0.78, 0.04, cx + 0.78, 1.16, 1 + k, dmin=0.32, r=0.07)
        s += _c.billes(pts, 0.07, O2C)
        s += noeud(cx, 1.6, titre, st, "south")
    s += notes(-0.9, -0.15, [("points rouges : dioxygène dissous (modèle,", LG), ("invisible en vrai) ; l’eau froide en garde", LG),
                             ("davantage : les poissons y respirent mieux.", LV)])
    COMPTES["x7"] = N_X7
    return fig(s)


FIGURES["x7_corrige"] = x7()

FIGURES["x8_corrige"] = fig(vchaine(["$750$ mL $= 0{,}75$ L", "$0{,}75 \\times 8{,}8 = 6{,}6$ mg"],
                                    ["$\\times\\ 8{,}8$ mg par litre"], larg=4.2))
