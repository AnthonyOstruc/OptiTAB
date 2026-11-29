# -*- coding: utf-8 -*-
"""Figures de la notion « Atomes, molécules et transformations chimiques » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque molécule est dessinée atome par atome à partir de sa formule (MOLECULES) ; les équations
illustrées (EQ_*) sont équilibrées et relues par verif_518.py, qui recompte aussi les boules dessinées.
Couleurs conventionnelles des modèles : H blanc, C noir, O rouge, N bleu. Énoncés sans la réponse.
"""
from collections import Counter
from math import cos, radians, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}
COUL = {"H": "white", "C": "black!75", "O": "red!75!black", "N": "blue!70!black", "Fe": "brown!60"}
RAYON = {"H": 0.13, "C": 0.2, "O": 0.2, "N": 0.2, "Fe": 0.22}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def boule(x, y, el):
    return f"\\shade[ball color={COUL[el]}] ({x:.3f},{y:.3f}) circle ({RAYON[el]});\n"


# géométries (positions relatives des atomes, en cm) : l'atome central d'abord
def geom(nom):
    if nom == "H2O":
        return [("O", 0, 0), ("H", -0.24, -0.2), ("H", 0.24, -0.2)]
    if nom == "CO2":
        return [("C", 0, 0), ("O", -0.36, 0), ("O", 0.36, 0)]
    if nom == "O2":
        return [("O", -0.17, 0), ("O", 0.17, 0)]
    if nom == "H2":
        return [("H", -0.11, 0), ("H", 0.11, 0)]
    if nom == "N2":
        return [("N", -0.17, 0), ("N", 0.17, 0)]
    if nom == "CH4":
        return [("H", -0.2, 0.2), ("H", 0.2, 0.2), ("C", 0, 0), ("H", -0.2, -0.2), ("H", 0.2, -0.2)]
    if nom == "NH3":
        return [("H", 0, 0.24), ("N", 0, 0), ("H", -0.24, -0.14), ("H", 0.24, -0.14)]
    if nom == "C":
        return [("C", 0, 0)]
    raise KeyError(nom)


def molecule(x, y, nom):
    """Dessine la molécule ; les H du fond d'abord pour l'empilement."""
    atomes = geom(nom)
    ordre = sorted(atomes, key=lambda a: (a[0] == "H" and a[2] < 0, a[0] != "H"))
    return "".join(boule(x + dx, y + dy, el) for el, dx, dy in ordre)


def compte(noms):
    """Nombre d'atomes de chaque élément pour une liste de molécules dessinées."""
    c = Counter()
    for n in noms:
        for el, _, _ in geom(n):
            c[el] += 1
    return c


# ====================================================================== cours 1 : atomes et légende des couleurs
ATOMES_C = [("H", "hydrogène"), ("C", "carbone"), ("O", "oxygène"), ("N", "azote")]


def atomes_c():
    s = ""
    for i, (el, nom) in enumerate(ATOMES_C):
        x = 2.2 * i
        s += boule(x, 0, el)
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.3) {{{nom}\\\\{el}}};\n"
    return tikz(s)


FIGURES["c_atomes"] = atomes_c()


# ====================================================================== cours 2 : quelques molécules
MOL_C = [("H2O", "eau", "H$_2$O"), ("CO2", "dioxyde\\\\de carbone", "CO$_2$"), ("O2", "dioxygène", "O$_2$"), ("CH4", "méthane", "CH$_4$")]


def molecules_c(noms=True, lettres=None, x_pas=2.4):
    s = ""
    for i, (m, nom, f) in enumerate(MOL_C):
        x = x_pas * i
        s += molecule(x, 0, m)
        if noms:
            s += f"\\node[leg,anchor=north] at ({x:.2f},-0.45) {{{nom}\\\\{f}}};\n"
    return tikz(s)


FIGURES["c_molecules"] = molecules_c()


