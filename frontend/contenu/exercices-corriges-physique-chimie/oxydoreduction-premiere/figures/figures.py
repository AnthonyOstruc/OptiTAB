# -*- coding: utf-8 -*-
"""Figures de la page « Oxydoréduction : exercices corrigés (Première) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/oxydoreduction-premiere --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et relit les dessins : demi-équations et équations
équilibrées (éléments et charge), électrons échangés, sens des transferts
(métal → métal, ions → solution), gaz dense recueilli par le fond du flacon,
verrerie du titrage, couleurs des solutions, barres à la même échelle.

La page a 4 exercices : ex1_* (l'argenterie noircie), ex2_* (l'eau-forte du
graveur), ex3_* (le dichlore de Scheele) et ex4_* (type bac : l'iode du sel de
table).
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
\definecolor{cAlu}{HTML}{CBD3DC}
\definecolor{cArgent}{HTML}{9AA4B1}
\definecolor{cNoirci}{HTML}{2E2A26}
\definecolor{cCuivre}{HTML}{C0662B}
\definecolor{cVernis}{HTML}{5A3A22}
\definecolor{cBleuCu}{HTML}{2F8FD8}
\definecolor{cRoux}{HTML}{A8481A}
\definecolor{cManganese}{HTML}{2B2B2B}
\definecolor{cChlore}{HTML}{B5C334}
\definecolor{cIode}{HTML}{A8641E}
\definecolor{cJaunePale}{HTML}{E9CF6A}
\definecolor{cBleuNoir}{HTML}{1F2B63}
"""


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
M_AG, M_S, M_AL = F(1079, 10), F(321, 10), F(270, 10)          # g/mol
M_CU, M_MN, M_O, M_I = F(635, 10), F(549, 10), F(160, 10), F(1269, 10)
VM = F(240, 10)                                                # volume molaire (L/mol)
EX1_M = F(124, 10)                                             # sulfure d'argent de la couche noire (mg)
EX2_S, EX2_P, EX2_RHO = F(420, 100), F(150, 1000), F(896, 100)  # cm², mm, g/cm³
EX3_M, EX3_C, EX3_V = F(261, 100), F(100, 10), F(250, 10)      # g de MnO₂ ; mol/L ; mL d'acide
EX4_SEL, EX4_C, EX4_VE = F(500, 10), F(500, 100) / 1000, F(136, 10)   # g de sel ; mol/L ; mL
EX4_OMS = (20, 40)                                             # mg d'iode par kg de sel

# Grandeurs calculées, comme dans la page (valeurs arrondies reprises d'une étape à l'autre)
M_AG2S = 2 * M_AG + M_S                                        # 247,9 g/mol
EX1_N = EX1_M / 1000 / M_AG2S                                  # 5,00 × 10⁻⁵ mol
EX1_N_AL = F(2, 3) * F(500, 100) / 10 ** 5                     # 3,33 × 10⁻⁵ mol
EX1_M_AL = F(333, 100) / 10 ** 5 * M_AL * 1000                 # 0,90 mg
EX1_N_AG = 2 * F(500, 100) / 10 ** 5                           # 1,00 × 10⁻⁴ mol
EX1_M_AG = EX1_N_AG * M_AG * 1000                              # 10,8 mg
EX2_VOL = EX2_S * EX2_P / 10                                   # 0,0630 cm³
EX2_MASSE = EX2_RHO * EX2_VOL                                  # 0,564 g
EX2_N = F(564, 1000) / M_CU                                    # 8,88 × 10⁻³ mol
EX2_N_NO = F(2, 3) * F(888, 100) / 10 ** 3                     # 5,92 × 10⁻³ mol
EX2_V_NO = EX2_N_NO * VM                                       # 0,142 L
M_MNO2 = M_MN + 2 * M_O                                        # 86,9 g/mol
EX3_N = EX3_M / M_MNO2                                         # 3,00 × 10⁻² mol
EX3_NH = EX3_C * EX3_V / 1000                                  # 0,250 mol (H⁺ et Cl⁻)
EX3_X = F(300, 100) / 10 ** 2                                  # x_max = 3,00 × 10⁻² mol
EX3_QUOTIENTS = (EX3_X, EX3_NH / 4, EX3_NH / 2)                # MnO₂, H⁺, Cl⁻
EX3_FINAL = (0, EX3_NH - 4 * EX3_X, EX3_NH - 2 * EX3_X, EX3_X, EX3_X)   # MnO₂, H⁺, Cl⁻, Mn²⁺, Cl₂
EX3_V_CL2 = EX3_X * VM                                         # 0,720 L
EX4_N_S = EX4_C * EX4_VE / 1000                                # 6,80 × 10⁻⁵ mol
EX4_N_I2 = EX4_N_S / 2                                         # 3,40 × 10⁻⁵ mol
EX4_N_IO3 = EX4_N_I2 / 3                                       # 1,133 × 10⁻⁵ mol
EX4_M_I = F(1133, 1000) / 10 ** 5 * M_I * 1000                 # 1,438 mg
EX4_TENEUR = F(1438, 1000) * 1000 / EX4_SEL                    # 28,8 mg/kg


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


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9, pointe=FLECHE):
    t.append(rf"\draw[{coul}, line width={epais}pt, {pointe}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def renvoi(t, a, b, texte, ancre, coul=GRIS, police=PETIT, extra=""):
    """Trait de rappel de a (le texte) vers b (l'objet désigné), terminé par un point."""
    trait(t, a, b, coul, 0.6)
    t.append(rf"\fill[{coul}] ({f2(b[0])},{f2(b[1])}) circle (0.04);")
    etiq(t, a[0], a[1], texte, ancre=ancre, coul="otInk", police=police, extra=extra)


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def plein(t, a, b, coul):
    t.append(rf"\fill[{coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def rond(t, x, y, r, coul, bord="otInk!60", texte=None, police=PETIT, coul_texte="otInk"):
    t.append(rf"\draw[{bord}, line width=0.6pt, fill={coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    if texte:
        etiq(t, x, y, texte, coul=coul_texte, police=police)


def boite(t, c, w, h, texte, coul, police=TXT):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill={coul}!8, rounded corners=4pt] ({f2(c[0] - w / 2)},{f2(c[1] - h / 2)}) rectangle "
             rf"({f2(c[0] + w / 2)},{f2(c[1] + h / 2)});")
    etiq(t, c[0], c[1], texte, coul="otInk", police=police)


def chaine(t, boites, operations, coul, w=5.4, h=0.62, pas=1.3, x0=0.0):
    """Calcul en chaîne, de haut en bas : une boîte par grandeur, une flèche par opération (écrite à droite de la flèche)."""
    y0 = (len(boites) - 1) * pas
    for i, texte in enumerate(boites):
        boite(t, (x0 + w / 2, y0 - i * pas), w, h, texte, coul)
    xf = x0 + 0.6
    for i, op in enumerate(operations):
        ya, yb = y0 - i * pas - h / 2 - 0.06, y0 - (i + 1) * pas + h / 2 + 0.06
        fleche(t, (xf, ya), (xf, yb), VERT, 1.0)
        etiq(t, xf + 0.16, (ya + yb) / 2, op, ancre="west", coul=VERT, police=PETIT)


def axe_barres(t, vmax, pas, k, nom, d, largeur):
    """Axe vertical d'un diagramme en barres : graduations de 0 à vmax, k cm par unité."""
    v = F(0)
    while v <= vmax:
        trait(t, (-0.08, float(v) * k), (0, float(v) * k), GRIS, 0.7)
        etiq(t, -0.12, float(v) * k, grad(v, d), ancre="east", coul=GRIS, police=PETIT)
        v += pas
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(float(vmax) * k + 0.35)});")
    trait(t, (0, 0), (largeur, 0), GRIS, 0.7)
    etiq(t, 0.1, float(vmax) * k + 0.35, nom, ancre="west", coul=GRIS, police=PETIT)


