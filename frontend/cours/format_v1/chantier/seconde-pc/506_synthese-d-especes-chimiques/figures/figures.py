# -*- coding: utf-8 -*-
"""Figures de la notion « Synthèse d’espèces chimiques » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Verrerie dessinée avec rigueur : eau du réfrigérant qui entre EN BAS et sort en haut, haut du réfrigérant
ouvert, ballon rempli au plus à moitié (niveau calculé sur le volume de la sphère), pierre ponce ;
ligne de dépôt au-dessus de l’éluant ; phase la moins dense au-dessus dans l’ampoule ;
plaques de chromatographie à l’échelle (hauteurs des taches en cm réels).
Toutes les données (hauteurs, densités, températures, quantités) sont définies ici et relues par verif_506.py.
"""
from math import asin, cos, degrees, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  verre/.style={otInk!75,line width=0.8pt},
  num/.style={circle,draw=otNavy,fill=white,line width=0.6pt,inner sep=0.5pt,minimum size=4.4mm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  eauF/.style={blue!60!black,line width=1.0pt,-{Stealth[length=2.2mm]}},
  carte/.style={draw=otNavy!60,line width=0.6pt,fill=otNavy!3,rounded corners=4pt},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def point(x, y):
    return f"\\fill[otMuted] ({x:.3f},{y:.3f}) circle (0.025);\n"


# ====================================================================== montage à reflux
BX, BY, BR = 0.0, 1.55, 0.75          # ballon : centre et rayon (cm de dessin)
COL = 0.18                             # demi-largeur du col
COL_HAUT = 2.95                        # haut du col (rodage)
CH_HAUT = 1.35                         # haut du chauffe-ballon
R_INT, R_EXT = 0.12, 0.32              # tube intérieur et manchon du réfrigérant
J_BAS, J_HAUT = 3.3, 5.55              # manchon
T_HAUT = 6.0                           # haut du tube intérieur (ouvert)
Y_ENTREE, Y_SORTIE = 3.6, 5.25         # tubulures (à droite) : basse et haute


def hauteur_remplissage(frac):
    """Hauteur du liquide (en rayons, depuis le bas) qui remplit la fraction frac du volume d’une sphère :
    V(h) / V = h²(3 − h) / 4 pour un rayon 1 (dichotomie)."""
    lo, hi = 0.0, 2.0
    for _ in range(60):
        h = (lo + hi) / 2
        if h * h * (3 - h) / 4 < frac:
            lo = h
        else:
            hi = h
    return (lo + hi) / 2


def niveau_ballon(frac):
    return BY - BR + hauteur_remplissage(frac) * BR


def ballon_reflux(frac=0.5, ponce=True):
    ang = degrees(asin(COL / BR))
    yc = BY + sqrt(BR ** 2 - COL ** 2)
    niveau = niveau_ballon(frac)
    s = ""
    # support élévateur
    s += "\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.6pt] (-1.0,0.0) rectangle (1.0,0.08);\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.6pt] (-1.0,0.47) rectangle (1.0,0.55);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (-0.75,0.08) -- (0.75,0.47) (-0.75,0.47) -- (0.75,0.08);\n"
    # chauffe-ballon : creux sphérique qui épouse le ballon
    rc = BR + 0.04
    a0 = degrees(asin((CH_HAUT - BY) / rc))
    xc = sqrt(rc ** 2 - (CH_HAUT - BY) ** 2)
    s += (f"\\filldraw[fill=otInk!28,draw=otInk!70,line width=0.7pt] (-1.15,0.55) -- (1.15,0.55) -- (1.15,{CH_HAUT}) -- ({xc:.3f},{CH_HAUT}) "
          f"arc[start angle={a0:.2f},end angle={-180 - a0:.2f},radius={rc:.2f}] -- (-1.15,{CH_HAUT}) -- cycle;\n")
    s += "\\fill[otInk!60] (0.92,0.78) circle (0.07);\n"
    # ballon et son contenu
    s += f"\\fill[white] ({BX},{BY}) circle ({BR});\n"
    s += f"\\begin{{scope}}\\clip ({BX},{BY}) circle ({BR - 0.02});\n\\fill[otOrange!22] (-1,0) rectangle (1,{niveau:.3f});\n\\end{{scope}}\n"
    dx = sqrt(BR ** 2 - (niveau - BY) ** 2) - 0.03
    s += f"\\draw[otOrange!70!black,line width=0.5pt] ({-dx:.3f},{niveau:.3f}) -- ({dx:.3f},{niveau:.3f});\n"
    if ponce:
        for (x, y) in ((-0.28, 0.98), (0.0, 0.9), (0.26, 0.97)):
            s += f"\\fill[otInk!65] ({x - 0.06:.2f},{y:.2f}) -- ({x:.2f},{y + 0.06:.2f}) -- ({x + 0.07:.2f},{y + 0.01:.2f}) -- ({x + 0.03:.2f},{y - 0.05:.2f}) -- cycle;\n"
    s += (f"\\draw[verre] (-{COL},{COL_HAUT}) -- (-{COL},{yc:.3f}) arc[start angle={90 + ang:.2f},end angle={450 - ang:.2f},radius={BR}] "
          f"-- ({COL},{COL_HAUT});\n")
    return s


def refrigerant(bouchon=False):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt] (-0.21,{COL_HAUT - 0.12}) rectangle (0.21,{COL_HAUT + 0.12});\n"
    bas = COL_HAUT + 0.12
    eau = (f"(-{R_INT},{J_BAS - 0.15}) -- (-{R_EXT},{J_BAS}) -- (-{R_EXT},{J_HAUT}) -- (-{R_INT},{J_HAUT + 0.15}) -- "
           f"({R_INT},{J_HAUT + 0.15}) -- ({R_EXT},{J_HAUT}) -- ({R_EXT},{J_BAS}) -- ({R_INT},{J_BAS - 0.15}) -- cycle")
    s += f"\\fill[blue!12] {eau};\n"
    for y in (Y_ENTREE, Y_SORTIE):
        s += f"\\fill[blue!12] ({R_EXT},{y - 0.07}) rectangle (0.9,{y + 0.07});\n"
    s += f"\\fill[white] (-{R_INT},{bas}) rectangle ({R_INT},{T_HAUT});\n"
    s += f"\\draw[verre] (-{R_INT},{bas}) -- (-{R_INT},{T_HAUT}) ({R_INT},{bas}) -- ({R_INT},{T_HAUT});\n"
    s += f"\\draw[verre] (-{R_INT},{J_BAS - 0.15}) -- (-{R_EXT},{J_BAS}) -- (-{R_EXT},{J_HAUT}) -- (-{R_INT},{J_HAUT + 0.15});\n"
    s += (f"\\draw[verre] ({R_INT},{J_BAS - 0.15}) -- ({R_EXT},{J_BAS}) -- ({R_EXT},{Y_ENTREE - 0.07}) "
          f"({R_EXT},{Y_ENTREE + 0.07}) -- ({R_EXT},{Y_SORTIE - 0.07}) ({R_EXT},{Y_SORTIE + 0.07}) -- ({R_EXT},{J_HAUT}) -- ({R_INT},{J_HAUT + 0.15});\n")
    for y in (Y_ENTREE, Y_SORTIE):
        s += f"\\draw[verre] ({R_EXT},{y - 0.07}) -- (0.9,{y - 0.07}) ({R_EXT},{y + 0.07}) -- (0.9,{y + 0.07});\n"
    if bouchon:
        s += (f"\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt] (-0.15,{T_HAUT - 0.14}) -- (0.15,{T_HAUT - 0.14}) "
              f"-- (0.2,{T_HAUT + 0.16}) -- (-0.2,{T_HAUT + 0.16}) -- cycle;\n")
    return s


