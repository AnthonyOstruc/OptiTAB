# -*- coding: utf-8 -*-
"""Figures de la notion « Composition d'un système chimique » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Verrerie dessinée en TikZ ; solutions en bleu, corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\colorlet{sol}{otNavy!22}
\colorlet{solpale}{otNavy!9}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt,minimum width=1.9cm},
  fl/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
}
"""

FIGURES = {}


# ====================================================================== relations entre les grandeurs
FIGURES["c_relations"] = r"""\begin{tikzpicture}
\node[boite,fill=otGreen!15,draw=otGreenDark,minimum width=2.1cm] (n) at (0,0) {quantité de\\matière $n$ (mol)};
\node[boite] (m) at (-3.7,0) {masse\\$m$ (g)};
\node[boite] (N) at (3.7,0) {nombre\\d’entités $N$};
\node[boite] (V) at (0,2.2) {volume de gaz\\$V$ (L)};
\node[boite] (c) at (0,-2.2) {soluté dans $V$ (L)\\concentration $c$};
\draw[fl] ([yshift=4pt]m.east) -- ([yshift=4pt]n.west);
\draw[fl] ([yshift=-4pt]n.west) -- ([yshift=-4pt]m.east);
\node[legV,anchor=south] at (-1.9,0.27) {$\div M$};
\node[legV,anchor=north] at (-1.9,-0.27) {$\times M$};
\draw[fl] ([yshift=4pt]n.east) -- ([yshift=4pt]N.west);
\draw[fl] ([yshift=-4pt]N.west) -- ([yshift=-4pt]n.east);
\node[legV,anchor=south] at (1.85,0.27) {$\times N_{\mathrm{A}}$};
\node[legV,anchor=north] at (1.85,-0.27) {$\div N_{\mathrm{A}}$};
\draw[fl] ([xshift=-5pt]V.south) -- ([xshift=-5pt]n.north);
\draw[fl] ([xshift=5pt]n.north) -- ([xshift=5pt]V.south);
\node[legV,anchor=east] at (-0.32,1.1) {$\div V_{\mathrm{m}}$};
\node[legV,anchor=west] at (0.32,1.1) {$\times V_{\mathrm{m}}$};
\draw[fl] ([xshift=-5pt]c.north) -- ([xshift=-5pt]n.south);
\draw[fl] ([xshift=5pt]n.south) -- ([xshift=5pt]c.north);
\node[legV,anchor=east] at (-0.32,-1.1) {$\times V$};
\node[legV,anchor=west] at (0.32,-1.1) {$\div V$};
\end{tikzpicture}"""


# ====================================================================== verrerie
def fiole(x, y, couleur="solpale", nom=None, h_liq=1.55):
    """Fiole jaugée : panse de rayon 0,55 centrée en (x, y+0,55), col de x-0,12 à x+0,12 jusqu'à y+2,2."""
    s = ""
    if h_liq >= 1.0:
        s += f"\\fill[{couleur}] ({x:.2f},{y + 0.55:.2f}) circle (0.55);\n"
        s += f"\\fill[{couleur}] ({x - 0.12:.2f},{y + 0.9:.2f}) rectangle ({x + 0.12:.2f},{y + h_liq:.2f});\n"
    elif h_liq > 0:
        s += (f"\\begin{{scope}}\\clip ({x:.2f},{y + 0.55:.2f}) circle (0.55);\n"
              f"\\fill[{couleur}] ({x - 0.6:.2f},{y:.2f}) rectangle ({x + 0.6:.2f},{y + h_liq:.2f});\n\\end{{scope}}\n")
    s += (f"\\draw[verre] ({x - 0.12:.2f},{y + 2.2:.2f}) -- ({x - 0.12:.2f},{y + 1.06:.2f}) "
          f"arc[start angle=102,end angle=438,radius=0.55] -- ({x + 0.12:.2f},{y + 2.2:.2f});\n")
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.2:.2f},{y + 1.85:.2f}) -- ({x + 0.2:.2f},{y + 1.85:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def becher(x, y, couleur="sol", nom=None):
    s = f"\\fill[{couleur}] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[verre] ({x - 0.5:.2f},{y + 1.1:.2f}) -- ({x - 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y + 1.1:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def pipette(x, y):
    """Pipette jaugée verticale, pointe en (x, y), haut en y+2,6."""
    s = ""
    for sg in (-1, 1):
        s += (f"\\draw[verre] ({x + sg * 0.04:.2f},{y + 0.1:.2f}) -- ({x + sg * 0.04:.2f},{y + 0.7:.2f}) -- "
              f"({x + sg * 0.15:.2f},{y + 0.9:.2f}) -- ({x + sg * 0.15:.2f},{y + 1.6:.2f}) -- "
              f"({x + sg * 0.04:.2f},{y + 1.8:.2f}) -- ({x + sg * 0.04:.2f},{y + 2.6:.2f});\n")
    s += f"\\fill[sol] ({x - 0.13:.2f},{y + 0.92:.2f}) rectangle ({x + 0.13:.2f},{y + 1.58:.2f});\n"
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.12:.2f},{y + 2.2:.2f}) -- ({x + 0.12:.2f},{y + 2.2:.2f});\n"
    return s


