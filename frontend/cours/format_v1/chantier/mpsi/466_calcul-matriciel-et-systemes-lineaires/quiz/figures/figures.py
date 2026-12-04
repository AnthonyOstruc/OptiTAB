# -*- coding: utf-8 -*-
r"""Figures du quiz « Calcul matriciel et systèmes linéaires » (MPSI, notion 466).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Tailles d'un produit, écriture sur la base canonique, coefficient (2, 2) d'un produit, produits de matrices
élémentaires, produit par une colonne et produit nul ; tailles de (AB)ᵀ, UV ≠ VU, puissances jusqu'à A⁶ = I₂,
quatre propriétés de carrés, puissances d'une triangulaire stricte ; opération T₃,₁(4), deux droites parallèles,
inverse d'une matrice 2 × 2, système échelonné, inverses des transvections ; épreuve : A = I₃ + N, transposée,
produits de E₁,₂ et E₂,₃, puissances de A, opérations élémentaires, système NX = (6, 9, m), inverse I − N + N²,
ordre de deux transvections.
Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS). Corrigés complétés en vert foncé ;
aucun texte sur un trait.
"""
import math
from fractions import Fraction as Fr


import math
import re as _re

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
RG = "otRed!85!black"
W = ",fill=white"
LB = "leg,text=otNavy" + W
LVw = LV + W
LOw = LO + W
TRAIT = f"{BL},line width=1.2pt"
TRAITV = f"{VD},line width=1.6pt"
TRAITO = f"{OR},line width=1.2pt"
TRAITR = f"{RG},line width=1.2pt"
DK = f"{OR},line width=1pt,dash pattern=on 4pt off 2pt"            # droite y = k
PROJ = "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt"    # rappels vers les axes
FLECHE = "-{Stealth[length=2mm]}"


def f(v):
    return f"{float(v):.3f}"


def nb(v, n=6):
    s = f"{float(v):.{n}f}".rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return "$" + s.replace(".", "{,}") + "$"


def racine(fn, k, a, b):
    """Solution de fn(x) = k sur [a ; b] (fn monotone), par dichotomie."""
    ga = fn(a) - k
    for _ in range(200):
        m = (a + b) / 2
        if (fn(m) - k) * ga > 0:
            a, ga = m, fn(m) - k
        else:
            b = m
    return (a + b) / 2


# ---------------------------------------------------------------- placement sans chevauchement
CTX = {"segs": [], "axes_segs": [], "boites": [], "axes": None, "R": None, "cadre": None, "dg": 0.07}


def _largeur(t):
    def une(s):
        s = _re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
        s = _re.sub(r"\\(overrightarrow|vec|strut|left|right|lvert|rvert|mathbb)", "|", s)
        s = s.replace("\\,", "").replace("\\;", " ")
        s = _re.sub(r"\\[a-zA-Z]+", "#", s)
        s = s.replace("$", "").replace("{", "").replace("}", "").replace("^", "").replace("_", "")
        n = len(s.replace(" ", ""))
        return 0.19 * n + 0.07 * s.count(" ") + 0.12
    lignes = t.split("\\\\")
    h = 0.42 * len(lignes) + (0.35 if "frac" in t else 0)
    return max(une(x) for x in lignes), h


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


def _dans_cadre(b):
    c = CTX["cadre"]
    return c is None or (b[0] >= c[0] and b[1] >= c[1] and b[2] <= c[2] and b[3] <= c[3])


def noeud(x, y, t, st="cel", ancre="center", garder=True):
    if garder:
        w, h = _largeur(t)
        if "inner sep=0.6pt" in st:
            w, h = w - 0.05, h - 0.1
        CTX["boites"].append(_boite(x, y, w, h, ancre))
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


DIRS = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0), "north east": (0.7, 0.7),
        "north west": (-0.7, 0.7), "south east": (0.7, -0.7), "south west": (-0.7, -0.7)}
OPP = {"north": "south", "south": "north", "east": "west", "west": "east", "north east": "south west",
       "north west": "south east", "south east": "north west", "south west": "north east"}
TOUTES = ["north east", "north west", "south east", "south west", "east", "west", "north", "south"]


def etiq(x, y, t, st, prefs=None, d=0.1, cm=False):
    """Étiquette près du point (x ; y) (unités du repère, ou cm), dans la première direction libre de prefs."""
    px, py = (x, y) if cm else P(x, y)
    prefs = prefs or TOUTES
    w, h = _largeur(t)
    if "inner sep=0.6pt" in st:
        w, h = w - 0.05, h - 0.1
    for dd in (d, d + 0.08, d + 0.16, d + 0.26, d + 0.4, d + 0.6):
        for dr in prefs:
            ux, uy = DIRS[dr]
            xx, yy = px + dd * ux, py + dd * uy
            b = _boite(xx, yy, w, h, OPP[dr])
            for dy in _dans_une_case(b, st):
                bb = (b[0], b[1] + dy, b[2], b[3] + dy)
                if _dans_cadre(bb) and _libre(bb):
                    return noeud(xx, yy + dy, t, st, OPP[dr])
    print("  ! placement forcé :", t)
    ux, uy = DIRS[prefs[0]]
    return noeud(px + d * ux, py + d * uy, t, st, OPP[prefs[0]])


def _dans_une_case(b, st):
    """Décalages verticaux qui logent le texte de la boîte b entre deux lignes du quadrillage (une ligne
    renforcée sous un signe « − » ou « = » serait prise pour du texte écrit sur un trait)."""
    if CTX.get("pas") is None:
        return [0.0]
    hy = CTX["pas"][1]
    m = 0.02 if "inner sep=0.6pt" in st else 0.06
    c0, c1 = b[1] + m, b[3] - m
    if not any(c0 < j * hy < c1 for j in range(math.floor(c0 / hy), math.ceil(c1 / hy) + 1)):
        return [0.0]
    if c1 - c0 > hy - 0.03:
        return []
    n = math.floor((c0 + c1) / 2 / hy)
    res = sorted(((k + 0.5) * hy - (c0 + c1) / 2 for k in (n - 1, n, n + 1)), key=abs)
    return [d for d in res if abs(d) <= 0.4]


def _bornes():
    xs, ys = [], []
    for p, q in CTX["segs"] + CTX["axes_segs"]:
        xs += [p[0], q[0]]
        ys += [p[1], q[1]]
    for b in CTX["boites"]:
        xs += [b[0], b[2]]
        ys += [b[1], b[3]]
    return min(xs), min(ys), max(xs), max(ys)


def legende(t, st=LV, xc=None):
    x0, y0, x1, _ = _bornes()
    if CTX["R"] is not None:
        r = CTX["R"]
        x0, x1 = r[0] * r[4], r[1] * r[4]
    return noeud((x0 + x1) / 2 if xc is None else xc, y0 - 0.14, t, st, "north")


def cles(items):
    """Légende des courbes : un petit trait de la couleur de chaque courbe suivi de son nom, sur une ligne."""
    x0, y0, x1, _ = _bornes()
    if CTX["R"] is not None:
        r = CTX["R"]
        x0, x1 = r[0] * r[4], r[1] * r[4]
    larg = [0.55 + 0.1 + _largeur(t)[0] for _, t in items]
    tot = sum(larg) + 0.45 * (len(items) - 1)
    x = (x0 + x1) / 2 - tot / 2
    y = y0 - 0.38
    s = ""
    for (st, t), w in zip(items, larg):
        s += f"\\draw[{st}] ({f(x)},{f(y)}) -- ({f(x + 0.55)},{f(y)});\n"
        CTX["segs"].append(((x, y), (x + 0.55, y)))
        s += noeud(x + 0.65, y, t, "leg", "west")
        x += w + 0.45
    return s


# ---------------------------------------------------------------- repère, courbes
def X(x):
    return float(x) * CTX["R"][4]


def Y(y):
    return float(y) * CTX["R"][5]


def P(x, y):
    return (X(x), Y(y))


def _reset():
    CTX.update(segs=[], axes_segs=[], boites=[], axes=None, R=None, cadre=None, dg=0.07, pas=None)


