# -*- coding: utf-8 -*-
"""Figures de la notion « Décrire un mouvement » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Toutes les positions sont CALCULÉES ici à partir des lois horaires des énoncés (mêmes valeurs que
verif_444.py). Conventions : vitesses en bleu marine, accélérations en orange ; dans les corrigés, ce que
l'élève construit est en vert.
"""
from math import cos, pi, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  pt/.style={circle,fill=otInk,inner sep=0pt,minimum size=4pt},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.6mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.6mm]}},
  vecV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.6mm]}},
  vecG/.style={otMuted,line width=0.9pt,-{Stealth[length=2.3mm]}},
  axeF/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  repere/.style={draw=otMuted,line width=0.45pt},
  trajet/.style={otMuted!70,line width=0.5pt,dash pattern=on 2pt off 1.5pt},
}
"""

FIGURES = {}


def f(x):
    return f"{x:.3f}"


# ====================================================================== cours : chronophotographie
def chrono_cours():
    tau, ech, ev = 0.1, 5.0, 0.6          # 1 m -> 5 cm ; 1 m/s -> 0.6 cm
    P = [(2.0 * k * tau * ech, (3.0 * k * tau - 4.9 * (k * tau) ** 2) * ech) for k in range(7)]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[trajet] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(y)})' for x, y in P)}}};\n"
    for k, (x, y) in enumerate(P):
        s += f"\\node[pt] at ({f(x)},{f(y)}) {{}};\n"
        # étiquettes hors des flèches : M2 à gauche, M3 et M4 au-dessus, les autres en dessous
        ancre, dx, dy = {2: ("south east", -0.08, 0.06), 3: ("north west", 0.1, -0.1), 4: ("south", 0, 0.12)}.get(
            k, ("north west" if k < 2 else "north east", 0, -0.12))
        s += f"\\node[legG,anchor={ancre}] at ({f(x + dx)},{f(y + dy)}) {{$M_{k}$}};\n"
    v2 = (2.0, 3.0 - 9.8 * 0.2)
    v4 = (2.0, 3.0 - 9.8 * 0.4)
    (x2, y2), (x3, y3), (x4, y4) = P[2], P[3], P[4]
    s += f"\\draw[vecN] ({f(x2)},{f(y2)}) -- ++({f(v2[0] * ev)},{f(v2[1] * ev)}) node[legN,anchor=south east] {{$\\vec{{v}}_2$}};\n"
    s += f"\\draw[vecN] ({f(x4)},{f(y4)}) -- ++({f(v4[0] * ev)},{f(v4[1] * ev)}) node[legN,anchor=south west] {{$\\vec{{v}}_4$}};\n"
    dv = (v4[0] - v2[0], v4[1] - v2[1])
    s += f"\\draw[vecO] ({f(x3)},{f(y3)}) -- ++({f(dv[0] * ev)},{f(dv[1] * ev)}) node[legO,anchor=north] {{$\\Delta\\vec{{v}} = \\vec{{v}}_4 - \\vec{{v}}_2$}};\n"
    s += r"\node[leg,anchor=north west,align=left] at (-0.4,-0.9) {$\vec{a}_3 \approx \dfrac{\Delta\vec{v}}{2\tau}$ : vertical, vers le bas};" + "\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chrono"] = chrono_cours()


# ====================================================================== cours : v(t) des mouvements rectilignes
FIGURES["c_vt"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=4.8cm, height=4.0cm, xmin=0, xmax=5, ymin=0, ymax=12, xtick={0,1,...,5},
  ytick={0,2,...,12}, grid=both, xlabel={$t$ (s)}, ylabel={$v$ (m/s)},
  every axis x label/.style={at={(current axis.right of origin)},anchor=north west,font=\normalsize,text=otMuted},
  yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}]
\addplot[otNavy,line width=1.2pt,domain=0:5] {4};
\addplot[otOrange!85!black,line width=1.2pt,domain=0:5] {2*x+1};
\node[legN,anchor=west,align=left] at (axis cs:5.5,4) {uniforme :\\$v$ constante,\\$a = 0$};
\node[legO,anchor=west,align=left] at (axis cs:5.5,10.5) {uniformément\\accéléré :\\$v = at + v_0$};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== Frenet
def frenet(theta_deg=55, vt=1.6, at=0.0, an=1.5, vert=False, legende_a="\\vec{a}", R=2.6, avec_v=True):
    th = theta_deg * pi / 180
    M = (R * cos(th), R * sin(th))
    ut = (-sin(th), cos(th))          # sens trigonométrique
    un = (-cos(th), -sin(th))         # vers le centre
    ext = (-un[0], -un[1])            # vers l'extérieur du cercle
    sa = "vecV" if vert else "vecO"
    la = "legV" if vert else "legO"

    def p(*termes):                   # point M + somme de (coefficient, vecteur)
        return f"({f(M[0] + sum(c * v[0] for c, v in termes))},{f(M[1] + sum(c * v[1] for c, v in termes))})"

    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!60,line width=0.7pt] (0,0) circle ({R});\n"
    s += "\\fill[otInk] (0,0) circle (1.6pt); \\node[legG,anchor=north] at (0,-0.08) {$O$};\n"
    s += f"\\draw[repere,dash pattern=on 2pt off 1.5pt] (0,0) -- ({f(M[0] * 0.55)},{f(M[1] * 0.55)});\n"
    s += f"\\node[legG,anchor=north west] at ({f(M[0] * 0.3 + 0.05)},{f(M[1] * 0.3 - 0.05)}) {{$R$}};\n"
    s += f"\\node[pt] at ({f(M[0])},{f(M[1])}) {{}};\n"
    s += f"\\node[leg] at {p((0.35, ext), (-0.25, ut))} {{$M$}};\n"
    # vecteurs unitaires (gris), étiquettes décalées sur le côté
    s += f"\\draw[vecG] ({f(M[0])},{f(M[1])}) -- {p((0.75, ut))};\n"
    s += f"\\node[legG] at {p((0.55, ut), (0.32, ext))} {{$\\vec{{u}}_t$}};\n"
    s += f"\\draw[vecG] ({f(M[0])},{f(M[1])}) -- {p((0.75, un))};\n"
    s += f"\\node[legG] at {p((0.6, un), (-0.35, ut))} {{$\\vec{{u}}_n$}};\n"
    if avec_v:
        s += f"\\draw[vecN] ({f(M[0])},{f(M[1])}) -- {p((vt, ut))};\n"
        s += f"\\node[legN] at {p((vt + 0.25, ut), (0.1, ext))} {{$\\vec{{v}}$}};\n"
    if at:
        s += f"\\draw[{sa},densely dashed,line width=0.8pt] ({f(M[0])},{f(M[1])}) -- {p((at, ut))};\n"
        s += f"\\draw[{sa},densely dashed,line width=0.8pt] ({f(M[0])},{f(M[1])}) -- {p((an, un))};\n"
    s += f"\\draw[{sa}] ({f(M[0])},{f(M[1])}) -- {p((at, ut), (an, un))};\n"
    s += f"\\node[{la}] at {p((at + 0.3, ut), (an + 0.15, un))} {{${legende_a}$}};\n"
    # sens de parcours
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] ({-150}:{R + 0.3}) arc[start angle=-150,end angle=-110,radius={R + 0.3}];\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_frenet"] = frenet(at=0.55, an=1.25, legende_a=r"\vec{a}")
FIGURES["c_frenet"] = FIGURES["c_frenet"].replace("\\end{tikzpicture}",
    r"\node[legO,anchor=west,align=left] at (2.7,0.6) {$a_t = \dfrac{\mathrm{d}v}{\mathrm{d}t}$ selon $\vec{u}_t$\\[3pt]$a_n = \dfrac{v^2}{R}$ selon $\vec{u}_n$};" + "\n\\end{tikzpicture}")


# ====================================================================== cours : résultat du programme Python
def python_cercle():
    R, T, tau = 2.0, 4.0, 0.25
    pts = [(R * cos(2 * pi * i * tau / T), R * sin(2 * pi * i * tau / T)) for i in range(17)]
    s = "\\begin{tikzpicture}[scale=1.15]\n"
    s += "\\draw[axeF] (-2.7,0) -- (2.8,0) node[legG,anchor=west] {$x$ (m)};\n"
    s += "\\draw[axeF] (0,-2.6) -- (0,2.7) node[legG,anchor=south] {$y$ (m)};\n"
    for i in range(1, 16):
        x, y = pts[i]
        d2x = pts[i + 1][0] - 2 * x + pts[i - 1][0]
        d2y = pts[i + 1][1] - 2 * y + pts[i - 1][1]
        ax, ay = d2x / tau ** 2, d2y / tau ** 2
        s += f"\\draw[vecO,line width=0.9pt] ({f(x)},{f(y)}) -- ++({f(ax * 0.13)},{f(ay * 0.13)});\n"
    for x, y in pts[:16]:
        s += f"\\fill[otNavy] ({f(x)},{f(y)}) circle (2.2pt);\n"
    s += "\\node[legG,anchor=north east] at (-0.05,-0.05) {$O$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_python"] = python_cercle()


# ====================================================================== exercice 2 : trois chronophotographies
def chronos(corrige=False):
    series = {"A": [0.6 * k for k in range(7)],
              # écarts croissants (0,25 ; 0,40 ; … ; 1,00 cm) puis décroissants : points jamais confondus
              "B": [sum(0.25 + 0.15 * j for j in range(k)) for k in range(7)],
              "C": [sum(1.0 - 0.15 * j for j in range(k)) for k in range(7)]}
    s = "\\begin{tikzpicture}\n"
    for j, (nom, xs) in enumerate(series.items()):
        y = -1.25 * j
        s += f"\\node[leg,font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont] at (-0.7,{y}) {{{nom}}};\n"
        s += f"\\draw[otRule,line width=0.5pt] (-0.2,{y}) -- (4.0,{y});\n"
        for x in xs:
            s += f"\\fill[otInk] ({f(x)},{y}) circle (2.4pt);\n"
        if corrige:
            if nom == "A":
                s += f"\\node[legV,anchor=west] at (4.15,{y}) {{$\\vec{{a}} = \\vec{{0}}$}};\n"
            elif nom == "B":
                s += f"\\draw[vecV] (4.15,{y}) -- (4.95,{y}) node[legV,anchor=west] {{$\\vec{{a}}$}};\n"
            else:
                s += f"\\draw[vecV] (4.95,{y}) -- (4.15,{y}); \\node[legV,anchor=west] at (4.98,{y}) {{$\\vec{{a}}$}};\n"
    s += "\\draw[vecG] (0,0.55) -- (1.2,0.55) node[legG,anchor=west] {sens du mouvement};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_chronos"] = chronos(False)
FIGURES["ex2_cor"] = chronos(True)


# ====================================================================== exercice 3 : chaises volantes (vue de dessus)
FIGURES["ex3_cor"] = frenet(theta_deg=40, vt=1.4, at=0.0, an=1.45, vert=True, legende_a=r"\vec{a}").replace(
    "\\end{tikzpicture}", r"\node[legV,anchor=west,align=left] at (2.7,-0.6) {vue de dessus :\\$\vec{v}$ tangent,\\$\vec{a}$ vers le centre};" + "\n\\end{tikzpicture}").replace(
    "\\draw[vecN]", "\\draw[vecV]").replace("node[legN", "node[legV")


# ====================================================================== exercice 4 : sprinteur
def sprint(corrige=False):
    s = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.0cm, xmin=0, xmax=12.5, ymin=0, ymax=12, xtick={0,2,...,12},
  ytick={0,2,...,12}, minor x tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt},
  xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}]
"""
    if corrige:
        s += r"\fill[otGreen!25] (axis cs:0,0) -- (axis cs:4,10) -- (axis cs:4,0) -- cycle;" + "\n"
        s += r"\node[legV] at (axis cs:2.9,3.2) {aire\\20 m};" + "\n"
        s += r"\node[legV,anchor=south west] at (axis cs:4.3,12.4) {pente de la 1\textsuperscript{re} phase : $2{,}5$ m/s$^2$};" + "\n"
    s += r"\addplot[otNavy,line width=1.3pt] coordinates {(0,0) (4,10) (12,10)};" + "\n"
    return s + "\\end{axis}\n\\end{tikzpicture}"


