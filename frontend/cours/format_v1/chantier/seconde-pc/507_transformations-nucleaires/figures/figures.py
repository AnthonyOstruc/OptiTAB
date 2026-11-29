# -*- coding: utf-8 -*-
"""Figures de la notion « Transformations nucléaires » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : les petits noyaux sont dessinés nucléon par nucléon (protons rouges, neutrons gris), avec le nombre
exact de chaque ; les gros noyaux sont des sphères de rayon proportionnel à A^(1/3) (même échelle que les
nucléons) ; chaque équation dessinée conserve A et Z. Données relues par verif_507.py.
"""
from math import atan2, cos, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legO/.style={leg,text=otOrange!80!black},
  gros/.style={leg,font=\otRegular\fontsize{11}{13}\selectfont},
  rappel/.style={otMuted,line width=0.45pt},
  num/.style={circle,draw=otNavy,fill=white,line width=0.6pt,inner sep=0.5pt,minimum size=4.4mm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  fl/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.6mm]}},
  flN/.style={otInk!70,line width=0.9pt,-{Stealth[length=2.2mm]}},
  carte/.style={draw=otNavy!60,line width=0.6pt,fill=otNavy!3,rounded corners=4pt},
}
"""

FIGURES = {}
PROTON, NEUTRON = "red!70", "otInk!30"
R_NUC = 0.12                      # rayon d’un nucléon (cm de dessin)


def nota(A, Z, X):
    """Écriture symbolique d’un noyau ou d’une particule."""
    if Z >= 0:
        return "\\ce{^{" + str(A) + "}_{" + str(Z) + "}" + X + "}"
    return "\\ce{^{" + str(A) + "}_{\\textminus " + str(-Z) + "}" + X + "}"     # \textminus : vrai signe moins (mhchem)


def rayon(A):
    """Rayon d’un noyau : proportionnel à A^(1/3), à la même échelle que les nucléons."""
    return R_NUC * A ** (1 / 3)


def point(x, y):
    return f"\\fill[otMuted] ({x:.3f},{y:.3f}) circle (0.025);\n"


# ====================================================================== noyaux dessinés nucléon par nucléon
def positions(n, d):
    pts = []
    for i in range(-5, 6):
        for j in range(-5, 6):
            pts.append(((i + j / 2) * d, j * sqrt(3) / 2 * d))
    pts.sort(key=lambda p: (round(p[0] ** 2 + p[1] ** 2, 6), round(atan2(p[1], p[0]), 6)))
    pts = pts[:n]
    cx, cy = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    return [(x - cx, y - cy) for x, y in pts]


def sortes(A, Z):
    """Répartit Z protons parmi A nucléons, régulièrement."""
    return ["p" if (k + 1) * Z // A > k * Z // A else "n" for k in range(A)]


def noyau(x, y, A, Z, r=R_NUC):
    s = ""
    items = sorted(zip(positions(A, 1.7 * r), sortes(A, Z)), key=lambda t: -t[0][1])
    for (px, py), kd in items:
        s += f"\\shade[ball color={PROTON if kd == 'p' else NEUTRON}] ({x + px:.3f},{y + py:.3f}) circle ({r});\n"
    return s


def legende_nucleons(x, y, r=R_NUC):
    return (f"\\shade[ball color={PROTON}] ({x:.2f},{y:.2f}) circle ({r});\n\\node[leg,anchor=west] at ({x + r + 0.08:.2f},{y:.2f}) {{proton}};\n"
            f"\\shade[ball color={NEUTRON}] ({x + 1.9:.2f},{y:.2f}) circle ({r});\n\\node[leg,anchor=west] at ({x + 1.98 + r:.2f},{y:.2f}) {{neutron}};\n")


def compter(code):
    """Nombre de protons et de neutrons dessinés dans un code TikZ (légende comprise)."""
    return code.count(f"ball color={PROTON}]"), code.count(f"ball color={NEUTRON}]")


# ---------------------------------------------------------------- cours : isotopes de l’hydrogène
ISO_H = [(1, 1, "hydrogène 1", "1 proton"), (2, 1, "deutérium", "1 proton\\\\1 neutron"), (3, 1, "tritium", "1 proton\\\\2 neutrons")]


def isotopes_h():
    s = "\\begin{tikzpicture}\n"
    for i, (A, Z, nom, compo) in enumerate(ISO_H):
        x = 2.7 * i
        s += noyau(x, 0, A, Z, r=0.2)
        s += f"\\node[gros,anchor=north] at ({x},-0.5) {{{nota(A, Z, 'H')}}};\n"
        s += f"\\node[legN,anchor=north] at ({x},-1.2) {{{nom}}};\n\\node[leg,anchor=north] at ({x},-1.65) {{{compo}}};\n"
    s += legende_nucleons(0.6, -3.05, r=0.2)
    return s + "\\end{tikzpicture}"


FIGURES["c_isotopes"] = isotopes_h()

# ---------------------------------------------------------------- exercice 1 : isotopes du carbone
ISO_C = [(12, 6), (13, 6), (14, 6)]


def isotopes_c(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (A, Z) in enumerate(ISO_C):
        x = 2.8 * i
        s += noyau(x, 0, A, Z)
        s += f"\\node[legN,anchor=north] at ({x},-0.65) {{noyau {'ABC'[i]}}};\n"
        if cor:
            s += f"\\node[gros,anchor=north] at ({x},-1.1) {{{nota(A, Z, 'C')}}};\n"
            s += f"\\node[legV,anchor=north] at ({x},-1.85) {{{Z} protons\\\\{A - Z} neutrons}};\n"
    s += legende_nucleons(0.9, -3.2 if cor else -1.4)
    return s + "\\end{tikzpicture}"


FIGURES["en1_carbone"] = isotopes_c()
FIGURES["ex1_cor"] = isotopes_c(cor=True)

# ---------------------------------------------------------------- exercice 10 : fluor 18 et fluor 19
ISO_F = [(18, 9), (19, 9)]


def isotopes_f(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (A, Z) in enumerate(ISO_F):
        x = 3.2 * i
        s += noyau(x, 0, A, Z)
        s += f"\\node[legN,anchor=north] at ({x},-0.7) {{fluor {A}}};\n"
        if cor:
            s += f"\\node[gros,anchor=north] at ({x},-1.15) {{{nota(A, Z, 'F')}}};\n"
            s += f"\\node[legV,anchor=north] at ({x},-1.9) {{{Z} protons\\\\{A - Z} neutrons}};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.7,-3.0) {" + nota(18, 9, "F") + " $\\rightarrow$ " + nota(18, 8, "O")
              + " $+$ " + nota(0, 1, "e") + "\\\\[3pt]$A$ : $18 = 18 + 0$ ; $Z$ : $9 = 8 + 1$};\n")
    s += legende_nucleons(0.4, -4.75 if cor else -1.45)
    return s + "\\end{tikzpicture}"


FIGURES["en10_fluor"] = isotopes_f()
FIGURES["ex10_cor"] = isotopes_f(cor=True)


# ---------------------------------------------------------------- exercice 8 : fusion deutérium-tritium
def iter_fusion(cor=False):
    s = "\\begin{tikzpicture}\n"
    objets = [(0.0, 2, 1, "H", "deutérium"), (1.8, 3, 1, "H", "tritium"), (4.3, 4, 2, "He", "hélium 4"), (5.9, 1, 0, "n", "neutron")]
    for x, A, Z, X, nom in objets:
        s += noyau(x, 0, A, Z)
        s += f"\\node[legN,anchor=north] at ({x},-0.5) {{{nom}}};\n"
        if cor:
            s += f"\\node[gros,anchor=north] at ({x},-0.95) {{{nota(A, Z, X)}}};\n"
    s += "\\node[gros] at (0.9,0) {$+$};\n\\node[gros] at (5.1,0) {$+$};\n\\draw[fl] (2.4,0) -- (3.5,0);\n"
    s += "\\node[legO,anchor=south] at (2.95,0.12) {énergie};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.4,-1.85) {$A$ : $2 + 3 = 4 + 1$\\\\$Z$ : $1 + 1 = 2 + 0$};\n"
    s += legende_nucleons(0.8, -3.1 if cor else -1.5)
    return s + "\\end{tikzpicture}"


FIGURES["en8_iter"] = iter_fusion()
FIGURES["ex8_cor"] = iter_fusion(cor=True)


# ---------------------------------------------------------------- exercice 11 : 4 protons -> hélium 4 + 2 positons
def soleil_reaction(cor=False):
    s = "\\begin{tikzpicture}\n"
    for (x, y) in ((0, 0.25), (0.5, 0.25), (0, -0.25), (0.5, -0.25)):
        s += f"\\shade[ball color={PROTON}] ({x},{y}) circle ({R_NUC});\n"
    s += "\\node[legN,anchor=north] at (0.25,-0.5) {4 protons};\n"
    s += "\\draw[fl] (1.0,0) -- (2.1,0);\n\\node[legO,anchor=south] at (1.55,0.12) {fusion};\n"
    s += noyau(2.8, 0, 4, 2) + "\\node[legN,anchor=north] at (2.8,-0.5) {hélium 4};\n"
    s += "\\node[gros] at (3.8,0) {$+$};\n"
    for y in (0.2, -0.2):
        s += f"\\shade[ball color=yellow!70] (4.65,{y}) circle (0.06);\n"
    s += "\\node[legN,anchor=north] at (4.65,-0.5) {2 positons};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.3,-1.2) {" + "$4$ " + nota(1, 1, "H") + " $\\rightarrow$ " + nota(4, 2, "He")
              + " $+$ $2$ " + nota(0, 1, "e") + "\\\\[3pt]$A$ : $4 = 4 + 0$ ; $Z$ : $4 = 2 + 2$};\n")
    s += legende_nucleons(0.3, -2.75 if cor else -1.3)
    return s + "\\end{tikzpicture}"


FIGURES["en11_soleil"] = soleil_reaction()
FIGURES["ex11_cor"] = soleil_reaction(cor=True)


# ====================================================================== gros noyaux : sphères de rayon ∝ A^(1/3)
def boule(x, y, A, couleur):
    return f"\\shade[ball color={couleur}] ({x:.3f},{y:.3f}) circle ({rayon(A):.3f});\n"


def neutron(x, y):
    return f"\\shade[ball color={NEUTRON}] ({x:.3f},{y:.3f}) circle ({R_NUC});\n"


# ---------------------------------------------------------------- cours : fission de l’uranium 235
FISSION_COURS = [(235, 92, "U"), (1, 0, "n"), (141, 56, "Ba"), (92, 36, "Kr"), (3, None, "n")]


def fission():
    s = "\\begin{tikzpicture}\n"
    s += neutron(-2.0, 0) + "\\draw[flN] (-1.8,0) -- (-0.9,0);\n\\node[leg,anchor=north] at (-2.0,-0.25) {neutron};\n"
    s += boule(0, 0, 235, "otOrange!70") + f"\\node[gros,anchor=north] at (0,{-rayon(235) - 0.08:.3f}) {{{nota(235, 92, 'U')}}};\n"
    s += "\\draw[fl] (0.95,0) -- (1.85,0);\n"
    s += boule(2.75, 0.85, 141, "otNavy!45") + f"\\node[gros,anchor=south] at (2.75,{0.85 + rayon(141) + 0.05:.3f}) {{{nota(141, 56, 'Ba')}}};\n"
    s += boule(2.75, -0.85, 92, "otGreen!60") + f"\\node[gros,anchor=north] at (2.75,{-0.85 - rayon(92) - 0.05:.3f}) {{{nota(92, 36, 'Kr')}}};\n"
    for (x, y), (x2, y2) in (((4.0, 0.55), (4.55, 0.85)), ((4.15, 0), (4.8, 0)), ((4.0, -0.55), (4.55, -0.85))):
        s += neutron(x, y) + f"\\draw[flN] ({x + 0.16:.2f},{y:.2f}) -- ({x2},{y2});\n"
    s += "\\node[leg,anchor=north] at (4.6,-1.0) {3 neutrons};\n"
    s += "\\node[legO,anchor=south] at (4.3,1.2) {+ énergie};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_fission"] = fission()


# ---------------------------------------------------------------- exercice 9 : désintégration de l’uranium 238
def alpha(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += boule(0, 0, 238, "otOrange!70") + f"\\node[gros,anchor=north] at (0,{-rayon(238) - 0.08:.3f}) {{{nota(238, 92, 'U')}}};\n"
    s += "\\draw[fl] (0.95,0) -- (1.85,0);\n"
    s += boule(2.75, 0, 234, "otNavy!40") + f"\\node[gros,anchor=north] at (2.75,{-rayon(234) - 0.08:.3f}) {{{nota(234, 90, 'Th')}}};\n"
    s += "\\node[gros] at (3.8,0) {$+$};\n"
    s += noyau(4.45, 0, 4, 2)
    if cor:
        s += f"\\node[gros,anchor=north] at (4.45,-0.38) {{{nota(4, 2, 'He')}}};\n"
        s += "\\node[legV,anchor=north west,align=left] at (-0.6,-1.75) {$A$ : $238 = 234 + 4$\\\\$Z$ : $92 = 90 + 2$};\n"
    else:
        s += "\\node[gros,anchor=north] at (4.45,-0.38) {?};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_alpha"] = alpha()
FIGURES["ex9_cor"] = alpha(cor=True)


# ---------------------------------------------------------------- exercice 12 : réaction en chaîne
def u_icone(x, y):
    return boule(x, y, 235, "otOrange!70")


def chaine(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += neutron(-1.5, 0) + "\\draw[flN] (-1.35,0) -- (-0.8,0);\n" + u_icone(0, 0)
    gen1 = [(2.6, 1.6), (2.6, 0), (2.6, -1.6)]
    if not cor:
        for (x, y) in gen1:
            s += f"\\draw[flN] (0.65,{y * 0.25:.2f}) -- ({x - 0.8:.2f},{y:.2f});\n" + u_icone(x, y)
            for dy in (0.55, 0, -0.55):
                s += f"\\draw[flN] ({x + 0.78:.2f},{y + dy * 0.4:.2f}) -- ({x + 1.5:.2f},{y + dy:.2f});\n" + neutron(x + 1.62, y + dy)
        s += "\\node[legN,anchor=north] at (0,-0.85) {1 fission};\n\\node[legN,anchor=north] at (2.6,-2.45) {3 fissions};\n"
        s += "\\node[legN,anchor=west] at (4.5,0) {9 neutrons};\n"
    else:
        # deux neutrons sur trois absorbés par les barres de contrôle, un seul provoque une nouvelle fission
        s += "\\fill[otInk!55] (1.55,0.75) rectangle (1.75,2.2);\n\\fill[otInk!55] (1.55,-0.75) rectangle (1.75,-2.2);\n"
        s += "\\draw[flN] (0.6,0.35) -- (1.45,1.25);\n\\draw[flN] (0.6,-0.35) -- (1.45,-1.25);\n"
        s += "\\draw[flN] (0.75,0) -- (2.0,0);\n" + u_icone(2.75, 0)
        s += "\\fill[otInk!55] (4.3,0.75) rectangle (4.5,2.2);\n\\fill[otInk!55] (4.3,-0.75) rectangle (4.5,-2.2);\n"
        s += "\\draw[flN] (3.35,0.35) -- (4.2,1.25);\n\\draw[flN] (3.35,-0.35) -- (4.2,-1.25);\n"
        s += "\\draw[flN] (3.5,0) -- (4.95,0);\n" + neutron(5.1, 0)
        s += "\\draw[rappel] (1.65,2.2) -- (1.65,2.55);\n\\node[leg,anchor=south] at (1.65,2.55) {barre de contrôle};\n"
        s += "\\node[legV,anchor=north] at (2.75,-2.4) {1 fission à chaque étape :\\\\réaction entretenue, maîtrisée};\n"
    s += "\\node[legG,anchor=north west] at (-1.7,-3.3) {noyaux formés non représentés};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_chaine"] = chaine()
FIGURES["ex12_cor"] = chaine(cor=True)


# ====================================================================== cartes et équations
def cartes_nature():
    lignes = [("physique", "mêmes espèces chimiques", "$\\mathrm{H_2O(s) \\rightarrow H_2O(l)}$", "legN"),
              ("chimique", "nouvelles espèces, mêmes éléments", "$\\mathrm{C + O_2 \\rightarrow CO_2}$", "legV"),
              ("nucléaire", "noyaux modifiés, nouveaux éléments", nota(14, 6, "C") + " $\\rightarrow$ " + nota(14, 7, "N") + " $+$ " + nota(0, -1, "e"), "legR")]
    s = "\\begin{tikzpicture}\n"
    for i, (titre, regle, ex, st) in enumerate(lignes):
        y = -1.55 * i
        s += f"\\path[carte] (0,{y - 1.3:.2f}) rectangle (8.6,{y:.2f});\n"
        s += f"\\node[{st},anchor=west,font=\\otRegular\\fontsize{{11}}{{13}}\\selectfont] at (0.15,{y - 0.65:.2f}) {{{titre}}};\n"
        s += f"\\node[leg,anchor=west] at (2.1,{y - 0.38:.2f}) {{{regle}}};\n"
        s += f"\\node[leg,anchor=west] at (2.1,{y - 0.92:.2f}) {{{ex}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_nature"] = cartes_nature()

ECRITURES2 = [("a", "$\\mathrm{I_2(s) \\rightarrow I_2(g)}$", "physique : sublimation", "legN"),
              ("b", "$\\mathrm{2\\,H_2 + O_2 \\rightarrow 2\\,H_2O}$", "chimique", "legV"),
              ("c", nota(2, 1, "H") + " $+$ " + nota(3, 1, "H") + " $\\rightarrow$ " + nota(4, 2, "He") + " $+$ " + nota(1, 0, "n"), "nucléaire : fusion", "legR"),
              ("d", nota(238, 92, "U") + " $\\rightarrow$ " + nota(234, 90, "Th") + " $+$ " + nota(4, 2, "He"), "nucléaire", "legR")]


def ecritures(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (lettre, ecr, classe, st) in enumerate(ECRITURES2):
        y = -1.0 * i
        s += f"\\path[carte] (0,{y - 0.8:.2f}) rectangle ({8.2 if cor else 5.6},{y:.2f});\n"
        s += f"\\node[legN,anchor=west] at (0.12,{y - 0.4:.2f}) {{({lettre})}};\n"
        s += f"\\node[gros,anchor=west] at (0.65,{y - 0.4:.2f}) {{{ecr}}};\n"
        if cor:
            s += f"\\node[{st},anchor=east] at (8.05,{y - 0.4:.2f}) {{{classe}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_ecritures"] = ecritures()
FIGURES["ex2_cor"] = ecritures(cor=True)

# exercice 4 : particule ou noyau manquant
EQ4 = [  # (réactifs, produits connus, manquant) ; chaque terme : (coef, A, Z, symbole)
    ([(1, 210, 84, "Po")], [(1, 206, 82, "Pb")], (1, 4, 2, "He")),
    ([(1, 60, 27, "Co")], [(1, 60, 28, "Ni")], (1, 0, -1, "e")),
    ([(1, 15, 8, "O")], [(1, 15, 7, "N")], (1, 0, 1, "e")),
    ([(1, 235, 92, "U"), (1, 1, 0, "n")], [(1, 94, 38, "Sr"), (1, 140, 54, "Xe")], (2, 1, 0, "n")),
]


def terme(c, A, Z, X):
    return ("" if c == 1 else f"${c}$\\,") + nota(A, Z, X)


def equations4(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (reac, prod, manq) in enumerate(EQ4):
        y = -1.0 * i
        txt = " $+$ ".join(terme(*t) for t in reac) + " $\\rightarrow$ " + " $+$ ".join(terme(*t) for t in prod) + " $+$ "
        s += f"\\node[legN,anchor=west] at (0,{y}) {{({'abcd'[i]})}};\n\\node[gros,anchor=west] (e{i}) at (0.55,{y}) {{{txt}}};\n"
        if cor:
            s += f"\\node[gros,anchor=west,text=otGreenDark] at (e{i}.east) {{{terme(*manq)}}};\n"
        else:
            s += f"\\node[gros,anchor=west,draw=otNavy!60,minimum width=0.7cm,minimum height=0.6cm] at ([xshift=2pt]e{i}.east) {{?}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_equations"] = equations4()
FIGURES["ex4_cor"] = equations4(cor=True)


# ====================================================================== chaîne énergétique d’une centrale (cours)
def chaine_energie():
    s = "\\begin{tikzpicture}\n"
    boites = [(4.2, "réacteur"), (2.4, "turbine"), (0.6, "alternateur")]
    for y, nom in boites:
        s += f"\\filldraw[fill=otNavy!8,draw=otNavy,line width=0.7pt,rounded corners=3pt] (-1.3,{y - 0.35}) rectangle (1.3,{y + 0.35});\n"
        s += f"\\node[legN] at (0,{y}) {{{nom}}};\n"
    s += "\\draw[fl] (0,5.6) -- (0,4.6);\n\\node[leg,anchor=west] at (0.15,5.1) {énergie nucléaire (noyaux d’uranium)};\n"
    s += "\\draw[fl] (0,3.8) -- (0,2.8);\n\\node[leg,anchor=west] at (0.15,3.3) {énergie thermique (vapeur d’eau)};\n"
    s += "\\draw[fl] (0,2.0) -- (0,1.0);\n\\node[leg,anchor=west] at (0.15,1.5) {énergie mécanique (rotation)};\n"
    s += "\\draw[fl] (0,0.2) -- (0,-0.8);\n\\node[leg,anchor=west] at (0.15,-0.3) {énergie électrique};\n"
    s += "\\draw[otOrange!80!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.4,2.4) -- (2.3,2.4);\n"
    s += "\\node[legO,anchor=west,align=left] at (2.4,2.4) {énergie thermique cédée\\\\au fleuve ou à l’air};\n"
    s += "\\draw[otOrange!80!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.4,0.6) -- (2.3,0.6);\n"
    s += "\\node[legO,anchor=west] at (2.4,0.6) {pertes thermiques};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_centrale"] = chaine_energie()


# ====================================================================== exercice 3 : le Soleil
def soleil(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=yellow!60,outer color=otOrange!85] (0,0) circle (1.6);\n"
    s += "\\draw[otOrange!60!black,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) circle (1.12);\n"
    s += "\\shade[inner color=white,outer color=yellow!80] (0,0) circle (0.4);\n"
    for y, cible, texte in ((1.3, (0.15, 0.2), "cœur : environ\\\\15 millions de °C"), (0.05, (0.8, 0.0), "zone radiative"),
                            (-1.0, (1.3, -0.45), "zone convective")):
        s += f"\\draw[rappel] (2.05,{y}) -- ({cible[0]},{cible[1]});\n" + point(*cible)
        s += f"\\node[leg,anchor=west,align=left] at (2.1,{y}) {{{texte}}};\n"
    for a in (150, 180, 210):
        x1, y1 = 1.7 * cos(radians(a)), 1.7 * sin(radians(a))
        x2, y2 = 2.3 * cos(radians(a)), 2.3 * sin(radians(a))
        s += f"\\draw[otOrange!80!black,line width=0.9pt,-{{Stealth[length=1.8mm]}}] ({x1:.2f},{y1:.2f}) -- ({x2:.2f},{y2:.2f});\n"
    s += "\\node[legO,anchor=south] at (-2.0,1.3) {rayonnement};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-2.95,-1.85) {fusion dans le cœur :\\\\$4$ " + nota(1, 1, "H") + " $\\rightarrow$ "
              + nota(4, 2, "He") + " $+$ $2$ " + nota(0, 1, "e") + "\\\\énergie libérée transportée vers la surface,\\\\puis émise sous forme de rayonnement};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en3_soleil"] = soleil()
FIGURES["ex3_cor"] = soleil(cor=True)


# ====================================================================== exercice 5 : uranium naturel et enrichi
U5 = {"naturel": 0.7, "enrichi": 4.0}     # pourcentage en masse d’uranium 235
L5 = 7.0


def uranium(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (nom, p) in enumerate(U5.items()):
        y = -1.95 * i
        x5 = L5 * p / 100
        s += f"\\fill[otNavy!35] (0,{y}) rectangle ({L5 - x5:.3f},{y + 0.5});\n\\fill[otOrange!85] ({L5 - x5:.3f},{y}) rectangle ({L5},{y + 0.5});\n"
        s += f"\\draw[otInk!70,line width=0.6pt] (0,{y}) rectangle ({L5},{y + 0.5});\n"
        s += f"\\node[legN,anchor=south west] at (0,{y + 0.55}) {{uranium {nom}}};\n"
        s += f"\\node[leg,anchor=north west] at (0,{y - 0.05}) {{uranium 238 : ${fr(100 - p)}$ \\%}};\n"
        s += f"\\draw[rappel] ({L5 - x5 / 2:.3f},{y:.2f}) -- ({L5 - x5 / 2:.3f},{y - 0.35:.2f});\n"
        s += f"\\node[legO,anchor=north east] at ({L5 + 0.25:.2f},{y - 0.35:.2f}) {{uranium 235 : ${fr(p)}$ \\%}};\n"
        if cor:
            s += f"\\node[legV,anchor=west] at ({L5 + 0.15:.2f},{y + 0.25:.2f}) {{${fr(10 * p, 0)}$ g/kg}};\n"
    return s + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


FIGURES["en5_uranium"] = uranium()
FIGURES["ex5_cor"] = uranium(cor=True)


# ====================================================================== exercice 6 : schéma d’une centrale
def centrale(cor=False):
    s = "\\begin{tikzpicture}\n"
    # réacteur et combustible
    s += "\\filldraw[fill=otNavy!10,draw=otInk!75,line width=0.8pt,rounded corners=8pt] (0.2,0.4) rectangle (1.6,2.8);\n"
    for x in (0.5, 0.75, 1.0, 1.25):
        s += f"\\fill[otOrange!85] ({x},0.8) rectangle ({x + 0.12},2.2);\n"
    # circuit primaire
    s += "\\draw[red!65,line width=1.4pt,-{Stealth[length=2mm]}] (1.6,2.4) -- (2.4,2.4);\n"
    s += "\\draw[blue!55,line width=1.4pt,-{Stealth[length=2mm]}] (2.4,0.9) -- (1.6,0.9);\n"
    # générateur de vapeur
    s += "\\filldraw[fill=otNavy!6,draw=otInk!75,line width=0.8pt,rounded corners=6pt] (2.4,0.6) rectangle (3.4,2.8);\n"
    s += "\\draw[red!65,line width=1.0pt] (2.4,2.4) -- (2.9,2.4) -- (2.9,1.0) -- (2.4,1.0);\n"
    # vapeur vers la turbine
    s += "\\draw[otInk!50,line width=1.4pt,-{Stealth[length=2mm]}] (3.4,2.5) -- (4.2,2.5);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.8pt] (4.2,2.1) -- (4.2,2.9) -- (5.4,3.2) -- (5.4,1.8) -- cycle;\n"
    # arbre et alternateur
    s += "\\draw[otInk!75,line width=2pt] (5.4,2.5) -- (5.95,2.5);\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (6.4,2.5) circle (0.45);\n\\node[legN] at (6.4,2.5) {G};\n"
    s += "\\draw[otOrange!80!black,line width=1.0pt,-{Stealth[length=2mm]}] (6.85,2.5) -- (7.6,2.5);\n"
    # condenseur et eau du fleuve
    s += "\\draw[otInk!50,line width=1.4pt,-{Stealth[length=2mm]}] (4.8,1.9) -- (4.8,1.15);\n"
    s += "\\filldraw[fill=otNavy!6,draw=otInk!75,line width=0.8pt,rounded corners=4pt] (4.2,0.3) rectangle (5.4,1.1);\n"
    s += "\\draw[blue!55,line width=1.4pt,-{Stealth[length=2mm]}] (4.2,0.6) -- (3.4,0.6);\n"
    s += "\\draw[blue!70,line width=1.0pt,-{Stealth[length=2mm]}] (6.3,0.85) -- (5.45,0.85);\n"
    s += "\\draw[blue!70,line width=1.0pt,-{Stealth[length=2mm]}] (5.45,0.5) -- (6.3,0.5);\n"
    if cor:
        lab = [((0.9, 3.0), "1 : réacteur", "south"), ((2.9, 0.45), "2 : générateur\\\\de vapeur", "north"), ((4.8, 3.35), "3 : turbine", "south"),
               ((5.6, 1.95), "4 : alternateur", "north west"), ((4.25, 0.2), "5 : condenseur", "north west")]
        for (x, y), t, a in lab:
            s += f"\\node[leg,anchor={a}] at ({x},{y}) {{{t}}};\n"
        s += "\\node[legO,anchor=west] at (7.65,2.5) {réseau};\n\\node[legN,anchor=west] at (6.35,0.68) {eau du fleuve};\n"
        s += "\\node[legV,anchor=north west,align=left] at (0.0,-0.6) {1 : nucléaire $\\rightarrow$ thermique\\\\3 : thermique $\\rightarrow$ mécanique\\\\4 : mécanique $\\rightarrow$ électrique\\\\5 : énergie thermique cédée au fleuve};\n"
    else:
        for (x, y), n in (((0.9, 3.15), 1), ((2.9, 3.15), 2), ((4.8, 3.5), 3), ((6.4, 3.2), 4), ((4.8, -0.05), 5)):
            s += f"\\node[num] at ({x},{y}) {{{n}}};\n"
        s += "\\node[legO,anchor=west] at (7.65,2.5) {réseau};\n\\node[legN,anchor=west] at (6.35,0.68) {eau du fleuve};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_centrale"] = centrale()
FIGURES["ex6_cor"] = centrale(cor=True)


# ====================================================================== exercice 7 : 1 g d’uranium et des barils de pétrole
E_U = 8.2e10          # J libérés par la fission de 1 g d’uranium 235
E_PETROLE = 4.2e7     # J libérés par la combustion de 1 kg de pétrole
M_BARIL = 135         # kg de pétrole dans un baril
M_PETROLE = E_U / E_PETROLE                     # kg de pétrole équivalents à 1 g d’uranium 235
N_BARILS = round(M_PETROLE / M_BARIL)


def baril(x, y, h=0.62, w=0.42):
    return (f"\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.5pt] ({x - w / 2:.3f},{y:.3f}) rectangle ({x + w / 2:.3f},{y + h:.3f});\n"
            f"\\draw[otInk!25,line width=0.6pt] ({x - w / 2:.3f},{y + h / 3:.3f}) -- ({x + w / 2:.3f},{y + h / 3:.3f}) "
            f"({x - w / 2:.3f},{y + 2 * h / 3:.3f}) -- ({x + w / 2:.3f},{y + 2 * h / 3:.3f});\n")


def pastille(x, y):
    return (f"\\filldraw[fill=otOrange!70,draw=otInk!75,line width=0.5pt] ({x - 0.18:.2f},{y:.2f}) rectangle ({x + 0.18:.2f},{y + 0.3:.2f});\n"
            f"\\filldraw[fill=otOrange!40,draw=otInk!75,line width=0.5pt] ({x:.2f},{y + 0.3:.2f}) ellipse (0.18 and 0.06);\n")


def bidon(x, y):
    """Petit bidon de 1 kg de pétrole (un baril en contient 135 kg : on ne dessine pas un baril pour 1 kg)."""
    return (f"\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.5pt,rounded corners=1.5pt] ({x - 0.15:.2f},{y:.2f}) rectangle ({x + 0.15:.2f},{y + 0.36:.2f});\n"
            f"\\fill[otInk!80] ({x - 0.05:.2f},{y + 0.36:.2f}) rectangle ({x + 0.05:.2f},{y + 0.44:.2f});\n")


def energie(cor=False):
    s = "\\begin{tikzpicture}\n" + pastille(0, 0)
    s += "\\node[leg,anchor=north] at (0,-0.1) {1 g d’uranium 235};\n"
    if not cor:
        s += "\\node[legO,anchor=north] at (0,-0.55) {fission : $8{,}2 \\times 10^{10}$ J};\n"
        s += bidon(4.0, 0) + "\\node[leg,anchor=north] at (4.0,-0.1) {1 kg de pétrole};\n"
        s += "\\node[legO,anchor=north] at (4.0,-0.55) {combustion : $4{,}2 \\times 10^{7}$ J};\n"
    else:
        s += "\\node[gros] at (1.15,0.45) {$=$};\n"
        for k in range(N_BARILS):
            s += baril(1.9 + 0.55 * (k % 7), 0.85 - 0.85 * (k // 7))
        s += "\\node[leg,anchor=north west] at (1.65,-0.1) {barils de $135$ kg de pétrole};\n"
        s += f"\\node[legV,anchor=north west,align=left] at (-1.3,-0.75) {{environ $2$ tonnes de pétrole (environ ${N_BARILS}$ barils)\\\\libèrent autant d’énergie que la fission\\\\de $1$ g d’uranium 235}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_energie"] = energie()
FIGURES["ex7_cor"] = energie(cor=True)


# ====================================================================== reprise du 27/11 (audit) : conservations, schémas de corrigé
def radium():
    """Cours II : désintégration du radium 226 ; conservation du nombre de masse et du nombre de charge."""
    s = "\\begin{tikzpicture}\n"
    s += boule(0, 0, 226, "otOrange!70") + f"\\node[gros,anchor=north] at (0,{-rayon(226) - 0.08:.3f}) {{{nota(226, 88, 'Ra')}}};\n"
    s += "\\draw[fl] (0.95,0) -- (1.85,0);\n"
    s += boule(2.75, 0, 222, "otNavy!40") + f"\\node[gros,anchor=north] at (2.75,{-rayon(222) - 0.08:.3f}) {{{nota(222, 86, 'Rn')}}};\n"
    s += "\\node[gros] at (3.8,0) {$+$};\n"
    s += noyau(4.45, 0, 4, 2)
    s += f"\\node[gros,anchor=north] at (4.45,-0.38) {{{nota(4, 2, 'He')}}};\n"
    s += "\\node[legV,anchor=north west,align=left] at (-0.8,-1.75) {nombre de masse $A$ : $226 = 222 + 4$\\\\nombre de charge $Z$ : $88 = 86 + 2$};\n"
    s += "\\node[legG,anchor=north west] at (-0.8,-2.7) {les éléments changent : Ra devient Rn ;\\\\noyaux à l’échelle ($r \\propto A^{1/3}$)};\n"
    return s + "\\end{tikzpicture}"


def c14_n14():
    """Ex. 1 Q4 : même nombre de masse, mais 6 protons pour le carbone 14 et 7 pour l'azote 14."""
    s = "\\begin{tikzpicture}\n"
    for k, (Z, nom, sym) in enumerate(((6, "carbone 14", "C"), (7, "azote 14", "N"))):
        x = 3.0 * k
        s += noyau(x, 0, 14, Z)
        s += f"\\node[gros,anchor=north] at ({x},-0.62) {{{nota(14, Z, sym)}}};\n"
        s += f"\\node[leg,anchor=north] at ({x},-1.25) {{{nom} :\\\\${Z}$ protons\\\\${14 - Z}$ neutrons}};\n"
    s += legende_nucleons(-0.4, -2.85)
    s += "\\node[legV,anchor=north west,align=left] at (-0.9,-3.15) {même $A = 14$, mais $Z$ différent :\\\\deux éléments différents, pas des isotopes};\n"
    return s + "\\end{tikzpicture}"


