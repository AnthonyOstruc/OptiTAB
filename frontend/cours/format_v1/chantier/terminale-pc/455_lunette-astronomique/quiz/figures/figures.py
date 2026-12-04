# -*- coding: utf-8 -*-
r"""Figures du quiz « Lunette astronomique » (physique-chimie Terminale, notion 455).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, axe, lentille, rayon) ; ajouts : cote,
coteN, coteV (cotes à deux flèches), plan (plan focal), image (image intermédiaire), tube, guide.
Tracés de rayons CALCULÉS (lentilles minces : rayon par le centre non dévié, faisceau parallèle → point du plan focal
image, faisceau issu d'un point du plan focal objet → faisceau parallèle) ; valeurs dans POINTS, relues par
verif_quiz.py. Énoncés et choix sans vert ; lumière en orange, images en bleu marine.
"""
import importlib.util
from math import atan, degrees, radians, tan
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig455_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  plan/.style={otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt},
  guide/.style={otMuted,line width=0.4pt,dash pattern=on 1.5pt off 1.5pt},
  image/.style={otNavy,line width=1.3pt,-{Stealth[length=2mm]}},
  fleche/.style={otOrange!85!black,line width=0.8pt,-{Stealth[length=2mm]}},
  tube/.style={fill=otSky!30,draw=otNavy!75,line width=0.7pt},
}
"""
FIGURES = {}
POINTS = {}

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"y label style={at={(rel axis cs:0,1)},anchor=south}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, clip=false, xmajorgrids=false, ymajorgrids=false, ")


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def p(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def virgule(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def axe(x0, x1, y=0.0):
    return f"\\draw[axe] {p(x0, y)} -- {p(x1, y)};\n"


def lent(x, h, h_haut=None):
    return f"\\draw[lentille] {p(x, -h)} -- {p(x, h if h_haut is None else h_haut)};\n"


def entree(x0, y0, x1, y1):
    """Rayon incident avec une flèche de sens au milieu du segment."""
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    return f"\\draw[rayon] {p(x0, y0)} -- {p(x1, y1)};\n\\draw[fleche] {p(x0, y0)} -- {p(xm, ym)};\n"


# ====================================================================== lunette afocale générique
def lunette(f1, f2, a_deg, hs, xmin, xend, h1, h2, sortie="ok", conv=None):
    """Faisceau parallèle incliné de a_deg (descendant) → B1 dans le plan focal image de l'objectif (x = f1),
    puis oculaire en x2 = f1 + f2. sortie : ok (parallèle à B1O2, montant), horiz, desc (penté vers le bas),
    conv (rayons qui convergent en conv). Renvoie (code, données)."""
    ta = tan(radians(a_deg))
    yb = -f1 * ta
    x2 = f1 + f2
    pente = {"ok": -yb / f2, "horiz": 0.0, "desc": yb / f2}.get(sortie)
    s = axe(xmin - 0.15, xend + 0.15)
    s += lent(0, h1) + lent(x2, h2)
    ys2 = []
    for yi in hs:
        s += entree(xmin, yi - xmin * ta, 0, yi)
        sl = (yb - yi) / f1
        y2 = yb + f2 * sl
        ys2.append(y2)
        s += f"\\draw[rayon] {p(0, yi)} -- {p(f1, yb)} -- {p(x2, y2)};\n"
        if sortie == "conv":
            xc, yc = conv
            pc = (yc - y2) / (xc - x2)
            s += f"\\draw[rayon] {p(x2, y2)} -- {p(xend, y2 + pc * (xend - x2))};\n"
        else:
            s += f"\\draw[rayon] {p(x2, y2)} -- {p(xend, y2 + pente * (xend - x2))};\n"
    return s, {"f1": f1, "f2": f2, "ta": ta, "yb": yb, "x2": x2, "y2": ys2, "pente": pente}


# ====================================================================== quiz 1 : rappels et lunette afocale
A1 = {"C": 12.5, "fcm": 8.0, "k": 0.3}           # 1 cm réel ↔ 0,3 unité


def a1_corrige():
    fl = A1["fcm"] * A1["k"]
    s = axe(-2.75, 3.55)
    s += lent(0, 1.0)
    for yi in (0.6, 0.0, -0.6):
        s += entree(-2.0, yi, 0, yi)
        s += f"\\draw[rayon] {p(0, yi)} -- {p(3.3, yi - 3.3 * yi / fl)};\n"
    for x in (-fl, fl):
        s += f"\\fill[otInk] {p(x, 0)} circle (1.5pt);\n"
    s += f"\\node[leg,anchor=north] at {p(-fl, -0.08)} {{$F$}};\n"
    s += f"\\node[leg,anchor=north] at {p(fl, -0.32)} {{$F'$}};\n"
    s += f"\\node[leg,anchor=north east] at {p(-0.06, -0.04)} {{$O$}};\n"
    s += f"\\node[leg,anchor=south] at {p(0, 1.05)} {{$C = 12{{,}}5\\ \\delta$}};\n"
    s += f"\\draw[guide] {p(fl, -0.62)} -- {p(fl, -1.3)};\n"
    s += f"\\draw[coteV] {p(0, -1.3)} -- {p(fl, -1.3)};\n"
    s += f"\\node[legV,anchor=north] at {p(fl / 2, -1.36)} {{$f' = \\dfrac{{1}}{{12{{,}}5}} = 0{{,}}080\\ \\mathrm{{m}} = 8{{,}}0\\ \\mathrm{{cm}}$}};\n"
    POINTS["a1"] = {"fl": fl}
    return fig(s)


A2 = {"f": 2.4, "a": 14.0, "hs": (0.75, 0.0, -0.75), "xmin": -2.0, "xc_c": 3.3}


def a2_cibles():
    fl, ta = A2["f"], tan(radians(A2["a"]))
    return {"a": (fl, -fl * ta), "b": (fl, 0.0), "c": (A2["xc_c"], -A2["xc_c"] * ta), "d": (fl, fl * ta)}


def a2_fig(mode, cor=False):
    fl, ta, xmin = A2["f"], tan(radians(A2["a"])), A2["xmin"]
    xc, yc = a2_cibles()[mode]
    s = "" if cor else "\\useasboundingbox (-2.3,-1.7) rectangle (3.95,1.45);\n"
    s += axe(-2.2, 3.85)
    s += f"\\draw[plan] {p(fl, -1.25)} -- {p(fl, 1.15)};\n"
    s += lent(0, 1.1)
    s += f"\\fill[otInk] {p(fl, 0)} circle (1.4pt);\n"
    for yi in A2["hs"]:
        s += entree(xmin, yi - xmin * ta, 0, yi)
        sl = (yc - yi) / xc
        xe = xc + (0.35 if cor else 0.45)
        s += f"\\draw[rayon] {p(0, yi)} -- {p(xe, yi + sl * xe)};\n"
    s += f"\\node[legG,anchor=north] at {p(fl, -1.3)} {{plan focal image}};\n"
    if cor:
        yb = -fl * ta
        s += f"\\draw[image] {p(fl, 0)} -- {p(fl, yb)};\n"
        s += f"\\draw[otGreenDark,line width=0.7pt] {p(-1.25, 0)} arc[start angle=180,end angle={180 - A2['a']:.2f},radius=1.25];\n"
        s += f"\\node[legV] at {p(-1.56, 0.19)} {{$\\alpha$}};\n"
        s += f"\\node[legN,anchor=north east] at {p(fl - 0.07, yb - 0.06)} {{$B_1$}};\n"
        s += f"\\node[legN,anchor=south west] at {p(fl + 0.05, 0.06)} {{$A_1 = F'$}};\n"
        s += f"\\node[legV,anchor=west,align=left] at {p(fl + 0.55, -0.62)} {{$A_1B_1 = f'\\tan\\alpha$}};\n"
    return fig(s)


A3 = {"f": 7.0, "OA": -10.5, "h": 1.5, "kx": 0.2, "ky": 0.4}


def a3_conj():
    f1, oa = A3["f"], A3["OA"]
    oap = 1 / (1 / f1 + 1 / oa)
    return oap, oap / oa


def a3_fig(cor=False):
    kx, ky = A3["kx"], A3["ky"]
    fl, xa, h = A3["f"] * kx, A3["OA"] * kx, A3["h"] * ky
    oap, gam = a3_conj()
    xi, yi = oap * kx, gam * A3["h"] * ky
    s = axe(-2.6, 4.8)
    s += lent(0, 1.35)
    s += f"\\draw[image] {p(xa, 0)} -- {p(xa, h)};\n"
    for x in (-fl, fl):
        s += f"\\fill[otInk] {p(x, 0)} circle (1.5pt);\n"
    s += f"\\node[leg,anchor=north east] at {p(-fl - 0.07, -0.06)} {{$F$}};\n"
    s += f"\\node[leg,anchor=south west] at {p(fl + 0.07, 0.05)} {{$F'$}};\n"
    s += f"\\node[leg,anchor=north east] at {p(-0.06, -0.04)} {{$O$}};\n"
    s += f"\\node[legN,anchor=north] at {p(xa, -0.06)} {{$A$}};\n"
    s += f"\\node[legN,anchor=east] at {p(xa - 0.06, h)} {{$B$}};\n"
    yc = -1.62
    s += f"\\draw[guide] {p(xa, -0.38)} -- {p(xa, yc)};\n\\draw[guide] {p(fl, -0.38)} -- {p(fl, yc)};\n"
    s += f"\\draw[cote] {p(xa, yc)} -- {p(0, yc)};\n\\draw[cote] {p(0, yc)} -- {p(fl, yc)};\n"
    s += f"\\node[legG,anchor=north] at {p(xa / 2, yc - 0.05)} {{$10{{,}}5\\ \\mathrm{{cm}}$}};\n"
    s += f"\\node[legG,anchor=north] at {p(fl / 2 + 0.1, yc - 0.05)} {{$f' = 7{{,}}0\\ \\mathrm{{cm}}$}};\n"
    if cor:
        # 1 : parallèle à l'axe puis par F' ; 2 : par O ; 3 : par F puis parallèle à l'axe
        s += f"\\draw[rayon] {p(xa, h)} -- {p(0, h)} -- {p(xi, yi)};\n"
        s += f"\\draw[rayon] {p(xa, h)} -- {p(xi, yi)};\n"
        s += f"\\draw[rayon] {p(xa, h)} -- {p(0, yi)} -- {p(xi, yi)};\n"
        s += f"\\draw[image] {p(xi, 0)} -- {p(xi, yi)};\n"
        s += f"\\node[legN,anchor=north west] at {p(xi + 0.05, -0.04)} {{$A'$}};\n"
        s += f"\\node[legN,anchor=west] at {p(xi + 0.08, yi)} {{$B'$}};\n"
        s += f"\\draw[guide] {p(xi, 0)} -- {p(xi, 0.55)};\n"
        s += f"\\draw[coteV] {p(0, 0.45)} -- {p(xi, 0.45)};\n"
        s += f"\\node[legV,anchor=south] at {p(xi / 2 + 0.5, 0.5)} {{$\\overline{{OA'}} = 21\\ \\mathrm{{cm}}$}};\n"
    POINTS["a3"] = {"fl": fl, "xa": xa, "h": h, "xi": xi, "yi": yi}
    return fig(s)


A4 = {"f1": 4.0, "f2": 1.0, "a": 6.0, "hs": (0.5, 0.0, -0.5)}


def a4_corrige():
    s, d = lunette(A4["f1"], A4["f2"], A4["a"], A4["hs"], -1.6, 6.5, 0.8, 0.8)
    f1, x2, yb = d["f1"], d["x2"], d["yb"]
    s += f"\\draw[image] {p(f1, 0)} -- {p(f1, yb)};\n\\fill[otNavy] {p(f1, 0)} circle (1.6pt);\n"
    s += f"\\node[legV,anchor=south] at {p(f1, 0.08)} {{$F'_1 = F_2$}};\n"
    s += f"\\node[legN,anchor=north,align=center] at {p(2.4, -0.62)} {{$A_1B_1$ :\\\\image intermédiaire\\\\renversée}};\n"
    s += f"\\node[leg,anchor=south] at {p(0, 0.85)} {{objectif $L_1$}};\n"
    s += f"\\node[leg,anchor=south] at {p(x2, 0.85)} {{oculaire $L_2$}};\n"
    s += f"\\node[legG,anchor=north,align=center] at {p(-0.85, -0.85)} {{faisceau\\\\parallèle}};\n"
    s += f"\\node[legV,anchor=north,align=center] at {p(6.05, -0.92)} {{faisceau parallèle :\\\\œil au repos}};\n"
    s += f"\\draw[coteV] {p(0, -1.95)} -- {p(x2, -1.95)};\n"
    s += f"\\node[legV,anchor=north] at {p(x2 / 2, -2.0)} {{$O_1O_2 = f'_1 + f'_2$}};\n"
    POINTS["a4"] = d
    return fig(s)


A5 = {"C1": 2.5, "C2": 25.0, "k": 0.1, "a": 4.0}


def a5_enonce():
    s = "\\draw[otInk!60,line width=2.2pt] (-0.6,-1.0) -- (6.2,-1.0);\n"
    for x, nom, c in ((0.8, "L_{\\mathrm{A}}", "2{,}5"), (4.8, "L_{\\mathrm{B}}", "25")):
        s += f"\\draw[otInk!60,line width=1.4pt] {p(x, -0.72)} -- {p(x, -1.0)};\n"
        s += lent(x, 0.7)
        s += f"\\node[leg,anchor=south] at {p(x, 0.75)} {{lentille ${nom}$ : ${c}\\ \\delta$}};\n"
    s += "\\draw[cote] (0.8,-0.25) -- (4.8,-0.25);\n"
    s += "\\node[legN,anchor=south] at (2.8,-0.2) {$d = \\ ?$};\n"
    s += "\\node[legG,anchor=north] at (2.8,-1.1) {banc d’optique};\n"
    return fig(s)


def a5_corrige():
    k = A5["k"]
    f1, f2 = 100 / A5["C1"] * k, 100 / A5["C2"] * k          # 40 cm et 4,0 cm
    s, d = lunette(f1, f2, A5["a"], (0.45, 0.0, -0.45), -1.3, 5.6, 0.75, 0.55)
    x2, yb = d["x2"], d["yb"]
    s += f"\\fill[otNavy] {p(f1, 0)} circle (1.5pt);\n"
    s += f"\\node[leg,anchor=south,align=center] at {p(0, 0.8)} {{objectif $L_{{\\mathrm{{A}}}}$\\\\$f'_1 = 40\\ \\mathrm{{cm}}$}};\n"
    s += f"\\node[leg,anchor=south,align=center] at {p(x2, 0.62)} {{oculaire $L_{{\\mathrm{{B}}}}$\\\\$f'_2 = 4{{,}}0\\ \\mathrm{{cm}}$}};\n"
    s += f"\\node[legN,anchor=south] at {p(f1 - 0.55, 0.06)} {{$F'_1 = F_2$}};\n"
    s += f"\\draw[guide] {p(f1, -0.35)} -- {p(f1, -1.05)};\n"
    s += f"\\draw[coteV] {p(0, -1.0)} -- {p(f1, -1.0)};\n\\draw[coteV] {p(f1, -1.0)} -- {p(x2, -1.0)};\n"
    s += f"\\node[legV,anchor=north] at {p(f1 / 2, -1.05)} {{$40\\ \\mathrm{{cm}}$}};\n"
    s += f"\\node[legV,anchor=north] at {p(f1 + f2 / 2 + 0.3, -1.05)} {{$4{{,}}0\\ \\mathrm{{cm}}$}};\n"
    s += f"\\draw[coteV] {p(0, -1.65)} -- {p(x2, -1.65)};\n"
    s += f"\\node[legV,anchor=north] at {p(x2 / 2, -1.7)} {{$d = f'_1 + f'_2 = 44\\ \\mathrm{{cm}}$}};\n"
    POINTS["a5"] = {"f1": f1, "f2": f2, **d}
    return fig(s)


# ====================================================================== quiz 2 : le grossissement
B1 = {"L": 4.2, "D1": 0.75, "D2": 1.5, "foc": 600, "oc": 24}


def b1_fig(cor=False):
    s = ""
    for yc, D, nom in ((1.6, B1["D1"], "75/600"), (-0.7, B1["D2"], "150/600")):
        L = B1["L"]
        s += f"\\fill[otOrange!22] {p(-1.5, yc - D / 2)} rectangle {p(0, yc + D / 2)};\n"
        for t in (-0.3, 0.3):
            s += f"\\draw[fleche] {p(-1.5, yc + t * D)} -- {p(-0.9, yc + t * D)};\n"
        s += f"\\filldraw[tube] {p(0, yc - D / 2)} rectangle {p(L, yc + D / 2)};\n"
        s += f"\\draw[otNavy,line width=1.6pt] {p(0, yc - D / 2)} -- {p(0, yc + D / 2)};\n"
        s += f"\\filldraw[tube] {p(L, yc - 0.12)} rectangle {p(L + 0.45, yc + 0.12)};\n"
        s += f"\\node[leg,anchor=south west] at {p(0, yc + D / 2 + 0.04)} {{lunette « ${nom}$ »}};\n"
        if cor:
            s += f"\\node[legV,anchor=west] at {p(L + 0.55, yc)} {{$G = \\dfrac{{600}}{{24}} = 25$}};\n"
        else:
            s += f"\\node[leg,anchor=west] at {p(L + 0.55, yc)} {{oculaire $24\\ \\mathrm{{mm}}$}};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.6,-1.55) {surface de l’objectif : $\\left(\\dfrac{150}{75}\\right)^2 = 4$ fois plus de lumière};\n"
    return fig(s)


B2 = {"f1": 4.8, "f2": 1.2, "y": 1.0}


def b2_fig(cor=False):
    f1, f2, yb = B2["f1"], B2["f2"], -B2["y"]
    x2 = f1 + f2
    a = degrees(atan(B2["y"] / f1))
    ap = degrees(atan(B2["y"] / f2))
    s = ""
    if cor:
        s += f"\\fill[otNavy!9] (0,0) -- {p(f1, 0)} -- {p(f1, yb)} -- cycle;\n"
        s += f"\\fill[otGreen!16] {p(f1, 0)} -- {p(x2, 0)} -- {p(f1, yb)} -- cycle;\n"
    s += axe(-1.1, 7.2)
    s += lent(0, 1.3) + lent(x2, 1.3)
    s += f"\\node[leg,anchor=south] at {p(0, 1.35)} {{objectif $L_1$}};\n\\node[leg,anchor=south] at {p(x2, 1.35)} {{oculaire $L_2$}};\n"
    s += f"\\draw[otOrange!85!black,line width=1.0pt] {p(-1.0, 1.0 * B2['y'] / f1)} -- {p(f1, yb)};\n"
    s += f"\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] {p(f1, yb)} -- {p(x2, 0)};\n"
    s += f"\\draw[otOrange!85!black,line width=1.0pt,-{{Stealth[length=2mm]}}] {p(x2, 0)} -- {p(x2 + 1.0, 1.0 * B2['y'] / f2)};\n"
    s += f"\\draw[image] {p(f1, 0)} -- {p(f1, yb)};\n"
    s += f"\\draw[otNavy,line width=0.6pt] (1.2,0) arc[start angle=0,end angle={-a:.2f},radius=1.2];\n"
    s += f"\\node[legN] at {p(1.48, -0.15)} {{$\\alpha$}};\n"
    arcc = "otGreenDark" if cor else "otNavy"
    s += f"\\draw[{arcc},line width=0.6pt] {p(x2 + 0.6, 0)} arc[start angle=0,end angle={ap:.2f},radius=0.6];\n"
    s += f"\\node[{'legV' if cor else 'legN'}] at {p(x2 + 0.83, 0.27)} {{$\\alpha'$}};\n"
    s += f"\\node[legN,anchor=east] at {p(f1 - 0.1, -0.5)} {{$A_1B_1$}};\n"
    s += f"\\node[leg,anchor=south] at {p(f1, 0.06)} {{$A_1 = F'_1 = F_2$}};\n"
    s += f"\\node[leg,anchor=north] at {p(f1, yb - 0.07)} {{$B_1$}};\n"
    s += f"\\node[leg,anchor=north east] at {p(-0.1, -0.08)} {{$O_1$}};\n"
    s += f"\\node[leg,anchor=north west] at {p(x2 + 0.1, -0.08)} {{$O_2$}};\n"
    s += f"\\draw[cote] {p(0, -1.75)} -- {p(f1, -1.75)};\n\\node[legG,anchor=north] at {p(f1 / 2, -1.8)} {{$f'_1$}};\n"
    s += f"\\draw[cote] {p(f1, -1.75)} -- {p(x2, -1.75)};\n\\node[legG,anchor=north] at {p(f1 + f2 / 2, -1.8)} {{$f'_2$}};\n"
    if cor:
        s += f"\\node[legN,anchor=north] at {p(f1 / 2, -2.3)} {{$\\tan\\alpha = \\dfrac{{A_1B_1}}{{f'_1}} \\approx \\alpha$}};\n"
        s += f"\\node[legV,anchor=north] at {p(f1 + f2 / 2 + 0.5, -2.3)} {{$\\tan\\alpha' = \\dfrac{{A_1B_1}}{{f'_2}} \\approx \\alpha'$}};\n"
    else:
        s += f"\\node[legG,anchor=north] at {p(3.0, -2.3)} {{angles exagérés pour la lisibilité}};\n"
    POINTS["b2"] = {"a": a, "ap": ap}
    return fig(s)


B4 = {"f1cm": 32.0, "f2cm": 8.0, "k": 0.16, "a": 5.0, "hs": (0.45, 0.0, -0.45)}


def b4_fig(cor=False):
    k = B4["k"]
    f1, f2 = B4["f1cm"] * k, B4["f2cm"] * k
    s, d = lunette(f1, f2, B4["a"], B4["hs"], -1.0, f1 + f2 + 1.3, 0.75, 0.8)
    x2, yb = d["x2"], d["yb"]
    s += f"\\fill[otNavy] {p(f1, yb)} circle (1.6pt);\n"
    s += f"\\node[leg,anchor=south] at {p(0, 0.8)} {{objectif}};\n\\node[leg,anchor=south] at {p(x2, 0.85)} {{oculaire}};\n"
    yr = -1.25
    s += f"\\draw[otInk,line width=0.6pt] {p(0, yr)} -- {p(x2, yr)};\n"
    for i in range(0, 11):
        x = 4 * i * k
        haut = 0.12 if i % 2 == 0 else 0.07
        s += f"\\draw[otInk,line width=0.5pt] {p(x, yr)} -- {p(x, yr + haut)};\n"
        if i % 2 == 0:
            s += f"\\node[leg,anchor=north] at {p(x, yr - 0.04)} {{${4 * i}$}};\n"
    s += f"\\node[leg,anchor=west] at {p(x2 + 0.3, yr)} {{cm}};\n"
    s += f"\\draw[guide] {p(0, -0.75)} -- {p(0, yr)};\n\\draw[guide] {p(x2, -0.8)} -- {p(x2, yr)};\n"
    s += f"\\draw[guide] {p(f1, yb)} -- {p(f1, yr)};\n"
    if cor:
        yc = -1.9
        s += f"\\draw[coteV] {p(0, yc)} -- {p(f1, yc)};\n\\draw[coteV] {p(f1, yc)} -- {p(x2, yc)};\n"
        s += f"\\node[legV,anchor=north] at {p(f1 / 2, yc - 0.05)} {{$f'_1 = 32\\ \\mathrm{{cm}}$}};\n"
        s += f"\\node[legV,anchor=north] at {p(f1 + f2 / 2 + 0.25, yc - 0.05)} {{$f'_2 = 8\\ \\mathrm{{cm}}$}};\n"
        s += f"\\node[legN,anchor=south] at {p(f1 - 0.45, 0.06)} {{$F'_1 = F_2$}};\n"
    POINTS["b4"] = {"f1": f1, "f2": f2, **d}
    return fig(s)


B5 = {"f1": 1500.0, "alpha": 9.0e-5, "seuil": 1.8e-2}


def b5_corrige():
    K = B5["f1"] * B5["alpha"] * 100            # α' en 10^-2 rad = K / f'2
    x0 = K / (B5["seuil"] * 100)
    s = (f"\\begin{{axis}}[{AXES}width=8.0cm, height=5.2cm, xmin=0, xmax=20, ymin=0, ymax=4.6, "
         r"xtick={0,4,...,20}, ytick={0,1,...,4}, xlabel={$f'_2$ (mm)}, ylabel={$\alpha'$ ($10^{-2}$ rad)}, ylabel style={rotate=-90}, "
         r"every tick label/.append style={font=\otRegular\fontsize{9}{11}\selectfont}]" + "\n")
    s += f"\\addplot[otNavy,line width=1.1pt,domain=3.2:20,samples=120] {{{K:.4f}/x}};\n"
    s += "\\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] coordinates {(0,1.8) (20,1.8)};\n"
    s += f"\\addplot[otGreenDark,line width=0.7pt,dash pattern=on 2pt off 1.5pt] coordinates {{({x0:.3f},0) ({x0:.3f},1.8)}};\n"
    s += f"\\fill[otGreenDark] (axis cs:{x0:.3f},1.8) circle (2.2pt);\n"
    s += f"\\node[legV,anchor=south west] at (axis cs:{x0 + 0.25:.3f},1.9) {{$f'_2 = 7{{,}}5\\ \\mathrm{{mm}}$}};\n"
    s += "\\node[legG,anchor=north east] at (axis cs:19.8,1.7) {seuil : $1{,}8 \\times 10^{-2}$ rad};\n"
    s += "\\node[legN,anchor=south west] at (axis cs:3.6,3.75) {$\\alpha' = \\dfrac{f'_1\\,\\alpha}{f'_2}$};\n"
    s += "\\end{axis}\n"
    POINTS["b5"] = {"K": K, "x0": x0}
    return fig(s)


# ====================================================================== quiz 3 : lunette commerciale
C1 = {"D": 100, "f1": 1000, "oc": 4.5}


def c1_enonce():
    s = "\\filldraw[tube] (0,-0.5) rectangle (4.6,0.5);\n"
    s += "\\draw[otNavy,line width=1.8pt] (0.05,-0.5) -- (0.05,0.5);\n"
    s += "\\filldraw[tube] (4.6,-0.15) rectangle (5.15,0.15);\n"
    s += "\\node[leg,anchor=south] at (2.3,0.55) {lunette « $100/1\\,000$ »};\n"
    s += "\\draw[cote] (-0.3,-0.5) -- (-0.3,0.5);\n\\node[legG,anchor=east] at (-0.38,0) {$D = 100\\ \\mathrm{mm}$};\n"
    s += "\\draw[cote] (0.05,-0.85) -- (4.6,-0.85);\n\\node[legG,anchor=north] at (2.3,-0.9) {$f'_1 = 1\\,000\\ \\mathrm{mm}$ (sans échelle)};\n"
    s += "\\node[leg,anchor=west,align=left] at (5.3,0) {oculaire\\\\$4{,}5\\ \\mathrm{mm}$};\n"
    return fig(s)


def c1_corrige():
    k = 0.028
    G = C1["f1"] / C1["oc"]
    s = f"\\fill[otGreen!22] (0,-0.22) rectangle {p(200 * k, 0.22)};\n"
    s += f"\\fill[otRed!18] {p(200 * k, -0.22)} rectangle {p(260 * k, 0.22)};\n"
    s += f"\\draw[otInk,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- {p(268 * k, 0)};\n"
    for g in range(0, 261, 50):
        s += f"\\draw[otInk,line width=0.5pt] {p(g * k, -0.08)} -- {p(g * k, 0.08)};\n"
        s += f"\\node[leg,anchor=north] at {p(g * k, -0.26)} {{${g}$}};\n"
    s += f"\\node[leg,anchor=west] at {p(268 * k + 0.05, 0)} {{$G$}};\n"
    s += f"\\draw[otGreenDark,line width=1.2pt] {p(200 * k, -0.32)} -- {p(200 * k, 0.32)};\n"
    s += f"\\node[legV,anchor=south east] at {p(200 * k - 0.05, 0.3)} {{maximum utile $\\approx 2D = 200$}};\n"
    s += f"\\fill[otNavy] {p(G * k, 0)} circle (2.3pt);\n"
    s += f"\\draw[otNavy,line width=0.5pt] {p(G * k, 0)} -- {p(G * k, -0.75)};\n"
    s += f"\\node[legN,anchor=north west] at {p(G * k - 0.15, -0.75)} {{$G = \\dfrac{{1\\,000}}{{4{{,}}5}} \\approx 222$}};\n"
    s += f"\\node[legV,anchor=north] at {p(100 * k, -0.75)} {{zone utile}};\n"
    POINTS["c1"] = {"G": G, "k": k}
    return fig(s)


C3 = {"D": 100.0, "pup": 5.0, "R": 1.5}


def c3_corrige():
    R = C3["R"]
    r = R * C3["pup"] / C3["D"]
    n = round(C3["D"] / C3["pup"])
    s = f"\\filldraw[fill=otOrange!14,draw=otNavy,line width=0.8pt] (0,0) circle ({R});\n"
    for i in range(n):
        x = -R + r + 2 * r * i
        s += f"\\draw[otInk,line width=0.35pt,fill=otInk!70] {p(x, 0)} circle ({f(r)});\n"
    s += f"\\node[leg,anchor=north] at {p(0, -R - 0.08)} {{objectif : $D = 100\\ \\mathrm{{mm}}$}};\n"
    s += f"\\node[legN,anchor=south] at {p(0, R + 0.06)} {{$20$ pupilles sur un diamètre}};\n"
    s += f"\\filldraw[fill=otInk!70,draw=otInk,line width=0.35pt] {p(R + 1.0, 0)} circle ({f(r)});\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(R + 1.0, -0.15)} {{pupille\\\\$5{{,}}0\\ \\mathrm{{mm}}$}};\n"
    s += (f"\\node[legV,anchor=west,align=left] at {p(R + 1.9, 0.0)} {{surface : $\\left(\\dfrac{{100}}{{5{{,}}0}}\\right)^2$\\\\"
          f"$= 20^2 = 400$ fois plus\\\\de lumière}};\n")
    POINTS["c3"] = {"n": n, "r": r}
    return fig(s)


C4 = {"f1": 1000.0, "alpha": 3.1e-2, "champ": 1.19, "ocs": (40, 30, 18, 9), "R": 0.85}
_PLEIADES = ((-0.55, 0.22, 1.0), (-0.22, 0.46, 0.8), (0.08, 0.18, 1.0), (0.36, 0.42, 0.75), (0.52, -0.06, 0.9),
             (-0.06, -0.26, 0.85), (-0.46, -0.36, 0.7), (0.26, -0.48, 0.65))


def champ(cx, R, rho, objet, cy=0.0):
    """Champ de l'oculaire (disque noir de rayon R) et objet de rayon apparent rho (coupé par le champ)."""
    s = f"\\fill[otInk!88] {p(cx, cy)} circle ({f(R)});\n"
    s += f"\\begin{{scope}}\\clip {p(cx, cy)} circle ({f(R)});\n"
    if objet == "amas":
        s += f"\\draw[otSky,line width=0.6pt,dash pattern=on 2pt off 1.5pt] {p(cx, cy)} circle ({f(rho)});\n"
        for dx, dy, e in _PLEIADES:
            s += f"\\fill[white] {p(cx + dx * rho, cy + dy * rho)} circle ({f(max(0.018, 0.05 * e * min(1.0, rho)))});\n"
    else:   # Lune
        s += f"\\fill[otOrange!30] {p(cx, cy)} circle ({f(rho)});\n"
        for dx, dy, rr in ((-0.35, 0.3, 0.12), (0.25, -0.2, 0.09), (-0.1, -0.5, 0.07), (0.45, 0.45, 0.06)):
            s += f"\\draw[otOrange!60!black,line width=0.4pt] {p(cx + dx * rho, cy + dy * rho)} circle ({f(rr * rho)});\n"
    s += "\\end{scope}\n"
    s += f"\\draw[otMuted,line width=0.8pt] {p(cx, cy)} circle ({f(R)});\n"
    return s


