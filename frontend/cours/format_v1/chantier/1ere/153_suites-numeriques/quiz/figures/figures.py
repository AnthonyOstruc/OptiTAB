# -*- coding: utf-8 -*-
r"""Figures du quiz « Suites numériques » (mathématiques Première, notion 153).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : escalier, diag, nuages) et du gabarit commun (otWeb, \pnt, guide).
Tous les points, escaliers et barres sont CALCULÉS à partir des suites des énoncés ; valeurs relues par
verif_quiz.py (POINTS). Énoncés en bleu marine, sans réponse ; corrigés en vert ; étiquettes sur fond blanc.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig153_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  flecheV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}},
  flecheN/.style={otNavy,line width=0.9pt,-{Stealth[length=2mm]}},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
}
"""
FIGURES = {}
POINTS = {}


def f(x):
    s = f"{x:.4f}"
    return "0.0000" if s == "-0.0000" else s


def v(x, nd=2):
    s = f"{x:.{nd}f}".rstrip("0").rstrip(".") if nd else f"{x:.0f}"
    return s.replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def repere(options, corps, grille=False):
    g = "" if grille else "grid=none, "
    return (f"\\begin{{axis}}[otWeb, {g}width=7.4cm, height=5.0cm, xlabel={{$n$}}, ylabel={{$u_n$}}, {options}]\n"
            f"{corps}\\end{{axis}}\n")


def nuage(pts, couleur="otNavy"):
    return "".join(f"\\pnt[{couleur}]{{{f(x)}}}{{{f(y)}}}\n" for x, y in pts)


def escalier(fa, fb, u0, n, xmax, ymax, corrige, f_lab, opts=""):
    """Escalier de u_{n+1} = fa u_n + fb : courbe, droite y = x, marches et u_0, u_1… sur l'axe des abscisses."""
    us = [u0]
    for _ in range(n):
        us.append(fa * us[-1] + fb)
    c = f"\\addplot[courbe,domain=0:{xmax},samples=2] {{{fa}*x+{fb}}};\n"
    c += f"\\addplot[diag,domain=0:{min(xmax, ymax)},samples=2] {{x}};\n"
    chemin = f"(axis cs:{f(us[0])},0)"
    for k in range(n):
        chemin += f" -- (axis cs:{f(us[k])},{f(us[k + 1])}) -- (axis cs:{f(us[k + 1])},{f(us[k + 1])})"
    c += f"\\draw[escalier] {chemin};\n"
    for k in range(1, n):
        c += f"\\draw[guide] (axis cs:{f(us[k])},{f(us[k])}) -- (axis cs:{f(us[k])},0);\n"
    for k in range(min(n, 4)):
        c += f"\\fill[otGreenDark] (axis cs:{f(us[k])},0) circle (2.1pt);\n"
    c += f_lab
    s = (f"\\begin{{axis}}[otWeb, grid=none, width=7.0cm, height=5.6cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, {opts}]\n"
         f"{c}\\end{{axis}}\n")
    return s, us


# ====================================================================== quiz 1
def a1_corrige():
    pts = [(n, 4 * n - 1) for n in range(6)]
    c = nuage(pts)
    for n in range(4):
        c += f"\\draw[flecheV] (axis cs:{n + 0.12},{4 * n - 1}) -- (axis cs:{n + 0.88},{4 * n - 1}) -- (axis cs:{n + 0.88},{4 * n + 2.6});\n"
    c += r"\node[legV,anchor=west] at (axis cs:3.2,4.4) {$+4$ à chaque rang :};" "\n"
    c += r"\node[legV,anchor=west] at (axis cs:3.2,2.2) {$u_{n+1} = u_n + 4$};" "\n"
    POINTS["a1"] = {"pts": pts}
    return fig(repere("xmin=0, xmax=5.6, ymin=-2, ymax=22, xtick={0,...,5}, ytick={0,4,...,20}", c))


A3 = [(n, n * n - 5 * n + 4) for n in range(7)]


def a3_fig(cor):
    c = ""
    if cor:
        c += r"\addplot[otGreenDark!70,line width=0.9pt,dash pattern=on 4pt off 2.5pt,domain=-0.2:6.25,samples=80] {x^2-5*x+4};" "\n"
    c += nuage(A3)
    if cor:
        c += r"\node[legV,anchor=west] at (axis cs:1.2,8.2) {$u_n = n^2 - 5n + 4$};" "\n"
        c += r"\node[legV,anchor=north] at (axis cs:2.5,-2.6) {$u_2 = u_3 = -2$};" "\n"
    POINTS["a3"] = {"pts": A3}
    return fig(repere("xmin=0, xmax=6.6, ymin=-4, ymax=11, xtick={0,...,6}, ytick={-4,-2,...,10}", c, grille=not cor))