# ====================================================================== équations illustrées
def equation(gauche, droite, decompte=True, coef_txt=True, y=0.0):
    """gauche / droite : listes de (coefficient, molécule). Molécules dessinées autant de fois que le coefficient."""
    s, x = "", 0.0
    pas = {"H2O": 0.95, "CO2": 1.3, "O2": 0.95, "H2": 0.65, "N2": 0.95, "CH4": 0.85, "NH3": 0.9, "C": 0.6}
    noms_g, noms_d = [], []
    for cote, liste, noms in (("g", gauche, noms_g), ("d", droite, noms_d)):
        for j, (k, m) in enumerate(liste):
            if j:
                s += f"\\node[leg] at ({x + 0.18:.2f},{y:.2f}) {{$+$}};\n"
                x += 0.36
            x0 = x
            for _ in range(k):
                s += molecule(x + pas[m] / 2, y, m)
                noms.append(m)
                x += pas[m]
            if coef_txt:
                f = m.replace("2", "$_2$").replace("4", "$_4$").replace("3", "$_3$")
                s += f"\\node[legN,anchor=north] at ({(x0 + x) / 2:.2f},{y - 0.42:.2f}) {{{k if k > 1 else ''} {f}}};\n"
        if cote == "g":
            s += f"\\draw[flN] ({x + 0.12:.2f},{y:.2f}) -- ({x + 0.82:.2f},{y:.2f});\n"
            xm = x + 0.47
            x += 0.95
    if decompte:
        cg, cd = compte(noms_g), compte(noms_d)
        txt_g = ", ".join(f"{cg[e]} {e}" for e in sorted(cg))
        txt_d = ", ".join(f"{cd[e]} {e}" for e in sorted(cd))
        s += f"\\node[legV,anchor=north] at ({xm / 2:.2f},{y - 0.95:.2f}) {{{txt_g}}};\n"
        s += f"\\node[legV,anchor=north] at ({(xm + 0.5 + x) / 2:.2f},{y - 0.95:.2f}) {{{txt_d}}};\n"
    return s, noms_g, noms_d


