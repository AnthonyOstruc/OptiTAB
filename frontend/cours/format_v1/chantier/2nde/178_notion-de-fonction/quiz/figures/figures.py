# -*- coding: utf-8 -*-
r"""Figures du quiz « Notion de fonction » (mathématiques Seconde, notion 178).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Machine d'appel, écran et valeur renvoyée, tests d'une fonction, appels imbriqués, variables locales (deux cadres),
valeurs d'un randint, cases d'un tirage, grille de 50 lancers, programme indenté avec repères, tableaux de valeurs,
balayage, accumulateurs, barres du tarif de location, arbre d'appels, tableaux de verdicts. Toutes les valeurs
sont calculées ici en exécutant les mêmes programmes Python que les questions (relues par verif_quiz.py via POINTS).
Énoncé sans vert ni réponse ; corrigés complétés en vert foncé ; aucun texte sur un trait.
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



import contextlib as _ctx
import io as _io

AR = f"{BL},line width=0.8pt,{FLECHE}"
ARV = f"{VD},line width=0.9pt,{FLECHE}"
GUIDE = "otMuted!45,line width=0.6pt"
POINTILLE = "otMuted,dash pattern=on 3pt off 2pt"


def sortie(programme, env=None):
    """Exécute un programme ; renvoie (lignes affichées, variables)."""
    env = dict(env or {})
    t = _io.StringIO()
    with _ctx.redirect_stdout(t):
        exec(programme, env)
    return t.getvalue().split("\n")[:-1], env


CONTEXTE = """from random import randint

def prix(h):
    if h <= 1:
        return 4
    return 4 + 3 * (h - 1)

def recette(n, h):
    return n * prix(h)

def duree():
    return randint(1, 5)
"""
_v, ENV = sortie(CONTEXTE)
prix, recette = ENV["prix"], ENV["recette"]


# ================================================================ quiz 1
def _p(x):
    return 5 * x - 3


POINTS["a1"] = {"x": 4, "p": _p(4)}


def a1_corrige():
    _reset()
    s = rect(0, -0.32, 0.9, 0.32, "otNavy!6", BL, 0.8)
    s += noeud(0.45, 0, code("4"), TN, garder=False)
    s += noeud(0.45, 0.42, "argument", TM, "south")
    s += trait((1.0, 0), (1.75, 0), AR)
    s += rect(1.85, -0.62, 5.15, 0.62, "otNavy!4", BL, 0.9)
    s += noeud(3.5, 0.27, code("p(4)"), TN, garder=False)
    s += noeud(3.5, -0.27, "$5 \\times 4 - 3$", "cel", garder=False)
    s += trait((5.25, 0), (6.0, 0), ARV)
    s += rect(6.1, -0.32, 7.0, 0.32, FV, VD, 0.8)
    s += noeud(6.55, 0, code(str(POINTS["a1"]["p"])), CV, garder=False)
    s += noeud(6.55, 0.42, "renvoyé", f"cel,text={VD}", "south")
    s += legende(code("x") + " est remplacé par $4$ : $20 - 3 = 17$")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

A2 = "def double_moins(x):\n    print(2 * x - 1)\n\nr = double_moins(6)\n"
_s2, _e2 = sortie(A2)
POINTS["a2"] = {"affiche": _s2, "r": _e2["r"]}


def a2_corrige():
    _reset()
    lignes = [["", "résultat"],
              ["affiché à l'écran (" + code("print") + ")", code(POINTS["a2"]["affiche"][0])],
              ["renvoyé, rangé dans " + code("r"), code(repr(POINTS["a2"]["r"]))]]
    s = grille(lignes, [4.3, 1.8], 0.6, verts=[(2, 0), (2, 1)])
    s += legende("sans " + code("return") + ", la fonction renvoie " + code("None"))
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

A3 = """def tarif_colis(m):
    if m <= 2:
        return 5
    elif m <= 10:
        return 5 + 1.5 * (m - 2)
    else:
        return 20
