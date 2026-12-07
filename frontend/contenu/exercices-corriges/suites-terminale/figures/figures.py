# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les suites (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/suites-terminale --planche --jobs 1

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Toutes les valeurs dessinées sont
calculées ici ; ../verifier.py recontrôle les nombres de l'énoncé et du corrigé.
"""
from math import cos, sqrt


def pts(liste):
    return " ".join(f"({x:.4f},{y:.4f})" for x, y in liste)


# ---------------------------------------------------------------------------
# Exercice 1 : somme des impairs (carrés de points)
# ---------------------------------------------------------------------------
PAS = 0.34
COUL = ["otNavy", "otGreen"]


def carre_points(n, x0, y0, couleur_couche=None):
    """Carré n × n de points ; la couche j (max(i, k) = j) alterne bleu / vert."""
    t = []
    for i in range(n):
        for k in range(n):
            j = max(i, k)
            c = couleur_couche(j) if couleur_couche else COUL[j % 2]
            t.append(rf"\fill[{c}] ({x0 + i * PAS:.3f},{y0 + k * PAS:.3f}) circle (0.095);")
    return t


def somme_impairs_carres():
    t = [r"\begin{tikzpicture}"]
    centres = [0.0, 1.75, 4.05, 6.95]
    sommes = ["1", "1 + 3", "1 + 3 + 5", "1 + 3 + 5 + 7"]
    for n, (c, s) in enumerate(zip(centres, sommes), start=1):
        x0 = c - (n - 1) * PAS / 2
        t += carre_points(n, x0, 0)
        t.append(rf"\node[anchor=north, inner sep=1pt] at ({c:.3f},-0.32) {{${s}$}};")
        t.append(rf"\node[anchor=north, inner sep=1pt, text=otMuted, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at ({c:.3f},-0.92) {{$n = {n}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def heredite_somme_impairs():
    n = 4
    p = 0.42
    t = [r"\begin{tikzpicture}"]
    for i in range(n + 1):
        for k in range(n + 1):
            vert = i == n or k == n
            t.append(rf"\fill[{'otGreen' if vert else 'otNavy'}] ({i * p:.3f},{k * p:.3f}) circle (0.11);")
    # accolades sous et à gauche du carré bleu n × n
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] (-0.12,-0.25) -- ({(n - 1) * p + 0.12:.3f},-0.25) node[midway, below=5pt, text=otNavy] {{$n$ points}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=4pt}}] (-0.25,-0.12) -- (-0.25,{(n - 1) * p + 0.12:.3f}) node[midway, left=5pt, text=otNavy] {{$n$}};")
    # légende du L vert
    xl = n * p + 0.55
    t.append(rf"\draw[otGreenDark, line width=0.7pt, -{{Stealth[length=2mm]}}] ({xl + 0.1:.3f},{n * p * 0.55:.3f}) -- ({n * p + 0.2:.3f},{n * p * 0.55:.3f});")
    t.append(rf"\node[anchor=west, text=otGreenDark, align=left] at ({xl + 0.12:.3f},{n * p * 0.55:.3f}) {{$2n + 1$ points\\en plus}};")
    t.append(rf"\node[anchor=west, text=otNavy, align=left] at ({xl + 0.12:.3f},{n * p * 0.55 - 1.05:.3f}) {{carré bleu :\\$n^2$ points}};")
    t.append(rf"\node[anchor=south, text=otInk] at ({n * p / 2:.3f},{n * p + 0.3:.3f}) {{$n^2 + (2n + 1) = (n + 1)^2$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : inégalité de Bernoulli
# ---------------------------------------------------------------------------
def bernoulli_nuages():
    geo = pts((n, 1.5 ** n) for n in range(8))
    aff = pts((n, 1 + 0.5 * n) for n in range(8))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.6cm, xmin=-0.4, xmax=7.6, ymin=0, ymax=18.5,
  xtick={1,...,7}, ytick={5,10,15}, xlabel={$n$}, ylabel={}]
  \addplot[only marks, mark=*, mark size=2.2pt, otNavy] coordinates {""" + geo + r"""};
  \addplot[only marks, mark=*, mark size=2.2pt, otGreenDark] coordinates {""" + aff + r"""};
  \node[anchor=east, text=otNavy, fill=white, inner sep=1.5pt] at (axis cs:6.75,16.4) {$(1{,}5)^n$};
  \node[anchor=west, text=otGreenDark] at (axis cs:7.3,4.5) {$1 + 0{,}5n$};
\end{axis}
\end{tikzpicture}"""


