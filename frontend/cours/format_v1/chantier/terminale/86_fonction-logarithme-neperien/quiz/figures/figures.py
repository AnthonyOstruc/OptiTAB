# -*- coding: utf-8 -*-
"""Figures du quiz « Fonction logarithme népérien » (Terminale, notion 86).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
import math

E = math.e
COURBES = {}
POINTS = {}
FIGURES = {}


def _n(v):
    return f"{v:.4f}"


def courbe(nom, expr, domaine, style="courbe", samples=300):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}] {{{expr}}};"


def repere(cadre, corps, axe="otWeb"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


def bissection(f, a, b, n=80):
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


VERT = "otGreenDark, line width=1.6pt"

# --------------------------------------------------------------- a1 : e^x = 7, solution ln 7
L7 = math.log(7)
POINTS["a1"] = (L7, 7)
FIGURES["a1_corrige"] = repere(
    r"width=6cm, height=5cm, xmin=-1.6, xmax=2.7, ymin=-0.8, ymax=9, xtick={1}, ytick={2,4,6}",
    r"  \draw[seuil] (axis cs:-1.5,7) -- (axis cs:2.5,7);" "\n"
    + courbe("a1_corrige", "exp(x)", "-1.5:2.17") + "\n"
    + r"  \draw[guide] (axis cs:" + _n(L7) + ",0) -- (axis cs:" + _n(L7) + ",7);" "\n"
    + r"  \pnt[otGreenDark]{" + _n(L7) + r"}{7}" "\n"
    + r"  \pnt[otGreenDark]{" + _n(L7) + r"}{0}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:2.55,7) {$y=7$};" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:" + _n(L7 + 0.05) + r",-0.15) {$\ln 7$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:2.25,8.5) {$y=e^{x}$};"
)

# --------------------------------------------------------------- b2 : ln x < 0 sur ]0 ; 1[
FIGURES["b2_corrige"] = repere(
    r"width=6.4cm, height=4.6cm, xmin=-0.3, xmax=5.4, ymin=-2.9, ymax=2.2, xtick={1,2,3,4,5}, xticklabels={,2,3,4,5}, ytick={-2,-1,1}",
    courbe("b2_corrige", "ln(x)", "0.06:1", VERT) + "\n"
    + courbe("b2_corrige", "ln(x)", "1:5.1") + "\n"
    + r"  \pnt[otGreenDark]{1}{0}" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:1.05,-0.12) {$1$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.5,2.25) {$\ln x < 0$ sur $]0\,;1[$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:5.2,1.63) {$y=\ln x$};"
)

# --------------------------------------------------------------- b4 : tangente en e passant par O
POINTS["b4"] = (E, 1)
FIGURES["b4_corrige"] = repere(
    r"width=6.6cm, height=4.6cm, xmin=-0.4, xmax=5.6, ymin=-1.9, ymax=2.4, xtick={1,2,2.71828,4,5}, xticklabels={,2,,4,5}, ytick={-1,1,2}",
    courbe("b4_corrige", "ln(x)", "0.17:5.4") + "\n"
    + courbe("b4_corrige_tangente", "x/2.71828", "-0.3:5.4", "otGreenDark, line width=1.1pt", samples=2) + "\n"
    + r"  \draw[guide] (axis cs:2.71828,0) -- (axis cs:2.71828,1);" "\n"
    + r"  \pnt[otGreenDark]{2.71828}{1} \pnt[otGreenDark]{0}{0}" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north] at (axis cs:2.71828,-0.1) {$e$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.6,2.45) {tangente en $e$ : $y=\frac{x}{e}$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:5.5,1.69) {$y=\ln x$};"
)

# --------------------------------------------------------------- c2 : ln(x - 1) < 2
B2 = 1 + E ** 2
POINTS["c2"] = B2
FIGURES["c2_corrige"] = repere(
    r"width=6.6cm, height=4.6cm, xmin=-0.5, xmax=11, ymin=-2.6, ymax=3.3, xtick={5,10}, ytick={-2,-1,1,2}",
    r"  \draw[seuil] (axis cs:0.3,2) -- (axis cs:10.4,2);" "\n"
    + r"  \draw[otMuted, line width=0.8pt, dash pattern=on 4pt off 2pt on 1pt off 2pt] (axis cs:1,-2.5) -- (axis cs:1,3.1);" "\n"
    + courbe("c2_corrige", "ln(x-1)", "1.08:10.6") + "\n"
    + r"  \sol{1}{" + _n(B2) + r"}" "\n"
    + r"  \borneO{1} \borneO{" + _n(B2) + r"}" "\n"
    + r"  \draw[guide] (axis cs:" + _n(B2) + ",0) -- (axis cs:" + _n(B2) + ",2);" "\n"
    + r"  \pnt[otGreenDark]{" + _n(B2) + r"}{2}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:10.5,2) {$y=2$};" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north] at (axis cs:" + _n(B2) + r",-0.15) {$1+e^{2}$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:1.35,-1.6) {$y=\ln(x-1)$};" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north east] at (axis cs:0.9,-0.1) {$1$};"
)

# --------------------------------------------------------------- c4 : x - ln x, minimum 1 en 1
FIGURES["c4_corrige"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-0.3, xmax=4.4, ymin=-0.4, ymax=3.6, xtick={1,2,3,4}, ytick={1,2,3}",
    courbe("c4_corrige", "x-ln(x)", "0.045:4.2") + "\n"
    + r"  \guides{1}{1}" "\n"
    + r"  \pnt[otGreenDark]{1}{1}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:1.12,0.5) {$\min = 1$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:4.3,2.77) {$\mathcal{C}_f$};"
)

# --------------------------------------------------------------- c5 : ln sous sa tangente y = x - 1
FIGURES["c5_corrige"] = repere(
    r"width=6.4cm, height=4.6cm, xmin=-0.3, xmax=4.6, ymin=-2.6, ymax=3.3, xtick={1,2,3,4}, xticklabels={,2,3,4}, ytick={-2,-1,1,2}",
    courbe("c5_corrige_tangente", "x-1", "0.12:4.2", "otGreenDark, line width=1.1pt", samples=2) + "\n"
    + courbe("c5_corrige", "ln(x)", "0.08:4.3") + "\n"
    + r"  \pnt[otGreenDark]{1}{0}" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=west] at (axis cs:4.35,3.1) {$y=x-1$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:4.4,1.46) {$y=\ln x$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.1,3.35) {courbe sous sa tangente en $1$};"
)

# --------------------------------------------------------------- épreuve : f(x) = x ln x - x
F = "x*ln(x)-x"
CF = r"width=6.6cm, height=4.6cm, xmin=-0.3, xmax=4.3, ymin=-1.7, ymax=2.6, xtick={1,2,3,4}, xticklabels={,2,3,4}, ytick={-1,1,2}"
FIGURES["x4_corrige"] = repere(
    CF,
    courbe("x4_corrige", F, "0.002:4.05") + "\n"
    + r"  \guides{1}{-1}" "\n"
    + r"  \pntv{0}{0} \pnt{2.71828}{0}" "\n"
    + r"  \pnt[otGreenDark]{1}{-1}" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=south west] at (axis cs:1.04,0.05) {$1$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:1.15,-1.1) {$\min = -1$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=north] at (axis cs:2.71828,-0.12) {$e$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:3.55,1.25) {$\mathcal{C}_f$};"
)

f = lambda v: v * math.log(v) - v + 0.5
S1 = bissection(f, 0.05, 1.0)
S2 = bissection(f, 1.0, E)
POINTS["x8"] = [S1, S2]
FIGURES["x8_corrige"] = repere(
    CF,
    r"  \draw[seuil] (axis cs:-0.2,-0.5) -- (axis cs:4.1,-0.5);" "\n"
    + courbe("x8_corrige", F, "0.002:4.05") + "\n"
    + courbe("x8_corrige_tangente", "x-2.71828", "1.25:4.2", "otGreenDark, line width=1.1pt", samples=2) + "\n"
    + r"  \pnt[otGreenDark]{" + _n(S1) + r"}{-0.5} \pnt[otGreenDark]{" + _n(S2) + r"}{-0.5}" "\n"
    + r"  \pnt[otGreenDark]{2.71828}{0}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:4.15,-0.5) {$y=-0{,}5$};" "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=west] at (axis cs:4.3,1.48) {$y=x-e$};" "\n"
    + r"  \node[etiq,text=otNavy,anchor=south east] at (axis cs:3.5,1.3) {$\mathcal{C}_f$};"
)
