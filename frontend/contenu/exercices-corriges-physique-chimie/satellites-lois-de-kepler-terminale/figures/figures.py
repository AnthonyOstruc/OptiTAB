# -*- coding: utf-8 -*-
"""Figures de la page « Satellites et lois de Kepler : exercices corrigés (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/satellites-lois-de-kepler-terminale --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et relit les dessins : astres et orbites à
l'échelle, forces et vitesses depuis le satellite, positions heure par heure
sur l'orbite elliptique tirées de l'équation de Kepler, aires balayées égales,
points du graphique T² = f(r³) et barres proportionnelles aux valeurs.

La page a 4 exercices : ex1_* (le satellite Sentinel-2), ex2_* (les satellites
d'Uranus), ex3_* (l'orbite Molniya) et ex4_* (type bac : la sonde Dawn autour
de Cérès).
"""
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
import math

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAND = r"\otRegular\fontsize{12}{14}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cTerre}{HTML}{C6DDF2}
\definecolor{cTerreBord}{HTML}{3B78B5}
\definecolor{cOrbite}{HTML}{5D6B7E}
\definecolor{cUranus}{HTML}{CBEFF2}
\definecolor{cUranusBord}{HTML}{4E9FAA}
\definecolor{cCeres}{HTML}{DDD8CF}
\definecolor{cCeresBord}{HTML}{7D766C}
\definecolor{cForce}{HTML}{C8372D}
\definecolor{cVit}{HTML}{D9822B}
\definecolor{cAcc}{HTML}{7B4FB3}
\definecolor{cAire}{HTML}{2F7FC1}
\definecolor{cGlace}{HTML}{A9D3F0}
\definecolor{cRoche}{HTML}{9C7B5B}
"""


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G_N = F(667, 100) / 10 ** 11              # N·m²/kg², constante de gravitation
M_T = F(597, 100) * 10 ** 24              # kg, masse de la Terre
R_T = F(6370)                             # km, rayon de la Terre
GM_T = G_N * M_T                          # 3,98199 × 10¹⁴ m³/s²


def racine(x):
    """Racine carrée à 50 chiffres (Decimal), rendue en float."""
    x = F(x)
    return float(Decimal(x.numerator).sqrt() / Decimal(x.denominator).sqrt())


PI = math.pi

# Exercice 1 : le satellite Sentinel-2
EX1_M = F(1140)                           # kg
EX1_H = F(786)                            # km, altitude de l'orbite
EX1_R = R_T + EX1_H                       # 7 156 km
EX1_F = GM_T * EX1_M / (EX1_R * 1000) ** 2    # ≈ 8,86 × 10³ N
EX1_A = GM_T / (EX1_R * 1000) ** 2        # ≈ 7,78 m/s²
EX1_G0 = GM_T / (R_T * 1000) ** 2         # ≈ 9,81 m/s² au sol
EX1_V = racine(GM_T / (EX1_R * 1000))     # ≈ 7,46 × 10³ m/s
EX1_T = 2 * PI * float(EX1_R * 1000) / EX1_V   # ≈ 6,03 × 10³ s
EX1_JOUR = F(86400)                       # s

# Exercice 2 : les satellites d'Uranus (rayon de l'orbite en 10³ km, période en jours)
EX2_SAT = (("Miranda", F(1299, 10), F(1413, 1000)), ("Ariel", F(1909, 10), F(2520, 1000)), ("Umbriel", F(2660, 10), F(4144, 1000)),
           ("Titania", F(4363, 10), F(8706, 1000)), ("Obéron", F(5835, 10), F(1346, 100)))
EX2_RU = F(25559)                         # km, rayon d'Uranus
EX2_K = F(680, 100) / 10 ** 15            # s²/m³, T²/r³ retenu (Miranda)
EX2_MU = 4 * PI ** 2 / float(G_N * EX2_K)  # ≈ 8,70 × 10²⁵ kg
EX2_RPUCK = F(8600, 100)                  # 10³ km
EX2_TPUCK = racine(EX2_K * (EX2_RPUCK * 10 ** 6) ** 3)   # ≈ 6,58 × 10⁴ s ≈ 18,3 h


def k2(r, t):
    """T²/r³ en s²/m³ (r en 10³ km, T en jours)."""
    return (t * 86400) ** 2 / (r * 10 ** 6) ** 3


# Exercice 3 : l'orbite Molniya
EX3_HP, EX3_HA = F(600), F(39700)         # km, altitudes du périgée et de l'apogée
EX3_RP, EX3_RA = R_T + EX3_HP, R_T + EX3_HA   # 6 970 km et 46 070 km
EX3_A = (EX3_RP + EX3_RA) / 2             # 26 520 km
EX3_C = EX3_A - EX3_RP                    # 19 550 km, distance du centre de l'ellipse au foyer
EX3_B = racine(EX3_RP * EX3_RA)           # ≈ 17 919 km, demi-petit axe
EX3_E = float(EX3_C / EX3_A)              # excentricité ≈ 0,737
EX3_T = 2 * PI * racine((EX3_A * 1000) ** 3 / GM_T)   # ≈ 4,30 × 10⁴ s ≈ 11,9 h
EX3_VP = F(996, 100)                      # km/s, vitesse au périgée (donnée)
EX3_VA = EX3_VP * EX3_RP / EX3_RA         # ≈ 1,51 km/s

# Exercice 4 : la sonde Dawn autour de Cérès
EX4_RC = F(470)                           # km, rayon de Cérès
EX4_H1, EX4_H2 = F(1470), F(385)          # km, altitudes des deux orbites
EX4_T1 = F(190, 10)                       # h, période sur l'orbite 1
EX4_R1, EX4_R2 = EX4_RC + EX4_H1, EX4_RC + EX4_H2   # 1 940 km et 855 km
EX4_MC = 4 * PI ** 2 * float(EX4_R1 * 1000) ** 3 / float(G_N * (EX4_T1 * 3600) ** 2)   # ≈ 9,24 × 10²⁰ kg
EX4_RHO = EX4_MC / (4 / 3 * PI * float(EX4_RC * 1000) ** 3)   # ≈ 2,12 × 10³ kg/m³
EX4_GLACE, EX4_ROCHE = F(920), F(3300)    # kg/m³
EX4_T2 = float(EX4_T1) * racine((EX4_R2 / EX4_R1) ** 3)   # ≈ 5,56 h
EX4_V1 = 2 * PI * float(EX4_R1 * 1000) / float(EX4_T1 * 3600)   # ≈ 178 m/s
EX4_V2 = 2 * PI * float(EX4_R2 * 1000) / (EX4_T2 * 3600)        # ≈ 268 m/s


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


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


FLECHE = "-{Stealth[length=2.2mm, width=1.8mm]}"
PETITE = "-{Stealth[length=1.6mm, width=1.4mm]}"
DOUBLE = "{Stealth[length=1.6mm, width=1.4mm]}-{Stealth[length=1.6mm, width=1.4mm]}"
BARRES = "{Bar[width=2mm]}-{Bar[width=2mm]}"


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9, pointe=FLECHE):
    t.append(rf"\draw[{coul}, line width={epais}pt, {pointe}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def renvoi(t, a, b, texte, ancre, coul=GRIS, police=PETIT, texte_coul="otInk"):
    """Trait de rappel de a (le texte) vers b (l'objet désigné), terminé par un point."""
    trait(t, a, b, coul, 0.6)
    t.append(rf"\fill[{coul}] ({f2(b[0])},{f2(b[1])}) circle (0.04);")
    etiq(t, a[0], a[1], texte, ancre=ancre, coul=texte_coul, police=police)


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def point(t, x, y, coul, r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def cote(t, a, b, texte, coul=GRIS, ancre="south", dx=0.0, dy=0.06, police=PETIT, pointes=DOUBLE, texte_coul="otInk"):
    t.append(rf"\draw[{coul}, line width=0.6pt, {pointes}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=texte_coul, police=police)


def cercle(t, x, y, r, coul="cOrbite", epais=1.0, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def astre(t, x, y, r, fond, bord):
    t.append(rf"\draw[{bord}, line width=0.8pt, fill={fond}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def ellipse(t, x, y, a, b, coul="cOrbite", epais=1.0, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(x)},{f2(y)}) ellipse ({f2(a)} and {f2(b)});")


def sens(t, x, y, r, a1, a2, coul="cOrbite"):
    """Sens de parcours : arc fléché du cercle de centre (x, y) et de rayon r, de a1 à a2 degrés."""
    p = (x + r * math.cos(math.radians(a1)), y + r * math.sin(math.radians(a1)))
    t.append(rf"\draw[{coul}, line width=1.0pt, {FLECHE}] ({f2(p[0])},{f2(p[1])}) arc[start angle={a1}, end angle={a2}, radius={f2(r)}];")


def sur_cercle(x, y, r, angle):
    return (x + r * math.cos(math.radians(angle)), y + r * math.sin(math.radians(angle)))


def tangente(angle, l):
    """Vecteur de longueur l tangent au cercle, dans le sens trigonométrique, au point d'angle donné."""
    return (-l * math.sin(math.radians(angle)), l * math.cos(math.radians(angle)))


def angle_droit(t, p, u, w, s=0.16, coul="otInk!70"):
    """Marque d'angle droit en p, entre les directions unitaires u et w."""
    a = (p[0] + s * u[0], p[1] + s * u[1])
    b = (a[0] + s * w[0], a[1] + s * w[1])
    c = (p[0] + s * w[0], p[1] + s * w[1])
    t.append(rf"\draw[{coul}, line width=0.6pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])}) -- ({f2(c[0])},{f2(c[1])});")


def echelle(t, x, y, longueur, texte):
    """Barre d'échelle : longueur en cm, texte dessous."""
    t.append(rf"\draw[otInk, line width=0.8pt, {BARRES}] ({f2(x)},{f2(y)}) -- ({f2(x + longueur)},{f2(y)});")
    etiq(t, x + longueur / 2, y - 0.12, texte, ancre="north", coul=GRIS, police=PETIT)


class Graphe:
    """Repère de x0 à x1 (lx cm) et de y0 à y1 (ly cm), coin bas gauche en (0, 0) ; quadrillage,
    graduations écrites sous le cadre et à gauche."""
    def __init__(self, t, x0, x1, y0, y1, lx, ly, xpas, ypas, xgrad, xd, xnom, ynom, ygrad=None, yd=0):
        """Sans quadrillage : une petite graduation sur chaque axe tous les xpas et ypas."""
        self.t, self.x0, self.x1, self.y0, self.y1 = t, F(x0), F(x1), F(y0), F(y1)
        self.sx, self.sy = lx / float(self.x1 - self.x0), ly / float(self.y1 - self.y0)
        self.lx, self.ly = lx, ly
        k = 0
        while self.x0 + k * xpas <= self.x1:
            x = self.X(self.x0 + k * xpas)
            t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x)},0) -- ({f2(x)},0.1);")
            k += 1
        k = 0
        while self.y0 + k * ypas <= self.y1:
            y = self.Y(self.y0 + k * ypas)
            t.append(rf"\draw[otMuted, line width=0.6pt] (0,{f2(y)}) -- (0.1,{f2(y)});")
            k += 1
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- ({f2(lx + 0.35)},0);")
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,0) -- (0,{f2(ly + 0.35)});")
        k = 0
        while self.x0 + k * xgrad <= self.x1:
            etiq(t, self.X(self.x0 + k * xgrad), -0.08, grad(self.x0 + k * xgrad, xd), ancre="north", coul=GRIS, police=PETIT)
            k += 1
        if ygrad:
            k = 0
            while self.y0 + k * ygrad <= self.y1:
                etiq(t, -0.08, self.Y(self.y0 + k * ygrad), grad(self.y0 + k * ygrad, yd), ancre="east", coul=GRIS, police=PETIT)
                k += 1
        etiq(t, lx + 0.42, 0, xnom, ancre="west", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - float(self.x0)) * self.sx

    def Y(self, w):
        return (float(w) - float(self.y0)) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


