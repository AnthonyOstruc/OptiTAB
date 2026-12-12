# -*- coding: utf-8 -*-
"""Figures de la page « Quantité de matière : exercices corrigés (Seconde) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/quantite-de-matiere-seconde --planche --jobs 4

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : modèle de la molécule
d'acétone (atomes, liaisons, longueurs et angles), ion Cu²⁺ plus petit que
l'atome, barres des masses proportionnelles aux masses des atomes, barres des
nombres d'atomes et des quantités de matière à l'échelle, axes doublés (mol
et g) alignés, verres de jus d'orange mis bout à bout.

La page a 4 exercices : ex1_* (masse d'une molécule et d'un ion), ex2_* (le
ballon d'hélium), ex3_* (le bracelet en argent 925) et ex4_* (type bac : le
comprimé de vitamine C).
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
VERRE = "otInk, line width=0.9pt, line join=round"

PREAMBULE_EXTRA = r"""
\definecolor{cCarbone}{HTML}{3D4148}
\definecolor{cOxygene}{HTML}{D2453F}
\definecolor{cCuivre}{HTML}{B4683A}
\definecolor{cArgent}{HTML}{A9B1BC}
\definecolor{cSulfate}{HTML}{3F8FD8}
\definecolor{cSoufre}{HTML}{D9B43A}
\definecolor{cBallon}{HTML}{E2849E}
\definecolor{cHelium}{HTML}{8E6CC4}
\definecolor{cJus}{HTML}{F39A2B}
\colorlet{fSulfate}{cSulfate!30}
\colorlet{fCuivre}{cCuivre!35}
\colorlet{fArgent}{cArgent!55}
\colorlet{fBallon}{cBallon!50}
\colorlet{fJus}{cJus!55}
\colorlet{fComprime}{cJus!14}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) : masses des entités en kg
# ---------------------------------------------------------------------------
M_ATOME = {"H": F("1.67e-27"), "C": F("1.99e-26"), "O": F("2.66e-26"), "He": F("6.65e-27"),
           "Cu": F("1.06e-25"), "Ag": F("1.79e-25")}        # masses des atomes (kg)
M_ELECTRON = F("9.11e-31")                                   # masse d'un électron (kg)
N_A = F("6.02e23")                                           # constante d'Avogadro (mol⁻¹)
EX1_ACETONE = (("C", 3), ("H", 6), ("O", 1))                 # acétone C3H6O
EX1_ION = ("Cu", 2)                                          # Cu²⁺ : l'atome de cuivre a perdu 2 électrons
EX2_M_G = F("1.60")                                          # ballon : 1,60 g d'hélium
EX2_N_PETIT = F("0.150")                                     # petit ballon : 0,150 mol d'hélium
EX3_M_G = F("12.0")                                          # bracelet : 12,0 g
EX3_POURCENT_AG = F("92.5")                                  # argent 925 : 92,5 % d'argent en masse, le reste en cuivre
EX4_VITC = (("C", 6), ("H", 8), ("O", 6))                    # vitamine C : C6H8O6
EX4_M_MG = F(500)                                            # comprimé : 500 mg de vitamine C
EX4_V_VERRE = 200                                            # verre de jus d'orange : 200 mL…
EX4_N_VERRE = F("5.7e-4")                                    # … qui contient 5,7 × 10⁻⁴ mol de vitamine C


def arr(x, c=3):
    """x arrondi à c chiffres significatifs (le demi vers le haut, comme à la main)."""
    x = F(x)
    d = Decimal(x.numerator) / Decimal(x.denominator)
    return F(d.quantize(Decimal(1).scaleb(d.adjusted() - c + 1), rounding=ROUND_HALF_UP))


def masse(formule):
    return sum(M_ATOME[el] * k for el, k in formule)


# Grandeurs calculées, comme dans la page : chaque étape repart du résultat arrondi de l'étape précédente
EX1_M_ACETONE = masse(EX1_ACETONE)                          # 9,632 × 10⁻²⁶ kg
EX1_M_ELECTRONS = EX1_ION[1] * M_ELECTRON                   # 1,822 × 10⁻³⁰ kg
EX1_FOIS = M_ATOME["Cu"] / EX1_M_ELECTRONS                  # ≈ 5,8 × 10⁴
EX1_M_ION = M_ATOME["Cu"] - EX1_M_ELECTRONS                 # ≈ 1,06 × 10⁻²⁵ kg
EX1_RAPPORT = arr(EX1_M_ION) / arr(EX1_M_ACETONE)           # ≈ 1,10
EX2_M_KG = EX2_M_G / 1000                                   # 1,60 × 10⁻³ kg
EX2_N = EX2_M_KG / M_ATOME["He"]                            # ≈ 2,41 × 10²³ atomes
EX2_n = arr(EX2_N) / N_A                                    # ≈ 0,400 mol
EX2_M_MOLE = N_A * M_ATOME["He"]                            # ≈ 4,00 × 10⁻³ kg
EX2_N_P = EX2_N_PETIT * N_A                                 # 9,03 × 10²² atomes
EX2_M_P = EX2_N_P * M_ATOME["He"]                           # ≈ 6,00 × 10⁻⁴ kg
EX3_M_AG = EX3_M_G * EX3_POURCENT_AG / 100                  # 11,1 g
EX3_M_CU = EX3_M_G - EX3_M_AG                               # 0,900 g
EX3_N_AG = EX3_M_AG / 1000 / M_ATOME["Ag"]                  # ≈ 6,20 × 10²²
EX3_N_CU = EX3_M_CU / 1000 / M_ATOME["Cu"]                  # ≈ 8,49 × 10²¹
EX3_n_AG = arr(EX3_N_AG) / N_A                              # ≈ 0,103 mol
EX3_n_CU = arr(EX3_N_CU) / N_A                              # ≈ 1,41 × 10⁻² mol
EX3_TOTAL = arr(EX3_N_AG) + arr(EX3_N_CU)                   # 7,049 × 10²² atomes
EX3_PART_CU = arr(EX3_N_CU) / EX3_TOTAL                     # ≈ 0,120
EX4_M_VITC = masse(EX4_VITC)                                # ≈ 2,92 × 10⁻²⁵ kg
EX4_M_KG = EX4_M_MG / 10 ** 6                               # 5,00 × 10⁻⁴ kg
EX4_N = EX4_M_KG / arr(EX4_M_VITC)                          # ≈ 1,71 × 10²¹ molécules
EX4_n = arr(EX4_N) / N_A                                    # ≈ 2,84 × 10⁻³ mol
EX4_VERRES = arr(EX4_n) / EX4_N_VERRE                       # ≈ 4,98 verres

