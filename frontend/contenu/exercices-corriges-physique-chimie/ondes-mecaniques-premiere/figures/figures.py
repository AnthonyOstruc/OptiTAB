# -*- coding: utf-8 -*-
"""Figures de la page « Ondes mécaniques : exercices corrigés (Première) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/ondes-mecaniques-premiere --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et relit les dessins : position de chaque spire du
ressort recalculée à partir du déplacement d'une onde qui avance à la célérité
v, courbes sinusoïdales tracées point par point avec leur période et leur
longueur d'onde, cotes posées sur les bons points, échelles des fréquences et
des vitesses.

La page a 4 exercices : ex1_* (le ressort-jouet), ex2_* (les camions
vibreurs), ex3_* (la piscine à vagues) et ex4_* (type bac : l'anémomètre à
ultrasons).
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
\definecolor{cRuban}{HTML}{C8372D}
\definecolor{cSol}{HTML}{B8946A}
\definecolor{cOndeSol}{HTML}{8A5A2B}
\definecolor{cAir}{HTML}{2F7FC1}
\definecolor{cEau}{HTML}{8EC3EA}
\definecolor{cVague}{HTML}{1F6FA8}
\definecolor{cPlage}{HTML}{E6CF96}
\definecolor{cUltra}{HTML}{7B4FB3}
\definecolor{cPaire}{HTML}{D9822B}
"""


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
# Exercice 1 : le ressort-jouet
EX1_L = F(60, 10)                       # longueur du ressort étendu (m)
EX1_RUBAN = F(390, 100)                 # ruban rouge, à 3,90 m de la main (m)
EX1_T1, EX1_X1 = F(45, 100), F(125, 100)   # s ; m (centre de la zone serrée, spires déplacées comprises)
EX1_T2, EX1_X2 = F(105, 100), F(305, 100)
EX1_V = (EX1_X2 - EX1_X1) / (EX1_T2 - EX1_T1)     # 3,0 m/s
EX1_TAU = EX1_RUBAN / EX1_V                       # 1,30 s
EX1_D = F(20, 100)                      # durée du geste de la main (s)
EX1_A = F(10, 100)                      # déplacement maximal d'une spire (m)
EX1_PAS = F(10, 100)                    # écart des spires au repos (m)
EX1_K = 1.2                             # cm de dessin par mètre

# Exercice 2 : les camions vibreurs
EX2_DUREE, EX2_N = F(200, 1000), 5      # 5 périodes en 0,200 s
EX2_T = EX2_DUREE / EX2_N               # 0,040 s
EX2_F = 1 / EX2_T                       # 25 Hz
EX2_D, EX2_TAU = F(300), F(600, 1000)   # m ; s
EX2_V = EX2_D / EX2_TAU                 # 500 m/s
EX2_VAIR = F(340)                       # m/s
EX2_LSOL = EX2_V * EX2_T                # 20 m
EX2_LAIR = EX2_VAIR * EX2_T             # 13,6 m
AUDIBLE = (F(20), F(20000))             # Hz

# Exercice 3 : la piscine à vagues
EX3_A = F(30, 100)                      # amplitude (m)
EX3_T = F(40, 10)                       # période (s)
EX3_L = F(12)                           # longueur d'onde (m)
EX3_CRETE = F(30, 10)                   # première crête du profil (m)
EX3_V = EX3_L / EX3_T                   # 3,0 m/s
EX3_PLAGE = F(45)                       # début de la plage (m)
EX3_DT = EX3_PLAGE / EX3_V              # 15 s
EX3_PAIRES = ((F(15), F(21)), (F(30, 10), F(27)))   # nageurs : 6,0 m et 24 m

# Exercice 4 : l'anémomètre à ultrasons
EX4_D = F(200, 1000)                    # 20,0 cm (m)
EX4_DUREE5, EX4_N = F(125), 5           # 5 périodes en 125 µs
EX4_T = EX4_DUREE5 / EX4_N / 10 ** 6    # 25 µs (s)
EX4_F = 1 / EX4_T                       # 40 kHz
EX4_C15, EX4_C25 = F(340), F(346)       # m/s à 15 °C et à 25 °C
EX4_LAMBDA = EX4_C15 * EX4_T            # 8,5 mm (m)
EX4_TAB, EX4_TBA = F(5714, 10) / 10 ** 6, F(6061, 10) / 10 ** 6   # s
EX4_VAB = EX4_D / EX4_TAB               # ≈ 350 m/s
EX4_VBA = EX4_D / EX4_TBA               # ≈ 330 m/s
EX4_U = (F(350) - F(330)) / 2           # 10 m/s (valeurs arrondies, comme dans la page)
EX4_C = (F(350) + F(330)) / 2           # 340 m/s
EX4_U_SIMPLE = F(350) - EX4_C25         # 4 m/s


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


