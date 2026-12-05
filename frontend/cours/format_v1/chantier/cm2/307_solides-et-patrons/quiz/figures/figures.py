# -*- coding: utf-8 -*-
r"""Figures du quiz « Solides et patrons » (CM2, notion 307).

Compilation : python ../../../../outils/figures_livre.py <dossier quiz>. Perspective cavalière (faces vues et
arêtes cachées en pointillés calculées), cône à génératrices tangentes, patrons de cube et de pavé, assemblages de
cubes, plan des hauteurs et vues.
"""
import math
import re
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


# ================================================================ outils 6e (style des figures du cours de 6e)
PREAMBULE_EXTRA += r"""
\tikzset{
  axe6/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad6/.style={otMuted,line width=.5pt},
  gradTexte6/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
  petit6/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  entete6/.style={font=\otMedium\fontsize{8.5}{10}\selectfont,text=otNavy,inner sep=1pt},
  rang6/.style={font=\otRegular\fontsize{7.5}{9}\selectfont,text=otMuted,inner sep=1pt},
  loupe6/.style={otMuted!80,line width=.5pt,dash pattern=on 2.5pt off 1.8pt},
  accol6/.style={line width=.75pt,decorate,decoration={brace,amplitude=5pt}},
}
"""
NAVY6 = "otNavy"
ORANGE6 = "otOrange!90!black"
CLASSES6 = ["milliards", "millions", "mille", "unités"]
RANGS_DEC6 = ["centaines", "dizaines", "unités", "dixièmes", "centièmes", "millièmes"]
VALEURS_DEC6 = [r"100", r"10", r"1", r"\dfrac{1}{10}", r"\dfrac{1}{100}", r"\dfrac{1}{1\,000}"]


def nb6(v, dec=3):
    """Nombre décimal en LaTeX (virgule décimale, espaces fines entre les classes)."""
    s = ("%.*f" % (dec, v)).rstrip("0").rstrip(".")
    ent, _, dc = s.partition(".")
    neg = ent.startswith("-")
    ent = ent.lstrip("-")
    g = []
    while len(ent) > 3:
        g.insert(0, ent[-3:])
        ent = ent[:-3]
    g.insert(0, ent)
    s = ("-" if neg else "") + r"\,".join(g)
    return s + ("{,}" + dc if dc else "")


def tableau_entiers6(chiffres="", couleurs=None, w=.52, x0=0.0, y0=0.0, defaut=NAVY6):
    """Tableau de numération des entiers : 4 classes × (c, d, u) ; chiffres alignés à droite.
    couleurs : {indice du chiffre : couleur}."""
    n = 12
    h1, h2, h3 = .52, .42, .62
    W = n * w
    s = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0 + h3), f(x0 + W), f(y0 + h3 + h2 + h1))]
    for yy in (0, h3, h3 + h2, h3 + h2 + h1):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0), f(y0 + yy), f(x0 + W), f(y0 + yy)))
    for k in range(n + 1):
        x_ = x0 + k * w
        if k % 3 == 0:
            s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) -- (%s,%s);" % (f(x_), f(y0), f(x_), f(y0 + h3 + h2 + h1)))
        else:
            s.append(r"\draw[otNavy!35,line width=.4pt] (%s,%s) -- (%s,%s);" % (f(x_), f(y0), f(x_), f(y0 + h3 + h2)))
    for c, nom in enumerate(CLASSES6):
        s.append(r"\node[entete6] at (%s,%s) {%s};" % (f(x0 + (3 * c + 1.5) * w), f(y0 + h3 + h2 + h1 / 2), nom))
        for j, r_ in enumerate("cdu"):
            s.append(r"\node[rang6] at (%s,%s) {%s};" % (f(x0 + (3 * c + j + .5) * w), f(y0 + h3 + h2 / 2), r_))
    if chiffres:
        dep = n - len(chiffres)
        for k, ch in enumerate(chiffres):
            coul = (couleurs or {}).get(k, defaut)
            s.append(r"\node[text=%s,inner sep=1pt,font=\large] at (%s,%s) {$%s$};" % (coul, f(x0 + (dep + k + .5) * w), f(y0 + h3 / 2), ch))
    return "\n".join(s)


def tableau_decimal6(chiffres=None, couleurs=None, w=.92, x0=0.0, y0=0.0, defaut=NAVY6):
    """Tableau décimal : centaines, dizaines, unités | dixièmes, centièmes, millièmes.
    chiffres : 6 chaînes ("" = case vide) ; virgule dans la case des unités ; couleurs : {indice : couleur}."""
    h1, h2, h3, h4 = .5, 1.68, .8, .64
    W = 6 * w
    H = h4 + h3 + h2 + h1
    s = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0 + h4), f(x0 + W), f(y0 + H))]
    for yy in (0, h4, h4 + h3, h4 + h3 + h2, H):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0), f(y0 + yy), f(x0 + W), f(y0 + yy)))
    for k in range(7):
        x_ = x0 + k * w
        if k in (0, 3, 6):
            s.append(r"\draw[otNavy,line width=%s] (%s,%s) -- (%s,%s);" % ("1.3pt" if k == 3 else ".9pt", f(x_), f(y0), f(x_), f(y0 + H)))
        else:
            s.append(r"\draw[otNavy!35,line width=.4pt] (%s,%s) -- (%s,%s);" % (f(x_), f(y0), f(x_), f(y0 + h4 + h3 + h2)))
    s.append(r"\node[entete6] at (%s,%s) {Partie entière};" % (f(x0 + 1.5 * w), f(y0 + h4 + h3 + h2 + h1 / 2)))
    s.append(r"\node[entete6] at (%s,%s) {Partie décimale};" % (f(x0 + 4.5 * w), f(y0 + h4 + h3 + h2 + h1 / 2)))
    for j, (r_, v_) in enumerate(zip(RANGS_DEC6, VALEURS_DEC6)):
        s.append(r"\node[rang6,rotate=90,font=\otRegular\fontsize{8}{9}\selectfont] at (%s,%s) {%s};" % (f(x0 + (j + .5) * w), f(y0 + h4 + h3 + h2 / 2), r_))
        s.append(r"\node[text=otMuted,inner sep=1pt,font=\small] at (%s,%s) {$%s$};" % (f(x0 + (j + .5) * w), f(y0 + h4 + h3 / 2), v_))
    if chiffres:
        for j, ch in enumerate(chiffres):
            if ch == "":
                continue
            coul = (couleurs or {}).get(j, defaut)
            s.append(r"\node[text=%s,inner sep=1pt,font=\large] (d%d) at (%s,%s) {$%s$};" % (coul, j, f(x0 + (j + .5) * w), f(y0 + h4 / 2), ch))
            if j == 2:
                s.append(r"\node[text=%s,inner sep=0pt,font=\large,anchor=base west] at ([xshift=-1pt]d2.base east) {$,$};" % coul)
    return "\n".join(s)


def bande6(x0, y0, parts_col, L=3.2, h=.55, coul="otNavy!40"):
    """Bande unité partagée en 10 ; parts_col premières parts coloriées."""
    p = L / 10
    s = []
    if parts_col:
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul, f(x0), f(y0), f(x0 + parts_col * p), f(y0 + h)))
    for k_ in range(1, 10):
        s.append(r"\draw[otNavy!60,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0 + k_ * p), f(y0), f(x0 + k_ * p), f(y0 + h)))
    s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + L), f(y0 + h)))
    return "\n".join(s)


def carre6(x0, y0, colonnes=0, cases=0, c=.22, coul="otNavy!40", coul_cases=None, cases_col=None):
    """Carré unité partagé en 100 : « colonnes » colonnes pleines puis « cases » cases (de bas en haut)."""
    coul_cases = coul_cases or coul
    s = []
    if colonnes:
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul, f(x0), f(y0), f(x0 + colonnes * c), f(y0 + 10 * c)))
    for k_ in range(cases):
        xx = x0 + (colonnes if cases_col is None else cases_col) * c
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul_cases, f(xx), f(y0 + k_ * c), f(xx + c), f(y0 + (k_ + 1) * c)))
    for k_ in range(1, 10):
        s.append(r"\draw[otNavy!60,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0 + k_ * c), f(y0), f(x0 + k_ * c), f(y0 + 10 * c)))
        s.append(r"\draw[otNavy!60,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0), f(y0 + k_ * c), f(x0 + 10 * c), f(y0 + k_ * c)))
    s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + 10 * c), f(y0 + 10 * c)))
    return "\n".join(s)


def droite6(a, b, U, y=0.0, pas=.1, labels=(), x0=0.0, fleche=True):
    """Droite graduée horizontale de a à b (U cm par unité), graduations tous les « pas ». Renvoie (code, X)."""
    def X_(v):
        return x0 + U * (v - a)
    s = []
    fin = X_(b) + (.45 if fleche else 0)
    s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % ("axe6" if fleche else "grad6", f(X_(a) - .25), f(y), f(fin), f(y)))
    n_ = int(round((b - a) / pas))
    for i in range(n_ + 1):
        v = a + i * pas
        k_ = int(round(v / pas))
        h_ = .14 if (k_ % 10 == 0 or i in (0, n_)) else (.1 if k_ % 5 == 0 else .065)
        s.append(r"\draw[grad6] (%s,%s) -- (%s,%s);" % (f(X_(v)), f(y - h_), f(X_(v)), f(y + h_)))
    for v in labels:
        s.append(r"\node[gradTexte6] at (%s,%s) {$%s$};" % (f(X_(v)), f(y - .2), nb6(v)))
    return "\n".join(s), X_


def point6(x_, y_, coul=NAVY6, r_=2.6):
    return r"\fill[%s] (%s,%s) circle (%spt);" % (coul, f(x_), f(y_), f(r_))


