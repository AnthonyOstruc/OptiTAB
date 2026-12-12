# -*- coding: utf-8 -*-
"""Figures de la page « Titrage : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/titrage-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : courbes de pH calculées
exactement (électroneutralité, Ka, Ke), tangentes parallèles, demi-équivalence,
conductivité par la loi de Kohlrausch, barres et échelles à l'échelle.

La page a 4 exercices : ex1_* (l'acidité d'une huile d'olive), ex2_* (le kombucha,
titrage pH-métrique), ex3_* (le détartrant à l'acide sulfamique, titrage
conductimétrique) et ex4_* (type bac : l'acide formique des apiculteurs).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cHuile}{HTML}{F3E7A8}
\definecolor{cPotasse}{HTML}{DCE2F4}
\definecolor{cRose}{HTML}{E78AB8}
\definecolor{cSoude}{HTML}{D6E9F5}
\definecolor{cProton}{HTML}{C2185B}
\definecolor{cKombucha}{HTML}{B5651D}
\definecolor{cTangente}{HTML}{1F6FB2}
\definecolor{cAcide}{HTML}{E2662B}
\definecolor{cBase}{HTML}{7B2FBE}
\definecolor{cSigma}{HTML}{7B2FBE}
\definecolor{cDroite}{HTML}{1F6FB2}
\definecolor{cHydronium}{HTML}{C0392B}
\definecolor{cHydroxyde}{HTML}{2E7D32}
\definecolor{cSodium}{HTML}{607D8B}
\definecolor{cPoudre}{HTML}{E4E7EC}
\definecolor{cFormique}{HTML}{D29A00}
\definecolor{cDerivee}{HTML}{3F6FB5}
\definecolor{cFiole}{HTML}{DCEBF7}
\definecolor{cEau}{HTML}{BFD9EE}
"""


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
KE = 10 ** -14
M_C, M_H, M_O, M_N, M_S = F(120, 10), F(10, 10), F(160, 10), F(140, 10), F(321, 10)
EX1_M_G = F(100, 10)                   # 10,0 g d'huile d'olive
EX1_CB = F(2, 100)                     # potasse à 2,00 × 10⁻² mol/L
EX1_VE_ML = F(1100, 100)               # virage de la phénolphtaléine à 11,00 mL
EX1_AVANT_ML = F(1090, 100)            # deux gouttes avant : encore jaune pâle
EX1_EXTRA, EX1_VIERGE = F(8, 10), F(20, 10)     # seuils réglementaires : vierge extra ≤ 0,8 %, vierge ≤ 2,0 %
EX1_ECHELLE = F(28, 10)                # échelle d'acidité tracée de 0 à 2,8 %
EX2_VA_ML = F(200, 10)                 # 20,0 mL de kombucha
EX2_CB = F(100, 1000)                  # soude à 0,100 mol/L
EX2_CA = F(750, 10000)                 # acide éthanoïque : 7,50 × 10⁻² mol/L (pour tracer la courbe)
EX2_PKA = 4.76                         # acide éthanoïque
EX2_PKAS = (("acide citrique", F(31, 10)), ("acide gluconique", F(39, 10)), ("acide éthanoïque", F(48, 10)))
EX3_M_G = F(500, 1000)                 # 0,500 g de poudre
EX3_FIOLE_ML = F(2500, 10)             # fiole jaugée de 250,0 mL
EX3_PRISE_ML = F(200, 10)              # 20,0 mL titrés
EX3_EAU_ML = 200                       # environ 200 mL d'eau ajoutés
EX3_CB = F(5, 100)                     # soude à 5,00 × 10⁻² mol/L
EX3_VE_ML = F(80, 10)                  # 8,0 mL (intersection des droites)
EX3_LAMBDA = {"H3O": F(350, 10), "HO": F(199, 10), "Na": F(50, 10)}   # mS·m²/mol
EX3_LAMBDA_A = 4.83                    # ion sulfamate (courbe seulement, ion spectateur)
EX3_ETIQUETTE = 97                     # « acide sulfamique : 97 % »
EX4_POURCENT = 60                      # acide formique 60 % en masse
EX4_RHO = F(114, 100)                  # 1,14 g/mL
EX4_PIPETTE_ML, EX4_FIOLE_ML = F(100, 100), F(5000, 10)    # 1,00 mL → 500,0 mL
EX4_VA_ML = F(100, 10)                 # 10,0 mL titrés
EX4_CB = F(200, 10000)                 # soude à 2,00 × 10⁻² mol/L
EX4_VE_ML = F(149, 10)                 # 14,9 mL (pic de la dérivée)
EX4_PKA = 3.75                         # acide méthanoïque (formique)
EX4_U_VE, EX4_U_VA, EX4_U_CB = F(10, 100), F(2, 100), F(2, 10000)

