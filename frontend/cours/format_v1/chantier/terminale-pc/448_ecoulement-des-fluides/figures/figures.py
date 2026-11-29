# -*- coding: utf-8 -*-
"""Figures de la notion « Écoulement des fluides » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Eau en bleu clair, forces en orange, vitesses en bleu marine ; corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\colorlet{eau}{otNavy!12}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  paroi/.style={otInk!70,line width=0.9pt},
  cote/.style={otMuted,line width=0.5pt,<->},
}
"""

FIGURES = {}

# ====================================================================== cours : poussée d'Archimède
FIGURES["c_archimede"] = r"""\begin{tikzpicture}
\fill[eau] (-2.6,-2.4) rectangle (2.6,0.6);
\draw[otNavy!45,line width=0.5pt] (-2.6,0.6) -- (2.6,0.6);
\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.8pt] (-0.7,-1.6) rectangle (0.7,-0.2);
\foreach \x in {-0.45,0,0.45}{\draw[vecO,line width=0.8pt] (\x,0.25) -- (\x,-0.18);}
\foreach \x in {-0.45,0,0.45}{\draw[vecO,line width=0.8pt] (\x,-2.35) -- (\x,-1.62);}
\foreach \y in {-0.5,-1.3}{\draw[vecO,line width=0.8pt] (-1.25,\y) -- (-0.72,\y); \draw[vecO,line width=0.8pt] (1.25,\y) -- (0.72,\y);}
\node[legO,anchor=west,align=left] at (0.9,0.15) {forces faibles\\(peu profond)};
\node[legO,anchor=west,align=left] at (0.9,-2.0) {forces intenses\\(plus profond)};
\draw[otGreenDark,line width=1.4pt,-{Stealth[length=3mm]}] (0,-0.9) -- (0,0.9);
\node[legV,anchor=west] at (0.1,1.05) {$\vec{\Pi}$ : résultante, vers le haut};
\end{tikzpicture}"""


# ====================================================================== tube à section variable
def tube(venturi=False, colonnes=False, dh=None, vert=False, labels=True):
    s = "\\begin{tikzpicture}\n"
    haut = "(-3,0.8) -- (-1,0.8) -- (-0.3,0.45) -- (0.7,0.45) -- (1.4,0.8) -- (3,0.8)" if venturi else \
        "(-3,0.8) -- (-0.6,0.8) -- (0.2,0.45) -- (3,0.45)"
    bas = "(-3,-0.8) -- (-1,-0.8) -- (-0.3,-0.45) -- (0.7,-0.45) -- (1.4,-0.8) -- (3,-0.8)" if venturi else \
        "(-3,-0.8) -- (-0.6,-0.8) -- (0.2,-0.45) -- (3,-0.45)"
    s += f"\\fill[eau] {haut} -- {bas.replace('(-3,-0.8) -- ', '').split(' -- ')[-1]} -- " + " -- ".join(reversed(bas.split(" -- "))) + " -- cycle;\n" if False else ""
    pts_h = haut.split(" -- ")
    pts_b = bas.split(" -- ")
    s += "\\fill[eau] " + " -- ".join(pts_h) + " -- " + " -- ".join(reversed(pts_b)) + " -- cycle;\n"
    s += f"\\draw[paroi] {haut};\n\\draw[paroi] {bas};\n"
    if venturi:
        s += "\\draw[vecN] (-2.6,-0.12) -- (-1.9,-0.12) node[legN,anchor=south] {$\\vec{v}_1$};\n"
        s += "\\draw[vecN] (-0.15,-0.12) -- (0.65,-0.12) node[legN,anchor=south east] {$\\vec{v}_2$};\n"
        if labels:
            s += "\\node[leg,anchor=north] at (-2.0,-0.9) {section $S_1$};\n"
            s += "\\node[leg,anchor=north] at (0.2,-0.9) {section $S_2$};\n"
    else:
        s += "\\draw[vecN] (-2.6,-0.12) -- (-2.0,-0.12) node[legN,anchor=south] {$\\vec{v}_1$};\n"
        s += "\\draw[vecN] (1.0,-0.12) -- (2.6,-0.12) node[legN,anchor=south] {$\\vec{v}_2$};\n"
        s += "\\node[leg,anchor=north] at (-2.0,-0.9) {$S_1$ grande, $v_1$ faible};\n"
        s += "\\node[leg,anchor=north] at (1.8,-0.55) {$S_2$ petite, $v_2$ grande};\n"
    if colonnes:
        h1, h2 = 2.6, 2.6 - (dh if dh else 0.9)
        st = "otGreenDark" if vert else "otNavy"
        for x, h, n in ((-2.0, h1, "1"), (0.2, h2, "2")):
            s += f"\\fill[eau] ({x - 0.12},0.8) rectangle ({x + 0.12},{h});\n"
            s += f"\\draw[paroi,line width=0.7pt] ({x - 0.15},0.8) -- ({x - 0.15},3.2) ({x + 0.15},0.8) -- ({x + 0.15},3.2);\n" if x < 0 else \
                f"\\draw[paroi,line width=0.7pt] ({x - 0.15},0.45) -- ({x - 0.15},3.2) ({x + 0.15},0.45) -- ({x + 0.15},3.2);\n"
            s += f"\\draw[otNavy!50,line width=0.5pt] ({x - 0.12},{h}) -- ({x + 0.12},{h});\n"
            s += f"\\node[leg,anchor=south] at ({x},3.25) {{tube {n}}};\n"
        if dh is not None:
            s += f"\\draw[{st},line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-1.85,{h1}) -- (1.1,{h1});\n"
            s += f"\\draw[cote,draw={st}] (0.9,{h2}) -- (0.9,{h1});\n"
            s += f"\\node[{'legV' if vert else 'legN'},anchor=west] at (0.95,{(h1 + h2) / 2}) {{$\\Delta h$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_debit"] = tube(venturi=False)
