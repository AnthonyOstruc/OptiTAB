# -*- coding: utf-8 -*-
r"""Figures du quiz « Étudier les variations et les extremums d'une fonction » (mathématiques Seconde, notion 173).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Chaque courbe est tracée point par point à partir de sa fonction, coupée au cadre du quadrillage ; extremums,
valeurs testées par les balayages et longueurs des cordes sont calculés ici et exportés dans POINTS (contrôlés par
verif_quiz.py). Tableaux de variations : images en haut ou en bas de la case, reliées par des flèches.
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



FL_TAB = "otInk!80,line width=0.8pt,-{Stealth[length=2mm]}"
FL_TABV = f"{VD},line width=1.3pt,-{{Stealth[length=2.2mm]}}"
TRIANGLE = f"{OR},line width=1pt"


def tabvar(vals, images, pos, nom="$f(x)$", pas=1.65, c0=1.3, h0=0.62, h1=1.45, verts=(), fond=None):
    """Tableau de variations : ligne des x, puis images en haut (« h ») ou en bas (« b ») de la case, reliées par
    des flèches ; verts = indices des flèches (et de leurs images d'arrivée) à mettre en vert ; fond = (i, j)
    colonne de i à j surlignée."""
    n = len(vals)
    xs = [c0 + 0.6 + i * pas for i in range(n)]
    tot = xs[-1] + 0.6
    trait = "otMuted,line width=0.5pt"
    s = f"\\fill[otNavy!8] (0,0) rectangle ({f(tot)},{f(-h0)});\n"
    if fond is not None:
        i, j = fond
        s += f"\\fill[otGreen!12] ({f(xs[i] - 0.45)},{f(-h0)}) rectangle ({f(xs[j] + 0.45)},{f(-h0 - h1)});\n"
    for y in (0, -h0, -h0 - h1):
        s += f"\\draw[{trait}] (0,{f(y)}) -- ({f(tot)},{f(y)});\n"
    for x in (0, c0, tot):
        s += f"\\draw[{trait}] ({f(x)},0) -- ({f(x)},{f(-h0 - h1)});\n"
    CTX["segs"] += [((0, 0), (tot, 0)), ((0, -h0 - h1), (tot, -h0 - h1))]
    s += noeud(c0 / 2, -h0 / 2, "$x$", "cel,text=otNavy", garder=False)
    s += noeud(c0 / 2, -h0 - h1 / 2, nom, "cel", garder=False)
    ys = [-h0 - 0.3 if p == "h" else -h0 - h1 + 0.3 for p in pos]
    for i, (x, v, t, y) in enumerate(zip(xs, vals, images, ys)):
        s += noeud(x, -h0 / 2, v, "cel,text=otNavy", garder=False)
        st = CV if (i - 1) in verts else "cel"
        s += noeud(x, y, t, st, garder=False)
    for i in range(n - 1):
        (xa, ya), (xb, yb) = (xs[i], ys[i]), (xs[i + 1], ys[i + 1])
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        p, q = (xa + 0.36 * ux, ya + 0.36 * uy), (xb - 0.36 * ux, yb - 0.36 * uy)
        s += f"\\draw[{FL_TABV if i in verts else FL_TAB}] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
    return s


def pente(x0, y0, dx, dy, tdx, tdy):
    """Triangle de pente orange : de (x0 ; y0), dx vers la droite puis dy à la verticale, avec leurs valeurs."""
    s = seg((x0, y0), (x0 + dx, y0), TRIANGLE) + seg((x0 + dx, y0), (x0 + dx, y0 + dy), TRIANGLE)
    s += noeud(X(x0 + dx / 2), Y(y0) + 0.07, tdx, LOw, "south")
    s += noeud(X(x0 + dx) + 0.08, Y(y0 + dy / 2), tdy, LOw, "west")
    return s


# ================================================================ quiz 1
fa1 = lambda x: (x + 4) ** 2 / 25 + 0.5
POINTS["a1"] = {"u": fa1(-1), "v": fa1(3), "croissante": all(fa1(-4 + k / 10) <= fa1(-4 + (k + 1) / 10) for k in range(100))}


def a1_corrige():
    s = repere((-4.5, 6.5, -0.5, 5), 0.65, 0.8, 1, 1)
    s += courbe(fa1, -4, 6, TRAIT)
    s += point(-4, fa1(-4), BL) + point(6, fa1(6), BL)
    for u in (-1, 3):
        s += proj_x(u, fa1(u)) + proj_y(u, fa1(u))
    for u in (-1, 3):
        s += point(u, fa1(u), VD)
    s += val_x(-1, LVw) + val_x(3, LVw)
    s += val_y(fa1(-1), LVw, t="$f(-1)$") + val_y(fa1(3), LVw, t="$f(3)$")
    s += etiq(5, fa1(5), "$\\mathcal{C}_f$", "leg,text=otNavy" + W, ["south east", "east", "north west"], d=0.15)
    s += legende("$-1 < 3$ et $f$ croissante sur $[-4\\,;6]$ :\\\\$f(-1) \\le f(3)$ (l'ordre est conservé)")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

ga2 = lambda x: 7 - 0.5 * x
POINTS["a2"] = {"g2": ga2(2), "g8": ga2(8)}


def a2_corrige():
    s = repere((-1, 11, -1, 8), 0.62, 0.55, 1, 1)
    s += courbe(ga2, -1, 11, TRAIT, n=2)
    for u in (2, 8):
        s += proj_x(u, ga2(u)) + proj_y(u, ga2(u))
    for u in (2, 8):
        s += point(u, ga2(u), VD)
    s += val_x(2, LVw) + val_x(8, LVw) + val_y(6, LVw) + val_y(3, LVw)
    s += legende("$m = -0{,}5 < 0$ : $g$ strictement décroissante\\\\$2 < 8$ mais $g(2) = 6 > g(8) = 3$")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

TAB_A3 = (["$-4$", "$-1$", "$3$", "$6$"], ["$1$", "$5$", "$-3$", "$2$"], "bhbh")
POINTS["a3"] = {"x": [-4, -1, 3, 6], "f": [1, 5, -3, 2]}


def a3(corrige=False):
    _reset()
    s = tabvar(*TAB_A3, verts=(2,) if corrige else (), fond=(2, 3) if corrige else None)
    if corrige:
        s += legende("sur $[3\\,;6]$, $f$ croît de $-3$ à $2$ :\\\\maximum $2$, atteint en $x = 6$", xc=3.5)
    return fig(s)


FIGURES["a3_enonce"] = a3()
FIGURES["a3_corrige"] = a3(True)

NOEUDS_A4 = [(-3, 1), (-1, 4), (2, -2), (4, 3), (5, 2)]


def fa4(x):
    """Courbe lisse qui passe par les nœuds, monotone entre deux nœuds consécutifs (raccord à tangente horizontale)."""
    for (x0, y0), (x1, y1) in zip(NOEUDS_A4, NOEUDS_A4[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * (3 * t * t - 2 * t ** 3)
    raise ValueError(x)


POINTS["a4"] = {"noeuds": NOEUDS_A4, "f0": fa4(0)}


def a4(corrige=False):
    s = repere((-3.5, 5.5, -3.2, 4.5), 0.8, 0.68, 1, 1, ux=(1, 4, 3, 5), uy=(1, 2))
    s += courbe(fa4, -3, 5, TRAIT, n=320)
    s += point(-3, 1, VD if corrige else BL) + point(5, 2, BL)
    s += etiq(4.6, fa4(4.6), "$\\mathcal{C}_f$", "leg,text=otNavy" + W, ["north east", "east", "south east"], d=0.15)
    if corrige:
        for (x, y), pr in zip([(-1, 4), (2, -2), (4, 3), (-3, 1)],
                              [["north", "north east", "north west"], ["south", "south east", "south west"],
                               ["north", "north east", "north west"], ["south east", "south", "east"]]):
            s += point(x, y, VD)
            t = f"$({nb(x)[1:-1]}\\,;{nb(y)[1:-1]})$"
            s += etiq(x, y, t, LVw, pr, d=0.12)
        s += legende("sur $[-3\\,;5]$ : max $4$ en $-1$, min $-2$ en $2$\\\\"
                     "sur $[2\\,;5]$ : max $3$ en $4$ ; sur $[-3\\,;0]$ : min $1$ en $-3$")
    return fig(s)


FIGURES["a4_enonce"] = a4()
FIGURES["a4_corrige"] = a4(True)

ha5 = lambda x: -4 * x + 9
POINTS["a5"] = {"max": (-1, ha5(-1)), "min": (3, ha5(3)), "pente": ha5(1) - ha5(0)}


def a5_corrige():
    s = repere((-1.5, 3.5, -4, 14), 1.3, 0.3, 1, 2, ux=(1,), uy=(2,))
    s += courbe(ha5, -1, 3, TRAIT, n=2)
    s += pente(0, 9, 1, -4, "$+1$", "$-4$")
    s += point(-1, 13, VD) + point(3, -3, VD)
    s += etiq(-1, 13, "$(-1\\,;13)$", LVw, ["north", "north west", "west"], d=0.12)
    s += etiq(3, -3, "$(3\\,;-3)$", LVw, ["south", "south west", "west"], d=0.12)
    s += legende("$m = -4 < 0$ : $h$ décroissante, maximale en $-1$,\\\\minimale en $3$ ; taux d'accroissement $-4$")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
inv = lambda x: 1 / x
POINTS["b1"] = {"u": inv(0.5), "v": inv(2)}


def b1_corrige():
    s = repere((-0.5, 5.5, -0.5, 5.5), 1.1, 0.8, 1, 1)
    s += courbe(inv, 1 / 5.5, 5.5, TRAIT, n=300)
    for u in (0.5, 2):
        s += proj_x(u, inv(u)) + proj_y(u, inv(u))
    for u in (0.5, 2):
        s += point(u, inv(u), VD)
    s += val_x(0.5, LVw) + val_x(2, LVw) + val_y(2, LVw) + val_y(0.5, LVw)
    s += etiq(4.5, inv(4.5), "$y = \\dfrac{1}{x}$", "leg,text=otNavy" + W, ["north", "north east", "north west"], d=0.15)
    s += legende("$0{,}5 < 2$ et $\\dfrac{1}{0{,}5} = 2 > \\dfrac{1}{2} = 0{,}5$ :\\\\l'ordre est inversé")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    s = repere((-3.5, 4.5, -0.5, 4.5), 0.85, 0.8, 1, 1)
    s += courbe(abs, -3, 0, TRAITO, n=2) + courbe(abs, 0, 4, TRAIT, n=2)
    s += point(-3, 3, OR) + point(0, 0, OR) + point(4, 4, BL)
    s += etiq(-3, 3, "$(-3\\,;3)$", LOw, ["north east", "east", "north"], d=0.12)
    s += legende("$-3 < 0$ mais $\\lvert -3 \\rvert = 3 > \\lvert 0 \\rvert = 0$ :\\\\"
                 "décroissante sur $[-3\\,;0]$ (orange), croissante sur $[0\\,;4]$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()

fb3 = lambda x: -x ** 2 + 6 * x - 4
TESTS_B3 = [0 + k * 1.25 for k in range(5)]
POINTS["b3"] = {"tests": TESTS_B3, "images": [fb3(x) for x in TESTS_B3], "renvoie": max(fb3(x) for x in TESTS_B3)}


def b3_corrige():
    s = repere((-0.5, 5.5, -4.5, 5.5), 1.15, 0.5, 1, 1)
    s += courbe(fb3, 0, 5, TRAIT, n=300)
    for x in TESTS_B3[1:4]:
        s += proj_x(x, fb3(x))
    for x in TESTS_B3:
        s += point(x, fb3(x), VD if x == 2.5 else BL, r=0.075 if x == 2.5 else 0.06)
    s += point(3, 5, OR)
    s += etiq(2.5, 4.75, "$4{,}75$", LVw, ["north west", "west", "south east"], d=0.12)
    s += etiq(3, 5, "vrai max $5$", LOw, ["north east", "east", "south east"], d=0.12)
    for x in TESTS_B3[1:4]:
        s += val_x(x, "leg,text=otNavy" + W)
    s += legende("valeurs testées : $0$ ; $1{,}25$ ; $2{,}5$ ; $3{,}75$ ; $5$\\\\"
                 "plus grande image : $4{,}75$ (vrai maximum : $5$, en $3$)")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

gb4 = lambda x: 2 * x ** 2 - 7
POINTS["b4"] = {"gu": gb4(1), "gv": gb4(2.5)}


def b4_corrige():
    s = repere((-0.5, 3.4, -7.5, 11.5), 1.7, 0.27, 0.5, 2, ux=(1,), uy=(2,))
    s += courbe(gb4, 0, 3.4, TRAIT, n=300)
    for u in (1, 2.5):
        s += proj_x(u, gb4(u)) + proj_y(u, gb4(u))
    for u in (1, 2.5):
        s += point(u, gb4(u), VD)
    s += val_x(1, LVw, t="$u$") + val_x(2.5, LVw, t="$v$")
    s += val_y(gb4(1), LVw, t="$g(u)$") + val_y(gb4(2.5), LVw, t="$g(v)$")
    s += legende("$0 \\le u < v$ : $g(v) - g(u) = 2(v - u)(v + u) > 0$,\\\\donc $g(u) < g(v)$")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

B5 = [("$-4 \\le u < v \\le 0$\\\\$\\Rightarrow u^2 > v^2$", "carré décroissant\\\\sur ${]{-\\infty}\\,;0]}$", True, "vrai"),
      ("inverse\\\\décroissante sur\\\\la réunion", "$-1 < 1$ et\\\\$\\tfrac{1}{-1} < \\tfrac{1}{1}$", False, "faux"),
      ("$0 < u < v$\\\\$\\Rightarrow \\tfrac{1}{u} > \\tfrac{1}{v}$", "inverse\\\\décroissante\\\\sur ${]0\\,;+\\infty[}$", True, "vrai"),
      ("$\\lvert -7 \\rvert < \\lvert 2 \\rvert$", "$\\lvert -7 \\rvert = 7 > 2$", False, "faux"),
      ("$x \\ge 3 \\Rightarrow x^2 \\ge 9$", "carré croissant\\\\sur $[0\\,;+\\infty[$", True, "vrai")]
POINTS["b5"] = [ok for *_, ok, _m in B5]


def b5_corrige():
    _reset()
    return fig(verdicts(B5, [3.3, 3.5, 1.5], [0.8, 1.05, 1.4, 1.4, 0.8, 1.05]))


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
Ac1 = lambda x: x * (14 - x)
POINTS["c1"] = {"sommet": (7, Ac1(7))}


def c1_corrige():
    s = repere((-1, 15, -5, 55), 0.5, 0.09, 1, 10, ux=(1,), uy=(10,))
    s += courbe(Ac1, 0, 14, TRAIT, n=300)
    s += proj_x(7, 49) + proj_y(7, 49)
    s += point(0, 0, BL) + point(14, 0, BL) + point(7, 49, VD)
    s += val_x(7, LVw) + val_y(49, LVw)
    s += legende("$(x - 7)^2 \\ge 0$, donc $A(x) \\le 49$ :\\\\aire maximale $49$ cm$^2$ pour $x = 7$")
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

fc2 = lambda x: x ** 2 - 3
POINTS["c2"] = {"cordes": sum(math.hypot(1, fc2(k + 1) - fc2(k)) for k in range(3))}


def c2_corrige():
    s = repere((-0.5, 3.5, -3.5, 6.5), 1.7, 0.5, 0.5, 1, ux=(1,), uy=(1,))
    s += courbe(fc2, 0, 3, TRAIT, n=300)
    for k in range(3):
        s += seg((k, fc2(k)), (k + 1, fc2(k + 1)), TRAITO)
    for k in range(4):
        s += point(k, fc2(k), BL)
    s += cles([(TRAIT, "courbe"), (TRAITO, "segments")])
    s += legende("chaque segment est plus court que son arc :\\\\"
                 "$\\sqrt{2} + \\sqrt{10} + \\sqrt{26} \\approx 9{,}68$, valeur par défaut")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

fc3 = lambda x: 0.5 * x ** 2
POINTS["c3"] = {"cordes": math.hypot(2, fc3(2)) + math.hypot(2, fc3(4) - fc3(2))}


def c3_corrige():
    s = repere((-0.5, 4.5, -0.5, 8.5), 1.45, 0.58, 0.5, 1, ux=(), uy=(1,))
    s += courbe(fc3, 0, 4.1, TRAIT, n=300)
    s += seg((2, 0), (2, 2), PROJ) + seg((2, 2), (4, 2), PROJ) + seg((4, 2), (4, 8), PROJ)
    s += seg((0, 0), (2, 2), TRAITO) + seg((2, 2), (4, 8), TRAITO)
    for p in ((0, 0), (2, 2), (4, 8)):
        s += point(*p, BL)
    s += noeud(X(1), -0.1, "$2$", LOw, "north") + noeud(X(2) + 0.08, Y(1), "$2$", LOw, "west")
    s += noeud(X(3), Y(2) - 0.08, "$2$", LOw, "north") + noeud(X(4) + 0.08, Y(5), "$6$", LOw, "west")
    s += etiq(1, 1, "$\\sqrt{8}$", LVw, ["north west", "west", "north"], d=0.12)
    s += etiq(3, 5, "$\\sqrt{40}$", LVw, ["north west", "west", "north"], d=0.12)
    s += legende("$\\sqrt{2^2 + 2^2} + \\sqrt{2^2 + 6^2} = \\sqrt{8} + \\sqrt{40} \\approx 9{,}2$")
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    lignes = [["fonction", "forme", "extremum"],
              ["$f$", "$3 - (x + 2)^2 \\le 3$", "max $3$ en $-2$"],
              ["$g$", "$(x - 1)^2 - 6 \\ge -6$", "min $-6$ en $1$"],
              ["$h$", "$m = 2 > 0$ : croissante", "max $h(3) = 7$"],
              ["$k$", "$5 + (x - 4)^2 \\ge 5$", "min $5$ en $4$"]]
    styles = {(i, 2): CV for i in range(1, 5)}
    return fig(tableau(0, 0, [1.7, 3.7, 2.8], 0.62, lignes, styles))


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$f(1) < f(4)$ $\\Rightarrow$\\\\croissante sur $[1\\,;4]$", "deux valeurs ne\\\\suffisent pas", False, "faux"),
      ("max de $x^2$ sur $[-2\\,;3]$ :\\\\$9$, atteint en $3$", "$(-2)^2 = 4 < 3^2 = 9$", True, "vrai"),
      ("décroissante sur\\\\$[-1\\,;2]$ et $[2\\,;6]$ :\\\\sur $[-1\\,;6]$", "les intervalles se\\\\touchent en $2$", True, "vrai"),
      ("balayage\\\\toujours exact", "en général, valeur\\\\par défaut", False, "faux"),
      ("max $9$ atteint en $3$ :\\\\$f(9) = 3$", "cela signifie\\\\$f(3) = 9$", False, "faux")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [3.6, 3.4, 1.5], [0.8, 1.05, 1.05, 1.4, 1.05, 1.05]))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : la boîte sans couvercle
Vx = lambda x: x * (16 - 2 * x) * (10 - 2 * x)
Lx = lambda x: 16 - 2 * x
WV = (-0.3, 5.4, -15, 165)
TESTS_X5 = [k / 2 for k in range(11)]
POINTS["ex"] = {"V": {x: Vx(x) for x in (0, 1.5, 2, 2.5, 3, 5)}, "tests": TESTS_X5,
                "m": max(Vx(x) for x in TESTS_X5), "pas03": max(Vx(k * 0.3) for k in range(17))}
EP = 0.42                     # échelle du patron (cm par cm)
CX = 2.4                      # côté des carrés dessinés (cm réels)


def patron(oy, corrige=False):
    """Plaque de 16 cm sur 10 cm, carrés de côté x aux coins (grisés), plis du fond en pointillés, cotes."""
    L, H, c = 16 * EP, 10 * EP, CX * EP
    x0 = 3.2 - L / 2
    bord = "otInk,line width=0.8pt"
    s = f"\\draw[{bord}] ({f(x0)},{f(oy)}) rectangle ({f(x0 + L)},{f(oy + H)});\n"
    for a, b in ((x0, oy), (x0 + L - c, oy), (x0, oy + H - c), (x0 + L - c, oy + H - c)):
        s += f"\\fill[otMuted!22] ({f(a)},{f(b)}) rectangle ({f(a + c)},{f(b + c)});\n"
        s += f"\\draw[otInk,line width=0.6pt] ({f(a)},{f(b)}) rectangle ({f(a + c)},{f(b + c)});\n"
    s += f"\\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(x0 + c)},{f(oy + c)}) rectangle ({f(x0 + L - c)},{f(oy + H - c)});\n"
    CTX["segs"] += [((x0, oy), (x0 + L, oy)), ((x0, oy + H), (x0 + L, oy + H)), ((x0, oy), (x0, oy + H)),
                    ((x0 + L, oy), (x0 + L, oy + H)), ((x0 + c, oy + c), (x0 + L - c, oy + c)),
                    ((x0 + c, oy + H - c), (x0 + L - c, oy + H - c)), ((x0 + c, oy + c), (x0 + c, oy + H - c)),
                    ((x0 + L - c, oy + c), (x0 + L - c, oy + H - c))]
    fl = "otInk!75,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"
    s += f"\\draw[{fl}] ({f(x0)},{f(oy + H + 0.3)}) -- ({f(x0 + L)},{f(oy + H + 0.3)});\n"
    s += noeud(x0 + L / 2, oy + H + 0.37, "$16$ cm", "leg" + W, "south")
    s += f"\\draw[{fl}] ({f(x0 + L + 0.3)},{f(oy)}) -- ({f(x0 + L + 0.3)},{f(oy + H)});\n"
    s += noeud(x0 + L + 0.4, oy + H / 2, "$10$ cm", "leg" + W, "west")
    s += f"\\draw[{fl}] ({f(x0)},{f(oy - 0.3)}) -- ({f(x0 + c)},{f(oy - 0.3)});\n"
    s += noeud(x0 + c / 2, oy - 0.37, "$x$", "leg" + W, "north")
    s += f"\\draw[{fl}] ({f(x0 - 0.3)},{f(oy + H - c)}) -- ({f(x0 - 0.3)},{f(oy + H)});\n"
    s += noeud(x0 - 0.4, oy + H - c / 2, "$x$", "leg" + W, "east")
    CTX["segs"] += [((x0, oy + H + 0.3), (x0 + L, oy + H + 0.3)), ((x0 + L + 0.3, oy), (x0 + L + 0.3, oy + H))]
    if corrige:
        fv = f"{VD},line width=1.1pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}"
        xm = x0 + L / 2
        s += f"\\draw[{fv}] ({f(xm)},{f(oy + c)}) -- ({f(xm)},{f(oy + H - c)});\n"
        s += noeud(xm + 0.1, oy + H / 2, "$10 - 2x$", LVw, "west")
        s += f"\\draw[{fl}] ({f(x0 + c)},{f(oy - 0.3)}) -- ({f(x0 + L - c)},{f(oy - 0.3)});\n"
        s += noeud(x0 + L / 2, oy - 0.37, "$16 - 2x$", "leg" + W, "north")
    else:
        s += noeud(x0 + L / 2, oy + H / 2, "fond", "legG", garder=False)
    return s


def base_V(st=TRAIT):
    s = repere(WV, 1.25, 0.03, 0.5, 20, ux=(1,), uy=(20,))
    s += courbe(Vx, 0, 5, st, n=320)
    s += etiq(4.4, Vx(4.4), "$V$", "leg,text=otNavy" + W, ["north east", "east"], d=0.15)
    return s


def ex_enonce():
    s = base_V()
    s += point(0, 0, BL) + point(5, 0, BL)
    s += patron(6.1)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    _reset()
    s = patron(0, True)
    s += legende("largeur du fond : $10 - 2x \\ge 0 \\iff x \\le 5$\\\\et $x \\ge 0$ : $x \\in [0\\,;5]$", xc=3.2)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    s = repere(WV, 1.25, 0.03, 0.5, 20, ux=(1,), uy=(20,))
    s += courbe(Vx, 0, 2, TRAITV, n=200) + courbe(Vx, 2, 5, TRAITO, n=200)
    s += point(2, 144, BL) + point(3, 120, OR)
    s += etiq(2, 144, "$(2\\,;144)$", LB, ["north", "north west", "north east"], d=0.12)
    s += etiq(3, 120, "$(3\\,;120)$", LOw, ["north east", "east", "south west"], d=0.12)
    s += legende("croissante sur $[0\\,;2]$ (vert), décroissante sur $[2\\,;5]$\\\\"
                 "$2 < 3$ mais $V(2) = 144 > V(3) = 120$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = base_V()
    s += courbe(Vx, 3, 5, TRAITV, n=200)
    s += proj_x(3, 120) + proj_y(3, 120)
    s += point(3, 120, VD) + point(2, 144, BL)
    s += val_x(3, LVw) + val_y(120, LVw)
    s += legende("$V$ décroissante sur $[3\\,;5]$ : maximum en $3$,\\\\$V(3) = 3 \\times 10 \\times 4 = 120$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()

POINTS["x4"] = {"L0": Lx(0), "L5": Lx(5), "pente": Lx(2) - Lx(1)}


def x4_corrige():
    s = repere((-0.5, 5.5, -1, 17.5), 1.2, 0.28, 0.5, 2, ux=(1,), uy=(2,))
    s += courbe(Lx, 0, 5, TRAIT, n=2)
    s += pente(1, 14, 1, -2, "$+1$", "$-2$")
    s += point(0, 16, BL) + point(5, 6, BL)
    s += etiq(0, 16, "$(0\\,;16)$", LB, ["east", "north east"], d=0.12)
    s += etiq(5, 6, "$(5\\,;6)$", LB, ["north", "north east", "east"], d=0.12)
    s += legende("$L(x) = -2x + 16$ : $m = -2$ ; quand $x$ augmente\\\\de $1$, $L(x)$ diminue de $2$")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = base_V()
    for x in TESTS_X5:
        s += point(x, Vx(x), VD if x == 2 else BL, r=0.08 if x == 2 else 0.055)
    s += etiq(2, 144, "$(2\\,;144)$", LVw, ["north", "north west", "north east"], d=0.12)
    s += legende("valeurs testées : $0$ ; $0{,}5$ ; $1$ ; … ; $5$ (pas $0{,}5$)\\\\"
                 "$2$ en fait partie : le programme affiche $144$")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    s = base_V()
    s += hline(144, DK)
    s += point(2, 144, VD)
    s += etiq(2, 144, "$(2\\,;144)$", LVw, ["south", "south east", "south west"], d=0.14)
    s += legende("$144 - V(x) = 4(x - 2)^2(9 - x) \\ge 0$ sur $[0\\,;5]$ :\\\\"
                 "la courbe reste sous la droite orange $y = 144$")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    s = base_V()
    for x in (1.5, 2.5):
        s += proj_x(x, Vx(x))
    for x in (1.5, 2.5):
        s += point(x, Vx(x), VD)
    s += val_x(1.5, LVw) + val_x(2.5, LVw)
    s += etiq(1.5, Vx(1.5), "$136{,}5$", LVw, ["south west", "west"], d=0.12)
    s += etiq(2.5, Vx(2.5), "$137{,}5$", LVw, ["south east", "east"], d=0.12)
    s += legende("$1{,}5$ et $2{,}5$ sont de part et d'autre de $2$ : on calcule\\\\"
                 "$V(1{,}5) = 136{,}5 < V(2{,}5) = 137{,}5$")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("volume maximal\\\\$144$ cm$^3$, atteint\\\\pour $x = 2$", "$V(x) \\le 144$\\\\et $V(2) = 144$", True, "vrai"),
      ("maximum de $V$ : $2$", "$2$ est l'endroit ;\\\\le maximum est $144$", False, "faux"),
      ("$V$ décroissante\\\\sur $[2\\,;5]$", "variations\\\\de l'énoncé", True, "vrai"),
      ("balayage de pas $0{,}3$ :\\\\exactement $144$", "$2$ n'est pas testé :\\\\$V(2{,}1) = 143{,}724$", False, "faux"),
      ("minimum $0$, atteint\\\\en $0$ et en $5$", "$V(x) \\ge 0$ et\\\\$V(0) = V(5) = 0$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.5, 3.5, 1.5], [0.8, 1.4] + [1.05] * 4))


FIGURES["x8_corrige"] = x8_corrige()
