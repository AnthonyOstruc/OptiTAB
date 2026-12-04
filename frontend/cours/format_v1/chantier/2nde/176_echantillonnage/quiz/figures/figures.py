# -*- coding: utf-8 -*-
r"""Figures du quiz « Échantillonnage » (mathématiques Seconde, notion 176).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Barres d'échantillon (succès / échecs), lancers indépendants, tableaux de fréquences, schéma population →
échantillon, droites graduées portant l'intervalle [p − 1/√n ; p + 1/√n] ou [f − 1/√n ; f + 1/√n], segment [0 ; 1[
de random(), tableaux de tailles et de verdicts. Toutes les valeurs sont calculées ici et exportées dans POINTS
(contrôlées par verif_quiz.py). Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ; étiquettes placées
là où elles ne touchent ni un trait ni une autre étiquette.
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



# ================================================================ outils propres à l'échantillonnage
from fractions import Fraction as _Fr

TN = "cel,text=otNavy"
FN = "otNavy!6"
FV = "otGreen!24"
FL_N = f"{BL},line width=0.9pt,-{{Stealth[length=2mm]}}"
AXE = "otInk!75,line width=0.7pt"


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


def barre(n, k, larg, t_succes, t_echec, t_total):
    """Échantillon de taille n : partie verte (k succès) et partie bleue (n − k échecs), total coté dessous."""
    xk = larg * k / n
    s = rect(0, 0, xk, 0.6, FV, VD, 0.9) + rect(xk, 0, larg, 0.6, "otNavy!10", BL, 0.7)
    s += noeud(xk / 2, 0.72, t_succes, LV, "south")
    s += noeud((xk + larg) / 2, 0.72, t_echec, "leg,text=otNavy", "south")
    s += f"\\draw[otInk!70,line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0,-0.3) -- ({f(larg)},-0.3);\n"
    CTX["segs"].append(((0, -0.3), (larg, -0.3)))
    s += noeud(larg / 2, -0.42, t_total, "leg,text=otNavy", "north")
    return s


def droite(a, b, k, y=0.0, nom=None):
    """Droite graduée horizontale : la valeur v est à l'abscisse (v − a) × k cm."""
    s = f"\\draw[{AXE},-{{Stealth[length=1.8mm]}}] (-0.3,{f(y)}) -- ({f((b - a) * k + 0.45)},{f(y)});\n"
    CTX["segs"].append(((-0.3, y), ((b - a) * k + 0.45, y)))
    if nom:
        s += noeud(-0.45, y, nom, TN, "east")
    return s


def bande(a, k, lo, hi, y, coul=VD, valeurs=True, st=None):
    """Intervalle [lo ; hi] sur la droite (crochets fermés), valeurs des bornes écrites sous la droite."""
    xa, xb = (lo - a) * k, (hi - a) * k
    s = intervalle(xa, xb, y, "f", "f", coul)
    if valeurs:
        st = st or (LV if coul == VD else f"leg,text={coul}")
        s += noeud(xa, y - 0.25, valeurs[0] if isinstance(valeurs, tuple) else nb(lo, 4), st, "north")
        s += noeud(xb, y - 0.25, valeurs[1] if isinstance(valeurs, tuple) else nb(hi, 4), st, "north")
    return s


def repere_v(a, k, v, y, nom, val, st="leg,text=otNavy", tick=True):
    """Graduation de la valeur v : nom au-dessus (p, f…), valeur dessous (ou rien)."""
    x = (v - a) * k
    s = ""
    if tick:
        s += f"\\draw[otNavy,line width=0.9pt] ({f(x)},{f(y - 0.13)}) -- ({f(x)},{f(y + 0.13)});\n"
        CTX["segs"].append(((x, y - 0.13), (x, y + 0.13)))
    if nom:
        s += noeud(x, y + 0.24, nom, st, "south")
    if val:
        s += noeud(x, y - 0.25, val, st, "north")
    return s


def pastille(a, k, v, y, nom, coul):
    """Fréquence observée : point plein de couleur coul, son nom au-dessus."""
    x = (v - a) * k
    s = f"\\fill[{coul}] ({f(x)},{f(y)}) circle (0.09);\n"
    CTX["boites"].append((x - 0.1, y - 0.1, x + 0.1, y + 0.1))
    s += noeud(x, y + 0.24, nom, f"leg,text={coul}", "south")
    return s


