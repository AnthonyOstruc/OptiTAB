# -*- coding: utf-8 -*-
"""Figures du quiz « Graphes et matrices » (maths expertes, notion 104).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Données (matrices, arcs, points) dans POINTS, recoupées par verif_quiz.py ; réponses en vert ;
aucun texte sur un trait ; graphe orienté dessiné sans croisement d'arcs.
"""
import math

FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\colorlet{otGreenTint}{otGreen!18}
\tikzset{
  coef/.style={font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,minimum width=7mm,minimum height=6mm,inner sep=0pt},
  coefV/.style={coef,text=otGreenDark,font=\otMedium\fontsize{10}{12}\selectfont},
  bandeV/.style={fill=otGreenTint,draw=otGreenDark,line width=0.8pt,rounded corners=1mm},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.5pt},
  sommet/.style={circle,draw=otNavy,fill=white,line width=0.9pt,minimum size=7.5mm,inner sep=0pt,font=\normalsize,text=otNavy},
  arc/.style={otNavy!70,line width=0.9pt,-{Stealth[length=2.6mm]},shorten >=1pt},
  arcV/.style={otGreenDark,line width=1.6pt,-{Stealth[length=3mm]},shorten >=1pt},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  grille/.style={otRule!75,line width=0.35pt,step=1},
  pointille/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
}
"""


# --------------------------------------------------------------- a3 : (AB)_21 = ligne 2 de A × colonne 1 de B
A3 = [[2, -1], [3, 4]]
B3 = [[1, 5], [2, -3]]
POINTS["a3"] = (A3, B3)


def matrice(M, x0, y0, nom, ligne=None, colonne=None, dx=0.75, dy=0.62):
    """Matrice dessinée (parenthèses) ; ligne ou colonne mise en évidence en vert."""
    n, p = len(M), len(M[0])
    T = []
    if ligne is not None:
        y = y0 - ligne * dy
        T.append(rf"\draw[bandeV] ({x0 - 0.33},{y - 0.27}) rectangle ({x0 + (p - 1) * dx + 0.33},{y + 0.27});")
    if colonne is not None:
        x = x0 + colonne * dx
        T.append(rf"\draw[bandeV] ({x - 0.33},{y0 + 0.27}) rectangle ({x + 0.33},{y0 - (n - 1) * dy - 0.27});")
    for i in range(n):
        for j in range(p):
            st = "coefV" if i == ligne or j == colonne else "coef"
            T.append(rf"\node[{st}] at ({x0 + j * dx},{y0 - i * dy}) {{${M[i][j]}$}};")
    h = (n - 1) * dy / 2 + 0.42
    yc = y0 - (n - 1) * dy / 2
    xa, xb = x0 - 0.45, x0 + (p - 1) * dx + 0.45
    T.append(rf"\draw[otInk,line width=0.7pt] ({xa + 0.12},{yc + h}) to[bend right=28] ({xa + 0.12},{yc - h});")
    T.append(rf"\draw[otInk,line width=0.7pt] ({xb - 0.12},{yc + h}) to[bend left=28] ({xb - 0.12},{yc - h});")
    T.append(rf"\node[lab,anchor=east] at ({xa - 0.18},{yc}) {{${nom} =$}};")
    return T


T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
T += matrice(A3, 1.1, 0, "A", ligne=1)
T += matrice(B3, 4.6, 0, "B", colonne=0)
T.append(r"\node[legendeV,anchor=north west] at (0,-1.15) {$(AB)_{21} = 3 \times 1 + 4 \times 2 = 11$};")
T.append(r"\node[legende,anchor=north west] at (0,-1.65) {ligne 2 de $A$, colonne 1 de $B$};")
T.append(r"\end{tikzpicture}")
FIGURES["a3_corrige"] = "\n".join(T)

# --------------------------------------------------------------- b5 : rotation d'angle π/2, M(3 ; −1) -> M'(1 ; 3)
M = (3, -1)
Mp = (-M[1], M[0])
POINTS["b5"] = (M, Mp)
r = math.hypot(*M)
a0, a1 = math.degrees(math.atan2(M[1], M[0])), math.degrees(math.atan2(Mp[1], Mp[0]))
FIGURES["b5_corrige"] = "\n".join([
    r"\begin{tikzpicture}[x=6.2mm,y=6.2mm,line cap=round,line join=round]",
    r"\draw[grille] (-1,-1) grid (3,3);",
    r"\draw[axe] (-1.6,0) -- (4.2,0);",
    r"\draw[axe] (0,-1.6) -- (0,4.2);",
    r"\node[lab,text=otMuted,anchor=north east] at (-0.04,-0.04) {$O$};",
    r"\draw[pointille] (0,0) -- (3,-1) (0,0) -- (1,3);",
    rf"\draw[otGreenDark,line width=1pt,-{{Stealth[length=2.2mm]}}] ({a0}:1.6) arc[start angle={a0},end angle={a1},radius=1.6];",
    r"\fill[otNavy] (3,-1) circle (2.2pt);",
    r"\fill[otGreenDark] (1,3) circle (2.4pt);",
    r"\node[lab,text=otNavy,anchor=west] at (3.1,-1) {$M(3\,;-1)$};",
    r"\node[lab,text=otGreenDark,anchor=south west] at (1.08,3.05) {$M'(1\,;3)$};",
    r"\node[legendeV,anchor=center] at (1.55,1.5) {$+\frac{\pi}{2}$};",
    r"\end{tikzpicture}",
])

# --------------------------------------------------------------- c3, c5 : graphe orienté K (sans croisement)
ARCS = [("E", "F"), ("E", "G"), ("F", "G"), ("F", "H"), ("G", "H"), ("H", "E")]
POINTS["K"] = {"sommets": ["E", "F", "G", "H"], "arcs": ARCS}
POS = {"E": (0, 0), "F": (1.9, 3.0), "H": (3.8, 0), "G": (1.9, 1.05)}
ANCRE = {"E": "east", "F": "south", "G": None, "H": "west"}


def graphe(verts=()):
    T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    for s, (x, y) in POS.items():
        T.append(rf"\node[sommet] ({s}) at ({x},{y}) {{${s}$}};")
    for u, v in ARCS:
        st = "arcV" if (u, v) in verts else "arc"
        T.append(rf"\draw[{st}] ({u}) -- ({v});")
    if verts:
        T.append(r"\node[legendeV,anchor=north west] at (-0.4,-0.55) {$E \to F \to H$ et $E \to G \to H$ : $2$ chemins};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


FIGURES["c3_enonce"] = graphe()
FIGURES["c3_corrige"] = graphe(verts={("E", "F"), ("F", "H"), ("E", "G"), ("G", "H")})