FIGURES["c_venturi"] = tube(venturi=True, colonnes=True, dh=0.9)
FIGURES["ex4_venturi"] = tube(venturi=True, colonnes=True, dh=None)
FIGURES["ex4_cor"] = tube(venturi=True, colonnes=True, dh=0.9, vert=True)


# ====================================================================== exercice 5 : tonneau
FIGURES["ex5_tonneau"] = r"""\begin{tikzpicture}
\fill[eau] (0,0) rectangle (2.4,2.6);
\draw[otNavy!45,line width=0.5pt] (0,2.6) -- (2.4,2.6);
\draw[paroi] (0,3.0) -- (0,0) -- (2.4,0) -- (2.4,0.42) (2.4,0.58) -- (2.4,3.0);
\draw[otNavy,line width=1.2pt] (2.4,0.5) .. controls (3.2,0.5) and (3.7,0.1) .. (4.1,-0.6);
\fill[otInk] (1.2,2.6) circle (1.6pt); \node[leg,anchor=south] at (1.2,2.65) {A};
\fill[otInk] (2.4,0.5) circle (1.6pt); \node[leg,anchor=south west] at (2.45,0.55) {B};
\draw[cote] (-0.35,0.5) -- (-0.35,2.6); \node[legG,anchor=east] at (-0.4,1.55) {$h$};
\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.45,0.5) -- (0,0.5);
\draw[otInk!60,line width=0.5pt] (-1.2,-0.6) -- (4.6,-0.6);
\end{tikzpicture}"""


# ====================================================================== exercice 11 : tube de Pitot
FIGURES["ex11_pitot"] = r"""\begin{tikzpicture}
\filldraw[fill=otRule!50,draw=otInk!70,line width=0.8pt] (0,-0.25) -- (4.0,-0.25) -- (4.0,0.25) -- (0,0.25) arc[start angle=90,end angle=270,radius=0.25] -- cycle;
\fill[otInk] (-0.25,0) circle (1.6pt); \node[leg,anchor=south east] at (-0.3,0.05) {A};
\draw[otInk!70,line width=0.6pt] (1.8,0.25) -- (1.8,0.4) (2.0,0.25) -- (2.0,0.4);
\fill[otInk] (1.9,0.3) circle (1.6pt); \node[leg,anchor=south] at (1.9,0.45) {B};
\foreach \y in {-0.8,0.85,1.3}{\draw[otNavy!60,line width=0.6pt,-{Stealth[length=2mm]}] (-2.2,\y) -- (-1.2,\y);}
\node[legN,anchor=east] at (-2.25,1.05) {air};
\node[legG,anchor=north] at (2.0,-0.45) {vers le capteur de pression};
\end{tikzpicture}"""