def nombre_espace6(chiffres, x0=0.0, y0=0.0, dx=.3, gap=.3, couleurs=None, fond=None):
    """Grand nombre écrit chiffre par chiffre, classes séparées. Renvoie (code, abscisses des chiffres)."""
    n_ = len(chiffres)
    xs = []
    x_ = x0
    for k_ in range(n_):
        reste = n_ - k_
        xs.append(x_)
        x_ += dx
        if reste > 1 and (reste - 1) % 3 == 0:
            x_ += gap
    s = []
    for k_, ch in enumerate(chiffres):
        c = (couleurs or {}).get(k_, "otInk")
        if fond and k_ in fond:
            s.append(r"\fill[%s,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond[k_], f(xs[k_] - .17), f(y0 - .27), f(xs[k_] + .17), f(y0 + .29)))
        s.append(r"\node[text=%s,inner sep=1pt,font=\Large] at (%s,%s) {$%s$};" % (c, f(xs[k_]), f(y0), ch))
    return "\n".join(s), xs


def chiffre_et_nombre6(chiffres, idx_rang, nom_rang, nom_nb, coul_nb="otGreenDark", coul_ch="otGreenDark"):
    """Accolade au-dessus des chiffres jusqu'au rang choisi (nombre de …), chiffre de ce rang repéré dessous (chiffre des …)."""
    code, xs = nombre_espace6(chiffres, couleurs={idx_rang: coul_ch}, fond={idx_rang: "otGreen!22"})
    s = [r"\begin{tikzpicture}", code]
    xa, xb = xs[0] - .2, xs[idx_rang] + .2
    s.append(r"\draw[accol6,%s] (%s,.42) -- (%s,.42);" % (coul_nb, f(xa), f(xb)))
    s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.62) {%s};" % (coul_nb, f((xa + xb) / 2), nom_nb))
    s.append(r"\draw[%s,line width=.7pt,-{Stealth[length=2mm]}] (%s,-1.0) -- (%s,-.36);" % (coul_ch, f(xs[idx_rang]), f(xs[idx_rang])))
    s.append(r"\node[anchor=north,text=%s,inner sep=1.5pt] at (%s,-1.04) {%s};" % (coul_ch, f(xs[idx_rang]), nom_rang))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def tableau_masses6(lignes, w=1.0, h=.62):
    """lignes : (étiquette, [kg, centaines de g, dizaines de g, g], couleur) ; virgule après les kg."""
    tetes = [r"kg", r"$100$ g", r"$10$ g", r"$1$ g"]
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(4 * w), f(h))]
    for j, t_ in enumerate(tetes):
        s.append(r"\node[entete6] at (%s,%s) {%s};" % (f((j + .5) * w), f(h / 2), t_))
    for i, (et, ch, c) in enumerate(lignes):
        y_ = -(i + 1) * h
        for j in range(4):
            s.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (f(j * w), f(y_), f((j + 1) * w), f(y_ + h)))
            if ch[j] != "":
                s.append(r"\node[text=%s,font=\large] (m%d%d) at (%s,%s) {$%s$};" % (c, i, j, f((j + .5) * w), f(y_ + h / 2), ch[j]))
        s.append(r"\node[text=%s,font=\large,anchor=base west,inner sep=0pt] at ([xshift=-1pt]m%d0.base east) {$,$};" % (c, i))
        s.append(r"\node[anchor=east,text=%s,inner sep=1pt] at (-.15,%s) {%s};" % (c, f(y_ + h / 2), et))
    s.append(r"\draw[otNavy,line width=1.2pt] (%s,%s) -- (%s,%s);" % (f(w), f(-len(lignes) * h), f(w), f(h)))
    return "\n".join(s)


def notes6(x_, y_, lignes, ancre="north west", dy=.5):
    """Lignes de texte empilées sous (x, y) : (texte, couleur)."""
    return "\n".join(r"\node[anchor=%s,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (ancre, c, f(x_), f(y_ - dy * k_), t_)
                     for k_, (t_, c) in enumerate(lignes))


def tikz6(*morceaux):
    return "\\begin{tikzpicture}\n" + "\n".join(morceaux) + "\n\\end{tikzpicture}\n"


def alignes6(nombres, noms=None, ent=2, dec=3, decisif=None, w=.55, h=.55, couleurs=None, x0=0.0, y0=0.0, entete=True):
    """Décimaux écrits l'un sous l'autre, virgules alignées, zéros ajoutés en gris ; colonne « décisif »
    (indice du rang : 0 = premier chiffre de la partie entière… ) encadrée en vert.
    nombres : chaînes « 13,08 » ; noms : étiquettes à gauche ; couleurs : {ligne : couleur}."""
    rangs = ["c", "d", "u"][-ent:] + ["dixièmes", "centièmes", "millièmes"][:dec]
    abr = ["c", "d", "u"][-ent:] + ["$\\frac{1}{10}$", "$\\frac{1}{100}$", "$\\frac{1}{1\\,000}$"][:dec]
    xs = [x0 + (j + .5) * w for j in range(ent)] + [x0 + ent * w + .14 + (j + .5) * w for j in range(dec)]
    s = []
    n_ = len(nombres)
    if decisif is not None:
        xc = xs[decisif]
        s.append(r"\draw[%s,line width=.9pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
                 % ("otGreenDark", f(xc - w / 2 + .03), f(y0 - n_ * h - .06), f(xc + w / 2 - .03), f(y0 + .06 + (h if entete else 0))))
    if entete:
        for j, t_ in enumerate(abr):
            s.append(r"\node[text=otMuted,inner sep=0pt,font=\otRegular\fontsize{7.5}{8}\selectfont] at (%s,%s) {%s};" % (f(xs[j]), f(y0 + h / 2), t_))
    for i, nb_ in enumerate(nombres):
        e_, _, d_ = nb_.partition(",")
        y_ = y0 - (i + .5) * h
        coul = (couleurs or {}).get(i, "otInk")
        e_ = e_.rjust(ent)
        for j, ch in enumerate(e_):
            if ch != " ":
                s.append(r"\node[text=%s,inner sep=0pt,font=\large] at (%s,%s) {$%s$};" % (coul, f(xs[j]), f(y_), ch))
        s.append(r"\node[text=%s,inner sep=0pt,font=\large] at (%s,%s) {$,$};" % (coul, f(x0 + ent * w + .07), f(y_ - .05)))
        for j in range(dec):
            ch = d_[j] if j < len(d_) else "0"
            c_ = coul if j < len(d_) else "otMuted!70"
            s.append(r"\node[text=%s,inner sep=0pt,font=\large] at (%s,%s) {$%s$};" % (c_, f(xs[ent + j]), f(y_), ch))
        if noms:
            s.append(r"\node[anchor=east,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f(x0 - .15), f(y_), noms[i]))
    return "\n".join(s), xs
# ================================================================ opérations posées (reprises du cours 131)
PREAMBULE_EXTRA += r"""
\tikzset{
  chiffre7/.style={anchor=base,inner sep=0pt,text=otInk},
  ret7/.style={inner sep=0pt,text=otOrange!90!black,font=\fontsize{8.5}{9}\selectfont},
  petit7/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  note7/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  entete7/.style={font=\otRegular\fontsize{7.8}{9}\selectfont,text=otNavy,inner sep=1pt},
  fl7/.style={otGreenDark,line width=.75pt,-{Stealth[length=2mm]}},
  accol7/.style={line width=.7pt,decorate,decoration={brace,amplitude=4.5pt}},
  coteL7/.style={otMuted,line width=.55pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  seg7/.style={draw=otNavy,line width=.8pt},
}
"""
VERT7 = "otGreenDark"
NAVY7 = "otNavy"
INK7 = "otInk"
ORANGE7 = "otOrange!90!black"
MUET7 = "otMuted!75"


def f7(v):
    return ("%.4f" % float(v)).rstrip("0").rstrip(".")


# ===================================================================== opérations posées
CW = .37      # largeur d'une colonne de chiffres (cm)
RH = .62      # hauteur d'une ligne (cm)


def chiffres(s):
    """'34,8o' -> [(rang, chiffre, muet)], a_virgule ; 'o' = zéro ajouté (écrit en gris)."""
    ent, dec = (s.split(",") + [""])[:2] if "," in s else (s, "")
    out = []
    for i, ch in enumerate(ent):
        out.append((len(ent) - 1 - i, "0" if ch == "o" else ch, ch == "o"))
    for j, ch in enumerate(dec):
        out.append((-(j + 1), "0" if ch == "o" else ch, ch == "o"))
    return out, "," in s


def nb_dec(s):
    return len(s.split(",")[1]) if "," in s else 0


class Pose:
    """Placement des chiffres : rang r décalé de « shift » -> abscisse X ; gap = espace pour la virgule."""

    def __init__(self, gap=0.0):
        self.gap = gap

    def X(self, r, shift=0):
        p = r + shift
        x = -p * CW
        if self.gap and r < 0:
            x += self.gap
        return x

    def nombre(self, s, y, coul=INK7, shift=0):
        lst, virg = chiffres(s)
        out = []
        for r, ch, muet in lst:
            out.append(r"\node[chiffre7,text=%s] at (%s,%s) {$%s$};" % (MUET7 if muet else coul, f7(self.X(r, shift)), f7(y), ch))
        if virg:
            xv = (self.X(0, shift) + self.X(-1, shift)) / 2
            out.append(r"\node[chiffre7,text=%s] at (%s,%s) {$,$};" % (coul, f7(xv), f7(y)))
        rangs = [r for r, _, _ in lst]
        return out, max(rangs), min(rangs)


def addition(termes, resultat, retenues=(), titre=None):
    """Addition posée, virgules alignées. retenues : rangs qui reçoivent une retenue (petit 1 orange au-dessus)."""
    P = Pose(gap=.12)
    s = [r"\begin{tikzpicture}"]
    hauts, bas = [], []
    for i, t in enumerate(termes):
        c, h, b = P.nombre(t, -i * RH)
        s += c
        hauts.append(h)
        bas.append(b)
    rmax, rmin = max(hauts), min(bas)
    n = len(termes)
    xs = P.X(rmax + 1) - .02
    s.append(r"\node[chiffre7] at (%s,%s) {$+$};" % (f7(xs), f7(-(n - 1) * RH)))
    yl = -(n - 1) * RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f7(xs - .2), f7(yl), f7(P.X(rmin) + .22), f7(yl)))
    c, _, _ = P.nombre(resultat, -n * RH - .08, VERT7)
    s += c
    for r in retenues:
        s.append(r"\node[ret7] at (%s,%s) {1};" % (f7(P.X(r)), f7(.42)))
    if titre:
        s.append(r"\node[note7,text=otMuted,anchor=south] at (%s,%s) {%s};" % (f7((P.X(rmax + 1) + P.X(rmin)) / 2), f7(.62), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def soustraction(a, b, resultat, retenues=(), titre=None):
    """Soustraction posée (méthode des retenues par compensation).

    retenues : rangs r où le chiffre du haut reçoit 10 (petit 1 avant lui) ;
    le chiffre du bas au rang r + 1 reçoit 1 (petit 1 en bas à gauche).
    """
    P = Pose(gap=.12)
    s = [r"\begin{tikzpicture}"]
    c, h1, b1 = P.nombre(a, 0)
    s += c
    c, h2, b2 = P.nombre(b, -RH)
    s += c
    rmax, rmin = max(h1, h2), min(b1, b2)
    xs = P.X(rmax + 1) - .02
    s.append(r"\node[chiffre7] at (%s,%s) {$-$};" % (f7(xs), f7(-RH)))
    yl = -RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f7(xs - .2), f7(yl), f7(P.X(rmin) + .22), f7(yl)))
    c, _, _ = P.nombre(resultat, -2 * RH - .08, VERT7)
    s += c
    for r in retenues:
        s.append(r"\node[ret7,anchor=base east] at (%s,%s) {1};" % (f7(P.X(r) - .085), f7(.13)))
        s.append(r"\node[ret7,anchor=base east] at (%s,%s) {1};" % (f7(P.X(r + 1) - .085), f7(-RH - .06)))
    if titre:
        s.append(r"\node[note7,text=otMuted,anchor=south] at (%s,%s) {%s};" % (f7((P.X(rmax + 1) + P.X(rmin)) / 2), f7(.45), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def deux(*figs, ecart=1.6):
    """Met côte à côte des tikzpicture (chacune dans un scope décalé)."""
    s = [r"\begin{tikzpicture}"]
    x = 0.0
    for code, largeur in figs:
        corps = code.replace(r"\begin{tikzpicture}", "").replace(r"\end{tikzpicture}", "")
        s.append(r"\begin{scope}[xshift=%scm]" % f7(x))
        s.append(corps)
        s.append(r"\end{scope}")
        x += largeur + ecart
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def multiplication(a, b, partiels, resultat, note_res, notes=True):
    """Multiplication posée : nombres alignés à droite (pas les virgules)."""
    P = Pose()
    s = [r"\begin{tikzpicture}"]
    da, db = nb_dec(a), nb_dec(b)
    c, ha, _ = P.nombre(a, 0, INK7, shift=da)
    s += c
    c, hb, _ = P.nombre(b, -RH, INK7, shift=db)
    s += c
    lignes = [a, b] + partiels + [resultat]
    largeur = max(len(x.replace(",", "")) for x in lignes)
    xs = -largeur * CW - .05
    s.append(r"\node[chiffre7] at (%s,%s) {$\times$};" % (f7(xs), f7(-RH)))
    xg, xd = xs - .2, .22
    y = -RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f7(xg), f7(y), f7(xd), f7(y)))
    k = 2
    for pp in partiels:
        c, _, _ = P.nombre(pp, -k * RH, INK7, shift=0)
        s += c
        k += 1
    if len(partiels) > 1:
        y = -(k - 1) * RH - .2
        s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f7(xg), f7(y), f7(xd), f7(y)))
        yr = -k * RH - .08
    else:
        yr = -(k - 1) * RH  # un seul produit partiel : c'est le résultat
    c, _, _ = P.nombre(resultat, yr, VERT7, shift=nb_dec(resultat))
    s += c
    if notes:
        xn = .75
        s.append(r"\node[note7,anchor=base west,text=otMuted] at (%s,%s) {%s};" % (f7(xn), f7(0), "%d chiffre%s après la virgule" % (da, "s" if da > 1 else "")))
        s.append(r"\node[note7,anchor=base west,text=otMuted] at (%s,%s) {%s};" % (f7(xn), f7(-RH), "%d chiffre%s après la virgule" % (db, "s" if db > 1 else "")))
        s.append(r"\node[note7,anchor=base west,text=%s] at (%s,%s) {%s};" % (VERT7, f7(xn), f7(yr), note_res))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def division(dividende, diviseur, quotient, lignes):
    """Division posée d'un décimal par un entier. lignes : (texte, p_fin, soustraction ?).

    Le dernier chiffre du dividende (zéros ajoutés compris) est en p = 0 ; p croît vers la gauche.
    """
    P = Pose()
    s = [r"\begin{tikzpicture}"]
    sh = nb_dec(dividende)
    c, hmax, _ = P.nombre(dividende, 0, INK7, shift=sh)
    s += c
    for i, (txt, pf, moins) in enumerate(lignes, start=1):
        y = -i * RH
        n = len(txt)
        for k, ch in enumerate(txt):
            p = pf + (n - 1 - k)
            s.append(r"\node[chiffre7] at (%s,%s) {$%s$};" % (f7(-p * CW), f7(y), ch))
        if moins:
            pg = pf + n
            s.append(r"\node[chiffre7] at (%s,%s) {$-$};" % (f7(-pg * CW + .02), f7(y)))
            s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f7(-pg * CW - .17), f7(y - .2), f7(-pf * CW + .17), f7(y - .2)))
    xb = .5 * CW + .12
    nl = len(lignes)
    s.append(r"\draw[otNavy,line width=.9pt] (%s,.45) -- (%s,%s);" % (f7(xb), f7(xb), f7(-nl * RH - .22)))
    s.append(r"\draw[otNavy,line width=.9pt] (%s,-.2) -- (%s,-.2);" % (f7(xb), f7(xb + 1.6)))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=otInk] at (%s,0) {$%s$};" % (f7(xb + .22), diviseur))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=%s] at (%s,%s) {$%s$};" % (VERT7, f7(xb + .22), f7(-RH), quotient.replace(",", "{,}")))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ===================================================================== glisse-nombre