def fleches_eau(bon=True):
    bas, haut = (Y_ENTREE, Y_SORTIE) if bon else (Y_SORTIE, Y_ENTREE)
    return (f"\\draw[eauF] (1.4,{bas}) -- (0.98,{bas});\n"       # l’eau entre
            f"\\draw[eauF] (0.98,{haut}) -- (1.4,{haut});\n")     # l’eau sort


def lab_gauche(y_txt, cible, texte, style="leg"):
    x, y = cible
    return (f"\\draw[rappel] (-1.55,{y_txt}) -- ({x:.3f},{y:.3f});\n" + point(x, y)
            + f"\\node[{style},anchor=east] at (-1.6,{y_txt}) {{{texte}}};\n")


def num_gauche(y_txt, cible, n):
    x, y = cible
    return (f"\\draw[rappel] (-1.55,{y_txt}) -- ({x:.3f},{y:.3f});\n" + point(x, y)
            + f"\\node[num] at (-1.8,{y_txt}) {{{n}}};\n")


CIBLES = {
    "refrigerant": (4.6, (-R_EXT, 4.6)),
    "ballon": (2.75, (-0.53, 2.08)),
    "melange": (1.85, (-0.35, 1.3)),
    "chauffe": (0.95, (-1.15, 0.95)),
    "support": (0.27, (-1.0, 0.27)),
}


def reflux(mode):
    """mode : cours, en3 (numéros), ex3 (corrigé), en12 (montage fautif), ex12 (montage corrigé)."""
    faux = mode == "en12"
    s = "\\begin{tikzpicture}\n" + ballon_reflux(frac=0.75 if faux else 0.5, ponce=not faux) + refrigerant(bouchon=faux)
    if mode == "en3":
        for n, cle in ((1, "refrigerant"), (4, "ballon"), (5, "melange"), (6, "chauffe"), (7, "support")):
            y, c = CIBLES[cle]
            s += num_gauche(y, c, n)
        s += f"\\node[num] at (1.2,{Y_SORTIE}) {{2}};\n\\node[num] at (1.2,{Y_ENTREE}) {{3}};\n"
        return s + "\\end{tikzpicture}"
    noms = {"refrigerant": "réfrigérant à eau", "ballon": "ballon", "melange": "mélange\\\\réactionnel et\\\\pierre ponce",
            "chauffe": "chauffe-ballon", "support": "support élévateur"}
    if mode == "ex3":
        noms = {"refrigerant": "1 : réfrigérant\\\\à eau", "ballon": "4 : ballon", "melange": "5 : mélange\\\\réactionnel et\\\\pierre ponce",
                "chauffe": "6 : chauffe-ballon", "support": "7 : support\\\\élévateur"}
    if faux:
        noms["melange"] = "mélange réactionnel"
    for cle, (y, c) in CIBLES.items():
        style = "legV" if (mode == "ex12" and cle == "melange") else "leg"
        s += lab_gauche(y, c, noms[cle], style)
    s += fleches_eau(bon=not faux)
    if mode == "cours":
        s += f"\\node[leg,anchor=west] at (1.5,{Y_SORTIE}) {{sortie d’eau}};\n\\node[leg,anchor=west] at (1.5,{Y_ENTREE}) {{entrée d’eau}};\n"
        s += "\\draw[rappel] (0.95,4.45) -- (0.0,4.45);\n" + point(0.0, 4.45)
        s += "\\node[legN,anchor=west,align=left] at (1.0,4.45) {les vapeurs se\\\\condensent ici};\n"
        s += f"\\node[legG,anchor=west] at (0.3,{T_HAUT}) {{haut ouvert}};\n"
    elif mode == "ex3":
        s += f"\\node[leg,anchor=west] at (1.5,{Y_SORTIE}) {{2 : sortie d’eau}};\n\\node[leg,anchor=west] at (1.5,{Y_ENTREE}) {{3 : entrée d’eau}};\n"
    elif faux:
        s += f"\\node[leg,anchor=west] at (1.5,{Y_SORTIE}) {{arrivée\\\\d’eau froide}};\n\\node[leg,anchor=west] at (1.5,{Y_ENTREE}) {{départ\\\\de l’eau}};\n"
        s += f"\\draw[rappel] (0.22,{T_HAUT + 0.05}) -- (0.55,{T_HAUT + 0.05});\n\\node[leg,anchor=west] at (0.58,{T_HAUT + 0.05}) {{bouchon}};\n"
    else:   # ex12 : montage corrigé
        s += f"\\node[legV,anchor=west] at (1.5,{Y_SORTIE}) {{sortie d’eau\\\\en haut}};\n\\node[legV,anchor=west] at (1.5,{Y_ENTREE}) {{entrée d’eau\\\\en bas}};\n"
        s += f"\\node[legV,anchor=west] at (0.3,{T_HAUT + 0.05}) {{haut ouvert}};\n"
        s += f"\\draw[rappel] (1.45,2.3) -- (0.55,{BY});\n" + point(0.55, BY)
        s += "\\node[legV,anchor=west] at (1.5,2.3) {rempli au plus\\\\à moitié};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_reflux"] = reflux("cours")
