# -*- coding: utf-8 -*-
r"""Figures du quiz « Arithmétique dans l'ensemble des entiers relatifs » (MPSI, notion 464).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Division euclidienne de −47 par 6 sur une droite graduée, 84 et 126 en blocs de 42, algorithme d'Euclide
pour 943 et 667, PGCD et PPCM par les valuations, n³ − n et n² modulo 4 ; tableau des diviseurs de 360, lemme
de Gauss, points entiers de 9x + 14y = 1, PGCD de n² + n et 2n + 1, valuations de 720 et 378 ; restes des
puissances de 3 modulo 8, horloge modulo 7, Euclide étendu pour 25 et 7, cycle des puissances de 2 modulo 11,
inverses modulo 15 ; épreuve : test de primalité de 29, division de 29 par 12, Euclide étendu, descente et
remontée, solutions de 29x + 12y = 1, puissances de 12 modulo 29 et leur cycle, résolution de 12x ≡ 5 [29].
Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS). Corrigés complétés en vert foncé ;
aucun texte sur un trait.
"""
import math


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
# ================================================================ outils du chapitre 464
ARC = f"{BL},line width=0.9pt,{FLECHE}"


def e(v):
    """Entier en mode math (espace fine des milliers)."""
    return f"${'-' if v < 0 else ''}{mil(abs(v))}$"


def tab(lignes, larg, h, verts=(), fv=(), oranges=(), entetes=(0,), col0=False):
    """Tableau : lignes d'en-tête (texte bleu), cellules vertes (fv : sur fond vert) ou orange ; chaque colonne
    est élargie si un texte la remplit (marge de 0,22 cm) ; tab.w = largeur totale."""
    larg = list(larg)
    for j in range(len(larg)):
        larg[j] = max(larg[j], max(_largeur(l[j])[0] for l in lignes if j < len(l)) + 0.22)
    tab.w = sum(larg)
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
    for c in verts:
        styles[c] = CV
    for c in fv:
        styles[c] = CV
        fonds[c] = FV
    for c in oranges:
        styles[c] = CO
        fonds[c] = FO
    return tableau(0, 0, larg, h, lignes, styles, fonds)


def angle_k(k, n):
    """Cran k d'un cercle à n crans, numérotés dans le sens des aiguilles d'une montre depuis le haut."""
    return PI / 2 - 2 * PI * k / n


def horloge(n, R, couleurs, textes):
    """Horloge modulo n (cm) : cercle, n crans ; couleurs[k] = VD ou OR, textes[k] = étiquette du cran k."""
    _reset()
    s = f"\\draw[{BL},line width=1pt] (0,0) circle ({f(R)});\n"
    _arc_segs(0, 2 * PI, R)
    for k in range(n):
        t = angle_k(k, n)
        c = couleurs.get(k)
        s += pt(Mc(t, R), c or BL, 0.09 if c else 0.065)
        st = LV if c == VD else (LO if c == OR else LN)
        s += lab_c(t, R, textes.get(k, f"${k}$"), st, d=0.14)
    return s


def cycle(vals, R, base, verts, textes=None, centre=None):
    """Cycle des puissances de base (cm) : un cran par exposant, flèches « × base » le long du cercle."""
    _reset()
    n = len(vals)
    s = ""
    g = 0.22 / R
    for k in range(n):
        s += arc_c(angle_k(k, n) - g, angle_k(k + 1, n) + g, R, ARC)
    for k in range(n):
        t = angle_k(k, n)
        v = k in verts
        s += pt(Mc(t, R), VD if v else BL, 0.09 if v else 0.065)
        s += lab_c(t, R, (textes or {}).get(k, f"${vals[k]}$"), LV if v else LN, d=0.14)
        x, y = Mc(t, R - 0.42)
        s += noeud(x, y, f"${base}^{{{k}}}$", LG, "center")
    if centre:
        s += noeud(0, 0, centre, LO, "center")
    return s