def barre(t, x, y0, h, larg, coul, bord="otInk!70"):
    """Barre verticale de hauteur h (cm), posée en (x, y0), de largeur larg."""
    if h > 0:
        rect(t, (x - larg / 2, y0), (x + larg / 2, y0 + h), coul, bord=bord, epais=0.6)


# ---------------------------------------------------------------------------
# Exercice 1 : le satellite Sentinel-2
# ---------------------------------------------------------------------------
K1 = 2.6 / 6370                           # cm de dessin par km : la Terre a 2,6 cm de rayon
AS1 = 40                                  # angle (degrés) du satellite S sur son orbite
KF1 = 1 / 5000                            # cm par newton
KA1 = 0.25                                # cm par m/s²
KV1 = 0.25e-3                             # cm par m/s


def base1(t):
    """La Terre et l'orbite circulaire à l'échelle ; le satellite S ; le sens de parcours."""
    rt, r = float(R_T) * K1, float(EX1_R) * K1
    astre(t, 0, 0, rt, "cTerre", "cTerreBord")
    cercle(t, 0, 0, r)
    sens(t, 0, 0, r, 118, 146)
    point(t, 0, 0, "otInk", 0.05)
    etiq(t, 0.06, -0.06, "O", ancre="north west", police=PETIT)
    etiq(t, -0.9, -1.15, "Terre", coul="cTerreBord", police=TXT)
    s = sur_cercle(0, 0, r, AS1)
    point(t, s[0], s[1], NAVY, 0.08)
    etiq(t, s[0] + 0.14, s[1] + 0.1, "S", ancre="south west", coul=NAVY, police=TXT)
    return rt, r, s


