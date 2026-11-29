# -*- coding: utf-8 -*-
"""Figures de la notion « Décrire un mouvement » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque chronophotographie est calculée à partir des positions réelles et d’une échelle de longueur
(ECH_*, en mètres réels par cm de dessin) ; chaque vecteur vitesse est tracé depuis M_i, dans la direction de
M_iM_(i+1), avec une longueur v / échelle des vitesses (VEC_*, en m/s par cm). verif_508.py relit ces données.
"""
from math import asin, atan2, cos, degrees, log10, pi, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  gros/.style={leg,font=\otRegular\fontsize{11}{13}\selectfont},
  rappel/.style={otMuted,line width=0.45pt},
  traj/.style={otMuted,line width=0.5pt,dash pattern=on 2.5pt off 2pt},
  vit/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  dep/.style={otInk!55,line width=0.8pt,dash pattern=on 3pt off 1.5pt,-{Stealth[length=2mm]}},
  fl/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.6mm]}},
}
"""

FIGURES = {}


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pt(x, y, lab=None, ou="south", st="leg", col="otInk"):
    s = f"\\fill[{col}] ({x:.3f},{y:.3f}) circle (0.055);\n"
    if lab:
        d = {"south": (0, 0.08), "north": (0, -0.08), "east": (-0.1, 0), "west": (0.1, 0), "south west": (0.08, 0.06)}[ou]
        s += f"\\node[{st},anchor={ou}] at ({x + d[0]:.3f},{y + d[1]:.3f}) {{{lab}}};\n"
    return s


def fleche_vitesse(p, q, v, k):
    """Vecteur vitesse en p, dans la direction de pq, de longueur v / k (k en m/s par cm)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = sqrt(dx * dx + dy * dy)
    L = v / k
    return (p[0] + dx / n * L, p[1] + dy / n * L), f"\\draw[vit] ({p[0]:.3f},{p[1]:.3f}) -- ({p[0] + dx / n * L:.3f},{p[1] + dy / n * L:.3f});\n"


def barre_echelle(x, y, L, texte):
    return (f"\\draw[otInk!80,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x + L:.2f},{y:.2f});\n"
            f"\\draw[otInk!80,line width=0.8pt] ({x:.2f},{y - 0.07:.2f}) -- ({x:.2f},{y + 0.07:.2f}) ({x + L:.2f},{y - 0.07:.2f}) -- ({x + L:.2f},{y + 0.07:.2f});\n"
            f"\\node[leg,anchor=west] at ({x + L + 0.1:.2f},{y:.2f}) {{{texte}}};\n")


def fleche_echelle(x, y, L, texte):
    return (f"\\draw[vit] ({x:.2f},{y:.2f}) -- ({x + L:.2f},{y:.2f});\n"
            f"\\node[legR,anchor=west] at ({x + L + 0.1:.2f},{y:.2f}) {{{texte}}};\n")


# ====================================================================== cours : modéliser un ballon par un point
def ballon_point():
    s = "\\begin{tikzpicture}\n"
    xs = [0.4 + 1.3 * i for i in range(6)]
    ys = [0.4 + 2.6 * (x - 0.4) / 6.5 * (1 - (x - 0.4) / 6.5) * 2 for x in xs]
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in zip(xs, ys)) + "};\n"
    for i, (x, y) in enumerate(zip(xs, ys)):
        s += f"\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.6pt] ({x:.3f},{y:.3f}) circle (0.34);\n"
        a = radians(90 - 70 * i)
        s += f"\\fill[otInk] ({x + 0.24 * cos(a):.3f},{y + 0.24 * sin(a):.3f}) circle (0.05);\n"
        s += f"\\fill[red!75!black] ({x:.3f},{y:.3f}) circle (0.05);\n"
    s += f"\\draw[rappel] ({xs[1]:.3f},{ys[1]:.3f}) -- (1.95,2.0);\n\\node[legR,anchor=south] at (1.95,2.0) {{centre G}};\n"
    s += f"\\draw[rappel] ({xs[3] + 0.24 * cos(radians(90 - 210)):.3f},{ys[3] + 0.24 * sin(radians(90 - 210)):.3f}) -- (4.35,0.75);\n"
    s += "\\node[leg,anchor=north] at (4.35,0.75) {point marqué};\n"
    s += "\\node[legG,anchor=north west,align=left] at (0.0,-0.15) {modélisé par son centre G, le ballon suit\\\\une courbe simple ; on perd l’information\\\\sur sa rotation};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_point"] = ballon_point()


# ====================================================================== cours : relativité, point de la roue d’un vélo
R_ROUE, R_P = 0.75, 0.6         # rayon de la roue et distance du point P à l’axe (cm de dessin)
X0_ROUE = 2.0