FIGURES["en3_reflux"] = reflux("en3")
FIGURES["ex3_cor"] = reflux("ex3")
FIGURES["en12_montage"] = reflux("en12")
FIGURES["ex12_cor"] = reflux("ex12")


# ====================================================================== pictogrammes de danger (SGH)
def losange(x, y, a=0.75):
    return (f"\\filldraw[fill=white,draw=red!85!black,line width=2.2pt,line join=miter] ({x},{y + a}) -- ({x + a},{y}) "
            f"-- ({x},{y - a}) -- ({x - a},{y}) -- cycle;\n")


def picto(nature, x, y):
    s = losange(x, y)
    if nature == "flamme":
        s += f"\\fill[black] ({x - 0.26:.2f},{y - 0.36:.2f}) rectangle ({x + 0.26:.2f},{y - 0.29:.2f});\n"
        s += (f"\\fill[black] ({x - 0.2:.2f},{y - 0.27:.2f}) .. controls ({x - 0.32:.2f},{y - 0.04:.2f}) and ({x - 0.12:.2f},{y + 0.12:.2f}) .. "
              f"({x - 0.04:.2f},{y + 0.42:.2f}) .. controls ({x + 0.06:.2f},{y + 0.2:.2f}) and ({x + 0.3:.2f},{y + 0.08:.2f}) .. ({x + 0.21:.2f},{y - 0.27:.2f}) -- cycle;\n")
        s += (f"\\fill[white] ({x - 0.07:.2f},{y - 0.27:.2f}) .. controls ({x - 0.13:.2f},{y - 0.12:.2f}) and ({x - 0.02:.2f},{y - 0.04:.2f}) .. "
              f"({x:.2f},{y + 0.08:.2f}) .. controls ({x + 0.05:.2f},{y - 0.05:.2f}) and ({x + 0.13:.2f},{y - 0.12:.2f}) .. ({x + 0.08:.2f},{y - 0.27:.2f}) -- cycle;\n")
    elif nature == "exclamation":
        s += f"\\fill[black] ({x - 0.085:.3f},{y + 0.4:.2f}) -- ({x + 0.085:.3f},{y + 0.4:.2f}) -- ({x + 0.05:.2f},{y - 0.12:.2f}) -- ({x - 0.05:.2f},{y - 0.12:.2f}) -- cycle;\n"
        s += f"\\fill[black] ({x:.2f},{y - 0.28:.2f}) circle (0.08);\n"
    elif nature == "tete":
        s += f"\\draw[black,line width=3.2pt,line cap=round] ({x - 0.27:.2f},{y - 0.37:.2f}) -- ({x + 0.27:.2f},{y - 0.17:.2f}) ({x - 0.27:.2f},{y - 0.17:.2f}) -- ({x + 0.27:.2f},{y - 0.37:.2f});\n"
        s += f"\\fill[black] ({x:.2f},{y + 0.14:.2f}) circle (0.23);\n\\fill[black] ({x - 0.12:.2f},{y - 0.12:.2f}) rectangle ({x + 0.12:.2f},{y + 0.02:.2f});\n"
        s += f"\\fill[white] ({x - 0.085:.3f},{y + 0.13:.2f}) circle (0.06) ({x + 0.085:.3f},{y + 0.13:.2f}) circle (0.06);\n"
        s += f"\\fill[white] ({x:.2f},{y + 0.04:.2f}) -- ({x - 0.03:.2f},{y - 0.02:.2f}) -- ({x + 0.03:.2f},{y - 0.02:.2f}) -- cycle;\n"
        s += f"\\draw[white,line width=0.6pt] ({x - 0.04:.2f},{y - 0.12:.2f}) -- ({x - 0.04:.2f},{y - 0.05:.2f}) ({x + 0.04:.2f},{y - 0.12:.2f}) -- ({x + 0.04:.2f},{y - 0.05:.2f});\n"
    elif nature == "sante":
        s += f"\\fill[black] ({x:.2f},{y + 0.25:.2f}) circle (0.11);\n"
        s += (f"\\fill[black] ({x - 0.27:.2f},{y - 0.36:.2f}) -- ({x - 0.27:.2f},{y - 0.1:.2f}) .. controls ({x - 0.27:.2f},{y + 0.07:.2f}) and ({x - 0.14:.2f},{y + 0.1:.2f}) .. "
              f"({x:.2f},{y + 0.1:.2f}) .. controls ({x + 0.14:.2f},{y + 0.1:.2f}) and ({x + 0.27:.2f},{y + 0.07:.2f}) .. ({x + 0.27:.2f},{y - 0.1:.2f}) -- ({x + 0.27:.2f},{y - 0.36:.2f}) -- cycle;\n")
        # étoile blanche à 8 branches sur la poitrine (tracé, pas un nœud : le détecteur de textes l’ignore)
        pts = []
        for k in range(16):
            r = 0.17 if k % 2 == 0 else 0.075
            a = radians(90 + 22.5 * k)
            pts.append(f"({x + r * cos(a):.3f},{y - 0.14 + r * sin(a):.3f})")
        s += "\\fill[white] " + " -- ".join(pts) + " -- cycle;\n"
    else:
        raise ValueError(nature)
    return s


PICTOS = [("flamme", "inflammable"), ("tete", "toxique"), ("exclamation", "nocif\\\\ou irritant"), ("sante", "danger grave\\\\pour la santé")]
PRECAUTIONS = ["loin de toute\\\\flamme", "gants, hotte,\\\\ne pas respirer", "lunettes\\\\et gants", "hotte, gants,\\\\lunettes"]


def pictos(mode):
    s = "\\begin{tikzpicture}\n"
    for i, (nature, sens) in enumerate(PICTOS):
        x, y = (4.6 if mode == "cours" else 3.0) * (i % 2), -2.0 * (i // 2)
        s += picto(nature, x, y)
        if mode == "cours":
            s += f"\\node[leg,anchor=west,align=left] at ({x + 0.95:.2f},{y}) {{{sens}}};\n"
        else:
            s += f"\\node[num] at ({x + 1.1:.2f},{y}) {{{i + 1}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_pictos"] = pictos("cours")