def c4_corrige():
    R = 0.75
    s = "\\node[legG,anchor=south] at (2.6,0.95) {champ de l’oculaire : $1{,}19$ rad ($68^\\circ$) ; amas : $3{,}1 \\times 10^{-2}$ rad};\n"
    data = []
    for i, oc in enumerate(C4["ocs"]):
        cx, cy = 3.95 * (i % 2), -2.05 * (i // 2)
        G = C4["f1"] / oc
        ga = G * C4["alpha"]
        rho = R * ga / C4["champ"]
        data.append((oc, G, ga, rho))
        s += champ(cx, R, rho, "amas", cy)
        eg = "=" if abs(G - round(G)) < 1e-9 else "\\approx"
        etat = "\\textcolor{otGreenDark}{amas entier}" if ga <= C4["champ"] else "\\textcolor{otRed}{amas coupé}"
        s += (f"\\node[leg,anchor=west,align=left] at {p(cx + 0.9, cy)} {{$f'_2 = {oc}\\ \\mathrm{{mm}}$\\\\"
              f"$G {eg} {G:.0f}$\\\\$G\\alpha \\approx {virgule(ga, 2)}$ rad\\\\{etat}}};\n")
    POINTS["c4"] = data
    return fig(s)


C5 = {"D": 100.0, "f1": 1000.0, "pup": 5.0}


def faisceau(notes, pupille=None):
    """Compression du faisceau par une lunette afocale (échelle non respectée) : largeur D → d = D/G."""
    f1, f2, H = 3.6, 0.6, 0.9
    x2 = f1 + f2
    h = H * f2 / f1
    xs = x2 + 1.8
    s = f"\\fill[otOrange!18] {p(-1.3, -H)} rectangle {p(0, H)};\n"
    s += f"\\fill[otOrange!18] {p(0, H)} -- {p(f1, 0)} -- {p(0, -H)} -- cycle;\n"
    s += f"\\fill[otOrange!18] {p(f1, 0)} -- {p(x2, h)} -- {p(x2, -h)} -- cycle;\n"
    s += f"\\fill[otOrange!18] {p(x2, -h)} rectangle {p(xs, h)};\n"
    s += axe(-1.45, xs + 0.15)
    for y in (H, -H):
        s += entree(-1.3, y, 0, y)
        s += f"\\draw[rayon] {p(0, y)} -- {p(x2, -y * f2 / f1)} -- {p(xs, -y * f2 / f1)};\n"
    s += lent(0, H + 0.15) + lent(x2, 0.42)
    s += f"\\node[leg,anchor=south] at {p(0, H + 0.2)} {{objectif}};\n\\node[leg,anchor=north] at {p(x2, -0.47)} {{oculaire}};\n"
    s += f"\\node[legG,anchor=south] at {p(x2 + 0.5, H + 0.2)} {{échelle non respectée}};\n"
    s += f"\\draw[cote] {p(-1.55, -H)} -- {p(-1.55, H)};\n\\node[legG,anchor=east] at {p(-1.62, 0)} {{$D$}};\n"
    xe = x2 + 1.05
    s += f"\\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.6mm]}}] {p(xe, -h - 0.4)} -- {p(xe, -h)};\n"
    s += f"\\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.6mm]}}] {p(xe, h + 0.4)} -- {p(xe, h)};\n"
    s += f"\\node[legV,anchor=south] at {p(xe, h + 0.45)} {{$d$}};\n"
    if pupille:
        xp = xs + 0.35
        s += f"\\draw[otInk,line width=1.4pt] {p(xp, 0.33)} -- {p(xp, 0.6)};\n"
        s += f"\\draw[otInk,line width=1.4pt] {p(xp, -0.33)} -- {p(xp, -0.6)};\n"
        s += f"\\node[leg,anchor=north,align=center] at {p(xp, -0.66)} {{{pupille}}};\n"
    for i, (txt, style) in enumerate(notes):
        s += f"\\node[{style},anchor=north west] at {p(-1.75, -H - 0.45 - 0.85 * i)} {{{txt}}};\n"
    return fig(s)


def c5_corrige():
    POINTS["c5"] = {"f2max": C5["pup"] * C5["f1"] / C5["D"]}
    return faisceau([("$D = 100$ mm ; cercle oculaire : $d = \\dfrac{D}{G}$", "legN"),
                     ("$d \\le 5{,}0\\ \\mathrm{mm} \\iff G \\ge \\dfrac{100}{5{,}0} = 20 \\iff f'_2 \\le \\dfrac{1\\,000}{20} = 50\\ \\mathrm{mm}$", "legV")],
                    pupille="pupille\\\\$5{,}0\\ \\mathrm{mm}$")


# ====================================================================== épreuve de synthèse : la lunette du club
EX = {"C1": 1.25, "C2": 80.0, "D": 64.0, "anneaux": 2.0e-4, "lune": 9.6e-3, "champ": 0.96}


def lentille_piece(x, y, h, e, nom, lignes):
    s = (f"\\filldraw[fill=otSky!35,draw=otNavy,line width=0.8pt] {p(x, y + h)} "
         f"arc[start angle=90,end angle=270,x radius={f(e)},y radius={f(h)}] "
         f"arc[start angle=-90,end angle=90,x radius={f(e)},y radius={f(h)}];\n")
    s += f"\\node[leg,anchor=north,align=center] at {p(x, y - h - 0.1)} {{{nom}\\\\{lignes}}};\n"
    return s


def ex_enonce():
    s = lentille_piece(0, 0, 1.0, 0.13, "lentille $L_{\\mathrm{A}}$", "$C_{\\mathrm{A}} = 1{,}25\\ \\delta$ ; $D = 64\\ \\mathrm{mm}$")
    s += lentille_piece(4.2, -0.6, 0.4, 0.17, "lentille $L_{\\mathrm{B}}$", "$C_{\\mathrm{B}} = 80\\ \\delta$")
    s += "\\draw[cote] (-0.45,-1.0) -- (-0.45,1.0);\n\\node[legG,anchor=east] at (-0.52,0) {$64\\ \\mathrm{mm}$};\n"
    s += "\\node[legG,anchor=south] at (2.1,1.15) {les deux lentilles du club (dessin sans échelle)};\n"
    return fig(s)


def x1_corrige():
    s, d = lunette(4.0, 0.8, 5.0, (0.5, 0.0, -0.5), -1.3, 6.0, 0.8, 0.75)
    f1, x2 = d["f1"], d["x2"]
    s += f"\\fill[otNavy] {p(f1, 0)} circle (1.5pt);\n"
    s += f"\\node[leg,anchor=south,align=center] at {p(0, 0.85)} {{objectif $L_{{\\mathrm{{A}}}}$ ($1{{,}}25\\ \\delta$)}};\n"
    s += f"\\node[leg,anchor=south,align=center] at {p(x2, 0.8)} {{oculaire $L_{{\\mathrm{{B}}}}$ ($80\\ \\delta$)}};\n"
    s += f"\\node[legN,anchor=south] at {p(f1 - 0.5, 0.06)} {{$F'_1 = F_2$}};\n"
    s += f"\\draw[guide] {p(f1, -0.45)} -- {p(f1, -1.1)};\n"
    s += f"\\draw[coteV] {p(0, -1.05)} -- {p(f1, -1.05)};\n\\draw[coteV] {p(f1, -1.05)} -- {p(x2, -1.05)};\n"
    s += f"\\node[legV,anchor=north] at {p(f1 / 2, -1.1)} {{$f'_1 = \\dfrac{{1}}{{1{{,}}25}} = 0{{,}}800\\ \\mathrm{{m}}$}};\n"
    s += f"\\node[legV,anchor=north] at {p(f1 + 0.6, -1.1)} {{$1{{,}}25\\ \\mathrm{{cm}}$}};\n"
    s += f"\\draw[coteV] {p(0, -1.95)} -- {p(x2, -1.95)};\n"
    s += f"\\node[legV,anchor=north] at {p(x2 / 2, -2.0)} {{$O_1O_2 = 80 + 1{{,}}25 = 81{{,}}25\\ \\mathrm{{cm}}$ (échelle non respectée)}};\n"
    return fig(s)


X2 = {"f1": 3.6, "f2": 0.9, "a": 6.0, "hs": (0.5, 0.0, -0.5), "xmin": -1.4, "xend": 6.0, "conv": (5.4, -0.4725)}


def x2_fig(mode, cor=False):
    sortie = {"a": "ok", "b": "horiz", "c": "desc", "d": "conv"}[mode]
    s = "" if cor else "\\useasboundingbox (-1.6,-1.4) rectangle (6.2,1.2);\n"
    code, d = lunette(X2["f1"], X2["f2"], X2["a"], X2["hs"], X2["xmin"], X2["xend"], 0.8, 0.75, sortie, X2["conv"])
    s += code
    f1, x2, yb = d["f1"], d["x2"], d["yb"]
    s += f"\\fill[otNavy] {p(f1, 0)} circle (1.5pt);\n"
    s += f"\\node[legN,anchor=south] at {p(f1 - 0.1, 0.06)} {{$F'_1 = F_2$}};\n"
    s += f"\\node[leg,anchor=south] at {p(0, 0.85)} {{objectif}};\n\\node[leg,anchor=south] at {p(x2, 0.8)} {{oculaire}};\n"
    if cor:
        ap = degrees(atan(d["pente"]))
        s += f"\\draw[image] {p(f1, 0)} -- {p(f1, yb)};\n"
        s += f"\\node[legN,anchor=north east] at {p(f1 - 0.05, yb - 0.03)} {{$B_1$}};\n"
        s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 2.5pt off 1.5pt] {p(f1, yb)} -- {p(x2 + 0.75, 0.75 * d['pente'])};\n"
        # α repéré sur le rayon incident du haut, par rapport à une horizontale
        xa0, ya0 = X2["xmin"], X2["hs"][0] - X2["xmin"] * d["ta"]
        s += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] {p(xa0, ya0)} -- {p(xa0 + 0.95, ya0)};\n"
        s += f"\\draw[otGreenDark,line width=0.7pt] {p(xa0 + 0.8, ya0)} arc[start angle=0,end angle={-X2['a']:.2f},radius=0.8];\n"
        s += f"\\node[legV,anchor=south] at {p(xa0 + 0.65, ya0 + 0.02)} {{$\\alpha$}};\n"
        s += f"\\draw[otGreenDark,line width=0.7pt] {p(x2 + 0.55, 0)} arc[start angle=0,end angle={ap:.2f},radius=0.55];\n"
        s += f"\\node[legV,anchor=west] at {p(x2 + 0.8, 0.5)} {{$\\alpha'$}};\n"
        s += f"\\node[legV,anchor=north,align=center] at {p(x2 + 0.2, -1.0)} {{faisceau parallèle à $B_1O_2$ :\\\\$\\alpha' > \\alpha$, image renversée}};\n"
    POINTS[f"x2_{mode}"] = d
    return fig(s)