def cycloide():
    s = "\\begin{tikzpicture}\n"
    # référentiel du vélo : l’axe est fixe, P décrit un cercle
    s += f"\\draw[otInk!75,line width=1.6pt] (0,0) circle ({R_ROUE});\n\\fill[otInk!70] (0,0) circle (0.06);\n"
    s += f"\\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] (0,0) circle ({R_P});\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) -- (0,{-R_P});\n" + pt(0, -R_P, None, col="red!75!black")
    s += f"\\node[legN,anchor=north] at (0,{-R_ROUE - 0.55:.2f}) {{dans le\\\\référentiel\\\\du vélo :\\\\un cercle}};\n"
    # référentiel terrestre : la roue roule sans glisser, P décrit une courbe en arches
    sol = -R_ROUE
    s += f"\\draw[otInk!70,line width=0.8pt] ({X0_ROUE - 0.9:.2f},{sol:.2f}) -- ({X0_ROUE + 2 * pi * R_ROUE + 0.9:.2f},{sol:.2f});\n"
    pts = []
    for k in range(121):
        th = 2 * pi * k / 120
        pts.append((X0_ROUE + R_ROUE * th - R_P * sin(th), -R_P * cos(th)))
    s += "\\draw[otGreenDark,line width=0.9pt] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + "};\n"
    for th, style in ((0, "otInk!35"), (pi, "otInk!75"), (2 * pi, "otInk!35")):
        xc = X0_ROUE + R_ROUE * th
        s += f"\\draw[{style},line width=1.4pt] ({xc:.3f},0) circle ({R_ROUE});\n\\fill[{style}] ({xc:.3f},0) circle (0.05);\n"
        px, py = xc - R_P * sin(th), -R_P * cos(th)
        s += f"\\draw[{style},line width=0.5pt] ({xc:.3f},0) -- ({px:.3f},{py:.3f});\n" + pt(px, py, None, col="red!75!black")
    s += f"\\node[legN,anchor=north] at ({X0_ROUE + pi * R_ROUE:.2f},{sol - 0.55:.2f}) {{référentiel terrestre :\\\\une courbe en arches}};\n"
    s += f"\\node[legR,anchor=south] at (0,{R_ROUE + 0.1:.2f}) {{point P}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_cycloide"] = cycloide()


# ====================================================================== cours : chronophotographies uniforme et accélérée
CHRONO_U = [0.3 + 1.2 * i for i in range(7)]
CHRONO_A = [0.3 + 0.18 * i * i for i in range(7)]


def chrono_cours():
    s = "\\begin{tikzpicture}\n"
    for xs, y, titre in ((CHRONO_U, 1.4, "rectiligne uniforme : distances égales"), (CHRONO_A, 0.0, "rectiligne accéléré : distances de plus en plus grandes")):
        s += f"\\draw[traj] (0,{y}) -- (7.6,{y});\n"
        for x in xs:
            s += pt(x, y)
        s += f"\\node[legN,anchor=south west] at (0,{y + 0.15:.2f}) {{{titre}}};\n"
    s += "\\node[legG,anchor=north west] at (0,-0.3) {même durée $\\Delta t$ entre deux positions successives};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chrono"] = chrono_cours()


# ====================================================================== cours : construire un vecteur vitesse
DT_C, ECH_C, VEC_C = 0.50, 1.0, 1.0      # s ; m réels par cm ; m/s par cm
CENTRE_C, RAYON_C = (3.0, -3.2), 4.0
PAS_C = 2 * asin(1.5 / 2 / RAYON_C)      # angle tel que M_iM_(i+1) = 1,5 cm, soit 1,5 m
POINTS_C = [(CENTRE_C[0] + RAYON_C * cos(radians(128) - k * PAS_C), CENTRE_C[1] + RAYON_C * sin(radians(128) - k * PAS_C)) for k in range(6)]


def vitesse_cours():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in POINTS_C) + "};\n"
    for i, (x, y) in enumerate(POINTS_C):
        s += pt(x, y, f"M$_{i}$", "south" if i < 3 else "west")
    m3, m4 = POINTS_C[3], POINTS_C[4]
    s += f"\\draw[dep] ({m3[0]:.3f},{m3[1]:.3f}) -- ({m4[0]:.3f},{m4[1]:.3f});\n"
    d = sqrt((m4[0] - m3[0]) ** 2 + (m4[1] - m3[1]) ** 2) * ECH_C
    bout, code = fleche_vitesse(m3, m4, d / DT_C, VEC_C)
    s += code + f"\\node[legR,anchor=south west] at ({bout[0] + 0.05:.3f},{bout[1] + 0.05:.3f}) {{$\\vec{{v}}_3$}};\n"
    s += barre_echelle(0, -2.4, 1.0, "$1$ m") + fleche_echelle(0, -2.9, 1.0, "$1$ m/s")
    s += "\\node[legG,anchor=west] at (2.6,-2.4) {$\\Delta t = 0{,}50$ s entre deux positions};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_vitesse"] = vitesse_cours()


# ====================================================================== exercice 1 : échelles de longueur et de durée
LONG1 = [("fourmi", 5e-3), ("avion", 70), ("Paris–New York", 5.8e6), ("Terre–Soleil", 1.5e11)]
DUREE1 = [("battement\\\\de cœur", 0.8), ("vol Paris–\\\\New York", 2.9e4), ("une année", 3.15e7)]