# ====================================================================== exercice 12 : montgolfière
FIGURES["ex12_cor"] = r"""\begin{tikzpicture}
\filldraw[fill=otOrange!20,draw=otOrange!80!black,line width=0.8pt] (0,2.2) circle (1.5);
\draw[otInk!60,line width=0.6pt] (-0.9,1.0) -- (-0.35,-0.1) (0.9,1.0) -- (0.35,-0.1);
\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] (-0.4,-0.6) rectangle (0.4,-0.1);
\fill[otInk] (0,1.8) circle (1.6pt);
\node[leg,anchor=east] at (-0.12,1.8) {$G$};
\draw[vecV] (0,1.8) -- (0,3.7); \node[legV,anchor=south west] at (0.1,3.75) {$\vec{\Pi}$};
\draw[vecO] (0,1.8) -- (0,0.024); \node[legO,anchor=west] at (1.0,0.4) {$\vec{P}$ (enveloppe, nacelle,\\[-1pt] passagers et air chaud)};
\node[legG,anchor=north,align=center] at (0,-0.7) {$\Pi \approx 1{,}07\,P$ : décollage\\(flèches à l’échelle)};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-11
from math import sqrt as _sqrt


def _f(x):
    return f"{x:.3f}"


# cours : objet flottant (environ 90 % immergé, comme un iceberg)
FIGURES["c_flottaison"] = r"""\begin{tikzpicture}
\fill[eau] (-2.4,-2.1) rectangle (2.4,0);
\draw[otNavy!45,line width=0.5pt] (-2.4,0) -- (2.4,0);
\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (-0.8,-1.44) rectangle (0.8,0.16);
\fill[otInk] (0,-0.64) circle (1.6pt);
\node[leg,anchor=east] at (-0.1,-0.5) {$G$};
\draw[vecO] (0,-0.64) -- (0,-1.86);
\node[legO,anchor=east] at (-0.1,-1.72) {$\vec{P}$};
\draw[vecV] (0,-0.64) -- (0,0.58);
\node[legV,anchor=west] at (0.1,0.45) {$\vec{\Pi}$};
\node[legG,anchor=south west,align=left] at (1.0,0.12) {partie émergée\\environ $10\ \%$};
\node[legN,anchor=west,align=left] at (1.0,-0.9) {partie immergée\\environ $90\ \%$};
\end{tikzpicture}"""


# exercice 2 (corrigé) : couronne suspendue dans l'eau
FIGURES["ex2_cor"] = r"""\begin{tikzpicture}
\fill[eau] (-1.8,-1.9) rectangle (1.8,1.8);
\draw[otNavy!45,line width=0.5pt] (-1.8,1.8) -- (1.8,1.8);
\draw[paroi] (-1.8,2.2) -- (-1.8,-1.9) -- (1.8,-1.9) -- (1.8,2.2);
\draw[otInk!60,line width=0.7pt] (0,0.8) -- (0,2.9);
\node[legG,anchor=south] at (0,2.92) {vers la balance};
\filldraw[fill=otOrange!35,draw=otOrange!80!black,line width=0.7pt] (-1.0,-0.4) -- (1.0,-0.4) -- (1.1,0.8) -- (0.6,0.3) -- (0,0.8) -- (-0.6,0.3) -- (-1.1,0.8) -- cycle;
\fill[otInk] (0,0) circle (1.6pt);
\node[leg,anchor=east] at (-0.12,0) {$G$};
\fill[otNavy] (0,0.8) circle (1.6pt);
\node[legN,anchor=east] at (-0.1,0.98) {$A$};
\draw[vecN] (0,0.8) -- (0,2.21);
\node[legN,anchor=west] at (0.12,1.55) {$\vec{T}$};
\draw[vecV] (0,0) -- (0,0.45);
\node[legV,anchor=west] at (0.12,0.12) {$\vec{\Pi}$};
\draw[vecO] (0,0) -- (0,-1.5);
\node[legO,anchor=west] at (0.12,-1.1) {$\vec{P}$};
\node[legG,anchor=north,align=center] at (0,-2.0) {$\vec{P}$ et $\vec{\Pi}$ en $G$, $\vec{T}$ au point d’attache $A$ ;\\$T \approx 0{,}94\,P$ ; $\vec{\Pi}$ agrandie (en réalité $\Pi \approx 0{,}06\,P$)};
\end{tikzpicture}"""


# exercice 6 (corrigé) : ballon-sonde au lâcher, forces à l'échelle (0,025 cm par newton)
FIGURES["ex6_cor"] = r"""\begin{tikzpicture}
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.8pt] (0,1.6) circle (1.0);
\draw[otInk!60,line width=0.6pt] (0,0.6) -- (0,-0.2);
\filldraw[fill=otRule!70,draw=otInk!70,line width=0.6pt] (-0.25,-0.55) rectangle (0.25,-0.2);
\fill[otInk] (0,1.6) circle (1.6pt);
\node[leg,anchor=east] at (-0.12,1.55) {$G$};
\draw[vecV] (0,1.6) -- (0,3.07);
\node[legV,anchor=east] at (-0.12,2.9) {$\vec{\Pi}$};
\draw[vecO] (0,1.6) -- (0,0.9);
\node[legO,anchor=west] at (0.12,1.05) {$\vec{P}$};
\node[legG,anchor=north] at (0,-0.65) {$\Pi \approx 2{,}1\,P$ : le ballon s’élève};
\end{tikzpicture}"""


# exercice 8 (corrigé) : hauteur d'eau en fonction du temps (solution exacte de Torricelli)
def vidange():
    T = 0.50 / 2.0e-4 * _sqrt(2 * 1.0 / 9.81)
    ex, ey = 0.005, 3.0
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (6.35,0) node[legG,anchor=west] {$t$ (s)};\n"
    s += "\\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,3.4) node[legG,anchor=south] {$h$ (m)};\n"
    for y, txt in ((0.5, "0,5"), (1.0, "1,0")):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{_f(y * ey)}) -- (-0.08,{_f(y * ey)});\n"
        s += f"\\node[legG,anchor=east] at (-0.1,{_f(y * ey)}) {{{txt}}};\n"
    pts = " ".join(f"({_f(t * ex)},{_f((1 - t / T) ** 2 * ey)})" for t in [T * i / 60 for i in range(61)])
    s += f"\\draw[otGreenDark,line width=1.2pt] plot[smooth] coordinates {{{pts}}};\n"
    t_m = T * (1 - _sqrt(0.5))
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,{_f(0.5 * ey)}) -- ({_f(t_m * ex)},{_f(0.5 * ey)}) -- ({_f(t_m * ex)},0);\n"
    s += f"\\fill[otGreenDark] ({_f(t_m * ex)},{_f(0.5 * ey)}) circle (2pt);\n"
    s += f"\\node[legV,anchor=north] at ({_f(t_m * ex)},-0.1) {{$331$}};\n"
    s += f"\\fill[otGreenDark] ({_f(T * ex)},0) circle (2pt);\n"
    s += f"\\node[legV,anchor=north] at ({_f(T * ex)},-0.1) {{$1\\,129$}};\n"
    s += f"\\node[legV,anchor=south west] at ({_f(t_m * ex + 0.15)},{_f(0.5 * ey + 0.1)}) {{moitié vidée en $331$ s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = vidange()


# ====================================================================== reprise du 2026-11-19
from math import sqrt as _sqrt


def _f(x):
    return f"{x:.3f}"


# ---------------------------------------------------------------------- cours : le rocher pesé dans l'air puis dans l'eau
def _dynamometre():
    s = "\\begin{tikzpicture}\n"
    for X, eau, val in ((0.0, False, "294"), (3.6, True, "177")):
        s += f"\\draw[otInk!70,line width=0.9pt] ({_f(X - 0.6)},4.2) -- ({_f(X + 0.6)},4.2);\n"
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=2pt] ({_f(X - 0.22)},2.9) rectangle ({_f(X + 0.22)},4.2);\n"
        s += f"\\node[leg,anchor=west] at ({_f(X + 0.3)},3.55) {{${val}$ N}};\n"
        s += f"\\draw[otInk!70,line width=0.8pt] ({_f(X)},2.9) -- ({_f(X)},2.15);\n"
        if eau:
            s += f"\\fill[eau] ({_f(X - 1.1)},0) rectangle ({_f(X + 1.1)},2.4);\n"
            s += f"\\draw[otNavy!45,line width=0.5pt] ({_f(X - 1.1)},2.4) -- ({_f(X + 1.1)},2.4);\n"
            s += f"\\draw[paroi] ({_f(X - 1.1)},2.7) -- ({_f(X - 1.1)},0) -- ({_f(X + 1.1)},0) -- ({_f(X + 1.1)},2.7);\n"
        s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.7pt] ({_f(X - 0.45)},1.2) -- ({_f(X - 0.3)},2.15) -- ({_f(X + 0.35)},2.15) -- ({_f(X + 0.5)},1.35) -- ({_f(X + 0.2)},0.95) -- cycle;\n"
    s += "\\node[leg,anchor=north,align=center] at (0,0.75) {dans l’air :\\\\le poids};\n"
    s += "\\node[legV,anchor=west,align=left] at (4.85,1.4) {poids apparent :\\\\$P - \\Pi$};\n"
    s += "\\node[legG,anchor=north] at (1.8,-0.3) {rocher de $30$ kg : $P \\approx 294$ N et $\\Pi \\approx 118$ N};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_dynamometre"] = _dynamometre()

# ---------------------------------------------------------------------- cours : pourquoi un avion vole
FIGURES["c_aile"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.8pt,fill=otRule!60] (0,0) .. controls (0.4,0.62) and (2.2,0.66) .. (4.2,-0.12) .. controls (2.4,0.12) and (0.6,-0.18) .. (0,0) -- cycle;
\foreach \y/\c in {1.15/0.45, 0.85/0.6}{
  \draw[otNavy!70,line width=0.7pt,-{Stealth[length=2mm]}] (-1.3,\y) .. controls (0.4,\y+\c*0.75) and (2.6,\y+\c*0.7) .. (5.4,\y-0.55);}
\foreach \y in {-0.55,-0.95}{
  \draw[otNavy!70,line width=0.7pt,-{Stealth[length=2mm]}] (-1.3,\y) .. controls (0.6,\y-0.05) and (2.8,\y+0.05) .. (5.4,\y-0.45);}
\draw[vecV,line width=1.4pt] (2.0,0.45) -- (2.0,2.2);
\node[legV,anchor=south] at (2.0,2.25) {portance};
\node[legN,anchor=north] at (2.05,-1.6) {dessus : air plus rapide, pression plus faible ;};
\node[legN,anchor=north] at (2.05,-2.05) {dessous : air plus lent, pression plus forte};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 3 : le tuyau et la buse (corrigé)
FIGURES["ex3_buse_cor"] = r"""\begin{tikzpicture}
\fill[eau] (0,0) rectangle (2.6,1.0);
\fill[eau] (2.6,0) -- (3.2,0.375) -- (3.2,0.625) -- (2.6,1.0) -- cycle;
\draw[paroi] (0,1.0) -- (2.6,1.0) -- (3.2,0.625) (0,0) -- (2.6,0) -- (3.2,0.375);
\draw[vecN] (0.4,0.5) -- (0.75,0.5);
\draw[otNavy!40,line width=2.5pt] (3.2,0.5) -- (5.6,0.5);
\draw[vecN] (3.3,0.5) -- (5.7,0.5); \node[legN,anchor=south] at (4.5,0.62) {$v_2 = 16$ m/s};
\node[legN,anchor=north] at (1.1,-0.1) {$d_1 = 2{,}0$ cm ; $v_1 = 1{,}0$ m/s};
\node[legG,anchor=north west] at (3.3,-0.1) {$d_2 = 5{,}0$ mm};
\node[legV,anchor=north,align=center] at (2.6,-0.6) {même débit : section divisée par $16$,\\vitesse multipliée par $16$};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 5 : jets issus de trous à différentes hauteurs (corrigé)
def _jets():
    H, k = 1.30, 2.6                 # hauteur d'eau (m) ; cm par mètre
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[eau] (0,0) rectangle (1.6,{_f(H * k)});\n"
    s += f"\\draw[otNavy!45,line width=0.5pt] (0,{_f(H * k)}) -- (1.6,{_f(H * k)});\n"
    s += f"\\draw[paroi] (0,{_f(H * k + 0.3)}) -- (0,0) -- (1.6,0) -- (1.6,{_f(H * k + 0.3)});\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.4,0) -- (5.6,0);\n"
    styles = {0.30: "otNavy!60", 0.65: "otGreenDark", 1.00: "otNavy!60"}
    for y, col in styles.items():
        v = _sqrt(2 * 9.81 * (H - y))
        T = _sqrt(2 * y / 9.81)
        pts = " ".join(f"({_f(1.6 + v * t * k)},{_f((y - 4.905 * t * t) * k)})" for t in [T * i / 20 for i in range(21)])
        s += f"\\draw[{col},line width=1.1pt] plot[smooth] coordinates {{{pts}}};\n"
        s += f"\\fill[otInk] (1.6,{_f(y * k)}) circle (1.5pt);\n"
        xp = 2 * _sqrt((H - y) * y)
        s += f"\\fill[{col}] ({_f(1.6 + xp * k)},0) circle (1.8pt);\n"
    s += f"\\node[legV,anchor=north west] at ({_f(1.6 + 1.30 * k - 0.05)},-0.1) {{$1{{,}}30$ m}};\n"
    s += f"\\node[legN,anchor=north east] at ({_f(1.6 + 1.095 * k + 0.05)},-0.1) {{$1{{,}}10$ m}};\n"
    s += f"\\node[legV,anchor=south west,align=left] at (1.9,{_f(H * k + 0.05)}) {{trou à mi-hauteur : jet le plus long ;\\\\trous à $0{{,}}30$ m et à $1{{,}}00$ m :\\\\même portée}};\n"
    s += f"\\draw[cote] (-0.3,0) -- (-0.3,{_f(H * k)}); \\node[legG,anchor=east] at (-0.35,{_f(H * k / 2)}) {{$H$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_jets_cor"] = _jets()

