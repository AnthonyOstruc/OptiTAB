# -*- coding: utf-8 -*-
"""Figures de la page « Réfraction et loi de Snell-Descartes : exercices corrigés (Seconde) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/refraction-snell-descartes-seconde --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : chaque rayon fait avec la
normale l'angle calculé, les arcs d'angle vont de la normale au rayon, les
points des graphiques sont à leur place, les barres sont à l'échelle.

La page a 4 exercices : ex1_* (la sculpture de glace), ex2_* (les verres de
lunettes amincis), ex3_* (les couleurs du lustre en cristal) et ex4_* (type
bac : la table de réfraction de Ptolémée).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"

PREAMBULE_EXTRA = r"""
\definecolor{cGlace}{HTML}{DCEFF7}
\definecolor{cLaser}{HTML}{D32F2F}
\definecolor{cVerre}{HTML}{E3E9F2}
\definecolor{cCristal}{HTML}{ECEFF7}
\definecolor{cBlanc}{HTML}{8A8F9C}
\definecolor{cRouge}{HTML}{E0402A}
\definecolor{cViolet}{HTML}{7B2FBE}
\definecolor{cEau}{HTML}{D6ECF8}
\definecolor{cBronze}{HTML}{A9773A}
\definecolor{cRayon}{HTML}{D98404}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
C_VIDE = F(3 * 10 ** 8)            # vitesse de la lumière dans le vide : 3,00 × 10^8 m/s
N_AIR = F(1)                       # indice de l'air : 1,00
EX1_N = F(131, 100)                # indice de la glace : 1,31
EX1_SURFACE = 35                   # angle entre le faisceau et la surface du bloc, en degrés
EX2_INDICES = [F(150, 100), F(160, 100), F(167, 100), F(174, 100)]   # verres de lunettes du commerce
EX2_NOMS = ["standard", "aminci", "très aminci", "ultra-aminci"]
EX2_I1 = [10, 30, 45, 60, 70]                                 # angles d'incidence, en degrés
EX2_I2 = [F(6), F(35, 2), F(25), F(31), F(34)]                # angles de réfraction mesurés (6,0 ; 17,5 ; 25,0 ; 31,0 ; 34,0)
EX2_LECTURE = F(1, 2)              # incertitude de lecture du disque gradué : 0,5°
EX2_DESSIN = 45                    # mesure dessinée dans l'énoncé et lue sur le cercle (question 1)
EX2_COMPARE = 70                   # question 4 : même incidence pour les deux verres
EX3_N_ROUGE = F(1555, 1000)        # cristal : indice pour le rouge (700 nm)
EX3_N_VIOLET = F(158, 100)         # cristal : indice pour le violet (400 nm), 1,580
EX3_L_ROUGE, EX3_L_VIOLET = 700, 400
EX3_I1 = 60                        # angle d'incidence sur la pampille
EX3_DUREE_NS = 1                   # question 1 : distance parcourue en 1 ns
EX4_TABLE = [(10, F(8)), (20, F(31, 2)), (30, F(45, 2)), (40, F(29)), (50, F(35)), (60, F(81, 2)), (70, F(91, 2)), (80, F(50))]
EX4_N_EAU = F(133, 100)            # indice de l'eau : 1,33
EX4_Q2, EX4_Q3 = 70, 80            # angles d'incidence étudiés aux questions 2 et 3
EX4_AN = 150                       # Ptolémée, vers l'an 150 ; loi découverte en 984 (Ibn Sahl), plus de huit siècles après


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def sin_d(a):
    return math.sin(math.radians(float(a)))


def asin_d(x):
    return math.degrees(math.asin(float(x)))


def refraction(i1, n1, n2):
    """Angle de réfraction (en degrés, nombre décimal) donné par n1 sin i1 = n2 sin i2."""
    return asin_d(float(n1) * sin_d(i1) / float(n2))


