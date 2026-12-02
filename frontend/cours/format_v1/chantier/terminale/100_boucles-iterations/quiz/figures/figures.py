# -*- coding: utf-8 -*-
"""Figures du quiz « Algorithmes du programme de Terminale » (notion 100).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles et outils communs : ceux des figures du cours (../../figures/figures.py : courbe, tangentes,
intervalles de dichotomie, rectangles). Toutes les valeurs sont calculées ici ; verif_quiz.py les recoupe
avec l'exécution des programmes des énoncés. Énoncés sans réponse ; corrigés en vert ; aucun texte sur un trait.
"""
import importlib.util
import math
from math import comb
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig100_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  caseB/.style={draw=otMuted,fill=white,line width=0.6pt},
  caseO/.style={draw=otMuted,fill=otRule!45,line width=0.6pt},
  caseV/.style={draw=otGreenDark,fill=otGreen!18,line width=0.9pt},
  nombre/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  nombreV/.style={font=\otMedium\fontsize{9.5}{11}\selectfont,text=otGreenDark,inner sep=1pt},
  lib/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
}
"""
FIGURES = {}
POINTS = {}


def nombre(v):
    """Écriture française : 5,9375 ; 2 (sans zéros inutiles)."""
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


# --------------------------------------------------------------- a3 : tableau d'exécution de seuil(5.9)
u, n, lignes = 2, 0, []
while True:
    lignes.append((n, u, u <= 5.9))
    if not u <= 5.9:
        break
    u = 0.5 * u + 3
    n = n + 1
POINTS["a3"] = lignes


def tableau(lignes, test):
    larg = [1.5, 2.4, 3.6]
    xs = [0, larg[0], larg[0] + larg[1], sum(larg)]
    T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    for k, t in enumerate([r"$n$", r"$u$", test]):
        T.append(rf"\draw[caseO] ({xs[k]},0) rectangle ({xs[k + 1]},0.7);")
        T.append(rf"\node[legendeN] at ({(xs[k] + xs[k + 1]) / 2},0.35) {{{t}}};")
    y = 0
    for n, v, vrai in lignes:
        y -= 0.62
        st, tx = ("caseB", "nombre") if vrai else ("caseV", "nombreV")
        txt = [f"${n}$", "$" + nombre(v) + "$", "vrai : on continue" if vrai else "faux : arrêt"]
        for k in range(3):
            T.append(rf"\draw[{st}] ({xs[k]},{y}) rectangle ({xs[k + 1]},{y + 0.62});")
            T.append(rf"\node[{tx}] at ({(xs[k] + xs[k + 1]) / 2},{y + 0.31}) {{{txt[k]}}};")
    T.append(rf"\node[legendeV,anchor=north west] at (0,{y - 0.12}) {{la fonction renvoie n = {lignes[-1][0]}}};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


FIGURES["a3_corrige"] = tableau(lignes, r"test u \textless= 5.9")

# --------------------------------------------------------------- b3 : Newton pour x² − 3, x0 = 3
f3, fp3 = (lambda x: x * x - 3), (lambda x: 2 * x)
x0 = 3
x1 = x0 - f3(x0) / fp3(x0)
x2 = x1 - f3(x1) / fp3(x1)
POINTS["b3"] = (x0, x1, x2)
FIGURES["b3_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=7cm, height=5.6cm, xmin=1.3, xmax=3.35, ymin=-1.4, ymax=7.2,
  xtick={1.5,2,2.5,3}, xticklabels={$1{,}5$,$2$,$2{,}5$,$3$}, ytick={0,2,4,6}, xlabel={$x$}, ylabel={$y$}]
  \draw[otMuted,line width=0.7pt] (axis cs:1.3,0) -- (axis cs:3.35,0);
  \addplot[courbe, domain=1.3:3.2, samples=160] {x^2-3};
  \addplot[tangente, domain=2:3.18] {6*x-12};
  \addplot[tangenteV, domain=1.75:2.4] {4*x-7};
  \draw[guide] (axis cs:3,0) -- (axis cs:3,6);
  \draw[guide] (axis cs:2,0) -- (axis cs:2,1);
  \fill[otNavy] (axis cs:3,6) circle (2.2pt);
  \fill[otNavy] (axis cs:2,1) circle (2.2pt);
  \fill[otOrange!85!black] (axis cs:2,0) circle (2.2pt);
  \fill[otGreenDark] (axis cs:1.75,0) circle (2.4pt);
  \node[legende,anchor=north] at (axis cs:3,-0.25) {$x_0 = 3$};
  \node[legendeO,anchor=north] at (axis cs:2.08,-0.25) {$x_1 = 2$};
  \node[legendeV,anchor=south east] at (axis cs:1.71,0.2) {$x_2 = 1{,}75$};
  \node[text=otNavy,anchor=west] at (axis cs:1.36,6.55) {$y = x^2 - 3$};
  \node[legendeO,anchor=west] at (axis cs:1.36,5.6) {tangente en $x_0$};
  \node[legendeV,anchor=west] at (axis cs:1.36,4.85) {tangente en $x_1$};
\end{axis}
\end{tikzpicture}"""


