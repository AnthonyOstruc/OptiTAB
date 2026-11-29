# -*- coding: utf-8 -*-
"""Figures de la notion « Les ions et le pH » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : l'échelle de pH est tracée de 0 à 14 à l'échelle (PH_X), chaque produit placé à sa valeur de pH
(PRODUITS, relus par verif_520.py) ; les couleurs des précipités sont celles des tests du programme (blanc
noircissant pour Cl⁻, bleu pour Cu²⁺, vert pour Fe²⁺, rouille pour Fe³⁺, blanc pour Ca²⁺) ; les nombres de
protons et d'électrons des ions dessinés sont recomptés par la vérif. Énoncés sans la réponse.
"""
from math import cos, pi, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  verre/.style={otInk!70,line width=0.8pt},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"



def losange_sgh(cx, cy, r, bord="red!80!black"):
    k = r / 0.55
    return (f"\\filldraw[fill=white,draw={bord},line width={1.4 * k:.2f}pt,line join=round] ({cx:.3f},{cy + r:.3f}) -- ({cx + r:.3f},{cy:.3f}) "
            f"-- ({cx:.3f},{cy - r:.3f}) -- ({cx - r:.3f},{cy:.3f}) -- cycle;\n")


def picto_corrosif(cx, cy, r=0.55, bord="red!80!black"):
    """Pictogramme SGH05 « corrosif » : deux tubes versent un liquide qui ronge une surface (à gauche) et une main (à droite)."""
    k = r / 0.55
    s = losange_sgh(cx, cy, r, bord)
    for sg in (-1, 1):
        tx, ty = cx + sg * 0.15 * k, cy + 0.2 * k
        s += (f"\\filldraw[fill=white,draw=black,line width={0.9 * k:.2f}pt,rounded corners={0.015 * k:.3f}cm,rotate around={{{sg * 35}:({tx:.3f},{ty:.3f})}}] "
              f"({tx - 0.04 * k:.3f},{ty - 0.12 * k:.3f}) rectangle ({tx + 0.04 * k:.3f},{ty + 0.12 * k:.3f});\n")
        for dy in (0.04, -0.03):
            s += f"\\fill[black] ({cx + sg * 0.19 * k:.3f},{cy + dy * k:.3f}) circle ({0.026 * k:.3f});\n"
    s += f"\\fill[black] ({cx - 0.3 * k:.3f},{cy - 0.22 * k:.3f}) rectangle ({cx - 0.05 * k:.3f},{cy - 0.11 * k:.3f});\n"
    s += f"\\fill[white] ({cx - 0.18 * k:.3f},{cy - 0.11 * k:.3f}) circle ({0.05 * k:.3f});\n"
    s += f"\\fill[black,rounded corners={0.02 * k:.3f}cm] ({cx + 0.05 * k:.3f},{cy - 0.22 * k:.3f}) rectangle ({cx + 0.25 * k:.3f},{cy - 0.11 * k:.3f});\n"
    for j in range(3):
        y0 = cy - (0.215 - 0.035 * j) * k
        s += f"\\fill[black,rounded corners={0.008 * k:.3f}cm] ({cx + 0.24 * k:.3f},{y0:.3f}) rectangle ({cx + 0.31 * k:.3f},{y0 + 0.025 * k:.3f});\n"
    s += f"\\fill[white] ({cx + 0.15 * k:.3f},{cy - 0.11 * k:.3f}) circle ({0.045 * k:.3f});\n"
    s += f"\\fill[black] ({cx - 0.24 * k:.3f},{cy - 0.28 * k:.3f}) -- ({cx + 0.24 * k:.3f},{cy - 0.28 * k:.3f}) -- ({cx + 0.17 * k:.3f},{cy - 0.36 * k:.3f}) -- ({cx - 0.17 * k:.3f},{cy - 0.36 * k:.3f}) -- cycle;\n"
    return s