def a4_corrige():
    lab = (r"\node[legN,anchor=north west] at (axis cs:0.2,5.75) {$f(x) = 0{,}5x + 1$ : croissante};" "\n"
           r"\node[legG,anchor=west] at (axis cs:6.3,6.15) {$y = x$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:6,-0.3) {$u_0$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:4,-0.3) {$u_1$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:3,-0.3) {$u_2$};" "\n"
           r"\node[legV,anchor=south] at (axis cs:3.8,6.4) {et pourtant $(u_n)$ décroît : $6 > 4 > 3 > 2{,}5$};" "\n")
    s, us = escalier(0.5, 1, 6, 3, 7.5, 6.2, True, lab, "xtick=\\empty, ytick={1,...,6}")
    POINTS["a4"] = {"us": us}
    return fig(s)


def a5_corrige():
    pts = [(n, n * n - 9 * n + 10) for n in range(10)]
    c = r"\draw[guideV] (axis cs:0,-10) -- (axis cs:9.4,-10);" "\n"
    c += nuage([p for p in pts if p[1] != -10])
    c += nuage([p for p in pts if p[1] == -10], "otGreenDark")
    c += r"\node[legV,anchor=north] at (axis cs:4.5,-11.0) {plus petit terme : $u_4 = u_5 = -10$};" "\n"
    c += r"\node[legV,anchor=west] at (axis cs:5.7,5.0) {$u_{n+1} - u_n = 2n - 8$};" "\n"
    POINTS["a5"] = {"pts": pts}
    return fig(repere("xmin=0, xmax=9.6, ymin=-14, ymax=12, xtick={0,...,9}, ytick={-12,-8,...,8}", c))


# ====================================================================== quiz 2
def b2_corrige():
    c = r"\addplot[otNavy!35,line width=0.8pt,domain=0:26,samples=2] {3*x+2};" "\n"
    c += nuage([(n, 3 * n + 2) for n in range(0, 27)])
    for n in (3, 10, 25):
        c += f"\\fill[otGreenDark] (axis cs:{n},{3 * n + 2}) circle (2.6pt);\n"
        c += f"\\node[legV,anchor=north west] at (axis cs:{n + 0.7},{3 * n + 2 - 2.5}) {{$u_{{{n}}} = {3 * n + 2}$}};\n"
    c += r"\node[legV,anchor=north west] at (axis cs:12.5,15) {de $u_3$ à $u_{10}$ : $7r = 21$, donc $r = 3$};" "\n"
    POINTS["b2"] = {"u25": 77}
    return fig(repere("xmin=0, xmax=27, ymin=0, ymax=85, xtick={0,5,...,25}, ytick={0,20,...,80}", c))


def b3_corrige():
    s = ""
    for x, val, lab in ((0, "100", "prix initial"), (3.6, "85", "après la baisse"), (7.2, "100", "retour au départ")):
        s += f"\\node[draw=otNavy,line width=0.9pt,rounded corners=3pt,minimum width=1.5cm,minimum height=0.8cm,font=\\otMedium\\fontsize{{11}}{{13}}\\selectfont,text=otNavy] at ({x},0) {{{val} €}};\n"
        s += f"\\node[legG,anchor=north] at ({x},-0.55) {{{lab}}};\n"
    s += r"\draw[flecheN] (0.85,0.2) to[bend left=30] (2.75,0.2);" "\n"
    s += r"\node[legN,anchor=south] at (1.8,0.62) {$\times\, 0{,}85$};" "\n"
    s += r"\node[legN,anchor=north] at (1.8,-0.1) {$-15\ \%$};" "\n"
    s += r"\draw[flecheV] (4.45,0.2) to[bend left=30] (6.35,0.2);" "\n"
    s += r"\node[legV,anchor=south] at (5.4,0.62) {$\times\, \dfrac{1}{0{,}85} \approx 1{,}176$};" "\n"
    s += r"\node[legV,anchor=north] at (5.4,-0.1) {$+17{,}6\ \%$};" "\n"
    POINTS["b3"] = {"k": 1 / 0.85}
    return fig(s)


