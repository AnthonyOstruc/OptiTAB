# -*- coding: utf-8 -*-
"""Figures de la notion « Mélanges, solutions et masse volumique » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : masses, volumes, niveaux d'éprouvette et masses volumiques sont définis ici UNE fois et relus par
verif_517.py ; les niveaux de liquide sont tracés à l'échelle des graduations ; dans les colonnes de liquides,
l'ordre des couches et la position des objets découlent des masses volumiques. Les énoncés ne portent pas la réponse.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}
EAU, HUILE, MIEL, SIROP = "otNavy!14", "yellow!45", "orange!45", "green!30"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== verrerie
def becher(x, y, liquides, nom=None, larg=1.2, haut=1.5, grains=None, depot=None):
    """liquides : (hauteur, couleur) de bas en haut ; grains : particules en suspension ; depot : couleur d'un dépôt au fond."""
    s = ""
    yy = y
    for h, c in liquides:
        s += f"\\fill[{c}] ({x - larg / 2 + 0.03:.2f},{yy:.2f}) rectangle ({x + larg / 2 - 0.03:.2f},{yy + h:.2f});\n"
        yy += h
    if depot:
        s += f"\\fill[{depot}] ({x - larg / 2 + 0.03:.2f},{y:.2f}) -- ({x + larg / 2 - 0.03:.2f},{y:.2f}) -- ({x + larg / 2 - 0.03:.2f},{y + 0.12:.2f}) .. controls ({x:.2f},{y + 0.3:.2f}) .. ({x - larg / 2 + 0.03:.2f},{y + 0.12:.2f}) -- cycle;\n"
    if grains:
        for dx, dy in ((-0.3, 0.25), (0.1, 0.55), (0.3, 0.2), (-0.1, 0.8), (0.25, 0.85), (-0.32, 0.6), (0.0, 0.32), (0.34, 0.5)):
            s += f"\\fill[{grains}] ({x + dx * larg / 1.0:.2f},{y + dy:.2f}) circle (0.045);\n"
    s += f"\\draw[verre] ({x - larg / 2:.2f},{y + haut:.2f}) -- ({x - larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y + haut:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def eprouvette(x, y, v_haut, v_max=100, nom=None, couleur=EAU, k=0.03, graduations=10, objet=None):
    """Éprouvette graduée de 0 à v_max mL (k cm par mL), liquide jusqu'à v_haut mL ; objet = couleur d'un objet immergé."""
    s = f"\\fill[{couleur}] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + v_haut * k:.3f});\n"
    if objet:
        s += f"\\filldraw[fill={objet},draw=otInk!70,line width=0.5pt] ({x - 0.17:.2f},{y + 0.04:.2f}) -- ({x + 0.15:.2f},{y + 0.06:.2f}) -- ({x + 0.12:.2f},{y + 0.36:.2f}) -- ({x - 0.14:.2f},{y + 0.33:.2f}) -- cycle;\n"
    s += (f"\\draw[verre] ({x - 0.45:.2f},{y + v_max * k + 0.25:.2f}) -- ({x - 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x - 0.35:.2f},{y:.2f}) -- "
          f"({x + 0.35:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x + 0.45:.2f},{y + v_max * k + 0.25:.2f});\n")
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 0.6:.2f},{y - 0.12:.2f}) rectangle ({x + 0.6:.2f},{y:.2f});\n"
    for v in range(graduations, v_max + 1, graduations):
        s += f"\\draw[otInk!70,line width=0.45pt] ({x + 0.35:.2f},{y + v * k:.3f}) -- ({x + 0.18:.2f},{y + v * k:.3f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.17:.2f}) {{{nom}}};\n"
    return s


def lecture(x, y, v, k, txt, cote="droite"):
    """Étiquette de lecture du niveau v (trait de rappel horizontal, hors du verre)."""
    if cote == "droite":
        return f"\\draw[rappel] ({x + 0.4:.2f},{y + v * k:.3f}) -- ({x + 0.8:.2f},{y + v * k:.3f});\n\\node[leg,anchor=west] at ({x + 0.82:.2f},{y + v * k:.3f}) {{{txt}}};\n"
    return f"\\draw[rappel] ({x - 0.4:.2f},{y + v * k:.3f}) -- ({x - 0.8:.2f},{y + v * k:.3f});\n\\node[leg,anchor=east] at ({x - 0.82:.2f},{y + v * k:.3f}) {{{txt}}};\n"