EQ_METHANE = ([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")])
FIGURES["c_methane"] = tikz(equation(*EQ_METHANE)[0])


# ====================================================================== cours 3 : masse conservée (flacon fermé)
def balance(x, y, affiche, nom=None, col="otInk"):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.8:.2f},{y + 0.55:.2f}) rectangle ({x + 0.8:.2f},{y + 0.63:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.7:.2f},{y + 0.1:.2f}) rectangle ({x + 0.7:.2f},{y + 0.45:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text={col}] at ({x:.2f},{y + 0.275:.3f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def bouteille(x, y, ballon=0.0, mousse=False):
    """Bouteille posée en (x, y) ; ballon de rayon `ballon` au goulot (0 : ballon vide, plié)."""
    s = f"\\fill[otNavy!12] ({x - 0.42:.2f},{y + 0.04:.2f}) rectangle ({x + 0.42:.2f},{y + 0.5:.2f});\n"
    if mousse:
        for dx, dy in ((-0.2, 0.58), (0.0, 0.62), (0.2, 0.57), (-0.1, 0.7), (0.12, 0.72)):
            s += f"\\draw[otNavy!60,line width=0.4pt] ({x + dx:.2f},{y + dy:.2f}) circle (0.06);\n"
    s += (f"\\draw[verre,rounded corners=3pt] ({x - 0.15:.2f},{y + 1.55:.2f}) -- ({x - 0.15:.2f},{y + 1.25:.2f}) -- ({x - 0.45:.2f},{y + 1.0:.2f}) -- "
          f"({x - 0.45:.2f},{y:.2f}) -- ({x + 0.45:.2f},{y:.2f}) -- ({x + 0.45:.2f},{y + 1.0:.2f}) -- ({x + 0.15:.2f},{y + 1.25:.2f}) -- ({x + 0.15:.2f},{y + 1.55:.2f});\n")
    if ballon > 0:
        s += f"\\filldraw[fill=orange!35,draw=orange!70!black,line width=0.6pt] ({x:.2f},{y + 1.55 + ballon:.2f}) circle ({ballon:.2f});\n"
    else:
        s += f"\\filldraw[fill=orange!35,draw=orange!70!black,line width=0.6pt] ({x - 0.17:.2f},{y + 1.55:.2f}) rectangle ({x + 0.17:.2f},{y + 1.75:.2f});\n"
    return s


M_TOTAL_C = 318.6


def masse_c():
    s = bouteille(0, 0.63) + balance(0, 0, f"${fr(M_TOTAL_C)}$ g", "avant")
    s += bouteille(3.6, 0.63, ballon=0.42, mousse=True) + balance(3.6, 0, f"${fr(M_TOTAL_C)}$ g", "après la réaction")
    s += "\\draw[flN] (1.3,1.5) -- (2.3,1.5);\n"
    s += "\\node[legG,anchor=north] at (1.8,-0.75) {système fermé : rien n’entre, rien ne sort};\n"
    return tikz(s)


FIGURES["c_masse"] = masse_c()


# ====================================================================== tests d'identification (cours et exercice 3)
TESTS = [("eau de chaux", "devient trouble", "dioxyde de carbone"),
         ("bûchette incandescente", "se rallume", "dioxygène"),
         ("flamme", "petite détonation", "dihydrogène"),
         ("sulfate de cuivre anhydre", "devient bleu", "eau")]
LIB_TESTS = {"bûchette incandescente": "bûchette|incandescente", "sulfate de cuivre anhydre": "sulfate|de cuivre|anhydre"}


def tube(x, y):
    return f"\\draw[verre] ({x - 0.22:.2f},{y + 1.6:.2f}) -- ({x - 0.22:.2f},{y + 0.35:.2f}) arc[start angle=180,end angle=360,radius=0.22] -- ({x + 0.22:.2f},{y + 1.6:.2f});\n"


def tests(cor=False, cours=False):
    s = ""
    for i, (test, obs, esp) in enumerate(TESTS):
        x = 2.15 * i
        s += tube(x, 0)
        if i == 0:
            s += f"\\fill[otInk!18] ({x - 0.2:.2f},0.75) -- ({x + 0.2:.2f},0.75) -- ({x + 0.2:.2f},0.35) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
        elif i == 1:
            s += f"\\draw[otOrange!85!black,line width=1.2pt] ({x:.2f},1.95) -- ({x:.2f},1.1);\n\\fill[otOrange] ({x:.2f},1.08) circle (0.07);\n"
        elif i == 2:
            s += f"\\fill[otOrange!70] ({x:.2f},1.85) ellipse (0.08 and 0.16);\n\\draw[otInk!70,line width=0.8pt] ({x:.2f},1.69) -- ({x:.2f},2.1);\n"
        else:
            s += f"\\fill[blue!45] ({x - 0.2:.2f},0.35) -- ({x + 0.2:.2f},0.35) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
        s += f"\\node[legN,num] at ({x:.2f},2.45) {{{i + 1}}};\n"
        t = LIB_TESTS.get(test, test).replace("|", chr(92) * 2)
        s += f"\\node[leg,anchor=north] at ({x:.2f},0.0) {{{t}}};\n"
        o = obs.replace(" ", "\\\\", 1)
        s += f"\\node[legN,anchor=north] at ({x:.2f},-1.45) {{{o}}};\n"
        if cor or cours:
            e = esp.replace(" ", "\\\\", 1) if " " in esp else esp
            s += f"\\node[legV,anchor=north] at ({x:.2f},-2.4) {{{e}}};\n"
    return tikz(s)


FIGURES["c_tests"] = tests(cours=True)
FIGURES["en3_tests"] = tests()
FIGURES["ex3_cor"] = tests(cor=True)


# ====================================================================== exercice 1 : reconnaître des molécules
MOL1 = [("A", "NH3"), ("B", "CO2"), ("C", "CH4")]


def mol1(cor=False):
    s = ""
    for i, (l, m) in enumerate(MOL1):
        x = 2.0 * i
        s += molecule(x, 0, m) + f"\\node[legN,num] at ({x:.2f},0.75) {{{l}}};\n"
        if cor:
            f = m.replace("2", "$_2$").replace("4", "$_4$").replace("3", "$_3$")
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.5) {{{f}}};\n"
    x = 6.4
    for j, (el, nom) in enumerate((("H", "hydrogène"), ("C", "carbone"), ("O", "oxygène"), ("N", "azote"))):
        yy = 0.75 - 0.42 * j
        s += boule(x, yy, el) + f"\\node[leg,anchor=west] at ({x + 0.28:.2f},{yy:.2f}) {{{nom}}};\n"
    return tikz(s)


FIGURES["en1_molecules"] = mol1()
FIGURES["ex1_cor"] = mol1(cor=True)


# ====================================================================== exercice 2 : physique ou chimique ?
SITU2 = [("1", "glaçon qui fond", "physique"), ("2", "bougie qui brûle", "chimique"), ("3", "sucre dans\\\\le thé", "physique"),
         ("4", "clou qui rouille", "chimique"), ("5", "pain grillé", "chimique")]


def vignette(i, x):
    """Petits dessins simples pour chaque situation."""
    if i == 0:
        return f"\\filldraw[fill=cyan!15,draw=cyan!50!black,line width=0.6pt,rounded corners=2pt] ({x - 0.3:.2f},0.25) rectangle ({x + 0.3:.2f},0.8);\n\\fill[cyan!25] ({x - 0.5:.2f},0.05) rectangle ({x + 0.5:.2f},0.22);\n"
    if i == 1:
        return (f"\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.6pt] ({x - 0.2:.2f},0.05) rectangle ({x + 0.2:.2f},0.75);\n"
                f"\\draw[otInk!80,line width=0.6pt] ({x:.2f},0.75) -- ({x:.2f},0.85);\n\\fill[otOrange!70] ({x:.2f},1.0) ellipse (0.08 and 0.16);\n")
    if i == 2:
        return (f"\\draw[verre] ({x - 0.4:.2f},0.85) -- ({x - 0.32:.2f},0.05) -- ({x + 0.32:.2f},0.05) -- ({x + 0.4:.2f},0.85);\n"
                f"\\fill[brown!25] ({x - 0.35:.2f},0.55) -- ({x - 0.32:.2f},0.08) -- ({x + 0.32:.2f},0.08) -- ({x + 0.35:.2f},0.55) -- cycle;\n"
                f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x + 0.05:.2f},0.9) rectangle ({x + 0.3:.2f},1.12);\n")
    if i == 3:
        return (f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({x - 0.055:.3f},0.84) -- ({x + 0.055:.3f},0.84) -- ({x + 0.055:.3f},0.22) -- ({x:.3f},0.03) -- ({x - 0.055:.3f},0.22) -- cycle;\n"
                f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.5pt,rounded corners=1pt] ({x - 0.22:.2f},0.84) rectangle ({x + 0.22:.2f},0.95);\n"
                f"\\fill[brown!65!orange] ({x - 0.01:.3f},0.58) ellipse (0.075 and 0.1);\n\\fill[brown!65!orange] ({x + 0.01:.3f},0.33) ellipse (0.07 and 0.08);\n\\fill[brown!55!orange] ({x + 0.02:.3f},0.74) ellipse (0.05 and 0.04);\n")
    return (f"\\filldraw[fill=brown!45,draw=brown!70!black,line width=0.6pt,rounded corners=4pt] ({x - 0.4:.2f},0.1) rectangle ({x + 0.4:.2f},0.8);\n"
            f"\\filldraw[fill=brown!70!black,draw=brown!70!black] ({x - 0.15:.2f},0.35) rectangle ({x + 0.15:.2f},0.5);\n")