# Échelles des dessins (relues par verifier.py)
EX1_BARRE_CM = F(4, 5)          # barre des masses de l'acétone : 0,8 cm pour 10⁻²⁶ kg
EX1_COMP_CM = F(3, 5)           # barres de comparaison : 0,6 cm pour 10⁻²⁶ kg
EX2_MOLE_CM = F(38, 5)          # une mole d'hélium : 7,6 cm
EX2_AXES_CM = F(37, 5)          # axes doublés : 7,4 cm pour une mole (et pour sa masse)
EX3_MASSE_CM = F(31, 50)        # barre du bracelet : 0,62 cm par gramme
EX3_N_CM = F(23, 200)           # barres des nombres d'atomes : 0,115 cm pour 10²¹ atomes
EX3_POURCENT_CM = F(19, 250)    # barres de 100 % : 0,076 cm par point de pourcentage
EX4_BARRE_CM = F(27, 100)       # barre des masses de la vitamine C : 0,27 cm pour 10⁻²⁶ kg
EX4_MOL_CM = F(13, 5)           # comprimé et verres : 2,6 cm pour 10⁻³ mol
# Modèle moléculaire de l'acétone : longueurs proportionnelles aux liaisons réelles (C–C 154 pm, C=O 121 pm, C–H 109 pm)
EX1_LIAISON_CM = {"C-C": F(92, 100), "C=O": F(92, 100) * 121 / 154, "C-H": F(92, 100) * 109 / 154}
RAYON = {"C": 0.26, "O": 0.24, "H": 0.17, "Cu": 0.75, "He": 0.1, "Ag": 0.2}
EX4_BOULES = 0.65               # atomes de la vitamine C dessinés aux deux tiers de ceux de l'acétone
RAYON_ION_CU = 0.45             # l'ion Cu²⁺ (73 pm) est plus petit que l'atome de cuivre (128 pm)


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}400."""
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f"{q}".replace(".", "{,}")


def sci(x, c=3):
    """Écriture scientifique à c chiffres significatifs : 2{,}41 \\times 10^{23}."""
    v = arr(x, c)
    d = Decimal(v.numerator) / Decimal(v.denominator)
    e = d.adjusted()
    m = d.scaleb(-e).quantize(Decimal(1).scaleb(-(c - 1)))
    return f"{m}".replace(".", "{,}") + rf" \times 10^{{{e}}}"


def num(n):
    """Entier écrit à la française pour LaTeX : 58\\,000."""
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


def cote(t, x1, x2, y, texte, coul=GRIS, police=TXT):
    """Ligne de cote horizontale de x1 à x2, petits traits aux bouts, texte au-dessus."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", police=police)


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


def bulle(t, x1, y1, r1, x2, y2, r2, fond="white"):
    """Loupe : petit cercle (x1, y1, r1) sur l'objet, grand cercle (x2, y2, r2), reliés par leurs tangentes extérieures."""
    d = math.hypot(x2 - x1, y2 - y1)
    th = math.atan2(y2 - y1, x2 - x1)
    b = math.acos((r1 - r2) / d)
    for s in (1, -1):
        a = th + s * b
        t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x1 + r1 * math.cos(a))},{f2(y1 + r1 * math.sin(a))}) -- ({f2(x2 + r2 * math.cos(a))},{f2(y2 + r2 * math.sin(a))});")
    t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(x1)},{f2(y1)}) circle ({f2(r1)});")
    t.append(rf"\draw[otMuted, line width=0.9pt, fill={fond}] ({f2(x2)},{f2(y2)}) circle ({f2(r2)});")


COUL_AT = {"C": "cCarbone", "O": "cOxygene", "H": "white", "He": "cHelium!45", "Cu": "fCuivre", "Ag": "fArgent"}
TXT_AT = {"C": "white", "O": "white", "H": "otInk"}


def atome(t, x, y, el, r=None, lettre=False):
    r = RAYON[el] if r is None else r
    t.append(rf"\draw[otInk, line width=0.7pt, fill={COUL_AT[el]}] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    if lettre:
        etiq(t, x, y, el, coul=TXT_AT[el], police=PETIT)


def balance(t, x, affichage, demi=1.25):
    """Balance électronique vue de face, plateau en haut à y = 0, écran qui affiche la masse."""
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otNavy!6, rounded corners=3pt] ({f2(x - demi)},-0.95) rectangle ({f2(x + demi)},-0.12);")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!10] ({f2(x - demi + 0.15)},-0.12) rectangle ({f2(x + demi - 0.15)},0);")
    t.append(rf"\draw[otInk, line width=0.7pt, fill=white] ({f2(x - 0.75)},-0.83) rectangle ({f2(x + 0.75)},-0.3);")
    etiq(t, x, -0.565, affichage, police=AFF)


def barre_empilee(t, x0, y0, h, k, morceaux):
    """Barre horizontale faite de morceaux (valeur, fond) mis bout à bout ; k cm par unité. Renvoie les abscisses des bords."""
    bords = [x0]
    for v, fond in morceaux:
        x1 = bords[-1] + float(k * v)
        t.append(rf"\draw[otInk, line width=0.8pt, fill={fond}] ({f2(bords[-1])},{f2(y0)}) rectangle ({f2(x1)},{f2(y0 + h)});")
        bords.append(x1)
    return bords


