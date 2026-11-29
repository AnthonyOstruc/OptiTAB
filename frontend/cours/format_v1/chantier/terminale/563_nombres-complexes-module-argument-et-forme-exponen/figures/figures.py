# -*- coding: utf-8 -*-
"""Figures de la notion 563 « Nombres complexes : module, argument et forme exponentielle » (maths expertes).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]

Les figures du cours et des exercices repris de la notion 102 (956, 957, 960, 961) sont celles de
chantier/terminale/102_nombres-complexes/figures/figures.py : on les reprend telles quelles (même style).
Les figures des exercices nouveaux (préfixe f563_) sont définies ici ; toutes les valeurs sont calculées.
"""
import importlib.util
import math
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "102_nombres-complexes" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_102", _SRC)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

PREAMBULE_EXTRA = _m.PREAMBULE_EXTRA
repere, FIN = _m.repere, _m.FIN
REPRISES = ["c_module_argument", "c_addition", "c_produit", "c_racines_unite",
            "trigo_z1z2", "trigo_z3z4", "ex957_puissances", "unite_n3", "unite_n4", "cubique_moins8", "expo_z1"]
FIGURES = {nom: _m.FIGURES[nom] for nom in REPRISES}


def f(v):
    return f"{v:.4f}"


# ------------------------------------------------ nouveau-1 : inégalité triangulaire, z1 = 3 + 4i, z2 = 1 - i
FIGURES["f563_somme"] = repere(-0.6, 5.2, -1.6, 4.8, 0.8, grille=(-0.5, -1.5, 5, 4.5),
                               tx=((1, "1", None), (3, "3", None), (4, "4", None)),
                               ty=((3, "3", None), (4, "4", None))) + r"""
\fill[otGreen!14] (0,0) -- (3,4) -- (4,3) -- (1,-1) -- cycle;
\draw[pointille] (3,4) -- (4,3) -- (1,-1);
\draw[vec,otNavy] (0,0) -- (3,4);
\draw[vec,otNavy] (0,0) -- (1,-1);
\draw[vec,otGreenDark] (0,0) -- (4,3);
\pz{3,4} \pz{1,-1} \pz[otGreenDark]{4,3}
\node[lab,text=otNavy,anchor=south east] at (3,4) {$M_1$};
\node[lab,text=otNavy,anchor=north west] at (1,-1) {$M_2$};
\node[lab,text=otGreenDark,anchor=west] at (4.05,3) {$S$};
\node[lab,text=otNavy,anchor=south east] at (1.4,2.1) {$5$};
\node[lab,text=otGreenDark,anchor=north west] at (2.2,1.5) {$5$};
\node[lab,text=otMuted,anchor=south west] at (3.55,3.55) {$\sqrt{2}$};
""" + FIN

# ------------------------------------------------ nouveau-2 : a = 2e^{iπ/3}, b = √2 e^{iπ/4}, q = a/b = √2 e^{iπ/12}
A2 = (1.0, math.sqrt(3))
Q2 = (math.sqrt(2) * math.cos(math.pi / 12), math.sqrt(2) * math.sin(math.pi / 12))
FIGURES["f563_quotient"] = repere(-0.5, 2.6, -0.5, 2.3, 1.45, grille=(-0.4, -0.4, 2.4, 2.1),
                                  tx=((1, "1", None), (2, "2", None)), ty=((1, "1", None),)) + rf"""
\draw[vec,otNavy] (0,0) -- ({f(A2[0])},{f(A2[1])});
\draw[vec,otNavy] (0,0) -- (1,1);
\draw[vec,otGreenDark] (0,0) -- ({f(Q2[0])},{f(Q2[1])});
\draw[ang] (0.45,0) arc (0:15:0.45);
\pz{{{f(A2[0])},{f(A2[1])}}} \pz{{1,1}} \pz[otGreenDark]{{{f(Q2[0])},{f(Q2[1])}}}
\node[lab,text=otNavy,anchor=south] at ({f(A2[0])},{f(A2[1])}) {{$a$}};
\node[lab,text=otNavy,anchor=south west] at (1,1) {{$b$}};
\node[lab,text=otGreenDark,anchor=west] at ({f(Q2[0] + 0.03)},{f(Q2[1])}) {{$q = \frac{{a}}{{b}}$}};
\node[lab,text=otOrange!80!black,anchor=north] at (0.4,-0.04) {{$\frac{{\pi}}{{12}}$}};
""" + FIN

# ------------------------------------------------ nouveau-3 : cos(π/8) et cos(3π/8) (les deux racines de 8X² − 8X + 1 = 0)
c8, c38 = math.cos(math.pi / 8), math.cos(3 * math.pi / 8)
FIGURES["f563_cos_pi8"] = repere(-0.3, 1.35, -0.3, 1.25, 2.6, tx=((1, "1", None),), ty=((1, "1", None),)) + rf"""
\draw[otMuted,line width=0.6pt] (1,0) arc (0:90:1);
\draw[vec,otGreenDark] (0,0) -- (22.5:1);
\draw[vec,otNavy!60] (0,0) -- (67.5:1);
\draw[pointille] (22.5:1) -- ({f(c8)},0);
\draw[pointille] (67.5:1) -- ({f(c38)},0);
\draw[ang] (0.35,0) arc (0:22.5:0.35);
\fill[otGreenDark] ({f(c8)},0) circle (2.2pt);
\fill[otNavy!60] ({f(c38)},0) circle (2.2pt);
\node[grad,text=otGreenDark,anchor=north] at ({f(c8)},-0.03) {{$\cos\frac{{\pi}}{{8}} \approx 0{{,}}92$}};
\node[grad,text=otNavy!70,anchor=north] at ({f(c38)},-0.03) {{$\cos\frac{{3\pi}}{{8}} \approx 0{{,}}38$}};
\node[lab,text=otOrange!80!black,anchor=west] at (0.38,0.07) {{$\frac{{\pi}}{{8}}$}};
\draw[otMuted,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] (45:1) -- ({f(math.sqrt(2) / 2)},0);
\node[grad,anchor=south west] at (45:1) {{$\frac{{\pi}}{{4}}$}};
""" + FIN


