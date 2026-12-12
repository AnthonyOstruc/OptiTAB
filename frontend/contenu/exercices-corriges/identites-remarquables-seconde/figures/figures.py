# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les identités remarquables : Seconde ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/identites-remarquables-seconde --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Les schémas d'aires sont dessinés à l'échelle pour une valeur de x choisie
(X_DESSIN de chaque figure) : chaque longueur notée (2x + 5, 3x − 2…) mesure
sur le dessin sa valeur pour ce x, à l'échelle de la figure, et chaque aire
notée est celle du morceau dessiné. Les classes Schema et Repere gardent la
trace de ce qu'elles dessinent ; ../verifier.py relit ces données, recalcule
tout avec sympy et compare à la page.

La page a 4 exercices : ex1_* (développer avec les identités remarquables),
ex2_* (factoriser), ex3_* (équations produit nul et x² = a) et ex4_* (type
bac : deux carrés posés sur un segment).
"""
import re
from fractions import Fraction as F

PETIT = r"\fontsize{9}{11}\selectfont"
TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"
SANS = r"\otRegular\fontsize{9.5}{12}\selectfont"
NAVY, VERT, ROUGE, ORANGE = "otNavy", "otGreenDark", "otRed", "otOrange!85!black"

# Couleurs des morceaux : carré du premier terme, double produit, carré du second terme
C_A2, C_AB, C_B2 = "otNavy!13", "otOrange!30", "otGreen!26"
C_RETIRE, C_RESTE, C_TETE = "otMuted!16", "otGreen!26", "otSky"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
# Un facteur affine ax + b est noté (a, b).
EX1_A = (2, 5)                          # A = (2x + 5)²
EX1_B = (5, -3)                         # B = (5x − 3)²
EX1_C = ((4, 3), (4, -3))               # C = (4x + 3)(4x − 3)
EX1_X = 2                               # x des dessins de l'exercice 1 (l'énoncé dit x > 1)
EX1_CARRE, EX1_ROND = 98, 100           # 98² = (100 − 2)²
EX1_PRODUIT = (103, 97)                 # 103 × 97 = (100 + 3)(100 − 3)
EX2_D = ((3, -2), (1, 6), (4, -1))      # D = (3x − 2)(x + 6) − (3x − 2)(4x − 1)
EX2_E = (9, 6, 1)                       # E = 9x² + 6x + 1
EX2_F = ((3, 2), (1, -1))               # F = (3x + 2)² − (x − 1)²
EX2_G = ((2, 3), (1, 2))                # G = 4x² − 9 + (2x + 3)(x + 2)
EX2_X = {"D": F(3, 2), "F": F(5, 2), "G": 6}   # x des dessins de l'exercice 2
EX3_Q1 = ((4, 7), (-1, 3))              # (4x + 7)(3 − x) = 0
EX3_Q2 = (12, -3)                       # x² = 12, puis x² = −3 (x² + 3 = 0)
EX3_Q3 = ((1, 1), (3, -2), (1, 4))      # (x + 1)(3x − 2) = (x + 1)(x + 4)
EX3_Q4 = ((1, 3), (2, -1))              # (x + 3)² = (2x − 1)²
EX4_AB, EX4_AIRE = 10, 58               # [AB] de 10 cm ; somme des aires égale à 58 cm²
EX4_X_ENONCE = F(18, 5)                 # AM = 3,6 cm sur la figure de l'énoncé (aucune réponse)


def nb(v):
    """Nombre en LaTeX : entier, décimal exact (virgule) ou fraction."""
    v = F(v)
    if v.denominator == 1:
        n = abs(v.numerator)
        s = f"{n:,}".replace(",", r"\,") if n >= 1000 else str(n)
        return ("-" if v < 0 else "") + s
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        k = 0
        while (v * 10 ** k).denominator != 1:
            k += 1
        return f"{float(v):.{k}f}".replace(".", "{,}")
    return ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def terme(c, puis):
    """c·x^puis sans signe (c > 0)."""
    if puis == 0:
        return nb(c)
    var = "x" if puis == 1 else f"x^{puis}"
    return var if c == 1 else nb(c) + var


def poly(*coefs):
    """poly(a, b, c) = 'ax^2 + bx + c' (du plus haut degré au plus bas)."""
    n = len(coefs) - 1
    s = ""
    for k, c in enumerate(coefs):
        if c == 0:
            continue
        p = n - k
        if not s:
            s = ("-" if c < 0 else "") + terme(abs(c), p)
        else:
            s += (" - " if c < 0 else " + ") + terme(abs(c), p)
    return s or "0"


def lin(f):
    return poly(*f)


def val(f, x):
    return f[0] * F(x) + f[1]


def f3(v):
    return f"{float(v):.3f}"


# ---------------------------------------------------------------------------
# Un schéma qui garde la trace de ce qu'il dessine
# ---------------------------------------------------------------------------
TOUS = {}   # nom de figure → Schema (relu par verifier.py)


class Schema:
    """Figure TikZ en cm. u = cm par unité de longueur, xval = valeur de x du dessin."""

    def __init__(self, u=1.0, xval=None):
        self.t, self.u, self.xval = [], u, xval
        self.pieces = []   # (x0, y0, x1, y1, aire en LaTeX ou None)
        self.cotes = []    # (longueur en cm, texte LaTeX)
        self.textes = []   # tous les textes posés

    def rect(self, x0, y0, x1, y1, fond, aire=None, trait=NAVY, ep=0.9, tirets=False, police=TXT, etiquette=None):
        st = f"{trait}, line width={ep}pt" + (", dash pattern=on 3pt off 2pt" if tirets else "")
        if fond:
            self.t.append(rf"\fill[{fond}] ({f3(x0)},{f3(y0)}) rectangle ({f3(x1)},{f3(y1)});")
        self.t.append(rf"\draw[{st}] ({f3(x0)},{f3(y0)}) rectangle ({f3(x1)},{f3(y1)});")
        self.pieces.append((x0, y0, x1, y1, aire))
        txt = etiquette if etiquette is not None else (f"${aire}$" if aire else None)
        if txt:
            self.noeud((x0 + x1) / 2, (y0 + y1) / 2, txt, police=police)

    def noeud(self, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
        self.t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f3(x)},{f3(y)}) {{{texte}}};")
        self.textes.append(texte)

    def trait(self, pts, style):
        self.t.append(rf"\draw[{style}] " + " -- ".join(f"({f3(a)},{f3(b)})" for a, b in pts) + ";")

    def cote_h(self, x0, x1, y_bord, texte, dessous=True, ecart=0.32, rappel=True):
        """Cote horizontale de x0 à x1, à ecart cm sous (ou au-dessus de) y_bord ; texte à côté de la flèche."""
        s = -1 if dessous else 1
        y = y_bord + s * ecart
        if rappel:
            for xx in (x0, x1):
                self.trait([(xx, y_bord + s * 0.08), (xx, y + s * 0.12)], "otMuted!70, line width=0.4pt")
        self.t.append(rf"\draw[cote] ({f3(x0)},{f3(y)}) -- ({f3(x1)},{f3(y)});")
        self.noeud((x0 + x1) / 2, y + s * 0.1, f"${texte}$", "north" if dessous else "south")
        self.cotes.append((abs(x1 - x0), texte))

    def cote_v(self, x_bord, y0, y1, texte, gauche=True, ecart=0.32, rappel=True):
        s = -1 if gauche else 1
        x = x_bord + s * ecart
        if rappel:
            for yy in (y0, y1):
                self.trait([(x_bord + s * 0.08, yy), (x + s * 0.12, yy)], "otMuted!70, line width=0.4pt")
        self.t.append(rf"\draw[cote] ({f3(x)},{f3(y0)}) -- ({f3(x)},{f3(y1)});")
        self.noeud(x + s * 0.1, (y0 + y1) / 2, f"${texte}$", "east" if gauche else "west")
        self.cotes.append((abs(y1 - y0), texte))

    def codage(self, a, b, n=1):
        self.t.append(rf"\codage[{n}]{{{f3(a[0])},{f3(a[1])}}}{{{f3(b[0])},{f3(b[1])}}}")

    def fleche(self, a, b, coul="otMuted", ep=0.9):
        self.trait([a, b], f"{coul}, line width={ep}pt, -{{Stealth[length=2.2mm]}}")

    def tikz(self):
        return "\n".join([r"\begin{tikzpicture}[x=1cm,y=1cm]"] + self.t + [r"\end{tikzpicture}"])


def garde(nom, s):
    TOUS[nom] = s
    return s.tikz()


def tableau(s, x0, y0, tetes_col, tetes_lig, cases, couleurs, lc=1.75, lt=1.15, h=0.82):
    """Tableau de multiplication (méthode de la grille) ; (x0, y0) = coin haut-gauche.
    tetes_col : facteurs du haut ; tetes_lig : facteurs de gauche ; cases[i][j] = produit."""
    s.rect(x0, y0 - h, x0 + lt, y0, C_TETE, etiquette=r"$\times$", trait="otNavy", ep=0.8)
    for j, tc in enumerate(tetes_col):
        s.rect(x0 + lt + j * lc, y0 - h, x0 + lt + (j + 1) * lc, y0, C_TETE, etiquette=f"${tc}$", ep=0.8)
    for i, tl in enumerate(tetes_lig):
        y = y0 - (i + 1) * h
        s.rect(x0, y - h, x0 + lt, y, C_TETE, etiquette=f"${tl}$", ep=0.8)
        for j in range(len(tetes_col)):
            s.rect(x0 + lt + j * lc, y - h, x0 + lt + (j + 1) * lc, y, couleurs[i][j], etiquette=f"${cases[i][j]}$", ep=0.8)
    s.tableaux = getattr(s, "tableaux", []) + [(list(tetes_col), list(tetes_lig), [list(c) for c in cases])]
    return x0 + lt + len(tetes_col) * lc, y0 - (len(tetes_lig) + 1) * h


# ---------------------------------------------------------------------------
# Exercice 1 : développer
# ---------------------------------------------------------------------------
def dev_carre(f):
    """(ax + b)² développé : (a², 2ab, b²)."""
    a, b = f
    return a * a, 2 * a * b, b * b


def ex1_enonce():
    s = Schema(u=0.22, xval=EX1_X)
    u, X = s.u, EX1_X
    ca, cb = val(EX1_A, X) * u, val(EX1_B, X) * u
    (p, q) = EX1_C
    lc, hc = val(p, X) * u, val(q, X) * u
    x0 = 0
    s.rect(x0, 0, x0 + ca, ca, C_A2, etiquette=r"$A$", police=r"\fontsize{13}{15}\selectfont")
    for a, b in (((x0, 0), (x0 + ca, 0)), ((x0 + ca, 0), (x0 + ca, ca)), ((x0 + ca, ca), (x0, ca)), ((x0, ca), (x0, 0))):
        s.codage(a, b, 1)
    s.cote_h(x0, x0 + ca, 0, lin(EX1_A), ecart=0.36)
    x1 = x0 + ca + 0.75
    s.rect(x1, 0, x1 + cb, cb, C_AB, etiquette=r"$B$", police=r"\fontsize{13}{15}\selectfont")
    for a, b in (((x1, 0), (x1 + cb, 0)), ((x1 + cb, 0), (x1 + cb, cb)), ((x1 + cb, cb), (x1, cb)), ((x1, cb), (x1, 0))):
        s.codage(a, b, 2)
    s.cote_h(x1, x1 + cb, 0, lin(EX1_B), ecart=0.36)
    x2 = x1 + cb + 0.75
    s.rect(x2, 0, x2 + lc, hc, C_B2, etiquette=r"$C$", police=r"\fontsize{13}{15}\selectfont")
    s.cote_h(x2, x2 + lc, 0, lin(p), ecart=0.36)
    s.cote_v(x2 + lc, 0, hc, lin(q), gauche=False)
    s.figures_aires = [("A", (EX1_A, EX1_A)), ("B", (EX1_B, EX1_B)), ("C", (p, q))]
    return garde("identites-remarquables-trois-figures-aires-a-b-c", s)


def ex1_q1():
    a, b = EX1_A                        # (2x + 5)² : morceaux 2x et 5
    s = Schema(u=0.42, xval=EX1_X)
    l1, l2 = a * EX1_X * s.u, b * s.u
    c2, c1, c0 = dev_carre(EX1_A)
    s.rect(0, 0, l1, l1, C_A2, poly(c2, 0, 0))
    s.rect(l1, 0, l1 + l2, l1, C_AB, poly(a * b, 0))
    s.rect(0, l1, l1, l1 + l2, C_AB, poly(a * b, 0))
    s.rect(l1, l1, l1 + l2, l1 + l2, C_B2, nb(b * b))
    s.cote_h(0, l1, 0, poly(a, 0))
    s.cote_h(l1, l1 + l2, 0, nb(b))
    s.cote_v(0, 0, l1, poly(a, 0))
    s.cote_v(0, l1, l1 + l2, nb(b))
    s.noeud((l1 + l2) / 2, -1.25, f"$({lin(EX1_A)})^2 = {poly(c2, c1, c0)}$", "north")
    return garde("identite-remarquable-carre-2x-plus-5-quatre-morceaux", s)


def ex1_q2():
    a, b = EX1_B                        # (5x − 3)²
    s = Schema()
    c2, c1, c0 = dev_carre(EX1_B)
    t1, t2 = poly(a, 0), nb(b)
    cases = [[poly(a * a, 0, 0), poly(a * b, 0)], [poly(a * b, 0), nb(b * b)]]
    xd, yb = tableau(s, 0, 0, (t1, t2), (t1, t2), cases, [[C_A2, C_AB], [C_AB, C_B2]])
    s.noeud(xd / 2, yb - 0.3, f"$({lin(EX1_B)})^2 = {poly(c2, c1, c0)}$", "north")
    return garde("tableau-pour-developper-5x-moins-3-au-carre", s)


def ex1_q3():
    (a, b), (c, d) = EX1_C              # (4x + 3)(4x − 3)
    s = Schema()
    cases = [[poly(a * c, 0, 0), poly(a * d, 0)], [poly(b * c, 0), nb(b * d)]]
    xd, yb = tableau(s, 0, 0, (poly(c, 0), nb(d)), (poly(a, 0), "+" + nb(b)), cases, [[C_A2, C_RESTE], [C_RESTE, C_AB]])
    s.noeud(xd / 2, yb - 0.3, f"${poly(a * d, 0)} + {poly(b * c, 0)} = 0$", "north", coul=VERT)
    s.noeud(xd / 2, yb - 0.95, f"$({lin((a, b))})({lin((c, d))}) = {poly(a * c, 0, b * d)}$", "north")
    return garde("tableau-4x-plus-3-fois-4x-moins-3-termes-opposes", s)


def ex1_q4():
    """Deux droites graduées : 98 = 100 − 2, puis 97 et 103 à 3 de 100."""
    s = Schema(u=0.82)
    u = s.u
    lo, hi = 95, 105
    s.droites = []

    def axe(y, marques, fleches, legende):
        s.trait([(0, y), ((hi - lo) * u + 0.25, y)], "otInk, line width=0.8pt, -{Stealth[length=2mm]}")
        for v in range(lo, hi + 1):
            xx = (v - lo) * u
            fort = v == EX1_ROND
            s.trait([(xx, y - (0.12 if fort else 0.07)), (xx, y + (0.12 if fort else 0.07))],
                    f"otInk, line width={'1.1' if fort else '0.6'}pt")
        for v, coul in marques:
            xx = (v - lo) * u
            s.t.append(rf"\fill[{coul}] ({f3(xx)},{f3(y)}) circle (2.4pt);")
            s.noeud(xx, y - 0.2, f"${v}$", "north", coul=coul)
        for v, coul in fleches:
            xa, xb = (EX1_ROND - lo) * u, (v - lo) * u
            ecart = v - EX1_ROND
            s.fleche((xa + (0.05 if ecart > 0 else -0.05), y + 0.32), (xb + (0.06 if ecart < 0 else -0.06), y + 0.32), coul, 1.0)
            s.noeud((xa + xb) / 2, y + 0.42, f"${'+' if ecart > 0 else '-'}{abs(ecart)}$", "south", coul=coul)
        s.noeud((hi - lo) * u / 2, y - 0.75, legende, "north")
        s.droites.append((marques, fleches))

    n = EX1_CARRE
    p, q = EX1_PRODUIT
    axe(2.6, [(n, NAVY), (EX1_ROND, "otInk")], [(n, NAVY)], f"${n}^2 = ({EX1_ROND} - {EX1_ROND - n})^2 = {nb(n * n)}$")
    axe(0, [(q, VERT), (EX1_ROND, "otInk"), (p, VERT)], [(q, VERT), (p, VERT)],
        f"${p} \\times {q} = {EX1_ROND}^2 - {p - EX1_ROND}^2 = {nb(p * q)}$")
    return garde("calcul-mental-98-au-carre-et-103-fois-97", s)


# ---------------------------------------------------------------------------
# Repère qui pose ses étiquettes à des places libres (repris de la page des équations de droites)
# ---------------------------------------------------------------------------
def r4(x):
    return f"{float(x):.4f}"


def largeur(texte, pt=10):
    """Largeur approchée (en cm) d'un texte LaTeX d'une ligne."""
    s = re.sub(r"\\(left|right)\b", "", texte)
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
    for a, b in ((r"\,", " "), (r"\;", " "), (r"\!", ""), (r"\quad", "   "), (r"\ ", " "), ("{,}", ",")):
        s = s.replace(a, b)
    s = re.sub(r"\\(mathcal|mathbb|text|mathrm)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\\[a-zA-Z]+", "X", s)
    s = re.sub(r"[{}$^_]", "", s)
    return len(s) * 0.155 * pt / 10 + 0.12


def hauteur(texte, pt=10):
    return (0.62 if "frac" in texte else 0.38) * pt / 10


class Repere:
    """Un repère pgfplots qui mémorise ses traits pour poser les étiquettes à des places libres."""

    def __init__(self, x0, x1, y0, y1, xt, yt, w, h, autres=""):
        self.x0, self.x1, self.y0, self.y1, self.w, self.h = x0, x1, y0, y1, w, h
        self.xt, self.yt = list(xt), list(yt)
        xs = ",".join(str(v) for v in xt)
        ys = ",".join(str(v) for v in yt)
        self.tete = (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
                     rf"  xtick={{{xs}}}, ytick={{{ys}}}, xticklabels={{}}, yticklabels={{}}{autres}]")
        self.traits, self.noeuds, self.obst, self.boites = [], [], [], []
        if y0 < 0 < y1:
            self._ligne([(x0, 0), (x1, 0)])
        if x0 < 0 < x1:
            self._ligne([(0, y0), (0, y1)])
        # les deux titres d'axes, x au bout de l'axe des abscisses et y au-dessus de l'axe des ordonnées
        X, Y = self.cm(x1, 0)
        self.boites.append((X, Y - 0.2, X + 0.35, Y + 0.2))
        X, Y = self.cm(0, y1)
        self.boites.append((X - 0.18, Y, X + 0.18, Y + 0.42))

    # -- coordonnées et obstacles -----------------------------------------
    def cm(self, x, y):
        return ((float(x) - self.x0) / (self.x1 - self.x0) * self.w, (float(y) - self.y0) / (self.y1 - self.y0) * self.h)

    def _ligne(self, pts):
        c = [self.cm(x, y) for x, y in pts]
        for (xa, ya), (xb, yb) in zip(c, c[1:]):
            n = max(1, int(((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5 / 0.02))
            self.obst += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n) for i in range(n + 1)]

    def _point(self, x, y, r=0.075):
        X, Y = self.cm(x, y)
        self.boites.append((X - r, Y - r, X + r, Y + r))

    # -- tracés ---------------------------------------------------------------
    def courbe(self, fn, a, b, style="courbe", n=360):
        pts = [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
        self.traits.append(rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.4f},{y:.4f})' for x, y in pts)}}};")
        self._ligne(pts)

    def seg(self, xa, ya, xb, yb, style):
        self.traits.append(rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(ya)}) -- (axis cs:{r4(xb)},{r4(yb)});")
        self._ligne([(xa, ya), (xb, yb)])

    def horiz(self, y, style, xa=None, xb=None):
        self.seg(self.x0 if xa is None else xa, y, self.x1 if xb is None else xb, y, style)

    def guides(self, x, y):
        self.traits.append(rf"  \guides{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y), (0, y)])

    def guidev(self, x, y):
        self.traits.append(rf"  \guidev{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y)])

    def pnt(self, x, y, coul="otNavy", vide=False):
        self.traits.append(rf"  \{'pntv' if vide else 'pnt'}[{coul}]{{{r4(x)}}}{{{r4(y)}}}")
        self._point(x, y)

    def sol(self, a, b, bornes):
        """Intervalle solution sur l'axe des abscisses ; bornes = {abscisse: True (fermée) / False (ouverte)}."""
        self.traits.append(rf"  \sol{{{r4(a)}}}{{{r4(b)}}}")
        X, Y = self.cm(a, 0)
        X2, _ = self.cm(b, 0)
        self.boites.append((X, Y - 0.06, X2, Y + 0.06))
        for x, ferme in bornes.items():
            self.traits.append(rf"  \{'borneF' if ferme else 'borneO'}{{{r4(x)}}}")
            self._point(x, 0, 0.1)

    def entre(self, fn, gn, a, b, coul="otGreen", opac=0.22, n=120):
        """Zone entre les courbes de fn (en haut) et de gn (en bas), pour x de a à b."""
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        haut = " -- ".join(f"(axis cs:{x:.4f},{fn(x):.4f})" for x in xs)
        bas = " -- ".join(f"(axis cs:{x:.4f},{gn(x):.4f})" for x in reversed(xs))
        self.traits.append(rf"  \fill[{coul}, fill opacity={opac}] {haut} -- {bas} -- cycle;")

    def fleche_le_long(self, fn, a, b, cote, coul, ecart=0.3):
        """Flèche parallèle à la corde de la courbe entre a et b, décalée de ecart cm (cote = +1 à gauche du sens de parcours)."""
        (Xa, Ya), (Xb, Yb) = self.cm(a, fn(a)), self.cm(b, fn(b))
        L = ((Xb - Xa) ** 2 + (Yb - Ya) ** 2) ** 0.5
        nx, ny = -(Yb - Ya) / L * ecart * cote, (Xb - Xa) / L * ecart * cote

        def retour(X, Y):
            return self.x0 + X / self.w * (self.x1 - self.x0), self.y0 + Y / self.h * (self.y1 - self.y0)

        (xa, ya), (xb, yb) = retour(Xa + nx, Ya + ny), retour(Xb + nx, Yb + ny)
        self.seg(xa, ya, xb, yb, f"{coul}, line width=1.1pt, -{{Stealth[length=2.4mm]}}")

    # -- étiquettes -----------------------------------------------------------
    ORDRE = ("north west", "south west", "north east", "south east", "west", "east", "north", "south")

    def _boite(self, X, Y, ancre, L, H, d, s=0.0):
        """Boîte (en cm) d'une étiquette ; s la décale encore verticalement (en s'éloignant du point)."""
        dx = {"west": d, "east": -d}.get(ancre.split()[-1], 0) if ancre not in ("north", "south") else 0
        dy = {"north": -d, "south": d}.get(ancre.split()[0], 0) if ancre not in ("west", "east") else 0
        dy += -s if ancre.startswith("north") else s   # pour west / east, s est signé
        X, Y = X + dx, Y + dy
        if ancre in ("north", "south"):
            xa, xb = X - L / 2, X + L / 2
        else:
            xa, xb = (X, X + L) if ancre.endswith("west") else (X - L, X)
        if ancre in ("west", "east"):
            ya, yb = Y - H / 2, Y + H / 2
        else:
            ya, yb = (Y - H, Y) if ancre.startswith("north") else (Y, Y + H)
        return (xa, ya, xb, yb), (dx, dy)

    def _gene(self, b, marge=0.07):
        """None si la boîte b (en cm) est libre, sinon ce qui la gêne."""
        xa, ya, xb, yb = b
        if ya < -0.22 or xa < -1.4 or xb > self.w + 2.4 or yb > self.h + 0.6:
            return "hors du cadre"
        for X, Y in self.obst:
            if xa - marge < X < xb + marge and ya - marge < Y < yb + marge:
                return f"trait en ({X:.2f} ; {Y:.2f}) cm"
        for (ua, va, ub, vb) in self.boites:
            if xa < ub + 0.03 and ua < xb + 0.03 and ya < vb + 0.03 and va < yb + 0.03:
                return f"étiquette ou point ({ua:.2f} ; {va:.2f}) cm"
        return None

    def _libre(self, b, marge=0.07):
        return self._gene(b, marge) is None

    def _sur_la_grille(self, b):
        """Vrai si une ligne horizontale de la grille traverse le corps du texte : le bord des
        lettres s'y confondrait avec elle (le contrôle des figures le signale)."""
        _, ya, _, yb = b
        return any(ya + 0.05 < self.cm(0, v)[1] < yb - 0.05 for v in self.yt)

    def etiquette(self, x, y, texte, coul="otNavy", ancres=ORDRE, d=0.17, pt=10, obligatoire=True, loin=True):
        X, Y = self.cm(x, y)
        L, H = largeur(texte, pt), hauteur(texte, pt)
        # décalages verticaux supplémentaires : en s'éloignant du point (vers le haut ou le bas pour west/east)
        pas = [0.05 * i for i in range(9)] if loin else [0.0]
        essais = [(dd, ancre, s) for dd in ((d, d + 0.12, d + 0.27) if loin else (d,)) for ancre in ancres
                  for s in (sorted({t * sg for t in pas for sg in (1, -1)}, key=abs) if ancre in ("west", "east") else pas)]
        for dd, ancre, s in essais:
            b, (dx, dy) = self._boite(X, Y, ancre, L, H, dd, s)
            # une graduation est collée à son axe (marge réduite) ; une étiquette garde ses distances
            if self._libre(b, 0.07 if loin else 0.025) and not (loin and self._sur_la_grille(b)):
                self.boites.append(b)
                fonte = GRAD if pt == 9 else TXT
                self.noeuds.append(rf"  \node[anchor={ancre}, text={coul}, fill=white, inner sep=1.2pt, font={fonte}, xshift={dx:.3f}cm, yshift={dy:.3f}cm] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};")
                return ancre
        if obligatoire:
            raisons = "\n".join(f"  {ancre} à {dd:.2f} cm : {self._gene(self._boite(X, Y, ancre, L, H, dd)[0])}" for dd, ancre, s in essais if s == 0)
            raise ValueError(f"aucune place libre pour l'étiquette {texte!r} en ({x} ; {y}), point à ({X:.2f} ; {Y:.2f}) cm\n{raisons}")
        return None

    def graduations(self, sauf_x=(), sauf_y=()):
        for v in self.xt:
            if v not in sauf_x:
                self.etiquette(v, 0, rf"${v}$", "otMuted", ("north", "south"), d=0.13, pt=9, obligatoire=False, loin=False)
        # comme dans le style otWeb : le nombre au-dessus de la ligne de la grille, pas sur elle
        for v in self.yt:
            if v not in sauf_y:
                self.etiquette(0, v, rf"${v}$", "otMuted", ("south east", "south west"), d=0.05, pt=9, obligatoire=False, loin=False)

    def legende(self, lignes, decale=8, pas=17):
        self.noeuds += [rf"  \node[anchor=north, text={coul}, inner sep=1pt, font={TXT}, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
                        for k, (texte, coul) in enumerate(lignes)]

    def lignes(self, nom=None, sous=None, ecart=1.8):
        tete = self.tete
        if nom:
            tete = tete.replace("[otWeb,", f"[otWeb, name={nom},", 1)
        if sous:
            tete = tete.replace("[otWeb,", rf"[otWeb, at={{({sous}.south west)}}, anchor=north west, yshift=-{ecart}cm,", 1)
        return [tete] + self.traits + self.noeuds + [r"\end{axis}"]