# ---------------------------------------------------------------------------
# Exercice 1 : la masse d'une molécule et d'un ion
# ---------------------------------------------------------------------------
def modele_acetone():
    """Atomes (élément, x, y) et liaisons (a, b, ordre) du modèle plan de l'acétone, carbone central en (0, 0) :
    géométrie plane à 120° autour du carbone central, groupes CH3 en éventail."""
    cc, co, ch = (float(EX1_LIAISON_CM[c]) for c in ("C-C", "C=O", "C-H"))
    at = {"C0": ("C", 0.0, 0.0), "O": ("O", 0.0, co)}
    for nom, ang in (("C1", 210), ("C2", 330)):
        at[nom] = ("C", cc * math.cos(math.radians(ang)), cc * math.sin(math.radians(ang)))
    liaisons = [("C0", "O", 2), ("C0", "C1", 1), ("C0", "C2", 1)]
    for c, angles in (("C1", (150, 210, 270)), ("C2", (30, -30, 270))):
        _, xc, yc = at[c]
        for k, ang in enumerate(angles):
            nom = f"H{c[1]}{k}"
            at[nom] = ("H", xc + ch * math.cos(math.radians(ang)), yc + ch * math.sin(math.radians(ang)))
            liaisons.append((c, nom, 1))
    return at, liaisons


def dessine_molecule(t, x0, y0, at, liaisons):
    for a, b, ordre in liaisons:
        _, xa, ya = at[a]
        _, xb, yb = at[b]
        if ordre == 1:
            t.append(rf"\draw[otInk!70, line width=2pt] ({f2(x0 + xa)},{f2(y0 + ya)}) -- ({f2(x0 + xb)},{f2(y0 + yb)});")
        else:
            nx, ny = -(yb - ya), xb - xa
            n = math.hypot(nx, ny)
            for s in (-1, 1):
                dx, dy = s * 0.065 * nx / n, s * 0.065 * ny / n
                t.append(rf"\draw[otInk!70, line width=1.6pt] ({f2(x0 + xa + dx)},{f2(y0 + ya + dy)}) -- ({f2(x0 + xb + dx)},{f2(y0 + yb + dy)});")
    for el, x, y in at.values():
        atome(t, x0 + x, y0 + y, el)


def flacon(t, x, texte1, texte2, demi=0.88):
    """Flacon de laboratoire posé sur y = 0 : corps, épaule, col et bouchon ; étiquette blanche."""
    t.append(rf"\fill[otNavy!7] ({f2(x - demi)},0) rectangle ({f2(x + demi)},1.75);")
    t.append(rf"\draw[{VERRE}] ({f2(x - 0.2)},2.75) -- ({f2(x - 0.2)},2.45) -- ({f2(x - demi)},2.05) -- ({f2(x - demi)},0) -- ({f2(x + demi)},0) -- ({f2(x + demi)},2.05) -- ({f2(x + 0.2)},2.45) -- ({f2(x + 0.2)},2.75);")
    t.append(rf"\fill[otInk!70, rounded corners=1pt] ({f2(x - 0.26)},2.75) rectangle ({f2(x + 0.26)},3.05);")
    t.append(rf"\draw[otInk, line width=0.6pt, fill=white] ({f2(x - demi + 0.12)},0.3) rectangle ({f2(x + demi - 0.12)},1.4);")
    etiq(t, x, 1.07, texte1, police=TXT)
    etiq(t, x, 0.62, texte2, police=TXT)


def becher(t, x, demi, haut, niveau, fond):
    """Bécher posé sur y = 0, rempli jusqu'au niveau, bec verseur à gauche."""
    t.append(rf"\fill[{fond}] ({f2(x - demi)},0) rectangle ({f2(x + demi)},{f2(niveau)});")
    t.append(rf"\draw[otNavy!60, line width=0.7pt] ({f2(x - demi)},{f2(niveau)}) -- ({f2(x + demi)},{f2(niveau)});")
    t.append(rf"\draw[{VERRE}] ({f2(x - demi - 0.18)},{f2(haut + 0.12)}) -- ({f2(x - demi)},{f2(haut)}) -- ({f2(x - demi)},0) -- ({f2(x + demi)},0) -- ({f2(x + demi)},{f2(haut)});")


IONS_SOLUTION = [("Cu", -0.55, 0.45), ("S", 0.35, 0.55), ("Cu", 0.5, -0.25), ("S", -0.35, -0.45), ("Cu", -0.1, 0.05), ("S", 0.05, -0.8)]


def ion_solution(t, x, y, genre):
    if genre == "Cu":
        t.append(rf"\draw[otInk, line width=0.6pt, fill=cCuivre!80] ({f2(x)},{f2(y)}) circle (0.13);")
    else:
        t.append(rf"\draw[otInk, line width=0.6pt, fill=cSoufre!80] ({f2(x)},{f2(y)}) circle (0.2);")


