# -*- coding: utf-8 -*-
"""Figures de la page « Énergie mécanique : exercices corrigés (Première) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/energie-mecanique-premiere --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et relit les dessins : altitudes à l'échelle,
courbes d'énergie tracées point par point à partir du mouvement de la balle,
profil de la piste à l'échelle, barres d'énergie proportionnelles aux valeurs,
forces depuis leur point d'application, géométrie du trébuchet et trajectoire
parabolique du boulet.

La page a 4 exercices : ex1_* (le col du Tourmalet à vélo), ex2_* (la balle de
jonglage), ex3_* (la descente en bouée) et ex4_* (type bac : le trébuchet).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
import math

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
GRAND = r"\otRegular\fontsize{12}{14}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cCin}{HTML}{D9822B}
\definecolor{cPot}{HTML}{2F7FC1}
\definecolor{cMec}{HTML}{7B4FB3}
\definecolor{cDiss}{HTML}{9AA0A6}
\definecolor{cTerrain}{HTML}{CDBB94}
\definecolor{cRoute}{HTML}{4A4A4A}
\definecolor{cMer}{HTML}{8EC3EA}
\definecolor{cNeige}{HTML}{E4EEF7}
\definecolor{cTapis}{HTML}{4F8A5B}
\definecolor{cBouee}{HTML}{E8B923}
\definecolor{cFrott}{HTML}{C8372D}
\definecolor{cBois}{HTML}{8A5A2B}
\definecolor{cPierre}{HTML}{8C877D}
"""


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G = F(981, 100)                          # N/kg

# Exercice 1 : le col du Tourmalet
EX1_M = F(75)                            # kg, cycliste et vélo
EX1_ZV, EX1_ZC = F(715), F(2115)         # m, village et col
EX1_DUREE = F(100 * 60)                  # s, 1 h 40 min
EX1_EPPV = EX1_M * G * EX1_ZV            # ≈ 5,26 × 10⁵ J (origine : niveau de la mer)
EX1_EPPC = EX1_M * G * EX1_ZC            # ≈ 1,56 × 10⁶ J
EX1_DEPP = EX1_M * G * (EX1_ZC - EX1_ZV)   # ≈ 1,03 × 10⁶ J
EX1_P = EX1_DEPP / EX1_DUREE             # ≈ 172 W

# Exercice 2 : la balle de jonglage
EX2_M = F(120, 1000)                     # kg
EX2_Z0, EX2_V0 = F(100, 100), F(5)       # m, m/s : départ de la main, lancer vertical
EX2_EC0 = EX2_M * EX2_V0 ** 2 / 2        # 1,5 J
EX2_EPP0 = EX2_M * G * EX2_Z0            # ≈ 1,18 J
EX2_EM = EX2_EC0 + EX2_EPP0              # ≈ 2,68 J, lu 2,7 J sur le graphique
EX2_LU = F(27, 10)                       # J, lecture de E_m
EX2_ZR = F(80, 100)                      # m, la balle est rattrapée plus bas
EX2_DUREE = F(1)                         # s, durée enregistrée

# Exercice 3 : la descente en bouée
EX3_M = F(40)                            # kg
EX3_H, EX3_L, EX3_BC = F(12), F(60), F(20)   # m : dénivelé, longueur de la pente, tapis
EX3_VB = F(9)                            # m/s, mesurée en B
EX3_EMA = EX3_M * G * EX3_H              # ≈ 4,71 × 10³ J
EX3_EMB = EX3_M * EX3_VB ** 2 / 2        # 1,62 × 10³ J
EX3_DISS = EX3_EMA - EX3_EMB             # ≈ 3,09 × 10³ J
EX3_F = EX3_EMB / EX3_BC                 # 81 N

# Exercice 4 : le trébuchet
EX4_MC, EX4_HC = F(2000), F(4)           # kg, m
EX4_M, EX4_ZL, EX4_VL = F(20), F(12), F(40)   # kg, m, m/s
EX4_ANGLE = 45                           # degrés au-dessus de l'horizontale
EX4_CEDE = EX4_MC * G * EX4_HC           # ≈ 7,85 × 10⁴ J
EX4_ECL = EX4_M * EX4_VL ** 2 / 2        # 16 000 J
EX4_EPPL = EX4_M * G * EX4_ZL            # 2 354,4 J
EX4_EML = EX4_ECL + EX4_EPPL             # 18 354,4 J
EX4_VS2 = EX4_VL ** 2 / 2                # v_S² = v_L² cos² 45° = 800 m²/s²
EX4_ECS = EX4_M * EX4_VS2 / 2            # 8 000 J
EX4_ZS = (EX4_EML - EX4_ECS) / (EX4_M * G)   # ≈ 52,8 m
EX4_VI = math.sqrt(2 * float(EX4_EML / EX4_M))   # ≈ 42,8 m/s


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}92 ; 1\\,040."""
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    s = f"{q}"
    signe = ""
    if s.startswith("-"):
        signe, s = "-", s[1:]
    ent, _, frac = s.partition(".")
    groupes = []
    while len(ent) > 3 and ent.isdigit():
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + groupes)
    return signe + ent + ("{,}" + frac if frac else "")


def grad(v, d):
    """Graduation : 0 sans décimale, les autres avec d décimales."""
    return "$0$" if v == 0 else f"${dec(v, d)}$"


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


FLECHE = "-{Stealth[length=2.2mm, width=1.8mm]}"
PETITE = "-{Stealth[length=1.6mm, width=1.4mm]}"
DOUBLE = "{Stealth[length=1.6mm, width=1.4mm]}-{Stealth[length=1.6mm, width=1.4mm]}"


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9, pointe=FLECHE):
    t.append(rf"\draw[{coul}, line width={epais}pt, {pointe}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def renvoi(t, a, b, texte, ancre, coul=GRIS, police=PETIT):
    """Trait de rappel de a (le texte) vers b (l'objet désigné), terminé par un point."""
    trait(t, a, b, coul, 0.6)
    t.append(rf"\fill[{coul}] ({f2(b[0])},{f2(b[1])}) circle (0.04);")
    etiq(t, a[0], a[1], texte, ancre=ancre, coul="otInk", police=police)


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def point(t, x, y, coul, r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def courbe(t, pts, coul, epais=1.3):
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + "};")


def cote(t, a, b, texte, coul=VERT, ancre="south", dx=0.0, dy=0.06, police=TXT):
    t.append(rf"\draw[{coul}, line width=0.6pt, {DOUBLE}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police)


def decale(t, dx, dy):
    t.append(rf"\begin{{scope}}[shift={{({f2(dx)},{f2(dy)})}}]")


def fin_decale(t):
    t.append(r"\end{scope}")


def pas_de(a, b, n):
    return [float(a) + (float(b) - float(a)) * i / n for i in range(n + 1)]


class Graphe:
    """Repère de x0 à x1 (lx cm) et de y0 à y1 (ly cm), coin bas gauche en (0, 0) ; quadrillage,
    graduations écrites sous le cadre et à gauche."""
    def __init__(self, t, x0, x1, y0, y1, lx, ly, xpas, ypas, xgrad, xd, xnom, ynom, ygrad=None, yd=0):
        self.t, self.x0, self.x1, self.y0, self.y1 = t, F(x0), F(x1), F(y0), F(y1)
        self.sx, self.sy = lx / float(self.x1 - self.x0), ly / float(self.y1 - self.y0)
        self.lx, self.ly = lx, ly
        k = 0
        while self.x0 + k * xpas <= self.x1:
            x = self.X(self.x0 + k * xpas)
            t.append(rf"\draw[otRule, line width=0.4pt] ({f2(x)},0) -- ({f2(x)},{f2(ly)});")
            k += 1
        k = 0
        while self.y0 + k * ypas <= self.y1:
            y = self.Y(self.y0 + k * ypas)
            t.append(rf"\draw[otRule, line width=0.4pt] (0,{f2(y)}) -- ({f2(lx)},{f2(y)});")
            k += 1
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(ly + 0.35)});")
        k = 0
        while self.x0 + k * xgrad <= self.x1:
            etiq(t, self.X(self.x0 + k * xgrad), -0.08, grad(self.x0 + k * xgrad, xd), ancre="north", coul=GRIS, police=PETIT)
            k += 1
        if ygrad:
            k = 0
            while self.y0 + k * ygrad <= self.y1:
                etiq(t, -0.08, self.Y(self.y0 + k * ygrad), grad(self.y0 + k * ygrad, yd), ancre="east", coul=GRIS, police=PETIT)
                k += 1
        etiq(t, lx + 0.42, 0, xnom, ancre="west", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - float(self.x0)) * self.sx

    def Y(self, w):
        return (float(w) - float(self.y0)) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