def balance(x, y, affiche, nom=None, col="otInk"):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.8:.2f},{y + 0.55:.2f}) rectangle ({x + 0.8:.2f},{y + 0.63:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.7:.2f},{y + 0.1:.2f}) rectangle ({x + 0.7:.2f},{y + 0.45:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text={col}] at ({x:.2f},{y + 0.275:.3f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def coupelle(x, y, contenu=None):
    s = f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] ({x - 0.35:.2f},{y + 0.18:.2f}) -- ({x - 0.25:.2f},{y:.2f}) -- ({x + 0.25:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y + 0.18:.2f});\n"
    if contenu:
        s += f"\\fill[{contenu}] ({x - 0.2:.2f},{y + 0.05:.2f}) .. controls ({x:.2f},{y + 0.3:.2f}) .. ({x + 0.2:.2f},{y + 0.05:.2f}) -- cycle;\n"
    return s


# ====================================================================== cours 1 : mélanges
FIGURES["c_melanges"] = tikz(
    becher(0, 0, [(1.0, SIROP)], nom="eau et sirop :\\\\homogène"),
    becher(2.7, 0, [(0.6, EAU), (0.4, HUILE)], nom="eau et huile :\\\\hétérogène"),
    becher(5.4, 0, [(1.0, "brown!18")], nom="eau boueuse :\\\\hétérogène", grains="brown!70!black"),
    "\\draw[rappel] (3.3,0.8) -- (3.75,1.05);\n\\node[leg,anchor=west] at (3.77,1.05) {huile};\n",
    "\\draw[rappel] (3.3,0.3) -- (3.75,0.3);\n\\node[leg,anchor=west] at (3.77,0.3) {eau};\n")


# ====================================================================== cours 2 : dissolution, masse conservée
M_EAU_C, M_SEL_C = 200.0, 10.0
M_BECHER_C = 95.0


def dissolution_c():
    tot = M_BECHER_C + M_EAU_C + M_SEL_C
    s = becher(-0.33, 0.63, [(0.8, EAU)], larg=0.9, haut=1.1) + coupelle(0.45, 0.63, "white!85!otInk")
    s += balance(0, 0, f"${fr(tot, 1)}$ g", "avant : eau + sel")
    s += becher(3.67, 0.63, [(0.8, EAU)], larg=0.9, haut=1.1) + coupelle(4.45, 0.63)
    s += balance(4.0, 0, f"${fr(tot, 1)}$ g", "après : eau salée")
    s += "\\draw[flN] (1.4,1.35) -- (2.4,1.35);\n\\node[legN,anchor=south] at (1.9,1.43) {on verse,\\\\on agite};\n"
    return tikz(s)


FIGURES["c_dissolution"] = dissolution_c()


# ====================================================================== cours 3 : décantation et filtration
def entonnoir(x, y, filtrat=EAU, residu="brown!60!black", nom=None):
    s = f"\\draw[verre] ({x - 0.6:.2f},{y + 1.6:.2f}) -- ({x - 0.08:.2f},{y + 0.9:.2f}) -- ({x - 0.08:.2f},{y + 0.55:.2f});\n"
    s += f"\\draw[verre] ({x + 0.6:.2f},{y + 1.6:.2f}) -- ({x + 0.08:.2f},{y + 0.9:.2f}) -- ({x + 0.08:.2f},{y + 0.55:.2f});\n"
    s += f"\\draw[otInk!50,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({x - 0.5:.2f},{y + 1.55:.2f}) -- ({x:.2f},{y + 0.98:.2f}) -- ({x + 0.5:.2f},{y + 1.55:.2f});\n"
    s += f"\\fill[{residu}] ({x - 0.16:.2f},{y + 1.16:.2f}) -- ({x:.2f},{y + 1.0:.2f}) -- ({x + 0.16:.2f},{y + 1.16:.2f}) -- cycle;\n"
    s += becher(x, y - 0.6, [(0.45, filtrat)], larg=1.0, haut=1.05)
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.66:.2f}) {{{nom}}};\n"
    return s


