# -*- coding: utf-8 -*-
"""Figures de la notion « Polynômes et fractions rationnelles » (MPSI / MP2I).

Style des livres OptiTAB : objets en bleu marine, éléments de réponse en vert
(otGreenDark), objets secondaires ou mises en garde en orange.
Toutes les valeurs (racines, courbes, divisions, tableaux) sont calculées en
Python ci-dessous ; verif_467.py importe ce fichier et les recontrôle.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Largeur visée ≤ 6,6 cm (≈ 650 px à 240 ppp) : affichage en taille réelle sur téléphone.
"""
import cmath
import math
from fractions import Fraction as Fr

import numpy as np

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otNavyTint}{otNavy!6}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otGreenTint}{otGreen!16}
\colorlet{otOrangeSoft}{otOrange!26}
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  guideV/.style={otGreenDark,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  guideF/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  guideO/.style={otOrange!85!black,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  asy/.style={otRed!85,line width=0.75pt,dash pattern=on 4pt off 2.5pt},
  flN/.style={otNavy,line width=0.8pt,-{Stealth[length=2.3mm]},shorten <=2pt,shorten >=2pt},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.3mm]},shorten <=1pt,shorten >=1pt},
  flM/.style={otMuted,line width=0.6pt,-{Stealth[length=1.8mm]},shorten <=2pt,shorten >=2pt},
  cel/.style={draw=otRule,line width=0.5pt,minimum width=9mm,minimum height=6.2mm,inner sep=1pt},
}
"""

V = "otGreenDark"
N = "otNavy"
O = "otOrange!85!black"
M = "otMuted"

FIGURES = {}
TOLERE = {}


def _n(v):
    return f"{v:.3f}"


def tikz(lignes, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(l for l in lignes if l) + "\n\\end{tikzpicture}"


class Repere:
    """Repère : abscisse x ↦ (x - x0)·sx cm, ordonnée y ↦ (y - y0)·sy cm."""

    def __init__(self, sx, sy, xmin, xmax, ymin, ymax, x0=0.0, y0=0.0):
        self.sx, self.sy = sx, sy
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.x0, self.y0 = x0, y0

    def X(self, x):
        return (x - self.x0) * self.sx

    def Y(self, y):
        return (y - self.y0) * self.sy

    def P(self, x, y):
        return f"({_n(self.X(x))},{_n(self.Y(y))})"

    def axes(self, xlab=r"$x$", ylab=r"$y$"):
        l = [rf"\draw[axe] {self.P(self.xmin, self.y0)} -- {self.P(self.xmax, self.y0)};",
             rf"\draw[axe] {self.P(self.x0, self.ymin)} -- {self.P(self.x0, self.ymax)};"]
        if xlab:
            l.append(rf"\node[text=otMuted,anchor=west,inner sep=1.5pt] at {self.P(self.xmax, self.y0)} {{{xlab}}};")
        if ylab:
            l.append(rf"\node[text=otMuted,anchor=south,inner sep=1.5pt] at {self.P(self.x0, self.ymax)} {{{ylab}}};")
        return l

    def gx(self, x, lab, cote="c", coul="otMuted", trait=True):
        l = []
        if trait:
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(self.X(x))},{_n(self.Y(self.y0) - 0.06)}) -- ({_n(self.X(x))},{_n(self.Y(self.y0) + 0.06)});")
        anc = {"c": "north", "h": "south", "g": "north east", "d": "north west", "hg": "south east", "hd": "south west"}[cote]
        dy = 0.1 if cote in ("h", "hg", "hd") else -0.1
        l.append(rf"\node[grad,text={coul},anchor={anc},inner sep=1pt] at ({_n(self.X(x))},{_n(self.Y(self.y0) + dy)}) {{{lab}}};")
        return l

    def gy(self, y, lab, coul="otMuted", trait=True, cote="g"):
        l = []
        if trait:
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(self.X(self.x0) - 0.06)},{_n(self.Y(y))}) -- ({_n(self.X(self.x0) + 0.06)},{_n(self.Y(y))});")
        if cote == "g":
            l.append(rf"\node[grad,text={coul},anchor=east,inner sep=1pt] at ({_n(self.X(self.x0) - 0.1)},{_n(self.Y(y))}) {{{lab}}};")
        else:
            l.append(rf"\node[grad,text={coul},anchor=west,inner sep=1pt] at ({_n(self.X(self.x0) + 0.1)},{_n(self.Y(y))}) {{{lab}}};")
        return l

    def point(self, x, y, coul="otNavy", r=1.9):
        return rf"\fill[{coul}] {self.P(x, y)} circle ({r}pt);"

    def courbe(self, f, a, b, style="otNavy,line width=1.2pt", n=200, ymin=None, ymax=None):
        """Courbe de f sur [a, b], coupée hors de [ymin, ymax] (morceaux séparés)."""
        ymin = self.ymin if ymin is None else ymin
        ymax = self.ymax if ymax is None else ymax
        morceaux, cour = [], []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            y = f(x)
            if ymin <= y <= ymax:
                cour.append(self.P(x, y))
            else:
                if len(cour) > 1:
                    morceaux.append(cour)
                cour = []
        if len(cour) > 1:
            morceaux.append(cour)
        return "\n".join(rf"\draw[{style}] plot coordinates {{{' '.join(m)}}};" for m in morceaux)

    def hline(self, y, a, b, style):
        return rf"\draw[{style}] {self.P(a, y)} -- {self.P(b, y)};"

    def vline(self, x, a, b, style):
        return rf"\draw[{style}] {self.P(x, a)} -- {self.P(x, b)};"


def note(x, y, texte, style="noteF", anc="north"):
    return rf"\node[{style},anchor={anc}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def lab(x, y, texte, anc="north", coul="otInk", inner=1.2):
    return rf"\node[anchor={anc},inner sep={inner}pt,text={coul}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def legende(x, y, items, dy=0.42, trait=False):
    """Légende en colonne : items = [(style, texte)] ; pastille (ou trait) puis texte."""
    l = []
    for k, (st, txt) in enumerate(items):
        yy = y - k * dy
        if trait:
            l.append(rf"\draw[{st}] ({_n(x - 0.1)},{_n(yy)}) -- ({_n(x + 0.35)},{_n(yy)});")
            l.append(rf"\node[noteF,anchor=west,text=otInk] at ({_n(x + 0.45)},{_n(yy)}) {{{txt}}};")
        else:
            l.append(rf"\fill[{st}] ({_n(x)},{_n(yy)}) circle (2pt);")
            l.append(rf"\node[noteF,anchor=west,text=otInk] at ({_n(x + 0.12)},{_n(yy)}) {{{txt}}};")
    return l


# ======================================================================
# Données mathématiques (reprises par verif_467.py)
# ======================================================================
def peval(coeffs, x):
    """Évaluation d'un polynôme donné par ses coefficients [a_n, ..., a_0]."""
    r = 0
    for c in coeffs:
        r = r * x + c
    return r


def horner(coeffs, c):
    b = [coeffs[0]]
    for a in coeffs[1:]:
        b.append(c * b[-1] + a)
    return b


def division(A, B):
    """Division euclidienne posée : A, B listes de Fractions [a_n, ..., a_0].
    Renvoie (Q, R, etapes) ; etapes = [(terme_quotient (coef, degré), oppose_du_produit, reste_partiel)],
    chaque polynôme étant un dictionnaire {degré: coefficient}."""
    da, db = len(A) - 1, len(B) - 1
    reste = {da - i: Fr(c) for i, c in enumerate(A)}
    Bd = {db - i: Fr(c) for i, c in enumerate(B)}
    Q = {}
    etapes = []
    while True:
        reste = {k: v for k, v in reste.items() if v != 0}
        if not reste or max(reste) < db:
            break
        d = max(reste)
        q = reste[d] / Bd[db]
        Q[d - db] = q
        oppose = {k + d - db: -q * v for k, v in Bd.items() if v != 0}
        nouv = dict(reste)
        for k, v in oppose.items():
            nouv[k] = nouv.get(k, 0) + v
        # reste partiel : on garde les termes jusqu'au degré d - 1 (les termes descendus compris)
        nouv = {k: v for k, v in nouv.items() if v != 0}
        etapes.append(((q, d - db), oppose, nouv))
        reste = nouv
    return Q, reste, etapes


DIV_COURS = division([1, 3, 0, -1, 2], [1, 1, -1])
DIV_EX2 = division([4, 2, 1, -1, 3], [2, -1, 1])
HORNER_COURS = ([3, -7, 2, 5], 2)
HORNER_EX2 = ([1, -2, -3, 4, 5], 3)


def horner_repete(coeffs, a):
    """Lignes successives du schéma de Horner répété (coefficients en puissances de X - a)."""
    lignes = []
    c = list(coeffs)
    while c:
        b = horner(c, a)
        lignes.append(b)
        c = b[:-1]
    return lignes


