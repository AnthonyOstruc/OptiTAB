# -*- coding: utf-8 -*-
"""Figures de la notion « Compter les entités : la mole » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Masses des atomes (masse atomique moyenne × 1,66e-27 kg) et constante d'Avogadro définies une seule fois ici,
relues par verif_503.py. Molécules en modèle compact (couleurs usuelles : O rouge, C gris foncé, H blanc,
N bleu, Cl vert) ; échelle non respectée.
"""
from math import cos, sin, radians

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flO/.style={otOrange!85!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  boite/.style={draw=otNavy,line width=0.7pt,fill=otNavy!5,rounded corners=3pt,align=center,minimum width=4.2cm,minimum height=0.9cm,
               font=\otRegular\fontsize{9.5}{12}\selectfont},
}
"""

FIGURES = {}
NA = 6.02e23
MASSES = {"H": 1.67e-27, "C": 1.99e-26, "N": 2.33e-26, "O": 2.66e-26, "Na": 3.82e-26, "Al": 4.48e-26, "S": 5.32e-26,
          "Cl": 5.89e-26, "Ca": 6.66e-26, "Fe": 9.27e-26, "Cu": 1.06e-25, "Au": 3.27e-25}      # kg
COULEURS = {"H": "white", "C": "otInk!75", "O": "red!70", "N": "blue!60", "Cl": "green!60", "Na": "violet!55",
            "S": "yellow!85!orange", "Ca": "otOrange!55"}


def m_entite(formule):
    return sum(n * MASSES[x] for x, n in formule.items())


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def sci(x, ch=3):
    """Écriture scientifique française : 2,99 \\times 10^{-26}."""
    e = 0
    while abs(x) >= 10:
        x /= 10
        e += 1
    while abs(x) < 1:
        x *= 10
        e -= 1
    m = f"{x:.{ch - 1}f}".replace(".", "{,}")
    return f"{m} \\times 10^{{{e}}}"


def sphere(x, y, r, el):
    return f"\\shade[ball color={COULEURS[el]}] ({x:.3f},{y:.3f}) circle ({r});\n"


def balance(x, y, affiche, nom=None):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.85:.2f},{y + 0.5:.2f}) rectangle ({x + 0.85:.2f},{y + 0.58:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.65:.2f},{y + 0.09:.2f}) rectangle ({x + 0.65:.2f},{y + 0.41:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.2f},{y + 0.25:.2f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== molécules en modèle compact
def eau(x, y):
    a = radians(52)
    return (sphere(x - 0.44 * sin(a), y - 0.44 * cos(a), 0.27, "H") + sphere(x + 0.44 * sin(a), y - 0.44 * cos(a), 0.27, "H")
            + sphere(x, y, 0.42, "O"))


def co2(x, y):
    return sphere(x, y, 0.36, "C") + sphere(x - 0.62, y, 0.4, "O") + sphere(x + 0.62, y, 0.4, "O")


def ch4(x, y):
    s = ""
    for a in (90, 210, 330):
        s += sphere(x + 0.5 * cos(radians(a)), y + 0.5 * sin(radians(a)), 0.26, "H")
    s += sphere(x, y, 0.38, "C") + sphere(x + 0.16, y - 0.14, 0.25, "H")
    return s


def o2(x, y):
    return sphere(x - 0.3, y, 0.4, "O") + sphere(x + 0.3, y, 0.4, "O")


# ====================================================================== cours 1 : masse d'une molécule d'eau
EAU = {"H": 2, "O": 1}


def masse_eau():
    s = "\\begin{tikzpicture}\n"
    s += eau(0, 0)
    s += "\\draw[rappel] (0.25,0.3) -- (1.2,0.75);\n\\node[leg,anchor=west] at (1.22,0.78) {atome O : $2{,}66 \\times 10^{-26}$ kg};\n"
    s += "\\draw[rappel] (0.42,-0.42) -- (1.2,-0.55);\n\\node[leg,anchor=west] at (1.22,-0.55) {atome H : $1{,}67 \\times 10^{-27}$ kg};\n"
    s += "\\node[legN,anchor=north] at (0,-0.85) {molécule d’eau $\\mathrm{H_2O}$};\n"
    s += (f"\\node[legV,anchor=north west,align=left] at (-1.0,-1.45) {{$m = 2 \\times 1{{,}}67 \\times 10^{{-27}} + 2{{,}}66 \\times 10^{{-26}}$\\\\"
          f"$m = {sci(m_entite(EAU))}$ kg}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_masse_eau"] = masse_eau()


# ====================================================================== cours 2 : compter par paquets
def paquets():
    s = "\\begin{tikzpicture}\n"
    # boîte de 12 œufs
    s += "\\filldraw[fill=otInk!10,draw=otInk!60,line width=0.6pt,rounded corners=2pt] (0,0) rectangle (2.1,0.9);\n"
    for i in range(6):
        for j in range(2):
            s += f"\\filldraw[fill=otOrange!15,draw=otOrange!60!black,line width=0.4pt] ({0.2 + 0.34 * i:.2f},{0.25 + 0.4 * j:.2f}) ellipse (0.13 and 0.16);\n"
    s += "\\node[leg,anchor=north] at (1.05,-0.05) {une douzaine :\\\\$12$ œufs};\n"
    # ramette
    for k in range(6):
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.4pt] ({3.0 + 0.04 * k:.2f},{0.1 * k:.2f}) rectangle ({4.6 + 0.04 * k:.2f},{0.1 * k + 0.1:.2f});\n"
    s += "\\filldraw[fill=otNavy!20,draw=otNavy,line width=0.5pt] (3.2,0.62) rectangle (4.6,0.95);\n"
    s += "\\node[leg,anchor=north] at (3.85,-0.05) {une ramette :\\\\$500$ feuilles};\n"
    # mole
    s += "\\filldraw[fill=otGreenDark!8,draw=otGreenDark,line width=0.6pt,rounded corners=4pt] (5.5,0) rectangle (7.6,0.95);\n"
    for k in range(22):
        x = 5.65 + (k * 0.37) % 1.85
        y = 0.15 + 0.22 * ((k * 3) % 4)
        s += f"\\fill[otGreenDark] ({x:.2f},{y:.2f}) circle (0.04);\n"
    s += "\\node[legV,anchor=north] at (6.55,-0.05) {une mole :\\\\$6{,}02 \\times 10^{23}$ entités};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_paquets"] = paquets()


# ====================================================================== cours 3 : la chaîne de calcul
def chaine(valeurs=None):
    """valeurs : None (formules) ou (m, N, n) écrits dans les boîtes."""
    s = "\\begin{tikzpicture}\n"
    textes = ["masse de l’échantillon $m$ (kg)", "nombre d’entités $N$", "quantité de matière $n$ (mol)"]
    if valeurs:
        textes = [f"{t}\\\\{v}" for t, v in zip(textes, valeurs)]
    for k, t in enumerate(textes):
        s += f"\\node[boite] at (0,{-1.9 * k:.2f}) {{{t}}};\n"
    for k, (div, mul) in enumerate((("$\\div\\, m_{\\text{entité}}$", "$\\times\\, m_{\\text{entité}}$"), ("$\\div\\, N_A$", "$\\times\\, N_A$"))):
        y0, y1 = -1.9 * k - 0.5, -1.9 * (k + 1) + 0.5
        s += f"\\draw[fl] (-0.9,{y0:.2f}) -- (-0.9,{y1:.2f});\n\\node[legV,anchor=east] at (-1.0,{(y0 + y1) / 2:.2f}) {{{div}}};\n"
        s += f"\\draw[flO] (0.9,{y1:.2f}) -- (0.9,{y0:.2f});\n\\node[legO,anchor=west] at (1.0,{(y0 + y1) / 2:.2f}) {{{mul}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chaine"] = chaine()


# ====================================================================== cours 4 : une mole de différentes espèces
def tas(x, y, couleur, larg=0.8, haut=0.55):
    return (f"\\filldraw[fill=otInk!12,draw=otInk!55,line width=0.5pt] ({x - 0.95:.2f},{y:.2f}) rectangle ({x + 0.95:.2f},{y + 0.07:.2f});\n"
            f"\\filldraw[fill={couleur},draw=otInk!55,line width=0.5pt] ({x - larg:.2f},{y + 0.07:.2f}) .. controls ({x - larg / 2:.2f},{y + haut:.2f}) and ({x + larg / 2:.2f},{y + haut:.2f}) .. ({x + larg:.2f},{y + 0.07:.2f}) -- cycle;\n")


UNE_MOLE = [("de carbone", {"C": 1}), ("d’eau", EAU), ("de soufre", {"S": 1})]


def une_mole():
    s = "\\begin{tikzpicture}\n"
    s += tas(0, 0, "otInk!80", larg=0.6, haut=0.5)
    # eau : petit bécher
    s += "\\fill[otNavy!18] (2.55,0.02) rectangle (3.25,0.42);\n\\draw[otInk!70,line width=0.7pt] (2.55,0.75) -- (2.55,0) -- (3.25,0) -- (3.25,0.75);\n"
    s += tas(5.8, 0, "yellow!80!orange", larg=0.85, haut=0.65)
    for x, (nom, f) in zip((0, 2.9, 5.8), UNE_MOLE):
        m_g = m_entite(f) * NA * 1000
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.08) {{$1$ mol {nom}\\\\${str(round(m_g, 1)).replace('.', '{,}')}$ g}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-1.0,-1.0) {même nombre d’entités, $6{,}02 \\times 10^{23}$,\\\\mais des masses différentes};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_une_mole"] = une_mole()


# ====================================================================== exercice 1 : CO2 et CH4
CO2, CH4 = {"C": 1, "O": 2}, {"C": 1, "H": 4}


def molecules1(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += co2(0, 0) + ch4(3.6, 0)
    s += "\\node[legN,anchor=north] at (0,-0.75) {dioxyde de carbone $\\mathrm{CO_2}$};\n"
    s += "\\node[legN,anchor=north] at (3.6,-0.75) {méthane $\\mathrm{CH_4}$};\n"
    # légende des couleurs
    for k, el in enumerate(("C", "O", "H")):
        s += sphere(-0.9 + 2.2 * k, -1.55, 0.14, el)
        s += f"\\node[leg,anchor=west] at ({-0.72 + 2.2 * k:.2f},-1.55) {{atome {el}}};\n"
    if cor:
        s += f"\\node[legV,anchor=north] at (0,-1.95) {{$m = {sci(m_entite(CO2))}$ kg}};\n"
        s += f"\\node[legV,anchor=north] at (3.6,-1.95) {{$m = {sci(m_entite(CH4))}$ kg}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_molecules"] = molecules1()
FIGURES["ex1_cor"] = molecules1(cor=True)


# ====================================================================== exercice 2 : la mole, un paquet
N2_A, N2_B = 2.0, 3.01e23     # mol (sachet A) ; nombre d'atomes (sachet B)


def sachets(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (titre, val) in enumerate((("échantillon A : eau", "$n = 2{,}0$ mol"), ("échantillon B : fer", "$N = 3{,}01 \\times 10^{23}$ atomes"))):
        x = 4.3 * k
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x - 2.0:.2f},-0.55) rectangle ({x + 2.0:.2f},0.75);\n"
        s += f"\\node[legN] at ({x:.2f},0.38) {{{titre}}};\n\\node[leg] at ({x:.2f},-0.12) {{{val}}};\n"
    if cor:
        s += f"\\node[legV,anchor=north] at (0,-0.7) {{$N = 2{{,}}0 \\times 6{{,}}02 \\times 10^{{23}}$\\\\$N = 1{{,}}2 \\times 10^{{24}}$ molécules}};\n"
        s += f"\\node[legV,anchor=north] at (4.3,-0.7) {{$n = \\dfrac{{3{{,}}01 \\times 10^{{23}}}}{{6{{,}}02 \\times 10^{{23}}}}$\\\\$n = 0{{,}}500$ mol}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_echantillons"] = sachets()
FIGURES["ex2_cor"] = sachets(cor=True)


# ====================================================================== exercice 3 : clou de fer
M3_CLOU = 5.6e-3     # kg


def clou(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$5{,}6$ g", nom="clou en fer")
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.75,0.62) rectangle (0.55,0.7);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.82,0.55) rectangle (-0.75,0.77);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (0.55,0.62) -- (0.78,0.66) -- (0.55,0.7) -- cycle;\n"
    if cor:
        N = M3_CLOU / MASSES["Fe"]
        s += (f"\\node[legV,anchor=west,align=left] at (1.35,0.25) {{$N = \\dfrac{{5{{,}}6 \\times 10^{{-3}}}}{{9{{,}}27 \\times 10^{{-26}}}} = {sci(N, 2)}$\\\\"
              f"$n = \\dfrac{{{sci(N, 2)}}}{{6{{,}}02 \\times 10^{{23}}}} = 0{{,}}10$ mol}};\n")
    else:
        s += "\\node[leg,anchor=west,align=left] at (1.35,0.25) {masse d’un atome de fer :\\\\$9{,}27 \\times 10^{-26}$ kg};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_clou"] = clou()
FIGURES["ex3_cor"] = clou(cor=True)


# ====================================================================== exercice 4 : morceau de sucre
SUCRE = {"C": 12, "H": 22, "O": 11}
M4_SUCRE = 5.7e-3     # kg


def cube(x, y, a, base, pct, d=0.35):
    """Cube en perspective : face avant base!pct, dessus plus clair, côté plus foncé."""
    avant, dessus, cote = f"{base}!{pct}", f"{base}!{max(2, int(pct * 0.6))}", f"{base}!{min(95, int(pct * 1.35) + 4)}"
    s = f"\\filldraw[fill={avant},draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + a:.2f},{y + a:.2f});\n"
    s += f"\\filldraw[fill={dessus},draw=otInk!60,line width=0.5pt] ({x:.2f},{y + a:.2f}) -- ({x + d:.2f},{y + a + d:.2f}) -- ({x + a + d:.2f},{y + a + d:.2f}) -- ({x + a:.2f},{y + a:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill={cote},draw=otInk!60,line width=0.5pt] ({x + a:.2f},{y:.2f}) -- ({x + a + d:.2f},{y + d:.2f}) -- ({x + a + d:.2f},{y + a + d:.2f}) -- ({x + a:.2f},{y + a:.2f}) -- cycle;\n"
    return s


def sucre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$5{,}7$ g", nom="morceau de sucre")
    s += cube(-0.4, 0.58, 0.65, "otInk", 4, d=0.25)
    if cor:
        me = m_entite(SUCRE)
        s += (f"\\node[legV,anchor=west,align=left] at (1.5,0.8) {{$m_{{\\text{{molécule}}}} = {sci(me)}$ kg\\\\"
              f"$N = {sci(M4_SUCRE / me, 2)}$\\\\$n = {sci(M4_SUCRE / me / NA, 2)}$ mol}};\n")
    else:
        s += "\\node[leg,anchor=west,align=left] at (1.35,0.35) {saccharose :\\\\$\\mathrm{C_{12}H_{22}O_{11}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_sucre"] = sucre()
FIGURES["ex4_cor"] = sucre(cor=True)


# ====================================================================== exercice 5 : 0,25 mol de cuivre
N5 = 0.25    # mol


def cuivre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!65!brown,draw=otInk!65,line width=0.6pt] (0,0) -- (2.2,0) -- (1.9,0.6) -- (0.3,0.6) -- cycle;\n"
    s += "\\filldraw[fill=otOrange!45!brown,draw=otInk!65,line width=0.6pt] (0.3,0.6) -- (1.9,0.6) -- (2.05,0.75) -- (0.45,0.75) -- cycle;\n"
    s += "\\node[leg,anchor=north] at (1.1,-0.05) {lingot de cuivre :\\\\$n = 0{,}25$ mol};\n"
    if cor:
        s += chaine_retour(2.9)
    else:
        s += "\\node[leg,anchor=west,align=left] at (2.6,0.35) {masse d’un atome de cuivre :\\\\$1{,}06 \\times 10^{-25}$ kg \\quad masse du lingot ?};\n"
    return s + "\\end{tikzpicture}"


def chaine_retour(x0):
    N = N5 * NA
    m = N * MASSES["Cu"]
    s = f"\\node[legV,anchor=west,align=left] at ({x0:.2f},0.35) {{$N = 0{{,}}25 \\times 6{{,}}02 \\times 10^{{23}} = {sci(N, 2)}$\\\\"
    s += f"$m = {sci(N, 2)} \\times 1{{,}}06 \\times 10^{{-25}}$\\\\$m = {sci(m, 2)}$ kg, soit $16$ g}};\n"
    return s


FIGURES["en5_cuivre"] = cuivre()
FIGURES["ex5_cor"] = cuivre(cor=True)


# ====================================================================== exercice 6 : 10,0 g de fer et d'aluminium
M6 = 1.00e-2                         # kg
RHO6 = {"Fe": 7.87, "Al": 2.70}      # g/cm³ : côté du cube a = (10,0 / ρ)^(1/3) cm, dessiné à l'échelle 1 cm -> 0,8 cm


def cubes6(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (el, nom) in enumerate((("Fe", "de fer"), ("Al", "d’aluminium"))):
        x = 3.6 * k
        s += balance(x, 0, "$10{,}0$ g", nom=f"cube {nom}")
        a = (10.0 / RHO6[el]) ** (1 / 3) * 0.8
        s += cube(x - a / 2 - 0.1, 0.58, a, "otInk", 45 if el == "Fe" else 15, d=0.25)
        if cor:
            N = M6 / MASSES[el]
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.55) {{$N = {sci(N)}$\\\\$n = {str(round(N / NA, 3)).replace('.', '{,}')}$ mol}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_cubes"] = cubes6()
FIGURES["ex6_cor"] = cubes6(cor=True)


# ====================================================================== exercice 7 : bouteille de dioxygène
O2 = {"O": 2}
M7 = 2.0     # kg


def bouteille(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,rounded corners=8pt] (0,0) rectangle (1.1,2.6);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (0,2.2) .. controls (0,2.75) and (1.1,2.75) .. (1.1,2.2) -- cycle;\n"
    s += "\\filldraw[fill=otInk!50,draw=otInk!70,line width=0.6pt] (0.4,2.62) rectangle (0.7,2.95);\n"
    s += "\\node[leg] at (0.55,1.3) {$\\mathrm{O_2}$};\n"
    s += "\\node[leg,anchor=north] at (0.55,-0.05) {$2{,}0$ kg de dioxygène};\n"
    s += o2(2.4, 1.6)
    s += "\\node[legN,anchor=north] at (2.4,1.1) {molécule $\\mathrm{O_2}$};\n"
    if cor:
        me = m_entite(O2)
        N = M7 / me
        s += (f"\\node[legV,anchor=north west,align=left] at (-0.9,-0.6) {{$m_{{\\mathrm{{O_2}}}} = 2 \\times 2{{,}}66 \\times 10^{{-26}} = {sci(me)}$ kg\\\\"
              f"$N = {sci(N, 2)}$ ; $n = {round(N / NA)}$ mol}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en7_bouteille"] = bouteille()
FIGURES["ex7_cor"] = bouteille(cor=True)


# ====================================================================== exercice 8 : sel de cuisine
NACL = {"Na": 1, "Cl": 1}
M8 = 6.0e-3      # kg


def sel(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$6{,}0$ g", nom="sel de cuisine")
    for k in range(9):
        s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] ({-0.5 + 0.11 * k:.2f},{0.6 + 0.05 * (k % 3):.2f}) rectangle ({-0.42 + 0.11 * k:.2f},{0.68 + 0.05 * (k % 3):.2f});\n"
    s += sphere(2.0, 0.55, 0.22, "Na") + sphere(2.62, 0.55, 0.34, "Cl")
    s += "\\node[legN,anchor=north] at (2.32,0.12) {$\\mathrm{Na^+}$ et $\\mathrm{Cl^-}$};\n"
    if cor:
        me = m_entite(NACL)
        N = M8 / me
        s += (f"\\node[legV,anchor=north west,align=left] at (-1.0,-0.6) {{$m_{{\\mathrm{{NaCl}}}} = 3{{,}}82 \\times 10^{{-26}} + 5{{,}}89 \\times 10^{{-26}} = {sci(me)}$ kg\\\\"
              f"$N = {sci(N, 2)}$ ensembles ; $n = 0{{,}}10$ mol}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en8_sel"] = sel()
FIGURES["ex8_cor"] = sel(cor=True)


# ====================================================================== exercice 9 : Python (éthanol)
ETHANOL = {"C": 2, "H": 6, "O": 1}
M9 = 0.010   # kg


def flacon(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.7pt,rounded corners=4pt] (0,0) rectangle (1.2,1.6);\n"
    s += "\\filldraw[fill=otNavy!14,draw=none] (0.05,0.05) rectangle (1.15,1.0);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (0.4,1.6) rectangle (0.8,1.95);\n"
    s += "\\node[leg,anchor=north] at (0.6,-0.05) {$10$ g d’éthanol\\\\$\\mathrm{C_2H_6O}$};\n"
    if cor:
        me = m_entite(ETHANOL)
        N = M9 / me
        s += (f"\\node[legV,anchor=west,align=left] at (1.6,0.8) {{$m_{{\\text{{molécule}}}} = {sci(me, 4)}$ kg\\\\"
              f"$N = {sci(N)}$\\\\$n = {str(round(N / NA, 3)).replace('.', '{,}')}$ mol}};\n")
    else:
        s += ("\\node[leg,anchor=west,align=left] at (1.6,0.8) {C : $1{,}99 \\times 10^{-26}$ kg\\\\H : $1{,}67 \\times 10^{-27}$ kg\\\\"
              "O : $2{,}66 \\times 10^{-26}$ kg};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en9_flacon"] = flacon()
FIGURES["ex9_cor"] = flacon(cor=True)


# ====================================================================== exercice 10 : paracétamol
PARA = {"C": 8, "H": 9, "N": 1, "O": 2}
M10 = 5.00e-4    # kg


def comprime(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.7pt] (0.9,0.5) ellipse (0.9 and 0.5);\n"
    s += "\\draw[otInk!50,line width=0.5pt] (0.9,0.12) -- (0.9,0.88);\n"
    s += "\\node[leg,anchor=north] at (0.9,-0.08) {comprimé : $500$ mg\\\\de paracétamol};\n"
    s += "\\node[leg,anchor=west] at (2.1,0.5) {$\\mathrm{C_8H_9NO_2}$};\n"
    if cor:
        me = m_entite(PARA)
        N = M10 / me
        s += (f"\\node[legV,anchor=north west,align=left] at (-0.2,-1.0) {{$m_{{\\text{{molécule}}}} = {sci(me)}$ kg\\\\"
              f"$N = {sci(N)}$ molécules ; $n = {sci(N / NA)}$ mol}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en10_comprime"] = comprime()
FIGURES["ex10_cor"] = comprime(cor=True)


# ====================================================================== exercice 11 : bague en or
M11 = 3.0e-3     # kg
HUMAINS = 8.0e9


def bague(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=yellow!60!orange,draw=otOrange!70!black,line width=0.7pt,even odd rule] (0.8,0.7) ellipse (0.8 and 0.55) (0.8,0.7) ellipse (0.62 and 0.4);\n"
    s += "\\node[leg,anchor=north] at (0.8,0.05) {bague en or :\\\\$3{,}0$ g};\n"
    s += "\\node[leg,anchor=west,align=left] at (2.0,0.75) {atome d’or \\ce{^{197}_{79}Au} :\\\\$3{,}27 \\times 10^{-25}$ kg};\n"
    if cor:
        N = M11 / MASSES["Au"]
        s += (f"\\node[legV,anchor=north west,align=left] at (-0.2,-0.85) {{$N = {sci(N, 2)}$ atomes ; $n = {sci(N / NA, 2)}$ mol\\\\"
              f"soit environ ${sci(N / HUMAINS, 2)}$ atomes par être humain}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en11_bague"] = bague()
FIGURES["ex11_cor"] = bague(cor=True)


# ====================================================================== exercice 12 : craie
CRAIE = {"Ca": 1, "C": 1, "O": 3}
M12 = 1.00e-2    # kg


def craie(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$10{,}0$ g", nom="bâton de craie")
    s += "\\filldraw[fill=white,draw=otInk!55,line width=0.6pt] (-0.7,0.6) rectangle (0.6,0.86);\n"
    s += "\\filldraw[fill=white,draw=otInk!55,line width=0.6pt] (0.6,0.73) ellipse (0.06 and 0.13);\n"
    s += "\\node[leg,anchor=west,align=left] at (1.35,0.4) {carbonate de calcium\\\\$\\mathrm{CaCO_3}$ : ions $\\mathrm{Ca^{2+}}$ et $\\mathrm{CO_3^{2-}}$};\n"
    if cor:
        me = m_entite(CRAIE)
        N = M12 / me
        s += (f"\\node[legV,anchor=north west,align=left] at (-1.0,-0.6) {{$m_{{\\mathrm{{CaCO_3}}}} = {sci(me)}$ kg\\\\"
              f"$N = {sci(N)}$ ; $n = {sci(N / NA)}$ mol}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en12_craie"] = craie()
FIGURES["ex12_cor"] = craie(cor=True)


# ====================================================================== reprise du 27/11 (audit) : schémas de corrigé ajoutés
N6_FE, N6_AL = 5, 10      # atomes dessinés : rapport proche de m_Fe / m_Al = 2,07


def pile(xc, y0, n, r, couleur, par_ligne):
    s, k, ligne = "", 0, 0
    while k < n:
        m = min(par_ligne - ligne, n - k)
        for i in range(m):
            x = xc + (i - (m - 1) / 2) * 2.05 * r
            s += f"\\shade[ball color={couleur}] ({x:.3f},{y0 + r + ligne * 1.8 * r:.3f}) circle ({r});\n"
        k += m
        ligne += 1
    return s


def plateaux6():
    """Ex. 6 Q1 : même masse ; les atomes d'aluminium, deux fois plus légers, sont deux fois plus nombreux (balance de Roberval)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (1.5,-0.9) rectangle (2.5,-0.75);\n"
    s += "\\draw[otInk!70,line width=1.4pt] (2.0,-0.75) -- (2.0,0);\n"
    s += "\\draw[otInk!80,line width=1.2pt] (0,0) -- (4.0,0);\n"
    for x in (0.0, 4.0):
        s += f"\\draw[otInk!70,line width=1.0pt] ({x},0) -- ({x},0.3);\n"
        s += f"\\draw[otInk!80,line width=1.2pt] ({x - 0.85:.2f},0.3) -- ({x + 0.85:.2f},0.3);\n"
    s += pile(0.0, 0.3, N6_FE, 0.17, "otInk!65", 3)
    s += pile(4.0, 0.3, N6_AL, 0.12, "otInk!18", 4)
    s += "\\node[leg,anchor=north] at (0,-0.12) {$5$ atomes\\\\de fer};\n"
    s += "\\node[leg,anchor=north] at (4.0,-0.12) {$10$ atomes\\\\d’aluminium};\n"
    s += "\\node[legV,anchor=north west,align=left] at (-0.9,-1.1) {même masse : l’atome d’aluminium étant environ\\\\deux fois plus léger, il en faut deux fois plus};\n"
    return s + "\\end{tikzpicture}"


def ions_craie():
    """Ex. 12 Q1 : un ion calcium (+2) et un ion carbonate (−2) : ensemble neutre."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white,draw=violet!70,line width=1.2pt] (0,0) circle (0.55);\n\\node[leg] at (0,0) {$\\mathrm{Ca^{2+}}$};\n"
    s += "\\filldraw[fill=white,draw=red!70,line width=1.2pt] (2.0,0) circle (0.7);\n\\node[leg] at (2.0,0) {$\\mathrm{CO_3^{\\,2-}}$};\n"
    s += "\\node[legN,anchor=north] at (0,-0.65) {charge $+2$};\n\\node[legN,anchor=north] at (2.0,-0.8) {charge $-2$};\n"
    s += "\\node[legV,anchor=west,align=left] at (3.0,0) {$(+2) + (-2) = 0$ :\\\\un ion de chaque sorte,\\\\formule $\\mathrm{CaCO_3}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_cor0"] = plateaux6()
FIGURES["ex12_cor0"] = ions_craie()
