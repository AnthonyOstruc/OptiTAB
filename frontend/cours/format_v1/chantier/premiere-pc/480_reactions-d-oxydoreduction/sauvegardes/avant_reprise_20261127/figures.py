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



# ====================================================================== reprise du 2026-11-19 : schémas d'énoncé, de corrigé et de cours
def burette(x, couleur, niveau=4.2, haut=4.7, bas=2.3):
    """Burette graduée centrée en x (liquide jusqu'à « niveau »), robinet et pointe au-dessus du bécher."""
    l = 0.15
    s = f"\\fill[{couleur}] ({x - l:.2f},{bas:.2f}) rectangle ({x + l:.2f},{niveau:.2f});\n"
    s += f"\\draw[verre] ({x - l:.2f},{haut:.2f}) -- ({x - l:.2f},{bas:.2f}) ({x + l:.2f},{haut:.2f}) -- ({x + l:.2f},{bas:.2f});\n"
    for k in range(6):
        y = bas + 0.35 + 0.35 * k
        s += f"\\draw[otInk!55,line width=0.4pt] ({x - l:.2f},{y:.2f}) -- ({x - l + 0.1:.2f},{y:.2f});\n"
    s += f"\\draw[verre] ({x - l:.2f},{bas:.2f}) -- ({x - 0.04:.2f},{bas - 0.25:.2f}) -- ({x - 0.04:.2f},{bas - 0.55:.2f});\n"
    s += f"\\draw[verre] ({x + l:.2f},{bas:.2f}) -- ({x + 0.04:.2f},{bas - 0.25:.2f}) -- ({x + 0.04:.2f},{bas - 0.55:.2f});\n"
    s += f"\\fill[otInk!70] ({x - 0.22:.2f},{bas - 0.2:.2f}) rectangle ({x + 0.22:.2f},{bas - 0.1:.2f});\n"
    return s