# ---------------------------------------------------------------------- exercice 7 : l'artère rétrécie (corrigé)
FIGURES["ex7_artere_cor"] = r"""\begin{tikzpicture}
\fill[otOrange!12] (0,0) rectangle (6.0,1.4);
\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (2.0,1.4) .. controls (2.6,0.95) and (3.4,0.95) .. (4.0,1.4) -- cycle;
\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (2.0,0) .. controls (2.6,0.45) and (3.4,0.45) .. (4.0,0) -- cycle;
\draw[paroi] (0,1.4) -- (6.0,1.4) (0,0) -- (6.0,0);
\draw[vecN] (0.1,0.7) -- (0.55,0.7); \node[legN,anchor=west] at (0.58,0.7) {$v_1 = 0{,}30$ m/s};
\draw[vecN] (2.75,0.7) -- (4.55,0.7); \node[legN,anchor=west] at (4.58,0.7) {$v_2 = 1{,}2$ m/s};
\node[legG,anchor=south] at (3.0,1.5) {plaque d’athérome};
\node[legV,anchor=north,align=center] at (3.0,-0.1) {diamètre divisé par $2$ : section divisée par $4$ ;\\pression plus basse de $716$ Pa ($5{,}4$ mmHg)};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 10 : le château d'eau (corrigé)
FIGURES["ex10_chateau_cor"] = r"""\begin{tikzpicture}
\fill[eau] (-0.9,4.6) rectangle (0.9,5.4);
\draw[otNavy!45,line width=0.5pt] (-0.9,5.4) -- (0.9,5.4);
\draw[paroi] (-0.9,5.7) -- (-0.9,4.6) -- (0.9,4.6) -- (0.9,5.7);
\draw[paroi] (-0.5,4.6) -- (-0.7,0.6) (0.5,4.6) -- (0.7,0.6);
\fill[eau] (-0.06,0.35) rectangle (0.06,4.6) (0.06,0.29) rectangle (2.6,0.41);
\draw[otNavy!60,line width=0.5pt] (-0.06,4.6) -- (-0.06,0.41) -- (2.6,0.41) (0.06,4.6) -- (0.06,0.29) -- (2.6,0.29);
\draw[otInk!70,line width=0.7pt] (2.6,0.15) -- (2.6,0.55);
\node[leg,anchor=west] at (2.7,0.35) {robinet};
\draw[cote] (1.4,0.35) -- (1.4,5.4); \node[legG,anchor=west] at (1.45,1.6) {$h = 30$ m};
\node[legN,anchor=west,align=left] at (2.3,4.85) {robinet fermé :\\$p = p_{\mathrm{atm}} + \rho\,g\,h$\\$\approx 3{,}96 \times 10^{5}$ Pa};
\node[legV,anchor=west,align=left] at (2.3,3.3) {robinet ouvert,\\sans frottement :\\$v = \sqrt{2\,g\,h} \approx 24$ m/s};
\draw[otInk!60,line width=0.6pt] (-1.4,0) -- (3.6,0);
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé (sans les résultats)
FIGURES["en1_cube"] = r"""\begin{tikzpicture}
\fill[eau] (-2.6,-2.4) rectangle (2.6,0.6);
\draw[otNavy!45,line width=0.5pt] (-2.6,0.6) -- (2.6,0.6);
\node[legN,anchor=south east] at (2.6,0.62) {surface de l’eau};
\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.8pt] (-0.7,-1.6) rectangle (0.7,-0.2);
\draw[otMuted,line width=0.45pt] (0.7,-0.2) -- (1.2,0.05); \node[leg,anchor=west] at (1.25,0.05) {face supérieure};
\draw[otMuted,line width=0.45pt] (0.7,-1.6) -- (1.2,-1.85); \node[leg,anchor=west] at (1.25,-1.85) {face inférieure};
\draw[cote] (-1.0,-1.6) -- (-1.0,-0.2); \node[legG,anchor=east] at (-1.05,-0.9) {$a = 10$ cm};
\end{tikzpicture}"""

