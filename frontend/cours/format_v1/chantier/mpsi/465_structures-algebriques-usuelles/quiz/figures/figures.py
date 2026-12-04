# -*- coding: utf-8 -*-
r"""Figures du quiz « Structures algébriques usuelles » (MPSI, notion 465).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Table de la loi 2x + y, puissances de 2 sur une échelle logarithmique, inverse pour la loi x + y − 3 sur une
droite graduée, chaîne de calcul quand x² = e, permutations de {1, 2, 3} ; quatre droites de z⁴ ∈ ℝ, multiples
de 4 et de 6, f(n) = 2ⁿ, tableau des noyaux, n ↦ 2n de ℤ sur 2ℤ ; conditions de sous-anneau, fonctions nulles
en 0, produit par le conjugué dans ℤ[√7], anneau intègre fini, table de (a + b)(a + b) ; épreuve : modèle
d'aire de (1 + x)(1 + y), φ : G → ℝ₊*, courbe de x ⋆ x, étapes du groupe, graphe de φ, puissances 1^{⋆k},
sous-groupes transportés, anneau (ℝ, ⊤, ⋆).
Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS). Corrigés complétés en vert foncé ;
aucun texte sur un trait.
"""
import math
from fractions import Fraction as Fr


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

# ================================================================ outils du chapitre 465
ARV1 = f"{VD},line width=1pt,{FLECHE}"
ARN1 = f"{BL},line width=0.9pt,{FLECHE}"
TIRETS_O = f"{OR},line width=0.8pt,dash pattern=on 3pt off 2pt"


def e(v):
    """Entier en mode math."""
    return f"${'-' if v < 0 else ''}{mil(abs(v))}$"


def fr(v):
    """Rationnel en mode math (fraction si besoin)."""
    v = Fr(v)
    if v.denominator == 1:
        return e(v.numerator)
    sg = "-" if v < 0 else ""
    return f"${sg}\\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}$"


def tab(lignes, larg, h, verts=(), fv=(), oranges=(), entetes=(0,), col0=False):
    """Tableau : lignes d'en-tête (texte bleu), cellules vertes (fv : sur fond vert) ou orange ; chaque colonne
    est élargie si un texte la remplit (marge de 0,22 cm) ; tab.w = largeur totale, tab.larg = colonnes."""
    larg = list(larg)
    for j in range(len(larg)):
        larg[j] = max(larg[j], max(_largeur(l[j])[0] for l in lignes if j < len(l)) + 0.22)
    tab.w, tab.larg = sum(larg), larg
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


def boite(xc, yc, w, h, t, st=TN, fond="white", bord=BL):
    s = rect(xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2, fond, bord, 0.8)
    s += noeud(xc, yc, t, st, garder=False)
    CTX["boites"].append((xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2))
    return s


def flux(etapes, cotes, w, h=0.62, gap=0.85, xl=0.2):
    """Chaîne verticale de boîtes (texte, vert ?) reliées par des flèches ; cotes[i] = justification écrite à
    droite de la flèche qui suit la boîte i."""
    s, y = "", 0.0
    for i, (t, v) in enumerate(etapes):
        s += boite(0, y, w, h, t, CV if v else TN, FV if v else "white", VD if v else BL)
        if i < len(etapes) - 1:
            y1, y2 = y - h / 2 - 0.07, y - h / 2 - gap + 0.07
            s += fleche([(0, y1), (0, y2)], ARN1)
            s += noeud(xl, (y1 + y2) / 2, cotes[i], LG, "west")
        y -= h + gap
    return s


def rond_ouvert(p, coul, r=0.085):
    """Point exclu (cm) : petit cercle blanc cerclé."""
    CTX["boites"].append((p[0] - r, p[1] - r, p[0] + r, p[1] + r))
    return f"\\draw[{coul},line width=0.9pt,fill=white] ({f(p[0])},{f(p[1])}) circle ({r});\n"


def star(x, y):
    return x + y + x * y


def inv_star(x):
    return Fr(1) / (1 + x) - 1