def situations2(cor=False):
    s = ""
    for i, (n, txt, rep) in enumerate(SITU2):
        x = 1.95 * i
        s += vignette(i, x) + f"\\node[legN,num] at ({x:.2f},1.45) {{{n}}};\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{txt if chr(92) in txt else txt.replace(' ', chr(92) * 2, 1)}}};\n"
        if cor:
            s += f"\\node[{'legV' if rep == 'chimique' else 'legN'},anchor=north] at ({x:.2f},-0.95) {{{rep}}};\n"
    return tikz(s)


FIGURES["en2_situations"] = situations2()
FIGURES["ex2_cor"] = situations2(cor=True)


# ====================================================================== exercice 4 : combustion du carbone
EQ_CARBONE = ([(1, "C"), (1, "O2")], [(1, "CO2")])
M4_C, M4_O2 = 12.0, 32.0
FIGURES["en4_barbecue"] = tikz(
    "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (0,0) -- (2.4,0) -- (2.1,-0.5) -- (0.3,-0.5) -- cycle;\n",
    *(f"\\shade[ball color=black!70] ({0.35 + 0.33 * k:.2f},0.16) circle (0.15);\n" for k in range(6)),
    "\\fill[otOrange!60] (0.6,0.4) ellipse (0.1 and 0.2);\n\\fill[otOrange!60] (1.2,0.45) ellipse (0.1 and 0.22);\n\\fill[otOrange!60] (1.8,0.4) ellipse (0.1 and 0.2);\n",
    "\\node[leg,anchor=north] at (1.2,-0.6) {charbon de bois : du carbone C};\n")
