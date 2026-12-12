# -*- coding: utf-8 -*-
"""Figures de la page « Énergie cinétique : exercices corrigés (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/energie-cinetique-3e --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : barres d'énergie à
l'échelle (vitesse doublée, énergie multipliée par 4 ; énergie mécanique
conservée), courbe Ec = f(v) passant par les points calculés, distances
d'arrêt à l'échelle, points du tableau de freinage, bilan d'énergie du skieur.

La page a 4 exercices : ex1_* (le tir au hockey sur glace), ex2_* (la noix
lâchée par la corneille), ex3_* (le train et le passage à niveau) et ex4_*
(type brevet : le record de ski de vitesse).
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
\definecolor{cGlace}{HTML}{DCEFF8}
\definecolor{cCrosse}{HTML}{8B5A2B}
\definecolor{cBut}{HTML}{C8324B}
\definecolor{cEc}{HTML}{E07B1F}
\definecolor{cEp}{HTML}{2F7FC8}
\definecolor{cTh}{HTML}{C8324B}
\definecolor{cNoix}{HTML}{9A6B3A}
\definecolor{cRoute}{HTML}{6E6E6E}
\definecolor{cTrain}{HTML}{2F6DB0}
\definecolor{cTracteur}{HTML}{3C8D2F}
\definecolor{cRail}{HTML}{5A5A5A}
\definecolor{cNeige}{HTML}{EAF2F8}
\definecolor{cSkieur}{HTML}{C8324B}
\colorlet{fEc}{cEc!35}
\colorlet{fEp}{cEp!30}
\colorlet{fTh}{cTh!25}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G_TERRE = F("9.8")                 # intensité de la pesanteur, en N/kg
KMH = F("3.6")                     # 1 m/s = 3,6 km/h
EX1_M_G = 160                      # masse du palet, en g
EX1_V_KMH = 108                    # vitesse du palet après le tir, en km/h
EX1_V_PASSE = 15                   # vitesse du palet lors d'une passe, en m/s
EX1_EC_VISEE = 50                  # énergie cinétique visée à la question 4, en J
EX2_M_G = 10                       # masse de la noix, en g
EX2_H = 10                         # hauteur à laquelle la corneille lâche la noix, en m
EX2_H_MI = 5                       # mi-hauteur, en m
EX2_V_VISEE = 28                   # vitesse visée au sol à la question 4, en m/s
EX3_M_T = 150                      # masse du train, en tonnes
EX3_V_KMH = 108                    # vitesse du train, en km/h
EX3_TR = 1                         # temps de réaction du conducteur, en s
EX3_OBSTACLE = 500                 # distance entre le train et le passage à niveau, en m
EX3_M_VOITURE = 1500               # masse de la voiture de comparaison, en kg
EX3_TABLE = [(36, 100), (54, 225), (72, 400), (90, 625), (108, 900)]   # vitesse (km/h), distance de freinage (m)
EX4_V_KMH = F("255.5")             # record du monde de ski de vitesse (Vars, 22 mars 2023), en km/h
EX4_M = 100                        # masse du skieur et de son équipement, en kg
EX4_H = 400                        # hauteur descendue entre le départ et la zone de mesure, en m


def racine(x):
    """Racine carrée exacte d'un carré parfait (entier)."""
    r = math.isqrt(int(x))
    assert F(r * r) == x, x
    return r


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# Grandeurs calculées, comme dans la page
EX1_M = F(EX1_M_G, 1000)                               # 0,160 kg
EX1_V = EX1_V_KMH / KMH                                # 30 m/s
EX1_EC = F(1, 2) * EX1_M * EX1_V ** 2                  # 72 J
EX1_EC_PASSE = F(1, 2) * EX1_M * EX1_V_PASSE ** 2      # 18 J
EX1_V2_VISEE = 2 * EX1_EC_VISEE / EX1_M                # 625
EX1_V_VISEE = racine(EX1_V2_VISEE)                     # 25 m/s
EX1_V_VISEE_KMH = EX1_V_VISEE * KMH                    # 90 km/h
EX2_M = F(EX2_M_G, 1000)                               # 0,010 kg
EX2_EP0 = EX2_M * G_TERRE * EX2_H                      # 0,98 J
EX2_EP_MI = EX2_M * G_TERRE * EX2_H_MI                 # 0,49 J
EX2_EC_MI = EX2_EP0 - EX2_EP_MI                        # 0,49 J
EX2_V2_SOL = 2 * EX2_EP0 / EX2_M                       # 196
EX2_V_SOL = racine(EX2_V2_SOL)                         # 14 m/s
EX2_V_SOL_KMH = EX2_V_SOL * KMH                        # 50,4 km/h
EX2_EC_VISEE = F(1, 2) * EX2_M * EX2_V_VISEE ** 2      # 3,92 J
EX2_H_VISEE = EX2_EC_VISEE / (EX2_M * G_TERRE)         # 40 m
EX3_M = EX3_M_T * 1000                                 # 150 000 kg
EX3_V = EX3_V_KMH / KMH                                # 30 m/s
EX3_EC = F(1, 2) * EX3_M * EX3_V ** 2                  # 67 500 000 J
EX3_EC_VOITURE = F(1, 2) * EX3_M_VOITURE * EX3_V ** 2  # 675 000 J
EX3_RAPPORT = EX3_EC / EX3_EC_VOITURE                  # 100
EX3_DR = EX3_V * EX3_TR                                # 30 m
EX3_DF = dict(EX3_TABLE)[EX3_V_KMH]                    # 900 m
EX3_DA = EX3_DR + EX3_DF                               # 930 m
EX4_V = EX4_V_KMH / KMH                                # 70,97… m/s
EX4_V_ARR = arrondi(EX4_V, 1)                          # 71,0 m/s
EX4_EC = F(1, 2) * EX4_M * EX4_V_ARR ** 2              # 252 050 J
EX4_EC_ARR = arrondi(EX4_EC, -3)                       # 252 000 J
EX4_EP = EX4_M * G_TERRE * EX4_H                       # 392 000 J
EX4_PERTE = EX4_EP - EX4_EC_ARR                        # 140 000 J

