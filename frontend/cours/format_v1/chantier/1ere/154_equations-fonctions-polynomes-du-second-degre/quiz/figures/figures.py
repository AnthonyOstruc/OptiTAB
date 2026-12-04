# -*- coding: utf-8 -*-
r"""Figures du quiz « Équations, fonctions polynômes du second degré » (mathématiques Première, notion 154).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du gabarit commun (otWeb, courbe, \pnt, \sol, \borneF, \borneO, guide, cote, note).
Toutes les courbes sont tracées point par point à partir des trinômes des énoncés (calcul Python, pas de pgfmath) ;
valeurs relues par verif_quiz.py (POINTS). Énoncés en bleu marine, sans réponse ; corrigés en vert ;
explications longues sous le repère (jamais sur la courbe).
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  flecheV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  coteV/.style={otGreenDark,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""
FIGURES = {}
POINTS = {}


def f(x):
    s = f"{x:.4f}"
    return "0.0000" if s == "-0.0000" else s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def courbe(g, a, b, style="courbe", n=90):
    pts = " ".join(f"({f(a + (b - a) * k / n)},{f(g(a + (b - a) * k / n))})" for k in range(n + 1))
    return f"\\addplot[{style}] coordinates {{{pts}}};\n"


def axe(fen, xt, yt, corps, grille=False, w=7.2, h=5.0, xl="$x$", yl="$y$", opts=""):
    xmin, xmax, ymin, ymax = fen
    g = "" if grille else "grid=none, "
    return (f"\\begin{{axis}}[otWeb, name=ax, {g}width={w}cm, height={h}cm, xmin={xmin}, xmax={xmax}, ymin={ymin}, "
            f"ymax={ymax}, xtick={{{xt}}}, ytick={{{yt}}}, xlabel={{{xl}}}, ylabel={{{yl}}}{', ' + opts if opts else ''}]\n"
            f"{corps}\\end{{axis}}\n")


def notes(lignes, pas=0.52):
    """Lignes d'explication sous le repère : [(texte, style)]."""
    s = ""
    for i, (t, st) in enumerate(lignes):
        s += f"\\node[{st},anchor=north west,align=left] at ($(ax.outer south west)+(0.1,{-0.05 - pas * i:.2f})$) {{{t}}};\n"
    return s


# ====================================================================== quiz 1
def a1_corrige():
    g = lambda x: -3 * (x + 2) ** 2 + 5  # noqa: E731
    c = r"\draw[guideV] (axis cs:-2,-3.8) -- (axis cs:-2,6.6);" "\n"
    c += courbe(g, -3.7, -0.3)
    c += r"\pnt[otGreenDark]{-2}{5}" "\n"
    c += r"\node[legV,anchor=south west] at (axis cs:-1.85,5.2) {$S$};" "\n"
    POINTS["a1"] = {"S": (-2, g(-2))}
    s = axe((-4.6, 1.4, -4, 7), "-4,-3,-1,1", "-2,2,4", c)
    s += notes([(r"$f(x) = -3\big(x - (-2)\big)^2 + 5$ : $\alpha = -2$ et $\beta = 5$", "legV"),
                (r"sommet $S(-2\,;5)$, axe de symétrie $x = -2$", "legV"),
                (r"$a = -3 < 0$ : $5$ est un maximum", "legV")])
    return fig(s)


def a2_corrige():
    g = lambda x: 2 * x * x - 12 * x + 13  # noqa: E731
    c = r"\draw[guideV] (axis cs:3,-5) -- (axis cs:3,0);" "\n"
    c += courbe(g, 0.5, 5.5)
    c += r"\pnt[otGreenDark]{3}{-5}" "\n"
    c += r"\node[legV,anchor=north] at (axis cs:3,-5.4) {$S(3\,;-5)$};" "\n"
    POINTS["a2"] = {"S": (3, g(3)), "f05": g(0.5)}
    s = axe((-0.5, 6.5, -8.5, 9), "1,2,4,5,6", "-4,4", c)
    s += notes([(r"$\alpha = -b/(2a) = 12/4 = 3$ et $\beta = f(3) = 18 - 36 + 13 = -5$", "legV"),
                (r"$a = 2 > 0$ : minimum $-5$, atteint en $x = 3$", "legV")])
    return fig(s)