# Grandeurs calculées, comme dans la page
EX1_I1 = 90 - EX1_SURFACE                                      # 55°
EX1_SIN_I1 = arrondi(F(sin_d(EX1_I1)), 3)                      # 0,819
EX1_SIN_I2 = arrondi(F(sin_d(EX1_I1)) / EX1_N, 3)              # 0,625
EX1_I2 = arrondi(F(refraction(EX1_I1, N_AIR, EX1_N)), 1)       # 38,7°
EX1_V = arrondi(C_VIDE / EX1_N / 10 ** 8, 2)                    # 2,29 (× 10^8 m/s)
EX1_D_AIR_CM = arrondi(C_VIDE * F(1, 10 ** 9) * 100, 1)        # 30,0 cm en 1 ns
EX1_D_GLACE_CM = arrondi(EX1_V * 10 ** 8 * F(1, 10 ** 9) * 100, 1)   # 22,9 cm en 1 ns
EX2_SIN1 = [arrondi(F(sin_d(a)), 3) for a in EX2_I1]
EX2_SIN2 = [arrondi(F(sin_d(b)), 3) for b in EX2_I2]
EX2_Q = [arrondi(F(sin_d(a) / sin_d(b)), 2) for a, b in zip(EX2_I1, EX2_I2)]   # 1,66 ; 1,66 ; 1,67 ; 1,68 ; 1,68
EX2_N = arrondi(sum(EX2_Q) / len(EX2_Q), 2)                    # 1,67
EX2_I2_STD = arrondi(F(refraction(EX2_COMPARE, N_AIR, EX2_INDICES[0])), 1)   # 38,8°
EX2_I2_MES = EX2_I2[EX2_I1.index(EX2_COMPARE)]                 # 34,0° (mesuré)
EX3_V_ROUGE = arrondi(C_VIDE / EX3_N_ROUGE / 10 ** 8, 2)       # 1,93
EX3_V_VIOLET = arrondi(C_VIDE / EX3_N_VIOLET / 10 ** 8, 2)     # 1,90
EX3_D_ROUGE_CM = arrondi(EX3_V_ROUGE * 10, 1)                  # 19,3 cm en 1 ns
EX3_D_VIOLET_CM = arrondi(EX3_V_VIOLET * 10, 1)                # 19,0 cm en 1 ns
EX3_SIN_I1 = arrondi(F(sin_d(EX3_I1)), 3)                      # 0,866
EX3_SIN_ROUGE = arrondi(F(sin_d(EX3_I1)) / EX3_N_ROUGE, 3)     # 0,557
EX3_SIN_VIOLET = arrondi(F(sin_d(EX3_I1)) / EX3_N_VIOLET, 3)   # 0,548
EX3_R_ROUGE = arrondi(F(refraction(EX3_I1, N_AIR, EX3_N_ROUGE)), 1)     # 33,8°
EX3_R_VIOLET = arrondi(F(refraction(EX3_I1, N_AIR, EX3_N_VIOLET)), 1)   # 33,2°
EX3_DEV_ROUGE = EX3_I1 - EX3_R_ROUGE                           # 26,2°
EX3_DEV_VIOLET = EX3_I1 - EX3_R_VIOLET                         # 26,8°
EX3_ECART = EX3_R_ROUGE - EX3_R_VIOLET                         # 0,6°
EX4_SIN_Q2 = arrondi(F(sin_d(EX4_Q2)) / EX4_N_EAU, 3)          # 0,707
EX4_I2_Q2 = arrondi(F(refraction(EX4_Q2, N_AIR, EX4_N_EAU)), 1)   # 45,0°
EX4_SIN_Q3 = arrondi(F(sin_d(EX4_Q3)) / EX4_N_EAU, 4)          # 0,7405
EX4_I2_Q3 = arrondi(F(refraction(EX4_Q3, N_AIR, EX4_N_EAU)), 1)   # 47,8°
EX4_TAB = dict(EX4_TABLE)
EX4_ECART_Q2 = EX4_TAB[EX4_Q2] - EX4_I2_Q2                     # 0,5°
EX4_ECART_Q3 = EX4_TAB[EX4_Q3] - EX4_I2_Q3                     # 2,2°
EX4_N_TABLE_80 = arrondi(F(sin_d(EX4_Q3) / sin_d(EX4_TAB[EX4_Q3])), 2)   # 1,29
EX4_DIFF = [EX4_TABLE[0][1]] + [EX4_TABLE[k][1] - EX4_TABLE[k - 1][1] for k in range(1, len(EX4_TABLE))]   # 8 ; 7,5 ; … ; 4,5

# Échelles des dessins (relues par verifier.py)
EX1_CM_PAR_CM = F(1, 5)            # question 4 : 0,2 cm de dessin pour 1 cm parcouru
EX2_GX, EX2_GY = F(10), F(9, 2)    # graphique sin i1 = f(sin i2) : 10 cm par unité en abscisse, 4,5 cm en ordonnée
EX2_AXE = F(20)                    # axe des indices : 20 cm par unité d'indice
EX2_R = F(27, 10)                  # cercle de rayon 1 dessiné avec 2,7 cm
EX3_CM_PAR_CM = F(1, 5)            # question 1 : 0,2 cm de dessin pour 1 cm parcouru
EX3_DEG = F(5, 2)                  # question 3 : 2,5 cm par degré
EX4_G = F(3, 40)                   # graphiques i2 = f(i1) : 0,075 cm par degré sur les deux axes
EX4_BARRE = F(9, 20)               # question 4 : 0,45 cm par degré


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}625 ; 1\\,500."""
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


def point(x0, y0, longueur, angle):
    """Point à la distance longueur de (x0, y0), dans la direction angle (en degrés, sens direct)."""
    a = math.radians(float(angle))
    return x0 + float(longueur) * math.cos(a), y0 + float(longueur) * math.sin(a)


def rayon(t, a, b, coul, epais=1.3, fleche=True):
    """Rayon lumineux de a vers b ; flèche au milieu, dans le sens de propagation."""
    t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    if fleche:
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.6mm, width=2.2mm]}}] ({f2(a[0])},{f2(a[1])}) -- ({f2(m[0])},{f2(m[1])});")


def normale(t, x0, y0, haut, bas, angle=90):
    """Normale au dioptre en (x0, y0), en pointillés : haut cm d'un côté (direction angle), bas cm de l'autre."""
    a, b = point(x0, y0, haut, angle), point(x0, y0, bas, angle + 180)
    t.append(rf"\draw[otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(b[0])},{f2(b[1])}) -- ({f2(a[0])},{f2(a[1])});")


def arc(t, x0, y0, r, a1, a2, coul=NAVY, epais=0.9):
    """Arc d'angle de centre (x0, y0), de rayon r, de la direction a1 à la direction a2 (en degrés)."""
    d = point(x0, y0, r, a1)
    t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(d[0])},{f2(d[1])}) arc[start angle={f2(a1)}, end angle={f2(a2)}, radius={f2(r)}];")


def angle_note(t, x0, y0, r, a1, a2, texte, coul=NAVY, r_txt=None, ancre="center"):
    """Arc de a1 à a2 et son texte sur la bissectrice."""
    arc(t, x0, y0, r, a1, a2, coul)
    p = point(x0, y0, r_txt or r + 0.42, (a1 + a2) / 2)
    etiq(t, p[0], p[1], texte, ancre=ancre, coul=coul)


def angle_refraction(t, x0, y0, r, i2, texte, coul):
    """Arc de la normale (vers le bas) au rayon réfracté ; texte à droite du rayon, au bout de l'arc."""
    arc(t, x0, y0, r, -90, -90 + float(i2), coul)
    p = point(x0, y0, r, -90 + float(i2))
    etiq(t, p[0] + 0.18, p[1], texte, ancre="west", coul=coul)


def barre(t, x0, y0, longueur, haut, fond, coul="otInk!70"):
    t.append(rf"\draw[{coul}, line width=0.6pt, fill={fond}] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + longueur)},{f2(y0 + haut)});")


