# -*- coding: utf-8 -*-
"""Figures de la page « Tableau d’avancement : exercices corrigés (Première) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/tableau-d-avancement-premiere --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul avec ses unités et compare les dessins (droites
n(x) des graphiques, hauteurs des barres, cases des tableaux d’avancement,
graduations de la burette, de l’éprouvette et de la seringue) aux valeurs.

La page a 4 exercices : ex1_* (fer et soufre), ex2_* (calcaire et acide
chlorhydrique), ex3_* (titrage du diiode) et ex4_* (type bac : synthèse de
l’aspirine). Toutes les données ont 3 chiffres significatifs.
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
CASE = r"\otRegular\fontsize{9}{11}\selectfont"
ENTETE = r"\otMedium\fontsize{8.5}{10}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"

PREAMBULE_EXTRA = r"""
\definecolor{cFer}{HTML}{7A7F87}
\definecolor{cSoufre}{HTML}{E8B90C}
\definecolor{cDiiode}{HTML}{B5651D}
\colorlet{solAcide}{otNavy!14}
\colorlet{solThio}{otNavy!10}
\colorlet{solDiiode}{cDiiode!55}
\colorlet{solIncolore}{otNavy!6}
\colorlet{calcaire}{otInk!18}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) : masses en g, volumes en L,
# concentrations en mol/L, masses molaires en g/mol
# ---------------------------------------------------------------------------
EX1_M = {"Fe": F(56), "S": F(32), "FeS": F(88)}
EX1_MASSE = {"Fe": F(56, 10), "S": F(4)}            # 5,60 g et 4,00 g
EX2_M_CACO3 = F(100)
EX2_MASSE = F(2)                                     # 2,00 g
EX2_C, EX2_V = F(1, 2), F(50, 1000)                  # 0,500 mol/L ; 50,0 mL
EX2_VM = F(24)                                       # 24,0 L/mol à 20 °C
EX3_C1 = F(1, 10)                                    # thiosulfate : 0,100 mol/L
EX3_V0 = F(10, 1000)                                 # 10,0 mL de solution de diiode
EX3_VE = F(12, 1000)                                 # 12,0 mL à l'équivalence
EX3_M_I2 = F(2538, 10)                               # 253,8 g/mol
EX3_ETIQUETTE = F(15)                                # 15 g/L annoncés
EX4_M = {"AS": F(138), "ANH": F(102), "ASP": F(180)}
EX4_MASSE_AS = F(69, 10)                             # 6,90 g
EX4_RHO, EX4_V_ANH = F(108, 100), F(85, 10)          # 1,08 g/mL ; 8,50 mL
EX4_M_EXP = F(63, 10)                                # 6,30 g d'aspirine obtenue

# Grandeurs calculées (même calcul que la page)
EX1_N = {k: EX1_MASSE[k] / EX1_M[k] for k in EX1_MASSE}              # 0,100 et 0,125 mol
EX1_XMAX = min(EX1_N.values())                                       # 0,100 mol : fer limitant
EX1_FIN = {"Fe": EX1_N["Fe"] - EX1_XMAX, "S": EX1_N["S"] - EX1_XMAX, "FeS": EX1_XMAX}
EX1_MASSE_FIN = {"S": EX1_FIN["S"] * EX1_M["S"], "FeS": EX1_FIN["FeS"] * EX1_M["FeS"]}   # 0,800 g et 8,80 g
EX2_N1 = EX2_MASSE / EX2_M_CACO3                                     # 0,0200 mol
EX2_N2 = EX2_C * EX2_V                                               # 0,0250 mol
EX2_XMAX = min(EX2_N1, EX2_N2 / 2)                                   # 0,0125 mol : H+ limitant
EX2_RESTE = EX2_N1 - EX2_XMAX                                        # 0,00750 mol
EX2_M_RESTE = EX2_RESTE * EX2_M_CACO3                                # 0,750 g
EX2_V_CO2 = EX2_XMAX * EX2_VM                                        # 0,300 L
EX2_V_ACIDE = 2 * EX2_N1 / EX2_C                                     # 0,0800 L
EX3_N1 = EX3_C1 * EX3_VE                                             # 1,20 × 10^-3 mol
EX3_N_I2 = EX3_N1 / 2                                                # 6,00 × 10^-4 mol
EX3_C0 = EX3_N_I2 / EX3_V0                                           # 6,00 × 10^-2 mol/L
EX3_CM = EX3_C0 * EX3_M_I2                                           # 15,228 g/L
EX4_N_AS = EX4_MASSE_AS / EX4_M["AS"]                                # 0,0500 mol
EX4_MASSE_ANH = EX4_RHO * EX4_V_ANH                                  # 9,18 g
EX4_N_ANH = EX4_MASSE_ANH / EX4_M["ANH"]                             # 0,0900 mol
EX4_XMAX = min(EX4_N_AS, EX4_N_ANH)                                  # 0,0500 mol
EX4_M_MAX = EX4_XMAX * EX4_M["ASP"]                                  # 9,00 g
EX4_XF = EX4_M_EXP / EX4_M["ASP"]                                    # 0,0350 mol
EX4_RENDEMENT = EX4_XF / EX4_XMAX                                    # 0,700

# Échelles des dessins (relues par verifier.py)
EX3_BECHER_CM_PAR_ML = F(45, 1000)        # hauteur de liquide dans le bécher : 0,045 cm par mL
EX3_BURETTE_CM_PAR_ML = F(11, 10)         # zoom sur la burette : 1,1 cm par mL
EX4_EPROUVETTE_CM_PAR_ML = F(3, 10)       # éprouvette : 0,3 cm par mL
EX2_SERINGUE_CM_PAR_ML = F(15, 1000)      # seringue : 0,015 cm par mL


def f2(x):
    return f"{float(x):.3f}"


def fixe(x, d=1):
    """Nombre à la française (LaTeX) avec d décimales : 0{,}100."""
    return f"{float(x):.{d}f}".replace(".", "{,}")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG, PAS_FRAC = 0.56, 1.05


def legende(t, x, y, lignes, police=TXT):
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def trait(t, x, y, coul, texte, police=TXT, pointille=False):
    style = f"{coul}, line width=1.4pt" + (", dash pattern=on 4pt off 2.5pt" if pointille else "")
    t.append(rf"\draw[{style}] ({f2(x)},{f2(y)}) -- ({f2(x + 0.6)},{f2(y)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.75)},{f2(y)}) {{{texte}}};")


