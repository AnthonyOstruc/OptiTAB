# -*- coding: utf-8 -*-
"""Figures du quiz « Calcul intégral » (Terminale, notion 89).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait :
notes au-dessus du cadre (lettre y retirée), nombres posés dans une case libre d'une surface coloriée.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
import math

E = math.e
COURBES = {}
POINTS = {}
FIGURES = {}


def courbe(nom, expr, domaine, style="courbe", samples=200, extra=""):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}{extra}] {{{expr}}};"


def repere(cadre, corps, axe="otWeb"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


def texte(x, y, t, couleur="otGreenDark", ancre="center"):
    """Texte sans fond, posé dans une surface coloriée (jamais sur un trait)."""
    return rf"  \node[anchor={ancre},text={couleur},inner sep=1pt,font=\small] at (axis cs:{x},{y}) {{{t}}};"


def rectangles(f, a, h, n, gauche=True, style="draw=otNavy, fill=otNavy!12, line width=0.7pt"):
    out = []
    for k in range(n):
        x0 = a + k * h
        hauteur = f(x0) if gauche else f(x0 + h)
        out.append(rf"  \draw[{style}] (axis cs:{x0:.4f},0) rectangle (axis cs:{x0 + h:.4f},{hauteur:.5f});")
    return "\n".join(out)


VERT = "otGreenDark, line width=1.6pt"

# --------------------------------------------------------------- a1 : aire sous une ligne brisée
CA1 = r"width=6cm, height=3.8cm, xmin=-0.5, xmax=4.8, ymin=-0.4, ymax=2.8, xtick={1,2,3,4}, ytick={1,2}"
LIGNE = r"  \draw[courbe] (axis cs:0,2) -- (axis cs:2,2) -- (axis cs:4,0);"
POINTS["a1"] = [(0, 2), (2, 2), (4, 0)]
FIGURES["a1_enonce"] = repere(CA1, LIGNE + "\n" + r"  \node[etiq,text=otNavy,anchor=south west] at (axis cs:3.3,1.3) {$\mathcal{C}_f$};")
FIGURES["a1_corrige"] = repere(
    CA1 + ", ylabel={}",
    r"  \fill[otGreen!30] (axis cs:0,0) rectangle (axis cs:2,2);" "\n"
    + r"  \fill[otGreen!15] (axis cs:2,0) -- (axis cs:2,2) -- (axis cs:4,0) -- cycle;" "\n"
    + LIGNE + "\n"
    + texte(0.5, 0.5, r"$4$") + "\n" + texte(2.5, 0.5, r"$2$") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.1,2.85) {rectangle $4$ + triangle $2$ = $6$ u.a.};"
)

# --------------------------------------------------------------- a5 : 1 + x^2 <= e^{x^2} <= e sur [0 ; 1]
FIGURES["a5_corrige"] = repere(
    r"width=6cm, height=4.4cm, xmin=-0.12, xmax=1.2, ymin=-0.2, ymax=3.1, xtick={1}, ytick={1,2}, ylabel={}",
    r"  \addplot[draw=none, fill=otGreen!18, domain=0:1, samples=100] {exp(x^2)} \closedcycle;" "\n"
    + r"  \draw[seuil] (axis cs:0,2.71828) -- (axis cs:1,2.71828);" "\n"
    + courbe("a5_corrige", "1+x^2", "0:1", "otGreenDark, line width=1.2pt") + "\n"
    + courbe("a5_corrige", "exp(x^2)", "0:1") + "\n"
    + r"  \node[anchor=east,text=otOrange!80!black,inner sep=1.5pt] at (axis cs:-0.03,2.71828) {$e$};" "\n"
    + r"  \node[anchor=west,text=otNavy,inner sep=1.5pt] at (axis cs:1.03,2.5) {$e^{x^{2}}$};" "\n"
    + r"  \node[anchor=west,text=otGreenDark,inner sep=1.5pt] at (axis cs:1.03,1.72) {$1+x^{2}$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.55,3.15) {$1 + x^{2} \le e^{x^{2}} \le e$ sur $[0\,;1]$};"
)

# --------------------------------------------------------------- b1 : x^3 sur [-2 ; 2], aires qui se compensent
# graduations -2 et -1 posées au-dessus de l'axe (sous l'axe, la surface orange les cacherait)
GRAD_HAUT = "\n".join(
    r"  \node[anchor=south,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,fill=white,inner sep=1.3pt] at (axis cs:%d,0.35) {$%d$};" % (v, v)
    for v in (-2, -1))
FIGURES["b1_corrige"] = repere(
    r"width=6cm, height=4.6cm, xmin=-2.6, xmax=2.7, ymin=-9.5, ymax=9.5, xtick={-2,-1,1,2}, xticklabels={,,$1$,$2$}, ytick={-8,-4,4,8}, ylabel={}",
    GRAD_HAUT + "\n"
    + r"  \addplot[draw=none, fill=otGreen!30, domain=0:2, samples=100] {x^3} \closedcycle;" "\n"
    + r"  \addplot[draw=none, fill=otOrange!30, domain=-2:0, samples=100] {x^3} \closedcycle;" "\n"
    + courbe("b1_corrige", "x^3", "-2.1:2.1") + "\n"
    + texte(1.6, 1.6, r"$+4$") + "\n" + texte(-1.6, -1.6, r"$-4$", "otOrange!80!black") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0,9.7) {$+4$ et $-4$ se compensent : intégrale nulle};"
)

# --------------------------------------------------------------- b2 : valeur moyenne de 3x^2 sur [0 ; 2]
FIGURES["b2_corrige"] = repere(
    r"width=5.6cm, height=4.6cm, xmin=-0.3, xmax=2.5, ymin=-0.8, ymax=13, xtick={1,2}, ytick={8,12}, ylabel={}",
    r"  \addplot[draw=none, fill=otGreen!20, domain=0:2, samples=100] {3*x^2} \closedcycle;" "\n"
    + r"  \draw[otOrange, line width=1pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,4) -- (axis cs:2,4) -- (axis cs:2,0);" "\n"
    + courbe("b2_corrige", "3*x^2", "0:2.05") + "\n"
    + r"  \node[anchor=east,text=otGreenDark,inner sep=1.5pt] at (axis cs:-0.05,4) {$\mu = 4$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.1,13.2) {même aire : $8$ u.a.};"
)

# --------------------------------------------------------------- b3 : aire entre y = 2x et y = x^2
CB3 = r"width=5.8cm, height=4.6cm, xmin=-0.4, xmax=2.9, ymin=-0.6, ymax=5.8, xtick={1,2}, ytick={1,2,3}"
B3 = (courbe("b3", "x^2", "-0.3:2.3") + "\n" + courbe("b3", "2*x", "-0.25:2.3", "otNavy, line width=1.35pt, dash pattern=on 6pt off 2pt") + "\n"
      + r"  \node[etiq,text=otNavy,anchor=south west] at (axis cs:2.33,5.29) {$y=x^{2}$};" "\n"
      + r"  \node[etiq,text=otNavy,anchor=north west] at (axis cs:2.33,4.6) {$y=2x$};")
FIGURES["b3_enonce"] = repere(CB3, B3)
FIGURES["b3_corrige"] = repere(
    CB3 + ", ylabel={}",
    r"  \addplot[draw=none, fill=otGreen!35, domain=0:2, samples=100] {2*x} \closedcycle;" "\n"
    + r"  \addplot[draw=none, fill=white, domain=0:2, samples=100] {x^2} \closedcycle;" "\n"
    + B3 + "\n"
    + r"  \pnt[otGreenDark]{0}{0} \pnt[otGreenDark]{2}{4}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.1,5.85) {aire $= \frac{4}{3}$ u.a. (droite au-dessus)};"
)

# --------------------------------------------------------------- c2 : 4 rectangles à gauche pour x^2 sur [0 ; 1]
CC2 = r"width=5.6cm, height=4.6cm, xmin=-0.12, xmax=1.25, ymin=-0.1, ymax=1.2, xtick={0.25,0.5,0.75,1}, xticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}, ytick={0.5,1}, grid=none"
FIGURES["c2_enonce"] = repere(CC2, rectangles(lambda t: t * t, 0, 0.25, 4) + "\n" + courbe("c2", "x^2", "0:1.08"))
FIGURES["c2_corrige"] = repere(
    CC2 + ", ylabel={}",
    rectangles(lambda t: t * t, 0, 0.25, 4, style="draw=otGreenDark, fill=otGreen!25, line width=0.7pt") + "\n" + courbe("c2", "x^2", "0:1.08") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.55,1.25) {$0{,}25 \times 0{,}875 = 0{,}218\,75$, sous la courbe};"
)

# --------------------------------------------------------------- c4 : 1/x sur [1 ; 2], gauche (excès) et droite (défaut)
CC4 = r"width=5.8cm, height=4.6cm, xmin=-0.1, xmax=2.35, ymin=-0.08, ymax=1.25, xtick={1,1.5,2}, xticklabels={$1$,$1{,}5$,$2$}, ytick={0.5,1}, grid=none, ylabel={}"
FIGURES["c4_corrige"] = repere(
    CC4,
    rectangles(lambda t: 1 / t, 1, 0.5, 2, gauche=True, style="draw=otOrange, line width=0.9pt, dash pattern=on 4pt off 2pt") + "\n"
    + rectangles(lambda t: 1 / t, 1, 0.5, 2, gauche=False, style="draw=otGreenDark, fill=otGreen!25, line width=0.7pt") + "\n"
    + courbe("c4", "1/x", "0.85:2.25") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.1,1.3) {à droite $\frac{7}{12}$ (vert) $\le \ln 2 \le \frac{5}{6}$ à gauche};"
)

# --------------------------------------------------------------- épreuve : aires I_0, I_1, I_3 emboîtées
FIGURES["x5_corrige"] = repere(
    r"width=6cm, height=4.4cm, xmin=-0.08, xmax=1.15, ymin=-0.06, ymax=1.1, xtick={0.5,1}, xticklabels={$0{,}5$,$1$}, ytick={0.5,1}, yticklabels={$0{,}5$,$1$}, ylabel={}",
    r"  \addplot[draw=none, fill=otGreen!12, domain=0:1, samples=100] {exp(-x)} \closedcycle;" "\n"
    + r"  \addplot[draw=none, fill=otGreen!28, domain=0:1, samples=100] {x*exp(-x)} \closedcycle;" "\n"
    + r"  \addplot[draw=none, fill=otGreen!48, domain=0:1, samples=100] {x^3*exp(-x)} \closedcycle;" "\n"
    + courbe("x5_corrige", "exp(-x)", "0:1") + "\n"
    + courbe("x5_corrige", "x*exp(-x)", "0:1") + "\n"
    + courbe("x5_corrige", "x^3*exp(-x)", "0:1") + "\n"
    + r"  \draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] (axis cs:1,0) -- (axis cs:1,0.3679);" "\n"
    + texte(0.2, 0.65, r"$I_0$") + "\n" + texte(0.75, 0.27, r"$I_1$") + "\n" + texte(0.9, 0.1, r"$I_3$") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.55,1.15) {$x^{n+1}e^{-x} \le x^{n}e^{-x}$ : les aires diminuent};"
)