def montage(couleur_b, couleur_s, leg_b, leg_s):
    """Titrage : burette au-dessus d'un bécher posé sur un agitateur magnétique."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!60,line width=0.6pt] (-0.25,-0.4) rectangle (1.85,0);\n"
    s += becher(0.15, couleur_s, h=0.9, l=1.3, H=1.4)
    s += "\\fill[otInk!70] (0.6,0.06) rectangle (0.95,0.14);\n"
    s += burette(0.8, couleur_b)
    s += "\\draw[otMuted,line width=0.4pt] (0.95,3.6) -- (1.9,3.8);\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.95,3.8) {{{leg_b}}};\n"
    s += "\\draw[otMuted,line width=0.4pt] (1.45,0.55) -- (1.9,0.9);\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.95,0.95) {{{leg_s}}};\n"
    s += "\\node[legG,anchor=north] at (0.8,-0.45) {agitateur magnétique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_titrage"] = montage("violet!65", "green!12",
                                 r"solution violette de\\permanganate de potassium",
                                 r"$20{,}0$ mL de solution\\de fer(II) acidifiée,\\vert très pâle")
FIGURES["en5_iode"] = montage("otNavy!6", "blue!55!black!70",
                              r"solution incolore de\\thiosulfate de sodium",
                              r"$20{,}0$ mL de diiode\\+ empois d’amidon :\\bleu foncé")


def en2():
    s = "\\begin{tikzpicture}\n"
    s += becher(0, "blue!35")
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (0.5,0.25) rectangle (0.8,2.0);\n"
    s += "\\node[leg,anchor=north] at (0.65,-0.1) {au début :\\\\solution bleue};\n"
    s += becher(3.0, "otNavy!4")
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (3.5,0.25) rectangle (3.8,2.0);\n"
    s += "\\fill[brown!70!red] (3.47,0.25) rectangle (3.83,1.1);\n"
    s += "\\node[leg,anchor=north] at (3.65,-0.1) {quelques heures\\\\après : dépôt rouge,\\\\solution incolore};\n"
    s += tube(6.9, "otNavy!4", h=1.2, ppt="white")
    s += "\\draw[otInk!50,line width=0.4pt] (6.9,0.38) -- (7.32,0.38);\n"
    s += "\\draw[otInk!60,line width=0.8pt,-{Stealth[length=1.8mm]}] (7.11,2.55) -- (7.11,2.05);\n"
    s += "\\node[leg,anchor=south] at (7.11,2.58) {soude};\n"
    s += "\\node[leg,anchor=north] at (7.11,-0.1) {prélèvement :\\\\précipité blanc};\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.8,1.75) -- (1.5,2.2);\n"
    s += "\\node[legG,anchor=west] at (1.52,2.25) {lame de zinc};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_lame"] = en2()


def en6():
    s = "\\begin{tikzpicture}\n"
    s += tube(0, "otNavy!8", h=1.3)
    s += "\\fill[otInk!40] (0.11,0.14) rectangle (0.31,0.34);\n"
    for (bx, by) in [(0.15, 0.55), (0.27, 0.8), (0.18, 1.05), (0.25, 0.65)]:
        s += f"\\draw[otNavy,line width=0.5pt] ({bx},{by}) circle (0.045);\n"
    s += "\\node[leg,anchor=north] at (0.21,-0.08) {zinc :\\\\un gaz se dégage};\n"
    # flamme approchée de l'ouverture
    s += "\\draw[otInk!60,line width=1.2pt] (0.75,2.6) -- (0.35,2.15);\n"
    s += "\\fill[orange!85] (0.33,2.12) .. controls (0.22,2.0) and (0.3,1.9) .. (0.4,1.95) .. controls (0.45,2.05) and (0.42,2.12) .. (0.33,2.12);\n"
    s += "\\node[legO,anchor=west] at (0.85,2.6) {flamme approchée :\\\\légère détonation};\n"
    s += tube(3.4, "otNavy!8", h=1.3)
    s += "\\fill[brown!70!red] (3.51,0.14) rectangle (3.71,0.34);\n"
    s += "\\node[leg,anchor=north] at (3.61,-0.08) {cuivre :\\\\rien ne se passe};\n"
    s += "\\node[legG,anchor=north] at (1.9,-1.0) {même acide chlorhydrique, en excès};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_tubes"] = en6()

FIGURES["en9_ethylotest"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.8pt] (0,0) rectangle (4.4,0.5);
\fill[orange!80] (0.35,0.05) rectangle (4.05,0.45);
\fill[otInk!25] (0.05,0.05) rectangle (0.35,0.45);
\fill[otInk!25] (4.05,0.05) rectangle (4.35,0.45);
\draw[otNavy,line width=1.1pt,-{Stealth[length=2.2mm]}] (-1.9,0.25) -- (-0.1,0.25);
\node[legN,anchor=south] at (-1.05,0.32) {on souffle};
\draw[otInk!70,line width=0.8pt] (4.4,0.25) -- (4.8,0.25);
\draw[otInk!70,line width=0.8pt,fill=otNavy!5] (5.6,0.25) ellipse (0.8 and 0.55);
\node[legG] at (5.6,0.25) {sac};
\node[legO,anchor=north] at (2.2,-0.08) {cristaux orange de\\dichromate de potassium acidifié};
\node[legG,anchor=south] at (2.2,0.55) {tube de l’éthylotest};
\end{tikzpicture}"""


def en10():
    s = "\\begin{tikzpicture}\n"
    for x, col, nom in ((0, "otNavy!6", "eau de Javel\\\\(ions $\\mathrm{ClO^-}$, $\\mathrm{Cl^-}$)"), (3.0, "orange!20", "détartrant\\\\(acide)")):
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.8pt] ({x},0) rectangle ({x + 1.0},1.5);\n"
        s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x + 0.3},1.5) rectangle ({x + 0.7},1.8);\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.5},-0.1) {{{nom}}};\n"
    s += "\\node[leg] at (2.0,0.75) {\\large $+$};\n"
    s += "\\draw[otInk!60,line width=1.0pt,-{Stealth[length=2.2mm]}] (4.3,0.75) -- (5.1,0.75);\n"
    s += "\\fill[yellow!45!green!35] (6.2,0.75) ellipse (0.95 and 0.6);\n"
    s += "\\node[leg] at (6.2,0.75) {dichlore\\\\$\\mathrm{Cl_2}$ (gaz)};\n"
    s += "\\node[leg,text=red!65!black,anchor=north] at (6.2,-0.1) {toxique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_javel"] = en10()