def repere(win, kx, ky, px, py, o="auto", ux=(1,), uy=(1,)):
    """Quadrillage (pas px, py), axes et, à la fin de la figure, O et les graduations (valeurs de ux, uy :
    la première qui ne touche rien)."""
    _reset()
    x0, x1, y0, y1 = win
    CTX["R"] = (x0, x1, y0, y1, kx, ky)
    CTX["pas"] = (px * kx, py * ky)
    CTX["cadre"] = (x0 * kx - 0.7, y0 * ky - 0.7, x1 * kx + 0.7, y1 * ky + 0.6)
    s = ""
    for i in range(math.ceil(x0 / px - 1e-9), math.floor(x1 / px + 1e-9) + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(X(i * px))},{f(Y(y0))}) -- ({f(X(i * px))},{f(Y(y1))});\n"
    for j in range(math.ceil(y0 / py - 1e-9), math.floor(y1 / py + 1e-9) + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(X(x0))},{f(Y(j * py))}) -- ({f(X(x1))},{f(Y(j * py))});\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(X(x0))},0) -- ({f(X(x1) + 0.25)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,{f(Y(y0))}) -- (0,{f(Y(y1) + 0.25)});\n"
    CTX["axes_segs"] = [((X(x0), 0), (X(x1) + 0.25, 0)), ((0, Y(y0)), (0, Y(y1) + 0.25)),
                        ((X(x0), Y(y0)), (X(x1), Y(y0)))]
    CTX["axes"] = (o, ux, uy)
    return s


def _etiquettes_axes():
    o, ux, uy = CTX["axes"]
    x0, x1, y0, y1, kx, ky = CTX["R"]
    dg = CTX["dg"]
    wO, h = 0.38, 0.36
    cO = {"so": (-0.05, -0.05, "north east"), "no": (-0.05, 0.05, "south east"),
          "se": (0.05, -0.05, "north west"), "ne": (0.05, 0.05, "south west")}
    choixO = [o] if o in cO else (["so", "no", "se", "ne", None] if o == "auto" else [None])

    def grads(vals, lo, hi, axe):
        res = []
        for r, v in enumerate(vals or ()):
            if not lo < v < hi or v < 0:          # jamais de graduation négative (signe « − » sur une ligne)
                continue
            t = nb(v)
            w = _largeur(t)[0]
            if axe == "x":
                res += [((X(v), -dg, t, "north", w), 2 * r), ((X(v), dg, t, "south", w), 2 * r + 5)]
            else:
                # à gauche de l'axe, un bout de quadrillage trop court devant le nombre se lirait comme un
                # signe « − » : on n'y met la valeur que si le bout est long ou entièrement caché
                bout = -0.07 - w - X(x0)
                if bout >= 0.5 or bout <= -0.05:
                    res.append(((-0.07, Y(v), t, "east", w), 2 * r))
                res.append(((0.07, Y(v), t, "west", w), 2 * r + 5))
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
    _reset()
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def _clip(p, q, b):
    """Partie (t0, t1) du segment [pq] contenue dans le rectangle b = (x0, y0, x1, y1), ou None."""
    x0, y0, x1, y1 = b
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pp == 0:
            if qq < 0:
                return None
        else:
            r = qq / pp
            if pp < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
            if t0 > t1:
                return None
    return t0, t1


def courbe(fn, a, b, st, n=200):
    """Courbe de fn sur [a ; b], coupée au cadre ; chaque petit segment est mémorisé (placement)."""
    x0, x1, y0, y1 = CTX["R"][:4]
    a, b = max(a, x0), min(b, x1)
    pts = [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
    polys, cur = [], []
    for p, q in zip(pts, pts[1:]):
        c = _clip(p, q, (x0, y0, x1, y1))
        if c is None:
            if cur:
                polys.append(cur)
                cur = []
            continue
        t0, t1 = c
        A = (p[0] + t0 * (q[0] - p[0]), p[1] + t0 * (q[1] - p[1]))
        B = (p[0] + t1 * (q[0] - p[0]), p[1] + t1 * (q[1] - p[1]))
        if cur and t0 == 0:
            cur.append(B)
        else:
            if cur:
                polys.append(cur)
            cur = [A, B]
        if t1 < 1:
            polys.append(cur)
            cur = []
    if cur:
        polys.append(cur)
    s = ""
    for poly in polys:
        for u, v in zip(poly, poly[1:]):
            CTX["segs"].append((P(*u), P(*v)))
        s += f"\\draw[{st}] " + " -- ".join(f"({f(X(x))},{f(Y(y))})" for x, y in poly) + ";\n"
    return s


def seg(p, q, st):
    CTX["segs"].append((P(*p), P(*q)))
    return f"\\draw[{st}] ({f(X(p[0]))},{f(Y(p[1]))}) -- ({f(X(q[0]))},{f(Y(q[1]))});\n"


def hline(k, st, a=None, b=None):
    x0, x1 = CTX["R"][:2]
    return seg((x0 if a is None else a, k), (x1 if b is None else b, k), st)


def proj_x(x, y):
    return seg((x, y), (x, 0), PROJ)


def proj_y(x, y):
    return seg((x, y), (0, y), PROJ)


def point(x, y, coul, r=0.065):
    CTX["boites"].append((X(x) - r, Y(y) - r, X(x) + r, Y(y) + r))
    return f"\\fill[{coul}] ({f(X(x))},{f(Y(y))}) circle ({r});\n"


DECALAGES = (0, 0.1, -0.1, 0.2, -0.2, 0.3, -0.3, 0.42, -0.42)


def _place(cands, t, st):
    """Première position libre (aucune courbe, aucun trait, aucune étiquette touchés ; l'axe est permis)."""
    w, h = _largeur(t)
    for x, y, ancre in cands:
        if _libre(_boite(x, y, w, h, ancre), False):
            return noeud(x, y, t, st, ancre)
    x, y, ancre = cands[0]
    print("  ! valeur placée sans contrôle :", t)
    return noeud(x, y, t, st, ancre)


def val_x(v, st, haut=False, t=None):
    """Valeur lue sur l'axe des abscisses : sous l'axe (ou au-dessus si haut), décalée si une courbe passe."""
    d = CTX["dg"]
    t = nb(v) if t is None else t
    cotes = [(d, "south"), (-d, "north")] if haut else [(-d, "north"), (d, "south")]
    loin = [(y + (0.2 if y > 0 else -0.2), a) for y, a in cotes]
    return _place([(X(v) + dx, y, a) for cc in (cotes, loin) for dx in DECALAGES + (0.55, -0.55) for y, a in cc],
                  t, st)


def val_y(v, st, droite=False, t=None):
    t = nb(v) if t is None else t
    cotes = [(0.07, "west"), (-0.07, "east")] if droite else [(-0.07, "east"), (0.07, "west")]
    return _place([(x, Y(v) + dy, a) for dy in DECALAGES for x, a in cotes], t, st)


def crochet(xc, yc, ouvre_droite, coul):
    """Crochet de borne : « [ » s'il ouvre vers la droite, « ] » sinon (xc, yc en cm)."""
    h, dl = 0.17, 0.09
    sg = 1 if ouvre_droite else -1
    pts = [(xc + sg * dl, yc + h), (xc, yc + h), (xc, yc - h), (xc + sg * dl, yc - h)]
    for p, q in zip(pts, pts[1:]):
        CTX["segs"].append((p, q))
    return f"\\draw[{coul},line width=1.3pt] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in pts) + ";\n"


def surligne(a, b, ga, gb, coul=VD):
    """Ensemble de solutions sur l'axe des abscisses : trait épais de a à b (None = jusqu'au bord, flèche),
    crochets fermés (« f ») ou ouverts (« o »)."""
    x0, x1 = CTX["R"][:2]
    xa = X(x0) if a is None else X(a)
    xb = X(x1) + 0.12 if b is None else X(b)
    deb = "{Stealth[length=2.6mm]}" if a is None else ""
    fin = "{Stealth[length=2.6mm]}" if b is None else ""
    fl = f",{deb}-{fin}" if (deb or fin) else ""
    s = f"\\draw[{coul},line width=2.4pt{fl}] ({f(xa)},0) -- ({f(xb)},0);\n"
    CTX["segs"].append(((xa, -0.05), (xb, -0.05)))
    CTX["segs"].append(((xa, 0.05), (xb, 0.05)))
    if a is not None:
        s += crochet(xa, 0, ga == "f", coul)
    if b is not None:
        s += crochet(xb, 0, gb == "o", coul)
    CTX["dg"] = 0.24
    return s


# ---------------------------------------------------------------- droites graduées et tableaux
def axe_gradue(xa, xb, y, ticks, xs, coul="otInk!75"):
    """Droite graduée horizontale (cm) de xa à xb à la hauteur y ; ticks = abscisses (cm) des graduations."""
    s = f"\\draw[{coul},line width=0.7pt,-{{Stealth[length=1.8mm]}}] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    CTX["segs"].append(((xa, y), (xb, y)))
    for t in ticks:
        s += f"\\draw[{coul},line width=0.6pt] ({f(t)},{f(y - 0.08)}) -- ({f(t)},{f(y + 0.08)});\n"
        CTX["segs"].append(((t, y - 0.08), (t, y + 0.08)))
    for t in xs:
        s += f"\\draw[otMuted,line width=0.4pt] ({f(t)},{f(y - 0.05)}) -- ({f(t)},{f(y + 0.05)});\n"
    return s


def intervalle(xa, xb, y, ga, gb, coul=VD):
    s = f"\\draw[{coul},line width=2.4pt] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    CTX["segs"].append(((xa, y), (xb, y)))
    s += crochet(xa, y, ga == "f", coul) + crochet(xb, y, gb == "o", coul)
    return s


def cote(xa, xb, y, t, st, coul=OR):
    s = f"\\draw[{coul},line width=0.9pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    CTX["segs"].append(((xa, y), (xb, y)))
    s += noeud((xa + xb) / 2, y + 0.07, t, st, "south")
    return s


def tableau(x0, y0, larg, h, lignes, styles=None, fonds=None):
    styles, fonds = styles or {}, fonds or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    hs = list(h) if isinstance(h, (list, tuple)) else [h] * n
    ys = [y0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(ys[1])}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for (i, j), coul in fonds.items():
        s += f"\\fill[{coul}] ({f(xs[j])},{f(ys[i + 1])}) rectangle ({f(xs[j + 1])},{f(ys[i])});\n"
    for yy in ys:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(yy)}) -- ({f(xs[-1])},{f(yy)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(ys[-1])});\n"
    CTX["segs"].append(((x0, ys[-1]), (xs[-1], ys[-1])))
    CTX["segs"].append(((x0, y0), (xs[-1], y0)))
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, (ys[i] + ys[i + 1]) / 2, "\\strut " + t, st, garder=False)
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


