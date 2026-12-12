# -*- coding: utf-8 -*-
"""Figures de la page « Circuit RC et condensateur : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : circuits (sens des flèches
de tension et du courant, convention récepteur du condensateur), courbes de
charge et de décharge recalculées point par point, tangentes à l'origine,
seuils, droites de charge à intensité constante, échelles et barres.

La page a 4 exercices : ex1_* (la sonde d'humidité d'une jardinière), ex2_*
(l'essuie-glace intermittent), ex3_* (le feu arrière qui reste allumé à
l'arrêt) et ex4_* (type bac : la mémoire vive d'un ordinateur).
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
COURANT = "cCourant"
TENSION = "cTension"

PREAMBULE_EXTRA = r"""
\definecolor{cCourant}{HTML}{D35400}
\definecolor{cTension}{HTML}{1A5276}
\definecolor{cCuivre}{HTML}{B9770E}
\definecolor{cVernis}{HTML}{F5CBA7}
\definecolor{cCarte}{HTML}{ABB2B9}
\definecolor{cTerre}{HTML}{A0785A}
\definecolor{cBac}{HTML}{6E2C00}
\definecolor{cFeuille}{HTML}{229954}
\definecolor{cSec}{HTML}{CA6F1E}
\definecolor{cArrosee}{HTML}{2874A6}
\definecolor{cSeuilArrosage}{HTML}{E74C3C}
\definecolor{cEau}{HTML}{5DADE2}
\definecolor{cEssuie}{HTML}{6C3483}
\definecolor{cSeuil}{HTML}{F39C12}
\definecolor{cFeu}{HTML}{922B21}
\definecolor{cMemoire}{HTML}{117864}
\definecolor{cChaud}{HTML}{DC7633}
"""


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
E_CHARGE = F(160, 100) * F(1, 10 ** 19)        # charge élémentaire (C)
EX1_I = F(50, 10) * F(1, 10 ** 6)              # intensité constante du module (A) : 5,0 µA
EX1_U = F(25, 10)                              # tension de fin de mesure (V)
EX1_C_SEC = 50                                 # terre sèche (pF)
EX1_C_ARROSEE = 250                            # terre bien arrosée (pF)
EX1_SEUIL = 100                                # l'arrosage se déclenche sous 100 pF
EX1_DT = 80                                    # durée mesurée aujourd'hui (µs)
EX1_C_AIR = 10                                 # sonde dans l'air (pF)
EX1_EPS_EAU = 80                               # permittivité de l'eau : 80 ε₀
EX2_E = 12                                     # batterie (V)
EX2_C = 100                                    # capacité (µF)
EX2_R = 39                                     # réglage de la résistance (kΩ)
EX2_US = 8                                     # seuil du déclencheur (V), 8,0 V
EX2_R_MIN, EX2_R_MAX = 18, 180                 # plage de la résistance réglable (kΩ)
EX2_PAUSE = 10                                 # pause voulue (s)
EX3_C = 1                                      # capacité (F), 1,0 F
EX3_U0 = 5                                     # tension à l'arrêt du vélo (V), 5,0 V
EX3_US = 2                                     # le feu reste bien visible tant que u ≥ 2,0 V
EX3_TAU = 270                                  # temps caractéristique lu sur la courbe (s)
EX4_C = 20                                     # capacité d'une cellule (fF)
EX4_E = F(12, 10)                              # tension d'écriture d'un bit 1 (V)
EX4_RT = 5                                     # transistor passant (kΩ), 5,0 kΩ
EX4_RF = F(60, 10) * 10 ** 12                  # résistance de fuite (Ω), 6,0 × 10¹² Ω
EX4_US = F(60, 100)                            # seuil de lecture (V), 0,60 V
EX4_RAFR = 64                                  # rafraîchissement (ms)
EX4_RAFR_CHAUD = 32                            # au-delà de 85 °C (ms)
EX4_T, EX4_T_CHAUD = 85, 95                    # températures (°C)

# Grandeurs calculées, comme dans la page
EX1_Q_SEC = F(EX1_C_SEC, 10 ** 12) * EX1_U                         # 1,25 × 10⁻¹⁰ C
EX1_DT_SEC = F(EX1_C_SEC, 10 ** 12) * EX1_U / EX1_I * 10 ** 6      # 25 µs
EX1_DT_ARROSEE = F(EX1_C_ARROSEE, 10 ** 12) * EX1_U / EX1_I * 10 ** 6   # 125 µs
EX1_C_AUJ = EX1_I * F(EX1_DT, 10 ** 6) / EX1_U * 10 ** 12          # 160 pF
EX1_EPS = {"air": 1, "sec": F(EX1_C_SEC, EX1_C_AIR), "auj": EX1_C_AUJ / EX1_C_AIR,
           "arrosee": F(EX1_C_ARROSEE, EX1_C_AIR), "eau": EX1_EPS_EAU}      # 1 ; 5 ; 16 ; 25 ; 80 (en ε₀)
LN3 = math.log(3)
EX2_TAU = EX2_R * 1000 * EX2_C / 10 ** 6                           # 3,9 s
EX2_U_TAU = EX2_E * (1 - math.exp(-1))                             # 7,59 V
EX2_TS = EX2_TAU * math.log(EX2_E / (EX2_E - EX2_US))              # 4,28 s
EX2_TS_MIN = EX2_R_MIN * 1000 * EX2_C / 10 ** 6 * LN3              # 1,98 s
EX2_TS_MAX = EX2_R_MAX * 1000 * EX2_C / 10 ** 6 * LN3              # 19,8 s
EX2_R_PAUSE = EX2_PAUSE / (EX2_C / 10 ** 6 * LN3) / 1000           # 91,0 kΩ
EX3_R = EX3_TAU / EX3_C                                            # 270 Ω
EX3_U_TAU = EX3_U0 * math.exp(-1)                                  # 1,84 V
EX3_I0 = -EX3_U0 / EX3_R * 1000                                    # −18,5 mA
EX3_I_TAU = EX3_I0 * math.exp(-1)                                  # −6,8 mA
EX3_DUREE = EX3_TAU * math.log(EX3_U0 / EX3_US)                    # 247 s
EX4_Q = F(EX4_C, 10 ** 15) * EX4_E                                 # 2,4 × 10⁻¹⁴ C
EX4_N = EX4_Q / E_CHARGE                                           # 1,5 × 10⁵ électrons
EX4_TAU_E = EX4_RT * 1000 * EX4_C / 10 ** 15 * 10 ** 9             # 0,10 ns
EX4_TAU_F = float(EX4_RF) * EX4_C / 10 ** 15 * 1000                # 120 ms
EX4_TLIM = EX4_TAU_F * math.log(float(EX4_E / EX4_US))             # 83,2 ms
EX4_U_RAFR = float(EX4_E) * math.exp(-EX4_RAFR / EX4_TAU_F)        # 0,704 V
EX4_TAU_CHAUD = EX4_TAU_F / 2                                      # 60 ms
EX4_TLIM_CHAUD = EX4_TAU_CHAUD * math.log(float(EX4_E / EX4_US))   # 41,6 ms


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


def boite(t, c, w, h, texte, coul, police=TXT):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill={coul}!8, rounded corners=4pt] ({f2(c[0] - w / 2)},{f2(c[1] - h / 2)}) rectangle "
             rf"({f2(c[0] + w / 2)},{f2(c[1] + h / 2)});")
    etiq(t, c[0], c[1], texte, coul="otInk", police=police)


def chaine(t, boites, operations, coul, w=5.4, h=0.62, pas=1.3):
    """Calcul en chaîne, de haut en bas : une boîte par grandeur, une flèche par opération (écrite à droite de la flèche)."""
    y0 = (len(boites) - 1) * pas
    for i, texte in enumerate(boites):
        boite(t, (w / 2, y0 - i * pas), w, h, texte, coul)
    xf = 0.6
    for i, op in enumerate(operations):
        ya, yb = y0 - i * pas - h / 2 - 0.06, y0 - (i + 1) * pas + h / 2 + 0.06
        fleche(t, (xf, ya), (xf, yb), VERT, 1.0)
        etiq(t, xf + 0.16, (ya + yb) / 2, op, ancre="west", coul=VERT, police=PETIT)


class Fond:
    """Repère tracé à la main : rang où placer les fonds blancs des étiquettes (après le quadrillage)."""
    def __init__(self, ins):
        self.ins = ins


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


def charge(e, tau, t):
    """Charge d'un circuit RC : E × (1 − e^(−t/τ))."""
    return float(e) * (1 - math.exp(-float(t) / float(tau)))


