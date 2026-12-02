# -*- coding: utf-8 -*-
"""Figures du quiz « Dérivation et convexité » (Terminale, notion 87).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait :
notes posées au-dessus du cadre, étiquettes de courbe au bout de la courbe, graduations coupées enlevées.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
import math

E = math.e
COURBES = {}
POINTS = {}
FIGURES = {}


def _n(v):
    return f"{v:.4f}"


def courbe(nom, expr, domaine, style="courbe", samples=300, extra=""):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}{extra}] {{{expr}}};"


def repere(cadre, corps, axe="otWeb"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


def xlab_bas(valeurs, y):
    """Graduations posées sous le cadre (la courbe longe l'axe des abscisses)."""
    return "\n".join(r"  \node[anchor=north,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.3pt] at (axis cs:%.4f,%s) {$%s$};"
                     % (v, y, t) for v, t in valeurs)


VERT = "otGreenDark, line width=1.6pt"
FIN = "otGreenDark, line width=1.1pt"

# --------------------------------------------------------------- a1 : chaîne x -> u -> v
FIGURES["a1_corrige"] = r"""
\begin{tikzpicture}[line cap=round, line join=round,
  boite/.style={draw=otNavy, line width=0.9pt, rounded corners=3pt, minimum width=1.05cm, minimum height=0.8cm, fill=otSky, text=otNavy},
  val/.style={inner sep=2pt, text=otInk},
  fl/.style={otMuted, line width=0.8pt, -{Stealth[length=2mm]}}]
  \node[val] (x) at (0,0) {$x$};
  \node[boite] (u) at (1.55,0) {$u$};
  \node[val] (ux) at (3.45,0) {$2x - 1$};
  \node[boite] (v) at (5.35,0) {$v$};
  \node[val, text=otGreenDark] (r) at (7.35,0) {$(2x - 1)^{2}$};
  \draw[fl] (x) -- (u);
  \draw[fl] (u) -- (ux);
  \draw[fl] (ux) -- (v);
  \draw[otGreenDark, line width=0.9pt, -{Stealth[length=2mm]}] (v) -- (r);
  \node[font=\otRegular\fontsize{8.5}{10}\selectfont, text=otMuted, anchor=north] at (1.55,-0.55) {d'abord $u$};
  \node[font=\otRegular\fontsize{8.5}{10}\selectfont, text=otMuted, anchor=north] at (5.35,-0.55) {puis $v$};
\end{tikzpicture}"""

# --------------------------------------------------------------- b1 : quatre courbes sur [-2 ; 2]
CB1 = r"width=4.2cm, height=3.6cm, xmin=-2.5, xmax=2.5, ymin=-2.4, ymax=2.4, xtick={-2,-1,1,2}, xticklabels={}, ytick={-2,-1,1,2}, yticklabels={}"
FIGURES["b1_a"] = repere(CB1, courbe("b1_a", "0.5*x^2-1", "-2:2"))
FIGURES["b1_b"] = repere(CB1, courbe("b1_b", "1-0.5*x^2", "-2:2"))
FIGURES["b1_c"] = repere(CB1, courbe("b1_c", "0.25*x^3", "-2:2"))
FIGURES["b1_d"] = repere(CB1, courbe("b1_d", "ln(x+3)-0.5", "-2:2"))
FIGURES["b1_corrige"] = repere(
    r"width=6.2cm, height=4.4cm, xmin=-2.5, xmax=2.5, ymin=-1.6, ymax=1.6, xtick={-2,-1,1,2}, ytick={-1,1}, yticklabels={}, ylabel={}",
    r"  \draw[seuil] (axis cs:-1.5,0.125) -- (axis cs:2,1);" "\n"
    + courbe("b1_corrige", "0.5*x^2-1", "-2:2", VERT) + "\n"
    + r"  \pnt{-1.5}{0.125} \pnt{2}{1}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0,1.65) {en creux : sous ses sécantes};"
)
POINTS["b1"] = [(-1.5, 0.125), (2, 1)]

# --------------------------------------------------------------- b3 : courbe de f'(x) = -x^2 + 2x + 1
FP = "-x^2+2*x+1"
CB3 = r"width=6.2cm, height=4.6cm, xmin=-1.5, xmax=3.6, ymin=-3.2, ymax=2.8, xtick={-1,1,2,3}, ytick={-2,-1,1,2}"
FIGURES["b3_enonce"] = repere(
    CB3,
    courbe("b3_enonce", FP, "-1.2:3.2") + "\n"
    + r"  \node[etiq,text=otNavy,anchor=south west] at (axis cs:1.3,2.85) {courbe de $f'$};"
)
FIGURES["b3_corrige"] = repere(
    CB3 + ", ylabel={}",
    courbe("b3_corrige", FP, "-1.2:1", VERT) + "\n"
    + courbe("b3_corrige", FP, "1:3.2") + "\n"
    + r"  \pnt[otGreenDark]{1}{2}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1,2.85) {$f'$ croissante jusqu'en $1$ : $f$ convexe};"
)

# --------------------------------------------------------------- b4 : x e^x, inflexion en -2
YI = -2 * math.exp(-2)
POINTS["b4"] = (-2, YI)
FIGURES["b4_corrige"] = repere(
    r"width=6.8cm, height=4.6cm, xmin=-6.3, xmax=0.9, ymin=-0.62, ymax=0.75, xtick={-5,-4,-3,-2,-1}, xticklabels={}, ytick={-0.4,-0.2,0.2,0.4,0.6}, yticklabels={}, ylabel={}",
    xlab_bas([(-5, "-5"), (-4, "-4"), (-3, "-3"), (-2, "-2"), (-1, "-1")], -0.62) + "\n"
    + courbe("b4_corrige_tangente", "-exp(-2)*(x+4)", "-5.5:0.2", FIN, samples=2) + "\n"
    + courbe("b4_corrige", "x*exp(x)", "-6:0.42") + "\n"
    + r"  \pnt[otGreenDark]{-2}{" + _n(YI) + "}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:-2.7,0.78) {la courbe traverse sa tangente en $-2$};"
)

# --------------------------------------------------------------- c2 : racine carrée sous sa tangente en 4
FIGURES["c2_corrige"] = repere(
    r"width=6.6cm, height=4.4cm, xmin=-0.5, xmax=9.6, ymin=-0.4, ymax=3.6, xtick={2,4,6,8}, ytick={1,2,3}",
    courbe("c2_corrige_tangente", "x/4+1", "0:9", FIN, samples=2) + "\n"
    + courbe("c2_corrige", "sqrt(x)", "0:9", samples=300) + "\n"
    + r"  \guides{4}{2}" "\n"
    + r"  \pnt[otGreenDark]{4}{2}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:9.15,2.95) {$y=\sqrt{x}$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:4.5,3.65) {tangente en $4$ : $y=\frac{x}{4}+1$, au-dessus};"
)

# --------------------------------------------------------------- c3 : x^3 - 3x et sa tangente y = 2 en -1
FIGURES["c3_corrige"] = repere(
    r"width=6.4cm, height=4.8cm, xmin=-2.6, xmax=2.8, ymin=-5.6, ymax=5.6, xtick={-2,-1,1,2}, xticklabels={,$-1$,$1$,$2$}, ytick={-4,-2,2,4}, ylabel={}",
    courbe("c3_corrige_tangente", "2", "-2.5:2.5", FIN, samples=2) + "\n"
    + courbe("c3_corrige", "x^3-3*x", "-2.3:2.3") + "\n"
    + r"  \pnt[otGreenDark]{-1}{2} \pnt[otGreenDark]{2}{2}" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=west] at (axis cs:2.55,2) {$y=2$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0,5.65) {sous la tangente avant $2$, au-dessus après};"
)
POINTS["c3"] = [(-1, 2), (2, 2)]

