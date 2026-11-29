# -*- coding: utf-8 -*-
"""Figures de la notion « La matière dans l'Univers » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : diamètres, distances au Soleil et masses volumiques des planètes (PLANETES), échelle des tailles
(TAILLES, en puissances de dix), compositions en masse (UNIVERS, CORPS), trajectoire de transfert Terre-Mars
(demi-ellipse tangente aux deux orbites) : tout est défini ici et relu par verif_522.py.
"""
import math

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
  flO/.style={otOrange,line width=1.1pt,-{Stealth[length=2.3mm]}},
  orbite/.style={otInk!45,line width=0.6pt},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== données des planètes
# nom, diamètre (km), distance moyenne au Soleil (millions de km), masse volumique (g/cm³), couleur, tellurique
PLANETES = [
    ("Mercure", 4880, 58, 5.4, "otInk!45", True),
    ("Vénus", 12100, 108, 5.2, "orange!55", True),
    ("Terre", 12760, 150, 5.5, "blue!55", True),
    ("Mars", 6790, 228, 3.9, "red!60", True),
    ("Jupiter", 142980, 778, 1.3, "brown!45!orange", False),
    ("Saturne", 120540, 1430, 0.69, "yellow!55!brown", False),
    ("Uranus", 51120, 2870, 1.3, "cyan!45", False),
    ("Neptune", 49530, 4500, 1.6, "blue!40", False),
]
UA_MKM = 150          # 1 ua = 150 millions de km
C_KMS = 3.0e5         # vitesse de la lumière (km/s)


# ====================================================================== cours 1 : les structures emboîtées
def structure():
    s = "\\filldraw[fill=otNavy!4,draw=otNavy!70,line width=0.7pt,rounded corners=5pt] (0,0) rectangle (8.4,5.2);\n"
    s += "\\node[legN,anchor=north west] at (0.15,5.1) {Univers : des milliards de galaxies};\n"
    s += "\\filldraw[fill=otNavy!8,draw=otNavy!70,line width=0.7pt,rounded corners=5pt] (0.3,0.2) rectangle (8.1,4.45);\n"
    s += "\\node[legN,anchor=north west] at (0.45,4.35) {notre galaxie : la Voie lactée};\n"
    s += "\\filldraw[fill=yellow!8,draw=otOrange!80!black,line width=0.7pt,rounded corners=5pt] (0.6,0.4) rectangle (7.8,3.7);\n"
    s += "\\node[legO,anchor=north west] at (0.75,3.6) {système solaire : le Soleil et $8$ planètes};\n"
    s += "\\filldraw[fill=blue!5,draw=blue!60!black,line width=0.7pt,rounded corners=5pt] (0.9,0.6) rectangle (4.9,2.95);\n"
    s += "\\node[legB,anchor=north west] at (1.05,2.85) {la Terre et la Lune};\n"
    s += "\\fill[blue!55] (2.1,1.95) circle (0.26);\n\\node[leg,anchor=north] at (2.1,1.6) {Terre\\\\(planète)};\n"
    s += "\\fill[otInk!40] (3.9,1.95) circle (0.1);\n\\node[leg,anchor=north] at (3.9,1.6) {Lune\\\\(satellite)};\n"
    s += "\\fill[yellow!70!orange] (6.35,2.15) circle (0.5);\n\\node[leg,anchor=north] at (6.35,1.57) {Soleil\\\\(étoile)};\n"
    return tikz(s)


FIGURES["c_structure"] = structure()


# ====================================================================== cours 2 et exercice 3 : les huit planètes
X_PL = [0, 0.85, 1.7, 2.55, 4.0, 5.75, 7.2, 8.15]
K_PL = 0.66 / (142980 / 2)       # cm par km : rayon de Jupiter = 0,72 cm (tailles à l'échelle)