def barre(t, x, y0, h, larg, coul, bord="otInk!70"):
    """Barre d'énergie verticale de hauteur h (cm), posée en (x, y0), de largeur larg."""
    if h > 0:
        rect(t, (x - larg / 2, y0), (x + larg / 2, y0 + h), coul, bord=bord, epais=0.6)


# ---------------------------------------------------------------------------
# Exercice 1 : le col du Tourmalet
# ---------------------------------------------------------------------------
KZ = 0.0018                              # cm de dessin par mètre d'altitude
XV, XC = 1.7, 6.6                        # abscisses (cm) du village et du col : dessin sans échelle horizontale


def z_route(x):
    """Altitude (m) de la route entre V et C : montée régulière, plus raide au milieu."""
    u = (x - XV) / (XC - XV)
    return float(EX1_ZV) + float(EX1_ZC - EX1_ZV) * (u - 0.55 * math.sin(2 * math.pi * u) / (2 * math.pi))


def relief(t):
    """Relief vu de profil : vallée du village, route jusqu'au col, autre versant ; fond au niveau de la mer."""
    pts = [(0.35, float(EX1_ZV) * KZ), (XV, float(EX1_ZV) * KZ)]
    pts += [(x, z_route(x) * KZ) for x in pas_de(XV, XC, 80)[1:]]
    pts += [(XC + 0.45, 1750 * KZ), (XC + 0.9, 1300 * KZ)]
    t.append(r"\fill[cTerrain!45] (0.35,0) -- " + " -- ".join(f"({f2(a)},{f2(b)})" for a, b in pts) + rf" -- ({f2(XC + 0.9)},0) -- cycle;")
    courbe(t, pts[:2], "otInk!45", 0.8)
    courbe(t, pts[-3:], "otInk!45", 0.8)
    courbe(t, [(x, z_route(x) * KZ) for x in pas_de(XV, XC, 80)], "cRoute", 1.6)
    t.append(rf"\draw[cMer, line width=1.4pt] (0,0) -- ({f2(XC + 1.1)},0);")


def axe_altitudes(t, x=0.0, nom="altitude (m)", z0=0, graduations=range(0, 2501, 500)):
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] ({f2(x)},0) -- ({f2(x)},{f2(2500 * KZ + 0.45)});")
    for z in graduations:
        y = (z + z0) * KZ
        trait(t, (x - 0.06, y), (x + 0.06, y), GRIS, 0.6)
        etiq(t, x - 0.1, y, f"${dec(z, 0)}$", ancre="east", coul=GRIS, police=PETIT)
    if nom:
        etiq(t, x + 0.1, 2500 * KZ + 0.45, nom, ancre="west", coul=GRIS, police=PETIT)


def points_vc(t, avec_altitudes=True, x_village=0.4, dy_village=-0.08):
    yv, yc = float(EX1_ZV) * KZ, float(EX1_ZC) * KZ
    pointille(t, (0, yv), (XV, yv))
    pointille(t, (0, yc), (XC, yc))
    point(t, XV, yv, NAVY, 0.07)
    point(t, XC, yc, NAVY, 0.07)
    etiq(t, XV, yv + 0.12, "V", ancre="south", coul=NAVY, police=TXT)
    etiq(t, XC, yc + 0.12, "C", ancre="south", coul=NAVY, police=TXT)
    if avec_altitudes:
        etiq(t, x_village, yv + dy_village, r"village, $715$ m", ancre="north west", coul=GRIS, police=PETIT)
        etiq(t, 0.35, yc + 0.06, r"col du Tourmalet, $2\,115$ m", ancre="south west", coul=GRIS, police=PETIT)