TAYLOR_EX2 = horner_repete(*HORNER_EX2)          # restes : 17, 40, 33, 10, 1


def P_mult(x):
    """Polynôme de la figure des multiplicités : racines -2,5 (double), -0,5 (simple), 2,5 (triple)."""
    return (x + 2.5) ** 2 * (x + 0.5) * (x - 2.5) ** 3 / 70


def P_reel(x):
    return x ** 3 - 4 * x + 1


RACINES_REEL = sorted(np.roots([1, 0, -4, 1]).real)
COEF_CAUCHY = [1, -2, 0, 0, 1, -3]                # X^5 - 2X^4 + X - 3
RACINES_CAUCHY = np.roots(COEF_CAUCHY)


def lagrange_L(xs, i, x):
    p = 1.0
    for j, xj in enumerate(xs):
        if j != i:
            p *= (x - xj) / (xs[i] - xj)
    return p


def lagrange_P(xs, ys, x):
    return sum(ys[i] * lagrange_L(xs, i, x) for i in range(len(xs)))


LAG_COURS = ([-1, 1, 2], [4, 0, 1])


def runge(x):
    return 1 / (1 + x * x)


def noeuds_runge(n):
    return [-5 + 10 * k / (n - 1) for k in range(n)]


def F_cours(x):
    return x ** 3 / (x * x - 1)


def F_ex8(x):
    return (x ** 4 + 1) / (x ** 3 - x)


RACINES_EX3 = np.roots([1, 0, -1, -1])           # X^3 - X - 1
P_EX5 = lambda x: (x ** 3 - 3 * x) / 2
P_EX7 = lambda x: (x - 1) ** 2 * (x + 1)
P_EX7_PUISS = lambda x: (x ** 3 + 5 * x + 6) / 6   # interpole 2^k en 0, 1, 2, 3
COEF_EX9 = [1, 2, 3, 4, 6]                         # X^4 + 2X^3 + 3X^2 + 4X + 6
RACINES_EX9 = np.roots(COEF_EX9)
A_STAR = math.sqrt(3) / 2


def omega(a, x):
    return x * (x * x - a * a)


def erreur_sin(a, x):
    return math.sin(x) - math.sin(a) / a * x


RACINES_EX11 = [((2 + math.sqrt(2)) / 3, (2 - math.sqrt(2)) / 3), ((2 - math.sqrt(2)) / 3, (2 + math.sqrt(2)) / 3)]


def P_ex11_reel(x):
    return (x + 2) * (x + 0.5) ** 2 * (x - 1.5)


RACINES_DERIVEE_EX11 = sorted(np.roots(np.polyder(np.poly([-2, -0.5, -0.5, 1.5]))).real)


def f3(x):
    """Dérivée troisième de 1/(1 + x^2)."""
    return -24 * x * (x * x - 1) / (1 + x * x) ** 4


# ======================================================================
# COURS
# ======================================================================
def _fil():
    base = r"line width=0.7pt,rounded corners=3pt,align=center,inner sep=2.2pt,minimum height=9mm,font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,execute at begin node={\hyphenpenalty=10000}"
    stG = "draw=otNavy,fill=otNavyTint,text width=24mm," + base
    stD = "draw=otNavy,fill=otNavyTint,text width=29mm," + base
    vert = lambda s: s.replace("draw=otNavy", "draw=otGreenDark").replace("fill=otNavyTint", "fill=otGreenTint")
    xg, xd, dy = 0, 3.25, 1.62
    boites = [
        ("A", xg, 0, r"Degré", stG),
        ("B", xg, -dy, r"Division\\euclidienne", vert(stG)),
        ("C", xg, -2 * dy, r"Racines :\\$X - a$ divise $P$", stG),
        ("D", xg, -3 * dy, r"Multiplicités,\\Taylor, Viète", stG),
        ("E", xg, -4 * dy, r"Interpolation\\de Lagrange", stG),
        ("F", xd, -dy, r"Arithmétique :\\Euclide, Bézout,\\Gauss", stD),
        ("G", xd, -2 * dy, r"Théorème de\\d’Alembert-Gauss :\\factorisation", vert(stD)),
        ("H", xd, -3 * dy, r"Fractions\\rationnelles :\\éléments simples", vert(stD)),
        ("J", xd, -4 * dy, r"Primitives,\\dérivées $k$-ièmes", stD),
    ]
    l = [rf"\node[{s}] ({nom}) at ({x},{y}) {{{t}}};" for nom, x, y, t, s in boites]
    for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("B", "F"), ("C", "G"), ("F", "G"), ("G", "H"), ("H", "J")]:
        l.append(rf"\draw[flN] ({a}) -- ({b});")
    l.append(note((xg + xd) / 2, -4 * dy - 0.62, r"en vert : les trois théorèmes clés"))
    return tikz(l)


FIGURES["c_fil"] = _fil()


def _terme(c, k, premier):
    """Terme c·X^k en LaTeX, avec son signe (pas de « + » en tête de ligne)."""
    c = Fr(c)
    s = "-" if c < 0 else ("" if premier else "+")
    a = abs(c)
    if a.denominator == 1:
        num = "" if (a == 1 and k > 0) else str(a.numerator)
    else:
        num = rf"\tfrac{{{a.numerator}}}{{{a.denominator}}}"
    var = "" if k == 0 else ("X" if k == 1 else f"X^{{{k}}}")
    return f"{s}{num}{var}"


def _largeur_terme(c, k):
    """Largeur approximative (cm) d'un terme sans signe c·X^k."""
    a = abs(Fr(c))
    if a.denominator != 1:
        w = 0.24
    elif a == 1 and k > 0:
        w = 0.0
    else:
        w = 0.19 * len(str(a.numerator))
    if k >= 1:
        w += 0.3
    if k >= 2:
        w += 0.15
    return w


def _colonnes(polys, deg_max):
    """Abscisses du bord gauche de chaque colonne (degré deg_max à 0), d'après les termes présents."""
    xs, x = {}, 0.0
    for k in range(deg_max, -1, -1):
        xs[k] = x
        larg = max([_largeur_terme(p[k], k) for p in polys if p.get(k, 0) != 0] + [0.2])
        x += 0.22 + larg + 0.09
    return xs, x


def _ligne_poly(d, x_de, y, coul, w, deg_max):
    """Place les termes d'un polynôme {degré: coef} en colonnes (une colonne par degré) :
    le signe au bord gauche de la colonne, le terme (sans signe) aligné à sa droite.
    w : dictionnaire {degré: abscisse du bord gauche} (ou largeur constante)."""
    l = []
    premier = True
    for k in sorted(d, reverse=True):
        if d[k] == 0:
            continue
        x = x_de + (w[k] if isinstance(w, dict) else (deg_max - k) * w)
        c = Fr(d[k])
        if c < 0 or not premier:
            s = "-" if c < 0 else "+"
            l.append(rf"\node[text={coul},inner sep=0.5pt,anchor=base] at ({_n(x + 0.09)},{_n(y)}) {{${s}$}};")
        l.append(rf"\node[text={coul},inner sep=0.5pt,anchor=base west] at ({_n(x + 0.22)},{_n(y)}) {{${_terme(abs(c), k, True)}$}};")
        premier = False
    return l


def _division_posee(A, B, res, w=0.84, dy=0.6, droite=None):
    Q, R, etapes = res
    da, db = len(A) - 1, len(B) - 1
    l = []
    y = 0.0
    Ad = {da - i: Fr(c) for i, c in enumerate(A)}
    polys = [Ad] + [e[1] for e in etapes] + [e[2] for e in etapes]
    w, xfin = _colonnes(polys, da)
    xb = xfin + 0.15 if droite is None else droite
    l += _ligne_poly(Ad, 0, y, "otNavy", w, da)
    for (q, dq), opp, reste in etapes:
        y -= dy
        l += _ligne_poly(opp, 0, y, O, w, da)
        dmax = max(opp)
        x1 = w[dmax]
        l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(x1)},{_n(y - 0.29)}) -- ({_n(xb - 0.25)},{_n(y - 0.29)});")
        y -= dy
        coul = V if reste is R or (not reste) or max(reste) < db else "otNavy"
        l += _ligne_poly(reste if reste else {0: Fr(0)}, 0, y, coul, w, da)
    l.append(rf"\draw[otInk,line width=0.7pt] ({_n(xb - 0.12)},0.36) -- ({_n(xb - 0.12)},{_n(y - 0.12)});")
    l.append(rf"\draw[otInk,line width=0.7pt] ({_n(xb - 0.12)},-0.2) -- ({_n(xb + 2.0)},-0.2);")
    premier = True
    termes_b = []
    for i, c in enumerate(B):
        if c != 0:
            termes_b.append(_terme(c, db - i, premier))
            premier = False
    l.append(rf"\node[text=otNavy,anchor=base west,inner sep=0.5pt] at ({_n(xb)},0) {{${' '.join(termes_b)}$}};")
    premier = True
    termes_q = []
    for k in sorted(Q, reverse=True):
        termes_q.append(_terme(Q[k], k, premier))
        premier = False
    l.append(rf"\node[text=otGreenDark,anchor=base west,inner sep=0.5pt] at ({_n(xb)},{_n(-dy)}) {{${' '.join(termes_q)}$}};")
    return l, y


