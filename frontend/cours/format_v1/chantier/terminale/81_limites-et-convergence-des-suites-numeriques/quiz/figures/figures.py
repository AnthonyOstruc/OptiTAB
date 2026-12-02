# -*- coding: utf-8 -*-
"""Figures du quiz « Suites : récurrence, limites et convergence » (Terminale, notion 81).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]

Règles : figure d'énoncé sans la réponse ; figure de correction complétée en vert ;
nuages « choix » (q02_*, q11_*) au même cadrage ; noms neutres (q02_a…) pour que
l'adresse de l'image ne trahisse pas la réponse. Les points sont CALCULÉS ici
(TERMES) : verif_quiz.py les recontrôle.
"""
import math

TERMES = {}   # nom de figure -> liste [(n, u_n)] des points dessinés


def termes(nom, f, n_max, n_min=0):
    pts = [(n, f(n)) for n in range(n_min, n_max + 1)]
    TERMES[nom] = pts
    return pts


def nuage(pts, couleur="otNavy", taille="1.9pt"):
    coords = " ".join(f"({n},{u:.5f})" for n, u in pts)
    return rf"  \addplot[only marks, mark=*, mark size={taille}, {couleur}] coordinates {{{coords}}};"


def repere(cadre, corps):
    return (r"""
\begin{tikzpicture}
\begin{axis}[otWeb, xlabel={$n$}, ylabel={$u_n$}, """ + cadre + r"""]
""" + corps + r"""
\end{axis}
\end{tikzpicture}""")


# q02 : quatre suites, même repère (une seule converge vers 2)
CADRE_Q02 = r"width=4.2cm, height=3.4cm, xmin=-0.6, xmax=10.8, ymin=-0.3, ymax=4.1, xtick={2,4,6,8,10}, ytick={1,2,3,4}"
# q11 : quatre suites géométriques (q^n), même repère
CADRE_Q11 = r"width=4.2cm, height=3.6cm, xmin=-0.6, xmax=8.8, ymin=-4.6, ymax=4.6, xtick={2,4,6,8}, xticklabels={}, ytick={-4,-2,2,4}"

Q02 = {
    "q02_a": lambda n: 2 - 1.5 / (n + 1),          # converge vers 2 (bonne)
    "q02_b": lambda n: 0.35 * n,                     # tend vers +oo
    "q02_c": lambda n: 2 + 0.8 * (-1) ** n,          # alterne 2,8 / 1,2 : pas de limite
    "q02_d": lambda n: 3 - 2 / (n + 1),              # converge vers 3
}
Q11 = {
    "q11_a": 1.2,
    "q11_b": 0.7,
    "q11_c": -0.7,
    "q11_d": -1.2,
}

FIGURES = {}
for _nom, _f in Q02.items():
    FIGURES[_nom] = repere(CADRE_Q02, nuage(termes(_nom, _f, 10)))
for _nom, _q in Q11.items():
    FIGURES[_nom] = repere(CADRE_Q11, nuage(termes(_nom, lambda n, q=_q: q ** n, 8)))

# --------------------------------------------------------------- q01 : n^2 dépasse tout seuil A
FIGURES["q01_corrige"] = repere(
    r"width=6.4cm, height=4.4cm, xmin=-0.5, xmax=7.6, ymin=-3, ymax=52, xtick={1,2,3,4,5,6,7}, ytick={10,20,30,40,50}",
    r"  \draw[seuil] (axis cs:0,30) -- (axis cs:7.4,30);" + "\n"
    + nuage(termes("q01_corrige", lambda n: n * n, 7), "otGreenDark") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:0.15,31) {$A$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:0.4,44) {au-dessus de $A$ dès $n=6$};"
)

# --------------------------------------------------------------- q02 : la bonne suite, en vert
FIGURES["q02_corrige"] = repere(
    r"width=6.4cm, height=4.2cm, xmin=-0.6, xmax=10.8, ymin=-0.3, ymax=3.2, xtick={2,4,6,8,10}, ytick={1,2,3}",
    r"  \draw[seuil] (axis cs:0,2) -- (axis cs:10.6,2);" + "\n"
    + nuage(termes("q02_corrige", Q02["q02_a"], 10), "otGreenDark") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south east] at (axis cs:10.6,2.08) {$y=2$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.6,0.55) {$u_n$ se rapproche de $2$};"
)

