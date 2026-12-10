# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les limites de fonctions : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/limites-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Chaque
courbe est tracée point par point à partir de sa fonction Python (points
resserrés près des bornes) : ../verifier.py compare ces fonctions à celles
écrites dans la page et relit les données ci-dessous.

La page a 4 exercices : ex1_* (polynômes, fractions rationnelles, racine),
ex2_* (limites en un point, asymptotes), ex3_* (composition, croissances
comparées, encadrements) et ex4_* (type bac : étude d'une fonction
rationnelle et de son asymptote).
"""
from fractions import Fraction as F
from math import cos, exp, log, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
EQ = r"\fontsize{11.5}{14}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_F = (-2, 5, 0, -1)                    # f(x) = −2x³ + 5x² − 1
EX1_G = ((3, -1, 4), (-2, 0, 1))          # g(x) = (3x² − x + 4)/(1 − 2x²)
EX1_H = ((1, 0, 1), (1, -3))              # h(x) = (x² + 1)/(x − 3)
EX1_K = ((4, 1), (1, 0, 2))               # k(x) = (4x + 1)/(x² + 2)
EX1_M = 3                                 # m(x) = √(x² + 3x) − x
EX2_F = ((2, 1), (1, -2))                 # f(x) = (2x + 1)/(x − 2)
EX2_G = ((1, 1, -6), (1, -2))             # g(x) = (x² + x − 6)/(x − 2)
EX2_R = 9                                 # r(x) = (√(x + 9) − 3)/x
EX3_C = ((9, 1), (1, 2))                  # √((9x + 1)/(x + 2))
EX3_ENC = (2, 1)                          # f(x) = (2x + sin x)/(x + 1)
EX3_CMP = (3, 2)                          # g(x) = 3x − 2 cos x
EX4 = ((1, 0, 1), (1, 1, 1))              # f(x) = (x² + 1)/(x² + x + 1)
CROISE = F(11, 2)                          # g(x) = −3/2 pour x = 11/2


def f1(x):
    return -2 * x ** 3 + 5 * x ** 2 - 1


def g1(x):
    return (3 * x ** 2 - x + 4) / (1 - 2 * x ** 2)


def h1(x):
    return (x ** 2 + 1) / (x - 3)


def k1(x):
    return (4 * x + 1) / (x ** 2 + 2)


def m1(x):
    return sqrt(x ** 2 + 3 * x) - x


def f2(x):
    return (2 * x + 1) / (x - 2)


def g2(x):
    return (x ** 2 + x - 6) / (x - 2)


def r2(x):
    return (sqrt(x + 9) - 3) / x


def c3(x):
    return sqrt((9 * x + 1) / (x + 2))


def l3(x):
    return log(x) / sqrt(x)


def d3(x):
    return exp(x) - x ** 3


def s3(x):
    return (2 * x + sin(x)) / (x + 1)


def t3(x):
    return 3 * x - 2 * cos(x)


def f4(x):
    return (x ** 2 + 1) / (x ** 2 + x + 1)


def p4(x):
    return x ** 2 + x + 1


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(x):
    return f"{float(x):.4f}"


def domaine_num(fn, x0, x1, y0, y1, n=4000):
    """Partie de [x0 ; x1] où la courbe est définie et reste entre y0 et y1 (d'un seul tenant)."""
    def dedans_(x):
        try:
            v = fn(x)
        except (ValueError, ZeroDivisionError):
            return False
        return y0 <= v <= y1

    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    dedans = [dedans_(x) for x in xs]
    i = dedans.index(True)
    j = n - dedans[::-1].index(True)
    assert all(dedans[i:j + 1]), "la courbe sort du repère puis y revient"

    def bord(a, b):
        for _ in range(60):
            m = (a + b) / 2
            if dedans_(m):
                a = m
            else:
                b = m
        return a
    lo = xs[i] if i == 0 else bord(xs[i], xs[i - 1])
    hi = xs[j] if j == n else bord(xs[j], xs[j + 1])
    return lo, hi


def points_courbe(fn, a, b):
    """Points de la courbe entre a et b : 240 réguliers, plus 120 resserrés près de chaque borne."""
    xs = {a + (b - a) * i / 240 for i in range(241)}
    for k in range(1, 121):
        t = (k / 121) ** 3 * 0.15
        xs.add(a + (b - a) * t)
        xs.add(b - (b - a) * t)
    pts, vus = [], set()
    for x in sorted(xs):
        cle = (round(x, 4), round(fn(x), 4))
        if cle not in vus:
            vus.add(cle)
            pts.append((x, fn(x)))
    return pts


def courbe(fn, x0, x1, y0, y1, style="courbe"):
    a, b = domaine_num(fn, x0, x1, y0, y1)
    pts = " ".join(f"({x:.4f},{y:.4f})" for x, y in points_courbe(fn, a, b))
    return rf"  \addplot[{style}] coordinates {{{pts}}};"


def axe(x0, x1, y0, y1, xt, yt, w=6.0, h=4.8, autres=""):
    xs = ",".join(str(v) for v in xt)
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
            rf"  xtick={{{xs}}}, ytick={{{ys}}}{autres}]")


