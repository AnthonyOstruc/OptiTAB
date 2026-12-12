# -*- coding: utf-8 -*-
"""Figures de la page « Loi d’Ohm : exercices corrigés » (collège, 4e et 3e).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/loi-d-ohm-4e --planche --jobs 3

Symboles normalisés du collège : pile (grand trait fin = borne +), résistor
(rectangle), lampe (cercle barré), DEL dans le sens passant, ampèremètre en
série et voltmètre en dérivation (cercle et lettre). Les fils s'arrêtent au bord
des symboles. Le courant sort par la borne + de la pile.

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et compare les dessins (points des graphiques,
longueurs des barres) aux valeurs.

La page a 4 exercices : ex1_* (calculer U, R ou I), ex2_* (caractéristique d'un
résistor et d'une lampe), ex3_* (résistance de protection d'une DEL) et ex4_*
(type brevet : le dégivrage de la lunette arrière).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
SYM = r"\otMedium\fontsize{11}{12}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
FIL = "otInk, line width=0.9pt"
R_ROND = 0.28
NAVY, VERT, ORANGE, ROUGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otRed", "otMuted"
COURANT = "otOrange!85!black"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) — unités SI : Ω, V, A, W, s
# ---------------------------------------------------------------------------
EX1_R1, EX1_I1 = 120, F(75, 1000)              # résistor R1 : 120 Ω, 75 mA
EX1_U2, EX1_I2 = F(33, 10), F(15, 1000)        # résistor R2 : 3,3 V, 15 mA
EX1_R3, EX1_U3 = 1500, F(6)                    # résistor R3 : 1,5 kΩ, 6,0 V
EX2_R = 150                                    # résistor étudié (Ω)
EX2_I_MA = [0, 10, 20, 30, 40, 50]             # intensités mesurées (mA)
EX2_U = [F(EX2_R * i, 1000) for i in EX2_I_MA]  # tensions mesurées (V) : 0 ; 1,5 ; … ; 7,5
EX2_POINT = 3                                  # point (30 mA ; 4,5 V) utilisé pour R
EX2_U_LU = F(54, 10)                           # tension de 5,4 V : intensité à trouver
EX2_LAMPE_U = [0, 1, 2, 3, 4, 5, 6]            # lampe : tensions (V)
EX2_LAMPE_I_MA = [0, 100, 150, 185, 215, 240, 260]  # lampe : intensités (mA)
EX3_U_PILE, EX3_U_DEL, EX3_I_MAX = F(9), F(2), F(20, 1000)
EX3_SERIE = [330, 390, 470]                    # valeurs disponibles (Ω)
EX3_CHOIX = 390
EX3_P_MAX = F(1, 4)                            # puissance maximale du résistor (W)
EX4_U, EX4_N, EX4_R = 12, 8, 6                 # batterie 12 V, 8 filaments de 6,0 Ω
EX4_T_MIN = 10                                 # durée du dégivrage (min)


def ohm_u(r, i):
    return F(r) * F(i)


EX1_U1 = ohm_u(EX1_R1, EX1_I1)                 # 9 V
EX1_R2 = EX1_U2 / EX1_I2                       # 220 Ω
EX1_I3 = EX1_U3 / EX1_R3                       # 0,004 A
EX2_I_LU = EX2_U_LU / EX2_R                    # 0,036 A
EX3_U_R = EX3_U_PILE - EX3_U_DEL               # 7 V
EX3_R = EX3_U_R / EX3_I_MAX                    # 350 Ω
EX3_I = {r: EX3_U_R / r for r in EX3_SERIE}    # intensités avec chaque valeur
EX3_I_ARRONDI = F(18, 1000)                    # 7/390 A ≈ 18 mA
EX3_P = EX3_U_R * EX3_I_ARRONDI                # 0,126 W
EX4_I1 = F(EX4_U, EX4_R)                       # 2 A
EX4_I = EX4_N * EX4_I1                         # 16 A
EX4_I_COUPE = (EX4_N - 1) * EX4_I1             # 14 A
EX4_P = EX4_U * EX4_I                          # 192 W
EX4_P1 = EX4_U * EX4_I1                        # 24 W
EX4_T = EX4_T_MIN * 60                         # 600 s
EX4_E = EX4_P * EX4_T                          # 115 200 J


def f2(x):
    return f"{float(x):.3f}"


def fixe(x, d=1):
    """Nombre à la française avec d décimales gardées (chiffres significatifs) : 9{,}0."""
    s = f"{float(x):.{d}f}"
    return s.replace(".", "{,}")


def ecran(x, d=1):
    """Valeur affichée par un appareil de mesure (texte, pas de mode math) : 9,0."""
    return f"{float(x):.{d}f}".replace(".", ",")


def num(n):
    """Entier écrit à la française pour LaTeX : 1\\,500."""
    s = str(int(n))
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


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


def tiret(t, x, y, coul, texte, police=LEG):
    t.append(rf"\draw[{coul}, line width=1.3pt, dash pattern=on 4pt off 2.5pt] ({f2(x)},{f2(y)}) -- ({f2(x + 0.6)},{f2(y)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.75)},{f2(y)}) {{{texte}}};")


def accolade_haut(t, xa, xb, y, texte, coul=GRIS, police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul=GRIS, police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


# ---------------------------------------------------------------------------
# Symboles des circuits
# ---------------------------------------------------------------------------
def fil(t, *points):
    t.append(rf"\draw[{FIL}] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in points) + ";")


def rond(t, x, y, lettre=None, croix=False):
    t.append(rf"\draw[{FIL}, fill=white] ({f2(x)},{f2(y)}) circle ({R_ROND});")
    if croix:
        d = R_ROND * 0.7071
        t.append(rf"\draw[otInk, line width=0.75pt] ({f2(x - d)},{f2(y - d)}) -- ({f2(x + d)},{f2(y + d)}) ({f2(x - d)},{f2(y + d)}) -- ({f2(x + d)},{f2(y - d)});")
    if lettre:
        etiq(t, x, y, lettre, police=SYM, extra=", inner sep=0pt")


def pile_v(t, x, y, variable=False):
    """Pile (ou générateur) sur un fil vertical : grand trait fin (+) en haut."""
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x - 0.3)},{f2(y + 0.09)}) -- ({f2(x + 0.3)},{f2(y + 0.09)});")
    t.append(rf"\draw[otInk, line width=2.4pt] ({f2(x - 0.15)},{f2(y - 0.09)}) -- ({f2(x + 0.15)},{f2(y - 0.09)});")
    etiq(t, x - 0.36, y + 0.27, "$+$", ancre="east", police=r"\small", extra=", inner sep=0pt")
    if variable:  # générateur réglable : flèche oblique qui traverse le symbole
        t.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=1.8mm]}}] ({f2(x - 0.32)},{f2(y - 0.36)}) -- ({f2(x + 0.36)},{f2(y + 0.4)});")


def resistance_h(t, x, y, coul="otInk"):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=white] ({f2(x - 0.4)},{f2(y - 0.14)}) rectangle ({f2(x + 0.4)},{f2(y + 0.14)});")


def resistance_v(t, x, y, coul="otInk", demi=0.4):
    t.append(rf"\draw[{coul}, line width=0.9pt, fill=white] ({f2(x - 0.14)},{f2(y - demi)}) rectangle ({f2(x + 0.14)},{f2(y + demi)});")


def del_v(t, x, y):
    """DEL sur un fil vertical, sens passant vers le bas (le courant descend)."""
    t.append(rf"\draw[{FIL}, fill=white] ({f2(x - 0.22)},{f2(y + 0.2)}) -- ({f2(x + 0.22)},{f2(y + 0.2)}) -- ({f2(x)},{f2(y - 0.18)}) -- cycle;")
    t.append(rf"\draw[{FIL}] ({f2(x - 0.22)},{f2(y - 0.18)}) -- ({f2(x + 0.22)},{f2(y - 0.18)});")
    for d in (0.0, 0.17):
        t.append(rf"\draw[{COURANT}, line width=0.8pt, -{{Stealth[length=1.6mm]}}] ({f2(x + 0.27)},{f2(y + 0.06 - d)}) -- ({f2(x + 0.49)},{f2(y + 0.28 - d)});")


def point(t, x, y):
    t.append(rf"\fill[otInk] ({f2(x)},{f2(y)}) circle (2pt);")


def courant(t, x, y, sens, nom=None, cote="below", coul=COURANT, police=LEG, coul_txt="otOrange!75!black"):
    dx, dy = {"droite": (0.18, 0), "gauche": (-0.18, 0), "bas": (0, -0.18), "haut": (0, 0.18)}[sens]
    t.append(rf"\draw[{coul}, line width=1.1pt, -{{Stealth[length=2.4mm]}}] ({f2(x - dx)},{f2(y - dy)}) -- ({f2(x + dx)},{f2(y + dy)});")
    if nom:
        ancre, ex, ey = {"above": ("south", 0, 0.16), "below": ("north", 0, -0.16),
                         "right": ("west", 0.16, 0), "left": ("east", -0.16, 0)}[cote]
        etiq(t, x + ex, y + ey, nom, ancre=ancre, coul=coul_txt, police=police)


def afficheur(t, x, y, texte, ancre, coul="otInk"):
    """Écran d'un appareil de mesure : cadre arrondi et valeur affichée."""
    t.append(rf"\node[anchor={ancre}, draw=otInk!60, line width=0.7pt, rounded corners=2pt, fill=otNavy!6, text={coul}, font={AFF}, inner xsep=5pt, inner ysep=3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


# ---------------------------------------------------------------------------
# Exercice 1 : calculer U, R ou I avec la loi d'Ohm
# ---------------------------------------------------------------------------
E1_L, E1_H, E1_YP, E1_XR = 3.6, 2.0, 1.0, 1.8


def circuit_mesure(t, r_txt="$R$", a_txt=None, v_txt=None, coul_r="otInk", coul_a="otInk", coul_v="otInk", variable=False):
    L, H, yp, xr = E1_L, E1_H, E1_YP, E1_XR
    fil(t, (0, yp + 0.09), (0, H), (xr - 0.4, H))
    fil(t, (xr + 0.4, H), (L, H), (L, yp + R_ROND))
    fil(t, (L, yp - R_ROND), (L, 0), (0, 0), (0, yp - 0.09))
    pile_v(t, 0, yp, variable=variable)
    resistance_h(t, xr, H)
    rond(t, L, yp, "A")
    xg, xd, yv = xr - 0.75, xr + 0.75, H + 1.0
    fil(t, (xg, H), (xg, yv), (xr - R_ROND, yv))
    fil(t, (xr + R_ROND, yv), (xd, yv), (xd, H))
    point(t, xg, H)
    point(t, xd, H)
    rond(t, xr, yv, "V")
    etiq(t, xr, H - 0.24, r_txt, ancre="north", coul=coul_r, police=LEG)
    courant(t, xr, 0, "gauche", "$I$", "below")
    if a_txt:
        afficheur(t, L + 0.45, yp, a_txt, "west", coul_a)
    if v_txt:
        afficheur(t, xr, yv + 0.42, v_txt, "south", coul_v)


def ex1_enonce():
    t = debut()
    circuit_mesure(t)
    etiq(t, E1_L + 0.45, E1_YP, "ampèremètre", ancre="west", coul=GRIS, police=TXT)
    etiq(t, E1_XR + 0.9, E1_H + 1.0, "voltmètre", ancre="west", coul=GRIS, police=TXT)
    legende(t, -0.55, -0.75, [("otInk", r"Le voltmètre mesure la tension $U$ aux bornes"),
                              ("otInk", r"du résistor ; l’ampèremètre, l’intensité $I$.")], police=TXT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        circuit_mesure(t, rf"$R = {EX1_R1}\ \Omega$", "75 mA", f"{ecran(EX1_U1)} V", coul_v=VERT)
        lignes = [("otInk", r"$I = 75$ mA $= 0{,}075$ A"),
                  (VERT, rf"$U = {EX1_R1} \times 0{{,}}075 = {fixe(EX1_U1)}$ V")]
    elif qn == 2:
        circuit_mesure(t, rf"$R = {int(EX1_R2)}\ \Omega$", "15 mA", f"{ecran(EX1_U2)} V", coul_r=VERT)
        lignes = [("otInk", r"$I = 15$ mA $= 0{,}015$ A"),
                  (VERT, rf"$R = {fixe(EX1_U2)} \div 0{{,}}015 = {int(EX1_R2)}\ \Omega$")]
    else:
        circuit_mesure(t, r"$R = 1{,}5$ k$\Omega$", f"{ecran(EX1_I3 * 1000)} mA", f"{ecran(EX1_U3)} V", coul_a=VERT)
        lignes = [("otInk", r"$R = 1{,}5$ k$\Omega = 1\,500\ \Omega$"),
                  (VERT, rf"$I = {fixe(EX1_U3)} \div 1\,500 = 0{{,}}004$ A $= {fixe(EX1_I3 * 1000)}$ mA")]
    legende(t, -0.55, -0.75, lignes)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : caractéristique d'un résistor et d'une lampe
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    L, H, yp, xd = 3.4, 2.0, 1.0, 1.7
    fil(t, (0, yp + 0.09), (0, H), (L, H), (L, yp + R_ROND))
    fil(t, (L, yp - R_ROND), (L, 0), (xd + 0.55, 0))
    fil(t, (xd - 0.55, 0), (0, 0), (0, yp - 0.09))
    pile_v(t, 0, yp, variable=True)
    rond(t, L, yp, "A")
    # dipôle étudié D, voltmètre à ses bornes (en dessous)
    t.append(rf"\draw[otInk, line width=0.9pt, dash pattern=on 3pt off 2pt, fill=white] ({f2(xd - 0.55)},-0.3) rectangle ({f2(xd + 0.55)},0.3);")
    etiq(t, xd, 0, "$D$", police=LEG)
    xg, xdr, yv = xd - 0.85, xd + 0.85, -1.05
    fil(t, (xg, 0), (xg, yv), (xd - R_ROND, yv))
    fil(t, (xd + R_ROND, yv), (xdr, yv), (xdr, 0))
    point(t, xg, 0)
    point(t, xdr, 0)
    rond(t, xd, yv, "V")
    etiq(t, 0.55, yp, r"générateur\\réglable", ancre="west", coul=GRIS, police=PETIT, extra=", align=left")
    # les deux dipôles étudiés tour à tour
    x0 = 4.4
    etiq(t, x0, 2.15, r"Dipôle $D$ étudié :", ancre="west", coul="otInk", police=TXT)
    fil(t, (x0 + 0.1, 1.35), (x0 + 0.5, 1.35))
    fil(t, (x0 + 1.3, 1.35), (x0 + 1.7, 1.35))
    resistance_h(t, x0 + 0.9, 1.35)
    etiq(t, x0 + 1.85, 1.35, "1. résistor", ancre="west", police=TXT)
    fil(t, (x0 + 0.1, 0.45), (x0 + 0.9 - R_ROND, 0.45))
    fil(t, (x0 + 0.9 + R_ROND, 0.45), (x0 + 1.7, 0.45))
    rond(t, x0 + 0.9, 0.45, croix=True)
    etiq(t, x0 + 1.85, 0.45, "2. lampe", ancre="west", police=TXT)
    return fin(t)


class Graphe:
    """Repère gradué (sans quadrillage) : x en mA, y en V ; échelles kx et ky en cm par unité."""

    def __init__(self, t, kx, ky, xmax, ymax, xticks, yticks, xtitre=r"$I$ (mA)", ytitre=r"$U$ (V)"):
        self.t, self.kx, self.ky = t, kx, ky
        X, Y = xmax * kx, ymax * ky
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- ({f2(X)},0);")
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- (0,{f2(Y)});")
        for g in xticks:
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(g * kx)},0) -- ({f2(g * kx)},-0.08);")
            etiq(t, g * kx, -0.12, f"${g}$", ancre="north", coul=GRIS, police=PETIT)
        for g in yticks:
            t.append(rf"\draw[otInk, line width=0.7pt] (0,{f2(g * ky)}) -- (-0.08,{f2(g * ky)});")
            etiq(t, -0.12, g * ky, f"${g}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, 0, Y + 0.06, ytitre, ancre="south west", coul=GRIS, police=PETIT, extra=", xshift=-4pt")
        etiq(t, X + 0.1, 0, xtitre, ancre="west", coul=GRIS, police=PETIT)
        etiq(t, -0.12, -0.12, "$0$", ancre="north east", coul=GRIS, police=PETIT)
        self.X, self.Y = X, Y

    def cm(self, x, y):
        return f"({f2(float(x) * self.kx)},{f2(float(y) * self.ky)})"

    def pnt(self, x, y, coul=NAVY, r=0.065):
        self.t.append(rf"\fill[{coul}] {self.cm(x, y)} circle ({r});")

    def seg(self, xa, ya, xb, yb, style):
        self.t.append(rf"\draw[{style}] {self.cm(xa, ya)} -- {self.cm(xb, yb)};")

    def guides(self, x, y, coul=ORANGE):
        style = f"{coul}, line width=1pt, dash pattern=on 3pt off 2pt"
        self.t.append(rf"\draw[{style}] {self.cm(0, y)} -- {self.cm(x, y)} -- {self.cm(x, 0)};")


def graphe_resistor(t):
    g = Graphe(t, 0.11, 0.5, 56, 8.6, range(10, 51, 10), range(1, 9))
    g.seg(0, 0, 55, F(EX2_R * 55, 1000), f"{NAVY}, line width=1.4pt")
    for i, u in zip(EX2_I_MA, EX2_U):
        g.pnt(i, u)
    return g


def ex2_corrige(qn):
    t = debut()
    if qn in (1, 2, 3):
        g = graphe_resistor(t)
        y = -0.75
        if qn == 1:
            lignes = [("otInk", r"Les points sont alignés avec l’origine :"),
                      (VERT, r"$U$ est proportionnelle à $I$.")]
        elif qn == 2:
            i, u = EX2_I_MA[EX2_POINT], EX2_U[EX2_POINT]
            g.guides(i, u)
            g.pnt(i, u, ORANGE, 0.085)
            lignes = [("otInk", rf"Point (${i}$ mA ; ${fixe(u)}$ V) :"),
                      (VERT, rf"$R = \dfrac{{{fixe(u)}}}{{0{{,}}0{i}}} = {EX2_R}\ \Omega$")]
        else:
            i = EX2_I_LU * 1000
            g.guides(i, EX2_U_LU)
            g.pnt(i, EX2_U_LU, ORANGE, 0.085)
            etiq(t, 0.08, float(EX2_U_LU) * g.ky + 0.05, rf"${fixe(EX2_U_LU)}$ V", ancre="south west", coul="otOrange!75!black", police=PETIT)
            etiq(t, float(i) * g.kx + 0.06, 0.08, rf"${int(i)}$ mA", ancre="south west", coul="otOrange!75!black", police=PETIT)
            lignes = [(VERT, rf"$I = \dfrac{{{fixe(EX2_U_LU)}}}{{{EX2_R}}} = 0{{,}}036$ A $= {int(i)}$ mA")]
        legende(t, -0.55, y, lignes)
    else:
        g = Graphe(t, 0.02, 0.55, 305, 7.4, range(50, 301, 50), range(1, 8))
        pts = " ".join(g.cm(i, u) for i, u in zip(EX2_LAMPE_I_MA, EX2_LAMPE_U))
        t.append(rf"\draw[{VERT}, line width=1.4pt] plot[smooth, tension=0.55] coordinates {{{pts}}};")
        g.seg(0, 0, 300, 3, f"{GRIS}, line width=1.2pt, dash pattern=on 4pt off 2.5pt")
        for i, u in zip(EX2_LAMPE_I_MA, EX2_LAMPE_U):
            g.pnt(i, u)
        g.pnt(100, 1, ORANGE, 0.085)
        g.pnt(260, 6, ORANGE, 0.085)
        etiq(t, 100 * g.kx - 0.1, 1 * g.ky + 0.1, "A", ancre="south east", coul="otOrange!75!black", police=TXT)
        etiq(t, 260 * g.kx + 0.12, 6 * g.ky, "B", ancre="west", coul="otOrange!75!black", police=TXT)
        y = legende(t, -0.55, -0.75, [("otInk", r"A : $1{,}0 \div 0{,}100 = 10\ \Omega$"),
                                      ("otInk", r"B : $6{,}0 \div 0{,}260 \approx 23\ \Omega$")])
        tiret(t, -0.5, y - 0.2, GRIS, r"résistor de $10\ \Omega$ (droite)", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : résistance de protection d'une DEL
# ---------------------------------------------------------------------------
E3_L, E3_H, E3_YP, E3_XR = 3.6, 2.2, 1.1, 1.8


def circuit_del(t):
    L, H, yp, xr = E3_L, E3_H, E3_YP, E3_XR
    fil(t, (0, yp + 0.09), (0, H), (xr - 0.4, H))
    fil(t, (xr + 0.4, H), (L, H), (L, yp + 0.2))
    fil(t, (L, yp - 0.18), (L, 0), (0, 0), (0, yp - 0.09))
    pile_v(t, 0, yp)
    resistance_h(t, xr, H)
    del_v(t, L, yp)
    etiq(t, L + 0.6, yp, "DEL", ancre="west", police=TXT)
    etiq(t, 0.38, yp, rf"${fixe(EX3_U_PILE)}$ V", ancre="west", police=TXT)


def ex3_enonce():
    t = debut()
    circuit_del(t)
    etiq(t, E3_XR, E3_H + 0.2, "$R$", ancre="south", police=LEG)
    legende(t, -0.55, -0.55, [("otInk", r"DEL : $2{,}0$ V quand elle brille ;"),
                              ("otInk", r"intensité maximale $20$ mA.")], police=TXT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        k = 0.8
        xr = float(EX3_U_R) * k
        xt = float(EX3_U_PILE) * k
        t.append(rf"\filldraw[fill=otNavy!14, draw={NAVY}, line width=0.8pt] (0,0) rectangle ({f2(xr)},0.6);")
        t.append(rf"\filldraw[fill=otOrange!22, draw={ORANGE}, line width=0.8pt] ({f2(xr)},0) rectangle ({f2(xt)},0.6);")
        etiq(t, xr / 2, 0.3, rf"$U_R = {fixe(EX3_U_R)}$ V", coul=NAVY, police=LEG)
        etiq(t, (xr + xt) / 2, 0.3, rf"${fixe(EX3_U_DEL)}$ V", coul="otOrange!75!black", police=LEG)
        etiq(t, xr / 2, -0.1, "résistor", ancre="north", coul=GRIS, police=TXT)
        etiq(t, (xr + xt) / 2, -0.1, "DEL", ancre="north", coul=GRIS, police=TXT)
        accolade_haut(t, 0, xt, 0.75, rf"$U_{{\text{{pile}}}} = {fixe(EX3_U_PILE)}$ V", coul="otInk", police=LEG)
        legende(t, 0, -0.75, [(VERT, rf"$U_R = {fixe(EX3_U_PILE)} - {fixe(EX3_U_DEL)} = {fixe(EX3_U_R)}$ V")])
    elif qn == 2:
        circuit_del(t)
        etiq(t, E3_XR, E3_H + 0.2, rf"$U_R = {fixe(EX3_U_R)}$ V", ancre="south", coul=NAVY, police=LEG)
        etiq(t, E3_XR, E3_H - 0.24, rf"$R = {int(EX3_R)}\ \Omega$", ancre="north", coul=VERT, police=LEG)
        courant(t, E3_XR, 0, "gauche", "$I = 20$ mA", "below")
        legende(t, -0.55, -0.85, [(VERT, rf"$R = \dfrac{{{fixe(EX3_U_R)}}}{{0{{,}}020}} = {int(EX3_R)}\ \Omega$")])
    elif qn == 3:
        k, r0 = 0.03, 300
        X = lambda r: (r - r0) * k
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- ({f2(X(505))},0);")
        etiq(t, X(505) + 0.1, 0, r"$R$ ($\Omega$)", ancre="west", coul=GRIS, police=PETIT)
        # valeur calculée, au-dessus
        t.append(rf"\draw[{VERT}, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(X(EX3_R))},0) -- ({f2(X(EX3_R))},0.55);")
        etiq(t, X(EX3_R), 0.6, rf"calcul : ${int(EX3_R)}$", ancre="south", coul=VERT, police=PETIT)
        couleurs = {330: ROUGE, 390: VERT, 470: GRIS}
        notes = {330: "trop", 390: "choisie", 470: "moins vive"}
        for r in EX3_SERIE:
            c = couleurs[r]
            t.append(rf"\fill[{c}] ({f2(X(r))},0) circle (0.085);")
            etiq(t, X(r), -0.14, f"${r}$", ancre="north", coul=c, police=TXT)
            ma = EX3_I[r] * 1000
            etiq(t, X(r), -0.62, rf"${fixe(ma)}$ mA", ancre="north", coul=c, police=TXT)
            etiq(t, X(r), -1.08, notes[r], ancre="north", coul=c, police=PETIT)
        legende(t, -0.3, -1.75, [("otInk", r"intensité $I = U_R \div R$, à comparer à $20$ mA"),
                                 (VERT, r"$390\ \Omega$ : $I = 7{,}0 \div 390 \approx 0{,}018$ A")], police=TXT)
    else:
        k = 22.0
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- ({f2(0.3 * k + 0.25)},0);")
        etiq(t, 0.3 * k + 0.35, 0, r"$P$ (W)", ancre="west", coul=GRIS, police=PETIT)
        t.append(rf"\filldraw[fill=otGreen!30, draw={VERT}, line width=0.8pt] (0,0.12) rectangle ({f2(float(EX3_P) * k)},0.62);")
        for i, txt in enumerate(["0", "0{,}05", "0{,}1", "0{,}15", "0{,}2", "0{,}25", "0{,}3"]):
            v = F(i, 20)
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(float(v) * k)},0) -- ({f2(float(v) * k)},-0.08);")
            etiq(t, float(v) * k, -0.12, f"${txt}$", ancre="north", coul=GRIS, police=PETIT)
        xm = float(EX3_P_MAX) * k
        t.append(rf"\draw[{ROUGE}, line width=1.5pt] ({f2(xm)},0) -- ({f2(xm)},0.95);")
        etiq(t, xm, 1.0, r"maximum $0{,}25$ W", ancre="south", coul=ROUGE, police=PETIT)
        etiq(t, float(EX3_P) * k / 2, 0.37, r"$0{,}13$ W", coul=VERT, police=TXT)
        legende(t, -0.3, -0.7, [(VERT, r"$P = 7{,}0 \times 0{,}018 = 0{,}126$ W $\approx 0{,}13$ W"),
                                ("otInk", r"environ la moitié du maximum : le résistor convient")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 (type brevet) : le dégivrage de la lunette arrière
# ---------------------------------------------------------------------------
E4_PAS = 0.74


def ex4_enonce():
    t = debut()
    # vitre (trapèze), deux bandes conductrices et huit filaments horizontaux
    t.append(r"\filldraw[fill=otNavy!7, draw=otInk!70, line width=1pt, rounded corners=3pt] (0,0) -- (7.2,0) -- (6.4,3.2) -- (0.8,3.2) -- cycle;")
    xg, xd = 1.05, 6.15
    t.append(rf"\draw[otInk, line width=2.6pt] ({xg},0.35) -- ({xg},2.85);")
    t.append(rf"\draw[otInk, line width=2.6pt] ({xd},0.35) -- ({xd},2.85);")
    for k in range(EX4_N):
        y = 0.5 + k * 0.32
        t.append(rf"\draw[{ORANGE}, line width=1.1pt] ({xg},{f2(y)}) -- ({xd},{f2(y)});")
    # câbles vers la batterie
    yb = -1.0
    fil(t, (xg, 0.35), (xg, yb), (3.6 - 0.09, yb))
    fil(t, (3.6 + 0.09, yb), (xd, yb), (xd, 0.35))
    t.append(rf"\draw[otInk, line width=0.9pt] (3.51,{yb - 0.3}) -- (3.51,{yb + 0.3});")
    t.append(rf"\draw[otInk, line width=2.4pt] (3.69,{yb - 0.15}) -- (3.69,{yb + 0.15});")
    etiq(t, 3.47, yb + 0.3, "$+$", ancre="south east", police=r"\small", extra=", inner sep=1pt")
    etiq(t, 3.6, yb - 0.38, r"batterie $12$ V", ancre="north", police=TXT)
    etiq(t, 3.6, 3.42, r"$8$ filaments identiques de $6{,}0\ \Omega$", ancre="south", police=TXT)
    yl = yb - 1.05
    t.append(rf"\draw[otInk, line width=2.6pt] (0.3,{f2(yl)}) -- (0.9,{f2(yl)});")
    etiq(t, 1.05, yl, "bande conductrice", ancre="west", police=TXT, extra=", inner sep=0pt")
    t.append(rf"\draw[{ORANGE}, line width=1.1pt] (4.85,{f2(yl)}) -- (5.45,{f2(yl)});")
    etiq(t, 5.6, yl, "filament", ancre="west", police=TXT, extra=", inner sep=0pt")
    return fin(t)


def rails(t, coupe=None, fleches=True, coul_br=None):
    """Batterie à gauche, rail du haut et rail du bas, 8 filaments verticaux."""
    H, yp = 2.4, 1.2
    xs = [0.9 + k * E4_PAS for k in range(EX4_N)]
    fil(t, (0, yp + 0.09), (0, H), (xs[-1], H))
    fil(t, (0, yp - 0.09), (0, 0), (xs[-1], 0))
    pile_v(t, 0, yp)
    for k, x in enumerate(xs):
        if k == coupe:
            fil(t, (x, H), (x, yp + 0.4))
            fil(t, (x, yp - 0.4), (x, 0))
            t.append(rf"\draw[{ROUGE}, line width=0.9pt, fill=white] ({f2(x - 0.14)},{f2(yp - 0.4)}) rectangle ({f2(x + 0.14)},{f2(yp - 0.06)});")
            t.append(rf"\draw[{ROUGE}, line width=0.9pt, fill=white] ({f2(x - 0.14)},{f2(yp + 0.06)}) rectangle ({f2(x + 0.14)},{f2(yp + 0.4)});")
        else:
            fil(t, (x, H), (x, yp + 0.4))
            fil(t, (x, yp - 0.4), (x, 0))
            resistance_v(t, x, yp)
            if fleches:
                courant(t, x, H - 0.4, "bas")
        if k < EX4_N - 1:
            point(t, x, H)
            point(t, x, 0)
    return xs, H, yp


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        xs, H, yp = rails(t, coupe=5)
        etiq(t, xs[5], -0.15, "filament coupé", ancre="north", coul=ROUGE, police=PETIT)
        legende(t, -0.55, -0.75, [("otInk", r"Chaque filament est relié aux deux bornes"),
                                  ("otInk", r"de la batterie : ils sont en dérivation."),
                                  (VERT, r"Un filament coupé, les $7$ autres chauffent.")], police=TXT)
    elif qn == 2:
        L, H, yp = 3.4, 2.2, 1.1
        fil(t, (0, yp + 0.09), (0, H), (L, H), (L, yp + 0.4))
        fil(t, (L, yp - 0.4), (L, 0), (0, 0), (0, yp - 0.09))
        pile_v(t, 0, yp)
        resistance_v(t, L, yp)
        etiq(t, L - 0.25, yp, r"$6{,}0\ \Omega$", ancre="east", police=LEG)
        etiq(t, 0.38, yp, r"$12$ V", ancre="west", police=LEG)
        courant(t, L / 2, H, "droite", r"$I_1 = 2{,}0$ A", "above", coul=VERT, coul_txt=VERT)
        legende(t, -0.55, -0.4, [("otInk", r"un filament reçoit les $12$ V de la batterie"),
                                 (VERT, rf"$I_1 = \dfrac{{12}}{{6{{,}}0}} = 2{{,}}0$ A")], police=TXT)
    elif qn == 3:
        xs, H, yp = rails(t)
        courant(t, 0, H - 0.5, "haut", r"$I = 16$ A", "left", coul=VERT, coul_txt=VERT)
        accolade_haut(t, xs[0] - 0.15, xs[-1] + 0.15, H + 0.15, r"$8$ branches de $2{,}0$ A", coul="otOrange!75!black", police=TXT)
        legende(t, -0.55, -0.4, [(VERT, r"$I = 8 \times 2{,}0 = 16$ A (loi des nœuds)"),
                                 ("otInk", r"un filament coupé : $7 \times 2{,}0 = 14$ A")], police=TXT)
    elif qn == 4:
        k = 1 / 30
        w = EX4_P1 * k
        for i in range(EX4_N):
            t.append(rf"\filldraw[fill={ORANGE}!{22 if i % 2 == 0 else 38}, draw={ORANGE}, line width=0.8pt] ({f2(i * w)},0) rectangle ({f2((i + 1) * w)},0.6);")
            etiq(t, (i + 0.5) * w, 0.3, "$24$", police=PETIT)
        t.append(rf"\draw[otOrange!75!black, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] (0,0.75) -- ({f2(w)},0.75);")
        etiq(t, 0, 0.95, r"un filament : $12 \times 2{,}0 = 24$ W", ancre="south west", coul="otOrange!75!black", police=TXT)
        accolade_bas(t, 0, EX4_N * w, -0.1, rf"$8 \times 24 = {EX4_P}$ W", coul=VERT, police=LEG)
        legende(t, 0, -0.95, [(VERT, rf"$P = U \times I = 12 \times 16 = {EX4_P}$ W")], police=LEG)
    else:
        g = Graphe(t, 0.01, 0.033, 640, 128, range(120, 601, 120), range(20, 101, 20), xtitre=r"$t$ (s)", ytitre=r"$E$ (kJ)")
        g.seg(0, 0, 600, F(EX4_E, 1000), f"{VERT}, line width=1.4pt")
        g.guides(600, F(EX4_E, 1000))
        g.pnt(600, F(EX4_E, 1000), ORANGE, 0.085)
        etiq(t, 0.08, float(EX4_E) / 1000 * g.ky + 0.05, r"$115{,}2$ kJ", ancre="south west", coul="otOrange!75!black", police=PETIT)
        legende(t, -0.55, -0.75, [("otInk", r"$10$ min $= 600$ s"),
                                  (VERT, rf"$E = {EX4_P} \times 600 = 115\,200$ J"),
                                  (VERT, rf"$E = {EX4_P} \times \dfrac{{10}}{{60}} = 32$ Wh")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Loi d’Ohm};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e et 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer U, R ou I", "Tracer une caractéristique", "Protéger une DEL", "Type brevet : la lunette"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit graphique U = R × I à droite
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.95,0.85) -- (8.45,0.85);")
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.95,0.85) -- (5.95,3.45);")
    t.append(r"\draw[otNavy, line width=1.4pt] (5.95,0.85) -- (8.2,3.1);")
    for i in range(1, 5):
        t.append(rf"\fill[otNavy] ({5.95 + 0.5 * i:.2f},{0.85 + 0.5 * i:.2f}) circle (0.065);")
    t.append(r"\node[anchor=south west, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{8.5}{10}\selectfont] at (5.95,3.5) {$U$};")
    t.append(r"\node[anchor=north east, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{8.5}{10}\selectfont] at (8.45,0.75) {$I$};")
    return fin(t)


FIGURES = {
    "circuit-de-mesure-loi-d-ohm-amperemetre-et-voltmetre": ex1_enonce(),
    "loi-d-ohm-tension-9-v-pour-120-ohms-et-75-ma": ex1_corrige(1),
    "loi-d-ohm-resistance-220-ohms-pour-3-3-v-et-15-ma": ex1_corrige(2),
    "loi-d-ohm-intensite-4-ma-pour-1-5-kiloohm-et-6-v": ex1_corrige(3),
    "montage-pour-tracer-la-caracteristique-d-un-dipole": ex2_enonce(),
    "caracteristique-d-un-resistor-droite-passant-par-l-origine": ex2_corrige(1),
    "resistance-150-ohms-lue-sur-la-caracteristique": ex2_corrige(2),
    "lecture-graphique-36-ma-pour-5-4-v": ex2_corrige(3),
    "caracteristique-d-une-lampe-dipole-non-ohmique": ex2_corrige(4),
    "circuit-del-et-resistance-de-protection-pile-9-v": ex3_enonce(),
    "additivite-des-tensions-7-v-et-2-v": ex3_corrige(1),
    "resistance-de-protection-350-ohms": ex3_corrige(2),
    "choix-de-la-resistance-390-ohms-intensite-18-ma": ex3_corrige(3),
    "puissance-du-resistor-0-13-w": ex3_corrige(4),
    "degivrage-de-la-lunette-arriere-filaments-chauffants": ex4_enonce(),
    "huit-filaments-en-derivation-un-filament-coupe": ex4_corrige(1),
    "intensite-2-a-dans-un-filament-de-6-ohms": ex4_corrige(2),
    "loi-des-noeuds-intensite-16-a-dans-la-batterie": ex4_corrige(3),
    "puissance-192-w-de-la-lunette-arriere": ex4_corrige(4),
    "energie-115-200-j-en-10-minutes": ex4_corrige(5),
    "carte-exercices-loi-d-ohm": carte(),
}