def axe_log(y, mini, maxi, cm_par_decade, items, unite, titre, alterne=True):
    s = f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,{y}) -- ({(maxi - mini) * cm_par_decade + 0.4:.2f},{y});\n"
    for e in range(mini, maxi + 1):
        x = (e - mini) * cm_par_decade
        s += f"\\draw[otInk!75,line width=0.5pt] ({x:.2f},{y - 0.07:.2f}) -- ({x:.2f},{y + 0.07:.2f});\n"
        if (e - mini) % 3 == 0:
            s += f"\\node[legG,anchor=north] at ({x:.2f},{y - 0.1:.2f}) {{$10^{{{e}}}$}};\n"
    s += f"\\node[legG,anchor=west] at ({(maxi - mini) * cm_par_decade + 0.45:.2f},{y:.2f}) {{{unite}}};\n"
    s += f"\\node[legN,anchor=south west] at (0,{y + 1.6:.2f}) {{{titre}}};\n"
    for i, (nom, v) in enumerate(items):
        x = (log10(v) - mini) * cm_par_decade
        s += f"\\fill[otOrange!85!black] ({x:.3f},{y:.2f}) circle (0.07);\n"
        h = 0.35 if i % 2 == 0 else 0.8          # étiquettes alternées : jamais deux noms côte à côte
        s += f"\\draw[rappel] ({x:.3f},{y + 0.08:.2f}) -- ({x:.3f},{y + h:.2f});\n\\node[leg,anchor=south] at ({x:.3f},{y + h:.2f}) {{{nom}}};\n"
    return s


def echelles(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += axe_log(3.4, -3, 12, 0.5, LONG1, "m", "longueurs")
    s += axe_log(0.0, -1, 8, 0.85, DUREE1, "s", "durées")
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (0,-0.75) {fourmi sur une table : centimètre et seconde\\\\"
              "avion Paris–New York : kilomètre et heure\\\\Terre autour du Soleil : $10^{11}$ m et année};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en1_echelles"] = echelles()
FIGURES["ex1_cor"] = echelles(cor=True)


# ====================================================================== exercice 2 : le passager du bus
ECH2 = 5.0          # m réels par cm
V_BUS, DT2 = 10.0, 2.0
L_BUS = 12.0


def bus(x, y):
    s = f"\\filldraw[fill=otNavy!12,draw=otInk!75,line width=0.7pt,rounded corners=3pt] ({x:.2f},{y + 0.18:.2f}) rectangle ({x + L_BUS / ECH2:.2f},{y + 0.85:.2f});\n"
    for k in range(4):
        wx = x + 0.15 + 0.55 * k
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.4pt] ({wx:.2f},{y + 0.5:.2f}) rectangle ({wx + 0.4:.2f},{y + 0.75:.2f});\n"
    for wx in (x + 0.45, x + L_BUS / ECH2 - 0.45):
        s += f"\\filldraw[fill=otInk!70,draw=otInk] ({wx:.2f},{y + 0.18:.2f}) circle (0.16);\n"
    s += f"\\fill[otOrange!85!black] ({x + 1.45:.2f},{y + 0.63:.2f}) circle (0.08);\n"      # tête du passager P
    return s


def arbre(x, y):
    return (f"\\fill[otInk!50] ({x - 0.04:.2f},{y:.2f}) rectangle ({x + 0.04:.2f},{y + 0.5:.2f});\n"
            f"\\fill[otGreen!70] ({x:.2f},{y + 0.75:.2f}) circle (0.3);\n")


def personne(x, y, col="otInk"):
    return (f"\\fill[{col}] ({x:.2f},{y + 0.72:.2f}) circle (0.08);\n\\draw[{col},line width=0.9pt] ({x:.2f},{y + 0.64:.2f}) -- ({x:.2f},{y + 0.3:.2f}) "
            f"({x - 0.12:.2f},{y:.2f}) -- ({x:.2f},{y + 0.3:.2f}) -- ({x + 0.12:.2f},{y:.2f}) ({x - 0.15:.2f},{y + 0.5:.2f}) -- ({x + 0.15:.2f},{y + 0.5:.2f});\n")


X_BUS1 = 1.0
X_BUS2 = X_BUS1 + V_BUS * DT2 / ECH2


def passager(cor=False):
    s = "\\begin{tikzpicture}\n"
    for y, x_bus, t in ((1.6, X_BUS1, "instant $t_1$"), (0.0, X_BUS2, "instant $t_2 = t_1 + 2{,}0$ s")):
        s += f"\\draw[otInk!70,line width=0.8pt] (-0.2,{y:.2f}) -- (7.9,{y:.2f});\n"
        s += arbre(0.3, y) + personne(0.85, y) + bus(x_bus, y)
        s += f"\\node[legN,anchor=north west] at (-0.2,{y - 0.05:.2f}) {{{t}}};\n"
    s += "\\node[leg,anchor=south] at (0.85,2.45) {A};\n"
    s += f"\\draw[rappel] ({X_BUS1 + 1.45:.2f},2.31) -- ({X_BUS1 + 1.45:.2f},2.75);\n\\node[leg,anchor=south] at ({X_BUS1 + 1.45:.2f},2.75) {{passager P}};\n"
    s += barre_echelle(4.6, 2.85, 1.0, "$5$ m")
    if cor:
        s += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({X_BUS1 + 1.45:.2f},2.2) -- ({X_BUS1 + 1.45:.2f},0.63);\n"
        s += f"\\draw[fl] ({X_BUS1 + 1.45:.2f},1.05) -- ({X_BUS2 + 1.45:.2f},1.05);\n"
        s += f"\\node[legV,anchor=south] at ({(X_BUS1 + X_BUS2) / 2 + 1.45:.2f},1.07) {{$20$ m par rapport au sol}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_bus"] = passager()