def _c_division():
    l, y = _division_posee([1, 3, 0, -1, 2], [1, 1, -1], DIV_COURS)
    l.append(note(2.9, y - 0.42, r"en orange : ce que l’on retranche,\\changé de signe ; en vert : $Q$ et $R$"))
    return tikz(l)


FIGURES["c_division"] = _c_division()


def _horner_schema(coeffs, c, mode="corrige", noms=True):
    """Schéma de Horner : ligne des coefficients, ligne des produits, ligne des b_k."""
    n = len(coeffs) - 1
    b = horner(coeffs, c)
    w, h = 0.98, 0.62
    x0 = 0.75
    l = []
    # étiquettes de ligne
    l.append(rf"\node[noteF,anchor=east] at ({_n(x0 - 0.12)},0) {{$a_k$}};")
    l.append(rf"\node[noteF,anchor=east] at ({_n(x0 - 0.12)},{_n(-h)}) {{$\times {c}$}};")
    l.append(rf"\node[noteF,anchor=east] at ({_n(x0 - 0.12)},{_n(-2 * h - 0.12)}) {{$b_k$}};")
    l.append(rf"\draw[otInk,line width=0.6pt] ({_n(x0)},{_n(-1.5 * h)}) -- ({_n(x0 + (n + 1) * w)},{_n(-1.5 * h)});")
    for k in range(n + 1):
        x = x0 + (k + 0.5) * w
        l.append(rf"\node[text=otNavy] at ({_n(x)},0) {{${coeffs[k]}$}};")
        if mode == "corrige":
            if k > 0:
                l.append(rf"\node[text=otMuted] at ({_n(x)},{_n(-h)}) {{${c * b[k - 1]}$}};")
            last = k == n
            coul = "otGreenDark" if last else "otInk"
            l.append(rf"\node[text={coul}] (b{k}) at ({_n(x)},{_n(-2 * h - 0.12)}) {{${b[k]}$}};")
            if k < n:
                l.append(rf"\draw[flM] ({_n(x + 0.18)},{_n(-2 * h + 0.08)}) -- ({_n(x + w - 0.3)},{_n(-h - 0.14)});")
        else:
            if k > 0:
                l.append(rf"\draw[otMuted,line width=0.5pt,dash pattern=on 1.6pt off 1.4pt,rounded corners=1.5pt] ({_n(x - 0.34)},{_n(-h - 0.2)}) rectangle ({_n(x + 0.34)},{_n(-h + 0.2)});")
            l.append(rf"\draw[otMuted,line width=0.5pt,dash pattern=on 1.6pt off 1.4pt,rounded corners=1.5pt] ({_n(x - 0.34)},{_n(-2 * h - 0.32)}) rectangle ({_n(x + 0.34)},{_n(-2 * h + 0.08)});")
    xl = x0 + (n + 0.5) * w
    if mode == "corrige":
        l.append(rf"\draw[otGreenDark,line width=0.9pt,rounded corners=2pt] ({_n(xl - 0.38)},{_n(-2 * h - 0.34)}) rectangle ({_n(xl + 0.38)},{_n(-2 * h + 0.1)});")
        if noms:
            l.append(rf"\node[noteV,anchor=north] at ({_n(xl)},{_n(-2 * h - 0.4)}) {{$P({c})$}};")
            l.append(rf"\draw[otGreenDark,line width=0.6pt,decorate,decoration={{brace,mirror,amplitude=3pt}}] ({_n(x0 + 0.15)},{_n(-2 * h - 0.4)}) -- ({_n(x0 + n * w - 0.15)},{_n(-2 * h - 0.4)});")
            l.append(rf"\node[noteV,anchor=north] at ({_n(x0 + n * w / 2)},{_n(-2 * h - 0.52)}) {{quotient}};")
    return l


def _c_horner():
    l = _horner_schema(*HORNER_COURS)
    l.append(note(2.55, -2.4, r"$b_k = 2 \times b_{k+1} + a_k$ ;\\$P = (X - 2)(3X^2 - X) + 5$"))
    return tikz(l)


FIGURES["c_horner"] = _c_horner()


def _c_multiplicite():
    R = Repere(0.85, 1.35, -3.05, 3.15, -1.15, 1.3)
    l = R.axes(r"$x$", "")
    l.append(R.courbe(P_mult, -2.95, 2.97, "otNavy,line width=1.3pt", 400))
    ybas = R.Y(-1.15) - 0.15
    for x, t in ((-2.5, r"double :\\touche l’axe"), (-0.5, r"simple :\\traverse"), (2.5, r"triple :\\traverse à plat")):
        l.append(R.vline(x, 0, -1.15, "guideV"))
        l.append(R.point(x, 0, V, 2.4))
        l.append(note(R.X(x), ybas, t, "noteV", "north"))
    return tikz(l)


FIGURES["c_multiplicite"] = _c_multiplicite()


def _c_reelles():
    R = Repere(1.12, 0.42, -2.65, 2.55, -4.3, 5.2)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(P_reel, -2.45, 2.32, "otNavy,line width=1.3pt", 300))
    xc = 2 / math.sqrt(3)
    for x in (-xc, xc):
        l.append(R.vline(x, 0, P_reel(x), "guideO"))
        l.append(rf"\draw[{O},line width=1pt] ({_n(R.X(x))},{_n(-0.09)}) -- ({_n(R.X(x))},{_n(0.09)});")
    for x, y in ((-2, 1), (0, 1), (1, -2), (2, 1)):
        l.append(R.point(x, y, "otNavy", 1.9))
    for r in RACINES_REEL:
        l.append(R.point(r, 0, V, 2.4))
    l += R.gx(-2, r"$-2$", "d")
    l += R.gx(1, r"$1$", "c")
    l += R.gx(2, r"$2$", "d")
    l += R.gy(4, r"$4$")
    l += R.gy(-2, r"$-2$", trait=True, cote="d")
    l += legende(R.X(-2.5), R.Y(-4.3) - 0.45, [(V, r"racines de $P = X^3 - 4X + 1$"), (O, r"racines de $P' = 3X^2 - 4$")])
    return tikz(l)


FIGURES["c_reelles"] = _c_reelles()


def _c_cauchy():
    u = 0.66
    l = [rf"\fill[otNavy!7] (0,0) circle ({_n(4 * u)});",
         rf"\draw[otNavy,line width=0.8pt] (0,0) circle ({_n(4 * u)});",
         rf"\draw[axe] ({_n(-4.55 * u)},0) -- ({_n(4.85 * u)},0);",
         rf"\draw[axe] (0,{_n(-4.55 * u)}) -- (0,{_n(4.6 * u)});"]
    a = math.radians(128)
    l.append(rf"\draw[otNavy,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({_n(4 * u * math.cos(a))},{_n(4 * u * math.sin(a))});")
    l.append(lab(2.25 * u * math.cos(a) - 0.05, 2.25 * u * math.sin(a) + 0.08, r"$4$", "south west", "otNavy"))
    for z in RACINES_CAUCHY:
        l.append(rf"\fill[otGreenDark] ({_n(z.real * u)},{_n(z.imag * u)}) circle (2.4pt);")
    l.append(lab(4.85 * u, -0.06, r"$\mathrm{Re}$", "north east", "otMuted"))
    l.append(lab(0.08, 4.6 * u, r"$\mathrm{Im}$", "north west", "otMuted"))
    l.append(note(0, -4.75 * u, r"en vert : les racines de $X^5 - 2X^4 + X - 3$,\\toutes dans le disque de rayon $1 + M = 4$"))
    return tikz(l)


FIGURES["c_cauchy"] = _c_cauchy()