def ex1_enonce():
    t = debut()
    flacon(t, 1.2, r"acétone", r"$\mathrm{C_3H_6O}$")
    etiq(t, 1.2, -0.12, r"flacon d’acétone", ancre="north", police=PETIT)
    becher(t, 4.55, 0.95, 2.2, 1.45, "fSulfate")
    etiq(t, 4.55, -0.12, r"solution de", ancre="north", police=PETIT)
    etiq(t, 4.55, -0.5, r"sulfate de cuivre", ancre="north", police=PETIT)
    bx, by, br = 7.6, 1.65, 1.2
    bulle(t, 4.95, 0.75, 0.22, bx, by, br, fond="fSulfate!60")
    for genre, dx, dy in IONS_SOLUTION:
        ion_solution(t, bx + dx, by + dy, genre)
    yl = by - br - 0.3
    ion_solution(t, 6.55, yl, "Cu")
    etiq(t, 6.75, yl, r"ion $\mathrm{Cu^{2+}}$", ancre="west", police=PETIT)
    ion_solution(t, 6.55, yl - 0.5, "S")
    etiq(t, 6.83, yl - 0.5, r"ion $\mathrm{SO_4^{2-}}$", ancre="west", police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        at, liaisons = modele_acetone()
        dessine_molecule(t, 1.85, 1.3, at, liaisons)
        lignes = [("C", r"$3$ atomes de carbone"), ("H", r"$6$ atomes d’hydrogène"), ("O", r"$1$ atome d’oxygène")]
        for k, (el, texte) in enumerate(lignes):
            y = 2.15 - 0.62 * k
            atome(t, 4.3, y, el)
            etiq(t, 4.7, y, texte, ancre="west")
        k = EX1_BARRE_CM * 10 ** 26
        morceaux = [(n * M_ATOME[el], {"C": "cCarbone!20", "H": "white", "O": "cOxygene!25"}[el]) for el, n in EX1_ACETONE]
        bords = barre_empilee(t, 0.3, -1.15, 0.55, k, morceaux)
        for (el, n), xa, xb in zip(EX1_ACETONE, bords, bords[1:]):
            etiq(t, (xa + xb) / 2, -0.55, rf"${n}$ {el}", ancre="south", police=PETIT)
            valeur = {"C": r"5{,}97", "H": r"1{,}002", "O": r"2{,}66"}[el]
            etiq(t, (xa + xb) / 2, -1.2, f"${valeur}$", ancre="north", police=PETIT)
        etiq(t, 0.3, -1.65, r"masses en $10^{-26}$ kg", ancre="north west", coul=GRIS, police=PETIT)
        legende(t, 0.3, -2.15, [("otInk", r"$5{,}97 + 1{,}002 + 2{,}66 = 9{,}632$"),
                                (VERT, rf"$m \approx {sci(EX1_M_ACETONE)}$ kg")], police=TXT)
    elif qn == 2:
        xa, xi, y = 1.15, 6.45, 0.95
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fCuivre] ({f2(xa)},{f2(y)}) circle ({f2(RAYON['Cu'])});")
        etiq(t, xa, y, r"$\mathrm{Cu}$", police=AFF)
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fCuivre] ({f2(xi)},{f2(y)}) circle ({f2(RAYON_ION_CU)});")
        etiq(t, xi, y, r"$\mathrm{Cu^{2+}}$", police=PETIT)
        fleche(t, xa + RAYON["Cu"] + 0.15, y, xi - RAYON_ION_CU - 0.15, y, GRIS, 1.1)
        etiq(t, (xa + xi) / 2, y + 0.1, rf"perd ${EX1_ION[1]}$ électrons", ancre="south", police=TXT)
        for dx in (-0.25, 0.25):
            t.append(rf"\fill[otNavy] ({f2((xa + xi) / 2 + dx)},{f2(y - 0.35)}) circle (0.075);")
        etiq(t, (xa + xi) / 2, y - 0.5, rf"${sci(EX1_M_ELECTRONS, 4)}$ kg", ancre="north", coul=NAVY, police=PETIT)
        etiq(t, xa, y - RAYON["Cu"] - 0.12, rf"${sci(M_ATOME['Cu'])}$ kg", ancre="north")
        etiq(t, xi, y - RAYON["Cu"] - 0.12, rf"$\approx {sci(EX1_M_ION)}$ kg", ancre="north")
        legende(t, -0.2, -0.7, [("otInk", rf"$2 \times 9{{,}}11 \times 10^{{-31}} = {sci(EX1_M_ELECTRONS, 4)}$ kg"),
                                (VERT, rf"$\dfrac{{{sci(M_ATOME['Cu'])}}}{{{sci(EX1_M_ELECTRONS, 4)}}} \approx {sci(EX1_FOIS, 2)}$ : négligeable")], police=TXT)
    else:
        k, x0 = float(EX1_COMP_CM), 2.2
        barres = [(r"acétone", EX1_M_ACETONE, "otNavy!18", 1.1), (r"ion $\mathrm{Cu^{2+}}$", EX1_M_ION, "fCuivre", 0.3)]
        for nom, m, fond, y in barres:
            x1 = x0 + k * float(m * 10 ** 26)
            t.append(rf"\draw[otInk, line width=0.8pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x1)},{f2(y + 0.5)});")
            etiq(t, x0 - 0.1, y + 0.25, nom, ancre="east")
            etiq(t, x1 - 0.08, y + 0.25, f"${dec(m * 10 ** 26, 2 if m < F(1, 10 ** 25) else 1)}$", ancre="east", police=AFF)
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0)},0.1) -- ({f2(x0 + 11 * k)},0.1);")
        for v in range(0, 11, 2):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 + v * k)},0.02) -- ({f2(x0 + v * k)},0.18);")
            etiq(t, x0 + v * k, -0.02, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 + 5.5 * k, -0.4, r"masse en $10^{-26}$ kg", ancre="north", coul=GRIS, police=PETIT)
        legende(t, 0.3, -0.95, [(VERT, rf"$\dfrac{{10{{,}}6}}{{9{{,}}63}} \approx {dec(EX1_RAPPORT, 2)}$ : l’ion est le plus lourd")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le ballon d'hélium
# ---------------------------------------------------------------------------
ATOMES_BULLE = [(-0.62, 0.42), (-0.12, 0.72), (0.5, 0.55), (-0.5, -0.22), (0.1, 0.12), (0.68, -0.1), (-0.18, -0.68), (0.42, -0.62), (-0.88, 0.05)]


def ballon(t, x, y, rx, ry):
    """Ballon de baudruche (ellipse) avec son nœud et sa ficelle jusqu'à y = 0."""
    t.append(rf"\draw[cBallon!70!black, line width=0.9pt, fill=fBallon] ({f2(x)},{f2(y)}) ellipse ({f2(rx)} and {f2(ry)});")
    t.append(rf"\draw[cBallon!70!black, line width=0.9pt, fill=cBallon] ({f2(x)},{f2(y - ry)}) -- ({f2(x - 0.1)},{f2(y - ry - 0.13)}) -- ({f2(x + 0.1)},{f2(y - ry - 0.13)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x)},{f2(y - ry - 0.13)}) .. controls ({f2(x + 0.25)},{f2((y - ry) * 0.6)}) and ({f2(x - 0.15)},{f2((y - ry) * 0.3)}) .. ({f2(x + 0.1)},0);")
    t.append(rf"\draw[white, line width=1.6pt, line cap=round] ({f2(x - rx * 0.62)},{f2(y + ry * 0.28)}) arc (160:120:{f2(rx * 0.7)} and {f2(ry * 0.7)});")


def ex2_enonce():
    t = debut()
    x = 0.95
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!12] ({f2(x - 0.45)},0) -- ({f2(x - 0.45)},2.2) arc (180:0:0.45) -- ({f2(x + 0.45)},0) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=otInk!45] ({f2(x - 0.12)},2.65) rectangle ({f2(x + 0.12)},2.92);")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=otInk!45] ({f2(x - 0.32)},2.92) rectangle ({f2(x + 0.32)},3.04);")
    etiq(t, x, 1.4, r"$\mathrm{He}$", police=AFF)
    etiq(t, x, -0.12, r"bouteille d’hélium", ancre="north", police=PETIT)
    xb, yb, rx, ry = 3.35, 2.55, 0.95, 1.2
    ballon(t, xb, yb, rx, ry)
    etiq(t, xb, yb + 0.22, rf"${dec(EX2_M_G, 2)}$ g", police=AFF)
    etiq(t, xb, yb - 0.25, r"d’hélium", police=TXT)
    etiq(t, xb + 0.1, -0.12, r"ballon", ancre="north", police=PETIT)
    cx, cy, cr = 7.1, 2.45, 1.08
    bulle(t, xb + 0.58, yb + 0.6, 0.2, cx, cy, cr)
    for dx, dy in ATOMES_BULLE:
        atome(t, cx + dx, cy + dy, "He", lettre=False)
    etiq(t, cx, cy - cr - 0.12, r"atomes d’hélium $\mathrm{He}$", ancre="north", police=PETIT)
    return fin(t)


