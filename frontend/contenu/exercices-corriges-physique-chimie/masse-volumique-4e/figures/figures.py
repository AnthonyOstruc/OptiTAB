# -*- coding: utf-8 -*-
"""Figures de la page « Masse volumique : exercices corrigés (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/masse-volumique-4e --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : niveaux des liquides dans
les récipients gradués (lus au bas du ménisque), éprouvette et cylindre de
métal dessinés à la même échelle, hauteur des couches de la colonne de
liquides, enfoncement de chaque objet (fraction du volume dans chaque
couche = rapport des masses volumiques), position des métaux sur l'axe,
dimensions du bloc de pétrole et de la nappe, remplissage des cuves.

La page a 4 exercices : ex1_* (calculer ρ, m ou V), ex2_* (identifier un
métal), ex3_* (flotter ou couler : la colonne de liquides) et ex4_*
(synthèse : la marée noire).
"""
import math
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"
VERRE = "otInk, line width=0.9pt, line join=round"

PREAMBULE_EXTRA = r"""
\definecolor{cErable}{HTML}{C98A3E}
\definecolor{cLait}{HTML}{EDEFF3}
\definecolor{cMiel}{HTML}{E6AE2E}
\definecolor{cCuivre}{HTML}{B4683A}
\definecolor{cSirop}{HTML}{D2475A}
\definecolor{cEau}{HTML}{8FC3EA}
\definecolor{cHuile}{HTML}{EFD15A}
\definecolor{cLiege}{HTML}{C9A46A}
\definecolor{cAcier}{HTML}{7D848E}
\definecolor{cPetrole}{HTML}{3A3530}
\definecolor{cMer}{HTML}{9CC8E8}
\colorlet{fErable}{cErable!55}
\colorlet{fMiel}{cMiel!55}
\colorlet{fEau}{cEau!45}
\colorlet{fSirop}{cSirop!40}
\colorlet{fHuile}{cHuile!55}
\colorlet{fMer}{cMer!55}
\colorlet{fPetrole}{cPetrole!18}
\colorlet{fCuivre}{cCuivre!30}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) : masses en g, volumes en mL
# (1 mL = 1 cm³), masses volumiques en g/mL (= g/cm³), sauf l'exercice 4 (SI)
# ---------------------------------------------------------------------------
EX1_V1, EX1_M1 = 250, 330                       # sirop d'érable : 250 mL, 330 g
EX1_RHO2, EX1_V2_L = F(103, 100), F(3, 2)       # lait : 1,03 g/mL ; 1,5 L
EX1_RHO3, EX1_M3, EX1_POT = F(7, 5), 700, 450   # miel : 1,4 g/mL ; 700 g ; pot de 450 mL
EX2_M, EX2_V_AVANT, EX2_V_APRES = 178, 50, 70   # cylindre de métal : 178 g ; eau 50,0 mL → 70,0 mL
EX2_METAUX = [("aluminium", 2700), ("zinc", 7130), ("fer", 7870), ("cuivre", 8960), ("argent", 10500), ("plomb", 11340)]  # kg/m³
EX3_V_LIQUIDE = 100                             # 100 mL de chaque liquide
EX3_LIQUIDES = [("sirop de grenadine", F(13, 10), "fSirop"), ("eau", F(1), "fEau"), ("huile", F(23, 25), "fHuile")]  # du bas vers le haut
EX3_OBJETS = [("bouchon de liège", F(3, 2), 6), ("perle bleue", F(19, 5), 4), ("perle rouge", F(6), 5), ("écrou en acier", F(157, 10), 2)]  # (nom, m en g, V en cm³)
EX4_M_T = 1700                                  # pétrole répandu : 1 700 t
EX4_RHO_P = 850                                 # pétrole brut : 850 kg/m³
EX4_RHO_MER = F(1025, 1000)                     # eau de mer : 1,025 kg/L
EX4_E_MM = F(1, 10)                             # épaisseur de la nappe : 0,1 mm
EX4_CUVE = 300                                  # cuve d'un navire récupérateur : 300 m³

# Grandeurs calculées (même calcul que la page)
EX1_RHO1 = F(EX1_M1, EX1_V1)                    # 1,32 g/mL
EX1_V2 = EX1_V2_L * 1000                        # 1 500 mL
EX1_M2 = EX1_RHO2 * EX1_V2                      # 1 545 g
EX1_V3 = EX1_M3 / EX1_RHO3                      # 500 mL
EX2_V = EX2_V_APRES - EX2_V_AVANT               # 20 mL = 20 cm³
EX2_RHO = F(EX2_M, EX2_V)                       # 8,9 g/cm³
EX2_RHO_SI = EX2_RHO * 1000                     # 8 900 kg/m³
EX2_METAL = min(EX2_METAUX, key=lambda m: abs(m[1] - EX2_RHO_SI))[0]   # cuivre
EX3_RHO = {nom: m / v for nom, m, v in EX3_OBJETS}   # 0,25 ; 0,95 ; 1,2 ; 7,85 g/cm³
EX4_M_KG = EX4_M_T * 1000                       # 1 700 000 kg
EX4_RHO_MER_SI = EX4_RHO_MER * 1000             # 1 025 kg/m³
EX4_V = F(EX4_M_KG, EX4_RHO_P)                  # 2 000 m³
EX4_E_M = EX4_E_MM / 1000                       # 0,0001 m
EX4_S = EX4_V / EX4_E_M                         # 20 000 000 m²
EX4_S_KM2 = EX4_S / 10 ** 6                     # 20 km²
EX4_N_CUVES = -(-EX4_V // EX4_CUVE)             # 7 cuves
EX4_RESTE = EX4_V - (EX4_N_CUVES - 1) * EX4_CUVE  # 200 m³ dans la dernière cuve
EX4_BLOC = (20, 10, 10)                         # bloc de même volume : 20 m × 10 m × 10 m
EX4_NAPPE = (5, 4)                              # rectangle de même aire : 5 km × 4 km


def position(nom):
    """Où s'arrête un objet dans la colonne : ('surface', couche) s'il flotte sur la couche du haut,
    ('entre', bas, haut) s'il reste entre deux couches, ('fond', 0) s'il coule jusqu'au fond."""
    rho = EX3_RHO[nom]
    couches = [r for _, r, _ in EX3_LIQUIDES]
    if rho < couches[-1]:
        return ("surface", len(couches) - 1)
    for k in range(len(couches) - 1):
        if couches[k + 1] < rho < couches[k]:
            return ("entre", k, k + 1)
    return ("fond", 0)


def fraction_basse(nom):
    """Fraction du volume de l'objet sous le niveau qui le porte : sous la surface de l'huile
    (ρ_objet ÷ ρ_huile) ou dans la couche du dessous (ρ_objet = f ρ_bas + (1 − f) ρ_haut)."""
    p = position(nom)
    rho = EX3_RHO[nom]
    if p[0] == "surface":
        return rho / EX3_LIQUIDES[p[1]][1]
    if p[0] == "entre":
        bas, haut = EX3_LIQUIDES[p[1]][1], EX3_LIQUIDES[p[2]][1]
        return (rho - haut) / (bas - haut)
    return F(1)