# Échelles des dessins (relues par verifier.py)
EX1_BARRE = F(9, 200)              # barres : 0,045 cm par joule
EX1_GX, EX1_GY = F(9, 50), F(1, 25)  # graphique Ec = f(v) : 0,18 cm par m/s, 0,04 cm par joule
EX1_X0, EX1_Y0 = F(1), F(1, 2)
EX2_BARRE = F(3)                   # barres : 3 cm par joule
EX2_HAUT = F(1, 10)                # hauteurs : 0,1 cm par mètre
EX3_DIST = F(9, 1000)              # distances : 0,9 cm pour 100 m
EX3_GX, EX3_GY = F(1, 20), F(1, 250)  # graphique d_F = f(v) : 0,05 cm par km/h, 0,4 cm pour 100 m
EX3_X0, EX3_Y0 = F(1), F(1, 2)
EX4_BARRE = F(1, 50000)            # bilan : 0,02 cm pour 1 000 J
EX3_ECH_Q2 = F(2, 25)              # question 2 : 0,08 cm par mètre, pour le train et la distance
EX3_LONGUEUR = 60                  # longueur du train dessiné, en m


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 9{,}8 ; 67\\,500\\,000."""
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


def cote(t, x1, x2, y, texte, coul=GRIS, police=TXT, dessous=False):
    """Ligne de cote horizontale de x1 à x2, petits traits aux bouts, texte au-dessus (ou au-dessous)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    if dessous:
        etiq(t, (x1 + x2) / 2, y - 0.14, texte, ancre="north", police=police)
    else:
        etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", police=police)


