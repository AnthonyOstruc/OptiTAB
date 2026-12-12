# -*- coding: utf-8 -*-
"""Figures de la page « Poids et masse : exercices corrigés (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/poids-et-masse-3e --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : poids représentés à
l'échelle depuis le centre de gravité, verticaux et vers le bas, graphique
P = f(m) (points, droite par l'origine, coefficient), échelle des puissances
de dix, forces d'interaction opposées et de même valeur, anneaux de Saturne
devant et derrière la planète.

La page a 4 exercices : ex1_* (la citrouille géante), ex2_* (les pots de
confiture), ex3_* (les boules de pétanque) et ex4_* (type brevet : la sonde
Huygens sur Titan).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"

PREAMBULE_EXTRA = r"""
\definecolor{cCitrouille}{HTML}{E8892B}
\definecolor{cTige}{HTML}{6B8E23}
\definecolor{cPoids}{HTML}{C8324B}
\definecolor{cConfiture}{HTML}{B8324F}
\definecolor{cBoule}{HTML}{7D8A96}
\definecolor{cForceA}{HTML}{7B4FBF}
\definecolor{cForceB}{HTML}{1F8A8A}
\definecolor{cSaturne}{HTML}{E3C987}
\definecolor{cAnneau}{HTML}{A88A4E}
\definecolor{cTitan}{HTML}{D9963B}
\definecolor{cSol}{HTML}{8A6D3B}
\definecolor{cTerre}{HTML}{3F8FD8}
\colorlet{fCitrouille}{cCitrouille!70}
\colorlet{fPot}{cConfiture!55}
\colorlet{fBoule}{cBoule!45}
\colorlet{fTitan}{cTitan!55}
\colorlet{fTerre}{cTerre!25}
\colorlet{fSonde}{otNavy!18}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G_TERRE = F("9.8")                 # intensité de la pesanteur sur Terre, en N/kg
G_GRAV = F("6.67e-11")             # constante de gravitation, en N·m²/kg²
M_TERRE = F("5.97e24")             # masse de la Terre, en kg
R_TERRE = F("6.37e6")              # rayon de la Terre, en m
EX1_M = 612                        # masse de la citrouille, en kg
EX1_ECHELLE = 2000                 # représentation : 1 cm pour 2 000 N
EX1_P2 = 3920                      # poids de la deuxième citrouille, en N
EX2_M = [F("0.20"), F("0.35"), F("0.50"), F("0.65"), F("0.80")]   # masses des pots A à E, en kg
EX2_P = [F("2.0"), F("3.4"), F("4.9"), F("6.4"), F("7.8")]        # poids mesurés au dynamomètre (au dixième de newton)
EX2_MAX = 10                       # le dynamomètre est gradué jusqu'à 10 N
EX2_M_GROS = F("1.10")             # le plus gros pot : 1,10 kg
EX3_M = F("0.700")                 # masse d'une boule de pétanque, en kg
EX3_D_CM = 10                      # distance entre les centres des deux boules, en cm
EX3_DIAMETRE_CM = F("7.4")         # diamètre d'une boule (pour le dessin)
EX4_M = 318                        # masse de la sonde Huygens, en kg
G_TITAN = F("1.35")                # intensité de la pesanteur sur Titan, en N/kg
M_TITAN = F("1.345e23")            # masse de Titan, en kg
R_TITAN_KM = 2575                  # rayon de Titan, en km
M_SATURNE = F("5.68e26")           # masse de Saturne, en kg
D_ST_KM = F("1.22e6")              # distance Saturne – Titan, en km
EX4_ECHELLE = 1000                 # représentation : 1 cm pour 1 000 N

# Grandeurs calculées, comme dans la page
EX1_P = EX1_M * G_TERRE                               # 5 997,6 N
EX1_P_ARR = F(round(EX1_P / 100) * 100)               # environ 6 000 N (arrondi à la centaine)
EX1_L_CM = EX1_P_ARR / EX1_ECHELLE                    # 3 cm
EX1_M2 = EX1_P2 / G_TERRE                             # 400 kg
EX2_QUOTIENTS = [p / m for m, p in zip(EX2_M, EX2_P)]  # 10 ; 9,71 ; 9,8 ; 9,85 ; 9,75 N/kg
EX2_G = EX2_P[2] / EX2_M[2]                           # coefficient lu sur la droite : 4,9 ÷ 0,50 = 9,8 N/kg
EX2_P_GROS = EX2_M_GROS * G_TERRE                     # 10,78 N
EX3_D = F(EX3_D_CM, 100)                              # 0,10 m
EX3_F = G_GRAV * EX3_M * EX3_M / EX3_D ** 2           # ≈ 3,3 × 10⁻⁹ N
EX3_P = EX3_M * G_TERRE                               # 6,86 N
EX3_RAPPORT = EX3_P / EX3_F                           # ≈ 2,1 × 10⁹
EX3_F_TERRE = G_GRAV * M_TERRE * EX3_M / R_TERRE ** 2  # ≈ 6,87 N
EX3_F2 = G_GRAV * EX3_M * EX3_M / (2 * EX3_D) ** 2    # ≈ 8,2 × 10⁻¹⁰ N
EX4_P_TERRE = EX4_M * G_TERRE                         # 3 116,4 N
EX4_P_TITAN = EX4_M * G_TITAN                         # 429,3 N
EX4_RAPPORT = G_TERRE / G_TITAN                       # ≈ 7,3
EX4_G_CALC = G_GRAV * M_TITAN / (R_TITAN_KM * 1000) ** 2               # ≈ 1,35 N/kg
EX4_F_ST = G_GRAV * M_SATURNE * M_TITAN / (D_ST_KM * 1000) ** 2       # ≈ 3,4 × 10²¹ N

