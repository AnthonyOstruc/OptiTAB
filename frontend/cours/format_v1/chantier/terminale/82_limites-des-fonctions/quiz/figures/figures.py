# -*- coding: utf-8 -*-
"""Figures du quiz « Limites des fonctions » (Terminale, notion 82).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]

Règles : figure d'énoncé sans la réponse (pas d'asymptote tracée) ; figure de correction
complétée en vert (asymptotes) ; courbes « choix » (q11_*) au même cadrage, noms neutres.
Les courbes ne sortent jamais du cadre : `restrict y to domain` + `unbounded coords=jump`.
COURBES : expression pgfplots de chaque courbe, recontrôlée dans verif_quiz.py.
"""

COURBES = {}


def courbe(nom, expr, domaine, ymin, ymax, style="courbe", samples=400):
    COURBES.setdefault(nom, []).append(expr)
    return (rf"  \addplot[{style}, domain={domaine}, samples={samples}, restrict y to domain={ymin}:{ymax},"
            rf" unbounded coords=jump] {{{expr}}};")


def repere(cadre, corps):
    return (r"""
\begin{tikzpicture}
\begin{axis}[otWeb, """ + cadre + r"""]
""" + corps + r"""
\end{axis}
\end{tikzpicture}""")


def asym_h(y, x1, x2, couleur="otGreenDark"):
    return rf"  \draw[{couleur}, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:{x1},{y}) -- (axis cs:{x2},{y});"


def asym_v(x, y1, y2, couleur="otGreenDark"):
    return rf"  \draw[{couleur}, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:{x},{y1}) -- (axis cs:{x},{y2});"


FIGURES = {}

# --------------------------------------------------------------- q01 : f(x) = (x-1)/(x-3) = 1 + 2/(x-3)
C01 = r"width=6.4cm, height=4.8cm, xmin=-3.4, xmax=10.4, ymin=-4.4, ymax=5.4, xtick={-2,2,4,6,8,10}, ytick={-4,-2,2,4}"
F01 = "(x-1)/(x-3)"
B01 = courbe("q01_enonce", F01, "-3.3:2.95", -4.2, 5.2) + "\n" + courbe("q01_enonce", F01, "3.05:10.3", -4.2, 5.2)
FIGURES["q01_enonce"] = repere(C01, B01)
FIGURES["q01_corrige"] = repere(
    C01,
    asym_h(1, -3.3, 10.3) + "\n" + asym_v(3, -4.3, 5.3) + "\n" + B01 + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north east] at (axis cs:10.2,0.82) {$y=1$};" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:3.15,-4.25) {$x=3$};"
)

# --------------------------------------------------------------- q05 : (x+1)/(x-2) près de 2
C05 = r"width=6.4cm, height=4.8cm, xmin=-2.4, xmax=6.4, ymin=-8.5, ymax=8.5, xtick={-2,4,6}, ytick={-8,-4,4,8}"
F05 = "(x+1)/(x-2)"
FIGURES["q05_corrige"] = repere(
    C05,
    asym_v(2, -8.4, 8.4) + "\n" + asym_h(1, -2.3, 6.3, "otMuted!70")
    + "\n" + courbe("q05_corrige", F05, "-2.3:1.97", -8.3, 8.3, "otGreenDark, line width=1.35pt")
    + "\n" + courbe("q05_corrige", F05, "2.03:6.3", -8.3, 8.3)
    + "\n" + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:-2.3,-6.6) {$x \to 2^-$ : $-\infty$};"
    + "\n" + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:2.12,-8.3) {$x=2$};"
)

# --------------------------------------------------------------- q11 : quatre courbes, même cadre, sans asymptote
C11 = (r"width=4.2cm, height=3.6cm, xmin=-3.6, xmax=3.6, ymin=-3.6, ymax=4.6, xtick={-2,2}, ytick={-2,1,3}, yticklabels={,1,3},"
       r" xticklabel style={font=\otRegular\fontsize{8}{9}\selectfont}")