def barre(t, x, w, v, k, coul):
    rect(t, (x - w / 2, 0), (x + w / 2, float(v) * k), coul, bord="otInk!70", epais=0.6)


def rangee(t, x, y, termes, police=GRAND):
    """Équation écrite terme à terme, sur une même ligne de base : termes = [(nom, texte), …] ; chaque terme est un nœud nommé."""
    prec = None
    for nom, texte in termes:
        pos = f"({f2(x)},{f2(y)})" if prec is None else f"({prec}.base east)"
        t.append(rf"\node[anchor=base west, inner sep=0.6pt, font={police}] ({nom}) at {pos} {{{texte}}};")
        prec = nom


def sous(t, nom, texte, coul=VERT, police=PETIT, dy=0.08):
    """Étiquette sous le terme nommé (centrée)."""
    t.append(rf"\node[anchor=north, text={coul}, font={police}, inner sep=1pt] at ([yshift=-{dy}cm]{nom}.south) {{{texte}}};")


def sur(t, nom, texte, coul=VERT, police=PETIT, dy=0.08):
    """Étiquette au-dessus du terme nommé (centrée)."""
    t.append(rf"\node[anchor=south, text={coul}, font={police}, inner sep=1pt] at ([yshift={dy}cm]{nom}.north) {{{texte}}};")


# ---------------------------------------------------------------------------
# Exercice 1 : l'argenterie noircie
# ---------------------------------------------------------------------------
EAU = "otNavy!8"                               # eau et solutions incolores
BAC1 = dict(l=5.7, h=2.6, eau=2.05, feuille=(0.04, 0.14), contact=2.15)     # la feuille tapisse le fond du bac
MANCHE = 3.1                                    # le bout du manche touche la feuille en x = contact + MANCHE


def cuillere(t, xc, yb):
    """Cuillère posée : elle touche la feuille par le fond du cuilleron (xc, yb) et par le bout du manche ;
    le manche descend du bord du cuilleron jusqu'à la feuille ; surface supérieure noircie."""
    xm = xc + MANCHE
    bas = (f"({f2(xc - 1.5)},{f2(yb + 0.75)}) .. controls ({f2(xc - 1.2)},{f2(yb + 0.05)}) and ({f2(xc - 0.5)},{f2(yb)}) .. ({f2(xc)},{f2(yb)}) "
           f".. controls ({f2(xc + 0.5)},{f2(yb)}) and ({f2(xc + 1.2)},{f2(yb + 0.05)}) .. ({f2(xc + 1.5)},{f2(yb + 0.75)})")
    haut = (f"({f2(xc + 1.5)},{f2(yb + 0.93)}) .. controls ({f2(xc + 1.15)},{f2(yb + 0.24)}) and ({f2(xc + 0.5)},{f2(yb + 0.18)}) .. ({f2(xc)},{f2(yb + 0.18)}) "
            f".. controls ({f2(xc - 0.5)},{f2(yb + 0.18)}) and ({f2(xc - 1.15)},{f2(yb + 0.24)}) .. ({f2(xc - 1.5)},{f2(yb + 0.93)})")
    t.append(rf"\draw[otInk!70, line width=0.7pt, fill=cArgent] {bas} -- ({f2(xm)},{f2(yb)}) "
             rf"-- ({f2(xm + 0.08)},{f2(yb + 0.18)}) -- {haut} -- cycle;")
    t.append(rf"\draw[cNoirci, line width=2.2pt, line cap=round] {haut};")
    t.append(rf"\draw[cNoirci, line width=2.2pt, line cap=round] ({f2(xc + 1.5)},{f2(yb + 0.93)}) -- ({f2(xm + 0.08)},{f2(yb + 0.18)});")


def point_manche(xc, yb, s):
    """Point au milieu de l'épaisseur du manche, à la fraction s (0 = bord du cuilleron, 1 = bout posé)."""
    xm = xc + MANCHE
    xb, yb_ = xc + 1.5 + s * (xm - xc - 1.5), yb + 0.75 * (1 - s)
    xh, yh = xc + 1.5 + s * (xm + 0.08 - xc - 1.5), yb + 0.93 + s * (0.18 - 0.93)
    return ((xb + xh) / 2, (yb_ + yh) / 2)


def ex1_enonce():
    t = debut()
    b = BAC1
    plein(t, (0.06, 0.06), (b["l"] - 0.06, b["eau"]), EAU)
    t.append(rf"\draw[otInk!80, line width=1.0pt] (0,{f2(b['h'])}) -- (0,0) -- ({f2(b['l'])},0) -- ({f2(b['l'])},{f2(b['h'])});")
    rect(t, (0.06, b["feuille"][0]), (b["l"] - 0.06, b["feuille"][1]), "cAlu", bord="otInk!60", epais=0.6)
    cuillere(t, b["contact"], b["feuille"][1])
    for x in (0.5, 1.0, 4.8, 5.3):                  # l'eau très chaude fume
        t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x)},{f2(b['eau'] + 0.12)}) .. controls ({f2(x - 0.15)},{f2(b['eau'] + 0.32)}) and "
                 rf"({f2(x + 0.15)},{f2(b['eau'] + 0.42)}) .. ({f2(x)},{f2(b['eau'] + 0.62)});")
    renvoi(t, (b["l"] + 0.35, 0.1), (b["l"] - 0.2, sum(b["feuille"]) / 2), "feuille d’aluminium", "west")
    renvoi(t, (b["l"] + 0.35, 1.06), point_manche(b["contact"], b["feuille"][1], 0.55), r"cuillère en argent\\noircie", "west", extra=", align=left")
    etiq(t, b["l"] / 2, 1.72, r"eau très chaude et\\bicarbonate de sodium", ancre="center", coul=NAVY, police=PETIT, extra=", align=center")
    renvoi(t, (b["l"] + 0.35, 2.35), (b["l"], 2.35), "bac en plastique", "west")
    return fin(t)