def calotte(f):
    """Hauteur relative u = h/r de la calotte d'une sphère qui contient la fraction f de son volume : u²(3 − u)/4 = f."""
    a, b = 0.0, 2.0
    for _ in range(80):
        m = (a + b) / 2
        if m * m * (3 - m) / 4 < f:
            a = m
        else:
            b = m
    return (a + b) / 2


# Échelles des dessins (relues par verifier.py)
EX1_VERRE_CM_PAR_ML = F(1, 125)            # verre doseur de 300 mL : 0,008 cm par mL
EX1_GRAND_CM_PAR_ML = F(1, 200)            # verre doseur de 600 mL : 0,005 cm par mL
EX2_ECHELLE = F(1, 4)                      # éprouvette et cylindre dessinés au quart de leur taille
EX2_TUBE_SECTION = 5                       # section intérieure de l'éprouvette : 5 cm²
EX2_EPROUVETTE_CM_PAR_ML = EX2_ECHELLE / EX2_TUBE_SECTION   # 0,05 cm par mL
EX2_CYL_R = 1                              # rayon du cylindre de métal : 1,0 cm
EX2_CYL_H = EX2_V / (math.pi * EX2_CYL_R ** 2)               # sa hauteur (cm) : V = π r² h
EX2_ZOOM_CM_PAR_ML = F(3, 25)              # zoom sur les graduations : 0,12 cm par mL
EX2_AXE_CM_PAR_KG_M3 = F(6, 10000)         # axe des masses volumiques : 0,6 cm pour 1 000 kg/m³
# Exercice 3 : le verre et les objets sont dessinés à la même échelle, à partir de leurs dimensions réelles (cm)
EX3_ECHELLE = F(9, 20)                     # 0,45 cm sur le dessin pour 1 cm réel
EX3_VERRE_D = 6                            # diamètre intérieur réel du verre
EX3_COUCHE_REELLE = EX3_V_LIQUIDE / (math.pi * (EX3_VERRE_D / 2) ** 2)   # hauteur d'une couche de 100 mL : V = π r² h ≈ 3,54 cm
EX3_COUCHE = float(EX3_ECHELLE) * EX3_COUCHE_REELLE                      # sur le dessin
EX3_DEMI = EX3_ECHELLE * EX3_VERRE_D / 2   # demi-largeur intérieure du verre sur le dessin
EX3_VOL = {nom: v for nom, _, v in EX3_OBJETS}
EX3_R_REEL = {nom: (3 * v / (4 * math.pi)) ** (1 / 3) for nom, v in EX3_VOL.items() if nom.startswith("perle")}   # V = 4/3 π r³
EX3_BOUCHON_D = F(9, 5)                    # bouchon (cylindre debout) : diamètre réel 1,8 cm
EX3_BOUCHON_H = EX3_VOL["bouchon de liège"] / (math.pi * (EX3_BOUCHON_D / 2) ** 2)   # sa hauteur : V = π r² h ≈ 2,36 cm
EX3_ECROU_S, EX3_ECROU_TROU = F(19, 10), F(6, 5)   # écrou hexagonal : 1,9 cm sur plats, trou de 1,2 cm
EX3_ECROU_E = EX3_VOL["écrou en acier"] / (math.sqrt(3) / 2 * EX3_ECROU_S ** 2 - math.pi * EX3_ECROU_TROU ** 2 / 4)   # épaisseur ≈ 1,0 cm
EX3_ECROU_L = 2 * EX3_ECROU_S / math.sqrt(3)       # vu de profil, par un angle : largeur sur angles ≈ 2,19 cm
EX3_R_PERLE = {nom: float(EX3_ECHELLE) * r for nom, r in EX3_R_REEL.items()}       # rayons dessinés
EX3_BOUCHON = (float(EX3_ECHELLE * EX3_BOUCHON_D), float(EX3_ECHELLE) * EX3_BOUCHON_H)   # bouchon dessiné : largeur, hauteur
EX3_ECROU = (float(EX3_ECHELLE) * EX3_ECROU_L, float(EX3_ECHELLE) * EX3_ECROU_E)       # écrou dessiné : largeur, hauteur
EX3_AXE_CM = F(7, 2)                       # barres des masses volumiques : 3,5 cm pour 1 g/cm³
EX4_BLOC_CM_PAR_M = F(1, 5)                # bloc de 2 000 m³ : 0,2 cm par mètre
EX4_NAPPE_CM_PAR_KM = F(1)                 # rectangle de la nappe : 1 cm par kilomètre
EX4_CUVE_H = F(3, 2)                       # hauteur dessinée d'une cuve pleine (cm)


def f2(x):
    return f"{float(x):.3f}"


def fixe(x, d=1):
    """Nombre à la française avec d décimales : 1{,}32."""
    return f"{float(x):.{d}f}".replace(".", "{,}")


def court(x):
    """Nombre décimal à la française sans zéro inutile (au moins un chiffre après la virgule) : 1{,}2 ; 0{,}25."""
    s = f"{float(x):.2f}".rstrip("0")
    s = s + "0" if s.endswith(".") else s
    return s.replace(".", "{,}")


def num(n):
    """Entier écrit à la française pour LaTeX : 1\\,545 ; 1\\,700\\,000."""
    s = str(int(n))
    groupes = []
    while len(s) > 3:
        groupes.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join([s] + groupes)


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


def rappel(t, x1, y1, x2, y2):
    """Trait de rappel fin entre un objet et son étiquette."""
    t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def repere(t, x1, x2, y, coul=ORANGE):
    """Trait de lecture d'un niveau (bas du ménisque)."""
    t.append(rf"\draw[{coul}, line width=1.1pt] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")


# ---------------------------------------------------------------------------
# Matériel dessiné
# ---------------------------------------------------------------------------
def balance(t, x, affichage, demi=1.25):
    """Balance électronique vue de face, plateau en haut à y = 0, écran qui affiche la masse."""
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otNavy!6, rounded corners=3pt] ({f2(x - demi)},-0.95) rectangle ({f2(x + demi)},-0.12);")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!10] ({f2(x - demi + 0.15)},-0.12) rectangle ({f2(x + demi - 0.15)},0);")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=white] ({f2(x - 0.75)},-0.83) rectangle ({f2(x + 0.75)},-0.3);")
    etiq(t, x, -0.565, affichage, police=AFF)


def surface(t, xg, xd, y, couleur, y0, bord):
    """Liquide de y0 au niveau y lu au bas du ménisque (surface creuse qui remonte de « bord » le long des parois)."""
    b = y - bord / 3
    c1, c2 = xg + (xd - xg) * 0.3, xd - (xd - xg) * 0.3
    t.append(rf"\fill[{couleur}] ({f2(xg)},{f2(y0)}) -- ({f2(xg)},{f2(y + bord)}) .. controls ({f2(c1)},{f2(b)}) and ({f2(c2)},{f2(b)}) .. ({f2(xd)},{f2(y + bord)}) -- ({f2(xd)},{f2(y0)}) -- cycle;")
    t.append(rf"\draw[otNavy!60, line width=0.7pt] ({f2(xg)},{f2(y + bord)}) .. controls ({f2(c1)},{f2(b)}) and ({f2(c2)},{f2(b)}) .. ({f2(xd)},{f2(y + bord)});")