# --------------------------------------------------------------- b4 : rectangles à gauche pour x² + 1 sur [0 ; 2], n = 4
def rect_b4():
    h, L = 0.5, []
    S = 0
    for k in range(4):
        a = k * h
        S += h * (a * a + 1)
        L.append(rf"\draw[rectV] (axis cs:{a},0) rectangle (axis cs:{a + h},{a * a + 1:.5f});")
    POINTS["b4"] = S
    return r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=6.6cm, height=5.4cm, xmin=-0.15, xmax=2.5, ymin=0, ymax=5.6,
  xtick={0,0.5,1,1.5,2}, xticklabels={$0$,$0{,}5$,$1$,$1{,}5$,$2$}, ytick={1,2,3,4,5}, xlabel={$x$}, ylabel={$y$}]
  """ + "\n  ".join(L) + r"""
  \addplot[courbe, domain=0:2.12, samples=120] {x^2+1};
  \node[text=otNavy,anchor=east] at (axis cs:1.7,4.5) {$y = x^2 + 1$};
  \node[legendeV,anchor=west] at (axis cs:2.08,2.5) {$S = 3{,}75$};
\end{axis}
\end{tikzpicture}"""


FIGURES["b4_corrige"] = rect_b4()

# --------------------------------------------------------------- c3 : P(X ≤ k) pour B(8 ; 0,5), seuil 0,9
cumul, s = [], 0
for k in range(9):
    s += comb(8, k) / 256
    cumul.append(s)
k_seuil = next(k for k in range(9) if cumul[k] >= 0.9)
POINTS["c3"] = (cumul, k_seuil)
_barres = " ".join(f"({k},{v:.5f})" for k, v in enumerate(cumul) if k != k_seuil)
FIGURES["c3_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otBarres, width=7.2cm, height=4.6cm, bar width=12pt, ymin=0, ymax=1.18, enlarge x limits=0.06,
  xmin=-0.5, xmax=8.5, xtick={0,1,...,8}, ytick={0.25,0.5,0.75,1},
  yticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}, xlabel={$k$}, ylabel={$P(X \le k)$}, clip=false,
  every axis y label/.style={at={(current axis.north west)},anchor=south,yshift=4pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=3pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted}]
  \addplot[fill=otNavy!35,draw=otNavy,bar shift=0pt] coordinates {""" + _barres + r"""};
  \addplot[fill=otGreen!45,draw=otGreenDark,bar shift=0pt] coordinates {(""" + f"{k_seuil},{cumul[k_seuil]:.5f}" + r""")};
  \draw[seuil] (axis cs:-0.5,0.9) -- (axis cs:8.5,0.9);
  \node[legendeO,anchor=north west] at (axis cs:-0.45,0.87) {seuil $0{,}9$};
  \node[legendeV,anchor=south] at (axis cs:""" + f"{k_seuil}" + r""",1.02) {$k = 6$};
\end{axis}
\end{tikzpicture}"""