"""
_v, _e3 = sortie(A3)
POINTS["a3"] = {"tests": [6 <= 2, 6 <= 10], "valeur": _e3["tarif_colis"](6)}


def a3_corrige():
    _reset()
    lignes = [["test", "résultat", "bloc"],
              [code("m <= 2"), code("6 <= 2") + " : " + code("False"), "sauté"],
              [code("m <= 10"), code("6 <= 10") + " : " + code("True"), cp("5 + 1.5 * 4")],
              [code("else"), "non testé", "ignoré"]]
    s = grille(lignes, [1.9, 3.5, 2.6], 0.58, verts=[(2, 0), (2, 1), (2, 2)], muets=[(1, 2), (3, 0), (3, 1), (3, 2)])
    s += legende("$5 + 1{,}5 \\times 4 = 11$ : la fonction renvoie " + code("11.0"))
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

A4_DEF = """def carre_plus(x):
    return x * x + 1

def compose(x):
    y = carre_plus(x)
    return 2 * y
"""
_v, _e4 = sortie(A4_DEF)
A4 = [("carre_plus(3)", "$3 \\times 3 + 1$"), ("compose(3)", "$2 \\times 10$"),
      ("carre_plus(compose(1))", cp("carre_plus(4)")), ("compose(0)", "$2 \\times 1$")]
POINTS["a4"] = [eval(a, _e4) for a, _c in A4]


def a4_corrige():
    _reset()
    lignes = [["appel", "calcul", "valeur"]]
    for (a, c), v in zip(A4, POINTS["a4"]):
        lignes.append([cp(a), c, code(str(v))])
    s = grille(lignes, [4.6, 2.7, 1.2], 0.56, verts=[(i, 2) for i in range(1, 5)])
    s += legende("d'abord l'appel le plus intérieur :\\\\" + code("compose(1)") + " vaut $4$, puis " + code("carre_plus(4)") + " vaut $17$")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = "def moy(a, b):\n    m = (a + b) / 2\n    return m\n\nm = 5\nr = moy(8, 14)\n"
_v, _e5 = sortie(A5)
_moy = _e5["moy"]
POINTS["a5"] = {"m": _e5["m"], "r": _e5["r"], "a_global": "a" in _e5,
                "ok": [_e5["r"] == 11.0, _moy(8, 14) + 1 == 12.0, _e5["m"] == 11.0, _moy(14, 8) == _moy(8, 14), "a" in _e5]}


def a5_corrige():
    _reset()
    s = ""
    # programme principal
    s += rect(0, -2.15, 2.8, 0, "white", BL, 0.9)
    s += rect(0, -0.55, 2.8, 0, "otNavy!8", BL, 0.9)
    s += noeud(1.4, -0.275, "programme", TN, garder=False)
    s += noeud(1.4, -1.0, code("m = " + str(POINTS["a5"]["m"])), "cel", garder=False)
    s += noeud(1.4, -1.7, code("r = " + str(POINTS["a5"]["r"])), CV, garder=False)
    # appel
    s += rect(4.2, -2.15, 7.9, 0, "otMuted!5", POINTILLE, 0.8)
    s += rect(4.2, -0.55, 7.9, 0, "otMuted!12", POINTILLE, 0.8)
    s += noeud(6.05, -0.275, "appel " + cp("moy(8, 14)"), "cel,text=otMuted", garder=False)
    s += noeud(6.05, -0.85, code("a = 8"), "cel", garder=False)
    s += noeud(6.05, -1.28, code("b = 14"), "cel", garder=False)
    s += noeud(6.05, -1.7, code("m = 11.0"), "cel", garder=False)
    s += trait((4.1, -1.7), (2.9, -1.7), ARV)
    s += noeud(3.5, -1.62, cp("return"), CV, "south")
    s += noeud(6.05, -2.27, "variables locales,\\\\effacées après l'appel", TM, "north")
    s += legende("le " + code("m") + " du programme garde la valeur $5$", xc=3.95)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
POINTS["b1"] = list(range(2, 6))


def b1_corrige():
    _reset()
    k = 0.95
    s = f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (-0.25,0) -- ({f(7.5 * k)},0);\n"
    CTX["segs"].append(((-0.25, 0), (7.5 * k, 0)))
    for v in range(8):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(v * k)},-0.07) -- ({f(v * k)},0.07);\n"
        st = CV if v in POINTS["b1"] else TM
        s += noeud(v * k, -0.3, code(str(v)), st, "north")
    for v in POINTS["b1"]:
        s += f"\\fill[{VD}] ({f(v * k)},0) circle (0.11);\n"
        CTX["boites"].append((v * k - 0.12, -0.12, v * k + 0.12, 0.12))
        s += noeud(v * k, 0.2, "$\\dfrac{1}{4}$", LV, "south")
    s += legende(code("randint(2, 5)") + " : un entier de $2$ à $5$, bornes incluses")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
POINTS["b2"] = {"favorables": [v for v in range(1, 9) if v <= 3], "total": 8}


def b2_corrige():
    _reset()
    w = 0.8
    s = liste(list(range(1, 9)), w=w, verts=[0, 1, 2], indices=False)
    s += noeud(1.5 * w, 0.74, code('"gagné"'), CV, "south")
    s += noeud(5.5 * w, 0.74, code('"perdu"'), TM, "south")
    s += legende("$3$ valeurs sur $8$ : probabilité $\\dfrac{3}{8}$")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
POINTS["b3"] = {"k": 18, "n": 50, "f": 18 / 50}


def b3_corrige():
    _reset()
    c = 0.42
    s = ""
    for i in range(POINTS["b3"]["n"]):
        r, j = divmod(i, 10)
        x, y = j * c, -r * c
        if i < POINTS["b3"]["k"]:
            s += rect(x + 0.03, y + 0.03, x + c - 0.03, y + c - 0.03, FV, VD, 0.7)
        else:
            s += rect(x + 0.03, y + 0.03, x + c - 0.03, y + c - 0.03, "white", "otMuted!70", 0.6)
    s += noeud(10 * c + 0.2, -0.79, "$50$ lancers\\\\dont $18$ succès", LV, "west")
    s += legende(code("k / n") + " $= \\dfrac{18}{50} = 0{,}36$")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

B4 = [(0, "def freq_double(n):"), (1, "k = 0"), (1, "for i in range(n):"), (2, "d1 = randint(1, 6)"),
      (2, "d2 = randint(1, 6)"), (2, "if d1 == d2:"), (3, "k = k + 1"), (1, "return k / n")]
B4_CODE = "from random import randint\n" + "\n".join("    " * n + t for n, t in B4) + "\n"
_v, _e6 = sortie(B4_CODE)
POINTS["b4"] = {"lignes": [t for _n, t in B4], "f": _e6["freq_double"](60000)}


def b4_corrige():
    _reset()
    dy, ind, x0 = 0.5, 0.62, 0.55
    s = ""
    for j, (lev, t) in enumerate(B4):
        y = -j * dy
        s += noeud(0.12, y, cp(str(j + 1)), TM)
        st = TM if j == 0 else (CV if j == len(B4) - 1 else "cel")
        s += noeud(x0 + lev * ind, y, code(t), st, "west")
    # repères d'indentation : corps de la fonction, de la boucle, du test
    for lev, a, b in ((1, 1, 7), (2, 3, 6), (3, 6, 6)):
        xg = x0 + (lev - 1) * ind + 0.12
        s += trait((xg, -a * dy + 0.2), (xg, -b * dy - 0.2), GUIDE)
    s += noeud(x0 + ind + 1.35, -dy, "avant la boucle", LV, "west")
    s += noeud(x0 + ind + 2.75, -7 * dy, "après la boucle", LV, "west")
    s += legende(code("return k / n") + " est aligné sur le " + code("for") + " :\\\\il s'exécute une fois, après les " + code("n") + " tours")
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

_doubles = sum(1 for a in range(1, 7) for b in range(1, 7) if a == b)
B5 = [("deux appels", "nouveaux lancers\\\\à chaque appel", True, "vrai"),
      ("exactement $\\dfrac{1}{6}$", "la fréquence\\\\fluctue", False, "faux"),
      ("proche de $\\dfrac{1}{6}$", f"${_doubles}$ doubles\\\\sur $36$ couples", True, "vrai"),
      (code("k = 0") + " dans\\\\la boucle", code("k") + " vaut $0$ ou $1$\\\\à la fin", True, "vrai"),
      ("plus de $1$", code("k") + " $\\le$ " + code("n") + ", donc\\\\" + code("k / n") + " $\\le 1$", False, "faux")]
POINTS["b5"] = {"ok": [ok for *_x, ok, _m in B5], "doubles": _doubles}


def b5_corrige():
    _reset()
    return fig(verdicts(B5, [2.9, 3.4, 1.5], [0.6, 0.88, 1.0, 1.0, 0.88, 0.88]))


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
C1 = "def v(x):\n    return x * x - 3 * x\n\nfor x in range(0, 4):\n    print(x, v(x))\n"
_s7, _e7 = sortie(C1)
POINTS["c1"] = _s7


def c1_corrige():
    _reset()
    xs = [int(l.split()[0]) for l in POINTS["c1"]]
    vs = [int(l.split()[1]) for l in POINTS["c1"]]
    lignes = [[code("x")] + [code(str(x)) for x in xs], [code("v(x)")] + [code(str(v)) for v in vs]]
    s = grille(lignes, [1.4] + [1.0] * 4, 0.56, verts=[(0, 4), (1, 4)], entete_col=True)
    s += legende(code("range(0, 4)") + " s'arrête à $3$ : dernière ligne " + code(POINTS["c1"][-1]))
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

C2 = "def fact(n):\n    p = 1\n    for i in range(1, n + 1):\n        p = p * i\n        return p\n"
_v, _e8 = sortie(C2)
_v, _e8b = sortie(C2.replace("        return p", "    return p"))
POINTS["c2"] = {"faux": _e8["fact"](4), "juste": _e8b["fact"](4)}


def c2_corrige():
    _reset()
    lignes = [["tour", code("i"), code("p"), "suite"],
              ["1", code("1"), code(str(POINTS["c2"]["faux"])), code("return p") + " : fin"]]
    for t in (2, 3, 4):
        lignes.append([str(t), "–", "–", "jamais exécuté"])
    muets = [(r, c) for r in (2, 3, 4) for c in range(4)]
    s = grille(lignes, [1.1, 0.8, 0.8, 3.4], 0.52, verts=[(1, 1), (1, 2), (1, 3)], muets=muets)
    s += legende(code("return") + " dans la boucle : " + code("fact(4)") + " renvoie $1$")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

C3 = "def q(x):\n    return x ** 3 - 20\n\ndef approche(n):\n    k = 0\n    while q((k + 1) / n) < 0:\n        k = k + 1\n    return k / n\n"
_v, _e9 = sortie(C3)
XS3 = [2.5, 2.6, 2.7, 2.8]
POINTS["c3"] = {"r": _e9["approche"](10), "cubes": [round(x ** 3, 3) for x in XS3], "signes": [_e9["q"](x) < 0 for x in XS3]}


def _dec(v):
    return "$" + f"{v:.3f}".replace(".", "{,}") + "$"


def c3_corrige():
    _reset()
    lignes = [[code("x"), "$x^3$", "signe de $q(x)$"]]
    for x, c, neg in zip(XS3, POINTS["c3"]["cubes"], POINTS["c3"]["signes"]):
        lignes.append([code(str(x)), _dec(c), "négatif" if neg else "positif"])
    s = grille(lignes, [1.3, 2.0, 2.6], 0.55, verts=[(3, 0), (3, 1), (3, 2)], oranges=[(4, 0), (4, 1), (4, 2)])
    s += legende("$q$ change de signe entre $2{,}7$ et $2{,}8$ :\\\\" + code("approche(10)") + " renvoie " + code("2.7"))
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def trace_c4(n):
    s, s2, etats = 0, 0, [(None, None, 0, 0)]
    for i in range(n):
        x = 2 * i + 1
        s = s + x
        s2 = s2 + x * x
        etats.append((i, x, s, s2))
    m = s / n
    return etats, m, s2 / n - m * m


_t4, _m4, _v4 = trace_c4(4)
POINTS["c4"] = {"trace": _t4, "m": _m4, "v": _v4}


def c4_corrige():
    _reset()
    lignes = [["", code("i"), code("x"), code("s"), code("s2")]]
    for k, (i, x, s1, s2) in enumerate(POINTS["c4"]["trace"]):
        lignes.append(["début" if k == 0 else f"tour {k}", tour(i), tour(x), code(str(s1)), code(str(s2))])
    der = len(lignes) - 1
    s = grille(lignes, [1.5, 0.8, 0.8, 1.0, 1.1], 0.5, verts=[(der, 3), (der, 4)], entete_col=True)
    s += legende("$m = 16 \\div 4 = 4$ et $V = 84 \\div 4 - 4^2 = 5$")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [(code("k = 0") + " dans\\\\la boucle", "remis à $0$\\\\à chaque tour", True, "vrai"),
      (cp("x = freq_un(100)"), code("print") + " : " + code("x") + "\\\\vaut " + code("None"), False, "faux"),
      ("import\\\\manquant", "présent en\\\\première ligne", False, "faux"),
      ("affiche " + code("0.0") + "\\\\ou " + code("0.01"), code("k") + " vaut $0$ ou $1$\\\\à la fin", True, "vrai"),
      ("la correction", code("k = 0") + " avant,\\\\" + cp("return k / n") + " après", True, "vrai")]
POINTS["c5"] = [ok for *_x, ok, _m in C5]


def c5_corrige():
    _reset()
    return fig(verdicts(C5, [3.4, 3.3, 1.5], [0.6, 0.88, 0.88, 0.88, 0.88, 0.88]))


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : la location de vélos
def barres(n_vert=0, k=1.35):
    s = ""
    for h in range(5):
        x0, x1 = h * k, (h + 1) * k
        texte = "$4$ €" if h == 0 else "$+\\,3$ €"
        if n_vert == 0:
            fond, bord, st = ("otNavy!14" if h == 0 else "otNavy!5"), BL, TN
        elif h < n_vert:
            fond, bord, st = FV, VD, CV
        else:
            fond, bord, st = "white", "otMuted!70", TM
        s += rect(x0 + 0.04, 0, x1 - 0.04, 0.62, fond, bord, 0.8)
        s += noeud((x0 + x1) / 2, 0.31, texte, st, garder=False)
    s += f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (0,-0.15) -- ({f(5 * k + 0.4)},-0.15);\n"
    CTX["segs"].append(((0, -0.15), (5 * k + 0.4, -0.15)))
    for h in range(6):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(h * k)},-0.22) -- ({f(h * k)},-0.08);\n"
        s += noeud(h * k, -0.32, f"${h}$", TM, "north")
    s += noeud(2.5 * k, -0.78, "durée (en heures)", TM, "north")
    if n_vert == 0:
        s += noeud(0.5 * k, 0.74, "1\\textsuperscript{re} heure", "cel,text=otNavy", "south")
        s += noeud(3 * k, 0.74, "chaque heure en plus", "cel,text=otNavy", "south")
    return s


POINTS["ex"] = {"prix": [prix(h) for h in range(1, 6)]}


def ex_enonce():
    _reset()
    return fig(barres(0))


FIGURES["ex_enonce"] = ex_enonce()
POINTS["x1"] = prix(3)


def x1_corrige():
    _reset()
    s = barres(3)
    s += legende(code("prix(3)") + " $= 4 + 3 \\times 2 = 10$")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()
POINTS["x2"] = {"r52": recette(5, 2), "r25": recette(2, 5)}


def x2_corrige():
    _reset()
    lignes = [["appel", code("n"), code("h"), "calcul", "valeur"],
              [cp("recette(5, 2)"), code("5"), code("2"), f"$5 \\times {prix(2)}$", code(str(recette(5, 2)))],
              [cp("recette(2, 5)"), code("2"), code("5"), f"$2 \\times {prix(5)}$", code(str(recette(2, 5)))]]
    s = grille(lignes, [2.7, 0.75, 0.75, 1.9, 1.3], 0.58, verts=[(1, 4), (2, 4)])
    s += legende("$35 \\neq 32$ : l'ordre des arguments compte")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()
X3 = [1, 2, 4]
POINTS["x3"] = {"prix": [prix(h) for h in X3], "total": sum(prix(h) for h in X3)}


def x3_corrige():
    _reset()
    s = rect(1.7, 1.2, 5.5, 1.8, "otNavy!6", BL, 0.9)
    s += noeud(3.6, 1.5, code("journee(1, 2, 4)"), TN, garder=False)
    for (xa, xb), h, v in zip(((2.7, 0.95), (3.6, 3.6), (4.5, 6.25)), X3, POINTS["x3"]["prix"]):
        s += trait((xa, 1.15), (xb, 0.4), AR)
        s += rect(xb - 0.92, -0.3, xb + 0.92, 0.32, "white", BL, 0.8)
        s += noeud(xb, 0.01, code(f"prix({h})"), "cel", garder=False)
        s += noeud(xb, -0.42, f"${v}$", LV, "north")
    s += legende(f"${' + '.join(str(v) for v in POINTS['x3']['prix'])} = {POINTS['x3']['total']}$", xc=3.6)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()
X4 = list(range(2, 9, 2))
POINTS["x4"] = [prix(h) for h in X4]


def x4_corrige():
    _reset()
    lignes = [[code("h")] + [code(str(h)) for h in X4], [cp("prix(h)")] + [code(str(v)) for v in POINTS["x4"]]]
    s = grille(lignes, [1.6] + [1.1] * 4, 0.56, verts=[(1, j) for j in range(1, 5)], entete_col=True)
    s += legende("quand " + code("h") + " augmente de $2$, le prix augmente de $6$ €")
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()
POINTS["x5"] = {h: prix(h) for h in range(1, 6)}


def table_durees(avec_test=False):
    durees = list(range(1, 6))
    lignes = [[cp("duree()")] + [code(str(d)) for d in durees],
              [cp("prix(duree())")] + [code(str(prix(d))) for d in durees]]
    verts = [(1, j) for j in range(1, 6)]
    if avec_test:
        lignes.append([cp("prix > 8") + " ?"] + ["oui" if prix(d) > 8 else "non" for d in durees])
        verts = [(i, j) for i in range(3) for j in range(1, 6) if prix(durees[j - 1]) > 8]
    muets = [(2, j) for j in range(1, 6) if avec_test and prix(durees[j - 1]) <= 8]
    return grille(lignes, [2.8] + [0.95] * 5, 0.56, verts=verts, muets=muets, entete_col=True)


def x5_corrige():
    _reset()
    s = table_durees()
    s += legende("cinq prix possibles, chacun avec la probabilité $\\dfrac{1}{5}$")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()
POINTS["x6"] = {"succes": [d for d in range(1, 6) if prix(d) > 8], "p": sum(prix(d) > 8 for d in range(1, 6)) / 5}


def x6_corrige():
    _reset()
    s = table_durees(True)
    s += legende("$3$ cas sur $5$ : $p = \\dfrac{3}{5} = 0{,}6$")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def trace_x7(budget):
    h, etats = 1, []
    while True:
        t = prix(h + 1) <= budget
        etats.append((h, prix(h + 1), t))
        if not t:
            return etats, h
        h = h + 1


_t7, _h7 = trace_x7(30)
POINTS["x7"] = {"trace": _t7, "h": _h7}


def x7_corrige():
    _reset()
    lignes = [[code("h"), cp("prix(h + 1)"), cp("<= 30") + " ?"]]
    for h, p, t in POINTS["x7"]["trace"]:
        lignes.append([code(str(h)), code(str(p)), "vrai" if t else "faux : on sort"])
    der = len(lignes) - 1
    s = grille(lignes, [0.9, 2.2, 2.6], 0.5, verts=[(der, 0), (der, 1), (der, 2)])
    s += legende(code("heures_max(30)") + " renvoie $9$ : " + code("prix(9)") + " vaut $28$")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("deux appels\\\\" + cp("freq(1000)"), "simulation : la\\\\fréquence fluctue", False, "faux"),
      (code("print") + " dans\\\\" + code("prix"), cp("None + None") + " :\\\\" + code("TypeError"), True, "vrai"),
      (code("prix(2.5)"), "renvoie $8{,}5$,\\\\sans erreur", False, "faux"),
      ("import oublié", code("randint") + " inconnu :\\\\" + code("NameError"), True, "vrai"),
      (code("prix(0)"), code("0 <= 1") + " : $4$ €", True, "vrai")]
POINTS["x8"] = [ok for *_x, ok, _m in X8]


def x8_corrige():
    _reset()
    return fig(verdicts(X8, [3.0, 3.5, 1.5], [0.6, 0.88, 0.88, 0.88, 0.88, 0.6]))


FIGURES["x8_corrige"] = x8_corrige()