def separation(cor=True, lettres=("1", "2", "3")):
    s = becher(0, 0, [(1.0, "brown!18")], grains="brown!70!black", larg=1.0, haut=1.4)
    s += becher(2.7, 0, [(0.85, "brown!8")], depot="brown!60!black", larg=1.0, haut=1.4)
    s += entonnoir(5.4, 0.6)
    noms = ["eau boueuse", "décantation :\\\\la terre tombe\\\\au fond", "filtration :\\\\le filtre retient\\\\les grains"] if cor else ["", "", ""]
    for x, n, l in zip((0, 2.7, 5.4), noms, lettres):
        s += f"\\node[legN,num] at ({x:.2f},2.55) {{{l}}};\n"
        if n:
            s += f"\\node[leg,anchor=north] at ({x:.2f},-0.08) {{{n}}};\n"
    s += "\\draw[flN] (0.65,0.7) -- (2.05,0.7);\n\\draw[flN] (3.35,0.7) -- (4.6,0.7);\n"
    if cor:
        s += "\\draw[rappel] (5.95,0.25) -- (6.4,0.25);\n\\node[leg,anchor=west] at (6.42,0.25) {filtrat\\\\limpide};\n"
    return tikz(s)


FIGURES["c_separation"] = separation()


# ====================================================================== cours 4 : mesure d'une masse volumique
V_C, M_C = 80.0, 63.2              # éthanol


def mesure_c():
    k = 0.025
    s = eprouvette(0, 0, V_C, v_max=100, nom="éprouvette", k=k) + lecture(0, 0, V_C, k, "$80{,}0$ mL")
    s += balance(3.4, 0, f"${fr(M_C, 1)}$ g", nom="masse du liquide seul")
    return tikz(s)


FIGURES["c_mesure"] = mesure_c()


# ====================================================================== colonnes de liquides (cours et exercice 8)
def colonne(x, couches, objets, larg=1.3, cote=True):
    """couches : (nom, rho, couleur, hauteur) de bas en haut ; objets : (nom, rho, couleur, forme).
    Un objet se place à l'interface entre la couche plus dense que lui et la couche moins dense."""
    s, y, bornes = "", 0.0, []
    for nom, r_, c, h in couches:
        s += f"\\fill[{c}] ({x - larg / 2 + 0.03:.2f},{y:.2f}) rectangle ({x + larg / 2 - 0.03:.2f},{y + h:.2f});\n"
        bornes.append((y, y + h, nom, r_))
        y += h
    haut = y + 0.5
    s += f"\\draw[verre] ({x - larg / 2:.2f},{haut:.2f}) -- ({x - larg / 2:.2f},0) -- ({x + larg / 2:.2f},0) -- ({x + larg / 2:.2f},{haut:.2f});\n"
    if cote:
        for y0, y1, nom, r_ in bornes:
            s += f"\\draw[rappel] ({x + larg / 2 + 0.05:.2f},{(y0 + y1) / 2:.2f}) -- ({x + larg / 2 + 0.4:.2f},{(y0 + y1) / 2:.2f});\n"
            s += f"\\node[leg,anchor=west] at ({x + larg / 2 + 0.42:.2f},{(y0 + y1) / 2:.2f}) {{{nom} ({fr(r_)})}};\n"
    for i, (nom, r_, c, forme) in enumerate(objets):
        plus_dense = [b for b in bornes if b[3] > r_]
        yo = (plus_dense[-1][1] if plus_dense else 0.0)          # haut de la dernière couche plus dense que l'objet
        if not plus_dense:
            yo = 0.0
        xo = x - larg / 2 + 0.3 + 0.35 * i
        yc = yo + 0.13 if plus_dense else 0.13
        if forme == "rond":
            s += f"\\filldraw[fill={c},draw=otInk!70,line width=0.5pt] ({xo:.2f},{yc:.2f}) circle (0.12);\n"
        else:
            s += f"\\filldraw[fill={c},draw=otInk!70,line width=0.5pt] ({xo - 0.12:.2f},{yc - 0.1:.2f}) rectangle ({xo + 0.12:.2f},{yc + 0.12:.2f});\n"
    return s


