# -*- coding: utf-8 -*-
"""Figures de la page « Atomes et ions : exercices corrigés (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/atomes-et-ions-3e --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : nucléons et électrons
comptés un à un, barres des charges et des masses à l'échelle, rayon de
l'atome agrandi à l'échelle des terrains de football, tailles des ions
calcium et chlorure dans le bon rapport, échelle de pH graduée.

Une couleur par sorte de particule ou de grandeur : protons et charges
positives en rouge, électrons et charges négatives en bleu, neutrons en gris,
masse en vert, longueurs en bleu marine. Les précipités ont leur vraie
couleur : bleu (cuivre II), vert (fer II), orange (fer III).

La page a 3 exercices : ex1_* (le titane d'une prothèse de hanche), ex2_* (le
sel de déneigement) et ex3_* (type brevet : la bouillie bordelaise).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"
PLUS, MOINS, MASSE, LONGUEUR = "cPlus", "cMoins", "otGreenDark", "otNavy"

PREAMBULE_EXTRA = r"""
\definecolor{cPlus}{HTML}{C8323F}
\definecolor{cMoins}{HTML}{2F6DB5}
\definecolor{cTitane}{HTML}{8C97A8}
\definecolor{cOs}{HTML}{EFE4CC}
\definecolor{cRoute}{HTML}{6B6F76}
\definecolor{cCamion}{HTML}{E08A1E}
\definecolor{cSac}{HTML}{D8C3A0}
\definecolor{cPrecBleu}{HTML}{3D8FD6}
\definecolor{cPrecVert}{HTML}{4F7D2C}
\definecolor{cPrecOrange}{HTML}{C46A1E}
\definecolor{cFeuille}{HTML}{5E9B3E}
\definecolor{cRaisin}{HTML}{5B3A7A}
\definecolor{cTerrain}{HTML}{7DBA5C}
\colorlet{fNeutron}{otMuted!45}
\colorlet{fNuage}{cMoins!7}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
E_CHARGE = F(16, 10) * F(10) ** -19      # charge élémentaire, en C
M_NUCLEON = F(167, 100) * F(10) ** -27   # masse d'un nucléon, en kg
M_ELECTRON = F(911, 100) * F(10) ** -31  # masse d'un électron, en kg
EX1_Z, EX1_A = 22, 48                    # titane : numéro atomique, nucléons
EX1_R_ATOME = F(15, 10) * F(10) ** -10   # rayon de l'atome, en m
EX1_R_NOYAU = F(44, 10) * F(10) ** -15   # rayon du noyau, en m
EX1_BILLE_CM = 1                         # rayon de la bille, en cm
EX1_TERRAIN_M = 105                      # longueur d'un terrain de football, en m
EX2_Z_CA, EX2_Z_CL = 20, 17              # calcium, chlore
EX2_CHARGE_CA, EX2_CHARGE_CL = 2, -1     # Ca²⁺, Cl⁻
EX2_N_CA = F(18, 10) * F(10) ** 23       # ions calcium d'une poignée de sel
EX3_Z_CU, EX3_Z_FE = 29, 26              # cuivre, fer
EX3_CHARGE_CU, EX3_CHARGE_FE2, EX3_CHARGE_FE3 = 2, 2, 3
EX3_PH_SULFATE, EX3_PH_BOUILLIE = 4, 7
R_CA2, R_CL = 100, 181                   # rayons des ions Ca²⁺ et Cl⁻, en pm (tailles relatives du schéma)

# Grandeurs calculées, comme dans la page
EX1_N = EX1_A - EX1_Z                                  # 26 neutrons
EX1_Q = EX1_Z * E_CHARGE                               # 3,52 × 10⁻¹⁸ C
EX1_M_NOYAU = EX1_A * M_NUCLEON                        # 8,016 × 10⁻²⁶ kg
EX1_M_ELEC = EX1_Z * M_ELECTRON                        # 2,0042 × 10⁻²⁹ kg
EX1_RAPPORT = EX1_R_ATOME / EX1_R_NOYAU                # 34 090,9…
EX1_R_AGRANDI_M = F(34, 10) * 10 ** 4 * EX1_BILLE_CM / 100   # 340 m (rapport arrondi à 3,4 × 10⁴)
EX2_E_CA = EX2_Z_CA - EX2_CHARGE_CA                    # 18 électrons
EX2_E_CL = EX2_Z_CL - EX2_CHARGE_CL                    # 18 électrons
EX2_Q_CA = EX2_CHARGE_CA * E_CHARGE                    # 3,2 × 10⁻¹⁹ C
EX2_Q_CL = EX2_CHARGE_CL * E_CHARGE                    # −1,6 × 10⁻¹⁹ C
EX2_N_CL = EX2_N_CA * EX2_CHARGE_CA / -EX2_CHARGE_CL   # 3,6 × 10²³ ions chlorure
EX3_E_CU2 = EX3_Z_CU - EX3_CHARGE_CU                   # 27 électrons
EX3_E_FE2 = EX3_Z_FE - EX3_CHARGE_FE2                  # 24 électrons
EX3_E_FE3 = EX3_Z_FE - EX3_CHARGE_FE3                  # 23 électrons