def etendu(a, b):
    """Algorithme d'Euclide étendu : lignes (r, u, v, q) avec r = a u + b v, jusqu'au reste 1."""
    L = [(a, 1, 0, None), (b, 0, 1, None)]
    while L[-1][0] > 1:
        (r0, u0, v0, _), (r1, u1, v1, _) = L[-2], L[-1]
        q = r0 // r1
        L.append((r0 - q * r1, u0 - q * u1, v0 - q * v1, q))
    return L


def table_etendu(a, b):
    L = etendu(a, b)
    lignes = [["$r$", "$u$", "$v$", "quotient"]]
    for r, u, v, q in L:
        lignes.append([e(r), e(u), e(v), "" if q is None else e(q)])
    n = len(lignes) - 1
    return tab(lignes, [1.0, 1.0, 1.1, 1.4], 0.5, fv=[(n, 0), (n, 1), (n, 2)]), L


# ================================================================ quiz 1 : divisibilité, division euclidienne, PGCD
def a1_corrige():
    _reset()
    u, v0, v1 = 0.75, -49.6, -40.4
    xc = lambda v: (v - v0) * u
    q, r = divmod(-47, 6)
    POINTS["a1"] = (q, r)
    s = axe_gradue(0, xc(v1), 0, [xc(6 * q), xc(6 * (q + 1))], [xc(v) for v in range(-49, -40) if v % 6])
    s += pt((xc(6 * q), 0), VD, 0.085)
    s += pt((xc(-47), 0), OR, 0.085)
    s += noeud(xc(6 * q), -0.14, e(6 * q), LG, "north")
    s += noeud(xc(6 * (q + 1)), -0.14, e(6 * (q + 1)), LG, "north")
    s += noeud(xc(-47), -0.14, "$-47$", LO, "north")
    s += noeud(xc(6 * q), -0.62, f"$6 \\times ({q})$", LV, "north")
    s += noeud(xc(6 * (q + 1)), -0.62, f"$6 \\times ({q + 1})$", LN, "north")
    s += trait((xc(6 * q), 0.12), (xc(6 * q), 0.62), PROJV)
    s += trait((xc(-47), 0.12), (xc(-47), 0.62), PROJV)
    s += cote(xc(6 * q), xc(-47), 0.55, f"$r = {r}$", LV, VD)
    s += legende(f"$6 \\times ({q}) \\le -47 < 6 \\times ({q + 1})$ : $q = {q}$,\\\\"
                 f"$r = -47 - ({6 * q}) = {r}$", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    k, d = 0.036, math.gcd(84, 126)
    POINTS["a2"] = d
    s = ""
    for n, y in ((126, 0.0), (84, -0.85)):
        m = n // d
        for i in range(m):
            x0 = i * d * k
            s += rect(x0, y - 0.5, x0 + d * k, y, FV, VD, 0.8)
            s += noeud(x0 + d * k / 2, y - 0.25, e(d), CV, "center", garder=False)
        s += noeud(-0.12, y - 0.25, e(n), LN, "east")
        s += noeud(n * k + 0.14, y - 0.25, f"$= {m} \\times {d}$", LN, "west")
    s += legende(f"$84 = 2 \\times {d}$ et $126 = 3 \\times {d}$, avec $2 \\wedge 3 = 1$ :\\\\"
                 f"le plus grand « bloc » commun mesure ${d}$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    a, b = 943, 667
    lignes = [["$a$", "$b$", "$q$", "$r$"]]
    while b:
        q, r = divmod(a, b)
        lignes.append([e(a), e(b), e(q), e(r)])
        a, b = b, r
    POINTS["a3"] = (a, [[int(c.strip("$")) for c in l] for l in lignes[1:]])
    n = len(lignes) - 1
    s = tab(lignes, [1.2, 1.2, 0.9, 1.2], 0.5, fv=[(n - 1, 3), (n, 1)], verts=[(n, 3)])
    s += legende(f"$a = bq + r$ à chaque ligne ; dernier reste non nul :\\\\$943 \\wedge 667 = {a}$", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    g, m = math.gcd(24, 36), 24 * 36 // math.gcd(24, 36)
    POINTS["a4"] = (g, m)
    lignes = [["", "$v_2$", "$v_3$", "nombre"],
              ["$24$", "$3$", "$1$", "$24$"],
              ["$36$", "$2$", "$2$", "$36$"],
              ["PGCD", "$2$", "$1$", e(g)],
              ["PPCM", "$3$", "$2$", e(m)]]
    s = tab(lignes, [2.0, 0.9, 0.9, 1.2], 0.5, verts=[(3, 1), (3, 2), (4, 1), (4, 2)], fv=[(3, 3), (4, 3)],
            col0=True)
    s += legende(f"PGCD : plus petits exposants ; PPCM : plus grands ;\\\\"
                 f"contrôle : ${g} \\times {m} = {g * m} = 24 \\times 36$", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    _reset()
    ns = range(6)
    POINTS["a5"] = ([(n ** 3 - n) % 6 for n in ns], [n * n % 4 for n in ns])
    lignes = [["$n$"] + [e(n) for n in ns],
              ["$n^3 - n$"] + [e(n ** 3 - n) for n in ns],
              ["$(n^3 - n)/6$"] + [e((n ** 3 - n) // 6) for n in ns],
              ["$n^2$"] + [e(n * n) for n in ns],
              ["reste de $n^2$\\\\par $4$"] + [e(n * n % 4) for n in ns]]
    vs = [(2, j) for j in range(1, 7)] + [(4, j) for j in range(1, 7)]
    s = tab(lignes, [2.0] + [0.72] * 6, [0.5, 0.5, 0.5, 0.5, 0.8], fv=vs, col0=True)
    s += legende("$(n^3 - n)/6$ toujours entier ;\\\\reste de $n^2$ par $4$ : $0$ ou $1$, jamais $2$ ni $3$", LV)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : premiers entre eux, nombres premiers
def b1_corrige():
    _reset()
    divs = []
    lignes = [["", "$3^0$", "$3^1$", "$3^2$"]]
    for i in range(4):
        l = [f"$2^{i}$"]
        for j in range(3):
            d = 2 ** i * 3 ** j
            divs += [d, 5 * d]
            l.append(f"${d}$ et ${5 * d}$")
        lignes.append(l)
    POINTS["b1"] = sorted(divs)
    s = tab(lignes, [0.9, 1.8, 1.8, 1.9], 0.5, col0=True)
    s += legende("$4 \\times 3$ cases, $2$ diviseurs par case ($d$ et $5d$) :\\\\"
                 f"${len(divs)}$ diviseurs positifs", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    POINTS["b2"] = [(9, 4), (14, 9), (6, 4)]
    lignes = [("$9 \\mid 4c$", "$9 \\wedge 4 = 1$", True, "$9 \\mid c$"),
              ("$14 \\mid 9c$", "$14 \\wedge 9 = 1$", True, "$14 \\mid c$"),
              ("$6 \\mid 4 \\times 3$", "$6 \\wedge 4 = 2 \\ne 1$", False, "$6 \\nmid 3$")]
    s = verdicts(lignes, [2.2, 2.8, 2.3], 0.55, ("situation", "hypothèse", "conclusion"))
    s += legende("Gauss conclut seulement si $a \\wedge b = 1$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    s = repere_q(-20, 28, -18, 14, 0.14, 0.14, 5, 5, [-10, 10, 20], [-10, 10])
    s += seg((-20, (1 + 180) / 14), (28, (1 - 252) / 14), COURBE)
    sols = [(11 + 14 * k, -7 - 9 * k) for k in (-2, -1, 0, 1)]
    POINTS["b3"] = sols
    for x, y in sols:
        v = (x, y) == (11, -7)
        s += point(x, y, VD if v else BL, 0.09 if v else 0.07)
        s += etiq(x, y, f"$({x},\\ {y})$", LV if v else LN, ["north east", "south west", "east", "west"])
    s += legende("solutions $(11 + 14k,\\ -7 - 9k)$ ; la seule avec $0 \\le x \\le 13$ : $(11, -7)$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    lignes = [["$n$", "$n^2 + n$", "$2n + 1$", "combinaison", "PGCD"]]
    res = []
    for n in range(1, 6):
        c = 2 * (n * n + n) - n * (2 * n + 1)
        g = math.gcd(n * n + n, 2 * n + 1)
        res.append((c, g))
        lignes.append([e(n), e(n * n + n), e(2 * n + 1), e(c), e(g)])
    POINTS["b4"] = res
    s = tab(lignes, [0.7, 1.3, 1.2, 1.9, 1.1], 0.5, verts=[(i, 3) for i in range(1, 6)],
            fv=[(i, 4) for i in range(1, 6)])
    s += legende("combinaison $= 2(n^2 + n) - n(2n + 1) = n$,\\\\puis $(2n + 1) - 2 \\times n = 1$ : le PGCD vaut $1$",
                 LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    _reset()
    v720 = {2: 4, 3: 2, 5: 1, 7: 0}
    v378 = {2: 1, 3: 3, 5: 0, 7: 1}
    g = math.prod(p ** min(v720[p], v378[p]) for p in v720)
    m = math.prod(p ** max(v720[p], v378[p]) for p in v720)
    POINTS["b5"] = (g, m, v720[3] + v378[3])
    lignes = [["$p$", "$720$", "$378$", "PGCD", "PPCM"]]
    for p in (2, 3, 5, 7):
        lignes.append([e(p), e(v720[p]), e(v378[p]), e(min(v720[p], v378[p])), e(max(v720[p], v378[p]))])
    lignes.append(["valeur", "$720$", "$378$", e(g), e(m)])
    s = tab(lignes, [1.1, 1.4, 1.4, 1.5, 1.5], 0.5, fv=[(5, 3), (5, 4)], col0=True)
    s += legende("PGCD : plus petit exposant ; PPCM : plus grand ;\\\\"
                 "$v_3(720 \\times 378) = 2 + 3 = 5$ ;\\\\seul $v_5(720) = 1$ est impair : $k = 5$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : congruences
def c1_corrige():
    _reset()
    ks = [0, 1, 2, 3, 4]
    POINTS["c1"] = [pow(3, k, 8) for k in ks] + [pow(3, 40, 8)]
    lignes = [["$k$"] + [e(k) for k in ks] + ["$\\dots$", "$40$"],
              ["$3^k$"] + [e(3 ** k) for k in ks] + ["$\\dots$", "$3^{40}$"],
              ["reste"] + [e(pow(3, k, 8)) for k in ks] + ["$\\dots$", e(pow(3, 40, 8))]]
    vs = [(2, j + 1) for j, k in enumerate(ks) if k % 2 == 0]
    s = tab(lignes, [1.9] + [0.68] * 7, 0.52, verts=vs, fv=[(2, 7)], col0=True)
    s += legende("reste de $3^k$ par $8$ ; $3^2 = 9 \\equiv 1\\ [8]$ : les restes alternent $1$, $3$ ;\\\\"
                 "exposant $40$ pair : reste $1$", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    q, r = divmod(-23, 7)
    POINTS["c2"] = (q, r, 23 % 7)
    s = horloge(7, 1.45, {r: VD, 23 % 7: OR}, {r: f"${r} \\equiv -23$", 23 % 7: f"${23 % 7} \\equiv 23$"})
    s += legende(f"$-23 = 7 \\times ({q}) + {r}$ : $-23$ et ${r}$ au même cran ;\\\\"
                 f"$23$ est au cran ${23 % 7}$, $-23$ au cran $7 - {23 % 7} = {r}$", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    s, L = table_etendu(25, 7)
    u = L[-1][2] % 25
    POINTS["c3"] = (L, u)
    s += legende(f"chaque ligne : $r = 25u + 7v$ ;\\\\$1 = 25 \\times {L[-1][1]} + 7 \\times ({L[-1][2]})$, "
                 f"et ${L[-1][2]} + 25 = {u}$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    vals = [pow(2, k, 11) for k in range(10)]
    POINTS["c4"] = vals
    textes = {k: f"$2^{{{20 + k}}} \\to {vals[k]}$" for k in (0, 1, 5, 8)}
    s = cycle(vals, 1.8, 2, (0, 1, 5, 8), textes, "flèche : $\\times 2$")
    s += legende("$2^{10} \\equiv 1\\ [11]$ : un tour complet en $10$ crans ;\\\\"
                 "on réduit l'exposant modulo $10$", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    _reset()
    inv = {}
    for a in range(1, 15):
        inv[a] = pow(a, -1, 15) if math.gcd(a, 15) == 1 else None
    POINTS["c5"] = inv
    lignes = []
    oranges, verts = [], []
    for bloc in (range(1, 8), range(8, 15)):
        lignes.append(["$a$"] + [e(a) for a in bloc])
        i = len(lignes)
        lignes.append(["inverse"] + [e(inv[a]) if inv[a] else "—" for a in bloc])
        for j, a in enumerate(bloc, start=1):
            if a == 6:
                oranges.append((i, j))
            elif inv[a]:
                verts.append((i, j))
    s = tab(lignes, [1.2] + [0.62] * 7, 0.5, verts=verts, oranges=oranges, entetes=(0, 2), col0=True)
    s += legende("— : pas d'inverse modulo $15$ ; il en faut $a \\wedge 15 = 1$ ;\\\\"
                 "$6 \\wedge 15 = 3$ : $6$ n'a pas d'inverse", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : l'inverse de 12 modulo 29
def x1_corrige():
    _reset()
    POINTS["x1"] = [(d, 29 % d) for d in (2, 3, 5)]
    lignes = [["$d$ premier", "$d^2$", "$d$ divise $29$ ?"],
              ["$2$", "$4 \\le 29$", "non : $29$ est impair"],
              ["$3$", "$9 \\le 29$", "non : $2 + 9 = 11$"],
              ["$5$", "$25 \\le 29$", "non : finit par $9$"],
              ["$7$", "$49 > 29$", "inutile de tester"]]
    s = tab(lignes, [1.5, 1.4, 3.3], 0.52, verts=[(1, 2), (2, 2), (3, 2)], oranges=[(4, 1), (4, 2)])
    s += legende("aucun nombre premier $d$ avec $d^2 \\le 29$ ne divise $29$ :\\\\$29$ est premier", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    u, v0, v1 = 0.17, -1.5, 38.5
    xc = lambda v: (v - v0) * u
    q, r = divmod(29, 12)
    POINTS["x2"] = (q, r)
    s = axe_gradue(0, xc(v1), 0, [xc(v) for v in (0, 12, 24, 36)], [xc(v) for v in range(1, 38) if v % 12])
    s += pt((xc(12 * q), 0), VD, 0.085)
    s += pt((xc(29), 0), OR, 0.085)
    for v in (0, 12, 24, 36):
        s += noeud(xc(v), -0.14, e(v), LG, "north")
    s += noeud(xc(29), -0.14, "$29$", LO, "north")
    s += noeud(xc(24), -0.62, f"$12 \\times {q}$", LV, "north")
    s += noeud(xc(36), -0.62, f"$12 \\times {q + 1}$", LN, "north")
    s += trait((xc(24), 0.12), (xc(24), 0.62), PROJV)
    s += trait((xc(29), 0.12), (xc(29), 0.62), PROJV)
    s += cote(xc(24), xc(29), 0.55, f"$r = {r}$", LV, VD)
    s += legende(f"$12 \\times {q} \\le 29 < 12 \\times {q + 1}$ : $q = {q}$ et $r = 29 - 24 = {r}$", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    s, L = table_etendu(29, 12)
    POINTS["x3"] = L
    s += legende(f"chaque ligne : $r = 29u + 12v$ ;\\\\dernière ligne : $u = {L[-1][1]}$ et $v = {L[-1][2]}$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    lignes = [["descente", "remontée"],
              ["$29 = 2 \\times 12 + 5$", "$1 = 5 \\times 29 - 12 \\times 12$"],
              ["$12 = 2 \\times 5 + 2$", "$1 = 5 \\times 5 - 2 \\times 12$"],
              ["$5 = 2 \\times 2 + 1$", "$1 = 5 - 2 \\times 2$"]]
    POINTS["x4"] = [(29, 2, 12, 5), (12, 2, 5, 2), (5, 2, 2, 1), (5, 29, -12, 12), (5, 5, -2, 12), (1, 5, -2, 2)]
    s = tab(lignes, [2.4, 2.6], 0.55, fv=[(1, 1)])
    s += fleche([(-0.3, -0.68), (-0.3, -2.08)], ARB)
    s += fleche([(tab.w + 0.3, -2.08), (tab.w + 0.3, -0.68)], ARV)
    s += legende("descente : les divisions ;\\\\remontée, de bas en haut :\\\\on remplace $2$, puis $5$", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    _reset()
    lignes = [["$k$", "$x$", "$y$", "$29x + 12y$"]]
    res = []
    for k in (-1, 0, 1, 2):
        x, y = 5 + 12 * k, -12 - 29 * k
        res.append(29 * x + 12 * y)
        lignes.append([e(k), e(x), e(y), f"${29 * x} {'+' if 12 * y >= 0 else '-'} {abs(12 * y)} = {29 * x + 12 * y}$"])
    POINTS["x5"] = res
    s = tab(lignes, [0.8, 1.0, 1.1, 2.9], 0.5, fv=[(2, 1), (2, 2)], verts=[(i, 3) for i in range(1, 5)])
    s += legende("$x = 5 + 12k$, $y = -12 - 29k$ : on retrouve toujours $1$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    POINTS["x6"] = (pow(12, 2, 29), pow(12, 11, 29), pow(12, 2027, 29), divmod(2027, 28))
    lignes = [["puissance", "réduction", "reste"],
              ["$12^2$", "$144 = 4 \\times 29 + 28$", "$28 \\equiv -1$"],
              ["$12^{11}$", "$\\left(12^2\\right)^5 \\times 12 \\equiv -12$", e(pow(12, 11, 29))],
              ["$12^{2027}$", "$2027 = 28 \\times 72 + 11$", e(pow(12, 2027, 29))]]
    s = tab(lignes, [1.4, 2.8, 1.2], 0.55, fv=[(3, 2)], verts=[(2, 2)])
    s += legende("Fermat : $12^{28} \\equiv 1\\ [29]$, l'exposant se réduit modulo $28$", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    vals = [pow(12, k, 29) for k in range(4)]
    POINTS["x7"] = vals
    s = cycle(vals, 1.3, 12, (0, 2), {2: "$28 \\equiv -1$", 3: "$17 \\equiv -12$"})
    s += legende("flèche : $\\times 12$ ; cycle de longueur $4$, qui divise $28$ ;\\\\"
                 "$14 = 4 \\times 3 + 2$, donc $12^{14} \\equiv 12^2 \\equiv -1\\ [29]$", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    _reset()
    lignes = [["$x$", "$12x$", "reste par $29$"]]
    res = []
    for x in (-2, 27, 56, 5, 17):
        res.append((x, 12 * x % 29))
        lignes.append([e(x), e(12 * x), e(12 * x % 29)])
    POINTS["x8"] = res
    s = tab(lignes, [1.0, 1.2, 1.9], 0.5, fv=[(i, 2) for i in (1, 2, 3)], oranges=[(4, 2), (5, 2)])
    s += legende("$x = 27 + 29k$ : toujours le reste $5$ ;\\\\$x = 5$ ou $x = 17$ ne conviennent pas", LV)
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
