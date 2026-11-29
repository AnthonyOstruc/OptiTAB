# -*- coding: utf-8 -*-
"""Figures de la notion « Modèle du gaz parfait » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Molécules en bleu marine, vitesses en orange ; graphiques en pgfplots ; corrigés en vert.
Les points de mesure sont ceux des énoncés (vérifiés par verif_449.py).
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  mol/.style={circle,fill=otNavy,inner sep=0pt,minimum size=2.6mm},
  vit/.style={otOrange!85!black,line width=0.9pt,-{Stealth[length=1.9mm]}},
  paroi/.style={otInk!70,line width=0.9pt},
}
"""

FIGURES = {}

# molécules (x, y, dx, dy) dans une boîte de 4 × 2,8
MOLECULES = [(0.5, 0.5, 0.35, 0.25), (1.3, 2.15, -0.3, 0.3), (1.6, 1.1, 0.4, -0.2),
             (2.6, 2.1, 0.4, 0.3), (3.2, 0.6, -0.35, -0.25), (0.6, 1.7, -0.2, 0.4),
             (2.3, 1.6, -0.3, -0.35), (3.45, 1.5, 0.42, 0.0), (3.4, 2.45, 0.35, -0.2)]


def molecules(liste, sx=1.0, sy=1.0, ox=0.0, oy=0.0):
    s = ""
    for x, y, dx, dy in liste:
        X, Y = ox + x * sx, oy + y * sy
        s += f"\\draw[vit] ({X:.3f},{Y:.3f}) -- ({X + dx:.3f},{Y + dy:.3f});\n"
        s += f"\\node[mol] at ({X:.3f},{Y:.3f}) {{}};\n"
    return s


# ====================================================================== cours : deux échelles
FIGURES["c_micro"] = (r"""\begin{tikzpicture}
\fill[otNavy!5] (0,0) rectangle (4,2.8);
\draw[paroi] (0,0) rectangle (4,2.8);
""" + molecules(MOLECULES) + r"""\draw[otOrange!85!black,line width=0.8pt] (3.98,1.28) -- (3.98,1.72);
\node[legN,anchor=north west,align=left] at (0,-0.15) {molécules éloignées,\\en agitation permanente};
\node[legO,anchor=north west,align=left] at (0,-1.05) {vitesses : température $T$\\chocs sur les parois : pression $p$};
\end{tikzpicture}""")


# ====================================================================== exercice 1 : seringue bouchée
FIGURES["ex1_seringue"] = (r"""\begin{tikzpicture}
\fill[otNavy!5] (0,0) rectangle (3.0,1.4);
\draw[paroi] (-0.3,0.55) -- (0,0.55) -- (0,0) -- (4.6,0) (-0.3,0.85) -- (0,0.85) -- (0,1.4) -- (4.6,1.4);
\fill[otInk!70] (-0.5,0.5) rectangle (-0.3,0.9);
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (3.0,0.04) rectangle (3.25,1.36);
\draw[otInk!70,line width=2.2pt] (3.25,0.7) -- (5.0,0.7);
\draw[otInk!70,line width=1.4pt] (5.0,0.25) -- (5.0,1.15);
""" + molecules([(0.4, 0.35, 0.3, 0.2), (0.9, 1.0, -0.3, 0.15), (1.4, 0.45, 0.35, -0.15),
                 (1.9, 1.05, 0.3, 0.12), (2.5, 0.5, 0.3, 0.25), (2.35, 0.95, -0.35, -0.05)]) +
                         r"""\node[leg,anchor=north] at (-0.4,-0.15) {embout\\bouché};
\node[leg,anchor=north] at (1.5,-0.15) {air};
\node[leg,anchor=north] at (3.6,-0.15) {piston};
\end{tikzpicture}""")


# ====================================================================== graphiques
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


AXES_GAUCHE = (r"axis x line=bottom, axis y line=left, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")

C_N = r"otNavy,line width=1.2pt"
C_O = r"otOrange!85!black,line width=1.2pt"
C_V = r"otGreenDark,line width=1.2pt"
GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"

