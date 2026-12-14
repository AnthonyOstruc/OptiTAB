# -*- coding: utf-8 -*-
"""Figures de la page « Masse et volume : exercices corrigés (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/masse-et-volume-5e --planche --jobs 2

Les données de la page sont écrites une seule fois, ci-dessous, et relues par
../verifier.py. Les récipients gradués sont dessinés à l'échelle (une hauteur
par millilitre), les barres de masse et de volume aussi, avec leur échelle
écrite ; les pâtons de même masse ont le même volume (boule et baguette).

Couleurs : vert pour les masses, brun pour les volumes, bleu pour l'eau, ambre
pour le jus de pomme, beige pour la farine et la pâte, bois et acier pour les
deux objets de l'exercice 2, framboise pour les lectures.

La page a 3 exercices : ex1_* (la pâte à pain), ex2_* (le cadenas et le pavé de
bois) et ex3_* (synthèse : le jus de pomme du verger).
"""
import math
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
GRIS = "otMuted"
MASSE = "otGreenDark"

PREAMBULE_EXTRA = r"""
\definecolor{cEau}{HTML}{2F80C9}
\definecolor{cJus}{HTML}{D9962B}
\definecolor{cFarine}{HTML}{C9A86A}
\definecolor{cBois}{HTML}{B5835A}
\definecolor{cAcier}{HTML}{5E7089}
\definecolor{cVolume}{HTML}{8D5A2B}
\definecolor{cLecture}{HTML}{C2185B}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_SALADIER_G = 450             # saladier vide, posé sur la balance
EX1_FARINE_G = 500               # farine versée après la tare
EX1_EAU_ML = 325                 # eau mesurée au verre mesureur
EX1_SEL_G, EX1_LEVURE_G = 10, 5
EX1_PATONS = 4                   # pâtons de même masse : deux boules et deux baguettes
EX1_PATE_G = EX1_FARINE_G + EX1_EAU_ML + EX1_SEL_G + EX1_LEVURE_G     # 840 g (1 mL d'eau : 1 g)
EX1_PATON_G = F(EX1_PATE_G, EX1_PATONS)                                # 210 g
EX1_REPERE, EX1_INTERVALLES = 100, 4      # verre mesureur : un nombre tous les 100 mL, 4 intervalles entre deux nombres
EX1_VMAX = 500

EX2_L, EX2_LARG, EX2_H = 5, 4, 3          # pavé de bois (cm)
EX2_PAVE_G, EX2_CADENAS_G = 30, 94        # masses lues sur la balance
EX2_V1, EX2_V2 = 56, 68                   # éprouvette : avant et après le cadenas (mL)
EX2_REPERE, EX2_INTERVALLES = 10, 5       # un nombre tous les 10 mL, 5 intervalles : 2 mL par trait
EX2_ZOOM = (48, 72)                       # partie agrandie de l'éprouvette

EX3_BECHER_G, EX3_AFFICHE_G, EX3_PREMIER_ML = 120, 225, 100
EX3_MESURES = [(200, 210), (300, 315), (500, 525)]      # balance tarée : volume (mL), masse du jus (g)
EX3_CUVE_M3 = F("0.4")
EX3_G_PAR_100ML = 105                     # masse de 100 mL de jus
EX3_CUVE_L = EX3_CUVE_M3 * 1000           # 400 L
EX3_CUVE_KG = EX3_CUVE_L * F(EX3_G_PAR_100ML, 100)      # 420 kg

# Échelles des dessins
EX1_K = F(8, 1000)               # verre mesureur : 0,008 cm par mL
EX1_KZ = F(3, 100)               # partie agrandie du verre : 0,03 cm par mL
EX1_KB = F(6, 1000)              # barres des masses : 0,6 cm pour 100 g
EX2_KE = F(45, 1000)             # éprouvette entière : 0,045 cm par mL
EX2_KZ = F(18, 100)              # partie agrandie : 0,18 cm par mL
EX2_C = F(6, 10)                 # pavé : 0,6 cm par cm ; fuyantes à 45° réduites de moitié
EX2_KV, EX2_KM = F(5, 100), F(25, 1000)   # barres : 1 cm pour 20 cm³, 1 cm pour 40 g
EX3_KX, EX3_KY = F(11, 1000), F(75, 10000)    # graphique : 0,011 cm par mL, 0,0075 cm par g
EX3_X0, EX3_Y0, EX3_VMAX, EX3_MMAX = F(9, 10), F(6, 10), 600, 700
EX3_KB = F(25, 1000)             # barres de la pesée : 1 cm pour 40 g

# pâtons : une boule de rayon R a le même volume qu'une baguette de rayon A et de longueur totale L, à bouts
# hémisphériques : 4/3·π·R³ = π·A²·(L − 2A) + 4/3·π·A³
PATON_R, PATON_A = F(45, 100), F(22, 100)
PATON_L = (F(4, 3) * PATON_R ** 3 + F(2, 3) * PATON_A ** 3) / PATON_A ** 2


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    return f"{float(x):.{d}f}".replace(".", "{,}")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FONDS = [0]


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, fond=False, nom=None):
    """fond=True : l'étiquette est posée sur une pastille blanche, qui ne cache que le quadrillage."""
    if fond:
        FONDS[0] += 1
        n = f"fond{FONDS[0]}"
        t.append(rf"\node[anchor={ancre}, font={police}, inner sep=2.2pt, opacity=0] ({n}) at ({f2(x)},{f2(y)}) {{{texte}}};")
        t.append(rf"\fill[white] ({n}.south west) rectangle ({n}.north east);")
    n = f" ({nom})" if nom else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt]{n} at ({f2(x)},{f2(y)}) {{{texte}}};")


def balance(t, x, affiche, y=0.0, larg=2.2):
    """Balance de cuisine posée en y ; l'écran affiche « affiche » ; renvoie la hauteur du plateau."""
    t.append(rf"\draw[otInk!60, line width=0.8pt, fill=otInk!8, rounded corners=3pt] ({f2(x - larg / 2)},{f2(y)}) rectangle ({f2(x + larg / 2)},{f2(y + 0.42)});")
    t.append(rf"\draw[otInk!55, line width=0.6pt, fill=white] ({f2(x - 0.62)},{f2(y + 0.07)}) rectangle ({f2(x + 0.62)},{f2(y + 0.35)});")
    etiq(t, x, y + 0.21, affiche, police=AFF)
    t.append(rf"\draw[otInk!60, line width=0.8pt, fill=otInk!22] ({f2(x - larg / 2 + 0.15)},{f2(y + 0.42)}) rectangle ({f2(x + larg / 2 - 0.15)},{f2(y + 0.5)});")
    return y + 0.5


