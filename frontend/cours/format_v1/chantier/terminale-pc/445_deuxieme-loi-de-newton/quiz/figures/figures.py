# -*- coding: utf-8 -*-
r"""Figures du quiz « Deuxième loi de Newton » (physique-chimie Terminale, notion 445).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : vecteur(), pente(), axes_pente(), repere()). Couleurs du chapitre : forces
en orange, accélération en bleu marine, vitesse en gris ; dans les corrigés, ce que l'élève trouve est en vert.
Les longueurs des flèches sont CALCULÉES à partir des données (valeurs dans POINTS, relues par verif_quiz.py).
"""
import importlib.util
from math import atan, cos, degrees, exp, radians, sin, tan
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig445_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
vecteur, pente, axes_pente, repere = _c.vecteur, _c.pente, _c.axes_pente, _c.repere
G = 9.81


def f(x):
    return f"{x:.3f}"


def nombre(x, dec):
    return f"{x:.{dec}f}".replace(".", "{,}")


# ====================================================================== a1 : le culbuto
POINTS["a1"] = {"1": (0, 2.55), "2": (0, 1.45), "3": (0, 0.5), "4": (0.42, 0.62)}


def a1(corrige=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[hachures] (-1.8,-0.2) rectangle (1.8,0);\n\\draw[sol] (-1.8,0) -- (1.8,0);\n"
    s += "\\filldraw[draw=otInk!75,fill=otInk!20,line width=0.8pt] (-1.0,1.0) arc[start angle=180,end angle=360,radius=1.0] -- cycle;\n"
    s += "\\filldraw[draw=otInk!75,fill=otOrange!12,line width=0.8pt] (-1.0,1.0) .. controls (-1.0,1.7) and (-0.55,2.05) .. (-0.32,2.12) -- (0.32,2.12) .. controls (0.55,2.05) and (1.0,1.7) .. (1.0,1.0) -- cycle;\n"
    s += "\\filldraw[draw=otInk!75,fill=otOrange!12,line width=0.8pt] (0,2.55) circle (0.45);\n"
    for nom, (x, y) in POINTS["a1"].items():
        s += f"\\fill[otInk] ({x},{y}) circle (1.8pt);\n"
        if nom == "3":
            s += f"\\node[leg,font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont,anchor=east] at (-0.22,{y}) {{{nom}}};\n"
        else:
            s += f"\\node[leg,font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont,anchor=west] at ({f(x + 0.08)},{y}) {{{nom}}};\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.95,0.75) -- (1.55,1.0);\n"
    s += "\\node[legG,anchor=west,align=left] at (1.55,1.0) {base lestée\\\\(lourde)};\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.78,1.65) -- (1.55,2.1);\n"
    s += "\\node[legG,anchor=west,align=left] at (1.55,2.1) {corps creux\\\\(léger)};\n"
    if corrige:
        s += "\\draw[otGreenDark,line width=1.1pt] (0,0.5) circle (0.16);\n"
        s += "\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,-0.15) -- (0,0.3) (0,0.7) -- (0,1.33);\n"
        s += "\\node[legV,anchor=north,align=center] at (0,-0.3) {$G$ : sur l’axe de symétrie,\\\\près de la base lourde (point 3)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


# ====================================================================== a3 : barre et deux masses
POINTS["a3"] = {"m1": 2.0, "m2": 4.0, "L": 60.0}          # kg, kg, cm (m1 à gauche)


def a3(corrige=False):
    P = POINTS["a3"]
    e = 0.1                                                     # 1 cm réel -> 0,1 cm
    L = P["L"] * e
    xg = P["m2"] / (P["m1"] + P["m2"]) * L                     # distance à la masse m1
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=2pt] (0,0) -- ({f(L)},0);\n"
    s += "\\filldraw[solide] (0,0) circle (0.32);\n"
    s += f"\\filldraw[solide] ({f(L)},0) circle (0.45);\n"
    s += f"\\node[leg,anchor=south] at (0,0.38) {{${nombre(P['m1'], 1)}$ kg}};\n"
    s += f"\\node[leg,anchor=south] at ({f(L)},0.5) {{${nombre(P['m2'], 1)}$ kg}};\n"
    s += f"\\draw[otMuted,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] (0,-0.36) -- (0,-1.0) ({f(L)},-0.5) -- ({f(L)},-1.0);\n"
    s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.7mm]}}-{{Stealth[length=1.7mm]}}] (0,-0.9) -- ({f(L)},-0.9);\n"
    if corrige:
        s += f"\\node[leg,anchor=north] at ({f(L / 2 - 0.6)},-0.95) {{${nombre(P['L'], 0)}$ cm}};\n"
    else:
        s += f"\\node[leg,anchor=north] at ({f(L / 2)},-0.95) {{${nombre(P['L'], 0)}$ cm (barre de masse négligeable)}};\n"
    if corrige:
        s += f"\\fill[otGreenDark] ({f(xg)},0) circle (2.6pt);\n\\node[legV,anchor=south] at ({f(xg)},0.12) {{$G$}};\n"
        s += f"\\draw[otGreenDark,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] ({f(xg)},-0.12) -- ({f(xg)},-2.0);\n"
        s += f"\\draw[otGreenDark,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] (0,-1.45) -- (0,-2.0) ({f(L)},-1.45) -- ({f(L)},-2.0);\n"
        for x0, x1 in ((0, xg), (xg, L)):
            s += f"\\draw[otGreenDark,line width=0.5pt,{{Stealth[length=1.7mm]}}-{{Stealth[length=1.7mm]}}] ({f(x0)},-1.9) -- ({f(x1)},-1.9);\n"
            s += f"\\node[legV,anchor=north] at ({f((x0 + x1) / 2)},-1.95) {{${nombre((x1 - x0) / e, 0)}$ cm}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a3_enonce"] = a3(False)