def ex1_enonce():
    t = debut()
    relief(t)
    axe_altitudes(t)
    points_vc(t)
    etiq(t, XC + 1.1, -0.08, "niveau de la mer", ancre="north east", coul=GRIS, police=PETIT)
    etiq(t, XC + 1.1, -0.5, "dessin sans échelle horizontale", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_mer():
    t = debut()
    relief(t)
    axe_altitudes(t)
    points_vc(t, x_village=XV + 0.1, dy_village=-0.12)
    yv, yc = float(EX1_ZV) * KZ, float(EX1_ZC) * KZ
    cote(t, (XV, 0), (XV, yv), r"$E_{pp}(V) \approx 5{,}26 \times 10^{5}$ J", ancre="west", dx=0.1, dy=-0.2, police=PETIT)
    cote(t, (XC, 0), (XC, yc), r"$E_{pp}(C) \approx 1{,}56 \times 10^{6}$ J", ancre="east", dx=-0.12, dy=-0.4, police=PETIT)
    etiq(t, XC + 1.1, -0.08, r"origine : niveau de la mer, $E_{pp} = 0$", ancre="north east", coul=VERT, police=PETIT)
    return fin(t)


XA1, XA2 = 2.6, 5.6                      # abscisses (cm) des deux axes : origine au niveau de la mer, origine au village


def ex1_origines():
    t = debut()
    yv, yc = float(EX1_ZV) * KZ, float(EX1_ZC) * KZ
    haut = 2500 * KZ + 0.45
    t.append(rf"\draw[cMer, line width=1.4pt] ({f2(XA1)},0) -- ({f2(XA2 + 0.3)},0);")
    axe_altitudes(t, x=XA1, nom=None)
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] ({f2(XA2)},{f2(yv)}) -- ({f2(XA2)},{f2(haut)});")
    for z in (0, 500, 1000):
        y = yv + z * KZ
        trait(t, (XA2 - 0.06, y), (XA2 + 0.06, y), GRIS, 0.6)
        etiq(t, XA2 + 0.1, y, f"${dec(z, 0)}$", ancre="west", coul=GRIS, police=PETIT)
    for x, titre in ((XA1, r"altitude (m)\\depuis la mer"), (XA2, r"altitude (m)\\depuis le village")):
        etiq(t, x, haut + 0.1, titre, ancre="south", coul=GRIS, police=PETIT, extra=", align=center")
    for y, nom in ((yv, "V"), (yc, "C")):
        pointille(t, (XA1, y), (XA2, y))
        point(t, XA1, y, NAVY, 0.07)
        point(t, XA2, y, NAVY, 0.07)
        etiq(t, XA1 + 0.45, y + 0.05, nom, ancre="south", coul=NAVY, police=TXT)
    cote(t, (XA1 + 1.5, yv), (XA1 + 1.5, yc), r"$1\,400$ m", coul=VERT, ancre="west", dx=0.08, dy=0, police=PETIT)
    # tableau des valeurs, une colonne sous chaque axe
    etiq(t, XA1, -0.5, "origine : la mer", ancre="center", coul=GRIS, police=PETIT)
    etiq(t, XA2, -0.5, "origine : le village", ancre="center", coul=GRIS, police=PETIT)
    lignes = ((r"$E_{pp}(V)$", r"$\approx 5{,}26 \times 10^{5}$ J", r"$0$", "otInk"),
              (r"$E_{pp}(C)$", r"$\approx 1{,}56 \times 10^{6}$ J", r"$\approx 1{,}03 \times 10^{6}$ J", "otInk"),
              (r"$\Delta E_{pp}$", r"$\approx 1{,}03 \times 10^{6}$ J", r"$\approx 1{,}03 \times 10^{6}$ J", VERT))
    for k, (nom, v1, v2, coul) in enumerate(lignes):
        y = -0.95 - 0.45 * k
        etiq(t, 0.0, y, nom, ancre="west", coul=coul, police=PETIT)
        etiq(t, XA1, y, v1, ancre="center", coul=coul, police=PETIT)
        etiq(t, XA2, y, v2, ancre="center", coul=coul, police=PETIT)
    return fin(t)


# montée schématique (le travail du poids ne dépend que des altitudes)
TV, TC = (0.6, 0.7), (6.2, 3.3)