def b4_corrige():
    termes = list(range(5, 82, 4))
    k, ech = 0.32, 0.04
    s = ""
    for i, t in enumerate(termes):
        x = i * k
        s += f"\\fill[otNavy!55] ({f(x)},0) rectangle ({f(x + k - 0.05)},{f(t * ech)});\n"
        s += f"\\fill[otGreen!55] ({f(x)},{f(t * ech)}) rectangle ({f(x + k - 0.05)},{f(86 * ech)});\n"
    larg = len(termes) * k - 0.05
    s += f"\\draw[otInk!70,line width=0.5pt] (0,0) -- ({f(larg)},0);\n"
    s += f"\\draw[cote] (-0.3,0) -- (-0.3,{f(86 * ech)});\n\\node[legV,anchor=east] at (-0.38,{f(43 * ech)}) {{$86$}};\n"
    s += f"\\draw[cote] (0,-0.3) -- ({f(larg)},-0.3);\n\\node[leg,anchor=north] at ({f(larg / 2)},-0.38) {{$20$ termes}};\n"
    s += (f"\\node[legN,anchor=north west] at (0,-0.95) "
          f"{{en bleu : $5 + 9 + 13 + \\cdots + 81$}};\n")
    s += (f"\\node[legV,anchor=north west] at (0,-1.45) "
          f"{{en vert : la même somme à l'envers, $81 + 77 + \\cdots + 5$}};\n")
    s += (f"\\node[legV,anchor=north west] at (0,-1.95) "
          f"{{chaque colonne vaut $86$ : $2S = 20 \\times 86$, donc $S = 860$}};\n")
    POINTS["b4"] = {"n": len(termes), "S": sum(termes)}
    return fig(s)


def b5_corrige():
    termes = [200 * 1.1 ** k for k in range(8)]
    c = ""
    for k, t in enumerate(termes):
        c += f"\\fill[otNavy!55] (axis cs:{k - 0.32},0) rectangle (axis cs:{k + 0.32},{f(t)});\n"
        c += f"\\node[legN,anchor=south,font=\\otRegular\\fontsize{{8}}{{10}}\\selectfont] at (axis cs:{k},{f(t + 4)}) {{{v(t, 1)}}};\n"
    s = (r"\begin{axis}[otWeb, axis lines=left, width=7.4cm, height=4.6cm, xmin=-0.6, xmax=7.8, ymin=0, ymax=430, xtick={0,...,7}, "
         r"ytick=\empty, xlabel={$n$}, ylabel={$u_n$}, grid=none]" "\n" + c + r"\end{axis}" "\n")
    s += (r"\node[legV,anchor=north] at (3.6,-0.85) "
          r"{$u_0 + u_1 + \cdots + u_7 = 200 \times \dfrac{1 - 1{,}1^8}{1 - 1{,}1} \approx 2\,287$};" "\n")
    POINTS["b5"] = {"S": sum(termes)}
    return fig(s)


# ====================================================================== quiz 3
def c1_corrige():
    pts = [(n, 3 - 2 * 0.5 ** n) for n in range(10)]
    c = r"\draw[guideV] (axis cs:0,3) -- (axis cs:9.6,3);" "\n" + nuage(pts)
    c += r"\node[legV,anchor=south east] at (axis cs:9.5,3.08) {les termes se rapprochent de $3$};" "\n"
    c += r"\node[legN,anchor=west] at (axis cs:1.3,1.35) {$u_n = 3 - 2 \times 0{,}5^n$};" "\n"
    POINTS["c1"] = {"pts": pts}
    return fig(repere("xmin=0, xmax=9.8, ymin=0, ymax=3.8, xtick={0,...,9}, ytick={0,1,2,3}", c))


def c2_corrige():
    lab = (r"\node[legN,anchor=north west] at (axis cs:6.1,5.25) {$y = f(x)$};" "\n"
           r"\node[legG,anchor=south east] at (axis cs:6.3,6.35) {$y = x$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:0,-0.3) {$u_0$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:2,-0.3) {$u_1$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:3.2,-0.3) {$u_2$};" "\n"
           r"\node[legV,anchor=north] at (axis cs:3.92,-0.3) {$u_3$};" "\n"
           r"\node[legV,anchor=south west] at (axis cs:0.3,5.4) {$f(x) = 0{,}6x + 2$, $u_0 = 0$};" "\n")
    s, us = escalier(0.6, 2, 0, 4, 7, 7, True, lab, "xtick=\\empty, ytick={1,...,6}")
    POINTS["c2"] = {"us": us}
    return fig(s)