NOMS_RANGS = {3: "milliers", 2: "centaines", 1: "dizaines", 0: "unités",
              -1: "dixièmes", -2: "centièmes", -3: "millièmes"}


def glisse(rangs, lignes, fleches=None, notes=(), dessous=None, wl=1.95, w=.7, rh=.66, hh=1.55, espace=1.0):
    """Tableau de numération.

    rangs : rangs affichés (décroissants). lignes : (étiquette LaTeX, nombre ou None, couleur).
    fleches : (i, j, k, couleur) -> flèches du chiffre de rang r (ligne i) au rang r + k (ligne j),
    avec un espace sans quadrillage entre les lignes i et j (j = i + 1).
    notes : (i, texte, couleur) écrits à droite de la ligne i. dessous : texte sous le tableau.
    """
    nc = len(rangs)
    W = wl + nc * w
    xcol = {r: wl + (k + .5) * w for k, r in enumerate(rangs)}
    s = [r"\begin{tikzpicture}"]
    # ordonnées des lignes (de haut en bas)
    ys = []
    y = 0.0
    for i in range(len(lignes)):
        if fleches and i == fleches[1]:
            y -= espace
        ys.append(y - rh / 2)
        y -= rh
    ybas = y
    ytop = hh
    # en-tête
    s.append(r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f7(wl), f7(W), f7(hh)))
    for r in rangs:
        s.append(r"\node[entete7,rotate=90] at (%s,%s) {%s};" % (f7(xcol[r]), f7(hh / 2), NOMS_RANGS[r]))
    # blocs de lignes (séparés par l'espace des flèches)
    blocs = []
    if fleches:
        i0 = fleches[1]
        blocs = [(0, i0), (i0, len(lignes))]
    else:
        blocs = [(0, len(lignes))]
    for (a, b) in blocs:
        yh = ys[a] + rh / 2
        yb = ys[b - 1] - rh / 2
        if a == 0:
            yh = ytop
        # traits horizontaux
        for i in range(a, b):
            yy = ys[i] + rh / 2
            s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f7(yy), f7(W), f7(yy)))
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f7(yb), f7(W), f7(yb)))
        # traits verticaux
        for k in range(nc + 1):
            x = wl + k * w
            if k in (0, nc):
                st = "otNavy,line width=.9pt"
            elif rangs[k - 1] == 0:
                st = "otNavy,line width=1.4pt"
            else:
                st = "otNavy!35,line width=.4pt"
            s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f7(x), f7(yb), f7(x), f7(yh)))
        s.append(r"\draw[otNavy,line width=.9pt] (0,%s) -- (0,%s);" % (f7(yb), f7(ys[a] + rh / 2)))
        if a == 0:
            s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) -- (%s,%s);" % (f7(wl), f7(ytop), f7(W), f7(ytop)))
    # contenu
    for i, (lab, nombre, coul) in enumerate(lignes):
        s.append(r"\node[text=otInk,inner sep=1pt,font=\small] at (%s,%s) {%s};" % (f7(wl / 2), f7(ys[i]), lab))
        if nombre:
            lst, virg = chiffres(nombre)
            for r, ch, muet in lst:
                s.append(r"\node[text=%s,inner sep=1pt] (c%d_%d) at (%s,%s) {$%s$};" % (coul, i, r + 10, f7(xcol[r]), f7(ys[i]), ch))
            if virg and any(r < 0 for r, _, _ in lst):
                s.append(r"\node[text=%s,inner sep=0pt,anchor=base west] at ([xshift=-.5pt]c%d_%d.base east) {$,$};" % (coul, i, 10))
    if fleches:
        i, j, k, coul = fleches
        lst, _ = chiffres(lignes[i][1])
        for r, ch, muet in lst:
            x1, x2 = xcol[r], xcol[r + k]
            s.append(r"\draw[fl7,draw=%s] (%s,%s) -- (%s,%s);" % (coul, f7(x1), f7(ys[i] - .24), f7(x2), f7(ys[j] + .26)))
    for i, txt, coul in notes:
        s.append(r"\node[note7,anchor=west,text=%s] at (%s,%s) {%s};" % (coul, f7(W + .15), f7(ys[i]), txt))
    if dessous:
        txt, coul = dessous
        s.append(r"\node[anchor=north,text=%s,align=center,inner sep=1pt] at (%s,%s) {%s};" % (coul, f7(W / 2), f7(ybas - .15), txt))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ===================================================================== schémas en barres