def legende(t, x, y, lignes, ancre="north west", pas=0.56):
    """Lignes de texte (couleur, texte) empilées à partir de (x, y). Renvoie le bas."""
    for coul, texte in lignes:
        etiq(t, x, y, texte, ancre=ancre, coul=coul, police=LEG)
        y -= pas
    return y


def deg(x, d=1):
    """Angle écrit à la française : 38{,}7° ; 55°."""
    return f"{dec(x, d)}°"


def sci(x):
    """Mantisse × 10^8 : 2{,}29 \\times 10^{8}."""
    return rf"{dec(x, 2)} \times 10^{{8}}"


# ---------------------------------------------------------------------------
# Exercice 1 : la sculpture de glace
# ---------------------------------------------------------------------------
EX1_I = (4.2, 2.5)                 # point d'incidence I, sur la face supérieure du bloc
EX1_L = 3.4                        # longueur du faisceau incident


def ex1_base(t):
    """Bloc de glace (face supérieure horizontale), faisceau incident venant du pointeur laser."""
    xi, yi = EX1_I
    t.append(rf"\draw[otInk!60, line width=0.6pt, fill=cGlace] (0.3,0.3) rectangle (8.6,{f2(yi)});")
    t.append(rf"\draw[otInk, line width=1.1pt] (0.3,{f2(yi)}) -- (8.6,{f2(yi)});")
    s = point(xi, yi, EX1_L, 180 - EX1_SURFACE)
    t.append(rf"\begin{{scope}}[shift={{({f2(s[0])},{f2(s[1])})}}, rotate={f2(-EX1_SURFACE)}]")
    t.append(r"\draw[otInk, line width=0.7pt, fill=otInk!75, rounded corners=1.5pt] (-1.05,-0.12) rectangle (0,0.12);")
    t.append(r"\fill[cLaser] (-0.06,-0.05) rectangle (0,0.05);")
    t.append(r"\end{scope}")
    rayon(t, s, EX1_I, "cLaser")
    etiq(t, 0.45, 0.42, r"glace : $n_{\text{glace}} = " + dec(EX1_N, 2) + "$", ancre="south west", coul=NAVY)
    etiq(t, xi - 0.1, yi - 0.08, r"$I$", ancre="north east")
    return s


def ex1_enonce():
    t = debut()
    ex1_base(t)
    xi, yi = EX1_I
    angle_note(t, xi, yi, 1.0, 180 - EX1_SURFACE, 180, f"${EX1_SURFACE}°$", r_txt=1.42)
    etiq(t, 8.5, 4.85, r"air : $n_{\text{air}} = " + dec(N_AIR, 2) + "$", ancre="north east", coul=NAVY)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    ex1_base(t)
    xi, yi = EX1_I
    normale(t, xi, yi, 2.45, 2.0)
    etiq(t, xi + 0.1, yi + 2.4, "normale", ancre="north west", coul=GRIS)
    etiq(t, 8.5, 4.85, r"air : $n_{\text{air}} = " + dec(N_AIR, 2) + "$", ancre="north east", coul=NAVY)
    if qn == 1:
        angle_note(t, xi, yi, 0.85, 180 - EX1_SURFACE, 180, f"${EX1_SURFACE}°$", coul=GRIS, r_txt=1.25)
        angle_note(t, xi, yi, 1.25, 90, 90 + EX1_I1, r"$i_1$", coul=VERT, r_txt=1.62)
        legende(t, 8.5, 3.55, [(VERT, rf"$i_1 = 90° - {EX1_SURFACE}° = {EX1_I1}°$")], ancre="north east")
    elif qn == 2:
        r_ = point(xi, yi, 2.6, 90 - EX1_I1)
        rayon(t, EX1_I, r_, "cLaser")
        angle_note(t, xi, yi, 1.1, 90, 90 + EX1_I1, rf"$i_1 = {EX1_I1}°$", r_txt=1.75)
        angle_note(t, xi, yi, 1.1, 90 - EX1_I1, 90, rf"$r = {EX1_I1}°$", coul=VERT, r_txt=1.72)
        legende(t, 8.5, 3.45, [(VERT, rf"$r = i_1 = {EX1_I1}°$")], ancre="north east")
    elif qn == 3:
        b = point(xi, yi, 1.95, -90 + float(EX1_I2))
        rayon(t, EX1_I, b, "cLaser")
        angle_note(t, xi, yi, 1.1, 90, 90 + EX1_I1, rf"$i_1 = {EX1_I1}°$", r_txt=1.75)
        angle_refraction(t, xi, yi, 0.95, EX1_I2, rf"$i_2 \approx {deg(EX1_I2)}$", VERT)
        legende(t, 8.5, 3.55, [(NAVY, rf"$\sin i_2 = \dfrac{{\sin {EX1_I1}°}}{{{dec(EX1_N, 2)}}} \approx {dec(EX1_SIN_I2, 3)}$")], ancre="north east")
    return fin(t)


