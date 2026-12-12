# -*- coding: utf-8 -*-
"""Figures de la page « Loi de Beer-Lambert : exercices corrigés (Première) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/loi-de-beer-lambert-premiere --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : spectres recalculés point
par point, couleurs complémentaires diamétralement opposées sur le cercle
chromatique, faisceau du spectrophotomètre, verrerie de la dilution, droites
d'étalonnage, lectures graphiques, barres à la même échelle et seuils.

La page a 4 exercices : ex1_* (les bonbons bleus à la spiruline), ex2_* (la
vitamine B2 d'une ampoule buvable), ex3_* (les nitrites du bassin aux carpes
koï) et ex4_* (type bac : le chlore d'une piscine).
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
\definecolor{cRouge}{HTML}{E53935}
\definecolor{cOrange}{HTML}{FB8C00}
\definecolor{cJaune}{HTML}{FDD835}
\definecolor{cVert}{HTML}{43A047}
\definecolor{cCyan}{HTML}{00ACC1}
\definecolor{cBleu}{HTML}{1E66D0}
\definecolor{cViolet}{HTML}{7E57C2}
\definecolor{cMagenta}{HTML}{C2185B}
\definecolor{cSeuil}{HTML}{F39C12}
\definecolor{cSpiruline}{HTML}{1B7FA6}
\definecolor{cBonbonVert}{HTML}{5B8C1E}
\definecolor{cCurcumine}{HTML}{C78A00}
\definecolor{cRiboflavine}{HTML}{E0A100}
\definecolor{cNitrite}{HTML}{D6336C}
\definecolor{cDPD}{HTML}{A61E6E}
\definecolor{cChloreLibre}{HTML}{2E86C1}
\definecolor{cChloreCombine}{HTML}{884EA0}
"""


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_SPIR = (620, 35)                           # bande de la phycocyanine (spiruline) : maximum et largeur (nm)
EX1_CURC = (425, 30)                           # bande de la curcumine : maximum et largeur (nm)
EX1_A_BLEU = F(72, 100)                        # bonbon bleu, à 620 nm
EX1_A_VERT = F(48, 100)                        # bonbon vert, à 620 nm (spiruline seule)
EX1_A_CURC = F(55, 100)                        # bonbon vert, à 425 nm (curcumine)
EX1_EAU = 100                                  # chaque bonbon est dissous dans 100 mL d'eau
CUVE = 1                                       # cuves de 1,00 cm (exercices 1, 2 et 4)
EX1_DOMAINES = ((400, 430, "violet", "cViolet"), (430, 490, "bleu", "cBleu"), (490, 570, "vert", "cVert"),
                (570, 590, "jaune", "cJaune"), (590, 630, "orange", "cOrange"), (630, 750, "rouge", "cRouge"))
BANDES_VERT = ((400, 460), (490, 550), (580, 660))   # bonbon vert : absorbé (curcumine, à mi-hauteur), transmis (A < 0,1), absorbé (spiruline)
EX2_MM = 376                                  # masse molaire de la riboflavine (g/mol)
EX2_EPS = F(122, 100) * 10 ** 4                # coefficient d'absorption molaire à 445 nm (L/mol/cm)
EX2_LAMBDA = 445                               # longueur d'onde de mesure (nm)
EX2_L = 1                                      # largeur de la cuve (cm), 1,00 cm
EX2_NOTICE = F(14, 10)                         # vitamine B2 par ampoule, d'après la notice (mg)
EX2_V = 10                                     # volume d'une ampoule (mL), 10,0 mL
EX2_PIPETTE, EX2_FIOLE = 5, 100                # dilution : pipette de 5,00 mL, fiole de 100,0 mL
EX2_PIPETTES, EX2_FIOLES = (5, 10, 20), (50, 100)   # verrerie disponible (mL) : 5,00 ; 10,0 ; 20,0 et 50,0 ; 100,0
EX2_A = F(226, 1000)                           # absorbance mesurée de la solution diluée
EX2_A_LIMITE = 2                               # au-delà, la mesure n'est plus fiable
EX3_C0 = 2                                     # solution mère de nitrites (mg/L), 2,00 mg/L
EX3_VF = 50                                    # fioles jaugées de 50,0 mL
EX3_ETALONS = (F(20, 100), F(40, 100), F(80, 100), F(120, 100), F(160, 100))     # mg/L
EX3_A = (F(150, 1000), F(306, 1000), F(607, 1000), F(915, 1000), F(1214, 1000))   # absorbances à 540 nm
EX3_LAMBDA = 540
EX3_A_BASSIN = F(266, 1000)                    # eau du bassin
EX3_SEUIL = F(30, 100)                         # seuil d'alerte du kit (mg/L)
EX3_RENOUV = F(40, 100)                        # part de l'eau remplacée
EX4_BANDE = (515, 32)                          # bande de la solution rose : maximum et largeur (nm)
EX4_ETALONS = (F(50, 100), F(100, 100), F(150, 100), F(200, 100), F(250, 100))  # mg/L de chlore
EX4_A = (F(141, 1000), F(279, 1000), F(423, 1000), F(558, 1000), F(700, 1000))
EX4_A1, EX4_A3 = F(238, 1000), F(434, 1000)   # pastille n° 1 (chlore libre), puis n° 3 (chlore total)
EX4_LIBRE = (F(4, 10), F(14, 10))              # chlore libre actif autorisé (mg/L)
EX4_COMBINE_MAX = F(6, 10)                     # chlore combiné, au plus (mg/L)

