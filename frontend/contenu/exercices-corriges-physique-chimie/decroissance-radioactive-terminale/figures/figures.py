# -*- coding: utf-8 -*-
"""Figures de la page « Décroissance radioactive : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/decroissance-radioactive-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : courbes de décroissance
recalculées point par point, demi-vies, barres à la même échelle, cases du
diagramme (N, Z), schéma de désintégration, frise et grille de 333 cases.

La page a 4 exercices : ex1_* (le détecteur de fumée à l'américium), ex2_* (la
radioactivité d'une banane), ex3_* (l'âge d'Ötzi, l'homme des glaces) et ex4_*
(type bac : des sangliers encore radioactifs).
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
\usetikzlibrary{decorations.pathmorphing}
\definecolor{cAmericium}{HTML}{D35400}
\definecolor{cNeptunium}{HTML}{7D3C98}
\definecolor{cAlpha}{HTML}{C0392B}
\definecolor{cIonPlus}{HTML}{B03A2E}
\definecolor{cIonMoins}{HTML}{2471A3}
\definecolor{cPlaque}{HTML}{5D6D7E}
\definecolor{cBanane}{HTML}{F4D03F}
\definecolor{cBananeBord}{HTML}{B7950B}
\definecolor{cBananeBout}{HTML}{6E4B1F}
\definecolor{cPotassium}{HTML}{8E44AD}
\definecolor{cPotassiumStable}{HTML}{A9CCE3}
\definecolor{cCalcium}{HTML}{117A8B}
\definecolor{cCarbone}{HTML}{1F618D}
\definecolor{cOtzi}{HTML}{A0522D}
\definecolor{cCesium}{HTML}{A93226}
\definecolor{cBaryum}{HTML}{1F78B4}
\definecolor{cGamma}{HTML}{D4A017}
\definecolor{cLimite}{HTML}{E67E22}
\definecolor{cSol}{HTML}{C8A27A}
\definecolor{cLitiere}{HTML}{7B5A3A}
\definecolor{cTruffe}{HTML}{4E342E}
\definecolor{cHerbe}{HTML}{2E8B57}
"""

LN2 = math.log(2)


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
NA = F(602, 100) * 10 ** 23                    # constante d'Avogadro (mol⁻¹)
AN = F(3156, 1000) * 10 ** 7                   # 1 an = 3,156 × 10⁷ s
EX1_PERE = (241, 95, "Am")                     # américium 241, émetteur α
EX1_ALPHA = (4, 2, "He")
EX1_FILS = (237, 93, "Np")
EX1_ELEMENTS = {92: "U", 93: "Np", 94: "Pu"}   # données de l'énoncé
EX1_A0 = 37                                    # activité de la source neuve (kBq)
EX1_T12 = 432                                  # demi-vie (ans)
EX1_DUREE = 10                                 # remplacer le détecteur au bout de 10 ans
EX1_M = 241                                    # masse molaire (g/mol)
EX2_BANANE = 120                               # masse de la banane (g)
EX2_K = F(42, 100)                             # masse de potassium de la banane (g)
EX2_ISOTOPES = {39: F(933, 10), 41: F(67, 10), 40: F(117, 10000)}   # pourcentages en nombre de noyaux
EX2_BETA = 89                                  # désintégrations β⁻ (%)
EX2_PERE = (40, 19, "K")
EX2_FILS = (40, 20, "Ca")
EX2_ELECTRON = (0, -1, "e")
EX2_ELEMENTS = {18: "Ar", 20: "Ca"}
EX2_T12 = F(125, 100) * 10 ** 9                # demi-vie (ans)
EX2_M = F(391, 10)                             # masse molaire du potassium (g/mol)
EX2_JOURS = 10                                 # la banane mûrit pendant 10 jours
EX2_CORPS = 70                                 # adulte de 70 kg
EX2_K_CORPS = 140                              # potassium du corps (g)
EX3_T12 = 5700                                 # demi-vie du carbone 14 (ans)
EX3_R0 = F(120, 100) * F(1, 10 ** 12)          # rapport ¹⁴C / C d'un être vivant
EX3_R = F(632, 100) * F(1, 10 ** 13)           # rapport retenu pour Ötzi
EX3_M = 12                                     # masse molaire du carbone (g/mol), 12,0
EX3_MASSE = 1                                  # 1,00 g de carbone
EX3_ECHANTILLON = 10                           # échantillon de 10 mg
EX3_DECOUVERTE = 1991
EX3_ALTITUDE = 3210
EX3_PERE = (14, 6, "C")
EX4_PERE = (137, 55, "Cs")
EX4_FILS = (137, 56, "Ba")
EX4_ELEMENTS = {54: "Xe", 56: "Ba"}
EX4_T12 = F(301, 10)                           # demi-vie du césium 137 (ans)
EX4_ACCIDENT = 1986
EX4_ANNEE = 2026
EX4_LIMITE = 600                               # limite de vente (Bq/kg)
EX4_MESURE = 2400                              # sanglier analysé en 2026 (Bq/kg)
EX4_M = 137                                    # masse molaire du césium 137 (g/mol)


