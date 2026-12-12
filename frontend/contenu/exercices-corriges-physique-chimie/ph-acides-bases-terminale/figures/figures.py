# -*- coding: utf-8 -*-
"""Figures de la page « pH et acides-bases : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/ph-acides-bases-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : échelles de pH, barres de
concentration à l'échelle, diagrammes de prédominance, diagramme de
distribution calculé point par point, axe logarithmique.

La page a 4 exercices : ex1_* (le chaulage d'un lac acidifié), ex2_* (l'acide
propanoïque du pain de mie), ex3_* (l'acide urique et le pH de l'urine) et
ex4_* (type bac : le bain des bretzels).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
import math

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cLac}{HTML}{5DA5DA}
\definecolor{cCalcaire}{HTML}{8C8577}
\definecolor{cOxonium}{HTML}{C0392B}
\definecolor{cHydroxyde}{HTML}{1F5FA8}
\definecolor{cPropanoique}{HTML}{E07B1F}
\definecolor{cPropanoate}{HTML}{138A8A}
\definecolor{cChlorhydrique}{HTML}{7B3FB5}
\definecolor{cProton}{HTML}{C2185B}
\definecolor{cUrique}{HTML}{A0522D}
\definecolor{cUrate}{HTML}{2E8B57}
\definecolor{cBandeAcide}{HTML}{E8862A}
\definecolor{cBandeNeutre}{HTML}{B9C230}
\definecolor{cBandeBasique}{HTML}{1E7F9A}
\definecolor{cZoneVisee}{HTML}{5BB85D}
\definecolor{cSoude}{HTML}{8E44AD}
\definecolor{cCarbonate}{HTML}{1F78B4}
\definecolor{cBicarbonate}{HTML}{33A02C}
\definecolor{cDioxyde}{HTML}{A6761D}
"""


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def p10(x):
    """10 puissance x (x décimal), en nombre flottant pour le dessin."""
    return 10 ** float(x)


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
KE = F(1, 10 ** 14)                    # produit ionique de l'eau à 25 °C
EX1_V_M3 = F(30, 10) * 10 ** 6         # lac de 3,0 × 10⁶ m³
EX1_PH_I, EX1_PH_F = F(470, 100), F(620, 100)   # pH avant et après le chaulage
EX1_M = 100                            # M(CaCO₃) = 100 g/mol
EX2_C = F(100, 100) / 100              # acide propanoïque : 1,00 × 10⁻² mol/L
EX2_PH, EX2_PH_FORT = F(344, 100), F(200, 100)  # pH de S, pH de l'acide chlorhydrique de même concentration
EX2_PKA_TABLE = F(487, 100)            # pKa de l'acide propanoïque (tables, 25 °C)
EX2_DIL, EX2_PH_DIL = 10, F(396, 100)  # dilution au dixième : pH 3,96
EX3_PKA = F(55, 10)                    # acide urique / ion urate (37 °C)
EX3_PH_AVANT, EX3_PH_APRES, EX3_PH_MAX = F(50, 10), F(65, 10), F(70, 10)
EX3_SEUIL = 90                         # au moins 90 % d'ion urate
EX4_W = F(40, 10)                      # soude à 4,0 % en masse
EX4_RHO = F(104, 100)                  # 1,04 g/mL
EX4_M = F(400, 10)                     # M(NaOH) = 40,0 g/mol
EX4_C_CARB, EX4_PH_CARB = F(50, 100), F(120, 10)   # carbonate de sodium : 0,50 mol/L, pH 12,0
EX4_PH_BICARB = F(83, 10)              # bicarbonate non chauffé : pH 8,3
EX4_PKA1, EX4_PKA2 = F(64, 10), F(103, 10)


def sci(x, chiffres):
    """Valeur arrondie à « chiffres » chiffres significatifs (fraction exacte)."""
    x = F(x)
    e = math.floor(math.log10(float(x)))
    m = arrondi(x / F(10) ** e, chiffres - 1)
    if m >= 10:
        m, e = arrondi(x / F(10) ** (e + 1), chiffres - 1), e + 1
    return m * F(10) ** e


def puissance(p):
    """10^(−pH) en fraction : assez précis pour les arrondis de la page."""
    return F(Decimal(10) ** (-Decimal(p.numerator) / Decimal(p.denominator)))