def fleche(t, x1, y1, x2, y2, coul=GRIS, epais=1.1):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.4mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


# ---------------------------------------------------------------------------
# Tableau d'avancement dessiné (un tableau de 5 à 7 colonnes déborderait sur
# téléphone : on le dessine, comme sur la page « Quantité de matière »)
# ---------------------------------------------------------------------------
def tableau_av(especes, nb_reactifs, larg, lignes, orange=(), police=CASE):
    """especes : formules (avec coefficients) ; larg : largeurs [état, x, espèce 1, …] ;
    lignes : (état, avancement, [cases]) ; orange : cases (ligne, espèce) du réactif limitant."""
    t = debut()
    X = [0.0]
    for w in larg:
        X.append(X[-1] + w)
    hauteurs = [0.62, 0.76] + [0.6] * len(lignes)
    Y = [0.0]
    for h in hauteurs:
        Y.append(Y[-1] - h)
    n = len(hauteurs)
    t.append(rf"\fill[otSky] ({f2(X[0])},{f2(Y[0])}) rectangle ({f2(X[-1])},{f2(Y[2])});")
    if lignes and lignes[-1][0] == "final":
        t.append(rf"\fill[otGreen!14] ({f2(X[0])},{f2(Y[n - 1])}) rectangle ({f2(X[-1])},{f2(Y[n])});")
    t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(X[0])},{f2(Y[0])}) rectangle ({f2(X[-1])},{f2(Y[n])});")
    for y in Y[1:-1]:
        t.append(rf"\draw[otMuted!80, line width=0.5pt] ({f2(X[0])},{f2(y)}) -- ({f2(X[-1])},{f2(y)});")
    t.append(rf"\draw[otMuted!80, line width=0.5pt] ({f2(X[1])},{f2(Y[1])}) -- ({f2(X[1])},{f2(Y[n])});")
    t.append(rf"\draw[otMuted!80, line width=0.5pt] ({f2(X[2])},{f2(Y[0])}) -- ({f2(X[2])},{f2(Y[n])});")
    for x in X[3:-1]:
        t.append(rf"\draw[otMuted!55, line width=0.45pt] ({f2(x)},{f2(Y[2])}) -- ({f2(x)},{f2(Y[n])});")

    def milieu(i):
        return (X[i] + X[i + 1]) / 2

    y = (Y[0] + Y[1]) / 2
    etiq(t, (X[0] + X[2]) / 2, y, "Équation", coul=NAVY, police=ENTETE)
    for i, esp in enumerate(especes):
        etiq(t, milieu(2 + i), y, esp, police=police)
    for j in range(1, len(especes)):
        signe = r"$\rightarrow$" if j == nb_reactifs else "$+$"
        t.append(rf"\node[text=otInk, font={police}, inner sep=0pt] at ({f2(X[2 + j])},{f2(y)}) {{{signe}}};")
    y = (Y[1] + Y[2]) / 2
    etiq(t, milieu(0), y, "État", coul=NAVY, police=ENTETE)
    etiq(t, milieu(1), y, r"$x$\\(mol)", coul=NAVY, police=ENTETE, extra=", align=center")
    etiq(t, (X[2] + X[-1]) / 2, y, "Quantités de matière (mol)", coul=NAVY, police=ENTETE)
    for r, (etat, av, cases) in enumerate(lignes):
        y = (Y[2 + r] + Y[3 + r]) / 2
        etiq(t, milieu(0), y, etat, police=police)
        etiq(t, milieu(1), y, av, police=police)
        for i, c in enumerate(cases):
            coul = ORANGE_TXT if (r, i) in orange else "otInk"
            etiq(t, milieu(2 + i), y, (r"\textbf{" + c + "}") if (r, i) in orange else c, coul=coul, police=police)
    return fin(t)


# ---------------------------------------------------------------------------
# Barres (hauteur = valeur × k, même échelle dans une figure)
# ---------------------------------------------------------------------------
def barres(t, valeurs, k, x0=0.0, pas=1.7, larg=0.9, y0=0.0):
    """valeurs : liste de (nom, valeur, couleur, texte de la valeur ou None)."""
    xfin = x0 + pas * len(valeurs) + 0.1
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) -- ({f2(xfin)},{f2(y0)});")
    for i, (nom, v, coul, txt) in enumerate(valeurs):
        x = x0 + 0.4 + pas * i
        h = float(v) * k
        if h > 0:
            t.append(rf"\filldraw[fill={coul}!45, draw={coul}, line width=0.8pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + h)});")
        etiq(t, x + larg / 2, y0 - 0.1, nom, ancre="north", police=TXT)
        if txt:
            etiq(t, x + larg / 2, y0 + h + 0.07, txt, ancre="south", police=PETIT)
    return xfin


