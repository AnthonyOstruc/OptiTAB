# -*- coding: utf-8 -*-
r"""Figures du quiz « Se constituer un répertoire de fonctions de référence » (mathématiques Seconde, notion 171).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Chaque courbe est tracée point par point à partir de sa fonction (200 points), coupée au cadre du quadrillage ;
les points d'intersection avec une droite y = k sont calculés ici par dichotomie et exportés dans POINTS
(contrôlés par verif_quiz.py), de même que les tableaux de balayage, obtenus en exécutant la boucle Python.
Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ; étiquettes sur fond blanc, placées
automatiquement là où elles ne touchent ni un trait ni une autre étiquette.
"""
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
                res += [((-0.07, Y(v), t, "east", w), 2 * r), ((0.07, Y(v), t, "west", w), 2 * r + 5)]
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


def val_x(v, st, haut=False, t=None):
    d = CTX["dg"]
    t = nb(v) if t is None else t
    return noeud(X(v), d, t, st, "south") if haut else noeud(X(v), -d, t, st, "north")


def val_y(v, st, droite=False, t=None):
    t = nb(v) if t is None else t
    return noeud(0.07, Y(v), t, st, "west") if droite else noeud(-0.07, Y(v), t, st, "east")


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


carre = lambda x: x * x
inv = lambda x: 1 / x
cube = lambda x: x ** 3
rac = lambda x: math.sqrt(max(x, 0.0))

# ================================================================ quiz 1
WA1, KA1 = (-3, 5, -3, 7), 0.45
fA1 = lambda x: -3 * x + 5
POINTS["a1"] = {"p": fA1(0), "f2": fA1(2), "m": (fA1(2) - fA1(0)) / 2}


def a1(corrige=False):
    s = repere(WA1, KA1, KA1, 1, 1)
    s += courbe(fA1, -3, 5, TRAIT, n=2)
    if corrige:
        s += seg((0, 5), (2, 5), DK.replace("dash pattern=on 4pt off 2pt", "dash pattern=on 2.5pt off 1.5pt"))
        s += seg((2, 5), (2, -1), DK.replace("dash pattern=on 4pt off 2pt", "dash pattern=on 2.5pt off 1.5pt"))
        s += noeud(X(1), Y(5) + 0.06, "$+2$", LOw, "south")
        s += noeud(X(2) + 0.08, Y(2.5), "$-6$", LOw + ",inner sep=0.6pt", "west")
    s += point(0, 5, VD if corrige else BL) + point(2, -1, VD if corrige else BL)
    if corrige:
        s += etiq(0, 5, "$(0\\,;5)$", LVw, ["west", "north west", "south west"])
        s += etiq(2, -1, "$(2\\,;-1)$", LVw, ["east", "south east", "north east"])
        s += legende("$p = 5$ et $m = \\dfrac{-6}{2} = -3$\\\\$f(x) = -3x + 5$")
    return fig(s)


FIGURES["a1_enonce"] = a1()
FIGURES["a1_corrige"] = a1(True)

WA2 = (-2, 0.5, -0.5, 3.5)
VA2 = (-1.7, -1.3)
POINTS["a2"] = {"carres": [carre(v) for v in VA2]}


def a2_corrige():
    s = repere(WA2, 2.4, 1.2, 0.5, 0.5, ux=(), uy=(1,))
    s += courbe(carre, -2, 0.5, TRAIT)
    for v in VA2:
        s += proj_x(v, carre(v)) + proj_y(v, carre(v))
    for v in VA2:
        s += point(v, carre(v), VD)
        s += val_x(v, LB)
        s += val_y(carre(v), LVw, droite=True)
    s += legende("$-1{,}7 < -1{,}3$ et $2{,}89 > 1{,}69$ :\\\\"
                 "sur ${]{-\\infty}\\,;0]}$, l'ordre est inversé")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

WA3 = (-3, 3, -2.5, 2.5)
xA3 = racine(inv, -0.8, -3, -0.01)
POINTS["a3"] = {"x": xA3}


