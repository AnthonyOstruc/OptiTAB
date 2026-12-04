# -*- coding: utf-8 -*-
r"""Figures du quiz « Modéliser le hasard, calculer des probabilités » (mathématiques Seconde, notion 175).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Urne numérotée, diagrammes d'ensembles (ellipses), tableaux de lois, tableaux à double entrée,
barres de probabilités, tableaux croisés, arbres pondérés et arbre d'effectifs, roue et urnes. Toutes les valeurs sont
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



# ================================================================ outils propres aux probabilités
from fractions import Fraction as _Fr

TN = "cel,text=otNavy"
FN = "otNavy!6"
FV = "otGreen!24"
FL_N = f"{BL},line width=0.9pt,-{{Stealth[length=2mm]}}"
AXE = "otInk!75,line width=0.6pt"
LBw = LB


def rect(x0, y0, x1, y1, fond, bord="otMuted", ep=0.6):
    CTX["segs"] += [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    return (f"\\fill[{fond}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
            f"\\draw[{bord},line width={ep}pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n")


def trait(p, q, st):
    CTX["segs"].append((p, q))
    return f"\\draw[{st}] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"


def tableau_croise(lignes, larg, h, verts=(), oranges=(), entete_col=True):
    styles, fonds = {}, {}
    for (i, j) in verts:
        styles[(i, j)] = CV
        fonds[(i, j)] = "otGreen!16"
    for (i, j) in oranges:
        styles[(i, j)] = f"cel,text={OR}"
        fonds[(i, j)] = "otOrange!14"
    if entete_col:
        for i in range(1, len(lignes)):
            styles.setdefault((i, 0), TN)
            fonds.setdefault((i, 0), "otNavy!8")
    return tableau(0, 0, larg, h, lignes, styles, fonds)


def ellipse(cx, cy, rx, ry, st):
    pts = [(cx + rx * math.cos(2 * math.pi * k / 48), cy + ry * math.sin(2 * math.pi * k / 48)) for k in range(49)]
    CTX["segs"] += list(zip(pts, pts[1:]))
    return f"\\draw[{st}] ({f(cx)},{f(cy)}) ellipse ({f(rx)} and {f(ry)});\n"


def arbre(n1, n2, p1, p2, verts=(), oranges=(), fins=None, x1=2.2, x2=4.6, y1=1.3, dy2=0.62):
    """Arbre pondéré à deux niveaux. verts / oranges : branches à colorer, (i,) au premier niveau, (i, j) au second."""
    pos, lab = {(): (0.0, 0.0)}, {}
    for i in range(2):
        pos[(i,)] = (x1, y1 if i == 0 else -y1)
        lab[(i,)] = n1[i]
        for j in range(2):
            pos[(i, j)] = (x2, pos[(i,)][1] + (dy2 if j == 0 else -dy2))
            lab[(i, j)] = n2[i][j]
    s = f"\\fill[{BL}] (0,0) circle (0.06);\n"
    CTX["boites"].append((-0.07, -0.07, 0.07, 0.07))
    for b in [(0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1)]:
        par = b[:-1]
        (xa, ya), (xb, yb) = pos[par], pos[b]
        da = 0.12 if par == () else _largeur(lab[par])[0] / 2 + 0.08
        db = _largeur(lab[b])[0] / 2 + 0.08
        ta, tb = da / (xb - xa), 1 - db / (xb - xa)
        pa = (xa + ta * (xb - xa), ya + ta * (yb - ya))
        pb = (xa + tb * (xb - xa), ya + tb * (yb - ya))
        coul = VD if b in verts else (OR if b in oranges else BL)
        ep = 1.4 if (b in verts or b in oranges) else 0.8
        s += trait(pa, pb, f"{coul},line width={ep}pt")
        mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
        p = p1[b[0]] if len(b) == 1 else p2[b[0]][b[1]]
        stp = (LV if b in verts else (LO if b in oranges else "leg,text=otNavy")) + W
        if yb > ya:
            s += noeud(mx - 0.03, my + 0.07, p, stp, "south east")
        else:
            s += noeud(mx - 0.03, my - 0.07, p, stp, "north east")
        stn = CV if b in verts else (f"cel,text={OR}" if b in oranges else TN)
        s += noeud(xb, yb, lab[b], stn)
    for b, (t, st) in (fins or {}).items():
        xb, yb = pos[b]
        s += noeud(xb + _largeur(lab[b])[0] / 2 + 0.3, yb, t, st, "west")
    return s


def roue(cx, cy, r, couleurs, verts=()):
    """Roue à secteurs égaux (le premier commence en haut, sens horaire) ; couleurs = suite de 'R' / 'B'."""
    n = len(couleurs)
    s = ""
    for k, c in enumerate(couleurs):
        a0 = 90 - 360 * k / n
        a1 = a0 - 360 / n
        fond = "otRed!28" if c == "R" else "otNavy!22"
        s += (f"\\fill[{fond}] ({f(cx)},{f(cy)}) -- ++({f(a0)}:{f(r)}) arc[start angle={f(a0)},end angle={f(a1)},radius={f(r)}] -- cycle;\n")
        am = math.radians((a0 + a1) / 2)
        st = CV if k in verts else ("cel,text=otRed!85!black" if c == "R" else TN)
        s += noeud(cx + 0.6 * r * math.cos(am), cy + 0.6 * r * math.sin(am), c, st, garder=False)
    for k in range(n):
        a = math.radians(90 - 360 * k / n)
        s += trait((cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), "otMuted,line width=0.7pt")
    pts = [(cx + r * math.cos(2 * math.pi * k / 60), cy + r * math.sin(2 * math.pi * k / 60)) for k in range(61)]
    CTX["segs"] += list(zip(pts, pts[1:]))
    s += f"\\draw[otInk!80,line width=0.9pt] ({f(cx)},{f(cy)}) circle ({f(r)});\n"
    for k in verts:
        a0 = 90 - 360 * k / n
        a1 = a0 - 360 / n
        s += (f"\\draw[{VD},line width=1.8pt] ({f(cx)},{f(cy)}) -- ++({f(a0)}:{f(r)}) arc[start angle={f(a0)},end angle={f(a1)},radius={f(r)}] -- cycle;\n")
    s += f"\\fill[otInk!80] ({f(cx - 0.14)},{f(cy + r + 0.3)}) -- ({f(cx + 0.14)},{f(cy + r + 0.3)}) -- ({f(cx)},{f(cy + r + 0.04)}) -- cycle;\n"
    CTX["boites"].append((cx - 0.15, cy + r, cx + 0.15, cy + r + 0.31))
    return s


def urne(x0, y0, boules, nom):
    """Urne vue de face (ouverte en haut) contenant 4 boules marquées G ou P."""
    w, h = 1.5, 1.25
    s = trait((x0, y0 + h), (x0, y0), "otInk!80,line width=1pt") + trait((x0, y0), (x0 + w, y0), "otInk!80,line width=1pt")
    s += trait((x0 + w, y0), (x0 + w, y0 + h), "otInk!80,line width=1pt")
    places = [(0.42, 0.33), (1.08, 0.33), (0.42, 0.88), (1.08, 0.88)]
    for (dx, dy), b in zip(places, boules):
        fond = "white" if b == "G" else "otNavy!14"
        s += f"\\draw[otNavy,line width=0.8pt,fill={fond}] ({f(x0 + dx)},{f(y0 + dy)}) circle (0.24);\n"
        s += noeud(x0 + dx, y0 + dy, b, TN, garder=False)
    s += noeud(x0 + w / 2, y0 - 0.1, nom, "leg,text=otNavy", "north")
    CTX["boites"].append((x0, y0 - 0.55, x0 + w, y0 + h))
    return s


def barres(lignes, k, larg_etiq):
    """Barres horizontales : (étiquette, valeur, texte, style de barre, style de texte)."""
    s = ""
    for i, (et, v, t, stb, stt) in enumerate(lignes):
        y = -0.75 * i
        s += rect(0, y - 0.22, v * k, y + 0.22, stb[0], stb[1], 0.8)
        s += noeud(-0.15, y, et, TN, "east")
        s += noeud(v * k + 0.15, y, t, stt, "west")
    ybas = -0.75 * (len(lignes) - 1) - 0.45
    s += trait((0, ybas), (0, 0.4), AXE)
    return s


# ================================================================ quiz 1
POINTS["a1"] = {"A": [n for n in range(1, 13) if n % 4 == 0]}


def a1_corrige():
    _reset()
    s = rect(-0.3, -0.35, 5.0, 2.55, FN)
    s += noeud(-0.2, 2.45, "$\\Omega$", "leg,text=otNavy", "north west")
    for n in range(1, 13):
        i, j = (n - 1) // 4, (n - 1) % 4
        x, y = 0.75 + 1.15 * j, 1.8 - 0.85 * i
        v = n % 4 == 0
        s += f"\\draw[{VD if v else BL},line width={1.4 if v else 0.7}pt,fill={'otGreen!22' if v else 'white'}] ({f(x)},{f(y)}) circle (0.3);\n"
        s += noeud(x, y, nb(n), CV if v else TN, garder=False)
    s += legende("multiples de $4$ inférieurs ou égaux à $12$ :\\\\$A = \\{4\\,;8\\,;12\\}$")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
POINTS["a2"] = {"A": [1, 2], "B": [3, 6]}


def a2_corrige():
    _reset()
    s = rect(0, 0, 6.4, 2.6, FN)
    s += noeud(0.1, 2.5, "$\\Omega$", "leg,text=otNavy", "north west")
    s += ellipse(1.55, 1.25, 1.0, 0.75, f"{BL},line width=1pt") + ellipse(4.55, 1.25, 1.0, 0.75, f"{BL},line width=1pt")
    s += noeud(1.55, 2.05, "$A$", "leg,text=otNavy", "south") + noeud(4.55, 2.05, "$B$", "leg,text=otNavy", "south")
    for t, x, y in (("$1$", 1.2, 1.25), ("$2$", 1.9, 1.25), ("$3$", 4.2, 1.25), ("$6$", 4.9, 1.25), ("$4$", 3.05, 0.45), ("$5$", 3.05, 1.9)):
        s += noeud(x, y, t, TN, garder=False)
    s += legende("aucune issue commune : $A \\cap B = \\varnothing$")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

LOI3 = [_Fr(1, 10), _Fr(15, 100), _Fr(2, 10), _Fr(1, 10), _Fr(15, 100)]
P6 = 1 - sum(LOI3)
POINTS["a3"] = {"p6": float(P6), "pair": float(LOI3[1] + LOI3[3] + P6)}


def a3_figure(corrige):
    _reset()
    vals = [nb(float(p)) for p in LOI3] + ([nb(float(P6))] if corrige else ["?"])
    lignes = [["face"] + [nb(k) for k in range(1, 7)], ["probabilité"] + vals]
    verts = [(i, j) for i in range(2) for j in (2, 4, 6)] if corrige else []
    s = tableau_croise(lignes, [2.0] + [0.95] * 6, 0.6, verts=verts)
    if corrige:
        s += legende("$P(\\{6\\}) = 1 - 0{,}7 = 0{,}3$ ;\\\\$P(\\text{pair}) = 0{,}15 + 0{,}1 + 0{,}3 = 0{,}55$")
    return fig(s)


FIGURES["a3_enonce"] = a3_figure(False)
FIGURES["a3_corrige"] = a3_figure(True)
POINTS["a4"] = {"A": [1, 3, 5, 7], "B": [5, 6, 7, 8]}


def a4_corrige():
    _reset()
    s = rect(0, 0, 6.6, 2.9, FN)
    s += noeud(0.1, 2.8, "$\\Omega$", "leg,text=otNavy", "north west")
    s += ellipse(2.55, 1.35, 1.55, 0.95, f"{BL},line width=1pt") + ellipse(4.05, 1.35, 1.55, 0.95, f"{OR},line width=1pt")
    s += noeud(1.35, 2.35, "$A$", "leg,text=otNavy", "south east") + noeud(5.25, 2.35, "$B$", LO, "south west")
    for t, x, y, st in (("$1$", 1.55, 1.65, TN), ("$3$", 1.55, 1.05, TN), ("$5$", 3.3, 1.65, CV), ("$7$", 3.3, 1.05, CV),
                        ("$6$", 5.05, 1.65, TN), ("$8$", 5.05, 1.05, TN), ("$2$", 0.45, 0.35, TN), ("$4$", 6.15, 0.35, TN)):
        s += noeud(x, y, t, st, garder=False)
    s += legende("$A \\cap B = \\{5\\,;7\\}$ (en vert) ; hors de $A$ et de $B$ : $\\{2\\,;4\\}$")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = [("$0{,}2$ ; $0{,}5$ ; $0{,}3$", "somme $1$, valeurs\\\\entre $0$ et $1$", True, "loi"),
      ("$0{,}4$ ; $0{,}4$ ; $0{,}4$", "somme $1{,}2 \\ne 1$", False, "non"),
      ("$\\dfrac{1}{2}$ ; $\\dfrac{1}{3}$ ; $\\dfrac{1}{6}$", "somme $\\dfrac{3 + 2 + 1}{6} = 1$", True, "loi"),
      ("$0{,}7$ ; $-0{,}1$ ; $0{,}4$", "$-0{,}1 < 0$ :\\\\pas une probabilité", False, "non"),
      ("$0$ ; $1$ ; $0$", "somme $1$ ;\\\\$0$ est permis", True, "loi")]
POINTS["a5"] = [ok for *_, ok, _m in A5]


def a5_corrige():
    _reset()
    return fig(verdicts(A5, [2.6, 3.4, 1.4], [0.6, 0.95, 0.6, 1.0, 0.95, 0.95], entetes=("valeurs", "contrôle", "verdict")))


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
POINTS["b1"] = {"manque": 1 - 0.72}


def b1_corrige():
    _reset()
    L, h = 7.0, 0.7
    g = L * 0.72
    s = rect(0, 0, g, h, FN) + rect(g, 0, L, h, FV, VD, 0.8)
    s += noeud(g / 2, h / 2, "réussi : $0{,}72$", TN)
    s += noeud(L, h + 0.1, "manqué : $0{,}28$", LV, "south east")
    s += trait((0, -0.3), (L, -0.3), f"{BL},line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}")
    s += noeud(L / 2, -0.4, "total : $1$", LB, "north")
    s += legende("$P(\\text{manqué}) = 1 - 0{,}72 = 0{,}28$")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
POINTS["b2"] = {"s4": sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 4),
                "s10": sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 10)}


def b2_corrige():
    _reset()
    lignes = [["$+$"] + [nb(b) for b in range(1, 7)]] + [[nb(a)] + [nb(a + b) for b in range(1, 7)] for a in range(1, 7)]
    verts = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b in (4, 10)]
    s = tableau_croise(lignes, [0.8] + [0.8] * 6, 0.5, verts=verts)
    s += legende("$3$ cases pour la somme $4$, $3$ pour la somme $10$ :\\\\$\\dfrac{3}{36}$ chacune")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
POINTS["b3"] = {"S_seul": 0.45 - 0.12, "M_seul": 0.3 - 0.12, "ni": 1 - (0.45 + 0.3 - 0.12)}


def b3_corrige():
    _reset()
    s = rect(0, 0, 6.6, 2.9, FN)
    s += noeud(0.1, 2.8, "$\\Omega$", "leg,text=otNavy", "north west")
    s += ellipse(2.55, 1.35, 1.55, 0.95, f"{BL},line width=1pt") + ellipse(4.05, 1.35, 1.55, 0.95, f"{OR},line width=1pt")
    s += noeud(1.35, 2.35, "$S$", "leg,text=otNavy", "south east") + noeud(5.25, 2.35, "$M$", LO, "south west")
    for t, x, y, st in (("$0{,}33$", 1.75, 1.35, CV), ("$0{,}12$", 3.3, 1.35, CV), ("$0{,}18$", 4.85, 1.35, CV), ("$0{,}37$", 6.1, 0.3, TN)):
        s += noeud(x, y, t, st, garder=False)
    s += legende("$P(S \\cup M) = 0{,}33 + 0{,}12 + 0{,}18 = 0{,}63$")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()
POINTS["b4"] = {"impairs": sum(1 for a in range(1, 6) for b in range(1, 7) if (a * b) % 2)}


def b4_corrige():
    _reset()
    lignes = [["$\\times$"] + [nb(b) for b in range(1, 7)]] + [[nb(a)] + [nb(a * b) for b in range(1, 7)] for a in range(1, 6)]
    oranges = [(a, b) for a in range(1, 6) for b in range(1, 7) if (a * b) % 2]
    s = tableau_croise(lignes, [0.8] + [0.85] * 6, 0.52, oranges=oranges)
    s += legende("lignes : jeton ; colonnes : dé\\\\$9$ produits impairs (en orange) sur $30$ :\\\\$P(\\text{pair}) = 1 - \\dfrac{9}{30} = \\dfrac{7}{10}$")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()
POINTS["b5"] = {"f": 140 / 500, "p": 1 / 6}


def b5_corrige():
    _reset()
    s = barres([("dé équilibré", 1 / 6, "$\\dfrac{1}{6} \\approx 0{,}17$", (FN, BL), "leg,text=otNavy"),
                ("$500$ lancers", 0.28, "$\\dfrac{140}{500} = 0{,}28$", (FV, VD), LV)], 16, 2.0)
    s += legende("fréquence de la face $6$ : bien plus que $\\dfrac{1}{6}$\\\\sur un grand nombre de lancers")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
C1 = [["Spectateurs", "pop-corn", "sans\\\\pop-corn", "Total"],
      ["adultes", "$70$", "$180$", "$250$"],
      ["enfants", "$90$", "$60$", "$150$"],
      ["Total", "$160$", "$240$", "$400$"]]
POINTS["c1"] = {"tab": [[70, 180, 250], [90, 60, 150], [160, 240, 400]]}


def c1_figure(corrige):
    _reset()
    s = tableau_croise(C1, [2.3, 1.7, 1.7, 1.3], [0.84, 0.55, 0.55, 0.55], verts=[(2, 1), (2, 3)] if corrige else [])
    if corrige:
        s += legende("parmi les $150$ enfants : $\\dfrac{90}{150} = 0{,}6$")
    return fig(s)


FIGURES["c1_enonce"] = c1_figure(False)
FIGURES["c1_corrige"] = c1_figure(True)

AB = (["$A$", "$\\overline{A}$"], [["$B$", "$\\overline{B}$"], ["$B$", "$\\overline{B}$"]],
      ["$0{,}6$", "$0{,}4$"], [["$0{,}7$", "$0{,}3$"], ["$0{,}2$", "$0{,}8$"]])
POINTS["c2"] = {"AB": 0.6 * 0.7}


def c2_figure(corrige):
    _reset()
    if corrige:
        s = arbre(*AB, verts=[(0,), (0, 0)], fins={(0, 0): ("$0{,}6 \\times 0{,}7 = 0{,}42$", LV)})
        s += legende("chemin $A$ puis $B$ : on multiplie les poids")
    else:
        s = arbre(*AB)
    return fig(s)


FIGURES["c2_enonce"] = c2_figure(False)
FIGURES["c2_corrige"] = c2_figure(True)
POINTS["c3"] = {"F": 0.7 * 0.8 + 0.3 * 0.9}


def c3_corrige():
    _reset()
    s = arbre(["$T$", "$J$"], [["$F$", "$\\overline{F}$"], ["$F$", "$\\overline{F}$"]], ["$0{,}7$", "$0{,}3$"],
              [["$0{,}8$", "$0{,}2$"], ["$0{,}9$", "$0{,}1$"]], verts=[(0,), (0, 0), (1,), (1, 0)],
              fins={(0, 0): ("$0{,}7 \\times 0{,}8 = 0{,}56$", LV), (1, 0): ("$0{,}3 \\times 0{,}9 = 0{,}27$", LV)})
    s += legende("$T$ : tulipe ; $J$ : jonquille ; $F$ : le bulbe fleurit\\\\$P(F) = 0{,}56 + 0{,}27 = 0{,}83$")
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()
POINTS["c4"] = {"M": 100, "VP": 96, "FN": 4, "FP": 152, "VN": 1748}


def c4_corrige():
    _reset()
    s = arbre(["$M$ : $100$", "$\\overline{M}$ : $1\\,900$"],
              [["$T$ : $96$", "$\\overline{T}$ : $4$"], ["$T$ : $152$", "$\\overline{T}$ : $1\\,748$"]],
              ["$0{,}05$", "$0{,}95$"], [["$0{,}96$", "$0{,}04$"], ["$0{,}08$", "$0{,}92$"]],
              verts=[(0, 0)], oranges=[(0, 1), (1, 0)], x1=2.3, x2=5.1,
              fins={(0, 1): ("faux négatifs", LO), (1, 0): ("faux positifs", LO)})
    s += noeud(-0.14, 0, "$2\\,000$", "leg,text=otNavy", "east")
    s += legende("tests positifs : $96 + 152 = 248$ ; $P_T(M) = \\dfrac{96}{248} \\approx 0{,}39$")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$P_A(B) = 0{,}4$", "$\\frac{0{,}2}{0{,}5} = 0{,}4$", True, "vrai"),
      ("$P_B(A) = 0{,}4$", "$\\frac{0{,}2}{0{,}4} = 0{,}5$", False, "faux"),
      ("$P(A \\cup B) = 0{,}9$", "$0{,}5 + 0{,}4 - 0{,}2$\\\\$= 0{,}7$", False, "faux"),
      ("$P_A(\\overline{B}) = 0{,}6$", "$1 - P_A(B) = 0{,}6$", True, "vrai"),
      ("$C$, $D$ incompatibles :\\\\$P_C(D) = 0$", "$P(C \\cap D) = 0$", True, "vrai")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [3.4, 3.0, 1.4], [0.6, 0.75, 0.75, 0.95, 0.6, 0.95]))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : le jeu de la kermesse
ROUE = ["R", "B", "R", "B", "B"]
KER = (["$R$", "$\\overline{R}$"], [["$G$", "$\\overline{G}$"], ["$G$", "$\\overline{G}$"]],
       ["$0{,}4$", "$0{,}6$"], [["$0{,}75$", "$0{,}25$"], ["$0{,}25$", "$0{,}75$"]])
POINTS["ex"] = {"R": ROUE.count("R") / 5, "chemins": [0.4 * 0.75, 0.4 * 0.25, 0.6 * 0.25, 0.6 * 0.75]}


def ex_enonce():
    _reset()
    s = roue(1.35, 1.35, 1.25, ROUE)
    s += noeud(1.35, -0.05, "roue", "leg,text=otNavy", "north")
    s += urne(3.4, 0.6, ["G", "G", "G", "P"], "urne R")
    s += urne(5.6, 0.6, ["G", "P", "P", "P"], "urne B")
    s += legende("G : boule gagnante ; P : boule perdante", "legG")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    _reset()
    s = roue(1.35, 1.35, 1.25, ROUE, verts=[0, 2])
    s += noeud(3.0, 1.35, "$2$ secteurs rouges\\\\sur $5$ secteurs égaux :\\\\$P(R) = \\dfrac{2}{5} = 0{,}4$", LV, "west")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    s = arbre(*KER, verts=[(0, 0)])
    s += legende("sachant $R$, on tire dans l'urne R : $P_R(G) = \\dfrac{3}{4} = 0{,}75$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()
FINS_X3 = {(0, 0): "$0{,}4 \\times 0{,}75 = 0{,}3$", (0, 1): "$0{,}4 \\times 0{,}25 = 0{,}1$",
           (1, 0): "$0{,}6 \\times 0{,}25 = 0{,}15$", (1, 1): "$0{,}6 \\times 0{,}75 = 0{,}45$"}


def x3_corrige():
    _reset()
    s = arbre(*KER, fins={b: (t, LV) for b, t in FINS_X3.items()})
    s += legende("contrôle : $0{,}3 + 0{,}1 + 0{,}15 + 0{,}45 = 1$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    s = arbre(*KER, verts=[(0,), (0, 1), (1,), (1, 1)], fins={(0, 1): ("$0{,}1$", LV), (1, 1): ("$0{,}45$", LV)})
    s += legende("$P(\\overline{G}) = 0{,}1 + 0{,}45 = 0{,}55 = 1 - 0{,}45$")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()
POINTS["x5"] = {"f": 96 / 200, "attendu": 0.45 * 200}


def x5_corrige():
    _reset()
    s = barres([("probabilité", 0.45, "$0{,}45$", (FN, BL), "leg,text=otNavy"),
                ("fréquence", 0.48, "$\\dfrac{96}{200} = 0{,}48$", (FV, VD), LV)], 9, 2.0)
    s += legende("écart de $0{,}03$ sur $200$ parties : dû au hasard\\\\(en moyenne $0{,}45 \\times 200 = 90$ gains)")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()
POINTS["x6"] = {"PGR": (0.4 * 0.75) / (0.4 * 0.75 + 0.6 * 0.25)}


def x6_corrige():
    _reset()
    s = arbre(*KER, verts=[(0,), (0, 0)], oranges=[(1,), (1, 0)], fins={(0, 0): ("$0{,}3$", LV), (1, 0): ("$0{,}15$", LO)})
    s += legende("$P_G(R) = \\dfrac{0{,}3}{0{,}3 + 0{,}15} = \\dfrac{2}{3} \\approx 0{,}67$")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()
SECT = ["$R_1$", "$R_2$", "$B_1$", "$B_2$", "$B_3$"]
POINTS["x7"] = {"au_moins": sum(1 for a in SECT for b in SECT if "R" in a or "R" in b)}


def x7_corrige():
    _reset()
    lignes = [[""] + SECT]
    verts, oranges = [], []
    for i, a in enumerate(SECT, start=1):
        ligne = [a]
        for j, b in enumerate(SECT, start=1):
            rouge = "R" in a or "R" in b
            ligne.append(("R" if "R" in a else "B") + ("R" if "R" in b else "B"))
            (verts if rouge else oranges).append((i, j))
        lignes.append(ligne)
    s = tableau_croise(lignes, [1.5] + [0.95] * 5, 0.5, verts=verts, oranges=oranges)
    s += legende("lignes : 1er tour ; colonnes : 2e tour\\\\en vert, au moins un rouge : $1 - \\dfrac{9}{25} = \\dfrac{16}{25} = 0{,}64$")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("$P_R(G) \\ne P_G(R)$", "$0{,}75$ et $\\frac{2}{3} \\approx 0{,}67$", True, "vrai"),
      ("$P(G) = 0{,}5$", "$0{,}3 + 0{,}15 = 0{,}45$", False, "faux"),
      ("urne B à $2$ G et $2$ P :\\\\$P(G) = 0{,}6$", "$0{,}4 \\times 0{,}75 + 0{,}6 \\times 0{,}5$\\\\$= 0{,}6$", True, "vrai"),
      ("$R$ et $G$\\\\incompatibles", "$P(R \\cap G) = 0{,}3 \\ne 0$", False, "faux"),
      ("environ $450$ gains\\\\sur $1\\,000$ parties", "$0{,}45 \\times 1\\,000 = 450$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.6, 3.3, 1.4], [0.6, 0.75, 0.6, 0.95, 0.95, 0.95]))


FIGURES["x8_corrige"] = x8_corrige()