def figure(*reperes, ecart=1.8):
    t = [r"\begin{tikzpicture}"]
    for i, r in enumerate(reperes):
        t += r.lignes(nom=f"p{i}", sous=f"p{i - 1}" if i else None, ecart=ecart)
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : factoriser
# ---------------------------------------------------------------------------
TUILE_X, TUILE_U = 1.0, 0.45            # côté x et côté 1 des pièces, en cm (x vaut 20/9 sur le dessin)
XV_TUILES = F(20, 9)


def produit(f, g):
    """(ax + b)(cx + d) développé : (ac, ad + bc, bd)."""
    return f[0] * g[0], f[0] * g[1] + f[1] * g[0], f[1] * g[1]


def ex2_enonce():
    s = Schema(u=TUILE_U, xval=XV_TUILES)
    X, U = TUILE_X, TUILE_U
    a2, a1, a0 = EX2_E
    assert (a2, a1, a0) == (9, 6, 1)
    y_haut = X + 0.25
    for k in range(5):                                    # 5 carrés x² en haut
        s.rect(k * (X + 0.2), y_haut, k * (X + 0.2) + X, y_haut + X, C_A2, "x^2")
    xu = 5 * (X + 0.2) - 0.2 + 0.35
    s.rect(xu, y_haut, xu + U, y_haut + U, C_B2, "1")    # le carré unité
    s.cote_v(xu + U, y_haut, y_haut + U, "1", gauche=False, ecart=0.22)
    for k in range(4):                                    # 4 carrés x² en bas
        s.rect(k * (X + 0.2), 0, k * (X + 0.2) + X, X, C_A2, "x^2")
    s.cote_h(0, X, 0, "x")
    xb = 4 * (X + 0.2) - 0.2 + 0.35
    for k in range(6):                                    # 6 rectangles x × 1
        s.rect(xb + k * (U + 0.15), 0, xb + k * (U + 0.15) + U, X, C_AB, "x")
    s.cote_h(xb, xb + U, 0, "1")
    xf = xb + 5 * (U + 0.15) + U
    s.cote_v(xf, 0, X, "x", gauche=False, ecart=0.22)
    s.tuiles = {"x^2": 9, "x": 6, "1": 1}
    return garde("identite-remarquable-16-pieces-carres-et-rectangles-puzzle", s)


