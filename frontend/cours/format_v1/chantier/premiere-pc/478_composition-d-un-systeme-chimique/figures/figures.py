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


# ====================================================================== mise à niveau du 2026-11-20 : un schéma par énoncé et par corrigé
def boule(x, y, r, coul):
    return (f"\\shade[ball color={coul}] ({x:.3f},{y:.3f}) circle ({r});\n"
            f"\\draw[otInk!60,line width=0.3pt] ({x:.3f},{y:.3f}) circle ({r});\n")


def molecules(cor=False):
    from math import cos, sin, radians
    s = "\\begin{tikzpicture}\n"
    # eau : O central, deux H écartés de 104,5°
    x0 = 0.0
    for a in (-90 - 52.25, -90 + 52.25):
        s += boule(x0 + 0.42 * cos(radians(a)), 0.1 + 0.42 * sin(radians(a)), 0.17, "white")
    s += boule(x0, 0.1, 0.3, "red!75!black")
    # dioxyde de carbone : molécule linéaire O=C=O
    x1 = 2.1
    s += boule(x1 - 0.5, 0, 0.27, "red!75!black") + boule(x1 + 0.5, 0, 0.27, "red!75!black") + boule(x1, 0, 0.27, "otInk!80")
    # ion sulfate : S au centre, 4 O (projection plane du tétraèdre)
    x2 = 4.3
    for a in (45, 135, 225, 315):
        s += boule(x2 + 0.4 * cos(radians(a)), 0.4 * sin(radians(a)), 0.24, "red!75!black")
    s += boule(x2, 0, 0.27, "yellow!80!orange")
    # chlorure de sodium : alternance d'ions Na+ (petits) et Cl- (gros) dans le cristal
    x3 = 6.3
    for i in range(2):
        for j in range(2):
            na = (i + j) % 2 == 0
            s += boule(x3 - 0.25 + 0.5 * i, -0.25 + 0.5 * j, 0.15 if na else 0.24, "violet!70!black" if na else "green!45!black")
    noms = [(x0, "\\ce{H2O}", "18{,}0"), (x1, "\\ce{CO2}", "44{,}0"), (x2, "\\ce{SO4^{2-}}", "96{,}1"), (x3, "\\ce{NaCl}", "58{,}5")]
    for x, f_, m_ in noms:
        s += f"\\node[leg,anchor=north] at ({x},-0.7) {{${f_}$}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x},-1.15) {{$M = {m_}$}};\n"
    y = -1.65 if cor else -1.2
    s += (f"\\node[legG,anchor=north west,align=left] at (-0.6,{y}) {{oxygène en rouge, hydrogène en blanc, carbone en gris,\\\\"
          "soufre en jaune ; cristal : ions sodium (violet) et chlorure (vert)};\n")
    if cor:
        s += "\\node[legV,anchor=north west] at (-0.6,-2.55) {masses molaires en g/mol};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_molecules"] = molecules()
FIGURES["ex1_cor"] = molecules(cor=True)


def chaine(etapes, ops, x=0.0, y0=0.0, dy=1.25):
    """Chaîne verticale de boîtes reliées par des flèches portant l'opération."""
    s = ""
    for i, txt in enumerate(etapes):
        s += f"\\node[boite,minimum width=3.4cm] (b{i}) at ({x},{y0 - dy * i:.2f}) {{{txt}}};\n"
    for i, op in enumerate(ops):
        s += f"\\draw[fl] (b{i}.south) -- (b{i + 1}.north);\n\\node[legV,anchor=west] at ({x + 0.15},{y0 - dy * i - dy / 2:.2f}) {{{op}}};\n"
    return s


