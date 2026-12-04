# -*- coding: utf-8 -*-
r"""Figures du quiz « Représenter et caractériser les droites du plan » (mathématiques Seconde, notion 170).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Chaque droite est tracée à partir de son équation ax + by + c = 0, coupée au cadre du quadrillage (1 carreau =
1 unité) ; points, vecteurs directeurs, escaliers Δx / Δy et points d'intersection sont calculés ici et exportés
dans POINTS (contrôlés par verif_quiz.py). Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ;
étiquettes sur fond blanc, jamais posées sur un trait.
"""
from fractions import Fraction as Fr

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
OR = "otOrange!85!black"
LO = f"leg,text={OR}"
BL = "otNavy"
GR = "otMuted"
FLECHE = "-{Stealth[length=2mm]}"
W = ",fill=white"
ESC = f"{OR},line width=1pt,dash pattern=on 2.5pt off 1.5pt"
LOt = LO + W + ",inner sep=0.6pt"      # étiquette logée au milieu d'un carreau (jamais sur une ligne)
LVt = LV + W + ",inner sep=0.6pt"


def f(v):
    return f"{float(v):.3f}"


# ---------------------------------------------------------------- placement sans chevauchement
# Chaque figure mémorise ses traits (droites, segments, vecteurs, axes) et la boîte approximative de chaque
# étiquette ; l'origine O et les graduations « 1 » des axes sont placées à la fin, à l'endroit libre le plus
# naturel (sous l'axe, à gauche de l'axe, O en bas à gauche), et les noms de droites s'écartent des axes.
import re as _re

CTX = {"segs": [], "axes_segs": [], "boites": [], "axes": None}


def _largeur(t):
    def une(s):
        s = _re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
        s = _re.sub(r"\\(overrightarrow|vec|strut|left|right)", "", s)
        s = s.replace("\\,", "").replace("\\;", " ")
        s = _re.sub(r"\\[a-zA-Z]+", "#", s)
        s = s.replace("$", "").replace("{", "").replace("}", "").replace("^", "").replace("_", "")
        n = len(s.replace(" ", ""))
        return 0.19 * n + 0.07 * s.count(" ") + 0.12
    lignes = t.split("\\\\")
    return max(une(x) for x in lignes), 0.42 * len(lignes)


def _boite(x, y, w, h, ancre):
    dx = {"center": -w / 2, "north": -w / 2, "south": -w / 2, "east": -w, "west": 0,
          "north east": -w, "south east": -w, "north west": 0, "south west": 0}[ancre]
    dy = {"center": -h / 2, "east": -h / 2, "west": -h / 2, "north": -h, "south": 0,
          "north east": -h, "north west": -h, "south east": 0, "south west": 0}[ancre]
    return (x + dx, y + dy, x + dx + w, y + dy + h)


def _coupe(p, q, b, m=0.0):
    """Le segment [pq] (cm) touche-t-il la boîte b agrandie de m ?"""
    x0, y0, x1, y1 = b[0] - m, b[1] - m, b[2] + m, b[3] + m
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pp == 0:
            if qq < 0:
                return False
        else:
            r = qq / pp
            if pp < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
            if t0 > t1:
                return False
    return True


def _chevauche(a, b, m=0.0, my=None):
    my = m if my is None else my
    return not (a[2] + m <= b[0] or b[2] + m <= a[0] or a[3] + my <= b[1] or b[3] + my <= a[1])


def _libre(b, avec_axes=True, m=0.03):
    segs = CTX["segs"] + (CTX["axes_segs"] if avec_axes else [])
    return (not any(_coupe(p, q, b, 0.05) for p, q in segs)
            and not any(_chevauche(b, c, m) for c in CTX["boites"]))