def barre(segments, y=0.0, h=.8, x0=0.0):
    """segments : (largeur, texte, remplissage, couleur du texte). Renvoie (code, x_fin)."""
    s = []
    x = x0
    for w, t, rem, ct in segments:
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (rem, f7(x), f7(y), f7(x + w), f7(y + h)))
        s.append(r"\draw[seg7] (%s,%s) rectangle (%s,%s);" % (f7(x), f7(y), f7(x + w), f7(y + h)))
        if t:
            s.append(r"\node[text=%s,align=center,inner sep=1pt] at (%s,%s) {%s};" % (ct, f7(x + w / 2), f7(y + h / 2), t))
        x += w
    return "\n".join(s), x


def accolade_haut(x1, x2, y, texte, coul="otInk"):
    return (r"\draw[accol7,otMuted] (%s,%s) -- (%s,%s);" % (f7(x1), f7(y), f7(x2), f7(y))
            + "\n" + r"\node[anchor=south,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f7((x1 + x2) / 2), f7(y + .2), texte))


def accolade_bas(x1, x2, y, texte, coul=VERT7):
    return (r"\draw[accol7,%s] (%s,%s) -- (%s,%s);" % (coul, f7(x2), f7(y), f7(x1), f7(y))
            + "\n" + r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f7((x1 + x2) / 2), f7(y - .2), texte))


# ================================================================ outils de géométrie (quiz de 6e, agent 2)
V6 = "otGreenDark"
O6 = "otOrange!90!black"
MU6 = "otMuted"
PETIT = r"font=\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"font=\otRegular"
ANCRES = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]
TR = "otNavy,line width=1.1pt"
TRF = "otNavy,line width=.75pt"
TRV = f"{V6},line width=1.5pt"
TRVF = f"{V6},line width=.9pt"
TRVP = f"{V6},line width=1.1pt,dash pattern=on 4pt off 2.5pt"
TRO = f"{O6},line width=1.2pt,dash pattern=on 4pt off 2.5pt"
GEO = {}


def geo(nom, s=None):
    GEO[nom] = {"s": s, "pts": {}, "angles": [], "segs": [], "ticks": [], "droits": [], "cercles": [], "meds": []}
    return GEO[nom]


def pol(p, L, a):
    return (p[0] + L * math.cos(math.radians(a)), p[1] + L * math.sin(math.radians(a)))


def direc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def milieu(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def texte(x_, y_, t_, coul="otInk", ancre="center", st=TXT):
    return r"\node[anchor=%s,text=%s,inner sep=1pt,align=center,%s] at (%s,%s) {%s};" % (ancre, coul, st, f7(x_), f7(y_), t_)


def ligne(pts, st, ferme=False):
    return r"\draw[%s] %s%s;" % (st, " -- ".join("(%s,%s)" % (f7(x_), f7(y_)) for x_, y_ in pts), " -- cycle" if ferme else "")


def ancre_dir(dx, dy):
    return ANCRES[round(math.degrees(math.atan2(dy, dx)) / 45) % 8]


def pt_(p, coul="otNavy", r_=.055):
    return r"\fill[%s] (%s,%s) circle (%s);" % (coul, f7(p[0]), f7(p[1]), f7(r_))


def nom_pt(p, t_, ang, coul="otInk", d=.13, st=TXT):
    """Nom d'un point posé dans la direction ang (degrés), à distance d."""
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return texte(p[0] + d * dx, p[1] + d * dy, t_, coul, ancre_dir(dx, dy), st)


def notes(x_, y_, lignes, dy=.46, ancre="north"):
    return "\n".join(texte(x_, y_ - k_ * dy, t_, c_, ancre, PETIT) for k_, (t_, c_) in enumerate(lignes))


def deg(v):
    return r"$%s^\circ$" % v


def lib_seg(p, q, t_, cote=1, coul="otInk", d=.12, st=TXT):
    """Texte au milieu de [pq], décalé perpendiculairement (cote = +1 : à gauche de p → q)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * cote, dx / L * cote
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return texte(mx + d * nx, my + d * ny, t_, coul, ancre_dir(nx, ny), st)


def tic(g, p, q, n=1, coul="otNavy"):
    """Codage de longueur : n petits traits au milieu de [pq] (enregistrés pour verif_quiz.py)."""
    g["ticks"].append((p, q, n))
    m = milieu(p, q)
    a = direc(p, q)
    s = []
    for k in range(n):
        c = pol(m, (k - (n - 1) / 2) * .09, a)
        s.append(ligne([pol(c, .12, a + 90), pol(c, .12, a - 90)], f"{coul},line width=.8pt"))
    return "\n".join(s)


def droit_(g, a, b, c, coul="otNavy", t=.22):
    """Angle droit codé au sommet b (enregistré)."""
    g["droits"].append((a, b, c))
    return angle_droit(a, b, c, f"{coul},line width=.7pt", t)


def angle(g, o, p, q, coul, r=.5, val=None, txt=None, lr=None, am=None, op=.16, marques=0, plein=True, lw=".8pt"):
    """Angle de sommet o, de [op) à [oq) dans le sens direct (au plus un angle plat). val : mesure annoncée,
    enregistrée pour verif_quiz.py ; txt : texte posé sur la bissectrice (ou dans la direction am) à la distance lr."""
    a1 = direc(o, p)
    sw = (direc(o, q) - a1) % 360
    assert 0 < sw <= 180 + 1e-9, (o, p, q, sw)
    if val is not None:
        g["angles"].append((o, p, q, val))
        assert abs(sw - val) < 1e-6, (val, sw)
    s = []
    if plein:
        s.append(r"\fill[%s,opacity=%s] (%s,%s) -- (%s,%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (
            coul, op, f7(o[0]), f7(o[1]), f7(pol(o, r, a1)[0]), f7(pol(o, r, a1)[1]), f7(a1), f7(a1 + sw), f7(r)))
    s.append(r"\draw[%s,line width=%s] (%s,%s) arc[start angle=%s,end angle=%s,radius=%s];" % (
        coul, lw, f7(pol(o, r, a1)[0]), f7(pol(o, r, a1)[1]), f7(a1), f7(a1 + sw), f7(r)))
    for k in range(marques):
        t_ = a1 + sw / 2 + (k - (marques - 1) / 2) * min(5.0, sw / 6)
        s.append(ligne([pol(o, r - .09, t_), pol(o, r + .09, t_)], f"{coul},line width=.8pt"))
    if txt:
        if am is None:
            am = a1 + sw / 2
        if lr is None:
            lr = min(max(r + .32, .36 / math.sin(math.radians(max(sw, 8) / 2))), r + 1.2)
        s.append(texte(*pol(o, lr, am), txt, coul, "center"))
        if val is not None:
            assert re.sub(r"\D", "", txt) in ("", str(val)), (txt, val)
    return "\n".join(s)


def arc_(c, r, a0, a1, st):
    p = pol(c, r, a0)
    return r"\draw[%s] (%s,%s) arc[start angle=%s,end angle=%s,radius=%s];" % (st, f7(p[0]), f7(p[1]), f7(a0), f7(a1), f7(r))


def cercle_(g, c, r, st):
    g["cercles"].append((c, r))
    return r"\draw[%s] (%s,%s) circle (%s);" % (st, f7(c[0]), f7(c[1]), f7(r))


def centre_circ(a, b, c):
    """Centre du cercle circonscrit (intersection des médiatrices), calculé."""
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    ux = ((a[0] ** 2 + a[1] ** 2) * (b[1] - c[1]) + (b[0] ** 2 + b[1] ** 2) * (c[1] - a[1]) + (c[0] ** 2 + c[1] ** 2) * (a[1] - b[1])) / d
    uy = ((a[0] ** 2 + a[1] ** 2) * (c[0] - b[0]) + (b[0] ** 2 + b[1] ** 2) * (a[0] - c[0]) + (c[0] ** 2 + c[1] ** 2) * (b[0] - a[0])) / d
    return (ux, uy)


def mediatrice(g, p, q, av, ar, st, nom=None, code=True, coul="otNavy"):
    """Médiatrice de [pq] tracée de av cm d'un côté du milieu à ar cm de l'autre (côté gauche de p → q = +)."""
    m = milieu(p, q)
    a = direc(p, q)
    u, v = pol(m, av, a + 90), pol(m, ar, a - 90)
    g["meds"].append((p, q, u, v))
    s = [ligne([v, u], st)]
    if code:
        s.append(droit_(g, q, m, u, coul, .18))
        s.append(tic(g, p, m, 1, coul))
        s.append(tic(g, m, q, 1, coul))
    return "\n".join(s)


# ================================================================ outils des quiz de fractions et de pourcentages (6e 284, 285)
TABLEAUX, BANDES, GRILLES, DISQUES, DROITES = {}, {}, {}, {}, {}
FILL_N = "otNavy!30"
FILL_V = "otGreen!45"
FILL_V2 = "otGreen!16"
FILL_B = "otNavy!8"
CHOCO = "brown!42"
RAINURE = "brown!75!black,line width=.6pt"
FIN = "otNavy!70,line width=.55pt"
BORD = "otNavy,line width=.9pt"
HF = .84      # hauteur d'une ligne de tableau qui contient une fraction ou deux lignes de texte
SANS_FOND = PETIT + ",fill=none"


def fr_tex(q):
    q = Fr(q)
    return r"$%d$" % q.numerator if q.denominator == 1 else r"$\dfrac{%d}{%d}$" % (q.numerator, q.denominator)


def table(nom, lignes, larg, h=.56, x0=0.0, y0=0.0, col0=True, styles=None, fonds=None, marge=.34):
    """Tableau : en-têtes en bleu ; colonnes élargies à leur plus long texte ; lignes plus hautes si fraction."""
    TABLEAUX[nom] = [list(l_) for l_ in lignes]
    larg = [max(w_, max(_largeur(l_[j])[0] for l_ in lignes) + marge) for j, w_ in enumerate(larg)]
    hs = [HF if any("frac" in c_ or "\\\\" in c_ for c_ in l_) else h for l_ in lignes]
    st, fd = {}, {}
    for j in range(len(lignes[0])):
        st[(0, j)] = TN
    if col0:
        for i in range(1, len(lignes)):
            st[(i, 0)] = TN
            fd[(i, 0)] = FILL_B
    st.update(styles or {})
    fd.update(fonds or {})
    return tableau(x0, y0, larg, hs, lignes, st, fd), sum(larg), sum(hs)


def lignes_notes(x_, y_, items, dy=.46, ancre="north"):
    """Lignes de notes ; une ligne qui contient une fraction est plus haute : la suivante descend d'autant."""
    out, y = [], y_
    for t_, c_ in items:
        out.append(texte(x_, y, t_, c_, ancre, PETIT))
        y -= dy + (.42 if "dfrac" in t_ else 0)
    return out


def accolade(x1, x2, y, t_, coul="otInk", dessous=False, ct=None):
    """Accolade horizontale ; dessous : tracée de droite à gauche, pointe vers le bas, texte au-dessous."""
    ct = ct or coul
    if "dfrac" in t_:
        t_ = t_.replace("\\\\", "\\\\[6pt]")
    if dessous:
        return [r"\draw[accol6,%s] (%s,%s) -- (%s,%s);" % (coul, f7(x2), f7(y), f7(x1), f7(y)),
                texte((x1 + x2) / 2, y - .24, t_, ct, "north", PETIT)]
    return [r"\draw[accol6,%s] (%s,%s) -- (%s,%s);" % (coul, f7(x1), f7(y), f7(x2), f7(y)),
            texte((x1 + x2) / 2, y + .24, t_, ct, "south", PETIT)]


def bande(nom, x0, y0, L, h, n, couleurs=None, etiq=None, coul_etiq=V6):
    """Bande de longueur L partagée en n parts égales ; couleurs = {indice : remplissage} ; BANDES[nom] garde
    (n, couleurs, L) ; etiq = {indice : texte} écrit au milieu de la part (sans fond : aucun trait dessous)."""
    couleurs = couleurs or {}
    BANDES.setdefault(nom, []).append((n, dict(couleurs), round(L, 3)))
    p = L / n
    s = []
    for i, c_ in couleurs.items():
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c_, f7(x0 + i * p), f7(y0), f7(x0 + (i + 1) * p), f7(y0 + h)))
    for i in range(1, n):
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (FIN, f7(x0 + i * p), f7(y0), f7(x0 + i * p), f7(y0 + h)))
    s.append(r"\draw[%s] (%s,%s) rectangle (%s,%s);" % (BORD, f7(x0), f7(y0), f7(x0 + L), f7(y0 + h)))
    for i, t_ in (etiq or {}).items():
        s.append(texte(x0 + (i + .5) * p, y0 + h / 2, t_, coul_etiq, "center", SANS_FOND))
    return s