COUCHES_C = [("eau", 1.00, EAU, 1.1), ("huile", 0.92, HUILE, 0.9)]
OBJETS_C = [("bille de verre", 2.50, "otNavy!45", "rond"), ("perle en plastique", 0.96, "red!45", "rond"), ("bouchon de liège", 0.24, "brown!40", "carre")]


def position(couches, r_):
    """Nom de la couche sur laquelle repose l'objet (None = au fond)."""
    plus_dense = [c for c in couches if c[1] > r_]
    return plus_dense[-1][0] if plus_dense else None


def flottaison_c():
    s = colonne(0, COUCHES_C, OBJETS_C, larg=1.4)
    # étiquettes des objets à gauche, reliées par un trait de rappel
    ys = {"bille de verre": 0.13, "perle en plastique": 1.1 + 0.13, "bouchon de liège": 2.0 + 0.13}
    for i, (nom, r_, c, f) in enumerate(OBJETS_C):
        xo = -0.7 + 0.3 + 0.35 * i
        s += f"\\draw[rappel] ({xo - 0.14:.2f},{ys[nom]:.2f}) -- (-1.0,{ys[nom]:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-1.02,{ys[nom]:.2f}) {{{nom} ({fr(r_)})}};\n"
    s += "\\node[legG,anchor=north] at (0,-0.1) {masses volumiques en g/mL};\n"
    return tikz(s)


FIGURES["c_flottaison"] = flottaison_c()


# ====================================================================== exercice 1 : quatre verres
VERRES1 = [("A", [(1.0, SIROP)], None, "homogène"), ("B", [(0.6, EAU), (0.4, HUILE)], None, "hétérogène"),
           ("C", [(1.0, "orange!35")], "orange!80!black", "hétérogène"), ("D", [(1.0, EAU)], None, "homogène")]
NOMS1 = {"A": "eau et sirop\\\\de menthe", "B": "eau et huile", "C": "jus d’orange\\\\avec pulpe", "D": "eau salée"}


def verres1(cor=False):
    s = ""
    for i, (l, liq, grains, rep) in enumerate(VERRES1):
        x = 2.45 * i
        s += becher(x, 0, liq, nom=NOMS1[l], larg=1.0, haut=1.4, grains=grains)
        s += f"\\node[legN,num] at ({x:.2f},1.75) {{{l}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.95) {{{rep}}};\n"
    return tikz(s)


FIGURES["en1_verres"] = verres1()
FIGURES["ex1_cor"] = verres1(cor=True)


# ====================================================================== exercice 2 : sirop de sucre
M_EAU2, M_SUCRE2 = 250.0, 20.0
SOLU_SUCRE = 2000.0               # g/L à 20 °C


def sucre2(cor=False):
    s = becher(0, 0.63, [(0.9, EAU)], larg=1.1, haut=1.2) + balance(0, 0, f"${fr(M_EAU2, 1)}$ g", "eau")
    s += coupelle(3.0, 0.63, "white!85!otInk") + balance(3.0, 0, f"${fr(M_SUCRE2, 1)}$ g", "sucre")
    if cor:
        s += "\\draw[flN] (4.2,0.9) -- (5.0,0.9);\n"
        s += becher(6.2, 0.63, [(0.95, EAU)], larg=1.1, haut=1.2) + balance(6.2, 0, f"${fr(M_EAU2 + M_SUCRE2, 1)}$ g", "eau sucrée", "otGreenDark")
    return tikz(s)


FIGURES["en2_sucre"] = sucre2()
FIGURES["ex2_cor"] = sucre2(cor=True)


# ====================================================================== exercice 3 : masse volumique de l'huile
V3, M3 = 50.0, 46.0