def ex1_vitesse():
    """Question 4 : distances parcourues en 1 ns, à l'échelle (0,2 cm de dessin pour 1 cm)."""
    t = debut()
    k = EX1_CM_PAR_CM
    x0 = 1.5
    etiq(t, x0 - 0.15, 2.45, "air", ancre="east", coul=NAVY)
    barre(t, x0, 2.2, EX1_D_AIR_CM * k, 0.5, "white")
    etiq(t, x0 + float(EX1_D_AIR_CM * k) + 0.15, 2.45, rf"${dec(EX1_D_AIR_CM, 1)}$ cm", ancre="west")
    etiq(t, x0 - 0.15, 1.15, "glace", ancre="east", coul=NAVY)
    barre(t, x0, 0.9, EX1_D_GLACE_CM * k, 0.5, "cGlace")
    etiq(t, x0 + float(EX1_D_GLACE_CM * k) + 0.15, 1.15, rf"${dec(EX1_D_GLACE_CM, 1)}$ cm", ancre="west", coul=VERT)
    etiq(t, 0.3, 3.2, r"distance parcourue par la lumière en $1$ ns", ancre="south west", coul=GRIS)
    legende(t, 0.3, 0.45, [(VERT, rf"$v = \dfrac{{c}}{{n}} = \dfrac{{3{{,}}00 \times 10^{{8}}}}{{{dec(EX1_N, 2)}}} \approx {sci(EX1_V)}$ m/s")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les verres de lunettes amincis
# ---------------------------------------------------------------------------
def disque(t, x0, y0, r, pas=10, coul="otInk!70"):
    """Disque gradué tous les pas degrés, à partir de la normale (verticale)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x0)},{f2(y0)}) circle ({f2(r)});")
    for a in range(0, 360, pas):
        p, q = point(x0, y0, r, a), point(x0, y0, r - (0.2 if a % 30 == 0 else 0.11), a)
        t.append(rf"\draw[{coul}, line width=0.5pt] ({f2(p[0])},{f2(p[1])}) -- ({f2(q[0])},{f2(q[1])});")


def ex2_enonce():
    """Le dispositif de mesure : demi-disque taillé dans le matériau, disque gradué, laser ; la mesure à 45°."""
    t = debut()
    x0, y0, r = 3.4, 2.7, 2.3
    t.append(rf"\draw[otInk!70, line width=0.7pt, fill=cVerre] ({f2(x0 - 1.7)},{f2(y0)}) arc[start angle=180, end angle=360, radius=1.7] -- cycle;")
    disque(t, x0, y0, r)
    normale(t, x0, y0, r, r)
    i2 = EX2_I2[EX2_I1.index(EX2_DESSIN)]
    a = point(x0, y0, r + 0.6, 90 + EX2_DESSIN)
    rayon(t, a, (x0, y0), "cLaser")
    b = point(x0, y0, r, -90 + float(i2))
    rayon(t, (x0, y0), b, "cLaser")
    angle_note(t, x0, y0, 0.95, 90, 90 + EX2_DESSIN, r"$i_1$", r_txt=1.3)
    angle_note(t, x0, y0, 1.05, -90, -90 + float(i2), r"$i_2$", r_txt=1.4)
    etiq(t, x0 + 2.65, y0 + 1.75, "disque gradué", ancre="west", coul=GRIS)
    etiq(t, x0 + 2.65, y0 - 0.75, "demi-disque taillé", ancre="west", coul=GRIS)
    etiq(t, x0 + 2.65, y0 - 1.25, "dans le matériau", ancre="west", coul=GRIS)
    etiq(t, x0 - 2.5, y0 + 0.25, "air", ancre="east", coul=NAVY)
    return fin(t)


def ex2_cercle():
    """Question 1 : sur un cercle de rayon 1 (2,7 cm), les sinus sont les distances à la normale."""
    t = debut()
    x0, y0, r = 3.4, 3.3, float(EX2_R)
    i1 = EX2_DESSIN
    i2 = float(EX2_I2[EX2_I1.index(i1)])
    t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0 - 3.1)},{f2(y0)}) -- ({f2(x0 + 3.1)},{f2(y0)});")
    t.append(rf"\draw[otInk!55, line width=0.6pt] ({f2(x0)},{f2(y0)}) circle ({f2(r)});")
    normale(t, x0, y0, r + 0.15, r + 0.15)
    a, b = point(x0, y0, r, 90 + i1), point(x0, y0, r, -90 + i2)
    rayon(t, a, (x0, y0), "cLaser")
    rayon(t, (x0, y0), b, "cLaser")
    t.append(rf"\draw[{NAVY}, line width=1.4pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(x0)},{f2(a[1])});")
    t.append(rf"\draw[{VERT}, line width=1.4pt] ({f2(b[0])},{f2(b[1])}) -- ({f2(x0)},{f2(b[1])});")
    t.append(rf"\fill[{NAVY}] ({f2(a[0])},{f2(a[1])}) circle (0.06);")
    t.append(rf"\fill[{VERT}] ({f2(b[0])},{f2(b[1])}) circle (0.06);")
    etiq(t, a[0] - 0.15, a[1], rf"$\sin {i1}° \approx {dec(EX2_SIN1[EX2_I1.index(i1)], 3)}$", ancre="east", coul=NAVY)
    etiq(t, b[0] + 0.1, b[1] - 0.15, rf"$\sin {deg(i2)} \approx {dec(EX2_SIN2[EX2_I1.index(i1)], 3)}$", ancre="north west", coul=VERT)
    etiq(t, x0 + 1.0, y0 + 0.12, "air", ancre="south west", coul=GRIS)
    etiq(t, x0 - 1.0, y0 - 0.12, "verre", ancre="north east", coul=GRIS)
    etiq(t, x0 - 0.35, y0 - r - 0.12, "cercle de rayon 1", ancre="north east", coul=GRIS)
    return fin(t)


def ex2_graphe():
    """Question 2 : sin i1 en fonction de sin i2 ; droite passant par l'origine, de pente n."""
    t = debut()
    ox, oy = 1.1, 0.8
    gx, gy = float(EX2_GX), float(EX2_GY)
    t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(ox)},{f2(oy)}) -- ({f2(ox + 0.65 * gx)},{f2(oy)});")
    t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(ox)},{f2(oy)}) -- ({f2(ox)},{f2(oy + 1.1 * gy)});")
    for k in range(1, 7):
        x = ox + gx * k / 10
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x)},{f2(oy)}) -- ({f2(x)},{f2(oy - 0.1)});")
        etiq(t, x, oy - 0.14, f"$0{{,}}{k}$", ancre="north", police=PETIT)
    for k in range(1, 6):
        y = oy + gy * k / 5
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(ox)},{f2(y)}) -- ({f2(ox - 0.1)},{f2(y)});")
        etiq(t, ox - 0.14, y, "$1$" if k == 5 else f"$0{{,}}{2 * k}$", ancre="east", police=PETIT)
    etiq(t, ox, oy - 0.14, "$0$", ancre="north east", police=PETIT)
    etiq(t, ox + 0.65 * gx, oy + 0.1, r"$\sin i_2$", ancre="south east")
    etiq(t, ox + 0.12, oy + 1.1 * gy, r"$\sin i_1$", ancre="north west")
    xmax = 0.6
    t.append(rf"\draw[{VERT}, line width=1.1pt] ({f2(ox)},{f2(oy)}) -- ({f2(ox + gx * xmax)},{f2(oy + gy * float(EX2_N) * xmax)});")
    for s1, s2 in zip(EX2_SIN1, EX2_SIN2):
        t.append(rf"\fill[cLaser] ({f2(ox + gx * float(s2))},{f2(oy + gy * float(s1))}) circle (0.075);")
    etiq(t, ox + gx * 0.34, oy + gy * 0.86, rf"pente : $n \approx {dec(EX2_N, 2)}$", ancre="east", coul=VERT)
    return fin(t)


