# -*- coding: utf-8 -*-
"""Figures de la notion « Circuit RC et capteurs capacitifs » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Courbes de charge et de décharge calculées ; tensions en bleu marine, intensités en orange ; corrigés en vert.
"""
from math import exp

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  fil/.style={otInk!80,line width=0.8pt},
  fltension/.style={otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flcourant/.style={otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}},
  armature/.style={otInk!85,line width=2.2pt},
}
"""

FIGURES = {}


# ====================================================================== condensateur
FIGURES["c_condensateur"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (0.15,0) rectangle (1.05,2.2);
\fill[otInk!75] (0,0) rectangle (0.15,2.2);
\fill[otInk!75] (1.05,0) rectangle (1.2,2.2);
\foreach \y in {0.3,0.75,1.2,1.65,2.0}{\node[legO,font=\otMedium\fontsize{10}{11}\selectfont] at (-0.25,\y) {$+$};}
\foreach \y in {0.3,0.75,1.2,1.65,2.0}{\node[legN,font=\otMedium\fontsize{10}{11}\selectfont] at (1.45,\y) {$-$};}
\node[leg,anchor=south east] at (0.2,2.25) {$A$ : $+q$};
\node[leg,anchor=south west] at (1.0,2.25) {$B$ : $-q$};
\node[legG,anchor=north] at (0.6,-0.1) {isolant};
\draw[fil] (2.6,1.1) -- (3.4,1.1);
\draw[armature] (3.4,0.65) -- (3.4,1.55);
\draw[armature] (3.7,0.65) -- (3.7,1.55);
\draw[fil] (3.7,1.1) -- (4.5,1.1);
\draw[flcourant] (2.65,1.35) -- (3.15,1.35);
\node[legO,anchor=south] at (2.9,1.4) {$i$};
\draw[fltension] (4.3,0.35) -- (2.8,0.35);
\node[legN,anchor=north] at (3.55,0.3) {$u_{AB}$};
\node[leg,anchor=south] at (3.4,1.6) {$A$};
\node[leg,anchor=south] at (3.7,1.6) {$B$};
\node[legG,anchor=north] at (3.55,-0.1) {symbole};
\end{tikzpicture}"""


# ====================================================================== courbes
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"

FIGURES["c_charge"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=6.3, ymin=0, ymax=5.8, xtick={1,2,...,6}, "
    r"xticklabels={$\tau$,$2\tau$,$3\tau$,$4\tau$,$5\tau$,$6\tau$}, ytick={1.85,3.16,5}, "
    r"yticklabels={$0{,}37E$,$0{,}63E$,$E$}, xlabel={$t$}, ylabel={$u$}",
    f"\\draw[{GUIDE_G}] (axis cs:0,5) -- (axis cs:6.3,5);\n"
    r"\addplot[otNavy,line width=1.3pt,domain=0:6.2,samples=120] {5*(1-exp(-x))};" "\n"
    r"\addplot[otOrange!85!black,line width=1.3pt,domain=0:6.2,samples=120] {5*exp(-x)};" "\n"
    f"\\draw[{GUIDE_V}] (axis cs:0,0) -- (axis cs:1,5);\n"
    f"\\draw[otMuted,line width=0.5pt] (axis cs:1,0) -- (axis cs:1,3.16);\n"
    f"\\fill[otNavy] (axis cs:1,3.16) circle (2pt);\n\\fill[otOrange!85!black] (axis cs:1,1.84) circle (2pt);\n"
    r"\node[legN,anchor=south west] at (axis cs:2.6,4.0) {charge};" "\n"
    r"\node[legO,anchor=south west] at (axis cs:2.6,0.55) {décharge};" "\n"
    r"\node[legV,anchor=west] at (axis cs:1.15,5.35) {tangente à l’origine};" "\n"))