def huile3(cor=False):
    k = 0.04
    s = eprouvette(0, 0, V3, v_max=60, nom="huile", couleur=HUILE, k=k) + lecture(0, 0, V3, k, "$50{,}0$ mL")
    s += balance(3.9, 0, f"${fr(M3, 1)}$ g", nom="masse de l’huile seule")
    if cor:
        s += f"\\node[legV,anchor=north] at (3.9,2.4) {{$\\rho = {fr(M3 / V3)}$ g/mL}};\n"
    return tikz(s)


FIGURES["en3_huile"] = huile3()
FIGURES["ex3_cor"] = tikz(becher(0, 0, [(0.9, EAU), (0.5, HUILE)], larg=1.3, haut=1.8),
                          "\\draw[rappel] (0.7,1.15) -- (1.15,1.15);\n\\node[legV,anchor=west] at (1.17,1.15) {huile : $0{,}92$ g/mL, au-dessus};\n",
                          "\\draw[rappel] (0.7,0.45) -- (1.15,0.45);\n\\node[legN,anchor=west] at (1.17,0.45) {eau : $1{,}00$ g/mL};\n")


# ====================================================================== exercice 4 : identifier un métal
M4, V4_AVANT, V4_APRES = 157.4, 60.0, 80.0
METAUX4 = {"aluminium": 2.70, "fer": 7.87, "cuivre": 8.96, "plomb": 11.3}


def metal4(cor=False):
    k = 0.03
    s = eprouvette(0, 0, V4_AVANT, v_max=100, nom="avant", k=k) + lecture(0, 0, V4_AVANT, k, "$60{,}0$ mL", "gauche")
    s += eprouvette(1.6, 0, V4_APRES, v_max=100, nom="après", k=k, objet="otInk!45") + lecture(1.6, 0, V4_APRES, k, "$80{,}0$ mL")
    s += balance(4.8, 0, f"${fr(M4, 1)}$ g", nom="masse de la pièce")
    if cor:
        s += f"\\node[legV,anchor=north] at (2.6,-0.75) {{$V = 80{{,}}0 - 60{{,}}0 = 20{{,}}0$ mL $= 20{{,}}0$ cm³}};\n"
        s += f"\\node[legV,anchor=north] at (2.6,-1.2) {{$\\rho = {fr(M4 / (V4_APRES - V4_AVANT))}$ g/cm³ : fer}};\n"
    return tikz(s)


FIGURES["en4_metal"] = metal4()
FIGURES["ex4_cor"] = metal4(cor=True)


# ====================================================================== exercice 5 : solubilité du sel
SOLU_SEL = 360.0                  # g/L à 20 °C
M_SEL5, V_EAU5 = 100.0, 0.250
M_DISSOUS5 = SOLU_SEL * V_EAU5
RESTE5 = M_SEL5 - M_DISSOUS5


def sel5(cor=False):
    s = becher(0, 0, [(1.0, EAU)], larg=1.3, haut=1.5, depot="white!80!otInk" if cor else None)
    if not cor:
        s += coupelle(2.4, 0.0, "white!85!otInk")
        s += "\\node[leg,anchor=north] at (0,-0.08) {$250$ mL d’eau};\n\\node[leg,anchor=north] at (2.4,-0.08) {$100$ g de sel};\n"
        return tikz(s)
    s += "\\draw[rappel] (0.7,0.12) -- (1.15,0.12);\n\\node[legR,anchor=west] at (1.17,0.12) {sel non dissous : $10$ g};\n"
    s += "\\draw[rappel] (0.7,0.75) -- (1.15,0.75);\n\\node[legV,anchor=west] at (1.17,0.75) {solution saturée : $90$ g de sel dissous};\n"
    return tikz(s)


FIGURES["en5_sel"] = sel5()
FIGURES["ex5_cor"] = sel5(cor=True)


# ====================================================================== exercice 6 : la masse de l'air d'une salle
L6, l6, H6 = 8.0, 6.0, 3.0         # m
RHO_AIR = 1.2                      # g/L = kg/m³