def cote_v(t, x, y1, y2, texte, coul=GRIS, police=TXT, gauche=False):
    """Ligne de cote verticale de y1 à y2, texte à droite (ou à gauche)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x - 0.1)},{f2(y1)}) -- ({f2(x + 0.1)},{f2(y1)}) ({f2(x)},{f2(y1)}) -- ({f2(x)},{f2(y2)}) ({f2(x - 0.1)},{f2(y2)}) -- ({f2(x + 0.1)},{f2(y2)});")
    etiq(t, x - 0.14 if gauche else x + 0.14, (y1 + y2) / 2, texte, ancre="east" if gauche else "west", police=police)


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


def barre(t, x, y0, larg, haut, fond, coul="otInk"):
    t.append(rf"\draw[{coul}, line width=0.7pt, fill={fond}] ({f2(x - larg / 2)},{f2(y0)}) rectangle ({f2(x + larg / 2)},{f2(y0 + haut)});")


# ---------------------------------------------------------------------------
# Exercice 1 : le tir au hockey sur glace
# ---------------------------------------------------------------------------
def palet(t, cx, ybas, rx=0.42, ry=0.12, ep=0.22):
    """Palet posé sur la glace (bas en ybas) : cylindre vu légèrement de dessus."""
    yb, yh = ybas + ry, ybas + ry + ep
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!85] ({f2(cx - rx)},{f2(yb)}) arc (180:360:{f2(rx)} and {f2(ry)}) -- ({f2(cx + rx)},{f2(yh)}) arc (0:180:{f2(rx)} and {f2(ry)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!60] ({f2(cx)},{f2(yh)}) ellipse ({f2(rx)} and {f2(ry)});")
    return cx, (yb + yh) / 2


def ex1_enonce():
    t = debut()
    t.append(r"\fill[cGlace] (0.2,0.2) rectangle (8.6,0.6);")
    t.append(r"\draw[otInk!60, line width=0.9pt] (0.2,0.6) -- (8.6,0.6);")
    t.append(r"\draw[cCrosse, line width=3pt, line cap=round] (0.7,3.0) -- (1.3,0.74);")
    t.append(r"\draw[cCrosse, line width=4pt, line cap=round] (1.3,0.67) -- (1.95,0.67);")
    cx, cy = palet(t, 2.5, 0.6)
    t.append(rf"\draw[otNavy, line width=1.4pt, -{{Stealth[length=3mm,width=2.4mm]}}] (3.05,{f2(cy)}) -- (5.6,{f2(cy)});")
    etiq(t, 4.3, cy + 0.12, rf"$v = {EX1_V_KMH}$ km/h", ancre="south", coul=NAVY, police=AFF)
    etiq(t, 2.5, 0.12, rf"palet de ${EX1_M_G}$ g", ancre="north", police=PETIT)
    t.append(r"\draw[cBut, line width=1.6pt] (7.0,0.6) -- (7.0,1.85) -- (8.3,1.85) -- (8.3,0.6);")
    for k in range(1, 6):
        x = 7.0 + 1.3 * k / 6
        t.append(rf"\draw[otInk!35, line width=0.5pt] ({f2(x)},0.62) -- ({f2(x)},1.83);")
    for y in (0.95, 1.3, 1.6):
        t.append(rf"\draw[otInk!35, line width=0.5pt] (7.02,{f2(y)}) -- (8.28,{f2(y)});")
    etiq(t, 7.65, 1.95, r"but", ancre="south", police=PETIT)
    etiq(t, 0.95, 3.1, r"crosse", ancre="south", police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        bas = chaine(t, 2.3, 2.6, 3.4, [(rf"$v = {EX1_V_KMH}$ km/h", NAVY),
                                        (rf"$\div\ {dec(KMH, 1)}$", ORANGE),
                                        (rf"$v = {dec(EX1_V, 0)}$ m/s", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$1$ m/s $= {dec(KMH, 1)}$ km/h"),
                                     ("otInk", rf"${EX1_V_KMH} \div {dec(KMH, 1)} = {dec(EX1_V, 0)}$")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.6, 2.6, 4.4, [(rf"$m = {dec(EX1_M, 3)}$ kg et $v = {dec(EX1_V, 0)}$ m/s", NAVY),
                                        (r"$E_c = \tfrac{1}{2} \times m \times v^2$", ORANGE),
                                        (rf"$E_c = {dec(EX1_EC, 0)}$ J", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$0{{,}}5 \times {dec(EX1_M, 3)} \times {dec(EX1_V, 0)}^2 = {dec(EX1_EC, 0)}$ J")], police=TXT)
    elif qn == 3:
        k, y0, larg = float(EX1_BARRE), 0.6, 1.3
        t.append(r"\draw[otInk, line width=0.9pt] (0.6,0.6) -- (6.2,0.6);")
        for x, ec, v, nom in ((2.0, EX1_EC_PASSE, EX1_V_PASSE, "passe"), (4.6, EX1_EC, EX1_V, "tir")):
            barre(t, x, y0, larg, k * float(ec), "fEc", coul="cEc")
            etiq(t, x, y0 + k * float(ec) + 0.06, rf"${dec(ec, 0)}$ J", ancre="south", police=AFF)
            etiq(t, x, y0 - 0.08, rf"{nom} : ${dec(v, 0)}$ m/s", ancre="north", police=PETIT)
        for j in (1, 2, 3):
            y = y0 + k * float(EX1_EC_PASSE) * j
            t.append(rf"\draw[otInk!70, line width=0.6pt, dash pattern=on 3pt off 2pt] ({f2(4.6 - larg / 2)},{f2(y)}) -- ({f2(4.6 + larg / 2)},{f2(y)});")
        legende(t, 0.3, -0.25, [("otInk", r"vitesse $\times\ 2$ : énergie cinétique $\times\ 4$"),
                                ("otInk", rf"${dec(EX1_EC, 0)} \div {dec(EX1_EC_PASSE, 0)} = 4$")], police=TXT)
    else:
        kx, ky, x0, y0 = float(EX1_GX), float(EX1_GY), float(EX1_X0), float(EX1_Y0)

        def gx(v):
            return x0 + kx * float(v)

        def gy(e):
            return y0 + ky * float(e)

        for v in range(0, 36, 5):
            t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(v))},{f2(gy(0))}) -- ({f2(gx(v))},{f2(gy(100))});")
        for e in range(0, 101, 10):
            t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(0))},{f2(gy(e))}) -- ({f2(gx(35))},{f2(gy(e))});")
        fleche(t, gx(0), gy(0), gx(35) + 0.4, gy(0), coul="otInk", epais=0.9)
        fleche(t, gx(0), gy(0), gx(0), gy(100) + 0.35, coul="otInk", epais=0.9)
        for v in range(0, 36, 10):
            etiq(t, gx(v), gy(0) - 0.06, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
        for e in range(0, 101, 20):
            etiq(t, gx(0) - 0.08, gy(e), f"${e}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, gx(35) + 0.42, gy(0) + 0.06, r"$v$ (m/s)", ancre="south west", coul=GRIS, police=PETIT)
        etiq(t, gx(0) + 0.1, gy(100) + 0.35, r"$E_c$ (J)", ancre="north west", coul=GRIS, police=PETIT)
        pts = " -- ".join(f"({f2(gx(F(i, 2)))},{f2(gy(F(1, 2) * EX1_M * F(i, 2) ** 2))})" for i in range(0, 71))
        t.append(rf"\draw[cEc, line width=1.3pt] {pts};")
        t.append(rf"\draw[otOrange, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(gx(0))},{f2(gy(EX1_EC_VISEE))}) -- ({f2(gx(EX1_V_VISEE))},{f2(gy(EX1_EC_VISEE))}) -- ({f2(gx(EX1_V_VISEE))},{f2(gy(0))});")
        t.append(rf"\fill[otOrange] ({f2(gx(EX1_V_VISEE))},{f2(gy(EX1_EC_VISEE))}) circle (0.06);")
        etiq(t, gx(EX1_V_VISEE) - 0.1, gy(EX1_EC_VISEE) + 0.12, rf"${EX1_EC_VISEE}$ J", ancre="south east", coul=ORANGE_TXT, police=PETIT)
        legende(t, 0.3, -0.25, [("otInk", rf"$v^2 = \dfrac{{2 \times {EX1_EC_VISEE}}}{{{dec(EX1_M, 3)}}} = {EX1_V2_VISEE}$"),
                                (VERT, rf"$v = \sqrt{{{EX1_V2_VISEE}}} = {EX1_V_VISEE}$ m/s $= {dec(EX1_V_VISEE_KMH, 0)}$ km/h")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la noix lâchée par la corneille
# ---------------------------------------------------------------------------
def corneille(t, x, y):
    """Corneille en vol, vue de profil, bec vers la droite ; (x, y) : centre du corps."""
    t.append(rf"\fill[otInk!90] ({f2(x)},{f2(y)}) ellipse (0.55 and 0.22);")
    t.append(rf"\fill[otInk!90] ({f2(x + 0.55)},{f2(y + 0.1)}) circle (0.17);")
    t.append(rf"\fill[otInk!70!cNoix] ({f2(x + 0.68)},{f2(y + 0.14)}) -- ({f2(x + 0.95)},{f2(y + 0.06)}) -- ({f2(x + 0.68)},{f2(y + 0.02)}) -- cycle;")
    t.append(rf"\fill[otInk!90] ({f2(x - 0.5)},{f2(y + 0.05)}) -- ({f2(x - 0.95)},{f2(y + 0.18)}) -- ({f2(x - 0.95)},{f2(y - 0.12)}) -- cycle;")
    t.append(rf"\fill[otInk!80] ({f2(x - 0.2)},{f2(y + 0.1)}) -- ({f2(x - 0.55)},{f2(y + 0.85)}) -- ({f2(x + 0.25)},{f2(y + 0.12)}) -- cycle;")


def noix(t, x, y, r=0.12):
    t.append(rf"\draw[cNoix!70!black, line width=0.6pt, fill=cNoix] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def route(t, x1=0.2, x2=8.6, y=0.5):
    t.append(rf"\fill[cRoute!30] ({f2(x1)},{f2(y - 0.3)}) rectangle ({f2(x2)},{f2(y)});")
    t.append(rf"\draw[cRoute, line width=1pt] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")


def ex2_enonce():
    t = debut()
    route(t)
    k = 0.3                                     # 0,3 cm par mètre (sans échelle pour l'oiseau)
    xn, yn = 3.2, 0.5 + k * EX2_H
    corneille(t, xn - 0.75, yn + 0.45)
    noix(t, xn, yn)
    t.append(rf"\draw[otInk!50, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(xn)},{f2(yn - 0.14)}) -- ({f2(xn)},0.56);")
    cote_v(t, xn + 1.1, 0.5, yn, rf"$h = {EX2_H}$ m")
    etiq(t, xn - 0.2, yn - 0.05, rf"noix de ${EX2_M_G}$ g", ancre="east", police=PETIT)
    etiq(t, 6.9, 0.12, r"route", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 6.0, 3.95, r"lâchée sans vitesse", ancre="west", police=PETIT)
    fleche(t, 5.9, 3.95, xn + 0.18, yn + 0.06, coul=GRIS, epais=0.8)
    return fin(t)


def colonne(t, x, y0, ep, ec, k, larg=1.0, titre=None):
    """Barre empilée : énergie de position (bleu) en bas, énergie cinétique (orange) au-dessus."""
    if ep > 0:
        barre(t, x, y0, larg, k * float(ep), "fEp", coul="cEp")
        etiq(t, x + larg / 2 + 0.08, y0 + k * float(ep) / 2, rf"$E_p = {dec(ep, 2)}$ J", ancre="west", coul="cEp", police=PETIT)
    if ec > 0:
        barre(t, x, y0 + k * float(ep), larg, k * float(ec), "fEc", coul="cEc")
        etiq(t, x + larg / 2 + 0.08, y0 + k * float(ep) + k * float(ec) / 2, rf"$E_c = {dec(ec, 2)}$ J", ancre="west", coul="cEc", police=PETIT)
    if titre:
        etiq(t, x, y0 - 0.08, titre, ancre="north", police=PETIT)


def ex2_corrige(qn):
    t = debut()
    k = float(EX2_BARRE)
    if qn == 1:
        t.append(r"\draw[otInk, line width=0.9pt] (0.3,0.6) -- (8.1,0.6);")
        barre(t, 1.5, 0.6, 1.0, k * float(EX2_EP0), "fEp", coul="cEp")
        etiq(t, 1.5, 0.6 + k * float(EX2_EP0) + 0.06, rf"$E_p = {dec(EX2_EP0, 2)}$ J", ancre="south", coul="cEp", police=AFF)
        etiq(t, 1.5, 0.52, r"de position", ancre="north", police=PETIT)
        etiq(t, 4.2, 0.66, r"$E_c = 0$ J", ancre="south", coul="cEc", police=AFF)
        etiq(t, 4.2, 0.52, r"cinétique", ancre="north", police=PETIT)
        barre(t, 6.9, 0.6, 1.0, k * float(EX2_EP0), "otInk!15", coul="otInk")
        etiq(t, 6.9, 0.6 + k * float(EX2_EP0) + 0.06, rf"$E_m = {dec(EX2_EP0, 2)}$ J", ancre="south", police=AFF)
        etiq(t, 6.9, 0.52, r"mécanique", ancre="north", police=PETIT)
        legende(t, 0.3, -0.3, [("otInk", rf"$E_p = {dec(EX2_M, 3)} \times {dec(G_TERRE, 1)} \times {EX2_H} = {dec(EX2_EP0, 2)}$ J"),
                               ("otInk", r"lâchée sans vitesse : $E_c = 0$ J")], police=TXT)
    elif qn == 2:
        t.append(r"\draw[otInk, line width=0.9pt] (0.5,0.6) -- (7.4,0.6);")
        colonne(t, 1.5, 0.6, EX2_EP0, 0, k, titre=rf"$h = {EX2_H}$ m")
        colonne(t, 4.9, 0.6, EX2_EP_MI, EX2_EC_MI, k, titre=rf"$h = {EX2_H_MI}$ m")
        y_m = 0.6 + k * float(EX2_EP0)
        t.append(rf"\draw[otInk!60, line width=0.7pt, dash pattern=on 3pt off 2pt] (0.9,{f2(y_m)}) -- (5.5,{f2(y_m)});")
        etiq(t, 3.2, y_m + 0.06, rf"$E_m = {dec(EX2_EP0, 2)}$ J", ancre="south", police=PETIT)
        legende(t, 0.3, -0.3, [("otInk", rf"$E_p = {dec(EX2_M, 3)} \times {dec(G_TERRE, 1)} \times {EX2_H_MI} = {dec(EX2_EP_MI, 2)}$ J"),
                               ("cEc", rf"$E_c = {dec(EX2_EP0, 2)} - {dec(EX2_EP_MI, 2)} = {dec(EX2_EC_MI, 2)}$ J")], police=TXT)
    elif qn == 3:
        bas = chaine(t, 2.4, 2.6, 3.6, [(rf"$E_c = E_m = {dec(EX2_EP0, 2)}$ J", NAVY),
                                        (r"$v^2 = \tfrac{2 \times E_c}{m}$", ORANGE),
                                        (rf"$v^2 = {EX2_V2_SOL}$", NAVY),
                                        (r"racine carrée", ORANGE),
                                        (rf"$v = {EX2_V_SOL}$ m/s", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$\dfrac{{2 \times {dec(EX2_EP0, 2)}}}{{{dec(EX2_M, 3)}}} = {EX2_V2_SOL}$"),
                                     ("otInk", rf"${EX2_V_SOL} \times {dec(KMH, 1)} = {dec(EX2_V_SOL_KMH, 1)}$ km/h")], police=TXT)
    else:
        kh = float(EX2_HAUT)
        route(t, 0.2, 6.1, 0.5)
        for x, h, v in ((1.6, EX2_H, EX2_V_SOL), (4.6, EX2_H_VISEE, EX2_V_VISEE)):
            yn = 0.5 + kh * h
            noix(t, x, yn, r=0.1)
            t.append(rf"\draw[otInk!50, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(x)},{f2(yn - 0.12)}) -- ({f2(x)},0.56);")
            cote_v(t, x + 0.35, 0.5, yn, rf"${dec(h, 0)}$ m")
            etiq(t, x, 0.12, rf"${v}$ m/s au sol", ancre="north", police=PETIT)
        legende(t, 6.4, 4.5, [(VERT, r"hauteur $\times\ 4$"), (VERT, r"vitesse $\times\ 2$")], police=TXT)
        legende(t, 0.3, -0.45, [("otInk", rf"$E_c = 0{{,}}5 \times {dec(EX2_M, 3)} \times {EX2_V_VISEE}^2 = {dec(EX2_EC_VISEE, 2)}$ J"),
                                ("otInk", rf"$h = \dfrac{{{dec(EX2_EC_VISEE, 2)}}}{{{dec(EX2_M, 3)} \times {dec(G_TERRE, 1)}}} = {dec(EX2_H_VISEE, 0)}$ m")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le train et le passage à niveau
# ---------------------------------------------------------------------------
def rails(t, x1, x2, y):
    t.append(rf"\draw[cRail, line width=1.2pt] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")
    for k in range(int((x2 - x1) / 0.3) + 1):
        x = x1 + 0.3 * k
        t.append(rf"\draw[cRail!60, line width=0.8pt] ({f2(x)},{f2(y - 0.08)}) -- ({f2(x)},{f2(y - 0.01)});")


def train(t, xa, y, L=3.0):
    """Train vu de profil, de longueur L, l'avant (nez incliné) en xa, roues sur la ligne y."""
    t.append(rf"\draw[otInk, line width=0.8pt, fill=cTrain!75, rounded corners=2pt] ({f2(xa - L)},{f2(y + 0.12)}) -- ({f2(xa - 0.35)},{f2(y + 0.12)}) -- ({f2(xa)},{f2(y + 0.45)}) -- ({f2(xa - 0.4)},{f2(y + 0.95)}) -- ({f2(xa - L)},{f2(y + 0.95)}) -- cycle;")
    for k in range(int((L - 0.85) / 0.55) + 1):
        x = xa - L + 0.2 + 0.55 * k
        t.append(rf"\fill[white] ({f2(x)},{f2(y + 0.55)}) rectangle ({f2(x + 0.38)},{f2(y + 0.82)});")
    t.append(rf"\fill[white] ({f2(xa - 0.62)},{f2(y + 0.55)}) -- ({f2(xa - 0.28)},{f2(y + 0.55)}) -- ({f2(xa - 0.45)},{f2(y + 0.82)}) -- ({f2(xa - 0.62)},{f2(y + 0.82)}) -- cycle;")
    for x in (xa - L + 0.4, xa - L + 0.8, xa - 0.95, xa - 0.55):
        t.append(rf"\draw[otInk, line width=0.6pt, fill=otInk!60] ({f2(x)},{f2(y + 0.11)}) circle (0.11);")