FIGURES["ex4_vt"] = sprint(False)
FIGURES["ex4_vt_cor"] = sprint(True)


# ====================================================================== exercice 6 : chute filmée
def chute():
    tau = 0.04
    ys = [round(4.905 * (tau * i) ** 2, 3) for i in range(7)]
    ech = 20.0                                     # 1 m -> 20 cm (0,05 m -> 1 cm)
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,0.2) -- (0,-6.0);\n"
    for k in range(0, 7):
        yy = -0.05 * k * ech / 1.0
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(yy)}) -- (-0.15,{f(yy)});\n"
        if k % 2 == 0:
            s += f"\\node[legG,anchor=east] at (-0.2,{f(yy)}) {{{f(0.05 * k).replace('.', ',')[:4]} m}};\n"
    for i, y in enumerate(ys):
        s += f"\\fill[otNavy] (1.0,{f(-y * ech)}) circle (2.6pt);\n"
        # numéros pairs à droite, impairs à gauche : 0 et 1 sont très proches
        if i % 2 == 0:
            s += f"\\node[leg,anchor=west] at (1.2,{f(-y * ech)}) {{{i}}};\n"
        else:
            s += f"\\node[leg,anchor=east] at (0.8,{f(-y * ech)}) {{{i}}};\n"
    s += "\\draw[axeF] (2.2,0) -- (2.2,-1.2) node[legG,anchor=north] {$y$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_chute"] = chute()


