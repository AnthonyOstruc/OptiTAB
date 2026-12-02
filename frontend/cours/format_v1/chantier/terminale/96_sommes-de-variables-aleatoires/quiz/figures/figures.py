# -*- coding: utf-8 -*-
"""Figures du quiz « Sommes de variables aléatoires » (Terminale, notion 96).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait.
POINTS : données recontrôlées dans verif_quiz.py.
"""
FIGURES = {}
POINTS = {}

# --------------------------------------------------------------- a1 : tableau des sommes de deux dés, S = 4 en vert
# case (x ; y) centrée en (x c ; -y c) ; en-têtes de colonnes sur la ligne y = 0, de lignes sur la colonne x = 0
c = 0.62
L = [r"\begin{tikzpicture}[line cap=round]"]
verts = []
for x in range(1, 7):
    for y in range(1, 7):
        if x + y == 4:
            verts.append((x, y))
            L.append(rf"  \fill[otGreen!28] ({x * c - c / 2:.3f},{-y * c - c / 2:.3f}) rectangle ({x * c + c / 2:.3f},{-y * c + c / 2:.3f});")
L.append(rf"  \draw[otMuted, line width=0.5pt, shift={{({c / 2:.3f},{-6 * c - c / 2:.3f})}}] (0,0) grid[step={c}] ({6 * c:.3f},{6 * c:.3f});")
for i in range(1, 7):
    L.append(rf"  \node[text=otNavy, font=\bfseries] at ({i * c:.3f},0) {{{i}}};")
    L.append(rf"  \node[text=otNavy, font=\bfseries] at (0,{-i * c:.3f}) {{{i}}};")
for x in range(1, 7):
    for y in range(1, 7):
        coul = "otGreenDark" if x + y == 4 else "otInk"
        L.append(rf"  \node[text={coul}] at ({x * c:.3f},{-y * c:.3f}) {{{x + y}}};")
L.append(rf"  \node[text=otMuted, anchor=south, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({3.5 * c:.3f},0.3) {{dé 1}};")
L.append(rf"  \node[text=otMuted, anchor=south, rotate=90, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at (-0.3,{-3.5 * c:.3f}) {{dé 2}};")
L.append(rf"  \node[text=otGreenDark, anchor=north, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({3.5 * c:.3f},{-6.5 * c - 0.12:.3f}) {{$3$ cases sur $36$ donnent $S = 4$}};")
L.append(r"\end{tikzpicture}")
POINTS["a1"] = verts
FIGURES["a1_corrige"] = "\n".join(L)

# --------------------------------------------------------------- épreuve : sigma(M_n) = 300 / sqrt(n)
POINTS["x7"] = [(900, 10), (3600, 5)]
FIGURES["x7_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=4.4cm, xmin=-200, xmax=4300, ymin=-1.5, ymax=32, xtick={900,1800,2700,3600}, ytick={5,10,20,30},
  xlabel={$n$}, ylabel={}, scaled x ticks=false]
  \addplot[courbe, domain=90:4100, samples=200] {300/sqrt(x)};
  \draw[guide] (axis cs:900,0) -- (axis cs:900,10) -- (axis cs:0,10);
  \draw[guide] (axis cs:3600,0) -- (axis cs:3600,5) -- (axis cs:0,5);
  \pnt[otGreenDark]{900}{10} \pnt[otGreenDark]{3600}{5}
  \node[etiq,text=otNavy,anchor=west] at (axis cs:4150,4.4) {$\sigma(M_n)$};
  \node[note,text=otGreenDark,anchor=south] at (axis cs:2050,32.5) {$n$ multiplié par $4$ : écart type divisé par $2$};
\end{axis}
\end{tikzpicture}"""