# Échelles des dessins (relues par verifier.py)
EX2_KX, EX2_KY = F(5), F(3, 10)    # graphique : 5 cm par kilogramme, 0,3 cm par newton
EX2_X0, EX2_Y0 = F(1), F(7, 10)    # origine du graphique
EX2_DYNA_CM = F(7, 20)             # dynamomètre : 0,35 cm par newton
EX3_DESSIN = F(9, 20)              # boules : 0,45 cm sur le dessin pour 1 cm réel
EX3_DECADE_CM = F(3, 5)            # échelle des puissances de dix : 0,6 cm par puissance de 10


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 9{,}8."""
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    s = f"{q}"
    ent, _, frac = s.partition(".")
    groupes = []
    while len(ent) > 3 and ent.isdigit():
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + groupes)
    return ent + ("{,}" + frac if frac else "")


def sci(x, chiffres=2):
    """Écriture scientifique à la française : 3{,}3 \\times 10^{-9}."""
    x = F(x)
    e = math.floor(math.log10(float(x)))
    m = x / F(10) ** e
    q = (Decimal(m.numerator) / Decimal(m.denominator)).quantize(Decimal(1).scaleb(-(chiffres - 1)), rounding=ROUND_HALF_UP)
    if q >= 10:
        q, e = q / 10, e + 1
    return f"{str(q).replace('.', '{,}')} \\times 10^{{{e}}}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG, PAS_FRAC = 0.56, 1.05


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def fleche(t, x1, y1, x2, y2, coul=GRIS, epais=1.0):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def force(t, x1, y1, x2, y2, coul):
    """Flèche d'une force : de son point d'application (x1, y1) à son extrémité (x2, y2)."""
    t.append(rf"\draw[{coul}, line width=1.8pt, -{{Stealth[length=3mm,width=2.4mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def point(t, x, y, nom=None, ancre="east", coul="otInk"):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle (0.055);")
    if nom:
        etiq(t, x - 0.1 if ancre == "east" else x + 0.1, y, nom, ancre=ancre, police=AFF, coul=coul)


def cote(t, x1, x2, y, texte, coul=GRIS, police=TXT, dessous=False):
    """Ligne de cote horizontale de x1 à x2, petits traits aux bouts, texte au-dessus (ou au-dessous)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    if dessous:
        etiq(t, (x1 + x2) / 2, y - 0.14, texte, ancre="north", police=police)
    else:
        etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", police=police)