# Grandeurs calculées, comme dans la page
EX1_HI = sci(puissance(EX1_PH_I), 2)                      # 2,0 × 10⁻⁵ mol/L
EX1_HF = sci(puissance(EX1_PH_F), 2)                      # 6,3 × 10⁻⁷ mol/L
EX1_HO = sci(KE / puissance(EX1_PH_F), 2)                 # 1,6 × 10⁻⁸ mol/L
EX1_V_L = EX1_V_M3 * 1000                                 # 3,0 × 10⁹ L
EX1_N = sci((EX1_HI - EX1_HF) * EX1_V_L, 2)               # 5,8 × 10⁴ mol
EX1_N_CACO3 = EX1_N / 2                                   # 2,9 × 10⁴ mol
EX1_MASSE = EX1_N_CACO3 * EX1_M                           # 2,9 × 10⁶ g
EX2_H = sci(puissance(EX2_PH), 3)                         # 3,63 × 10⁻⁴ mol/L
EX2_TAU = EX2_H / EX2_C                                   # 3,63 × 10⁻²
EX2_AH = sci(EX2_C - EX2_H, 3)                            # 9,64 × 10⁻³ mol/L
EX2_KA = sci(EX2_H ** 2 / EX2_AH, 3)                      # 1,37 × 10⁻⁵
EX2_PKA = arrondi(-F((Decimal(EX2_KA.numerator) / Decimal(EX2_KA.denominator)).log10()), 2)   # 4,86
EX2_C_DIL = EX2_C / EX2_DIL                               # 1,00 × 10⁻³ mol/L
EX2_H_DIL = sci(puissance(EX2_PH_DIL), 3)                 # 1,10 × 10⁻⁴ mol/L
EX2_TAU_DIL = EX2_H_DIL / EX2_C_DIL                       # 0,110
EX3_R_AVANT = 10 ** float(EX3_PH_AVANT - EX3_PKA)         # 0,316
EX3_R_APRES = 10 ** float(EX3_PH_APRES - EX3_PKA)         # 10
EX3_AH_AVANT = 1 / (1 + EX3_R_AVANT)                      # 0,760 (76 %)
EX3_AH_APRES = 1 / (1 + EX3_R_APRES)                      # 0,0909 (9,1 %)
EX3_PH_MIN = float(EX3_PKA) + math.log10(EX3_SEUIL / (100 - EX3_SEUIL))     # 6,45
EX4_MASSE_1L = EX4_RHO * 1000                             # 1 040 g
EX4_M_NAOH = EX4_W / 100 * EX4_MASSE_1L                   # 41,6 g
EX4_C1 = EX4_M_NAOH / EX4_M                               # 1,04 mol/L
EX4_HO_CARB = KE / F(10) ** -int(EX4_PH_CARB)             # 1,0 × 10⁻² mol/L
EX4_TAU = EX4_HO_CARB / EX4_C_CARB                        # 2,0 × 10⁻²
EX4_HO_BICARB = sci(KE / puissance(EX4_PH_BICARB), 2)     # 2,0 × 10⁻⁶ mol/L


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
FLECHE = "-{Stealth[length=2.2mm, width=1.8mm]}"


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9):
    t.append(rf"\draw[{coul}, line width={epais}pt, {FLECHE}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def plein(t, a, b, coul):
    t.append(rf"\fill[{coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def point(t, x, y, coul, r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def courbe(t, pts, coul, epais=1.3):
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + "};")


def axe_ph(t, x0, x1, y=0.0):
    """Axe horizontal fléché."""
    t.append(rf"\draw[otInk!70, line width=0.8pt, {FLECHE}] ({f2(x0)},{f2(y)}) -- ({f2(x1)},{f2(y)});")


def graduation(t, x, texte, y=0.0, coul=GRIS, police=PETIT):
    trait(t, (x, y - 0.08), (x, y + 0.08), "otInk!70", 0.6)
    if texte:
        etiq(t, x, y - 0.14, texte, ancre="north", coul=coul, police=police)


class Graphe:
    """Repère : origine (0, 0) du dessin ; sx, sy en cm par unité ; quadrillage, axes, graduations."""
    def __init__(self, t, xmax, ymax, lx, ly, xpas, ypas, xgrad, ygrad, xnom, ynom, xmin=0, ymin=0):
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
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(ly + 0.35)});")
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


def becher(t, x, y, l, h, niveau, coul_liquide):
    """Bécher ouvert (coin bas gauche en (x, y)), liquide jusqu'à la hauteur niveau."""
    t.append(rf"\fill[{coul_liquide}] ({f2(x)},{f2(y)}) rectangle ({f2(x + l)},{f2(y + niveau)});")
    t.append(rf"\draw[otInk!75, line width=0.9pt] ({f2(x - 0.08)},{f2(y + h)}) -- ({f2(x)},{f2(y + h - 0.08)}) -- ({f2(x)},{f2(y)}) -- "
             rf"({f2(x + l)},{f2(y)}) -- ({f2(x + l)},{f2(y + h - 0.08)}) -- ({f2(x + l + 0.08)},{f2(y + h)});")


# ---------------------------------------------------------------------------
# Exercice 1 : le chaulage d'un lac acidifié
# ---------------------------------------------------------------------------
EX1_POUDRE = ((3.82, 2.93), (3.9, 2.84), (3.86, 2.75), (3.97, 2.7), (4.04, 2.62), (3.95, 2.58), (4.1, 2.52), (4.02, 2.47), (4.18, 2.46),
              (4.12, 2.57))