def ex2_indices():
    """Question 3 : l'axe des indices des verres du commerce (20 cm par unité) et l'intervalle des mesures."""
    t = debut()
    k = float(EX2_AXE)
    n0, x0, y0 = 1.45, 0.6, 1.4

    def gx(n):
        return x0 + k * (float(n) - n0)
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx(1.45))},{f2(y0)}) -- ({f2(gx(1.8))},{f2(y0)});")
    q_min, q_max = min(EX2_Q), max(EX2_Q)
    t.append(rf"\fill[{VERT}!25] ({f2(gx(q_min))},{f2(y0 - 0.22)}) rectangle ({f2(gx(q_max))},{f2(y0 + 0.22)});")
    for n, nom in zip(EX2_INDICES, EX2_NOMS):
        coul = VERT if n == EX2_N else "otInk"
        t.append(rf"\draw[{coul}, line width=1.0pt] ({f2(gx(n))},{f2(y0 - 0.15)}) -- ({f2(gx(n))},{f2(y0 + 0.15)});")
        etiq(t, gx(n), y0 - 0.28, f"${dec(n, 2)}$", ancre="north", coul=coul)
    etiq(t, gx((q_min + q_max) / 2), y0 + 1.05, rf"mesures : de ${dec(q_min, 2)}$ à ${dec(q_max, 2)}$", ancre="south", coul=VERT)
    t.append(rf"\draw[{VERT}, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(gx((q_min + q_max) / 2))},{f2(y0 + 1.02)}) -- ({f2(gx((q_min + q_max) / 2))},{f2(y0 + 0.78)});")
    etiq(t, gx(1.8), y0 + 0.15, "indice", ancre="south east", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_compare():
    """Question 4 : même incidence (70°), deux verres côte à côte : 1,50 à gauche, 1,67 à droite."""
    t = debut()
    for k, (n, i2, coul) in enumerate(((EX2_INDICES[0], EX2_I2_STD, GRIS), (EX2_N, EX2_I2_MES, VERT))):
        x0, y0 = 2.1 + 4.6 * k, 2.6
        t.append(rf"\draw[otInk!60, line width=0.6pt, fill=cVerre] ({f2(x0 - 2.0)},{f2(y0 - 2.4)}) rectangle ({f2(x0 + 2.0)},{f2(y0)});")
        t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0 - 2.0)},{f2(y0)}) -- ({f2(x0 + 2.0)},{f2(y0)});")
        normale(t, x0, y0, 2.0, 2.35)
        a = point(x0, y0, 2.0, 90 + EX2_COMPARE)
        b = point(x0, y0, 2.2, -90 + float(i2))
        rayon(t, a, (x0, y0), "cLaser")
        rayon(t, (x0, y0), b, "cLaser")
        angle_note(t, x0, y0, 0.8, 90, 90 + EX2_COMPARE, f"${EX2_COMPARE}°$", r_txt=1.18)
        angle_refraction(t, x0, y0, 1.15, i2, f"${deg(i2)}$", coul)
        etiq(t, x0, y0 + 2.2, rf"$n = {dec(n, 2)}$", ancre="south", coul=coul)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : les couleurs du lustre en cristal
# ---------------------------------------------------------------------------
EX3_PRISME = [(1.6, 0.4), (5.4, 0.4), (3.5, 0.4 + 3.8 * math.sqrt(3) / 2)]   # pampille : prisme équilatéral, pointe en haut


def ex3_enonce():
    t = debut()
    (ax, ay), (bx, by), (cx, cy) = EX3_PRISME
    t.append(rf"\draw[otInk!75, line width=0.9pt, fill=cCristal] ({f2(ax)},{f2(ay)}) -- ({f2(bx)},{f2(by)}) -- ({f2(cx)},{f2(cy)}) -- cycle;")
    s = 0.45                                     # point d'incidence aux 45 % de la face gauche, en partant du bas
    ix, iy = ax + s * (cx - ax), ay + s * (cy - ay)
    normale(t, ix, iy, 1.6, 1.2, angle=150)
    src = point(ix, iy, 3.0, 150 + EX3_I1)
    rayon(t, src, (ix, iy), "cBlanc", epais=1.8)
    angle_note(t, ix, iy, 0.9, 150, 150 + EX3_I1, f"${EX3_I1}°$", r_txt=1.3)
    etiq(t, src[0] + 0.1, src[1] - 0.1, "lumière blanche", ancre="north west", coul="otInk!80")
    etiq(t, cx + 0.25, cy - 0.35, "pampille en cristal", ancre="west", coul=GRIS)
    etiq(t, ix + 0.25, iy + 0.05, r"$I$", ancre="west")
    return fin(t)