def boite(t, x, y, larg, texte, coul=NAVY, fond="white", haut=0.66):
    """Encadré centré en (x, y)."""
    t.append(rf"\draw[{coul}, line width=1pt, fill={fond}, rounded corners=4pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y, texte)


def chaine(t, x, y, larg, elements, lg=0.95):
    """Calcul en chaîne vertical : encadrés (texte, couleur) reliés par des flèches (texte, couleur) ;
    le texte d'une flèche est écrit à sa droite. Renvoie le bas du dernier encadré."""
    haut = 0.66
    for k, (texte, coul) in enumerate(elements):
        if k % 2 == 0:
            boite(t, x, y, larg, texte, coul=coul)
            y -= haut / 2
        else:
            fleche(t, x, y - 0.06, x, y - lg + 0.06, coul, 1.2)
            etiq(t, x + 0.18, y - lg / 2, texte, ancre="west", coul=ORANGE_TXT if coul == ORANGE else coul)
            y -= lg + haut / 2
    return y


def echelle(t, x, y, texte):
    """Segment de 1 cm avec petits traits aux bouts et son équivalence écrite à droite."""
    t.append(rf"\draw[otInk, line width=1pt] ({f2(x)},{f2(y)}) -- ({f2(x + 1)},{f2(y)}) ({f2(x)},{f2(y - 0.08)}) -- ({f2(x)},{f2(y + 0.08)}) ({f2(x + 1)},{f2(y - 0.08)}) -- ({f2(x + 1)},{f2(y + 0.08)});")
    etiq(t, x + 1.15, y, texte, ancre="west", police=PETIT)


# ---------------------------------------------------------------------------
# Exercice 1 : la citrouille géante
# ---------------------------------------------------------------------------
EX1_CITROUILLE = (2.6, 1.55, 1.5, 1.05)     # centre et demi-axes de la citrouille de l'énoncé


def citrouille(t, cx, cy, rx, ry, cotes=(0.38, 0.72), fond="fCitrouille"):
    t.append(rf"\draw[otInk!80, line width=0.9pt, fill={fond}] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx)} and {f2(ry)});")
    for k in cotes:
        t.append(rf"\draw[cCitrouille!60!black, line width=0.6pt] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx * k)} and {f2(ry)});")
    t.append(rf"\fill[cTige] ({f2(cx - 0.09)},{f2(cy + ry - 0.04)}) rectangle ({f2(cx + 0.09)},{f2(cy + ry + 0.26)});")


def ex1_enonce():
    t = debut()
    cx, cy, rx, ry = EX1_CITROUILLE
    t.append(r"\draw[otInk, line width=1pt, fill=otInk!12] (0.6,0.3) rectangle (4.6,0.5);")
    t.append(r"\draw[otInk!70, line width=1pt] (0.2,0.3) -- (8.4,0.3);")
    citrouille(t, cx, cy, rx, ry)
    t.append(r"\draw[otInk, line width=1pt] (4.6,0.4) -- (5.6,0.4) -- (5.6,1.6);")
    t.append(r"\draw[otInk, line width=1pt, fill=otInk!8, rounded corners=3pt] (5.0,1.6) rectangle (7.9,2.7);")
    t.append(r"\draw[otInk!60, line width=0.7pt, fill=white] (5.2,1.8) rectangle (7.7,2.5);")
    etiq(t, 6.45, 2.15, rf"${EX1_M}$ kg", police=AFF)
    etiq(t, 6.45, 2.85, r"balance du concours", ancre="south", police=PETIT)
    etiq(t, cx, 0.18, r"plateau de la balance", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        for x, titre, coul, lignes in ((2.05, r"la masse $m$", NAVY, (r"quantité de matière", r"unité : le kilogramme", r"se mesure à la balance", r"même valeur partout")),
                                       (6.15, r"le poids $P$", "cPoids", (r"force due à la Terre", r"unité : le newton", r"dynamomètre", r"dépend du lieu"))):
            t.append(rf"\draw[{coul}, line width=1pt, rounded corners=5pt] ({f2(x - 1.95)},0.0) rectangle ({f2(x + 1.95)},2.85);")
            etiq(t, x, 2.5, titre, police=AFF, coul=coul)
            for k, li in enumerate(lignes):
                etiq(t, x, 1.95 - 0.5 * k, li, police=PETIT)
        legende(t, 0.3, -0.3, [(VERT, rf"la balance affiche ${EX1_M}$ kg : c’est une masse")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.2, 2.6, 3.4, [(rf"$m = {EX1_M}$ kg", NAVY),
                                        (rf"$\times\, g = {dec(G_TERRE, 1)}$ N/kg", ORANGE),
                                        (rf"$P \approx {dec(EX1_P_ARR, 0)}$ N", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$P = {EX1_M} \times {dec(G_TERRE, 1)} = {dec(EX1_P, 1)}$ N")], police=TXT)
    elif qn == 3:
        cx, cy, rx, ry = 1.9, 3.3, 1.25, 0.88
        citrouille(t, cx, cy, rx, ry, cotes=(0.72,), fond="cCitrouille!40")
        L = float(EX1_L_CM)
        force(t, cx, cy, cx, cy - L, "cPoids")
        point(t, cx, cy)
        etiq(t, cx - 0.08, cy + 0.06, r"G", ancre="south east", police=AFF)
        etiq(t, cx + 0.15, cy - ry - (L - ry) / 2, r"$\vec{P}$", ancre="west", coul="cPoids", police=AFF)
        legende(t, 3.65, 4.05, [("otInk", r"point d’application : $G$"), ("otInk", r"direction : verticale"),
                                ("otInk", r"sens : vers le bas"), ("otInk", rf"valeur : ${dec(EX1_P_ARR, 0)}$ N"),
                                ("cPoids", rf"longueur : ${dec(EX1_P_ARR, 0)} \div {dec(EX1_ECHELLE, 0)} = {dec(EX1_L_CM, 0)}$ cm")], police=TXT)
        echelle(t, 3.75, 0.85, rf"$1$ cm pour ${dec(EX1_ECHELLE, 0)}$ N")
    else:
        bas = chaine(t, 2.0, 2.6, 3.4, [(rf"$P = {dec(EX1_P2, 0)}$ N", NAVY),
                                        (rf"$\div\, g = {dec(G_TERRE, 1)}$ N/kg", ORANGE),
                                        (rf"$m = {EX1_M2}$ kg", VERT)])
        x0, k = 4.9, 3.0 / 700
        for nom, m, y, fond in ((r"1\textsuperscript{re}", EX1_M, 2.2, "cCitrouille!35"), (r"2\textsuperscript{e}", EX1_M2, 1.2, "cCitrouille!18")):
            t.append(rf"\draw[otInk, line width=0.8pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + k * float(m))},{f2(y + 0.5)});")
            etiq(t, x0 - 0.08, y + 0.25, nom, ancre="east", police=PETIT)
            etiq(t, x0 + k * float(m) + 0.08, y + 0.25, rf"${m}$ kg", ancre="west", police=PETIT)
        etiq(t, x0, 2.95, r"masses des deux citrouilles", ancre="south west", coul=GRIS, police=PETIT)
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$m = \dfrac{{P}}{{g}} = \dfrac{{{dec(EX1_P2, 0)}}}{{{dec(G_TERRE, 1)}}} = {EX1_M2}$ kg"),
                                     (VERT, rf"${EX1_M2}$ kg $< {EX1_M}$ kg")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les pots de confiture
# ---------------------------------------------------------------------------
def pot(t, x, y_haut, larg=0.7, haut=0.8):
    """Pot de confiture suspendu par son couvercle (haut du couvercle en y_haut)."""
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!35] ({f2(x - larg / 2 - 0.04)},{f2(y_haut - 0.18)}) rectangle ({f2(x + larg / 2 + 0.04)},{f2(y_haut)});")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=fPot, rounded corners=3pt] ({f2(x - larg / 2)},{f2(y_haut - 0.18 - haut)}) rectangle ({f2(x + larg / 2)},{f2(y_haut - 0.18)});")
    t.append(rf"\fill[white] ({f2(x - larg / 2 + 0.1)},{f2(y_haut - 0.18 - haut * 0.7)}) rectangle ({f2(x + larg / 2 - 0.1)},{f2(y_haut - 0.18 - haut * 0.3)});")


def ex2_enonce():
    t = debut()
    k = float(EX2_DYNA_CM)
    xd, y0 = 1.6, 4.3                       # dynamomètre : zéro de la graduation en y0, les newtons vers le bas
    t.append(r"\draw[otInk, line width=1.2pt] (0.6,5.0) -- (2.6,5.0);")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!6, rounded corners=3pt] ({f2(xd - 0.32)},{f2(y0 - EX2_MAX * k - 0.25)}) rectangle ({f2(xd + 0.32)},{f2(y0 + 0.45)});")
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xd)},{f2(y0 + 0.45)}) -- ({f2(xd)},5.0);")
    for n in range(0, EX2_MAX + 1):
        y = y0 - n * k
        t.append(rf"\draw[otInk, line width=0.5pt] ({f2(xd - 0.32)},{f2(y)}) -- ({f2(xd - 0.32 + (0.2 if n % 2 == 0 else 0.11))},{f2(y)});")
        if n % 2 == 0:
            etiq(t, xd - 0.4, y, f"${n}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, xd - 0.4, y0 + 0.3, r"N", ancre="east", coul=GRIS, police=PETIT)
    yi = y0 - float(EX2_P[2]) * k
    t.append(rf"\draw[cPoids, line width=1.4pt] ({f2(xd - 0.3)},{f2(yi)}) -- ({f2(xd + 0.3)},{f2(yi)});")
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xd)},{f2(yi)}) -- ({f2(xd)},{f2(y0 - EX2_MAX * k - 0.55)});")
    pot(t, xd, y0 - EX2_MAX * k - 0.55)
    etiq(t, xd + 0.45, yi, rf"${dec(EX2_P[2], 1)}$ N", ancre="west", coul="cPoids", police=AFF)
    etiq(t, xd, y0 - EX2_MAX * k - 0.55 - 0.18 - 0.8 - 0.1, r"pot C au dynamomètre", ancre="north", police=PETIT)
    # balance de cuisine
    xb = 6.0
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!10, rounded corners=4pt] ({f2(xb - 1.3)},0.4) rectangle ({f2(xb + 1.3)},1.0);")
    t.append(rf"\draw[otInk!60, line width=0.7pt, fill=white] ({f2(xb - 0.65)},0.5) rectangle ({f2(xb + 0.65)},0.9);")
    etiq(t, xb, 0.7, rf"${dec(EX2_M[2], 2)}$ kg", police=AFF)
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(xb - 1.1)},1.0) -- ({f2(xb - 1.1)},1.12) -- ({f2(xb + 1.1)},1.12) -- ({f2(xb + 1.1)},1.0);")
    pot(t, xb, 1.12 + 0.18 + 0.8 + 0.01)
    etiq(t, xb, 0.3, r"pot C sur la balance", ancre="north", police=PETIT)
    return fin(t)