def droite(m, p, xa, xb, style):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(m * xa + p)}) -- (axis cs:{r4(xb)},{r4(m * xb + p)});"


def horiz(y, xa, xb, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(y)}) -- (axis cs:{r4(xb)},{r4(y)});"


def vert(x, ya, yb, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(x)},{r4(ya)}) -- (axis cs:{r4(x)},{r4(yb)});"


def noeud(x, y, texte, ancre, coul="otNavy", fond=False):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=5, pas=17):
    """Lignes écrites sous le repère (hors des traits)."""
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def grad(x, y, texte, ancre):
    """Graduation écrite à la main (même style que celles du repère), pour l'écarter d'une courbe."""
    return rf"  \node[anchor={ancre}, text=otMuted, fill=white, inner sep=1pt, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def deux_panneaux(haut, bas, ecart=2.1):
    """Deux repères l'un sous l'autre (chaque liste commence par son \\begin{axis}[…])."""
    haut = [haut[0].replace("[otWeb,", "[otWeb, name=haut,", 1)] + haut[1:]
    bas = [bas[0].replace("[otWeb,", rf"[otWeb, at={{(haut.south west)}}, anchor=north west, yshift=-{ecart}cm,", 1)] + bas[1:]
    return "\n".join([r"\begin{tikzpicture}"] + haut + [r"\end{axis}"] + bas + [r"\end{axis}", r"\end{tikzpicture}"])


FLECHE_FIN = "courbe, -{Stealth[length=2.6mm]}"
FLECHE_DEBUT = "courbe, {Stealth[length=2.6mm]}-"
PALE_ORANGE = "otOrange, line width=1pt, dash pattern=on 4pt off 2.5pt"
ENC_BAS = "otOrange!90!black, line width=1.05pt"
ENC_HAUT = "otGreenDark, line width=1.05pt"