def planetes(mode="cours"):
    """mode : 'cours' (noms + groupes), 'en' (numéros), 'cor' (noms + groupes)."""
    s = ""
    for i, (nom, d, _, _, col, _) in enumerate(PLANETES):
        x, r = X_PL[i], d / 2 * K_PL
        if nom == "Saturne":
            s += f"\\draw[yellow!45!brown,line width=1.1pt] ({x:.2f},0) ellipse ({1.45 * r:.3f} and {0.3 * r:.3f});\n"
        s += f"\\fill[{col}] ({x:.2f},0) circle ({r:.3f});\n"
        y = -0.95 if i % 2 == 0 else -1.45
        s += f"\\draw[rappel] ({x:.2f},{-r - 0.06:.2f}) -- ({x:.2f},{y:.2f});\n"
        if mode == "en":
            s += f"\\node[legN,num,anchor=north] at ({x:.2f},{y:.2f}) {{{i + 1}}};\n"
        else:
            s += f"\\node[leg,anchor=north] at ({x:.2f},{y:.2f}) {{{nom}}};\n"
    if mode != "en":
        s += "\\draw[otOrange!80!black,line width=0.7pt] (-0.2,0.22) -- (-0.2,0.32) -- (2.75,0.32) -- (2.75,0.22);\n"
        s += "\\node[legO,anchor=south] at (1.27,0.36) {planètes telluriques\\\\(rocheuses)};\n"
        s += "\\draw[blue!60!black,line width=0.7pt] (3.25,0.76) -- (3.25,0.86) -- (8.5,0.86) -- (8.5,0.76);\n"
        s += "\\node[legB,anchor=south] at (5.9,0.9) {planètes géantes gazeuses};\n"
    s += "\\node[legG,anchor=north] at (3.95,-2.0) {tailles des planètes à l’échelle ; distances non respectées};\n"
    return tikz(s)


FIGURES["c_systeme"] = planetes("cours")
FIGURES["en3_planetes"] = planetes("en")
FIGURES["ex3_cor"] = planetes("cor")


# ====================================================================== cours 3 et exercice 2 : l'échelle des tailles
# objet, puissance de dix de sa taille en mètres (ordre de grandeur), valeur indicative
TAILLES = [
    ("noyau", -15, "10^{-15}"),
    ("atome", -10, "10^{-10}"),
    ("cellule", -5, "10^{-5}"),
    ("être humain", 0, "1"),
    ("Terre", 7, "1{,}3 \\times 10^{7}"),
    ("Soleil", 9, "1{,}4 \\times 10^{9}"),
    ("système solaire", 13, "10^{13}"),
    ("Voie lactée", 21, "10^{21}"),
]


def axe_log(e0, e1, k, pas=5):
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (-0.1,0) -- ({(e1 - e0) * k + 0.35:.2f},0);\n"
    for e in range(e0, e1 + 1):
        if (e - e0) % pas == 0 or e == 0:
            x = (e - e0) * k
            s += f"\\draw[otInk!70,line width=0.5pt] ({x:.2f},0.07) -- ({x:.2f},-0.07);\n"
            lab = "1" if e == 0 else f"10^{{{e}}}"
            s += f"\\node[leg,anchor=north] at ({x:.2f},-0.1) {{${lab}$}};\n"
    s += f"\\node[legG,anchor=north] at ({(e1 - e0) * k / 2:.2f},-0.6) {{taille en mètres (chaque graduation : $\\times 10^{{5}}$)}};\n"
    return s


def tailles_cours():
    k, e0 = 0.24, -15
    s = axe_log(-15, 20, k)
    niv = {"noyau": (0.45, "south west", -0.1), "atome": (0.95, "south", 0), "cellule": (0.45, "south", 0),
           "être humain": (0.95, "south", 0), "Terre": (0.45, "south east", 0.1), "Soleil": (0.95, "south", 0),
           "système solaire": (1.45, "south", 0), "Voie lactée": (0.45, "south east", 0.1)}
    for nom, e, _ in TAILLES:
        x = (e - e0) * k
        y, anc, dx = niv[nom]
        s += f"\\fill[otNavy] ({x:.2f},0) circle (0.06);\n\\draw[rappel] ({x:.2f},0.08) -- ({x:.2f},{y:.2f});\n"
        s += f"\\node[legN,anchor={anc}] at ({x + dx:.2f},{y:.2f}) {{{nom}}};\n"
    return tikz(s)


FIGURES["c_tailles"] = tailles_cours()

TAILLES2 = TAILLES[:5]          # exercice 2 : du noyau à la Terre, lettres A à E


