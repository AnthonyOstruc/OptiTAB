# -*- coding: utf-8 -*-
"""Figures de la page « Dilution : exercices corrigés (Seconde) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/dilution-seconde --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : 300 cases pour l'arrosoir,
bouchons doseurs gradués à l'échelle, teinte de la solution fille 25 fois plus
claire, 25 prélèvements de 10,0 mL dans la fiole, échelle des puissances de 10,
seuil de visibilité, volumes de sirop et d'eau gazeuse de la fontaine à soda,
barres des masses de sucres à l'échelle.

La page a 4 exercices : ex1_* (l'engrais de l'arrosoir), ex2_* (le bleu de
méthylène au laboratoire), ex3_* (la fluorescéine, de dilution en dilution) et
ex4_* (type bac : la fontaine à soda).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"

PREAMBULE_EXTRA = r"""
\definecolor{cEngrais}{HTML}{4E8A2E}
\definecolor{cEau}{HTML}{D6ECF8}
\definecolor{cBleu}{HTML}{1F4FBF}
\definecolor{cFluo}{HTML}{7CC41F}
\definecolor{cSirop}{HTML}{B5651D}
\definecolor{cCarton}{HTML}{D9B98A}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_C0 = 60                        # azote de l'engrais liquide, en g/L
EX1_V0_ML = 5                      # bouchon doseur, en mL
EX1_V1_L = F(3, 2)                 # arrosoir complété jusqu'à 1,5 L
EX1_C_SEMIS = F(2, 25)             # 0,080 g/L conseillé pour les semis
EX2_C0 = 60                        # bleu de méthylène, solution mère, en mg/L (60,0)
EX2_C1 = F(12, 5)                  # solution fille, en mg/L (2,40)
EX2_V1 = 250                       # volume de la solution fille, en mL (250,0)
EX2_PIPETTES = [5, 10, 20]         # pipettes jaugées disponibles, en mL
EX2_FIOLES = [100, 250]            # fioles jaugées disponibles, en mL
EX2_EPROUVETTES = [10, 250]        # éprouvettes graduées disponibles, en mL
EX2_ERREUR_EPR = F(1, 2)           # erreur de lecture à l'éprouvette, en mL
EX3_C0_GL = 1                      # fluorescéine, solution S0, en g/L (1,00)
EX3_VP = 10                        # prélèvement à chaque étape, en mL (10,0)
EX3_VF = 100                       # fiole jaugée, en mL (100,0)
EX3_N = 5                          # solutions S1 à S5
EX3_SEUIL = F(1, 50)               # couleur visible si C >= 0,020 mg/L
EX3_PIPETTE_MIN = 1                # plus petite pipette jaugée, en mL (1,0)
EX3_GOUTTE = F(1, 20)              # une goutte, environ 0,05 mL
EX4_V_SIROP = 1                    # volume de sirop concentré (document 1)
EX4_V_EAU = 5                      # volumes d'eau gazeuse ajoutés
EX4_C_SIROP = 630                  # sucres du sirop concentré, en g/L (document 2)
EX4_OMS = 50                       # repère de l'OMS : sucres libres par jour, en g (document 3)
EX4_GOBELET_ML = 400               # gobelet de soda, en mL
EX4_C_VISEE = 70                   # soda moins sucré, en g/L


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# Grandeurs calculées, comme dans la page
EX1_V1_ML = EX1_V1_L * 1000                            # 1 500 mL
EX1_F = EX1_V1_ML / EX1_V0_ML                          # 300
EX1_C1 = EX1_C0 / EX1_F                                # 0,20 g/L
EX1_C1_MG = EX1_C1 * 1000                              # 200 mg/L
EX1_V0_L = F(EX1_V0_ML, 1000)                          # 0,005 L
EX1_M0 = EX1_C0 * EX1_V0_L                             # 0,30 g
EX1_M1 = EX1_C1 * EX1_V1_L                             # 0,30 g
EX1_V0_SEMIS_L = EX1_C_SEMIS * EX1_V1_L / EX1_C0       # 0,002 L
EX1_V0_SEMIS = EX1_V0_SEMIS_L * 1000                   # 2,0 mL
EX1_F_SEMIS = EX1_C0 / EX1_C_SEMIS                     # 750
EX1_ERR_C = EX1_C0 * EX1_F                             # 18 000 g/L
EX1_ERR_M = EX1_C0 * EX1_V0_ML                         # 300 g
EX1_ERR_V = EX1_C0 * EX1_V1_L / EX1_C_SEMIS            # 1 125 L
EX2_F = EX2_C0 / EX2_C1                                # 25
EX2_V0 = EX2_V1 / EX2_F                                # 10 mL
EX2_M = EX2_C0 * F(EX2_V0, 1000)                       # 0,600 mg
EX2_M1 = EX2_C1 * F(EX2_V1, 1000)                      # 0,600 mg
EX2_ERR_V = EX2_V1 * EX2_F                             # 6 250 mL
EX2_ERR_PCT = EX2_ERREUR_EPR / EX2_V0 * 100            # 5 %
EX2_ERR_C = EX2_C0 * EX2_V0 / (EX2_V1 + EX2_V0)        # 2,307… mg/L
EX2_EAU = EX2_V1 - EX2_V0                              # 240 mL
EX3_C0 = EX3_C0_GL * 1000                              # 1 000 mg/L
EX3_F = F(EX3_VF, EX3_VP)                              # 10
EX3_C = [EX3_C0 / EX3_F ** k for k in range(EX3_N + 1)]   # 1 000 ; 100 ; 10 ; 1 ; 0,1 ; 0,01 mg/L
EX3_F3 = EX3_F ** 3                                    # 1 000
EX3_V_DIRECT = EX3_VF / EX3_F3                         # 0,100 mL
EX3_RAPPORT = EX3_PIPETTE_MIN / EX3_V_DIRECT           # 10
EX3_ERR_PCT = EX3_GOUTTE / EX3_V_DIRECT * 100          # 50 %
EX3_ERR_C3 = EX3_C0 / (3 * EX3_F)                      # 33,3… mg/L
EX3_M5 = EX3_C[5] * F(EX3_VF, 1000)                    # 0,00100 mg
EX3_VISIBLES = [k for k in range(1, EX3_N + 1) if EX3_C[k] >= EX3_SEUIL]   # S1 à S4
EX4_V_SODA = EX4_V_SIROP + EX4_V_EAU                   # 6 volumes
EX4_F = F(EX4_V_SODA, EX4_V_SIROP)                     # 6
EX4_C = EX4_C_SIROP / EX4_F                            # 105 g/L
EX4_GOBELET_L = F(EX4_GOBELET_ML, 1000)                # 0,400 L
EX4_M = EX4_C * EX4_GOBELET_L                          # 42 g
EX4_PART = EX4_M / EX4_OMS                             # 0,84
EX4_F2 = F(EX4_C_SIROP, EX4_C_VISEE)                    # 9
EX4_EAU2 = EX4_F2 * EX4_V_SIROP - EX4_V_SIROP          # 8 volumes d'eau
EX4_ERR_C = F(EX4_C_SIROP, EX4_V_EAU)                   # 126 g/L
EX4_ERR_C2 = EX4_C_SIROP * EX4_F                       # 3 780 g/L
EX4_ERR_M = EX4_C * EX4_GOBELET_ML                     # 42 000 g
EX4_ERR_F = EX4_V_SIROP + EX4_F2                       # 10 volumes
EX4_ERR_C3 = EX4_C_SIROP / EX4_ERR_F                   # 63 g/L
assert EX1_M0 == EX1_M1 and EX2_M == EX2_M1 and EX4_F2.denominator == 1
assert EX3_VISIBLES == [1, 2, 3, 4] and EX2_V0 in EX2_PIPETTES and EX2_V1 in EX2_FIOLES

