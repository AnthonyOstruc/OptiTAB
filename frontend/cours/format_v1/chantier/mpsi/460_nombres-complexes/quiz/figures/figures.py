# -*- coding: utf-8 -*-
r"""Figures du quiz « Nombres complexes » (MPSI, notion 460).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Quotient dans le plan complexe, somme des puissances de i (chemin de pas tournants), modules par Pythagore,
cercles, disque et médiatrice, disque |z| ≤ 2 et distances extrêmes ; forme trigonométrique, rotation par
e^{iπ/4}, linéarisation (courbes), arguments principaux, tableau de verdicts ; second degré, racines sixièmes de
l'unité, solutions de e^z = −3i, racines cubiques de 8i, similitude z ↦ (1 − i)z + 2i ; épreuve : racines de
P(z) = z³ + 6z + 20, triangle rectangle isocèle, cercle circonscrit, puissances de b − a.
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
def a1_corrige():
    s = repere_q(-0.6, 2.8, -0.6, 3.5, 1.3, 1.3, 1, 1, [1, 2], [1, 2, 3])
    POINTS["a1"] = [(1, 3), (1, 1), (2, 1)]
    s += vec((0, 0), (1, 3), ARB) + vec((0, 0), (1, 1), ARB) + vec((0, 0), (2, 1), ARV)
    s += pt_r((1, 3), BL) + pt_r((1, 1), BL) + pt_r((2, 1), VD, 0.085)
    s += etiq(1, 3, "$1 + 3\\mathrm{i}$", LNW, ["east", "north east", "south east"])
    s += etiq(1, 1, "$1 + \\mathrm{i}$", LNW, ["north", "north west", "west"])
    s += etiq(2, 1, "$2 + \\mathrm{i}$", LVW, ["east", "north east", "south east"])
    s += legende("$\\dfrac{|1 + 3\\mathrm{i}|}{|1 + \\mathrm{i}|} = \\dfrac{\\sqrt{10}}{\\sqrt{2}} = \\sqrt{5} = |2 + \\mathrm{i}|$\\\\"
                 "en vert : le quotient $2 + \\mathrm{i}$", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    L = 2.4
    O_, A1, B1, C1 = (0, 0), (L, 0), (L, L), (0, L)
    s = f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (-0.7,0) -- ({f(L + 0.9)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,-0.7) -- (0,{f(L + 0.9)});\n"
    CTX["axes_segs"] = [((-0.7, 0), (L + 0.9, 0)), ((0, -0.7), (0, L + 0.9))]
    for p, q in ((O_, A1), (A1, B1), (B1, C1), (C1, O_)):
        m = mi(p, q)
        s += fleche([p, m], ARB) + trait(m, q, TRAIT)
    POINTS["a2"] = [sum(1j ** k for k in range(n + 1)) for n in range(11)]
    s += pt(O_, BL) + pt(A1, BL) + pt(B1, BL) + pt(C1, VD, 0.1)
    s += etiq(L / 2, 0, "$k = 0, 4, 8$", LN, ["south"], 0.12, cm=True)
    s += etiq(L, L / 2, "$k = 1, 5, 9$", LN, ["east"], 0.12, cm=True)
    s += etiq(L / 2, L, "$k = 2, 6, 10$", LN, ["north"], 0.12, cm=True)
    s += etiq(0, L / 2, "$k = 3, 7$", LN, ["west"], 0.12, cm=True)
    s += etiq(0, 0, "$O$", LG, ["south west"], 0.08, cm=True)
    s += etiq(L, 0, "$1$", LN, ["south east", "east"], 0.1, cm=True)
    s += etiq(L, L, "$1 + \\mathrm{i}$", LN, ["north east", "east"], 0.1, cm=True)
    s += etiq(0, L, "arrivée : $\\mathrm{i}$", LV, ["north west", "west"], 0.1, cm=True)
    s += legende("chaque pas $\\mathrm{i}^k$ tourne d'un quart de tour ;\\\\"
                 "8 pas font deux tours ; les pas $8$, $9$, $10$ mènent en $\\mathrm{i}$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    k1 = 0.27
    P5 = (5 * k1, -12 * k1)
    POINTS["a3"] = (math.hypot(5, 12), math.hypot(1, 1))
    s = trait((0, 0), (P5[0], 0), PROJ) + trait((P5[0], 0), P5, PROJ)
    s += fleche([(0, 0), P5], ARB) + pt((0, 0), BL) + pt(P5, BL)
    s += angle_droit((0, 0), (P5[0], 0), P5, "otMuted,line width=0.5pt", 0.16)
    s += etiq(P5[0] / 2, 0, "$5$", LN, ["north"], 0.08, cm=True)
    s += etiq(P5[0], P5[1] / 2, "$12$", LN, ["east"], 0.1, cm=True)
    s += etiq(P5[0] / 2, P5[1] / 2, "$13$", LV, ["south west", "west"], 0.1, cm=True)
    s += etiq(0, 0, "$O$", LG, ["north west", "west"], 0.08, cm=True)
    s += etiq(*P5, "$5 - 12\\mathrm{i}$", LN, ["south", "south east", "east"], 0.1, cm=True)
    s += noeud(P5[0] / 2 + 0.2, 0.62, "$|5 - 12\\mathrm{i}| = 13$", LV, "south")
    k2, x0, y0 = 1.5, 3.9, -2.2
    O2, A2, Q = (x0, y0), (x0 + k2, y0), (x0 + k2, y0 + k2)
    s += trait(O2, A2, PROJ) + trait(A2, Q, PROJ) + fleche([O2, Q], ARB) + pt(O2, BL) + pt(Q, BL)
    s += angle_droit(O2, A2, Q, "otMuted,line width=0.5pt", 0.16)
    s += etiq(*mi(O2, A2), "$1$", LN, ["south"], 0.08, cm=True)
    s += etiq(*mi(A2, Q), "$1$", LN, ["east"], 0.1, cm=True)
    s += etiq(*mi(O2, Q), "$\\sqrt{2}$", LV, ["north west", "west"], 0.1, cm=True)
    s += etiq(*O2, "$O$", LG, ["south west", "west"], 0.08, cm=True)
    s += etiq(*Q, "$1 + \\mathrm{i}$", LN, ["north", "north east", "east"], 0.1, cm=True)
    s += noeud(x0 + k2 / 2 + 0.2, 0.62, "$|1 + \\mathrm{i}| = \\sqrt{2}$", LV, "south")
    s += legende("$\\left|\\dfrac{(5 - 12\\mathrm{i})^2}{(1 + \\mathrm{i})^6}\\right| = \\dfrac{13^2}{\\sqrt{2}^{\\,6}} = \\dfrac{169}{8}$"
                 " : rien à développer", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    s = repere_q(-3.6, 4.6, -5.6, 5.6, 0.62, 0.62, 1, 1, [-2, 2, 4], [-4, -2, 2, 4])
    POINTS["a4"] = [((-1, 3), 2), ((0, -2), 3), (1, -1), ((2, 0), 2)]
    s = disque((0, -2), 3, "otOrange!10") + s
    s += cercle_r((0, -2), 3, f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt")
    s += cercle_r((-1, 3), 2, f"{BL},line width=1.2pt")
    s += cercle_r((2, 0), 2, f"{RG},line width=1.2pt")
    s += seg((-3.6, 3.6), (4.6, -4.6), f"{VD},line width=1.3pt")
    s += pt_r((-1, 3), BL) + pt_r((0, -2), OR) + pt_r((2, 0), RG)
    s += etiq(-1 + 2 * math.cos(3 * PI / 4), 3 + 2 * math.sin(3 * PI / 4), "(1)", LNW, ["north west", "west", "north"])
    s += etiq(3 * math.cos(5 * PI / 4), -2 + 3 * math.sin(5 * PI / 4), "(2)", LOW, ["south west", "west", "south"])
    s += etiq(4.1, -4.1, "(3)", LVW, ["north east", "east", "south west"])
    s += etiq(2 + 2 * math.cos(PI / 4), 2 * math.sin(PI / 4), "(4)", LRW, ["north east", "east", "north"])
    s += legende("(1) à (4) : les conditions dans l'ordre de l'énoncé ;\\\\"
                 "le disque (2) est ouvert : son bord (pointillé) est exclu", LG)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5(cor):
    s = repere_q(-2.6, 4.8, -3.6, 2.6, 0.72, 0.72, 1, 1, [-2, 2], [-2, 2])
    POINTS["a5"] = [(4, 0), (0, -3)]
    s = disque((0, 0), 2, "otNavy!10") + s
    s += cercle_r((0, 0), 2, f"{BL},line width=1.2pt")
    if not cor:
        s += noeud(X(-1.0), Y(0.55), "$|z| \\le 2$", LN + ",fill=otNavy!10")
    s += pt_r((4, 0), "otInk") + pt_r((0, -3), "otInk")
    s += etiq(4, 0, "$4$", "leg,text=otInk" + W, ["north east", "north", "south east"])
    s += etiq(0, -3, "$-3\\mathrm{i}$", "leg,text=otInk" + W,
              ["west", "south west", "south"] if cor else ["east", "south east", "west"])
    if not cor:
        s += legende("le disque $|z| \\le 2$ et deux points des axes", LG)
        return fig(s)
    s += cote(X(2), X(4), Y(0.5), "$2$", LVW, VD)
    s += seg((0, 2), (1.4, 2), PROJ) + seg((0, -3), (1.4, -3), PROJ)
    s += cote_v(X(1.25), Y(-3), Y(2), "$5$", LVW, VD, "east")
    s += cote_v(X(0.45), Y(-3), Y(-2), "$1$", LOW, OR, "east")
    s += pt_r((2, 0), OR, 0.085) + pt_r((0, -2), OR, 0.085)
    s += etiq(2, 0, "$z = 2$", LOW, ["south east", "south", "south west"])
    s += legende("en vert : $|z - 4| \\ge 4 - 2$ et $|z + 3\\mathrm{i}| \\le 3 + 2$ ;\\\\"
                 "en orange : $z = 2$ et $z = -2\\mathrm{i}$,\\\\contre-exemples des affirmations 1 et 3", LV)
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ================================================================ quiz 2 : module 1, trigonométrie, forme trigonométrique
def b1_corrige():
    s = repere_q(-0.8, 2.8, -3.6, 1.0, 1.15, 1.15, 1, 1, [1], [-3, -2, -1], vy=[(-3, LV)])
    s += gx(R3, "$\\sqrt{3}$", LV)
    POINTS["b1"] = (R3, -3.0, math.hypot(R3, 3), math.atan2(-3, R3))
    s += seg((R3, -3), (R3, 0), PROJN) + seg((R3, -3), (0, -3), PROJN)
    s += vec((0, 0), (R3, -3), ARV)
    s += arc_c(0, -PI / 3, 0.75, f"{VD},line width=1.3pt", P(0, 0))
    s += pt_r((0, 0), BL) + pt_r((R3, -3), VD, 0.085)
    s += etiq(*Mc(-PI / 6, 0.85), "$-\\dfrac{\\pi}{3}$", LVW, ["east", "south east"], 0.06, cm=True)
    s += etiq(R3 * 0.55, -3 * 0.55, "$2\\sqrt{3}$", LVW, ["south west", "west"])
    s += etiq(R3, -3, "$\\sqrt{3} - 3\\mathrm{i}$", LNW, ["east", "south east", "south"])
    s += legende("$\\cos\\theta = \\dfrac{\\sqrt{3}}{2\\sqrt{3}} = \\dfrac{1}{2}$, $\\sin\\theta = \\dfrac{-3}{2\\sqrt{3}} = -\\dfrac{\\sqrt{3}}{2}$ :"
                 " $\\theta = -\\dfrac{\\pi}{3}$", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    R = 2.2
    t1, t2 = 5 * PI / 12, 2 * PI / 3
    POINTS["b2"] = (t1 + PI / 4, Mc(t2, 1))
    s = cercle_u(R)
    s += trait((0, 0), Mc(t1, R), TRAITF) + trait((0, 0), Mc(t2, R), f"{VD},line width=1.3pt")
    s += arc_c(t1 + 0.04, t2 - 0.04, R + 0.38, ARO)
    x2, _ = Mc(t2, R)
    s += trait(Mc(t2, R), (x2, 0), PROJV)
    s += pt(Mc(t1, R), BL, 0.08) + pt(Mc(t2, R), VD, 0.09)
    s += lab_c(t1, R, "$\\mathrm{e}^{5\\mathrm{i}\\pi/12}$", LN, d=0.14)
    s += lab_c(t2, R, "$\\mathrm{e}^{2\\mathrm{i}\\pi/3}$", LV, d=0.14)
    s += etiq(*Mc((t1 + t2) / 2, R + 0.45), "$+\\dfrac{\\pi}{4}$", LO, ["north", "north west", "north east"], 0.05, cm=True)
    s += etiq(x2, 0, "$-\\dfrac{1}{2}$", LVW, ["south", "south west"], 0.1, cm=True)
    s += legende("$\\dfrac{5\\pi}{12} + \\dfrac{\\pi}{4} = \\dfrac{2\\pi}{3}$ : le point tourne d'un huitième de tour ;\\\\"
                 "$\\mathrm{e}^{2\\mathrm{i}\\pi/3} = -\\dfrac{1}{2} + \\dfrac{\\sqrt{3}}{2}\\mathrm{i}$", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    s = repere_q(0, 2 * PI, -0.5, 0.5, 1.12, 4.0, PI / 2, 0.25, [], [], axes=True)
    for q in (Fr(1, 2), Fr(1), Fr(3, 2), Fr(2)):
        s += gx(float(q) * PI, pi_t(q))
    s += gy(0.25, "$\\frac{1}{4}$") + gy(-0.25, "$-\\frac{1}{4}$") + gy(0, "$0$")
    f1 = lambda t: math.cos(t) * math.sin(t) ** 2
    f2 = lambda t: math.cos(t) / 4
    f3 = lambda t: -math.cos(3 * t) / 4
    POINTS["b3"] = max(abs(f1(t) - f2(t) - f3(t)) for t in [i / 100 for i in range(629)])
    s += courbe(f2, 0, 2 * PI, DK) + courbe(f3, 0, 2 * PI, f"{VD},line width=1.2pt")
    s += courbe(f1, 0, 2 * PI, f"{BL},line width=1.6pt")
    s += cles([(f"{BL},line width=1.6pt", "$\\cos t\\,\\sin^2 t$"), (DK, "$\\frac{1}{4}\\cos t$"),
               (f"{VD},line width=1.2pt", "$-\\frac{1}{4}\\cos(3t)$")])
    s += legende("la courbe bleue est la somme des deux autres :\\\\$\\alpha = \\frac{1}{4}$ et $\\beta = -\\frac{1}{4}$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

B4 = [("$(1 - \\mathrm{i})^3 = -2 - 2\\mathrm{i}$", Fr(-3, 4)),
      ("$-3\\,\\mathrm{e}^{\\mathrm{i}\\pi/5} = 3\\,\\mathrm{e}^{6\\mathrm{i}\\pi/5}$", Fr(-4, 5)),
      ("$\\dfrac{\\mathrm{i}}{1 - \\mathrm{i}} = \\dfrac{-1 + \\mathrm{i}}{2}$", Fr(3, 4)),
      ("$1 + \\mathrm{e}^{\\mathrm{i}\\pi/3} = \\sqrt{3}\\,\\mathrm{e}^{\\mathrm{i}\\pi/6}$", Fr(1, 6))]


def b4_corrige():
    _reset()
    R = 1.0
    centres = [(0, 0), (3.7, 0), (0, -4.0), (3.7, -4.0)]
    POINTS["b4"] = [q for _, q in B4]
    s = ""
    for (titre, q), c in zip(B4, centres):
        s += cercle_u(R, c, O=False)
        s += noeud(c[0], c[1] + 1.45, titre, LN, "south")
    for (titre, q), c in zip(B4, centres):
        t = float(q) * PI
        s += arc_c(0, t, 0.42 * R, f"{VD},line width=1.3pt", c)
        s += trait(c, Mc(t, R, c), f"{VD},line width=1.1pt")
        s += pt(Mc(t, R, c), VD, 0.08)
    for (titre, q), c in zip(B4, centres):
        s += lab_c(float(q) * PI, R, pi_t(q), LV, c, d=0.12)
    s += legende("en vert : l'argument principal, dans $\\left]-\\pi\\,;\\pi\\right]$", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

X5B = [
    ("$\\mathrm{e}^{\\mathrm{i}t} + \\mathrm{e}^{3\\mathrm{i}t}$\\\\$= 2\\cos t\\,\\mathrm{e}^{2\\mathrm{i}t}$",
     "facteur $\\mathrm{e}^{2\\mathrm{i}t}$ :\\\\angle moyen", True, "vraie"),
    ("$\\sin(4t) - \\sin(2t)$\\\\$= 2\\cos(3t)\\sin t$", "partie imaginaire de\\\\$2\\mathrm{i}\\sin t\\,\\mathrm{e}^{3\\mathrm{i}t}$", True, "vraie"),
    ("$\\left|1 + \\mathrm{e}^{\\mathrm{i}t}\\right| = 2\\cos\\frac{t}{2}$", "$t = \\frac{4\\pi}{3}$ : un\\\\module égal à $-1$", False, "fausse"),
    ("$\\cos(3t) = 4\\cos^3 t - 3\\cos t$", "Moivre, puis\\\\$\\sin^2 t = 1 - \\cos^2 t$", True, "vraie"),
    ("$\\sum \\cos(kt)$ sans le\\\\facteur $\\cos\\frac{nt}{2}$", "$n = 1$, $t = \\frac{\\pi}{2}$ :\\\\$1 \\ne \\sqrt{2}$", False, "fausse"),
]


def b5_corrige():
    _reset()
    POINTS["b5"] = [ok for _, _, ok, _ in X5B]
    return fig(verdicts(X5B, [3.6, 3.5, 1.45], [0.5] + [0.95] * 5))


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : équations, racines n-ièmes, exponentielle, géométrie
def c1_corrige():
    s = repere_q(-3.6, 0.8, -3.0, 3.0, 0.95, 0.95, 1, 1, [-3, -2, -1], [-2, -1, 1, 2])
    POINTS["c1"] = [(-2, 2), (-2, -2)]
    s += arc_c(PI / 2, 3 * PI / 2, X(2 * R2) - X(0), f"otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt", P(0, 0))
    s += seg((-2, 2), (-2, -2), f"{VD},line width=0.9pt,dash pattern=on 3pt off 2pt")
    s += pt_r((-2, 2), VD, 0.09) + pt_r((-2, -2), VD, 0.09) + pt_r((-2, 0), OR, 0.08)
    s += etiq(-2, 2, "$-2 + 2\\mathrm{i}$", LVW, ["south east", "east"])
    s += etiq(-2, -2, "$-2 - 2\\mathrm{i}$", LVW, ["north east", "east"])
    s += etiq(-2, 0, "milieu $-2$", LOW, ["north west", "south west", "north east"])
    s += legende("$\\delta = 4\\mathrm{i}$ : $z = \\dfrac{-4 \\pm 4\\mathrm{i}}{2}$ ; somme $-4$, produit $|z|^2 = 8$\\\\"
                 "(points du cercle de rayon $2\\sqrt{2}$, en pointillé)", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    _reset()
    R = 1.9
    s = cercle_u(R)
    pts_ = [Mc(k * PI / 3, R) for k in range(6)]
    POINTS["c2"] = [(round(math.cos(k * PI / 3), 9), round(math.sin(k * PI / 3), 9)) for k in range(6)]
    s += fleche(pts_ + [pts_[0]], f"{VD},line width=0.9pt")
    for p in pts_:
        s += pt(p, VD, 0.085)
    noms = ["$1$", "$\\mathrm{e}^{\\mathrm{i}\\pi/3}$", "$\\mathrm{e}^{2\\mathrm{i}\\pi/3}$", "$-1$",
            "$\\mathrm{e}^{4\\mathrm{i}\\pi/3}$", "$\\mathrm{e}^{5\\mathrm{i}\\pi/3}$"]
    for k, t in enumerate(noms):
        s += lab_c(k * PI / 3, R, t, LV, d=0.12)
    s += legende("six solutions $\\mathrm{e}^{\\mathrm{i}k\\pi/3}$ : un hexagone régulier ;\\\\"
                 "seules $1$ et $-1$ sont réelles", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    s = repere_q(-0.8, 2.6, -3.0, 25.5, 1.4, 0.26, 2, 5, [2], [0, 5, 10, 15, 20])
    s += gx(L3, "$\\ln 3$", LV)
    ims = [-PI / 2 + 2 * k * PI for k in range(5)]
    POINTS["c3"] = [y for y in ims if 0 <= y <= 20]
    s += seg((L3, -3.0), (L3, 25.5), DIAM)
    s += cote_v(X(2.15), Y(0), Y(20), "$[0\\,;20]$", LGW, "otInk!60", "east", Y(12.5))
    for k, y in enumerate(ims):
        dedans = 0 <= y <= 20
        s += pt_r((L3, y), VD if dedans else OR, 0.09)
        num = {-1: "-\\pi", 1: "\\pi"}.get(4 * k - 1, f"{4 * k - 1}\\pi")
        s += etiq(L3, y, f"${num}/2$", LVW if dedans else LOW, ["west", "south west", "north west"] if dedans else ["east", "west"])
    s += legende("$-3\\mathrm{i} = 3\\,\\mathrm{e}^{-\\mathrm{i}\\pi/2}$ : $z = \\ln 3 + \\mathrm{i}\\left(-\\dfrac{\\pi}{2} + 2k\\pi\\right)$ ;\\\\"
                 "en vert : les 3 parties imaginaires dans $[0\\,;20]$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    R = 2.0
    s = cercle_u(R)
    angs = [PI / 6, 5 * PI / 6, 3 * PI / 2]
    pts_ = [Mc(t, R) for t in angs]
    POINTS["c4"] = [complex(round(2 * math.cos(t), 9), round(2 * math.sin(t), 9)) for t in angs]
    s += fleche(pts_ + [pts_[0]], f"{VD},line width=0.9pt")
    s += arc_c(PI / 6 + 0.06, 5 * PI / 6 - 0.06, R + 0.32, ARO)
    for p in pts_:
        s += pt(p, VD, 0.09)
    s += lab_c(PI / 6, R, "$\\sqrt{3} + \\mathrm{i}$", LV, d=0.12)
    s += lab_c(5 * PI / 6, R, "$-\\sqrt{3} + \\mathrm{i}$", LV, d=0.12)
    s += lab_c(3 * PI / 2, R, "$-2\\mathrm{i}$", LV, d=0.12)
    s += etiq(*Mc(PI / 2, R + 0.45), "$+\\dfrac{2\\pi}{3}$", LO, ["north", "north east", "north west"], 0.05, cm=True)
    s += legende("$8\\mathrm{i} = 8\\,\\mathrm{e}^{\\mathrm{i}\\pi/2}$ : rayon $8^{1/3} = 2$, arguments $\\dfrac{\\pi}{6} + \\dfrac{2k\\pi}{3}$ ;\\\\"
                 "les trois solutions forment un triangle équilatéral", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def f_sim(z):
    return (1 - 1j) * z + 2j


def c5_corrige():
    s = repere_q(-0.6, 5.6, -1.6, 3.6, 1.05, 1.05, 1, 1, [1, 2, 3, 4, 5], [-1, 1, 2, 3])
    Om = (2, 0)
    M1, M2 = (1, 2), (4, 1)
    M1p = (f_sim(complex(*M1)).real, f_sim(complex(*M1)).imag)
    M2p = (f_sim(complex(*M2)).real, f_sim(complex(*M2)).imag)
    POINTS["c5"] = [M1p, M2p]
    for M, Mp in ((M1, M1p), (M2, M2p)):
        s += seg(Om, Mp, f"otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt")
        s += seg(Om, M, TRAITF) + seg(M, Mp, f"{VD},line width=1.3pt")
        s += angle_droit(P(*Om), P(*M), P(*Mp), f"{VD},line width=0.7pt", 0.2)
        s += coche(P(*Om), P(*M), f"{BL},line width=0.8pt") + coche(P(*M), P(*Mp), f"{VD},line width=0.8pt")
    s += pt_r(Om, BL, 0.085)
    for M in (M1, M2):
        s += pt_r(M, BL)
    for Mp in (M1p, M2p):
        s += pt_r(Mp, VD, 0.085)
    s += etiq(*Om, "$\\Omega(2)$", LNW, ["south", "south west", "south east"])
    s += etiq(*M1, "$M_1$", LNW, ["west", "north west", "south west"])
    s += etiq(*M1p, "$M_1'$", LVW, ["north", "north east", "east"])
    s += etiq(*M2, "$M_2$", LNW, ["north", "north east", "east"])
    s += etiq(*M2p, "$M_2'$", LVW, ["east", "south east", "south"])
    s += legende("$\\dfrac{z' - z}{\\omega - z} = \\mathrm{i}$ : angle droit en $M$ et $MM' = M\\Omega$ ;\\\\"
                 "$\\Omega M' = \\sqrt{2}\\,\\Omega M$ : rapport $\\sqrt{2}$, angle $-\\dfrac{\\pi}{4}$", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : P(z) = z³ + 6z + 20
A_, B_, C_ = (-2, 0), (1, 3), (1, -3)


def P_ep(z):
    return z ** 3 + 6 * z + 20


def x1_corrige():
    _reset()
    POINTS["x1"] = [P_ep(v) for v in (-2, 2, -1, 1j)]
    lignes = [["$z$", "$-2$", "$2$", "$-1$", "$\\mathrm{i}$"],
              ["$P(z)$", "$0$", "$40$", "$13$", "$20 + 5\\mathrm{i}$"]]
    s = grille(lignes, [1.3, 1.15, 1.15, 1.15, 1.7], 0.66, verts=[(0, 1), (1, 1)], entete_col=True)
    s += legende("$P(-2) = (-2)^3 + 6 \\times (-2) + 20 = -8 - 12 + 20 = 0$\\\\en vert : la seule valeur qui annule $P$", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    POINTS["x2"] = (-2, 10)
    lignes = [["coefficient de", "$z^3$", "$z^2$", "$z$", "$1$"],
              ["$(z + 2)\\,Q(z)$", "$1$", "$\\beta + 2$", "$\\gamma + 2\\beta$", "$2\\gamma$"],
              ["$P(z)$", "$1$", "$0$", "$6$", "$20$"],
              ["donc", "", "$\\beta = -2$", "$10 - 4 = 6$", "$\\gamma = 10$"]]
    s = grille(lignes, [2.4, 1.0, 1.45, 1.6, 1.4], 0.66, verts=[(3, 2), (3, 3), (3, 4)], entete_col=True)
    s += legende("avec $Q(z) = z^2 + \\beta z + \\gamma$ : $P(z) = (z + 2)\\left(z^2 - 2z + 10\\right)$", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def plan_ep(x1=1.9, k=0.8):
    return repere_q(-2.8, x1, -3.6, 3.6, k, k, 1, 1, [-2, 1], [-3, 3])


def x3_corrige():
    s = plan_ep()
    POINTS["x3"] = [complex(*A_), complex(*B_), complex(*C_)]
    s += seg(B_, C_, f"{VD},line width=0.9pt,dash pattern=on 3pt off 2pt")
    for p in (A_, B_, C_):
        s += pt_r(p, VD, 0.09)
    s += pt_r((1, 0), OR, 0.075)
    s += etiq(*A_, "$a = -2$", LVW, ["north west", "north", "south west"])
    s += etiq(*B_, "$b = 1 + 3\\mathrm{i}$", LVW, ["east", "north east", "south east"])
    s += etiq(*C_, "$c = 1 - 3\\mathrm{i}$", LVW, ["east", "south east", "north east"])
    s += etiq(1, 0, "milieu : $1$", LOW, ["north east", "south east", "east"])
    s += legende("$\\Delta = -36$, $\\delta = 6\\mathrm{i}$ : $\\dfrac{2 \\pm 6\\mathrm{i}}{2} = 1 \\pm 3\\mathrm{i}$, donc $\\beta = 3$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s = plan_ep(2.6, 1.0)
    POINTS["x4"] = [complex(3, 3), complex(3, -3), complex(0, 6)]
    s += seg(A_, (0.2, 0), "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt")
    s += vec(A_, B_, ARV) + vec(A_, C_, ARV) + vec(C_, B_, ARB)
    pa = P(*A_)
    s += arc_c(0, PI / 4, 0.6, f"{VD},line width=1.2pt", pa) + arc_c(0, -PI / 4, 0.6, f"{VD},line width=1.2pt", pa)
    for p in (A_, B_, C_):
        s += pt_r(p, BL)
    s += etiq(*A_, "$A$", LNW, ["west", "north west", "south west"])
    s += etiq(*B_, "$B$", LNW, ["north east", "east", "north"])
    s += etiq(*C_, "$C$", LNW, ["south east", "east", "south"])
    s += noeud(pa[0] + 0.75, 0.33, "$\\pi/4$", LVW, "west") + noeud(pa[0] + 0.75, -0.33, "$-\\pi/4$", LVW, "west")
    s += etiq(-0.5, 1.5, "$3\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\pi/4}$", LVW, ["north west", "west", "north"])
    s += etiq(-0.5, -1.5, "$3\\sqrt{2}\\,\\mathrm{e}^{-\\mathrm{i}\\pi/4}$", LVW, ["south west", "west", "south"])
    s += etiq(1, 1.6, "$6\\,\\mathrm{e}^{\\mathrm{i}\\pi/2}$", LNW, ["east", "north east", "south east"])
    s += legende("$\\dfrac{c - a}{b - a}$ : modules $\\dfrac{3\\sqrt{2}}{3\\sqrt{2}} = 1$, arguments"
                 " $-\\dfrac{\\pi}{4} - \\dfrac{\\pi}{4} = -\\dfrac{\\pi}{2}$", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = plan_ep()
    POINTS["x5"] = (math.dist(A_, B_), math.dist(A_, C_), math.dist(B_, C_))
    s += seg(A_, B_, f"{VD},line width=1.3pt") + seg(A_, C_, f"{VD},line width=1.3pt") + seg(B_, C_, TRAITF)
    s += angle_droit(P(*B_), P(*A_), P(*C_), f"{VD},line width=0.8pt", 0.24)
    s += coche(P(*A_), P(*B_), f"{VD},line width=0.9pt", 2) + coche(P(*A_), P(*C_), f"{VD},line width=0.9pt", 2)
    for p in (A_, B_, C_):
        s += pt_r(p, BL)
    s += etiq(*A_, "$A$", LNW, ["west", "north west", "south west"])
    s += etiq(*B_, "$B$", LNW, ["north east", "east", "north"])
    s += etiq(*C_, "$C$", LNW, ["south east", "east", "south"])
    s += etiq(-0.5, 1.5, "$3\\sqrt{2}$", LVW, ["north west", "west"])
    s += etiq(-0.5, -1.5, "$3\\sqrt{2}$", LVW, ["south west", "west"])
    s += etiq(1, 0.9, "$6$", LNW, ["east", "north east"])
    s += legende("$AB = AC = 3\\sqrt{2}$ et angle droit en $A$ ;\\\\contrôle : $18 + 18 = 36 = BC^2$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    s = repere_q(-2.6, 4.6, -3.6, 3.6, 0.72, 0.72, 1, 1, [-2, 4], [-3, 3])
    POINTS["x6"] = ((1, 0), 3.0, [math.dist((1, 0), p) for p in (A_, B_, C_)])
    s += cercle_r((1, 0), 3, f"{VD},line width=1.3pt")
    s += seg(B_, C_, DIAM) + seg(A_, B_, TRAITF) + seg(A_, C_, TRAITF)
    s += angle_droit(P(*B_), P(*A_), P(*C_), f"{BL},line width=0.7pt", 0.22)
    for p in (A_, B_, C_):
        s += pt_r(p, BL)
    s += pt_r((1, 0), VD, 0.09)
    s += etiq(*A_, "$A$", LNW, ["west", "north west", "south west"])
    s += etiq(*B_, "$B$", LNW, ["north east", "north", "east"])
    s += etiq(*C_, "$C$", LNW, ["south east", "south", "east"])
    s += etiq(1, 0, "$\\Omega(1)$", LVW, ["south east", "north east", "east"])
    s += etiq(1, 1.5, "$3$", LVW, ["east", "west"])
    s += legende("l'hypoténuse $[BC]$ est un diamètre ;\\\\$\\Gamma$ : $|z - 1| = 3$ (en vert)", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    _reset()
    R = 1.9
    s = cercle_u(R)
    POINTS["x7"] = [(3 + 3j) ** n for n in range(1, 9)]
    for n in range(1, 9):
        t = n * PI / 4
        col = VD if n == 4 else (OR if n == 8 else BL)
        s += pt(Mc(t, R), col, 0.09 if n in (4, 8) else 0.065)
    for n in range(1, 9):
        t = n * PI / 4
        st = LV if n == 4 else (LO if n == 8 else LN)
        s += lab_c(t, R, f"$n = {n}$", st, d=0.12)
    s += legende("$\\arg (b - a)^n \\equiv \\dfrac{n\\pi}{4}$ : réel négatif pour $n = 4$ (vert),\\\\"
                 "réel positif pour $n = 8$ (orange)", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("$ABDC$ est un carré\\\\pour $d = 4$", "$d - c = b - a$, angle\\\\droit en $A$, $AB = AC$", True, "vraie"),
    ("$b$ et $c$, racines carrées\\\\de $-8 + 6\\mathrm{i}$", "$c^2 = -8 - 6\\mathrm{i}$ : ce sont\\\\$b$ et $-b$", False, "fausse"),
    ("$\\mathrm{e}^z = b - a$ : $z = \\ln\\left(3\\sqrt{2}\\right)$\\\\$+ \\mathrm{i}\\frac{\\pi}{4} + 2\\mathrm{i}k\\pi$",
     "$b - a = 3\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\pi/4}$\\\\avec $3\\sqrt{2} > 0$", True, "vraie"),
    ("$b^4 = 28 - 96\\mathrm{i}$", "$b^2 = -8 + 6\\mathrm{i}$, puis\\\\$(-8 + 6\\mathrm{i})^2$", True, "vraie"),
    ("rotation de centre $A$,\\\\d'angle $\\frac{\\pi}{2}$ : $B \\mapsto C$", "$c - a = -\\mathrm{i}(b - a)$ :\\\\angle $-\\frac{\\pi}{2}$", False, "fausse"),
]


def x8_corrige():
    _reset()
    POINTS["x8"] = [ok for _, _, ok, _ in X8]
    return fig(verdicts(X8, [3.6, 3.6, 1.45], [0.5] + [0.95] * 5))


FIGURES["x8_corrige"] = x8_corrige()
