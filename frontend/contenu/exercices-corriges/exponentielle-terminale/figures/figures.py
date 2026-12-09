# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur la fonction exponentielle (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/exponentielle-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Toutes les valeurs dessinées sont
calculées ici ; ../verifier.py recontrôle les nombres de l'énoncé, du corrigé
et de ces figures.
"""
from math import exp, sqrt


def dicho(g, a, b, n=80):
    """Zéro de g entre a et b (g(a) et g(b) de signes contraires)."""
    ga = g(a)
    for _ in range(n):
        m = (a + b) / 2
        if (g(m) > 0) == (ga > 0):
            a, ga = m, g(m)
        else:
            b = m
    return (a + b) / 2


# Valeurs utiles (reprises par verifier.py)
E = exp(1)
MIN_F2 = -2 * exp(-0.5)                       # minimum de (2x − 1)eˣ, en x = −1/2
X_EXP_X3 = dicho(lambda x: exp(x) - x ** 3, 3, 5)   # eˣ rattrape x³ vers 4,54


def C(t):
    return 8 * t * exp(-0.5 * t)


ALPHA = dicho(lambda t: C(t) - 3, 0, 2)
BETA = dicho(lambda t: C(t) - 3, 2, 20)
C_MAX = C(2)
C_INF = C(4)
PENTE_I = (8 - 4 * 4) * exp(-2)


# ---------------------------------------------------------------------------
# Exercice 1
# ---------------------------------------------------------------------------
def courbe_exponentielle():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.2cm, height=6.4cm, xmin=-3.2, xmax=2.5, ymin=-0.6, ymax=9.6,
  xtick={-3,-2,-1,1,2}, ytick={1,2,4,6,8}, xlabel={$x$}, ylabel={$y$}]
  \addplot[courbe, domain=-3.2:2.24, samples=120] {exp(x)};
  \draw[guide] (axis cs:1,0) -- (axis cs:1,""" + f"{E:.4f}" + r""") -- (axis cs:0,""" + f"{E:.4f}" + r""");
  \pnt{0}{1}
  \pnt{1}{""" + f"{E:.4f}" + r"""}
  \node[anchor=north west, text=otNavy, inner sep=1.5pt] at (axis cs:0.06,0.95) {$(0\,;1)$};
  \node[anchor=north west, text=otNavy, inner sep=1.5pt] at (axis cs:1.08,2.62) {$(1\,;\mathrm{e})$};
  \node[anchor=east, text=otNavy, inner sep=1.5pt] at (axis cs:1.62,7.6) {$y = \mathrm{e}^{x}$};
  \node[anchor=south, text=otGreenDark, inner sep=1.5pt] at (axis cs:-1.75,1.15) {$\mathrm{e}^{x} > 0$};
\end{axis}
\end{tikzpicture}"""