def grille(nom, x0, y0, W, H, nc, nl, cellules, fond="white", trait=FIN, bord=BORD):
    """Rectangle W × H partagé en nc colonnes et nl lignes ; cellules = {(colonne, ligne depuis le haut) : remplissage}."""
    GRILLES.setdefault(nom, []).append((nc, nl, dict(cellules), round(W, 3), round(H, 3)))
    cw, ch = W / nc, H / nl
    s = [r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f7(x0), f7(y0), f7(x0 + W), f7(y0 + H))]
    for (c, l), rem in cellules.items():
        y_ = y0 + (nl - 1 - l) * ch
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (rem, f7(x0 + c * cw), f7(y_), f7(x0 + (c + 1) * cw), f7(y_ + ch)))
    for i in range(1, nc):
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (trait, f7(x0 + i * cw), f7(y0), f7(x0 + i * cw), f7(y0 + H)))
    for j in range(1, nl):
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (trait, f7(x0), f7(y0 + j * ch), f7(x0 + W), f7(y0 + j * ch)))
    s.append(r"\draw[%s] (%s,%s) rectangle (%s,%s);" % (bord, f7(x0), f7(y0), f7(x0 + W), f7(y0 + H)))
    return s


def disque(nom, cx, cy, r, n, pleines, fill):
    """Pizza partagée en n secteurs égaux (à partir du haut, sens des aiguilles d'une montre) ; pleines secteurs remplis."""
    DISQUES.setdefault(nom, []).append((n, pleines))
    s = []
    for k in range(pleines):
        a0 = 90 - k * 360 / n
        a1 = a0 - 360 / n
        s.append(r"\fill[%s] (%s,%s) -- (%s,%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;"
                 % (fill, f7(cx), f7(cy), f7(cx + r * math.cos(math.radians(a0))), f7(cy + r * math.sin(math.radians(a0))),
                    f7(a0), f7(a1), f7(r)))
    for k in range(n):
        a = math.radians(90 - k * 360 / n)
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (FIN, f7(cx), f7(cy), f7(cx + r * math.cos(a)), f7(cy + r * math.sin(a))))
    s.append(r"\draw[%s] (%s,%s) circle[radius=%s];" % (BORD, f7(cx), f7(cy), f7(r)))
    return s


def droite(nom, den, kmax, U, bas, points=(), y_=0.0, moyens=None):
    """Demi-droite graduée : un intervalle = 1/den, U = longueur de l'unité (cm) ; graduations longues aux entiers,
    moyennes tous les « moyens » intervalles ; bas = {k : texte gris sous la graduation k} ;
    points = [(k, texte, couleur, 'haut' ou 'bas')] : point d'abscisse k/den et son étiquette."""
    def X_(k):
        return U * k / den
    DROITES[nom] = {"den": den, "kmax": kmax, "U": U, "points": [(k, t_) for k, t_, _c, _p in points], "bas": dict(bas)}
    s = [r"\draw[axe6] (-.2,%s) -- (%s,%s);" % (f7(y_), f7(X_(kmax) + .45), f7(y_))]
    for k in range(kmax + 1):
        if k % den == 0:
            h_, lw = .16, ".8pt"
        elif moyens and k % moyens == 0:
            h_, lw = .12, ".6pt"
        else:
            h_, lw = .08, ".5pt"
        s.append(r"\draw[otMuted,line width=%s] (%s,%s) -- (%s,%s);" % (lw, f7(X_(k)), f7(y_ - h_), f7(X_(k)), f7(y_ + h_)))
    for k, t_ in bas.items():
        s.append(r"\node[gradTexte6] at (%s,%s) {%s};" % (f7(X_(k)), f7(y_ - .22), t_))
    for k, t_, c_, pos in points:
        s.append(r"\fill[%s] (%s,%s) circle[radius=.065];" % (c_, f7(X_(k)), f7(y_)))
        if pos == "haut":
            s.append(texte(X_(k), y_ + .24, t_, c_, "south", PETIT))
        else:
            s.append(texte(X_(k), y_ - .26, t_, c_, "north", PETIT))
    return s, X_




# ================================================================ outils des quiz de l'école (CM2 → CE1)
NUMERATIONS, GRADUEES = {}, {}
CHIFFRE = r"font=\large,inner sep=0pt,fill=none"


def nbl(v):
    r"""Entier en LaTeX, classes séparées par une espace fine : 30400017 -> 30\,400\,017."""
    s = str(int(v))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    g.insert(0, s)
    return r"\,".join(g)


def numeration(nom, nombres, w=.5, noms=None, coul=None, x0=0.0, y0=0.0, cadre=None, cache=0, fonds=None, h3=.58):
    """Tableau de numération millions | milliers | unités simples (c, d, u) ; une ligne par nombre (chaîne de chiffres,
    alignée à droite, ou "" pour une ligne vide) ; y0 = haut du tableau.
    coul = {ligne : couleur des chiffres} ; noms = étiquettes à gauche ; cadre = colonne (0 à 8) encadrée en vert ;
    cache = nombre de colonnes de droite couvertes d'un carton gris (ligne 0) ; fonds = {(ligne, colonne) : remplissage}.
    Renvoie (code, largeur, hauteur, abscisses des colonnes, ordonnées des lignes)."""
    NUMERATIONS[nom] = list(nombres)
    h1, h2 = .78, .42
    n = 9
    W = n * w
    H = h1 + h2 + h3 * len(nombres)
    xs = [x0 + (j + .5) * w for j in range(n)]
    ys = [y0 - h1 - h2 - (i + .5) * h3 for i in range(len(nombres))]
    s = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f7(x0), f7(y0 - h1 - h2), f7(x0 + W), f7(y0))]
    for (i, j), rem in (fonds or {}).items():
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (rem, f7(x0 + j * w), f7(ys[i] - h3 / 2), f7(x0 + (j + 1) * w), f7(ys[i] + h3 / 2)))
    for yy in [0, h1, h1 + h2] + [h1 + h2 + h3 * (i + 1) for i in range(len(nombres))]:
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) -- (%s,%s);" % (f7(x0), f7(y0 - yy), f7(x0 + W), f7(y0 - yy)))
    for k in range(n + 1):
        x_ = x0 + k * w
        if k % 3 == 0:
            s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) -- (%s,%s);" % (f7(x_), f7(y0), f7(x_), f7(y0 - H)))
        else:
            s.append(r"\draw[otNavy!35,line width=.4pt] (%s,%s) -- (%s,%s);" % (f7(x_), f7(y0 - h1), f7(x_), f7(y0 - H)))
    for c, nom_c in enumerate(["millions", "milliers", r"unités\\simples"]):
        s.append(r"\node[entete6,align=center] at (%s,%s) {%s};" % (f7(x0 + (3 * c + 1.5) * w), f7(y0 - h1 / 2), nom_c))
        for j, r_ in enumerate("cdu"):
            s.append(r"\node[rang6] at (%s,%s) {%s};" % (f7(xs[3 * c + j]), f7(y0 - h1 - h2 / 2), r_))
    for i, ch in enumerate(nombres):
        c_ = (coul or {}).get(i, "otNavy")
        dep = n - len(ch)
        for k, d_ in enumerate(ch):
            j = dep + k
            if cache and i == 0 and j >= n - cache:
                continue
            s.append(r"\node[%s,text=%s] at (%s,%s) {$%s$};" % (CHIFFRE, c_, f7(xs[j]), f7(ys[i]), d_))
        if noms:
            s.append(r"\node[anchor=east,text=%s,inner sep=1pt,%s] at (%s,%s) {%s};" % (c_, PETIT, f7(x0 - .12), f7(ys[i]), noms[i]))
    if cache:
        xa = x0 + (n - cache) * w
        s.append(r"\fill[otMuted!30,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (f7(xa + .04), f7(ys[0] - h3 / 2 + .05), f7(x0 + W - .04), f7(ys[0] + h3 / 2 - .05)))
        s.append(r"\draw[otMuted,line width=.6pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (f7(xa + .04), f7(ys[0] - h3 / 2 + .05), f7(x0 + W - .04), f7(ys[0] + h3 / 2 - .05)))
    if cadre is not None:
        xc = x0 + cadre * w
        s.append(r"\draw[otGreenDark,line width=1.1pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
                 % (f7(xc + .04), f7(y0 - H + .04), f7(xc + w - .04), f7(y0 - h1 + .02)))
    return "\n".join(s), W, H, xs, ys


def graduee(nom, n, dx, bas=None, points=None, y=0.0, x0=0.0, fleche=True, coul_bas="otMuted", h_lettre=.2):
    """Demi-droite graduée régulière : traits 0 à n espacés de dx ; bas = {trait : texte sous le trait} ;
    points = {trait : (lettre, couleur)} : point sur le trait, lettre au-dessus. Renvoie (code, X)."""
    def X_(k):
        return x0 + k * dx
    GRADUEES[nom] = {"n": n, "bas": dict(bas or {}), "points": {k: l_ for k, (l_, _c) in (points or {}).items()}}
    s = [r"\draw[%s] (%s,%s) -- (%s,%s);" % ("axe6" if fleche else "grad6", f7(X_(0) - .2), f7(y), f7(X_(n) + (.45 if fleche else .2)), f7(y))]
    for k in range(n + 1):
        s.append(r"\draw[otMuted,line width=.7pt] (%s,%s) -- (%s,%s);" % (f7(X_(k)), f7(y - .12), f7(X_(k)), f7(y + .12)))
    for k, t_ in (bas or {}).items():
        s.append(r"\node[gradTexte6,text=%s] at (%s,%s) {%s};" % (coul_bas, f7(X_(k)), f7(y - .2), t_))
    for k, (l_, c_) in (points or {}).items():
        s.append(r"\fill[%s] (%s,%s) circle[radius=.075];" % (c_, f7(X_(k)), f7(y)))
        s.append(r"\node[anchor=south,text=%s,inner sep=1pt,font=\otMedium] at (%s,%s) {%s};" % (c_, f7(X_(k)), f7(y + h_lettre), l_))
    return "\n".join(s), X_


def bonds(X_, k1, k2, y=0.0, coul="otGreenDark", haut=.32, numeros=True):
    """Petits bonds (arcs) au-dessus des intervalles k1 → k2, numérotés 1, 2, 3… (compter les intervalles, pas les traits)."""
    s = []
    for i, k in enumerate(range(k1, k2), start=1):
        xa, xb = X_(k), X_(k + 1)
        s.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.4mm]}] (%s,%s) .. controls (%s,%s) and (%s,%s) .. (%s,%s);"
                 % (coul, f7(xa + .03), f7(y + .14), f7(xa + .15), f7(y + haut + .1), f7(xb - .15), f7(y + haut + .1), f7(xb - .03), f7(y + .14)))
        if numeros:
            s.append(r"\node[anchor=south,text=%s,inner sep=1pt,%s] at (%s,%s) {$%d$};" % (coul, PETIT, f7((xa + xb) / 2), f7(y + haut + .1), i))
    return s