def _etiquettes_axes():
    win, k, o, ux, uy = CTX["axes"]
    x0, x1, y0, y1 = win
    wO, h = 0.38, 0.36
    cO = {"so": (-0.05, -0.05, "north east"), "no": (-0.05, 0.05, "south east"),
          "se": (0.05, -0.05, "north west"), "ne": (0.05, 0.05, "south west")}
    choixO = [o] if o in cO else (["so", "no", "se", "ne", None] if o == "auto" else [None])
    def grads(u, lo, hi, axe):
        """(graduation, coût) : sous l'axe des abscisses / à gauche de l'axe des ordonnées d'abord."""
        if u is None:
            return [(None, 0)]
        vals = [u] if u != "auto" else [1, 2, 3, 4, 5]    # un signe « − » se confondrait avec une ligne
        res = []
        for r, v in enumerate(vals):
            if not lo < v < hi:
                continue
            w = 0.19 * len(str(v)) + 0.12 + (0.1 if v < 0 else 0)
            t = f"${v}$"
            if axe == "x":
                res += [((v * k, -0.07, t, "north", w), 2 * r), ((v * k, 0.07, t, "south", w), 2 * r + 5)]
            else:
                res += [((-0.07, v * k, t, "east", w), 2 * r), ((0.07, v * k, t, "west", w), 2 * r + 5)]
        return res + [(None, 20)]
    meilleur = None
    for io, co in enumerate(choixO):
        bO = None if co is None else _boite(cO[co][0], cO[co][1], wO, h, cO[co][2])
        if bO is not None and not _libre(bO, False, 0.08):
            continue
        for gx, ix in grads(ux, x0, x1, "x"):
            bx = None if gx is None else _boite(gx[0], gx[1], gx[4], h, gx[3])
            if bx is not None and (not _libre(bx, False, 0.08) or (bO and _chevauche(bx, bO, 0.15, 0.03))):
                continue
            for gy, iy in grads(uy, y0, y1, "y"):
                by = None if gy is None else _boite(gy[0], gy[1], gy[4], h, gy[3])
                if by is not None and (not _libre(by, False, 0.08) or (bO and _chevauche(by, bO, 0.03, 0.12))
                                       or (bx and _chevauche(by, bx, 0.15))):
                    continue
                cout = (14 if co is None else 2 * io) + ix + iy
                if meilleur is None or cout < meilleur[0]:
                    meilleur = (cout, co, gx, gy)
    if meilleur is None:
        return ""
    _, co, gx, gy = meilleur
    s = ""
    if co is not None:
        s += noeud(cO[co][0], cO[co][1], "$O$", "legG" + W, cO[co][2], garder=False)
    for g in (gx, gy):
        if g is not None:
            s += noeud(g[0], g[1], g[2], "legG" + W, g[3], garder=False)
    return s


def fig(corps):
    if CTX["axes"] is not None:
        corps += _etiquettes_axes()
    CTX.update(segs=[], axes_segs=[], boites=[], axes=None)
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center", garder=True):
    if garder:
        w, h = _largeur(t)
        if "inner sep=0.6pt" in st:          # étiquette serrée : boîte plus petite
            w, h = w - 0.05, h - 0.1
        CTX["boites"].append(_boite(x, y, w, h, ancre))
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def grille(win, k):
    CTX.update(segs=[], axes_segs=[], boites=[], axes=None)
    x0, x1, y0, y1 = win
    s = ""
    for x in range(x0, x1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(x * k)},{f(y0 * k)}) -- ({f(x * k)},{f(y1 * k)});\n"
    for y in range(y0, y1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(x0 * k)},{f(y * k)}) -- ({f(x1 * k)},{f(y * k)});\n"
    return s


def axes(win, k, o="auto", ux="auto", uy="auto", nx="", ny=""):
    """Axes du repère ; O et les graduations ux, uy (« auto » = 1 de préférence, None = aucune) sont écrits
    à la fin de la figure, là où ils ne touchent ni un trait ni une autre étiquette."""
    x0, x1, y0, y1 = win
    s = f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(x0 * k)},0) -- ({f(x1 * k + 0.25)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,{f(y0 * k)}) -- (0,{f(y1 * k + 0.25)});\n"
    CTX["axes_segs"] = [((x0 * k, 0), (x1 * k + 0.25, 0)), ((0, y0 * k), (0, y1 * k + 0.25))]
    CTX["axes"] = (win, k, o, ux, uy)
    if nx:
        s += noeud(x1 * k + 0.25, 0.06, nx, "legG", "south east")
    if ny:
        s += noeud(0.08, y1 * k + 0.25, ny, "legG", "north west")
    return s


def bornes(a, b, c, win):
    """Extrémités du segment de la droite ax + by + c = 0 dans le cadre win (valeurs exactes)."""
    x0, x1, y0, y1 = (Fr(v) for v in win)
    a, b, c = Fr(a), Fr(b), Fr(c)
    pts = []
    if b != 0:
        for x in (x0, x1):
            y = (-c - a * x) / b
            if y0 <= y <= y1:
                pts.append((x, y))
    if a != 0:
        for y in (y0, y1):
            x = (-c - b * y) / a
            if x0 <= x <= x1:
                pts.append((x, y))
    pts = sorted(set(pts))
    return pts[0], pts[-1]


def _trait(p, q, k):
    CTX["segs"].append(((float(p[0]) * k, float(p[1]) * k), (float(q[0]) * k, float(q[1]) * k)))


def droite(a, b, c, win, k, st):
    p, q = bornes(a, b, c, win)
    _trait(p, q, k)
    return f"\\draw[{st}] ({f(p[0] * k)},{f(p[1] * k)}) -- ({f(q[0] * k)},{f(q[1] * k)});\n"


def seg(p, q, k, st):
    _trait(p, q, k)
    return f"\\draw[{st}] ({f(p[0] * k)},{f(p[1] * k)}) -- ({f(q[0] * k)},{f(q[1] * k)});\n"


def vec(p, q, k, st):
    _trait(p, q, k)
    return f"\\draw[{st},{FLECHE}] ({f(p[0] * k)},{f(p[1] * k)}) -- ({f(q[0] * k)},{f(q[1] * k)});\n"


DIRS = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0), "north east": (0.7, 0.7),
        "north west": (-0.7, 0.7), "south east": (0.7, -0.7), "south west": (-0.7, -0.7)}
