# -*- coding: utf-8 -*-
"""Figures de la page « Cinétique chimique : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/cinetique-chimique-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : courbes de décroissance
recalculées point par point, tangentes, temps de demi-réaction, barres à la
même échelle, axe logarithmique, schémas de Lewis et flèches courbes.

La page a 4 exercices : ex1_* (le bâton lumineux), ex2_* (la couleur de la
betterave à la cuisson), ex3_* (l'enzyme qui transforme le dioxyde de carbone)
et ex4_* (type bac : le sucre inverti des pâtissiers).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
import math

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
ATOME = r"\otRegular\fontsize{12}{14}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cBainFroid}{HTML}{2B7BB9}
\definecolor{cBainTiede}{HTML}{8E44AD}
\definecolor{cBainChaud}{HTML}{D35400}
\definecolor{cBetanine}{HTML}{B0185B}
\definecolor{cTangenteDepart}{HTML}{117A8B}
\definecolor{cTangenteVingt}{HTML}{B8860B}
\definecolor{cDioxyde}{HTML}{5D6D7E}
\definecolor{cSang}{HTML}{C0392B}
\definecolor{cMuscle}{HTML}{E59866}
\definecolor{cEnzyme}{HTML}{6C3483}
\definecolor{cDoublet}{HTML}{2471A3}
\definecolor{cSaccharose}{HTML}{A0522D}
\definecolor{cGlucose}{HTML}{1F78B4}
\definecolor{cFructose}{HTML}{D4A017}
\definecolor{cIonHydrogene}{HTML}{7D3C98}
\definecolor{cFlecheSucre}{HTML}{E74C3C}
\definecolor{cTangenteSirop}{HTML}{16A085}
"""

LN2 = math.log(2)


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_E0 = 60                                   # [E]₀ = 60 mmol/L dans chaque bâton
EX1_T12 = {0: 270, 20: 90, 40: 30}            # temps de demi-réaction (min) selon la température du bain (°C)
EX1_TT = {20: 130, 40: 43}                    # tangentes à t = 0 : date où elles coupent l'axe des temps (lecture, min)
EX1_FRACTION = 8                              # éclairage utile tant que [E] > [E]₀ / 8
EX2_A0 = F(1200, 1000)                        # absorbance initiale de la bétanine
EX2_EPS = 60000                               # A = 6,0 × 10⁴ × [B] (L/mol)
EX2_K = F(40, 1000)                           # constante de vitesse à 80 °C (min⁻¹)
EX2_DATES = (0, 10, 20, 30, 40, 50, 60)       # dates des mesures (min)
EX2_A = (F(1200, 1000), F(804, 1000), F(539, 1000), F(361, 1000), F(242, 1000), F(162, 1000), F(109, 1000))
EX2_TT = (25, 45)                             # tangentes T₀ et T₂₀ : date où elles coupent l'axe des temps (min)
EX2_GARDE = 80                                # garder au moins 80 % de la bétanine
EX3_K = F(10, 100)                            # sans catalyseur, à 37 °C (s⁻¹)
EX3_TRAVERSEE = 1                             # traversée d'un capillaire : 1,0 s
EX3_FACTEUR = 10 ** 4                         # l'anhydrase carbonique multiplie k par 1,0 × 10⁴
EX3_PART = 99                                 # 99 % du dioxyde de carbone transformés
EX3_CHI = {"H": F(220, 100), "C": F(255, 100), "O": F(344, 100)}
EX4_S0 = F(800, 1000)                         # [S]₀ = 0,800 mol/L
EX4_DATES = (0, 20, 40, 60, 80, 100, 120)
EX4_S = (F(800, 1000), F(566, 1000), F(400, 1000), F(283, 1000), F(200, 1000), F(141, 1000), F(100, 1000))
EX4_T12 = {60: F(40), 70: F(14), 80: F(5)}    # temps de demi-réaction (min) selon la température (°C)
EX4_PART = 90                                 # transformer au moins 90 % du saccharose
EX4_LIMITE = 60                               # en moins d'une heure


# Grandeurs calculées, comme dans la page
def e_ex1(T, t):
    """[E] (mmol/L) à la date t (min) dans le bain à T °C."""
    return EX1_E0 * 2 ** (-t / EX1_T12[T])


EX1_TT_EXACT = {T: EX1_T12[T] / LN2 for T in (20, 40)}       # 129,84 et 43,28 min
EX1_V = {T: EX1_E0 / EX1_TT[T] for T in (20, 40)}            # 0,46 et 1,4 mmol·L⁻¹·min⁻¹
EX1_DUREE = {T: 3 * EX1_T12[T] for T in (20, 40)}            # 270 et 90 min


def a_ex2(t):
    """Absorbance de la bétanine à la date t (min), loi d'ordre 1."""
    return float(EX2_A0) * math.exp(-float(EX2_K) * t)


EX2_B0 = EX2_A0 / EX2_EPS                                     # 2,0 × 10⁻⁵ mol/L
EX2_T12 = LN2 / float(EX2_K)                                  # 17,33 min
EX2_B20 = F(9, 10 ** 6)                                       # 0,539 / 6,0 × 10⁴ ≈ 9,0 × 10⁻⁶ mol/L
EX2_V0 = EX2_B0 / (EX2_TT[0] - 0)                             # 8,0 × 10⁻⁷ mol·L⁻¹·min⁻¹
EX2_V20 = EX2_B20 / (EX2_TT[1] - 20)                          # 3,6 × 10⁻⁷ mol·L⁻¹·min⁻¹
EX2_T80 = -math.log(EX2_GARDE / 100) / float(EX2_K)           # 5,58 min
EX3_T12 = LN2 / float(EX3_K)                                  # 6,93 s
EX3_RESTE = math.exp(-float(EX3_K) * EX3_TRAVERSEE)           # 0,905
EX3_K2 = EX3_K * EX3_FACTEUR                                  # 1,0 × 10³ s⁻¹
EX3_T12_ENZ = LN2 / float(EX3_K2)                             # 6,93 × 10⁻⁴ s
EX3_T99 = math.log(100 / (100 - EX3_PART)) / float(EX3_K2)    # 4,6 × 10⁻³ s
EX4_K = LN2 / float(EX4_T12[60])                              # 1,73 × 10⁻² min⁻¹
EX4_V0 = EX4_K * float(EX4_S0)                                # 1,39 × 10⁻² mol·L⁻¹·min⁻¹
EX4_V40 = EX4_K * float(EX4_S0) / 2                           # 6,93 × 10⁻³ mol·L⁻¹·min⁻¹
EX4_N = math.log(10) / LN2                                    # 3,32 temps de demi-réaction pour 90 %
EX4_DUREES = {T: arrondi(F(332, 100) * EX4_T12[T], 1) for T in (60, 70, 80)}   # 132,8 ; 46,5 ; 16,6 min