def decharge(u0, tau, t):
    """Décharge d'un circuit RC : U₀ × e^(−t/τ)."""
    return float(u0) * math.exp(-float(t) / float(tau))


def pas_de(tmax, n, t0=0):
    return [float(t0) + (float(tmax) - float(t0)) * i / n for i in range(n + 1)]


# ---------------------------------------------------------------------------
# Symboles des circuits
# ---------------------------------------------------------------------------
FIL = "otInk, line width=0.9pt"


def fil(t, *points, extra=""):
    t.append(rf"\draw[{FIL}{extra}] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in points) + ";")


def noeud(t, x, y):
    t.append(rf"\fill[otInk] ({f2(x)},{f2(y)}) circle (2pt);")


def generateur_v(t, x, y):
    """Générateur (pile, batterie) sur un fil vertical : grand trait fin (pôle +) en haut, petit trait épais (pôle −) en bas."""
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x - 0.3)},{f2(y + 0.09)}) -- ({f2(x + 0.3)},{f2(y + 0.09)});")
    t.append(rf"\draw[otInk, line width=2.4pt] ({f2(x - 0.15)},{f2(y - 0.09)}) -- ({f2(x + 0.15)},{f2(y - 0.09)});")
    etiq(t, x + 0.34, y + 0.24, "$+$", ancre="west", police=TXT, extra=", inner sep=0pt")


def resistance_h(t, x, y, variable=False, coul="otInk"):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=white] ({f2(x - 0.42)},{f2(y - 0.15)}) rectangle ({f2(x + 0.42)},{f2(y + 0.15)});")
    if variable:   # résistance réglable : flèche oblique qui traverse le symbole
        t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=1.8mm]}}] ({f2(x - 0.5)},{f2(y - 0.36)}) -- ({f2(x + 0.5)},{f2(y + 0.36)});")


def resistance_v(t, x, y, coul="otInk", pointilles=False):
    style = ", dash pattern=on 2.5pt off 1.5pt" if pointilles else ""
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=white{style}] ({f2(x - 0.15)},{f2(y - 0.42)}) rectangle ({f2(x + 0.15)},{f2(y + 0.42)});")


def condensateur_v(t, x, y, coul="otInk"):
    """Condensateur sur un fil vertical : deux armatures horizontales écartées de 0,2 cm (le fil s'arrête aux armatures)."""
    t.append(rf"\draw[{coul}, line width=2pt] ({f2(x - 0.32)},{f2(y + 0.1)}) -- ({f2(x + 0.32)},{f2(y + 0.1)});")
    t.append(rf"\draw[{coul}, line width=2pt] ({f2(x - 0.32)},{f2(y - 0.1)}) -- ({f2(x + 0.32)},{f2(y - 0.1)});")


def interrupteur_h(t, x1, x2, y):
    """Interrupteur ouvert sur un fil horizontal, de x1 à x2."""
    t.append(rf"\draw[{FIL}] ({f2(x1)},{f2(y)}) -- ({f2(x2 - 0.06)},{f2(y + 0.34)});")
    noeud(t, x1, y)
    t.append(rf"\draw[{FIL}, fill=white] ({f2(x2)},{f2(y)}) circle (2pt);")