# Grandeurs calculées, comme dans la page
M_OLEIQUE = 18 * M_C + 34 * M_H + 2 * M_O                 # 282 g/mol
M_ETHANOIQUE = 2 * M_C + 4 * M_H + 2 * M_O                # 60,0 g/mol
M_SULFAMIQUE = 3 * M_H + M_N + M_S + 3 * M_O              # 97,1 g/mol
M_FORMIQUE = M_C + 2 * M_H + 2 * M_O                      # 46,0 g/mol
EX1_N = EX1_CB * EX1_VE_ML / 1000                         # 2,20 × 10⁻⁴ mol
EX1_MA = EX1_N * M_OLEIQUE                                # 0,06204 g, arrondi à 6,20 × 10⁻² g
EX1_ACIDITE = arrondi(EX1_MA, 4) / EX1_M_G * 100          # 0,620 %
EX2_VE_ML = EX2_CA * EX2_VA_ML / EX2_CB                   # 15,0 mL
EX2_N = EX2_CB * EX2_VE_ML / 1000                         # 1,50 × 10⁻³ mol
EX2_CM = EX2_CA * M_ETHANOIQUE                            # 4,50 g/L
EX3_N = EX3_CB * EX3_VE_ML / 1000                         # 4,00 × 10⁻⁴ mol dans 20,0 mL
EX3_NTOT = EX3_N * EX3_FIOLE_ML / EX3_PRISE_ML            # 5,00 × 10⁻³ mol
EX3_MPUR = EX3_NTOT * M_SULFAMIQUE                        # 0,4855 g
EX3_PURETE = arrondi(EX3_MPUR / EX3_M_G * 100, 0)         # 97 %
EX4_C0_ETIQ = F(EX4_POURCENT, 100) * EX4_RHO * 1000 / M_FORMIQUE     # 14,87 mol/L
EX4_F = EX4_FIOLE_ML / EX4_PIPETTE_ML                     # 500
EX4_CA_VRAI = EX4_C0_ETIQ / EX4_F                         # concentration réelle de la solution diluée (courbe)
EX4_CA = EX4_CB * EX4_VE_ML / EX4_VA_ML                   # 2,98 × 10⁻² mol/L
EX4_C0 = EX4_F * EX4_CA                                   # 14,9 mol/L
EX4_W = EX4_C0 * M_FORMIQUE / (EX4_RHO * 1000) * 100      # 60,1 %


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}92 ; 1\\,140."""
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


# ---------------------------------------------------------------------------
# Chimie : pH exact d'un acide faible titré par une base forte, conductivité
# ---------------------------------------------------------------------------
def ph_titrage(ca, va, cb, vb, pka):
    """pH du mélange : électroneutralité [Na⁺] + [H₃O⁺] = [A⁻] + [HO⁻], résolue par dichotomie sur log [H₃O⁺]."""
    ka = 10 ** -pka
    v = float(va) + float(vb)
    na, ct = float(cb) * float(vb) / v, float(ca) * float(va) / v
    lo, hi = -14.5, 0.5
    for _ in range(80):
        m = (lo + hi) / 2
        h = 10 ** m
        if na + h - ct * ka / (ka + h) - KE / h > 0:
            hi = m
        else:
            lo = m
    return -(lo + hi) / 2


def sigma_ex3(vb):
    """Conductivité (mS/m) pendant le titrage de l'acide sulfamique : loi de Kohlrausch, dilution comprise."""
    n0 = float(EX3_N)
    nb = float(EX3_CB) * vb / 1000
    vt = (float(EX3_PRISE_ML) + EX3_EAU_ML + vb) * 1e-6          # m³
    lam = {k: float(v) for k, v in EX3_LAMBDA.items()}
    if nb < n0:
        s = lam["H3O"] * (n0 - nb) + lam["Na"] * nb + EX3_LAMBDA_A * n0
    else:
        s = lam["HO"] * (nb - n0) + lam["Na"] * nb + EX3_LAMBDA_A * n0
    return s / vt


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


BLANC = ", fill=white"


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def courbe(t, pts, coul, epais=1.3):
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + "};")


def points(t, pts, coul, r=0.06):
    for x, y in pts:
        t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def legende(t, x, y, lignes, ancre="north west", pas=0.5, police=LEG):
    for coul, texte in lignes:
        etiq(t, x, y, texte, ancre=ancre, coul=coul, police=police)
        y -= pas
    return y


class Graphe:
    """Repère : origine (0, 0) du dessin ; sx, sy en cm par unité ; quadrillage, axes, graduations."""
    def __init__(self, t, xmax, ymax, lx, ly, xpas, ypas, xgrad, ygrad, xnom, ynom, xmin=0, ymin=0, ydroite=None):
        self.t, self.xmin, self.ymin, self.xmax, self.ymax = t, xmin, ymin, xmax, ymax
        self.sx, self.sy = lx / (xmax - xmin), ly / (ymax - ymin)
        self.lx, self.ly = lx, ly
        k = 0
        while xmin + k * xpas <= xmax + 1e-9:
            x = self.X(xmin + k * xpas)
            t.append(rf"\draw[otRule, line width=0.4pt] ({f2(x)},0) -- ({f2(x)},{f2(ly)});")
            k += 1
        k = 0
        while ymin + k * ypas <= ymax + 1e-9:
            y = self.Y(ymin + k * ypas)
            t.append(rf"\draw[otRule, line width=0.4pt] (0,{f2(y)}) -- ({f2(lx)},{f2(y)});")
            k += 1
        t.append(rf"\draw[otMuted, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] (0,0) -- (0,{f2(ly + 0.35)});")
        k = 0
        while xmin + k * xgrad <= xmax + 1e-9:
            v = xmin + k * xgrad
            etiq(t, self.X(v), -0.08, f"${dec(v, 0)}$", ancre="north", coul=GRIS, police=PETIT)
            k += 1
        k = 0
        while ymin + k * ygrad <= ymax + 1e-9:
            v = ymin + k * ygrad
            etiq(t, -0.08, self.Y(v), f"${dec(v, 0)}$", ancre="east", coul=GRIS, police=PETIT)
            k += 1
        etiq(t, lx + 0.35, -0.42, xnom, ancre="north east", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - self.xmin) * self.sx

    def Y(self, v):
        return (float(v) - self.ymin) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


