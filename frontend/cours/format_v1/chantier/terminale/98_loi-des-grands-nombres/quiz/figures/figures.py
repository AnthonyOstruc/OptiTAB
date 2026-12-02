# -*- coding: utf-8 -*-
"""Figures du quiz « Concentration, loi des grands nombres » (Terminale, notion 98).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait.
Simulation à graine fixe (figure identique à chaque compilation) ; POINTS recontrôlés dans verif_quiz.py.
"""
import math
import random

FIGURES = {}
POINTS = {}

# --------------------------------------------------------------- b5 : trois suites de fréquences de « pile » et la bande garantie
N = 500
ALPHA = 0.05
rng = random.Random(2026)
traj = []
for _ in range(3):
    s, pts = 0, []
    for n in range(1, N + 1):
        s += 1 if rng.random() < 0.5 else 0
        pts.append((n, s / n))
    traj.append(pts)
POINTS["b5"] = {"traj": traj, "alpha": ALPHA}
demi = lambda n: math.sqrt(0.25 / (ALPHA * n))      # P(|F_n - 0,5| >= demi(n)) <= alpha
haut = " -- ".join(f"(axis cs:{n},{min(0.5 + demi(n), 1.0):.4f})" for n in range(5, N + 1, 5))
bas = " -- ".join(f"(axis cs:{n},{max(0.5 - demi(n), 0.0):.4f})" for n in range(N, 4, -5))
courbes = []
for k, pts in enumerate(traj):
    coul = ("otNavy", "otOrange", "otNavy!55")[k]
    courbes.append(rf"  \draw[{coul}, line width=0.8pt] " + " -- ".join(f"(axis cs:{n},{f:.4f})" for n, f in pts[::2]) + ";")
FIGURES["b5_corrige"] = (r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.4cm, xmin=0, xmax=520, ymin=0, ymax=1.05, xtick={100,200,300,400,500},
  ytick={0.5,1}, yticklabels={$0{,}5$,$1$}, xlabel={$n$}, ylabel={}, axis lines=left]
  \fill[otGreen!22] """ + haut + " -- " + bas + r""" -- cycle;
""" + "\n".join(courbes) + r"""
  \draw[otGreenDark, line width=0.8pt, dash pattern=on 4pt off 2pt] (axis cs:0,0.5) -- (axis cs:500,0.5);
  \node[note,text=otGreenDark,anchor=south] at (axis cs:260,1.08) {bande garantie (risque $0{,}05$) : elle se resserre};
\end{axis}
\end{tikzpicture}""")