FIGURES["en2_pictos"] = pictos("en")


def pictos_cor():
    s = "\\begin{tikzpicture}\n"
    for i, (nature, sens) in enumerate(PICTOS):
        x, y = 4.55 * (i % 2), -2.3 * (i // 2)
        s += picto(nature, x, y)
        s += f"\\node[legN,anchor=south west,align=left] at ({x + 0.9:.2f},{y + 0.05:.2f}) {{{i + 1} : {sens}}};\n"
        s += f"\\node[legV,anchor=north west,align=left] at ({x + 0.9:.2f},{y - 0.05:.2f}) {{{PRECAUTIONS[i]}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor"] = pictos_cor()


# ====================================================================== chromatographie : cuve pendant l’élution (cours)
def cuve_ccm():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[blue!10] (0.03,0.03) rectangle (3.17,0.45);\n"
    s += "\\draw[verre] (0,4.4) -- (0,0) -- (3.2,0) -- (3.2,4.4);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] (-0.15,4.4) rectangle (3.35,4.6);\n"
    # plaque : partie mouillée sous le front
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (0.9,0.05) rectangle (2.3,4.1);\n"
    s += "\\fill[otNavy!8] (0.92,0.07) rectangle (2.28,2.7);\n"
    s += "\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0.9,2.7) -- (2.3,2.7);\n"
    s += "\\draw[otInk!55,line width=0.5pt] (1.0,0.75) -- (2.2,0.75);\n"
    for x, taches in ((1.25, [1.45]), (1.6, [1.2, 2.05]), (1.95, [2.05])):
        s += f"\\fill[otInk!70] ({x},0.75) circle (0.03);\n"
        for h in taches:
            s += f"\\fill[violet!50] ({x},{h}) ellipse (0.12 and 0.07);\n"
    for y, cible, texte in ((4.5, (3.25, 4.5), "couvercle"), (3.5, (2.3, 3.5), "plaque"), (2.7, (2.3, 2.7), "front de l’éluant"),
                            (1.15, (2.2, 0.75), "ligne de dépôt\\\\(au crayon)"), (0.25, (3.0, 0.25), "éluant")):
        s += f"\\draw[rappel] (3.65,{y}) -- ({cible[0]},{cible[1]});\n" + point(*cible)
        s += f"\\node[leg,anchor=west] at (3.7,{y}) {{{texte}}};\n"
    s += "\\draw[rappel] (-0.45,3.0) -- (0.0,3.0);\n\\node[leg,anchor=east] at (-0.5,3.0) {cuve};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_ccm"] = cuve_ccm()


# ====================================================================== plaques révélées (à l’échelle : k cm de dessin par cm réel)
def plaque(depots, front, noms, k=0.55, pas=1.0, lignes=(), notes="", etiq_droite=True):
    larg = pas * len(depots) + 0.6
    H = (front + 1.6) * k
    y0 = 1.0 * k
    yf = (1.0 + front) * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (0,0) rectangle ({larg:.2f},{H:.3f});\n"
    s += f"\\draw[otInk!55,line width=0.5pt] (0.12,{y0:.3f}) -- ({larg - 0.12:.2f},{y0:.3f});\n"
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{yf:.3f}) -- ({larg:.2f},{yf:.3f});\n"
    for h in lignes:
        y = (1.0 + h) * k
        s += f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0.1,{y:.3f}) -- ({larg - 0.1:.2f},{y:.3f});\n"
    for i, (taches, nom) in enumerate(zip(depots, noms)):
        x = 0.3 + pas * (i + 0.5)
        s += f"\\fill[otInk!70] ({x:.2f},{y0:.3f}) circle (0.035);\n"
        for h in taches:
            s += f"\\fill[violet!55] ({x:.2f},{(1.0 + h) * k:.3f}) ellipse (0.19 and 0.1);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{nom}}};\n"
    if etiq_droite:
        s += f"\\draw[rappel] ({larg:.2f},{yf:.3f}) -- ({larg + 0.3:.2f},{yf:.3f});\n\\node[legN,anchor=west] at ({larg + 0.32:.2f},{yf:.3f}) {{front de l’éluant}};\n"
        s += f"\\draw[rappel] ({larg:.2f},{y0:.3f}) -- ({larg + 0.3:.2f},{y0:.3f});\n\\node[leg,anchor=west] at ({larg + 0.32:.2f},{y0:.3f}) {{ligne de dépôt}};\n"
    return s + notes + "\\end{tikzpicture}"


# exercice 4 : 1 réactif, 2 produit synthétisé, 3 extrait naturel, 4 espèce de référence pure
CCM4 = dict(depots=[[1.8], [1.8, 3.9], [0.9, 3.9, 5.1], [3.9]], front=6.0, noms=["1", "2", "3", "4"])
FIGURES["en4_ccm"] = plaque(**CCM4)
FIGURES["ex4_cor"] = plaque(**CCM4, lignes=(1.8, 3.9),
                            notes="\\node[legV,anchor=north west,align=left] at (-0.1,-0.6) {même hauteur : même espèce\\\\(réactif : $1{,}8$ cm ; produit : $3{,}9$ cm)};\n")


def cote(x, y1, y2, texte, cote_gauche=True, style="leg"):
    s = f"\\draw[otInk!75,line width=0.5pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({x:.2f},{y1:.3f}) -- ({x:.2f},{y2:.3f});\n"
    ym = (y1 + y2) / 2
    if cote_gauche:
        s += f"\\node[{style},anchor=east] at ({x - 0.06:.2f},{ym:.3f}) {{{texte}}};\n"
    else:
        s += f"\\node[{style},anchor=west] at ({x + 0.06:.2f},{ym:.3f}) {{{texte}}};\n"
    return s


# exercice 5 : huile essentielle de menthe (hauteurs en cm au-dessus de la ligne de dépôt)
FRONT5, TACHES5 = 5.0, [1.5, 2.8]
REF5 = {"menthol": 0.30, "menthone": 0.56, "acétate de menthyle": 0.80}
K5 = 0.6