def x4_corrige():
    k = 3.0                                       # 1° ↔ 3,0 unités de diamètre
    lune = degrees(EX["lune"])
    sat = degrees(64 * EX["anneaux"])
    rl = k * lune / 2
    ra = k * sat / 2
    rg = ra * 120536 / 270000
    s = f"\\filldraw[fill=otOrange!25,draw=otMuted,line width=0.7pt] (0,0) circle ({f(rl)});\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(0, -1.2)} {{Lune à l’œil nu\\\\$9{{,}}6 \\times 10^{{-3}}$ rad\\\\$\\approx 0{{,}}55^\\circ$}};\n"
    cx = 4.4
    s += f"\\begin{{scope}}\\clip {p(cx - ra - 0.1, 0)} rectangle {p(cx + ra + 0.1, 1)};\n"
    s += f"\\draw[otNavy,line width=1.6pt] {p(cx, 0)} ellipse ({f(ra)} and {f(0.34 * ra)});\n\\end{{scope}}\n"
    s += f"\\filldraw[fill=otOrange!40,draw=otOrange!70!black,line width=0.6pt] {p(cx, 0)} circle ({f(rg)});\n"
    s += f"\\begin{{scope}}\\clip {p(cx - ra - 0.1, -1)} rectangle {p(cx + ra + 0.1, 0)};\n"
    s += f"\\draw[otNavy,line width=1.6pt] {p(cx, 0)} ellipse ({f(ra)} and {f(0.34 * ra)});\n\\end{{scope}}\n"
    s += f"\\node[legV,anchor=north,align=center] at {p(cx, -1.2)} {{anneaux de Saturne\\\\dans la lunette :\\\\$64 \\times 2{{,}}0 \\times 10^{{-4}} = 1{{,}}28 \\times 10^{{-2}}$ rad\\\\$\\approx 0{{,}}73^\\circ$}};\n"
    s += f"\\node[legG,anchor=south] at {p(2.2, 1.05)} {{diamètres apparents, à la même échelle}};\n"
    POINTS["x4"] = {"lune": lune, "sat": sat, "rl": rl, "ra": ra}
    return fig(s)