FIGURES["ex2_cor"] = passager(cor=True)


# ====================================================================== exercice 3 : trois trajectoires
def trajectoires(cor=False):
    s = "\\begin{tikzpicture}\n"
    # (a) chute verticale : distances croissantes
    for i in range(6):
        s += pt(0.6, 2.5 - 0.065 * ((i + 1) ** 2 - 1))
    s += "\\draw[traj] (0.6,2.5) -- (0.6,0.0);\n"
    # (b) point d’un disque qui tourne régulièrement
    for k in range(8):
        a = radians(45 * k)
        s += pt(3.2 + 0.95 * cos(a), 1.2 + 0.95 * sin(a))
    s += "\\draw[traj] (3.2,1.2) circle (0.95);\n"
    # (c) balle lancée : abscisse uniforme, ordonnée parabolique
    xs = [5.0 + 0.45 * i for i in range(7)]
    ys = [0.2 + 2.0 * (1 - ((x - 6.35) / 1.35) ** 2) for x in xs]
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in zip(xs, ys)) + "};\n"
    for x, y in zip(xs, ys):
        s += pt(x, y)
    for x, lettre in ((0.6, "a"), (3.2, "b"), (6.35, "c")):
        s += f"\\node[legN,anchor=north] at ({x},-0.2) {{({lettre})}};\n"
    if cor:
        for x, t in ((0.6, "rectiligne\\\\accéléré"), (3.2, "circulaire\\\\uniforme"), (6.35, "curviligne")):
            s += f"\\node[legV,anchor=north] at ({x},-0.65) {{{t}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_trajectoires"] = trajectoires()
FIGURES["ex3_cor"] = trajectoires(cor=True)


# ====================================================================== exercice 4 : le skateur (rectiligne uniforme)
DT4, ECH4, VEC4 = 0.20, 0.50, 5.0
X4 = [0.70 * i for i in range(6)]            # positions réelles (m)


def skate(cor=False):
    s = "\\begin{tikzpicture}\n"
    pts = [(0.5 + x / ECH4, 0.6) for x in X4]
    s += f"\\draw[traj] (0.2,0.6) -- ({pts[-1][0] + 0.5:.2f},0.6);\n"
    for i, (x, y) in enumerate(pts):
        s += pt(x, y, f"M$_{i}$", "north")
    s += barre_echelle(0.5, -0.4, 1.0, "$0{,}50$ m") + "\\node[legG,anchor=west] at (4.0,-0.4) {$\\Delta t = 0{,}20$ s};\n"
    if cor:
        for i in (1, 2, 3, 4):
            v = (X4[i + 1] - X4[i]) / DT4
            s += fleche_vitesse(pts[i], pts[i + 1], v, VEC4)[1]
        s += f"\\node[legR,anchor=south] at ({pts[2][0] + 0.35:.2f},0.68) {{$\\vec{{v}}_2$}};\n"
        s += fleche_echelle(0.5, -0.95, 1.0, "$5$ m/s")
    return s + "\\end{tikzpicture}"


FIGURES["en4_skate"] = skate()
FIGURES["ex4_cor"] = skate(cor=True)


# ====================================================================== exercice 5 : 100 m (temps de passage tous les 10 m)
T5 = [0, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58]
K5 = 0.08            # cm par mètre
KV5 = 0.12           # cm par m/s (barres)


def sprint(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!75,line width=0.8pt] (0,0) -- ({100 * K5:.2f},0);\n"
    for k in range(11):
        x = 10 * k * K5
        s += f"\\draw[otInk!75,line width=0.6pt] ({x:.2f},-0.08) -- ({x:.2f},0.08);\n\\node[legG,anchor=north] at ({x:.2f},-0.1) {{${10 * k}$}};\n"
        if k:
            yh = 0.35 if k % 2 else 0.85
            s += f"\\draw[rappel] ({x:.2f},0.1) -- ({x:.2f},{yh:.2f});\n\\node[leg,anchor=south] at ({x:.2f},{yh:.2f}) {{${fr(T5[k], 2)}$}};\n"
    s += f"\\node[legG,anchor=west] at ({100 * K5 + 0.35:.2f},-0.25) {{m}};\n"
    s += "\\node[legN,anchor=south west] at (0,1.25) {temps de passage (s),\\\\mesurés depuis le coup de pistolet};\n"
    if cor:
        base = -2.9
        for k in range(10):
            v = 10 / (T5[k + 1] - T5[k])
            x = (10 * k + 5) * K5
            s += f"\\fill[otGreenDark!55] ({x - 0.28:.2f},{base:.2f}) rectangle ({x + 0.28:.2f},{base + v * KV5:.3f});\n"
            s += f"\\node[leg,anchor=south,font=\\otRegular\\fontsize{{8}}{{10}}\\selectfont] at ({x:.2f},{base + v * KV5 + 0.03:.3f}) {{${fr(v, 1)}$}};\n"
        s += f"\\draw[otInk!70,line width=0.6pt] (0,{base:.2f}) -- ({100 * K5:.2f},{base:.2f});\n"
        s += f"\\node[legV,anchor=north west] at (0,{base - 0.1:.2f}) {{vitesse moyenne sur chaque tranche de $10$ m (m/s)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_sprint"] = sprint()
FIGURES["ex5_cor"] = sprint(cor=True)