def ex2_q1():
    (a, b), f2, f3_ = EX2_D                 # D = (3x − 2)(x + 6) − (3x − 2)(4x − 1)
    k = (a, b)
    reste = (f2[0] - f3_[0], f2[1] - f3_[1])
    xv = EX2_X["D"]
    s = Schema(u=0.8, xval=xv)
    h, w, w1 = val(k, xv) * s.u, val(f2, xv) * s.u, val(f3_, xv) * s.u
    s.rect(0, 0, w1, h, C_RETIRE, f"({lin(k)})({lin(f3_)})", trait="otMuted", tirets=True)
    s.rect(w1, 0, w, h, C_RESTE, f"({lin(k)})({lin(reste)})", etiquette=r"$D$", police=r"\fontsize{13}{15}\selectfont")
    s.cote_h(0, w, h, lin(f2), dessous=False)
    s.cote_h(0, w1, 0, lin(f3_))
    s.cote_h(w1, w, 0, lin(reste))
    s.cote_v(0, 0, h, lin(k))
    s.noeud(w / 2, -1.2, f"$D = ({lin(k)})({lin(reste)})$", "north")
    return garde("factoriser-avec-un-facteur-commun-3x-moins-2", s)


def ex2_q2():
    s = Schema(u=TUILE_U, xval=XV_TUILES)
    X, U = TUILE_X, TUILE_U
    for i in range(3):
        for j in range(3):
            s.rect(i * X, j * X, (i + 1) * X, (j + 1) * X, C_A2, "x^2")
    for j in range(3):
        s.rect(3 * X, j * X, 3 * X + U, (j + 1) * X, C_AB, "x")
    for i in range(3):
        s.rect(i * X, 3 * X, (i + 1) * X, 3 * X + U, C_AB, "x")
    s.rect(3 * X, 3 * X, 3 * X + U, 3 * X + U, C_B2, "1")
    s.cote_h(0, 3 * X, 0, "3x")
    s.cote_h(3 * X, 3 * X + U, 0, "1")
    s.cote_v(0, 0, 3 * X, "3x")
    s.cote_v(0, 3 * X, 3 * X + U, "1")
    s.noeud((3 * X + U) / 2, -1.2, f"${poly(*EX2_E)} = (3x + 1)^2$", "north")
    s.tuiles = {"x^2": 9, "x": 6, "1": 1}
    s.carre_total = 3 * X + U
    return garde("identite-remarquable-9x2-plus-6x-plus-1-egal-3x-plus-1-au-carre", s)


