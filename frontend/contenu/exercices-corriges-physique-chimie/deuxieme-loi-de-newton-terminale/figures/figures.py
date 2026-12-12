# -*- coding: utf-8 -*-
"""Figures de la page « Deuxième loi de Newton : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale --planche --jobs 1

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : forces à l'échelle, droites
et paraboles calculées à partir des équations horaires, scènes à l'échelle.

La page a 4 exercices : ex1_* (le catapultage d'un avion), ex2_* (la pénalité
au rugby, chute libre), ex3_* (l'imprimante à jet d'encre, champ électrique) et
ex4_* (type bac : le plongeon de haut vol).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
from math import atan2, cos, degrees, radians, sin, sqrt

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\pgfdeclarelayer{grille}
\pgfdeclarelayer{blanc}
\pgfsetlayers{grille,blanc,main}
\definecolor{cPoids}{HTML}{2E7D32}
\definecolor{cReaction}{HTML}{7B2FBE}
\definecolor{cPoussee}{HTML}{E2662B}
\definecolor{cCatapulte}{HTML}{C0392B}
\definecolor{cVitesse}{HTML}{1F6FB2}
\definecolor{cAcc}{HTML}{C2185B}
\definecolor{cTraj}{HTML}{1F6FB2}
\definecolor{cPont}{HTML}{B8C0CA}
\definecolor{cCoque}{HTML}{8A95A3}
\definecolor{cMer}{HTML}{CFE3F1}
\definecolor{cAvion}{HTML}{DDE2E8}
\definecolor{cVitre}{HTML}{9CC3E0}
\definecolor{cPelouse}{HTML}{CFE6C4}
\definecolor{cBallon}{HTML}{B5651D}
\definecolor{cPoteau}{HTML}{4A5560}
\definecolor{cEncre}{HTML}{283593}
\definecolor{cChamp}{HTML}{D29A00}
\definecolor{cForceE}{HTML}{C0392B}
\definecolor{cPlaque}{HTML}{90A4AE}
\definecolor{cSupport}{HTML}{C9D6DF}
\definecolor{cDeux}{HTML}{E2662B}
\definecolor{cEau}{HTML}{BFD9EE}
\definecolor{cTour}{HTML}{A7B1BC}
\definecolor{cInterdit}{HTML}{E0574C}
\definecolor{cEp}{HTML}{3F6FB5}
\definecolor{cEc}{HTML}{E2662B}
\definecolor{cModele}{HTML}{1F6FB2}
\definecolor{cMesure}{HTML}{2E7D32}
"""


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G = F(981, 100)                         # intensité de la pesanteur : 9,81 m/s²
# Exercice 1 : le catapultage d'un avion
EX1_M = 20000                           # 2,00 × 10⁴ kg
EX1_FR = 150000                         # poussée des deux réacteurs : 1,50 × 10⁵ N
EX1_PTS = [(F(k, 4), F(32 * k, 4)) for k in range(9)]   # (t en s, v en m/s), une mesure toutes les 0,25 s
EX1_L = 75                              # longueur de la catapulte : 75,0 m
EX1_VMIN_KMH = 240                      # vitesse minimale pour décoller : 240 km/h
EX1_ECHELLE = F(9, 1000000)             # 0,9 cm pour 1 × 10⁵ N
# Exercice 2 : la pénalité au rugby
EX2_V0 = 22                             # 22,0 m/s
EX2_ALPHA = 40                          # 40,0°
EX2_D = 40                              # 40,0 m jusqu'à la ligne de but
EX2_BARRE = 3                           # barre transversale à 3,00 m
EX2_M = F(440, 1000)                    # ballon de 0,440 kg
EX2_ECHELLE = F(15, 100)                # scène : 0,15 cm par mètre
# Exercice 3 : l'imprimante à jet d'encre
EX3_M = F(120, 100) * F(1, 10 ** 10)    # 1,20 × 10⁻¹⁰ kg
EX3_Q = -F(240, 100) * F(1, 10 ** 13)   # −2,40 × 10⁻¹³ C
EX3_V0 = 20                             # 20,0 m/s
EX3_U = 3000                            # 3,00 kV
EX3_D_MM = 4                            # 4,00 mm entre les plaques
EX3_L_MM = 12                           # plaques de 12,0 mm
EX3_DS_MM = 14                          # 14,0 mm des plaques au support
EX3_Y2_MM = F(600, 1000)                # deuxième goutte : 0,600 mm
EX3_ECHELLE = F(22, 100)                # scène : 0,22 cm par millimètre
# Exercice 4 : le plongeon de haut vol
EX4_H = 27                              # plateforme à 27,0 m
EX4_VX = 2                              # v_x = 2,00 m/s
EX4_VZ0 = F(150, 100)                   # v_z(0) = 1,50 m/s
EX4_SOCLE = 3                           # entrée interdite à moins de 3,00 m
EX4_MASSE = 75                          # 75,0 kg
EX4_T_MES = F(255, 100)                 # durée mesurée : 2,55 s
EX4_V_MES_KMH = 81                      # vitesse mesurée : 81 km/h
EX4_PTS = [(F(k, 10), F(EX4_VX), EX4_VZ0 - G * F(k, 10)) for k in range(11)]   # pointage : t, v_x, v_z
EX4_ECHELLE = F(20, 100)                # scène : 0,20 cm par mètre