def courbe4(cor):
    corps = r"\addplot[otNavy,line width=1.3pt,domain=0:3,samples=120] {5*(1-exp(-x/0.47))};" "\n"
    if cor:
        y = 5 * (1 - exp(-1))
        corps += (f"\\draw[{GUIDE_G}] (axis cs:0,5) -- (axis cs:3.1,5);\n"
                  f"\\draw[otGreenDark,line width=1.0pt] (axis cs:0,0) -- (axis cs:0.47,5);\n"
                  f"\\draw[{GUIDE_V}] (axis cs:0,{y:.3f}) -- (axis cs:0.47,{y:.3f}) -- (axis cs:0.47,0);\n"
                  f"\\fill[otGreenDark] (axis cs:0.47,{y:.3f}) circle (2.1pt);\n"
                  f"\\fill[otGreenDark] (axis cs:0.47,5) circle (2.1pt);\n"
                  r"\node[legV,anchor=north west] at (axis cs:0.6,2.6) {$\tau \approx 0{,}47$ s};" "\n")
    return tikz(axe(
        r"width=6.6cm, height=4.4cm, xmin=0, xmax=3.1, ymin=0, ymax=5.6, xtick={0,0.5,...,3}, "
        r"ytick={0,1,...,5}, minor x tick num=4, minor y tick num=1, grid=both, "
        r"minor grid style={otRule!45,line width=0.25pt}, xticklabel style={/pgf/number format/fixed}, "
        r"xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps))


FIGURES["ex4_courbe"] = courbe4(False)
FIGURES["ex4_cor"] = courbe4(True)

FIGURES["ex7_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=52, ymin=0, ymax=1.12, xtick={0,10,...,50}, "
    r"ytick={0.63,1}, yticklabels={$0{,}63E$,$E$}, xlabel={$t$ ($\mu$s)}, ylabel={$u$}",
    f"\\draw[{GUIDE_G}] (axis cs:0,0.632) -- (axis cs:52,0.632);\n"
    r"\addplot[otNavy,line width=1.3pt,domain=0:50,samples=120] {1-exp(-x/10)};" "\n"
    r"\addplot[otOrange!85!black,line width=1.3pt,domain=0:50,samples=120] {1-exp(-x/15)};" "\n"
    r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:12,0) -- (axis cs:12,0.95);" "\n"
    r"\fill[otNavy] (axis cs:10,0.632) circle (2pt);" "\n"
    r"\fill[otOrange!85!black] (axis cs:15,0.632) circle (2pt);" "\n"
    r"\node[legV,anchor=south west] at (axis cs:12.5,1.0) {seuil 12 $\mu$s};" "\n"
    r"\node[legN,anchor=north west,align=left] at (axis cs:0.8,1.0) {repos :\\10 $\mu$s};" "\n"
    r"\node[legO,anchor=north west] at (axis cs:22,0.62) {doigt : 15 $\mu$s};" "\n"))

FIGURES["ex8_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=16, ymin=0, ymax=10, xtick={0,2,...,16}, "
    r"ytick={0,1,3,5,7,9}, xlabel={$t$ (s)}, ylabel={$u$ (V)}",
    r"\addplot[otNavy,line width=1.3pt,domain=0:15.5,samples=120] {9*exp(-x/4.7)};" "\n"
    f"\\draw[{GUIDE_G}] (axis cs:0,1) -- (axis cs:16,1);\n"
    f"\\draw[{GUIDE_V}] (axis cs:10.33,1) -- (axis cs:10.33,0);\n"
    r"\fill[otGreenDark] (axis cs:10.33,1) circle (2.2pt);" "\n"
    r"\node[legV,anchor=south west] at (axis cs:10.5,1.1) {10,3 s};" "\n"))

FIGURES["ex9_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=5.4, ymin=-0.14, ymax=0.03, xtick={1,2,...,5}, "
    r"xticklabels={$\tau$,$2\tau$,$3\tau$,$4\tau$,$5\tau$}, ytick={-0.12,-0.08,-0.04}, "
    r"yticklabel style={/pgf/number format/fixed}, xlabel={$t$}, ylabel={$i$ (A)}, "
    r"axis x line=top, axis y line=left, xticklabel style={anchor=south,yshift=2.5pt}, "
    r"every axis x label/.style={at={(current axis.north east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
    r"every axis y label/.style={at={(current axis.north west)},anchor=south east,xshift=-4pt,yshift=2pt,font=\normalsize,text=otMuted}",
    r"\addplot[otOrange!85!black,line width=1.3pt,domain=0:5.3,samples=120] {-0.12*exp(-x)};" "\n"
    r"\fill[otOrange!85!black] (axis cs:0,-0.12) circle (2.2pt);" "\n"
    r"\node[legO,anchor=west] at (axis cs:0.15,-0.125) {$i(0) = -\frac{E}{R} = -0{,}12$ A};" "\n"))