def ex2_q3():
    fa, fb = EX2_F                          # F = (3x + 2)² − (x − 1)²
    am = (fa[0] - fb[0], fa[1] - fb[1])     # a − b
    ap = (fa[0] + fb[0], fa[1] + fb[1])     # a + b
    xv = EX2_X["F"]
    s = Schema(u=0.25, xval=xv)
    a, b = val(fa, xv) * s.u, val(fb, xv) * s.u
    # à gauche : carré de côté a privé du carré de côté b (coin en haut à droite)
    s.rect(0, 0, a, a - b, C_A2, f"({lin(fa)})({lin(am)})", etiquette="")
    s.rect(0, a - b, a - b, a, C_AB, f"({lin(am)})({lin(fb)})", etiquette="")
    s.rect(a - b, a - b, a, a, None, f"({lin(fb)})^2", trait="otMuted", tirets=True, etiquette="")
    s.cote_h(0, a, 0, lin(fa))
    s.cote_v(0, 0, a, lin(fa))
    s.cote_h(a - b, a, a, lin(fb), dessous=False)
    s.noeud(a / 2, -1.2, f"$({lin(fa)})^2 - ({lin(fb)})^2$", "north")
    # flèche, puis le rectangle de côtés a + b et a − b
    d = a + 1.05
    s.fleche((a + 0.3, (a - b) / 2), (d - 0.3, (a - b) / 2))
    s.rect(d, 0, d + a, a - b, C_A2, f"({lin(fa)})({lin(am)})", etiquette="")
    s.rect(d + a, 0, d + a + b, a - b, C_AB, f"({lin(am)})({lin(fb)})", etiquette="")
    s.cote_h(d, d + a + b, 0, lin(ap))
    s.cote_v(d + a + b, 0, a - b, lin(am), gauche=False)
    s.noeud(d + (a + b) / 2, -1.2, f"$({lin(am)})({lin(ap)})$", "north")
    s.recollement = (a, b)
    return garde("difference-de-deux-carres-3x-plus-2-et-x-moins-1-decoupage", s)