def salle6(cor=False):
    a, b, c = 3.2, 1.2, 1.2         # dessin (cm), perspective cavalière
    s = f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt] (0,0) rectangle ({a},{c});\n"
    s += f"\\filldraw[fill=otNavy!3,draw=otNavy,line width=0.8pt] (0,{c}) -- ({b * 0.6},{c + b * 0.5}) -- ({a + b * 0.6},{c + b * 0.5}) -- ({a},{c}) -- cycle;\n"
    s += f"\\filldraw[fill=otNavy!10,draw=otNavy,line width=0.8pt] ({a},0) -- ({a + b * 0.6},{b * 0.5}) -- ({a + b * 0.6},{c + b * 0.5}) -- ({a},{c}) -- cycle;\n"
    s += f"\\node[leg,anchor=north] at ({a / 2},-0.05) {{$8{{,}}0$ m}};\n"
    s += f"\\node[leg,anchor=north west] at ({a + 0.3},{b * 0.25 - 0.05}) {{$6{{,}}0$ m}};\n"
    s += f"\\node[leg,anchor=east] at (-0.05,{c / 2}) {{$3{{,}}0$ m}};\n"
    if cor:
        s += f"\\node[legV,anchor=west,align=left] at ({a + 1.4},{c / 2 + 0.35}) {{$V = 144$ m³\\\\$m = 1{{,}}2 \\times 144$\\\\$m \\approx 173$ kg}};\n"
    return tikz(s)


FIGURES["en6_salle"] = salle6()
FIGURES["ex6_cor"] = salle6(cor=True)


# ====================================================================== exercice 7 : séparer l'eau boueuse
FIGURES["en7_etapes"] = separation(cor=False)
FIGURES["ex7_cor"] = separation(cor=True)


def evaporation7():
    s = "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt,rounded corners=2pt] (-1.1,0) rectangle (1.1,0.55);\n"
    s += "\\filldraw[fill=red!55!orange,draw=otInk!70,line width=0.6pt] (-0.95,0.55) rectangle (0.95,0.68);\n"
    s += "\\fill[otInk!60] (0.7,0.27) circle (0.09);\n\\fill[red!70!black] (-0.75,0.27) circle (0.05);\n"
    s += "\\begin{scope}[shift={(0,0.68)},scale=2.2]\n" + coupelle(0, 0)
    s += "\\fill[white!70!otInk] (-0.12,0.05) circle (0.035);\n\\fill[white!70!otInk] (0.05,0.07) circle (0.035);\n\\fill[white!70!otInk] (0.15,0.04) circle (0.035);\n"
    s += "\\end{scope}\n"
    s += "\\draw[rappel] (0.35,0.85) -- (1.4,1.4);\n\\node[legV,anchor=west,align=left] at (1.42,1.4) {il reste un dépôt solide :\\\\le filtrat contenait\\\\des espèces dissoutes};\n"
    s += "\\draw[rappel] (1.1,0.3) -- (1.4,0.3);\n\\node[leg,anchor=west] at (1.42,0.3) {plaque chauffante};\n"
    s += "\\node[leg,anchor=north] at (0,-0.08) {on chauffe le filtrat : l’eau s’évapore};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = evaporation7()


# ====================================================================== exercice 8 : la tour des liquides
COUCHES8 = [("miel", 1.42, MIEL, 0.8), ("eau", 1.00, EAU, 0.8), ("huile", 0.92, HUILE, 0.8)]
OBJETS8 = [("bille d’acier", 7.80, "otInk!45", "rond"), ("raisin sec", 1.20, "violet!45", "rond"),
           ("perle en plastique", 0.96, "red!45", "rond"), ("bouchon", 0.24, "brown!40", "carre")]


def flacons8():
    s = ""
    for i, (nom, r_, c, h) in enumerate(sorted(COUCHES8, key=lambda t: t[0])):
        x = 1.8 * i
        s += becher(x, 0, [(0.9, c)], nom=f"{nom} :\\\\${fr(r_)}$ g/mL", larg=1.0, haut=1.3)
    return tikz(s)


FIGURES["en8_flacons"] = flacons8()


def tour8():
    s = colonne(0, COUCHES8, OBJETS8, larg=1.7)
    ys = {}
    for i, (nom, r_, c, f) in enumerate(OBJETS8):
        pos = position(COUCHES8, r_)
        yb = sum(h for n_, _, _, h in COUCHES8[: [n for n, *_ in COUCHES8].index(pos) + 1]) if pos else 0.0
        ys[nom] = yb + 0.13
        xo = -0.85 + 0.3 + 0.35 * i
        s += f"\\draw[rappel] ({xo - 0.14:.2f},{ys[nom]:.2f}) -- (-1.15,{ys[nom]:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-1.17,{ys[nom]:.2f}) {{{nom} ({fr(r_)})}};\n"
    return tikz(s)


