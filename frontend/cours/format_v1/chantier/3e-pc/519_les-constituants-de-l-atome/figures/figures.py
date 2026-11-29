# -*- coding: utf-8 -*-
"""Figures de la notion « Les constituants de l'atome » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque atome est dessiné particule par particule (atome(Z, N)) ; verif_519.py recompte les protons
(rouges), neutrons (gris) et électrons (bleus) dans le code TikZ et les compare au texte. Les modèles sont « sans
échelle » (le noyau est en réalité 100 000 fois plus petit que l'atome), ce qui est écrit sous chaque schéma.
Couleurs : proton rouge, neutron gris, électron bleu.
"""
from math import cos, pi, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
  case/.style={draw=otNavy,line width=0.6pt,fill=otNavy!5,minimum width=0.82cm,minimum height=0.82cm,inner sep=0pt},
}
"""

FIGURES = {}
C_P, C_N, C_E = "red!75!black", "otInk!45", "blue!70!black"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== modèle d'atome
def positions_noyau(n, r=0.085):
    """Positions compactes de n nucléons (spirale de Vogel), rayon de chaque boule r."""
    pts = []
    for k in range(n):
        rr = 2.05 * r * sqrt(k + 0.5) / sqrt(1.0) * 0.62
        a = k * 2.39996
        pts.append((rr * cos(a), rr * sin(a)))
    return pts


def noyau(x, y, Z, N, r=0.085):
    pos = positions_noyau(Z + N, r)
    # alternance proton / neutron répartie régulièrement
    types = []
    p, n = Z, N
    for k in range(Z + N):
        if p and (not n or p / (p + n) >= 0.5 if k % 2 == 0 else p / (p + n) > 0.5):
            types.append("p")
            p -= 1
        else:
            types.append("n")
            n -= 1
    s = ""
    for (dx, dy), t in sorted(zip(pos, types), key=lambda u: -u[0][1]):
        s += f"\\shade[ball color={C_P if t == 'p' else C_N}] ({x + dx:.3f},{y + dy:.3f}) circle ({r});\n"
    return s


def couches(Z):
    """Répartition des électrons en couches (2, 8, 8) pour Z ≤ 18 — seulement pour le dessin."""
    out, reste = [], Z
    for cap in (2, 8, 8):
        k = min(cap, reste)
        if k:
            out.append(k)
        reste -= k
    return out


def atome(x, y, Z, N, R0=0.75, dR=0.42, etiquettes=False):
    s = f"\\fill[blue!4] ({x:.2f},{y:.2f}) circle ({R0 + dR * (len(couches(Z)) - 1) + 0.18:.2f});\n"
    for i, k in enumerate(couches(Z)):
        R = R0 + dR * i
        s += f"\\draw[blue!25,line width=0.5pt,dash pattern=on 2pt off 2pt] ({x:.2f},{y:.2f}) circle ({R:.2f});\n"
        for j in range(k):
            a = pi / 2 + 2 * pi * j / k + 0.35 * i
            s += f"\\fill[{C_E}] ({x + R * cos(a):.3f},{y + R * sin(a):.3f}) circle (0.06);\n"
    s += noyau(x, y, Z, N)
    return s


def legende(x, y, avec_e=True):
    s = f"\\shade[ball color={C_P}] ({x:.2f},{y:.2f}) circle (0.085);\n\\node[leg,anchor=west] at ({x + 0.15:.2f},{y:.2f}) {{proton}};\n"
    s += f"\\shade[ball color={C_N}] ({x:.2f},{y - 0.4:.2f}) circle (0.085);\n\\node[leg,anchor=west] at ({x + 0.15:.2f},{y - 0.4:.2f}) {{neutron}};\n"
    if avec_e:
        s += f"\\fill[{C_E}] ({x:.2f},{y - 0.8:.2f}) circle (0.06);\n\\node[leg,anchor=west] at ({x + 0.15:.2f},{y - 0.8:.2f}) {{électron}};\n"
    return s


SANS_ECHELLE = "\\node[legG,anchor=north] at ({x:.2f},{y:.2f}) {{schéma sans échelle}};\n"


# ====================================================================== cours 1 : l'atome de carbone
Z_C, N_C = 6, 6


def atome_c():
    s = atome(0, 0, Z_C, N_C)
    s += "\\draw[rappel] (0.12,0.12) -- (1.9,1.0);\n\\node[leg,anchor=west] at (1.92,1.0) {noyau : $6$ protons et $6$ neutrons};\n"
    s += "\\draw[rappel] (0.92,-0.75) -- (1.9,-0.75);\n\\node[leg,anchor=west] at (1.92,-0.75) {$6$ électrons autour du noyau};\n"
    s += legende(2.1, 0.35, avec_e=False).replace("anchor=west] at (2.25,0.35) {proton}", "anchor=west] at (2.25,0.35) {proton (charge $+$)}").replace("{neutron}", "{neutron (neutre)}")
    s += SANS_ECHELLE.format(x=0.0, y=-1.45)
    return tikz(s)


FIGURES["c_atome"] = atome_c()


# ====================================================================== cours 2 : un atome presque vide
def echelle_c():
    s = "\\draw[otNavy,line width=0.8pt] (0,0) circle (1.3);\n\\fill[otNavy!4] (0,0) circle (1.28);\n"
    s += "\\fill[red!70!black] (0,0) circle (0.03);\n"
    s += "\\draw[rappel] (0.03,0.03) -- (1.8,0.9);\n\\node[leg,anchor=west] at (1.82,0.9) {noyau : $10^{-15}$ m environ};\n"
    s += "\\draw[rappel] (1.3,0) -- (1.8,-0.2);\n\\node[leg,anchor=west] at (1.82,-0.2) {atome : $10^{-10}$ m environ};\n"
    s += "\\node[legR,anchor=west,align=left] at (1.82,-1.0) {le noyau est $100\\,000$ fois\\\\plus petit : même ce point\\\\est beaucoup trop gros !};\n"
    return tikz(s)


FIGURES["c_echelle"] = echelle_c()


# ====================================================================== tableau périodique (18 premiers éléments)
ELEMENTS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]
NOMS = ["hydrogène", "hélium", "lithium", "béryllium", "bore", "carbone", "azote", "oxygène", "fluor", "néon",
        "sodium", "magnésium", "aluminium", "silicium", "phosphore", "soufre", "chlore", "argon"]
POS = {}                     # Z -> (ligne, colonne) dans la présentation à 8 colonnes
for Z in range(1, 19):
    if Z == 1:
        POS[Z] = (0, 0)
    elif Z == 2:
        POS[Z] = (0, 7)
    elif Z <= 10:
        POS[Z] = (1, Z - 3)
    else:
        POS[Z] = (2, Z - 11)


def tableau(surl=(), masque=(), cases_vides=()):
    """surl : Z à colorier en vert ; masque : Z dont le symbole est remplacé par « ? »."""
    s, a = "", 0.86
    for Z in range(1, 19):
        li, co = POS[Z]
        x, y = co * a, -li * a
        fill = "otGreenDark!18" if Z in surl else "otNavy!5"
        s += f"\\filldraw[fill={fill},draw=otNavy,line width=0.6pt] ({x:.2f},{y:.2f}) rectangle ({x + a - 0.06:.2f},{y + a - 0.06:.2f});\n"
        s += f"\\node[font=\\otRegular\\fontsize{{7.5}}{{9}}\\selectfont,text=otMuted,anchor=north west,inner sep=1.2pt] at ({x + 0.02:.2f},{y + a - 0.08:.2f}) {{{Z}}};\n"
        sym = "?" if Z in masque else ELEMENTS[Z - 1]
        s += f"\\node[font=\\otRegular\\fontsize{{11}}{{13}}\\selectfont,text=otNavy] at ({x + (a - 0.06) / 2:.2f},{y + 0.3:.2f}) {{{sym}}};\n"
    s += f"\\node[legG,anchor=north west] at (0,{-2 * a - 0.12:.2f}) {{numéro atomique $Z$ en haut à gauche de chaque case}};\n"
    return s


FIGURES["c_tableau"] = tikz(tableau())


# ====================================================================== exercice 1 : l'atome de lithium
Z1, N1 = 3, 4


def ex1(cor=False):
    s = atome(0, 0, Z1, N1) + legende(1.9, 0.6)
    s += SANS_ECHELLE.format(x=0.0, y=-1.45)
    if cor:
        s += f"\\node[legV,anchor=north west,align=left] at (1.75,-0.55) {{$3$ protons, $4$ neutrons,\\\\$3$ électrons : $Z = 3$, lithium}};\n"
    return tikz(s)


FIGURES["en1_lithium"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : lire le tableau
FIGURES["en2_tableau"] = tikz(tableau())
FIGURES["ex2_cor"] = tikz(tableau(surl=(6, 8, 11, 17)),
                          "\\node[legV,anchor=north west,align=left] at (0,-2.25) {O : $Z = 8$ ; Na : $Z = 11$ ;\\\\Cl : $17$ électrons ; $6$ protons : C};\n")


# ====================================================================== exercice 3 : l'atome d'hélium
Z3, N3 = 2, 2


def ex3(cor=False):
    s = atome(0, 0, Z3, N3) + legende(1.6, 0.4)
    s += SANS_ECHELLE.format(x=0.0, y=-1.05)
    if cor:
        s += "\\node[legV,anchor=north] at (1.2,-1.5) {$2$ charges $+$ et $2$ charges $-$ : atome neutre};\n"
    return tikz(s)


FIGURES["en3_helium"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : fiches d'identité
ATOMES4 = [("aluminium", "Al", 13, 27), ("oxygène", "O", 8, 16), ("fer", "Fe", 26, 56)]


def cartes4(cor=False):
    s = ""
    for i, (nom, sym, Z, A) in enumerate(ATOMES4):
        x = 3.0 * i
        h = 2.4 if cor else 1.5
        s += f"\\filldraw[fill=otNavy!4,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x:.2f},0) rectangle ({x + 2.75:.2f},{-h:.2f});\n"
        s += f"\\node[legN,anchor=north] at ({x + 1.37:.2f},-0.08) {{{nom} ({sym})}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 1.37:.2f},-0.55) {{$Z = {Z}$ ; $A = {A}$}};\n"
        if cor:
            s += f"\\node[legV,anchor=north,align=center] at ({x + 1.37:.2f},-1.0) {{${Z}$ protons\\\\${A - Z}$ neutrons\\\\${Z}$ électrons}};\n"
    if not cor:
        s += "\\node[legG,anchor=north west] at (0,-1.6) {$Z$ : numéro atomique ; $A$ : nombre de nucléons};\n"
    return tikz(s)


FIGURES["en4_cartes"] = cartes4()
FIGURES["ex4_cor"] = cartes4(cor=True)


# ====================================================================== exercice 5 : un atome presque vide
D_ATOME, D_NOYAU = 1e-10, 1e-15           # m
BILLE = 0.01                              # m (1 cm)


def stade(x, y, L):
    """Stade vu de dessus, de longueur L (cm) : tribunes, pelouse, ligne médiane, rond central."""
    h = 0.6 * L
    s = f"\\filldraw[fill=otInk!18,draw=otInk!60,line width=0.6pt,rounded corners={0.18 * L:.2f}cm] ({x - L / 2:.3f},{y - h / 2:.3f}) rectangle ({x + L / 2:.3f},{y + h / 2:.3f});\n"
    s += f"\\filldraw[fill=green!45!black!35,draw=white,line width=0.5pt] ({x - 0.38 * L:.3f},{y - 0.2 * L:.3f}) rectangle ({x + 0.38 * L:.3f},{y + 0.2 * L:.3f});\n"
    s += f"\\draw[white,line width=0.5pt] ({x:.3f},{y - 0.2 * L:.3f}) -- ({x:.3f},{y + 0.2 * L:.3f});\n\\draw[white,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({0.07 * L:.3f});\n"
    return s


def ex5(cor=False):
    if not cor:
        s = stade(0, 0, 3.6)
        s += "\\fill[red!75!black] (0,0) circle (0.05);\n\\draw[rappel] (0.04,0.04) -- (2.3,0.9);\n\\node[leg,anchor=west,align=left] at (2.32,0.9) {bille de $1$ cm au centre :\\\\le noyau agrandi};\n"
        s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-1.8,-1.3) -- (1.8,-1.3);\n\\node[leg,anchor=north] at (0,-1.35) {stade : environ $100$ m};\n"
        s += "\\node[legG,anchor=north] at (0,-1.85) {la bille n’est pas à l’échelle (beaucoup trop grosse)};\n"
        return tikz(s)
    # corrigé : atome de 1 km dessiné à l'échelle 1 cm pour 250 m, stade de 100 m au centre
    s = "\\draw[otNavy,line width=0.9pt,dashed] (0,0) circle (2.0);\n"
    s += stade(0, 0, 0.4)
    s += "\\fill[red!75!black] (0,0) circle (0.025);\n"
    s += "\\draw[otNavy!70,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-2.0,-2.25) -- (2.0,-2.25);\n\\node[legN,anchor=north] at (0,-2.3) {atome agrandi : $1$ km};\n"
    s += "\\draw[rappel] (0.2,0.1) -- (2.35,1.0);\n\\node[leg,anchor=west] at (2.37,1.0) {stade : $100$ m};\n"
    s += "\\draw[rappel] (0.02,-0.02) -- (2.35,0.2);\n\\node[legR,anchor=west] at (2.37,0.2) {noyau : bille de $1$ cm};\n"
    s += "\\node[legV,anchor=west,align=left] at (2.37,-0.85) {$10^{5}$ cm $= 1$ km :\\\\dix fois un stade ;\\\\du vide autour du noyau};\n"
    s += "\\node[legG,anchor=north] at (0,-2.85) {échelle : $1$ cm pour $250$ m\\\\(bille trop petite pour être vue)};\n"
    return tikz(s)


FIGURES["en5_stade"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 6 : la masse est dans le noyau
M_P, M_E = 1.67e-27, 9.11e-31             # kg


def ex6(cor=False):
    s = f"\\shade[ball color={C_P}] (0,0) circle (0.3);\n\\node[leg,anchor=north] at (0,-0.4) {{proton :\\\\$1{{,}}67 \\times 10^{{-27}}$ kg}};\n"
    s += f"\\shade[ball color={C_N}] (2.4,0) circle (0.3);\n\\node[leg,anchor=north] at (2.4,-0.4) {{neutron :\\\\$1{{,}}67 \\times 10^{{-27}}$ kg}};\n"
    s += f"\\fill[{C_E}] (4.8,0) circle (0.06);\n\\node[leg,anchor=north] at (4.8,-0.4) {{électron :\\\\$9{{,}}11 \\times 10^{{-31}}$ kg}};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.4,-1.4) {un proton $\\approx 1\\,800$ électrons : la masse est dans le noyau};\n"
    return tikz(s)


FIGURES["en6_masses"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


# ====================================================================== exercice 7 : l'expérience de Rutherford
def ex7(cor=False):
    s = "\\fill[yellow!50!orange!45] (2.0,-1.0) rectangle (2.12,1.0);\n\\node[leg,anchor=north] at (2.06,-1.05) {feuille d’or};\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (-1.0,-0.55) rectangle (-0.4,0.55);\n\\node[leg,anchor=north] at (-0.7,-0.6) {source};\n"
    for y in (-0.4, -0.2, 0.4):
        s += f"\\draw[otNavy,line width=0.7pt,-{{Stealth[length=1.6mm]}}] (-0.38,{y:.2f}) -- (4.0,{y:.2f});\n"
    s += "\\draw[red!70!black,line width=0.8pt,-{Stealth[length=1.6mm]}] (-0.38,0.2) -- (2.06,0.2) -- (3.4,1.35);\n"
    s += "\\draw[red!70!black,line width=0.8pt,-{Stealth[length=1.6mm]}] (-0.38,0.0) -- (2.0,0.0) -- (0.75,1.25);\n"
    s += "\\node[legN,anchor=west] at (4.05,-0.2) {la plupart\\\\traversent};\n\\node[legR,anchor=south west] at (3.3,1.38) {quelques-unes déviées};\n"
    s += "\\node[legR,anchor=south] at (0.6,1.3) {rares : renvoyées};\n"
    s += "\\node[legG,anchor=north] at (2.06,-1.55) {faisceau étroit de particules chargées $+$};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-1.0,-2.05) {traversent : l’atome est surtout du vide ;\\\\déviées ou renvoyées : elles rencontrent\\\\un noyau minuscule, chargé $+$};\n"
    return tikz(s)


FIGURES["en7_rutherford"] = ex7()
FIGURES["ex7_cor"] = ex7(cor=True)


# ====================================================================== exercice 8 : l'atome mystère
Z8, N8 = 26, 30


def ex8(cor=False):
    s = "\\filldraw[fill=otNavy!4,draw=otNavy,line width=0.7pt,rounded corners=4pt] (0,0) rectangle (4.6,-1.5);\n"
    s += "\\node[legN,anchor=north] at (2.3,-0.08) {atome mystère};\n"
    s += "\\node[leg,anchor=north,align=center] at (2.3,-0.5) {charge du noyau : $+26\\,e$\\\\$30$ neutrons};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (0,-1.7) {$26$ protons $\\Rightarrow Z = 26$ : fer ;\\\\$26$ électrons ; $A = 26 + 30 = 56$ nucléons};\n"
    return tikz(s)


FIGURES["en8_mystere"] = ex8()
FIGURES["ex8_cor"] = ex8(cor=True)


# ====================================================================== exercice 9 : le sodium du sel
Z9, N9 = 11, 12


def ex9(cor=False):
    s = atome(0, 0, Z9, N9, R0=0.62, dR=0.33) + legende(1.75, 0.7)
    s += SANS_ECHELLE.format(x=0.0, y=-1.55)
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (1.6,-0.4) {$11$ protons, $12$ neutrons,\\\\$11$ électrons ; s’il perd\\\\$1$ électron : $10$ électrons};\n"
    return tikz(s)


FIGURES["en9_sodium"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : la feuille d'aluminium
EP10, D_AL = 1.6e-5, 2.9e-10              # m


def ex10(cor=False):
    s = "\\fill[otInk!15] (0,0) rectangle (5.0,0.5);\n\\draw[otInk!70,line width=0.6pt] (0,0) rectangle (5.0,0.5);\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (5.3,0) -- (5.3,0.5);\n\\node[leg,anchor=west] at (5.4,0.25) {$0{,}016$ mm};\n"
    s += "\\draw[rappel] (1.0,0.5) -- (1.6,1.25);\n"
    for i in range(7):
        for j in range(3):
            s += f"\\shade[ball color=otInk!35] ({1.7 + 0.24 * i:.2f},{1.3 + 0.24 * j:.2f}) circle (0.11);\n"
    s += "\\node[leg,anchor=west] at (3.45,1.55) {atomes d’aluminium :\\\\diamètre $2{,}9 \\times 10^{-10}$ m};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.5,-0.15) {$\\dfrac{1{,}6 \\times 10^{-5}}{2{,}9 \\times 10^{-10}} \\approx 55\\,000$ atomes dans l’épaisseur};\n"
    return tikz(s)


FIGURES["en10_feuille"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : le fil de cuivre
Z11, A11 = 29, 63
L11, S11, RHO_CU = 100.0, 0.015, 8.96     # cm, cm² (1,5 mm²), g/cm³


def ex11(cor=False):
    s = "\\filldraw[fill=orange!55!brown!60,draw=otInk!70,line width=0.6pt] (0,0) rectangle (5.0,0.3);\n"
    s += "\\filldraw[fill=orange!55!brown!60,draw=otInk!70,line width=0.6pt] (5.0,0.15) ellipse (0.08 and 0.15);\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.25) -- (5.0,-0.25);\n\\node[leg,anchor=north] at (2.5,-0.3) {$1{,}00$ m};\n"
    s += "\\draw[rappel] (5.08,0.25) -- (5.6,0.7);\n\\node[leg,anchor=west] at (5.62,0.7) {section :\\\\$1{,}5$ mm²};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.5,-0.85) {$V = 100 \\times 0{,}015 = 1{,}5$ cm³ ; $m = 8{,}96 \\times 1{,}5 \\approx 13$ g};\n"
    return tikz(s)


FIGURES["en11_fil"] = ex11()
FIGURES["ex11_cor"] = ex11(cor=True)


# ====================================================================== exercice 12 : le ballon d'hélium
RHO_HE, RHO_AIR, V12 = 0.18, 1.2, 0.010   # kg/m³, kg/m³, m³


def ex12(cor=False):
    s = "\\filldraw[fill=violet!25,draw=violet!70!black,line width=0.7pt] (0,1.4) ellipse (0.55 and 0.65);\n"
    s += "\\draw[otInk!60,line width=0.5pt] (0,0.75) .. controls (0.15,0.4) and (-0.15,0.2) .. (0,-0.3);\n"
    s += "\\node[leg,anchor=west] at (0.7,1.4) {ballon gonflé à l’hélium :\\\\$V = 0{,}010$ m³};\n"
    if cor:
        k = 2.5
        s += f"\\fill[violet!35] (0.7,0.25) rectangle ({0.7 + RHO_HE * k:.2f},0.55);\n\\node[leg,anchor=west] at ({0.75 + RHO_HE * k:.2f},0.4) {{hélium : $0{{,}}18$ kg/m³}};\n"
        s += f"\\fill[otNavy!30] (0.7,-0.25) rectangle ({0.7 + RHO_AIR * k:.2f},0.05);\n\\node[leg,anchor=west] at ({0.75 + RHO_AIR * k:.2f},-0.1) {{air : $1{{,}}2$ kg/m³}};\n"
        s += "\\node[legV,anchor=north west] at (0.7,-0.45) {hélium moins dense que l’air : le ballon monte};\n"
    return tikz(s)


FIGURES["en12_ballon"] = ex12()
FIGURES["ex12_cor"] = ex12(cor=True)