def balayage(depart, borne):
    """Exécute la boucle « x = depart ; while x**2 < borne : x = x + 0.1 » et rend les valeurs testées."""
    x, vus = depart, []
    while x ** 2 < borne:
        vus.append(x)
        x = x + 0.1
    vus.append(x)
    return vus


def table_balayage(vus, nom, borne):
    lignes = [[f"${nom}$", f"${nom}^2$", f"test ${nom}^2 < {borne}$"]]
    styles, fonds = {}, {}
    for i, v in enumerate(vus, start=1):
        dernier, avant = i == len(vus), i == len(vus) - 1
        test = "faux : arrêt" if dernier else ("vrai : on ajoute $0{,}1$" if avant else "vrai")
        lignes.append([nb(round(v, 1)), nb(round(v * v, 4)), test])
        if dernier:
            for j in range(3):
                styles[(i, j)] = CV
            fonds[(i, 2)] = "otGreen!14"
        elif avant:
            styles[(i, 2)] = f"cel,text={OR}"
    return tableau(0, 0, [1.6, 1.6, 3.6], 0.52, lignes, styles, fonds)


PREAMBULE_EXTRA = r"""
\newfontfamily\otMono{FiraMono}[Extension=.otf, UprightFont=*-Regular, BoldFont=*-Medium]
""" + PREAMBULE_EXTRA


# ================================================================ outils propres à l'algorithmique
TN = "cel,text=otNavy"
TM = "cel,text=otMuted"
CO = f"cel,text={OR}"
FV = "otGreen!16"
FO = "otOrange!14"


def code(t):
    """Texte de programme en police à chasse fixe (caractères spéciaux de TeX protégés)."""
    for a, b in (("%", "\\%"), ("_", "\\_"), ("#", "\\#")):
        t = t.replace(a, b)
    return "{\\otMono " + t + "}"


def cp(t):
    """Code en plus petit (8,5 pt) pour les cellules étroites."""
    return code("\\fontsize{8.5}{10}\\selectfont " + t)


def rect(x0, y0, x1, y1, fond, bord="otMuted", ep=0.6):
    CTX["segs"] += [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    return (f"\\fill[{fond}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
            f"\\draw[{bord},line width={ep}pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n")


def trait(p, q, st):
    CTX["segs"].append((p, q))
    return f"\\draw[{st}] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"


def grille(lignes, larg, h, verts=(), oranges=(), muets=(), entete_col=False):
    """Tableau : première ligne d'en-tête ; cellules vertes, orange ou grisées."""
    styles, fonds = {}, {}
    for (i, j) in verts:
        styles[(i, j)] = CV
        fonds[(i, j)] = FV
    for (i, j) in oranges:
        styles[(i, j)] = CO
        fonds[(i, j)] = FO
    for (i, j) in muets:
        styles[(i, j)] = TM
    if entete_col:
        for i in range(1, len(lignes)):
            styles.setdefault((i, 0), TN)
            fonds.setdefault((i, 0), "otNavy!8")
    return tableau(0, 0, larg, h, lignes, styles, fonds)


def liste(vals, w=0.72, h=0.62, verts=(), oranges=(), indices=True, y0=0.0):
    """Cases d'une liste Python, indices dessous."""
    s = ""
    for i, v in enumerate(vals):
        x = i * w
        if i in verts:
            fond, bord, st = FV, VD, CV
        elif i in oranges:
            fond, bord, st = FO, OR, CO
        else:
            fond, bord, st = "white", BL, "cel"
        s += rect(x, y0, x + w, y0 + h, fond, bord, 0.8)
        s += noeud(x + w / 2, y0 + h / 2, code(str(v)), st, garder=False)
        if indices:
            s += noeud(x + w / 2, y0 - 0.1, code(str(i)), "cel,text=otMuted", "north")
    return s


def suivi(cols, etats, tete):
    """Lignes d'un tableau de suivi : etats = liste de dictionnaires (None = pas encore de valeur)."""
    lignes = [tete]
    for e in etats:
        lignes.append([e.get(c, "") if isinstance(e.get(c, ""), str) else code(str(e[c])) for c in cols])
    return lignes


def tour(v):
    return "–" if v is None else code(str(v))


# ================================================================ outils propres au chapitre
from fractions import Fraction as Fr

PI = math.pi
R3 = math.sqrt(3)
POINTILLE = "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt"
PROJV = f"{VD},line width=0.8pt,dash pattern=on 3pt off 2pt"
PROJN = f"{BL},line width=0.7pt,dash pattern=on 3pt off 2pt"
DROITEO = f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt"
ARV = f"{VD},line width=1.6pt,{FLECHE}"
LG = "legG"
LN = "leg,text=otNavy"
DROITE = "otInk!60,line width=1.1pt"
COURBE = f"{BL},line width=1.3pt"
ARCV = f"{VD},line width=2.6pt"


def mil(n):
    """Entier écrit avec des espaces fines entre les milliers (pour TeX)."""
    s = str(int(n))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    g.insert(0, s)
    return "\\,".join(g)


def fleche(pts, st):
    """Flèche polygonale (cm) ; chaque morceau est mémorisé pour le placement."""
    for p, q in zip(pts, pts[1:]):
        CTX["segs"].append((p, q))
    return f"\\draw[{st}] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in pts) + ";\n"


def repere_q(x0, x1, y0, y1, kx, ky, px, py, lx, ly, vx=(), vy=(), axes=True):
    """Repère quadrillé ; graduations écrites dans les marges (sous le quadrillage et à sa gauche), jamais sur un
    trait ; vx, vy : (valeur, style) des graduations à écrire en couleur."""
    _reset()
    CTX["R"] = (x0, x1, y0, y1, kx, ky)
    s = ""
    i0, i1 = math.ceil(x0 / px - 1e-9), math.floor(x1 / px + 1e-9)
    j0, j1 = math.ceil(y0 / py - 1e-9), math.floor(y1 / py + 1e-9)
    for i in range(i0, i1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(X(i * px))},{f(Y(y0))}) -- ({f(X(i * px))},{f(Y(y1))});\n"
    for j in range(j0, j1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(X(x0))},{f(Y(j * py))}) -- ({f(X(x1))},{f(Y(j * py))});\n"
    if axes:
        ya = 0 if y0 <= 0 <= y1 else y0
        xa = 0 if x0 <= 0 <= x1 else x0
        s += f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({f(X(x0))},{f(Y(ya))}) -- ({f(X(x1) + 0.3)},{f(Y(ya))});\n"
        s += f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({f(X(xa))},{f(Y(y0))}) -- ({f(X(xa))},{f(Y(y1) + 0.3)});\n"
        CTX["axes_segs"] = [((X(x0), Y(ya)), (X(x1) + 0.3, Y(ya))), ((X(xa), Y(y0)), (X(xa), Y(y1) + 0.3))]
    cx, cy = dict(vx), dict(vy)
    for v in lx:
        s += noeud(X(v), Y(y0) - 0.1, nb(v), cx.get(v, LG), "north")
    for v in ly:
        s += noeud(X(x0) - 0.1, Y(v), nb(v), cy.get(v, LG), "east")
    return s