def ex2_q4():
    k, g = EX2_G                            # G = 4x² − 9 + (2x + 3)(x + 2)
    km = (k[0], -k[1])                      # 2x − 3
    tot = (km[0] + g[0], km[1] + g[1])      # 3x − 1
    xv = EX2_X["G"]
    s = Schema(u=0.24, xval=xv)
    h, w1, w2 = val(k, xv) * s.u, val(km, xv) * s.u, val(g, xv) * s.u
    s.rect(0, 0, w1, h, C_A2, poly(k[0] ** 2, 0, -k[1] ** 2))
    s.rect(w1, 0, w1 + w2, h, C_AB, f"({lin(k)})({lin(g)})", etiquette="")
    s.noeud(w1 + w2 / 2, h / 2, rf"$({lin(k)})$\\$\times\,({lin(g)})$", extra=", align=center")
    s.cote_h(0, w1 + w2, h, lin(tot), dessous=False)
    s.cote_h(0, w1, 0, lin(km))
    s.cote_h(w1, w1 + w2, 0, lin(g))
    s.cote_v(0, 0, h, lin(k))
    s.noeud((w1 + w2) / 2, -1.2, f"$G = ({lin(k)})({lin(tot)})$", "north")
    return garde("factoriser-4x2-moins-9-plus-2x-plus-3-fois-x-plus-2", s)