def saladier(t, x, ybas, farine=False, a=0.85, b=0.6):
    bol = rf"({f2(x - a)},{f2(ybas + b)}) arc[start angle=180, end angle=360, x radius={a}, y radius={b}] -- cycle"
    t.append(rf"\fill[otInk!5] {bol};")
    if farine:
        t.append(r"\begin{scope}")
        t.append(rf"\clip {bol};")
        t.append(rf"\fill[cFarine!45] ({f2(x - a)},{f2(ybas)}) rectangle ({f2(x + a)},{f2(ybas + 0.38)});")
        t.append(r"\end{scope}")
    t.append(rf"\draw[otInk!60, line width=0.9pt] {bol};")


def becher(t, x, ybas, niveau=None, coul="cJus", larg=1.0, haut=1.1):
    """Bécher posé en ybas ; niveau : hauteur du liquide au-dessus du fond (cm)."""
    x1, x2 = x - larg / 2, x + larg / 2
    if niveau:
        t.append(rf"\fill[{coul}!40] ({f2(x1)},{f2(ybas)}) rectangle ({f2(x2)},{f2(ybas + niveau)});")
    t.append(rf"\draw[otInk!60, line width=0.9pt] ({f2(x1 - 0.08)},{f2(ybas + haut + 0.06)}) -- ({f2(x1)},{f2(ybas + haut)}) -- ({f2(x1)},{f2(ybas)}) -- "
             rf"({f2(x2)},{f2(ybas)}) -- ({f2(x2)},{f2(ybas + haut)});")


def menisque(t, x1, x2, y, coul, epais="0.9pt"):
    """Surface de l'eau creusée près des parois : le bas du ménisque est à la hauteur y."""
    c = min(0.22, (x2 - x1) / 4)
    t.append(rf"\draw[{coul}, line width={epais}] ({f2(x1)},{f2(y + 0.06)}) .. controls ({f2(x1 + 0.04)},{f2(y + 0.01)}) .. ({f2(x1 + c)},{f2(y)}) -- "
             rf"({f2(x2 - c)},{f2(y)}) .. controls ({f2(x2 - 0.04)},{f2(y + 0.01)}) .. ({f2(x2)},{f2(y + 0.06)});")


def eau_sous(t, x1, x2, ybas, y, coul):
    c = min(0.22, (x2 - x1) / 4)
    t.append(rf"\fill[{coul}] ({f2(x1)},{f2(ybas)}) -- ({f2(x1)},{f2(y + 0.06)}) .. controls ({f2(x1 + 0.04)},{f2(y + 0.01)}) .. ({f2(x1 + c)},{f2(y)}) -- "
             rf"({f2(x2 - c)},{f2(y)}) .. controls ({f2(x2 - 0.04)},{f2(y + 0.01)}) .. ({f2(x2)},{f2(y + 0.06)}) -- ({f2(x2)},{f2(ybas)}) -- cycle;")


def oeil(t, x, y, vers="east"):
    """Œil de profil qui regarde vers la droite (east) ou la gauche (west)."""
    s = 1 if vers == "east" else -1
    t.append(rf"\draw[otInk, line width=0.8pt, fill=white] ({f2(x - s * 0.18)},{f2(y)}) .. controls ({f2(x - s * 0.05)},{f2(y + 0.13)}) .. ({f2(x + s * 0.12)},{f2(y)}) "
             rf".. controls ({f2(x - s * 0.05)},{f2(y - 0.13)}) .. ({f2(x - s * 0.18)},{f2(y)}) -- cycle;")
    t.append(rf"\fill[otInk] ({f2(x + s * 0.03)},{f2(y)}) circle (0.045);")


def barre(t, x, y, long_, coul, haut=0.36, fill="!45"):
    remp = coul.split("!")[0] + fill                 # le remplissage éclaircit la couleur de base
    t.append(rf"\draw[{coul}, line width=0.8pt, fill={remp}] ({f2(x)},{f2(y - haut / 2)}) rectangle ({f2(x + long_)},{f2(y + haut / 2)});")


# ---------------------------------------------------------------------------
# Exercice 1 : la pâte à pain
# ---------------------------------------------------------------------------
VERRE = (6.15, 0.0, 7.45)        # verre mesureur : bord gauche, fond, bord droit (le fond correspond à 0 mL)


def verre_mesureur(t, niveau=None, labels=True):
    x1, y0, x2 = VERRE
    k = float(EX1_K)
    haut = k * EX1_VMAX + 0.35
    if niveau is not None:
        eau_sous(t, x1, x2, y0, y0 + k * niveau, "cEau!22")
        menisque(t, x1, x2, y0 + k * niveau, "cEau")
    t.append(rf"\draw[otInk!60, line width=1pt] ({f2(x1)},{f2(y0 + haut)}) -- ({f2(x1)},{f2(y0)}) -- ({f2(x2)},{f2(y0)}) -- ({f2(x2)},{f2(y0 + haut)});")
    t.append(rf"\draw[otInk!60, line width=1pt] ({f2(x2)},{f2(y0 + haut - 0.5)}) .. controls ({f2(x2 + 0.55)},{f2(y0 + haut - 0.5)}) and "
             rf"({f2(x2 + 0.55)},{f2(y0 + haut - 1.9)}) .. ({f2(x2)},{f2(y0 + haut - 1.9)});")
    pas = EX1_REPERE // EX1_INTERVALLES
    for v in range(EX1_REPERE, EX1_VMAX + 1, pas):
        lg = 0.32 if v % EX1_REPERE == 0 else 0.16
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x1)},{f2(y0 + k * v)}) -- ({f2(x1 + lg)},{f2(y0 + k * v)});")
        if labels and v % EX1_REPERE == 0:
            etiq(t, x1 - 0.08, y0 + k * v, f"${v}$", ancre="east", coul=GRIS, police=PETIT)
    if labels:
        etiq(t, x1 - 0.08, y0 + k * EX1_VMAX + 0.35, r"mL", ancre="east", coul=GRIS, police=PETIT)