def x5_corrige():
    return faisceau([("$D = 64$ mm ; $G = \\dfrac{f'_1}{f'_2} = \\dfrac{800}{12{,}5} = 64$", "legN"),
                     ("cercle oculaire : $d = \\dfrac{D}{G} = \\dfrac{64}{64} = 1{,}0$ mm", "legV")])


def x6_corrige():
    s = ""
    for y0, bon in ((1.3, False), (-1.0, True)):
        s += f"\\filldraw[tube] {p(0, y0 - 0.4)} rectangle {p(3.2, y0 + 0.4)};\n"
        s += f"\\draw[otNavy,line width=1.6pt] {p(0.03, y0 - 0.4)} -- {p(0.03, y0 + 0.4)};\n"
        s += f"\\filldraw[tube] {p(3.2, y0 - 0.12)} rectangle {p(3.65, y0 + 0.12)};\n"
        for t in (-0.25, 0.0, 0.25):
            s += f"\\draw[fleche] {p(-1.6, y0 + t)} -- {p(-0.6 if bon else -0.1, y0 + t)};\n"
        s += f"\\node[legO,anchor=south] at {p(-1.05, y0 + 0.35)} {{Soleil}};\n"
        if bon:
            s += f"\\fill[otInk!75] {p(-0.42, y0 - 0.5)} rectangle {p(-0.3, y0 + 0.5)};\n"
            s += f"\\node[legV,anchor=west,align=left] at {p(3.9, y0)} {{correct :\\\\filtre solaire\\\\devant l’objectif}};\n"
        else:
            s += f"\\fill[otInk!75] {p(3.68, y0 - 0.2)} rectangle {p(3.8, y0 + 0.2)};\n"
            s += f"\\fill[otRed] {p(3.74, y0)} circle (2.6pt);\n"
            s += f"\\node[leg,text=otRed,anchor=west,align=left] at {p(3.95, y0)} {{dangereux :\\\\lumière concentrée\\\\sur le filtre}};\n"
    return fig(s)