def ex1_lac():
    t = debut()
    plein(t, (0, 0), (8.0, 2.4), "otMuted!22")
    t.append(r"\fill[cLac!40] (0.8,2.4) .. controls (2.0,0.2) and (6.0,0.2) .. (7.2,2.4) -- cycle;")
    t.append(r"\draw[otInk!55, line width=0.8pt] (0,2.4) -- (0.8,2.4) .. controls (2.0,0.2) and (6.0,0.2) .. (7.2,2.4) -- (8.0,2.4);")
    trait(t, (0.8, 2.4), (7.2, 2.4), "cLac", 0.9)
    # le bateau et son épandeur
    t.append(r"\draw[otInk!80, line width=0.8pt, fill=otMuted!60] (2.15,2.4) -- (3.25,2.4) -- (3.45,2.72) -- (1.95,2.72) -- cycle;")
    rect(t, (2.3, 2.72), (2.8, 3.05), "white", "otInk!80", 0.8)
    trait(t, (3.3, 2.72), (3.75, 3.05), "otInk!80", 1.2)
    for x, y in EX1_POUDRE:
        point(t, x, y, "cCalcaire", 0.03)
    trait(t, (4.25, 2.8), (4.5, 3.12), GRIS, 0.5)
    etiq(t, 4.55, 3.15, r"calcaire $\mathrm{CaCO_3}$ en poudre", ancre="west", coul="otInk!85")
    etiq(t, 4.0, 1.95, f"$V = {dec(EX1_V_M3 / 10 ** 6, 1)} \\times 10^{{6}}$ m$^3$", coul=NAVY)
    etiq(t, 4.0, 1.45, f"pH de l’eau : ${dec(EX1_PH_I, 2)}$", coul="otInk")
    etiq(t, 4.0, -0.15, f"objectif : pH $= {dec(EX1_PH_F, 2)}$", ancre="north", coul=NAVY)
    return fin(t)


def ex1_echelle():
    t = debut()
    k = 1.1

    def X(p):
        return (float(p) - 3) * k
    axe_ph(t, -0.1, X(8) + 0.4)
    for p in range(3, 9):
        trait(t, (X(p), -0.08), (X(p), 0.08), "otInk!70", 0.6)
        etiq(t, X(p), 0.14, f"${p}$", ancre="south", coul="otInk", police=PETIT)
        etiq(t, X(p), -0.14, f"$10^{{-{p}}}$", ancre="north", coul="cOxonium", police=PETIT)
    etiq(t, -0.4, 0.3, "pH", ancre="east", coul="otInk", police=PETIT)
    etiq(t, -0.4, -0.38, r"$[\mathrm{H_3O^+}]$ (mol/L)", ancre="east", coul="cOxonium", police=PETIT)
    x = X(EX1_PH_I)
    fleche(t, (x, 1.5), (x, 0.1), VERT, 1.1)
    etiq(t, x, 1.55, f"eau du lac : pH $= {dec(EX1_PH_I, 2)}$", ancre="south", coul=VERT)
    etiq(t, x, 2.05, f"$[\\mathrm{{H_3O^+}}]_i = 10^{{-{dec(EX1_PH_I, 2)}}} \\approx {dec(EX1_HI * 10 ** 5, 1)} \\times 10^{{-5}}$ mol/L",
         ancre="south", coul=VERT)
    cote(t, (X(6), -0.85), (X(7), -0.85), r"$\div\, 10$ quand le pH gagne $1$", coul="cOxonium", ancre="north", dy=-0.06, police=PETIT)
    return fin(t)