def equation_changement_variable():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.2cm, height=6cm, xmin=-3.2, xmax=0.95, ymin=-2.6, ymax=3.9,
  xtick={-3,-2,-1}, ytick={-2,-1,1,2,3}, xlabel={$x$}, ylabel={$y$}]
  \draw[asymptote] (axis cs:-3.2,-2) -- (axis cs:0.9,-2);
  \node[anchor=north west, text=otRed!85!black, fill=white, inner sep=1pt] at (axis cs:-1.0,-2.08) {$y = -2$};
  \addplot[courbe, domain=-3.2:0.66, samples=120] {exp(2*x) + exp(x) - 2};
  \pnt[otGreenDark]{0}{0}
  \node[anchor=north west, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:0.05,-0.1) {$x = 0$};
  \node[anchor=east, text=otNavy, inner sep=1.5pt] at (axis cs:0.48,3.2) {$\mathcal{C}_h$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 2
# ---------------------------------------------------------------------------
def figure_f2(corrige):
    x_haut = dicho(lambda x: (2 * x - 1) * exp(x) - 3.3, 0.5, 2)
    t = [r"\begin{tikzpicture}",
         r"\begin{axis}[otWeb, width=7.4cm, height=6cm, xmin=-4.7, xmax=1.7, ymin=-1.8, ymax=3.5,",
         r"  xtick={-4,-3,-2,-1}, ytick={1,2,3}, xlabel={$x$}, ylabel={$y$},",
         r"  xticklabel style={anchor=south, yshift=5.5pt}]"]
    if corrige:
        t.append(r"  \addplot[otOrange, line width=1.1pt, domain=-0.9:1.6] {x - 1};")
        t.append(r"  \node[anchor=north west, text=otOrange!80!black, fill=white, inner sep=1pt] at (axis cs:1.08,-0.08) {$T$};")
        t.append(rf"  \draw[guide] (axis cs:-0.5,0) -- (axis cs:-0.5,{MIN_F2:.4f});")
        t.append(rf"  \pnt[otGreenDark]{{-0.5}}{{{MIN_F2:.4f}}}")
        t.append(r"  \node[anchor=north, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:-0.62,-1.3) {$M$};")
        t.append(r"  \node[anchor=north east, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:-0.56,-0.08) {$-\frac{1}{2}$};")
    t.append(rf"  \addplot[courbe, domain=-4.7:{x_haut:.4f}, samples=140] {{(2*x - 1)*exp(x)}};")
    t.append(r"  \pnt{0}{-1}")
    t.append(r"  \node[anchor=west, text=otNavy, fill=white, inner sep=1pt] at (axis cs:0.12,-1.12) {$A$};")
    t.append(r"  \node[anchor=east, text=otNavy, inner sep=1.5pt] at (axis cs:0.78,2.6) {$\mathcal{C}_f$};")
    t += [r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(t)


def courbe_en_cloche():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.2cm, height=4.6cm, xmin=-2.7, xmax=2.9, ymin=-0.15, ymax=1.35,
  xtick={-2,-1,1,2}, ytick={0.5,1}, yticklabels={$0{,}5$,$1$}, xlabel={$x$}, ylabel={$y$}]
  \addplot[courbe, domain=-2.6:2.6, samples=160] {exp(-x^2)};
  \pnt[otGreenDark]{0}{1}
  \node[anchor=south west, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:0.08,1.04) {$(0\,;1)$};
  \node[anchor=south west, text=otNavy, inner sep=1.5pt] at (axis cs:1.02,0.42) {$\mathcal{C}_g$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 3
# ---------------------------------------------------------------------------
def croissances_comparees():
    x_e = dicho(lambda x: exp(x) - 160, 4, 6)
    y4 = exp(X_EXP_X3)
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.6cm, height=6.2cm, xmin=0, xmax=6.1, ymin=0, ymax=172,
  xtick={1,2,3,4}, ytick={50,100,150}, xlabel={$x$}, ylabel={$y$}]
  \addplot[otOrange, line width=1.35pt, domain=0:5.3, samples=80] {x^2};
  \addplot[courbe2, domain=0:5.3, samples=120] {x^3};
  \addplot[courbe, domain=0:""" + f"{x_e:.4f}" + r""", samples=160] {exp(x)};
  \draw[guide] (axis cs:""" + f"{X_EXP_X3:.4f}" + r""",0) -- (axis cs:""" + f"{X_EXP_X3:.4f}" + r""",""" + f"{y4:.3f}" + r""");
  \pnt{""" + f"{X_EXP_X3:.4f}" + r"""}{""" + f"{y4:.3f}" + r"""}
  \node[anchor=north, text=otNavy, fill=white, inner sep=1pt] at (axis cs:""" + f"{X_EXP_X3:.4f}" + r""",-3) {$4{,}54$};
  \node[anchor=east, text=otNavy, inner sep=1.5pt] at (axis cs:4.45,110) {$\mathrm{e}^{x}$};
  \node[anchor=west, text=otGreenDark, inner sep=1.5pt] at (axis cs:5.45,135) {$x^3$};
  \node[anchor=west, text=otOrange!80!black, inner sep=1.5pt] at (axis cs:5.45,28.1) {$x^2$};
\end{axis}
\end{tikzpicture}"""


def asymptotes_quotient():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.6cm, height=5cm, xmin=-5.4, xmax=5.6, ymin=-0.25, ymax=2.6,
  xtick={-4,-2,2,4}, ytick={1,2}, xlabel={$x$}, ylabel={$y$}]
  \draw[asymptote] (axis cs:-5.4,2) -- (axis cs:5.5,2);
  \draw[asymptote] (axis cs:-5.4,0.3333) -- (axis cs:5.5,0.3333);
  \addplot[courbe, domain=-5.4:5.5, samples=160] {(2*exp(x) + 1)/(exp(x) + 3)};
  \node[anchor=south west, text=otRed!85!black, fill=white, inner sep=1pt] at (axis cs:-5.3,2.06) {$y = 2$};
  \node[anchor=south east, text=otRed!85!black, fill=white, inner sep=1pt] at (axis cs:5.4,0.4) {$y = \frac{1}{3}$};
  \node[anchor=north west, text=otNavy, inner sep=1.5pt] at (axis cs:2.1,1.3) {$\mathcal{C}_k$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 4 : médicament
# ---------------------------------------------------------------------------
AXE_C = r"""\begin{axis}[otWeb, width=7.4cm, height=5.2cm, xmin=0, xmax=13.2, ymin=0, ymax=7.2,
  axis lines=left, xtick={2,4,6,8,10,12}, ytick={1,2,3,4,5,6}, xlabel={$t$ (h)}, ylabel={$C$ (mg/L)},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted},
  every axis y label/.style={at={(current axis.above origin)},anchor=south,font=\normalsize,text=otMuted}]"""


def medicament_situation():
    return r"""