def a3_corrige():
    s = repere(WA3, 0.95, 0.95, 0.5, 0.5)
    s += courbe(inv, -3, -0.001, TRAIT, n=600) + courbe(inv, 0.001, 3, TRAIT, n=600)
    s += hline(-0.8, DK)
    s += proj_x(xA3, -0.8)
    s += point(xA3, -0.8, VD)
    s += val_x(xA3, LVw, haut=True)
    s += etiq(xA3, -0.8, "$M$", LVw, ["south west", "south east", "south"])
    s += etiq(3, -0.8, "$y = -0{,}8$", LOw, ["south west", "north west"])
    s += legende("$\\dfrac{1}{x} = -0{,}8 \\iff x = \\dfrac{1}{-0{,}8} = -1{,}25$")
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

WA4 = (-1.5, 1.5, -0.4, 1.9)
xA4 = racine(carre, 0.81, 0, 1.5)
POINTS["a4"] = {"x": xA4}


def a4_corrige():
    s = repere(WA4, 2.3, 2.0, 0.5, 0.5)
    s += courbe(carre, -1.5, -xA4, TRAITO) + courbe(carre, xA4, 1.5, TRAITO)
    s += courbe(carre, -xA4, xA4, TRAITV)
    s += hline(0.81, f"{BL},line width=0.9pt,dash pattern=on 4pt off 2pt")
    s += proj_x(-xA4, 0.81) + proj_x(xA4, 0.81)
    s += surligne(-xA4, xA4, "f", "f")
    s += point(-xA4, 0.81, VD) + point(xA4, 0.81, VD)
    s += val_x(-xA4, LVw) + val_x(xA4, LVw)
    s += etiq(0, 0.81, "$y = 0{,}81$", LB, ["north east", "north west"])
    s += legende("en vert : $x^2 \\le 0{,}81 \\iff -0{,}9 \\le x \\le 0{,}9$")
    s += legende("en orange : $x^2 > 0{,}81 \\iff x < -0{,}9$ ou $x > 0{,}9$", LO)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

WA5 = (-1, 1.5, -3, 6)
xA5 = racine(inv, 5, 0.01, 1.5)
POINTS["a5"] = {"x": xA5}


def a5_corrige():
    s = repere(WA5, 2.6, 0.5, 0.25, 1, ux=(1,), uy=(1, 2))
    s += courbe(inv, -1, -0.001, TRAIT, n=600)
    s += courbe(inv, 0.001, xA5, TRAITV, n=600) + courbe(inv, xA5, 1.5, TRAIT, n=400)
    s += hline(5, DK)
    s += proj_x(xA5, 5)
    s += surligne(0, xA5, "o", "o")
    s += point(xA5, 5, VD)
    s += val_x(xA5, LVw)
    s += etiq(1.5, 5, "$y = 5$", LOw, ["north west", "south west"])
    s += legende("$\\dfrac{1}{x} > 5 \\iff 0 < x < 0{,}2$")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
WB1 = (-4, 4, -1, 4)
xB1 = racine(abs, 3.2, 0, 4)
POINTS["b1"] = {"x": xB1}


def b1_corrige():
    s = repere(WB1, 0.8, 0.8, 1, 1)
    s += seg((-4, 4), (0, 0), TRAIT) + seg((0, 0), (4, 4), TRAIT)
    s += hline(3.2, DK)
    s += proj_x(-xB1, 3.2) + proj_x(xB1, 3.2)
    s += point(-xB1, 3.2, VD) + point(xB1, 3.2, VD)
    s += val_x(-xB1, LVw) + val_x(xB1, LVw)
    s += etiq(0, 3.2, "$y = 3{,}2$", LOw, ["north east", "north west", "north"])
    s += legende("$\\lvert x \\rvert = 3{,}2 \\iff x = -3{,}2$ ou $x = 3{,}2$")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()

WB2 = (-1, 14, -0.5, 4.5)
xB2 = racine(rac, 3.5, 0, 14)
POINTS["b2"] = {"x": xB2}