# Grandeurs calculées, comme dans la page
EX1_P = EX1_M * G                                         # 1,96 × 10⁵ N
EX1_A = (EX1_PTS[-1][1] - EX1_PTS[0][1]) / (EX1_PTS[-1][0] - EX1_PTS[0][0])   # 32,0 m/s²
EX1_SOMME = EX1_M * EX1_A                                 # 6,40 × 10⁵ N
EX1_FC = EX1_SOMME - EX1_FR                               # 4,90 × 10⁵ N
EX1_T_SORTIE = sqrt(2 * EX1_L / EX1_A)                    # 2,17 s
EX1_V_SORTIE = sqrt(2 * EX1_A * EX1_L)                    # 69,3 m/s
EX2_VX = EX2_V0 * cos(radians(EX2_ALPHA))                 # 16,9 m/s
EX2_VZ = EX2_V0 * sin(radians(EX2_ALPHA))                 # 14,1 m/s
EX2_T_BUT = EX2_D / EX2_VX                                # 2,37 s
EX2_Z_BUT = -float(G) / 2 * EX2_T_BUT ** 2 + EX2_VZ * EX2_T_BUT   # 5,93 m
EX2_TS = EX2_VZ / float(G)                                # 1,44 s
EX2_H = EX2_VZ ** 2 / (2 * float(G))                      # 10,2 m
EX2_XS = EX2_VX * EX2_TS                                  # 24,3 m
EX2_PORTEE = 2 * EX2_XS                                   # 48,6 m
EX3_E = F(EX3_U * 1000, EX3_D_MM)                         # 7,50 × 10⁵ V/m
EX3_F = -EX3_Q * EX3_E                                    # 1,80 × 10⁻⁷ N
EX3_P = EX3_M * G                                         # 1,18 × 10⁻⁹ N
EX3_A = EX3_F / EX3_M                                     # 1 500 m/s²
EX3_TAU = F(EX3_L_MM, 1000) / EX3_V0                      # 6,00 × 10⁻⁴ s
EX3_YS_MM = EX3_A * EX3_TAU ** 2 / 2 * 1000               # 0,270 mm
EX3_VY = EX3_A * EX3_TAU                                  # 0,900 m/s
EX3_Y_MM = EX3_YS_MM + EX3_DS_MM * EX3_VY / EX3_V0        # 0,900 mm
EX3_Q2 = EX3_Q * EX3_Y2_MM / EX3_Y_MM                     # −1,60 × 10⁻¹³ C
EX4_V0 = sqrt(EX4_VX ** 2 + float(EX4_VZ0) ** 2)          # 2,50 m/s
EX4_ALPHA = degrees(atan2(float(EX4_VZ0), EX4_VX))        # 36,9°
EX4_TC = (float(EX4_VZ0) + sqrt(float(EX4_VZ0) ** 2 + 2 * float(G) * EX4_H)) / float(G)   # 2,50 s
EX4_XC = EX4_VX * EX4_TC                                  # 5,01 m
EX4_VE = sqrt(EX4_V0 ** 2 + 2 * float(G) * EX4_H)         # 23,2 m/s
EX4_EP0 = EX4_MASSE * float(G) * EX4_H                    # 19 865 J
EX4_EC0 = EX4_MASSE * EX4_V0 ** 2 / 2                     # 234 J
EX4_ECM = EX4_MASSE * (EX4_V_MES_KMH / 3.6) ** 2 / 2      # 18 984 J


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}92 ; 1\\,140."""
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


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


BLANC = ", fill=white"
_N = [0]


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    """Étiquette ; avec extra=BLANC, un fond blanc est peint sur le calque « blanc », sous le texte et
    au-dessus du quadrillage (calque « grille ») : il masque le quadrillage, jamais les courbes."""
    if extra == BLANC:
        _N[0] += 1
        nom = f"e{_N[0]}"
        t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] ({nom}) at ({f2(x)},{f2(y)}) {{{texte}}};")
        t.append(rf"\begin{{pgfonlayer}}{{blanc}}\fill[white] ({nom}.south west) rectangle ({nom}.north east);\end{{pgfonlayer}}")
        return
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def vecteur(t, a, b, coul, epais=1.5):
    """Vecteur force ou vitesse : origine a (point d'application), extrémité b."""
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.8mm, width=2.3mm]}}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def courbe(t, pts, coul, epais=1.3, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round{extra}] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + "};")


def points(t, pts, coul, r=0.06):
    for x, y in pts:
        t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def cote(t, a, b, texte, coul=GRIS, ancre="south", dx=0.0, dy=0.06, police=TXT, extra=""):
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm, width=1.4mm]}}-{{Stealth[length=1.6mm, width=1.4mm]}}] "
             rf"({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police, extra=extra)


def arc_angle(t, centre, r, a0, a1, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(centre[0] + r * cos(radians(a0)))},{f2(centre[1] + r * sin(radians(a0)))}) "
             rf"arc[start angle={f2(a0)}, end angle={f2(a1)}, radius={f2(r)}];")


def echelle_forces(t, x, y, texte, long_=1.0):
    """Barre d'échelle : un segment de long_ cm et ce qu'il représente."""
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x)},{f2(y)}) -- ({f2(x + long_)},{f2(y)});")
    trait(t, (x, y - 0.07), (x, y + 0.07), "otInk", 0.8)
    trait(t, (x + long_, y - 0.07), (x + long_, y + 0.07), "otInk", 0.8)
    etiq(t, x + long_ + 0.12, y, texte, ancre="west", coul="otInk!85", police=PETIT)


class Graphe:
    """Repère : origine du dessin en (xmin, ymin) ; quadrillage, axes, graduations décimales."""
    def __init__(self, t, xmin, xmax, ymin, ymax, lx, ly, xpas, ypas, xgrad, ygrad, xnom, ynom, xdec=0, ydec=0):
        self.t, self.xmin, self.ymin, self.xmax, self.ymax = t, F(xmin), F(ymin), F(xmax), F(ymax)
        self.sx, self.sy = lx / float(F(xmax) - F(xmin)), ly / float(F(ymax) - F(ymin))
        self.lx, self.ly = lx, ly
        xpas, ypas, xgrad, ygrad = F(xpas), F(ypas), F(xgrad), F(ygrad)
        t.append(r"\begin{pgfonlayer}{grille}")
        k = 0
        while self.xmin + k * xpas <= self.xmax:
            x = self.X(self.xmin + k * xpas)
            t.append(rf"\draw[otRule, line width=0.4pt] ({f2(x)},0) -- ({f2(x)},{f2(ly)});")
            k += 1
        k = 0
        while self.ymin + k * ypas <= self.ymax:
            y = self.Y(self.ymin + k * ypas)
            t.append(rf"\draw[otRule, line width=0.4pt] (0,{f2(y)}) -- ({f2(lx)},{f2(y)});")
            k += 1
        t.append(r"\end{pgfonlayer}")
        t.append(rf"\draw[otMuted, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] (0,0) -- (0,{f2(ly + 0.35)});")
        k = 0
        while self.xmin + k * xgrad <= self.xmax:
            v = self.xmin + k * xgrad
            etiq(t, self.X(v), -0.08, f"${dec(v, xdec) if v else '0'}$", ancre="north", coul=GRIS, police=PETIT)
            k += 1
        k = 0
        while self.ymin + k * ygrad <= self.ymax:
            v = self.ymin + k * ygrad
            etiq(t, -0.08, self.Y(v), f"${dec(v, ydec) if v else '0'}$", ancre="east", coul=GRIS, police=PETIT)
            k += 1
        etiq(t, lx + 0.35, -0.42, xnom, ancre="north east", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - float(self.xmin)) * self.sx

    def Y(self, v):
        return (float(v) - float(self.ymin)) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


# ---------------------------------------------------------------------------
# Exercice 1 : le catapultage d'un avion
# ---------------------------------------------------------------------------
AVION_G = (2.2, 0.79)          # centre de masse dans le dessin de l'avion (échelle 1)
AVION_ROUE = (1.85, 0.0)       # contact du train principal avec le pont
AVION_AXE_AVANT = (3.9, 0.1)   # axe de la roue avant, où la navette de la catapulte tire
AVION_TUYERE = (-0.15, 0.8)    # sortie des réacteurs