FIGURES["ex8_cor"] = tour8()


# ====================================================================== exercice 9 : la statuette est-elle en or ?
M9, V9_AVANT, V9_APRES = 630.0, 200.0, 260.0
METAUX9 = {"or": 19.3, "plomb": 11.3, "argent": 10.5, "laiton": 8.5}


def statuette9(cor=False):
    k = 0.009
    s = eprouvette(0, 0, V9_AVANT, v_max=300, nom="avant", k=k, graduations=50) + lecture(0, 0, V9_AVANT, k, "$200$ mL", "gauche")
    s += eprouvette(1.6, 0, V9_APRES, v_max=300, nom="après", k=k, graduations=50, objet="yellow!60!orange") + lecture(1.6, 0, V9_APRES, k, "$260$ mL")
    s += balance(4.8, 0, f"${fr(M9, 0)}$ g", nom="masse de la statuette")
    if cor:
        s += f"\\node[legV,anchor=north] at (2.5,-0.75) {{$V = 260 - 200 = 60$ cm³ ; $\\rho = {fr(M9 / (V9_APRES - V9_AVANT), 1)}$ g/cm³ : argent}};\n"
        s += f"\\node[legR,anchor=north] at (2.5,-1.2) {{ce n’est pas de l’or ($19{{,}}3$ g/cm³)}};\n"
    return tikz(s)


FIGURES["en9_statuette"] = statuette9()
FIGURES["ex9_cor"] = statuette9(cor=True)


# ====================================================================== exercice 10 : l'eau de mer
RHO_MER, SEL_MER, V10 = 1.025, 35.0, 3.0     # kg/L, g/L, L


def mer10(cor=False):
    s = becher(0, 0.63, [(0.95, "otNavy!20")], larg=1.2, haut=1.3) + balance(0, 0, "$1\\,025$ g", "$1{,}00$ L d’eau de mer")
    s += becher(3.6, 0.63, [(0.95, EAU)], larg=1.2, haut=1.3) + balance(3.6, 0, "$1\\,000$ g", "$1{,}00$ L d’eau douce")
    if cor:
        s += "\\node[legV,anchor=north] at (1.8,-1.0) {$1\\,025 - 1\\,000 = 25$ g de plus par litre :};\n"
        s += "\\node[legV,anchor=north] at (1.8,-1.45) {l’eau de mer est plus dense, elle porte mieux};\n"
    return tikz(s)


FIGURES["en10_mer"] = mer10()
FIGURES["ex10_cor"] = mer10(cor=True)


def marais10():
    s = coupelle(0, 0.2, "white!80!otInk") + "\\node[leg,anchor=north] at (0,0.1) {$105$ g de sel};\n"
    s += "\\node[legV,anchor=west,align=left] at (0.7,0.45) {$3{,}0 \\times 35 = 105$ g de sel\\\\après évaporation de $3{,}0$ L};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = marais10()


# ====================================================================== exercice 11 : le liquide mystère
M11_VIDE, M11_PLEIN, V11 = 102.0, 152.4, 40.0
RHO11 = {"éthanol": 0.79, "huile": 0.92, "eau": 1.00, "glycérol": 1.26}


def mystere11(cor=False):
    k = 0.04
    s = eprouvette(0, 0.63, 0, v_max=50, k=k) + balance(0, 0, f"${fr(M11_VIDE, 1)}$ g", "éprouvette vide")
    s += eprouvette(3.2, 0.63, V11, v_max=50, k=k, couleur="otNavy!8") + balance(3.2, 0, f"${fr(M11_PLEIN, 1)}$ g", "avec le liquide")
    s += lecture(3.2, 0.63, V11, k, "$40{,}0$ mL")
    if cor:
        s += f"\\node[legV,anchor=west,align=left] at (5.2,1.1) {{$m = {fr(M11_PLEIN - M11_VIDE, 1)}$ g\\\\$\\rho = {fr((M11_PLEIN - M11_VIDE) / V11)}$ g/mL\\\\c’est du glycérol}};\n"
    return tikz(s)