FIGURES["en3_buse"] = r"""\begin{tikzpicture}
\fill[eau] (0,0) rectangle (2.6,1.0);
\fill[eau] (2.6,0) -- (3.2,0.375) -- (3.2,0.625) -- (2.6,1.0) -- cycle;
\draw[paroi] (0,1.0) -- (2.6,1.0) -- (3.2,0.625) (0,0) -- (2.6,0) -- (3.2,0.375);
\draw[vecN] (0.4,0.5) -- (0.75,0.5);
\node[legN,anchor=north] at (1.1,-0.1) {tuyau : $d_1 = 2{,}0$ cm ; $v_1 = 1{,}0$ m/s};
\node[legG,anchor=south west] at (3.0,0.75) {buse : $d_2 = 5{,}0$ mm};
\end{tikzpicture}"""

FIGURES["en7_artere"] = r"""\begin{tikzpicture}
\fill[otOrange!12] (0,0) rectangle (6.0,1.4);
\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (2.0,1.4) .. controls (2.6,0.95) and (3.4,0.95) .. (4.0,1.4) -- cycle;
\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (2.0,0) .. controls (2.6,0.45) and (3.4,0.45) .. (4.0,0) -- cycle;
\draw[paroi] (0,1.4) -- (6.0,1.4) (0,0) -- (6.0,0);
\draw[vecN] (0.1,0.7) -- (0.55,0.7); \node[legN,anchor=west] at (0.58,0.7) {$v_1 = 0{,}30$ m/s};
\node[legG,anchor=south] at (3.0,1.5) {plaque d’athérome};
\node[legG,anchor=north] at (3.0,-0.1) {zone rétrécie : diamètre divisé par $2$};
\end{tikzpicture}"""