def sucre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (-3.6,-0.35) rectangle (-2.9,0.35);\n"
    s += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] (-3.6,0.35) -- (-3.35,0.55) -- (-2.65,0.55) -- (-2.9,0.35) -- cycle;\n"
    s += "\\filldraw[fill=otInk!16,draw=otInk!70,line width=0.6pt] (-2.9,-0.35) -- (-2.65,-0.15) -- (-2.65,0.55) -- (-2.9,0.35) -- cycle;\n"
    s += "\\node[leg,anchor=north] at (-3.15,-0.45) {sucre};\n\\draw[fl] (-2.55,0) -- (-1.8,0);\n"
    if cor:
        et = ["$m = 10{,}0$ g", "$n = 2{,}92 \\times 10^{-2}$ mol", "$N = 1{,}76 \\times 10^{22}$", "$N_{\\ce{C}} = 2{,}11 \\times 10^{23}$"]
    else:
        et = ["$m = 10{,}0$ g", "$n = \\ ?$", "$N = \\ ?$", "$N_{\\ce{C}} = \\ ?$"]
    s += chaine(et, ["$\\div M$", "$\\times N_{\\mathrm{A}}$", "$\\times 12$ (atomes C par molécule)"])
    return s + "\\end{tikzpicture}"


FIGURES["en2_sucre"] = sucre()
FIGURES["ex2_cor"] = sucre(cor=True)


def ballons(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otGreen!25] (-0.4,-0.12) rectangle (5.6,0);\n\\draw[otGreenDark,line width=0.7pt] (-0.4,0) -- (5.6,0);\n"
    # ballon d'hélium en l'air, ficelle pendante
    s += "\\shade[ball color=otNavy!35] (1.0,2.6) ellipse (0.62 and 0.72);\n\\draw[otInk!60,line width=0.4pt] (1.0,2.6) ellipse (0.62 and 0.72);\n"
    s += "\\draw[otInk!60,line width=0.5pt] (1.0,1.88) .. controls (0.85,1.4) and (1.15,1.0) .. (1.0,0.55);\n"
    # ballon de dioxyde de carbone posé au sol
    s += "\\shade[ball color=otInk!25] (4.0,0.72) ellipse (0.62 and 0.72);\n\\draw[otInk!60,line width=0.4pt] (4.0,0.72) ellipse (0.62 and 0.72);\n"
    s += "\\node[leg,anchor=west,align=left] at (1.75,2.6) {hélium\\\\$5{,}0$ L};\n"
    s += "\\node[leg,anchor=west,align=left] at (4.7,1.0) {dioxyde de\\\\carbone\\\\$5{,}0$ L};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (1.75,1.75) {$0{,}21$ mol\\\\$0{,}83$ g};\n"
        s += "\\node[legV,anchor=north,align=center] at (4.0,-0.2) {$0{,}21$ mol, $9{,}2$ g};\n"
        s += ("\\node[legG,anchor=north west,align=left] at (-0.4,-0.75) {$5{,}0$ L d’air : $0{,}21$ mol et environ $6{,}0$ g ;\\\\"
              "l’hélium est plus léger que l’air, le dioxyde de carbone plus lourd};\n")
    else:
        s += "\\node[legG,anchor=north west] at (-0.4,-0.2) {mêmes conditions : $20$ °C et $1\\,013$ hPa};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_ballons"] = ballons()
FIGURES["ex3_cor"] = ballons(cor=True)


def eprouvette_ethanol(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otOrange!18] (0,0.15) rectangle (0.8,2.65);\n"
    s += "\\draw[verre] (-0.1,3.6) -- (0,3.5) -- (0,0.15) -- (0.8,0.15) -- (0.8,3.5) -- (0.9,3.6);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] (-0.35,0) rectangle (1.15,0.15);\n"
    for i in range(0, 7):
        y = 0.4 + 0.45 * i
        s += f"\\draw[otInk!70,line width=0.45pt] (0.8,{y:.2f}) -- (0.6,{y:.2f});\n"
    s += "\\draw[otNavy,line width=0.7pt] (0,2.65) -- (0.8,2.65);\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.85,2.65) -- (1.25,2.65);\n\\node[leg,anchor=west] at (1.3,2.65) {$25{,}0$ mL};\n"
    s += "\\node[leg,anchor=north] at (0.4,-0.05) {éthanol};\n"
    if cor:
        s += chaine(["$V = 25{,}0$ mL", "$m = 19{,}8$ g", "$n = 0{,}43$ mol", "$N = 2{,}6 \\times 10^{23}$"],
                    ["$\\times \\rho$", "$\\div M$", "$\\times N_{\\mathrm{A}}$"], x=4.6, y0=3.2, dy=1.15)
    return s + "\\end{tikzpicture}"