def x7_corrige():
    R = 0.8
    s = "\\node[legG,anchor=south] at (2.9,0.95) {champ de l’oculaire : $0{,}96$ rad ; Lune : $9{,}6 \\times 10^{-3}$ rad};\n"
    data = []
    for i, (oc, octxt, G) in enumerate(((12.5, "12{,}5", 64), (8.0, "8{,}0", 100), (5.0, "5{,}0", 160))):
        cx = 2.9 * i
        ga = G * EX["lune"]
        rho = R * ga / EX["champ"]
        data.append((oc, G, ga, rho))
        s += champ(cx, R, rho, "lune")
        if ga < EX["champ"] - 1e-9:
            etat = "\\textcolor{otGreenDark}{Lune entière}"
        elif abs(ga - EX["champ"]) < 1e-9:
            etat = "\\textcolor{otGreenDark}{tout juste entière}"
        else:
            etat = "\\textcolor{otRed}{Lune coupée}"
        s += (f"\\node[leg,anchor=north,align=center] at {p(cx, -R - 0.08)} {{oculaire ${octxt}\\ \\mathrm{{mm}}$\\\\"
              f"$G = {G}$\\\\$G\\alpha \\approx {virgule(ga, 2)}$ rad\\\\{etat}}};\n")
    POINTS["x7"] = data
    return fig(s)


