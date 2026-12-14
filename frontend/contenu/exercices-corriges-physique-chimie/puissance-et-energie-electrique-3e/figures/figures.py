# -*- coding: utf-8 -*-
"""Figures de la page « Puissance et énergie électrique : exercices corrigés (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : barres des puissances à
l'échelle, cadran de l'intensité, jauge de la batterie, frise de la nuit
(heures creuses et durées de recharge), appareils en dérivation sur le secteur.

Une couleur par grandeur : tension en bleu marine, intensité en orange,
puissance en violet, énergie en vert, coût en brun doré.

La page a 3 exercices : ex1_* (l'appareil à raclette), ex2_* (la multiprise de
la buvette) et ex3_* (type brevet : la recharge d'une voiture électrique).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
SYM = r"\otMedium\fontsize{11}{12}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
TENSION, COURANT, PUISS, ENERGIE, COUT = "otNavy", "otOrange!85!black", "cPuiss", "otGreenDark", "cCout"
COURANT_TXT = "otOrange!75!black"
FIL = "otInk, line width=0.9pt"

PREAMBULE_EXTRA = r"""
\definecolor{cPuiss}{HTML}{7B4FBF}
\definecolor{cCout}{HTML}{9A6B12}
\definecolor{cAppareil}{HTML}{4A5160}
\definecolor{cFromage}{HTML}{F2C14E}
\definecolor{cGaufre}{HTML}{D9A441}
\definecolor{cCafe}{HTML}{6F4E37}
\definecolor{cVoiture}{HTML}{3F8FD8}
\definecolor{cMur}{HTML}{EFE6D8}
\definecolor{cDanger}{HTML}{E0574C}
\colorlet{fAppareil}{cAppareil!25}
\colorlet{fCharge}{otGreen!55}
\colorlet{fDeja}{otMuted!35}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
U_SECTEUR = 230                    # tension du secteur, en V
KWH_EN_J = F(36, 10) * 10 ** 6     # 1 kWh = 3,6 × 10⁶ J
EX1_P = 1200                       # puissance nominale de l'appareil à raclette, en W
EX1_T_H, EX1_T_MIN = 2, 30         # durée de la soirée : 2 h et 30 min
EX1_PRIX = F(20, 100)              # prix du kilowattheure, en €
EX2_P_GAUFRIER = 1400              # en W
EX2_P_CAFE = 1100                  # en W
EX2_I_MAX = 16                     # intensité maximale de la multiprise, en A
EX2_P_CHAUFFE = 1200               # chauffe-plat, en W
EX3_CAPACITE = 52                  # capacité de la batterie, en kWh
EX3_CONSO = 16                     # consommation : 16 kWh pour 100 km
EX3_I_PRISE = 10                   # prise domestique, en A
EX3_I_BORNE = 32                   # borne murale, en A
EX3_DEPART, EX3_ARRIVEE = 20, 80   # charge de la batterie, en %
EX3_HC_DEBUT, EX3_HC_FIN = 22, 6   # heures creuses : de 22 h à 6 h
EX3_PRIX = F(16, 100)              # prix du kilowattheure en heures creuses, en €

# Grandeurs calculées, comme dans la page
EX1_I = F(EX1_P, U_SECTEUR)                            # 5,217… A
EX1_T = EX1_T_H + F(EX1_T_MIN, 60)                     # 2,5 h
EX1_E_KWH = F(EX1_P, 1000) * EX1_T                     # 3 kWh
EX1_E_J = EX1_E_KWH * KWH_EN_J                         # 1,08 × 10⁷ J
EX1_COUT = EX1_E_KWH * EX1_PRIX                        # 0,60 €
EX2_P = EX2_P_GAUFRIER + EX2_P_CAFE                    # 2 500 W
EX2_I = F(EX2_P, U_SECTEUR)                            # 10,869… A
EX2_I_GAUFRIER = F(EX2_P_GAUFRIER, U_SECTEUR)          # 6,08… A
EX2_I_CAFE = F(EX2_P_CAFE, U_SECTEUR)                  # 4,78… A
EX2_P_MAX = U_SECTEUR * EX2_I_MAX                      # 3 680 W
EX2_P2 = EX2_P + EX2_P_CHAUFFE                         # 3 700 W
EX2_I2 = F(EX2_P2, U_SECTEUR)                          # 16,08… A
EX3_P_PRISE = U_SECTEUR * EX3_I_PRISE                  # 2 300 W
EX3_P_BORNE = U_SECTEUR * EX3_I_BORNE                  # 7 360 W
EX3_E = F(EX3_ARRIVEE - EX3_DEPART, 100) * EX3_CAPACITE  # 31,2 kWh
EX3_T_PRISE = EX3_E / F(EX3_P_PRISE, 1000)             # 13,56… h
EX3_T_BORNE = EX3_E / F(EX3_P_BORNE, 1000)             # 4,23… h
EX3_HC = (EX3_HC_FIN - EX3_HC_DEBUT) % 24              # 8 h
EX3_COUT = EX3_E * EX3_PRIX                            # 4,992 €
EX3_COEF = EX3_E / EX3_CONSO                           # 1,95
EX3_D = EX3_COEF * 100                                 # 195 km