def picto_inflammable(cx, cy, r=0.55, bord="red!80!black"):
    """Pictogramme SGH02 « inflammable » : flamme à plusieurs langues posée sur un trait."""
    k = r / 0.55
    X = lambda u: cx + u * k
    Y = lambda v: cy + v * k
    s = losange_sgh(cx, cy, r, bord)
    s += (f"\\fill[black] ({X(-0.17):.3f},{Y(-0.2):.3f}) .. controls ({X(-0.27):.3f},{Y(-0.05):.3f}) and ({X(-0.18):.3f},{Y(0.08):.3f}) .. ({X(-0.12):.3f},{Y(0.2):.3f}) "
          f".. controls ({X(-0.08):.3f},{Y(0.08):.3f}) and ({X(-0.04):.3f},{Y(0.06):.3f}) .. ({X(-0.02):.3f},{Y(0.02):.3f}) "
          f".. controls ({X(-0.02):.3f},{Y(0.18):.3f}) and ({X(0.06):.3f},{Y(0.26):.3f}) .. ({X(0.04):.3f},{Y(0.36):.3f}) "
          f".. controls ({X(0.2):.3f},{Y(0.22):.3f}) and ({X(0.27):.3f},{Y(0.02):.3f}) .. ({X(0.17):.3f},{Y(-0.2):.3f}) -- cycle;\n")
    s += (f"\\fill[white] ({X(-0.06):.3f},{Y(-0.2):.3f}) .. controls ({X(-0.12):.3f},{Y(-0.1):.3f}) and ({X(-0.06):.3f},{Y(-0.02):.3f}) .. ({X(0.0):.3f},{Y(0.05):.3f}) "
          f".. controls ({X(0.03):.3f},{Y(-0.04):.3f}) and ({X(0.11):.3f},{Y(-0.1):.3f}) .. ({X(0.06):.3f},{Y(-0.2):.3f}) -- cycle;\n")
    s += f"\\fill[black] ({X(-0.25):.3f},{Y(-0.29):.3f}) rectangle ({X(0.25):.3f},{Y(-0.24):.3f});\n"
    return s


def picto_toxique(cx, cy, r=0.55, bord="red!80!black"):
    """Pictogramme SGH06 « toxique » : tête de mort sur deux tibias croisés."""
    k = r / 0.55
    X = lambda u: cx + u * k
    Y = lambda v: cy + v * k
    s = losange_sgh(cx, cy, r, bord)
    for a, b in (((-0.24, -0.27), (0.24, -0.08)), ((-0.24, -0.08), (0.24, -0.27))):
        s += f"\\draw[black,line width={2.2 * k:.2f}pt] ({X(a[0]):.3f},{Y(a[1]):.3f}) -- ({X(b[0]):.3f},{Y(b[1]):.3f});\n"
        for (u, v) in (a, b):
            s += f"\\fill[black] ({X(u):.3f},{Y(v + 0.02):.3f}) circle ({0.028 * k:.3f});\n\\fill[black] ({X(u):.3f},{Y(v - 0.02):.3f}) circle ({0.028 * k:.3f});\n"
    s += f"\\fill[black] ({X(0):.3f},{Y(0.12):.3f}) circle ({0.15 * k:.3f});\n\\fill[black] ({X(-0.08):.3f},{Y(-0.06):.3f}) rectangle ({X(0.08):.3f},{Y(0.02):.3f});\n"
    s += f"\\fill[white] ({X(-0.055):.3f},{Y(0.12):.3f}) circle ({0.04 * k:.3f});\n\\fill[white] ({X(0.055):.3f},{Y(0.12):.3f}) circle ({0.04 * k:.3f});\n"
    s += f"\\fill[white] ({X(0):.3f},{Y(0.04):.3f}) -- ({X(-0.02):.3f},{Y(0.0):.3f}) -- ({X(0.02):.3f},{Y(0.0):.3f}) -- cycle;\n"
    return s


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== ions : atome → ion (électrons comptés)
C_E = "blue!70!black"


