# -*- coding: utf-8 -*-
r"""Figures du quiz « Compléments de calcul algébrique et de trigonométrie » (MPSI, notion 459).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Changement d'indice, restes de 13^n ± 2^n, coefficients du binôme, sommes usuelles, couples d'indices d'une somme
double, droites de systèmes 2 × 2, pivot d'un système 3 × 3, tableau de signes, partie entière et valeur absolue
sur la droite réelle, cercles trigonométriques, formules de duplication, équations sur le cercle ; épreuve :
f(x) = cos x − sin x = √2 cos(x + π/4) (courbe, maximum, équations, inéquation, cône de pentes ± √2, somme).
Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS). Énoncés sans vert ni réponse ;
corrigés complétés en vert foncé ; aucun texte sur un trait.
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


# ---------------------------------------------------------------- la fonction de l'épreuve
def f_ep(x):
    return math.cos(x) - math.sin(x)


# ================================================================ quiz 1 : sommes et produits
def a1_corrige():
    _reset()
    ks = [0, 1, 2]
    POINTS["a1"] = [k + 2 for k in ks]
    lignes = [["$k$"] + [f"${k}$" for k in ks] + ["$\\cdots$", "$n$"],
              ["$j = k + 2$"] + [f"${k + 2}$" for k in ks] + ["$\\cdots$", "$n + 2$"],
              ["terme"] + [f"$\\dfrac{{1}}{{{k + 2}}}$" for k in ks] + ["$\\cdots$", "$\\dfrac{1}{n + 2}$"]]
    s = grille(lignes, [2.0, 0.95, 0.95, 0.95, 0.95, 1.45], [0.5, 0.5, 0.95],
               verts=[(0, 1), (1, 1), (0, 5), (1, 5)], entete_col=True)
    s += legende("en vert, les bornes : $k = 0$ donne $j = 2$,\\\\et $k = n$ donne $j = n + 2$", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    rows = [(n, 13 ** n + 2 ** n, (13 ** n + 2 ** n) % 11, 13 ** n - 2 ** n, (13 ** n - 2 ** n) % 11) for n in range(1, 5)]
    POINTS["a2"] = rows
    lignes = [["$n$", "$13^n + 2^n$", "reste\\\\par $11$", "$13^n - 2^n$", "reste\\\\par $11$"]]
    for r in rows:
        lignes.append([f"${r[0]}$", f"${mil(r[1])}$", f"${r[2]}$", f"${mil(r[3])}$", f"${r[4]}$"])
    s = grille(lignes, [0.8, 1.9, 1.3, 1.9, 1.3], [0.85] + [0.5] * 4,
               verts=[(i, 4) for i in range(1, 5)], oranges=[(1, 1)] + [(i, 2) for i in range(1, 5)])
    s += legende("$n = 1$ : $15$ n'est pas divisible par $11$ (reste $4$)", LO)
    s += legende("en vert : $13^n - 2^n$ est toujours un multiple de $13 - 2 = 11$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    co = [math.comb(5, k) * 2 ** k for k in range(6)]
    POINTS["a3"] = co
    lignes = [["$k$"] + [f"${k}$" for k in range(6)],
              ["$\\binom{5}{k}$"] + [f"${math.comb(5, k)}$" for k in range(6)],
              ["$2^k$"] + [f"${2 ** k}$" for k in range(6)],
              ["coefficient\\\\de $x^k$"] + [f"${c}$" for c in co]]
    s = grille(lignes, [2.2] + [0.8] * 6, [0.5, 0.7, 0.5, 0.85], verts=[(i, 4) for i in range(4)], entete_col=True)
    s += legende("en vert, $k = 3$ : $\\binom{5}{3} \\times 2^3 = 10 \\times 8 = 80$", LV)
    s += legende(f"contrôle : $1 + 10 + 40 + 80 + 80 + 32 = {sum(co)} = 3^5$", LN)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    POINTS["a4"] = [(sum(4 * k - 1 for k in range(1, n + 1)), sum(3 ** k for k in range(1, n + 1)),
                     sum(math.comb(n, k) * 2 ** k for k in range(n + 1)),
                     sum(math.log(k / (k - 1)) for k in range(2, n + 1))) for n in range(2, 12)]
    lignes = [["somme", "outil", "valeur"],
              ["$\\sum_{k=1}^{n} (4k - 1)$", "linéarité", "$n(2n + 1)$"],
              ["$\\sum_{k=1}^{n} 3^k$", "somme\\\\géométrique", "$\\dfrac{3^{n+1} - 3}{2}$"],
              ["$\\sum_{k=0}^{n} \\binom{n}{k} 2^k$", "binôme : $(2 + 1)^n$", "$3^n$"],
              ["$\\sum_{k=2}^{n} \\ln\\dfrac{k}{k - 1}$", "télescopage", "$\\ln n$"]]
    s = grille(lignes, [2.9, 3.2, 2.2], [0.5, 0.7, 0.95, 0.7, 0.95], verts=[(i, 2) for i in range(1, 5)],
               entete_col=True)
    s += legende("télescopage : $(\\ln 2 - \\ln 1) + (\\ln 3 - \\ln 2) + \\cdots$\\\\"
                 "$+ (\\ln n - \\ln(n - 1)) = \\ln n - \\ln 1 = \\ln n$", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

N_A5 = 4


def a5(cor):
    n = N_A5
    s = repere_q(0, n + 0.6, 0, n + 0.6, 0.9, 0.9, 1, 1, list(range(1, n + 1)), list(range(1, n + 1)))
    s += noms_axes("$i$", "$j$")
    if cor:
        s += seg((0.45, 0.45), (n + 0.45, n + 0.45), DROITEO)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if not cor:
                coul = BL
            else:
                coul = VD if i < j else (OR if i == j else "otMuted!70")
            s += point(i, j, coul, 0.1)
    inf = sum(1 for i in range(1, n + 1) for j in range(1, n + 1) if i < j)
    eg = sum(1 for i in range(1, n + 1) for j in range(1, n + 1) if i == j)
    POINTS["a5"] = (inf, eg)
    if cor:
        s += legende(f"en vert : $i < j$, ${inf}$ couples ; en orange : $i = j$, ${eg}$ couples", LV)
        s += legende(f"$i \\le j$ : ${inf} + {eg} = {inf + eg} = \\dfrac{{4 \\times 5}}{{2}}$ ; $i < j$ : ${inf} = \\dfrac{{4 \\times 3}}{{2}}$", LN)
    else:
        s += legende("chaque point est un couple $(i, j)$,\\\\avec $1 \\le i \\le 4$ et $1 \\le j \\le 4$", LN)
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ================================================================ quiz 2 : systèmes et inégalités
def cramer(a, b, e, c, d, g):
    """Solution de ax + by = e, cx + dy = g (fractions)."""
    det = Fr(a * d - b * c)
    return (Fr(e * d - b * g) / det, Fr(a * g - e * c) / det)


def b1_corrige():
    sol = cramer(1, 2, 7, 3, -1, 7)
    POINTS["b1"] = sol
    xs, ys = float(sol[0]), float(sol[1])
    s = repere_q(-0.5, 5.5, -1.5, 4.5, 0.82, 0.82, 1, 1, [1, 2, 3, 4, 5], [1, 2, 3, 4],
                 vx=[(xs, LV)], vy=[(ys, LV)])
    s += courbe(lambda x: (7 - x) / 2, -0.5, 5.5, COURBE)
    s += courbe(lambda x: 3 * x - 7, -0.5, 5.5, DROITE)
    s += seg((xs, ys), (xs, -1.5), PROJV) + seg((xs, ys), (-0.5, ys), PROJV)
    s += point(xs, ys, VD, 0.1)
    s += noms_axes("$x$", "$y$")
    s += cles([(COURBE, "$x + 2y = 7$"), (DROITE, "$3x - y = 7$")])
    s += legende("en vert : le seul point commun, $(3, 2)$", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    d1 = lambda x: (2 * x - 4) / 3  # noqa: E731
    d2 = lambda x: (4 * x + 1) / 6  # noqa: E731
    POINTS["b2"] = (Fr(2, 3), Fr(4, 6), Fr(-4, 3), Fr(1, 6), Fr(1, 6) - Fr(-4, 3))
    s = repere_q(-1, 5, -2.4, 3.4, 0.8, 0.8, 1, 1, [1, 2, 3, 4, 5], [1, 2, 3])
    s += courbe(d1, -1, 5, COURBE) + courbe(d2, -1, 5, DROITE)
    xc = 1.5
    p, q = (X(xc), Y(d1(xc)) + 0.07), (X(xc), Y(d2(xc)) - 0.07)
    s += fleche([p, q], f"{OR},line width=0.9pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}")
    s += noms_axes("$x$", "$y$")
    s += cles([(COURBE, "$2x - 3y = 4$"), (DROITE, "$-4x + 6y = 1$")])
    s += legende("même pente $\\frac{2}{3}$, écart vertical constant $\\frac{3}{2}$", LO)
    s += legende("droites parallèles distinctes : aucune solution", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    import itertools as _it
    sols = [(x, y, z) for x, y, z in _it.product(range(-5, 6), repeat=3)
            if x + y + z == 2 and 2 * x - y + z == 5 and x + 2 * y - z == -3]
    POINTS["b3"] = sols
    lignes = [["opération", "système obtenu"],
              ["départ", "$x + y + z = 2$\\\\$2x - y + z = 5$\\\\$x + 2y - z = -3$"],
              ["$L_2 \\leftarrow L_2 - 2L_1$\\\\$L_3 \\leftarrow L_3 - L_1$", "$-3y - z = 1$\\\\$y - 2z = -5$"],
              ["$L_3 \\leftarrow 3L_3 + L_2$", "$-7z = -14$"],
              ["remontée", "$z = 2$, $y = -1$, $x = 1$"]]
    s = grille(lignes, [3.1, 4.0], [0.5, 1.35, 0.95, 0.5, 0.5], verts=[(3, 1), (4, 1)], entete_col=True)
    s += legende("système triangulaire : on lit $z$, puis on remonte", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    q = lambda x: (5 - x) / (x - 2)  # noqa: E731
    POINTS["b4"] = [q(v) <= 0 for v in (0, 1.9, 2.1, 4.9, 5, 5.1, 9)]
    s = tabsignes(["$-\\infty$", "$2$", "$5$", "$+\\infty$"],
                  [("$5 - x$", ["+", "t", "+", "z", "-"], None),
                   ("$x - 2$", ["-", "z", "+", "t", "+"], None),
                   ("$\\dfrac{5 - x}{x - 2}$", ["-", "d", "+", "z", "-"], None)],
                  c0=2.3, pas=1.6, hs=[0.6, 0.6, 0.6, 0.95], verts=[(3, 0), (3, 3), (3, 4)])
    s += legende("en vert : quotient négatif ou nul ;\\\\$2$ exclu (double barre), $5$ inclus (quotient nul)", LV)
    s += legende("$S = \\left]-\\infty\\,;2\\right[ \\cup \\left[5\\,;+\\infty\\right[$", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    _reset()
    POINTS["b5"] = (math.floor(-3.2), [v / 10 for v in range(20, 70) if abs(v / 10 - 4) <= 1])
    k = 1.6
    xa = lambda v: (v + 5.4) * k  # noqa: E731
    xb = lambda v: (v - 1.6) * k  # noqa: E731
    yh = 2.1
    s = axe_gradue(0, xa(-1.5), yh, [xa(v) for v in (-5, -4, -3, -2)], [])
    for v in (-5, -4, -3, -2):
        s += noeud(xa(v), yh - 0.26, f"${v}$", LG, "north")
    s += intervalle(xa(-4), xa(-3), yh, "f", "o")
    s += pt((xa(-3.2), yh), BL, 0.08)
    s += etiq(xa(-3.2), yh, "$-3{,}2$", LN, ["north", "north west"], 0.14, cm=True)
    s += axe_gradue(0, xb(6.5), 0, [xb(v) for v in (2, 3, 4, 5, 6)], [])
    for v in (2, 3, 4, 5, 6):
        s += noeud(xb(v), -0.26, f"${v}$", LG, "north")
    s += intervalle(xb(3), xb(5), 0, "f", "f")
    s += pt((xb(4), 0), BL, 0.08)
    s += cote(xb(3), xb(4), 0.5, "$1$", LO) + cote(xb(4), xb(5), 0.5, "$1$", LO)
    s += legende("en haut : $-4 \\le -3{,}2 < -3$, donc $\\lfloor -3{,}2 \\rfloor = -4$", LV)
    s += legende("en bas : $|x - 4| \\le 1$, à distance au plus $1$ de $4$ : $x \\in [3\\,;5]$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : trigonométrie
def c1_corrige():
    _reset()
    R = 2.0
    t = 23 * PI / 6 - 4 * PI
    POINTS["c1"] = (t, math.cos(23 * PI / 6))
    s = cercle_u(R)
    p1, p2 = Mc(PI / 6, R), Mc(t, R)
    s += trait(p1, p2, POINTILLE)
    s += pt(p1, BL) + pt(p2, VD, 0.085) + pt((p1[0], 0), VD, 0.065)
    s += lab_c(PI / 6, R, "$M\\left(\\dfrac{\\pi}{6}\\right)$", LN)
    s += lab_c(t, R, "$M\\left(\\dfrac{23\\pi}{6}\\right)$", LV)
    s += etiq(p1[0], 0, "$\\dfrac{\\sqrt{3}}{2}$", LV, ["south west", "north west"], 0.08, cm=True)
    s += legende("$\\dfrac{23\\pi}{6} = 4\\pi - \\dfrac{\\pi}{6}$ : deux tours complets, puis $-\\dfrac{\\pi}{6}$", LV)
    s += legende("même abscisse que $M\\left(\\dfrac{\\pi}{6}\\right)$ : $\\cos\\dfrac{23\\pi}{6} = \\dfrac{\\sqrt{3}}{2}$", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    _reset()
    R, t = 2.0, 0.8
    POINTS["c2"] = (math.cos(PI - t), -math.cos(t))
    p, q = Mc(t, R), Mc(PI - t, R)
    s = cercle_u(R)
    s += trait(q, p, POINTILLE)
    s += trait(p, (p[0], 0), PROJN) + trait(q, (q[0], 0), PROJV)
    s += pt(p, BL) + pt(q, VD, 0.085) + pt((p[0], 0), BL, 0.065) + pt((q[0], 0), VD, 0.065)
    s += lab_c(t, R, "$M(x)$", LN) + lab_c(PI - t, R, "$M(\\pi - x)$", LV)
    s += etiq(p[0], 0, "$\\cos x$", LN, ["south", "south west", "south east"], 0.1, cm=True)
    s += etiq(q[0], 0, "$-\\cos x$", LV, ["south", "south east", "south west"], 0.1, cm=True)
    s += legende("symétrie d'axe $(Oy)$ : abscisse opposée", LV)
    s += legende("$\\cos(\\pi - x) = -\\cos x$ et $\\sin(\\pi - x) = \\sin x$", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    sa = Fr(1, 3)
    c2 = 1 - sa ** 2
    POINTS["c3"] = [c2 - sa ** 2, 2 * c2 - 1, 1 - 2 * sa ** 2, 1 - sa ** 2]
    lignes = [["formule", "ce qu'il faut", "calcul"],
              ["$\\cos^2 a - \\sin^2 a$", "$\\cos^2 a = 1 - \\dfrac{1}{9}$", "$\\dfrac{8}{9} - \\dfrac{1}{9} = \\dfrac{7}{9}$"],
              ["$2\\cos^2 a - 1$", "$\\cos^2 a = \\dfrac{8}{9}$", "$2 \\times \\dfrac{8}{9} - 1 = \\dfrac{7}{9}$"],
              ["$1 - 2\\sin^2 a$", "$\\sin a$ seulement", "$1 - 2 \\times \\dfrac{1}{9} = \\dfrac{7}{9}$"],
              ["$1 - \\sin^2 a$", "c'est $\\cos^2 a$,\\\\pas $\\cos(2a)$", "$\\dfrac{8}{9}$ : faux"]]
    s = grille(lignes, [2.4, 3.0, 3.2], [0.5, 0.95, 0.95, 0.95, 0.95],
               verts=[(3, 0), (3, 1), (3, 2)], oranges=[(4, 0), (4, 1), (4, 2)], entete_col=True)
    s += legende("les trois formules donnent $\\dfrac{7}{9}$ ;\\\\la troisième n'utilise que $\\sin a$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [("$\\cos x = -\\dfrac{\\sqrt{3}}{2}$", [Fr(5, 6), Fr(7, 6)]),
      ("$\\sin x = -\\dfrac{\\sqrt{2}}{2}$", [Fr(5, 4), Fr(7, 4)]),
      ("$\\tan x = 1$", [Fr(1, 4), Fr(5, 4)]),
      ("$\\cos(2x) = -1$", [Fr(1, 2), Fr(3, 2)])]


def c4_corrige():
    _reset()
    R = 1.1
    centres = [(0, 0), (4.1, 0), (0, -5.2), (4.1, -5.2)]
    POINTS["c4"] = [sols for _, sols in C4]
    s = ""
    for (titre, sols), c in zip(C4, centres):
        s += cercle_u(R, c, O=False)
        s += noeud(c[0], c[1] + 2.15, titre, LN, "south")
    cx, cy = centres[0]
    s += trait((cx - R * R3 / 2, cy - 1.12 * R), (cx - R * R3 / 2, cy + 1.12 * R), DROITEO)
    cx, cy = centres[1]
    s += trait((cx - 1.12 * R, cy - R * math.sqrt(2) / 2), (cx + 1.12 * R, cy - R * math.sqrt(2) / 2), DROITEO)
    c = centres[2]
    s += trait(Mc(5 * PI / 4, 1.18 * R, c), Mc(PI / 4, 1.18 * R, c), DROITEO)
    for (titre, sols), c in zip(C4, centres):
        for q in sols:
            s += pt(Mc(float(q) * PI, R, c), VD, 0.085)
    for (titre, sols), c in zip(C4, centres):
        for q in sols:
            if q.denominator == 2:
                x_, y_ = Mc(float(q) * PI, R, c)
                cote_ = "north east" if q == Fr(1, 2) else "south east"
                s += etiq(x_, y_, pi_t(q), LV, [cote_, "east"], 0.12, cm=True)
            else:
                s += lab_c(float(q) * PI, R, pi_t(q), LV, c)
    s += legende("en vert : les solutions dans $\\left[0\\,;2\\pi\\right[$ ;\\\\en bas à droite, $2x \\equiv \\pi\\ [2\\pi]$ donne $x \\equiv \\frac{\\pi}{2}\\ [\\pi]$", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

X5 = [
    ("$\\cos(2x) = 1 - 2\\sin^2 x$", "$\\cos^2 x - \\sin^2 x$\\\\avec $\\cos^2 x = 1 - \\sin^2 x$", True, "vraie"),
    ("$\\sin(a + b) = \\sin a + \\sin b$", "$a = b = \\frac{\\pi}{2}$ :\\\\$0 \\ne 2$", False, "fausse"),
    ("$2\\sin a\\cos b =$\\\\$\\sin(a + b) + \\sin(a - b)$", "somme des deux\\\\formules d'addition", True, "vraie"),
    ("$\\tan(x + \\pi) = \\tan x$", "$\\tan$ est\\\\$\\pi$-périodique", True, "vraie"),
    ("$\\cos\\left(x - \\frac{\\pi}{2}\\right) = -\\sin x$", "c'est $\\sin x$ ;\\\\$x = \\frac{\\pi}{2}$ donne $1$", False, "fausse"),
]


def c5_corrige():
    _reset()
    POINTS["c5"] = [ok for _, _, ok, _ in X5]
    return fig(verdicts(X5, [3.6, 3.6, 1.45], [0.5] + [0.9] * 5))


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : f(x) = cos x − sin x = √2 cos(x + π/4)
R2 = math.sqrt(2)


def ex_enonce():
    _reset()
    R = 2.6
    POINTS["ex"] = [(round(math.cos(t), 6), round(math.sin(t), 6)) for t in (PI / 4, 3 * PI / 4)]
    L = 1.2 * R
    s = f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(-L)},0) -- ({f(L)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,-0.3) -- (0,{f(L)});\n"
    CTX["axes_segs"] += [((-L, 0), (L, 0)), ((0, -0.3), (0, L))]
    s += arc_c(0, PI, R, f"{BL},line width=1pt")
    s += noeud(-0.05, -0.05, "$O$", LG, "north east")
    s += pt((R, 0), BL, 0.06) + pt((0, R), BL, 0.06)
    s += etiq(R, 0, "$1$", LG, ["south east", "south"], 0.08, cm=True)
    s += etiq(0, R, "$1$", LG, ["north west", "north east"], 0.08, cm=True)
    p1, p3 = Mc(PI / 4, R), Mc(3 * PI / 4, R)
    s += trait(p1, (p1[0], 0), POINTILLE) + trait(p3, (p3[0], 0), POINTILLE) + trait(p3, p1, POINTILLE)
    s += pt(p1, BL, 0.085) + pt(p3, BL, 0.085)
    s += lab_c(PI / 4, R, "$M\\left(\\dfrac{\\pi}{4}\\right)$", LN)
    s += lab_c(3 * PI / 4, R, "$M\\left(\\dfrac{3\\pi}{4}\\right)$", LN)
    s += etiq(p1[0], 0, "$\\dfrac{\\sqrt{2}}{2}$", LG, ["south"], 0.08, cm=True)
    s += etiq(p3[0], 0, "$-\\dfrac{\\sqrt{2}}{2}$", LG, ["south"], 0.08, cm=True)
    s += etiq(0, p1[1], "$\\dfrac{\\sqrt{2}}{2}$", LG, ["south west", "south east"], 0.08, cm=True)
    s += legende("rappel : $M(\\theta)$ a pour coordonnées $(\\cos\\theta, \\sin\\theta)$", LN)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    sol = cramer(1, 1, 0, -1, 1, -2)
    POINTS["x1"] = sol
    xs, ys = float(sol[0]), float(sol[1])
    s = repere_q(-1.5, 2.6, -2.6, 1.6, 1.0, 1.0, 1, 1, [-1, 0, 1, 2], [-2, -1, 0, 1], vx=[(xs, LV)], vy=[(ys, LV)])
    s += courbe(lambda a: -a, -1.5, 2.6, COURBE)
    s += courbe(lambda a: a - 2, -1.5, 2.6, DROITE)
    s += seg((xs, ys), (xs, -2.6), PROJV) + seg((xs, ys), (-1.5, ys), PROJV)
    s += point(xs, ys, VD, 0.1)
    s += noms_axes("$a$", "$b$")
    s += cles([(COURBE, "$a + b = 0$"), (DROITE, "$-a + b = -2$")])
    s += legende("en vert : le point commun $(a, b) = (1, -1)$", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    POINTS["x2"] = (math.hypot(1, -1), math.atan2(-1, 1))
    s = repere_q(-0.3, 1.75, -1.75, 0.45, 2.1, 2.1, 1, 1, [1], [-1], vx=[(1, LV)], vy=[(-1, LV)])
    s += arc_c(-PI / 2, 0, X(R2), POINTILLE)
    s += seg((1, -1), (1, -1.75), PROJV) + seg((1, -1), (-0.3, -1), PROJV)
    s += arc_c(-PI / 4, 0, 0.75, "otMuted,line width=0.8pt")
    s += fleche([(0, 0), P(1, -1)], ARV)
    s += noeud(1.0 * math.cos(-PI / 8), 1.0 * math.sin(-PI / 8), "$\\varphi$", LG)
    s += etiq(X(0.5), Y(-0.5), "$\\sqrt{2}$", LV, ["south west", "west"], 0.12, cm=True)
    s += legende("longueur $\\sqrt{1 + 1} = \\sqrt{2}$ ; $\\cos\\varphi = \\dfrac{\\sqrt{2}}{2}$ et $\\sin\\varphi = -\\dfrac{\\sqrt{2}}{2}$,"
                 "\\\\donc $\\varphi = -\\dfrac{\\pi}{4}$ et $f(x) = \\sqrt{2}\\cos\\left(x + \\dfrac{\\pi}{4}\\right)$", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    xs = [i * 2 * PI / 4000 for i in range(4001)]
    POINTS["x3"] = (max(f_ep(x) for x in xs), f_ep(7 * PI / 4), 2.0)
    s = repere_q(-0.2, 2 * PI + 0.2, -1.8, 2.3, 1.05, 0.95, PI / 4, 1, [], [0, 2])
    s += gy(R2, "$\\sqrt{2}$", LV)
    for q in (Fr(0), Fr(1, 2), Fr(1), Fr(3, 2), Fr(2)):
        s += gx(float(q) * PI, pi_t(q), LG)
    s += gx(7 * PI / 4, pi_t(Fr(7, 4)), LV)
    s += seg((-0.2, 2), (2 * PI + 0.2, 2), DROITEO)
    s += seg((-0.2, R2), (2 * PI + 0.2, R2), PROJV)
    s += courbe(f_ep, 0, 2 * PI, COURBE, n=400)
    s += seg((7 * PI / 4, R2), (7 * PI / 4, -1.8), PROJV)
    s += point(7 * PI / 4, R2, VD, 0.1)
    s += cles([(COURBE, "$y = f(x)$"), (PROJV, "$y = \\sqrt{2}$"), (DROITEO, "$y = 2$")])
    s += legende("en vert : le maximum $\\sqrt{2}$, atteint en $\\dfrac{7\\pi}{4}$", LV)
    s += legende("en orange : $2$ majore $f$ sans être atteint", LO)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()

SOL4 = {R2: [Fr(7, 4)], 1: [Fr(0), Fr(3, 2)], 0: [Fr(1, 4), Fr(5, 4)], -1: [Fr(1, 2), Fr(1)]}
NOM4 = {R2: "$y = \\sqrt{2}$", 1: "$y = 1$", -1: "$y = -1$"}


def x4_corrige():
    for kk, sols in SOL4.items():
        assert all(abs(f_ep(float(q) * PI) - kk) < 1e-12 for q in sols)
    POINTS["x4"] = SOL4
    s = repere_q(-0.15, 2 * PI + 0.15, -1.8, 1.9, 1.05, 1.15, PI / 4, 1, [], [0, 1])
    for kk in (R2, 1, -1):
        s += seg((-0.15, kk), (2 * PI + 0.15, kk), DROITEO)
        s += noeud(X(2 * PI + 0.15) + 0.12, Y(kk), NOM4[kk], LO, "west")
    s += courbe(f_ep, 0, 2 * PI, COURBE, n=400)
    tout = sorted((q, kk) for kk, sols in SOL4.items() for q in sols)
    for q, kk in tout:
        s += seg((float(q) * PI, kk), (float(q) * PI, -1.8), PROJV)
    for q, kk in tout:
        s += point(float(q) * PI, kk, VD, 0.09)
        s += gx(float(q) * PI, pi_t(q), LV)
    s += legende("en vert : les solutions, lues sous le graphique ;\\\\$f(x) = 0$ se lit sur l'axe des abscisses", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    _reset()
    R = 2.0
    xs = [i * 2 * PI / 8000 for i in range(8000)]
    POINTS["x5"] = [x for x in xs if f_ep(x) >= 1 - 1e-12]
    s = cercle_u(R)
    s += arc_c(-PI / 2, 0, R, ARCV)
    A, B = Mc(0, R), Mc(-PI / 2, R)
    s += trait(A, B, DROITEO)
    s += trait((0, 0), Mc(-PI / 4, R), POINTILLE)
    s += pt(A, VD, 0.09) + pt(B, VD, 0.09) + pt(Mc(-PI / 4, R), BL, 0.08)
    s += lab_c(0, R, "$M(0)$", LV)
    s += lab_c(-PI / 2, R, "$M\\left(\\dfrac{3\\pi}{2}\\right)$", LV)
    s += lab_c(-PI / 4, R, "$M\\left(\\dfrac{7\\pi}{4}\\right)$", LN)
    s += legende("arc vert : $\\cos\\left(x + \\dfrac{\\pi}{4}\\right) \\ge \\dfrac{\\sqrt{2}}{2}$, centré sur $M\\left(\\dfrac{7\\pi}{4}\\right)$", LV)
    s += legende("dans $\\left[0\\,;2\\pi\\right[$ : $x = 0$ et $x \\in \\left[\\dfrac{3\\pi}{2}\\,;2\\pi\\right[$", LV)
    s += legende("corde orange : les deux points où $f(x) = 1$", LO)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    x0 = 5 * PI / 4
    pente = -R2 * math.sin(x0 + PI / 4)
    POINTS["x6"] = (f_ep(x0), pente)
    h = 1.9
    dx = h / R2
    s = repere_q(-0.15, 2 * PI + 0.15, -h, h, 1.05, 1.0, PI / 4, 1, [], [0, 1])
    zone = ""
    for sg in (1, -1):
        zone += (f"\\fill[otOrange!16] ({f(X(x0))},{f(Y(0))}) -- ({f(X(x0 - dx))},{f(Y(sg * h))}) -- "
                 f"({f(X(x0 + dx))},{f(Y(sg * h))}) -- cycle;\n")
    s = zone + s
    s += seg((x0 - dx, -h), (x0 + dx, h), DROITEO) + seg((x0 - dx, h), (x0 + dx, -h), DROITEO)
    s += courbe(f_ep, 0, 2 * PI, COURBE, n=400)
    s += point(x0, 0, VD, 0.1)
    s += etiq(X(x0), Y(0), "$A$", LV, ["north", "south", "south west", "north east"], 0.12, cm=True)
    for q in (Fr(1, 2), Fr(1), Fr(2)):
        s += gx(float(q) * PI, pi_t(q), LG)
    s += gx(x0, pi_t(Fr(5, 4)), LV)
    s += legende("en $A\\left(\\dfrac{5\\pi}{4}, 0\\right)$, la courbe a pour pente $\\sqrt{2}$ :\\\\elle touche une droite orange", LV)
    s += legende("droites de pentes $\\sqrt{2}$ et $-\\sqrt{2}$ issues de $A$ : la courbe\\\\n'entre jamais dans les zones orange", LO)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()

VAL7 = ["1", "0", "-1", "-\\sqrt{2}", "-1", "0", "1", "\\sqrt{2}"]


def x7_corrige():
    _reset()
    carres = [round(f_ep(k * PI / 4) ** 2, 9) for k in range(8)]
    tot = sum(round(f_ep(k * PI / 4) ** 2, 9) for k in range(43))
    POINTS["x7"] = (carres, tot)
    lignes = [["$k$"] + [f"${k}$" for k in range(8)] + ["total"],
              ["$f\\left(\\dfrac{k\\pi}{4}\\right)$"] + [f"${v}$" for v in VAL7] + ["$0$"],
              ["carré"] + [f"${int(round(c))}$" for c in carres] + [f"${int(round(sum(carres)))}$"]]
    s = grille(lignes, [1.8, 0.74, 0.74, 0.74, 0.88, 0.74, 0.74, 0.74, 0.74, 1.0], [0.5, 0.95, 0.5],
               verts=[(2, 9), (2, 1), (2, 2), (2, 3)], oranges=[(1, 9)], entete_col=True)
    s += legende("de $k = 0$ à $k = 39$ : $5$ paquets de $8$, soit $5 \\times 8 = 40$", LN)
    s += legende("en vert : $k = 40, 41, 42$ redonnent $1 + 0 + 1 = 2$, donc $S = 42$", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("question 1 :\\\\solution unique", "$1 \\times 1 - 1 \\times (-1)$\\\\$= 2 \\ne 0$", True, "vraie"),
    ("le majorant $2$\\\\est atteint", "il faudrait $|\\cos x| = 1$\\\\et $|\\sin x| = 1$", False, "fausse"),
    ("maximum $\\sqrt{2}$ en $\\frac{7\\pi}{4}$", "$f\\left(\\frac{7\\pi}{4}\\right) = \\sqrt{2}\\cos 2\\pi$", True, "vraie"),
    ("$|f(x) - f(y)| \\le \\sqrt{2}\\,|x - y|$", "question 6", True, "vraie"),
    ("$f(x + \\pi) = f(x)$", "$f(x + \\pi) = -f(x)$", False, "fausse"),
]


def x8_corrige():
    _reset()
    POINTS["x8"] = [ok for _, _, ok, _ in X8]
    return fig(verdicts(X8, [3.5, 3.5, 1.5], [0.5, 0.9, 0.9, 0.7, 0.6, 0.6]))


FIGURES["x8_corrige"] = x8_corrige()