def ex1_ag2s():
    t = debut()
    rangee(t, 0.2, 1.55, [("a", r"$\mathrm{Ag_2S}$"), ("p1", r"$\;+\;$"), ("e", r"$\mathrm{2\,e^-}$"), ("eg", r"$\;=\;$"),
                          ("b", r"$\mathrm{2\,Ag}$"), ("p2", r"$\;+\;$"), ("s", r"$\mathrm{S^{2-}}$")])
    sous(t, "a", "oxydant")
    sous(t, "b", "réducteur", coul=GRIS)
    t.append(rf"\draw[{VERT}, line width=0.9pt, {PETITE}] ([yshift=0.05cm]e.north) to[bend right=50] ([yshift=0.05cm]a.north);")
    t.append(rf"\node[anchor=south, text={VERT}, font={PETIT}, inner sep=1pt] at ([yshift=0.42cm]p1.north) {{capte $2$ électrons}};")
    etiq(t, 6.0, 2.75, "de chaque côté :", ancre="west", coul=GRIS, police=PETIT)
    for texte, y in ((r"argent : $2 = 2$", 2.2), (r"soufre : $1 = 1$", 1.5), (r"charge : $0 - 2 = -2$", 0.8)):
        boite(t, (7.4, y), 2.8, 0.56, texte, VERT, police=PETIT)
    return fin(t)


