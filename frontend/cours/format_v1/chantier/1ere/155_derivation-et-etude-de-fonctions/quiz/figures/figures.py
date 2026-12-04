# -*- coding: utf-8 -*-
r"""Figures du quiz « Dérivation, variations et courbes représentatives » (mathématiques Première, notion 155).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du gabarit commun (otWeb, courbe, \pnt, \sol, \borneF, guide, cote, note).
Toutes les courbes et tangentes sont tracées point par point à partir des fonctions des énoncés (calcul Python),
domaine coupé à la fenêtre ; valeurs relues par verif_quiz.py (POINTS). Énoncés en bleu marine, sans réponse ;
corrigés en vert ; explications sous le repère.
"""
from math import sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  tanV/.style={otGreenDark,line width=1.1pt},
  tanN/.style={otOrange!85!black,line width=1.1pt},
  secG/.style={otMuted,line width=0.8pt,dash pattern=on 4pt off 2pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  coteV/.style={otGreenDark,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""
FIGURES = {}
POINTS = {}


def f(x):
    s = f"{x:.4f}"
    return "0.0000" if s == "-0.0000" else s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def courbe(g, a, b, style="courbe", n=90):
    pts = " ".join(f"({f(a + (b - a) * k / n)},{f(g(a + (b - a) * k / n))})" for k in range(n + 1))
    return f"\\addplot[{style}] coordinates {{{pts}}};\n"


def droite(p, m, a, b, style):
    """Droite y = p + m x tracée de a à b."""
    return f"\\draw[{style}] (axis cs:{f(a)},{f(p + m * a)}) -- (axis cs:{f(b)},{f(p + m * b)});\n"


def axe(fen, xt, yt, corps, grille=False, w=7.2, h=5.0, xl="$x$", yl="$y$", opts=""):
    xmin, xmax, ymin, ymax = fen
    g = "" if grille else "grid=none, "
    return (f"\\begin{{axis}}[otWeb, name=ax, {g}width={w}cm, height={h}cm, xmin={xmin}, xmax={xmax}, ymin={ymin}, "
            f"ymax={ymax}, xtick={{{xt}}}, ytick={{{yt}}}, xlabel={{{xl}}}, ylabel={{{yl}}}{', ' + opts if opts else ''}]\n"
            f"{corps}\\end{{axis}}\n")


def notes(lignes, pas=0.52):
    s = ""
    for i, (t, st) in enumerate(lignes):
        s += f"\\node[{st},anchor=north west,align=left] at ($(ax.outer south west)+(0.1,{-0.05 - pas * i:.2f})$) {{{t}}};\n"
    return s


def triangle(x0, y0, dx, m, lab_dx, lab_dy, cote_dx="below", cote_dy="right", pos_dy=0.5):
    """Triangle de pente : on avance de dx, on monte de m·dx (en vert)."""
    x1, y1 = x0 + dx, y0 + m * dx
    s = f"\\draw[otGreenDark,line width=0.9pt] (axis cs:{f(x0)},{f(y0)}) -- (axis cs:{f(x1)},{f(y0)}) -- (axis cs:{f(x1)},{f(y1)});\n"
    ax_ = "north" if cote_dx == "below" else "south"
    s += f"\\node[legV,anchor={ax_}] at (axis cs:{f((x0 + x1) / 2)},{f(y0)}) {{{lab_dx}}};\n"
    ay_ = "west" if cote_dy == "right" else "east"
    s += f"\\node[legV,anchor={ay_}] at (axis cs:{f(x1)},{f(y0 + (y1 - y0) * pos_dy)}) {{{lab_dy}}};\n"
    return s


# ====================================================================== quiz 1
def a1_corrige():
    g = lambda x: x * x - 7 * x + 8  # noqa: E731
    c = courbe(g, 0.5, 5.8)
    c += droite(4, -3, 0.25, 3.2, "tanV")
    c += r"\pnt[otGreenDark]{2}{-2}" "\n"
    c += r"\node[legV,anchor=north east] at (axis cs:1.85,-2.25) {$A(2\,;-2)$};" "\n"
    c += triangle(2, -2, 1, -3, "$+1$", "$-3$", cote_dx="above", pos_dy=0.27)
    POINTS["a1"] = {"f2": g(2), "pente": 2 * 2 - 7}
    s = axe((-0.6, 5.8, -5.9, 6.0), "1,3,4,5", "-4,-2,2,4", c)
    s += notes([(r"tangente $y = -3x + 4$ : coefficient directeur $f'(2) = -3$", "legV"),
                (r"ordonnée du point de contact : $f(2) = -3 \times 2 + 4 = -2$", "legV"),
                (r"(courbe tracée : un exemple, $f(x) = x^2 - 7x + 8$)", "legG")])
    return fig(s)


def a2_corrige():
    g = lambda x: 2 * x * x - x  # noqa: E731
    c = courbe(g, -0.45, 3.1)
    c += droite(-12, 9, 1.75, 3.25, "secG")   # sécante (AM), h = 1 : y = 9x − 12
    c += droite(-8, 7, 1.2, 3.25, "tanV")
    c += r"\pnt[otGreenDark]{2}{6}" "\n" r"\pnt{3}{15}" "\n"
    c += r"\node[legV,anchor=north west] at (axis cs:2.08,5.6) {$A$};" "\n"
    c += r"\node[legN,anchor=east] at (axis cs:2.9,15.3) {$M$};" "\n"
    POINTS["a2"] = {"A": (2, g(2)), "M": (3, g(3))}
    s = axe((-0.6, 3.8, -2.5, 19), "1,2,3", "5,10,15", c)
    s += notes([(r"sécante $(AM)$, en pointillés : pente $7 + 2h$", "legG"),
                (r"($9$ pour $h = 1$, point $M$ d'abscisse $3$)", "legG"),
                (r"$h$ tend vers $0$ : pente $7 = f'(2)$ (tangente)", "legV")])
    return fig(s)


def a3_fig(cor):
    g = lambda x: -0.25 * x * x + 0.5 * x + 3  # noqa: E731
    c = courbe(g, -2.1, 5.0)
    c += droite(4, -0.5, -1.4, 7.4, "tanV" if cor else "tanN")
    c += r"\pnt[" + ("otGreenDark" if cor else "otNavy") + "]{2}{3}\n"
    if cor:
        c += triangle(2, 3, 2, -0.5, "$+2$", "$-1$", cote_dx="above")
    else:
        c += r"\node[legN,anchor=south west] at (axis cs:2.05,3.2) {$A$};" "\n"
    POINTS["a3"] = {"A": (2, g(2)), "pente": -0.5 * 2 + 0.5}
    s = axe((-1.6, 7.6, -1.6, 5.6), "-1,1,2,3,4,5,6,7", "-1,1,2,3,4,5", c, grille=not cor,
            opts="yticklabels={$-1$,$1$,$2$,$3$,,$5$}")
    if cor:
        s += notes([(r"on avance de $2$, on descend de $1$ : $f'(2) = \dfrac{-1}{2} = -\dfrac{1}{2}$", "legV")], pas=0.7)
    return fig(s)


def a5_corrige():
    c = courbe(sqrt, 0, 9.2, n=120)
    c += droite(1, 0.25, -0.4, 9.2, "tanV")
    c += r"\pnt[otGreenDark]{4}{2}" "\n"
    c += r"\node[legV,anchor=north west] at (axis cs:4.15,1.85) {$(4\,;2)$};" "\n"
    POINTS["a5"] = {"A": (4, 2), "pente": 1 / (2 * sqrt(4))}
    s = axe((-0.8, 9.9, -0.7, 4.0), "1,2,4,6,8,9", "1,2,3", c, opts="yticklabel style={font=\\otRegular\\fontsize{8.5}{10}\\selectfont}")
    s += notes([(r"$f(4) = \sqrt{4} = 2$ et $f'(4) = 1/(2\sqrt{4}) = 1/4$", "legV"),
                (r"$T : y = \frac{1}{4}(x - 4) + 2$, soit $y = \frac{x}{4} + 1$", "legV")])
    return fig(s)


# ====================================================================== quiz 2
B4 = [
    (lambda x: -(x - 2) ** 2 + 1.5, (0.2, 3.8), r"$f'(x) = -2(x - 2)$", "maximum local en $2$", True),
    (lambda x: 1.5 * (x - 2) ** 2 - 1.5, (0.55, 3.45), r"$f'(x) = 3(x - 2)$", "minimum local en $2$", True),
    (lambda x: (x - 2) ** 3, (0.6, 3.4), r"$f'(x) = 3(x - 2)^2$", "croissante,\\\\sans extremum", True),
    (lambda x: -(x - 2) ** 3 / 3 - (x - 2), (0.5, 3.5), r"$f'(x) = -(x - 2)^2 - 1$", "strictement\\\\décroissante", False),
]


def b4_corrige():
    s = ""
    for i, (g, dom, titre, concl, horiz) in enumerate(B4):
        col, lig = i % 2, i // 2
        c = courbe(g, *dom)
        if horiz:
            c += f"\\draw[tanV] (axis cs:1.35,{f(g(2))}) -- (axis cs:2.65,{f(g(2))});\n"
        c += f"\\pnt[otGreenDark]{{2}}{{{f(g(2))}}}\n"
        s += (f"\\begin{{axis}}[otWeb, grid=none, name=p{i}, at={{({4.0 * col}cm,{-4.4 * lig}cm)}}, anchor=south west, "
              f"width=3.7cm, height=3.0cm, xmin=0, xmax=4.2, ymin=-3.2, ymax=3.2, xtick={{2}}, ytick=\\empty, "
              f"xlabel={{}}, ylabel={{}}, xticklabel style={{font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west}}]\n"
              f"{c}\\end{{axis}}\n")
        s += f"\\node[legN,anchor=south] at ($(p{i}.north)+(0,0.02)$) {{{titre}}};\n"
        s += f"\\node[legV,anchor=north] at ($(p{i}.south)+(0,-0.05)$) {{{concl}}};\n"
    POINTS["b4"] = {"n": len(B4)}
    return fig(s)


def b5_corrige():
    g = lambda x: x ** 3 - 12 * x + 5  # noqa: E731
    c = courbe(g, 0, 4)
    c += r"\draw[tanV] (axis cs:1.2,-11) -- (axis cs:2.8,-11);" "\n"
    c += r"\pnt[otGreenDark]{2}{-11}" "\n" r"\pnt{0}{5}" "\n" r"\pnt{4}{21}" "\n"
    c += r"\node[legV,anchor=north] at (axis cs:2,-11.8) {$(2\,;-11)$};" "\n"
    POINTS["b5"] = {"min": (2, g(2)), "bords": (g(0), g(4))}
    s = axe((-0.6, 4.8, -16, 25), "1,2,3,4", "-10,10,20", c)
    s += notes([(r"$f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$", "legV"),
                (r"sur $[0\,;4]$ : $f' < 0$ avant $2$, $f' > 0$ après", "legV"),
                (r"minimum $f(2) = -11$ ; $f(0) = 5$ et $f(4) = 21$", "legV")])
    return fig(s)


# ====================================================================== quiz 3
def c1_corrige():
    g = lambda x: x ** 3 - 6 * x  # noqa: E731
    c = courbe(g, -2.95, 2.95)
    c += r"\draw[guideV] (axis cs:-2,4) -- (axis cs:2,-4);" "\n"
    c += r"\pnt[otGreenDark]{2}{-4}" "\n" r"\pnt[otGreenDark]{-2}{4}" "\n" r"\pnt[otGreenDark]{0}{0}" "\n"
    c += r"\node[legV,anchor=north west] at (axis cs:2.1,-4.2) {$(2\,;-4)$};" "\n"
    c += r"\node[legV,anchor=south east] at (axis cs:-2.1,4.2) {$(-2\,;4)$};" "\n"
    POINTS["c1"] = {"pts": [(2, g(2)), (-2, g(-2))]}
    s = axe((-3.4, 3.4, -8.8, 8.8), "-3,-1,1,3", "-6,6", c)
    s += notes([(r"$f(-x) = -x^3 + 6x = -f(x)$ : $f$ est impaire", "legV"),
                (r"symétrie de centre $O$ : $(2\,;-4)$ et $(-2\,;4)$", "legV")])
    return fig(s)


def c3_fig(cor):
    k, xc = 0.4, 2
    L = 12 * k
    s = f"\\fill[otNavy!7] (0,0) rectangle ({f(L)},{f(L)});\n"
    for (u, v) in ((0, 0), (L - xc * k, 0), (0, L - xc * k), (L - xc * k, L - xc * k)):
        s += f"\\fill[otMuted!35] ({f(u)},{f(v)}) rectangle ({f(u + xc * k)},{f(v + xc * k)});\n"
    s += f"\\draw[otNavy,line width=1pt] ({f(xc * k)},0) -- ({f(L - xc * k)},0) -- ({f(L - xc * k)},{f(xc * k)}) -- ({f(L)},{f(xc * k)})"
    s += f" -- ({f(L)},{f(L - xc * k)}) -- ({f(L - xc * k)},{f(L - xc * k)}) -- ({f(L - xc * k)},{f(L)}) -- ({f(xc * k)},{f(L)})"
    s += f" -- ({f(xc * k)},{f(L - xc * k)}) -- (0,{f(L - xc * k)}) -- (0,{f(xc * k)}) -- ({f(xc * k)},{f(xc * k)}) -- cycle;\n"
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] ({f(xc * k)},{f(xc * k)}) rectangle ({f(L - xc * k)},{f(L - xc * k)});\n"
    cs, ls = ("coteV", "legV") if cor else ("coteN", "legN")
    s += f"\\draw[{cs}] (0,{f(L + 0.3)}) -- ({f(L)},{f(L + 0.3)});\n"
    s += f"\\node[{ls},anchor=south] at ({f(L / 2)},{f(L + 0.36)}) {{plaque : $12$ cm}};\n"
    s += f"\\draw[{cs}] ({f(L + 0.3)},0) -- ({f(L + 0.3)},{f(xc * k)});\n"
    s += f"\\node[{ls},anchor=west] at ({f(L + 0.38)},{f(xc * k / 2)}) {{{'$x = 2$' if cor else '$x$'}}};\n"
    if not cor:
        s += f"\\node[legG,anchor=north] at ({f(L / 2)},{f(xc * k / 2 + 0.1)}) {{on plie}};\n"
        return fig(s)
    s += f"\\draw[coteV] ({f(xc * k)},{f(L / 2)}) -- ({f(L - xc * k)},{f(L / 2)});\n"
    s += f"\\node[legV,anchor=south] at ({f(L / 2)},{f(L / 2 + 0.05)}) {{$12 - 2x = 8$}};\n"
    s += f"\\node[legG,anchor=north] at ({f(L / 2)},{f(xc * k / 2 + 0.1)}) {{on plie}};\n"
    s += (f"\\node[legV,anchor=north west,align=left] at (-0.2,-0.25) "
          f"{{boîte de $8 \\times 8 \\times 2$ : $V(2) = 2 \\times 8^2 = 128\\ \\mathrm{{cm^3}}$\\\\"
          f"$V'(x) = 12(x - 2)(x - 6)$ : $+$ puis $-$ sur ${{]0\\,;6[}}$}};\n")
    POINTS["c3"] = {"x": xc, "V": xc * (12 - 2 * xc) ** 2}
    return fig(s)


def fp(x):
    return 0.5 * (x + 1) * (x - 3)


def c4_fig(cor):
    c = courbe(fp, -2.2, 4.45)
    if cor:
        c += r"\sol{-2.5}{-1}" "\n" r"\sol{3}{5}" "\n" r"\borneF{-1}" "\n" r"\borneF{3}" "\n"
        c += r"\node[legV] at (axis cs:-1.9,0.75) {$+$};" "\n"
        c += r"\node[legV] at (axis cs:1,0.75) {$-$};" "\n"
        c += r"\node[legV] at (axis cs:4.3,0.75) {$+$};" "\n"
        c += r"\node[legV,anchor=north east] at (axis cs:-1.12,-0.22) {$-1$};" "\n"
        c += r"\node[legV,anchor=north west] at (axis cs:3.12,-0.22) {$3$};" "\n"
    POINTS["c4"] = {"racines": (-1, 3), "fp1": fp(1)}
    s = axe((-2.5, 5.0, -2.8, 4.6), "-2,-1,1,2,3,4", "-2,-1,1,2,3,4", c, grille=not cor, yl="$f'(x)$",
            opts="xticklabels={$-2$,,$1$,$2$,,$4$}, yticklabels={$-2$,,$1$,$2$,$3$,$4$}" if not cor
            else "xtick=\\empty, ytick=\\empty")
    if cor:
        s += notes([(r"$f'$ positive, puis négative sur ${]{-1}\,;3[}$, puis positive", "legV"),
                    (r"$f$ croît, décroît, puis croît :", "legV"),
                    (r"maximum local en $-1$, minimum local en $3$", "legV"),
                    (r"(le creux en $1$ : minimum de $f'$, pas de $f$)", "legG")])
    return fig(s)


def c5_corrige():
    g = lambda x: x * x + 16 / x  # noqa: E731
    c = courbe(g, 0.56, 5.33, n=120)
    c += r"\draw[guideV] (axis cs:0,12) -- (axis cs:6.2,12);" "\n"
    c += r"\pnt[otGreenDark]{2}{12}" "\n"
    c += r"\node[legV,anchor=north] at (axis cs:2,11.2) {$(2\,;12)$};" "\n"
    POINTS["c5"] = {"min": (2, g(2))}
    s = axe((-0.5, 6.6, -2, 34), "1,2,3,4,5,6", "10,20,30", c)
    s += notes([(r"$g'(x) = 2x - 16/x^2 = 2(x^3 - 8)/x^2$ : signe de $x - 2$", "legV"),
                (r"$g$ décroît sur ${]0\,;2]}$, croît sur $[2\,;+\infty[$ : minimum $g(2) = 12$", "legV")])
    return fig(s)


# ====================================================================== épreuve
def B(x):
    return -x ** 3 + 15 * x * x - 48 * x - 10


def base_B(extra, cor, yt="-150,-100,-50,50", xt="2,4,6,8,12"):
    c = courbe(B, 1, 12, n=120) + extra
    return axe((-0.4, 13.2, -175, 85), xt, yt, c, grille=not cor, w=7.4, h=5.4, yl="$B(x)$")


def ex_enonce():
    return fig(base_B("", False))


def x2_corrige():
    e = r"\draw[tanV] (axis cs:0.9,-54) -- (axis cs:3.1,-54);" "\n" r"\draw[tanV] (axis cs:6.9,54) -- (axis cs:9.1,54);" "\n"
    e += r"\pnt[otGreenDark]{2}{-54}" "\n" r"\pnt[otGreenDark]{8}{54}" "\n"
    e += r"\node[legV,anchor=north] at (axis cs:2,-62) {$(2\,;-54)$};" "\n"
    e += r"\node[legV,anchor=south] at (axis cs:8,60) {$(8\,;54)$};" "\n"
    POINTS["x2"] = {"min": (2, B(2)), "max": (8, B(8))}
    s = base_B(e, True, yt="-150,-100,50")
    s += notes([(r"$B'(x) = -3(x - 2)(x - 8)$", "legV"),
                (r"$B' < 0$ sur $[1\,;2[$, $B' > 0$ sur ${]2\,;8[}$, $B' < 0$ sur ${]8\,;12]}$", "legV"),
                (r"$B$ décroît, croît, puis décroît : maximum $B(8) = 54$", "legV")])
    return fig(s)


def x5_corrige():
    e = droite(-122, 24, 2.6, 6.2, "tanV")
    e += r"\pnt[otGreenDark]{4}{-26}" "\n"
    e += r"\node[legV,anchor=north west] at (axis cs:4.3,-30) {$(4\,;-26)$};" "\n"
    POINTS["x5"] = {"A": (4, B(4)), "pente": -3 * 16 + 30 * 4 - 48}
    s = base_B(e, True, yt="-150,-100,50")
    s += notes([(r"$B(4) = -26$ et $B'(4) = 24$", "legV"),
                (r"$T : y = 24(x - 4) - 26 = 24x - 122$", "legV")])
    return fig(s)


def x7_corrige():
    r = 5 + 3 * sqrt(3)
    e = f"\\sol{{5}}{{{f(r)}}}\n\\borneF{{5}}\n\\borneF{{{f(r)}}}\n"
    e += r"\node[legV,anchor=south east] at (axis cs:4.75,6) {$5$};" "\n"
    e += f"\\node[legV,anchor=south west] at (axis cs:{f(r + 0.25)},6) {{$5 + 3\\sqrt{{3}}$}};\n"
    POINTS["x7"] = {"bornes": (5, r)}
    s = base_B(e, True, yt="-150,-100,50", xt="2,8,12")
    s += notes([(r"$B(5) = 0$ ; $B(x) = -(x - 5)(x^2 - 10x - 2)$", "legV"),
                (r"$B(x) \ge 0$ sur $[5\,;5 + 3\sqrt{3}]$", "legV"),
                (r"soit de $500$ à environ $1\,020$ trottinettes", "legV")])
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = a3_fig(False), a3_fig(True)
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3_fig(False), c3_fig(True)
FIGURES["c4_enonce"], FIGURES["c4_corrige"] = c4_fig(False), c4_fig(True)
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x7_corrige"] = x7_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and "tanV" not in FIGURES[_n], _n