def ex3_vitesses():
    """Question 1 : distances parcourues en 1 ns (0,2 cm de dessin pour 1 cm parcouru)."""
    t = debut()
    k = EX3_CM_PAR_CM
    x0 = 0.3
    lignes = (("dans le vide", EX1_D_AIR_CM, "white", "otInk"), ("rouge, dans le cristal", EX3_D_ROUGE_CM, "cRouge!35", "cRouge"),
              ("violet, dans le cristal", EX3_D_VIOLET_CM, "cViolet!30", "cViolet"))
    for j, (nom, d, fond, coul) in enumerate(lignes):
        y = 3.3 - 1.25 * j
        etiq(t, x0, y + 0.55, nom, ancre="south west", coul=coul)
        barre(t, x0, y, d * k, 0.5, fond)
        etiq(t, x0 + float(d * k) + 0.15, y + 0.25, rf"${dec(d, 1)}$ cm", ancre="west", coul=coul if j else "otInk")
    etiq(t, x0, 4.6, r"distance parcourue par la lumière en $1$ ns", ancre="south west", coul=GRIS)
    return fin(t)


def dioptre_cristal(t, x0, y0):
    t.append(rf"\draw[otInk!60, line width=0.6pt, fill=cCristal] ({f2(x0 - 4.0)},{f2(y0 - 2.3)}) rectangle ({f2(x0 + 3.6)},{f2(y0)});")
    t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0 - 4.0)},{f2(y0)}) -- ({f2(x0 + 3.6)},{f2(y0)});")
    normale(t, x0, y0, 2.3, 2.25)
    etiq(t, x0 + 3.5, y0 - 2.2, "cristal", ancre="south east", coul=GRIS)
    etiq(t, x0 - 3.9, y0 + 2.2, "air", ancre="north west", coul=GRIS)


def ex3_rouge():
    t = debut()
    x0, y0 = 4.2, 2.5
    dioptre_cristal(t, x0, y0)
    a = point(x0, y0, 2.6, 90 + EX3_I1)
    rayon(t, a, (x0, y0), "cBlanc", epais=1.8)
    b = point(x0, y0, 2.2, -90 + float(EX3_R_ROUGE))
    rayon(t, (x0, y0), b, "cRouge")
    angle_note(t, x0, y0, 0.85, 90, 90 + EX3_I1, f"${EX3_I1}°$", r_txt=1.25)
    angle_refraction(t, x0, y0, 1.0, EX3_R_ROUGE, rf"${deg(EX3_R_ROUGE)}$", "cRouge")
    legende(t, x0 - 3.9, y0 - 0.25, [("cRouge", rf"$\sin i_2 = \dfrac{{\sin {EX3_I1}°}}{{{dec(EX3_N_ROUGE, 3)}}} \approx {dec(EX3_SIN_ROUGE, 3)}$")])
    return fin(t)


def ex3_ecart():
    """Question 3 : axe des angles de réfraction (2,5 cm par degré), de 32° à 35°."""
    t = debut()
    k = float(EX3_DEG)
    x0, y0, a0 = 0.6, 1.5, 32

    def gx(a):
        return x0 + k * (float(a) - a0)
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx(32))},{f2(y0)}) -- ({f2(gx(35.25))},{f2(y0)});")
    for a in range(32, 36):
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(gx(a))},{f2(y0 - 0.12)}) -- ({f2(gx(a))},{f2(y0 + 0.12)});")
        etiq(t, gx(a), y0 - 0.16, f"${a}°$", ancre="north", police=PETIT)
    for a, coul, nom, ancre in ((EX3_R_VIOLET, "cViolet", "violet", "south east"), (EX3_R_ROUGE, "cRouge", "rouge", "south west")):
        t.append(rf"\fill[{coul}] ({f2(gx(a))},{f2(y0)}) circle (0.09);")
        etiq(t, gx(a), y0 + 0.2, rf"{nom} : ${deg(a)}$", ancre=ancre, coul=coul)
    t.append(rf"\draw[{VERT}, line width=0.7pt] ({f2(gx(EX3_R_VIOLET))},{f2(y0 - 0.75)}) -- ({f2(gx(EX3_R_ROUGE))},{f2(y0 - 0.75)});")
    for a in (EX3_R_VIOLET, EX3_R_ROUGE):
        t.append(rf"\draw[{VERT}, line width=0.7pt] ({f2(gx(a))},{f2(y0 - 0.85)}) -- ({f2(gx(a))},{f2(y0 - 0.65)});")
    etiq(t, (gx(EX3_R_VIOLET) + gx(EX3_R_ROUGE)) / 2, y0 - 0.9, rf"écart : ${deg(EX3_ECART)}$", ancre="north", coul=VERT)
    etiq(t, gx(35.25), y0 - 0.45, "angle de réfraction", ancre="north east", coul=GRIS, police=PETIT)
    legende(t, 0.3, y0 + 1.75, [("cViolet", rf"déviation du violet : ${EX3_I1}° - {deg(EX3_R_VIOLET)} = {deg(EX3_DEV_VIOLET)}$"),
                               ("cRouge", rf"déviation du rouge : ${EX3_I1}° - {deg(EX3_R_ROUGE)} = {deg(EX3_DEV_ROUGE)}$")])
    return fin(t)