# --------------------------------------------------------------- q04 : 0,9^n -> 0
FIGURES["q04_corrige"] = repere(
    r"width=6.4cm, height=4.2cm, xmin=-0.8, xmax=31, ymin=-0.12, ymax=1.18, xtick={5,10,15,20,25,30}, ytick={0.5,1}",
    nuage(termes("q04_corrige", lambda n: 0.9 ** n, 30), "otGreenDark", "1.5pt") + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:9,0.72) {$0{,}9^n$ se rapproche de $0$};"
)

# --------------------------------------------------------------- q07 : gendarmes -1/n <= cos n / n <= 1/n
FIGURES["q07_corrige"] = repere(
    r"width=6.4cm, height=4.4cm, xmin=-0.3, xmax=20.8, ymin=-1.15, ymax=1.15, xtick={5,10,15,20}, xticklabels={}, ytick={-1,-0.5,0.5,1}",
    r"  \addplot[otOrange, line width=1.05pt, domain=0.87:20.5, samples=120] {1/x};" + "\n"
    + r"  \addplot[otOrange, line width=1.05pt, domain=0.87:20.5, samples=120] {-1/x};" + "\n"
    + nuage(termes("q07_corrige", lambda n: math.cos(n) / n, 20, 1), "otGreenDark", "1.6pt") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:3.2,0.33) {$\frac{1}{n}$};" + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=north west] at (axis cs:3.2,-0.33) {$-\frac{1}{n}$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:9,0.62) {coincée, elle tend vers $0$};"
)

# --------------------------------------------------------------- q10 : u_n = 6 - 0,5^n -> 6
FIGURES["q10_corrige"] = repere(
    r"width=6.4cm, height=4.2cm, xmin=-0.6, xmax=10.8, ymin=-0.4, ymax=7.2, xtick={2,4,6,8,10}, ytick={1,2,3,4,5,6,7}",
    r"  \draw[seuil] (axis cs:0,6) -- (axis cs:10.6,6);" + "\n"
    + nuage(termes("q10_corrige", lambda n: 6 - 0.5 ** n, 10), "otGreenDark") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:0.3,6.15) {$\ell = 6$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:1.2,3.3) {$u_n = 6 - 0{,}5^n$};"
)

# --------------------------------------------------------------- q13 : escalier de u_{n+1} = sqrt(u_n + 6)
U13 = [0.0]
for _ in range(4):
    U13.append(math.sqrt(U13[-1] + 6))
TERMES["q13"] = list(enumerate(U13))


def escalier(couleur):
    chemin = [f"(axis cs:{U13[0]:.5f},0)"]
    for a, b in zip(U13, U13[1:]):
        chemin.append(f"(axis cs:{a:.5f},{b:.5f})")
        chemin.append(f"(axis cs:{b:.5f},{b:.5f})")
    return rf"  \draw[{couleur}, line width=0.9pt] " + " -- ".join(chemin) + ";"


CADRE_Q13 = (r"width=6.4cm, height=5.2cm, xmin=-0.4, xmax=4.4, ymin=-0.4, ymax=4.2, xtick={1,2,3,4}, ytick={1,2,3,4},"
             r" xlabel={$x$}, ylabel={$y$}")
BASE_Q13 = (r"  \addplot[otMuted, line width=0.9pt, domain=-0.2:4.2] {x};" + "\n"
            + r"  \addplot[courbe, domain=-0.3:4.3] {sqrt(x+6)};" + "\n"
            + r"  \node[etiq,text=otNavy,anchor=south west] at (axis cs:0.45,3.35) {$y=\sqrt{x+6}$};" + "\n"
            + r"  \node[etiq,text=otMuted,anchor=north west] at (axis cs:1.2,0.55) {$y=x$};")
LABELS_Q13 = (r"  \node[etiq,text=otOrange!80!black,anchor=north west] at (axis cs:0.06,-0.05) {$u_0$};" + "\n"
              + rf"  \node[etiq,text=otOrange!80!black,anchor=north] at (axis cs:{U13[1]:.5f},-0.05) {{$u_1$}};")