def ccm5(cor=False):
    y0 = 1.0 * K5
    notes = cote(-0.3, y0, (1.0 + FRONT5) * K5, "$D$")
    notes += cote(0.55, y0, (1.0 + TACHES5[1]) * K5, "$d_2$")
    notes += cote(1.75, y0, (1.0 + TACHES5[0]) * K5, "$d_1$", cote_gauche=False)
    if cor:
        for h, nom in zip(TACHES5, ("menthol", "menthone")):
            rf = h / FRONT5
            notes += f"\\node[legV,anchor=west] at (2.5,{(1.0 + h) * K5:.3f}) {{$R_f = {fr(rf, 2)}$ : {nom}}};\n"
    return plaque([TACHES5], FRONT5, ["H"], k=K5, pas=1.6, notes=notes)


FIGURES["en5_ccm"] = ccm5()
FIGURES["ex5_cor"] = ccm5(cor=True)

# exercice 9 : une tache inconnue, identifiée par son rapport frontal (programme Python)
FRONT9, TACHE9 = 6.0, 2.7
REF9 = {"coumarine": 0.70, "vanilline": 0.45, "éthylvanilline": 0.55}
K9 = 0.55


def ccm9(cor=False):
    y0 = 1.0 * K9
    notes = cote(-0.3, y0, (1.0 + FRONT9) * K9, "$D$")
    notes += cote(0.55, y0, (1.0 + TACHE9) * K9, "$d$")
    if cor:
        notes += f"\\node[legV,anchor=west] at (2.5,{(1.0 + TACHE9) * K9:.3f}) {{$R_f = {fr(TACHE9 / FRONT9, 2)}$ : vanilline}};\n"
    return plaque([[TACHE9]], FRONT9, ["X"], k=K9, pas=1.6, notes=notes)


FIGURES["en9_ccm"] = ccm9()
FIGURES["ex9_cor"] = ccm9(cor=True)

# exercice 11 : G extrait de gousse, S vanilline synthétisée, V vanilline pure du commerce
CCM11 = dict(depots=[[1.2, 2.7, 4.4], [2.7], [2.7]], front=6.0, noms=["G", "S", "V"])
FIGURES["en11_ccm"] = plaque(**CCM11)
FIGURES["ex11_cor"] = plaque(**CCM11, lignes=(2.7,),
                             notes="\\node[legV,anchor=north west,align=left] at (-0.1,-0.6) {G, S et V ont une tache à $2{,}7$ cm :\\\\la vanilline ; S ne contient qu’elle};\n")


# ====================================================================== ampoule à décanter
def ampoule(lab_haut, lab_bas, style="leg", bas_haut=(2.2, 3.0), lab_extra=""):
    yi, ys = bas_haut
    droite = "(0.14,3.65) .. controls (0.5,3.4) and (0.95,3.1) .. (0.95,2.7) .. controls (0.95,2.1) and (0.4,1.3) .. (0.1,0.95)"
    gauche = "(-0.1,0.95) .. controls (-0.4,1.3) and (-0.95,2.1) .. (-0.95,2.7) .. controls (-0.95,3.1) and (-0.5,3.4) .. (-0.14,3.65)"
    corps = f"{droite} -- {gauche} -- cycle"
    s = "\\begin{tikzpicture}\n"
    # support : tige et anneau
    s += "\\fill[otInk!45] (-1.75,-1.1) rectangle (-1.65,4.3);\n\\draw[otInk!60,line width=1.6pt] (-1.65,1.73) -- (-0.66,1.73);\n"
    s += "\\begin{scope}\\clip " + corps + ";\n"
    s += f"\\fill[otNavy!14] (-1,0.9) rectangle (1,{yi});\n\\fill[otOrange!22] (-1,{yi}) rectangle (1,{ys});\n\\end{{scope}}\n"
    s += f"\\draw[otInk!55,line width=0.5pt] (-0.88,{yi}) -- (0.88,{yi});\n"
    s += f"\\draw[otOrange!70!black,line width=0.5pt] (-0.82,{ys}) -- (0.82,{ys});\n"
    s += f"\\draw[verre] {droite} -- (0.1,0.6) (-0.1,0.6) -- {gauche};\n"
    s += "\\draw[verre] (0.14,3.65) -- (0.14,4.0) (-0.14,3.65) -- (-0.14,4.0);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] (-0.17,3.95) rectangle (0.17,4.25);\n"
    s += "\\draw[otInk!60,line width=1.2pt] (-0.66,1.73) arc[start angle=180,end angle=360,x radius=0.66,y radius=0.1];\n"
    # robinet et tige
    s += "\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.6pt] (-0.25,0.47) rectangle (0.25,0.63);\n"
    s += "\\draw[verre] (-0.05,0.47) -- (-0.05,0.0) (0.05,0.47) -- (0.05,0.0);\n"
    # bécher
    s += "\\fill[otNavy!8] (-0.62,-1.07) rectangle (0.62,-0.75);\n\\draw[verre] (-0.65,-0.15) -- (-0.65,-1.1) -- (0.65,-1.1) -- (0.65,-0.15);\n"
    for y, cible, texte in ((4.1, (0.17, 4.1), "bouchon"), ((ys + yi) / 2 + 0.05, (0.55, (ys + yi) / 2), lab_haut),
                            ((yi + 0.95) / 2 - 0.05, (0.25, 1.35), lab_bas), (0.55, (0.25, 0.55), "robinet"), (-0.6, (0.65, -0.6), "bécher")):
        st = style if texte in (lab_haut, lab_bas) else "leg"
        s += f"\\draw[rappel] (1.45,{y:.3f}) -- ({cible[0]:.3f},{cible[1]:.3f});\n" + point(*cible)
        s += f"\\node[{st},anchor=west,align=left] at (1.5,{y:.3f}) {{{texte}}};\n"
    return s + lab_extra + "\\end{tikzpicture}"


FIGURES["c_ampoule"] = ampoule("liquide le moins dense\\\\(au-dessus)", "liquide le plus dense\\\\(au-dessous)")
D_ESTER6, D_EAU6 = 0.87, 1.10
FIGURES["en6_ampoule"] = ampoule("phase A", "phase B")
FIGURES["ex6_cor"] = ampoule(f"A : phase organique\\\\(ester, $d = {fr(D_ESTER6, 2)}$)", f"B : phase aqueuse\\\\(eau salée, $d = {fr(D_EAU6, 2)}$)", style="legV")


# ====================================================================== banc Kofler
def xk(T):
    return 0.3 + (T - 50) * 0.035