def ex3_lame():
    """Question 4 : une lame à faces parallèles ; rouge et violet ressortent à 60°, parallèles au faisceau incident."""
    t = debut()
    y_haut, y_bas, xi = 2.6, 1.0, 2.8
    t.append(rf"\draw[otInk!60, line width=0.6pt, fill=cCristal] (0.3,{f2(y_bas)}) rectangle (8.4,{f2(y_haut)});")
    t.append(rf"\draw[otInk, line width=1.0pt] (0.3,{f2(y_haut)}) -- (8.4,{f2(y_haut)}) (0.3,{f2(y_bas)}) -- (8.4,{f2(y_bas)});")
    a = point(xi, y_haut, 2.2, 90 + EX3_I1)
    rayon(t, a, (xi, y_haut), "cBlanc", epais=1.8)
    normale(t, xi, y_haut, 1.3, 0.0)
    angle_note(t, xi, y_haut, 0.75, 90, 90 + EX3_I1, f"${EX3_I1}°$", r_txt=1.12)
    sorties = []
    for r_, coul in ((EX3_R_VIOLET, "cViolet"), (EX3_R_ROUGE, "cRouge")):
        e = (y_haut - y_bas) * math.tan(math.radians(float(r_)))
        sx = xi + e
        t.append(rf"\draw[{coul}, line width=1.1pt] ({f2(xi)},{f2(y_haut)}) -- ({f2(sx)},{f2(y_bas)});")
        b = point(sx, y_bas, 2.0, -90 + EX3_I1)
        rayon(t, (sx, y_bas), b, coul, epais=1.1)
        sorties.append(sx)
    sx = sorties[1]
    normale(t, sx, y_bas, 0.0, 1.0)
    arc(t, sx, y_bas, 0.75, -90, -90 + EX3_I1, VERT)
    p = point(sx, y_bas, 1.15, -90 + EX3_I1 / 2)
    etiq(t, p[0], p[1], f"${EX3_I1}°$", coul=VERT)
    etiq(t, 8.3, y_bas + 0.12, "lame à faces parallèles", ancre="south east", coul=GRIS)
    fin_ = point(sx, y_bas, 2.0, -90 + EX3_I1)
    etiq(t, fin_[0] + 0.12, fin_[1], "rouge et violet", ancre="west", coul=GRIS)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la table de réfraction de Ptolémée
# ---------------------------------------------------------------------------
def ex4_enonce():
    """Le disque gradué de Ptolémée, à moitié plongé dans l'eau ; un rayon et sa réfraction (40° → 29°, ligne de la table)."""
    t = debut()
    x0, y0, r = 3.6, 2.8, 2.3
    t.append(rf"\fill[cEau] ({f2(x0 - 3.3)},{f2(y0 - 2.75)}) rectangle ({f2(x0 + 3.3)},{f2(y0)});")
    t.append(rf"\draw[otInk!70, line width=0.7pt] ({f2(x0 - 3.3)},{f2(y0)}) -- ({f2(x0 - 3.3)},{f2(y0 - 2.75)}) -- ({f2(x0 + 3.3)},{f2(y0 - 2.75)}) -- ({f2(x0 + 3.3)},{f2(y0)});")
    t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0 - 3.3)},{f2(y0)}) -- ({f2(x0 + 3.3)},{f2(y0)});")
    disque(t, x0, y0, r, coul="cBronze")
    normale(t, x0, y0, r, r)
    i1, i2 = 40, EX4_TAB[40]
    a = point(x0, y0, r, 90 + i1)
    b = point(x0, y0, r, -90 + float(i2))
    rayon(t, a, (x0, y0), "cRayon")
    rayon(t, (x0, y0), b, "cRayon")
    angle_note(t, x0, y0, 0.9, 90, 90 + i1, r"$i_1$", r_txt=1.27)
    angle_note(t, x0, y0, 1.05, -90, -90 + float(i2), r"$i_2$", r_txt=1.42)
    etiq(t, x0 - 3.2, y0 + 0.1, "air", ancre="south west", coul=GRIS)
    etiq(t, x0 - 3.2, y0 - 2.65, "eau", ancre="south west", coul=GRIS)
    etiq(t, x0 + 2.45, y0 + 1.3, "disque gradué", ancre="west", coul=GRIS)
    return fin(t)


def ex4_axes(t, ox, oy, ymax=60):
    g = float(EX4_G)
    t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(ox)},{f2(oy)}) -- ({f2(ox + g * 92)},{f2(oy)});")
    t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(ox)},{f2(oy)}) -- ({f2(ox)},{f2(oy + g * (ymax + 4))});")
    for a in range(10, 91, 10):
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(ox + g * a)},{f2(oy)}) -- ({f2(ox + g * a)},{f2(oy - 0.1)});")
        etiq(t, ox + g * a, oy - 0.14, f"${a}$", ancre="north", police=PETIT)
    for a in range(10, ymax + 1, 10):
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(ox)},{f2(oy + g * a)}) -- ({f2(ox - 0.1)},{f2(oy + g * a)});")
        etiq(t, ox - 0.14, oy + g * a, f"${a}$", ancre="east", police=PETIT)
    etiq(t, ox + g * 92, oy + 0.1, r"$i_1$ (°)", ancre="south east")
    etiq(t, ox + 0.12, oy + g * (ymax + 4), r"$i_2$ (°)", ancre="north west")


def ex4_points(t, ox, oy, coul="cRayon"):
    g = float(EX4_G)
    for a, b in EX4_TABLE:
        t.append(rf"\fill[{coul}] ({f2(ox + g * a)},{f2(oy + g * float(b))}) circle (0.07);")


def ex4_courbe(t, ox, oy):
    g = float(EX4_G)
    pts = " -- ".join(f"({f2(ox + g * a / 2)},{f2(oy + g * refraction(a / 2, N_AIR, EX4_N_EAU))})" for a in range(0, 181))
    t.append(rf"\draw[{VERT}, line width=1.1pt] {pts};")