FIGURES["en4_ethanol"] = eprouvette_ethanol()
FIGURES["ex4_cor"] = eprouvette_ethanol(cor=True)


FIGURES["en5_preparation"] = ("\\begin{tikzpicture}\n"
                              "\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] (-0.8,0) rectangle (0.8,0.4);\n"
                              "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (-0.5,0.08) rectangle (0.5,0.32);\n"
                              "\\node[font=\\otRegular\\fontsize{9}{10}\\selectfont] at (0,0.2) {? g};\n"
                              "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (-0.35,0.4) -- (-0.45,0.58) -- (0.45,0.58) -- (0.35,0.4) -- cycle;\n"
                              "\\fill[blue!45] (0,0.5) ellipse (0.15 and 0.05);\n"
                              "\\node[leg,anchor=north] at (0,-0.05) {cristaux de\\\\sulfate de cuivre};\n"
                              + fiole(2.8, 0, couleur="blue!18", h_liq=1.85, nom="fiole jaugée\\\\$250{,}0$ mL")
                              + "\\node[leg,anchor=west,align=left] at (3.5,1.2) {$c = 5{,}00 \\times 10^{-2}$\\\\mol/L};\n"
                              "\\draw[fl] (0.9,0.5) -- (2.1,0.7);\n"
                              "\\end{tikzpicture}")

FIGURES["en6_dilution"] = ("\\begin{tikzpicture}\n"
                           + becher(0, 0, nom="solution mère\\\\$c_0 = 0{,}200$ mol/L")
                           + "\\draw[fl] (0.65,0.6) -- (2.3,0.6);\n\\node[legV,anchor=south] at (1.47,0.65) {$V_0 = \\ ?$};\n"
                           + fiole(3.3, 0, h_liq=0, nom="fiole jaugée $100{,}0$ mL\\\\$c_1 = 2{,}00 \\times 10^{-2}$ mol/L")
                           + "\\end{tikzpicture}")


def salle(cor=False):
    s = "\\begin{tikzpicture}\n"
    L, P, H, k = 5.0, 4.0, 2.5, 0.6     # largeur, profondeur, hauteur (m) ; cm par mètre
    dx = dy = 0.5 * P * k * 0.7          # fuyantes de la perspective cavalière
    s += f"\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.6pt] (0,0) rectangle ({L * k},{H * k});\n"
    s += (f"\\draw[otInk!70,line width=0.6pt] (0,{H * k}) -- ({dx:.2f},{H * k + dy:.2f}) -- ({L * k + dx:.2f},{H * k + dy:.2f}) -- ({L * k},{H * k}) "
          f"({L * k + dx:.2f},{H * k + dy:.2f}) -- ({L * k + dx:.2f},{dy:.2f}) -- ({L * k},0);\n")
    s += f"\\node[leg,anchor=north] at ({L * k / 2},-0.05) {{$5{{,}}0$ m}};\n\\node[leg,anchor=east] at (-0.05,{H * k / 2}) {{$2{{,}}5$ m}};\n"
    s += f"\\node[leg,anchor=north west] at ({L * k + dx / 2 + 0.05:.2f},{dy / 2:.2f}) {{$4{{,}}0$ m}};\n"
    x0, w = 4.9, 3.0
    parts = [(78, "otNavy!45"), (21, "otGreen!55"), (1, "otInk!35")]
    yb = 0.2
    cum = 0
    for p, c in parts:
        s += f"\\fill[{c}] ({x0 + w * cum / 100:.3f},{yb}) rectangle ({x0 + w * (cum + p) / 100:.3f},{yb + 0.45});\n"
        cum += p
    s += f"\\draw[otInk!60,line width=0.4pt] ({x0},{yb}) rectangle ({x0 + w},{yb + 0.45});\n"
    s += f"\\node[legN,anchor=south] at ({x0 + w * 0.39:.2f},{yb + 0.5}) {{diazote $78\\ \\%$}};\n"
    s += f"\\node[legV,anchor=north] at ({x0 + w * 0.885:.2f},{yb - 0.05}) {{dioxygène $21\\ \\%$}};\n"
    s += f"\\node[legG,anchor=south] at ({x0 + w / 2},{yb + 1.0}) {{composition en volume}};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (0,-0.7) {$V = 5{,}0 \\times 10^{4}$ L ; $n = 2{,}1 \\times 10^{3}$ mol ;\\\\"
              "dioxygène : $14$ kg ; diazote : $46$ kg ; air : environ $60$ kg};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en7_salle"] = salle()