FIGURES["ex12_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=6.3, ymin=0, ymax=340, xtick={0,1,...,6}, "
    r"ytick={0,100,200,300}, xlabel={$t$ (s)}, ylabel={$u$ (V)}",
    r"\addplot[otNavy,line width=1.3pt,domain=0:6.2,samples=120] {300*(1-exp(-x))};" "\n"
    f"\\draw[{GUIDE_V}] (axis cs:5,0) -- (axis cs:5,{300 * (1 - exp(-5)):.1f});\n"
    r"\node[legV,anchor=north west] at (axis cs:5.05,250) {$5\tau$ : rechargé};" "\n"
    r"\node[legN,anchor=north west] at (axis cs:1.3,150) {recharge, $\tau_2 = 1{,}0$ s};" "\n"))


# ====================================================================== exercice 3 : circuit RC
FIGURES["ex3_circuit"] = r"""\begin{tikzpicture}
\draw[fil] (0,0) -- (0,1.05);
\draw[otInk!85,line width=2.2pt] (-0.18,1.05) -- (0.18,1.05);
\draw[otInk!85,line width=1.0pt] (-0.35,1.3) -- (0.35,1.3);
\draw[fil] (0,1.3) -- (0,2.4) -- (1.0,2.4);
\fill[otInk] (1.0,2.4) circle (1.4pt);
\draw[fil] (1.0,2.4) -- (1.5,2.72);
\fill[otInk] (1.6,2.4) circle (1.4pt);
\node[leg,anchor=south] at (1.25,2.75) {$K$};
\draw[fil] (1.6,2.4) -- (2.1,2.4);
\filldraw[fill=white,draw=otInk!85,line width=0.9pt] (2.1,2.24) rectangle (3.1,2.56);
\node[leg,anchor=south] at (2.6,2.6) {$R$};
\draw[fil] (3.1,2.4) -- (4.2,2.4) -- (4.2,1.35);
\draw[armature] (3.85,1.35) -- (4.55,1.35);
\draw[armature] (3.85,1.05) -- (4.55,1.05);
\draw[fil] (4.2,1.05) -- (4.2,0) -- (0,0);
\draw[flcourant] (3.3,2.4) -- (3.8,2.4);
\node[legO,anchor=south] at (3.55,2.45) {$i$};
\draw[fltension] (-0.65,0.8) -- (-0.65,1.6);
\node[legN,anchor=east] at (-0.7,1.2) {$E$};
\draw[fltension] (4.95,0.8) -- (4.95,1.6);
\node[legN,anchor=west] at (5.0,1.2) {$u$};
\node[leg,anchor=west] at (4.6,1.6) {$A$};
\node[leg,anchor=south west] at (4.25,0.35) {$C$};
\end{tikzpicture}"""


# ====================================================================== exercice 10 : jauge de cuve
FIGURES["ex10_jauge"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.9pt] (0,3.0) -- (0,0) -- (3.0,0) -- (3.0,3.0);
\fill[otOrange!20] (0.03,0.03) rectangle (2.97,1.3);
\draw[otOrange!60!black,line width=0.5pt] (0.03,1.3) -- (2.97,1.3);
\node[legO] at (0.75,0.65) {fioul};
\draw[otInk!80,line width=1.6pt] (1.75,0.15) -- (1.75,3.4);
\draw[otInk!80,line width=1.6pt] (2.15,0.15) -- (2.15,3.4);
\draw[otInk!80,line width=1.6pt] (1.95,0.15) -- (1.95,3.4);
\draw[otMuted,line width=0.5pt,<->] (3.3,0) -- (3.3,1.3);
\node[legG,anchor=west] at (3.35,0.65) {$h$};
\node[leg,anchor=south] at (1.95,3.45) {tubes coaxiaux (jauge)};
\end{tikzpicture}"""


# ====================================================================== exercice 11 : accéléromètre
FIGURES["ex11_accelero"] = r"""\begin{tikzpicture}
\fill[otInk!75] (0,0) rectangle (3.0,0.2);
\node[leg,anchor=north] at (1.5,-0.05) {armature fixe};
\fill[otNavy!70] (0.6,1.0) rectangle (2.4,1.2);
\draw[otInk!70,line width=0.7pt,decorate,decoration={coil,aspect=0.5,segment length=3pt,amplitude=2.5pt}] (0.6,1.1) -- (-0.4,1.1);
\draw[otInk!70,line width=0.7pt,decorate,decoration={coil,aspect=0.5,segment length=3pt,amplitude=2.5pt}] (2.4,1.1) -- (3.4,1.1);
\fill[otInk!50] (-0.55,0.8) rectangle (-0.4,1.4);
\fill[otInk!50] (3.4,0.8) rectangle (3.55,1.4);
\node[legN,anchor=south] at (1.5,1.25) {armature mobile};
\draw[otMuted,line width=0.5pt,<->] (2.7,0.2) -- (2.7,1.0);
\node[legG,anchor=west] at (2.75,0.6) {$e$};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : intensité pendant la charge, i = (E/R) e^{-t/tau}
FIGURES["c_intensite"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=6.3, ymin=0, ymax=1.15, xtick={1,2,...,6}, "
    r"xticklabels={$\tau$,$2\tau$,$3\tau$,$4\tau$,$5\tau$,$6\tau$}, ytick={0.368,1}, "
    r"yticklabels={$0{,}37\frac{E}{R}$,$\frac{E}{R}$}, xlabel={$t$}, ylabel={$i$}",
    r"\addplot[otOrange!85!black,line width=1.3pt,domain=0:6.2,samples=120] {exp(-x)};" "\n"
    f"\\draw[{GUIDE_V}] (axis cs:0,1) -- (axis cs:1,0);\n"
    r"\draw[otMuted,line width=0.5pt] (axis cs:1,0) -- (axis cs:1,0.368);" "\n"
    r"\fill[otOrange!85!black] (axis cs:0,1) circle (2pt);" "\n"
    r"\fill[otOrange!85!black] (axis cs:1,0.368) circle (2pt);" "\n"
    r"\node[legO,anchor=south west] at (axis cs:2.4,0.25) {$i = \frac{E}{R}\,\mathrm{e}^{-t/\tau}$};" "\n"))