# --------------------------------------------------------------- c4 : |x^2 - 4|, points anguleux
FIGURES["c4_corrige"] = repere(
    r"width=6.4cm, height=4.4cm, xmin=-3.5, xmax=3.6, ymin=-0.6, ymax=6.6, xtick={-3,-2,-1,1,2,3}, ytick={2,4,6}, ylabel={}",
    courbe("c4_corrige", "abs(x^2-4)", "-3.2:3.2", samples=401) + "\n"
    + r"  \pnt[otGreenDark]{-2}{0} \pnt[otGreenDark]{2}{0}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0,6.65) {angles en $-2$ et en $2$ : pas de tangente};"
)

# --------------------------------------------------------------- c5 : x^3 - 3x^2, inflexion (1 ; -2)
FIGURES["c5_corrige"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-1.4, xmax=3.6, ymin=-4.7, ymax=2.6, xtick={-1,1,2,3}, xticklabels={$-1$,$1$,$2$,}, ytick={-4,-2,2}, ylabel={}",
    courbe("c5_corrige_tangente", "-3*x+1", "0.25:1.75", FIN, samples=2) + "\n"
    + courbe("c5_corrige", "x^3-3*x^2", "-1:3.2") + "\n"
    + r"  \pnt{0}{0} \pnt{2}{-4}" "\n"
    + r"  \pnt[otGreenDark]{1}{-2}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1,2.65) {inflexion en $(1\,;-2)$};"
)

# --------------------------------------------------------------- épreuve : carré de Lorenz (sans la courbe de L)
CL = (r"width=5.6cm, height=5.0cm, xmin=-0.08, xmax=1.08, ymin=-0.08, ymax=1.12, xtick={1}, ytick={1},"
      r" xlabel={}, ylabel={}")
_AXES_L = (r"  \node[note,anchor=north] at (axis cs:0.5,-0.1) {part de la population la plus pauvre};" "\n"
           r"  \node[note,anchor=south,rotate=90] at (axis cs:-0.1,0.5) {part des richesses};")
FIGURES["ex_contexte"] = repere(
    CL,
    _AXES_L + "\n"
    + r"  \draw[otNavy, line width=1.1pt] (axis cs:0,0) -- (axis cs:1,1);" "\n"
    + r"  \pnt{0}{0} \pnt{1}{1}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:0.93,1.05) {droite d'égalité $y=x$};"
)
L = "x*exp(x-1)"
FIGURES["x6_corrige"] = repere(
    CL,
    _AXES_L + "\n"
    + r"  \addplot[otMuted, line width=1.1pt, domain=0:1, samples=2, name path=d] {x};" "\n"
    + courbe("x6_corrige", L, "0:1", extra=", name path=l") + "\n"
    + r"  \addplot[otGreen!30] fill between[of=d and l];" "\n"
    + r"  \pnt{0}{0} \pnt{1}{1}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=north west] at (axis cs:0.72,0.45) {$\mathcal{C}_L$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.5,1.14) {$L(x) \le x$ : sous la droite d'égalité};"
)
FIGURES["x7_corrige"] = repere(
    CL,
    _AXES_L + "\n"
    + courbe("x7_corrige_tangente", "2*x-1", "0.47:1.06", FIN, samples=2) + "\n"
    + courbe("x7_corrige", L, "0:1") + "\n"
    + r"  \pnt[otGreenDark]{1}{1}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:0.4,0.3) {$\mathcal{C}_L$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.5,1.14) {au-dessus de sa tangente $y=2x-1$};"
)