\begin{tikzpicture}
""" + AXE_C + r"""
  \fill[otGreen!16] (axis cs:0,3) rectangle (axis cs:12.6,6.9);
  \draw[seuil] (axis cs:0,3) -- (axis cs:12.6,3);
  \node[anchor=south east, text=otOrange!80!black, inner sep=2pt] at (axis cs:12.5,3.12) {seuil d’efficacité : $3$ mg/L};
  \node[text=otGreenDark, align=center] at (axis cs:6.3,5.3) {zone où le médicament\\est efficace};
\end{axis}
\end{tikzpicture}"""


def medicament_inflexion():
    t0, t1 = 2.5, 5.6
    return r"""
\begin{tikzpicture}
""" + AXE_C + r"""
  \addplot[courbe, domain=0:12.6, samples=200] {8*x*exp(-0.5*x)};
  \draw[otOrange, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:""" + f"{t0},{C_INF + PENTE_I * (t0 - 4):.4f}" + r""") -- (axis cs:""" + f"{t1},{C_INF + PENTE_I * (t1 - 4):.4f}" + r""");
  \draw[guide] (axis cs:2,0) -- (axis cs:2,""" + f"{C_MAX:.4f}" + r""");
  \draw[guide] (axis cs:4,0) -- (axis cs:4,""" + f"{C_INF:.4f}" + r""");
  \pnt[otGreenDark]{2}{""" + f"{C_MAX:.4f}" + r"""}
  \pnt[otOrange]{4}{""" + f"{C_INF:.4f}" + r"""}
  \node[anchor=south, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:2,""" + f"{C_MAX + 0.22:.4f}" + r""") {maximum $\approx 5{,}89$};
  \node[anchor=south west, text=otOrange!80!black, fill=white, inner sep=1pt] at (axis cs:4.2,""" + f"{C_INF + 0.12:.4f}" + r""") {$I$};
  \node[text=otMuted, fill=white, inner sep=1pt] at (axis cs:2.6,1.3) {concave};
  \node[text=otMuted, fill=white, inner sep=1pt] at (axis cs:9.2,2.6) {convexe};