def a3_fig(cor):
    g = lambda x: -(x - 1) ** 2 + 4  # noqa: E731
    c = courbe(g, -1.55, 3.55)
    if cor:
        for x, y in ((1, 4), (0, 3), (-1, 0), (3, 0)):
            c += f"\\pnt[otGreenDark]{{{x}}}{{{y}}}\n"
        c += r"\node[legV,anchor=south] at (axis cs:1,4.2) {$S(1\,;4)$};" "\n"
    POINTS["a3"] = {"pts": [(x, g(x)) for x in (-1, 0, 1, 2, 3)]}
    s = axe((-2.5, 4.5, -3, 5.8), "-2,-1,1,2,3,4", "-2,-1,1,2,3,4", c, grille=not cor,  # étiquettes ôtées aux points de la courbe
            opts="xticklabels={$-2$,,$1$,$2$,,$4$}, yticklabels={$-2$,$-1$,$1$,,,$4$}")
    if cor:
        s += notes([(r"sommet $S(1\,;4)$ et parabole tournée vers le bas :", "legV"),
                    (r"$f(x) = a(x - 1)^2 + 4$ avec $a < 0$", "legV"),
                    (r"$f(0) = 3$ : $a + 4 = 3$, donc $a = -1$", "legV")])
    return fig(s)


def a5_corrige():
    g = lambda x: x * x - 6 * x + 4  # noqa: E731
    r1, r2 = 3 - 5 ** 0.5, 3 + 5 ** 0.5
    c = courbe(g, -0.24, 6.24)
    c += f"\\borneF{{{f(r1)}}}\n\\borneF{{{f(r2)}}}\n"
    c += f"\\node[legV,anchor=north east] at (axis cs:{f(r1 - 0.1)},-0.35) {{$3 - \\sqrt{{5}}$}};\n"
    c += f"\\node[legV,anchor=north west] at (axis cs:{f(r2 + 0.1)},-0.35) {{$3 + \\sqrt{{5}}$}};\n"
    POINTS["a5"] = {"racines": (r1, r2)}
    s = axe((-1.6, 7.6, -6, 6.5), "2,3,4", "-4,2", c)
    s += notes([(r"$\Delta = 36 - 16 = 20$ et $\sqrt{20} = 2\sqrt{5}$", "legV"),
                (r"$x = (6 \pm 2\sqrt{5})/2 = 3 \pm \sqrt{5}$", "legV"),
                (r"plus petite solution : $3 - \sqrt{5} \approx 0{,}76$", "legV")])
    return fig(s)


# ====================================================================== quiz 2
def b3_corrige():
    g = lambda x: -2 * (x + 1) * (x - 5)  # noqa: E731
    c = courbe(g, -1.53, 5.53)
    for x, y in ((-1, 0), (5, 0), (0, 10)):
        c += f"\\pnt[otGreenDark]{{{x}}}{{{y}}}\n"
    c += r"\node[legV,anchor=south east] at (axis cs:-1.15,0.8) {$-1$};" "\n"
    c += r"\node[legV,anchor=south west] at (axis cs:5.15,0.8) {$5$};" "\n"
    c += r"\node[legV,anchor=south east] at (axis cs:-0.2,10.3) {$f(0) = 10$};" "\n"
    POINTS["b3"] = {"pts": [(x, g(x)) for x in (-1, 0, 2, 5)]}
    s = axe((-2.6, 6.8, -8, 23), "1,2,3,4", "15", c)
    s += notes([(r"$f(x) = a(x + 1)(x - 5)$ et $f(0) = -5a = 10$, donc $a = -2$", "legV"),
                (r"$f(x) = -2(x + 1)(x - 5) = -2x^2 + 8x + 10$", "legV")])
    return fig(s)