def _tableau_euclide(lignes, mode, w=(0.45, 1.45, 1.05, 1.45, 2.0), ligne_verte=None, vides=()):
    """lignes : [(i, R, Q, U, V)] en LaTeX ; mode 'cours' / 'enonce' / 'corrige'."""
    hd = [r"$i$", r"$R_i$", r"$Q_i$", r"$U_i$", r"$V_i$"]
    xs = [0]
    for x in w:
        xs.append(xs[-1] + x)
    h = 0.6
    l = []
    nl = len(lignes)
    if ligne_verte is not None:
        y = -(ligne_verte + 1) * h
        l.append(rf"\fill[otGreenTint] (0,{_n(y + h / 2)}) rectangle ({_n(xs[-1])},{_n(y - h / 2)});")
    l.append(rf"\fill[otNavyTint] (0,{_n(h / 2)}) rectangle ({_n(xs[-1])},{_n(-h / 2)});")
    for j, t in enumerate(hd):
        l.append(rf"\node[text=otNavy] at ({_n((xs[j] + xs[j + 1]) / 2)},0) {{{t}}};")
    for i, row in enumerate(lignes):
        y = -(i + 1) * h
        for j, t in enumerate(row):
            if t is None:
                continue
            vide = (i, j) in vides
            cx = (xs[j] + xs[j + 1]) / 2
            if vide:
                l.append(rf"\draw[otMuted,line width=0.5pt,dash pattern=on 1.6pt off 1.4pt,rounded corners=1.5pt] ({_n(xs[j] + 0.1)},{_n(y - 0.21)}) rectangle ({_n(xs[j + 1] - 0.1)},{_n(y + 0.21)});")
                continue
            coul = "otInk"
            if mode == "corrige" and ligne_verte is not None and i == ligne_verte and j >= 1:
                coul = "otGreenDark"
            if mode != "enonce" and j in (3, 4) and i >= 2 and coul == "otInk" and mode == "corrige":
                coul = "otGreenDark" if i == ligne_verte else "otInk"
            l.append(rf"\node[text={coul}] at ({_n(cx)},{_n(y)}) {{{t}}};")
    yb = -(nl + 0.5) * h
    for x in xs[1:-1]:
        l.append(rf"\draw[otRule,line width=0.5pt] ({_n(x)},{_n(h / 2)}) -- ({_n(x)},{_n(yb)});")
    for i in range(nl + 1):
        y = -(i + 0.5) * h
        l.append(rf"\draw[otRule,line width=0.5pt] (0,{_n(y)}) -- ({_n(xs[-1])},{_n(y)});")
    l.append(rf"\draw[otNavy,line width=0.7pt] (0,{_n(h / 2)}) -- ({_n(xs[-1])},{_n(h / 2)});")
    l.append(rf"\draw[otNavy,line width=0.7pt] (0,{_n(yb)}) -- ({_n(xs[-1])},{_n(yb)});")
    return l, yb, xs[-1]


EUCLIDE_COURS = [
    ("$0$", "$A$", None, "$1$", "$0$"),
    ("$1$", "$B$", "$X - 1$", "$0$", "$1$"),
    ("$2$", "$X^2 - 1$", "$X$", "$1$", "$1 - X$"),
    ("$3$", "$X - 1$", "$X + 1$", "$-X$", "$X^2 - X + 1$"),
    ("$4$", "$0$", None, "$X^2 + X + 1$", "$-X^3 - X$"),
]


def _c_euclide_etendu():
    l, yb, w = _tableau_euclide(EUCLIDE_COURS, "corrige", w=(0.38, 1.15, 1.05, 1.86, 1.75), ligne_verte=3)
    l.append(note(w / 2, yb - 0.12, r"$L_{i+1} = L_{i-1} - Q_i L_i$ ; la ligne $3$ donne\\$-XA + (X^2 - X + 1)B = X - 1$"))
    return tikz(l)


FIGURES["c_euclide_etendu"] = _c_euclide_etendu()


def _cercle_racines(racines, R, paires, notes, couleurs=None, labels=None):
    """Racines sur le cercle unité ; paires conjuguées reliées par un segment vert pointillé."""
    l = [rf"\draw[axe] ({_n(-R - 0.55)},0) -- ({_n(R + 0.6)},0);",
         rf"\draw[axe] (0,{_n(-R - 0.45)}) -- (0,{_n(R + 0.5)});",
         rf"\draw[otMuted,line width=0.6pt] (0,0) circle ({_n(R)});"]
    for z1, z2 in paires:
        l.append(rf"\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] ({_n(R * z1.real)},{_n(R * z1.imag)}) -- ({_n(R * z2.real)},{_n(R * z2.imag)});")
    for k, z in enumerate(racines):
        coul = (couleurs or {}).get(k, "otGreenDark")
        l.append(rf"\fill[{coul}] ({_n(R * z.real)},{_n(R * z.imag)}) circle (2.6pt);")
    for (x, y, t, anc, coul) in (labels or []):
        l.append(lab(x, y, t, anc, coul))
    return l


def _c_x4():
    R = 1.75
    rac = [cmath.exp(1j * math.pi * (2 * k + 1) / 4) for k in range(4)]
    l = _cercle_racines(rac, R, [(rac[0], rac[3]), (rac[1], rac[2])], None)
    c = R / math.sqrt(2)
    l.append(lab(c + 0.1, c + 0.05, r"$\mathrm{e}^{\mathrm{i}\pi/4}$", "south west", "otGreenDark"))
    l.append(lab(-c - 0.1, c + 0.05, r"$\mathrm{e}^{3\mathrm{i}\pi/4}$", "south east", "otGreenDark"))
    l.append(lab(-c - 0.1, -c - 0.05, r"$\mathrm{e}^{-3\mathrm{i}\pi/4}$", "north east", "otGreenDark"))
    l.append(lab(c + 0.1, -c - 0.05, r"$\mathrm{e}^{-\mathrm{i}\pi/4}$", "north west", "otGreenDark"))
    l.append(note(0, -R - 0.65, r"paire de droite : $X^2 - \sqrt{2}X + 1$\\paire de gauche : $X^2 + \sqrt{2}X + 1$", "noteV"))
    return tikz(l)


FIGURES["c_x4"] = _c_x4()


def _c_x6():
    R = 1.75
    rac = [cmath.exp(2j * math.pi * k / 6) for k in range(6)]
    l = _cercle_racines(rac, R, [(rac[1], rac[5]), (rac[2], rac[4])], None, couleurs={0: O, 3: O})
    l.append(lab(R + 0.08, 0.08, r"$1$", "south west", O))
    l.append(lab(-R - 0.08, 0.08, r"$-1$", "south east", O))
    l.append(lab(R * 0.5 + 0.12, R * 0.866 + 0.04, r"$\omega_1$", "south west", "otGreenDark"))
    l.append(lab(R * 0.5 + 0.12, -R * 0.866 - 0.04, r"$\omega_5$", "north west", "otGreenDark"))
    l.append(lab(-R * 0.5 - 0.12, R * 0.866 + 0.04, r"$\omega_2$", "south east", "otGreenDark"))
    l.append(lab(-R * 0.5 - 0.12, -R * 0.866 - 0.04, r"$\omega_4$", "north east", "otGreenDark"))
    l.append(note(0, -R - 0.6, r"en orange : les racines réelles $\pm 1$ ;\\$\omega_1$ et $\omega_5$ : $X^2 - X + 1$ ;\\$\omega_2$ et $\omega_4$ : $X^2 + X + 1$", "noteF"))
    return tikz(l)


FIGURES["c_x6"] = _c_x6()


def _c_lagrange_base():
    xs = LAG_COURS[0]
    R = Repere(1.3, 1.35, -1.75, 2.75, -1.0, 1.85)
    l = R.axes(r"$x$", "")
    l.append(R.hline(1, -1.6, 2.6, "guideF"))
    for x in xs:
        l.append(R.vline(x, 1, -1.0, "guideF"))
    styles = ["otNavy,line width=1.2pt", "otGreenDark,line width=1.2pt", O + ",line width=1.2pt"]
    for i in range(3):
        l.append(R.courbe(lambda x, i=i: lagrange_L(xs, i, x), -1.55, 2.5, styles[i], 200, -0.98, 1.8))
    for i, x in enumerate(xs):
        coul = ["otNavy", "otGreenDark", O][i]
        l.append(R.point(x, 1, coul, 2.3))
        for j, x2 in enumerate(xs):
            if j != i:
                l.append(R.point(x2, 0, coul, 1.6))
    for x, t in zip(xs, (r"$x_1$", r"$x_2$", r"$x_3$")):
        l.append(lab(R.X(x), R.Y(-1.0) - 0.05, t, "north", "otInk"))
    l.append(lab(R.X(-1.6) - 0.05, R.Y(1), r"$1$", "east", "otMuted"))
    l += legende(R.X(-1.6), R.Y(-1.0) - 0.8, [("otNavy,line width=1.2pt", r"$L_1$ : vaut $1$ en $x_1 = -1$"), ("otGreenDark,line width=1.2pt", r"$L_2$ : vaut $1$ en $x_2 = 1$"), (O + ",line width=1.2pt", r"$L_3$ : vaut $1$ en $x_3 = 2$")], trait=True)
    l.append(note(R.X(0.5), R.Y(-1.0) - 2.15, r"chacun s’annule aux deux autres points"))
    return tikz(l)


