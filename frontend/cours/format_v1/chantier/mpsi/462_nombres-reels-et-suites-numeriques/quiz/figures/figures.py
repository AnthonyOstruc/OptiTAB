# -*- coding: utf-8 -*-
r"""Figures du quiz « Nombres réels et suites numériques » (MPSI, notion 462).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Ensembles de nombres emboîtés, borne supérieure non atteinte, valeur décimale approchée, bornes supérieures de
quatre parties, densité dans un petit intervalle ; monotonie de 3ⁿ/n!, bande autour d'une limite, rang explicite,
tableau de limites, suites adjacentes ; suites extraites de sin(nπ/2) + 1/(n + 1), rationnels qui tendent vers √3, escalier
d'une suite arithmético-géométrique, récurrence d'ordre 2, suite géométrique complexe et ses sommes ; épreuve :
méthode de Héron pour √11 (point fixe, minimum, symétrie, escalier, vitesse, verdicts, valeur décimale).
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
# ================================================================ outils du chapitre 462
from fractions import Fraction as _F

LNW_ = LN + W
FOND_V = "otGreen!18"
ESC = f"{OR},line width=1pt"
CADRE = "otNavy!55,line width=0.7pt"
R11 = math.sqrt(11)


def vline(x, st, ya=None, yb=None):
    y0, y1 = CTX["R"][2:4]
    return seg((x, y0 if ya is None else ya), (x, y1 if yb is None else yb), st)


def rect_r(x0, y0, x1, y1, st):
    """Rectangle (cm) dont les quatre côtés sont mémorisés pour le placement."""
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        CTX["segs"].append((p, q))
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"


def rond(x, y, coul, r=0.075):
    """Cercle vide (cm) : borne non atteinte."""
    CTX["boites"].append((x - r, y - r, x + r, y + r))
    return f"\\draw[{coul},line width=0.9pt,fill=white] ({f(x)},{f(y)}) circle ({r});\n"


def bande(y0, y1, coul):
    """Bande horizontale (unités du repère) sur toute la largeur : à placer AVANT le quadrillage."""
    x0, x1 = CTX["R"][:2]
    return f"\\fill[{coul}] ({f(X(x0))},{f(Y(y0))}) rectangle ({f(X(x1))},{f(Y(y1))});\n"


def fH(x):
    return (x + 11 / x) / 2


def escalier(fn, u0, n, ybas):
    """Escalier de u_{n+1} = fn(u_n) : départ sur la droite y = ybas, n marches ; rend (code, termes)."""
    us = [u0]
    pts = [(u0, ybas)]
    u = u0
    for _ in range(n):
        v = fn(u)
        pts += [(u, v), (v, v)]
        us.append(v)
        u = v
    s = ""
    for p, q in zip(pts, pts[1:]):
        s += seg(p, q, ESC)
    return s, us


# ================================================================ quiz 1 : nombres réels, borne supérieure, densité
def a1_corrige():
    _reset()
    B = [("R", 0.0, 0.0, 7.1, 3.3), ("Q", 0.15, 0.15, 5.5, 2.8), ("D", 0.3, 0.3, 4.15, 2.3),
         ("Z", 0.45, 0.45, 2.8, 1.8), ("N", 0.6, 0.6, 1.6, 1.3)]
    s = ""
    for _, x0, y0, x1, y1 in B:
        s += rect_r(x0, y0, x1, y1, CADRE)
    for (nom, x0, y0, x1, y1), suiv in zip(B, B[1:] + [None]):
        yc = (y1 + suiv[4]) / 2 if suiv else (y0 + y1) / 2
        s += noeud(x0 + 0.1, yc, f"$\\mathbb{{{nom}}}$", "leg,text=otNavy", "west")
    vals = [(1.3, 0.95, "$0$", LN), (2.2, 1.125, "$-3$", LN), (3.475, 1.3, "$\\frac{3}{2}$", LN),
            (4.825, 1.475, "$\\frac{2}{9}$", LN), (6.3, 1.65, "$\\frac{2}{9} + \\sqrt{3}$", LV)]
    POINTS["a1"] = (0, -3, _F(3, 2))
    for x, y, t, st in vals:
        s += noeud(x, y, t, st)
    s += legende("seul $\\frac{2}{9} + \\sqrt{3}$ est hors de $\\mathbb{Q}$ :\\\\rationnel $+$ irrationnel $=$ irrationnel", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    s = repere_q(0, 21, 0, 3.6, 0.3, 1.15, 5, 0.5, [5, 10, 15, 20], [1, 2, 3], vy=[(3, LV)])
    vals = [3 * n / (n + 4) for n in range(22)]
    POINTS["a2"] = vals
    s += hline(3, PROJV)
    for n, v in enumerate(vals):
        s += point(n, v, BL, 0.055)
    s += etiq(11, 3, "$\\sup A = 3$, jamais atteint", LVW, ["north"])
    s += legende("$\\frac{3n}{n + 4} = 3 - \\frac{12}{n + 4} < 3$ : $\\sup A = 3 \\notin A$,\\\\pas de plus grand élément", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    u = 2.0
    pos = lambda v: (v - 0.3835) * 1000 * u  # noqa: E731
    x = 5 / 13
    POINTS["a3"] = (x, math.floor(1000 * x))
    s = axe_gradue(pos(0.3826), pos(0.3858), 0, [pos(v) for v in (0.383, 0.384, 0.385)], [])
    for v in (0.383, 0.384, 0.385):
        s += noeud(pos(v), -0.22, nb(v), LV if v in (0.384, 0.385) else LG, "north")
    s += intervalle(pos(0.384), pos(0.385), 0, "f", "o", VD)
    s += pt((pos(x), 0), BL, 0.09)
    s += noeud(pos(x), 0.3, "$\\frac{5}{13} \\approx 0{,}384\\,6$", LN, "south")
    s += legende("$\\lfloor 1000 \\times \\frac{5}{13} \\rfloor = 384$ : $d_3 = 0{,}384$ par défaut,\\\\$0{,}385$ par excès", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    k = 1.15
    xa, xb = -2.75, 2.85
    ys = [0.0, -1.05, -2.1, -3.15]
    s = ""
    titres = ["$\\{x \\in \\mathbb{Q},\\ x^2 < 6\\}$", "$\\{(-1)^n/n,\\ n \\in \\mathbb{N}^*\\}$",
              "$\\mathbb{Z} \\cap \\left]-\\infty\\,;5/2\\right[$", "$\\{1 - 3^{-n},\\ n \\in \\mathbb{N}\\}$"]
    for y, t in zip(ys, titres):
        s += axe_gradue(xa * k, xb * k, y, [i * k for i in range(-2, 3)], [])
        s += noeud(xa * k, y + 0.2, t, "leg", "south west")
    # ligne 1 : les rationnels de ]-√6 ; √6[
    r6 = math.sqrt(6)
    s += f"\\draw[{BL},line width=1.7pt,dash pattern=on 1.2pt off 1.4pt] ({f(-r6 * k)},0) -- ({f(r6 * k)},0);\n"
    s += rond(-r6 * k, 0, BL) + rond(r6 * k, 0, VD, 0.09)
    s += noeud(r6 * k, 0.2, "$\\sqrt{6}$", LV, "south")
    # ligne 2 : (-1)^n / n
    v2 = [(-1) ** n / n for n in range(1, 13)]
    for v in v2:
        if v != 0.5:
            s += pt((v * k, ys[1]), BL, 0.05)
    s += pt((0.5 * k, ys[1]), VD, 0.09) + noeud(0.5 * k, ys[1] + 0.2, "$1/2$", LV, "south")
    # ligne 3 : entiers < 5/2
    for v in (-2, -1, 0, 1):
        s += pt((v * k, ys[2]), BL, 0.06)
    s += pt((2 * k, ys[2]), VD, 0.09) + noeud(2 * k, ys[2] + 0.2, "$2$", LV, "south")
    # ligne 4 : 1 - 3^{-n}
    v4 = [1 - 3 ** -n for n in range(0, 7)]
    for v in v4:
        s += pt((v * k, ys[3]), BL, 0.05)
    s += rond(1 * k, ys[3], VD, 0.09) + noeud(1 * k, ys[3] + 0.2, "$1$", LV, "south")
    POINTS["a4"] = (r6, max(v2), 2, v4)
    for i in range(-2, 3):
        s += noeud(i * k, ys[3] - 0.2, nb(i), LG, "north")
    s += legende("en vert, la borne supérieure :\\\\point plein si elle est atteinte (maximum),\\\\cercle si elle n'est pas atteinte", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    _reset()
    u = 5.0
    pos = lambda v: (v - 0.001) * 1000 * u  # noqa: E731
    irr = 0.001 + math.sqrt(2) / 10000
    POINTS["a5"] = (irr, 0.0015)
    s = axe_gradue(pos(0.00085), pos(0.00215), 0, [pos(0.001), pos(0.002)], [])
    s += f"\\draw[{BL},line width=2.2pt] ({f(pos(0.001))},0) -- ({f(pos(0.002))},0);\n"
    s += rond(pos(0.001), 0, BL, 0.08) + rond(pos(0.002), 0, BL, 0.08)
    s += noeud(pos(0.001), -0.22, "$0{,}001$", LG, "north") + noeud(pos(0.002), -0.22, "$0{,}002$", LG, "north")
    s += pt((pos(0.0015), 0), BL, 0.09)
    s += noeud(pos(0.0015), -0.22, "$0{,}001\\,5$\\\\décimal", LN, "north")
    s += pt((pos(irr), 0), VD, 0.09)
    s += noeud(pos(irr), 0.25, "$0{,}001 + \\frac{\\sqrt{2}}{10\\,000}$\\\\irrationnel", LV, "south")
    s += legende("l'intervalle contient des décimaux et des irrationnels ;\\\\$\\sqrt{3} + (1 - \\sqrt{3}) = 1$ : somme rationnelle", LV)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : suites, limites, monotonie
def b1_corrige():
    s = repere_q(0, 8.6, 0, 5.3, 0.72, 0.85, 1, 1, [1, 3, 4, 5, 6, 7, 8], range(1, 6))
    vals = [3 ** n / math.factorial(n) for n in range(9)]
    POINTS["b1"] = vals
    s += vline(2, PROJV, 0, 5.3)
    s += seg((2, 4.5), (3, 4.5), f"{VD},line width=1.1pt")
    for n, v in enumerate(vals):
        s += point(n, v, VD if n >= 2 else BL, 0.075)
    s += etiq(3, 4.5, "$u_3 = u_2$", LVW, ["east", "north east"], 0.12)
    s += gx(2, "$n_0 = 2$", LV)
    s += legende("$\\frac{u_{n+1}}{u_n} = \\frac{3}{n + 1} \\le 1$ dès que $n \\ge 2$", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    s = repere_q(0, 15.5, 2.7, 3.5, 0.4, 5, 1, 0.1, [5, 10, 15], [2.9, 3], vy=[(2.9, LO)])
    s = bande(2.95, 3.05, FOND_V) + s
    vals = [3 + 0.44 * (-1) ** n / (n + 1) for n in range(16)]
    N = next(n for n in range(16) if all(abs(v - 3) <= 0.05 for v in vals[n:]))
    POINTS["b2"] = (vals, N)
    s += hline(2.9, DROITEO)
    s += vline(N, PROJV)
    for n, v in enumerate(vals):
        s += point(n, v, VD if n >= N else BL, 0.07)
    s += noeud(X(N), Y(3.5) + 0.08, "$N$", LV, "south")
    s += legende("exemple : $u_n = 3 + \\frac{0{,}44\\,(-1)^n}{n + 1}$ ; dès le rang $N$,\\\\$|u_n - 3| \\le 0{,}05$ (bande verte), donc $u_n \\ge 2{,}95 > 2{,}9$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    s = repere_q(40, 130, 3.7, 4.08, 0.065, 9, 10, 0.1, [40, 60, 80, 100, 120], [3.8, 3.9, 4], vy=[(3.9, LV)])
    u = lambda n: (4 * n - 1) / (n + 2)  # noqa: E731
    POINTS["b3"] = (u(87), u(88))
    s += hline(4, POINTILLE) + hline(3.9, PROJV)
    s += vline(88, PROJV)
    for n in range(40, 131, 2):
        s += point(n, u(n), VD if n >= 88 else BL, 0.045)
    s += noeud(X(88), Y(4.08) + 0.08, "$N = 88$", LV, "south")
    s += legende("$|u_n - 4| = \\frac{9}{n + 2} \\le 0{,}1 \\iff n + 2 \\ge 90 \\iff n \\ge 88$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    lignes = [["suite", "méthode", "limite"],
              ["$\\sqrt{4n^2 + n} - 2n$", "quantité conjuguée", "$\\dfrac{1}{4}$"],
              ["$\\left(1 + \\dfrac{2}{n}\\right)^n$", "exponentielle", "$\\mathrm{e}^2$"],
              ["$\\dfrac{\\lfloor n\\sqrt{3}\\rfloor}{n}$", "encadrement", "$\\sqrt{3}$"],
              ["$\\dfrac{n^2 + 2^n}{3^n}$", "terme dominant $3^n$", "$0$"]]
    styles = {(i, 2): CV for i in range(1, 5)}
    s = tableau(0, 0, [2.6, 3.4, 1.2], [0.62, 1.05, 1.05, 1.05, 1.05], lignes, styles)
    POINTS["b4"] = (0.25, math.e ** 2, math.sqrt(3), 0)
    s += legende("on lève chaque forme indéterminée\\\\avant de conclure", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    s = repere_q(0, 8.6, 0.95, 1.55, 0.72, 6, 1, 0.1, range(1, 9), [1, 1.1, 1.3, 1.4, 1.5])
    a = [sum(1 / k ** 3 for k in range(1, n + 1)) for n in range(1, 9)]
    b = [a[n - 1] + 1 / (2 * n * n) for n in range(1, 9)]
    ell = sum(1 / k ** 3 for k in range(1, 200000))
    POINTS["b5"] = (a, b, ell)
    s += hline(ell, PROJV)
    for n in range(1, 9):
        s += point(n, a[n - 1], VD if n == 2 else BL, 0.065)
        s += point(n, b[n - 1], VD if n == 2 else OR, 0.065)
    s += gy(ell, "$\\ell$", LV)
    s += etiq(1, a[0], "$a_n$", LNW_, ["east", "south east"], 0.12)
    s += etiq(1, b[0], "$b_n$", f"leg,text={OR}" + W, ["east", "north east"], 0.12)
    s += legende("$a_2 = \\frac{9}{8} \\le \\ell \\le b_2 = \\frac{5}{4}$ ; $b_n - a_n = \\frac{1}{2n^2} \\to 0$ ;\\\\$\\ell \\approx 1{,}202$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : suites extraites, complexes, particulières
def c1_corrige():
    s = repere_q(0, 16.5, -1.6, 1.7, 0.38, 1.1, 1, 0.5, [4, 8, 12, 16], [1])
    s += gy(-1, "$-1$")
    vals = [math.sin(n * PI / 2) + 1 / (n + 1) for n in range(17)]
    POINTS["c1"] = vals
    s += hline(1, PROJV) + hline(-1, DROITEO)
    for n, v in enumerate(vals):
        s += point(n, v, VD if n % 4 == 1 else (OR if n % 4 == 3 else BL), 0.07)
    s += etiq(11, 1, "$u_{4n+1} \\to 1$", LVW, ["north"], 0.2)
    s += etiq(11, -1, "$u_{4n+3} \\to -1$", f"leg,text={OR}" + W, ["south"], 0.12)
    s += etiq(14.5, 0, "$u_{2n} \\to 0$", LNW_, ["south", "north"], 0.15)
    s += legende("trois suites extraites de limites différentes :\\\\$(u_n)$ n'a pas de limite", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    s = repere_q(0, 5.6, 0.9, 1.85, 1.05, 4, 1, 0.1, range(0, 6), [1, 1.5])
    r3 = math.sqrt(3)
    d = [math.floor(10 ** n * r3) / 10 ** n for n in range(6)]
    POINTS["c2"] = d
    s += hline(r3, PROJV)
    s += gy(r3, "$\\sqrt{3}$", LV)
    for n, v in enumerate(d):
        s += point(n, v, BL, 0.07)
    s += etiq(0, d[0], "$1$", LNW_, ["east", "north east"], 0.12)
    s += etiq(1, d[1], "$1{,}7$", LNW_, ["south east", "south"], 0.12)
    s += etiq(2, d[2], "$1{,}73$", LNW_, ["south", "south east"], 0.12)
    s += legende("$d_n = \\frac{\\lfloor 10^n\\sqrt{3}\\rfloor}{10^n}$ : des rationnels qui tendent vers $\\sqrt{3}$ ;\\\\$f(d_n) = 0$ et $f$ continue : $f(\\sqrt{3}) = 0$", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    s = repere_q(0, 5.6, 0, 5.6, 1.05, 1.05, 1, 1, [1, 2], [1, 2, 3, 4, 5], vy=[(3, LV)])
    g = lambda x: 2 * x / 3 + 1  # noqa: E731
    s += seg((0, 0), (5.6, 5.6), DROITE)
    s += courbe(g, 0, 5.6, COURBE)
    e, us = escalier(g, 5, 4, 0)
    POINTS["c3"] = (us, 2 * (2 / 3) ** 13, 2 * (2 / 3) ** 14)
    s += e
    for u_ in us[1:3]:
        s += seg((u_, u_), (u_, 0), PROJ)
    s += point(3, 3, VD, 0.08)
    s += gx(5, "$u_0$") + gx(us[1], "$u_1$") + gx(us[2], "$u_2$") + gx(3, "$3$", LV)
    s += etiq(2.4, g(2.4), "$y = 2x/3 + 1$", LNW_, ["north west", "north"])
    s += etiq(4.9, 4.9, "$y = x$", "legG" + W, ["north west", "west"])
    s += legende("$|u_n - 3| = 2\\left(\\frac{2}{3}\\right)^n$ : $\\approx 0{,}0103$ pour $n = 13$,\\\\$\\approx 0{,}0069$ pour $n = 14$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    u = [2, 7]
    for _ in range(3):
        u.append(5 * u[-1] - 6 * u[-2])
    form = [3 ** (n + 1) - 2 ** n for n in range(5)]
    POINTS["c4"] = (u, form)
    lignes = [["$n$"] + [f"${n}$" for n in range(5)],
              ["récurrence"] + [f"${v}$" for v in u],
              ["$3^{n+1} - 2^n$"] + [f"${v}$" for v in form]]
    styles = {(2, j): CV for j in range(6)}
    s = tableau(0, 0, [2.3, 0.8, 0.8, 0.8, 0.9, 0.9], 0.62, lignes, styles, {(2, j): "otGreen!16" for j in range(1, 6)})
    s += legende("la formule $u_n = 3^{n+1} - 2^n$ redonne les termes\\\\calculés par la récurrence", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    s = repere_q(-0.2, 1.5, -0.15, 0.8, 3.6, 3.6, 0.25, 0.25, [0.5, 1], [0.25, 0.5])
    q = complex(1 / 3, 1 / 3)
    z = [q ** n for n in range(12)]
    S = [sum(z[: n + 1]) for n in range(12)]
    POINTS["c5"] = (z[4], S[-1])
    s += fleche([P(w.real, w.imag) for w in z], f"{BL},line width=0.9pt")
    s += fleche([P(w.real, w.imag) for w in S], f"{VD},line width=0.9pt")
    for w in z[1:8]:
        s += point(w.real, w.imag, BL, 0.05)
    for w in S[1:8]:
        s += point(w.real, w.imag, VD, 0.05)
    s += point(1, 0, BL, 0.07) + point(1.2, 0.6, VD, 0.09)
    s += etiq(1, 0, "$z_0 = 1$", LNW_, ["south east", "south"])
    s += etiq(1 / 3, 1 / 3, "$z_1$", LNW_, ["north west", "north"])
    s += etiq(0, 2 / 9, "$z_2$", LNW_, ["north west", "west"])
    s += etiq(1.2, 0.6, "$\\frac{6 + 3\\mathrm{i}}{5}$", LVW, ["west", "south west"], 0.16)
    s += legende("bleu : $z_n = q^n \\to 0$ ($|q| = \\frac{\\sqrt{2}}{3} < 1$) ;\\\\vert : $\\sum_{k=0}^{n} z_k \\to \\frac{1}{1 - q} = \\frac{6 + 3\\mathrm{i}}{5}$", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : méthode de Héron pour √11
def x1_corrige():
    s = repere_q(0, 6.4, 0, 6.4, 0.85, 0.85, 1, 1, [1, 2, 4, 5, 6], [1, 2, 4, 5, 6])
    POINTS["x1"] = (R11, fH(R11))
    s += seg((0, 0), (6.4, 6.4), DROITE)
    s += courbe(fH, 0.9, 6.4, COURBE, 300)
    s += seg((R11, R11), (R11, 0), PROJV) + seg((R11, R11), (0, R11), PROJV)
    s += point(R11, R11, VD, 0.08)
    s += gx(R11, "$\\sqrt{11}$", LV) + gy(R11, "$\\sqrt{11}$", LV)
    s += etiq(1.4, fH(1.4), "$\\mathcal{C}_f$", LNW_, ["north east", "east"])
    s += etiq(5.6, 5.6, "$y = x$", "legG" + W, ["north west", "west"])
    s += legende("$f(x) = x \\iff \\frac{11}{x} = x \\iff x^2 = 11$ ($x > 0$)", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    s = repere_q(0, 6.4, 0, 6.4, 0.85, 0.85, 1, 1, [1, 2, 4, 5, 6], [1, 2, 4, 5, 6])
    xs = [0.9 + 5.5 * i / 400 for i in range(401)]
    POINTS["x2"] = min(fH(x) - R11 for x in xs)
    s += hline(R11, PROJV)
    s += courbe(fH, 0.9, 6.4, COURBE, 300)
    s += point(R11, R11, VD, 0.08)
    s += gy(R11, "$\\sqrt{11}$", LV)
    s += etiq(1.4, fH(1.4), "$\\mathcal{C}_f$", LNW_, ["north east", "east"])
    s += etiq(R11, R11, "minimum", LVW, ["south", "south east"], 0.14)
    s += legende("$f(x) - \\sqrt{11} = \\frac{(x - \\sqrt{11})^2}{2x} \\ge 0$ :\\\\la courbe reste au-dessus de la droite $y = \\sqrt{11}$", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    u = [_F(3)]
    for _ in range(2):
        u.append((u[-1] + _F(11) / u[-1]) / 2)
    POINTS["x3"] = u
    lignes = [["$n$", "$u_n$", "valeur approchée"],
              ["$0$", "$3$", "$3$"],
              ["$1$", "$\\dfrac{10}{3}$", "$3{,}333\\,333$"],
              ["$2$", "$\\dfrac{199}{60}$", "$3{,}316\\,667$"],
              ["", "$\\sqrt{11}$", "$3{,}316\\,625$"]]
    styles = {(3, 0): CV, (3, 1): CV, (3, 2): CV}
    s = tableau(0, 0, [0.9, 1.6, 3.5], [0.65, 0.65, 1.0, 1.0, 0.65], lignes, styles,
                {(3, j): "otGreen!16" for j in range(3)})
    s += legende("$u_2 - \\sqrt{11} \\approx 4{,}2 \\times 10^{-5}$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s = repere_q(0, 6.4, 0, 6.4, 0.85, 0.85, 1, 1, [1, 3, 4, 6], [1, 2, 3, 5, 6])
    POINTS["x4"] = (fH(2), fH(5.5))
    s += courbe(fH, 0.9, 6.4, COURBE, 300)
    s += seg((2, 3.75), (5.5, 3.75), PROJV)
    s += seg((2, 3.75), (2, 0), PROJ) + seg((5.5, 3.75), (5.5, 0), PROJ)
    s += seg((R11 - 0.9, R11), (R11 + 0.9, R11), f"{VD},line width=1.1pt")
    s += point(2, 3.75, VD, 0.08) + point(5.5, 3.75, VD, 0.08) + point(R11, R11, VD, 0.06)
    s += gx(2, "$2$", LV) + gx(5.5, "$5{,}5$", LV) + gy(3.75, "$3{,}75$", LV)
    s += etiq(1.4, fH(1.4), "$\\mathcal{C}_f$", LNW_, ["north east", "east"])
    s += legende("$f\\left(\\frac{11}{x}\\right) = f(x)$ : $f(2) = f(5{,}5) = 3{,}75$ ;\\\\$f'(\\sqrt{11}) = 0$ : tangente horizontale", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = repere_q(2.95, 3.4, 2.95, 3.4, 13, 13, 0.05, 0.05, [3.1, 3.2], [3, 3.1, 3.2])
    s += seg((2.95, 2.95), (3.4, 3.4), DROITE)
    s += courbe(fH, 2.95, 3.4, COURBE, 200)
    e, us = escalier(fH, 3, 3, 2.95)
    POINTS["x5"] = us
    s += e
    s += seg((us[1], us[1]), (us[1], 2.95), PROJ)
    s += point(R11, R11, VD, 0.08)
    s += gx(3, "$u_0$") + gx(us[1], "$u_1$") + gy(R11, "$\\sqrt{11}$", LV)
    s += etiq(3.02, fH(3.02), "$\\mathcal{C}_f$", LNW_, ["north east", "north"])
    s += etiq(3.36, 3.36, "$y = x$", "legG" + W, ["south east", "east"])
    s += legende("escalier : $u_0 = 3$, $u_1 = \\frac{10}{3}$, puis $u_2 \\approx \\sqrt{11}$ ;\\\\décroissante dès le rang $1$, minorée par $\\sqrt{11}$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    lignes = [["$n$", "majoration de $e_n$", "valeur de $e_n$"],
              ["$2$", "$10^{-4}$", "$4{,}2 \\times 10^{-5}$"],
              ["$3$", "$\\frac{10^{-8}}{6} \\approx 1{,}7 \\times 10^{-9}$", "$2{,}6 \\times 10^{-10}$"],
              ["$4$", "$\\frac{10^{-16}}{216} \\approx 4{,}6 \\times 10^{-19}$", "$1{,}1 \\times 10^{-20}$"]]
    styles = {(i, 1): CV for i in range(1, 4)}
    s = tableau(0, 0, [0.7, 3.7, 2.3], [0.55, 0.6, 0.9, 0.9], lignes, styles)
    POINTS["x6"] = (1e-8 / 6, 1e-16 / 216)
    s += legende("$e_4 \\le 4{,}6 \\times 10^{-19} \\le 10^{-18}$ : $k = 18$ ;\\\\les décimales exactes doublent à chaque pas", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


X7 = [
    ("$u_n \\in \\mathbb{Q}$", "récurrence :\\\\$u_{n+1} \\in \\mathbb{Q}$", True, "vraie"),
    ("$\\inf A = \\sqrt{11}$", "minorant, et\\\\$u_n \\to \\sqrt{11}$", True, "vraie"),
    ("plus petit\\\\élément", "$\\sqrt{11} \\notin \\mathbb{Q}$,\\\\donc $\\sqrt{11} \\notin A$", False, "fausse"),
    ("plus grand\\\\minorant dans $\\mathbb{Q}$", "densité de $\\mathbb{Q}$", False, "fausse"),
    ("$u_n < \\sqrt{11} + \\varepsilon$", "car $u_n \\to \\sqrt{11}$", True, "vraie"),
]


def x7_corrige():
    _reset()
    POINTS["x7"] = [ok for _, _, ok, _ in X7]
    return fig(verdicts(X7, [3.0, 2.9, 1.4], [0.6] + [1.1] * 5))


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    _reset()
    u = 5.0
    d6 = 3.316624
    pos = lambda v: (v - d6) * 1e6 * u  # noqa: E731
    u3 = 79201 / 23880
    POINTS["x8"] = (u3, R11)
    s = axe_gradue(pos(d6 - 0.15e-6), pos(d6 + 1.15e-6), 0, [pos(d6), pos(d6 + 1e-6)], [])
    s += intervalle(pos(d6), pos(d6 + 1e-6), 0, "f", "o", VD)
    s += noeud(pos(d6), -0.22, "$3{,}316\\,624$", LV, "north") + noeud(pos(d6 + 1e-6), -0.22, "$3{,}316\\,625$", LG, "north")
    s += pt((pos(R11), 0), BL, 0.09)
    s += noeud(pos(R11), 0.3, "$\\sqrt{11}$ et $u_3$\\\\(écart $\\le 2 \\times 10^{-9}$)", LN, "south")
    s += legende("$3{,}316\\,624 \\le \\sqrt{11} < 3{,}316\\,625$ :\\\\$d_6 = 3{,}316\\,624$", LV)
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