# ================================================================ figures propres au quiz 307
FORMES = {}
SOLIDES = {}       # nom : (sommets, faces, faces vues, arêtes cachées, arêtes vues, échelle, origine)
ASSEMBLAGES = {}   # nom : hauteurs des piles, rangée avant d'abord
VUES = {}          # nom : vues dessinées
CF = .5 * math.cos(math.radians(45))   # perspective cavalière : fuyantes à 45°, coefficient 0,5
SF = .5 * math.sin(math.radians(45))
VPROJ = (-CF, 1.0, -SF)                # un point et son translaté par VPROJ ont la même image
ARETE = "draw=otNavy,line width=1.1pt"
CACHE = "otNavy,line width=.8pt,dash pattern=on 3pt off 2pt"
ARETEV = "draw=%s,line width=1.3pt" % V6
CACHEV = "%s,line width=1pt,dash pattern=on 3pt off 2pt" % V6
CUBE = "draw=otNavy,line width=.7pt"
TRN = "draw=otNavy,line width=.9pt"
FOND = "otNavy!8"
FV = "otGreen!28"
FO_ = "otOrange!30"


def remplir(pts, fond):
    return r"\fill[%s] %s -- cycle;" % (fond, " -- ".join("(%s,%s)" % (f7(x_), f7(y_)) for x_, y_ in pts))


def rect(x0, y0, x1, y1, fond, st=TRN):
    return r"\filldraw[fill=%s,%s] (%s,%s) rectangle (%s,%s);" % (fond, st, f7(x0), f7(y0), f7(x1), f7(y1))


def P3(p, a=1.0, o=(0.0, 0.0)):
    """Perspective cavalière : x vers la droite, y vers l'arrière (fuyantes), z vers le haut."""
    return (o[0] + a * (p[0] + CF * p[1]), o[1] + a * (p[2] + SF * p[1]))


def normale(pts):
    nx = ny = nz = 0.0
    for i in range(len(pts)):
        (x1, y1, z1), (x2, y2, z2) = pts[i], pts[(i + 1) % len(pts)]
        nx += (y1 - y2) * (z1 + z2)
        ny += (z1 - z2) * (x1 + x2)
        nz += (x1 - x2) * (y1 + y2)
    return (nx, ny, nz)


def polyedre(nom, S3, F, a, o=(0.0, 0.0), fonds=None, fond=FOND, trait=ARETE, cache=CACHE):
    """Polyèdre convexe : faces vues (normale sortante tournée vers l'observateur) remplies, arêtes cachées (leurs deux
    faces cachées) en pointillés, arêtes vues en trait plein."""
    g = [sum(p[k] for p in S3) / len(S3) for k in range(3)]
    vis = []
    for f_ in F:
        pts = [S3[i] for i in f_]
        n = normale(pts)
        c = [sum(p[k] for p in pts) / len(pts) for k in range(3)]
        if sum(n[k] * (c[k] - g[k]) for k in range(3)) < 0:
            n = tuple(-v for v in n)
        vis.append(sum(n[k] * VPROJ[k] for k in range(3)) < -1e-9)
    adj = {}
    for fi, f_ in enumerate(F):
        for i in range(len(f_)):
            adj.setdefault(tuple(sorted((f_[i], f_[(i + 1) % len(f_)]))), []).append(fi)
    cach = sorted(e for e, fs in adj.items() if not any(vis[j] for j in fs))
    vues = sorted(e for e, fs in adj.items() if any(vis[j] for j in fs))
    SOLIDES[nom] = (S3, F, vis, cach, vues, a, o)
    s = [remplir([P3(S3[i], a, o) for i in f_], (fonds or {}).get(fi, fond)) for fi, f_ in enumerate(F) if vis[fi]]
    s += [ligne([P3(S3[e[0]], a, o), P3(S3[e[1]], a, o)], cache) for e in cach]
    s += [ligne([P3(S3[e[0]], a, o), P3(S3[e[1]], a, o)], trait) for e in vues]
    return s


def pyramide(n, R, H, rot=0.0):
    base = [(R * math.cos(rot + 2 * math.pi * k / n), R * math.sin(rot + 2 * math.pi * k / n), 0.0) for k in range(n)]
    return base + [(0.0, 0.0, H)], [list(range(n))] + [[k, (k + 1) % n, n] for k in range(n)]


def prisme(base2d, D):
    """Prisme droit : base dans le plan de face y = 0 (points (x, z)), seconde base en y = D."""
    n = len(base2d)
    S3 = [(x_, 0.0, z_) for x_, z_ in base2d] + [(x_, D, z_) for x_, z_ in base2d]
    return S3, [list(range(n)), list(range(n, 2 * n))] + [[k, (k + 1) % n, n + (k + 1) % n, n + k] for k in range(n)]


def boite(S3, a, o):
    xs = [P3(p, a, o)[0] for p in S3]
    ys = [P3(p, a, o)[1] for p in S3]
    return min(xs), max(xs), min(ys), max(ys)


def assemblage(nom, H, a, o=(0.0, 0.0), fonds=("otNavy!9", "otNavy!24", "otNavy!40")):
    """Cubes dessinés de l'arrière vers l'avant, de bas en haut, de gauche à droite : chacun recouvre ce qu'il cache.
    H[r][c] : hauteur de la pile de la rangée r (0 = avant) et de la colonne c (0 = gauche)."""
    ASSEMBLAGES[nom] = [list(r_) for r_ in H]
    cubes = sorted(((c, r, k) for r in range(len(H)) for c in range(len(H[r])) for k in range(H[r][c])),
                   key=lambda t_: (-t_[1], t_[2], t_[0]))
    s = []
    for c, r, k in cubes:
        faces = ([(c, r, k), (c + 1, r, k), (c + 1, r, k + 1), (c, r, k + 1)],
                 [(c, r, k + 1), (c + 1, r, k + 1), (c + 1, r + 1, k + 1), (c, r + 1, k + 1)],
                 [(c + 1, r, k), (c + 1, r + 1, k), (c + 1, r + 1, k + 1), (c + 1, r, k + 1)])
        for f_, fd in zip(faces, fonds):
            s.append(r"\filldraw[fill=%s,%s] %s -- cycle;" % (fd, CUBE, " -- ".join(
                "(%s,%s)" % (f7(x_), f7(y_)) for x_, y_ in (P3(p, a, o) for p in f_))))
    return s


def largeur_assemblage(H, a):
    return a * (max(len(r_) for r_ in H) + CF * len(H))


def hauteur_assemblage(H, a):
    return a * (max(max(r_) for r_ in H) + SF * len(H))


def carre(x0, y0, w, fond="otNavy!7", st="draw=otNavy,line width=.8pt"):
    return r"\filldraw[fill=%s,%s] (%s,%s) rectangle (%s,%s);" % (fond, st, f7(x0), f7(y0), f7(x0 + w), f7(y0 + w))


def vue_dessus(nom, H, w, o, codes=True, coul=V6):
    VUES.setdefault(nom, {})["dessus"] = [[H[r][c] if codes else (1 if H[r][c] else 0) for c in range(len(H[r]))] for r in range(len(H))]
    s = []
    for r in range(len(H)):
        for c in range(len(H[r])):
            if H[r][c]:
                s.append(carre(o[0] + c * w, o[1] + r * w, w))
                if codes:
                    s.append(texte(o[0] + (c + .5) * w, o[1] + (r + .5) * w, "$%d$" % H[r][c], coul))
    return s