def en11():
    s = "\\begin{tikzpicture}\n"
    # expérience 1 : zinc dans le sulfate de fer(II)
    s += tube(0, "green!12", h=1.3)
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.5pt] (0.14,0.3) rectangle (0.28,1.9);\n"
    s += "\\fill[otInk!65] (0.12,0.3) rectangle (0.3,0.95);\n"
    s += "\\node[leg,anchor=north] at (0.21,-0.08) {1. zinc dans\\\\$\\mathrm{Fe^{2+}}$ : dépôt gris};\n"
    # expérience 2 : fer dans le sulfate de zinc
    s += tube(2.4, "otNavy!4", h=1.3)
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (2.56,0.3) rectangle (2.68,1.9);\n"
    s += "\\node[leg,anchor=north] at (2.61,-0.08) {2. fer dans\\\\$\\mathrm{Zn^{2+}}$ : intact};\n"
    # coque de bateau et blocs de zinc
    s += "\\fill[otNavy!10] (4.6,-0.1) rectangle (8.6,1.0);\n"
    s += "\\node[legN,anchor=south east] at (8.55,-0.05) {eau de mer};\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.8pt] (4.8,2.0) -- (8.4,2.0) -- (7.9,0.6) -- (5.3,0.6) -- cycle;\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] (6.0,0.6) rectangle (6.5,0.35);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] (7.0,0.6) rectangle (7.5,0.35);\n"
    s += "\\node[leg,anchor=south] at (6.6,2.02) {coque en acier};\n"
    s += "\\draw[otMuted,line width=0.4pt] (6.25,0.35) -- (6.25,-0.3);\n"
    s += "\\node[legG,anchor=north] at (6.25,-0.32) {blocs de zinc fixés sur la coque};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_protection"] = en11()


def en12():
    s = "\\begin{tikzpicture}\n"
    s += tube(0, "otNavy!6", h=1.2, ppt="green!45!black!70")
    s += "\\node[leg,anchor=north] at (0.21,-0.08) {ions fer(II)\\\\+ soude :\\\\précipité vert};\n"
    s += tube(2.6, "otNavy!6", h=1.2, ppt="orange!70!brown")
    s += "\\node[leg,anchor=north] at (2.81,-0.08) {ions fer(III)\\\\+ soude :\\\\précipité rouille};\n"
    s += "\\node[legG,anchor=south] at (1.51,2.1) {document 2 : tests à la soude};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_tests"] = en12()


# ---------------------------------------------------------------------- corrigés
FIGURES["ex1_fer_cor"] = r"""\begin{tikzpicture}
\node[boite] (a) at (0,2.4) {$\mathrm{Fe^{3+}}$};
\node[boite,draw=otGreenDark,fill=otGreen!12] (b) at (0,1.2) {$\mathrm{Fe^{2+}}$};
\node[boite] (c) at (0,0) {$\mathrm{Fe}$};
\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (a.south) -- (b.north);
\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (b.south) -- (c.north);
\node[legO,anchor=west] at (0.2,1.8) {$+\,1\,\mathrm{e^{-}}$};
\node[legO,anchor=west] at (0.2,0.6) {$+\,2\,\mathrm{e^{-}}$};
\node[leg,anchor=west,align=left] at (1.4,1.8) {couple $\mathrm{Fe^{3+}/Fe^{2+}}$ :\\$\mathrm{Fe^{2+}}$ est le réducteur};
\node[leg,anchor=west,align=left] at (1.4,0.6) {couple $\mathrm{Fe^{2+}/Fe}$ :\\$\mathrm{Fe^{2+}}$ est l’oxydant};
\end{tikzpicture}"""