# ================================================================ quiz 1 : lois de composition, groupes
def a1_corrige():
    _reset()
    vals = range(3)
    POINTS["a1"] = [[2 * x + y for y in vals] for x in vals]
    lignes = [["$x \\star y$"] + [f"$y = {y}$" for y in vals]]
    for x in vals:
        lignes.append([f"$x = {x}$"] + [e(2 * x + y) for y in vals])
    s = tab(lignes, [1.4, 1.1, 1.1, 1.1], 0.5, oranges=[(2, 1), (1, 2)], col0=True)
    s += legende("$1 \\star 0 = 2$, mais $0 \\star 1 = 1$ : la table n'est pas symétrique ;\\\\"
                 "$(1 \\star 0) \\star 0 = 2 \\star 0 = 4$, mais $1 \\star (0 \\star 0) = 1 \\star 0 = 2$", LV)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    _reset()
    u, ns = 0.95, range(-3, 4)
    xs = {n: (n + 3) * u for n in ns}
    POINTS["a2"] = ([Fr(2) ** n * Fr(2) ** -n for n in ns], [Fr(2) ** n for n in ns])
    s = axe_gradue(-0.35, xs[3] + 0.45, 0, [xs[n] for n in ns], [])
    for n in ns:
        c = n == 0
        s += pt((xs[n], 0), VD if c else BL, 0.085 if c else 0.065)
        s += noeud(xs[n], 0.16, f"$2^{{{n}}}$", LV if c else LG, "south")
        s += noeud(xs[n], -0.16, fr(Fr(2) ** n), LV if c else LN, "north")
    for n in range(-3, 3):
        x0, x1 = xs[n] + 0.2, xs[n + 1] - 0.2
        s += fleche([(x0, 0.9), (x1, 0.9)], ARV1)
        s += noeud((x0 + x1) / 2, 0.97, "$\\times 2$", LV, "south")
    for k in (1, 2, 3):
        yb = -1.12 - 0.26 * k
        s += fleche([(xs[-k], -1.02), (xs[-k], yb), (xs[k], yb), (xs[k], -1.02)], f"{VD},line width=0.8pt")
    s += legende("multiplier par $2$ fait avancer d'un cran ;\\\\"
                 "chaque crochet relie $2^n$ et $2^{-n}$, inverses l'un de l'autre :\\\\"
                 "$2^n \\times 2^{-n} = 2^0 = 1$", LV)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    _reset()
    u = 0.35
    xc = lambda v: (v + 6.6) * u
    loi = lambda x, y: x + y - 3
    POINTS["a3"] = (loi(5, 3), loi(3, 5), loi(10, -4), loi(-4, 10))
    grands = [-6, -4, -2, 0, 2, 3, 4, 6, 8, 10, 12]
    s = axe_gradue(0, xc(12.8), 0, [xc(v) for v in grands], [xc(v) for v in range(-5, 13) if v not in grands])
    for v in (-4, 3, 10):
        s += trait((xc(v), 0.12), (xc(v), 0.68), PROJN)
    s += cote(xc(-4), xc(3), 0.6, "$7$", LN, BL)
    s += cote(xc(3), xc(10), 0.6, "$7$", LN, BL)
    s += pt((xc(-4), 0), VD, 0.09) + pt((xc(3), 0), VD, 0.09) + pt((xc(10), 0), BL, 0.08)
    s += noeud(xc(-4), -0.14, "$-4$", LV, "north")
    s += noeud(xc(-4), -0.52, "inverse de $10$", LV, "north")
    s += noeud(xc(0), -0.14, "$0$", LG, "north")
    s += noeud(xc(3), -0.14, "$3$", LV, "north")
    s += noeud(xc(3), -0.52, "neutre", LV, "north")
    s += noeud(xc(10), -0.14, "$10$", LN, "north")
    s += legende("$x \\star y = 3 \\iff x + y = 6$ : l'inverse de $x$ est $6 - x$,\\\\"
                 "le symétrique de $x$ par rapport au neutre $3$", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    _reset()
    # contrôle sur (ℤ/2ℤ)³ muni du « ou exclusif » : x² = e partout, et le groupe est commutatif
    G = range(8)
    POINTS["a4"] = (all(x ^ x == 0 for x in G), all(x ^ y == y ^ x for x in G for y in G))
    s = flux([("$xyxy = e$", False), ("$yxy = x$", False), ("$yx = xy$", True)],
             ["$\\times\\, x$ à gauche ($x^2 = e$)", "$\\times\\, y$ à droite ($y^2 = e$)"], 2.2)
    s += legende("on multiplie toujours du côté indiqué :\\\\$G$ n'est pas encore supposé commutatif", LV)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    _reset()
    sigma, tau = {1: 2, 2: 1, 3: 3}, {1: 1, 2: 3, 3: 2}
    st = {x: sigma[tau[x]] for x in (1, 2, 3)}
    ts = {x: tau[sigma[x]] for x in (1, 2, 3)}
    POINTS["a5"] = (st, ts)
    lignes = [["$x$", "$\\sigma(x)$", "$\\tau(x)$", "$\\sigma\\tau(x)$", "$\\tau\\sigma(x)$"]]
    for x in (1, 2, 3):
        lignes.append([e(x), e(sigma[x]), e(tau[x]), e(st[x]), e(ts[x])])
    s = tab(lignes, [0.8, 1.1, 1.1, 1.3, 1.3], 0.5, verts=[(i, j) for i in (2, 3) for j in (3, 4)],
            oranges=[(1, 3), (1, 4)], col0=True)
    s += legende("$\\sigma\\tau(x) = \\sigma(\\tau(x))$ ; $\\sigma\\tau(1) = 2$, mais $\\tau\\sigma(1) = 3$ :\\\\"
                 "$\\sigma\\tau \\ne \\tau\\sigma$, donc le groupe des permutations\\\\"
                 "de $\\{1, 2, 3\\}$ n'est pas commutatif", LV)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : sous-groupes, morphismes
def b1_corrige():
    s = repere_q(-2.5, 2.5, -2.5, 2.5, 0.95, 0.95, 1, 1, [-2, -1, 1, 2], [-2, -1, 1, 2])
    s += cercle_r((0, 0), 1, POINTILLE)
    for (p, q) in (((-2.5, 0), (2.5, 0)), ((0, -2.5), (0, 2.5)), ((-2.5, -2.5), (2.5, 2.5)), ((-2.5, 2.5), (2.5, -2.5))):
        s += seg(p, q, f"{VD},line width=1.5pt")
    zs = [complex(math.cos(k * PI / 4), math.sin(k * PI / 4)) for k in range(8)]
    POINTS["b1"] = ([z ** 4 for z in zs], (-1 + 1j) ** 4, (1 + 1j) ** 4 / (-1 + 1j) ** 4)
    s += point(1, 0, BL, 0.075) + point(1, 1, BL, 0.075) + point(-1, 1, BL, 0.075)
    s += etiq(1, 1, "$1 + \\mathrm{i}$", LN, ["south east", "east", "north west"])
    s += etiq(-1, 1, "$-1 + \\mathrm{i}$", LN, ["south west", "west", "north east"])
    s += etiq(1, 0, "$1$", LN, ["south east", "north east"])
    s += rond_ouvert((0, 0), VD, 0.1)
    s += legende("$z \\ne 0$ et $z^4 \\in \\mathbb{R}$ : $\\arg z$ multiple de $\\frac{\\pi}{4}$ ;\\\\"
                 "quatre droites privées de $O$, par exemple $(-1 + \\mathrm{i})^4 = -4$", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    _reset()
    u = 0.24
    M4, M6 = list(range(0, 25, 4)), list(range(0, 25, 6))
    com = sorted(set(M4) & set(M6))
    POINTS["b2"] = com
    y4, y6 = 0.0, -1.15
    s = axe_gradue(-0.2, 25 * u + 0.35, y4, [], [])
    s += axe_gradue(-0.2, 25 * u + 0.35, y6, [], [])
    for v in com:
        s += trait((v * u, y4 - 0.13), (v * u, y6 + 0.13), PROJV)
    for v in M4:
        c = v in com
        s += pt((v * u, y4), VD if c else BL, 0.085 if c else 0.065)
        s += noeud(v * u, y4 + 0.14, e(v), LV if c else LG, "south")
    for v in M6:
        c = v in com
        s += pt((v * u, y6), VD if c else BL, 0.085 if c else 0.065)
        s += noeud(v * u, y6 - 0.14, e(v), LV if c else LG, "north")
    s += noeud(-0.4, y4, "$4\\mathbb{Z}$", LN, "east")
    s += noeud(-0.4, y6, "$6\\mathbb{Z}$", LN, "east")
    s += legende("multiples communs : $0$, $12$, $24$… : les multiples de $12$,\\\\"
                 "le PPCM de $4$ et de $6$ (et non leur produit $24$)", LV)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    ns = list(range(-1, 6))
    vals = [Fr(2) ** n for n in ns]
    POINTS["b3"] = vals
    lignes = [["$n$"] + [e(n) for n in ns], ["$f(n)$"] + [fr(v) for v in vals]]
    j8, j32 = ns.index(3) + 1, ns.index(5) + 1
    s = tab(lignes, [1.0] + [0.74] * 7, [0.5, 0.8], verts=[(1, j) for j in range(1, 8) if j not in (j8, j32)],
            fv=[(1, j32)], col0=True)
    xs, x = [], 0.0
    for w in tab.larg:
        xs.append(x + w / 2)
        x += w
    for j in range(1, 7):
        x0, x1 = xs[j] + 0.13, xs[j + 1] - 0.13
        s += fleche([(x0, -1.5), (x1, -1.5)], ARV1)
        s += noeud((x0 + x1) / 2, -1.58, "$\\times 2$", LV, "north")
    s += legende("$f(3) = f(1)^3 = 8$ donne $f(1) = 2$ ; chaque pas de $+1$\\\\"
                 "multiplie par $f(1) = 2$ : $f(5) = 2^5 = 32$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    POINTS["b4"] = ([abs(complex(math.cos(4 * t), math.sin(4 * t)) - 1) for t in (0, PI / 2, PI, -PI / 2)],
                    [complex(math.cos(2 * k * PI / 3), math.sin(2 * k * PI / 3)) ** 3 for k in range(3)],
                    [1j ** n for n in range(5)], [x * x for x in (-1, 1)])
    lignes = [["morphisme", "on résout", "noyau"],
              ["$t \\mapsto \\mathrm{e}^{4\\mathrm{i}t}$", "$4t \\in 2\\pi\\mathbb{Z}$", "$\\frac{\\pi}{2}\\mathbb{Z}$"],
              ["$z \\mapsto z^3$", "$z^3 = 1$", "$\\mathbb{U}_3$"],
              ["$n \\mapsto \\mathrm{i}^n$", "$\\mathrm{i}^n = 1$", "$4\\mathbb{Z}$"],
              ["$x \\mapsto x^2$", "$x^2 = 1$", "$\\{-1, 1\\}$"]]
    s = tab(lignes, [2.2, 2.0, 1.4], [0.5, 0.66, 0.5, 0.5, 0.5], fv=[(i, 2) for i in range(1, 5)])
    s += legende("noyau : les antécédents du neutre $1$\\\\"
                 "du groupe d'arrivée ; aucun n'est réduit\\\\"
                 "au neutre : aucun morphisme injectif", LV)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    _reset()
    u, yh, yb = 0.68, 1.6, 0.0
    POINTS["b5"] = [(n, 2 * n) for n in range(-2, 3)]
    s = axe_gradue(-4.5 * u, 4.6 * u, yh, [n * u for n in range(-4, 5)], [])
    s += axe_gradue(-4.5 * u, 4.6 * u, yb, [n * u for n in range(-4, 5, 2)], [])
    for n in range(-4, 5):
        s += pt((n * u, yh), BL, 0.065)
        s += noeud(n * u, yh + 0.14, e(n), LN if abs(n) <= 2 else LG, "south")
    for n in range(-4, 5, 2):
        s += pt((n * u, yb), VD, 0.08)
        s += noeud(n * u, yb - 0.14, e(n), LV, "north")
    for n in range(-2, 3):
        s += fleche([(n * u, yh - 0.12), (2 * n * u, yb + 0.12)], ARV1)
    s += noeud(-4.5 * u - 0.15, yh, "$\\mathbb{Z}$", LN, "east")
    s += noeud(-4.5 * u - 0.15, yb, "$2\\mathbb{Z}$", LV, "east")
    s += legende("$n \\mapsto 2n$ atteint chaque entier pair une seule fois\\\\"
                 "et $2(m + n) = 2m + 2n$ : isomorphisme de $\\mathbb{Z}$ sur $2\\mathbb{Z}$", LV)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : anneaux et corps
def c1_corrige():
    _reset()
    POINTS["c1"] = ([(a * c + 3 * b * d, a * d + b * c) for a, b, c, d in ((2, 1, 1, -2), (-1, 3, 4, 1))],
                    Fr(1, 3) * Fr(1, 3) * 3, 1 % 3, 0 - 1)
    lignes = [["ensemble", "contient\\\\$1$", "stable\\\\par $-$", "stable\\\\par $\\times$"],
              ["$\\{a + b\\sqrt{3}\\}$", "oui", "oui", "oui"],
              ["$\\{a/3\\}$", "oui", "oui", "non"],
              ["$3\\mathbb{Z}$", "non", "oui", "oui"],
              ["$\\mathbb{R}_+$", "oui", "non", "oui"]]
    s = tab(lignes, [2.0, 1.25, 1.25, 1.25], [0.86, 0.55, 0.5, 0.5, 0.5], fv=[(1, 1), (1, 2), (1, 3)],
            oranges=[(2, 3), (3, 1), (4, 2)], col0=True)
    s += legende("($a$ et $b$ entiers) un sous-anneau vérifie\\\\"
                 "les trois conditions : seul\\\\"
                 "$\\{a + b\\sqrt{3} \\mid a, b \\in \\mathbb{Z}\\}$ convient", LV)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_f(x):
    return -x / 2


def c2_g(x):
    return x * x


def c2_corrige():
    s = repere_q(-1.5, 2.5, -1, 2.5, 1.25, 1.0, 0.5, 0.5, [-1, 1, 2], [1, 2])
    s += hline(1, DROITEO)
    s += courbe(c2_f, -1.5, 2.5, COURBE)
    s += courbe(c2_g, -1.5, 2.5, COURBE)
    POINTS["c2"] = (c2_f(0), c2_g(0), c2_f(0) - c2_g(0), c2_f(0) * c2_g(0), 1)
    s += point(0, 0, VD, 0.09) + point(0, 1, OR, 0.09)
    s += noeud(X(-1.25), Y(0.25), "$f$", LNW, "center")
    s += etiq(1.35, c2_g(1.35), "$g$", LNW, ["east", "south east"])
    s += etiq(2.5, 1, "$y = 1$", LOW, ["north west", "south west"])
    s += etiq(0, 1, "$(0, 1)$", LOW, ["north west", "north east", "south west"])
    s += legende("$f(0) = g(0) = 0$, donc $(f - g)(0) = (fg)(0) = 0$ ;\\\\"
                 "mais la fonction constante $1$ vaut $1$ en $0$ :\\\\"
                 "elle n'est pas dans l'ensemble", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    _reset()
    POINTS["c3"] = (8 * 8, 8 * -3, 3 * 8, 3 * -3 * 7, 8 * 8 - 9 * 7)
    lignes = [["$\\times$", "$8$", "$-3\\sqrt{7}$"],
              ["$8$", "$64$", "$-24\\sqrt{7}$"],
              ["$3\\sqrt{7}$", "$24\\sqrt{7}$", "$-63$"]]
    s = tab(lignes, [1.3, 1.6, 1.6], 0.56, fv=[(1, 1), (2, 2)], oranges=[(1, 2), (2, 1)], col0=True)
    s += legende("les termes en $\\sqrt{7}$ s'annulent : $64 - 63 = 1$,\\\\"
                 "donc $(8 + 3\\sqrt{7})^{-1} = 8 - 3\\sqrt{7}$ et $b = -3$", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    POINTS["c4"] = [(a, next(b for b in range(1, 7) if a * b % 7 == 1)) for a in range(1, 7)]
    s = flux([("$a \\ne 0$, $\\varphi : x \\mapsto ax$", False), ("$\\varphi$ injective", False),
              ("$\\varphi$ bijective", False), ("$ab = 1$ : $a$ inversible", True)],
             ["$A$ intègre", "$A$ fini", "$1 = \\varphi(b)$"], 3.3)
    s += legende("sans « $A$ fini », la flèche du milieu tombe : dans $\\mathbb{Z}$,\\\\"
                 "$x \\mapsto 2x$ est injective, mais pas surjective", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    _reset()
    a, b = ((0, 1), (0, 0)), ((0, 0), (1, 0))
    mul = lambda p, q: tuple(tuple(sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    POINTS["c5"] = (mul(a, b), mul(b, a))
    lignes = [["$\\times$", "$a$", "$b$"], ["$a$", "$a^2$", "$ab$"], ["$b$", "$ba$", "$b^2$"]]
    s = tab(lignes, [0.9, 1.0, 1.0], 0.56, verts=[(1, 1), (2, 2)], oranges=[(1, 2), (2, 1)], col0=True)
    s += legende("case = facteur de la ligne $\\times$ facteur de la colonne :\\\\"
                 "$(a + b)^2 = a^2 + ab + ba + b^2$, et\\\\"
                 "$ab + ba = 2ab$ seulement si $ab = ba$", LV)
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : la loi x + y + xy
def x1_corrige():
    _reset()
    POINTS["x1"] = [(1 + p) * (1 + q) - (1 + star(p, q)) for p, q in ((Fr(8, 5), Fr(11, 10)), (Fr(-1, 2), 2), (3, Fr(-1, 4)))]
    k, x, y = 1.3, 1.6, 1.1
    W1, W2, H1, H2 = k, k * x, k, k * y
    s = rect(0, 0, W1, H1, "otNavy!8", BL, 0.8)
    s += rect(W1, 0, W1 + W2, H1, FV, VD, 0.8)
    s += rect(0, H1, W1, H1 + H2, FV, VD, 0.8)
    s += rect(W1, H1, W1 + W2, H1 + H2, FV, VD, 0.8)
    s += noeud(W1 / 2, H1 / 2, "$1$", TN, garder=False)
    s += noeud(W1 + W2 / 2, H1 / 2, "$x$", CV, garder=False)
    s += noeud(W1 / 2, H1 + H2 / 2, "$y$", CV, garder=False)
    s += noeud(W1 + W2 / 2, H1 + H2 / 2, "$xy$", CV, garder=False)
    H = H1 + H2
    for xx in (0, W1, W1 + W2):
        s += trait((xx, H + 0.06), (xx, H + 0.42), PROJ)
    for yy in (0, H1, H):
        s += trait((-0.06, yy), (-0.42, yy), PROJ)
    s += cote(0, W1, H + 0.32, "$1$", LN, BL) + cote(W1, W1 + W2, H + 0.32, "$x$", LN, BL)
    s += cote_v(-0.32, 0, H1, "$1$", LN, BL, "west") + cote_v(-0.32, H1, H, "$y$", LN, BL, "west")
    s += legende("aire totale : $(1 + x)(1 + y) = 1 + x + y + xy = 1 + x \\star y$\\\\"
                 "(dessin pour $x > 0$ et $y > 0$ ; le calcul vaut sur tout $G$)", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    u, yh, yb = 1.05, 1.5, 0.0
    pos = lambda v: (v + 1) * u
    POINTS["x2"] = ([(v, 1 + v) for v in (0, 1, 2)], [star(v, 0) for v in (Fr(-1, 2), 0, 3)])
    s = axe_gradue(pos(-1), pos(3.35), yh, [pos(v) for v in (0, 1, 2, 3)], [])
    s += axe_gradue(pos(0), pos(4.35), yb, [pos(v) for v in (1, 2, 3, 4)], [])
    s += rond_ouvert((pos(-1), yh), BL)
    s += rond_ouvert((pos(0), yb), BL)
    s += noeud(pos(-1), yh + 0.14, "$-1$", LG, "south")
    s += noeud(pos(0), yb - 0.14, "$0$", LG, "north")
    for v in (0, 1, 2):
        c = v == 0
        s += pt((pos(v), yh), VD if c else BL, 0.085 if c else 0.065)
        s += noeud(pos(v), yh + 0.14, e(v), LV if c else LN, "south")
        s += pt((pos(v + 1), yb), VD if c else BL, 0.085 if c else 0.065)
        s += noeud(pos(v + 1), yb - 0.14, e(v + 1), LV if c else LN, "north")
        s += fleche([(pos(v) + 0.05, yh - 0.13), (pos(v + 1) - 0.05, yb + 0.13)], ARV1 if c else ARN1)
    s += noeud(pos(-1) - 0.35, yh, "$G$", LN, "east")
    s += noeud(pos(-1) - 0.35, yb, "$\\mathbb{R}_+^*$", LN, "east")
    s += noeud(pos(3) + 0.3, yh / 2, "$\\varphi$", LN, "west")
    s += legende("$\\varphi : x \\mapsto 1 + x$ envoie $0$ sur $1$ : le neutre de $\\star$\\\\"
                 "correspond au neutre de la multiplication", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def h_x3(x):
    return (1 + x) ** 2 - 1


def x3_corrige():
    s = repere_q(-5, 3, -2, 10, 0.75, 0.4, 1, 2, [-4, -1, 2], [8], [(-4, LO), (2, LV)])
    s += hline(8, POINTILLE)
    s += courbe(h_x3, -5, -1, DIAM)
    s += courbe(h_x3, -1, 3, COURBE)
    s += rond_ouvert(P(-1, -1), BL)
    s += seg((2, 8), (2, 0), PROJV) + seg((-4, 8), (-4, 0), TIRETS_O)
    POINTS["x3"] = (h_x3(2), h_x3(-4), [x for x in range(-10, 11) if h_x3(x) == 8])
    s += point(2, 8, VD, 0.09) + point(-4, 8, OR, 0.09)
    s += etiq(2, 8, "$(2, 8)$", LVW, ["north west", "south east", "west"])
    s += etiq(-4, 8, "$-4 \\notin G$", LOW, ["north east", "south east", "east"])
    s += legende("$x \\star x = (1 + x)^2 - 1$ : sur $G$ (trait plein), la courbe\\\\"
                 "ne coupe la droite $y = 8$ qu'en $x = 2$ ; $-4$ est hors de $G$", LV)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    ech = [Fr(-1, 2), Fr(0), Fr(2), Fr(7, 3)]
    POINTS["x4"] = ([star(star(a, b), c) - star(a, star(b, c)) for a in ech for b in ech for c in ech],
                    [star(a, inv_star(a)) for a in ech], [inv_star(a) > -1 for a in ech])
    lignes = [["étape", "argument"],
              ["interne", "$(1 + x)(1 + y) > 0$"],
              ["associative", "$(1 + x)(1 + y)(1 + z)$\\\\des deux côtés"],
              ["neutre", "$x \\star 0 = 0 \\star x = x$"],
              ["inverse", "$y = \\dfrac{1}{1 + x} - 1 \\in G$"]]
    s = tab(lignes, [2.1, 3.6], [0.5, 0.55, 0.86, 0.55, 0.9], verts=[(i, 1) for i in range(1, 5)], col0=True)
    s += legende("tout passe par $1 + x \\star y = (1 + x)(1 + y)$ :\\\\"
                 "les calculs se font dans $(\\mathbb{R}_+^*, \\times)$", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = repere_q(-1.5, 4, -0.5, 5, 0.85, 0.85, 1, 1, [-1, 2], [1, 3], [(-1, LG), (2, LN)], [(1, LV), (3, LN)])
    s += seg((-1, 0), (4, 5), COURBE)
    s += seg((2, 3), (2, 0), PROJN) + seg((2, 3), (0, 3), PROJN)
    s += rond_ouvert(P(-1, 0), BL)
    POINTS["x5"] = ([(x, 1 + x) for x in (0, 2)], [t - 1 for t in (1, 3)])
    s += point(0, 1, VD, 0.09) + point(2, 3, BL, 0.075)
    s += etiq(0, 1, "$\\varphi(0) = 1$", LVW, ["south east", "east", "north west"])
    s += etiq(2, 3, "$\\varphi(2) = 3$", LNW, ["south east", "east"])
    s += etiq(3.4, 4.4, "$y = 1 + x$", LNW, ["south east", "east", "north west"])
    s += legende("$\\varphi$ est une bijection de $G$ sur $\\mathbb{R}_+^*$ ; lue à l'envers,\\\\"
                 "$t = 1 + x$ donne $x = \\varphi^{-1}(t) = t - 1$", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    pw = [1]
    for _ in range(4):
        pw.append(star(pw[-1], 1))
    POINTS["x6"] = (pw, [1 + v for v in pw])
    lignes = [["$k$"] + [e(k) for k in range(1, 6)],
              ["$1^{\\star k}$"] + [e(v) for v in pw],
              ["$1 + 1^{\\star k}$"] + [e(1 + v) for v in pw]]
    s = tab(lignes, [1.5] + [0.72] * 5, 0.52, verts=[(1, j) for j in range(1, 5)], fv=[(1, 5)], col0=True)
    s += legende("$u \\star 1 = u + 1 + u = 2u + 1$ ; et $1 + 1^{\\star k} = 2^k$,\\\\"
                 "d'où $1^{\\star 5} = 2^5 - 1 = 31$", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    _reset()
    POINTS["x7"] = (inv_star(Fr(-1, 2)), inv_star(Fr(1)), star(Fr(1, 2), Fr(1, 2)), Fr(3, 2) * Fr(3, 2))
    lignes = [("$\\left]-1\\,;0\\right]$", "$\\left]0\\,;1\\right]$", False, "non"),
              ("$\\{2^n - 1\\}$", "$\\{2^n\\}$", True, "oui"),
              ("$\\mathbb{N}$", "$\\mathbb{N}^*$", False, "non"),
              ("$\\mathbb{Q} \\cap G$", "$\\mathbb{Q}_+^*$", True, "oui"),
              ("$\\left]-1\\,;1\\right[$", "$\\left]0\\,;2\\right[$", False, "non")]
    s = verdicts(lignes, [2.3, 2.1, 2.9], 0.58, ("$H$", "$\\varphi(H)$", "sous-groupe ?"))
    s += legende("$\\left]0\\,;1\\right]$ ne contient pas $2$, inverse de $1/2$ ;\\\\"
                 "$\\mathbb{N}^*$ ne contient pas $1/2$, inverse de $2$ ;\\\\"
                 "$1{,}5 \\times 1{,}5 = 2{,}25$ sort de $\\left]0\\,;2\\right[$", LV)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    _reset()
    top = lambda x, y: x + y + 1
    ech = [Fr(-3), Fr(-1, 2), Fr(0), Fr(5, 2)]
    POINTS["x8"] = ([top(x, -1) for x in ech], [star(x, 0) for x in ech], [star(Fr(-1), y) for y in ech],
                    [star(x, inv_star(x)) for x in ech if x != -1], [(t - 1, top(a - 1, b - 1) - (a + b - 1))
                                                                     for t, a, b in ((0, 2, 3), (1, -4, 5))])
    lignes = [["$(\\mathbb{R}, +, \\times)$", "$(\\mathbb{R}, \\top, \\star)$"],
              ["zéro : $0$", "$-1$"],
              ["un : $1$", "$0$"],
              ["inversibles : $\\mathbb{R}^*$", "$\\mathbb{R} \\setminus \\{-1\\}$"],
              ["$\\mathbb{R}_+^*$", "$G$"]]
    s = tab(lignes, [3.0, 2.6], 0.55, verts=[(1, 1), (2, 1), (4, 1)], fv=[(3, 1)], col0=True)
    s += legende("la bijection $t \\mapsto t - 1$ envoie chaque case de gauche\\\\"
                 "sur sa voisine : seul le « zéro » $-1$ n'est pas inversible", LV)
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