# Échelles des dessins (relues par verifier.py)
EX1_CASE = F(3, 10)                # arrosoir : une case de 0,3 cm par bouchon de 5 mL
EX1_COLS = 20                      # 20 colonnes de 15 cases
EX1_ML = F(3, 10)                  # bouchons doseurs : 0,3 cm par mL
EX2_CASE = F(3, 10)                # fiole de 250,0 mL : 25 cases de 10,0 mL, 0,3 cm chacune
EX3_CASE = F(7, 20)                # fiole de 100,0 mL : 10 cases de 10,0 mL, 0,35 cm chacune
EX3_LOG = F(6, 5)                  # échelle des puissances de 10 : 1,2 cm par facteur 10
EX3_LOG4 = F(8, 5)                 # question 4 : 1,6 cm par facteur 10
EX3_ML = F(5)                      # question 3 : 5 cm par mL
EX4_VOL = F(9, 10)                 # un volume (sirop ou eau gazeuse) : case de 0,9 cm
EX4_VOL4 = F(4, 5)                 # question 4 : case de 0,8 cm
EX4_G = F(3, 25)                   # barres des masses de sucres : 0,12 cm par gramme


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}20 ; 1\\,500."""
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


def cote(t, x1, x2, y, texte, coul=GRIS, police=TXT, dessous=False):
    """Ligne de cote horizontale de x1 à x2, petits traits aux bouts, texte au-dessus (ou au-dessous)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    if dessous:
        etiq(t, (x1 + x2) / 2, y - 0.14, texte, ancre="north", police=police)
    else:
        etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", police=police)


def cote_v(t, x, y1, y2, texte, coul=GRIS, police=TXT, gauche=False):
    """Ligne de cote verticale de y1 à y2, texte à droite (ou à gauche)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x - 0.1)},{f2(y1)}) -- ({f2(x + 0.1)},{f2(y1)}) ({f2(x)},{f2(y1)}) -- ({f2(x)},{f2(y2)}) ({f2(x - 0.1)},{f2(y2)}) -- ({f2(x + 0.1)},{f2(y2)});")
    etiq(t, x - 0.14 if gauche else x + 0.14, (y1 + y2) / 2, texte, ancre="east" if gauche else "west", police=police)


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
            etiq(t, x + 0.18, y - lg / 2, texte, ancre="west", coul=ORANGE_TXT if coul == ORANGE else coul)
            y -= lg + haut / 2
    return y


def case(t, x, y, c, fond, coul="otInk!45", epais=0.4):
    """Case carrée de côté c, coin bas gauche en (x, y)."""
    t.append(rf"\draw[{coul}, line width={epais}pt, fill={fond}] ({f2(x)},{f2(y)}) rectangle ({f2(x + c)},{f2(y + c)});")


# ---------------------------------------------------------------------------
# Verrerie et récipients
# ---------------------------------------------------------------------------
def fiole_chemins(cx, yb, r, w, hc):
    """Fiole jaugée : panse ronde à fond plat (rayon r), col de demi-largeur w et de hauteur hc.
    Renvoie (contour ouvert, contour fermé, y du haut du col, y du bas du col)."""
    yc = yb + 0.8 * r
    a_bas = -math.degrees(math.asin(0.8))          # le fond plat touche la panse en (cx ± 0,6 r, yb)
    a_col = math.degrees(math.acos(w / r))
    y_col = yc + math.sqrt(r * r - w * w)
    y_haut = y_col + hc
    ouvert = (f"({f2(cx - w)},{f2(y_haut)}) -- ({f2(cx - w)},{f2(y_col)}) "
              f"arc[start angle={180 - a_col:.3f}, end angle={180 - a_bas:.3f}, radius={f2(r)}] "
              f"-- ({f2(cx + 0.6 * r)},{f2(yb)}) "
              f"arc[start angle={a_bas:.3f}, end angle={a_col:.3f}, radius={f2(r)}] -- ({f2(cx + w)},{f2(y_haut)})")
    return ouvert, ouvert + " -- cycle", y_haut, y_col


def fiole(t, cx, yb, r, w=0.1, hc=0.75, fond=None, coul="otInk", epais=0.8, trait=0.55):
    """Fiole jaugée remplie jusqu'au trait de jauge (si fond). Renvoie (y du haut, y du trait)."""
    ouvert, ferme, yh, ycol = fiole_chemins(cx, yb, r, w, hc)
    ytrait = ycol + trait * hc
    if fond:
        t.append(rf"\begin{{scope}}\clip {ferme};\fill[{fond}] ({f2(cx - r - 0.1)},{f2(yb - 0.1)}) rectangle ({f2(cx + r + 0.1)},{f2(ytrait)});\end{{scope}}")
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] {ouvert};")
    t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(cx - w - 0.07)},{f2(ytrait)}) -- ({f2(cx + w + 0.07)},{f2(ytrait)});")
    return yh, ytrait