def ex5_cor():
    s = "\\begin{tikzpicture}\n"
    s += becher(0, "blue!55!black!70")
    s += "\\node[leg,anchor=north] at (0.65,-0.1) {1. bleu foncé :\\\\diiode + amidon};\n"
    s += becher(3.3, "blue!25")
    s += "\\node[leg,anchor=north] at (3.95,-0.1) {2. la teinte pâlit :\\\\diiode consommé};\n"
    s += becher(6.6, "otNavy!4")
    s += "\\node[leg,anchor=north] at (7.25,-0.1) {3. incolore :\\\\diiode épuisé};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_cor"] = ex5_cor()

FIGURES["ex7_double_cor"] = r"""\begin{tikzpicture}
\node[boite] (f) at (0,1.6) {$\mathrm{Fe^{2+}}$};
\node[boite,draw=otGreenDark,fill=otGreen!12] (h1) at (3.2,1.6) {$\mathrm{H_2O_2}$};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (f.east) -- (h1.west);
\node[legO,anchor=south] at (1.6,1.7) {$\mathrm{e^{-}}$};
\node[leg,anchor=west,align=left] at (4.0,1.6) {$\mathrm{H_2O_2}$ capte des électrons :\\il est l’oxydant};
\node[boite,draw=otGreenDark,fill=otGreen!12] (h2) at (0,0) {$\mathrm{H_2O_2}$};
\node[boite] (m) at (3.2,0) {$\mathrm{MnO_4^{-}}$};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (h2.east) -- (m.west);
\node[legO,anchor=south] at (1.6,0.1) {$\mathrm{e^{-}}$};
\node[leg,anchor=west,align=left] at (4.0,0) {$\mathrm{H_2O_2}$ cède des électrons :\\il est le réducteur};
\end{tikzpicture}"""

FIGURES["ex11_anode_cor"] = r"""\begin{tikzpicture}
\fill[otNavy!10] (-0.7,-2.15) rectangle (6.1,0.6);
\filldraw[fill=otInk!40,draw=otInk!75,line width=0.8pt] (-0.7,0.6) rectangle (6.1,1.3);
\node[leg,anchor=south] at (2.7,1.32) {coque en acier : le fer reste métallique};
\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] (0.6,0.6) rectangle (1.6,0.0);
\node[leg,anchor=north] at (1.1,-0.05) {bloc de zinc};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (1.1,0.85) -- (3.6,0.85);
\node[legO,anchor=north] at (2.65,0.55) {électrons};
\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}] (0.7,-0.75) -- (0.25,-1.25);
\node[legV,anchor=north west] at (-0.55,-1.28) {$\mathrm{Zn \rightarrow Zn^{2+} + 2\,e^{-}}$};
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (4.3,-0.6) -- (4.3,0.5);
\node[legN,anchor=north,align=center] at (4.3,-0.65) {le dioxygène dissous\\capte les électrons\\à la surface de l’acier};
\end{tikzpicture}"""