def colonnes(nom, cle, cols, w, o, fond="otNavy!7", st="draw=otNavy,line width=.8pt"):
    """Vue dessinée colonne par colonne (cols[i] carrés empilés)."""
    VUES.setdefault(nom, {})[cle] = list(cols)
    return [carre(o[0] + c * w, o[1] + k * w, w, fond, st) for c in range(len(cols)) for k in range(cols[c])]


def vue_face_de(H):
    return [max(H[r][c] if c < len(H[r]) else 0 for r in range(len(H))) for c in range(max(len(r_) for r_ in H))]


def vue_droite_de(H):
    """Vue de droite : de gauche à droite sur le dessin, de l'avant vers l'arrière."""
    return [max(r_) for r_ in H]


# ---------------------------------------------------------------- patrons de cube (cases unité) et pliage
def _s3(a, b):
    return [a[i] - b[i] for i in range(3)]


def _d3(a, b):
    return sum(a[i] * b[i] for i in range(3))


def _rot(u, ang):
    n = math.sqrt(_d3(u, u))
    x, y, z = (u[0] / n, u[1] / n, u[2] / n)
    c, s = math.cos(ang), math.sin(ang)
    C = 1 - c
    return [[c + x * x * C, x * y * C - z * s, x * z * C + y * s],
            [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
            [z * x * C - y * s, z * y * C + x * s, c + z * z * C]]


def _mv(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def _mm(A, B):
    return [[sum(A[i][k_] * B[k_][j] for k_ in range(3)) for j in range(3)] for i in range(3)]


def plier(cases):
    """Plie un patron de cases unité (charnières à 90°, toujours du même côté) ; carte plan -> espace par case."""
    cases = [tuple(c) for c in cases]
    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    cartes = {cases[0]: (I3, [0.0, 0.0, 0.0])}
    file_ = [cases[0]]

    def app(M, p):
        R, t = M
        v = _mv(R, [p[0], p[1], 0.0])
        return [v[i] + t[i] for i in range(3)]

    while file_:
        c = file_.pop(0)
        R, t = cartes[c]
        n = _mv(R, [0, 0, 1])
        for d, (e1, e2) in {(1, 0): ((1, 0), (1, 1)), (-1, 0): ((0, 0), (0, 1)),
                            (0, 1): ((0, 1), (1, 1)), (0, -1): ((0, 0), (1, 0))}.items():
            nb_ = (c[0] + d[0], c[1] + d[1])
            if nb_ not in cases or nb_ in cartes:
                continue
            A = app((R, t), (c[0] + e1[0], c[1] + e1[1]))
            B = app((R, t), (c[0] + e2[0], c[1] + e2[1]))
            centre = app((R, t), (nb_[0] + .5, nb_[1] + .5))
            for ang in (math.pi / 2, -math.pi / 2):
                Rot = _rot(_s3(B, A), ang)
                cc = [x + y for x, y in zip(_mv(Rot, _s3(centre, A)), A)]
                if _d3(n, _s3(cc, A)) > 1e-9:
                    break
            cartes[nb_] = (_mm(Rot, R), [x + y for x, y in zip(_mv(Rot, _s3(t, A)), A)])
            file_.append(nb_)
    return {c: (lambda p, M=M: [round(x, 6) + 0.0 for x in app(M, p)]) for c, M in cartes.items()}


def centres_plies(cases):
    m = plier(cases)
    return {c: tuple(round(v, 6) for v in m[c]((c[0] + .5, c[1] + .5))) for c in m}


def superposees(cases):
    """Cases qui tombent au même endroit après pliage."""
    cen = centres_plies(cases)
    out = set()
    for a in cases:
        for b in cases:
            if a != b and cen[tuple(a)] == cen[tuple(b)]:
                out |= {tuple(a), tuple(b)}
    return out


def patron(cases, u, o=(0.0, 0.0), fills=None, textes_=None, coul_t="otInk", st=TRN):
    s = []
    for (a, b) in cases:
        s.append(rect(o[0] + a * u, o[1] + b * u, o[0] + (a + 1) * u, o[1] + (b + 1) * u, (fills or {}).get((a, b), FOND), st))
    for (a, b), t_ in (textes_ or {}).items():
        c_ = coul_t.get((a, b), "otInk") if isinstance(coul_t, dict) else coul_t
        s.append(texte(o[0] + (a + .5) * u, o[1] + (b + .5) * u, t_, c_, "center", TXT))
    return s


# ---------------------------------------------------------------- m1 : le cône
def fig_m1():
    R, H, b = 1.1, 2.3, .38
    t1 = math.asin(b / H)                       # points de contact des génératrices tangentes (pôle du sommet)
    xt, yt = R * math.cos(t1), b * math.sin(t1)
    FORMES["m1_corrige"] = {"R": R, "H": H, "b": b, "contact": (xt, yt), "faces_planes": 1, "surface_courbe": True}
    d1, d2 = math.degrees(t1), 180 - math.degrees(t1)
    s = [r"\fill[otNavy!10] (0,%s) -- (%s,%s) arc[start angle=%s,end angle=%s,x radius=%s,y radius=%s] -- cycle;"
         % (f7(H), f7(-xt), f7(yt), f7(d2), f7(360 + d1), f7(R), f7(b)),
         r"\draw[%s] (%s,%s) arc[start angle=%s,end angle=%s,x radius=%s,y radius=%s];" % (CACHEV, f7(xt), f7(yt), f7(d1), f7(d2), f7(R), f7(b)),
         r"\draw[%s] (%s,%s) arc[start angle=%s,end angle=%s,x radius=%s,y radius=%s];" % (ARETEV, f7(-xt), f7(yt), f7(d2), f7(360 + d1), f7(R), f7(b)),
         ligne([(-xt, yt), (0, H), (xt, yt)], "otNavy,line width=1.1pt")]
    s.append(texte(R * .55 + .25, H * .55, "surface courbe", "otNavy", "west", PETIT))
    s.append(texte(R + .15, -.12, "base : un disque plat", V6, "west", PETIT))
    s += lignes_notes(.9, -b - .3, [(r"base : une face plane (un disque)", V6),
                                    (r"le reste : une surface courbe", V6),
                                    (r"donc pas un polyèdre", V6)])
    return tikz6(*s)


FIGURES["m1_corrige"] = fig_m1()


# ---------------------------------------------------------------- m2 : pyramide à base hexagonale
def fig_m2(nom, corrige):
    a = .7
    S3, F = pyramide(6, 2.0, 2.8, math.radians(20))   # réglages sans coïncidence de perspective
    fonds = {k: (FV if corrige else FOND) for k in range(1, 7)}
    s = polyedre(nom, S3, F, a, fonds=fonds)
    if corrige:
        ap = P3(S3[6], a)
        s.append(pt_(ap, V6, .07))
        s.append(texte(ap[0] + .15, ap[1], "sommet commun", V6, "west", PETIT))
        x0, x1, y0, _ = boite(S3, a, (0, 0))
        s += lignes_notes((x0 + x1) / 2, y0 - .2, [(r"une base : un hexagone, dessous", "otNavy"),
                                                   (r"six faces triangulaires", V6),
                                                   (r"réunies en un même sommet", V6)])
    return tikz6(*s)


FIGURES["m2_enonce"] = fig_m2("m2_enonce", False)
FIGURES["m2_corrige"] = fig_m2("m2_corrige", True)


# ---------------------------------------------------------------- m3 : nombre de sommets de quatre solides
def solides_m3():
    r_ = .8
    penta = [(r_ * math.cos(math.radians(81 + 72 * k)), r_ + r_ * math.sin(math.radians(81 + 72 * k))) for k in range(5)]
    return [("cube", ("cube",), prisme([(0, 0), (1.3, 0), (1.3, 1.3), (0, 1.3)], 1.3), (0.6, 3.55), 4, 8),
            ("tri", ("pyramide", "base : triangle"), pyramide(3, .95, 1.7, math.radians(-84)), (3.6, 3.55), 3, 4),
            ("penta", ("pyramide", "base : pentagone"), pyramide(5, .95, 1.7, math.radians(-36)), (0.6, 0.0), 5, 6),
            ("prisme", ("prisme droit", "bases : pentagones"), prisme(penta, 1.5), (3.6, 0.0), 5, 10)]


def fig_m3(nom, corrige):
    s, F_ = [], {}
    for cle, noms, (S3, F), o, nb, som in solides_m3():
        x0, x1, y0, y1 = boite(S3, 1.0, (0, 0))
        oo = (o[0] - (x0 + x1) / 2 + 1.0, o[1] - y0 + 1.3)
        s += polyedre("%s_%s" % (nom, cle), S3, F, 1.0, oo)
        F_[cle] = {"sommets": len(S3), "base": nb, "attendu": som}
        xc = oo[0] + (x0 + x1) / 2
        lig = [(t_, "otNavy") for t_ in noms]
        if corrige:
            s += [pt_(P3(p, 1.0, oo), V6, .06) for p in S3]
            lig.append((r"$%d$ sommets" % len(S3), V6))
        s += lignes_notes(xc, oo[1] + y0 - .1, lig, dy=.4)
    FORMES[nom] = F_
    if corrige:
        s += lignes_notes(3.4, -.15, [(r"pyramides : $3 + 1 = 4$ et $5 + 1 = 6$", V6), (r"cube : $4 + 4 = 8$ ; prisme : $5 + 5 = 10$", V6)])
    return tikz6(*s)


FIGURES["m3_enonce"] = fig_m3("m3_enonce", False)
FIGURES["m3_corrige"] = fig_m3("m3_corrige", True)


# ---------------------------------------------------------------- m4 : six carrés en U
M4 = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)]


def fig_m4(nom, corrige):
    u = .75
    FORMES[nom] = {"cases": list(M4)}
    if not corrige:
        return tikz6(*patron(M4, u))
    sup = superposees(M4)
    fills = {c: (FO_ if c in sup else FV) for c in M4}
    s = patron(M4, u, fills=fills, textes_={(0, 1): "$1$", (3, 1): "$2$"}, coul_t=O6)
    s += lignes_notes(2 * u, -.2, [(r"en vert : le tour du cube", V6),
                                   (r"$1$ et $2$ : sur le même côté", O6),
                                   (r"le côté d'en face reste ouvert", V6)])
    FORMES[nom]["superposees"] = sorted(sup)
    return tikz6(*s)