FIGURES["en10_chateau"] = r"""\begin{tikzpicture}
\fill[eau] (-0.9,4.6) rectangle (0.9,5.4);
\draw[otNavy!45,line width=0.5pt] (-0.9,5.4) -- (0.9,5.4);
\draw[paroi] (-0.9,5.7) -- (-0.9,4.6) -- (0.9,4.6) -- (0.9,5.7);
\draw[paroi] (-0.5,4.6) -- (-0.7,0.6) (0.5,4.6) -- (0.7,0.6);
\fill[eau] (-0.06,0.35) rectangle (0.06,4.6) (0.06,0.29) rectangle (2.6,0.41);
\draw[otNavy!60,line width=0.5pt] (-0.06,4.6) -- (-0.06,0.41) -- (2.6,0.41) (0.06,4.6) -- (0.06,0.29) -- (2.6,0.29);
\draw[otInk!70,line width=0.7pt] (2.6,0.15) -- (2.6,0.55);
\node[leg,anchor=west] at (2.7,0.35) {robinet};
\draw[cote] (1.4,0.35) -- (1.4,5.4); \node[legG,anchor=west] at (1.45,2.8) {$h = 30$ m};
\node[legN,anchor=east] at (-1.0,5.4) {surface de l’eau};
\draw[otInk!60,line width=0.6pt] (-1.4,0) -- (3.6,0);
\end{tikzpicture}"""