FIGURES["c_lagrange_base"] = _c_lagrange_base()


def _c_lagrange():
    xs, ys = LAG_COURS
    R = Repere(1.3, 0.62, -1.75, 3.0, -0.6, 5.6)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: (x - 1) ** 2, -1.32, 2.95, "otNavy,line width=1.3pt", 200))
    for x, y in zip(xs, ys):
        if y:
            l.append(R.vline(x, 0, y, "guideF"))
            l.append(R.hline(y, 0, x, "guideF"))
        l.append(R.point(x, y, V, 2.6))
    l += R.gx(-1, r"$-1$", "c")
    l += R.gx(1, r"$1$", "c")
    l += R.gx(2, r"$2$", "c")
    l += R.gy(4, r"$4$", cote="d")
    l += R.gy(1, r"$1$")
    l.append(lab(R.X(2.35), R.Y(3.0), r"$y = (x - 1)^2$", "east", "otNavy"))
    l.append(note(R.X(0.6), R.Y(-0.6) - 0.15, r"l’unique polynôme de degré $\le 2$\\qui passe par les trois points verts"))
    return tikz(l)


FIGURES["c_lagrange"] = _c_lagrange()


def _c_runge():
    R = Repere(0.52, 1.85, -5.6, 5.8, -0.75, 2.15)
    l = R.axes(r"$x$", "")
    n7, n11 = noeuds_runge(7), noeuds_runge(11)
    P7 = lambda x: lagrange_P(n7, [runge(t) for t in n7], x)
    P11 = lambda x: lagrange_P(n11, [runge(t) for t in n11], x)
    l.append(R.courbe(P7, -5, 5, O + ",line width=1pt,dash pattern=on 4pt off 2pt", 400, -0.73, 2.1))
    l.append(R.courbe(P11, -5, 5, O + ",line width=1.2pt", 600, -0.73, 2.1))
    l.append(R.courbe(runge, -5.3, 5.3, "otNavy,line width=1.4pt", 300))
    for t in n11:
        l.append(R.point(t, runge(t), "otNavy", 1.8))
    for x in (-5, 5):
        l += R.gx(x, rf"${x}$", "c")
    l += legende(R.X(-5.5), R.Y(-0.75) - 0.5, [("otNavy,line width=1.4pt", r"$f(x) = 1/(1 + x^2)$"),(O + ",line width=1pt,dash pattern=on 4pt off 2pt", r"interpolation en $7$ points"), (O + ",line width=1.2pt", r"interpolation en $11$ points")], trait=True)
    return tikz(l)


FIGURES["c_runge"] = _c_runge()


def _c_rationnelle():
    R = Repere(0.82, 0.58, -3.4, 3.5, -4.6, 4.9)
    l = R.axes(r"$x$", r"$y$")
    for a in (-1, 1):
        l.append(R.vline(a, -4.5, 4.6, "asy"))
    l.append(R.courbe(lambda x: x, -3.3, 3.3, "asy"))
    for a, b in ((-3.3, -1.02), (-0.98, 0.98), (1.02, 3.3)):
        l.append(R.courbe(F_cours, a, b, "otNavy,line width=1.35pt", 300, -4.55, 4.75))
    l += R.gx(-1, r"$-1$", "g")
    l += R.gx(1, r"$1$", "d")
    l += R.gx(2, r"$2$", "c")
    l += R.gx(-2, r"$-2$", "c")
    l.append(lab(R.X(3.2), R.Y(3.0) - 0.1, r"$y = x$", "north west", "otRed!85"))
    l.append(lab(R.X(1) + 0.08, R.Y(-4.4), r"$x = 1$", "south west", "otRed!85"))
    l.append(lab(R.X(-1) - 0.08, R.Y(4.5), r"$x = -1$", "north east", "otRed!85"))
    l.append(note(0.2, R.Y(-4.6) - 0.15, r"$F(x) = x + x/(x^2 - 1)$ : pôles $\pm 1$,\\asymptote oblique $y = x$"))
    return tikz(l)


FIGURES["c_rationnelle"] = _c_rationnelle()


# ======================================================================
# EXERCICES
# ======================================================================
# --- nouveau-2
def _n2_horner(mode):
    l = _horner_schema(*HORNER_EX2, mode=mode)
    return tikz(l)


FIGURES["n2_horner"] = _n2_horner("enonce")
FIGURES["n2_horner_corrige"] = _n2_horner("corrige")


def _n2_division():
    l, y = _division_posee([4, 2, 1, -1, 3], [2, -1, 1], DIV_EX2, dy=0.66)
    l.append(note(3.0, y - 0.42, r"en orange : ce que l’on retranche,\\changé de signe ; en vert : $Q$ et $R$"))
    return tikz(l)


FIGURES["n2_division"] = _n2_division()


def _n2_taylor():
    lignes = TAYLOR_EX2
    coeffs = HORNER_EX2[0]
    w, h = 0.86, 0.58
    x0 = 1.45
    l = [rf"\node[noteF,anchor=east] at ({_n(x0 - 0.1)},0) {{coefficients}};"]
    for k, c in enumerate(coeffs):
        l.append(rf"\node[text=otNavy] at ({_n(x0 + (k + 0.5) * w)},0) {{${c}$}};")
    l.append(rf"\draw[otInk,line width=0.6pt] ({_n(x0)},{_n(-h / 2)}) -- ({_n(x0 + 5 * w)},{_n(-h / 2)});")
    for i, b in enumerate(lignes):
        y = -(i + 1) * h
        l.append(rf"\node[noteF,anchor=east] at ({_n(x0 - 0.1)},{_n(y)}) {{schéma {i + 1}}};")
        for k, v in enumerate(b):
            last = k == len(b) - 1
            x = x0 + (k + 0.5) * w
            if last:
                l.append(rf"\draw[otGreenDark,line width=0.8pt,rounded corners=2pt,fill=otGreenTint] ({_n(x - 0.36)},{_n(y - 0.22)}) rectangle ({_n(x + 0.36)},{_n(y + 0.22)});")
                l.append(rf"\node[text=otGreenDark] at ({_n(x)},{_n(y)}) {{${v}$}};")
            else:
                l.append(rf"\node[text=otInk] at ({_n(x)},{_n(y)}) {{${v}$}};")
    y = -(len(lignes) + 1) * h
    l.append(note(x0 + 1.6 * w, y - 0.05, r"en vert, les restes successifs :\\$17$, $40$, $33$, $10$, $1$, coefficients\\de $P$ en puissances de $X - 3$"))
    return tikz(l)


FIGURES["n2_taylor"] = _n2_taylor()


# --- nouveau-3
def _n3_racines():
    u = 1.75
    rac = sorted(RACINES_EX3, key=lambda z: (round(z.imag, 6)))
    reelle = [z for z in rac if abs(z.imag) < 1e-9][0]
    cplx = sorted([z for z in rac if abs(z.imag) > 1e-9], key=lambda z: -z.imag)
    pts = [reelle, cplx[0], cplx[1]]
    l = [rf"\draw[axe] ({_n(-1.15 * u)},0) -- ({_n(1.75 * u)},0);",
         rf"\draw[axe] (0,{_n(-0.85 * u)}) -- (0,{_n(0.9 * u)});"]
    l.append(rf"\fill[otGreenTint] ({_n(pts[0].real * u)},{_n(pts[0].imag * u)}) -- ({_n(pts[1].real * u)},{_n(pts[1].imag * u)}) -- ({_n(pts[2].real * u)},{_n(pts[2].imag * u)}) -- cycle;")
    l.append(rf"\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] ({_n(pts[0].real * u)},{_n(pts[0].imag * u)}) -- ({_n(pts[1].real * u)},{_n(pts[1].imag * u)}) -- ({_n(pts[2].real * u)},{_n(pts[2].imag * u)}) -- cycle;")
    for z in pts:
        l.append(rf"\fill[otNavy] ({_n(z.real * u)},{_n(z.imag * u)}) circle (2.5pt);")
    l.append(lab(pts[0].real * u + 0.05, 0.1, r"$a \approx 1{,}32$", "south west", "otNavy"))
    l.append(lab(pts[1].real * u - 0.08, pts[1].imag * u + 0.05, r"$b$", "south east", "otNavy"))
    l.append(lab(pts[2].real * u - 0.08, pts[2].imag * u - 0.05, r"$c = \overline{b}$", "north east", "otNavy"))
    l.append(rf"\fill[otGreenDark] (0,0) circle (2.2pt);")
    l.append(lab(-0.06, -0.08, r"$O$", "north east", "otGreenDark"))
    l.append(note(0.3 * u, -0.95 * u, r"$a + b + c = 0$ : le centre de\\gravité du triangle est l’origine", "noteV"))
    return tikz(l)