# --------------------------------------------------------------- épreuve : g(x) = e^(−x) − x sur [0 ; 1]
g = lambda x: math.exp(-x) - x  # noqa: E731
gp = lambda x: -math.exp(-x) - 1  # noqa: E731
a, b = 0.0, 1.0
while b - a > 1e-12:
    m = (a + b) / 2
    if g(a) * g(m) <= 0:
        b = m
    else:
        a = m
ALPHA = a
POINTS["alpha"] = ALPHA

FIGURES["x3_corrige"] = _c.dicho(g, "exp(-x)-x", 0, 1, 4, ALPHA, -2.75, 1.35, "{-1,0,1}", -1.1, 0.33,
                                 r"$y = g(x)$", ("east", "0.98,1.12"))

nx1 = 0 - g(0) / gp(0)
POINTS["x5"] = nx1
FIGURES["x5_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=6.6cm, height=5.2cm, xmin=-0.12, xmax=1.15, ymin=-0.85, ymax=1.35,
  xtick={0.25,0.5,0.75,1}, xticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}, ytick={-0.5,0.5,1},
  yticklabels={$-0{,}5$,$0{,}5$,$1$}, xlabel={$x$}, ylabel={$y$}]
  \draw[otMuted,line width=0.7pt] (axis cs:-0.12,0) -- (axis cs:1.15,0);
  \addplot[courbe, domain=-0.05:1.08, samples=160] {exp(-x)-x};
  \addplot[tangenteV, domain=0:0.62] {1-2*x};
  \fill[otNavy] (axis cs:0,1) circle (2.2pt);
  \fill[otGreenDark] (axis cs:0.5,0) circle (2.4pt);
  \node[legendeV,anchor=north east] at (axis cs:0.47,-0.06) {$x_1 = 0{,}5$};
  \node[text=otNavy,anchor=west] at (axis cs:0.62,0.25) {$y = g(x)$};
  \node[legendeV,anchor=west] at (axis cs:0.3,0.8) {tangente en $x_0$};
\end{axis}
\end{tikzpicture}"""


def rect_x6(corrige):
    h, L = 0.25, []
    S = 0
    if corrige:
        for k in range(4):
            a = k * h
            S += h * math.exp(-a)
            L.append(rf"\draw[rectV] (axis cs:{a},0) rectangle (axis cs:{a + h},{math.exp(-a):.5f});")
        POINTS["x6"] = S
    else:
        L.append(r"\addplot[fill=otNavy!10, draw=none, domain=0:1, samples=80] {exp(-x)} \closedcycle;")
        for k in range(1, 4):
            L.append(rf"\draw[guide] (axis cs:{k * h},0) -- (axis cs:{k * h},{math.exp(-k * h):.5f});")
    plus = r"""
  \node[legendeV,anchor=west] at (axis cs:1.12,0.2) {$S \approx 0{,}714$};""" if corrige else r"""
  \node[legendeN,anchor=center] at (axis cs:0.375,0.25) {$I$};"""
    return r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=6.6cm, height=4.8cm, xmin=-0.08, xmax=1.42, ymin=0, ymax=1.25,
  xtick={0,0.25,0.5,0.75,1}, xticklabels={$0$,$0{,}25$,$0{,}5$,$0{,}75$,$1$}, ytick={0.5,1},
  yticklabels={$0{,}5$,$1$}, xlabel={$x$}, ylabel={$y$}]
  """ + "\n  ".join(L) + r"""
  \addplot[courbe, domain=0:1.1, samples=120] {exp(-x)};
  \node[text=otNavy,anchor=south west] at (axis cs:0.8,0.62) {$y = e^{-x}$};""" + plus + r"""
\end{axis}
\end{tikzpicture}"""


FIGURES["x6_enonce"] = rect_x6(False)
FIGURES["x6_corrige"] = rect_x6(True)