FIGURES["ex7_cor"] = salle(cor=True)


def aspirine(cor=False):
    s = "\\begin{tikzpicture}\n"
    el = [("C", 9, 12.0, "otInk!55"), ("H", 8, 1.0, "otOrange!60"), ("O", 4, 16.0, "red!55")]
    if not cor:
        for i, (e, n, m, c) in enumerate(el):
            y = -0.7 * i
            s += f"\\node[leg,anchor=east] at (-0.1,{y}) {{$\\ce{{{e}}}$}};\n"
            s += f"\\fill[otNavy!40] (0,{y - 0.2}) rectangle ({0.5 * n},{y + 0.2});\n"
            s += f"\\node[leg,anchor=west] at ({0.5 * n + 0.1},{y}) {{{n} atomes}};\n"
        s += "\\node[legG,anchor=north west] at (-0.4,-1.8) {dictionnaire aspirine : nombre d’atomes de chaque élément};\n"
    else:
        x = 0.0
        k = 0.035   # cm par g/mol
        for e, n, m, c in el:
            w = n * m * k
            s += f"\\fill[{c}] ({x:.3f},0) rectangle ({x + w:.3f},0.5);\n"
            x += w
        s += f"\\draw[otInk!60,line width=0.4pt] (0,0) rectangle ({x:.3f},0.5);\n"
        s += f"\\node[leg,anchor=south] at ({108 * k / 2:.3f},0.55) {{C : $9 \\times 12{{,}}0 = 108$}};\n"
        s += f"\\draw[otMuted,line width=0.4pt] ({108 * k + 4 * k:.3f},0.5) -- ({108 * k + 4 * k:.3f},0.95);\n"
        s += f"\\node[leg,anchor=south] at ({108 * k + 4 * k:.3f},0.95) {{H : $8$}};\n"
        s += f"\\node[leg,anchor=south] at ({(116 + 32) * k:.3f},0.55) {{O : $64$}};\n"
        s += f"\\draw[cote] (0,-0.25) -- ({x:.3f},-0.25);\n\\node[legV,anchor=north] at ({x / 2:.3f},-0.3) {{$M = 108 + 8 + 64 = 180{{,}}0$ g/mol}};\n"
        s += "\\node[legG,anchor=north west] at (0,-0.85) {contribution de chaque élément à la masse molaire (g/mol)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_aspirine"] = aspirine()
FIGURES["ex8_cor"] = aspirine(cor=True)