FIGURES["ex4_cor"] = tikz(equation(*EQ_CARBONE)[0])


# ====================================================================== exercice 5 : ajuster des équations
EQ_EAU = ([(2, "H2"), (1, "O2")], [(2, "H2O")])
FIGURES["en5_eau"] = tikz(equation([(1, "H2"), (1, "O2")], [(1, "H2O")], decompte=False)[0])
FIGURES["ex5_cor"] = tikz(equation(*EQ_EAU)[0])
FIGURES["ex5_cor2"] = tikz(equation(*EQ_METHANE)[0])


# ====================================================================== exercice 6 : la bouteille fermée puis ouverte
M6_AVANT, M6_OUVERTE = 254.3, 252.1


def lavoisier6(cor=False):
    s = bouteille(0, 0.63) + balance(0, 0, f"${fr(M6_AVANT)}$ g", "1 : avant")
    s += bouteille(3.1, 0.63, ballon=0.42, mousse=True) + balance(3.1, 0, f"${fr(M6_AVANT)}$ g" if cor else "? g", "2 : fermée",
                                                                   "otGreenDark" if cor else "otInk")
    s += bouteille(6.2, 0.63, mousse=True).replace("orange!35", "white").replace("orange!70!black", "white") + balance(6.2, 0, f"${fr(M6_OUVERTE)}$ g", "3 : ouverte")
    if cor:
        s += f"\\node[legV,anchor=north] at (3.1,-0.75) {{fermée : masse conservée}};\n"
        s += f"\\node[legR,anchor=north] at (4.6,-1.2) {{ouverte : $254{{,}}3 - 252{{,}}1 = 2{{,}}2$ g de gaz partis}};\n"
    return tikz(s)


FIGURES["en6_bouteilles"] = lavoisier6()
FIGURES["ex6_cor"] = lavoisier6(cor=True)


# ====================================================================== exercice 7 : combustion du méthane
M7_CH4, M7_O2, M7_CO2 = 16.0, 64.0, 44.0


def gaziniere7():
    s = "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (-0.9,0) rectangle (0.9,0.25);\n"
    for dx in (-0.45, -0.15, 0.15, 0.45):
        s += f"\\fill[blue!45] ({dx:.2f},0.42) ellipse (0.07 and 0.16);\n"
    s += "\\draw[verre] (-0.4,1.0) -- (-0.45,2.2) -- (0.45,2.2) -- (0.4,1.0);\n"
    s += "\\draw[brown!60!black,line width=2.4pt,line cap=round] (-0.47,1.6) -- (-1.45,1.25);\n\\fill[otInk!60] (-0.5,1.52) rectangle (-0.4,1.68);\n"
    s += "\\node[leg,anchor=north] at (-1.3,1.1) {pince en bois};\n"

    for dx, dy in ((-0.36, 1.9), (-0.34, 1.6), (0.37, 1.85), (0.35, 1.5), (-0.1, 2.1), (0.15, 2.1)):
        s += f"\\fill[cyan!45] ({dx:.2f},{dy:.2f}) circle (0.035);\n"
    s += "\\draw[rappel] (0.45,1.85) -- (1.0,1.85);\n\\node[leg,anchor=west] at (1.02,1.85) {verre froid retourné :\\\\buée sur les parois};\n"
    s += "\\node[leg,anchor=north] at (0,-0.05) {brûleur à gaz (méthane)};\n"
    return tikz(s)


FIGURES["en7_gaz"] = gaziniere7()
FIGURES["ex7_cor"] = tikz(equation(*EQ_METHANE)[0])