def pipette(t, cx, ybas, l_bas, l_haut, rx, ry, coul="otInk", fond=None, epais=0.7):
    """Pipette jaugée verticale : pointe en ybas, tube fin, panse (rx, ry), tube fin, trait de jauge. Renvoie le haut."""
    w = 0.045
    y1 = ybas + l_bas
    yc = y1 + ry
    y2 = yc + ry
    yh = y2 + l_haut
    ytrait = y2 + 0.45 * l_haut
    f = fond or "white"
    t.append(rf"\draw[{coul}, line width={epais}pt, fill={f}] ({f2(cx - 0.012)},{f2(ybas)}) -- ({f2(cx - w)},{f2(ybas + 0.22)}) -- ({f2(cx - w)},{f2(yc)}) -- ({f2(cx + w)},{f2(yc)}) -- ({f2(cx + w)},{f2(ybas + 0.22)}) -- ({f2(cx + 0.012)},{f2(ybas)}) -- cycle;")
    if fond:
        t.append(rf"\draw[{coul}, line width={epais}pt, fill={fond}] ({f2(cx - w)},{f2(yc)}) rectangle ({f2(cx + w)},{f2(ytrait)});")
        t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(cx - w)},{f2(ytrait)}) -- ({f2(cx - w)},{f2(yh)}) ({f2(cx + w)},{f2(ytrait)}) -- ({f2(cx + w)},{f2(yh)});")
    else:
        t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(cx - w)},{f2(yc)}) -- ({f2(cx - w)},{f2(yh)}) ({f2(cx + w)},{f2(yc)}) -- ({f2(cx + w)},{f2(yh)});")
    t.append(rf"\draw[{coul}, line width={epais}pt, fill={f}] ({f2(cx)},{f2(yc)}) ellipse ({f2(rx)} and {f2(ry)});")
    t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(cx - w - 0.06)},{f2(ytrait)}) -- ({f2(cx + w + 0.06)},{f2(ytrait)});")
    return yh


def eprouvette(t, cx, yb, w, h, coul="otInk", epais=0.7):
    """Éprouvette graduée : pied, tube, graduations à gauche, bec en haut à droite."""
    t.append(rf"\draw[{coul}, line width={epais}pt, fill=otInk!8] ({f2(cx - 0.9 * w)},{f2(yb)}) rectangle ({f2(cx + 0.9 * w)},{f2(yb + 0.08)});")
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] ({f2(cx - w / 2)},{f2(yb + h)}) -- ({f2(cx - w / 2)},{f2(yb + 0.08)}) -- ({f2(cx + w / 2)},{f2(yb + 0.08)}) -- ({f2(cx + w / 2)},{f2(yb + h - 0.06)}) -- ({f2(cx + w / 2 + 0.07)},{f2(yb + h)});")
    n = 8
    for k in range(1, n + 1):
        y = yb + 0.25 + (h - 0.45) * k / n
        lg = 0.16 if k % 2 == 0 else 0.09
        t.append(rf"\draw[{coul}, line width=0.45pt] ({f2(cx - w / 2)},{f2(y)}) -- ({f2(cx - w / 2 + lg)},{f2(y)});")


def becher(t, cx, yb, w, h, fond=None, niveau=None, coul="otInk", epais=0.8):
    """Bécher : fond plat, bec à gauche ; liquide jusqu'à la hauteur niveau (au-dessus du fond)."""
    if fond:
        t.append(rf"\fill[{fond}] ({f2(cx - w / 2)},{f2(yb)}) rectangle ({f2(cx + w / 2)},{f2(yb + niveau)});")
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] ({f2(cx - w / 2 - 0.08)},{f2(yb + h + 0.04)}) -- ({f2(cx - w / 2)},{f2(yb + h - 0.06)}) -- ({f2(cx - w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb + h)});")


def flacon(t, cx, yb, w, h, fond, lignes=(), coul="otInk"):
    """Flacon : corps, épaule, col, bouchon ; étiquette blanche avec des lignes de texte."""
    yb1 = yb + 0.72 * h
    yc = yb + 0.84 * h
    t.append(rf"\draw[{coul}, line width=0.8pt, fill={fond}, line join=round] ({f2(cx - w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb1)}) -- ({f2(cx + 0.18 * w)},{f2(yc)}) -- ({f2(cx + 0.18 * w)},{f2(yb + 0.9 * h)}) -- ({f2(cx - 0.18 * w)},{f2(yb + 0.9 * h)}) -- ({f2(cx - 0.18 * w)},{f2(yc)}) -- ({f2(cx - w / 2)},{f2(yb1)}) -- cycle;")
    t.append(rf"\draw[{coul}, line width=0.8pt, fill=otInk!70, rounded corners=1.5pt] ({f2(cx - 0.23 * w)},{f2(yb + 0.9 * h)}) rectangle ({f2(cx + 0.23 * w)},{f2(yb + h)});")
    if lignes:
        n = len(lignes)
        y_haut = yb + 0.12 * h + 0.42 * n
        t.append(rf"\draw[{coul}!60, line width=0.5pt, fill=white] ({f2(cx - 0.42 * w)},{f2(yb + 0.12 * h)}) rectangle ({f2(cx + 0.42 * w)},{f2(y_haut)});")
        for k, texte in enumerate(lignes):
            etiq(t, cx, y_haut - 0.21 - 0.42 * k, texte, police=PETIT)


def bouchon(t, cx, yb, w, vmax, v, fond, k_ml, graduer=False, coul="otInk"):
    """Bouchon doseur cylindrique gradué de 1 à vmax mL (k_ml cm par mL), rempli jusqu'à v mL."""
    h = k_ml * vmax + 0.12
    if v:
        t.append(rf"\fill[{fond}] ({f2(cx - w / 2)},{f2(yb)}) rectangle ({f2(cx + w / 2)},{f2(yb + k_ml * v)});")
    t.append(rf"\draw[{coul}, line width=0.8pt, line join=round] ({f2(cx - w / 2)},{f2(yb + h)}) -- ({f2(cx - w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb)}) -- ({f2(cx + w / 2)},{f2(yb + h)});")
    if graduer:
        for k in range(1, vmax + 1):
            y = yb + k_ml * k
            t.append(rf"\draw[{coul}, line width=0.5pt] ({f2(cx + w / 2)},{f2(y)}) -- ({f2(cx + w / 2 + 0.12)},{f2(y)});")
            etiq(t, cx + w / 2 + 0.16, y, f"${k}$", ancre="west", coul=GRIS, police=PETIT)


def arrosoir(t, x0, yb, w, h, niveau=None, fond=None, coul="otInk"):
    """Arrosoir : corps, anse au-dessus, bec à droite terminé par la pomme ; eau jusqu'à niveau."""
    if fond:
        t.append(rf"\fill[{fond}] ({f2(x0)},{f2(yb)}) rectangle ({f2(x0 + w)},{f2(niveau)});")
    t.append(rf"\draw[{coul}, line width=0.9pt, rounded corners=2pt] ({f2(x0)},{f2(yb)}) rectangle ({f2(x0 + w)},{f2(yb + h)});")
    t.append(rf"\draw[{coul}, line width=1.6pt] ({f2(x0 + 0.18 * w)},{f2(yb + h)}) .. controls ({f2(x0 + 0.22 * w)},{f2(yb + h + 0.75)}) and ({f2(x0 + 0.78 * w)},{f2(yb + h + 0.75)}) .. ({f2(x0 + 0.82 * w)},{f2(yb + h)});")
    xa, ya1, ya2 = x0 + w, yb + 0.1 * h, yb + 0.3 * h
    xq, yq = x0 + w + 0.85, yb + h + 0.05
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=white, line join=round] ({f2(xa)},{f2(ya1)}) -- ({f2(xq + 0.04)},{f2(yq - 0.05)}) -- ({f2(xq - 0.04)},{f2(yq + 0.05)}) -- ({f2(xa)},{f2(ya2)});")
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=otInk!20, rotate around={{-40:({f2(xq)},{f2(yq)})}}] ({f2(xq)},{f2(yq)}) ellipse (0.07 and 0.17);")
    return xq