# ================================================================ quiz 1
POINTS["a1"] = {"n": 75, "k": 24, "f": 24 / 75}


def a1_corrige():
    _reset()
    s = barre(75, 24, 7.0, "$24$ nageurs", "$51$ autres adhérents", "$n = 75$ adhérents interrogés")
    s += legende("$f = \\dfrac{24}{75} = 0{,}32$, soit $32\\,\\%$")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
POINTS["a2"] = {"p_face": 0.5}


def a2_corrige():
    _reset()
    s = ""
    for i in range(6):
        x = 0.4 + 0.7 * i
        s += f"\\draw[otNavy,line width=0.8pt,fill=otNavy!10] ({f(x)},0) circle (0.3);\n"
        CTX["boites"].append((x - 0.3, -0.3, x + 0.3, 0.3))
        s += noeud(x, 0, "P", TN, garder=False)
    x7 = 0.4 + 0.7 * 6 + 0.25
    s += f"\\draw[otGreenDark,line width=1.1pt,dash pattern=on 3pt off 1.5pt] ({f(x7)},0) circle (0.3);\n"
    CTX["boites"].append((x7 - 0.3, -0.3, x7 + 0.3, 0.3))
    s += noeud(x7, 0, "?", CV, garder=False)
    s += noeud(2.15, -0.45, "six « pile » déjà obtenus", "legG", "north")
    s += trait((x7 + 0.33, 0.12), (x7 + 1.2, 0.55), f"{VD},line width=1pt")
    s += trait((x7 + 0.33, -0.12), (x7 + 1.2, -0.55), f"{VD},line width=1pt")
    s += noeud(x7 + 1.3, 0.55, "pile : $0{,}5$", LV, "west")
    s += noeud(x7 + 1.3, -0.55, "face : $0{,}5$", LV, "west")
    s += legende("les lancers sont indépendants :\\\\le septième ne dépend pas des six premiers")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

A3 = [(30, 19), (300, 213), (3000, 2103), (12000, 8280)]
F3 = ["$\\approx 0{,}63$", "$0{,}71$", "$\\approx 0{,}70$", "$0{,}69$"]
POINTS["a3"] = {"f": [k / n for n, k in A3]}


def _milliers(v):
    t = f"{v:,}".replace(",", "\\,")
    return f"${t}$"


def a3_figure(corrige):
    _reset()
    tete = ["$n$ (lancers)", "$k$ (« côté »)"] + (["$f = \\dfrac{k}{n}$"] if corrige else [])
    lignes = [tete]
    for n, k in A3:
        r = [_milliers(n), _milliers(k)]
        if corrige:
            r.append(F3[len(lignes) - 1])
        lignes.append(r)
    larg = [2.2, 2.2] + ([2.0] if corrige else [])
    verts = [(4, j) for j in range(3)] if corrige else []
    s = tableau_croise(lignes, larg, [0.8, 0.55, 0.55, 0.55, 0.55], verts=verts, entete_col=False)
    if corrige:
        s += legende("le plus grand nombre de lancers donne\\\\la meilleure estimation : $p \\approx 0{,}69$")
    return fig(s)


FIGURES["a3_enonce"] = a3_figure(False)
FIGURES["a3_corrige"] = a3_figure(True)
POINTS["a4"] = {"n": 250, "k": 13, "f": 13 / 250, "p": 0.04}


