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


# ====================================================================== reprise du 2026-11-19
# ---------------------------------------------------------------------- cours : origine microscopique de la pression (trois situations)
def _chocs():
    s = "\\begin{tikzpicture}\n"
    # 1) référence : boîte 2,4 x 2,0
    s += "\\draw[paroi] (0,0) rectangle (2.4,2.0);\n"
    ref = [(0.4, 0.4, 0.3, 0.2), (1.2, 1.5, -0.25, 0.25), (1.6, 0.7, 0.3, -0.2), (0.6, 1.3, -0.15, 0.3), (2.0, 1.3, 0.25, 0.2)]
    s += molecules(ref)
    s += "\\node[leg,anchor=north,align=center] at (1.2,-0.15) {référence};\n"
    # 2) même gaz, volume divisé par deux : mêmes vitesses, plus serrées
    s += "\\draw[paroi] (3.4,0) rectangle (4.6,2.0);\n"
    comp = [(0.25, 0.35, 0.3, 0.2), (0.6, 1.55, -0.25, 0.25), (0.85, 0.85, 0.3, -0.2), (0.3, 1.15, -0.15, 0.3), (0.95, 1.35, 0.25, 0.2)]
    s += molecules(comp, ox=3.4)
    s += "\\node[leg,anchor=north,align=center] at (4.0,-0.15) {volume divisé\\\\par $2$ : chocs\\\\plus fréquents};\n"
    # 3) même volume, température plus élevée : vitesses plus grandes
    s += "\\draw[paroi] (5.6,0) rectangle (8.0,2.0);\n"
    chaud = [(x, y, 1.8 * dx, 1.8 * dy) for x, y, dx, dy in ref]
    s += molecules(chaud, ox=5.6)
    s += "\\node[leg,anchor=north,align=center] at (6.8,-0.15) {température plus\\\\élevée : chocs\\\\plus violents};\n"
    s += "\\node[legO,anchor=south] at (4.0,2.15) {flèches : vitesses des molécules};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chocs"] = _chocs()

# ---------------------------------------------------------------------- cours : échelles Celsius et kelvin
def _kelvin():
    k = 0.0105                       # cm par degré
    s = "\\begin{tikzpicture}\n"
    for x in (0.0, 3.2):
        s += f"\\draw[otInk!70,line width=0.8pt] ({x},0) -- ({x},{(373.15) * k:.3f});\n"
    s += "\\node[legN,anchor=south] at (0,4.55) {kelvins};\n\\node[legO,anchor=south] at (3.2,4.55) {degrés Celsius};\n"
    for T, theta, nom in ((0.0, "-273{,}15", "zéro absolu"), (273.15, "0", "la glace fond"), (373.15, "100", "l’eau bout")):
        y = T * k
        s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,{y:.3f}) -- (3.2,{y:.3f});\n"
        s += f"\\draw[otInk!70,line width=0.7pt] (-0.1,{y:.3f}) -- (0.1,{y:.3f}) (3.1,{y:.3f}) -- (3.3,{y:.3f});\n"
        s += f"\\node[legN,anchor=east] at (-0.15,{y:.3f}) {{${str(T).replace('.', '{,}') if T else '0'}$ K}};\n"
        s += f"\\node[legO,anchor=west] at (3.35,{y:.3f}) {{${theta}\\ ^\\circ$C}};\n"
        s += f"\\node[legG,anchor=south] at (1.6,{y + 0.04:.3f}) {{{nom}}};\n"
    s += "\\node[legG,anchor=north,align=center] at (1.6,-0.35) {$T = \\theta + 273{,}15$ : les écarts sont les mêmes,\\\\seule l’origine change};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_kelvin"] = _kelvin()

# ---------------------------------------------------------------------- cours : écart au gaz parfait (diazote à 0 °C)
FIGURES["c_Z"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=430, ymin=0.9, ymax=1.32,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,100,...,400}, ytick={0.9,1.0,...,1.3}, yticklabel style={/pgf/number format/fixed,/pgf/number format/fixed zerofill,/pgf/number format/precision=1,/pgf/number format/use comma},
  xlabel={$p$ (bar)}, ylabel={$Z$}, clip=false]
\addplot[otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2.5pt,domain=0:430] {1};
\addplot[otNavy,line width=1.0pt,mark=*,mark size=2.0pt] coordinates {(1,1.00) (50,0.98) (100,0.98) (200,1.04) (400,1.26)};
\node[legV,anchor=north east] at (axis cs:425,0.985) {gaz parfait : $Z = 1$};
\node[legN,anchor=north west,align=left] at (axis cs:15,1.31) {diazote réel :\\écart de $26~\%$ à $400$ bar};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 5 : masse volumique de l'air en altitude (corrigé)
def _rho():
    k = 2.8                          # cm par kg/m³
    s = "\\begin{tikzpicture}\n"
    for i, (nom, rho) in enumerate((("niveau de la mer", 1.21), ("mont Blanc", 0.91), ("Everest", 0.45))):
        y = -0.75 * i
        s += f"\\fill[otNavy!{55 - 12 * i}] (0,{y - 0.25:.3f}) rectangle ({rho * k:.3f},{y + 0.25:.3f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.3f}) {{{nom}}};\n"
        s += f"\\node[legN,anchor=west] at ({rho * k + 0.08:.3f},{y:.3f}) {{${str(rho).replace('.', '{,}')}$ kg/m$^3$}};\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,0.4) -- (0,-1.9);\n"
    s += "\\node[legG,anchor=north,align=center] at (1.6,-1.95) {masse volumique de l’air ; à l’Everest,\\\\$38~\\%$ de la valeur au niveau de la mer};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_rho_cor"] = _rho()