def arbre_fissions(etapes=4):
    """Ex. 12 Q2 : sans contrôle, chaque fission en provoque trois : 1, 3, 9, 27 fissions."""
    s = "\\begin{tikzpicture}\n"
    pas, dy = 0.21, 0.85
    niveaux = [[(k - (3 ** (etapes - 1) - 1) / 2) * pas for k in range(3 ** (etapes - 1))]]
    for _ in range(etapes - 1):
        enf = niveaux[0]
        niveaux.insert(0, [sum(enf[3 * i:3 * i + 3]) / 3 for i in range(len(enf) // 3)])
    for n, xs in enumerate(niveaux):
        y = -dy * n
        if n > 0:
            for i, x in enumerate(xs):
                xp = niveaux[n - 1][i // 3]
                s += f"\\draw[otInk!35,line width=0.4pt] ({xp:.3f},{y + dy - 0.09:.3f}) -- ({x:.3f},{y + 0.09:.3f});\n"
        for x in xs:
            s += f"\\fill[otOrange!85!black] ({x:.3f},{y:.3f}) circle (0.075);\n"
        s += f"\\node[leg,anchor=west] at ({niveaux[-1][-1] + 0.35:.3f},{y:.3f}) {{étape {n + 1} : ${len(xs)}$ fission{'s' if len(xs) > 1 else ''}}};\n"
    s += f"\\node[legG,anchor=north west] at ({niveaux[-1][0] - 0.1:.3f},{-dy * (etapes - 1) - 0.3:.3f}) {{chaque fission libère $3$ neutrons qui provoquent $3$ fissions}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_conservation"] = radium()
FIGURES["ex1_cor2"] = c14_n14()
FIGURES["ex6_cor3"] = chaine_energie()
FIGURES["ex12_cor0"] = arbre_fissions()