def tailles2(cor=False):
    k, e0 = 0.34, -15
    s = axe_log(-15, 10, k)
    for i, (nom, e, _) in enumerate(TAILLES2):
        x = (e - e0) * k
        s += f"\\fill[otNavy] ({x:.2f},0) circle (0.06);\n\\draw[rappel] ({x:.2f},0.08) -- ({x:.2f},0.3);\n"
        s += f"\\node[legN,num,anchor=south] at ({x:.2f},0.3) {{{'ABCDE'[i]}}};\n"
        if cor:
            s += f"\\node[legV,anchor=south] at ({x:.2f},{0.85 if i % 2 == 0 else 1.3}) {{{nom}}};\n"
    return tikz(s)


FIGURES["en2_tailles"] = tailles2()
FIGURES["ex2_cor"] = tailles2(cor=True)


# ====================================================================== cours 4 et exercice 5 : la lumière du Soleil
D_SOLEIL_KM, D_LUNE_KM = 1.5e8, 3.84e5


def lumiere(durees=False):
    s = "\\fill[yellow!70!orange] (0,0) circle (0.6);\n\\node[leg,anchor=north] at (0,-0.68) {Soleil};\n"
    s += "\\fill[blue!55] (6.0,0) circle (0.16);\n\\node[leg,anchor=north] at (6.0,-0.6) {Terre};\n"
    s += "\\fill[otInk!40] (7.3,0) circle (0.07);\n\\node[leg,anchor=north] at (7.3,-0.6) {Lune};\n"
    s += "\\draw[flO] (0.68,0) -- (5.78,0);\n\\node[leg,anchor=south] at (3.2,0.1) {$150$ millions de km};\n"
    s += "\\draw[otInk!60,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (6.22,0) -- (7.18,0);\n"
    s += "\\node[leg,anchor=south] at (6.7,0.2) {$384\\,000$ km};\n"
    if durees:
        s += "\\node[legO,anchor=north] at (3.2,-0.1) {lumière : $500$ s $= 8$ min $20$ s};\n"
        s += "\\node[legO,anchor=north] at (6.7,-0.08) {$1{,}3$ s};\n"
    s += "\\node[legG,anchor=north] at (3.6,-1.15) {distances et tailles non respectées};\n"
    return tikz(s)


FIGURES["c_lumiere"] = lumiere(durees=True)
FIGURES["en5_lumiere"] = lumiere()
FIGURES["ex5_cor"] = lumiere(durees=True)


# ====================================================================== cours 5 et exercice 6 : les éléments
UNIVERS = [("H", 74), ("He", 24), ("autres", 2)]                       # % en masse
CORPS = [("O", 65), ("C", 18), ("H", 10), ("N", 3), ("autres", 4)]     # % en masse
BIG_BANG = {"H", "He"}


def elements(couleurs=False):
    h = 0.03
    s = ""

    def barres(x0, donnees, titre):
        t = ""
        n = len(donnees)
        t += f"\\draw[otInk!70,line width=0.6pt] ({x0 - 0.1:.2f},0) -- ({x0 + 1.0 * n + 0.1:.2f},0);\n"
        for j, (el, p) in enumerate(donnees):
            xc = x0 + 0.5 + 1.0 * j
            col = "otNavy!35"
            if couleurs:
                col = "otOrange!70" if el in BIG_BANG else "otNavy!60"
            t += f"\\fill[{col}] ({xc - 0.25:.2f},0) rectangle ({xc + 0.25:.2f},{p * h:.3f});\n"
            t += f"\\node[leg,anchor=south] at ({xc:.2f},{p * h + 0.03:.3f}) {{${p}\\ \\%$}};\n"
            t += f"\\node[leg,anchor=north] at ({xc:.2f},-0.05) {{{el}}};\n"
        t += f"\\node[legN,anchor=south] at ({x0 + 0.5 * n:.2f},2.75) {{{titre}}};\n"
        return t

    s += barres(0, UNIVERS, "Univers")
    s += barres(3.6, CORPS, "corps humain")
    s += "\\node[legG,anchor=north] at (4.3,-0.55) {pourcentages en masse};\n"
    if couleurs:
        s += "\\fill[otOrange!70] (0.2,-1.25) rectangle (0.5,-1.05);\n\\node[leg,anchor=west] at (0.55,-1.15) {formés au Big Bang};\n"
        s += "\\fill[otNavy!60] (4.7,-1.25) rectangle (5.0,-1.05);\n\\node[leg,anchor=west] at (5.05,-1.15) {formés dans les étoiles};\n"
    return tikz(s)


