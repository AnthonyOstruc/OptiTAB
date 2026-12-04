# -*- coding: utf-8 -*-
r"""Figures du quiz « Représenter algébriquement et graphiquement les fonctions » (mathématiques Seconde, notion 172).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Chaque courbe est tracée point par point à partir de sa fonction, coupée au cadre du quadrillage ; les points
d'intersection, les zéros et les solutions lus sur les figures sont calculés ici par dichotomie et exportés dans
POINTS (contrôlés par verif_quiz.py), de même que le tableau du balayage, obtenu en exécutant la boucle Python.
Tableaux de signes : signes au milieu des intervalles, 0 sur les traits, double barre pour une valeur interdite.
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

def tabsignes(vals, lignes, c0=2.3, pas=1.7, h=0.62, y0=0.0):
    """Tableau de signes : vals = ligne des x (extrémités comprises) ; lignes = (libellé, cases, style) où les
    cases alternent le signe sur chaque intervalle et la marque de chaque valeur intérieure (« z » : 0 sur un
    trait, « t » : trait seul, « d » : double barre d'une valeur interdite)."""
    n = len(vals)
    xs = [c0 + 0.5 + i * pas for i in range(n)]
    tot = xs[-1] + 0.5
    nl = 1 + len(lignes)
    trait = "otMuted,line width=0.5pt"
    s = f"\\fill[otNavy!8] (0,{f(y0)}) rectangle ({f(tot)},{f(y0 - h)});\n"
    for i in range(nl + 1):
        s += f"\\draw[{trait}] (0,{f(y0 - i * h)}) -- ({f(tot)},{f(y0 - i * h)});\n"
    for x in (0, c0, tot):
        s += f"\\draw[{trait}] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - nl * h)});\n"
    CTX["segs"] += [((0, y0), (tot, y0)), ((0, y0 - nl * h), (tot, y0 - nl * h))]
    s += noeud(c0 / 2, y0 - h / 2, "$x$", "cel,text=otNavy", garder=False)
    for x, v in zip(xs, vals):
        s += noeud(x, y0 - h / 2, v, "cel,text=otNavy", garder=False)
    for r, (lab, cases, st) in enumerate(lignes, start=1):
        ya, yb = y0 - r * h, y0 - (r + 1) * h
        yc = (ya + yb) / 2
        st = st or "cel"
        s += noeud(c0 / 2, yc, lab, st, garder=False)
        for j, c in enumerate(cases):
            if j % 2 == 0:
                k = j // 2
                s += noeud((xs[k] + xs[k + 1]) / 2, yc, "$+$" if c == "+" else "$-$", st, garder=False)
                continue
            xp = xs[j // 2 + 1]
            if c == "z":
                s += f"\\draw[{trait}] ({f(xp)},{f(ya)}) -- ({f(xp)},{f(yc + 0.18)});\n"
                s += f"\\draw[{trait}] ({f(xp)},{f(yc - 0.18)}) -- ({f(xp)},{f(yb)});\n"
                s += noeud(xp, yc, "$0$", st, garder=False)
            elif c == "t":
                s += f"\\draw[{trait}] ({f(xp)},{f(ya)}) -- ({f(xp)},{f(yb)});\n"
            else:
                for dx in (-0.035, 0.035):
                    s += f"\\draw[otInk,line width=0.6pt] ({f(xp + dx)},{f(ya)}) -- ({f(xp + dx)},{f(yb)});\n"
    return s


def droite_reels(v0, v1, k, y=0.0):
    """Droite des réels (cm) graduée aux entiers, de v0 à v1 ; rend aussi la conversion valeur → cm."""
    xx = lambda v: (v - v0) * k
    s = axe_gradue(xx(v0) - 0.5, xx(v1) + 0.7, y, [xx(v) for v in range(math.ceil(v0), math.floor(v1) + 1)], [])
    return s, xx


def demi_droite(xa, xb, y, fleche_g, fleche_d, coul=VD):
    deb = "{Stealth[length=2.6mm]}" if fleche_g else ""
    fin = "{Stealth[length=2.6mm]}" if fleche_d else ""
    fl = f",{deb}-{fin}" if (deb or fin) else ""
    CTX["segs"].append(((xa, y), (xb, y)))
    return f"\\draw[{coul},line width=2.4pt{fl}] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"


# ================================================================ quiz 1
fa1 = lambda x: 2 * x ** 2 - 5 * x + 1
POINTS["a1"] = {"image": fa1(-2), "termes": (2 * (-2) ** 2, -5 * (-2))}


def a1_corrige():
    _reset()
    t1, t2 = POINTS["a1"]["termes"]
    lignes = [["$x$", "$2x^2$", "$-5x$", "$+\\,1$", "$f(x)$"],
              ["$-2$", f"$2 \\times 4 = {t1}$", f"$+\\,{t2}$", "$+\\,1$", f"${fa1(-2)}$"]]
    styles = {(1, 4): CV}
    s = tableau(0, 0, [1.1, 2.3, 1.3, 1.1, 1.3], 0.62, lignes, styles, {(1, 4): "otGreen!14"})
    s += legende("$f(-2) = 2 \\times (-2)^2 - 5 \\times (-2) + 1 = 19$", xc=3.55)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

POINTS["a2"] = {"interdite": racine(lambda x: 2 * x - 7, 0, 0, 7)}


def a2_corrige():
    _reset()
    s, xx = droite_reels(0, 7, 0.9)
    v = POINTS["a2"]["interdite"]
    s += demi_droite(xx(0) - 0.4, xx(v) - 0.2, 0, True, False)
    s += demi_droite(xx(v) + 0.2, xx(7) + 0.45, 0, False, True)
    s += crochet(xx(v) - 0.2, 0, True, VD) + crochet(xx(v) + 0.2, 0, False, VD)
    s += noeud(xx(v), -0.26, nb(v), LOw, "north")
    s += noeud(xx(v), 0.26, "valeur interdite", LO, "south")
    s += noeud(xx(0), -0.26, "$0$", "legG" + W, "north") + noeud(xx(7), -0.26, "$7$", "legG" + W, "north")
    s += legende("$2x - 7 = 0 \\iff x = 3{,}5$ : $\\mathbb{R} \\setminus \\{3{,}5\\}$", xc=xx(3.5))
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

ga3 = lambda x: x ** 2 + 4 * x - 1
POINTS["a3"] = {"k": ga3(-3)}


def a3_corrige():
    s = repere((-5.5, 1.5, -5.5, 5.5), 0.8, 0.55, 1, 1)
    s += courbe(ga3, -5.5, 1.5, TRAIT)
    s += proj_x(-3, ga3(-3))
    s += point(-3, ga3(-3), VD)
    s += val_x(-3, LB, haut=True)
    s += etiq(-3, ga3(-3), "$A(-3\\,;-4)$", LVw, ["west", "south west", "south east", "east"])
    s += legende("$g(-3) = 9 - 12 - 1 = -4$ : $k = -4$")
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

fa4 = lambda x: (x - 1) * (x + 2) * (x - 4) / 4
ga4 = lambda x: -x / 2 - 1
WA4 = (-3.5, 4.5, -7.5, 3)
INTER_A4 = [racine(lambda x: fa4(x) - ga4(x), 0, a, b) for a, b in ((-2.5, -1.5), (1.5, 2.5), (2.6, 3.5))]
ZEROS_A4 = [racine(fa4, 0, a, b) for a, b in ((-2.5, -1.5), (0.5, 1.5), (3.5, 4))]
POINTS["a4"] = {"inter": INTER_A4, "zeros": ZEROS_A4, "f": {x: fa4(x) for x in (-3, -2, -1, 0, 1, 2, 3, 4)}}
DROITE_D = "otInk!80,line width=1.1pt"


def a4(corrige=False):
    s = repere(WA4, 0.8, 0.55, 1, 1, ux=() if corrige else (2,), uy=(1,))
    s += courbe(ga4, -3.5, 4.5, DROITE_D, n=2)
    s += courbe(fa4, -3, 4, TRAIT)
    if corrige:
        s += courbe(fa4, INTER_A4[0], INTER_A4[1], TRAITV) + courbe(fa4, INTER_A4[2], 4, TRAITV)
    s += point(-3, fa4(-3), BL) + point(4, fa4(4), VD if corrige else BL)
    s += etiq(-3, fa4(-3), "$\\mathcal{C}_f$", "leg,text=otNavy" + W, ["east", "south east", "north east"], d=0.2)
    s += etiq(-3.5, ga4(-3.5), "$d$", "leg" + W, ["north east", "north", "south east"], d=0.15)
    if corrige:
        for x in INTER_A4[1:]:
            s += proj_x(x, fa4(x))
        for x in INTER_A4:
            s += point(x, fa4(x), VD)
        for x in ZEROS_A4[1:]:
            s += point(x, 0, OR)
        for x in INTER_A4[1:]:
            s += val_x(x, LVw, haut=True)
        s += val_x(INTER_A4[0], LVw) + val_x(ZEROS_A4[1], LOw) + val_x(ZEROS_A4[2], LOw)
        s += legende("points verts : $f(x) = g(x)$ pour $x = -2$, $2$ ou $3$\\\\"
                     "en vert : $f(x) > g(x)$ sur ${]{-2}\\,;2[} \\cup {]3\\,;4]}$")
        s += legende("en orange : $f(x) = 0$ pour $x = -2$, $1$ ou $4$", LO)
    return fig(s)


FIGURES["a4_enonce"] = a4()
FIGURES["a4_corrige"] = a4(True)

fa5 = lambda x: x ** 2 - 6 * x + 5
POINTS["a5"] = {"zeros": (racine(fa5, 0, 0, 3), racine(fa5, 0, 3, 6)), "sommet": (3, fa5(3)), "f6": fa5(6)}


def a5_corrige():
    s = repere((-0.5, 6.5, -5.5, 5.5), 0.75, 0.5, 1, 1, ux=(), uy=(1,))
    s += courbe(fa5, -0.5, 6.5, TRAIT)
    s += hline(-5, DK)
    for x in POINTS["a5"]["zeros"]:
        s += point(x, 0, VD) + val_x(x, LVw)
    s += point(3, -4, BL) + point(6, 5, BL)
    s += etiq(3, -4, "$(3\\,;-4)$", LB, ["north", "north east", "north west"], d=0.15)
    s += etiq(6, 5, "$(6\\,;5)$", LB, ["west", "south west", "north west"])
    s += etiq(6.5, -5, "$y = -5$", LOw, ["north west", "south west"])
    s += legende("$f(x) = (x - 3)^2 - 4 \\ge -4$ :\\\\$-5$ n'a aucun antécédent")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
fb1 = lambda x: x ** 4 - 3 * x ** 2
POINTS["b1"] = {x: fb1(x) for x in (-2, -1, 1, 2)}
FLECHE_DOUBLE = f"{OR},line width=0.9pt,dash pattern=on 3pt off 2pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}"


def b1_corrige():
    s = repere((-2.3, 2.3, -3, 5), 1.3, 0.6, 0.5, 1)
    s += courbe(fb1, -2.3, 2.3, TRAIT)
    for x, nom in ((2, "M"), (1, "N")):
        y = fb1(x)
        s += f"\\draw[{FLECHE_DOUBLE}] ({f(X(-x) + 0.12)},{f(Y(y))}) -- ({f(X(x) - 0.12)},{f(Y(y))});\n"
        CTX["segs"].append(((X(-x), Y(y)), (X(x), Y(y))))
        s += point(x, y, VD) + point(-x, y, VD)
        if nom == "N":      # la courbe est raide à l'extérieur : N et N' sous la flèche, entre les deux points
            s += etiq(x, y, "$N$", LVw, ["south west", "west"])
            s += etiq(-x, y, "$N'$", LVw, ["south east", "east"])
        else:
            s += etiq(x, y, "$M$", LVw, ["south east", "east", "north east"])
            s += etiq(-x, y, "$M'$", LVw, ["south west", "west", "north west"])
    s += legende("$(-x)^4 - 3(-x)^2 = x^4 - 3x^2$ : la courbe est\\\\symétrique par rapport à l'axe des ordonnées")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    s = tabsignes(["$-\\infty$", "$3$", "$+\\infty$"], [("$-2x + 6$", ["+", "z", "-"], CV)], pas=2.2)
    s += legende("$a = -2 < 0$ : positif à gauche de $3$\\\\$-2x + 6 > 0 \\iff x < 3$", xc=2.65)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    s = tabsignes(["$-\\infty$", "$-4$", "$1$", "$+\\infty$"],
                  [("$x + 4$", ["-", "z", "+", "t", "+"], None), ("$x - 1$", ["-", "t", "-", "z", "+"], None),
                   ("produit", ["+", "z", "-", "z", "+"], CV)])
    s += legende("$(x + 4)(x - 1) \\le 0 \\iff x \\in [-4\\,;1]$", xc=3.45)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    s = tabsignes(["$-\\infty$", "$-5$", "$2$", "$+\\infty$"],
                  [("$3x - 6$", ["-", "t", "-", "z", "+"], None), ("$x + 5$", ["-", "z", "+", "t", "+"], None),
                   ("produit", ["+", "z", "-", "z", "+"], CV)])
    s += legende("$(3x - 6)(x + 5) < 0 \\iff x \\in {]{-5}\\,;2[}$", xc=3.45)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

fb5 = lambda x: x ** 3 - 4 * x
POINTS["b5"] = {"N": (1, fb5(1)), "N'": (-1, fb5(-1))}


def b5_corrige():
    s = repere((-2.6, 2.6, -5.5, 5.5), 1.2, 0.5, 0.5, 1)
    s += courbe(fb5, -2.6, 2.6, TRAIT)
    s += f"\\draw[{OR},line width=0.9pt,dash pattern=on 3pt off 2pt] ({f(X(-1))},{f(Y(3))}) -- ({f(X(1))},{f(Y(-3))});\n"
    CTX["segs"].append(((X(-1), Y(3)), (X(1), Y(-3))))
    s += point(1, fb5(1), VD) + point(-1, fb5(-1), VD)
    s += etiq(1, fb5(1), "$N$", LVw, ["south east", "east", "south"])
    s += etiq(-1, fb5(-1), "$N'$", LVw, ["north west", "west", "north"])
    s += legende("$(-x)^3 - 4(-x) = -(x^3 - 4x)$ :\\\\la courbe est symétrique par rapport à $O$")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
POINTS["c1"] = {"interdite": racine(lambda x: x + 2, 0, -5, 0), "solution": racine(lambda x: x - 6, 0, 0, 8)}


def c1_corrige():
    _reset()
    s, xx = droite_reels(-4, 8, 0.55)
    vi, vs = POINTS["c1"]["interdite"], POINTS["c1"]["solution"]
    for dx in (-0.04, 0.04):
        s += f"\\draw[{OR},line width=1pt] ({f(xx(vi) + dx)},-0.2) -- ({f(xx(vi) + dx)},0.2);\n"
    CTX["segs"].append(((xx(vi), -0.2), (xx(vi), 0.2)))
    s += f"\\fill[{VD}] ({f(xx(vs))},0) circle (0.08);\n"
    s += noeud(xx(vi), -0.26, nb(vi), LOw, "north") + noeud(xx(vi), 0.26, "valeur interdite", LO, "south")
    s += noeud(xx(vs), -0.26, nb(vs), LVw, "north") + noeud(xx(vs), 0.26, "solution", LV, "south")
    s += noeud(xx(-4), -0.26, "$-4$", "legG" + W, "north") + noeud(xx(8), -0.26, "$8$", "legG" + W, "north")
    s += legende("$x - 6 = 0 \\iff x = 6$ et $6 \\neq -2$ : $S = \\{6\\}$", xc=xx(2))
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

Vc2 = lambda t: 12 * t + 5
POINTS["c2"] = {"V0": Vc2(0), "fin": racine(Vc2, 65, 0, 10)}


def c2_corrige():
    s = repere((-0.5, 6, -5, 75), 1.0, 0.07, 0.5, 10, ux=(1,), uy=(10,))
    tf = POINTS["c2"]["fin"]
    s += hline(65, DK)
    s += courbe(Vc2, 0, tf, TRAIT, n=2)
    s += proj_x(tf, 65)
    s += surligne(0, tf, "f", "f")
    s += point(0, 5, VD) + point(tf, 65, VD)
    s += val_x(tf, LVw)
    s += etiq(0, 5, "$(0\\,;5)$", LVw, ["east", "south east", "north east"], d=0.15)
    s += etiq(tf, 65, "$(5\\,;65)$", LVw, ["south east", "east", "north west"])
    s += etiq(6, 65, "pleine", LOw, ["north west", "south west"])
    s += legende("$V(0) = 5$ et $V(5) = 65$ : domaine $[0\\,;5]$")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

POINTS["c3"] = {"solution": racine(lambda x: 2 * x + 7 - 3 * (x - 1), 0, 0, 20)}


def c3_corrige():
    _reset()
    lignes = [["étape", "calcul"],
              ["valeur interdite", "$x - 1 = 0 \\iff x = 1$"],
              ["sans quotient", "$2x + 7 = 3(x - 1)$"],
              ["résolution", "$2x + 7 = 3x - 3 \\iff x = 10$"],
              ["contrôle", "$\\dfrac{27}{9} = 3$ et $10 \\neq 1$"]]
    styles = {(4, 0): CV, (4, 1): CV}
    return fig(tableau(0, 0, [3.0, 4.6], [0.6, 0.62, 0.62, 0.62, 1.0], lignes, styles))


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    s = tabsignes(["$-\\infty$", "$-3$", "$4$", "$+\\infty$"],
                  [("$x - 4$", ["-", "t", "-", "z", "+"], None), ("$x + 3$", ["-", "z", "+", "t", "+"], None),
                   ("quotient", ["+", "d", "-", "z", "+"], CV)])
    s += legende("quotient $\\ge 0$ : ${]{-\\infty}\\,;-3[} \\cup {[4\\,;+\\infty[}$, $-3$ exclu\\\\"
                 "produit $\\le 0$ : $[-3\\,;4]$, $-3$ compris", xc=3.45)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [(r"$f(x) \ge g(x)$ : $\mathcal{C}_f$\\au-dessus de $\mathcal{C}_g$\\ou sur elle", r"au-dessus ou sur :\\intersections\\comprises", True, "vrai"),
      (r"crochet fermé\\en $2$ pour\\$\dfrac{x + 7}{x - 2} \ge 0$", r"$2$ annule le\\dénominateur :\\valeur interdite", False, "faux"),
      (r"lecture graphique\\toujours exacte", r"lecture approchée :\\à confirmer\\par le calcul", False, "faux"),
      (r"un contre-exemple\\suffit (fonction\\non paire)", r"un $x$ tel que\\$f(-x) \neq f(x)$", True, "vrai"),
      (r"$x^2 > 9 \iff x > 3$", r"$x = -4$ convient\\aussi : $x < -3$\\ou $x > 3$", False, "faux")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [3.4, 3.6, 1.5], [0.8, 1.4, 1.8, 1.4, 1.4, 1.4]))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : l'atelier de bougies
Cx = lambda x: x ** 2 + 3 * x + 6
Rx = lambda x: 10 * x
Bx = lambda x: Rx(x) - Cx(x)
Mx = lambda x: Cx(x) / x
WE, KXE, KYE = (-0.5, 8.5, -8, 100), 0.75, 0.055
INTER_E = [racine(lambda x: Cx(x) - Rx(x), 0, a, b) for a, b in ((0, 3), (3, 8))]
POINTS["ex"] = {"C2": Cx(2), "C4": Cx(4), "inter": INTER_E, "B4": Bx(4)}


def base(enonce=False):
    s = repere(WE, KXE, KYE, 1, 10, ux=(1,), uy=(10,))
    s += courbe(Rx, 0, 8, TRAITR, n=2)
    s += courbe(Cx, 0, 8, TRAIT)
    s += etiq(7, Cx(7), "$C$", "leg,text=otNavy" + W, ["north west", "west"], d=0.15)
    s += etiq(8, Rx(8), "$R$", "leg,text=" + RG + W, ["south east", "east", "south"], d=0.15)
    return s


FIGURES["ex_enonce"] = fig(base(True))


def x1_corrige():
    s = base()
    s += proj_x(2, Cx(2)) + proj_y(2, Cx(2))
    s += point(2, Cx(2), VD)
    s += val_x(2, LVw) + val_y(Cx(2), LVw)
    s += legende("$C(2) = 4 + 6 + 6 = 16$ : $16$ centaines d'euros")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    s = base()
    s += proj_x(4, 40)
    s += point(4, Cx(4), VD) + point(4, 40, OR)
    s += etiq(4, Cx(4), "$(4\\,;34)$", LVw, ["south east", "east", "south"])
    s += etiq(4, 40, "$E(4\\,;40)$", LOw, ["north west", "west", "north"])
    s += val_x(4, LB)
    s += legende("$C(4) = 16 + 12 + 6 = 34 \\neq 40$ :\\\\$E$ n'est pas sur la courbe de $C$")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = base()
    for x in INTER_E:
        s += proj_x(x, Cx(x))
    for x in INTER_E:
        s += point(x, Cx(x), VD) + val_x(x, LVw)
    s += legende("$C(x) = R(x) \\iff x = 1$ ou $x = 6$")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    s = tabsignes(["$0$", "$1$", "$6$", "$8$"],
                  [("$x - 1$", ["-", "z", "+", "t", "+"], None), ("$6 - x$", ["+", "t", "+", "z", "-"], None),
                   ("$B(x)$", ["-", "z", "+", "z", "-"], CV)])
    s += legende("$B(x) > 0 \\iff 1 < x < 6$", xc=3.45)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

SOL_X5 = [racine(lambda x: Mx(x) - 8, 0, a, b) for a, b in ((1, 2.4), (2.5, 5))]
POINTS["x5"] = {"sol": SOL_X5}


def x5_corrige():
    s = repere((-0.5, 8.5, -1, 16), 0.75, 0.33, 1, 2, ux=(1,), uy=(2,))
    s += hline(8, DK)
    s += courbe(Mx, 0.3, 8, TRAIT, n=400)
    for x in SOL_X5:
        s += proj_x(x, 8)
    for x in SOL_X5:
        s += point(x, 8, VD) + val_x(x, LVw)
    s += etiq(8.5, 8, "$y = 8$", LOw, ["north west", "south west"])
    s += etiq(7.5, Mx(7.5), "$M$", "leg,text=otNavy" + W, ["north west", "south east"], d=0.15)
    s += legende("$M(x) = 8 \\iff x^2 - 5x + 6 = 0$\\\\$\\iff x = 2$ ou $x = 3$")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()

SOL_X6 = [racine(Bx, 0, a, b) for a, b in ((0, 3.5), (3.5, 8))]
POINTS["x6"] = {"zeros": SOL_X6}


def x6_corrige():
    s = repere((-0.5, 8.5, -15, 8), 0.75, 0.25, 1, 2, ux=(), uy=(2,))
    s += courbe(Bx, 0, SOL_X6[0], TRAIT) + courbe(Bx, SOL_X6[1], 8, TRAIT)
    s += courbe(Bx, SOL_X6[0], SOL_X6[1], TRAITV)
    s += surligne(SOL_X6[0], SOL_X6[1], "o", "o")
    for x in SOL_X6:
        s += val_x(x, LVw)
    s += etiq(7.4, Bx(7.4), "$B$", "leg,text=otNavy" + W, ["east", "north east", "south west"], d=0.15)
    s += legende("$B(x) > 0 \\iff 1 < x < 6$ :\\\\bénéfice entre $100$ et $600$ bougies")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def balayage_M(k0=10, seuil=9):
    k, vus = k0, []
    while Mx(k / 10) > seuil:
        vus.append(k)
        k = k + 1
    vus.append(k)
    return vus


VUS_X7 = balayage_M()
POINTS["x7"] = {"vus": VUS_X7, "affiche": VUS_X7[-1] / 10}


def x7_corrige():
    _reset()
    lignes = [["$k$", "$x = k / 10$", "$M(x)$", "test $M(x) > 9$"]]
    styles, fonds = {}, {}
    for i, k in enumerate(VUS_X7, start=1):
        m = Mx(k / 10)
        exact = abs(m - round(m, 2)) < 1e-9
        val = nb(round(m, 2)) if exact else "$\\approx " + nb(round(m, 2))[1:]
        dernier = i == len(VUS_X7)
        lignes.append([f"${k}$", nb(k / 10), val, "faux : arrêt" if dernier else "vrai"])
        if dernier:
            for j in range(4):
                styles[(i, j)] = CV
            fonds[(i, 3)] = "otGreen!14"
    s = tableau(0, 0, [1.0, 1.9, 1.8, 2.6], 0.55, lignes, styles, fonds)
    s += legende("le programme affiche $1{,}3$", xc=3.65)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("$M$ définie en $0$", "division par $0$ :\\\\valeur interdite", False, "faux"),
      ("bénéfice de\\\\$600$ euros pour\\\\$400$ bougies", "$B(4) = -16 + 28 - 6 = 6$", True, "vrai"),
      ("$C(x) \\le R(x)$ : courbe\\\\de $C$ au-dessus", "courbe de $C$ sous\\\\la droite de $R$", False, "faux"),
      ("$B(x) = 0 \\iff$\\\\$x = 1$ ou $x = 6$", "équation\\\\produit nul", True, "vrai"),
      ("$16$ a deux\\\\antécédents par $C$", "$(x + 5)(x - 2) = 0$ :\\\\seul $2$ est dans ${]0\\,;8]}$", False, "faux")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.4, 3.6, 1.5], [0.8, 1.05, 1.4, 1.05, 1.05, 1.05]))


FIGURES["x8_corrige"] = x8_corrige()