FIGURES["c_dilution"] = ("\\begin{tikzpicture}\n"
                         + becher(0, 0, nom="solution mère\\\\$c_0$")
                         + pipette(2.5, 0.3)
                         + "\\node[leg,anchor=south] at (2.5,2.95) {pipette jaugée\\\\$V_0 = 10{,}0$ mL};\n"
                         + "\\draw[fl] (0.6,0.9) -- (2.2,1.2);\n"
                         + "\\draw[fl] (2.8,1.2) -- (4.3,0.95);\n"
                         + fiole(5.0, 0, nom="fiole jaugée\\\\$V_1 = 100{,}0$ mL\\\\solution fille $c_1$")
                         + "\\draw[otMuted,line width=0.4pt] (5.25,1.85) -- (5.6,1.85);\n"
                         + "\\node[legO,anchor=west] at (5.65,1.85) {trait de jauge};\n"
                         + "\\end{tikzpicture}")

FIGURES["ex5_dissolution"] = ("\\begin{tikzpicture}\n"
                              "\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] (-0.7,0) rectangle (0.7,0.35);\n"
                              "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (-0.4,0.35) -- (-0.3,0.5) -- (0.3,0.5) -- (0.4,0.35);\n"
                              "\\fill[blue!45] (-0.12,0.43) ellipse (0.13 and 0.05);\n"
                              "\\node[leg,anchor=north] at (0,-0.05) {1. peser\\\\$3{,}12$ g};\n"
                              + fiole(2.5, 0, nom="2. introduire\\\\et rincer", h_liq=0.12)
                              + "\\draw[verre] (2.15,2.75) -- (2.42,2.35) (2.85,2.75) -- (2.58,2.35);\n"
                              + fiole(5.0, 0, nom="3. dissoudre", h_liq=1.3)
                              + fiole(7.5, 0, nom="4. trait\\\\de jauge", h_liq=1.85)
                              + "\\end{tikzpicture}")