def masse(t, x, y):
    """Masse (0 V) : trois traits de longueur décroissante sous le point (x, y)."""
    for k, l in enumerate((0.36, 0.24, 0.12)):
        trait(t, (x - l / 2, y - 0.1 * k), (x + l / 2, y - 0.1 * k), "otInk", 0.9)


def courant(t, x, y, sens, nom, cote_="above"):
    dx, dy = {"droite": (0.18, 0), "gauche": (-0.18, 0), "bas": (0, -0.18), "haut": (0, 0.18)}[sens]
    t.append(rf"\draw[{COURANT}, line width=1.1pt, -{{Stealth[length=2.4mm]}}] ({f2(x - dx)},{f2(y - dy)}) -- ({f2(x + dx)},{f2(y + dy)});")
    ancre, ex, ey = {"above": ("south", 0, 0.16), "below": ("north", 0, -0.16), "right": ("west", 0.2, 0), "left": ("east", -0.2, 0)}[cote_]
    etiq(t, x + ex, y + ey, nom, ancre=ancre, coul=COURANT, police=LEG)


def tension(t, a, b, nom, ancre, dx=0.0, dy=0.0):
    """Flèche de tension : la pointe désigne la borne de plus haut potentiel dans l'écriture u = V(pointe) − V(queue)."""
    fleche(t, a, b, TENSION, 1.0)
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, nom, ancre=ancre, coul=TENSION, police=LEG)


# ---------------------------------------------------------------------------
# Exercice 1 : la sonde d'humidité d'une jardinière
# ---------------------------------------------------------------------------
BAC = (0.0, 7.9, 2.3)                          # jardinière : x de 0 à 7, bord à y = 2,3
SOL = 2.0                                      # surface de la terre
SONDE = (1.5, 2.2, 0.5, 3.0)                   # carte de la sonde : x de 1,5 à 2,2, y de 0,5 à 3,0
PISTES = ((1.62, 1.78), (1.92, 2.08))          # deux pistes de cuivre côte à côte
PISTE_Y = (0.65, 2.85)
MODULE = (3.0, 6.7, 2.7, 4.35)                # module de mesure


def plante(t, x):
    trait(t, (x, SOL), (x, SOL + 1.25), "cFeuille!70!black", 1.4)
    for sens, y in ((-1, SOL + 0.55), (1, SOL + 0.85), (-1, SOL + 1.1)):
        t.append(rf"\draw[cFeuille!70!black, line width=0.7pt, fill=cFeuille!55, rotate around={{{30 * sens}:({f2(x)},{f2(y)})}}] "
                 rf"({f2(x + 0.32 * sens)},{f2(y)}) ellipse (0.32 and 0.12);")


def ex1_enonce():
    t = debut()
    x0, x1, h = BAC
    plein(t, (x0 + 0.06, 0.06), (x1 - 0.06, SOL), "cTerre!35")
    t.append(rf"\draw[cBac, line width=1.6pt] ({f2(x0)},{f2(h)}) -- ({f2(x0)},0) -- ({f2(x1)},0) -- ({f2(x1)},{f2(h)});")
    plante(t, 7.25)
    a, b, ya, yb = SONDE
    rect(t, (a, ya), (b, yb), "cCarte!35")
    for xa, xb in PISTES:
        plein(t, (xa, PISTE_Y[0]), (xb, PISTE_Y[1]), "cCuivre")
    t.append(rf"\draw[cVernis!80!black, line width=0.5pt] ({f2(a + 0.06)},{f2(PISTE_Y[0] - 0.06)}) rectangle ({f2(b - 0.06)},{f2(PISTE_Y[1] + 0.06)});")
    ma, mb, my0, my1 = MODULE
    fil(t, ((PISTES[0][0] + PISTES[0][1]) / 2, yb), ((PISTES[0][0] + PISTES[0][1]) / 2, 3.9), (ma, 3.9))
    fil(t, ((PISTES[1][0] + PISTES[1][1]) / 2, yb), ((PISTES[1][0] + PISTES[1][1]) / 2, 3.45), (ma, 3.45))
    t.append(rf"\draw[{NAVY}, line width=0.9pt, fill={NAVY}!6, rounded corners=4pt] ({f2(ma)},{f2(my0)}) rectangle ({f2(mb)},{f2(my1)});")
    etiq(t, (ma + mb) / 2, my1 - 0.12, "module de mesure", ancre="north", coul=NAVY, police=TXT)
    etiq(t, (ma + mb) / 2, my1 - 0.62, r"charge à $I = 5{,}0$ µA", ancre="north", police=PETIT)
    t.append(rf"\node[anchor=south, draw=otInk!60, line width=0.7pt, rounded corners=2pt, fill=white, font={TXT}, inner xsep=5pt, inner ysep=2.5pt] "
             rf"at ({f2((ma + mb) / 2)},{f2(my0 + 0.12)}) {{$\Delta t = {EX1_DT}$ µs}};")
    etiq(t, 2.62, 1.45, "pistes de cuivre", ancre="south west", coul="cCuivre!70!black", police=PETIT)
    etiq(t, 2.62, 1.45, "sous un vernis isolant", ancre="north west", coul="cCuivre!70!black", police=PETIT)
    trait(t, (2.57, 1.45), (PISTES[1][1], 1.45), "cCuivre!70!black", 0.6)
    etiq(t, 5.2, 0.45, "terre de la jardinière", ancre="center", coul="cTerre!50!black", police=TXT)
    return fin(t)


# coupe de la sonde : une carte, deux pistes côte à côte, le vernis, la terre au-dessus
COUPE_CARTE = (0.0, 5.0, 0.0, 0.4)
COUPE_PISTES = ((0.8, 1.8), (3.2, 4.2))        # piste + à gauche, piste − à droite
COUPE_VERNIS = 0.62
COUPE_CENTRE = (2.5, 0.55)
COUPE_RAYONS = (0.9, 1.3, 1.7)                 # lignes de champ : de la piste + vers la piste −