# ====================================================================== exercice 8 : accélérations d'un lancer
def lancer():
    tau = 0.1
    ys = [1.000, 1.151, 1.204, 1.159, 1.016, 0.775, 0.436]
    xs = [1.5 * k * tau for k in range(7)]
    ech = 4.0
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[axeF] (0,0) -- (4.3,0) node[legG,anchor=west] {$x$ (m)};\n"
    s += "\\draw[axeF] (0,0) -- (0,5.6) node[legG,anchor=south] {$y$ (m)};\n"
    for i in range(1, 6):
        x, y = xs[i] * ech, ys[i] * ech
        s += f"\\draw[vecV] ({f(x)},{f(y)}) -- ++(0,-0.9);\n"
    for x, y in zip(xs, ys):
        s += f"\\fill[otNavy] ({f(x * ech)},{f(y * ech)}) circle (2.4pt);\n"
    s += "\\node[legV,anchor=west,align=left] at (4.0,3.2) {$\\vec{a}$ : vertical,\\\\vers le bas,\\\\toujours égal};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = lancer()


# ====================================================================== exercice 9 : centrifugeuse (Frenet, a_t petit)
FIGURES["ex9_cor"] = frenet(theta_deg=50, vt=1.1, at=0.25, an=1.5, vert=True, legende_a=r"\vec{a}").replace(
    "\\draw[vecN]", "\\draw[vecV]").replace("node[legN", "node[legV").replace(
    "\\end{tikzpicture}", r"\node[legV,anchor=west,align=left] at (2.7,-0.4) {$a_t \approx 1{,}3$ m/s$^2$\\$a_n \approx 22$ m/s$^2$\\(pas à l’échelle)};" + "\n\\end{tikzpicture}")