B4 = [
    (lambda x: x * x - 16, (-6.24, 6.24), r"$x^2 - 16 < 0$", r"$]-4\,;4[$", [(-4, 4)], [(-4, False), (4, False)]),
    (lambda x: -x * x + 16, (-5.91, 5.91), r"$-x^2 + 16 \le 0$", r"$]-\infty\,;-4] \cup [4\,;+\infty[$",
     [(-6.6, -4), (4, 6.6)], [(-4, True), (4, True)]),
    (lambda x: x * x + 4, (-4.35, 4.35), r"$x^2 + 4 > 0$", r"$\mathbb{R}$", [(-6.6, 6.6)], []),
    (lambda x: (x - 4) ** 2, (-0.47, 6.6), r"$(x - 4)^2 \le 0$", r"$\{4\}$", [], [(4, True)]),
]


def b4_corrige():
    s = ""
    for i, (g, dom, titre, sol, bandes, bornes) in enumerate(B4):
        col, lig = i % 2, i // 2
        x0, y0 = 4.0 * col, -4.6 * lig
        c = courbe(g, *dom)
        for a, b in bandes:
            c += f"\\sol{{{a}}}{{{b}}}\n"
        for x, ferme in bornes:
            c += (f"\\borneF{{{x}}}" if ferme else f"\\borneO{{{x}}}") + "\n"
        s += (f"\\begin{{axis}}[otWeb, grid=none, name=p{i}, at={{({x0}cm,{y0}cm)}}, anchor=south west, width=3.7cm, height=3.1cm, "
              f"xmin=-6.6, xmax=6.6, ymin=-19, ymax=23, xtick={{-4,4}}, xticklabels={{}}, ytick=\\empty, xlabel={{}}, ylabel={{}}, "
              f"xticklabel style={{font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont}}]\n{c}\\end{{axis}}\n")
        s += f"\\node[legN,anchor=south] at ($(p{i}.north)+(0,0.02)$) {{{titre}}};\n"
        s += f"\\node[legV,anchor=north] at ($(p{i}.south)+(0,-0.05)$) {{$S = $ {sol}}};\n"
    POINTS["b4"] = {"n": len(B4)}
    return fig(s)


def b5_corrige():
    g = lambda x: x * x + 3 * x - 10  # noqa: E731
    c = courbe(g, -5.88, 2.88)
    c += r"\sol{-5}{2}" "\n" r"\borneF{-5}" "\n" r"\borneF{2}" "\n"
    c += r"\node[legV,anchor=north east] at (axis cs:-5.15,-0.9) {$-5$};" "\n"
    c += r"\node[legV,anchor=north west] at (axis cs:2.15,-0.9) {$2$};" "\n"
    POINTS["b5"] = {"racines": (-5, 2)}
    s = axe((-7.2, 4.2, -14, 8.5), "", "5", c, opts="xtick=\\empty")
    s += notes([(r"on ramène tout dans un membre : $x^2 + 3x - 10 \le 0$", "legV"),
                (r"racines $-5$ et $2$ ; $a = 1 > 0$ : négatif entre les racines", "legV"),
                (r"$S = [-5\,;2]$", "legV")])
    return fig(s)


# ====================================================================== quiz 3
def c2_corrige():
    g = lambda x: -2 * (x - 4) ** 2 + 2  # noqa: E731
    c = courbe(g, 2.07, 5.93)
    c += r"\pnt[otGreenDark]{4}{2}" "\n" r"\pnt{3}{0}" "\n" r"\pnt{5}{0}" "\n"
    c += r"\node[legV,anchor=south] at (axis cs:4,2.25) {$S(4\,;2)$};" "\n"
    c += r"\node[legN,anchor=south east] at (axis cs:2.9,0.2) {$3$};" "\n"
    c += r"\node[legN,anchor=south west] at (axis cs:5.1,0.2) {$5$};" "\n"
    POINTS["c2"] = {"S": (4, g(4)), "racines": (3, 5), "f0": g(0)}
    s = axe((-0.6, 7.2, -6, 4.2), "", "-4,-2", c, opts="xtick=\\empty")
    s += notes([(r"forme canonique $-2(x - 4)^2 + 2$ : $a = -2 < 0$,", "legV"),
                (r"maximum $2$ atteint en $x = 4$", "legV"),
                (r"(forme factorisée : racines $3$ et $5$ ;", "legG"),
                (r"forme développée : $f(0) = -30$)", "legG")])
    return fig(s)