def avion(t, x0, y0, s):
    """Avion de chasse vu de profil, nez à droite, roues posées en y0 ; s = échelle du dessin."""
    t.append(rf"\begin{{scope}}[shift={{({f2(x0)},{f2(y0)})}}, scale={f2(s)}]")
    lw = 0.8 if s > 0.6 else 0.5
    t.append(rf"\draw[otInk!70, line width={lw}pt] (1.85,0.12) -- (1.85,0.56);")
    t.append(rf"\draw[otInk!70, line width={lw}pt] (3.9,0.1) -- (3.86,0.58);")
    t.append(rf"\draw[otInk!80, line width={lw}pt, fill=otInk!55] (1.85,0.12) circle (0.12);")
    t.append(rf"\draw[otInk!80, line width={lw}pt, fill=otInk!55] (3.9,0.1) circle (0.1);")
    t.append(rf"\draw[otInk!70, line width={lw}pt, fill=cAvion] (0.15,1.0) -- (0.0,1.78) -- (0.34,1.78) -- (1.05,1.01) -- cycle;")
    t.append(rf"\draw[otInk!70, line width={lw}pt, fill=otInk!45] (-0.15,0.63) rectangle (0.0,0.97);")
    t.append(rf"\draw[otInk!70, line width={lw}pt, fill=cAvion, line join=round] (0.0,0.6) -- (0.5,0.56) -- (3.4,0.56) -- (4.2,0.66) -- (4.8,0.8) -- "
             rf"(4.2,0.94) -- (3.9,1.0) -- (0.5,1.02) -- (0.0,1.0) -- cycle;")
    t.append(rf"\draw[otInk!70, line width={lw}pt, fill=cVitre] (3.0,1.0) .. controls (3.18,1.33) and (3.72,1.3) .. (3.95,0.99) -- cycle;")
    t.append(r"\end{scope}")


def ex1_enonce():
    """Scène à l'échelle : 0,1 cm par mètre ; l'avion part arrêté, son centre de masse en O."""
    t = debut()
    k = 0.1
    s = 0.32
    t.append(r"\fill[cMer] (-0.85,-1.25) rectangle (8.18,-0.85);")
    t.append(r"\draw[otInk!60, line width=0.7pt, fill=cCoque] (-0.85,-0.3) -- (7.95,-0.3) -- (7.45,-1.05) -- (-0.65,-1.05) -- cycle;")
    rect(t, (-0.85, -0.3), (8.15, 0.0), "cPont", "otInk!60")
    trait(t, (0, -0.06), (EX1_L * k, -0.06), "otInk!75", 1.6)
    avion(t, -AVION_G[0] * s, 0.0, s)
    t.append(rf"\fill[otInk] (0,{f2(AVION_G[1] * s)}) circle (0.04);")
    etiq(t, 0.1, AVION_G[1] * s + 0.32, "G", ancre="south west", coul="otInk", police=PETIT)
    trait(t, (0.02, AVION_G[1] * s + 0.03), (0.12, AVION_G[1] * s + 0.34), "otInk!70", 0.5)
    pointille(t, (0, 0.0), (0, 1.35))
    pointille(t, (EX1_L * k, 0.0), (EX1_L * k, 1.35))
    cote(t, (0, 1.2), (EX1_L * k, 1.2), r"catapulte : $75{,}0$ m", coul="otInk!80")
    fleche(t, (0, -1.6), (8.0, -1.6), GRIS, 0.7)
    trait(t, (0, -1.67), (0, -1.53), GRIS, 0.7)
    etiq(t, 0, -1.72, "O", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 8.0, -1.72, "x", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 4.1, -1.52, "sens du mouvement", ancre="south", coul=GRIS, police=PETIT)
    return fin(t)


def graphe1(t):
    return Graphe(t, 0, 2, 0, 70, 6.0, 4.2, F(1, 4), 10, F(1, 2), 10, r"$t$ (s)", r"$v$ (m/s)", xdec=1)


def ex1_mesures():
    t = debut()
    g = graphe1(t)
    points(t, [g.P(a, b) for a, b in EX1_PTS], "cVitesse", 0.075)
    return fin(t)


def ex1_forces():
    """Forces à l'échelle : 1 cm pour 1 × 10⁵ N, chacune depuis son point d'application."""
    t = debut()
    rect(t, (-0.4, -0.32), (8.6, 0.0), "cPont", "otInk!60")
    avion(t, 0.0, 0.0, 1.0)
    k = float(EX1_ECHELLE)
    gx, gy = AVION_G
    t.append(rf"\fill[otInk] ({f2(gx)},{f2(gy)}) circle (0.05);")
    etiq(t, gx + 0.1, gy + 0.02, "G", ancre="west", coul="otInk", police=PETIT)
    vecteur(t, (gx, gy), (gx, gy - float(EX1_P) * k), "cPoids")
    vecteur(t, AVION_ROUE, (AVION_ROUE[0], AVION_ROUE[1] + float(EX1_P) * k), "cReaction")
    vecteur(t, AVION_TUYERE, (AVION_TUYERE[0] + EX1_FR * k, AVION_TUYERE[1]), "cPoussee")
    vecteur(t, AVION_AXE_AVANT, (AVION_AXE_AVANT[0] + float(EX1_FC) * k, AVION_AXE_AVANT[1]), "cCatapulte")
    etiq(t, gx + 0.12, gy - float(EX1_P) * k + 0.1, r"$\vec{P}$", ancre="west", coul="cPoids")
    etiq(t, AVION_ROUE[0] - 0.1, AVION_ROUE[1] + float(EX1_P) * k - 0.1, r"$\vec{R}$", ancre="east", coul="cReaction")
    etiq(t, 1.0, 0.47, r"$\vec{F}_R$", ancre="north", coul="cPoussee")
    etiq(t, AVION_AXE_AVANT[0] + float(EX1_FC) * k - 0.2, AVION_AXE_AVANT[1] + 0.08, r"$\vec{F}_C$", ancre="south", coul="cCatapulte")
    y = -0.7
    for coul, texte in (("cPoids", r"$\vec{P}$ : poids"), ("cReaction", r"$\vec{R}$ : réaction du pont"),
                        ("cPoussee", r"$\vec{F}_R$ : poussée des réacteurs"), ("cCatapulte", r"$\vec{F}_C$ : force de la catapulte")):
        etiq(t, 3.3, y, texte, ancre="west", coul=coul, police=PETIT)
        y -= 0.4
    echelle_forces(t, 3.3, y - 0.12, r"$1 \times 10^{5}$ N", float(EX1_ECHELLE) * 100000)
    return fin(t)


def ex1_pente():
    t = debut()
    g = graphe1(t)
    trait(t, g.P(0, 0), g.P(2, EX1_A * 2), "cVitesse", 1.1)
    points(t, [g.P(a, b) for a, b in EX1_PTS], "cVitesse", 0.075)
    a, b = (1, EX1_A), (2, EX1_A * 2)
    pointille(t, g.P(*a), g.P(b[0], a[1]), "otInk")
    pointille(t, g.P(b[0], a[1]), g.P(*b), "otInk")
    etiq(t, g.X(1.5), g.Y(a[1]) - 0.05, r"$\Delta t = 1{,}00$ s", ancre="north", coul="otInk", police=PETIT)
    etiq(t, g.X(2) + 0.08, g.Y(48), r"$\Delta v = 32{,}0$ m/s", ancre="west", coul="otInk", police=PETIT)
    etiq(t, g.X(0.08), g.Y(62), r"$a = \dfrac{\Delta v}{\Delta t} = 32{,}0$ m/s²", ancre="west", coul=VERT, extra=BLANC)
    return fin(t)