FIGURES["n3_racines"] = _n3_racines()


def gx_dec(R, x, lab, anc, dx=0.0, dy=-0.1, coul="otMuted"):
    """Graduation sur l'axe des abscisses, étiquette décalée à la main (cm) pour éviter les courbes."""
    return [rf"\draw[otMuted,line width=0.5pt] ({_n(R.X(x))},{_n(R.Y(R.y0) - 0.06)}) -- ({_n(R.X(x))},{_n(R.Y(R.y0) + 0.06)});",
            rf"\node[grad,text={coul},anchor={anc},inner sep=1pt] at ({_n(R.X(x) + dx)},{_n(R.Y(R.y0) + dy)}) {{{lab}}};"]


def _n3_courbes():
    R = Repere(0.8, 0.135, -3.6, 3.75, -16.5, 17.5)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x ** 3 - 7 * x + 6, -3.45, 3.0, "otNavy,line width=1.3pt", 300, -16, 16.5))
    l.append(R.courbe(lambda x: x ** 3 - 7 * x - 6, -3.0, 3.45, O + ",line width=1.3pt", 300, -16, 16.5))
    for r in (1, 2, -3):
        l.append(R.point(r, 0, V, 2.4))
    for r in (-1, -2, 3):
        l.append(R.point(r, 0, V, 2.4))
    # chaque étiquette du côté libre : la courbe qui passe par la racine monte ou descend
    for x, anc, dx, dy in ((-3, "south east", -0.1, 0.1), (-2, "south east", -0.04, 0.1), (-1, "north east", -0.04, -0.1),
                           (1, "north east", -0.04, -0.1), (2, "north west", 0.04, -0.1), (3, "north west", 0.1, -0.1)):
        l += gx_dec(R, x, rf"${x}$", anc, dx, dy)
    l += legende(R.X(-3.5), R.Y(-16.5) - 0.45, [("otNavy,line width=1.3pt", r"$\lambda = 6$ : racines $1$, $2$, $-3$"), (O + ",line width=1.3pt", r"$\lambda = -6$ : racines $-1$, $-2$, $3$")], trait=True)
    return tikz(l)


FIGURES["n3_courbes"] = _n3_courbes()


# --- nouveau-4
def _n4_x4plus4():
    u = 1.15
    rac = [complex(1, 1), complex(-1, 1), complex(-1, -1), complex(1, -1)]
    l = [rf"\draw[axe] ({_n(-1.85 * u)},0) -- ({_n(1.95 * u)},0);",
         rf"\draw[axe] (0,{_n(-1.6 * u)}) -- (0,{_n(1.65 * u)});",
         rf"\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt] (0,0) circle ({_n(math.sqrt(2) * u)});"]
    for z1, z2 in ((rac[0], rac[3]), (rac[1], rac[2])):
        l.append(rf"\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] ({_n(z1.real * u)},{_n(z1.imag * u)}) -- ({_n(z2.real * u)},{_n(z2.imag * u)});")
    for z in rac:
        l.append(rf"\fill[otGreenDark] ({_n(z.real * u)},{_n(z.imag * u)}) circle (2.6pt);")
    l.append(lab(u + 0.08, u + 0.04, r"$1 + \mathrm{i}$", "south west", "otGreenDark"))
    l.append(lab(-u - 0.08, u + 0.04, r"$-1 + \mathrm{i}$", "south east", "otGreenDark"))
    l.append(lab(-u - 0.08, -u - 0.04, r"$-1 - \mathrm{i}$", "north east", "otGreenDark"))
    l.append(lab(u + 0.08, -u - 0.04, r"$1 - \mathrm{i}$", "north west", "otGreenDark"))
    l.append(note(0, -1.75 * u, r"paire de droite : $X^2 - 2X + 2$\\paire de gauche : $X^2 + 2X + 2$", "noteV"))
    return tikz(l)


FIGURES["n4_x4plus4"] = _n4_x4plus4()


def _n4_hexagone(corrige):
    R = 1.9
    pts = [(R * math.cos(k * math.pi / 3), R * math.sin(k * math.pi / 3)) for k in range(6)]
    l = [rf"\draw[otMuted,line width=0.6pt] (0,0) circle ({_n(R)});",
         rf"\draw[otNavy,line width=0.8pt] " + " -- ".join(f"({_n(x)},{_n(y)})" for x, y in pts) + " -- cycle;"]
    if corrige:
        for k in range(1, 6):
            l.append(rf"\draw[otGreenDark,line width=1.1pt] ({_n(pts[0][0])},{_n(pts[0][1])}) -- ({_n(pts[k][0])},{_n(pts[k][1])});")
        long_ = {1: "1", 2: r"\sqrt{3}", 3: "2", 4: r"\sqrt{3}", 5: "1"}
        # étiquette au milieu de la corde, décalée vers l'extérieur (côté opposé au centre O pour 1 et 5,
        # entre deux cordes pour 2 et 4, au-dessus du diamètre pour 3)
        for k in range(1, 6):
            mx = (pts[0][0] + pts[k][0]) / 2
            my = (pts[0][1] + pts[k][1]) / 2
            dx, dy = pts[k][0] - pts[0][0], pts[k][1] - pts[0][1]
            nrm = math.hypot(dx, dy)
            nx, ny = -dy / nrm, dx / nrm          # normale « à gauche » de A0 -> Ak
            if k in (1, 5):
                nx, ny = -abs(nx), -math.copysign(abs(ny), my)
                d = 0.22
            elif k in (2, 4):
                nx, ny = abs(nx), math.copysign(abs(ny), my)
                d = 0.3
            else:
                nx, ny, d = 0.0, 1.0, 0.2
            l.append(rf"\node[text=otGreenDark,inner sep=1pt] at ({_n(mx + d * nx)},{_n(my + d * ny)}) {{${long_[k]}$}};")
    for k, (x, y) in enumerate(pts):
        l.append(rf"\fill[otNavy] ({_n(x)},{_n(y)}) circle (2.3pt);")
        ang = k * 60
        ax = math.cos(math.radians(ang))
        ay = math.sin(math.radians(ang))
        anc = {0: "west", 1: "south west", 2: "south east", 3: "east", 4: "north east", 5: "north west"}[k]
        l.append(lab(x + 0.12 * ax, y + 0.12 * ay, rf"$A_{k}$", anc, "otNavy"))
    if corrige:
        l.append(note(0, -R - 0.35, r"$A_0A_k = |1 - \omega^k| = 2\sin\dfrac{k\pi}{6}$ ;\\produit : $1 \times \sqrt{3} \times 2 \times \sqrt{3} \times 1 = 6$", "noteV"))
    else:
        l.append(note(0, -R - 0.35, r"hexagone régulier inscrit\\dans le cercle unité"))
    return tikz(l)


FIGURES["n4_hexagone"] = _n4_hexagone(False)
FIGURES["n4_cordes"] = _n4_hexagone(True)


# --- nouveau-5
def _n5_contacts():
    R = Repere(1.15, 0.8, -2.6, 2.75, -2.9, 3.05)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.hline(1, -2.45, 2.55, "guideV"))
    l.append(R.hline(-1, -2.45, 2.55, "guideV"))
    l.append(R.courbe(P_EX5, -2.38, 2.38, "otNavy,line width=1.35pt", 300))
    l.append(R.point(-1, 1, V, 2.7))
    l.append(R.point(1, -1, V, 2.7))
    l.append(R.point(2, 1, "otNavy", 1.9))
    l.append(R.point(-2, -1, "otNavy", 1.9))
    l += R.gx(-1, r"$-1$", "c")
    l += R.gx(1, r"$1$", "h")
    l += R.gx(2, r"$2$", "c")
    l += R.gx(-2, r"$-2$", "h")
    l.append(lab(R.X(-2.45), R.Y(1) + 0.05, r"$y = 1$", "south west", "otGreenDark"))
    l.append(lab(R.X(2.55), R.Y(-1) - 0.05, r"$y = -1$", "north east", "otGreenDark"))
    l.append(note(R.X(0.1), R.Y(-2.9) - 0.12, r"$P = \frac{1}{2}(X^3 - 3X)$ : tangente\\horizontale en $(1, -1)$ et en $(-1, 1)$", "noteV"))
    return tikz(l)


FIGURES["n5_contacts"] = _n5_contacts()


# --- nouveau-6
EUCLIDE_EX6 = [
    ("$0$", "$A$", None, "$1$", "$0$"),
    ("$1$", "$B$", "$X + 1$", "$0$", "$1$"),
    ("$2$", "$X^3 + X$", "$X - 1$", "$1$", "$-X - 1$"),
    ("$3$", "$X^2 + 1$", "$X$", "$1 - X$", "$X^2$"),
    ("$4$", "$0$", None, "$X^2 - X + 1$", "$-X^3 - X - 1$"),
]


