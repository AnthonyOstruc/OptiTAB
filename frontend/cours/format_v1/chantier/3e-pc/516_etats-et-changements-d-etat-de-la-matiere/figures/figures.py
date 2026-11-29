# -*- coding: utf-8 -*-
"""Figures de la notion « États et changements d'état de la matière » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : toutes les courbes, masses, volumes et températures sont définis ici UNE fois et relus par verif_516.py
(mêmes nombres que les énoncés). Code couleur : flèche rouge = il faut chauffer (le corps reçoit de l'énergie),
flèche bleue = il faut refroidir (le corps cède de l'énergie). Les schémas d'énoncé ne portent pas la réponse.
"""
from math import hypot

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!85!black},
  rappel/.style={otMuted,line width=0.45pt},
  flR/.style={red!70!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flB/.style={blue!65!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
  etat/.style={draw=otNavy,line width=0.8pt,fill=otNavy!6,rounded corners=4pt,minimum width=1.9cm,minimum height=0.8cm,
              font=\otRegular\fontsize{10}{12}\selectfont},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== balance électronique
def balance(x, y, affiche, nom=None, col="otInk"):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.85:.2f},{y + 0.5:.2f}) rectangle ({x + 0.85:.2f},{y + 0.58:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.65:.2f},{y + 0.09:.2f}) rectangle ({x + 0.65:.2f},{y + 0.41:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text={col}] at ({x:.2f},{y + 0.25:.2f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.08:.2f}) {{{nom}}};\n"
    return s


def flacon(x, y, contenu):
    """Flacon fermé posé en (x, y) sur le plateau : contenu 'glace' (un glaçon) ou 'eau' (eau liquide)."""
    s = f"\\draw[otInk!70,line width=0.7pt,rounded corners=3pt] ({x - 0.55:.2f},{y:.2f}) rectangle ({x + 0.55:.2f},{y + 1.25:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] ({x - 0.38:.2f},{y + 1.25:.2f}) rectangle ({x + 0.38:.2f},{y + 1.45:.2f});\n"
    if contenu == "glace":
        s += f"\\filldraw[fill=cyan!15,draw=cyan!50!black,line width=0.6pt,rounded corners=2pt] ({x - 0.27:.2f},{y + 0.06:.2f}) rectangle ({x + 0.27:.2f},{y + 0.58:.2f});\n"
    else:
        s += f"\\fill[cyan!22] ({x - 0.51:.2f},{y + 0.04:.2f}) rectangle ({x + 0.51:.2f},{y + 0.42:.2f});\n"
        s += f"\\draw[cyan!50!black,line width=0.6pt] ({x - 0.51:.2f},{y + 0.42:.2f}) -- ({x + 0.51:.2f},{y + 0.42:.2f});\n"
    return s


# ====================================================================== triangle des changements d'état
ETATS = {"S": (0.0, 0.0, "solide"), "L": (6.0, 0.0, "liquide"), "G": (3.0, 3.8, "gaz")}
CHANGEMENTS = [("S", "L", "fusion", True), ("L", "S", "solidification", False),
               ("L", "G", "vaporisation", True), ("G", "L", "liquéfaction", False),
               ("S", "G", "sublimation", True), ("G", "S", "condensation", False)]
NUMEROS = {"fusion": 1, "vaporisation": 2, "sublimation": 3, "solidification": 4, "liquéfaction": 5, "condensation": 6}


def triangle(noms=True, lettres=None, legende=True):
    """Flèches repérées par un numéro (ou une lettre) à côté de la flèche ; noms en légende (aucun texte sur un trait)."""
    s = ""
    for k, (x, y, nom) in ETATS.items():
        s += f"\\node[etat] ({k}) at ({x},{y}) {{{nom}}};\n"
    cx, cy = 3.0, 1.27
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
        s += f"\\node[{'legR' if endo else 'legB'},num] at ({lx:.3f},{ly:.3f}) {{{repere}}};\n"
    y0 = -0.95
    if noms:
        for k, nom in enumerate(("fusion", "vaporisation", "sublimation")):
            s += f"\\node[legR,anchor=west] at (-0.9,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        for k, nom in enumerate(("solidification", "liquéfaction", "condensation")):
            s += f"\\node[legB,anchor=west] at (3.3,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        y0 -= 1.45
    if legende:
        s += f"\\draw[flR] (-0.9,{y0:.2f}) -- (-0.3,{y0:.2f});\n\\node[legR,anchor=west] at (-0.25,{y0:.2f}) {{il faut chauffer : le corps reçoit de l’énergie}};\n"
        s += f"\\draw[flB] (-0.9,{y0 - 0.45:.2f}) -- (-0.3,{y0 - 0.45:.2f});\n\\node[legB,anchor=west] at (-0.25,{y0 - 0.45:.2f}) {{il faut refroidir : le corps cède de l’énergie}};\n"
    return tikz(s)


FIGURES["c_changements"] = triangle()
LETTRES2 = ["A", "B", "C", "D", "E", "F"]          # même ordre que CHANGEMENTS
FIGURES["en2_triangle"] = triangle(noms=False, lettres=LETTRES2)
FIGURES["ex2_cor"] = triangle()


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
    return tikz(*(boite(3.05 * k, etat, titre) for k, (etat, titre) in enumerate(zip(ordre, titres))))


FIGURES["c_modele"] = modele(["solide", "liquide", "gaz"],
                             ["solide :\\\\rapprochées\\\\et ordonnées", "liquide :\\\\rapprochées\\\\et désordonnées",
                              "gaz :\\\\éloignées\\\\et désordonnées"])
ORDRE1 = ["liquide", "gaz", "solide"]
FIGURES["en1_modele"] = modele(ORDRE1, ["récipient A", "récipient B", "récipient C"])
FIGURES["ex1_cor"] = modele(ORDRE1, ["A : liquide", "B : gaz", "C : solide"])


# ====================================================================== courbes temps / température
XLAB = "xlabel style={at={(axis description cs:0.5,0)},anchor=north,yshift=-15pt}, "


def courbe(series, xmax, ymin, ymax, xtick, ytick, xlabel="temps $t$ (min)", width="6.3cm", height="5.0cm",
           extra="", points=False):
    """series = [(liste de (t, θ), couleur, épaisseur)] ; extra = code ajouté dans l'axe (annotations)."""
    s = (f"\\begin{{axis}}[otWeb, axis lines=left, width={width}, height={height}, xmin=0, xmax={xmax}, ymin={ymin}, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, grid=major, clip=false, "
         f"xlabel={{{xlabel}}}, ylabel={{$\\theta$ (°C)}}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    for pts, col, ep in series:
        coords = " ".join(f"({t:g},{th:g})" for t, th in pts)
        mark = ",mark=*,mark size=1.4pt" if points else ""
        s += f"\\addplot[{col},line width={ep}{mark}] coordinates {{{coords}}};\n"
    return tikz(s + extra + "\\end{axis}\n")


# cours : refroidissement de l'eau pure et de l'eau salée (mêmes durées)
C_PURE = [(0, 20), (4, 0), (14, 0), (18, -10)]
C_SALEE = [(0, 20), (5, -4), (15, -9), (18, -15)]
FIGURES["c_palier"] = courbe(
    [(C_PURE, "blue!65!black", "1.3pt"), (C_SALEE, "otOrange!85!black", "1.3pt")], 18, -16, 22, "0,2,...,18", "-15,-10,...,20",
    extra=("\\node[legB,anchor=south] at (axis cs:9,0.8) {palier à $0$ °C};\n"
           "\\draw[blue!65!black,line width=1.3pt] (axis cs:0.5,-26.5) -- (axis cs:2,-26.5);\n"
           "\\node[legB,anchor=west] at (axis cs:2.2,-26.5) {eau pure};\n"
           "\\draw[otOrange!85!black,line width=1.3pt] (axis cs:9,-26.5) -- (axis cs:10.5,-26.5);\n"
           "\\node[legO,anchor=west] at (axis cs:10.7,-26.5) {eau salée};\n"))


# cours : masse conservée lors de la fusion d'un glaçon dans un flacon fermé
M_FLACON_C, M_GLACON_C = 48.6, 20.0
M_TOTAL_C = M_FLACON_C + M_GLACON_C


def masses(avant, apres, titre_av="avant", titre_ap="après", col_ap="otInk"):
    s = flacon(0, 0.58, "glace") + balance(0, 0, avant, titre_av)
    s += flacon(3.4, 0.58, "eau") + balance(3.4, 0, apres, titre_ap, col_ap)
    s += "\\draw[flN] (1.2,1.2) -- (2.2,1.2);\n\\node[legN,anchor=south] at (1.7,1.28) {fusion};\n"
    return tikz(s)


FIGURES["c_masse"] = masses(f"${fr(M_TOTAL_C)}$ g", f"${fr(M_TOTAL_C)}$ g", "avant : glaçon", "après : eau liquide")


# ====================================================================== exercice 3 : glaçon dans un flacon fermé
M_FLACON3, M_GLACON3 = 61.5, 30.0
M_TOTAL3 = M_FLACON3 + M_GLACON3
V_GLACE3 = round(M_GLACON3 * 1.09, 1)        # 1,00 mL d'eau liquide donne 1,09 mL de glace
FIGURES["en3_balance"] = masses(f"${fr(M_TOTAL3)}$ g", "? g", "avant", "après")
FIGURES["ex3_cor"] = masses(f"${fr(M_TOTAL3)}$ g", f"${fr(M_TOTAL3)}$ g", "avant", "après", "otGreenDark")


def particules_fusion():
    """Même nombre de particules avant et après la fusion (9 et 9)."""
    s = ""
    for i in range(3):
        for j in range(3):
            s += f"\\shade[ball color=otNavy!55] ({0.45 + 0.3 * i:.2f},{0.2 + 0.3 * j:.2f}) circle (0.13);\n"
    pts = [(3.05, 0.18), (3.36, 0.2), (3.67, 0.17), (3.98, 0.21), (3.2, 0.46), (3.52, 0.48), (3.84, 0.45), (3.12, 0.74), (3.66, 0.75)]
    for px, py in pts:
        s += f"\\shade[ball color=otNavy!55] ({px:.2f},{py:.2f}) circle (0.13);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.15,1.25) -- (0.15,0) -- (1.65,0) -- (1.65,1.25);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (2.85,1.25) -- (2.85,0) -- (4.35,0) -- (4.35,1.25);\n"
    s += "\\draw[flN] (1.85,0.6) -- (2.65,0.6);\n"
    s += "\\node[leg,anchor=north] at (0.9,-0.08) {glace :\\\\9 particules};\n\\node[leg,anchor=north] at (3.6,-0.08) {eau liquide :\\\\9 particules};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = particules_fusion()


# ====================================================================== exercice 4 : chauffage de l'eau (mesures)
C4 = [(0, 20), (2, 40), (4, 60), (6, 80), (8, 100), (10, 100), (12, 100), (14, 100)]
FIGURES["en4_courbe"] = courbe([(C4, "red!70!black", "1.2pt")], 15, 0, 115, "0,2,...,14", "0,20,...,100", points=True)
FIGURES["ex4_cor"] = courbe(
    [(C4, "red!70!black", "1.2pt")], 15, 0, 115, "0,2,...,14", "0,20,...,100", points=True,
    extra=("\\node[legV,anchor=north west] at (axis cs:3.6,48) {eau liquide :\\\\la température\\\\monte};\n"
           "\\node[legV,anchor=north] at (axis cs:11,96) {palier à $100$ °C :\\\\ébullition};\n"
           "\\draw[otGreenDark,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:8,108) -- (axis cs:14,108);\n"
           "\\node[legV,anchor=south] at (axis cs:11,108) {$6$ min};\n"))


# ====================================================================== exercice 5 : eau pure ou eau salée ?
C5A = [(0, 15), (3, 0), (11, 0), (14, -9)]
C5B = [(0, 15), (4, -3), (12, -8), (14, -13)]


def legende_AB(y):
    return (f"\\draw[blue!65!black,line width=1.3pt] (axis cs:0.5,{y}) -- (axis cs:2,{y});\n"
            f"\\node[legB,anchor=west] at (axis cs:2.2,{y}) {{courbe A}};\n"
            f"\\draw[otOrange!85!black,line width=1.3pt] (axis cs:7.5,{y}) -- (axis cs:9,{y});\n"
            f"\\node[legO,anchor=west] at (axis cs:9.2,{y}) {{courbe B}};\n")


FIGURES["en5_courbes"] = courbe([(C5A, "blue!65!black", "1.3pt"), (C5B, "otOrange!85!black", "1.3pt")], 14, -14, 17,
                                "0,2,...,14", "-12,-8,...,16", extra=legende_AB(-23.5))
FIGURES["ex5_cor"] = courbe(
    [(C5A, "blue!65!black", "1.3pt"), (C5B, "otOrange!85!black", "1.3pt")], 14, -14, 17, "0,2,...,14", "-12,-8,...,16",
    extra=legende_AB(-23.5) + ("\\node[legV,anchor=south west] at (axis cs:4.6,0.8) {A : palier à $0$ °C,\\\\eau pure};\n"
                             "\\node[legV,anchor=north] at (axis cs:7.0,-8.4) {B : pas de palier,\\\\mélange};\n"))


# ====================================================================== exercice 6 : identifier un solide
FUSIONS6 = [("acide laurique", 44), ("acide palmitique", 63), ("acide stéarique", 69)]
C6 = [(0, 90), (6, 63), (15, 63), (20, 40)]
FIGURES["en6_courbe"] = courbe([(C6, "red!70!black", "1.3pt")], 20, 30, 95, "0,2,...,20", "30,40,...,90")
FIGURES["ex6_cor"] = courbe(
    [(C6, "red!70!black", "1.3pt")], 20, 30, 95, "0,2,...,20", "30,40,...,90",
    extra=("\\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,63) -- (axis cs:6,63);\n"
           "\\node[legV,anchor=south] at (axis cs:10.5,64) {palier à $63$ °C};\n"
           "\\node[legV,anchor=north] at (axis cs:9,61.5) {de $t = 6$ à $t = 15$ min};\n"
           "\\node[legG,anchor=west] at (axis cs:4.2,80) {liquide};\n"
           "\\node[legG,anchor=west] at (axis cs:17.4,61) {solide};\n"))


# ====================================================================== exercice 7 : bouteille au congélateur
V_BOUT7, V_EAU7, DILAT = 0.50, 0.48, 1.09
V_GLACE7 = V_EAU7 * DILAT


def bouteille(cor=False):
    H = 3.0                     # hauteur du corps de la bouteille pour 0,50 L
    s = "\\draw[otInk!70,line width=0.8pt,rounded corners=4pt] (0,0) rectangle (1.4,3.0);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.45,3.0) -- (0.45,3.45) -- (0.95,3.45) -- (0.95,3.0);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] (0.4,3.45) rectangle (1.0,3.65);\n"
    h = H * V_EAU7 / V_BOUT7
    s += f"\\fill[cyan!22] (0.04,0.04) rectangle (1.36,{h:.3f});\n\\draw[cyan!50!black,line width=0.6pt] (0.04,{h:.3f}) -- (1.36,{h:.3f});\n"
    s += f"\\draw[rappel] (1.45,{h:.3f}) -- (1.9,{h:.3f});\n\\node[legB,anchor=west] at (1.95,{h:.3f}) {{$0{{,}}48$ L d’eau liquide}};\n"
    s += "\\draw[rappel] (1.45,3.0) -- (1.9,3.3);\n\\node[leg,anchor=west] at (1.95,3.3) {contenance : $0{,}50$ L};\n"
    return s


FIGURES["en7_bouteille"] = tikz(bouteille())


def barres7():
    ech = 8.0                   # cm par litre
    s = ""
    for k, (nom, v, col, txt) in enumerate((("eau liquide", V_EAU7, "cyan!30", "$0{,}48$ L"), ("glace", V_GLACE7, "cyan!12", "$0{,}52$ L"))):
        y = -0.9 * k
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        s += f"\\filldraw[fill={col},draw=cyan!50!black,line width=0.6pt] (0,{y - 0.25:.2f}) rectangle ({v * ech:.3f},{y + 0.25:.2f});\n"
        s += f"\\node[legN,anchor=west] at ({V_BOUT7 * ech + 0.55:.3f},{y:.2f}) {{{txt}}};\n"
    xb = V_BOUT7 * ech
    s += f"\\draw[red!70!black,line width=1.0pt,dash pattern=on 4pt off 2pt] ({xb:.2f},0.4) -- ({xb:.2f},-1.3);\n"
    s += f"\\node[legR,anchor=north] at ({xb:.2f},-1.38) {{contenance de la bouteille : $0{{,}}50$ L}};\n"
    s += "\\node[legR,anchor=south] at (2.0,0.55) {la glace dépasse : la bouteille se déforme};\n"
    return tikz(s)


FIGURES["ex7_cor"] = barres7()


# ====================================================================== exercice 8 : le linge qui sèche
T8 = [0, 1, 2, 3, 4]
M8 = {"A": [400, 350, 300, 250, 200], "B": [400, 315, 230, 150, 150], "C": [400, 275, 150, 150, 150]}
SEC8 = {"C": 2, "B": 3}         # heure à laquelle le tee-shirt est sec (masse = M_SEC8)
M_SEC8 = 150
COL8 = {"A": "blue!65!black", "B": "otOrange!85!black", "C": "red!70!black"}
NOMS8 = {"A": "A : à l’ombre", "B": "B : au soleil", "C": "C : soleil et vent"}


def linge(cor=False):
    s = ("\\begin{axis}[otWeb, axis lines=left, width=6.3cm, height=5.0cm, xmin=0, xmax=4.3, ymin=0, ymax=450, "
         "xtick={0,1,2,3,4}, ytick={0,50,...,400}, grid=major, clip=false, "
         "xlabel={temps $t$ (h)}, ylabel={masse du tee-shirt (g)}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    if cor:
        s += "\\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,150) -- (axis cs:4.3,150);\n"
        s += "\\node[legV,anchor=north west] at (axis cs:0.05,138) {tee-shirt sec :\\\\$150$ g};\n"
        for k, h in SEC8.items():
            s += f"\\draw[{COL8[k]},line width=0.8pt,dash pattern=on 2pt off 2pt] (axis cs:{h},150) -- (axis cs:{h},0);\n"
    for k in "ABC":
        coords = " ".join(f"({t},{m})" for t, m in zip(T8, M8[k]))
        s += f"\\addplot[{COL8[k]},line width=1.2pt,mark=*,mark size=1.4pt] coordinates {{{coords}}};\n"
    for i, k in enumerate("ABC"):
        x = 0.1 + 1.45 * i
        s += f"\\draw[{COL8[k]},line width=1.2pt] (axis cs:{x:.2f},-122) -- (axis cs:{x + 0.3:.2f},-122);\n"
        s += f"\\node[leg,text={COL8[k]},anchor=west] at (axis cs:{x + 0.33:.2f},-122) {{{k}}};\n"
    s += "\\node[legG,anchor=north] at (axis cs:2.15,-140) {A : ombre ; B : soleil ; C : soleil et vent};\n"
    return tikz(s + "\\end{axis}\n")


FIGURES["en8_linge"] = linge()
FIGURES["ex8_cor"] = linge(cor=True)


# ====================================================================== exercice 9 : des glaçons au congélateur
C9 = [(0, 20), (10, 0), (40, 0), (55, -18)]
N_GLACONS9, M_GLACON9 = 12, 25
FIGURES["en9_courbe"] = courbe([(C9, "blue!65!black", "1.3pt")], 55, -20, 22, "0,10,...,50", "-20,-10,...,20")
FIGURES["ex9_cor"] = courbe(
    [(C9, "blue!65!black", "1.3pt")], 55, -20, 22, "0,10,...,50", "-20,-10,...,20",
    extra=("\\node[legV,anchor=south west] at (axis cs:7,12) {liquide};\n"
           "\\node[legV,anchor=south] at (axis cs:27,1.2) {palier : liquide et solide};\n"
           "\\node[legV,anchor=south west] at (axis cs:47,-6) {solide};\n"
           "\\draw[otGreenDark,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:10,-7) -- (axis cs:40,-7);\n"
           "\\node[legV,anchor=north] at (axis cs:17,-7.6) {$30$ min};\n"
           "\\draw[red!70!black,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:25,0) -- (axis cs:25,-20);\n"
           "\\fill[red!70!black] (axis cs:25,0) circle (1.6pt);\n"
           "\\node[legR,anchor=south west] at (axis cs:25.8,-19.6) {$t = 25$ min};\n"))


# ====================================================================== exercice 10 : le sel sur les routes
T_GEL_PURE, T_GEL_SALEE, T_ROUTE, T_FROID = 0, -10, -3, -15


def thermometre(cor=False):
    ech = 0.2                   # cm par °C
    y = lambda t: (t + 16) * ech
    s = f"\\draw[otInk!70,line width=0.8pt] (0,{y(-16):.2f}) -- (0,{y(6):.2f});\n"
    for t in range(-15, 6, 5):
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.12,{y(t):.2f}) -- (0.12,{y(t):.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.18,{y(t):.2f}) {{${t}$ °C}};\n".replace("$-", "$-")
    s += f"\\draw[flR] (1.6,{y(T_ROUTE):.2f}) -- (0.2,{y(T_ROUTE):.2f});\n\\node[legR,anchor=west] at (1.65,{y(T_ROUTE):.2f}) {{route : $-3$ °C}};\n"
    s += f"\\draw[flN] (1.6,{y(T_FROID) - 0.0:.2f}) -- (0.2,{y(T_FROID):.2f});\n\\node[legN,anchor=west] at (1.65,{y(T_FROID):.2f}) {{nuit très froide : $-15$ °C}};\n"
    if cor:
        s += f"\\draw[flB] (1.6,{y(T_GEL_PURE):.2f}) -- (0.2,{y(T_GEL_PURE):.2f});\n"
        s += f"\\node[legB,anchor=west] at (1.65,{y(T_GEL_PURE):.2f}) {{eau pure : gèle à $0$ °C}};\n"
        s += f"\\draw[flV] (1.6,{y(T_GEL_SALEE):.2f}) -- (0.2,{y(T_GEL_SALEE):.2f});\n"
        s += f"\\node[legV,anchor=west] at (1.65,{y(T_GEL_SALEE):.2f}) {{eau salée : gèle vers $-10$ °C}};\n"
    return tikz(s)


FIGURES["en10_thermo"] = thermometre()
FIGURES["ex10_cor"] = thermometre(cor=True)


# ====================================================================== exercice 11 : le cycle de l'eau
def cycle(cor=False):
    s = "\\fill[cyan!18] (3.6,0) rectangle (7.6,0.7);\n\\draw[cyan!50!black,line width=0.7pt] (3.6,0.7) -- (7.6,0.7);\n"
    s += "\\node[legB,anchor=north] at (6.6,0.6) {mer};\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!60,line width=0.7pt] (0,0) -- (1.7,2.6) -- (3.4,0) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.7pt] (1.15,1.76) -- (1.7,2.6) -- (2.25,1.76) -- (1.95,1.9) -- (1.7,1.72) -- (1.45,1.9) -- cycle;\n"
    s += "\\node[legG,anchor=west] at (2.25,2.25) {neige};\n"
    s += "\\draw[cyan!50!black,line width=1.6pt] (2.7,0.6) .. controls (3.1,0.35) .. (3.6,0.62);\n"
    s += "\\node[legB,anchor=north] at (3.25,-0.08) {rivière};\n"
    for cx, cy, r in ((3.6, 3.65, 0.42), (4.2, 3.85, 0.5), (4.85, 3.65, 0.42), (4.2, 3.45, 0.42)):
        s += f"\\fill[otInk!10] ({cx},{cy}) circle ({r});\n"
    s += "\\node[legG] at (4.2,3.62) {nuage};\n"
    arrows = [("1", (6.4, 0.85), (5.3, 3.2), "flR"),
              ("2", (5.55, 4.45), (4.95, 4.05), "flB"),
              ("3", (3.25, 3.25), (2.15, 2.75), "flB"),
              ("4", (2.75, 1.55), (3.25, 0.8), "flR")]
    pos = {"1": (6.25, 2.15), "2": (5.65, 4.0), "3": (2.55, 3.35), "4": (3.4, 1.35)}
    for n, a, b, st in arrows:
        s += f"\\draw[{st}] {a} -- {b};\n"
        s += f"\\node[{'legR' if st == 'flR' else 'legB'},num] at {pos[n]} {{{n}}};\n"
    s += "\\node[legG,anchor=west] at (5.62,4.55) {vapeur d’eau};\n"
    if cor:
        lig = ["1 : vaporisation (évaporation de l’eau de mer)", "2 : liquéfaction (gouttelettes du nuage)",
               "3 : solidification (gouttelettes qui gèlent en neige)", "4 : fusion (la neige fond au printemps)"]
        for k, l in enumerate(lig):
            s += f"\\node[{'legR' if k in (0, 3) else 'legB'},anchor=west] at (0,{-0.75 - 0.42 * k:.2f}) {{{l}}};\n"
    return tikz(s)


FIGURES["en11_cycle"] = cycle()
FIGURES["ex11_cor"] = cycle(cor=True)
FIGURES["ex11_cor2"] = modele(["liquide", "gaz"], ["eau de mer :\\\\liquide", "vapeur d’eau :\\\\gaz"])


# ====================================================================== exercice 12 : gallium, mercure, eau, éthanol
ESPECES12 = [("gallium", 30, 2400), ("mercure", -39, 357), ("eau", 0, 100), ("éthanol", -114, 78)]
T_SALLE, T_MAIN = 20, 37


def thermo_icone(x, t, nom):
    s = f"\\draw[otInk!70,line width=0.7pt,rounded corners=2pt] ({x - 0.12:.2f},0.3) rectangle ({x + 0.12:.2f},2.2);\n"
    s += f"\\filldraw[fill=red!65,draw=otInk!70,line width=0.7pt] ({x:.2f},0.2) circle (0.22);\n"
    h = 0.35 + 1.6 * t / 45
    s += f"\\fill[red!65] ({x - 0.05:.2f},0.3) rectangle ({x + 0.05:.2f},{h:.2f});\n"
    s += f"\\node[leg,anchor=north] at ({x:.2f},-0.1) {{{nom}}};\n"
    return s


def en12():
    s = thermo_icone(0, T_SALLE, "salle :\\\\$20$ °C") + thermo_icone(2.2, T_MAIN, "main :\\\\$37$ °C")
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt] (4.0,0.9) -- (4.7,0.9) -- (4.95,1.3) -- (4.25,1.3) -- cycle;\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.7pt] (4.7,0.9) -- (4.95,1.3) -- (4.95,0.8) -- (4.7,0.4) -- cycle;\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (4.0,0.4) rectangle (4.7,0.9);\n"
    s += "\\node[leg,anchor=north] at (4.45,-0.1) {cube de gallium};\n"
    return tikz(s)


FIGURES["en12_gallium"] = en12()


def gallium_zoom():
    ech = 0.09                  # cm par °C, de 0 à 50 °C
    s = "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2mm]}] (0,0) -- (0,4.8);\n"
    for t in range(0, 51, 10):
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.1,{t * ech:.2f}) -- (0.1,{t * ech:.2f});\n\\node[leg,anchor=east] at (-0.15,{t * ech:.2f}) {{${t}$ °C}};\n"
    tf = ESPECES12[0][1]
    s += f"\\fill[otNavy!14] (0.25,0) rectangle (1.0,{tf * ech:.2f});\n\\fill[cyan!18] (0.25,{tf * ech:.2f}) rectangle (1.0,4.6);\n"
    s += f"\\draw[otNavy,line width=0.8pt] (0.25,{tf * ech:.2f}) -- (1.0,{tf * ech:.2f});\n"
    s += f"\\node[legN,anchor=west] at (1.1,{tf * ech:.2f}) {{fusion : $30$ °C}};\n"
    s += f"\\node[legN,anchor=west] at (1.1,{tf * ech / 2 - 0.35:.2f}) {{solide}};\n\\node[legB,anchor=west] at (1.1,4.2) {{liquide}};\n"
    s += f"\\draw[flR] (3.9,{T_SALLE * ech:.2f}) -- (1.05,{T_SALLE * ech:.2f});\n\\node[legR,anchor=west] at (3.95,{T_SALLE * ech:.2f}) {{salle $20$ °C : solide}};\n"
    s += f"\\draw[flV] (3.9,{T_MAIN * ech:.2f}) -- (1.05,{T_MAIN * ech:.2f});\n\\node[legV,anchor=west] at (3.95,{T_MAIN * ech:.2f}) {{main $37$ °C : liquide}};\n"
    return tikz(s)