def a4_corrige():
    _reset()
    s = rect(0, 3.0, 6.8, 4.45, FN, BL, 0.8)
    s += noeud(3.4, 4.3, "modèle annoncé par le fabricant", "leg,text=otNavy", "north")
    s += noeud(3.4, 3.45, "$p = 0{,}04$ : théorique, fixe", LV, "center")
    s += trait((2.2, 2.92), (2.2, 2.13), FL_N)
    s += noeud(2.45, 2.52, "prélèvement au hasard", "legG", "west")
    s += rect(0, 0, 6.8, 2.05, "otGreen!10", VD, 0.8)
    s += noeud(3.4, 1.9, "échantillon contrôlé", "leg,text=otNavy", "north")
    s += noeud(3.4, 1.05, "$n = 250$ ; $k = 13$ ; $f = \\dfrac{13}{250} = 0{,}052$", LV, "center")
    s += noeud(3.4, 0.38, "observée, variable", LV, "center")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = [("se rapproche\\\\" + "de $p$", "loi des\\\\grands nombres", True, "vrai"),
      ("exactement\\\\$5\\,000$ « pile »", "$f$ fluctue\\\\autour de $0{,}5$", False, "faux"),
      ("deux échantillons\\\\peuvent différer", "fluctuation", True, "vrai"),
      ("« pile » plus\\\\probable après\\\\des « face »", "lancers\\\\indépendants", False, "faux"),
      ("estimer avec\\\\de nombreux\\\\lancers", "$f$ estime $p$", True, "vrai")]
POINTS["a5"] = [ok for *_, ok, _m in A5]


def a5_corrige():
    _reset()
    return fig(verdicts(A5, [3.4, 3.1, 1.5], [0.6, 0.95, 0.95, 0.95, 1.3, 1.3]))


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
POINTS["b1"] = {"e": 1 / 8, "lo": 0.375, "hi": 0.625}


def b1_corrige():
    _reset()
    a, k = 0.3, 14.0
    s = droite(0.3, 0.7, k)
    s += bande(a, k, 0.375, 0.625, 0)
    s += repere_v(a, k, 0.5, 0, "$p$", "$0{,}5$")
    s += legende("$n = 64$ : $\\dfrac{1}{\\sqrt{64}} = \\dfrac{1}{8} = 0{,}125$\\\\de $0{,}5 - 0{,}125$ à $0{,}5 + 0{,}125$")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
POINTS["b2"] = {"f": 96 / 256, "e": 1 / 16}


def b2_corrige():
    _reset()
    a, k = 0.25, 20.0
    s = droite(0.25, 0.5, k)
    s += bande(a, k, 0.3125, 0.4375, 0)
    s += repere_v(a, k, 0.375, 0, "$f$", "$0{,}375$")
    s += legende("intervalle centré sur $f = \\dfrac{96}{256} = 0{,}375$, écart $\\dfrac{1}{16} = 0{,}0625$")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
POINTS["b3"] = {"e": 1 / 25, "lo": 0.26, "hi": 0.34}


def b3_corrige():
    _reset()
    a, k = 0.22, 40.0
    s = droite(0.22, 0.38, k)
    s += bande(a, k, 0.26, 0.34, 0)
    s += repere_v(a, k, 0.3, 0, "$p$", "$0{,}3$")
    s += legende("$\\dfrac{1}{\\sqrt{625}} = \\dfrac{1}{25} = 0{,}04$ : de $0{,}26$ à $0{,}34$")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()
POINTS["b4"] = {"f": 448 / 6400, "e": 1 / 80}


def b4_corrige():
    _reset()
    a, k = 0.05, 150.0
    s = droite(0.05, 0.09, k)
    s += bande(a, k, 0.0575, 0.0825, 0)
    s += repere_v(a, k, 0.07, 0, "$f$", "$0{,}07$")
    s += legende("$f = \\dfrac{448}{6\\,400} = 0{,}07$ ; écart $\\dfrac{1}{80} = 0{,}0125$")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()
POINTS["b5"] = {"f": 160 / 625, "ecart": abs(160 / 625 - 0.3)}


def b5_corrige():
    _reset()
    a, k = 0.24, 50.0
    s = droite(a, 0.36, k, 0, "$n = 625$")
    s += bande(a, k, 0.26, 0.34, 0)
    s += repere_v(a, k, 0.3, 0, "$p$", "$0{,}3$")
    s += pastille(a, k, 0.256, 0, "$f$", OR)
    y2 = -1.45
    s += droite(a, 0.36, k, y2, "$n = 6\\,400$")
    s += bande(a, k, 0.2875, 0.3125, y2, valeurs=False)
    s += repere_v(a, k, 0.3, y2, "$p$", None)
    s += pastille(a, k, 0.256, y2, "$f$", OR)
    s += legende("$f = 0{,}256$ hors de l'intervalle : $|f - p| = 0{,}044 > 0{,}04$\\\\avec $n = 6\\,400$ : intervalle $[0{,}2875\\,;0{,}3125]$, encore plus loin")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