def ex1_barres():
    t = debut()
    ci, cf = p10(-EX1_PH_I), p10(-EX1_PH_F)
    k = 6.0 / ci
    etiq(t, 0, 2.05, f"avant : $[\\mathrm{{H_3O^+}}]_i \\approx {dec(EX1_HI * 10 ** 5, 1)} \\times 10^{{-5}}$ mol/L", ancre="south west", coul="cOxonium")
    rect(t, (0, 1.4), (ci * k, 1.95), "cOxonium!30", "cOxonium")
    etiq(t, 0, 0.7, f"après : $[\\mathrm{{H_3O^+}}]_f \\approx {dec(EX1_HF * 10 ** 7, 1)} \\times 10^{{-7}}$ mol/L", ancre="south west", coul="cOxonium")
    rect(t, (0, 0.05), (cf * k, 0.6), "cOxonium!30", "cOxonium")
    etiq(t, cf * k + 0.15, 0.325, r"barre environ $32$ fois plus courte", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex1_neutre():
    t = debut()
    k = 0.5
    plein(t, (0, 0), (7 * k, 0.45), "cOxonium!22")
    plein(t, (7 * k, 0), (14 * k, 0.45), "cHydroxyde!20")
    axe_ph(t, 0, 14 * k + 0.4)
    for p in range(0, 15):
        graduation(t, p * k, f"${p}$")
    etiq(t, 14 * k + 0.45, 0, "pH", ancre="west", coul=GRIS, police=PETIT)
    trait(t, (7 * k, 0), (7 * k, 0.45), "otInk", 1.0)
    etiq(t, 3.5 * k, 0.225, "acide", coul="cOxonium", police=PETIT)
    etiq(t, 10.5 * k, 0.225, "basique", coul="cHydroxyde", police=PETIT)
    x = float(EX1_PH_F) * k
    fleche(t, (x, 1.45), (x, 0.47), VERT, 1.1)
    etiq(t, x, 1.5, f"eau chaulée : pH $= {dec(EX1_PH_F, 2)}$", ancre="south", coul=VERT)
    h, ho = p10(-EX1_PH_F), float(KE) / p10(-EX1_PH_F)
    kb = 6.0 / h
    etiq(t, 0, -0.75, f"$[\\mathrm{{H_3O^+}}]_f \\approx {dec(EX1_HF * 10 ** 7, 1)} \\times 10^{{-7}}$ mol/L", ancre="north west", coul="cOxonium")
    rect(t, (0, -1.65), (h * kb, -1.25), "cOxonium!30", "cOxonium")
    etiq(t, 0, -1.85, f"$[\\mathrm{{HO^-}}] \\approx {dec(EX1_HO * 10 ** 8, 1)} \\times 10^{{-8}}$ mol/L", ancre="north west", coul="cHydroxyde")
    rect(t, (0, -2.75), (ho * kb, -2.35), "cHydroxyde!30", "cHydroxyde")
    etiq(t, ho * kb + 0.2, -2.55, "barres à la même échelle", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex1_chaine():
    t = debut()
    blocs = [f"$n = {dec(EX1_N / 10 ** 4, 1)} \\times 10^{{4}}$ mol d’ions $\\mathrm{{H_3O^+}}$",
             f"$n(\\mathrm{{CaCO_3}}) = {dec(EX1_N_CACO3 / 10 ** 4, 1)} \\times 10^{{4}}$ mol",
             f"$m = {dec(EX1_MASSE / 10 ** 6, 1)} \\times 10^{{6}}$ g"]
    ops = [r"$\div\, 2$", f"$\\times\\, M$, avec $M = {EX1_M}$ g/mol"]
    etiq(t, 2.7, 3.25, r"$1$ mol de $\mathrm{CaCO_3}$ pour $2$ mol de $\mathrm{H_3O^+}$", ancre="south", coul=GRIS, police=PETIT)
    for i, b in enumerate(blocs):
        y = 2.4 - 1.2 * i
        if i < 2:
            bloc(t, 0, y, 5.4, 0.62, "otSky", NAVY, [("otInk", b)])
            fleche(t, (2.7, y - 0.02), (2.7, y - 0.56), "cCalcaire")
            etiq(t, 2.85, y - 0.29, ops[i], ancre="west", coul="cCalcaire")
        else:
            bloc(t, 0, y - 0.5, 5.4, 1.12, "otGreen!18", VERT, [(VERT, b), (VERT, f"c’est-à-dire ${dec(EX1_MASSE / 10 ** 6, 1)}$ t")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : l'acide propanoïque du pain de mie
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    for x0, coul, ph, nom in ((0.0, "cPropanoique", EX2_PH, "acide propanoïque"), (4.2, "cChlorhydrique", EX2_PH_FORT, "acide chlorhydrique")):
        becher(t, x0 + 0.4, 0.0, 2.0, 1.7, 1.15, f"{coul}!22")
        t.append(rf"\draw[otInk!80, line width=0.8pt, fill=otRule, rounded corners=2pt] ({f2(x0 + 0.25)},2.35) rectangle ({f2(x0 + 2.55)},3.5);")
        rect(t, (x0 + 0.55, 2.55), (x0 + 2.25, 3.05), "white", "otInk!70", 0.6)
        etiq(t, x0 + 1.4, 2.8, f"${dec(ph, 2)}$", coul="otInk", police=LEG)
        etiq(t, x0 + 1.4, 3.27, "pH-mètre", coul=GRIS, police=PETIT)
        trait(t, (x0 + 1.9, 2.35), (x0 + 1.9, 0.42), "otInk!80", 2.2)
        point(t, x0 + 1.9, 0.34, "otInk!45", 0.11)
        etiq(t, x0 + 1.4, -0.15, nom, ancre="north", coul=coul)
        etiq(t, x0 + 1.4, -0.6, f"$c = {dec(EX2_C * 100, 2)} \\times 10^{{-2}}$ mol/L", ancre="north", police=PETIT)
    return fin(t)


def ex2_reaction():
    t = debut()
    t.append(r"\draw[otInk!60, line width=0.8pt, fill=cPropanoique!18, rounded corners=3pt] (0,1.45) rectangle (4.3,2.75);")
    t.append(r"\draw[otInk!60, line width=0.8pt, fill=otSky, rounded corners=3pt] (4.9,1.45) rectangle (7.3,2.75);")
    etiq(t, 0.25, 2.4, "acide propanoïque", ancre="west", coul="otInk!85", police=PETIT)
    etiq(t, 3.62, 1.8, r"$\mathrm{C_2H_5COO\textcolor{cProton}{H}}$", ancre="east")
    etiq(t, 6.1, 2.4, "eau", coul="otInk!85", police=PETIT)
    etiq(t, 6.1, 1.8, r"$\mathrm{H_2O}$")
    t.append(r"\draw[cProton, line width=1.0pt, -{Stealth[length=2.2mm, width=1.8mm]}] (3.42,2.08) .. controls (3.9,3.5) and (5.6,3.5) .. (6.1,2.8);")
    etiq(t, 4.75, 3.3, r"$\mathrm{H^+}$ cédé", ancre="south", coul="cProton")
    etiq(t, 3.65, 0.85, r"$\mathrm{C_2H_5COOH + H_2O \rightleftarrows C_2H_5COO^- + H_3O^+}$", coul=VERT, police=LEG)
    etiq(t, 3.65, 0.25, "double flèche : réaction limitée", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_tau():
    t = debut()
    L = 6.0
    tau = p10(-EX2_PH) / float(EX2_C)
    etiq(t, 0, 2.15, r"acide chlorhydrique : $\tau = 1$", ancre="south west", coul="cChlorhydrique")
    rect(t, (0, 1.5), (L, 2.05), "cChlorhydrique!35", "cChlorhydrique")
    etiq(t, 0, 0.75, f"acide propanoïque : $\\tau \\approx {dec(EX2_TAU * 100, 1)}$ \\%", ancre="south west", coul="cPropanoique")
    t.append(rf"\draw[cPropanoique, line width=0.7pt] (0,0.1) rectangle ({f2(L)},0.65);")
    plein(t, (0, 0.1), (tau * L, 0.65), "cPropanoique")
    cote(t, (0, -0.2), (L, -0.2), r"longueur d’une barre : $x_{\max}$, réaction totale", coul=GRIS, ancre="north", dy=-0.06, police=PETIT)
    return fin(t)


def ex2_concentrations():
    t = debut()
    k = 6.0 / float(EX2_C)
    ah, a = float(EX2_AH), float(EX2_H)
    etiq(t, 0, 2.95, f"$[\\mathrm{{AH}}] \\approx {dec(EX2_AH * 10 ** 3, 2)} \\times 10^{{-3}}$ mol/L", ancre="south west", coul="cPropanoique")
    rect(t, (0, 2.35), (ah * k, 2.85), "cPropanoique!35", "cPropanoique")
    rect(t, (0, 1.55), (a * k, 2.05), "cPropanoate!40", "cPropanoate")
    etiq(t, a * k + 0.15, 1.8, f"$[\\mathrm{{A^-}}] \\approx {dec(EX2_H * 10 ** 4, 2)} \\times 10^{{-4}}$ mol/L", ancre="west", coul="cPropanoate")
    rect(t, (0, 0.75), (a * k, 1.25), "cProton!30", "cProton")
    etiq(t, a * k + 0.15, 1.0, f"$[\\mathrm{{H_3O^+}}] \\approx {dec(EX2_H * 10 ** 4, 2)} \\times 10^{{-4}}$ mol/L", ancre="west", coul="cProton")
    etiq(t, 0, 0.3, f"$K_A \\approx {dec(EX2_KA * 10 ** 5, 2)} \\times 10^{{-5}}$ et $\\mathrm{{p}}K_A \\approx {dec(EX2_PKA, 2)}$", ancre="west", coul=VERT)
    return fin(t)


def ex2_dilution():
    t = debut()
    k, p0 = 2.0, 1.5

    def X(p):
        return (float(p) - p0) * k
    axe_ph(t, 0, X(4.5) + 0.4)
    for i in range(7):
        p = F(15 + 5 * i, 10)
        graduation(t, X(p), f"${dec(p, 1 if p.denominator != 1 else 0)}$")
    etiq(t, X(4.5) + 0.45, 0, "pH", ancre="west", coul=GRIS, police=PETIT)
    y = 0.8
    for a, b, coul in ((EX2_PH_FORT, EX2_PH_FORT + 1, "cChlorhydrique"), (EX2_PH, EX2_PH_DIL, "cPropanoique")):
        point(t, X(a), y, coul)
        fleche(t, (X(a), y), (X(b), y), coul, 1.2)
        pointille(t, (X(a), y), (X(a), 0), coul)
        pointille(t, (X(b), y), (X(b), 0), coul)
    etiq(t, X((EX2_PH_FORT * 2 + 1) / 2), 0.95, f"acide chlorhydrique : $+{dec(1, 2)}$", ancre="south", coul="cChlorhydrique", police=PETIT)
    etiq(t, X((EX2_PH + EX2_PH_DIL) / 2), 1.45, f"acide propanoïque : $+{dec(EX2_PH_DIL - EX2_PH, 2)}$", ancre="south", coul="cPropanoique",
         police=PETIT)
    etiq(t, X((EX2_PH + EX2_PH_DIL) / 2), 1.9, f"$\\tau$ : ${dec(EX2_TAU * 100, 1)}$ \\% $\\rightarrow$ ${dec(EX2_TAU_DIL * 100, 0)}$ \\%",
         ancre="south", coul="cPropanoique", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'acide urique et le pH de l'urine
# ---------------------------------------------------------------------------
def couleur_case(i):
    """Couleur de la case i (pH 5,0 + 0,5 i) de l'échelle du flacon : orange → jaune-vert → bleu."""
    if i <= 3:
        return f"cBandeNeutre!{round(100 * i / 3)}!cBandeAcide"
    return f"cBandeBasique!{round(100 * (i - 3) / 3)}!cBandeNeutre"


def ex3_enonce():
    t = debut()
    for i in range(7):
        x = 0.2 + 0.95 * i
        rect(t, (x, 0), (x + 0.75, 0.75), couleur_case(i), "otInk!50", 0.5)
        etiq(t, x + 0.375, -0.12, f"${dec(EX3_PH_AVANT + F(i, 2), 1)}$", ancre="north", coul="otInk", police=PETIT)
    etiq(t, 3.4, -0.6, "échelle de couleurs du flacon (pH)", ancre="north", coul=GRIS, police=PETIT)
    rect(t, (0.2, 1.3), (5.6, 1.75), "white", "otInk!60", 0.6)
    rect(t, (0.32, 1.34), (0.83, 1.71), couleur_case(0), "otInk!50", 0.5)
    pointille(t, (0.575, 1.28), (0.575, 0.78))
    etiq(t, 0.2, 1.85, "bandelette du patient : zone réactive à gauche", ancre="south west", coul="otInk!85", police=PETIT)
    return fin(t)


def ex3_predominance():
    t = debut()
    k = 1.5

    def X(p):
        return (float(p) - 4) * k
    plein(t, (0, 0), (X(EX3_PKA), 0.45), "cUrique!25")
    plein(t, (X(EX3_PKA), 0), (X(8), 0.45), "cUrate!22")
    axe_ph(t, 0, X(8) + 0.4)
    for p in range(4, 9):
        graduation(t, X(p), f"${p}$")
    etiq(t, X(8) + 0.45, 0, "pH", ancre="west", coul=GRIS, police=PETIT)
    trait(t, (X(EX3_PKA), -0.05), (X(EX3_PKA), 0.6), "otInk", 1.0)
    etiq(t, X(EX3_PKA), -0.55, f"$\\mathrm{{p}}K_A = {dec(EX3_PKA, 1)}$", ancre="north")
    etiq(t, X(EX3_PKA) / 2, 0.225, r"$\mathrm{AH}$", coul="cUrique")
    etiq(t, (X(EX3_PKA) + X(8)) / 2, 0.225, r"$\mathrm{A^-}$", coul="cUrate")
    x = X(EX3_PH_AVANT)
    fleche(t, (x, 1.5), (x, 0.47), VERT, 1.1)
    etiq(t, x, 1.55, f"urine avant le traitement : pH $= {dec(EX3_PH_AVANT, 1)}$", ancre="south", coul=VERT)
    return fin(t)


def ex3_barre():
    t = debut()
    L = 6.0
    x = EX3_AH_AVANT * L
    rect(t, (0, 0.4), (x, 1.0), "cUrique!22", "cUrique")
    rect(t, (x, 0.4), (L, 1.0), "cUrate!22", "cUrate")
    etiq(t, x / 2, 0.7, f"$\\mathrm{{AH}}$ : ${dec(EX3_AH_AVANT * 100, 0)}$ \\%", police=PETIT)
    etiq(t, (x + L) / 2, 0.7, f"$\\mathrm{{A^-}}$ : ${dec(100 - arrondi(EX3_AH_AVANT * 100, 0), 0)}$ \\%", police=PETIT)
    cote(t, (0, 1.3), (L, 1.3), f"tout l’acide urique, à pH $= {dec(EX3_PH_AVANT, 1)}$", coul="otInk!70", police=PETIT)
    etiq(t, L / 2, 0.15, f"$\\dfrac{{[\\mathrm{{A^-}}]}}{{[\\mathrm{{AH}}]}} \\approx {dec(EX3_R_AVANT, 2)}$", ancre="north", coul=VERT)
    return fin(t)


def pct_ah(p):
    return 100 / (1 + 10 ** (p - float(EX3_PKA)))


def pts_distribution():
    return [3 + 0.05 * i for i in range(101)]


def ex3_distribution():
    t = debut()
    g = Graphe(t, 8, 100, 6.0, 3.6, 0.5, 10, 1, 20, "pH", r"\%", xmin=3)
    ps = pts_distribution()
    courbe(t, [g.P(p, pct_ah(p)) for p in ps], "cUrique")
    courbe(t, [g.P(p, 100 - pct_ah(p)) for p in ps], "cUrate")
    etiq(t, g.X(3.5), g.Y(83), r"$\mathrm{AH}$", coul="cUrique")
    etiq(t, g.X(7.7), g.Y(75), r"$\mathrm{A^-}$", coul="cUrate")
    pk = float(EX3_PKA)
    pointille(t, g.P(pk, 50), g.P(pk, 0))
    point(t, g.X(pk), g.Y(50), "otInk")
    etiq(t, g.X(pk), -0.5, f"$\\mathrm{{p}}K_A = {dec(EX3_PKA, 1)}$", ancre="north")
    a, b = float(EX3_PH_AVANT), float(EX3_PH_APRES)
    pointille(t, g.P(a, pct_ah(a)), g.P(a, 0), VERT)
    point(t, g.X(a), g.Y(pct_ah(a)), VERT)
    etiq(t, g.X(a) - 0.1, g.Y(pct_ah(a)) - 0.1, f"${dec(EX3_AH_AVANT * 100, 0)}$ \\%", ancre="north east", coul=VERT, police=PETIT)
    pointille(t, g.P(b, 100 - pct_ah(b)), g.P(b, 0), VERT)
    point(t, g.X(b), g.Y(pct_ah(b)), VERT)
    point(t, g.X(b), g.Y(100 - pct_ah(b)), VERT)
    etiq(t, g.X(b) + 0.1, g.Y(pct_ah(b)) + 0.08, f"${dec(EX3_AH_APRES * 100, 1)}$ \\%", ancre="south west", coul=VERT, police=PETIT)
    etiq(t, g.X(b) + 0.1, g.Y(100 - pct_ah(b)) - 0.08, f"${dec(100 - arrondi(EX3_AH_APRES * 100, 1), 1)}$ \\%", ancre="north west", coul=VERT,
         police=PETIT)
    return fin(t)


def ex3_vise():
    t = debut()
    k = 2.0

    def X(p):
        return (float(p) - 5) * k
    plein(t, (0, 0), (X(EX3_PH_MIN), 0.45), "otMuted!18")
    plein(t, (X(EX3_PH_MIN), 0), (X(EX3_PH_MAX), 0.45), "cZoneVisee!55")
    plein(t, (X(EX3_PH_MAX), 0), (X(8), 0.45), "otOrange!30")
    axe_ph(t, 0, X(8) + 0.4)
    for i in range(7):
        p = 5 + F(i, 2)
        graduation(t, X(p), f"${p}$" if p.denominator == 1 else "")
    graduation(t, X(EX3_PH_MIN), f"${dec(EX3_PH_MIN, 2)}$", coul=VERT)
    etiq(t, X(8) + 0.45, 0, "pH", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, X(EX3_PH_MIN) - 0.05, 0.55, f"moins de ${EX3_SEUIL}$ \\% d’urate", ancre="south east", coul=GRIS, police=PETIT)
    etiq(t, (X(EX3_PH_MAX) + X(8)) / 2, 0.9, "risque de calculs", ancre="south", coul="otInk!85", police=PETIT)
    etiq(t, (X(EX3_PH_MAX) + X(8)) / 2, 0.55, "de phosphate", ancre="south", coul="otInk!85", police=PETIT)
    x = (X(EX3_PH_MIN) + X(EX3_PH_MAX)) / 2
    fleche(t, (x, 1.75), (x, 0.47), VERT, 1.1)
    etiq(t, x, 1.8, f"pH visé : de ${dec(EX3_PH_MIN, 2)}$ à ${dec(EX3_PH_MAX, 1)}$", ancre="south", coul=VERT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le bain des bretzels (type bac)
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = debut()
    bains = (("cSoude", ["bain de soude", f"$\\mathrm{{NaOH}}$ à ${dec(EX4_W, 1)}$ \\%"]),
             ("cCarbonate", ["carbonate", f"${dec(EX4_C_CARB, 2)}$ mol/L", f"pH $= {dec(EX4_PH_CARB, 1)}$"]),
             ("cBicarbonate", ["bicarbonate", "non chauffé", f"pH $= {dec(EX4_PH_BICARB, 1)}$"]))
    for i, (coul, lignes) in enumerate(bains):
        x0 = 0.5 + 2.8 * i
        becher(t, x0, 0, 1.6, 1.5, 1.0, f"{coul}!22")
        for j, l_ in enumerate(lignes):
            etiq(t, x0 + 0.8, -0.15 - 0.42 * j, l_, ancre="north", coul=coul if j == 0 else "otInk", police=PETIT)
    return fin(t)


def ex4_soude():
    t = debut()
    k = 6.0 / float(EX4_MASSE_1L)
    xs = float(EX4_M_NAOH) * k
    rect(t, (0, 0.5), (xs, 1.1), "cSoude", "otInk!70")
    rect(t, (xs, 0.5), (6.0, 1.1), "cSoude!12", "otInk!70")
    etiq(t, 3.1, 0.8, "eau", police=PETIT)
    cote(t, (0, 1.4), (6.0, 1.4), f"$1$ L de bain : ${dec(EX4_MASSE_1L, 0)}$ g", coul="otInk!70", police=PETIT)
    etiq(t, 0, 0.35, f"hydroxyde de sodium : ${dec(EX4_M_NAOH, 1)}$ g, c’est-à-dire ${dec(EX4_W, 1)}$ \\%", ancre="north west", coul="cSoude", police=PETIT)
    etiq(t, 0, -0.25, f"$c_1 = \\dfrac{{{dec(EX4_M_NAOH, 1)}}}{{{dec(EX4_M, 1)}}} = {dec(EX4_C1, 2)}$ mol/L", ancre="north west", coul=VERT)
    etiq(t, 0, -1.25, f"$\\mathrm{{pH}} \\approx {dec(14, 1)}$", ancre="north west", coul=VERT)
    return fin(t)


def ex4_tau():
    t = debut()
    L = 6.0
    k = L / float(EX4_C_CARB)
    rect(t, (0, 0.5), (L, 1.05), "cCarbonate!15", "cCarbonate")
    plein(t, (0, 0.5), (float(EX4_HO_CARB) * k, 1.05), "cCarbonate")
    cote(t, (0, 1.35), (L, 1.35), f"ions $\\mathrm{{CO_3^{{2-}}}}$ introduits : ${dec(EX4_C_CARB, 2)}$ mol/L", coul="otInk!70", police=PETIT)
    etiq(t, 0, 0.35, f"ayant réagi : ${dec(EX4_HO_CARB * 100, 1)} \\times 10^{{-2}}$ mol/L, $\\tau = {dec(EX4_TAU * 100, 1)}$ \\%", ancre="north west",
         coul=VERT, police=PETIT)
    etiq(t, L / 2, -0.4, r"$\mathrm{CO_3^{2-} + H_2O \rightleftarrows HCO_3^- + HO^-}$", ancre="north", coul="cCarbonate", police=LEG)
    return fin(t)


def ex4_predominance():
    t = debut()
    k = 0.65

    def X(p):
        return (float(p) - 4) * k
    plein(t, (0, 0), (X(EX4_PKA1), 0.45), "cDioxyde!25")
    plein(t, (X(EX4_PKA1), 0), (X(EX4_PKA2), 0.45), "cBicarbonate!22")
    plein(t, (X(EX4_PKA2), 0), (X(14), 0.45), "cCarbonate!20")
    axe_ph(t, 0, X(14) + 0.4)
    for p in range(4, 15):
        graduation(t, X(p), f"${p}$" if p % 2 else "")
    etiq(t, X(14) + 0.45, 0, "pH", ancre="west", coul=GRIS, police=PETIT)
    for pk, nom in ((EX4_PKA1, "A1"), (EX4_PKA2, "A2")):
        trait(t, (X(pk), 0), (X(pk), 0.6), "otInk", 1.0)
        etiq(t, X(pk), 0.62, f"$\\mathrm{{p}}K_{{{nom}}} = {dec(pk, 1)}$", ancre="south", police=PETIT)
    etiq(t, X(EX4_PKA1) / 2, 0.225, r"$\mathrm{CO_2,H_2O}$", coul="cDioxyde", police=PETIT)
    etiq(t, (X(EX4_PKA1) + X(EX4_PKA2)) / 2, 0.225, r"$\mathrm{HCO_3^-}$", coul="cBicarbonate")
    etiq(t, (X(EX4_PKA2) + X(14)) / 2, 0.225, r"$\mathrm{CO_3^{2-}}$", coul="cCarbonate")
    for p, y, texte in ((EX4_PH_BICARB, -0.95, "bicarbonate"), (EX4_PH_CARB, -1.45, "carbonate")):
        fleche(t, (X(p), y), (X(p), -0.03), VERT, 1.1)
        etiq(t, X(p), y - 0.05, f"{texte} : pH $= {dec(p, 1)}$", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


def ex4_log():
    t = debut()
    k = 0.8

    def X(c):
        return (math.log10(float(c)) + 7) * k
    axe_ph(t, 0, X(10) + 0.4)
    for e in range(-7, 2):
        graduation(t, (e + 7) * k, "" if e % 2 else (f"$10^{{{e}}}$" if e else "$1$"))
    etiq(t, X(10) + 0.4, -0.5, r"$[\mathrm{HO^-}]$ en mol/L", ancre="north east", coul=GRIS, police=PETIT)
    bains = ((EX4_HO_BICARB, "cBicarbonate", "bicarbonate", f"${dec(EX4_HO_BICARB * 10 ** 6, 1)} \\times 10^{{-6}}$"),
             (EX4_HO_CARB, "cCarbonate", "carbonate", f"${dec(EX4_HO_CARB * 100, 1)} \\times 10^{{-2}}$"),
             (EX4_C1, "cSoude", "soude", f"${dec(EX4_C1, 2)}$"))
    for c, coul, nom, val in bains:
        point(t, X(c), 0, coul, 0.09)
        fleche(t, (X(c), 0.9), (X(c), 0.12), coul, 1.0)
        etiq(t, X(c), 0.95, val, ancre="south", coul=coul, police=PETIT)
        etiq(t, X(c), 1.4, nom, ancre="south", coul=coul, police=PETIT)
    cote(t, (X(EX4_HO_BICARB), -1.05), (X(EX4_HO_CARB), -1.05), f"$\\times\\, {dec(EX4_HO_CARB / EX4_HO_BICARB, 0)}$", coul=VERT, ancre="north",
         dy=-0.06, police=PETIT)
    cote(t, (X(EX4_HO_CARB), -1.05), (X(EX4_C1), -1.05), f"$\\times\\, {dec(EX4_C1 / EX4_HO_CARB, 0)}$", coul=VERT, ancre="north", dy=-0.06,
         police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {pH et acides-bases};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le chaulage d’un lac acidifié", r"L’acide propanoïque du pain de mie", r"L’acide urique et le pH de l’urine",
              r"Type bac : le bain des bretzels"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.5, 3.75, 2.0, 1.5
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    ps = pts_distribution()[::2]
    courbe(t, [(x0 + (p - 3) / 5 * lx, y0 + pct_ah(p) / 100 * ly) for p in ps], "cUrique", 1.2)
    courbe(t, [(x0 + (p - 3) / 5 * lx, y0 + (100 - pct_ah(p)) / 100 * ly) for p in ps], "cUrate", 1.2)
    return fin(t)


FIGURES = {
    "chaulage-d-un-lac": ex1_lac(),
    "ph-et-concentration-en-ions-oxonium": ex1_echelle(),
    "concentration-divisee-par-32": ex1_barres(),
    "eau-du-lac-encore-acide": ex1_neutre(),
    "quantite-de-calcaire-necessaire": ex1_chaine(),
    "ph-acide-propanoique-et-acide-chlorhydrique": ex2_enonce(),
    "transfert-de-proton-acide-propanoique": ex2_reaction(),
    "taux-d-avancement-acide-propanoique": ex2_tau(),
    "concentrations-a-l-equilibre": ex2_concentrations(),
    "effet-de-la-dilution-sur-le-ph": ex2_dilution(),
    "bandelette-urinaire": ex3_enonce(),
    "diagramme-de-predominance-acide-urique": ex3_predominance(),
    "acide-urique-et-urate-a-ph-5": ex3_barre(),
    "diagramme-de-distribution-acide-urique": ex3_distribution(),
    "ph-urinaire-vise": ex3_vise(),
    "trois-bains-pour-bretzels": ex4_enonce(),
    "concentration-du-bain-de-soude": ex4_soude(),
    "taux-d-avancement-ion-carbonate": ex4_tau(),
    "diagramme-de-predominance-ions-carbonate": ex4_predominance(),
    "ions-hydroxyde-dans-les-trois-bains": ex4_log(),
    "carte-exercices-ph-acides-bases": carte(),
}
