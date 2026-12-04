# -*- coding: utf-8 -*-
r"""Figures du quiz « Techniques fondamentales de calcul différentiel et intégral » (MPSI, notion 461).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Intervalles d'un ensemble de définition, courbe d'une fonction impaire, tangente et ordonnée à l'origine, pente
de ln(cos x) en π/4, courbes d'une bijection et de sa réciproque ; cercle et Arccos, courbe de x^{ln 2}, échelle
des puissances de 10, courbe de Arccos(2x), spirale t ↦ e^{(1+2i)t} et vecteur vitesse ; aires sous des
courbes, familles de solutions d'équations différentielles, problème de Cauchy ; épreuve : sinusoïde amortie
e^{−x} sin(4x), tangente à l'origine, tableau de coefficients, premier maximum, spirale e^{(−1+4i)x}, primitive,
arches d'aires géométriques, sommes partielles, bilan.
Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS). Énoncés sans vert ni réponse ;
corrigés complétés en vert foncé ; aucun texte sur un trait.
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


# ================================================================ outils du chapitre 461
E = math.e
LNW_ = LN + W
FOND_V = "otGreen!22"
FOND_O = "otOrange!22"
FOND_N = "otNavy!12"
COURBEF = f"{BL},line width=0.9pt"


def aire(fn, a, b, coul, n=160):
    """Remplissage entre la courbe de fn et l'axe des abscisses, de a à b (à placer avant le quadrillage)."""
    pts = [(a + (b - a) * i / n) for i in range(n + 1)]
    corps = " -- ".join(f"({f(X(x))},{f(Y(fn(x)))})" for x in pts)
    return f"\\fill[{coul}] ({f(X(a))},{f(Y(0))}) -- {corps} -- ({f(X(b))},{f(Y(0))}) -- cycle;\n"


def vline(x, st, ya=None, yb=None):
    y0, y1 = CTX["R"][2:4]
    return seg((x, y0 if ya is None else ya), (x, y1 if yb is None else yb), st)


def fE(x):
    return math.exp(-x) * math.sin(4 * x)


def FE(x):
    return -math.exp(-x) * (math.sin(4 * x) + 4 * math.cos(4 * x)) / 17