def b2_corrige():
    s = repere(WB2, 0.45, 0.9, 1, 0.5, ux=(1, 2), uy=(1,))
    s += courbe(rac, 0, 14, TRAIT, n=600)
    s += hline(3.5, DK)
    s += proj_x(xB2, 3.5)
    s += point(xB2, 3.5, VD)
    s += val_x(xB2, LVw)
    s += etiq(0, 3.5, "$y = 3{,}5$", LOw, ["north east", "south east"])
    s += legende("$\\sqrt{x} = 3{,}5 \\iff x = 3{,}5^2 = 12{,}25$")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()

POINTS["b3"] = {"bornes": (9 - 2.4, 9 + 2.4)}


def b3_corrige():
    _reset()
    k, v0 = 0.8, 5
    xx = lambda v: (v - v0) * k
    s = axe_gradue(0, xx(13.3), 0, [xx(v) for v in range(5, 14)], [])
    s += intervalle(xx(6.6), xx(11.4), 0, "f", "f")
    s += f"\\fill[{BL}] ({f(xx(9))},0) circle (0.065);\n"
    s += cote(xx(6.6), xx(9), 0.55, "$2{,}4$", LOw) + cote(xx(9), xx(11.4), 0.55, "$2{,}4$", LOw)
    s += noeud(xx(6.6), -0.24, "$6{,}6$", LVw, "north") + noeud(xx(11.4), -0.24, "$11{,}4$", LVw, "north")
    s += noeud(xx(9), -0.24, "$9$", LB, "north")
    s += noeud(xx(5), -0.24, "$5$", "legG" + W, "north") + noeud(xx(13), -0.24, "$13$", "legG" + W, "north")
    s += legende("$\\lvert x - 9 \\rvert \\le 2{,}4 \\iff 6{,}6 \\le x \\le 11{,}4$")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

WB4 = (-1.6, 1.6, -2.4, 2.4)
xB4 = racine(cube, -1.331, -1.6, 0)
POINTS["b4"] = {"x": xB4}


def b4_corrige():
    s = repere(WB4, 2.0, 1.0, 0.5, 0.5)
    s += courbe(cube, -1.6, xB4, TRAIT) + courbe(cube, xB4, 1.6, TRAITV)
    s += hline(-1.331, DK)
    s += proj_x(xB4, -1.331)
    # les solutions sur une droite à part, sous le repère : le trait épais ne cache pas la courbe, plate près de O
    ys = Y(WB4[2]) - 0.8
    s += f"\\draw[{PROJ}] ({f(X(xB4))},{f(Y(-1.331))}) -- ({f(X(xB4))},{f(ys)});\n"
    CTX["segs"].append(((X(xB4), Y(-1.331)), (X(xB4), ys)))
    s += axe_gradue(X(WB4[0]), X(WB4[1]) + 0.25, ys, [0], [])
    s += f"\\draw[{VD},line width=2.4pt,-{{Stealth[length=2.6mm]}}] ({f(X(xB4))},{f(ys)}) -- ({f(X(WB4[1]) + 0.12)},{f(ys)});\n"
    CTX["segs"].append(((X(xB4), ys), (X(WB4[1]), ys)))
    s += crochet(X(xB4), ys, False, VD)
    s += noeud(X(xB4), ys - 0.24, nb(xB4), LVw, "north") + noeud(0, ys - 0.12, "$0$", "legG" + W, "north")
    s += noeud(X(WB4[1]), ys + 0.12, "solutions : $x > -1{,}1$", LV, "south east")
    s += point(xB4, -1.331, VD)
    s += etiq(1.6, -1.331, "$y = -1{,}331$", LOw, ["north west", "south west"])
    s += legende("$x^3 > -1{,}331 \\iff x^3 > (-1{,}1)^3 \\iff x > -1{,}1$")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

WB5 = (-0.5, 2, -0.4, 1.6)
xB5 = racine(rac, 0.8, 0, 2)
POINTS["b5"] = {"x": xB5}


def b5_corrige():
    s = repere(WB5, 2.6, 2.6, 0.25, 0.25)
    s += courbe(rac, 0, xB5, TRAITV, n=400) + courbe(rac, xB5, 2, TRAIT)
    s += hline(0.8, DK)
    s += proj_x(xB5, 0.8)
    s += surligne(0, xB5, "f", "o")
    s += point(xB5, 0.8, VD)
    s += val_x(xB5, LVw)
    s += etiq(2, 0.8, "$y = 0{,}8$", LOw, ["north west", "south west"])
    s += legende("$\\sqrt{x} < 0{,}8 \\iff 0 \\le x < 0{,}64$")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