def s_ex4(t):
    """[S] (mol/L) à la date t (min), à 60 °C."""
    return float(EX4_S0) * 2 ** (-t / float(EX4_T12[60]))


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


UNITE_V = r"mol·L$^{-1}$·min$^{-1}$"
UNITE_VM = r"mmol·L$^{-1}$·min$^{-1}$"


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


_FONDS = [0]


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra="", fond=None):
    """Texte ; fond = repère (Graphe) : le quadrillage est effacé sous le texte, avant le tracé des courbes."""
    if fond is not None:
        _FONDS[0] += 1
        nom = f"fond{_FONDS[0]}"
        t[fond.ins:fond.ins] = [rf"\path ({f2(x)},{f2(y)}) node[anchor={ancre}, font={police}, inner sep=1.3pt, text opacity=0] ({nom}) {{{texte}}} coordinate (c{nom});",
                                rf"\fill[white] ({nom}.south west) rectangle ({nom}.north east);"]
        fond.ins += 2
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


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


def cote(t, a, b, texte, coul=GRIS, ancre="south", dx=0.0, dy=0.06, police=TXT, extra=""):
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm, width=1.4mm]}}-{{Stealth[length=1.6mm, width=1.4mm]}}] "
             rf"({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police, extra=extra)


def arc_fleche(t, a, c1, c2, b, coul, epais=1.0):
    """Flèche courbe (courbe de Bézier) de a vers b."""
    t.append(rf"\draw[{coul}, line width={epais}pt, {FLECHE}] ({f2(a[0])},{f2(a[1])}) .. controls ({f2(c1[0])},{f2(c1[1])}) and "
             rf"({f2(c2[0])},{f2(c2[1])}) .. ({f2(b[0])},{f2(b[1])});")