def trait(t, a, b, coul="otInk", epais=0.8, extra=""):
    t.append(rf"\draw[{coul}, line width={epais}pt{extra}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def fleche(t, a, b, coul="otInk", epais=0.9, pointe=FLECHE):
    t.append(rf"\draw[{coul}, line width={epais}pt, {pointe}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def renvoi(t, a, b, texte, ancre, coul=GRIS, police=PETIT):
    """Trait de rappel de a (le texte) vers b (l'objet désigné), terminé par un point."""
    trait(t, a, b, coul, 0.6)
    t.append(rf"\fill[{coul}] ({f2(b[0])},{f2(b[1])}) circle (0.04);")
    etiq(t, a[0], a[1], texte, ancre=ancre, coul="otInk", police=police)


def pointille(t, a, b, coul=GRIS):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")


def rect(t, a, b, coul, bord="otInk!70", epais=0.7):
    t.append(rf"\draw[{bord}, line width={epais}pt, fill={coul}] ({f2(a[0])},{f2(a[1])}) rectangle ({f2(b[0])},{f2(b[1])});")


def point(t, x, y, coul, r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


def courbe(t, pts, coul, epais=1.3):
    t.append(rf"\draw[{coul}, line width={epais}pt, line join=round] plot coordinates {{" + " ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + "};")


def cote(t, a, b, texte, coul=VERT, ancre="south", dx=0.0, dy=0.06, police=TXT):
    t.append(rf"\draw[{coul}, line width=0.6pt, {DOUBLE}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police)


def boite(t, c, w, h, texte, coul, police=TXT):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill={coul}!8, rounded corners=4pt] ({f2(c[0] - w / 2)},{f2(c[1] - h / 2)}) rectangle "
             rf"({f2(c[0] + w / 2)},{f2(c[1] + h / 2)});")
    etiq(t, c[0], c[1], texte, coul="otInk", police=police)


def decale(t, dx, dy):
    t.append(rf"\begin{{scope}}[shift={{({f2(dx)},{f2(dy)})}}]")


def fin_decale(t):
    t.append(r"\end{scope}")


class Graphe:
    """Repère de x0 à x1 (lx cm) et de y0 à y1 (ly cm), coin bas gauche en (0, 0) ; quadrillage,
    axe horizontal à la hauteur y = 0, graduations écrites sous le cadre."""
    def __init__(self, t, x0, x1, y0, y1, lx, ly, xpas, ypas, xgrad, xd, xnom, ynom, ygrad=None, yd=0):
        self.t, self.x0, self.x1, self.y0, self.y1 = t, F(x0), F(x1), F(y0), F(y1)
        self.sx, self.sy = lx / float(self.x1 - self.x0), ly / float(self.y1 - self.y0)
        self.lx, self.ly = lx, ly
        k = 0
        while self.x0 + k * xpas <= self.x1:
            x = self.X(self.x0 + k * xpas)
            t.append(rf"\draw[otRule, line width=0.4pt] ({f2(x)},0) -- ({f2(x)},{f2(ly)});")
            k += 1
        k = 0
        while self.y0 + k * ypas <= self.y1:
            y = self.Y(self.y0 + k * ypas)
            t.append(rf"\draw[otRule, line width=0.4pt] (0,{f2(y)}) -- ({f2(lx)},{f2(y)});")
            k += 1
        ya = self.Y(0) if self.y0 <= 0 <= self.y1 else 0.0
        t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,{f2(ya)}) -- ({f2(lx + 0.35)},{f2(ya)});")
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
        etiq(t, lx + 0.42, ya, xnom, ancre="west", coul=GRIS, police=PETIT)
        etiq(t, 0.1, ly + 0.35, ynom, ancre="west", coul=GRIS, police=PETIT)

    def X(self, v):
        return (float(v) - float(self.x0)) * self.sx

    def Y(self, w):
        return (float(w) - float(self.y0)) * self.sy

    def P(self, v, w):
        return (self.X(v), self.Y(w))


def pas_de(a, b, n):
    return [float(a) + (float(b) - float(a)) * i / n for i in range(n + 1)]


# ---------------------------------------------------------------------------
# Exercice 1 : le ressort-jouet
# ---------------------------------------------------------------------------
def deplacement(x, t):
    """Déplacement (m) de la spire d'abscisse x au repos : la main reproduite avec le retard x / v ;
    geste de la main : A sin²(π u / D) pendant D, vers la table."""
    if t is None:
        return 0.0
    u = float(t) - float(x) / float(EX1_V)
    if u <= 0 or u >= float(EX1_D):
        return 0.0
    return float(EX1_A) * math.sin(math.pi * u / float(EX1_D)) ** 2


def spires():
    n = int(EX1_L / EX1_PAS)
    return [EX1_PAS * i for i in range(n + 1)]


def ressort(t, y, temps, k=EX1_K, x0=0.0, xmin=None, xmax=None, transverse=None):
    """Spires vues d'au-dessus (petites ellipses), chacune à sa place déplacée ; transverse : déplacement latéral (cm de dessin)."""
    for xi in spires():
        if xmin is not None and not (xmin <= xi <= xmax):
            continue
        X = x0 + (float(xi) + deplacement(xi, temps)) * k
        Y = y + (transverse(float(xi)) if transverse else 0.0)
        t.append(rf"\draw[otInk!65, line width=0.45pt] ({f2(X)},{f2(Y)}) ellipse (0.035 and 0.2);")


def ruban(t, y, temps, k=EX1_K, x0=0.0):
    X = x0 + (float(EX1_RUBAN) + deplacement(EX1_RUBAN, temps)) * k
    t.append(rf"\fill[cRuban] ({f2(X - 0.06)},{f2(y + 0.2)}) -- ({f2(X + 0.06)},{f2(y + 0.2)}) -- ({f2(X + 0.13)},{f2(y + 0.42)}) -- ({f2(X - 0.13)},{f2(y + 0.42)}) -- cycle;")
    return X


def centre_serre(temps):
    """Centre de la zone serrée vu sur l'image : la spire de repos x = v (t − D/4), qui a reçu le quart du geste,
    poussée de A/2 vers la table."""
    return EX1_V * (F(temps) - EX1_D / 4) + EX1_A / 2


def centre_etire(temps):
    """Centre de la zone étirée vu sur l'image : la spire de repos x = v (t − 3D/4), qui a reçu les trois quarts
    du geste, poussée de A/2 vers la table."""
    return EX1_V * (F(temps) - 3 * EX1_D / 4) + EX1_A / 2


def main_et_table(t, y, k=EX1_K):
    t.append(rf"\fill[otMuted!70] (-0.16,{f2(y)}) circle (0.13);")
    rect(t, (float(EX1_L) * k + 0.08, y - 0.14), (float(EX1_L) * k + 0.36, y + 0.14), "otInk!55", bord="otInk!80", epais=0.6)


def axe_ressort(t, y, k=EX1_K):
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,{f2(y)}) -- ({f2(float(EX1_L) * k + 0.45)},{f2(y)});")
    for i in range(13):
        x = i * 0.5 * k
        trait(t, (x, y - 0.06), (x, y + 0.06), GRIS, 0.6)
        if i % 2 == 0:
            etiq(t, x, y - 0.1, f"${i // 2}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, float(EX1_L) * k + 0.45, y + 0.1, "$x$ (m)", ancre="south east", coul=GRIS, police=PETIT)


Y1, Y2, YAXE = 2.85, 1.35, 0.2


def deux_images(t, marque=False):
    k = EX1_K
    for y, temps, nom in ((Y1, EX1_T1, r"$t_1 = 0{,}45$ s"), (Y2, EX1_T2, r"$t_2 = 1{,}05$ s")):
        ressort(t, y, temps)
        ruban(t, y, temps)
        main_et_table(t, y)
        etiq(t, float(EX1_L) * k + 0.36, y + 0.48, nom, ancre="south east", coul=NAVY, police=TXT)
        xc = float(centre_serre(temps)) * k
        pointille(t, (xc, y - 0.26), (xc, YAXE))
        if marque:
            point(t, xc, y, VERT, 0.06)


def ex1_enonce():
    t = debut()
    k = EX1_K
    deux_images(t)
    xs1, xs2 = float(centre_serre(EX1_T1)) * k, float(centre_serre(EX1_T2)) * k
    etiq(t, xs1 + 0.05, YAXE + 0.05, "$x_1$", ancre="south west", coul=GRIS, police=PETIT)
    etiq(t, xs2 + 0.05, YAXE + 0.05, "$x_2$", ancre="south west", coul=GRIS, police=PETIT)
    renvoi(t, (xs1 + 0.55, Y1 + 0.75), (xs1, Y1 + 0.22), "zone serrée", "south west")
    xe = float(centre_etire(EX1_T1)) * k
    renvoi(t, (xe - 0.15, Y1 - 0.72), (xe, Y1 - 0.22), "zone étirée", "north east")
    renvoi(t, (float(EX1_RUBAN) * k + 0.2, Y1 + 0.75), (float(EX1_RUBAN) * k, Y1 + 0.42), "ruban", "south west")
    etiq(t, -0.16, Y1 + 0.2, "main", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, float(EX1_L) * k + 0.36, Y2 - 0.2, "pied de la table", ancre="north east", coul=GRIS, police=PETIT)
    axe_ressort(t, YAXE)
    return fin(t)


def bosse(x, xc, larg=0.3, h=0.45):
    """Bosse transversale (cm de dessin) centrée en xc (m), de demi-largeur larg (m)."""
    u = (x - xc) / larg
    return h * math.cos(math.pi * u / 2) ** 2 if abs(u) < 1 else 0.0


TA, XA_, XB_, KT = F(65, 100), F(90, 100), F(270, 100), 3.6     # geste A dessiné à t = 0,65 s, tronçon de 0,90 à 2,70 m
XBOSSE = 1.8


def ex1_types():
    t = debut()
    k, x0 = KT, -float(XA_) * KT
    lx = float(XB_ - XA_) * k
    yA, yB = 3.0, 0.0
    etiq(t, 0.0, yA + 1.25, "Geste A : onde longitudinale", ancre="west", coul=VERT, police=TXT)
    fleche(t, (lx - 2.2, yA + 0.62), (lx, yA + 0.62), VERT, 1.1)
    etiq(t, lx - 2.25, yA + 0.62, "propagation", ancre="east", coul=VERT, police=PETIT)
    ressort(t, yA, TA, k=k, x0=x0, xmin=XA_, xmax=XB_)
    xc = (float(centre_serre(TA)) - float(XA_)) * k
    fleche(t, (xc - 0.45, yA - 0.55), (xc + 0.45, yA - 0.55), "otInk", 1.0, DOUBLE)
    etiq(t, xc + 0.55, yA - 0.55, "déplacement des spires", ancre="west", coul="otInk", police=PETIT)
    etiq(t, 0.0, yB + 1.3, "Geste B : onde transversale", ancre="west", coul=VERT, police=TXT)
    fleche(t, (lx - 2.2, yB + 0.85), (lx, yB + 0.85), VERT, 1.1)
    etiq(t, lx - 2.25, yB + 0.85, "propagation", ancre="east", coul=VERT, police=PETIT)
    ressort(t, yB, None, k=k, x0=x0, xmin=XA_, xmax=XB_, transverse=lambda x: bosse(x, XBOSSE))
    xm = (XBOSSE - float(XA_)) * k
    fleche(t, (xm, yB - 0.95), (xm, yB - 0.35), "otInk", 1.0, DOUBLE)
    etiq(t, xm + 0.12, yB - 0.65, "déplacement des spires", ancre="west", coul="otInk", police=PETIT)
    return fin(t)


AVANT, PENDANT, APRES = F(120, 100), F(140, 100), F(160, 100)


def ex1_ruban():
    t = debut()
    k = 4.0
    xa, xb = F(300, 100), F(480, 100)
    lignes = ((AVANT, "avant le passage"), (PENDANT, "pendant le passage"), (APRES, "après le passage"))
    x_r = float(EX1_RUBAN - xa) * k
    ys = [3.6 - 1.4 * i for i in range(3)]
    pointille(t, (x_r, ys[0] + 0.75), (x_r, ys[-1] - 0.3))
    for y, (temps, nom) in zip(ys, lignes):
        ressort(t, y, temps, k=k, x0=-float(xa) * k, xmin=xa, xmax=xb)
        ruban(t, y, temps, k=k, x0=-float(xa) * k)
        etiq(t, 0.0, y + 0.32, nom, ancre="south west", coul=NAVY, police=PETIT)
    etiq(t, x_r, ys[-1] - 0.35, "$3{,}90$ m", ancre="north", coul=GRIS, police=PETIT)
    fleche(t, (x_r + 0.9, ys[-1] - 0.55), (float(xb - xa) * k, ys[-1] - 0.55), VERT, 1.1)
    etiq(t, (x_r + 0.9 + float(xb - xa) * k) / 2, ys[-1] - 0.62, "énergie : vers la table", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


def ex1_celerite():
    t = debut()
    k = EX1_K
    deux_images(t, marque=True)
    xs1, xs2 = float(EX1_X1) * k, float(EX1_X2) * k
    cote(t, (xs1, 0.75), (xs2, 0.75), r"$d = 1{,}80$ m", police=PETIT)
    etiq(t, 0.0, Y1 + 1.5, r"$\Delta t = 1{,}05 - 0{,}45 = 0{,}60$ s", ancre="west", coul=VERT, police=PETIT)
    etiq(t, 0.0, Y1 + 0.88, r"$v = \dfrac{1{,}80}{0{,}60} = 3{,}0$ m/s", ancre="west", coul=VERT, police=TXT)
    axe_ressort(t, YAXE)
    return fin(t)


def ex1_retard():
    t = debut()
    k = EX1_K
    y = 1.2
    ressort(t, y, None)
    ruban(t, y, None)
    main_et_table(t, y)
    xr = float(EX1_RUBAN) * k
    etiq(t, -0.29, y + 0.25, "main (source)", ancre="south west", coul=GRIS, police=PETIT)
    cote(t, (0, y + 0.95), (xr, y + 0.95), r"$d = 3{,}90$ m", police=PETIT)
    fleche(t, (0.3, y - 0.55), (2.3, y - 0.55), VERT, 1.1)
    etiq(t, 2.35, y - 0.55, r"$v = 3{,}0$ m/s", ancre="west", coul=VERT, police=PETIT)
    etiq(t, xr, y - 0.7, r"$\tau = \dfrac{3{,}90}{3{,}0} = 1{,}30$ s", ancre="north", coul=VERT, police=TXT)
    axe_ressort(t, YAXE - 0.6)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les camions vibreurs
# ---------------------------------------------------------------------------
XG1, XG2 = 4.2, 8.2                     # géophones (cm de dessin) : 300 m sur 4,0 cm


def sol(t, x1=8.8):
    t.append(rf"\fill[cSol!28] (-0.2,-0.75) rectangle ({f2(x1)},0);")
    t.append(rf"\draw[otInk!70, line width=1.1pt] (-0.2,0) -- ({f2(x1)},0);")


def camion(t):
    rect(t, (0.15, 0.36), (0.95, 1.12), "otMuted!35", epais=0.7)          # cabine
    rect(t, (0.95, 0.36), (2.75, 1.0), "otMuted!20", epais=0.7)           # caisse
    rect(t, (0.28, 0.78), (0.72, 1.0), "white", bord="otInk!60", epais=0.5)   # vitre
    for xr in (0.55, 2.4):
        t.append(rf"\draw[otInk!80, line width=0.7pt, fill=otInk!45] ({f2(xr)},0.18) circle (0.18);")
    rect(t, (1.52, 0.08), (1.68, 0.36), "otMuted!55", epais=0.5)          # vérin
    rect(t, (1.2, 0.0), (2.0, 0.08), "otInk!70", bord="otInk!85", epais=0.5)  # plaque d'acier


def coupure(t, x):
    """Distance non représentée : deux traits obliques en travers du sol."""
    for dx in (-0.07, 0.07):
        t.append(rf"\draw[white, line width=2.2pt] ({f2(x + dx - 0.12)},-0.8) -- ({f2(x + dx + 0.12)},0.15);")
        t.append(rf"\draw[otInk!70, line width=0.6pt] ({f2(x + dx - 0.12)},-0.8) -- ({f2(x + dx + 0.12)},0.15);")


def geophone(t, x, nom):
    t.append(rf"\fill[otInk!75] ({f2(x - 0.05)},0) -- ({f2(x + 0.05)},0) -- ({f2(x)},-0.28) -- cycle;")
    rect(t, (x - 0.13, 0.0), (x + 0.13, 0.24), "otNavy!35", bord="otNavy", epais=0.6)
    etiq(t, x, 0.3, nom, ancre="south", coul=NAVY, police=TXT)


def scene_camion(t, legendes=True):
    sol(t)
    camion(t)
    coupure(t, 3.25)
    geophone(t, XG1, r"$\mathrm{G_1}$")
    geophone(t, XG2, r"$\mathrm{G_2}$")
    if legendes:
        etiq(t, 1.45, 1.15, "camion vibreur", ancre="south", coul=GRIS, police=PETIT)
        renvoi(t, (1.6, -0.5), (1.6, 0.04), "plaque d’acier", "north west")
        etiq(t, 6.2, -0.42, "sol", ancre="center", coul="cOndeSol", police=PETIT)
    etiq(t, 8.8, -0.82, "dessin sans échelle", ancre="north east", coul=GRIS, police=PETIT)


def graphe_g1(t):
    return Graphe(t, 0, F(220, 1000), -F(13, 10), F(13, 10), 7.4, 2.2, F(10, 1000), F(13, 10), F(50, 1000), 3,
                  "$t$ (s)", r"vibration du sol en $\mathrm{G_1}$")


def signal_g1(t, g):
    courbe(t, [g.P(x, math.sin(2 * math.pi * x / float(EX2_T))) for x in pas_de(0, F(220, 1000), 440)], "cOndeSol", 1.2)


def ex2_enonce():
    t = debut()
    scene_camion(t)
    cote(t, (XG1, 0.95), (XG2, 0.95), "$300$ m", coul=GRIS, police=PETIT)
    decale(t, 0.3, -4.2)
    g = graphe_g1(t)
    signal_g1(t, g)
    fin_decale(t)
    return fin(t)


# Échelle des fréquences (logarithmique) : 1 Hz → 0 ; 1 MHz → 6 décades
DECADE = 1.3


def xf(f):
    return math.log10(float(f)) * DECADE


def echelle_frequences(t, y, f, nom):
    larg = 6 * DECADE
    for a, b, coul, texte in ((1, AUDIBLE[0], "otMuted!25", "infrasons"), (AUDIBLE[0], AUDIBLE[1], "cAir!22", "sons audibles"),
                              (AUDIBLE[1], 10 ** 6, "cUltra!22", "ultrasons")):
        t.append(rf"\fill[{coul}] ({f2(xf(a))},{f2(y)}) rectangle ({f2(xf(b))},{f2(y + 0.42)});")
        etiq(t, (xf(a) + xf(b)) / 2, y + 0.21, texte, coul="otInk", police=PETIT)
    t.append(rf"\draw[otMuted, line width=0.7pt] (0,{f2(y)}) -- ({f2(larg)},{f2(y)});")
    for i, lab in enumerate(("1 Hz", "10 Hz", "100 Hz", "1 kHz", "10 kHz", "100 kHz", "1 MHz")):
        trait(t, (i * DECADE, y - 0.06), (i * DECADE, y), GRIS, 0.6)
        etiq(t, i * DECADE, y - 0.08, lab, ancre="north", coul=GRIS, police=PETIT)
    for fb in AUDIBLE:
        trait(t, (xf(fb), y), (xf(fb), y + 0.42), GRIS, 0.6)
    point(t, xf(f), y + 0.42, VERT, 0.08)
    trait(t, (xf(f), y + 0.42), (xf(f), y + 0.72), VERT, 0.7)
    etiq(t, xf(f), y + 0.74, nom, ancre="south", coul=VERT, police=PETIT)


def ex2_periode():
    t = debut()
    decale(t, 0.3, 2.2)
    g = graphe_g1(t)
    signal_g1(t, g)
    yc = g.Y(F(13, 10)) + 0.85
    pointille(t, g.P(EX2_DUREE, F(-13, 10)), (g.X(EX2_DUREE), yc + 0.1))
    cote(t, (g.X(0) + 0.02, yc), (g.X(EX2_DUREE), yc), r"$5\,T = 0{,}200$ s", police=PETIT)
    etiq(t, g.X(F(220, 1000)), yc + 0.55, r"$T = 0{,}040$ s ; $f = 25$ Hz", ancre="south east", coul=VERT, police=TXT)
    fin_decale(t)
    echelle_frequences(t, 0.0, EX2_F, "$25$ Hz")
    return fin(t)


def ex2_retard():
    t = debut()
    scene_camion(t, legendes=False)
    cote(t, (XG1, 1.05), (XG2, 1.05), r"$d = 300$ m", police=PETIT)
    fleche(t, (XG1 + 0.3, -0.2), (XG2 - 0.3, -0.2), "cOndeSol", 1.1)
    etiq(t, (XG1 + XG2) / 2, -0.3, r"retard $\tau = 0{,}600$ s", ancre="north", coul="cOndeSol", police=PETIT)
    etiq(t, (XG1 + XG2) / 2, -1.25, r"$v_{\text{sol}} = \dfrac{300}{0{,}600} = 500$ m/s", ancre="north", coul=VERT, police=TXT)
    return fin(t)


def graphe_espace(t, lmax=60, ly=2.0, nom="vibration du sol"):
    return Graphe(t, 0, lmax, -F(13, 10), F(20, 10), 7.4, ly, 5, F(33, 10), 10, 0, "$x$ (m)", nom)


def onde_x(t, g, lam, coul, phase_x=0.0, xmax=60):
    """Profil à un instant : crêtes en phase_x + n λ."""
    courbe(t, [g.P(x, math.cos(2 * math.pi * (x - phase_x) / float(lam))) for x in pas_de(0, xmax, 600)], coul, 1.2)


def ex2_sol():
    t = debut()
    g = graphe_espace(t)
    onde_x(t, g, EX2_LSOL, "cOndeSol", 5)
    yc = g.Y(1) + 0.22
    for xc in (5, 25):
        pointille(t, g.P(xc, 1), (g.X(xc), yc + 0.08))
    cote(t, (g.X(5), yc), (g.X(25), yc), r"$\lambda = 20$ m", police=PETIT)
    etiq(t, 0.0, -0.75, r"$\lambda_{\text{sol}} = 500 \times 0{,}040 = 20$ m", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


def ex2_air():
    t = debut()
    decale(t, 0, 3.2)
    g = graphe_espace(t, nom="dans le sol")
    onde_x(t, g, EX2_LSOL, "cOndeSol", 5)
    yc = g.Y(1) + 0.22
    cote(t, (g.X(5), yc), (g.X(25), yc), r"$\lambda_{\text{sol}} = 20$ m", police=PETIT)
    fin_decale(t)
    g = graphe_espace(t, nom="dans l’air")
    onde_x(t, g, EX2_LAIR, "cAir", 5)
    yc = g.Y(1) + 0.22
    cote(t, (g.X(5), yc), (g.X(5 + EX2_LAIR), yc), r"$\lambda_{\text{air}} = 13{,}6$ m", police=PETIT)
    etiq(t, 0.0, -0.7, r"même fréquence, $f = 25$ Hz :", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, 0.0, -1.15, r"$\lambda_{\text{air}} = 340 \times 0{,}040 = 13{,}6$ m", ancre="north west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la piscine à vagues
# ---------------------------------------------------------------------------
YMIN3, YMAX3 = -F(5, 10), F(5, 10)


def graphe_temps(t):
    return Graphe(t, 0, 12, YMIN3, YMAX3, 6.8, 3.2, 1, F(1, 10), 2, 0, "$t$ (s)", "$y$ (m)", ygrad=F(1, 10), yd=2)


def graphe_profil(t):
    return Graphe(t, 0, 36, YMIN3, YMAX3, 6.8, 3.2, 3, F(1, 10), 6, 0, "$x$ (m)", "$y$ (m)", ygrad=F(1, 10), yd=2)


def y_ballon(x):
    return float(EX3_A) * math.sin(2 * math.pi * float(x) / float(EX3_T))


def y_profil(x):
    return float(EX3_A) * math.cos(2 * math.pi * (float(x) - float(EX3_CRETE)) / float(EX3_L))


def ballon(t, g):
    courbe(t, [g.P(x, y_ballon(x)) for x in pas_de(0, 12, 360)], "cVague", 1.3)


def profil(t, g):
    courbe(t, [g.P(x, y_profil(x)) for x in pas_de(0, 36, 360)], "cVague", 1.3)


def ex3_enonce():
    t = debut()
    decale(t, 0, 4.75)
    g = graphe_temps(t)
    ballon(t, g)
    etiq(t, 6.8, 3.55, "altitude du ballon", ancre="south east", coul=NAVY, police=PETIT)
    fin_decale(t)
    g = graphe_profil(t)
    profil(t, g)
    etiq(t, 6.8, 3.55, "profil de la surface à un instant", ancre="south east", coul=NAVY, police=PETIT)
    return fin(t)


CREUX3 = (F(30, 10), F(11))              # creux du premier graphique : 2 périodes entre eux


def ex3_periode():
    t = debut()
    g = graphe_temps(t)
    ballon(t, g)
    yc = g.Y(-F(39, 100))
    for x in CREUX3:
        point(t, *g.P(x, -EX3_A), VERT, 0.06)
    cote(t, (g.X(CREUX3[0]), yc), (g.X(CREUX3[1]), yc), r"$2\,T = 8{,}0$ s, donc $T = 4{,}0$ s", police=PETIT, ancre="north", dy=-0.05)
    t.append(rf"\draw[{VERT}, line width=0.6pt, {DOUBLE}] ({f2(g.X(1))},{f2(g.Y(0))}) -- ({f2(g.X(1))},{f2(g.Y(EX3_A))});")
    etiq(t, g.X(1), g.Y(EX3_A) + 0.04, "$0{,}30$ m", ancre="south", coul=VERT, police=PETIT)
    return fin(t)


def ex3_lambda():
    t = debut()
    g = graphe_profil(t)
    profil(t, g)
    cretes = (EX3_CRETE, EX3_CRETE + EX3_L, EX3_CRETE + 2 * EX3_L)
    for xc in cretes:
        point(t, *g.P(xc, EX3_A), VERT, 0.06)
    yc = g.Y(F(38, 100))
    cote(t, (g.X(cretes[0]), yc), (g.X(cretes[2]), yc), r"$2\,\lambda = 24$ m, donc $\lambda = 12$ m", police=PETIT, dy=0.04)
    return fin(t)


KP = 0.14                                # piscine : cm de dessin par mètre (horizontal)
HP, KV = 1.3, 1.0                        # profondeur dessinée ; hauteur dessinée des vagues par mètre réel (agrandie)
PENTE = 1.4                              # largeur dessinée de la pente de la plage jusqu'à son sommet


def ex3_bassin():
    t = debut()
    xp = float(EX3_PLAGE) * KP
    xh, yh = xp + PENTE, HP + 0.55                  # sommet de la plage

    def pente(x):
        return (x - xp) / PENTE * yh

    def surface(x):
        return HP + KV * y_profil(x / KP)

    pts, x = [], 0.0
    while True:
        y = surface(x)
        if x > xp and y <= pente(x):
            break
        pts.append((x, y))
        x += 0.01
    t.append(r"\fill[cEau!55] (0,0) -- " + " -- ".join(f"({f2(a)},{f2(b)})" for a, b in pts) + rf" -- ({f2(xp)},0) -- cycle;")
    courbe(t, pts, "cVague", 1.1)
    t.append(rf"\fill[cPlage] ({f2(xp)},0) -- ({f2(xh)},{f2(yh)}) -- ({f2(xh)},0) -- cycle;")
    t.append(rf"\draw[otInk!70, line width=0.9pt] (0,{f2(HP + 0.6)}) -- (0,0) -- ({f2(xp)},0) -- ({f2(xh)},{f2(yh)});")
    rect(t, (-0.7, 0.3), (0.0, HP + 0.6), "otMuted!40", epais=0.7)
    etiq(t, -0.35, HP + 0.65, "machine", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, xh, yh + 0.05, "plage", ancre="south east", coul=GRIS, police=PETIT)
    ya = HP + 0.52
    fleche(t, (0.05, ya), (xp - 0.05, ya), VERT, 1.1)
    etiq(t, xp / 2, ya + 0.05, r"une crête avance à $v = \dfrac{12}{4{,}0} = 3{,}0$ m/s", ancre="south", coul=VERT, police=PETIT)
    cote(t, (0, -0.35), (xp, -0.35), "$45$ m", coul=GRIS, police=PETIT, ancre="north", dy=-0.06)
    etiq(t, xp / 2, -0.95, r"$\Delta t = \dfrac{45}{3{,}0} = 15$ s", ancre="north", coul=VERT, police=TXT)
    etiq(t, xp - 0.1, 0.12, "fond plat", ancre="south east", coul=GRIS, police=PETIT)
    etiq(t, xh, -0.35, "hauteurs agrandies", ancre="north east", coul=GRIS, police=PETIT)
    return fin(t)


def nageur(t, x, y, coul):
    t.append(rf"\draw[otInk!80, line width=0.5pt, fill={coul}] ({f2(x)},{f2(y + 0.14)}) circle (0.12);")


def ex3_nageurs():
    t = debut()
    g = graphe_profil(t)
    profil(t, g)
    (a1, b1), (a2, b2) = EX3_PAIRES
    for x in (a1, b1):
        nageur(t, *g.P(x, y_profil(x)), "cPaire")
    for x in (a2, b2):
        nageur(t, *g.P(x, y_profil(x)), "cUltra!70")
    yo = g.Y(YMAX3) + 0.45                     # opposition : au-dessus du repère
    for x in (a1, b1):
        pointille(t, (g.X(x), g.Y(y_profil(x)) + 0.3), (g.X(x), yo + 0.08))
    cote(t, (g.X(a1), yo), (g.X(b1), yo), r"$6{,}0$ m $= \dfrac{\lambda}{2}$ : opposition", police=PETIT, dy=0.04)
    yp = g.Y(YMIN3) - 0.75                     # en phase : sous les graduations
    for x in (a2, b2):
        pointille(t, (g.X(x), g.Y(y_profil(x))), (g.X(x), yp - 0.08))
    cote(t, (g.X(a2), yp), (g.X(b2), yp), r"$24$ m $= 2\,\lambda$ : en phase", police=PETIT, ancre="north", dy=-0.05)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : l'anémomètre à ultrasons
# ---------------------------------------------------------------------------
KA = 0.25                                # cm de dessin par cm réel
XA, XB, YT = 1.5, 1.5 + float(EX4_D) * 100 * KA, 1.75   # faces des émetteurs-récepteurs


def anemometre(t):
    xm = (XA + XB) / 2
    rect(t, (xm - 0.13, -0.9), (xm + 0.13, 0.75), "otMuted!45", epais=0.6)            # mât
    rect(t, (XA - 0.4, 0.75), (XB + 0.4, 0.93), "otMuted!45", epais=0.6)              # traverse
    for x in (XA - 0.3, XB + 0.3):
        rect(t, (x - 0.06, 0.93), (x + 0.06, YT - 0.22), "otMuted!45", epais=0.5)    # bras
    rect(t, (XA - 0.55, YT - 0.22), (XA, YT + 0.22), "otNavy!30", bord="otNavy", epais=0.7)
    rect(t, (XB, YT - 0.22), (XB + 0.55, YT + 0.22), "otNavy!30", bord="otNavy", epais=0.7)
    etiq(t, XA - 0.28, YT + 0.27, "A", ancre="south", coul=NAVY, police=TXT)
    etiq(t, XB + 0.28, YT + 0.27, "B", ancre="south", coul=NAVY, police=TXT)


def salves(t):
    fleche(t, (XA + 0.08, YT + 0.1), (XB - 0.08, YT + 0.1), "cUltra", 1.0)
    fleche(t, (XB - 0.08, YT - 0.1), (XA + 0.08, YT - 0.1), "cUltra", 1.0)


def ex4_enonce():
    t = debut()
    anemometre(t)
    salves(t)
    cote(t, (XA, YT + 0.75), (XB, YT + 0.75), r"$d = 20{,}0$ cm", coul=GRIS, police=PETIT)
    etiq(t, (XA + XB) / 2, YT - 0.3, "salves d’ultrasons", ancre="north", coul="cUltra", police=PETIT)
    return fin(t)


def graphe_salve(t):
    return Graphe(t, 0, 150, -F(12, 10), F(12, 10), 7.2, 2.2, F(125, 10), F(6, 10), 25, 0, r"$t$ ($\mu$s)", "$u_B$")


def salve(x):
    env = math.sin(math.pi * x / 100) ** 2 if x < 50 else 1.0
    return env * math.sin(2 * math.pi * x / float(EX4_T * 10 ** 6))


def ex4_salve():
    t = debut()
    g = graphe_salve(t)
    courbe(t, [g.P(x, salve(x)) for x in pas_de(0, 150, 600)], "cUltra", 1.2)
    return fin(t)


def ex4_periode():
    t = debut()
    decale(t, 0.3, 2.2)
    g = graphe_salve(t)
    courbe(t, [g.P(x, salve(x)) for x in pas_de(0, 150, 600)], "cUltra", 1.2)
    yc = g.Y(F(12, 10)) + 0.85
    pointille(t, g.P(25, 0), (g.X(25), yc + 0.08))
    pointille(t, g.P(150, 0), (g.X(150), yc + 0.08))
    cote(t, (g.X(25), yc), (g.X(150), yc), r"$5\,T = 125$ $\mu$s", police=PETIT)
    etiq(t, g.X(0), yc + 0.55, r"$T = 25$ $\mu$s ; $f = 40$ kHz", ancre="south west", coul=VERT, police=TXT)
    fin_decale(t)
    echelle_frequences(t, 0.0, EX4_F, "$40$ kHz")
    return fin(t)


def ex4_vent():
    t = debut()
    anemometre(t)
    salves(t)
    etiq(t, (XA + XB) / 2, YT + 0.2, r"de A vers B : $v_{AB} = c + u \approx 350$ m/s", ancre="south", coul="otInk", police=PETIT)
    etiq(t, (XA + XB) / 2, YT - 0.2, r"de B vers A : $v_{BA} = c - u \approx 330$ m/s", ancre="north", coul="otInk", police=PETIT)
    fleche(t, (XA - 0.4, 3.0), (XB + 0.4, 3.0), VERT, 1.4)
    etiq(t, (XA + XB) / 2, 3.07, "vent", ancre="south", coul=VERT, police=TXT)
    return fin(t)


KV4 = 0.19                               # axe des vitesses : cm de dessin par m/s, de 320 à 360 m/s


def xv(v):
    return (float(v) - 320) * KV4


def axe_vitesses(t, y):
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] (0,{f2(y)}) -- ({f2(xv(360) + 0.4)},{f2(y)});")
    for v in range(320, 361, 5):
        trait(t, (xv(v), y - 0.06), (xv(v), y + 0.06), GRIS, 0.6)
        if v % 10 == 0:
            etiq(t, xv(v), y - 0.1, f"${v}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, xv(360) + 0.45, y, "m/s", ancre="west", coul=GRIS, police=PETIT)


def ex4_vitesses():
    t = debut()
    y = 0.6
    axe_vitesses(t, y)
    for v, nom, coul in ((330, r"$v_{BA}$", "otInk"), (340, "$c$", VERT), (350, r"$v_{AB}$", "otInk")):
        point(t, xv(v), y, coul, 0.08)
        etiq(t, xv(v), y + 0.12, nom, ancre="south", coul=coul, police=TXT)
    cote(t, (xv(330), y + 0.85), (xv(340), y + 0.85), "$u = 10$ m/s", police=PETIT)
    cote(t, (xv(340), y + 0.85), (xv(350), y + 0.85), "$u = 10$ m/s", police=PETIT)
    etiq(t, xv(340), y - 0.55, r"$c = \dfrac{350 + 330}{2} = 340$ m/s", ancre="north", coul=VERT, police=TXT)
    return fin(t)


def ex4_simple():
    t = debut()
    yh, yb = 2.7, 0.6
    axe_vitesses(t, yh)
    axe_vitesses(t, yb)
    etiq(t, 0, yh + 1.05, "avec les deux durées", ancre="west", coul=NAVY, police=PETIT)
    etiq(t, 0, yb + 1.05, "avec la seule durée de A vers B", ancre="west", coul=NAVY, police=PETIT)
    for y, c, nom in ((yh, EX4_C, "$c = 340$"), (yb, EX4_C25, "$c = 346$")):
        coul = VERT if c == EX4_C else "otInk"
        point(t, xv(c), y, coul, 0.08)
        point(t, xv(350), y, "otInk", 0.08)
        etiq(t, xv(c), y + 0.12, nom, ancre="south east", coul=coul, police=PETIT)
        etiq(t, xv(350), y + 0.12, r"$v_{AB}$", ancre="south west", coul="otInk", police=PETIT)
    cote(t, (xv(340), yh + 0.65), (xv(350), yh + 0.65), "$10$ m/s", police=PETIT)
    cote(t, (xv(346), yb + 0.65), (xv(350), yb + 0.65), "$4$ m/s", coul="cRuban", police=PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Ondes mécaniques};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le ressort-jouet", r"Les camions vibreurs", r"La piscine à vagues", r"Type bac : l’anémomètre à ultrasons"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{9.5}}{{12}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, x1, y0, a, lam = 5.6, 8.5, 3.55, 0.32, 1.45
    pts = [(x, y0 + a * math.cos(2 * math.pi * (x - x0) / lam)) for x in pas_de(x0, x1, 120)]
    courbe(t, pts, "cVague", 1.3)
    t.append(rf"\draw[otGreenDark, line width=0.7pt, {DOUBLE}] ({f2(x0)},{f2(y0 + a + 0.3)}) -- ({f2(x0 + lam)},{f2(y0 + a + 0.3)});")
    t.append(rf"\node[anchor=south, text=otGreenDark, font=\otRegular\fontsize{{10}}{{12}}\selectfont, inner sep=1pt] at ({f2(x0 + lam / 2)},{f2(y0 + a + 0.36)}) {{$\lambda$}};")
    return fin(t)


FIGURES = {
    "ressort-jouet-filme-d-au-dessus": ex1_enonce(),
    "deplacement-des-spires-et-propagation": ex1_types(),
    "le-ruban-revient-a-sa-place": ex1_ruban(),
    "celerite-de-la-zone-serree": ex1_celerite(),
    "retard-du-ruban": ex1_retard(),
    "camion-vibreur-et-geophones": ex2_enonce(),
    "periode-des-vibrations-du-sol": ex2_periode(),
    "retard-entre-les-deux-geophones": ex2_retard(),
    "longueur-d-onde-dans-le-sol": ex2_sol(),
    "longueur-d-onde-dans-l-air": ex2_air(),
    "graphiques-de-la-piscine-a-vagues": ex3_enonce(),
    "periode-et-amplitude-des-vagues": ex3_periode(),
    "longueur-d-onde-des-vagues": ex3_lambda(),
    "trajet-d-une-crete-jusqu-a-la-plage": ex3_bassin(),
    "nageurs-en-phase-et-en-opposition": ex3_nageurs(),
    "anemometre-a-ultrasons": ex4_enonce(),
    "salve-recue-par-b": ex4_salve(),
    "periode-des-ultrasons": ex4_periode(),
    "le-vent-souffle-de-a-vers-b": ex4_vent(),
    "vitesse-du-vent-et-celerite-du-son": ex4_vitesses(),
    "une-seule-duree-trompe-l-appareil": ex4_simple(),
    "carte-exercices-ondes-mecaniques": carte(),
}