FIGURES["ex12_cor"] = gallium_zoom()

ECH12 = 1 / 80                  # cm par °C (de -150 à 400 °C)
X12 = lambda t: (t + 150) * ECH12


def etats12():
    s = ""
    for k, (nom, tf, te) in enumerate(ESPECES12):
        y = -0.7 * k
        s += f"\\node[leg,anchor=east] at (-0.15,{y:.2f}) {{{nom}}};\n"
        a, b = X12(max(tf, -150)), X12(min(te, 400))
        s += f"\\fill[otNavy!25] (0,{y - 0.2:.2f}) rectangle ({a:.3f},{y + 0.2:.2f});\n"
        s += f"\\fill[cyan!30] ({a:.3f},{y - 0.2:.2f}) rectangle ({b:.3f},{y + 0.2:.2f});\n"
        if te < 400:
            s += f"\\fill[otOrange!30] ({b:.3f},{y - 0.2:.2f}) rectangle ({X12(400):.3f},{y + 0.2:.2f});\n"
    y0 = -0.7 * len(ESPECES12) + 0.25
    s += f"\\draw[otInk!70,line width=0.7pt] (0,{y0:.2f}) -- ({X12(400):.2f},{y0:.2f});\n"
    for t in (-100, 0, 100, 200, 300, 400):
        s += f"\\draw[otInk!70,line width=0.6pt] ({X12(t):.3f},{y0 - 0.08:.2f}) -- ({X12(t):.3f},{y0 + 0.08:.2f});\n"
        s += f"\\node[leg,anchor=north] at ({X12(t):.3f},{y0 - 0.1:.2f}) {{${t}$}};\n"
    s += f"\\node[legG,anchor=north] at ({X12(150):.2f},{y0 - 0.55:.2f}) {{température (°C)}};\n"
    for t, txt, anc in ((T_SALLE, "$20$ °C", "south east"), (90, "$90$ °C", "south west")):
        s += f"\\draw[red!70!black,line width=0.9pt,dash pattern=on 3pt off 2pt] ({X12(t):.3f},0.45) -- ({X12(t):.3f},{y0:.2f});\n"
        s += f"\\node[legR,anchor={anc}] at ({X12(t):.3f},0.45) {{{txt}}};\n"
    yl = y0 - 1.25
    for k, (col, txt) in enumerate((("otNavy!25", "solide"), ("cyan!30", "liquide"), ("otOrange!30", "gaz"))):
        x = 0.4 + 2.2 * k
        s += f"\\fill[{col}] ({x:.2f},{yl - 0.15:.2f}) rectangle ({x + 0.4:.2f},{yl + 0.15:.2f});\n\\node[leg,anchor=west] at ({x + 0.45:.2f},{yl:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["ex12_cor2"] = etats12()