# Échelles des dessins (relues par verifier.py)
EX1_FRISE_CM = F(2)                # frise de la soirée : 2 cm par heure
EX2_BARRE_CM = F(1, 400)           # barres des puissances : 1 cm pour 400 W
EX2_CADRAN = (F(20), 180)          # cadran : de 0 à 20 A sur un demi-cercle (180°)
EX3_JAUGE_CM = F(7, 100)           # jauge de la batterie : 0,07 cm par % (7 cm pour 100 %)
EX3_FRISE_CM = F(1, 2)             # frise de la nuit : 0,5 cm par heure, de 22 h à 12 h


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 5{,}2 ; 1\\,200."""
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


PAS_LEG, PAS_FRAC = 0.56, 1.05


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def fleche(t, x1, y1, x2, y2, coul=GRIS, epais=1.0):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def boite(t, x, y, larg, texte, coul=NAVY, fond="white", haut=0.66):
    """Encadré centré en (x, y)."""
    t.append(rf"\draw[{coul}, line width=1pt, fill={fond}, rounded corners=4pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y, texte)


def chaine(t, x, y, larg, elements, lg=0.95):
    """Calcul en chaîne vertical : encadrés (texte, couleur) reliés par des flèches (texte, couleur) ;
    le texte d'une flèche est écrit à sa droite. Renvoie le bas du dernier encadré."""
    haut = 0.66
    for k, (texte, coul) in enumerate(elements):
        if k % 2 == 0:
            boite(t, x, y, larg, texte, coul=coul)
            y -= haut / 2
        else:
            fleche(t, x, y - 0.06, x, y - lg + 0.06, coul, 1.2)
            etiq(t, x + 0.18, y - lg / 2, texte, ancre="west", coul=COURANT_TXT if coul == COURANT else coul)
            y -= lg + haut / 2
    return y


def fil(t, *points):
    t.append(rf"\draw[{FIL}] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in points) + ";")


def noeud(t, x, y):
    t.append(rf"\fill[otInk] ({f2(x)},{f2(y)}) circle (2pt);")


def prise_murale(t, x, y, r=0.32):
    """Prise du secteur vue de face : plaque carrée arrondie, deux trous et la broche de terre."""
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=white, rounded corners=3pt] ({f2(x - r)},{f2(y - r)}) rectangle ({f2(x + r)},{f2(y + r)});")
    t.append(rf"\draw[otInk!70, line width=0.7pt, fill=otInk!6] ({f2(x)},{f2(y)}) circle ({f2(r * 0.72)});")
    for dx in (-0.1, 0.1):
        t.append(rf"\fill[otInk] ({f2(x + dx)},{f2(y)}) circle (0.035);")
    t.append(rf"\fill[otInk!80] ({f2(x - 0.025)},{f2(y + r * 0.5)}) rectangle ({f2(x + 0.025)},{f2(y + r * 0.62)});")


# ---------------------------------------------------------------------------
# Exercice 1 : l'appareil à raclette
# ---------------------------------------------------------------------------
def raclette(t, x0, y0, s=1.0, plaque=True):
    """Appareil à raclette : socle, poêlons glissés sous le gril, plaque de cuisson ; renvoie la position de la plaque signalétique."""
    L, H = 4.2 * s, 0.75 * s
    t.append(rf"\draw[otInk, line width=0.9pt, fill=fAppareil, rounded corners=3pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + L)},{f2(y0 + H)});")
    for k in range(4):                          # pieds
        xp = x0 + 0.35 * s + k * (L - 0.7 * s) / 3
        t.append(rf"\fill[otInk!80] ({f2(xp - 0.12 * s)},{f2(y0 - 0.12 * s)}) rectangle ({f2(xp + 0.12 * s)},{f2(y0)});")
    yg = y0 + H + 0.45 * s                      # gril, posé sur deux montants
    for xm in (x0 + 0.15 * s, x0 + L - 0.3 * s):
        t.append(rf"\fill[otInk!75] ({f2(xm)},{f2(y0 + H)}) rectangle ({f2(xm + 0.15 * s)},{f2(yg)});")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!70, rounded corners=2pt] ({f2(x0 - 0.15 * s)},{f2(yg)}) rectangle ({f2(x0 + L + 0.15 * s)},{f2(yg + 0.22 * s)});")
    for k in range(3):                          # poêlons et leur fromage
        xc = x0 + 0.95 * s + k * 1.15 * s
        yc = y0 + H + 0.1 * s
        t.append(rf"\draw[otInk, line width=0.7pt, fill=otInk!45] ({f2(xc - 0.4 * s)},{f2(yc + 0.22 * s)}) -- ({f2(xc - 0.32 * s)},{f2(yc)}) -- ({f2(xc + 0.32 * s)},{f2(yc)}) -- ({f2(xc + 0.4 * s)},{f2(yc + 0.22 * s)}) -- cycle;")
        t.append(rf"\fill[cFromage] ({f2(xc - 0.34 * s)},{f2(yc + 0.12 * s)}) rectangle ({f2(xc + 0.34 * s)},{f2(yc + 0.2 * s)});")
        t.append(rf"\draw[otInk!80, line width=1.6pt, line cap=round] ({f2(xc - 0.05 * s)},{f2(yc + 0.05 * s)}) -- ({f2(xc - 0.05 * s)},{f2(y0 + 0.25 * s)});")
    if plaque:                                  # petite plaque signalétique sur le socle
        xs, ys = x0 + L - 0.95 * s, y0 + 0.16 * s
        t.append(rf"\draw[otInk!70, line width=0.6pt, fill=white] ({f2(xs)},{f2(ys)}) rectangle ({f2(xs + 0.6 * s)},{f2(ys + 0.3 * s)});")
        return xs + 0.3 * s, ys + 0.3 * s
    return None