def ex1_somme():
    t = debut()
    k = float(EX1_ECHELLE)
    fc, fr, s = float(EX1_FC) * k, EX1_FR * k, float(EX1_SOMME) * k
    vecteur(t, (0, 1.3), (fc, 1.3), "cCatapulte")
    vecteur(t, (fc, 1.3), (fc + fr, 1.3), "cPoussee")
    vecteur(t, (0, 0.0), (s, 0.0), VERT)
    pointille(t, (0, -0.1), (0, 1.4))
    pointille(t, (s, -0.1), (s, 1.4))
    etiq(t, fc / 2, 1.38, r"$\vec{F}_C$ : $4{,}90 \times 10^{5}$ N", ancre="south", coul="cCatapulte")
    etiq(t, fc + fr / 2, 1.38, r"$\vec{F}_R$", ancre="south", coul="cPoussee")
    etiq(t, fc + fr / 2, 1.78, r"$1{,}50 \times 10^{5}$ N", ancre="south", coul="cPoussee", police=PETIT)
    etiq(t, s / 2, -0.1, r"$m\,\vec{a}$ : $2{,}00 \times 10^{4} \times 32{,}0 = 6{,}40 \times 10^{5}$ N", ancre="north", coul=VERT)
    echelle_forces(t, 0, -0.95, r"$1 \times 10^{5}$ N", float(EX1_ECHELLE) * 100000)
    return fin(t)


def ex1_sortie():
    t = debut()
    g = Graphe(t, 0, F(24, 10), 0, 80, 6.0, 4.0, F(1, 5), 10, F(1, 2), 20, r"$t$ (s)", r"$x$ (m)", xdec=1)
    a = float(EX1_A)
    courbe(t, [g.P(i * 0.02, a / 2 * (i * 0.02) ** 2) for i in range(int(2.24 / 0.02) + 1)], "cTraj")
    ts = EX1_T_SORTIE
    pointille(t, g.P(0, EX1_L), g.P(ts, EX1_L), "otInk")
    pointille(t, g.P(ts, 0), g.P(ts, EX1_L), "otInk")
    t.append(rf"\fill[cTraj] ({f2(g.X(ts))},{f2(g.Y(EX1_L))}) circle (0.07);")
    etiq(t, g.X(0.05), g.Y(EX1_L) + 0.05, r"bout de la catapulte : $75{,}0$ m", ancre="south west", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(ts) - 0.05, 0.1, r"$2{,}17$ s", ancre="south east", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(0.05), g.Y(52), r"$x(t) = 16{,}0\,t^2$", ancre="west", coul="cTraj", police=PETIT, extra=BLANC)
    etiq(t, g.X(0.05), g.Y(42), r"en sortie : $v \approx 69{,}3$ m/s", ancre="west", coul=VERT, police=PETIT, extra=BLANC)
    etiq(t, g.X(0.05), g.Y(34), r"soit $249$ km/h", ancre="west", coul=VERT, police=PETIT, extra=BLANC)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la pénalité au rugby
# ---------------------------------------------------------------------------
def ballon(t, x, y, angle, coul="cBallon", rx=0.13, ry=0.08):
    t.append(rf"\draw[otInk!80, line width=0.6pt, fill={coul}, rotate around={{{f2(angle)}:({f2(x)},{f2(y)})}}] ({f2(x)},{f2(y)}) ellipse ({f2(rx)} and {f2(ry)});")


def poteaux(t, x, k, haut=12):
    rect(t, (x - 0.035, 0), (x + 0.035, haut * k), "cPoteau", "cPoteau", 0.4)
    t.append(rf"\fill[otInk] ({f2(x)},{f2(EX2_BARRE * k)}) circle (0.075);")


def ex2_enonce():
    """Scène à l'échelle : 0,15 cm par mètre."""
    t = debut()
    k = float(EX2_ECHELLE)
    rect(t, (-0.6, -0.22), (EX2_D * k + 1.2, 0.0), "cPelouse", "otInk!50", 0.5)
    poteaux(t, EX2_D * k, k)
    fleche(t, (0, 0), (EX2_D * k + 1.4, 0), GRIS, 0.7)
    fleche(t, (0, 0), (0, 2.3), GRIS, 0.7)
    etiq(t, EX2_D * k + 1.4, 0.05, "x", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, 0.05, 2.3, "z", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, -0.2, 0.03, "O", ancre="south east", coul=GRIS, police=PETIT)
    ballon(t, 0, 0.08, EX2_ALPHA)
    vecteur(t, (0, 0.08), (1.6 * cos(radians(EX2_ALPHA)), 0.08 + 1.6 * sin(radians(EX2_ALPHA))), "cVitesse")
    etiq(t, 1.6 * cos(radians(EX2_ALPHA)) + 0.08, 0.08 + 1.6 * sin(radians(EX2_ALPHA)), r"$\vec{v}_0$", ancre="west", coul="cVitesse")
    arc_angle(t, (0, 0.08), 0.75, 0, EX2_ALPHA, "otInk!70")
    etiq(t, 0.82 * cos(radians(EX2_ALPHA / 2)) + 0.05, 0.08 + 0.82 * sin(radians(EX2_ALPHA / 2)), r"$\alpha$", ancre="west", coul="otInk", police=PETIT)
    cote(t, (0, -0.55), (EX2_D * k, -0.55), r"$40{,}0$ m", coul="otInk!80", ancre="north", dy=-0.06)
    pointille(t, (EX2_D * k, -0.25), (EX2_D * k, -0.6))
    cote(t, (EX2_D * k - 0.3, 0), (EX2_D * k - 0.3, EX2_BARRE * k), r"$3{,}00$ m", coul="otInk!80", ancre="east", dx=-0.06, dy=0)
    etiq(t, EX2_D * k + 0.12, EX2_BARRE * k, "barre", ancre="west", coul="otInk!85", police=PETIT)
    etiq(t, EX2_D * k + 0.1, 1.8, "poteau", ancre="west", coul="otInk!85", police=PETIT)
    return fin(t)


def ex2_poids():
    t = debut()
    k = float(EX2_ECHELLE)
    vx, vz, g = EX2_VX, EX2_VZ, float(G)
    rect(t, (-0.4, -0.22), (6.0, 0.0), "cPelouse", "otInk!50", 0.5)
    t1 = 1.0
    courbe(t, [(vx * u * k, (-g / 2 * u * u + vz * u) * k) for u in [i * t1 / 30 for i in range(31)]], "cTraj", 1.0, ", dash pattern=on 3pt off 2pt")
    x, y = vx * t1 * k, (-g / 2 + vz) * k
    ang = degrees(atan2(-g * t1 + vz, vx))
    ballon(t, x, y, ang)
    vecteur(t, (x, y), (x, y - 1.3), "cPoids")
    vecteur(t, (x, y), (x + 1.4 * cos(radians(ang)), y + 1.4 * sin(radians(ang))), "cVitesse")
    etiq(t, x + 0.12, y - 0.7, r"$\vec{P} = m\,\vec{g}$", ancre="west", coul="cPoids")
    etiq(t, x + 1.4 * cos(radians(ang)) + 0.08, y + 1.4 * sin(radians(ang)), r"$\vec{v}$", ancre="west", coul="cVitesse")
    etiq(t, 3.9, 0.45, r"$\vec{a} = \vec{g}$, vertical, vers le bas", ancre="west", coul="cAcc", police=PETIT)
    etiq(t, 3.9, 0.85, "seule force : le poids", ancre="west", coul="otInk!85", police=PETIT)
    return fin(t)