def ex1_condensateur():
    t = debut()
    x0, x1, y0, y1 = COUPE_CARTE
    plein(t, (x0, COUPE_VERNIS), (x1, 2.75), "cTerre!25")
    rect(t, (x0, y0), (x1, y1), "cCarte!45")
    plein(t, (x0 + 0.5, y1), (x1 - 0.5, COUPE_VERNIS), "cVernis!70")
    for xa, xb in COUPE_PISTES:
        plein(t, (xa, y1), (xb, 0.55), "cCuivre")
    cx, cy = COUPE_CENTRE
    for r in COUPE_RAYONS:
        t.append(rf"\draw[{NAVY}!70, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(cx - r)},{f2(cy)}) arc[start angle=180, end angle=0, radius={f2(r)}];")
        t.append(rf"\draw[{NAVY}!70, line width=0.7pt, {FLECHE}] ({f2(cx - 0.02)},{f2(cy + r)}) -- ({f2(cx + 0.06)},{f2(cy + r)});")
    etiq(t, 1.3, -0.12, r"piste $+q$", ancre="north", coul="cCuivre!80!black", police=TXT)
    etiq(t, 3.7, -0.12, r"piste $-q$", ancre="north", coul="cCuivre!80!black", police=TXT)
    tension(t, (3.7, -0.85), (1.3, -0.85), r"$u = 2{,}5$ V", "north", dy=-0.08)
    etiq(t, 4.95, 2.68, "terre : l’isolant", ancre="north east", coul="cTerre!60!black", police=PETIT)
    etiq(t, 2.5, 3.05, r"$q = C\,u = 1{,}25 \times 10^{-10}$ C", ancre="south", coul=VERT, police=LEG)
    return fin(t)


def ex1_rampes():
    t = debut()
    g = Graphe(t, 140, 3, 7.0, 3.6, 10, F(1, 4), 20, F(1, 2), r"$t$ (µs)", r"$u$ (V)", yd=1)
    for c_, dt_, coul in ((EX1_C_SEC, EX1_DT_SEC, "cSec"), (EX1_C_ARROSEE, EX1_DT_ARROSEE, "cArrosee")):
        pointille(t, g.P(dt_, EX1_U), g.P(dt_, 0), coul)
    pointille(t, g.P(0, EX1_U), g.P(EX1_DT_ARROSEE, EX1_U))
    etiq(t, g.X(EX1_DT_SEC) + 0.08, g.Y(EX1_U) + 0.1, r"$\Delta t = 25$ µs", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX1_DT_ARROSEE) - 0.05, g.Y(EX1_U) + 0.1, r"$\Delta t = 125$ µs", ancre="south east", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(28), g.Y(2.0), r"terre sèche : $50$ pF", ancre="west", coul="cSec", police=PETIT, fond=g)
    etiq(t, g.X(78), g.Y(1.05), r"terre arrosée : $250$ pF", ancre="north west", coul="cArrosee", police=PETIT, fond=g)
    courbe(t, [g.P(0, 0), g.P(EX1_DT_SEC, EX1_U)], "cSec")
    courbe(t, [g.P(0, 0), g.P(EX1_DT_ARROSEE, EX1_U)], "cArrosee")
    point(t, *g.P(EX1_DT_SEC, EX1_U), "cSec")
    point(t, *g.P(EX1_DT_ARROSEE, EX1_U), "cArrosee")
    return fin(t)


ECHELLE_C = 0.028                               # échelle des capacités : 0,028 cm par pF


def ex1_jauge():
    t = debut()
    k = ECHELLE_C
    plein(t, (0, 0), (EX1_SEUIL * k, 0.35), "cSeuilArrosage!18")
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- ({f2(270 * k)},0);")
    for v in range(0, 260, 50):
        trait(t, (v * k, -0.08), (v * k, 0.08), GRIS, 0.6)
        etiq(t, v * k, -0.12, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 270 * k + 0.05, -0.12, r"$C$ (pF)", ancre="north west", coul=GRIS, police=PETIT)
    etiq(t, 0.65, 0.42, "arrosage", ancre="south", coul="cSeuilArrosage", police=PETIT)
    for v, texte, coul, haut in ((EX1_C_SEC, "terre sèche", "cSec", 1.05), (EX1_SEUIL, "seuil", "cSeuilArrosage", 1.55),
                                 (EX1_C_AUJ, r"aujourd’hui : $160$ pF", VERT, 1.05), (EX1_C_ARROSEE, "terre arrosée", "cArrosee", 1.55)):
        trait(t, (v * k, 0), (v * k, haut - 0.05), coul, 1.2)
        point(t, v * k, 0, coul, 0.08)
        etiq(t, v * k, haut, texte, ancre="south", coul=coul, police=PETIT)
    return fin(t)


ECHELLE_EPS = 0.075                             # barres des permittivités : 0,075 cm par ε₀