def kofler(Tf, cor_txt=None):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[left color=otNavy!18,right color=red!30,draw=otInk!70,line width=0.7pt] (0,0) rectangle (8.0,0.45);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (0,0) rectangle (8.0,0.45);\n"
    for T in range(50, 261, 10):
        L = 0.17 if T % 50 == 0 else 0.08
        s += f"\\draw[otInk!75,line width=0.5pt] ({xk(T):.3f},0) -- ({xk(T):.3f},{-L});\n"
        if T % 50 == 0:
            s += f"\\node[leg,anchor=north] at ({xk(T):.3f},-0.2) {{${T}$}};\n"
    s += "\\node[legG,anchor=north west] at (7.95,-0.2) {°C};\n"
    # poudre : solide du côté froid, liquide au-delà de la température de fusion
    x0, xf = xk(Tf - 30), xk(Tf)
    n = 14
    for i in range(n):
        x = x0 + (xf - x0 - 0.06) * i / (n - 1)
        s += f"\\fill[otInk!55] ({x:.3f},{0.52 + 0.025 * (i % 2):.3f}) circle (0.035);\n"
    s += f"\\fill[otNavy!35] ({xf:.3f},0.46) .. controls ({xf + 0.1:.3f},0.56) and ({xk(Tf + 12):.3f},0.56) .. ({xk(Tf + 14):.3f},0.46) -- cycle;\n"
    # curseur
    s += f"\\fill[otNavy] ({xf:.3f},0.62) -- ({xf - 0.1:.3f},0.84) -- ({xf + 0.1:.3f},0.84) -- cycle;\n"
    s += f"\\draw[otNavy,line width=0.6pt] ({xf:.3f},0.84) -- ({xf:.3f},1.32);\n"
    s += f"\\node[legN,anchor=south] at ({xf:.3f},1.32) {{curseur : ${Tf}$ °C}};\n"
    s += "\\node[legG,anchor=north west] at (0.0,-0.62) {côté froid};\n\\node[legG,anchor=north east] at (8.0,-0.62) {côté chaud};\n"
    s += f"\\node[leg,anchor=east] at ({xf - 0.22:.3f},0.95) {{solide}};\n\\node[leg,anchor=west] at ({xf + 0.22:.3f},0.95) {{liquide}};\n"
    if cor_txt:
        s += f"\\node[legV,anchor=north west,align=left] at (0.0,-1.15) {{{cor_txt}}};\n"
    return s + "\\end{tikzpicture}"


TF7 = 122
TABLE_TF = {"vanilline": 82, "acide benzoïque": 122, "aspirine": 135, "paracétamol": 169}
FIGURES["en7_kofler"] = kofler(TF7)
FIGURES["ex7_cor"] = kofler(TF7, cor_txt="$122$ °C : c’est la température de fusion\\\\de l’acide benzoïque (tableau de données)")


# ====================================================================== filtration sous vide (Büchner)
def buchner(cor=False):
    s = "\\begin{tikzpicture}\n"
    fiole = "(-0.3,2.2) -- (-0.3,1.6) -- (-1.0,0.0) -- (1.0,0.0) -- (0.3,1.6) -- (0.3,1.88)"
    s += "\\begin{scope}\\clip (-0.3,1.6) -- (-1.0,0.0) -- (1.0,0.0) -- (0.3,1.6) -- cycle;\n\\fill[otNavy!12] (-1.1,0) rectangle (1.1,0.42);\n\\end{scope}\n"
    s += "\\draw[otNavy!60,line width=0.5pt] (-0.82,0.42) -- (0.82,0.42);\n"
    s += f"\\draw[verre] {fiole} -- (0.95,1.88) (0.3,2.2) -- (0.3,2.02) -- (0.95,2.02);\n"
    s += "\\draw[otInk!70,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.0,1.95) -- (1.6,1.95);\n"
    # cône de caoutchouc et Büchner (tige ouverte en bas, plaque perforée)
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] (-0.38,2.42) -- (0.38,2.42) -- (0.3,2.12) -- (-0.3,2.12) -- cycle;\n"
    s += "\\fill[white] (-0.08,1.65) -- (-0.08,2.55) -- (-0.8,2.78) -- (-0.8,3.6) -- (0.8,3.6) -- (0.8,2.78) -- (0.08,2.55) -- (0.08,1.65) -- cycle;\n"
    s += "\\draw[verre] (-0.08,1.65) -- (-0.08,2.55) -- (-0.8,2.78) -- (-0.8,3.6) -- (-0.72,3.6) -- (-0.72,2.86);\n"
    s += "\\draw[verre] (0.08,1.65) -- (0.08,2.55) -- (0.8,2.78) -- (0.8,3.6) -- (0.72,3.6) -- (0.72,2.86);\n"
    s += "\\draw[otInk!75,line width=0.8pt,dash pattern=on 2.5pt off 1.2pt] (-0.72,2.86) -- (0.72,2.86);\n"
    s += "\\draw[otInk!45,line width=0.9pt] (-0.7,2.92) -- (0.7,2.92);\n"
    for i in range(13):
        x = -0.62 + 0.103 * i
        s += f"\\fill[otInk!40] ({x:.3f},{3.0 + 0.04 * (i % 3):.3f}) -- ({x + 0.05:.3f},{3.08 + 0.04 * (i % 3):.3f}) -- ({x + 0.09:.3f},{3.0 + 0.04 * (i % 3):.3f}) -- cycle;\n"
    if cor:
        lab = [(3.45, (-0.8, 3.45), "1 : entonnoir\\\\Büchner"), (2.55, (-0.55, 2.92), "2 : papier filtre"),
               (1.0, (-0.56, 1.0), "4 : fiole\\\\à vide"), (0.22, (-0.55, 0.22), "5 : filtrat")]
        for y, c, t in lab:
            s += f"\\draw[rappel] (-1.45,{y}) -- ({c[0]},{c[1]});\n" + point(*c) + f"\\node[leg,anchor=east] at (-1.5,{y}) {{{t}}};\n"
        s += "\\draw[rappel] (0.0,4.0) -- (0.0,3.12);\n" + point(0.0, 3.12) + "\\node[leg,anchor=south] at (0.0,4.0) {3 : cristaux d’aspirine};\n"
        s += "\\node[leg,anchor=west,align=left] at (1.65,1.95) {6 : vers la\\\\trompe à eau};\n"
    else:
        for y, c, n in ((3.45, (-0.8, 3.45), 1), (2.55, (-0.55, 2.92), 2), (1.0, (-0.56, 1.0), 4), (0.22, (-0.55, 0.22), 5)):
            s += f"\\draw[rappel] (-1.45,{y}) -- ({c[0]},{c[1]});\n" + point(*c) + f"\\node[num] at (-1.7,{y}) {{{n}}};\n"
        s += "\\draw[rappel] (0.0,4.0) -- (0.0,3.12);\n" + point(0.0, 3.12) + "\\node[num,anchor=south] at (0.0,4.0) {3};\n"
        s += "\\node[num] at (1.85,1.95) {6};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_buchner"] = buchner()