FIGURES["a3_corrige"] = a3(True)


# ====================================================================== a5 : objet suspendu au rétroviseur d'une voiture qui accélère
POINTS["a5"] = {"theta": 15.0}                             # inclinaison du fil (degrés)


def a5(corrige=False):
    th = radians(POINTS["a5"]["theta"])
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[draw=otInk!70,fill=otRule!25,line width=0.8pt,rounded corners=4pt] (0,0.45) rectangle (5.6,3.6);\n"
    for xr in (1.1, 4.5):
        s += f"\\filldraw[draw=otInk!80,fill=otInk!55,line width=0.6pt] ({xr},0.45) circle (0.42);\n"
    s += "\\fill[hachures] (-0.6,-0.17) rectangle (6.4,0.03);\n\\draw[sol] (-0.6,0.03) -- (6.4,0.03);\n"
    A = (3.3, 3.6)
    Lf = 2.0
    M = (A[0] - Lf * sin(th), A[1] - Lf * cos(th))
    s += f"\\draw[otMuted,line width=0.45pt,dash pattern=on 2pt off 1.5pt] ({f(A[0])},{f(A[1])}) -- ({f(A[0])},{f(A[1] - 2.25)});\n"
    s += f"\\draw[otInk!80,line width=0.8pt] ({f(A[0])},{f(A[1])}) -- ({f(M[0])},{f(M[1])});\n"
    s += f"\\filldraw[draw=otInk!80,fill=otOrange!50,line width=0.6pt] ({f(M[0])},{f(M[1])}) circle (0.13);\n"
    s += f"\\draw[otInk!60,line width=0.45pt] ({f(A[0])},{f(A[1] - 0.75)}) arc[start angle=-90,end angle={f(-90 - degrees(th))},radius=0.75];\n"
    s += f"\\node[legG] at ({f(A[0] - 0.95 * sin(th / 2))},{f(A[1] - 0.95 * cos(th / 2))}) {{$\\theta$}};\n"
    s += "\\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (1.8,4.0) -- (3.8,4.0);\n"
    s += "\\node[legG,anchor=west] at (3.85,4.0) {sens du mouvement};\n"
    if corrige:
        k = 1.0                                                # longueur du poids
        Tl = k / cos(th)
        s += f"\\draw[vecV] ({f(M[0])},{f(M[1])}) -- ++(0,{f(-k)});\n"
        s += f"\\node[legV,anchor=east] at ({f(M[0] - 0.1)},{f(M[1] - k / 2)}) {{$\\vec{{P}}$}};\n"
        s += f"\\node[legV,anchor=east] at ({f(M[0] + 0.5 * sin(th) - 0.1)},{f(M[1] + 0.5 * cos(th))}) {{$\\vec{{T}}$}};\n"
        s += f"\\draw[vecV] ({f(M[0])},{f(M[1])}) -- ++({f(Tl * sin(th))},{f(Tl * cos(th))});\n"
        sf = k * tan(th)
        s += f"\\draw[vecV,densely dashed] ({f(M[0])},{f(M[1])}) -- ++({f(sf * 2)},0);\n"
        s += f"\\node[legV,anchor=west,align=left] at ({f(M[0] + 2 * sf + 0.08)},{f(M[1] - 0.25)}) {{$\\vec{{P}} + \\vec{{T}}$}};\n"
        s += "\\node[legV,anchor=north,align=center] at (2.8,-0.3) {référentiel terrestre : $\\vec{P} + \\vec{T} = m\\,\\vec{a}$\\\\(flèche agrandie 2 fois) ; $\\vec{a}$ vers l’avant :\\\\la voiture accélère ; $\\tan\\theta = a/g$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== b1 : cycliste dans un rond-point (vue de dessus)