FIGURES["c_elements"] = elements(couleurs=True)
FIGURES["en6_elements"] = elements()
FIGURES["ex6_cor"] = elements(couleurs=True)


# ====================================================================== exercice 1 : étoile, planète ou satellite
R_T1, R_J1 = 1.5, 2.6


def pol(r, a, cx=0.0, cy=0.0):
    return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))


def systeme1(cor=False):
    xt, yt = pol(R_T1, 40)
    xl, yl = pol(0.3, 0, xt, yt)
    xj, yj = pol(R_J1, 200)
    xe, ye = pol(0.45, 90, xj, yj)
    s = f"\\draw[orbite] (0,0) circle ({R_T1});\n\\draw[orbite] (0,0) circle ({R_J1});\n"
    s += f"\\draw[orbite,dashed] ({xt:.3f},{yt:.3f}) circle (0.3);\n\\draw[orbite,dashed] ({xj:.3f},{yj:.3f}) circle (0.45);\n"
    s += "\\fill[yellow!70!orange] (0,0) circle (0.35);\n"
    s += f"\\fill[blue!55] ({xt:.3f},{yt:.3f}) circle (0.13);\n\\fill[otInk!45] ({xl:.3f},{yl:.3f}) circle (0.06);\n"
    s += f"\\fill[brown!45!orange] ({xj:.3f},{yj:.3f}) circle (0.28);\n\\fill[otInk!45] ({xe:.3f},{ye:.3f}) circle (0.05);\n"
    pos = {"A": (0.0, -0.62), "B": pol(0.88, 40), "C": (xl + 0.4, yl), "D": pol(1.85, 200), "E": (-3.0, -0.3)}
    for l, (x, y) in pos.items():
        s += f"\\node[legN,num] at ({x:.3f},{y:.3f}) {{{l}}};\n"
    s += "\\node[legG,anchor=north] at (0,-2.75) {distances et tailles non respectées};\n"
    if cor:
        lignes = ["A : Soleil, étoile", "B : Terre, planète", "C : Lune, satellite", "D : Jupiter, planète", "E : Europe, satellite"]
        for i, t in enumerate(lignes):
            s += f"\\node[legV,anchor=west] at (2.9,{1.2 - 0.5 * i:.2f}) {{{t}}};\n"
    return tikz(s)


FIGURES["en1_systeme"] = systeme1()
FIGURES["ex1_cor"] = systeme1(cor=True)


# ====================================================================== exercice 4 : l'unité astronomique
K_UA = 0.78
UA4 = [("Terre", 1.0), ("Mars", 1.52), ("Jupiter", 5.2), ("Saturne", 9.5)]


def ua4(cor=False):
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({10.3 * K_UA:.2f},0);\n"
    for u in range(0, 11):
        s += f"\\draw[otInk!70,line width=0.5pt] ({u * K_UA:.2f},0.06) -- ({u * K_UA:.2f},-0.06);\n\\node[leg,anchor=north] at ({u * K_UA:.2f},-0.1) {{${u}$}};\n"
    s += f"\\node[legG,anchor=north] at ({5 * K_UA:.2f},-0.6) {{distance au Soleil (en ua)}};\n"
    s += "\\fill[yellow!70!orange] (0,0) circle (0.16);\n"
    pos = {"Terre": (0.45, "south east", 0.1), "Mars": (0.95, "south west", -0.1), "Jupiter": (0.45, "south", 0), "Saturne": (0.45, "south", 0)}
    for nom, u in UA4:
        x = u * K_UA
        y, anc, dx = pos[nom]
        s += f"\\fill[otNavy] ({x:.2f},0) circle (0.06);\n\\draw[rappel] ({x:.2f},0.08) -- ({x:.2f},{y:.2f});\n"
        txt = nom
        if cor and nom != "Terre":
            txt = f"{nom} : ${fr(u, 2 if nom == 'Mars' else 1)}$ ua"
        elif nom == "Terre":
            txt = "Terre : $1$ ua"
        s += f"\\node[{'legV' if cor and nom != 'Terre' else 'legN'},anchor={anc}] at ({x + dx:.2f},{y:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["en4_ua"] = ua4()