# Grandeurs calculées, comme dans la page
EX2_CM = EX2_NOTICE / EX2_V                                        # 0,14 g/L (mg/mL)
EX2_C = EX2_CM / EX2_MM                                            # 3,72 × 10⁻⁴ mol/L
EX2_A_PUR = EX2_EPS * EX2_L * EX2_C                                # 4,54
EX2_F = F(EX2_FIOLE, EX2_PIPETTE)                                  # 20
EX2_C_DIL = EX2_A / (EX2_EPS * EX2_L)                              # 1,85 × 10⁻⁵ mol/L
EX2_C_AMP = EX2_F * EX2_C_DIL                                      # 3,70 × 10⁻⁴ mol/L
EX2_MASSE = EX2_C_AMP * EX2_MM * EX2_V                             # 1,39 mg
EX3_K = sum(c * a for c, a in zip(EX3_ETALONS, EX3_A)) / sum(c * c for c in EX3_ETALONS)   # 0,760 L/mg
EX3_V0 = tuple(c * EX3_VF / EX3_C0 for c in EX3_ETALONS)          # 5,0 ; 10,0 ; 20,0 ; 30,0 ; 40,0 mL
EX3_C_BASSIN = EX3_A_BASSIN / EX3_K                                # 0,35 mg/L
EX3_C_APRES = (1 - EX3_RENOUV) * EX3_C_BASSIN                      # 0,21 mg/L
EX3_A_APRES = EX3_K * EX3_C_APRES                                  # 0,16
EX4_K = sum(c * a for c, a in zip(EX4_ETALONS, EX4_A)) / sum(c * c for c in EX4_ETALONS)   # 0,280 L/mg
EX4_C_LIBRE = EX4_A1 / EX4_K                                       # 0,85 mg/L
EX4_C_TOTAL = EX4_A3 / EX4_K                                       # 1,55 mg/L
EX4_C_COMBINE = EX4_C_TOTAL - EX4_C_LIBRE                          # 0,70 mg/L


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
        t[fond.ins:fond.ins] = [rf"\path ({f2(x)},{f2(y)}) node[anchor={ancre}, font={police}, inner sep=1.3pt, text opacity=0{extra}] ({nom}) {{{texte}}};",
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


class Graphe:
    """Repère : origine (xmin, 0) du dessin ; quadrillage, axes, graduations (d décimales)."""
    def __init__(self, t, xmax, ymax, lx, ly, xpas, ypas, xgrad, ygrad, xnom, ynom, xd=0, yd=0, xmin=0):
        self.t, self.xmin, self.xmax, self.ymax = t, xmin, xmax, ymax
        self.sx, self.sy = lx / float(xmax - xmin), ly / float(ymax)
        self.lx, self.ly = lx, ly
        self.bandes = len(t)                   # bandes de couleur : sous le quadrillage
        k = 0
        while xmin + k * xpas <= xmax + 1e-9:
            x = self.X(xmin + k * xpas)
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
        while xmin + k * xgrad <= xmax + 1e-9:
            etiq(t, self.X(xmin + k * xgrad), -0.08, grad(xmin + k * xgrad, xd), ancre="north", coul=GRIS, police=PETIT)
            k += 1
        k = 0
        while k * ygrad <= ymax + 1e-9:
            etiq(t, -0.08, self.Y(k * ygrad), grad(k * ygrad, yd), ancre="east", coul=GRIS, police=PETIT)
            k += 1
        etiq(t, lx + 0.35, -0.42, xnom, ancre="north east", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - float(self.xmin)) * self.sx

    def Y(self, v):
        return float(v) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))

    def bande(self, a, b, coul):
        """Bande verticale de couleur, de l'abscisse a à b, sous le quadrillage."""
        self.t.insert(self.bandes, rf"\fill[{coul}] ({f2(self.X(a))},0) rectangle ({f2(self.X(b))},{f2(self.ly)});")
        self.bandes += 1
        self.ins += 1


def axe_barres(t, vmax, pas, k, nom, d, largeur):
    """Axe vertical d'un diagramme en barres : graduations de 0 à vmax, k cm par unité (chaque barre porte sa valeur :
    pas de quadrillage, seulement des tirets de graduation)."""
    v = F(0)
    while v <= vmax:
        trait(t, (-0.08, float(v) * k), (0, float(v) * k), GRIS, 0.7)
        etiq(t, -0.12, float(v) * k, grad(v, d), ancre="east", coul=GRIS, police=PETIT)
        v += pas
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(float(vmax) * k + 0.35)});")
    trait(t, (0, 0), (largeur, 0), GRIS, 0.7)
    etiq(t, 0.1, float(vmax) * k + 0.35, nom, ancre="west", coul=GRIS, police=PETIT)


def barre(t, x, w, v, k, coul, bas=0):
    rect(t, (x - w / 2, float(bas) * k), (x + w / 2, float(bas + v) * k), coul, bord="otInk!70", epais=0.6)


# ---------------------------------------------------------------------------
# Spectres
# ---------------------------------------------------------------------------
def gauss(lam, bande, a):
    centre, largeur = bande
    return float(a) * math.exp(-((float(lam) - centre) ** 2) / (2 * largeur ** 2))


def spectre_bleu(lam):
    return gauss(lam, EX1_SPIR, EX1_A_BLEU)


def spectre_vert(lam):
    return gauss(lam, EX1_SPIR, EX1_A_VERT) + gauss(lam, EX1_CURC, EX1_A_CURC)


def spectre_dpd(lam):
    return gauss(lam, EX4_BANDE, EX4_A[3])


LAMBDAS = list(range(400, 751, 5))


def graphe_spectre(t, ymax=1, ypas=F(1, 10), ygrad=F(2, 10), yd=1):
    return Graphe(t, 750, ymax, 7.0, 3.6, 25, ypas, 50, ygrad, r"$\lambda$ (nm)", r"$A$", yd=yd, xmin=400)