# ====================================================================== reprise du 2026-11-19
# exercice 3 (corrigé) : interrupteur fermé, tensions en convention récepteur
_m = FIGURES["ex3_circuit"]
_a = "\\draw[fil] (1.0,2.4) -- (1.5,2.72);\n"
assert _m.count(_a) == 1
_m = _m.replace(_a, "\\draw[fil] (1.0,2.4) -- (1.6,2.4);\n")
_m = _m.replace("\\node[leg,anchor=south] at (1.25,2.75) {$K$};", "\\node[leg,anchor=south] at (1.3,2.5) {$K$ fermé};")
FIGURES["ex3_mailles_cor"] = _m.replace("\\end{tikzpicture}",
    "\\draw[fltension] (3.0,1.95) -- (2.2,1.95);\n"
    "\\node[legN,anchor=north] at (2.6,1.9) {$u_R = R\\,i$};\n"
    "\\node[leg,anchor=north] at (2.1,-0.15) {loi des mailles : $E = u_R + u$};\n"
    "\\end{tikzpicture}")

# cours : trois façons de faire varier C = eps S / e
FIGURES["c_capteurs"] = r"""\begin{tikzpicture}
\fill[otInk!75] (0,0) rectangle (2.2,0.15);
\fill[otNavy!70] (0,1.1) rectangle (2.2,1.25);
\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (1.1,0.18) -- (1.1,1.07);
\node[legG,anchor=west] at (1.18,0.62) {$e$};
\node[leg,anchor=north,align=center] at (1.1,-0.12) {la distance $e$\\change\\(accéléromètre)};
\fill[otOrange!25] (2.95,0) rectangle (4.65,0.6);
\node[legO] at (3.8,0.3) {liquide};
\fill[otInk!75] (2.8,0) rectangle (2.95,1.25);
\fill[otInk!75] (4.65,0) rectangle (4.8,1.25);
\node[leg,anchor=north,align=center] at (3.8,-0.12) {l’isolant\\change\\(niveau)};
\fill[otNavy!12] (6.0,0.15) rectangle (7.0,1.1);
\fill[otInk!75] (5.4,0) rectangle (7.0,0.15);
\fill[otNavy!70] (6.0,1.1) rectangle (7.6,1.25);
\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (6.0,0.62) -- (7.0,0.62);
\node[legG,anchor=south] at (6.5,0.66) {$S$};
\node[leg,anchor=north,align=center] at (6.5,-0.12) {la surface en\\regard change\\(déplacement)};
\node[leg,anchor=south] at (3.8,1.4) {$C = \dfrac{\varepsilon\,S}{e}$ : une grandeur physique modifie $e$, $\varepsilon$ ou $S$};
\end{tikzpicture}"""