POINTS["c1"] = {"succes": 0.2}


def c1_corrige():
    _reset()
    k = 7.0
    s = f"\\draw[{BL},line width=2.4pt] ({f(0.2 * k)},0) -- ({f(k)},0);\n"
    s += f"\\draw[{VD},line width=3pt] (0,0) -- ({f(0.2 * k)},0);\n"
    CTX["segs"].append(((0, 0), (k, 0)))
    s += crochet(0, 0, True, VD) + crochet(k, 0, True, BL)
    s += f"\\draw[otInk!80,line width=0.8pt] ({f(0.2 * k)},-0.18) -- ({f(0.2 * k)},0.18);\n"
    CTX["segs"].append(((0.2 * k, -0.18), (0.2 * k, 0.18)))
    for v, t in ((0, "$0$"), (0.2, "$0{,}2$"), (1, "$1$")):
        s += noeud(v * k, -0.28, t, "leg,text=otNavy", "north")
    s += noeud(0.1 * k, 0.3, "renvoie $1$\\\\(probabilité $0{,}2$)", LV, "south")
    s += noeud(0.6 * k, 0.3, "renvoie $0$ (probabilité $0{,}8$)", "leg,text=otNavy", "south")
    s += legende("random() tombe dans $[0\\,;0{,}2[$ avec la probabilité $0{,}2$")
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
POINTS["c2"] = {"e64": 1 / 8, "e576": 1 / 24}


def c2_corrige():
    _reset()
    lignes = [["$n$", "$\\sqrt{n}$", "$\\dfrac{1}{\\sqrt{n}}$"],
              ["$64$", "$8$", "$0{,}125$"],
              ["$576$", "$24$", "$\\dfrac{1}{24} \\approx 0{,}042$"]]
    s = tableau_croise(lignes, [1.6, 1.6, 2.4], [0.85, 0.55, 0.8], verts=[(2, 0), (2, 1), (2, 2)], entete_col=False)
    s += legende("$n \\times 9$ ; $\\sqrt{n} \\times 3$ ; écart $\\div 3$ : $0{,}125 \\div 3 \\approx 0{,}042$")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()
POINTS["c3"] = {"seuil": 1 / 0.035 ** 2, "n": 817}


def c3_corrige():
    _reset()
    lignes = [["$n$", "$\\dfrac{1}{\\sqrt{n}}$", "$\\le 0{,}035$ ?"],
              ["$816$", "$\\approx 0{,}035\\,01$", "non"],
              ["$817$", "$\\approx 0{,}034\\,99$", "oui"]]
    s = tableau_croise(lignes, [1.4, 2.4, 1.7], [0.85, 0.55, 0.55], verts=[(2, 0), (2, 1), (2, 2)],
                       oranges=[(1, 2)], entete_col=False)
    s += legende("$n \\ge \\dfrac{1}{0{,}035^2} \\approx 816{,}3$ : la plus petite taille est $817$")
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [("$n = 64$ ; $f = 0{,}6$\\\\$p = 0{,}5$", "$|f - p| = 0{,}1$\\\\$\\le 0{,}125$", "compatible"),
      ("$n = 6\\,400$ ; $f = 0{,}53$\\\\$p = 0{,}5$", "$|f - p| = 0{,}03$\\\\$> 0{,}0125$", "on peut\\\\douter"),
      ("$n = 64$ ; $f = 0{,}25$\\\\$p$ inconnue", "$0{,}25 \\pm 0{,}125$", "$[0{,}125\\,;0{,}375]$"),
      ("$n = 6\\,400$ ; $f = 0{,}25$\\\\$p$ inconnue", "$0{,}25 \\pm 0{,}0125$", "$[0{,}2375\\,;0{,}2625]$")]
POINTS["c4"] = {"e64": 1 / 8, "e6400": 1 / 80}