class Graphe:
    """Repère : origine (0, 0) du dessin ; quadrillage, axes, graduations (d décimales)."""
    def __init__(self, t, xmax, ymax, lx, ly, xpas, ypas, xgrad, ygrad, xnom, ynom, xd=0, yd=0, xnom_bout=False):
        self.t, self.xmax, self.ymax = t, xmax, ymax
        self.sx, self.sy = lx / float(xmax), ly / float(ymax)
        self.lx, self.ly = lx, ly
        k = 0
        while k * xpas <= xmax + 1e-9:
            x = self.X(k * xpas)
            t.append(rf"\draw[otRule, line width=0.4pt] ({f2(x)},0) -- ({f2(x)},{f2(ly)});")
            k += 1
        k = 0
        while k * ypas <= ymax + 1e-9:
            y = self.Y(k * ypas)
            t.append(rf"\draw[otRule, line width=0.4pt] (0,{f2(y)}) -- ({f2(lx)},{f2(y)});")
            k += 1
        self.ins = len(t)                      # les fonds des étiquettes se placent ici
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(ly + 0.35)});")
        if xgrad:
            k = 0
            while k * xgrad <= xmax + 1e-9:
                etiq(t, self.X(k * xgrad), -0.08, grad(k * xgrad, xd), ancre="north", coul=GRIS, police=PETIT)
                k += 1
        k = 0
        while k * ygrad <= ymax + 1e-9:
            etiq(t, -0.08, self.Y(k * ygrad), grad(k * ygrad, yd), ancre="east", coul=GRIS, police=PETIT)
            k += 1
        if xnom_bout:
            etiq(t, lx + 0.42, 0, xnom, ancre="west", coul=GRIS, police=PETIT)
        else:
            etiq(t, lx + 0.35, -0.42, xnom, ancre="north east", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return float(v) * self.sx

    def Y(self, v):
        return float(v) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


# ---------------------------------------------------------------------------
# Exercice 1 : le bâton lumineux
# ---------------------------------------------------------------------------
BAINS = ((0, "cBainFroid"), (20, "cBainTiede"), (40, "cBainChaud"))


def dates(tmax, pas):
    return [pas * i for i in range(int(round(tmax / pas)) + 1)]


def ex1_graphe(t, xmax=360, lx=7.2, xgrad=60, xpas=15):
    return Graphe(t, xmax, 60, lx, 3.6, xpas, 5, xgrad, 10, "$t$ (min)", r"$[\mathrm{E}]$ (mmol/L)")


def ex1_enonce():
    t = debut()
    g = ex1_graphe(t)
    for T, coul in BAINS:
        courbe(t, [g.P(d, e_ex1(T, d)) for d in dates(360, 3)], coul)
    for T, coul in BAINS[1:]:
        trait(t, g.P(0, EX1_E0), g.P(EX1_TT_EXACT[T], 0), coul, 0.8)
    etiq(t, 0.12, 0.3, "$T_{40}$", ancre="south west", coul="cBainChaud", fond=g)
    etiq(t, g.X(105), g.Y(EX1_E0 * (1 - 100 / EX1_TT_EXACT[20])) + 0.02, "$T_{20}$", ancre="south west", coul="cBainTiede", fond=g)
    t.insert(g.ins, r"\fill[white] (4.5,2.5) rectangle (6.75,3.53);")
    g.ins += 1
    for i, (T, coul) in enumerate(BAINS):
        y = 3.35 - 0.36 * i
        trait(t, (4.65, y), (5.15, y), coul, 1.3)
        etiq(t, 5.22, y, f"eau à ${T}$ °C", ancre="west", coul="otInk", police=PETIT)
    return fin(t)


def ex1_demi():
    t = debut()
    g = ex1_graphe(t, xgrad=90, xpas=30)
    courbe(t, [g.P(d, e_ex1(20, d)) for d in dates(360, 3)], "cBainTiede")
    m = EX1_E0 / 2
    pointille(t, g.P(0, m), g.P(EX1_T12[20], m), VERT)
    pointille(t, g.P(EX1_T12[20], m), g.P(EX1_T12[20], 0), VERT)
    point(t, g.X(EX1_T12[20]), g.Y(m), VERT)
    etiq(t, g.X(EX1_T12[20]) + 0.1, g.Y(m) + 0.1, r"$[\mathrm{E}] = 30$ mmol/L, moitié de $60$ mmol/L", ancre="south west", coul=VERT, police=PETIT,
         fond=g)
    etiq(t, g.X(EX1_T12[20]) + 0.08, 0.05, r"$t_{1/2} = 90$ min", ancre="south west", coul=VERT, fond=g)
    etiq(t, 4.3, 3.3, "bain à $20$ °C", ancre="west", coul="cBainTiede", police=PETIT, fond=g)
    return fin(t)


def ex1_barres():
    t = debut()
    k = 0.018                                  # 0,018 cm par minute : 270 min → 4,86 cm
    for i, (T, coul) in enumerate(BAINS):
        y = 2.0 - 0.9 * i
        rect(t, (0, y), (EX1_T12[T] * k, y + 0.5), f"{coul}!30", coul)
        etiq(t, -0.12, y + 0.25, f"${T}$ °C", ancre="east", coul=coul)
        etiq(t, EX1_T12[T] * k + 0.12, y + 0.25, f"${EX1_T12[T]}$ min", ancre="west", coul="otInk", police=PETIT)
    for i in range(2):
        y0 = 2.25 - 0.9 * i
        fleche(t, (6.35, y0 - 0.08), (6.35, y0 - 0.82), VERT, 1.0)
        etiq(t, 6.45, y0 - 0.45, r"$\div\, 3$", ancre="west", coul=VERT)
    etiq(t, 0, -0.1, r"$t_{1/2}$ divisé par $3$ tous les $20$ °C", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def ex1_tangentes():
    t = debut()
    g = Graphe(t, 150, 60, 6.0, 3.6, 10, 5, 30, 10, "$t$ (min)", r"$[\mathrm{E}]$ (mmol/L)", xnom_bout=True)
    for T, coul in BAINS[1:]:
        courbe(t, [g.P(d, e_ex1(T, d)) for d in dates(150, 2.5)], coul)
        trait(t, g.P(0, EX1_E0), g.P(EX1_TT_EXACT[T], 0), coul, 0.8)
        x = g.X(EX1_TT_EXACT[T])
        point(t, x, 0, coul)
        pointille(t, (x, -0.06), (x, -0.5), coul)
        etiq(t, x, -0.52, f"$\\approx {EX1_TT[T]}$", ancre="north", coul=coul, police=PETIT)
    etiq(t, 0.12, 0.3, "$T_{40}$", ancre="south west", coul="cBainChaud", fond=g)
    etiq(t, g.X(105), g.Y(EX1_E0 * (1 - 100 / EX1_TT_EXACT[20])) + 0.02, "$T_{20}$", ancre="south west", coul="cBainTiede", fond=g)
    etiq(t, 0, -1.05, f"à $20$ °C : $v \\approx {EX1_E0} / {EX1_TT[20]} \\approx {dec(arrondi(F(EX1_E0, EX1_TT[20]), 2), 2)}$ {UNITE_VM}",
         ancre="north west", coul="cBainTiede", police=PETIT)
    etiq(t, 0, -1.5, f"à $40$ °C : $v \\approx {EX1_E0} / {EX1_TT[40]} \\approx {dec(arrondi(F(EX1_E0, EX1_TT[40]), 1), 1)}$ {UNITE_VM}",
         ancre="north west", coul="cBainChaud", police=PETIT)
    return fin(t)


def ex1_division():
    t = debut()
    g = Graphe(t, 360, 60, 7.2, 3.6, 30, F(15, 2), 90, 15, "$t$ (min)", r"$[\mathrm{E}]$ (mmol/L)")
    etiq(t, -0.08, g.Y(F(15, 2)), "$7{,}5$", ancre="east", coul=GRIS, police=PETIT)
    courbe(t, [g.P(d, e_ex1(20, d)) for d in dates(360, 3)], "cBainTiede")
    huitieme = F(EX1_E0, EX1_FRACTION)
    pointille(t, g.P(0, huitieme), g.P(360, huitieme), VERT)
    for n in range(4):
        point(t, g.X(n * EX1_T12[20]), g.Y(EX1_E0 / 2 ** n), "cBainTiede")
    for n in range(3):
        d = (n + 0.5) * EX1_T12[20]
        etiq(t, g.X(d) + 0.1, g.Y(e_ex1(20, d)) + 0.08, r"$\div\, 2$", ancre="south west", coul="cBainTiede", police=PETIT, fond=g)
    etiq(t, 0.1, g.Y(huitieme) + 0.04, "huitième : $7{,}5$ mmol/L", ancre="south west", coul=VERT, police=PETIT, fond=g)
    xf = g.X(EX1_DUREE[20])
    fleche(t, (xf, 1.95), (xf, g.Y(huitieme) + 0.12), VERT, 1.0)
    etiq(t, xf, 2.05, r"éclairage utile : $3\,t_{1/2} = 270$ min", ancre="south", coul=VERT, police=PETIT, fond=g)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la couleur de la betterave à la cuisson
# ---------------------------------------------------------------------------
def ex2_graphe(t, ymax=F(12, 10), ly=3.6):
    return Graphe(t, 60, ymax, 6.0, ly, 5, F(1, 10), 10, F(2, 10), "$t$ (min)", "$A$", yd=1)


def ex2_courbe(t, g):
    courbe(t, [g.P(d, a_ex2(d)) for d in range(61)], "cBetanine")
    for d, a in zip(EX2_DATES, EX2_A):
        point(t, g.X(d), g.Y(a), "cBetanine")


def tangente20(d):
    """Absorbance sur la tangente T₂₀ à la date d."""
    return a_ex2(20) * (EX2_TT[1] - d) / (EX2_TT[1] - 20)


def ex2_enonce():
    t = debut()
    g = ex2_graphe(t)
    ex2_courbe(t, g)
    trait(t, g.P(0, EX2_A0), g.P(EX2_TT[0], 0), "cTangenteDepart", 0.9)
    trait(t, g.P(6, tangente20(6)), g.P(EX2_TT[1], 0), "cTangenteVingt", 0.9)
    etiq(t, 0.12, 0.25, "$T_0$", ancre="south west", coul="cTangenteDepart", fond=g)
    etiq(t, g.X(29.5), 0.55, "$T_{20}$", coul="cTangenteVingt", fond=g)
    return fin(t)


def ex2_demi():
    t = debut()
    g = ex2_graphe(t)
    ex2_courbe(t, g)
    m = EX2_A0 / 2
    pointille(t, g.P(0, m), g.P(EX2_T12, m), VERT)
    pointille(t, g.P(EX2_T12, m), g.P(EX2_T12, 0), VERT)
    point(t, g.X(EX2_T12), g.Y(m), VERT)
    etiq(t, g.X(EX2_T12) + 0.1, g.Y(m) + 0.08, f"$\\dfrac{{A_0}}{{2}} = {dec(m, 3)}$", ancre="south west", coul=VERT, fond=g)
    etiq(t, g.X(EX2_T12) + 0.08, 0.05, r"$t_{1/2} \approx 17$ min", ancre="south west", coul=VERT, fond=g)
    etiq(t, 0, -0.95, f"$[\\mathrm{{B}}]_0 = {dec(EX2_A0, 3)} / (6{{,}}0 \\times 10^{{4}}) = 2{{,}}0 \\times 10^{{-5}}$ mol/L", ancre="north west",
         coul=VERT, police=PETIT)
    return fin(t)


def ex2_vitesses():
    t = debut()
    g = ex2_graphe(t, ymax=F(14, 10), ly=3.5)
    ex2_courbe(t, g)
    a20 = a_ex2(20)
    trait(t, g.P(0, EX2_A0), g.P(EX2_TT[0], 0), "cTangenteDepart", 0.9)
    trait(t, g.P(6, tangente20(6)), g.P(EX2_TT[1], 0), "cTangenteVingt", 0.9)
    # triangles : la tangente est l'hypoténuse
    pointille(t, g.P(0, EX2_A0), g.P(EX2_TT[0], EX2_A0), "cTangenteDepart")
    pointille(t, g.P(EX2_TT[0], EX2_A0), g.P(EX2_TT[0], 0), "cTangenteDepart")
    pointille(t, g.P(20, a20), g.P(EX2_TT[1], a20), "cTangenteVingt")
    pointille(t, g.P(EX2_TT[1], a20), g.P(EX2_TT[1], 0), "cTangenteVingt")
    etiq(t, g.X(EX2_TT[0] / 2), g.Y(EX2_A0) + 0.05, f"${EX2_TT[0]}$ min", ancre="south", coul="cTangenteDepart", police=PETIT, fond=g)
    etiq(t, g.X(EX2_TT[0]) + 0.08, g.Y(0.9), f"${dec(EX2_A0, 3)}$", ancre="west", coul="cTangenteDepart", police=PETIT, fond=g)
    etiq(t, g.X(32.5), g.Y(a20) + 0.05, f"${EX2_TT[1] - 20}$ min", ancre="south", coul="cTangenteVingt", police=PETIT, fond=g)
    etiq(t, g.X(EX2_TT[1]) + 0.08, g.Y(a20 / 2) + 0.05, f"${dec(EX2_A[2], 3)}$", ancre="west", coul="cTangenteVingt", police=PETIT, fond=g)
    etiq(t, 0, -0.9, f"$T_0$ : $v_0 = 8{{,}}0 \\times 10^{{-7}}$ {UNITE_V}", ancre="north west", coul="cTangenteDepart", police=PETIT)
    etiq(t, 0, -1.35, f"$T_{{20}}$ : $v_{{20}} = 3{{,}}6 \\times 10^{{-7}}$ {UNITE_V}", ancre="north west", coul="cTangenteVingt", police=PETIT)
    return fin(t)


def ex2_proportionnelle():
    t = debut()
    g = Graphe(t, 25, 10, 5.0, 3.0, 5, 1, 5, 2, r"$[\mathrm{B}]$ ($10^{-6}$ mol/L)", f"$v$ ($10^{{-7}}$ {UNITE_V})")
    trait(t, g.P(0, 0), g.P(25, 10), "cBetanine", 1.3)
    pts = ((EX2_B0 * 10 ** 6, EX2_V0 * 10 ** 7, "cTangenteDepart", "$t = 0$"),
           (EX2_B20 * 10 ** 6, EX2_V20 * 10 ** 7, "cTangenteVingt", "$t = 20$ min"))
    for b, v, coul, texte in pts:
        point(t, g.X(b), g.Y(v), coul, 0.08)
        etiq(t, g.X(b) - 0.08, g.Y(v) + 0.05, texte, ancre="south east", coul=coul, police=PETIT, fond=g)
    etiq(t, g.X(16), g.Y(3), r"$k = 0{,}040$ min$^{-1}$", ancre="west", coul=VERT, fond=g)
    return fin(t)


def ex2_garder():
    t = debut()
    g = Graphe(t, 20, 100, 6.0, 3.0, 1, 10, 5, 20, "$t$ (min)", r"bétanine restante (\%)")
    k = float(EX2_K)
    courbe(t, [g.P(d / 2, 100 * math.exp(-k * d / 2)) for d in range(41)], "cBetanine")
    pointille(t, g.P(0, EX2_GARDE), g.P(EX2_T80, EX2_GARDE), VERT)
    pointille(t, g.P(EX2_T80, EX2_GARDE), g.P(EX2_T80, 0), VERT)
    point(t, g.X(EX2_T80), g.Y(EX2_GARDE), VERT)
    etiq(t, g.X(EX2_T80) + 0.1, g.Y(EX2_GARDE) + 0.08, r"il reste $80$ \% de la bétanine", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX2_T80) + 0.08, 0.05, r"$t \approx 5{,}6$ min", ancre="south west", coul=VERT, fond=g)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'enzyme qui transforme le dioxyde de carbone
# ---------------------------------------------------------------------------
GLOBULES = (1.2, 2.5, 3.8, 5.1, 6.4)


def ex3_enonce():
    t = debut()
    # cellule de muscle
    t.append(r"\draw[cMuscle, line width=0.9pt, fill=cMuscle!25, rounded corners=6pt] (0.3,0) rectangle (7.3,0.8);")
    etiq(t, 3.8, 0.4, "cellule de muscle", coul="otInk!85", police=PETIT)
    # capillaire : deux parois, globules rouges en file
    plein(t, (0, 1.5), (7.6, 2.2), "cSang!10")
    trait(t, (0, 1.5), (7.6, 1.5), "cSang", 1.0)
    trait(t, (0, 2.2), (7.6, 2.2), "cSang", 1.0)
    for x in GLOBULES:
        t.append(rf"\draw[cSang, line width=0.7pt, fill=cSang!65] ({f2(x)},1.85) ellipse (0.2 and 0.28);")
        t.append(rf"\fill[cSang!35] ({f2(x)},1.85) ellipse (0.08 and 0.15);")
    # dioxyde de carbone : du muscle vers le sang
    for x in (1.85, 3.15, 4.45, 5.75):
        fleche(t, (x, 0.88), (x, 1.44), "cDioxyde", 1.0)
        etiq(t, x + 0.08, 1.16, r"$\mathrm{CO_2}$", ancre="west", coul="cDioxyde", police=PETIT)
    # un globule rouge, puis le sens du sang et la durée de la traversée
    trait(t, (1.2, 2.16), (1.2, 2.45), GRIS, 0.5)
    etiq(t, 0.9, 2.47, "globule rouge, qui contient l’anhydrase carbonique", ancre="south west", coul="cEnzyme", police=PETIT)
    fleche(t, (0.3, 3.05), (7.3, 3.05), "cSang", 1.0)
    etiq(t, 3.8, 3.12, r"sang : traversée du capillaire en $1{,}0$ s", ancre="south", coul="cSang", police=PETIT)
    etiq(t, 7.3, -0.08, "schéma sans échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex3_sans_enzyme():
    t = debut()
    k = float(EX3_K)
    plein(t, (0, 0), (6.0 / 20 * EX3_TRAVERSEE, 3.0), "cSang!15")
    g = Graphe(t, 20, 100, 6.0, 3.0, 1, 10, 5, 20, "$t$ (s)", r"$\mathrm{CO_2}$ restant (\%)")
    courbe(t, [g.P(d / 2, 100 * math.exp(-k * d / 2)) for d in range(41)], "cDioxyde")
    pointille(t, g.P(0, 50), g.P(EX3_T12, 50), VERT)
    pointille(t, g.P(EX3_T12, 50), g.P(EX3_T12, 0), VERT)
    point(t, g.X(EX3_T12), g.Y(50), VERT)
    etiq(t, g.X(EX3_T12) + 0.08, 0.05, r"$t_{1/2} \approx 6{,}9$ s", ancre="south west", coul=VERT, fond=g)
    point(t, g.X(EX3_TRAVERSEE), g.Y(100 * EX3_RESTE), "cSang")
    etiq(t, g.X(EX3_TRAVERSEE) + 0.1, g.Y(100 * EX3_RESTE) + 0.06, r"$90{,}5$ \% restant, soit $9{,}5$ \% transformés", ancre="south west",
         coul="cSang", police=PETIT, fond=g)
    etiq(t, 0, -0.55, r"de $0$ à $1{,}0$ s : traversée du capillaire", ancre="north west", coul="cSang", police=PETIT)
    return fin(t)


def xlog(v):
    """Axe logarithmique : 1,1 cm par puissance de 10, origine 10⁻⁴ s."""
    return (math.log10(float(v)) + 4) * 1.1


def ex3_durees():
    t = debut()
    t.append(rf"\draw[otMuted, line width=0.8pt, {FLECHE}] (-0.1,0) -- (6.95,0);")
    for e in range(-4, 3):
        x = (e + 4) * 1.1
        trait(t, (x, -0.08), (x, 0.08), "otInk!70", 0.6)
        etiq(t, x, -0.14, "$1$" if e == 0 else f"$10^{{{e}}}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 6.95, -0.5, "durée (s), échelle logarithmique", ancre="north east", coul=GRIS, police=PETIT)
    # avec l'enzyme
    etiq(t, 0, 2.65, "avec l’enzyme", ancre="south west", coul="cEnzyme")
    x1, x2 = xlog(EX3_T12_ENZ), xlog(EX3_T99)
    fleche(t, (x1, 1.9), (x1, 0.1), "cEnzyme")
    etiq(t, x1 - 0.1, 1.95, r"$t'_{1/2} \approx 6{,}9 \times 10^{-4}$ s", ancre="south west", coul="cEnzyme", police=PETIT)
    fleche(t, (x2, 1.2), (x2, 0.1), "cEnzyme")
    etiq(t, x2 - 0.1, 1.25, r"$99$ \% : $4{,}6 \times 10^{-3}$ s", ancre="south west", coul="cEnzyme", police=PETIT)
    # traversée du capillaire
    xc = xlog(EX3_TRAVERSEE)
    pointille(t, (xc, 0.06), (xc, 3.0), "cSang")
    etiq(t, xc, 3.05, r"traversée du capillaire : $1{,}0$ s", ancre="south", coul="cSang", police=PETIT)
    # sans enzyme
    x3 = xlog(EX3_T12)
    fleche(t, (x3, 1.6), (x3, 0.1), "cDioxyde")
    etiq(t, 4.62, 1.65, r"$t_{1/2} \approx 6{,}9$ s", ancre="south west", coul="cDioxyde", police=PETIT)
    etiq(t, 4.62, 2.02, "sans enzyme", ancre="south west", coul="cDioxyde", police=PETIT)
    cote(t, (x2, -1.0), (xc, -1.0), r"environ $2 \times 10^{2}$ fois moins", coul=VERT, ancre="north", dy=-0.08, police=PETIT)
    return fin(t)


# cycle du catalyseur : trois espèces aux sommets d'un triangle, une flèche par acte
ESPECES = (((3.5, 3.0), r"$\mathrm{E{-}HO^-}$"), ((5.7, 0.6), r"$\mathrm{E{-}HCO_3^-}$"), ((1.3, 0.6), r"$\mathrm{E{-}H_2O}$"))
BOITE = (0.85, 0.27)                           # demi-largeur, demi-hauteur des boîtes


def ex3_cycle():
    t = debut()
    dl, dh = BOITE
    for (x, y), nom in ESPECES:
        t.append(rf"\draw[cEnzyme, line width=0.8pt, fill=cEnzyme!10, rounded corners=3pt] ({f2(x - dl)},{f2(y - dh)}) rectangle ({f2(x + dl)},{f2(y + dh)});")
        etiq(t, x, y, nom, coul="cEnzyme")
    fleche(t, (4.25, 2.68), (5.45, 0.92), "cEnzyme", 1.1)       # acte 1
    fleche(t, (4.8, 0.6), (2.2, 0.6), "cEnzyme", 1.1)           # acte 2
    fleche(t, (1.55, 0.92), (2.75, 2.68), "cEnzyme", 1.1)       # acte 3
    etiq(t, 5.2, 2.18, "acte 1 :", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 5.2, 1.8, r"fixe $\mathrm{CO_2}$", ancre="west", coul="cDioxyde", police=PETIT)
    etiq(t, 3.5, 1.75, "acte 2 :", coul=GRIS, police=PETIT)
    etiq(t, 3.5, 1.4, "l’eau entre,", coul="otInk", police=PETIT)
    etiq(t, 3.5, 1.05, r"$\mathrm{HCO_3^-}$ sort", coul="cDioxyde", police=PETIT)
    etiq(t, 1.8, 2.18, "acte 3 :", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, 1.8, 1.8, r"libère $\mathrm{H^+}$", ancre="east", coul="otInk", police=PETIT)
    (x0, y0), _ = ESPECES[0]
    etiq(t, x0, y0 + dh + 0.08, "catalyseur : consommé puis régénéré", ancre="south", coul=VERT, police=PETIT)
    for (x, y), _ in ESPECES[1:]:
        etiq(t, x, y - dh - 0.06, "intermédiaire", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


# --- schémas de Lewis
def liaison(t, a, b, n=1, coul="otInk", r=0.2, ecart=0.055):
    """Liaison simple ou double entre les centres a et b (raccourcie de r à chaque bout)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    decal = [0.0] if n == 1 else [-ecart, ecart]
    for e in decal:
        trait(t, (a[0] + r * ux + e * px, a[1] + r * uy + e * py), (b[0] - r * ux + e * px, b[1] - r * uy + e * py), coul, 1.0)


def doublet(t, c, angle, coul="otInk", d=0.27, l=0.22):
    """Doublet non liant : petit trait à la distance d du centre de l'atome, perpendiculaire à la direction angle."""
    ux, uy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    mx, my = c[0] + d * ux, c[1] + d * uy
    trait(t, (mx - l / 2 * uy, my + l / 2 * ux), (mx + l / 2 * uy, my - l / 2 * ux), coul, 1.1)


def ex3_lewis():
    t = debut()
    oa, c, ob = (1.6, 1.4), (2.5, 1.4), (3.4, 1.4)
    oh, h = (2.5, 0.0), (1.6, 0.0)
    for p, s in ((oa, "O"), (c, "C"), (ob, "O"), (oh, "O"), (h, "H")):
        etiq(t, p[0], p[1], f"$\\mathrm{{{s}}}$", police=ATOME)
    liaison(t, oa, c, 2)
    liaison(t, c, ob, 2)
    liaison(t, h, oh, 1)
    for a in (150, 210):
        doublet(t, oa, a)
    for a in (30, 330):
        doublet(t, ob, a)
    for a in (90, 0, 270):
        doublet(t, oh, a)
    etiq(t, 2.86, -0.33, r"$\ominus$", coul="otInk", police=PETIT)
    # l'ion hydroxyde est fixé sur l'enzyme
    pointille(t, (2.36, -0.15), (2.02, -0.5), GRIS)
    etiq(t, 1.98, -0.5, r"$\mathrm{E}$", ancre="north east", coul="cEnzyme")
    # charges partielles
    etiq(t, c[0], 1.8, r"$\delta^+$", coul=VERT, police=PETIT)
    etiq(t, oa[0], 1.0, r"$\delta^-$", coul=VERT, police=PETIT)
    etiq(t, ob[0], 1.0, r"$\delta^-$", coul=VERT, police=PETIT)
    # flèches courbes
    arc_fleche(t, (2.56, 0.33), (2.95, 0.55), (2.98, 0.95), (2.62, 1.17), "cDoublet")
    arc_fleche(t, (2.95, 1.47), (2.98, 2.05), (3.36, 2.08), (3.4, 1.64), "cDoublet")
    etiq(t, 4.15, 1.6, "site accepteur :", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 4.15, 1.22, r"atome C, $\delta^+$", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 4.15, 0.2, "site donneur :", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 4.15, -0.18, "doublet non liant de O", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 1.2, -1.05, r"$\chi(\mathrm{O}) - \chi(\mathrm{C}) = 3{,}44 - 2{,}55 = 0{,}89$", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le sucre inverti des pâtissiers (type bac)
# ---------------------------------------------------------------------------
def polygone(t, c, n, r, coul, rot=90):
    pts = [(c[0] + r * math.cos(math.radians(rot + 360 * i / n)), c[1] + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
    t.append(rf"\draw[{coul}, line width=1.0pt, fill={coul}!25, line join=round] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + " -- cycle;")
    return pts


def ex4_enonce():
    t = debut()
    # saccharose : partie glucose (6 côtés) et partie fructose (5 côtés) liées par un atome d'oxygène
    g = polygone(t, (0.8, 3.0), 6, 0.55, "cGlucose", rot=0)
    fr_ = polygone(t, (3.0, 3.0), 5, 0.5, "cFructose", rot=180)
    etiq(t, 1.9, 3.0, r"$\mathrm{O}$", police=TXT)
    trait(t, g[0], (1.72, 3.0), "otInk", 1.0)
    trait(t, (2.08, 3.0), fr_[0], "otInk", 1.0)
    etiq(t, 1.9, 2.2, "saccharose", ancre="north", coul="cSaccharose")
    etiq(t, 4.3, 3.0, "$+$", police=LEG)
    etiq(t, 5.3, 3.0, r"$\mathrm{H_2O}$", police=LEG)
    etiq(t, 5.3, 2.2, "eau", ancre="north", coul="otInk!85")
    fleche(t, (2.9, 1.65), (2.9, 0.95), "otInk", 1.1)
    etiq(t, 3.05, 1.3, "acide, chauffage", ancre="west", coul=GRIS, police=PETIT)
    polygone(t, (1.4, 0.0), 6, 0.55, "cGlucose", rot=0)
    etiq(t, 1.4, -0.75, "glucose", ancre="north", coul="cGlucose")
    etiq(t, 2.9, 0.0, "$+$", police=LEG)
    polygone(t, (4.3, 0.0), 5, 0.5, "cFructose", rot=90)
    etiq(t, 4.3, -0.75, "fructose", ancre="north", coul="cFructose")
    return fin(t)


def ex4_graphe(t, bout=False):
    return Graphe(t, 120, F(8, 10), 6.0, 3.2, 10, F(1, 20), 20, F(1, 10), "$t$ (min)", r"$[\mathrm{S}]$ (mol/L)", yd=1, xnom_bout=bout)


def ex4_courbe(t, g):
    courbe(t, [g.P(d, s_ex4(d)) for d in range(121)], "cSaccharose")
    for d, s in zip(EX4_DATES, EX4_S):
        point(t, g.X(d), g.Y(s), "cSaccharose")


def ex4_demi():
    t = debut()
    g = ex4_graphe(t, bout=True)
    ex4_courbe(t, g)
    for n in range(1, 4):
        d, s = n * 40, EX4_S0 / 2 ** n
        pointille(t, g.P(0, s), g.P(d, s), VERT)
        pointille(t, g.P(d, s), g.P(d, 0), VERT)
        point(t, g.X(d), g.Y(s), VERT)
        etiq(t, g.X(d - 20) + 0.05, g.Y(s_ex4(d - 20)) + 0.05, r"$\div\, 2$", ancre="south west", coul=VERT, police=PETIT, fond=g)
        cote(t, (g.X(d - 40), -0.62), (g.X(d), -0.62), "$40$ min", coul=VERT, ancre="north", dy=-0.06, police=PETIT)
    return fin(t)


def ex4_vitesses():
    t = debut()
    g = ex4_graphe(t)
    ex4_courbe(t, g)
    tt = 1 / EX4_K                                         # 57,7 min
    trait(t, g.P(0, EX4_S0), g.P(tt, 0), "cTangenteSirop", 0.9)
    trait(t, g.P(15, float(EX4_S0) / 2 * (40 + tt - 15) / tt), g.P(40 + tt, 0), "cTangenteSirop", 0.9)
    point(t, g.X(0), g.Y(EX4_S0), "cTangenteSirop", 0.08)
    point(t, g.X(40), g.Y(EX4_S0 / 2), "cTangenteSirop", 0.08)
    etiq(t, 0.12, 0.25, "$T_0$", ancre="south west", coul="cTangenteSirop", fond=g)
    etiq(t, g.X(64), 0.5, "$T_{40}$", coul="cTangenteSirop", fond=g)
    etiq(t, 0, -0.9, f"à $t = 0$ : $v_0 \\approx 1{{,}}39 \\times 10^{{-2}}$ {UNITE_V}", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0, -1.35, f"à $t = 40$ min : $v_{{40}} \\approx 6{{,}}93 \\times 10^{{-3}}$ {UNITE_V}", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def ex4_lewis():
    t = debut()
    # acte 1 : un doublet non liant de l'oxygène de R–O–R′ vers l'ion H⁺
    etiq(t, 0, 4.3, "acte 1", ancre="west", coul=GRIS, police=PETIT)
    r_, o1, r2 = (0.3, 3.5), (1.1, 3.5), (1.1, 2.72)
    etiq(t, r_[0], r_[1], r"$\mathrm{R}$", police=ATOME)
    etiq(t, o1[0], o1[1], r"$\mathrm{O}$", police=ATOME)
    etiq(t, r2[0], r2[1], r"$\mathrm{R'}$", police=ATOME)
    liaison(t, r_, o1, 1)
    liaison(t, o1, r2, 1)
    doublet(t, o1, 90)
    doublet(t, o1, 0)
    etiq(t, 2.35, 3.5, "$+$", police=LEG)
    etiq(t, 3.55, 3.5, r"$\mathrm{H^+}$", coul="cIonHydrogene", police=ATOME)
    arc_fleche(t, (1.42, 3.56), (1.95, 4.1), (2.9, 4.1), (3.36, 3.66), "cFlecheSucre")
    etiq(t, 4.2, 3.5, r"$\longrightarrow \mathrm{[R{-}OH{-}R']^+}$", ancre="west", police=TXT)
    etiq(t, 0, 2.15, r"donneur : doublet non liant de O ; accepteur : $\mathrm{H^+}$", ancre="west", coul=VERT, police=PETIT)
    # acte 3 : un doublet non liant de l'oxygène de l'eau vers le carbone de R⁺
    etiq(t, 0, 1.6, "acte 3", ancre="west", coul=GRIS, police=PETIT)
    h1, o3, h2, c = (0.3, 0.8), (1.1, 0.8), (1.1, 0.02), (3.55, 0.8)
    for p, s in ((h1, "H"), (o3, "O"), (h2, "H"), (c, "C")):
        etiq(t, p[0], p[1], f"$\\mathrm{{{s}}}$", police=ATOME)
    liaison(t, h1, o3, 1)
    liaison(t, o3, h2, 1)
    doublet(t, o3, 90)
    doublet(t, o3, 0)
    for a in (90, 330, 210):
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        trait(t, (c[0] + 0.2 * ux, c[1] + 0.2 * uy), (c[0] + 0.6 * ux, c[1] + 0.6 * uy), "cFructose", 1.0)
    etiq(t, c[0] + 0.4 * math.cos(math.radians(30)), c[1] + 0.4 * math.sin(math.radians(30)), r"$\oplus$", police=PETIT)
    etiq(t, 2.35, 0.8, "$+$", police=LEG)
    arc_fleche(t, (1.42, 0.86), (1.95, 1.4), (2.9, 1.4), (3.36, 0.96), "cFlecheSucre")
    etiq(t, c[0], 0.08, r"$\mathrm{R^+}$ (partie fructose)", ancre="north", coul="cFructose", police=PETIT)
    etiq(t, 4.35, 0.8, r"$\longrightarrow \mathrm{[R{-}OH_2]^+}$", ancre="west", police=TXT)
    etiq(t, 0, -0.65, r"donneur : doublet non liant de O ; accepteur : C de $\mathrm{R^+}$", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


def ex4_choix():
    t = debut()
    k = 0.04                                  # 0,04 cm par minute : 150 min → 6 cm
    rangs = ((60, "otInk"), (70, VERT), (80, "otInk"))
    for i, (T, coul) in enumerate(rangs):
        y = 2.0 - 0.8 * i
        duree = EX4_DUREES[T]
        rect(t, (0, y), (float(duree) * k, y + 0.45), "otGreen!35" if T == 70 else "cSaccharose!25", VERT if T == 70 else "cSaccharose")
        etiq(t, -0.12, y + 0.225, f"${T}$ °C : ${dec(arrondi(duree, 0) if T == 60 else duree, 0 if T == 60 else 1)}$ min", ancre="east", coul=coul,
             police=PETIT)
    xl = EX4_LIMITE * k
    pointille(t, (xl, -0.05), (xl, 2.75), "otOrange")
    etiq(t, xl, 2.8, r"une heure : $60$ min", ancre="south", coul="otOrange", police=PETIT)
    t.append(rf"\draw[otMuted, line width=0.7pt] (0,0) -- (6.0,0);")
    for m in range(0, 151, 30):
        trait(t, (m * k, -0.08), (m * k, 0.08), "otInk!70", 0.6)
        etiq(t, m * k, -0.14, f"${m}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 6.0, -0.5, "durée (min)", ancre="north east", coul=GRIS, police=PETIT)
    etiq(t, -2.3, -0.95, r"$70$ °C : la plus basse température qui convient", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Cinétique chimique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le bâton lumineux", r"La couleur de la betterave à la cuisson", r"L’enzyme qui transforme le dioxyde de carbone",
              r"Type bac : le sucre inverti des pâtissiers"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.5, 3.75, 2.0, 1.5
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    for T, coul in BAINS:
        courbe(t, [(x0 + d / 360 * lx, y0 + e_ex1(T, d) / EX1_E0 * ly) for d in dates(360, 6)], coul, 1.2)
    return fin(t)


FIGURES = {
    "concentration-de-e-dans-trois-batons": ex1_enonce(),
    "temps-de-demi-reaction-a-20-degres": ex1_demi(),
    "temps-de-demi-reaction-selon-la-temperature": ex1_barres(),
    "tangentes-a-l-origine": ex1_tangentes(),
    "concentration-divisee-par-deux": ex1_division(),
    "absorbance-de-la-betanine": ex2_enonce(),
    "demi-reaction-de-la-betanine": ex2_demi(),
    "vitesses-par-les-tangentes": ex2_vitesses(),
    "vitesse-proportionnelle-a-la-concentration": ex2_proportionnelle(),
    "duree-pour-garder-80-pour-cent": ex2_garder(),
    "capillaire-et-globules-rouges": ex3_enonce(),
    "dioxyde-de-carbone-restant-sans-enzyme": ex3_sans_enzyme(),
    "durees-avec-et-sans-enzyme": ex3_durees(),
    "cycle-de-l-anhydrase-carbonique": ex3_cycle(),
    "fleches-courbes-acte-1": ex3_lewis(),
    "saccharose-glucose-et-fructose": ex4_enonce(),
    "demi-reactions-successives-du-saccharose": ex4_demi(),
    "vitesses-du-saccharose": ex4_vitesses(),
    "fleches-courbes-actes-1-et-3": ex4_lewis(),
    "duree-pour-inverser-90-pour-cent": ex4_choix(),
    "carte-exercices-cinetique-chimique": carte(),
}