\end{axis}
\end{tikzpicture}"""


def medicament_seuil():
    return r"""
\begin{tikzpicture}
""" + AXE_C + r"""
  \draw[seuil] (axis cs:0,3) -- (axis cs:12.6,3);
  \addplot[courbe, domain=0:12.6, samples=200] {8*x*exp(-0.5*x)};
  \draw[guide] (axis cs:""" + f"{ALPHA:.4f}" + r""",0) -- (axis cs:""" + f"{ALPHA:.4f}" + r""",3);
  \draw[guide] (axis cs:""" + f"{BETA:.4f}" + r""",0) -- (axis cs:""" + f"{BETA:.4f}" + r""",3);
  \sol{""" + f"{ALPHA:.4f}" + r"""}{""" + f"{BETA:.4f}" + r"""}
  \pnt[otGreenDark]{""" + f"{ALPHA:.4f}" + r"""}{3}
  \pnt[otGreenDark]{""" + f"{BETA:.4f}" + r"""}{3}
  \node[anchor=north, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:""" + f"{ALPHA:.4f}" + r""",-0.25) {$\alpha$};
  \node[anchor=north, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:""" + f"{BETA:.4f}" + r""",-0.25) {$\beta$};
  \node[anchor=south west, text=otOrange!80!black, fill=white, inner sep=1pt] at (axis cs:8.4,3.12) {seuil $3$ mg/L};
  \node[anchor=south, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:""" + f"{(ALPHA + BETA) / 2:.4f}" + r""",0.35) {efficace};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Carte d'aperçu (liste des exercices corrigés)
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{13.5}{16}\selectfont] at (0.45,4.75) {Exponentielle : exercices corrigés};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Terminale · spécialité maths};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Équations", "Dérivées, tangente", "Limites", "Étude type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite courbe de l'exponentielle et sa tangente en 0, à droite
    ox, oy, s = 6.25, 1.0, 0.62
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.6mm]}}] ({ox - 2.3 * s:.2f},{oy:.2f}) -- ({ox + 1.9 * s:.2f},{oy:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.6mm]}}] ({ox:.2f},{oy - 0.6:.2f}) -- ({ox:.2f},{oy + 4.4 * s:.2f});")
    t.append(rf"\draw[otGreen, line width=1pt] ({ox - 2.2 * s:.3f},{oy - 1.2 * s:.3f}) -- ({ox + 1.6 * s:.3f},{oy + 2.6 * s:.3f});")
    courbe = " -- ".join(f"({ox + x * s:.3f},{oy + exp(x) * s:.3f})" for x in [i / 20 - 2.2 for i in range(0, 77)])
    t.append(rf"\draw[otNavy, line width=1.3pt] {courbe};")
    t.append(rf"\fill[otNavy] ({ox:.3f},{oy + s:.3f}) circle (0.07);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "courbe-fonction-exponentielle-strictement-croissante-positive": courbe_exponentielle(),
    "equation-exponentielle-changement-de-variable-solution-zero": equation_changement_variable(),
    "courbe-fonction-2x-moins-1-fois-exponentielle": figure_f2(False),
    "tangente-et-minimum-fonction-produit-exponentielle": figure_f2(True),
    "courbe-en-cloche-exponentielle-de-moins-x-carre": courbe_en_cloche(),
    "croissances-comparees-exponentielle-et-puissances-de-x": croissances_comparees(),
    "asymptotes-horizontales-quotient-exponentielles": asymptotes_quotient(),
    "concentration-medicament-dans-le-sang-situation": medicament_situation(),
    "concentration-medicament-maximum-et-point-d-inflexion": medicament_inflexion(),
    "concentration-medicament-seuil-d-efficacite-3-mg-par-litre": medicament_seuil(),
    "carte-exercices-exponentielle-terminale": carte(),
}