FIGURES["ex4_cor"] = ua4(cor=True)


# ====================================================================== exercice 7 : masse volumique des planètes
def densites(cor=False):
    s = ""
    n = len(PLANETES)
    for i, (nom, _, _, rho, _, tell) in enumerate(PLANETES):
        y = 0.42 * (n - 1 - i)
        col = "otNavy!40"
        if cor:
            col = "brown!55!orange" if tell else "blue!45"
        s += f"\\fill[{col}] (0,{y - 0.13:.2f}) rectangle ({rho:.2f},{y + 0.13:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[leg,anchor=west] at (6.1,{y:.2f}) {{${fr(rho, 2 if rho < 1 else 1)}$}};\n"
    top = 0.42 * (n - 1) + 0.3
    s += f"\\draw[otInk!70,line width=0.6pt] (0,-0.3) -- (0,{top:.2f});\n\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,-0.3) -- (6.0,-0.3);\n"
    for v in range(0, 6):
        s += f"\\draw[otInk!70,line width=0.5pt] ({v},-0.24) -- ({v},-0.36);\n\\node[leg,anchor=north] at ({v},-0.38) {{${v}$}};\n"
    s += "\\node[legG,anchor=north] at (3.0,-0.85) {masse volumique (g/cm$^3$)};\n"
    s += f"\\draw[blue!65!black,line width=0.7pt,dashed] (1,-0.3) -- (1,{top:.2f});\n\\node[legB,anchor=south] at (1,{top + 0.02:.2f}) {{eau : $1$ g/cm$^3$}};\n"
    if cor:
        s += "\\fill[brown!55!orange] (0.3,-1.6) rectangle (0.6,-1.4);\n\\node[leg,anchor=west] at (0.65,-1.5) {telluriques};\n"
        s += "\\fill[blue!45] (3.0,-1.6) rectangle (3.3,-1.4);\n\\node[leg,anchor=west] at (3.35,-1.5) {géantes gazeuses};\n"
    return tikz(s)


FIGURES["en7_densites"] = densites()
FIGURES["ex7_cor"] = densites(cor=True)


# ====================================================================== exercice 8 : maquette dans la cour
MAQ_M_PAR_UA = 2.0        # 1 ua est représentée par 2 m
COUR_M = 70.0
K_COUR = 0.12             # cm de dessin par mètre de cour
UA_MAQ = [("Terre", 1.0), ("Mars", 1.52), ("Jupiter", 5.2), ("Saturne", 9.54), ("Uranus", 19.2), ("Neptune", 30.1)]
X0_COUR = 0.15


def maquette(cor=False):
    L = COUR_M * K_COUR
    s = f"\\filldraw[fill=otInk!6,draw=otInk!60,line width=0.6pt] (0,0) rectangle ({L:.2f},1.0);\n"
    s += f"\\fill[yellow!70!orange] ({X0_COUR:.2f},0.5) circle (0.08);\n"
    s += f"\\draw[rappel] ({X0_COUR:.2f},0.58) -- ({X0_COUR:.2f},1.3);\n\\node[leg,anchor=south east] at ({X0_COUR + 0.1:.2f},1.3) {{Soleil}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0,{-1.45 if cor else -0.95}) -- ({L:.2f},{-1.45 if cor else -0.95});\n"
    s += f"\\node[leg,anchor=north] at ({L / 2:.2f},{-1.5 if cor else -1.0}) {{cour : $70$ m}};\n"
    if cor:
        haut = {"Terre": (2.3, "south west", -0.09), "Mars": (1.8, "south west", -0.015), "Jupiter": (1.3, "south west", -0.1)}
        for nom, u in UA_MAQ:
            d = u * MAQ_M_PAR_UA
            x = X0_COUR + d * K_COUR
            s += f"\\fill[otNavy] ({x:.3f},0.5) circle (0.05);\n"
            txt = f"{nom} : ${fr(d, 0 if d >= 18 else 1)}$ m"
            if nom in haut:
                y, anc, dx = haut[nom]
                s += f"\\draw[rappel] ({x:.3f},0.56) -- ({x:.3f},{y:.2f});\n\\node[legV,anchor={anc}] at ({x + dx:.3f},{y:.2f}) {{{txt}}};\n"
            else:
                yb = -0.7 if nom == "Uranus" else -0.25
                s += f"\\draw[rappel] ({x:.3f},0.44) -- ({x:.3f},{yb});\n\\node[legV,anchor=north] at ({x:.3f},{yb}) {{{txt}}};\n"
    return tikz(s)