def cote(t, a, b, texte, coul=GRIS, ancre="south", dx=0.0, dy=0.06, police=TXT, extra=""):
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm, width=1.4mm]}}-{{Stealth[length=1.6mm, width=1.4mm]}}] "
             rf"({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police, extra=extra)


def bloc(t, x, y, l, h, coul_fond, coul_bord, lignes, police=TXT):
    """Encadré à coins arrondis, lignes de texte centrées."""
    t.append(rf"\draw[{coul_bord}, line width=0.8pt, fill={coul_fond}, rounded corners=3pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + l)},{f2(y + h)});")
    n = len(lignes)
    for i, (coul, texte) in enumerate(lignes):
        etiq(t, x + l / 2, y + h - (i + 0.5) * h / n, texte, coul=coul, police=police)


# ---------------------------------------------------------------------------
# Exercice 1 : l'acidité d'une huile d'olive (titrage colorimétrique)
# ---------------------------------------------------------------------------
def becher(t, x, y, l, h, niveau, coul_liquide):
    """Bécher ouvert (coin bas gauche en (x, y)), liquide jusqu'à la hauteur niveau."""
    t.append(rf"\fill[{coul_liquide}] ({f2(x)},{f2(y)}) rectangle ({f2(x + l)},{f2(y + niveau)});")
    t.append(rf"\draw[otInk!75, line width=0.9pt] ({f2(x - 0.08)},{f2(y + h)}) -- ({f2(x)},{f2(y + h - 0.08)}) -- ({f2(x)},{f2(y)}) -- "
             rf"({f2(x + l)},{f2(y)}) -- ({f2(x + l)},{f2(y + h - 0.08)}) -- ({f2(x + l + 0.08)},{f2(y + h)});")


def ex1_montage():
    t = debut()
    # agitateur magnétique
    rect(t, (0.55, 0.0), (2.85, 0.45), "otRule")
    # potence
    rect(t, (0.0, 0.0), (0.45, 0.12), "otMuted!50")
    trait(t, (0.2, 0.12), (0.2, 6.1), "otMuted", 2.2)
    trait(t, (0.2, 5.1), (1.55, 5.1), "otMuted", 1.6)
    # bécher : huile dissoute dans l'éthanol
    becher(t, 1.0, 0.45, 1.4, 1.25, 0.75, "cHuile")
    t.append(r"\fill[otInk!70] (1.52,0.5) rectangle (1.88,0.58);")
    # burette
    rect(t, (1.55, 2.55), (1.85, 6.0), "cPotasse", "otInk!75", 0.8)
    for k in range(13):
        y = 5.85 - 0.25 * k
        trait(t, (1.55, y), (1.68 if k % 2 else 1.75, y), "otInk!70", 0.5)
    t.append(r"\draw[otInk!75, line width=0.8pt, fill=cPotasse] (1.55,2.55) -- (1.66,2.0) -- (1.74,2.0) -- (1.85,2.55);")
    rect(t, (1.42, 2.27), (1.98, 2.37), "otInk!60", "otInk!75", 0.5)
    # légendes
    for (xp, yp), (xt, yt), lignes in (((1.85, 4.6), (2.4, 5.2), ["burette graduée :", "solution d’hydroxyde", "de potassium"]),
                                       ((2.4, 1.0), (2.75, 2.25), ["bécher : huile, éthanol", "et phénolphtaléine"]),
                                       ((2.85, 0.25), (3.2, 0.95), ["agitateur", "magnétique"])):
        trait(t, (xp, yp), (xt - 0.05, yt), GRIS, 0.5)
        for i, l_ in enumerate(lignes):
            etiq(t, xt, yt - 0.42 * i, l_, ancre="west", coul="otInk!85")
    return fin(t)