def ex2_corrige(qn):
    t = debut()
    if qn == 1:
        bas = chaine(t, 2.6, 2.4, 5.0, [(rf"$m = {dec(EX2_M_G, 2)}$ g $= {sci(EX2_M_KG)}$ kg", NAVY),
                                        (rf"$\div\, m_{{\mathrm{{He}}}} = {sci(M_ATOME['He'])}$ kg", ORANGE),
                                        (rf"$N \approx {sci(EX2_N)}$ atomes", VERT)])
        legende(t, 0.1, bas - 0.35, [("otInk", rf"${dec(EX2_M_G, 2)} \div {dec(M_ATOME['He'] * 10 ** 27, 2)} \approx {dec(EX2_M_G / (M_ATOME['He'] * 10 ** 27), 3)}$ et $10^{{-3}} \div 10^{{-27}} = 10^{{24}}$"),
                                     (VERT, rf"$N \approx {dec(arr(EX2_N) / 10 ** 24, 3)} \times 10^{{24}} = {sci(EX2_N)}$")], police=TXT)
    elif qn == 2:
        x0, L = 0.4, float(EX2_MOLE_CM)
        xb = x0 + L * float(EX2_N / N_A)
        t.append(rf"\draw[otNavy, line width=1pt, fill=white] ({f2(x0)},0) rectangle ({f2(x0 + L)},0.62);")
        t.append(rf"\draw[otNavy, line width=1pt, fill=fBallon] ({f2(x0)},0) rectangle ({f2(xb)},0.62);")
        etiq(t, (x0 + xb) / 2, 0.31, r"ballon")
        cote(t, x0, x0 + L, 1.0, rf"$1$ mol : ${sci(N_A)}$ atomes")
        for x, txt in ((x0, r"$0$"), (xb, rf"${dec(EX2_n, 3)}$ mol"), (x0 + L, r"$1$ mol")):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x)},-0.12) -- ({f2(x)},0);")
            etiq(t, x, -0.14, txt, ancre="north", police=PETIT)
        legende(t, 0.1, -0.75, [(VERT, rf"$n = \dfrac{{{sci(EX2_N)}}}{{{sci(N_A)}}} \approx {dec(EX2_n, 3)}$ mol")], police=TXT)
    elif qn == 3:
        x0, L = 1.0, float(EX2_AXES_CM)
        xb = x0 + L * float(EX2_M_KG / EX2_M_MOLE)
        xm = x0 + L
        for y, nom, etiquettes, ancre, dy in ((1.6, r"$n$", (r"$0$", rf"${dec(EX2_n, 3)}$ mol", r"$1$ mol"), "south", 0.14),
                                              (0.0, r"$m$", (r"$0$", rf"${dec(EX2_M_G, 2)}$ g", rf"${dec(EX2_M_MOLE * 1000, 2)}$ g"), "north", -0.14)):
            t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({f2(x0)},{f2(y)}) -- ({f2(xm + 0.45)},{f2(y)});")
            etiq(t, x0 - 0.15, y, nom, ancre="east", police=LEG)
            for x, txt in zip((x0, xb, xm), etiquettes):
                t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x)},{f2(y - 0.09)}) -- ({f2(x)},{f2(y + 0.09)});")
                etiq(t, x, y + dy, txt, ancre=ancre, police=PETIT)
        for x in (xb, xm):
            t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(x)},0.14) -- ({f2(x)},1.46);")
        etiq(t, xb + 0.1, 0.8, r"ballon", ancre="west", coul=GRIS, police=PETIT)
        etiq(t, xm - 0.1, 0.8, r"une mole", ancre="east", coul=GRIS, police=PETIT)
        legende(t, 0.0, -0.7, [("otInk", rf"${sci(N_A)} \times {sci(M_ATOME['He'])} \approx {sci(EX2_M_MOLE)}$ kg"),
                               (VERT, rf"une mole : ${dec(EX2_M_MOLE * 1000, 2)}$ g ; contrôle : ${dec(EX2_M_G, 2)} \div {dec(arr(EX2_n), 3)} = {dec(EX2_M_G / arr(EX2_n), 2)}$ g")], police=TXT)
    else:
        bas = chaine(t, 2.6, 3.4, 4.4, [(rf"$n = {dec(EX2_N_PETIT, 3)}$ mol", NAVY),
                                        (rf"$\times\, N_{{\mathrm{{A}}}} = {sci(N_A)}\ \mathrm{{mol^{{-1}}}}$", ORANGE),
                                        (rf"$N = {sci(EX2_N_P)}$ atomes", NAVY),
                                        (rf"$\times\, m_{{\mathrm{{He}}}} = {sci(M_ATOME['He'])}$ kg", ORANGE),
                                        (rf"$m \approx {sci(EX2_M_P)}$ kg", VERT)])
        legende(t, 0.4, bas - 0.35, [(VERT, rf"$m \approx {dec(EX2_M_P * 1000, 3)}$ g ; contrôle : ${dec(EX2_N_PETIT, 3)} \times {dec(arr(EX2_M_MOLE) * 1000, 2)} = {dec(EX2_N_PETIT * arr(EX2_M_MOLE) * 1000, 3)}$ g")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le bracelet en argent 925
# ---------------------------------------------------------------------------
EX3_BRACELET_Y = 0.4             # centre de la face du dessus : le bord bas du jonc (y − 0,1 − 0,3) touche le plateau (y = 0)


def bracelet(t, x, y):
    """Bracelet jonc posé à plat, vu un peu de dessus : anneau d'épaisseur 0,1."""
    t.append(rf"\draw[otInk, line width=0.8pt, fill=cArgent!85!black] ({f2(x)},{f2(y - 0.1)}) ellipse (1.0 and 0.3);")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=fArgent] ({f2(x)},{f2(y)}) ellipse (1.0 and 0.3);")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=white] ({f2(x)},{f2(y + 0.02)}) ellipse (0.78 and 0.19);")
    t.append(rf"\draw[white, line width=1.4pt, line cap=round] ({f2(x - 0.55)},{f2(y + 0.24)}) arc (115:80:0.9 and 0.27);")


