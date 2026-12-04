# -*- coding: utf-8 -*-
r"""Figures du quiz « Automatismes : calcul, proportions, géométrie et données » (mathématiques Seconde, notion 569).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Bandes de fractions, tableau des puissances de 10, étapes d'une équation, carré découpé de (x + 6)², chaîne des
coefficients multiplicateurs, tableau de conversion des aires, triangles rectangles à l'échelle, configuration de
Thalès à l'échelle, courbes dans un repère quadrillé (graduations dans les marges, jamais sur un trait), urne,
moyenne pondérée, série rangée avec ses rangs, tableaux de verdicts. Toutes les valeurs sont calculées ici (relues
par verif_quiz.py via POINTS). Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ; aucun texte sur
un trait.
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
from fractions import Fraction

POINTILLE = "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt"
PROJV = f"{VD},line width=0.8pt,dash pattern=on 3pt off 2pt"
DROITEO = f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt"
AR = f"{BL},line width=0.8pt,{FLECHE}"
ARV = f"{VD},line width=0.9pt,{FLECHE}"
LG = "legG"
LN = "leg,text=otNavy"
TRI = f"{BL},line width=1.1pt"


def mil(n):
    """Entier écrit avec des espaces fines entre les milliers (pour TeX)."""
    s = str(int(n))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    g.insert(0, s)
    return "\\,".join(g)


def dec(v):
    s = f"{float(v):.6f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def boite(xc, yc, w, h, t, st="cel", fond="white", bord=BL):
    s = rect(xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2, fond, bord, 0.8)
    s += noeud(xc, yc, t, st, garder=False)
    return s


def angle_droit(P0, u, v, coul, d=0.24):
    """Petit carré d'angle droit au sommet P0, côtés selon les vecteurs unitaires u et v."""
    a = (P0[0] + d * u[0], P0[1] + d * u[1])
    b = (a[0] + d * v[0], a[1] + d * v[1])
    c = (P0[0] + d * v[0], P0[1] + d * v[1])
    return f"\\draw[{coul},line width=0.8pt] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])}) -- ({f(c[0])},{f(c[1])});\n"


def pastille(x, y, coul, r=0.07):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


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


# ================================================================ quiz 1 : calcul, équations, pourcentages
def bande(x0, y0, n, L, fonds, h=0.42, sous=1):
    w = L / n
    s = ""
    for i, fond in enumerate(fonds):
        if fond:
            s += f"\\fill[{fond}] ({f(x0 + i * w)},{f(y0)}) rectangle ({f(x0 + (i + 1) * w)},{f(y0 + h)});\n"
    for i in range(n * sous):
        if sous > 1 and i % sous:
            x = x0 + i * w / sous
            s += f"\\draw[otMuted!70,line width=0.3pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 + h)});\n"
    for i in range(1, n):
        s += f"\\draw[{BL},line width=0.5pt] ({f(x0 + i * w)},{f(y0)}) -- ({f(x0 + i * w)},{f(y0 + h)});\n"
    s += f"\\draw[{BL},line width=0.7pt] ({f(x0)},{f(y0)}) rectangle ({f(x0 + L)},{f(y0 + h)});\n"
    CTX["segs"] += [((x0, y0), (x0 + L, y0)), ((x0, y0 + h), (x0 + L, y0 + h))]
    return s