def ex4_corrige(qn):
    t = debut()
    ox, oy, g = 0.9, 0.7, float(EX4_G)
    if qn == 1:
        ex4_axes(t, ox, oy, ymax=70)
        a0, b0 = EX4_TABLE[0]
        pente = b0 / a0
        t.append(rf"\draw[otOrange, line width=1.0pt, dash pattern=on 4pt off 2pt] ({f2(ox)},{f2(oy)}) -- ({f2(ox + g * 80)},{f2(oy + g * float(pente * 80))});")
        ex4_points(t, ox, oy)
        etiq(t, ox + g * 80 - 0.12, oy + g * float(pente * 80), rf"si proportionnel : ${dec(pente * 80, 0)}°$", ancre="east", coul=ORANGE_TXT)
        etiq(t, ox + g * 80 + 0.1, oy + g * float(EX4_TAB[80]) - 0.12, rf"table : ${dec(EX4_TAB[80], 0)}°$", ancre="north west", coul="cRayon")
    else:
        ex4_axes(t, ox, oy)
        ex4_courbe(t, ox, oy)
        ex4_points(t, ox, oy)
        a = EX4_Q2 if qn == 2 else EX4_Q3
        loi = EX4_I2_Q2 if qn == 2 else EX4_I2_Q3
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(ox + g * a)},{f2(oy)}) -- ({f2(ox + g * a)},{f2(oy + g * float(max(loi, EX4_TAB[a])))});")
        if qn == 2:
            etiq(t, ox + g * a - 0.15, oy + g * float(EX4_TAB[a]) + 0.2, rf"table : ${deg(EX4_TAB[a])}$", ancre="south east", coul="cRayon")
            etiq(t, ox + g * a + 0.15, oy + g * float(loi) - 0.05, rf"loi : ${deg(loi)}$", ancre="north west", coul=VERT)
        else:
            etiq(t, ox + g * a + 0.15, oy + g * float(EX4_TAB[a]) + 0.1, rf"table : ${dec(EX4_TAB[a], 0)}°$", ancre="west", coul="cRayon")
            etiq(t, ox + g * a + 0.15, oy + g * float(loi) - 0.15, rf"loi : ${deg(loi)}$", ancre="north west", coul=VERT)
        y1, y2 = oy + g * 64 + 1.0, oy + g * 64 + 0.5                  # légende au-dessus du graphique
        t.append(rf"\draw[{VERT}, line width=1.1pt] ({f2(ox + 0.3)},{f2(y1)}) -- ({f2(ox + 0.75)},{f2(y1)});")
        etiq(t, ox + 0.85, y1, r"loi de Snell-Descartes, $n = " + dec(EX4_N_EAU, 2) + "$", ancre="west", coul=VERT)
        t.append(rf"\fill[cRayon] ({f2(ox + 0.525)},{f2(y2)}) circle (0.07);")
        etiq(t, ox + 0.85, y2, "table de Ptolémée", ancre="west", coul="cRayon")
    return fin(t)


def ex4_ecarts():
    """Question 4 : écarts entre deux valeurs successives de i2 (0,45 cm par degré)."""
    t = debut()
    k = float(EX4_BARRE)
    ox, oy = 0.5, 0.9
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(ox)},{f2(oy)}) -- ({f2(ox + 0.85 * 8 + 0.2)},{f2(oy)});")
    for j, d in enumerate(EX4_DIFF):
        x = ox + 0.2 + 0.85 * j
        barre(t, x, oy, 0.55, d * k, "cRayon!45")
        etiq(t, x + 0.275, oy + float(d * k) + 0.06, f"${dec(d, 1) if d.denominator > 1 else dec(d, 0)}$", ancre="south", police=PETIT)
        etiq(t, x + 0.275, oy - 0.08, f"${10 * (j + 1)}°$", ancre="north", police=PETIT, coul=GRIS)
    etiq(t, ox + 0.85 * 8 + 0.2, oy - 0.5, r"ligne de la table : $i_1$", ancre="north east", coul=GRIS, police=PETIT)
    legende(t, 0.3, oy + float(EX4_DIFF[0] * k) + 1.25, [("otInk", r"écart entre deux valeurs successives de $i_2$ (en °)"),
                                                          (VERT, r"il diminue de $0{,}5°$ à chaque ligne")])
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Réfraction};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La sculpture de glace", r"Les verres de lunettes amincis", r"Les couleurs du lustre en cristal",
              r"Type bac : la table de Ptolémée"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0 = 7.3, 4.25
    t.append(rf"\fill[cGlace] ({f2(x0 - 1.2)},{f2(y0 - 0.95)}) rectangle ({f2(x0 + 1.2)},{f2(y0)});")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0 - 1.2)},{f2(y0)}) -- ({f2(x0 + 1.2)},{f2(y0)});")
    normale(t, x0, y0, 1.0, 0.95)
    a = point(x0, y0, 1.15, 90 + EX1_I1)
    b = point(x0, y0, 1.05, -90 + float(EX1_I2))
    rayon(t, a, (x0, y0), "cLaser", epais=1.1)
    rayon(t, (x0, y0), b, "cLaser", epais=1.1)
    return fin(t)


FIGURES = {
    "faisceau-laser-sur-la-glace": ex1_enonce(),
    "angle-d-incidence-55": ex1_corrige(1),
    "rayon-reflechi-55": ex1_corrige(2),
    "rayon-refracte-dans-la-glace": ex1_corrige(3),
    "lumiere-en-1-ns-air-et-glace": ex1_vitesse(),
    "mesure-sur-le-materiau-du-verre": ex2_enonce(),
    "sinus-lus-sur-un-cercle": ex2_cercle(),
    "droite-sin-i1-en-fonction-de-sin-i2": ex2_graphe(),
    "indices-des-verres-de-lunettes": ex2_indices(),
    "deux-verres-a-70": ex2_compare(),
    "lumiere-blanche-sur-une-pampille": ex3_enonce(),
    "rouge-et-violet-en-1-ns": ex3_vitesses(),
    "refraction-du-rouge": ex3_rouge(),
    "ecart-entre-rouge-et-violet": ex3_ecart(),
    "lame-a-faces-paralleles": ex3_lame(),
    "disque-gradue-de-ptolemee": ex4_enonce(),
    "angles-non-proportionnels": ex4_corrige(1),
    "table-et-loi-a-70": ex4_corrige(2),
    "table-et-loi-a-80": ex4_corrige(3),
    "ecarts-successifs-de-la-table": ex4_ecarts(),
    "carte-exercices-refraction": carte(),
}