def b1(corrige=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[draw=otInk!55,fill=otGreen!12,line width=0.6pt] (0,0) circle (1.2);\n"
    s += "\\fill[otRule!45,even odd rule] (0,0) circle (2.5) (0,0) circle (1.25);\n"
    s += "\\draw[otInk!55,line width=0.6pt] (0,0) circle (2.5);\n"
    s += "\\filldraw[draw=otInk!55,fill=otGreen!12,line width=0.6pt] (0,0) circle (1.2);\n"
    s += "\\fill[otInk] (0,0) circle (1.4pt); \\node[legG,anchor=north] at (0,-0.08) {centre};\n"
    s += "\\filldraw[draw=otNavy,fill=otNavy!25,line width=0.6pt] (0,1.85) circle (0.13);\n"
    s += "\\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (60:2.8) arc[start angle=60,end angle=110,radius=2.8];\n"
    if not corrige:
        s += "\\node[legN,anchor=south] at (0,2.05) {cycliste};\n"
        s += "\\node[legG,anchor=north] at (0,-2.6) {vue de dessus};\n"
        return s + "\\end{tikzpicture}"
    s += "\\draw[otMuted,line width=1.1pt,-{Stealth[length=2.4mm]}] (0,1.85) -- (-1.25,1.85);\n"
    s += "\\node[legG,anchor=south] at (-1.0,1.92) {$\\vec{v}$};\n"
    s += "\\draw[vecV] (0,1.85) -- (0,0.75);\n"
    s += "\\node[legV,anchor=west] at (0.12,1.5) {$\\sum\\vec{F}$};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-2.6) {$\\vec{v}$ change de direction : $\\vec{a}$ vers le centre,\\\\donc $\\sum\\vec{F} = m\\,\\vec{a} \\neq \\vec{0}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


# ====================================================================== b2 : palet de hockey qui ralentit (figures de choix)
def b2_panneau(cas, vert=False):
    st, lg = ("vecV", "legV") if vert else ("vecO", "legO")
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!8] (-1.7,-0.2) rectangle (1.7,0);\n\\draw[otInk!60,line width=0.6pt] (-1.7,0) -- (1.7,0);\n"
    s += "\\filldraw[draw=otInk!85,fill=otInk!70,line width=0.6pt,rounded corners=1pt] (-0.42,0) rectangle (0.42,0.26);\n"
    gy = 0.13
    s += "\\draw[otMuted,line width=0.7pt,-{Stealth[length=2mm]}] (-0.8,1.55) -- (0.6,1.55);\n"
    s += "\\node[legG,anchor=west] at (0.62,1.55) {mouvement};\n"
    s += f"\\draw[{st}] (0,{gy}) -- (0,{gy + 0.95});\n\\node[{lg},anchor=east] at (-0.08,{gy + 0.8}) {{$\\vec{{R}}$}};\n"
    s += f"\\draw[{st}] (0,{gy}) -- (0,{gy - 0.95});\n\\node[{lg},anchor=east] at (-0.08,{gy - 0.8}) {{$\\vec{{P}}$}};\n"
    if cas in ("a", "b"):
        s += f"\\draw[{st}] (0,{gy}) -- (-0.95,{gy});\n\\node[{lg},anchor=south] at (-0.85,{gy + 0.05}) {{$\\vec{{f}}$}};\n"
    if cas == "b":
        s += f"\\draw[{st}] (0,{gy}) -- (1.3,{gy});\n\\node[{lg},anchor=south] at (1.15,{gy + 0.05}) {{$\\vec{{F}}$}};\n"
    if cas == "d":
        s += f"\\draw[{st}] (0,{gy}) -- (0.95,{gy});\n\\node[{lg},anchor=south] at (0.85,{gy + 0.05}) {{$\\vec{{f}}$}};\n"
    s += "\\path (0,-1.0) -- (0,1.75);\n"
    return s + "\\end{tikzpicture}"


for _c4 in "abcd":
    FIGURES["b2_" + _c4] = b2_panneau(_c4)