FIGURES["q13_enonce"] = (r"""
\begin{tikzpicture}
\begin{axis}[otWeb, """ + CADRE_Q13 + r"""]
""" + BASE_Q13 + "\n" + escalier("otOrange") + "\n" + LABELS_Q13 + r"""
\end{axis}
\end{tikzpicture}""")
FIGURES["q13_corrige"] = (r"""
\begin{tikzpicture}
\begin{axis}[otWeb, """ + CADRE_Q13 + r"""]
""" + BASE_Q13 + "\n" + escalier("otOrange!70") + "\n" + LABELS_Q13 + "\n"
    + r"  \guides{3}{3}" + "\n"
    + r"  \pnt[otGreenDark]{3}{3}" + "\n"
    + r"  \node[etiq,text=otGreenDark,anchor=north west] at (axis cs:3.1,2.85) {$(\ell\,;\ell)=(3\,;3)$};" + r"""
\end{axis}
\end{tikzpicture}""")

# --------------------------------------------------------------- q16 : u_n = 10 - 10 * 0,8^n -> 10
FIGURES["q16_corrige"] = repere(
    r"width=6.4cm, height=4.2cm, xmin=-0.6, xmax=16.8, ymin=-0.8, ymax=11.8, xtick={2,4,6,8,10,12,14,16}, ytick={2,4,6,8,10}",
    r"  \draw[seuil] (axis cs:0,10) -- (axis cs:16.6,10);" + "\n"
    + nuage(termes("q16_corrige", lambda n: 10 - 10 * 0.8 ** n, 16), "otGreenDark", "1.7pt") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=south west] at (axis cs:0.3,10.15) {$y=10$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:8.5,3.0) {$u_n = 10 - 10\times 0{,}8^n$};"
)

# --------------------------------------------------------------- q17 : décroissante, minorée par 0, limite 1
FIGURES["q17_corrige"] = repere(
    r"width=6.4cm, height=4.2cm, xmin=-0.6, xmax=12.8, ymin=-0.2, ymax=2.3, xtick={2,4,6,8,10,12}, ytick={0.5,1,1.5,2}",
    r"  \draw[seuil] (axis cs:0,1) -- (axis cs:12.6,1);" + "\n"
    + nuage(termes("q17_corrige", lambda n: 1 + 1 / (n + 1), 12), "otGreenDark") + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=north east] at (axis cs:12.6,0.9) {limite $1$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.5,1.85) {$u_n = 1 + \frac{1}{n+1}$ : minorée par $0$};"
)

# =============================================================== exercice complet (quiz 4)
# contexte : schéma du modèle (aucune réponse) ; x7 : seuil u_n > 2 900 atteint au rang 18
FIGURES["ex_contexte"] = r"""
\begin{tikzpicture}[boite/.style={draw=otNavy, line width=0.9pt, rounded corners=3pt, inner sep=6pt, text=otInk},
  fl/.style={-{Stealth[length=2.4mm]}, otNavy, line width=0.9pt}]
\node[boite] (a) at (0,0) {$u_n$ abonnés};
\node[boite] (b) at (4.1,0) {$0{,}85\,u_n$};
\node[boite] (c) at (7.4,0) {$u_{n+1}$};
\draw[fl] (a) -- node[above=2pt, font=\small, text=otOrange!80!black] {on garde $85\,\%$} (b);
\draw[fl] (b) -- node[above=2pt, font=\small, text=otOrange!80!black] {$+\,450$} (c);
\node[font=\small, text=otMuted] at (3.7,-0.95) {chaque mois, avec $u_0 = 1\,200$};
\end{tikzpicture}"""

FIGURES["x7_corrige"] = repere(
    r"width=6.6cm, height=4.4cm, xmin=-0.8, xmax=25.5, ymin=900, ymax=3250, xtick={5,10,15,20,25}, ytick={1500,2000,2500,3000}, xticklabel style={yshift=-1pt}",
    r"  \draw[seuil] (axis cs:0,2900) -- (axis cs:25,2900);" + "\n"
    + nuage(termes("x7_corrige", lambda n: 3000 - 1800 * 0.85 ** n, 24), "otGreenDark", "1.5pt") + "\n"
    + rf"  \draw[otGreenDark, line width=0.9pt] (axis cs:18,{3000 - 1800 * 0.85 ** 18:.3f}) circle (4pt);" + "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=north east] at (axis cs:25,2870) {$2\,900$};" + "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:7,1700) {au-dessus de $2\,900$ dès $n = 18$};"
)
