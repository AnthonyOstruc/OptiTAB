# -*- coding: utf-8 -*-
r"""Figures du quiz « Utiliser l'information chiffrée et statistique descriptive » (mathématiques Seconde, notion 174).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Barres de proportion et aires proportionnelles aux effectifs, chaînes d'évolutions (cases reliées par des flèches
« × CM », arcs pour le coefficient global et la réciproque), droites graduées, diagrammes en bâtons, histogrammes,
polygone des fréquences cumulées (dans un repère quadrillé), tableaux croisés, mosaïque. Toutes les valeurs sont
calculées ici et exportées dans POINTS (contrôlées par verif_quiz.py). Énoncés sans vert ni réponse ; corrigés
complétés en vert foncé ; étiquettes placées là où elles ne touchent ni un trait ni une autre étiquette.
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



# ================================================================ outils propres aux statistiques
TN = "cel,text=otNavy"
FN = "otNavy!6"
FV = "otGreen!24"
FO = "otOrange!20"
FG = "otNavy!16"
FL_N = f"{BL},line width=0.9pt,-{{Stealth[length=2mm]}}"
FL_V = f"{VD},line width=1.1pt,-{{Stealth[length=2mm]}}"
AXE = "otInk!75,line width=0.6pt"


def rect(x0, y0, x1, y1, fond, bord="otMuted", ep=0.6):
    CTX["segs"] += [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    return (f"\\fill[{fond}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
            f"\\draw[{bord},line width={ep}pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n")


def trait(p, q, st):
    CTX["segs"].append((p, q))
    return f"\\draw[{st}] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"


def chaine(vals, hauts, bas=None, gap=2.1, caps=None, fleches=None, st_h=None, st_b=None, st_v=None):
    """Cases de valeurs reliées par des flèches ; hauts / bas : textes au-dessus / au-dessous de chaque flèche."""
    s, xs, ws, x = "", [], [], 0.0
    for i, t in enumerate(vals):
        w = _largeur(t)[0] + 0.3
        xs.append(x + w / 2)
        ws.append(w)
        s += rect(x, -0.31, x + w, 0.31, FN)
        s += noeud(x + w / 2, 0, t, (st_v or {}).get(i, TN))
        x += w + gap
    for i in range(len(vals) - 1):
        a, b = xs[i] + ws[i] / 2 + 0.12, xs[i + 1] - ws[i + 1] / 2 - 0.12
        s += trait((a, 0), (b, 0), (fleches or [FL_N] * 9)[i])
        s += noeud((a + b) / 2, 0.08, hauts[i], (st_h or [LV] * 9)[i], "south")
        if bas:
            s += noeud((a + b) / 2, -0.08, bas[i], (st_b or [LB] * 9)[i], "north")
    if caps:
        for xc, c in zip(xs, caps):
            s += noeud(xc, -0.4, c, "legG", "north")
    return s, xs, ws


def arc(xa, xb, y, h, t, st_fl, st_t):
    """Arc de (xa ; y) à (xb ; y) qui monte (h > 0) ou descend (h < 0), texte à son sommet."""
    pts = []
    for k in range(21):
        u = k / 20
        bx = xa + (xb - xa) * (3 * u * u - 2 * u ** 3)
        by = y + h * 3 * u * (1 - u)
        pts.append((bx, by))
    CTX["segs"] += list(zip(pts, pts[1:]))
    s = f"\\draw[{st_fl}] ({f(xa)},{f(y)}) .. controls ({f(xa)},{f(y + h)}) and ({f(xb)},{f(y + h)}) .. ({f(xb)},{f(y)});\n"
    som = y + 0.75 * h
    s += noeud((xa + xb) / 2, som + (0.08 if h > 0 else -0.08), t, st_t, "south" if h > 0 else "north")
    return s


def tableau_croise(lignes, larg, h, verts=(), oranges=()):
    styles, fonds = {}, {}
    for (i, j) in verts:
        styles[(i, j)] = CV
        fonds[(i, j)] = "otGreen!16"
    for (i, j) in oranges:
        styles[(i, j)] = f"cel,text={OR}"
        fonds[(i, j)] = "otOrange!12"
    for i in range(1, len(lignes)):
        styles.setdefault((i, 0), TN)
        fonds.setdefault((i, 0), "otNavy!8")
    return tableau(0, 0, larg, h, lignes, styles, fonds)


def axe_x(x0, x1, y=0.0, titre=None):
    s = trait((x0, y), (x1, y), AXE + ",-{Stealth[length=1.6mm]}")
    if titre:
        s += noeud(x1 + 0.1, y, titre, "legG", "west")
    return s


def axe_y(y0, y1, x=0.0, titre=None):
    s = trait((x, y0), (x, y1), AXE + ",-{Stealth[length=1.6mm]}")
    if titre:
        s += noeud(x + 0.12, y1, titre, "legG", "north west")
    return s


def grad_x(x, t, y=0.0, st="legG"):
    s = trait((x, y - 0.07), (x, y + 0.07), AXE)
    return s + noeud(x, y - 0.1, t, st, "north")


def grad_y(y, t, x=0.0, st="legG"):
    s = trait((x - 0.07, y), (x + 0.07, y), AXE)
    return s + noeud(x - 0.12, y, t, st, "east")


# ================================================================ quiz 1
POINTS["a1"] = {"n": 0.18 * 350, "reste": 350 - 0.18 * 350}


def a1_corrige():
    _reset()
    L, h = 7.0, 0.7
    g = L * 0.18
    s = rect(g, 0, L, h, FN) + rect(0, 0, g, h, FV, VD, 0.8)
    s += noeud((g + L) / 2, h / 2, "autres : $287$ ($82\\,\\%$)", TN)
    s += noeud(0, h + 0.1, "tennis : $63$ adhérents ($18\\,\\%$)", LV, "south west")
    s += trait((0, -0.3), (L, -0.3), f"{BL},line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}")
    s += noeud(L / 2, -0.4, "$350$ adhérents ($100\\,\\%$)", LB, "north")
    s += legende("$0{,}18 \\times 350 = 63$ ; contrôle : $\\dfrac{63}{350} = 0{,}18$")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
POINTS["a2"] = {"t": (75 - 60) / 60, "faux": (75 - 60) / 75}


def a2_corrige():
    _reset()
    s, xs, ws = chaine(["$60$ €", "$75$ €"], ["$\\times 1{,}25$"], ["$+15$ €"], gap=3.0, caps=["départ", "arrivée"],
                       fleches=[FL_V])
    s += legende("$t = \\dfrac{15}{60} = 0{,}25$, soit $+25\\,\\%$ :\\\\on divise par la valeur de départ, pas par $75$")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()
POINTS["a3"] = {"p": 0.35 * 0.6}


def a3_figure(corrige):
    _reset()
    L, H = 7.0, 3.0
    u, hn = L * 0.6, H * 0.35
    s = rect(u, 0, L, H, FN) + rect(0, hn, u, H, FN)
    if corrige:
        s += rect(0, 0, u, hn, FV, VD, 0.9)
        s += noeud(u / 2, hn / 2, "de nuit à l'usine :\\\\$21\\,\\%$ de l'entreprise", CV)
    else:
        s += rect(0, 0, u, hn, FG)
        s += noeud(u / 2, hn / 2, "de nuit : $35\\,\\%$ de l'usine", TN)
    s += noeud(u / 2, (hn + H) / 2, "usine :\\\\$60\\,\\%$ des salariés", TN)
    s += noeud((u + L) / 2, H / 2, "autres\\\\services :\\\\$40\\,\\%$", TN)
    if corrige:
        s += legende("$35\\,\\%$ de $60\\,\\%$ : $0{,}35 \\times 0{,}6 = 0{,}21$")
    else:
        s += legende("le grand rectangle représente tous les salariés", "legG")
    return fig(s)


FIGURES["a3_enonce"] = a3_figure(False)
FIGURES["a3_corrige"] = a3_figure(True)

A4 = [(0.2, "$-80\\,\\%$"), (0.92, "$-8\\,\\%$"), (1.08, "$+8\\,\\%$"), (1.8, "$+80\\,\\%$")]
POINTS["a4"] = {t: round(1 + float(t.strip("$").replace("\\,\\%", "").replace("+", "")) / 100, 4) for _, t in A4}


def a4_corrige():
    _reset()
    k = 3.6
    s = axe_x(-0.2, 2.05 * k, 0, "$CM$")
    s += grad_x(0, "$0$") + grad_x(k, "$1$")
    for v, t in A4:
        x = v * k
        s += f"\\fill[{VD}] ({f(x)},0) circle (0.07);\n"
        CTX["boites"].append((x - 0.07, -0.07, x + 0.07, 0.07))
        anc = "south east" if v == 0.92 else ("south west" if v == 1.08 else "south")
        dx = 0.06 if v == 0.92 else (-0.06 if v == 1.08 else 0)
        s += noeud(x + dx, 0.14, f"{t}\\\\${nb(v)[1:-1]}$", LV, anc)
    s += noeud(k / 2, -0.62, "baisses : $CM < 1$", LB, "north")
    s += noeud(1.5 * k, -0.62, "hausses : $CM > 1$", LB, "north")
    s += legende("$CM = 1 + t$ : $1 - 0{,}08 = 0{,}92$ ; $1 + 0{,}8 = 1{,}8$")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()
POINTS["a5"] = {"cm": 1.04 * 1.06, "retour": 1 / (1.04 * 1.06)}


def a5_corrige():
    _reset()
    s, xs, ws = chaine(["$L_0$", "$L_1$", "$L_2$"], ["$\\times 1{,}04$", "$\\times 1{,}06$"], ["$+4\\,\\%$", "$+6\\,\\%$"],
                       gap=2.3, st_h=[LB, LB])
    s += arc(xs[0], xs[2], 0.31, 1.1, "$\\times 1{,}1024$ : $+10{,}24\\,\\%$", FL_V, LV)
    s += arc(xs[2], xs[0], -0.31, -1.1, "$\\times \\dfrac{1}{1{,}1024} \\approx 0{,}907$ : $-9{,}3\\,\\%$", FL_V, LV)
    s += legende("$L_0$ : loyer de départ ; $L_2$ : loyer après les deux hausses", "legG")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
POINTS["b1"] = {"moy": 2 * 7.5 + 4}


def b1_corrige():
    _reset()
    k = 0.6
    yh = 1.3
    s = axe_x(-0.2, 10.6 * k, yh) + axe_x(-0.2, 10.6 * k, 0)
    s += noeud(10.6 * k + 0.12, yh, "km", "legG", "west") + noeud(10.6 * k + 0.12, 0, "€", "legG", "west")
    for d in (0, 5, 7.5, 10):
        x = d * k
        vert = d == 7.5
        st = LV if vert else "legG"
        s += trait((x, 0.12), (x, yh - 0.12), (TRAITV if vert else PROJ))
        s += trait((x, yh - 0.07), (x, yh + 0.07), AXE) + noeud(x, yh + 0.1, nb(d), st, "south")
        s += trait((x, -0.07), (x, 0.07), AXE) + noeud(x, -0.1, nb(2 * d + 4), st, "north")
    s += noeud(-0.35, yh, "distance", "legG", "east") + noeud(-0.35, 0, "prix", "legG", "east")
    s += legende("prix $= 2 \\times$ distance $+ 4$, donc\\\\moyenne : $2 \\times 7{,}5 + 4 = 19$ €")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
B2 = [480, 520, 550, 600, 1850]
POINTS["b2"] = {"moy": sum(B2) / 5, "med": sorted(B2)[2], "dessous": sum(v < sum(B2) / 5 for v in B2)}


def b2_corrige():
    _reset()
    k, o = 0.0045, 300
    X_ = lambda v: (v - o) * k
    s = axe_x(0, X_(1960), 0, "€")
    for v in (500, 1000, 1500):
        s += grad_x(X_(v), nb(v).replace("$", "").join("$$") if v < 1000 else f"${v // 1000}\\,{v % 1000:03d}$")
    me, mo = X_(550), X_(800)
    s += trait((me, 0.12), (me, 0.95), f"{VD},line width=1.2pt")
    s += noeud(me + 0.06, 0.98, "médiane\\\\$550$ €", LV, "south east")
    s += trait((mo, 0.12), (mo, 0.95), f"{OR},line width=1.2pt,dash pattern=on 3pt off 2pt")
    s += noeud(mo - 0.06, 0.98, "moyenne\\\\$800$ €", LO, "south west")
    for v in B2:
        coul = OR if v < 800 else BL
        s += f"\\fill[{coul}] ({f(X_(v))},0.28) circle (0.075);\n"
        CTX["boites"].append((X_(v) - 0.08, 0.2, X_(v) + 0.08, 0.36))
    s += noeud(X_(1850), 0.42, "$1\\,850$", LB, "south")
    s += legende("$4$ loyers sur $5$ (en orange) sont sous la moyenne ;\\\\la médiane partage la série en deux")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()

B3 = [(0, 6), (1, 11), (2, 7), (3, 4), (4, 2)]
POINTS["b3"] = {"eff": [n for _, n in B3]}


def b3_figure(corrige):
    _reset()
    kx, ky = 1.1, 0.24
    s = axe_x(0, 6.0 * kx, 0) + axe_y(0, 13 * ky, 0, "effectif")
    for v in (5, 10):
        s += grad_y(v * ky, nb(v))
    for v, n in B3:
        x = (v + 0.6) * kx
        s += trait((x, 0), (x, n * ky), f"{BL},line width=3.2pt")
        s += noeud(x, n * ky + 0.08, nb(n), "leg,text=otNavy", "south")
        s += noeud(x, -0.1, nb(v), "legG", "north")
    s += legende("en abscisse : nombre de livres lus", "legG")
    return fig(s)


FIGURES["b3_enonce"] = b3_figure(False)


def b3_corrige():
    _reset()
    cum, c = [], 0
    for _, n in B3:
        c += n
        cum.append(c)
    rangs, d = [], 1
    for n, cc in zip([n for _, n in B3], cum):
        rangs.append(f"${d}$ à ${cc}$")
        d = cc + 1
    POINTS["b3"]["cum"] = cum
    lignes = [["livres lus"] + [nb(v) for v, _ in B3],
              ["effectif"] + [nb(n) for _, n in B3],
              ["effectif\\\\cumulé"] + [nb(c) for c in cum],
              ["rangs"] + rangs]
    s = tableau_croise(lignes, [1.9] + [1.25] * 5, [0.5, 0.5, 0.84, 0.5], verts=[(i, 3) for i in range(4)])
    s += legende("$\\dfrac{3 \\times 30}{4} = 22{,}5$ : rang $23$, entre $18$ et $24$,\\\\donc $Q_3 = 2$")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()
B4 = [6, 9, 10, 13, 17]
POINTS["b4"] = {"moy": sum(B4) / 5, "ecarts": [v - 11 for v in B4], "var": sum((v - 11) ** 2 for v in B4) / 5}


def b4_corrige():
    _reset()
    k, o = 0.56, 4.6
    X_ = lambda v: (v - o) * k
    s = axe_x(0, X_(18.4), 0)
    for v in B4:
        s += f"\\fill[{BL}] ({f(X_(v))},0) circle (0.075);\n"
        s += noeud(X_(v), -0.12, nb(v), "leg,text=otNavy", "north")
    m = X_(11)
    s += trait((m, -0.1), (m, 2.6), f"{OR},line width=1pt,dash pattern=on 3pt off 2pt")
    s += noeud(m, 2.65, "$\\bar{x} = 11$", LO, "south")
    niveaux = {10: 0.45, 13: 0.9, 9: 1.35, 17: 1.8, 6: 2.25}
    for v in B4:
        y = niveaux[v]
        s += trait((m, y), (X_(v), y), FL_V)
        e = v - 11
        s += noeud(X_(v) + (-0.08 if e < 0 else 0.08), y, nb(e), LV, "east" if e < 0 else "west")
    s += legende("carrés des écarts : $25 + 4 + 1 + 4 + 36 = 70$ ;\\\\$\\sigma = \\sqrt{70 \\div 5} = \\sqrt{14} \\approx 3{,}74$")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()
POINTS["b5"] = {"A": (52 - 1.5, 52 + 1.5), "B": (54 - 6, 54 + 6)}


def b5_corrige():
    _reset()
    k, o = 0.22, 40
    X_ = lambda v: (v - o) * k
    s = axe_x(0, X_(69), 0, "m")
    for v in (40, 50, 60):
        s += grad_x(X_(v), nb(v))
    for nom, mo, sg, y in (("A", 52, 1.5, 1.6), ("B", 54, 6, 0.75)):
        s += trait((X_(mo - sg), y), (X_(mo + sg), y), f"{VD},line width=5pt")
        s += f"\\fill[white] ({f(X_(mo))},{f(y)}) circle (0.09);\n\\draw[{BL},line width=1pt] ({f(X_(mo))},{f(y)}) circle (0.09);\n"
        s += noeud(-0.15, y, nom, TN, "east")
        s += noeud(X_(mo + sg) + 0.15, y, f"$\\sigma = {nb(sg)[1:-1]}$ m", LV, "west")
        s += noeud(X_(mo), y + 0.16, f"$\\bar{{x}} = {mo}$", LB, "south")
    s += legende("barre verte : de $\\bar{x} - \\sigma$ à $\\bar{x} + \\sigma$ ;\\\\A plus regroupé, B plus loin en moyenne")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
C1 = [(0, 2, 10), (2, 4, 25), (4, 6, 15)]
POINTS["c1"] = {"moy": sum((a + b) / 2 * n for a, b, n in C1) / 50, "gauche": sum(a * n for a, b, n in C1) / 50,
                "droite": sum(b * n for a, b, n in C1) / 50}


def c1_figure(corrige):
    _reset()
    kx, ky = 1.15, 0.11
    s = axe_x(0, 6.5 * kx, 0, "kg") + axe_y(0, 28 * ky, 0, "effectif")
    for v in (10, 20):
        s += grad_y(v * ky, nb(v))
    for a, b, n in C1:
        s += rect(a * kx, 0, b * kx, n * ky, "otNavy!14", BL, 0.8)
        s += noeud((a + b) / 2 * kx, n * ky + 0.08, nb(n), "leg,text=otNavy", "south")
        if corrige:
            c = (a + b) / 2
            s += noeud(c * kx, n * ky / 2, f"${n} \\times {nb(c)[1:-1]}$", CV)
    for v in (0, 2, 4, 6):
        s += noeud(v * kx, -0.1, nb(v), "legG", "north")
    if corrige:
        for a, b, n in C1:
            c = (a + b) / 2
            s += f"\\fill[{VD}] ({f(c * kx)},0) circle (0.07);\n"
            s += noeud(c * kx, -0.1, nb(c), LV, "north")
        s += legende("centres $1$, $3$, $5$ : $\\dfrac{10 + 75 + 75}{50} = \\dfrac{160}{50} = 3{,}2$ kg")
    return fig(s)


FIGURES["c1_enonce"] = c1_figure(False)
FIGURES["c1_corrige"] = c1_figure(True)
POINTS["c2"] = {"filles_danse": 0.4 * 150, "freq": 0.4 * 150 / 90}


def c2_corrige():
    _reset()
    k = 0.03
    s = ""
    for nom, tot, y, frac in (("$150$ filles", 150, 1.2, "$\\dfrac{60}{150} = 40\\,\\%$"),
                              ("$90$ danseurs", 90, 0, "$\\dfrac{60}{90} \\approx 66{,}7\\,\\%$")):
        s += rect(60 * k, y - 0.32, tot * k, y + 0.32, FN) + rect(0, y - 0.32, 60 * k, y + 0.32, FV, VD, 0.8)
        s += noeud(30 * k, y, "$60$", CV) + noeud((60 + tot) / 2 * k, y, nb(tot - 60), TN)
        s += noeud(-0.15, y, nom, TN, "east")
        s += noeud(tot * k + 0.15, y, frac, LV, "west")
    s += legende("les mêmes $60$ filles danseuses,\\\\rapportées à deux populations différentes")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

C3 = [(0, 20, 40), (20, 40, 80), (40, 60, 60), (60, 80, 20)]
F3, _c = [(0, 0.0)], 0
for _a, _b, _n in C3:
    _c += _n
    F3.append((_b, _c / 200))
ME3 = 20 + 20 * (0.5 - 0.2) / (0.6 - 0.2)
POINTS["c3"] = {"F": F3, "me": ME3}


def c3_enonce():
    _reset()
    lignes = [["durée (min)"] + [f"$[{a}\\,;{b}[$" for a, b, _ in C3], ["effectif"] + [nb(n) for *_, n in C3]]
    return fig(tableau_croise(lignes, [2.1] + [1.4] * 4, 0.55))


FIGURES["c3_enonce"] = c3_enonce()


def c3_corrige():
    s = repere((0, 88, 0, 1.1), 0.085, 3.4, 20, 0.1, o="auto", ux=(20,), uy=(1,))
    s += hline(0.5, DK, 0, ME3) + seg((ME3, 0.5), (ME3, 0), f"{VD},line width=1.1pt,dash pattern=on 3pt off 2pt")
    for (xa, ya), (xb, yb) in zip(F3, F3[1:]):
        s += seg((xa, ya), (xb, yb), TRAIT)
    for xx, yy in F3:
        s += point(xx, yy, BL)
    s += point(ME3, 0.5, VD, 0.08)
    s += val_y(0.5, LOw) + val_x(ME3, LVw) + val_x(80, "legG" + W)
    s += proj_y(20, 0.2) + val_y(0.2, "legG" + W)
    s += etiq(40, 0.6, "$(40\\,;0{,}6)$", "legG" + W, ["north west", "west"], d=0.12)
    s += legende("$20 + 20 \\times \\dfrac{0{,}5 - 0{,}2}{0{,}6 - 0{,}2} = 35$ min")
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [["Participants", "Course", "Marche", "Total"],
      ["moins de\\\\$18$ ans", "$90$", "$30$", "$120$"],
      ["$18$ ans\\\\ou plus", "$110$", "$170$", "$280$"],
      ["Total", "$200$", "$200$", "$400$"]]
POINTS["c4"] = {"coureurs": 200 / 400, "c_parmi_m": 90 / 120, "m_parmi_c": 90 / 200, "m": 120 / 400}


def c4_enonce():
    _reset()
    return fig(tableau_croise(C4, [2.4, 1.6, 1.6, 1.4], [0.55, 0.84, 0.84, 0.55]))


FIGURES["c4_enonce"] = c4_enonce()


def c4_corrige():
    _reset()
    L, H = 7.0, 3.0
    w1 = L * 120 / 400
    h1, h2 = H * 90 / 120, H * 110 / 280
    s = rect(0, h1, w1, H, FN) + rect(w1, h2, L, H, FN)
    s += rect(0, 0, w1, h1, FV, VD, 0.8) + rect(w1, 0, L, h2, FV, VD, 0.8)
    s += noeud(w1 / 2, h1 / 2, "course\\\\$90$", CV) + noeud(w1 / 2, (h1 + H) / 2, "marche $30$", TN)
    s += noeud((w1 + L) / 2, h2 / 2, "course $110$", CV) + noeud((w1 + L) / 2, (h2 + H) / 2, "marche $170$", TN)
    s += noeud(w1 / 2, -0.1, "moins de $18$ ans\\\\$120$", "legG", "north")
    s += noeud((w1 + L) / 2, -0.1, "$18$ ans ou plus\\\\$280$", "legG", "north")
    s += legende("parmi les moins de $18$ ans : $\\dfrac{90}{120} = 0{,}75$ ;\\\\"
                 "parmi les coureurs : $\\dfrac{90}{90 + 110} = 0{,}45$")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()
POINTS["c5"] = {"cm": 0.8 * 1.2}


def c5_corrige():
    _reset()
    s, xs, ws = chaine(["$100$", "$80$", "$96$"], ["$\\times 0{,}8$", "$\\times 1{,}2$"], ["$-20\\,\\%$", "$+20\\,\\%$"],
                       gap=2.2, st_h=[LB, LB], st_v={2: CV})
    s += arc(xs[0], xs[2], 0.31, 1.1, "$\\times 0{,}96$ : baisse de $4\\,\\%$", FL_V, LV)
    s += legende("$0{,}8 \\times 1{,}2 = 0{,}96 \\ne 1$ : on ne revient pas à $100$")
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : la médiathèque
TAB_M = [["Inscrits\\\\2025", "moins de\\\\$18$ ans", "$18$ ans\\\\ou plus", "Total"],
         ["livres\\\\et films", "$368$", "$276$", "$644$"],
         ["livres\\\\seulement", "$368$", "$828$", "$1\\,196$"],
         ["Total", "$736$", "$1\\,104$", "$1\\,840$"]]
SERIE = [(1, 2), (2, 5), (3, 4), (5, 4), (6, 4), (12, 1)]
TAB_S = [["documents\\\\empruntés"] + [nb(v) for v, _ in SERIE], ["effectif"] + [nb(n) for _, n in SERIE]]
LM, HM = [2.0, 1.8, 1.8, 1.4], [0.84, 0.84, 0.84, 0.55]
POINTS["ex"] = {"tab": [[368, 276, 644], [368, 828, 1196], [736, 1104, 1840]], "serie": SERIE}


def ex_enonce():
    _reset()
    s = tableau_croise(TAB_M, LM, HM)
    s += "\\begin{scope}[yshift=-3.75cm]\n" + tableau_croise(TAB_S, [2.3] + [0.85] * 6, [0.84, 0.55]) + "\\end{scope}\n"
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    _reset()
    s = tableau_croise(TAB_M, LM, HM, verts=[(3, 1), (3, 3)])
    s += legende("$\\dfrac{736}{1\\,840} = 0{,}4$, soit $40\\,\\%$ des inscrits")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()
POINTS["x2"] = {"t": (1840 - 1600) / 1600}


def x2_corrige():
    _reset()
    s, xs, ws = chaine(["$1\\,600$", "$1\\,840$"], ["$\\times 1{,}15$"], ["$+240$"], gap=3.0, caps=["2024", "2025"],
                       fleches=[FL_V])
    s += legende("$t = \\dfrac{240}{1\\,600} = 0{,}15$, soit $+15\\,\\%$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()
POINTS["x3"] = {"f": 368 / 644}


def x3_corrige():
    _reset()
    s = tableau_croise(TAB_M, LM, HM, verts=[(1, 1), (1, 3)])
    s += legende("parmi les $644$ emprunteurs de films : $\\dfrac{368}{644} \\approx 0{,}571$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()
_cum, _c = [], 0
for _v, _n in SERIE:
    _c += _n
    _cum.append(_c)
POINTS["x4"] = {"cum": _cum, "moy": sum(v * n for v, n in SERIE) / 20}


def x4_corrige():
    _reset()
    lignes = [TAB_S[0], TAB_S[1], ["effectif\\\\cumulé"] + [nb(c) for c in _cum],
              ["indicateur", "", "$Q_1$", "Me", "$Q_3$", "", ""]]
    verts = [(i, j) for i in range(4) for j in (2, 3, 4)]
    s = tableau_croise(lignes, [2.3] + [0.85] * 6, [0.84, 0.55, 0.84, 0.55], verts=verts)
    s += legende("rang $5$ : $Q_1 = 2$ ; rangs $10$ et $11$ : $\\mathrm{Me} = 3$ ;\\\\"
                 "rang $15$ : $Q_3 = 5$ ; moyenne $\\dfrac{80}{20} = 4$")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()
POINTS["x5"] = {"carres": [(v - 4) ** 2 for v, _ in SERIE], "somme": sum(n * (v - 4) ** 2 for v, n in SERIE)}


def x5_corrige():
    _reset()
    lignes = [["valeur $x$"] + [nb(v) for v, _ in SERIE] + ["total"],
              ["effectif $n$"] + [nb(n) for _, n in SERIE] + ["$20$"],
              ["$(x - 4)^2$"] + [nb((v - 4) ** 2) for v, _ in SERIE] + [""],
              ["$n(x - 4)^2$"] + [nb(n * (v - 4) ** 2) for v, n in SERIE] + ["$126$"]]
    s = tableau_croise(lignes, [1.9] + [0.8] * 6 + [1.0], 0.55, verts=[(3, 7)])
    s += legende("$\\sigma = \\sqrt{\\dfrac{126}{20}} = \\sqrt{6{,}3} \\approx 2{,}51$")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()
POINTS["x6"] = {"cm": 1.25 * 1.15, "v2023": 1600 / 1.25}


def x6_corrige():
    _reset()
    s, xs, ws = chaine(["$1\\,280$", "$1\\,600$", "$1\\,840$"], ["$\\times 1{,}25$", "$\\times 1{,}15$"],
                       ["$+25\\,\\%$", "$+15\\,\\%$"], gap=1.9, caps=["2023", "2024", "2025"], st_h=[LB, LB])
    s += arc(xs[0], xs[2], 0.31, 1.1, "$\\times 1{,}4375$ : $+43{,}75\\,\\%$", FL_V, LV)
    s += legende("$1{,}25 \\times 1{,}15 = 1{,}4375$ (on multiplie,\\\\on n'additionne pas $25$ et $15$)")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()
SIG = (sum(n * (v - 4) ** 2 for v, n in SERIE) / 20) ** 0.5
POINTS["x7"] = {"a": 4 - 2 * 2.51, "b": 4 + 2 * 2.51, "dedans": sum(n for v, n in SERIE if abs(v - 4) <= 2 * 2.51)}


def x7_corrige():
    _reset()
    k, o, ky = 0.5, -2.2, 0.36
    X_ = lambda v: (v - o) * k
    s = axe_x(0, X_(13.6), 0)
    for v, n in SERIE:
        dedans = abs(v - 4) <= 2 * 2.51
        coul = VD if dedans else OR
        s += trait((X_(v), 0), (X_(v), n * ky), f"{coul},line width=3.2pt")
        s += noeud(X_(v), n * ky + 0.08, nb(n), LV if dedans else LO, "south")
        s += noeud(X_(v), -0.1, nb(v), "legG", "north")
    a, b = X_(4 - 2 * 2.51), X_(4 + 2 * 2.51)
    s += intervalle(a, b, -0.85, "f", "f")
    s += trait((a, -0.66), (a, -0.04), PROJ) + trait((b, -0.66), (b, -0.04), PROJ)
    s += noeud((a + b) / 2, -1.1, "$[\\bar{x} - 2\\sigma\\,;\\bar{x} + 2\\sigma] \\approx [-1{,}02\\,;9{,}02]$", LV, "north")
    s += legende("nombre de documents ; en vert, dans l'intervalle :\\\\$2 + 5 + 4 + 4 + 4 = 19$ inscrits sur $20$, soit $95\\,\\%$")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("baisse de $15\\,\\%$ :\\\\retour à $1\\,600$", "$1\\,840 \\times 0{,}85$\\\\$= 1\\,564$", False, "faux"),
      ("$20\\,\\%$ : moins de\\\\$18$ ans et films", "$0{,}4 \\times 0{,}5 = 0{,}2$\\\\et $368 \\div 1\\,840 = 0{,}2$", True, "vrai"),
      ("$50\\,\\%$ des\\\\emprunteurs\\\\de films ont\\\\moins de $18$ ans", "$368 \\div 644$\\\\$\\approx 57\\,\\%$", False, "faux"),
      ("$12$ remplacé par $6$ :\\\\médiane $3$", "rangs $10$ et $11$\\\\valent encore $3$", True, "vrai"),
      ("$12$ remplacé par $6$ :\\\\moyenne $3{,}7$", "$(80 - 6) \\div 20$\\\\$= 3{,}7$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.8, 3.1, 1.4], [0.6, 0.95, 0.95, 1.85, 0.95, 0.95]))


FIGURES["x8_corrige"] = x8_corrige()
