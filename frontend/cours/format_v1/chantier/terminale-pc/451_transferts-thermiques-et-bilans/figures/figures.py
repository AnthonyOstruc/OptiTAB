# -*- coding: utf-8 -*-
"""Figures de la notion « Transferts thermiques et bilans » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Courbes de refroidissement calculées (loi de Newton) ; corrigés en vert.
"""
from math import exp

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\colorlet{eau}{otNavy!12}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!65!black},
  fl/.style={line width=1.2pt,-{Stealth[length=2.6mm]}},
  ir/.style={red!65!black,line width=1.1pt,decorate,
    decoration={snake,amplitude=1.3pt,segment length=6pt,post length=2.6mm},-{Stealth[length=2.6mm]}},
  paroi/.style={otInk!70,line width=0.9pt},
  cote/.style={otMuted,line width=0.5pt,<->},
  guide/.style={otMuted,line width=0.4pt},
}
"""

FIGURES = {}


def nb(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}")


# ====================================================================== les trois modes
FIGURES["c_modes"] = r"""\begin{tikzpicture}
\fill[eau] (0,0.75) rectangle (2.6,2.2);
\draw[otNavy!45,line width=0.5pt] (0,2.2) -- (2.6,2.2);
\draw[paroi] (0,2.6) -- (0,0.6) -- (2.6,0.6) -- (2.6,2.6);
\fill[otInk!70] (0,0.6) rectangle (2.6,0.75);
\shade[left color=otOrange!80,right color=otOrange!10] (2.6,2.25) rectangle (4.6,2.45);
\draw[otInk!70,line width=0.7pt] (2.6,2.25) rectangle (4.6,2.45);
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (0.7,1.0) .. controls (0.2,1.5) .. (0.7,1.95);
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (0.8,1.95) .. controls (1.3,1.5) .. (0.85,1.05);
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.9,1.0) .. controls (2.4,1.5) .. (1.9,1.95);
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.8,1.95) .. controls (1.3,1.5) .. (1.75,1.05);
\foreach \x in {0.6,1.3,2.0}{\fill[otOrange!85!black] (\x-0.22,0) .. controls (\x-0.2,0.3) and (\x,0.35) .. (\x,0.5) .. controls (\x,0.35) and (\x+0.2,0.3) .. (\x+0.22,0) -- cycle;}
\draw[ir] (-0.15,0.2) -- (-1.3,0.95);
\node[legR,anchor=east] at (-1.35,1.0) {rayonnement};
\node[legN,anchor=north] at (1.3,-0.1) {convection dans l’eau ;\\flamme en dessous};
\node[legO,anchor=south] at (3.6,2.5) {conduction};
\node[legG,anchor=north] at (3.6,2.2) {manche};
\end{tikzpicture}"""


# ====================================================================== parois
def paroi(n1, n2, l1, l2, gauche, droite, profil=None):
    """Paroi à deux couches ; profil = (T gauche, T interface, T droite) pour le corrigé."""
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!70] (0,0) rectangle ({l1},2.8);\n"
    s += f"\\fill[otOrange!14] ({l1},0) rectangle ({l1 + l2},2.8);\n"
    s += f"\\draw[paroi] (0,0) rectangle ({l1 + l2},2.8);\n\\draw[paroi] ({l1},0) -- ({l1},2.8);\n"
    s += f"\\node[leg] at ({l1 / 2},0.9) {{{n1}}};\n"
    s += f"\\node[leg] at ({l1 + l2 / 2},0.9) {{{n2}}};\n"
    s += f"\\node[legN,anchor=east] at (-0.15,1.6) {{{gauche}}};\n"
    s += f"\\node[legN,anchor=west] at ({l1 + l2 + 0.15},1.6) {{{droite}}};\n"
    s += f"\\draw[otOrange!85!black,fl] (-0.9,-0.45) -- ({l1 + l2 + 0.9},-0.45);\n"
    s += f"\\node[legO,anchor=north] at ({(l1 + l2) / 2},-0.55) {{flux thermique $\\Phi$}};\n"
    if profil:
        y = [0.3 + 0.12 * T for T in profil]
        s += (f"\\draw[otGreenDark,line width=1.3pt] (0,{y[0]:.3f}) -- ({l1},{y[1]:.3f}) -- ({l1 + l2},{y[2]:.3f});\n"
              f"\\fill[otGreenDark] (0,{y[0]:.3f}) circle (1.8pt);\n"
              f"\\fill[otGreenDark] ({l1},{y[1]:.3f}) circle (1.8pt);\n"
              f"\\fill[otGreenDark] ({l1 + l2},{y[2]:.3f}) circle (1.8pt);\n")
        s += f"\\node[legV,anchor=south] at ({l1 / 2},2.85) {{$\\Delta T_1$\\\\$\\approx 0{{,}}8$ K}};\n"
        s += f"\\node[legV,anchor=south] at ({l1 + l2 / 2},2.85) {{$\\Delta T_2$\\\\$\\approx 11{{,}}2$ K}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_paroi"] = paroi(r"béton\\$\lambda_1$", r"isolant\\$\lambda_2$", 1.6, 1.6,
                           r"intérieur\\$T_1$", r"extérieur\\$T_2 < T_1$")
FIGURES["ex4_paroi"] = paroi(r"brique\\20 cm", r"poly-\\styrène\\12 cm", 1.8, 1.4,
                             r"intérieur\\18 °C", r"extérieur\\6 °C")
FIGURES["ex4_cor"] = paroi(r"brique", r"poly-\\styrène", 1.8, 1.4,
                           r"intérieur\\18 °C", r"extérieur\\6 °C", profil=(18, 17.2, 6))


# ====================================================================== courbes de Newton
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
C_N = r"otNavy,line width=1.3pt"

# cours : café, T0 = 80, Text = 20, tau = 15 min
FIGURES["c_newton"] = tikz(axe(
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=82, ymin=0, ymax=92, xtick={0,15,30,45,60,75}, "
    r"ytick={0,20,...,80}, xlabel={$t$ (min)}, ylabel={$T$ (°C)}",
    f"\\draw[{GUIDE_G}] (axis cs:0,20) -- (axis cs:82,20);\n"
    f"\\addplot[{C_N}, domain=0:80, samples=120] {{20+60*exp(-x/15)}};\n"
    f"\\draw[{GUIDE_V}] (axis cs:0,80) -- (axis cs:15,20);\n"
    f"\\draw[otGreenDark,line width=0.5pt] (axis cs:15,20) -- (axis cs:15,0);\n"
    r"\node[legV,anchor=north] at (axis cs:15,-11) {$\tau$};" "\n"
    r"\node[legG,anchor=north] at (axis cs:62,17) {$T_{\mathrm{ext}}$};" "\n"
    r"\node[legN,anchor=south west] at (axis cs:24,40) {$T(t)$};" "\n"
    r"\node[legV,anchor=west] at (axis cs:9,62) {tangente à l’origine};" "\n"))

# exercice 6 : T0 = 90, Text = 20, tau = 10 min
def courbe6(cor):
    corps = f"\\addplot[{C_N}, domain=0:60, samples=120] {{20+70*exp(-x/10)}};\n"
    if cor:
        y = 20 + 70 * exp(-1)
        corps += (f"\\draw[{GUIDE_G}] (axis cs:0,20) -- (axis cs:62,20);\n"
                  f"\\draw[otGreenDark,line width=1.0pt] (axis cs:0,90) -- (axis cs:10,20);\n"
                  f"\\draw[{GUIDE_V}] (axis cs:10,0) -- (axis cs:10,{y:.2f}) -- (axis cs:0,{y:.2f});\n"
                  f"\\fill[otGreenDark] (axis cs:10,{y:.2f}) circle (2.1pt);\n"
                  f"\\fill[otGreenDark] (axis cs:10,20) circle (2.1pt);\n"
                  r"\node[legV,anchor=west] at (axis cs:14,62) {$\tau = 10$ min ;\\$T(\tau) \approx 45{,}8$ °C};" "\n")
    return tikz(axe(
        r"width=6.6cm, height=4.6cm, xmin=0, xmax=62, ymin=0, ymax=100, xtick={0,10,...,60}, "
        r"ytick={0,20,...,100}, minor x tick num=1, minor y tick num=1, grid=both, "
        r"minor grid style={otRule!45,line width=0.25pt}, xlabel={$t$ (min)}, ylabel={$T$ (°C)}", corps))


FIGURES["ex6_courbe"] = courbe6(False)
FIGURES["ex6_cor"] = courbe6(True)


# exercice 12 : bouteille isotherme (tau = 24,9 h) et mug (tau = 0,5 h)
FIGURES["ex12_cor"] = tikz(axe(
    r"width=6.6cm, height=4.4cm, xmin=0, xmax=50, ymin=0, ymax=100, xtick={0,6,...,48}, "
    r"ytick={0,20,...,100}, xlabel={$t$ (h)}, ylabel={$T$ (°C)}",
    f"\\draw[{GUIDE_G}] (axis cs:0,20) -- (axis cs:50,20);\n"
    f"\\addplot[{C_N}, domain=0:48, samples=120] {{20+70*exp(-x/24.9)}};\n"
    f"\\addplot[otOrange!85!black, line width=1.1pt, dash pattern=on 3pt off 2pt, domain=0:4, samples=80] {{20+70*exp(-x/0.5)}};\n"
    r"\fill[otNavy] (axis cs:6,75) circle (2.1pt);" "\n"
    f"\\fill[otGreenDark] (axis cs:24,{20 + 70 * exp(-24 / 24.9):.2f}) circle (2.3pt);\n"
    f"\\node[legV,anchor=south west] at (axis cs:24.5,{20 + 70 * exp(-24 / 24.9) + 2:.2f}) {{24 h : 46,7 °C}};\n"
    r"\node[legN,anchor=south west] at (axis cs:7,77) {bouteille isotherme};" "\n"
    r"\node[legO,anchor=west] at (axis cs:4.5,32) {mug};" "\n"))


# ====================================================================== bilan de la Terre
FIGURES["c_terre"] = r"""\begin{tikzpicture}
\fill[otGreen!25] (0,0) rectangle (6,0.35);
\draw[otGreenDark!70,line width=0.6pt] (0,0.35) -- (6,0.35);
\node[legG,anchor=north] at (3,-0.05) {surface de la Terre (sans atmosphère)};
\draw[otOrange!85!black,fl] (0.4,3.3) -- (1.5,0.4);
\node[legO,anchor=east,align=right] at (0.55,2.0) {reçu\\340};
\draw[otOrange!85!black,fl,dash pattern=on 3pt off 2pt] (1.7,0.4) -- (2.8,3.3);
\node[legO,anchor=west,align=left] at (2.65,2.0) {réfléchi\\102 (30 \%)};
\draw[ir] (4.8,0.4) -- (4.8,3.3);
\node[legR,anchor=west,align=left] at (5.0,2.0) {émis\\(infrarouge)\\238};
\node[legG,anchor=south] at (3,3.6) {puissances moyennes en W·m$^{-2}$};
\node[legV,anchor=south] at (3.6,0.45) {absorbé : 238};
\end{tikzpicture}"""


# ====================================================================== exercice 9 : disque et sphère
FIGURES["ex9_disque"] = r"""\begin{tikzpicture}
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.9pt] (4,0) circle (1.0);
\draw[otNavy,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (4,0) ellipse (0.25 and 1.0);
\foreach \y in {-0.8,-0.4,0,0.4,0.8}{
  \pgfmathsetmacro{\xe}{4-sqrt(1-\y*\y)-0.06}
  \draw[otOrange!85!black,line width=0.9pt,-{Stealth[length=2mm]}] (0,\y) -- (\xe,\y);
}
\node[legO,anchor=south] at (1.4,1.0) {rayonnement solaire};
\node[legN,anchor=north] at (4,-1.1) {reçu sur le disque $\pi R_{\mathrm{T}}^2$ ;\\émis par la sphère $4\pi R_{\mathrm{T}}^2$};
\end{tikzpicture}"""


# ====================================================================== exercice 12 : bouteille isotherme
FIGURES["ex12_thermos"] = r"""\begin{tikzpicture}
\draw[paroi,rounded corners=8pt] (0,0) rectangle (2.2,3.6);
\fill[otOrange!22,rounded corners=4pt] (0.38,0.38) rectangle (1.82,2.6);
\draw[otMuted!80,line width=1.8pt,rounded corners=6pt] (0.32,3.3) -- (0.32,0.32) -- (1.88,0.32) -- (1.88,3.3);
\draw[otMuted!80,line width=1.8pt,rounded corners=7pt] (0.1,3.3) -- (0.1,0.1) -- (2.1,0.1) -- (2.1,3.3);
\filldraw[fill=otOrange!45,draw=otInk!70,line width=0.8pt] (0.45,3.15) rectangle (1.75,3.95);
\node[legO] at (1.1,1.5) {thé};
\draw[guide] (1.75,3.7) -- (2.75,3.7);
\node[leg,anchor=west] at (2.8,3.7) {bouchon isolant};
\draw[guide] (0.21,2.2) -- (-0.6,2.2);
\node[leg,anchor=east] at (-0.65,2.2) {vide};
\draw[guide] (2.1,1.2) -- (2.75,1.2);
\node[leg,anchor=west] at (2.8,1.2) {faces argentées};
\end{tikzpicture}"""


# ====================================================================== reprise du 2026-11-19
# ---------------------------------------------------------------------- cours : profil de température dans un mur isolé (béton 20 cm + laine 10 cm)
_Rb, _Rl = 0.20 / (1.75 * 10), 0.10 / (0.040 * 10)
_phi = 20 / (_Rb + _Rl)
_Tm = 20 - _Rb * _phi
FIGURES["c_mur"] = r"""\begin{tikzpicture}[x=1.6cm,y=0.13cm]
\fill[otRule!70] (0,0) rectangle (2,22);
\fill[otOrange!18] (2,0) rectangle (3,22);
\draw[otInk!60,line width=0.6pt] (0,0) rectangle (3,22) (2,0) -- (2,22);
\node[leg] at (1,-2.2) {béton $20$ cm};
\node[leg] at (2.5,-2.2) {laine $10$ cm};
\draw[otOrange!85!black,line width=1.4pt] (0,20) -- (2,""" + f"{_Tm:.3f}" + r""") -- (3,0);
\node[legO,anchor=east] at (-0.05,20) {$20~^\circ$C};
\node[legO,anchor=west] at (3.05,0) {$0~^\circ$C};
\node[legO,anchor=north east] at (1.95,""" + f"{_Tm - 1.6:.3f}" + r""") {$""" + f"{_Tm:.1f}".replace('.', '{,}') + r"""~^\circ$C};
\node[legN,align=center] at (1,10) {chute de\\$0{,}9~^\circ$C};
\node[legN,align=center,anchor=west] at (3.15,11) {chute de\\$19~^\circ$C\\dans l’isolant};
\node[legG,anchor=north] at (1.5,-4.4) {même flux dans les deux couches ; $\Delta T_i = R_i\,\Phi$};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 5 : refroidissement du thé (corrigé)
FIGURES["ex5_the_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=95, ymin=0, ymax=90,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,20,...,80}, ytick={0,20,...,80}, xlabel={$t$ (min)}, ylabel={$T$ ($^\circ$C)}, clip=false]
\addplot[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,domain=0:95] {20};
\addplot[otNavy,line width=1.3pt,domain=0:95,samples=80] {20+60*exp(-x/27.87)};
\addplot[only marks,mark=*,mark size=2.2pt,otGreenDark] coordinates {(20,49.27) (30.6,40)};
\node[legV,anchor=south west] at (axis cs:22,50) {$20$ min : $49{,}3~^\circ$C};
\node[legV,anchor=south west] at (axis cs:32,41) {$31$ min : $40~^\circ$C};
\node[legG,anchor=north east] at (axis cs:93,18) {pièce : $20~^\circ$C};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 10 : la maison sans chauffage, la nuit (corrigé)
FIGURES["ex10_maison_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=48, ymin=0, ymax=21,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,8,...,48}, ytick={0,5,...,20}, xlabel={$t$ (h)}, ylabel={$T$ ($^\circ$C)}, clip=false]
\addplot[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,domain=0:48] {5};
\addplot[otNavy,line width=1.3pt,domain=0:48,samples=80] {5+14*exp(-x/37.22)};
\addplot[only marks,mark=*,mark size=2.2pt,otGreenDark] coordinates {(8,16.29)};
\node[legV,anchor=south west] at (axis cs:9,16.6) {après $8$ h : $16{,}3~^\circ$C};
\node[legG,anchor=south east] at (axis cs:47,5.4) {extérieur : $5~^\circ$C};
\node[legN,anchor=south west] at (axis cs:26,13.5) {$\tau \approx 37$ h};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 11 (et cours) : modèle de l'atmosphère à une couche
FIGURES["ex11_couche_cor"] = r"""\begin{tikzpicture}
\fill[otNavy!10] (0,2.0) rectangle (6.4,2.7);
\node[legN,anchor=west] at (0.1,2.35) {atmosphère};
\fill[otRule!70] (0,0) rectangle (6.4,0.35);
\node[leg,anchor=west] at (0.1,0.17) {sol};
\draw[fl,otOrange!85!black] (2.2,3.8) -- (2.2,0.45);
\node[legO,anchor=west,align=left] at (2.3,3.45) {Soleil : $238$\\absorbés};
\draw[fl,red!65!black] (3.3,0.45) -- (3.3,1.9);
\node[legR,anchor=west] at (3.4,1.1) {sol : $476$};
\draw[fl,red!65!black] (5.0,2.8) -- (5.0,3.8);
\node[legR,anchor=west] at (5.1,3.3) {$238$};
\draw[fl,red!65!black] (5.0,1.9) -- (5.0,0.45);
\node[legR,anchor=west] at (5.1,1.1) {$238$};
\node[legG,anchor=north,align=center] at (3.2,-0.1) {en $\mathrm{W\cdot m^{-2}}$ : le sol reçoit $238 + 238 = 476$, il émet $476$ ;\\$\sigma T_{\text{sol}}^4 = 2 \times 238$, d’où $T_{\text{sol}} = 2^{1/4}\,T_{\mathrm{e}} \approx 303$ K};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit)
# Énoncé ex. 3 : le mur en briques seul, avec ses deux températures de surface, sans le sens du flux
FIGURES["en3_mur"] = (r"""\begin{tikzpicture}
\fill[otRule!70] (0,0) rectangle (1.8,2.8);
\draw[paroi] (0,0) rectangle (1.8,2.8);
\node[leg] at (0.9,1.4) {brique\\$\lambda = 0{,}84$\\W$\cdot$m$^{-1}\cdot$K$^{-1}$};
\node[legN,anchor=east] at (-0.15,1.6) {face intérieure\\18 °C};
\node[legN,anchor=west] at (1.95,1.6) {face extérieure\\6 °C};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,-0.3) -- (1.8,-0.3);
\node[legG,anchor=north] at (0.9,-0.35) {$e = 20$ cm};
\node[legG,anchor=south] at (0.9,2.85) {$S = 12$ m$^2$};
\end{tikzpicture}""")