OPP = {"north": "south", "south": "north", "east": "west", "west": "east", "north east": "south west",
       "north west": "south east", "south east": "north west", "south west": "north east"}


def pt(p, k, nom, ancre="north", coul="otInk", st=None, r=0.06, d=0.08):
    s = f"\\fill[{coul}] ({f(p[0] * k)},{f(p[1] * k)}) circle ({r});\n"
    CTX["boites"].append((p[0] * k - r, p[1] * k - r, p[0] * k + r, p[1] * k + r))
    if nom:
        ux, uy = DIRS[ancre]
        s += noeud(p[0] * k + d * ux, p[1] * k + d * uy, nom, st or ("leg" + W), OPP[ancre])
    return s


def lab(p, k, t, st, ancre="center", dx=0.0, dy=0.0):
    return noeud(p[0] * k + dx, p[1] * k + dy, t, st, ancre)


def nom_droite(D, win, k, t, st, bout=-1):
    """Nom d'une droite écrit hors du quadrillage, au bout du segment tracé (bout = 0 ou -1)."""
    p = bornes(*D, win)[bout]
    x0, x1, y0, y1 = win
    if p[0] == x1:
        x, y, a, glisse = p[0] * k + 0.08, p[1] * k, "west", (0, 1)
    elif p[0] == x0:
        x, y, a, glisse = p[0] * k - 0.08, p[1] * k, "east", (0, 1)
    elif p[1] == y1:
        x, y, a, glisse = p[0] * k, p[1] * k + 0.06, "south", (1, 0)
    else:
        x, y, a, glisse = p[0] * k, p[1] * k - 0.06, "north", (1, 0)
    # écarte le nom de l'axe ou d'une autre étiquette en le faisant glisser le long du bord, côté libre
    w, h = _largeur(t)
    sens = 1 if (x if glisse[0] else y) >= 0 else -1
    for pas in [0] + [j * 0.04 for j in range(1, 40)]:
        for sg in (sens, -sens):
            xx, yy = x + sg * pas * glisse[0], y + sg * pas * glisse[1]
            if _libre(_boite(xx, yy, w, h, a)):
                return noeud(xx, yy, t, st, a)
    return noeud(x, y, t, st, a)


def tableau(x0, y0, larg, h, lignes, styles=None, fonds=None):
    styles, fonds = styles or {}, fonds or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for (i, j), coul in fonds.items():
        s += f"\\fill[{coul}] ({f(xs[j])},{f(y0 - (i + 1) * h)}) rectangle ({f(xs[j + 1])},{f(y0 - i * h)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, "\\strut " + t, st)
    return s


def verdicts(lignes, larg, h, entetes=("affirmation", "justification", "verdict")):
    rangs = [list(entetes)]
    styles, fonds = {}, {}
    for i, (a, j, ok, mot) in enumerate(lignes, start=1):
        rangs.append([a, j, mot])
        styles[(i, 2)] = CV if ok else f"cel,text={OR}"
        if not ok:
            styles[(i, 1)] = f"cel,text={OR}"
            fonds[(i, 2)] = "otOrange!12"
    return tableau(0, 0, larg, h, rangs, styles, fonds)


def sur(a, b, c, p):
    return a * p[0] + b * p[1] + c == 0


TRAIT = f"{BL},line width=1.2pt"
TRAITV = f"{VD},line width=1.4pt"