# ---------------------------------------------------------------------------
# Exercice 3 : équations
# ---------------------------------------------------------------------------
def ex3_enonce():
    s = Schema()
    W, H, G = 3.85, 1.2, 0.8
    boites = [((0, H + 0.5), r"\textbf{1.} Tout regrouper dans", r"un membre : $\ldots = 0$"),
              ((W + G, H + 0.5), r"\textbf{2.} Factoriser", r"ce membre"),
              ((W + G, 0), r"\textbf{3.} Produit nul : l’un", r"des facteurs est nul"),
              ((0, 0), r"\textbf{4.} Résoudre, puis", r"contrôler les solutions")]
    for (x0, y0), l1, l2 in boites:
        s.t.append(rf"\draw[otNavy, line width=0.9pt, fill=otSky, rounded corners=4pt] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + W)},{f3(y0 + H)});")
        s.noeud(x0 + W / 2, y0 + H / 2, rf"{l1}\\{l2}", police=SANS, extra=", align=center")
    yh = H + 0.5 + H / 2
    s.fleche((W + 0.08, yh), (W + G - 0.08, yh), NAVY)
    s.fleche((W + G + W / 2, H + 0.42), (W + G + W / 2, H + 0.08), NAVY)
    s.fleche((W + G - 0.08, H / 2), (W + 0.08, H / 2), NAVY)
    s.noeud(W + G / 2, -0.35, r"Cas particulier : $x^2 = a$ a deux solutions, $\sqrt{a}$ et $-\sqrt{a}$,", "north",
            police=SANS)
    s.noeud(W + G / 2, -0.85, r"si $a > 0$ ; une seule, $0$, si $a = 0$ ; aucune si $a < 0$.", "north", police=SANS)
    return garde("methode-resoudre-une-equation-en-factorisant-produit-nul", s)


COURBES = {}   # nom → {"fonctions": [...], "points": [...]} (relu par verifier.py)


def ex3_q1():
    p, q = EX3_Q1
    f = lambda v: val(p, v) * val(q, v)
    r = Repere(-2.6, 3.9, -22, 28, [-2, -1, 1, 2, 3], [-20, -10, 10, 20], w=7.0, h=5.4)
    r.courbe(f, -2.5, 3.8, "courbe")
    sols = [F(-p[1], p[0]), F(-q[1], q[0])]
    for v in sols:
        r.pnt(v, 0, VERT)
    r.etiquette(sols[0], 0, rf"$-\dfrac{{{p[1]}}}{{{p[0]}}}$", VERT, ("north east", "north west", "south east", "south west"))
    r.etiquette(sols[1], 0, rf"${nb(sols[1])}$", VERT, ("north east", "north west", "south east", "south west"))
    r.etiquette(F(19, 10), f(F(19, 10)), rf"$y = ({lin(p)})({nb(q[1])} - x)$", NAVY, ("south west", "west", "north east"))
    r.graduations(sauf_x=(3,))
    COURBES["courbe-equation-produit-nul-4x-plus-7-fois-3-moins-x"] = {
        "fonctions": [f"({lin(p)})({nb(q[1])} - x)"], "points": [(v, 0) for v in sols], "repere": r}
    return figure(r)


def ex3_q2():
    a, b = EX3_Q2
    r = Repere(-4.7, 4.7, -5.5, 19.5, [-4, -2, 2, 4], [5, 10, 15], w=7.2, h=5.6)
    r.courbe(lambda v: v * v, -4.35, 4.35, "courbe")
    r.horiz(a, "otGreenDark, line width=1.1pt")
    r.horiz(b, "otRed, line width=1.1pt, dash pattern=on 4pt off 2.5pt")
    racine = a ** 0.5
    for v in (-racine, racine):
        r.guidev(v, a)
        r.pnt(v, a, VERT)
    r.etiquette(-racine, 0, r"$-2\sqrt{3}$", VERT, ("north", "north east", "north west"))
    r.etiquette(racine, 0, r"$2\sqrt{3}$", VERT, ("north", "north west", "north east"))
    r.etiquette(F(6, 5), a, rf"$y = {a}$", VERT, ("south", "south west", "south east"))
    r.etiquette(F(6, 5), b, rf"$y = {nb(b)}$", "otRed", ("north", "north west", "north east"))
    r.etiquette(F(-16, 5), F(256, 25), r"$y = x^2$", NAVY, ("west", "north west", "south west"))
    r.graduations()
    COURBES["parabole-y-egal-x-carre-et-droites-y-egal-12-et-y-egal-moins-3"] = {
        "fonctions": ["x^2"], "droites": [a, b], "points": [(-racine, a), (racine, a)], "repere": r}
    return figure(r)