def ex1_travail():
    t = debut()
    trait(t, (TV[0] - 0.4, TV[1] - 0.1), TV, "otInk!45", 0.8)
    courbe(t, [(TV[0] + (TC[0] - TV[0]) * u, TV[1] + (TC[1] - TV[1]) * (u - 0.55 * math.sin(2 * math.pi * u) / (2 * math.pi)))
               for u in pas_de(0, 1, 60)], "cRoute", 1.6)
    point(t, *TV, NAVY, 0.07)
    point(t, *TC, NAVY, 0.07)
    etiq(t, TV[0] - 0.12, TV[1] + 0.1, "V", ancre="south east", coul=NAVY, police=TXT)
    etiq(t, TC[0], TC[1] + 0.12, "C", ancre="south", coul=NAVY, police=TXT)
    fleche(t, TV, TC, NAVY, 1.0)
    etiq(t, 3.1, 2.25, r"déplacement de V vers C", ancre="south east", coul=NAVY, police=PETIT)
    fleche(t, TV, (TV[0], TV[1] - 1.3), "otInk", 1.2)
    etiq(t, TV[0] + 0.1, TV[1] - 1.0, r"$\vec{P}$, appliqué en $G$", ancre="west", coul="otInk", police=PETIT)
    a0, a1 = -90.0, math.degrees(math.atan2(TC[1] - TV[1], TC[0] - TV[0]))
    t.append(rf"\draw[{VERT}, line width=0.7pt] ({f2(TV[0] + 0.55 * math.cos(math.radians(a0)))},{f2(TV[1] + 0.55 * math.sin(math.radians(a0)))}) "
             rf"arc[start angle={a0:.1f}, end angle={a1:.1f}, radius=0.55];")
    etiq(t, TV[0] + 0.62, TV[1] - 0.45, r"angle supérieur à $90°$", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 0.0, -1.05, r"$W_{VC}(\vec{P}) = m\,g\,(z_V - z_C) \approx -1{,}03 \times 10^{6}$ J : travail résistant", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


KE1 = 2.4e-6                             # cm de barre par joule


def ex1_puissance():
    t = debut()
    h = float(EX1_DEPP) * KE1
    t.append(r"\draw[otMuted, line width=0.7pt] (0.2,0) -- (4.6,0);")
    trait(t, (0.75, 0.0), (1.65, 0.0), "cPot", 1.6)
    barre(t, 3.2, 0, h, 0.9, "cPot!70")
    etiq(t, 1.2, -0.08, "au village", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 3.2, -0.08, "au col", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 1.2, 0.08, r"$E_{pp} = 0$", ancre="south", coul="cPot", police=PETIT)
    etiq(t, 3.75, h / 2, r"$E_{pp} \approx 1{,}03 \times 10^{6}$ J", ancre="west", coul="cPot", police=PETIT)
    etiq(t, 0.0, h + 0.45, r"origine de l’énergie potentielle au village", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.0, -0.6, r"même vitesse au départ et à l’arrivée : $\Delta E_c = 0$", ancre="north west", coul=GRIS, police=PETIT)
    etiq(t, 0.0, -1.05, r"énergie à fournir : au moins $1{,}03 \times 10^{6}$ J en $6\,000$ s", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0.0, -1.5, r"$P \geq \dfrac{1{,}03 \times 10^{6}}{6\,000} \approx 172$ W", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la balle de jonglage
# ---------------------------------------------------------------------------
def z_balle(t_):
    return float(EX2_Z0) + float(EX2_V0) * t_ - float(G) * t_ ** 2 / 2


def ec_balle(t_):
    return float(EX2_M) * (float(EX2_V0) - float(G) * t_) ** 2 / 2


def epp_balle(t_):
    return float(EX2_M) * float(G) * z_balle(t_)


T_SOMMET = float(EX2_V0 / G)


def graphe_energies(t):
    return Graphe(t, 0, 1, 0, 3, 6.2, 4.2, F(1, 10), F(1, 10), F(2, 10), 1, "$t$ (s)", "énergie (J)", ygrad=F(5, 10), yd=1)


T_ETIQ = F(15, 100)                      # instant où les courbes b et c sont nommées


def trois_courbes(t, g):
    ts = pas_de(0, EX2_DUREE, 200)
    courbe(t, [g.P(x, float(EX2_EM)) for x in (0, float(EX2_DUREE))], "cMec", 1.4)
    courbe(t, [g.P(x, epp_balle(x)) for x in ts], "cPot", 1.4)
    courbe(t, [g.P(x, ec_balle(x)) for x in ts], "cCin", 1.4)


def noms_courbes(t, g, a, b, c, coul_a="otInk", coul_b="otInk", coul_c="otInk"):
    """a au-dessus de la droite E_m ; b sous la courbe E_pp, qui monte ; c au-dessus de la courbe E_c, qui descend."""
    etiq(t, g.X(F(88, 100)), g.Y(EX2_EM) + 0.08, a, ancre="south", coul=coul_a, police=TXT, extra=", fill=white")
    etiq(t, g.X(T_ETIQ) + 0.08, g.Y(epp_balle(float(T_ETIQ))) - 0.18, b, ancre="north west", coul=coul_b, police=TXT, extra=", fill=white")
    etiq(t, g.X(T_ETIQ) + 0.08, g.Y(ec_balle(float(T_ETIQ))) + 0.15, c, ancre="south west", coul=coul_c, police=TXT, extra=", fill=white")


def ex2_enonce():
    t = debut()
    g = graphe_energies(t)
    trois_courbes(t, g)
    noms_courbes(t, g, "a", "b", "c")
    return fin(t)


def ex2_courbes():
    t = debut()
    g = graphe_energies(t)
    trois_courbes(t, g)
    pointille(t, g.P(T_SOMMET, 0), g.P(T_SOMMET, float(EX2_EM)))
    point(t, *g.P(T_SOMMET, 0), VERT, 0.06)
    noms_courbes(t, g, "a", "b", "c", "cMec", "cPot", "cCin")
    # légende sous le repère : rien d'écrit dans le quadrillage, sinon les trois lettres
    etiq(t, g.X(T_SOMMET), -0.5, r"sommet : $E_c = 0$", ancre="north", coul=VERT, police=PETIT)
    for k, (texte, coul) in enumerate(((r"a : $E_m$, la somme des deux autres", "cMec"),
                                       (r"b : $E_{pp}$, maximale au sommet", "cPot"),
                                       (r"c : $E_c$, nulle au sommet", "cCin"))):
        etiq(t, -0.6, -1.0 - 0.42 * k, texte, ancre="north west", coul=coul, police=TXT)
    return fin(t)


def ex2_vitesse():
    t = debut()
    g = graphe_energies(t)
    trois_courbes(t, g)
    point(t, *g.P(0, EX2_EC0), VERT, 0.07)
    etiq(t, g.lx + 0.12, g.Y(EX2_EM), r"$E_m \approx 2{,}7$ J", ancre="west", coul=VERT, police=PETIT)
    etiq(t, -0.6, -0.55, r"lecture à $t = 0$ : $E_c(0) = 1{,}5$ J ; $E_m$ reste constante", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, -0.6, -1.05, r"$v_0 = \sqrt{\dfrac{2\,E_c(0)}{m}} = \sqrt{\dfrac{2 \times 1{,}5}{0{,}120}} = 5{,}0$ m/s", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


KB = 1.5                                 # cm de dessin par mètre d'altitude (balle)


def scene_balle(t, z_main, main=True):
    t.append(r"\fill[cTerrain!45] (-0.2,-0.18) rectangle (3.6,0);")
    t.append(r"\draw[otInk!70, line width=1.1pt] (-0.2,0) -- (3.6,0);")
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(2.5 * KB + 0.4)});")
    for z in (0, F(5, 10), 1, F(15, 10), 2, F(25, 10)):
        trait(t, (-0.06, float(z) * KB), (0.06, float(z) * KB), GRIS, 0.6)
        etiq(t, -0.1, float(z) * KB, grad(z, 1), ancre="east", coul=GRIS, police=PETIT)
    etiq(t, 0.12, 2.5 * KB + 0.4, "$z$ (m)", ancre="west", coul=GRIS, police=PETIT)
    xm = 1.4
    if main:
        rect(t, (xm - 0.3, float(z_main) * KB - 0.22), (xm + 0.3, float(z_main) * KB - 0.1), "cTerrain", bord="otInk!70", epais=0.6)
        etiq(t, xm + 0.36, float(z_main) * KB - 0.16, rf"main, à ${dec(z_main, 2)}$ m", ancre="west", coul=GRIS, police=PETIT)
    return xm


def balle(t, x, z, coul="cCin"):
    t.append(rf"\draw[otInk!80, line width=0.5pt, fill={coul}] ({f2(x)},{f2(float(z) * KB)}) circle (0.09);")


def ex2_sommet():
    t = debut()
    xm = scene_balle(t, EX2_Z0)
    zmax = float(EX2_EM / (EX2_M * G))
    pointille(t, (xm, float(EX2_Z0) * KB), (xm, zmax * KB - 0.1))
    balle(t, xm, EX2_Z0)
    balle(t, xm, zmax)
    pointille(t, (0, zmax * KB), (xm - 0.1, zmax * KB))
    etiq(t, xm + 0.18, zmax * KB + 0.04, r"sommet : $z_{\max} \approx 2{,}3$ m", ancre="south west", coul=VERT, police=PETIT)
    etiq(t, xm + 0.18, zmax * KB - 0.04, r"$E_c = 0$ et $E_{pp} = E_m \approx 2{,}7$ J", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


KEB = 0.9                                # cm de barre par joule (balle)


KVB = 0.13                               # cm de flèche par m/s (balle)


def ex2_rattrapee():
    t = debut()
    xm = scene_balle(t, EX2_ZR, main=False)
    zr = float(EX2_ZR) * KB
    pointille(t, (0, zr), (xm - 0.1, zr))
    balle(t, xm, EX2_ZR)
    epp = float(EX2_M * G * EX2_ZR)
    ec = float(EX2_LU) - 0.94
    v = math.sqrt(2 * ec / float(EX2_M))
    fleche(t, (xm, zr), (xm, zr - v * KVB), VERT, 1.1)
    etiq(t, xm + 0.12, zr - v * KVB / 2 - 0.05, r"$\vec{v}$ : $v \approx 5{,}4$ m/s", ancre="west", coul=VERT, police=PETIT)
    etiq(t, xm + 0.15, zr + 0.06, r"rattrapée à $0{,}80$ m", ancre="south west", coul=GRIS, police=PETIT)
    xb = 5.0
    t.append(r"\draw[otMuted, line width=0.7pt] (4.4,0) -- (5.6,0);")
    barre(t, xb, 0, ec * KEB, 0.7, "cCin!70")
    barre(t, xb, ec * KEB, epp * KEB, 0.7, "cPot!70")
    etiq(t, xb + 0.42, ec * KEB / 2, r"$E_c = 1{,}76$ J", ancre="west", coul="cCin", police=PETIT)
    etiq(t, xb + 0.42, ec * KEB + epp * KEB / 2, r"$E_{pp} \approx 0{,}94$ J", ancre="west", coul="cPot", police=PETIT)
    etiq(t, xb, (epp + ec) * KEB + 0.05, r"$E_m \approx 2{,}7$ J", ancre="south", coul="cMec", police=PETIT)
    etiq(t, xb, -0.08, r"à $0{,}80$ m", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la descente en bouée
# ---------------------------------------------------------------------------
K3 = 0.08                                # cm de dessin par mètre (à l'échelle)
XB3 = math.sqrt(float(EX3_L ** 2 - EX3_H ** 2))   # m, longueur horizontale de la pente


def piste(t, bouee_en_a=False):
    xa, ya = 0.0, float(EX3_H) * K3
    xb, xc = XB3 * K3, (XB3 + float(EX3_BC)) * K3
    t.append(rf"\fill[cNeige] ({f2(xa - 0.5)},-0.35) -- ({f2(xa - 0.5)},{f2(ya)}) -- ({f2(xa)},{f2(ya)}) -- ({f2(xb)},0) -- ({f2(xc + 0.6)},0) "
             rf"-- ({f2(xc + 0.6)},-0.35) -- cycle;")
    t.append(rf"\draw[otInk!75, line width=1.0pt] ({f2(xa - 0.5)},{f2(ya)}) -- ({f2(xa)},{f2(ya)}) -- ({f2(xb)},0) -- ({f2(xc + 0.6)},0);")
    t.append(rf"\draw[cTapis, line width=2.4pt] ({f2(xb)},-0.03) -- ({f2(xc)},-0.03);")
    for x, y, nom in ((xa, ya, "A"), (xb, 0, "B"), (xc, 0, "C")):
        point(t, x, y, NAVY, 0.06)
    if bouee_en_a:                       # la bouée cache le dessus de A : lettre à gauche
        etiq(t, xa - 0.3, ya + 0.22, "A", ancre="east", coul=NAVY, police=TXT)
    else:
        etiq(t, xa, ya + 0.1, "A", ancre="south", coul=NAVY, police=TXT)
    etiq(t, xb, -0.1, "B", ancre="north", coul=NAVY, police=TXT)
    etiq(t, xc, -0.1, "C", ancre="north", coul=NAVY, police=TXT)
    return xa, ya, xb, xc


def bouee(t, x, y, coul="cBouee"):
    t.append(rf"\draw[otInk!80, line width=0.6pt, fill={coul}] ({f2(x)},{f2(y + 0.11)}) ellipse (0.24 and 0.11);")
    t.append(rf"\fill[otInk!70] ({f2(x)},{f2(y + 0.34)}) circle (0.08);")


def ex3_enonce():
    t = debut()
    xa, ya, xb, xc = piste(t, bouee_en_a=True)
    bouee(t, xa, ya)
    pointille(t, (xb, 0), (-0.9, 0))
    cote(t, (-0.75, 0), (-0.75, ya), "$12{,}0$ m", coul=GRIS, ancre="east", dx=-0.08, dy=0, police=PETIT)
    ang = math.degrees(math.atan2(-ya, xb - xa))
    xm, ym = (xa + xb) / 2, ya / 2
    etiq(t, xm + 0.2 * math.sin(math.radians(-ang)), ym + 0.2 * math.cos(math.radians(ang)), "pente : $60{,}0$ m", ancre="south",
         coul=GRIS, police=PETIT, extra=f", rotate={ang:.2f}")
    cote(t, (xb, -0.55), (xc, -0.55), "$20{,}0$ m", coul=GRIS, ancre="north", dy=-0.06, police=PETIT)
    etiq(t, (xb + xc) / 2, 0.08, "tapis", ancre="south", coul="cTapis", police=PETIT)
    rect(t, (xb - 0.12, 0.62), (xb + 0.12, 0.8), "otNavy!30", bord="otNavy", epais=0.6)
    trait(t, (xb, 0.0), (xb, 0.62), "otInk!60", 0.7)
    etiq(t, xb + 0.18, 0.71, "radar", ancre="west", coul=NAVY, police=PETIT)
    return fin(t)


def ex3_depart():
    t = debut()
    xa, ya, xb, xc = piste(t, bouee_en_a=True)
    bouee(t, xa, ya)
    pointille(t, (xb, 0), (-0.9, 0))
    cote(t, (-0.75, 0), (-0.75, ya), "$12{,}0$ m", coul=GRIS, ancre="east", dx=-0.08, dy=0, police=PETIT)
    etiq(t, xc + 0.6, 0.08, r"origine : $E_{pp} = 0$", ancre="south east", coul=VERT, police=PETIT)
    etiq(t, xa + 0.35, ya + 0.62, r"$E_c(A) = 0$", ancre="west", coul=VERT, police=PETIT)
    etiq(t, xa + 0.35, ya + 0.27, r"$E_m(A) = E_{pp}(A) \approx 4{,}71 \times 10^{3}$ J", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


KV3 = 0.15                               # cm de flèche par m/s


def ex3_vitesse():
    t = debut()
    xa, ya, xb, xc = piste(t)
    v_theo = math.sqrt(2 * float(G * EX3_H))
    for y, v, coul, texte in ((1.75, v_theo, VERT, r"sans frottements : $15{,}3$ m/s"), (1.3, float(EX3_VB), "otInk", r"mesurée : $9{,}0$ m/s")):
        fleche(t, (xb, y), (xb + v * KV3, y), coul, 1.2)
        etiq(t, xb - 0.12, y, texte, ancre="east", coul=coul, police=PETIT)
    pointille(t, (xb, 0.0), (xb, 1.75))
    fleche(t, (0.0, -0.75), (5 * KV3, -0.75), GRIS, 0.8, PETITE)
    etiq(t, 5 * KV3 + 0.1, -0.75, "échelle : $5$ m/s", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


KE3 = 0.0006                             # cm de barre par joule


def ex3_dissipee():
    t = debut()
    t.append(r"\draw[otMuted, line width=0.7pt] (0,0) -- (5.4,0);")
    ha, hb, hd = float(EX3_EMA) * KE3, float(EX3_EMB) * KE3, float(EX3_DISS) * KE3
    barre(t, 1.0, 0, ha, 0.9, "cPot!70")
    barre(t, 3.0, 0, hb, 0.9, "cCin!70")
    barre(t, 3.0, hb, hd, 0.9, "cDiss!35", bord="cDiss")
    etiq(t, 1.0, -0.08, "en A", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 3.0, -0.08, "en B", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 0.5, ha / 2, r"$E_m(A) \approx 4{,}71 \times 10^{3}$ J", ancre="east", coul="cPot", police=PETIT)
    etiq(t, 3.5, hb / 2, r"$E_m(B) = 1{,}62 \times 10^{3}$ J", ancre="west", coul="cCin", police=PETIT)
    etiq(t, 3.5, hb + hd / 2, r"dissipée : $3{,}09 \times 10^{3}$ J", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


KF3 = 0.006                              # cm de flèche par newton


def ex3_freinage():
    t = debut()
    xb, xc = 0.4, 0.4 + float(EX3_BC) * 0.3
    t.append(rf"\fill[cNeige] (0,-0.35) rectangle ({f2(xc + 0.5)},0);")
    t.append(rf"\draw[otInk!75, line width=1.0pt] (0,0) -- ({f2(xc + 0.5)},0);")
    t.append(rf"\draw[cTapis, line width=2.4pt] ({f2(xb)},-0.03) -- ({f2(xc)},-0.03);")
    for x, nom in ((xb, "B"), (xc, "C")):
        point(t, x, 0, NAVY, 0.06)
        etiq(t, x, -0.1, nom, ancre="north", coul=NAVY, police=TXT)
    xg = (xb + xc) / 2
    bouee(t, xg, 0)
    poids = float(EX3_M * G)
    gy = 0.22
    point(t, xg, gy, "otInk", 0.04)
    fleche(t, (xg, gy), (xg, gy - poids * KF3), "otInk", 1.1)
    etiq(t, xg + 0.08, gy - poids * KF3 + 0.15, r"$\vec{P}$", ancre="west", coul="otInk", police=PETIT)
    # réaction normale et frottement : appliqués au contact, sous la bouée
    fleche(t, (xg + 0.12, 0.0), (xg + 0.12, poids * KF3), NAVY, 1.1)
    etiq(t, xg + 0.2, poids * KF3 - 0.2, r"$\vec{R}$", ancre="west", coul=NAVY, police=PETIT)
    fleche(t, (xg - 0.12, 0.0), (xg - 0.12 - float(EX3_F) * KF3, 0.0), "cFrott", 1.3)
    etiq(t, xg - 0.17 - float(EX3_F) * KF3, 0.1, r"$\vec{f}$", ancre="south east", coul="cFrott", police=PETIT)
    fleche(t, (xg + 0.6, 1.0), (xg + 1.5, 1.0), GRIS, 0.9, PETITE)
    etiq(t, xg + 1.55, 1.0, "sens du mouvement", ancre="west", coul=GRIS, police=PETIT)
    for x in (xb, xc):
        pointille(t, (x, -0.5), (x, -2.52))
    cote(t, (xb, -2.45), (xc, -2.45), "$BC = 20{,}0$ m", coul=GRIS, ancre="north", dy=-0.06, police=PETIT)
    etiq(t, 0.0, -3.0, r"$f = \dfrac{1{,}62 \times 10^{3}}{20{,}0} = 81$ N", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le trébuchet
# ---------------------------------------------------------------------------
K4 = 0.36                                # cm de dessin par mètre
X04 = 8.0                                # décalage horizontal (m)
O4 = (0.0, 7.0)                          # axe du bras (m)
COURT, LONG = 2.5, 8.0                   # longueurs des deux côtés du bras (m)
SUSPENTE = 1.0                           # le centre de gravité du contrepoids pend 1,0 m sous l'extrémité courte
ANGLE_LACHER = 100.0                     # direction du côté long au lâcher (degrés)
ANGLE_DEPART = 180.0 + math.degrees(math.asin(float(EX4_HC) / COURT + math.sin(math.radians(ANGLE_LACHER + 180.0))))


def p4(x, y):
    return ((x + X04) * K4, y * K4)


def bras(angle_long):
    a = math.radians(angle_long)
    e = (O4[0] + LONG * math.cos(a), O4[1] + LONG * math.sin(a))
    s = (O4[0] - COURT * math.cos(a), O4[1] - COURT * math.sin(a))
    return e, s


def contrepoids(t, s, style="plein"):
    cx, cy = s[0], s[1] - SUSPENTE
    if style == "plein":
        trait(t, p4(*s), p4(cx, cy + 0.7), "otInk!80", 0.8)
        rect(t, p4(cx - 0.8, cy - 0.7), p4(cx + 0.8, cy + 0.7), "cPierre!70", bord="otInk!80", epais=0.7)
    else:
        trait(t, p4(*s), p4(cx, cy + 0.7), "otMuted", 0.6, ", dash pattern=on 2.5pt off 2pt")
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2.5pt off 2pt] {p4f(cx - 0.8, cy - 0.7)} rectangle {p4f(cx + 0.8, cy + 0.7)};")
    point(t, *p4(cx, cy), "otInk", 0.04)
    return cx, cy


def p4f(x, y):
    a, b = p4(x, y)
    return f"({f2(a)},{f2(b)})"


def point_lacher():
    e, _ = bras(ANGLE_LACHER)
    fronde = (e[1] - float(EX4_ZL)) / math.sin(math.radians(EX4_ANGLE))
    return e, (e[0] + fronde * math.cos(math.radians(-EX4_ANGLE)), float(EX4_ZL))


def trebuchet(t, avant=True):
    t.append(rf"\draw[otInk!70, line width=1.1pt] {p4f(-7.6, 0)} -- {p4f(8.4, 0)};")
    t.append(rf"\draw[cBois!80, line width=1.6pt] {p4f(-2.4, 0)} -- {p4f(*O4)} -- {p4f(2.4, 0)};")
    t.append(rf"\draw[cBois!80, line width=1.2pt] {p4f(-2.4 * 5 / 7, 2.0)} -- {p4f(2.4 * 5 / 7, 2.0)};")
    if avant:
        e0, s0 = bras(ANGLE_DEPART)
        t.append(rf"\draw[otMuted, line width=1.2pt, dash pattern=on 3pt off 2pt] {p4f(*e0)} -- {p4f(*s0)};")
        contrepoids(t, s0, "pointille")
    e1, s1 = bras(ANGLE_LACHER)
    t.append(rf"\draw[cBois, line width=2.2pt] {p4f(*e1)} -- {p4f(*s1)};")
    contrepoids(t, s1)
    point(t, *p4(*O4), "otInk", 0.07)
    return e1, s1


def longueur_fronde():
    e, L = point_lacher()
    return math.hypot(L[0] - e[0], L[1] - e[1])


def boulet_avant():
    """Avant le tir, le boulet repose au sol, la fronde tendue depuis l'extrémité du bras abaissé."""
    e0, _ = bras(ANGLE_DEPART)
    r = 0.1 / K4                         # rayon du boulet dessiné, en mètres
    return (e0[0] + math.sqrt(longueur_fronde() ** 2 - (e0[1] - r) ** 2), r)


def ex4_enonce():
    t = debut()
    e1, s1 = trebuchet(t)
    e, L = point_lacher()
    trait(t, p4(*e), p4(*L), "otInk!80", 0.7)
    t.append(rf"\draw[otInk!80, line width=0.5pt, fill=cPierre] {p4f(*L)} circle (0.1);")
    e0, s0 = bras(ANGLE_DEPART)
    b0 = boulet_avant()
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2.5pt off 2pt] {p4f(*e0)} -- {p4f(*b0)};")
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2.5pt off 2pt] {p4f(*b0)} circle (0.1);")
    u = math.cos(math.radians(EX4_ANGLE))
    xl, yl = p4(*L)
    fleche(t, (xl, yl), (xl + 1.1 * u, yl + 1.1 * u), "otInk", 1.1)
    etiq(t, xl + 1.1 * u + 0.07, yl + 1.1 * u + 0.17, r"$\vec{v}_L$, à $45°$", ancre="south west", coul="otInk", police=PETIT)
    etiq(t, xl, yl - 0.1, "L", ancre="north", coul=NAVY, police=TXT)
    xz = p4(8.0, 0)[0]
    pointille(t, p4(L[0] + 0.3, L[1]), (xz + 0.1, yl))
    cote(t, (xz, 0), (xz, yl), "$z_L = 12{,}0$ m", coul=GRIS, ancre="east", dx=-0.1, dy=p4(0, 9.5)[1] - yl / 2, police=PETIT)
    xh = p4(-6.9, 0)[0]
    cy_av, cy_ap = s0[1] - SUSPENTE, s1[1] - SUSPENTE
    pointille(t, p4(s0[0] - 0.9, cy_av), (xh - 0.1, p4(0, cy_av)[1]))
    pointille(t, p4(s1[0] - 0.9, cy_ap), (xh - 0.1, p4(0, cy_ap)[1]))
    cote(t, (xh, p4(0, cy_ap)[1]), (xh, p4(0, cy_av)[1]), "$4{,}00$ m", coul=GRIS, ancre="east", dx=-0.08, dy=0, police=PETIT)
    renvoi(t, p4(-6.0, 8.6), p4(*O4), "axe", "east")
    u_bras = 0.37
    renvoi(t, p4(-6.0, 10.3), p4(e1[0] + u_bras * (s1[0] - e1[0]), e1[1] + u_bras * (s1[1] - e1[1])), "bras", "south east")
    renvoi(t, p4(2.8, s1[1] - SUSPENTE + 0.05), p4(1.1, s1[1] - SUSPENTE + 0.05), "contrepoids", "west")
    etiq(t, p4(*b0)[0], -0.1, "boulet avant le tir", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 0.0, -0.55, "trait plein : au lâcher ; pointillés : avant le tir", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


# trajectoire du boulet (m) : départ en L, origine des abscisses à l'aplomb de L
VX4 = float(EX4_VL) * math.cos(math.radians(EX4_ANGLE))


def z_vol(x):
    return float(EX4_ZL) + x - float(G) * x ** 2 / (2 * VX4 ** 2)


X_SOMMET = VX4 ** 2 / float(G)
X_IMPACT = (1 + math.sqrt(1 + 2 * float(G) * float(EX4_ZL) / VX4 ** 2)) * VX4 ** 2 / float(G)
KT4 = 0.037                              # cm de dessin par mètre (trajectoire, à l'échelle)
KV4 = 0.02                               # cm de flèche par m/s (même échelle pour toutes les vitesses)


def trajectoire(t, montrer_vs=True):
    t.append(rf"\draw[otInk!70, line width=1.1pt] (-0.6,0) -- ({f2(X_IMPACT * KT4 + 0.5)},0);")
    t.append(rf"\draw[cBois!80, line width=1.0pt] (-0.45,0) -- (-0.2,{f2(7 * KT4)}) -- (0.05,0);")
    courbe(t, [(x * KT4, z_vol(x) * KT4) for x in pas_de(0, X_IMPACT, 160)], "cPierre", 1.3)
    xl, yl = 0.0, float(EX4_ZL) * KT4
    xs, ys = X_SOMMET * KT4, z_vol(X_SOMMET) * KT4
    xi = X_IMPACT * KT4
    for x, y in ((xl, yl), (xs, ys), (xi, 0)):
        point(t, x, y, NAVY, 0.06)
    etiq(t, xl - 0.08, yl + 0.1, "L", ancre="south east", coul=NAVY, police=TXT)
    etiq(t, xs - 0.05, ys + 0.08, "S", ancre="south east", coul=NAVY, police=TXT)
    etiq(t, xi - 0.05, -0.08, "I", ancre="north east", coul=NAVY, police=TXT)
    u = math.cos(math.radians(EX4_ANGLE))
    fleche(t, (xl, yl), (xl + float(EX4_VL) * KV4 * u, yl + float(EX4_VL) * KV4 * u), "otInk", 1.0)
    if montrer_vs:
        fleche(t, (xs, ys), (xs + VX4 * KV4, ys), "otInk", 1.0)
    return (xl, yl), (xs, ys), (xi, 0.0)


def ex4_vol():
    t = debut()
    (xl, yl), (xs, ys), (xi, _) = trajectoire(t)
    u = math.cos(math.radians(EX4_ANGLE))
    pointe = (xl + float(EX4_VL) * KV4 * u, yl + float(EX4_VL) * KV4 * u)
    etiq(t, pointe[0] - 0.05, pointe[1] + 0.05, r"$\vec{v}_L$", ancre="south east", coul="otInk", police=PETIT)
    etiq(t, xs + 0.1, ys + 0.12, r"$\vec{v}_S$, horizontale", ancre="south west", coul="otInk", police=PETIT)
    cote(t, (-0.75, 0), (-0.75, yl), "$12{,}0$ m", coul=GRIS, ancre="east", dx=-0.08, dy=0, police=PETIT)
    pointille(t, (-0.85, yl), (xl - 0.08, yl))
    etiq(t, xi + 0.5, -0.45, "trajectoire à l’échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_contrepoids():
    t = debut()
    k = 0.45
    _, s0 = bras(ANGLE_DEPART)
    _, s1 = bras(ANGLE_LACHER)
    av, ap = s0[1] - SUSPENTE, s1[1] - SUSPENTE
    t.append(rf"\draw[otInk!70, line width=1.1pt] (-0.5,0) -- (4.6,0);")
    for x, cy, style, nom in ((0.9, av, "pointille", "avant le tir"), (2.6, ap, "plein", "au lâcher")):
        if style == "plein":
            rect(t, (x - 0.36, (cy - 0.7) * k), (x + 0.36, (cy + 0.7) * k), "cPierre!70", bord="otInk!80", epais=0.7)
        else:
            t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(x - 0.36)},{f2((cy - 0.7) * k)}) rectangle "
                     rf"({f2(x + 0.36)},{f2((cy + 0.7) * k)});")
        point(t, x, cy * k, "otInk", 0.045)
        etiq(t, x, (cy + 0.7) * k + 0.06, nom, ancre="south", coul=GRIS, police=PETIT)
        pointille(t, (x + 0.4, cy * k), (3.55, cy * k))
    cote(t, (3.5, ap * k), (3.5, av * k), "$h_c = 4{,}00$ m", ancre="west", dx=0.08, dy=0, police=PETIT)
    etiq(t, -0.5, -0.25, r"$m_c\,g\,h_c = 2{,}00 \times 10^{3} \times 9{,}81 \times 4{,}00 \approx 7{,}85 \times 10^{4}$ J",
         ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


KE4 = 0.045e-3                           # cm de barre par joule


def ex4_rendement():
    t = debut()
    t.append(r"\draw[otMuted, line width=0.7pt] (0.2,0) -- (4.2,0);")
    hc, hec, hep = float(EX4_CEDE) * KE4, float(EX4_ECL) * KE4, float(EX4_EPPL) * KE4
    barre(t, 1.0, 0, hc, 0.9, "cPierre!55")
    barre(t, 3.2, 0, hec, 0.9, "cCin!70")
    barre(t, 3.2, hec, hep, 0.9, "cPot!70")
    barre(t, 3.2, hec + hep, hc - hec - hep, 0.9, "cDiss!35", bord="cDiss")
    etiq(t, 1.0, -0.08, r"cédée par\\le contrepoids", ancre="north", coul=GRIS, police=PETIT, extra=", align=center")
    etiq(t, 3.2, -0.08, "où elle va", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 1.0, hc + 0.05, r"$7{,}85 \times 10^{4}$ J", ancre="south", coul="otInk", police=PETIT)
    etiq(t, 3.7, hec / 2, r"$E_c(L) = 16\,000$ J", ancre="west", coul="cCin", police=PETIT)
    renvoi(t, (4.6, hec + hep + 0.35), (3.65, hec + hep / 2), r"$E_{pp}(L) \approx 2\,354$ J", "west")
    etiq(t, 3.7, hec + hep + (hc - hec - hep) / 2 + 0.2, "bras, contrepoids, frottements :", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 3.7, hec + hep + (hc - hec - hep) / 2 - 0.2, r"environ $6{,}0 \times 10^{4}$ J", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.0, -1.0, r"$\eta = \dfrac{18\,354}{7{,}85 \times 10^{4}} \approx 0{,}23$, soit $23$ \%", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


KE4B = 0.075e-3                          # cm de barre par joule (barres sous la trajectoire)


def barres_energie(t, x, y0, ec, epp, larg=0.45):
    barre(t, x, y0, float(ec) * KE4B, larg, "cCin!70")
    barre(t, x, y0 + float(ec) * KE4B, float(epp) * KE4B, larg, "cPot!70")


def panneau_barres(t, y0, points, larg=0.45):
    """Barres d'énergie à l'échelle KE4B (E_c en bas, E_pp au-dessus), chacune sous son point de la trajectoire."""
    xs_ = [p[0] for p in points]
    for x, nom, ec, epp in points:
        barres_energie(t, x, y0, ec, epp, larg)
        etiq(t, x, y0 - 0.08, nom, ancre="north", coul=GRIS, police=PETIT)
    t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(min(xs_) - 0.5)},{f2(y0)}) -- ({f2(max(xs_) + 0.5)},{f2(y0)});")
    ym = y0 + float(EX4_EML) * KE4B
    pointille(t, (min(xs_) - 0.4, ym), (max(xs_) + 0.4, ym), "cMec")
    return ym


def ex4_sommet():
    t = debut()
    (xl, yl), (xs, ys), (xi, _) = trajectoire(t)
    cote(t, (xs, 0), (xs, ys), r"$z_S \approx 52{,}8$ m", ancre="east", dx=-0.08, dy=-0.2, police=PETIT)
    etiq(t, xs + 0.1, ys + 0.12, r"$v_S \approx 28{,}3$ m/s", ancre="south west", coul=VERT, police=PETIT)
    epp_s = EX4_EML - EX4_ECS
    y0 = -2.5
    ym = panneau_barres(t, y0, ((xl, "en L", EX4_ECL, EX4_EPPL), (xs, "en S", EX4_ECS, epp_s)))
    etiq(t, (xl + xs) / 2, ym + 0.03, r"$E_m \approx 18\,354$ J", ancre="south", coul="cMec", police=PETIT)
    etiq(t, xs + 0.32, y0 + float(EX4_ECS) * KE4B / 2, r"$E_c = 8\,000$ J", ancre="west", coul="cCin", police=PETIT)
    etiq(t, xs + 0.32, y0 + float(EX4_ECS + epp_s / 2) * KE4B, r"$E_{pp} \approx 10\,354$ J", ancre="west", coul="cPot", police=PETIT)
    return fin(t)


def ex4_sol():
    t = debut()
    (xl, yl), (xs, ys), (xi, _) = trajectoire(t, montrer_vs=False)
    vz = -math.sqrt(EX4_VI ** 2 - VX4 ** 2)
    pointe = (xi + VX4 * KV4, vz * KV4)
    fleche(t, (xi, 0.0), pointe, VERT, 1.2)
    etiq(t, pointe[0] + 0.08, pointe[1] + 0.05, r"$\vec{v}_I$", ancre="west", coul=VERT, police=PETIT)
    y0 = -2.6
    ym = panneau_barres(t, y0, ((xl, "en L", EX4_ECL, EX4_EPPL), (xs, "en S", EX4_ECS, EX4_EML - EX4_ECS), (xi, "en I", EX4_EML, 0)))
    etiq(t, (xs + xi) / 2, ym + 0.03, r"$E_m \approx 18\,354$ J, constante", ancre="south", coul="cMec", police=PETIT)
    etiq(t, xi - 0.32, y0 + float(EX4_EML) * KE4B / 2, r"$E_c(I) = E_m$", ancre="east", coul="cCin", police=PETIT)
    etiq(t, -0.6, y0 - 0.5, r"$v_I = \sqrt{\dfrac{2 \times 18\,354}{20{,}0}} \approx 42{,}8$ m/s", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Énergie mécanique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le col du Tourmalet à vélo", r"La balle de jonglage", r"La descente en bouée", r"Type bac : le trébuchet"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    for x, part in ((6.3, 0.0), (7.1, 0.5), (7.9, 1.0)):
        hc, hp = 2.4 * part, 2.4 * (1 - part)
        t.append(rf"\draw[otInk!70, line width=0.5pt, fill=cCin!70] ({x - 0.25:.2f},0.7) rectangle ({x + 0.25:.2f},{0.7 + hc:.2f});")
        t.append(rf"\draw[otInk!70, line width=0.5pt, fill=cPot!70] ({x - 0.25:.2f},{0.7 + hc:.2f}) rectangle ({x + 0.25:.2f},3.10);")
    t.append(r"\draw[otMuted, line width=0.7pt] (5.85,0.7) -- (8.35,0.7);")
    t.append(r"\node[anchor=south, text=otGreenDark, font=\otRegular\fontsize{10}{12}\selectfont, inner sep=1pt] at (7.1,3.2) {$E_m = E_c + E_{pp}$};")
    return fin(t)


FIGURES = {
    "montee-du-col-du-tourmalet": ex1_enonce(),
    "energie-potentielle-au-village-et-au-col": ex1_mer(),
    "deux-origines-une-meme-variation": ex1_origines(),
    "travail-du-poids-pendant-la-montee": ex1_travail(),
    "energie-fournie-et-puissance": ex1_puissance(),
    "courbes-d-energie-de-la-balle": ex2_enonce(),
    "identification-des-trois-courbes": ex2_courbes(),
    "vitesse-de-lancer-de-la-balle": ex2_vitesse(),
    "altitude-maximale-de-la-balle": ex2_sommet(),
    "balle-rattrapee-plus-bas": ex2_rattrapee(),
    "piste-de-la-descente-en-bouee": ex3_enonce(),
    "energie-mecanique-au-depart": ex3_depart(),
    "vitesse-en-b-sans-frottements": ex3_vitesse(),
    "energie-dissipee-dans-la-pente": ex3_dissipee(),
    "freinage-sur-le-tapis": ex3_freinage(),
    "trebuchet-avant-et-apres-le-tir": ex4_enonce(),
    "trajectoire-du-boulet": ex4_vol(),
    "energie-cedee-par-le-contrepoids": ex4_contrepoids(),
    "rendement-du-trebuchet": ex4_rendement(),
    "altitude-du-sommet-de-la-trajectoire": ex4_sommet(),
    "vitesse-du-boulet-au-sol": ex4_sol(),
    "carte-exercices-energie-mecanique": carte(),
}