# ---------------------------------------------------------------------------
# Exercice 1 : les bonbons bleus à la spiruline
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    g = graphe_spectre(t)
    etiq(t, g.X(598), g.Y(0.76), "bonbon bleu", ancre="east", coul="cSpiruline", police=PETIT, fond=g)
    etiq(t, g.X(458), g.Y(0.6), "bonbon vert", ancre="west", coul="cBonbonVert", police=PETIT, fond=g)
    courbe(t, [g.P(l, spectre_bleu(l)) for l in LAMBDAS], "cSpiruline")
    courbe(t, [g.P(l, spectre_vert(l)) for l in LAMBDAS], "cBonbonVert")
    return fin(t)


def ex1_lmax():
    t = debut()
    g = graphe_spectre(t)
    g.bande(590, 630, "cOrange!20")
    etiq(t, g.X(586), g.Y(0.94), r"orange : de $590$ à $630$ nm", ancre="east", coul="cOrange!80!black", police=PETIT, fond=g)
    pointille(t, g.P(EX1_SPIR[0], EX1_A_BLEU), g.P(EX1_SPIR[0], 0), VERT)
    etiq(t, g.X(EX1_SPIR[0]) + 0.05, g.Y(0.76), r"$\lambda_{\max} = 620$ nm", ancre="south west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(l, spectre_bleu(l)) for l in LAMBDAS], "cSpiruline")
    point(t, *g.P(EX1_SPIR[0], EX1_A_BLEU), VERT)
    return fin(t)


CERCLE = dict(cx=0.0, cy=0.0, r=1.3)
SECTEURS = (("rouge", "cRouge", 0), ("jaune", "cJaune", 60), ("vert", "cVert", 120), ("cyan", "cCyan", 180), ("bleu", "cBleu", 240),
            ("magenta", "cMagenta", 300))
ORANGE_ANGLE = 30                              # l'orange, entre le rouge et le jaune


def sur_cercle(angle, r):
    return (CERCLE["cx"] + r * math.cos(math.radians(angle)), CERCLE["cy"] + r * math.sin(math.radians(angle)))


def ex1_cercle():
    t = debut()
    r = CERCLE["r"]
    for nom, coul, a in SECTEURS:
        p, q = sur_cercle(a - 30, r), (a - 30, a + 30)
        t.append(rf"\fill[{coul}] ({f2(CERCLE['cx'])},{f2(CERCLE['cy'])}) -- ({f2(p[0])},{f2(p[1])}) arc[start angle={q[0]}, end angle={q[1]}, radius={f2(r)}] -- cycle;")
    t.append(rf"\draw[otInk!70, line width=0.7pt] ({f2(CERCLE['cx'])},{f2(CERCLE['cy'])}) circle ({f2(r)});")
    ancres = {0: "west", 60: "south west", 120: "south east", 180: "east", 240: "north east", 300: "north west"}
    for nom, coul, a in SECTEURS:
        x, y = sur_cercle(a, r + 0.12)
        etiq(t, x, y, nom, ancre=ancres[a], police=PETIT)
    pa, pb = sur_cercle(ORANGE_ANGLE, r), sur_cercle(ORANGE_ANGLE + 180, r)
    qa, qb = sur_cercle(ORANGE_ANGLE, r - 0.16), sur_cercle(ORANGE_ANGLE + 180, r - 0.16)
    trait(t, qa, qb, "white", 3.2)
    fleche(t, qa, qb, VERT, 1.3)
    t.append(rf"\draw[otInk, line width=0.8pt, fill=cOrange] ({f2(pa[0])},{f2(pa[1])}) circle (0.12);")
    t.append(rf"\draw[otInk, line width=0.8pt, fill=white] ({f2(pb[0])},{f2(pb[1])}) circle (0.12);")
    etiq(t, 1.5, 0.45, r"absorbé :\\orange, $620$ nm", ancre="south west", coul="cOrange!80!black", police=PETIT, extra=", align=left")
    etiq(t, -1.5, -0.45, r"perçu :\\bleu-cyan", ancre="north east", coul=VERT, police=PETIT, extra=", align=right")
    return fin(t)


def ex1_vert():
    t = debut()
    g = graphe_spectre(t)
    for (a, b), coul in zip(BANDES_VERT, ("cViolet!15", "cVert!20", "cOrange!20")):
        g.bande(a, b, coul)
    etiq(t, g.X(403), g.Y(0.98), r"absorbés :\\violet, bleu", ancre="north west", coul="cViolet!80!black", police=PETIT, fond=g, extra=", align=left")
    etiq(t, g.X(520), g.Y(0.45), r"transmis :\\vert", ancre="north", coul="cVert!70!black", police=PETIT, fond=g, extra=", align=center")
    etiq(t, g.X(620), g.Y(0.98), r"absorbés :\\orange, rouge", ancre="north", coul="cOrange!80!black", police=PETIT, fond=g, extra=", align=center")
    etiq(t, g.X(410), g.Y(0.58), "curcumine", ancre="south west", coul="cCurcumine", police=PETIT, fond=g)
    etiq(t, g.X(EX1_SPIR[0]) + 0.12, g.Y(EX1_A_VERT) + 0.04, "spiruline", ancre="south west", coul="cSpiruline", police=PETIT, fond=g)
    courbe(t, [g.P(l, spectre_vert(l)) for l in LAMBDAS], "cBonbonVert")
    return fin(t)


def ex1_rapport():
    t = debut()
    g = graphe_spectre(t)
    for a in (EX1_A_BLEU, EX1_A_VERT):
        pointille(t, g.P(400, a), g.P(EX1_SPIR[0], a), VERT)
    pointille(t, g.P(EX1_SPIR[0], EX1_A_BLEU), g.P(EX1_SPIR[0], 0), GRIS)
    etiq(t, g.X(520), g.Y(EX1_A_BLEU) + 0.06, r"bonbon bleu : $0{,}72$", ancre="south", coul="cSpiruline", police=PETIT, fond=g)
    etiq(t, g.X(520), g.Y(EX1_A_VERT) + 0.06, r"bonbon vert : $0{,}48$", ancre="south", coul="cBonbonVert", police=PETIT, fond=g)
    etiq(t, g.X(EX1_SPIR[0]) + 0.1, g.Y(0.08), r"$620$ nm", ancre="west", coul=GRIS, police=PETIT, fond=g)
    etiq(t, g.X(745), g.Y(0.94), r"$\dfrac{0{,}48}{0{,}72} \approx 0{,}67$", ancre="north east", coul=VERT, police=LEG, fond=g)
    courbe(t, [g.P(l, spectre_bleu(l)) for l in LAMBDAS], "cSpiruline")
    courbe(t, [g.P(l, spectre_vert(l)) for l in LAMBDAS], "cBonbonVert")
    point(t, *g.P(EX1_SPIR[0], EX1_A_BLEU), "cSpiruline")
    point(t, *g.P(EX1_SPIR[0], EX1_A_VERT), "cBonbonVert")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la vitamine B2 d'une ampoule buvable
# ---------------------------------------------------------------------------
SPECTRO = dict(y=1.2, lampe=0.35, mono=(1.15, 2.55), cuve=(3.75, 4.75), paroi=0.08, liquide=1.75, bas=0.55, haut=2.05, detect=(5.65, 6.45),
               ecran=(6.95, 8.75))


def ex2_enonce():
    t = debut()
    s = SPECTRO
    y = s["y"]
    t.append(rf"\draw[otInk, line width=0.8pt, fill=yellow!25] ({f2(s['lampe'])},{f2(y)}) circle (0.26);")
    for a in (-40, 0, 40):
        p, q = (s["lampe"] + 0.32 * math.cos(math.radians(a)), y + 0.32 * math.sin(math.radians(a))), \
               (s["lampe"] + 0.5 * math.cos(math.radians(a)), y + 0.5 * math.sin(math.radians(a)))
        trait(t, p, q, "otInk!60", 0.7)
    etiq(t, s["lampe"], y + 0.55, "lampe", ancre="south", police=PETIT)
    fleche(t, (s["lampe"] + 0.55, y), (s["mono"][0], y), "otInk!70", 1.2)
    t.append(rf"\draw[{NAVY}, line width=0.9pt, fill={NAVY}!6, rounded corners=3pt] ({f2(s['mono'][0])},{f2(y - 0.45)}) rectangle ({f2(s['mono'][1])},{f2(y + 0.45)});")
    xm = (s["mono"][0] + s["mono"][1]) / 2
    t.append(rf"\draw[{NAVY}!70, line width=0.8pt, fill=white, line join=round] ({f2(xm - 0.26)},{f2(y - 0.22)}) -- ({f2(xm + 0.26)},{f2(y - 0.22)}) -- ({f2(xm)},{f2(y + 0.24)}) -- cycle;")
    etiq(t, (s["mono"][0] + s["mono"][1]) / 2, y - 0.53, "monochromateur", ancre="north", coul=NAVY, police=PETIT)
    xa, xb = s["cuve"]
    p_ = s["paroi"]
    t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(xa)},{f2(s['haut'])}) -- ({f2(xa)},{f2(s['bas'])}) -- ({f2(xb)},{f2(s['bas'])}) -- ({f2(xb)},{f2(s['haut'])});")
    plein(t, (xa + p_, s["bas"] + p_), (xb - p_, s["liquide"]), "cRiboflavine!45")
    t.append(rf"\draw[otInk!70, line width=0.5pt] ({f2(xa + p_)},{f2(s['haut'])}) -- ({f2(xa + p_)},{f2(s['bas'] + p_)}) -- ({f2(xb - p_)},{f2(s['bas'] + p_)}) -- ({f2(xb - p_)},{f2(s['haut'])});")
    fleche(t, (s["mono"][1], y), (xa, y), "cBleu", 1.6)
    etiq(t, (s["mono"][1] + xa) / 2, y + 0.12, r"$445$ nm", ancre="south", coul="cBleu", police=PETIT)
    trait(t, (xa, y), (xb, y), "cBleu!70", 1.2)
    fleche(t, (xb, y), (s["detect"][0], y), "cBleu!55", 0.9)
    cote(t, (xa + p_, s["bas"] - 0.25), (xb - p_, s["bas"] - 0.25), r"$\ell = 1{,}00$ cm", ancre="north", dy=-0.06, police=PETIT)
    etiq(t, (xa + xb) / 2, s["haut"] + 0.08, "cuve", ancre="south", police=PETIT)
    t.append(rf"\draw[otInk, line width=0.9pt, fill=otInk!10, rounded corners=2pt] ({f2(s['detect'][0])},{f2(y - 0.35)}) rectangle ({f2(s['detect'][1])},{f2(y + 0.35)});")
    etiq(t, (s["detect"][0] + s["detect"][1]) / 2, y - 0.43, "détecteur", ancre="north", police=PETIT)
    trait(t, (s["detect"][1], y), (s["ecran"][0], y), "otInk", 0.8)
    t.append(rf"\draw[otInk, line width=0.9pt, fill=white, rounded corners=3pt] ({f2(s['ecran'][0])},{f2(y - 0.35)}) rectangle ({f2(s['ecran'][1])},{f2(y + 0.35)});")
    etiq(t, (s["ecran"][0] + s["ecran"][1]) / 2, y, r"$A = 0{,}226$", police=TXT)
    return fin(t)