def c3_corrige():
    k = 0.175
    s = r"\fill[otNavy!8] (0,0) rectangle (" + f"{f(34 * k)},{f(24 * k)});\n"
    s += r"\draw[otNavy,line width=1pt] (0,0) rectangle (" + f"{f(34 * k)},{f(24 * k)});\n"
    s += f"\\fill[white] ({f(2 * k)},{f(2 * k)}) rectangle ({f(32 * k)},{f(22 * k)});\n"
    s += f"\\draw[otNavy,line width=0.8pt] ({f(2 * k)},{f(2 * k)}) rectangle ({f(32 * k)},{f(22 * k)});\n"
    s += f"\\node[legN] at ({f(17 * k)},{f(12 * k)}) {{photo $30 \\times 20$}};\n"
    s += f"\\draw[coteV] (0,{f(24 * k + 0.3)}) -- ({f(34 * k)},{f(24 * k + 0.3)});\n"
    s += f"\\node[legV,anchor=south] at ({f(17 * k)},{f(24 * k + 0.36)}) {{$30 + 2x = 34$}};\n"
    s += f"\\draw[coteV] (-0.3,0) -- (-0.3,{f(24 * k)});\n"
    s += f"\\node[legV,anchor=east] at (-0.38,{f(12 * k)}) {{$24$}};\n"
    s += f"\\draw[coteV] ({f(32 * k)},{f(8 * k)}) -- ({f(34 * k)},{f(8 * k)});\n"
    s += f"\\node[legV,anchor=west] at ({f(34 * k + 0.12)},{f(8 * k)}) {{$x = 2$}};\n"
    s += (f"\\node[legV,anchor=north west,align=left] at (-0.6,-0.25) "
          f"{{contrôle : $(20 + 4)(30 + 4) = 24 \\times 34 = 816$\\\\"
          f"on rejette $x = -27$ : une largeur est positive}};\n")
    POINTS["c3"] = {"x": 2, "aire": 34 * 24}
    return fig(s)


def c4_fig(cor):
    g = lambda x: -0.5 * x * x + 2 * x - 4  # noqa: E731
    c = courbe(g, -1, 5)
    if cor:
        c += r"\pnt[otGreenDark]{2}{-2}" "\n" r"\pnt[otGreenDark]{0}{-4}" "\n"
        c += r"\node[legV,anchor=south] at (axis cs:2,-1.75) {$S(2\,;-2)$};" "\n"
    POINTS["c4"] = {"pts": [(x, g(x)) for x in (-1, 0, 2, 4, 5)]}
    s = axe((-1.6, 5.6, -7, 2.4), "-1,1,2,3,4,5", "-6,-4,-2" if not cor else "-6,-2", c, grille=not cor)
    if cor:
        s += notes([(r"tournée vers le bas : $a < 0$", "legV"),
                    (r"ne rencontre pas l'axe des abscisses : $\Delta < 0$", "legV"),
                    (r"coupe l'axe des ordonnées en $-4$ : $c = f(0) = -4 < 0$", "legV"),
                    (r"maximum $-2$ en $x = 2$ : $f(x) < 0$ pour tout réel $x$", "legV")])
    return fig(s)