# cours : deux isothermes (loi de Mariotte), p en hPa et V en mL
FIGURES["c_mariotte"] = tikz(axe(
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=75, ymin=0, ymax=4400, xtick={0,10,...,70}, "
    r"ytick={0,1000,...,4000}, xlabel={$V$ (mL)}, ylabel={$p$ (hPa)}",
    f"\\addplot[{C_N}, domain=15:72, samples=150] {{60800/x}};\n"
    f"\\addplot[{C_O}, domain=18:72, samples=150] {{78000/x}};\n"
    r"\node[legN,anchor=north east] at (axis cs:36,1300) {$T_1$};" "\n"
    r"\node[legO,anchor=south west] at (axis cs:38,2100) {$T_2 > T_1$};" "\n"
    r"\node[legG,anchor=west,align=left] at (axis cs:47,3800) {$n$ fixé ;\\$pV$ constant\\sur chaque courbe};" "\n"))

# exercice 6 : p en fonction de 1/V
MESURES_6 = [(60, 1013), (50, 1216), (40, 1520), (30, 2027), (20, 3040)]
FIGURES["ex6_cor"] = tikz(axe(
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=0.058, ymin=0, ymax=3700, "
    r"xtick={0,0.01,...,0.05}, ytick={0,500,...,3500}, "
    r"xticklabel style={/pgf/number format/fixed, /pgf/number format/precision=2}, "
    r"scaled x ticks=false, xlabel={$\frac{1}{V}$ (mL$^{-1}$)}, ylabel={$p$ (hPa)}",
    f"\\addplot[{C_V}, domain=0:0.056, samples=2] {{60800*x}};\n"
    + "".join(f"\\fill[otNavy] (axis cs:{1 / v:.5f},{p}) circle (2.1pt);\n" for v, p in MESURES_6)
    + r"\node[legV,anchor=north west,align=left] at (axis cs:0.032,1300) {droite passant\\par l’origine :\\$p\,V$ constant};" "\n"))

# exercice 8 : facteur Z du diazote
Z_8 = [(1, 1.00), (50, 0.98), (100, 0.98), (200, 1.04), (400, 1.26)]
FIGURES["ex8_cor"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=430, ymin=0.9, ymax=1.32, "
    r"xtick={0,100,...,400}, ytick={0.9,1.0,...,1.3}, "
    r"yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1, /pgf/number format/fixed zerofill}, "
    r"xlabel={$p$ (bar)}, ylabel={$Z$}",
    f"\\draw[{GUIDE_G}] (axis cs:0,1) -- (axis cs:430,1);\n"
    f"\\addplot[{C_V}, ] coordinates {{" + " ".join(f"({p},{z})" for p, z in Z_8) + "};\n"
    + "".join(f"\\fill[otGreenDark] (axis cs:{p},{z}) circle (2.1pt);\n" for p, z in Z_8)
    + r"\node[legG,anchor=north] at (axis cs:300,0.985) {gaz parfait : $Z = 1$};" "\n"
    + r"\node[legV,anchor=east] at (axis cs:385,1.26) {écart de 26 \%};" "\n"))

# exercice 10 : extrapolation au zéro absolu, p en 10^5 Pa
FIGURES["ex10_cor"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.6cm, height=4.2cm, xmin=-300, xmax=130, ymin=0, ymax=1.55, "
    r"xtick={-273,-100,0,100}, ytick={0,0.5,1}, "
    r"yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}, "
    r"xlabel={$\theta$ (°C)}, ylabel={$p$ ($10^{5}$ Pa)}",
    f"\\draw[{GUIDE_V}] (axis cs:-273.2,0) -- (axis cs:0,1);\n"
    f"\\draw[{C_V}] (axis cs:0,1) -- (axis cs:100,1.366);\n"
    r"\fill[otNavy] (axis cs:0,1) circle (2.1pt);" "\n"
    r"\fill[otNavy] (axis cs:100,1.366) circle (2.1pt);" "\n"
    r"\fill[otGreenDark] (axis cs:-273.2,0) circle (2.3pt);" "\n"
    r"\node[legV,anchor=west,align=left] at (axis cs:-255,0.95) {extrapolation :\\$p = 0$ vers\\$-273\ ^\circ$C};" "\n"
    r"\node[legN,anchor=north west] at (axis cs:8,0.95) {mesures};" "\n"))


