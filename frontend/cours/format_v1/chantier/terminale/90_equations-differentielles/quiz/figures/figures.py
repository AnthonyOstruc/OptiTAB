# -*- coding: utf-8 -*-
"""Figures du quiz « Équations différentielles » (Terminale, notion 90).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait :
notes au-dessus du cadre (lettre y retirée), étiquettes de courbe au bout, hors du quadrillage.
COURBES : expressions tracées (recontrôlées dans verif_quiz.py) ; POINTS : points calculés.
"""
import math

COURBES = {}
POINTS = {}
FIGURES = {}


def courbe(nom, expr, domaine, style="courbe", samples=200):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}] {{{expr}}};"


def repere(cadre, corps, axe="otWeb"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


VERT = "otGreenDark, line width=1.6pt"
PALE = "otNavy!30, line width=1pt"

# --------------------------------------------------------------- b3 : solutions de y' = -2y + 6, celle qui passe par (0 ; 1)
_fam = [courbe("b3_famille", f"{c}*exp(-2*x)+3", "0:2.5", PALE) for c in (-3, -1, 1, 3)]
FIGURES["b3_corrige"] = repere(
    r"width=6.2cm, height=4.6cm, xmin=-0.3, xmax=2.9, ymin=-0.5, ymax=6.6, xtick={1,2}, ytick={1,2,3,4,5,6}, ylabel={}",
    r"  \draw[seuil] (axis cs:0,3) -- (axis cs:2.6,3);" "\n"
    + "\n".join(_fam) + "\n"
    + courbe("b3_corrige", "3-2*exp(-2*x)", "0:2.5", VERT) + "\n"
    + r"  \pnt[otGreenDark]{0}{1}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:2.62,3) {$y=3$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.3,6.7) {$y = 3 - 2e^{-2x}$ : la seule qui passe par $(0\,;1)$};"
)
POINTS["b3"] = (0, 1)

# --------------------------------------------------------------- c2 : refroidissement T(t) = 25 + 60 e^{-0,2t}
T5 = 25 + 60 * math.exp(-1)
POINTS["c2"] = (5, T5)
FIGURES["c2_corrige"] = repere(
    r"width=6.4cm, height=4.6cm, xmin=-1, xmax=27, ymin=-4, ymax=98, xtick={5,10,15,20,25}, ytick={25,50,75}, xlabel={$t$}, ylabel={}",
    r"  \draw[seuil] (axis cs:0,25) -- (axis cs:25.5,25);" "\n"
    + courbe("c2_corrige", "25+60*exp(-0.2*x)", "0:25") + "\n"
    + r"  \guides{5}{" + f"{T5:.4f}" + "}" "\n"
    + r"  \pnt[otGreenDark]{5}{" + f"{T5:.4f}" + "}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:25.7,25) {$25$ °C};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:12,99) {$T(5) = 25 + \frac{60}{e} \approx 47{,}1$ °C};"
)

# --------------------------------------------------------------- c3 : méthode d'Euler pour y' = -y + 1, pas 0,5
EUL = [0.0]
for _ in range(4):
    EUL.append(EUL[-1] + 0.5 * (-EUL[-1] + 1))
POINTS["c3"] = [(0.5 * k, v) for k, v in enumerate(EUL)]
_ligne = " -- ".join(f"(axis cs:{0.5 * k},{v:.5f})" for k, v in enumerate(EUL))
FIGURES["c3_corrige"] = repere(
    r"width=6.2cm, height=4.4cm, xmin=-0.15, xmax=2.7, ymin=-0.1, ymax=1.18, xtick={0.5,1,1.5,2}, xticklabels={$0{,}5$,$1$,$1{,}5$,$2$}, ytick={0.5,1}, yticklabels={$0{,}5$,$1$}, ylabel={}",
    courbe("c3_corrige", "1-exp(-x)", "0:2.2") + "\n"
    + r"  \draw[otGreenDark, line width=1.2pt] " + _ligne + ";" "\n"
    + "\n".join(rf"  \pnt[otGreenDark]{{{0.5 * k}}}{{{v:.5f}}}" for k, v in enumerate(EUL)) + "\n"
    + r"  \node[etiq,text=otNavy,anchor=west] at (axis cs:2.25,0.8) {$1 - e^{-x}$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.2,1.22) {Euler, pas $0{,}5$ : $y_1 = 0{,}5$, $y_2 = 0{,}75$…};"
)

# --------------------------------------------------------------- épreuve : schéma de la perfusion (sans réponse)
FIGURES["ex_contexte"] = r"""
\begin{tikzpicture}[line cap=round, line join=round]
  \node[draw=otNavy, line width=1pt, rounded corners=4pt, fill=otSky, minimum width=3.2cm, minimum height=1.5cm, align=center, text=otNavy] (sang) at (0,0) {sang\\quantité $Q(t)$};
  \draw[otNavy, line width=1.1pt, -{Stealth[length=2.6mm]}] (-4.1,0) -- (sang.west);
  \draw[otOrange!85!black, line width=1.1pt, -{Stealth[length=2.6mm]}] (sang.east) -- (4.1,0);
  \node[font=\otRegular\fontsize{8.5}{10}\selectfont, text=otNavy, anchor=south, align=center] at (-2.85,0.12) {perfusion\\$5$ mg/h};
  \node[font=\otRegular\fontsize{8.5}{10}\selectfont, text=otOrange!85!black, anchor=south, align=center] at (2.85,0.12) {élimination\\$25\,\%$ par heure};
\end{tikzpicture}"""

# --------------------------------------------------------------- épreuve : Q(t) = 20 - 20 e^{-0,25t}
Q = "20-20*exp(-0.25*x)"
CQ = r"width=6.4cm, height=4.4cm, xmin=-1, xmax=26, ymin=-1.5, ymax=24, xtick={4,8,12,16,20,24}, ytick={5,10,15}, xlabel={$t$}, ylabel={}"
FIGURES["x4_corrige"] = repere(
    CQ,
    r"  \draw[seuil] (axis cs:0,20) -- (axis cs:24.5,20);" "\n"
    + courbe("x4_corrige", Q, "0:24") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:24.7,20) {$20$ mg};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:12,24.3) {$Q$ croît vers $20$ mg sans l'atteindre};"
)
T0 = 4 * math.log(4)
POINTS["x6"] = (T0, 15)
FIGURES["x6_corrige"] = repere(
    CQ,
    r"  \draw[seuil] (axis cs:0,15) -- (axis cs:24.5,15);" "\n"
    + courbe("x6_corrige", Q, "0:24") + "\n"
    + rf"  \sol{{{T0:.4f}}}{{24}}" "\n"
    + rf"  \guidev{{{T0:.4f}}}{{15}}" "\n"
    + rf"  \pnt[otGreenDark]{{{T0:.4f}}}{{15}}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:24.7,15) {$15$ mg};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:12,24.3) {efficace à partir de $t_0 = 4\ln 4 \approx 5{,}5$ h};"
)
