# -*- coding: utf-8 -*-
"""Figures de la notion « Transformations physiques » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Code couleur : transformation endothermique (le corps reçoit de l'énergie) en rouge, exothermique en bleu.
Données (énergies massiques, capacités, températures de changement d'état) définies ici et relues par verif_504.py.
La courbe de chauffage est tracée à l'échelle de l'énergie reçue (paliers de longueurs proportionnelles à L).
"""
from math import cos, sin, radians, atan2, hypot

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  flR/.style={red!70!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flB/.style={blue!65!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  etat/.style={draw=otNavy,line width=0.8pt,fill=otNavy!6,rounded corners=4pt,minimum width=1.9cm,minimum height=0.8cm,
              font=\otRegular\fontsize{10}{12}\selectfont},
}
"""

FIGURES = {}
L_FUS, L_VAP, L_VAP35, L_SUB_CO2 = 3.34e5, 2.26e6, 2.4e6, 5.7e5        # J/kg
C_GLACE, C_EAU, C_VAPEUR = 2.1e3, 4.18e3, 2.0e3                         # J/(kg·°C)


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def balance(x, y, affiche, nom=None):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.85:.2f},{y + 0.5:.2f}) rectangle ({x + 0.85:.2f},{y + 0.58:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.65:.2f},{y + 0.09:.2f}) rectangle ({x + 0.65:.2f},{y + 0.41:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.2f},{y + 0.25:.2f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== triangle des changements d'état
ETATS = {"S": (0.0, 0.0, "solide"), "L": (6.0, 0.0, "liquide"), "G": (3.0, 3.8, "gaz")}
# (départ, arrivée, nom, endothermique ?, côté de l'étiquette : +1 extérieur du triangle, -1 intérieur)
CHANGEMENTS = [("S", "L", "fusion", True), ("L", "S", "solidification", False),
               ("L", "G", "vaporisation", True), ("G", "L", "liquéfaction", False),
               ("S", "G", "sublimation", True), ("G", "S", "condensation", False)]


NUMEROS = {"fusion": 1, "vaporisation": 2, "sublimation": 3, "solidification": 4, "liquéfaction": 5, "condensation": 6}


def triangle(noms=True, lettres=None):
    """Flèches repérées par un numéro (ou une lettre) placé à côté de la flèche ; noms en légende (aucun texte sur un trait)."""
    s = "\\begin{tikzpicture}\n"
    for k, (x, y, nom) in ETATS.items():
        s += f"\\node[etat] ({k}) at ({x},{y}) {{{nom}}};\n"
    cx, cy = 3.0, 1.27          # centre du triangle
    for i, (a, b, nom, endo) in enumerate(CHANGEMENTS):
        (xa, ya, _), (xb, yb, _) = ETATS[a], ETATS[b]
        ux, uy = (xb - xa), (yb - ya)
        L = hypot(ux, uy)
        ux, uy = ux / L, uy / L
        nx, ny = -uy, ux
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        vers_ext = 1 if (nx * (mx - cx) + ny * (my - cy)) > 0 else -1
        cote = vers_ext if endo else -vers_ext
        o = 0.16 * cote
        d0, d1 = 1.05, 1.05
        if a == "G" or b == "G":
            d0, d1 = (0.75, 1.05) if a == "G" else (1.05, 0.75)
        x0, y0 = xa + ux * d0 + nx * o, ya + uy * d0 + ny * o
        x1, y1 = xb - ux * d1 + nx * o, yb - uy * d1 + ny * o
        s += f"\\draw[{'flR' if endo else 'flB'}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
        repere = str(NUMEROS[nom]) if noms else lettres[i]
        lx, ly = mx + nx * 0.45 * cote, my + ny * 0.45 * cote
        s += (f"\\node[{'legR' if endo else 'legB'},circle,draw,inner sep=0.8pt,minimum size=0.42cm,"
              f"font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({lx:.3f},{ly:.3f}) {{{repere}}};\n")
    y0 = -0.95
    if noms:
        for k, nom in enumerate(("fusion", "vaporisation", "sublimation")):
            s += f"\\node[legR,anchor=west] at (-0.9,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        for k, nom in enumerate(("solidification", "liquéfaction", "condensation")):
            s += f"\\node[legB,anchor=west] at (3.3,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        y0 -= 1.45
    s += f"\\draw[flR] (-0.9,{y0:.2f}) -- (-0.3,{y0:.2f});\n\\node[legR,anchor=west] at (-0.25,{y0:.2f}) {{le corps reçoit de l’énergie}};\n"
    s += f"\\draw[flB] (-0.9,{y0 - 0.45:.2f}) -- (-0.3,{y0 - 0.45:.2f});\n\\node[legB,anchor=west] at (-0.25,{y0 - 0.45:.2f}) {{le corps cède de l’énergie}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_changements"] = triangle()
LETTRES1 = ["A", "B", "C", "D", "E", "F"]
FIGURES["en1_triangle"] = triangle(noms=False, lettres=LETTRES1)
FIGURES["ex1_cor"] = triangle()


# ====================================================================== modèle particulaire
def boite(x0, etat, titre=None):
    s = f"\\draw[otInk!70,line width=0.8pt] ({x0:.2f},1.9) -- ({x0:.2f},0) -- ({x0 + 1.9:.2f},0) -- ({x0 + 1.9:.2f},1.9);\n"
    r = 0.13
    if etat == "solide":
        for i in range(6):
            for j in range(4):
                s += f"\\shade[ball color=otNavy!55] ({x0 + 0.2 + 0.3 * i:.2f},{0.15 + 0.29 * j:.2f}) circle ({r});\n"
    elif etat == "liquide":
        pts = [(0.17, 0.15), (0.45, 0.16), (0.74, 0.14), (1.02, 0.17), (1.3, 0.15), (1.6, 0.16), (1.75, 0.42),
               (0.3, 0.42), (0.6, 0.44), (0.9, 0.41), (1.18, 0.45), (1.47, 0.43), (0.16, 0.7), (0.47, 0.71),
               (0.78, 0.7), (1.08, 0.72), (1.38, 0.71), (1.67, 0.69), (0.33, 0.97), (0.95, 0.96), (1.25, 0.98)]
        for px, py in pts:
            s += f"\\shade[ball color=otNavy!55] ({x0 + px:.2f},{py:.2f}) circle ({r});\n"
    else:
        pts = [(0.3, 1.5), (1.4, 1.65), (0.9, 1.05), (0.25, 0.55), (1.55, 0.7), (0.75, 0.25), (1.2, 0.3)]
        for px, py in pts:
            s += f"\\shade[ball color=otNavy!55] ({x0 + px:.2f},{py:.2f}) circle ({r});\n"
    if titre:
        s += f"\\node[leg,anchor=north] at ({x0 + 0.95:.2f},-0.08) {{{titre}}};\n"
    return s


def modele(ordre, titres):
    s = "\\begin{tikzpicture}\n"
    for k, (etat, titre) in enumerate(zip(ordre, titres)):
        s += boite(3.05 * k, etat, titre)
    return s + "\\end{tikzpicture}"


FIGURES["c_modele"] = modele(["solide", "liquide", "gaz"],
                             ["solide : entités\\\\rapprochées\\\\et ordonnées", "liquide : entités\\\\rapprochées\\\\et désordonnées",
                              "gaz : entités\\\\éloignées\\\\et désordonnées"])
ORDRE2 = ["gaz", "solide", "liquide"]
FIGURES["en2_modele"] = modele(ORDRE2, ["récipient 1", "récipient 2", "récipient 3"])
FIGURES["ex2_cor"] = modele(ORDRE2, ["1 : gaz", "2 : solide", "3 : liquide"])


# ====================================================================== courbe de chauffage de 1,0 kg de glace
M_COURBE = 1.0       # kg


def points_courbe(m=M_COURBE, t0=-20.0, t1=120.0):
    """Liste (énergie reçue en kJ, température en °C) aux extrémités de chaque étape."""
    q, pts = 0.0, [(0.0, t0)]
    for dq, t in ((m * C_GLACE * (0 - t0), 0.0), (m * L_FUS, 0.0), (m * C_EAU * 100, 100.0), (m * L_VAP, 100.0),
                  (m * C_VAPEUR * (t1 - 100), t1)):
        q += dq / 1000
        pts.append((q, t))
    return pts


def courbe():
    pts = points_courbe()
    coords = " ".join(f"({q:.1f},{t:.1f})" for q, t in pts)
    s = ("\\begin{axis}[otWeb, axis lines=left, width=7.2cm, height=5.0cm, xmin=0, xmax=3300, ymin=-30, ymax=135, "
         "xtick={0,500,...,3000}, ytick={-20,0,20,...,120}, grid=major, scaled x ticks=false, "
         "xticklabel style={/pgf/number format/.cd,1000 sep={\\,}}, "
         "xlabel={énergie reçue $Q$ (kJ)}, ylabel={$\\theta$ (°C)}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    s += f"\\addplot[red!70!black,line width=1.2pt] coordinates {{{coords}}};\n"
    s += "\\node[legN,anchor=north west] at (axis cs:300,-4) {fusion : $334$ kJ};\n"
    s += "\\node[legN,anchor=south] at (axis cs:1925,102) {vaporisation : $2\\,260$ kJ};\n"
    s += "\\node[legG,anchor=west] at (axis cs:720,40) {eau liquide};\n"
    s += "\\node[legG,anchor=east] at (axis cs:3040,122) {vapeur};\n"
    return tikz(s + "\\end{axis}\n")


FIGURES["c_courbe"] = courbe()


# ====================================================================== endo / exo (cours)
def glacon(x, y, a=0.7):
    return (f"\\filldraw[fill=cyan!12,draw=cyan!50!black,line width=0.6pt,rounded corners=2pt] ({x - a / 2:.2f},{y - a / 2:.2f}) rectangle ({x + a / 2:.2f},{y + a / 2:.2f});\n"
            f"\\draw[white,line width=1pt] ({x - a / 4:.2f},{y + a / 6:.2f}) -- ({x - a / 10:.2f},{y + a / 3:.2f});\n")


def endo_exo():
    s = "\\begin{tikzpicture}\n"
    s += glacon(0, 0)
    for a in (0, 90, 180, 270):
        x0, y0 = 1.25 * cos(radians(a)), 1.25 * sin(radians(a))
        x1, y1 = 0.55 * cos(radians(a)), 0.55 * sin(radians(a))
        s += f"\\draw[flR] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});\n"
    s += "\\node[legR,anchor=north] at (0,-1.35) {fusion : la glace reçoit\\\\de l’énergie (endothermique)};\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!60,line width=0.6pt] (4.4,-0.35) rectangle (5.4,0.35);\n"
    s += "\\fill[otNavy!25] (4.45,-0.3) rectangle (5.35,0.1);\n"
    for a in (0, 90, 180, 270):
        x0, y0 = 4.9 + 0.55 * cos(radians(a)), 0.55 * sin(radians(a))
        x1, y1 = 4.9 + 1.25 * cos(radians(a)), 1.25 * sin(radians(a))
        s += f"\\draw[flB] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});\n"
    s += "\\node[legB,anchor=north] at (4.9,-1.35) {solidification : l’eau cède\\\\de l’énergie (exothermique)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_energie"] = endo_exo()


# ====================================================================== exercice 3 : écritures symboliques
SCENES3 = ["miroir", "neige", "flaque"]
EQ3 = ["$\\mathrm{H_2O(g) \\rightarrow H_2O(l)}$", "$\\mathrm{CO_2(s) \\rightarrow CO_2(g)}$", "$\\mathrm{H_2O(l) \\rightarrow H_2O(g)}$"]
TITRES3 = ["buée sur\\\\un miroir", "neige carbonique\\\\qui « fume »", "flaque\\\\au soleil"]


def scene(x, nom):
    s = ""
    if nom == "miroir":
        s += f"\\filldraw[fill=otNavy!8,draw=otInk!60,line width=0.6pt,rounded corners=3pt] ({x - 0.6:.2f},0) rectangle ({x + 0.6:.2f},1.4);\n"
        for dx, dy in ((-0.35, 0.3), (0.1, 0.5), (0.3, 1.0), (-0.2, 0.95), (0.35, 0.3), (-0.4, 0.7), (0.0, 0.2)):
            s += f"\\fill[otNavy!45] ({x + dx:.2f},{dy:.2f}) circle (0.04);\n"
    elif nom == "neige":
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.6pt] ({x - 0.55:.2f},0) rectangle ({x + 0.55:.2f},0.55);\n"
        for k in range(3):
            xx = x - 0.35 + 0.35 * k
            s += f"\\draw[otInk!35,line width=1.2pt] ({xx:.2f},0.65) .. controls ({xx - 0.2:.2f},0.9) and ({xx + 0.2:.2f},1.1) .. ({xx:.2f},1.35);\n"
    else:
        s += f"\\fill[otNavy!25] ({x:.2f},0.15) ellipse (0.7 and 0.15);\n"
        s += f"\\filldraw[fill=yellow!70!orange,draw=otOrange!70!black,line width=0.5pt] ({x + 0.45:.2f},1.15) circle (0.2);\n"
        for k in range(2):
            xx = x - 0.3 + 0.35 * k
            s += f"\\draw[otNavy!45,line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({xx:.2f},0.35) .. controls ({xx + 0.12:.2f},0.6) and ({xx - 0.12:.2f},0.8) .. ({xx:.2f},1.05);\n"
    return s


def scenes3(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, nom in enumerate(SCENES3):
        x = 3.1 * k
        s += scene(x, nom)
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.08) {{{TITRES3[k]}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-1.0) {{{EQ3[k]}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_scenes"] = scenes3()
FIGURES["ex3_cor"] = scenes3(cor=True)


# ====================================================================== exercice 4 : endothermique ou exothermique
SITUATIONS4 = [("glaçon qui fond\\\\dans un verre", True), ("sueur qui s’évapore\\\\sur la peau", True),
               ("rosée qui se dépose\\\\sur une feuille", False), ("eau qui gèle\\\\dans un bac", False)]


def situations(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (titre, endo) in enumerate(SITUATIONS4):
        x, y = 3.9 * (k % 2), -2.75 * (k // 2)
        s += f"\\filldraw[fill=otNavy!4,draw=otNavy!50,line width=0.6pt,rounded corners=4pt] ({x - 1.8:.2f},{y - 0.95:.2f}) rectangle ({x + 1.8:.2f},{y + 0.95:.2f});\n"
        if k == 0:
            s += f"\\draw[otInk!60,line width=0.7pt] ({x - 0.35:.2f},{y + 0.75:.2f}) -- ({x - 0.3:.2f},{y + 0.05:.2f}) -- ({x + 0.3:.2f},{y + 0.05:.2f}) -- ({x + 0.35:.2f},{y + 0.75:.2f});\n"
            s += f"\\fill[otNavy!15] ({x - 0.31:.2f},{y + 0.08:.2f}) rectangle ({x + 0.31:.2f},{y + 0.55:.2f});\n" + glacon(x, y + 0.45, 0.25)
        elif k == 1:
            s += f"\\fill[otOrange!20] ({x - 0.9:.2f},{y + 0.05:.2f}) rectangle ({x + 0.9:.2f},{y + 0.25:.2f});\n"
            for dx in (-0.5, 0.0, 0.5):
                s += f"\\fill[otNavy!45] ({x + dx:.2f},{y + 0.33:.2f}) circle (0.07);\n"
                s += f"\\draw[otInk!35,line width=0.8pt] ({x + dx:.2f},{y + 0.45:.2f}) .. controls ({x + dx - 0.1:.2f},{y + 0.6:.2f}) and ({x + dx + 0.1:.2f},{y + 0.7:.2f}) .. ({x + dx:.2f},{y + 0.85:.2f});\n"
        elif k == 2:
            s += f"\\filldraw[fill=green!35,draw=green!45!black,line width=0.6pt] ({x - 0.8:.2f},{y + 0.3:.2f}) .. controls ({x - 0.3:.2f},{y + 0.85:.2f}) and ({x + 0.4:.2f},{y + 0.75:.2f}) .. ({x + 0.8:.2f},{y + 0.3:.2f}) .. controls ({x + 0.3:.2f},{y + 0.1:.2f}) and ({x - 0.3:.2f},{y + 0.05:.2f}) .. cycle;\n"
            for dx, dy in ((-0.3, 0.42), (0.1, 0.5), (0.4, 0.38)):
                s += f"\\fill[otNavy!55] ({x + dx:.2f},{y + dy:.2f}) circle (0.05);\n"
        else:
            s += f"\\draw[otInk!60,line width=0.7pt] ({x - 0.8:.2f},{y + 0.1:.2f}) rectangle ({x + 0.8:.2f},{y + 0.55:.2f});\n"
            for i in range(4):
                s += glacon(x - 0.6 + 0.4 * i, y + 0.32, 0.3)
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.02:.2f}) {{{titre}}};\n"
        if cor:
            s += f"\\node[{'legR' if endo else 'legB'},anchor=north] at ({x:.2f},{y - 1.03:.2f}) {{{'endothermique' if endo else 'exothermique'}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_situations"] = situations()
FIGURES["ex4_cor"] = situations(cor=True)


# ====================================================================== exercice 5 : glaçon
M5 = 0.025      # kg


def glacon5(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$25$ g", nom="glaçon à $0$ °C") + glacon(0, 0.95, 0.65)
    s += "\\node[leg,anchor=west,align=left] at (1.4,0.55) {glace : $L_{\\text{fus}} = 3{,}34 \\times 10^{5}$ J/kg};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-1.0,-0.6) {$Q = m \\times L_{\\text{fus}} = 0{,}025 \\times 3{,}34 \\times 10^{5}$\\\\$Q = 8{,}4 \\times 10^{3}$ J reçus par le glaçon};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_glacon"] = glacon5()
FIGURES["ex5_cor"] = glacon5(cor=True)


# ====================================================================== exercice 6 : bouilloire
M6, P6 = 0.50, 2.0e3     # kg (0,50 L d'eau), W


def bouilloire(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.8pt] (0,0) -- (0.15,1.6) -- (1.45,1.6) -- (1.6,0) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.8pt] (1.5,1.3) .. controls (2.05,1.2) and (2.05,0.4) .. (1.55,0.3);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.1,1.1) -- (-0.35,1.55);\n"
    s += "\\fill[otNavy!25] (0.06,0.05) -- (0.12,0.9) -- (1.48,0.9) -- (1.54,0.05) -- cycle;\n"
    for k in range(3):
        xx = -0.25 + 0.15 * k
        s += f"\\draw[otInk!35,line width=1pt] ({xx:.2f},1.75) .. controls ({xx - 0.2:.2f},2.0) and ({xx + 0.2:.2f},2.2) .. ({xx:.2f},2.45);\n"
    s += "\\node[leg,anchor=north] at (0.8,-0.05) {$0{,}50$ L d’eau à $100$ °C\\\\puissance $2{,}0$ kW};\n"
    s += "\\node[leg,anchor=west,align=left] at (2.3,1.0) {eau : $L_{\\text{vap}} = 2{,}26 \\times 10^{6}$ J/kg\\\\$1{,}0$ L d’eau : $1{,}0$ kg};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.6,-1.05) {$Q = 0{,}50 \\times 2{,}26 \\times 10^{6} = 1{,}13 \\times 10^{6}$ J\\\\"
              "$t = \\dfrac{Q}{P} = \\dfrac{1{,}13 \\times 10^{6}}{2{,}0 \\times 10^{3}} = 5{,}7 \\times 10^{2}$ s, environ $9{,}4$ min};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en6_bouilloire"] = bouilloire()
FIGURES["ex6_cor"] = bouilloire(cor=True)


# ====================================================================== exercice 7 : identifier un solide par son palier
COURBE7 = [(0, 20), (4, 69), (9, 69), (12, 90)]          # (min, °C)
FUSIONS7 = [("acide laurique", 44), ("acide palmitique", 63), ("acide stéarique", 69), ("naphtalène", 80)]


def courbe7(cor=False):
    coords = " ".join(f"({t},{T})" for t, T in COURBE7)
    s = ("\\begin{axis}[otWeb, axis lines=left, width=6.8cm, height=4.6cm, xmin=0, xmax=13, ymin=0, ymax=108, "
         "xtick={0,2,...,12}, ytick={0,20,...,100}, minor y tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
         "xlabel={$t$ (min)}, ylabel={$\\theta$ (°C)}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    s += f"\\addplot[red!70!black,line width=1.2pt] coordinates {{{coords}}};\n"
    if cor:
        s += "\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:0,69) -- (axis cs:4,69);\n"
        s += "\\node[legV,anchor=north] at (axis cs:6.5,66) {palier à $69$ °C};\n"
    s += "\\end{axis}\n"
    tab = "".join(f"{n} : ${t}$ °C\\\\" for n, t in FUSIONS7)
    s += f"\\node[leg,anchor=north west,align=left] at (-0.3,-1.0) {{températures de fusion :\\\\{tab[:-2]}}};\n"
    return tikz(s)


FIGURES["en7_courbe"] = courbe7()
FIGURES["ex7_cor"] = courbe7(cor=True)


# ====================================================================== exercice 8 : transpiration
M8 = 0.30     # kg de sueur évaporée


def sueur(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otOrange!22] (0,0) rectangle (4.2,0.5);\n\\draw[otOrange!60!black,line width=0.7pt] (0,0.5) -- (4.2,0.5);\n"
    s += "\\node[leg,anchor=north] at (2.1,-0.05) {peau (vers $35$ °C)};\n"
    for k, x in enumerate((0.6, 1.6, 2.6, 3.6)):
        s += f"\\fill[otNavy!45] ({x:.2f},0.6) circle (0.08);\n"
        s += f"\\draw[otInk!35,line width=0.9pt] ({x:.2f},0.75) .. controls ({x - 0.15:.2f},1.0) and ({x + 0.15:.2f},1.2) .. ({x:.2f},1.45);\n"
    s += "\\node[leg,anchor=west,align=left] at (4.4,1.0) {sueur qui s’évapore\\\\$L_{\\text{vap}} \\approx 2{,}4 \\times 10^{6}$ J/kg};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.2,-0.6) {$Q = 0{,}30 \\times 2{,}4 \\times 10^{6} = 7{,}2 \\times 10^{5}$ J\\\\"
              "énergie prélevée au corps : la peau se refroidit};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en8_sueur"] = sueur()
FIGURES["ex8_cor"] = sueur(cor=True)


# ====================================================================== exercice 9 : Python
M9 = 0.50    # kg


def barres9(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 3.2e-3       # cm par kJ
    for i, (nom, q) in enumerate((("fondre $0{,}50$ kg de glace", M9 * L_FUS), ("vaporiser $0{,}50$ kg d’eau", M9 * L_VAP))):
        y = -0.8 * i
        if cor:
            s += f"\\fill[red!55] (0,{y - 0.25:.2f}) rectangle ({q / 1000 * k:.3f},{y + 0.25:.2f});\n"
            s += f"\\node[legV,anchor=west] at ({q / 1000 * k + 0.08:.3f},{y:.2f}) {{${int(q / 1000)}$ kJ}};\n"
        else:
            s += f"\\draw[otInk!50,line width=0.6pt,dash pattern=on 2pt off 2pt] (0,{y - 0.25:.2f}) rectangle (1.0,{y + 0.25:.2f});\n"
            s += f"\\node[leg,anchor=west] at (1.08,{y:.2f}) {{?}};\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
    s += "\\draw[otInk!70,line width=0.7pt] (0,0.4) -- (0,-1.2);\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_barres"] = barres9()
FIGURES["ex9_cor"] = barres9(cor=True)


# ====================================================================== exercice 10 : neige carbonique
M10 = 0.200    # kg


def neige(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.7pt] (0,0) rectangle (2.4,1.0);\n"
    for i in range(4):
        s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.5pt] ({0.15 + 0.55 * i:.2f},0.12) rectangle ({0.6 + 0.55 * i:.2f},0.55);\n"
    for k in range(4):
        xx = 0.3 + 0.6 * k
        s += f"\\draw[otInk!30,line width=1.2pt] ({xx:.2f},1.1) .. controls ({xx - 0.2:.2f},1.35) and ({xx + 0.2:.2f},1.55) .. ({xx:.2f},1.8);\n"
    s += "\\node[leg,anchor=north] at (1.2,-0.05) {$200$ g de neige carbonique\\\\$\\mathrm{CO_2(s)}$ à $-78$ °C};\n"
    s += "\\node[leg,anchor=west,align=left] at (2.7,0.6) {sublimation du $\\mathrm{CO_2}$ :\\\\$L_{\\text{sub}} = 5{,}7 \\times 10^{5}$ J/kg};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.2,-1.0) {$\\mathrm{CO_2(s) \\rightarrow CO_2(g)}$ : endothermique\\\\"
              "$Q = 0{,}200 \\times 5{,}7 \\times 10^{5} = 1{,}1 \\times 10^{5}$ J};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en10_neige"] = neige()
FIGURES["ex10_cor"] = neige(cor=True)


# ====================================================================== exercice 11 : glaçons au congélateur
M11, P11 = 0.200, 80.0    # kg, W (puissance retirée à l'eau)


def bac(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!4,draw=otInk!70,line width=0.8pt,rounded corners=3pt] (0,0) rectangle (3.7,2.0);\n"
    s += "\\node[legG,anchor=north west] at (0.1,1.95) {congélateur};\n"
    s += "\\draw[otInk!60,line width=0.7pt] (0.4,0.3) rectangle (2.6,0.8);\n"
    for i in range(5):
        s += f"\\fill[otNavy!25] ({0.5 + 0.42 * i:.2f},0.35) rectangle ({0.82 + 0.42 * i:.2f},0.72);\n"
    s += "\\node[leg,anchor=north] at (1.5,-0.05) {$200$ g d’eau liquide à $0$ °C};\n"
    s += "\\draw[flB] (0.9,0.85) -- (0.9,1.25);\n"
    s += "\\node[legB,anchor=west] at (1.0,1.05) {énergie cédée};\n"
    s += "\\node[leg,anchor=west,align=left] at (3.95,1.0) {puissance retirée à l’eau :\\\\$80$ W ; $L_{\\text{fus}} = 3{,}34 \\times 10^{5}$ J/kg};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.2,-0.6) {$\\mathrm{H_2O(l) \\rightarrow H_2O(s)}$ : exothermique\\\\"
              "$Q = 0{,}200 \\times 3{,}34 \\times 10^{5} = 6{,}68 \\times 10^{4}$ J ; $t = \\dfrac{6{,}68 \\times 10^{4}}{80} \\approx 8{,}4 \\times 10^{2}$ s};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en11_bac"] = bac()
FIGURES["ex11_cor"] = bac(cor=True)


# ====================================================================== exercice 12 : ébullition et altitude
EBULLITION = [(0, 100.0), (2000, 93.5), (4000, 86.7), (6000, 80.1), (8849, 70.5)]     # (m, °C)
ALT12 = 4810     # mont Blanc (m)


def t_eb(alt):
    for (a0, t0), (a1, t1) in zip(EBULLITION, EBULLITION[1:]):
        if a0 <= alt <= a1:
            return t0 + (t1 - t0) * (alt - a0) / (a1 - a0)


def altitude(cor=False):
    coords = " ".join(f"({a},{t})" for a, t in EBULLITION)
    s = ("\\begin{axis}[otWeb, axis lines=left, width=7.4cm, height=4.8cm, xmin=0, xmax=9500, ymin=65, ymax=102, "
         "xtick={0,2000,...,8000}, ytick={65,70,...,100}, minor x tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
         "scaled x ticks=false, xticklabel style={/pgf/number format/.cd,1000 sep={\\,}}, "
         "xlabel={altitude (m)}, ylabel={$\\theta_{\\text{éb}}$ (°C)}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    s += f"\\addplot[otNavy,line width=1.1pt,mark=*,mark size=1.6pt] coordinates {{{coords}}};\n"
    if cor:
        te = t_eb(ALT12)
        s += (f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:{ALT12},65) -- (axis cs:{ALT12},{te:.1f}) -- (axis cs:0,{te:.1f});\n"
              f"\\node[legV,anchor=south west] at (axis cs:{ALT12 + 150},{te + 0.5:.1f}) {{mont Blanc : $84$ °C}};\n")
    s += "\\end{axis}\n"
    return tikz(s)


FIGURES["en12_altitude"] = altitude()
FIGURES["ex12_cor"] = altitude(cor=True)


# ====================================================================== reprise du 27/11 (audit) : équation d'un changement d'état, fusion / dissolution
LIQ24 = [(0.17, 0.15), (0.45, 0.16), (0.74, 0.14), (1.02, 0.17), (1.3, 0.15), (1.6, 0.16), (1.75, 0.42),
         (0.3, 0.42), (0.6, 0.44), (0.9, 0.41), (1.18, 0.45), (1.47, 0.43), (0.16, 0.7), (0.47, 0.71),
         (0.78, 0.7), (1.08, 0.72), (1.38, 0.71), (1.67, 0.69), (0.33, 0.97), (0.64, 0.99), (0.95, 0.96),
         (1.25, 0.98), (1.55, 0.97), (0.17, 1.24)]
SOL24 = [(0.2 + 0.3 * i, 0.15 + 0.29 * j) for i in range(6) for j in range(4)]


def molecules(x0, pts, couleur="otNavy!55", r=0.13):
    return "".join(f"\\shade[ball color={couleur}] ({x0 + px:.2f},{py:.2f}) circle ({r});\n" for px, py in pts)


def pot(x0, h=1.9, l=1.9):
    return f"\\draw[otInk!70,line width=0.8pt] ({x0:.2f},{h:.2f}) -- ({x0:.2f},0) -- ({x0 + l:.2f},0) -- ({x0 + l:.2f},{h:.2f});\n"


def equation_fusion():
    """Cours III : H2O(s) → H2O(l), mêmes molécules, même nombre, seul l'état change."""
    s = "\\begin{tikzpicture}\n"
    s += pot(0) + molecules(0, SOL24) + pot(4.0) + molecules(4.0, LIQ24)
    s += "\\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.15,0.95) -- (3.85,0.95);\n"
    s += "\\node[legO,anchor=south] at (3.0,1.0) {fusion};\n"
    s += "\\node[legN,anchor=south] at (0.95,2.0) {$\\mathrm{H_2O(s)}$};\n\\node[legN,anchor=south] at (4.95,2.0) {$\\mathrm{H_2O(l)}$};\n"
    s += "\\node[leg,anchor=north] at (0.95,-0.08) {glace :\\\\$24$ molécules\\\\ordonnées};\n"
    s += "\\node[leg,anchor=north] at (4.95,-0.08) {eau liquide :\\\\les mêmes $24$ molécules,\\\\désordonnées};\n"
    return s + "\\end{tikzpicture}"


def fondre_dissoudre():
    """Cours III : fusion (une seule espèce change d'état) / dissolution (le sucre se disperse dans l'eau)."""
    s = "\\begin{tikzpicture}\n"
    # fusion
    s += "\\fill[otNavy!12] (0,0) rectangle (1.5,0.6);\n\\draw[otInk!70,line width=0.8pt] (0,1.6) -- (0,0) -- (1.5,0) -- (1.5,1.6);\n"
    s += "\\filldraw[fill=white,draw=otNavy!70,line width=0.7pt,rounded corners=2pt] (0.45,0.62) rectangle (1.05,1.12);\n"
    s += "\\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.7,0.7) -- (2.4,0.7);\n"
    s += "\\fill[otNavy!12] (2.6,0) rectangle (4.1,0.78);\n\\draw[otInk!70,line width=0.8pt] (2.6,1.6) -- (2.6,0) -- (4.1,0) -- (4.1,1.6);\n"
    s += "\\node[leg,anchor=north] at (2.05,-0.08) {fusion : la glace devient de l’eau liquide ;\\\\une seule espèce, l’eau, change d’état};\n"
    # dissolution, en dessous
    x = 0.0
    s += "\\begin{scope}[yshift=-3.4cm]\n"
    s += f"\\fill[otNavy!12] ({x},0) rectangle ({x + 1.5},0.9);\n\\draw[otInk!70,line width=0.8pt] ({x},1.6) -- ({x},0) -- ({x + 1.5},0) -- ({x + 1.5},1.6);\n"
    s += f"\\filldraw[fill=white,draw=otOrange!80!black,line width=0.7pt] ({x + 0.55},0.02) rectangle ({x + 0.95},0.42);\n"
    s += f"\\draw[otOrange!85!black,line width=1.0pt,-{{Stealth[length=2.2mm]}}] ({x + 1.7},0.7) -- ({x + 2.4},0.7);\n"
    s += f"\\fill[otOrange!22] ({x + 2.6},0) rectangle ({x + 4.1},0.92);\n\\draw[otInk!70,line width=0.8pt] ({x + 2.6},1.6) -- ({x + 2.6},0) -- ({x + 4.1},0) -- ({x + 4.1},1.6);\n"
    s += f"\\node[leg,anchor=north] at ({x + 2.05},-0.08) {{dissolution : le sucre se disperse\\\\dans l’eau, sans devenir liquide}};\n"
    s += "\\end{scope}\n"
    s += "\\node[legG,anchor=south] at (0.75,1.65) {glaçon};\n"
    s += f"\\node[legG,anchor=south] at ({x + 0.75},-1.75) {{sucre}};\n"
    s += f"\\node[legG,anchor=south] at ({x + 3.35},-1.75) {{eau sucrée}};\n"
    return s + "\\end{tikzpicture}"


SUCRE6 = [(0.25, 0.2), (0.9, 0.55), (1.45, 0.25), (0.55, 0.95), (1.2, 1.05), (1.6, 0.8)]


def verre_q6():
    """Ex. 2 Q6 : avant, un glaçon (molécules d'eau ordonnées) et un sucre (molécules de sucre ordonnées) dans l'eau ;
    après, des molécules d'eau toutes semblables et des molécules de sucre dispersées."""
    s = "\\begin{tikzpicture}\n"
    s += pot(0, 1.9, 2.4)
    eau_av = [(0.2, 0.15), (0.5, 0.2), (0.8, 0.14), (2.2, 0.15), (0.3, 0.45), (2.15, 0.45), (0.25, 0.75), (2.2, 0.8),
              (0.55, 1.05), (0.85, 1.1), (1.15, 1.08), (1.45, 1.05), (1.75, 1.1), (2.05, 1.07)]
    s += molecules(0, eau_av, r=0.12)
    s += molecules(0, [(0.62 + 0.24 * i, 0.47 + 0.24 * j) for i in range(2) for j in range(2)], r=0.11)
    s += molecules(0, [(1.35 + 0.24 * i, 0.17 + 0.24 * j) for i in range(3) for j in range(2)], couleur="otOrange!70", r=0.11)
    s += "\\node[leg,anchor=north] at (1.2,-0.08) {avant : glaçon (bleu)\\\\et sucre (orange)};\n"
    x = 3.9
    s += pot(x, 1.9, 2.4)
    eau_ap = eau_av + [(1.1, 0.4), (1.55, 0.55), (1.9, 0.3), (0.95, 0.75)]
    s += molecules(x, eau_ap, r=0.12)
    s += molecules(x, [(px * 1.35 + 0.1, py + 0.05) for px, py in SUCRE6], couleur="otOrange!70", r=0.11)
    s += f"\\node[leg,anchor=north] at ({x + 1.2},-0.08) {{après : sucre\\\\dispersé dans l’eau}};\n"
    s += "\\draw[otInk!60,line width=0.9pt,-{Stealth[length=2.2mm]}] (2.6,0.95) -- (3.7,0.95);\n"
    return s + "\\end{tikzpicture}"


def compressible():
    """Ex. 2 Q3 : on comprime un gaz (molécules éloignées), pas un liquide (molécules au contact)."""
    s = "\\begin{tikzpicture}\n"
    gaz = [(0.3, 0.25), (1.4, 0.35), (0.85, 0.7), (0.3, 1.15), (1.5, 1.1), (0.9, 1.45), (0.45, 1.7)]
    s += pot(0, 2.3) + molecules(0, gaz)
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (0.02,1.95) rectangle (1.88,2.07);\n\\draw[otInk!70,line width=1.2pt] (0.95,2.07) -- (0.95,2.55);\n"
    s += "\\draw[otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}] (1.35,2.75) -- (1.35,2.2);\n"
    s += "\\node[legV,anchor=north] at (0.95,-0.08) {gaz :\\\\il se comprime};\n"
    x = 3.4
    s += pot(x, 2.3) + molecules(x, [(px, py) for px, py in LIQ24 if py < 1.1])
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x + 0.02},1.13) rectangle ({x + 1.88},1.25);\n\\draw[otInk!70,line width=1.2pt] ({x + 0.95},1.25) -- ({x + 0.95},1.75);\n"
    s += f"\\draw[red!70!black,line width=1.0pt,-{{Stealth[length=2.3mm]}}] ({x + 1.35},1.95) -- ({x + 1.35},1.4);\n"
    s += f"\\node[legR,anchor=north] at ({x + 0.95},-0.08) {{liquide : presque\\\\incompressible}};\n"
    s += "\\node[legG,anchor=south west] at (-0.2,2.8) {on appuie sur le piston :};\n"
    return s + "\\end{tikzpicture}"