# ================================================================ quiz 1
W1, K1 = (-6, 3, -3, 7), 0.42
A1, B1 = (-4, 5), (0, -1)
D1 = (3, 2, 2)            # 3x + 2y + 2 = 0 : droite (AB)
POINTS["a1"] = {"A": A1, "B": B1, "eq": D1}


def a1(corrige=False):
    k = K1
    s = grille(W1, k) + axes(W1, k)
    s += droite(*D1, W1, k, TRAIT)
    if corrige:
        C = (A1[0] + 2, A1[1] - 3)
        s += seg(A1, (C[0], A1[1]), k, ESC) + seg((C[0], A1[1]), C, k, ESC)
        s += lab((A1[0] + 1, A1[1]), k, "$+2$", LO + W, "south", dy=0.05)
        s += lab((C[0], A1[1] - 1.5), k, "$-3$", LO + W, "west", dx=0.07)
        s += vec(A1, B1, k, f"{VD},line width=1.5pt")
    s += pt(A1, k, "$A$", "south west", BL) + pt(B1, k, "$B$", "south west", BL)
    if corrige:
        s += noeud(-1.5 * k, -3 * k - 0.15, "$\\overrightarrow{AB}\\,(4\\,;-6) = 2 \\times (2\\,;-3)$", LV, "north")
    return fig(s)


FIGURES["a1_enonce"] = a1()
FIGURES["a1_corrige"] = a1(True)

W2, K2 = (-3, 11, -5, 3), 0.36
D2 = (3, 5, -7)
M2 = (9, -4)
POINTS["a2"] = {"M": M2, "sur": sur(*D2, M2)}


def a2_corrige():
    k = K2
    s = grille(W2, k) + axes(W2, k)
    s += droite(*D2, W2, k, TRAIT)
    s += nom_droite(D2, W2, k, "$d$", "leg", 0)
    s += pt(M2, k, "$M$", "north east", VD, LV + W)
    s += noeud(4 * k, -5 * k - 0.15, "$3 \\times 9 + 5 \\times (-4) - 7 = 0$ : $M \\in d$", LV, "north")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

W3, K3 = (-6, 2, -4, 6), 0.4
A3, U3 = (-4, -1), (3, 4)
D3 = (4, -3, 13)
POINTS["a3"] = {"A": A3, "u": U3, "sur": sur(*D3, A3) and sur(*D3, (A3[0] + U3[0], A3[1] + U3[1]))}


def a3_corrige():
    k = K3
    s = grille(W3, k) + axes(W3, k)
    s += droite(*D3, W3, k, TRAIT)
    s += vec(A3, (A3[0] + U3[0], A3[1] + U3[1]), k, f"{VD},line width=1.6pt")
    s += lab((-2.5, 3.5), k, "$\\vec{u}\\,(3\\,;4)$", LVt, "east", dx=-0.1)     # au bout de la flèche, côté libre
    s += pt(A3, k, "$A$", "north west", BL)
    s += nom_droite(D3, W3, k, "$d$", "leg", -1)
    s += noeud(-2 * k, -4 * k - 0.15, "$M(x\\,;y) \\in d \\iff \\det(\\overrightarrow{AM}, \\vec{u}) = 0$\\\\"
               "$4(x + 4) - 3(y + 1) = 4x - 3y + 13$", LV, "north")
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

A4 = [("$4x - y + 2 = 0$", "$(1\\,;4)$", "$(1\\,;4)$"),
      ("$x + 4y - 6 = 0$", "$(-4\\,;1)$", "$(-4\\,;1)$"),
      ("$2x + 5 = 0$", "$(0\\,;2)$", "$(0\\,;-1)$, colinéaire"),
      ("$y - 7 = 0$", "$(-1\\,;0)$", "$(1\\,;0)$, colinéaire")]


def a4_corrige():
    lignes = [["droite", "$(-b\\,;a)$", "vecteur associé"]] + [list(r) for r in A4]
    styles = {(i, 2): CV for i in range(1, 5)}
    return fig(tableau(0, 0, [2.6, 1.8, 3.3], 0.72, lignes, styles))


FIGURES["a4_corrige"] = a4_corrige()

W5, K5 = (-3, 7, -2, 10), 0.32
D5 = (9, -6, 3)