def verre_doseur(t, x, demi, k, vmax, pas, etiquettes, niveau, couleur):
    """Verre doseur posé sur y = 0 : graduations à droite (à l'intérieur), étiquettes à gauche ; liquide jusqu'au niveau (mL)."""
    k = float(k)
    haut = vmax * k + 0.3
    if niveau:
        surface(t, x - demi, x + demi, niveau * k, couleur, 0, 0.05)
    t.append(rf"\draw[{VERRE}] ({f2(x - demi - 0.1)},{f2(haut + 0.12)}) -- ({f2(x - demi)},{f2(haut)}) -- ({f2(x - demi)},0) -- ({f2(x + demi)},0) -- ({f2(x + demi)},{f2(haut)});")
    t.append(rf"\draw[{VERRE}] ({f2(x + demi)},{f2(haut * 0.55)}) .. controls ({f2(x + demi + 0.42)},{f2(haut * 0.55)}) and ({f2(x + demi + 0.42)},{f2(haut * 0.15)}) .. ({f2(x + demi)},{f2(haut * 0.15)});")
    for v in range(pas, vmax + 1, pas):
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x + demi - 0.26)},{f2(v * k)}) -- ({f2(x + demi)},{f2(v * k)});")
        if v in etiquettes:
            etiq(t, x - demi - 0.08, v * k, f"${v}$", ancre="east", coul=GRIS, police=PETIT)


def eprouvette(t, x, niveau, objet=False, vmax=100):
    """Éprouvette graduée de 100 mL posée sur y = 0, de section EX2_TUBE_SECTION cm², au quart de sa taille ;
    graduations tous les 5 mL, étiquettes tous les 10 mL ; le cylindre de métal au fond si objet."""
    k = float(EX2_EPROUVETTE_CM_PAR_ML)
    demi = float(EX2_ECHELLE) * math.sqrt(EX2_TUBE_SECTION / math.pi)
    haut = (vmax + 8) * k
    t.append(rf"\draw[{VERRE}, fill=otInk!8] ({f2(x - demi - 0.32)},-0.16) rectangle ({f2(x + demi + 0.32)},0);")
    surface(t, x - demi, x + demi, niveau * k, "fEau", 0, 0.06)
    if objet:
        r, h = float(EX2_ECHELLE) * EX2_CYL_R, float(EX2_ECHELLE) * EX2_CYL_H
        t.append(rf"\draw[cCuivre!70!black, line width=0.8pt, fill=cCuivre!55] ({f2(x - r)},0) rectangle ({f2(x + r)},{f2(h)});")
    t.append(rf"\draw[{VERRE}] ({f2(x - demi - 0.1)},{f2(haut + 0.1)}) -- ({f2(x - demi)},{f2(haut)}) -- ({f2(x - demi)},0);")
    t.append(rf"\draw[{VERRE}] ({f2(x + demi)},0) -- ({f2(x + demi)},{f2(haut)});")
    for v in range(5, vmax + 1, 5):
        lg = 0.22 if v % 10 == 0 else 0.12
        t.append(rf"\draw[otInk, line width=0.55pt] ({f2(x - demi)},{f2(v * k)}) -- ({f2(x - demi + lg)},{f2(v * k)});")
        if v % 10 == 0:
            etiq(t, x - demi - 0.06, v * k, f"${v}$", ancre="east", coul=GRIS, police=PETIT)


def cylindre_metal(t, x):
    """Le cylindre de métal debout sur la balance, au quart de sa taille."""
    r, h = float(EX2_ECHELLE) * EX2_CYL_R, float(EX2_ECHELLE) * EX2_CYL_H
    t.append(rf"\draw[cCuivre!70!black, line width=0.8pt, fill=cCuivre!55] ({f2(x - r)},0) rectangle ({f2(x + r)},{f2(h)});")
    t.append(rf"\draw[cCuivre!70!black, line width=0.6pt, fill=cCuivre!35] ({f2(x)},{f2(h)}) ellipse ({f2(r)} and 0.07);")


def bouteille(t, x, demi, haut, couleur):
    """Bouteille posée sur y = 0 : corps rempli aux trois quarts, col et bouchon."""
    t.append(rf"\fill[{couleur}] ({f2(x - demi)},0) rectangle ({f2(x + demi)},{f2(haut * 0.75)});")
    t.append(rf"\draw[{VERRE}] ({f2(x - 0.15)},{f2(haut + 0.42)}) -- ({f2(x - 0.15)},{f2(haut + 0.08)}) -- ({f2(x - demi)},{f2(haut - 0.28)}) -- ({f2(x - demi)},0) -- ({f2(x + demi)},0) -- ({f2(x + demi)},{f2(haut - 0.28)}) -- ({f2(x + 0.15)},{f2(haut + 0.08)}) -- ({f2(x + 0.15)},{f2(haut + 0.42)});")
    t.append(rf"\fill[otInk!70, rounded corners=1pt] ({f2(x - 0.19)},{f2(haut + 0.42)}) rectangle ({f2(x + 0.19)},{f2(haut + 0.64)});")


def brique(t, x, y0, demi, haut, texte=None):
    """Brique de lait posée sur y0 : parallélépipède et toit à rabat."""
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white, line join=round] ({f2(x - demi)},{f2(y0)}) rectangle ({f2(x + demi)},{f2(y0 + haut)});")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otNavy!6, line join=round] ({f2(x - demi)},{f2(y0 + haut)}) -- ({f2(x)},{f2(y0 + haut + 0.42)}) -- ({f2(x + demi)},{f2(y0 + haut)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x - 0.12)},{f2(y0 + haut + 0.3)}) -- ({f2(x - 0.12)},{f2(y0 + haut + 0.58)}) -- ({f2(x + 0.12)},{f2(y0 + haut + 0.58)}) -- ({f2(x + 0.12)},{f2(y0 + haut + 0.3)});")
    if texte:
        etiq(t, x, y0 + haut / 2, texte, police=TXT)


def pot(t, x, y0, demi, haut, couleur, niveau, texte=None):
    """Pot à couvercle posé sur y0, rempli jusqu'à la hauteur niveau ; étiquette blanche au milieu."""
    t.append(rf"\fill[{couleur}] ({f2(x - demi)},{f2(y0)}) rectangle ({f2(x + demi)},{f2(y0 + niveau)});")
    t.append(rf"\draw[{VERRE}] ({f2(x - demi)},{f2(y0 + haut)}) -- ({f2(x - demi)},{f2(y0)}) -- ({f2(x + demi)},{f2(y0)}) -- ({f2(x + demi)},{f2(y0 + haut)});")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!25, rounded corners=1.5pt] ({f2(x - demi - 0.06)},{f2(y0 + haut)}) rectangle ({f2(x + demi + 0.06)},{f2(y0 + haut + 0.22)});")
    if texte:
        t.append(rf"\draw[otInk, line width=0.6pt, fill=white] ({f2(x - demi + 0.1)},{f2(y0 + haut * 0.3)}) rectangle ({f2(x + demi - 0.1)},{f2(y0 + haut * 0.68)});")
        etiq(t, x, y0 + haut * 0.49, texte, police=AFF)


def perle(t, x, y, couleur, r):
    t.append(rf"\draw[otInk, line width=0.7pt, fill={couleur}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def bouchon(t, x, y):
    """Bouchon de liège debout, posé sur y (bas)."""
    larg, haut = (float(v) for v in EX3_BOUCHON)
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cLiege!70] ({f2(x - larg / 2)},{f2(y)}) rectangle ({f2(x + larg / 2)},{f2(y + haut)});")