def plaque_signaletique(t, x, y, larg=2.6, haut=1.5, titre=True):
    """Plaque signalétique agrandie, centrée en (x, y) : tension et puissance nominales."""
    t.append(rf"\draw[otInk, line width=1pt, fill=otInk!4, rounded corners=3pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y + 0.3, rf"${U_SECTEUR}$ V", coul=TENSION, police=AFF)
    etiq(t, x, y - 0.3, rf"${dec(EX1_P, 0)}$ W", coul=PUISS, police=AFF)
    if titre:
        etiq(t, x, y + haut / 2 + 0.08, r"plaque signalétique", ancre="south", coul=GRIS, police=PETIT)


def ex1_enonce():
    t = debut()
    t.append(r"\draw[otInk!60, line width=1pt] (0.0,0.3) -- (8.9,0.3);")
    xs, ys = raclette(t, 0.5, 0.42)
    t.append(rf"\draw[otInk, line width=1.1pt] (4.7,0.75) .. controls (5.4,0.75) and (5.6,1.2) .. (6.15,1.25);")
    prise_murale(t, 6.5, 1.25)
    etiq(t, 6.5, 0.86, r"prise du secteur", ancre="north", coul=GRIS, police=PETIT)
    plaque_signaletique(t, 7.3, 3.05, larg=2.0, haut=1.25)
    t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(xs)},{f2(ys)}) -- (6.3,2.43);")
    etiq(t, 2.6, 2.75, r"appareil à raclette", ancre="south", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        plaque_signaletique(t, 1.5, 1.6, larg=2.4, haut=1.6)
        fleche(t, 2.85, 1.9, 3.85, 2.45, TENSION, 1.1)
        fleche(t, 2.85, 1.3, 3.85, 0.75, PUISS, 1.1)
        legende(t, 4.0, 2.95, [(TENSION, r"tension nominale"), ("otInk", r"celle de la prise du secteur")], police=TXT)
        legende(t, 4.0, 0.95, [(PUISS, r"puissance nominale"), ("otInk", rf"reçue sous ${U_SECTEUR}$ V")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.4, 2.7, 3.6, [(rf"$P = {dec(EX1_P, 0)}$ W", PUISS),
                                        (rf"$\div\, U = {U_SECTEUR}$ V", TENSION),
                                        (rf"$I \approx {dec(EX1_I, 1)}$ A", COURANT)])
        legende(t, 0.3, bas - 0.3, [("otInk", rf"$I = {dec(EX1_P, 0)} \div {U_SECTEUR} \approx {dec(EX1_I, 1)}$ A")], police=TXT)
    elif qn == 3:
        k = float(EX1_FRISE_CM)
        x0, y0 = 1.2, 3.3
        fin_ = x0 + k * float(EX1_T)
        t.append(rf"\fill[otGreen!25] ({f2(x0)},{f2(y0)}) rectangle ({f2(fin_)},{f2(y0 + 0.4)});")
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(fin_)},{f2(y0 + 0.4)});")
        noms = ["$0$", "$30$ min", "$1$ h", "$1$ h $30$", "$2$ h", "$2$ h $30$"]
        for j, nom in enumerate(noms):
            xj = x0 + k * j / 2
            t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xj)},{f2(y0 - 0.1)}) -- ({f2(xj)},{f2(y0)});")
            etiq(t, xj, y0 - 0.16, nom, ancre="north", police=PETIT)
        etiq(t, (x0 + fin_) / 2, y0 + 0.5, r"durée de la soirée", ancre="south", coul=GRIS, police=PETIT)
        for x, texte, coul in ((1.6, rf"$P = {dec(F(EX1_P, 1000), 1)}$ kW", PUISS), (4.6, rf"$t = {dec(EX1_T, 1)}$ h", "otInk")):
            boite(t, x, 1.75, 2.3, texte, coul=coul)
        etiq(t, 3.1, 1.75, r"$\times$", police=LEG)
        fleche(t, 5.85, 1.75, 6.55, 1.75, ENERGIE, 1.2)
        boite(t, 7.65, 1.75, 2.0, rf"$E = {dec(EX1_E_KWH, 0)}$ kWh", coul=ENERGIE)
        legende(t, 0.45, 0.95, [(ENERGIE, rf"$E = {dec(EX1_E_KWH, 0)} \times 3{{,}}6 \times 10^{{6}} = 1{{,}}08 \times 10^{{7}}$ J")], police=TXT)
    else:
        bas = chaine(t, 2.4, 2.7, 3.4, [(rf"$E = {dec(EX1_E_KWH, 0)}$ kWh", ENERGIE),
                                        (rf"$\times\ {dec(EX1_PRIX, 2)}$ € par kWh", COUT),
                                        (rf"coût : ${dec(EX1_COUT, 2)}$ €", COUT)])
        legende(t, 0.3, bas - 0.3, [("otInk", rf"${dec(EX1_E_KWH, 0)} \times {dec(EX1_PRIX, 2)} = {dec(EX1_COUT, 2)}$ €")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la multiprise de la buvette
# ---------------------------------------------------------------------------
EX2_SOCKETS = [3.0, 3.8, 4.6, 5.4]      # abscisses des prises de la multiprise


def multiprise(t, y=0.9):
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white, rounded corners=4pt] (2.5,{f2(y - 0.3)}) rectangle (5.9,{f2(y + 0.3)});")
    for x in EX2_SOCKETS:
        t.append(rf"\draw[otInk!70, line width=0.7pt, fill=otInk!6] ({f2(x)},{f2(y)}) circle (0.2);")
        for dx in (-0.07, 0.07):
            t.append(rf"\fill[otInk] ({f2(x + dx)},{f2(y)}) circle (0.025);")


def gaufrier(t, x, y):
    t.append(rf"\draw[otInk, line width=0.9pt, fill=fAppareil, rounded corners=4pt] ({f2(x - 0.65)},{f2(y)}) rectangle ({f2(x + 0.65)},{f2(y + 0.75)});")
    t.append(rf"\draw[otInk!80, line width=0.6pt, fill=cGaufre!60] ({f2(x - 0.45)},{f2(y + 0.15)}) rectangle ({f2(x + 0.45)},{f2(y + 0.6)});")
    for k in (1, 2, 3):
        t.append(rf"\draw[otInk!60, line width=0.5pt] ({f2(x - 0.45 + 0.225 * k)},{f2(y + 0.15)}) -- ({f2(x - 0.45 + 0.225 * k)},{f2(y + 0.6)});")
    t.append(rf"\draw[otInk!60, line width=0.5pt] ({f2(x - 0.45)},{f2(y + 0.375)}) -- ({f2(x + 0.45)},{f2(y + 0.375)});")


def machine_cafe(t, x, y):
    t.append(rf"\draw[otInk, line width=0.9pt, fill=fAppareil, rounded corners=3pt] ({f2(x - 0.5)},{f2(y)}) rectangle ({f2(x + 0.5)},{f2(y + 1.1)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=white] ({f2(x - 0.5)},{f2(y + 0.15)}) rectangle ({f2(x + 0.5)},{f2(y + 0.55)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cCafe!70] ({f2(x - 0.15)},{f2(y + 0.17)}) rectangle ({f2(x + 0.15)},{f2(y + 0.42)});")


def chauffe_plat(t, x, y):
    t.append(rf"\draw[otInk, line width=0.9pt, fill=fAppareil, rounded corners=2pt] ({f2(x - 0.7)},{f2(y)}) rectangle ({f2(x + 0.7)},{f2(y + 0.3)});")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=otInk!20] ({f2(x - 0.6)},{f2(y + 0.3)}) -- ({f2(x - 0.5)},{f2(y + 0.55)}) -- ({f2(x + 0.5)},{f2(y + 0.55)}) -- ({f2(x + 0.6)},{f2(y + 0.3)}) -- cycle;")