# Échelles des dessins (relues par verifier.py)
EX1_CHARGE_CM = F(1, 2) / F(10) ** -18     # barres des charges : 0,5 cm pour 10⁻¹⁸ C
EX1_MASSE_CM = 1 / F(10) ** -26            # barres des masses : 1 cm pour 10⁻²⁶ kg
EX1_TERRAIN_CM = F(1, 50)                  # terrains de football : 1 cm pour 50 m
EX2_ION_CM = F(6, 10) / R_CL               # ions : 0,6 cm pour le rayon de Cl⁻
EX3_PH_CM = F(55, 100)                     # échelle de pH : 0,55 cm par unité


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 5{,}2 ; 1\\,200."""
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


def sci(x, d):
    """Écriture scientifique : 3{,}52 \\times 10^{-18} (d décimales)."""
    x = F(x)
    signe = "-" if x < 0 else ""
    x = abs(x)
    e = 0
    while x >= 10:
        x, e = x / 10, e + 1
    while x < 1:
        x, e = x * 10, e - 1
    return f"{signe}{dec(x, d)} \\times 10^{{{e}}}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG = 0.56


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest). Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_LEG
    return y


def fleche(t, x1, y1, x2, y2, coul=GRIS, epais=1.0):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def boite(t, x, y, larg, texte, coul=NAVY, haut=0.66):
    """Encadré centré en (x, y)."""
    t.append(rf"\draw[{coul}, line width=1pt, fill=white, rounded corners=4pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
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
            etiq(t, x + 0.18, y - lg / 2, texte, ancre="west", coul=coul)
            y -= lg + haut / 2
    return y


def particule(t, x, y, coul, r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def fiche_ion(t, x, y, titre, protons, electrons, larg=2.7, haut=1.55):
    """Fiche d'un atome ou d'un ion, centrée en (x, y) : titre, protons (rouge) et électrons (bleu)."""
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white, rounded corners=4pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y + haut / 2 + 0.08, titre, ancre="south", police=TXT)
    particule(t, x - larg / 2 + 0.32, y + 0.3, PLUS, 0.09)
    etiq(t, x - larg / 2 + 0.52, y + 0.3, rf"${protons}$ protons", ancre="west", coul=PLUS, police=TXT)
    particule(t, x - larg / 2 + 0.32, y - 0.3, MOINS, 0.07)
    etiq(t, x - larg / 2 + 0.52, y - 0.3, rf"${electrons}$ électrons", ancre="west", coul=MOINS, police=TXT)


def transformation(t, x1, x2, y, texte, perd):
    """Flèche de l'atome à l'ion ; électrons qui partent (perd) ou qui arrivent, dessinés au-dessus."""
    fleche(t, x1, y, x2, y, "otInk", 1.2)
    etiq(t, (x1 + x2) / 2, y - 0.12, texte, ancre="north", coul=MOINS, police=PETIT)
    xm = (x1 + x2) / 2
    n = int(texte.split("$")[1])
    for k in range(n):
        xe = xm - 0.18 * (n - 1) + 0.36 * k
        if perd:
            particule(t, xe, y + 0.75, MOINS)
            t.append(rf"\draw[{MOINS}, line width=0.7pt, -{{Stealth[length=1.6mm]}}] ({f2(xe)},{f2(y + 0.1)}) -- ({f2(xe)},{f2(y + 0.6)});")
        else:
            particule(t, xe, y + 0.75, MOINS)
            t.append(rf"\draw[{MOINS}, line width=0.7pt, -{{Stealth[length=1.6mm]}}] ({f2(xe)},{f2(y + 0.62)}) -- ({f2(xe)},{f2(y + 0.12)});")


# ---------------------------------------------------------------------------
# Exercice 1 : le titane d'une prothèse de hanche
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    # fémur
    t.append(r"\draw[otInk!70, line width=0.9pt, fill=cOs] (1.45,0.2) -- (1.45,2.3) .. controls (1.3,2.7) and (1.2,2.95) .. (1.45,3.15) -- (2.05,3.35) .. controls (2.6,3.4) and (2.85,3.05) .. (2.65,2.6) -- (2.45,2.3) -- (2.45,0.2) -- cycle;")
    # tige de la prothèse, col et tête
    t.append(r"\draw[otInk, line width=0.8pt, fill=cTitane] (1.82,0.75) -- (2.08,0.75) -- (2.3,2.65) -- (1.9,3.0) -- (1.72,2.5) -- cycle;")
    t.append(r"\draw[otInk, line width=0.8pt, fill=cTitane] (1.95,2.8) -- (1.32,3.42) -- (1.48,3.58) -- (2.1,2.98) -- cycle;")
    t.append(r"\draw[otInk, line width=0.9pt, fill=cTitane!70] (1.25,3.65) circle (0.42);")
    t.append(r"\draw[otInk!80, line width=2.2pt] (1.25,3.65) ++(160:0.55) arc[start angle=160, end angle=10, radius=0.55];")
    t.append(r"\draw[otMuted, line width=0.7pt] (2.75,1.4) -- (2.12,1.4);")
    etiq(t, 2.85, 1.4, r"tige en titane", ancre="west", coul=GRIS, police=PETIT)
    t.append(r"\draw[otMuted, line width=0.7pt] (2.85,3.9) -- (1.61,3.44);")
    etiq(t, 2.95, 3.9, r"tête de la prothèse", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 1.95, 0.1, r"fémur", ancre="north", coul=GRIS, police=PETIT)
    # fiche de l'atome
    t.append(r"\draw[otInk, line width=1pt, fill=otInk!4, rounded corners=4pt] (5.0,1.05) rectangle (8.6,2.95);")
    etiq(t, 6.8, 2.6, r"atome de titane", police=AFF)
    etiq(t, 6.8, 2.0, rf"numéro atomique : $Z = {EX1_Z}$", police=TXT)
    etiq(t, 6.8, 1.45, rf"noyau : ${EX1_A}$ nucléons", police=TXT)
    return fin(t)


def positions_noyau(n, d=0.19):
    """n disques empilés en nid d'abeille autour du centre : les plus proches d'abord."""
    pts = []
    for j in range(-7, 8):
        for i in range(-7, 8):
            x = (i + 0.5 * (j % 2)) * d
            y = j * d * math.sqrt(3) / 2
            pts.append((round(math.hypot(x, y), 6), round(math.atan2(y, x), 6), x, y))
    pts.sort()
    return [(x, y) for _, _, x, y in pts[:n]]


def positions_electrons(n, r1=1.15, r2=1.9):
    """n électrons répartis dans le nuage, entre r1 et r2 (angle d'or)."""
    res = []
    for k in range(n):
        a = math.radians(k * 137.508 + 20)
        r = r1 + (r2 - r1) * ((k * 0.618034) % 1)
        res.append((r * math.cos(a), r * math.sin(a)))
    return res


EX1_ATOME = (2.15, 2.15)          # centre du modèle de l'atome (question 1)
EX1_NUAGE = 2.05                  # rayon du nuage d'électrons dessiné


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        cx, cy = EX1_ATOME
        t.append(rf"\fill[fNuage] ({f2(cx)},{f2(cy)}) circle ({f2(EX1_NUAGE)});")
        t.append(rf"\draw[{MOINS}!40, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(cx)},{f2(cy)}) circle ({f2(EX1_NUAGE)});")
        for k, (x, y) in enumerate(positions_noyau(EX1_A)):
            proton = (k + 1) * EX1_Z // EX1_A > k * EX1_Z // EX1_A
            t.append(rf"\draw[otInk!70, line width=0.3pt, fill={PLUS if proton else 'fNeutron'}] ({f2(cx + x)},{f2(cy + y)}) circle (0.09);")
        for x, y in positions_electrons(EX1_Z):
            particule(t, cx + x, cy + y, MOINS)
        etiq(t, cx, cy - EX1_NUAGE - 0.08, r"modèle qui n’est pas à l’échelle", ancre="north", coul=GRIS, police=PETIT)
        x0 = 4.75
        particule(t, x0, 3.3, PLUS, 0.1)
        etiq(t, x0 + 0.22, 3.3, rf"${EX1_Z}$ protons", ancre="west", coul=PLUS)
        t.append(rf"\draw[otInk!70, line width=0.3pt, fill=fNeutron] ({f2(x0)},2.6) circle (0.1);")
        etiq(t, x0 + 0.22, 2.6, rf"${EX1_A} - {EX1_Z} = {EX1_N}$ neutrons", ancre="west")
        particule(t, x0, 1.9, MOINS, 0.08)
        etiq(t, x0 + 0.22, 1.9, rf"${EX1_Z}$ électrons", ancre="west", coul=MOINS)
        etiq(t, x0 - 0.1, 1.2, rf"noyau : ${EX1_A}$ nucléons", ancre="west", coul=GRIS, police=PETIT)
    elif qn == 2:
        k = float(EX1_CHARGE_CM)
        y0 = 2.1
        h = float(EX1_Q) * k
        t.append(rf"\draw[otInk, line width=0.9pt] (0.6,{f2(y0)}) -- (5.6,{f2(y0)});")
        t.append(rf"\draw[otInk, line width=0.8pt, fill={PLUS}!35] (1.2,{f2(y0)}) rectangle (2.4,{f2(y0 + h)});")
        t.append(rf"\draw[otInk, line width=0.8pt, fill={MOINS}!35] (3.6,{f2(y0)}) rectangle (4.8,{f2(y0 - h)});")
        etiq(t, 1.8, y0 + h + 0.1, rf"noyau : $+{sci(EX1_Q, 2)}$ C", ancre="south", coul=PLUS, police=TXT)
        etiq(t, 4.2, y0 - h - 0.1, rf"électrons : ${sci(-EX1_Q, 2)}$ C", ancre="north", coul=MOINS, police=TXT)
        etiq(t, 0.5, y0, r"$0$", ancre="east", police=PETIT)
        legende(t, 5.85, 2.55, [("otInk", r"somme : $0$ C"), ("otInk", r"atome neutre")], police=TXT)
        t.append(rf"\draw[otInk, line width=1pt] (5.95,0.6) -- (5.95,{f2(0.6 + k * 1e-18)}) (5.87,0.6) -- (6.03,0.6) (5.87,{f2(0.6 + k * 1e-18)}) -- (6.03,{f2(0.6 + k * 1e-18)});")
        etiq(t, 6.15, 0.6 + k * 1e-18 / 2, r"$10^{-18}$ C", ancre="west", police=PETIT)
    elif qn == 3:
        k = float(EX1_MASSE_CM)
        x0 = 0.3
        ln = float(EX1_M_NOYAU) * k
        le = float(EX1_M_ELEC) * k
        t.append(rf"\draw[otInk, line width=0.8pt, fill=otGreen!45] ({f2(x0)},2.3) rectangle ({f2(x0 + ln)},2.85);")
        etiq(t, x0, 2.95, rf"noyau : ${sci(EX1_M_NOYAU, 2)}$ kg", ancre="south west", coul=MASSE, police=TXT)
        t.append(rf"\fill[otGreen!45] ({f2(x0)},1.25) rectangle ({f2(x0 + le)},1.8);")
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0)},1.15) -- ({f2(x0)},1.9);")
        fleche(t, 1.45, 1.52, x0 + 0.12, 1.52, GRIS, 0.9)
        legende(t, 1.6, 1.82, [(MASSE, rf"électrons : ${sci(EX1_M_ELEC, 2)}$ kg"), (GRIS, rf"barre de ${dec(le, 3)}$ cm, trop fine pour être vue")], police=PETIT)
        t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},0.55) -- ({f2(x0 + k * 1e-26)},0.55) ({f2(x0)},0.47) -- ({f2(x0)},0.63) ({f2(x0 + k * 1e-26)},0.47) -- ({f2(x0 + k * 1e-26)},0.63);")
        etiq(t, x0 + k * 1e-26 + 0.15, 0.55, r"$1$ cm pour $10^{-26}$ kg", ancre="west", police=PETIT)
    else:
        k = float(EX1_TERRAIN_CM)
        x0, yb = 0.6, 0.85
        r = float(EX1_R_AGRANDI_M) * k
        lt = EX1_TERRAIN_M * k
        y0 = yb + 0.15
        for j in range(3):
            xa = x0 + j * lt
            t.append(rf"\draw[white, line width=0.6pt, fill=cTerrain] ({f2(xa)},{f2(y0)}) rectangle ({f2(xa + lt)},{f2(y0 + 1.36)});")
            t.append(rf"\draw[white, line width=0.6pt] ({f2(xa + lt / 2)},{f2(y0)}) -- ({f2(xa + lt / 2)},{f2(y0 + 1.36)});")
            t.append(rf"\draw[white, line width=0.6pt] ({f2(xa + lt / 2)},{f2(y0 + 0.68)}) circle (0.18);")
        etiq(t, x0 + 1.5 * lt, y0 + 1.45, rf"trois terrains de football de ${EX1_TERRAIN_M}$ m", ancre="south", coul=GRIS, police=PETIT)
        t.append(rf"\draw[{MOINS}, line width=0.9pt, dash pattern=on 3pt off 2pt] ({f2(x0 + r)},{f2(yb)}) arc[start angle=0, end angle=24, radius={f2(r)}];")
        t.append(rf"\draw[{LONGUEUR}, line width=0.9pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f2(x0)},{f2(yb)}) -- ({f2(x0 + r)},{f2(yb)});")
        etiq(t, x0 + r / 2, yb - 0.1, rf"rayon de l’atome : ${dec(EX1_R_AGRANDI_M, 0)}$ m", ancre="north", coul=LONGUEUR, police=TXT)
        t.append(rf"\fill[{PLUS}] ({f2(x0)},{f2(yb)}) circle (0.06);")
        legende(t, 0.3, 3.95, [(PLUS, rf"noyau : une bille de ${EX1_BILLE_CM}$ cm, un point à cette échelle"),
                               (MOINS, r"électrons : très loin, et du vide entre les deux")], police=PETIT)
        t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},0.0) -- ({f2(x0 + 1)},0.0) ({f2(x0)},-0.08) -- ({f2(x0)},0.08) ({f2(x0 + 1)},-0.08) -- ({f2(x0 + 1)},0.08);")
        etiq(t, x0 + 1.15, 0.0, rf"$1$ cm pour ${int(1 / EX1_TERRAIN_CM)}$ m", ancre="west", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le sel de déneigement
# ---------------------------------------------------------------------------
def flocon(t, x, y, r=0.12):
    for a in (0, 60, 120):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        t.append(rf"\draw[otSky!80!otNavy, line width=0.6pt] ({f2(x - r * ca)},{f2(y - r * sa)}) -- ({f2(x + r * ca)},{f2(y + r * sa)});")


def ex2_enonce():
    t = debut()
    t.append(r"\fill[otSky!25] (0,1.1) rectangle (8.6,1.45);")
    t.append(r"\fill[cRoute] (0,0.2) rectangle (8.6,1.1);")
    for x in (0.3, 1.6, 2.9, 4.2):
        t.append(rf"\fill[white] ({f2(x)},0.62) rectangle ({f2(x + 0.7)},0.68);")
    t.append(r"\fill[white] (5.2,0.2) rectangle (8.6,1.1);")
    t.append(r"\fill[otSky!25] (5.2,0.2) rectangle (8.6,1.1);")
    # saleuse : benne, cabine, roues, disque d'épandage
    t.append(r"\draw[otInk, line width=0.9pt, fill=cCamion, rounded corners=2pt] (2.2,0.95) rectangle (4.2,1.95);")
    t.append(r"\draw[otInk, line width=0.9pt, fill=cCamion, rounded corners=3pt] (4.2,0.95) -- (4.2,2.15) -- (4.75,2.15) -- (5.1,1.6) -- (5.1,0.95) -- cycle;")
    t.append(r"\draw[otInk, line width=0.7pt, fill=otSky] (4.35,1.6) -- (4.35,2.0) -- (4.68,2.0) -- (4.92,1.6) -- cycle;")
    for x in (2.75, 4.55):
        t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!80] ({f2(x)},0.95) circle (0.27);")
        t.append(rf"\fill[otInk!20] ({f2(x)},0.95) circle (0.1);")
    t.append(r"\draw[otInk, line width=1pt] (2.2,1.15) -- (1.95,1.15);")
    t.append(r"\draw[otInk, line width=1.2pt] (1.75,1.15) -- (2.15,1.15);")
    for k in range(14):
        a = math.radians(150 + k * 4.5)
        r = 0.35 + 0.09 * (k % 4)
        t.append(rf"\draw[otInk!60, line width=0.3pt, fill=white] ({f2(1.95 + r * math.cos(a))},{f2(1.15 + r * math.sin(a) - 0.15)}) circle (0.035);")
    for x, y in ((0.4, 3.1), (1.3, 3.5), (6.6, 3.4), (7.4, 2.9), (8.2, 3.5), (0.9, 2.4), (6.4, 2.3), (7.9, 2.2)):
        flocon(t, x, y)
    legende(t, 2.55, 3.75, [("otInk", r"chlorure de calcium :"), ("otInk", r"ions $\mathrm{Ca^{2+}}$ et $\mathrm{Cl^-}$")], police=TXT)
    etiq(t, 6.9, 1.25, r"route enneigée", ancre="south", coul=GRIS, police=PETIT)
    return fin(t)