FIGURES["b2_corrige"] = b2_panneau("a", vert=True).replace("\\path (0,-1.0) -- (0,1.75);\n", "") .replace(
    "\\end{tikzpicture}", "\\draw[vecN] (-0.9,-1.25) -- (-1.6,-1.25);\n\\node[legN,anchor=west] at (-0.82,-1.25) {$\\vec{a}$ : vers l’arrière};\n"
    "\\node[legV,anchor=north,align=center] at (0,-1.55) {$\\vec{P} + \\vec{R} = \\vec{0}$ ; $\\sum\\vec{F} = \\vec{f}$,\\\\opposée au mouvement : le palet ralentit};\n\\end{tikzpicture}")


# ====================================================================== b3 : luge tirée sur la neige
POINTS["b3"] = {"m": 15.0, "F": 30.0, "f": 6.0}


def b3(corrige=False):
    P = POINTS["b3"]
    k = 0.08                                                   # cm par newton
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!6] (-3.0,-0.25) rectangle (3.6,0);\n\\draw[otInk!60,line width=0.6pt] (-3.0,0) -- (3.6,0);\n"
    s += "\\draw[otInk!80,line width=1.0pt,rounded corners=2pt] (-1.2,0.05) -- (0.9,0.05) .. controls (1.15,0.05) and (1.2,0.25) .. (1.1,0.35);\n"
    s += "\\filldraw[draw=otNavy,fill=otNavy!15,line width=0.7pt] (-1.0,0.18) rectangle (0.8,0.55);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (0.8,0.36) -- (0.95,0.36) (2.35,0.36) -- (3.2,0.36);\n\\node[legG,anchor=west] at (3.25,0.36) {corde};\n"
    gx, gy = -0.1, 0.36
    s += f"\\node[pt] at ({gx},{gy}) {{}};\n"
    s += f"\\draw[vecO] ({gx},{gy}) -- ({f(gx + P['F'] * k)},{gy});\n"
    s += f"\\node[legO,anchor=south] at ({f(gx + P['F'] * k - 0.6)},{gy + 0.08}) {{$\\vec{{F}}$ : ${nombre(P['F'], 0)}$ N}};\n"
    s += f"\\draw[vecO] ({gx},{gy}) -- ({f(gx - P['f'] * k)},{gy});\n"
    s += f"\\node[legO,anchor=south] at ({f(gx - 0.45)},0.62) {{$\\vec{{f}}$ : ${nombre(P['f'], 1)}$ N}};\n"
    s += "\\node[legG,anchor=north,align=center] at (0.3,-0.35) {poids et réaction de la neige :\\\\verticaux, ils se compensent};\n"
    if corrige:
        som = P["F"] - P["f"]
        s += f"\\draw[vecV] ({gx},1.3) -- ({f(gx + som * k)},1.3);\n"
        s += f"\\node[legV,anchor=west] at ({f(gx + som * k + 0.08)},1.3) {{$\\sum\\vec{{F}}$ : ${nombre(som, 0)}$ N}};\n"
        s += f"\\draw[vecN] ({gx},1.85) -- ({f(gx + 1.0)},1.85);\n"
        s += f"\\node[legN,anchor=west] at ({f(gx + 1.08)},1.85) {{$\\vec{{a}}$ : ${nombre(som / P['m'], 1)}$ m/s$^2$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


# ====================================================================== b5 : deux wagonnets
POINTS["b5"] = {"mA": 300.0, "mB": 200.0, "F": 800.0}