def c5_corrige():
    g = lambda x: (3 - x) * (2 * x + 5)  # noqa: E731
    c = courbe(g, -3.08, 3.58)
    c += r"\sol{-2.5}{3}" "\n" r"\borneF{-2.5}" "\n" r"\borneF{3}" "\n"
    for n in range(-2, 3):
        c += f"\\fill[otGreenDark] (axis cs:{n},0) circle (1.6pt);\n"
    c += r"\node[legV,anchor=south east] at (axis cs:-2.65,0.9) {$-2{,}5$};" "\n"
    c += r"\node[legV,anchor=south west] at (axis cs:3.15,0.9) {$3$};" "\n"
    POINTS["c5"] = {"racines": (-2.5, 3), "entiers": list(range(-2, 4))}
    s = axe((-4.2, 4.6, -8, 19), "-2,-1,1,2", "5,10", c)
    s += notes([(r"coefficient de $x^2$ : $-x \times 2x = -2x^2$, donc $a = -2 < 0$", "legV"),
                (r"positif entre les racines : $S = [-2{,}5\,;3]$", "legV"),
                (r"entiers : $-2$, $-1$, $0$, $1$, $2$, $3$, soit $6$ entiers", "legV")])
    return fig(s)


# ====================================================================== épreuve
L = 40
A = lambda x, l=L: x * (l - 2 * x)  # noqa: E731


def enclos(cor, x=None, l=L):
    k = 0.26
    larg, prof = (l - 2 * x) * k if cor else 6.0, x * k if cor else 2.7
    s = f"\\fill[pattern=north east lines,pattern color=otMuted!80] (-0.4,{f(prof)}) rectangle ({f(larg + 0.4)},{f(prof + 0.32)});\n"
    s += f"\\draw[otMuted,line width=0.8pt] (-0.4,{f(prof)}) -- ({f(larg + 0.4)},{f(prof)});\n"
    s += f"\\node[legG,anchor=south] at ({f(larg / 2)},{f(prof + 0.4)}) {{mur (pas de grillage)}};\n"
    s += f"\\fill[otNavy!7] (0,0) rectangle ({f(larg)},{f(prof)});\n"
    s += f"\\draw[otNavy,line width=1.6pt,line join=round] (0,{f(prof)}) -- (0,0) -- ({f(larg)},0) -- ({f(larg)},{f(prof)});\n"
    st = "legV" if cor else "legN"
    if cor:
        s += f"\\node[{st},anchor=east] at (-0.12,{f(prof / 2)}) {{${x}$ m}};\n"
        s += f"\\node[{st},anchor=west] at ({f(larg + 0.12)},{f(prof / 2)}) {{${x}$ m}};\n"
        s += f"\\node[{st},anchor=north] at ({f(larg / 2)},-0.12) {{${l - 2 * x}$ m}};\n"
        s += f"\\node[{st}] at ({f(larg / 2)},{f(prof / 2)}) {{aire : ${x} \\times {l - 2 * x} = {A(x, l)}\\ \\mathrm{{m^2}}$}};\n"
    else:
        s += f"\\node[{st},anchor=east] at (-0.12,{f(prof / 2)}) {{$x$}};\n"
        s += f"\\node[{st},anchor=west] at ({f(larg + 0.12)},{f(prof / 2)}) {{$x$}};\n"
        s += f"\\node[{st},anchor=north] at ({f(larg / 2)},-0.12) {{côté parallèle au mur}};\n"
        s += f"\\node[legG] at ({f(larg / 2)},{f(prof / 2)}) {{enclos}};\n"
        s += f"\\node[legN,anchor=north] at ({f(larg / 2)},-0.62) {{grillage en bleu : $40$ m au total}};\n"
    return s


def ex_enonce():
    return fig(enclos(False))