# ---------------------------------------------------------------------- exercice 7 : volume d'une même quantité d'air pendant la remontée (corrigé)
def _plongee():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!10] (0,0) rectangle (5.0,4.0);\n\\draw[otNavy!50,line width=0.6pt] (0,4.0) -- (5.0,4.0);\n"
    for prof, p, V in ((0, 1, 24), (10, 2, 12), (20, 3, 8), (30, 4, 6)):
        y = 4.0 - prof / 10 * 1.15
        r = 0.115 * V ** (1 / 3) * 1.6
        x = 3.0
        s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0,{y:.3f}) -- (1.9,{y:.3f});\n"
        s += f"\\node[legG,anchor=west] at (0.05,{y - 0.2:.3f}) {{${prof}$ m ; ${p}$ bar}};\n"
        cy = y - 0.05 - r if prof else y - 0.05 - r
        s += f"\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.6pt] ({x},{cy:.3f}) circle ({r:.3f});\n"
        s += f"\\node[legO,anchor=west] at ({x + r + 0.1:.3f},{cy:.3f}) {{${V}$ L}};\n"
    s += "\\node[legV,anchor=north,align=center] at (2.5,-0.1) {même quantité d’air, température constante :\\\\$p\\,V = 24$ bar$\\cdot$L ; de $30$ m à la surface,\\\\le volume est multiplié par $4$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_plongee_cor"] = _plongee()


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé
def _capteur(x, y):
    return (f"\\filldraw[fill=otRule!60,draw=otInk!70,line width=0.8pt,rounded corners=2pt] ({x},{y}) rectangle ({x + 1.6},{y + 1.0});\n"
            f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x + 0.2},{y + 0.45}) rectangle ({x + 1.4},{y + 0.85});\n"
            f"\\node[leg,anchor=south] at ({x + 0.8},{y + 1.05}) {{capteur de pression}};\n")


FIGURES["en6_mariotte"] = (r"""\begin{tikzpicture}
\fill[otNavy!5] (0,0) rectangle (3.0,1.4);
\draw[paroi] (-0.3,0.55) -- (0,0.55) -- (0,0) -- (4.6,0) (-0.3,0.85) -- (0,0.85) -- (0,1.4) -- (4.6,1.4);
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (3.0,0.04) rectangle (3.25,1.36);
\draw[otInk!70,line width=2.2pt] (3.25,0.7) -- (5.0,0.7);
\draw[otInk!70,line width=1.4pt] (5.0,0.25) -- (5.0,1.15);
\draw[otInk!60,line width=1.6pt] (-0.3,0.7) -- (-1.2,0.7) -- (-1.2,1.6);
""" + _capteur(-2.0, 1.6) + r"""\node[leg,anchor=north] at (1.5,-0.15) {air};
\node[leg,anchor=north] at (3.6,-0.15) {piston};
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (5.5,1.8) -- (4.6,1.8);
\node[legN,anchor=west] at (5.55,1.8) {poussée lente};
\end{tikzpicture}""")


def _ballon(x0, bain, titre):
    s = f"\\fill[{bain}] ({x0 - 1.2},0) rectangle ({x0 + 1.2},1.5);\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x0 - 1.25},1.9) -- ({x0 - 1.25},-0.05) -- ({x0 + 1.25},-0.05) -- ({x0 + 1.25},1.9);\n"
    s += f"\\filldraw[fill=white,draw=otNavy,line width=0.8pt] ({x0},0.75) circle (0.55);\n"
    s += f"\\draw[otNavy,line width=0.8pt] ({x0 - 0.1},1.28) -- ({x0 - 0.1},2.3) ({x0 + 0.1},1.28) -- ({x0 + 0.1},2.3);\n"
    s += f"\\node[legN] at ({x0},0.75) {{air}};\n"
    s += f"\\node[leg,anchor=north,align=center] at ({x0},-0.15) {{{titre}}};\n"
    return s


FIGURES["en10_ballon"] = ("\\begin{tikzpicture}\n" + _ballon(0, "cyan!12", "glace fondante\\\\$0$ °C")
                          + _ballon(3.4, "otOrange!18", "eau bouillante\\\\$100$ °C")
                          + "\\node[legG,anchor=south,align=center] at (1.7,2.35) {ballon de verre fermé,\\\\relié au capteur de pression};\n"
                          + "\\end{tikzpicture}")