FIGURES["en8_maquette"] = maquette()
FIGURES["ex8_cor"] = maquette(cor=True)


# ====================================================================== exercice 9 : le signal de la sonde
D9_KM = 6.3e8


def sonde9(cor=False):
    s = "\\fill[blue!55] (0,0) circle (0.2);\n\\node[leg,anchor=north] at (0,-0.28) {Terre};\n"
    s += "\\fill[brown!45!orange] (7.4,0) circle (0.5);\n\\node[leg,anchor=north] at (7.4,-0.58) {Jupiter};\n"
    s += "\\fill[otInk!70] (6.45,0.62) rectangle (6.65,0.78);\n\\fill[blue!40] (6.15,0.66) rectangle (6.43,0.74);\n\\fill[blue!40] (6.67,0.66) rectangle (6.95,0.74);\n"
    s += "\\node[leg,anchor=south] at (6.55,0.85) {sonde};\n"
    s += "\\draw[flN,dashed] (6.1,0.66) -- (0.26,0.06);\n"
    s += "\\node[leg,anchor=south] at (3.0,0.62) {signal radio};\n\\node[leg,anchor=north] at (3.3,0.18) {$6{,}3 \\times 10^{8}$ km};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (3.6,-1.05) {aller : $2\\,100$ s $= 35$ min ; aller-retour : $70$ min};\n"
    s += f"\\node[legG,anchor=north] at (3.6,{-1.55 if cor else -1.05}) {{distances et tailles non respectées}};\n"
    return tikz(s)


FIGURES["en9_sonde"] = sonde9()
FIGURES["ex9_cor"] = sonde9(cor=True)


# ====================================================================== exercice 10 : la planète mystère
RHO_TERRE, FACT10 = 5.5, 1.6


def exo10(cor=False):
    s = "\\fill[blue!55] (0,0) circle (0.8);\n\\fill[brown!55!orange] (4.2,0) circle (0.8);\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.8,1.0) -- (0.8,1.0);\n\\node[leg,anchor=south] at (0,1.05) {diamètre $D$};\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (3.4,1.0) -- (5.0,1.0);\n\\node[leg,anchor=south] at (4.2,1.05) {diamètre $D$};\n"
    s += "\\node[leg,anchor=north] at (0,-0.9) {Terre\\\\masse $M$};\n\\node[leg,anchor=north] at (4.2,-0.9) {planète X\\\\masse $1{,}6 \\times M$};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.1,-1.85) {même volume, masse $1{,}6$ fois plus grande :\\\\$\\rho_X = 1{,}6 \\times 5{,}5 \\approx 8{,}8$ g/cm$^3$};\n"
    return tikz(s)


FIGURES["en10_exoplanete"] = exo10()
FIGURES["ex10_cor"] = exo10(cor=True)


# ====================================================================== exercice 11 : destination Mars (transfert de Hohmann)
K11 = 1.3                      # cm par ua
R_T11, R_M11 = 1.0 * K11, 1.52 * K11
A11 = (R_T11 + R_M11) / 2      # demi-grand axe de l'ellipse de transfert
C11 = (R_T11 - R_M11) / 2      # abscisse du centre de l'ellipse (Soleil à un foyer)
B11 = math.sqrt(R_T11 * R_M11) # demi-petit axe
MOIS11 = (7, 16, 7)            # aller, séjour, retour