def ex2_composantes():
    t = debut()
    k = 0.25                                   # cm par m/s
    vx, vz = EX2_VX * k, EX2_VZ * k
    fleche(t, (0, 0), (vx + 0.8, 0), GRIS, 0.7)
    fleche(t, (0, 0), (0, vz + 0.6), GRIS, 0.7)
    etiq(t, vx + 0.8, -0.05, "x", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 0.05, vz + 0.6, "z", ancre="west", coul=GRIS, police=PETIT)
    pointille(t, (vx, 0), (vx, vz))
    pointille(t, (0, vz), (vx, vz))
    vecteur(t, (0, 0), (vx, vz), "cVitesse")
    vecteur(t, (0, 0), (vx, 0), "cVitesse!60", 1.3)
    vecteur(t, (0, 0), (0, vz), "cVitesse!60", 1.3)
    arc_angle(t, (0, 0), 1.0, 0, EX2_ALPHA, "otInk!70")
    etiq(t, 1.08 * cos(radians(EX2_ALPHA / 2)), 1.08 * sin(radians(EX2_ALPHA / 2)), r"$40{,}0°$", ancre="west", coul="otInk", police=PETIT)
    etiq(t, vx + 0.12, vz + 0.05, r"$v_0 = 22{,}0$ m/s", ancre="south west", coul="cVitesse")
    etiq(t, vx / 2, -0.1, r"$v_{0x} = v_0 \cos\alpha \approx 16{,}9$ m/s", ancre="north", coul="otInk")
    etiq(t, -0.12, vz / 2, r"$v_{0z} = v_0 \sin\alpha$", ancre="east", coul="otInk")
    etiq(t, -0.12, vz / 2 - 0.45, r"$\approx 14{,}1$ m/s", ancre="east", coul="otInk")
    return fin(t)


def graphe2(t):
    return Graphe(t, 0, 50, 0, 12, 7.5, 3.6, 5, 1, 10, 2, r"$x$ (m)", r"$z$ (m)")


def trajectoire2(g, xmax):
    k_ = float(G) / (2 * EX2_V0 ** 2 * cos(radians(EX2_ALPHA)) ** 2)
    ta = sin(radians(EX2_ALPHA)) / cos(radians(EX2_ALPHA))
    n = 120
    return [g.P(xmax * i / n, -k_ * (xmax * i / n) ** 2 + ta * xmax * i / n) for i in range(n + 1)]


def ex2_barre():
    t = debut()
    g = graphe2(t)
    courbe(t, trajectoire2(g, EX2_PORTEE), "cTraj")
    rect(t, (g.X(EX2_D) - 0.03, 0), (g.X(EX2_D) + 0.03, g.Y(12)), "cPoteau", "cPoteau", 0.4)
    t.append(rf"\fill[otInk] ({f2(g.X(EX2_D))},{f2(g.Y(EX2_BARRE))}) circle (0.075);")
    t.append(rf"\fill[cTraj] ({f2(g.X(EX2_D))},{f2(g.Y(EX2_Z_BUT))}) circle (0.075);")
    etiq(t, g.X(EX2_D) + 0.12, g.Y(EX2_Z_BUT) + 0.04, r"ballon : $5{,}93$ m", ancre="south west", coul="cTraj", police=PETIT, extra=BLANC)
    etiq(t, g.X(EX2_D) - 0.12, g.Y(EX2_BARRE), r"barre : $3{,}00$ m", ancre="east", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(25), g.ly + 0.06, r"$z = -1{,}73 \times 10^{-2}\,x^2 + 0{,}839\,x$", ancre="south", coul="cTraj", police=PETIT)
    return fin(t)


def ex2_sommet():
    t = debut()
    g = graphe2(t)
    courbe(t, trajectoire2(g, EX2_PORTEE), "cTraj")
    rect(t, (g.X(EX2_D) - 0.03, 0), (g.X(EX2_D) + 0.03, g.Y(12)), "cPoteau", "cPoteau", 0.4)
    t.append(rf"\fill[otInk] ({f2(g.X(EX2_D))},{f2(g.Y(EX2_BARRE))}) circle (0.075);")
    pointille(t, g.P(EX2_XS, 0), g.P(EX2_XS, EX2_H), "otInk")
    pointille(t, g.P(0, EX2_H), g.P(EX2_XS, EX2_H), "otInk")
    t.append(rf"\fill[cAcc] ({f2(g.X(EX2_XS))},{f2(g.Y(EX2_H))}) circle (0.075);")
    etiq(t, g.X(EX2_XS), g.Y(EX2_H) + 0.08, r"sommet S : $v_z = 0$", ancre="south", coul="cAcc", police=PETIT)
    etiq(t, g.X(1), g.Y(EX2_H) + 0.05, r"$H \approx 10{,}2$ m", ancre="south west", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(EX2_XS) + 0.05, 0.1, r"$24{,}3$ m", ancre="south west", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(EX2_D) + 0.12, g.Y(8.2), "le ballon", ancre="west", coul="cTraj", police=PETIT, extra=BLANC)
    etiq(t, g.X(EX2_D) + 0.12, g.Y(7.0), "redescend", ancre="west", coul="cTraj", police=PETIT, extra=BLANC)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'imprimante à jet d'encre
# ---------------------------------------------------------------------------
def plaques(t, k, l_mm, d_mm, ep=0.09):
    rect(t, (0, d_mm / 2 * k), (l_mm * k, d_mm / 2 * k + ep), "cPlaque", "otInk!70", 0.6)
    rect(t, (0, -d_mm / 2 * k - ep), (l_mm * k, -d_mm / 2 * k), "cPlaque", "otInk!70", 0.6)