# ---------------------------------------------------------------------- cours
def _metaux():
    lignes = [["H", "", "", "", "", "", "", "He"],
              ["Li", "Be", "B", "C", "N", "O", "F", "Ne"],
              ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]]
    red = {"Li", "Be", "Na", "Mg", "Al"}
    ox = {"O", "F", "Cl"}
    rares = {"He", "Ne", "Ar"}
    s = "\\begin{tikzpicture}\n"
    c = 0.82
    for i, ligne in enumerate(lignes):
        for j, el in enumerate(ligne):
            if not el:
                continue
            x, y = j * c, -i * c
            col = "otNavy!22" if el in red else "otOrange!30" if el in ox else "otInk!10" if el in rares else "white"
            s += f"\\filldraw[fill={col},draw=otInk!55,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + c:.2f},{y - c:.2f});\n"
            s += f"\\node[leg] at ({x + c / 2:.2f},{y - c / 2:.2f}) {{{el}}};\n"
    y0 = -3 * c - 0.45
    s += f"\\fill[otNavy!22] (0,{y0:.2f}) rectangle (0.35,{y0 - 0.3:.2f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (0.45,{y0 - 0.15:.2f}) {{métaux : réducteurs, ils cèdent\\\\facilement leurs électrons de valence}};\n"
    s += f"\\fill[otOrange!30] (0,{y0 - 1.0:.2f}) rectangle (0.35,{y0 - 1.3:.2f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (0.45,{y0 - 1.15:.2f}) {{O, F, Cl : leurs corps simples ($\\mathrm{{O_2}}$, $\\mathrm{{F_2}}$, $\\mathrm{{Cl_2}}$)\\\\sont oxydants, ils captent des électrons}};\n"
    s += f"\\filldraw[fill=otInk!10,draw=otInk!55,line width=0.5pt] (0,{y0 - 2.0:.2f}) rectangle (0.35,{y0 - 2.3:.2f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (0.45,{y0 - 2.15:.2f}) {{gaz nobles : très stables,\\\\ils n’échangent pas d’électrons}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_metaux"] = _metaux()

FIGURES["c_etapes"] = r"""\begin{tikzpicture}
\node[boite,minimum width=6.4cm] (a) at (0,3.6) {1. élément principal : $\mathrm{MnO_4^{-} = Mn^{2+}}$};
\node[boite,minimum width=6.4cm] (b) at (0,2.4) {2. oxygène avec $\mathrm{H_2O}$ : $\mathrm{MnO_4^{-} = Mn^{2+} + 4\,H_2O}$};
\node[boite,minimum width=6.4cm] (c) at (0,1.2) {3. hydrogène avec $\mathrm{H^{+}}$ : $\mathrm{MnO_4^{-} + 8\,H^{+} = Mn^{2+} + 4\,H_2O}$};
\node[boite,minimum width=6.4cm,draw=otGreenDark,fill=otGreen!12] (d) at (0,0) {4. charge avec $\mathrm{e^{-}}$ : $\mathrm{MnO_4^{-} + 8\,H^{+} + 5\,e^{-} = Mn^{2+} + 4\,H_2O}$};
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (a.south) -- (b.north);
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (b.south) -- (c.north);
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (c.south) -- (d.north);
\end{tikzpicture}"""


# ---------------------------------------------------------------------- corrigés (suite)
FIGURES["ex3_cor"] = r"""\begin{tikzpicture}
\node[boite,minimum width=6.4cm] (a) at (0,3.6) {1. élément principal : $\mathrm{Cr_2O_7^{2-} = 2\,Cr^{3+}}$};
\node[boite,minimum width=6.4cm] (b) at (0,2.4) {2. oxygène avec $\mathrm{H_2O}$ : $\mathrm{Cr_2O_7^{2-} = 2\,Cr^{3+} + 7\,H_2O}$};
\node[boite,minimum width=6.4cm] (c) at (0,1.2) {3. hydrogène avec $\mathrm{H^{+}}$ : $\mathrm{Cr_2O_7^{2-} + 14\,H^{+} = 2\,Cr^{3+} + 7\,H_2O}$};
\node[boite,minimum width=6.4cm,draw=otGreenDark,fill=otGreen!12] (d) at (0,0) {4. charge avec $\mathrm{e^{-}}$ : $\mathrm{Cr_2O_7^{2-} + 14\,H^{+} + 6\,e^{-} = 2\,Cr^{3+} + 7\,H_2O}$};
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (a.south) -- (b.north);
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (b.south) -- (c.north);
\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (c.south) -- (d.north);
\end{tikzpicture}"""


