# -*- coding: utf-8 -*-
"""Figures du quiz « Primitives » (Terminale, notion 88).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait :
notes au-dessus du cadre (lettre y retirée), étiquettes de courbe au bout, graduations coupées posées sous le cadre.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
COURBES = {}
POINTS = {}
FIGURES = {}


def courbe(nom, expr, domaine, style="courbe", samples=200):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}] {{{expr}}};"


def repere(cadre, corps, axe="otWeb"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


def xlab_bas(valeurs, y):
    return "\n".join(r"  \node[anchor=north,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.3pt] at (axis cs:%s,%s) {$%s$};"
                     % (v, y, t) for v, t in valeurs)


VERT = "otGreenDark, line width=1.6pt"
PALE = "otNavy!30, line width=1pt"

# --------------------------------------------------------------- a4 : famille x^2 - 3x + C, celle qui passe par (2 ; 5)
_fam = []
for c in (1, 4, 10):
    _fam.append(courbe("a4_famille", f"x^2-3*x+{c}", "-1:4", PALE))
FIGURES["a4_corrige"] = repere(
    r"width=6.2cm, height=4.8cm, xmin=-1.4, xmax=4.5, ymin=-2.2, ymax=15, xtick={-1,1,2,3,4}, xticklabels={}, ytick={5,10}, yticklabels={}, ylabel={}",
    xlab_bas([(-1, "-1"), (1, "1"), (2, "2"), (3, "3"), (4, "4")], -2.2) + "\n" + "\n".join(_fam) + "\n"
    + courbe("a4_corrige", "x^2-3*x+7", "-1:4", VERT) + "\n"
    + r"  \guides{2}{5}" "\n"
    + r"  \pnt[otGreenDark]{2}{5}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.5,15.3) {$C = 7$ : la seule qui passe par $(2\,;5)$};"
)
POINTS["a4"] = (2, 5)

# --------------------------------------------------------------- c2 : courbe de f(x) = x^2 - 2x
F2 = "x^2-2*x"
CC2 = r"width=6.2cm, height=4.6cm, xmin=-1.5, xmax=3.7, ymin=-1.6, ymax=3.8, xtick={-1,1,2,3}, xticklabels={}, ytick={-1,1,2,3}"
LAB2 = xlab_bas([(-1, "-1"), (1, "1"), (2, "2"), (3, "3")], -1.6)
FIGURES["c2_enonce"] = repere(
    CC2,
    LAB2 + "\n" + courbe("c2_enonce", F2, "-1.1:3.1") + "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:3.15,3.3) {$\mathcal{C}_f$};"
)
FIGURES["c2_corrige"] = repere(
    CC2 + ", ylabel={}",
    LAB2 + "\n" + courbe("c2_corrige", F2, "-1.1:0") + "\n"
    + courbe("c2_corrige", F2, "0:2", VERT) + "\n"
    + courbe("c2_corrige", F2, "2:3.1") + "\n"
    + r"  \sol{0}{2}" "\n"
    + r"  \pnt[otGreenDark]{0}{0} \pnt[otGreenDark]{2}{0}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.1,3.85) {$f \le 0$ sur $[0\,;2]$ : $F$ décroissante};"
)

# --------------------------------------------------------------- épreuve : coût marginal et coût total
CM = "3*x^2-12*x+15"
FIGURES["x6_corrige"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-0.3, xmax=5.6, ymin=-2, ymax=33, xtick={1,2,3,4,5}, ytick={10,20,30}, xlabel={$q$}, ylabel={}",
    courbe("x6_corrige", CM, "0:5.1") + "\n"
    + r"  \guides{2}{3}" "\n"
    + r"  \pnt[otGreenDark]{2}{3}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:5.2,25) {$C_m$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.6,33.5) {minimum en $q = 2$ : $C_m(2) = 3$};"
)
CT = "x^3-6*x^2+15*x+10"
FIGURES["x8_corrige"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-0.3, xmax=6.6, ymin=-6, ymax=110, xtick={1,2,3,4,5,6}, ytick={25,50,75,100}, xlabel={$q$}, ylabel={}",
    courbe("x8_corrige", CT, "0:2") + "\n"
    + courbe("x8_corrige", CT, "2:6", VERT) + "\n"
    + r"  \guides{2}{24}" "\n"
    + r"  \pnt[otGreenDark]{2}{24} \pnt{0}{10}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:6.1,88) {$C$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:3,111.5) {inflexion en $(2\,;24)$, convexe après};"
)
POINTS["x8"] = (2, 24)