def gx(v, t, st=LG):
    """Graduation écrite sous le quadrillage, à l'abscisse v."""
    return noeud(X(v), Y(CTX["R"][2]) - 0.1, t, st, "north")


def gy(v, t, st=LG):
    """Graduation écrite à gauche du quadrillage, à l'ordonnée v."""
    return noeud(X(CTX["R"][0]) - 0.1, Y(v), t, st, "east")


def noms_axes(nx, ny):
    x0, x1, y0, y1 = CTX["R"][:4]
    ya = 0 if y0 <= 0 <= y1 else y0
    xa = 0 if x0 <= 0 <= x1 else x0
    return noeud(X(x1) + 0.42, Y(ya), nx, LG, "west") + noeud(X(xa), Y(y1) + 0.4, ny, LG, "south")


def pi_t(q):
    """Texte TeX de q·π (q fraction)."""
    q = Fr(q)
    if q == 0:
        return "$0$"
    sg = "-" if q < 0 else ""
    a, b = abs(q.numerator), q.denominator
    num = "\\pi" if a == 1 else f"{a}\\pi"
    return f"${sg}{num}$" if b == 1 else f"${sg}\\dfrac{{{num}}}{{{b}}}$"


def pt(p, coul, r=0.075):
    """Point plein (cm) ; mémorisé comme obstacle pour les étiquettes."""
    CTX["boites"].append((p[0] - r, p[1] - r, p[0] + r, p[1] + r))
    return f"\\fill[{coul}] ({f(p[0])},{f(p[1])}) circle ({r});\n"


# ---------------------------------------------------------------- cercle trigonométrique (cm)
def Mc(t, R, c=(0, 0)):
    return (c[0] + R * math.cos(t), c[1] + R * math.sin(t))


def _arc_segs(t1, t2, R, c=(0, 0)):
    n = max(8, int(abs(t2 - t1) / (2 * PI) * 120))
    pts = [Mc(t1 + (t2 - t1) * i / n, R, c) for i in range(n + 1)]
    for p, q in zip(pts, pts[1:]):
        CTX["segs"].append((p, q))
    return pts


def cercle_u(R, c=(0, 0), lim=1.25, O=True):
    """Axes (flèches) et cercle trigonométrique de rayon R cm centré en c."""
    cx, cy = c
    L = lim * R
    s = f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(cx - L)},{f(cy)}) -- ({f(cx + L)},{f(cy)});\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(cx)},{f(cy - L)}) -- ({f(cx)},{f(cy + L)});\n"
    CTX["axes_segs"] += [((cx - L, cy), (cx + L, cy)), ((cx, cy - L), (cx, cy + L))]
    s += f"\\draw[{BL},line width=1pt] ({f(cx)},{f(cy)}) circle ({f(R)});\n"
    _arc_segs(0, 2 * PI, R, c)
    if O:
        s += noeud(cx - 0.05, cy - 0.05, "$O$", LG, "north east")
    return s


def arc_c(t1, t2, R, st, c=(0, 0)):
    pts = _arc_segs(t1, t2, R, c)
    x, y = pts[0]
    return f"\\draw[{st}] ({f(x)},{f(y)}) arc ({math.degrees(t1):.3f}:{math.degrees(t2):.3f}:{f(R)});\n"


NOMS8 = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]


def radial(t):
    k = round((t % (2 * PI)) / (PI / 4)) % 8
    return [NOMS8[k], NOMS8[(k + 1) % 8], NOMS8[(k - 1) % 8], NOMS8[(k + 2) % 8], NOMS8[(k - 2) % 8]]


def lab_c(t, R, txt, st, c=(0, 0), d=0.12):
    x, y = Mc(t, R, c)
    return etiq(x, y, txt, st, radial(t), d, cm=True)