WC1 = (-0.3, 1.2, -0.2, 1.2)
POINTS["c1"] = {"valeurs": (0.6 ** 3, 0.6 ** 2, 0.6)}


def c1_corrige():
    s = repere(WC1, 4.4, 4.4, 0.1, 0.1)
    s += courbe(lambda x: x, 0, 1.2, TRAIT, n=2)
    s += courbe(carre, 0, 1.2, TRAITO) + courbe(cube, 0, 1.2, TRAITR)
    s += proj_x(0.6, 0.6)
    for v in (0.6, 0.6 ** 2, 0.6 ** 3):
        s += proj_y(0.6, v)
    for v in (0.6, 0.6 ** 2, 0.6 ** 3):
        s += point(0.6, v, VD) + val_y(v, LVw)
    s += val_x(0.6, LB)
    s += cles([(TRAIT, "$y = x$"), (TRAITO, "$y = x^2$"), (TRAITR, "$y = x^3$")])
    s += legende("$0{,}216 < 0{,}36 < 0{,}6$ : $x^3 < x^2 < x$")
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

POINTS["c2"] = {"inverses": (1 / -2.6, 1 / -2.4)}


def deux_axes(haut, bas, nh, nb_, fl, legs):
    """Deux droites graduées superposées (haut : x ; bas : f(x)) reliées par des flèches."""
    _reset()
    yh, yb = 1.9, 0
    (ha, hb, kh, th), (ba, bb, kb, tb) = haut, bas
    xh = lambda v: (v - ha) * kh
    xb = lambda v: (v - ba) * kb
    s = axe_gradue(-0.1, xh(hb) + 0.3, yh, [xh(v) for v in th], [])
    s += axe_gradue(-0.1, xb(bb) + 0.3, yb, [xb(v) for v in tb], [])
    s += noeud(-0.3, yh, nh, "leg", "east") + noeud(-0.3, yb, nb_, "leg", "east")
    return s, xh, xb, yh, yb


def c2_corrige():
    vh = (-2.6, -2.4)
    vb = (1 / -2.6, 1 / -2.4)
    s, xh, xb, yh, yb = deux_axes((-2.8, -2.2, 10, [-2.8 + 0.1 * i for i in range(7)]),
                                  (-0.45, -0.35, 60, [-0.45 + 0.05 * i for i in range(3)]),
                                  "$x$", "$\\dfrac{1}{x}$", None, None)
    for a, b in zip(vh, vb):
        s += f"\\draw[{VD},line width=1.2pt,{FLECHE}] ({f(xh(a))},{f(yh - 0.14)}) -- ({f(xb(b))},{f(yb + 0.14)});\n"
        CTX["segs"].append(((xh(a), yh - 0.14), (xb(b), yb + 0.14)))
        s += f"\\fill[{BL}] ({f(xh(a))},{f(yh)}) circle (0.065);\n"
        s += f"\\fill[{VD}] ({f(xb(b))},{f(yb)}) circle (0.065);\n"
    s += noeud(xh(-2.6), yh + 0.12, "$-2{,}6$", LB, "south") + noeud(xh(-2.4), yh + 0.12, "$-2{,}4$", LB, "south")
    s += noeud(xb(vb[0]), yb - 0.12, "$\\approx -0{,}385$", LVw, "north")
    s += noeud(xb(vb[1]), yb - 0.12, "$\\approx -0{,}417$", LVw, "north")
    s += legende("$-2{,}6 < -2{,}4$ mais $\\dfrac{1}{-2{,}6} > \\dfrac{1}{-2{,}4}$ :\\\\"
                 "la fonction inverse renverse l'ordre sur ${]{-\\infty}\\,;0[}$")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

VUS_C3 = balayage(3, 11)
POINTS["c3"] = {"vus": VUS_C3}