# ====================================================================== exercice 6 : palet sur une table inclinée
DT6, ECH6, VEC6 = 0.10, 0.05, 1.0            # s ; m réels par cm ; m/s par cm (vecteur = moitié de M_iM_(i+1) sur la figure)
P6 = [(0.05 * i, -0.005 * i * i) for i in range(7)]      # positions réelles (m) : x = 0,05 i ; y = -0,005 i²


def palet(cor=False):
    s = "\\begin{tikzpicture}\n"
    pts = [(0.3 + x / ECH6, y / ECH6) for x, y in P6]
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + "};\n"
    for i, (x, y) in enumerate(pts):
        s += pt(x, y, f"M$_{i}$", "south west")
    s += barre_echelle(3.3, 0.3, 1.0, "$5$ cm en réalité") + "\\node[legG,anchor=west] at (3.3,-0.2) {$\\Delta t = 0{,}10$ s};\n"
    if cor:
        for i in (1, 3, 5):
            dx, dy = P6[i + 1][0] - P6[i][0], P6[i + 1][1] - P6[i][1]
            v = sqrt(dx * dx + dy * dy) / DT6
            bout, code = fleche_vitesse(pts[i], pts[i + 1], v, VEC6)
            s += code + f"\\node[legR,anchor=north east] at ({bout[0] - 0.05:.3f},{bout[1] - 0.05:.3f}) {{$\\vec{{v}}_{i}$}};\n"
        s += fleche_echelle(0.3, -4.3, 1.0, "$1$ m/s")
    return s + "\\end{tikzpicture}"


FIGURES["en6_palet"] = palet()
FIGURES["ex6_cor"] = palet(cor=True)


# ====================================================================== exercice 7 : le tapis roulant
V_TAPIS, V_PERS, VEC7 = 0.80, 1.0, 0.5


def tapis(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt,rounded corners=6pt] (0,0) rectangle (8.0,0.3);\n"
    for x in (0.15, 7.85):
        s += f"\\filldraw[fill=otInk!45,draw=otInk!75] ({x},0.15) circle (0.12);\n"
    s += personne(2.6, 0.3, "otNavy")
    s += f"\\draw[vit] (2.85,1.25) -- ({2.85 + V_PERS / VEC7:.2f},1.25);\n"
    s += f"\\node[legR,anchor=south] at ({2.85 + V_PERS / VEC7 / 2:.2f},1.3) {{personne / tapis : $1{{,}}0$ m/s}};\n"
    s += f"\\draw[otInk!75,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (5.4,-0.35) -- ({5.4 + V_TAPIS / VEC7:.2f},-0.35);\n"
    s += f"\\node[leg,anchor=north] at ({5.4 + V_TAPIS / VEC7 / 2:.2f},-0.45) {{tapis / sol : $0{{,}}80$ m/s}};\n"
    s += "\\node[legG,anchor=north west] at (0,-0.45) {échelle : $1$ cm pour $0{,}5$ m/s};\n"
    if cor:
        y = -1.6
        s += f"\\draw[otInk!75,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (0.3,{y}) -- ({0.3 + V_TAPIS / VEC7:.2f},{y});\n"
        s += f"\\draw[vit] ({0.3 + V_TAPIS / VEC7:.2f},{y}) -- ({0.3 + (V_TAPIS + V_PERS) / VEC7:.2f},{y});\n"
        s += f"\\draw[fl] (0.3,{y - 0.35}) -- ({0.3 + (V_TAPIS + V_PERS) / VEC7:.2f},{y - 0.35});\n"
        s += f"\\node[legV,anchor=west] at ({0.4 + (V_TAPIS + V_PERS) / VEC7:.2f},{y - 0.2:.2f}) {{personne / sol :\\\\$0{{,}}80 + 1{{,}}0 = 1{{,}}8$ m/s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_tapis"] = tapis()
FIGURES["ex7_cor"] = tapis(cor=True)


# ====================================================================== exercice 8 : chute d’une bille
DT8, ECH8, VEC8 = 0.050, 0.05, 2.0
Y8 = [0.0, 0.037, 0.098, 0.184, 0.294, 0.429]      # distances depuis M0 (m), au millimètre ; M0 est pris 0,05 s après le lâcher


def chute(cor=False):
    s = "\\begin{tikzpicture}\n"
    pts = [(1.0, -y / ECH8) for y in Y8]
    for i, (x, y) in enumerate(pts):
        s += pt(x, y, f"M$_{i}$", "east")
    s += barre_echelle(4.0, -0.2, 1.0, "$5$ cm en réalité") + "\\node[legG,anchor=west] at (4.0,-0.7) {$\\Delta t = 0{,}050$ s};\n"
    if cor:
        for i in (0, 1, 2, 3, 4):
            v = (Y8[i + 1] - Y8[i]) / DT8
            bout, code = fleche_vitesse(pts[i], pts[i + 1], v, VEC8)
            s += code + f"\\node[legR,anchor=west] at (1.12,{(pts[i][1] + bout[1]) / 2:.3f}) {{$\\vec{{v}}_{i}$ : ${fr(v, 2)}$ m/s}};\n"
        s += f"\\draw[vit] (4.3,-1.4) -- (4.3,-2.4);\n\\node[legR,anchor=west] at (4.4,-1.9) {{$2$ m/s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_chute"] = chute()