def b5(corrige=False):
    P = POINTS["b5"]
    k = 1 / 400                                                # cm par newton
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.7pt] (-3.4,0) -- (4.2,0);\n"
    for x0, x1, nom, m in ((-3.0, -1.1, "B", P["mB"]), (-0.6, 1.6, "A", P["mA"])):
        s += f"\\filldraw[solide] ({x0},0.2) rectangle ({x1},1.0);\n"
        s += f"\\node[leg] at ({f((x0 + x1) / 2)},0.6) {{{nom} : ${nombre(m, 0)}$ kg}};\n"
        for xr in (x0 + 0.35, x1 - 0.35):
            s += f"\\filldraw[draw=otInk!80,fill=otInk!55,line width=0.5pt] ({f(xr)},0.12) circle (0.12);\n"
    s += "\\draw[otInk!75,line width=1.2pt] (-1.1,0.5) -- (-0.6,0.5);\n"
    s += f"\\draw[vecO] (1.6,0.6) -- ({f(1.6 + P['F'] * k)},0.6);\n"
    s += f"\\node[legO,anchor=south] at ({f(1.6 + P['F'] * k - 0.6)},0.68) {{$\\vec{{F}}$ : ${nombre(P['F'], 0)}$ N}};\n"
    s += "\\node[legG,anchor=north] at (0.4,-0.1) {rails horizontaux, frottements négligés};\n"
    if corrige:
        a = P["F"] / (P["mA"] + P["mB"])
        T = P["mB"] * a
        s += "\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (-3.2,0.0) rectangle (1.8,1.2);\n"
        s += "\\node[legV,anchor=north] at (0.4,-0.95) {système \\{A + B\\} : attache intérieure, $F = (m_A + m_B)\\,a$};\n"
        s += f"\\draw[vecV] (-1.1,1.55) -- ({f(-1.1 + T * k)},1.55);\n"
        s += f"\\node[legV,anchor=west] at ({f(-1.1 + T * k + 0.08)},1.55) {{$\\vec{{T}}$ sur B : ${nombre(T, 0)}$ N}};\n"
        s += f"\\draw[otGreenDark,line width=0.4pt,dash pattern=on 1.5pt off 1.5pt] (-1.1,0.55) -- (-1.1,1.5);\n"
        s += f"\\node[legN,anchor=north] at (0.4,-0.55) {{$a = {nombre(a, 1)}$ m/s$^2$ pour les deux wagonnets}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== c1 : luge sur une pente sans frottement
POINTS["c1"] = {"alpha": 12.0, "m": 30.0}
_A1 = POINTS["c1"]["alpha"]
FIGURES["c1_enonce"] = pente(_A1, ()).replace("{$\\alpha$}", "{$\\alpha = 12^\\circ$}")
_Pl = 1.6
FIGURES["c1_corrige"] = pente(_A1, [(r"$\vec{P}$", -90, _Pl, 1, -0.05), (r"$\vec{R}$", 90 + _A1, round(_Pl * cos(radians(_A1)), 3), 1, 0.0)],
                              vert=True).replace("{$\\alpha$}", "{$\\alpha = 12^\\circ$}").replace(
    "\\end{tikzpicture}",
    "\\node[legN,anchor=north,align=center] at (2.9,-0.85) {$\\vec{a}$ le long de la pente, vers le bas :\\\\$a = g\\sin\\alpha \\approx 2{,}0$ m/s$^2$, sans la masse};\n"
    "\\end{tikzpicture}")
_g1 = (3.6 * cos(radians(_A1)) - 0.35 * sin(radians(_A1)), 3.6 * sin(radians(_A1)) + 0.35 * cos(radians(_A1)))
FIGURES["c1_corrige"] = FIGURES["c1_corrige"].replace(
    "\\node[legN,anchor=north,align=center] at (2.9,-0.85)",
    f"\\draw[vecN] ({f(_g1[0] - 0.95 * cos(radians(_A1)))},{f(_g1[1] - 0.95 * sin(radians(_A1)) + 0.75)}) -- ++({f(-0.9 * cos(radians(_A1)))},{f(-0.9 * sin(radians(_A1)))});\n"
    f"\\node[legN] at ({f(_g1[0] - 1.45 * cos(radians(_A1)))},{f(_g1[1] - 1.45 * sin(radians(_A1)) + 1.05)}) {{$\\vec{{a}}$}};\n"
    "\\node[legN,anchor=north,align=center] at (2.9,-0.85)")


# ====================================================================== c2 : grue qui soulève une caisse
POINTS["c2"] = {"m": 120.0, "a": 0.50}