def petit_atome(x, y, Z, ne, couleur_noyau="red!60!black", R=0.55, txt=True):
    """Noyau (disque) et ne électrons répartis sur un cercle ; Z écrit sous le dessin."""
    s = f"\\fill[blue!4] ({x:.2f},{y:.2f}) circle ({R + 0.15:.2f});\n"
    s += f"\\draw[blue!25,line width=0.5pt,dash pattern=on 2pt off 2pt] ({x:.2f},{y:.2f}) circle ({R:.2f});\n"
    s += f"\\shade[ball color={couleur_noyau}] ({x:.2f},{y:.2f}) circle (0.17);\n"
    for j in range(ne):
        a = pi / 2 + 2 * pi * j / ne
        s += f"\\fill[{C_E}] ({x + R * cos(a):.3f},{y + R * sin(a):.3f}) circle (0.055);\n"
    if txt:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - R - 0.2:.2f}) {{${Z}$ protons\\\\${ne}$ électrons}};\n"
    return s


def transfo(x, y, Z, ne_atome, ne_ion, nom_atome, nom_ion, cor=True):
    s = petit_atome(x, y, Z, ne_atome) + f"\\node[legN,anchor=south] at ({x:.2f},{y + 0.78:.2f}) {{{nom_atome}}};\n"
    perte = ne_atome - ne_ion
    lab = f"perd ${perte}$ électron{'s' if perte > 1 else ''}" if perte > 0 else f"gagne ${-perte}$ électron{'s' if -perte > 1 else ''}"
    s += f"\\draw[flN] ({x + 1.0:.2f},{y - 0.1:.2f}) -- ({x + 3.2:.2f},{y - 0.1:.2f});\n\\node[legN,anchor=south] at ({x + 2.1:.2f},{y - 0.02:.2f}) {{{lab}}};\n"
    s += petit_atome(x + 4.2, y, Z, ne_ion) + f"\\node[{'legV' if cor else 'legN'},anchor=south] at ({x + 4.2:.2f},{y + 0.78:.2f}) {{{nom_ion}}};\n"
    return s


ION_NA = (11, 11, 10)
ION_CL = (17, 17, 18)
FIGURES["c_ions"] = tikz(transfo(0, 0, *ION_NA, "atome de sodium", "ion sodium $\\text{Na}^{+}$"),
                         transfo(0, -3.2, *ION_CL, "atome de chlore", "ion chlorure $\\text{Cl}^{-}$"))

# exercice 1 : le lithium (énoncé : ion sans nom ; corrigé : Li+)
ION_LI = (3, 3, 2)
FIGURES["en1_lithium"] = tikz(transfo(0, 0, *ION_LI, "atome de lithium", "?", cor=False))
FIGURES["ex1_cor"] = tikz(transfo(0, 0, *ION_LI, "atome de lithium", "ion $\\text{Li}^{+}$"),
                          "\\node[legV,anchor=north] at (2.1,-1.55) {$+3\\,e - 2\\,e = +e$ : un ion positif};\n")


# ====================================================================== échelle de pH
PH_X = 0.65                 # cm par unité de pH
PRODUITS = [("vinaigre", 2.6), ("lait", 6.4), ("eau pure", 7.0), ("eau de mer", 8.2), ("eau de Javel", 11.5)]


LABEL_X = {"vinaigre": (2.6, 0), "lait": (4.6, 0), "eau pure": (6.6, 0), "eau de mer": (9.23, 0), "eau de Javel": (12.3, 0)}