# ---------------------------------------------------------------- tableau de signes
def tabsignes(vals, lignes, c0=2.3, pas=1.7, hs=None, verts=(), y0=0.0):
    """Tableau de signes : vals = ligne des x (extrémités comprises) ; lignes = (libellé, cases, style) où les
    cases alternent le signe sur chaque intervalle et la marque de chaque valeur intérieure (« z » : 0 sur un
    trait, « t » : trait seul, « d » : double barre d'une valeur interdite) ; verts = (rang, case) surlignées."""
    n = len(vals)
    xs = [c0 + 0.5 + i * pas for i in range(n)]
    tot = xs[-1] + 0.5
    nl = 1 + len(lignes)
    hs = hs or [0.62] * nl
    ys = [y0]
    for h in hs:
        ys.append(ys[-1] - h)
    trait_ = "otMuted,line width=0.5pt"
    s = f"\\fill[otNavy!8] (0,{f(ys[0])}) rectangle ({f(tot)},{f(ys[1])});\n"
    for (r, j) in verts:
        ya, yb = ys[r], ys[r + 1]
        if j % 2 == 0:
            xa = c0 if j == 0 else xs[j // 2]
            xb = tot if j == 2 * (n - 1) else xs[j // 2 + 1]
        else:
            xp = xs[j // 2 + 1]
            xa, xb = xp - 0.3, xp + 0.3
        s += f"\\fill[otGreen!16] ({f(xa)},{f(yb)}) rectangle ({f(xb)},{f(ya)});\n"
    for yy in ys:
        s += f"\\draw[{trait_}] (0,{f(yy)}) -- ({f(tot)},{f(yy)});\n"
    for x in (0, c0, tot):
        s += f"\\draw[{trait_}] ({f(x)},{f(ys[0])}) -- ({f(x)},{f(ys[-1])});\n"
    CTX["segs"] += [((0, ys[0]), (tot, ys[0])), ((0, ys[-1]), (tot, ys[-1]))]
    s += noeud(c0 / 2, (ys[0] + ys[1]) / 2, "$x$", "cel,text=otNavy", garder=False)
    for x, v in zip(xs, vals):
        s += noeud(x, (ys[0] + ys[1]) / 2, v, "cel,text=otNavy", garder=False)
    for r, (lab, cases, st) in enumerate(lignes, start=1):
        ya, yb = ys[r], ys[r + 1]
        yc = (ya + yb) / 2
        st = st or "cel"
        s += noeud(c0 / 2, yc, lab, "cel,text=otNavy", garder=False)
        for j, c in enumerate(cases):
            stc = CV if (r, j) in verts else st
            if j % 2 == 0:
                k = j // 2
                s += noeud((xs[k] + xs[k + 1]) / 2, yc, "$+$" if c == "+" else "$-$", stc, garder=False)
                continue
            xp = xs[j // 2 + 1]
            if c == "z":
                s += f"\\draw[{trait_}] ({f(xp)},{f(ya)}) -- ({f(xp)},{f(yc + 0.18)});\n"
                s += f"\\draw[{trait_}] ({f(xp)},{f(yc - 0.18)}) -- ({f(xp)},{f(yb)});\n"
                s += noeud(xp, yc, "$0$", stc, garder=False)
            elif c == "t":
                s += f"\\draw[{trait_}] ({f(xp)},{f(ya)}) -- ({f(xp)},{f(yb)});\n"
            else:
                for dx in (-0.035, 0.035):
                    s += f"\\draw[otInk,line width=0.6pt] ({f(xp + dx)},{f(ya)}) -- ({f(xp + dx)},{f(yb)});\n"
    return s




# ================================================================ outils du chapitre 460 (plan complexe)
ARB = f"{BL},line width=1.3pt,{FLECHE}"
ARO = f"{OR},line width=1.2pt,{FLECHE}"
LR = f"leg,text={RG}"
LVW, LNW, LOW, LGW, LRW = LV + W, LN + W, LO + W, LG + W, LR + W
TRAITF = f"{BL},line width=1pt"
DIAM = f"{BL},line width=1pt,dash pattern=on 4pt off 2pt"
R2 = math.sqrt(2)
L3 = math.log(3)


_repere_q0 = repere_q


def repere_q(x0, x1, y0, y1, kx, ky, px, py, lx, ly, vx=(), vy=(), axes=True):
    """Repère quadrillé ; le pas du quadrillage est mémorisé : les étiquettes se logent entre deux lignes."""
    s = _repere_q0(x0, x1, y0, y1, kx, ky, px, py, lx, ly, vx, vy, axes)
    CTX["pas"] = (px * kx, py * ky)
    return s


def vec(p, q, st):
    """Vecteur (unités du repère) de p à q."""
    return fleche([P(*p), P(*q)], st)


def pt_r(p, coul, r=0.075):
    return pt(P(*p), coul, r)


def disque(c, r, fond):
    """Remplissage d'un disque (unités du repère, kx = ky) : à placer AVANT le quadrillage."""
    cx, cy = P(*c)
    return f"\\fill[{fond}] ({f(cx)},{f(cy)}) circle ({f(X(r) - X(0))});\n"


def cercle_r(c, r, st):
    """Cercle (unités du repère, kx = ky), mémorisé pour le placement des étiquettes."""
    cx, cy = P(*c)
    R = X(r) - X(0)
    _arc_segs(0, 2 * PI, R, (cx, cy))
    return f"\\draw[{st}] ({f(cx)},{f(cy)}) circle ({f(R)});\n"


def angle_droit(a, b, c, st, t=0.22):
    """Marque d'angle droit au sommet b (cm)."""
    ux, uy = a[0] - b[0], a[1] - b[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n * t, uy / n * t
    vx, vy = c[0] - b[0], c[1] - b[1]
    m = math.hypot(vx, vy)
    vx, vy = vx / m * t, vy / m * t
    p1, p2, p3 = (b[0] + ux, b[1] + uy), (b[0] + ux + vx, b[1] + uy + vy), (b[0] + vx, b[1] + vy)
    return f"\\draw[{st}] ({f(p1[0])},{f(p1[1])}) -- ({f(p2[0])},{f(p2[1])}) -- ({f(p3[0])},{f(p3[1])});\n"


def coche(p, q, st, n=1):
    """Codage de longueurs égales : n petits traits au milieu de [pq] (cm)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    s = ""
    for i in range(n):
        o = (i - (n - 1) / 2) * 0.09
        cx, cy = mx + o * ux, my + o * uy
        s += f"\\draw[{st}] ({f(cx - 0.13 * nx)},{f(cy - 0.13 * ny)}) -- ({f(cx + 0.13 * nx)},{f(cy + 0.13 * ny)});\n"
    return s


def cote_v(x, ya, yb, t, st, coul=OR, cote_txt="east", ytxt=None):
    """Cote verticale (cm) : double flèche de ya à yb à l'abscisse x, texte à droite (east) ou à gauche."""
    s = f"\\draw[{coul},line width=0.9pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f(x)},{f(ya)}) -- ({f(x)},{f(yb)});\n"
    CTX["segs"].append(((x, ya), (x, yb)))
    d = 0.08 if cote_txt == "east" else -0.08
    return s + noeud(x + d, (ya + yb) / 2 if ytxt is None else ytxt, t, st, "west" if cote_txt == "east" else "east")


def mi(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


# ================================================================ quiz 1 : forme algébrique, conjugué, module

# ================================================================ outils communs (465 →) : tableaux, matrices
ARV1 = f"{VD},line width=1pt,{FLECHE}"
ARN1 = f"{BL},line width=0.9pt,{FLECHE}"
TIRETS_O = f"{OR},line width=0.8pt,dash pattern=on 3pt off 2pt"
MU = "otMuted"


def e(v):
    """Entier en mode math."""
    return f"${'-' if v < 0 else ''}{mil(abs(v))}$"


def fr(v, d=True):
    """Rationnel en mode math (fraction si besoin)."""
    v = Fr(v)
    if v.denominator == 1:
        return e(v.numerator)
    sg = "-" if v < 0 else ""
    return f"${sg}\\{'d' if d else ''}frac{{{abs(v.numerator)}}}{{{v.denominator}}}$"


def tab(lignes, larg, h, verts=(), fv=(), oranges=(), entetes=(0,), col0=False, gris=(), x0=0.0, y0=0.0, auto=True):
    """Tableau : lignes d'en-tête (texte bleu), cellules vertes (fv : sur fond vert), orange ou grises ; chaque
    colonne est élargie si un texte la remplit (marge de 0,22 cm), sauf auto=False (matrices dans les cases) ;
    tab.w = largeur totale, tab.larg = colonnes."""
    larg = list(larg)
    if auto:
        for j in range(len(larg)):
            larg[j] = max(larg[j], max(_largeur(l[j])[0] for l in lignes if j < len(l)) + 0.22)
    tab.w, tab.larg = sum(larg), larg
    styles, fonds = {}, {}
    for i in entetes:
        for j in range(len(lignes[i])):
            styles[(i, j)] = TN
            if i != 0:
                fonds[(i, j)] = "otNavy!8"
    if col0:
        for i in range(len(lignes)):
            if i not in entetes:
                styles[(i, 0)] = TN
                fonds[(i, 0)] = "otNavy!8"
    for c in gris:
        styles[c] = TM
    for c in verts:
        styles[c] = CV
    for c in fv:
        styles[c] = CV
        fonds[c] = FV
    for c in oranges:
        styles[c] = CO
        fonds[c] = FO
    return tableau(x0, y0, larg, h, lignes, styles, fonds)


def boite(xc, yc, w, h, t, st=TN, fond="white", bord=BL):
    s = rect(xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2, fond, bord, 0.8)
    s += noeud(xc, yc, t, st, garder=False)
    CTX["boites"].append((xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2))
    return s


def flux(etapes, cotes, w, h=0.62, gap=0.85, xl=0.2):
    """Chaîne verticale de boîtes (texte, vert ?) reliées par des flèches ; cotes[i] = justification écrite à
    droite de la flèche qui suit la boîte i."""
    s, y = "", 0.0
    for i, (t, v) in enumerate(etapes):
        s += boite(0, y, w, h, t, CV if v else TN, FV if v else "white", VD if v else BL)
        if i < len(etapes) - 1:
            y1, y2 = y - h / 2 - 0.07, y - h / 2 - gap + 0.07
            s += fleche([(0, y1), (0, y2)], ARN1)
            s += noeud(xl, (y1 + y2) / 2, cotes[i], LG, "west")
        y -= h + gap
    return s


def rond_ouvert(p, coul, r=0.085):
    """Point exclu (cm) : petit cercle blanc cerclé."""
    CTX["boites"].append((p[0] - r, p[1] - r, p[0] + r, p[1] + r))
    return f"\\draw[{coul},line width=0.9pt,fill=white] ({f(p[0])},{f(p[1])}) circle ({r});\n"


def _coef(v):
    if isinstance(v, str):
        return v
    v = Fr(v)
    if v.denominator == 1:
        return f"{'-' if v < 0 else ''}{abs(v.numerator)}"
    return f"{'-' if v < 0 else ''}\\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def pm(rows, coul=None):
    """Matrice entre parenthèses (sans $) ; coul[(i, j)] = couleur du coefficient."""
    coul = coul or {}
    lignes = []
    for i, r in enumerate(rows):
        cases = []
        for j, v in enumerate(r):
            t, c = _coef(v), coul.get((i, j))
            cases.append(f"\\textcolor{{{c}}}{{{t}}}" if c else t)
        lignes.append(" & ".join(cases))
    return "\\begin{pmatrix} " + " \\\\ ".join(lignes) + " \\end{pmatrix}"


def wpm(rows):
    """Largeur (cm) estimée d'une matrice entre parenthèses."""
    nc = len(rows[0])
    lg = [max(len(_re.sub(r"\\[a-z]+|[{}]", "", _coef(r[j]))) for r in rows) for j in range(nc)]
    return 0.4 + sum(0.19 * n + 0.08 for n in lg) + 0.3 * (nc - 1)


def hpm(rows):
    return 0.46 * len(rows) + 0.12


def bloc(x, y, t, st, w, h, ancre="west"):
    """Nœud de taille estimée à la main (matrices) : la boîte (w, h) sert au placement et à la légende."""
    CTX["boites"].append(_boite(x, y, w, h, ancre))
    return noeud(x, y, t, st, ancre, garder=False)


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mpow(A, n):
    R = [[int(i == j) for j in range(len(A))] for i in range(len(A))]
    for _ in range(n):
        R = mmul(R, A)
    return R


def madd(A, B, k=1):
    return [[A[i][j] + k * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mt(A):
    return [list(r) for r in zip(*A)]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


# ================================================================ chapitre 466 : données
A3 = [[2, 0, -1], [1, 3, 2]]
B3 = [[1, 4], [-2, 5], [3, 1]]
U2, V2 = [[1, 2], [0, 1]], [[1, 0], [3, 1]]
R6 = [[1, -1], [1, 0]]
AX = [[1, 3, 0], [0, 1, 3], [0, 0, 1]]
NX = madd(AX, ident(3), -1)


def mat_n(rows, coul=None):
    return "$" + pm(rows, coul) + "$"


# ================================================================ quiz 1 : matrices, produit matriciel
def a1_corrige():
    _reset()
    u = 0.42
    POINTS["a1"] = ((2, 3), (3, 4), (2, 4))
    xA = 0.0
    xB = xA + 3 * u + 0.6
    xC = xB + 4 * u + 0.6
    s = rect(xA, -2 * u, xA + 3 * u, 0, "otNavy!8", BL, 0.8)
    s += rect(xB, -3 * u, xB + 4 * u, 0, "otNavy!8", BL, 0.8)
    s += rect(xC, -2 * u, xC + 4 * u, 0, FV, VD, 0.8)
    s += noeud(xA + 1.5 * u, -u, f"$2 \\times \\textcolor{{{VD}}}{{3}}$", TN, garder=False)
    s += noeud(xB + 2 * u, -1.5 * u, f"$\\textcolor{{{VD}}}{{3}} \\times 4$", TN, garder=False)
    s += noeud(xC + 2 * u, -u, "$2 \\times 4$", CV, garder=False)
    s += noeud((xA + 3 * u + xB) / 2, -u, "$\\times$", LN, "center")
    s += noeud((xB + 4 * u + xC) / 2, -u, "$=$", LN, "center")
    for x, t, st in ((xA + 1.5 * u, "$A$", LN), (xB + 2 * u, "$B$", LN), (xC + 2 * u, "$AB$", LV)):
        s += noeud(x, -3 * u - 0.12, t, st, "north")
    s += legende("colonnes de $A$ = lignes de $B$ ($3 = 3$) :\\\\"
                 "$AB$ est de taille $2 \\times 4$ ; $BA$ demanderait $4 = 2$,\\\\"
                 "ce produit n'est pas défini", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    M = [[2, -1], [0, 3]]
    POINTS["a2"] = M
    lignes = [["", "colonne $1$", "colonne $2$"],
              ["ligne $1$", "$2\\,E_{1,1}$", "$-1\\,E_{1,2}$"],
              ["ligne $2$", "$0\\,E_{2,1}$", "$3\\,E_{2,2}$"]]
    s = tab(lignes, [1.4, 1.6, 1.6], 0.55, fv=[(1, 1), (1, 2), (2, 2)], gris=[(2, 1)], col0=True)
    s += legende("chaque coefficient multiplie la matrice élémentaire\\\\"
                 "de sa position : $2E_{1,1} - E_{1,2} + 3E_{2,2}$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    P = mmul(A3, B3)
    POINTS["a3"] = P
    wA, wB, wP = wpm(A3), wpm(B3), wpm(P)
    hA, hB = hpm(A3), hpm(B3)
    x = 0.0
    s = bloc(x, 0, mat_n(A3, {(1, j): VD for j in range(3)}), LN, wA, hA)
    s += noeud(x + wA / 2, hB / 2 + 0.08, "$A$", LN, "south")
    x += wA + 0.12
    s += noeud(x + 0.15, 0, "$\\times$", LN, "center")
    x += 0.42
    s += bloc(x, 0, mat_n(B3, {(i, 1): VD for i in range(3)}), LN, wB, hB)
    s += noeud(x + wB / 2, hB / 2 + 0.08, "$B$", LN, "south")
    x += wB + 0.12
    s += noeud(x + 0.15, 0, "$=$", LN, "center")
    x += 0.42
    s += bloc(x, 0, mat_n(P, {(1, 1): VD}), LN, wP, hA)
    s += noeud(x + wP / 2, hB / 2 + 0.08, "$AB$", LV, "south")
    s += legende(f"$[AB]_{{2,2}} = 1 \\times 4 + 3 \\times 5 + 2 \\times 1 = {P[1][1]}$ :\\\\"
                 "ligne $2$ de $A$, colonne $2$ de $B$", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def E(i, j, n=3):
    return [[int((r, c) == (i - 1, j - 1)) for c in range(n)] for r in range(n)]


def a4_corrige():
    _reset()
    prods = [((2, 3), (3, 1)), ((3, 2), (1, 2)), ((1, 3), (3, 1)), ((3, 1), (1, 2))]
    POINTS["a4"] = [mmul(E(*p), E(*q)) for p, q in prods]
    lignes = [["produit", "indices\\\\intérieurs", "résultat"]]
    fv, ors = [], []
    for k, ((i, j), (kk, l)) in enumerate(prods, start=1):
        eg = j == kk
        lignes.append([f"$E_{{{i},{j}}}E_{{{kk},{l}}}$", f"${j} {'=' if eg else '\\ne'} {kk}$",
                       f"$E_{{{i},{l}}}$" if eg else "$0$"])
        (fv if eg else ors).append((k, 2))
        if not eg:
            ors.append((k, 1))
    s = tab(lignes, [1.6, 1.6, 1.3], [0.86, 0.55, 0.55, 0.55, 0.55], fv=fv, oranges=ors)
    s += legende("$E_{i,j}E_{k,l} = \\delta_{j,k}E_{i,l}$ : si les indices intérieurs\\\\"
                 "sont égaux, on garde les indices extérieurs ;\\\\sinon, le produit est nul", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    _reset()
    A, X = [[2, 1], [-1, 3]], [[3], [2]]
    AXv = mmul(A, X)
    E12 = [[0, 1], [0, 0]]
    POINTS["a5"] = (AXv, [[3 * A[i][0] + 2 * A[i][1]] for i in range(2)], mmul(E12, E12))
    t1 = (f"$\\begin{{pmatrix}} 2 & 1 \\\\ -1 & 3 \\end{{pmatrix}}\\begin{{pmatrix}} 3 \\\\ 2 \\end{{pmatrix}}"
          f" = 3\\begin{{pmatrix}} 2 \\\\ -1 \\end{{pmatrix}} + 2\\begin{{pmatrix}} 1 \\\\ 3 \\end{{pmatrix}}"
          f" = \\textcolor{{{VD}}}{{\\begin{{pmatrix}} {AXv[0][0]} \\\\ {AXv[1][0]} \\end{{pmatrix}}}}$")
    t2 = (f"$E_{{1,2}}E_{{1,2}} = \\begin{{pmatrix}} 0 & 1 \\\\ 0 & 0 \\end{{pmatrix}}\\begin{{pmatrix}} 0 & 1 \\\\ 0 & 0 \\end{{pmatrix}}"
          f" = \\textcolor{{{OR}}}{{\\begin{{pmatrix}} 0 & 0 \\\\ 0 & 0 \\end{{pmatrix}}}}$")
    s = bloc(0, 0, t1, LN, 6.0, 1.05, "center")
    s += bloc(0, -1.35, t2, LN, 5.2, 1.05, "center")
    s += legende("$AX = 3C_1 + 2C_2$ : la combinaison des colonnes de $A$ ;\\\\"
                 "un produit nul sans facteur nul : $E_{1,2}^2 = 0$", LV)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : transposée, anneau des matrices
def b1_corrige():
    _reset()
    POINTS["b1"] = ((2, 2), (2, 2), (3, 3))
    lignes = [["matrice", "tailles", "résultat"],
              ["$(AB)^\\top$", "$AB$ : $(2 \\times 3)(3 \\times 2)$", "$2 \\times 2$"],
              ["$B^\\top A^\\top$", "$(2 \\times 3)(3 \\times 2)$", "$2 \\times 2$"],
              ["$A^\\top B^\\top$", "$(3 \\times 2)(2 \\times 3)$", "$3 \\times 3$"]]
    s = tab(lignes, [1.5, 2.6, 1.3], 0.55, fv=[(2, 0), (2, 2)], oranges=[(3, 0), (3, 2)])
    s += legende("$B^\\top A^\\top$ a la taille de $(AB)^\\top$, mais pas $A^\\top B^\\top$ :\\\\"
                 "la transposée renverse l'ordre des facteurs", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    UV, VU = mmul(U2, V2), mmul(V2, U2)
    POINTS["b2"] = (UV, VU)
    dif = {(i, j): OR for i in range(2) for j in range(2) if UV[i][j] != VU[i][j]}
    w = wpm(UV) + 0.75
    s = bloc(0, 0, "$UV = " + pm(UV, dif) + "$", LN, w, 1.05)
    s += noeud(w + 0.3, 0, "$\\ne$", LO, "center")
    s += bloc(w + 0.6, 0, "$VU = " + pm(VU, dif) + "$", LN, w, 1.05)
    s += legende("les coefficients diagonaux diffèrent : $UV \\ne VU$ ;\\\\"
                 "$\\mathcal{M}_2(\\mathbb{R})$ n'est pas commutatif", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    pw = [mpow(R6, k) for k in range(1, 7)]
    POINTS["b3"] = pw
    lignes = [["$A$", "$A^2$", "$A^3 = -I_2$"], [mat_n(p) for p in pw[:3]],
              ["$A^4 = -A$", "$A^5 = -A^2$", "$A^6 = I_2$"], [mat_n(p) for p in pw[3:]]]
    s = tab(lignes, [1.9, 1.9, 1.9], [0.55, 1.1, 0.55, 1.1], entetes=(0, 2), verts=[(1, 2)], fv=[(3, 2)],
            auto=False)
    s += legende("$A^3 = -I_2$, donc $A^6 = \\left(A^3\\right)^2 = I_2$ ;\\\\"
                 "aucune puissance d'exposant $1$ à $5$ ne vaut $I_2$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    Ms = [[[0, 4], [-4, 0]], [[3, -9], [1, -3]], [[0, 2], [Fr(1, 2), 0]], [[1, 2], [0, 0]]]
    car = [[[Fr(x) for x in r] for r in mmul(M, M)] for M in Ms]
    POINTS["b4"] = (car, [mt(M) for M in Ms])
    props = ["$A^\\top = -A$", "$A^2 = 0$", "$A^2 = I_2$", "$A^2 = A$"]
    lignes = [["$A$", "$A^\\top$", "$A^2$", "propriété"]]
    for M, C, p in zip(Ms, car, props):
        dM = [["\\dfrac{1}{2}" if v == Fr(1, 2) else v for v in r] for r in M]
        lignes.append([mat_n(dM), mat_n(mt(dM)), mat_n(C), p])
    vs = [(1, 1), (2, 2), (3, 2), (4, 2)]
    s = tab(lignes, [1.6, 1.6, 1.85, 2.0], [0.55, 1.1, 1.1, 1.35, 1.1], verts=vs,
            fv=[(i, 3) for i in range(1, 5)], auto=False)
    s += legende("chaque matrice vérifie une seule\\\\des quatre propriétés", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    _reset()
    N = [[0, 2, 5], [0, 0, -1], [0, 0, 0]]
    POINTS["b5"] = (mpow(N, 2), mpow(N, 3))
    st = "\\ast"
    g = lambda v: st if v else f"\\textcolor{{{MU}}}{{0}}"
    gros = lambda M: [[g(v) for v in r] for r in M]
    w, h = 1.65, hpm(N)
    x = 0.0
    s = ""
    for k, (M, nom) in enumerate(((N, "$N$"), (mpow(N, 2), "$N^2$"), (mpow(N, 3), "$N^3 = 0$"))):
        s += bloc(x, 0, "$" + pm(gros(M)) + "$", LN, w, h)
        s += noeud(x + w / 2, h / 2 + 0.08, nom, LV if k == 2 else LN, "south")
        x += w + 0.55
    s += legende("$\\ast$ : coefficient éventuellement non nul ;\\\\"
                 "à chaque produit par $N$, la bande des $\\ast$\\\\"
                 "recule d'un cran : $N^3 = 0$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : opérations, systèmes, inverse
def c1_corrige():
    _reset()
    T = [[1, 0, 0], [0, 1, 0], [4, 0, 1]]
    POINTS["c1"] = mmul(T, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    wT = wpm(T)
    s = bloc(0, 0, mat_n(T, {(2, 0): VD}), LN, wT, hpm(T))
    s += noeud(wT / 2, hpm(T) / 2 + 0.08, "$T_{3,1}(4)$", LN, "south")
    x = wT + 0.08
    tL = "$\\begin{pmatrix} L_1 \\\\ L_2 \\\\ L_3 \\end{pmatrix}$"
    s += bloc(x, 0, tL, LN, 0.95, hpm(T))
    s += noeud(x + 0.48, hpm(T) / 2 + 0.08, "$\\vphantom{T_{3,1}(4)}A$", LN, "south")
    x += 0.95 + 0.1
    s += noeud(x + 0.15, 0, "$=$", LN, "center")
    x += 0.42
    tR = f"$\\begin{{pmatrix}} L_1 \\\\ L_2 \\\\ \\textcolor{{{VD}}}{{L_3 + 4L_1}} \\end{{pmatrix}}$"
    s += bloc(x, 0, tR, LN, 1.75, hpm(T))
    s += legende("la ligne $3$ de $T_{3,1}(4)$ est $(4, 0, 1)$ : la ligne $3$ du produit\\\\"
                 "vaut $4L_1 + L_3$ ; les autres lignes sont inchangées", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    s = repere_q(-1, 2, -3, 4, 1.5, 0.6, 0.5, 1, [-1, 1, 2], [-2, 2, 4])
    d1, d2 = (lambda x: 3 * x - 2), (lambda x: 3 * x + 0.5)
    s += courbe(d1, -1, 2, COURBE)
    s += courbe(d2, -1, 2, f"{OR},line width=1.3pt")
    POINTS["c2"] = (d2(0.6) - d1(0.6), [(x, d1(x), d2(x)) for x in (0, 1)])
    s += cote_v(X(0.6), Y(d1(0.6)), Y(d2(0.6)), "$\\dfrac{5}{2}$", LNW, BL, "east", Y(d1(0.6)) + 1.02)
    s += cles([(COURBE, "$y = 3x - 2$"), (f"{OR},line width=1.3pt", "$y = 3x + \\frac{1}{2}$")])
    s += legende("deux droites parallèles (même pente $3$) et distinctes :\\\\"
                 "aucun point commun ; $L_2 + 2L_1$ donne $0 = 5$", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    A = [[3, 5], [1, 2]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    Inv = [[A[1][1] // det, -A[0][1] // det], [-A[1][0] // det, A[0][0] // det]]
    POINTS["c3"] = (det, Inv, mmul(A, Inv))
    t1 = f"$ad - bc = 3 \\times 2 - 5 \\times 1 = {det}$"
    t2 = "$A^{-1} = " + pm(Inv, {(0, 1): VD}) + "$"
    t3 = "$AA^{-1} = " + pm(A) + pm(Inv) + " = " + pm(mmul(A, Inv)) + "$"
    s = bloc(0, 0, t1, LN, 4.0, 0.45, "center")
    s += bloc(0, -0.95, t2, LN, 2.9, 1.05, "center")
    s += bloc(0, -2.25, t3, LN, 5.3, 1.05, "center")
    s += legende("on échange $a$ et $d$, on change les signes de $b$ et de $c$,\\\\"
                 "puis on divise par $ad - bc = 1$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    ech = [[1, 1, 1, 6], [0, 1, 2, 8], [0, 0, 1, 3]]
    POINTS["c4"] = ech
    lignes = [["", "$x$", "$y$", "$z$", "second\\\\membre"]]
    for k, r in enumerate(ech, start=1):
        lignes.append([f"$L_{k}$"] + [e(v) for v in r])
    piv = [(1, 1), (2, 2), (3, 3)]
    zer = [(i, j) for i in range(1, 4) for j in range(1, 4) if ech[i - 1][j - 1] == 0]
    s = tab(lignes, [0.8, 0.7, 0.7, 0.7, 1.75], [0.95, 0.55, 0.55, 0.55], fv=piv, gris=zer, col0=True)
    s += legende("système échelonné, pivots en vert : $z = 3$,\\\\"
                 "puis $y = 8 - 2 \\times 3 = 2$, puis $x = 6 - 2 - 3 = 1$", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    _reset()
    POINTS["c5"] = (mmul([[2, 5], [0, 0]], [[5], [-2]]),
                    [Fr(l) + 1 / Fr(l) for l in (1, 2, 3)])
    t1 = f"$T_{{1,2}}(\\lambda)\\,T_{{1,2}}(-\\lambda) = I_n + (\\lambda - \\lambda)E_{{1,2}} = \\textcolor{{{VD}}}{{I_n}}$"
    t2 = (f"$T_{{1,2}}(\\lambda)\\,T_{{1,2}}\\left(\\frac{{1}}{{\\lambda}}\\right) = I_n + "
          f"\\left(\\lambda + \\frac{{1}}{{\\lambda}}\\right)E_{{1,2}} \\textcolor{{{OR}}}{{{{}}\\ne I_n}}$")
    t3 = (f"$\\begin{{pmatrix}} 2 & 5 \\\\ 0 & \\textcolor{{{OR}}}{{0}} \\end{{pmatrix}}"
          f"\\begin{{pmatrix}} 5 \\\\ -2 \\end{{pmatrix}} = \\begin{{pmatrix}} 0 \\\\ 0 \\end{{pmatrix}}$")
    s = bloc(0, 0, t1, LN, 5.6, 0.5, "center")
    s += bloc(0, -0.75, t2, LN, 6.4, 0.7, "center")
    s += bloc(0, -1.9, t3, LN, 3.6, 1.05, "center")
    s += legende("l'inverse de $T_{1,2}(\\lambda)$ est $T_{1,2}(-\\lambda)$ ;\\\\"
                 "un $0$ sur la diagonale d'une triangulaire\\\\"
                 "donne une solution non nulle de $AX = 0$", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : A = I₃ + N
def x1_corrige():
    _reset()
    POINTS["x1"] = NX
    t = "$N = A - I_3 = " + pm(NX, {(0, 1): VD, (1, 2): VD}) + " = 3E_{1,2} + 3E_{2,3}$"
    s = bloc(0, 0, t, LN, 5.6, hpm(NX), "center")
    s += legende("on retire les $1$ de la diagonale ;\\\\"
                 "coefficients non nuls en position $(1, 2)$ et $(2, 3)$\\\\"
                 "(ligne d'abord, colonne ensuite)", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    At, S = mt(AX), madd(AX, mt(AX))
    POINTS["x2"] = (At, S)
    w1, w2 = wpm(At) + 0.75, wpm(S) + 1.35
    s = bloc(0, 0, "$A^\\top = " + pm(At, {(1, 0): VD, (2, 1): VD}) + "$", LN, w1, hpm(At))
    s += bloc(w1 + 0.5, 0, "$A + A^\\top = " + pm(S, {(0, 1): VD, (1, 0): VD, (1, 2): VD, (2, 1): VD}) + "$",
              LN, w2, hpm(S))
    s += legende("$A^\\top$ : les coefficients passent sous la diagonale ;\\\\"
                 "$A + A^\\top$ : symétrique par rapport à la diagonale", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    E12, E23 = E(1, 2), E(2, 3)
    POINTS["x3"] = (mmul(E12, E12), mmul(E12, E23), mmul(E23, E12), mmul(E23, E23), mmul(NX, NX))
    lignes = [["$\\times$", "$E_{1,2}$", "$E_{2,3}$"],
              ["$E_{1,2}$", "$0$", "$E_{1,3}$"],
              ["$E_{2,3}$", "$0$", "$0$"]]
    s = tab(lignes, [1.0, 1.1, 1.1], 0.55, fv=[(1, 2)], gris=[(1, 1), (2, 1), (2, 2)], col0=True)
    s += legende("facteur de la ligne $\\times$ facteur de la colonne :\\\\"
                 "$N^2 = 9\\left(E_{1,2} + E_{2,3}\\right)^2 = 9E_{1,3}$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    ns = range(1, 5)
    pw = [mpow(AX, n) for n in ns]
    POINTS["x4"] = [(p[0][1], p[0][2]) for p in pw]
    lignes = [["$n$"] + [e(n) for n in ns],
              ["$\\left[A^n\\right]_{1,2}$"] + [e(p[0][1]) for p in pw],
              ["$\\left[A^n\\right]_{1,3}$"] + [e(p[0][2]) for p in pw],
              ["$9\\binom{n}{2}$"] + [e(9 * n * (n - 1) // 2) for n in ns]]
    s = tab(lignes, [1.5] + [0.75] * 4, [0.55, 0.62, 0.62, 0.7], verts=[(2, j) for j in range(1, 5)],
            fv=[(3, j) for j in range(1, 5)], col0=True)
    s += legende("puissances calculées directement : $\\left[A^n\\right]_{1,2} = 3n$,\\\\"
                 "et $\\left[A^n\\right]_{1,3} = 9\\binom{n}{2}$, comme le donne le binôme", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def T(i, j, lam, n=3):
    return madd(ident(n), E(i, j, n), lam)


def x5_corrige():
    _reset()
    P23 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    POINTS["x5"] = (mmul(T(1, 2, -3), AX), mmul(T(2, 3, -3), AX), mmul(AX, T(2, 3, -3)), mmul(P23, AX),
                    mmul(T(1, 2, -3), mmul(T(2, 3, -3), AX)))
    lignes = [["opération", "produit", "côté"],
              ["$L_1 \\leftarrow L_1 - 3L_2$", "$T_{1,2}(-3)\\,A$", "gauche"],
              ["$L_2 \\leftarrow L_2 - 3L_3$", "$T_{2,3}(-3)\\,A$", "gauche"],
              ["$C_3 \\leftarrow C_3 - 3C_2$", "$A\\,T_{2,3}(-3)$", "droite"],
              ["$L_2 \\leftrightarrow L_3$", "$P_{2,3}\\,A$", "gauche"]]
    s = tab(lignes, [2.4, 1.9, 1.8], 0.55, fv=[(i, 1) for i in range(1, 5)])
    s += legende("à gauche, les lignes ; à droite, les colonnes ;\\\\"
                 "$A\\,T_{i,j}(\\lambda)$ effectue $C_j \\leftarrow C_j + \\lambda C_i$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    POINTS["x6"] = (NX, mmul(NX, [[7], [2], [3]]))
    lignes = [["", "$x$", "$y$", "$z$", "second\\\\membre"]]
    for k, (r, b) in enumerate(zip(NX, ["$6$", "$9$", "$m$"]), start=1):
        lignes.append([f"$L_{k}$"] + [e(v) for v in r] + [b])
    zer = [(i, j) for i in range(1, 3) for j in range(1, 4) if NX[i - 1][j - 1] == 0]
    s = tab(lignes, [0.8, 0.7, 0.7, 0.7, 1.75], [0.95, 0.55, 0.55, 0.55], fv=[(1, 2), (2, 3)], gris=zer,
            oranges=[(3, j) for j in range(1, 5)], col0=True)
    s += legende("la ligne $3$ s'écrit $0 = m$ :\\\\compatible si et seulement si $m = 0$ ;\\\\"
                 "alors $y = 2$, $z = 3$, et $x$ quelconque", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    _reset()
    Inv = madd(madd(ident(3), NX, -1), mmul(NX, NX))
    POINTS["x7"] = (Inv, mmul(AX, Inv), mmul(madd(ident(3), NX), madd(ident(3), NX, -1)))
    t1 = "$A^{-1} = I_3 - N + N^2 = " + pm(Inv, {(0, 2): VD}) + "$"
    t2 = "$(I_3 + N)\\left(I_3 - N + N^2\\right) = I_3 + N^3 = I_3$"
    s = bloc(0, 0, t1, LN, 5.4, hpm(Inv), "center")
    s += bloc(0, -1.25, t2, LN, 5.4, 0.5, "center")
    s += legende("comme pour $(1 + x)^{-1} = 1 - x + x^2 - \\dots$,\\\\"
                 "la somme s'arrête à $N^2$, car $N^3 = 0$ ;\\\\coefficient $(1, 3)$ : $9$", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    _reset()
    P1, P2 = mmul(T(2, 3, 3), T(1, 2, 3)), mmul(T(1, 2, 3), T(2, 3, 3))
    POINTS["x8"] = (P1, P2)
    lignes = [["produit", "terme croisé", "résultat"],
              ["$T_{2,3}(3)\\,T_{1,2}(3)$", "$9E_{2,3}E_{1,2} = 0$", "$A$"],
              ["$T_{1,2}(3)\\,T_{2,3}(3)$", "$9E_{1,2}E_{2,3} = 9E_{1,3}$", "$A + 9E_{1,3}$"]]
    s = tab(lignes, [2.2, 2.4, 1.4], 0.55, fv=[(1, 2)], verts=[(1, 1)], oranges=[(2, 1), (2, 2)])
    s += legende("chaque produit vaut $I_3 + N$ plus un terme croisé ;\\\\"
                 "il ne s'annule que dans l'ordre $T_{2,3}(3)\\,T_{1,2}(3)$", LV)
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