def ex1_enonce():
    t = debut()
    y = balance(t, 1.2, rf"${EX1_SALADIER_G}$ g")
    saladier(t, 1.2, y)
    etiq(t, 1.2, -0.12, r"saladier vide", ancre="north", coul=GRIS, police=PETIT)
    y = balance(t, 3.85, rf"${EX1_FARINE_G}$ g")
    saladier(t, 3.85, y, farine=True)
    etiq(t, 3.85, -0.12, r"après TARE,", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 3.85, -0.45, r"avec la farine", ancre="north", coul=GRIS, police=PETIT)
    verre_mesureur(t, EX1_EAU_ML)
    etiq(t, (VERRE[0] + VERRE[2]) / 2, -0.12, r"verre mesureur", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_q1():
    t = debut()
    k, x0 = float(EX1_KB), 1.6
    xs = x0 + k * EX1_SALADIER_G
    xf = xs + k * EX1_FARINE_G
    barre(t, x0, 2.2, k * EX1_SALADIER_G, "otInk!55", fill="!18")
    barre(t, xs, 2.2, k * EX1_FARINE_G, MASSE)
    etiq(t, x0 - 0.12, 2.2, r"sans TARE", ancre="east", police=TXT)
    etiq(t, (x0 + xs) / 2, 2.45, rf"saladier : ${EX1_SALADIER_G}$ g", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, (xs + xf) / 2, 2.45, rf"farine : ${EX1_FARINE_G}$ g", ancre="south", coul=MASSE, police=PETIT)
    t.append(rf"\draw[{MASSE}, line width=0.9pt] ({f2(x0)},1.88) -- ({f2(x0)},1.78) -- ({f2(xf)},1.78) -- ({f2(xf)},1.88);")
    etiq(t, (x0 + xf) / 2, 1.7, rf"${EX1_SALADIER_G} + {EX1_FARINE_G} = {EX1_SALADIER_G + EX1_FARINE_G}$ g affichés", ancre="north", coul=MASSE, police=TXT)
    barre(t, xs, 0.6, k * EX1_FARINE_G, MASSE)
    etiq(t, x0 - 0.12, 0.6, r"avec TARE", ancre="east", police=TXT)
    t.append(rf"\draw[otInk!40, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x0)},0.42) rectangle ({f2(xs)},0.78);")
    etiq(t, (x0 + xs) / 2, 0.6, r"remis à $0$", coul=GRIS, police=PETIT)
    etiq(t, (xs + xf) / 2, 0.85, rf"${EX1_FARINE_G}$ g affichés", ancre="south", coul=MASSE, police=PETIT)
    etiq(t, x0, 0.05, r"échelle : $0{,}6$ cm pour $100$ g", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_q2():
    t = debut()
    kz, x1, x2, y0 = float(EX1_KZ), 1.4, 3.6, 0.3
    v0 = EX1_EAU_ML - EX1_EAU_ML % EX1_REPERE - 10           # bas de la partie agrandie : 290 mL
    v1 = v0 + EX1_REPERE + 20                                # haut : 410 mL
    yv = lambda v: y0 + kz * (v - v0)                        # noqa: E731
    ye = yv(EX1_EAU_ML)
    t.append(rf"\draw[cLecture, line width=0.8pt, dash pattern=on 3pt off 2pt] (0.55,{f2(ye)}) -- ({f2(x2)},{f2(ye)});")
    eau_sous(t, x1, x2, y0, ye, "cEau!22")
    menisque(t, x1, x2, ye, "cEau")
    t.append(rf"\draw[otInk!60, line width=1pt] ({f2(x1)},{f2(y0)}) -- ({f2(x1)},{f2(yv(v1))}) ({f2(x2)},{f2(y0)}) -- ({f2(x2)},{f2(yv(v1))});")
    pas = EX1_REPERE // EX1_INTERVALLES
    base = EX1_EAU_ML - EX1_EAU_ML % EX1_REPERE
    for v in range(base, base + EX1_REPERE + 1, pas):
        lg = 0.5 if v % EX1_REPERE == 0 else 0.25
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x1)},{f2(yv(v))}) -- ({f2(x1 + lg)},{f2(yv(v))});")
        if v % EX1_REPERE == 0:
            etiq(t, x1 - 0.1, yv(v), f"${v}$", ancre="east", coul=GRIS, police=PETIT)
    # les quatre intervalles entre deux nombres
    xa = x2 + 0.3
    for i in range(EX1_INTERVALLES):
        a, b = yv(base + i * pas), yv(base + (i + 1) * pas)
        t.append(rf"\draw[cLecture, line width=0.8pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(xa)},{f2(a + 0.03)}) -- ({f2(xa)},{f2(b - 0.03)});")
        etiq(t, xa + 0.12, (a + b) / 2, rf"${pas}$ mL", ancre="west", coul="cLecture", police=PETIT)
    etiq(t, xa + 1.15, yv(base + EX1_REPERE / 2), rf"${EX1_REPERE} \div {EX1_INTERVALLES} = {pas}$ mL", ancre="west", coul="cLecture", police=TXT)
    etiq(t, xa + 1.15, yv(base + EX1_REPERE / 2) - 0.45, r"par intervalle", ancre="west", coul="cLecture", police=TXT)
    # l'œil à la hauteur du bas du ménisque
    oeil(t, 0.35, ye)
    etiq(t, (x1 + x2) / 2, ye - 0.12, rf"${EX1_EAU_ML}$ mL", ancre="north", coul="cLecture", police=AFF)
    etiq(t, 0.1, y0 - 0.15, r"l’œil à la hauteur du bas du ménisque", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


def tableau_conv(t, x0, y0, unites, chiffres, virgules, resultats, coul, l=0.95, h=0.5):
    """Tableau de conversion : une colonne par unité, une ligne de chiffres par écriture (virgule après la colonne donnée)."""
    n = len(unites)
    t.append(rf"\draw[otInk!50, line width=0.6pt, fill=otInk!6] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + n * l)},{f2(y0 + h)});")
    for i, u in enumerate(unites):
        etiq(t, x0 + (i + 0.5) * l, y0 + h / 2, u, police=AFF)
    for j, (v, res) in enumerate(zip(virgules, resultats)):
        yb = y0 - (j + 1) * h
        t.append(rf"\draw[otInk!50, line width=0.6pt] ({f2(x0)},{f2(yb)}) rectangle ({f2(x0 + n * l)},{f2(yb + h)});")
        for i, c in enumerate(chiffres):
            etiq(t, x0 + (i + 0.5) * l, yb + h / 2, f"${c}$", police=TXT)
        t.append(rf"\fill[{coul}] ({f2(x0 + (v + 1) * l)},{f2(yb + 0.1)}) circle (0.06);")
        etiq(t, x0 + n * l + 0.15, yb + h / 2, res, ancre="west", coul=coul, police=TXT)
    for i in range(1, n):
        t.append(rf"\draw[otInk!50, line width=0.6pt] ({f2(x0 + i * l)},{f2(y0 - len(virgules) * h)}) -- ({f2(x0 + i * l)},{f2(y0 + h)});")


def ex1_q3():
    t = debut()
    etiq(t, 0.2, 4.15, r"masse de la farine", ancre="west", coul=MASSE, police=AFF)
    tableau_conv(t, 0.3, 3.2, ["kg", "hg", "dag", "g"], ["0", "5", "0", "0"], [0], [rf"$= 0{{,}}5$ kg"], MASSE)
    etiq(t, 0.2, 2.05, r"volume de l’eau", ancre="west", coul="cVolume", police=AFF)
    tableau_conv(t, 0.3, 1.1, ["L", "dL", "cL", "mL"], ["0", "3", "2", "5"], [0, 2], [r"$= 0{,}325$ L", r"$= 32{,}5$ cL"], "cVolume")
    etiq(t, 0.2, -0.25, r"$1$ mL d’eau a une masse d’environ $1$ g :", ancre="north west", coul=MASSE, police=PETIT)
    etiq(t, 0.2, -0.6, rf"${EX1_EAU_ML}$ mL d’eau ont une masse de ${EX1_EAU_ML}$ g", ancre="north west", coul=MASSE, police=PETIT)
    return fin(t)


def paton(t, x, y, forme):
    if forme == "boule":
        t.append(rf"\draw[cFarine!80!black, line width=0.8pt, fill=cFarine!35] ({f2(x)},{f2(y)}) circle ({f2(PATON_R)});")
    else:
        L, a = float(PATON_L), float(PATON_A)
        t.append(rf"\draw[cFarine!80!black, line width=0.8pt, fill=cFarine!35, rounded corners={f2(a)}cm] ({f2(x - L / 2)},{f2(y - a)}) rectangle ({f2(x + L / 2)},{f2(y + a)});")


def ex1_q4():
    t = debut()
    k, x0, y = float(EX1_KB), 0.9, 3.2
    parts = [("farine", EX1_FARINE_G, "cFarine"), ("eau", EX1_EAU_ML, "cEau"), ("sel et levure", EX1_SEL_G + EX1_LEVURE_G, "otInk!70")]
    x = x0
    for nom, g, coul in parts:
        barre(t, x, y, k * g, coul, fill="!40")
        if g > 100:
            etiq(t, x + k * g / 2, y + 0.25, rf"{nom} : ${g}$ g", ancre="south", coul=MASSE, police=PETIT)
        x += k * g
    xs = x - k * (EX1_SEL_G + EX1_LEVURE_G) / 2
    t.append(rf"\draw[otInk!60, line width=0.6pt] ({f2(xs)},{f2(y + 0.2)}) -- ({f2(xs)},{f2(y + 0.75)});")
    etiq(t, xs + 0.05, y + 0.75, rf"sel et levure : ${EX1_SEL_G} + {EX1_LEVURE_G}$ g", ancre="south east", coul=MASSE, police=PETIT)
    t.append(rf"\draw[{MASSE}, line width=0.9pt] ({f2(x0)},{f2(y - 0.3)}) -- ({f2(x0)},{f2(y - 0.4)}) -- ({f2(x)},{f2(y - 0.4)}) -- ({f2(x)},{f2(y - 0.3)});")
    etiq(t, (x0 + x) / 2, y - 0.48, rf"pâte : ${EX1_PATE_G}$ g", ancre="north", coul=MASSE, police=AFF)
    # quatre pâtons de même masse : deux boules, deux baguettes de même volume
    yp = 1.05
    for xc, forme in ((0.85, "boule"), (2.1, "boule"), (4.3, "baguette"), (7.2, "baguette")):
        paton(t, xc, yp, forme)
        etiq(t, xc, yp - 0.6, rf"${EX1_PATON_G}$ g", ancre="north", coul=MASSE, police=TXT)
    etiq(t, 4.4, -0.05, rf"${EX1_PATE_G} \div {EX1_PATONS} = {EX1_PATON_G}$ g : la forme ne change pas la masse", ancre="north", coul=MASSE, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le cadenas et le pavé de bois
# ---------------------------------------------------------------------------
EPR = {"avant": (0.55, 1.35), "apres": (4.65, 5.45)}      # éprouvettes entières : bords intérieurs (x)
ZOOM = {"avant": (2.25, 3.55), "apres": (6.35, 7.65)}     # parties agrandies : bords (x)
EPR_Y0, ZOOM_Y0 = 0.35, 0.25


def cadenas(t, xc, ybas, l=0.62, h=0.42):
    """Cadenas posé au fond de l'éprouvette : corps et anse."""
    t.append(rf"\draw[cAcier, line width=1.6pt] ({f2(xc - l * 0.28)},{f2(ybas + h)}) -- ({f2(xc - l * 0.28)},{f2(ybas + h + 0.12)}) "
             rf"arc[start angle=180, end angle=0, radius={f2(l * 0.28)}] -- ({f2(xc + l * 0.28)},{f2(ybas + h)});")
    t.append(rf"\draw[cAcier!80!black, line width=0.8pt, fill=cAcier!55, rounded corners=1.5pt] ({f2(xc - l / 2)},{f2(ybas)}) rectangle ({f2(xc + l / 2)},{f2(ybas + h)});")


def eprouvette(t, cle, niveau, avec_cadenas=False):
    x1, x2 = EPR[cle]
    k = float(EX2_KE)
    y0 = EPR_Y0
    eau_sous(t, x1, x2, y0, y0 + k * niveau, "cEau!22")
    menisque(t, x1, x2, y0 + k * niveau, "cEau", epais="0.7pt")
    if avec_cadenas:
        cadenas(t, (x1 + x2) / 2, y0 + 0.02)
    haut = y0 + k * 100 + 0.3
    t.append(rf"\draw[otInk!60, line width=1pt] ({f2(x1)},{f2(haut)}) -- ({f2(x1)},{f2(y0)}) -- ({f2(x2)},{f2(y0)}) -- ({f2(x2)},{f2(haut)});")
    t.append(rf"\draw[otInk!60, line width=1pt, fill=otInk!10] ({f2(x1 - 0.3)},{f2(y0 - 0.12)}) rectangle ({f2(x2 + 0.3)},{f2(y0)});")
    for v in range(10, 101, 10):
        t.append(rf"\draw[otInk, line width=0.5pt] ({f2(x1)},{f2(y0 + k * v)}) -- ({f2(x1 + (0.22 if v % 50 == 0 else 0.12))},{f2(y0 + k * v)});")
    etiq(t, x1 - 0.06, y0 + k * 100, r"$100$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, x1 - 0.06, y0 + k * 50, r"$50$", ancre="east", coul=GRIS, police=PETIT)


def zoom(t, cle, niveau, lire=False):
    """Partie agrandie de l'éprouvette, de 48 à 72 mL : un trait tous les 2 mL."""
    x1, x2 = ZOOM[cle]
    kz = float(EX2_KZ)
    a, b = EX2_ZOOM
    yv = lambda v: ZOOM_Y0 + kz * (v - a)                     # noqa: E731
    eau_sous(t, x1, x2, ZOOM_Y0, yv(niveau), "cEau!22")
    menisque(t, x1, x2, yv(niveau), "cEau")
    t.append(rf"\draw[otInk!60, line width=0.8pt] ({f2(x1)},{f2(ZOOM_Y0)}) rectangle ({f2(x2)},{f2(yv(b))});")
    pas = EX2_REPERE // EX2_INTERVALLES
    for v in range(a, b + 1, pas):
        lg = 0.45 if v % EX2_REPERE == 0 else 0.25
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x1)},{f2(yv(v))}) -- ({f2(x1 + lg)},{f2(yv(v))});")
        if v % EX2_REPERE == 0:
            etiq(t, x1 - 0.08, yv(v), f"${v}$", ancre="east", coul=GRIS, police=PETIT)
    # repère de la partie agrandie sur l'éprouvette entière
    e1, e2 = EPR[cle]
    k = float(EX2_KE)
    ya, yb = EPR_Y0 + k * a, EPR_Y0 + k * b
    t.append(rf"\draw[otInk!45, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(e1 - 0.05)},{f2(ya)}) rectangle ({f2(e2 + 0.05)},{f2(yb)});")
    t.append(rf"\draw[otInk!45, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(e2 + 0.05)},{f2(ya)}) -- ({f2(x1 - 0.45)},{f2(ZOOM_Y0)}) "
             rf"({f2(e2 + 0.05)},{f2(yb)}) -- ({f2(x1 - 0.45)},{f2(yv(b))});")
    return yv