def echelle_ph(produits=(), zones=True, lettres=False, y_lab=0.62):
    s = ""
    for k in range(14):
        if k < 7:
            c = f"red!{int(70 - 9 * k)}!yellow"
        else:
            c = f"blue!{int(10 + 8 * (k - 7))}!green!60"
        s += f"\\fill[{c}] ({k * PH_X:.3f},0) rectangle ({(k + 1) * PH_X:.3f},0.3);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle ({14 * PH_X:.3f},0.3);\n"
    for k in range(15):
        s += f"\\draw[otInk!70,line width=0.5pt] ({k * PH_X:.3f},0) -- ({k * PH_X:.3f},-0.08);\n"
        if k % 2 == 0:
            s += f"\\node[leg,anchor=north] at ({k * PH_X:.3f},-0.1) {{${k}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({14 * PH_X + 0.15:.2f},-0.1) {{pH}};\n"
    if zones:
        s += f"\\node[legR,anchor=north] at ({3.5 * PH_X:.2f},-0.6) {{acide}};\n\\node[legV,anchor=north] at ({7 * PH_X:.2f},-0.6) {{neutre}};\n"
        s += f"\\node[legB,anchor=north] at ({10.5 * PH_X:.2f},-0.6) {{basique}};\n"
        s += f"\\draw[otGreenDark,line width=1.2pt] ({7 * PH_X:.3f},-0.05) -- ({7 * PH_X:.3f},0.35);\n"
    for nom, ph in produits:
        xl, rang = LABEL_X[nom]
        h = y_lab + 0.55 * rang
        s += f"\\fill[otInk] ({ph * PH_X:.3f},0.3) circle (0.035);\n\\draw[rappel] ({ph * PH_X:.3f},0.3) -- ({xl * PH_X:.3f},{h:.2f});\n"
        court = {"eau pure": "eau\\\\pure", "eau de mer": "eau\\\\de mer", "eau de Javel": "eau de\\\\Javel"}.get(nom, nom)
        s += f"\\node[leg,anchor=south] at ({xl * PH_X:.3f},{h:.2f}) {{{court}\\\\${fr(ph)}$}};\n"
    return s


FIGURES["c_ph"] = tikz(echelle_ph(PRODUITS))
FIGURES["en2_echelle"] = tikz(echelle_ph(zones=False))
FIGURES["ex2_cor"] = tikz(echelle_ph(PRODUITS))


# ====================================================================== mesure au papier pH
TEINTES = [(1, "red!80!black"), (3, "orange!80!red"), (5, "yellow!80!orange"), (7, "green!60!yellow"), (9, "green!50!blue"), (11, "blue!60"), (13, "violet!70")]


def papier(cor=False, ph_mesure=3):
    s = "\\draw[verre] (-0.25,2.3) -- (-0.25,0.6) -- (0.25,0.6) -- (0.25,2.3);\n\\fill[orange!25] (-0.22,0.63) rectangle (0.22,1.6);\n"
    s += "\\node[leg,anchor=north] at (0,0.5) {solution\\\\à tester};\n"
    s += "\\draw[otInk!60,line width=1.4pt] (0.12,2.6) -- (0.0,1.2);\n\\node[leg,anchor=south] at (0.15,2.62) {tige de verre};\n"
    s += "\\fill[otInk!10] (0.9,1.2) rectangle (2.1,1.32);\n"
    c = dict(TEINTES)[ph_mesure]
    s += f"\\fill[{c}] (1.4,1.2) rectangle (1.62,1.32);\n\\node[leg,anchor=north] at (1.5,1.15) {{papier pH}};\n"
    s += "\\draw[flN] (0.45,1.7) -- (1.3,1.4);\n"
    x0 = 2.7
    for i, (ph, col) in enumerate(TEINTES):
        s += f"\\fill[{col}] ({x0 + 0.5 * i:.2f},1.0) rectangle ({x0 + 0.5 * i + 0.42:.2f},1.42);\n"
        s += f"\\node[leg,anchor=north] at ({x0 + 0.5 * i + 0.21:.2f},0.95) {{${ph}$}};\n"
    s += f"\\node[legG,anchor=south] at ({x0 + 1.7:.2f},1.47) {{échelle de teintes}};\n"
    if cor:
        s += f"\\draw[otGreenDark,line width=1.0pt] ({x0 + 0.5 - 0.03:.2f},0.97) rectangle ({x0 + 0.5 + 0.45:.2f},1.45);\n"
        s += f"\\node[legV,anchor=north] at ({x0 + 1.7:.2f},0.45) {{même teinte que $3$ : pH $= 3$, acide}};\n"
    return tikz(s)


FIGURES["c_papier"] = papier()
FIGURES["en3_papier"] = papier()
FIGURES["ex3_cor"] = papier(cor=True)