def c2(corrige=False):
    P = POINTS["c2"]
    k = 1 / 1000                                               # cm par newton
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.9pt] (0,3.6) -- (0,2.45);\n"
    s += "\\draw[otInk!80,line width=1.0pt] (0,2.45) arc[start angle=90,end angle=-200,radius=0.12];\n"
    s += "\\draw[otInk!60,line width=0.7pt] (0,2.2) -- (-0.55,1.2) (0,2.2) -- (0.55,1.2);\n"
    s += "\\filldraw[draw=otInk!80,fill=otOrange!25,line width=0.8pt] (-0.75,0.4) rectangle (0.75,1.2);\n"
    s += "\\node[pt] at (0,0.8) {};\n"
    s += "\\node[leg,anchor=west] at (0.85,0.6) {caisse : $120$ kg};\n"
    s += "\\node[legG,anchor=west] at (0.15,3.3) {câble de la grue};\n"
    s += "\\draw[vecN] (-1.4,0.5) -- (-1.4,1.5);\n\\node[legN,anchor=east,align=right] at (-1.5,1.0) {$a = 0{,}50$ m/s$^2$\\\\vers le haut};\n"
    if corrige:
        T = P["m"] * (G + P["a"])
        Pp = P["m"] * G
        s += f"\\draw[vecV] (0,0.8) -- (0,{f(0.8 + T * k)});\n"
        s += f"\\node[legV,anchor=west] at (0.12,1.0) {{$\\vec{{T}}$}};\n"
        s += f"\\draw[vecV] (0,0.8) -- (0,{f(0.8 - Pp * k)});\n"
        s += f"\\node[legV,anchor=west] at (0.12,{f(0.8 - Pp * k + 0.1)}) {{$\\vec{{P}}$}};\n"
        s += "\\node[legV,anchor=north,align=center] at (0,-0.55) {$T - P = m\\,a$ : $T = m\\,(g + a) \\approx 1{,}24 \\times 10^{3}$ N\\\\$T$ un peu plus grande que $P$ (flèches à l’échelle)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)


# ====================================================================== c3 : lancer du marteau (vue de dessus)
POINTS["c3"] = {"m": 7.26, "R": 1.2, "v": 20.0}


def c3(corrige=False):
    R = 2.4                                                    # 1,2 m -> 2,4 cm
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) circle ({R});\n"
    s += "\\filldraw[draw=otNavy,fill=otNavy!20,line width=0.7pt] (0,0) circle (0.32);\n"
    s += "\\node[legN,anchor=north] at (0,-0.38) {lanceur};\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (0.32,0) -- ({R - 0.17},0);\n"
    s += f"\\filldraw[draw=otInk!85,fill=otInk!60,line width=0.6pt] ({R},0) circle (0.17);\n"
    s += f"\\node[leg,anchor=west] at ({R + 0.25},-0.05) {{boulet}};\n"
    s += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=2.2mm]}}] (-35:{R + 0.35}) arc[start angle=-35,end angle=-10,radius={R + 0.35}];\n"
    if not corrige:
        s += "\\node[legG,anchor=south,align=center] at (1.3,0.06) {câble\\\\$1{,}2$ m};\n"
        s += "\\node[legG,anchor=north] at (0,-2.65) {vue de dessus};\n"
        return s + "\\end{tikzpicture}"
    s += f"\\draw[vecV] ({R},0) -- ({R - 1.3},0);\n"
    s += f"\\node[legV,anchor=south] at ({R - 1.0},0.06) {{$\\vec{{T}}$}};\n"
    s += f"\\draw[otMuted,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({R},0) -- ({R},1.1);\n"
    s += f"\\node[legG,anchor=west] at ({R + 0.08},0.85) {{$\\vec{{v}}$}};\n"
    s += f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 3pt off 2pt] ({R},1.2) -- ({R},2.6);\n"
    s += f"\\node[legV,anchor=west,align=left] at ({R + 0.12},2.25) {{câble lâché :\\\\départ selon $\\vec{{v}}$}};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-2.65) {$T = m\\,\\dfrac{v^2}{R} \\approx 2{,}4 \\times 10^{3}$ N, vers le centre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)


# ====================================================================== c4 : méthode d'Euler (corrigé)
POINTS["c4"] = {"m": 0.020, "k": 0.050, "dt": 0.1}


def euler_c4(n):
    P = POINTS["c4"]
    v, vs = 0.0, [0.0]
    for _ in range(n):
        a = G - P["k"] / P["m"] * v
        v = v + a * P["dt"]
        vs.append(v)
    return vs


