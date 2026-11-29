# -*- coding: utf-8 -*-
"""Figures de la notion « Intensité sonore et atténuation » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Courbes L(r) calculées (L = L1 - 20 log(r/r1)) ; corrigés en vert.
"""
from math import log10

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!65!black},
  paroi/.style={otInk!70,line width=0.9pt},
  guide/.style={otMuted,line width=0.4pt},
}
"""

FIGURES = {}


def nb(x, d=0):
    return f"{x:.{d}f}".replace(".", "{,}")


# ====================================================================== sphères
FIGURES["c_spheres"] = r"""\begin{tikzpicture}
\fill[otOrange!85!black] (0,0) circle (2.2pt);
\node[legO,anchor=east] at (-0.12,0) {source};
\draw[otNavy,line width=0.8pt] (1.3,0) arc[start angle=0,end angle=35,radius=1.3];
\draw[otNavy,line width=0.8pt] (1.3,0) arc[start angle=0,end angle=-35,radius=1.3];
\draw[otNavy,line width=0.8pt] (2.6,0) arc[start angle=0,end angle=35,radius=2.6];
\draw[otNavy,line width=0.8pt] (2.6,0) arc[start angle=0,end angle=-35,radius=2.6];
\draw[otMuted,line width=0.5pt] (0,0) -- (35:3.0);
\draw[otMuted,line width=0.5pt] (0,0) -- (-35:3.0);
\fill[otOrange!60] (10:1.32) arc[start angle=10,end angle=-10,radius=1.32] -- (-10:1.46) arc[start angle=-10,end angle=10,radius=1.46] -- cycle;
\fill[otOrange!60] (10:2.62) arc[start angle=10,end angle=-10,radius=2.62] -- (-10:2.76) arc[start angle=-10,end angle=10,radius=2.76] -- cycle;
\draw[otOrange!85!black,line width=0.5pt] (0,0) -- (10:2.62) (0,0) -- (-10:2.62);
\node[legN,anchor=north] at (1.05,-0.95) {$r$};
\node[legN,anchor=north] at (2.1,-1.6) {$2r$};
\node[leg,anchor=west,align=left] at (3.2,0.45) {à la distance $2r$ :\\surface $\times 4$,\\intensité $\div 4$};
\node[legG,anchor=south] at (1.3,1.85) {sphères de surface $4\pi r^2$};
\end{tikzpicture}"""


# ====================================================================== échelle des décibels
ECHELLE = [(0, "seuil d’audibilité", "otGreenDark"), (30, "chuchotement", "otGreenDark"),
           (60, "conversation", "otGreenDark"), (85, "risque : exposition limitée", "otOrange!80!black"),
           (100, "concert, discothèque", "red!65!black"), (120, "seuil de douleur", "red!65!black")]


def echelle():
    k = 0.042
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otGreen!25] (0,0) rectangle (0.45,{80 * k:.3f});\n"
    s += f"\\fill[otOrange!30] (0,{80 * k:.3f}) rectangle (0.45,{100 * k:.3f});\n"
    s += f"\\fill[red!25] (0,{100 * k:.3f}) rectangle (0.45,{130 * k:.3f});\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0) rectangle (0.45,{130 * k:.3f});\n"
    for L, nom, coul in ECHELLE:
        y = L * k
        s += f"\\draw[otInk!70,line width=0.6pt] (0.45,{y:.3f}) -- (0.65,{y:.3f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.3f}) {{{L} dB}};\n"
        s += f"\\node[leg,text={coul},anchor=west] at (0.75,{y:.3f}) {{{nom}}};\n"
    s += f"\\node[legG,anchor=south] at (0.22,{130 * k + 0.1:.3f}) {{niveau $L$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_echelle"] = echelle()


# ====================================================================== courbes L(r)
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


AXES_GAUCHE = (r"axis x line=bottom, axis y line=left, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")
C_N = r"otNavy,line width=1.3pt"
C_V = r"otGreenDark,line width=1.3pt"
GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_R = r"red!65!black,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"


def L_de(L1, r1, r):
    return L1 - 20 * log10(r / r1)


# cours : P = 0,01 W, L(1 m) = 89 dB
pts = [(r, L_de(89.008, 1, r)) for r in (1, 2, 4, 8, 16)]
FIGURES["c_attenuation"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=17.5, ymin=60, ymax=92, xtick={0,2,...,16}, "
    r"ytick={60,65,...,90}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}",
    f"\\addplot[{C_N}, domain=0.9:17, samples=150] {{89.008-20*log10(x)}};\n"
    + "".join(f"\\fill[otNavy] (axis cs:{r},{L:.2f}) circle (2.1pt);\n" for r, L in pts)
    + r"\node[legO,anchor=west] at (axis cs:9.5,81) {$-6$ dB à chaque};" "\n"
    + r"\node[legO,anchor=west] at (axis cs:9.5,77.5) {doublement de $r$};" "\n"))

# exercice 4 : 95 dB à 5 m ; 70 dB à 89 m
r70 = 5 * 10 ** (25 / 20)
FIGURES["ex4_cor"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=105, ymin=60, ymax=100, xtick={0,20,...,100}, "
    r"ytick={60,70,...,100}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}",
    f"\\addplot[{C_N}, domain=5:104, samples=150] {{95-20*log10(x/5)}};\n"
    f"\\draw[{GUIDE_G}] (axis cs:0,70) -- (axis cs:105,70);\n"
    f"\\draw[{GUIDE_V}] (axis cs:{r70:.2f},70) -- (axis cs:{r70:.2f},60);\n"
    f"\\fill[otGreenDark] (axis cs:{r70:.2f},70) circle (2.2pt);\n"
    f"\\fill[otNavy] (axis cs:5,95) circle (2.1pt);\n"
    r"\node[legN,anchor=west] at (axis cs:7,95) {95 dB à 5 m};" "\n"
    f"\\node[legV,anchor=south] at (axis cs:{r70:.2f},71) {{89 m}};\n"))


# en échelle logarithmique : droites de pente -20 dB par décade
def axe_log(options, corps):
    return axe(AXES_GAUCHE + r"xmode=log, log basis x=10, xticklabel={\pgfmathparse{10^\tick}\pgfmathprintnumber[fixed,1000 sep={\,}]{\pgfmathresult}}, "
               + options, corps)


FIGURES["ex8_cor"] = tikz(axe_log(
    r"width=6.4cm, height=4.4cm, xmin=1, xmax=500, ymin=50, ymax=110, xtick={1,10,100}, "
    r"ytick={50,60,...,110}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}",
    f"\\addplot[{C_N}, domain=1:480, samples=60] {{106-20*log10(x)}};\n"
    f"\\draw[{GUIDE_G}] (axis cs:1,60) -- (axis cs:500,60);\n"
    f"\\draw[{GUIDE_V}] (axis cs:200,60) -- (axis cs:200,50);\n"
    f"\\fill[otGreenDark] (axis cs:200,{106 - 20 * log10(200):.2f}) circle (2.2pt);\n"
    r"\node[legV,anchor=north east] at (axis cs:190,59) {200 m};" "\n"
    r"\node[legN,anchor=south west] at (axis cs:4,103) {106 dB à 1 m};" "\n"))

FIGURES["ex10_cor"] = tikz(axe_log(
    r"width=6.6cm, height=4.6cm, xmin=1, xmax=1000, ymin=50, ymax=130, xtick={1,10,100,1000}, "
    r"ytick={50,70,85,100,120}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}",
    f"\\addplot[{C_N}, domain=1:1000, samples=60] {{120-20*log10(x)}};\n"
    f"\\addplot[otOrange!85!black,line width=1.1pt,dash pattern=on 3pt off 2pt, domain=1:1000, samples=60] {{123-20*log10(x)}};\n"
    f"\\draw[{GUIDE_R}] (axis cs:1,85) -- (axis cs:1000,85);\n"
    f"\\draw[{GUIDE_G}] (axis cs:1,70) -- (axis cs:1000,70);\n"
    f"\\fill[red!65!black] (axis cs:56.2,85) circle (2.1pt);\n"
    f"\\fill[otGreenDark] (axis cs:316,70) circle (2.1pt);\n"
    f"\\fill[otOrange!85!black] (axis cs:447,70) circle (2.1pt);\n"
    r"\node[legR,anchor=north east] at (axis cs:52,84) {56 m};" "\n"
    r"\node[legV,anchor=north east] at (axis cs:300,69) {316 m};" "\n"
    r"\node[legO,anchor=south west] at (axis cs:470,71) {447 m};" "\n"
    r"\node[legN,anchor=north east] at (axis cs:9,99) {une sirène};" "\n"
    r"\node[legO,anchor=south west] at (axis cs:8,112) {deux sirènes};" "\n"))

# exercice 12 : 110 dB à 10 m ; 102 dB à 25 m
r102 = 10 * 10 ** 0.4
FIGURES["ex12_cor"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=105, ymin=85, ymax=112, xtick={0,10,25,40,60,80,100}, "
    r"ytick={85,90,...,110}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}",
    f"\\addplot[{C_N}, domain=10:104, samples=150] {{110-20*log10(x/10)}};\n"
    f"\\draw[{GUIDE_R}] (axis cs:0,102) -- (axis cs:105,102);\n"
    f"\\draw[{GUIDE_V}] (axis cs:{r102:.2f},102) -- (axis cs:{r102:.2f},85);\n"
    f"\\fill[otGreenDark] (axis cs:{r102:.2f},102) circle (2.2pt);\n"
    f"\\fill[otNavy] (axis cs:40,{L_de(110, 10, 40):.2f}) circle (2.1pt);\n"
    f"\\fill[otNavy] (axis cs:100,90) circle (2.1pt);\n"
    r"\node[legR,anchor=south west] at (axis cs:55,102.5) {limite : 102 dB};" "\n"
    r"\node[legN,anchor=south west] at (axis cs:41,98.5) {98 dB};" "\n"
    r"\node[legN,anchor=north east] at (axis cs:99,89.5) {90 dB};" "\n"))


# ====================================================================== exercice 6 : dispositif
FIGURES["ex6_dispositif"] = r"""\begin{tikzpicture}
\draw[paroi] (0,0) rectangle (1.8,1.6);
\filldraw[fill=otOrange!40,draw=otInk!70,line width=1.2pt] (1.8,-0.05) rectangle (2.0,1.65);
\filldraw[fill=otInk!60,draw=otInk!80,line width=0.6pt] (0.35,0.55) rectangle (0.6,1.05);
\filldraw[fill=otInk!25,draw=otInk!80,line width=0.6pt] (0.6,0.55) -- (0.95,0.3) -- (0.95,1.3) -- (0.6,1.05) -- cycle;
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.7pt] (4.0,0.35) rectangle (4.5,1.25);
\fill[otInk!70] (3.85,0.8) circle (0.12);
\draw[otMuted,line width=0.5pt,<->] (0.8,-0.45) -- (3.85,-0.45);
\node[legG,anchor=north] at (2.3,-0.5) {$1$ m};
\node[leg,anchor=south] at (0.9,1.7) {haut-parleur};
\node[legO,anchor=south] at (1.9,2.15) {panneau};
\node[leg,anchor=south] at (4.25,1.35) {sonomètre};
\end{tikzpicture}"""


# ====================================================================== exercice 9 : route, mur, maisons
FIGURES["ex9_cor"] = r"""\begin{tikzpicture}
\fill[otInk!25] (0,0) rectangle (1.0,0.12);
\node[leg,anchor=north] at (0.5,-0.05) {route};
\filldraw[fill=otOrange!40,draw=otInk!70,line width=0.7pt] (1.5,0) rectangle (1.65,1.3);
\node[legO,anchor=north] at (1.55,-0.05) {mur};
\draw[otInk!60,line width=0.6pt] (-0.2,0) -- (6.4,0);
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.7pt] (5.2,0) rectangle (6.2,0.8);
\draw[otNavy,line width=0.7pt] (5.1,0.8) -- (5.7,1.25) -- (6.3,0.8);
\node[legN,anchor=north] at (5.7,-0.05) {maisons};
\node[leg,anchor=south] at (0.5,0.2) {80 dB};
\node[legG,anchor=south,align=center] at (3.45,1.1) {sans mur : 62 dB};
\node[legV,anchor=south,align=center] at (3.45,0.3) {avec mur : 47 dB};
\draw[otMuted,line width=0.5pt,<->] (0.5,-0.75) -- (5.7,-0.75);
\node[legG,anchor=north] at (3.1,-0.8) {de 10 m à 80 m de la route};
\end{tikzpicture}"""


# ====================================================================== reprise du 2026-11-19
# ---------------------------------------------------------------------- cours et exercice 5 : durée maximale d'exposition
def _doses():
    niveaux = [(85, "8 h"), (88, "4 h"), (91, "2 h"), (94, "1 h"), (97, "30 min"), (100, "15 min"), (103, "7,5 min")]
    s = "\\begin{tikzpicture}[x=1cm,y=0.55cm]\n"
    for i, (L, d) in enumerate(niveaux):
        y = -i
        long = 4.8 / 2 ** i
        s += f"\\fill[otOrange!{25 + 9 * i}] (0,{y - 0.36:.2f}) rectangle ({long:.3f},{y + 0.36:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y}) {{${L}$ dB}};\n"
        s += f"\\node[legN,anchor=west] at ({long + 0.08:.3f},{y}) {{{d}}};\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,0.6) -- (0,-6.6);\n"
    s += "\\node[legG,anchor=north,align=center] at (2.2,-6.7) {durée maximale par jour : divisée par $2$\\\\à chaque hausse de $3$ dB (intensité doublée)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_doses"] = _doses()

# ---------------------------------------------------------------------- cours : atténuations successives
FIGURES["c_successives"] = r"""\begin{tikzpicture}
\filldraw[fill=otNavy!20,draw=otNavy,line width=0.7pt] (0,0.2) rectangle (0.35,0.8);
\filldraw[fill=otNavy!35,draw=otNavy,line width=0.7pt] (0.35,0.2) -- (0.75,-0.05) -- (0.75,1.05) -- (0.35,0.8) -- cycle;
\node[leg,anchor=north] at (0.35,-0.15) {source};
\node[legN,anchor=south] at (1.25,1.15) {$90$ dB à $1$ m};
\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (0.9,0.5) -- (4.0,0.5);
\node[legO,anchor=north,align=center] at (2.45,0.35) {distance $\times 5$ :\\$-14$ dB};
\fill[otInk!35] (4.15,-0.3) rectangle (4.45,1.3);
\node[legO,anchor=south,align=center] at (4.3,1.35) {cloison :\\$-30$ dB};
\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (4.6,0.5) -- (5.4,0.5);
\node[legV,anchor=west,align=left] at (5.45,0.5) {$90 - 14 - 30$\\$= 46$ dB};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 7 : deux machines (corrigé)
FIGURES["ex7_machines_cor"] = r"""\begin{tikzpicture}[x=1.0cm]
\fill[otOrange!55] (0,1.4) rectangle (3.16,1.9); \node[leg,anchor=east] at (-0.1,1.65) {scie ($85$ dB)};
\node[legO,anchor=west] at (3.24,1.65) {$3{,}16$};
\fill[otNavy!45] (0,0.7) rectangle (1.0,1.2); \node[leg,anchor=east] at (-0.1,0.95) {ponceuse ($80$ dB)};
\node[legN,anchor=west] at (1.08,0.95) {$1{,}00$};
\fill[otOrange!55] (0,0) rectangle (3.16,0.5); \fill[otNavy!45] (3.16,0) rectangle (4.16,0.5);
\node[leg,anchor=east] at (-0.1,0.25) {ensemble};
\node[legV,anchor=west] at (4.24,0.25) {$4{,}16$ : $86{,}2$ dB};
\node[legG,anchor=north,align=center] at (1.6,-0.15) {intensités en $10^{-4}\ \mathrm{W\cdot m^{-2}}$ :\\on additionne les intensités, pas les niveaux};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 11 : bruit et « anti-bruit » en opposition de phase (corrigé)
def _opposition():
    s = "\\begin{tikzpicture}[x=1.0cm,y=0.5cm]\n"
    for y0, nom, signe, col in ((3.2, "bruit", 1, "otNavy"), (0.0, "onde émise par le casque", -1, "otOrange!85!black")):
        s += f"\\draw[otMuted,line width=0.4pt] (0,{y0}) -- (4.2,{y0});\n"
        s += f"\\draw[{col},line width=1.1pt,domain=0:4.0,samples=80] plot (\\x,{{{y0}+{signe}*1.0*sin(\\x*180)}});\n"
        s += f"\\node[leg,anchor=south west] at (0,{y0 + 1.15}) {{{nom}}};\n"
    s += "\\draw[otGreenDark,line width=1.4pt] (0,-3.0) -- (4.0,-3.0);\n"
    s += "\\node[legV,anchor=south west] at (0,-2.7) {somme : les vibrations se compensent};\n"
    s += "\\node[legG,anchor=north,align=center] at (2.0,-3.4) {même amplitude, opposition de phase :\\\\interférences destructives};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_opposition_cor"] = _opposition()


# ====================================================================== reprise du 27/11 (audit)
# Énoncé ex. 9 : la situation (route, mesure à 10 m, mur, maisons à 80 m), sans les niveaux calculés
FIGURES["en9_route"] = r"""\begin{tikzpicture}
\fill[otInk!25] (0,0) rectangle (1.0,0.12);
\node[leg,anchor=north] at (0.5,-0.05) {route};
\filldraw[fill=otOrange!40,draw=otInk!70,line width=0.7pt] (1.5,0) rectangle (1.65,1.3);
\node[legO,anchor=south] at (1.57,1.35) {mur anti-bruit};
\draw[otInk!60,line width=0.6pt] (-0.2,0) -- (6.4,0);
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.7pt] (5.2,0) rectangle (6.2,0.8);
\draw[otNavy,line width=0.7pt] (5.1,0.8) -- (5.7,1.25) -- (6.3,0.8);
\node[legN,anchor=north] at (5.7,-0.05) {maisons};
\draw[otMuted,line width=0.5pt,<->] (0.5,-0.55) -- (1.2,-0.55);
\node[legG,anchor=north] at (0.85,-0.6) {10 m : 80 dB};
\draw[otMuted,line width=0.5pt,<->] (0.5,-1.25) -- (5.7,-1.25);
\node[legG,anchor=north] at (3.1,-1.3) {80 m};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
FIGURES["en4_chantier"] = r"""\begin{tikzpicture}
\draw[otInk!60,line width=0.6pt] (-0.8,0) -- (6.4,0);
\filldraw[draw=otOrange!85!black,fill=otOrange!40,line width=0.7pt] (-0.25,0) rectangle (0.25,0.9);
\node[legO,anchor=south,align=center] at (-0.2,0.95) {marteau-piqueur};
\foreach \r in {0.5,0.9,1.3} {\draw[otOrange!60,line width=0.5pt] (0.35,0.45) ++(-25:\r) arc[start angle=-25,end angle=25,radius=\r];}
\filldraw[draw=otNavy,fill=otNavy!20,line width=0.7pt] (3.9,0) rectangle (4.3,0.7);
\node[legN,anchor=south,align=center] at (4.1,0.75) {sonomètre :\\$95$ dB};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,-0.3) -- (4.1,-0.3);
\node[legG,anchor=north] at (2.05,-0.35) {$5{,}0$ m};
\end{tikzpicture}"""