def ecrou(t, x, y, larg=EX3_ECROU[0], haut=EX3_ECROU[1]):
    """Écrou vu de profil, posé sur y."""
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cAcier!80] ({f2(x - larg / 2)},{f2(y)}) rectangle ({f2(x + larg / 2)},{f2(y + haut)});")
    for s in (-1, 1):
        t.append(rf"\draw[otInk, line width=0.55pt] ({f2(x + s * larg / 6)},{f2(y)}) -- ({f2(x + s * larg / 6)},{f2(y + haut)});")


def cube(t, x, y, a, prof, fond, txt_face=None):
    """Cube (ou pavé de profondeur prof) en perspective cavalière : face avant a × a, fuyantes à 45° (coefficient 0,5)."""
    d = prof * 0.5 / math.sqrt(2)
    t.append(rf"\draw[otInk, line width=0.9pt, line join=round, fill={fond}] ({f2(x)},{f2(y + a)}) -- ({f2(x + d)},{f2(y + a + d)}) -- ({f2(x + a + d)},{f2(y + a + d)}) -- ({f2(x + a)},{f2(y + a)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.9pt, line join=round, fill={fond}] ({f2(x + a)},{f2(y)}) -- ({f2(x + a + d)},{f2(y + d)}) -- ({f2(x + a + d)},{f2(y + a + d)}) -- ({f2(x + a)},{f2(y + a)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white] ({f2(x)},{f2(y)}) rectangle ({f2(x + a)},{f2(y + a)});")
    if txt_face:
        etiq(t, x + a / 2, y + a / 2, txt_face, extra=", align=center")


# ---------------------------------------------------------------------------
# Exercice 1 : calculer ρ, m ou V (sirop d'érable, lait, miel)
# ---------------------------------------------------------------------------
def sirop_sur_balance(t, x):
    """Verre doseur de 300 mL gradué tous les 50 mL, posé sur la balance tarée : 250 mL de sirop, 330 g."""
    balance(t, x, f"${EX1_M1}$ g")
    verre_doseur(t, x - 0.1, 0.62, EX1_VERRE_CM_PAR_ML, 300, 50, [100, 200, 300], EX1_V1, "fErable")