FIGURES["ex8_cor"] = chute(cor=True)


# ====================================================================== exercice 9 : la voiture (Python)
X9, DT9, ECH9, VEC9 = [0, 8, 17, 27, 38], 1.0, 5.0, 10.0


def voiture(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!12] (0,0.25) rectangle (8.3,0.95);\n\\draw[white,line width=1pt,dash pattern=on 6pt off 4pt] (0,0.6) -- (8.3,0.6);\n"
    pts = [(0.3 + x / ECH9, 0.6) for x in X9]
    for i, (x, y) in enumerate(pts):
        s += pt(x, y)
        s += f"\\node[leg,anchor=north] at ({x:.2f},0.2) {{M$_{i}$}};\n\\node[legG,anchor=north] at ({x:.2f},-0.2) {{${X9[i]}$ m}};\n"
    s += barre_echelle(0.3, -0.85, 1.0, "$5$ m") + "\\node[legG,anchor=west] at (3.0,-0.85) {$\\Delta t = 1{,}0$ s};\n"
    if cor:
        for i in range(4):
            v = (X9[i + 1] - X9[i]) / DT9
            s += fleche_vitesse(pts[i], pts[i + 1], v, VEC9)[1]
            s += f"\\node[legR,anchor=south] at ({pts[i][0] + v / VEC9 / 2:.2f},1.0) {{${v:.0f}$ m/s}};\n"
        s += fleche_echelle(5.3, -0.85, 1.0, "$10$ m/s")
    return s + "\\end{tikzpicture}"


FIGURES["en9_voiture"] = voiture()
FIGURES["ex9_cor"] = voiture(cor=True)


# ====================================================================== exercice 10 : la Terre en mouvement
R_TERRE, T_ROT = 6.38e6, 86164
D_TS, T_REV = 1.50e11, 3.156e7


def terre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=otSky,outer color=otNavy!45] (0,0) circle (1.1);\n\\fill[otInk] (0,0) circle (0.05);\n"
    s += "\\node[leg,anchor=north] at (0,-0.05) {N};\n"
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2mm]}] (-40:0.55) arc[start angle=-40,end angle=60,radius=0.55];\n"
    s += pt(1.1, 0, "P", "west")
    s += "\\draw[vit] (1.1,0) -- (1.1,1.0);\n"
    s += "\\node[legN,anchor=north] at (0,-1.3) {référentiel géocentrique\\\\(vu du pôle Nord)};\n"
    s += "\\fill[yellow!80!orange] (4.6,0) circle (0.35);\n\\node[leg,anchor=north] at (4.6,-0.4) {Soleil};\n"
    s += "\\draw[traj] (4.6,0) circle (1.6);\n"
    s += "\\shade[inner color=otSky,outer color=otNavy!45] (6.2,0) circle (0.18);\n\\draw[vit] (6.2,0.2) -- (6.2,1.2);\n"
    s += "\\node[leg,anchor=north west] at (6.3,-0.12) {Terre};\n"
    s += "\\node[legN,anchor=north] at (4.6,-1.75) {référentiel héliocentrique\\\\(échelles non respectées)};\n"
    if cor:
        s += "\\node[legV,anchor=west] at (1.2,0.75) {$465$ m/s};\n\\node[legV,anchor=west] at (6.3,1.0) {$30$ km/s};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_terre"] = terre()
FIGURES["ex10_cor"] = terre(cor=True)


# ====================================================================== exercice 11 : le palet de curling (ralenti)
X11, DT11, ECH11, VEC11 = [0, 2.0, 3.8, 5.4, 6.8, 8.0], 1.0, 1.0, 2.0


def curling(cor=False):
    s = "\\begin{tikzpicture}\n"
    pts = [(0.3 + x / ECH11, 0.5) for x in X11]
    s += "\\fill[otSky] (0,0.15) rectangle (8.6,0.85);\n"
    for i, (x, y) in enumerate(pts):
        s += pt(x, y, f"M$_{i}$", "north")
    s += barre_echelle(0.3, -0.5, 1.0, "$1$ m") + "\\node[legG,anchor=west] at (2.8,-0.5) {$\\Delta t = 1{,}0$ s};\n"
    if cor:
        for i in range(5):
            v = (X11[i + 1] - X11[i]) / DT11
            bout, code = fleche_vitesse(pts[i], pts[i + 1], v, VEC11)
            s += code + f"\\node[legR,anchor=south] at ({(pts[i][0] + bout[0]) / 2:.2f},0.58) {{${fr(v)}$}};\n"
        s += fleche_echelle(5.2, -0.5, 1.0, "$2$ m/s") + "\\node[legR,anchor=south west] at (0,1.0) {vitesses en m/s};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_curling"] = curling()
FIGURES["ex11_cor"] = curling(cor=True)


# ====================================================================== exercice 12 : la grande roue
R12, T12, DT12, ECH12, VEC12 = 25.0, 360.0, 30.0, 10.0, 0.5


def angle12(i):
    return radians(-90 + 360 * DT12 / T12 * i)