def ex3_enonce():
    """Scène à l'échelle : 0,22 cm par millimètre (les gouttes sont grossies)."""
    t = debut()
    k = float(EX3_ECHELLE)
    # buse et électrode de charge
    t.append(rf"\draw[otInk!70, line width=0.7pt, fill=otMuted!35] ({f2(-11.0 * k)},{f2(-1.0 * k)}) -- ({f2(-9.5 * k)},{f2(-1.0 * k)}) -- "
             rf"({f2(-9.0 * k)},{f2(-0.3 * k)}) -- ({f2(-9.0 * k)},{f2(0.3 * k)}) -- ({f2(-9.5 * k)},{f2(1.0 * k)}) -- ({f2(-11.0 * k)},{f2(1.0 * k)}) -- cycle;")
    rect(t, (-7.0 * k, 0.8 * k), (-4.0 * k, 1.2 * k), "otInk!45", "otInk!70", 0.5)
    rect(t, (-7.0 * k, -1.2 * k), (-4.0 * k, -0.8 * k), "otInk!45", "otInk!70", 0.5)
    for xm in (-8.3, -6.9, -5.5, -4.1, -2.7, -1.3):
        t.append(rf"\fill[cEncre] ({f2(xm * k)},0) circle (0.045);")
    plaques(t, k, EX3_L_MM, EX3_D_MM)
    # support
    xs = (EX3_L_MM + EX3_DS_MM) * k
    rect(t, (xs, -1.0), (xs + 0.18, 1.0), "cSupport", "otInk!60", 0.6)
    # axes
    pointille(t, (0, 0), (xs - 0.05, 0), "otMuted")
    fleche(t, (0, 0), (0, 0.32), GRIS, 0.7)
    etiq(t, 0.06, 0.2, "y", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, xs - 0.1, -0.03, "x", ancre="north east", coul=GRIS, police=PETIT)
    etiq(t, 0.03, -0.03, "O", ancre="north west", coul=GRIS, police=PETIT)
    # cotes et légendes
    cote(t, (0, 0.95), (EX3_L_MM * k, 0.95), r"$L = 12{,}0$ mm", coul="otInk!80")
    cote(t, (EX3_L_MM * k, -0.95), (xs, -0.95), r"$D = 14{,}0$ mm", coul="otInk!80", ancre="north", dy=-0.06)
    pointille(t, (EX3_L_MM * k, -0.6), (EX3_L_MM * k, -1.0))
    cote(t, (EX3_L_MM * k + 0.35, -EX3_D_MM / 2 * k), (EX3_L_MM * k + 0.35, EX3_D_MM / 2 * k), r"$d$", coul="otInk!80", ancre="west", dx=0.05, dy=0)
    etiq(t, -0.06, EX3_D_MM / 2 * k + 0.05, "A", ancre="south east", coul="otInk", police=PETIT)
    etiq(t, -0.06, -EX3_D_MM / 2 * k - 0.05, "B", ancre="north east", coul="otInk", police=PETIT)
    etiq(t, -10.1 * k, 1.1 * k, "buse", ancre="south", coul="otInk!85", police=PETIT)
    etiq(t, -5.5 * k, -1.3 * k, "électrode", ancre="north", coul="otInk!85", police=PETIT)
    etiq(t, -5.5 * k, -1.3 * k - 0.32, "de charge", ancre="north", coul="otInk!85", police=PETIT)
    etiq(t, xs + 0.09, 1.05, "support", ancre="south", coul="otInk!85", police=PETIT)
    return fin(t)


def ex3_champ():
    t = debut()
    k = 0.5                                     # cm par millimètre
    plaques(t, k, EX3_L_MM, EX3_D_MM, 0.1)
    for i in range(6):
        x = (0.5 + i) * k * 2
        etiq(t, x, EX3_D_MM / 2 * k + 0.1, "$+$", ancre="south", coul="otInk", police=TXT)
        etiq(t, x, -EX3_D_MM / 2 * k - 0.1, r"$-$", ancre="north", coul="otInk", police=TXT)
    for x in (0.6, 1.5, 4.5, 5.4):
        fleche(t, (x, 0.85), (x, -0.85), "cChamp", 1.0)
    etiq(t, 0.68, 0.5, r"$\vec{E}$", ancre="west", coul="cChamp")
    xg = 3.0
    t.append(rf"\fill[cEncre] ({f2(xg)},0) circle (0.09);")
    vecteur(t, (xg, 0), (xg, 0.8), "cForceE")
    etiq(t, xg + 0.12, 0.6, r"$\vec{F} = q\,\vec{E}$", ancre="west", coul="cForceE", police=PETIT)
    etiq(t, xg, -0.16, r"$q < 0$", ancre="north", coul="cEncre", police=PETIT)
    etiq(t, EX3_L_MM * k + 0.15, EX3_D_MM / 2 * k + 0.05, "plaque A", ancre="west", coul="otInk!85", police=PETIT)
    etiq(t, EX3_L_MM * k + 0.15, -EX3_D_MM / 2 * k - 0.05, "plaque B", ancre="west", coul="otInk!85", police=PETIT)
    return fin(t)