def ion(t, x, y, r, coul, texte, dessus=False):
    t.append(rf"\draw[{coul}, line width=1pt, fill={coul}!18] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    if dessus:
        etiq(t, x, y + r + 0.08, texte, ancre="south", coul=coul, police=TXT)
    else:
        etiq(t, x, y, texte, coul=coul, police=TXT)


def ex2_corrige(qn):
    t = debut()
    if qn in (1, 2):
        z, q = (EX2_Z_CA, EX2_CHARGE_CA) if qn == 1 else (EX2_Z_CL, EX2_CHARGE_CL)
        nom_a, nom_i = (r"atome de calcium", r"ion $\mathrm{Ca^{2+}}$") if qn == 1 else (r"atome de chlore", r"ion $\mathrm{Cl^-}$")
        fiche_ion(t, 1.55, 1.9, nom_a, z, z)
        fiche_ion(t, 7.05, 1.9, nom_i, z, z - q)
        transformation(t, 3.05, 5.55, 1.9, rf"perd ${q}$ électrons" if q > 0 else rf"gagne ${-q}$ électron", q > 0)
        etiq(t, 7.05, 0.95, rf"${z} {'-' if q > 0 else '+'} {abs(q)} = {z - q}$ électrons", ancre="north", coul=MOINS, police=PETIT)
    elif qn == 3:
        for x, texte, coul, fl, res in ((1.75, r"$\mathrm{Ca^{2+}}$ : $2$ charges $+e$", PLUS, rf"$\times\ {sci(E_CHARGE, 1)}$ C", rf"$q = +{sci(EX2_Q_CA, 1)}$ C"),
                                        (6.1, r"$\mathrm{Cl^-}$ : $1$ charge $-e$", MOINS, r"charge $-e$", rf"$q = {sci(EX2_Q_CL, 1)}$ C")):
            bas = chaine(t, x, 2.75, 3.2, [(texte, coul), (fl, coul), (res, coul)])
        etiq(t, 3.9, bas - 0.25, rf"$e = {sci(E_CHARGE, 1)}$ C", ancre="north", coul=GRIS, police=PETIT)
    else:
        k = float(EX2_ION_CM)
        rca, rcl = R_CA2 * k, R_CL * k
        y = 2.6
        xg = 0.4 + rcl
        xc = xg + rcl + rca
        xd = xc + rca + rcl
        ion(t, xg, y, rcl, MOINS, r"$\mathrm{Cl^-}$")
        ion(t, xc, y, rca, PLUS, r"$\mathrm{Ca^{2+}}$", dessus=True)
        ion(t, xd, y, rcl, MOINS, r"$\mathrm{Cl^-}$")
        etiq(t, xc, y - rcl - 0.15, r"$+2 - 1 - 1 = 0$ : sel neutre", ancre="north", police=TXT)
        etiq(t, 0.4, y + rcl + 0.42, r"tailles des ions respectées", ancre="south west", coul=GRIS, police=PETIT)
        bas = chaine(t, 6.65, 3.2, 3.5, [(rf"${sci(EX2_N_CA, 1)}$ ions $\mathrm{{Ca^{{2+}}}}$", PLUS), (r"$\times\ 2$", "otInk"),
                                          (rf"${sci(EX2_N_CL, 1)}$ ions $\mathrm{{Cl^-}}$", MOINS)])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la bouillie bordelaise
# ---------------------------------------------------------------------------
def sac(t, x, y, nom):
    t.append(rf"\draw[otInk, line width=0.9pt, fill=cSac, rounded corners=3pt] ({f2(x - 0.55)},{f2(y)}) -- ({f2(x - 0.65)},{f2(y + 1.2)}) -- ({f2(x - 0.4)},{f2(y + 1.35)}) -- ({f2(x + 0.4)},{f2(y + 1.35)}) -- ({f2(x + 0.65)},{f2(y + 1.2)}) -- ({f2(x + 0.55)},{f2(y)}) -- cycle;")
    t.append(rf"\draw[otInk!70, line width=0.6pt, fill=white] ({f2(x - 0.35)},{f2(y + 0.4)}) rectangle ({f2(x + 0.35)},{f2(y + 0.9)});")
    etiq(t, x, y + 0.65, nom, police=AFF)


def tube(t, x, y, prec, nom, h=1.9, haut_prec=0.35, solution="otSky!25", nom_haut=False):
    """Tube à essais : (x, y) = bas du tube ; précipité de couleur prec au fond."""
    t.append(rf"\fill[{solution}] ({f2(x - 0.22)},{f2(y + 0.22)}) rectangle ({f2(x + 0.22)},{f2(y + h * 0.62)});")
    t.append(rf"\fill[{solution}] ({f2(x)},{f2(y + 0.22)}) circle (0.22);")
    t.append(rf"\fill[{prec}] ({f2(x - 0.22)},{f2(y + 0.22)}) rectangle ({f2(x + 0.22)},{f2(y + 0.22 + haut_prec - 0.22)});")
    t.append(rf"\fill[{prec}] ({f2(x)},{f2(y + 0.22)}) circle (0.22);")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x - 0.22)},{f2(y + h)}) -- ({f2(x - 0.22)},{f2(y + 0.22)}) arc[start angle=180, end angle=360, radius=0.22] -- ({f2(x + 0.22)},{f2(y + h)});")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x - 0.3)},{f2(y + h)}) -- ({f2(x + 0.3)},{f2(y + h)});")
    if nom and nom_haut:
        etiq(t, x, y + h + 0.08, nom, ancre="south", police=TXT)
    elif nom:
        etiq(t, x, y - 0.08, nom, ancre="north", police=TXT)


