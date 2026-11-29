# -*- coding: utf-8 -*-
"""Figures de la notion « Fonctions d'une variable réelle : limites et continuité,
dérivabilité, convexité » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 6) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Repères tracés en TikZ simple (classe Repere, reprise du chapitre 462) : toutes
les coordonnées sont calculées en Python à partir des fonctions ci-dessous, que
verif_463.py importe pour contrôler les valeurs dessinées. Largeur visée
≤ 6,6 cm (≈ 650 px à 240 ppp) : affichage en taille réelle sur téléphone.
"""
import math

PREAMBULE_EXTRA = r"""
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
  limite/.style={otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt},
  courbeN/.style={otNavy,line width=1.2pt},
  courbeV/.style={otGreenDark,line width=1.5pt},
  courbeO/.style={otOrange!85!black,line width=1.2pt},
  tang/.style={otGreenDark,line width=1.1pt},
  corde/.style={otOrange!85!black,line width=1pt},
  chemin/.style={otGreen,line width=0.9pt},
  vecV/.style={otGreenDark,line width=1pt,-{Stealth[length=2.2mm]}},
}
"""

V = "otGreenDark"
N = "otNavy"
O = "otOrange!85!black"
OT = "otOrange!80!black"
M = "otMuted"

FIGURES = {}
TOLERE = {}


def _n(v):
    return f"{v:.3f}"


def tikz(lignes, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(l for l in lignes if l) + "\n\\end{tikzpicture}"


class Repere:
    """Repère : abscisse x ↦ (x - x0)·sx cm, ordonnée y ↦ (y - y0)·sy cm.

    Les axes se coupent au point (x0, y0) (en général l’origine)."""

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
        """Graduation sur l’axe des abscisses : étiquette dessous (c), à gauche (g), à droite (d), dessus (h)."""
        l = []
        if trait:
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(self.X(x))},{_n(self.Y(self.y0) - 0.06)}) -- ({_n(self.X(x))},{_n(self.Y(self.y0) + 0.06)});")
        anc = {"c": "north", "h": "south", "g": "north east", "d": "north west"}[cote]
        dy = -0.1 if cote != "h" else 0.1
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

    def point(self, x, y, coul="otNavy", r=1.8):
        return rf"\fill[{coul}] {self.P(x, y)} circle ({r}pt);"

    def rond(self, x, y, coul="otNavy", r=2.2):
        return rf"\draw[{coul},fill=white,line width=0.9pt] {self.P(x, y)} circle ({r}pt);"

    def courbe(self, f, a, b, style="courbeN", n=200):
        pts = []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            pts.append(self.P(x, f(x)))
        return rf"\draw[{style}] plot coordinates {{{' '.join(pts)}}};"

    def poly(self, pts, style="courbeN"):
        return rf"\draw[{style}] plot coordinates {{{' '.join(self.P(x, y) for x, y in pts)}}};"

    def seg(self, x1, y1, x2, y2, style):
        return rf"\draw[{style}] {self.P(x1, y1)} -- {self.P(x2, y2)};"

    def hline(self, y, a, b, style):
        return rf"\draw[{style}] {self.P(a, y)} -- {self.P(b, y)};"

    def vline(self, x, a, b, style):
        return rf"\draw[{style}] {self.P(x, a)} -- {self.P(x, b)};"

    def droite(self, x1, x2, a, p, style):
        """Morceau de la droite y = a + p·x entre les abscisses x1 et x2."""
        return self.seg(x1, a + p * x1, x2, a + p * x2, style)

    def lab(self, x, y, texte, anc="north", coul="otInk", inner=1.2):
        return rf"\node[anchor={anc},inner sep={inner}pt,text={coul}] at {self.P(x, y)} {{{texte}}};"


def note(x, y, texte, style="noteF", anc="north"):
    return rf"\node[{style},anchor={anc}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def lab(x, y, texte, anc="north", coul="otInk", inner=1.2):
    return rf"\node[anchor={anc},inner sep={inner}pt,text={coul}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def legende(x, y, items, dy=0.42):
    """Légende en colonne : items = [(couleur, texte)], pastille colorée puis texte."""
    l = []
    for k, (coul, txt) in enumerate(items):
        yy = y - k * dy
        l.append(rf"\fill[{coul}] ({_n(x)},{_n(yy)}) circle (2pt);")
        l.append(rf"\node[noteF,anchor=west,text=otInk] at ({_n(x + 0.12)},{_n(yy)}) {{{txt}}};")
    return l


def bisect(g, a, b, it=200):
    """Zéro de g sur [a ; b] (g(a), g(b) de signes contraires)."""
    ga = g(a)
    for _ in range(it):
        m = (a + b) / 2
        gm = g(m)
        if (gm <= 0) == (ga <= 0):
            a, ga = m, gm
        else:
            b = m
    return (a + b) / 2


def param_inv(t0, t1, n=4000):
    """Abscisses x = 1/t pour t de t0 à t1 : échantillonnage dense près de 0."""
    return [1 / (t0 + (t1 - t0) * k / n) for k in range(n + 1)]


# =========================================================================== COURS
# --- 1. bande epsilon-delta
EPS_A, EPS_L, EPS_E, EPS_D = 2.0, 1.5, 0.42, 0.6


def f_eps(x):
    return EPS_L + 0.5 * (x - EPS_A) + 0.1 * (x - EPS_A) ** 3


def _eps_delta():
    R = Repere(1.3, 1.25, -0.2, 4.15, -0.2, 3.3)
    a, L, e, d = EPS_A, EPS_L, EPS_E, EPS_D
    l = [rf"\fill[otGreen!15] {R.P(0, L - e)} rectangle {R.P(4.0, L + e)};",
         rf"\fill[otNavy!7] {R.P(a - d, 0)} rectangle {R.P(a + d, 3.15)};"]
    l += R.axes()
    l.append(R.hline(L + e, 0, 4.0, "guideF"))
    l.append(R.hline(L - e, 0, 4.0, "guideF"))
    l.append(R.hline(L, 0, 4.0, "otGreenDark,line width=0.6pt"))
    l.append(R.vline(a - d, 0, 3.15, "guideF"))
    l.append(R.vline(a + d, 0, 3.15, "guideF"))
    l.append(R.vline(a, 0, L, "guideF"))
    l.append(R.courbe(f_eps, 0.25, 3.82))
    l.append(R.courbe(f_eps, a - d, a + d, "courbeV"))
    l.append(R.point(a, L, "otGreenDark", 2.2))
    l += R.gy(L + e, r"$\ell + \varepsilon$", trait=False)
    l += R.gy(L, r"$\ell$", "otGreenDark", trait=False)
    l += R.gy(L - e, r"$\ell - \varepsilon$", trait=False)
    l += R.gx(a - d, r"$a - \delta$", "g")
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(a + d, r"$a + \delta$", "d")
    l.append(R.lab(3.55, f_eps(3.55) - 0.05, r"$\mathcal{C}_f$", "north west", "otNavy"))
    l.append(note(R.X(2.0), R.Y(-0.2) - 0.45, r"si $|x - a| \le \delta$, le point $(x, f(x))$\\reste dans la bande verte"))
    return tikz(l)


FIGURES["c_eps_delta"] = _eps_delta()


# --- 2. limite +infini en 0 de 1/sqrt(x)
INF_A = 2.0
INF_D = 1 / INF_A ** 2


def _infini():
    R = Repere(1.45, 1.0, -0.2, 4.1, -0.2, 4.6)
    f = lambda x: 1 / math.sqrt(x)
    A, d = INF_A, INF_D
    l = [rf"\fill[otGreen!15] {R.P(0, A)} rectangle {R.P(d, 4.45)};"]
    l += R.axes()
    l.append(R.hline(A, 0, 3.9, "otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt"))
    l.append(R.courbe(f, d, 3.9, n=240))
    l.append(R.courbe(f, 1 / 4.45 ** 2, d, "courbeV", n=120))
    l.append(rf"\draw[otGreen,line width=3.2pt,line cap=butt,opacity=0.85] {R.P(0.012, 0)} -- {R.P(d, 0)};")
    l.append(R.vline(d, 0, A, "guideF"))
    l += R.gy(A, r"$A$", OT, trait=False)
    l += R.gx(d, r"$\delta$", "d", "otGreenDark")
    for x in (1, 2, 3):
        l += R.gx(x, rf"${x}$")
    l.append(R.lab(2.6, f(2.6) + 0.08, r"$y = \frac{1}{\sqrt{x}}$", "south west", "otNavy"))
    l.append(note(R.X(2.0), R.Y(-0.2) - 0.45, r"pour $0 < x \le \delta = \frac{1}{A^2}$,\\on a $\frac{1}{\sqrt{x}} \ge A$ (en vert)"))
    return tikz(l)


FIGURES["c_infini"] = _infini()


# --- 3. sin(1/x) n'a pas de limite en 0
def _sin_inv():
    R = Repere(7.6, 1.35, -0.04, 0.8, -1.3, 1.4)
    l = R.axes()
    xs = param_inv(1 / 0.76, 75, 5000)
    pts = [(x, math.sin(1 / x)) for x in xs]
    pts.reverse()
    l.append(R.poly(pts, "otNavy,line width=0.55pt"))
    l += R.gy(1, r"$1$")
    l += R.gy(-1, r"$-1$")
    for x in (0.25, 0.5, 0.75):
        l += R.gx(x, rf"${x:.2f}".replace(".", "{,}") + "$", "c")
    for n in range(1, 5):
        x = 1 / (2 * n * math.pi)
        l.append(R.point(x, 0, "otOrange!85!black", 2.0))
        y = 1 / (math.pi / 2 + 2 * n * math.pi)
        l.append(R.point(y, 1, "otGreenDark", 2.0))
    l += legende(0.3, R.Y(-1.3) - 0.42, [("otOrange!85!black", r"$x_n = \frac{1}{2n\pi}$ : $\sin\frac{1}{x_n} = 0$"),
                                           ("otGreenDark", r"$y_n = \frac{1}{\frac{\pi}{2} + 2n\pi}$ : $\sin\frac{1}{y_n} = 1$")], dy=0.5)
    return tikz(l)


FIGURES["c_sin_inv"] = _sin_inv()


# --- 4. saut d'une fonction croissante (limite monotone, théorème de la bijection)
SAUT_C, SAUT_G, SAUT_V, SAUT_D = 2.0, 1.1, 1.45, 1.85


def f_saut(x):
    if x < SAUT_C:
        return SAUT_G - 0.22 * (SAUT_C - x) ** 1.3
    if x == SAUT_C:
        return SAUT_V
    return SAUT_D + 0.45 * math.sqrt(x - SAUT_C)


def _saut():
    R = Repere(1.35, 1.55, -0.2, 4.1, -0.2, 2.75)
    c = SAUT_C
    l = R.axes()
    l.append(R.courbe(f_saut, 0.2, c - 1e-9, n=120))
    l.append(R.courbe(f_saut, c + 1e-9, 3.9, n=160))
    for y in (SAUT_G, SAUT_V, SAUT_D):
        l.append(R.hline(y, 0, c, "guideF"))
    l.append(R.vline(c, 0, SAUT_G, "guideF"))
    l.append(rf"\draw[otOrange,line width=3.4pt,line cap=butt,opacity=0.75] {R.P(0, SAUT_G + 0.05)} -- {R.P(0, SAUT_V - 0.05)};")
    l.append(rf"\draw[otOrange,line width=3.4pt,line cap=butt,opacity=0.75] {R.P(0, SAUT_V + 0.05)} -- {R.P(0, SAUT_D - 0.05)};")
    l.append(R.rond(c, SAUT_G))
    l.append(R.rond(c, SAUT_D))
    l.append(R.point(c, SAUT_V, "otNavy", 2.3))
    l += R.gy(SAUT_G, r"$f(c^-)$", trait=False)
    l += R.gy(SAUT_V, r"$f(c)$", "otInk", trait=False)
    l += R.gy(SAUT_D, r"$f(c^+)$", trait=False)
    l += R.gx(c, r"$c$", "c", "otInk")
    l.append(note(R.X(2.0), R.Y(-0.2) - 0.45, r"$f(c^-)$, $f(c^+)$ : limites à gauche\\et à droite en $c$ ; en orange, des\\valeurs que $f$ ne prend pas"))
    return tikz(l)


FIGURES["c_saut"] = _saut()