# ====================================================================== tests d'ions
TESTS = [("Cl⁻", "nitrate\\\\d’argent", "white!85!otInk", "blanc, noircit\\\\à la lumière", "ion chlorure\\\\Cl$^{-}$"),
         ("Cu²⁺", "soude", "blue!55", "bleu", "ion cuivre\\\\Cu$^{2+}$"),
         ("Fe²⁺", "soude", "green!45!black!70", "vert", "ion fer II\\\\Fe$^{2+}$"),
         ("Fe³⁺", "soude", "orange!70!brown", "rouille", "ion fer III\\\\Fe$^{3+}$"),
         ("Ca²⁺", "oxalate\\\\d’ammonium", "white!90!otInk", "blanc", "ion calcium\\\\Ca$^{2+}$")]


def tube(x, y, precipite):
    s = f"\\fill[otNavy!8] ({x - 0.2:.2f},{y + 1.1:.2f}) -- ({x + 0.2:.2f},{y + 1.1:.2f}) -- ({x + 0.2:.2f},{y + 0.35:.2f}) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
    s += f"\\fill[{precipite}] ({x - 0.2:.2f},{y + 0.42:.2f}) -- ({x + 0.2:.2f},{y + 0.42:.2f}) -- ({x + 0.2:.2f},{y + 0.35:.2f}) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
    s += f"\\draw[verre] ({x - 0.22:.2f},{y + 1.6:.2f}) -- ({x - 0.22:.2f},{y + 0.35:.2f}) arc[start angle=180,end angle=360,radius=0.22] -- ({x + 0.22:.2f},{y + 1.6:.2f});\n"
    return s


def tests(indices, cor=False, cours=False, lettres=None, pas=2.0):
    s = ""
    for j, i in enumerate(indices):
        ion, reactif, col, obs, nom = TESTS[i]
        x = pas * j
        s += tube(x, 0, col)
        if lettres:
            s += f"\\node[legN,num] at ({x:.2f},1.95) {{{lettres[j]}}};\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},0.05) {{+ {reactif}}};\n"
        s += f"\\node[legN,anchor=north] at ({x:.2f},-0.85) {{précipité\\\\{obs}}};\n"
        if cor or cours:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-2.4) {{{nom}}};\n"
    return tikz(s)


FIGURES["c_tests"] = tests([0, 1, 2, 3, 4], cours=True)
LETTRES4 = ["A", "B", "C", "D"]
FIGURES["en4_tubes"] = tests([0, 1, 2, 3], lettres=LETTRES4)
FIGURES["ex4_cor"] = tests([0, 1, 2, 3], cor=True, lettres=LETTRES4)


# ====================================================================== exercice 5 : diluer un acide
DIL5 = [(1, 3.0), (10, 4.0), (100, 5.0), (1000, 6.0)]        # (facteur de dilution, pH mesuré)


def dilution5(cor=False):
    s = ""
    for i, (f, ph) in enumerate(DIL5):
        x = 1.9 * i
        h = 0.35 + 0.25 * i
        s += f"\\fill[orange!{int(45 - 12 * i)}] ({x - 0.45:.2f},0.03) rectangle ({x + 0.45:.2f},{h + 0.5:.2f});\n"
        s += f"\\draw[verre] ({x - 0.5:.2f},1.6) -- ({x - 0.5:.2f},0) -- ({x + 0.5:.2f},0) -- ({x + 0.5:.2f},1.6);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{'solution S' if f == 1 else 'diluée' + chr(92) * 2 + str(f) + ' fois'}}};\n"
        s += f"\\node[legN,anchor=south] at ({x:.2f},1.65) {{pH $= {fr(ph)}$}};\n"
        if i:
            s += f"\\draw[flN] ({x - 1.35:.2f},0.8) -- ({x - 0.6:.2f},0.8);\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.85,-0.95) {le pH augmente et se rapproche de $7$ sans le dépasser :\\\\la solution reste acide};\n"
    return tikz(s)


FIGURES["en5_dilution"] = dilution5()
FIGURES["ex5_cor"] = dilution5(cor=True)