def ex1_enonce():
    t = debut()
    rt, r, s = base1(t)
    cote(t, (0, 0), (-rt, 0), r"$R_T$", dy=0.06)
    m_ = sur_cercle(0, 0, (rt + r) / 2, -40)
    a_, b_ = sur_cercle(0, 0, rt, -40), sur_cercle(0, 0, r, -40)
    t.append(rf"\draw[otInk, line width=0.6pt, {BARRES}] ({f2(a_[0])},{f2(a_[1])}) -- ({f2(b_[0])},{f2(b_[1])});")
    renvoi(t, (3.0, -2.55), m_, r"altitude $h$", "west")
    echelle(t, -3.0, -3.25, 1000 * K1, r"$1\,000$ km")
    return fin(t)


def ex1_force():
    t = debut()
    rt, r, s = base1(t)
    u = (-math.cos(math.radians(AS1)), -math.sin(math.radians(AS1)))
    lf = float(EX1_F) * KF1
    bout = (s[0] + lf * u[0], s[1] + lf * u[1])
    pointille(t, bout, (0, 0))
    fleche(t, s, bout, "cForce", 1.4)
    etiq(t, (s[0] + bout[0]) / 2 + 0.22, (s[1] + bout[1]) / 2 - 0.22, r"$\vec{F}$", ancre="north west", coul="cForce", police=TXT)
    renvoi(t, (3.15, 2.6), sur_cercle(0, 0, r, 60), r"$r = R_T + h = 7\,156$ km", "west")
    etiq(t, -2.9, -3.2, r"$F = \dfrac{G\,M_T\,m}{r^2} \approx 8{,}86 \times 10^{3}$ N", ancre="north west", coul=VERT, police=TXT)
    etiq(t, -2.9, -4.1, "dirigée vers le centre O de la Terre", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


def ex1_frenet():
    t = debut()
    rt, r, s = base1(t)
    un = (-math.cos(math.radians(AS1)), -math.sin(math.radians(AS1)))
    ut = tangente(AS1, 1)
    la = float(EX1_A) * KA1
    fleche(t, s, (s[0] + la * un[0], s[1] + la * un[1]), "cAcc", 1.4)
    fleche(t, s, (s[0] + 0.6 * ut[0], s[1] + 0.6 * ut[1]), "otInk", 0.8, PETITE)
    fleche(t, s, (s[0] + 0.6 * un[0], s[1] + 0.6 * un[1]), "otInk", 0.8, PETITE)
    etiq(t, s[0] + 0.6 * ut[0] + 0.02, s[1] + 0.6 * ut[1] + 0.06, r"$\vec{u}_t$", ancre="south west", police=PETIT)
    renvoi(t, (3.35, 0.9), (s[0] + 0.3 * un[0], s[1] + 0.3 * un[1]), r"$\vec{u}_n$", "west")
    bout = (s[0] + la * un[0], s[1] + la * un[1])
    etiq(t, bout[0] + 0.12, bout[1] - 0.1, r"$\vec{a}$", ancre="north west", coul="cAcc", police=TXT)
    etiq(t, -3.3, -3.35, r"$a = \dfrac{G\,M_T}{r^2} \approx 7{,}78$ m/s², selon $\vec{u}_n$ ; $\dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$", ancre="north west",
         coul=VERT, police=TXT)
    return fin(t)


def ex1_vitesse():
    t = debut()
    rt, r, s = base1(t)
    ut = tangente(AS1, 1)
    un = (-math.cos(math.radians(AS1)), -math.sin(math.radians(AS1)))
    lv = EX1_V * KV1
    bout = (s[0] + lv * ut[0], s[1] + lv * ut[1])
    fleche(t, s, bout, "cVit", 1.4)
    pointille(t, s, (0, 0))
    angle_droit(t, s, un, ut)
    etiq(t, bout[0] - 0.08, bout[1] + 0.02, r"$\vec{v}$", ancre="east", coul="cVit", police=TXT)
    etiq(t, -3.3, -3.35, r"$v = \sqrt{\dfrac{G\,M_T}{r}} \approx 7{,}46 \times 10^{3}$ m/s, tangente à l’orbite", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


KJ1 = 8.4 / 86400                         # cm par seconde : la journée de 24 h mesure 8,4 cm


def ex1_periode():
    t = debut()
    lt = EX1_T * KJ1
    n = int(float(EX1_JOUR) // EX1_T)
    for k in range(n):
        rect(t, (k * lt, 0), ((k + 1) * lt, 0.5), "cOrbite!35" if k % 2 == 0 else "cOrbite!12", bord="cOrbite", epais=0.5)
    rect(t, (n * lt, 0), (float(EX1_JOUR) * KJ1, 0.5), "white", bord="cOrbite", epais=0.5)
    for h in (0, 6, 12, 18, 24):
        x = h * 3600 * KJ1
        trait(t, (x, -0.12), (x, 0), "otMuted", 0.7)
        etiq(t, x, -0.16, "$0$" if h == 0 else f"${h}$ h", ancre="north", coul=GRIS, police=PETIT)
    trait(t, (0, 0), (float(EX1_JOUR) * KJ1, 0), "otMuted", 0.7)
    renvoi(t, (0.2, 1.25), (lt / 2, 0.5), r"un tour : $T \approx 6{,}03 \times 10^{3}$ s, soit environ $100$ min", "south west")
    cote(t, (0, -0.85), (n * lt, -0.85), f"${n}$ tours complets", dy=-0.06, ancre="north")
    etiq(t, 0, -1.65, r"en $24$ h $= 86\,400$ s : $\dfrac{86\,400}{6{,}03 \times 10^{3}} \approx 14{,}3$ tours", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les satellites d'Uranus
# ---------------------------------------------------------------------------
KU1 = 3.45 / 583.5                        # cm par 10³ km : l'orbite d'Obéron a 3,45 cm de rayon
POS2 = (0.70, 0.25, -0.25, -0.75, -1.25)   # ordonnées (cm) des satellites, rangés de haut en bas


def ex2_enonce():
    t = debut()
    astre(t, 0, 0, float(EX2_RU / 1000) * KU1, "cUranus", "cUranusBord")
    for (nom, r, _), y in zip(EX2_SAT, POS2):
        rr = float(r) * KU1
        cercle(t, 0, 0, rr)
        x = math.sqrt(rr ** 2 - y ** 2)
        point(t, x, y, NAVY, 0.06)
        trait(t, (x + 0.08, y), (3.72, y), GRIS, 0.5)
        etiq(t, 3.75, y, nom, ancre="west", coul=NAVY, police=PETIT)
    sens(t, 0, 0, float(EX2_SAT[-1][1]) * KU1, 112, 140)
    etiq(t, 0, -0.42, "Uranus", coul="cUranusBord", police=PETIT)
    echelle(t, -3.45, -3.95, 100 * KU1, r"$100\,000$ km")
    return fin(t)


KU2 = 2.3 / 129.9                         # cm par 10³ km : l'orbite de Miranda a 2,3 cm de rayon


def ex2_miranda():
    t = debut()
    rr = float(EX2_SAT[0][1]) * KU2
    astre(t, 0, 0, float(EX2_RU / 1000) * KU2, "cUranus", "cUranusBord")
    cercle(t, 0, 0, rr)
    sens(t, 0, 0, rr, 100, 128)
    m_ = sur_cercle(0, 0, rr, 35)
    point(t, m_[0], m_[1], NAVY, 0.07)
    etiq(t, m_[0] + 0.1, m_[1] + 0.08, "Miranda", ancre="south west", coul=NAVY, police=PETIT)
    cote(t, (0, 0), (0, -rr), "$r$", ancre="west", dx=0.06, dy=-0.3)
    etiq(t, 0, 0.62, "Uranus", coul="cUranusBord", police=PETIT)
    etiq(t, 2.75, 0.75, r"$r = 1{,}299 \times 10^{8}$ m", ancre="west", police=PETIT)
    etiq(t, 2.75, 0.25, r"$T = 1{,}221 \times 10^{5}$ s", ancre="west", police=PETIT)
    etiq(t, 2.75, -0.4, r"$\dfrac{T^2}{r^3} \approx 6{,}80 \times 10^{-15}$ s²/m³", ancre="west", coul=VERT, police=TXT)
    return fin(t)


KP2 = F(680, 1000)                        # pente du graphique : 10¹¹ s² par 10²⁵ m³


def ex2_graphe():
    t = debut()
    g = Graphe(t, 0, 20, 0, 14, 6.6, 4.62, 2, 2, 4, 0, r"$r^3$ ($10^{25}$ m³)", r"$T^2$ ($10^{11}$ s²)", ygrad=2)
    fin_ = g.P(20, 20 * KP2)
    t.append(rf"\draw[{VERT}, line width=1.2pt] (0,0) -- ({f2(fin_[0])},{f2(fin_[1])});")
    for nom, r, tj in EX2_SAT:
        x = float((r * 10 ** 6) ** 3 / 10 ** 25)
        y = float((tj * 86400) ** 2 / 10 ** 11)
        point(t, g.X(x), g.Y(y), NAVY, 0.07)
    xo, yo = (float((EX2_SAT[4][1] * 10 ** 6) ** 3 / 10 ** 25), float((EX2_SAT[4][2] * 86400) ** 2 / 10 ** 11))
    xt, yt = (float((EX2_SAT[3][1] * 10 ** 6) ** 3 / 10 ** 25), float((EX2_SAT[3][2] * 86400) ** 2 / 10 ** 11))
    etiq(t, g.X(xo) - 0.1, g.Y(yo) + 0.12, "Obéron", ancre="south east", coul=NAVY, police=PETIT)
    etiq(t, g.X(xt) - 0.12, g.Y(yt) + 0.1, "Titania", ancre="south east", coul=NAVY, police=PETIT)
    renvoi(t, (0.3, 3.55), g.P(1.0, 0.75), "Miranda, Ariel, Umbriel", "south west")
    etiq(t, 3.4, 1.1, r"droite passant par l’origine :", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 3.4, 0.55, r"$\dfrac{T^2}{r^3} \approx 6{,}8 \times 10^{-15}$ s²/m³", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


KM2 = 0.45                                # cm par 10²⁵ kg


def ex2_masse():
    t = debut()
    ht, hu = float(M_T) / 1e25 * KM2, EX2_MU / 1e25 * KM2
    barre(t, 1.2, 0, ht, 1.0, "cTerre", bord="cTerreBord")
    barre(t, 3.6, 0, hu, 1.0, "cUranus", bord="cUranusBord")
    trait(t, (0.3, 0), (4.5, 0), "otMuted", 0.7)
    etiq(t, 1.2, -0.08, "Terre", ancre="north", police=PETIT)
    etiq(t, 3.6, -0.08, "Uranus", ancre="north", police=PETIT)
    etiq(t, 1.2, ht + 0.06, r"$5{,}97 \times 10^{24}$ kg", ancre="south", police=PETIT)
    etiq(t, 3.6, hu + 0.06, r"$M_U \approx 8{,}70 \times 10^{25}$ kg", ancre="south", coul=VERT, police=PETIT)
    etiq(t, 4.6, 2.3, r"$M_U = \dfrac{4\pi^2}{G \times 6{,}80 \times 10^{-15}}$", ancre="west", police=TXT)
    etiq(t, 4.6, 1.2, r"environ $14{,}6$ fois", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 4.6, 0.8, "la masse de la Terre", ancre="west", coul=VERT, police=PETIT)
    return fin(t)


KU3 = 2.7 / 129.9                         # cm par 10³ km : l'orbite de Miranda a 2,7 cm de rayon


def ex2_puck():
    t = debut()
    rm, rp = float(EX2_SAT[0][1]) * KU3, float(EX2_RPUCK) * KU3
    astre(t, 0, 0, float(EX2_RU / 1000) * KU3, "cUranus", "cUranusBord")
    cercle(t, 0, 0, rm)
    cercle(t, 0, 0, rp)
    sens(t, 0, 0, rm, 120, 148)
    pm, pp = sur_cercle(0, 0, rm, 20), sur_cercle(0, 0, rp, 50)
    point(t, pm[0], pm[1], NAVY, 0.07)
    point(t, pp[0], pp[1], NAVY, 0.07)
    renvoi(t, (2.75, 2.35), pp, "Puck", "west", texte_coul=NAVY)
    renvoi(t, (3.0, 1.2), pm, "Miranda", "west", texte_coul=NAVY)
    etiq(t, 0, -0.85, "Uranus", coul="cUranusBord", police=PETIT)
    etiq(t, -rm, -rm - 0.2, r"Puck : $T \approx 18{,}3$ h", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, -rm, -rm - 0.65, r"Miranda : $T = 1{,}413$ jour, soit environ $33{,}9$ h", ancre="north west", police=PETIT)
    etiq(t, -rm, -rm - 1.1, "plus proche d’Uranus, Puck a une période plus courte", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'orbite Molniya
# ---------------------------------------------------------------------------
def kepler(t_h):
    """Anomalie excentrique E à l'instant t_h (heures après le périgée) : E − e sin E = 2π t / T."""
    m_ = 2 * PI * t_h * 3600 / EX3_T
    e_ = m_
    for _ in range(60):
        e_ -= (e_ - EX3_E * math.sin(e_) - m_) / (1 - EX3_E * math.cos(e_))
    return e_


def pos3(t_h, k):
    """Position (cm), centre de l'ellipse en (0, 0), périgée à gauche, sens trigonométrique."""
    e_ = kepler(t_h)
    return (-float(EX3_A) * k * math.cos(e_), -EX3_B * k * math.sin(e_))


K3 = 7.4 / 53040                          # cm par km : le grand axe mesure 7,4 cm


def base3(t, k=K3, satellite=True, lettres=True):
    a, b, c = float(EX3_A) * k, EX3_B * k, float(EX3_C) * k
    ellipse(t, 0, 0, a, b)
    astre(t, -c, 0, float(R_T) * k, "cTerre", "cTerreBord")
    point(t, -c, 0, "otInk", 0.04)
    if lettres:
        etiq(t, -c, -0.3, "Terre", coul="cTerreBord", police=PETIT)
        etiq(t, -a - 0.1, 0, "P", ancre="east", coul=NAVY, police=TXT)
        etiq(t, a + 0.1, 0, "A", ancre="west", coul=NAVY, police=TXT)
    q = [pos3(8 + 0.1 * i, k) for i in range(11)]
    t.append(rf"\draw[cOrbite, line width=1.0pt, {FLECHE}] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in q) + "};")
    if satellite:
        s = pos3(3, k)
        point(t, s[0], s[1], NAVY, 0.08)
        etiq(t, s[0] + 0.1, s[1] - 0.12, "S", ancre="north west", coul=NAVY, police=TXT)
    return a, b, c


def ex3_enonce():
    t = debut()
    a, b, c = base3(t)
    echelle(t, -a, -b - 0.55, 10000 * K3, r"$10\,000$ km")
    return fin(t)


def ex3_foyer():
    t = debut()
    a, b, c = base3(t, satellite=False)
    point(t, c, 0, "otInk", 0.05)
    etiq(t, c, 0.12, "O′", ancre="south", police=PETIT)
    point(t, 0, 0, "otInk", 0.05)
    etiq(t, 0, 0.12, "C", ancre="south", police=PETIT)
    etiq(t, -c + 0.08, 0.1, "O", ancre="south west", police=PETIT)
    pointille(t, (-a, 0), (a, 0))
    for x in (-a, a):
        pointille(t, (x, -0.05), (x, -b - 1.25))
    pointille(t, (-c, -float(R_T) * K3), (-c, -b - 0.45))
    cote(t, (-a, -b - 0.45), (-c, -b - 0.45), r"$r_P = 6\,970$ km", ancre="north west", dx=-(a - c) / 2 + 0.05, dy=-0.06)
    cote(t, (-c, -b - 0.45), (a, -b - 0.45), r"$r_A = 46\,070$ km", ancre="north", dy=-0.06)
    cote(t, (-a, -b - 1.2), (a, -b - 1.2), r"$2a = r_P + r_A = 53\,040$ km", ancre="north", dy=-0.06)
    etiq(t, 0, b + 0.12, r"$a = 26\,520$ km", ancre="south", coul=VERT, police=TXT)
    return fin(t)


K3B = 5.6 / 53040                         # cm par km : le grand axe mesure 5,6 cm


def ex3_periode():
    t = debut()
    a, b, c = base3(t, K3B, satellite=False)
    cercle(t, -c, 0, a, "cOrbite", 0.9, ", dash pattern=on 3pt off 2pt")
    etiq(t, -c - a, -a - 0.15, r"pointillés : orbite circulaire de rayon $a$, centrée sur la Terre", ancre="north west", coul=GRIS, police=PETIT)
    etiq(t, -c - a, -a - 0.65, r"même $a$, même période : $T \approx 4{,}30 \times 10^{4}$ s, soit environ $11{,}9$ h", ancre="north west", coul=VERT,
         police=PETIT)
    return fin(t)


def secteur(t, k, t0, t1):
    """Aire balayée par le rayon Terre–satellite entre t0 et t1 heures."""
    c = float(EX3_C) * k
    pts = [(-c, 0)] + [pos3(t0 + (t1 - t0) * i / 40, k) for i in range(41)]
    t.append(r"\fill[cAire, fill opacity=0.35] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + " -- cycle;")
    return pts


def ex3_aires():
    t = debut()
    a, b, c = base3(t, satellite=False, lettres=False)
    secteur(t, K3, 0, 1)
    secteur(t, K3, 6, 7)
    for h in range(12):
        x, y = pos3(h, K3)
        point(t, x, y, NAVY, 0.06)
        ex, ey = x / a ** 2, y / b ** 2                 # normale extérieure à l'ellipse
        n = math.hypot(ex, ey)
        etiq(t, x + 0.28 * ex / n, y + 0.28 * ey / n, f"${h}$ h", coul=NAVY, police=PETIT)
    p1, p2 = pos3(0.5, K3), pos3(6.5, K3)
    renvoi(t, (-a, -b - 0.45), ((-c + p1[0]) / 2, p1[1] / 2), "balayée de 0 à 1 h", "north west")
    renvoi(t, (1.0, -b - 0.45), (-c + 0.7 * (p2[0] + c), 0.7 * p2[1]), "balayée de 6 à 7 h", "north west")
    etiq(t, -a, -b - 1.05, "mêmes durées, aires égales :", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, -a, -b - 1.45, "rapide près de la Terre, lent loin d’elle", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


KV3 = 0.22                                # cm par km/s


def ex3_vitesses():
    t = debut()
    a, b, c = base3(t, satellite=False)
    lp, la = float(EX3_VP) * KV3, float(EX3_VA) * KV3
    fleche(t, (-a, 0), (-a, -lp), "cVit", 1.4)
    fleche(t, (a, 0), (a, la), "cVit", 1.4)
    pointille(t, (-c, 0), (a, 0))
    angle_droit(t, (a, 0), (-1, 0), (0, 1))
    etiq(t, -a - 0.1, -lp + 0.1, r"$\vec{v}_P$", ancre="east", coul="cVit", police=TXT)
    etiq(t, a + 0.1, la + 0.2, r"$\vec{v}_A$", ancre="west", coul="cVit", police=TXT)
    etiq(t, -a + 0.15, -b - 0.45, r"$v_P = 9{,}96$ km/s", ancre="north west", coul="cVit", police=PETIT)
    etiq(t, a - 0.15, -b - 0.45, r"$v_A \approx 1{,}51$ km/s", ancre="north east", coul=VERT, police=PETIT)
    etiq(t, 0, -b - 1.0, r"$r_P\,v_P = r_A\,v_A$ : $v_A = 9{,}96 \times \dfrac{6\,970}{46\,070}$", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la sonde Dawn autour de Cérès
# ---------------------------------------------------------------------------
K4 = 3.2 / 1940                           # cm par km : l'orbite 1 a 3,2 cm de rayon
AD4 = 35                                  # angle (degrés) de Dawn sur l'orbite 1


def base4(t, orbite2=True):
    rc, r1, r2 = float(EX4_RC) * K4, float(EX4_R1) * K4, float(EX4_R2) * K4
    astre(t, 0, 0, rc, "cCeres", "cCeresBord")
    cercle(t, 0, 0, r1)
    if orbite2:
        cercle(t, 0, 0, r2, "cOrbite", 0.9, ", dash pattern=on 3pt off 2pt")
    sens(t, 0, 0, r1, 118, 146)
    point(t, 0, 0, "otInk", 0.04)
    return rc, r1, r2


def ex4_enonce():
    t = debut()
    rc, r1, r2 = base4(t)
    d = sur_cercle(0, 0, r1, AD4)
    point(t, d[0], d[1], NAVY, 0.08)
    etiq(t, d[0] + 0.12, d[1] + 0.08, "Dawn", ancre="south west", coul=NAVY, police=PETIT)
    cote(t, (0, 0), (0, rc), "$R_C$", ancre="west", dx=0.05, dy=0.0)
    cote(t, (-rc, 0), (-r1, 0), "$h_1$", ancre="south", dx=0.25, dy=0.06)
    a_, b_ = sur_cercle(0, 0, rc, 225), sur_cercle(0, 0, r2, 225)
    t.append(rf"\draw[otInk, line width=0.6pt, {BARRES}] ({f2(a_[0])},{f2(a_[1])}) -- ({f2(b_[0])},{f2(b_[1])});")
    renvoi(t, (-3.2, -2.9), sur_cercle(0, 0, (rc + r2) / 2, 225), "$h_2$", "east")
    renvoi(t, (2.9, -2.3), sur_cercle(0, 0, r2, -40), "orbite 2", "west")
    renvoi(t, (2.9, -2.9), sur_cercle(0, 0, r1, -55), "orbite 1", "west")
    etiq(t, 0, -0.35, "Cérès", coul="cCeresBord", police=PETIT)
    echelle(t, -3.2, -3.55, 500 * K4, r"$500$ km")
    return fin(t)


def ex4_forces():
    t = debut()
    rc, r1, r2 = base4(t, orbite2=False)
    d = sur_cercle(0, 0, r1, AD4)
    un = (-math.cos(math.radians(AD4)), -math.sin(math.radians(AD4)))
    ut = tangente(AD4, 1)
    fleche(t, d, (d[0] + 1.5 * un[0], d[1] + 1.5 * un[1]), "cForce", 1.4)
    fleche(t, d, (d[0] + 1.5 * ut[0], d[1] + 1.5 * ut[1]), "cVit", 1.4)
    point(t, d[0], d[1], NAVY, 0.08)
    etiq(t, d[0] + 0.12, d[1] + 0.08, "Dawn", ancre="south west", coul=NAVY, police=PETIT)
    etiq(t, d[0] + 1.5 * un[0] + 0.1, d[1] + 1.5 * un[1] - 0.1, r"$\vec{F}$", ancre="north west", coul="cForce", police=TXT)
    etiq(t, d[0] + 1.5 * ut[0] - 0.08, d[1] + 1.5 * ut[1], r"$\vec{v}$", ancre="east", coul="cVit", police=TXT)
    etiq(t, 0, -0.35, "Cérès", coul="cCeresBord", police=PETIT)
    etiq(t, -3.2, -3.5, r"$\vec{a} = \dfrac{\vec{F}}{m}$ est dirigée vers le centre de Cérès :", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, -3.2, -4.3, r"$a_t = \dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$ : le mouvement est uniforme ;", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, -3.2, -5.1, r"$a_n = \dfrac{v^2}{r} = \dfrac{G\,M_C}{r^2}$", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def ex4_masse():
    t = debut()
    rc, r1, r2 = base4(t, orbite2=False)
    d = sur_cercle(0, 0, r1, AD4)
    point(t, d[0], d[1], NAVY, 0.08)
    etiq(t, d[0] + 0.12, d[1] + 0.08, "Dawn", ancre="south west", coul=NAVY, police=PETIT)
    cote(t, (0, 0), (-r1, 0), r"$r_1 = 1\,940$ km", ancre="south", dx=-0.3, dy=0.06)
    etiq(t, 0, -0.35, "Cérès", coul="cCeresBord", police=PETIT)
    etiq(t, -3.2, -3.45, r"$T_1 = 19{,}0$ h $= 68\,400$ s", ancre="north west", police=PETIT)
    etiq(t, -3.2, -4.0, r"$M_C = \dfrac{4\pi^2\,r_1^3}{G\,T_1^2} \approx 9{,}24 \times 10^{20}$ kg", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


KR4 = 1.0 / 1000                          # cm par kg/m³


def ex4_masse_volumique():
    t = debut()
    for x, rho, fond, bord, nom in ((1.0, EX4_GLACE, "cGlace", "cTerreBord", "glace d’eau"), (3.0, F(2120), "cCeres", "cCeresBord", "Cérès"),
                                    (5.0, EX4_ROCHE, "cRoche!45", "cRoche", "roches")):
        h = float(rho) * KR4
        barre(t, x, 0, h, 1.0, fond, bord=bord)
        etiq(t, x, -0.08, nom, ancre="north", police=PETIT)
    trait(t, (0.2, 0), (5.8, 0), "otMuted", 0.7)
    etiq(t, 1.0, 0.92 + 0.06, r"$920$ kg/m³", ancre="south", police=PETIT)
    etiq(t, 3.0, 2.12 + 0.06, r"$\rho \approx 2{,}12 \times 10^{3}$ kg/m³", ancre="south", coul=VERT, police=PETIT)
    etiq(t, 5.0, 3.3 + 0.06, r"$3\,300$ kg/m³", ancre="south", police=PETIT)
    etiq(t, 0.2, -0.6, "entre la glace et les roches :", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0.2, -1.0, "un mélange de roches et de glace", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


KV4 = 0.006                               # cm par m/s


def ex4_orbite2():
    t = debut()
    rc, r1, r2 = base4(t)
    for r, ang, v, nom in ((r1, AD4, EX4_V1, "1"), (r2, 150, EX4_V2, "2")):
        d = sur_cercle(0, 0, r, ang)
        ut = tangente(ang, 1)
        bout = (d[0] + v * KV4 * ut[0], d[1] + v * KV4 * ut[1])
        fleche(t, d, bout, "cVit", 1.4)
        point(t, d[0], d[1], NAVY, 0.07)
        etiq(t, bout[0] + 0.05, bout[1] + 0.05, rf"$\vec{{v}}_{nom}$", ancre="south west", coul="cVit", police=PETIT) if nom == "1" else \
            etiq(t, bout[0] - 0.05, bout[1] - 0.02, rf"$\vec{{v}}_{nom}$", ancre="north east", coul="cVit", police=PETIT)
    etiq(t, 0, -0.35, "Cérès", coul="cCeresBord", police=PETIT)
    etiq(t, -3.2, -3.45, r"orbite 1 : $T_1 = 19{,}0$ h et $v_1 \approx 178$ m/s", ancre="north west", coul="cVit", police=PETIT)
    etiq(t, -3.2, -3.95, r"orbite 2 : $T_2 \approx 5{,}56$ h et $v_2 \approx 268$ m/s", ancre="north west", coul=VERT, police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Lois de Kepler};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le satellite Sentinel-2", r"Les satellites d’Uranus", r"L’orbite Molniya", r"Type bac : Dawn autour de Cérès"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    k = 1.45 / float(EX3_A)
    a, b, c = float(EX3_A) * k, EX3_B * k, float(EX3_C) * k
    t.append(r"\begin{scope}[shift={(7.15,2.75)}]")
    for t0 in (0, 6):
        pts = [(-c, 0)] + [pos3(t0 + i / 40, k) for i in range(41)]
        t.append(r"\fill[cAire, fill opacity=0.35] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + " -- cycle;")
    ellipse(t, 0, 0, a, b)
    astre(t, -c, 0, float(R_T) * k, "cTerre", "cTerreBord")
    t.append(r"\end{scope}")
    return fin(t)


FIGURES = {
    "orbite-du-satellite-sentinel-2": ex1_enonce(),
    "force-exercee-par-la-terre": ex1_force(),
    "acceleration-dans-le-repere-de-frenet": ex1_frenet(),
    "vitesse-du-satellite": ex1_vitesse(),
    "periode-et-tours-par-jour": ex1_periode(),
    "orbites-des-satellites-d-uranus": ex2_enonce(),
    "troisieme-loi-pour-miranda": ex2_miranda(),
    "t2-en-fonction-de-r3": ex2_graphe(),
    "masse-d-uranus": ex2_masse(),
    "periode-de-puck": ex2_puck(),
    "orbite-molniya": ex3_enonce(),
    "foyer-et-demi-grand-axe": ex3_foyer(),
    "periode-de-l-orbite-elliptique": ex3_periode(),
    "loi-des-aires-heure-par-heure": ex3_aires(),
    "vitesses-au-perigee-et-a-l-apogee": ex3_vitesses(),
    "sonde-dawn-autour-de-ceres": ex4_enonce(),
    "force-et-mouvement-uniforme": ex4_forces(),
    "masse-de-ceres": ex4_masse(),
    "masse-volumique-de-ceres": ex4_masse_volumique(),
    "orbite-la-plus-proche": ex4_orbite2(),
    "carte-exercices-lois-de-kepler": carte(),
}