# ====================================================================== exercice 9 : ballon-sonde
FIGURES["ex9_ballon"] = r"""\begin{tikzpicture}
\draw[otInk!60,line width=0.6pt] (-1.4,0) -- (2.0,0);
\filldraw[fill=otOrange!18,draw=otOrange!80!black,line width=0.8pt] (0,0.95) circle (0.55);
\draw[otInk!60,line width=0.5pt] (0,0.4) -- (0,0.15);
\fill[otInk!70] (-0.08,0) rectangle (0.08,0.15);
\node[leg,anchor=north] at (0,-0.12) {au sol : $V_1 = 4{,}0\ \mathrm{m^3}$\\$1{,}013 \times 10^{5}$ Pa ; $15\ ^\circ$C};
\filldraw[fill=otOrange!18,draw=otOrange!80!black,line width=0.8pt] (4.4,2.9) circle (1.0);
\draw[otInk!60,line width=0.5pt] (4.4,1.9) -- (4.4,1.6);
\fill[otInk!70] (4.32,1.45) rectangle (4.48,1.6);
\node[leg,anchor=north] at (4.4,1.3) {à 10 km : $V_2$ ?\\$0{,}265 \times 10^{5}$ Pa ; $-50\ ^\circ$C};
\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.3mm]}] (0.75,1.4) -- (3.2,2.6);
\node[legG,anchor=south east] at (1.85,2.0) {ascension};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-11
# cours et exercice 4 : à volume constant, p proportionnelle à T (en kelvins)
FIGURES["c_isochore"] = tikz(axe(
    AXES_GAUCHE +
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=380, ymin=0, ymax=4.2, "
    r"xtick={0,100,200,300}, ytick={0,1,...,4}, "
    r"xlabel={$T$ (K)}, ylabel={$p$ ($10^{5}$ Pa)}",
    f"\\draw[{GUIDE_G}] (axis cs:0,0) -- (axis cs:250,{3.2 / 288.15 * 250:.4f});\n"
    f"\\draw[{C_V}] (axis cs:250,{3.2 / 288.15 * 250:.4f}) -- (axis cs:360,{3.2 / 288.15 * 360:.4f});\n"
    f"\\fill[otNavy] (axis cs:288.15,3.2) circle (2.1pt);\n"
    f"\\fill[otOrange!85!black] (axis cs:318.15,{3.2 * 318.15 / 288.15:.4f}) circle (2.1pt);\n"
    r"\node[legN,anchor=north west] at (axis cs:292,3.1) {$15\ ^\circ$C};" "\n"
    r"\node[legO,anchor=south east] at (axis cs:314,3.62) {$45\ ^\circ$C};" "\n"
    r"\node[legG,anchor=west,align=left] at (axis cs:20,3.3) {$V$ et $n$ fixés :\\droite passant\\par l’origine};" "\n"))


# exercice 1 (corrigé) : mêmes molécules, volume divisé par deux
def _demi(liste):
    return [(x, y, dx * 0.5, dy * 0.5) for x, y, dx, dy in liste]


FIGURES["ex1_cor"] = (r"""\begin{tikzpicture}
\fill[otNavy!5] (0,0) rectangle (2.8,1.96);
\draw[otInk!70,line width=0.9pt] (0,0) rectangle (2.8,1.96);
\fill[otNavy!5] (4.0,0) rectangle (5.4,1.96);
\draw[otInk!70,line width=0.9pt] (4.0,0) rectangle (5.4,1.96);
""" + molecules(_demi(MOLECULES), sx=0.7, sy=0.7) + molecules(_demi(MOLECULES), sx=0.35, sy=0.7, ox=4.0)
    + r"""\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2.3mm]}] (3.0,0.98) -- (3.8,0.98);
\node[leg,anchor=north] at (1.4,-0.12) {avant : volume $V$};
\node[leg,anchor=north] at (4.7,-0.12) {après : volume $\frac{V}{2}$};
\node[legV,anchor=north] at (2.7,-0.75) {mêmes molécules, deux fois plus serrées :\\chocs plus fréquents sur les parois};
\end{tikzpicture}""")
