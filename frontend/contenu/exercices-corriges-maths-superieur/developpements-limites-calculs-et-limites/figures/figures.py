# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de développements limités : calculs et limites » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-maths-superieur/developpements-limites-calculs-et-limites --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
courbes sont calculées point par point (mpmath, 40 chiffres, pour éviter les
pertes de précision près de 0) ; ../verifier.py les recalcule.

Couleurs : la fonction en bleu, son développement limité (ou sa tangente,
son asymptote) en orange ; une limite en rouge, avec un rond vide quand la
fonction n'est pas définie au point.

La page a 4 exercices : ex1_* (opérations sur les DL), ex2_* (limites),
ex3_* (tangente, asymptote, extremum) et ex4_* (type concours : les
solutions de tan x = x).
"""
from math import atan, cos, e, exp, pi, sin, sqrt, tan

import mpmath as mp

mp.mp.dps = 40

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
BLEU = "otNavy"
ORANGE = "otOrange!85!black"
VERT = "otGreenDark"
ROUGE = "otRed"


# ---------------------------------------------------------------------------
# Fonctions de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
def f_produit(x):
    return exp(x) * sin(x)


def p_produit(x):                    # x + x² + x³/3
    return x + x ** 2 + x ** 3 / 3


def f_racine(x):
    return sqrt(1 + 2 * x)


def p_racine(x):                     # 1 + x − x²/2 + x³/2
    return 1 + x - x ** 2 / 2 + x ** 3 / 2


def p_tan(x):                        # x + x³/3
    return x + x ** 3 / 3


def f_expcos(x):
    return exp(cos(x))


def p_expcos(x):                     # e(1 − x²/2 + x⁴/6)
    return e * (1 - x ** 2 / 2 + x ** 4 / 6)


def q_sin(x):                        # (x − sin x)/x³
    x = mp.mpf(x)
    return float((x - mp.sin(x)) / x ** 3)


def q_inv(x):                        # 1/sin²x − 1/x²
    x = mp.mpf(x)
    return float(1 / mp.sin(x) ** 2 - 1 / x ** 2)


def q_puiss(x):                      # (1 + 1/x)^x
    return (1 + 1 / x) ** x


def q_cos(x):                        # (cos x − e^(−x²/2))/x⁴
    x = mp.mpf(x)
    return float((mp.cos(x) - mp.exp(-x ** 2 / 2)) / x ** 4)


def g_tangente(x):                   # (e^x − 1)/x, prolongée par 1 en 0
    if x == 0:
        return 1.0
    x = mp.mpf(x)
    return float((mp.exp(x) - 1) / x)


def g_asymptote(x):                  # x e^(1/x)
    return x * exp(1 / x)


def g_extremum(x):                   # cos x + x²/2
    return cos(x) + x ** 2 / 2


def racine_tan(n):
    """La solution x_n de tan x = x dans ]nπ − π/2, nπ + π/2[ (bissection sur sin x − x cos x)."""
    a, b = mp.mpf(n) * mp.pi, mp.mpf(n) * mp.pi + mp.pi / 2 - mp.mpf(10) ** -30
    for _ in range(200):
        m = (a + b) / 2
        if (mp.sin(a) - a * mp.cos(a)) * (mp.sin(m) - m * mp.cos(m)) <= 0:
            b = m
        else:
            a = m
    return float((a + b) / 2)


N_SUITE = range(1, 11)               # n tracés pour x_n


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def liste(v):
    return ",".join(str(t) for t in v) if v else r"\empty"


def axe(x0, x1, y0, y1, xt, yt, xl=r"$x$", yl="", w=6.0, h=4.2, autres=""):
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1},"
            rf" xtick={{{liste(xt)}}}, ytick={{{liste(yt)}}}, xlabel={{{xl}}}, ylabel={{{yl}}}{autres}]")


def points(fn, a, b, n=160):
    return [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]


def trace(pts, style):
    return rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.5f},{y:.5f})' for x, y in pts)}}};"


def courbe(fn, a, b, style, n=160, y0=None, y1=None):
    """Courbe de fn sur [a, b] ; avec y0, y1, seuls les morceaux qui restent dans la fenêtre sont tracés."""
    pts = points(fn, a, b, n)
    if y0 is None:
        return trace(pts, style)
    morceaux, cour = [], []
    for p in pts:
        if y0 <= p[1] <= y1:
            cour.append(p)
        elif cour:
            morceaux.append(cour)
            cour = []
    if cour:
        morceaux.append(cour)
    return "\n".join(trace(m, style) for m in morceaux if len(m) > 1)


def noeud(x, y, texte, ancre, coul="otInk", fond=True):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def pnt(x, y, coul="otInk"):
    return rf"  \fill[{coul}] (axis cs:{r4(x)},{r4(y)}) circle (2.1pt);"


def pntv(x, y, coul=ROUGE):
    return rf"  \draw[{coul}, fill=white, line width=0.9pt] (axis cs:{r4(x)},{r4(y)}) circle (2.4pt);"


def horiz(y, x0, x1, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(x0)},{r4(y)}) -- (axis cs:{r4(x1)},{r4(y)});"


def legende(lignes, decale=22, pas=16):
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


FONC = f"{BLEU}, line width=1.4pt"
POLY = f"{ORANGE}, line width=1.3pt, dash pattern=on 5pt off 2.5pt"


# ---------------------------------------------------------------------------
# Exercice 1 : opérations sur les développements limités
# ---------------------------------------------------------------------------
def ex1_enonce():
    c = [axe(-2.2, 2.3, -0.6, 6.4, [-2, -1, 1, 2], [1, 2, 3, 4, 5, 6], w=6.0, h=4.4,
             autres=r", xticklabels={{},{},$1$,$2$}")]
    c.append(courbe(lambda x: 1 + x, -1.5, 2.1, f"{ORANGE}, line width=1.1pt"))
    c.append(courbe(lambda x: 1 + x + x ** 2 / 2, -2.1, 2.1, f"{VERT}, line width=1.1pt"))
    c.append(courbe(lambda x: 1 + x + x ** 2 / 2 + x ** 3 / 6, -1.55, 2.1, f"{ROUGE}, line width=1.1pt"))
    c.append(courbe(exp, -2.1, 1.85, FONC))
    c.append(pnt(0, 1, "otInk"))
    c.append(noeud(1.45, 5.5, r"$e^x$", "east", coul=BLEU, fond=False))
    c += legende([(r"près de $0$, $e^x$ (en bleu) et ses polynômes de Taylor :", "otInk"),
                  (r"$1 + x$ (orange), $1 + x + \frac{x^2}{2}$ (vert), $1 + x + \frac{x^2}{2} + \frac{x^3}{6}$ (rouge)", "otInk")])
    return figure(c)


def ex1_produit():
    c = [axe(-1.65, 1.75, -0.75, 5.6, [-1, 1], [1, 2, 3, 4, 5], w=6.0, h=4.2,
             autres=r", xticklabels={{},$1$}")]
    c.append(courbe(p_produit, -1.6, 1.62, POLY, y0=-0.7, y1=5.5))
    c.append(courbe(f_produit, -1.6, 1.62, FONC))
    c.append(noeud(1.15, 1.5, r"$e^x\sin x$", "west", coul=BLEU, fond=False))
    c += legende([(r"$e^x \sin x = x + x^2 + \frac{x^3}{3} + o(x^3)$ : les deux courbes", "otInk"),
                  (r"se confondent près de $0$ (polynôme en orange)", ORANGE)])
    return figure(c)


def ex1_racine():
    c = [axe(-0.65, 1.6, -0.4, 2.6, [-0.5, 0.5, 1, 1.5], [1, 2], w=6.0, h=4.0)]
    c.append(courbe(p_racine, -0.5, 1.5, POLY, y0=0, y1=2.55))
    c.append(courbe(f_racine, -0.5, 1.5, FONC, n=400))
    c.append(pnt(-0.5, 0, BLEU))
    c.append(noeud(1.5, f_racine(1.5), r"$\sqrt{1 + 2x}$", "north west", coul=BLEU))
    c += legende([(r"$\sqrt{1 + 2x} = 1 + x - \frac{x^2}{2} + \frac{x^3}{2} + o(x^3)$", "otInk"),
                  (r"le polynôme (orange) s’écarte loin de $0$", ORANGE)])
    return figure(c)


def ex1_tan():
    c = [axe(-1.45, 1.5, -4.2, 4.2, [-1, 1], [-4, -2, 2, 4], w=5.6, h=4.4)]
    c.append(courbe(p_tan, -1.35, 1.35, POLY))
    c.append(courbe(tan, -1.33, 1.33, FONC, n=300))
    c.append(rf"  \draw[guide] (axis cs:{r4(pi / 2)},-4.2) -- (axis cs:{r4(pi / 2)},4.2);")
    c.append(rf"  \draw[guide] (axis cs:{r4(-pi / 2)},-4.2) -- (axis cs:{r4(-pi / 2)},4.2);")
    c.append(noeud(0.93, 3.0, r"$\tan x$", "east", coul=BLEU, fond=False))
    c += legende([(r"$\tan x = x + \frac{x^3}{3} + o(x^3)$ (polynôme en orange)", "otInk"),
                  (r"en pointillés gris : les asymptotes $x = \pm\frac{\pi}{2}$", "otMuted")])
    return figure(c)


def ex1_expcos():
    c = [axe(-2.3, 2.4, -0.3, 3.6, [-2, -1, 1, 2], [1, 2, 3], w=6.0, h=4.2)]
    c.append(courbe(p_expcos, -1.9, 1.9, POLY, y0=0, y1=3.45))
    c.append(courbe(f_expcos, -2.2, 2.2, FONC))
    c.append(pnt(0, e, ROUGE))
    c.append(noeud(1.05, 0.55, r"$e^{\cos x}$", "north west", coul=BLEU, fond=False))
    c += legende([(r"$e^{\cos x} = e\left(1 - \frac{x^2}{2} + \frac{x^4}{6}\right) + o(x^4)$", "otInk"),
                  (r"en $0$ (point rouge), elle vaut $e^{\cos 0} = e \approx 2{,}72$, et non $1$", ROUGE)])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : limites
# ---------------------------------------------------------------------------
def ex2_enonce():
    c = [axe(-1.65, 1.75, -1.6, 1.7, [-1, 1], [-1, 1], w=5.8, h=4.2)]
    c.append(courbe(lambda x: x, -1.6, 1.6, f"{ORANGE}, line width=1.3pt"))
    c.append(courbe(sin, -1.6, 1.6, FONC))
    c.append(noeud(1.25, 1.25, r"$y = x$", "south east", coul=ORANGE))
    c.append(noeud(1.6, sin(1.6), r"$\sin x$", "north west", coul=BLEU))
    c += legende([(r"près de $0$, $\sin x$ et $x$ sont presque égaux :", "otInk"),
                  (r"leur différence est très petite devant $x$", "otInk")])
    return figure(c)


def limite_fig(fn, a, b, lim, y0, y1, xt, yt, ytl, nom_lim, ligne1, ligne2, w=6.0, h=3.9):
    """Fonction non définie en 0 (rond vide), droite rouge à la hauteur de la limite, nommée à son bout."""
    marge = 0.15 * (b - a) / 6
    c = [axe(a - marge, b + marge, y0, y1, xt, yt, w=w, h=h,
             autres=", axis lines=left, x label style={at={(rel axis cs:1,0)}}, xticklabels={" + ",".join(f"${t}$" for t in xt)
             + "}, yticklabels={" + ",".join(ytl) + "}")]
    c.append(horiz(lim, a, b + marge))
    for m in ([p for p in points(fn, a, -1e-9, 120) if p[0] < -1e-6],
              [p for p in points(fn, 1e-9, b, 120) if p[0] > 1e-6]):
        m = [p for p in m if y0 <= p[1] <= y1]
        c.append(trace(m, FONC))
    c.append(pntv(0, lim))
    c.append(rf"  \node[anchor=west, text={ROUGE}, inner sep=1.2pt, xshift=2pt] at (axis cs:{r4(b + marge)},{r4(lim)}) {{{nom_lim}}};")
    c += legende([ligne1, ligne2])
    return figure(c)


def ex2_sin():
    return limite_fig(q_sin, -4, 4, 1 / 6, 0, 0.24, [-4, -2, 0, 2, 4], [0.1, 0.2], [r"$0{,}1$", r"$0{,}2$"], r"$\frac{1}{6}$",
                      (r"$\frac{x - \sin x}{x^3}$ tend vers $\frac{1}{6}$ en $0$", "otInk"),
                      (r"rond vide : la fonction n’est pas définie en $0$", ROUGE))


def ex2_inv():
    return limite_fig(q_inv, -2.2, 2.2, 1 / 3, 0, 1.4, [-2, -1, 0, 1, 2], [0.5, 1], [r"$0{,}5$", r"$1$"], r"$\frac{1}{3}$",
                      (r"$\frac{1}{\sin^2 x} - \frac{1}{x^2}$ tend vers $\frac{1}{3}$ en $0$", "otInk"),
                      (r"chaque terme tend vers $+\infty$, mais pas leur différence", ROUGE))


def ex2_puiss():
    c = [axe(0, 21, 2.0, 2.85, [5, 10, 15, 20], [2.2, 2.4, 2.6, 2.8], w=6.0, h=3.8,
             autres=r", axis lines=left, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}")]
    c.append(horiz(e, 0.5, 20.5))
    c.append(courbe(lambda x: e - e / (2 * x), 1.6, 20.5, POLY, y0=2.0, y1=2.85))
    c.append(courbe(q_puiss, 1, 20.5, FONC))
    c.append(pnt(1, 2, BLEU))
    c.append(noeud(20.5, e, r"$e$", "west", coul=ROUGE, fond=False))
    c += legende([(r"$\left(1 + \frac{1}{x}\right)^x$ (bleu) tend vers $e \approx 2{,}718$ par valeurs inférieures,", "otInk"),
                  (r"comme $e - \frac{e}{2x}$ (orange) : l’écart vaut environ $\frac{e}{2x}$", ORANGE)])
    return figure(c)


def ex2_cos():
    return limite_fig(q_cos, -3, 3, -1 / 12, -0.11, 0, [-3, -2, -1, 0, 1, 2, 3], [-0.1, -0.05], [r"$-0{,}1$", r"$-0{,}05$"], r"$-\frac{1}{12}$",
                      (r"$\frac{\cos x - e^{-x^2/2}}{x^4}$ tend vers $-\frac{1}{12}$ en $0$", "otInk"),
                      (r"il faut aller jusqu’à l’ordre $4$ : les termes en $x^2$ s’annulent", ROUGE))


# ---------------------------------------------------------------------------
# Exercice 3 : tangente, asymptote, extremum
# ---------------------------------------------------------------------------
def ex3_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    # à gauche : une courbe et sa tangente
    t.append(r"\draw[otMuted, line width=0.6pt, -{Stealth[length=2mm]}] (-0.2,0) -- (3.4,0);")
    t.append(r"\draw[otMuted, line width=0.6pt, -{Stealth[length=2mm]}] (0,-0.2) -- (0,2.6);")
    pts = " -- ".join(f"({1.6 + u:.3f},{0.9 + 0.35 * u + 0.45 * u * u:.3f})" for u in [i / 20 - 1.4 for i in range(57)])
    t.append(rf"\draw[{BLEU}, line width=1.4pt] {pts};")
    t.append(rf"\draw[{ORANGE}, line width=1.2pt] (0.2,{0.9 - 0.35 * 1.4:.3f}) -- (3.2,{0.9 + 0.35 * 1.6:.3f});")
    t.append(rf"\fill[otInk] (1.6,0.9) circle (2pt);")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at (1.6,-0.15) {{tangente en un point}};")
    # à droite : une courbe et son asymptote oblique
    x0 = 4.4
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2mm]}}] ({x0 - 0.2},0) -- ({x0 + 3.6},0);")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2mm]}}] ({x0},-0.2) -- ({x0},2.6);")
    t.append(rf"\draw[{ORANGE}, line width=1.2pt] ({x0 + 0.3},0.35) -- ({x0 + 3.5},{0.35 + 0.55 * 3.2:.3f});")
    pts = " -- ".join(f"({x0 + u:.3f},{0.35 + 0.55 * (u - 0.3) + 0.5 / u:.3f})" for u in [0.28 + i * 3.22 / 60 for i in range(61)])
    t.append(rf"\draw[{BLEU}, line width=1.4pt] {pts};")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({x0 + 1.8},-0.15) {{asymptote oblique}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at (3.9,-0.65) {{courbe en bleu ; tangente et asymptote en orange}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex3_tangente():
    c = [axe(-2.2, 2.3, -0.2, 3.4, [-2, -1, 1, 2], [1, 2, 3], w=6.0, h=4.2)]
    c.append(courbe(lambda x: 1 + x / 2, -2.1, 2.1, f"{ORANGE}, line width=1.2pt"))
    c.append(courbe(g_tangente, -2.1, 2.08, FONC))
    c.append(pnt(0, 1, ROUGE))
    c.append(noeud(2.08, g_tangente(2.08), r"$f$", "west", coul=BLEU))
    c.append(noeud(2.1, 2.05, r"$y = 1 + \frac{x}{2}$", "north west", coul=ORANGE))
    c += legende([(r"$f(x) = 1 + \frac{x}{2} + \frac{x^2}{6} + o(x^2)$ : près de $0$,", "otInk"),
                  (r"la courbe est au-dessus de sa tangente, car $\frac{x^2}{6} > 0$", BLEU)])
    return figure(c)


def ex3_asymptote():
    c = [axe(-6.3, 6.6, -6.5, 8.6, [-6, -4, -2, 2, 4, 6], [-6, -4, -2, 2, 4, 6, 8], w=6.0, h=4.8,
             autres=r", xticklabels={$-6$,$-4$,{},$2$,$4$,$6$}")]
    c.append(courbe(lambda x: x + 1, -6.2, 6.2, f"{ORANGE}, line width=1.2pt"))
    c.append(courbe(g_asymptote, -6.2, -0.05, FONC, n=200))
    c.append(courbe(g_asymptote, 0.3, 6.2, FONC, n=200))
    c.append(noeud(0.8, 5.0, r"$g$", "west", coul=BLEU, fond=False))
    c.append(pnt(1, e, ROUGE))
    c += legende([(r"$g(x) = x + 1 + \frac{1}{2x} + o\left(\frac{1}{x}\right)$ : asymptote $y = x + 1$ (orange)", "otInk"),
                  (r"courbe au-dessus en $+\infty$, au-dessous en $-\infty$", BLEU),
                  (r"minimum $g(1) = e$ (point rouge)", ROUGE)])
    return figure(c)


def ex3_extremum():
    c = [axe(-2.7, 2.8, 0.6, 2.8, [-2, -1, 1, 2], [1, 2], w=6.0, h=3.9, autres=r", axis lines=left")]
    c.append(courbe(lambda x: 1 + x ** 4 / 24, -2.6, 2.6, POLY, y0=0.6, y1=2.75))
    c.append(courbe(g_extremum, -2.6, 2.6, FONC))
    c.append(horiz(1, -2.6, 2.6, "guide"))
    c.append(pnt(0, 1, ROUGE))
    c += legende([(r"$h(x) = 1 + \frac{x^4}{24} + o(x^4)$ : minimum $h(0) = 1$ (point rouge)", "otInk"),
                  (r"la courbe (bleue) reste au-dessus de $y = 1$, alors que $h''(0) = 0$", BLEU)])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : les solutions de tan x = x
# ---------------------------------------------------------------------------
def branches(x0, x1, y0, y1):
    """Morceaux de la courbe de tan, coupés là où ils sortent de [y0, y1]."""
    morceaux, k = [], 0
    while k * pi - pi / 2 < x1:
        a, b = max(x0, k * pi - pi / 2), min(x1, k * pi + pi / 2)
        if a < b:
            ga = max(a, k * pi + atan(y0))
            gb = min(b, k * pi + atan(y1))
            if ga < gb:
                morceaux.append(points(tan, ga, gb, 120))
        k += 1
    return morceaux


def ex4_enonce():
    c = [axe(-0.4, 11.6, -4.5, 13.5, [], [], w=6.6, h=4.8,
             autres=r", xtick={1.5708,4.7124,7.8540,10.9956}, xticklabels={$\pi/2$,$3\pi/2$,$5\pi/2$,$7\pi/2$},"
                    r" xticklabel style={anchor=north east, xshift=-1.5pt}")]
    for k in range(4):
        c.append(rf"  \draw[guide] (axis cs:{r4(pi / 2 + k * pi)},-4.5) -- (axis cs:{r4(pi / 2 + k * pi)},13.5);")
    for m in branches(-0.3, 11.1, -4.4, 13.4):
        c.append(trace(m, FONC))
    c.append(courbe(lambda x: x, -0.3, 11.4, f"{ORANGE}, line width=1.2pt", n=2))
    for n in (1, 2, 3):
        xn = racine_tan(n)
        c.append(pnt(xn, xn, ROUGE))
        c.append(rf"  \node[anchor=south east, text={ROUGE}, inner sep=1.2pt, xshift=-2.5pt, yshift=1.5pt] at (axis cs:{r4(xn)},{r4(xn)}) {{$x_{n}$}};")
    c.append(noeud(6.6, 7.2, r"$y = x$", "south east", coul=ORANGE, fond=False))
    c += legende([(r"courbe de $\tan$ en bleu, droite $y = x$ en orange", "otInk"),
                  (r"pointillés : les asymptotes $x = \frac{\pi}{2} + k\pi$", "otMuted")], decale=24)
    return figure(c)


def ex4_existence():
    a, b = pi / 2, 3 * pi / 2
    x1 = racine_tan(1)
    c = [axe(1.3, 5.0, -6.5, 6.5, [], [-5, 5], w=6.0, h=4.2,
             autres=r", xtick={1.5708,3.1416,4.7124}, xticklabels={$\pi/2$,$\pi$,$3\pi/2$},"
                    r" xticklabel style={anchor=north west, xshift=1.5pt}")]
    c.append(rf"  \draw[guide] (axis cs:{r4(a)},-6.5) -- (axis cs:{r4(a)},6.5);")
    c.append(rf"  \draw[guide] (axis cs:{r4(b)},-6.5) -- (axis cs:{r4(b)},6.5);")
    phi = lambda x: tan(x) - x
    c.append(courbe(phi, a + 0.06, b - 0.02, FONC, n=400, y0=-6.2, y1=6.2))
    c.append(pnt(x1, 0, ROUGE))
    c.append(rf"  \node[anchor=south east, text={ROUGE}, inner sep=1.2pt, xshift=-2.5pt, yshift=1.5pt] at (axis cs:{r4(x1)},0) {{$x_1$}};")
    c.append(noeud(2.25, phi(2.25), r"$\varphi$", "north west", coul=BLEU))
    c += legende([(r"$\varphi(x) = \tan x - x$ croît de $-\infty$ à $+\infty$ sur $\left]\frac{\pi}{2}, \frac{3\pi}{2}\right[$", "otInk"),
                  (r"elle s’annule une seule fois, en $x_1$", ROUGE)])
    return figure(c)


def ex4_quotient():
    pts = [(n, racine_tan(n) / (n * pi)) for n in N_SUITE]
    c = [axe(0.3, 10.7, 0.95, 1.48, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 1.2, 1.4], r"$n$", w=6.0, h=3.6, autres=r", axis lines=left")]
    c.append(horiz(1, 0.5, 10.5))
    c.append(trace(pts, f"{BLEU}, line width=0.8pt, dash pattern=on 2pt off 1.6pt"))
    for n, q in pts:
        c.append(pnt(n, q, BLEU))
    c += legende([(r"$\frac{x_n}{n\pi}$ tend vers $1$ (droite rouge) : $x_n \sim n\pi$", "otInk")], decale=24)
    return figure(c)


def ex4_ecart():
    pts = [(n, racine_tan(n) - n * pi) for n in N_SUITE]
    c = [axe(0.3, 10.7, 1.3, 1.62, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1.4, 1.5], r"$n$", w=6.0, h=3.6,
             autres=r", axis lines=left, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}")]
    c.append(horiz(pi / 2, 0.5, 10.5))
    c.append(trace(pts, f"{BLEU}, line width=0.8pt, dash pattern=on 2pt off 1.6pt"))
    for n, q in pts:
        c.append(pnt(n, q, BLEU))
    c.append(noeud(10.5, pi / 2, r"$\frac{\pi}{2}$", "west", coul=ROUGE, fond=False))
    c += legende([(r"$x_n - n\pi$ tend vers $\frac{\pi}{2} \approx 1{,}571$ (droite rouge)", "otInk")], decale=24)
    return figure(c)


def ex4_terme():
    pts = [(n, n * pi + pi / 2 - racine_tan(n)) for n in N_SUITE]
    c = [axe(0.3, 10.7, 0, 0.34, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0.1, 0.2, 0.3], r"$n$", w=6.0, h=3.8,
             autres=r", axis lines=left, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}")]
    c.append(courbe(lambda u: 1 / (u * pi), 0.9, 10.5, POLY))
    for n, q in pts:
        c.append(pnt(n, q, BLEU))
    c += legende([(r"en bleu : $\varepsilon_n = n\pi + \frac{\pi}{2} - x_n$ ; en orange : $\frac{1}{n\pi}$", "otInk"),
                  (r"$\varepsilon_n \sim \frac{1}{n\pi}$ : les points rejoignent la courbe", "otInk")])
    return figure(c)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Développements limités};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Opérations sur les DL", "Calculs de limites", "Tangente, asymptote", "Sujet type concours"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, k = 6.75, 1.0, 0.62
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox - 1.6:.2f},{oy}) -- ({ox + 1.7:.2f},{oy});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox},{oy - 0.25:.2f}) -- ({ox},{oy + 2.7:.2f});")
    pe = " -- ".join(f"({ox + k * u:.3f},{oy + k * exp(u):.3f})" for u in [-2.4 + i * 3.45 / 60 for i in range(61)])
    pp = " -- ".join(f"({ox + k * u:.3f},{oy + k * (1 + u + u * u / 2):.3f})" for u in [-2.4 + i * 3.6 / 60 for i in range(61)])
    t.append(rf"\draw[{ORANGE}, line width=1.2pt, dash pattern=on 4pt off 2pt] {pp};")
    t.append(rf"\draw[{BLEU}, line width=1.5pt] {pe};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "exponentielle-et-ses-polynomes-de-taylor-pres-de-0": ex1_enonce(),
    "developpement-limite-de-exp-x-sin-x-ordre-3": ex1_produit(),
    "developpement-limite-de-racine-de-1-plus-2x-ordre-3": ex1_racine(),
    "developpement-limite-de-tan-x-ordre-3": ex1_tan(),
    "developpement-limite-de-exp-cos-x-ordre-4": ex1_expcos(),
    "sinus-et-x-presque-egaux-pres-de-0": ex2_enonce(),
    "limite-de-x-moins-sin-x-sur-x-cube-un-sixieme": ex2_sin(),
    "limite-de-1-sur-sin-carre-moins-1-sur-x-carre-un-tiers": ex2_inv(),
    "limite-de-1-plus-1-sur-x-puissance-x-egale-e": ex2_puiss(),
    "limite-a-l-ordre-4-cos-x-moins-exp-moins-x-carre-sur-2": ex2_cos(),
    "tangente-et-asymptote-oblique-position-de-la-courbe": ex3_enonce(),
    "courbe-au-dessus-de-sa-tangente-exp-x-moins-1-sur-x": ex3_tangente(),
    "asymptote-oblique-y-egal-x-plus-1-de-x-exp-1-sur-x": ex3_asymptote(),
    "minimum-plat-de-cos-x-plus-x-carre-sur-2": ex3_extremum(),
    "solutions-de-tan-x-egal-x-intersections": ex4_enonce(),
    "existence-et-unicite-de-x1-tan-x-moins-x-croissante": ex4_existence(),
    "x-n-equivalent-a-n-pi": ex4_quotient(),
    "x-n-moins-n-pi-tend-vers-pi-sur-2": ex4_ecart(),
    "developpement-asymptotique-de-x-n-terme-1-sur-n-pi": ex4_terme(),
    "carte-exercices-developpements-limites-calculs-et-limites": carte(),
}