def _n6_tableau(corrige):
    vides = set() if corrige else {(2, 3), (2, 4), (3, 3), (3, 4), (4, 3), (4, 4)}
    l, yb, w = _tableau_euclide(EUCLIDE_EX6, "corrige" if corrige else "enonce", w=(0.36, 1.2, 0.98, 1.82, 2.12),
                                ligne_verte=3 if corrige else None, vides=vides)
    if corrige:
        l.append(note(w / 2, yb - 0.12, r"ligne $3$ : $(1 - X)A + X^2 B = X^2 + 1$ ;\\ligne $4$ : $AU_4 + BV_4 = 0$"))
    else:
        l.append(note(w / 2, yb - 0.12, r"$L_{i+1} = L_{i-1} - Q_i L_i$ : compléter les cases"))
    return tikz(l)


FIGURES["n6_tableau"] = _n6_tableau(False)
FIGURES["n6_tableau_corrige"] = _n6_tableau(True)


# --- nouveau-7
PTS_EX7 = [(-1, 0), (0, 1), (1, 0), (2, 3)]


def _n7(corrige):
    R = Repere(1.25, 0.78, -1.7, 2.8, -1.45, 4.5)
    l = []
    for gx in (-1, 1, 2):
        l.append(R.vline(gx, -1.3, 4.3, "otRule,line width=0.4pt"))
    for gy in (1, 2, 3, 4, -1):
        l.append(R.hline(gy, -1.55, 2.6, "otRule,line width=0.4pt"))
    l += R.axes(r"$x$", r"$y$")
    if corrige:
        l.append(R.courbe(P_EX7, -1.28, 2.2, "otGreenDark,line width=1.35pt", 300, -1.4, 4.45))
    for x, y in PTS_EX7:
        l.append(R.point(x, y, "otNavy", 2.6))
    if corrige:
        l += gx_dec(R, -1, r"$-1$", "south east", -0.1, 0.1)
    else:
        l += R.gx(-1, r"$-1$", "g")
    l += R.gx(1, r"$1$", "d")
    l += R.gx(2, r"$2$", "d")
    for gy in (1, 3):
        if corrige and gy == 1:
            # la courbe passe juste au-dessus du point (0, 1) : « 1 » sous la graduation
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(R.X(0) - 0.06)},{_n(R.Y(1))}) -- ({_n(R.X(0) + 0.06)},{_n(R.Y(1))});")
            l.append(rf"\node[grad,text=otMuted,anchor=north east,inner sep=1pt] at ({_n(R.X(0) - 0.1)},{_n(R.Y(1) - 0.08)}) {{$1$}};")
        else:
            l += R.gy(gy, rf"${gy}$")
    if corrige:
        l.append(note(R.X(0.5), R.Y(-1.45) - 0.12, r"$P = (X - 1)^2(X + 1)$ : racine double\\en $1$, la courbe est tangente à l’axe", "noteV"))
    else:
        l.append(note(R.X(0.5), R.Y(-1.45) - 0.12, r"les quatre points imposés"))
    return tikz(l)


FIGURES["n7_points"] = _n7(False)
FIGURES["n7_courbe"] = _n7(True)


def _n7_puissances():
    R = Repere(1.02, 0.27, -0.45, 4.6, -1.0, 17.8)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: 2 ** x, -0.4, 4.04, "otNavy,line width=1.1pt,dash pattern=on 4pt off 2pt", 200))
    l.append(R.courbe(P_EX7_PUISS, -0.4, 4.06, "otGreenDark,line width=1.35pt", 200))
    for k in range(4):
        l.append(R.point(k, 2 ** k, "otNavy", 2.4))
    l.append(R.point(4, 16, "otNavy", 2.4))
    l.append(R.point(4, 15, V, 2.6))
    l.append(R.vline(4, 0, 15, "guideF"))
    for k in range(1, 5):
        l += R.gx(k, rf"${k}$", "c")
    l += R.gy(8, r"$8$")
    l.append(lab(R.X(4) + 0.2, R.Y(16) + 0.04, r"$2^4 = 16$", "south west", "otNavy"))
    l.append(lab(R.X(4) + 0.2, R.Y(15) - 0.04, r"$P(4) = 15$", "north west", "otGreenDark"))
    l += legende(R.X(-0.35), R.Y(-1.0) - 0.45, [("otGreenDark,line width=1.35pt", r"$P$ : $P(k) = 2^k$ pour $k = 0, 1, 2, 3$"), ("otNavy,line width=1.1pt,dash pattern=on 4pt off 2pt", r"la fonction $x \mapsto 2^x$")], trait=True)
    return tikz(l)


FIGURES["n7_puissances"] = _n7_puissances()


# --- nouveau-8
def _n8_courbe():
    R = Repere(0.82, 0.5, -3.4, 3.5, -5.6, 5.8)
    l = R.axes(r"$x$", r"$y$")
    for a in (-1, 1):
        l.append(R.vline(a, -5.5, 5.5, "asy"))
    l.append(R.courbe(lambda x: x, -3.3, 3.3, "asy"))
    for a, b in ((-3.3, -1.005), (-0.995, -0.005), (0.005, 0.995), (1.005, 3.3)):
        l.append(R.courbe(F_ex8, a, b, "otNavy,line width=1.35pt", 400, -5.5, 5.6))
    l += gx_dec(R, -1, r"$-1$", "north east", -0.08)
    l += gx_dec(R, 1, r"$1$", "north west", 0.08)
    l += R.gx(2, r"$2$", "c")
    l += R.gx(-2, r"$-2$", "c")
    l.append(lab(R.X(3.2), R.Y(3.1) - 0.1, r"$y = x$", "north west", "otRed!85"))
    l.append(note(0.2, R.Y(-5.6) - 0.15, r"asymptotes : $x = -1$, $x = 0$ (l’axe),\\$x = 1$ et $y = x$"))
    return tikz(l)


FIGURES["n8_courbe"] = _n8_courbe()


# --- nouveau-9
def _n9_couronne():
    u = 1.3
    l = [rf"\fill[otGreenTint,even odd rule] (0,0) circle ({_n(2 * u)}) (0,0) circle ({_n(4 / 3 * u)});",
         rf"\draw[otGreenDark,line width=0.9pt] (0,0) circle ({_n(2 * u)});",
         rf"\draw[otGreenDark,line width=0.9pt] (0,0) circle ({_n(4 / 3 * u)});",
         rf"\draw[otMuted,line width=0.6pt,dash pattern=on 2.5pt off 2pt] (0,0) circle ({_n(u)});",
         rf"\draw[axe] ({_n(-2.45 * u)},0) -- ({_n(2.5 * u)},0);",
         rf"\draw[axe] (0,{_n(-2.35 * u)}) -- (0,{_n(2.4 * u)});"]
    for z in RACINES_EX9:
        l.append(rf"\fill[otNavy] ({_n(z.real * u)},{_n(z.imag * u)}) circle (2.6pt);")
    a = math.radians(-35)
    l.append(rf"\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (0,0) -- ({_n(2 * u * math.cos(a))},{_n(2 * u * math.sin(a))});")
    l.append(lab(2 * u * math.cos(a) + 0.05, 2 * u * math.sin(a) - 0.02, r"$2$", "north west", "otGreenDark"))
    b = math.radians(18)
    l.append(rf"\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (0,0) -- ({_n(4 / 3 * u * math.cos(b))},{_n(4 / 3 * u * math.sin(b))});")
    l.append(lab(4 / 3 * u * math.cos(b) + 0.06, 4 / 3 * u * math.sin(b) + 0.04, r"$\frac{4}{3}$", "south west", "otGreenDark"))
    l.append(note(0, -2.45 * u, r"en bleu : les quatre racines, dans la\\couronne verte ; en pointillé : le cercle\\de rayon $1$ (Cauchy : rayon $7$)", "noteF"))
    return tikz(l)


FIGURES["n9_couronne"] = _n9_couronne()


# --- nouveau-10
def _n10_omega():
    R = Repere(2.35, 5.4, -1.12, 1.25, -0.47, 0.5)
    l = R.axes(r"$x$", "")
    for v, st in ((0.385, "guideO"), (-0.385, "guideO"), (0.25, "guideV"), (-0.25, "guideV")):
        l.append(R.hline(v, -1, 1, st))
    l.append(R.courbe(lambda x: omega(1, x), -1, 1, O + ",line width=1.2pt", 200))
    l.append(R.courbe(lambda x: omega(A_STAR, x), -1, 1, "otGreenDark,line width=1.35pt", 200))
    l += R.gx(-1, r"$-1$", "g")
    l += R.gx(1, r"$1$", "d")
    l += legende(R.X(-1.1), R.Y(-0.47) - 0.42, [(O + ",line width=1.2pt", r"$\omega_1$ (points $-1$, $0$, $1$) : max $0{,}385$"), ("otGreenDark,line width=1.35pt", r"$\omega_{a^*}$, $a^* = \frac{\sqrt{3}}{2}$ : max $\frac{1}{4}$")], trait=True)
    return tikz(l)