Y11 = (-3.5, 4.5)
Q11 = {
    "q11_a": ["1/(x-1)", [("-3.5:0.98",), ("1.02:3.5",)]],
    "q11_b": ["2+1/x", [("-3.5:-0.02",), ("0.02:3.5",)]],
    "q11_c": ["1+exp(-x)", [("-1.25:3.5",)]],
    "q11_d": ["2*x/(x+1)", [("-3.5:-1.02",), ("-0.98:3.5",)]],
}
for _nom, (_expr, _doms) in Q11.items():
    FIGURES[_nom] = repere(C11, "\n".join(courbe(_nom, _expr, d[0], *Y11) for d in _doms))

# --------------------------------------------------------------- q12 : (e^x - x)/(e^x + 2) -> 1
FIGURES["q12_corrige"] = repere(
    r"width=6.4cm, height=4.4cm, xmin=-4.4, xmax=6.4, ymin=-1.4, ymax=2.0, xtick={-4,-2,2,4,6}, ytick={-1,1}",
    asym_h(1, -4.3, 6.3) + "\n"
    + courbe("q12_corrige", "(exp(x)-x)/(exp(x)+2)", "-4.3:6.3", -1.3, 1.9) + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south east] at (axis cs:6.3,1.12) {$y=1$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:2.3,-0.62) {en $+\infty$ : limite $1$};"
)

# --------------------------------------------------------------- q14 : 2 + sin(x)/x coupe y = 2 une infinité de fois
FIGURES["q14_corrige"] = (r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=6.6cm, height=4.4cm, xmin=-0.3, xmax=20.5, ymin=-0.3, ymax=3.4,
  xtick={3.14159,6.28319,9.42478,12.56637,15.70796,18.84956}, xticklabels={$\pi$,$2\pi$,$3\pi$,$4\pi$,$5\pi$,$6\pi$},
  ytick={1,2,3}]
""" + asym_h(2, 0, 20.3, "otOrange") + "\n"
    + courbe("q14_corrige", "2+sin(x)/x", "0.6:20.3", -0.2, 3.3, "otGreenDark, line width=1.35pt") + "\n"
    + "\n".join(rf"  \pnt[otGreenDark]{{{k * 3.14159265:.5f}}}{{2}}" for k in range(1, 7)) + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:15.2,2.32) {$y=2$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:4.5,1.35) {la courbe traverse $y=2$ en $k\pi$};" + r"""
\end{axis}
\end{tikzpicture}""")

# --------------------------------------------------------------- q16 : (3x-1)/(x+2), asymptotes x = -2 et y = 3
C16 = r"width=6.4cm, height=4.8cm, xmin=-9.4, xmax=6.4, ymin=-5.4, ymax=11.4, xtick={-8,-6,-4,2,4,6}, ytick={-4,4,8}, yticklabels={,4,8}"
F16 = "(3*x-1)/(x+2)"
FIGURES["q16_corrige"] = repere(
    C16,
    asym_h(3, -9.3, 6.3) + "\n" + asym_v(-2, -5.3, 11.3) + "\n"
    + courbe("q16_corrige", F16, "-9.3:-2.05", -5.2, 11.2) + "\n"
    + courbe("q16_corrige", F16, "-1.95:6.3", -5.2, 11.2) + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:-9.3,2.82) {$y=3$};" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south east] at (axis cs:-2.15,-5.25) {$x=-2$};"
)

# =============================================================== exercice complet (quiz 4) : f(x) = (2x^2 - 1)/(x^2 - 4)
FX = "(2*x^2-1)/(x^2-4)"
CX6 = r"width=6.6cm, height=5.0cm, xmin=-5.4, xmax=5.4, ymin=-6.5, ymax=8.5, xtick={-4,4}, ytick={-4,4,8}"
FIGURES["x6_corrige"] = repere(
    CX6,
    asym_h(2, -5.3, 5.3) + "\n" + asym_v(-2, -6.4, 8.4) + "\n" + asym_v(2, -6.4, 8.4) + "\n"
    + courbe("x6_corrige", FX, "-5.3:-2.03", -6.3, 8.3) + "\n"
    + courbe("x6_corrige", FX, "-1.97:1.97", -6.3, 8.3) + "\n"
    + courbe("x6_corrige", FX, "2.03:5.3", -6.3, 8.3) + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north east] at (axis cs:-2.1,-5.9) {$x=-2$};" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:2.1,-5.9) {$x=2$};" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:-5.3,1.85) {$y=2$};"
)
