# -*- coding: utf-8 -*-
"""Figures de la notion « Techniques fondamentales de calcul différentiel et intégral » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 4) : courbes en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde et objets
secondaires en orange. Compilation :
    python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les courbes sont tracées point par point à partir des fonctions Python
ci-dessous (module math) : les valeurs affichées sont exactement celles que
vérifie verif_461.py. Largeur visée ≤ 6,9 cm (≈ 650 px) : affichage en taille
réelle sur téléphone.
"""
import math

PI = math.pi
E = math.e

PREAMBULE_EXTRA = r"""
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  vert/.style={otGreenDark,line width=1.35pt},
  orange/.style={otOrange!85!black,line width=1.2pt},
  tiret/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt},
  diag/.style={otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt},
  fleche/.style={otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flecheV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  flecheN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!80!black"

FIGURES = {}
XLAB = {}
TOLERE = {}


# ------------------------------------------------------------------ outils
def _n(v):
    return f"{v:.4f}"


def pts(f, a, b, n=160):
    """Coordonnées (x, f(x)) pour x de a à b, n intervalles."""
    out = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        out.append(f"({x:.4f},{f(x):.4f})")
    return " ".join(out)


def plot(f, a, b, style="courbe", n=160):
    return rf"\addplot[{style}] coordinates {{{pts(f, a, b, n)}}};"


def plot_xy(xs, ys, style="courbe"):
    return rf"\addplot[{style}] coordinates {{" + " ".join(f"({x:.4f},{y:.4f})" for x, y in zip(xs, ys)) + "};"


def param(fx, fy, a, b, style="courbe", n=200):
    xs = [fx(a + (b - a) * k / n) for k in range(n + 1)]
    ys = [fy(a + (b - a) * k / n) for k in range(n + 1)]
    return plot_xy(xs, ys, style)


def axe(opts, corps, apres=""):
    return ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, " + opts + "]\n" + corps +
            "\n\\end{axis}\n" + apres + "\\end{tikzpicture}")


def lab(x, y, texte, anchor="west", coul=N, extra=""):
    return rf"\node[anchor={anchor},text={coul},inner sep=1.2pt{extra}] at (axis cs:{_n(x)},{_n(y)}) {{{texte}}};"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# ------------------------------------------------------------------ fonctions utilisées
def f_bosse(x):          # cours I.2 : f(x) = 2x e^(1-x), maximum 2 en 1
    return 2 * x * math.exp(1 - x)


def f_ex1(x):            # exercice 1 : f(x) = x(3 - x)^2 / 2, maximum 2 en 1
    return x * (3 - x) ** 2 / 2


def f_etude(x):          # cours II.3
    return math.sin(x) / (2 + math.cos(x))


def f_parabole(x):       # cours II.1 (tangente)
    return 0.25 * (x - 0.5) ** 2 + 0.6


# =============================================================== COURS
# --- 1. translation de vecteur (2, 1)
FIGURES["c_transfo_1"] = axe(
    "width=5.1cm, height=3.3cm, xmin=-0.4, xmax=6.7, ymin=-0.4, ymax=3.7, xtick={1,2,3,4,5,6}, ytick={1,2,3}",
    "\n".join([
        plot(f_bosse, 0, 4.4),
        plot(lambda x: f_bosse(x - 2) + 1, 2, 6.4, "vert"),
        r"\draw[fleche,dash pattern=on 3pt off 2pt] (axis cs:1.12,2.06) -- (axis cs:2.86,2.93);",
        r"\pnt{1}{2} \pnt[otGreenDark]{3}{3}",
        lab(4.25, 0.55, r"$\mathcal{C}_f$", "south west", N),
        lab(5.35, 1.85, r"$\mathcal{C}_g$", "south west", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {$g(x) = f(x - 2) + 1$ :} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {translation de vecteur $(2, 1)$} ;" "\n")

# --- 2. affinité horizontale : f(2x)
FIGURES["c_transfo_2"] = axe(
    "width=5.4cm, height=3.0cm, xmin=-0.3, xmax=4.7, ymin=-0.3, ymax=2.7, xtick={1,2,3,4}, ytick={1,2}",
    "\n".join([
        plot(f_bosse, 0, 4.5),
        plot(lambda x: f_bosse(2 * x), 0, 2.25, "vert"),
        r"\draw[fleche] (axis cs:0.93,2.0) -- (axis cs:0.6,2.0);",
        r"\draw[fleche] (axis cs:3.9,0.398) -- (axis cs:2.12,0.398);",
        r"\pnt{1}{2} \pnt[otGreenDark]{0.5}{2} \pnt{4}{0.398} \pnt[otGreenDark]{2}{0.398}",
        lab(3.3, 0.95, r"$\mathcal{C}_f$", "south west", N),
        lab(2.05, 0.62, r"$\mathcal{C}_h$", "south west", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {$h(x) = f(2x)$ : abscisses divisées par $2$};" "\n")

# --- 3. corde et tangente
_A, _M = 1.5, 3.3
_fa, _fm = f_parabole(_A), f_parabole(_M)
_pente = (_fm - _fa) / (_M - _A)
FIGURES["c_tangente"] = axe(
    "width=5.2cm, height=3.6cm, xmin=-0.2, xmax=4.5, ymin=-0.2, ymax=3.6, xtick={1.5,3.3}, xticklabels={}, ytick=\\empty, grid=none",
    "\n".join([
        plot(f_parabole, 0.15, 4.25),
        plot(lambda x: _fa + _pente * (x - _A), 0.5, 4.1, "tiret"),
        plot(lambda x: _fa + 0.5 * (x - _A), 0.1, 4.4, "vert"),
        rf"\guidev{{{_A}}}{{{_fa:.4f}}} \guidev{{{_M}}}{{{_fm:.4f}}}",
        rf"\pnt{{{_A}}}{{{_fa:.4f}}} \pnt{{{_M}}}{{{_fm:.4f}}}",
        lab(_A - 0.05, _fa + 0.08, "$A$", "south east", N),
        lab(_M - 0.06, _fm + 0.05, "$M$", "south east", N),
        lab(2.9, 3.0, r"$\mathcal{C}_f$", "east", N),
        lab(4.15, 2.3, "corde", "south west", O_, ",font=\\otRegular\\fontsize{8.5}{10}\\selectfont"),
        lab(4.3, 2.0, "tangente", "north", V, ",font=\\otRegular\\fontsize{8.5}{10}\\selectfont"),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {quand $h \to 0$, la corde $(AM)$};" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {tend vers la tangente en $A$};" "\n")
XLAB["c_tangente"] = [(_A, "c", "a"), (_M, "c", "a + h")]

# --- 4. étude de sin x / (2 + cos x)
FIGURES["c_etude"] = axe(
    "width=5.5cm, height=2.9cm, xmin=-6.9, xmax=7.0, ymin=-0.8, ymax=0.95, xtick={-6.2832,-3.1416,2.0944,3.1416,6.2832}, "
    "xticklabels={}, ytick=\\empty",
    "\n".join([
        plot(f_etude, -6.6, 6.7, "courbe", 320),
        plot(f_etude, 0, PI, "otGreen,line width=3.2pt,opacity=0.85", 120),
        r"\guidev{2.0944}{0.57735}",
        r"\pnt[otGreenDark]{2.0944}{0.57735}",
        lab(2.3, 0.6, r"$\frac{\sqrt{3}}{3}$", "south west", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {en vert : l’étude sur $[0\,;\pi]$ ;} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {le reste s’en déduit par la symétrie} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-40pt]current axis.south) {de centre $O$, puis par translations} ;" "\n")
XLAB["c_etude"] = [(-6.2832, "c", r"-2\pi"), (-3.1416, "c", r"-\pi"), (2.0944, "c", r"\frac{2\pi}{3}"),
                   (3.4, "d", r"\pi"), (6.2832, "c", r"2\pi")]

# --- 5. inégalité de Jordan
FIGURES["c_jordan"] = axe(
    "width=5.0cm, height=3.4cm, xmin=-0.15, xmax=2.3, ymin=-0.12, ymax=1.3, xtick={1.5708}, xticklabels={}, ytick={1}",
    "\n".join([
        r"\addplot[fill=otGreen!22,draw=none] coordinates {" + pts(math.sin, 0, PI / 2, 60) + " " +
        " ".join(f"({x:.4f},{2 * x / PI:.4f})" for x in [PI / 2 - k * PI / 120 for k in range(61)]) + "} --cycle;",
        plot(math.sin, 0, 2.2),
        plot(lambda x: 2 * x / PI, 0, PI / 2, "vert"),
        r"\guides{1.5708}{1}",
        lab(1.64, 0.78, r"$y = \sin x$", "north west", N),
        lab(0.95, 0.42, r"$y = \frac{2x}{\pi}$", "north west", V),
    ]))
XLAB["c_jordan"] = [(1.5708, "c", r"\frac{\pi}{2}")]

# --- 6. réciproque : x^2 et racine carrée
_a6 = 1.2
FIGURES["c_reciproque"] = axe(
    "width=4.6cm, height=4.6cm, xmin=-0.15, xmax=2.15, ymin=-0.15, ymax=2.15, xtick={1,2}, ytick={1,2}",
    "\n".join([
        plot(lambda x: x, -0.1, 2.05, "diag"),
        plot(lambda x: x * x, 0, 1.43),
        plot(lambda x: math.sqrt(x), 0, 2.05, "vert", 240),
        plot(lambda x: _a6 ** 2 + 2 * _a6 * (x - _a6), 1.0, 1.42, "otNavy,line width=0.8pt"),
        plot(lambda x: _a6 + (x - _a6 ** 2) / (2 * _a6), 0.95, 1.95, "otGreenDark,line width=0.8pt"),
        r"\draw[otNavy,line width=1.6pt] (axis cs:-0.12,0) -- (axis cs:0.35,0);",
        r"\draw[otGreenDark,line width=1.6pt] (axis cs:0,-0.12) -- (axis cs:0,0.35);",
        rf"\pnt{{{_a6}}}{{{_a6 ** 2:.4f}}} \pnt[otGreenDark]{{{_a6 ** 2:.4f}}}{{{_a6}}}",
        lab(0.98, 1.95, r"$y = x^2$", "east", N),
        lab(1.95, 1.27, r"$y = \sqrt{x}$", "north", V),
        lab(2.0, 2.0, r"$y = x$", "south east", "otMuted"),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {pentes $2{,}4$ et $\frac{1}{2{,}4}$ aux points symétriques ;} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {en $O$ : tangente horizontale,} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-40pt]current axis.south) {tangente verticale pour la réciproque} ;" "\n")

# --- 7. exponentielle et logarithme
FIGURES["c_exp_ln"] = axe(
    "width=4.8cm, height=4.8cm, xmin=-2.3, xmax=3.3, ymin=-2.3, ymax=3.3, xtick={1,2,3}, ytick={1,2,3}",
    "\n".join([
        plot(lambda x: x, -2.2, 3.15, "diag"),
        plot(math.exp, -2.2, 1.17),
        plot(math.log, 0.105, 3.15, "vert", 240),
        r"\pnt{0}{1} \pnt[otGreenDark]{1}{0}",
        lab(1.05, 2.9, r"$y = \mathrm{e}^x$", "east", N),
        lab(2.6, 0.75, r"$y = \ln x$", "north west", V),
        lab(-1.0, -1.25, r"$y = x$", "north west", "otMuted"),
    ]))

# --- 8. fonctions puissances
FIGURES["c_puissances"] = axe(
    "width=4.8cm, height=4.6cm, xmin=-0.1, xmax=2.75, ymin=-0.1, ymax=2.75, xtick={1,2}, ytick={1,2}",
    "\n".join([
        plot(lambda x: x, 0, 2.6, "otMuted,line width=0.9pt"),
        plot(lambda x: x * x, 0, 1.6),
        plot(lambda x: math.sqrt(x), 0, 2.6, "vert", 260),
        plot(lambda x: 1 / x, 0.38, 2.6, "orange"),
        plot(lambda x: 1.0, 0, 2.6, "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.6pt"),
        r"\pnt[otMuted]{1}{1}",
        lab(1.55, 2.55, r"$\alpha = 2$", "east", N),
        lab(2.55, 1.6, r"$\alpha = \frac{1}{2}$", "south east", V),
        lab(2.3, 2.3, r"$\alpha = 1$", "south east", "otMuted"),
        lab(2.55, 0.42, r"$\alpha = -1$", "north east", O_),
        lab(0.08, 1.0, r"$\alpha = 0$", "south west", "otMuted"),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {courbes de $x \mapsto x^\alpha$ ;} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {toutes passent par $(1, 1)$} ;" "\n")

# --- 9. croissances comparées : x^3 et e^x
_c1, _c2 = 1.857184, 4.536403
FIGURES["c_croissances"] = axe(
    "width=5.6cm, height=3.8cm, xmin=-0.2, xmax=5.6, ymin=-12, ymax=205, xtick={1,2,3,4,5}, ytick={50,100,150,200}",
    "\n".join([
        plot(lambda x: x ** 3, 0, 5.6),
        plot(math.exp, 0, 5.3, "vert"),
        rf"\guidev{{{_c2}}}{{{_c2 ** 3:.3f}}}",
        rf"\pnt[otGreenDark]{{{_c2}}}{{{_c2 ** 3:.3f}}} \pnt{{{_c1}}}{{{_c1 ** 3:.3f}}}",
        lab(4.75, 58, r"$y = x^3$", "north west", N),
        lab(4.4, 175, r"$y = \mathrm{e}^x$", "east", V),
        lab(4.4, 98, r"$x \approx 4{,}54$", "south east", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {au-delà de $4{,}54$ : $\mathrm{e}^x > x^3$ pour toujours} ;" "\n")

# --- 10. e^x - 1 et ln(1 + x), tangentes y = x
FIGURES["c_inegalites"] = axe(
    "width=4.8cm, height=4.8cm, xmin=-2.0, xmax=2.7, ymin=-2.0, ymax=2.7, xtick={-1,1,2}, ytick={-1,1,2}",
    "\n".join([
        plot(lambda x: x, -1.9, 2.55, "tiret"),
        plot(lambda x: math.exp(x) - 1, -1.95, 1.28),
        plot(lambda x: math.log(1 + x), -0.86, 2.6, "vert", 240),
        r"\pnt[otOrange!85!black]{0}{0}",
        lab(-1.9, 1.55, r"$y = \mathrm{e}^x - 1$", "west", N),
        lab(2.6, -0.4, r"$y = \ln(1 + x)$", "north east", V),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {deux courbes réciproques,} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {de part et d’autre de leur} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-40pt]current axis.south) {tangente commune $y = x$} ;" "\n")

# --- 11. Arcsin
FIGURES["c_arcsin"] = axe(
    "width=4.6cm, height=4.6cm, xmin=-1.9, xmax=2.0, ymin=-1.95, ymax=2.0, xtick={-1,1}, ytick={-1.5708,1.5708}, "
    "yticklabels={$-\\frac{\\pi}{2}$,$\\frac{\\pi}{2}$}",
    "\n".join([
        plot(lambda x: x, -1.8, 1.8, "diag"),
        plot(math.sin, -PI / 2, PI / 2, "pale"),
        plot(math.asin, -1, 1, "courbe", 400),
        r"\draw[otGreenDark,line width=1.4pt] (axis cs:1,1.2) -- (axis cs:1,1.94);",
        r"\draw[otGreenDark,line width=1.4pt] (axis cs:-1,-1.2) -- (axis cs:-1,-1.94);",
        r"\draw[guide] (axis cs:1,0) -- (axis cs:1,1.5708) -- (axis cs:0,1.5708);",
        r"\pnt{1}{1.5708} \pnt{-1}{-1.5708}",
        lab(-0.15, 1.05, r"$y = \operatorname{Arcsin} x$", "east", N),
        lab(1.75, -0.4, r"$y = \sin x$", "north east", "otNavy!60"),
        lab(1.84, 1.84, r"$y = x$", "west", "otMuted"),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {tangentes verticales en $-1$ et en $1$} ;" "\n")

# --- 12. Arccos
FIGURES["c_arccos"] = axe(
    "width=4.8cm, height=4.8cm, xmin=-1.4, xmax=3.6, ymin=-1.4, ymax=3.6, xtick={-1,1,3.1416}, xticklabels={}, ytick={1,1.5708,3.1416}, "
    "yticklabels={$1$,$\\frac{\\pi}{2}$,$\\pi$}",
    "\n".join([
        plot(lambda x: x, -1.3, 3.45, "diag"),
        plot(math.cos, 0, PI, "pale"),
        plot(math.acos, -1, 1, "courbe", 400),
        r"\draw[guide] (axis cs:-1,0) -- (axis cs:-1,3.1416) -- (axis cs:0,3.1416);",
        r"\pnt{-1}{3.1416} \pnt{1}{0}",
        lab(0.15, 2.5, r"$y = \operatorname{Arccos} x$", "west", N),
        lab(3.3, -1.05, r"$y = \cos x$", "north east", "otNavy!60"),
        lab(3.48, 3.45, r"$y = x$", "west", "otMuted"),
    ]))
XLAB["c_arccos"] = [(-1, "c", "-1"), (1, "h", "1"), (3.1416, "h", r"\pi")]

# --- 13. Arctan
FIGURES["c_arctan"] = axe(
    "width=5.8cm, height=3.4cm, xmin=-6.3, xmax=6.5, ymin=-2.05, ymax=2.15, xtick={-4,-2,2,4}, ytick={-1.5708,1.5708}, "
    "yticklabels={$-\\frac{\\pi}{2}$,$\\frac{\\pi}{2}$}",
    "\n".join([
        r"\draw[asymptote] (axis cs:-6.2,1.5708) -- (axis cs:6.3,1.5708);",
        r"\draw[asymptote] (axis cs:-6.2,-1.5708) -- (axis cs:6.3,-1.5708);",
        plot(math.atan, -6.2, 6.3, "courbe", 240),
        lab(2.6, 0.85, r"$y = \operatorname{Arctan} x$", "north west", N),
    ]))

# --- 14. ch, sh, th
FIGURES["c_hyperboliques"] = axe(
    "width=5.0cm, height=4.8cm, xmin=-2.6, xmax=2.7, ymin=-3.2, ymax=3.7, xtick={-2,-1,1,2}, ytick={-3,-2,-1,1,2,3}",
    "\n".join([
        r"\draw[asymptote] (axis cs:-2.55,1) -- (axis cs:2.6,1);",
        r"\draw[asymptote] (axis cs:-2.55,-1) -- (axis cs:2.6,-1);",
        plot(math.cosh, -1.95, 1.95),
        plot(math.sinh, -1.9, 1.98, "vert"),
        plot(math.tanh, -2.55, 2.6, "orange"),
        lab(1.35, 3.3, r"$\operatorname{ch}$", "east", N),
        lab(1.93, 3.2, r"$\operatorname{sh}$", "west", V),
        lab(2.45, 0.92, r"$\operatorname{th}$", "north east", O_),
    ]))

# --- 15. cercle et hyperbole
_t15, _u15 = 0.95, 1.05
FIGURES["c_hyperbole"] = axe(
    "width=5.2cm, height=4.4cm, xmin=-1.35, xmax=3.0, ymin=-2.2, ymax=2.35, xtick={1,2}, ytick={-1,1}, axis equal image",
    "\n".join([
        param(math.cos, math.sin, 0, 2 * PI, "otNavy,line width=1.1pt"),
        param(math.cosh, math.sinh, -1.48, 1.48, "vert"),
        rf"\pnt{{{math.cos(_t15):.4f}}}{{{math.sin(_t15):.4f}}} \pnt[otGreenDark]{{{math.cosh(_u15):.4f}}}{{{math.sinh(_u15):.4f}}}",
        lab(-0.15, -1.3, r"$x^2 + y^2 = 1$", "north east", N),
        lab(2.35, -1.75, r"$x^2 - y^2 = 1$", "south west", V),
    ]),
    r"\node[noteN,anchor=north] at ([yshift=-14pt]current axis.south) {en bleu : le point $(\cos t, \sin t)$ du cercle} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {en vert : le point $(\operatorname{ch} u, \operatorname{sh} u)$} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-40pt]current axis.south) {de l’hyperbole} ;" "\n")

# --- 16. vitesse sur le cercle
_t16 = 0.45
_c16, _s16 = math.cos(_t16), math.sin(_t16)
FIGURES["c_vitesse"] = tikz("\n".join([
    r"\begin{scope}[x=1.9cm,y=1.9cm]",
    r"\draw[axe] (-1.3,0) -- (1.45,0);",
    r"\draw[axe] (0,-1.3) -- (0,1.4);",
    r"\draw[otNavy,line width=1.0pt] (0,0) circle (1);",
    rf"\draw[flecheN] (0,0) -- ({_c16:.4f},{_s16:.4f});",
    rf"\draw[flecheV] ({_c16:.4f},{_s16:.4f}) -- ({_c16 - 0.8 * _s16:.4f},{_s16 + 0.8 * _c16:.4f});",
    rf"\draw[otGreenDark,line width=0.6pt] ({0.88 * _c16:.4f},{0.88 * _s16:.4f}) -- ({0.88 * _c16 - 0.12 * _s16:.4f},{0.88 * _s16 + 0.12 * _c16:.4f}) -- ({_c16 - 0.12 * _s16:.4f},{_s16 + 0.12 * _c16:.4f});",
    rf"\fill[otNavy] ({_c16:.4f},{_s16:.4f}) circle (2.2pt);",
    r"\node[anchor=west,text=otNavy,inner sep=1.5pt] at (1.0,0.5) {$M(t)$};",
    r"\node[anchor=south east,text=otNavy,inner sep=1.5pt] at (0.5,0.27) {$z(t)$};",
    rf"\node[anchor=south west,text=otGreenDark,inner sep=1.5pt] at ({_c16 - 0.8 * _s16 + 0.05:.4f},{_s16 + 0.8 * _c16 - 0.02:.4f}) {{$z'(t) = \mathrm{{i}}\,z(t)$}};",
    r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.02,-0.02) {$O$};",
    r"\end{scope}",
    r"\node[noteV,anchor=north] at (0.3,-2.6) {la vitesse est le vecteur position};",
    r"\node[noteV,anchor=north] at (0.3,-3.0) {tourné d’un quart de tour};",
]))

# --- 17. intégrale et aire
def f_aire(t):
    return 1.0 + 0.55 * math.sin(1.3 * t - 0.4) + 0.12 * t


_a17, _x17 = 0.7, 3.4
FIGURES["c_aire"] = axe(
    "width=5.4cm, height=3.3cm, xmin=-0.2, xmax=4.6, ymin=-0.15, ymax=2.35, xtick={0.7,3.4}, xticklabels={}, ytick=\\empty",
    "\n".join([
        r"\addplot[fill=otNavy!16,draw=none] coordinates {(0.7,0) " + pts(f_aire, _a17, _x17, 80) + " (3.4,0)} --cycle;",
        plot(f_aire, 0.1, 4.4),
        rf"\draw[otNavy!70,line width=0.7pt] (axis cs:{_a17},0) -- (axis cs:{_a17},{f_aire(_a17):.4f});",
        rf"\draw[otNavy!70,line width=0.7pt] (axis cs:{_x17},0) -- (axis cs:{_x17},{f_aire(_x17):.4f});",
        lab(2.05, 0.52, r"$F(x)$", "center", N, ",fill=none"),
        lab(4.3, f_aire(4.3) + 0.08, r"$\mathcal{C}_f$", "south east", N),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {$F(x) = \int_{a}^{x} f(t)\,\mathrm{d}t$ : l’aire colorée, fonction de $x$} ;" "\n")
XLAB["c_aire"] = [(_a17, "c", "a"), (_x17, "c", "x")]

# --- 18. quart de disque
_t18 = 0.6
FIGURES["c_quart_disque"] = tikz("\n".join([
    r"\begin{scope}[x=3.2cm,y=3.2cm]",
    r"\fill[otGreen!25] (0,0) -- (1,0) arc (0:90:1) -- cycle;",
    r"\draw[axe] (-0.08,0) -- (1.25,0);",
    r"\draw[axe] (0,-0.08) -- (0,1.22);",
    r"\draw[otNavy,line width=1.3pt] (1,0) arc (0:90:1);",
    rf"\draw[otNavy,line width=0.8pt] (0,0) -- ({math.sin(_t18):.4f},{math.cos(_t18):.4f});",
    rf"\draw[guide] ({math.sin(_t18):.4f},{math.cos(_t18):.4f}) -- ({math.sin(_t18):.4f},0);",
    rf"\fill[otNavy] ({math.sin(_t18):.4f},{math.cos(_t18):.4f}) circle (2.1pt);",
    rf"\draw[otGreenDark,line width=0.7pt] (0,0.25) arc (90:{90 - math.degrees(_t18):.2f}:0.25);",
    rf"\node[text=otGreenDark,inner sep=1pt] at ({0.33 * math.sin(_t18 / 2):.4f},{0.33 * math.cos(_t18 / 2):.4f}) {{$t$}};",
    rf"\node[anchor=north,text=otNavy,inner sep=1.5pt] at ({math.sin(_t18):.4f},-0.02) {{$\sin t$}};",
    r"\node[anchor=north,text=otMuted,inner sep=1.5pt] at (1,-0.02) {$1$};",
    r"\node[anchor=east,text=otMuted,inner sep=1.5pt] at (-0.02,1) {$1$};",
    r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.01,-0.01) {$O$};",
    r"\node[text=otGreenDark,align=center,font=\normalsize] at (0.76,0.25) {aire\\$\dfrac{\pi}{4}$};",
    r"\node[anchor=south west,text=otNavy,inner sep=1.5pt] at (0.74,0.72) {$y = \sqrt{1 - x^2}$};",
    r"\end{scope}",
]))

# --- 19. famille de solutions de y' + 2xy = 2x e^(-x^2)
def sol19(c):
    return lambda x: (x * x + c) * math.exp(-x * x)


_fam19 = [-1.0, -0.5, 0.0, 0.5, 1.5, 2.0, 2.5]
FIGURES["c_famille"] = axe(
    "width=5.4cm, height=3.6cm, xmin=-3.1, xmax=3.2, ymin=-1.15, ymax=2.75, xtick={-2,-1,1,2}, ytick={-1,1,2}",
    "\n".join([plot(sol19(c), -3.0, 3.0, "pale", 200) for c in _fam19] + [
        plot(sol19(1.0), -3.0, 3.0, "vert", 200),
        r"\pnt[otGreenDark]{0}{1}",
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {en vert : $y = (x^2 + 1)\,\mathrm{e}^{-x^2}$, telle que $y(0) = 1$ ;} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {en bleu clair : d’autres valeurs de $C$} ;" "\n")

# --- 20. charge d'un condensateur (E = 1, tau = 1)
FIGURES["c_rc"] = axe(
    "width=5.1cm, height=3.2cm, xmin=-0.2, xmax=5.9, ymin=-0.1, ymax=1.3, xtick={1,2,3,4,5}, xticklabels={}, ytick={0.632,1}, "
    "yticklabels={$0{,}63\\,E$,$E$}",
    "\n".join([
        r"\draw[asymptote] (axis cs:0,1) -- (axis cs:5.8,1);",
        plot(lambda t: 1 - math.exp(-t), 0, 5.8),
        r"\draw[otGreenDark,line width=1pt,dash pattern=on 4pt off 2pt] (axis cs:0,0) -- (axis cs:1.12,1.12);",
        r"\guides{1}{0.6321}",
        r"\pnt[otGreenDark]{1}{1} \pnt{1}{0.6321}",
        lab(3.2, 0.82, r"$u(t) = E\left(1 - \mathrm{e}^{-t/\tau}\right)$", "north west", N),
        lab(1.15, 1.1, "tangente en 0", "west", V, ",font=\\otRegular\\fontsize{8.5}{10}\\selectfont"),
    ]))
XLAB["c_rc"] = [(1, "c", r"\tau"), (2, "c", r"2\tau"), (3, "c", r"3\tau"), (4, "c", r"4\tau"), (5, "c", r"5\tau")]


# --- 21. oscillateur amorti : trois régimes, omega0 = 1, x(0) = 1, x'(0) = 0
def x_aperiodique(t, lam=2.0):
    d = math.sqrt(lam * lam - 1)
    r1, r2 = -lam + d, -lam - d
    a = -r2 / (r1 - r2)
    b = r1 / (r1 - r2)
    return a * math.exp(r1 * t) + b * math.exp(r2 * t)


def x_critique(t):
    return (1 + t) * math.exp(-t)


def x_pseudo(t, lam=0.15):
    om = math.sqrt(1 - lam * lam)
    return math.exp(-lam * t) * (math.cos(om * t) + lam / om * math.sin(om * t))


FIGURES["c_amorti"] = axe(
    "width=5.5cm, height=3.4cm, xmin=-0.4, xmax=17.2, ymin=-1.05, ymax=1.3, xtick=\\empty, ytick={-1,1}, xlabel={$t$}, ylabel={$x$}",
    "\n".join([
        plot(lambda t: math.exp(-0.15 * t), 0, 16.5, "otNavy!40,line width=0.7pt,dash pattern=on 3pt off 2pt"),
        plot(lambda t: -math.exp(-0.15 * t), 0, 16.5, "otNavy!40,line width=0.7pt,dash pattern=on 3pt off 2pt"),
        plot(x_pseudo, 0, 16.5, "courbe", 330),
        plot(x_critique, 0, 16.5, "vert", 200),
        plot(x_aperiodique, 0, 16.5, "orange", 200),
    ]),
    r"\node[noteO,anchor=north] at ([yshift=-14pt]current axis.south) {orange : $\lambda = 2$, régime apériodique} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {vert : $\lambda = 1$, régime critique} ;" "\n"
    r"\node[noteN,anchor=north] at ([yshift=-40pt]current axis.south) {bleu : $\lambda = 0{,}15$, régime pseudo-périodique} ;" "\n")

# =============================================================== FICHE
FIGURES["f_circulaires"] = axe(
    "width=5.6cm, height=4.0cm, xmin=-3.3, xmax=3.5, ymin=-1.95, ymax=3.5, xtick={-3,-2,-1,1,2,3}, ytick={-1.5708,1.5708,3.1416}, "
    "yticklabels={$-\\frac{\\pi}{2}$,$\\frac{\\pi}{2}$,$\\pi$}",
    "\n".join([
        r"\draw[asymptote] (axis cs:-3.2,1.5708) -- (axis cs:-1.25,1.5708);",
        r"\draw[asymptote] (axis cs:2.45,1.5708) -- (axis cs:3.4,1.5708);",
        r"\draw[asymptote] (axis cs:-3.2,-1.5708) -- (axis cs:3.4,-1.5708);",
        plot(math.atan, -3.2, 3.4),
        plot(math.asin, -1, 1, "vert", 400),
        plot(math.acos, -1, 1, "orange", 400),
        lab(2.0, 0.95, r"$\operatorname{Arctan}$", "north west", N),
        lab(1.08, 1.45, r"$\operatorname{Arcsin}$", "west", V),
        lab(-1.05, 3.0, r"$\operatorname{Arccos}$", "east", O_),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {asymptotes de $\operatorname{Arctan}$ : $y = \pm\frac{\pi}{2}$} ;" "\n")

# =============================================================== EXERCICES
# --- nouveau-1
def _n1_axe(corps, opts="xmin=-0.3, xmax=3.5, ymin=-0.3, ymax=2.6, xtick={1,2,3}, ytick={1,2}", w="4.4cm", h="2.7cm"):
    return axe(f"width={w}, height={h}, " + opts, corps)


FIGURES["n1_f"] = _n1_axe("\n".join([
    plot(f_ex1, 0, 3),
    r"\guides{1}{2}",
    r"\pnt{0}{0} \pnt{1}{2} \pnt{3}{0}",
    lab(2.0, 1.15, r"$\mathcal{C}_f$", "south west", N),
]))

FIGURES["n1_g1"] = _n1_axe("\n".join([
    plot(f_ex1, 0, 3, "pale"),
    plot(lambda x: f_ex1(x + 1) + 1, -1, 2, "vert"),
    r"\draw[fleche,dash pattern=on 3pt off 2pt] (axis cs:0.9,2.08) -- (axis cs:0.12,2.9);",
    r"\pnt[otNavy!50]{1}{2} \pnt[otGreenDark]{0}{3}",
    lab(0.08, 3.05, r"$(0, 3)$", "south west", V),
    lab(2.0, 1.1, r"$\mathcal{C}_f$", "south west", "otNavy!60"),
    lab(-0.95, 1.6, r"$\mathcal{C}_{g_1}$", "east", V),
]), "xmin=-1.8, xmax=3.4, ymin=-0.3, ymax=3.7, xtick={-1,1,2,3}, ytick={1,2,3}", "4.8cm", "3.4cm")

FIGURES["n1_g2"] = _n1_axe("\n".join([
    plot(f_ex1, 0, 3, "pale"),
    plot(lambda x: f_ex1(2 * x), 0, 1.5, "vert"),
    r"\draw[fleche] (axis cs:0.92,2.0) -- (axis cs:0.6,2.0);",
    r"\pnt[otNavy!50]{1}{2} \pnt[otGreenDark]{0.5}{2} \pnt[otGreenDark]{1.5}{0}",
    lab(0.46, 2.12, r"$\left(\frac{1}{2}, 2\right)$", "south", V),
    lab(2.0, 1.1, r"$\mathcal{C}_f$", "south west", "otNavy!60"),
    lab(1.1, 0.55, r"$\mathcal{C}_{g_2}$", "east", V),
]))

FIGURES["n1_g3"] = _n1_axe("\n".join([
    plot(lambda x: f_ex1(abs(x)), -3, 3, "vert", 240),
    r"\pnt[otGreenDark]{-1}{2} \pnt[otGreenDark]{1}{2}",
    lab(-1.0, 2.1, r"$(-1, 2)$", "south", V),
    lab(1.0, 2.1, r"$(1, 2)$", "south", V),
    lab(2.3, 0.75, r"$\mathcal{C}_{g_3}$", "south west", V),
]), "xmin=-3.5, xmax=3.6, ymin=-0.3, ymax=2.75, xtick={-3,-2,-1,1,2,3}, ytick={1,2}, yticklabels={}", "5.4cm", "2.7cm")


def h_n1(x):
    return math.sin(x) ** 2 * math.cos(x)


FIGURES["n1_h"] = axe(
    "width=5.2cm, height=2.9cm, xmin=-6.8, xmax=7.0, ymin=-0.55, ymax=0.62, xtick={-6.2832,-3.1416,3.1416,6.2832}, "
    "xticklabels={}, ytick=\\empty",
    "\n".join([
        plot(h_n1, -6.6, 6.7, "courbe", 360),
        plot(h_n1, 0, PI / 2, "otGreen,line width=3.2pt,opacity=0.85", 80),
        r"\fill[otOrange!85!black] (axis cs:1.5708,0) circle (2.3pt);",
        lab(1.66, 0.03, r"$\Omega$", "south west", O_),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {en vert : l’étude sur $\left[0\,;\frac{\pi}{2}\right]$, puis} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {symétrie de centre $\Omega\left(\frac{\pi}{2}, 0\right)$,} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-40pt]current axis.south) {symétrie d’axe $(Oy)$ et translations} ;" "\n")
XLAB["n1_h"] = [(-6.2832, "c", r"-2\pi"), (-3.1416, "h", r"-\pi"), (3.1416, "h", r"\pi"), (6.2832, "c", r"2\pi")]

# --- nouveau-2 : 3^x et 2^(x+1)
_x0n2 = math.log(2) / math.log(1.5)
FIGURES["n2_puissances"] = axe(
    "width=5.0cm, height=3.6cm, xmin=-1.3, xmax=2.9, ymin=-0.4, ymax=9.5, xtick={-1,1,2}, ytick={2,4,6,8}",
    "\n".join([
        plot(lambda x: 3 ** x, -1.2, 2.04),
        plot(lambda x: 2 ** (x + 1), -1.2, 2.2, "orange"),
        rf"\sol{{{_x0n2:.4f}}}{{2.85}}",
        rf"\guidev{{{_x0n2:.4f}}}{{{3 ** _x0n2:.4f}}}",
        rf"\pnt[otGreenDark]{{{_x0n2:.4f}}}{{{3 ** _x0n2:.4f}}}",
        lab(1.92, 8.9, r"$y = 3^x$", "east", N),
        lab(2.25, 8.5, r"$y = 2^{x+1}$", "west", O_),
        lab(1.62, 0.15, r"$x_0 \approx 1{,}71$", "south east", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {$3^x > 2^{x+1}$ pour $x > x_0 = \frac{\ln 2}{\ln(3/2)}$} ;" "\n")

# --- nouveau-3 : Arcsin(sin x) et phi
FIGURES["n3_dents"] = axe(
    "width=6.0cm, height=3.0cm, xmin=-6.9, xmax=7.0, ymin=-2.25, ymax=2.3, xtick={-4.7124,-1.5708,1.5708,4.7124}, xticklabels={}, "
    "ytick=\\empty",
    "\n".join([
        plot_xy([-2 * PI, -3 * PI / 2, -PI / 2, PI / 2, 3 * PI / 2, 2 * PI], [0, PI / 2, -PI / 2, PI / 2, -PI / 2, 0], "vert"),
        r"\draw[guide] (axis cs:1.5708,0) -- (axis cs:1.5708,1.5708);",
        r"\draw[guide] (axis cs:-1.5708,0) -- (axis cs:-1.5708,-1.5708);",
        r"\pnt[otGreenDark]{1.5708}{1.5708} \pnt[otGreenDark]{-1.5708}{-1.5708}",
        lab(1.5708, 1.66, r"$\frac{\pi}{2}$", "south", V),
        lab(-1.5708, -1.66, r"$-\frac{\pi}{2}$", "north", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {$y = x$ sur $\left[-\frac{\pi}{2}\,;\frac{\pi}{2}\right]$, $y = \pi - x$ sur $\left[\frac{\pi}{2}\,;\frac{3\pi}{2}\right]$} ;" "\n")
XLAB["n3_dents"] = [(-4.7124, "c", r"-\frac{3\pi}{2}"), (-1.5708, "h", r"-\frac{\pi}{2}"), (1.5708, "c", r"\frac{\pi}{2}"),
                    (4.7124, "h", r"\frac{3\pi}{2}")]

_x1n3 = (-3 + math.sqrt(17)) / 4
_x2n3 = (-3 - math.sqrt(17)) / 4


def phi_n3(x):
    return math.atan(2 * x) + math.atan(x)


FIGURES["n3_phi"] = axe(
    "width=5.8cm, height=3.6cm, xmin=-5.2, xmax=5.3, ymin=-3.3, ymax=3.3, xtick={-4,-2,2,4}, xticklabels={}, ytick=\\empty",
    "\n".join([
        r"\draw[asymptote] (axis cs:-5.1,3.1416) -- (axis cs:5.2,3.1416);",
        r"\draw[asymptote] (axis cs:-5.1,-3.1416) -- (axis cs:5.2,-3.1416);",
        r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2pt] (axis cs:-5.1,0.7854) -- (axis cs:5.2,0.7854);",
        r"\draw[tiret] (axis cs:-5.1,-2.3562) -- (axis cs:5.2,-2.3562);",
        plot(phi_n3, -5.1, 5.2, "courbe", 240),
        rf"\guidev{{{_x1n3:.4f}}}{{0.7854}} \guidev{{{_x2n3:.4f}}}{{-2.3562}}",
        rf"\pnt[otGreenDark]{{{_x1n3:.4f}}}{{0.7854}} \pnt[otOrange!85!black]{{{_x2n3:.4f}}}{{-2.3562}}",
        lab(5.2, 2.35, r"$y = \varphi(x)$", "north east", N),
        lab(_x1n3 + 0.1, -0.05, r"$x_1$", "north west", V),
        lab(_x2n3 - 0.07, 0.05, r"$x_2$", "south east", O_),
        lab(-5.1, 0.82, r"$\frac{\pi}{4}$", "south west", V),
        lab(-5.1, -2.32, r"$-\frac{3\pi}{4}$", "south west", O_),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {asymptotes $y = \pm\pi$ ; $\varphi(x_1) = \frac{\pi}{4}$, $\varphi(x_2) = -\frac{3\pi}{4}$} ;" "\n")


# --- nouveau-4 : aire sous 1/(x^2 - x + 1), primitive sur R*
def f_n4(x):
    return 1 / (x * x - x + 1)


def _n4_aire(corrige):
    corps = [
        r"\addplot[fill=otNavy!16,draw=none] coordinates {(0,0) " + pts(f_n4, 0, 1, 80) + " (1,0)} --cycle;",
        plot(f_n4, -1.2, 2.2, "courbe", 200),
        r"\draw[otNavy!70,line width=0.7pt] (axis cs:1,0) -- (axis cs:1,1);",
        lab(1.55, 0.95, r"$y = \frac{1}{x^2 - x + 1}$", "south west", N),
    ]
    if corrige:
        corps.append(lab(0.5, 0.55, r"$I \approx 1{,}21$", "center", V, ",fill=none"))
    return axe("width=5.2cm, height=3.0cm, xmin=-1.3, xmax=2.4, ymin=-0.1, ymax=1.6, xtick={-1,1,2}, ytick={1}", "\n".join(corps))


FIGURES["n4_aire"] = _n4_aire(False)
FIGURES["n4_aire_corrige"] = _n4_aire(True)


def F_n4(x):
    return -1 / x - 1 if x < 0 else -1 / x + 1


FIGURES["n4_F"] = axe(
    "width=4.6cm, height=3.6cm, xmin=-3.6, xmax=3.7, ymin=-3.6, ymax=3.6, xtick={-3,-2,2,3}, xticklabels={}, ytick={-3,-2,2,3}, yticklabels={$-3$,,$2$,$3$}",
    "\n".join([
        r"\draw[asymptote] (axis cs:-3.5,-1) -- (axis cs:-0.05,-1);",
        r"\draw[asymptote] (axis cs:0.05,1) -- (axis cs:3.6,1);",
        plot(F_n4, -3.5, -0.385, "vert", 200),
        plot(F_n4, 0.385, 3.6, "vert", 200),
        r"\pnt[otGreenDark]{-1}{0} \pnt[otGreenDark]{1}{0}",
        lab(-3.4, -1.12, r"$y = -\frac{1}{x} - 1$", "north west", V),
        lab(3.5, 1.12, r"$y = -\frac{1}{x} + 1$", "south east", V),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {deux constantes différentes,} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {une par intervalle} ;" "\n")
XLAB["n3_phi"] = [(-4, "c", "-4"), (-2, "g", "-2"), (2, "c", "2"), (4, "c", "4")]
XLAB["n4_F"] = [(-3, "h", "-3"), (-2, "h", "-2"), (2, "c", "2"), (3, "c", "3")]


# --- nouveau-5 : ln x / x
def g_n5(x):
    return math.log(x) / x


def _n5(niveau):
    corps = [
        plot(g_n5, 0.7, 9.6, "courbe", 300),
        r"\guides{2.7183}{0.3679}",
        r"\pnt[otGreenDark]{2.7183}{0.3679}",
    ]
    if niveau:
        c = math.log(2) / 2
        corps += [
            rf"\draw[otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2pt] (axis cs:0.3,{c:.4f}) -- (axis cs:9.6,{c:.4f});",
            rf"\guidev{{2}}{{{c:.4f}}} \guidev{{4}}{{{c:.4f}}}",
            rf"\pnt[otGreenDark]{{2}}{{{c:.4f}}} \pnt[otGreenDark]{{4}}{{{c:.4f}}}",
            lab(9.5, c + 0.02, r"$y = \frac{\ln 2}{2}$", "south east", V),
        ]
        xl = [(1, "d", "1"), (2, "c", "2"), (2.7183, "c", r"\mathrm{e}"), (4, "c", "4"), (6, "c", "6"), (8, "c", "8")]
    else:
        corps += [lab(2.85, 0.4, r"$\left(\mathrm{e}, \frac{1}{\mathrm{e}}\right)$", "south west", V),
                  lab(7.0, 0.3, r"$y = \frac{\ln x}{x}$", "south west", N)]
        xl = [(1, "d", "1"), (2.7183, "c", r"\mathrm{e}"), (4, "c", "4"), (6, "c", "6"), (8, "c", "8")]
    return axe("width=5.3cm, height=3.6cm, xmin=-0.3, xmax=10.0, ymin=-0.58, ymax=0.52, xtick={1,2,2.7183,4,6,8}, "
               "xticklabels={}, ytick={-0.5,0.3679}, yticklabels={$-0{,}5$,$\\frac{1}{\\mathrm{e}}$}", "\n".join(corps)), xl


FIGURES["n5_g"], XLAB["n5_g"] = _n5(False)
FIGURES["n5_niveau"], XLAB["n5_niveau"] = _n5(True)

# --- nouveau-6 : vitesse du parachutiste
_g6, _vl6 = 9.8, 50.0
_t99 = _vl6 / (2 * _g6) * math.log(199)
FIGURES["n6_vitesse"] = axe(
    "width=5.6cm, height=3.4cm, xmin=-0.6, xmax=21.5, ymin=-3, ymax=62, xtick={5,10,15,20}, ytick={10,20,30,40,50}",
    "\n".join([
        r"\draw[asymptote] (axis cs:0,50) -- (axis cs:21,50);",
        plot(lambda t: _g6 * t, 0, 6.0, "tiret"),
        plot(lambda t: _vl6 * math.tanh(_g6 * t / _vl6), 0, 21, "courbe", 200),
        rf"\guides{{{_t99:.4f}}}{{{0.99 * _vl6:.4f}}}",
        rf"\pnt[otGreenDark]{{{_t99:.4f}}}{{{0.99 * _vl6:.4f}}}",
        lab(6.2, 58, r"$y = g\,t$", "north west", O_),
        lab(_t99 + 0.3, 3.0, r"$t \approx 13{,}5$", "south west", V),
        lab(20.8, 38, r"$v(t)$", "north east", N),
        lab(20.8, 50.5, r"$v_\ell = 50$", "south east", "otRed!85!black"),
    ]))

# --- nouveau-7 : symétrie x -> pi/2 - x
def j_n7(x):
    return math.cos(x) / (math.cos(x) + math.sin(x))


def k_n7(x):
    return math.sin(x) / (math.cos(x) + math.sin(x))


FIGURES["n7_sym"] = axe(
    "width=4.6cm, height=3.4cm, xmin=-0.12, xmax=1.85, ymin=-0.08, ymax=1.32, xtick={0.7854,1.5708}, xticklabels={}, ytick={0.5,1}, "
    "yticklabels={$\\frac{1}{2}$,$1$}",
    "\n".join([
        r"\addplot[fill=otNavy!16,draw=none] coordinates {(0,0) " + pts(j_n7, 0, PI / 2, 80) + " (1.5708,0)} --cycle;",
        r"\addplot[fill=otGreen!25,draw=none] coordinates {(0,1) " + pts(j_n7, 0, PI / 2, 80) + " (1.5708,1)} --cycle;",
        plot(j_n7, 0, PI / 2),
        plot(k_n7, 0, PI / 2, "vert"),
        r"\draw[otMuted,line width=0.6pt] (axis cs:0,1) -- (axis cs:1.5708,1) -- (axis cs:1.5708,0);",
        r"\draw[guide] (axis cs:0.7854,0) -- (axis cs:0.7854,1.2);",
        lab(0.3, 0.32, r"$J$", "center", N, ",fill=none"),
        lab(1.27, 0.68, r"$K$", "center", V, ",fill=none"),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {les deux aires sont symétriques} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {par rapport à la droite $x = \frac{\pi}{4}$} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-40pt]current axis.south) {et remplissent le rectangle} ;" "\n")
XLAB["n7_sym"] = [(0.7854, "c", r"\frac{\pi}{4}"), (1.5708, "c", r"\frac{\pi}{2}")]


# --- nouveau-8 : cuve, famille de solutions, concentration
FIGURES["n8_cuve"] = tikz("\n".join([
    r"\fill[otSky] (0.05,0.05) rectangle (2.95,1.55);",
    r"\draw[otNavy,line width=1pt] (0,2.4) -- (0,0) -- (3,0) -- (3,2.4);",
    r"\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,1.6) -- (3,1.6);",
    r"\draw[flecheN] (-0.9,2.85) -- (0.6,2.85) -- (0.6,1.9);",
    r"\draw[flecheV] (3.0,0.35) -- (4.1,0.35);",
    r"\node[noteN,anchor=south] at (-0.15,2.92) {$3$ L/min, $20$ g/L};",
    r"\node[noteV,anchor=north] at (3.6,0.25) {$2$ L/min};",
    r"\node[noteN] at (1.5,0.8) {volume $V(t)$\\sel $Q(t)$};",
    r"\node[noteF,anchor=west] at (3.08,1.6) {niveau};",
    r"\node[noteF,anchor=north] at (1.5,-0.12) {mélange homogène};",
]))


def sol_n8(c):
    return lambda x: (math.atan(x) + c) / (1 + x * x)


FIGURES["n8_famille"] = axe(
    "width=5.8cm, height=3.4cm, xmin=-4.2, xmax=4.3, ymin=-1.85, ymax=2.35, xtick={-4,4}, ytick=\\empty",
    "\n".join([plot(sol_n8(c), -4.1, 4.1, "pale", 200) for c in (-1.5, -0.75, 0.0, 0.5, 1.6, 2.2)] + [
        plot(sol_n8(1.0), -4.1, 4.1, "vert", 200),
        r"\pnt[otGreenDark]{0}{1}",
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {en vert : la solution telle que $y(0) = 1$} ;" "\n"
    r"\node[noteF,anchor=north] at ([yshift=-27pt]current axis.south) {en bleu clair : d’autres solutions de $(E_1)$} ;" "\n")


def c_n8(t):
    return 20 * (1 - (100 / (100 + t)) ** 3)


_t10 = 100 * (2 ** (1 / 3) - 1)
FIGURES["n8_concentration"] = axe(
    "width=4.6cm, height=3.4cm, xmin=-4, xmax=128, ymin=-1.2, ymax=23.5, xtick={20,40,60,80,100}, ytick={5,10,15,20}",
    "\n".join([
        r"\draw[asymptote] (axis cs:0,20) -- (axis cs:124,20);",
        plot(c_n8, 0, 100, "courbe", 200),
        plot(c_n8, 100, 124, "otNavy!40,line width=1.1pt,dash pattern=on 3pt off 2pt", 40),
        rf"\guides{{{_t10:.4f}}}{{10}}",
        rf"\guidev{{100}}{{{c_n8(100):.4f}}}",
        rf"\pnt[otGreenDark]{{{_t10:.4f}}}{{10}} \pnt[otOrange!85!black]{{100}}{{{c_n8(100):.4f}}}",
        lab(_t10 + 2, 9.4, r"$t \approx 26$", "north west", V),
        lab(100, 20.7, "débordement", "south east", O_, ",font=\\otRegular\\fontsize{8.5}{10}\\selectfont"),
        lab(55, 16.2, r"$c(t)$", "south east", N),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {concentration en g/L, temps en minutes} ;" "\n")


# --- nouveau-9 : spirale logarithmique
_a9 = 0.2


def spirale(corrige):
    R = 0.95
    l = [rf"\begin{{scope}}[x={R}cm,y={R}cm]",
         r"\draw[axe] (-2.4,0) -- (3.95,0);",
         r"\draw[axe] (0,-2.95) -- (0,1.95);"]
    pts_ = []
    for k in range(601):
        t = -2 * PI + 4 * PI * k / 600
        r = math.exp(_a9 * t)
        pts_.append(f"({r * math.cos(t):.4f},{r * math.sin(t):.4f})")
    l.append(r"\draw[otNavy,line width=1.2pt] plot coordinates {" + " ".join(pts_) + "};")
    l.append(r"\fill[otNavy] (1,0) circle (2pt);")
    l.append(r"\node[anchor=north west,text=otNavy,inner sep=1.5pt] at (1.02,-0.02) {$z(0) = 1$};")
    l.append(r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.02,-0.02) {$O$};")
    if corrige:
        th = math.atan2(1, _a9)
        for t in (0.9, 2.9, 5.0):
            r = math.exp(_a9 * t)
            x, y = r * math.cos(t), r * math.sin(t)
            vx = _a9 * math.cos(t) - math.sin(t)
            vy = _a9 * math.sin(t) + math.cos(t)
            nv = math.hypot(vx, vy)
            vx, vy = 0.95 * vx / nv, 0.95 * vy / nv
            l.append(rf"\draw[otNavy!70,line width=0.7pt] (0,0) -- ({x:.4f},{y:.4f});")
            l.append(rf"\draw[guide] ({x:.4f},{y:.4f}) -- ({x * (1 + 0.5 / r):.4f},{y * (1 + 0.5 / r):.4f});")
            l.append(rf"\draw[flecheV] ({x:.4f},{y:.4f}) -- ({x + vx:.4f},{y + vy:.4f});")
            a0 = math.degrees(math.atan2(y, x))
            l.append(rf"\draw[otGreenDark,line width=0.7pt] ({x:.4f},{y:.4f}) ++({a0:.2f}:0.32) arc ({a0:.2f}:{a0 + math.degrees(th):.2f}:0.32);")
            l.append(rf"\fill[otNavy] ({x:.4f},{y:.4f}) circle (2pt);")
        l.append(r"\node[noteV,anchor=north] at (0.8,-3.0) {même angle $\theta = \operatorname{Arctan}(1/a) \approx 78{,}7^\circ$};")
        l.append(r"\node[noteV,anchor=north] at (0.8,-3.45) {en chaque point};")
    else:
        l.append(r"\node[noteF,anchor=north] at (0.8,-3.0) {trajectoire de $z(t) = \mathrm{e}^{(a + \mathrm{i})t}$,};")
        l.append(r"\node[noteF,anchor=north] at (0.8,-3.45) {$a = 0{,}2$ et $t \in [-2\pi\,;2\pi]$};")
    l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["n9_spirale"] = spirale(False)
FIGURES["n9_spirale_corrige"] = spirale(True)


# --- nouveau-10 : solutions bornées
def sol_n10(lam):
    return lambda x: lam * (math.exp(2 * x) - math.exp(-x)) - x / 3 * math.exp(-x)


FIGURES["n10_bornees"] = axe(
    "width=5.3cm, height=3.6cm, xmin=-0.15, xmax=4.3, ymin=-0.62, ymax=0.62, xtick={1,2,3,4}, xticklabels={}, ytick={-0.5,0.5}, "
    "yticklabels={$-0{,}5$,$0{,}5$}",
    "\n".join([plot(sol_n10(l_), 0, min(4.2, 0.5 * math.log(0.6 / abs(l_) + 1)), "pale", 160)
               for l_ in (-0.01, 0.01)] + [
        plot(sol_n10(0.0), 0, 4.2, "vert", 160),
        r"\pnt[otGreenDark]{0}{0}",
        lab(2.3, -0.15, r"$y = -\frac{x}{3}\,\mathrm{e}^{-x}$", "north west", V),
        lab(1.75, 0.45, r"$\lambda > 0$", "east", "otNavy!60"),
        lab(1.5, -0.5, r"$\lambda < 0$", "east", "otNavy!60"),
    ]),
    r"\node[noteF,anchor=north] at ([yshift=-14pt]current axis.south) {solutions telles que $y(0) = 0$ ;} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {seule la verte est bornée} ;" "\n")
XLAB["n10_bornees"] = [(1, "h", "1"), (2, "h", "2"), (3, "h", "3"), (4, "h", "4")]


# --- nouveau-11 : x e^x et W
def f_n11(x):
    return x * math.exp(x)


def W(y):
    """Réciproque de x -> x e^x sur [-1, +inf[ (Newton, puis bissection de sécurité)."""
    if y == -1 / E:
        return -1.0
    lo, hi = -1.0, max(1.0, math.log(y + 2) + 1)
    for _ in range(200):
        mi = (lo + hi) / 2
        if f_n11(mi) < y:
            lo = mi
        else:
            hi = mi
    return (lo + hi) / 2


FIGURES["n11_f"] = axe(
    "width=5.6cm, height=3.6cm, xmin=-5.3, xmax=1.6, ymin=-0.75, ymax=3.3, xtick={-5,-4,-3,-2,-1,1}, xticklabels={}, ytick={1,2,3}",
    "\n".join([
        plot(f_n11, -5.2, 1.05, "courbe", 240),
        r"\draw[guide] (axis cs:-1,0) -- (axis cs:-1,-0.3679);",
        r"\pnt{-1}{-0.3679}",
        lab(-0.12, 2.6, r"$y = x\,\mathrm{e}^x$", "east", N),
        lab(-1.0, -0.42, r"$\left(-1, -\frac{1}{\mathrm{e}}\right)$", "north", N),
    ]))
XLAB["n11_f"] = [(-5, "h", "-5"), (-4, "h", "-4"), (-3, "h", "-3"), (-2, "h", "-2"), (-1, "h", "-1"), (1, "c", "1")]

_ys11 = [-1 / E + (2.9 + 1 / E) * (k / 300) ** 2 for k in range(301)]
FIGURES["n11_W"] = axe(
    "width=4.8cm, height=4.8cm, xmin=-1.5, xmax=3.2, ymin=-1.5, ymax=3.2, xtick={1,2,3}, ytick={-1,1,2,3}, yticklabels={,$1$,$2$,$3$}",
    "\n".join([
        plot(lambda x: x, -0.8, 3.1, "diag"),
        plot(f_n11, -1.0, 1.05, "pale", 160),
        plot_xy(_ys11, [W(y) for y in _ys11], "courbe"),
        r"\draw[otGreenDark,line width=1.1pt] (axis cs:-0.4,-0.4) -- (axis cs:1.1,1.1);",
        r"\draw[otGreenDark,line width=1.6pt] (axis cs:-0.3679,-1.4) -- (axis cs:-0.3679,-0.6);",
        r"\draw[otNavy!45,line width=1.4pt] (axis cs:-1.4,-0.3679) -- (axis cs:-0.6,-0.3679);",
        r"\pnt{-0.3679}{-1} \pnt[otNavy!50]{-1}{-0.3679} \pnt[otGreenDark]{0}{0}",
        lab(3.1, 0.6, r"$y = W(x)$", "north east", N),
        lab(1.25, 2.9, r"$y = x\,\mathrm{e}^x$", "west", "otNavy!60"),
        lab(-0.42, -1.05, r"$\left(-\frac{1}{\mathrm{e}}, -1\right)$", "north east", V),
    ]),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {tangente $y = x$ en $O$ ;} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {tangente verticale en $-\frac{1}{\mathrm{e}}$} ;" "\n")

# --- nouveau-12 : schéma de l'oscillateur et courbes de résonance
FIGURES["n12_schema"] = tikz("\n".join([
    r"\fill[pattern=north east lines,pattern color=otMuted] (-0.25,-0.2) rectangle (0,1.7);",
    r"\draw[otMuted,line width=1pt] (0,-0.2) -- (0,1.7);",
    r"\draw[otNavy,line width=0.9pt] (0,1.15) -- (0.35,1.15) -- (0.5,1.4) -- (0.75,0.9) -- (1.0,1.4) -- (1.25,0.9) -- (1.5,1.4) -- (1.75,0.9) -- (1.9,1.15) -- (2.3,1.15);",
    r"\draw[otNavy,line width=0.9pt] (0,0.35) -- (0.9,0.35);",
    r"\draw[otNavy,line width=0.9pt] (0.9,0.15) -- (0.9,0.55);",
    r"\draw[otNavy,line width=0.9pt] (0.75,0.1) -- (1.45,0.1) (0.75,0.6) -- (1.45,0.6) (1.45,0.1) -- (1.45,0.6);",
    r"\draw[otNavy,line width=0.9pt] (1.45,0.35) -- (2.3,0.35);",
    r"\fill[otSky] (2.3,0) rectangle (3.3,1.5);",
    r"\draw[otNavy,line width=1pt] (2.3,0) rectangle (3.3,1.5);",
    r"\node[text=otNavy] at (2.8,0.75) {$m$};",
    r"\draw[flecheV] (3.3,0.75) -- (4.4,0.75);",
    r"\node[noteV,anchor=south] at (3.95,0.85) {$F(t)$};",
    r"\node[noteN,anchor=south] at (1.15,1.45) {ressort $k$};",
    r"\node[noteN,anchor=north] at (1.15,0.02) {frottement $h$};",
    r"\draw[otMuted,line width=0.6pt] (2.3,-0.35) -- (2.3,-0.55);",
    r"\draw[axe] (2.3,-0.45) -- (3.5,-0.45);",
    r"\node[noteF,anchor=west] at (3.55,-0.45) {$x(t)$};",
]))


def A_n12(w, lam, w0=1.0):
    return 1 / math.sqrt((w0 * w0 - w * w) ** 2 + 4 * lam * lam * w * w)


_lams12 = [0.1, 0.25, 0.5, 0.8]
_corps12 = [r"\draw[guide] (axis cs:1,0) -- (axis cs:1,5.4);"]
for lam in _lams12:
    st = "courbe" if lam == 0.1 else ("otNavy!75,line width=1.1pt" if lam == 0.25 else ("otNavy!50,line width=1.0pt" if lam == 0.5 else "otMuted,line width=1.0pt"))
    _corps12.append(plot(lambda w, lam=lam: A_n12(w, lam), 0, 2.2, st, 300))
for lam in (0.1, 0.25, 0.5):
    wr = math.sqrt(1 - 2 * lam * lam)
    _corps12.append(rf"\pnt[otGreenDark]{{{wr:.4f}}}{{{A_n12(wr, lam):.4f}}}")
for k, (lam, st) in enumerate([(0.1, "courbe"), (0.25, "otNavy!75,line width=1.1pt"), (0.5, "otNavy!50,line width=1.0pt"),
                               (0.8, "otMuted,line width=1.0pt")]):
    yk = 5.1 - 0.62 * k
    _corps12.append(rf"\draw[{st}] (axis cs:1.55,{yk:.2f}) -- (axis cs:1.75,{yk:.2f});")
    _corps12.append(lab(1.8, yk, rf"$\lambda = {str(lam).replace('.', '{,}')}$", "west", "otInk"))
FIGURES["n12_resonance"] = axe(
    "width=5.2cm, height=3.8cm, xmin=-0.08, xmax=2.35, ymin=-0.2, ymax=5.6, xtick={0.5,1,1.5,2}, xticklabels={}, ytick={1,2,3,4,5}, "
    "xlabel={$\\omega$}, ylabel={$A$}",
    "\n".join(_corps12),
    r"\node[noteV,anchor=north] at ([yshift=-14pt]current axis.south) {en vert : les maximums,} ;" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]current axis.south) {en $\omega_r = \sqrt{1 - 2\lambda^2}$ (ici $\omega_0 = 1$)} ;" "\n")
XLAB["n12_resonance"] = [(0.5, "c", "0{,}5"), (1, "c", r"\omega_0"), (1.5, "c", "1{,}5"), (2, "c", "2")]