def ex1_enonce():
    t = debut()
    sirop_sur_balance(t, 1.3)
    etiq(t, 1.3, -1.15, r"sirop d’érable", ancre="north")
    brique(t, 4.7, -0.95, 0.6, 2.3, r"$1{,}5$ L")
    etiq(t, 4.7, -1.15, r"lait", ancre="north")
    etiq(t, 4.7, -1.65, r"$1{,}03$ g/mL", ancre="north", coul=GRIS, police=PETIT)
    pot(t, 7.6, -0.95, 0.62, 1.6, "fMiel", 1.35, r"$700$ g")
    etiq(t, 7.6, -1.15, r"miel", ancre="north")
    etiq(t, 7.6, -1.65, r"$1{,}4$ g/mL", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        sirop_sur_balance(t, 1.3)
        y = EX1_V1 * float(EX1_VERRE_CM_PAR_ML)
        repere(t, 1.95, 2.55, y)
        etiq(t, 2.65, y, rf"$V = {EX1_V1}$ mL", ancre="west", coul=ORANGE_TXT)
        rappel(t, 2.06, -0.565, 2.65, -0.565)
        etiq(t, 2.75, -0.565, rf"$m = {EX1_M1}$ g", ancre="west", coul=ORANGE_TXT)
        legende(t, -0.1, -1.35, [(VERT, rf"$\rho = \dfrac{{m}}{{V}} = \dfrac{{{EX1_M1}}}{{{EX1_V1}}} = {fixe(EX1_RHO1, 2)}$ g/mL"),
                                 ("otInk", r"chaque millilitre de sirop a une masse de $1{,}32$ g")])
    elif qn == 2:
        # tableau de proportionnalité : volume (mL) → masse (g)
        x0, y0, c0, c1, c2, h = 0.0, 0.0, 2.6, 1.5, 1.8, 0.62
        xs = [x0, x0 + c0, x0 + c0 + c1, x0 + c0 + c1 + c2]
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xs[0])},{f2(y0 - h)}) rectangle ({f2(xs[3])},{f2(y0 + h)});")
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xs[0])},{f2(y0)}) -- ({f2(xs[3])},{f2(y0)});")
        for xx in xs[1:3]:
            t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xx)},{f2(y0 - h)}) -- ({f2(xx)},{f2(y0 + h)});")
        cel = [(r"volume (mL)", "$1$", rf"${num(EX1_V2)}$"), (r"masse (g)", rf"${fixe(EX1_RHO2, 2)}$", rf"${num(EX1_M2)}$")]
        for r_, (a, b, c) in enumerate(cel):
            yy = y0 + h / 2 - r_ * h
            etiq(t, (xs[0] + xs[1]) / 2, yy, a)
            etiq(t, (xs[1] + xs[2]) / 2, yy, b)
            etiq(t, (xs[2] + xs[3]) / 2, yy, c, coul=VERT if r_ == 1 else "otInk")
        xa, xb = (xs[1] + xs[2]) / 2, (xs[2] + xs[3]) / 2
        t.append(rf"\draw[{ORANGE}, line width=1pt, -{{Stealth[length=2.2mm]}}] ({f2(xa + 0.2)},{f2(y0 + h + 0.08)}) .. controls ({f2(xa + 0.5)},{f2(y0 + h + 0.55)}) and ({f2(xb - 0.5)},{f2(y0 + h + 0.55)}) .. ({f2(xb - 0.2)},{f2(y0 + h + 0.08)});")
        t.append(rf"\draw[{ORANGE}, line width=1pt, -{{Stealth[length=2.2mm]}}] ({f2(xa + 0.2)},{f2(y0 - h - 0.08)}) .. controls ({f2(xa + 0.5)},{f2(y0 - h - 0.55)}) and ({f2(xb - 0.5)},{f2(y0 - h - 0.55)}) .. ({f2(xb - 0.2)},{f2(y0 - h - 0.08)});")
        etiq(t, (xa + xb) / 2, y0 + h + 0.5, rf"$\times {num(EX1_V2)}$", ancre="south", coul=ORANGE_TXT, police=PETIT)
        etiq(t, (xa + xb) / 2, y0 - h - 0.5, rf"$\times {num(EX1_V2)}$", ancre="north", coul=ORANGE_TXT, police=PETIT)
        brique(t, 7.65, -0.95, 0.55, 1.9)
        etiq(t, 7.65, -1.1, rf"${num(EX1_V2)}$ mL", ancre="north", police=PETIT)
        legende(t, -0.1, -1.55, [("otInk", rf"$1{{,}}5$ L $= {num(EX1_V2)}$ mL"),
                                 (VERT, rf"$m = \rho \times V = {fixe(EX1_RHO2, 2)} \times {num(EX1_V2)} = {num(EX1_M2)}$ g")])
    else:
        k = EX1_GRAND_CM_PAR_ML
        balance(t, 1.3, f"${EX1_M3}$ g")
        verre_doseur(t, 1.2, 0.62, k, 600, 100, [100, 200, 300, 400, 500, 600], EX1_V3, "fMiel")
        y_v, y_pot = float(EX1_V3 * k), float(EX1_POT * k)
        repere(t, 2.25, 2.75, y_v, VERT)
        etiq(t, 2.85, y_v, rf"$V = {EX1_V3}$ mL", ancre="west", coul=VERT)
        t.append(rf"\draw[{ORANGE}, line width=1pt, dash pattern=on 3pt off 2pt] (0.58,{f2(y_pot)}) -- (2.75,{f2(y_pot)});")
        etiq(t, 2.85, y_pot - 0.12, rf"le pot : ${EX1_POT}$ mL", ancre="north west", coul=ORANGE_TXT)
        legende(t, -0.1, -1.35, [(VERT, rf"$V = \dfrac{{m}}{{\rho}} = \dfrac{{{EX1_M3}}}{{{fixe(EX1_RHO3)}}} = {EX1_V3}$ mL"),
                                 ("otInk", rf"${EX1_V3}$ mL $>$ ${EX1_POT}$ mL : le pot est trop petit")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : identifier un métal
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    balance(t, 1.3, f"${EX2_M}$ g")
    cylindre_metal(t, 1.3)
    etiq(t, 1.3, -1.15, r"le cylindre de métal", ancre="north")
    eprouvette(t, 4.55, EX2_V_AVANT)
    etiq(t, 4.4, -0.35, r"avant", ancre="north")
    etiq(t, 4.4, -0.85, r"eau seule", ancre="north", coul=GRIS, police=PETIT)
    eprouvette(t, 7.35, EX2_V_APRES, objet=True)
    etiq(t, 7.2, -0.35, r"après", ancre="north")
    etiq(t, 7.2, -0.85, r"cylindre plongé", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def zoom(t, x, v, objet=False):
    """Zoom sur les graduations (tous les 1 mL) entre 44 et 76 mL ; niveau v lu au bas du ménisque."""
    k = float(EX2_ZOOM_CM_PAR_ML)

    def yv(w):
        return (w - 44) * k
    demi = 0.55
    surface(t, x - demi, x + demi, yv(v), "fEau", 0, 0.12)
    t.append(rf"\draw[{VERRE}] ({f2(x - demi)},0) -- ({f2(x - demi)},{f2(yv(76))});")
    t.append(rf"\draw[{VERRE}] ({f2(x + demi)},0) -- ({f2(x + demi)},{f2(yv(76))});")
    t.append(rf"\draw[otInk, line width=0.6pt, dash pattern=on 1.5pt off 1.5pt] ({f2(x - demi)},0) -- ({f2(x + demi)},0);")
    t.append(rf"\draw[otInk, line width=0.6pt, dash pattern=on 1.5pt off 1.5pt] ({f2(x - demi)},{f2(yv(76))}) -- ({f2(x + demi)},{f2(yv(76))});")
    for w in range(45, 76):
        lg = 0.34 if w % 10 == 0 else (0.22 if w % 5 == 0 else 0.12)
        t.append(rf"\draw[otInk, line width={0.7 if w % 5 == 0 else 0.45}pt] ({f2(x - demi)},{f2(yv(w))}) -- ({f2(x - demi + lg)},{f2(yv(w))});")
        if w % 10 == 0:
            etiq(t, x - demi - 0.06, yv(w), f"${w}$", ancre="east", coul=GRIS, police=PETIT)
    repere(t, x + demi + 0.05, x + demi + 0.45, yv(v))
    etiq(t, x + demi + 0.52, yv(v), rf"${fixe(v)}$ mL", ancre="west", coul=ORANGE_TXT)
    return yv


def ex2_corrige(qn):
    t = debut()
    if qn == 1:
        yv = zoom(t, 0.9, EX2_V_AVANT)
        zoom(t, 4.9, EX2_V_APRES)
        etiq(t, 0.9, -0.15, r"avant", ancre="north")
        etiq(t, 4.9, -0.15, r"après", ancre="north")
        etiq(t, 5.97, yv(EX2_V_APRES) - 0.32, r"lecture au bas", ancre="north west", coul=GRIS, police=PETIT)
        etiq(t, 5.97, yv(EX2_V_APRES) - 0.72, r"du ménisque", ancre="north west", coul=GRIS, police=PETIT)
        legende(t, -0.3, -0.75, [(VERT, rf"$V = {fixe(EX2_V_APRES)} - {fixe(EX2_V_AVANT)} = {fixe(EX2_V)}$ mL $= {fixe(EX2_V)}$ cm³")])
    elif qn == 2:
        a, g = 0.62, 0.1
        for i in range(4):
            for j in range(5):
                x, y = j * (a + g), i * (a + g)
                fond = "cCuivre!55" if (i, j) == (3, 4) else "fCuivre"
                t.append(rf"\draw[cCuivre!70!black, line width=0.7pt, fill={fond}] ({f2(x)},{f2(y)}) rectangle ({f2(x + a)},{f2(y + a)});")
        xr, yr = 4 * (a + g) + a, 3 * (a + g) + a / 2
        rappel(t, xr, yr, xr + 0.4, yr)
        etiq(t, xr + 0.45, yr + 0.03, r"$1$ cm³", ancre="south west", coul=ORANGE_TXT)
        etiq(t, xr + 0.45, yr - 0.03, rf"${fixe(EX2_RHO)}$ g", ancre="north west", coul=ORANGE_TXT)
        etiq(t, xr + 0.45, 0.9, rf"${EX2_V}$ cubes de $1$ cm³", ancre="west", police=TXT)
        etiq(t, xr + 0.45, 0.35, rf"en tout : ${EX2_M}$ g", ancre="west", police=TXT)
        legende(t, -0.1, -0.35, [(VERT, rf"$\rho = \dfrac{{m}}{{V}} = \dfrac{{{EX2_M}}}{{{fixe(EX2_V)}}} = {fixe(EX2_RHO)}$ g/cm³")])
    elif qn == 3:
        cube(t, 0.3, 0.0, 2.6, 2.6, "otNavy!6", r"$1$ m³\\$= 1\,000\,000$ cm³")
        etiq(t, 1.6, -0.08, r"$1$ m $= 100$ cm", ancre="north", coul=GRIS, police=PETIT)
        x2 = 4.2
        etiq(t, x2, 3.0, rf"$1$ cm³ de ce métal : ${fixe(EX2_RHO)}$ g", ancre="west")
        etiq(t, x2, 2.4, r"$1$ m³ $= 1\,000\,000$ cm³", ancre="west")
        etiq(t, x2, 1.8, r"$1$ m³ de ce métal :", ancre="west")
        etiq(t, x2, 1.2, rf"${fixe(EX2_RHO)} \times 1\,000\,000 = {num(EX2_RHO * 10 ** 6)}$ g", ancre="west")
        etiq(t, x2, 0.6, rf"$= {num(EX2_RHO_SI)}$ kg", ancre="west", coul=VERT)
        legende(t, -0.1, -0.75, [(VERT, rf"${fixe(EX2_RHO)}$ g/cm³ $= {num(EX2_RHO_SI)}$ kg/m³ : on multiplie par $1\,000$")], police=TXT)
    else:
        k = float(EX2_AXE_CM_PAR_KG_M3)
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2.2mm]}}] (0,0) -- ({f2(12500 * k)},0);")
        for v in range(0, 12001, 1000):
            lg = 0.12 if v % 2000 == 0 else 0.07
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(v * k)},{f2(-lg)}) -- ({f2(v * k)},{f2(lg)});")
            if v % 2000 == 0:
                etiq(t, v * k, -0.16, f"${num(v)}$", ancre="north", coul=GRIS, police=PETIT)
        hauteurs = {"aluminium": 0.45, "zinc": 0.45, "fer": 1.0, "cuivre": 1.55, "argent": 1.0, "plomb": 0.45}
        ancres = {"plomb": ("south west", -0.1)}
        for nom, rho in EX2_METAUX:
            x, h = rho * k, hauteurs[nom]
            coul = VERT if nom == EX2_METAL else NAVY
            t.append(rf"\fill[{coul}] ({f2(x)},0) circle (0.075);")
            rappel(t, x, 0.1, x, h - 0.05)
            ancre, dx = ancres.get(nom, ("south", 0))
            etiq(t, x + dx, h, nom, ancre=ancre, coul=coul, police=PETIT if nom != EX2_METAL else TXT)
        xm = float(EX2_RHO_SI) * k
        fleche(t, xm, -1.0, xm, -0.12, ORANGE, 1.1)
        etiq(t, xm, -1.05, rf"mesure : ${num(EX2_RHO_SI)}$ kg/m³", ancre="north", coul=ORANGE_TXT)
        etiq(t, 12500 * k + 0.08, 0, r"kg/m³", ancre="west", coul=GRIS, police=PETIT)
        legende(t, -0.1, -1.75, [(VERT, rf"la plus proche : le cuivre, ${num(dict(EX2_METAUX)[EX2_METAL])}$ kg/m³")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : flotter ou couler (la colonne de liquides)
# ---------------------------------------------------------------------------
NOMS_COURTS = {"sirop de grenadine": "sirop", "eau": "eau", "huile": "huile"}
COUL_OBJ = {"bouchon de liège": "cLiege!70", "perle bleue": "otNavy!55", "perle rouge": "otRed!65", "écrou en acier": "cAcier!80"}


def objet(t, nom, x, y):
    """Dessine un objet posé sur y (bas de l'objet)."""
    if nom == "bouchon de liège":
        bouchon(t, x, y)
    elif nom.startswith("perle"):
        perle(t, x, y + EX3_R_PERLE[nom], COUL_OBJ[nom], EX3_R_PERLE[nom])
    else:
        ecrou(t, x, y)


def verre_colonne(t, x0, objets=False):
    """Grand verre cylindrique : 100 mL de chaque liquide, couches de même hauteur, la plus dense au fond."""
    h, demi = float(EX3_COUCHE), float(EX3_DEMI)
    for k, (_, _, coul) in enumerate(EX3_LIQUIDES):
        t.append(rf"\fill[{coul}] ({f2(x0 - demi)},{f2(k * h)}) rectangle ({f2(x0 + demi)},{f2((k + 1) * h)});")
    for k in range(1, len(EX3_LIQUIDES)):
        t.append(rf"\draw[otInk!55, line width=0.6pt] ({f2(x0 - demi)},{f2(k * h)}) -- ({f2(x0 + demi)},{f2(k * h)});")
    t.append(rf"\draw[otNavy!60, line width=0.7pt] ({f2(x0 - demi)},{f2(3 * h)}) -- ({f2(x0 + demi)},{f2(3 * h)});")
    haut = 3 * h + 1.0
    t.append(rf"\draw[{VERRE}] ({f2(x0 - demi)},{f2(haut)}) -- ({f2(x0 - demi)},0) -- ({f2(x0 + demi)},0) -- ({f2(x0 + demi)},{f2(haut)});")
    places = {}
    if objets:
        xs = {"bouchon de liège": x0 - 0.65, "perle bleue": x0 + 0.25, "perle rouge": x0 - 0.45, "écrou en acier": x0 + 0.55}
        for nom, _, _ in EX3_OBJETS:
            p = position(nom)
            f = float(fraction_basse(nom))
            if p[0] == "surface":
                ybas = 3 * h - f * float(EX3_BOUCHON[1])
            elif p[0] == "entre":
                ybas = (p[1] + 1) * h - calotte(f) * EX3_R_PERLE[nom]
            else:
                ybas = 0.0
            objet(t, nom, xs[nom], ybas)
            places[nom] = (xs[nom], ybas)
    return places


def ex3_enonce():
    t = debut()
    for (nom, rho, coul), x in zip(EX3_LIQUIDES, (1.3, 4.3, 7.3)):
        bouteille(t, x, 0.5, 1.7, coul)
        etiq(t, x, -0.12, nom, ancre="north")
        etiq(t, x, -0.62, rf"${fixe(rho, 2)}$ g/mL", ancre="north", coul=GRIS, police=PETIT)
    y = -2.55
    for (nom, _, _), x in zip(EX3_OBJETS, (1.0, 3.3, 5.5, 7.7)):
        objet(t, nom, x, y)
        mots = nom.split(" ", 1)
        etiq(t, x, y - 0.12, rf"{mots[0]}\\{mots[1]}", ancre="north", police=PETIT, extra=", align=center")
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    h = float(EX3_COUCHE)
    if qn == 1:
        verre_colonne(t, 1.5)
        for k, (nom, rho, _) in enumerate(EX3_LIQUIDES):
            yy = (k + 0.5) * h
            rappel(t, 2.85, yy, 3.25, yy)
            etiq(t, 3.32, yy, rf"{NOMS_COURTS[nom]} : ${fixe(rho, 2)}$ g/mL", ancre="west")
        fleche(t, -0.3, 3 * h - 0.1, -0.3, 0.1, ORANGE, 1.1)
        etiq(t, -0.42, 3 * h - 0.1, r"moins dense", ancre="north east", coul=ORANGE_TXT, police=PETIT)
        etiq(t, -0.42, 0.1, r"plus dense", ancre="south east", coul=ORANGE_TXT, police=PETIT)
        legende(t, -2.0, -0.35, [(VERT, r"du bas vers le haut : sirop, eau, huile"),
                                 ("otInk", "$" + " > ".join(fixe(r, 2) for _, r, _ in EX3_LIQUIDES) + "$ : le plus dense va au fond")])
    elif qn == 2:
        k = float(EX3_AXE_CM)
        rangs = {nom: i for i, (nom, _, _) in enumerate(EX3_OBJETS)}
        noms = {"bouchon de liège": "bouchon", "perle bleue": "perle bleue", "perle rouge": "perle rouge", "écrou en acier": "écrou"}
        coupe = 5.55
        for nom, _, _ in EX3_OBJETS:
            y = -0.75 * rangs[nom]
            rho = float(EX3_RHO[nom])
            fin_x = rho * k if rho * k < coupe else 6.4
            if fin_x > coupe:
                t.append(rf"\fill[otNavy!12] (0,{f2(y - 0.22)}) rectangle ({f2(coupe - 0.12)},{f2(y + 0.22)});")
                t.append(rf"\fill[otNavy!12] ({f2(coupe + 0.12)},{f2(y - 0.22)}) rectangle ({f2(fin_x)},{f2(y + 0.22)});")
                t.append(rf"\draw[otInk, line width=0.6pt] ({f2(coupe - 0.2)},{f2(y - 0.3)}) -- ({f2(coupe - 0.04)},{f2(y + 0.3)});")
                t.append(rf"\draw[otInk, line width=0.6pt] ({f2(coupe + 0.04)},{f2(y - 0.3)}) -- ({f2(coupe + 0.2)},{f2(y + 0.3)});")
            else:
                t.append(rf"\fill[otNavy!12] (0,{f2(y - 0.22)}) rectangle ({f2(fin_x)},{f2(y + 0.22)});")
            t.append(rf"\fill[{COUL_OBJ[nom]}] ({f2(fin_x)},{f2(y)}) circle (0.09);")
            etiq(t, -0.1, y, noms[nom], ancre="east", police=PETIT)
            etiq(t, 0.06, y, f"${court(EX3_RHO[nom])}$", ancre="west", police=PETIT)
        bas = -0.75 * (len(EX3_OBJETS) - 1) - 0.4
        decal = {"huile": (0.45, "south east", 0.06), "eau": (0.95, "south", 0), "sirop de grenadine": (0.45, "south", 0)}
        for nom, rho, coul in EX3_LIQUIDES:
            x = float(rho) * k
            h_, ancre, dx = decal[nom]
            t.append(rf"\draw[otInk!70, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(x)},{f2(bas)}) -- ({f2(x)},0.35);")
            etiq(t, x + dx, 0.4 + h_, rf"{NOMS_COURTS[nom]} ${fixe(rho, 2)}$", ancre=ancre, police=PETIT)
            rappel(t, x, 0.4, x, 0.34 + h_)
        t.append(rf"\draw[otInk, line width=0.8pt] (0,{f2(bas)}) -- (0,0.35);")
        etiq(t, 7.0, bas - 0.1, r"en g/cm³", ancre="north east", coul=GRIS, police=PETIT)
    else:
        places = verre_colonne(t, 1.5, objets=True)
        textes = {"bouchon de liège": "bouchon : flotte sur l’huile",
                  "perle bleue": "perle bleue : entre l’huile et l’eau",
                  "perle rouge": "perle rouge : entre l’eau et le sirop",
                  "écrou en acier": "écrou : au fond"}
        cibles = {"bouchon de liège": 5.35, "perle bleue": 3.35, "perle rouge": 1.42, "écrou en acier": 0.25}
        for nom, _, _ in EX3_OBJETS:
            x, yb = places[nom]
            if nom.startswith("perle"):
                xa, ya = x + EX3_R_PERLE[nom], yb + EX3_R_PERLE[nom]
            elif nom == "bouchon de liège":
                xa, ya = x + float(EX3_BOUCHON[0]) / 2, yb + float(EX3_BOUCHON[1]) * 0.8
            else:
                xa, ya = x + EX3_ECROU[0] / 2, yb + EX3_ECROU[1] / 2
            rappel(t, xa, ya, 3.05, cibles[nom])
            etiq(t, 3.12, cibles[nom], textes[nom], ancre="west", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 (synthèse) : la marée noire
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = debut()
    t.append(r"\fill[fMer] (0,0) rectangle (8.8,2.0);")
    t.append(r"\draw[otNavy!60, line width=0.8pt] (0,2.0) -- (8.8,2.0);")
    # nappe : couche fine à la surface (épaisseur très exagérée)
    t.append(r"\fill[cPetrole!85] (3.1,2.0) .. controls (4.5,2.16) and (7.0,2.13) .. (8.4,2.0) .. controls (7.0,1.95) and (4.5,1.95) .. (3.1,2.0) -- cycle;")
    # pétrolier : coque en partie immergée, château à l'arrière
    t.append(r"\draw[otInk, line width=0.9pt, fill=otNavy!35, line join=round] (0.2,2.75) -- (0.35,1.35) -- (2.55,1.35) -- (3.05,2.75) -- cycle;")
    t.append(r"\draw[otInk, line width=0.9pt, fill=white] (0.45,2.75) rectangle (1.05,3.45);")
    t.append(r"\draw[otInk, line width=0.8pt, fill=otInk!25] (0.62,3.45) rectangle (0.82,3.8);")
    t.append(r"\draw[otNavy!60, line width=0.8pt] (0.27,2.0) -- (2.82,2.0);")
    etiq(t, 1.2, 3.12, r"pétrolier", ancre="west", police=PETIT)
    rappel(t, 6.0, 2.12, 6.0, 2.75)
    etiq(t, 6.0, 2.8, r"nappe de pétrole", ancre="south")
    etiq(t, 5.8, 0.95, r"eau de mer", coul="otNavy", police=TXT)
    etiq(t, 8.8, -0.12, r"dessin sans échelle : la nappe est en réalité bien plus mince", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        cube(t, 0.4, 0.0, 1.8, 1.8, "fPetrole")
        etiq(t, 1.3, 0.9, r"$1$ m³", police=TXT)
        etiq(t, 1.6, -0.1, r"pétrole", ancre="north")
        etiq(t, 1.6, -0.6, rf"${EX4_RHO_P}$ kg", ancre="north", coul=ORANGE_TXT)
        cube(t, 4.4, 0.0, 1.8, 1.8, "fMer")
        etiq(t, 5.3, 0.9, r"$1$ m³", police=TXT)
        etiq(t, 5.6, -0.1, r"eau de mer", ancre="north")
        etiq(t, 5.6, -0.6, rf"${num(EX4_RHO_MER_SI)}$ kg", ancre="north", coul=VERT)
        legende(t, -0.1, -1.3, [("otInk", rf"$1$ m³ $= 1\,000$ L, donc ${fixe(EX4_RHO_MER, 3)} \times 1\,000 = {num(EX4_RHO_MER_SI)}$ kg"),
                                (VERT, rf"${EX4_RHO_P} < {num(EX4_RHO_MER_SI)}$ : le pétrole flotte")], police=TXT)
    elif qn == 2:
        L, l, p = (float(v * EX4_BLOC_CM_PAR_M) for v in EX4_BLOC)
        d = p * 0.5 / math.sqrt(2)
        x0, y0 = 0.6, 0.0
        t.append(rf"\draw[otInk, line width=0.9pt, line join=round, fill=fPetrole] ({f2(x0)},{f2(y0 + l)}) -- ({f2(x0 + d)},{f2(y0 + l + d)}) -- ({f2(x0 + L + d)},{f2(y0 + l + d)}) -- ({f2(x0 + L)},{f2(y0 + l)}) -- cycle;")
        t.append(rf"\draw[otInk, line width=0.9pt, line join=round, fill=fPetrole] ({f2(x0 + L)},{f2(y0)}) -- ({f2(x0 + L + d)},{f2(y0 + d)}) -- ({f2(x0 + L + d)},{f2(y0 + l + d)}) -- ({f2(x0 + L)},{f2(y0 + l)}) -- cycle;")
        t.append(rf"\draw[otInk, line width=0.9pt, fill=fPetrole] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + L)},{f2(y0 + l)});")
        t.append(rf"\draw[otInk!70, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + d)},{f2(y0 + d)}) -- ({f2(x0 + L + d)},{f2(y0 + d)});")
        t.append(rf"\draw[otInk!70, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x0 + d)},{f2(y0 + d)}) -- ({f2(x0 + d)},{f2(y0 + l + d)});")
        etiq(t, x0 + L / 2, y0 - 0.08, rf"${EX4_BLOC[0]}$ m", ancre="north", police=PETIT)
        etiq(t, x0 - 0.08, y0 + l / 2, rf"${EX4_BLOC[1]}$ m", ancre="east", police=PETIT)
        etiq(t, x0 + L + d / 2 + 0.12, y0 + d / 2 - 0.05, rf"${EX4_BLOC[2]}$ m", ancre="north west", police=PETIT)
        etiq(t, 6.0, 1.6, rf"$V = {num(EX4_V)}$ m³", ancre="west", coul=VERT)
        etiq(t, 6.0, 1.0, rf"$= {EX4_BLOC[0]} \times {EX4_BLOC[1]} \times {EX4_BLOC[2]}$", ancre="west", police=TXT)
        legende(t, -0.1, -0.7, [("otInk", rf"$m = {num(EX4_M_T)}$ t $= {num(EX4_M_KG)}$ kg"),
                                (VERT, rf"$V = \dfrac{{m}}{{\rho}} = \dfrac{{{num(EX4_M_KG)}}}{{{EX4_RHO_P}}} = {num(EX4_V)}$ m³")])
    elif qn == 3:
        a, b = (float(v * EX4_NAPPE_CM_PAR_KM) for v in EX4_NAPPE)
        t.append(rf"\draw[otInk, line width=0.9pt, fill=fPetrole] (0,0) rectangle ({f2(a)},{f2(b)});")
        etiq(t, a / 2, -0.08, rf"${EX4_NAPPE[0]}$ km", ancre="north", police=PETIT)
        etiq(t, -0.08, b / 2, rf"${EX4_NAPPE[1]}$ km", ancre="east", police=PETIT)
        etiq(t, a / 2, b / 2 + 0.3, rf"$S = {EX4_S_KM2}$ km²", coul=VERT)
        etiq(t, a / 2, b / 2 - 0.3, r"(vue de dessus)", coul=GRIS, police=PETIT)
        etiq(t, a + 0.35, b - 0.3, r"épaisseur :", ancre="west", police=TXT)
        etiq(t, a + 0.35, b - 0.85, r"$e = 0{,}1$ mm", ancre="west", police=TXT)
        etiq(t, a + 0.35, b - 1.4, r"$= 0{,}0001$ m", ancre="west", police=TXT)
        legende(t, -0.6, -0.65, [(VERT, rf"$S = \dfrac{{V}}{{e}} = \dfrac{{{num(EX4_V)}}}{{0{{,}}0001}} = {num(EX4_S)}$ m²"),
                                 ("otInk", rf"$= {EX4_S_KM2}$ km², l’aire d’un rectangle de ${EX4_NAPPE[0]}$ km sur ${EX4_NAPPE[1]}$ km")], police=TXT)
    else:
        H, w, pas = float(EX4_CUVE_H), 0.9, 1.2
        for i in range(int(EX4_N_CUVES)):
            x = i * pas
            plein = 1 if i < EX4_N_CUVES - 1 else float(EX4_RESTE / EX4_CUVE)
            t.append(rf"\fill[fPetrole] ({f2(x)},0) rectangle ({f2(x + w)},{f2(plein * H)});")
            t.append(rf"\draw[otInk, line width=0.9pt, rounded corners=2pt] ({f2(x)},0) rectangle ({f2(x + w)},{f2(H)});")
            etiq(t, x + w / 2, -0.08, f"${i + 1}$", ancre="north", coul=GRIS, police=PETIT)
        x6 = (int(EX4_N_CUVES) - 1) * pas
        t.append(rf"\draw[{GRIS}, line width=0.8pt] (0,{f2(H + 0.15)}) -- (0,{f2(H + 0.3)}) -- ({f2(x6 - pas + w)},{f2(H + 0.3)}) -- ({f2(x6 - pas + w)},{f2(H + 0.15)});")
        etiq(t, (x6 - pas + w) / 2, H + 0.35, rf"${EX4_N_CUVES - 1} \times {EX4_CUVE} = {num((EX4_N_CUVES - 1) * EX4_CUVE)}$ m³", ancre="south", police=TXT)
        etiq(t, x6 + w / 2, H + 0.35, rf"${EX4_RESTE}$ m³", ancre="south", coul=ORANGE_TXT, police=TXT)
        legende(t, -0.1, -0.65, [("otInk", rf"$\dfrac{{{num(EX4_V)}}}{{{EX4_CUVE}}} \approx 6{{,}}67$ : $6$ cuves ne suffisent pas"),
                                 (VERT, rf"il faut ${EX4_N_CUVES}$ cuves au minimum")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Masse volumique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Calculer $\rho$, $m$ ou $V$", "Identifier un métal", "Flotter ou couler", "Synthèse : la marée noire"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite colonne de liquides à droite
    x0, demi, h = 7.3, 0.75, 0.9
    for k, (_, _, coul) in enumerate(EX3_LIQUIDES):
        t.append(rf"\fill[{coul}] ({f2(x0 - demi)},{f2(0.6 + k * h)}) rectangle ({f2(x0 + demi)},{f2(0.6 + (k + 1) * h)});")
    t.append(rf"\draw[{VERRE}] ({f2(x0 - demi)},{f2(0.6 + 3 * h + 0.5)}) -- ({f2(x0 - demi)},0.6) -- ({f2(x0 + demi)},0.6) -- ({f2(x0 + demi)},{f2(0.6 + 3 * h + 0.5)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=cLiege!70] ({f2(x0 - 0.45)},{f2(0.6 + 3 * h - 0.1)}) rectangle ({f2(x0 - 0.15)},{f2(0.6 + 3 * h + 0.26)});")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=otNavy!55] ({f2(x0 + 0.3)},{f2(0.6 + 2 * h)}) circle (0.15);")
    return fin(t)


FIGURES = {
    "sirop-lait-et-miel-masse-et-volume": ex1_enonce(),
    "masse-volumique-du-sirop-d-erable-1-32-g-par-ml": ex1_corrige(1),
    "masse-de-1-5-l-de-lait-1-545-g": ex1_corrige(2),
    "volume-de-700-g-de-miel-500-ml": ex1_corrige(3),
    "cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette": ex2_enonce(),
    "volume-du-cylindre-20-ml-par-deplacement-d-eau": ex2_corrige(1),
    "masse-volumique-du-metal-8-9-g-par-cm3": ex2_corrige(2),
    "conversion-8-9-g-par-cm3-en-8-900-kg-par-m3": ex2_corrige(3),
    "identification-du-metal-le-cuivre": ex2_corrige(4),
    "trois-liquides-et-quatre-objets": ex3_enonce(),
    "colonne-de-liquides-sirop-eau-huile": ex3_corrige(1),
    "masses-volumiques-des-objets-et-des-liquides": ex3_corrige(2),
    "position-des-objets-dans-la-colonne-de-liquides": ex3_corrige(3),
    "nappe-de-petrole-autour-d-un-petrolier": ex4_enonce(),
    "le-petrole-moins-dense-que-l-eau-de-mer": ex4_corrige(1),
    "volume-de-petrole-2-000-m3": ex4_corrige(2),
    "aire-de-la-nappe-20-km2": ex4_corrige(3),
    "sept-cuves-de-300-m3": ex4_corrige(4),
    "carte-exercices-masse-volumique": carte(),
}