def ex3_comparaison():
    t = debut()
    lf = 6.0
    lp = lf * float(EX3_P / EX3_F)
    rect(t, (0, 1.2), (lf, 1.7), "cForceE!55", "cForceE", 0.7)
    rect(t, (0, 0.0), (lp, 0.5), "cPoids", "cPoids", 0.5)
    etiq(t, 0, 1.78, r"force électrique : $F = 1{,}80 \times 10^{-7}$ N", ancre="south west", coul="cForceE")
    etiq(t, 0, 0.58, r"poids : $P \approx 1{,}18 \times 10^{-9}$ N", ancre="south west", coul="cPoids")
    fleche(t, (1.1, -0.45), (lp + 0.06, 0.1), "cPoids", 0.8)
    etiq(t, 1.15, -0.45, "environ 153 fois plus petit", ancre="west", coul="cPoids", police=PETIT)
    etiq(t, lf, 0.25, "à la même échelle", ancre="east", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_dans_les_plaques():
    t = debut()
    g = Graphe(t, 0, 12, 0, F(3, 10), 6.0, 3.6, 1, F(1, 20), 2, F(1, 10), r"$x$ (mm)", r"$y$ (mm)", ydec=1)
    c = float(EX3_A) / (2 * EX3_V0 ** 2) / 1000          # y (mm) = c × x² (x en mm)
    courbe(t, [g.P(i * 0.1, c * (i * 0.1) ** 2) for i in range(121)], "cEncre")
    ys = float(EX3_YS_MM)
    pointille(t, g.P(0, ys), g.P(12, ys), "otInk")
    t.append(rf"\fill[cEncre] ({f2(g.X(12))},{f2(g.Y(ys))}) circle (0.07);")
    etiq(t, g.X(0.2), g.Y(ys) + 0.05, r"sortie : $y_S = 0{,}270$ mm", ancre="south west", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(0.2), g.Y(0.2), r"$y = 1{,}875\,x^2$ (en mètres)", ancre="west", coul="cEncre", police=PETIT, extra=BLANC)
    return fin(t)


def ex3_support():
    t = debut()
    g = Graphe(t, 0, 28, 0, 1, 7.0, 3.5, 2, F(1, 10), 4, F(1, 5), r"$x$ (mm)", r"$y$ (mm)", ydec=1)
    c = float(EX3_A) / (2 * EX3_V0 ** 2) / 1000
    xl, xs = EX3_L_MM, EX3_L_MM + EX3_DS_MM
    for coef, coul, yfin in ((1.0, "cEncre", float(EX3_Y_MM)), (float(EX3_Y2_MM / EX3_Y_MM), "cDeux", float(EX3_Y2_MM))):
        pts = [g.P(i * 0.1, coef * c * (i * 0.1) ** 2) for i in range(121)] + [g.P(xs, yfin)]
        courbe(t, pts, coul)
        t.append(rf"\fill[{coul}] ({f2(g.X(xs))},{f2(g.Y(yfin))}) circle (0.07);")
    pointille(t, g.P(xl / 2, 0), g.P(xl, float(EX3_YS_MM)), "cEncre")
    pointille(t, g.P(xl, 0), g.P(xl, 1), "otInk")
    rect(t, (g.X(xs), 0), (g.X(xs) + 0.12, g.Y(1)), "cSupport", "otInk!60", 0.5)
    etiq(t, g.X(xs) - 0.1, g.Y(EX3_Y_MM) + 0.06, r"$Y = 0{,}900$ mm", ancre="south east", coul="cEncre", police=PETIT, extra=BLANC)
    etiq(t, g.X(xs) - 0.1, g.Y(0.4), r"$q'$ : $0{,}600$ mm", ancre="north east", coul="cDeux", police=PETIT, extra=BLANC)
    etiq(t, g.X(xl) - 0.05, g.Y(0.92), "sortie des", ancre="east", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(xl) - 0.05, g.Y(0.8), "plaques", ancre="east", coul="otInk", police=PETIT, extra=BLANC)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le plongeon de haut vol
# ---------------------------------------------------------------------------
def ex4_enonce():
    """Scène à l'échelle : 0,20 cm par mètre ; O à la surface de l'eau, à l'aplomb du bord."""
    t = debut()
    k = float(EX4_ECHELLE)
    h = EX4_H * k
    t.append(rf"\fill[cEau] ({f2(-4 * k)},{f2(-1.3)}) rectangle ({f2(10 * k)},0);")
    rect(t, (-3.6 * k, -1.3), (-1.2 * k, h), "cTour!45", "otInk!60", 0.6)
    rect(t, (-1.2 * k, h - 0.08), (0, h), "otInk!55", "otInk!70", 0.5)
    t.append(rf"\fill[cInterdit!35] (0,-0.12) rectangle ({f2(EX4_SOCLE * k)},0);")
    trait(t, (0, 0), (EX4_SOCLE * k, 0), "cInterdit", 1.6)
    fleche(t, (0, 0), (9.2 * k, 0), GRIS, 0.7)
    fleche(t, (0, 0), (0, h + 0.7), GRIS, 0.7)
    etiq(t, 9.2 * k, 0.05, "x", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, 0.05, h + 0.7, "z", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.04, 0.04, "O", ancre="south west", coul=GRIS, police=PETIT)
    t.append(rf"\fill[otInk] (0,{f2(h)}) circle (0.06);")
    etiq(t, 0.08, h + 0.05, "G, au départ", ancre="south west", coul="otInk", police=PETIT)
    pointille(t, (0.1, h), (7.6 * k, h))
    cote(t, (7.6 * k, 0), (7.6 * k, h), r"$27{,}0$ m", coul="otInk!80", ancre="west", dx=0.06, dy=0)
    cote(t, (0, -0.45), (EX4_SOCLE * k, -0.45), r"$3{,}00$ m", coul="cInterdit", ancre="north", dy=-0.04, police=PETIT)
    etiq(t, -0.1, -0.95, "entrée interdite", ancre="west", coul="cInterdit", police=PETIT)
    etiq(t, -2.4 * k, h * 0.45, "tour", ancre="center", coul="otInk", police=PETIT, extra=", rotate=90")
    return fin(t)


def graphe4x(t, y0):
    t.append(rf"\begin{{scope}}[shift={{(0,{f2(y0)})}}]")
    g = Graphe(t, 0, 1, 0, 3, 6.0, 1.5, F(1, 10), F(1, 2), F(1, 5), 1, r"$t$ (s)", r"$v_x$ (m/s)", xdec=1)
    return g


def graphe4z(t):
    return Graphe(t, 0, 1, -10, 2, 6.0, 4.8, F(1, 10), 1, F(1, 5), 2, r"$t$ (s)", r"$v_z$ (m/s)", xdec=1)


def ex4_pointage():
    t = debut()
    g = graphe4z(t)
    trait(t, g.P(0, 0), g.P(1, 0), "otInk!60", 0.8)
    points(t, [g.P(a, c) for a, b, c in EX4_PTS], "cVitesse", 0.07)
    gx = graphe4x(t, 6.2)
    points(t, [gx.P(a, b) for a, b, c in EX4_PTS], "cVitesse", 0.07)
    t.append(r"\end{scope}")
    return fin(t)


def ex4_vitesse_initiale():
    t = debut()
    k = 1.6                                     # cm par m/s
    vx, vz = EX4_VX * k, float(EX4_VZ0) * k
    fleche(t, (0, 0), (vx + 0.7, 0), GRIS, 0.7)
    fleche(t, (0, 0), (0, vz + 0.6), GRIS, 0.7)
    etiq(t, vx + 0.7, -0.05, "x", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 0.05, vz + 0.6, "z", ancre="west", coul=GRIS, police=PETIT)
    pointille(t, (vx, 0), (vx, vz))
    pointille(t, (0, vz), (vx, vz))
    vecteur(t, (0, 0), (vx, vz), "cVitesse")
    vecteur(t, (0, 0), (vx, 0), "cVitesse!60", 1.3)
    vecteur(t, (0, 0), (0, vz), "cVitesse!60", 1.3)
    arc_angle(t, (0, 0), 1.1, 0, EX4_ALPHA, "otInk!70")
    etiq(t, 1.18 * cos(radians(EX4_ALPHA / 2)), 1.18 * sin(radians(EX4_ALPHA / 2)), r"$\alpha \approx 36{,}9°$", ancre="west", coul="otInk", police=PETIT)
    etiq(t, vx + 0.12, vz + 0.05, r"$v_0 = 2{,}50$ m/s", ancre="south west", coul="cVitesse")
    etiq(t, vx / 2, -0.1, r"$v_x = 2{,}00$ m/s", ancre="north", coul="otInk")
    etiq(t, -0.12, vz / 2, r"$v_z(0) = 1{,}50$ m/s", ancre="east", coul="otInk")
    return fin(t)


def ex4_pente():
    t = debut()
    g = graphe4z(t)
    trait(t, g.P(0, 0), g.P(1, 0), "otInk!60", 0.8)
    trait(t, g.P(0, EX4_VZ0), g.P(1, EX4_VZ0 - G), "cVitesse", 1.1)
    points(t, [g.P(a, c) for a, b, c in EX4_PTS], "cVitesse", 0.07)
    pointille(t, g.P(0, EX4_VZ0), g.P(1, EX4_VZ0), "otInk")
    pointille(t, g.P(1, EX4_VZ0), g.P(1, EX4_VZ0 - G), "otInk")
    etiq(t, g.X(0.5), g.Y(EX4_VZ0) + 0.05, r"$\Delta t = 1{,}00$ s", ancre="south", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(1) - 0.08, g.Y(-3.5), r"$\Delta v_z = -9{,}81$ m/s", ancre="east", coul="otInk", police=PETIT, extra=BLANC)
    etiq(t, g.X(0.05), g.Y(-7.2), r"$a_z = \dfrac{\Delta v_z}{\Delta t} = -9{,}81$ m/s²", ancre="west", coul=VERT, extra=BLANC)
    return fin(t)


def ex4_entree():
    t = debut()
    g = Graphe(t, 0, 6, 0, 28, 6.0, 5.6, F(1, 2), 2, 1, 4, r"$x$ (m)", r"$z$ (m)")
    vz0, gg = float(EX4_VZ0), float(G)
    n = 100
    courbe(t, [g.P(EX4_VX * EX4_TC * i / n, EX4_H + vz0 * EX4_TC * i / n - gg / 2 * (EX4_TC * i / n) ** 2) for i in range(n + 1)], "cTraj")
    t.append(rf"\fill[cInterdit!35] (0,0) rectangle ({f2(g.X(EX4_SOCLE))},0.14);")
    trait(t, (0, 0), (g.X(EX4_SOCLE), 0), "cInterdit", 1.6)
    etiq(t, g.X(EX4_SOCLE / 2), 0.2, "interdit", ancre="south", coul="cInterdit", police=PETIT, extra=BLANC)
    t.append(rf"\fill[cTraj] ({f2(g.X(EX4_XC))},0) circle (0.075);")
    etiq(t, g.X(EX4_XC) + 0.05, 0.12, r"$x \approx 5{,}01$ m", ancre="south west", coul="cTraj", police=PETIT, extra=BLANC)
    t.append(rf"\fill[otInk] (0,{f2(g.Y(EX4_H))}) circle (0.06);")
    etiq(t, g.X(2.6), g.Y(26), r"durée de la chute : $t \approx 2{,}50$ s", ancre="west", coul="cTraj", police=PETIT, extra=BLANC)
    return fin(t)


def ex4_energies():
    t = debut()
    k = 0.2 / 1000                              # cm par joule
    ep, ec0 = EX4_EP0 * k, EX4_EC0 * k
    ecf = (EX4_EP0 + EX4_EC0) * k
    rect(t, (0, 0), (1.4, ep), "cEp!25", "cEp", 0.7)
    rect(t, (0, ep), (1.4, ep + ec0), "cEc!70", "cEc", 0.7)
    rect(t, (3.4, 0), (4.8, ecf), "cEc!25", "cEc", 0.7)
    trait(t, (-0.3, 0), (5.4, 0), "otInk!70", 0.8)
    pointille(t, (1.4, ep + ec0), (3.4, ep + ec0), "otInk")
    etiq(t, 0.7, -0.1, "au départ", ancre="north", coul="otInk", police=PETIT)
    etiq(t, 4.1, -0.1, "à l’entrée dans l’eau", ancre="north", coul="otInk", police=PETIT)
    etiq(t, 0.7, ep / 2, r"$E_p$", coul="otInk")
    etiq(t, 0.7, ep / 2 - 0.45, r"$19{,}9$ kJ", coul="otInk", police=PETIT)
    etiq(t, -0.12, ep + ec0 / 2, r"$E_c = 0{,}23$ kJ", ancre="east", coul="cEc", police=PETIT)
    etiq(t, 4.1, ecf / 2, r"$E_c$", coul="otInk")
    etiq(t, 4.1, ecf / 2 - 0.45, r"$20{,}1$ kJ", coul="otInk", police=PETIT)
    etiq(t, 2.4, ep + ec0 + 0.1, r"$E_m$ conservée", ancre="south", coul=VERT, police=PETIT)
    return fin(t)


def ex4_comparaison():
    t = debut()
    ks, kv = 2.0, 0.06                          # cm par seconde, cm par km/h
    lignes = (("durée de la chute", ks, EX4_TC, float(EX4_T_MES), r"$2{,}50$ s", r"$2{,}55$ s", 2.6),
              ("vitesse d’entrée", kv, EX4_VE * 3.6, EX4_V_MES_KMH, r"$83{,}3$ km/h", r"$81$ km/h", 0.0))
    for nom, k, mod, mes, tmod, tmes, y in lignes:
        etiq(t, 0, y + 1.25, nom, ancre="west", coul="otInk")
        rect(t, (0, y + 0.55), (mod * k, y + 0.95), "cModele!45", "cModele", 0.6)
        rect(t, (0, y + 0.0), (mes * k, y + 0.4), "cMesure!45", "cMesure", 0.6)
        etiq(t, mod * k + 0.1, y + 0.75, f"modèle : {tmod}", ancre="west", coul="cModele", police=PETIT)
        etiq(t, mes * k + 0.1, y + 0.2, f"mesure : {tmes}", ancre="west", coul="cMesure", police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Deuxième loi de Newton};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le catapultage d’un avion", r"La pénalité au rugby", r"L’imprimante à jet d’encre", r"Type bac : le plongeon de haut vol"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx = 6.2, 3.9, 2.3
    kk = lx / EX2_PORTEE
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({f2(x0 + lx + 0.1)},{y0});")
    pts = [(x0 + EX2_VX * u * kk, y0 + (-float(G) / 2 * u * u + EX2_VZ * u) * kk) for u in [i * 2 * EX2_TS / 40 for i in range(41)]]
    courbe(t, pts, "cTraj", 1.2)
    return fin(t)


FIGURES = {
    "catapultage-sur-le-pont-du-porte-avions": ex1_enonce(),
    "vitesse-de-l-avion-pendant-le-catapultage": ex1_mesures(),
    "forces-sur-l-avion-catapulte": ex1_forces(),
    "acceleration-pente-de-la-droite": ex1_pente(),
    "somme-des-forces-horizontales": ex1_somme(),
    "position-de-l-avion-au-bout-de-la-catapulte": ex1_sortie(),
    "penalite-au-rugby": ex2_enonce(),
    "seul-le-poids-agit-sur-le-ballon": ex2_poids(),
    "coordonnees-de-la-vitesse-initiale-du-ballon": ex2_composantes(),
    "trajectoire-au-dessus-de-la-barre": ex2_barre(),
    "sommet-de-la-trajectoire-du-ballon": ex2_sommet(),
    "tete-d-imprimante-a-jet-d-encre": ex3_enonce(),
    "champ-et-force-entre-les-plaques": ex3_champ(),
    "force-electrique-et-poids-de-la-goutte": ex3_comparaison(),
    "trajectoire-de-la-goutte-entre-les-plaques": ex3_dans_les_plaques(),
    "deviation-de-la-goutte-sur-le-support": ex3_support(),
    "plongeon-de-haut-vol": ex4_enonce(),
    "vitesse-du-plongeur-par-pointage-video": ex4_pointage(),
    "vitesse-initiale-du-plongeur": ex4_vitesse_initiale(),
    "acceleration-verticale-du-plongeur": ex4_pente(),
    "point-d-entree-dans-l-eau": ex4_entree(),
    "energies-du-plongeur": ex4_energies(),
    "modele-et-mesures-du-plongeon": ex4_comparaison(),
    "carte-exercices-deuxieme-loi-de-newton": carte(),
}