# --- 5. x sin(1/x) prolongée par continuité
def _xsin():
    R = Repere(5.0, 4.4, -0.62, 0.66, -0.5, 0.6)
    l = R.axes()
    for s in (1, -1):
        l.append(R.seg(-0.58, -0.58 * s, 0.58, 0.58 * s, "otOrange!85!black,line width=0.7pt,dash pattern=on 3pt off 2pt"))
    for sgn in (1, -1):
        xs = param_inv(1 / 0.6, 160, 6000)
        pts = [(sgn * x, sgn * x * math.sin(1 / (sgn * x))) for x in xs]
        pts.reverse()
        l.append(R.poly(pts, "otNavy,line width=0.7pt"))
    l.append(R.point(0, 0, "otGreenDark", 2.6))
    l += R.gx(0.5, r"$0{,}5$", "c")
    l += R.gx(-0.5, r"$-0{,}5$", "c")
    l.append(R.lab(0.6, 0.6, r"$y = x$", "south", OT))
    l.append(R.lab(0.6, -0.6, r"$y = -x$", "north", OT))
    l.append(note(R.X(0.0), R.Y(-0.5) - 0.62, r"la courbe de $x \mapsto x \sin\frac{1}{x}$\\est coincée entre $y = -|x|$ et $y = |x|$ ;\\en vert, le prolongement par\\continuité : $f(0) = 0$"))
    return tikz(l)


FIGURES["c_xsin"] = _xsin()


# --- 6. théorème des valeurs intermédiaires
def f_tvi(x):
    return 1.25 + 0.75 * math.sin(2.3 * x - 1.2) + 0.28 * x


TVI_A, TVI_B, TVI_K = 0.25, 3.15, 1.45


def tvi_solutions():
    g = lambda x: f_tvi(x) - TVI_K
    sols = []
    n = 2000
    for k in range(n):
        x1 = TVI_A + (TVI_B - TVI_A) * k / n
        x2 = TVI_A + (TVI_B - TVI_A) * (k + 1) / n
        if g(x1) == 0 or g(x1) * g(x2) < 0:
            sols.append(bisect(g, x1, x2))
    return sols


def _tvi():
    R = Repere(1.75, 1.5, -0.2, 3.45, -0.2, 2.6)
    a, b, k = TVI_A, TVI_B, TVI_K
    l = R.axes()
    l.append(R.hline(k, 0, 3.3, "otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt"))
    l.append(R.hline(f_tvi(a), 0, a, "guideF"))
    l.append(R.hline(f_tvi(b), 0, b, "guideF"))
    l.append(R.vline(a, 0, f_tvi(a), "guideF"))
    l.append(R.vline(b, 0, f_tvi(b), "guideF"))
    l.append(R.courbe(f_tvi, a, b))
    l.append(R.point(a, f_tvi(a), "otNavy", 2.0))
    l.append(R.point(b, f_tvi(b), "otNavy", 2.0))
    sols = tvi_solutions()
    for j, c in enumerate(sols):
        l.append(R.vline(c, 0, k, "guideV"))
        l.append(R.point(c, k, "otGreenDark", 2.3))
        l += R.gx(c, rf"$c_{j + 1}$", "c", "otGreenDark")
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    l += R.gy(f_tvi(a), r"$f(a)$", trait=False)
    l += R.gy(k, r"$k$", "otGreenDark", trait=False)
    l += R.gy(f_tvi(b), r"$f(b)$", trait=False)
    l.append(note(R.X(1.65), R.Y(-0.2) - 0.45, r"$k$ est compris entre $f(a)$ et $f(b)$ :\\il est atteint, ici en trois points"))
    return tikz(l), sols


FIGURES["c_tvi"], C_TVI_SOL = _tvi()


# --- 7. dichotomie pour x^3 + x - 1 = 0 sur [0 ; 1]
def f_cub(x):
    return x ** 3 + x - 1


def dicho_intervalles(nb=5):
    a, b = 0.0, 1.0
    res = [(a, b)]
    for _ in range(nb - 1):
        m = (a + b) / 2
        if f_cub(m) <= 0:
            a = m
        else:
            b = m
        res.append((a, b))
    return res


def _dichotomie():
    R = Repere(5.4, 1.15, -0.06, 1.12, -1.15, 1.3)
    l = R.axes()
    l.append(R.courbe(f_cub, 0, 1.05))
    alpha = bisect(f_cub, 0, 1)
    l.append(R.point(alpha, 0, "otGreenDark", 2.4))
    l.append(R.lab(alpha + 0.01, 0.06, r"$c$", "south east", "otGreenDark"))
    l += R.gy(1, r"$1$")
    l += R.gy(-1, r"$-1$")
    l.append(R.lab(0.84, f_cub(0.84) + 0.06, r"$y = x^3 + x - 1$", "south east", "otNavy"))
    ints = dicho_intervalles(5)
    y0 = R.Y(-1.15) - 0.45
    for k, (a, b) in enumerate(ints):
        y = y0 - 0.42 * k
        l.append(rf"\draw[otGreen,line width=3.4pt,line cap=butt,opacity=0.75] ({_n(R.X(a))},{_n(y)}) -- ({_n(R.X(b))},{_n(y)});")
        for x in (a, b):
            l.append(rf"\draw[otNavy,line width=0.9pt] ({_n(R.X(x))},{_n(y - 0.11)}) -- ({_n(R.X(x))},{_n(y + 0.11)});")
        l.append(rf"\node[noteN,anchor=east] at ({_n(R.X(0) - 0.12)},{_n(y)}) {{$n = {k}$}};")
    yb = y0 - 0.42 * 4
    for x, t in ((0, r"$0$"), (0.5, r"$\frac{1}{2}$"), (1, r"$1$")):
        l.append(rf"\draw[guideF] ({_n(R.X(x))},{_n(R.Y(0))}) -- ({_n(R.X(x))},{_n(yb - 0.15)});")
        l.append(lab(R.X(x), yb - 0.2, t, "north", "otMuted"))
    l.append(note(R.X(0.5), yb - 0.75, r"à chaque étape, on garde la moitié\\aux bornes de laquelle $f$ change\\de signe"))
    return tikz(l), ints, alpha


FIGURES["c_dichotomie"], C_DICHO_INT, ALPHA_CUB = _dichotomie()


# --- 8. bornes atteintes sur un segment
def f_bornes(x):
    return 1.35 + 0.75 * math.sin(1.9 * x - 0.5) * math.exp(-0.12 * x) + 0.08 * x


BORNES_A, BORNES_B = 0.35, 3.45


def bornes_extremums(n=20000):
    xs = [BORNES_A + (BORNES_B - BORNES_A) * k / n for k in range(n + 1)]
    xm = min(xs, key=f_bornes)
    xM = max(xs, key=f_bornes)
    return xm, xM


