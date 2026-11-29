# -*- coding: utf-8 -*-
"""Figures de la notion « Réactions d'oxydoréduction » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Verrerie dessinée en TikZ ; transferts d'électrons en orange, corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}


def becher(x, couleur, h=1.1, l=1.3, H=1.6):
    """Bécher de largeur l, hauteur H, rempli sur h."""
    s = f"\\fill[{couleur}] ({x:.2f},0) rectangle ({x + l:.2f},{h:.2f});\n"
    s += f"\\draw[verre] ({x:.2f},{H:.2f}) -- ({x:.2f},0) -- ({x + l:.2f},0) -- ({x + l:.2f},{H:.2f});\n"
    return s


def tube(x, couleur, h=1.2, ppt=None, l=0.42, H=2.0):
    """Tube à essai (fond arrondi) ; ppt = couleur d'un précipité au fond."""
    s = f"\\fill[{couleur}] ({x:.2f},{h:.2f}) -- ({x:.2f},0.21) arc[start angle=180,end angle=360,radius={l / 2:.2f}] -- ({x + l:.2f},{h:.2f}) -- cycle;\n"
    if ppt:
        s += f"\\fill[{ppt}] ({x:.2f},0.38) -- ({x:.2f},0.21) arc[start angle=180,end angle=360,radius={l / 2:.2f}] -- ({x + l:.2f},0.38) -- cycle;\n"
    s += f"\\draw[verre] ({x:.2f},{H:.2f}) -- ({x:.2f},0.21) arc[start angle=180,end angle=360,radius={l / 2:.2f}] -- ({x + l:.2f},{H:.2f});\n"
    return s


# ====================================================================== cours : lame de zinc dans le sulfate de cuivre
def lame():
    s = "\\begin{tikzpicture}\n"
    s += becher(0, "blue!35")
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (0.5,0.25) rectangle (0.8,2.0);\n"
    s += "\\node[leg,anchor=north] at (0.65,-0.1) {au début};\n"
    s += becher(3.6, "blue!12")
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (4.1,0.25) rectangle (4.4,2.0);\n"
    s += "\\fill[brown!70!red] (4.07,0.25) rectangle (4.43,1.1);\n"
    s += "\\node[leg,anchor=north] at (4.25,-0.1) {quelques minutes après};\n"
    s += "\\node[legN,anchor=east] at (-0.15,0.55) {solution\\\\bleue};\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.8,1.75) -- (1.6,2.2);\n"
    s += "\\node[legG,anchor=west] at (1.62,2.25) {lame de zinc};\n"
    s += "\\draw[otMuted,line width=0.4pt] (4.43,0.7) -- (5.2,0.95);\n"
    s += "\\node[leg,text=brown!70!red,anchor=west] at (5.22,1.0) {dépôt\\\\de cuivre};\n"
    s += "\\node[legG,anchor=west] at (5.22,0.2) {solution\\\\décolorée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_lame"] = lame()


# ====================================================================== cours : transfert d'électrons
FIGURES["c_transfert"] = r"""\begin{tikzpicture}
\node[boite] (red) at (0,0) {réducteur oxydé\\[2pt]$\mathrm{Zn} \rightarrow \mathrm{Zn^{2+}} + 2\,\mathrm{e^{-}}$};
\node[boite] (ox) at (5.2,0) {oxydant réduit\\[2pt]$\mathrm{Cu^{2+}} + 2\,\mathrm{e^{-}} \rightarrow \mathrm{Cu}$};
\draw[otOrange!85!black,line width=1.2pt,-{Stealth[length=2.6mm]}] (red.east) -- (ox.west);
\node[legO,anchor=south] at (2.6,0.08) {$2\,\mathrm{e^{-}}$};
\node[legV,anchor=north] at (2.6,-0.95) {\ce{Zn + Cu^2+ -> Zn^2+ + Cu}};
\end{tikzpicture}"""


# ====================================================================== cours : tests à la soude
def tests():
    s = "\\begin{tikzpicture}\n"
    donnees = [(0.0, "blue!55", "\\ce{Cu^2+}", "bleu"), (1.25, "green!45!black!70", "\\ce{Fe^2+}", "vert"),
               (2.5, "orange!70!brown", "\\ce{Fe^3+}", "rouille"), (3.75, "white", "\\ce{Zn^2+}", "blanc")]
    for x, col, ion, nom in donnees:
        s += tube(x, "otNavy!6", h=1.2, ppt=col)
        if nom == "blanc":
            s += f"\\draw[otInk!50,line width=0.4pt] ({x:.2f},0.38) -- ({x + 0.42:.2f},0.38);\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.21:.2f},-0.08) {{{ion}\\\\{nom}}};\n"
    s += "\\node[legG,anchor=south] at (2.08,2.1) {précipités obtenus avec la soude};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_tests"] = tests()


# ====================================================================== exercice 4 : permanganate et fer(II)
def permanganate():
    s = "\\begin{tikzpicture}\n"
    s += becher(0, "green!12")
    s += "\\node[leg,anchor=north] at (0.65,-0.1) {1. ions fer(II)\\\\vert très pâle};\n"
    s += becher(3.0, "green!12")
    s += "\\fill[violet!70] (3.65,1.05) circle (0.09);\n"
    s += "\\draw[violet!70,line width=0.8pt,-{Stealth[length=1.6mm]}] (3.65,1.95) -- (3.65,1.25);\n"
    s += "\\node[leg,anchor=north] at (3.65,-0.1) {2. la goutte violette\\\\se décolore};\n"
    s += becher(6.2, "magenta!18")
    s += "\\node[leg,anchor=north] at (6.85,-0.1) {3. teinte rose\\\\persistante};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex4_cor"] = permanganate()


# ====================================================================== exercice 6 : métaux et acide
def acide():
    s = "\\begin{tikzpicture}\n"
    s += tube(0, "otNavy!8", h=1.3)
    s += "\\fill[otInk!40] (0.11,0.14) rectangle (0.31,0.34);\n"
    for (bx, by) in [(0.15, 0.55), (0.27, 0.8), (0.18, 1.05), (0.25, 0.65)]:
        s += f"\\draw[otNavy,line width=0.5pt] ({bx},{by}) circle (0.045);\n"
    s += "\\node[leg,anchor=north] at (0.21,-0.08) {zinc :\\\\bulles de \\ce{H2}};\n"
    s += tube(2.9, "otNavy!8", h=1.3)
    s += "\\fill[brown!70!red] (3.01,0.14) rectangle (3.21,0.34);\n"
    s += "\\node[leg,anchor=north] at (3.11,-0.08) {cuivre :\\\\aucune réaction};\n"
    s += "\\node[legG,anchor=south] at (1.66,2.1) {acide chlorhydrique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_cor"] = acide()


# ====================================================================== exercice 9 : éthylotest
FIGURES["ex9_cor"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.8pt] (0,0) rectangle (4.4,0.5);
\fill[green!50!black!60] (0.05,0.05) rectangle (1.6,0.45);
\fill[orange!80] (1.6,0.05) rectangle (4.35,0.45);
\draw[otNavy,line width=1.1pt,-{Stealth[length=2.2mm]}] (-1.9,0.25) -- (-0.1,0.25);
\node[legN,anchor=south] at (-1.05,0.32) {air expiré};
\node[leg,text=green!40!black,anchor=north] at (0.6,-0.08) {vert :\\$\mathrm{Cr^{3+}}$};
\node[legO,anchor=north] at (3.2,-0.08) {orange :\\$\mathrm{Cr_2O_7^{2-}}$};
\end{tikzpicture}"""