# ================================================================ quiz 1 : généralités, dérivation
def a1_corrige():
    _reset()
    k = 1.0
    xa, xb = -3.0, 3.3
    s = ""
    lignes = [(0.0, "$4 - x^2 > 0$", (-2, 2), BL), (-1.0, "$x + 1 > 0$", (-1, None), BL),
              (-2.0, "$\\mathcal{D}_f$", (-1, 2), VD)]
    POINTS["a1"] = [(-2, 2), (-1, None), (-1, 2)]
    for y, txt, (a, b), coul in lignes:
        s += axe_gradue(xa * k, xb * k + 0.25, y, [], [])
        s += noeud(xa * k - 0.15, y, txt, f"leg,text={coul}", "east")
        if b is None:
            s += f"\\draw[{coul},line width=2.4pt,-{{Stealth[length=2.6mm]}}] ({f(a * k)},{f(y)}) -- ({f(xb * k)},{f(y)});\n"
            CTX["segs"].append(((a * k, y), (xb * k, y)))
            s += crochet(a * k, y, False, coul)
        else:
            s += intervalle(a * k, b * k, y, "o", "o", coul)
        for v in (a, b):
            if v is not None:
                s += noeud(v * k, y - 0.24, nb(v), f"leg,text={coul}" if coul == VD else LG, "north")
    s += legende("les deux conditions à la fois : $\\mathcal{D}_f = \\left]-1\\,;2\\right[$", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def f_a2(x):
    return math.log((3 - x) / (3 + x))


def a2_corrige():
    s = repere_q(-3.2, 3.2, -3.2, 3.2, 0.68, 0.62, 1, 1, [], [])
    POINTS["a2"] = (f_a2(2.4), f_a2(-2.4))
    s += vline(-3, POINTILLE) + vline(3, POINTILLE)
    s += courbe(f_a2, -2.99, 2.99, COURBE, 400)
    M, Mp = (2.4, f_a2(2.4)), (-2.4, f_a2(-2.4))
    s += seg(Mp, M, PROJV)
    s += point(*M, VD) + point(*Mp, VD) + point(0, 0, VD)
    s += etiq(*M, "$M$", LV, ["east", "south east", "north east"])
    s += etiq(*Mp, "$M'$", LV, ["north east", "east", "south east"])
    s += gx(2.4, "$2{,}4$", LV) + gx(-2.4, "$-2{,}4$", LV)
    s += gy(math.log(9), "$\\ln 9$", LV) + gy(-math.log(9), "$-\\ln 9$", LV)
    s += legende("$f(-x) = -f(x)$ :\\\\$M$ et $M'$ symétriques par rapport à $O$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    s = repere_q(-0.6, 2.6, -0.4, 2.6, 1.55, 1.55, 0.5, 0.5, [1, 2], [1, 2])
    fa = lambda x: math.log(2 + x * x)  # noqa: E731
    b = math.log(3) - 2 / 3
    tg = lambda x: 2 / 3 * (x - 1) + math.log(3)  # noqa: E731
    POINTS["a3"] = (fa(1), 2 / 3, b)
    s += courbe(fa, -0.6, 2.6, COURBE)
    s += courbe(tg, -0.6, 2.6, TRAITV)
    s += point(1, fa(1), BL) + point(0, b, VD)
    s += etiq(1, fa(1), "$A(1\\,;\\ln 3)$", LNW_, ["south east", "north west", "west", "east"])
    s += etiq(0, b, "$b \\approx 0{,}432$", LVW, ["south east", "east", "north west"])
    s += etiq(2.3, fa(2.3), "$\\mathcal{C}_f$", LNW_, ["north west", "west"])
    s += legende("tangente en $A$ : $y = \\frac{2}{3}(x - 1) + \\ln 3$,\\\\$b = \\ln 3 - \\frac{2}{3}$", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    s = repere_q(-1.6, 1.6, -2.3, 0.5, 1.6, 1.6, 0.5, 0.5, [], [-2, -1])
    fl = lambda x: math.log(math.cos(x))  # noqa: E731
    x0 = PI / 4
    y0 = fl(x0)
    POINTS["a4"] = (y0, -math.tan(x0))
    s += vline(-PI / 2, POINTILLE) + vline(PI / 2, POINTILLE)
    s += courbe(fl, -1.5705, 1.5705, COURBE, 400)
    s += courbe(lambda x: y0 - (x - x0), -0.05, 1.6, TRAITV)
    s += point(x0, y0, VD)
    s += gx(PI / 4, "$\\pi/4$", LV) + gx(PI / 2, "$\\pi/2$") + gx(-PI / 2, "$-\\pi/2$")
    s += legende("$\\big(\\ln(\\cos x)\\big)' = -\\tan x$ ;\\\\en $\\pi/4$, la tangente a pour pente $-1$", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def f_a5(x):
    return x + math.exp(x)


def g_a5(y):
    return racine(f_a5, y, -40, 10)


def a5_corrige():
    s = repere_q(-3.2, 3.2, -3.2, 3.2, 0.78, 0.78, 1, 1, [-3, 3], [-3, 3])
    POINTS["a5"] = (f_a5(0), g_a5(1), 1 / (1 + math.exp(0)))
    s += seg((-3.2, -3.2), (3.2, 3.2), POINTILLE)
    s += courbe(f_a5, -3.2, 1.2, COURBE)
    s += courbe(g_a5, -3.2, 3.2, f"{VD},line width=1.3pt")
    s += seg((-0.45, 1 - 0.9), (0.45, 1 + 0.9), f"{BL},line width=0.9pt")
    s += seg((1 - 0.9, -0.45), (1 + 0.9, 0.45), f"{VD},line width=0.9pt")
    s += point(0, 1, BL) + point(1, 0, VD)
    s += etiq(0, 1, "pente $2$", LNW_, ["west", "north west"], 0.15)
    s += etiq(1, 0, "pente $1/2$", LVW, ["south east", "east"], 0.15)
    s += etiq(-2.6, f_a5(-2.6), "$\\mathcal{C}_f$", LNW_, ["north west", "west", "north"])
    s += etiq(2.7, g_a5(2.7), "$\\mathcal{C}_g$", LVW, ["south east", "south", "east"])
    s += etiq(2.6, 2.6, "$y = x$", "legG" + W, ["north west", "west"])
    s += legende("symétrie par rapport à $y = x$ ; $g(1) = 0$,\\\\$g'(1) = \\frac{1}{f'(0)} = \\frac{1}{2}$", LV)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : fonctions usuelles, valeurs complexes
def b1_corrige():
    _reset()
    R = 1.9
    s = cercle_u(R, O=False) + noeud(0.07, -0.07, "$O$", LG, "north west")
    t1, t2 = 4 * PI / 3, 2 * PI / 3
    POINTS["b1"] = (math.cos(t1), math.cos(t2), t2)
    s += arc_c(0, PI, R, ARCV)
    s += arc_c(0.04, t1 - 0.04, 0.55, ARO)
    A, B = Mc(t1, R), Mc(t2, R)
    s += trait((0, 0), A, f"{BL},line width=0.9pt") + trait((0, 0), B, f"{VD},line width=1.2pt")
    s += trait(A, B, PROJV)
    s += pt(A, BL) + pt(B, VD)
    s += lab_c(t1, R, "$\\frac{4\\pi}{3}$", LNW_)
    s += lab_c(t2, R, "$\\frac{2\\pi}{3}$", LVW)
    s += etiq(-R / 2, 0, "$-\\frac{1}{2}$", LVW, ["south west", "north west", "south east", "north east"], 0.08, cm=True)
    s += legende("même cosinus $-\\frac{1}{2}$ ; $\\operatorname{Arccos}$ est à valeurs\\\\dans $[0\\,;\\pi]$ (demi-cercle vert)", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    s = repere_q(0, 8.2, 0, 4.6, 0.62, 0.82, 1, 1, [1, 4], [1, 3])
    fb = lambda x: x ** math.log(2)  # noqa: E731
    POINTS["b2"] = [(x, fb(x), 2 ** math.log(x)) for x in (1, E, E * E)]
    s += courbe(fb, 0.0001, 8.2, COURBE)
    for x, y in ((E, 2), (E * E, 4)):
        s += seg((x, 0), (x, y), PROJV) + seg((0, y), (x, y), PROJV)
        s += point(x, y, VD)
    s += point(1, 1, BL)
    s += gx(E, "$\\mathrm{e}$", LV) + gx(E * E, "$\\mathrm{e}^2$", LV)
    s += gy(2, "$2$", LV) + gy(4, "$4$", LV)
    s += etiq(6.6, fb(6.6), "$y = x^{\\ln 2}$", LNW_, ["north west", "north", "west"])
    s += legende("$x^{\\ln 2} = 2^{\\ln x} = \\mathrm{e}^{\\ln 2\\,\\ln x}$ : $2$ en $\\mathrm{e}$, $4$ en $\\mathrm{e}^2$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    u = 1.55
    pos = lambda k: (k - 21.4) * u  # noqa: E731
    L = 50 * math.log10(3)
    POINTS["b3"] = (L, len(str(3 ** 50)))
    s = axe_gradue(pos(21.0), pos(25.4), 0, [pos(k) for k in range(21, 26)], [])
    for k in range(21, 26):
        s += noeud(pos(k), -0.22, f"$10^{{{k}}}$", f"leg,text={VD}" if k in (23, 24) else LG, "north")
    s += intervalle(pos(23), pos(24), 0, "f", "o", VD)
    s += pt((pos(L), 0), BL, 0.09)
    s += noeud(pos(L), 0.3, "$3^{50} \\approx 7{,}2 \\times 10^{23}$", LN, "south")
    s += noeud(pos(23), 1.15, "échelle des exposants : $\\log_{10}$", LG, "south west", garder=False)
    s += legende("$23 \\le 50\\log_{10} 3 \\approx 23{,}86 < 24$ : $3^{50}$ a $24$ chiffres", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    s = repere_q(-0.62, 0.62, 0, 3.4, 4.0, 1.15, 0.25, 0.5, [], [1, 2])
    fa = lambda x: math.acos(max(-1.0, min(1.0, 2 * x)))  # noqa: E731
    POINTS["b4"] = (fa(-0.5), fa(0), fa(0.5))
    s += courbe(fa, -0.5, 0.5, COURBE, 400)
    s += courbe(lambda x: PI / 2 - 2 * x, -0.36, 0.36, TRAITV)
    s += seg((-0.5, PI - 0.55), (-0.5, PI), f"{VD},line width=1.1pt") + seg((0.5, 0), (0.5, 0.55), f"{VD},line width=1.1pt")
    s += point(-0.5, PI, BL) + point(0.5, 0, BL) + point(0, PI / 2, VD)
    s += gx(-0.5, "$-1/2$") + gx(0.5, "$1/2$") + gy(PI, "$\\pi$") + gy(PI / 2, "$\\pi/2$")
    s += etiq(0, PI / 2, "pente $-2$", LVW, ["north east", "east"], 0.15)
    s += legende("pente $-\\frac{2}{\\sqrt{1 - 4x^2}}$ : $-2$ en $0$,\\\\tangentes verticales en $\\pm\\frac{1}{2}$", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    s = repere_q(-1.3, 2.3, -1.0, 2.3, 1.45, 1.45, 1, 1, [-1, 1, 2], [-1, 1, 2])
    phi = lambda t: (math.exp(t) * math.cos(2 * t), math.exp(t) * math.sin(2 * t))  # noqa: E731
    pts_ = [phi(-3.0 + 3.62 * i / 300) for i in range(301)]
    POINTS["b5"] = (phi(0), (1.0, 2.0), math.hypot(1, 2))
    s += fleche([P(*p) for p in pts_], COURBE)
    s += vec((1, 0), (2, 2), ARV)
    s += point(1, 0, BL)
    s += etiq(1, 0, "$\\varphi(0) = 1$", LNW_, ["south east", "south", "east"])
    s += etiq(2, 2, "$\\varphi'(0) = 1 + 2\\mathrm{i}$", LVW, ["north west", "west", "north"])
    s += legende("$|\\varphi(t)| = \\mathrm{e}^t$, mais $|\\varphi'(t)| = \\sqrt{5}\\,\\mathrm{e}^t$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : primitives, équations différentielles
def c1_corrige():
    s = repere_q(0, 1.75, 0, 0.5, 3.0, 7.0, 0.25, 0.1, [], [0.1, 0.2, 0.3, 0.4])
    fc = lambda x: math.sin(x) * math.cos(x) ** 2  # noqa: E731
    POINTS["c1"] = ((1 - 0.5 ** 3) / 3, max(fc(i / 1000) for i in range(1048)))
    s = aire(fc, 0, PI / 3, FOND_V) + s
    s += courbe(fc, 0, 1.75, COURBE)
    s += vline(PI / 3, PROJV, 0, fc(PI / 3))
    s += gx(PI / 3, "$\\pi/3$", LV) + gx(PI / 2, "$\\pi/2$")
    s += etiq(1.35, fc(1.35), "$y = \\sin x\\,\\cos^2 x$", LNW_, ["north east", "east", "north"])
    s += legende("aire verte : $\\left[-\\frac{\\cos^3 x}{3}\\right]_0^{\\pi/3} = \\frac{1}{3} - \\frac{1}{24} = \\frac{7}{24}$", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    s = repere_q(-2.2, 0.9, -4.2, 2.0, 1.5, 0.72, 0.5, 1, [-2, -1], [-4, -2, 1])
    Cs = [-1.0, -0.5, 0.5, 1.0, 2.0]
    POINTS["c2"] = [(C, C * math.exp(3 * 0.2) - 2) for C in Cs]
    for C in Cs:
        s += courbe(lambda x, C=C: C * math.exp(3 * x) - 2, -2.2, 0.9, COURBEF)
    s += hline(-2, f"{VD},line width=1.6pt")
    s += noeud(X(-1.45), Y(-2.5), "$y = -2$ ($C = 0$)", LVW)
    s += noeud(X(-1.45), Y(-0.5), "$C > 0$", LNW_)
    s += noeud(X(-1.45), Y(-3.5), "$C < 0$", LNW_)
    s += legende("solutions $C\\,\\mathrm{e}^{3x} - 2$ ; la solution constante\\\\$y = -2$ vérifie $-3y = 6$", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    s = repere_q(0, 3.1, -0.6, 3.1, 1.55, 1.2, 0.5, 0.5, [1, 2, 3], [1, 2, 3])
    fc = lambda x: x * math.log(x) if x > 0 else 0.0  # noqa: E731
    POINTS["c3"] = (E * E + 1) / 4
    s = aire(fc, 1, E, FOND_V) + s
    s += courbe(fc, 0.0005, 3.1, COURBE, 300)
    s += vline(E, PROJV, 0, fc(E))
    s += gx(E, "$\\mathrm{e}$", LV)
    s += etiq(2.95, fc(2.95), "$y = x\\ln x$", LNW_, ["west", "north west"])
    s += legende("aire verte : $I = \\frac{\\mathrm{e}^2}{2} - \\frac{\\mathrm{e}^2 - 1}{4} = \\frac{\\mathrm{e}^2 + 1}{4} \\approx 2{,}097$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    s = repere_q(-0.9, 5.2, -1.4, 1.7, 0.9, 1.3, 1, 0.5, [1, 2, 3, 4, 5], [-1, 1])
    sol = lambda K: (lambda x: (x * x / 2 + K) * math.exp(-x))  # noqa: E731
    POINTS["c4"] = [sol(K)(1.0) for K in (-1, 0, 1)]
    s += courbe(sol(1), -0.9, 5.2, COURBEF) + courbe(sol(-1), -0.9, 5.2, COURBEF)
    s += courbe(sol(0), -0.9, 5.2, f"{VD},line width=1.6pt")
    s += etiq(1.0, sol(1)(1.0), "$K = 1$", LNW_, ["north east", "north"])
    s += etiq(1.0, sol(-1)(1.0), "$K = -1$", LNW_, ["south east", "south"])
    s += etiq(-0.55, sol(0)(-0.55), "$y_p$", LVW, ["east", "north east", "south east"])
    s += legende("$y_p(x) = \\frac{x^2}{2}\\,\\mathrm{e}^{-x}$ (en vert) ; les solutions\\\\$\\left(\\frac{x^2}{2} + K\\right)\\mathrm{e}^{-x}$ tendent vers $0$", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    s = repere_q(-3.1, 0.6, 0, 3.6, 1.4, 1.05, 0.5, 0.5, [-3, -2, -1], [1, 2, 3])
    yc = lambda x: (1 - 3 * x) * math.exp(3 * x) + 2  # noqa: E731
    POINTS["c5"] = (yc(0), (yc(1e-6) - yc(-1e-6)) / 2e-6)
    s += hline(2, DK)
    s += courbe(yc, -3.1, 0.6, COURBE, 300)
    s += seg((-0.45, 3), (0.45, 3), f"{VD},line width=1.6pt")
    s += point(0, 3, VD)
    s += etiq(0, 3, "$y(0) = 3$, $y'(0) = 0$", LVW, ["north west", "north"], 0.15)
    s += etiq(-2.6, 2, "$y = 2$", LOW, ["north", "south"], 0.12)
    s += legende("$y = (1 - 3x)\\,\\mathrm{e}^{3x} + 2$ : tangente\\\\horizontale en $0$, asymptote $y = 2$ en $-\\infty$", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : f(x) = e^{−x} sin(4x)
def x1_corrige():
    s = repere_q(0, 2.4, -0.6, 0.95, 2.2, 3.1, 0.25, 0.25, [1, 2], [-0.5, 0.5])
    POINTS["x1"] = (fE(0), (fE(1e-7) - fE(-1e-7)) / 2e-7)
    s += courbe(fE, 0, 2.4, COURBE, 300)
    s += courbe(lambda x: 4 * x, 0, 0.23, TRAITV)
    s += point(0, 0, VD)
    s += etiq(0.2, 0.8, "pente $f'(0) = 4$", LVW, ["north east", "east"], 0.1)
    s += legende("$f'(x) = \\mathrm{e}^{-x}\\big(4\\cos(4x) - \\sin(4x)\\big)$,\\\\$f'(0) = 4$", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    co = {"17f": (0, 17), "2f'": (8, -2), "f''": (-8, -15)}
    tot = tuple(sum(v[i] for v in co.values()) for i in range(2))
    POINTS["x2"] = (co, tot)
    lignes = [["", "$\\mathrm{e}^{-x}\\cos(4x)$", "$\\mathrm{e}^{-x}\\sin(4x)$"],
              ["$17f$", "$0$", "$17$"], ["$2f'$", "$8$", "$-2$"], ["$f''$", "$-8$", "$-15$"],
              ["somme", f"${tot[0]}$", f"${tot[1]}$"]]
    styles = {(4, 0): CV, (4, 1): CV, (4, 2): CV}
    s = tableau(0, 0, [1.6, 2.5, 2.5], 0.62, lignes, styles, {(4, 1): "otGreen!16", (4, 2): "otGreen!16"})
    s += legende("coefficients dans $f'' + 2f' + 17f$ : tout s'annule", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = repere_q(0, 1.75, -0.45, 1.05, 3.0, 3.0, 0.25, 0.25, [1], [-0.25, 0.5, 1])
    x0 = math.atan(4) / 4
    POINTS["x3"] = (x0, math.tan(4 * x0), fE(x0), math.exp(-PI / 8))
    s += courbe(lambda x: math.exp(-x), 0, 1.75, POINTILLE)
    s += courbe(fE, 0, 1.75, COURBE, 300)
    s += vline(PI / 8, DROITEO, -0.45, math.exp(-PI / 8))
    s += seg((x0 - 0.22, fE(x0)), (x0 + 0.22, fE(x0)), f"{VD},line width=1.4pt")
    s += vline(x0, PROJV, 0, fE(x0))
    s += point(x0, fE(x0), VD)
    s += etiq(x0, fE(x0), "$x_0 \\approx 0{,}331$", LVW, ["north west", "north"], 0.14)
    s += noeud(X(PI / 8) + 0.06, Y(-0.38), "$\\pi/8$", LO, "west")
    s += etiq(1.3, math.exp(-1.3), "$y = \\mathrm{e}^{-x}$", "legG" + W, ["north east", "north"])
    s += legende("$f'(x_0) = 0$ : $\\tan(4x_0) = 4$ ; le maximum\\\\vient avant $\\pi/8$, où $\\sin(4x) = 1$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s = repere_q(-1.15, 1.2, -1.0, 1.15, 2.35, 2.35, 0.5, 0.5, [-1, 1], [-1, 1])
    g = lambda x: (math.exp(-x) * math.cos(4 * x), math.exp(-x) * math.sin(4 * x))  # noqa: E731
    xm = 0.3
    Gm = g(xm)
    POINTS["x4"] = (Gm, math.hypot(*Gm), fE(xm))
    s += fleche([P(*g(1.75 * i / 300)) for i in range(301)], COURBE)
    s += seg((0, 0), Gm, f"{BL},line width=0.8pt,dash pattern=on 3pt off 2pt")
    s += seg((Gm[0], 0), Gm, f"{VD},line width=1.6pt")
    s += point(*Gm, VD) + point(1, 0, BL)
    s += etiq(*Gm, "$g(x)$", LVW, ["north east", "east", "north"])
    s += etiq(Gm[0], Gm[1] / 2, "$f(x)$", LVW, ["east", "south east"], 0.1)
    s += etiq(1, 0, "$g(0) = 1$", LNW_, ["south east", "north east", "south"])
    s += legende("$g(x) = \\mathrm{e}^{-x}\\,\\mathrm{e}^{4\\mathrm{i}x}$ : module $\\mathrm{e}^{-x}$,\\\\partie imaginaire $f(x)$ (en vert, pour $x = 0{,}3$)", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = repere_q(0, 2.4, -0.45, 0.8, 2.2, 3.4, 0.25, 0.25, [1, 2], [-0.25, 0.25, 0.5])
    POINTS["x5"] = (FE(0), max(abs((FE(x + 1e-6) - FE(x - 1e-6)) / 2e-6 - fE(x)) for x in [i / 100 for i in range(1, 240)]))
    s += courbe(fE, 0, 2.4, COURBEF, 300)
    s += courbe(FE, 0, 2.4, f"{VD},line width=1.6pt", 300)
    s += point(0, FE(0), VD) + point(PI / 4, FE(PI / 4), VD)
    s += etiq(0, FE(0), "$F(0) = -\\frac{4}{17}$", LVW, ["south east", "east"], 0.12)
    s += cles([(COURBEF, "$f$"), (f"{VD},line width=1.6pt", "$F$ (primitive)")])
    s += legende("$F$ croît là où $f > 0$ et décroît là où $f < 0$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def arches(cor):
    s = repere_q(0, 2.5, 0, 0.82, 2.1, 4.4, PI / 8, 0.2, [], [0.2, 0.4, 0.6, 0.8])
    fa = lambda x: abs(fE(x))  # noqa: E731
    fonds = [FOND_V, FOND_O, "otOrange!12"] if cor else [FOND_N] * 3
    pre = ""
    for n, coul in enumerate(fonds):
        pre += aire(fa, n * PI / 4, (n + 1) * PI / 4, coul)
    s = pre + s
    s += courbe(fa, 0, 2.5, COURBE, 400)
    for k in (1, 2, 3):
        s += gx(k * PI / 4, pi_t(Fr(k, 4)).replace("\\dfrac", "\\frac"))
    x0 = math.atan(4) / 4
    noms = ["$I_0$", "$I_1$", "$I_2$"]
    st = [LV, LO, LO] if cor else [LN] * 3
    for n in range(3):
        xp = x0 + n * PI / 4
        s += etiq(xp, fa(xp), noms[n], st[n] + W, ["north", "north east", "north west"], 0.1)
    if cor:
        I0 = 4 * (1 + math.exp(-PI / 4)) / 17
        POINTS["x6"] = [I0 * math.exp(-n * PI / 4) for n in range(3)]
        s += legende("$I_{n+1} = \\mathrm{e}^{-\\pi/4}\\,I_n$ avec $\\mathrm{e}^{-\\pi/4} \\approx 0{,}46$ ;\\\\$I_0 = \\frac{4\\left(1 + \\mathrm{e}^{-\\pi/4}\\right)}{17} \\approx 0{,}343$", LV)
    else:
        s += legende("les arches de $|f|$ sur $\\left[0\\,;\\frac{3\\pi}{4}\\right]$", "legG")
    return fig(s)


FIGURES["x6_enonce"] = arches(False)
FIGURES["x6_corrige"] = arches(True)


def x7_corrige():
    s = repere_q(0, 10.5, 0, 0.8, 0.5, 5.0, 1, 0.1, [2, 4, 6, 8, 10], [0.2, 0.4, 0.6, 0.8])
    q = math.exp(-PI / 4)
    I0 = 4 * (1 + q) / 17
    lim = I0 / (1 - q)
    A = [I0 * (1 - q ** N) / (1 - q) for N in range(1, 11)]
    POINTS["x7"] = (A, lim, 4 / 17)
    s += hline(lim, f"{VD},line width=1.2pt,dash pattern=on 4pt off 2pt")
    s += hline(4 / 17, DK)
    for N, v in enumerate(A, 1):
        s += point(N, v, BL)
    s += noeud(X(10.5) + 0.08, Y(lim), "$0{,}630$", LV, "west")
    s += noeud(X(10.5) + 0.08, Y(4 / 17), "$4/17$", LO, "west")
    s += etiq(1, A[0], "$A_1 = I_0$", LNW_, ["south east", "east"], 0.12)
    s += legende("$A_N = I_0\\,\\frac{1 - q^N}{1 - q} \\to \\frac{I_0}{1 - q} \\approx 0{,}630$ (vert) ;\\\\sans valeur absolue : $\\frac{4}{17}$ (orange)", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("solution de Cauchy :\\\\$y(0) = 0$, $y'(0) = 4$", "$f(0) = 0$, $f'(0) = 4$ ;\\\\unicité", True, "vraie"),
    ("$f$ périodique\\\\de période $\\frac{\\pi}{2}$", "$f\\left(x + \\frac{\\pi}{2}\\right)$\\\\$= \\mathrm{e}^{-\\pi/2}f(x)$", False, "fausse"),
    ("$|f(x)| \\le \\mathrm{e}^{-x}$", "$|\\sin(4x)| \\le 1$", True, "vraie"),
    ("maximums : raison\\\\$\\mathrm{e}^{-\\pi/4}$", "rapport $\\mathrm{e}^{-\\pi/2}$\\\\(deux arches)", False, "fausse"),
    ("$\\int_0^x f \\to 4/17$", "$F(x) \\to 0$ et\\\\$F(0) = -4/17$", True, "vraie"),
]


def x8_corrige():
    _reset()
    POINTS["x8"] = [ok for _, _, ok, _ in X8]
    return fig(verdicts(X8, [3.75, 3.2, 1.45], [0.5] + [1.1] * 5))


FIGURES["x8_corrige"] = x8_corrige()