def ex2_notice():
    t = debut()
    chaine(t, [r"$m = 1{,}4$ mg dans $V = 10{,}0$ mL",
               r"$c_m = 0{,}14$ g/L",
               r"$c \approx 3{,}72 \times 10^{-4}$ mol/L"],
           [r"$\div\, V$, avec $V = 10{,}0 \times 10^{-3}$ L",
            r"$\div\, M$, avec $M = 376$ g/mol"], "cRiboflavine", w=6.0)
    return fin(t)


BARRES2 = dict(k=0.72, x=(1.6, 4.6), w=1.4, largeur=6.2)


def ex2_dilution():
    t = debut()
    k, (x1, x2), w = BARRES2["k"], BARRES2["x"], BARRES2["w"]
    axe_barres(t, 5, 1, k, r"$A$", 0, BARRES2["largeur"])
    barre(t, x1, w, EX2_A_PUR, k, "cRiboflavine!70")
    barre(t, x2, w, EX2_A_PUR / EX2_F, k, "cRiboflavine!70")
    trait(t, (0, EX2_A_LIMITE * k), (BARRES2["largeur"], EX2_A_LIMITE * k), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, BARRES2["largeur"], EX2_A_LIMITE * k + 0.06, "limite de mesure", ancre="south east", coul="cSeuil!80!black", police=PETIT)
    etiq(t, x1, float(EX2_A_PUR) * k + 0.06, r"$A \approx 4{,}54$", ancre="south", coul=VERT, police=PETIT)
    etiq(t, x2, float(EX2_A_PUR / EX2_F) * k + 0.06, r"$A \approx 0{,}23$", ancre="south", coul=VERT, police=PETIT)
    etiq(t, x1, -0.12, "ampoule pure", ancre="north", police=PETIT)
    etiq(t, x2, -0.12, "diluée $20$ fois", ancre="north", police=PETIT)
    return fin(t)