def roue(cor=False):
    s = "\\begin{tikzpicture}\n"
    R = R12 / ECH12
    s += f"\\draw[otInk!35,line width=0.8pt] (0,0) circle ({R});\n"
    s += f"\\draw[otInk!60,line width=1.4pt] (0,0) -- (-1.3,{-R - 0.55:.2f}) (0,0) -- (1.3,{-R - 0.55:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (-2.2,{-R - 0.55:.2f}) -- (2.2,{-R - 0.55:.2f});\n"
    pts = [(R * cos(angle12(i)), R * sin(angle12(i))) for i in range(13)]
    for i in range(12):
        x, y = pts[i]
        lab = f"M$_{i}$" if i in (0, 1, 2, 3) else None
        s += pt(x, y, lab, "west" if i else "north")
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2mm]}] (-30:0.6) arc[start angle=-30,end angle=60,radius=0.6];\n"
    s += barre_echelle(-2.6, 3.1, 1.0, "$10$ m") + "\\node[legG,anchor=west] at (0.4,3.1) {$\\Delta t = 30$ s};\n"
    if cor:
        corde = 2 * R12 * sin(radians(360 * DT12 / T12 / 2))
        v = corde / DT12
        for i in (0, 3, 6, 9):
            bout, code = fleche_vitesse(pts[i], pts[i + 1], v, VEC12)
            s += code
        s += fleche_echelle(-2.6, -3.75, 1.0, "$0{,}5$ m/s")
        s += f"\\node[legV,anchor=west] at (0.4,-3.75) {{$v \\approx {fr(v, 2)}$ m/s partout}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_roue"] = roue()
FIGURES["ex12_cor"] = roue(cor=True)


# ====================================================================== schémas supplémentaires des corrigés (consigne du 23/11)
def bus_referentiel():
    """Exercice 2, question 4 : dans le référentiel du bus, le bus reste fixe et l’arbre et A reculent de 20 m."""
    s = "\\begin{tikzpicture}\n"
    xb = 4.0
    recul = V_BUS * DT2 / ECH2            # 4,0 cm sur le schéma, soit 20 m
    for y, decal, t in ((1.6, 0.0, "instant $t_1$"), (0.0, -recul, "instant $t_2$")):
        s += f"\\draw[otInk!70,line width=0.8pt] (-1.2,{y:.2f}) -- (6.7,{y:.2f});\n"
        s += arbre(xb - 0.7 + decal, y) + personne(xb - 0.15 + decal, y) + bus(xb, y)
        s += f"\\node[legN,anchor=north west] at (4.3,{y - 0.05:.2f}) {{{t}}};\n"
    s += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({xb - 0.15:.2f},1.55) -- ({xb - 0.15:.2f},1.1);\n"
    s += f"\\draw[fl] ({xb - 0.15:.2f},1.1) -- ({xb - 0.15 - recul:.2f},1.1);\n"
    s += f"\\node[legV,anchor=south] at ({xb - 0.15 - recul / 2:.2f},1.12) {{A recule de $20$ m}};\n"
    s += "\\node[legN,anchor=south west] at (-1.2,2.55) {référentiel du bus : le bus ne bouge pas};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor2"] = bus_referentiel()

V_ENFANT = 1.0


def contresens():
    """Exercice 7, question 5 : vitesse du tapis (0,80 m/s vers l’avant) et de l’enfant par rapport au tapis (1,0 m/s vers l’arrière)."""
    s = "\\begin{tikzpicture}\n"
    x0 = 0.5
    xt = x0 + V_TAPIS / VEC7
    xe = xt - V_ENFANT / VEC7
    s += f"\\draw[otInk!75,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({x0},1.0) -- ({xt:.2f},1.0);\n"
    s += f"\\node[leg,anchor=west] at (3.2,1.0) {{tapis / sol : $0{{,}}80$ m/s vers l’avant}};\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({xt:.2f},1.0) -- ({xt:.2f},0.55);\n"
    s += f"\\draw[vit] ({xt:.2f},0.55) -- ({xe:.2f},0.55);\n"
    s += f"\\node[legR,anchor=west] at (3.2,0.55) {{enfant / tapis : $1{{,}}0$ m/s vers l’arrière}};\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({x0},1.0) -- ({x0},0.1) ({xe:.2f},0.55) -- ({xe:.2f},0.1);\n"
    s += f"\\draw[fl] ({x0},0.1) -- ({xe:.2f},0.1);\n"
    s += f"\\node[legV,anchor=west] at (3.2,0.1) {{enfant / sol : $0{{,}}20$ m/s vers l’arrière}};\n"
    s += "\\node[legG,anchor=north west] at (0,-0.25) {échelle : $1$ cm pour $0{,}5$ m/s ; « avant » = sens du tapis};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor2"] = contresens()

K11B = 0.74          # cm par mètre
X11_PREVU = [9.0, 9.8, 10.4, 10.8, 11.0]