def ex3_q3():
    k, g, h = EX3_Q3
    f1 = lambda v: val(k, v) * val(g, v)
    f2 = lambda v: val(k, v) * val(h, v)
    r = Repere(-2.6, 3.8, -7, 46, [-2, 1, 2, 3], [10, 20, 30, 40], w=7.0, h=5.6)
    r.courbe(f1, -2.5, F(73, 20), "courbe")
    r.courbe(f2, -2.5, F(73, 20), "courbe2")
    s1 = F(-k[1], k[0])
    d = (g[0] - h[0], g[1] - h[1])
    s2 = F(-d[1], d[0])
    for v in (s1, s2):
        r.pnt(v, f1(v), VERT)
    r.guidev(s2, f1(s2))
    r.etiquette(s1, 0, rf"${nb(s1)}$", VERT, ("north east", "north west", "south east"))
    r.etiquette(s2, 0, rf"${nb(s2)}$", VERT, ("north east", "north west"))
    r.graduations(sauf_x=(3,))
    r.legende([(rf"en bleu : $y = ({lin(k)})({lin(g)})$", NAVY), (rf"en vert : $y = ({lin(k)})({lin(h)})$", VERT)], decale=14)
    COURBES["deux-courbes-x-plus-1-fois-3x-moins-2-et-x-plus-1-fois-x-plus-4"] = {
        "fonctions": [f"({lin(k)})({lin(g)})", f"({lin(k)})({lin(h)})"], "points": [(s1, f1(s1)), (s2, f1(s2))], "repere": r}
    return figure(r)


def ex3_q4():
    f, g = EX3_Q4
    f1 = lambda v: val(f, v) ** 2
    f2 = lambda v: val(g, v) ** 2
    r = Repere(-3.6, 5.0, -16, 86, [-3, -2, -1, 1, 2, 3], [20, 40, 60, 80], w=7.2, h=6.0)
    r.courbe(f1, F(-7, 2), F(49, 10), "courbe")
    r.courbe(f2, F(-69, 20), F(99, 20), "courbe2")
    d = (f[0] - g[0], f[1] - g[1])
    sm = (f[0] + g[0], f[1] + g[1])
    sols = sorted([F(-d[1], d[0]), F(-sm[1], sm[0])])
    for v in sols:
        r.guidev(v, f1(v))
        r.pnt(v, f1(v), VERT)
    r.etiquette(sols[0], 0, rf"${nb(sols[0])}$", VERT, ("north west", "north east", "north"))
    r.etiquette(sols[1], 0, rf"${nb(sols[1])}$", VERT, ("north east", "north west", "north"))
    r.etiquette(-3, f2(-3), rf"$y = ({lin(g)})^2$", VERT, ("south west", "west", "north east"))
    r.etiquette(F(41, 10), f1(F(41, 10)), rf"$y = ({lin(f)})^2$", NAVY, ("north west", "west", "south east"))
    r.graduations()
    COURBES["deux-paraboles-x-plus-3-au-carre-et-2x-moins-1-au-carre"] = {
        "fonctions": [f"({lin(f)})^2", f"({lin(g)})^2"], "points": [(v, f1(v)) for v in sols], "repere": r}
    return figure(r)


# ---------------------------------------------------------------------------
# Exercice 4 : deux carrés sur un segment
# ---------------------------------------------------------------------------
def segment_carres(s, x, x0=0.0, aires=False, cotes=("x", "10 - x"), noms=("A", "M", "B"), cote_ab=False, codage=True):
    """[AB] de 10 cm (u cm par cm), AM = x : carrés AMNP et MBQR posés au-dessus."""
    u, L = s.u, EX4_AB
    xm, xb = x0 + F(x) * u, x0 + L * u
    c1, c2 = F(x) * u, (L - F(x)) * u
    s.rect(x0, 0, xm, c1, C_A2, ("x^2" if aires is True else aires[0]) if aires else None)
    s.rect(xm, 0, xb, c2, C_B2, ("(10 - x)^2" if aires is True else aires[1]) if aires else None)
    if codage:
        for a, b in (((x0, c1), (xm, c1)), ((x0, 0), (x0, c1))):
            s.codage(a, b, 1)
        for a, b in (((xm, c2), (xb, c2)), ((xb, 0), (xb, c2))):
            s.codage(a, b, 2)
    for xx in (x0, xm, xb):
        s.t.append(rf"\fill[otNavy] ({f3(xx)},0) circle (1.6pt);")
    na, nm, nb_ = noms
    s.noeud(x0 - 0.08, 0, f"${na}$", "east", coul=NAVY)
    s.noeud(xm + 0.06, -0.06, f"${nm}$", "north west", coul=NAVY)
    s.noeud(xb + 0.08, 0, f"${nb_}$", "west", coul=NAVY)
    if cotes and cotes[0]:
        s.cote_h(x0, xm, 0, cotes[0], ecart=0.62)
    if cotes and cotes[1]:
        s.cote_h(xm, xb, 0, cotes[1], ecart=0.62)
    if cote_ab:
        s.cote_h(x0, xb, 0, r"10 \text{ cm}", ecart=1.3)
    return xm, xb, c1, c2


def ex4_enonce():
    s = Schema(u=0.6, xval=EX4_X_ENONCE)
    xm, xb, c1, c2 = segment_carres(s, EX4_X_ENONCE, cotes=("x", None), cote_ab=True)
    s.cotes = [c for c in s.cotes if c[1] != r"10 \text{ cm}"] + [(xb, "10")]
    s.noeud(-0.06, c1 + 0.06, "$P$", "south east", coul=NAVY)
    s.noeud(xm - 0.06, c1 + 0.06, "$N$", "south east", coul=NAVY)
    s.noeud(xm - 0.06, c2 + 0.06, "$R$", "south east", coul=NAVY)
    s.noeud(xb + 0.06, c2 + 0.06, "$Q$", "south west", coul=NAVY)
    return garde("segment-ab-de-10-cm-carres-amnp-et-mbqr", s)


