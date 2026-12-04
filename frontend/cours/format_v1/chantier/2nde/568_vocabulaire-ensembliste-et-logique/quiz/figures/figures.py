# -*- coding: utf-8 -*-
r"""Figures du quiz « Vocabulaire ensembliste et logique » (mathématiques Seconde, notion 568).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Ensembles de nombres emboîtés, droite graduée des quarts, intervalles et demi-droites avec crochets, diagrammes
d'ensembles (club, sondage) avec zones coloriées, tableau d'un produit cartésien, tableaux de vérité, tableau
implication / réciproque / contraposée, côtés de deux angles obtus qui ne se rencontrent pas, enchaînement d'une
démonstration, tableaux de verdicts. Toutes les valeurs sont calculées ici (relues par verif_quiz.py via POINTS).
Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ; aucun texte sur un trait.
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
from fractions import Fraction

POINTILLE = "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt"
AR = f"{BL},line width=0.8pt,{FLECHE}"
LG = "legG"
LN = "leg,text=otNavy"


def disque(c, r, coul):
    return f"\\fill[{coul}] ({f(c[0])},{f(c[1])}) circle ({f(r)});\n"


def cercle(c, r, st=f"{BL},line width=0.9pt"):
    return f"\\draw[{st}] ({f(c[0])},{f(c[1])}) circle ({f(r)});\n"


# diagramme de deux ensembles : univers, deux disques de même rayon
UNIV = (0.0, -0.35, 7.4, 3.95)
CA, CB, RV = (2.85, 1.75), (4.55, 1.75), 1.35
ZG = ((CA[0] - RV + CB[0] - RV) / 2, CA[1])          # A seulement
ZM = ((CB[0] - RV + CA[0] + RV) / 2, CA[1])          # A et B
ZD = ((CA[0] + RV + CB[0] + RV) / 2, CA[1])          # B seulement


def venn(zone=None, coul="otGreen!22"):
    x0, y0, x1, y1 = UNIV
    s = f"\\fill[white] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
    if zone == "A-B":
        s += ("\\begin{scope}\n" + f"\\clip ({f(CA[0])},{f(CA[1])}) circle ({f(RV)});\n"
              + disque(CA, RV, coul) + disque(CB, RV, "white") + "\\end{scope}\n")
    elif zone == "nonA":
        s += f"\\fill[{coul}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n" + disque(CA, RV, "white")
    elif zone == "AuB":
        s += disque(CA, RV, coul) + disque(CB, RV, coul)
    s += f"\\draw[{BL},line width=0.8pt,rounded corners=3pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
    s += cercle(CA, RV) + cercle(CB, RV)
    return s


def noms_venn(na, nb_, nu):
    s = noeud(2.2, 3.22, na, LN, "south")
    s += noeud(5.2, 3.22, nb_, LN, "south")
    s += noeud(UNIV[0] + 0.12, UNIV[1] + 0.1, nu, LN, "south west")
    return s


def barre(xa, xb, y, coul, fa=False, fb=False, ga=None, gb=None):
    """Trait épais de xa à xb (cm) ; fa / fb : flèche au bout (côté infini) ; ga / gb : crochet « f » ou « o »."""
    deb = "{Stealth[length=2.6mm]}" if fa else ""
    fin = "{Stealth[length=2.6mm]}" if fb else ""
    fl = f",{deb}-{fin}" if (deb or fin) else ""
    s = f"\\draw[{coul},line width=2.4pt{fl}] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    CTX["segs"].append(((xa, y), (xb, y)))
    if ga:
        s += crochet(xa, y, ga == "f", coul)
    if gb:
        s += crochet(xb, y, gb == "o", coul)
    return s


def pastille(x, y, coul, r=0.075):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def ent(v):
    return "$" + str(v).replace("-", "-") + "$"


# ================================================================ quiz 1 : ensembles
def ensembles(exemples, vert):
    """Ensembles emboîtés N ⊂ Z ⊂ D ⊂ Q ⊂ R ; exemples gris, nombre étudié en vert."""
    cadres = [("\\mathbb{R}", 0.0, 8.2, 3.4, "white"), ("\\mathbb{Q}", 0.15, 6.7, 2.9, "otNavy!4"),
              ("\\mathbb{D}", 0.3, 5.2, 2.4, "otNavy!8"), ("\\mathbb{Z}", 0.45, 2.5, 1.9, "otNavy!12"),
              ("\\mathbb{N}", 0.6, 1.5, 1.4, "otNavy!17")]
    s = ""
    for nom, a, b, h, coul in cadres:
        s += f"\\filldraw[fill={coul},draw=otNavy!60,line width=0.6pt,rounded corners=3pt] ({f(a)},{f(a)}) rectangle ({f(b)},{f(h)});\n"
        s += noeud(b - 0.08, h - 0.06, f"${nom}$", LN, "north east")
    for (x, y, t) in exemples:
        s += noeud(x, y, t, LG)
    x, y, t = vert
    s += noeud(x, y, t, LV)
    return s


A1 = Fraction(-9, 4)
POINTS["a1"] = A1
FIGURES["a1_corrige"] = fig(ensembles([(1.05, 0.85, "$3$"), (2.0, 1.0, "$-6$"), (5.95, 1.3, "$\\dfrac{1}{7}$"),
                                       (7.45, 1.4, "$\\pi$")],
                                      (3.85, 1.15, "$-\\dfrac{9}{4} = -2{,}25$")))


def a2_corrige():
    _reset()
    k = 4.5

    def x(v):
        return (v - 0.8) * k
    s = axe_gradue(x(0.8), x(2.25), 0, [x(1), x(1.25), x(1.5), x(1.75), x(2)], [])
    for v, t in ((1, "$1$"), (1.25, "$1{,}25$"), (1.5, "$1{,}5$"), (2, "$2$")):
        s += noeud(x(v), -0.14, t, LG, "north")
    v = Fraction(14, 8)
    s += pastille(x(float(v)), 0, VD)
    s += noeud(x(float(v)), -0.14, "$1{,}75$", LV, "north")
    s += noeud(x(float(v)), 0.2, "$\\dfrac{14}{8} = \\dfrac{7}{4}$", LV, "south")
    s += legende("$\\dfrac{7}{4} = \\dfrac{175}{100} = 1{,}75$ : écriture décimale finie", LV)
    POINTS["a2"] = v
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

I3, J3 = (-5, "f", 2, "o"), (-1, "o", 6, "f")


def dans(v, itv):
    a, ga, b, gb = itv
    return (a < v or (ga == "f" and a == v)) and (v < b or (gb == "f" and v == b))


def a3_corrige():
    _reset()
    k = 0.6

    def x(v):
        return (v + 6.6) * k
    ent_inter = [n for n in range(-10, 11) if dans(n, I3) and dans(n, J3)]
    POINTS["a3"] = ent_inter
    yI, yJ, yK = 1.9, 1.25, 0.6
    s = ""
    for v in (-1, 2):
        s += trait((x(v), yI + 0.25), (x(v), 0.0), POINTILLE)
    s += axe_gradue(x(-6.6), x(7.1), 0, [x(n) for n in range(-6, 7)], [])
    s += barre(x(-5), x(2), yI, BL, ga="f", gb="o")
    s += barre(x(-1), x(6), yJ, BL, ga="o", gb="f")
    s += barre(x(-1), x(2), yK, VD, ga="o", gb="o")
    s += noeud(0.32, yI, "$I$", LN)
    s += noeud(0.32, yJ, "$J$", LN)
    s += noeud(0.5, yK, "$I \\cap J$", LV)
    for n in (-5, -1, 2, 6):
        s += noeud(x(n), -0.14, ent(n), LG, "north")
    for n in ent_inter:
        s += pastille(x(n), 0, VD)
        s += noeud(x(n), -0.14, ent(n), LV, "north")
    s += legende("$I \\cap J = \\mathopen{]}-1\\,;2[$ : deux entiers, $0$ et $1$", LV)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

CLUB, TEN, BAD, DEUX = 42, 22, 14, 5


def a4(cor):
    _reset()
    s = venn()
    s += noms_venn(f"tennis (${TEN}$)", f"badminton (${BAD}$)", f"club : ${CLUB}$ adhérents")
    s += noeud(*ZM, f"${DEUX}$", LN)
    if cor:
        t_seul, b_seul = TEN - DEUX, BAD - DEUX
        au_moins, aucun = TEN + BAD - DEUX, CLUB - (TEN + BAD - DEUX)
        POINTS["a4"] = (t_seul, b_seul, au_moins, aucun)
        s += noeud(*ZG, f"${t_seul}$", LV)
        s += noeud(*ZD, f"${b_seul}$", LV)
        s += noeud(UNIV[2] - 0.12, UNIV[1] + 0.1, f"aucun : ${aucun}$", LV, "south east")
        s += legende(f"au moins un sport : ${t_seul} + {DEUX} + {b_seul} = {au_moins}$", LV)
    return fig(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

A5, B5 = [2, 3, 7, 8], ["x", "y", "z"]


def a5_corrige():
    _reset()
    POINTS["a5"] = [(a, b) for a in A5 for b in B5]
    lignes = [["$A \\times B$"] + [f"${b}$" for b in B5]]
    for a in A5:
        lignes.append([f"${a}$"] + [f"$({a}\\,;{b})$" for b in B5])
    s = grille(lignes, [1.25, 1.45, 1.45, 1.45], 0.5, verts=[(3, 3)], entete_col=True)
    s += legende(f"$\\mathrm{{Card}}(A \\times B) = {len(A5)} \\times {len(B5)} = {len(A5) * len(B5)}$ couples", LV)
    s += legende("$(x\\,;2)$ : son premier terme $x$ n'est pas dans $A$", LO)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2 : négation, implication
def b1_corrige():
    _reset()
    k = 0.8

    def x(v):
        return (v + 6.2) * k
    y1, y2 = 1.3, 0.65
    s = trait((x(-2), y1 + 0.25), (x(-2), 0.0), POINTILLE)
    s += axe_gradue(x(-6.2), x(2.6), 0, [x(n) for n in range(-6, 3)], [])
    s += barre(x(-6.2), x(-2), y1, BL, fa=True, gb="f")
    s += noeud(x(-2) + 0.35, y1, "$x \\leqslant -2$", LN, "west")
    s += barre(x(-2), x(2.6), y2, VD, ga="o", fb=True)
    s += noeud(x(-2) - 0.35, y2, "négation : $x > -2$", LV, "east")
    for n in range(-5, 3):
        s += noeud(x(n), -0.14, ent(n), LV if n == -2 else LG, "north")
    s += legende("$-2$ vérifie $x \\leqslant -2$ : il est exclu de la négation", LV)
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()

TRAINS = [True, True, True, False, True, True]


def b2_corrige():
    _reset()
    POINTS["b2"] = TRAINS
    lignes = [["train"] + [f"$T_{i}$" for i in range(1, 7)],
              ["à l'heure ?"] + ["oui" if t else "non" for t in TRAINS]]
    i_r = TRAINS.index(False) + 1
    s = grille(lignes, [1.9] + [0.9] * 6, 0.52, oranges=[(1, i_r)], entete_col=True)
    s += legende(f"$T_{i_r}$ en retard : « tous à l'heure » est faux", LO)
    s += legende("négation : « au moins un train\\\\n'est pas arrivé à l'heure »", LV)
    s += legende(f"« aucun train à l'heure » est faux aussi : ${sum(TRAINS)}$ sont à l'heure", LG)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    _reset()
    E = range(1, 11)
    P = {n: (n % 2 == 0) or (n > 6) for n in E}
    nonP = [n for n in E if not P[n]]
    POINTS["b3"] = nonP

    def vf(b):
        return "V" if b else "F"
    lignes = [["$n$"] + [f"${n}$" for n in E],
              ["$n$ pair"] + [vf(n % 2 == 0) for n in E],
              ["$n > 6$"] + [vf(n > 6) for n in E],
              ["$P(n)$"] + [vf(P[n]) for n in E],
              ["non $P(n)$"] + [vf(not P[n]) for n in E]]
    verts = [(4, j) for j, n in enumerate(E, start=1) if not P[n]]
    muets = [(4, j) for j, n in enumerate(E, start=1) if P[n]]
    s = grille(lignes, [1.75] + [0.6] * 10, 0.48, verts=verts, muets=muets, entete_col=True)
    s += legende("non $P(n)$ : « $n$ impair et $n \\leqslant 6$ » : $1$, $3$ et $5$", LV)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    _reset()
    xs = list(range(-8, 9))
    imp = all(x * x == 25 for x in xs if x == 5)
    rec = all(x == 5 for x in xs if x * x == 25)
    con = all(x != 5 for x in xs if x * x != 25)
    cas = [x for x in xs if x == 5 and x * x != 25]
    POINTS["b4"] = (imp, rec, con, cas)
    lignes = [["", "énoncé", "vraie ?"],
              ["implication", "si $x = 5$, alors $x^2 = 25$", "vraie"],
              ["réciproque", "si $x^2 = 25$, alors $x = 5$", "fausse :\\\\$x = -5$"],
              ["contraposée", "si $x^2 \\neq 25$, alors $x \\neq 5$", "vraie"],
              ["cas qui\\\\la rendrait\\\\fausse", "$x = 5$ et $x^2 \\neq 25$", "n'arrive\\\\jamais"]]
    s = grille(lignes, [2.4, 3.9, 1.9], [0.5, 0.52, 0.86, 0.52, 1.2], verts=[(1, 2), (3, 2), (4, 2)],
               oranges=[(2, 2)], entete_col=True)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    _reset()
    k = 0.9

    def x(v):
        return (v + 1.6) * k
    y1, y2 = 1.3, 0.65
    s = ""
    for v in (1, 4):
        s += trait((x(v), y1 + 0.25), (x(v), 0.0), POINTILLE)
    s += axe_gradue(x(-1.6), x(7.6), 0, [x(n) for n in range(-1, 8)], [])
    s += barre(x(1), x(7.6), y1, BL, ga="o", fb=True)
    s += noeud(x(1) - 0.35, y1, "$x > 1$", LN, "east")
    s += barre(x(4), x(7.6), y2, VD, ga="o", fb=True)
    s += noeud(x(4) - 0.35, y2, "$x > 4$", LV, "east")
    for n in range(-1, 8):
        if n != 2:
            s += noeud(x(n), -0.14, ent(n), LG, "north")
    s += pastille(x(2), 0, OR)
    s += noeud(x(2), -0.14, "$2$", LO, "north")
    POINTS["b5"] = (2 > 1, 2 > 4)
    s += legende("$]4\\,;+\\infty[\\; \\subset \\;]1\\,;+\\infty[$ : « $x > 4$ » suffit pour « $x > 1$ »", LV)
    s += legende("$x = 2$ : $x > 1$ sans $x > 4$, la réciproque est fausse", LO)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3 : raisonner
def c1_corrige():
    _reset()
    vals = [Fraction(2), Fraction(1), Fraction(1, 2)]
    POINTS["c1"] = [(v, v ** 3, v ** 3 >= v) for v in vals]

    def d(v):
        return "$" + (f"{float(v):g}").replace(".", "{,}") + "$"
    lignes = [["$x$", "$x^3$", "$x^3 \\geqslant x$ ?"]]
    for v in vals:
        lignes.append([d(v), d(v ** 3), "oui" if v ** 3 >= v else "non"])
    s = grille(lignes, [1.4, 1.6, 2.0], 0.5, verts=[(3, 0), (3, 1), (3, 2)], muets=[(1, 2), (2, 2)])
    s += legende("$x = 0{,}5$ : $0{,}125 < 0{,}5$, un contre-exemple suffit", LV)
    s += legende("les exemples $x = 2$ et $x = 1$ ne prouvent rien", LG)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    _reset()
    POINTS["c2"] = (12 % 2 == 0, 12 % 10 == 0, all(n % 2 == 0 for n in range(0, 200, 10)))
    s = ("\\filldraw[fill=otNavy!4,draw=otNavy!60,line width=0.6pt,rounded corners=3pt] (0,0) rectangle (6.8,2.7);\n"
         "\\filldraw[fill=otNavy!12,draw=otNavy!60,line width=0.6pt,rounded corners=3pt] (3.5,0.25) rectangle (6.55,2.0);\n")
    CTX["segs"] += [((0, 0), (6.8, 0)), ((0, 2.7), (6.8, 2.7))]
    s += noeud(0.12, 2.6, "entiers pairs", LN, "north west")
    s += noeud(3.62, 1.9, "multiples de $10$", LN, "north west")
    s += noeud(4.3, 0.85, "$20$", LG)
    s += noeud(5.6, 0.85, "$30$", LG)
    s += noeud(0.9, 1.1, "$4$", LG)
    s += noeud(2.3, 1.1, "$12$", LO)
    s += legende("$12$ est pair sans être un multiple de $10$ :\\\\la réciproque est fausse", LO)
    s += legende("petit cadre dans le grand : multiple de $10$ $\\Rightarrow$ pair", LV)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def premier(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def c3_corrige():
    _reset()
    vals = [(n, n * n + n + 11) for n in range(0, 11)]
    POINTS["c3"] = vals
    premier_ce = next(n for n, v in vals if not premier(v))
    lignes = [["$n$", "$n^2 + n + 11$", "premier ?"]]
    for n, v in vals:
        if premier(v):
            lignes.append([f"${n}$", f"${v}$", "oui"])
        else:
            lignes.append([f"${n}$", f"${v} = 11^2$", "non"])
    i = premier_ce + 1
    s = grille(lignes, [0.9, 2.3, 2.1], 0.42, verts=[(i, 0), (i, 1), (i, 2)])
    s += legende(f"$n = {premier_ce}$ : premier contre-exemple", LV)
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    _reset()
    A, B = (0.8, 0.0), (4.3, 0.0)
    ang = 110
    L, Lx = 2.2, 0.65
    ua = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    ub = (math.cos(math.radians(180 - ang)), math.sin(math.radians(180 - ang)))
    POINTS["c4"] = (ang, ang, 2 * ang)
    s = trait(A, B, f"{BL},line width=1.2pt")
    for P0, u in ((A, ua), (B, ub)):
        M = (P0[0] + L * u[0], P0[1] + L * u[1])
        N = (P0[0] + (L + Lx) * u[0], P0[1] + (L + Lx) * u[1])
        s += trait(P0, M, f"{BL},line width=1.2pt")
        s += trait(M, N, f"{BL},line width=0.9pt,dash pattern=on 3pt off 2pt")
    r = 0.45
    s += f"\\draw[{OR},line width=0.9pt] ({f(A[0] + r)},{f(A[1])}) arc (0:{ang}:{r});\n"
    s += (f"\\draw[{OR},line width=0.9pt] ({f(B[0] + r * ub[0])},{f(B[1] + r * ub[1])}) "
          f"arc ({180 - ang}:180:{r});\n")
    s += pastille(*A, BL, 0.055) + pastille(*B, BL, 0.055)
    s += noeud(A[0], -0.12, "$A$", LN, "north")
    s += noeud(B[0], -0.12, "$B$", LN, "north")
    s += noeud(1.6, 0.86, "$\\widehat{A} > 90^\\circ$", LO)
    s += noeud(3.5, 0.86, "$\\widehat{B} > 90^\\circ$", LO)
    s += noeud(2.55, 2.05, "les côtés s'écartent :\\\\aucun sommet $C$", LO)
    s += legende("$\\widehat{A} + \\widehat{B} > 180^\\circ$ : impossible dans un triangle", LV)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [
    ("cas $n$ pair,\\\\cas $n$ impair", "$n^2 - n = n(n - 1)$ :\\\\un des facteurs est pair", True, "vrai"),
    ("l'exemple $n = 3$\\\\suffit", "un exemple ne prouve\\\\pas un « pour tout »", False, "faux"),
    ("un exemple pour\\\\« il existe »", "$x = 0{,}5$ :\\\\$0{,}25 < 0{,}5$", True, "vrai"),
    ("démontrer\\\\la réciproque", "ce n'est pas la même\\\\implication", False, "faux"),
    ("passer par\\\\la contraposée", "« $n$ pair $\\Rightarrow n^2$ pair »", True, "vrai"),
]
POINTS["c5"] = [ok for _, _, ok, _ in C5]
FIGURES["c5_corrige"] = fig(verdicts(C5, [3.2, 4.2, 1.4], [0.5] + [0.88] * 5))


# ================================================================ épreuve : le sondage du lycée
N_E, N_A, N_B, N_AB = 120, 70, 85, 48
A_SEUL, B_SEUL = N_A - N_AB, N_B - N_AB
REUNION = N_A + N_B - N_AB
AUCUN = N_E - REUNION
POINTS["ex"] = (N_E, N_A, N_B, N_AB, A_SEUL, B_SEUL, REUNION, AUCUN)


def sondage(zone=None, coul="otGreen!22"):
    s = venn(zone, coul)
    s += noms_venn(f"$A$ : bus (${N_A}$)", f"$B$ : cantine (${N_B}$)", f"$E$ : ${N_E}$ élèves")
    return s


def ex_enonce():
    _reset()
    s = sondage()
    s += noeud(*ZM, f"${N_AB}$", LN)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    _reset()
    s = sondage("A-B")
    s += noeud(*ZG, "$A \\cap \\overline{B}$", LV)
    s += noeud(*ZM, f"${N_AB}$", LN)
    s += legende("bus, mais pas cantine : dans $A$ et hors de $B$", LV)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    _reset()
    s = sondage("nonA")
    s += noeud(UNIV[2] - 0.12, UNIV[1] + 0.1, "$\\overline{A}$ : pas de bus", LV, "south east")
    s += legende(f"$\\mathrm{{Card}}(\\overline{{A}}) = {N_E} - {N_A} = {N_E - N_A}$", LV)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    _reset()
    s = sondage("AuB")
    s += noeud(*ZM, f"${N_AB}$", LO)
    s += legende(f"$\\mathrm{{Card}}(A \\cup B) = {N_A} + {N_B} - {N_AB} = {REUNION}$", LV)
    s += legende(f"les ${N_AB}$ du milieu sont comptés deux fois :\\\\on les retire une fois", LO)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    _reset()
    s = sondage()
    s += noeud(*ZG, f"${A_SEUL}$", LV)
    s += noeud(*ZM, f"${N_AB}$", LV)
    s += noeud(*ZD, f"${B_SEUL}$", LV)
    s += noeud(UNIV[2] - 0.12, UNIV[1] + 0.1, f"$\\overline{{A}} \\cap \\overline{{B}}$ : ${AUCUN}$", LV, "south east")
    s += legende(f"${A_SEUL} + {N_AB} + {B_SEUL} + {AUCUN} = {N_E}$ élèves", LV)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

X5 = [("tous les élèves", "au moins un élève"), ("prend le bus", "ne prend pas le bus"), ("ou", "et"),
      ("mange à la cantine", "ne mange pas à la cantine")]


def x5_corrige():
    _reset()
    lignes = [["dans la phrase", "dans la négation"]] + [list(c) for c in X5]
    s = grille(lignes, [3.7, 4.8], 0.5, verts=[(i, 1) for i in range(1, 5)])
    s += legende("négation : « au moins un élève ne prend pas le bus\\\\et ne mange pas à la cantine »", LV)
    s += legende(f"elle est vraie : ${AUCUN}$ élèves ne sont ni dans $A$ ni dans $B$", LG)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    _reset()
    s = sondage("A-B", "otOrange!18")
    s += noeud(*ZG, f"${A_SEUL}$", LO)
    s += noeud(*ZM, f"${N_AB}$", LN)
    s += legende(f"contre-exemples : bus sans cantine,\\\\${N_A} - {N_AB} = {A_SEUL}$ élèves", LV)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()

X7 = ["contraposée : on suppose $A \\cap B = \\varnothing$",
      "alors $\\mathrm{Card}(A \\cap B) = 0$",
      "$\\mathrm{Card}(A \\cup B) = \\mathrm{Card}(A) + \\mathrm{Card}(B) - 0$",
      "contraposée vraie : implication vraie",
      f"sondage : ${REUNION} < {N_A} + {N_B}$, donc $A \\cap B \\neq \\varnothing$"]


def x7_corrige():
    _reset()
    larg, h, gap = 7.3, 0.62, 0.36
    s, y = "", 0.0
    for i, t in enumerate(X7):
        der = i == len(X7) - 1
        s += rect(0, y - h, larg, y, FV if der else "white", VD, 0.8)
        s += noeud(0.3, y - h / 2, f"${i + 1}$", TN, garder=False)
        s += noeud(larg / 2 + 0.25, y - h / 2, t, CV if der else "cel", garder=False)
        if not der:
            s += trait((larg / 2, y - h - 0.04), (larg / 2, y - h - gap + 0.04), AR)
        y -= h + gap
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [
    ("cantine $\\Rightarrow$ bus", f"${B_SEUL}$ élèves : cantine\\\\sans bus", False, "faux"),
    ("$\\mathrm{Card}(A \\cup B) \\leqslant$\\\\$\\mathrm{Card}(A) + \\mathrm{Card}(B)$",
     "on retire\\\\$\\mathrm{Card}(A \\cap B) \\geqslant 0$", True, "vrai"),
    (f"« ou » : les ${N_AB}$\\\\sont comptés", "le « ou » est inclusif", True, "vrai"),
    ("$\\mathrm{Card}(A \\cap B)$\\\\$> \\mathrm{Card}(A)$", "$A \\cap B \\subset A$", False, "faux"),
    ("la contraposée\\\\proposée", "on nie\\\\et on échange", True, "vrai"),
]
POINTS["x8"] = [ok for _, _, ok, _ in X8]
FIGURES["x8_corrige"] = fig(verdicts(X8, [3.3, 3.9, 1.4], [0.5] + [0.88] * 5))
