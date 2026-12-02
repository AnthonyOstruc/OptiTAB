# -*- coding: utf-8 -*-
"""Figures du quiz « Chaînes de Markov » (maths expertes, notion 567).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Données (matrices, graphes, termes) dans POINTS, recoupées par verif_quiz.py ; poids écrits à côté des arcs,
jamais dessus ; réponses en vert ; énoncé sans réponse.
"""
from fractions import Fraction as Fr

FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\pgfplotsset{otSuite/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  ymajorgrids=true, grid style={otRule!75,line width=0.35pt},
  every axis x label/.style={at={(current axis.south east)},anchor=west,font=\normalsize,text=otMuted,xshift=3pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted,yshift=4pt},
  scale only axis, clip=false, axis on top=false,
  /pgf/number format/use comma,
}}
\tikzset{
  etat/.style={circle,draw=otNavy,fill=white,line width=0.9pt,minimum size=8mm,inner sep=0pt,font=\normalsize,text=otNavy},
  arcV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.5mm]}},
  arete/.style={otNavy!70,line width=1pt},
  poids/.style={font=\otMedium\fontsize{9.5}{11}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.5pt},
}
"""


def fr(x):
    return f"{x}".replace(".", "{,}")


def graphe2(e1, e2, P):
    """Graphe probabiliste à deux états : arcs courbes entre les états, boucles à l'extérieur, poids à côté."""
    (p11, p12), (p21, p22) = P
    return "\n".join([
        r"\begin{tikzpicture}[x=10mm,y=10mm]",
        rf"\node[etat] (a) at (0,0) {{${e1}$}};",
        rf"\node[etat] (b) at (3.6,0) {{${e2}$}};",
        r"\draw[arcV] (a) to[bend left=32] (b);",
        r"\draw[arcV] (b) to[bend left=32] (a);",
        r"\draw[arcV] (a.150) to[out=150,in=210,looseness=7] (a.210);",
        r"\draw[arcV] (b.30) to[out=30,in=-30,looseness=7] (b.-30);",
        rf"\node[poids,anchor=south] at (1.8,0.66) {{${fr(p12)}$}};",
        rf"\node[poids,anchor=north] at (1.8,-0.66) {{${fr(p21)}$}};",
        rf"\node[poids,anchor=east] at (-1.25,0) {{${fr(p11)}$}};",
        rf"\node[poids,anchor=west] at (4.85,0) {{${fr(p22)}$}};",
        r"\end{tikzpicture}",
    ])


# --------------------------------------------------------------- a1 : journal (L) ou télévision (T)
P_LT = ((0.6, 0.4), (0.1, 0.9))
POINTS["a1"] = P_LT
FIGURES["a1_corrige"] = graphe2("L", "T", P_LT)

# --------------------------------------------------------------- b3 : p(n+1) = 0,5 p(n) + 0,1, p0 = 1 ; limite 0,2
p = [Fr(1)]
for _ in range(8):
    p.append(Fr(1, 2) * p[-1] + Fr(1, 10))
POINTS["b3"] = p
pts = "\n  ".join(rf"\fill[{'otGreenDark' if k == 3 else 'otNavy'}] (axis cs:{k},{float(v):.5f}) circle ({'2.8' if k == 3 else '2.1'}pt);"
                  for k, v in enumerate(p))
FIGURES["b3_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, width=6.6cm, height=4.4cm, xmin=-0.4, xmax=8.6, ymin=0, ymax=1.1,
  xtick={0,1,...,8}, ytick={0.2,0.4,0.6,0.8,1}, yticklabels={$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$,$1$}, xlabel={$n$}, ylabel={$p_n$}]
  \draw[otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (axis cs:-0.4,0.2) -- (axis cs:8.6,0.2);
  """ + pts + r"""
  \node[legendeV,anchor=south west] at (axis cs:3.15,0.31) {$p_3 = 0{,}3$};
  \node[legendeV,anchor=north east] at (axis cs:8.6,0.17) {limite $0{,}2$};
\end{axis}
\end{tikzpicture}"""

# --------------------------------------------------------------- c3 : marche aléatoire sur un carré ABCD avec la diagonale [AC]
SOMMETS = {"A": (0, 0), "B": (2.6, 0), "C": (2.6, 2.6), "D": (0, 2.6)}
ARETES = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
POINTS["c3"] = {"sommets": list(SOMMETS), "aretes": ARETES}
deg = {s: sum(1 for e in ARETES if s in e) for s in SOMMETS}
m = len(ARETES)
ANC = {"A": "north east", "B": "north west", "C": "south west", "D": "south east"}
POS_LAB = {"A": (-0.45, -0.45), "B": (3.05, -0.45), "C": (3.05, 3.05), "D": (-0.45, 3.05)}


def marche(corrige):
    T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    for s, (x, y) in SOMMETS.items():
        T.append(rf"\node[etat] ({s}) at ({x},{y}) {{${s}$}};")
    for u, v in ARETES:
        T.append(rf"\draw[arete] ({u}) -- ({v});")
    if corrige:
        for s, (x, y) in POS_LAB.items():
            pi = Fr(deg[s], 2 * m)
            T.append(rf"\node[legendeV,anchor={ANC[s].replace('north', 'S').replace('south', 'north').replace('S', 'south')}] at ({x},{y}) {{$d = {deg[s]}$, $\pi = \frac{{{pi.numerator}}}{{{pi.denominator}}}$}};")
        T.append(rf"\node[legendeV,anchor=north west] at (-0.6,-1.05) {{$m = {m}$ arêtes : $\pi_i = \frac{{d_i}}{{2m}} = \frac{{d_i}}{{10}}$}};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


FIGURES["c3_enonce"] = marche(False)
FIGURES["c3_corrige"] = marche(True)

# --------------------------------------------------------------- épreuve : victoire (V) ou défaite (D)
P_VD = ((0.7, 0.3), (0.4, 0.6))
POINTS["ex"] = P_VD
FIGURES["x1_corrige"] = graphe2("V", "D", P_VD)