# ====================================================================== exercice 8 : la chaufferette chimique
M8_FE, M8_O2 = 11.2, 4.8


def chaufferette8():
    s = "\\filldraw[fill=otNavy!8,draw=otNavy,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (2.6,1.6);\n"
    for k in range(18):
        s += f"\\fill[otInk!55] ({0.3 + 0.27 * (k % 8):.2f},{0.35 + 0.35 * (k // 8):.2f}) circle (0.06);\n"
    s += "\\node[leg,anchor=north] at (1.3,-0.05) {sachet : poudre de fer};\n"
    s += "\\draw[flN] (3.7,0.8) -- (2.8,0.8);\n\\node[legN,anchor=south] at (3.25,0.88) {air};\n"
    return tikz(s)


def bilan8():
    """Barres à l'échelle des masses : réactifs (fer + dioxygène) et produit (oxyde de fer)."""
    ech = 0.3                # cm par gramme
    s = f"\\fill[brown!50] (0,0) rectangle ({M8_FE * ech:.3f},0.4);\n"
    s += f"\\fill[red!30] ({M8_FE * ech:.3f},0) rectangle ({(M8_FE + M8_O2) * ech:.3f},0.4);\n"
    s += f"\\node[leg,anchor=south] at ({M8_FE * ech / 2:.2f},0.45) {{fer : $11{{,}}2$ g}};\n"
    s += f"\\node[leg,anchor=south] at ({(M8_FE + M8_O2 / 2) * ech:.2f},0.45) {{dioxygène : $4{{,}}8$ g}};\n"
    s += f"\\fill[brown!75!red] (0,-0.9) rectangle ({(M8_FE + M8_O2) * ech:.3f},-0.5);\n"
    s += f"\\node[legV,anchor=north] at ({(M8_FE + M8_O2) * ech / 2:.2f},-0.95) {{oxyde de fer : $16{{,}}0$ g (même longueur)}};\n"
    s += "\\node[leg,anchor=east] at (-0.1,0.2) {réactifs};\n\\node[leg,anchor=east] at (-0.1,-0.7) {produit};\n"
    return tikz(s)


FIGURES["en8_chaufferette"] = chaufferette8()
FIGURES["ex8_cor"] = bilan8()


# ====================================================================== exercice 9 : la bougie sous le verre
V9 = 0.60                     # L d’air sous le verre
O2_AIR = 0.21


def bougie9(cor=False):
    s = "\\fill[otInk!10] (-1.5,0) rectangle (1.5,-0.15);\n"
    s += "\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.6pt] (-0.15,0) rectangle (0.15,0.7);\n\\draw[otInk!80,line width=0.6pt] (0,0.7) -- (0,0.8);\n"
    if not cor:
        s += "\\fill[otOrange!70] (0,0.95) ellipse (0.07 and 0.15);\n"
    s += "\\draw[verre] (-0.8,0) -- (-0.8,1.6) arc[start angle=180,end angle=0,radius=0.8] -- (0.8,0);\n"
    s += "\\node[leg,anchor=west] at (1.0,1.6) {verre retourné :\\\\$0{,}60$ L d’air};\n"
    if cor:
        for dx, dy in ((-0.6, 1.9), (-0.3, 2.2), (0.2, 2.25), (0.55, 1.95), (0.7, 1.3), (-0.72, 1.2)):
            s += f"\\fill[cyan!50] ({dx:.2f},{dy:.2f}) circle (0.035);\n"
        s += "\\draw[rappel] (0.62,1.95) -- (1.0,0.75);\n\\node[legV,anchor=west] at (1.02,0.75) {buée : de l’eau s’est formée};\n"
        s += "\\node[legR,anchor=west] at (1.02,0.25) {flamme éteinte : plus assez de dioxygène};\n"
    return tikz(s)


FIGURES["en9_bougie"] = bougie9()
FIGURES["ex9_cor"] = bougie9(cor=True)


# ====================================================================== exercice 10 : électrolyse de l'eau
EQ_ELEC = ([(2, "H2O")], [(2, "H2"), (1, "O2")])
V10_A, V10_B = 24.0, 12.0     # mL de gaz recueillis


