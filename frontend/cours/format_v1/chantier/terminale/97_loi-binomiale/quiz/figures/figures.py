# -*- coding: utf-8 -*-
"""Figures du quiz « Schéma de Bernoulli et loi binomiale » (Terminale, notion 97).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait :
les probabilités des branches sont posées au-dessus (branche montante) ou au-dessous (branche descendante).
POINTS : données recontrôlées dans verif_quiz.py.
"""
from math import comb

FIGURES = {}
POINTS = {}


# --------------------------------------------------------------- arbres pondérés : outil commun outils/quiz_arbres.py
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "outils"))
from quiz_arbres import arbre  # noqa: E402


S, NS = "S", r"\overline{S}"


def bernoulli(n, p, q):
    if n == 0:
        return []
    return [(S, p, bernoulli(n - 1, p, q)), (NS, q, bernoulli(n - 1, p, q))]


# --------------------------------------------------------------- a3 : arbre de B(3 ; 0,4), chemins à 2 succès
deux = lambda ch: ch.count(S) == 2
code, feuilles = arbre(bernoulli(3, "0{,}4", "0{,}6"), dx=1.75, dy=0.5, vert=deux,
                       feuille=lambda ch: r"$0{,}096$" if deux(ch) else "")
FIGURES["a3_corrige"] = code
POINTS["a3"] = [ch for ch in feuilles if deux(ch)]


# --------------------------------------------------------------- b3 : diagramme en bâtons de B(10 ; 0,3)
def barres(n, p, verts=(), legende=True):
    P = [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    corps = []
    for k, v in enumerate(P):
        coul = "fill=otGreen!55, draw=otGreenDark" if k in verts else "fill=otNavy!55, draw=otNavy"
        corps.append(rf"  \fill[{coul.split(',')[0]}] (axis cs:{k - 0.32},0) rectangle (axis cs:{k + 0.32},{v:.5f});")
        corps.append(rf"  \draw[{coul.split(', ')[1]}, line width=0.5pt] (axis cs:{k - 0.32},0) rectangle (axis cs:{k + 0.32},{v:.5f});")
    return P, corps


P10, corps = barres(10, 0.3)
POINTS["b3"] = P10
CB = (r"width=6.4cm, height=4.2cm, xmin=-0.8, xmax=10.8, ymin=0, ymax=0.3, xtick={0,1,2,3,4,5,6,7,8,9,10},"
      r" ytick={0.1,0.2}, yticklabels={$0{,}1$,$0{,}2$}, axis lines=left, xlabel={$k$}, ylabel={}, grid=major")
FIGURES["b3_enonce"] = ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, " + CB + "]\n" + "\n".join(corps)
                        + "\n\\end{axis}\n\\end{tikzpicture}")
_, corps_v = barres(10, 0.3, verts=(3,))
FIGURES["b3_corrige"] = ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, " + CB + "]\n" + "\n".join(corps_v) + "\n"
                         + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:5,0.302) {pic en $k = 3 = np$ avec $n = 10$, $p = 0{,}3$};"
                         + "\n\\end{axis}\n\\end{tikzpicture}")

# --------------------------------------------------------------- c2 : deux machines (arbre), p = 0,029
ARBRE_C2 = [("A", "0{,}7", [("D", "0{,}02", []), (r"\overline{D}", "0{,}98", [])]),
            ("B", "0{,}3", [("D", "0{,}05", []), (r"\overline{D}", "0{,}95", [])])]
code, _ = arbre(ARBRE_C2, dx=2.0, dy=0.62, vert=lambda ch: ch[-1] == "D",
                feuille=lambda ch: ({"A": r"$0{,}014$", "B": r"$0{,}015$"}[ch[0]] if ch[-1] == "D" else ""))
FIGURES["c2_corrige"] = code

# --------------------------------------------------------------- épreuve : machines M1 (60 %) et M2 (40 %)
ARBRE_EX = [("M_1", "0{,}6", [("D", "0{,}03", []), (r"\overline{D}", "0{,}97", [])]),
            ("M_2", "0{,}4", [("D", "0{,}08", []), (r"\overline{D}", "0{,}92", [])])]
code, _ = arbre(ARBRE_EX, dx=2.0, dy=0.62)
FIGURES["ex_contexte"] = code
code, _ = arbre(ARBRE_EX, dx=2.0, dy=0.62, vert=lambda ch: ch[-1] == "D",
                feuille=lambda ch: ({"M_1": r"$0{,}018$", "M_2": r"$0{,}032$"}[ch[0]] if ch[-1] == "D" else ""))
FIGURES["x1_corrige"] = code

P20, corps20 = barres(20, 0.05, verts=(0,))
POINTS["x4"] = P20[0]
FIGURES["x4_corrige"] = (r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=4.2cm, xmin=-0.8, xmax=8.8, ymin=0, ymax=0.42, xtick={0,1,2,3,4,5,6,7,8},
  ytick={0.1,0.2,0.3,0.4}, yticklabels={$0{,}1$,$0{,}2$,$0{,}3$,$0{,}4$}, axis lines=left, xlabel={$k$}, ylabel={}, grid=major]
""" + "\n".join(c for c in corps20 if float(c.split("axis cs:")[1].split(",")[0]) < 8.5) + "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:4,0.425) {$P(X = 0) = 0{,}95^{20} \approx 0{,}358$};"
    + "\n\\end{axis}\n\\end{tikzpicture}")