def vigne(t, x, y):
    t.append(rf"\draw[otInk!70, line width=1.4pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y + 2.2)});")
    t.append(rf"\draw[otInk!60, line width=1pt] ({f2(x - 0.9)},{f2(y + 1.7)}) -- ({f2(x + 0.9)},{f2(y + 1.7)});")
    for dx, dy in ((-0.55, 1.95), (0.5, 2.0), (-0.1, 2.25), (0.75, 1.55), (-0.8, 1.5)):
        t.append(rf"\draw[otInk!60, line width=0.5pt, fill=cFeuille] ({f2(x + dx)},{f2(y + dy)}) circle (0.22);")
    for k in range(6):
        t.append(rf"\fill[cRaisin] ({f2(x + 0.15 + 0.1 * (k % 3) - 0.1 * (k // 3))},{f2(y + 1.35 - 0.15 * (k // 3))}) circle (0.07);")


def ex3_enonce():
    t = debut()
    sac(t, 0.9, 0.5, r"A")
    sac(t, 2.5, 0.5, r"B")
    etiq(t, 1.7, 2.0, r"deux sacs sans étiquette", ancre="south", coul=GRIS, police=PETIT)
    tube(t, 4.05, 0.6, "cPrecVert", r"tube A")
    tube(t, 5.45, 0.6, "cPrecBleu", r"tube B")
    etiq(t, 4.75, 2.65, r"après la soude", ancre="south", coul=GRIS, police=PETIT)
    vigne(t, 7.5, 0.4)
    etiq(t, 7.5, 0.3, r"la vigne", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def echelle_ph(t, x0, y0):
    k = float(EX3_PH_CM)
    couleurs = ["red!80!black", "red!75", "orange!90!red", "orange", "yellow!80!orange", "yellow!70", "green!45!yellow", "green!60",
                "green!55!cyan", "cyan!60!blue", "blue!55", "blue!70", "blue!60!violet", "violet!70"]
    for p in range(14):
        t.append(rf"\fill[{couleurs[p]}] ({f2(x0 + k * p)},{f2(y0)}) rectangle ({f2(x0 + k * (p + 1))},{f2(y0 + 0.45)});")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + 14 * k)},{f2(y0 + 0.45)});")
    for p in range(15):
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 + k * p)},{f2(y0 - 0.08)}) -- ({f2(x0 + k * p)},{f2(y0)});")
        etiq(t, x0 + k * p, y0 - 0.12, rf"${p}$", ancre="north", police=PETIT)
    return k


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        for x, prec, nom, lignes in ((2.0, "cPrecVert", r"tube A", [("cPrecVert", r"précipité vert"), ("otInk", r"ions $\mathrm{Fe^{2+}}$"), (GRIS, r"sac A : sulfate de fer")]),
                                     (6.6, "cPrecBleu", r"tube B", [("cPrecBleu", r"précipité bleu"), ("otInk", r"ions $\mathrm{Cu^{2+}}$"), (GRIS, r"sac B : sulfate de cuivre")])):
            tube(t, x, 1.75, prec, nom, h=1.7, nom_haut=True)
            for j, (coul, texte) in enumerate(lignes):
                etiq(t, x, 1.62 - 0.5 * j, texte, ancre="north", coul=coul, police=TXT)
    elif qn == 2:
        fiche_ion(t, 1.55, 1.9, r"atome de cuivre", EX3_Z_CU, EX3_Z_CU)
        fiche_ion(t, 7.05, 1.9, r"ion $\mathrm{Cu^{2+}}$", EX3_Z_CU, EX3_E_CU2)
        transformation(t, 3.05, 5.55, 1.9, rf"perd ${EX3_CHARGE_CU}$ électrons", True)
        etiq(t, 7.05, 0.95, rf"${EX3_Z_CU} - {EX3_CHARGE_CU} = {EX3_E_CU2}$ électrons", ancre="north", coul=MOINS, police=PETIT)
    elif qn == 3:
        tube(t, 1.55, 2.4, "cPrecVert", "", h=1.3)
        tube(t, 7.05, 2.4, "cPrecOrange", "", h=1.3)
        fleche(t, 2.1, 2.95, 6.5, 2.95, GRIS, 1.0)
        etiq(t, 4.3, 3.05, r"à l’air, quelques minutes", ancre="south", coul=GRIS, police=PETIT)
        fiche_ion(t, 1.55, 0.95, r"ion $\mathrm{Fe^{2+}}$", EX3_Z_FE, EX3_E_FE2, haut=1.3)
        fiche_ion(t, 7.05, 0.95, r"ion $\mathrm{Fe^{3+}}$", EX3_Z_FE, EX3_E_FE3, haut=1.3)
        transformation(t, 3.05, 5.55, 0.95, r"perd $1$ électron", True)
    else:
        x0 = 0.45
        k = echelle_ph(t, x0, 1.6)
        for ph, texte, ancre_y, dx, ancre in ((EX3_PH_SULFATE, rf"sulfate de cuivre : pH ${EX3_PH_SULFATE}$, acide", 2.95, 0, "south"),
                                              (EX3_PH_BOUILLIE, rf"bouillie : pH ${EX3_PH_BOUILLIE}$, neutre", 2.35, -0.2, "south west")):
            xp = x0 + k * ph
            fleche(t, xp, ancre_y - 0.08, xp, 2.1, "otInk", 1.1)
            etiq(t, xp + dx, ancre_y, texte, ancre=ancre, police=PETIT)
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0 + k * EX3_PH_SULFATE)},1.0) to[bend right=35] ({f2(x0 + k * EX3_PH_BOUILLIE)},1.0);")
        etiq(t, x0 + k * (EX3_PH_SULFATE + EX3_PH_BOUILLIE) / 2, 0.62, r"+ chaux : ions $\mathrm{HO^-}$", ancre="north", police=PETIT)
        etiq(t, x0 + k * 1.5, 1.05, r"acide", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 + k * 12.5, 1.05, r"basique", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Atomes et ions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le titane d’une prothèse", r"Le sel de déneigement", r"Type brevet : la bouillie bordelaise"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    t.append(r"\fill[fNuage] (7.55,4.35) circle (0.75);")
    for k, (x, y) in enumerate(positions_noyau(7, 0.16)):
        t.append(rf"\fill[{PLUS if k % 2 == 0 else 'fNeutron'}] ({f2(7.55 + x)},{f2(4.35 + y)}) circle (0.075);")
    for a in (30, 150, 270):
        particule(t, 7.55 + 0.58 * math.cos(math.radians(a)), 4.35 + 0.58 * math.sin(math.radians(a)), MOINS, 0.06)
    return fin(t)


FIGURES = {
    "prothese-de-hanche-en-titane": ex1_enonce(),
    "composition-de-l-atome-de-titane": ex1_corrige(1),
    "charge-du-noyau-et-des-electrons": ex1_corrige(2),
    "masse-du-noyau-et-des-electrons": ex1_corrige(3),
    "l-atome-est-presque-vide": ex1_corrige(4),
    "sel-de-deneigement-sur-la-route": ex2_enonce(),
    "formation-de-l-ion-calcium": ex2_corrige(1),
    "formation-de-l-ion-chlorure": ex2_corrige(2),
    "charge-des-ions-calcium-et-chlorure": ex2_corrige(3),
    "neutralite-du-chlorure-de-calcium": ex2_corrige(4),
    "deux-sacs-et-deux-tubes": ex3_enonce(),
    "tests-a-la-soude": ex3_corrige(1),
    "de-l-atome-de-cuivre-a-l-ion-cuivre": ex3_corrige(2),
    "du-fer-ii-au-fer-iii": ex3_corrige(3),
    "echelle-de-ph-de-la-bouillie": ex3_corrige(4),
    "carte-exercices-atomes-et-ions": carte(),
}