def electrolyse10(cor=False):
    k = 0.05
    s = "\\fill[otNavy!12] (-1.6,0) rectangle (1.6,1.1);\n\\draw[verre] (-1.7,2.6) -- (-1.7,0) -- (1.7,0) -- (1.7,2.6);\n"
    for x, v, nom in ((-0.7, V10_A, "A"), (0.7, V10_B, "B")):
        h = 2.6
        s += f"\\fill[otNavy!12] ({x - 0.25:.2f},0.5) rectangle ({x + 0.25:.2f},{h - v * k:.2f});\n"
        s += f"\\draw[verre] ({x - 0.25:.2f},0.5) -- ({x - 0.25:.2f},{h:.2f}) -- ({x + 0.25:.2f},{h:.2f}) -- ({x + 0.25:.2f},0.5);\n"
        s += f"\\draw[otInk!70,line width=1.2pt] ({x:.2f},0.05) -- ({x:.2f},0.75);\n"
        s += f"\\node[legN,num] at ({x:.2f},{h + 0.35:.2f}) {{{nom}}};\n"
        txt = f"${fr(v, 0)}$ mL"
        if cor:
            txt += "\\\\dihydrogène" if nom == "A" else "\\\\dioxygène"
        s += f"\\node[{'legV' if cor else 'leg'},anchor={'east' if x < 0 else 'west'}] at ({x - 1.2 if x < 0 else x + 1.2:.2f},{h - v * k / 2:.2f}) {{{txt}}};\n"
        s += f"\\draw[rappel] ({x - 0.3 if x < 0 else x + 0.3:.2f},{h - v * k / 2:.2f}) -- ({x - 1.15 if x < 0 else x + 1.15:.2f},{h - v * k / 2:.2f});\n"
    s += "\\draw[otInk!70,line width=0.7pt] (-0.7,0.05) -- (-0.7,-0.4) -- (-0.07,-0.4);\n\\draw[otInk!70,line width=0.7pt] (0.7,0.05) -- (0.7,-0.4) -- (0.07,-0.4);\n"
    s += "\\draw[otInk!85,line width=2.0pt] (-0.07,-0.53) -- (-0.07,-0.27);\n\\draw[otInk!85,line width=0.8pt] (0.07,-0.66) -- (0.07,-0.14);\n"
    s += "\\node[leg,anchor=south] at (-0.25,-0.35) {$-$};\n\\node[leg,anchor=south] at (0.27,-0.35) {$+$};\n"
    s += "\\node[leg,anchor=north] at (0,-0.72) {générateur};\n"
    return tikz(s)


FIGURES["en10_electrolyse"] = electrolyse10()
FIGURES["ex10_cor"] = electrolyse10(cor=True)
FIGURES["ex10_cor2"] = tikz(equation(*EQ_ELEC)[0])


# ====================================================================== exercice 11 : le réchaud de camping (butane)
M11_BUT, M11_O2, M11_CO2 = 58.0, 208.0, 176.0


def rechaud11():
    s = "\\filldraw[fill=blue!25,draw=otInk!70,line width=0.7pt,rounded corners=5pt] (-0.6,0) rectangle (0.6,1.2);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (-0.2,1.2) rectangle (0.2,1.45);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.5,1.45) rectangle (0.5,1.55);\n"
    s += "\\draw[otInk!75,line width=1.4pt,line cap=round] (-0.45,1.5) -- (-0.7,1.95);\n\\draw[otInk!75,line width=1.4pt,line cap=round] (0.45,1.5) -- (0.7,1.95);\n"
    for dx in (-0.3, -0.1, 0.1, 0.3):
        s += f"\\fill[blue!45] ({dx:.2f},1.7) ellipse (0.05 and 0.13);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt,rounded corners=1pt] (-0.75,1.95) rectangle (0.75,2.6);\n"
    s += "\\draw[otInk!70,line width=2.0pt,line cap=round] (-0.75,2.45) -- (-1.4,2.52);\n"
    s += "\\draw[rappel] (0.6,0.6) -- (1.0,0.6);\n\\node[leg,anchor=west] at (1.02,0.6) {cartouche :\\\\butane liquide sous pression};\n"
    s += "\\draw[rappel] (0.75,2.3) -- (1.0,2.3);\n\\node[leg,anchor=west] at (1.02,2.3) {casserole};\n"
    s += "\\draw[rappel] (0.62,1.8) -- (1.0,1.6);\n\\node[leg,anchor=west] at (1.02,1.6) {supports};\n"
    return tikz(s)