# exercice 11 (corrigé) : montage différentiel de l'accéléromètre
FIGURES["ex11_diff_cor"] = r"""\begin{tikzpicture}
\fill[otInk!75] (0,0) rectangle (3.0,0.2);
\fill[otInk!75] (0,2.2) rectangle (3.0,2.4);
\fill[otNavy!70] (0.6,0.95) rectangle (2.4,1.15);
\node[legN] at (1.5,1.7) {$C_1$};
\node[legN] at (1.5,0.57) {$C_2$};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (3.3,1.15) -- (3.3,2.2);
\node[legG,anchor=west] at (3.38,1.68) {$e_1$};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (3.3,0.2) -- (3.3,0.95);
\node[legG,anchor=west] at (3.38,0.57) {$e_2$};
\node[leg,anchor=east] at (-0.1,2.3) {fixe};
\node[legN,anchor=east] at (0.5,1.05) {mobile};
\node[leg,anchor=east] at (-0.1,0.1) {fixe};
\node[leg,anchor=north,align=center] at (1.5,-0.1) {l’armature mobile descend : $e_2$ diminue, $C_2$ augmente ;\\$e_1$ augmente, $C_1$ diminue : on mesure $C_2 - C_1$};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit)
# Énoncé ex. 5 : circuit de décharge (condensateur chargé, interrupteur, résistance), convention récepteur
FIGURES["en5_decharge"] = r"""\begin{tikzpicture}
\draw[fil] (0,0) -- (0,0.7);
\filldraw[fill=white,draw=otInk!85,line width=0.9pt] (-0.16,0.7) rectangle (0.16,1.7);
\node[leg,anchor=east] at (-0.25,1.2) {$R = 4{,}7$ k$\Omega$};
\draw[fil] (0,1.7) -- (0,2.4) -- (1.0,2.4);
\fill[otInk] (1.0,2.4) circle (1.4pt);
\draw[fil] (1.0,2.4) -- (1.5,2.72);
\fill[otInk] (1.6,2.4) circle (1.4pt);
\node[leg,anchor=south] at (1.25,2.75) {$K$};
\draw[fil] (1.6,2.4) -- (4.2,2.4) -- (4.2,1.35);
\draw[armature] (3.85,1.35) -- (4.55,1.35);
\draw[armature] (3.85,1.05) -- (4.55,1.05);
\draw[fil] (4.2,1.05) -- (4.2,0) -- (0,0);
\draw[flcourant] (2.6,2.4) -- (3.2,2.4);
\node[legO,anchor=south] at (2.9,2.45) {$i$};
\draw[fltension] (4.95,0.8) -- (4.95,1.6);
\node[legN,anchor=west] at (5.0,1.2) {$u$};
\node[leg,anchor=west] at (4.6,1.6) {$A$};
\node[leg,anchor=north west,align=left] at (4.3,0.85) {$C = 1\,000\ \mu$F\\chargé sous $9{,}0$ V};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
# Énoncé ex. 9 : circuit de décharge générique (convention récepteur pour le condensateur), sans valeurs
FIGURES["en9_decharge"] = r"""\begin{tikzpicture}
\draw[fil] (0,0) -- (0,0.7);
\filldraw[fill=white,draw=otInk!85,line width=0.9pt] (-0.16,0.7) rectangle (0.16,1.7);
\node[leg,anchor=east] at (-0.25,1.2) {$R$};
\draw[fil] (0,1.7) -- (0,2.4) -- (1.0,2.4);
\fill[otInk] (1.0,2.4) circle (1.4pt);
\draw[fil] (1.0,2.4) -- (1.5,2.72);
\fill[otInk] (1.6,2.4) circle (1.4pt);
\node[leg,anchor=south] at (1.25,2.75) {$K$};
\draw[fil] (1.6,2.4) -- (4.2,2.4) -- (4.2,1.35);
\draw[armature] (3.85,1.35) -- (4.55,1.35);
\draw[armature] (3.85,1.05) -- (4.55,1.05);
\draw[fil] (4.2,1.05) -- (4.2,0) -- (0,0);
\draw[flcourant] (2.6,2.4) -- (3.2,2.4);
\node[legO,anchor=south] at (2.9,2.45) {$i$};
\draw[fltension] (4.95,0.8) -- (4.95,1.6);
\node[legN,anchor=west] at (5.0,1.2) {$u$};
\node[leg,anchor=west] at (4.6,1.6) {$A$};
\node[leg,anchor=north west,align=left] at (4.3,0.62) {$C$, chargé\\sous la tension $E$};
\end{tikzpicture}"""