def a5_corrige():
    k = K5
    s = grille(W5, k) + axes(W5, k)
    s += droite(*D5, W5, k, TRAIT)
    P, Qn = (5, 8), (-1, 0)
    s += vec(P, (3, 5), k, f"{VD},line width=1.6pt")
    s += lab((4, 6.5), k, "$(-2\\,;-3)$", LV + W, "west", dx=0.14)
    s += pt(P, k, "$(5\\,;8)$", "north west", VD, LV + W)
    s += pt(Qn, k, "$(-1\\,;0)$", "north west", OR, LO + W)
    s += nom_droite(D5, W5, k, "$d$", "leg", -1)
    s += noeud(2 * k, -2 * k - 0.15, "$d : 3x - 2y + 1 = 0$ ; $(5\\,;8) \\in d$, $(-1\\,;0) \\notin d$", LV, "north")
    POINTS["a5"] = {"P_sur": sur(*D5, P), "Q_sur": sur(*D5, Qn)}
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
Wb1, Kb1 = (-2, 4, -4, 6), 0.4


def b1_corrige():
    k = Kb1
    A, B = (-1, 5), (3, -3)
    s = grille(Wb1, k) + axes(Wb1, k)
    s += droite(2, 1, -3, Wb1, k, TRAIT)
    s += seg(A, (3, 5), k, ESC) + seg((3, 5), B, k, ESC)
    s += lab((1, 5.5), k, "$+4$", LOt, "center")
    s += lab((3, 1.5), k, "$-8$", LOt, "west", dx=0.08)
    s += pt(A, k, "$A$", "south west", BL) + pt(B, k, "$B$", "south west", BL)
    s += noeud(1 * k, -4 * k - 0.15, "$m = \\dfrac{-3 - 5}{3 - (-1)} = \\dfrac{-8}{4} = -2$", LV, "north")
    POINTS["b1"] = {"sur": sur(2, 1, -3, A) and sur(2, 1, -3, B)}
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()

Wb2, Kb2 = (-2, 5, -5, 5), 0.38
Db2 = (3, -2, -4)          # y = 3/2 x − 2


def b2(corrige=False):
    k = Kb2
    s = grille(Wb2, k) + axes(Wb2, k, "so", 3, 1)     # mêmes repères dans l'énoncé et le corrigé
    s += droite(*Db2, Wb2, k, TRAIT)
    s += nom_droite(Db2, Wb2, k, "$d$", "leg", -1)
    if corrige:
        P0, P1 = (0, -2), (2, 1)
        s += seg(P0, (2, -2), k, f"{VD},line width=1.2pt") + seg((2, -2), P1, k, f"{VD},line width=1.2pt")
        s += lab((1.25, -2.5), k, "$\\Delta x = 2$", LVt, "center")
        s += lab((2, 0.5), k, "$\\Delta y = 3$", LVt, "west", dx=0.08)
        s += pt(P0, k, "", "west", VD) + pt(P1, k, "", "west", VD)
        s += noeud(1.5 * k, -5 * k - 0.15, "$m = \\dfrac{\\Delta y}{\\Delta x} = \\dfrac{3}{2}$, $p = -2$ : $y = \\dfrac{3}{2}x - 2$", LV, "north")
    POINTS["b2"] = {"sur": [sur(*Db2, p) for p in ((0, -2), (2, 1), (4, 4))]}
    return fig(s)


FIGURES["b2_enonce"] = b2()
FIGURES["b2_corrige"] = b2(True)

Wb3, Kb3 = (-3, 7, -6, 8), 0.3
Db3 = (3, 2, -8)           # y = −3/2 x + 4


def b3_corrige():
    k = Kb3
    A, B = (-2, 7), (6, -5)
    s = grille(Wb3, k) + axes(Wb3, k)
    s += droite(*Db3, Wb3, k, TRAIT)
    s += pt(A, k, "$A$", "north east", BL) + pt(B, k, "$B$", "north east", BL)
    s += pt((0, 4), k, "", "east", VD) + lab((0, 4.5), k, "$p = 4$", LVt, "west", dx=0.12)
    s += noeud(2 * k, -6 * k - 0.15, "$7 = -\\dfrac{3}{2} \\times (-2) + p = 3 + p$\\\\$y = -\\dfrac{3}{2}x + 4$", LV, "north")
    POINTS["b3"] = {"sur": sur(*Db3, A) and sur(*Db3, B) and sur(*Db3, (0, 4))}
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

Wb4, Kb4 = (-2, 11, -7, 5), 0.33
Db4, Db4p = (2, -5, 1), (2, -5, -25)    # d et d' : y = 2/5 x − 5