def a1_corrige():
    _reset()
    s1 = Fraction(5, 8) + Fraction(1, 6)
    POINTS["a1"] = s1
    L, C1, C2 = 5.6, "otNavy!18", "otNavy!45"
    s = bande(0, 2.0, 8, L, [C1] * 5 + [None] * 3, sous=3)
    s += noeud(L + 0.25, 2.21, "$\\dfrac{5}{8} = \\dfrac{15}{24}$", LN, "west")
    s += bande(0, 1.0, 6, L, [C2] + [None] * 5, sous=4)
    s += noeud(L + 0.25, 1.21, "$\\dfrac{1}{6} = \\dfrac{4}{24}$", LN, "west")
    s += bande(0, 0.0, 24, L, [C1] * 15 + [C2] * 4 + [None] * 5)
    w = L / 24
    s += f"\\draw[{VD},line width=1.6pt] (0,-0.04) rectangle ({f(19 * w)},0.46);\n"
    s += noeud(L + 0.25, 0.21, "$\\dfrac{19}{24}$", LV, "west")
    s += legende("$\\dfrac{15}{24} + \\dfrac{4}{24} = \\dfrac{19}{24}$ : $24$ parts égales dans chaque bande", LV, xc=3.4)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    POINTS["a2"] = (Fraction(35, 100000), Fraction(35, 10), -4)
    w = 0.95
    tete = [f"$10^{{{-k}}}$" if k else "$10^{0}$" for k in range(6)]
    chiffres = ["$0{,}$", "$0$", "$0$", "$0$", "$3{,}$", "$5$"]
    s = tableau(0, 0, [w] * 6, 0.55, [tete, chiffres], styles={(1, 0): TM, (1, 4): CV}, fonds={(1, 4): FV})
    for k in range(1, 5):
        s += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({f(k * w)},0.06) to[bend left=70] ({f((k + 1) * w)},0.06);\n"
    s += noeud(3 * w, 0.5, "la virgule avance de $4$ rangs", LV, "south")
    CTX["boites"].append((0, -1.1, 6 * w, 0))
    s += legende("$0{,}000\\,35 = 3{,}5 \\times 10^{-4}$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    sol = Fraction(14, 4)
    POINTS["a3"] = sol
    lignes = [["équation", "on fait"],
              ["$7x - 4 = 3x + 10$", "départ"],
              ["$4x - 4 = 10$", "$-3x$ de chaque côté"],
              ["$4x = 14$", "$+4$ de chaque côté"],
              ["$x = 3{,}5$", "$\\div 4$ de chaque côté"]]
    s = grille(lignes, [3.0, 4.0], 0.52, verts=[(4, 0), (4, 1)], muets=[(1, 1)])
    s += legende("contrôle : $7 \\times 3{,}5 - 4 = 20{,}5$ et $3 \\times 3{,}5 + 10 = 20{,}5$", LG)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    a, b = 3.0, 1.5
    zones = [((0, b), (a, a + b), "otNavy!8", "$x^2$", LN), ((a, b), (a + b, a + b), "otGreen!18", "$6x$", LV),
             ((0, 0), (a, b), "otGreen!18", "$6x$", LV), ((a, 0), (a + b, b), "otNavy!18", "$36$", LN)]
    s = ""
    for (p, q, fond, t, st) in zones:
        s += rect(p[0], p[1], q[0], q[1], fond, BL, 0.8)
        s += noeud((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, t, st, garder=False)
    s += noeud(a / 2, a + b + 0.1, "$x$", LN, "south")
    s += noeud(a + b / 2, a + b + 0.1, "$6$", LN, "south")
    s += noeud(-0.1, b + a / 2, "$x$", LN, "east")
    s += noeud(-0.1, b / 2, "$6$", LN, "east")
    s += legende("$(x + 6)^2 = x^2 + 6x + 6x + 36 = x^2 + 12x + 36$", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    _reset()
    p0 = Fraction(140)
    p1 = p0 * Fraction(115, 100)
    p2 = p1 * Fraction(85, 100)
    POINTS["a5"] = (p1, p2, Fraction(115, 100) * Fraction(85, 100))
    xs, w = [0.95, 4.2, 7.45], 1.8
    s = boite(xs[0], 0, w, 0.62, f"${mil(p0)}$ €")
    s += boite(xs[1], 0, w, 0.62, f"${mil(p1)}$ €")
    s += boite(xs[2], 0, w, 0.62, f"${dec(p2)}$ €", CV, FV, VD)
    for (xa, xb, t) in ((xs[0], xs[1], "$\\times 1{,}15$"), (xs[1], xs[2], "$\\times 0{,}85$")):
        s += trait((xa + w / 2 + 0.08, 0), (xb - w / 2 - 0.08, 0), AR)
        s += noeud((xa + xb) / 2, 0.1, t, LN, "south")
    s += (f"\\draw[{VD},line width=0.9pt,-{{Stealth[length=2mm]}}] ({f(xs[0])},-0.4) to[bend right=22] "
          f"({f(xs[2])},-0.4);\n")
    s += noeud((xs[0] + xs[2]) / 2, -1.25, "$\\times 0{,}977\\,5$ : baisse globale de $2{,}25\\,\\%$", LV, "north")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : unités et géométrie
def b1_corrige():
    _reset()
    v = Fraction(37, 10) * 10000
    POINTS["b1"] = v
    W, h = 1.5, 0.55
    s = f"\\fill[otNavy!8] (0,{f(-h)}) rectangle ({f(3 * W)},0);\n"
    for k, u in enumerate(("m", "dm", "cm")):
        s += noeud((k + 0.5) * W, -h / 2, f"$\\mathrm{{{u}^2}}$", TN, garder=False)
    chiffres = [None, ("$3{,}$", "cel"), ("$7$", "cel"), ("$0$", CV), ("$0$", CV), ("$0$", CV)]
    for k, c in enumerate(chiffres):
        if c and c[1] == CV:
            s += f"\\fill[{FV}] ({f(k * W / 2)},{f(-2 * h)}) rectangle ({f((k + 1) * W / 2)},{f(-h)});\n"
        if c:
            s += noeud((k + 0.5) * W / 2, -1.5 * h, c[0], c[1], garder=False)
    for k in range(7):
        x = k * W / 2
        st = "otMuted,line width=0.5pt" if k % 2 == 0 else "otMuted!70,line width=0.35pt,dash pattern=on 2pt off 1.5pt"
        y_haut = 0 if k % 2 == 0 else -h
        s += f"\\draw[{st}] ({f(x)},{f(y_haut)}) -- ({f(x)},{f(-2 * h)});\n"
    for y in (0, -h, -2 * h):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(y)}) -- ({f(3 * W)},{f(y)});\n"
    CTX["segs"] += [((0, 0), (3 * W, 0)), ((0, -2 * h), (3 * W, -2 * h))]
    s += legende(f"$3{{,}}7\\ \\mathrm{{m^2}} = {mil(v)}\\ \\mathrm{{cm^2}}$ ($\\times 10\\,000$)", LV)
    s += legende("deux colonnes par unité d'aire : $\\times 100$ à chaque rang", LG)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    a, b, c = 7, 24, 25
    POINTS["b2"] = (a * a + b * b, c * c)
    k = 0.2
    R, P1, P2 = (0.0, 0.0), (0.0, a * k), (b * k, 0.0)
    s = trait(R, P1, TRI) + trait(R, P2, TRI) + trait(P1, P2, TRI)
    s += angle_droit(R, (1, 0), (0, 1), VD)
    s += noeud(-0.12, a * k / 2, "$7$ cm", LN, "east")
    s += noeud(b * k / 2, -0.12, "$24$ cm", LN, "north")
    s += noeud(2.5, 0.9, "$25$ cm", LN, "south west")
    s += legende("$7^2 + 24^2 = 49 + 576 = 625 = 25^2$ : triangle rectangle", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    v = Fraction(252000, 3600)
    POINTS["b3"] = v
    s = boite(1.1, 0, 2.2, 0.62, "$252$ km/h")
    s += boite(5.4, 0, 2.2, 0.62, f"${dec(v)}$ m/s", CV, FV, VD)
    s += trait((2.3, 0), (4.2, 0), AR)
    s += noeud(3.25, 0.1, "$\\div 3{,}6$", LN, "south")
    s += legende("$252$ km en $1$ h, c'est $252\\,000$ m en $3\\,600$ s", LG)
    s += legende(f"$252\\,000 \\div 3\\,600 = {dec(v)}$ m chaque seconde", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    vols = [(Fraction(1) * 2 ** 2 * 5, True), (Fraction(1, 3) * 3 ** 2 * 4, True), (Fraction(4, 3) * 3 ** 3, True),
            (Fraction(1, 3) * 6 ** 2 * 5, False)]
    POINTS["b4"] = vols

    def vol(v, pi):
        return f"${dec(v)}\\pi$" if pi else f"${dec(v)}$"
    lignes = [["solide", "formule", "calcul", "volume"],
              ["cylindre", "$\\pi r^2 h$", "$\\pi \\times 2^2 \\times 5$", vol(*vols[0])],
              ["cône", "$\\dfrac{1}{3}\\pi r^2 h$", "$\\dfrac{1}{3} \\times \\pi \\times 3^2 \\times 4$", vol(*vols[1])],
              ["boule", "$\\dfrac{4}{3}\\pi r^3$", "$\\dfrac{4}{3} \\times \\pi \\times 3^3$", vol(*vols[2])],
              ["pyramide", "$\\dfrac{1}{3}\\mathcal{B} h$", "$\\dfrac{1}{3} \\times 6^2 \\times 5$", vol(*vols[3])]]
    s = grille(lignes, [1.8, 1.6, 3.3, 1.5], [0.5, 0.6, 0.85, 0.85, 0.85], verts=[(i, 3) for i in range(1, 5)],
               entete_col=True)
    s += legende("volumes en $\\mathrm{cm^3}$ ; cône et pyramide : facteur $\\dfrac{1}{3}$", LG)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

AD5, AB5, BC5 = 4, 10, 15
K5 = 0.4
B_5 = (0.0, 0.0)
C_5 = (BC5 * K5, 0.0)
A_5 = (1.6, math.sqrt((AB5 * K5) ** 2 - 1.6 ** 2))
R5 = Fraction(AD5, AB5)
D_5 = (A_5[0] + float(R5) * (B_5[0] - A_5[0]), A_5[1] + float(R5) * (B_5[1] - A_5[1]))
E_5 = (A_5[0] + float(R5) * (C_5[0] - A_5[0]), A_5[1] + float(R5) * (C_5[1] - A_5[1]))


def b5(cor):
    _reset()
    DE = R5 * BC5
    POINTS["b5"] = (R5, DE, Fraction(3) / R5)
    s = trait(A_5, B_5, TRI) + trait(B_5, C_5, TRI) + trait(C_5, A_5, TRI)
    s += trait(D_5, E_5, f"{VD},line width=1.8pt" if cor else TRI)
    for P0 in (A_5, B_5, C_5, D_5, E_5):
        s += pastille(*P0, BL, 0.05)
    s += noeud(A_5[0], A_5[1] + 0.1, "$A$", LN, "south")
    s += noeud(B_5[0] - 0.08, B_5[1] - 0.08, "$B$", LN, "north east")
    s += noeud(C_5[0] + 0.08, C_5[1] - 0.08, "$C$", LN, "north west")
    s += noeud(D_5[0] - 0.18, D_5[1] + 0.1, "$D$", LN, "east")
    s += noeud(E_5[0] + 0.18, E_5[1] + 0.12, "$E$", LN, "west")
    if cor:
        s += noeud((D_5[0] + E_5[0]) / 2, D_5[1] - 0.1, f"$DE = {dec(DE)}$", LV, "north")
    s += legende("$AD = 4$ cm, $AB = 10$ cm, $BC = 15$ cm et $(DE) \\parallel (BC)$", LN)
    if cor:
        s += legende(f"$\\dfrac{{AD}}{{AB}} = \\dfrac{{4}}{{10}} = 0{{,}}4$ ; $DE = 0{{,}}4 \\times 15 = {dec(DE)}$ cm", LV)
    return fig(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================ quiz 3 : graphiques, données, réflexes
def f_c1(x):
    return 2 * x * x - 5


def c1_corrige():
    POINTS["c1"] = (-3, f_c1(-3))
    s = repere_q(-3.8, 3.8, -6, 16, 0.8, 0.25, 1, 5, range(-3, 4), range(-5, 16, 5),
                 vx=[(-3, LV)])
    xm = math.sqrt((16 + 5) / 2)
    s += courbe(f_c1, -xm, xm, f"{BL},line width=1.3pt")
    s += seg((-3, 13), (-3, 0), PROJV) + seg((-3, 13), (0, 13), PROJV)
    s += point(-3, 13, VD, 0.08)
    s += noeud(X(-3.8) - 0.1, Y(13), "$13$", LV, "east")
    s += noeud(X(-3) - 0.12, Y(13) - 0.05, "$M$", LV, "north east")
    s += legende("$f(-3) = 2 \\times 9 - 5 = 13$ : $M(-3\\,;13)$ est sur la courbe", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    _reset()
    urne = [("rouge", 4, "otRed!70"), ("bleue", 6, "otNavy!55"), ("blanche", 2, "white")]
    total = sum(n for _, n, _c in urne)
    POINTS["c2"] = (Fraction(4, total), Fraction(4, total - 4))
    r, pas = 0.24, 0.62
    s, x = "", 0.3
    for nom, n, coul in urne:
        x0 = x
        for _ in range(n):
            s += f"\\filldraw[fill={coul},draw=otInk!70,line width=0.6pt] ({f(x)},0) circle ({r});\n"
            x += pas
        s += noeud((x0 + x - pas) / 2, -0.36, f"${n}$ {nom}s", LN, "north")
        x += 0.25
    CTX["segs"].append(((0, -0.3), (x, -0.3)))
    CTX["boites"].append((0, -0.3, x, 0.3))
    s += legende(f"$P(\\text{{rouge}}) = \\dfrac{{4}}{{{total}}} = \\dfrac{{1}}{{3}}$ : on divise par les ${total}$ boules", LV)
    s += legende("$\\dfrac{4}{8}$ compare les rouges aux autres boules :\\\\ce n'est pas une probabilité", LO)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    notes = [(14, 3), (8, 2), (11, 1)]
    sp, sc = sum(n * c for n, c in notes), sum(c for _, c in notes)
    POINTS["c3"] = Fraction(sp, sc)
    lignes = [["note", "coefficient", "produit"]] + [[f"${n}$", f"${c}$", f"${n * c}$"] for n, c in notes]
    lignes.append(["total", f"${sc}$", f"${sp}$"])
    s = grille(lignes, [1.6, 2.2, 1.7], 0.5, verts=[(4, 1), (4, 2)], entete_col=False)
    s += legende(f"moyenne $= \\dfrac{{{sp}}}{{{sc}}} = {dec(Fraction(sp, sc))}$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def f_c4(x):
    return -(x - 1) ** 2 + 6


def c4(cor):
    ant = [x for x in range(-2, 5) if f_c4(x) == 2]
    POINTS["c4"] = ant
    vx = [(v, LV) for v in ant] if cor else []
    s = repere_q(-2.5, 4.5, -3.5, 7, 0.85, 0.5, 1, 1, range(-2, 5), range(-3, 8), vx=vx,
                 vy=[(2, LO)] if cor else [])
    s += courbe(f_c4, -2.5, 4.5, f"{BL},line width=1.3pt")
    if cor:
        s += seg((-2.5, 2), (4.5, 2), DROITEO)
        for v in ant:
            s += seg((v, 2), (v, 0), PROJV)
            s += point(v, 2, VD, 0.085)
        s += legende("en orange : la droite d'équation $y = 2$", LO)
        s += legende("antécédents de $2$ : $-1$ et $3$", LV)
    return fig(s)


FIGURES["c4_enonce"] = c4(False)
FIGURES["c4_corrige"] = c4(True)

C5 = [
    ("$\\dfrac{3}{5} + \\dfrac{1}{2} = \\dfrac{4}{7}$", "$\\dfrac{6}{10} + \\dfrac{5}{10} = \\dfrac{11}{10}$", False, "faux"),
    ("$(x - 7)^2$\\\\$= x^2 - 14x + 49$", "double produit :\\\\$2 \\times 7 \\times x = 14x$", True, "vrai"),
    ("$2{,}1$ h $= 2$ h $6$ min", "$0{,}1 \\times 60 = 6$ min", True, "vrai"),
    ("$250\\ \\mathrm{cm^3} = 0{,}25$ L", "$1$ L $= 1\\,000\\ \\mathrm{cm^3}$", True, "vrai"),
    ("deux hausses\\\\de $10\\,\\%$ : $+20\\,\\%$", "$1{,}1^2 = 1{,}21$ :\\\\hausse de $21\\,\\%$", False, "faux"),
]
POINTS["c5"] = [ok for _, _, ok, _ in C5]
FIGURES["c5_corrige"] = fig(verdicts(C5, [3.3, 3.5, 1.45], [0.5, 0.95, 0.95, 0.6, 0.6, 0.95]))


# ================================================================ épreuve : la course solidaire
AB_X, BC_X = 400, 750
AC_X = math.isqrt(AB_X ** 2 + BC_X ** 2)
KX = 0.006
B_X, A_X, C_X = (0.0, 0.0), (0.0, AB_X * KX), (BC_X * KX, 0.0)
POINTS["ex"] = (AB_X, BC_X, AC_X, AB_X + BC_X + AC_X)


def parcours(cote_ac=None, tour=False):
    coul = VD if tour else BL
    s = trait(A_X, B_X, f"{coul},line width=1.2pt") + trait(B_X, C_X, f"{coul},line width=1.2pt")
    s += trait(C_X, A_X, f"{VD},line width=1.8pt" if cote_ac or tour else f"{BL},line width=1.2pt")
    s += angle_droit(B_X, (1, 0), (0, 1), VD if cote_ac else BL)
    for P0 in (A_X, B_X, C_X):
        s += pastille(*P0, BL, 0.05)
    s += noeud(A_X[0] - 0.08, A_X[1] + 0.05, "$A$", LN, "south east")
    s += noeud(B_X[0] - 0.08, B_X[1] - 0.05, "$B$", LN, "north east")
    s += noeud(C_X[0] + 0.08, C_X[1] - 0.05, "$C$", LN, "north west")
    s += noeud(-0.24, A_X[1] / 2, f"${AB_X}$ m", LN, "east")
    s += noeud(C_X[0] / 2, -0.24, f"${BC_X}$ m", LN, "north")
    if cote_ac:
        s += noeud(C_X[0] / 2 + 0.15, A_X[1] / 2 + 0.25, f"${AC_X}$ m", LV, "south west")
    if tour:
        for P, Q in ((A_X, B_X), (B_X, C_X), (C_X, A_X)):
            mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
            ux, uy = Q[0] - P[0], Q[1] - P[1]
            n = math.hypot(ux, uy)
            ux, uy = ux / n, uy / n
            s += (f"\\draw[{VD},line width=1pt,-{{Stealth[length=3mm,width=2.4mm]}}] "
                  f"({f(mx - 0.05 * ux)},{f(my - 0.05 * uy)}) -- ({f(mx + 0.05 * ux)},{f(my + 0.05 * uy)});\n")
    return s


FIGURES["ex_enonce"] = fig(parcours())


def x1_corrige():
    _reset()
    s = parcours(cote_ac=True)
    s += legende(f"$AC^2 = 400^2 + 750^2 = {mil(AC_X ** 2)}$, donc $AC = {AC_X}$ m", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    s = parcours(cote_ac=True, tour=True)
    per = AB_X + BC_X + AC_X
    s += legende(f"un tour : ${AB_X} + {BC_X} + {AC_X} = {mil(per)}$ m $= {per // 1000}$ km", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    t = Fraction(72, 60)
    v = Fraction(6 * 2) / t
    POINTS["x3"] = (t, v)
    k = 0.11
    s = rect(0, 0, 60 * k, 0.55, "otNavy!12", BL, 0.8)
    s += rect(60 * k, 0, 72 * k, 0.55, FV, VD, 0.8)
    s += noeud(30 * k, 0.275, "$60$ min", "cel", garder=False)
    s += noeud(66 * k, 0.275, "$12$ min", CV, garder=False)
    s += noeud(30 * k, -0.1, "$1$ h", LN, "north")
    s += noeud(66 * k, -0.1, "$0{,}2$ h", LV, "north")
    s += legende("$12$ min $= \\dfrac{12}{60}$ h $= 0{,}2$ h, donc $1$ h $12$ min $= 1{,}2$ h", LV)
    s += legende(f"$v = \\dfrac{{12\\ \\text{{km}}}}{{1{{,}}2\\ \\text{{h}}}} = {dec(v)}$ km/h", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    n0, n1, sec, droit = 300, 360, 144, 8
    tx = Fraction(n1 - n0, n0)
    POINTS["x4"] = (tx, Fraction(sec, n1), droit * Fraction(75, 100), n1 * (1 + tx))
    lignes = [["grandeur", "calcul", "valeur"],
              ["évolution\\\\2025 $\\to$ 2026", "$\\dfrac{360 - 300}{300} = 0{,}2$", "$+20\\,\\%$"],
              ["part des Secondes", "$\\dfrac{144}{360} = 0{,}4$", "$40\\,\\%$"],
              ["droit d'un élève", "$8 \\times 0{,}75$", "$6$ €"],
              ["inscrits en 2027", "$360 \\times 1{,}2$", "$432$"]]
    s = grille(lignes, [3.4, 2.9, 1.4], [0.5, 0.9, 0.85, 0.52, 0.52], verts=[(i, 2) for i in range(1, 5)],
               entete_col=True)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

PROFIL = [(0, 30), (0.5, 50), (1, 40), (1.5, 20), (2, 30)]


def alt(x):
    for (xa, ya), (xb, yb) in zip(PROFIL, PROFIL[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / (xb - xa)
    raise ValueError(x)


def x5(cor):
    ant = []
    for (xa, ya), (xb, yb) in zip(PROFIL, PROFIL[1:]):
        if min(ya, yb) <= 40 <= max(ya, yb) and ya != yb:
            xx = xa + (40 - ya) * (xb - xa) / (yb - ya)
            if xx not in ant:
                ant.append(xx)
    POINTS["x5"] = ant
    vx = [(v, LV) for v in ant] if cor else []
    s = repere_q(0, 2, 0, 60, 3.0, 0.07, 0.25, 10, [k / 4 for k in range(9)], range(0, 61, 10), vx=vx,
                 vy=[(40, LO)] if cor else [])
    s += "\\draw[" + BL + ",line width=1.4pt] " + " -- ".join(f"({f(X(x))},{f(Y(y))})" for x, y in PROFIL) + ";\n"
    for p, q in zip(PROFIL, PROFIL[1:]):
        CTX["segs"].append((P(*p), P(*q)))
    s += noeud(X(2), Y(0) - 0.55, "distance (km)", LG, "north east")
    s += noeud(0.12, Y(60) + 0.3, "altitude (m)", LG, "south west")
    if cor:
        s += seg((0, 40), (2, 40), DROITEO)
        for v in ant:
            s += seg((v, 40), (v, 0), PROJV)
            s += point(v, 40, VD, 0.085)
        s += legende("altitude $40$ m à $0{,}25$ km et à $1$ km du départ", LV)
    return fig(s)


FIGURES["x5_enonce"] = x5(False)
FIGURES["x5_corrige"] = x5(True)

TEMPS = [14, 9, 23, 12, 8, 17, 11, 19, 12, 15]


def x6_corrige():
    _reset()
    r = sorted(TEMPS)
    n = len(r)
    i1, i3 = math.ceil(n / 4), math.ceil(3 * n / 4)
    q1, q3 = r[i1 - 1], r[i3 - 1]
    POINTS["x6"] = (r, q1, q3, Fraction(r[4] + r[5], 2))
    w, h = 0.7, 0.6
    s = ""
    for i, v in enumerate(r, start=1):
        vert = i in (i1, i3)
        s += rect((i - 1) * w, 0, i * w, h, FV if vert else "white", VD if vert else BL, 0.8)
        s += noeud((i - 0.5) * w, h / 2, f"${v}$", CV if vert else "cel", garder=False)
        s += noeud((i - 0.5) * w, -0.08, f"${i}$", TM, "north", garder=False)
    s += noeud((i1 - 0.5) * w, h + 0.08, "$Q_1$", LV, "south")
    s += noeud((i3 - 0.5) * w, h + 0.08, "$Q_3$", LV, "south")
    s += trait((5 * w, h + 0.05), (5 * w, h + 0.5), "otMuted,line width=0.6pt")
    s += noeud(5 * w, h + 0.55, "médiane $13$", LG, "south")
    CTX["boites"].append((0, -0.5, n * w, h + 0.5))
    s += legende("rangs : $10 \\times 0{,}25 = 2{,}5 \\to 3$ ; $10 \\times 0{,}75 = 7{,}5 \\to 8$", LG)
    s += legende(f"$Q_3 - Q_1 = {q3} - {q1} = {q3 - q1}$ min", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    _reset()
    n = Fraction(2600 - 400, 5)
    POINTS["x7"] = n
    etapes = ["somme reversée : $5n + 400$", "$5n + 400 = 2\\,600$", "$5n = 2\\,200$", f"$n = {dec(n)}$"]
    fleches = ["mise en équation", "$-400$ de chaque côté", "$\\div 5$ de chaque côté"]
    larg, h, gap = 4.8, 0.6, 0.55
    s, y = "", 0.0
    for i, t in enumerate(etapes):
        der = i == len(etapes) - 1
        s += boite(larg / 2, y - h / 2, larg, h, t, CV if der else "cel", FV if der else "white", VD)
        if not der:
            s += trait((larg / 2, y - h - 0.05), (larg / 2, y - h - gap + 0.05), AR)
            s += noeud(larg / 2 + 0.2, y - h - gap / 2, fleches[i], LN, "west")
        y -= h + gap
    s += legende("contrôle : $5 \\times 440 + 400 = 2\\,200 + 400 = 2\\,600$", LV, xc=larg / 2 + 0.9)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("hausse puis baisse\\\\de $20\\,\\%$ : $360$", "$360 \\times 1{,}2 \\times 0{,}8$\\\\$= 345{,}6$", False, "faux"),
    ("$10$ km/h, moins\\\\de $3$ m/s", "$10 \\div 3{,}6 \\approx 2{,}8$", True, "vrai"),
    ("médiane $12$ min", "$\\dfrac{12 + 14}{2} = 13$ min", False, "faux"),
    ("$[AC]$ hypoténuse", "côté opposé\\\\à l'angle droit", True, "vrai"),
    ("$1$ h $12$ min $= 1{,}2$ h", "$12$ min $= 0{,}2$ h", True, "vrai"),
]
POINTS["x8"] = [ok for _, _, ok, _ in X8]
FIGURES["x8_corrige"] = fig(verdicts(X8, [3.4, 3.3, 1.45], [0.5, 0.95, 0.95, 0.85, 0.95, 0.6]))