def polygone(fn, a, b, y, n=160):
    """Contour de la zone entre la courbe de fn et la droite horizontale d'ordonnée y, pour x de a à b."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    haut = " -- ".join(f"(axis cs:{x:.4f},{fn(x):.4f})" for x in xs)
    return f"{haut} -- (axis cs:{b:.4f},{y:.4f}) -- (axis cs:{a:.4f},{y:.4f}) -- cycle"


# ---------------------------------------------------------------------------
# Exercice 1 : polynômes, fractions rationnelles, racine
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\node[anchor=west, text=otNavy, font={GRAS}, inner sep=0pt] at (0.1,3.3) {{Les quatre formes indéterminées}};")
    for k, fi in enumerate((r"$\infty - \infty$", r"$0 \times \infty$", r"$\dfrac{\infty}{\infty}$", r"$\dfrac{0}{0}$")):
        x0 = 0.1 + 1.95 * k
        t.append(rf"\filldraw[fill=otOrange!10, draw=otOrange!85!black, line width=0.8pt, rounded corners=3pt] ({x0:.2f},1.75) rectangle ({x0 + 1.75:.2f},2.85);")
        t.append(rf"\node[text=otOrange!80!black, font={EQ}, inner sep=0pt] at ({x0 + 0.875:.3f},2.3) {{{fi}}};")
    lignes = [(GRAS, "otNavy", "Pour lever une forme indéterminée :"),
              (PETIT, "otInk", "– polynôme ou fraction rationnelle : factoriser"),
              (PETIT, "otInk", "\\phantom{– }par le terme de plus haut degré ;"),
              (PETIT, "otInk", "– différence de racines : quantité conjuguée ;"),
              (PETIT, "otInk", "– sinon : croissances comparées, encadrement.")]
    for k, (police, coul, txt) in enumerate(lignes):
        t.append(rf"\node[anchor=west, text={coul}, font={police}, inner sep=0pt] at (0.1,{1.25 - 0.45 * k:.2f}) {{{txt}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex1_polynome():
    c = [axe(-1.8, 3.4, -18, 22, [-1, 1, 2, 3], [-10, 10, 20], w=6.0, h=5.0, autres=r", xticklabels={}")]
    c.append(courbe(lambda x: -2 * x ** 3, -1.8, 3.4, -18, 22, style=PALE_ORANGE))
    c.append(courbe(f1, -1.8, 3.4, -18, 22, style="courbe, {Stealth[length=2.6mm]}-{Stealth[length=2.6mm]}"))
    c.append(grad(-1, 0, "$-1$", "north"))
    c.append(grad(2, 0, "$2$", "north"))
    c.append(grad(3, 0, "$3$", "south"))
    c.append(noeud(2.12, 5.0, r"$\mathcal{C}_f$", "south west"))
    c += legende([(r"en pointillés : le terme de plus haut degré $-2x^3$", "otOrange!80!black"),
                  (r"en $-\infty$ : $f(x) \to +\infty$ ; en $+\infty$ : $f(x) \to -\infty$", "otRed")], decale=8)
    return figure(c)


def ex1_fraction():
    c = [axe(0, 14.6, -3.4, 0.8, [2, 4, 6, 8, 10, 12, 14], [-3, -2, -1], w=6.4, h=4.0)]
    c.append(horiz(-1.5, 0, 14.6))
    c.append(courbe(g1, 1.0, 14.6, -3.4, 0.8, style=FLECHE_FIN))
    c.append(rf"  \pnt[otRed]{{{r4(CROISE)}}}{{-1.5}}")
    c.append(noeud(14.8, -1.5, r"$y = -\frac{3}{2}$", "west", coul="otRed"))
    c += legende([(r"$g(x) \to -\frac{3}{2}$ : asymptote horizontale $y = -\frac{3}{2}$", "otRed"),
                  (r"la courbe coupe cette droite en $x = 5{,}5$, puis reste au-dessus", "otMuted")], decale=8)
    return figure(c)


def ex1_h_k():
    haut = [axe(0, 16.5, -3, 32, [4, 8, 12, 16], [10, 20, 30], w=6.2, h=3.4)]
    haut.append(vert(3, -3, 32))
    haut.append(courbe(h1, 3.0001, 16.5, -3, 32, style=FLECHE_FIN))
    haut.append(noeud(3, 32, r"$x = 3$", "south", coul="otRed"))
    haut.append(noeud(11, 25, r"$\mathcal{C}_h$", "south"))
    haut += legende([(r"$h(x) \to +\infty$ quand $x \to +\infty$", "otNavy")], decale=6)
    bas = [axe(0, 31, -0.3, 2, [10, 20, 30], [0.5, 1, 1.5], w=6.2, h=3.0)]
    bas.append(courbe(k1, 0, 31, -0.3, 2, style="courbe2, -{Stealth[length=2.6mm]}"))
    bas.append(noeud(5, 1.55, r"$\mathcal{C}_k$", "south west", coul="otGreenDark"))
    bas += legende([(r"$k(x) \to 0$ : l’axe des abscisses est asymptote", "otGreenDark")], decale=6)
    return deux_panneaux(haut, bas, ecart=1.7)


def ex1_racine():
    c = [axe(0, 31, -0.2, 2.0, [10, 20, 30], [0.5, 1], w=6.2, h=4.0)]
    c.append(horiz(1.5, 0, 31))
    c.append(courbe(m1, 0, 31, -0.2, 2.0, style=FLECHE_FIN))
    c.append(noeud(31.4, 1.5, r"$y = \frac{3}{2}$", "west", coul="otRed"))
    c.append(noeud(9, 0.75, r"$\mathcal{C}_m$", "north west"))
    c += legende([(r"$m(x) \to \frac{3}{2}$ : la courbe s’approche de $y = \frac{3}{2}$ par en dessous", "otRed")], decale=8)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : limites en un point, asymptotes
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    X = lambda v: 0.5 + 1.7 * v  # noqa: E731
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}, inner sep=0pt] at (0.1,2.05) {{Approcher $2$ par la gauche ou par la droite :}};")
    t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] ({X(-0.15):.3f},0) -- ({X(4.2):.3f},0);")
    for v in range(5):
        t.append(rf"\draw[otMuted, line width=0.7pt] ({X(v):.3f},-0.09) -- ({X(v):.3f},0.09);")
        t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, inner sep=1pt] at ({X(v):.3f},-0.16) {{${v}$}};")
    t.append(rf"\draw[otRed, line width=0.9pt, fill=white] ({X(2):.3f},0) circle (0.09);")
    t.append(rf"\draw[otGreenDark, line width=1.1pt, -{{Stealth[length=2.2mm]}}] ({X(0.55):.3f},0.42) -- ({X(1.8):.3f},0.42);")
    t.append(rf"\node[anchor=south, text=otGreenDark, font={TXT}, inner sep=1pt] at ({X(1.15):.3f},0.55) {{$x \to 2^-$ ($x < 2$)}};")
    t.append(rf"\draw[otOrange!85!black, line width=1.1pt, -{{Stealth[length=2.2mm]}}] ({X(3.45):.3f},0.42) -- ({X(2.2):.3f},0.42);")
    t.append(rf"\node[anchor=south, text=otOrange!80!black, font={TXT}, inner sep=1pt] at ({X(2.85):.3f},0.55) {{$x \to 2^+$ ($x > 2$)}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0.1,-0.95) {{$f$ et $g$ ne sont pas définies en $2$, $r$ n’est pas définie en $0$.}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex2_vertical():
    c = [axe(-1.2, 5.2, -14, 18, [-1, 1, 3, 4, 5], [-10, 10], w=5.8, h=5.0)]
    c.append(vert(2, -14, 18))
    c.append(courbe(f2, -1.2, 1.9999, -14, 18, style=FLECHE_FIN))
    c.append(courbe(f2, 2.0001, 5.2, -14, 18, style=FLECHE_DEBUT))
    c.append(noeud(2, 18, r"$x = 2$", "south", coul="otRed"))
    c += legende([(r"à gauche de $2$ : $f(x) \to -\infty$ ; à droite : $f(x) \to +\infty$", "otRed"),
                  (r"la droite d’équation $x = 2$ est asymptote verticale", "otMuted")], decale=8)
    return figure(c)


def ex2_deux_asymptotes():
    c = [axe(-8.5, 12.5, -6, 10, [-8, -4, 4, 8, 12], [-4, 4, 8], w=6.4, h=4.8)]
    c.append(vert(2, -6, 10))
    c.append(horiz(2, -8.5, 12.5))
    c.append(courbe(f2, -8.5, 1.9999, -6, 10, style=FLECHE_FIN))
    c.append(courbe(f2, 2.0001, 12.5, -6, 10, style=FLECHE_DEBUT))
    c.append(noeud(2, 10, r"$x = 2$", "south", coul="otRed"))
    c.append(noeud(12.7, 2, r"$y = 2$", "west", coul="otRed"))
    c += legende([(r"$f(x) \to 2$ en $-\infty$ et en $+\infty$ : asymptote $y = 2$", "otRed")], decale=8)
    return figure(c)


def ex2_trou():
    c = [axe(-2.8, 4.5, -0.8, 8.5, [-2, 2, 4], [2, 5, 8], w=5.6, h=4.8)]
    c.append(droite(1, 3, -2.8, 4.5, "courbe"))
    c.append(r"  \guides{2}{5}")
    c.append(r"  \pntv[otRed]{2}{5}")
    c.append(noeud(2.25, 4.6, r"$(2\,;5)$", "north west", coul="otRed"))
    c += legende([(r"$g(x) = x + 3$ pour $x \neq 2$, donc $g(x) \to 5$ quand $x \to 2$", "otRed"),
                  (r"le point $(2\,;5)$ manque : pas d’asymptote en $2$", "otMuted")], decale=8)
    return figure(c)


def ex2_taux():
    c = [axe(-8.5, 8.5, 0, 0.34, [-8, -4, 4, 8], [0.1, 0.2, 0.3], w=6.2, h=4.0)]
    c.append(courbe(r2, -8.5, -0.02, 0, 0.34))
    c.append(courbe(r2, 0.02, 8.5, 0, 0.34))
    c.append(rf"  \pntv[otRed]{{0}}{{{r4(F(1, 6))}}}")
    c.append(noeud(0.5, 0.205, r"$\left(0\,;\frac{1}{6}\right)$", "south west", coul="otRed"))
    c += legende([(r"$\frac{\sqrt{x + 9} - 3}{x} = \frac{1}{\sqrt{x + 9} + 3}$ pour $x \neq 0$", "otNavy"),
                  (r"limite en $0$ : $\frac{1}{3 + 3} = \frac{1}{6}$", "otRed")], decale=18, pas=22)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 3 : composition, croissances comparées, encadrements
# ---------------------------------------------------------------------------
PI = 3.14159265358979


def ex3_enonce():
    c = [axe(0, 13.2, -1.8, 1.8, [round(PI * k, 4) for k in (1, 2, 3, 4)], [-1, 1], w=6.4, h=3.6,
             autres=r", xticklabels={}")]
    c.append(horiz(1, 0, 13.2, "seuil"))
    c.append(horiz(-1, 0, 13.2, "seuil"))
    c.append(courbe(sin, 0, 13.2, -1.8, 1.8))
    c.append(courbe(cos, 0, 13.2, -1.8, 1.8, style="courbe2"))
    for k, nom in enumerate((r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"), start=1):
        c.append(grad(PI * k, -1.22, nom, "north"))
    c += legende([(r"$y = \sin x$ en bleu, $y = \cos x$ en vert", "otInk"),
                  (r"$-1 \leqslant \sin x \leqslant 1$ et $-1 \leqslant \cos x \leqslant 1$", "otOrange!80!black")], decale=8)
    return figure(c)


def ex3_composition():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = "draw=otNavy, line width=0.8pt, rounded corners=4pt, fill=otSky, inner sep=5pt"
    fl = r"\draw[otNavy, line width=1pt, -{Stealth[length=2.2mm]}]"
    rangs = [(1.75, r"$x \to +\infty$", r"$X = \dfrac{9x + 1}{x + 2} \to 9$", r"$\sqrt{X} \to 3$"),
             (0.0, r"$x \to 0^+$", r"$X = -\dfrac{1}{x} \to -\infty$", r"$\mathrm{e}^{X} \to 0$")]
    for k, (y, a, b, c_) in enumerate(rangs):
        t.append(rf"\node[{boite}, anchor=west] (A{k}) at (0,{y}) {{{a}}};")
        t.append(rf"\node[{boite}, right=0.55cm of A{k}] (B{k}) {{{b}}};")
        t.append(rf"\node[{boite}, right=0.55cm of B{k}, fill=otGreen!12, draw=otGreenDark] (C{k}) {{{c_}}};")
        t.append(rf"{fl} (A{k}.east) -- (B{k}.west);")
        t.append(rf"{fl} (B{k}.east) -- (C{k}.west);")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0,-0.95) {{d’abord la limite de la fonction intérieure $X$,}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0,-1.4) {{puis celle de la fonction extérieure en cette limite}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex3_croissances():
    haut = [axe(0, 310, -0.35, 0.95, [100, 200, 300], [0.25, 0.5, 0.75], w=6.2, h=3.2)]
    haut.append(courbe(l3, 0.5, 310, -0.35, 0.95, style=FLECHE_FIN))
    haut += legende([(r"$\frac{\ln x}{\sqrt{x}} \to 0$ en $+\infty$, lentement", "otNavy")], decale=6)
    bas = [axe(0, 6.3, -14, 60, [1, 2, 3, 4, 5, 6], [-10, 20, 40], w=6.2, h=3.4, autres=r", xticklabels={}")]
    bas.append(courbe(d3, 0, 6.3, -14, 60, style="courbe2, -{Stealth[length=2.6mm]}"))
    for v in (1, 5, 6):
        bas.append(grad(v, 0, f"${v}$", "north"))
    for v in (2, 3, 4):
        bas.append(grad(v, 0, f"${v}$", "south"))
    bas += legende([(r"$\mathrm{e}^x - x^3 = \mathrm{e}^x\left(1 - \frac{x^3}{\mathrm{e}^x}\right) \to +\infty$", "otGreenDark")], decale=6)
    return deux_panneaux(haut, bas, ecart=1.8)


def ex3_gendarmes():
    c = [axe(0, 31, 0, 2.6, [10, 20, 30], [1, 2], w=6.2, h=4.4)]
    c.append(horiz(2, 0, 31))
    c.append(courbe(lambda x: (2 * x + 1) / (x + 1), 0, 31, 0, 2.6, style=ENC_HAUT))
    c.append(courbe(lambda x: (2 * x - 1) / (x + 1), 0, 31, 0, 2.6, style=ENC_BAS))
    c.append(courbe(s3, 0, 31, 0, 2.6))
    c.append(noeud(31.4, 2, r"$y = 2$", "west", coul="otRed"))
    c += legende([(r"en vert $\frac{2x + 1}{x + 1}$, en orange $\frac{2x - 1}{x + 1}$ : limite $2$", "otInk"),
                  (r"la courbe de $f$, coincée entre les deux, tend vers $2$", "otNavy")], decale=18, pas=22)
    return figure(c)


def ex3_comparaison():
    c = [axe(-6.5, 6.5, -24, 24, [-6, -4, -2, 2, 4, 6], [-20, -10, 10, 20], w=6.0, h=5.0,
             autres=r", xticklabels={}, yticklabels={}")]
    c.append(droite(3, -2, -6.5, 6.5, ENC_BAS))
    c.append(droite(3, 2, -6.5, 6.5, ENC_HAUT))
    c.append(courbe(t3, -6.5, 6.5, -24, 24, style="courbe, {Stealth[length=2.6mm]}-{Stealth[length=2.6mm]}"))
    for v in (-6, -4, -2):
        c.append(grad(v, 0, f"${v}$", "south"))
    for v in (2, 4, 6):
        c.append(grad(v, 0, f"${v}$", "north"))
    for v in (10, 20):
        c.append(grad(-0.12, v, f"${v}$", "east"))
    for v in (-10, -20):
        c.append(grad(0.12, v, f"${v}$", "west"))
    c += legende([(r"$3x - 2 \leqslant g(x) \leqslant 3x + 2$ pour tout réel $x$", "otInk"),
                  (r"en $+\infty$ : $g(x) \geqslant 3x - 2$ ; en $-\infty$ : $g(x) \leqslant 3x + 2$", "otRed")], decale=8)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, fonction rationnelle et asymptote
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = r"draw=otNavy, line width=0.8pt, rounded corners=4pt, fill=otSky, inner sep=5pt, text width=6.9cm, align=left, font=\otRegular\fontsize{10}{12}\selectfont"
    t.append(r"\node[draw=otGreenDark, line width=0.9pt, rounded corners=4pt, fill=otGreen!10, inner sep=6pt, minimum width=7.25cm] (T) at (0,0) "
             r"{$f(x) = \dfrac{x^2 + 1}{x^2 + x + 1}$};")
    etapes = [r"1. Ensemble de définition", r"2. Limites en $-\infty$ et en $+\infty$",
              r"3. Position de $\mathcal{C}_f$ et de l’asymptote", r"4. Variations et encadrement de $f(x)$"]
    prec = "T"
    for k, e in enumerate(etapes):
        t.append(rf"\node[{boite}, below=0.38cm of {prec}] (E{k}) {{{e}}};")
        t.append(rf"\draw[otNavy, line width=0.9pt, -{{Stealth[length=2mm]}}] ({prec}.south) -- (E{k}.north);")
        prec = f"E{k}"
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_denominateur():
    c = [axe(-3.3, 2.4, -0.8, 7.6, [-3, -2, -1, 1, 2], [2, 4, 6], w=5.4, h=4.6)]
    c.append(courbe(p4, -3.3, 2.4, -0.8, 7.6))
    c.append(r"  \guides{-0.5}{0.75}")
    c.append(r"  \pnt[otRed]{-0.5}{0.75}")
    c += legende([(r"$y = x^2 + x + 1$ : $\Delta = 1 - 4 = -3 < 0$, pas de racine", "otNavy"),
                  (r"sommet $\left(-\frac{1}{2}\,;\frac{3}{4}\right)$ : $x^2 + x + 1 \geqslant \frac{3}{4} > 0$", "otRed")], decale=8, pas=19)
    return figure(c)


def ex4_asymptote():
    c = [axe(-10.5, 10.5, -0.2, 2.5, [-10, -5, 5, 10], [2], w=6.4, h=4.0)]
    c.append(horiz(1, -10.5, 10.5))
    c.append(courbe(f4, -10.5, 10.5, -0.2, 2.5, style="courbe, {Stealth[length=2.6mm]}-{Stealth[length=2.6mm]}"))
    c.append(noeud(10.8, 1, r"$y = 1$", "west", coul="otRed"))
    c += legende([(r"$f(x) \to 1$ en $-\infty$ et en $+\infty$ : asymptote $y = 1$", "otRed")], decale=8)
    return figure(c)


def ex4_position():
    c = [axe(-10.5, 10.5, -0.2, 2.5, [-10, -5, 5, 10], [2], w=6.4, h=4.0)]
    c.append(rf"  \fill[otGreen, fill opacity=0.28] {polygone(f4, -10.5, 0, 1)};")
    c.append(rf"  \fill[otOrange, fill opacity=0.32] {polygone(f4, 0, 10.5, 1)};")
    c.append(horiz(1, -10.5, 10.5))
    c.append(courbe(f4, -10.5, 10.5, -0.2, 2.5))
    c.append(r"  \pnt[otRed]{0}{1}")
    c.append(noeud(10.8, 1, r"$y = 1$", "west", coul="otRed"))
    c += legende([(r"sur $]-\infty\,;0[$ : $\mathcal{C}_f$ au-dessus de la droite", "otGreenDark"),
                  (r"sur $]0\,;+\infty[$ : $\mathcal{C}_f$ au-dessous de la droite", "otOrange!80!black")], decale=8)
    return figure(c)


def ex4_variations():
    c = [axe(-6.5, 6.5, -0.2, 2.6, [-6, -4, -2, 2, 4, 6], [2], w=6.4, h=4.2)]
    c.append(courbe(f4, -6.5, 6.5, -0.2, 2.6))
    c.append(r"  \guides{-1}{2}")
    c.append(rf"  \guides{{1}}{{{r4(F(2, 3))}}}")
    c.append(r"  \pnt[otRed]{-1}{2}")
    c.append(rf"  \pnt[otRed]{{1}}{{{r4(F(2, 3))}}}")
    c.append(noeud(-1.15, 2.08, r"$(-1\,;2)$", "south east", coul="otRed"))
    c.append(noeud(1.2, 0.5, r"$\left(1\,;\frac{2}{3}\right)$", "north west", coul="otRed"))
    c += legende([(r"maximum $2$ en $-1$, minimum $\frac{2}{3}$ en $1$ : $\frac{2}{3} \leqslant f(x) \leqslant 2$", "otRed")], decale=8)
    return figure(c)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Limites de fonctions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Formes indéterminées", "Asymptotes", "Composition, comparaison", "Sujet type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite hyperbole et ses deux asymptotes
    ax, ay, k_, x0, x1 = 7.55, 2.0, 0.32, 6.45, 8.6
    t.append(rf"\draw[otRed!85, line width=0.75pt, dash pattern=on 4pt off 2.5pt] ({ax},0.45) -- ({ax},3.3);")
    t.append(rf"\draw[otRed!85, line width=0.75pt, dash pattern=on 4pt off 2.5pt] ({x0},{ay}) -- ({x1},{ay});")
    g = [x0 + (ax - k_ / (ay - 0.45) - x0) * i / 60 for i in range(61)]
    d = [ax + k_ / (3.3 - ay) + (x1 - ax - k_ / (3.3 - ay)) * i / 60 for i in range(61)]
    t.append(r"\draw[otNavy, line width=1.6pt] " + " -- ".join(f"({x:.3f},{ay + k_ / (x - ax):.3f})" for x in g) + ";")
    t.append(r"\draw[otNavy, line width=1.6pt] " + " -- ".join(f"({x:.3f},{ay + k_ / (x - ax):.3f})" for x in d) + ";")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "formes-indeterminees-et-methodes-pour-les-lever": ex1_enonce(),
    "limites-du-polynome-moins-2x3-plus-5x2-moins-1-en-l-infini": ex1_polynome(),
    "fraction-rationnelle-limite-moins-3-sur-2-asymptote-horizontale": ex1_fraction(),
    "limites-de-x2-plus-1-sur-x-moins-3-et-de-4x-plus-1-sur-x2-plus-2": ex1_h_k(),
    "racine-de-x2-plus-3x-moins-x-tend-vers-3-sur-2": ex1_racine(),
    "x-tend-vers-2-par-valeurs-inferieures-et-superieures": ex2_enonce(),
    "limites-de-2x-plus-1-sur-x-moins-2-en-2-asymptote-verticale": ex2_vertical(),
    "courbe-de-2x-plus-1-sur-x-moins-2-et-ses-deux-asymptotes": ex2_deux_asymptotes(),
    "x2-plus-x-moins-6-sur-x-moins-2-tend-vers-5-en-2": ex2_trou(),
    "racine-de-x-plus-9-moins-3-sur-x-tend-vers-1-sur-6": ex2_taux(),
    "sinus-et-cosinus-compris-entre-moins-1-et-1": ex3_enonce(),
    "limite-d-une-fonction-composee-racine-et-exponentielle": ex3_composition(),
    "croissances-comparees-ln-x-sur-racine-de-x-et-exp-x-moins-x3": ex3_croissances(),
    "theoreme-des-gendarmes-2x-plus-sin-x-sur-x-plus-1": ex3_gendarmes(),
    "theoreme-de-comparaison-3x-moins-2-cos-x": ex3_comparaison(),
    "plan-d-etude-de-la-fonction-x2-plus-1-sur-x2-plus-x-plus-1": ex4_enonce(),
    "x2-plus-x-plus-1-toujours-strictement-positif": ex4_denominateur(),
    "courbe-de-f-et-asymptote-horizontale-y-egal-1": ex4_asymptote(),
    "position-de-la-courbe-par-rapport-a-la-droite-y-egal-1": ex4_position(),
    "maximum-2-en-moins-1-et-minimum-2-sur-3-en-1": ex4_variations(),
    "carte-exercices-limites-terminale": carte(),
}