def c4_corrige():
    P = POINTS["c4"]
    ex, ey = 3.0, 0.75                                         # cm par s, cm par m/s
    vlim = P["m"] * G / P["k"]
    s = "\\begin{tikzpicture}\n" + repere(2.0, 4.6, ex, ey, "$t$ (s)", "$v$ (m/s)", [0, 0.5, 1, 1.5, 2], [0, 1, 2, 3, 4]).replace("{0.5}", "{0,5}").replace("{1.5}", "{1,5}")
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{f(vlim * ey)}) -- ({f(2.0 * ex)},{f(vlim * ey)});\n"
    s += f"\\node[legG,anchor=south east] at ({f(2.0 * ex)},{f(vlim * ey + 0.05)}) {{vitesse limite $\\dfrac{{m\\,g}}{{k}} \\approx {nombre(vlim, 1)}$ m/s}};\n"
    pts = " ".join(f"({f(t * ex)},{f(vlim * (1 - exp(-P['k'] / P['m'] * t)) * ey)})" for t in [2.0 * i / 60 for i in range(61)])
    s += f"\\draw[otNavy!45,line width=0.8pt] plot[smooth] coordinates {{{pts}}};\n"
    for i, v in enumerate(euler_c4(20)):
        s += f"\\fill[otNavy] ({f(i * P['dt'] * ex)},{f(v * ey)}) circle (1.6pt);\n"
    v3 = euler_c4(3)[3]
    s += f"\\draw[otGreenDark,line width=1.0pt] ({f(0.3 * ex)},{f(v3 * ey)}) circle (0.14);\n"
    s += f"\\node[legV,anchor=west] at ({f(0.3 * ex + 0.25)},{f(v3 * ey - 0.3)}) {{après 3 pas : $v \\approx {nombre(v3, 2)}$ m/s}};\n"
    s += f"\\node[legN,anchor=west,align=left] at ({f(0.95 * ex)},0.5) {{points : méthode d’Euler\\\\trait : solution exacte}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c4_corrige"] = c4_corrige()


# ====================================================================== c5 : voiture garée dans une rue en pente
POINTS["c5"] = {"alpha": 10.0, "m": 1000.0}
_A5 = POINTS["c5"]["alpha"]
FIGURES["c5_enonce"] = pente(_A5, ()).replace("{$\\alpha$}", "{$\\alpha = 10^\\circ$}")
_P5 = 2.2
FIGURES["c5_corrige"] = pente(_A5, [(r"$\vec{P}$", -90, _P5, 1, -0.05), (r"$\vec{R}$", 90 + _A5, round(_P5 * cos(radians(_A5)), 3), 1, 0.0),
                                    (r"$\vec{f}$", _A5, round(_P5 * sin(radians(_A5)), 3), 1, -0.67)],
                              vert=True).replace("{$\\alpha$}", "{$\\alpha = 10^\\circ$}").replace(
    "\\end{tikzpicture}",
    "\\node[legV,anchor=north,align=center] at (2.9,-1.55) {immobile : $\\vec{P} + \\vec{R} + \\vec{f} = \\vec{0}$ (flèches à l’échelle)\\\\$f = m\\,g\\sin\\alpha \\approx 1{,}7 \\times 10^{3}$ N, vers le haut de la pente};\n\\end{tikzpicture}")


# ====================================================================== épreuve : le tramway
POINTS["ex"] = {"m": 4.0e4, "vmax": 12.0, "t1": 10.0, "tfin": 20.0, "f": 6.0e3, "R": 30.0, "v_virage": 18 / 3.6}


def ex_vt(corrige=False):
    P = POINTS["ex"]
    s = r"""\begin{tikzpicture}
\begin{axis}[otWeb, """ + ("grid=none, " if corrige else "grid=both, minor grid style={otRule!45,line width=0.25pt}, minor y tick num=1, ") + r"""width=6.6cm, height=4.4cm,
  xmin=0, xmax=22, ymin=0, ymax=15, xtick={0,2,...,20}, ytick={0,4,8,12},
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
"""
    if corrige:
        s += r"\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,0) -- (axis cs:10,0) (axis cs:10,0) -- (axis cs:10,12);" + "\n"
        s += r"\node[legV,anchor=north west,align=left] at (axis cs:10.4,9.5) {pente :\\$a = \dfrac{12}{10} = 1{,}2$ m/s$^2$};" + "\n"
    s += f"\\addplot[otNavy,line width=1.3pt] coordinates {{(0,0) ({P['t1']:.0f},{P['vmax']:.0f}) ({P['tfin']:.0f},{P['vmax']:.0f})}};\n"
    return s + "\\end{axis}\n\\end{tikzpicture}"


FIGURES["ex_enonce"] = ex_vt(False)
FIGURES["x2_corrige"] = ex_vt(True)