FIGURES["en11_mystere"] = mystere11()
FIGURES["ex11_cor"] = mystere11(cor=True)


def echelle11():
    k = 6.0
    v0 = 0.7
    X = lambda v: (v - v0) * k
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({X(1.35):.2f},0);\n"
    for v in (0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3):
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.2f},0) -- ({X(v):.2f},-0.08);\n\\node[leg,anchor=north] at ({X(v):.2f},-0.1) {{${fr(v, 1)}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({X(1.35) + 0.05:.2f},-0.1) {{g/mL}};\n"
    for i, (nom, r_) in enumerate(RHO11.items()):
        h = 0.5 + 0.45 * (i % 2)
        s += f"\\fill[otNavy] ({X(r_):.2f},0) circle (0.05);\n\\draw[rappel] ({X(r_):.2f},0.06) -- ({X(r_):.2f},{h:.2f});\n"
        s += f"\\node[legN,anchor=south] at ({X(r_):.2f},{h:.2f}) {{{nom}}};\n"
    r_ = (M11_PLEIN - M11_VIDE) / V11
    s += f"\\draw[otGreenDark,line width=1.0pt] ({X(r_):.2f},-0.75) -- ({X(r_):.2f},-0.45);\n\\node[legV,anchor=north] at ({X(r_):.2f},-0.78) {{mesure : ${fr(r_)}$}};\n"
    return tikz(s)


FIGURES["ex11_cor2"] = echelle11()


# ====================================================================== exercice 12 : la boisson de l'effort
M_EAU12, M_SUCRE12, M_SEL12, V12 = 500.0, 30.0, 1.5, 520.0


def bouteille_profil():
    """Bouteille de sport : corps arrondi, épaulement, goulot et bouchon à vis."""
    s = "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.8pt] (0.15,0) -- (1.25,0) .. controls (1.4,0) .. (1.4,0.15) -- (1.4,1.85) .. controls (1.4,2.25) and (0.95,2.3) .. (0.95,2.5) -- (0.95,2.62) -- (0.45,2.62) -- (0.45,2.5) .. controls (0.45,2.3) and (0,2.25) .. (0,1.85) -- (0,0.15) .. controls (0,0) .. (0.15,0) -- cycle;\n"
    s += "\\fill[cyan!18] (0.06,0.06) -- (1.34,0.06) -- (1.34,1.72) -- (0.06,1.72) -- cycle;\n\\draw[cyan!50!black,line width=0.6pt] (0.06,1.72) -- (1.34,1.72);\n"
    s += "\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.6pt,rounded corners=1pt] (0.38,2.62) rectangle (1.02,2.95);\n"
    s += "\\filldraw[fill=white,draw=otInk!45,line width=0.5pt,rounded corners=2pt] (0.12,0.55) rectangle (1.28,1.2);\n"
    s += "\\node[font=\\otRegular\\fontsize{7}{8}\\selectfont,text=otInk!80] at (0.7,0.875) {boisson};\n"
    return s


def boisson12(cor=False):
    s = bouteille_profil()
    lig = ["eau : $500$ g", "sucre : $30$ g", "sel : $1{,}5$ g"]
    for i, l in enumerate(lig):
        s += f"\\node[leg,anchor=west] at (1.7,{2.3 - 0.45 * i:.2f}) {{{l}}};\n"
    s += "\\node[leg,anchor=west] at (1.7,0.75) {volume obtenu : $520$ mL};\n"
    if cor:
        tot = M_EAU12 + M_SUCRE12 + M_SEL12
        s += f"\\node[legV,anchor=west,align=left] at (1.7,-0.05) {{$m = {fr(tot, 1)}$ g ;\\\\$\\rho = {fr(tot / V12)}$ g/mL}};\n"
    return tikz(s)


FIGURES["en12_boisson"] = boisson12()
FIGURES["ex12_cor"] = boisson12(cor=True)