FIGURES["n10_omega"] = _n10_omega()


def _n10_erreurs():
    R = Repere(2.35, 30.0, -1.12, 1.25, -0.072, 0.08)
    l = R.axes(r"$x$", "")
    for v, st in ((0.064, "guideO"), (-0.064, "guideO"), (1 / 24, "guideV"), (-1 / 24, "guideV")):
        l.append(R.hline(v, -1, 1, st))
    l.append(R.courbe(lambda x: erreur_sin(1, x), -1, 1, O + ",line width=1.2pt", 300))
    l.append(R.courbe(lambda x: erreur_sin(A_STAR, x), -1, 1, "otGreenDark,line width=1.35pt", 300))
    l += gx_dec(R, -1, r"$-1$", "north east", -0.08)
    l += R.gx(1, r"$1$", "d")
    l += legende(R.X(-1.1), R.Y(-0.072) - 0.42, [(O + ",line width=1.2pt", r"$\sin x - P_1(x)$ ; borne $0{,}064$"), ("otGreenDark,line width=1.35pt", r"$\sin x - P_{a^*}(x)$ ; borne $\frac{1}{24}$")], trait=True)
    l.append(note(R.X(0.06), R.Y(-0.072) - 1.35, r"en pointillé : les deux majorations"))
    return tikz(l)


FIGURES["n10_erreurs"] = _n10_erreurs()


# --- nouveau-11
def _n11_triangle(corrige):
    u = 1.75
    l = [rf"\fill[otNavy!8] (0,0) -- ({_n(2 * u)},0) -- (0,{_n(2 * u)}) -- cycle;",
         rf"\draw[axe] ({_n(-0.45 * u)},0) -- ({_n(2.45 * u)},0);",
         rf"\draw[axe] (0,{_n(-0.4 * u)}) -- (0,{_n(2.45 * u)});",
         rf"\draw[otNavy,line width=0.9pt] (0,0) -- ({_n(2 * u)},0) -- (0,{_n(2 * u)}) -- cycle;"]
    for x, y in ((0, 0), (2, 0), (0, 2)):
        l.append(rf"\fill[otNavy] ({_n(x * u)},{_n(y * u)}) circle (2.6pt);")
    l.append(lab(-0.08, -0.08, r"$0$", "north east", "otNavy"))
    l.append(lab(2 * u + 0.02, -0.1, r"$2$", "north", "otNavy"))
    l.append(lab(-0.1, 2 * u, r"$2\mathrm{i}$", "east", "otNavy"))
    if corrige:
        for (x, y), t, anc in zip(RACINES_EX11, (r"$z_1$", r"$z_2$"), ("south west", "south west")):
            l.append(rf"\fill[otGreenDark] ({_n(x * u)},{_n(y * u)}) circle (2.6pt);")
            l.append(lab(x * u + 0.07, y * u + 0.05, t, anc, "otGreenDark"))
        g = 2 / 3
        l.append(rf"\draw[{O},line width=0.9pt] ({_n(g * u - 0.07)},{_n(g * u - 0.07)}) -- ({_n(g * u + 0.07)},{_n(g * u + 0.07)}) ({_n(g * u - 0.07)},{_n(g * u + 0.07)}) -- ({_n(g * u + 0.07)},{_n(g * u - 0.07)});")
        l.append(lab(g * u - 0.1, g * u - 0.05, r"$g$", "north east", O))
        l.append(note(1.0 * u, -0.5 * u, r"en vert : les racines de $P'$,\\à l’intérieur du triangle ;\\$g$ : centre de gravité commun", "noteF"))
    else:
        l.append(note(1.0 * u, -0.5 * u, r"les racines de\\$P = X(X - 2)(X - 2\mathrm{i})$"))
    return tikz(l)


FIGURES["n11_triangle"] = _n11_triangle(False)
FIGURES["n11_triangle_corrige"] = _n11_triangle(True)


def _n11_rolle():
    R = Repere(1.3, 0.58, -2.45, 2.05, -3.65, 3.7)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(P_ex11_reel, -2.27, 1.72, "otNavy,line width=1.35pt", 300))
    for c in RACINES_DERIVEE_EX11:
        l.append(R.vline(c, 0, P_ex11_reel(c), "guideV"))
        l.append(R.point(c, 0, V, 2.4))
    for r in (-2, -0.5, 1.5):
        l.append(R.point(r, 0, "otNavy", 2.0))
    l += R.gx(-2, r"$a_1$", "g")
    l += R.gx(1.5, r"$a_3$", "d")
    l.append(lab(R.X(-0.5), R.Y(0.25), r"$a_2$", "south", "otNavy"))
    l += legende(R.X(-2.4), R.Y(-3.65) - 0.45, [("otNavy", r"racines de $P$ ($a_2$ double)"), (V, r"racines de $P'$ : $a_2$, et une racine"), ("white", r"dans chaque intervalle $\left]a_k\,;a_{k+1}\right[$")])
    return tikz(l)


FIGURES["n11_rolle"] = _n11_rolle()


# --- nouveau-12
def _n12_cotan():
    u = 1.3
    l = [rf"\draw[axe] ({_n(-2.15 * u)},0) -- ({_n(2.2 * u)},0);",
         rf"\draw[otMuted,line width=0.6pt] ({_n(u)},0) arc (0:180:{_n(u)});",
         rf"\draw[otNavy,line width=0.9pt] ({_n(-2.1 * u)},{_n(u)}) -- ({_n(2.1 * u)},{_n(u)});",
         lab(2.1 * u + 0.06, u, r"$y = 1$", "west", "otNavy")]
    for k in range(1, 6):
        th = k * math.pi / 6
        x = 1 / math.tan(th) if k != 3 else 0.0
        l.append(rf"\draw[otGreenDark,line width=0.7pt] (0,0) -- ({_n(x * u)},{_n(u)});")
        l.append(rf"\fill[otGreenDark] ({_n(x * u)},{_n(u)}) circle (2.5pt);")
    labs = [(math.sqrt(3), r"$\sqrt{3}$"), (1 / math.sqrt(3), r"$\frac{1}{\sqrt{3}}$"), (0, r"$0$"),
            (-1 / math.sqrt(3), r"$-\frac{1}{\sqrt{3}}$"), (-math.sqrt(3), r"$-\sqrt{3}$")]
    for x, t in labs:
        l.append(lab(x * u, u + 0.12, t, "south", "otGreenDark"))
    l.append(rf"\fill[otNavy] (0,0) circle (1.8pt);")
    l.append(lab(0, -0.08, r"$O$", "north", "otNavy"))
    l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(0.45)},0) arc (0:30:0.45);")
    l.append(lab(0.5, 0.1, r"$\frac{\pi}{6}$", "west", "otMuted"))
    l.append(note(0, -0.5, r"le rayon d’angle $\frac{k\pi}{6}$ coupe la droite $y = 1$\\au point d’abscisse $\mathrm{cotan}\,\frac{k\pi}{6}$ :\\ce sont les zéros de $f^{(5)}$", "noteF"))
    return tikz(l)


FIGURES["n12_cotan"] = _n12_cotan()


def _n12_derivee():
    R = Repere(0.88, 0.38, -3.2, 3.4, -6.9, 7.6)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.hline(6, -3.0, 3.0, "guideO"))
    l.append(R.hline(-6, -3.0, 3.0, "guideO"))
    l.append(R.courbe(f3, -3.0, 3.0, "otNavy,line width=1.35pt", 400))
    for r in (-1, 0, 1):
        l.append(R.point(r, 0, V, 2.5))
    l += gx_dec(R, -1, r"$-1$", "north east", -0.08)
    l += gx_dec(R, 1, r"$1$", "north east", -0.08)
    l += R.gx(2, r"$2$", "h")
    l += R.gx(-2, r"$-2$", "c")
    l.append(lab(R.X(-3.0), R.Y(6) + 0.05, r"$3! = 6$", "south west", O))
    l.append(note(R.X(0.1), R.Y(-6.9) - 0.12, r"$f'''(x) = \dfrac{-24x(x^2 - 1)}{(1 + x^2)^4}$ ;\\zéros $-1$, $0$, $1$ ; $|f'''| \le 3!$", "noteF"))
    return tikz(l)


FIGURES["n12_derivee"] = _n12_derivee()