def b4_corrige():
    k = Kb4
    P = (5, -3)
    s = grille(Wb4, k) + axes(Wb4, k)
    s += droite(*Db4, Wb4, k, TRAIT)
    s += droite(*Db4p, Wb4, k, TRAITV)
    s += nom_droite(Db4, Wb4, k, "$d$", "leg", -1)
    s += nom_droite(Db4p, Wb4, k, "$d'$", LV, 0)
    s += seg((0, -5), (5, -5), k, ESC) + seg((5, -5), P, k, ESC)
    s += lab((2.5, -5.5), k, "$+5$", LOt, "center")
    s += lab((5, -4.5), k, "$+2$", LOt, "west", dx=0.08)
    s += pt(P, k, "$P$", "north west", VD, LV + W)
    s += pt((0, -5), k, "", "west", VD)
    s += noeud(4.5 * k, -7 * k - 0.15, "même pente $\\dfrac{2}{5}$ ; $-3 = 2 + p$ donc $p = -5$\\\\$d' : y = \\dfrac{2}{5}x - 5$", LV, "north")
    POINTS["b4"] = {"P_sur": sur(*Db4p, P), "parallele": 2 * -5 - 2 * -5 == 0}
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

Wb5, Kb5 = (-6, 8, -5, 7), 0.28
DAB, DDelta = (2, -3, -2), (2, -3, 6)
Dperp = (3, 2, 0)          # y = −3/2 x


def b5_corrige():
    k = Kb5
    A, B, C = (-5, -4), (1, 0), (7, 4)
    s = grille(Wb5, k) + axes(Wb5, k, "auto", 5)     # 3 et 4 colleraient au nom de B
    s += droite(*DAB, Wb5, k, TRAIT)
    s += droite(*DDelta, Wb5, k, f"{VD},line width=1.3pt,dash pattern=on 4pt off 2pt")
    s += droite(*Dperp, Wb5, k, f"{OR},line width=1pt")
    s += pt(A, k, "$A$", "south east", BL) + pt(B, k, "$B$", "south east", BL) + pt(C, k, "$C$", "south east", BL)
    s += nom_droite(DAB, Wb5, k, "$(AB)$", "leg", -1)
    s += nom_droite(DDelta, Wb5, k, "$\\Delta$", LV, -1)
    s += nom_droite(Dperp, Wb5, k, "$y = -\\dfrac{3}{2}x$", LO, 0)
    s += noeud(1 * k, -5 * k - 0.15, "$\\overrightarrow{AB}\\,(6\\,;4)$, $\\overrightarrow{AC}\\,(12\\,;8)$ : alignés, pente $\\dfrac{2}{3}$\\\\"
               "$\\Delta \\parallel (AB)$ mais $B \\notin \\Delta$", LV, "north")
    POINTS["b5"] = {"ABC": all(sur(*DAB, p) for p in (A, B, C)), "B_delta": sur(*DDelta, B)}
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
Wc1, Kc1 = (-2, 7, -1, 13), 0.26