def x6(corrige=False):
    P = POINTS["ex"]
    th = atan(P["vmax"] / P["t1"] / G) if corrige else 0.0
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[hachures] (-1.6,3.0) rectangle (1.6,3.22);\n\\draw[sol] (-1.6,3.0) -- (1.6,3.0);\n"
    A = (0.0, 3.0)
    L = 2.3
    M = (A[0] - L * sin(th), A[1] - L * cos(th))
    s += f"\\draw[otNavy!80,line width=1.4pt] ({f(A[0])},{f(A[1])}) -- ({f(M[0])},{f(M[1])});\n"
    s += f"\\draw[otNavy!80,line width=1.6pt] ({f(M[0])},{f(M[1] - 0.22)}) circle (0.22);\n"
    s += "\\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (-1.6,3.6) -- (-0.4,3.6);\n"
    s += "\\node[legG,anchor=west] at (-0.35,3.6) {sens du mouvement};\n"
    if not corrige:
        s += f"\\node[legN,anchor=west] at (0.35,{f(M[1] - 0.2)}) {{poignée (tramway à l’arrêt)}};\n"
        s += "\\node[legG,anchor=north] at (0,-0.1) {barre du plafond, vue de côté};\n"
        return s + "\\end{tikzpicture}"
    Gp = (M[0], M[1] - 0.22)
    s += f"\\draw[otMuted,line width=0.45pt,dash pattern=on 2pt off 1.5pt] ({f(A[0])},{f(A[1])}) -- ({f(A[0])},{f(A[1] - 2.9)});\n"
    s += f"\\draw[otGreenDark,line width=0.6pt] ({f(A[0])},{f(A[1] - 1.5)}) arc[start angle=-90,end angle={f(-90 - degrees(th))},radius=1.5];\n"
    s += f"\\node[legV,anchor=west] at ({f(A[0] + 0.08)},{f(A[1] - 1.35)}) {{$\\theta \\approx 7^\\circ$}};\n"
    k = 1.3
    s += f"\\draw[vecV] ({f(Gp[0])},{f(Gp[1])}) -- ++(0,{f(-k)});\n"
    s += f"\\node[legV,anchor=east] at ({f(Gp[0] - 0.1)},{f(Gp[1] - k + 0.15)}) {{$\\vec{{P}}$}};\n"
    s += f"\\draw[vecV] ({f(Gp[0])},{f(Gp[1])}) -- ++({f(k / cos(th) * sin(th))},{f(k)});\n"
    s += f"\\node[legV,anchor=east] at ({f(Gp[0] - 0.1)},{f(Gp[1] + k - 0.35)}) {{$\\vec{{T}}$}};\n"
    s += f"\\draw[vecV,densely dashed] ({f(Gp[0])},{f(Gp[1])}) -- ++({f(4 * k * tan(th))},0);\n"
    s += f"\\node[legV,anchor=west,align=left] at ({f(Gp[0] + 4 * k * tan(th) + 0.1)},{f(Gp[1] - 0.2)}) {{$\\vec{{P}} + \\vec{{T}} = m\\,\\vec{{a}}$\\\\(agrandie 4 fois)}};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-1.05) {$\\tan\\theta = \\dfrac{a}{g} = \\dfrac{1{,}2}{9{,}81}$ :\\\\la poignée penche vers l’arrière};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x6_enonce"] = x6(False)
FIGURES["x6_corrige"] = x6(True)


def x7_corrige():
    R = 2.5
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (200:{R + 0.12}) arc[start angle=200,end angle=340,radius={R + 0.12}];\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (200:{R - 0.12}) arc[start angle=200,end angle=340,radius={R - 0.12}];\n"
    s += "\\fill[otInk] (0,0) circle (1.4pt); \\node[legG,anchor=south] at (0,0.08) {centre du virage};\n"
    s += f"\\filldraw[draw=otNavy,fill=otNavy!20,line width=0.6pt] (-0.55,{-R - 0.16}) rectangle (0.55,{-R + 0.16});\n"
    s += f"\\node[pt] at (0,{-R}) {{}};\n"
    s += f"\\draw[vecV] (0,{-R}) -- (0,{-R + 1.3});\n"
    s += f"\\node[legV,anchor=west] at (0.1,{-R + 0.95}) {{$\\vec{{F}}$ (rails)}};\n"
    s += f"\\draw[otMuted,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (0.6,{-R}) -- (1.6,{-R});\n"
    s += f"\\node[legG,anchor=north] at (1.3,{-R - 0.08}) {{$\\vec{{v}}$}};\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{-R - 0.55}) {{$F = m\\,\\dfrac{{v^2}}{{R}} = 4{{,}}0 \\times 10^{{4}} \\times \\dfrac{{5{{,}}0^2}}{{30}} \\approx 3{{,}}3 \\times 10^{{4}}$ N}};\n"
    s += f"\\node[legG,anchor=north] at (0,{-R - 1.35}) {{vue de dessus}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x7_corrige"] = x7_corrige()

# Dans les corrigés, le vert « réponse » est écrit en clair (otGreenDark), comme le demande le contrôle des quiz
for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