def c5_corrige():
    us = [4.0]
    for _ in range(15):
        us.append(0.75 * us[-1] + 6)
    c = r"\draw[guideV] (axis cs:0,24) -- (axis cs:15.6,24);" "\n" + nuage(list(enumerate(us)))
    c += r"\node[legV,anchor=south east] at (axis cs:15.5,24.6) {$0{,}75x + 6 = x \iff x = 24$};" "\n"
    POINTS["c5"] = {"us": us}
    return fig(repere("xmin=0, xmax=15.8, ymin=0, ymax=28, xtick={0,3,...,15}, ytick={0,4,...,24}", c))


# ====================================================================== épreuve
EX = {"a0": 480, "r": -15, "q": 0.96}


def ex_enonce():
    s = ""
    for ligne, (titre, coul, vals, op) in enumerate((("plan A", "otNavy", [480, 465, 450], "$-15$"),
                                                     ("plan B", "otOrange!85!black", [480, 460.8, 442.368], "$\\times\\,0{,}96$"))):
        y = -ligne * 1.9
        s += f"\\node[leg,anchor=east,text={coul},font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont] at (-0.2,{y}) {{{titre}}};\n"
        for k, val in enumerate(vals):
            x = 0.9 + k * 2.6
            txt = v(val, 3) if ligne else v(val, 0)
            s += f"\\node[draw={coul},line width=0.8pt,rounded corners=3pt,minimum width=1.55cm,minimum height=0.7cm,text={coul}] at ({x},{y}) {{${txt}$}};\n"
            s += f"\\node[legG,anchor=north] at ({x},{y - 0.4}) {{{2025 + k}}};\n"
            if k < 2:
                s += f"\\draw[{coul},line width=0.9pt,-{{Stealth[length=2mm]}}] ({x + 0.85},{y + 0.15}) to[bend left=25] ({x + 1.75},{y + 0.15});\n"
                s += f"\\node[leg,text={coul},anchor=south] at ({x + 1.3},{y + 0.38}) {{{op}}};\n"
        s += f"\\node[legG,anchor=west] at ({0.9 + 2 * 2.6 + 0.9},{y}) {{$\\cdots$}};\n"
    s += r"\node[legG,anchor=north] at (3.5,-2.75) {consommation d'électricité (MWh)};" "\n"
    return fig(s)


def deux_plans(nmax, ymin, ymax, ytick, extra, xtick):
    c = ""
    c += nuage([(n, 480 - 15 * n) for n in range(nmax + 1)])
    c += nuage([(n, 480 * 0.96 ** n) for n in range(nmax + 1)], "otOrange!85!black")
    c += extra
    return (f"\\begin{{axis}}[otWeb, grid=none, width=7.2cm, height=5.4cm, xmin=0, xmax={nmax + 0.8}, ymin={ymin}, ymax={ymax}, "
            f"xtick={xtick}, ytick={ytick}, xlabel={{$n$}}, ylabel={{MWh}}]\n{c}\\end{{axis}}\n")


def x4_corrige():
    extra = (r"\fill[otNavy] (axis cs:12.3,512) circle (2.1pt);" "\n"
             r"\node[legN,anchor=west] at (axis cs:12.7,512) {$a_n$ : plan A};" "\n"
             r"\fill[otOrange!85!black] (axis cs:12.3,482) circle (2.1pt);" "\n"
             r"\node[legO,anchor=west] at (axis cs:12.7,482) {$b_n$ : plan B};" "\n"
             r"\node[legV,anchor=north west,align=left] at (axis cs:7.6,438) {au début, $b_n < a_n$ :\\le plan B baisse plus vite};" "\n"
             r"\draw[guideV] (axis cs:13.5,180) -- (axis cs:13.5,330);" "\n"
             r"\node[legV,anchor=south west,align=left] at (axis cs:13.9,318) {croisement\\entre $13$ et $14$};" "\n")
    return fig(deux_plans(20, 180, 530, "{200,250,...,500}", extra, "{0,2,...,20}"))


def x8_corrige():
    extra = (r"\fill[otGreenDark] (axis cs:32,0) circle (2.8pt);" "\n"
             r"\node[legV,anchor=north west,align=left] at (axis cs:1,-52) {plan A : $a_{32} = 0$,\\puis des valeurs négatives};" "\n"
             r"\draw[flecheV] (axis cs:17.5,-88) -- (axis cs:31.2,-7);" "\n"
             r"\node[legO,anchor=north west,align=left] at (axis cs:20,500) {plan B : toujours positif,\\se rapproche de $0$};" "\n")
    POINTS["x8"] = {"n0": 32}
    return fig(deux_plans(40, -140, 530, "{-100,100,200,...,500}", extra, "{10,20,30}"))


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = a3_fig(False), a3_fig(True)
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x8_corrige"] = x8_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n], _n
