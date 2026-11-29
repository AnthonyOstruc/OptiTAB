# -*- coding: utf-8 -*-
"""Figures de la notion « Acides, bases et métaux » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : les métaux attaqués ou non par l'acide chlorhydrique (METAUX), les couleurs des tests (dihydrogène :
détonation ; Fe²⁺ : précipité vert), les courbes de pH (PH_*) et les couleurs du bleu de bromothymol (jaune / vert /
bleu) sont définis ici et relus par verif_521.py ; toutes les équations du texte sont vérifiées (atomes ET charges).
"""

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
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=3pt,fill=otNavy!5,minimum height=0.75cm,inner sep=3pt,font=\otRegular\fontsize{10}{12}\selectfont},
}
"""

FIGURES = {}
ACIDE = "yellow!25"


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


# ====================================================================== verrerie
def tube(x, y, liquide=ACIDE, metal=None, bulles=False, precipite=None, flamme=False, h=1.7):
    s = f"\\fill[{liquide}] ({x - 0.2:.2f},{y + 1.0:.2f}) -- ({x + 0.2:.2f},{y + 1.0:.2f}) -- ({x + 0.2:.2f},{y + 0.35:.2f}) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
    if metal:
        s += f"\\fill[{metal}] ({x - 0.14:.2f},{y + 0.18:.2f}) rectangle ({x + 0.14:.2f},{y + 0.36:.2f});\n"
    if precipite:
        s += f"\\fill[{precipite}] ({x - 0.2:.2f},{y + 0.42:.2f}) -- ({x + 0.2:.2f},{y + 0.42:.2f}) -- ({x + 0.2:.2f},{y + 0.35:.2f}) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
    if bulles:
        for dx, dy in ((-0.08, 0.5), (0.07, 0.62), (-0.05, 0.75), (0.09, 0.86), (-0.1, 0.93)):
            s += f"\\draw[otInk!60,line width=0.4pt] ({x + dx:.2f},{y + dy:.2f}) circle (0.035);\n"
    s += f"\\draw[verre] ({x - 0.22:.2f},{y + h:.2f}) -- ({x - 0.22:.2f},{y + 0.35:.2f}) arc[start angle=180,end angle=360,radius=0.22] -- ({x + 0.22:.2f},{y + h:.2f});\n"
    if flamme:
        s += f"\\draw[otInk!70,line width=0.8pt] ({x + 0.05:.2f},{y + h + 0.05:.2f}) -- ({x + 0.35:.2f},{y + h + 0.5:.2f});\n"
        s += f"\\fill[otOrange!70] ({x + 0.02:.2f},{y + h + 0.05:.2f}) ellipse (0.07 and 0.14);\n"
    return s


# ====================================================================== cours 1 et exercice 1 : fer + acide chlorhydrique
def tube_retourne(x, y):
    """Tube à essais retourné (fond arrondi en haut), ouverture en bas : on y recueille un gaz léger."""
    return (f"\\draw[verre] ({x - 0.22:.2f},{y:.2f}) -- ({x - 0.22:.2f},{y + 1.35:.2f}) arc[start angle=180,end angle=0,radius=0.22] -- ({x + 0.22:.2f},{y:.2f});\n")


def experience(cor=False, cours=False):
    s = tube(0, 0, metal="otInk!55", bulles=True)
    s += "\\node[legN,num] at (0,2.1) {1};\n\\node[leg,anchor=north] at (0,0.0) {fer + acide\\\\chlorhydrique};\n"
    s += tube_retourne(3.0, 0.45)
    s += "\\draw[otInk!70,line width=0.8pt] (3.45,-0.1) -- (3.05,0.25);\n\\fill[otOrange!70] (3.0,0.3) ellipse (0.07 and 0.14);\n"
    s += "\\node[legN,num] at (3.0,2.25) {2};\n\\node[leg,anchor=north] at (3.0,-0.15) {gaz recueilli,\\\\flamme approchée :\\\\« pop »};\n"
    s += tube(6.0, 0, liquide="green!12", precipite="green!45!black!70")
    s += "\\node[legN,num] at (6.0,2.1) {3};\n\\node[leg,anchor=north] at (6.0,0.0) {solution + soude :\\\\précipité vert};\n"
    if cor or cours:
        s += "\\node[legV,anchor=north] at (3.0,-1.4) {gaz : dihydrogène H$_2$ ; ions formés : fer II Fe$^{2+}$};\n"
    return tikz(s)


FIGURES["c_experience"] = experience(cours=True)
FIGURES["en1_experience"] = experience()
FIGURES["ex1_cor"] = experience(cor=True)


# ====================================================================== équation avec atomes, ions et molécules
EQ_FER = [("Fe", "atome", 0), ("2 H$^{+}$", "ions", 2), ("Fe$^{2+}$", "ion", 2), ("H$_2$", "molécule", 0)]


def bilan_ions(cor=True):
    s = ""
    xs = [0.0, 1.9, 4.6, 6.4]
    for i, ((f, nature, ch), x) in enumerate(zip(EQ_FER, xs)):
        s += f"\\node[boite] at ({x:.2f},0) {{{f}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.5) {{{nature}}};\n"
            s += f"\\node[legG,anchor=north] at ({x:.2f},-0.95) {{charge ${'+' + str(ch) if ch else '0'}$}};\n"
    s += "\\node[leg] at (0.95,0) {$+$};\n\\node[leg] at (5.5,0) {$+$};\n\\draw[flN] (2.55,0) -- (3.95,0);\n"
    if cor:
        s += "\\node[legV,anchor=north] at (3.2,-1.45) {charges : $0 + 2 = 2$ à gauche, $2 + 0 = 2$ à droite};\n"
    return tikz(s)


FIGURES["c_bilan"] = bilan_ions()
FIGURES["en2_equation"] = bilan_ions(cor=False)
FIGURES["ex2_cor"] = bilan_ions()


# ====================================================================== cours 3 et exercice 3 : quels métaux ?
METAUX = [("cuivre", "orange!60!brown", False), ("zinc", "otInk!35", True), ("fer", "otInk!55", True), ("aluminium", "otInk!15", True)]


def metaux(cor=False):
    s = ""
    for i, (nom, col, attaque) in enumerate(METAUX):
        x = 2.0 * i
        s += tube(x, 0, metal=col, bulles=attaque)
        s += f"\\node[legN,num] at ({x:.2f},2.1) {{{chr(65 + i)}}};\n\\node[leg,anchor=north] at ({x:.2f},0.0) {{{nom}}};\n"
        if cor:
            s += f"\\node[{'legV' if attaque else 'legR'},anchor=north] at ({x:.2f},-0.45) {{{'attaqué' if attaque else 'pas attaqué'}}};\n"
    s += "\\node[legG,anchor=north] at (3.0,-0.95) {dans chaque tube : acide chlorhydrique};\n"
    return tikz(s)


FIGURES["c_metaux"] = metaux(cor=True)
FIGURES["en3_metaux"] = metaux()
FIGURES["ex3_cor"] = metaux(cor=True)


# ====================================================================== équations à ajuster (exercice 4)
def eq4(cor=False):
    lignes = [("zinc :", "Zn + H$^{+}$ $\\rightarrow$ Zn$^{2+}$ + H$_2$", "Zn + 2 H$^{+}$ $\\rightarrow$ Zn$^{2+}$ + H$_2$"),
              ("aluminium :", "Al + H$^{+}$ $\\rightarrow$ Al$^{3+}$ + H$_2$", "2 Al + 6 H$^{+}$ $\\rightarrow$ 2 Al$^{3+}$ + 3 H$_2$")]
    s = ""
    for i, (nom, brut, ajuste) in enumerate(lignes):
        y = -0.9 * i
        s += f"\\node[leg,anchor=east] at (1.7,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[{'legV' if cor else 'leg'},anchor=west] at (1.8,{y:.2f}) {{{ajuste if cor else brut}}};\n"
    if cor:
        s += "\\node[legG,anchor=north west] at (0,-1.4) {mêmes atomes et même charge totale de chaque côté};\n"
    return tikz(s)


FIGURES["en4_equations"] = eq4()
FIGURES["ex4_cor"] = eq4(cor=True)


# ====================================================================== évolution du pH (cours et exercice 5)
PH_C = [(0, 1.0), (2, 1.4), (4, 1.8), (6, 2.2), (8, 2.5), (10, 2.7), (12, 2.8), (14, 2.8), (16, 2.8)]


def courbe_ph(pts, cor=False, cours=False):
    s = ("\\begin{axis}[otWeb, axis lines=left, width=6.3cm, height=4.6cm, xmin=0, xmax=17, ymin=0, ymax=4, "
         "xtick={0,4,...,16}, ytick={0,1,2,3}, grid=major, clip=false, "
         "xlabel={temps (min)}, ylabel={pH}, "
         "xlabel style={at={(axis description cs:0.5,0)},anchor=north,yshift=-15pt}, "
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    coords = " ".join(f"({t},{p})" for t, p in pts)
    s += f"\\addplot[red!70!black,line width=1.2pt,mark=*,mark size=1.3pt] coordinates {{{coords}}};\n"
    if cor or cours:
        s += "\\node[legV,anchor=south west] at (axis cs:0.5,3.5) {le pH augmente : ions H$^{+}$ consommés};\n"
        s += "\\node[legR,anchor=south] at (axis cs:12.5,3.0) {palier : réaction terminée};\n"
    return tikz(s + "\\end{axis}\n")


FIGURES["c_ph"] = courbe_ph(PH_C, cours=True)
FIGURES["en5_ph"] = courbe_ph(PH_C)
FIGURES["ex5_cor"] = courbe_ph(PH_C, cor=True)


# ====================================================================== neutralisation (cours et exercice 6)
BBT = [("jaune", "yellow!60", "acide"), ("vert", "green!45", "neutre"), ("bleu", "blue!45", "basique")]


def neutralisation(cor=False):
    s = ""
    for i, (coul, col, car) in enumerate(BBT):
        x = 2.9 * i
        s += f"\\fill[{col}] ({x - 0.5:.2f},0.03) rectangle ({x + 0.5:.2f},0.85);\n"
        s += f"\\draw[verre] ({x - 0.55:.2f},1.4) -- ({x - 0.55:.2f},0) -- ({x + 0.55:.2f},0) -- ({x + 0.55:.2f},1.4);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{coul}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.5) {{{car}}};\n"
        if i < 2:
            s += f"\\draw[flN] ({x + 0.75:.2f},0.6) -- ({x + 2.15:.2f},0.6);\n\\node[legN,anchor=south] at ({x + 1.45:.2f},0.68) {{+ soude}};\n"
    s += "\\node[legG,anchor=south] at (2.9,1.55) {acide chlorhydrique + bleu de bromothymol, puis ajout de soude};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.9,-0.95) {H$^{+}$ + HO$^{-}$ $\\rightarrow$ H$_2$O : au virage au vert, pH $= 7$};\n"
    return tikz(s)


FIGURES["c_neutralisation"] = neutralisation(cor=True)
FIGURES["en6_neutralisation"] = neutralisation()
FIGURES["ex6_cor"] = neutralisation(cor=True)


# ====================================================================== pictogrammes de sécurité (exercice 7)

def losange(x, y):
    return f"\\draw[red!80!black,line width=1.3pt] ({x:.2f},{y + 0.55:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- ({x:.2f},{y - 0.55:.2f}) -- ({x - 0.55:.2f},{y:.2f}) -- cycle;\n"


def pictos(cor=False):
    s = ""
    # A : corrosif (deux gouttes qui tombent sur une main et une plaque)
    s += picto_corrosif(0, 0, 0.6)
    s += picto_inflammable(2.0, 0, 0.6)
    s += picto_toxique(4.0, 0, 0.6)
    for i, (l, nom) in enumerate((("A", "corrosif"), ("B", "inflammable"), ("C", "toxique"))):
        x = 2.0 * i
        s += f"\\node[legN,num] at ({x:.2f},0.92) {{{l}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.7) {{{nom}}};\n"
    return tikz(s)


FIGURES["en7_pictos"] = pictos()
FIGURES["ex7_cor"] = pictos(cor=True)


# ====================================================================== exercice 8 : le caillou venu du ciel
SOLUTIONS8 = [("eau de Javel", 11.5), ("eau du robinet", 7.0), ("vinaigre", 2.6)]


def caillou8(cor=False):
    s = "\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.6pt] (0,0) .. controls (0.2,0.5) and (0.9,0.6) .. (1.2,0.35) .. controls (1.4,0.1) and (1.1,-0.3) .. (0.6,-0.25) .. controls (0.2,-0.25) .. (0,0);\n"
    s += "\\node[leg,anchor=north] at (0.6,-0.35) {fragment du caillou};\n"
    for i, (nom, ph) in enumerate(SOLUTIONS8):
        x = 3.3 + 1.8 * i
        s += tube(x, -0.6, liquide=("blue!12" if ph > 7 else ("otNavy!6" if ph == 7 else ACIDE)), h=1.5)
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.65) {{{nom.replace(' ', chr(92) * 2, 1)}\\\\pH ${fr(ph)}$}};\n"
    if cor:
        s += "\\draw[otGreenDark,line width=1.0pt] (6.52,-0.55) rectangle (7.28,1.0);\n"
        s += "\\node[legV,anchor=south] at (6.9,1.05) {acide : attaque le fer};\n"
    return tikz(s)


FIGURES["en8_caillou"] = caillou8()
FIGURES["ex8_cor"] = caillou8(cor=True)


# ====================================================================== exercice 9 : pluies acides
PH9_NORMAL, PH9_ACIDE = 5.6, 4.5
M9_GOUTTIERE, PERTE9 = 1800.0, 3.0         # g, g de zinc perdus par an


def pluies9(cor=False):
    k = 0.8
    X = lambda p: (p - 3) * k
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({X(8.3):.2f},0);\n"
    for p in range(3, 9):
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(p):.2f},0) -- ({X(p):.2f},-0.08);\n\\node[leg,anchor=north] at ({X(p):.2f},-0.1) {{${p}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({X(8.3) + 0.05:.2f},-0.1) {{pH}};\n"
    s += f"\\draw[otGreenDark,line width=1.0pt] ({X(7):.2f},-0.05) -- ({X(7):.2f},0.25);\n\\node[legV,anchor=south] at ({X(7):.2f},0.27) {{neutre}};\n"
    s += f"\\fill[blue!65!black] ({X(PH9_NORMAL):.2f},0) circle (0.07);\n\\draw[rappel] ({X(PH9_NORMAL):.2f},0.07) -- ({X(PH9_NORMAL):.2f},0.75);\n"
    s += f"\\node[legB,anchor=south west] at ({X(PH9_NORMAL):.2f},0.75) {{pluie normale : $5{{,}}6$}};\n"
    s += f"\\fill[red!70!black] ({X(PH9_ACIDE):.2f},0) circle (0.07);\n\\draw[rappel] ({X(PH9_ACIDE):.2f},0.07) -- ({X(PH9_ACIDE):.2f},0.75);\n"
    s += f"\\node[legR,anchor=south east] at ({X(PH9_ACIDE):.2f},0.75) {{pluie acide : $4{{,}}5$}};\n"
    if cor:
        s += f"\\node[legV,anchor=north] at ({X(5.5):.2f},-0.6) {{pluie acide : plus d’ions H$^{{+}}$, le zinc est attaqué}};\n"
    return tikz(s)


FIGURES["en9_pluies"] = pluies9()
FIGURES["ex9_cor"] = pluies9(cor=True)


# ====================================================================== exercice 10 : la bouilloire en aluminium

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
    s = bouilloire_dessin(liquide="yellow!20", depot="otInk!12")
    s += "\\draw[rappel] (1.58,0.1) -- (2.4,0.1);\n\\node[leg,anchor=west] at (2.42,0.1) {cuve en aluminium};\n"
    s += "\\draw[rappel] (1.45,0.55) -- (2.4,0.62);\n\\node[leg,anchor=west] at (2.42,0.62) {détartrant acide};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (2.42,1.45) {bulles de dihydrogène :\\\\l’aluminium est attaqué};\n"
    return tikz(s)


FIGURES["en10_bouilloire"] = bouilloire10()
FIGURES["ex10_cor"] = bouilloire10(cor=True)


# ====================================================================== exercice 11 : gonfler un ballon au dihydrogène
V11_H2, RHO_H2, RHO_AIR = 2.4, 0.083, 1.2        # L, g/L, g/L


def ballon11(cor=False):
    s = "\\fill[yellow!25] (-0.55,0.05) -- (0.55,0.05) -- (0.55,0.6) -- (0.25,0.95) -- (-0.25,0.95) -- (-0.55,0.6) -- cycle;\n"
    s += "\\draw[verre] (-0.15,1.6) -- (-0.15,1.0) -- (-0.6,0.6) -- (-0.6,0) -- (0.6,0) -- (0.6,0.6) -- (0.15,1.0) -- (0.15,1.6);\n"
    s += "\\fill[otInk!40] (-0.35,0.06) rectangle (0.3,0.18);\n"
    for dx, dy in ((-0.2, 0.35), (0.1, 0.5), (0.25, 0.3), (-0.05, 0.7)):
        s += f"\\draw[otInk!60,line width=0.4pt] ({dx:.2f},{dy:.2f}) circle (0.04);\n"
    s += "\\filldraw[fill=orange!30,draw=orange!70!black,line width=0.6pt] (0,2.15) circle (0.55);\n"
    s += "\\draw[rappel] (0.6,0.12) -- (1.1,0.12);\n\\node[leg,anchor=west] at (1.12,0.12) {zinc + acide chlorhydrique};\n"
    s += "\\draw[rappel] (0.55,2.15) -- (1.1,2.15);\n\\node[leg,anchor=west] at (1.12,2.15) {ballon : $2{,}4$ L de gaz};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (1.12,1.2) {dihydrogène : $0{,}083$ g/L\\\\moins dense que l’air ($1{,}2$ g/L)};\n"
    return tikz(s)


FIGURES["en11_ballon"] = ballon11()
FIGURES["ex11_cor"] = ballon11(cor=True)


# ====================================================================== exercice 12 : la soude du savonnier
RHO12, V12, POURC12 = 1.33, 1.0, 30           # kg/L, L, % en masse


def soude12(cor=False):
    s = "\\filldraw[fill=blue!8,draw=otInk!70,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (1.4,2.6);\n"
    s += "\\filldraw[fill=red!45,draw=otInk!70,line width=0.6pt] (0.4,2.6) rectangle (1.0,3.0);\n"
    s += picto_corrosif(0.7, 1.45, 0.45)
    lig = ["lessive de soude : $1{,}0$ L", "pH : $14$", "soude : $30\\ \\%$ en masse", "masse volumique : $1{,}33$ kg/L"]
    for i, l in enumerate(lig):
        s += f"\\node[leg,anchor=west] at (1.7,{2.3 - 0.45 * i:.2f}) {{{l}}};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (1.7,0.35) {$m = 1{,}33$ kg ;\\\\soude : $0{,}30 \\times 1{,}33 \\approx 0{,}40$ kg};\n"
    return tikz(s)


FIGURES["en12_soude"] = soude12()
FIGURES["ex12_cor"] = soude12(cor=True)