def c3_corrige():
    _reset()
    s = table_balayage(VUS_C3, "x", 11)
    s += legende("en fin de boucle, $x = 3{,}4$ ;\\\\d'où $3{,}3 < \\sqrt{11} < 3{,}4$", xc=3.4)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [("$7{,}1 < 7{,}3$", "racine carrée,\\\\croissante sur $[0\\,;+\\infty[$", "$\\sqrt{7{,}1} < \\sqrt{7{,}3}$"),
      ("$0{,}7 < 0{,}9$", "inverse, décroissante\\\\sur ${]0\\,;+\\infty[}$", "$\\dfrac{1}{0{,}7} > \\dfrac{1}{0{,}9}$"),
      ("$-1{,}8 < -1{,}6$", "carré, décroissante\\\\sur ${]{-\\infty}\\,;0]}$", "$(-1{,}8)^2 > (-1{,}6)^2$"),
      ("$-0{,}7 < -0{,}6$", "cube, croissante\\\\sur $\\mathbb{R}$", "$(-0{,}7)^3 < (-0{,}6)^3$")]
POINTS["c4"] = [(math.sqrt(7.1) < math.sqrt(7.3)), (1 / 0.7 > 1 / 0.9), ((-1.8) ** 2 > (-1.6) ** 2),
                ((-0.7) ** 3 < (-0.6) ** 3)]


def c4_corrige():
    _reset()
    lignes = [["départ", "fonction utilisée", "conclusion"]] + [list(r) for r in C4]
    styles = {(i, 2): CV for i in range(1, 5)}
    return fig(tableau(0, 0, [2.0, 3.9, 2.6], 0.95, lignes, styles))


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$x^2 \\ge 12{,}25 \\iff$\\\\$x \\ge 3{,}5$", "$x = -4$ convient aussi :\\\\$x \\le -3{,}5$ ou $x \\ge 3{,}5$", False, "faux"),
      ("$\\lvert x \\rvert < 6 \\iff$\\\\$-6 < x < 6$", "distance à $0$\\\\inférieure à $6$", True, "vrai"),
      ("$0 < a < b \\Rightarrow$\\\\$a^3 < b^3$", "fonction cube\\\\croissante sur $\\mathbb{R}$", True, "vrai"),
      ("$\\dfrac{1}{x} \\ge 4 \\iff$\\\\$x \\le 0{,}25$", "faux pour $x = -1$ ;\\\\solutions : ${]0\\,;0{,}25]}$", False, "faux"),
      ("$x^2 \\ge x$ sur $[0\\,;1]$", "$0{,}3^2 = 0{,}09 < 0{,}3$", False, "faux")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [2.9, 4.0, 1.5], [0.8, 0.95, 0.95, 0.95, 1.3, 0.8]))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : les boîtes cubiques
def ex_enonce():
    _reset()
    a, dx, dy = 2.6, 1.06, 0.75           # perspective cavalière : fuyantes à 35°, coefficient 0,5
    A, B, C, D = (0, 0), (a, 0), (a, a), (0, a)
    A2, B2, C2, D2 = [(p[0] + dx, p[1] + dy) for p in (A, B, C, D)]
    pt_ = lambda p: f"({f(p[0])},{f(p[1])})"
    s = f"\\fill[otSky] {pt_(A)} -- {pt_(B)} -- {pt_(C)} -- {pt_(D)} -- cycle;\n"
    s += f"\\fill[otNavy!6] {pt_(D)} -- {pt_(C)} -- {pt_(C2)} -- {pt_(D2)} -- cycle;\n"
    s += f"\\fill[otNavy!12] {pt_(B)} -- {pt_(B2)} -- {pt_(C2)} -- {pt_(C)} -- cycle;\n"
    cache = "otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt"
    for p, q in ((A, A2), (A2, B2), (A2, D2)):
        s += f"\\draw[{cache}] {pt_(p)} -- {pt_(q)};\n"
        CTX["segs"].append((p, q))
    vis = f"{BL},line width=1.2pt"
    for p, q in ((A, B), (B, C), (C, D), (D, A), (D, D2), (C, C2), (B, B2), (D2, C2), (C2, B2)):
        s += f"\\draw[{vis},line join=round] {pt_(p)} -- {pt_(q)};\n"
        CTX["segs"].append((p, q))
    s += noeud(a / 2, -0.1, "$a$", "leg", "north")
    s += noeud(-0.1, a / 2, "$a$", "leg", "east")
    s += noeud(a + dx / 2 + 0.1, dy / 2 - 0.06, "$a$", "leg", "north west")
    s += noeud((dx + a) / 2, (dy + a) / 2, "face :\\\\aire $a^2$", "leg")
    s += legende("arête $a$ (en dm) ; volume de la boîte : $a^3$ (en dm$^3$)", "legG", xc=(a + dx) / 2)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()