FIGURES["en11_rechaud"] = rechaud11()


def bilan11():
    ech = 0.026              # cm par gramme
    s = ""
    rows = [("réactifs", [("butane", M11_BUT, "blue!35"), ("dioxygène", M11_O2, "red!30")], "dessus"),
            ("produits", [("dioxyde de carbone", M11_CO2, "otInk!30"), ("eau", M11_BUT + M11_O2 - M11_CO2, "cyan!35")], "dessous")]
    for i, (nom, parts, cote) in enumerate(rows):
        y = -1.3 * i
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        x = 0.0
        for j, (n, m, c) in enumerate(parts):
            s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] ({x:.3f},{y - 0.2:.2f}) rectangle ({x + m * ech:.3f},{y + 0.2:.2f});\n"
            anc = ("south " if cote == "dessus" else "north ") + ("west" if j == 0 else "east")
            xl = 0.0 if j == 0 else 266 * ech
            yl = y + 0.22 if cote == "dessus" else y - 0.22
            s += f"\\node[leg,anchor={anc}] at ({xl:.3f},{yl:.2f}) {{{n} : ${fr(m, 0)}$ g}};\n"
            x += m * ech
    s += f"\\node[legV,anchor=north] at ({266 * ech / 2:.2f},-2.1) {{même longueur : $266$ g de chaque côté}};\n"
    return tikz(s)


FIGURES["ex11_cor"] = bilan11()


# ====================================================================== exercice 12 : la voiture à hydrogène
M12_H2, M12_O2, M12_EAU = 4.0, 32.0, 36.0       # kg, proportions de 2 H2 + O2 -> 2 H2O
M12_RESERVOIR = 5.0                             # kg de dihydrogène


def voiture12():
    s = "\\filldraw[fill=otNavy!12,draw=otNavy,line width=0.8pt,rounded corners=5pt] (0,0.35) -- (0,0.85) -- (0.2,0.98) -- (1.1,1.02) -- (1.55,1.5) -- (2.85,1.5) -- (3.35,1.02) -- (4.05,0.92) -- (4.25,0.7) -- (4.25,0.35) -- cycle;\n"
    s += "\\filldraw[fill=cyan!12,draw=otNavy,line width=0.6pt] (1.62,1.08) -- (1.78,1.42) -- (2.12,1.42) -- (2.12,1.08) -- cycle;\n"
    s += "\\filldraw[fill=cyan!12,draw=otNavy,line width=0.6pt] (2.28,1.08) -- (2.28,1.42) -- (2.78,1.42) -- (3.1,1.08) -- cycle;\n"
    for xr in (0.95, 3.3):
        s += f"\\filldraw[fill=otInk!75,draw=otInk!85] ({xr},0.35) circle (0.32);\n\\fill[otInk!25] ({xr},0.35) circle (0.13);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.5pt] (-0.22,0.4) rectangle (0.02,0.5);\n"
    s += "\\filldraw[fill=blue!20,draw=otNavy,line width=0.6pt,dashed,rounded corners=3pt] (1.55,0.5) rectangle (2.7,0.82);\n"
    s += "\\draw[rappel] (2.15,0.82) -- (2.6,1.95);\n\\node[leg,anchor=south] at (2.6,1.95) {réservoir : $5{,}0$ kg de dihydrogène};\n"
    for dx, dy in ((-0.4, 0.47), (-0.6, 0.58), (-0.8, 0.46)):
        s += f"\\fill[cyan!45] ({dx:.2f},{dy:.2f}) circle (0.06);\n"
    s += "\\node[leg,anchor=east] at (-0.95,0.5) {échappement :\\\\vapeur d’eau};\n"
    return tikz(s)


FIGURES["en12_voiture"] = voiture12()
FIGURES["ex12_cor"] = tikz(equation(*EQ_EAU)[0])