def ex1_alu():
    t = debut()
    plein(t, (0, 0.6), (8.2, 3.0), EAU)
    rect(t, (0, 0), (8.2, 0.6), "cAlu", bord="otInk!60", epais=0.6)
    etiq(t, 0.15, 0.3, "feuille d’aluminium", ancre="west", police=PETIT)
    rond(t, 3.4, 0.82, 0.22, "cAlu", texte=r"$\mathrm{Al}$")
    fleche(t, (3.4, 1.08), (3.4, 1.86), "otInk!70", 0.9)
    rond(t, 3.4, 2.2, 0.32, "otNavy!25", texte=r"$\mathrm{Al^{3+}}$")
    etiq(t, 3.8, 2.2, "passe dans l’eau", ancre="west", coul=GRIS, police=PETIT)
    for k, y in enumerate((0.42, 0.3, 0.18)):     # les 3 électrons restent dans le métal et s'éloignent
        fleche(t, (3.7 + 0.12 * k, y), (5.0 + 0.12 * k, y), VERT, 0.8, PETITE)
    etiq(t, 5.3, 0.3, r"$\mathrm{3\,e^-}$, vers la cuillère", ancre="west", coul=VERT, police=PETIT)
    rangee(t, 0.15, 3.35, [("a", r"$\mathrm{Al}$"), ("f", r"$\;\longrightarrow\;$"), ("b", r"$\mathrm{Al^{3+}}$"), ("p", r"$\;+\;$"),
                            ("e", r"$\mathrm{3\,e^-}$")], police=TXT)
    etiq(t, 0.15, 2.72, r"oxydation : le réducteur cède $3$ électrons", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


CONTACT4 = dict(l=8.0, eau=3.4, feuille=0.7, xc=4.0)


def ex1_contact():
    t = debut()
    c = CONTACT4
    plein(t, (0, c["feuille"]), (c["l"], c["eau"]), EAU)
    rect(t, (0, 0), (c["l"], c["feuille"]), "cAlu", bord="otInk!60", epais=0.6)
    xc, yb = c["xc"], c["feuille"]
    bas = (f"({f2(xc - 2.0)},{f2(yb + 1.0)}) .. controls ({f2(xc - 1.5)},{f2(yb)}) and ({f2(xc - 0.6)},{f2(yb)}) .. ({f2(xc)},{f2(yb)}) "
           f".. controls ({f2(xc + 0.6)},{f2(yb)}) and ({f2(xc + 1.5)},{f2(yb)}) .. ({f2(xc + 2.0)},{f2(yb + 1.0)})")
    haut = (f"({f2(xc + 2.0)},{f2(yb + 1.45)}) .. controls ({f2(xc + 1.5)},{f2(yb + 0.45)}) and ({f2(xc + 0.6)},{f2(yb + 0.45)}) .. ({f2(xc)},{f2(yb + 0.45)}) "
            f".. controls ({f2(xc - 0.6)},{f2(yb + 0.45)}) and ({f2(xc - 1.5)},{f2(yb + 0.45)}) .. ({f2(xc - 2.0)},{f2(yb + 1.45)})")
    t.append(rf"\draw[otInk!70, line width=0.7pt, fill=cArgent] {bas} -- {haut} -- cycle;")
    t.append(rf"\draw[cNoirci, line width=3pt, line cap=round] {haut};")
    etiq(t, c["l"] - 0.15, 0.35, "aluminium", ancre="east", police=PETIT)
    renvoi(t, (xc + 2.45, 1.25), (xc + 1.55, 1.2), "argent", "west")
    renvoi(t, (xc + 2.45, 2.2), (xc + 1.75, 1.75), r"couche noire :\\$\mathrm{Ag_2S}$", "west", extra=", align=left")
    # électrons : dans l'aluminium jusqu'au contact, puis à travers l'argent jusqu'à la couche noire
    fleche(t, (0.5, 0.25), (xc - 0.25, 0.25), VERT, 1.1)
    etiq(t, 1.9, 0.29, r"$\mathrm{6\,e^-}$", ancre="south", coul=VERT, police=PETIT)
    fleche(t, (xc - 0.1, 0.25), (xc - 0.1, yb + 0.3), VERT, 1.1, PETITE)
    t.append(rf"\draw[{VERT}, line width=1.1pt, {PETITE}] ({f2(xc - 0.1)},{f2(yb + 0.3)}) .. controls ({f2(xc + 0.7)},{f2(yb + 0.24)}) and "
             rf"({f2(xc + 1.2)},{f2(yb + 0.4)}) .. ({f2(xc + 1.42)},{f2(yb + 0.6)});")
    # ions qui passent dans l'eau
    for x in (0.75, 1.65):
        fleche(t, (x, yb + 0.05), (x, yb + 0.55), "otInk!70", 0.8, PETITE)
        rond(t, x, yb + 0.9, 0.33, "otNavy!25", texte=r"$\mathrm{Al^{3+}}$")
    fleche(t, (xc + 1.25, yb + 0.78), (xc + 1.0, yb + 1.6), "otInk!70", 0.8, PETITE)
    rond(t, xc + 1.0, yb + 1.95, 0.33, "otMuted!30", texte=r"$\mathrm{S^{2-}}$")
    rangee(t, 0.15, 3.95, [("a1", r"$\mathrm{2\,Al \longrightarrow 2\,Al^{3+} + 6\,e^-}$")], police=TXT)
    rangee(t, 0.15, 4.5, [("a2", r"$\mathrm{3\,Ag_2S + 6\,e^- \longrightarrow 6\,Ag + 3\,S^{2-}}$")], police=TXT)
    t.append(rf"\node[anchor=base west, text={VERT}, font={PETIT}, inner sep=1pt] at ([xshift=0.3cm]a1.base east) {{oxydation}};")
    t.append(rf"\node[anchor=base west, text={VERT}, font={PETIT}, inner sep=1pt] at ([xshift=0.3cm]a2.base east) {{réduction}};")
    return fin(t)


def ex1_masses():
    t = debut()
    boite(t, (3.6, 3.9), 4.4, 0.62, r"$m(\mathrm{Ag_2S}) = 12{,}4$ mg", "otNavy")
    boite(t, (3.6, 2.6), 4.4, 0.62, r"$n \approx 5{,}00 \times 10^{-5}$ mol", "otNavy")
    fleche(t, (3.6, 3.53), (3.6, 2.97), VERT, 1.0)
    etiq(t, 3.76, 3.25, r"$\div\, M$, avec $M = 247{,}9$ g/mol", ancre="west", coul=VERT, police=PETIT)
    for x, xf, n_, m_, op1, op2 in ((1.6, 2.2, r"$n(\mathrm{Al}) \approx 3{,}33 \times 10^{-5}$ mol", r"$m(\mathrm{Al}) \approx 0{,}90$ mg", r"$\times\, \dfrac{2}{3}$",
                                     r"$\times\, 27{,}0$ g/mol"),
                                    (5.6, 5.0, r"$n(\mathrm{Ag}) = 1{,}00 \times 10^{-4}$ mol", r"$m(\mathrm{Ag}) \approx 10{,}8$ mg", r"$\times\, 2$",
                                     r"$\times\, 107{,}9$ g/mol")):
        boite(t, (x, 1.1), 3.7, 0.62, n_, "otNavy")
        boite(t, (x, -0.2), 3.7, 0.62, m_, VERT)
        fleche(t, (xf, 2.23), (xf, 1.47), VERT, 1.0)
        etiq(t, xf + (0.16 if x > 3.6 else -0.16), 1.85, op1, ancre="west" if x > 3.6 else "east", coul=VERT, police=PETIT)
        fleche(t, (x, 0.73), (x, 0.17), VERT, 1.0)
        etiq(t, x + 0.16, 0.45, op2, ancre="west", coul=VERT, police=PETIT)
    etiq(t, 1.6, -0.62, "aluminium consommé", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 5.6, -0.62, "argent reformé", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : l'eau-forte du graveur
# ---------------------------------------------------------------------------
CUVE2 = dict(l=6.0, h=2.9, acide=2.2, plaque=(0.5, 5.5, 0.04, 0.39, 0.54), traits=(1.5, 2.5, 3.5, 4.5), largeur=0.16)   # plaque posée au fond


def ex2_enonce():
    t = debut()
    c = CUVE2
    x0, x1, y0, y1, y2 = c["plaque"]
    plein(t, (0.06, 0.06), (c["l"] - 0.06, c["acide"]), EAU)
    t.append(rf"\draw[otInk!80, line width=1.0pt] (0,{f2(c['h'])}) -- (0,0) -- ({f2(c['l'])},0) -- ({f2(c['l'])},{f2(c['h'])});")
    rect(t, (x0, y0), (x1, y1), "cCuivre", bord="otInk!70", epais=0.6)
    bords = [x0] + [v for x in c["traits"] for v in (x, x + c["largeur"])] + [x1]
    for a, b in zip(bords[::2], bords[1::2]):
        rect(t, (a, y1), (b, y2), "cVernis", bord="otInk!70", epais=0.5)
    for k, x in enumerate(c["traits"]):
        xm = x + c["largeur"] / 2
        for j, (dy, r) in enumerate(((0.3, 0.045), (0.65, 0.055), (1.0, 0.065))):
            rond(t, xm + (0.06 if (j + k) % 2 else -0.06), y2 + dy, r, "white", bord="otInk!55")
    for x in (2.2, 3.1, 4.0):                      # au-dessus du liquide, le gaz devient roux
        t.append(rf"\draw[cRoux!75, line width=1.6pt, line cap=round] ({f2(x)},{f2(c['acide'] + 0.15)}) .. controls ({f2(x - 0.25)},{f2(c['acide'] + 0.4)}) and "
                 rf"({f2(x + 0.25)},{f2(c['acide'] + 0.55)}) .. ({f2(x - 0.05)},{f2(c['acide'] + 0.85)});")
    etiq(t, 0.2, 1.95, "acide nitrique dilué", ancre="west", coul=NAVY, police=PETIT)
    renvoi(t, (c["l"] + 0.45, 0.2), (x1 - 0.3, (y0 + y1) / 2), "plaque de cuivre", "west")
    renvoi(t, (c["l"] + 0.45, 0.75), (x1 - 0.3, (y1 + y2) / 2), "vernis", "west")
    renvoi(t, (c["l"] + 0.45, 1.4), (c["traits"][3] + c["largeur"] / 2 + 0.06, y2 + 0.65), r"bulles de\\gaz incolore", "west", extra=", align=left")
    renvoi(t, (c["l"] + 0.45, c["acide"] + 0.55), (4.1, c["acide"] + 0.55), r"le gaz roussit\\à l’air", "west", extra=", align=left")
    return fin(t)


def etapes_demi(t, lignes, x_eq=3.1, pas=1.0):
    """Construction d'une demi-équation, de haut en bas : (étape, équation) ; la ligne finale est encadrée."""
    n = len(lignes)
    for i, (etape, eq) in enumerate(lignes):
        y = (n - 1 - i) * pas
        etiq(t, 0, y, etape, ancre="west", coul=GRIS, police=PETIT, extra=", align=left")
        if i < n - 1:
            etiq(t, x_eq, y, eq, ancre="west", police=TXT)
            fleche(t, (x_eq - 0.2, y - 0.22), (x_eq - 0.2, y - pas + 0.22), GRIS, 0.7, PETITE)
        else:
            t.append(rf"\node[anchor=west, draw={VERT}, line width=0.9pt, rounded corners=4pt, inner sep=4pt, font={TXT}] at ({f2(x_eq - 0.12)},{f2(y)}) {{{eq}}};")


def ex2_nitrate():
    t = debut()
    v = r"\textcolor{otGreenDark}"
    etapes_demi(t, [(r"azote :\\$1 = 1$", r"$\mathrm{NO_3^-} \quad\cdots\quad \mathrm{NO}$"),
                    (r"oxygène :\\$+\,2\,\mathrm{H_2O}$ à droite", r"$\mathrm{NO_3^-} \quad\cdots\quad \mathrm{NO} + " + v + r"{\mathrm{2\,H_2O}}$"),
                    (r"hydrogène :\\$+\,4\,\mathrm{H^+}$ à gauche", r"$\mathrm{NO_3^-} + " + v + r"{\mathrm{4\,H^+}} \quad\cdots\quad \mathrm{NO + 2\,H_2O}$"),
                    (r"charge :\\$+\,3\,\mathrm{e^-}$ à gauche", r"$\mathrm{NO_3^- + 4\,H^+} + " + v + r"{\mathrm{3\,e^-}} = \mathrm{NO + 2\,H_2O}$")])
    etiq(t, 0, -0.75, r"charge : $-1 + 4 - 3 = 0$ à gauche, $0$ à droite", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def bilan(t, lignes, somme, x=0.0, pas=0.75):
    """Bilan des électrons : demi-équations multipliées (facteur, équation), trait, puis l'équation obtenue (une ou deux lignes)."""
    y = len(lignes) * pas + 0.35 + (len(somme) - 1) * 0.55
    for facteur, eq in lignes:
        etiq(t, x, y, facteur, ancre="west", coul=VERT, police=PETIT)
        etiq(t, x + 0.8, y, eq, ancre="west", police=TXT)
        y -= pas
    trait(t, (x + 0.8, y + pas / 2 - 0.02), (x + 7.4, y + pas / 2 - 0.02), "otInk!70", 0.8)
    for k, ligne in enumerate(somme):
        etiq(t, x + 0.8, y - 0.05 - 0.55 * k, ligne, ancre="west", coul=VERT, police=TXT)
    return y - 0.05 - 0.55 * (len(somme) - 1)


def ex2_bilan():
    t = debut()
    y = bilan(t, [(r"$\times\,3$", r"$\mathrm{3\,Cu = 3\,Cu^{2+} + 6\,e^-}$"),
                  (r"$\times\,2$", r"$\mathrm{2\,NO_3^- + 8\,H^+ + 6\,e^- = 2\,NO + 4\,H_2O}$")],
              [r"$\mathrm{3\,Cu + 2\,NO_3^- + 8\,H^+}$", r"$\quad\longrightarrow \mathrm{3\,Cu^{2+} + 2\,NO + 4\,H_2O}$"])
    etiq(t, 0.8, y - 0.6, r"$6$ électrons cédés, $6$ électrons captés", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.8, y - 1.05, r"charge : $2 \times (-1) + 8 = +6$ et $3 \times 2 = +6$", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex2_trait():
    t = debut()
    plein(t, (0, 1.45), (6.0, 3.4), "cBleuCu!22")
    plein(t, (2.0, 1.15), (4.0, 1.46), "cBleuCu!22")      # la solution remplit l'ouverture du vernis
    t.append(r"\fill[cBleuCu!22] (2.1,1.2) -- (2.4,0.6) -- (3.6,0.6) -- (3.9,1.2) -- cycle;")
    t.append(r"\draw[otInk!70, line width=0.7pt, fill=cCuivre] (0,0) -- (6,0) -- (6,1.2) -- (3.9,1.2) -- (3.6,0.6) -- (2.4,0.6) -- (2.1,1.2) -- (0,1.2) -- cycle;")
    rect(t, (0, 1.2), (2.0, 1.45), "cVernis", bord="otInk!70", epais=0.5)
    rect(t, (4.0, 1.2), (6.0, 1.45), "cVernis", bord="otInk!70", epais=0.5)
    renvoi(t, (6.45, 1.33), (5.6, 1.33), "vernis", "west")
    renvoi(t, (6.45, 0.6), (5.6, 0.6), "cuivre", "west")
    for (xa, ya), (xb, yb), xr in (((2.35, 0.95), (1.85, 1.68), 1.6), ((3.65, 0.95), (4.15, 1.68), 4.4)):
        fleche(t, (xa, ya), (xb, yb), "otInk!70", 0.8, PETITE)
        rond(t, xr, 2.2, 0.43, "cBleuCu!35", texte=r"$\mathrm{Cu^{2+}}$")
    renvoi(t, (6.45, 2.2), (4.83, 2.2), r"ions $\mathrm{Cu^{2+}}$ :\\solution bleue", "west", extra=", align=left")
    for y, r in ((0.82, 0.07), (1.55, 0.085), (2.3, 0.1), (3.05, 0.11)):
        rond(t, 3.0, y, r, "white", bord="otInk!60")
    renvoi(t, (6.45, 3.05), (3.11, 3.05), r"$\mathrm{NO}$, incolore", "west")
    trait(t, (0, 3.4), (6.0, 3.4), "otInk!50", 0.6)
    t.append(r"\fill[cRoux!55] (3.0,4.0) ellipse (0.7 and 0.3);")
    renvoi(t, (6.45, 4.0), (3.7, 4.0), r"$\mathrm{NO_2}$, roux", "west")
    fleche(t, (0.6, 4.0), (2.25, 4.0), "otInk!70", 0.8, PETITE)
    etiq(t, 1.42, 4.06, r"$\mathrm{O_2}$ de l’air", ancre="south", police=PETIT)
    etiq(t, 0.0, 5.75, r"$\mathrm{Cu \longrightarrow Cu^{2+} + 2\,e^-}$ : oxydation du cuivre", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 0.0, 5.25, r"$\mathrm{NO_3^- + 4\,H^+ + 3\,e^- \longrightarrow NO + 2\,H_2O}$ : réduction", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 0.0, 4.75, r"$\mathrm{2\,NO + O_2 \longrightarrow 2\,NO_2}$ : au contact de l’air", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex2_chaine():
    t = debut()
    chaine(t, [r"$V = 4{,}20 \times 0{,}0150 = 0{,}0630$ cm³",
               r"$m \approx 0{,}564$ g de cuivre",
               r"$n(\mathrm{Cu}) \approx 8{,}88 \times 10^{-3}$ mol",
               r"$n(\mathrm{NO}) = 5{,}92 \times 10^{-3}$ mol",
               r"$V_{\text{gaz}} \approx 0{,}142$ L de monoxyde d’azote"],
           [r"$\times\, \rho$, avec $\rho = 8{,}96$ g/cm³",
            r"$\div\, M$, avec $M = 63{,}5$ g/mol",
            r"$\times\, \dfrac{2}{3}$ : $2$ $\mathrm{NO}$ pour $3$ $\mathrm{Cu}$",
            r"$\times\, V_m$, avec $V_m = 24{,}0$ L/mol"], "cCuivre", w=6.8)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le dichlore de Scheele
# ---------------------------------------------------------------------------
BALLON = dict(x=2.0, y=1.25, r=1.0, col=0.22, haut=2.95, bouchon=(2.95, 3.25), poudre=0.55, acide=0.75)
AMPOULE = dict(x=1.85, y=4.35, rx=0.36, ry=0.62, robinet=3.55, tige=1.6)
TUBE = dict(x=2.15, haut=3.75, xf=5.4, bas=0.32)
FLACON = dict(x0=4.75, x1=6.05, epaule=1.95, col=(5.12, 5.68), haut=2.5, gaz=1.05)
VALET = (0.62, 0.45, 0.35)                     # demi-largeurs en bas et en haut, hauteur


def ex3_enonce():
    t = debut()
    b, a, tu, f = BALLON, AMPOULE, TUBE, FLACON
    x, y, r, c = b["x"], b["y"], b["r"], b["col"]
    ang = math.degrees(math.asin(c / r))
    contour = (f"({f2(x - c)},{f2(b['haut'])}) -- ({f2(x - c)},{f2(y + r * math.cos(math.radians(ang)))}) "
               f"arc[start angle={f2(90 + ang)}, end angle={f2(450 - ang)}, radius={f2(r)}] -- ({f2(x + c)},{f2(b['haut'])})")
    t.append(rf"\draw[otInk!70, line width=0.6pt, fill=otMuted!35] ({f2(x - VALET[0])},0) -- ({f2(x + VALET[0])},0) -- ({f2(x + VALET[1])},{f2(VALET[2])}) "
             rf"-- ({f2(x - VALET[1])},{f2(VALET[2])}) -- cycle;")          # valet en liège : le ballon repose dessus
    t.append(r"\begin{scope}")
    t.append(rf"\clip {contour} -- cycle;")
    plein(t, (x - r, y - r), (x + r, y - r + b["acide"]), EAU)
    t.append(rf"\fill[cManganese] ({f2(x - r)},{f2(y - r)}) rectangle ({f2(x + r)},{f2(y - r + b['poudre'] * 0.45)});")
    for k in range(9):                              # grains de poudre
        t.append(rf"\fill[cManganese] ({f2(x - 0.55 + 0.14 * k)},{f2(y - r + 0.3 + 0.05 * (k % 3))}) circle (0.045);")
    t.append(r"\end{scope}")
    t.append(rf"\draw[otInk!80, line width=0.8pt] {contour};")
    rect(t, (x - c - 0.06, b["bouchon"][0]), (x + c + 0.06, b["bouchon"][1]), "otMuted!70", bord="otInk!70", epais=0.6)
    # ampoule de coulée : réservoir, robinet, tige jusque dans le ballon
    t.append(rf"\draw[otInk!80, line width=0.8pt, fill={EAU}] ({f2(a['x'])},{f2(a['y'])}) ellipse ({f2(a['rx'])} and {f2(a['ry'])});")
    trait(t, (a["x"] - 0.04, a["y"] - a["ry"]), (a["x"] - 0.04, a["tige"]), "otInk!80", 0.8)
    trait(t, (a["x"] + 0.04, a["y"] - a["ry"]), (a["x"] + 0.04, a["tige"]), "otInk!80", 0.8)
    rect(t, (a["x"] - 0.12, a["robinet"] - 0.08), (a["x"] + 0.12, a["robinet"] + 0.08), "otMuted!60", bord="otInk!70", epais=0.5)
    trait(t, (a["x"] + 0.12, a["robinet"]), (a["x"] + 0.38, a["robinet"]), "otInk!70", 1.4)
    # tube à dégagement jusqu'au fond du flacon droit
    t.append(rf"\draw[otInk!80, line width=1.6pt, line join=round] ({f2(tu['x'])},{f2(b['bouchon'][0] + 0.05)}) -- ({f2(tu['x'])},{f2(tu['haut'])}) "
             rf"-- ({f2(tu['xf'])},{f2(tu['haut'])}) -- ({f2(tu['xf'])},{f2(tu['bas'])});")
    fl = (f"({f2(f['col'][0])},{f2(f['haut'])}) -- ({f2(f['col'][0])},{f2(f['epaule'] + 0.2)}) -- ({f2(f['x0'])},{f2(f['epaule'])}) -- "
          f"({f2(f['x0'])},0) -- ({f2(f['x1'])},0) -- ({f2(f['x1'])},{f2(f['epaule'])}) -- ({f2(f['col'][1])},{f2(f['epaule'] + 0.2)}) -- ({f2(f['col'][1])},{f2(f['haut'])})")
    t.append(rf"\fill[cChlore!45] ({f2(f['x0'] + 0.03)},0.03) rectangle ({f2(f['x1'] - 0.03)},{f2(f['gaz'])});")
    t.append(rf"\draw[otInk!80, line width=0.8pt, line join=round] {fl};")
    fleche(t, (5.58, f["haut"] + 0.1), (5.58, f["haut"] + 0.65), GRIS, 0.8, PETITE)
    etiq(t, 5.7, f["haut"] + 0.45, "air chassé", ancre="west", coul=GRIS, police=PETIT)
    renvoi(t, (6.3, 0.5), (f["x1"] - 0.25, 0.5), "gaz formé", "west")
    renvoi(t, (6.3, 1.5), (f["x1"] - 0.03, 1.5), "flacon", "west")
    etiq(t, x, -0.12, r"ballon : poudre noire de\\dioxyde de manganèse", ancre="north", police=PETIT, extra=", align=center")
    renvoi(t, (1.05, a["y"] + 0.2), (a["x"] - a["rx"] + 0.08, a["y"] + 0.2), r"acide\\chlorhydrique", "east", extra=", align=right")
    etiq(t, 3.4, 5.2, "montage placé sous une hotte", ancre="center", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_mno2():
    t = debut()
    v = r"\textcolor{otGreenDark}"
    etapes_demi(t, [(r"manganèse :\\$1 = 1$", r"$\mathrm{MnO_2} \quad\cdots\quad \mathrm{Mn^{2+}}$"),
                    (r"oxygène :\\$+\,2\,\mathrm{H_2O}$ à droite", r"$\mathrm{MnO_2} \quad\cdots\quad \mathrm{Mn^{2+}} + " + v + r"{\mathrm{2\,H_2O}}$"),
                    (r"hydrogène :\\$+\,4\,\mathrm{H^+}$ à gauche", r"$\mathrm{MnO_2} + " + v + r"{\mathrm{4\,H^+}} \quad\cdots\quad \mathrm{Mn^{2+} + 2\,H_2O}$"),
                    (r"charge :\\$+\,2\,\mathrm{e^-}$ à gauche", r"$\mathrm{MnO_2 + 4\,H^+} + " + v + r"{\mathrm{2\,e^-}} = \mathrm{Mn^{2+} + 2\,H_2O}$")])
    etiq(t, 0, -0.75, r"charge : $4 - 2 = +2$ à gauche, $+2$ à droite", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex3_bilan():
    t = debut()
    y = bilan(t, [(r"$\times\,1$", r"$\mathrm{MnO_2 + 4\,H^+ + 2\,e^- = Mn^{2+} + 2\,H_2O}$"),
                  (r"$\times\,1$", r"$\mathrm{2\,Cl^- = Cl_2 + 2\,e^-}$")],
              [r"$\mathrm{MnO_2 + 4\,H^+ + 2\,Cl^-}$", r"$\quad\longrightarrow \mathrm{Mn^{2+} + Cl_2 + 2\,H_2O}$"])
    etiq(t, 0.8, y - 0.6, r"$2$ électrons cédés, $2$ captés : rien à multiplier", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.8, y - 1.05, r"charge : $4 - 2 = +2$ à gauche, $+2$ à droite", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


BARRES3 = dict(k=24.0, x=(1.0, 2.6, 4.2), w=1.0, largeur=4.9)


def ex3_limitant():
    t = debut()
    k, w = BARRES3["k"], BARRES3["w"]
    axe_barres(t, F(14, 100), F(2, 100), k, r"$n_i \div$ coefficient (mol)", 2, BARRES3["largeur"])
    noms = (r"$\mathrm{MnO_2}$\\$\dfrac{0{,}0300}{1}$", r"$\mathrm{H^+}$\\$\dfrac{0{,}250}{4}$", r"$\mathrm{Cl^-}$\\$\dfrac{0{,}250}{2}$")
    valeurs = (r"$0{,}0300$", r"$0{,}0625$", r"$0{,}125$")
    for x, q, nom, val, coul in zip(BARRES3["x"], EX3_QUOTIENTS, noms, valeurs, ("otGreen!70", "otNavy!35", "otNavy!35")):
        barre(t, x, w, q, k, coul)
        etiq(t, x, float(q) * k + 0.06, val, ancre="south", coul=VERT if x == BARRES3["x"][0] else "otInk", police=PETIT)
        etiq(t, x, -0.12, nom, ancre="north", police=PETIT, extra=", align=center")
    pointille(t, (0, float(EX3_X) * k), (BARRES3["largeur"], float(EX3_X) * k), VERT)
    etiq(t, BARRES3["largeur"] + 0.1, float(EX3_X) * k, r"$x_{\max} = 3{,}00 \times 10^{-2}$ mol", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


BARRES3F = dict(k=16.0, x=(1.0, 2.25, 3.5, 4.75, 6.0), w=0.9, largeur=6.8)


def ex3_final():
    t = debut()
    k, w = BARRES3F["k"], BARRES3F["w"]
    axe_barres(t, F(20, 100), F(5, 100), k, r"état final : $n$ (mol)", 2, BARRES3F["largeur"])
    noms = (r"$\mathrm{MnO_2}$", r"$\mathrm{H^+}$", r"$\mathrm{Cl^-}$", r"$\mathrm{Mn^{2+}}$", r"$\mathrm{Cl_2}$")
    valeurs = (r"$0$", r"$0{,}130$", r"$0{,}190$", r"$0{,}0300$", r"$0{,}0300$")
    couls = ("cManganese!60", "otNavy!35", "otNavy!35", "otNavy!35", "cChlore!70")
    for x, n_, nom, val, coul in zip(BARRES3F["x"], EX3_FINAL, noms, valeurs, couls):
        if n_ > 0:
            barre(t, x, w, n_, k, coul)
        etiq(t, x, float(n_) * k + 0.06, val, ancre="south", police=PETIT)
        etiq(t, x, -0.12, nom, ancre="north", police=PETIT)
    renvoi(t, (6.75, 1.45), (6.0, float(EX3_X) * k + 0.45), r"$V = 0{,}720$ L", "west", coul=VERT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : l'iode du sel de table
# ---------------------------------------------------------------------------
ERLEN = dict(base=0.66, col=0.17, cone=1.05, haut=1.5, niveau=0.62)


def contour_erlen(x, y0):
    e = ERLEN
    return (f"({f2(x - e['col'])},{f2(y0 + e['haut'])}) -- ({f2(x - e['col'])},{f2(y0 + e['cone'])}) -- ({f2(x - e['base'])},{f2(y0 + 0.07)}) "
            f"-- ({f2(x - e['base'] + 0.07)},{f2(y0)}) -- ({f2(x + e['base'] - 0.07)},{f2(y0)}) -- ({f2(x + e['base'])},{f2(y0 + 0.07)}) "
            f"-- ({f2(x + e['col'])},{f2(y0 + e['cone'])}) -- ({f2(x + e['col'])},{f2(y0 + e['haut'])})")


def erlen(t, x, y0, coul):
    """Erlenmeyer posé en (x, y0), rempli jusqu'au niveau ERLEN["niveau"]."""
    t.append(r"\begin{scope}")
    t.append(rf"\clip ({f2(x - 1)},{f2(y0 - 0.02)}) rectangle ({f2(x + 1)},{f2(y0 + ERLEN['niveau'])});")
    t.append(rf"\fill[{coul}] {contour_erlen(x, y0)} -- cycle;")
    t.append(r"\end{scope}")
    t.append(rf"\draw[otInk!80, line width=0.8pt, line join=round] {contour_erlen(x, y0)};")


BURETTE = dict(x=4.75, bas=2.25, robinet=2.55, tube=(2.75, 6.1), r=0.09, niveau=5.8)
AGIT = (1.2, 0.4)                               # agitateur magnétique : demi-largeur, hauteur


def ex4_enonce():
    t = debut()
    erlen(t, 1.2, 0.0, "cIode!80")
    etiq(t, 1.2, -0.12, r"étape 1 : sel dissous,\\acide, iodure de\\potassium en excès", ancre="north", police=PETIT, extra=", align=center")
    fleche(t, (2.2, 1.1), (3.2, 1.1), "otInk!70", 0.9)
    b = BURETTE
    x, r = b["x"], b["r"]
    rect(t, (x - AGIT[0], 0.0), (x + AGIT[0], AGIT[1]), "otMuted!25", bord="otInk!70", epais=0.6)
    etiq(t, x, -0.12, r"étape 2 : titrage, sur\\un agitateur magnétique", ancre="north", police=PETIT, extra=", align=center")
    erlen(t, x, AGIT[1], "cIode!80")                # l’erlenmeyer repose sur l’agitateur
    rect(t, (x - 0.22, AGIT[1] + 0.05), (x + 0.22, AGIT[1] + 0.12), "otInk!70", bord="otInk!70", epais=0.3)   # barreau aimanté, au fond du liquide
    plein(t, (x - r, b["tube"][0]), (x + r, b["niveau"]), EAU)
    t.append(rf"\draw[otInk!80, line width=0.8pt] ({f2(x - r)},{f2(b['tube'][1])}) -- ({f2(x - r)},{f2(b['tube'][0])}) -- ({f2(x - 0.03)},{f2(b['bas'])}) "
             rf"-- ({f2(x + 0.03)},{f2(b['bas'])}) -- ({f2(x + r)},{f2(b['tube'][0])}) -- ({f2(x + r)},{f2(b['tube'][1])});")
    for k in range(13):                            # graduations
        yk = b["tube"][0] + 0.2 + 0.25 * k
        trait(t, (x - r, yk), (x - r + (0.09 if k % 2 else 0.05), yk), "otInk!70", 0.4)
    rect(t, (x - 0.14, b["robinet"] - 0.07), (x + 0.14, b["robinet"] + 0.07), "otMuted!60", bord="otInk!70", epais=0.5)
    trait(t, (x + 0.14, b["robinet"]), (x + 0.42, b["robinet"]), "otInk!70", 1.4)
    renvoi(t, (x + 0.55, 4.9), (x + r, 4.9), r"thiosulfate de sodium\\$c = 5{,}00 \times 10^{-3}$ mol/L", "west", extra=", align=left")
    renvoi(t, (x + 0.9, 1.3), (x + 0.3, 0.85), "solution jaune-brun", "west")
    return fin(t)


def ex4_iodate():
    t = debut()
    v = r"\textcolor{otGreenDark}"
    etapes_demi(t, [(r"iode :\\$2\,\mathrm{IO_3^-}$ pour un $\mathrm{I_2}$", r"$\mathrm{2\,IO_3^-} \quad\cdots\quad \mathrm{I_2}$"),
                    (r"oxygène :\\$+\,6\,\mathrm{H_2O}$ à droite", r"$\mathrm{2\,IO_3^-} \quad\cdots\quad \mathrm{I_2} + " + v + r"{\mathrm{6\,H_2O}}$"),
                    (r"hydrogène :\\$+\,12\,\mathrm{H^+}$ à gauche", r"$\mathrm{2\,IO_3^-} + " + v + r"{\mathrm{12\,H^+}} \quad\cdots\quad \mathrm{I_2 + 6\,H_2O}$"),
                    (r"charge :\\$+\,10\,\mathrm{e^-}$ à gauche", r"$\mathrm{2\,IO_3^- + 12\,H^+} + " + v + r"{\mathrm{10\,e^-}} = \mathrm{I_2 + 6\,H_2O}$")])
    etiq(t, 0, -0.75, r"charge : $-2 + 12 - 10 = 0$ à gauche, $0$ à droite", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex4_bilan():
    t = debut()
    y = bilan(t, [(r"$\times\,1$", r"$\mathrm{2\,IO_3^- + 12\,H^+ + 10\,e^- = I_2 + 6\,H_2O}$"),
                  (r"$\times\,5$", r"$\mathrm{10\,I^- = 5\,I_2 + 10\,e^-}$")],
              [r"$\mathrm{2\,IO_3^- + 10\,I^- + 12\,H^+ \longrightarrow 6\,I_2 + 6\,H_2O}$"])
    etiq(t, 0.0, y - 0.65, r"$\div\,2$", ancre="west", coul=VERT, police=PETIT)
    t.append(rf"\node[anchor=west, draw={VERT}, line width=0.9pt, rounded corners=4pt, inner sep=4pt, font={TXT}] at (0.68,{f2(y - 0.65)}) "
             r"{$\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \longrightarrow 3\,I_2 + 3\,H_2O}$};")
    etiq(t, 0.8, y - 1.3, r"un ion iodate donne $3$ molécules de diiode", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_couleurs():
    t = debut()
    xs = (0.8, 3.1, 5.4, 7.7)
    for x, coul in zip(xs, ("cIode!80", "cJaunePale!80", "cBleuNoir!90", EAU)):
        erlen(t, x, 0, coul)
    for (xa, xb), texte in zip(zip(xs, xs[1:]), (r"thiosulfate", r"$+$ empois\\d’amidon", r"goutte\\à goutte")):
        fleche(t, (xa + 0.35, 1.7), (xb - 0.35, 1.7), "otInk!70", 0.8, PETITE)
        etiq(t, (xa + xb) / 2, 1.8, texte, ancre="south", coul=GRIS, police=PETIT, extra=", align=center")
    for x, texte in zip(xs, (r"jaune-brun :\\au début", r"jaune pâle :\\diiode restant", r"bleu-noir :\\amidon ajouté",
                             r"incolore :\\équivalence")):
        etiq(t, x, -0.12, texte, ancre="north", police=PETIT, extra=", align=center")
    etiq(t, xs[3], -0.95, r"$V_E = 13{,}6$ mL", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


JAUGE4 = dict(x=6.2, k=0.07, vmax=50)


def ex4_teneur():
    t = debut()
    chaine(t, [r"$n(\mathrm{S_2O_3^{2-}}) = 6{,}80 \times 10^{-5}$ mol",
               r"$n(\mathrm{I_2}) = 3{,}40 \times 10^{-5}$ mol",
               r"$n(\mathrm{IO_3^-}) \approx 1{,}133 \times 10^{-5}$ mol",
               r"$m(\mathrm{I}) \approx 1{,}438$ mg dans $50{,}0$ g",
               r"$28{,}8$ mg d’iode par kg"],
           [r"$\div\, 2$", r"$\div\, 3$", r"$\times\, M(\mathrm{I})$", r"$\times\, 20$"], "otNavy", w=4.7, pas=1.15)
    j = JAUGE4
    x, k = j["x"], j["k"]
    rect(t, (x - 0.2, 0), (x + 0.2, j["vmax"] * k), "white", bord="otInk!70", epais=0.6)
    plein(t, (x - 0.19, EX4_OMS[0] * k), (x + 0.19, EX4_OMS[1] * k), "otGreen!35")
    for v in range(0, j["vmax"] + 1, 10):
        trait(t, (x + 0.2, v * k), (x + 0.3, v * k), GRIS, 0.6)
        etiq(t, x + 0.34, v * k, f"${v}$", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, x, j["vmax"] * k + 0.12, "mg/kg", ancre="south", coul=GRIS, police=PETIT)
    yv = float(EX4_TENEUR) * k
    fleche(t, (x - 0.75, yv), (x - 0.22, yv), VERT, 1.1)
    etiq(t, x - 0.8, yv, r"$28{,}8$", ancre="east", coul=VERT, police=PETIT)
    etiq(t, x + 0.8, (EX4_OMS[0] + EX4_OMS[1]) / 2 * k, r"OMS :\\$20$ à $40$", ancre="west", coul=VERT, police=PETIT, extra=", align=left")
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Oxydoréduction};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"L’argenterie noircie", r"L’eau-forte du graveur", r"Le dichlore de Scheele", r"Type bac : l’iode du sel de table"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    rond(t, 6.75, 3.35, 0.36, "cAlu", texte=r"$\mathrm{Red}$", police=TXT)
    rond(t, 8.15, 3.35, 0.36, "otGreen!35", texte=r"$\mathrm{Ox}$", police=TXT)
    t.append(r"\draw[otGreenDark, line width=1.1pt, -{Stealth[length=2mm, width=1.7mm]}] (6.85,3.78) to[bend left=45] (8.05,3.78);")
    t.append(r"\node[anchor=south, text=otGreenDark, font=\otRegular\fontsize{9.5}{12}\selectfont, inner sep=1pt] at (7.45,4.05) {$\mathrm{e^-}$};")
    return fin(t)


FIGURES = {
    "argenterie-sur-la-feuille-d-aluminium": ex1_enonce(),
    "demi-equation-du-sulfure-d-argent": ex1_ag2s(),
    "l-aluminium-cede-trois-electrons": ex1_alu(),
    "six-electrons-de-l-aluminium-vers-l-argent": ex1_contact(),
    "masses-d-aluminium-et-d-argent": ex1_masses(),
    "plaque-de-cuivre-dans-l-eau-forte": ex2_enonce(),
    "demi-equation-de-l-ion-nitrate": ex2_nitrate(),
    "trois-cuivre-pour-deux-ions-nitrate": ex2_bilan(),
    "trait-creuse-dans-la-plaque": ex2_trait(),
    "cuivre-dissous-et-monoxyde-d-azote": ex2_chaine(),
    "appareil-de-scheele": ex3_enonce(),
    "demi-equation-du-dioxyde-de-manganese": ex3_mno2(),
    "les-ions-chlorure-cedent-deux-electrons": ex3_bilan(),
    "reactif-limitant-de-scheele": ex3_limitant(),
    "etat-final-et-volume-de-dichlore": ex3_final(),
    "titrage-du-diiode-libere-par-le-sel": ex4_enonce(),
    "demi-equation-de-l-ion-iodate": ex4_iodate(),
    "un-ion-iodate-donne-trois-diiodes": ex4_bilan(),
    "equivalence-reperee-par-l-empois-d-amidon": ex4_couleurs(),
    "teneur-en-iode-du-sel": ex4_teneur(),
    "carte-exercices-oxydoreduction": carte(),
}
