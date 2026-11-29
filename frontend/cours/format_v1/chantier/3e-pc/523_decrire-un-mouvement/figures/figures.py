# -*- coding: utf-8 -*-
"""Figures de la notion « Décrire un mouvement » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : les chronophotographies sont calculées à partir de lois horaires (positions à intervalles de temps égaux :
écarts constants, croissants ou décroissants), les graphiques v(t) et d(t) à partir de leurs points (V_*, D10) ;
les vitesses, distances et durées des exercices sont relues par verif_523.py.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flO/.style={otOrange,line width=1.1pt,-{Stealth[length=2.3mm]}},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  courbe/.style={otNavy,line width=1.2pt},
  posit/.style={otNavy},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"



PEAU, CHEVEUX, PANTALON = "orange!30!white", "brown!65!black", "blue!45!black"


def personnage(x, y, h=1.2, haut="otOrange!75", bras=None, assis=None, sens=1, cheveux=True):
    """Silhouette réaliste (formes pleines). Debout : pieds en (x, y). Assis : bassin en (x, y),
    assis="plie" (jambes pliées, pieds au sol) ou "tendu" (jambes allongées devant, comme sur une luge).
    bras : liste de 1 ou 2 points où vont les mains ; sens = 1 regarde vers la droite, -1 vers la gauche."""
    L = lambda f: f"{f * h:.3f}cm"
    s = ""
    if assis:
        yb = y
        if assis == "tendu":
            xp = x + sens * 0.5 * h
            s += f"\\draw[{PANTALON},line width={L(0.12)},line cap=round] ({x:.3f},{yb + 0.05 * h:.3f}) -- ({xp:.3f},{yb + 0.05 * h:.3f});\n"
            s += f"\\fill[black!80] ({xp + sens * 0.03 * h:.3f},{yb + 0.09 * h:.3f}) ellipse ({0.035 * h:.3f} and {0.07 * h:.3f});\n"
        else:
            xg = x + sens * 0.26 * h
            s += f"\\draw[{PANTALON},line width={L(0.12)},line cap=round,line join=round] ({x:.3f},{yb + 0.05 * h:.3f}) -- ({xg:.3f},{yb + 0.05 * h:.3f}) -- ({xg:.3f},{yb - 0.2 * h:.3f});\n"
            s += f"\\fill[black!80] ({xg + sens * 0.04 * h:.3f},{yb - 0.23 * h:.3f}) ellipse ({0.075 * h:.3f} and {0.035 * h:.3f});\n"
        y0 = yb - 0.45 * h
    else:
        y0 = y
        for dx in (-0.055, 0.055):
            s += f"\\draw[{PANTALON},line width={L(0.1)},line cap=round] ({x + dx * h:.3f},{y0 + 0.47 * h:.3f}) -- ({x + 1.4 * dx * h:.3f},{y0 + 0.06 * h:.3f});\n"
            s += f"\\fill[black!80] ({x + 1.4 * dx * h + sens * 0.03 * h:.3f},{y0 + 0.03 * h:.3f}) ellipse ({0.06 * h:.3f} and {0.03 * h:.3f});\n"
    s += f"\\fill[{haut},rounded corners={L(0.05)}] ({x - 0.11 * h:.3f},{y0 + 0.44 * h:.3f}) rectangle ({x + 0.11 * h:.3f},{y0 + 0.8 * h:.3f});\n"
    s += f"\\fill[{PEAU}] ({x:.3f},{y0 + 0.905 * h:.3f}) circle ({0.088 * h:.3f});\n"
    if cheveux:
        s += f"\\fill[{CHEVEUX}] ({x - 0.09 * h:.3f},{y0 + 0.92 * h:.3f}) arc[start angle=170,end angle=10,radius={0.092 * h:.3f}] -- cycle;\n"
    eg, ed = (x - 0.09 * h, y0 + 0.76 * h), (x + 0.09 * h, y0 + 0.76 * h)
    if not bras:
        cibles = [(x - 0.15 * h, y0 + 0.5 * h), (x + 0.15 * h, y0 + 0.5 * h)]
    elif len(bras) == 1:
        cibles = [bras[0], (x - sens * 0.15 * h, y0 + 0.5 * h)]
    else:
        cibles = list(bras)
    for t in cibles:
        e = ed if t[0] >= x else eg
        s += f"\\draw[{haut},line width={L(0.075)},line cap=round] ({e[0]:.3f},{e[1]:.3f}) -- ({t[0]:.3f},{t[1]:.3f});\n"
        s += f"\\fill[{PEAU}] ({t[0]:.3f},{t[1]:.3f}) circle ({0.04 * h:.3f});\n"
    return s


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== graphique générique (axes dessinés à la main)
def graphe(tmax, ymax, kt, ky, tpas, ypas, xlab, ylab):
    L, H = tmax * kt, ymax * ky
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,0) -- (0,{H + 0.35:.2f});\n"
    t = 0
    while t <= tmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * kt:.3f},0.06) -- ({t * kt:.3f},-0.06);\n\\node[leg,anchor=north] at ({t * kt:.3f},-0.08) {{${t:g}$}};\n"
        t += tpas
    y = ypas
    while y <= ymax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] (0.06,{y * ky:.3f}) -- (-0.06,{y * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{y * ky:.3f}) {{${y:g}$}};\n"
        y += ypas
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south] at (0,{H + 0.4:.2f}) {{{ylab}}};\n"
    return s


def ligne(pts, kt, ky):
    return "\\draw[courbe] " + " -- ".join(f"({t * kt:.3f},{v * ky:.3f})" for t, v in pts) + ";\n"


# ====================================================================== cours 1 et exercice 1 : le référentiel
def bonhomme(x, y, h=1.0, assis=False):
    """Personnage stylisé : pieds en (x, y), hauteur h."""
    r = 0.12 * h
    s = f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - r:.2f}) circle ({r:.3f});\n"
    if assis:
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - 2 * r:.2f}) -- ({x:.2f},{y + 0.45 * h:.2f}) -- ({x + 0.3 * h:.2f},{y + 0.45 * h:.2f}) -- ({x + 0.3 * h:.2f},{y + 0.1 * h:.2f});\n"
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + 0.68 * h:.2f}) -- ({x + 0.22 * h:.2f},{y + 0.58 * h:.2f});\n"
    else:
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - 2 * r:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f});\n"
        s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.15 * h:.2f},{y:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f}) -- ({x + 0.15 * h:.2f},{y:.2f});\n"
        s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.2 * h:.2f},{y + 0.5 * h:.2f}) -- ({x:.2f},{y + 0.68 * h:.2f}) -- ({x + 0.2 * h:.2f},{y + 0.5 * h:.2f});\n"
    return s


def referentiel(bus=False, texte=False):
    s = "\\draw[otInk!70,line width=0.8pt] (-0.3,0) -- (7.0,0);\n"
    coul = "otOrange!25" if bus else "otNavy!12"
    s += f"\\filldraw[fill={coul},draw=otInk!70,line width=0.8pt,rounded corners=4pt] (0,0.25) rectangle (4.2,1.75);\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!50,line width=0.5pt,rounded corners=2pt] (0.2,0.42) rectangle (2.05,1.6);\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!50,line width=0.5pt,rounded corners=2pt] (2.25,0.95) rectangle (3.95,1.6);\n"
    s += "\\fill[otInk!35,rounded corners=1.5pt] (0.62,0.5) rectangle (0.74,1.18);\n\\fill[otInk!35,rounded corners=1.5pt] (0.62,0.5) rectangle (1.3,0.6);\n"
    for xr in (0.8, 3.4):
        s += f"\\filldraw[fill=otInk!70,draw=otInk!70] ({xr:.2f},0.25) circle (0.24);\n"
    s += personnage(0.88, 0.62, 0.95, haut="otOrange!75", assis="plie", bras=[(1.28, 0.78)])
    s += "\\draw[flN] (1.0,2.05) -- (3.2,2.05);\n\\node[legN,anchor=south] at (2.1,2.12) {sens du mouvement};\n"
    if bus:
        s += "\\fill[brown!60!black] (5.85,0) rectangle (6.05,0.9);\n\\fill[green!45!black!70] (5.95,1.25) circle (0.45);\n"
        s += "\\node[leg,anchor=north] at (5.95,-0.05) {arbre};\n"
    else:
        s += personnage(5.95, 0.0, 1.35, haut="green!45!black!60", sens=-1)
        s += "\\node[leg,anchor=north] at (5.95,-0.05) {personne sur le quai};\n"
    s += "\\draw[rappel] (0.8,1.1) -- (-0.4,1.4);\n\\node[leg,anchor=east] at (-0.42,1.4) {passager};\n"
    if texte:
        autre = "à l’arbre" if bus else "au quai"
        veh = "au bus" if bus else "au train"
        s += f"\\node[legV,anchor=north] at (2.1,-0.55) {{passager : immobile par rapport {veh},\\\\en mouvement par rapport {autre}}};\n"
    return tikz(s)


FIGURES["c_referentiel"] = referentiel(texte=True)
FIGURES["en1_bus"] = referentiel(bus=True)
FIGURES["ex1_cor"] = referentiel(bus=True, texte=True)


# ====================================================================== cours 2 et exercice 2 : trajectoires
def para(i):                      # lancer : horizontal uniforme, vertical uniformément ralenti puis accéléré
    return 0.45 * i, 0.3 * (4 * i - 0.5 * i * i)


def trajectoires(mode="cours"):
    s = ""
    for i in range(9):
        x, y = para(i)
        s += f"\\fill[posit] ({x:.3f},{y:.3f}) circle (0.07);\n"
    for k in range(8):
        a = math.radians(90 - 45 * k)
        s += f"\\fill[posit] ({5.0 + 0.85 * math.cos(a):.3f},{1.15 + 0.85 * math.sin(a):.3f}) circle (0.07);\n"
    s += "\\fill[otInk!50] (5.0,1.15) circle (0.04);\n"
    for i in range(7):
        s += f"\\fill[posit] (7.6,{2.5 - 0.15 * i - 0.045 * i * i:.3f}) circle (0.07);\n"
    if mode == "cours":
        noms = ("curviligne", "circulaire", "rectiligne")
        style = "legN"
    elif mode == "cor":
        noms = ("A : curviligne", "B : circulaire\\\\uniforme", "C : rectiligne\\\\accéléré")
        style = "legV"
    else:
        noms = ("A", "B", "C")
        style = "legN"
    xs = (1.8, 5.0, 7.6)
    for x, n in zip(xs, noms):
        if mode == "en":
            s += f"\\node[{style},num,anchor=north] at ({x:.2f},-0.15) {{{n}}};\n"
        else:
            s += f"\\node[{style},anchor=north] at ({x:.2f},-0.15) {{{n}}};\n"
    s += "\\node[legG,anchor=north] at (4.3,{0}) {{positions repérées à intervalles de temps égaux}};\n".format(-1.25 if mode == "cor" else -0.75)
    return tikz(s)


FIGURES["c_trajectoires"] = trajectoires("cours")
FIGURES["en2_trajectoires"] = trajectoires("en")
FIGURES["ex2_cor"] = trajectoires("cor")


# ====================================================================== cours 3 : uniforme, accéléré, ralenti
CHRONO = {
    "uniforme": [1.2 * i for i in range(6)],
    "accéléré": [0.4 * i + 0.16 * i * i for i in range(6)],
    "ralenti": [6.0 - 0.4 * (5 - i) - 0.16 * (5 - i) ** 2 for i in range(6)],
}


def chrono():
    s = ""
    textes = {"uniforme": "uniforme : écarts égaux", "accéléré": "accéléré : écarts de plus en plus grands",
              "ralenti": "ralenti : écarts de plus en plus petits"}
    for r, (nom, xs) in enumerate(CHRONO.items()):
        y = -1.15 * r
        s += f"\\draw[otInk!25,line width=0.5pt] (-0.1,{y:.2f}) -- (6.25,{y:.2f});\n"
        for x in xs:
            s += f"\\fill[posit] ({x:.3f},{y:.2f}) circle (0.08);\n"
        s += f"\\draw[flN] (6.3,{y:.2f}) -- (6.9,{y:.2f});\n"
        s += f"\\node[legN,anchor=south west] at (-0.15,{y + 0.12:.2f}) {{{textes[nom]}}};\n"
    s += "\\node[legG,anchor=north] at (3.1,-2.5) {même durée $\\Delta t$ entre deux positions};\n"
    return tikz(s)


FIGURES["c_chrono"] = chrono()


# ====================================================================== cours 4 : graphique v(t) du tramway
V_TRAM = [(0, 0), (10, 10), (40, 10), (50, 0)]


def vt_tram():
    kt, kv = 0.12, 0.25
    s = graphe(60, 12, kt, kv, 10, 2, "$t$ (s)", "$v$ (m/s)") + ligne(V_TRAM, kt, kv)
    s += f"\\node[legO,anchor=west] at ({11 * kt:.2f},{4 * kv:.2f}) {{accéléré}};\n"
    s += f"\\node[legO,anchor=south] at ({25 * kt:.2f},{10 * kv + 0.05:.2f}) {{uniforme}};\n"
    s += f"\\node[legO,anchor=west] at ({47 * kt:.2f},{4 * kv:.2f}) {{ralenti}};\n"
    return tikz(s)


FIGURES["c_vt"] = vt_tram()


# ====================================================================== cours 5 : conversion
def conversion():
    s = "\\node[draw=otNavy,line width=0.8pt,rounded corners=3pt,minimum width=1.6cm,minimum height=0.8cm,leg] (A) at (0,0) {m/s};\n"
    s += "\\node[draw=otNavy,line width=0.8pt,rounded corners=3pt,minimum width=1.6cm,minimum height=0.8cm,leg] (B) at (4.5,0) {km/h};\n"
    s += "\\draw[flO] (0.9,0.25) .. controls (1.9,0.85) and (2.6,0.85) .. (3.6,0.25);\n\\node[legO,anchor=south] at (2.25,0.75) {$\\times\\ 3{,}6$};\n"
    s += "\\draw[flO] (3.6,-0.25) .. controls (2.6,-0.85) and (1.9,-0.85) .. (0.9,-0.25);\n\\node[legO,anchor=north] at (2.25,-0.75) {$\\div\\ 3{,}6$};\n"
    s += "\\node[legG,anchor=north] at (2.25,-1.35) {exemple : $10$ m/s $= 36$ km/h};\n"
    return tikz(s)


FIGURES["c_conversion"] = conversion()


# ====================================================================== exercice 3 : le palet de curling
P3 = [0, 2.0, 3.8, 5.4, 6.8, 8.0]            # positions en m, une toutes les secondes


def palet3(cor=False):
    s = "\\fill[blue!6] (-0.3,-0.35) rectangle (8.4,0.35);\n"
    for x in P3:
        s += f"\\fill[posit] ({x:.2f},0) circle (0.11);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.7) -- (1,0.7);\n\\draw[otInk!70,line width=0.6pt] (0,0.62) -- (0,0.78);\n\\draw[otInk!70,line width=0.6pt] (1,0.62) -- (1,0.78);\n"
    s += "\\node[leg,anchor=south] at (0.5,0.78) {$1$ m};\n"
    s += "\\node[leg,anchor=south] at (4.6,0.55) {une position toutes les secondes};\n"
    if cor:
        for a, b in zip(P3, P3[1:]):
            s += f"\\node[legV,anchor=north] at ({(a + b) / 2:.2f},-0.4) {{${fr(b - a)}$ m}};\n"
        s += "\\node[legV,anchor=north] at (4.0,-0.95) {écarts de plus en plus petits : mouvement rectiligne ralenti};\n"
    return tikz(s)


FIGURES["en3_palet"] = palet3()
FIGURES["ex3_cor"] = palet3(cor=True)


# ====================================================================== exercice 4 : le 100 m
D4, T4 = 100, 12.1


def piste4(cor=False):
    s = "\\fill[red!25!orange!35] (0,0) rectangle (8,0.8);\n\\draw[white,line width=1pt] (0,0.4) -- (8,0.4);\n"
    s += "\\draw[otInk!80,line width=1.2pt] (0.3,0) -- (0.3,0.8);\n\\draw[otInk!80,line width=1.2pt] (7.7,0) -- (7.7,0.8);\n"
    s += "\\node[leg,anchor=north] at (0.3,-0.05) {départ};\n\\node[leg,anchor=north] at (7.7,-0.05) {arrivée};\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0.3,1.1) -- (7.7,1.1);\n\\node[leg,anchor=south] at (4.0,1.15) {$100$ m};\n"
    s += "\\node[legN,anchor=north] at (4.0,-0.05) {chronomètre : $12{,}1$ s};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (4.0,-0.6) {$v = 100 \\div 12{,}1 \\approx 8{,}3$ m/s, soit environ $30$ km/h};\n"
    return tikz(s)


FIGURES["en4_piste"] = piste4()
FIGURES["ex4_cor"] = piste4(cor=True)


# ====================================================================== exercice 5 : le cycliste, graphique v(t)
V_VELO = [(0, 0), (20, 6), (80, 6), (100, 0)]


def velo5(cor=False):
    kt, kv = 0.07, 0.4
    s = graphe(100, 8, kt, kv, 20, 2, "$t$ (s)", "$v$ (m/s)") + ligne(V_VELO, kt, kv)
    if cor:
        s += f"\\node[legO,anchor=west] at ({22 * kt:.2f},{2.5 * kv:.2f}) {{accéléré}};\n"
        s += f"\\node[legO,anchor=south] at ({50 * kt:.2f},{6 * kv + 0.05:.2f}) {{uniforme : $6$ m/s}};\n"
        s += f"\\node[legO,anchor=east] at ({86 * kt:.2f},{2.5 * kv:.2f}) {{ralenti}};\n"
    return tikz(s)


FIGURES["en5_velo"] = velo5()
FIGURES["ex5_cor"] = velo5(cor=True)


# ====================================================================== exercice 6 : durées de trajets
TRAJETS6 = [("coureur", 4.5, 9), ("voiture", 16, 100), ("TGV", 430, 300)]     # km, km/h


def trajets6(cor=False):
    s = ""
    for i, (nom, d, v) in enumerate(TRAJETS6):
        y = 1.6 - 0.8 * i
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        s += f"\\draw[flN] (0,{y:.2f}) -- (4.2,{y:.2f});\n"
        s += f"\\node[leg,anchor=south] at (2.1,{y + 0.05:.2f}) {{${fr(d, 1 if d < 10 else 0)}$ km à ${v}$ km/h}};\n"
        if cor:
            t = d / v
            h = int(t)
            m = (t - h) * 60
            if h == 0:
                txt = f"$t = {fr(t, 2 if t < 0.3 else 1)}$ h $= {fr(m, 1 if m % 1 else 0)}$ min"
            else:
                txt = f"$t \\approx {fr(t, 2)}$ h $\\approx {h}$ h ${round(m)}$ min"
            s += f"\\node[legV,anchor=west] at (4.4,{y:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["en6_trajets"] = trajets6()
FIGURES["ex6_cor"] = trajets6(cor=True)


# ====================================================================== exercice 7 : la station spatiale
R_TERRE7, R_ORB7, T7_MIN = 6370, 6770, 92      # km, km, min
K7 = 1.5 / R_TERRE7


def iss7(cor=False):
    rt, ro = R_TERRE7 * K7, R_ORB7 * K7
    s = f"\\fill[blue!30] (0,0) circle ({rt:.3f});\n\\draw[otInk!55,line width=0.6pt,dashed] (0,0) circle ({ro:.3f});\n"
    s += "\\draw[rappel] (-0.85,-0.95) -- (-1.25,-1.35);\n\\node[legB,anchor=north east] at (-1.2,-1.35) {Terre};\n"
    a = math.radians(60)
    x, y = ro * math.cos(a), ro * math.sin(a)
    s += f"\\fill[otOrange!90!black] ({x:.3f},{y:.3f}) circle (0.07);\n"
    s += f"\\draw[flO] ({x:.3f},{y:.3f}) -- ({x - 0.8 * math.sin(a):.3f},{y + 0.8 * math.cos(a):.3f});\n"
    s += f"\\node[legO,anchor=west] at ({x + 0.12:.3f},{y + 0.05:.3f}) {{station}};\n"
    s += f"\\fill[otOrange!90!black] ({-ro:.3f},0) circle (0.07);\n\\draw[flO] ({-ro:.3f},0) -- ({-ro:.3f},-0.8);\n"
    b = math.radians(-40)
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) -- ({ro * math.cos(b):.3f},{ro * math.sin(b):.3f});\n\\fill[otInk!70] (0,0) circle (0.04);\n"
    s += f"\\node[leg,anchor=north west] at ({ro * math.cos(b) + 0.05:.3f},{ro * math.sin(b) - 0.02:.3f}) {{rayon de l’orbite :\\\\$6\\,770$ km}};\n"
    s += "\\node[legG,anchor=north] at (0.4,-1.95) {distances à l’échelle};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (0.4,-2.45) {trajectoire circulaire et vitesse de valeur constante :\\\\mouvement circulaire uniforme ; $v \\approx 27\\,700$ km/h};\n"
    return tikz(s)


FIGURES["en7_iss"] = iss7()
FIGURES["ex7_cor"] = iss7(cor=True)


# ====================================================================== exercice 8 : le kayak (vue du ciel)
V08, A8, VMAX8 = 1.0, 0.75, 2.5      # m/s, m/s², m/s : accélération jusqu'à 2 s, puis vitesse constante


def x8(t):
    t1 = (VMAX8 - V08) / A8
    if t <= t1:
        return V08 * t + 0.5 * A8 * t * t
    return V08 * t1 + 0.5 * A8 * t1 * t1 + VMAX8 * (t - t1)


K8 = [x8(t) for t in range(7)]
KM8 = 0.6


def kayak8(cor=False):
    s = f"\\fill[blue!8] (-0.35,-0.4) rectangle ({K8[-1] * KM8 + 0.35:.2f},0.4);\n"
    for x in K8:
        s += f"\\fill[posit] ({x * KM8:.3f},0) ellipse (0.17 and 0.055);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,-0.75) -- (1.2,-0.75);\n\\draw[otInk!70,line width=0.6pt] (0,-0.67) -- (0,-0.83);\n\\draw[otInk!70,line width=0.6pt] (1.2,-0.67) -- (1.2,-0.83);\n"
    s += "\\node[leg,anchor=west] at (1.29,-0.75) {$2$ m};\n"
    s += f"\\node[leg,anchor=east] at ({K8[-1] * KM8 + 0.35:.2f},-0.75) {{une position toutes les secondes}};\n"
    if cor:
        s += f"\\node[legO,anchor=south] at ({K8[2] * KM8 / 2:.2f},0.45) {{accéléré}};\n"
        s += f"\\node[legO,anchor=south] at ({(K8[2] + K8[6]) / 2 * KM8:.2f},0.45) {{uniforme : $2{{,}}5$ m en $1$ s}};\n"
    return tikz(s)


FIGURES["en8_kayak"] = kayak8()
FIGURES["ex8_cor"] = kayak8(cor=True)


# ====================================================================== exercice 9 : le contrôle de vitesse
D9, T9A, T9B, LIM9 = 25, 1.5, 2.0, 50          # m, s, s, km/h
K9 = 0.2


def radar9(cor=False):
    s = "\\fill[otInk!12] (0,0) rectangle (8.2,1.2);\n\\draw[white,line width=1.2pt,dash pattern=on 6pt off 5pt] (0,0.6) -- (8.2,0.6);\n"
    x1, x2 = 2.0, 2.0 + D9 * K9
    for x in (x1, x2):
        s += f"\\draw[red!70!black,line width=1.2pt] ({x:.2f},0) -- ({x:.2f},1.2);\n"
    s += "\\filldraw[fill=blue!55,draw=blue!70!black,rounded corners=3pt] (0.5,0.1) rectangle (1.5,0.5);\n"
    s += "\\fill[cyan!20] (1.12,0.15) -- (1.3,0.18) -- (1.3,0.42) -- (1.12,0.45) -- cycle;\n\\fill[cyan!20] (0.62,0.17) -- (0.72,0.16) -- (0.72,0.44) -- (0.62,0.43) -- cycle;\n"
    s += "\\fill[blue!40!black] (0.75,0.15) rectangle (1.1,0.45);\n\\draw[flN] (1.55,0.3) -- (1.9,0.3);\n"
    s += f"\\node[legR,anchor=south] at ({x1:.2f},1.25) {{ligne 1}};\n\\node[legR,anchor=south] at ({x2:.2f},1.25) {{ligne 2}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({x1:.2f},1.95) -- ({x2:.2f},1.95);\n\\node[leg,anchor=south] at ({(x1 + x2) / 2:.2f},2.0) {{$25$ m}};\n"
    s += "\\node[leg,anchor=north] at (4.5,-0.05) {voiture A : $1{,}5$ s entre les deux lignes ; voiture B : $2{,}0$ s};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (4.5,-0.55) {A : $16{,}7$ m/s $= 60$ km/h ; B : $12{,}5$ m/s $= 45$ km/h};\n"
    return tikz(s)


FIGURES["en9_radar"] = radar9()
FIGURES["ex9_cor"] = radar9(cor=True)


# ====================================================================== exercice 10 : le marathonien, graphique d(t)
D10 = [(0, 0), (30, 10)]          # min, km


def marathon10(cor=False):
    kt, kd = 0.22, 0.27
    s = graphe(30, 12, kt, kd, 5, 2, "$t$ (min)", "$d$ (km)") + ligne(D10, kt, kd)
    if cor:
        s += f"\\draw[rappel,dashed] ({30 * kt:.2f},0) -- ({30 * kt:.2f},{10 * kd:.2f}) -- (0,{10 * kd:.2f});\n"
        s += f"\\node[legV,anchor=north west,align=left] at ({1 * kt:.2f},{9.7 * kd:.2f}) {{droite : vitesse constante\\\\$10$ km en $30$ min : $20$ km/h}};\n"
    return tikz(s)


FIGURES["en10_marathon"] = marathon10()
FIGURES["ex10_cor"] = marathon10(cor=True)


# ====================================================================== exercice 11 : le saut en parachute, graphique v(t)
def v11(t):
    if t <= 12:
        return 50 * (1 - (1 - t / 12) ** 2)
    if t <= 45:
        return 50
    if t <= 50:
        return 50 - 45 * (t - 45) / 5
    return 5


def parachute11(cor=False):
    kt, kv = 0.11, 0.055
    s = graphe(70, 60, kt, kv, 10, 10, "$t$ (s)", "$v$ (m/s)")
    pts = [(t / 2, v11(t / 2)) for t in range(0, 141)]
    s += "\\draw[courbe] " + " -- ".join(f"({t * kt:.3f},{v * kv:.3f})" for t, v in pts) + ";\n"
    if cor:
        s += f"\\node[legO,anchor=west] at ({5.5 * kt:.2f},{25 * kv:.2f}) {{accéléré}};\n"
        s += f"\\node[legO,anchor=south] at ({28.5 * kt:.2f},{50 * kv + 0.05:.2f}) {{uniforme : $50$ m/s}};\n"
        s += f"\\node[legO,anchor=east] at ({44 * kt:.2f},{25 * kv:.2f}) {{ralenti}};\n"
        s += f"\\node[legO,anchor=south] at ({60 * kt:.2f},{5 * kv + 0.05:.2f}) {{uniforme}};\n"
    return tikz(s)


FIGURES["en11_parachute"] = parachute11()
FIGURES["ex11_cor"] = parachute11(cor=True)


# ====================================================================== exercice 12 : l'ascenseur de la tour, graphique v(t)
V_ASC = [(0, 0), (4, 8), (34, 8), (38, 0)]


def ascenseur12(cor=False):
    kt, kv = 0.18, 0.32
    s = graphe(40, 10, kt, kv, 5, 2, "$t$ (s)", "$v$ (m/s)") + ligne(V_ASC, kt, kv)
    if cor:
        s += f"\\node[legO,anchor=west] at ({5 * kt:.2f},{3 * kv:.2f}) {{accéléré}};\n"
        s += f"\\node[legO,anchor=south] at ({19 * kt:.2f},{8 * kv + 0.05:.2f}) {{uniforme : $8$ m/s}};\n"
        s += f"\\node[legO,anchor=east] at ({33 * kt:.2f},{3 * kv:.2f}) {{ralenti}};\n"
    return tikz(s)


FIGURES["en12_ascenseur"] = ascenseur12()
FIGURES["ex12_cor"] = ascenseur12(cor=True)