# Grandeurs calculées, comme dans la page
EX1_LAMBDA_AN = LN2 / EX1_T12                                  # 1,60 × 10⁻³ an⁻¹
EX1_LAMBDA_S = LN2 / (EX1_T12 * float(AN))                     # 5,08 × 10⁻¹¹ s⁻¹
EX1_FACTEUR = math.exp(-EX1_LAMBDA_AN * EX1_DUREE)             # 0,984
EX1_A10 = EX1_A0 * EX1_FACTEUR                                 # 36,4 kBq
EX1_N = EX1_A0 * 1000 / EX1_LAMBDA_S                           # 7,3 × 10¹⁴
EX2_N_POTASSIUM = float(EX2_K / EX2_M * NA)                    # 6,47 × 10²¹
EX2_N = EX2_N_POTASSIUM * float(EX2_ISOTOPES[40]) / 100        # 7,57 × 10¹⁷
EX2_LAMBDA = LN2 / float(EX2_T12 * AN)                         # 1,76 × 10⁻¹⁷ s⁻¹
EX2_A = EX2_LAMBDA * EX2_N                                     # 13,3 Bq
EX2_RAPPORT = EX2_K_CORPS / float(EX2_K)                       # 333
EX2_A_CORPS = EX2_A * EX2_RAPPORT                              # 4,4 × 10³ Bq
EX2_CASES = (37, 9)                                            # 37 × 9 = 333 cases, une par banane
EX3_N_CARBONE = float(F(EX3_MASSE, EX3_M) * NA)                # 5,02 × 10²²
EX3_N = float(EX3_R0) * EX3_N_CARBONE                          # 6,02 × 10¹⁰
EX3_LAMBDA = LN2 / (EX3_T12 * float(AN))                       # 3,85 × 10⁻¹² s⁻¹
EX3_A = EX3_LAMBDA * EX3_N                                     # 0,232 Bq
EX3_HEURE = 835                                                # 0,232 × 3 600 ≈ 835 désintégrations par heure
EX3_HEURE_ECH = F(EX3_HEURE, 1000 // EX3_ECHANTILLON)          # 8,35 pour 10 mg
EX3_RAPPORT = EX3_R / EX3_R0                                   # 0,527
EX3_AGE = EX3_T12 / LN2 * math.log(1 / float(EX3_RAPPORT))     # 5 273 ans
EX3_AGE_ARRONDI = 5270                                         # 5,27 × 10³ ans
EX3_MORT = EX3_DECOUVERTE - EX3_AGE_ARRONDI                    # −3 279 : vers 3 300 av. J.-C.
EX4_LAMBDA_AN = LN2 / float(EX4_T12)                           # 2,30 × 10⁻² an⁻¹
EX4_RESTE = math.exp(-EX4_LAMBDA_AN * (EX4_ANNEE - EX4_ACCIDENT))   # 0,398
EX4_DEMI_VIES = round(math.log2(EX4_MESURE / EX4_LIMITE))      # 2
EX4_DUREE = EX4_DEMI_VIES * EX4_T12                            # 60,2 ans
EX4_LAMBDA_S = LN2 / float(EX4_T12 * AN)                       # 7,30 × 10⁻¹⁰ s⁻¹
EX4_N = EX4_MESURE / EX4_LAMBDA_S                              # 3,29 × 10¹²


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


def nuc(noyau, etoile=False):
    """Notation ᴬ_Z X d'un noyau (A, Z, symbole)."""
    a, z, s = noyau
    return f"{{}}^{{{a}}}_{{{z}}}\\mathrm{{{s}}}" + ("^{\\ast}" if etoile else "")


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


def cercle(t, c, r, coul, epais=0.9):
    t.append(rf"\draw[{coul}, line width={epais}pt, fill={coul}!12] ({f2(c[0])},{f2(c[1])}) circle ({f2(r)});")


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


def decroissance(y0, t12, t):
    """Loi de décroissance : y0 × 2^(−t / t½), soit y0 × e^(−λt)."""
    return float(y0) * 2 ** (-float(t) / float(t12))


def pas_de(tmax, n):
    return [float(tmax) * i / n for i in range(n + 1)]


# ---------------------------------------------------------------------------
# Exercice 1 : le détecteur de fumée à l'américium
# ---------------------------------------------------------------------------
# chambre d'ionisation : plaque du haut reliée à la borne + de la pile, plaque du bas à la borne −
PLAQUE_HAUT, PLAQUE_BAS = 2.55, 0.65           # faces intérieures des plaques
X_PLAQUES = (0.3, 4.9)
SOURCE = ((0.75, PLAQUE_BAS), (1.35, PLAQUE_BAS + 0.15))
RAYONS_ALPHA = ((1.25, 1.75), (1.75, 1.85), (2.25, 1.7))
IONS = (("+", 3.0, 1.95), ("-", 3.5, 1.15), ("+", 4.0, 2.0), ("-", 4.5, 1.2))
X_FIL = 5.55


def ex1_enonce():
    t = debut()
    x1, x2 = X_PLAQUES
    rect(t, (x1, PLAQUE_HAUT), (x2, PLAQUE_HAUT + 0.15), "cPlaque!45", "cPlaque")
    rect(t, (x1, PLAQUE_BAS - 0.15), (x2, PLAQUE_BAS), "cPlaque!45", "cPlaque")
    etiq(t, x1 - 0.08, PLAQUE_HAUT + 0.075, "$+$", ancre="east", coul="cIonPlus", police=LEG)
    etiq(t, x1 - 0.08, PLAQUE_BAS - 0.075, "$-$", ancre="east", coul="cIonMoins", police=LEG)
    # source d'américium posée sur la plaque du bas, particules α
    rect(t, SOURCE[0], SOURCE[1], "cAmericium!70", "cAmericium")
    xs, ys = (SOURCE[0][0] + SOURCE[1][0]) / 2, SOURCE[1][1] + 0.04
    for b in RAYONS_ALPHA:
        fleche(t, (xs, ys), b, "cAlpha", 0.9)
    etiq(t, 0.45, 2.25, r"particules $\alpha$", ancre="west", coul="cAlpha", police=PETIT)
    etiq(t, xs, PLAQUE_BAS - 0.2, "source d’américium 241", ancre="north", coul="cAmericium", police=PETIT)
    # ions : les positifs vont vers la plaque −, les négatifs vers la plaque +
    for signe, x, y in IONS:
        coul = "cIonPlus" if signe == "+" else "cIonMoins"
        t.append(rf"\draw[{coul}, line width=0.7pt, fill={coul}!15] ({f2(x)},{f2(y)}) circle (0.12);")
        etiq(t, x, y, f"${'+' if signe == '+' else '-'}$", coul=coul, police=PETIT)
        sens = -1 if signe == "+" else 1
        fleche(t, (x, y + sens * 0.15), (x, y + sens * 0.5), coul, 0.8)
    etiq(t, 3.75, PLAQUE_HAUT + 0.25, "air ionisé entre les plaques", ancre="south", coul="otInk!85", police=PETIT)
    # circuit : pile et ampèremètre
    trait(t, (x2, PLAQUE_HAUT + 0.075), (X_FIL, PLAQUE_HAUT + 0.075), "otInk", 0.9)
    trait(t, (X_FIL, PLAQUE_HAUT + 0.075), (X_FIL, 2.1), "otInk", 0.9)
    trait(t, (X_FIL - 0.28, 2.1), (X_FIL + 0.28, 2.1), "otInk", 0.9)                 # borne + : trait long et fin
    trait(t, (X_FIL - 0.14, 1.96), (X_FIL + 0.14, 1.96), "otInk", 2.2)               # borne − : trait court et épais
    trait(t, (X_FIL, 1.96), (X_FIL, 1.36), "otInk", 0.9)
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white] ({f2(X_FIL)},1.1) circle (0.26);")
    etiq(t, X_FIL, 1.1, r"$\mathrm{A}$", police=TXT)
    trait(t, (X_FIL, 0.84), (X_FIL, PLAQUE_BAS - 0.075), "otInk", 0.9)
    trait(t, (X_FIL, PLAQUE_BAS - 0.075), (x2, PLAQUE_BAS - 0.075), "otInk", 0.9)
    etiq(t, X_FIL + 0.38, 2.03, "pile", ancre="west", coul="otInk!85", police=PETIT)
    etiq(t, X_FIL + 0.38, 1.1, "ampèremètre", ancre="west", coul="otInk!85", police=PETIT)
    etiq(t, X_FIL + 1.75, -0.35, "schéma sans échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def noyau_cercle(t, c, r, noyau, coul, nom, police=ATOME):
    cercle(t, c, r, coul)
    etiq(t, c[0], c[1], f"${nuc(noyau)}$", coul=coul, police=police)
    etiq(t, c[0], c[1] - 0.83, nom, ancre="north", coul=coul, police=PETIT)


def ex1_equation():
    t = debut()
    noyau_cercle(t, (0.85, 1.6), 0.75, EX1_PERE, "cAmericium", "américium 241")
    fleche(t, (1.75, 1.6), (2.75, 1.6), "otInk", 1.1)
    noyau_cercle(t, (3.6, 1.6), 0.72, EX1_FILS, "cNeptunium", "neptunium 237")
    etiq(t, 4.87, 1.6, "$+$", police=LEG)
    noyau_cercle(t, (5.95, 1.6), 0.5, EX1_ALPHA, "cAlpha", r"particule $\alpha$", police=TXT)
    (a, z, _), (a1, z1, _), (a2, z2, _) = EX1_PERE, EX1_FILS, EX1_ALPHA
    etiq(t, 0.1, -0.05, f"nombre de nucléons : ${a} = {a1} + {a2}$", ancre="north west", coul=VERT, police=TXT)
    etiq(t, 0.1, -0.55, f"nombre de charge : ${z} = {z1} + {z2}$", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


def ex1_graphe(t):
    return Graphe(t, 2000, 40, 7.0, 3.6, 100, 5, 500, 10, "$t$ (ans)", r"$A$ (kBq)")


def ex1_activite():
    t = debut()
    g = ex1_graphe(t)
    courbe(t, [g.P(d, decroissance(EX1_A0, EX1_T12, d)) for d in pas_de(2000, 100)], "cAmericium")
    for n, texte, lab in ((1, r"$t_{1/2}$", r"$18{,}5$ kBq"), (2, r"$2\,t_{1/2}$", r"$9{,}25$ kBq")):
        d, a = n * EX1_T12, F(EX1_A0, 2 ** n)
        pointille(t, g.P(0, a), g.P(d, a), VERT)
        pointille(t, g.P(d, a), g.P(d, 0), VERT)
        point(t, g.X(d), g.Y(a), VERT)
        etiq(t, g.X(d) + 0.1, g.Y(a) + 0.1, lab, ancre="south west", coul=VERT, police=PETIT, fond=g)
        etiq(t, g.X(d) + 0.08, 0.05, texte, ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, 0, -0.95, r"$t_{1/2} = 432$ ans : $\lambda = \ln 2 / 432 \approx 1{,}60 \times 10^{-3}$ an$^{-1}$", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0, -1.4, r"en secondes : $\lambda \approx 5{,}08 \times 10^{-11}$ s$^{-1}$", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def axe_barres(t, vmax, pas, k, nom):
    t.append(rf"\draw[otMuted, line width=0.7pt] (0,0) -- ({f2(vmax * k)},0);")
    for v in range(0, vmax + 1, pas):
        trait(t, (v * k, -0.08), (v * k, 0.08), "otInk!70", 0.6)
        etiq(t, v * k, -0.14, f"${dec(v, 0)}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, vmax * k, -0.52, nom, ancre="north east", coul=GRIS, police=PETIT)


def ex1_barres():
    t = debut()
    k = 0.15                                   # 0,15 cm par kBq : 37 kBq → 5,55 cm
    rangs = ((EX1_A0, "source neuve : $37$ kBq", "cAmericium"),
             (EX1_A10, r"au bout de $10$ ans : $\approx 36$ kBq", "cNeptunium"))
    for i, (a, texte, coul) in enumerate(rangs):
        y = 1.75 - 1.05 * i
        rect(t, (0, y), (a * k, y + 0.42), f"{coul}!30", coul)
        etiq(t, 0, y + 0.47, texte, ancre="south west", coul=coul, police=PETIT)
    axe_barres(t, 40, 10, k, "activité (kBq)")
    etiq(t, 0, -1.0, r"$\mathrm{e}^{-\lambda t} \approx 0{,}984$ : baisse de $1{,}6$ \% seulement", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def ex1_masse():
    t = debut()
    chaine(t, [r"$A_0 = 37$ kBq $= 3{,}7 \times 10^{4}$ Bq",
               r"$N \approx 7{,}3 \times 10^{14}$ noyaux",
               r"$n \approx 1{,}2 \times 10^{-9}$ mol",
               r"$m \approx 2{,}9 \times 10^{-7}$ g $= 0{,}29$ µg"],
           [r"$\div\, \lambda$, avec $\lambda \approx 5{,}08 \times 10^{-11}$ s$^{-1}$",
            r"$\div\, N_A$",
            r"$\times\, M$, avec $M = 241$ g/mol"], "cAmericium")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la radioactivité d'une banane
# ---------------------------------------------------------------------------
BARRE_K = 6.0                                  # barre des noyaux de potassium : 6,0 cm pour 100 %


def banane(t, x0, y0, l):
    """Banane couchée, en arc, de longueur l, extrémité gauche en (x0, y0)."""
    a, b = (x0, y0), (x0 + l, y0)
    t.append(rf"\draw[cBananeBord, line width=0.9pt, fill=cBanane, line join=round] ({f2(a[0])},{f2(a[1])}) "
             rf".. controls ({f2(x0 + 0.2 * l)},{f2(y0 - 0.85 * l / 3)}) and ({f2(x0 + 0.8 * l)},{f2(y0 - 0.85 * l / 3)}) .. ({f2(b[0])},{f2(b[1])}) "
             rf".. controls ({f2(x0 + 0.75 * l)},{f2(y0 - 0.32 * l / 3)}) and ({f2(x0 + 0.25 * l)},{f2(y0 - 0.32 * l / 3)}) .. cycle;")
    t.append(rf"\fill[cBananeBout] ({f2(a[0])},{f2(a[1])}) circle (0.07);")
    t.append(rf"\draw[cBananeBout, line width=2.2pt, line cap=round] ({f2(b[0] - 0.02)},{f2(b[1] - 0.02)}) -- ({f2(b[0] + 0.14)},{f2(b[1] + 0.12)});")


def ex2_enonce():
    t = debut()
    banane(t, 0.2, 3.55, 2.6)
    etiq(t, 3.2, 3.35, f"banane : ${EX2_BANANE}$ g", ancre="west", coul="cBananeBord", police=TXT)
    etiq(t, 3.2, 2.9, r"potassium : $0{,}42$ g", ancre="west", coul="cPotassium", police=TXT)
    etiq(t, 0, 2.15, "noyaux de potassium de la banane", ancre="south west", coul="otInk!85", police=PETIT)
    l39 = BARRE_K * float(EX2_ISOTOPES[39]) / 100
    rect(t, (0, 1.4), (l39, 2.0), "cPotassiumStable!70", "cPotassiumStable!40!black")
    rect(t, (l39, 1.4), (BARRE_K, 2.0), "cPotassiumStable!25", "cPotassiumStable!40!black")
    etiq(t, l39 / 2, 1.7, r"potassium 39 : $93{,}3$ \%, stable", coul="otInk", police=PETIT)
    trait(t, ((l39 + BARRE_K) / 2, 1.4), ((l39 + BARRE_K) / 2, 0.95), GRIS, 0.5)
    etiq(t, (l39 + BARRE_K) / 2 + 0.05, 0.92, r"potassium 41 : $6{,}7$ \%, stable", ancre="north east", coul="otInk!85", police=PETIT)
    fleche(t, (BARRE_K + 0.55, 0.55), (BARRE_K + 0.06, 1.33), "cPotassium", 0.8)
    etiq(t, BARRE_K + 0.55, 0.5, r"potassium 40 : $0{,}0117$ \%, radioactif,", ancre="north east", coul="cPotassium", police=PETIT)
    etiq(t, BARRE_K + 0.55, 0.12, "trop peu pour être visible à cette échelle", ancre="north east", coul="cPotassium", police=PETIT)
    return fin(t)


# diagramme (N, Z) : une case de 0,9 cm par noyau
CASE = 1.05
N_DIAG, Z_DIAG = (19, 20, 21, 22), (18, 19, 20)
NOYAUX_DIAG = ((22, 18, "Ar", False), (20, 19, "K", False), (21, 19, "K", True), (22, 19, "K", False), (20, 20, "Ca", False))


def case(n, z):
    """Centre de la case du noyau (N, Z)."""
    return ((n - N_DIAG[0]) * CASE + CASE / 2, (z - Z_DIAG[0]) * CASE + CASE / 2)


def ex2_diagramme():
    t = debut()
    lx, ly = len(N_DIAG) * CASE, len(Z_DIAG) * CASE
    for i in range(len(N_DIAG) + 1):
        trait(t, (i * CASE, 0), (i * CASE, ly), "otRule", 0.5)
    for j in range(len(Z_DIAG) + 1):
        trait(t, (0, j * CASE), (lx, j * CASE), "otRule", 0.5)
    # diagonale A = 40 : bande grise sous les cases (N + Z = 40)
    u = (-1 / math.sqrt(2), 1 / math.sqrt(2))
    nrm = (1 / math.sqrt(2), 1 / math.sqrt(2))
    a0, a1 = case(22, 18), case(20, 20)
    p0 = (a0[0] - 0.75 * u[0], a0[1] - 0.75 * u[1])
    p1 = (a1[0] + 0.75 * u[0], a1[1] + 0.75 * u[1])
    coins = [(p0[0] + 0.34 * nrm[0], p0[1] + 0.34 * nrm[1]), (p1[0] + 0.34 * nrm[0], p1[1] + 0.34 * nrm[1]),
             (p1[0] - 0.34 * nrm[0], p1[1] - 0.34 * nrm[1]), (p0[0] - 0.34 * nrm[0], p0[1] - 0.34 * nrm[1])]
    t.append(r"\fill[otRule!70] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in coins) + " -- cycle;")
    etiq(t, p0[0] + 0.12, p0[1] - 0.12, "$A = 40$", ancre="north west", coul=GRIS, police=PETIT)
    for n, z, s, radio in NOYAUX_DIAG:
        x, y = case(n, z)
        coul = "cPotassium" if radio else ("cCalcium" if s == "Ca" else (GRIS if s == "Ar" else "cPotassiumStable!40!black"))
        remplir = "fill=cPotassium, fill opacity=0.22" if radio else "fill=none"
        t.append(rf"\draw[{coul}, line width=0.9pt, {remplir}] ({f2(x - CASE / 2 + 0.05)},{f2(y - CASE / 2 + 0.05)}) "
                 rf"rectangle ({f2(x + CASE / 2 - 0.05)},{f2(y + CASE / 2 - 0.05)});")
        etiq(t, x, y, f"${nuc((n + z, z, s))}$", coul=coul, police=TXT)
    # désintégration β⁻ : de (21, 19) à (20, 20)
    p, f_ = case(21, 19), case(20, 20)
    fleche(t, (p[0] - 0.33, p[1] + 0.33), (f_[0] + 0.35, f_[1] - 0.35), "cPotassium", 1.4)
    etiq(t, case(21, 20)[0], case(21, 20)[1], r"$\beta^-$", coul="cPotassium", police=LEG)
    # axes
    for n in N_DIAG:
        etiq(t, case(n, 18)[0], -0.08, f"${n}$", ancre="north", coul=GRIS, police=PETIT)
    for z in Z_DIAG:
        etiq(t, -0.08, case(19, z)[1], f"${z}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, lx, -0.5, "$N$ (neutrons)", ancre="north east", coul=GRIS, police=PETIT)
    etiq(t, -0.55, ly + 0.15, "$Z$ (protons)", ancre="south west", coul=GRIS, police=PETIT)
    etiq(t, lx + 0.35, ly - 0.25, r"$N$ : $21 \to 20$", ancre="west", coul="cPotassium", police=PETIT)
    etiq(t, lx + 0.35, ly - 0.7, r"$Z$ : $19 \to 20$", ancre="west", coul="cPotassium", police=PETIT)
    t.append(rf"\draw[cPotassium, line width=0.9pt, fill=cPotassium!22] ({f2(lx + 0.35)},0.42) rectangle ({f2(lx + 0.6)},0.67);")
    etiq(t, lx + 0.68, 0.545, "radioactif", ancre="west", coul="otInk!85", police=PETIT)
    t.append(rf"\draw[otInk!60, line width=0.9pt, fill=white] ({f2(lx + 0.35)},0.0) rectangle ({f2(lx + 0.6)},0.25);")
    etiq(t, lx + 0.68, 0.125, "stable", ancre="west", coul="otInk!85", police=PETIT)
    return fin(t)


def ex2_noyaux():
    t = debut()
    chaine(t, [r"$m = 0{,}42$ g de potassium",
               r"$n \approx 1{,}07 \times 10^{-2}$ mol",
               r"$6{,}47 \times 10^{21}$ noyaux de potassium",
               r"$N \approx 7{,}57 \times 10^{17}$ noyaux de potassium 40"],
           [r"$\div\, M$, avec $M = 39{,}1$ g/mol",
            r"$\times\, N_A$",
            r"$\times\, 1{,}17 \times 10^{-4}$, car $0{,}0117$ \% $= 1{,}17 \times 10^{-4}$"], "cPotassium", w=6.8)
    return fin(t)


def ex2_activite():
    t = debut()
    g = Graphe(t, 5, 16, 6.5, 3.5, F(1, 4), 1, 1, 2, r"$t$ (milliards d’années)", r"$A$ (Bq)")
    t12 = float(EX2_T12) / 10 ** 9
    courbe(t, [g.P(d, decroissance(EX2_A, t12, d)) for d in pas_de(5, 100)], "cPotassium")
    point(t, 0, g.Y(EX2_A), "cPotassium")
    etiq(t, 0.16, g.Y(EX2_A) + 0.04, r"aujourd’hui : $A \approx 13$ Bq", ancre="west", coul="cPotassium", police=PETIT, fond=g)
    m = EX2_A / 2
    pointille(t, g.P(0, m), g.P(t12, m), VERT)
    pointille(t, g.P(t12, m), g.P(t12, 0), VERT)
    point(t, g.X(t12), g.Y(m), VERT)
    etiq(t, g.X(t12) + 0.1, g.Y(m) + 0.08, r"$A$ divisée par $2$", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(t12) + 0.08, 0.4, r"$t_{1/2} = 1{,}25$", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(t12) + 0.08, 0.05, "milliard d’années", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, 0, -0.95, r"en $10$ jours : $\lambda t \approx 1{,}5 \times 10^{-11}$, baisse invisible", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


CASE_B, ECART_B = 0.16, 0.03                   # grille des bananes : case de 0,16 cm, écart de 0,03 cm


def ex2_corps():
    t = debut()
    nx, ny = EX2_CASES
    pas = CASE_B + ECART_B
    for j in range(ny):
        for i in range(nx):
            x, y = i * pas, (ny - 1 - j) * pas
            coul = "cPotassium" if (i, j) == (0, 0) else "cBananeBord"
            t.append(rf"\fill[{coul}{'' if (i, j) == (0, 0) else '!75'}] ({f2(x)},{f2(y)}) rectangle ({f2(x + CASE_B)},{f2(y + CASE_B)});")
    h = ny * pas
    etiq(t, 0, h + 0.12, r"une case : une banane, $A \approx 13$ Bq", ancre="south west", coul="cPotassium", police=PETIT)
    cote(t, (0, -0.2), (nx * pas - ECART_B, -0.2), f"${nx}$ cases", coul=GRIS, ancre="north", dy=-0.06, police=PETIT)
    cote(t, (nx * pas + 0.15, 0), (nx * pas + 0.15, h - ECART_B), f"${ny}$", coul=GRIS, ancre="west", dx=0.06, dy=0, police=PETIT)
    etiq(t, 0, -0.8, r"$37 \times 9 = 333$ bananes $\approx \dfrac{140}{0{,}42}$", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0, -1.45, r"corps d’un adulte : $A \approx 4{,}4 \times 10^{3}$ Bq", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'âge d'Ötzi, l'homme des glaces
# ---------------------------------------------------------------------------
def ex3_graphe(t):
    return Graphe(t, 20000, 1, 7.0, 3.5, 500, F(1, 20), 5000, F(1, 5), "$t$ (ans)", r"$N / N_0$", yd=1)


def ex3_courbe(t, g):
    courbe(t, [g.P(d, decroissance(1, EX3_T12, d)) for d in pas_de(20000, 160)], "cCarbone")


def ex3_enonce():
    t = debut()
    g = ex3_graphe(t)
    ex3_courbe(t, g)
    etiq(t, g.X(9000), g.Y(0.55), "carbone 14", ancre="south west", coul="cCarbone", police=PETIT, fond=g)
    return fin(t)


def ex3_noyaux():
    t = debut()
    chaine(t, [r"$1{,}00$ g de carbone",
               r"$5{,}02 \times 10^{22}$ noyaux de carbone",
               r"$N \approx 6{,}02 \times 10^{10}$ noyaux de carbone 14"],
           [r"$\div\, 12{,}0$ g/mol, puis $\times\, N_A$",
            r"$\times\, 1{,}20 \times 10^{-12}$"], "cCarbone", w=6.6)
    return fin(t)


def ex3_heure():
    t = debut()
    k = 0.007                                  # 0,007 cm par désintégration : 835 → 5,85 cm
    rangs = ((EX3_HEURE, r"$1{,}00$ g de carbone : $835$ par heure", "cCarbone"),
             (EX3_HEURE_ECH, r"échantillon de $10$ mg : environ $8$ par heure", "cOtzi"))
    for i, (v, texte, coul) in enumerate(rangs):
        y = 1.75 - 1.05 * i
        rect(t, (0, y), (float(v) * k, y + 0.42), f"{coul}!30", coul)
        etiq(t, 0, y + 0.47, texte, ancre="south west", coul=coul, police=PETIT)
    axe_barres(t, 800, 200, k, "désintégrations en une heure")
    etiq(t, 0, -1.0, r"noyaux de carbone 14 à compter dans $10$ mg : $6{,}02 \times 10^{8}$", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def ex3_lecture():
    t = debut()
    g = ex3_graphe(t)
    ex3_courbe(t, g)
    r = float(EX3_RAPPORT)
    pointille(t, g.P(0, r), g.P(EX3_AGE, r), VERT)
    pointille(t, g.P(EX3_AGE, r), g.P(EX3_AGE, 0), VERT)
    point(t, g.X(EX3_AGE), g.Y(r), VERT)
    point(t, g.X(EX3_T12), g.Y(0.5), GRIS, 0.06)
    etiq(t, 0.1, g.Y(r) - 0.06, r"$0{,}527$", ancre="north west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX3_AGE) - 0.06, 0.05, r"$t \approx 5\,300$ ans", ancre="south east", coul=VERT, police=PETIT, fond=g)
    trait(t, (g.X(EX3_T12) + 0.05, g.Y(0.5) + 0.05), (g.X(EX3_T12) + 0.45, g.Y(0.5) + 0.33), GRIS, 0.5)
    etiq(t, g.X(EX3_T12) + 0.45, g.Y(0.5) + 0.33, r"demi-vie : $N / N_0 = 0{,}5$ à $t_{1/2} = 5\,700$ ans", ancre="south west", coul=GRIS, police=PETIT, fond=g)
    return fin(t)


def frise_x(annee):
    """Frise : 1 cm pour 1 000 ans, origine en −3 500."""
    return (annee + 3500) / 1000


def ex3_frise():
    t = debut()
    t.append(rf"\draw[otMuted, line width=0.8pt, {FLECHE}] (0,0) -- ({f2(frise_x(2350))},0);")
    for a in range(-3000, 2001, 1000):
        trait(t, (frise_x(a), -0.08), (frise_x(a), 0.08), "otInk!70", 0.6)
        etiq(t, frise_x(a), -0.14, f"${dec(a, 0)}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, frise_x(2350), -0.55, "années (négatives : avant J.-C.)", ancre="north east", coul=GRIS, police=PETIT)
    xm, xd = frise_x(EX3_MORT), frise_x(EX3_DECOUVERTE)
    trait(t, (xm, 0), (xm, 1.35), "cOtzi", 0.9)
    point(t, xm, 0, "cOtzi", 0.08)
    etiq(t, xm - 0.05, 1.4, r"mort d’Ötzi : vers $3\,300$ av. J.-C.", ancre="south west", coul="cOtzi", police=PETIT)
    trait(t, (xd, 0), (xd, 0.85), "cCarbone", 0.9)
    point(t, xd, 0, "cCarbone", 0.08)
    etiq(t, xd + 0.05, 0.9, r"découverte : $1991$", ancre="south east", coul="cCarbone", police=PETIT)
    cote(t, (xm, 0.4), (xd, 0.4), r"$\approx 5\,270$ ans", coul=VERT, police=PETIT)
    etiq(t, 0, -1.05, r"$t = \dfrac{5\,700}{\ln 2} \times \ln \dfrac{1}{0{,}527} \approx 5{,}27 \times 10^{3}$ ans", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : des sangliers encore radioactifs (type bac)
# ---------------------------------------------------------------------------
SURFACE, LITIERE = 2.6, 2.3                    # dessus du sol, bas de la litière
LARGEUR_SOL = 7.0
TRUFFES = ((2.1, 1.1), (2.75, 0.95), (4.55, 1.15), (5.3, 1.0))
CESIUM = ((0.4, 2.48), (0.9, 2.4), (1.5, 2.52), (2.0, 2.42), (2.6, 2.5), (3.2, 2.4), (3.8, 2.5), (4.4, 2.42), (5.0, 2.5), (5.6, 2.42),
          (6.2, 2.5), (6.75, 2.42), (0.7, 2.12), (1.8, 2.05), (2.9, 2.15), (4.1, 2.06), (5.2, 2.14), (6.3, 2.1), (1.2, 1.72), (3.5, 1.66),
          (5.0, 1.5), (2.4, 1.42), (3.9, 1.3))
RETOMBEES = (2.9, 3.5, 4.1)
BUISSONS = (0.55, 1.45)


def ex4_enonce():
    t = debut()
    plein(t, (0, 0), (LARGEUR_SOL, LITIERE), "cSol!55")
    plein(t, (0, LITIERE), (LARGEUR_SOL, SURFACE), "cLitiere!70")
    trait(t, (0, SURFACE), (LARGEUR_SOL, SURFACE), "cLitiere", 1.0)
    # retombées de césium
    etiq(t, 3.5, 4.42, "retombées de césium : essais atomiques,", ancre="south", coul="cCesium", police=PETIT)
    etiq(t, 3.5, 4.07, "puis Tchernobyl en 1986", ancre="south", coul="cCesium", police=PETIT)
    for x in RETOMBEES:
        t.append(rf"\draw[cCesium, line width=0.7pt, dash pattern=on 2pt off 2pt, {FLECHE}] ({f2(x)},3.95) -- ({f2(x)},{f2(SURFACE + 0.1)});")
    for x, y in CESIUM:
        point(t, x, y, "cCesium", 0.05)
    # plantes de surface : petits buissons
    for x in BUISSONS:
        t.append(rf"\fill[cHerbe!80] ({f2(x - 0.3)},{f2(SURFACE)}) arc[start angle=180, end angle=0, x radius=0.3, y radius=0.26] -- cycle;")
    etiq(t, 0.05, 3.55, "cerf, chevreuil :", ancre="south west", coul="cHerbe", police=PETIT)
    etiq(t, 0.05, 3.2, "plantes de surface", ancre="south west", coul="cHerbe", police=PETIT)
    # truffes du cerf
    for x, y in TRUFFES:
        t.append(rf"\draw[cTruffe, line width=0.7pt, fill=cTruffe!70] ({f2(x)},{f2(y)}) circle (0.16);")
        point(t, x + 0.04, y + 0.03, "cCesium", 0.045)
    etiq(t, 3.65, 0.6, "truffes du cerf : concentrent le césium", ancre="north", coul="cTruffe", police=PETIT)
    # le sanglier fouille le sol
    etiq(t, LARGEUR_SOL, 3.55, "sanglier : déterre", ancre="south east", coul="cTruffe", police=PETIT)
    etiq(t, LARGEUR_SOL, 3.2, "les truffes", ancre="south east", coul="cTruffe", police=PETIT)
    fleche(t, (5.6, 3.12), (4.62, 1.33), "cTruffe", 1.0)
    # le césium descend lentement
    fleche(t, (6.72, 2.15), (6.72, 1.05), "cCesium", 1.0)
    etiq(t, 6.62, 1.75, "descente", ancre="east", coul="cCesium", police=PETIT)
    etiq(t, 6.62, 1.42, "lente", ancre="east", coul="cCesium", police=PETIT)
    etiq(t, LARGEUR_SOL, -0.08, "schéma sans échelle", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_desintegration():
    t = debut()
    # niveaux d'énergie (sans échelle) : césium à gauche (Z = 55), baryum à droite (Z = 56)
    cs, bae, ba = 3.1, 1.75, 0.35
    trait(t, (0.6, cs), (2.4, cs), "cCesium", 2.0)
    trait(t, (3.6, bae), (5.4, bae), "cBaryum", 2.0)
    trait(t, (3.6, ba), (5.4, ba), "cBaryum", 2.0)
    etiq(t, 1.5, cs + 0.12, f"${nuc(EX4_PERE)}$", ancre="south", coul="cCesium", police=ATOME)
    etiq(t, 5.5, bae, f"${nuc(EX4_FILS, True)}$", ancre="west", coul="cBaryum", police=ATOME)
    etiq(t, 5.5, bae - 0.42, "état excité", ancre="west", coul="cBaryum", police=PETIT)
    etiq(t, 5.5, ba, f"${nuc(EX4_FILS)}$", ancre="west", coul="cBaryum", police=ATOME)
    etiq(t, 5.5, ba - 0.42, "état fondamental", ancre="west", coul="cBaryum", police=PETIT)
    fleche(t, (1.9, cs - 0.08), (3.95, bae + 0.08), "cCesium", 1.3)
    etiq(t, 2.75, 2.25, r"$\beta^-$ : émission", ancre="north east", coul="cCesium", police=PETIT)
    etiq(t, 2.75, 1.87, r"d’un électron ${}^{0}_{-1}\mathrm{e}$", ancre="north east", coul="cCesium", police=PETIT)
    t.append(rf"\draw[cGamma, line width=1.3pt, {FLECHE}, decorate, decoration={{snake, amplitude=0.6mm, segment length=2.2mm, post length=2.5mm}}] "
             rf"(4.5,{f2(bae - 0.08)}) -- (4.5,{f2(ba + 0.08)});")
    etiq(t, 4.68, (bae + ba) / 2, r"$\gamma$", ancre="west", coul="cGamma", police=LEG)
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,3.6);")
    etiq(t, 0.1, 3.75, "énergie du noyau (sans échelle)", ancre="south west", coul=GRIS, police=PETIT)
    etiq(t, 1.5, -0.1, "$Z = 55$", ancre="north", coul="cCesium", police=PETIT)
    etiq(t, 4.5, -0.1, "$Z = 56$", ancre="north", coul="cBaryum", police=PETIT)
    return fin(t)


def ex4_annees(t, g, debut_, fin_, pas):
    for a in range(debut_, fin_ + 1, pas):
        etiq(t, g.X(a - debut_), -0.2, f"${a}$", ancre="north", coul=GRIS, police=PETIT)


def ex4_reste():
    t = debut()
    g = Graphe(t, 120, 100, 6.6, 3.0, 5, 10, None, 20, "années", r"césium 137 restant (\%)")
    ex4_annees(t, g, EX4_ACCIDENT, EX4_ACCIDENT + 120, 20)
    courbe(t, [g.P(d, decroissance(100, EX4_T12, d)) for d in pas_de(120, 120)], "cCesium")
    d1, d2 = float(EX4_T12), EX4_ANNEE - EX4_ACCIDENT
    pointille(t, g.P(0, 50), g.P(d1, 50), VERT)
    point(t, g.X(d1), g.Y(50), VERT)
    etiq(t, g.X(d1) + 0.1, g.Y(50) + 0.08, r"$50$ \% après $t_{1/2} = 30{,}1$ ans", ancre="south west", coul=VERT, police=PETIT, fond=g)
    r = 100 * EX4_RESTE
    pointille(t, g.P(0, r), g.P(d2, r), "cCesium")
    pointille(t, g.P(d2, r), g.P(d2, 0), "cCesium")
    point(t, g.X(d2), g.Y(r), "cCesium")
    etiq(t, g.X(d2) + 0.1, g.Y(r) + 0.02, r"$39{,}8$ \% en $2026$", ancre="south west", coul="cCesium", police=PETIT, fond=g)
    return fin(t)


def ex4_sanglier():
    t = debut()
    g = Graphe(t, 80, 2400, 6.4, 3.0, 5, 200, None, 600, "années", r"$A$ (Bq/kg)")
    ex4_annees(t, g, EX4_ANNEE, EX4_ANNEE + 80, 20)
    t.insert(g.ins, rf"\draw[cLimite, line width=1.1pt] (0,{f2(g.Y(EX4_LIMITE))}) -- ({f2(g.lx)},{f2(g.Y(EX4_LIMITE))});")
    g.ins += 1
    etiq(t, 0.1, g.Y(EX4_LIMITE) - 0.06, r"limite de vente : $600$ Bq/kg", ancre="north west", coul="cLimite", police=PETIT, fond=g)
    courbe(t, [g.P(d, decroissance(EX4_MESURE, EX4_T12, d)) for d in pas_de(80, 80)], "cCesium")
    point(t, 0, g.Y(EX4_MESURE), "cCesium")
    for n in (1, 2):
        d, a = n * float(EX4_T12), F(EX4_MESURE, 2 ** n)
        point(t, g.X(d), g.Y(a), VERT)
        etiq(t, g.X(d - float(EX4_T12) / 2) + 0.05, g.Y(decroissance(EX4_MESURE, EX4_T12, d - float(EX4_T12) / 2)) + 0.05, r"$\div\, 2$",
             ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(EX4_T12) + 0.1, g.Y(1200) + 0.05, r"$1\,200$ Bq/kg", ancre="south west", coul=VERT, police=PETIT, fond=g)
    pointille(t, g.P(EX4_DUREE, EX4_LIMITE), g.P(EX4_DUREE, 0), VERT)
    etiq(t, g.X(EX4_DUREE) + 0.1, g.Y(EX4_LIMITE) + 0.05, r"vers $2086$", ancre="south west", coul=VERT, police=PETIT, fond=g)
    cote(t, (0, -0.85), (g.X(EX4_DUREE), -0.85), r"$2\,t_{1/2} = 60{,}2$ ans", coul=VERT, ancre="north", dy=-0.06, police=PETIT)
    etiq(t, 0, 3.75, "si seule la décroissance radioactive comptait", ancre="south west", coul=GRIS, police=PETIT)
    return fin(t)


def ex4_masse():
    t = debut()
    chaine(t, [r"$A = 2\,400$ Bq dans $1$ kg de viande",
               r"$N \approx 3{,}29 \times 10^{12}$ noyaux de césium 137",
               r"$m \approx 7{,}5 \times 10^{-10}$ g"],
           [r"$\div\, \lambda$, avec $\lambda \approx 7{,}30 \times 10^{-10}$ s$^{-1}$",
            r"$\div\, N_A$, puis $\times\, M$, avec $M = 137$ g/mol"], "cCesium", w=6.6)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Décroissance radioactive};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le détecteur de fumée à l’américium", r"La radioactivité d’une banane", r"L’âge d’Ötzi, l’homme des glaces",
              r"Type bac : des sangliers encore radioactifs"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.9, 3.45, 1.6, 0.85
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    courbe(t, [(x0 + d / 4 * lx, y0 + 2 ** (-d) * ly) for d in pas_de(4, 40)], "cCesium", 1.2)
    return fin(t)


FIGURES = {
    "detecteur-de-fumee-a-ionisation": ex1_enonce(),
    "equation-de-l-americium-241": ex1_equation(),
    "activite-de-l-americium-sur-2000-ans": ex1_activite(),
    "activite-du-detecteur-apres-10-ans": ex1_barres(),
    "de-l-activite-a-la-masse-d-americium": ex1_masse(),
    "potassium-d-une-banane": ex2_enonce(),
    "potassium-40-dans-le-diagramme-n-z": ex2_diagramme(),
    "noyaux-de-potassium-40-d-une-banane": ex2_noyaux(),
    "activite-du-potassium-40-sur-5-milliards-d-annees": ex2_activite(),
    "corps-humain-et-bananes": ex2_corps(),
    "courbe-de-decroissance-du-carbone-14": ex3_enonce(),
    "noyaux-de-carbone-14-d-un-gramme": ex3_noyaux(),
    "desintegrations-en-une-heure": ex3_heure(),
    "age-d-otzi-sur-la-courbe": ex3_lecture(),
    "frise-chronologique-d-otzi": ex3_frise(),
    "cesium-dans-le-sol-et-truffes": ex4_enonce(),
    "desintegration-du-cesium-137": ex4_desintegration(),
    "cesium-137-restant-depuis-1986": ex4_reste(),
    "activite-du-sanglier-jusqu-en-2086": ex4_sanglier(),
    "masse-de-cesium-dans-un-kilogramme": ex4_masse(),
    "carte-exercices-decroissance-radioactive": carte(),
}
