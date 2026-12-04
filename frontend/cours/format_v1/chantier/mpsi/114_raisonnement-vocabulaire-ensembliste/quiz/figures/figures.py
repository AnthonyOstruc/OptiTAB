# -*- coding: utf-8 -*-
r"""Figures du quiz « Raisonnement et vocabulaire ensembliste » (MPSI, notion 114).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Négation mécanique d'un énoncé quantifié, tables de vérité calculées, tableau des raisonnements, courbe et droite de
l'analyse-synthèse, chaîne d'une récurrence double, restes de 10^n + 1, termes d'une récurrence forte, diagramme de
Venn, produit cartésien, image directe d'un intervalle, diagrammes sagittaux, classes modulo 6, bijection
homographique, chaînes d'une relation d'ordre ; épreuve : la moitié entière ⌊n/2⌋. Toutes les valeurs sont
calculées ici (relues par verif_quiz.py via POINTS). Énoncés sans vert ni réponse ; corrigés complétés en vert
foncé ; aucun texte sur un trait.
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
import itertools

POINTILLE = "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt"
PROJV = f"{VD},line width=0.8pt,dash pattern=on 3pt off 2pt"
DROITEO = f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt"
AR = f"{BL},line width=0.8pt,{FLECHE}"
ARV = f"{VD},line width=1.1pt,{FLECHE}"
ARM = f"otMuted!80,line width=0.6pt,{FLECHE}"
LG = "legG"
LN = "leg,text=otNavy"
DROITE = "otInk!60,line width=1.1pt"


def mil(n):
    """Entier écrit avec des espaces fines entre les milliers (pour TeX)."""
    s = str(int(n))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    g.insert(0, s)
    return "\\,".join(g)


def boite(xc, yc, w, h, t, st="cel", fond="white", bord=BL):
    s = rect(xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2, fond, bord, 0.8)
    s += noeud(xc, yc, t, st, garder=False)
    CTX["boites"].append((xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2))
    return s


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


def sagittal(haut, bas, liens, xs_h, xs_b, yh=1.75, sth=None, stb=None, stl=None, noms=("", "")):
    """Diagramme sagittal : rangée du haut (départ), rangée du bas (arrivée), flèches liens[(i, j)]."""
    sth, stb, stl = sth or {}, stb or {}, stl or {}
    s = ""
    for i, t in enumerate(haut):
        s += noeud(xs_h[i], yh, t, sth.get(i, "cel,text=otNavy"))
    for j, t in enumerate(bas):
        s += noeud(xs_b[j], 0, t, stb.get(j, "cel,text=otNavy"))
    for (i, j) in liens:
        s += fleche([(xs_h[i], yh - 0.2), (xs_b[j], 0.2)], stl.get((i, j), ARM))
    if noms[0]:
        x0 = min(xs_h + xs_b) - 0.45
        s += noeud(x0, yh, noms[0], LG, "east")
        s += noeud(x0, 0, noms[1], LG, "east")
    return s


def moitie(n):
    return n // 2


def g_moitie(n):
    k = 0
    while n:
        n, k = moitie(n), k + 1
    return k


# ================================================================ quiz 1 : logique et modes de raisonnement
def a1_corrige():
    _reset()
    POINTS["a1"] = ("exists", "forall", ">="), ("forall", "exists", "<")
    xs, w, h = (1.1, 3.4, 5.7), 2.0, 0.6
    haut = ["$\\exists m \\in \\mathbb{R}$", "$\\forall x \\in \\mathbb{R}$", "$f(x) \\ge m$"]
    bas = ["$\\forall m \\in \\mathbb{R}$", "$\\exists x \\in \\mathbb{R}$", "$f(x) < m$"]
    mots = ["échange", "échange", "on nie"]
    s = ""
    for x, t1, t2, m in zip(xs, haut, bas, mots):
        s += boite(x, 1.7, w, h, t1, "cel,text=otNavy", "otNavy!6")
        s += boite(x, 0, w, h, t2, CV, FV, VD)
        s += fleche([(x, 1.7 - h / 2 - 0.06), (x, h / 2 + 0.06)], ARV)
        s += noeud(x + 0.12, 0.85, m, LV, "west")
    s += noeud(-0.12, 1.7, "énoncé", LN, "east")
    s += noeud(-0.12, 0, "négation", LV, "east")
    s += legende("on échange $\\forall$ et $\\exists$, dans le même ordre,\\\\puis on nie la propriété : $\\ge$ devient $<$", LV, xc=3.4)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def table_verite(variables, formules):
    """Lignes d'une table de vérité : variables (noms), formules [(titre, fonction des valeurs)]."""
    lignes = [[f"${v}$" for v in variables] + [t for t, _ in formules]]
    vals = []
    for combo in itertools.product([True, False], repeat=len(variables)):
        res = [fn(*combo) for _, fn in formules]
        vals.append((combo, res))
        lignes.append(["V" if c else "F" for c in combo] + ["V" if r else "F" for r in res])
    return lignes, vals