# ====================================================================== exercice 10 : looping
def boucle(corrige=False):
    R = 2.0
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!60,line width=0.9pt] (0,{R}) circle ({R});\n"
    s += f"\\draw[otInk!60,line width=0.9pt] (-3.2,0) -- (0,0) (0,0) -- (3.2,0);\n"
    s += f"\\fill[otInk] (0,{R}) circle (1.5pt); \\node[legG,anchor=west] at (0.08,{R}) {{$O$}};\n"
    s += "\\node[pt] at (0,0) {}; \\node[leg,anchor=north] at (0,-0.1) {B};\n"
    s += f"\\node[pt] at (0,{2 * R}) {{}}; \\node[leg,anchor=south] at (0,{2 * R + 0.1}) {{H}};\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (-60:{R + 0.35}) ++(0,{R}) arc[start angle=-60,end angle=-20,radius={R + 0.35}];\n"
    s += "\\node[legN,anchor=north west] at (0.35,-0.1) {$v_{\\mathrm{B}} = 20$ m/s};\n"
    s += f"\\node[legN,anchor=south west] at (0.35,{2 * R + 0.1}) {{$v_{{\\mathrm{{H}}}} = 12$ m/s}};\n"
    s += f"\\draw[repere,dash pattern=on 2pt off 1.5pt] (0.05,{R}) -- ({R - 0.05},{R}); \\node[legG,anchor=south] at ({R / 2},{R + 0.02}) {{$R$}};\n"
    if corrige:
        # vecteurs accélération en B et en H, dirigés vers O (échelle : 40 m/s² -> 1,6 cm)
        s += "\\draw[vecV] (0,0) -- (0,1.6);\n"
        s += "\\node[legV,anchor=east] at (-0.08,0.85) {$\\vec{a}_{\\mathrm{B}}$};\n"
        s += f"\\draw[vecV] (0,{2 * R}) -- (0,{2 * R - 0.58});\n"
        s += f"\\node[legV,anchor=east] at (-0.08,{2 * R - 0.3}) {{$\\vec{{a}}_{{\\mathrm{{H}}}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_boucle"] = boucle(False)
FIGURES["ex10_cor"] = boucle(True)


# ====================================================================== exercice 11 : scooter
FIGURES["ex11_vt"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.0cm, height=4.2cm, xmin=0, xmax=3.2, ymin=0, ymax=6.5, xtick={0,0.5,...,3},
  ytick={0,1,...,6}, grid=both, xlabel={$t$ (s)}, ylabel={$v$ (m/s)},
  xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1},
  yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}]
\addplot[otGreenDark,line width=1.1pt,domain=0:3.1] {2*x};
\addplot[only marks,mark=*,mark size=2.2pt,otNavy] coordinates {(0.5,1) (1,2) (1.5,3) (2,4) (2.5,5)};
\node[legV,anchor=north west] at (axis cs:1.75,2.6) {pente :\\$a = 2{,}0$ m/s$^2$};
\end{axis}
\end{tikzpicture}"""