def ex4_q1():
    s = Schema(u=0.6, xval=EX4_X_ENONCE)
    xm, xb, c1, c2 = segment_carres(s, EX4_X_ENONCE, aires=True)
    s.noeud(xb / 2, -1.45, r"$S(x) = x^2 + (10 - x)^2$", "north")
    return garde("aires-x-carre-et-10-moins-x-au-carre-des-deux-carres", s)


def ex4_q2():
    s = Schema()
    cases = [["x^2", "-5x"], ["-5x", "25"]]
    xd, yb = tableau(s, 0, 0, ("x", "-5"), ("x", "-5"), cases, [[C_A2, C_AB], [C_AB, C_B2]], lc=1.55)
    s.noeud(xd / 2, yb - 0.3, r"$(x - 5)^2 = x^2 - 10x + 25$", "north")
    s.noeud(xd / 2, yb - 0.95, r"$2(x - 5)^2 + 50 = 2x^2 - 20x + 100$", "north")
    return garde("developper-2-fois-x-moins-5-au-carre-plus-50", s)


def ex4_q3():
    s = Schema(u=0.6, xval=5)
    xm, xb, c1, c2 = segment_carres(s, 5, aires=("25", "25"), cotes=("5", "5"))
    s.noeud(xb / 2, -1.45, r"$S(5) = 25 + 25 = 50$", "north")
    return garde("m-au-milieu-de-ab-deux-carres-de-25-cm2-somme-minimale-50", s)


def ex4_q4a():
    S = lambda v: F(v) ** 2 + (EX4_AB - F(v)) ** 2
    r = Repere(-0.8, 10.9, -9, 112, [1, 2, 4, 6, 8, 9, 10], [20, 40, 60, 80, 100], w=7.2, h=5.6)
    r.courbe(S, 0, 10, "courbe")
    r.horiz(EX4_AIRE, "otGreenDark, line width=1.1pt", 0, F(105, 10))
    sols = [3, 7]
    for v in sols:
        r.guidev(v, EX4_AIRE)
        r.pnt(v, EX4_AIRE, VERT)
    r.pnt(5, S(5), NAVY)
    for v in sols:
        r.etiquette(v, 0, f"${v}$", VERT, ("north", "north east", "north west"))
    r.etiquette(5, S(5), r"$(5\,;50)$", NAVY, ("north",))
    r.etiquette(F(103, 10), EX4_AIRE, rf"$y = {EX4_AIRE}$", VERT, ("south east", "north east"))
    r.etiquette(F(15, 10), S(F(15, 10)), r"$y = S(x)$", NAVY, ("south west", "west"))
    r.graduations()
    COURBES["courbe-de-s-et-droite-y-egal-58-solutions-3-et-7"] = {
        "fonctions": ["2x^2 - 20x + 100"], "droites": [EX4_AIRE], "points": [(3, 58), (7, 58), (5, 50)], "repere": r}
    return figure(r)


def ex4_q4b():
    s = Schema(u=0.35)
    s.configs = []
    for x0, x, legende in ((0.0, 3, r"$9 + 49 = 58$"), (4.75, 7, r"$49 + 9 = 58$")):
        s.xval = x
        xm, xb, c1, c2 = segment_carres(s, x, x0=x0, aires=(nb(x * x), nb((10 - x) ** 2)), cotes=(nb(x), nb(10 - x)), codage=False)
        s.noeud((x0 + xb) / 2, -1.4, legende, "north")
        s.configs.append((x, [p for p in s.pieces[-2:]], [c for c in s.cotes[-2:]]))
    s.xval = None
    return garde("deux-positions-de-m-am-3-cm-et-am-7-cm", s)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Identités remarquables};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Développer", "Factoriser", "Équations produit nul", "Type bac : deux carrés"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    a, b, x0, y0 = 1.55, 0.85, 5.85, 0.55
    for (u0, v0, u1, v1, c, lab) in ((0, 0, a, a, C_A2, "a^2"), (a, 0, a + b, a, C_AB, "ab"),
                                     (0, a, a, a + b, C_AB, "ab"), (a, a, a + b, a + b, C_B2, "b^2")):
        t.append(rf"\fill[{c}] ({x0 + u0:.2f},{y0 + v0:.2f}) rectangle ({x0 + u1:.2f},{y0 + v1:.2f});")
        t.append(rf"\draw[otNavy, line width=0.9pt] ({x0 + u0:.2f},{y0 + v0:.2f}) rectangle ({x0 + u1:.2f},{y0 + v1:.2f});")
        t.append(rf"\node[text=otInk, font=\fontsize{{10}}{{12}}\selectfont] at ({x0 + (u0 + u1) / 2:.2f},{y0 + (v0 + v1) / 2:.2f}) {{${lab}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "identites-remarquables-trois-figures-aires-a-b-c": ex1_enonce(),
    "identite-remarquable-carre-2x-plus-5-quatre-morceaux": ex1_q1(),
    "tableau-pour-developper-5x-moins-3-au-carre": ex1_q2(),
    "tableau-4x-plus-3-fois-4x-moins-3-termes-opposes": ex1_q3(),
    "calcul-mental-98-au-carre-et-103-fois-97": ex1_q4(),
    "identite-remarquable-16-pieces-carres-et-rectangles-puzzle": ex2_enonce(),
    "factoriser-avec-un-facteur-commun-3x-moins-2": ex2_q1(),
    "identite-remarquable-9x2-plus-6x-plus-1-egal-3x-plus-1-au-carre": ex2_q2(),
    "difference-de-deux-carres-3x-plus-2-et-x-moins-1-decoupage": ex2_q3(),
    "factoriser-4x2-moins-9-plus-2x-plus-3-fois-x-plus-2": ex2_q4(),
    "methode-resoudre-une-equation-en-factorisant-produit-nul": ex3_enonce(),
    "courbe-equation-produit-nul-4x-plus-7-fois-3-moins-x": ex3_q1(),
    "parabole-y-egal-x-carre-et-droites-y-egal-12-et-y-egal-moins-3": ex3_q2(),
    "deux-courbes-x-plus-1-fois-3x-moins-2-et-x-plus-1-fois-x-plus-4": ex3_q3(),
    "deux-paraboles-x-plus-3-au-carre-et-2x-moins-1-au-carre": ex3_q4(),
    "segment-ab-de-10-cm-carres-amnp-et-mbqr": ex4_enonce(),
    "aires-x-carre-et-10-moins-x-au-carre-des-deux-carres": ex4_q1(),
    "developper-2-fois-x-moins-5-au-carre-plus-50": ex4_q2(),
    "m-au-milieu-de-ab-deux-carres-de-25-cm2-somme-minimale-50": ex4_q3(),
    "courbe-de-s-et-droite-y-egal-58-solutions-3-et-7": ex4_q4a(),
    "deux-positions-de-m-am-3-cm-et-am-7-cm": ex4_q4b(),
    "carte-exercices-identites-remarquables-seconde": carte(),
}