def ex2_enonce():
    t = debut()
    for cle, niv, titre in (("avant", EX2_V1, r"avant"), ("apres", EX2_V2, r"après")):
        eprouvette(t, cle, niv, avec_cadenas=(cle == "apres"))
        zoom(t, cle, niv)
        etiq(t, (EPR[cle][0] + ZOOM[cle][1]) / 2, EPR_Y0 + float(EX2_KE) * 100 + 0.45, titre, ancre="south", coul=GRIS, police=TXT)
    etiq(t, 0.1, -0.05, r"éprouvette entière et partie agrandie (en mL)", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_q1():
    t = debut()
    c = float(EX2_C)
    L, H, P = EX2_L * c, EX2_H * c, EX2_LARG * c * 0.5
    dx = dy = P / math.sqrt(2)
    x0, y0 = 0.6, 0.6
    # faces visibles, quadrillées en centimètres
    t.append(rf"\fill[cBois!25] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + L)},{f2(y0 + H)});")
    t.append(rf"\fill[cBois!40] ({f2(x0)},{f2(y0 + H)}) -- ({f2(x0 + L)},{f2(y0 + H)}) -- ({f2(x0 + L + dx)},{f2(y0 + H + dy)}) -- ({f2(x0 + dx)},{f2(y0 + H + dy)}) -- cycle;")
    t.append(rf"\fill[cBois!55] ({f2(x0 + L)},{f2(y0)}) -- ({f2(x0 + L + dx)},{f2(y0 + dy)}) -- ({f2(x0 + L + dx)},{f2(y0 + H + dy)}) -- ({f2(x0 + L)},{f2(y0 + H)}) -- cycle;")
    for i in range(1, EX2_L):
        x = x0 + i * c
        t.append(rf"\draw[cBois!80!black, line width=0.4pt] ({f2(x)},{f2(y0)}) -- ({f2(x)},{f2(y0 + H)}) -- ({f2(x + dx)},{f2(y0 + H + dy)});")
    for j in range(1, EX2_H):
        y = y0 + j * c
        t.append(rf"\draw[cBois!80!black, line width=0.4pt] ({f2(x0)},{f2(y)}) -- ({f2(x0 + L)},{f2(y)}) -- ({f2(x0 + L + dx)},{f2(y + dy)});")
    for i in range(1, EX2_LARG):
        u = i / EX2_LARG
        t.append(rf"\draw[cBois!80!black, line width=0.4pt] ({f2(x0 + u * dx)},{f2(y0 + H + u * dy)}) -- ({f2(x0 + L + u * dx)},{f2(y0 + H + u * dy)}) -- "
                 rf"({f2(x0 + L + u * dx)},{f2(y0 + u * dy)});")
    # arêtes : visibles en trait plein, cachées en pointillés
    S = [(x0, y0), (x0 + L, y0), (x0 + L, y0 + H), (x0, y0 + H)]
    D = [(x + dx, y + dy) for x, y in S]
    vis = [(S[0], S[1]), (S[1], S[2]), (S[2], S[3]), (S[3], S[0]), (S[1], D[1]), (S[2], D[2]), (S[3], D[3]), (D[1], D[2]), (D[2], D[3])]
    cach = [(S[0], D[0]), (D[0], D[1]), (D[0], D[3])]
    for a, b in vis:
        t.append(rf"\draw[cBois!80!black, line width=1.1pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    for a, b in cach:
        t.append(rf"\draw[cBois!80!black, line width=0.7pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    # cotes
    t.append(rf"\draw[cVolume, line width=0.8pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(x0)},{f2(y0 - 0.3)}) -- ({f2(x0 + L)},{f2(y0 - 0.3)});")
    etiq(t, x0 + L / 2, y0 - 0.38, rf"${EX2_L}$ cm", ancre="north", coul="cVolume", police=TXT)
    t.append(rf"\draw[cVolume, line width=0.8pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(x0 - 0.3)},{f2(y0)}) -- ({f2(x0 - 0.3)},{f2(y0 + H)});")
    etiq(t, x0 - 0.38, y0 + H / 2, rf"${EX2_H}$ cm", ancre="east", coul="cVolume", police=TXT)
    ox, oy = 0.3 / math.sqrt(2), -0.3 / math.sqrt(2)
    t.append(rf"\draw[cVolume, line width=0.8pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(x0 + L + ox)},{f2(y0 + oy)}) -- ({f2(x0 + L + dx + ox)},{f2(y0 + dy + oy)});")
    etiq(t, x0 + L + dx / 2 + ox + 0.1, y0 + dy / 2 + oy, rf"${EX2_LARG}$ cm", ancre="north west", coul="cVolume", police=TXT)
    xt = x0 + L + dx + 0.75
    etiq(t, xt, y0 + H + 0.2, rf"${EX2_L} \times {EX2_LARG} \times {EX2_H} = {EX2_L * EX2_LARG * EX2_H}$ cm³", ancre="west", coul="cVolume", police=AFF)
    etiq(t, xt, y0 + H - 0.35, rf"soit ${EX2_L * EX2_LARG * EX2_H}$ mL", ancre="west", coul="cVolume", police=TXT)
    etiq(t, xt, y0 + H - 0.9, rf"${EX2_L * EX2_LARG * EX2_H}$ petits cubes", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, xt, y0 + H - 1.25, r"de $1$ cm de côté", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_q2():
    t = debut()
    for cle, niv in (("avant", EX2_V1), ("apres", EX2_V2)):
        x1, x2 = ZOOM[cle]
        kz = float(EX2_KZ)
        a, b = EX2_ZOOM
        yv = lambda v: ZOOM_Y0 + kz * (v - a)                 # noqa: E731
        x1, x2 = x1 - 0.9, x2 - 0.9
        eau_sous(t, x1, x2, ZOOM_Y0, yv(niv), "cEau!22")
        menisque(t, x1, x2, yv(niv), "cEau")
        t.append(rf"\draw[otInk!60, line width=0.8pt] ({f2(x1)},{f2(ZOOM_Y0)}) rectangle ({f2(x2)},{f2(yv(b))});")
        pas = EX2_REPERE // EX2_INTERVALLES
        for v in range(a, b + 1, pas):
            lg = 0.45 if v % EX2_REPERE == 0 else 0.25
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x1)},{f2(yv(v))}) -- ({f2(x1 + lg)},{f2(yv(v))});")
            if v % EX2_REPERE == 0:
                etiq(t, x1 - 0.08, yv(v), f"${v}$", ancre="east", coul=GRIS, police=PETIT)
        ye = yv(niv)
        t.append(rf"\draw[cLecture, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(x1)},{f2(ye)}) -- ({f2(x2 + 0.25)},{f2(ye)});")
        etiq(t, x2 + 0.3, ye, rf"${niv}$ mL", ancre="west", coul="cLecture", police=AFF)
        etiq(t, (x1 + x2) / 2, yv(b) + 0.12, r"avant" if cle == "avant" else r"après", ancre="south", coul=GRIS, police=TXT)
    # les cinq intervalles entre 50 et 60 mL, sur l'éprouvette de gauche
    x1 = ZOOM["avant"][0] - 0.9
    kz = float(EX2_KZ)
    a = EX2_ZOOM[0]
    base = EX2_ZOOM[0] + (EX2_REPERE - EX2_ZOOM[0] % EX2_REPERE) % EX2_REPERE
    t.append(rf"\draw[cLecture, line width=0.9pt] ({f2(x1 - 0.75)},{f2(ZOOM_Y0 + kz * (base - a))}) -- ({f2(x1 - 0.85)},{f2(ZOOM_Y0 + kz * (base - a))}) -- "
             rf"({f2(x1 - 0.85)},{f2(ZOOM_Y0 + kz * (base + EX2_REPERE - a))}) -- ({f2(x1 - 0.75)},{f2(ZOOM_Y0 + kz * (base + EX2_REPERE - a))});")
    etiq(t, 0.05, ZOOM_Y0 - 0.15, rf"${EX2_REPERE} \div {EX2_INTERVALLES} = {EX2_REPERE // EX2_INTERVALLES}$ mL par trait", ancre="north west", coul="cLecture", police=TXT)
    return fin(t)


def ex2_q3():
    t = debut()
    kz = float(EX2_KZ)
    a, b = EX2_ZOOM
    yv = lambda v: ZOOM_Y0 + kz * (v - a)                     # noqa: E731
    pas = EX2_REPERE // EX2_INTERVALLES
    for cle, niv, x1 in (("avant", EX2_V1, 0.9), ("apres", EX2_V2, 3.4)):
        x2 = x1 + 1.3
        eau_sous(t, x1, x2, ZOOM_Y0, yv(niv), "cEau!22")
        if cle == "apres":
            t.append(rf"\fill[cVolume!30] ({f2(x1)},{f2(yv(EX2_V1))}) rectangle ({f2(x2)},{f2(yv(EX2_V2))});")
        menisque(t, x1, x2, yv(niv), "cEau")
        t.append(rf"\draw[otInk!60, line width=0.8pt] ({f2(x1)},{f2(ZOOM_Y0)}) rectangle ({f2(x2)},{f2(yv(b))});")
        for v in range(a, b + 1, pas):
            lg = 0.45 if v % EX2_REPERE == 0 else 0.25
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x1)},{f2(yv(v))}) -- ({f2(x1 + lg)},{f2(yv(v))});")
            if v % EX2_REPERE == 0:
                etiq(t, x1 - 0.08, yv(v), f"${v}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, (x1 + x2) / 2, yv(b) + 0.12, rf"${niv}$ mL", ancre="south", coul="cLecture", police=AFF)
    t.append(rf"\draw[cLecture, line width=0.8pt, dash pattern=on 3pt off 2pt] (2.2,{f2(yv(EX2_V1))}) -- (3.4,{f2(yv(EX2_V1))});")
    xa = 4.95
    t.append(rf"\draw[cVolume, line width=0.9pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(xa)},{f2(yv(EX2_V1))}) -- ({f2(xa)},{f2(yv(EX2_V2))});")
    etiq(t, xa + 0.15, (yv(EX2_V1) + yv(EX2_V2)) / 2 + 0.25, rf"${EX2_V2} - {EX2_V1} = {EX2_V2 - EX2_V1}$ mL", ancre="west", coul="cVolume", police=AFF)
    etiq(t, xa + 0.15, (yv(EX2_V1) + yv(EX2_V2)) / 2 - 0.25, rf"soit ${EX2_V2 - EX2_V1}$ cm³", ancre="west", coul="cVolume", police=TXT)
    etiq(t, xa + 0.15, yv(EX2_V1) - 0.75, r"l’eau monte du volume", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, xa + 0.15, yv(EX2_V1) - 1.1, r"du cadenas", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_q4():
    t = debut()
    kv, km, x0 = float(EX2_KV), float(EX2_KM), 2.35
    vp = EX2_L * EX2_LARG * EX2_H
    vc = EX2_V2 - EX2_V1
    mb = F(EX2_PAVE_G * vc, vp)
    etiq(t, 0.1, 4.55, r"volume", ancre="west", coul="cVolume", police=AFF)
    for y, nom, v in ((4.0, r"pavé de bois", vp), (3.5, r"cadenas", vc)):
        barre(t, x0, y, kv * v, "cVolume", haut=0.32)
        etiq(t, x0 - 0.12, y, nom, ancre="east", police=TXT)
        etiq(t, x0 + kv * v + 0.1, y, rf"${v}$ cm³", ancre="west", coul="cVolume", police=TXT)
    etiq(t, 0.1, 2.75, r"masse", ancre="west", coul=MASSE, police=AFF)
    for y, nom, m in ((2.2, r"pavé de bois", EX2_PAVE_G), (1.7, r"cadenas", EX2_CADENAS_G), (1.2, rf"bois, ${vc}$ cm³", mb)):
        barre(t, x0, y, km * float(m), MASSE, haut=0.32, fill="!45" if y > 1.5 else "!15")
        etiq(t, x0 - 0.12, y, nom, ancre="east", police=TXT)
        etiq(t, x0 + km * float(m) + 0.1, y, rf"${m}$ g", ancre="west", coul=MASSE, police=TXT)
    etiq(t, 0.1, 0.6, rf"même volume, ${vc}$ cm³ : ${mb}$ g de bois, ${EX2_CADENAS_G}$ g d’acier", ancre="west", coul=MASSE, police=PETIT)
    etiq(t, 0.1, 0.15, r"échelles : $1$ cm pour $20$ cm³ ; $1$ cm pour $40$ g", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : synthèse, le jus de pomme du verger
# ---------------------------------------------------------------------------
BECHER_ML_CM = F(55, 10000)      # bécher : 0,0055 cm de hauteur par mL de jus


def ex3_doc1():
    t = debut()
    for x, affiche, ml, texte in ((1.7, rf"${EX3_BECHER_G}$ g", 0, r"bécher vide"),
                                  (5.6, rf"${EX3_AFFICHE_G}$ g", EX3_PREMIER_ML, rf"bécher et ${EX3_PREMIER_ML}$ mL de jus")):
        y = balance(t, x, affiche)
        becher(t, x, y, niveau=float(BECHER_ML_CM) * ml if ml else None)
        etiq(t, x, -0.12, texte, ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 3.65, 0.25, r"sans TARE", ancre="south", coul=GRIS, police=PETIT)
    return fin(t)


def gx3(v):
    return float(EX3_X0 + EX3_KX * F(v))


def gy3(m):
    return float(EX3_Y0 + EX3_KY * F(m))


def axes3(t):
    for v in range(0, EX3_VMAX + 1, 50):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx3(v))},{f2(gy3(0))}) -- ({f2(gx3(v))},{f2(gy3(EX3_MMAX))});")
    for m in range(0, EX3_MMAX + 1, 50):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx3(0))},{f2(gy3(m))}) -- ({f2(gx3(EX3_VMAX))},{f2(gy3(m))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx3(0))},{f2(gy3(0))}) -- ({f2(gx3(EX3_VMAX) + 0.4)},{f2(gy3(0))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx3(0))},{f2(gy3(0))}) -- ({f2(gx3(0))},{f2(gy3(EX3_MMAX) + 0.4)});")
    for v in range(0, EX3_VMAX + 1, 100):
        etiq(t, gx3(v), gy3(0) - 0.06, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
    for m in range(100, EX3_MMAX + 1, 100):
        etiq(t, gx3(0) - 0.1, gy3(m), f"${m}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, gx3(EX3_VMAX) + 0.4, gy3(0) - 0.45, r"volume (mL)", ancre="north east", coul=GRIS, police=PETIT)
    etiq(t, gx3(0) + 0.1, gy3(EX3_MMAX) + 0.4, r"masse du jus (g)", ancre="north west", coul=GRIS, police=PETIT)


def points3(t, pts, coul="cJus"):
    for v, m in pts:
        t.append(rf"\fill[{coul}] ({f2(gx3(v))},{f2(gy3(m))}) circle (0.08);")


def ex3_doc2():
    t = debut()
    axes3(t)
    points3(t, EX3_MESURES)
    return fin(t)


def ex3_q1():
    t = debut()
    k, x0, y = float(EX3_KB), 1.5, 1.6
    xb = x0 + k * EX3_BECHER_G
    xj = x0 + k * EX3_AFFICHE_G
    barre(t, x0, y, k * EX3_BECHER_G, "otInk!55", fill="!18")
    barre(t, xb, y, k * (EX3_AFFICHE_G - EX3_BECHER_G), MASSE)
    etiq(t, x0 - 0.12, y, r"affiché", ancre="east", police=TXT)
    etiq(t, (x0 + xb) / 2, y + 0.25, rf"bécher : ${EX3_BECHER_G}$ g", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, (xb + xj) / 2, y + 0.25, r"jus", ancre="south", coul=MASSE, police=PETIT)
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y - 0.3)}) -- ({f2(x0)},{f2(y - 0.4)}) -- ({f2(xj)},{f2(y - 0.4)}) -- ({f2(xj)},{f2(y - 0.3)});")
    etiq(t, (x0 + xj) / 2, y - 0.48, rf"écran : ${EX3_AFFICHE_G}$ g", ancre="north", police=TXT)
    etiq(t, 0.2, 0.25, rf"jus : ${EX3_AFFICHE_G} - {EX3_BECHER_G} = {EX3_AFFICHE_G - EX3_BECHER_G}$ g pour ${EX3_PREMIER_ML}$ mL", ancre="west", coul=MASSE, police=AFF)
    etiq(t, 0.2, -0.3, r"échelle : $1$ cm pour $40$ g", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_q2():
    t = debut()
    axes3(t)
    pente = F(EX3_G_PAR_100ML, 100)
    t.append(rf"\draw[cJus, line width=1.3pt] ({f2(gx3(0))},{f2(gy3(0))}) -- ({f2(gx3(EX3_VMAX))},{f2(gy3(pente * EX3_VMAX))});")
    points3(t, EX3_MESURES)
    points3(t, [(EX3_PREMIER_ML, EX3_AFFICHE_G - EX3_BECHER_G)], coul="cLecture")
    etiq(t, gx3(380), gy3(270), r"droite qui passe", ancre="west", coul="cJus", police=TXT, fond=True)
    etiq(t, gx3(380), gy3(210), r"par l’origine", ancre="west", coul="cJus", police=TXT, fond=True)
    etiq(t, gx3(130), gy3(95), rf"${EX3_PREMIER_ML}$ mL : ${EX3_AFFICHE_G - EX3_BECHER_G}$ g", ancre="west", coul="cLecture", police=PETIT, fond=True)
    return fin(t)


def ex3_q3():
    t = debut()
    axes3(t)
    pente = F(EX3_G_PAR_100ML, 100)
    t.append(rf"\draw[cEau, line width=1.2pt, dash pattern=on 4pt off 2.5pt] ({f2(gx3(0))},{f2(gy3(0))}) -- ({f2(gx3(EX3_VMAX))},{f2(gy3(EX3_VMAX))});")
    t.append(rf"\draw[cJus, line width=1.3pt] ({f2(gx3(0))},{f2(gy3(0))}) -- ({f2(gx3(EX3_VMAX))},{f2(gy3(pente * EX3_VMAX))});")
    v = 500
    for m, coul, dx in ((pente * v, "cJus", -0.1), (v, "cEau", 0.1)):
        t.append(rf"\fill[{coul}] ({f2(gx3(v))},{f2(gy3(m))}) circle (0.07);")
    etiq(t, gx3(v) - 0.12, gy3(pente * v) + 0.05, rf"jus : ${pente * v}$ g", ancre="south east", coul="cJus", police=PETIT, fond=True)
    etiq(t, gx3(v) + 0.12, gy3(v) - 0.05, rf"eau : ${v}$ g", ancre="north west", coul="cEau", police=PETIT, fond=True)
    y_ = gy3(0) - 1.0
    t.append(rf"\draw[cJus, line width=1.3pt] ({f2(gx3(0))},{f2(y_ - 0.15)}) -- ({f2(gx3(0) + 0.6)},{f2(y_ - 0.15)});")
    etiq(t, gx3(0) + 0.75, y_ - 0.15, rf"jus de pomme : ${EX3_G_PAR_100ML}$ g pour $100$ mL", ancre="west", coul="cJus", police=TXT)
    t.append(rf"\draw[cEau, line width=1.2pt, dash pattern=on 4pt off 2.5pt] ({f2(gx3(0))},{f2(y_ - 0.65)}) -- ({f2(gx3(0) + 0.6)},{f2(y_ - 0.65)});")
    etiq(t, gx3(0) + 0.75, y_ - 0.65, r"eau : $100$ g pour $100$ mL", ancre="west", coul="cEau", police=TXT)
    return fin(t)


def ex3_q4():
    t = debut()
    l, h, x0, y0 = 2.2, 0.6, 2.6, 1.3
    t.append(rf"\draw[otInk!50, line width=0.6pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + 2 * l)},{f2(y0 + 2 * h)});")
    t.append(rf"\draw[otInk!50, line width=0.6pt] ({f2(x0)},{f2(y0 + h)}) -- ({f2(x0 + 2 * l)},{f2(y0 + h)}) ({f2(x0 + l)},{f2(y0)}) -- ({f2(x0 + l)},{f2(y0 + 2 * h)});")
    t.append(rf"\draw[otInk!50, line width=0.6pt, fill=otInk!6] ({f2(x0 - 2.4)},{f2(y0)}) rectangle ({f2(x0)},{f2(y0 + 2 * h)});")
    t.append(rf"\draw[otInk!50, line width=0.6pt] ({f2(x0 - 2.4)},{f2(y0 + h)}) -- ({f2(x0)},{f2(y0 + h)});")
    etiq(t, x0 - 1.2, y0 + 1.5 * h, r"volume (L)", coul="cVolume", police=TXT)
    etiq(t, x0 - 1.2, y0 + 0.5 * h, r"masse (kg)", coul=MASSE, police=TXT)
    kg_l = F(EX3_G_PAR_100ML, 100)
    for i, (v, m) in enumerate(((1, kg_l), (EX3_CUVE_L, EX3_CUVE_KG))):
        etiq(t, x0 + (i + 0.5) * l, y0 + 1.5 * h, f"${v}$", coul="cVolume", police=AFF)
        etiq(t, x0 + (i + 0.5) * l, y0 + 0.5 * h, "$" + dec(m, 2).rstrip("0").rstrip("{,}") + "$", coul=MASSE, police=AFF)
    for y, ancre, dy in ((y0 + 2 * h + 0.1, "south", 0.42), (y0 - 0.1, "north", -0.42)):
        t.append(rf"\draw[cLecture, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0 + 0.5 * l)},{f2(y)}) .. controls ({f2(x0 + 0.8 * l)},{f2(y + dy)}) and "
                 rf"({f2(x0 + 1.2 * l)},{f2(y + dy)}) .. ({f2(x0 + 1.5 * l)},{f2(y)});")
        etiq(t, x0 + l, y + dy * 0.85, rf"$\times {EX3_CUVE_L}$", ancre=ancre, coul="cLecture", police=TXT)
    etiq(t, 0.2, 3.75, rf"cuve : ${dec(EX3_CUVE_M3, 1)}$ m³ $= {EX3_CUVE_L}$ dm³ $= {EX3_CUVE_L}$ L", ancre="west", coul="cVolume", police=AFF)
    etiq(t, 0.2, 0.25, rf"$1$ L de jus a une masse de ${dec(kg_l, 2)}$ kg, pas $1$ kg comme l’eau", ancre="north west", coul=MASSE, police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Masse et volume};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La pâte à pain", r"Le cadenas et le pavé de bois", r"Synthèse : le jus de pomme du verger"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite éprouvette graduée
    t.append(r"\fill[cEau!25] (7.35,3.2) rectangle (7.95,4.25);")
    t.append(r"\draw[cEau, line width=0.8pt] (7.35,4.25) -- (7.95,4.25);")
    t.append(r"\draw[otInk!60, line width=1pt] (7.35,5.0) -- (7.35,3.2) -- (7.95,3.2) -- (7.95,5.0);")
    t.append(r"\draw[otInk!60, line width=1pt, fill=otInk!10] (7.1,3.08) rectangle (8.2,3.2);")
    for k in range(1, 9):
        t.append(rf"\draw[otInk, line width=0.5pt] (7.35,{3.2 + 0.2 * k:.2f}) -- ({7.35 + (0.2 if k % 2 == 0 else 0.1):.2f},{3.2 + 0.2 * k:.2f});")
    return fin(t)


FIGURES = {
    "balance-et-verre-mesureur": ex1_enonce(),
    "masse-sans-la-touche-tare": ex1_q1(),
    "lire-le-verre-mesureur": ex1_q2(),
    "tableaux-de-conversion": ex1_q3(),
    "masse-de-la-pate-et-des-patons": ex1_q4(),
    "eprouvette-avant-et-apres-le-cadenas": ex2_enonce(),
    "volume-du-pave-de-bois": ex2_q1(),
    "lire-les-graduations-de-l-eprouvette": ex2_q2(),
    "volume-du-cadenas-par-deplacement-d-eau": ex2_q3(),
    "masse-et-volume-du-pave-et-du-cadenas": ex2_q4(),
    "pesee-du-jus-de-pomme": ex3_doc1(),
    "masse-du-jus-en-fonction-du-volume": ex3_doc2(),
    "masse-des-100-premiers-millilitres": ex3_q1(),
    "droite-passant-par-l-origine": ex3_q2(),
    "jus-de-pomme-et-eau": ex3_q3(),
    "masse-du-jus-de-la-cuve": ex3_q4(),
    "carte-exercices-masse-et-volume": carte(),
}