def mars11(cor=False):
    s = f"\\draw[orbite] (0,0) circle ({R_T11:.3f});\n\\draw[orbite] (0,0) circle ({R_M11:.3f});\n"
    s += f"\\draw[otOrange,line width=1.0pt,dashed,-{{Stealth[length=2.3mm]}}] ({R_T11:.3f},0) arc[start angle=0,end angle=180,x radius={A11:.3f},y radius={B11:.3f}];\n"
    s += "\\fill[yellow!70!orange] (0,0) circle (0.2);\n\\node[leg,anchor=north] at (0,-0.28) {Soleil};\n"
    s += f"\\fill[blue!55] ({R_T11:.3f},0) circle (0.09);\n\\fill[red!60] ({-R_M11:.3f},0) circle (0.08);\n"
    s += f"\\draw[rappel] ({R_T11 + 0.08:.3f},-0.05) -- (2.75,-0.85);\n\\node[legB,anchor=west] at (2.75,-0.85) {{Terre au départ}};\n"
    s += "\\node[legR,anchor=north east] at (-2.1,-0.12) {Mars\\\\à l’arrivée};\n"
    s += f"\\node[legG,anchor=north] at (0,{-R_M11 - 0.08:.2f}) {{orbite de Mars}};\n"
    xa, ya = C11 + A11 * math.cos(math.radians(50)), B11 * math.sin(math.radians(50))
    s += f"\\draw[rappel] ({xa + 0.05:.3f},{ya + 0.04:.3f}) -- (2.5,2.2);\n\\node[legO,anchor=west] at (2.5,2.2) {{trajet aller}};\n"
    if cor:
        s += f"\\node[legV,anchor=west,align=left] at (2.75,0.9) {{aller : $7$ mois\\\\séjour : $16$ mois\\\\retour : $7$ mois\\\\total : $30$ mois}};\n"
    return tikz(s)


FIGURES["en11_mars"] = mars11()
FIGURES["ex11_cor"] = mars11(cor=True)


# ====================================================================== exercice 12 : la lumière des étoiles
def etoile(x, y, r=0.14):
    s = f"\\fill[yellow!75!orange] ({x:.2f},{y:.2f}) circle ({r});\n"
    for a in range(0, 360, 45):
        x1, y1 = pol(r + 0.05, a, x, y)
        x2, y2 = pol(r + 0.16, a, x, y)
        s += f"\\draw[yellow!60!orange,line width=0.7pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    return s


def lumiere12(cor=False):
    s = "\\fill[blue!55] (0,0) circle (0.22);\n\\node[leg,anchor=north] at (0,-0.3) {Terre};\n"
    s += "\\fill[otInk!70] (1.1,-0.08) rectangle (1.3,0.08);\n\\fill[yellow!60!orange] (1.3,-0.18) rectangle (1.36,0.18);\n"
    s += "\\node[leg,anchor=south] at (1.2,0.25) {télescope};\n"
    s += etoile(4.8, 0.95)
    s += "\\node[leg,anchor=south] at (4.8,1.25) {Sirius : $8{,}6$ a.l.};\n"
    s += "\\fill[otNavy!35] (7.2,-0.6) ellipse (0.55 and 0.2);\n\\fill[otNavy!60] (7.2,-0.6) ellipse (0.18 and 0.1);\n"
    s += "\\node[leg,anchor=north] at (7.2,-0.88) {galaxie lointaine :\\\\$13$ milliards d’a.l.};\n"
    s += "\\draw[flO] (4.55,0.88) -- (1.45,0.06);\n\\draw[flO] (6.6,-0.56) -- (1.45,-0.06);\n"
    if cor:
        s += "\\node[legV,anchor=north] at (3.6,-1.75) {lumière de Sirius : partie il y a $8{,}6$ ans};\n"
        s += "\\node[legV,anchor=north] at (3.6,-2.2) {lumière de la galaxie : partie il y a $13$ milliards d’années};\n"
    s += f"\\node[legG,anchor=north] at (3.6,{-2.75 if cor else -1.75}) {{distances et tailles non respectées}};\n"
    return tikz(s)


FIGURES["en12_lumiere"] = lumiere12()
FIGURES["ex12_cor"] = lumiere12(cor=True)