def tracteur(t, x, y):
    """Petit tracteur vu de profil, roues sur la ligne y."""
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cTracteur!80] ({f2(x - 0.45)},{f2(y + 0.25)}) rectangle ({f2(x + 0.35)},{f2(y + 0.55)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cTracteur!40] ({f2(x - 0.45)},{f2(y + 0.55)}) rectangle ({f2(x - 0.05)},{f2(y + 0.95)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!70] ({f2(x - 0.3)},{f2(y + 0.25)}) circle (0.25);")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!70] ({f2(x + 0.25)},{f2(y + 0.13)}) circle (0.13);")


def ex3_enonce():
    t = debut()
    rails(t, 0.2, 8.6, 0.6)
    train(t, 3.4, 0.6)
    t.append(rf"\draw[otNavy, line width=1.4pt, -{{Stealth[length=3mm,width=2.4mm]}}] (3.6,1.15) -- (4.9,1.15);")
    etiq(t, 4.25, 1.27, rf"${EX3_V_KMH}$ km/h", ancre="south", coul=NAVY, police=AFF)
    # passage à niveau : la route traverse la voie ; barrières ouvertes ; tracteur arrêté sur la voie
    t.append(r"\fill[cRoute!25] (7.1,0.25) rectangle (8.1,0.95);")
    tracteur(t, 7.6, 0.6)
    for xb in (6.85, 8.35):
        t.append(rf"\draw[otInk, line width=1pt] ({f2(xb)},0.6) -- ({f2(xb)},1.5);")
        t.append(rf"\draw[cBut, line width=2pt] ({f2(xb)},1.5) -- ({f2(xb)},2.4);")
    etiq(t, 7.6, 2.5, r"passage à niveau", ancre="south", police=PETIT)
    cote(t, 3.4, 7.1, 2.15, rf"${EX3_OBSTACLE}$ m", police=TXT)
    etiq(t, 0.2, 0.12, r"sans échelle", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        # 100 carrés pour le train, 1 carré pour la voiture : chaque carré vaut l'énergie cinétique de la voiture
        c = 0.3
        x0, y0 = 0.6, 0.6
        for i in range(10):
            for j in range(10):
                t.append(rf"\draw[otInk!70, line width=0.4pt, fill=fEc] ({f2(x0 + c * i)},{f2(y0 + c * j)}) rectangle ({f2(x0 + c * (i + 1))},{f2(y0 + c * (j + 1))});")
        t.append(rf"\draw[otInk!70, line width=0.4pt, fill=fEc] (5.0,{f2(y0)}) rectangle ({f2(5.0 + c)},{f2(y0 + c)});")
        etiq(t, x0 + 5 * c, y0 - 0.08, r"train", ancre="north", police=AFF)
        etiq(t, 5.0 + c / 2, y0 - 0.08, r"voiture", ancre="north", police=AFF)
        legende(t, 4.8, 3.6, [("otInk", rf"un carré : ${dec(EX3_EC_VOITURE, 0)}$ J"), ("otInk", rf"train : ${int(EX3_RAPPORT)}$ carrés")], police=TXT)
        legende(t, 0.3, -0.35, [("otInk", rf"train : $0{{,}}5 \times {dec(EX3_M, 0)} \times {dec(EX3_V, 0)}^2 = {dec(EX3_EC, 0)}$ J"),
                                ("otInk", rf"voiture : $0{{,}}5 \times {dec(EX3_M_VOITURE, 0)} \times {dec(EX3_V, 0)}^2 = {dec(EX3_EC_VOITURE, 0)}$ J"),
                                (VERT, rf"${dec(EX3_EC, 0)} \div {dec(EX3_EC_VOITURE, 0)} = {int(EX3_RAPPORT)}$")], police=TXT)
    elif qn == 2:
        k = float(EX3_ECH_Q2)                     # même échelle pour le train (60 m de long) et pour la distance
        rails(t, 0.2, 8.6, 0.6)
        xa = 5.3
        train(t, xa, 0.6, L=k * EX3_LONGUEUR)
        xb = xa + k * float(EX3_DR)
        t.append(rf"\draw[otNavy, line width=1pt, dash pattern=on 3pt off 2pt] ({f2(xb)},0.6) -- ({f2(xb)},1.4);")
        cote(t, xa, xb, 1.75, rf"$d_R = {dec(EX3_DR, 0)}$ m", coul=ORANGE, police=TXT)
        etiq(t, xa, 0.48, r"il voit le tracteur", ancre="north east", police=TXT)
        etiq(t, xb, 0.48, r"il freine", ancre="north", police=TXT)
        legende(t, 0.3, -0.35, [("otInk", rf"pendant $t_R = {EX3_TR}$ s, vitesse constante : ${dec(EX3_V, 0)}$ m/s"),
                                (VERT, rf"$d_R = {dec(EX3_V, 0)} \times {EX3_TR} = {dec(EX3_DR, 0)}$ m")], police=TXT)
    elif qn == 3:
        k = float(EX3_DIST)
        x0, y = 0.4, 1.4
        xr = x0 + k * float(EX3_DR)
        xf = xr + k * float(EX3_DF)
        t.append(rf"\draw[otOrange, line width=5pt] ({f2(x0)},{f2(y)}) -- ({f2(xr)},{f2(y)});")
        t.append(rf"\draw[cTh, line width=5pt] ({f2(xr)},{f2(y)}) -- ({f2(xf)},{f2(y)});")
        xo = x0 + k * float(EX3_OBSTACLE)
        t.append(rf"\draw[otInk, line width=1.2pt] ({f2(xo)},{f2(y - 0.45)}) -- ({f2(xo)},{f2(y + 0.45)});")
        etiq(t, xo, y + 0.5, rf"passage à niveau, à ${EX3_OBSTACLE}$ m", ancre="south", police=TXT)
        etiq(t, x0, y - 0.18, rf"$d_R = {dec(EX3_DR, 0)}$ m", ancre="north west", coul=ORANGE_TXT, police=TXT)
        etiq(t, (xr + xf) / 2 + 1.9, y - 0.18, rf"$d_F = {dec(EX3_DF, 0)}$ m", ancre="north", coul="cTh", police=TXT)
        cote(t, x0, xf, y - 0.95, rf"$d_A = {dec(EX3_DA, 0)}$ m", police=TXT, dessous=True)
        legende(t, 0.3, -0.25, [("otInk", rf"$d_A = {dec(EX3_DR, 0)} + {dec(EX3_DF, 0)} = {dec(EX3_DA, 0)}$ m"),
                                (VERT, rf"${dec(EX3_DA, 0)}$ m $> {EX3_OBSTACLE}$ m : pas d’arrêt avant le passage")], police=TXT)
    else:
        kx, ky, x0, y0 = float(EX3_GX), float(EX3_GY), float(EX3_X0), float(EX3_Y0)

        def gx(v):
            return x0 + kx * float(v)

        def gy(d):
            return y0 + ky * float(d)

        for v in range(0, 121, 10):
            t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(v))},{f2(gy(0))}) -- ({f2(gx(v))},{f2(gy(1000))});")
        for d in range(0, 1001, 100):
            t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(0))},{f2(gy(d))}) -- ({f2(gx(120))},{f2(gy(d))});")
        fleche(t, gx(0), gy(0), gx(120) + 0.4, gy(0), coul="otInk", epais=0.9)
        fleche(t, gx(0), gy(0), gx(0), gy(1000) + 0.35, coul="otInk", epais=0.9)
        for v in range(0, 121, 20):
            etiq(t, gx(v), gy(0) - 0.06, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
        for d in range(0, 1001, 200):
            etiq(t, gx(0) - 0.08, gy(d), f"${dec(d, 0)}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, gx(120) + 0.42, gy(0) + 0.06, r"$v$ (km/h)", ancre="south west", coul=GRIS, police=PETIT)
        etiq(t, gx(0) + 0.1, gy(1000) + 0.35, r"$d_F$ (m)", ancre="north west", coul=GRIS, police=PETIT)
        v1, d1 = EX3_TABLE[1]
        t.append(rf"\draw[otInk!55, line width=1pt, dash pattern=on 4pt off 2pt] ({f2(gx(0))},{f2(gy(0))}) -- ({f2(gx(2 * v1))},{f2(gy(2 * d1))});")
        for v, d in EX3_TABLE:
            x, y = gx(v), gy(d)
            t.append(rf"\draw[cTh, line width=1.1pt] ({f2(x - 0.08)},{f2(y - 0.08)}) -- ({f2(x + 0.08)},{f2(y + 0.08)}) ({f2(x - 0.08)},{f2(y + 0.08)}) -- ({f2(x + 0.08)},{f2(y - 0.08)});")
        etiq(t, gx(2 * v1) + 0.12, gy(2 * d1), rf"${dec(2 * d1, 0)}$ m", ancre="west", coul=GRIS, police=PETIT)
        legende(t, 0.3, -0.25, [("cTh", r"$\times$ : les points du document, sur une courbe"),
                                (GRIS, r"en pointillés : ce que donnerait la proportionnalité"),
                                (VERT, rf"vitesse $\times\ 2$ : ${d1}$ m $\to$ ${dec(EX3_DF, 0)}$ m, $\times\ 4$")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le record de ski de vitesse
# ---------------------------------------------------------------------------
EX4_PISTE = [(0.4, 4.4), (1.0, 4.4), (1.3, 4.25), (4.6, 1.2), (5.4, 0.75), (8.6, 0.6)]
EX4_ZONE = (3.9, 4.25)              # abscisses du début et de la fin de la zone de mesure, sur la partie raide


def y_piste(x):
    for (xa, ya), (xb, yb) in zip(EX4_PISTE, EX4_PISTE[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / (xb - xa)
    raise ValueError(x)


def ex4_enonce():
    t = debut()
    pts = " -- ".join(f"({f2(x)},{f2(y)})" for x, y in EX4_PISTE)
    t.append(rf"\fill[cNeige] {pts} -- (8.6,0.2) -- (0.4,0.2) -- cycle;")
    t.append(rf"\draw[otInk!70, line width=1.2pt] {pts};")
    # skieur en position de recherche de vitesse, sur la pente
    xs = 2.1
    ys = y_piste(xs)
    (xa_, ya_), (xb_, yb_) = EX4_PISTE[2], EX4_PISTE[3]
    lg = math.hypot(xb_ - xa_, yb_ - ya_)
    ux, uy = (xb_ - xa_) / lg, (yb_ - ya_) / lg          # vers le bas de la pente
    nx, ny = -uy, ux                                     # perpendiculaire à la pente, vers le haut
    ang = math.degrees(math.atan2(uy, ux))
    t.append(rf"\draw[otInk, line width=1.4pt] ({f2(xs - 0.45 * ux + 0.03 * nx)},{f2(ys - 0.45 * uy + 0.03 * ny)}) -- ({f2(xs + 0.45 * ux + 0.03 * nx)},{f2(ys + 0.45 * uy + 0.03 * ny)});")
    bx, by = xs + 0.24 * nx, ys + 0.24 * ny
    t.append(rf"\draw[otInk, line width=0.6pt, fill=cSkieur, rotate around={{{ang:.1f}:({f2(bx)},{f2(by)})}}] ({f2(bx)},{f2(by)}) ellipse (0.32 and 0.15);")
    hx, hy = bx + 0.34 * ux + 0.04 * nx, by + 0.34 * uy + 0.04 * ny
    t.append(rf"\draw[otInk, line width=0.6pt, fill=otInk!75] ({f2(hx)},{f2(hy)}) circle (0.12);")
    # zone de mesure : deux repères
    for x in EX4_ZONE:
        t.append(rf"\draw[otNavy, line width=1.2pt] ({f2(x)},{f2(y_piste(x))}) -- ({f2(x)},{f2(y_piste(x) + 0.5)});")
    xz = sum(EX4_ZONE) / 2
    etiq(t, EX4_ZONE[1] + 0.12, y_piste(EX4_ZONE[1]) + 0.5, r"zone de mesure", ancre="west", coul=NAVY, police=PETIT)
    etiq(t, 0.7, 4.5, r"départ", ancre="south", police=PETIT)
    # hauteur descendue entre le départ et la zone de mesure
    t.append(rf"\draw[otInk!50, line width=0.6pt, dash pattern=on 3pt off 2pt] (1.0,4.4) -- (7.3,4.4) ({f2(xz)},{f2(y_piste(xz))}) -- (7.3,{f2(y_piste(xz))});")
    cote_v(t, 7.0, y_piste(xz), 4.4, rf"$h = {EX4_H}$ m")
    etiq(t, 8.6, 0.12, r"sans échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        bas = chaine(t, 2.3, 2.6, 3.4, [(rf"$v = {dec(EX4_V_KMH, 1)}$ km/h", NAVY),
                                        (rf"$\div\ {dec(KMH, 1)}$", ORANGE),
                                        (rf"$v \approx {dec(EX4_V_ARR, 1)}$ m/s", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"${dec(EX4_V_KMH, 1)} \div {dec(KMH, 1)} \approx {dec(EX4_V, 2)}$"),
                                     ("otInk", rf"au dixième : ${dec(EX4_V_ARR, 1)}$ m/s")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.6, 2.6, 4.6, [(rf"$m = {EX4_M}$ kg et $v \approx {dec(EX4_V_ARR, 1)}$ m/s", NAVY),
                                        (r"$E_c = \tfrac{1}{2} \times m \times v^2$", ORANGE),
                                        (rf"$E_c \approx {dec(EX4_EC_ARR, 0)}$ J", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$0{{,}}5 \times {EX4_M} \times {dec(EX4_V_ARR, 1)}^2 = {dec(EX4_EC, 0)}$ J")], police=TXT)
    elif qn == 3:
        bas = chaine(t, 2.6, 2.6, 4.6, [(rf"$m = {EX4_M}$ kg, $h = {EX4_H}$ m", NAVY),
                                        (rf"$\times\ g = {dec(G_TERRE, 1)}$ N/kg", ORANGE),
                                        (rf"${dec(EX4_EP, 0)}$ J", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$m \times g \times h = {EX4_M} \times {dec(G_TERRE, 1)} \times {EX4_H} = {dec(EX4_EP, 0)}$ J")], police=TXT)
    else:
        k = float(EX4_BARRE)
        x0, y, ep = 0.4, 2.2, 0.7
        xc = x0 + k * float(EX4_EC_ARR)
        xt = xc + k * float(EX4_PERTE)
        t.append(rf"\draw[otInk, line width=0.7pt, fill=fEc] ({f2(x0)},{f2(y)}) rectangle ({f2(xc)},{f2(y + ep)});")
        t.append(rf"\draw[otInk, line width=0.7pt, fill=fTh] ({f2(xc)},{f2(y)}) rectangle ({f2(xt)},{f2(y + ep)});")
        etiq(t, (x0 + xc) / 2, y + ep / 2, rf"$E_c \approx {dec(EX4_EC_ARR, 0)}$ J", police=AFF)
        etiq(t, (xc + xt) / 2, y + ep / 2, rf"${dec(EX4_PERTE, 0)}$ J", police=AFF)
        cote(t, x0, xt, y + ep + 0.35, rf"énergie de position perdue : ${dec(EX4_EP, 0)}$ J", police=TXT)
        etiq(t, (x0 + xc) / 2, y - 0.1, r"énergie cinétique", ancre="north", coul=ORANGE_TXT, police=PETIT)
        etiq(t, (xc + xt) / 2, y - 0.1, r"énergie thermique", ancre="north", coul="cTh", police=PETIT)
        legende(t, 0.3, 1.25, [("otInk", rf"${dec(EX4_EP, 0)} - {dec(EX4_EC_ARR, 0)} = {dec(EX4_PERTE, 0)}$ J"),
                               (VERT, r"les frottements de l’air et de la neige"),
                               (VERT, r"convertissent plus du tiers de l’énergie")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Énergie cinétique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le tir au hockey sur glace", r"La noix lâchée par la corneille", r"Le train et le passage à niveau",
              r"Type brevet : le record de ski de vitesse"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    t.append(r"\draw[otInk!60, line width=0.8pt] (5.9,4.15) -- (8.5,4.15);")
    cx, cy = palet(t, 6.3, 4.15, rx=0.34, ry=0.1, ep=0.18)
    t.append(rf"\draw[otNavy, line width=1.4pt, -{{Stealth[length=3mm,width=2.4mm]}}] (6.78,{f2(cy)}) -- (8.3,{f2(cy)});")
    etiq(t, 7.55, cy + 0.12, r"$v$", ancre="south", coul=NAVY, police=AFF)
    return fin(t)


FIGURES = {
    "tir-du-palet-de-hockey": ex1_enonce(),
    "conversion-108-km-h-en-30-m-s": ex1_corrige(1),
    "energie-cinetique-du-palet-72-j": ex1_corrige(2),
    "vitesse-divisee-par-2-energie-divisee-par-4": ex1_corrige(3),
    "vitesse-du-palet-pour-50-j": ex1_corrige(4),
    "corneille-qui-lache-une-noix": ex2_enonce(),
    "energies-de-la-noix-au-depart": ex2_corrige(1),
    "energies-de-la-noix-a-mi-hauteur": ex2_corrige(2),
    "vitesse-de-la-noix-au-sol-14-m-s": ex2_corrige(3),
    "hauteur-quatre-fois-plus-grande": ex2_corrige(4),
    "train-et-passage-a-niveau": ex3_enonce(),
    "energie-cinetique-du-train-et-de-la-voiture": ex3_corrige(1),
    "distance-de-reaction-du-train-30-m": ex3_corrige(2),
    "distance-d-arret-du-train-930-m": ex3_corrige(3),
    "distance-de-freinage-et-vitesse": ex3_corrige(4),
    "piste-de-ski-de-vitesse": ex4_enonce(),
    "vitesse-record-en-m-s": ex4_corrige(1),
    "energie-cinetique-du-skieur": ex4_corrige(2),
    "energie-de-position-perdue-392-000-j": ex4_corrige(3),
    "bilan-d-energie-du-skieur": ex4_corrige(4),
    "carte-exercices-energie-cinetique": carte(),
}