def courbe7_phases():
    """Ex. 7 Q1 : montée (solide), palier (fusion), montée (liquide)."""
    s = ("\\begin{axis}[otWeb, axis lines=left, width=6.8cm, height=4.6cm, xmin=0, xmax=13, ymin=0, ymax=108, "
         "xtick={0,2,...,12}, ytick={0,20,...,100}, grid=both, "
         "xlabel={$t$ (min)}, ylabel={$\\theta$ (°C)}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    cols = ["otNavy", "otOrange!85!black", "red!70!black"]
    for (a, b), c in zip(zip(COURBE7, COURBE7[1:]), cols):
        s += f"\\addplot[{c},line width=1.6pt] coordinates {{({a[0]},{a[1]}) ({b[0]},{b[1]})}};\n"
    s += "\\end{axis}\n"
    s += "\\node[legN,anchor=north west] at (-0.3,-1.0) {de $0$ à $4$ min : le solide se réchauffe ;};\n"
    s += "\\node[legO,anchor=north west] at (-0.3,-1.45) {de $4$ à $9$ min : palier, le solide fond ;};\n"
    s += "\\node[legR,anchor=north west] at (-0.3,-1.9) {de $9$ à $12$ min : le liquide se réchauffe};\n"
    return tikz(s)


V11_LIQ, V11_GLACE = 200.0, 200.0 / 0.92


def bac_deborde():
    """Ex. 11 Q5 : 200 mL d'eau à ras bord donnent 217 mL de glace, qui dépasse du bac (hauteurs ∝ volumes)."""
    k = 1.6 / V11_LIQ     # cm par mL (section constante)
    s = "\\begin{tikzpicture}\n"
    for i, (v, coul, txt) in enumerate(((V11_LIQ, "otNavy!25", "eau liquide :\\\\$200$ mL"), (V11_GLACE, "otNavy!8", "glace :\\\\$217$ mL"))):
        x = 3.6 * i
        s += f"\\fill[{coul}] ({x},0) rectangle ({x + 1.4},{v * k:.3f});\n"
        if i == 1:
            s += f"\\draw[otNavy!60,line width=0.5pt] ({x},0) rectangle ({x + 1.4},{v * k:.3f});\n"
        s += f"\\draw[otInk!80,line width=1.0pt] ({x},{V11_LIQ * k:.3f}) -- ({x},0) -- ({x + 1.4},0) -- ({x + 1.4},{V11_LIQ * k:.3f});\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.7},-0.08) {{{txt}}};\n"
    s += f"\\draw[red!65!black,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (-0.2,{V11_LIQ * k:.3f}) -- (5.2,{V11_LIQ * k:.3f});\n"
    s += f"\\node[legR,anchor=west] at (5.25,{V11_LIQ * k:.3f}) {{bord du bac}};\n"
    s += "\\draw[otGreenDark,line width=0.8pt,-{Stealth[length=2mm]}] (1.65,0.8) -- (3.4,0.8);\n\\node[legV,anchor=south] at (2.5,0.85) {gel};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_equation"] = equation_fusion()
FIGURES["c_fusion_dissolution"] = fondre_dissoudre()
FIGURES["ex2_cor0"] = compressible()
FIGURES["ex2_cor6"] = verre_q6()
FIGURES["ex7_cor0"] = courbe7_phases()
FIGURES["ex11_cor2"] = bac_deborde()