def _bornes():
    R = Repere(1.75, 1.5, -0.2, 3.75, -0.2, 2.55)
    a, b = BORNES_A, BORNES_B
    xm, xM = bornes_extremums()
    m, Mx = f_bornes(xm), f_bornes(xM)
    l = R.axes()
    l.append(R.hline(m, 0, 3.6, "otGreenDark,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l.append(R.hline(Mx, 0, 3.6, "otGreenDark,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l.append(R.vline(a, 0, f_bornes(a), "guideF"))
    l.append(R.vline(b, 0, f_bornes(b), "guideF"))
    l.append(R.vline(xm, 0, m, "guideV"))
    l.append(R.vline(xM, 0, Mx, "guideV"))
    l.append(R.courbe(f_bornes, a, b))
    l.append(R.point(a, f_bornes(a), "otNavy", 2.0))
    l.append(R.point(b, f_bornes(b), "otNavy", 2.0))
    l.append(R.point(xm, m, "otGreenDark", 2.5))
    l.append(R.point(xM, Mx, "otGreenDark", 2.5))
    l += R.gy(m, r"$m$", "otGreenDark", trait=False)
    l += R.gy(Mx, r"$M$", "otGreenDark", trait=False)
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    l += R.gx(xm, r"$c$", "c", "otGreenDark")
    l += R.gx(xM, r"$d$", "c", "otGreenDark")
    l.append(note(R.X(1.8), R.Y(-0.2) - 0.45, r"sur le segment $[a\,;b]$, $f$ atteint\\son minimum $m = f(c)$\\et son maximum $M = f(d)$"))
    return tikz(l), (xm, xM)


FIGURES["c_bornes"], C_BORNES = _bornes()


# --- 9. contre-exemples : 1/x sur ]0 ; 1] et x sur [0 ; 1[
def _contre_bornes():
    l = []
    # panneau gauche : 1/x sur ]0 ; 1]
    R1 = Repere(2.2, 0.62, -0.12, 1.25, -0.2, 4.4)
    l += R1.axes()
    l.append(R1.courbe(lambda x: 1 / x, 1 / 4.2, 1, n=160))
    l.append(R1.point(1, 1, "otNavy", 2.0))
    l.append(R1.vline(1, 0, 1, "guideF"))
    l += R1.gx(1, r"$1$")
    l += R1.gy(1, r"$1$")
    l.append(rf"\draw[otOrange!85!black,line width=0.9pt,-{{Stealth[length=2mm]}}] {R1.P(0.4, 3.0)} -- {R1.P(0.4, 4.2)};")
    ybas = min(R1.Y(-0.2), 2.2 * -0.2) - 0.35
    l.append(note(R1.X(0.55), ybas, r"$\frac{1}{x}$ sur $]0\,;1]$ :\\non majorée", "noteO"))
    # panneau droit : x sur [0 ; 1[
    ox = 3.55
    R2 = Repere(2.2, 2.2, -0.12, 1.25, -0.2, 1.25)
    l2 = R2.axes()
    l2.append(R2.seg(0, 0, 1, 1, "courbeN"))
    l2.append(R2.rond(1, 1, "otOrange!85!black", 2.4))
    l2.append(R2.hline(1, 0, 1, "guideO"))
    l2.append(R2.vline(1, 0, 1, "guideF"))
    l2 += R2.gx(1, r"$1$")
    l2 += R2.gy(1, r"$1$", OT, trait=False)
    l2.append(note(R2.X(0.55), ybas, r"$x$ sur $[0\,;1[$ : borne\\supérieure $1$ non atteinte", "noteO"))
    l.append(rf"\begin{{scope}}[xshift={ox}cm]")
    l += l2
    l.append(r"\end{scope}")
    return tikz(l)


FIGURES["c_contre_bornes"] = _contre_bornes()


# --- 10. continue mais pas monotone : pas injective
def _injective():
    R = Repere(1.6, 1.55, -0.2, 3.9, -0.2, 2.5)
    f = lambda x: 2.05 - 0.55 * (x - 1.9) ** 2
    l = R.axes()
    l.append(R.courbe(f, 0.25, 3.6))
    k = 1.35
    x1 = 1.9 - math.sqrt((2.05 - k) / 0.55)
    x2 = 1.9 + math.sqrt((2.05 - k) / 0.55)
    l.append(R.hline(k, 0, 3.75, "otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt"))
    for x, t in ((x1, r"$x_1$"), (x2, r"$x_2$")):
        l.append(R.vline(x, 0, k, "guideO"))
        l.append(R.point(x, k, "otOrange!85!black", 2.4))
        l += R.gx(x, t, "c", OT)
    l += R.gy(k, r"$k$", OT, trait=False)
    l.append(note(R.X(1.85), R.Y(-0.2) - 0.45, r"$f$ monte puis descend : la valeur $k$\\est prise deux fois, $f(x_1) = f(x_2)$"))
    return tikz(l)


FIGURES["c_injective"] = _injective()


# --- 12. cordes et tangente
def f_sec(x):
    return 0.35 + 0.25 * x + 0.18 * x ** 2


SEC_A = 1.0


def _secantes():
    R = Repere(1.55, 1.25, -0.2, 3.95, -0.2, 3.6)
    f, a = f_sec, SEC_A
    fp = 0.25 + 0.36 * a
    l = R.axes()
    for xm, op in ((3.4, 35), (2.6, 55), (1.9, 80)):
        p = (f(xm) - f(a)) / (xm - a)
        l.append(R.seg(0.15, f(a) + p * (0.15 - a), 3.75, f(a) + p * (3.75 - a), f"otMuted!{op},line width=0.7pt"))
        l.append(R.point(xm, f(xm), "otMuted", 1.9))
    l.append(R.seg(0.05, f(a) + fp * (0.05 - a), 3.8, f(a) + fp * (3.8 - a), "tang"))
    l.append(R.courbe(f, 0.05, 3.75))
    l.append(R.point(a, f(a), "otNavy", 2.3))
    l.append(R.lab(a - 0.04, f(a) + 0.08, r"$A$", "south east", "otNavy"))
    l.append(R.lab(3.37, f(3.4) + 0.06, r"$M$", "south east", "otMuted"))
    l.append(R.lab(2.95, f(a) + fp * (2.95 - a) - 0.45, r"tangente", "north", "otGreenDark"))
    l += R.gx(a, r"$a$", "c", "otInk")
    l.append(note(R.X(1.9), R.Y(-0.2) - 0.45, r"quand $M$ se rapproche de $A$,\\la corde $(AM)$, de pente $\frac{f(x) - f(a)}{x - a}$,\\pivote vers la tangente"))
    return tikz(l)


FIGURES["c_secantes"] = _secantes()


# --- 13. développement limité à l'ordre 1 : écart courbe / tangente
def f_dl(x):
    return 0.5 + 0.2 * x + 0.35 * x ** 2


DL_A, DL_H = 1.0, 1.6


def _dl1():
    R = Repere(1.65, 0.88, -0.2, 3.75, -0.2, 4.45)
    f, a, h = f_dl, DL_A, DL_H
    fp = 0.2 + 0.7 * a
    l = R.axes()
    l.append(R.seg(0.1, f(a) + fp * (0.1 - a), a + h + 0.15, f(a) + fp * (h + 0.15), "tang"))
    l.append(R.courbe(f, 0.05, a + h + 0.42))
    yt = f(a) + fp * h
    l.append(R.vline(a, 0, f(a), "guideF"))
    l.append(R.vline(a + h, 0, yt, "guideF"))
    l.append(rf"\draw[otOrange!85!black,line width=2.2pt,line cap=butt] {R.P(a + h, yt)} -- {R.P(a + h, f(a + h))};")
    l.append(R.point(a, f(a), "otNavy", 2.2))
    l.append(R.point(a + h, f(a + h), "otNavy", 2.0))
    l.append(R.point(a + h, yt, "otGreenDark", 2.0))
    l.append(R.lab(a + h + 0.07, (yt + f(a + h)) / 2, r"$|h\,\varepsilon(h)|$", "west", OT))
    l.append(R.lab(a + h - 0.05, f(a + h) + 0.06, r"$f(a + h)$", "south east", "otNavy"))
    l.append(R.lab(a + h + 0.07, yt - 0.06, r"$f(a) + f'(a)h$", "north west", "otGreenDark"))
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(a + h, r"$a + h$", "c", "otInk")
    l.append(note(R.X(1.8), R.Y(-0.2) - 0.45, r"en orange, l’écart entre la courbe\\et sa tangente : il est négligeable\\devant $h$ quand $h \to 0$"))
    return tikz(l)


FIGURES["c_dl1"] = _dl1()


# --- 14. fonction de Takagi (continue, dérivable en aucun point)
def takagi(x, K=14):
    s = 0.0
    for k in range(K):
        y = (2 ** k) * x
        s += abs(y - round(y)) / 2 ** k
    return s


def _takagi():
    R = Repere(5.6, 5.6, -0.05, 1.1, -0.05, 0.8)
    l = R.axes()
    n = 4096
    pts = [(k / n, takagi(k / n)) for k in range(n + 1)]
    l.append(R.poly(pts, "otNavy,line width=0.55pt"))
    l += R.gx(0.5, r"$\frac{1}{2}$")
    l += R.gx(1, r"$1$")
    l += R.gy(2 / 3, r"$\frac{2}{3}$")
    l.append(note(R.X(0.5), R.Y(-0.05) - 0.5, r"la fonction de Takagi : continue sur $[0\,;1]$,\\dérivable en aucun point ; des « pointes »\\à toutes les échelles"))
    return tikz(l)


FIGURES["c_takagi"] = _takagi()


# --- 15. point anguleux de |x^2 - 1| en 1
def _anguleux():
    R = Repere(2.6, 1.3, -0.15, 2.05, -0.2, 2.75)
    f = lambda x: abs(x * x - 1)
    l = R.axes()
    l.append(R.seg(0.5, 1.0, 1.0, 0.0, "tang"))
    l.append(R.seg(1.0, 0.0, 1.55, 1.1, "tang"))
    l.append(R.courbe(f, 0, 1.0, n=120))
    l.append(R.courbe(f, 1.0, 1.9, n=120))
    l.append(R.point(1, 0, "otNavy", 2.3))
    l += R.gx(1, r"$1$", "c", "otInk")
    l += R.gy(1, r"$1$")
    l.append(R.lab(0.62, 0.72, r"pente $-2$", "north east", "otGreenDark"))
    l.append(R.lab(1.42, 0.8, r"pente $2$", "north west", "otGreenDark"))
    l.append(R.lab(1.78, f(1.78), r"$y = |x^2 - 1|$", "south east", "otNavy"))
    l.append(note(R.X(1.0), R.Y(-0.2) - 0.45, r"deux demi-tangentes distinctes en $1$ :\\un point anguleux"))
    return tikz(l)


FIGURES["c_anguleux"] = _anguleux()


# --- 16. tangente au graphe de la réciproque de x^3 + x
def f_rec(x):
    return x ** 3 + x


def _reciproque():
    s = 1.42
    R = Repere(s, s, -1.15, 3.2, -1.15, 3.2)
    l = R.axes()
    l.append(R.seg(-1.0, -1.0, 3.05, 3.05, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    ts = [-0.9 + (1.25 + 0.9) * k / 200 for k in range(201)]
    l.append(R.poly([(t, f_rec(t)) for t in ts if -1.1 <= f_rec(t) <= 3.1], "courbeN"))
    l.append(R.poly([(f_rec(t), t) for t in ts if -1.1 <= f_rec(t) <= 3.1], "courbeV"))
    l.append(R.seg(0.75, 2 + 4 * (0.75 - 1), 1.22, 2 + 4 * 0.22, "otOrange!85!black,line width=1pt"))
    l.append(R.seg(2 + 4 * (0.75 - 1), 0.75, 2 + 4 * 0.22, 1.22, "otOrange!85!black,line width=1pt"))
    l.append(R.point(1, 2, "otNavy", 2.3))
    l.append(R.point(2, 1, "otGreenDark", 2.3))
    l.append(R.lab(0.95, 2.05, r"$(1, 2)$", "south east", "otNavy"))
    l.append(R.lab(2.0, 0.86, r"$(2, 1)$", "north", "otGreenDark"))
    l += R.gx(1, r"$1$")
    l += R.gx(2, r"$2$")
    l += R.gy(1, r"$1$")
    l += R.gy(2, r"$2$")
    l.append(R.lab(1.1, 3.0, r"$y = f(x)$", "east", "otNavy"))
    l.append(R.lab(2.62, 1.36, r"$y = f^{-1}(x)$", "south", "otGreenDark"))
    l.append(R.lab(3.05, 3.05, r"$y = x$", "south east", "otMuted"))
    l.append(note(R.X(1.0), R.Y(-1.15) - 0.42, r"$f(x) = x^3 + x$ : en orange, les tangentes\\symétriques, de pentes $4$ et $\frac{1}{4}$"))
    return tikz(l)


FIGURES["c_reciproque"] = _reciproque()


# --- 17. méthode d'Euler pour y' = y, y(0) = 1, n = 4
def euler_points(n):
    h = 1 / n
    pts = [(0.0, 1.0)]
    y = 1.0
    for k in range(n):
        y = y + h * y
        pts.append(((k + 1) * h, y))
    return pts


def _euler():
    R = Repere(5.0, 1.45, -0.06, 1.16, -0.15, 3.05)
    l = R.axes(r"$t$", r"$y$")
    l.append(R.courbe(math.exp, 0, 1.05))
    pts = euler_points(4)
    l.append(R.poly(pts, "otGreenDark,line width=1.1pt"))
    for (t, y) in pts:
        l.append(R.point(t, y, "otGreenDark", 2.0))
    l.append(R.hline(math.e, 0, 1, "guideF"))
    l.append(R.hline(pts[-1][1], 0, 1, "guideV"))
    l.append(R.vline(1, 0, math.e, "guideF"))
    l += R.gy(math.e, r"$\mathrm{e}$", "otNavy", trait=False)
    l += R.gy(pts[-1][1], r"$y_4$", "otGreenDark", trait=False)
    l += R.gy(1, r"$1$")
    for k in range(1, 5):
        l += R.gx(k / 4, [r"$\frac{1}{4}$", r"$\frac{1}{2}$", r"$\frac{3}{4}$", r"$1$"][k - 1])
    l.append(R.lab(0.62, math.exp(0.62) + 0.06, r"$y = \mathrm{e}^t$", "south east", "otNavy"))
    l.append(note(R.X(0.55), R.Y(-0.15) - 0.55, r"$h = \frac{1}{4}$ : sur chaque pas, la ligne brisée\\suit la tangente ; $y_4 = 1{,}25^4 \approx 2{,}44$"))
    return tikz(l), pts


FIGURES["c_euler"], C_EULER_PTS = _euler()


# --- 18. extremums : intérieur, bord, point critique sans extremum
EXT_C = (0.9, 1.9, 3.0)
EXT_S = 1.3


def fp_ext(x):
    return EXT_S * (x - 0.9) * (x - 1.9) * (x - 3) ** 2


def f_ext(x):
    # primitive de fp_ext (calculée avec sympy dans verif_463.py), translatée
    p = x ** 5 / 5 - 11 * x ** 4 / 5 + 917 * x ** 3 / 100 - 1773 * x ** 2 / 100 + 1539 * x / 100
    return 1.0 + EXT_S * (p - 4.414308)


EXT_A, EXT_B = 0.42, 3.7


def _extremum():
    R = Repere(1.55, 1.55, -0.2, 4.0, -0.2, 2.45)
    l = R.axes()
    a, b = EXT_A, EXT_B
    l.append(R.courbe(f_ext, a, b))
    for c, coul in ((0.9, "tang"), (1.9, "tang"), (3.0, "otOrange!85!black,line width=1.1pt")):
        l.append(R.hline(f_ext(c), c - 0.36, c + 0.36, coul))
        l.append(R.point(c, f_ext(c), "otGreenDark" if c < 3 else "otOrange!85!black", 2.2))
    pb = fp_ext(b)
    l.append(R.seg(b - 0.16, f_ext(b) - 0.16 * pb, b + 0.06, f_ext(b) + 0.06 * pb, "otNavy,line width=1.0pt"))
    l.append(R.point(a, f_ext(a), "otNavy", 2.0))
    l.append(R.point(b, f_ext(b), "otNavy", 2.2))
    l.append(R.vline(a, 0, f_ext(a), "guideF"))
    l.append(R.vline(b, 0, f_ext(b), "guideF"))
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    l.append(R.lab(0.9, f_ext(0.9) + 0.07, r"max local", "south", "otGreenDark"))
    l.append(R.lab(1.9, f_ext(1.9) - 0.07, r"min local", "north", "otGreenDark"))
    l.append(R.lab(3.05, f_ext(3.0) + 0.08, r"pas d’extremum", "south east", OT))
    l.append(R.lab(b - 0.08, f_ext(b) + 0.02, r"max sur $[a\,;b]$", "east", "otNavy"))
    l.append(note(R.X(1.95), R.Y(-0.2) - 0.45, r"tangente horizontale aux extremums\\intérieurs ; au bord $b$, le maximum\\n’impose rien à $f'(b)$ ; en orange,\\un point critique sans extremum"))
    return tikz(l)


FIGURES["c_extremum"] = _extremum()


# --- 19. théorème de Rolle
ROLLE_A, ROLLE_B = 0.4, 3.6


def f_rolle(x):
    t = (x - ROLLE_A) / (ROLLE_B - ROLLE_A)
    return 1.2 + 0.65 * math.sin(2 * math.pi * t) + 0.25 * math.sin(math.pi * t)


def rolle_points():
    h = 1e-6
    fp = lambda x: (f_rolle(x + h) - f_rolle(x - h)) / (2 * h)
    res = []
    n = 4000
    for k in range(n):
        x1 = ROLLE_A + (ROLLE_B - ROLLE_A) * k / n
        x2 = ROLLE_A + (ROLLE_B - ROLLE_A) * (k + 1) / n
        if fp(x1) * fp(x2) < 0:
            res.append(bisect(fp, x1, x2))
    return res


def _rolle():
    R = Repere(1.65, 1.45, -0.2, 4.0, -0.2, 2.65)
    a, b = ROLLE_A, ROLLE_B
    l = R.axes()
    l.append(R.hline(f_rolle(a), a, b, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l.append(R.vline(a, 0, f_rolle(a), "guideF"))
    l.append(R.vline(b, 0, f_rolle(b), "guideF"))
    cs = rolle_points()
    for j, c in enumerate(cs):
        l.append(R.hline(f_rolle(c), c - 0.42, c + 0.42, "tang"))
        l.append(R.vline(c, 0, f_rolle(c), "guideV"))
        l += R.gx(c, rf"$c_{j + 1}$", "c", "otGreenDark")
    l.append(R.courbe(f_rolle, a, b))
    for c in cs:
        l.append(R.point(c, f_rolle(c), "otGreenDark", 2.3))
    l.append(R.point(a, f_rolle(a), "otNavy", 2.1))
    l.append(R.point(b, f_rolle(b), "otNavy", 2.1))
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    l.append(note(R.X(2.0), R.Y(-0.2) - 0.45, r"$f(a) = f(b)$ : en au moins un point $c$\\de $]a\,;b[$, la tangente est horizontale"))
    return tikz(l), cs


FIGURES["c_rolle"], C_ROLLE_C = _rolle()


# --- 20. égalité des accroissements finis
TAF_A, TAF_B = 0.3, 3.5


def f_taf(x):
    return 0.3 + 1.4 * x - 0.48 * x ** 2 + 0.06 * x ** 3


def taf_points():
    p = (f_taf(TAF_B) - f_taf(TAF_A)) / (TAF_B - TAF_A)
    h = 1e-6
    g = lambda x: (f_taf(x + h) - f_taf(x - h)) / (2 * h) - p
    res = []
    n = 4000
    for k in range(n):
        x1 = TAF_A + (TAF_B - TAF_A) * k / n
        x2 = TAF_A + (TAF_B - TAF_A) * (k + 1) / n
        if g(x1) * g(x2) < 0:
            res.append(bisect(g, x1, x2))
    return p, res


def _taf():
    R = Repere(1.7, 1.4, -0.2, 3.85, -0.2, 2.75)
    a, b = TAF_A, TAF_B
    p, cs = taf_points()
    l = R.axes()
    l.append(R.seg(a, f_taf(a), b, f_taf(b), "corde"))
    l.append(R.vline(a, 0, f_taf(a), "guideF"))
    l.append(R.vline(b, 0, f_taf(b), "guideF"))
    for c in cs:
        l.append(R.seg(c - 0.75, f_taf(c) - 0.75 * p, c + 0.75, f_taf(c) + 0.75 * p, "tang"))
        l.append(R.vline(c, 0, f_taf(c), "guideV"))
        l += R.gx(c, r"$c$", "c", "otGreenDark")
    l.append(R.courbe(f_taf, a, b))
    for c in cs:
        l.append(R.point(c, f_taf(c), "otGreenDark", 2.3))
    l.append(R.point(a, f_taf(a), "otNavy", 2.1))
    l.append(R.point(b, f_taf(b), "otNavy", 2.1))
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    xm = 2.55
    l.append(R.lab(xm, f_taf(a) + p * (xm - a) - 0.07, r"corde", "north", OT))
    l.append(R.lab(cs[0] + 0.75, f_taf(cs[0]) + 0.75 * p + 0.05, r"tangente", "south", "otGreenDark"))
    l.append(note(R.X(1.9), R.Y(-0.2) - 0.45, r"en $c$, la tangente est parallèle à la corde :\\$f'(c) = \frac{f(b) - f(a)}{b - a}$"))
    return tikz(l), p, cs


FIGURES["c_taf"], C_TAF_P, C_TAF_C = _taf()


# --- 21. fonction lipschitzienne : le cône
LIP_K, LIP_X0 = 0.9, 1.9


def f_lip(x):
    return 1.95 + 0.35 * math.sin(1.7 * x) + 0.08 * math.sin(3.3 * x + 1)


def fp_lip(x):
    return 0.35 * 1.7 * math.cos(1.7 * x) + 0.08 * 3.3 * math.cos(3.3 * x + 1)


def _lipschitz():
    R = Repere(1.55, 0.95, -0.2, 4.1, -0.2, 4.0)
    K, x0 = LIP_K, LIP_X0
    y0 = f_lip(x0)
    xa, xb = 0.15, 3.75
    l = [rf"\fill[otGreen!16] {R.P(xa, y0 - K * (x0 - xa))} -- {R.P(x0, y0)} -- {R.P(xa, y0 + K * (x0 - xa))} -- cycle;",
         rf"\fill[otGreen!16] {R.P(xb, y0 - K * (xb - x0))} -- {R.P(x0, y0)} -- {R.P(xb, y0 + K * (xb - x0))} -- cycle;"]
    l += R.axes()
    for s in (1, -1):
        l.append(R.seg(xa, y0 - s * K * (x0 - xa), xb, y0 + s * K * (xb - x0), "otGreenDark,line width=0.7pt"))
    l.append(R.courbe(f_lip, xa, xb))
    l.append(R.point(x0, y0, "otNavy", 2.3))
    l.append(R.vline(x0, 0, y0, "guideF"))
    l += R.gx(x0, r"$x_0$", "c", "otInk")
    l.append(R.lab(3.2, y0 + K * (3.2 - x0) + 0.14, r"pente $K$", "south east", "otGreenDark"))
    l.append(R.lab(3.2, y0 - K * (3.2 - x0) - 0.14, r"pente $-K$", "north east", "otGreenDark"))
    l.append(note(R.X(1.95), R.Y(-0.2) - 0.45, r"$|f(x) - f(x_0)| \le K|x - x_0|$ : la courbe\\reste dans le cône vert, en tout point $x_0$"))
    return tikz(l)


FIGURES["c_lipschitz"] = _lipschitz()


# --- 22. x^2 sin(1/x) : dérivable, dérivée non continue en 0
def _x2sin():
    l = []
    # panneau haut : f
    R = Repere(8.2, 10.0, -0.37, 0.4, -0.14, 0.155)
    l += R.axes(r"$x$", r"$y = f(x)$")
    for s in (1, -1):
        l.append(R.courbe(lambda x, s=s: s * x * x, -0.35, 0.35, "otOrange!85!black,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    for sgn in (1, -1):
        xs = param_inv(1 / 0.35, 120, 5000)
        pts = [(sgn * x, (sgn * x) ** 2 * math.sin(1 / (sgn * x))) for x in xs]
        pts.reverse()
        l.append(R.poly(pts, "otNavy,line width=0.8pt"))
    l.append(R.point(0, 0, "otGreenDark", 2.3))
    # panneau bas : f'
    dy = -3.45
    R2 = Repere(8.2, 0.75, -0.37, 0.4, -1.75, 1.85, y0=0)
    l.append(rf"\begin{{scope}}[yshift={dy}cm]")
    l += R2.axes(r"$x$", r"$y = f'(x)$")
    for sgn in (1, -1):
        xs = param_inv(1 / 0.35, 90, 6000)
        pts = [(sgn * x, 2 * sgn * x * math.sin(1 / (sgn * x)) - math.cos(1 / (sgn * x))) for x in xs]
        pts.reverse()
        l.append(R2.poly(pts, "otNavy,line width=0.5pt"))
    l.append(R2.point(0, 0, "otGreenDark", 2.6))
    l.append(r"\end{scope}")
    l.append(note(R.X(0.0), dy + R2.Y(-1.75) - 0.45, r"en haut, $f(x) = x^2 \sin\frac{1}{x}$, coincée\\entre $-x^2$ et $x^2$, dérivable en $0$ ;\\en bas, $f'$ oscille près de $0$ :\\$f'(0) = 0$ (en vert), mais $f'$\\n’a pas de limite en $0$"))
    return tikz(l)


FIGURES["c_x2sin"] = _x2sin()


# --- 23. escargot de u_{n+1} = exp(-u_n), u_0 = 1, intervalle stable [1/e ; 1]
OMEGA = bisect(lambda x: math.exp(-x) - x, 0, 1)


def omega_suite(u0=1.0, nb=40):
    u = [u0]
    for _ in range(nb):
        u.append(math.exp(-u[-1]))
    return u


def _omega():
    R = Repere(5.3, 5.3, -0.04, 1.14, -0.04, 1.14)
    f = lambda x: math.exp(-x)
    l = [rf"\fill[otGreen!13] {R.P(1 / math.e, 1 / math.e)} rectangle {R.P(1, 1)};"]
    l += R.axes()
    l.append(R.seg(0, 0, 1.08, 1.08, "otMuted,line width=0.6pt"))
    l.append(R.courbe(f, 0, 1.08))
    u = omega_suite(1.0, 10)
    chem = [R.P(u[0], 0)]
    for k in range(9):
        chem.append(R.P(u[k], u[k + 1]))
        chem.append(R.P(u[k + 1], u[k + 1]))
    l.append(rf"\draw[chemin] {' -- '.join(chem)};")
    for k in (1, 2):
        l.append(R.vline(u[k], 0, min(u[k], u[k + 1]), "guideF"))
    for k, anc in ((0, "north"), (1, "north"), (2, "north")):
        l.append(R.point(u[k], 0, "otGreenDark", 1.9))
        l.append(R.lab(u[k], -0.02, rf"$u_{k}$", anc, "otGreenDark"))
    l.append(R.point(OMEGA, OMEGA, "otNavy", 2.3))
    l.append(R.vline(OMEGA, 0, OMEGA, "otNavy,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt"))
    l.append(R.point(OMEGA, 0, "otNavy", 1.9))
    l.append(R.lab(OMEGA, -0.02, r"$\Omega$", "north", "otNavy"))
    l += R.gy(1 / math.e, r"$\frac{1}{\mathrm{e}}$")
    l += R.gy(1, r"$1$")
    l.append(R.lab(0.12, f(0.12) + 0.02, r"$y = \mathrm{e}^{-x}$", "south west", "otNavy"))
    l.append(R.lab(0.9, 0.86, r"$y = x$", "north west", "otMuted"))
    l.append(note(R.X(0.55), R.Y(-0.04) - 0.55, r"en vert pâle, le carré $I \times I$,\\avec $I = [\frac{1}{\mathrm{e}}\,;1]$ stable ; les termes\\tournent autour de $\Omega$ en s’en rapprochant"))
    return tikz(l), u


FIGURES["c_omega"], C_OMEGA_U = _omega()


# --- 24. trois vitesses de convergence (décimales exactes)
def vitesses_donnees(nmax=12):
    from fractions import Fraction
    import decimal
    decimal.getcontext().prec = 80
    D = decimal.Decimal
    # lente : u_{n+1} = u_n - u_n^2, u_0 = 1/2, limite 0
    u = Fraction(1, 2)
    lente = []
    for n in range(nmax + 1):
        lente.append((n, -math.log10(float(u))))
        u = u - u * u
    # géométrique : u_{n+1} = exp(-u_n), u_0 = 1, limite Omega (80 chiffres)
    om = D("0.5")
    for _ in range(400):
        om = om - ((-om).exp() - om) / (-(-om).exp() - 1)
    v = D(1)
    geo = []
    for n in range(nmax + 1):
        geo.append((n, -float((v - om).copy_abs().log10())))
        v = (-v).exp()
    # quadratique : Newton pour x^3 + x - 1, x_0 = 1
    al = D("0.68")
    for _ in range(200):
        al = al - (al ** 3 + al - 1) / (3 * al ** 2 + 1)
    w = D(1)
    quad = []
    for n in range(nmax + 1):
        e = (w - al).copy_abs()
        if e == 0:
            break
        quad.append((n, -float(e.log10())))
        w = w - (w ** 3 + w - 1) / (3 * w ** 2 + 1)
    return lente, geo, quad


def _vitesses():
    lente, geo, quad = vitesses_donnees(12)
    R = Repere(0.43, 0.205, -0.5, 12.9, -0.8, 21.5)
    l = R.axes(r"$n$", "")
    for y in (5, 10, 15, 20):
        l.append(R.hline(y, 0, 12.4, "otRule,line width=0.4pt"))
        l += R.gy(y, rf"${y}$")
    for x in (4, 8, 12):
        l += R.gx(x, rf"${x}$")
    q = [p for p in quad if p[1] <= 21]
    for pts, coul in ((lente, "otOrange!85!black"), (geo, "otNavy"), (q, "otGreenDark")):
        l.append(R.poly(pts, f"{coul},line width=0.8pt"))
        for (x, y) in pts:
            l.append(R.point(x, y, coul, 1.8))
    l.append(rf"\node[noteF,anchor=south west] at {R.P(0.15, 21.5)} {{décimales exactes}};")
    l += legende(0.3, R.Y(-0.8) - 0.5, [("otGreenDark", r"Newton : quadratique"),
                                         ("otNavy", r"$u_{n+1} = \mathrm{e}^{-u_n}$ : géométrique"),
                                         ("otOrange!85!black", r"$u_{n+1} = u_n - u_n^2$ : lente")])
    return tikz(l), (lente, geo, quad)


FIGURES["c_vitesses"], C_VITESSES = _vitesses()


# --- 25. méthode de Newton : tangentes successives pour x^3 + x - 1, x_0 = 1
def newton_cub(x0=1.0, nb=4):
    xs = [x0]
    for _ in range(nb):
        x = xs[-1]
        xs.append(x - f_cub(x) / (3 * x * x + 1))
    return xs


def _newton():
    R = Repere(9.6, 2.6, 0.42, 1.1, -0.48, 1.12, x0=0.42, y0=0.0)
    l = R.axes()
    l.append(R.courbe(f_cub, 0.45, 1.05))
    xs = newton_cub(1.0, 3)
    for k in range(2):
        x = xs[k]
        l.append(R.vline(x, 0, f_cub(x), "guideF"))
        l.append(R.seg(x, f_cub(x), xs[k + 1], 0, "tang"))
        l.append(R.point(x, f_cub(x), "otNavy", 2.0))
    for k in range(3):
        l.append(R.point(xs[k], 0, "otGreenDark", 2.0))
        l.append(R.lab(xs[k], -0.06, rf"$x_{k}$", "north", "otGreenDark"))
    l.append(R.lab(ALPHA_CUB - 0.004, 0.05, r"$\alpha$", "south east", "otNavy"))
    l.append(R.lab(0.62, f_cub(0.62) - 0.03, r"$y = f(x)$", "north west", "otNavy"))
    l.append(note(R.X(0.75), R.Y(-0.48) - 0.45, r"on suit la tangente jusqu’à l’axe :\\$x_0 = 1$, $x_1 = 0{,}75$, $x_2 \approx 0{,}686$,\\puis $\alpha \approx 0{,}682$"))
    return tikz(l), xs


FIGURES["c_newton"], C_NEWTON_X = _newton()


# --- 26. e^{it} : Rolle en défaut pour une fonction complexe
def _cercle():
    r = 1.75
    l = [rf"\draw[axe] (-2.4,0) -- (2.6,0);", rf"\draw[axe] (0,-2.3) -- (0,2.45);"]
    l.append(rf"\draw[otNavy,line width=1.1pt] (0,0) circle ({r});")
    for k in range(8):
        t = k * math.pi / 4
        x, y = r * math.cos(t), r * math.sin(t)
        vx, vy = -math.sin(t) * 0.75, math.cos(t) * 0.75
        l.append(rf"\draw[vecV] ({_n(x)},{_n(y)}) -- ({_n(x + vx)},{_n(y + vy)});")
        l.append(rf"\fill[otNavy] ({_n(x)},{_n(y)}) circle (1.9pt);")
    l.append(lab(r + 0.08, -0.08, r"$f(0) = f(2\pi)$", "north west", "otNavy"))
    l.append(note(0.1, -2.45, r"$f(t) = \mathrm{e}^{\mathrm{i}t}$ : en vert, les vitesses\\$f'(t) = \mathrm{i}\,\mathrm{e}^{\mathrm{i}t}$, de module $1$ :\\$f'$ ne s’annule jamais"))
    return tikz(l)


FIGURES["c_cercle"] = _cercle()


# --- 27. définition de la convexité : arc sous la corde
def f_cvx(x):
    return 0.45 + 0.3 * (x - 1.55) ** 2


CVX_X, CVX_Y, CVX_L = 0.45, 3.25, 0.4


def _convexe():
    R = Repere(1.9, 1.75, -0.15, 3.55, -0.2, 2.15)
    x, y, lam = CVX_X, CVX_Y, CVX_L
    z = (1 - lam) * x + lam * y
    yc = (1 - lam) * f_cvx(x) + lam * f_cvx(y)
    l = R.axes()
    l.append(R.courbe(f_cvx, 0.1, 3.4))
    l.append(R.seg(x, f_cvx(x), y, f_cvx(y), "corde"))
    for t in (x, y):
        l.append(R.vline(t, 0, f_cvx(t), "guideF"))
        l.append(R.point(t, f_cvx(t), "otNavy", 2.1))
    l.append(R.vline(z, 0, yc, "guideF"))
    l.append(rf"\draw[otGreenDark,line width=1.8pt,line cap=butt] {R.P(z, f_cvx(z))} -- {R.P(z, yc)};")
    l.append(R.point(z, yc, "otOrange!85!black", 2.3))
    l.append(R.point(z, f_cvx(z), "otNavy", 2.3))
    l += R.gx(x, r"$x$", "c", "otInk")
    l += R.gx(y, r"$y$", "c", "otInk")
    l += R.gx(z, r"$(1 - \lambda)x + \lambda y$", "c", "otInk")
    l.append(R.lab(z + 0.05, yc + 0.04, r"sur la corde", "south east", OT))
    l.append(R.lab(z + 0.06, f_cvx(z) - 0.03, r"sur la courbe", "north west", "otNavy"))
    l.append(note(R.X(1.75), R.Y(-0.2) - 0.55, r"la courbe d’une fonction convexe est sous\\chacune de ses cordes (écart en vert)"))
    return tikz(l)


FIGURES["c_convexe"] = _convexe()


# --- 28. inégalité de Jensen avec trois points
JEN_X = (0.3, 1.0, 3.2)
JEN_L = (0.3, 0.2, 0.5)


def f_jen(x):
    return 0.35 + 0.28 * (x - 1.25) ** 2


def _jensen():
    R = Repere(1.85, 1.75, -0.15, 3.55, -0.2, 1.95)
    xs, ls = JEN_X, JEN_L
    pts = [(t, f_jen(t)) for t in xs]
    gx = sum(a * t for a, t in zip(ls, xs))
    gy = sum(a * f_jen(t) for a, t in zip(ls, xs))
    l = [rf"\fill[otOrange!12] {R.P(*pts[0])} -- {R.P(*pts[1])} -- {R.P(*pts[2])} -- cycle;"]
    l += R.axes()
    l.append(R.courbe(f_jen, 0.1, 3.35))
    l.append(rf"\draw[otOrange!85!black,line width=0.7pt] {R.P(*pts[0])} -- {R.P(*pts[1])} -- {R.P(*pts[2])} -- cycle;")
    for k, (t, v) in enumerate(pts):
        l.append(R.vline(t, 0, v, "guideF"))
        l.append(R.point(t, v, "otNavy", 2.1))
        l += R.gx(t, rf"$x_{k + 1}$", "c", "otInk")
    l.append(R.vline(gx, 0, gy, "guideF"))
    l.append(rf"\draw[otGreenDark,line width=1.8pt,line cap=butt] {R.P(gx, f_jen(gx))} -- {R.P(gx, gy)};")
    l.append(R.point(gx, gy, "otOrange!85!black", 2.4))
    l.append(R.point(gx, f_jen(gx), "otNavy", 2.3))
    l += R.gx(gx, r"$\sum \lambda_i x_i$", "c", "otInk")
    l.append(note(R.X(1.75), R.Y(-0.2) - 0.55, r"poids $0{,}3$, $0{,}2$, $0{,}5$ : le point orange,\\de coordonnées $\sum \lambda_i x_i$ et $\sum \lambda_i f(x_i)$,\\est au-dessus de la courbe"))
    return tikz(l), (gx, gy)


FIGURES["c_jensen"], C_JENSEN_G = _jensen()


# --- 29. lemme des trois pentes
PEN_X = (0.45, 1.6, 3.0)


def f_pen(x):
    return 0.3 + 0.22 * x ** 2


def _pentes():
    R = Repere(1.85, 0.85, -0.15, 3.55, -0.2, 3.0)
    x, y, z = PEN_X
    P = [(t, f_pen(t)) for t in (x, y, z)]
    l = R.axes()
    l.append(R.courbe(f_pen, 0.1, 3.42))
    l.append(rf"\draw[otOrange!85!black,line width=1pt] {R.P(*P[0])} -- {R.P(*P[1])};")
    l.append(rf"\draw[otNavy!60,line width=1pt] {R.P(*P[0])} -- {R.P(*P[2])};")
    l.append(rf"\draw[otGreenDark,line width=1pt] {R.P(*P[1])} -- {R.P(*P[2])};")
    for k, (t, v) in enumerate(P):
        l.append(R.vline(t, 0, v, "guideF"))
        l.append(R.point(t, v, "otNavy", 2.1))
    l += R.gx(x, r"$x$", "c", "otInk")
    l += R.gx(y, r"$y$", "c", "otInk")
    l += R.gx(z, r"$z$", "c", "otInk")
    l += legende(0.35, R.Y(-0.2) - 0.55, [("otOrange!85!black", r"corde de $x$ à $y$, de pente $p_1$"),
                                           ("otNavy!60", r"corde de $x$ à $z$, de pente $p_2$"),
                                           ("otGreenDark", r"corde de $y$ à $z$, de pente $p_3$")])
    l.append(note(R.X(1.75), R.Y(-0.2) - 1.75, r"pour une fonction convexe : $p_1 \le p_2 \le p_3$"))
    return tikz(l)


FIGURES["c_pentes"] = _pentes()


# --- 30. position par rapport à une sécante
SECA_X, SECA_Y = 1.0, 2.3


def f_seca(x):
    return 0.35 + 0.32 * (x - 1.5) ** 2


def _secante():
    R = Repere(1.75, 1.6, -0.15, 3.65, -0.2, 2.2)
    x, y = SECA_X, SECA_Y
    p = (f_seca(y) - f_seca(x)) / (y - x)
    D = lambda t: f_seca(x) + p * (t - x)
    l = R.axes()
    l.append(R.seg(0.05, D(0.05), 3.45, D(3.45), "corde"))
    l.append(R.courbe(f_seca, 0.05, x, "courbeV"))
    l.append(R.courbe(f_seca, y, 3.45, "courbeV"))
    l.append(R.courbe(f_seca, x, y, "courbeN"))
    for t in (x, y):
        l.append(R.vline(t, 0, f_seca(t), "guideF"))
        l.append(R.point(t, f_seca(t), "otNavy", 2.1))
    l += R.gx(x, r"$x$", "c", "otInk")
    l += R.gx(y, r"$y$", "c", "otInk")
    l.append(R.lab(3.42, D(3.42) - 0.04, r"$D$", "north west", OT))
    l.append(note(R.X(1.75), R.Y(-0.2) - 0.45, r"entre $x$ et $y$, la courbe est sous\\la sécante $D$ ; en dehors (en vert),\\elle est au-dessus"))
    return tikz(l)


FIGURES["c_secante"] = _secante()


# --- 31. tangentes sous la courbe d'une fonction convexe
def f_tg(x):
    return 0.3 + 0.12 * math.exp(0.95 * x)


def _tangentes():
    R = Repere(1.75, 1.05, -0.15, 3.6, -0.6, 2.75)
    l = R.axes()
    for a in (0.6, 1.8, 2.85):
        p = 0.12 * 0.95 * math.exp(0.95 * a)
        w = 0.95 if a < 2.5 else 0.6
        l.append(R.seg(a - w, f_tg(a) - w * p, a + w, f_tg(a) + w * p, "tang"))
        l.append(R.point(a, f_tg(a), "otGreenDark", 2.1))
    l.append(R.courbe(f_tg, 0.05, 3.45))
    l.append(note(R.X(1.75), R.Y(-0.6) - 0.4, r"une fonction convexe dérivable est\\au-dessus de ses tangentes,\\dont la pente $f'$ augmente"))
    return tikz(l)


FIGURES["c_tangentes"] = _tangentes()


# ======================================================================= EXERCICES
# --- n1 : x^2 en 2, bande epsilon = 1 (énoncé), puis delta = 1/5 (corrigé)
N1_EPS = 1.0
N1_DELTA = min(1.0, N1_EPS / 5)


def _n1_eps(corrige):
    R = Repere(2.15, 0.62, -0.15, 2.85, -0.25, 7.3)
    e, d = N1_EPS, N1_DELTA
    l = [rf"\fill[otOrange!13] {R.P(0, 4 - e)} rectangle {R.P(2.7, 4 + e)};"]
    if corrige:
        l.append(rf"\fill[otGreen!15] {R.P(2 - d, 0)} rectangle {R.P(2 + d, 7.0)};")
    l += R.axes()
    l.append(R.hline(4 + e, 0, 2.7, "guideO"))
    l.append(R.hline(4 - e, 0, 2.7, "guideO"))
    l.append(R.hline(4, 0, 2, "guideF"))
    l.append(R.vline(2, 0, 4, "guideF"))
    l.append(R.courbe(lambda x: x * x, 0.8, 2.62))
    if corrige:
        l.append(R.vline(2 - d, 0, 7.0, "guideV"))
        l.append(R.vline(2 + d, 0, 7.0, "guideV"))
        l.append(R.courbe(lambda x: x * x, 2 - d, 2 + d, "courbeV"))
        l += R.gx(2 - d, r"$1{,}8$", "g", "otGreenDark")
        l += R.gx(2 + d, r"$2{,}2$", "d", "otGreenDark")
    l.append(R.point(2, 4, "otNavy", 2.3))
    l += R.gx(2, r"$2$", "c", "otInk")
    l += R.gx(1, r"$1$")
    l += R.gy(4 + e, r"$5$", OT, trait=False)
    l += R.gy(4, r"$4$", "otInk", trait=False)
    l += R.gy(4 - e, r"$3$", OT, trait=False)
    l += R.gy(1, r"$1$")
    l.append(R.lab(1.0, 1.05, r"$y = x^2$", "south east", "otNavy"))
    if corrige:
        txt = r"$\delta = \frac{1}{5}$ : pour $|x - 2| \le \delta$, la courbe\\(en vert) reste dans la bande $3 \le y \le 5$"
    else:
        txt = r"en orange, la bande $4 - \varepsilon \le y \le 4 + \varepsilon$\\pour $\varepsilon = 1$ : quel $\delta$ choisir ?"
    l.append(note(R.X(1.35), R.Y(-0.25) - 0.45, txt))
    return tikz(l)


FIGURES["n1_eps_e"] = _n1_eps(False)
FIGURES["n1_eps_c"] = _n1_eps(True)


# --- n1 : f(x) = x floor(1/x), encadrée par y = 1 et y = 1 - x
def f_n1(x):
    return x * math.floor(1 / x)


def n1_morceaux(kmax=40):
    """Morceaux affines de f : liste (x_exclu, x_inclus, pente k) pour x > 0 et x < 0."""
    pos = [(1 / (k + 1), 1 / k, k) for k in range(1, kmax + 1)]
    neg = [(-1 / (k - 1), -1 / k, -k) for k in range(2, kmax + 1)]
    return pos, neg


def _n1_saw():
    R = Repere(2.75, 2.0, -1.12, 1.22, -0.2, 2.25)
    l = R.axes()
    l.append(R.seg(-1.1, 1, 1.1, 1, "otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt"))
    l.append(R.seg(-1.1, 2.1, 1.0, 0.0, "otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt"))
    pos, neg = n1_morceaux(40)
    for (a, b, k) in pos + neg:
        l.append(R.seg(a, k * a, b, k * b, "otNavy,line width=1.0pt"))
    # x > 1 : f = 0 ; x <= -1 : f = -x
    l.append(R.seg(1.0, 0.0, 1.1, 0.0, "otNavy,line width=1.0pt"))
    l.append(R.seg(-1.1, 1.1, -1.0, 1.0, "otNavy,line width=1.0pt"))
    for (a, b, k) in pos[:3] + neg[:2]:
        l.append(R.rond(a, k * a, "otNavy", 1.8))
        l.append(R.point(b, k * b, "otNavy", 1.8))
    l.append(R.rond(1.0, 0.0, "otNavy", 1.8))
    l.append(R.point(-1.0, 1.0, "otNavy", 1.8))
    l.append(R.point(0.5, 1.0, "otOrange!85!black", 2.3))
    l.append(R.rond(0.5, 0.5, "otOrange!85!black", 2.3))
    l.append(R.point(0, 1, "otGreenDark", 2.6))
    l += R.gx(-1, r"$-1$")
    l += R.gx(0.5, r"$\frac{1}{2}$")
    l += R.gx(1, r"$1$")
    l += R.gy(2, r"$2$", cote="d")
    l.append(R.lab(-0.62, 1.62, r"$y = 1 - x$", "south west", "otGreenDark"))
    l.append(note(R.X(0.0), R.Y(-0.2) - 0.45, r"$f$ est coincée entre $y = 1$ et $y = 1 - x$\\(en vert) : prolongement $f(0) = 1$ ;\\en $\frac{1}{2}$ (orange) : limite à gauche $1$,\\limite à droite $\frac{1}{2}$"))
    return tikz(l)


FIGURES["n1_saw"] = _n1_saw()


# --- n1 : g(x) = floor(x) + sqrt(x - floor(x)), continue
def g_n1(x):
    n = math.floor(x)
    return n + math.sqrt(x - n)


def _n1_g():
    s = 1.35
    R = Repere(s, s, -1.25, 3.35, -1.25, 3.35)
    l = R.axes()
    for n in range(-1, 3):
        l.append(R.seg(n, n, n + 1, n, "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.6pt"))
    for n in range(-1, 3):
        l.append(R.courbe(lambda x, n=n: n + math.sqrt(max(x - n, 0.0)), n, n + 1, "courbeN", n=120))
    for n in range(-1, 4):
        l.append(R.point(n, n, "otGreenDark", 2.4))
    for n in (1, 2, 3):
        l += R.gx(n, rf"${n}$")
    l += R.gx(-1, r"$-1$", "g")
    for n in (1, 2, 3):
        l += R.gy(n, rf"${n}$")
    l.append(R.lab(2.45, g_n1(2.45) + 0.05, r"$y = g(x)$", "south east", "otNavy"))
    l.append(note(R.X(1.05), R.Y(-1.25) - 0.42, r"chaque arc de racine carrée part de $(n, n)$\\et arrive en $(n + 1, n + 1)$ : pas de saut\\(points verts) ; en pointillés, $y = \lfloor x \rfloor$"))
    return tikz(l)


FIGURES["n1_g"] = _n1_g()


# --- n2 : h(x) = 1/(1 + x^2) et l'intervalle ]-1 ; 2]
def h_n2(x):
    return 1 / (1 + x * x)


def _n2_h(corrige):
    R = Repere(1.12, 2.6, -2.35, 2.95, -0.2, 1.3)
    l = R.axes()
    l.append(R.courbe(h_n2, -2.2, 2.75))
    l.append(rf"\draw[otNavy,line width=3pt,line cap=butt,opacity=0.8] {R.P(-1, 0)} -- {R.P(2, 0)};")
    l.append(R.rond(-1, 0, "otNavy", 2.4))
    l.append(R.point(2, 0, "otNavy", 2.4))
    l += R.gx(-1, r"$-1$", "c", "otInk", trait=False)
    l += R.gx(2, r"$2$", "c", "otInk", trait=False)
    l += R.gx(1, r"$1$")
    if corrige:
        l.append(R.courbe(h_n2, -1, 2, "courbeV"))
        l.append(rf"\draw[otGreen,line width=3.4pt,line cap=butt,opacity=0.85] {R.P(0, 0.2)} -- {R.P(0, 1)};")
        l.append(R.hline(0.2, 0, 2, "guideV"))
        l.append(R.vline(2, 0, 0.2, "guideF"))
        l.append(R.vline(-1, 0, 0.5, "guideF"))
        l.append(R.rond(-1, 0.5, "otGreenDark", 2.2))
        l.append(R.point(2, 0.2, "otGreenDark", 2.2))
        l.append(R.point(0, 1, "otGreenDark", 2.2))
        l += R.gy(0.2, r"$\frac{1}{5}$", "otGreenDark", trait=False, cote="g")
        l += R.gy(0.5, r"$\frac{1}{2}$", trait=False, cote="d")
        l.append(R.lab(0.06, 1.03, r"$1$", "south west", "otGreenDark"))
        txt = r"en vert, la courbe au-dessus de $]-1\,;2]$\\et son image : le segment $[\frac{1}{5}\,;1]$"
    else:
        l.append(R.lab(0.06, 1.03, r"$1$", "south west", "otMuted"))
        txt = r"courbe de $h$ ; en bleu sur l’axe,\\l’intervalle $]-1\,;2]$"
    l.append(R.lab(-1.05, 0.85, r"$y = h(x)$", "south east", "otNavy"))
    l.append(note(R.X(0.3), R.Y(-0.2) - 0.45, txt))
    return tikz(l)


FIGURES["n2_h_e"] = _n2_h(False)
FIGURES["n2_h_c"] = _n2_h(True)


# --- n2 : point fixe d'une fonction continue de [0 ; 1] dans [0 ; 1], et contre-exemple
def f_n2(x):
    return 0.15 + 0.7 * (1 - x) ** 2 + 0.25 * x


N2_C = bisect(lambda x: f_n2(x) - x, 0, 1)


def _n2_pf():
    s = 2.55
    l = []
    for ox, cas in ((0.0, 1), (3.35, 2)):
        R = Repere(s, s, -0.08, 1.16, -0.08, 1.16)
        sl = R.axes()
        sl.append(rf"\draw[otRule,line width=0.6pt] {R.P(0, 0)} rectangle {R.P(1, 1)};")
        sl.append(R.seg(0, 0, 1.05, 1.05, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
        sl += R.gx(1, r"$1$")
        sl += R.gy(1, r"$1$")
        if cas == 1:
            sl.append(R.courbe(f_n2, 0, 1))
            sl.append(R.vline(N2_C, 0, N2_C, "guideV"))
            sl.append(R.point(N2_C, N2_C, "otGreenDark", 2.6))
            sl += R.gx(N2_C, r"$c$", "c", "otGreenDark", trait=False)
            sl.append(note(R.X(0.5), R.Y(-0.08) - 0.42, r"la courbe passe de\\$y \ge x$ à $y \le x$ :\\point fixe $c$ (vert)", "noteF"))
        else:
            sl.append(R.seg(0, 0.5, 1, 1, "otOrange!85!black,line width=1.2pt"))
            sl.append(R.rond(1, 1, "otOrange!85!black", 2.6))
            sl.append(R.point(0, 0.5, "otOrange!85!black", 2.0))
            sl.append(note(R.X(0.5), R.Y(-0.08) - 0.42, r"$x \mapsto \frac{1 + x}{2}$ sur $[0\,;1[$ :\\la courbe s’échappe par\\le coin $(1, 1)$, exclu", "noteO"))
        l.append(rf"\begin{{scope}}[xshift={ox}cm]")
        l += sl
        l.append(r"\end{scope}")
    return tikz(l)


FIGURES["n2_pf"] = _n2_pf()


# --- n3 : point anguleux de sqrt(x^2 + x^4) en 0
def _n3_ang():
    R = Repere(2.35, 1.5, -1.35, 1.4, -0.2, 2.1)
    f = lambda x: abs(x) * math.sqrt(1 + x * x)
    l = R.axes()
    l.append(R.seg(0, 0, 0.95, 0.95, "tang"))
    l.append(R.seg(0, 0, -0.95, 0.95, "tang"))
    l.append(R.courbe(f, -1.2, 1.2))
    l.append(R.point(0, 0, "otNavy", 2.4))
    l.append(R.lab(0.62, 0.5, r"pente $1$", "north west", "otGreenDark"))
    l.append(R.lab(-0.62, 0.5, r"pente $-1$", "north east", "otGreenDark"))
    l += R.gx(1, r"$1$")
    l += R.gx(-1, r"$-1$")
    l.append(note(R.X(0), R.Y(-0.2) - 0.45, r"$f(x) = |x|\sqrt{1 + x^2}$ : deux demi-tangentes\\de pentes $-1$ et $1$ en $0$"))
    return tikz(l)


FIGURES["n3_ang"] = _n3_ang()


# --- n3 : raccord C^2 de ln(1 + x) et x - x^2/2
def _n3_raccord():
    R = Repere(1.55, 1.15, -1.3, 2.6, -2.0, 1.45)
    l = R.axes()
    l.append(R.seg(-1.0, -1.0, 1.25, 1.25, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l.append(R.courbe(lambda x: math.log(1 + x), 0, 2.45))
    l.append(R.courbe(lambda x: x - x * x / 2, -1.2, 0, "courbeV"))
    l.append(R.point(0, 0, "otNavy", 2.3))
    l += R.gx(1, r"$1$")
    l += R.gx(2, r"$2$")
    l += R.gy(1, r"$1$", cote="g")
    l.append(R.lab(-1.02, -0.95, r"$y = x$", "south east", "otMuted"))
    l += legende(0.25, R.Y(-2.0) - 0.4, [("otNavy", r"$y = \ln(1 + x)$ pour $x \ge 0$"),
                                          ("otGreenDark", r"$y = x - \frac{x^2}{2}$ pour $x < 0$")], dy=0.5)
    l.append(note(R.X(0.65), R.Y(-2.0) - 1.35, r"avec $b = 1$ et $a = -\frac{1}{2}$, les deux arcs\\ont même tangente $y = x$ et même\\dérivée seconde $-1$ en $0$"))
    return tikz(l)


FIGURES["n3_raccord"] = _n3_raccord()


# --- n3 : position du mobile p(t) = t^3 - 6t^2 + 9t
def p_n3(t):
    return t ** 3 - 6 * t ** 2 + 9 * t


N3_T = (2 - 2 * math.sqrt(3) / 3, 2 + 2 * math.sqrt(3) / 3)


def _n3_p(corrige):
    R = Repere(1.42, 0.82, -0.2, 4.35, -0.2, 4.75)
    l = R.axes(r"$t$", r"$p$")
    if corrige:
        l.append(R.seg(0, 0, 4, 4, "corde"))
        for t in N3_T:
            l.append(R.seg(t - 0.55, p_n3(t) - 0.55, t + 0.55, p_n3(t) + 0.55, "tang"))
            l.append(R.vline(t, 0, p_n3(t), "guideV"))
    l.append(R.courbe(p_n3, 0, 4))
    l.append(R.point(0, 0, "otNavy", 2.2))
    l.append(R.point(4, 4, "otNavy", 2.2))
    for t in (1, 2, 3, 4):
        l += R.gx(t, rf"${t}$")
    l += R.gy(4, r"$4$")
    l += R.gy(2, r"$2$")
    if corrige:
        for k, t in enumerate(N3_T):
            l.append(R.point(t, p_n3(t), "otGreenDark", 2.3))
            l.append(R.lab(t, -0.45, rf"$t_{k + 1}$", "north", "otGreenDark"))
        txt = r"corde de pente $1$ (orange) ; en $t_1$ et $t_2$,\\tangentes parallèles à la corde (vert)"
    else:
        txt = r"position $p(t)$ du mobile (en mètres)\\pour $t \in [0\,;4]$ (en secondes)"
    l.append(note(R.X(2.0), R.Y(-0.2) - (0.75 if corrige else 0.45), txt))
    return tikz(l)


FIGURES["n3_p_e"] = _n3_p(False)
FIGURES["n3_p_c"] = _n3_p(True)


# --- n4 : corde et arc sur le cercle unité
N4_A, N4_B = 0.45, 2.35


def _n4_cercle():
    r = 2.0
    a, b = N4_A, N4_B
    l = [r"\draw[axe] (-2.5,0) -- (2.6,0);", r"\draw[axe] (0,-2.35) -- (0,2.5);"]
    l.append(rf"\draw[otNavy,line width=0.9pt] (0,0) circle ({r});")
    l.append(rf"\draw[otGreenDark,line width=2.2pt] ({_n(r * math.cos(a))},{_n(r * math.sin(a))}) arc[start angle={_n(math.degrees(a))},end angle={_n(math.degrees(b))},radius={r}];")
    A = (r * math.cos(a), r * math.sin(a))
    B = (r * math.cos(b), r * math.sin(b))
    l.append(rf"\draw[otOrange!85!black,line width=1.2pt] ({_n(A[0])},{_n(A[1])}) -- ({_n(B[0])},{_n(B[1])});")
    l.append(rf"\fill[otNavy] ({_n(A[0])},{_n(A[1])}) circle (2.3pt);")
    l.append(rf"\fill[otNavy] ({_n(B[0])},{_n(B[1])}) circle (2.3pt);")
    l.append(lab(A[0] + 0.1, A[1], r"$A$", "west", "otNavy"))
    l.append(lab(B[0] - 0.1, B[1], r"$B$", "east", "otNavy"))
    l.append(lab(0.1, -0.1, r"$O$", "north west", "otMuted"))
    l.append(note(0.05, -2.5, r"$A = \mathrm{e}^{\mathrm{i}a}$, $B = \mathrm{e}^{\mathrm{i}b}$ : la corde $AB$ (orange)\\est plus courte que l’arc (vert),\\de longueur $|b - a|$"))
    return tikz(l)


FIGURES["n4_cercle"] = _n4_cercle()


# --- n4 : escalier de u_{n+1} = ln(2 + u_n), u_0 = 1 (zoom près du point fixe)
N4_ALPHA = bisect(lambda x: math.log(2 + x) - x, 1, 2)


def n4_suite(nb=8):
    u = [1.0]
    for _ in range(nb):
        u.append(math.log(2 + u[-1]))
    return u


def _n4_escalier():
    R = Repere(24.0, 24.0, 0.975, 1.225, 0.975, 1.225, x0=0.975, y0=0.975)
    f = lambda x: math.log(2 + x)
    l = R.axes()
    l.append(R.seg(0.98, 0.98, 1.21, 1.21, "otMuted,line width=0.6pt"))
    l.append(R.courbe(f, 0.98, 1.21))
    u = n4_suite(6)
    chem = [R.P(u[0], 0.975)]
    for k in range(6):
        chem.append(R.P(u[k], u[k + 1]))
        chem.append(R.P(u[k + 1], u[k + 1]))
    l.append(rf"\draw[chemin] {' -- '.join(chem)};")
    for k in (1, 2):
        l.append(R.vline(u[k], 0.975, u[k], "guideF"))
    for k in range(3):
        l.append(R.point(u[k], 0.975, "otGreenDark", 1.9))
        l.append(R.lab(u[k], 0.972, rf"$u_{k}$", "north", "otGreenDark"))
    l.append(R.point(N4_ALPHA, N4_ALPHA, "otNavy", 2.3))
    l.append(R.vline(N4_ALPHA, 0.975, N4_ALPHA, "otNavy,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt"))
    l.append(R.lab(N4_ALPHA + 0.004, 0.972, r"$\alpha$", "north west", "otNavy"))
    l.append(note(R.X(1.1), R.Y(0.975) - 0.75, r"courbe de $y = \ln(2 + x)$ et droite\\$y = x$ (gris), zoom près de $\alpha \approx 1{,}146$ :\\un escalier ; l’écart est divisé\\par environ $3$ à chaque pas"))
    return tikz(l), u


FIGURES["n4_escalier"], N4_U = _n4_escalier()


# --- n5 : x 1_Q, continue seulement en 0
def _n5_dirichlet():
    R = Repere(2.0, 2.0, -1.3, 1.35, -1.25, 1.45)
    l = R.axes()
    for k in range(-60, 61):
        x = k / 40
        if abs(x) > 1.22:
            continue
        l.append(R.point(x, x, "otNavy", 0.9))
        l.append(R.point(x + 1 / 80, 0, "otOrange!85!black", 0.9))
    l.append(R.vline(1, 0, 1, "guideF"))
    l.append(R.rond(1, 1, "otNavy", 2.6))
    l.append(R.rond(1, 0, "otOrange!85!black", 2.6))
    l.append(R.lab(1.05, 1.0, r"$g(r_n) \to a$", "west", "otNavy"))
    l.append(R.lab(1.05, 0.08, r"$g(s_n) \to 0$", "south west", OT))
    l += R.gx(1, r"$a$", "c", "otInk", trait=False)
    l.append(R.point(0, 0, "otGreenDark", 3.0))
    l += legende(0.2, R.Y(-1.25) - 0.35, [("otNavy", r"$y = x$ pour $x$ rationnel"),
                                           ("otOrange!85!black", r"$y = 0$ pour $x$ irrationnel"),
                                           ("otGreenDark", r"seul point de continuité : $0$")])
    return tikz(l)


FIGURES["n5_dirichlet"] = _n5_dirichlet()


# --- n6 : phi(x) = x + sin x et sa réciproque
def phi_n6(x):
    return x + math.sin(x)


def _n6_phi(corrige):
    s = 0.88
    R = Repere(s, s, -0.3, 6.85, -0.3, 6.85)
    l = R.axes()
    ticks = [(math.pi / 2, r"$\frac{\pi}{2}$"), (math.pi, r"$\pi$"), (3 * math.pi / 2, r"$\frac{3\pi}{2}$"), (2 * math.pi, r"$2\pi$")]
    for x, t in ticks:
        l += R.gx(x, t)
    l += R.gy(math.pi, r"$\pi$")
    l += R.gy(2 * math.pi, r"$2\pi$")
    l.append(R.courbe(phi_n6, 0, 2 * math.pi, n=240))
    if corrige:
        l.append(R.seg(0, 0, 6.5, 6.5, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
        ts = [2 * math.pi * k / 240 for k in range(241)]
        l.append(R.poly([(phi_n6(t), t) for t in ts], "courbeV"))
        p = math.pi
        l.append(R.hline(p, p - 0.9, p + 0.9, "otNavy,line width=1.2pt"))
        l.append(R.vline(p, p - 0.9, p + 0.9, "otGreenDark,line width=1.2pt"))
        l.append(R.point(p, p, "otOrange!85!black", 2.6))
        l.append(R.lab(5.55, phi_n6(5.55) + 0.12, r"$\varphi$", "south east", "otNavy"))
        l.append(R.lab(phi_n6(1.3) + 0.12, 1.3, r"$\psi = \varphi^{-1}$", "north west", "otGreenDark"))
        txt = r"en $(\pi, \pi)$ : tangente horizontale pour $\varphi$,\\verticale (en vert) pour sa réciproque $\psi$"
    else:
        l.append(R.lab(5.55, phi_n6(5.55) + 0.12, r"$y = x + \sin x$", "south east", "otNavy"))
        txt = r"courbe de $\varphi : x \mapsto x + \sin x$ sur $[0\,;2\pi]$"
    l.append(note(R.X(3.2), R.Y(-0.3) - 0.45, txt))
    return tikz(l)


FIGURES["n6_phi_e"] = _n6_phi(False)
FIGURES["n6_phi_c"] = _n6_phi(True)


# --- n7 : h(x) = sin(x^2) : h(x)/x -> 0 mais h' sans limite
def _n7_sinx2():
    R = Repere(1.12, 1.25, -0.2, 5.6, -1.35, 1.45)
    l = R.axes()
    pts = [(5.3 * k / 3000, math.sin((5.3 * k / 3000) ** 2)) for k in range(3001)]
    l.append(R.poly(pts, "otNavy,line width=0.7pt"))
    for y in (1, -1):
        l.append(R.hline(y, 0, 5.3, "guideF"))
    xn = math.sqrt(6 * math.pi)
    yn = math.sqrt(7 * math.pi)
    for (x0, p, st) in ((xn, 2 * xn, "otGreenDark,line width=1.1pt"), (yn, -2 * yn, "otOrange!85!black,line width=1.1pt")):
        d = 1.15 / abs(p)
        l.append(R.seg(x0 - d, -p * d, x0 + d, p * d, st))
        l.append(R.point(x0, 0, st.split(",")[0], 2.0))
    l += R.gy(1, r"$1$")
    l += R.gy(-1, r"$-1$")
    for x in (1, 2):
        l += R.gx(x, rf"${x}$")
    l.append(note(R.X(2.7), R.Y(-1.35) - 0.42, r"$\sin(x^2)$ oscille de plus en plus vite ;\\pente $2\sqrt{6\pi}$ en $\sqrt{6\pi}$ (vert),\\$-2\sqrt{7\pi}$ en $\sqrt{7\pi}$ (orange)"))
    return tikz(l)


FIGURES["n7_sinx2"] = _n7_sinx2()


# --- n8 : x <= tan x <= 4x/pi sur [0 ; pi/4]
def _n8_tan():
    R = Repere(4.4, 1.2, -0.06, 1.37, -0.2, 3.25)
    l = R.axes()
    q = math.pi / 4
    l.append(R.seg(0, 0, 1.3, 1.3, "tang"))
    l.append(R.seg(0, 0, q, 1, "otGreenDark,line width=1.6pt"))
    l.append(R.seg(q, 1, 1.3, 4 * 1.3 / math.pi, "otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt"))
    l.append(R.courbe(math.tan, 0, 1.27))
    l.append(R.vline(q, 0, 1, "guideF"))
    l.append(R.point(q, 1, "otNavy", 2.2))
    l += R.gx(q, r"$\frac{\pi}{4}$")
    l += R.gx(1, r"$1$")
    l += R.gy(1, r"$1$")
    l.append(R.lab(1.27, math.tan(1.27), r"$y = \tan x$", "east", "otNavy"))
    l.append(R.lab(1.3, 1.3, r"$y = x$", "north west", "otGreenDark"))
    l.append(R.lab(1.3, 4 * 1.3 / math.pi, r"$y = \frac{4x}{\pi}$", "west", "otGreenDark"))
    l.append(note(R.X(0.62), R.Y(-0.2) - 0.45, r"sur $[0\,;\frac{\pi}{4}]$, la courbe est au-dessus\\de sa tangente $y = x$ et au-dessous\\de sa corde $y = \frac{4x}{\pi}$"))
    return tikz(l)


FIGURES["n8_tan"] = _n8_tan()


# --- n9 : théorème de Darboux
N9_A, N9_B = 0.4, 3.4


def f_n9(x):
    return 0.5 + 0.35 * (x - 1.9) ** 2 + 0.12 * math.sin(2.5 * x)


def fp_n9(x):
    return 0.7 * (x - 1.9) + 0.3 * math.cos(2.5 * x)


def n9_min(n=30000):
    xs = [N9_A + (N9_B - N9_A) * k / n for k in range(n + 1)]
    return min(xs, key=f_n9)


def _n9(corrige):
    R = Repere(1.75, 1.45, -0.2, 3.7, -0.2, 1.85)
    a, b = N9_A, N9_B
    l = R.axes()
    l.append(R.courbe(f_n9, a, b))
    for x0, d in ((a, 0.45), (b, -0.45)):
        p = fp_n9(x0)
        l.append(R.seg(x0, f_n9(x0), x0 + d, f_n9(x0) + p * d, "otOrange!85!black,line width=1.1pt"))
        l.append(R.point(x0, f_n9(x0), "otNavy", 2.2))
        l.append(R.vline(x0, 0, f_n9(x0), "guideF"))
    l += R.gx(a, r"$a$", "c", "otInk")
    l += R.gx(b, r"$b$", "c", "otInk")
    if corrige:
        c = n9_min()
        l.append(R.hline(f_n9(c), c - 0.45, c + 0.45, "tang"))
        l.append(R.vline(c, 0, f_n9(c), "guideV"))
        l.append(R.point(c, f_n9(c), "otGreenDark", 2.6))
        l += R.gx(c, r"$c$", "c", "otGreenDark")
        txt = r"le minimum n’est atteint ni en $a$ ni en $b$ :\\il l’est en $c$ intérieur, où $f'(c) = 0$"
    else:
        txt = r"en orange, les demi-tangentes : pente\\$f'(a) < 0$ en $a$, pente $f'(b) > 0$ en $b$"
    l.append(note(R.X(1.9), R.Y(-0.2) - 0.45, txt))
    if corrige:
        return tikz(l), c
    return tikz(l)


FIGURES["n9_e"] = _n9(False)
FIGURES["n9_c"], N9_C = _n9(True)


# --- n10 : demi-tangentes d'une fonction convexe en un point anguleux
def f_n10(x):
    return x * x / 2 + abs(x - 1)


def _n10_c():
    R = Repere(2.6, 1.45, -0.2, 2.35, -0.2, 2.45)
    a = 1.0
    A = (a, f_n10(a))
    l = R.axes()
    for x, op in ((0.15, 40), (0.55, 65), (1.45, 65), (1.85, 40)):
        l.append(R.seg(a, A[1], x, f_n10(x), f"otMuted!{op},line width=0.7pt"))
        l.append(R.point(x, f_n10(x), "otMuted", 1.7))
    l.append(R.seg(0.35, A[1], a, A[1], "tang"))
    l.append(R.seg(a, A[1], 1.6, A[1] + 2 * 0.6, "tang"))
    l.append(R.courbe(f_n10, -0.05, 2.15))
    l.append(R.point(a, A[1], "otNavy", 2.4))
    l += R.gx(1, r"$1$", "c", "otInk")
    l.append(R.lab(0.55, A[1] - 0.06, r"pente $0$", "north", "otGreenDark"))
    l.append(R.lab(1.62, A[1] + 1.2, r"pente $2$", "west", "otGreenDark"))
    l.append(note(R.X(1.1), R.Y(-0.2) - 0.45, r"$f(x) = \frac{x^2}{2} + |x - 1|$ : les pentes des cordes\\issues de $(1, \frac{1}{2})$ tendent vers $f'_g(1) = 0$\\et $f'_d(1) = 2$ (demi-tangentes vertes)"))
    return tikz(l)


FIGURES["n10_c"] = _n10_c()


def _n10_contre():
    R = Repere(3.6, 2.2, -0.12, 1.3, -0.15, 1.3)
    l = R.axes()
    l.append(R.seg(0, 0, 1, 0, "otNavy,line width=2pt"))
    l.append(R.rond(1, 0, "otNavy", 2.6))
    l.append(R.point(1, 1, "otOrange!85!black", 2.8))
    l.append(R.vline(1, 0, 1, "guideO"))
    l.append(R.seg(0, 0, 1, 1, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l += R.gx(1, r"$1$", "c", "otInk")
    l += R.gy(1, r"$1$", OT)
    l.append(note(R.X(0.6), R.Y(-0.15) - 0.45, r"convexe sur $[0\,;1]$ : chaque corde\\(pointillés) est au-dessus de la courbe ;\\mais $f$ saute en $1$, une extrémité"))
    return tikz(l)


FIGURES["n10_contre"] = _n10_contre()


# --- n11 : méthode de Newton pour x^3 - 2 sur [1 ; 2]
def f_n11(x):
    return x ** 3 - 2


def n11_suite(nb=4):
    xs = [2.0]
    for _ in range(nb):
        x = xs[-1]
        xs.append(x - (x ** 3 - 2) / (3 * x * x))
    return xs


N11_X = 1.8


def _n11(corrige):
    R = Repere(5.0, 0.6, 0.95, 2.2, -1.25, 6.6, x0=0.95, y0=0.0)
    l = R.axes()
    l.append(R.courbe(f_n11, 1.0, 2.05))
    al = 2 ** (1 / 3)
    if corrige:
        xs = n11_suite(3)
        for k in range(3):
            x = xs[k]
            l.append(R.vline(x, 0, f_n11(x), "guideF"))
            l.append(R.seg(x, f_n11(x), xs[k + 1], 0, "tang"))
            l.append(R.point(x, f_n11(x), "otNavy", 2.0))
        for k in range(3):
            l.append(R.point(xs[k], 0, "otGreenDark", 2.2))
            l.append(R.lab(xs[k], -0.25, rf"$x_{k}$", "north", "otGreenDark"))
        l.append(R.lab(al - 0.01, 0.2, r"$\alpha$", "south east", "otNavy"))
        txt = r"$x_0 = 2$, $x_1 = 1{,}5$, $x_2 \approx 1{,}296$ :\\la suite décroît vers $\alpha = \sqrt[3]{2}$\\en restant à sa droite"
    else:
        x = N11_X
        l.append(R.vline(x, 0, f_n11(x), "guideF"))
        nx = x - f_n11(x) / (3 * x * x)
        l.append(R.seg(x + 0.08, f_n11(x) + 0.08 * 3 * x * x, nx - 0.06, -0.06 * 3 * x * x, "otOrange!85!black,line width=1.1pt"))
        l.append(R.point(x, f_n11(x), "otNavy", 2.3))
        l.append(R.lab(x - 0.03, f_n11(x) + 0.1, r"$(x, f(x))$", "south east", "otNavy"))
        l.append(R.lab(x, -0.25, r"$x$", "north", "otInk"))
        l.append(R.point(al, 0, "otNavy", 2.0))
        l.append(R.lab(al - 0.01, 0.2, r"$\alpha$", "south east", "otNavy"))
        txt = r"en orange, la tangente à la courbe\\au point d’abscisse $x$"
    l.append(R.lab(2.05, f_n11(2.05), r"$y = f(x)$", "west", "otNavy"))
    l.append(note(R.X(1.55), R.Y(-1.25) - 0.4, txt))
    return tikz(l)


FIGURES["n11_e"] = _n11(False)
FIGURES["n11_c"] = _n11(True)


# --- n12 : cascade de Rolle pour P_3 = (x^2 - 1)^3 et ses dérivées
N12_DER = [
    (lambda x: (x * x - 1) ** 3, 1.0, r"$P_3$", [], [-1, 1]),
    (lambda x: 6 * x * (x * x - 1) ** 2, 1.72, r"$P_3'$", [0.0], [-1, 1]),
    (lambda x: 30 * x ** 4 - 36 * x ** 2 + 6, 6.4, r"$P_3''$", [-1 / math.sqrt(5), 1 / math.sqrt(5)], [-1, 1]),
    (lambda x: 120 * x ** 3 - 72 * x, 21.5, r"$L_3$", [-math.sqrt(0.6), 0.0, math.sqrt(0.6)], []),
]


def _n12_cascade():
    sx, sy, gap = 2.55, 0.55, 2.0
    l = []
    for k, (f, norm, nom, zi, zb) in enumerate(N12_DER):
        dy = -gap * k
        R = Repere(sx, sy, -1.2, 1.3, -1.35, 1.35)
        l.append(rf"\begin{{scope}}[yshift={dy}cm]")
        l.append(rf"\draw[axe] {R.P(-1.2, 0)} -- {R.P(1.3, 0)};")
        for x in (-1, 1):
            l.append(R.vline(x, -1.3, 1.3, "guideF"))
        pts = []
        xs = [-1.12 + 2.24 * j / 400 for j in range(401)]
        for x in xs:
            yv = f(x) / norm
            if abs(yv) <= 1.3:
                pts.append((x, yv))
        l.append(R.poly(pts, "courbeN"))
        for z in zb:
            l.append(R.point(z, 0, "otOrange!85!black", 2.2))
        for z in zi:
            l.append(R.point(z, 0, "otGreenDark", 2.5))
        l.append(rf"\node[noteN,anchor=east] at {R.P(-1.22, 0.75)} {{{nom}}};")
        l.append(r"\end{scope}")
    R = Repere(sx, sy, -1.2, 1.3, -1.35, 1.35)
    yb = -gap * 3 + R.Y(-1.35)
    for x, t in ((-1, r"$-1$"), (1, r"$1$")):
        l.append(lab(R.X(x), yb - 0.05, t, "north", "otMuted"))
    l.append(note(R.X(0.05), yb - 0.5, r"de haut en bas, $P_3$, $P_3'$, $P_3''$ et $L_3 = P_3'''$ ;\\zéros en $\pm 1$ (orange), intérieurs (vert) :\\Rolle en ajoute un à chaque dérivation"))
    return tikz(l)


FIGURES["n12_cascade"] = _n12_cascade()


# ========================================================== LARGEUR SUR TÉLÉPHONE
# Échelle des coordonnées (le texte garde sa taille, pas de transform shape) pour
# que chaque figure fasse au plus 656 px de large : affichage en taille réelle
# dans le cadre de 328 px du téléphone.
ECHELLE = {
    "c_infini": 0.94, "c_sin_inv": 0.92, "c_saut": 0.92, "c_xsin": 0.92, "c_tvi": 0.9,
    "c_dichotomie": 0.82, "c_bornes": 0.86, "c_contre_bornes": 0.85, "c_injective": 0.92,
    "c_secantes": 0.92, "c_dl1": 0.88, "c_takagi": 0.88, "c_extremum": 0.86, "c_rolle": 0.87,
    "c_taf": 0.87, "c_lipschitz": 0.9, "c_x2sin": 0.94, "c_omega": 0.9, "c_vitesses": 0.9,
    "c_newton": 0.88, "c_cercle": 0.9, "c_convexe": 0.86, "c_jensen": 0.88, "c_pentes": 0.88,
    "c_secante": 0.9, "c_tangentes": 0.88, "n1_eps_e": 0.93, "n1_eps_c": 0.93, "n1_g": 0.95,
    "n1_saw": 0.9, "n2_pf": 0.9, "n3_ang": 0.92, "n3_raccord": 0.9, "n3_p_e": 0.92, "n3_p_c": 0.92, "n4_escalier": 0.93,
    "n5_dirichlet": 0.78, "n6_phi_e": 0.92, "n6_phi_c": 0.92, "n7_sinx2": 0.9, "n8_tan": 0.86,
    "n9_e": 0.88, "n9_c": 0.88, "n10_c": 0.9, "n10_contre": 0.95, "n11_e": 0.85, "n11_c": 0.85,
    "n12_cascade": 0.86,
}
for _nom, _s in ECHELLE.items():
    FIGURES[_nom] = FIGURES[_nom].replace("\\begin{tikzpicture}[", f"\\begin{{tikzpicture}}[scale={_s},", 1)