# ====================================================================== exercice 6 : la piscine
PH6_MIN, PH6_MAX, PH6_MES = 7.2, 7.6, 8.0
V6, DOSE6, BAISSE6 = 50.0, 100.0, 0.2     # m³, g pour 10 m³, baisse de pH par dose
PH6_CIBLE = 7.4


def piscine6(cor=False):
    k = 5.0                                  # cm par unité de pH, de 6,8 à 8,4
    X = lambda p: (p - 6.8) * k
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({X(8.45):.2f},0);\n"
    for i in range(0, 17, 2):
        p = 6.8 + i / 10
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(p):.2f},0) -- ({X(p):.2f},-0.08);\n\\node[leg,anchor=north] at ({X(p):.2f},-0.1) {{${fr(p)}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({X(8.45) + 0.05:.2f},-0.1) {{pH}};\n"
    s += f"\\fill[otGreenDark!25] ({X(PH6_MIN):.2f},0.05) rectangle ({X(PH6_MAX):.2f},0.45);\n"
    s += f"\\node[legV,anchor=south] at ({X((PH6_MIN + PH6_MAX) / 2):.2f},0.5) {{pH conseillé}};\n"
    s += f"\\fill[red!70!black] ({X(PH6_MES):.2f},0.25) circle (0.07);\n\\draw[rappel] ({X(PH6_MES):.2f},0.32) -- ({X(PH6_MES):.2f},0.95);\n"
    s += f"\\node[legR,anchor=south] at ({X(PH6_MES):.2f},0.95) {{mesure : $8{{,}}0$}};\n"
    if cor:
        s += f"\\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2mm]}}] ({X(PH6_MES):.2f},-0.7) -- ({X(PH6_CIBLE):.2f},-0.7);\n"
        s += f"\\node[legV,anchor=north] at ({X((PH6_MES + PH6_CIBLE) / 2):.2f},-0.78) {{baisser de $0{{,}}6$ : $3$ doses}};\n"
    return tikz(s)


FIGURES["en6_piscine"] = piscine6()
FIGURES["ex6_cor"] = piscine6(cor=True)


# ====================================================================== exercice 7 : composition d'ions
IONS7 = [("Fe$^{2+}$", 26, 24), ("Fe$^{3+}$", 26, 23), ("Ca$^{2+}$", 20, 18), ("O$^{2-}$", 8, 10), ("Cl$^{-}$", 17, 18)]


def cartes7(cor=False):
    s = ""
    for i, (nom, Z, ne) in enumerate(IONS7):
        y = -0.5 * i
        s += f"\\node[legN,anchor=east] at (1.0,{y:.2f}) {{{nom}}};\n"
        if cor:
            s += f"\\node[legV,anchor=west] at (1.3,{y:.2f}) {{${Z}$ protons et ${ne}$ électrons}};\n"
        else:
            s += f"\\node[legG,anchor=west] at (1.3,{y:.2f}) {{… protons et … électrons}};\n"
    return tikz(s)


FIGURES["en7_ions"] = cartes7()
FIGURES["ex7_cor"] = cartes7(cor=True)


# ====================================================================== exercice 8 : l'acidification des océans
OCEAN8 = [(1850, 8.20), (1900, 8.18), (1950, 8.15), (2000, 8.10), (2025, 8.06)]


def ocean8(cor=False):
    s = ("\\begin{axis}[otWeb, axis lines=left, width=6.3cm, height=4.8cm, xmin=1840, xmax=2040, ymin=7.95, ymax=8.25, "
         "xtick={1850,1900,1950,2000}, ytick={8.0,8.05,...,8.2}, grid=major, clip=false, "
         "yticklabel style={/pgf/number format/.cd,fixed,precision=2,use comma}, "
         "xticklabel style={/pgf/number format/.cd,1000 sep={}}, "
         "xlabel={année}, ylabel={pH moyen de surface}, "
         "xlabel style={at={(axis description cs:0.5,0)},anchor=north,yshift=-15pt}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    coords = " ".join(f"({a},{p})" for a, p in OCEAN8)
    s += f"\\addplot[blue!65!black,line width=1.2pt,mark=*,mark size=1.4pt] coordinates {{{coords}}};\n"
    if cor:
        s += "\\draw[red!70!black,line width=0.9pt,-{Stealth[length=2mm]}] (axis cs:1860,8.17) -- (axis cs:2012,8.06);\n"
        s += "\\node[legR,anchor=west] at (axis cs:1855,8.035) {le pH baisse};\n"
        s += "\\node[legV,anchor=north] at (axis cs:1985,8.0) {toujours au-dessus de $7$ : basique};\n"
    return tikz(s + "\\end{axis}\n")


FIGURES["en8_ocean"] = ocean8()
FIGURES["ex8_cor"] = ocean8(cor=True)


# ====================================================================== exercice 9 : l'eau minérale
ETIQ9 = [("calcium Ca$^{2+}$", 80), ("magnésium Mg$^{2+}$", 26), ("sodium Na$^{+}$", 7), ("chlorure Cl$^{-}$", 12), ("sulfate SO$_4^{2-}$", 50)]
PH9 = 7.2


def eau9():
    s = "\\filldraw[fill=white,draw=otInk!60,line width=0.6pt] (0,0) rectangle (4.6,3.15);\n"
    s += "\\node[legN,anchor=north] at (2.3,3.1) {composition (mg/L)};\n"
    for i, (nom, v) in enumerate(ETIQ9):
        y = 2.5 - 0.42 * i
        s += f"\\node[leg,anchor=west] at (0.15,{y:.2f}) {{{nom}}};\n\\node[leg,anchor=east] at (4.45,{y:.2f}) {{${v}$}};\n"
    s += f"\\node[leg,anchor=west] at (0.15,0.25) {{pH}};\n\\node[leg,anchor=east] at (4.45,0.25) {{${fr(PH9)}$}};\n"
    return s


FIGURES["en9_eau"] = tikz(eau9())
FIGURES["ex9_cor"] = tests([4, 0], cor=True, pas=2.5)


# ====================================================================== exercice 10 : détartrer une bouilloire

def bouilloire_dessin(liquide="orange!20", depot="white!75!otInk", niveau=1.0, bulles=True):
    """Bouilloire vue de profil : cuve évasée vers le bas, couvercle, poignée à gauche, bec verseur à droite."""
    xl = lambda y: 0.147 * y
    xr = lambda y: 1.7 - 0.147 * y
    s = f"\\fill[{liquide}] (0.04,0.04) -- (1.66,0.04) -- ({xr(niveau) - 0.04:.3f},{niveau:.2f}) -- ({xl(niveau) + 0.04:.3f},{niveau:.2f}) -- cycle;\n"
    s += f"\\fill[{depot}] (0.04,0.04) -- (1.66,0.04) -- ({xr(0.16) - 0.04:.3f},0.16) -- ({xl(0.16) + 0.04:.3f},0.16) -- cycle;\n"
    if bulles:
        for dx, dy in ((0.35, 0.35), (0.62, 0.55), (0.95, 0.38), (1.25, 0.62), (0.48, 0.8), (1.1, 0.84)):
            s += f"\\draw[otInk!60,line width=0.4pt] ({dx:.2f},{dy:.2f}) circle (0.045);\n"
    s += "\\draw[otInk!70,line width=0.9pt,line join=round] (0,0) -- (1.7,0) -- (1.45,1.7) -- (0.25,1.7) -- cycle;\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (0.45,1.7) rectangle (1.25,1.8);\n\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] (0.78,1.8) rectangle (0.92,1.9);\n"
    s += "\\draw[otInk!70,line width=2.0pt,line cap=round] (0.2,1.45) .. controls (-0.4,1.4) and (-0.4,0.5) .. (0.06,0.45);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,line join=round] (1.56,1.05) -- (1.98,1.58) -- (2.08,1.52) -- (1.61,0.78);\n"
    return s


def bouilloire10(cor=False):
    s = bouilloire_dessin()
    s += "\\draw[rappel] (1.58,0.1) -- (2.4,0.1);\n\\node[leg,anchor=west] at (2.42,0.1) {tartre (calcaire)};\n"
    s += "\\draw[rappel] (1.45,0.55) -- (2.4,0.62);\n\\node[leg,anchor=west] at (2.42,0.62) {vinaigre blanc : pH $2{,}6$};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (2.42,1.45) {bulles de dioxyde de carbone :\\\\l’eau de chaux se trouble};\n"
    return tikz(s)


FIGURES["en10_bouilloire"] = bouilloire10()
FIGURES["ex10_cor"] = bouilloire10(cor=True)


# ====================================================================== exercice 11 : l'aquarium
POISSONS11 = [("néon", 5.0, 7.0), ("guppy", 7.0, 8.0), ("scalaire", 6.0, 7.5), ("platy", 7.0, 8.2)]
PH11 = 6.5
V11 = 120.0                 # L


def aquarium11(cor=False):
    k = 1.3                  # cm par unité de pH, de 4,5 à 8,5
    X = lambda p: (p - 4.5) * k
    s = ""
    for i, (nom, a, b) in enumerate(POISSONS11):
        y = -0.55 * i
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        ok_ = a <= PH11 <= b
        col = "otGreenDark!35" if (cor and ok_) else "otNavy!25"
        s += f"\\fill[{col}] ({X(a):.3f},{y - 0.17:.2f}) rectangle ({X(b):.3f},{y + 0.17:.2f});\n"
    y0 = -0.55 * len(POISSONS11) + 0.2
    s += f"\\draw[otInk!70,line width=0.6pt] (0,{y0:.2f}) -- ({X(8.5):.2f},{y0:.2f});\n"
    for p in range(5, 9):
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(p):.2f},{y0:.2f}) -- ({X(p):.2f},{y0 - 0.08:.2f});\n\\node[leg,anchor=north] at ({X(p):.2f},{y0 - 0.1:.2f}) {{${p}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({X(8.5) + 0.05:.2f},{y0 - 0.1:.2f}) {{pH}};\n"
    s += f"\\node[legG,anchor=south] at ({X(6.5):.2f},0.3) {{pH supporté par chaque poisson}};\n"
    if cor:
        s += f"\\draw[red!70!black,line width=1.0pt,dash pattern=on 3pt off 2pt] ({X(PH11):.3f},0.22) -- ({X(PH11):.3f},{y0:.2f});\n"
        s += f"\\node[legR,anchor=north] at ({X(PH11):.3f},{y0 - 0.55:.2f}) {{aquarium : pH $6{{,}}5$}};\n"
    return tikz(s)


FIGURES["en11_aquarium"] = aquarium11()
FIGURES["ex11_cor"] = aquarium11(cor=True)


# ====================================================================== exercice 12 : le déboucheur
RHO12, POURC12, V12 = 1.22, 20, 1.0          # kg/L, % en masse de soude, L


def deboucheur12(cor=False):
    s = "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (1.4,2.6);\n"
    s += "\\filldraw[fill=red!45,draw=otInk!70,line width=0.6pt] (0.4,2.6) rectangle (1.0,3.0);\n"
    # pictogramme « corrosif » : losange rouge
    s += picto_corrosif(0.7, 1.45, 0.45)
    lig = ["déboucheur : $1{,}0$ L", "pH : $14$", "hydroxyde de sodium : $20\\ \\%$ en masse", "masse volumique : $1{,}22$ kg/L"]
    for i, l in enumerate(lig):
        s += f"\\node[leg,anchor=west] at (1.7,{2.3 - 0.45 * i:.2f}) {{{l}}};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (1.7,0.35) {$m = 1{,}22 \\times 1{,}0 = 1{,}22$ kg ;\\\\soude : $0{,}20 \\times 1{,}22 \\approx 0{,}24$ kg};\n"
    return tikz(s)


FIGURES["en12_deboucheur"] = deboucheur12()
FIGURES["ex12_cor"] = deboucheur12(cor=True)