def ex2_enonce():
    t = debut()
    prise_murale(t, 0.5, 0.9)
    etiq(t, 0.5, 0.48, rf"${U_SECTEUR}$ V", ancre="north", coul=TENSION, police=PETIT)
    t.append(r"\draw[otInk, line width=1.1pt] (0.82,0.9) -- (2.5,0.9);")
    multiprise(t)
    etiq(t, 4.2, 0.48, rf"multiprise : ${EX2_I_MAX}$ A maximum", ancre="north", coul=COURANT_TXT, police=PETIT)
    gaufrier(t, 1.9, 2.4)
    machine_cafe(t, 5.0, 2.4)
    t.append(rf"\draw[otInk, line width=1pt] (2.55,2.6) .. controls (3.0,2.6) and ({f2(EX2_SOCKETS[0])},1.7) .. ({f2(EX2_SOCKETS[0])},1.1);")
    t.append(rf"\draw[otInk, line width=1pt] (4.5,2.6) .. controls (4.1,2.6) and ({f2(EX2_SOCKETS[1])},1.7) .. ({f2(EX2_SOCKETS[1])},1.1);")
    etiq(t, 1.9, 3.25, rf"gaufrier : ${dec(EX2_P_GAUFRIER, 0)}$ W", ancre="south", coul=PUISS, police=PETIT)
    etiq(t, 5.0, 3.6, rf"machine à café : ${dec(EX2_P_CAFE, 0)}$ W", ancre="south", coul=PUISS, police=PETIT)
    chauffe_plat(t, 7.55, 1.35)
    t.append(r"\draw[otInk, line width=1pt] (6.85,1.5) .. controls (6.55,1.5) and (6.65,1.0) .. (6.9,0.95);")
    t.append(r"\draw[otInk, line width=0.8pt, fill=otInk!70, rounded corners=1pt] (6.9,0.85) rectangle (7.15,1.05);")
    etiq(t, 7.55, 2.55, rf"chauffe-plat : ${dec(EX2_P_CHAUFFE, 0)}$ W", ancre="south", coul=PUISS, police=PETIT)
    etiq(t, 7.55, 2.5, r"pas encore branché", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def schema_derivation(t):
    """Secteur à gauche, deux branches en dérivation : gaufrier et machine à café, chacun avec ses 230 V."""
    xg, xb1, xb2, yh, yb = 1.6, 3.4, 5.3, 3.0, 0.4
    ym = (yh + yb) / 2
    fil(t, (xg, ym + 0.36), (xg, yh), (xb2, yh), (xb2, ym + 0.45))
    fil(t, (xg, ym - 0.36), (xg, yb), (xb2, yb), (xb2, ym - 0.45))
    fil(t, (xb1, yh), (xb1, ym + 0.45))
    fil(t, (xb1, yb), (xb1, ym - 0.45))
    t.append(rf"\draw[{FIL}, fill=white] ({f2(xg)},{f2(ym)}) circle (0.36);")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(xg - 0.2)},{f2(ym)}) .. controls ({f2(xg - 0.1)},{f2(ym + 0.2)}) and ({f2(xg)},{f2(ym + 0.2)}) .. ({f2(xg)},{f2(ym)}) .. controls ({f2(xg)},{f2(ym - 0.2)}) and ({f2(xg + 0.1)},{f2(ym - 0.2)}) .. ({f2(xg + 0.2)},{f2(ym)});")
    for x in (xb1, xb2):
        t.append(rf"\draw[otInk, line width=0.9pt, fill=white] ({f2(x - 0.16)},{f2(ym - 0.45)}) rectangle ({f2(x + 0.16)},{f2(ym + 0.45)});")
    noeud(t, xb1, yh)
    noeud(t, xb1, yb)
    etiq(t, xg - 0.48, ym + 0.05, r"secteur", ancre="east", coul=GRIS, police=PETIT)
    return xg, xb1, xb2, yh, yb, ym