FIGURES["m4_enonce"] = fig_m4("m4_enonce", False)
FIGURES["m4_corrige"] = fig_m4("m4_corrige", True)


# ---------------------------------------------------------------- m5 : patron en escalier, faces opposées
M5 = {(0, 0): "A", (1, 0): "B", (2, 0): "C", (2, 1): "D", (3, 1): "E", (4, 1): "F"}


def fig_m5(nom, corrige):
    u = .8
    FORMES[nom] = {"cases": dict(M5)}
    txt = {c: "$%s$" % l_ for c, l_ in M5.items()}
    if not corrige:
        return tikz6(*patron(list(M5), u, textes_=txt))
    paires = {"A": "otGreen!40", "C": "otGreen!40", "D": "otNavy!18", "F": "otNavy!18", "B": "white", "E": "white"}
    s = patron(list(M5), u, fills={c: paires[l_] for c, l_ in M5.items()}, textes_=txt)
    s += lignes_notes(2.5 * u, -.2, [(r"$A$ et $C$ : bouts de la ligne $A$, $B$, $C$", V6),
                                     (r"$D$ et $F$ : bouts de la ligne $D$, $E$, $F$", V6),
                                     (r"$B$ et $E$ : les deux qui restent", V6),
                                     (r"même couleur : faces opposées", "otMuted")])
    return tikz6(*s)


FIGURES["m5_enonce"] = fig_m5("m5_enonce", False)
FIGURES["m5_corrige"] = fig_m5("m5_corrige", True)


# ---------------------------------------------------------------- n1 : patron du pavé 6 x 3 x 2
N1 = [("dessous", 2, 2, 6, 3), ("devant", 2, 0, 6, 2), ("derrière", 2, 5, 6, 2), ("dessus", 2, 7, 6, 3),
      ("gauche", 0, 2, 2, 3), ("droite", 8, 2, 2, 3)]


def fig_n1():
    k = .45
    FORMES["n1_corrige"] = {"pieces": list(N1), "pave": (6, 3, 2)}
    s = []
    for nm, x, y, l_, h in N1:
        vert = {l_, h} == {6, 2}
        s.append(rect(x * k, y * k, (x + l_) * k, (y + h) * k, FV if vert else FOND, ARETEV if vert else TRN))
    for nm, x, y, l_, h in N1:
        vert = {l_, h} == {6, 2}
        rot = ",rotate=90" if l_ < h and l_ == 2 else ""
        t_ = "$%d$ sur $%d$" % (max(l_, h), min(l_, h))
        s.append(r"\node[anchor=center,text=%s,inner sep=1pt,%s%s] at (%s,%s) {%s};" % (
            V6 if vert else "otNavy", PETIT, rot, f7((x + l_ / 2) * k), f7((y + h / 2) * k), t_))
    s += lignes_notes(5 * k, -.2, [(r"$2$ rectangles de $6$ cm sur $3$ cm", "otNavy"),
                                   (r"$2$ rectangles de $6$ cm sur $2$ cm (en vert)", V6),
                                   (r"$2$ rectangles de $3$ cm sur $2$ cm", "otNavy")])
    return tikz6(*s)


FIGURES["n1_corrige"] = fig_n1()


# ---------------------------------------------------------------- n2 : pavé 7 x 2 x 2, deux bouts carrés
def fig_n2():
    a, L, l_, h = .55, 7, 2, 2
    S3, F = prisme([(0, 0), (L, 0), (L, h), (0, h)], l_)
    FORMES["n2_corrige"] = {"S3": S3, "F": F, "dims": (L, l_, h)}
    s = polyedre("n2_corrige", S3, F, a, fonds={0: "otNavy!9", 4: "otNavy!22", 3: FV})
    gauche = F[5]
    cach = SOLIDES["n2_corrige"][3]
    for i in range(4):
        e = tuple(sorted((gauche[i], gauche[(i + 1) % 4])))
        s.append(ligne([P3(S3[e[0]], a), P3(S3[e[1]], a)], CACHEV if e in cach else "%s,line width=1.3pt" % V6))
    s.append(ligne([P3(S3[i], a) for i in F[3]] + [P3(S3[F[3][0]], a)], "%s,line width=1.3pt" % V6))
    p0, p1, p2 = P3((0, 0, 0), a), P3((L, 0, 0), a), P3((L, l_, 0), a)
    s += [texte((p0[0] + p1[0]) / 2, p0[1] - .1, "$7$ cm", "otInk", "north", PETIT),
          texte(p0[0] - .1, p0[1] + a * h / 2, "$2$ cm", "otInk", "east", PETIT),
          texte((p1[0] + p2[0]) / 2 + .12, (p1[1] + p2[1]) / 2 - .05, "$2$ cm", "otInk", "north west", PETIT)]
    s += lignes_notes((p0[0] + p2[0]) / 2, -.6, [(r"en vert : les deux bouts,", V6),
                                                 (r"carrés de $2$ cm de côté", V6),
                                                 (r"les quatre autres : $7$ cm sur $2$ cm", "otNavy")])
    return tikz6(*s)


FIGURES["n2_corrige"] = fig_n2()


# ---------------------------------------------------------------- n3 : plan des hauteurs
H3 = [[2, 1, 1], [3, 2, 0]]


def fig_n3(nom, corrige):
    a = .55 if corrige else .75
    s = assemblage(nom, H3, a)
    if corrige:
        w = .5
        x0 = largeur_assemblage(H3, a) + .8
        s += vue_dessus(nom, H3, w, (x0, .35))
        s.append(texte(x0 + 1.5 * w, .35 + 2 * w + .1, "vue de dessus", "otMuted", "south", PETIT))
        s.append(texte(x0 + 1.5 * w, .35 - .08, "avant", "otMuted", "north", PETIT))
        s += lignes_notes((x0 + 3 * w) / 2, -.55, [(r"par piles : $2 + 1 + 1 + 3 + 2 = 9$", V6),
                                                   (r"par étages : $5 + 3 + 1 = 9$", V6)])
    return tikz6(*s)


FIGURES["n3_enonce"] = fig_n3("n3_enonce", False)
FIGURES["n3_corrige"] = fig_n3("n3_corrige", True)


# ---------------------------------------------------------------- n4 : une vue de face proposée
H4 = [[1, 2, 1], [3, 1, 2]]


def fig_n4(nom, corrige):
    a, w = .5, .38
    s = assemblage(nom, H4, a)
    x0 = largeur_assemblage(H4, a) + .6
    propose = [r_ for r_ in H4[0]]
    FORMES[nom] = {"propose": propose}
    if not corrige:
        s += colonnes(nom, "propose", propose, w, (x0, 0))
        s.append(texte(x0 + 1.5 * w, 3 * w + .1, "dessin", "otMuted", "south", PETIT))
        return tikz6(*s)
    vraie = vue_face_de(H4)
    s += colonnes(nom, "face", vraie, w, (x0, 0), "otGreen!25", "draw=%s,line width=.9pt" % V6)
    s.append(texte(x0 + 1.5 * w, 3 * w + .1, "vue de face", V6, "south", PETIT))
    x1 = x0 + 3 * w + .6
    s += colonnes(nom, "propose", propose, w, (x1, 0), "otOrange!22", "draw=%s,line width=.9pt" % O6)
    s.append(texte(x1 + 1.5 * w, 3 * w + .1, "dessin", O6, "south", PETIT))
    s += lignes_notes((x1 + 3 * w) / 2, -.25, [(r"de face : la plus haute pile", V6),
                                               (r"de chaque colonne", V6),
                                               (r"le dessin : la rangée de devant", O6)])
    return tikz6(*s)


FIGURES["n4_enonce"] = fig_n4("n4_enonce", False)
FIGURES["n4_corrige"] = fig_n4("n4_corrige", True)


# ---------------------------------------------------------------- n5 : trois vues, un assemblage
H5 = [[1, 0], [3, 2]]


def fig_n5(nom, corrige):
    w = .45
    s = []
    if not corrige:
        y1 = 3 * w + .95
        place = [[1 if h else 0 for h in r_] for r_ in H5]
        s += vue_dessus(nom, place, w, (.3, y1), codes=False)
        s += [texte(.3 + w, y1 + 2 * w + .1, "vue de dessus", "otMuted", "south", PETIT), texte(.3 + w, y1 - .08, "avant", "otMuted", "north", PETIT)]
        x1 = 2.6
        s += colonnes(nom, "face", vue_face_de(H5), w, (x1, y1))
        s.append(texte(x1 + w, y1 + 3 * w + .1, "vue de face", "otMuted", "south", PETIT))
        x2 = 2.0
        s += colonnes(nom, "droite", vue_droite_de(H5), w, (x2, 0))
        s += [texte(x2 + w, 3 * w + .1, "vue de droite", "otMuted", "south", PETIT),
              texte(x2 - .1, .5 * w, "avant", "otMuted", "east", PETIT), texte(x2 + 2 * w + .1, .5 * w, "arrière", "otMuted", "west", PETIT)]
        FORMES[nom] = {"dessus": place, "face": vue_face_de(H5), "droite": vue_droite_de(H5)}
        return tikz6(*s)
    a = .6
    s = assemblage(nom, H5, a)
    x0 = largeur_assemblage(H5, a) + .8
    s += vue_dessus(nom, H5, w, (x0, .3))
    s.append(texte(x0 + w, .3 + 2 * w + .1, "hauteurs", "otMuted", "south", PETIT))
    s.append(texte(x0 + w, .3 - .08, "avant", "otMuted", "north", PETIT))
    s += lignes_notes((x0 + 2 * w) / 2, -.55, [(r"devant à gauche : $1$ (vue de droite)", V6),
                                               (r"derrière à gauche : $3$ (vue de face)", V6),
                                               (r"derrière à droite : $2$", V6),
                                               (r"$1 + 3 + 2 = 6$ cubes", V6)])
    return tikz6(*s)


FIGURES["n5_enonce"] = fig_n5("n5_enonce", False)
FIGURES["n5_corrige"] = fig_n5("n5_corrige", True)