def c1_corrige():
    k = Kc1
    s = grille(Wc1, k) + axes(Wc1, k, "auto", None, None)     # les lectures 3 et 9 graduent déjà
    s += droite(2, -1, 3, Wc1, k, TRAIT) + droite(1, 1, -12, Wc1, k, f"{OR},line width=1.2pt")
    I = (3, 9)
    s += seg((3, 0), I, k, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += seg((0, 9), I, k, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += pt(I, k, "", "east", VD, r=0.07)
    s += lab((3, 0), k, "$3$", LV + W, "north", dy=-0.07) + lab((0, 9), k, "$9$", LV + W, "east", dx=-0.07)
    s += nom_droite((2, -1, 3), Wc1, k, "$d$", "leg", -1)
    s += nom_droite((1, 1, -12), Wc1, k, "$d'$", LO, -1)
    s += noeud(2.5 * k, -1 * k - 0.5, "$2x + 3 = -x + 12$ : $x = 3$, $y = 9$", LV, "north")
    POINTS["c1"] = {"I": I, "sur": sur(2, -1, 3, I) and sur(1, 1, -12, I)}
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

Wc2, Kc2 = (-4, 2, -7, 6), 0.3


def c2_corrige():
    k = Kc2
    s = grille(Wc2, k) + axes(Wc2, k)
    s += droite(1, 0, 2, Wc2, k, f"{OR},line width=1.2pt") + droite(4, -1, 3, Wc2, k, TRAIT)
    I = (-2, -5)
    s += pt(I, k, "", "west", VD) + lab((-2, -4.5), k, "$(-2\\,;-5)$", LVt, "east", dx=-0.12)
    s += nom_droite((1, 0, 2), Wc2, k, "$x = -2$", LO, 0)
    s += noeud(0.75 * k, 6 * k + 0.06, "$y = 4x + 3$", "leg", "south west")
    s += noeud(-1 * k, -7 * k - 0.55, "$4 \\times (-2) + 3 = -5$", LV, "north")
    POINTS["c2"] = {"sur": sur(1, 0, 2, I) and sur(4, -1, 3, I)}
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

Wc3, Kc3 = (0, 6, 0, 7), 0.45


def c3_corrige():
    k = Kc3
    s = grille(Wc3, k) + axes(Wc3, k, None, ux=None, uy=None, nx="$r$", ny="$t$")
    for v in range(1, 7):
        s += noeud(v * k, -0.07, f"${v}$", "legG", "north")
    for v in range(1, 8):
        s += noeud(-0.07, v * k, f"${v}$", "legG", "east")
    s += noeud(-0.07, -0.07, "$0$", "legG", "north east")
    s += droite(3, 2, -13, Wc3, k, TRAIT) + droite(1, 4, -11, Wc3, k, f"{OR},line width=1.2pt")
    I = (3, 2)
    s += pt(I, k, "$(3\\,;2)$", "north east", VD, LV + W, d=0.1)
    s += lab((1.0, 5.6), k, "$3r + 2t = 13$", "leg" + W, "west", dx=0.12)
    s += nom_droite((1, 4, -11), Wc3, k, "$r + 4t = 11$", LO, -1)
    s += noeud(3 * k, -0.6, "rose : $3$ € ; tulipe : $2$ €", LV, "north")
    POINTS["c3"] = {"sur": sur(3, 2, -13, I) and sur(1, 4, -11, I)}
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [("$y = -3x + 2$\\\\$y = -3x - 4$", "même pente $-3$\\\\$2 \\neq -4$", "parallèles\\\\distinctes"),
      ("$3x - y + 2 = 0$\\\\$-6x + 2y - 4 = 0$", "seconde $=$\\\\première $\\times (-2)$", "confondues"),
      ("$y = 2x + 6$\\\\$y = -x + 6$", "pentes $2 \\neq -1$\\\\$x = 0$, $y = 6$", "sécantes\\\\en $(0\\,;6)$"),
      ("$x = -1$\\\\$y = 7$", "verticale et\\\\horizontale", "sécantes\\\\en $(-1\\,;7)$")]


def c4_corrige():
    lignes = [["droites", "contrôle", "position"]] + [list(r) for r in C4]
    styles = {(i, 2): CV for i in range(1, 5)}
    return fig(tableau(0, 0, [3.2, 2.8, 2.3], 1.0, lignes, styles))


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$5x + 2y - 1 = 0$ :\\\\vecteur $(5\\,;2)$", "vecteur $(-b\\,;a)$\\\\$= (-2\\,;5)$", False, "faux"),
      ("$x = -4$ sans pente", "parallèle à l'axe\\\\des ordonnées", True, "vrai"),
      ("$y = 4x - 1$ et\\\\$y = 4x + 7$ parallèles", "même pente $4$", True, "vrai"),
      ("système : une\\\\unique solution", "$1 \\times 4 - 2 \\times 2 = 0$\\\\aucune solution", False, "faux"),
      ("$y = -2x + 6$ coupe\\\\l'axe des abscisses en $6$", "$-2x + 6 = 0$\\\\donne $x = 3$", False, "faux")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    return fig(verdicts(C5, [4.2, 3.0, 1.4], 0.95))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : la piste cyclable
WE, KE = (-6, 13, -5, 11), 0.32
G, M, E = (-4, -2), (4, 4), (4, -3)
DD = (3, -4, 4)            # Δ : y = 3/4 x + 1
DA = (1, 2, -22)           # avenue a : y = −x/2 + 11
DDp = (3, -4, -24)         # Δ' : y = 3/4 x − 6
DS = (6, -8, -5)           # 6x − 8y = 5
I_ = (8, 7)
POINTS["piste"] = {"G": G, "M": M, "E": E, "I": I_, "eq": DD}


def base(avec_ecole=True, o="se"):        # noms au nord-ouest des points : la droite parallèle passe dessous
    k = KE
    s = grille(WE, k) + axes(WE, k, o, 3, 4)     # mêmes graduations sur toutes les figures de l'épreuve
    s += droite(*DD, WE, k, TRAIT)
    s += nom_droite(DD, WE, k, "$\\Delta$", "leg", -1)
    s += pt(G, k, "$G$", "north west", BL) + pt(M, k, "$M$", "north west", BL)
    if avec_ecole:
        s += pt(E, k, "$E$", "south east", "otInk")
    return s


FIGURES["ex_enonce"] = fig(base())


def legende(t, y=None):
    return noeud(3.5 * KE, (WE[2] * KE - 0.15) if y is None else y, t, LV, "north")


def x1_corrige():
    k = KE
    s = base(False)
    s += vec(G, M, k, f"{VD},line width=1.6pt")
    s += legende("$\\overrightarrow{GM}\\,(8\\,;6)$ et $(8\\,;6) = -2 \\times (-4\\,;-3)$\\\\vecteurs colinéaires")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    k = KE
    s = base(False)
    s += seg(G, (4, -2), k, ESC) + seg((4, -2), M, k, ESC)
    s += lab((-2, -2.5), k, "$+8$", LOt, "center")
    s += lab((4, 1.5), k, "$+6$", LOt, "west", dx=0.08)
    s += legende("$m = \\dfrac{6}{8} = \\dfrac{3}{4}$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    k = KE
    s = base(False)
    s += pt((0, 1), k, "", "west", VD, r=0.07)
    s += lab((0, 1.5), k, "$(0\\,;1)$", LVt, "east", dx=-0.1)
    s += legende("$-2 = \\dfrac{3}{4} \\times (-4) + p$ donc $p = 1$\\\\$\\Delta : y = \\dfrac{3}{4}x + 1$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    k = KE
    s = base(False)
    s += pt(G, k, "", "west", VD, r=0.07) + pt(M, k, "", "west", VD, r=0.07)
    s += legende("$\\Delta : 3x - 4y + 4 = 0$\\\\$G$ : $-12 + 8 + 4 = 0$ ; $M$ : $12 - 16 + 4 = 0$")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    k = KE
    s = base(False)
    s += droite(*DA, WE, k, f"{OR},line width=1.2pt")
    s += nom_droite(DA, WE, k, "$a$", LO, -1)
    s += seg((8, 0), I_, k, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += seg((0, 7), I_, k, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += pt(I_, k, "", "north", VD) + lab((8.5, 8.5), k, "$I$", LVt, "center")
    s += legende("$\\dfrac{3}{4}x + 1 = -\\dfrac{1}{2}x + 11$ : $x = 8$, $y = 7$")
    POINTS["x5"] = {"I_sur": sur(*DD, I_) and sur(*DA, I_)}
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    k = KE
    s = base(True)
    s += droite(*DDp, WE, k, TRAITV)
    s += nom_droite(DDp, WE, k, "$\\Delta'$", LV, -1)
    s += pt(E, k, "", "west", VD, r=0.07)
    s += legende("$-3 = \\dfrac{3}{4} \\times 4 + p'$ donc $p' = -6$\\\\$\\Delta' : y = \\dfrac{3}{4}x - 6$")
    POINTS["x6"] = {"E_sur": sur(*DDp, E)}
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    k = KE
    s = base(False, None)     # la droite 6x − 8y = 5 passe tout près de O
    s += droite(*DS, WE, k, f"{OR},line width=1.2pt,dash pattern=on 4pt off 2pt")
    s += nom_droite(DS, WE, k, "$d_2$", LO, -1)      # nom court : la figure garde sa taille sur téléphone
    s += legende("$3 \\times (-8) - 6 \\times (-4) = 0$ : droites parallèles\\\\"
                 "$\\Delta : 6x - 8y = -8$ et $d_2 : 6x - 8y = 5$\\\\aucun point commun")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("$B(12\\,;10)$ sur $\\Delta$", "$\\dfrac{3}{4} \\times 12 + 1 = 10$", True, "vrai"),
      ("$G$, $M$, $I$ alignés", "$8 \\times 9 - 6 \\times 12 = 0$", True, "vrai"),
      ("$x = 4$ de pente $4$", "droite verticale :\\\\pas de pente", False, "faux"),
      ("$(1\\,;2)$ dirige $a$", "$(-b\\,;a) = (-2\\,;1)$", False, "faux"),
      ("$\\Delta$ et $\\Delta'$ sans\\\\point commun", "même pente,\\\\$p$ : $1 \\neq -6$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    return fig(verdicts(X8, [3.1, 3.2, 1.4], 0.95))


FIGURES["x8_corrige"] = x8_corrige()