# ---------------------------------------------------------------------------
# Exercice 1 : l'engrais de l'arrosoir
# ---------------------------------------------------------------------------
EX1_AX, EX1_AW, EX1_AYB, EX1_AH = 5.2, 2.3, 0.5, 2.0     # arrosoir de l'énoncé


def ex1_enonce():
    t = debut()
    flacon(t, 0.95, 0.5, 1.5, 2.9, "cEngrais", [r"engrais", r"azote", rf"${EX1_C0}$ g/L"])
    etiq(t, 0.95, 0.38, r"flacon", ancre="north", police=PETIT)
    bouchon(t, 2.85, 0.5, 0.8, EX1_V0_ML, EX1_V0_ML, "cEngrais", 0.18)
    etiq(t, 2.85, 0.38, r"bouchon doseur", ancre="north", police=PETIT)
    etiq(t, 2.85, 0.0, rf"${EX1_V0_ML}$ mL", ancre="north", police=PETIT)
    niv = EX1_AYB + 0.75 * EX1_AH
    arrosoir(t, EX1_AX, EX1_AYB, EX1_AW, EX1_AH)
    t.append(rf"\draw[otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(EX1_AX)},{f2(niv)}) -- ({f2(EX1_AX + EX1_AW)},{f2(niv)});")
    etiq(t, EX1_AX + 0.12, niv + 0.06, rf"${dec(EX1_V1_L, 1)}$ L", ancre="south west", coul=NAVY, police=PETIT)
    t.append(rf"\draw[otInk!70, line width=1pt, -{{Stealth[length=2.2mm]}}] (2.85,1.65) .. controls (3.0,2.9) and (4.4,3.1) .. ({f2(EX1_AX + 0.25)},{f2(EX1_AYB + EX1_AH + 0.12)});")
    etiq(t, 3.1, 2.85, r"verser", ancre="south east", police=PETIT)
    etiq(t, EX1_AX + EX1_AW / 2, 0.38, r"compléter avec de l’eau", ancre="north", police=PETIT)
    etiq(t, EX1_AX + EX1_AW / 2, 0.0, rf"jusqu’à ${dec(EX1_V1_L, 1)}$ L", ancre="north", police=PETIT)
    etiq(t, 8.7, 3.75, r"sans échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        c = float(EX1_CASE)
        n = int(EX1_F)
        lignes = n // EX1_COLS
        x0, y0 = 0.4, 0.9
        for k in range(n):
            i, j = k % EX1_COLS, k // EX1_COLS
            case(t, x0 + c * i, y0 + c * (lignes - 1 - j), c, "cEngrais" if k == 0 else "cEau")
        etiq(t, x0 + c * EX1_COLS + 0.15, y0 + c * (lignes - 0.5), r"$1$ case :", ancre="west", police=PETIT)
        etiq(t, x0 + c * EX1_COLS + 0.15, y0 + c * (lignes - 0.5) - 0.38, rf"${EX1_V0_ML}$ mL", ancre="west", police=PETIT)
        cote(t, x0, x0 + c * EX1_COLS, y0 + c * lignes + 0.25, rf"arrosoir : $V_1 = {dec(EX1_V1_ML, 0)}$ mL")
        legende(t, 0.3, y0 - 0.25, [("otInk", rf"$F = \dfrac{{V_1}}{{V_0}} = \dfrac{{{dec(EX1_V1_ML, 0)}}}{{{EX1_V0_ML}}} = {dec(EX1_F, 0)}$"),
                                    (VERT, rf"l’arrosoir contient ${dec(EX1_F, 0)}$ bouchons")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.4, 2.6, 3.4, [(rf"$C_0 = {EX1_C0}$ g/L", NAVY),
                                        (rf"$\div\ {dec(EX1_F, 0)}$", ORANGE),
                                        (rf"$C_1 = {dec(EX1_C1, 2)}$ g/L", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"${EX1_C0} \div {dec(EX1_F, 0)} = {dec(EX1_C1, 2)}$"),
                                     ("otInk", rf"${dec(EX1_C1, 2)}$ g/L $= {dec(EX1_C1_MG, 0)}$ mg/L")], police=TXT)
    elif qn == 3:
        bouchon(t, 1.3, 1.0, 0.8, EX1_V0_ML, EX1_V0_ML, "cEngrais!30", 0.18)
        for (dx, dy) in ((-0.2, 0.2), (0.0, 0.2), (0.2, 0.2), (-0.2, 0.55), (0.0, 0.55), (0.2, 0.55)):
            t.append(rf"\fill[cEngrais!80!black] ({f2(1.3 + dx)},{f2(1.0 + dy)}) circle (0.06);")
        etiq(t, 1.3, 0.88, rf"bouchon : ${EX1_V0_ML}$ mL", ancre="north", police=PETIT)
        etiq(t, 1.3, 2.25, rf"${dec(EX1_M0, 2)}$ g", ancre="south", coul=VERT, police=AFF)
        arrosoir(t, 3.4, 1.0, 3.6, 2.0, niveau=2.5, fond="cEau")
        for (x, y) in ((3.8, 1.3), (4.9, 2.1), (5.6, 1.45), (6.6, 2.2), (4.4, 1.75), (6.2, 1.25)):
            t.append(rf"\fill[cEngrais!80!black] ({f2(x)},{f2(y)}) circle (0.06);")
        etiq(t, 5.2, 0.88, rf"arrosoir : ${dec(EX1_V1_L, 1)}$ L", ancre="north", police=PETIT)
        etiq(t, 5.2, 3.6, rf"${dec(EX1_M1, 2)}$ g", ancre="south", coul=VERT, police=AFF)
        etiq(t, 8.0, 4.0, r"sans échelle", ancre="north east", coul=GRIS, police=PETIT)
        legende(t, 0.3, 0.3, [("otInk", rf"${EX1_C0} \times {dec(EX1_V0_L, 3)} = {dec(EX1_M0, 2)}$ g"),
                              ("otInk", rf"${dec(EX1_C1, 2)} \times {dec(EX1_V1_L, 1)} = {dec(EX1_M1, 2)}$ g"),
                              (VERT, r"même masse d’azote, plus d’eau")], police=TXT)
    else:
        k = float(EX1_ML)
        for cx, v, nom in ((1.6, EX1_V0_ML, rf"plantes vertes : ${EX1_V0_ML}$ mL"), (5.2, EX1_V0_SEMIS, rf"semis : ${dec(EX1_V0_SEMIS, 1)}$ mL")):
            bouchon(t, cx, 1.0, 0.9, EX1_V0_ML, v, "cEngrais", k, graduer=True)
            etiq(t, cx, 0.88, nom, ancre="north", police=PETIT)
        etiq(t, 3.4, 1.0 + k * EX1_V0_ML + 0.35, r"graduations en mL", ancre="south", coul=GRIS, police=PETIT)
        legende(t, 0.3, 0.2, [("otInk", rf"$V_0 = \dfrac{{{dec(EX1_C_SEMIS, 3)} \times {dec(EX1_V1_L, 1)}}}{{{EX1_C0}}} = {dec(EX1_V0_SEMIS_L, 3)}$ L"),
                              (VERT, rf"$V_0 = {dec(EX1_V0_SEMIS, 1)}$ mL et $F = {EX1_C0} \div {dec(EX1_C_SEMIS, 3)} = {dec(EX1_F_SEMIS, 0)}$")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le bleu de méthylène au laboratoire
# ---------------------------------------------------------------------------
PIP_X = {5: 0.55, 10: 1.8, 20: 3.05}
PIP_R = {5: (0.09, 0.26), 10: (0.11, 0.33), 20: (0.14, 0.42)}
FIO_X = {100: 4.9, 250: 6.9}
FIO_R = {100: 0.45, 250: 0.62}
EPR = {10: (4.4, 0.24, 1.6), 250: (5.6, 0.5, 2.1)}     # cx, largeur, hauteur


def verrerie(t, choix=()):
    """Verrerie disponible ; les instruments choisis (en mL) en vert, les autres en gris si choix."""
    def c(nature, v):
        if not choix:
            return "otInk", "otInk"
        return (VERT, VERT) if (nature, v) in choix else ("otInk!35", GRIS)
    yb2 = 0.55
    for v in EX2_PIPETTES:
        trait, texte = c("pipette", v)
        rx, ry = PIP_R[v]
        pipette(t, PIP_X[v], yb2, 0.7, 0.8, rx, ry, coul=trait, epais=1.1 if trait == VERT else 0.7)
        etiq(t, PIP_X[v], yb2 - 0.1, rf"${dec(v, 1)}$ mL", ancre="north", coul=texte, police=PETIT)
    etiq(t, 1.8, -0.32, r"pipettes jaugées", ancre="north", coul=GRIS if choix else "otInk", police=PETIT)
    for v in EX2_FIOLES:
        trait, texte = c("fiole", v)
        fiole(t, FIO_X[v], yb2, FIO_R[v], w=0.1, hc=0.75, coul=trait, epais=1.2 if trait == VERT else 0.8)
        etiq(t, FIO_X[v], yb2 - 0.1, rf"${dec(v, 1)}$ mL", ancre="north", coul=texte, police=PETIT)
    etiq(t, 5.9, -0.32, r"fioles jaugées", ancre="north", coul=GRIS if choix else "otInk", police=PETIT)
    yb1 = 3.7
    for v in EX2_EPROUVETTES:
        trait, texte = c("eprouvette", v)
        cx, w, h = EPR[v]
        eprouvette(t, cx, yb1, w, h, coul=trait)
        etiq(t, cx, yb1 - 0.1, rf"${v}$ mL", ancre="north", coul=texte, police=PETIT)
    etiq(t, 5.0, yb1 - 0.5, r"éprouvettes graduées", ancre="north", coul=GRIS if choix else "otInk", police=PETIT)
    trait, texte = c("becher", 0)
    becher(t, 7.6, yb1, 0.9, 1.0, coul=trait)
    etiq(t, 7.6, yb1 - 0.1, r"bécher", ancre="north", coul=texte, police=PETIT)


def ex2_enonce():
    t = debut()
    verrerie(t)
    flacon(t, 1.1, 3.7, 1.2, 2.2, "cBleu")
    etiq(t, 1.1, 3.6, r"solution mère $S_0$", ancre="north", police=PETIT)
    etiq(t, 1.1, 3.22, rf"${dec(EX2_C0, 1)}$ mg/L", ancre="north", police=PETIT)
    return fin(t)


def ex2_corrige(qn):
    t = debut()
    if qn == 1:
        flacon(t, 1.4, 1.0, 1.3, 2.3, "cBleu")
        etiq(t, 1.4, 0.88, r"$S_0$", ancre="north", police=PETIT)
        etiq(t, 1.4, 0.5, rf"$C_0 = {dec(EX2_C0, 1)}$ mg/L", ancre="north", police=PETIT)
        part = float(100 / EX2_F)
        fiole(t, 5.6, 1.0, 0.85, w=0.12, hc=0.9, fond=f"cBleu!{part:g}")
        etiq(t, 5.6, 0.88, r"$S_1$", ancre="north", police=PETIT)
        etiq(t, 5.6, 0.5, rf"$C_1 = {dec(EX2_C1, 2)}$ mg/L", ancre="north", police=PETIT)
        fleche(t, 2.5, 2.0, 4.3, 2.0, coul=ORANGE, epais=1.2)
        etiq(t, 3.4, 2.1, rf"$\div\ {dec(EX2_F, 1)}$", ancre="south", coul=ORANGE_TXT, police=AFF)
        legende(t, 0.3, -0.15, [("otInk", rf"$F = \dfrac{{C_0}}{{C_1}} = \dfrac{{{dec(EX2_C0, 1)}}}{{{dec(EX2_C1, 2)}}} = {dec(EX2_F, 1)}$"),
                                (VERT, rf"${dec(EX2_F, 0)}$ fois moins de colorant par litre")], police=TXT)
    elif qn == 2:
        c = float(EX2_CASE)
        n = int(EX2_V1 / EX2_V0)
        x0, y0 = 0.5, 1.6
        for k in range(n):
            case(t, x0 + c * k, y0, c, "cBleu!70" if k == 0 else "cEau")
        cote(t, x0, x0 + c * n, y0 + c + 0.3, rf"fiole jaugée : $V_1 = {dec(EX2_V1, 1)}$ mL")
        fleche(t, x0 + c / 2, y0 - 0.55, x0 + c / 2, y0 - 0.05, coul=NAVY, epais=1.0)
        etiq(t, x0 + c / 2 - 0.12, y0 - 0.55, rf"$V_0 = {dec(EX2_V0, 1)}$ mL de $S_0$", ancre="north west", coul=NAVY, police=PETIT)
        etiq(t, x0 + c * n, y0 - 0.1, rf"${n}$ cases de ${dec(EX2_V0, 1)}$ mL", ancre="north east", police=PETIT)
        legende(t, 0.3, 0.6, [("otInk", rf"$V_0 = \dfrac{{V_1}}{{F}} = \dfrac{{{dec(EX2_V1, 1)}}}{{{dec(EX2_F, 1)}}} = {dec(EX2_V0, 1)}$ mL"),
                              ("otInk", rf"masse : ${dec(EX2_C0, 1)} \times {dec(F(EX2_V0, 1000), 4)} = {dec(EX2_M, 3)}$ mg")], police=TXT)
    elif qn == 3:
        verrerie(t, choix={("pipette", EX2_V0), ("fiole", EX2_V1)})
        legende(t, 0.3, -0.85, [(VERT, rf"prélever : pipette jaugée de ${dec(EX2_V0, 1)}$ mL"),
                               (VERT, rf"préparer : fiole jaugée de ${dec(EX2_V1, 1)}$ mL")], police=TXT)
    else:
        etapes = [("D", r"verser un peu de $S_0$ dans un bécher"),
                  ("B", rf"prélever ${dec(EX2_V0, 1)}$ mL à la pipette jaugée"),
                  ("F", rf"verser dans la fiole de ${dec(EX2_V1, 1)}$ mL"),
                  ("E", r"eau distillée aux trois quarts, agiter"),
                  ("A", r"compléter jusqu’au trait de jauge"),
                  ("C", r"boucher, retourner plusieurs fois")]
        y = 5.6
        for k, (lettre, texte) in enumerate(etapes):
            coul = NAVY if k < 3 else VERT
            t.append(rf"\draw[{coul}, line width=1pt, fill=white, rounded corners=4pt] (0.4,{f2(y - 0.33)}) rectangle (8.4,{f2(y + 0.33)});")
            etiq(t, 0.6, y, rf"\otMedium {lettre}", ancre="west", coul=coul)
            etiq(t, 1.05, y, texte, ancre="west")
            if k < len(etapes) - 1:
                fleche(t, 4.4, y - 0.37, 4.4, y - 0.68, coul=GRIS, epais=1.0)
            y -= 1.05
        etiq(t, 0.4, 6.05, r"prélèvement", ancre="south west", coul=NAVY, police=PETIT)
        etiq(t, 0.4, y + 0.6, r"dilution : étapes en vert", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la fluorescéine, de dilution en dilution
# ---------------------------------------------------------------------------
def ex3_enonce():
    t = debut()
    pas = 1.5
    hauts = []
    for k in range(EX3_N + 1):
        cx = 0.6 + pas * k
        yh, _ = fiole(t, cx, 0.6, 0.34, w=0.08, hc=0.6, fond="cFluo" if k == 0 else None)
        hauts.append(yh)
        etiq(t, cx, 0.48, rf"$S_{k}$", ancre="north", police=PETIT)
    etiq(t, 0.6, 0.1, rf"${dec(EX3_C0_GL, 2)}$ g/L", ancre="north", police=PETIT)
    for k in range(EX3_N):
        x1, x2 = 0.6 + pas * k + 0.12, 0.6 + pas * (k + 1) - 0.12
        t.append(rf"\draw[otInk!70, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x1)},{f2(hauts[k] + 0.1)}) .. controls ({f2(x1 + 0.35)},{f2(hauts[k] + 0.75)}) and ({f2(x2 - 0.35)},{f2(hauts[k] + 0.75)}) .. ({f2(x2)},{f2(hauts[k] + 0.1)});")
        etiq(t, (x1 + x2) / 2, hauts[k] + 0.72, rf"${dec(EX3_VP, 1)}$ mL", ancre="south", police=PETIT)
    etiq(t, 4.35, -0.35, rf"chaque fiole jaugée : ${dec(EX3_VF, 1)}$ mL", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        c = float(EX3_CASE)
        n = int(EX3_F)
        x0, y0 = 3.3, 0.4
        for k in range(n):
            t.append(rf"\draw[otInk!45, line width=0.4pt, fill={'cFluo' if k == 0 else 'cEau'}] ({f2(x0)},{f2(y0 + c * k)}) rectangle ({f2(x0 + 2 * c)},{f2(y0 + c * (k + 1))});")
        cote_v(t, x0 + 2 * c + 0.3, y0, y0 + c * n, rf"fiole : ${dec(EX3_VF, 1)}$ mL")
        etiq(t, x0 - 0.12, y0 + c / 2, rf"${dec(EX3_VP, 1)}$ mL de $S_0$", ancre="east", police=PETIT)
        etiq(t, x0 - 0.12, y0 + c * (n - 0.5), r"eau distillée", ancre="east", coul=GRIS, police=PETIT)
        legende(t, 0.3, y0 - 0.3, [("otInk", rf"$F = {dec(EX3_VF, 1)} \div {dec(EX3_VP, 1)} = {dec(EX3_F, 1)}$"),
                                   (VERT, rf"$C_1 = {dec(EX3_C0, 0)} \div {dec(EX3_F, 1)} = {dec(EX3_C[1], 0)}$ mg/L")], police=TXT)
    elif qn == 2:
        k = float(EX3_LOG)
        y0 = 0.9

        def gy(cmg):
            return y0 + k * math.log10(float(cmg))

        t.append(rf"\draw[otInk, line width=0.9pt] (1.2,{f2(gy(1) - 0.25)}) -- (1.2,{f2(gy(1000) + 0.3)});")
        for p in range(0, 4):
            y = gy(10 ** p)
            t.append(rf"\draw[otInk, line width=0.7pt] (1.1,{f2(y)}) -- (1.3,{f2(y)});")
            t.append(rf"\draw[otInk!15, line width=0.5pt] (1.3,{f2(y)}) -- (7.6,{f2(y)});")
            etiq(t, 1.02, y, f"${dec(10 ** p, 0)}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, 1.2, gy(1000) + 0.32, r"mg/L", ancre="south", coul=GRIS, police=PETIT)
        xs = [2.0 + 1.6 * j for j in range(4)]
        for j in range(4):
            x, y = xs[j], gy(EX3_C[j])
            t.append(rf"\draw[cFluo!70!black, line width=1.6pt] ({f2(x - 0.4)},{f2(y)}) -- ({f2(x + 0.4)},{f2(y)});")
            etiq(t, x, y + 0.08, rf"$S_{j}$", ancre="south", police=AFF)
            if j < 3:
                y2 = gy(EX3_C[j + 1])
                fleche(t, x + 0.45, y - 0.05, xs[j + 1] - 0.45, y2 + 0.05, coul=ORANGE, epais=1.1)
                etiq(t, (x + xs[j + 1]) / 2 + 0.12, (y + y2) / 2 + 0.05, r"$\div\ 10$", ancre="south west", coul=ORANGE_TXT, police=PETIT)
        legende(t, 0.3, y0 - 0.45, [("otInk", rf"$10 \times 10 \times 10 = {dec(EX3_F3, 0)}$"),
                                    (VERT, rf"$C_3 = {dec(EX3_C0, 0)} \div {dec(EX3_F3, 0)} = {dec(EX3_C[3], 2)}$ mg/L")], police=TXT)
    elif qn == 3:
        k = float(EX3_ML)
        x0 = 0.4
        rang = [(EX3_PIPETTE_MIN, rf"plus petite pipette jaugée : ${dec(EX3_PIPETTE_MIN, 1)}$ mL", "otInk!35", 2.9),
                (EX3_V_DIRECT, rf"prélèvement direct : ${dec(EX3_V_DIRECT, 3)}$ mL", "cFluo", 1.75),
                (EX3_GOUTTE, rf"une goutte : environ ${dec(EX3_GOUTTE, 2)}$ mL", "cEau", 0.6)]
        for v, texte, fond, y in rang:
            t.append(rf"\draw[otInk, line width=0.7pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + k * float(v))},{f2(y + 0.4)});")
            etiq(t, x0, y + 0.48, texte, ancre="south west", police=PETIT)
        legende(t, 0.3, 0.3, [("otInk", rf"${dec(EX3_VF, 1)} \div {dec(EX3_F3, 0)} = {dec(EX3_V_DIRECT, 3)}$ mL"),
                              (VERT, rf"${dec(EX3_PIPETTE_MIN, 1)} \div {dec(EX3_V_DIRECT, 3)} = {dec(EX3_RAPPORT, 0)}$ : dix fois trop petit")], police=TXT)
    else:
        k = float(EX3_LOG4)
        x0, y0 = 0.9, 1.6

        def gx(cmg):
            return x0 + k * (2 - math.log10(float(cmg)))

        xs = gx(EX3_SEUIL)
        t.append(rf"\fill[cFluo!15] ({f2(x0 - 0.3)},{f2(y0 - 0.05)}) rectangle ({f2(xs)},{f2(y0 + 1.25)});")
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0 - 0.3)},{f2(y0)}) -- ({f2(gx(EX3_C[5]) + 0.35)},{f2(y0)});")
        t.append(rf"\draw[otOrange, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(xs)},{f2(y0 - 0.25)}) -- ({f2(xs)},{f2(y0 + 1.5)});")
        etiq(t, xs, y0 + 1.55, rf"seuil : ${dec(EX3_SEUIL, 3)}$ mg/L", ancre="south", coul=ORANGE_TXT, police=PETIT)
        for j in range(1, EX3_N + 1):
            x = gx(EX3_C[j])
            visible = EX3_C[j] >= EX3_SEUIL
            t.append(rf"\fill[{'cFluo!70!black' if visible else 'otInk!35'}] ({f2(x)},{f2(y0)}) circle (0.09);")
            etiq(t, x, y0 + 0.14, rf"$S_{j}$", ancre="south", police=AFF)
            d = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}[j]
            etiq(t, x, y0 - 0.16, f"${dec(EX3_C[j], d)}$", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 - 0.3, y0 - 0.62, r"concentration en mg/L", ancre="north west", coul=GRIS, police=PETIT)
        etiq(t, (x0 - 0.3 + xs) / 2, y0 + 0.95, r"couleur visible", ancre="center", coul=VERT, police=PETIT)
        legende(t, 0.3, y0 - 1.1, [("otInk", rf"${dec(EX3_C[4], 3)} \geq {dec(EX3_SEUIL, 3)}$ : $S_4$ encore colorée"),
                                   ("otInk", rf"${dec(EX3_C[5], 4)} < {dec(EX3_SEUIL, 3)}$ : $S_5$ paraît incolore")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la fontaine à soda
# ---------------------------------------------------------------------------
def bulles(t, pts, r=0.045):
    for x, y in pts:
        t.append(rf"\draw[otInk!55, line width=0.4pt, fill=white] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def ex4_enonce():
    t = debut()
    t.append(r"\fill[otInk!10] (0.1,0.36) rectangle (8.7,0.5);")
    t.append(r"\draw[otInk!45, line width=0.6pt] (0.1,0.5) -- (8.7,0.5);")
    # le carton de sirop concentré
    t.append(r"\draw[otInk, line width=0.9pt, fill=cCarton] (0.4,0.5) rectangle (1.9,2.0);")
    t.append(r"\draw[otInk, line width=0.8pt, fill=cSirop] (0.85,1.0) rectangle (1.45,1.45);")
    etiq(t, 1.15, 0.38, r"sirop concentré", ancre="north", police=PETIT)
    # la bouteille d'eau gazeuse
    t.append(r"\draw[otInk, line width=0.9pt, fill=cEau, rounded corners=6pt] (6.9,0.5) rectangle (8.1,2.2);")
    t.append(r"\draw[otInk, line width=0.9pt, fill=otInk!25] (7.3,2.2) rectangle (7.7,2.45);")
    bulles(t, ((7.2, 0.9), (7.55, 1.3), (7.8, 0.8), (7.35, 1.75), (7.75, 1.9), (7.5, 0.65)))
    etiq(t, 7.5, 0.38, r"eau gazeuse", ancre="north", police=PETIT)
    # la tête de la fontaine, le bec et le gobelet
    t.append(r"\draw[otInk, line width=0.9pt, fill=otInk!15, rounded corners=3pt] (3.6,2.9) rectangle (5.2,3.6);")
    t.append(r"\draw[otInk, line width=0.9pt, fill=otInk!40] (4.3,2.9) -- (4.5,2.9) -- (4.46,2.6) -- (4.34,2.6) -- cycle;")
    t.append(r"\draw[cSirop, line width=1.6pt, rounded corners=8pt] (1.15,2.0) -- (1.15,3.25) -- (3.6,3.25);")
    t.append(r"\draw[otNavy!70, line width=1.6pt, rounded corners=8pt] (7.5,2.45) -- (7.5,3.25) -- (5.2,3.25);")
    t.append(r"\draw[otInk, line width=0.9pt, fill=cSirop!25] (3.95,0.5) -- (4.85,0.5) -- (5.0,1.75) -- (3.8,1.75) -- cycle;")
    bulles(t, ((4.2, 0.85), (4.5, 1.2), (4.65, 0.75), (4.3, 1.45), (4.7, 1.5)))
    t.append(r"\draw[cSirop!60, line width=1pt, dash pattern=on 2pt off 1.5pt] (4.4,2.55) -- (4.4,1.85);")
    etiq(t, 4.4, 0.38, r"gobelet", ancre="north", police=PETIT)
    etiq(t, 2.35, 3.35, rf"${EX4_V_SIROP}$ volume", ancre="south", coul=ORANGE_TXT, police=AFF)
    etiq(t, 6.35, 3.35, rf"${EX4_V_EAU}$ volumes", ancre="south", coul=NAVY, police=AFF)
    etiq(t, 4.4, 3.7, r"fontaine", ancre="south", police=PETIT)
    return fin(t)


def volumes(t, x0, y0, c, n_sirop, n_eau, haut=0.7):
    """Bande de cases d'un volume chacune : n_sirop cases de sirop puis n_eau cases d'eau gazeuse."""
    for k in range(n_sirop + n_eau):
        t.append(rf"\draw[otInk!60, line width=0.5pt, fill={'cSirop' if k < n_sirop else 'cEau'}] ({f2(x0 + c * k)},{f2(y0)}) rectangle ({f2(x0 + c * (k + 1))},{f2(y0 + haut)});")


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        c = float(EX4_VOL)
        x0, y0 = 0.7, 1.9
        n = int(EX4_V_SODA)
        volumes(t, x0, y0, c, EX4_V_SIROP, EX4_V_EAU)
        cote(t, x0, x0 + c * n, y0 + 0.7 + 0.3, rf"soda : $V_1 = {n}$ volumes")
        etiq(t, x0 + c / 2, y0 - 0.1, rf"${EX4_V_SIROP}$ volume", ancre="north", coul=ORANGE_TXT, police=PETIT)
        etiq(t, x0 + c / 2, y0 - 0.48, r"de sirop", ancre="north", coul=ORANGE_TXT, police=PETIT)
        etiq(t, x0 + c * (EX4_V_SIROP + EX4_V_EAU / 2), y0 - 0.1, rf"${EX4_V_EAU}$ volumes d’eau gazeuse", ancre="north", coul=NAVY, police=PETIT)
        legende(t, 0.3, y0 - 1.05, [("otInk", rf"$F = \dfrac{{V_1}}{{V_0}} = \dfrac{{{n}}}{{{EX4_V_SIROP}}} = {dec(EX4_F, 0)}$"),
                                    (VERT, rf"${EX4_V_SIROP} + {EX4_V_EAU} = {n}$ volumes de soda")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.4, 2.6, 3.6, [(rf"sirop : ${EX4_C_SIROP}$ g/L", NAVY),
                                        (rf"$\div\ {dec(EX4_F, 0)}$", ORANGE),
                                        (rf"soda : ${dec(EX4_C, 0)}$ g/L", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"${EX4_C_SIROP} \div {dec(EX4_F, 0)} = {dec(EX4_C, 0)}$")], police=TXT)
    elif qn == 3:
        k = float(EX4_G)
        x0 = 0.5
        for v, texte, fond, y in ((EX4_M, rf"gobelet de ${EX4_GOBELET_ML}$ mL : ${dec(EX4_M, 0)}$ g de sucres", "cSirop!60", 2.75),
                                  (EX4_OMS, rf"repère de l’OMS : ${EX4_OMS}$ g par jour", "otInk!15", 1.6)):
            t.append(rf"\draw[otInk, line width=0.7pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + k * float(v))},{f2(y + 0.45)});")
            etiq(t, x0, y + 0.53, texte, ancre="south west", police=PETIT)
        t.append(rf"\draw[otOrange, line width=1.1pt, dash pattern=on 3pt off 2pt] ({f2(x0 + k * float(EX4_M))},{f2(1.45)}) -- ({f2(x0 + k * float(EX4_M))},{f2(3.35)});")
        legende(t, 0.3, 1.25, [("otInk", rf"${dec(EX4_C, 0)} \times {dec(EX4_GOBELET_L, 3)} = {dec(EX4_M, 0)}$ g"),
                               (VERT, rf"${dec(EX4_M, 0)} \div {EX4_OMS} = {dec(EX4_PART, 2)}$, soit ${dec(EX4_PART * 100, 0)}$ \%")], police=TXT)
    else:
        c = float(EX4_VOL4)
        x0, y0 = 0.6, 1.9
        n = int(EX4_F2)
        volumes(t, x0, y0, c, EX4_V_SIROP, int(EX4_EAU2))
        cote(t, x0, x0 + c * n, y0 + 0.7 + 0.3, rf"soda à ${EX4_C_VISEE}$ g/L : ${n}$ volumes")
        etiq(t, x0 + c / 2, y0 - 0.1, rf"${EX4_V_SIROP}$", ancre="north", coul=ORANGE_TXT, police=PETIT)
        etiq(t, x0 + c * (EX4_V_SIROP + EX4_EAU2 / 2), y0 - 0.1, rf"${dec(EX4_EAU2, 0)}$ volumes d’eau gazeuse", ancre="north", coul=NAVY, police=PETIT)
        legende(t, 0.3, y0 - 0.65, [("otInk", rf"$F = {EX4_C_SIROP} \div {EX4_C_VISEE} = {dec(EX4_F2, 0)}$"),
                                    (VERT, rf"${dec(EX4_F2, 0)} - {EX4_V_SIROP} = {dec(EX4_EAU2, 0)}$ volumes d’eau gazeuse")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Dilution};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"L’engrais de l’arrosoir", r"Le bleu de méthylène au laboratoire", r"La fluorescéine, de dilution en dilution",
              r"Type bac : la fontaine à soda"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    fiole(t, 7.5, 3.55, 0.55, w=0.1, hc=0.75, fond="cBleu!30")
    pipette(t, 6.45, 3.65, 0.45, 0.55, 0.09, 0.25)
    return fin(t)


FIGURES = {
    "engrais-et-arrosoir": ex1_enonce(),
    "l-arrosoir-contient-300-bouchons": ex1_corrige(1),
    "concentration-de-l-eau-d-arrosage": ex1_corrige(2),
    "meme-masse-d-azote-0-30-g": ex1_corrige(3),
    "dose-d-engrais-pour-les-semis": ex1_corrige(4),
    "verrerie-disponible": ex2_enonce(),
    "solution-mere-et-solution-fille-de-bleu": ex2_corrige(1),
    "prelever-10-0-ml-pour-la-fiole-de-250-ml": ex2_corrige(2),
    "pipette-et-fiole-jaugees-choisies": ex2_corrige(3),
    "protocole-de-dilution-dans-l-ordre": ex2_corrige(4),
    "dilutions-successives-de-fluoresceine": ex3_enonce(),
    "premiere-dilution-au-dixieme": ex3_corrige(1),
    "facteur-de-dilution-1-000": ex3_corrige(2),
    "prelevement-direct-trop-petit": ex3_corrige(3),
    "seuil-de-visibilite-de-la-fluoresceine": ex3_corrige(4),
    "fontaine-a-soda": ex4_enonce(),
    "un-volume-de-sirop-pour-six-de-soda": ex4_corrige(1),
    "concentration-du-soda-105-g-l": ex4_corrige(2),
    "sucres-d-un-gobelet-42-g": ex4_corrige(3),
    "neuf-volumes-pour-un-soda-a-70-g-l": ex4_corrige(4),
    "carte-exercices-dilution": carte(),
}