# ---------------------------------------------------------------------------
# Graphique n(x) : quantités de matière en fonction de l'avancement
# ---------------------------------------------------------------------------
class Graphe:
    """Repère gradué (sans quadrillage) ; kx, ky en cm par unité ; graduations à la française."""

    def __init__(self, t, kx, ky, xmax, ymax, xticks, yticks, xtitre, ytitre, dx=2, dy=2):
        self.t, self.kx, self.ky = t, kx, ky
        X, Y = float(xmax) * kx, float(ymax) * ky
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- ({f2(X)},0);")
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- (0,{f2(Y)});")
        for g in xticks:
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(g * kx)},0) -- ({f2(g * kx)},-0.08);")
            etiq(t, float(g) * kx, -0.12, f"${fixe(g, dx)}$", ancre="north", coul=GRIS, police=PETIT)
        for g in yticks:
            t.append(rf"\draw[otInk, line width=0.7pt] (0,{f2(g * ky)}) -- (-0.08,{f2(g * ky)});")
            etiq(t, -0.12, float(g) * ky, f"${fixe(g, dy)}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, 0, Y + 0.06, ytitre, ancre="south west", coul=GRIS, police=PETIT, extra=", xshift=-4pt")
        etiq(t, X + 0.1, 0, xtitre, ancre="west", coul=GRIS, police=PETIT)
        etiq(t, -0.12, -0.12, "$0$", ancre="north east", coul=GRIS, police=PETIT)
        self.X, self.Y = X, Y

    def cm(self, x, y):
        return f"({f2(float(x) * self.kx)},{f2(float(y) * self.ky)})"

    def droite(self, xa, ya, xb, yb, coul, pointille=False):
        style = f"{coul}, line width=1.5pt" + (", dash pattern=on 4pt off 2.5pt" if pointille else "")
        self.t.append(rf"\draw[{style}] {self.cm(xa, ya)} -- {self.cm(xb, yb)};")

    def pnt(self, x, y, coul=ORANGE, r=0.08):
        self.t.append(rf"\fill[{coul}] {self.cm(x, y)} circle ({r});")

    def verticale(self, x, y0, y1, coul=ORANGE):
        self.t.append(rf"\draw[{coul}, line width=1pt, dash pattern=on 3pt off 2pt] {self.cm(x, y0)} -- {self.cm(x, y1)};")


# ---------------------------------------------------------------------------
# Verrerie
# ---------------------------------------------------------------------------
def coupelle(t, x, y, coul, rayon=0.95):
    """Verre de montre (vu de profil) et petit tas de poudre."""
    t.append(rf"\fill[{coul}] ({f2(x - 0.62)},{f2(y + 0.06)}) .. controls ({f2(x - 0.3)},{f2(y + 0.62)}) and ({f2(x + 0.3)},{f2(y + 0.62)}) .. ({f2(x + 0.62)},{f2(y + 0.06)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x - rayon)},{f2(y + 0.18)}) .. controls ({f2(x - 0.5)},{f2(y - 0.12)}) and ({f2(x + 0.5)},{f2(y - 0.12)}) .. ({f2(x + rayon)},{f2(y + 0.18)});")


def becher(t, x, demi, haut, niveau, couleur, y=0.0):
    t.append(rf"\fill[{couleur}] ({f2(x - demi)},{f2(y)}) rectangle ({f2(x + demi)},{f2(y + niveau)});")
    t.append(rf"\draw[otInk, line width=0.9pt, line join=round] ({f2(x - demi - 0.12)},{f2(y + haut + 0.1)}) -- ({f2(x - demi)},{f2(y + haut)}) -- ({f2(x - demi)},{f2(y)}) -- ({f2(x + demi)},{f2(y)}) -- ({f2(x + demi)},{f2(y + haut)});")


def burette(t, x, ybas, yhaut, yniveau, couleur, pas=0.25):
    t.append(rf"\fill[{couleur}] ({f2(x - 0.14)},{f2(ybas + 0.5)}) rectangle ({f2(x + 0.14)},{f2(yniveau)});")
    t.append(rf"\draw[otInk, line width=0.9pt, line join=round] ({f2(x - 0.14)},{f2(yhaut)}) -- ({f2(x - 0.14)},{f2(ybas + 0.5)}) -- ({f2(x - 0.05)},{f2(ybas + 0.27)}) -- ({f2(x - 0.05)},{f2(ybas)});")
    t.append(rf"\draw[otInk, line width=0.9pt, line join=round] ({f2(x + 0.14)},{f2(yhaut)}) -- ({f2(x + 0.14)},{f2(ybas + 0.5)}) -- ({f2(x + 0.05)},{f2(ybas + 0.27)}) -- ({f2(x + 0.05)},{f2(ybas)});")
    k = 0
    while True:
        yy = yhaut - 0.3 - pas * k
        if yy <= ybas + 0.6:
            break
        t.append(rf"\draw[otInk!70, line width=0.45pt] ({f2(x - 0.14)},{f2(yy)}) -- ({f2(x - 0.14 + (0.11 if k % 2 == 0 else 0.06))},{f2(yy)});")
        k += 1
    t.append(rf"\fill[otInk!75, rounded corners=1pt] ({f2(x - 0.12)},{f2(ybas + 0.36)}) rectangle ({f2(x + 0.12)},{f2(ybas + 0.46)});")
    t.append(rf"\draw[otInk!75, line width=1.4pt, line cap=round] ({f2(x + 0.12)},{f2(ybas + 0.41)}) -- ({f2(x + 0.4)},{f2(ybas + 0.41)});")


def agitateur(t, x, demi=1.1):
    t.append(rf"\draw[otMuted, line width=0.8pt, fill=otRule!70, rounded corners=3pt] ({f2(x - demi)},-0.62) rectangle ({f2(x + demi)},-0.02);")
    t.append(rf"\fill[otMuted] ({f2(x + demi - 0.35)},-0.32) circle (0.09);")


def forme_fiole(x, s=1.0):
    def p(a, b):
        return f"({f2(x + a * s)},{f2(b * s)})"
    return (f"{p(-0.12, 3.3)} -- {p(-0.12, 1.72)} .. controls {p(-0.92, 1.5)} and {p(-0.92, 0)} .. {p(-0.42, 0)} "
            f"-- {p(0.42, 0)} .. controls {p(0.92, 0)} and {p(0.92, 1.5)} .. {p(0.12, 1.72)} -- {p(0.12, 3.3)}")


# ---------------------------------------------------------------------------
# Exercice 1 : fer et soufre
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    coupelle(t, 0, 0, "cFer")
    coupelle(t, 2.9, 0, "cSoufre")
    etiq(t, 0, -0.25, rf"${fixe(EX1_MASSE['Fe'], 2)}$ g de fer", ancre="north")
    etiq(t, 2.9, -0.25, rf"${fixe(EX1_MASSE['S'], 2)}$ g de soufre", ancre="north")
    fleche(t, 4.25, 0.25, 5.15, 0.25)
    # tube à essais contenant le mélange, chauffé par le bas
    t.append(r"\fill[otInk!35] (5.85,0.3) rectangle (6.25,0.7);")
    t.append(r"\fill[otInk!35] (6.05,0.3) circle (0.2);")
    t.append(r"\draw[otInk, line width=0.9pt] (5.85,1.75) -- (5.85,0.3) arc (180:360:0.2) -- (6.25,1.75);")
    t.append(rf"\draw[{ORANGE}, line width=1.2pt, fill=otOrange!25] (6.05,0.0) .. controls (5.8,-0.25) and (5.85,-0.5) .. (6.05,-0.6) .. controls (6.25,-0.5) and (6.3,-0.25) .. (6.05,0.0);")
    etiq(t, 6.05, -0.68, "chauffage", ancre="north", coul=GRIS, police=PETIT)
    legende(t, -0.95, -1.15, [("otInk", r"$\mathrm{Fe(s) + S(s) \longrightarrow FeS(s)}$"),
                              (GRIS, r"$M(\mathrm{Fe}) = 56{,}0$ g/mol ; $M(\mathrm{S}) = 32{,}0$ g/mol"),
                              (GRIS, r"$M(\mathrm{FeS}) = 88{,}0$ g/mol")])
    return fin(t)


EX1_ESPECES = [r"$\mathrm{Fe}$", r"$\mathrm{S}$", r"$\mathrm{FeS}$"]
EX1_LARG = [1.55, 1.0, 1.75, 1.75, 1.35]
EX1_LIGNES = [("initial", "$0$", ["$0{,}100$", "$0{,}125$", "$0$"]),
              ("en cours", "$x$", [r"$0{,}100 - x$", r"$0{,}125 - x$", "$x$"])]
EX1_FINALE = ("final", r"$x_{\max}$", ["$0$", "$0{,}0250$", "$0{,}100$"])


def ex1_corrige(qn):
    if qn == 2:
        return tableau_av(EX1_ESPECES, 2, EX1_LARG, EX1_LIGNES)
    if qn == 5:
        return tableau_av(EX1_ESPECES, 2, EX1_LARG, EX1_LIGNES + [EX1_FINALE], orange={(2, 0)})
    t = debut()
    if qn == 1:
        k = 24
        barres(t, [("fer", EX1_N["Fe"], "cFer", rf"${fixe(EX1_N['Fe'], 3)}$ mol"),
                   ("soufre", EX1_N["S"], "cSoufre", rf"${fixe(EX1_N['S'], 3)}$ mol")], k)
        legende(t, -0.3, -0.75, [("otInk", r"$n = \dfrac{m}{M}$ :"),
                                 (VERT, r"$\dfrac{5{,}60}{56{,}0} = 0{,}100$ mol et $\dfrac{4{,}00}{32{,}0} = 0{,}125$ mol")])
    elif qn == 3:
        g = Graphe(t, 50, 24, F(14, 100), F(155, 1000), [F(k, 50) for k in range(1, 7)], [F(5, 100), F(10, 100), F(15, 100)],
                   r"$x$ (mol)", r"$n$ (mol)", dx=2, dy=2)
        xm = EX1_XMAX
        g.droite(0, EX1_N["Fe"], xm, 0, "cFer")
        g.droite(0, EX1_N["S"], xm, EX1_N["S"] - xm, "cSoufre")
        g.droite(0, 0, xm, xm, VERT)
        g.verticale(xm, 0, EX1_N["S"] - xm)
        g.pnt(xm, 0)
        etiq(t, float(xm) * g.kx + 0.12, 0.12, r"$x_{\max} = 0{,}100$ mol", ancre="south west", coul=ORANGE_TXT, police=PETIT)
        y = -0.75
        trait(t, -0.3, y, "cFer", r"fer : $0{,}100 - x$")
        trait(t, 3.4, y, "cSoufre", r"soufre : $0{,}125 - x$")
        trait(t, -0.3, y - 0.55, VERT, r"FeS : $x$")
        legende(t, -0.3, y - 0.9, [(VERT, r"le fer s’épuise le premier : il est limitant")])
    else:
        k = 0.36
        x0, pas, larg = 0.4, 3.6, 1.1
        piles = [(x0, [(EX1_MASSE["Fe"], "cFer", r"fer $5{,}60$ g"), (EX1_MASSE["S"], "cSoufre", r"soufre $4{,}00$ g")], "avant"),
                 (x0 + pas, [(EX1_MASSE_FIN["FeS"], VERT, r"FeS $8{,}80$ g"), (EX1_MASSE_FIN["S"], "cSoufre", r"soufre $0{,}800$ g")], "après")]
        for x, morceaux, titre in piles:
            y = 0.0
            for m, c, texte in morceaux:
                h = float(m) * k
                t.append(rf"\filldraw[fill={c}!45, draw={c}, line width=0.8pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + h)});")
                etiq(t, x + larg + 0.12, y + h / 2, texte, ancre="west", police=PETIT)
                y += h
            etiq(t, x + larg / 2, -0.1, titre, ancre="north")
            etiq(t, x + larg / 2, y + 0.07, r"$9{,}60$ g", ancre="south", police=PETIT)
        t.append(rf"\draw[otInk, line width=0.9pt] (0,0) -- ({f2(x0 + pas + larg + 0.4)},0);")
        legende(t, -0.3, -0.7, [(VERT, r"$8{,}80 + 0{,}800 = 9{,}60$ g $= 5{,}60 + 4{,}00$ g")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : calcaire et acide chlorhydrique
# ---------------------------------------------------------------------------
def bulles(t, pts):
    for x, y, r in pts:
        t.append(rf"\draw[otInk!60, line width=0.6pt, fill=white] ({f2(x)},{f2(y)}) circle ({r});")


def ex2_enonce():
    t = debut()
    becher(t, 0, 1.0, 2.1, 1.45, "solAcide")
    for x, y, a in ((-0.55, 0.13, 0.22), (-0.1, 0.11, 0.2), (0.38, 0.14, 0.24), (0.7, 0.1, 0.17)):
        t.append(rf"\filldraw[fill=calcaire, draw=otInk!70, line width=0.6pt] ({f2(x - a)},0.02) -- ({f2(x - a * 0.6)},{f2(y + a * 0.7)}) -- ({f2(x + a * 0.4)},{f2(y + a * 0.8)}) -- ({f2(x + a)},0.02) -- cycle;")
    bulles(t, [(-0.45, 0.65, 0.05), (-0.3, 1.0, 0.06), (0.15, 0.8, 0.05), (0.45, 1.15, 0.06), (0.05, 1.3, 0.04), (0.6, 0.6, 0.05)])
    rap = "otMuted, line width=0.55pt"
    t.append(rf"\draw[{rap}] (0.9,1.05) -- (1.45,1.05);")
    etiq(t, 1.5, 1.05, r"$50{,}0$ mL d’acide chlorhydrique\\$[\mathrm{H^+}] = 0{,}500$ mol/L", ancre="west", extra=", align=left")
    t.append(rf"\draw[{rap}] (0.95,0.18) -- (1.45,0.18);")
    etiq(t, 1.5, 0.18, r"$2{,}00$ g de calcaire", ancre="west")
    t.append(rf"\draw[{rap}] (0.52,1.3) -- (1.45,1.85);")
    etiq(t, 1.5, 1.9, r"bulles de gaz", ancre="west")
    legende(t, -1.15, -0.35, [("otInk", r"$\mathrm{CaCO_3(s) + 2\,H^+(aq)}$"),
                              ("otInk", r"$\quad \longrightarrow \mathrm{Ca^{2+}(aq) + CO_2(g) + H_2O(\ell)}$")])
    return fin(t)


EX2_ESPECES = [r"$\mathrm{CaCO_3}$", r"$2\,\mathrm{H^+}$", r"$\mathrm{Ca^{2+}}$", r"$\mathrm{CO_2}$", r"$\mathrm{H_2O}$"]
EX2_LARG = [1.45, 0.95, 1.6, 1.65, 1.15, 1.15, 1.0]
EX2_LIGNES = [("initial", "$0$", ["$0{,}0200$", "$0{,}0250$", "$0$", "$0$", "excès"]),
              ("en cours", "$x$", [r"$0{,}0200 - x$", r"$0{,}0250 - 2x$", "$x$", "$x$", "excès"]),
              ("final", r"$x_{\max}$", ["$0{,}00750$", "$0$", "$0{,}0125$", "$0{,}0125$", "excès"])]


def ex2_corrige(qn):
    if qn == 6:
        return tableau_av(EX2_ESPECES, 2, EX2_LARG, EX2_LIGNES, orange={(2, 1)}, police=PETIT)
    t = debut()
    if qn == 1:
        k = 120
        barres(t, [(r"CaCO$_3$", EX2_N1, NAVY, rf"${fixe(EX2_N1, 4)}$ mol"),
                   (r"H$^+$", EX2_N2, ORANGE, rf"${fixe(EX2_N2, 4)}$ mol")], k)
        legende(t, -0.3, -0.75, [("otInk", r"calcaire : $n = \dfrac{m}{M} = \dfrac{2{,}00}{100} = 0{,}0200$ mol"),
                                 ("otInk", r"acide : $n = C \times V = 0{,}500 \times 0{,}0500$"),
                                 ("otInk", r"$\phantom{acide : n} = 0{,}0250$ mol")])
    elif qn == 2:
        g = Graphe(t, 300, 120, F(23, 1000), F(28, 1000), [F(k, 200) for k in range(1, 5)], [F(k, 100) for k in range(1, 3)],
                   r"$x$ (mol)", r"$n$ (mol)", dx=3, dy=2)
        xm = EX2_XMAX
        g.droite(0, EX2_N1, xm, EX2_N1 - xm, NAVY)
        g.droite(0, EX2_N2, xm, EX2_N2 - 2 * xm, ORANGE)
        g.droite(xm, EX2_N1 - xm, EX2_N1, 0, NAVY, pointille=True)
        g.verticale(xm, 0, EX2_N1 - xm)
        g.pnt(xm, 0)
        etiq(t, float(xm) * g.kx + 0.1, float(EX2_N1 - xm) * g.ky + 0.15, r"$x_{\max} = 0{,}0125$ mol", ancre="south west", coul=ORANGE_TXT, police=PETIT)
        y = -0.75
        trait(t, -0.3, y, NAVY, r"CaCO$_3$ : $0{,}0200 - x$")
        trait(t, 3.5, y, ORANGE, r"H$^+$ : $0{,}0250 - 2x$")
        trait(t, -0.3, y - 0.55, NAVY, r"impossible : les ions H$^+$ sont épuisés", pointille=True)
    elif qn == 3:
        k = 0.9
        barres(t, [("avant", EX2_MASSE, NAVY, r"$2{,}00$ g"),
                   ("après", EX2_M_RESTE, NAVY, r"$0{,}750$ g")], k, larg=1.0)
        legende(t, -0.3, -0.75, [("otInk", r"il reste $0{,}0200 - 0{,}0125 = 0{,}00750$ mol"),
                                 (VERT, r"$m = 0{,}00750 \times 100 = 0{,}750$ g")])
    elif qn == 4:
        # seringue à gaz graduée de 0 à 400 mL ; piston à 300 mL
        k = float(EX2_SERINGUE_CM_PAR_ML)
        L = 400 * k
        t.append(rf"\draw[otInk, line width=0.9pt] (0,-0.32) -- ({f2(L + 0.3)},-0.32);")
        t.append(rf"\draw[otInk, line width=0.9pt] (0,0.32) -- ({f2(L + 0.3)},0.32);")
        t.append(r"\draw[otInk, line width=0.9pt] (0,-0.32) -- (0,-0.1) -- (-0.45,-0.1);")
        t.append(r"\draw[otInk, line width=0.9pt] (0,0.32) -- (0,0.1) -- (-0.45,0.1);")
        xp = float(EX2_V_CO2) * 1000 * k
        t.append(rf"\fill[otGreen!18] (0,-0.3) rectangle ({f2(xp)},0.3);")
        t.append(rf"\fill[otInk!55] ({f2(xp)},-0.3) rectangle ({f2(xp + 0.14)},0.3);")
        t.append(rf"\draw[otInk!55, line width=2.2pt] ({f2(xp + 0.14)},0) -- ({f2(L + 0.9)},0);")
        for v in range(0, 401, 50):
            x = v * k
            lg = 0.16 if v % 100 == 0 else 0.09
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x)},0.32) -- ({f2(x)},{f2(0.32 + lg)});")
            if v % 100 == 0:
                etiq(t, x, 0.52, f"${v}$", ancre="south", coul=GRIS, police=PETIT)
        etiq(t, L + 0.35, 0.62, "mL", ancre="west", coul=GRIS, police=PETIT)
        etiq(t, xp / 2, 0, r"CO$_2$", coul=VERT)
        legende(t, -0.45, -0.65, [(VERT, r"$V = n \times V_m = 0{,}0125 \times 24{,}0 = 0{,}300$ L"),
                                  ("otInk", r"soit $300$ mL de dioxyde de carbone")])
    else:
        k = 0.035
        barres(t, [("versé", EX2_V * 1000, ORANGE, r"$50{,}0$ mL"),
                   ("nécessaire", EX2_V_ACIDE * 1000, VERT, r"$80{,}0$ mL")], k, pas=2.2, larg=1.0)
        legende(t, -0.3, -0.75, [("otInk", r"$n(\mathrm{H^+}) = 2 \times 0{,}0200 = 0{,}0400$ mol"),
                                 (VERT, r"$V = \dfrac{0{,}0400}{0{,}500} = 0{,}0800$ L $= 80{,}0$ mL")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : titrage du diiode par le thiosulfate
# ---------------------------------------------------------------------------
def ex3_enonce():
    t = debut()
    burette(t, 0, 1.55, 5.4, 5.1, "solThio")
    becher(t, 0, 0.8, 1.35, float(EX3_V0 * 1000 * EX3_BECHER_CM_PAR_ML), "solDiiode")
    t.append(r"\fill[otInk!75, rounded corners=1.5pt] (-0.24,0.06) rectangle (0.24,0.16);")
    agitateur(t, 0)
    rap = "otMuted, line width=0.55pt"
    t.append(rf"\draw[{rap}] (0.22,4.2) -- (0.95,4.2);")
    etiq(t, 1.0, 4.2, r"thiosulfate de sodium\\$C_1 = 0{,}100$ mol/L", ancre="west", extra=", align=left")
    t.append(rf"\draw[{rap}] (0.88,0.3) -- (1.35,0.3);")
    etiq(t, 1.4, 0.3, r"$V_0 = 10{,}0$ mL de solution\\de diiode (brune)", ancre="west", extra=", align=left")
    legende(t, -1.2, -0.95, [("otInk", r"$\mathrm{I_2(aq) + 2\,S_2O_3^{2-}(aq)}$"),
                             ("otInk", r"$\quad \longrightarrow \mathrm{2\,I^-(aq) + S_4O_6^{2-}(aq)}$")])
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        k = float(EX3_BECHER_CM_PAR_ML)
        for x, coul, v, l1, l2 in ((0, "solDiiode", EX3_V0, "avant le titrage", "solution brune"),
                                   (3.6, "solIncolore", EX3_V0 + EX3_VE, "à l’équivalence", "solution incolore")):
            becher(t, x, 0.8, 1.35, float(v * 1000) * k, coul)
            etiq(t, x, -0.12, l1, ancre="north")
            etiq(t, x, -0.6, l2, ancre="north", coul=GRIS, police=PETIT)
        fleche(t, 1.15, 0.6, 2.45, 0.6)
        legende(t, -0.9, -1.15, [("otInk", r"le diiode, seule espèce colorée, a disparu :"),
                                 (VERT, r"on lit alors $V_E = 12{,}0$ mL")])
    elif qn == 2:
        g = Graphe(t, 0.34, 1600, 17, F(22, 10000), [2, 4, 6, 8, 10, 12, 14, 16], [],
                   r"$V$ (mL)", r"$n$ (mol)", dx=0, dy=4)
        n0 = EX3_N_I2
        ve = EX3_VE * 1000
        g.droite(0, n0, ve, 0, "cDiiode")
        g.droite(ve, 0, 16, (16 - ve) / 1000 * EX3_C1, NAVY)
        g.pnt(ve, 0)
        g.verticale(ve, F(1, 10000), F(5, 10000))
        etiq(t, float(ve) * g.kx, 5e-4 * g.ky + 0.03, r"$V_E$", ancre="south", coul=ORANGE_TXT, police=PETIT)
        t.append(rf"\draw[otInk, line width=0.7pt] (0,{f2(float(n0) * g.ky)}) -- (-0.08,{f2(float(n0) * g.ky)});")
        etiq(t, -0.12, float(n0) * g.ky, r"$6{,}00 \times 10^{-4}$", ancre="east", coul="cDiiode", police=PETIT)
        y = -0.75
        trait(t, -1.0, y, "cDiiode", r"diiode restant : $n_0(\mathrm{I_2}) - \dfrac{C_1 \times V}{2}$")
        trait(t, -1.0, y - 0.85, NAVY, r"thiosulfate en excès, après $V_E$")
        legende(t, -1.0, y - 1.2, [(VERT, r"à l’équivalence : $n_0(\mathrm{I_2}) = \dfrac{C_1 \times V_E}{2}$")])
    elif qn == 3:
        # zoom sur la burette autour de 12,0 mL : graduations tous les 0,1 mL
        k = float(EX3_BURETTE_CM_PAR_ML)

        def yv(v):
            return (13.5 - v) * k
        haut = yv(10.5)
        y12 = yv(12)
        t.append(rf"\fill[solThio] (0,0) -- (0,{f2(y12 + 0.1)}) .. controls (0.25,{f2(y12 - 0.0333)}) and (0.65,{f2(y12 - 0.0333)}) .. (0.9,{f2(y12 + 0.1)}) -- (0.9,0) -- cycle;")
        t.append(rf"\draw[otNavy!60, line width=0.7pt] (0,{f2(y12 + 0.1)}) .. controls (0.25,{f2(y12 - 0.0333)}) and (0.65,{f2(y12 - 0.0333)}) .. (0.9,{f2(y12 + 0.1)});")
        t.append(rf"\draw[otInk, line width=0.9pt] (0,0) -- (0,{f2(haut)});")
        t.append(rf"\draw[otInk, line width=0.9pt] (0.9,0) -- (0.9,{f2(haut)});")
        for d in range(106, 135):
            v = d / 10
            lg = 0.42 if d % 10 == 0 else (0.26 if d % 5 == 0 else 0.14)
            t.append(rf"\draw[otInk, line width={0.7 if d % 10 == 0 else 0.45}pt] (0,{f2(yv(v))}) -- ({f2(lg)},{f2(yv(v))});")
            if d % 10 == 0:
                etiq(t, -0.1, yv(v), f"${d // 10}$", ancre="east", coul=GRIS, police=PETIT)
        t.append(rf"\draw[{ORANGE}, line width=1.1pt] (0.95,{f2(y12)}) -- (1.3,{f2(y12)});")
        etiq(t, 1.35, y12, r"$V_E = 12{,}0$ mL", ancre="west", coul=ORANGE_TXT)
        etiq(t, 1.35, y12 - 0.45, r"bas du ménisque", ancre="west", coul=GRIS, police=PETIT)
        legende(t, -0.5, -0.3, [("otInk", r"$n_E(\mathrm{S_2O_3^{2-}}) = 0{,}100 \times 0{,}0120 = 1{,}20 \times 10^{-3}$ mol"),
                                ("otInk", r"$n_0(\mathrm{I_2}) = 6{,}00 \times 10^{-4}$ mol"),
                                (VERT, r"$C_0 = \dfrac{6{,}00 \times 10^{-4}}{0{,}0100} = 6{,}00 \times 10^{-2}$ mol/L")])
    else:
        t.append(rf"\begin{{scope}}\clip {forme_fiole(0)} -- cycle; \fill[solDiiode] (-1,0) rectangle (1,2.85); \end{{scope}}")
        t.append(rf"\draw[otInk, line width=0.9pt, line join=round] {forme_fiole(0)};")
        t.append(r"\draw[otInk, line width=0.8pt] (-0.26,2.85) -- (0.26,2.85);")
        t.append(r"\fill[otInk!70, rounded corners=1pt] (-0.18,3.3) rectangle (0.18,3.56);")
        rap = "otMuted, line width=0.55pt"
        t.append(rf"\draw[{rap}] (0.75,1.1) -- (1.3,1.1);")
        etiq(t, 1.35, 1.1, r"$1$ L de solution contient\\$6{,}00 \times 10^{-2}$ mol de $\mathrm{I_2}$,\\soit $15{,}2$ g", ancre="west", extra=", align=left")
        legende(t, -0.9, -0.3, [(VERT, r"$C_m = C_0 \times M = 6{,}00 \times 10^{-2} \times 253{,}8 \approx 15{,}2$ g/L"),
                                ("otInk", r"étiquette : $15$ g/L, conforme")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 (type bac) : synthèse de l'aspirine
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = debut()
    r, cy = 0.62, 0.95
    # ballon : mélange liquide dans la partie basse
    t.append(rf"\begin{{scope}}\clip (0,{cy}) circle ({r}); \fill[otOrange!22] (-0.7,0.2) rectangle (0.7,1.0); \end{{scope}}")
    t.append(rf"\draw[otInk, line width=0.9pt] (-0.12,{f2(cy + 0.608)}) arc (101.17:438.83:{r});")
    t.append(rf"\draw[otInk, line width=0.9pt] (-0.12,{f2(cy + 0.608)}) -- (-0.12,2.0);")
    t.append(rf"\draw[otInk, line width=0.9pt] (0.12,{f2(cy + 0.608)}) -- (0.12,2.0);")
    # chauffe-ballon qui épouse le bas du ballon
    t.append(r"\draw[otMuted, line width=0.8pt, fill=otRule!70, line join=round] (-1.05,-0.15) -- (1.05,-0.15) -- (1.05,0.75) -- (0.651,0.75) arc (-17.1:-162.9:0.68) -- (-1.05,0.75) -- cycle;")
    # réfrigérant à eau (double paroi) au-dessus du col
    t.append(r"\draw[otInk, line width=0.9pt, fill=otNavy!8] (-0.32,2.0) rectangle (0.32,4.4);")
    t.append(r"\draw[otInk, line width=0.9pt, fill=white] (-0.12,2.0) rectangle (0.12,4.6);")
    t.append(rf"\draw[{NAVY}, line width=1.1pt, -{{Stealth[length=2.2mm]}}] (1.0,2.25) -- (0.36,2.25);")
    t.append(rf"\draw[{NAVY}, line width=1.1pt, -{{Stealth[length=2.2mm]}}] (0.36,4.15) -- (1.0,4.15);")
    etiq(t, 1.05, 2.25, "entrée d’eau", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 1.05, 4.15, "sortie d’eau", ancre="west", coul=GRIS, police=PETIT)
    t.append(r"\draw[otMuted, line width=0.55pt] (0.36,3.2) -- (0.95,3.2);")
    etiq(t, 1.0, 3.2, "réfrigérant", ancre="west", coul=GRIS, police=PETIT)
    rap = "otMuted, line width=0.55pt"
    t.append(rf"\draw[{rap}] (0.3,0.8) -- (1.35,1.15);")
    etiq(t, 1.4, 1.2, r"$6{,}90$ g d’acide salicylique\\+ $8{,}50$ mL d’anhydride acétique", ancre="west", extra=", align=left")
    etiq(t, 1.15, 0.3, "chauffe-ballon", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


EX4_ESPECES = [r"$\mathrm{C_7H_6O_3}$", r"$\mathrm{C_4H_6O_3}$", r"$\mathrm{C_9H_8O_4}$", r"$\mathrm{C_2H_4O_2}$"]
EX4_LARG = [1.55, 0.95, 1.7, 1.7, 1.5, 1.5]
EX4_LIGNES = [("initial", "$0$", ["$0{,}0500$", "$0{,}0900$", "$0$", "$0$"]),
              ("en cours", "$x$", [r"$0{,}0500 - x$", r"$0{,}0900 - x$", "$x$", "$x$"]),
              ("final", r"$x_{\max}$", ["$0$", "$0{,}0400$", "$0{,}0500$", "$0{,}0500$"])]


def ex4_corrige(qn):
    if qn == 3:
        return tableau_av(EX4_ESPECES, 2, EX4_LARG, EX4_LIGNES, orange={(2, 0)})
    t = debut()
    if qn == 1:
        # balance : verre de montre et poudre blanche sur le plateau
        t.append(r"\draw[otInk, line width=0.9pt, fill=otRule!60, rounded corners=3pt] (-1.5,0) rectangle (1.5,0.62);")
        t.append(r"\draw[otInk, line width=0.9pt, fill=white] (-1.05,0.62) -- (1.05,0.62) -- (0.95,0.74) -- (-0.95,0.74) -- cycle;")
        t.append(r"\fill[otRule!45] (-0.5,0.86) .. controls (-0.25,1.25) and (0.25,1.25) .. (0.5,0.86) -- cycle;")
        t.append(r"\draw[otInk!60, line width=0.6pt] (-0.5,0.86) .. controls (-0.25,1.25) and (0.25,1.25) .. (0.5,0.86);")
        t.append(r"\draw[otInk, line width=0.9pt] (-0.8,0.98) .. controls (-0.4,0.72) and (0.4,0.72) .. (0.8,0.98);")
        t.append(r"\node[draw=otInk!60, line width=0.7pt, rounded corners=2pt, fill=otNavy!6, text=otInk, font=\otMedium\fontsize{10.5}{12}\selectfont, inner xsep=6pt, inner ysep=2.5pt] at (0,0.3) {6,90 g};")
        legende(t, -1.5, -0.3, [("otInk", r"$M(\mathrm{C_7H_6O_3}) = 138$ g/mol"),
                                (VERT, r"$n = \dfrac{6{,}90}{138} = 0{,}0500$ mol")])
    elif qn == 2:
        # éprouvette graduée de 10 mL : graduations tous les 0,5 mL, liquide à 8,50 mL
        k = float(EX4_EPROUVETTE_CM_PAR_ML)
        yl = 0.2 + float(EX4_V_ANH) * k
        t.append(rf"\fill[otOrange!22] (0,0.2) -- (0,{f2(yl + 0.06)}) .. controls (0.15,{f2(yl - 0.02)}) and (0.45,{f2(yl - 0.02)}) .. (0.6,{f2(yl + 0.06)}) -- (0.6,0.2) -- cycle;")
        t.append(r"\draw[otInk, line width=0.9pt] (0,3.6) -- (0,0.2) -- (0.6,0.2) -- (0.6,3.6);")
        t.append(r"\draw[otInk, line width=0.9pt, fill=otRule!50] (-0.3,0) rectangle (0.9,0.2);")
        for d in range(1, 21):
            v = d / 2
            y = 0.2 + v * k
            lg = 0.2 if d % 2 == 0 else 0.1
            t.append(rf"\draw[otInk, line width=0.5pt] (0.6,{f2(y)}) -- ({f2(0.6 - lg)},{f2(y)});")
            if d % 4 == 0:
                etiq(t, 0.68, y, f"${d // 2}$", ancre="west", coul=GRIS, police=PETIT)
        etiq(t, 0.3, 3.68, "mL", ancre="south", coul=GRIS, police=PETIT)
        legende(t, 1.6, 2.9, [("otInk", r"$m = \rho \times V = 1{,}08 \times 8{,}50$"),
                              ("otInk", r"$\phantom{m} = 9{,}18$ g"),
                              (VERT, r"$n = \dfrac{9{,}18}{102} = 0{,}0900$ mol")])
    elif qn == 4:
        boite = "draw=otNavy, line width=0.9pt, rounded corners=4pt, fill=otSky, inner xsep=8pt, inner ysep=6pt, align=center"
        t.append(rf"\node[{boite}, text=otInk, font={TXT}] at (0,2.2) {{aspirine formée\\$x_{{\max}} = 0{{,}}0500$ mol}};")
        t.append(rf"\node[{boite}, text=otInk, font={TXT}] at (0,0) {{masse maximale\\$m_{{\max}} = 9{{,}}00$ g}};")
        fleche(t, 0, 1.6, 0, 0.6, coul=VERT, epais=1.3)
        etiq(t, 0.18, 1.1, r"$\times\, M(\mathrm{C_9H_8O_4}) = 180$ g/mol", ancre="west", coul=VERT, police=PETIT)
        legende(t, -2.2, -0.8, [(VERT, r"$m_{\max} = x_{\max} \times M = 0{,}0500 \times 180 = 9{,}00$ g")])
    else:
        k = 60
        barres(t, [(r"$x_{\max}$", EX4_XMAX, VERT, r"$0{,}0500$ mol"),
                   (r"$x_f$", EX4_XF, NAVY, r"$0{,}0350$ mol")], k, pas=2.0, larg=1.1)
        legende(t, -0.3, -0.75, [("otInk", r"$x_f = \dfrac{6{,}30}{180} = 0{,}0350$ mol"),
                                 (VERT, r"$\eta = \dfrac{x_f}{x_{\max}} = \dfrac{0{,}0350}{0{,}0500} = 0{,}700$, soit $70{,}0$ \%")])
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Tableau d’avancement};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Réactif limitant", "Volume de gaz", "Titrage et équivalence", "Type bac : l’aspirine"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.95,0.85) -- (8.45,0.85);")
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.95,0.85) -- (5.95,3.45);")
    t.append(r"\draw[otNavy, line width=1.5pt] (5.95,2.65) -- (7.45,0.85);")
    t.append(r"\draw[otOrange, line width=1.5pt] (5.95,3.15) -- (7.45,1.65);")
    t.append(r"\draw[otGreenDark, line width=1.5pt] (5.95,0.85) -- (7.45,2.65);")
    t.append(r"\draw[otOrange, line width=1pt, dash pattern=on 3pt off 2pt] (7.45,0.85) -- (7.45,1.65);")
    t.append(r"\node[anchor=north east, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{8.5}{10}\selectfont] at (8.45,0.75) {$x$};")
    t.append(r"\node[anchor=south west, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{8.5}{10}\selectfont] at (5.95,3.5) {$n$};")
    return fin(t)


FIGURES = {
    "fer-et-soufre-5-60-g-et-4-00-g-avant-chauffage": ex1_enonce(),
    "quantites-initiales-0-100-mol-de-fer-et-0-125-mol-de-soufre": ex1_corrige(1),
    "tableau-d-avancement-fer-et-soufre-etat-initial-et-en-cours": ex1_corrige(2),
    "quantites-en-fonction-de-l-avancement-le-fer-est-limitant": ex1_corrige(3),
    "tableau-d-avancement-complet-xmax-0-100-mol": ex1_corrige(5),
    "conservation-de-la-masse-9-60-g": ex1_corrige(4),
    "calcaire-dans-l-acide-chlorhydrique": ex2_enonce(),
    "quantites-initiales-calcaire-et-ions-h-plus": ex2_corrige(1),
    "avancement-maximal-0-0125-mol-ions-h-plus-limitants": ex2_corrige(2),
    "tableau-d-avancement-calcaire-et-acide-chlorhydrique": ex2_corrige(6),
    "masse-de-calcaire-restante-0-750-g": ex2_corrige(3),
    "seringue-a-gaz-300-ml-de-dioxyde-de-carbone": ex2_corrige(4),
    "volume-d-acide-necessaire-80-0-ml": ex2_corrige(5),
    "titrage-du-diiode-par-le-thiosulfate": ex3_enonce(),
    "equivalence-la-solution-devient-incolore": ex3_corrige(1),
    "diiode-restant-en-fonction-du-volume-verse": ex3_corrige(2),
    "lecture-de-la-burette-12-0-ml": ex3_corrige(3),
    "concentration-en-masse-15-2-g-par-litre": ex3_corrige(4),
    "synthese-de-l-aspirine-chauffage-a-reflux": ex4_enonce(),
    "masse-d-acide-salicylique-6-90-g": ex4_corrige(1),
    "eprouvette-8-50-ml-d-anhydride-acetique": ex4_corrige(2),
    "tableau-d-avancement-de-la-synthese-de-l-aspirine": ex4_corrige(3),
    "masse-maximale-d-aspirine-9-00-g": ex4_corrige(4),
    "rendement-de-la-synthese-70-pourcent": ex4_corrige(5),
    "carte-exercices-tableau-d-avancement": carte(),
}