def c4_corrige():
    _reset()
    lignes = [["situation", "calcul", "conclusion"]] + [list(r) for r in C4]
    styles = {(i, 2): CV for i in range(1, 5)}
    s = tableau(0, 0, [3.3, 2.4, 2.6], [0.6, 0.95, 0.95, 0.95, 0.95], lignes, styles)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("compatible $\\Rightarrow$\\\\modèle prouvé", "on ne prouve rien", False, "faux"),
      ("amplitude $0{,}25$\\\\pour $n = 64$", "$\\dfrac{2}{\\sqrt{64}} = 0{,}25$", True, "vrai"),
      ("$[-0{,}04\\,;0{,}21]$\\\\ramené à $[0\\,;0{,}21]$", "une proportion\\\\est $\\ge 0$", True, "vrai"),
      ("$4n$ : amplitude\\\\divisée par $4$", "divisée par $\\sqrt{4} = 2$", False, "faux"),
      ("$42$ « pile » sur $64$ :\\\\on peut douter", "$|0{,}656 - 0{,}5|$\\\\$\\approx 0{,}156 > 0{,}125$", True, "vrai")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [3.3, 3.3, 1.3], [0.6, 0.95, 0.95, 0.95, 0.95, 0.95]))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : les graines du semencier
LOTS = [(324, 261), (3600, 2952)]
POINTS["ex"] = {"lots": LOTS, "p": 0.85}


def ex_enonce():
    _reset()
    lignes = [["", "graines" + "\\\\" + "semées", "graines" + "\\\\" + "germées"],
              ["lot 1", "$324$", "$261$"],
              ["lot 2", "$3\\,600$", "$2\\,952$"]]
    s = tableau_croise(lignes, [1.6, 2.4, 2.4], [0.95, 0.6, 0.6])
    s += legende("annonce du semencier : $85\\,\\%$ des graines germent", "legG")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()
POINTS["x1"] = {"f": 261 / 324}


def x1_corrige():
    _reset()
    s = barre(324, 261, 7.0, "$261$ germées", "$63$ non germées", "$n = 324$ graines (lot 1)")
    s += legende("$f = \\dfrac{261}{324} \\approx 0{,}806$")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()
X2 = [(324, "$\\pm 0{,}056$"), (3600, "$\\pm 0{,}017$"), (40000, "$\\pm 0{,}005$")]
POINTS["x2"] = {"e": [1 / n ** 0.5 for n, _t in X2]}


def x2_corrige():
    _reset()
    a, k = 0.78, 30.0
    s = ""
    for i, (n, t) in enumerate(X2):
        y = -0.85 * i
        s += f"\\draw[{AXE}] (-0.2,{f(y)}) -- ({f((0.92 - a) * k + 0.2)},{f(y)});\n"
        CTX["segs"].append(((-0.2, y), ((0.92 - a) * k + 0.2, y)))
        e = 1 / n ** 0.5
        s += bande(a, k, 0.85 - e, 0.85 + e, y, valeurs=False)
        s += noeud(-0.35, y, "$n = " + _milliers(n).strip("$") + "$", TN, "east")
        s += noeud((0.92 - a) * k + 0.35, y, t, LV, "west")
    xp = (0.85 - a) * k
    s += f"\\draw[otNavy,line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({f(xp)},0.3) -- ({f(xp)},-2.0);\n"
    CTX["segs"].append(((xp, 0.3), (xp, -2.0)))
    s += noeud(xp, -2.08, "$0{,}85$", "leg,text=otNavy", "north")
    s += legende("plus $n$ est grand, plus la fréquence\\\\reste proche de la proportion")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()
POINTS["x3"] = {"e": 1 / 18, "lo": 0.85 - 1 / 18, "hi": 0.85 + 1 / 18, "f": 261 / 324}


def x3_corrige():
    _reset()
    a, k = 0.76, 30.0
    s = droite(a, 0.94, k)
    s += bande(a, k, 0.85 - 1 / 18, 0.85 + 1 / 18, 0, valeurs=("$0{,}794$", "$0{,}906$"))
    s += repere_v(a, k, 0.85, 0, "$p$", "$0{,}85$")
    s += pastille(a, k, 261 / 324, 0, "$f$", VD)
    s += legende("$f \\approx 0{,}806$ est dans l'intervalle :\\\\$|f - p| \\approx 0{,}044 \\le \\dfrac{1}{18} \\approx 0{,}056$, compatible")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()