def ex2_droite():
    t = debut()
    g = Graphe(t, 3, F(4, 10), 7.0, 3.6, F(1, 4), F(1, 40), F(1, 2), F(5, 100), r"$c$ ($10^{-5}$ mol/L)", r"$A$", xd=1, yd=2)
    pente = EX2_EPS * EX2_L / 10 ** 5                    # absorbance par 10⁻⁵ mol/L
    c_ = EX2_C_DIL * 10 ** 5
    pointille(t, g.P(0, EX2_A), g.P(c_, EX2_A), VERT)
    pointille(t, g.P(c_, EX2_A), g.P(c_, 0), VERT)
    etiq(t, g.X(F(3, 10)), g.Y(F(37, 100)), r"pente : $\varepsilon\,\ell = 1{,}22 \times 10^{4}$ L/mol", ancre="west", coul="cRiboflavine!80!black",
         police=PETIT, fond=g)
    etiq(t, g.X(c_) + 0.12, g.Y(EX2_A) - 0.1, r"$c \approx 1{,}85 \times 10^{-5}$ mol/L", ancre="north west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(0, 0), g.P(3, 3 * pente)], "cRiboflavine")
    point(t, *g.P(c_, EX2_A), VERT)
    return fin(t)


def ex2_masse():
    t = debut()
    chaine(t, [r"solution diluée : $c \approx 1{,}85 \times 10^{-5}$ mol/L",
               r"ampoule : $c \approx 3{,}70 \times 10^{-4}$ mol/L",
               r"$m \approx 1{,}39$ mg, notice : $1{,}4$ mg"],
           [r"$\times\, 20$, le facteur de dilution",
            r"$\times\, V \times M$, avec $V = 10{,}0 \times 10^{-3}$ L"], "cRiboflavine", w=6.4)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : les nitrites du bassin aux carpes koï
# ---------------------------------------------------------------------------
FIOLE = dict(corps=0.42, col=0.09, epaule=0.95, jauge=1.62, haut=2.15)
PIPETTE = dict(tube=0.05, pointe=0.018, cone=0.28, bulbe=(0.85, 0.15, 0.34), jauge=1.62, haut=2.1)
EAU = "otNavy!8"                               # eau et solutions incolores


def teinte(c):
    """Rose du colorant : d'autant plus soutenu que la concentration est grande."""
    return int(12 + 50 * float(c) / 1.6 + 0.5)


def contenu(t, contour, xa, xb, niveau, coul):
    """Liquide : l'intérieur du contour fermé, jusqu'au niveau."""
    t.append(r"\begin{scope}")
    t.append(rf"\clip ({f2(xa)},-0.02) rectangle ({f2(xb)},{f2(niveau)});")
    t.append(rf"\fill[{coul}] {contour} -- cycle;")
    t.append(r"\end{scope}")


def contour_fiole(x):
    """Fiole jaugée : fond plat, panse en poire, long col ; du haut du col à gauche jusqu'au haut du col à droite."""
    c, n, e, h = FIOLE["corps"], FIOLE["col"], FIOLE["epaule"], FIOLE["haut"]
    return (f"({f2(x - n)},{f2(h)}) -- ({f2(x - n)},{f2(e)}) .. controls ({f2(x - n)},{f2(e - 0.28)}) and ({f2(x - c)},{f2(e - 0.36)}) .. "
            f"({f2(x - c)},0.240) .. controls ({f2(x - c)},0.060) and ({f2(x - c + 0.06)},0) .. ({f2(x - c + 0.16)},0) -- ({f2(x + c - 0.16)},0) "
            f".. controls ({f2(x + c - 0.06)},0) and ({f2(x + c)},0.060) .. ({f2(x + c)},0.240) .. controls ({f2(x + c)},{f2(e - 0.36)}) and "
            f"({f2(x + n)},{f2(e - 0.28)}) .. ({f2(x + n)},{f2(e)}) -- ({f2(x + n)},{f2(h)})")


def fiole(t, x, coul, niveau=None):
    """Fiole jaugée et son trait de jauge ; liquide jusqu'au trait de jauge (ou jusqu'au niveau donné)."""
    niveau = FIOLE["jauge"] if niveau is None else niveau
    contenu(t, contour_fiole(x), x - FIOLE["corps"] - 0.05, x + FIOLE["corps"] + 0.05, niveau, coul)
    t.append(rf"\draw[otInk!80, line width=0.8pt, line join=round] {contour_fiole(x)};")
    trait(t, (x - FIOLE["col"] - 0.07, FIOLE["jauge"]), (x + FIOLE["col"] + 0.07, FIOLE["jauge"]), "otInk", 0.8)


def cotes_pipette(x, bas):
    """Côtés gauche (de la pointe vers le haut) et droit (du haut vers la pointe) d'une pipette jaugée."""
    tu, po, co, h = PIPETTE["tube"], PIPETTE["pointe"], PIPETTE["cone"], bas + PIPETTE["haut"]
    yc, rx, ry = bas + PIPETTE["bulbe"][0], PIPETTE["bulbe"][1], PIPETTE["bulbe"][2]
    a = math.degrees(math.acos(tu / rx))
    s = ry * math.sin(math.radians(a))
    gauche = (f"({f2(x - po)},{f2(bas)}) -- ({f2(x - tu)},{f2(bas + co)}) -- ({f2(x - tu)},{f2(yc - s)}) "
              f"arc[start angle={f2(180 + a)}, end angle={f2(180 - a)}, x radius={f2(rx)}, y radius={f2(ry)}] -- ({f2(x - tu)},{f2(h)})")
    droite = (f"({f2(x + tu)},{f2(h)}) -- ({f2(x + tu)},{f2(yc + s)}) "
              f"arc[start angle={f2(a)}, end angle={f2(-a)}, x radius={f2(rx)}, y radius={f2(ry)}] -- ({f2(x + tu)},{f2(bas + co)}) -- ({f2(x + po)},{f2(bas)})")
    return gauche, droite


def pipette(t, x, bas, coul):
    """Pipette jaugée, pointe en (x, bas), remplie jusqu'à son trait de jauge."""
    gauche, droite = cotes_pipette(x, bas)
    contenu(t, gauche + " -- " + droite, x - 0.2, x + 0.2, bas + PIPETTE["jauge"], coul)
    for cote_ in (gauche, droite):
        t.append(rf"\draw[otInk!80, line width=0.8pt, line join=round] {cote_};")
    trait(t, (x - PIPETTE["tube"] - 0.07, bas + PIPETTE["jauge"]), (x + PIPETTE["tube"] + 0.07, bas + PIPETTE["jauge"]), "otInk", 0.8)


GAMME = dict(x0=0.55, pas=1.3)


def ex3_enonce():
    t = debut()
    for i, c in enumerate(EX3_ETALONS):
        x = GAMME["x0"] + i * GAMME["pas"]
        fiole(t, x, f"cNitrite!{teinte(c)}")
        etiq(t, x, -0.1, f"${dec(c, 2)}$", ancre="north", police=PETIT)
    xb = GAMME["x0"] + 5 * GAMME["pas"] + 0.35
    fiole(t, xb, f"cNitrite!{teinte(EX3_C_BASSIN)}")
    etiq(t, xb, -0.1, "bassin", ancre="north", police=PETIT)
    trait(t, (xb - 0.65, -0.05), (xb - 0.65, FIOLE["haut"] + 0.05), "otInk!40", 0.6, ", dash pattern=on 2pt off 1.5pt")
    etiq(t, GAMME["x0"] + 2 * GAMME["pas"], -0.55, r"étalons : $c$ en mg/L, après ajout du réactif", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


DILUTION = dict(becher=(0.15, 1.45, 0.0, 1.2), niveau=0.8, x=(0.8, 3.75, 6.7), bas=0.22, verse=0.22)


def ex3_dilution():
    """Préparer l'étalon à 0,40 mg/L : prélever 10,0 mL de S₀, les verser dans la fiole de 50,0 mL, compléter à l'eau."""
    t = debut()
    d = DILUTION
    xa, xb, ya, yb = d["becher"]
    x1, x2, x3 = d["x"]
    plein(t, (xa + 0.04, ya + 0.04), (xb - 0.04, d["niveau"]), EAU)
    t.append(rf"\draw[otInk!80, line width=0.8pt] ({f2(xa)},{f2(yb)}) -- ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")
    etiq(t, xa + 0.3, 0.35, r"$S_0$", police=PETIT)
    pipette(t, x1, d["bas"], EAU)
    fiole(t, x2, EAU, d["verse"])
    fiole(t, x3, EAU)
    fleche(t, (xb + 0.2, 1.0), (x2 - FIOLE["corps"] - 0.2, 1.0), "otInk!70", 0.9)
    fleche(t, (x2 + FIOLE["corps"] + 0.2, 1.0), (x3 - FIOLE["corps"] - 0.2, 1.0), "otInk!70", 0.9)
    etiq(t, x3, FIOLE["haut"] + 0.1, r"étalon : $0{,}40$ mg/L", ancre="south", police=PETIT)
    for x, texte in ((x1, r"prélever\\\textcolor{otGreenDark}{$V_0 = 10{,}0$ mL} de $S_0$\\à la pipette jaugée"),
                     (x2, r"les verser dans\\la fiole jaugée\\de $50{,}0$ mL"),
                     (x3, r"compléter à l’eau\\jusqu’au trait,\\boucher, agiter")):
        etiq(t, x, -0.12, texte, ancre="north", police=PETIT, extra=", align=center")
    return fin(t)


def graphe_nitrites(t):
    return Graphe(t, F(18, 10), F(14, 10), 7.2, 3.6, F(1, 10), F(1, 10), F(2, 10), F(2, 10), r"$c$ (mg/L)", r"$A$", xd=1, yd=1)


def etalons(t, g, cs, as_, coul):
    for c, a in zip(cs, as_):
        t.append(rf"\draw[{coul}, line width=1.1pt] ({f2(g.X(c) - 0.07)},{f2(g.Y(a) - 0.07)}) -- ({f2(g.X(c) + 0.07)},{f2(g.Y(a) + 0.07)});")
        t.append(rf"\draw[{coul}, line width=1.1pt] ({f2(g.X(c) - 0.07)},{f2(g.Y(a) + 0.07)}) -- ({f2(g.X(c) + 0.07)},{f2(g.Y(a) - 0.07)});")


def ex3_droite():
    t = debut()
    g = graphe_nitrites(t)
    etiq(t, g.X(F(5, 100)), g.Y(F(136, 100)), r"droite moyenne : $A = k\,c$\\avec $k \approx 0{,}76$ L/mg", ancre="north west", coul=VERT, police=PETIT,
         fond=g, extra=", align=left")
    courbe(t, [g.P(0, 0), g.P(F(18, 10), EX3_K * F(18, 10))], VERT, 1.1)
    etalons(t, g, EX3_ETALONS, EX3_A, "cNitrite")
    return fin(t)


def ex3_bassin():
    t = debut()
    g = graphe_nitrites(t)
    trait(t, g.P(EX3_SEUIL, 0), g.P(EX3_SEUIL, F(14, 10)), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, g.X(EX3_SEUIL) + 0.08, g.Y(F(132, 100)), r"seuil d’alerte : $0{,}30$ mg/L", ancre="west", coul="cSeuil!80!black", police=PETIT, fond=g)
    pointille(t, g.P(0, EX3_A_BASSIN), g.P(EX3_C_BASSIN, EX3_A_BASSIN), VERT)
    pointille(t, g.P(EX3_C_BASSIN, EX3_A_BASSIN), g.P(EX3_C_BASSIN, 0), VERT)
    etiq(t, g.X(EX3_C_BASSIN) + 0.14, g.Y(EX3_A_BASSIN) - 0.1, r"bassin : $c \approx 0{,}35$ mg/L", ancre="north west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(0, 0), g.P(F(18, 10), EX3_K * F(18, 10))], "cNitrite", 1.1)
    etalons(t, g, EX3_ETALONS, EX3_A, "cNitrite")
    point(t, *g.P(EX3_C_BASSIN, EX3_A_BASSIN), VERT)
    return fin(t)


BARRES3 = dict(k=8.0, x=(1.5, 4.0), w=1.3, largeur=5.6)


def ex3_renouvellement():
    t = debut()
    k, (x1, x2), w = BARRES3["k"], BARRES3["x"], BARRES3["w"]
    axe_barres(t, F(4, 10), F(1, 10), k, r"$c$ (mg/L)", 2, BARRES3["largeur"])
    barre(t, x1, w, EX3_C_BASSIN, k, "cNitrite!60")
    barre(t, x2, w, EX3_C_APRES, k, "cNitrite!35")
    trait(t, (0, float(EX3_SEUIL) * k), (BARRES3["largeur"], float(EX3_SEUIL) * k), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, BARRES3["largeur"], float(EX3_SEUIL) * k + 0.06, "seuil d’alerte", ancre="south east", coul="cSeuil!80!black", police=PETIT)
    etiq(t, x1, float(EX3_C_BASSIN) * k + 0.06, r"$0{,}35$ mg/L", ancre="south", police=PETIT)
    etiq(t, x2, float(EX3_C_APRES) * k + 0.06, r"$0{,}21$ mg/L", ancre="south", coul=VERT, police=PETIT)
    etiq(t, x1, -0.12, "avant", ancre="north", police=PETIT)
    etiq(t, x2, -0.12, r"après : $40$ \% d’eau neuve", ancre="north", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le chlore d'une piscine
# ---------------------------------------------------------------------------
def graphe_dpd(t):
    return graphe_spectre(t, F(7, 10), F(5, 100), F(1, 10))


def ex4_enonce():
    t = debut()
    g = graphe_dpd(t)
    etiq(t, g.X(560), g.Y(F(45, 100)), r"étalon à $2{,}00$ mg/L", ancre="west", coul="cDPD", police=PETIT, fond=g)
    courbe(t, [g.P(l, spectre_dpd(l)) for l in LAMBDAS], "cDPD")
    return fin(t)


def ex4_lmax():
    t = debut()
    g = graphe_dpd(t)
    g.bande(490, 570, "cVert!20")
    etiq(t, g.X(574), g.Y(F(45, 100)), r"vert : de $490$ à $570$ nm", ancre="west", coul="cVert!70!black", police=PETIT, fond=g)
    pointille(t, g.P(EX4_BANDE[0], EX4_A[3]), g.P(EX4_BANDE[0], 0), VERT)
    etiq(t, g.X(EX4_BANDE[0]) + 0.05, g.Y(F(58, 100)), r"$\lambda_{\max} = 515$ nm", ancre="south west", coul=VERT, police=PETIT, fond=g)
    etiq(t, g.X(745), g.Y(F(26, 100)), r"couleur perçue :\\magenta (rose)", ancre="east", coul="cMagenta", police=PETIT, fond=g, extra=", align=right")
    courbe(t, [g.P(l, spectre_dpd(l)) for l in LAMBDAS], "cDPD")
    point(t, *g.P(EX4_BANDE[0], EX4_A[3]), VERT)
    return fin(t)


def graphe_chlore(t):
    return Graphe(t, 3, F(9, 10), 7.2, 3.6, F(1, 4), F(5, 100), F(1, 2), F(1, 10), r"$c$ (mg/L)", r"$A$", xd=1, yd=1)


def ex4_droite():
    t = debut()
    g = graphe_chlore(t)
    etiq(t, g.X(F(1, 10)), g.Y(F(80, 100)), r"$A = k\,c$, avec $k = 0{,}280$ L/mg", ancre="west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(0, 0), g.P(3, 3 * EX4_K)], VERT, 1.1)
    etalons(t, g, EX4_ETALONS, EX4_A, "cDPD")
    return fin(t)


def ex4_libre():
    t = debut()
    g = graphe_chlore(t)
    g.bande(EX4_LIBRE[0], EX4_LIBRE[1], "cChloreLibre!14")
    etiq(t, g.X(sum(EX4_LIBRE) / 2), g.Y(F(84, 100)), r"autorisé : de $0{,}4$ à $1{,}4$ mg/L", ancre="center", coul="cChloreLibre!80!black", police=PETIT,
         fond=g)
    pointille(t, g.P(0, EX4_A1), g.P(EX4_C_LIBRE, EX4_A1), VERT)
    pointille(t, g.P(EX4_C_LIBRE, EX4_A1), g.P(EX4_C_LIBRE, 0), VERT)
    etiq(t, g.X(EX4_C_LIBRE) + 0.12, g.Y(EX4_A1) - 0.1, r"chlore libre : $0{,}85$ mg/L", ancre="north west", coul=VERT, police=PETIT, fond=g)
    courbe(t, [g.P(0, 0), g.P(3, 3 * EX4_K)], "cDPD", 1.1)
    point(t, *g.P(EX4_C_LIBRE, EX4_A1), VERT)
    return fin(t)


BARRES4 = dict(k=2.2, x=(1.3, 3.6, 5.9), w=1.2, largeur=7.0)


def ex4_combine():
    t = debut()
    k, (x1, x2, x3), w = BARRES4["k"], BARRES4["x"], BARRES4["w"]
    axe_barres(t, F(16, 10), F(2, 10), k, r"$c$ (mg/L)", 1, BARRES4["largeur"])
    barre(t, x1, w, EX4_C_LIBRE, k, "cChloreLibre!60")
    barre(t, x2, w, EX4_C_COMBINE, k, "cChloreCombine!60")
    barre(t, x3, w, EX4_C_LIBRE, k, "cChloreLibre!60")
    barre(t, x3, w, EX4_C_COMBINE, k, "cChloreCombine!60", bas=EX4_C_LIBRE)
    for v in EX4_LIBRE:
        trait(t, (x1 - w / 2 - 0.15, float(v) * k), (x1 + w / 2 + 0.15, float(v) * k), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    trait(t, (x2 - w / 2 - 0.15, float(EX4_COMBINE_MAX) * k), (x2 + w / 2 + 0.15, float(EX4_COMBINE_MAX) * k), "cSeuil", 1.0, ", dash pattern=on 4pt off 2pt")
    etiq(t, x1 + w / 2 + 0.2, float(EX4_LIBRE[1]) * k, r"$1{,}4$", ancre="west", coul="cSeuil!80!black", police=PETIT)
    etiq(t, x1 + w / 2 + 0.2, float(EX4_LIBRE[0]) * k, r"$0{,}4$", ancre="west", coul="cSeuil!80!black", police=PETIT)
    etiq(t, x2 + w / 2 + 0.2, float(EX4_COMBINE_MAX) * k, r"$0{,}6$", ancre="west", coul="cSeuil!80!black", police=PETIT)
    etiq(t, x1, float(EX4_C_LIBRE) * k + 0.06, r"$0{,}85$", ancre="south", police=PETIT)
    etiq(t, x2, float(EX4_C_COMBINE) * k + 0.06, r"$0{,}70$", ancre="south", coul=VERT, police=PETIT)
    etiq(t, x3, float(EX4_C_TOTAL) * k + 0.06, r"$1{,}55$", ancre="south", police=PETIT)
    etiq(t, x1, -0.12, "libre", ancre="north", police=PETIT)
    etiq(t, x2, -0.12, "combiné", ancre="north", police=PETIT)
    etiq(t, x3, -0.12, "total", ancre="north", police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Loi de Beer-Lambert};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Les bonbons bleus à la spiruline", r"La vitamine B2 d’une ampoule buvable", r"Les nitrites du bassin aux carpes koï",
              r"Type bac : le chlore d’une piscine"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0, lx, ly = 6.9, 3.45, 1.6, 0.85
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0 + lx},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({x0},{y0}) -- ({x0},{y0 + ly});")
    courbe(t, [(x0 + (l - 400) / 350 * lx, y0 + gauss(l, EX1_SPIR, 1) * ly) for l in LAMBDAS], "cSpiruline", 1.2)
    return fin(t)


FIGURES = {
    "spectres-des-bonbons-bleu-et-vert": ex1_enonce(),
    "longueur-d-onde-absorbee-par-la-spiruline": ex1_lmax(),
    "cercle-chromatique-du-bonbon-bleu": ex1_cercle(),
    "spectre-du-bonbon-vert": ex1_vert(),
    "spiruline-des-deux-bonbons-a-620-nm": ex1_rapport(),
    "mesure-au-spectrophotometre": ex2_enonce(),
    "concentration-annoncee-par-la-notice": ex2_notice(),
    "absorbance-trop-grande-sans-dilution": ex2_dilution(),
    "droite-de-beer-lambert-de-la-vitamine-b2": ex2_droite(),
    "masse-de-vitamine-b2-dans-l-ampoule": ex2_masse(),
    "gamme-de-nitrites-et-eau-du-bassin": ex3_enonce(),
    "preparer-un-etalon-par-dilution": ex3_dilution(),
    "droite-d-etalonnage-des-nitrites": ex3_droite(),
    "nitrites-du-bassin-sur-la-droite": ex3_bassin(),
    "nitrites-apres-le-renouvellement": ex3_renouvellement(),
    "spectre-de-la-solution-rose": ex4_enonce(),
    "choix-de-la-longueur-d-onde-515-nm": ex4_lmax(),
    "droite-d-etalonnage-du-chlore": ex4_droite(),
    "chlore-libre-de-la-piscine": ex4_libre(),
    "chlore-libre-et-chlore-combine": ex4_combine(),
    "carte-exercices-beer-lambert": carte(),
}