FIGURES["ex10_cor"] = buchner(cor=True)


# ====================================================================== exercice 1 : cartes d’espèces chimiques
CARTES1 = [("A", "vanilline extraite\\\\des gousses de vanille", "naturelle", "legV"),
           ("B", "vanilline fabriquée\\\\en usine", "synthétique et\\\\identique à A", "legB"),
           ("C", "aspartame, édulcorant\\\\inconnu dans la nature", "synthétique\\\\et artificielle", "legR"),
           ("D", "indigo extrait des\\\\feuilles d’indigotier", "naturelle", "legV")]


def cartes(cor=False):
    h = 2.45 if cor else 1.45
    L = 4.1
    s = "\\begin{tikzpicture}\n"
    for i, (lettre, texte, classe, st) in enumerate(CARTES1):
        x, y = (L + 0.3) * (i % 2), -(h + 0.3) * (i // 2)
        s += f"\\path[carte] ({x},{y - h}) rectangle ({x + L},{y});\n"
        s += f"\\node[legN,anchor=north] at ({x + L / 2},{y - 0.06}) {{{lettre}}};\n"
        s += f"\\node[leg,anchor=north] at ({x + L / 2},{y - 0.46}) {{{texte}}};\n"
        if cor:
            s += f"\\draw[otNavy!30,line width=0.5pt] ({x + 0.2},{y - 1.4}) -- ({x + L - 0.2},{y - 1.4});\n"
            s += f"\\node[{st},anchor=north] at ({x + L / 2},{y - 1.5}) {{{classe}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_cartes"] = cartes()
FIGURES["ex1_cor"] = cartes(cor=True)


# ====================================================================== diagrammes en barres (quantités de matière)
def barres(series, ymax, titre, k=0.55, larg=0.55, pas=1.2, cor_couleur=None):
    s = ""
    for i, (nom, v) in enumerate(series):
        x = pas * i
        if v > 0:
            s += f"\\fill[{cor_couleur or 'otNavy!55'}] ({x:.2f},0) rectangle ({x + larg:.2f},{v * k:.3f});\n"
        val = "0" if abs(v) < 1e-9 else fr(v, 2)
        s += f"\\node[leg,anchor=south] at ({x + larg / 2:.2f},{v * k + 0.03:.3f}) {{${val}$}};\n"
        s += f"\\node[leg,anchor=base] at ({x + larg / 2:.2f},-0.4) {{{nom}}};\n"
    s += f"\\draw[otInk!70,line width=0.7pt] (-0.15,0) -- ({pas * len(series) - 0.4:.2f},0);\n"
    s += f"\\node[legN,anchor=south west] at (-0.2,{ymax * k + 0.35:.2f}) {{{titre}}};\n"
    return s


# exercice 8 : acide éthanoïque + alcool isoamylique -> acétate d’isoamyle + eau (nombres stœchiométriques 1)
N8 = {"acide": 0.50, "alcool": 0.20}
X8 = min(N8["acide"], N8["alcool"])
FIN8 = {"acide": N8["acide"] - X8, "alcool": N8["alcool"] - X8, "ester": X8, "eau": X8}
K8 = 3.0


def banane(cor=False):
    s = "\\begin{tikzpicture}\n" + barres([("acide", N8["acide"]), ("alcool", N8["alcool"])], 0.5, "état initial (mol)", k=K8)
    if cor:
        s += "\\begin{scope}[xshift=3.2cm]\n" + barres([(n, FIN8[n]) for n in ("acide", "alcool", "ester", "eau")], 0.5,
                                                         "état final (mol)", k=K8, cor_couleur="otGreenDark!55") + "\\end{scope}\n"
        s += "\\node[legG,anchor=north west,align=left] at (-0.2,-0.6) {transformation supposée totale :\\\\quantités maximales};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_initial"] = banane()
FIGURES["ex8_cor"] = banane(cor=True)

# exercice 12 : acide éthanoïque + alcool benzylique -> éthanoate de benzyle + eau
N12 = {"acide": 0.40, "alcool": 0.15}
X12 = min(N12["acide"], N12["alcool"])
D_ESTER12, D_EAU12 = 1.05, 1.20


# ====================================================================== reprise du 27/11 (audit) : schémas de corrigé ajoutés
def reflux_eau():
    """Ex. 3 Q2 : l'eau entre par la tubulure du bas (3) et remplit le manchon avant de sortir en haut (2)."""
    s = "\\begin{tikzpicture}\n" + ballon_reflux(frac=0.5) + refrigerant() + fleches_eau(bon=True)
    s += f"\\node[legV,anchor=west] at (1.5,{Y_SORTIE}) {{2 : sortie d’eau, en haut}};\n"
    s += f"\\node[legV,anchor=west] at (1.5,{Y_ENTREE}) {{3 : entrée d’eau, en bas}};\n"
    s += f"\\draw[blue!60!black,line width=0.8pt,-{{Stealth[length=2mm]}}] (0.5,{Y_ENTREE + 0.3}) -- (0.5,{Y_SORTIE - 0.3});\n"
    s += f"\\node[legB,anchor=west,align=left] at (1.5,{(Y_ENTREE + Y_SORTIE) / 2}) {{le manchon se remplit\\\\de bas en haut}};\n"
    return s + "\\end{tikzpicture}"