def gx(m):
    return float(EX2_X0 + EX2_KX * m)


def gy(p):
    return float(EX2_Y0 + EX2_KY * p)


def graphe(t, m_max=F("1.2"), p_max=12, croix=True):
    """Graphique P = f(m) : quadrillage clair, axes, graduations, points de mesure."""
    for i in range(0, int(m_max * 10) + 1):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(F(i, 10)))},{f2(gy(0))}) -- ({f2(gx(F(i, 10)))},{f2(gy(p_max))});")
    for p in range(0, p_max + 1):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(0))},{f2(gy(p))}) -- ({f2(gx(m_max))},{f2(gy(p))});")
    fleche(t, gx(0), gy(0), gx(m_max) + 0.4, gy(0), coul="otInk", epais=0.9)
    fleche(t, gx(0), gy(0), gx(0), gy(p_max) + 0.35, coul="otInk", epais=0.9)
    for i in range(0, int(m_max * 10) + 1, 2):
        etiq(t, gx(F(i, 10)), gy(0) - 0.06, f"${dec(F(i, 10), 1)}$", ancre="north", coul=GRIS, police=PETIT)
    for p in range(0, p_max + 1, 2):
        etiq(t, gx(0) - 0.08, gy(p), f"${p}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, gx(m_max) + 0.42, gy(0) + 0.06, r"$m$ (kg)", ancre="south west", coul=GRIS, police=PETIT)
    etiq(t, gx(0) + 0.1, gy(p_max) + 0.35, r"$P$ (N)", ancre="north west", coul=GRIS, police=PETIT)
    if croix:
        for m, p in zip(EX2_M, EX2_P):
            x, y = gx(m), gy(p)
            t.append(rf"\draw[otNavy, line width=1.1pt] ({f2(x - 0.08)},{f2(y - 0.08)}) -- ({f2(x + 0.08)},{f2(y + 0.08)}) ({f2(x - 0.08)},{f2(y + 0.08)}) -- ({f2(x + 0.08)},{f2(y - 0.08)});")


def droite(t, m_fin, coul=VERT, extra=""):
    t.append(rf"\draw[{coul}, line width=1.3pt{extra}] ({f2(gx(0))},{f2(gy(0))}) -- ({f2(gx(m_fin))},{f2(gy(EX2_G * m_fin))});")


def ex2_corrige(qn):
    t = debut()
    if qn == 1:
        graphe(t)
        droite(t, F("0.9"))
        legende(t, 0.3, -0.25, [("otNavy", r"$\times$ : les cinq pots A à E"),
                                (VERT, r"les points sont alignés sur une droite")], police=TXT)
    elif qn == 2:
        x0, larg, pas, k = 1.4, 0.55, 1.2, 0.3          # barres des quotients P ÷ m, 0,3 cm par N/kg
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0 - 0.3)},0) -- ({f2(x0 + 5 * pas - 0.2)},0);")
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0 - 0.3)},0) -- ({f2(x0 - 0.3)},{f2(11 * k)});")
        for v in range(0, 11, 2):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 - 0.38)},{f2(v * k)}) -- ({f2(x0 - 0.3)},{f2(v * k)});")
            etiq(t, x0 - 0.42, v * k, f"${v}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, x0 - 0.42, 11 * k + 0.05, r"N/kg", ancre="south east", coul=GRIS, police=PETIT)
        for i, (nom, q) in enumerate(zip("ABCDE", EX2_QUOTIENTS)):
            xc = x0 + i * pas + larg / 2
            t.append(rf"\draw[otInk, line width=0.7pt, fill=fPot] ({f2(xc - larg / 2)},0) rectangle ({f2(xc + larg / 2)},{f2(k * float(q))});")
            etiq(t, xc, -0.06, nom, ancre="north", police=PETIT)
            etiq(t, xc, k * float(q) + 0.06, f"${dec(q, 1)}$", ancre="south", police=PETIT)
        t.append(rf"\draw[{VERT}, line width=1pt, dash pattern=on 4pt off 2pt] ({f2(x0 - 0.3)},{f2(k * float(G_TERRE))}) -- ({f2(x0 + 5 * pas - 0.2)},{f2(k * float(G_TERRE))});")
        etiq(t, x0 + 5 * pas - 0.1, k * float(G_TERRE), rf"${dec(G_TERRE, 1)}$", ancre="west", coul=VERT, police=AFF)
        legende(t, 0.3, -0.5, [("otInk", r"quotient $P \div m$ de chaque pot"),
                               (VERT, rf"presque le même : environ ${dec(G_TERRE, 1)}$ N/kg")], police=TXT)
    elif qn == 3:
        graphe(t)
        droite(t, F("0.9"))
        m3, p3 = EX2_M[2], EX2_P[2]
        t.append(rf"\draw[otOrange, line width=1.2pt] ({f2(gx(0))},{f2(gy(0))}) -- ({f2(gx(m3))},{f2(gy(0))}) -- ({f2(gx(m3))},{f2(gy(p3))});")
        cote(t, gx(0), gx(m3), gy(0) - 0.6, rf"${dec(m3, 2)}$ kg", coul=ORANGE, police=PETIT, dessous=True)
        etiq(t, gx(m3) + 0.1, (gy(0) + gy(p3)) / 2, rf"${dec(p3, 1)}$ N", ancre="west", coul=ORANGE_TXT, police=PETIT)
        legende(t, 0.3, -0.75, [(VERT, rf"$g = \dfrac{{{dec(p3, 1)}}}{{{dec(m3, 2)}}} = {dec(EX2_G, 1)}$ N/kg")], police=TXT)
    else:
        graphe(t)
        droite(t, F("1.2"))
        t.append(rf"\draw[cPoids, line width=1.2pt, dash pattern=on 4pt off 2pt] ({f2(gx(0))},{f2(gy(EX2_MAX))}) -- ({f2(gx(F('1.2')))},{f2(gy(EX2_MAX))});")
        x, y = gx(EX2_M_GROS), gy(EX2_P_GROS)
        t.append(rf"\draw[otOrange, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(x)},{f2(gy(0))}) -- ({f2(x)},{f2(y)});")
        point(t, x, y, coul="otOrange")
        legende(t, 0.3, -0.45, [("cPoids", rf"en rouge : la limite du dynamomètre, ${EX2_MAX}$ N"),
                                ("otInk", rf"$P = {dec(EX2_M_GROS, 2)} \times {dec(G_TERRE, 1)} \approx {dec(EX2_P_GROS, 1)}$ N"),
                                (VERT, rf"${dec(EX2_P_GROS, 1)}$ N $> {EX2_MAX}$ N : hors de la graduation")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : les boules de pétanque
# ---------------------------------------------------------------------------
def boule(t, x, y, r, nom=None):
    t.append(rf"\draw[otInk!80, line width=0.9pt, fill=fBoule] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    for dy in (0.32, -0.32):
        t.append(rf"\draw[otInk!55, line width=0.6pt] ({f2(x - r * math.sqrt(1 - dy * dy))},{f2(y + r * dy)}) arc (180:360:{f2(r * math.sqrt(1 - dy * dy))} and {f2(r * 0.18)});")
    if nom:
        etiq(t, x, y, nom, police=AFF)


def ex3_enonce():
    t = debut()
    k = float(EX3_DESSIN)
    r = k * float(EX3_DIAMETRE_CM) / 2
    xa = 0.55 + r
    xb = xa + k * EX3_D_CM
    y = 0.5 + r
    t.append(r"\draw[cSol, line width=1.2pt] (0.2,0.5) -- (8.6,0.5);")
    t.append(r"\fill[cSol!15] (0.2,0.2) rectangle (8.6,0.5);")
    for x, nom in ((xa, "A"), (xb, "B")):
        boule(t, x, y, r)
        point(t, x, y)
        etiq(t, x, y - 0.12, nom, ancre="north", police=AFF)
    cote(t, xa, xb, y + r + 0.35, rf"${EX3_D_CM}$ cm entre les centres", police=TXT)
    etiq(t, xa, 0.12, rf"${dec(EX3_M, 3)}$ kg", ancre="north", police=PETIT)
    etiq(t, xb, 0.12, rf"${dec(EX3_M, 3)}$ kg", ancre="north", police=PETIT)
    return fin(t)


def puissance(e):
    return f"$10^{{{e}}}$"


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        bas = chaine(t, 2.9, 3.0, 5.0, [(rf"${dec(G_GRAV * 10 ** 11, 2)} \times 10^{{-11}} \times {dec(EX3_M, 3)} \times {dec(EX3_M, 3)}$", NAVY),
                                        (rf"$\div\, d^2 = {dec(EX3_D, 2)}^2$", ORANGE),
                                        (rf"$F \approx {sci(EX3_F)}$ N", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", r"$F = \dfrac{G \times m_A \times m_B}{d^2}$"),
                                     ("otInk", rf"$d = {EX3_D_CM}$ cm $= {dec(EX3_D, 2)}$ m"),
                                     ("otInk", rf"$m_A = m_B = {dec(EX3_M, 3)}$ kg")], police=TXT)
    elif qn == 2:
        k, x0, e0, e1 = float(EX3_DECADE_CM), 0.6, -10, 2
        y = 1.3

        def xe(v):
            return x0 + k * (math.log10(float(v)) - e0)

        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y)}) -- ({f2(x0 + k * (e1 - e0))},{f2(y)});")
        for e in range(e0, e1 + 1):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 + k * (e - e0))},{f2(y - (0.1 if e % 2 == 0 else 0.06))}) -- ({f2(x0 + k * (e - e0))},{f2(y + (0.1 if e % 2 == 0 else 0.06))});")
            if e % 2 == 0:
                etiq(t, x0 + k * (e - e0), y - 0.16, puissance(e), ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 + k * (e1 - e0) + 0.12, y, r"N", ancre="west", coul=GRIS, police=PETIT)
        xf, xp = xe(EX3_F), xe(EX3_P)
        t.append(rf"\fill[cForceA] ({f2(xf)},{f2(y)}) circle (0.08);")
        t.append(rf"\fill[cPoids] ({f2(xp)},{f2(y)}) circle (0.08);")
        etiq(t, xf, y + 0.2, rf"$F \approx {sci(EX3_F)}$ N", ancre="south", coul="cForceA", police=PETIT)
        etiq(t, xp, y + 0.2, rf"$P = {dec(EX3_P, 2)}$ N", ancre="south", coul="cPoids", police=PETIT)
        t.append(rf"\draw[otInk!60, line width=0.8pt, -{{Stealth[length=2.2mm]}}] ({f2(xf + 0.1)},{f2(y + 0.75)}) to[bend left=18] ({f2(xp - 0.1)},{f2(y + 0.75)});")
        etiq(t, (xf + xp) / 2, y + 1.4, rf"$\times\ {sci(EX3_RAPPORT)}$", ancre="south", police=AFF)
        legende(t, 0.3, 0.3, [("otInk", r"une graduation : une puissance de $10$"),
                              (VERT, r"le poids est environ deux milliards"), (VERT, r"de fois plus grand que l’attraction")], police=TXT)
    elif qn == 3:
        cx, cy, R = 2.3, 0.2, 2.1
        t.append(rf"\draw[otInk!70, line width=1pt, fill=fTerre] ({f2(cx)},{f2(cy)}) circle ({f2(R)});")
        point(t, cx, cy, r"O", ancre="east")
        r = 0.22
        bx, by = cx, cy + R + r
        boule(t, bx, by, r)
        force(t, bx, by, bx, by - 1.1, "cPoids")
        point(t, bx, by)
        etiq(t, bx + 0.16, by - 0.75, r"$\vec{F}$", ancre="west", coul="cPoids", police=AFF)
        t.append(rf"\draw[otInk!60, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx)},{f2(by - 1.15)});")
        etiq(t, cx - 0.12, cy + 0.85, r"$R_T$", ancre="east", coul=GRIS, police=AFF)
        etiq(t, cx - R + 0.45, cy - 0.85, r"Terre", ancre="west", police=AFF)
        legende(t, 4.75, 3.05, [("otInk", r"$d = R_T = 6{,}37 \times 10^{6}$ m"),
                                ("otInk", rf"$F \approx {dec(EX3_F_TERRE, 2)}$ N"),
                                (VERT, rf"$P = {dec(EX3_P, 2)}$ N"),
                                (VERT, r"$F$ et $P$ : presque égales")], police=TXT)
        etiq(t, 4.75, 0.55, r"tailles non respectées", ancre="west", coul=GRIS, police=PETIT)
    else:
        L, kd, r = 1.4, 0.32, 0.13                      # flèches : 1,4 cm pour F ; boules : 0,32 cm par cm réel
        for y, d_cm, lg, texte in ((2.6, EX3_D_CM, L, rf"$d = {EX3_D_CM}$ cm : $F \approx {sci(EX3_F)}$ N"),
                                   (0.8, 2 * EX3_D_CM, L / 4, rf"$d = {2 * EX3_D_CM}$ cm : $F \div 4 \approx {sci(EX3_F2)}$ N")):
            xa = 1.0
            xb = xa + kd * d_cm
            for x in (xa, xb):
                t.append(rf"\draw[otInk!80, line width=0.8pt, fill=fBoule] ({f2(x)},{f2(y)}) circle ({f2(r)});")
            force(t, xa, y, xa + lg, y, "cForceA")
            force(t, xb, y, xb - lg, y, "cForceB")
            etiq(t, xa - r - 0.08, y, r"A", ancre="east", police=AFF)
            etiq(t, xb + r + 0.08, y, r"B", ancre="west", police=AFF)
            etiq(t, xa - r, y - 0.4, texte, ancre="north west", police=TXT)
        etiq(t, 1.0 + L / 2, 2.85, r"$\vec{F}_{B/A}$", ancre="south", coul="cForceA", police=AFF)
        etiq(t, 1.0 + kd * EX3_D_CM - L / 2, 2.85, r"$\vec{F}_{A/B}$", ancre="south", coul="cForceB", police=AFF)
        legende(t, 0.3, -0.35, [("otInk", r"flèches à la même échelle"),
                                (VERT, r"distance $\times\ 2$ : force $\div\ 4$")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la sonde Huygens sur Titan
# ---------------------------------------------------------------------------
def saturne(t, cx, cy, r):
    """Saturne et ses anneaux : moitié arrière de l'anneau, planète, puis moitié avant."""
    rx1, ry1, rx2, ry2 = 1.9 * r, 0.48 * r, 1.35 * r, 0.32 * r
    for haut in (True, False):
        y_a, y_b = (cy - 0.02, cy + ry1 + 0.05) if haut else (cy - ry1 - 0.05, cy)      # la moitié arrière déborde un peu : pas de liseré
        t.append(r"\begin{scope}")
        t.append(rf"\clip ({f2(cx - rx1 - 0.05)},{f2(y_a)}) rectangle ({f2(cx + rx1 + 0.05)},{f2(y_b)});")
        t.append(rf"\fill[cAnneau, even odd rule] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx1)} and {f2(ry1)}) ({f2(cx)},{f2(cy)}) ellipse ({f2(rx2)} and {f2(ry2)});")
        t.append(r"\end{scope}")
        if haut:
            t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cSaturne] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")


def sonde(t, x, y, s=1.0):
    """Sonde posée : bouclier en tronc de cône (base en y), dôme au-dessus ; renvoie son centre de gravité."""
    t.append(rf"\draw[otInk, line width=0.8pt, fill=fSonde] ({f2(x - 0.5 * s)},{f2(y)}) -- ({f2(x + 0.5 * s)},{f2(y)}) -- ({f2(x + 0.28 * s)},{f2(y + 0.3 * s)}) -- ({f2(x - 0.28 * s)},{f2(y + 0.3 * s)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=fSonde] ({f2(x - 0.28 * s)},{f2(y + 0.3 * s)}) arc (180:0:{f2(0.28 * s)} and {f2(0.2 * s)});")
    return x, y + 0.22 * s


EX4_SATURNE = (1.95, 2.3)
EX4_ORBITE = (4.8, 4.8 * 0.48 / 1.9)     # demi-axes : même aplatissement que les anneaux (0,48 / 1,9)


def ex4_enonce():
    t = debut()
    sx, sy = EX4_SATURNE
    saturne(t, sx, sy, 0.95)
    etiq(t, sx, 1.1, r"Saturne", ancre="north", police=AFF)
    a, b = EX4_ORBITE                      # orbite de Titan : dans le plan des anneaux, donc aplatie comme eux
    t.append(rf"\draw[otInk!50, line width=0.8pt, dash pattern=on 4pt off 2pt] ({f2(sx + a * math.cos(math.radians(-32)))},{f2(sy + b * math.sin(math.radians(-32)))}) arc (-32:32:{f2(a)} and {f2(b)});")
    xt, yt, rt = sx + a, sy, 0.34
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=fTitan] ({f2(xt)},{f2(yt)}) circle ({f2(rt)});")
    etiq(t, xt + rt + 0.1, yt, r"Titan", ancre="west", police=AFF)
    etiq(t, sx + a * math.cos(math.radians(-32)), sy + b * math.sin(math.radians(-32)) - 0.1, r"orbite de Titan", ancre="north", coul=GRIS, police=PETIT)
    # la sonde sous son parachute, au-dessus de Titan
    px, py = 6.0, 3.75
    t.append(rf"\draw[otOrange, line width=0.8pt, fill=otOrange!25] ({f2(px - 0.42)},{f2(py + 0.45)}) arc (180:0:0.42 and 0.3) -- cycle;")
    for dx in (-0.42, 0.0, 0.42):
        t.append(rf"\draw[otInk!60, line width=0.5pt] ({f2(px + dx)},{f2(py + 0.45)}) -- ({f2(px)},{f2(py + 0.05)});")
    sonde(t, px, py - 0.25, 0.5)
    etiq(t, px + 0.55, py + 0.2, r"sonde Huygens", ancre="west", police=PETIT)
    fleche(t, px, py - 0.4, px + 0.42, py - 1.0, coul=GRIS, epais=0.9)
    etiq(t, 0.2, 0.2, r"tailles et distances non respectées", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_corrige(qn):
    t = debut()
    if qn in (1, 2):
        ysol = 0.5 if qn == 1 else 3.6                # sol sous les sondes (la flèche du poids le traverse en Q2)
        for x0, nom, sol in ((0.3, r"sur Terre", "cTerre!45!cSol"), (4.6, r"sur Titan", "cTitan")):
            t.append(rf"\draw[{sol}, line width=1.4pt] ({f2(x0)},{f2(ysol)}) -- ({f2(x0 + 3.9)},{f2(ysol)});")
            if qn == 1:
                etiq(t, x0 + 1.95, ysol - 0.1, nom, ancre="north", police=AFF)
            else:
                etiq(t, x0 + 0.05, ysol + 1.0, nom, ancre="south west", police=AFF)
        if qn == 1:
            for xs in (2.25, 6.55):
                gx_, gy_ = sonde(t, xs, ysol + 0.02, 1.6)
                etiq(t, xs, 1.55, rf"$m = {EX4_M}$ kg", ancre="south", coul=NAVY, police=AFF)
            legende(t, 0.3, -0.25, [(VERT, r"même quantité de matière : même masse")], police=TXT)
        else:
            for xs, p, nom in ((1.6, EX4_P_TERRE, rf"$P \approx {dec(F(round(EX4_P_TERRE / 10) * 10), 0)}$ N"), (5.9, EX4_P_TITAN, rf"$P \approx {dec(EX4_P_TITAN, 0)}$ N")):
                gx_, gy_ = sonde(t, xs, ysol + 0.02, 2.0)
                L = float(p / EX4_ECHELLE)
                force(t, gx_, gy_, gx_, gy_ - L, "cPoids")
                point(t, gx_, gy_)
                etiq(t, gx_ - 0.08, gy_ - 0.04, r"G", ancre="north east", police=AFF)
                etiq(t, gx_ + (0.2 if L > 1 else 1.1), gy_ - L / 2 - (0.4 if L > 1 else 0.0), nom, ancre="west", coul="cPoids", police=PETIT)
            echelle(t, 4.6, 1.3, rf"$1$ cm pour ${dec(EX4_ECHELLE, 0)}$ N")
            legende(t, 0.3, -0.25, [("otInk", rf"$\dfrac{{{dec(G_TERRE, 1)}}}{{{dec(G_TITAN, 2)}}} \approx {dec(EX4_RAPPORT, 1)}$"),
                                    (VERT, rf"sur Titan, le poids est environ ${dec(EX4_RAPPORT, 1)}$ fois plus petit")], police=TXT)
    elif qn == 3:
        cx, cy, R = 1.6, 1.4, 1.2
        t.append(rf"\draw[otInk!70, line width=1pt, fill=fTitan] ({f2(cx)},{f2(cy)}) circle ({f2(R)});")
        point(t, cx, cy)
        etiq(t, cx - 0.1, cy - 0.05, r"O", ancre="north east", police=AFF)
        c_ = 0.24
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fSonde] ({f2(cx - c_ / 2)},{f2(cy + R)}) rectangle ({f2(cx + c_ / 2)},{f2(cy + R + c_)});")
        force(t, cx, cy + R + c_ / 2, cx, cy + R + c_ / 2 - 0.85, "cPoids")
        t.append(rf"\draw[otInk!60, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx)},{f2(cy + R + c_ / 2 - 0.9)});")
        etiq(t, cx + 0.1, cy + 0.2, r"$R$", ancre="west", coul=GRIS, police=AFF)
        etiq(t, cx + c_ / 2 + 0.1, cy + R + c_ / 2, r"$1$ kg", ancre="west", police=PETIT)
        etiq(t, cx, cy - R - 0.1, r"Titan", ancre="north", police=AFF)
        legende(t, 3.4, 3.05, [("otInk", rf"$m = 1$ kg et $R = {dec(R_TITAN_KM, 0)}$ km"),
                               ("otInk", rf"$R = {dec(F(R_TITAN_KM, 1000), 3)} \times 10^{{6}}$ m"),
                               ("otInk", r"$F = \dfrac{G \times M \times m}{R^2}$"),
                               ("cPoids", rf"$F \approx {dec(EX4_G_CALC, 2)}$ N sur $1$ kg"),
                               (VERT, rf"$g_{{\text{{Titan}}}} \approx {dec(EX4_G_CALC, 2)}$ N/kg")], police=TXT)
    else:
        saturne(t, 1.7, 1.7, 0.9)
        xt, yt, rt = 7.3, 1.7, 0.3
        t.append(rf"\draw[otInk!70, line width=0.8pt, fill=fTitan] ({f2(xt)},{f2(yt)}) circle ({f2(rt)});")
        t.append(rf"\draw[otInk!50, line width=0.7pt, dash pattern=on 3pt off 2pt] (1.7,1.7) -- ({f2(xt)},{f2(yt)});")
        L = 2.0
        force(t, xt, yt, xt - L, yt, "cForceA")
        force(t, 1.7, 1.7, 1.7 + L, 1.7, "cForceB")
        point(t, xt, yt)
        point(t, 1.7, 1.7)
        etiq(t, xt - L / 2 - 0.35, yt + 0.3, r"$\vec{F}_{\text{Saturne/Titan}}$", ancre="south", coul="cForceA", police=AFF)
        etiq(t, 1.7 + L + 0.9, yt - 0.25, r"$\vec{F}_{\text{Titan/Saturne}}$", ancre="north", coul="cForceB", police=AFF)
        etiq(t, 1.7, 0.6, r"Saturne", ancre="north", police=AFF)
        etiq(t, xt, yt - rt - 0.1, r"Titan", ancre="north", police=AFF)
        legende(t, 0.3, -0.25, [("otInk", rf"même valeur : $F \approx {sci(EX4_F_ST)}$ N"),
                                (VERT, r"même direction, sens opposés")], police=TXT)
        etiq(t, 8.6, 3.05, r"sans échelle", ancre="east", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Poids et masse};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La citrouille géante", r"Les pots de confiture", r"Les boules de pétanque", r"Type brevet : la sonde Huygens sur Titan"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    citrouille(t, 7.3, 4.55, 0.62, 0.43)
    force(t, 7.3, 4.55, 7.3, 3.35, "cPoids")
    t.append(r"\fill[otInk] (7.3,4.55) circle (0.05);")
    return fin(t)