prix = lambda a: 4 * a + 1
WX1 = (-0.5, 5, -2, 21)
xX1 = racine(prix, 13, 0, 5)
POINTS["x1"] = {"x": xX1}


def x1_corrige():
    s = repere(WX1, 1.2, 0.22, 0.5, 2, ux=(1,), uy=(2, 4))
    s += courbe(prix, 0, 5, TRAIT, n=2)
    s += hline(13, DK)
    s += proj_x(xX1, 13)
    s += surligne(xX1, None, "o", None)
    s += point(xX1, 13, VD)
    s += val_x(xX1, LVw)
    s += etiq(0, 13, "$y = 13$", LOw, ["north east", "south east"])
    s += etiq(4.4, prix(4.4), "$P(a) = 4a + 1$", LB, ["south east", "east", "north west"])
    s += legende("$4a + 1 > 13 \\iff 4a > 12 \\iff a > 3$")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()

WX2 = (-0.5, 3.2, -1, 8.5)
xX2 = racine(carre, 6.25, 0, 3.2)
POINTS["x2"] = {"x": xX2}


def x2_corrige():
    s = repere(WX2, 1.8, 0.55, 0.5, 1, ux=(1,), uy=(1, 2))
    s += courbe(carre, 0, 3.2, TRAIT)
    s += hline(6.25, DK)
    s += proj_x(xX2, 6.25)
    s += point(xX2, 6.25, VD)
    s += val_x(xX2, LVw)
    s += etiq(0, 6.25, "$y = 6{,}25$", LOw, ["north east", "south east"])
    s += legende("$a^2 = 6{,}25$ avec $a > 0$ : $a = \\sqrt{6{,}25} = 2{,}5$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()

WX3 = (-0.2, 1.2, -0.2, 1.2)
xX3 = racine(cube, 0.343, 0, 1.2)
POINTS["x3"] = {"x": xX3}


def x3_corrige():
    s = repere(WX3, 4.6, 4.6, 0.1, 0.1, ux=(1,), uy=(1,))
    s += courbe(cube, 0, 1.2, TRAIT)
    s += hline(0.343, DK)
    s += proj_x(xX3, 0.343)
    s += point(xX3, 0.343, VD)
    s += val_x(xX3, LVw)
    s += etiq(0, 0.343, "$y = 0{,}343$", LOw, ["north east", "south east"])
    s += legende("$a^3 = 0{,}343 = 0{,}7^3$ : $a = 0{,}7$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()

WX4 = (-0.35, 1.45, -0.2, 1.5)
POINTS["x4"] = {"a2": 0.8 ** 2, "a3": 0.8 ** 3, "inter": (1 ** 2, 1 ** 3)}


def x4_corrige():
    s = repere(WX4, 3.6, 3.6, 0.1, 0.1)
    s += courbe(carre, 0, 1.45, TRAIT) + courbe(cube, 0, 1.45, TRAITO)
    s += proj_x(0.8, 0.64)
    for v in (0.64, 0.512):
        s += proj_y(0.8, v)
    s += point(0.8, 0.64, VD) + point(0.8, 0.512, VD) + point(1, 1, BL)
    s += val_y(0.64, LVw) + val_y(0.512, LVw)
    s += val_x(0.8, LB)
    s += etiq(1, 1, "$(1\\,;1)$", LB, ["east", "south east", "west"])
    s += cles([(TRAIT, "$a^2$ (aire d'une face)"), (TRAITO, "$a^3$ (volume)")])
    s += legende("$a = 0{,}8$ : $0{,}512 < 0{,}64$\\\\le volume est plus petit que l'aire")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

POINTS["x5"] = {"bornes": (2 - 0.05, 2 + 0.05)}


def x5_corrige():
    _reset()
    k, v0 = 30, 1.9
    xx = lambda v: (v - v0) * k
    s = axe_gradue(0, xx(2.11), 0, [xx(1.9 + 0.05 * i) for i in range(5)], [xx(1.9 + 0.01 * i) for i in range(21)])
    s += intervalle(xx(1.95), xx(2.05), 0, "f", "f")
    s += f"\\fill[{BL}] ({f(xx(2))},0) circle (0.065);\n"
    s += cote(xx(1.95), xx(2), 0.55, "$0{,}05$", LOw) + cote(xx(2), xx(2.05), 0.55, "$0{,}05$", LOw)
    s += noeud(xx(1.95), -0.24, "$1{,}95$", LVw, "north") + noeud(xx(2.05), -0.24, "$2{,}05$", LVw, "north")
    s += noeud(xx(2), -0.24, "$2$", LB, "north")
    s += noeud(xx(1.9), -0.24, "$1{,}9$", "legG" + W, "north") + noeud(xx(2.1), -0.24, "$2{,}1$", "legG" + W, "north")
    s += legende("$\\lvert a - 2 \\rvert \\le 0{,}05 \\iff 1{,}95 \\le a \\le 2{,}05$")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()

POINTS["x6"] = {"carres": (1.95 ** 2, 2.05 ** 2)}


def x6_corrige():
    s, xh, xb, yh, yb = deux_axes((1.9, 2.1, 30, [1.9 + 0.05 * i for i in range(5)]),
                                  (3.7, 4.3, 10, [3.7 + 0.1 * i for i in range(7)]),
                                  "$a$", "$a^2$", None, None)
    s += intervalle(xh(1.95), xh(2.05), yh, "f", "f")
    s += intervalle(xb(1.95 ** 2), xb(2.05 ** 2), yb, "f", "f")
    for v in (1.95, 2.05):
        s += f"\\draw[{VD},line width=1.2pt,{FLECHE}] ({f(xh(v))},{f(yh - 0.22)}) -- ({f(xb(v * v))},{f(yb + 0.22)});\n"
        CTX["segs"].append(((xh(v), yh - 0.22), (xb(v * v), yb + 0.22)))
    s += noeud(xh(1.95), yh + 0.24, "$1{,}95$", LB, "south") + noeud(xh(2.05), yh + 0.24, "$2{,}05$", LB, "south")
    s += noeud(xb(1.95 ** 2), yb - 0.24, "$3{,}8025$", LVw, "north")
    s += noeud(xb(2.05 ** 2), yb - 0.24, "$4{,}2025$", LVw, "north")
    s += legende("la fonction carré est croissante sur $[0\\,;+\\infty[$ :\\\\l'ordre est conservé")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()

VUS_X7 = balayage(2, 6)
POINTS["x7"] = {"vus": VUS_X7}


def x7_corrige():
    _reset()
    s = table_balayage(VUS_X7, "a", 6)
    s += legende("le programme affiche $2{,}4$ et $2{,}5$ :\\\\$2{,}4 < \\sqrt{6} < 2{,}5$", xc=3.4)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("arête $1{,}2$ dm\\\\pour $1{,}728$ dm$^3$", "$1{,}2^3 = 1{,}728$", True, "vrai"),
      ("prix au plus\\\\$9{,}20$ euros", "$P$ croissante et\\\\$P(2{,}05) = 9{,}2$", True, "vrai"),
      ("arête doublée,\\\\volume doublé", "$(2a)^3 = 8a^3$ :\\\\volume $\\times\\,8$", False, "faux"),
      ("arête $2$ ou $-2$", "une arête est positive :\\\\seule $a = 2$ convient", False, "faux"),
      ("arête $2{,}08$\\\\acceptée", "$\\lvert 2{,}08 - 2 \\rvert = 0{,}08 > 0{,}05$ :\\\\boîte refusée", False, "faux")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [2.8, 4.1, 1.5], [0.8] + [0.95] * 5))


FIGURES["x8_corrige"] = x8_corrige()