def reflux_bouche():
    """Ex. 3 Q5 : un réfrigérant bouché : la pression monte, le montage peut éclater."""
    s = "\\begin{tikzpicture}\n" + ballon_reflux(frac=0.5) + refrigerant(bouchon=True) + fleches_eau(bon=True)
    s += f"\\draw[rappel] (0.22,{T_HAUT + 0.05}) -- (0.55,{T_HAUT + 0.05});\n\\node[legR,anchor=west] at (0.58,{T_HAUT + 0.05}) {{bouchon : interdit}};\n"
    for a in (20, 60, 120, 160, 200, 340):
        s += f"\\draw[red!70!black,line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({BX},{BY}) ++({a}:0.25) -- ++({a}:0.35);\n"
    s += "\\node[legR,anchor=east,align=right] at (-1.3,1.6) {les gaz chauffés\\\\poussent : la\\\\pression monte,\\\\la verrerie\\\\peut éclater};\n"
    return s + "\\end{tikzpicture}"


def cuves_ccm():
    """Ex. 4 Q1 : ligne de dépôt au crayon au-dessus de l'éluant (correct) ou dans l'éluant (dépôts dissous)."""
    s = "\\begin{tikzpicture}\n"
    yd = 0.6
    for i, (niv, titre, st) in enumerate(((0.35, "correct : dépôts\\\\au-dessus de l’éluant", "legV"), (0.9, "incorrect : dépôts\\\\dans l’éluant", "legR"))):
        x = 3.4 * i
        s += f"\\fill[blue!10] ({x - 0.85:.2f},0) rectangle ({x + 0.85:.2f},{niv:.2f});\n"
        s += f"\\draw[verre] ({x - 0.85:.2f},2.3) -- ({x - 0.85:.2f},0) -- ({x + 0.85:.2f},0) -- ({x + 0.85:.2f},2.3);\n"
        s += f"\\draw[otInk!80,line width=1.4pt] ({x - 1.0:.2f},2.38) -- ({x + 1.0:.2f},2.38);\n"
        s += f"\\draw[otInk!70,line width=0.6pt] ({x - 0.45:.2f},0.08) rectangle ({x + 0.45:.2f},2.1);\n"
        s += f"\\draw[otInk!45,line width=0.4pt] ({x - 0.4:.2f},{yd}) -- ({x + 0.4:.2f},{yd});\n"
        for dx in (-0.22, 0.0, 0.22):
            if niv < yd:
                s += f"\\fill[violet!60] ({x + dx:.2f},{yd}) circle (0.05);\n"
            else:
                s += f"\\fill[violet!25] ({x + dx:.2f},{yd - 0.05:.2f}) ellipse (0.1 and 0.16);\n"
        s += f"\\node[{st},anchor=north] at ({x:.2f},-0.08) {{{titre}}};\n"
    s += f"\\draw[rappel] (-0.5,{yd}) -- (-1.2,1.05);\n\\node[leg,anchor=east] at (-1.22,1.05) {{ligne de dépôt\\\\(au crayon)}};\n"
    s += "\\draw[rappel] (-0.6,0.18) -- (-1.2,0.18);\n\\node[leg,anchor=east] at (-1.22,0.05) {éluant};\n"
    return s + "\\end{tikzpicture}"


def etapes_synthese():
    """Ex. 10 Q1 : les quatre étapes d'une synthèse et les lettres du protocole."""
    s = "\\begin{tikzpicture}\n"
    etapes = (("transformation", "f puis b : réactifs, reflux"), ("isolement", "d puis a : cristallisation, filtration"),
              ("purification", "e : rinçage à l’eau glacée, séchage"), ("identification", "c : température de fusion, CCM"))
    for k, (nom, txt) in enumerate(etapes):
        y = -1.05 * k
        s += f"\\draw[otNavy!60,line width=0.7pt,rounded corners=3pt] (0,{y - 0.4:.2f}) rectangle (2.9,{y + 0.4:.2f});\n"
        s += f"\\node[legN] at (1.45,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[leg,anchor=west] at (3.05,{y:.2f}) {{{txt}}};\n"
        if k < 3:
            s += f"\\draw[otNavy!70,line width=0.9pt,-{{Stealth[length=2mm]}}] (1.45,{y - 0.42:.2f}) -- (1.45,{y - 0.63:.2f});\n"
    s += "\\node[legV,anchor=north west] at (0,-3.65) {ordre : f, b, d, a, e, c};\n"
    return s + "\\end{tikzpicture}"


def phases_jasmin():
    """Ex. 12 Q4 : le liquide le moins dense est au-dessus ; l'ester (1,05) change de place selon l'eau utilisée."""
    s = "\\begin{tikzpicture}\n"
    cas = (("avec l’eau salée", ("ester $1{,}05$", "otOrange!30"), ("eau salée $1{,}20$", "otNavy!14")),
           ("avec l’eau pure", ("eau $1{,}00$", "otNavy!8"), ("ester $1{,}05$", "otOrange!30")))
    for i, (titre, haut, bas) in enumerate(cas):
        x = 3.6 * i
        s += f"\\fill[{bas[1]}] ({x},0) rectangle ({x + 1.1},1.0);\n\\fill[{haut[1]}] ({x},1.0) rectangle ({x + 1.1},2.0);\n"
        s += f"\\draw[otInk!55,line width=0.5pt] ({x},1.0) -- ({x + 1.1},1.0);\n"
        s += f"\\draw[verre] ({x},2.4) -- ({x},0) -- ({x + 1.1},0) -- ({x + 1.1},2.4);\n"
        s += f"\\node[leg,anchor=west] at ({x + 1.2},1.5) {{{haut[0]}}};\n\\node[leg,anchor=west] at ({x + 1.2},0.5) {{{bas[0]}}};\n"
        s += f"\\node[legN,anchor=north] at ({x + 0.55},-0.08) {{{titre}}};\n"
    s += "\\node[legG,anchor=north west] at (-0.2,-0.6) {densités ; le liquide le moins dense est au-dessus};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor2"] = reflux_eau()
FIGURES["ex3_cor5"] = reflux_bouche()
FIGURES["ex4_cor0"] = cuves_ccm()
FIGURES["ex6_cor2"] = ampoule("A : ester, recueillie\\\\en dernier", "B : eau salée, évacuée\\\\en premier", style="legV",
                              lab_extra="\\node[legV,anchor=north west,align=left] at (-1.9,-1.3) {retirer le bouchon, ouvrir le robinet :\\\\B s’écoule ; fermer à la séparation,\\\\puis recueillir A dans un autre bécher};\n")
FIGURES["ex10_cor0"] = etapes_synthese()
FIGURES["ex12_cor2"] = phases_jasmin()