FIGURES = {
    "citrouille-geante-sur-la-balance": ex1_enonce(),
    "masse-et-poids-deux-grandeurs": ex1_corrige(1),
    "poids-de-la-citrouille-6-000-n": ex1_corrige(2),
    "poids-represente-depuis-le-centre-de-gravite": ex1_corrige(3),
    "masse-de-la-deuxieme-citrouille-400-kg": ex1_corrige(4),
    "pot-de-confiture-au-dynamometre-et-sur-la-balance": ex2_enonce(),
    "graphique-du-poids-en-fonction-de-la-masse": ex2_corrige(1),
    "quotients-p-sur-m-des-cinq-pots": ex2_corrige(2),
    "coefficient-de-proportionnalite-9-8-n-kg": ex2_corrige(3),
    "pot-de-1-10-kg-hors-de-la-graduation": ex2_corrige(4),
    "deux-boules-de-petanque-a-10-cm": ex3_enonce(),
    "attraction-entre-les-deux-boules": ex3_corrige(1),
    "poids-deux-milliards-de-fois-plus-grand": ex3_corrige(2),
    "la-terre-attire-la-boule": ex3_corrige(3),
    "distance-doublee-force-divisee-par-4": ex3_corrige(4),
    "saturne-titan-et-la-sonde-huygens": ex4_enonce(),
    "meme-masse-sur-terre-et-sur-titan": ex4_corrige(1),
    "poids-de-la-sonde-sur-terre-et-sur-titan": ex4_corrige(2),
    "intensite-de-la-pesanteur-sur-titan": ex4_corrige(3),
    "interaction-entre-saturne-et-titan": ex4_corrige(4),
    "carte-exercices-poids-et-masse": carte(),
}