FIGURES["ex9_cor"] = (r"""\begin{tikzpicture}
\fill[otNavy!40] (0,0) rectangle (3.75,0.45);
\fill[otGreen!55] (0,-0.9) rectangle (3.75,-0.45);
\node[leg,anchor=east] at (-0.1,0.225) {méthode A};
\node[leg,anchor=east] at (-0.1,-0.675) {méthode B};
\node[legN,anchor=west] at (3.85,0.225) {$\dfrac{0{,}180}{24{,}0} = 7{,}5 \times 10^{-3}$ mol};
\node[legV,anchor=west] at (3.85,-0.675) {$\dfrac{0{,}33}{44{,}0} = 7{,}5 \times 10^{-3}$ mol};
\node[legG,anchor=north west] at (-1.9,-1.25) {mêmes quantités de dioxyde de carbone : méthodes en accord};
\end{tikzpicture}""")

FIGURES["en10_serum"] = (r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.8pt] (0,3.4) -- (0,3.0);
\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.8pt,rounded corners=6pt] (-0.8,0) rectangle (0.8,3.0);
\fill[otNavy!12,rounded corners=5pt] (-0.75,0.05) rectangle (0.75,2.4);
\node[leg,align=center] at (0,1.5) {NaCl\\$0{,}9\ \%$};
\draw[otInk!70,line width=0.8pt] (0,0) -- (0,-0.6);
\node[leg,anchor=west,align=left] at (1.0,2.0) {poche de\\$500$ mL};
\node[legG,anchor=west,align=left] at (1.0,0.8) {$0{,}9$ g de sel\\pour $100$ g\\de solution};
\end{tikzpicture}""")

FIGURES["ex10_cor"] = (r"""\begin{tikzpicture}
\fill[otNavy!40] (0,0) rectangle (4.62,0.45);
\fill[red!45] (0,-0.9) rectangle (4.2,-0.45);
\node[leg,anchor=east] at (-0.1,0.225) {sérum};
\node[leg,anchor=east] at (-0.1,-0.675) {plasma};
\node[legN,anchor=west] at (4.72,0.225) {$0{,}154$ mol/L};
\node[leg,anchor=west] at (4.3,-0.675) {$0{,}14$ mol/L};
\node[legG,anchor=north west] at (-1.3,-1.15) {concentrations en ions sodium : valeurs voisines};
\end{tikzpicture}""")

FIGURES["en11_canette"] = (r"""\begin{tikzpicture}
\filldraw[fill=otOrange!12,draw=otInk!70,line width=0.8pt] (0,0) rectangle (1.3,2.6);
\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt] (0,2.6) -- (0.1,2.8) -- (1.2,2.8) -- (1.3,2.6);
\node[leg,align=center] at (0.65,1.3) {$250$\\mL};
\node[leg,anchor=west,align=left] at (1.5,1.9) {boisson énergisante :\\$80$ mg de caféine};
\node[legG,anchor=west,align=left] at (1.5,0.7) {caféine : \ce{C8H10N4O2}};
\end{tikzpicture}""")

FIGURES["en12_bouteille"] = (r"""\begin{tikzpicture}
\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.8pt,rounded corners=8pt] (0,0) rectangle (1.6,2.6);
\fill[otOrange!20,rounded corners=7pt] (0.04,0.04) rectangle (1.56,1.7);
\draw[otOrange!80!black,line width=0.5pt] (0.06,1.7) -- (1.54,1.7);
\filldraw[fill=otInk!30,draw=otInk!70,line width=0.7pt] (0.6,2.6) rectangle (1.0,2.95);
\draw[otMuted,line width=0.4pt] (1.6,0.9) -- (2.0,0.9);
\node[leg,anchor=west] at (2.05,0.9) {butane liquide};
\draw[otMuted,line width=0.4pt] (1.6,2.15) -- (2.0,2.15);
\node[leg,anchor=west] at (2.05,2.15) {butane gazeux};
\node[leg,anchor=north] at (0.8,-0.05) {$13$ kg de butane};
\end{tikzpicture}""")