POINTS["x4"] = {"e": 1 / 60, "f": 2952 / 3600}


def x4_corrige():
    _reset()
    a, k = 0.8, 75.0
    s = droite(a, 0.9, k)
    s += bande(a, k, 0.85 - 1 / 60, 0.85 + 1 / 60, 0, valeurs=("$0{,}833$", "$0{,}867$"))
    s += repere_v(a, k, 0.85, 0, "$p$", None)
    s += pastille(a, k, 0.82, 0, "$f$", OR)
    s += noeud((0.82 - a) * k, -0.25, "$0{,}82$", LO, "north")
    s += legende("$f = 0{,}82$ hors de l'intervalle :\\\\$|f - p| = 0{,}03 > \\dfrac{1}{60} \\approx 0{,}017$, on peut douter")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()
POINTS["x5"] = {"lo": 0.82 - 1 / 60, "hi": 0.82 + 1 / 60}


def x5_corrige():
    _reset()
    a, k = 0.78, 75.0
    s = droite(a, 0.88, k)
    s += bande(a, k, 0.82 - 1 / 60, 0.82 + 1 / 60, 0, valeurs=("$0{,}803$", "$0{,}837$"))
    s += repere_v(a, k, 0.82, 0, "$f$", None)
    s += pastille(a, k, 0.85, 0, "annonce", OR)
    s += noeud((0.85 - a) * k, -0.25, "$0{,}85$", LO, "north")
    s += legende("intervalle centré sur $f = 0{,}82$ ;\\\\$0{,}85$ n'en fait pas partie : annonce peu plausible")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()
POINTS["x6"] = {"seuil": 1 / 0.015 ** 2, "n": 4445}


def x6_corrige():
    _reset()
    lignes = [["$n$", "$\\dfrac{1}{\\sqrt{n}}$", "$\\le 0{,}015$ ?"],
              ["$4\\,444$", "$\\approx 0{,}015\\,001$", "non"],
              ["$4\\,445$", "$\\approx 0{,}014\\,999$", "oui"]]
    s = tableau_croise(lignes, [1.6, 2.6, 1.7], [0.85, 0.55, 0.55], verts=[(2, 0), (2, 1), (2, 2)],
                       oranges=[(1, 2)], entete_col=False)
    s += legende("$n \\ge \\dfrac{1}{0{,}015^2} \\approx 4\\,444{,}4$ : au moins $4\\,445$ graines")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()
POINTS["x7"] = {"N": 1000, "c": 994}


def x7_corrige():
    _reset()
    lignes = [["variable", "ce qu'elle contient", "valeur"],
              ["g", "graines qui germent\\\\dans un lot", "—"],
              ["lot(324)", "fréquence d'un lot\\\\de $324$ graines", "proche\\\\de $0{,}85$"],
              ["c", "lots à au plus $\\dfrac{1}{18}$\\\\de $0{,}85$", "$994$"],
              ["c / N", "proportion\\\\de ces lots", "$0{,}994$"]]
    styles = {(3, 2): CV, (4, 2): CV}
    for i in range(1, 5):
        styles[(i, 0)] = TN
    s = tableau(0, 0, [1.6, 3.9, 2.4], [0.6, 0.95, 0.95, 1.05, 0.95], lignes, styles)
    s += legende("$994$ lots sur $1\\,000$ : au moins $95\\,\\%$, comme le dit le cours")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("lot 1 compatible :\\\\rien n'est prouvé", "compatible\\\\$\\ne$ prouvé", True, "vrai"),
      ("lot 2 : preuve\\\\certaine", "doute,\\\\avec un risque", False, "faux"),
      ("lot 2 plus précis", "$\\dfrac{2}{60} < \\dfrac{2}{18}$", True, "vrai"),
      ("estimation\\\\centrée sur\\\\$p = 0{,}85$", "centrée sur $f$", False, "faux"),
      ("amplitude $\\approx 0{,}111$\\\\avec $324$ graines", "$\\dfrac{2}{18} \\approx 0{,}111$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.2, 3.2, 1.3], [0.6, 0.95, 0.95, 0.8, 1.3, 0.95]))


FIGURES["x8_corrige"] = x8_corrige()