def ex3_enonce():
    t = debut()
    balance(t, 2.0, rf"${dec(EX3_M_G, 1)}$ g")
    bracelet(t, 2.0, EX3_BRACELET_Y)
    etiq(t, 2.0, EX3_BRACELET_Y + 0.42, r"bracelet de Yasmine", ancre="south", police=PETIT)
    t.append(r"\draw[otNavy, line width=1pt, rounded corners=4pt, fill=otNavy!4] (4.15,-0.85) rectangle (8.35,1.45);")
    etiq(t, 6.25, 1.1, r"argent 925", police=AFF)
    etiq(t, 4.45, 0.55, rf"${dec(EX3_POURCENT_AG, 1)}$ \% d’argent", ancre="west")
    etiq(t, 4.45, 0.0, rf"${dec(100 - EX3_POURCENT_AG, 1)}$ \% de cuivre", ancre="west")
    etiq(t, 4.45, -0.52, r"pourcentages en masse", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        x0, k = 0.6, EX3_MASSE_CM
        bords = barre_empilee(t, x0, 0, 0.7, k, [(EX3_M_AG, "fArgent"), (EX3_M_CU, "fCuivre")])
        etiq(t, (bords[0] + bords[1]) / 2, 0.35, rf"argent : ${dec(EX3_M_AG, 1)}$ g")
        xc = (bords[1] + bords[2]) / 2
        rappel(t, xc, 0.72, xc, 1.05)
        etiq(t, xc + 0.08, 1.07, rf"cuivre : ${dec(EX3_M_CU, 3)}$ g", ancre="south east")
        etiq(t, (bords[0] + bords[1]) / 2, -0.08, rf"${dec(EX3_POURCENT_AG, 1)}$ \%", ancre="north", police=PETIT)
        etiq(t, xc, -0.08, rf"${dec(100 - EX3_POURCENT_AG, 1)}$ \%", ancre="north", police=PETIT)
        t.append(rf"\draw[otMuted, line width=0.7pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(bords[0])},-0.72) -- ({f2(bords[2])},-0.72);")
        etiq(t, (bords[0] + bords[2]) / 2, -0.8, rf"bracelet : ${dec(EX3_M_G, 1)}$ g", ancre="north", coul=GRIS, police=PETIT)
        legende(t, 0.3, -1.4, [("otInk", rf"${dec(EX3_M_G, 1)} \times {dec(EX3_POURCENT_AG, 1)} \div 100 = {dec(EX3_M_AG, 1)}$ g"),
                               (VERT, rf"${dec(EX3_M_G, 1)} - {dec(EX3_M_AG, 1)} = {dec(EX3_M_CU, 3)}$ g de cuivre")], police=TXT)
    elif qn == 2:
        x0, k = 1.6, float(EX3_N_CM)
        xag = x0 + k * float(EX3_N_AG / 10 ** 21)
        xcu = x0 + k * float(EX3_N_CU / 10 ** 21)
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fArgent] ({f2(x0)},0.9) rectangle ({f2(xag)},1.45);")
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fCuivre] ({f2(x0)},0) rectangle ({f2(xcu)},0.55);")
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},-0.15) -- ({f2(x0)},1.6);")
        etiq(t, x0 - 0.12, 1.175, r"argent", ancre="east")
        etiq(t, x0 - 0.12, 0.275, r"cuivre", ancre="east")
        etiq(t, (x0 + xag) / 2, 1.175, rf"${sci(EX3_N_AG)}$ atomes")
        etiq(t, xcu + 0.12, 0.275, rf"${sci(EX3_N_CU)}$ atomes", ancre="west")
        legende(t, 0.2, -0.45, [("otInk", rf"${dec(EX3_M_AG, 1)}$ g $= {sci(EX3_M_AG / 1000)}$ kg"),
                                ("otInk", rf"${dec(EX3_M_CU, 3)}$ g $= {sci(EX3_M_CU / 1000)}$ kg")], police=TXT)
    elif qn == 3:
        for x, nom, N_, n_ in ((2.2, "argent", EX3_N_AG, EX3_n_AG), (6.55, "cuivre", EX3_N_CU, EX3_n_CU)):
            etiq(t, x, 2.75, nom, police=AFF)
            n_txt = rf"$n \approx {dec(n_, 3)}$ mol" if n_ >= F(1, 10) else rf"$n \approx {sci(n_)}$ mol"
            chaine(t, x, 2.1, 3.6, [(rf"$N = {sci(N_)}$", NAVY), (rf"$\div\, N_{{\mathrm{{A}}}}$", ORANGE), (n_txt, VERT)])
        legende(t, 1.0, -0.15, [("otInk", rf"$N_{{\mathrm{{A}}}} = {sci(N_A)}\ \mathrm{{mol^{{-1}}}}$")], police=TXT)
    else:
        x0, k = 0.5, float(EX3_POURCENT_CM)
        part_masse = 100 - EX3_POURCENT_AG
        part_nombre = EX3_N_CU / (EX3_N_AG + EX3_N_CU) * 100
        for y, titre, cu in ((1.75, r"en masse", part_masse), (0.0, r"en nombre d’atomes", part_nombre)):
            bords = barre_empilee(t, x0, y, 0.6, k, [(100 - cu, "fArgent"), (cu, "fCuivre")])
            etiq(t, x0, y + 0.68, titre, ancre="south west", coul=GRIS, police=PETIT)
            etiq(t, (bords[0] + bords[1]) / 2, y + 0.3, rf"argent : ${dec(100 - cu, 1)}$ \%")
            etiq(t, bords[2] + 0.1, y + 0.3, rf"${dec(cu, 1)}$ \%", ancre="west", police=AFF)
        legende(t, 0.2, -0.45, [(VERT, rf"${sci(EX3_N_CU)} \div {sci(EX3_TOTAL, 4)} \approx {dec(EX3_PART_CU, 3)}$, soit ${dec(EX3_PART_CU * 100, 1)}$ \%")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le comprimé de vitamine C
# ---------------------------------------------------------------------------
def verre(t, x, y, demi_bas, demi_haut, haut, niveau, fond="fJus", epais=0.9):
    """Verre évasé posé sur y, rempli jusqu'au niveau."""
    dn = demi_bas + (demi_haut - demi_bas) * niveau / haut
    t.append(rf"\fill[{fond}] ({f2(x - demi_bas)},{f2(y)}) -- ({f2(x - dn)},{f2(y + niveau)}) -- ({f2(x + dn)},{f2(y + niveau)}) -- ({f2(x + demi_bas)},{f2(y)}) -- cycle;")
    t.append(rf"\draw[otInk, line width={epais}pt, line join=round] ({f2(x - demi_haut)},{f2(y + haut)}) -- ({f2(x - demi_bas)},{f2(y)}) -- ({f2(x + demi_bas)},{f2(y)}) -- ({f2(x + demi_haut)},{f2(y + haut)});")


def ex4_enonce():
    t = debut()
    x, y = 1.55, 0.9
    t.append(rf"\draw[otInk, line width=0.9pt, fill=fComprime] ({f2(x - 1.1)},{f2(y)}) -- ({f2(x - 1.1)},{f2(y - 0.3)}) arc (180:360:1.1 and 0.32) -- ({f2(x + 1.1)},{f2(y)});")
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white] ({f2(x)},{f2(y)}) ellipse (1.1 and 0.32);")
    etiq(t, x, y, rf"${int(EX4_M_MG)}$ mg", police=AFF)
    etiq(t, x, -0.12, r"comprimé de vitamine C", ancre="north", police=PETIT)
    etiq(t, x, -0.52, r"$\mathrm{C_6H_8O_6}$", ancre="north", police=PETIT)
    xv = 5.2
    verre(t, xv, 0, 0.55, 0.78, 2.5, 2.15)
    etiq(t, xv, 1.05, rf"${EX4_V_VERRE}$ mL", police=AFF)
    etiq(t, xv, -0.12, r"jus d’orange", ancre="north", police=PETIT)
    xo, yo, r = 7.35, 0.62, 0.62
    t.append(rf"\draw[cJus!80!black, line width=0.9pt, fill=cJus!75] ({f2(xo)},{f2(yo)}) circle ({f2(r)});")
    t.append(rf"\fill[cJus!25] ({f2(xo)},{f2(yo)}) circle ({f2(r - 0.1)});")
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        t.append(rf"\fill[cJus!65] ({f2(xo)},{f2(yo)}) -- ({f2(xo + (r - 0.15) * math.cos(a - 0.3))},{f2(yo + (r - 0.15) * math.sin(a - 0.3))}) arc ({f2(math.degrees(a - 0.3))}:{f2(math.degrees(a + 0.3))}:{f2(r - 0.15)}) -- cycle;")
    etiq(t, xo, -0.12, r"demi-orange", ancre="north", police=PETIT)
    return fin(t)


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        x = 0.45
        for el, n in EX4_VITC:
            x0 = x
            r = RAYON[el] * EX4_BOULES
            pas = 2 * r + 0.04
            for i in range(n):
                atome(t, x + r, 1.2, el, r=r)
                x += pas
            etiq(t, (x0 + x - 0.04) / 2, 0.95, rf"${n}$ {el}", ancre="north", police=PETIT)
            x += 0.35
        k = EX4_BARRE_CM * 10 ** 26
        morceaux = [(n * M_ATOME[el], {"C": "cCarbone!20", "H": "white", "O": "cOxygene!25"}[el]) for el, n in EX4_VITC]
        bords = barre_empilee(t, 0.45, -0.3, 0.55, k, morceaux)
        valeurs = {"C": r"11{,}94", "H": r"1{,}336", "O": r"15{,}96"}
        for (el, n), xa, xb in zip(EX4_VITC, bords, bords[1:]):
            if el == "H":
                rappel(t, (xa + xb) / 2, -0.32, (xa + xb) / 2, -0.62)
                etiq(t, (xa + xb) / 2, -0.62, f"${valeurs[el]}$", ancre="north", police=PETIT)
            else:
                etiq(t, (xa + xb) / 2, -0.025, f"${valeurs[el]}$", police=PETIT)
        etiq(t, 0.45, -1.1, r"masses en $10^{-26}$ kg", ancre="north west", coul=GRIS, police=PETIT)
        legende(t, 0.45, -1.6, [("otInk", r"$11{,}94 + 1{,}336 + 15{,}96 = 29{,}236$"),
                                (VERT, rf"$m \approx {sci(EX4_M_VITC)}$ kg")], police=TXT)
    elif qn == 2:
        bas = chaine(t, 2.6, 2.4, 5.0, [(rf"$m = {int(EX4_M_MG)}$ mg $= {sci(EX4_M_KG)}$ kg", NAVY),
                                        (rf"$\div\, m_{{\text{{molécule}}}} = {sci(EX4_M_VITC)}$ kg", ORANGE),
                                        (rf"$N \approx {sci(EX4_N)}$ molécules", VERT)])
        legende(t, 0.1, bas - 0.35, [("otInk", rf"${dec(EX4_M_KG * 10 ** 4, 2)} \div {dec(arr(EX4_M_VITC) * 10 ** 25, 2)} \approx {dec(EX4_M_KG * 10 ** 4 / (arr(EX4_M_VITC) * 10 ** 25), 2)}$ et $10^{{-4}} \div 10^{{-25}} = 10^{{21}}$")], police=TXT)
    elif qn == 3:
        bas = chaine(t, 2.6, 2.4, 5.0, [(rf"$N \approx {sci(EX4_N)}$ molécules", NAVY),
                                        (rf"$\div\, N_{{\mathrm{{A}}}} = {sci(N_A)}\ \mathrm{{mol^{{-1}}}}$", ORANGE),
                                        (rf"$n \approx {sci(EX4_n)}$ mol", VERT)])
        legende(t, 0.1, bas - 0.35, [("otInk", rf"${dec(arr(EX4_N) / 10 ** 21, 2)} \div {dec(N_A / 10 ** 23, 2)} \approx {dec(arr(EX4_N) / 10 ** 21 / (N_A / 10 ** 23), 3)}$ et $10^{{21}} \div 10^{{23}} = 10^{{-2}}$"),
                                     (VERT, rf"$n \approx {dec(arr(EX4_N) / 10 ** 21 / (N_A / 10 ** 23), 3)} \times 10^{{-2}} = {sci(EX4_n)}$ mol")], police=TXT)
    else:
        x0, k = 0.5, float(EX4_MOL_CM * 1000)
        xc = x0 + k * float(EX4_n)
        t.append(rf"\draw[otInk, line width=0.8pt, fill=fComprime] ({f2(x0)},1.25) rectangle ({f2(xc)},1.9);")
        etiq(t, (x0 + xc) / 2, 1.575, rf"comprimé : ${sci(EX4_n)}$ mol")
        lv = k * float(EX4_N_VERRE)
        nv = int(-(-arr(EX4_n) // EX4_N_VERRE))
        for i in range(nv):
            xa = x0 + i * lv
            t.append(rf"\draw[otInk, line width=0.8pt, fill=fJus!45] ({f2(xa)},0) rectangle ({f2(xa + lv)},0.75);")
            verre(t, xa + lv / 2, 0.1, 0.13, 0.19, 0.55, 0.45, epais=0.7)
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(xc)},1.18) -- ({f2(xc)},-0.05);")
        etiq(t, x0 + lv / 2, -0.1, rf"un verre : ${sci(EX4_N_VERRE, 2)}$ mol", ancre="north west", police=PETIT, extra=", xshift=-0.75cm")
        legende(t, 0.3, -0.7, [(VERT, rf"${sci(EX4_n)} \div {sci(EX4_N_VERRE, 2)} \approx {dec(EX4_VERRES, 2)}$ : environ ${nv}$ verres")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Quantité de matière};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Masse d’une molécule, d’un ion", r"Le ballon d’hélium", r"Le bracelet en argent 925", r"Type bac : la vitamine C"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ballon(t, 7.55, 3.55, 0.72, 0.92)
    return fin(t)


FIGURES = {
    "flacon-d-acetone-et-becher-de-sulfate-de-cuivre": ex1_enonce(),
    "masse-d-une-molecule-d-acetone": ex1_corrige(1),
    "masse-de-l-ion-cuivre-ii": ex1_corrige(2),
    "ion-cuivre-ii-plus-lourd-que-la-molecule-d-acetone": ex1_corrige(3),
    "ballon-gonfle-avec-1-60-g-d-helium": ex2_enonce(),
    "nombre-d-atomes-d-helium-du-ballon": ex2_corrige(1),
    "quantite-de-matiere-d-helium-0-400-mol": ex2_corrige(2),
    "masse-d-une-mole-d-helium-4-00-g": ex2_corrige(3),
    "petit-ballon-de-0-150-mol-d-helium": ex2_corrige(4),
    "bracelet-en-argent-925-sur-une-balance": ex3_enonce(),
    "masses-d-argent-et-de-cuivre-du-bracelet": ex3_corrige(1),
    "nombres-d-atomes-d-argent-et-de-cuivre": ex3_corrige(2),
    "quantites-de-matiere-d-argent-et-de-cuivre": ex3_corrige(3),
    "part-des-atomes-de-cuivre-12-pourcent": ex3_corrige(4),
    "comprime-de-vitamine-c-et-verre-de-jus-d-orange": ex4_enonce(),
    "masse-d-une-molecule-de-vitamine-c": ex4_corrige(1),
    "nombre-de-molecules-d-un-comprime": ex4_corrige(2),
    "quantite-de-matiere-d-un-comprime": ex4_corrige(3),
    "cinq-verres-de-jus-d-orange-pour-un-comprime": ex4_corrige(4),
    "carte-exercices-quantite-de-matiere": carte(),
}