def ex1_permittivites():
    t = debut()
    k = ECHELLE_EPS
    lignes = (("air", EX1_EPS["air"], GRIS), ("terre sèche", EX1_EPS["sec"], "cSec"), ("aujourd’hui", EX1_EPS["auj"], VERT),
              ("eau", EX1_EPS["eau"], "cEau"))
    for i, (nom, v, coul) in enumerate(lignes):
        y = 2.4 - 0.75 * i
        plein(t, (0, y - 0.2), (float(v) * k, y + 0.2), coul)
        etiq(t, -0.1, y, nom, ancre="east", coul=coul, police=TXT)
        etiq(t, float(v) * k + 0.1, y, f"${dec(v, 0)}\\,\\varepsilon_0$", ancre="west", coul=coul, police=TXT)
    trait(t, (0, -0.15), (0, 2.75), "otInk!60", 0.8)
    etiq(t, 3.0, -0.3, r"$\varepsilon$ en multiples de $\varepsilon_0$, à la même échelle", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : l'essuie-glace intermittent
# ---------------------------------------------------------------------------
C2 = dict(L=4.0, H=3.0, yg=1.5, xr=2.0)        # circuit : générateur à gauche, R en haut, C à droite


def circuit_rc(t, declencheur, u_r):
    L, H, yg, xr = C2["L"], C2["H"], C2["yg"], C2["xr"]
    fil(t, (0, yg + 0.09), (0, H), (xr - 0.42, H))
    fil(t, (xr + 0.42, H), (L, H), (L, yg + 0.1))
    fil(t, (L, yg - 0.1), (L, 0), (0, 0), (0, yg - 0.09))
    generateur_v(t, 0, yg)
    resistance_h(t, xr, H, variable=True)
    condensateur_v(t, L, yg)
    etiq(t, xr, H - 0.4, "$R$", ancre="north", police=LEG)
    etiq(t, L + 0.42, yg, "$C$", ancre="west", police=LEG)
    courant(t, 0.85, H, "droite", "$i$", "above")
    tension(t, (-0.5, yg - 0.6), (-0.5, yg + 0.6), "$E$", "east", dx=-0.08)
    tension(t, (L - 0.55, yg - 0.6), (L - 0.55, yg + 0.6), "$u$", "east", dx=-0.08)
    if u_r:
        tension(t, (xr + 0.6, H + 0.55), (xr - 0.6, H + 0.55), "$u_R$", "south", dy=0.08)
    if declencheur:
        noeud(t, L, H)
        noeud(t, L, 0)
        fil(t, (L, H), (6.3, H), (6.3, 2.05))
        fil(t, (L, 0), (6.3, 0), (6.3, 0.95))
        t.append(rf"\draw[{NAVY}, line width=0.9pt, fill={NAVY}!6, rounded corners=4pt] (4.85,0.95) rectangle (7.75,2.05);")
        etiq(t, 6.3, 1.5, "déclencheur", ancre="south", coul=NAVY, police=TXT)
        etiq(t, 6.3, 1.5, "du balayage", ancre="north", coul=NAVY, police=TXT)


def ex2_enonce():
    t = debut()
    circuit_rc(t, True, False)
    return fin(t)


def ex2_mailles():
    t = debut()
    circuit_rc(t, False, True)
    etiq(t, 2.0, -0.45, r"$E = u_R + u$", ancre="north", coul=VERT, police=LEG)
    etiq(t, 2.0, -1.0, r"$RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t} + u = E$", ancre="north", coul=VERT, police=LEG)
    return fin(t)


def ex2_charge():
    t = debut()
    g = Graphe(t, 20, 14, 7.0, 3.85, 1, 1, 2, 2, r"$t$ (s)", r"$u$ (V)")
    pointille(t, g.P(0, EX2_E), g.P(20, EX2_E), GRIS)
    etiq(t, g.X(20) - 0.05, g.Y(EX2_E) + 0.06, r"$E = 12$ V", ancre="south east", coul=GRIS, police=PETIT, fond=g)
    pointille(t, g.P(EX2_TAU, EX2_U_TAU), g.P(EX2_TAU, 0), VERT)
    pointille(t, g.P(0, EX2_U_TAU), g.P(EX2_TAU, EX2_U_TAU), VERT)
    etiq(t, g.X(EX2_TAU) + 0.1, g.Y(1.2), r"$\tau = 3{,}9$ s", ancre="west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX2_TAU) + 0.12, g.Y(EX2_U_TAU) - 0.05, r"$63$ \% de $E$ : $7{,}6$ V", ancre="north west", coul=VERT, police=PETIT, fond=g)
    trait(t, g.P(0, 0), g.P(EX2_TAU, EX2_E), VERT, 0.9, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(EX2_TAU) + 0.1, g.Y(EX2_E) + 0.06, "tangente à l’origine", ancre="south west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(x, charge(EX2_E, EX2_TAU, x)) for x in pas_de(20, 80)], "cEssuie")
    point(t, *g.P(EX2_TAU, EX2_U_TAU), VERT)
    return fin(t)


def ex2_pause():
    t = debut()
    g = Graphe(t, 10, 14, 7.0, 3.85, F(1, 2), 1, 1, 2, r"$t$ (s)", r"$u$ (V)")
    pointille(t, g.P(0, EX2_E), g.P(10, EX2_E), GRIS)
    etiq(t, g.X(10) - 0.05, g.Y(EX2_E) + 0.06, r"$E = 12$ V", ancre="south east", coul=GRIS, police=PETIT, fond=g)
    trait(t, g.P(0, EX2_US), g.P(10, EX2_US), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(10) - 0.05, g.Y(EX2_US) - 0.06, r"seuil : $u_s = 8{,}0$ V", ancre="north east", coul="cSeuil!80!black", police=PETIT, fond=g)
    pointille(t, g.P(EX2_TS, EX2_US), g.P(EX2_TS, 0), VERT)
    courbe(t, [g.P(x, charge(EX2_E, EX2_TAU, x)) for x in pas_de(10, 60)], "cEssuie")
    point(t, *g.P(EX2_TS, EX2_US), VERT)
    cote(t, (0, -0.75), (g.X(EX2_TS), -0.75), r"pause : $t_s \approx 4{,}3$ s", coul=VERT, ancre="north", dy=-0.06, police=PETIT)
    etiq(t, g.X(EX2_TS) + 0.1, g.Y(EX2_US) + 0.5, "balayage", ancre="south west", coul=VERT, police=PETIT, fond=g)
    return fin(t)


def ex2_reglage():
    t = debut()
    g = Graphe(t, 200, 22, 7.0, 3.85, 10, 2, 40, 4, r"$R$ (k$\Omega$)", r"$t_s$ (s)")
    pente = EX2_C / 10 ** 6 * 1000 * LN3          # secondes par kΩ
    trait(t, g.P(0, 0), g.P(200, 200 * pente), "cEssuie!45", 0.8, ", dash pattern=on 3pt off 2pt")
    courbe(t, [g.P(EX2_R_MIN, EX2_TS_MIN), g.P(EX2_R_MAX, EX2_TS_MAX)], "cEssuie", 1.6)
    for r_, ts_, texte, ancre in ((EX2_R_MIN, EX2_TS_MIN, r"$18$ k$\Omega$ : $2{,}0$ s", "north west"),
                                  (EX2_R_MAX, EX2_TS_MAX, r"$180$ k$\Omega$ : $19{,}8$ s", "north west")):
        point(t, *g.P(r_, ts_), "cEssuie")
        etiq(t, g.X(r_) + 0.12, g.Y(ts_) - 0.04, texte, ancre=ancre, coul="cEssuie", police=PETIT, fond=g)
    pointille(t, g.P(0, EX2_PAUSE), g.P(EX2_R_PAUSE, EX2_PAUSE), VERT)
    pointille(t, g.P(EX2_R_PAUSE, EX2_PAUSE), g.P(EX2_R_PAUSE, 0), VERT)
    point(t, *g.P(EX2_R_PAUSE, EX2_PAUSE), VERT)
    etiq(t, g.X(EX2_R_PAUSE) - 0.1, g.Y(EX2_PAUSE) + 0.08, r"$10$ s pour $R \approx 91$ k$\Omega$", ancre="south east", coul=VERT, police=PETIT, fond=g)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le feu arrière qui reste allumé à l'arrêt
# ---------------------------------------------------------------------------
def graphe_feu(t):
    return Graphe(t, 900, F(11, 2), 7.2, 3.85, 30, F(1, 2), 90, 1, r"$t$ (s)", r"$u$ (V)")


def ex3_enonce():
    t = debut()
    g = graphe_feu(t)
    courbe(t, [g.P(x, decharge(EX3_U0, EX3_TAU, x)) for x in pas_de(900, 90)], "cFeu")
    etiq(t, g.X(900) - 0.05, g.Y(5.3), "décharge du condensateur dans le feu", ancre="north east", coul="cFeu", police=PETIT, fond=g)
    return fin(t)


C3 = dict(L=3.2, H=2.6, y=1.3)                 # condensateur à gauche, feu (résistance R) à droite


def ex3_circuit():
    t = debut()
    L, H, y = C3["L"], C3["H"], C3["y"]
    fil(t, (0, y + 0.1), (0, H), (L, H), (L, y + 0.42))
    fil(t, (0, y - 0.1), (0, 0), (L, 0), (L, y - 0.42))
    condensateur_v(t, 0, y)
    resistance_v(t, L, y)
    etiq(t, 0.42, y, "$C$", ancre="west", police=LEG)
    etiq(t, L - 0.3, y, "$R$", ancre="east", police=LEG)
    etiq(t, L + 0.25, H - 0.05, "feu arrière", ancre="north west", coul="cFeu", police=PETIT)
    courant(t, 1.6, H, "gauche", "$i$", "above")
    tension(t, (-0.55, y - 0.6), (-0.55, y + 0.6), "$u$", "east", dx=-0.08)
    tension(t, (L + 0.55, y + 0.6), (L + 0.55, y - 0.6), "$u_R$", "west", dx=0.08)
    etiq(t, 1.6, -0.45, r"$u + u_R = 0$", ancre="north", coul=VERT, police=LEG)
    etiq(t, 1.6, -1.0, r"$RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t} + u = 0$", ancre="north", coul=VERT, police=LEG)
    return fin(t)


def ex3_tangente():
    t = debut()
    g = graphe_feu(t)
    trait(t, g.P(0, EX3_U0), g.P(EX3_TAU, 0), VERT, 0.9, ", dash pattern=on 4pt off 2pt")
    pointille(t, g.P(0, EX3_U_TAU), g.P(EX3_TAU, EX3_U_TAU), VERT)
    pointille(t, g.P(EX3_TAU, EX3_U_TAU), g.P(EX3_TAU, 0), VERT)
    etiq(t, g.X(EX3_TAU) + 0.1, g.Y(EX3_U_TAU) + 0.05, r"$37$ \% de $5{,}0$ V : $1{,}84$ V", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX3_TAU) + 0.1, g.Y(0.3), r"tangente : $\tau = 270$ s", ancre="west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(x, decharge(EX3_U0, EX3_TAU, x)) for x in pas_de(900, 90)], "cFeu")
    point(t, *g.P(EX3_TAU, EX3_U_TAU), VERT)
    return fin(t)


I3 = dict(lx=7.2, ly=3.6, imin=-20, tmax=900)   # repère de l'intensité : i de −20 mA (en bas) à 0 (axe des temps, en haut)


def ex3_intensite():
    t = debut()
    lx, ly, imin, tmax = I3["lx"], I3["ly"], I3["imin"], I3["tmax"]
    X = lambda v: float(v) * lx / tmax
    Y = lambda i: ly * (1 - float(i) / imin)
    for k in range(0, tmax + 1, 30):
        trait(t, (X(k), 0), (X(k), ly), "otRule", 0.4)
    for i in range(imin, 1, 2):
        trait(t, (0, Y(i)), (lx, Y(i)), "otRule", 0.4)
    g = Fond(len(t))                       # les fonds des étiquettes se placent ici, sur le quadrillage
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,{f2(ly)}) -- ({f2(lx + 0.35)},{f2(ly)});")
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(ly + 0.35)});")
    for k in range(90, tmax + 1, 90):
        etiq(t, X(k), ly + 0.08, grad(k, 0), ancre="south", coul=GRIS, police=PETIT)
    for i in range(imin, 1, 5):
        etiq(t, -0.08, Y(i), grad(i, 0), ancre="east", coul=GRIS, police=PETIT)
    etiq(t, lx + 0.42, ly, r"$t$ (s)", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 0.1, ly + 0.55, r"$i$ (mA)", ancre="south west", coul=GRIS, police=PETIT)
    pointille(t, (X(EX3_TAU), Y(EX3_I_TAU)), (X(EX3_TAU), ly), VERT)
    etiq(t, X(0) + 0.2, Y(EX3_I0) - 0.04, r"$i(0) \approx -18{,}5$ mA", ancre="north west", coul=VERT, police=PETIT, fond=g)
    etiq(t, X(EX3_TAU) + 0.12, Y(EX3_I_TAU) - 0.05, r"$-6{,}8$ mA à $t = \tau$", ancre="north west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [(X(x), Y(EX3_I0 * math.exp(-x / EX3_TAU))) for x in pas_de(900, 90)], "cFeu")
    point(t, X(0), Y(EX3_I0), VERT)
    point(t, X(EX3_TAU), Y(EX3_I_TAU), VERT)
    return fin(t)


def ex3_duree():
    t = debut()
    g = graphe_feu(t)
    trait(t, g.P(0, EX3_US), g.P(900, EX3_US), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(900) - 0.05, g.Y(EX3_US) + 0.06, r"feu bien visible tant que $u \geqslant 2{,}0$ V", ancre="south east", coul="cSeuil!80!black", police=PETIT, fond=g)
    pointille(t, g.P(EX3_DUREE, EX3_US), g.P(EX3_DUREE, 0), VERT)
    courbe(t, [g.P(x, decharge(EX3_U0, EX3_TAU, x)) for x in pas_de(900, 90)], "cFeu")
    point(t, *g.P(EX3_DUREE, EX3_US), VERT)
    cote(t, (0, -0.75), (g.X(EX3_DUREE), -0.75), r"$t \approx 247$ s, environ $4$ min", coul=VERT, ancre="north", dy=-0.06, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la mémoire vive d'un ordinateur
# ---------------------------------------------------------------------------
C4 = dict(xb=0.0, yk=2.4, k1=1.1, k2=1.9, xc=3.2, yc=1.35, xf=4.6, ym=0.35, ymot=3.35)


def ex4_enonce():
    t = debut()
    xb, yk, k1, k2, xc, yc, xf, ym, ymot = (C4[k] for k in ("xb", "yk", "k1", "k2", "xc", "yc", "xf", "ym", "ymot"))
    t.append(rf"\draw[{NAVY}, line width=1.6pt] ({f2(xb)},0) -- ({f2(xb)},3.7);")
    etiq(t, xb, 3.78, "ligne de bit", ancre="south", coul=NAVY, police=TXT)
    noeud(t, xb, yk)
    fil(t, (xb, yk), (k1, yk))
    interrupteur_h(t, k1, k2, yk)
    fil(t, (k2, yk), (xf, yk), (xf, yc + 0.42))
    fil(t, (xc, yk), (xc, yc + 0.1))
    noeud(t, xc, yk)
    condensateur_v(t, xc, yc, "cMemoire")
    resistance_v(t, xf, yc, GRIS, pointilles=True)
    fil(t, (xc, yc - 0.1), (xc, ym), (xf, ym), (xf, yc - 0.42))
    noeud(t, xc, ym)
    masse(t, xc, ym - 0.12)
    trait(t, (xc, ym), (xc, ym - 0.12), "otInk", 0.9)
    t.append(rf"\draw[{NAVY}, line width=1.6pt] (0.6,{f2(ymot)}) -- (2.6,{f2(ymot)});")
    etiq(t, 2.68, ymot, "ligne de mot", ancre="west", coul=NAVY, police=TXT)
    trait(t, ((k1 + k2) / 2, yk + 0.22), ((k1 + k2) / 2, ymot), NAVY, 0.7, ", dash pattern=on 2pt off 1.5pt")
    etiq(t, (k1 + k2) / 2, yk - 0.12, "transistor", ancre="north", coul="otInk", police=PETIT)
    etiq(t, xc - 0.42, yc, "$C$", ancre="east", coul="cMemoire", police=LEG)
    etiq(t, xf + 0.28, yc + 0.2, r"$R_f$ :", ancre="west", coul=GRIS, police=TXT)
    etiq(t, xf + 0.28, yc - 0.2, "fuites", ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_electrons():
    t = debut()
    chaine(t, [r"$C = 20$ fF chargé sous $E = 1{,}2$ V",
               r"$q = 2{,}4 \times 10^{-14}$ C",
               r"$N = 1{,}5 \times 10^{5}$ électrons"],
           [r"$q = C\,E$",
            r"$\div\, e$, avec $e = 1{,}60 \times 10^{-19}$ C"], "cMemoire", w=6.2)
    return fin(t)


def ex4_ecriture():
    t = debut()
    g = Graphe(t, F(6, 10), F(14, 10), 7.0, 3.6, F(1, 20), F(1, 10), F(1, 10), F(2, 10), r"$t$ (ns)", r"$u$ (V)", xd=1, yd=1)
    tau = EX4_TAU_E
    pointille(t, g.P(0, EX4_E), g.P(F(6, 10), EX4_E), GRIS)
    etiq(t, g.X(F(6, 10)) - 0.05, g.Y(EX4_E) + 0.06, r"$E = 1{,}2$ V", ancre="south east", coul=GRIS, police=PETIT, fond=g)
    u_tau = charge(EX4_E, tau, tau)
    pointille(t, g.P(tau, u_tau), g.P(tau, 0), VERT)
    etiq(t, g.X(tau) + 0.1, g.Y(F(3, 10)), r"$\tau = 0{,}10$ ns", ancre="west", coul=VERT, police=PETIT, fond=g)
    u5 = charge(EX4_E, tau, 5 * tau)
    pointille(t, g.P(5 * tau, u5), g.P(5 * tau, 0), VERT)
    etiq(t, g.X(5 * tau) - 0.1, g.Y(F(6, 10)), r"$5\tau = 0{,}50$ ns", ancre="east", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(x, charge(EX4_E, tau, x)) for x in pas_de(F(6, 10), 60)], "cMemoire")
    point(t, *g.P(tau, u_tau), VERT)
    point(t, *g.P(5 * tau, u5), VERT)
    return fin(t)


def ex4_rafraichissement():
    t = debut()
    g = Graphe(t, 160, F(14, 10), 7.2, 3.6, 8, F(1, 10), 32, F(2, 10), r"$t$ (ms)", r"$u$ (V)", yd=1)
    trait(t, g.P(0, EX4_US), g.P(160, EX4_US), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(160) - 0.05, g.Y(EX4_US) - 0.06, r"seuil de lecture : $0{,}60$ V", ancre="north east", coul="cSeuil!80!black", police=PETIT, fond=g)
    courbe(t, [g.P(EX4_RAFR + x, decharge(EX4_U_RAFR, EX4_TAU_F, x)) for x in pas_de(EX4_TLIM - EX4_RAFR, 10)], "cMemoire!45", 0.9)
    pointille(t, g.P(EX4_TLIM, EX4_US), g.P(EX4_TLIM, 0), "cMemoire!60")
    etiq(t, g.X(EX4_TLIM) + 0.08, g.Y(F(15, 100)), r"sans rafraîchissement : $83$ ms", ancre="west", coul="cMemoire!70", police=PETIT, fond=g)
    for k in range(2):
        t0 = EX4_RAFR * k
        courbe(t, [g.P(t0 + x, decharge(EX4_E, EX4_TAU_F, x)) for x in pas_de(EX4_RAFR, 32)], "cMemoire")
        trait(t, g.P(t0 + EX4_RAFR, EX4_U_RAFR), g.P(t0 + EX4_RAFR, EX4_E), "cMemoire", 1.3)
        etiq(t, g.X(t0 + EX4_RAFR), g.Y(EX4_E) + 0.1, "rafraîchissement", ancre="south", coul="cMemoire", police=PETIT, fond=g)
    point(t, *g.P(EX4_RAFR, EX4_U_RAFR), VERT)
    etiq(t, g.X(EX4_RAFR) + 0.12, g.Y(EX4_U_RAFR) + 0.04, r"$0{,}70$ V", ancre="south west", coul=VERT, police=PETIT, fond=g)
    point(t, *g.P(EX4_TLIM, EX4_US), "cMemoire!60")
    return fin(t)


def ex4_chaleur():
    t = debut()
    g = Graphe(t, 120, F(14, 10), 7.2, 3.6, 8, F(1, 10), 16, F(2, 10), r"$t$ (ms)", r"$u$ (V)", yd=1)
    trait(t, g.P(0, EX4_US), g.P(120, EX4_US), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(120) - 0.05, g.Y(EX4_US) + 0.06, r"seuil : $0{,}60$ V", ancre="south east", coul="cSeuil!80!black", police=PETIT, fond=g)
    pointille(t, g.P(EX4_TLIM, EX4_US), g.P(EX4_TLIM, 0), "cMemoire")
    pointille(t, g.P(EX4_TLIM_CHAUD, EX4_US), g.P(EX4_TLIM_CHAUD, 0), "cChaud")
    etiq(t, g.X(24), g.Y(F(106, 100)), r"à $85$ °C : $\tau_f = 120$ ms", ancre="south west", coul="cMemoire", police=PETIT, fond=g)
    etiq(t, 0.15, g.Y(F(46, 100)), r"à $95$ °C :", ancre="north west", coul="cChaud", police=PETIT, fond=g)
    etiq(t, 0.15, g.Y(F(46, 100)) - 0.34, r"$\tau_f = 60$ ms", ancre="north west", coul="cChaud", police=PETIT, fond=g)
    etiq(t, g.X(EX4_TLIM_CHAUD) + 0.08, g.Y(F(15, 100)), r"$42$ ms", ancre="west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX4_TLIM) + 0.08, g.Y(F(15, 100)), r"$83$ ms", ancre="west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(x, decharge(EX4_E, EX4_TAU_F, x)) for x in pas_de(120, 60)], "cMemoire")
    courbe(t, [g.P(x, decharge(EX4_E, EX4_TAU_CHAUD, x)) for x in pas_de(120, 60)], "cChaud")
    point(t, *g.P(EX4_TLIM, EX4_US), VERT)
    point(t, *g.P(EX4_TLIM_CHAUD, EX4_US), VERT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Circuit RC et condensateur};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La sonde d’humidité d’une jardinière", r"L’essuie-glace intermittent", r"Le feu arrière qui reste allumé",
              r"Type bac : la mémoire vive d’un ordinateur"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.9, 3.45, 1.6, 0.85
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    courbe(t, [(x0 + d / 5 * lx, y0 + (1 - math.exp(-d)) * ly) for d in pas_de(5, 40)], "cEssuie", 1.2)
    return fin(t)


FIGURES = {
    "sonde-capacitive-dans-une-jardiniere": ex1_enonce(),
    "la-sonde-vue-comme-un-condensateur": ex1_condensateur(),
    "charge-de-la-sonde-a-intensite-constante": ex1_rampes(),
    "capacite-de-la-sonde-aujourd-hui": ex1_jauge(),
    "permittivite-de-la-terre-et-de-l-eau": ex1_permittivites(),
    "montage-de-l-essuie-glace-intermittent": ex2_enonce(),
    "loi-des-mailles-du-circuit-rc": ex2_mailles(),
    "charge-du-condensateur-et-tangente": ex2_charge(),
    "duree-de-la-pause-entre-deux-balayages": ex2_pause(),
    "pause-selon-la-resistance": ex2_reglage(),
    "decharge-du-condensateur-du-feu-arriere": ex3_enonce(),
    "circuit-de-decharge-du-feu-arriere": ex3_circuit(),
    "temps-caracteristique-par-la-tangente": ex3_tangente(),
    "intensite-pendant-la-decharge": ex3_intensite(),
    "duree-d-eclairage-a-l-arret": ex3_duree(),
    "cellule-de-memoire-vive": ex4_enonce(),
    "charge-et-electrons-d-un-bit": ex4_electrons(),
    "ecriture-d-un-bit-en-moins-d-une-nanoseconde": ex4_ecriture(),
    "fuite-et-rafraichissement-toutes-les-64-ms": ex4_rafraichissement(),
    "fuite-plus-rapide-a-95-degres": ex4_chaleur(),
    "carte-exercices-circuit-rc": carte(),
}