# ------------------------------------------------ nouveau-4 : pentagone régulier (racines cinquièmes de l'unité)
def pentagone(corrige):
    s = r"\begin{tikzpicture}[x=1.7cm,y=1.7cm,line cap=round,line join=round]" + "\n"
    pts = " -- ".join(f"({72 * k}:1)" for k in range(5))
    s += rf"\fill[otSky] {pts} -- cycle;" + "\n"
    s += r"\draw[axe] (-1.3,0) -- (1.4,0); \draw[axe] (0,-1.25) -- (0,1.3);" + "\n"
    s += r"\draw[otMuted,line width=0.6pt] (0,0) circle (1);" + "\n"
    s += rf"\draw[otNavy,line width=1.1pt] {pts} -- cycle;" + "\n"
    anc = {0: "south west", 1: "south west", 2: "south east", 3: "north east", 4: "north west"}
    for k in range(5):
        s += rf"\fill[otNavy] ({72 * k}:1) circle (2.2pt);" + "\n"
        s += rf"\node[lab,text=otNavy,anchor={anc[k]}] at ({72 * k}:1.04) {{$A_{k}$}};" + "\n"
    s += r"\node[lab,text=otMuted,anchor=north east] at (-0.02,-0.02) {$O$};" + "\n"
    if corrige:
        c = math.cos(2 * math.pi / 5)
        s += rf"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt] (72:1) -- (288:1);" + "\n"
        s += rf"\fill[otGreenDark] ({f(c)},0) circle (2.2pt);" + "\n"
        s += rf"\node[grad,text=otGreenDark,anchor=north west,fill=none] at ({f(c + 0.03)},-0.04) {{$\cos\frac{{2\pi}}{{5}}$}};" + "\n"
    return s + FIN


FIGURES["f563_pentagone_enonce"] = pentagone(False)
FIGURES["f563_pentagone"] = pentagone(True)

# ------------------------------------------------ nouveau-5 : spirale z_{n+1} = (1 + i)/2 z_n, z_0 = 4
Z = [complex(4, 0)]
for _ in range(9):
    Z.append(Z[-1] * complex(0.5, 0.5))
s = repere(-1.6, 4.7, -0.9, 2.7, 1.4, grille=(-1.5, -0.8, 4.5, 2.5), tx=((2, "2", "north west"), (4, "4", None)), ty=((1, "1", None),))
chemin = " -- ".join(f"({f(z.real)},{f(z.imag)})" for z in Z)
s += rf"\draw[otNavy,line width=0.9pt] {chemin};" + "\n"
for k in range(4):
    s += rf"\draw[otGreenDark!60,line width=0.5pt] (0,0) -- ({f(Z[k + 1].real)},{f(Z[k + 1].imag)});" + "\n"
# angle droit en M1
u = (Z[0] - Z[1]) / abs(Z[0] - Z[1]) * 0.18
v = (0 - Z[1]) / abs(Z[1]) * 0.18
p1, p2, p3 = Z[1] + u, Z[1] + u + v, Z[1] + v
s += rf"\draw[otGreenDark,line width=0.6pt] ({f(p1.real)},{f(p1.imag)}) -- ({f(p2.real)},{f(p2.imag)}) -- ({f(p3.real)},{f(p3.imag)});" + "\n"
anc = ["north", "south west", "south east", "east", "north east", "north", "north west", "west", "west", "west"]
for k, z in enumerate(Z[:6]):
    s += rf"\fill[otNavy] ({f(z.real)},{f(z.imag)}) circle (2pt);" + "\n"
    s += rf"\node[lab,text=otNavy,anchor={anc[k]}] at ({f(z.real)},{f(z.imag)}) {{$M_{k}$}};" + "\n"
FIGURES["f563_spirale"] = s + FIN

# ------------------------------------------------ nouveau-6 : aire sous cos^4 sur [0 ; π/2]
FIGURES["f563_cos4"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=7cm, height=4.6cm, xmin=-0.1, xmax=1.75, ymin=-0.08, ymax=1.18,
  xtick={0.7854,1.5708}, xticklabels={$\frac{\pi}{4}$,$\frac{\pi}{2}$}, ytick={0.5,1}, yticklabels={$\frac{1}{2}$,$1$}]
  \addplot[fill=otGreen!30, draw=none, domain=0:1.5708, samples=120] {cos(deg(x))^4} \closedcycle;
  \addplot[otNavy!55, line width=1pt, dash pattern=on 4pt off 2.5pt, domain=0:1.5708, samples=120] {sin(deg(x))^4};
  \addplot[otNavy, line width=1.35pt, domain=0:1.5708, samples=120] {cos(deg(x))^4};
  \node[anchor=south west, text=otNavy, inner sep=1.5pt] at (axis cs:0.12,1.0) {$y = \cos^4 x$};
  \node[anchor=south east, text=otNavy!70, inner sep=1.5pt] at (axis cs:1.62,1.0) {$y = \sin^4 x$};
  \node[anchor=center, text=otGreenDark, inner sep=1pt] at (axis cs:0.38,0.3) {$I = \frac{3\pi}{16}$};
\end{axis}
\end{tikzpicture}"""