# ====================================================================== exercice 9 : recueil d'un gaz
FIGURES["ex9_gaz"] = r"""\begin{tikzpicture}
\fill[otNavy!12] (0,0) rectangle (1.4,0.9);
\draw[verre] (0,1.6) -- (0,0) -- (1.4,0) -- (1.4,1.6);
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.6pt] (-0.05,1.6) rectangle (1.45,1.8);
\filldraw[fill=white,draw=otInk!70] (0.5,0.15) rectangle (0.9,0.28);
\foreach \x/\y in {0.55/0.45,0.75/0.6,0.62/0.75}{\draw[otInk!50,line width=0.4pt] (\x,\y) circle (0.04);}
\fill[otNavy!12] (2.8,0) rectangle (5.6,0.95);
\draw[verre] (2.8,1.2) -- (2.8,0) -- (5.6,0) -- (5.6,1.2);
\fill[otNavy!12] (3.95,0.3) rectangle (4.45,1.3);
\draw[verre] (3.95,0.3) -- (3.95,3.0) -- (4.45,3.0) -- (4.45,0.3);
\foreach \y in {1.6,1.9,2.2,2.5,2.8}{\draw[otInk!60,line width=0.4pt] (4.45,\y) -- (4.32,\y);}
\draw[otInk!70,line width=0.9pt] (0.7,1.8) -- (0.7,2.1) -- (3.3,2.1) -- (3.3,0.15) -- (4.2,0.15) -- (4.2,0.55);
\node[leg,anchor=north] at (0.7,-0.05) {flacon : eau\\et comprimé};
\node[leg,anchor=north] at (4.2,-0.05) {cuve à eau};
\draw[otMuted,line width=0.4pt] (4.45,2.4) -- (4.9,2.4);
\node[legN,anchor=west] at (4.95,2.4) {gaz recueilli};
\draw[otMuted,line width=0.4pt] (4.45,1.7) -- (4.9,1.7);
\node[leg,anchor=west] at (4.95,1.7) {éprouvette retournée};
\end{tikzpicture}"""


# ====================================================================== exercice 11 : caféine
FIGURES["ex11_cor"] = r"""\begin{tikzpicture}[x=0.012cm]
\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (450,0);
\node[legG,anchor=west] at (452,0) {mg};
\foreach \v in {0,80,160,240,320,400}{\draw[otMuted,line width=0.45pt] (\v,0) -- (\v,-0.1); \node[legG,anchor=north,font=\otRegular\fontsize{8.5}{10}\selectfont] at (\v,-0.12) {\v};}
\fill[otNavy!35] (0,1.55) rectangle (400,1.95);
\foreach \v in {80,160,240,320}{\draw[white,line width=1pt] (\v,1.55) -- (\v,1.95);}
\node[legN,anchor=south west] at (0,1.98) {adulte : 400 mg, soit 5 canettes};
\fill[otOrange!45] (0,0.35) rectangle (150,0.75);
\draw[white,line width=1pt] (80,0.35) -- (80,0.75);
\node[legO,anchor=south west] at (0,0.78) {adolescent de 50 kg : 150 mg, moins de 2 canettes};
\end{tikzpicture}"""


# ====================================================================== exercice 12 : butane dans une cave
FIGURES["ex12_cor"] = r"""\begin{tikzpicture}
\fill[otGreen!25] (-0.5,2.0) rectangle (5.5,2.15);
\draw[otGreenDark,line width=0.7pt] (-0.5,2.15) -- (5.5,2.15);
\node[legG,anchor=south west] at (3.4,2.2) {niveau du sol};
\draw[otInk!70,line width=1.0pt] (0.5,2.0) -- (0.5,0) -- (4.5,0) -- (4.5,2.0);
\shade[bottom color=otOrange!55,top color=otOrange!5] (0.52,0.02) rectangle (4.48,0.75);
\filldraw[fill=otNavy!40,draw=otNavy,line width=0.7pt] (0.7,0.02) rectangle (1.15,0.85);
\node[leg,anchor=south west] at (1.0,0.92) {bouteille qui fuit};
\node[legO,anchor=west] at (1.4,0.38) {butane : 2,4 g/L};
\node[legN,anchor=west] at (1.4,1.68) {air : 1,2 g/L};
\node[leg,anchor=north] at (2.5,-0.05) {cave};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : dissolution, version générale (masse m)
FIGURES["c_dissolution"] = FIGURES["ex5_dissolution"].replace("1. peser\\\\$3{,}12$ g", "1. peser\\\\la masse $m$")
assert FIGURES["c_dissolution"] != FIGURES["ex5_dissolution"]