def ex2_corrige(qn):
    t = debut()
    if qn == 1:
        xg, xb1, xb2, yh, yb, ym = schema_derivation(t)
        etiq(t, xb1 + 0.28, ym + 0.2, r"gaufrier", ancre="west", police=PETIT)
        etiq(t, xb2 + 0.28, ym + 0.2, r"machine à café", ancre="west", police=PETIT)
        for x in (xb1, xb2):
            etiq(t, x + 0.28, ym - 0.2, rf"${U_SECTEUR}$ V", ancre="west", coul=TENSION, police=AFF)
        etiq(t, xg - 0.48, ym - 0.4, rf"${U_SECTEUR}$ V", ancre="east", coul=TENSION, police=AFF)
        legende(t, 0.2, -0.2, [(TENSION, rf"en dérivation, chaque appareil reçoit ${U_SECTEUR}$ V")], police=TXT)
    elif qn == 2:
        k = float(EX2_BARRE_CM)
        x0, y0 = 0.6, 2.2
        x1 = x0 + k * EX2_P_GAUFRIER
        x2 = x1 + k * EX2_P_CAFE
        t.append(rf"\draw[otInk, line width=0.8pt, fill=cPuiss!45] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y0 + 0.55)});")
        t.append(rf"\draw[otInk, line width=0.8pt, fill=cPuiss!20] ({f2(x1)},{f2(y0)}) rectangle ({f2(x2)},{f2(y0 + 0.55)});")
        etiq(t, (x0 + x1) / 2, y0 + 0.65, rf"gaufrier : ${dec(EX2_P_GAUFRIER, 0)}$ W", ancre="south", police=PETIT)
        etiq(t, (x1 + x2) / 2, y0 + 0.65, rf"café : ${dec(EX2_P_CAFE, 0)}$ W", ancre="south", police=PETIT)
        t.append(rf"\draw[{PUISS}, line width=0.9pt, decorate, decoration={{brace, amplitude=5pt, mirror}}] ({f2(x0)},{f2(y0 - 0.12)}) -- ({f2(x2)},{f2(y0 - 0.12)});")
        etiq(t, (x0 + x2) / 2, y0 - 0.32, rf"en tout : $P = {dec(EX2_P, 0)}$ W", ancre="north", coul=PUISS, police=TXT)
        t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},0.95) -- ({f2(x0 + 1)},0.95) ({f2(x0)},0.87) -- ({f2(x0)},1.03) ({f2(x0 + 1)},0.87) -- ({f2(x0 + 1)},1.03);")
        etiq(t, x0 + 1.15, 0.95, rf"$1$ cm pour ${int(1 / EX2_BARRE_CM)}$ W", ancre="west", police=PETIT)
        legende(t, 0.3, 0.45, [(COURANT_TXT, rf"$I = {dec(EX2_P, 0)} \div {U_SECTEUR} \approx {dec(EX2_I, 1)}$ A")], police=TXT)
    elif qn == 3:
        bas = chaine(t, 2.4, 2.7, 3.6, [(rf"$U = {U_SECTEUR}$ V", TENSION),
                                        (rf"$\times\, I_{{\max}} = {EX2_I_MAX}$ A", COURANT),
                                        (rf"$P_{{\max}} = {dec(EX2_P_MAX, 0)}$ W", PUISS)])
        legende(t, 0.3, bas - 0.3, [("otInk", rf"${U_SECTEUR} \times {EX2_I_MAX} = {dec(EX2_P_MAX, 0)}$ W")], police=TXT)
    else:
        imax, angle = EX2_CADRAN
        cx, cy, r = 3.2, 0.9, 2.3

        def pos(i, rr):
            import math
            a = math.radians(180 - float(F(i) / imax) * angle)
            return cx + rr * math.cos(a), cy + rr * math.sin(a)

        import math
        a16 = 180 - float(F(EX2_I_MAX) / imax) * angle
        t.append(rf"\fill[cDanger!30] ({f2(pos(EX2_I_MAX, r)[0])},{f2(pos(EX2_I_MAX, r)[1])}) arc[start angle={a16:.3f}, end angle=0, radius={r}] -- ({f2(cx + r - 0.45)},{f2(cy)}) arc[start angle=0, end angle={a16:.3f}, radius={f2(r - 0.45)}] -- cycle;")
        t.append(rf"\draw[otInk, line width=1pt] ({f2(cx - r)},{f2(cy)}) arc[start angle=180, end angle=0, radius={r}];")
        for i in range(0, int(imax) + 1, 2):
            xa, ya = pos(i, r)
            xb, yb = pos(i, r - (0.3 if i % 4 == 0 else 0.18))
            t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")
            if i % 4 == 0:
                xl, yl = pos(i, r + 0.28)
                etiq(t, xl, yl, rf"${i}$", police=PETIT)
        xn, yn = pos(EX2_I2, r - 0.12)
        t.append(rf"\draw[{COURANT}, line width=1.6pt, -{{Stealth[length=2.6mm]}}] ({f2(cx)},{f2(cy)}) -- ({f2(xn)},{f2(yn)});")
        t.append(rf"\fill[otInk] ({f2(cx)},{f2(cy)}) circle (0.08);")
        etiq(t, cx, cy - 0.18, r"intensité dans le câble (A)", ancre="north", coul=GRIS, police=PETIT)
        legende(t, 5.85, 2.75, [(COURANT_TXT, rf"$I' \approx {dec(EX2_I2, 1)}$ A"), ("cDanger", rf"plus que ${EX2_I_MAX}$ A"),
                                (PUISS, rf"${dec(EX2_P2, 0)}$ W $>$ ${dec(EX2_P_MAX, 0)}$ W")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la recharge d'une voiture électrique
# ---------------------------------------------------------------------------
def voiture(t, x, y, s=1.0):
    """Voiture vue de profil : caisse, vitres, roues ; (x, y) = bas gauche de la caisse."""
    t.append(rf"\draw[otInk, line width=0.9pt, fill=cVoiture!55, rounded corners=6pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y + 0.55 * s)}) -- ({f2(x + 0.7 * s)},{f2(y + 0.65 * s)}) -- ({f2(x + 1.3 * s)},{f2(y + 1.15 * s)}) -- ({f2(x + 2.7 * s)},{f2(y + 1.15 * s)}) -- ({f2(x + 3.3 * s)},{f2(y + 0.65 * s)}) -- ({f2(x + 3.8 * s)},{f2(y + 0.55 * s)}) -- ({f2(x + 3.8 * s)},{f2(y)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otSky] ({f2(x + 1.45 * s)},{f2(y + 0.7 * s)}) -- ({f2(x + 1.5 * s)},{f2(y + 1.02 * s)}) -- ({f2(x + 1.95 * s)},{f2(y + 1.02 * s)}) -- ({f2(x + 1.95 * s)},{f2(y + 0.7 * s)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otSky] ({f2(x + 2.1 * s)},{f2(y + 0.7 * s)}) -- ({f2(x + 2.1 * s)},{f2(y + 1.02 * s)}) -- ({f2(x + 2.6 * s)},{f2(y + 1.02 * s)}) -- ({f2(x + 3.0 * s)},{f2(y + 0.7 * s)}) -- cycle;")
    for xr in (x + 0.85 * s, x + 2.95 * s):
        t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!80] ({f2(xr)},{f2(y)}) circle ({f2(0.32 * s)});")
        t.append(rf"\fill[otInk!20] ({f2(xr)},{f2(y)}) circle ({f2(0.13 * s)});")


def jauge_icone(t, x, y, pourcent, larg=1.1, haut=0.45):
    """Petite batterie de tableau de bord remplie à pourcent %."""
    t.append(rf"\draw[otInk, line width=0.8pt, fill=white, rounded corners=1.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    t.append(rf"\fill[otInk] ({f2(x + larg)},{f2(y + haut * 0.3)}) rectangle ({f2(x + larg + 0.08)},{f2(y + haut * 0.7)});")
    t.append(rf"\fill[otGreen] ({f2(x + 0.06)},{f2(y + 0.06)}) rectangle ({f2(x + 0.06 + (larg - 0.12) * pourcent / 100)},{f2(y + haut - 0.06)});")


def ex3_enonce():
    t = debut()
    t.append(r"\fill[cMur] (0,0.2) rectangle (3.0,3.6);")
    t.append(r"\draw[otInk!60, line width=0.9pt] (3.0,0.2) -- (3.0,3.6);")
    t.append(r"\draw[otInk!60, line width=1pt] (0,0.2) -- (8.6,0.2);")
    prise_murale(t, 0.75, 1.3)
    etiq(t, 0.75, 0.9, r"prise", ancre="north", police=PETIT)
    etiq(t, 0.75, 0.55, r"domestique", ancre="north", police=PETIT)
    t.append(r"\draw[otInk, line width=0.9pt, fill=otInk!12, rounded corners=4pt] (1.65,1.6) rectangle (2.55,2.8);")
    t.append(r"\draw[otInk!70, line width=0.7pt, fill=otGreen!40] (1.85,2.3) rectangle (2.35,2.6);")
    t.append(r"\draw[otInk, line width=1.1pt] (2.1,1.6) .. controls (2.1,1.0) and (3.6,1.0) .. (4.05,1.1);")
    etiq(t, 2.1, 3.2, r"borne", ancre="south", police=PETIT)
    etiq(t, 2.1, 2.88, r"murale", ancre="south", police=PETIT)
    voiture(t, 4.0, 0.62, s=1.12)
    jauge_icone(t, 6.0, 2.35, EX3_DEPART)
    etiq(t, 5.9, 2.575, rf"batterie : ${EX3_DEPART}$ \%", ancre="east", coul=ENERGIE, police=PETIT)
    legende(t, 3.35, 3.85, [(GRIS, rf"prise : ${U_SECTEUR}$ V, ${EX3_I_PRISE}$ A"), (GRIS, rf"borne : ${U_SECTEUR}$ V, ${EX3_I_BORNE}$ A")], police=PETIT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        for x, nom, i_, p_, txt_kw in ((2.1, r"prise domestique", EX3_I_PRISE, EX3_P_PRISE, rf"$= {dec(F(EX3_P_PRISE, 1000), 1)}$ kW"),
                                        (6.6, r"borne murale", EX3_I_BORNE, EX3_P_BORNE, rf"$\approx {dec(F(EX3_P_BORNE, 1000), 1)}$ kW")):
            etiq(t, x, 3.2, nom, ancre="south", coul=GRIS, police=PETIT)
            bas = chaine(t, x, 2.75, 3.3, [(rf"$U = {U_SECTEUR}$ V", TENSION), (rf"$\times\, I = {i_}$ A", COURANT),
                                           (rf"$P = {dec(p_, 0)}$ W", PUISS)])
            etiq(t, x, bas - 0.15, txt_kw, ancre="north", coul=PUISS, police=TXT)
    elif qn == 2:
        k = float(EX3_JAUGE_CM)
        x0, y0, h = 0.8, 1.6, 0.8
        xa, xb = x0 + k * EX3_DEPART, x0 + k * EX3_ARRIVEE
        t.append(rf"\fill[fDeja] ({f2(x0)},{f2(y0)}) rectangle ({f2(xa)},{f2(y0 + h)});")
        t.append(rf"\fill[fCharge] ({f2(xa)},{f2(y0)}) rectangle ({f2(xb)},{f2(y0 + h)});")
        t.append(rf"\draw[otInk, line width=1pt, rounded corners=2pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + 100 * k)},{f2(y0 + h)});")
        t.append(rf"\fill[otInk] ({f2(x0 + 100 * k)},{f2(y0 + 0.25)}) rectangle ({f2(x0 + 100 * k + 0.15)},{f2(y0 + h - 0.25)});")
        for p in range(10, 100, 10):
            t.append(rf"\draw[otInk!55, line width=0.5pt] ({f2(x0 + k * p)},{f2(y0)}) -- ({f2(x0 + k * p)},{f2(y0 + h)});")
        for p in (0, 20, 40, 60, 80, 100):
            etiq(t, x0 + k * p, y0 - 0.08, rf"${p}$ \%", ancre="north", police=PETIT)
        etiq(t, x0 + 50 * k, y0 + h + 0.1, rf"capacité : ${EX3_CAPACITE}$ kWh", ancre="south", coul=GRIS, police=PETIT)
        t.append(rf"\draw[{ENERGIE}, line width=0.9pt, decorate, decoration={{brace, amplitude=5pt, mirror}}] ({f2(xa)},{f2(y0 - 0.55)}) -- ({f2(xb)},{f2(y0 - 0.55)});")
        etiq(t, (xa + xb) / 2, y0 - 0.75, rf"à recharger : ${EX3_ARRIVEE - EX3_DEPART}$ \% de ${EX3_CAPACITE}$ kWh", ancre="north", coul=ENERGIE, police=TXT)
        etiq(t, (xa + xb) / 2, y0 - 1.3, rf"$E = {dec(EX3_E, 1)}$ kWh", ancre="north", coul=ENERGIE, police=AFF)
    elif qn == 3:
        k = float(EX3_FRISE_CM)
        x0, ya = 0.9, 0.9

        def xh(h):                       # heure de la journée → abscisse (22 h en x0)
            return x0 + k * ((h - EX3_HC_DEBUT) % 24)

        t.append(rf"\fill[otNavy!10] ({f2(xh(EX3_HC_DEBUT))},{f2(ya)}) rectangle ({f2(xh(EX3_HC_FIN))},{f2(ya + 2.6)});")
        etiq(t, (xh(EX3_HC_DEBUT) + xh(EX3_HC_FIN)) / 2, ya + 2.65, rf"heures creuses : ${EX3_HC}$ h", ancre="south", coul=GRIS, police=PETIT)
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({f2(x0)},{f2(ya)}) -- ({f2(x0 + k * 14 + 0.35)},{f2(ya)});")
        for h in range(0, 15, 2):
            xx = x0 + k * h
            t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xx)},{f2(ya - 0.08)}) -- ({f2(xx)},{f2(ya + 0.08)});")
            etiq(t, xx, ya - 0.14, rf"${(EX3_HC_DEBUT + h) % 24}$ h", ancre="north", police=PETIT)
        for yb, duree, coul, nom in ((ya + 1.55, EX3_T_BORNE, "otGreen", rf"borne : ${dec(EX3_T_BORNE, 1)}$ h"),
                                     (ya + 0.55, EX3_T_PRISE, "cDanger", rf"prise : ${dec(EX3_T_PRISE, 1)}$ h")):
            t.append(rf"\draw[otInk, line width=0.8pt, fill={coul}!55] ({f2(x0)},{f2(yb)}) rectangle ({f2(x0 + k * float(duree))},{f2(yb + 0.42)});")
            etiq(t, x0 + k * float(duree) + 0.1, yb + 0.21, nom, ancre="west", police=PETIT)
    else:
        y0 = 3.4
        boite(t, 1.3, y0, 2.4, rf"$E = {dec(EX3_E, 1)}$ kWh", coul=ENERGIE)
        fleche(t, 2.65, y0, 5.75, y0, COUT, 1.2)
        etiq(t, 4.2, y0 + 0.1, rf"$\times\ {dec(EX3_PRIX, 2)}$ € par kWh", ancre="south", coul=COUT, police=TXT)
        boite(t, 7.15, y0, 2.5, rf"coût $\approx {dec(EX3_COUT, 2)}$ €", coul=COUT)
        legende(t, 0.3, y0 - 0.55, [(COUT, rf"${dec(EX3_E, 1)} \times {dec(EX3_PRIX, 2)} = {dec(EX3_COUT, 3)}$ €")], police=TXT)
        xa, xb, xc, xd, yh = 1.4, 4.3, 5.6, 6.9, 1.85
        for j_, (nom, a, b) in enumerate(((r"énergie (kWh)", rf"${EX3_CONSO}$", rf"${dec(EX3_E, 1)}$"),
                                          (r"distance (km)", r"$100$", rf"${dec(EX3_D, 0)}$"))):
            y = yh - 0.65 * j_
            etiq(t, (xa + xb) / 2, y, nom, police=PETIT)
            etiq(t, (xb + xc) / 2, y, a, police=TXT)
            etiq(t, (xc + xd) / 2, y, b, police=TXT, coul=ENERGIE if j_ == 0 else "otInk")
        t.append(rf"\draw[otInk!70, line width=0.7pt] ({f2(xa)},{f2(yh + 0.33)}) rectangle ({f2(xd)},{f2(yh - 0.98)});")
        t.append(rf"\draw[otInk!70, line width=0.7pt] ({f2(xa)},{f2(yh - 0.325)}) -- ({f2(xd)},{f2(yh - 0.325)}) ({f2(xb)},{f2(yh + 0.33)}) -- ({f2(xb)},{f2(yh - 0.98)}) ({f2(xc)},{f2(yh + 0.33)}) -- ({f2(xc)},{f2(yh - 0.98)});")
        t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2((xb + xc) / 2)},{f2(yh - 1.1)}) to[bend right=40] ({f2((xc + xd) / 2)},{f2(yh - 1.1)});")
        etiq(t, xd + 0.15, yh - 1.1, rf"$\times\ {dec(EX3_COEF, 2)}$", ancre="west", police=TXT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Puissance et énergie};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"L’appareil à raclette", r"La multiprise de la buvette", r"Type brevet : la voiture électrique"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    prise_murale(t, 7.55, 4.55, r=0.42)
    t.append(r"\fill[otOrange] (7.0,3.95) -- (6.72,3.35) -- (6.92,3.35) -- (6.75,2.85) -- (7.15,3.5) -- (6.95,3.5) -- (7.15,3.95) -- cycle;")
    return fin(t)


FIGURES = {
    "appareil-a-raclette-et-sa-plaque-signaletique": ex1_enonce(),
    "valeurs-nominales-230-v-et-1-200-w": ex1_corrige(1),
    "intensite-du-courant-5-2-a": ex1_corrige(2),
    "energie-de-la-soiree-3-kwh": ex1_corrige(3),
    "cout-de-la-soiree-raclette": ex1_corrige(4),
    "multiprise-de-la-buvette": ex2_enonce(),
    "appareils-branches-en-derivation": ex2_corrige(1),
    "puissance-totale-et-intensite": ex2_corrige(2),
    "puissance-maximale-de-la-multiprise": ex2_corrige(3),
    "multiprise-en-surcharge": ex2_corrige(4),
    "recharge-de-la-voiture-electrique": ex3_enonce(),
    "puissance-de-la-prise-et-de-la-borne": ex3_corrige(1),
    "batterie-de-20-a-80-pour-cent": ex3_corrige(2),
    "duree-de-recharge-pendant-la-nuit": ex3_corrige(3),
    "cout-et-autonomie-de-la-recharge": ex3_corrige(4),
    "carte-exercices-puissance-et-energie": carte(),
}