def x2_corrige():
    c = r"\draw[guideV] (axis cs:10,0) -- (axis cs:10,200);" "\n"
    c += courbe(A, 0, 20)
    c += r"\pnt[otGreenDark]{10}{200}" "\n"
    c += r"\node[legV,anchor=south] at (axis cs:10,208) {$S(10\,;200)$};" "\n"
    POINTS["x2"] = {"S": (10, A(10))}
    s = axe((-1.5, 23, -25, 255), "5,10,15,20", "50,100,150", c, yl="$A(x)$")
    s += notes([(r"$A(x) = -2x^2 + 40x$ : $\alpha = -40/(-4) = 10$ et $\beta = A(10) = 200$", "legV"),
                (r"$A(x) = -2(x - 10)^2 + 200$", "legV")])
    return fig(s)


def x3_corrige():
    POINTS["x3"] = {"x": 10, "aire": A(10)}
    s = enclos(True, 10)
    s += r"\node[legV,anchor=north] at (2.6,-0.62) {grillage : $10 + 20 + 10 = 40$ m};" "\n"
    return fig(s)


def droite_h(y, xmax, lab):
    return (f"\\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2pt] (axis cs:-1,{y}) -- (axis cs:{xmax},{y});\n"
            f"\\node[legO,anchor=south east] at (axis cs:{xmax},{y + 6}) {{{lab}}};\n")


def x4_corrige():
    c = courbe(A, 0, 20) + droite_h(150, 22.8, "$y = 150$")
    for x in (5, 15):
        c += f"\\draw[guideV] (axis cs:{x},150) -- (axis cs:{x},0);\n\\pnt[otGreenDark]{{{x}}}{{150}}\n"
    POINTS["x4"] = {"x": [x for x in range(21) if A(x) == 150]}
    s = axe((-1.5, 23, -25, 255), "5,10,15,20", "50,100,200", c, yl="$A(x)$")
    s += notes([(r"$-2x^2 + 40x = 150 \iff x^2 - 20x + 75 = 0$ ; $\Delta = 100$", "legV"),
                (r"$x = 5$ (enclos $5 \times 30$) ou $x = 15$ (enclos $15 \times 10$)", "legV")])
    return fig(s)


def x5_corrige():
    c = courbe(A, 0, 20) + droite_h(168, 22.8, "$y = 168$")
    c += courbe(A, 6, 14, "otGreenDark,line width=2.4pt", 40)
    for x in (6, 14):
        c += f"\\draw[guideV] (axis cs:{x},168) -- (axis cs:{x},0);\n"
    c += r"\sol{6}{14}" "\n" r"\borneF{6}" "\n" r"\borneF{14}" "\n"
    POINTS["x5"] = {"bornes": (6, 14)}
    s = axe((-1.5, 23, -25, 255), "6,10,14,20", "50,100", c, yl="$A(x)$")
    s += notes([(r"$A(x) \ge 168 \iff x^2 - 20x + 84 \le 0$ ; racines $6$ et $14$", "legV"),
                (r"négatif entre les racines : $S = [6\,;14]$", "legV")])
    return fig(s)


def x6_corrige():
    c = courbe(A, 0, 20)
    c += courbe(lambda x: A(x, 48), 0, 24, "otOrange!85!black,line width=1.35pt")
    c += r"\pnt[otGreenDark]{10}{200}" "\n" r"\pnt[otGreenDark]{12}{288}" "\n"
    c += r"\node[legV,anchor=north] at (axis cs:10,188) {$200$};" "\n"
    c += r"\node[legV,anchor=south] at (axis cs:12,296) {$288$};" "\n"
    POINTS["x6"] = {"max40": A(10), "max48": A(12, 48)}
    s = axe((-1.5, 26.5, -25, 345), "5,10,15,20,25", "100,200", c, yl="$A(x)$")
    s += notes([(r"en bleu : $40$ m de grillage ; en orange : $48$ m", "legG"),
                (r"$48$ m : $A(x) = x(48 - 2x) = -2(x - 12)^2 + 288$", "legV"),
                (r"aire maximale : $288 - 200 = 88\ \mathrm{m^2}$ de plus", "legV")])
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = a3_fig(False), a3_fig(True)
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_enonce"], FIGURES["c4_corrige"] = c4_fig(False), c4_fig(True)
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n], _n