def comparaison_limite_infinie():
    geo = pts((n, 1.2 ** n) for n in range(15))
    aff = pts((n, 1 + 0.2 * n) for n in range(15))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.4cm, height=4.8cm, xmin=-0.5, xmax=14.6, ymin=0, ymax=13.5,
  xtick={2,4,...,14}, ytick={2,4,...,12}, xlabel={$n$}, ylabel={}]
  \draw[seuil] (axis cs:0,3) -- (axis cs:14.3,3);
  \node[anchor=east, text=otOrange!80!black] at (axis cs:-0.15,3) {$A$};
  \draw[guide] (axis cs:10,0) -- (axis cs:10,6.19);
  \addplot[only marks, mark=*, mark size=2pt, otNavy] coordinates {""" + geo + r"""};
  \addplot[only marks, mark=*, mark size=2pt, otGreenDark] coordinates {""" + aff + r"""};
  \node[anchor=east, text=otNavy, fill=white, inner sep=1.5pt] at (axis cs:13.6,12.3) {$1{,}2^n$};
  \node[anchor=west, text=otGreenDark, fill=white, inner sep=1.5pt] at (axis cs:14.2,4.1) {$1 + 0{,}2n$};
  \node[anchor=north west, text=otInk, align=left, fill=white, inner sep=2pt] at (axis cs:0.7,13.2) {pour $n \geqslant 10$ :\\$1 + 0{,}2n \geqslant A$,\\donc $1{,}2^n \geqslant A$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercices 3 et 8 : suites u(n+1) = f(u(n)), toiles d'araignée (escaliers)
# ---------------------------------------------------------------------------
def escalier(f, u0, etapes):
    """Chemin vertical puis horizontal : (u0, 0) → (u0, f(u0)) → (u1, u1) → …"""
    chemin = [(u0, 0)]
    u = u0
    for _ in range(etapes):
        v = f(u)
        chemin += [(u, v), (v, v)]
        u = v
    return chemin


def racine(x):
    return sqrt(x + 6)


def figure_racine(corrige):
    u = [1.0]
    for _ in range(4):
        u.append(racine(u[-1]))
    t = [r"\begin{tikzpicture}",
         r"\begin{axis}[otWeb, width=7cm, height=7cm, xmin=0, xmax=3.75, ymin=0, ymax=3.75,",
         r"  xtick={1,2,3}, ytick={1,2,3}, xlabel={$x$}, ylabel={$y$}, axis equal image]",
         r"  \addplot[pale, domain=0:3.6] {x};",
         r"  \addplot[courbe, domain=0:3.6] {sqrt(x+6)};",
         r"  \node[anchor=south east, text=otNavy] at (axis cs:0.55,2.62) {$\mathcal{C}_f$};",
         r"  \node[anchor=north west, text=otNavy!60!otMuted] at (axis cs:3.0,2.55) {$y = x$};"]
    if corrige:
        ch = escalier(racine, 1.0, 4)
        t.append(r"  \addplot[otGreenDark, line width=1.1pt, -{Stealth[length=2mm]}] coordinates {" + pts(ch) + "};")
        for k in (1, 2):
            t.append(rf"  \draw[guide] (axis cs:{u[k]:.4f},0) -- (axis cs:{u[k]:.4f},{u[k]:.4f});")
        t.append(r"  \pnt[otRed]{3}{3}")
        t.append(r"  \node[anchor=south east, text=otRed!85!black] at (axis cs:2.95,3.08) {$(3\,;3)$};")
        for k, ancre in ((0, "north"), (1, "north"), (2, "north")):
            t.append(rf"  \node[anchor={ancre}, text=otGreenDark, inner sep=1.5pt] at (axis cs:{u[k]:.4f},-0.36) {{$u_{k}$}};")
    else:
        t.append(r"  \pnt[otGreenDark]{1}{0}")
        t.append(r"  \node[anchor=north, text=otGreenDark, inner sep=1.5pt] at (axis cs:1,-0.36) {$u_0$};")
    t += [r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(t)


def homographique(x):
    return x / (1 + x)


def figure_homographique(corrige):
    t = [r"\begin{tikzpicture}",
         r"\begin{axis}[otWeb, width=6.4cm, height=6.4cm, xmin=0, xmax=1.22, ymin=0, ymax=1.22,",
         r"  xtick={0.5,1}, ytick={0.5,1}, xlabel={$x$}, ylabel={$y$}, axis equal image,",
         r"  xticklabels={$\tfrac{1}{2}$,$1$}, yticklabels={$\tfrac{1}{2}$,$1$}]",
         r"  \addplot[pale, domain=0:1.15] {x};",
         r"  \addplot[courbe, domain=0:1.15] {x/(1+x)};",
         r"  \node[anchor=north west, text=otNavy] at (axis cs:0.86,0.43) {$\mathcal{C}_f$};",
         r"  \node[anchor=south east, text=otNavy!60!otMuted] at (axis cs:1.02,1.04) {$y = x$};"]
    if corrige:
        ch = escalier(homographique, 1.0, 4)
        t.append(r"  \addplot[otGreenDark, line width=1.1pt, -{Stealth[length=2mm]}] coordinates {" + pts(ch) + "};")
        u = [1.0, 0.5, 1 / 3]
        for k in (1, 2):
            t.append(rf"  \draw[guide] (axis cs:{u[k]:.4f},0) -- (axis cs:{u[k]:.4f},{u[k]:.4f});")
        for k in range(3):
            t.append(rf"  \node[anchor=north, text=otGreenDark, inner sep=1.5pt] at (axis cs:{u[k]:.4f},-0.2) {{$u_{k}$}};")
    else:
        t.append(r"  \pnt[otGreenDark]{1}{0}")
        t.append(r"  \node[anchor=north, text=otGreenDark, inner sep=1.5pt] at (axis cs:1,-0.2) {$u_0$};")
    t += [r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : v(n) = √(n² + n) − n → 1/2
# ---------------------------------------------------------------------------
def limite_racine_conjuguee():
    v = pts((n, sqrt(n * n + n) - n) for n in range(1, 21))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.4cm, height=4.4cm, xmin=0, xmax=21, ymin=0, ymax=0.62,
  xtick={5,10,15,20}, ytick={0.1,0.2,0.3,0.4,0.5},
  xlabel={$n$}, ylabel={}]
  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,0.5) -- (axis cs:20.8,0.5);
  \addplot[only marks, mark=*, mark size=2pt, otNavy] coordinates {""" + v + r"""};
  \node[anchor=south west, text=otNavy] at (axis cs:1.2,0.645) {$v_n = \sqrt{n^2 + n} - n$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 5 : gendarmes
# ---------------------------------------------------------------------------
def gendarmes():
    u = pts((n, 2 + cos(n) / n) for n in range(1, 26))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.6cm, height=4.8cm, xmin=0, xmax=26, ymin=0.8, ymax=3.15,
  axis lines=left, xtick={1,5,10,15,20,25}, ytick={1,2,3}, xlabel={$n$}, ylabel={},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted}]
  \addplot[courbe2, domain=1:25.5, samples=120] {2+1/x};
  \addplot[courbe2, domain=1:25.5, samples=120] {2-1/x};
  \draw[asymptote] (axis cs:0,2) -- (axis cs:25.6,2);
  \addplot[only marks, mark=*, mark size=1.9pt, otNavy] coordinates {""" + u + r"""};
  \node[anchor=south west, text=otGreenDark] at (axis cs:5.2,2.24) {$2 + \frac{1}{n}$};
  \node[anchor=north west, text=otGreenDark] at (axis cs:5.2,1.76) {$2 - \frac{1}{n}$};
  \node[anchor=south, text=otRed!85!black] at (axis cs:22.6,2.1) {limite $2$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 6 : balle qui rebondit
# ---------------------------------------------------------------------------
ECH = 0.58         # cm par mètre (hauteurs)
LARG = 0.55        # demi-largeur d'un arc = LARG × √(hauteur en cm)


def balle_rebonds():
    hs = [5 * 0.8 ** k for k in range(5)]          # h0 … h4 en mètres
    t = [r"\begin{tikzpicture}"]
    x = 0.0
    # chute depuis h0 : demi-parabole
    H = hs[0] * ECH
    w = LARG * sqrt(H)
    t.append(rf"\draw[otNavy, line width=1.1pt, domain=0:{w:.4f}, samples=40] plot ({{\x}},{{{H:.4f}*(1-(\x/{w:.4f})^2)}});")
    t.append(rf"\fill[otOrange] (0,{H + 0.13:.4f}) circle (0.13);")
    t.append(rf"\draw[cote] (-0.45,0) -- (-0.45,{H:.4f});")
    t.append(rf"\node[anchor=east, coteTexte] at (-0.55,{H / 2:.4f}) {{$h_0 = 5$ m}};")
    x = w
    for k in range(1, 5):
        H = hs[k] * ECH
        w = LARG * sqrt(H)
        xm = x + w
        t.append(rf"\draw[otNavy, line width=1.1pt, domain={x:.4f}:{x + 2 * w:.4f}, samples=50] plot ({{\x}},{{{H:.4f}*(1-((\x-{xm:.4f})/{w:.4f})^2)}});")
        if k <= 3:
            t.append(rf"\draw[cote] ({xm:.4f},0) -- ({xm:.4f},{H:.4f});")
            t.append(rf"\node[anchor=west, coteTexte] at ({xm + 0.06:.4f},{H * 0.42:.4f}) {{$h_{k}$}};")
        x += 2 * w
    t.append(rf"\draw[otMuted, line width=0.9pt] (-0.9,0) -- ({x + 0.3:.4f},0);")
    t.append(rf"\fill[pattern=north east lines, pattern color=otMuted!70] (-0.9,-0.18) rectangle ({x + 0.3:.4f},0);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def balle_distance_totale():
    d = pts((n, 45 - 40 * 0.8 ** n) for n in range(21))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.4cm, height=4.6cm, xmin=0, xmax=21, ymin=0, ymax=50,
  xtick={5,10,15,20}, ytick={10,20,30,40}, xlabel={$n$}, ylabel={}]
  \draw[asymptote] (axis cs:0,45) -- (axis cs:20.8,45);
  \node[anchor=south east, text=otRed!85!black] at (axis cs:20.6,45.6) {$45$ m};
  \addplot[only marks, mark=*, mark size=2pt, otNavy] coordinates {""" + d + r"""};
  \node[anchor=south west, text=otNavy] at (axis cs:1.2,51.5) {$D_n = 45 - 40 \times 0{,}8^n$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 7 : club (schéma de la situation, puis suite et seuil)
# ---------------------------------------------------------------------------
def club_schema():
    return r"""
\begin{tikzpicture}[boite/.style={draw=otNavy, line width=1pt, rounded corners=5pt, fill=otSky,
    align=center, minimum width=2.7cm, minimum height=1.25cm, inner sep=4pt}]
  \node[boite] (A) at (0,0) {Année $n$\\$u_n$ adhérents};
  \node[boite] (B) at (5.6,0) {Année $n + 1$\\$u_{n+1}$ adhérents};
  \draw[otNavy, line width=1.1pt, -{Stealth[length=2.6mm]}] (A.east) -- (B.west);
  \draw[otRed, line width=1.1pt, -{Stealth[length=2.4mm]}] (2.1,0) -- (2.1,-1.25);
  \node[anchor=north, text=otRed!85!black, align=center] at (2.1,-1.3) {$10\,\%$ ne\\renouvellent pas};
  \draw[otGreenDark, line width=1.1pt, -{Stealth[length=2.4mm]}] (3.55,1.25) -- (3.55,0);
  \node[anchor=south, text=otGreenDark, align=center] at (3.55,1.3) {$300$ nouveaux\\inscrits};
\end{tikzpicture}"""


def club_seuil():
    u = [3000 - 1000 * 0.9 ** n for n in range(31)]
    autres = pts((n, u[n]) for n in range(31) if n != 22)
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.6cm, height=4.8cm, xmin=0, xmax=31.5, ymin=1900, ymax=3120,
  axis lines=left, xtick={5,10,15,20,25,30}, ytick={2000,2200,2400,2600,2800,3000},
  xlabel={$n$}, ylabel={},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted}]
  \draw[asymptote] (axis cs:0,3000) -- (axis cs:31.2,3000);
  \draw[seuil] (axis cs:0,2900) -- (axis cs:31.2,2900);
  \node[anchor=south west, text=otRed!85!black, fill=white, inner sep=1pt] at (axis cs:1.2,3012) {limite $3\,000$};
  \node[anchor=north west, text=otOrange!80!black, fill=white, inner sep=1pt] at (axis cs:24,2885) {seuil $2\,900$};
  \draw[guide] (axis cs:22,1900) -- (axis cs:22,""" + f"{u[22]:.3f}" + r""");
  \addplot[only marks, mark=*, mark size=1.9pt, otNavy] coordinates {""" + autres + r"""};
  \pnt[otGreenDark]{22}{""" + f"{u[22]:.3f}" + r"""}
  \node[anchor=north, text=otGreenDark, fill=white, inner sep=1pt] at (axis cs:22,1890) {$22$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Carte d'aperçu (liste des exercices corrigés)
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Suites : exercices corrigés};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Terminale · spécialité maths};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Récurrence", "Limites, gendarmes", "Suite $u_{n+1} = f(u_n)$", "Seuil et Python"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit escalier de convergence à droite
    ox, oy, s = 5.55, 0.55, 0.88
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.6mm]}}] ({ox:.2f},{oy:.2f}) -- ({ox + 3.0:.2f},{oy:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.6mm]}}] ({ox:.2f},{oy:.2f}) -- ({ox:.2f},{oy + 3.0:.2f});")
    t.append(rf"\draw[otNavy!35, line width=0.9pt] ({ox:.2f},{oy:.2f}) -- ({ox + 3.2 * s:.2f},{oy + 3.2 * s:.2f});")
    courbe = " -- ".join(f"({ox + x * s:.3f},{oy + (0.45 * x + 1.1) * s:.3f})" for x in (0, 3.2))
    t.append(rf"\draw[otNavy, line width=1.2pt] {courbe};")
    ch = escalier(lambda x: 0.45 * x + 1.1, 0.2, 4)
    t.append(r"\draw[otGreenDark, line width=1pt] " + " -- ".join(f"({ox + x * s:.3f},{oy + y * s:.3f})" for x, y in ch) + ";")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "somme-impairs-carres": somme_impairs_carres(),
    "heredite-somme-impairs": heredite_somme_impairs(),
    "inegalite-de-bernoulli": bernoulli_nuages(),
    "theoreme-comparaison-limite-infinie": comparaison_limite_infinie(),
    "suite-recurrente-racine-courbe": figure_racine(False),
    "suite-recurrente-escalier-convergence": figure_racine(True),
    "limite-racine-quantite-conjuguee": limite_racine_conjuguee(),
    "theoreme-des-gendarmes-suite": gendarmes(),
    "balle-rebonds-suite-geometrique": balle_rebonds(),
    "balle-distance-totale-limite": balle_distance_totale(),
    "suite-arithmetico-geometrique-situation": club_schema(),
    "suite-arithmetico-geometrique-seuil": club_seuil(),
    "suite-homographique-courbe": figure_homographique(False),
    "suite-homographique-escalier": figure_homographique(True),
    "carte-exercices-suites-terminale": carte(),
}