def curling_prevision():
    """Exercice 11, question 5 : positions mesurées, positions prévues (écarts qui diminuent de 0,2 m), cible à 10 m."""
    s = "\\begin{tikzpicture}\n\\fill[otSky] (-0.2,-0.25) rectangle (8.6,0.3);\n"
    for x in X11:
        s += f"\\fill[otInk] ({x * K11B:.3f},0) circle (0.055);\n"
    for x in X11_PREVU:
        s += f"\\filldraw[fill=white,draw=otGreenDark,line width=0.6pt] ({x * K11B:.3f},0) circle (0.045);\n"
    xc = 10 * K11B
    s += f"\\draw[red!75!black,line width=1.0pt] ({xc:.3f},-0.35) -- ({xc:.3f},0.75);\n\\node[legR,anchor=south] at ({xc:.3f},0.75) {{cible : $10$ m}};\n"
    s += f"\\node[leg,anchor=north] at (0,-0.3) {{M$_0$}};\n\\node[leg,anchor=north] at ({8.0 * K11B:.3f},-0.3) {{M$_5$}};\n"
    s += f"\\draw[rappel] ({11.0 * K11B:.3f},-0.06) -- ({11.0 * K11B:.3f},-0.55);\n\\node[legV,anchor=north] at ({11.0 * K11B:.3f},-0.55) {{arrêt : $11{{,}}0$ m}};\n"
    s += "\\fill[otInk] (0.0,-1.35) circle (0.045);\n\\node[leg,anchor=west] at (0.15,-1.35) {positions mesurées};\n"
    s += "\\filldraw[fill=white,draw=otGreenDark,line width=0.6pt] (4.4,-1.35) circle (0.045);\n\\node[legV,anchor=west] at (4.55,-1.35) {positions prévues};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor2"] = curling_prevision()


# ====================================================================== reprise du 27/11 (audit) : Python qui trace, vecteurs demandés
def chute_v1_v3():
    """Ex. 8 Q4 : seulement v1 et v3, échelle 1 cm pour 2 m/s."""
    s = "\\begin{tikzpicture}\n"
    pts = [(1.0, -y / ECH8) for y in Y8]
    for i, (x, y) in enumerate(pts):
        s += pt(x, y, f"M$_{i}$", "east")
    for i in (1, 3):
        v = (Y8[i + 1] - Y8[i]) / DT8
        bout, code = fleche_vitesse(pts[i], pts[i + 1], v, VEC8)
        s += code + f"\\node[legR,anchor=west] at (1.12,{(pts[i][1] + bout[1]) / 2:.3f}) {{$\\vec{{v}}_{i}$ : ${fr(v, 2)}$ m/s}};\n"
    s += f"\\draw[vit] (4.3,-1.4) -- (4.3,-2.4);\n\\node[legR,anchor=west] at (4.4,-1.9) {{$2$ m/s}};\n"
    s += "\\node[legG,anchor=west,align=left] at (4.0,-3.4) {verticaux, vers le bas ;\\\\$\\vec{v}_3$ plus long que $\\vec{v}_1$};\n"
    return s + "\\end{tikzpicture}"


DT_PY = 0.10
X_PY = [0, 0.3, 0.6, 0.9, 1.2, 1.5]
Y_PY = [0, 0.35, 0.6, 0.75, 0.8, 0.75]
ECH_PY = 20          # coordonnées du vecteur vitesse divisées par 20 dans le programme


def graphe_python(xs, ys, vecs, xmax, ymax, pas_x, pas_y, k, titre_x="$x$ (m)", titre_y="$y$ (m)", nd=1):
    """Figure telle que la trace le programme : points des positions et flèches des vecteurs vitesse (k cm par m)."""
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle ({xmax * k:.2f},{ymax * k:.2f});\n"
    v = 0.0
    while v <= xmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * k:.3f},0) -- ({v * k:.3f},-0.07);\n\\node[leg,anchor=north] at ({v * k:.3f},-0.08) {{${fr(v, nd)}$}};\n"
        v += pas_x
    v = 0.0
    while v <= ymax + 1e-9 and pas_y:
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{v * k:.3f}) -- (-0.07,{v * k:.3f});\n\\node[leg,anchor=east] at (-0.08,{v * k:.3f}) {{${fr(v, nd)}$}};\n"
        v += pas_y
    s += f"\\node[leg,anchor=north] at ({xmax * k / 2:.2f},-0.5) {{{titre_x}}};\n"
    if pas_y:
        s += f"\\node[leg,anchor=south west] at (0.0,{ymax * k + 0.05:.2f}) {{{titre_y}}};\n"
    for (x, y), (vx, vy) in zip(zip(xs, ys), vecs):
        s += f"\\draw[red!75!black,line width=1.0pt,-{{Stealth[length=2mm]}}] ({x * k:.3f},{y * k:.3f}) -- ({(x + vx) * k:.3f},{(y + vy) * k:.3f});\n"
    for x, y in zip(xs, ys):
        s += f"\\fill[otNavy] ({x * k:.3f},{y * k:.3f}) circle (0.07);\n"
    return s + "\\end{tikzpicture}"


VECS_PY = [((X_PY[i + 1] - X_PY[i]) / DT_PY / ECH_PY, (Y_PY[i + 1] - Y_PY[i]) / DT_PY / ECH_PY) for i in range(len(X_PY) - 1)]
X9_PY = [0, 8, 17, 27, 38]
VECS9_PY = [((X9_PY[i + 1] - X9_PY[i]) / 1.0 / 2, 0) for i in range(len(X9_PY) - 1)]

FIGURES["ex8_cor4"] = chute_v1_v3()
FIGURES["c_python"] = graphe_python(X_PY, Y_PY, VECS_PY, 1.7, 1.0, 0.5, 0.5, 3.6)
FIGURES["ex9_cor6"] = graphe_python(X9_PY, [2] * 5, VECS9_PY, 45, 4, 10, 0, 0.14, titre_x="$x$ (m)", nd=0)