def ex1_reaction():
    t = debut()
    t.append(r"\draw[otInk!60, line width=0.8pt, fill=cHuile, rounded corners=3pt] (0,1.45) rectangle (4.3,2.75);")
    t.append(r"\draw[otInk!60, line width=0.8pt, fill=cPotasse, rounded corners=3pt] (4.9,1.45) rectangle (7.3,2.75);")
    etiq(t, 2.15, 2.4, "acide oléique AH", coul="otInk!85", police=PETIT)
    etiq(t, 3.62, 1.8, r"$\mathrm{C_{17}H_{33}{-}COO\textcolor{cProton}{H}}$", ancre="east")
    etiq(t, 6.1, 2.4, "ion hydroxyde", coul="otInk!85", police=PETIT)
    etiq(t, 6.1, 1.8, r"$\mathrm{HO^-}$")
    t.append(r"\draw[cProton, line width=1.0pt, -{Stealth[length=2.2mm, width=1.8mm]}] (3.42,2.08) .. controls (3.9,3.5) and (5.6,3.5) .. (6.1,2.8);")
    etiq(t, 4.75, 3.3, r"$\mathrm{H^+}$ cédé", ancre="south", coul="cProton")
    etiq(t, 3.65, 0.85, r"$\mathrm{AH + HO^- \longrightarrow A^- + H_2O}$", coul=VERT, police=LEG)
    etiq(t, 3.65, 0.25, "réaction support du titrage", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_virage():
    t = debut()
    g_y = 0.0
    trait(t, (0, g_y), (7.6, g_y), GRIS, 0.7)
    for x_, v_, coul_, haut_, bas_ in ((0.9, r"$V_B = 0$", "cHuile", "jaune pâle", []),
                                       (3.6, f"$V_B = {dec(EX1_AVANT_ML, 2)}$ mL", "cHuile", "jaune pâle", [r"$\mathrm{HO^-}$ versés", "consommés"]),
                                       (6.3, f"$V_B = {dec(EX1_VE_ML, 2)}$ mL", "cRose", "rose persistant", ["premier excès", r"de $\mathrm{HO^-}$"])):
        becher(t, x_ - 0.55, 0.45, 1.1, 1.0, 0.6, coul_)
        trait(t, (x_, g_y - 0.08), (x_, g_y + 0.08), "otInk", 0.8)
        etiq(t, x_, g_y - 0.12, v_, ancre="north", coul="otInk")
        etiq(t, x_, 1.62, haut_, ancre="south", coul=VERT if coul_ == "cRose" else "otInk!85", police=PETIT)
        for i_, l_ in enumerate(bas_):
            etiq(t, x_, g_y - 0.62 - 0.36 * i_, l_, ancre="north", coul=VERT if coul_ == "cRose" else "otInk!85", police=PETIT)
    return fin(t)


def ex1_bilan():
    t = debut()
    long_ = 6.6
    rect(t, (0, 1.3), (long_, 1.85), "cHuile")
    rect(t, (0, 0.2), (long_, 0.75), "cPotasse")
    etiq(t, 0.1, 1.575, r"acide oléique dans $10{,}0$ g d’huile", ancre="west", police=PETIT)
    etiq(t, 0.1, 0.475, r"ions $\mathrm{HO^-}$ versés jusqu’à l’équivalence", ancre="west", police=PETIT)
    cote(t, (0, 2.1), (long_, 2.1), r"$n_A$", coul="otInk!70")
    cote(t, (0, -0.05), (long_, -0.05), r"$c_B \times V_E = 2{,}20 \times 10^{-4}$ mol", coul=VERT, ancre="north", dy=-0.06)
    return fin(t)


def ex1_echelle():
    t = debut()
    k = 2.7                                     # cm par point de pourcentage
    for a, b, coul, nom in ((0, EX1_EXTRA, "otGreen!35", "vierge extra"), (EX1_EXTRA, EX1_VIERGE, "otOrange!40", "vierge"),
                            (EX1_VIERGE, EX1_ECHELLE, "otRed!30", "lampante")):
        t.append(rf"\fill[{coul}] ({f2(a * k)},0) rectangle ({f2(b * k)},0.5);")
        etiq(t, (a + b) / 2 * k, 0.25, nom, coul="otInk", police=PETIT)
    t.append(rf"\draw[otInk!70, line width=0.7pt] (0,0) rectangle ({f2(EX1_ECHELLE * k)},0.5);")
    for i in range(0, 8):
        v = F(4 * i, 10)
        trait(t, (v * k, 0), (v * k, -0.1), "otInk!70", 0.6)
        etiq(t, v * k, -0.14, f"${dec(v, 1) if v else '0'}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, EX1_ECHELLE * k + 0.34, -0.14, r"\%", ancre="north west", coul=GRIS, police=PETIT)
    x_ = EX1_ACIDITE * k
    t.append(rf"\draw[otInk, line width=1.2pt, -{{Stealth[length=2.4mm, width=2mm]}}] ({f2(x_)},1.25) -- ({f2(x_)},0.53);")
    etiq(t, x_ - 0.3, 1.3, f"huile titrée : ${dec(EX1_ACIDITE, 3)}$ \\%", ancre="south west")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le kombucha (titrage pH-métrique)
# ---------------------------------------------------------------------------
def ph2(v):
    return ph_titrage(EX2_CA, EX2_VA_ML, EX2_CB, v, EX2_PKA)


def pts_ph2():
    vs = [i * 0.25 for i in range(0, 57)] + [14.25 + i * 0.05 for i in range(1, 30)] + [15.75 + i * 0.25 for i in range(0, 58)]
    vs = sorted(set(round(v, 3) for v in vs if v <= 30))
    return [(v, ph2(v)) for v in vs]


def derivee2(v, h=1e-3):
    return (ph2(v + h) - ph2(v - h)) / (2 * h)


def meme_pente(pente, a, b):
    """Volume où la courbe a la pente donnée, entre a et b (pente monotone sur l'intervalle)."""
    fa = derivee2(a) - pente
    for _ in range(60):
        m = (a + b) / 2
        if (derivee2(m) - pente) * fa > 0:
            a, fa = m, derivee2(m) - pente
        else:
            b = m
    return (a + b) / 2


EX2_V1 = 10.0                                         # tangente avant le saut
EX2_PENTE = derivee2(EX2_V1)
EX2_V2 = meme_pente(EX2_PENTE, 15.6, 25.0)            # tangente après le saut, même pente


def tangentes2():
    """Les deux tangentes parallèles, la droite équidistante et son intersection E avec la courbe."""
    y1 = ph2(EX2_V1) - EX2_PENTE * EX2_V1           # ordonnées à l'origine
    y2 = ph2(EX2_V2) - EX2_PENTE * EX2_V2
    ym = (y1 + y2) / 2
    a, b = 14.0, 16.0
    for _ in range(60):
        m = (a + b) / 2
        if ph2(m) - (EX2_PENTE * m + ym) < 0:
            a = m
        else:
            b = m
    return y1, y2, ym, (a + b) / 2


EX2_Y1, EX2_Y2, EX2_YM, EX2_VE_TANG = tangentes2()


def graphe2(t):
    return Graphe(t, 30, 14, 6.6, 4.2, 1, 1, 5, 2, "$V_B$ (mL)", "pH")


def ex2_enonce():
    t = debut()
    g = graphe2(t)
    courbe(t, [g.P(v, p) for v, p in pts_ph2()], "cKombucha")
    return fin(t)


def ex2_tangentes():
    t = debut()
    g = graphe2(t)
    courbe(t, [g.P(v, p) for v, p in pts_ph2()], "cKombucha")
    for y0, va, vb in ((EX2_Y1, 6.5, 13.5), (EX2_Y2, EX2_V2 - 3.5, EX2_V2 + 3.5), (EX2_YM, 11.0, 19.0)):
        trait(t, g.P(va, EX2_PENTE * va + y0), g.P(vb, EX2_PENTE * vb + y0), "cTangente", 0.9 if y0 != EX2_YM else 0.8,
              "" if y0 != EX2_YM else ", dash pattern=on 3pt off 2pt")
    ve, phe = float(EX2_VE_ML), ph2(float(EX2_VE_ML))
    t.append(rf"\fill[{VERT}] ({f2(g.X(ve))},{f2(g.Y(phe))}) circle (0.07);")
    pointille(t, g.P(ve, phe), g.P(ve, 0), VERT)
    pointille(t, g.P(ve, phe), g.P(0, phe), VERT)
    etiq(t, g.X(ve) + 0.08, g.Y(phe), "$E$", ancre="north west", coul=VERT, extra=BLANC)
    etiq(t, g.X(ve) + 0.1, 0.3, r"$V_E = 15{,}0$ mL", ancre="west", coul=VERT, extra=BLANC)
    etiq(t, 0.1, g.Y(phe) + 0.12, r"$\mathrm{pH}_E \approx 8{,}7$", ancre="south west", coul=VERT, extra=BLANC)
    return fin(t)


def ex2_chaine():
    t = debut()
    blocs = [r"$V_E = 15{,}0$ mL", r"$n = 1{,}50 \times 10^{-3}$ mol", r"$c_A = 7{,}50 \times 10^{-2}$ mol/L", r"$c_m = 4{,}50$ g/L"]
    ops = [r"$\times\, c_B$", r"$\div\, V_A$", r"$\times\, M$"]
    for i, b in enumerate(blocs):
        y = 3.6 - 1.2 * i
        bloc(t, 0, y, 4.2, 0.62, "otSky" if i < 3 else "otGreen!18", NAVY if i < 3 else VERT, [(VERT if i == 3 else "otInk", b)])
        if i < 3:
            fleche(t, (2.1, y - 0.02), (2.1, y - 0.56), "cTangente")
            etiq(t, 2.25, y - 0.29, ops[i], ancre="west", coul="cTangente")
    return fin(t)


def ex2_demi():
    t = debut()
    g = graphe2(t)
    courbe(t, [g.P(v, p) for v, p in pts_ph2()], "cKombucha")
    v12 = float(EX2_VE_ML) / 2
    p12 = ph2(v12)
    t.append(rf"\fill[{VERT}] ({f2(g.X(v12))},{f2(g.Y(p12))}) circle (0.07);")
    pointille(t, g.P(v12, 0), g.P(v12, p12), VERT)
    pointille(t, g.P(v12, p12), g.P(0, p12), VERT)
    etiq(t, g.X(v12) + 0.08, 0.5, r"$\dfrac{V_E}{2} = 7{,}5$ mL", ancre="west", coul=VERT, extra=BLANC)
    etiq(t, 0.1, g.Y(p12) + 0.12, r"$\mathrm{pH} = \mathrm{p}K_A \approx 4{,}8$", ancre="south west", coul=VERT, extra=BLANC)
    return fin(t)


def ex2_predominance():
    t = debut()
    k = 0.5
    t.append(rf"\fill[cAcide!22] (0,0) rectangle ({f2(4.8 * k)},0.45);")
    t.append(rf"\fill[cBase!18] ({f2(4.8 * k)},0) rectangle ({f2(14 * k)},0.45);")
    t.append(rf"\draw[otInk!70, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] (0,0) -- ({f2(14 * k + 0.4)},0);")
    for v in range(0, 13, 2):
        trait(t, (v * k, 0), (v * k, -0.1), "otInk!70", 0.6)
        etiq(t, v * k, -0.14, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 14 * k + 0.4, -0.14, "pH", ancre="north east", coul=GRIS, police=PETIT)
    trait(t, (4.8 * k, -0.05), (4.8 * k, 0.75), "otInk", 1.0)
    etiq(t, 4.8 * k, 0.78, r"$\mathrm{p}K_A = 4{,}8$", ancre="south")
    etiq(t, 4.8 * k / 2, 0.225, r"$\mathrm{CH_3COOH}$", coul="cAcide")
    etiq(t, (4.8 + 14) * k / 2, 0.225, r"$\mathrm{CH_3COO^-}$", coul="cBase")
    for v, lignes in ((2.9, [r"début : $\mathrm{pH} \approx 2{,}9$"]), (8.7, [r"équivalence : $\mathrm{pH} \approx 8{,}7$"])):
        t.append(rf"\draw[{VERT}, line width=1.1pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] ({f2(v * k)},-0.95) -- ({f2(v * k)},-0.03);")
        etiq(t, v * k, -1.0, lignes[0], ancre="north", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le détartrant à l'acide sulfamique (titrage conductimétrique)
# ---------------------------------------------------------------------------
EX3_POINTS = [(v, sigma_ex3(v)) for v in range(0, 17)]


def graphe3(t):
    return Graphe(t, 16, 80, 6.4, 4.0, 1, 10, 2, 20, "$V_B$ (mL)", r"$\sigma$ (mS/m)")


def droite3(pts):
    """Droite passant par le premier et le dernier point d'une branche."""
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    a = (y2 - y1) / (x2 - x1)
    return a, y1 - a * x1


EX3_D1 = droite3(EX3_POINTS[:8])                  # avant l'équivalence : 0 à 7 mL
EX3_D2 = droite3(EX3_POINTS[9:])                  # après : 9 à 16 mL
EX3_VE_GRAPHE = (EX3_D2[1] - EX3_D1[1]) / (EX3_D1[0] - EX3_D2[0])


def ex3_enonce():
    t = debut()
    g = graphe3(t)
    points(t, [g.P(v, s) for v, s in EX3_POINTS], "cSigma")
    return fin(t)


def ex3_reaction():
    t = debut()
    bloc(t, 0, 1.55, 3.4, 1.1, "otSky", NAVY, [("otInk!85", "dans le bécher"), ("otInk", r"$\mathrm{H_3O^+}$ et $\mathrm{A^-}$")], police=PETIT)
    bloc(t, 3.8, 1.55, 3.4, 1.1, "cSoude", NAVY, [("otInk!85", "versés par la burette"), ("otInk", r"$\mathrm{Na^+}$ et $\mathrm{HO^-}$")], police=PETIT)
    etiq(t, 3.6, 0.85, r"$\mathrm{H_3O^+ + HO^- \longrightarrow 2\,H_2O}$", coul=VERT, police=LEG)
    etiq(t, 3.6, 0.25, r"ions spectateurs : $\mathrm{A^-}$ et $\mathrm{Na^+}$", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_lambda():
    t = debut()
    k = 0.15
    for i, (cle, nom, coul) in enumerate((("H3O", r"$\mathrm{H_3O^+}$", "cHydronium"), ("HO", r"$\mathrm{HO^-}$", "cHydroxyde"),
                                          ("Na", r"$\mathrm{Na^+}$", "cSodium"))):
        y = 2.4 - 0.75 * i
        lam = EX3_LAMBDA[cle]
        rect(t, (0, y), (float(lam) * k, y + 0.42), coul + "!35", coul, 0.8)
        etiq(t, -0.1, y + 0.21, nom, ancre="east", coul=coul)
        etiq(t, float(lam) * k + 0.1, y + 0.21, f"${dec(lam, 1)}$", ancre="west", coul=coul)
    trait(t, (0, 0.65), (0, 2.95), "otInk!70", 0.7)
    etiq(t, 0, 3.0, r"$\lambda$ (mS·m²/mol)", ancre="south west", coul=GRIS, police=PETIT)
    legende(t, -0.9, 0.45, [("cHydronium", r"avant $E$ : $\mathrm{H_3O^+}$ remplacé par $\mathrm{Na^+}$, $\sigma$ diminue"),
                            ("cHydroxyde", r"après $E$ : $\mathrm{Na^+}$ et $\mathrm{HO^-}$ ajoutés, $\sigma$ augmente")], pas=0.45, police=PETIT)
    return fin(t)


def ex3_droites():
    t = debut()
    g = graphe3(t)
    for (a, b), va, vb in ((EX3_D1, 0, 9.5), (EX3_D2, 7.0, 16)):
        trait(t, g.P(va, a * va + b), g.P(vb, a * vb + b), "cDroite", 0.9)
    points(t, [g.P(v, s) for v, s in EX3_POINTS], "cSigma")
    ve = EX3_VE_GRAPHE
    se = EX3_D1[0] * ve + EX3_D1[1]
    t.append(rf"\fill[{VERT}] ({f2(g.X(ve))},{f2(g.Y(se))}) circle (0.07);")
    pointille(t, g.P(ve, se), g.P(ve, 0), VERT)
    etiq(t, g.X(ve) - 0.08, 0.3, r"$V_E = 8{,}0$ mL", ancre="east", coul=VERT, extra=BLANC)
    return fin(t)


def ex3_purete():
    t = debut()
    k = 12.0                                        # cm par gramme
    mp, mt = float(EX3_MPUR), float(EX3_M_G)
    rect(t, (0, 0.4), (mp * k, 1.0), "cPoudre", "otInk!70")
    rect(t, (mp * k, 0.4), (mt * k, 1.0), "otOrange!45", "otInk!70")
    etiq(t, mp * k / 2, 0.7, r"acide sulfamique : $0{,}4855$ g", police=PETIT)
    cote(t, (0, 1.3), (mt * k, 1.3), r"poudre pesée : $0{,}500$ g", coul="otInk!70")
    cote(t, (0, 0.1), (mp * k, 0.1), r"$97$ \% de la masse", coul=VERT, ancre="north", dy=-0.06)
    etiq(t, mt * k + 0.1, 0.7, "autres", ancre="west", coul="otInk!80", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : l'acide formique des apiculteurs (type bac)
# ---------------------------------------------------------------------------
def ph4(v):
    return ph_titrage(EX4_CA_VRAI, EX4_VA_ML, EX4_CB, v, EX4_PKA)


def derivee4(v, h=0.1):
    """Dérivée calculée comme le ferait un tableur sur des mesures espacées de 0,2 mL."""
    return (ph4(v + h) - ph4(v - h)) / (2 * h)


EX4_DMAX = 20


def pts4():
    vs = [i * 0.25 for i in range(0, 57)] + [14.0 + i * 0.02 for i in range(1, 100)] + [16.0 + i * 0.25 for i in range(0, 37)]
    return sorted(set(round(v, 3) for v in vs if 0 < v <= 25))


def graphe4(t):
    return Graphe(t, 25, 14, 6.0, 4.2, 1, 1, 5, 2, "$V_B$ (mL)", "pH")


def ex4_enonce():
    t = debut()
    g = graphe4(t)
    courbe(t, [g.P(v, ph4(v)) for v in [0.0] + pts4()], "cFormique")
    sy = g.ly / EX4_DMAX
    courbe(t, [(g.X(v), derivee4(v) * sy) for v in pts4() if v >= 0.1], "cDerivee", 1.1)
    t.append(rf"\draw[cDerivee, line width=0.7pt, -{{Stealth[length=2.2mm, width=1.8mm]}}] ({f2(g.lx)},0) -- ({f2(g.lx)},{f2(g.ly + 0.35)});")
    for v in range(5, EX4_DMAX + 1, 5):
        etiq(t, g.lx + 0.08, v * sy, f"${v}$", ancre="west", coul="cDerivee", police=PETIT)
    etiq(t, g.lx - 0.1, g.ly + 0.35, r"$\dfrac{\mathrm{dpH}}{\mathrm{d}V_B}$ (mL$^{-1}$)", ancre="east", coul="cDerivee", police=PETIT)
    etiq(t, 0.2, g.ly - 0.15, "pH", ancre="north west", coul="cFormique", police=PETIT, extra=BLANC)
    etiq(t, 0.2, g.ly - 0.57, "dérivée", ancre="north west", coul="cDerivee", police=PETIT, extra=BLANC)
    return fin(t)


def fiole(t, x, h_col, r, coul, trait_jauge=True):
    """Fiole jaugée : ballon de rayon r centré en (x, r), col jusqu'à h_col."""
    t.append(rf"\draw[otInk!75, line width=0.9pt, fill={coul}] ({f2(x - 0.12)},{f2(2 * r - 0.08)}) -- ({f2(x - 0.12)},{f2(h_col)}) -- "
             rf"({f2(x + 0.12)},{f2(h_col)}) -- ({f2(x + 0.12)},{f2(2 * r - 0.08)}) arc[start angle=70, end angle=-250, radius={f2(r)}] -- cycle;")
    if trait_jauge:
        trait(t, (x - 0.2, h_col - 0.35), (x + 0.2, h_col - 0.35), "otInk", 0.9)


def ex4_dilution():
    t = debut()
    # pipette jaugée
    t.append(r"\draw[otInk!75, line width=0.9pt, fill=cFormique!35] (0.55,0.9) -- (0.55,1.6) .. controls (0.45,1.7) and (0.45,2.3) .. (0.55,2.4) -- "
             r"(0.55,3.4) -- (0.65,3.4) -- (0.65,2.4) .. controls (0.75,2.3) and (0.75,1.7) .. (0.65,1.6) -- (0.65,0.9) -- cycle;")
    trait(t, (0.45, 3.0), (0.75, 3.0), "otInk", 0.9)
    etiq(t, 0.6, 0.8, r"pipette jaugée", ancre="north", coul="otInk!85", police=PETIT)
    etiq(t, 0.6, 0.42, r"$1{,}00$ mL", ancre="north", coul="otInk", police=PETIT)
    fleche(t, (1.15, 2.0), (2.35, 2.0), NAVY)
    etiq(t, 1.75, 2.08, "versée dans", ancre="south", coul=GRIS, police=PETIT)
    fiole(t, 3.4, 3.4, 0.85, "cFiole")
    etiq(t, 3.4, -0.1, "fiole jaugée", ancre="north", coul="otInk!85", police=PETIT)
    etiq(t, 3.4, -0.48, r"$500{,}0$ mL", ancre="north", coul="otInk", police=PETIT)
    etiq(t, 3.7, 3.05, "complétée à l’eau", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 3.7, 2.65, "jusqu’au trait de jauge", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 2.6, -1.05, r"$F = \dfrac{500{,}0}{1{,}00} = 500$", ancre="north", coul=VERT)
    return fin(t)


def ex4_pic():
    t = debut()
    g = Graphe(t, 17, EX4_DMAX, 6.0, 3.6, 0.5, 2, 1, 5, "$V_B$ (mL)", r"$\dfrac{\mathrm{dpH}}{\mathrm{d}V_B}$ (mL$^{-1}$)", xmin=13)
    vs = [v for v in pts4() if 13 <= v <= 17]
    courbe(t, [g.P(v, derivee4(v)) for v in vs], "cDerivee", 1.2)
    ve = float(EX4_CA_VRAI * EX4_VA_ML / EX4_CB)
    vpic = max(vs, key=derivee4)
    pointille(t, g.P(vpic, derivee4(vpic)), g.P(vpic, 0), VERT)
    t.append(rf"\fill[{VERT}] ({f2(g.X(vpic))},{f2(g.Y(derivee4(vpic)))}) circle (0.07);")
    etiq(t, g.X(vpic) + 0.4, g.Y(derivee4(vpic)), r"maximum de la dérivée", ancre="west", coul=VERT, police=PETIT)
    etiq(t, g.X(vpic) + 0.5, 1.5, r"$V_E \approx 14{,}9$ mL", ancre="west", coul=VERT, extra=BLANC)
    assert abs(vpic - ve) < 0.03
    return fin(t)


def ex4_masse():
    t = debut()
    k = 6.0 / 1140
    mf = float(EX4_C0 * M_FORMIQUE)
    rect(t, (0, 0.4), (mf * k, 1.0), "cFormique!45", "otInk!70")
    rect(t, (mf * k, 0.4), (1140 * k, 1.0), "cEau", "otInk!70")
    etiq(t, mf * k / 2, 0.7, r"acide : $685$ g", police=PETIT)
    etiq(t, (mf + 1140) * k / 2, 0.7, "eau", police=PETIT)
    cote(t, (0, 1.3), (1140 * k, 1.3), r"$1$ L de solution : $1\,140$ g", coul="otInk!70")
    cote(t, (0, 0.1), (mf * k, 0.1), r"$60{,}1$ \%", coul=VERT, ancre="north", dy=-0.06)
    return fin(t)


def ex4_incertitude():
    t = debut()
    k = 6.0                                     # cm par mol/L
    x0 = 14.3
    c0, u = float(EX4_C0), 0.18
    trait(t, (0, 0), ((15.5 - x0) * k, 0), "otInk!70", 0.8)
    for i in range(0, 13):
        v = x0 + 0.1 * i
        trait(t, ((v - x0) * k, -0.07), ((v - x0) * k, 0.07), "otInk!70", 0.6)
        if i % 2 == 1:
            etiq(t, (v - x0) * k, -0.12, f"${dec(v, 1)}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, (15.5 - x0) * k + 0.1, -0.12, "mol/L", ancre="north west", coul=GRIS, police=PETIT)
    t.append(rf"\fill[{VERT}!25] ({f2((c0 - 2 * u - x0) * k)},0.25) rectangle ({f2((c0 + 2 * u - x0) * k)},0.55);")
    t.append(rf"\draw[{VERT}, line width=0.8pt] ({f2((c0 - 2 * u - x0) * k)},0.25) rectangle ({f2((c0 + 2 * u - x0) * k)},0.55);")
    t.append(rf"\fill[{VERT}] ({f2((c0 - x0) * k)},0.4) circle (0.07);")
    etiq(t, (c0 - x0) * k, 0.6, r"mesure : $c_0 = 14{,}9$ mol/L", ancre="south", coul=VERT)
    xr = float(EX4_C0_ETIQ)
    t.append(rf"\draw[otInk, line width=1.2pt, -{{Stealth[length=2.4mm, width=2mm]}}] ({f2((xr - x0) * k)},-1.05) -- ({f2((xr - x0) * k)},0.2);")
    etiq(t, (xr - x0) * k, -1.1, r"étiquette : $14{,}87$ mol/L", ancre="north")
    etiq(t, (c0 + 2 * u - x0) * k + 0.08, 0.4, r"$\pm\, 2u$", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Titrages};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"L’acidité d’une huile d’olive", r"Le kombucha", r"Le détartrant à l’acide sulfamique", r"Type bac : l’acide formique des apiculteurs"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.5, 3.75, 2.0, 1.5
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    courbe(t, [(x0 + v / 30 * lx, y0 + ph2(v) / 14 * ly) for v, _ in pts_ph2()[::2]], "cKombucha", 1.2)
    return fin(t)


FIGURES = {
    "montage-du-titrage-de-l-huile": ex1_montage(),
    "reaction-de-l-acide-oleique-avec-hydroxyde": ex1_reaction(),
    "virage-de-la-phenolphtaleine": ex1_virage(),
    "quantites-egales-a-l-equivalence": ex1_bilan(),
    "echelle-d-acidite-de-l-huile-d-olive": ex1_echelle(),
    "courbe-de-titrage-du-kombucha": ex2_enonce(),
    "methode-des-tangentes": ex2_tangentes(),
    "ph-a-la-demi-equivalence": ex2_demi(),
    "du-volume-equivalent-a-la-concentration": ex2_chaine(),
    "diagramme-de-predominance-acide-ethanoique": ex2_predominance(),
    "conductivite-pendant-le-titrage": ex3_enonce(),
    "reaction-support-du-titrage-conductimetrique": ex3_reaction(),
    "conductivites-molaires-ioniques": ex3_lambda(),
    "intersection-des-deux-droites": ex3_droites(),
    "purete-de-la-poudre-detartrante": ex3_purete(),
    "courbe-et-derivee-acide-formique": ex4_enonce(),
    "dilution-de-l-acide-formique": ex4_dilution(),
    "pic-de-la-derivee": ex4_pic(),
    "masse-d-acide-dans-un-litre": ex4_masse(),
    "mesure-et-valeur-de-l-etiquette": ex4_incertitude(),
    "carte-exercices-titrages": carte(),
}
