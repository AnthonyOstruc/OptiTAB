# -*- coding: utf-8 -*-
"""Figures du quiz « Continuité des fonctions » (Terminale, notion 83).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert ; choix (a1_*) au même cadrage, noms neutres.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
import math

COURBES = {}
POINTS = {}


def courbe(nom, expr, domaine, ymin, ymax, style="courbe", samples=300):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return (rf"  \addplot[{style}, domain={domaine}, samples={samples}, restrict y to domain={ymin}:{ymax},"
            rf" unbounded coords=jump] {{{expr}}};")


def repere(cadre, corps, axe="otWeb"):
    return (r"""
\begin{tikzpicture}
\begin{axis}[""" + axe + ", " + cadre + r"""]
""" + corps + r"""
\end{axis}
\end{tikzpicture}""")


FIGURES = {}

# --------------------------------------------------------------- a1 : quatre courbes sur [-2 ; 2]
CA1 = r"width=4.2cm, height=3.6cm, xmin=-2.5, xmax=2.5, ymin=-2.7, ymax=2.7, xtick={-2,-1,1,2}, xticklabels={}, ytick={-2,-1,1,2}, yticklabels={}"
FIGURES["a1_a"] = repere(CA1, courbe("a1_a", "0.5*x^3-x", "-2:2", -2.6, 2.6))
# partie entière : paliers [k ; k+1[ à la hauteur k, point plein à gauche, vide à droite
_marches = []
for k in range(-2, 2):
    _marches.append(rf"  \draw[courbe] (axis cs:{k},{k}) -- (axis cs:{k + 1},{k});")
    _marches.append(rf"  \pnt{{{k}}}{{{k}}} \pntv{{{k + 1}}}{{{k}}}")
_marches.append(r"  \pnt{2}{2}")
POINTS["a1_b"] = [(k, k) for k in range(-2, 3)]
FIGURES["a1_b"] = repere(CA1, "\n".join(_marches))
FIGURES["a1_c"] = repere(CA1, courbe("a1_c", "x+1", "-2:-0.03", -2.6, 2.6) + "\n" + courbe("a1_c", "x^2-1", "0:1.85", -2.6, 2.6)
                         + "\n" + r"  \pntv{0}{1} \pnt{0}{-1}")
FIGURES["a1_d"] = repere(CA1, courbe("a1_d", "1/x", "-2:-0.37", -2.6, 2.6) + "\n" + courbe("a1_d", "1/x", "0.37:2", -2.6, 2.6))
FIGURES["a1_corrige"] = repere(
    r"width=6.2cm, height=4.4cm, xmin=-2.5, xmax=2.5, ymin=-2.7, ymax=2.7, xtick={-2,-1,1,2}, ytick={-2,-1,1,2}",
    courbe("a1_corrige", "0.5*x^3-x", "-2:2", -2.6, 2.6, "otGreenDark, line width=1.35pt") + "\n"
    + r"  \pnt[otGreenDark]{-2}{-2} \pnt[otGreenDark]{2}{2}" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.15,-1.25) {d'un seul tenant sur $[-2\,;2]$};"
)

# --------------------------------------------------------------- a2 : |x| continue, pas dérivable en 0
FIGURES["a2_corrige"] = repere(
    r"width=6.2cm, height=4.2cm, xmin=-2.6, xmax=2.6, ymin=-0.6, ymax=2.7, xtick={-2,-1,1,2}, ytick={1,2}",
    courbe("a2_corrige", "abs(x)", "-2.4:2.4", -0.5, 2.6, "otGreenDark, line width=1.35pt") + "\n"
    + r"  \pnt[otGreenDark]{0}{0}" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:-2.45,0.5) {$y=|x|$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.95,0.66) {angle en $0$ : pas de tangente};"
)

# --------------------------------------------------------------- a3 : raccord en 1 avec a = 1
FIGURES["a3_corrige"] = repere(
    r"width=6.2cm, height=4.4cm, xmin=-1.6, xmax=2.6, ymin=-0.6, ymax=5.4, xtick={-1,1,2}, ytick={1,2,3,4,5}",
    courbe("a3_corrige", "x^2+1", "-1.5:1", -0.5, 5.3, "otGreenDark, line width=1.35pt") + "\n"
    + courbe("a3_corrige", "3*x-1", "1:2.05", -0.5, 5.3) + "\n"
    + r"  \guides{1}{2}" + "\n" + r"  \pnt[otGreenDark]{1}{2}" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south east] at (axis cs:0.95,2.15) {$(1\,;2)$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:-1.5,4.9) {$x^2+1$ arrive en $2$ si $a=1$};"
)

# --------------------------------------------------------------- b1 : TVI, plusieurs solutions possibles
B1 = "-2+1.25*x+2.2*sin(deg(pi*x/2))"   # f(0) = -2, f(4) = 3 exactement
POINTS["b1"] = [(0, -2), (4, 3)]
FIGURES["b1_corrige"] = repere(
    r"width=6.4cm, height=4.4cm, xmin=-0.4, xmax=4.6, ymin=-2.8, ymax=4.6, xtick={1,2,3,4}, xticklabels={1,2,,4}, ytick={-2,-1,1,2,3,4}",
    r"  \draw[otOrange, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,1) -- (axis cs:4.4,1);" + "\n"
    + courbe("b1_corrige", B1, "0:4", -2.7, 4.5, "otGreenDark, line width=1.35pt") + "\n"
    + r"  \pnt[otGreenDark]{0}{-2} \pnt[otGreenDark]{4}{3}" + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:0.05,1.1) {$y=1$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:2.1,-1.0) {ici : trois solutions};"
)

# --------------------------------------------------------------- b5 : escalier (spirale) de u_{n+1} = 6/(1+u_n)
U5 = [1.0]
for _ in range(7):
    U5.append(6 / (1 + U5[-1]))
POINTS["b5"] = list(enumerate(U5))


def toile(couleur):
    chemin = [f"(axis cs:{U5[0]:.5f},0)"]
    for a, b in zip(U5, U5[1:]):
        chemin.append(f"(axis cs:{a:.5f},{b:.5f})")
        chemin.append(f"(axis cs:{b:.5f},{b:.5f})")
    return rf"  \draw[{couleur}, line width=0.85pt] " + " -- ".join(chemin) + ";"


CB5 = r"width=6.2cm, height=5.0cm, xmin=-0.3, xmax=4.0, ymin=-0.3, ymax=4.0, xtick={1,2,3}, ytick={1,2,3}"
BASE_B5 = (r"  \addplot[otMuted, line width=0.9pt, domain=-0.2:3.9] {x};" + "\n"
           + courbe("b5", "6/(1+x)", "0.55:3.9", -0.2, 3.9) + "\n"
           + r"  \node[etiq,text=otNavy,anchor=north west] at (axis cs:3.1,1.1) {$y=\frac{6}{1+x}$};" + "\n"
           + r"  \node[etiq,text=otMuted,anchor=north west] at (axis cs:0.55,0.45) {$y=x$};" + "\n"
           + r"  \node[etiq,text=otOrange!80!black,anchor=north] at (axis cs:1,-0.05) {$u_0$};")
FIGURES["b5_enonce"] = repere(CB5, BASE_B5 + "\n" + toile("otOrange"))
FIGURES["b5_corrige"] = repere(
    CB5, BASE_B5 + "\n" + toile("otOrange!70") + "\n" + r"  \guides{2}{2}" + "\n" + r"  \pnt[otGreenDark]{2}{2}" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:2.08,0.35) {$\ell=2$};"
)

# --------------------------------------------------------------- c2 : x^2 - 2 sur [1 ; 2], milieu 1,5
FIGURES["c2_corrige"] = repere(
    r"width=6.2cm, height=4.4cm, xmin=-0.3, xmax=2.4, ymin=-1.6, ymax=2.6, xtick={1,1.5,2}, ytick={-1,1,2}",
    r"  \fill[otGreen!25] (axis cs:1,-0.09) rectangle (axis cs:1.5,0.09);" + "\n"
    + courbe("c2_corrige", "x^2-2", "0.6:2.2", -1.5, 2.5) + "\n"
    + r"  \pnt{1}{-1} \pnt{1.5}{0.25} \pnt{2}{2}" + "\n"
    + rf"  \pnt[otGreenDark]{{{math.sqrt(2):.5f}}}{{0}}" + "\n"
    + r"  \node[etiq,text=otNavy,anchor=north west] at (axis cs:1.03,-1.05) {$f(1)=-1$};" + "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:1.45,0.1) {$f(1{,}5)=0{,}25$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.05,1.3) {signe change : $[1\,;1{,}5]$};"
)

# --------------------------------------------------------------- c4 : x^3 - 3x sur [-2,2 ; 2,2]
CC4 = r"width=6.4cm, height=5.2cm, xmin=-2.6, xmax=2.7, ymin=-4.6, ymax=5.7, xtick={-2,-1,1,2}, ytick={-4,-2,2,4}"
F4 = "x^3-3*x"
FIGURES["c4_enonce"] = repere(CC4, courbe("c4_enonce", F4, "-2.2:2.2", -4.5, 5.6) + "\n"
                              + r"  \pnt{-1}{2} \pnt{1}{-2}")
_k = {5: [], 3: [2.1038], 2: [-1, 2], 0: [-math.sqrt(3), 0, math.sqrt(3)]}
POINTS["c4"] = _k
lignes = []
for kk in (5, 3, 2, 0):
    lignes.append(rf"  \draw[otOrange!75, line width=0.75pt, dash pattern=on 3pt off 2pt] (axis cs:-2.4,{kk}) -- (axis cs:2.45,{kk});")
    lignes.append(rf"  \node[etiq,text=otOrange!80!black,anchor=south west,font=\small] at (axis cs:2.25,{kk + 0.05}) {{$y={kk}$}};")
    for xx in _k[kk]:
        lignes.append(rf"  \pnt[otGreenDark]{{{xx:.5f}}}{{{kk}}}")
FIGURES["c4_corrige"] = repere(CC4, courbe("c4_corrige", F4, "-2.2:2.2", -4.5, 5.6) + "\n" + "\n".join(lignes))

# --------------------------------------------------------------- exercice : courbe de g(x) = x^3 + 3x - 5 (sans la solution)
FIGURES["ex_contexte"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-0.3, xmax=2.5, ymin=-6, ymax=11, xtick={0.5,1,1.5,2}, xticklabels={$0{,}5$,,$1{,}5$,$2$}, ytick={-5,5,10}",
    courbe("ex_contexte", "x^3+3*x-5", "0:2.15", -5.9, 10.9) + "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:1.75,6.4) {$\mathcal{C}_g$};"
)