def transfert(red, ox, ne, bilan, gap=2.4):
    """Deux boîtes (réducteur oxydé, oxydant réduit), flèche des électrons, bilan en vert sous l'ensemble."""
    s = "\\begin{tikzpicture}\n"
    s += f"\\node[boite,anchor=east] (red) at (0,0) {{{red}}};\n"
    s += f"\\node[boite,anchor=west] (ox) at ({gap:.2f},0) {{{ox}}};\n"
    s += "\\draw[otOrange!85!black,line width=1.2pt,-{Stealth[length=2.6mm]}] (red.east) -- (ox.west);\n"
    s += f"\\node[legO,anchor=south] at ({gap / 2:.2f},0.08) {{{ne}}};\n"
    s += f"\\path (red.west |- ox.south) -- (ox.south east) node[midway,legV,anchor=north,yshift=-5pt] {{{bilan}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_transfert"] = transfert(
    r"réducteur oxydé\\[2pt]$\mathrm{Zn \rightarrow Zn^{2+} + 2\,e^{-}}$",
    r"oxydant réduit\\[2pt]$\mathrm{2\,H^{+} + 2\,e^{-} \rightarrow H_2}$",
    r"$2\,\mathrm{e^{-}}$",
    r"$\mathrm{Zn + 2\,H^{+} \longrightarrow Zn^{2+} + H_2}$")

FIGURES["ex10_cor"] = transfert(
    r"réducteur oxydé\\[2pt]$\mathrm{2\,Cl^{-} \rightarrow Cl_2 + 2\,e^{-}}$",
    r"oxydant réduit\\[2pt]$\mathrm{2\,ClO^{-} + 4\,H^{+} + 2\,e^{-}}$\\$\mathrm{\rightarrow Cl_2 + 2\,H_2O}$",
    r"$2\,\mathrm{e^{-}}$",
    r"somme divisée par 2 : $\mathrm{ClO^{-} + Cl^{-} + 2\,H^{+} \longrightarrow Cl_2 + H_2O}$",
    gap=1.8)

FIGURES["ex12_cor"] = transfert(
    r"réducteur oxydé (× 2)\\[2pt]$\mathrm{2\,Fe^{2+} \rightarrow 2\,Fe^{3+} + 2\,e^{-}}$",
    r"oxydant réduit\\[2pt]$\mathrm{H_2O_2 + 2\,H^{+} + 2\,e^{-}}$\\$\mathrm{\rightarrow 2\,H_2O}$",
    r"$2\,\mathrm{e^{-}}$",
    r"$\mathrm{2\,Fe^{2+} + H_2O_2 + 2\,H^{+} \longrightarrow 2\,Fe^{3+} + 2\,H_2O}$",
    gap=1.8)


def trace():
    """Exécution pas à pas des deux boucles du programme de l'exercice 8."""
    s = "\\begin{tikzpicture}\n"
    for x, nom, pas, fin in ((0, "qg", [(r"$\mathrm{I_2}$ : $+\,1 \times 0$", "0"),
                                        (r"$\mathrm{S_2O_3^{2-}}$ : $+\,2 \times (-2)$", "-4")], "réactifs (boucle sur g)"),
                             (4.6, "qd", [(r"$\mathrm{I^{-}}$ : $+\,2 \times (-1)$", "-2"),
                                          (r"$\mathrm{S_4O_6^{2-}}$ : $+\,1 \times (-2)$", "-4")], "produits (boucle sur d)")):
        s += f"\\node[legG] at ({x + 1.0:.2f},4.15) {{{fin}}};\n"
        s += f"\\node[boite] ({nom}0) at ({x:.2f},3.3) {{\\texttt{{{nom} = 0}}}};\n"
        for k, (lab, val) in enumerate(pas, 1):
            y = 3.3 - 1.5 * k
            st = ",draw=otGreenDark,fill=otGreen!12" if k == len(pas) else ""
            s += f"\\node[boite{st}] ({nom}{k}) at ({x:.2f},{y:.2f}) {{\\texttt{{{nom} = {val}}}}};\n"
            s += f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2mm]}}] ({nom}{k - 1}.south) -- ({nom}{k}.north);\n"
            s += f"\\node[legO,anchor=west] at ({x + 0.2:.2f},{y + 0.75:.2f}) {{{lab}}};\n"
    s += "\\node[legV] at (2.3,-0.75) {même charge, $-4$, de chaque côté : elle est conservée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_trace"] = trace()