def a2_corrige():
    _reset()
    lignes, vals = table_verite("PQ", [("$P \\Rightarrow Q$", lambda p, q: (not p) or q)])
    POINTS["a2"] = [r[0] for _, r in vals]
    i_faux = 1 + next(k for k, (c, r) in enumerate(vals) if not r[0])
    i_nous = 1 + next(k for k, (c, r) in enumerate(vals) if c == (False, False))
    h = 0.5
    s = grille(lignes, [1.0, 1.0, 1.6], h, verts=[(i_nous, j) for j in range(3)], oranges=[(i_faux, 2)])
    s += noeud(3.75, -(i_faux + 0.5) * h, "$\\leftarrow$ seul cas « faux »", LO, "west")
    s += noeud(3.75, -(i_nous + 0.5) * h, "$\\leftarrow$ notre cas", LV, "west")
    s += legende("$P$ : « $2 > 3$ » est fausse ; $Q$ : « $\\pi = 3$ » est fausse", LN, xc=3.0)
    s += legende("ligne verte : l'implication est vraie", LV, xc=3.0)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    lignes, vals = table_verite("PQR", [("$P$ ou $Q$", lambda p, q, r: p or q),
                                        ("($P$ ou $Q$) $\\Rightarrow R$", lambda p, q, r: (not (p or q)) or r)])
    faux = [k + 1 for k, (c, r) in enumerate(vals) if not r[1]]
    POINTS["a3"] = len(faux)
    s = grille(lignes, [0.7, 0.7, 0.7, 1.5, 2.6], 0.45, verts=[(i, 4) for i in faux])
    s += legende(f"en vert : les ${len(faux)}$ lignes « faux »,\\\\où $R$ est fausse et ($P$ ou $Q$) est vraie", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    lignes = [
        ["énoncé", "raisonnement", "idée clé"],
        ["$\\sqrt{3}$ irrationnel", "par l'absurde", "$p^2 = 3q^2$ : $3$ divise\\\\$p$ et $q$ : absurde"],
        ["$x + y > 2 \\Rightarrow$\\\\$x > 1$ ou $y > 1$", "contraposition", "$x \\le 1$ et $y \\le 1$\\\\$\\Rightarrow x + y \\le 2$"],
        ["$n^2 + n$ pair", "disjonction\\\\de cas", "$n$ pair, ou bien\\\\$n + 1$ pair"],
        ["$f(x) + 2f(-x)$\\\\$= x^2$", "analyse-\\\\synthèse", "candidat $\\dfrac{x^2}{3}$,\\\\puis vérification"],
    ]
    POINTS["a4"] = ["absurde", "contraposition", "cas", "analyse-synthèse"]
    s = grille(lignes, [2.85, 2.7, 3.45], [0.5, 1.0, 1.0, 1.0, 1.3], verts=[(i, 1) for i in range(1, 5)],
               entete_col=True)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def f_a5(x):
    return math.sqrt(max(2 * x + 8, 0))


def a5_corrige():
    cands = [x for x in range(-4, 7) if x * x - 2 * x - 8 == 0]
    sols = [x for x in cands if abs(f_a5(x) - x) < 1e-12]
    POINTS["a5"] = (cands, sols)
    s = repere_q(-4.5, 6, -3, 5.5, 0.62, 0.62, 1, 1, [-4, -2, 0, 2, 4, 6], [-2, 0, 2, 4],
                 vx=[(-2, LO), (4, LV)], vy=[(4, LV)])
    s += courbe(lambda x: x, -3, 5.5, DROITE)
    s += courbe(f_a5, -4, 6, f"{BL},line width=1.3pt", n=400)
    s += seg((-2, 2), (-2, -2), DROITEO)
    s += point(-2, 2, BL, 0.075) + point(-2, -2, OR, 0.075)
    s += seg((4, 4), (4, -3), PROJV) + seg((4, 4), (-4.5, 4), PROJV)
    s += point(4, 4, VD, 0.09)
    s += cles([(f"{BL},line width=1.3pt", "$y = \\sqrt{2x + 8}$"), (DROITE, "$y = x$")])
    s += legende("en vert : la seule intersection, en $x = 4$", LV)
    s += legende("en $x = -2$, la courbe est à $2$ et la droite à $-2$", LO)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : récurrence et ensembles
def u_b1(n):
    u = [2, 5]
    while len(u) <= n:
        u.append(5 * u[-1] - 6 * u[-2])
    return u[n]


def b1_corrige():
    _reset()
    vals = [u_b1(k) for k in range(6)]
    POINTS["b1"] = vals
    pas, w, h = 1.25, 0.95, 0.55
    xs = [k * pas for k in range(6)]
    s = ""
    for k, x in enumerate(xs):
        if k in (0, 1):
            s += boite(x, 0, w, h, f"$u_{k}$", "cel,text=otNavy", "otNavy!12")
        elif k == 4:
            s += boite(x, 0, w, h, f"$u_{k}$", CV, FV, VD)
        else:
            s += boite(x, 0, w, h, f"$u_{k}$", "cel,text=otNavy")
        s += noeud(x, -0.42, f"${vals[k]}$", LG, "north")
    s += fleche([(xs[3], h / 2 + 0.04), (xs[3], 0.62), (xs[4] - 0.14, 0.62), (xs[4] - 0.14, h / 2 + 0.04)], ARV)
    s += fleche([(xs[2], h / 2 + 0.04), (xs[2], 1.05), (xs[4] + 0.14, 1.05), (xs[4] + 0.14, h / 2 + 0.04)], ARV)
    s += noeud((xs[2] + xs[4]) / 2, 1.12, "$u_4 = 5u_3 - 6u_2$", LV, "south")
    s += noeud((xs[0] + xs[1]) / 2, 0.42, "initialisation", LN, "south")
    s += legende("chaque terme utilise les deux précédents :\\\\récurrence double, initialisée en $u_0$ et $u_1$", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    ns = range(5)
    vals = [10 ** n + 1 for n in ns]
    restes = [v % 9 for v in vals]
    POINTS["b2"] = (vals, restes)
    lignes = [["$n$"] + [f"${n}$" for n in ns],
              ["$10^n + 1$"] + [f"${mil(v)}$" for v in vals],
              ["reste par $9$"] + [f"${r}$" for r in restes]]
    s = grille(lignes, [2.3, 0.8, 0.8, 0.95, 1.2, 1.4], 0.5, oranges=[(2, j) for j in range(1, 6)],
               entete_col=True)
    s += legende("le reste vaut toujours $2$ : $P(n)$ n'est vraie à aucun rang", LO)
    s += legende("l'hérédité est juste : $10^{n+1} + 1 = 10(10^n + 1) - 9$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def u_b3(n):
    u = [1]
    while len(u) <= n:
        u.append(sum(u))
    return u[n]


def b3_corrige():
    _reset()
    vals = [u_b3(k) for k in range(8)]
    POINTS["b3"] = vals
    lignes = [["$n$"] + [f"${k}$" for k in range(8)], ["$u_n$"] + [f"${v}$" for v in vals]]
    s = grille(lignes, [1.0] + [0.75] * 8, 0.5, verts=[(1, 8)], oranges=[(1, 1)], entete_col=True)
    s += legende("$u_7 = u_0 + u_1 + \\dots + u_6$\\\\$= 1 + 1 + 2 + 4 + 8 + 16 + 32 = 64$", LV)
    s += legende("$u_0 = 1$ ne suit pas la formule $2^{n-1}$, valable dès $n = 1$", LO)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


E_B4 = set(range(1, 9))
A_B4 = {1, 2, 4, 6}
B_B4 = {2, 3, 6, 7}


def b4_corrige():
    _reset()
    POINTS["b4"] = (sorted(A_B4 & B_B4), sorted(A_B4 - B_B4), sorted(E_B4 - (A_B4 | B_B4)), sorted((E_B4 - A_B4) & B_B4))
    ca, cb, r = (2.6, 2.1), (4.4, 2.1), 1.6
    s = rect(0, 0, 7.0, 4.2, "white", "otInk!70", 0.8)
    s += (f"\\begin{{scope}}\\clip ({f(ca[0])},{f(ca[1])}) circle ({r});"
          f"\\fill[otGreen!16] ({f(cb[0])},{f(cb[1])}) circle ({r});\\end{{scope}}\n")
    for c in (ca, cb):
        s += f"\\draw[{BL},line width=1.1pt] ({f(c[0])},{f(c[1])}) circle ({r});\n"
        n = 48
        pts = [(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
        CTX["segs"] += list(zip(pts, pts[1:]))
    pos = {1: (1.75, 2.6), 4: (1.75, 1.55), 2: (3.5, 2.6), 6: (3.5, 1.55), 3: (5.25, 2.6), 7: (5.25, 1.55),
           5: (0.5, 0.45), 8: (6.5, 0.45)}
    for e, (x, y) in pos.items():
        st = CV if e in A_B4 & B_B4 else "cel,text=otNavy"
        s += noeud(x, y, f"${e}$", st)
    s += noeud(1.0, 3.6, "$A$", LN)
    s += noeud(6.0, 3.6, "$B$", LN)
    s += noeud(0.02, 4.28, "$E$", LN, "south west")
    s += legende("$A \\cap B = \\{2, 6\\}$ (en vert), $A \\setminus B = \\{1, 4\\}$", LV)
    s += legende("$\\overline{A} \\cap B = \\{3, 7\\}$, $\\overline{A \\cup B} = \\{5, 8\\}$", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


E_B5 = [0, 1, 2]
F_B5 = ["p", "q", "r", "s"]


def b5_corrige():
    _reset()
    couples = [(x, y) for x in E_B5 for y in F_B5]
    POINTS["b5"] = (len(couples), 2 ** len(couples))
    lignes = [["$x \\backslash y$"] + [f"${y}$" for y in F_B5]]
    for x in E_B5:
        lignes.append([f"${x}$"] + [f"$({x}, {y})$" for y in F_B5])
    s = grille(lignes, [1.0] + [1.25] * 4, 0.5, verts=[(1, j) for j in range(1, 5)], entete_col=True)
    s += legende(f"$3 \\times 4 = {len(couples)}$ couples ; en vert : $\\{{0\\}} \\times F$", LV)
    s += legende(f"$\\mathcal{{P}}(E \\times F)$ compte $2^{{12}} = {mil(2 ** len(couples))}$ éléments", LV)
    s += legende("$(p, 0)$ n'est pas dans le tableau, car $p \\notin E$", LO)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : applications et relations
def f_c1(x):
    return x * x - 2 * x


def c1_corrige():
    xs = [-1 + 3 * k / 3000 for k in range(3001)]
    ys = [f_c1(x) for x in xs]
    POINTS["c1"] = (min(ys), max(ys))
    s = repere_q(-2, 3.5, -2, 4.2, 0.9, 0.75, 1, 1, [-1, 1, 2], [-1, 3], vx=[(-1, LN), (2, LN)],
                 vy=[(-1, LV), (3, LV)])
    a, b = 1 - math.sqrt(5.2), 1 + math.sqrt(5.2)
    s += courbe(f_c1, a, b, f"{BL},line width=0.9pt")
    s += courbe(f_c1, -1, 2, f"{VD},line width=2pt")
    s += f"\\draw[{BL},line width=2.4pt] ({f(X(-1))},0) -- ({f(X(2))},0);\n"
    CTX["segs"].append(((X(-1), 0), (X(2), 0)))
    s += f"\\draw[{VD},line width=2.4pt] (0,{f(Y(-1))}) -- (0,{f(Y(3))});\n"
    CTX["segs"].append(((0, Y(-1)), (0, Y(3))))
    s += seg((-1, 3), (-2, 3), PROJV) + seg((1, -1), (-2, -1), PROJV)
    s += seg((-1, 3), (-1, -2), POINTILLE) + seg((2, 0), (2, -2), POINTILLE)
    s += point(-1, 3, VD, 0.08) + point(1, -1, VD, 0.08) + point(2, 0, VD, 0.08)
    s += legende("en bleu : l'intervalle de départ $[-1\\,;2]$", LN)
    s += legende("en vert : son image $[-1\\,;3]$, du minimum $f(1) = -1$\\\\au maximum $f(-1) = 3$", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    _reset()
    depart = list(range(-2, 3))
    arrivee = list(range(-3, 6))
    images = {n: 2 * n + 1 for n in depart}
    sans = [v for v in arrivee if v not in images.values()]
    POINTS["c2"] = (images, sans)
    xs_h = [0.75 + 1.5 * i for i in range(len(depart))]
    xs_b = [0.85 * j for j in range(len(arrivee))]
    liens = [(i, arrivee.index(images[n])) for i, n in enumerate(depart)]
    stb = {j: f"cel,text={OR}" for j, v in enumerate(arrivee) if v in sans}
    s = sagittal([f"${n}$" for n in depart], [f"${v}$" for v in arrivee], liens, xs_h, xs_b,
                 stb=stb, stl={l: AR for l in liens}, noms=("$n$", "$2n + 1$"))
    s += legende("en orange : les entiers pairs, sans antécédent", LO, xc=3.4)
    s += legende("jamais deux flèches vers le même point : injective", LV, xc=3.4)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    E = range(1, 21)
    classes = [[b for b in E if (b - k) % 6 == 0] for k in range(1, 7)]
    POINTS["c3"] = classes
    haut = max(len(c) for c in classes)
    lignes = [[f"$\\mathrm{{cl}}({k})$" for k in range(1, 7)]]
    for i in range(haut):
        lignes.append([f"${c[i]}$" if i < len(c) else "" for c in classes])
    s = grille(lignes, [1.05] * 6, 0.5, verts=[(i, 1) for i in range(1, haut + 1)])
    s += legende("$\\mathrm{cl}(2) = \\{2, 8, 14, 20\\}$ : $4$ éléments", LV)
    s += legende("les $6$ classes forment une partition de $E$", LN)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def f_c4(x):
    return (2 * x + 1) / (x - 1)


def c4(cor):
    POINTS["c4"] = (f_c4(2), (5 + 1) / (5 - 2))
    vx = [(2, LV)] if cor else []
    vy = [(5, LO)] if cor else []
    lx = [-4, -2, 0, 2, 4, 6]
    ly = [-2, 0, 2, 4, 5, 6] if cor else [-2, 0, 2, 4, 6]
    s = repere_q(-4, 6, -3, 7, 0.62, 0.5, 1, 1, lx, ly, vx=vx, vy=vy)
    s += seg((1, -3), (1, 7), POINTILLE) + seg((-4, 2), (6, 2), POINTILLE)
    s += noeud(X(1), Y(7) + 0.12, "$x = 1$", LG, "south")
    s += noeud(X(6) + 0.12, Y(2), "$y = 2$", LG, "west")
    s += courbe(f_c4, -4, 0.99, f"{BL},line width=1.3pt", n=600)
    s += courbe(f_c4, 1.01, 6, f"{BL},line width=1.3pt", n=600)
    if cor:
        s += seg((-4, 5), (6, 5), DROITEO)
        s += seg((2, 5), (2, -3), PROJV)
        s += point(2, 5, VD, 0.09)
        s += legende("la droite $y = 5$ coupe la courbe une seule fois, en $x = 2$", LO)
        s += legende("$f^{-1}(5) = \\dfrac{5 + 1}{5 - 2} = 2$ ; la droite $y = 2$ ne la coupe jamais", LV)
    return fig(s)


FIGURES["c4_enonce"] = c4(False)
FIGURES["c4_corrige"] = c4(True)


def c5_corrige():
    _reset()
    chaines = [[1, 2, 4, 8], [3, 6, 12, 24]]
    POINTS["c5"] = chaines
    w, h, dy = 0.8, 0.5, 1.15
    s = ""
    for xc, ch in zip((0.0, 2.6), chaines):
        for k, v in enumerate(ch):
            vert = xc > 0 and v in (3, 24)
            s += boite(xc, k * dy, w, h, f"${v}$", CV if vert else "cel,text=otNavy", FV if vert else "white",
                       VD if vert else BL)
            if k:
                s += fleche([(xc, (k - 1) * dy + h / 2 + 0.04), (xc, k * dy - h / 2 - 0.04)], AR)
                s += noeud(xc - 0.12, (k - 0.5) * dy, "$\\times 2$", LG, "east")
    xd = 2.6 + w / 2
    s += fleche([(xd + 0.04, 0), (xd + 0.55, 0), (xd + 0.55, 3 * dy), (xd + 0.06, 3 * dy)], ARV)
    s += noeud(xd + 0.67, 1.5 * dy, "$\\times 2^3$", LV, "west")
    s += legende("$24 = 2^3 \\times 3$ : $3\\,\\mathcal{R}\\,24$", LV, xc=1.6)
    s += legende("aucun lien entre les deux chaînes : $1$ et $3$\\\\ne sont pas comparables, l'ordre est partiel", LO, xc=1.6)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : la moitié entière
def ex_enonce():
    _reset()
    chaine = [11]
    while chaine[-1]:
        chaine.append(moitie(chaine[-1]))
    POINTS["ex"] = (chaine, g_moitie(11))
    pas, w, h = 1.35, 0.7, 0.55
    s = ""
    for k, v in enumerate(chaine):
        s += boite(k * pas, 0, w, h, f"${v}$", "cel,text=otNavy", "otNavy!6")
        if k:
            xa, xb = (k - 1) * pas + w / 2 + 0.08, k * pas - w / 2 - 0.08
            s += fleche([(xa, 0), (xb, 0)], AR)
            s += noeud((xa + xb) / 2, 0.08, "$f$", LN, "south")
            s += noeud((xa + xb) / 2, -0.1, f"${k}$", LG, "north")
    s += legende(f"$g(11) = {g_moitie(11)}$ : quatre flèches jusqu'à $0$", LN)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()

PAS_X = 0.72


def x1_corrige():
    _reset()
    ns, ps = list(range(10)), list(range(5))
    ant3 = [n for n in ns if moitie(n) == 3]
    POINTS["x1"] = ant3
    xs_h = [n * PAS_X for n in ns]
    xs_b = [(2 * p + 0.5) * PAS_X for p in ps]
    liens = [(n, moitie(n)) for n in ns]
    sth = {n: CV for n in ant3}
    stb = {3: CV}
    stl = {(n, 3): ARV for n in ant3}
    s = sagittal([f"${n}$" for n in ns], [f"${p}$" for p in ps], liens, xs_h, xs_b, sth=sth, stb=stb, stl=stl,
                 noms=("$n$", "$f(n)$"))
    s += legende("$f^{-1}(\\{3\\}) = \\{6, 7\\}$ : les deux flèches qui arrivent en $3$", LV, xc=3.2)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    ns, ps = list(range(10)), list(range(5))
    POINTS["x2"] = all(moitie(2 * p) == p for p in range(1000))
    xs_h = [n * PAS_X for n in ns]
    xs_b = [(2 * p + 0.5) * PAS_X for p in ps]
    liens = [(n, moitie(n)) for n in ns]
    stl = {(n, moitie(n)): (ARV if n % 2 == 0 else AR) for n in ns}
    sth = {n: (CV if n % 2 == 0 else "cel,text=otNavy") for n in ns}
    s = sagittal([f"${n}$" for n in ns], [f"${p}$" for p in ps], liens, xs_h, xs_b, sth=sth, stl=stl,
                 noms=("$n$", "$f(n)$"))
    s += legende("en vert : $f(2p) = p$, chaque entier $p$ est atteint", LV, xc=3.2)
    s += legende("en bleu : $f(2p + 1) = p$ aussi, $f$ n'est pas injective", LN, xc=3.2)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    pre = [n for n in range(200) if moitie(n) <= 9]
    POINTS["x3"] = len(pre)
    ps = range(10)
    lignes = [["$p$"] + [f"${p}$" for p in ps],
              ["$2p$"] + [f"${2 * p}$" for p in ps],
              ["$2p + 1$"] + [f"${2 * p + 1}$" for p in ps]]
    s = grille(lignes, [1.3] + [0.62] * 10, 0.5, verts=[(i, j) for i in (1, 2) for j in range(1, 11)],
               entete_col=True)
    s += legende("$10$ valeurs de $p$, $2$ antécédents chacune :\\\\$10 \\times 2 = 20$ éléments", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    lignes = [
        ["propriété", "écriture avec des quantificateurs"],
        ["$f$ injective", "$\\forall (n, m) \\in \\mathbb{N}^2,\\ f(n) = f(m) \\Rightarrow n = m$"],
        ["$f$ non injective", "$\\exists (n, m) \\in \\mathbb{N}^2,\\ f(n) = f(m)$ et $n \\ne m$"],
        ["$f$ surjective", "$\\forall p \\in \\mathbb{N},\\ \\exists n \\in \\mathbb{N},\\ f(n) = p$"],
        ["$f$ non surjective", "$\\exists p \\in \\mathbb{N},\\ \\forall n \\in \\mathbb{N},\\ f(n) \\ne p$"],
    ]
    POINTS["x4"] = True
    s = grille(lignes, [3.1, 5.9], 0.55, verts=[(2, 1), (4, 1)], entete_col=True)
    s += legende("négation : on échange $\\forall$ et $\\exists$ ;\\\\« $P \\Rightarrow Q$ » devient « $P$ et non $Q$ »", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    _reset()
    cl9 = [m for m in range(1000) if moitie(m) == moitie(9)]
    POINTS["x5"] = cl9
    w, gap, h = 1.2, 0.14, 0.6
    s = ""
    for p in range(6):
        x0 = p * (w + gap)
        vert = p == moitie(9)
        coul, fond = (VD, FV) if vert else (BL, "otNavy!6")
        s += f"\\filldraw[fill={fond},draw={coul},line width={1.2 if vert else 0.8}pt,rounded corners=5pt] ({f(x0)},0) rectangle ({f(x0 + w)},{h});\n"
        CTX["segs"] += [((x0, 0), (x0 + w, 0)), ((x0, h), (x0 + w, h)), ((x0, 0), (x0, h)), ((x0 + w, 0), (x0 + w, h))]
        st = CV if vert else "cel,text=otNavy"
        s += noeud(x0 + 0.33, h / 2, f"${2 * p}$", st) + noeud(x0 + w - 0.33, h / 2, f"${2 * p + 1}$", st)
        s += noeud(x0 + w / 2, -0.1, f"$f = {p}$", LV if vert else LG, "north")
    s += noeud(6 * (w + gap) + 0.05, h / 2, "$\\dots$", LN, "west")
    s += legende("classes de $\\mathcal{R}$ : les paires $\\{2p, 2p + 1\\}$ ;\\\\$\\mathrm{cl}(9) = \\{8, 9\\}$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    n1 = 13
    m = moitie(n1)
    POINTS["x6"] = (n1, m, g_moitie(n1), g_moitie(m))
    pas, w, h = 0.58, 0.5, 0.5
    s = ""
    for k in range(1, n1 + 1):
        x = (k - 1) * pas
        if k in (m, n1):
            s += boite(x, 0, w, h, f"${k}$", CV, FV, VD)
        else:
            s += boite(x, 0, w, h, f"${k}$", "cel,text=otNavy", "otNavy!10")
    xm, xn = (m - 1) * pas, (n1 - 1) * pas
    s += fleche([(xm, h / 2 + 0.04), (xm, 1.0), (xn, 1.0), (xn, h / 2 + 0.06)], ARV)
    s += noeud((xm + xn) / 2, 1.08, "$P(6) \\Rightarrow P(13)$", LV, "south")
    s += noeud((n1 - 2) * pas / 2, -0.36, "hypothèse : $P(1), \\dots, P(12)$", LN, "north")
    s += legende(f"$m = f(13) = 6$ et $g(13) = 1 + g(6) = {g_moitie(n1)}$", LV)
    s += legende("$2^2 \\le 6 < 2^3$ donne $2^3 \\le 13 < 2^4$", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    _reset()
    par_g = {}
    for n in range(1, 1100):
        par_g.setdefault(g_moitie(n), []).append(n)
    POINTS["x7"] = min(par_g[10])
    lignes = [["$g(n)$", "entiers $n$", "nombre"]]
    for k in (1, 2, 3, 4):
        e = par_g[k]
        lignes.append([f"${k}$", f"${e[0]}$" if len(e) == 1 else (f"${e[0]}, {e[1]}$" if len(e) == 2 else f"${e[0]}$ à ${e[-1]}$"), f"${len(e)}$"])
    lignes.append(["$\\vdots$", "$\\vdots$", "$\\vdots$"])
    for k in (9, 10):
        e = par_g[k]
        lignes.append([f"${k}$", f"${mil(e[0])}$ à ${mil(e[-1])}$", f"${len(e)}$"])
    s = grille(lignes, [1.3, 3.0, 1.85], [0.5, 0.48, 0.48, 0.48, 0.48, 0.62, 0.48, 0.48],
               verts=[(7, 0), (7, 1), (7, 2)])
    s += legende("$g(n) = 10 \\iff 2^9 \\le n < 2^{10}$ :\\\\le plus petit est $2^9 = 512$", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("$f$ non injective :\\\\un contre-exemple", "$f(6) = f(7)$\\\\et $6 \\ne 7$", True, "vrai"),
    ("surjective : $2p$\\\\antécédent de $p$", "$f(2p) = p$", True, "vrai"),
    ("$\\mathcal{R}$ relation d'ordre", "$6\\,\\mathcal{R}\\,7$ et $7\\,\\mathcal{R}\\,6$ :\\\\pas antisymétrique", False, "faux"),
    ("classes : partition\\\\de $\\mathbb{N}$", "les paires\\\\$\\{2p, 2p + 1\\}$", True, "vrai"),
    ("récurrence simple\\\\suffisante", "il faut $P(m)$, $m \\approx \\dfrac{n}{2}$ :\\\\récurrence forte", False, "faux"),
]
POINTS["x8"] = [ok for _, _, ok, _ in X8]
FIGURES["x8_corrige"] = fig(verdicts(X8, [3.55, 3.85, 1.45], [0.5, 1.0, 1.0, 1.0, 1.0, 1.25]))