def x8_corrige():
    k = 0.16                                      # 1 mm ↔ 0,16 unité (près du foyer)
    s = ""
    for y0, oc, titre in ((1.15, 12.5, "avec l’oculaire\\\\de $12{,}5$ mm"), (-1.0, 5.0, "avec l’oculaire\\\\de $5{,}0$ mm")):
        s += axe(-0.4, 3.0, y0)
        s += f"\\node[leg,anchor=east,align=right] at {p(-0.75, y0)} {{{titre}}};\n"
        s += f"\\fill[otNavy] {p(0, y0)} circle (1.5pt);\n"
        s += f"\\node[legN,anchor=south] at {p(0, y0 + 0.06)} {{$F'_1 = F_2$}};\n"
        x = oc * k
        s += f"\\draw[lentille] {p(x, y0 - 0.45)} -- {p(x, y0 + 0.45)};\n"
        s += f"\\draw[guide] {p(x, y0 - 0.45)} -- {p(x, y0 - 0.62)};\n"
        s += f"\\draw[coteN] {p(0, y0 - 0.58)} -- {p(x, y0 - 0.58)};\n"
        s += f"\\node[legN,anchor=north] at {p(max(x / 2, 0.75), y0 - 0.62)} {{$f'_2 = {virgule(oc)}$ mm}};\n"
    # ancienne position de l'oculaire, en pointillés, sur la seconde ligne
    xa, xn, y0 = 12.5 * k, 5.0 * k, -1.0
    s += f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.5pt] {p(xa, y0 - 0.45)} -- {p(xa, y0 + 0.45)};\n"
    s += f"\\draw[coteV] {p(xn, y0 + 0.58)} -- {p(xa, y0 + 0.58)};\n"
    s += f"\\node[legV,anchor=south] at {p((xa + xn) / 2, y0 + 0.62)} {{$7{{,}}5$ mm}};\n"
    s += "\\node[legV,anchor=north west,align=left] at (-2.2,-2.05) {pour garder $F_2 = F'_1$ : rapprocher l’oculaire de\\\\$12{,}5 - 5{,}0 = 7{,}5$ mm ($O_1O_2$ : $81{,}25 \\to 80{,}50$ cm)};\n"
    s += "\\node[legG,anchor=north west] at (-2.2,-3.0) {objectif : $80$ cm à gauche de $F'_1$ (hors du dessin)};\n"
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
for _m in "abcd":
    FIGURES[f"a2_{_m}"] = a2_fig(_m)
FIGURES["a2_corrige"] = a2_fig("a", True)
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = a3_fig(False), a3_fig(True)
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5_enonce(), a5_corrige()
FIGURES["b1_enonce"], FIGURES["b1_corrige"] = b1_fig(False), b1_fig(True)
FIGURES["b2_enonce"], FIGURES["b2_corrige"] = b2_fig(False), b2_fig(True)
FIGURES["b4_enonce"], FIGURES["b4_corrige"] = b4_fig(False), b4_fig(True)
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_enonce"], FIGURES["c1_corrige"] = c1_enonce(), c1_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
for _m in "abcd":
    FIGURES[f"x2_{_m}"] = x2_fig(_m)
FIGURES["x2_corrige"] = x2_fig("a", True)
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

# le vert est réservé aux corrigés (et le contrôle commun repère le vert par « otGreenDark »)
for _nom in [n for n in FIGURES if n.endswith("_corrige")]:
    FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
for _nom, _code in FIGURES.items():
    if not _nom.endswith("_corrige"):
        assert all(m not in _code for m in ("legV", "otGreen", "coteV")), _nom
