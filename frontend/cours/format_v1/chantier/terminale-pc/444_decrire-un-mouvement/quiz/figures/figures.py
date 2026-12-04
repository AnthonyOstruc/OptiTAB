# -*- coding: utf-8 -*-
r"""Figures du quiz « Décrire un mouvement » (physique-chimie Terminale, notion 444).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : frenet(), styles vecN / vecO / vecV). Toutes les positions et tous les
vecteurs sont CALCULÉS ici à partir des données des énoncés (valeurs dans POINTS, relues par verif_quiz.py) ;
vitesses en bleu marine, accélérations en orange ; dans les corrigés, ce que l'élève trouve est en vert.
"""
import importlib.util
from math import asin, atan2, cos, degrees, log10, pi, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig444_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
frenet = _c.frenet


def f(x):
    return f"{x:.3f}"


def nombre(x, dec):
    """12.5 -> '12{,}5' (virgule décimale)."""
    return f"{x:.{dec}f}".replace(".", "{,}")


# ====================================================================== a1 : caillou dans le pneu (cycloïde)
POINTS["a1"] = {"R": 0.33}          # rayon de la roue (m), sans incidence sur la forme de la trajectoire


def _roue(cx, cy, R, rayons=True, style="otInk!75"):
    s = f"\\draw[{style},line width=1.6pt] ({f(cx)},{f(cy)}) circle ({R});\n"
    if rayons:
        for k in range(6):
            a = k * pi / 3 + 0.3
            s += f"\\draw[otMuted!80,line width=0.35pt] ({f(cx)},{f(cy)}) -- ({f(cx + 0.93 * R * cos(a))},{f(cy + 0.93 * R * sin(a))});\n"
        s += f"\\fill[otInk] ({f(cx)},{f(cy)}) circle (1.6pt);\n"
    return s


def a1(corrige=False):
    R = 0.55
    s = "\\begin{tikzpicture}\n"
    if not corrige:
        s += "\\draw[otInk!60,line width=0.7pt] (-1.6,0) -- (3.2,0);\n"
        s += _roue(0, R, R)
        th = 0.3 * pi                         # position du caillou : angle de rotation depuis le contact
        P = (-R * sin(th), R - R * cos(th))
        s += f"\\fill[otOrange!85!black] ({f(P[0])},{f(P[1])}) circle (2.4pt);\n"
        s += f"\\draw[repere] ({f(P[0] - 0.08)},{f(P[1] - 0.04)}) -- (-1.0,0.45);\n"
        s += "\\node[legO,anchor=south east] at (-1.0,0.45) {caillou};\n"
        s += f"\\draw[vecG] (1.0,{f(R)}) -- (2.1,{f(R)});\n"
        s += f"\\node[legG,anchor=south west] at (0.85,{f(R + 0.12)}) {{le vélo avance}};\n"
        s += "\\node[legG,anchor=north] at (0.5,-0.12) {sol (référentiel terrestre)};\n"
        return s + "\\end{tikzpicture}"
    # corrigé : la cycloïde x = R(θ − sin θ), y = R(1 − cos θ), sur deux tours
    s += f"\\draw[otInk!60,line width=0.7pt] (-0.3,0) -- ({f(R * 4 * pi + 0.4)},0);\n"
    pts = " ".join(f"({f(R * (t - sin(t)))},{f(R * (1 - cos(t)))})" for t in [4 * pi * i / 160 for i in range(161)])
    s += f"\\draw[otGreenDark,line width=1.3pt] plot[smooth] coordinates {{{pts}}};\n"
    for th in (0.5 * pi, 2.6 * pi):
        cx = R * th
        s += _roue(cx, R, R, rayons=False, style="otMuted!70,dash pattern=on 2pt off 1.5pt")
        s += f"\\fill[otInk] ({f(cx)},{f(R)}) circle (1.3pt);\n"
        s += f"\\fill[otGreenDark] ({f(R * (th - sin(th)))},{f(R * (1 - cos(th)))}) circle (2.4pt);\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(2 * pi * R)},-0.12) {{référentiel terrestre : une suite d’arches (cycloïde),\\\\pas un cercle}};\n"
    s += f"\\node[legN,anchor=south,align=center] at ({f(2 * pi * R)},{f(2 * R + 0.12)}) {{référentiel du vélo : le cercle de la roue}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


# ====================================================================== a2 : trajectoire rectiligne (corrigé)
POINTS["a2"] = {"x": (0.0, 2.0), "y": (4.0, -1.0)}     # x = 2,0 t ; y = 4,0 − 1,0 t


def a2_corrige():
    e = 0.62                                               # 1 m -> 0,62 cm
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] (0,0) -- ({f(9.0 * e)},0) node[legG,anchor=west] {{$x$ (m)}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(5.0 * e)}) node[legG,anchor=south] {{$y$ (m)}};\n"
    for k in (2, 4, 6, 8):
        s += f"\\draw[otMuted,line width=0.4pt] ({f(k * e)},0) -- ({f(k * e)},-0.08) node[legG,anchor=north] {{{k}}};\n"
    for k in (1, 2, 3, 4):
        s += f"\\draw[otMuted,line width=0.4pt] (0,{f(k * e)}) -- (-0.08,{f(k * e)}) node[legG,anchor=east] {{{k}}};\n"
    s += f"\\draw[otGreenDark,line width=1.1pt] (0,{f(4 * e)}) -- ({f(8 * e)},0);\n"
    for t in range(5):
        x, y = 2.0 * t, 4.0 - 1.0 * t
        s += f"\\fill[otNavy] ({f(x * e)},{f(y * e)}) circle (2.2pt);\n"
        s += f"\\node[legN,anchor=south west] at ({f(x * e + 0.06)},{f(y * e + 0.1)}) {{$t = {t}$ s}};\n"
    s += f"\\node[legV,anchor=south west,align=left] at ({f(5.2 * e)},{f(3.0 * e)}) {{une droite :\\\\$y = 4{{,}}0 - 0{{,}}50\\,x$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a2_corrige"] = a2_corrige()


# ====================================================================== a3 : composantes de la vitesse (corrigé)
POINTS["a3"] = {"x0": 3.0, "vx": 6.0, "a_y": -5.0, "v0y": 10.0, "t": 0.40}   # x = 6,0 t + 3,0 ; y = −2,5 t² + 10 t


def a3_corrige():
    e, ev = 0.33, 0.20                                     # 1 m -> 0,33 cm ; 1 m/s -> 0,20 cm
    P = POINTS["a3"]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] (0,0) -- ({f(16.0 * e)},0) node[legG,anchor=west] {{$x$ (m)}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(11.5 * e)}) node[legG,anchor=south] {{$y$ (m)}};\n"
    pts = " ".join(f"({f((6.0 * t + P['x0']) * e)},{f((-2.5 * t * t + 10 * t) * e)})" for t in [2.0 * i / 40 for i in range(41)])
    s += f"\\draw[trajet] plot[smooth] coordinates {{{pts}}};\n"
    t = P["t"]
    M = ((6.0 * t + P["x0"]) * e, (-2.5 * t * t + 10 * t) * e)
    vx, vy = P["vx"], P["a_y"] * t + P["v0y"]
    s += f"\\fill[otInk] ({f(M[0])},{f(M[1])}) circle (2.2pt);\n"
    s += f"\\node[leg,anchor=north west] at ({f(M[0] + 0.05)},{f(M[1] - 0.05)}) {{$M$}};\n"
    s += f"\\draw[vecV,densely dashed,line width=0.8pt] ({f(M[0])},{f(M[1])}) -- ++({f(vx * ev)},0);\n"
    s += f"\\draw[vecV,densely dashed,line width=0.8pt] ({f(M[0])},{f(M[1])}) -- ++(0,{f(vy * ev)});\n"
    s += f"\\draw[otGreenDark!60,line width=0.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(M[0] + vx * ev)},{f(M[1])}) -- ++(0,{f(vy * ev)}) -- ++({f(-vx * ev)},0);\n"
    s += f"\\draw[vecV] ({f(M[0])},{f(M[1])}) -- ++({f(vx * ev)},{f(vy * ev)});\n"
    s += f"\\node[legV,anchor=north] at ({f(M[0] + vx * ev / 2 + 0.15)},{f(M[1] - 0.32)}) {{$v_x = 6{{,}}0$}};\n"
    s += f"\\node[legV,anchor=east] at ({f(M[0] - 0.08)},{f(M[1] + vy * ev * 0.6)}) {{$v_y = 8{{,}}0$}};\n"
    s += f"\\node[legV,anchor=south east] at ({f(M[0] + vx * ev - 0.05)},{f(M[1] + vy * ev + 0.1)}) {{$v = 10$ m/s}};\n"
    s += f"\\node[legG,anchor=north east] at ({f(16.0 * e)},-0.2) {{vitesses : 1 cm pour 5 m/s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a3_corrige"] = a3_corrige()


# ====================================================================== a5 : autoporteur relié à un fil (vitesse en M3)
POINTS["a5"] = {"R": 0.10, "tau": 0.10, "dtheta": 0.5, "echelle": 1 / 3}   # R en m ; 0,5 rad entre deux images


def a5(corrige=False):
    P = POINTS["a5"]
    R = P["R"] * 100 * P["echelle"]                         # en cm sur la figure
    ang = [pi / 2 + 2 * P["dtheta"] - k * P["dtheta"] for k in range(5)]   # M1 … M5, sens horaire
    pts = [(R * cos(a), R * sin(a)) for a in ang]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[trajet] ({f(degrees(ang[0]) + 12)}:{f(R)}) arc[start angle={f(degrees(ang[0]) + 12)},end angle={f(degrees(ang[-1]) - 12)},radius={f(R)}];\n"
    s += "\\fill[otInk] (0,0) circle (1.6pt); \\node[legG,anchor=north] at (0,-0.08) {$O$ (point fixe)};\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) -- ({f(pts[2][0])},{f(pts[2][1])});\n"
    s += f"\\node[legG,anchor=west] at (0.08,{f(R * 0.42)}) {{fil}};\n"
    for k, (x, y) in enumerate(pts, start=1):
        s += f"\\fill[otNavy] ({f(x)},{f(y)}) circle (2.3pt);\n"
        if k == 3:
            s += f"\\node[leg,anchor=south east] at ({f(x - 0.06)},{f(y + 0.06)}) {{$M_3$}};\n"
        else:
            a = ang[k - 1]
            s += f"\\node[leg] at ({f((R - 0.38) * cos(a))},{f((R - 0.38) * sin(a))}) {{$M_{k}$}};\n"
    if corrige:
        (x2, y2), (x3, y3), (x4, y4) = pts[1], pts[2], pts[3]
        s += f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] ({f(x2)},{f(y2)}) -- ({f(x4)},{f(y4)});\n"
        v3 = (2 * P["R"] * sin(P["dtheta"])) / (2 * P["tau"])   # m/s
        L = v3 / 0.20                                            # 1 cm pour 0,20 m/s
        s += f"\\draw[vecV] ({f(x3)},{f(y3)}) -- ++({f(L)},0);\n"
        s += f"\\node[legV,anchor=west] at ({f(x3 + L + 0.08)},{f(y3)}) {{$\\vec{{v}}_3$}};\n"
        s += f"\\node[legV,anchor=north,align=center] at (0,-0.55) {{$\\vec{{v}}_3$ parallèle à $M_2M_4$ (tangent en $M_3$)\\\\$v_3 \\approx 0{{,}}48$ m/s}};\n"
        s += f"\\node[legG,anchor=north] at (0,-1.4) {{vitesses : 1 cm pour 0,20 m/s}};\n"
    else:
        s += f"\\draw[vecG] (-0.8,{f(R + 0.55)}) -- (0.4,{f(R + 0.55)}) node[legG,anchor=west] {{sens du mouvement}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== b1 : virage à vitesse constante (vue de dessus)
def _voiture(x, y, ang):
    return (f"\\begin{{scope}}[shift={{({f(x)},{f(y)})}},rotate={f(ang)}]\n"
            "\\filldraw[draw=otNavy,fill=otNavy!18,line width=0.7pt,rounded corners=1.5pt] (-0.28,-0.14) rectangle (0.28,0.14);\n"
            "\\fill[otNavy!60] (0.06,-0.11) rectangle (0.16,0.11);\n\\end{scope}\n")


def b1(corrige=False):
    R = 2.3
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!45] (180:{R + 0.32}) arc[start angle=180,end angle=0,radius={R + 0.32}] -- (0:{R - 0.32}) arc[start angle=0,end angle=180,radius={R - 0.32}] -- cycle;\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (180:{R + 0.32}) arc[start angle=180,end angle=0,radius={R + 0.32}];\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (180:{R - 0.32}) arc[start angle=180,end angle=0,radius={R - 0.32}];\n"
    s += "\\fill[otInk] (0,0) circle (1.5pt); \\node[legG,anchor=north] at (0,-0.08) {centre du virage};\n"
    for nom, a in (("P_1", 150), ("P_2", 30)):
        x, y = R * cos(radians(a)), R * sin(radians(a))
        if not corrige:
            s += _voiture(x, y, a - 90)
        else:
            s += f"\\fill[otNavy] ({f(x)},{f(y)}) circle (2.2pt);\n"
        ext = R + 0.62
        s += f"\\node[leg] at ({f(ext * cos(radians(a)))},{f(ext * sin(radians(a)))}) {{${nom}$}};\n"
    if not corrige:
        s += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=2.2mm]}}] (125:{R + 0.55}) arc[start angle=125,end angle=95,radius={R + 0.55}];\n"
        s += "\\node[legG,anchor=north,align=center] at (0,1.25) {compteur bloqué\\\\sur $50$ km/h};\n"
        s += f"\\node[legG,anchor=north] at (0,-0.55) {{vue de dessus}};\n"
        return s + "\\end{tikzpicture}"
    L = 0.62
    vec = {}
    for nom, a in (("1", 150), ("2", 30)):
        x, y = R * cos(radians(a)), R * sin(radians(a))
        u = (sin(radians(a)), -cos(radians(a)))              # tangente, sens horaire
        vec[nom] = u
        s += f"\\draw[vecV] ({f(x)},{f(y)}) -- ++({f(L * u[0])},{f(L * u[1])});\n"
        if nom == "1":
            s += f"\\node[legV,anchor=west] at ({f(x + L * u[0] + 0.08)},{f(y + L * u[1] + 0.02)}) {{$\\vec{{v}}_1$}};\n"
        else:
            s += f"\\node[legV,anchor=north] at ({f(x + L * u[0])},{f(y + L * u[1] - 0.06)}) {{$\\vec{{v}}_2$}};\n"
    # Δv = v2 − v1, tracé au milieu du virage (point le plus haut) : vers le centre
    dv = (L * (vec["2"][0] - vec["1"][0]), L * (vec["2"][1] - vec["1"][1]))
    s += f"\\draw[vecV] (0,{R}) -- ++({f(dv[0])},{f(dv[1])});\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(R + dv[1] - 0.08)}) {{$\\Delta\\vec{{v}} = \\vec{{v}}_2 - \\vec{{v}}_1$\\\\vers le centre}};\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,-0.55) {{même valeur, directions différentes :\\\\$\\Delta\\vec{{v}} \\neq \\vec{{0}}$, donc $\\vec{{a}} \\neq \\vec{{0}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


# ====================================================================== b2 : palet qui ralentit (chronophotographie)
POINTS["b2"] = {"tau": 0.10, "v0": 0.55, "a": -0.50}       # x_k = v0 kτ + a (kτ)²/2


def b2_positions():
    P = POINTS["b2"]
    return [100 * (P["v0"] * k * P["tau"] + 0.5 * P["a"] * (k * P["tau"]) ** 2) for k in range(7)]   # en cm


def b2(corrige=False):
    xs = b2_positions()
    e = 0.25                                                 # échelle 1/4
    X = [x * e for x in xs]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!50,line width=0.6pt] (-0.4,-0.12) -- ({f(X[-1] + 0.35)},-0.12);\n"
    for k, x in enumerate(X):
        s += f"\\fill[otNavy] ({f(x)},0) circle (2.3pt);\n"
        s += f"\\node[leg,anchor=south] at ({f(x)},0.12) {{$M_{k}$}};\n"
    if not corrige:
        s += f"\\draw[vecG] (0,0.85) -- (1.4,0.85) node[legG,anchor=west] {{sens du mouvement}};\n"
        for (i, j, y) in ((1, 3, -0.6), (3, 5, -1.25)):
            s += f"\\draw[otMuted,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] ({f(X[i])},-0.2) -- ({f(X[i])},{f(y - 0.1)}) ({f(X[j])},-0.2) -- ({f(X[j])},{f(y - 0.1)});\n"
            s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.7mm]}}-{{Stealth[length=1.7mm]}}] ({f(X[i])},{f(y)}) -- ({f(X[j])},{f(y)});\n"
            s += f"\\node[leg,anchor=north] at ({f((X[i] + X[j]) / 2)},{f(y - 0.05)}) {{${nombre(xs[j] - xs[i], 1)}$ cm}};\n"
        s += f"\\node[legG,anchor=north west] at (-0.4,-1.75) {{une image toutes les $0{{,}}10$ s}};\n"
        return s + "\\end{tikzpicture}"
    P = POINTS["b2"]
    v2 = (xs[3] - xs[1]) / 100 / (2 * P["tau"])
    v4 = (xs[5] - xs[3]) / 100 / (2 * P["tau"])
    a3 = (v4 - v2) / (2 * P["tau"])
    ev, ea = 2.0, 1.0                                        # 1 cm pour 0,50 m/s ; 1 cm pour 1 m/s²
    for (k, v, y, nom) in ((2, v2, -0.5, "v_2"), (4, v4, -1.15, "v_4")):
        s += f"\\draw[otMuted,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] ({f(X[k])},-0.2) -- ({f(X[k])},{f(y)});\n"
        s += f"\\draw[vecV] ({f(X[k])},{f(y)}) -- ++({f(v * ev)},0);\n"
        if k == 2:
            s += f"\\node[legV,anchor=east] at ({f(X[k] - 0.08)},{f(y)}) {{$\\vec{{{nom}}}$ : ${nombre(v, 2)}$ m/s}};\n"
        else:
            s += f"\\node[legV,anchor=north] at ({f(X[k] + v * ev / 2)},{f(y - 0.08)}) {{$\\vec{{{nom}}}$ : ${nombre(v, 2)}$ m/s}};\n"
    y = -1.85
    s += f"\\draw[otMuted,line width=0.35pt,dash pattern=on 1.5pt off 1.5pt] ({f(X[3])},-0.2) -- ({f(X[3])},{f(y)});\n"
    s += f"\\draw[vecV] ({f(X[3])},{f(y)}) -- ++({f(a3 * ea)},0);\n"
    s += f"\\node[legV,anchor=east,align=right] at ({f(X[3] + a3 * ea - 0.06)},{f(y)}) {{$\\vec{{a}}_3$ : ${nombre(abs(a3), 2)}$ m/s$^2$,\\\\opposé au mouvement : ralenti}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)


# ====================================================================== b3 : v(t) d'un ascenseur
POINTS["b3"] = [(0, 0), (2, 3.0), (8, 3.0), (10, 0)]


def b3(corrige=False):
    pts = " ".join(f"({x},{y})" for x, y in POINTS["b3"])
    s = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.4cm, xmin=0, xmax=11.5, ymin=0, ymax=4.0, xtick={0,2,...,10},
  ytick={0,1,2,3}, minor x tick num=1, """ + ("grid=none, " if corrige else "grid=both, minor grid style={otRule!45,line width=0.25pt}, ") + r"""
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
"""
    if corrige:
        s += r"\fill[otGreen!25] (axis cs:0,0) -- " + " -- ".join(f"(axis cs:{x},{y})" for x, y in POINTS["b3"][1:]) + " -- cycle;\n"
        s += r"\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:2,0) -- (axis cs:2,3) (axis cs:8,0) -- (axis cs:8,3);" + "\n"
        s += r"\node[legV] at (axis cs:5,1.5) {$18$ m};" + "\n"
        s += r"\node[legV] at (axis cs:1.35,0.62) {$3$};" + "\n"
        s += r"\node[legV] at (axis cs:8.65,0.62) {$3$};" + "\n"
        s += r"\node[legV,anchor=south] at (axis cs:5,3.2) {aire totale : $3 + 18 + 3 = 24$ m};" + "\n"
    s += f"\\addplot[otNavy,line width=1.3pt] coordinates {{{pts}}};\n"
    return s + "\\end{axis}\n\\end{tikzpicture}"


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


# ====================================================================== b4 : décollage d'un avion
POINTS["b4"] = {"a": 2.0, "v": 80.0}


def _avion(x, y, s=1.0):
    return (f"\\begin{{scope}}[shift={{({f(x)},{f(y)})}},scale={s}]\n"
            "\\filldraw[draw=otNavy,fill=otNavy!15,line width=0.6pt] (-0.55,0.02) -- (0.38,0.02) .. controls (0.55,0.04) and (0.58,0.16) .. (0.42,0.2) -- (-0.45,0.2) -- (-0.62,0.48) -- (-0.72,0.48) -- (-0.66,0.12) -- cycle;\n"
            "\\filldraw[draw=otNavy,fill=otNavy!35,line width=0.5pt] (-0.12,0.1) -- (0.1,0.1) -- (-0.22,-0.12) -- (-0.32,-0.12) -- cycle;\n"
            "\\end{scope}\n")


def b4_enonce():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otRule!50] (-1.0,-0.42) rectangle (6.6,-0.22);\n"
    s += "\\draw[otInk!55,line width=0.5pt] (-1.0,-0.22) -- (6.6,-0.22);\n"
    s += _avion(0, -0.18) + _avion(5.4, -0.18)
    s += "\\draw[vecO] (-0.2,0.62) -- (0.9,0.62) node[legO,anchor=west] {$a = 2{,}0$ m/s$^2$ (constante)};\n"
    s += "\\node[legN,anchor=north] at (0,-0.5) {départ : $v_0 = 0$};\n"
    s += "\\node[legN,anchor=north] at (5.4,-0.5) {décollage : $v = 80$ m/s};\n"
    s += "\\node[legG,anchor=north] at (2.7,-1.05) {piste rectiligne (schéma sans échelle)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b4_enonce"] = b4_enonce()
FIGURES["b4_corrige"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, width=6.4cm, height=4.4cm, xmin=0, xmax=46, ymin=0, ymax=95, xtick={0,10,...,40},
  ytick={0,20,...,80}, axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west},
  y label style={at={(rel axis cs:0,1)},anchor=south}, xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
\fill[otGreen!25] (axis cs:0,0) -- (axis cs:40,80) -- (axis cs:40,0) -- cycle;
\addplot[otNavy,line width=1.3pt] coordinates {(0,0) (40,80)};
\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,80) -- (axis cs:40,80);
\node[legV,align=center] at (axis cs:29,22) {aire : $\tfrac{1}{2} \times 40 \times 80$\\$= 1\,600$ m};
\node[legV,anchor=north west,align=left] at (axis cs:2,74) {pente $2{,}0$ m/s$^2$ :\\$t = 80/2{,}0 = 40$ s};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== b5 : ballon lancé (v et a en trois points)
POINTS["b5"] = {"v0x": 4.0, "v0y": 6.0, "g": 9.8, "tA": 0.20, "tD": 1.00}


def b5(corrige=False):
    P = POINTS["b5"]
    e, ev, ea = 1.2, 0.22, 0.092                             # 1 m -> 1,2 cm ; 1 m/s -> 0,22 cm ; 1 m/s² -> 0,092 cm
    tS = P["v0y"] / P["g"]
    tF = 2 * tS
    pos = lambda t: (P["v0x"] * t * e, (P["v0y"] * t - 0.5 * P["g"] * t * t) * e)
    vit = lambda t: (P["v0x"], P["v0y"] - P["g"] * t)
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!60,line width=0.7pt] (-0.3,0) -- ({f(pos(tF)[0] + 0.5)},0);\n"
    pts = " ".join(f"({f(pos(t)[0])},{f(pos(t)[1])})" for t in [tF * i / 50 for i in range(51)])
    s += f"\\draw[trajet] plot[smooth] coordinates {{{pts}}};\n"
    for nom, t, ancre, d in (("A", P["tA"], "east", (-0.12, 0.0)), ("S", tS, "south", (0, 0.1)), ("D", P["tD"], "south west", (0.08, 0.08))):
        x, y = pos(t)
        vx, vy = vit(t)
        s += f"\\draw[vecN] ({f(x)},{f(y)}) -- ++({f(vx * ev)},{f(vy * ev)});\n"
        s += f"\\draw[vecO] ({f(x)},{f(y)}) -- ++(0,{f(-P['g'] * ea)});\n"
        s += f"\\fill[otInk] ({f(x)},{f(y)}) circle (2.0pt);\n"
        s += f"\\node[leg,anchor={ancre}] at ({f(x + d[0])},{f(y + d[1])}) {{{nom}}};\n"
        if corrige:
            av = degrees(atan2(vy, vx))
            if abs(vy) < 1e-9:
                s += f"\\draw[otGreenDark,line width=0.7pt] ({f(x + 0.22)},{f(y)}) -- ({f(x + 0.22)},{f(y - 0.22)}) -- ({f(x)},{f(y - 0.22)});\n"
            else:
                r = 0.34
                s += f"\\draw[otGreenDark,line width=0.9pt] ({f(x + r * cos(radians(-90)))},{f(y + r * sin(radians(-90)))}) arc[start angle=-90,end angle={f(av)},radius={r}];\n"
    if corrige:
        xA, yA = pos(P["tA"])
        xS, yS = pos(tS)
        xD, yD = pos(P["tD"])
        s += f"\\node[legV,anchor=west] at ({f(xA + 0.45)},{f(yA - 0.32)}) {{obtus : ralenti}};\n"
        s += f"\\node[legV,anchor=west] at ({f(xS + 0.15)},{f(yS - 0.72)}) {{droit}};\n"
        s += f"\\node[legV,anchor=north east] at ({f(xD - 0.15)},{f(yD - 0.85)}) {{aigu : accéléré}};\n"
    s += f"\\node[legN,anchor=north west] at (-0.3,-0.15) {{bleu : vecteur vitesse}};\n"
    s += f"\\node[legO,anchor=north west] at (-0.3,-0.6) {{orange : vecteur accélération}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== c1 : quelle flèche est l'accélération ?
def c1_enonce():
    R, th = 2.2, radians(50)
    M = (R * cos(th), R * sin(th))
    ut = (-sin(th), cos(th))
    un = (-cos(th), -sin(th))
    dirs = {"1": ut, "2": un, "3": (-un[0], -un[1]), "4": ((ut[0] + un[0]) / sqrt(2), (ut[1] + un[1]) / sqrt(2))}
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!60,line width=0.7pt] (0,0) circle ({R});\n"
    s += "\\fill[otInk] (0,0) circle (1.6pt); \\node[legG,anchor=north] at (0,-0.08) {$O$};\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (-150:{R + 0.3}) arc[start angle=-150,end angle=-110,radius={R + 0.3}];\n"
    s += f"\\node[legG,anchor=north east] at (-135:{R + 0.4}) {{sens du mouvement}};\n"
    for nom, (dx, dy) in dirs.items():
        L = 1.1
        s += f"\\draw[otInk,line width=1.0pt,-{{Stealth[length=2.4mm]}}] ({f(M[0])},{f(M[1])}) -- ++({f(L * dx)},{f(L * dy)});\n"
        s += f"\\node[leg,font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont] at ({f(M[0] + (L + 0.25) * dx)},{f(M[1] + (L + 0.25) * dy)}) {{{nom}}};\n"
    s += f"\\fill[otInk] ({f(M[0])},{f(M[1])}) circle (2.2pt);\n"
    s += f"\\node[leg,anchor=west] at ({f(M[0] + 0.16)},{f(M[1] + 0.02)}) {{$M$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c1_enonce"] = c1_enonce()
FIGURES["c1_corrige"] = frenet(theta_deg=50, vt=1.3, at=0.0, an=1.3, vert=True, legende_a=r"\vec{a}", R=2.2).replace(
    "\\end{tikzpicture}", r"\node[leg,text=otGreenDark,anchor=west,align=left] at (2.5,-0.5) {uniforme : $a_t = 0$ ;\\$\vec{a}$ vers le centre :\\la flèche 2};" + "\n\\end{tikzpicture}")


# ====================================================================== c2 : tambour de lave-linge
POINTS["c2"] = {"D": 0.50, "N": 1200}                        # diamètre (m), tours par minute


def c2(corrige=False):
    R = 1.5
    th = radians(60)
    M = (R * cos(th), R * sin(th))
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=1.4pt] (0,0) circle ({R});\n"
    s += f"\\draw[otInk!35,line width=0.5pt] (0,0) circle ({R + 0.22});\n"
    s += "\\fill[otInk] (0,0) circle (1.5pt); \\node[legG,anchor=south west] at (0.04,0.04) {$O$};\n"
    s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.7mm]}}-{{Stealth[length=1.7mm]}}] (-{R},-0.45) -- ({R},-0.45);\n"
    s += "\\node[leg,anchor=north] at (0,-0.5) {$D = 50$ cm};\n"
    s += f"\\filldraw[draw=otOrange!85!black,fill=otOrange!45,line width=0.6pt] ({f(M[0])},{f(M[1])}) circle (0.12);\n"
    s += f"\\draw[repere] ({f(M[0] + 0.08)},{f(M[1] + 0.1)}) -- (1.25,2.05);\n"
    s += "\\node[legO,anchor=south] at (1.25,2.05) {chaussette (point $M$)};\n"
    s += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=2.2mm]}}] (200:{R + 0.45}) arc[start angle=200,end angle=150,radius={R + 0.45}];\n"
    s += f"\\node[legG,anchor=east] at (175:{R + 0.55}) {{$1\\,200$ tr/min}};\n"
    if corrige:
        u = (-cos(th), -sin(th))
        s += f"\\draw[vecV] ({f(M[0])},{f(M[1])}) -- ++({f(0.95 * u[0])},{f(0.95 * u[1])});\n"
        s += f"\\node[legV,anchor=west] at ({f(M[0] - 0.95 * cos(th) * 0.5 + 0.12)},{f(M[1] - 0.95 * sin(th) * 0.5 - 0.06)}) {{$\\vec{{a}}$}};\n"
        s += f"\\node[legV,anchor=north,align=center] at (0,-1.95) {{$R = 0{{,}}25$ m, $T = 0{{,}}050$ s\\\\$a = \\dfrac{{4\\pi^2 R}}{{T^2}} \\approx 3{{,}}9 \\times 10^{{3}}$ m/s$^2$ (vers $O$)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)


# ====================================================================== c3 : quatre situations (figures de choix, neutres)
def c3_panneau(cas, vert=False):
    s = "\\begin{tikzpicture}\n"
    sa, la = ("vecV", "legV") if vert else ("vecO", "legO")
    if cas == "droite":
        s += "\\draw[otInk!60,line width=0.8pt] (-1.2,0) -- (1.6,0);\n"
        s += "\\node[pt] at (0,0) {};\n"
        s += "\\draw[vecN] (0,0) -- (1.05,0) node[legN,anchor=south] {$\\vec{v}$};\n"
        s += f"\\draw[{sa}] (0,0) -- (-0.7,0) node[{la},anchor=south] {{$\\vec{{a}}$}};\n"
        s += "\\path (0,-1.15) -- (0,0.6);\n"
        return s + "\\end{tikzpicture}"
    at = {"avant": 0.5, "centre": 0.0, "arriere": -0.5}[cas]
    s += f"\\draw[otInk!60,line width=0.8pt] ({f(-1.8 * sin(radians(40)))},{f(-1.8 + 1.8 * cos(radians(40)))}) arc[start angle=130,end angle=50,radius=1.8];\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) -- (0,-1.15);\n"
    s += "\\node[pt] at (0,0) {};\n"
    s += "\\draw[vecN] (0,0) -- (1.05,0) node[legN,anchor=south] {$\\vec{v}$};\n"
    s += f"\\draw[{sa}] (0,0) -- ({f(at)},-0.85);\n"
    if at > 0:
        s += f"\\node[{la},anchor=west] at ({f(at + 0.05)},-0.8) {{$\\vec{{a}}$}};\n"
    elif at < 0:
        s += f"\\node[{la},anchor=east] at ({f(at - 0.05)},-0.8) {{$\\vec{{a}}$}};\n"
    else:
        s += f"\\node[{la},anchor=west] at (0.08,-0.55) {{$\\vec{{a}}$}};\n"
    s += "\\node[legG,anchor=north] at (0,-1.15) {vers le centre};\n"
    return s + "\\end{tikzpicture}"


for _k, _cas in enumerate(("avant", "centre", "arriere", "droite")):
    FIGURES["c3_" + "abcd"[_k]] = c3_panneau(_cas)


def c3_corrige():
    s = "\\begin{tikzpicture}\n"
    textes = [("circulaire accéléré", r"$\vec{a}$ penche vers l’avant"), ("circulaire uniforme", r"$\vec{a}$ vers le centre"),
              ("circulaire ralenti", r"$\vec{a}$ penche vers l’arrière"), ("rectiligne ralenti", r"$\vec{a}$ opposé à $\vec{v}$")]
    for k, cas in enumerate(("avant", "centre", "arriere", "droite")):
        X = 3.9 * (k % 2)
        Y = -3.0 * (k // 2)
        corps = c3_panneau(cas, vert=True).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")
        s += f"\\begin{{scope}}[shift={{({X},{Y})}}]\n{corps}\\end{{scope}}\n"
        s += f"\\node[legV,anchor=north,align=center] at ({X},{f(Y - 1.55)}) {{{textes[k][0]} :\\\\{textes[k][1]}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c3_corrige"] = c3_corrige()


# ====================================================================== c4 : classement des accélérations (corrigé, échelle log)
POINTS["c4"] = {
    "grande roue": {"R": 30.0, "T": 600.0},
    "équateur": {"R": 6.37e6, "T": 86400.0},
    "rond-point": {"R": 25.0, "v": 10.0},
    "ventilateur": {"R": 0.20, "T": 60 / 1500},
}


def acc_c4(d):
    if "v" in d:
        return d["v"] ** 2 / d["R"]
    return 4 * pi ** 2 * d["R"] / d["T"] ** 2


def sci(a):
    """3.29e-3 -> '3{,}3 \\times 10^{-3}' ; 4.0 -> '4{,}0'."""
    if 1 <= a < 10:
        return nombre(a, 1)
    p = int(f"{a:e}".split("e")[1])
    m = a / 10 ** p
    return f"{nombre(m, 1)} \\times 10^{{{p}}}"


def c4_corrige():
    e = 0.8
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] ({f(-0.3)},0) -- ({f(7.4 * e)},0) node[legG,anchor=west] {{$a$ (m/s$^2$)}};\n"
    for p in range(-3, 5):
        x = (p + 3) * e
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},0.08) -- ({f(x)},-0.08) node[legG,anchor=north] {{$10^{{{p}}}$}};\n"
    hauts = [0.35, 1.3, 0.35, 0.35]
    ancres = [('south east', 0.3), ('south', 0.0), ('south', 0.0), ('south', 0.0)]
    for (nom, d), h, (anc, dx) in zip(POINTS["c4"].items(), hauts, ancres):
        a = acc_c4(d)
        x = (log10(a) + 3) * e
        s += f"\\fill[otGreenDark] ({f(x)},0) circle (2.3pt);\n"
        if h > 1:
            s += f"\\draw[otGreenDark,line width=0.4pt] ({f(x)},0.1) -- ({f(x)},{f(h - 0.06)});\n"
        s += f"\\node[legV,anchor={anc},align=center] at ({f(x + dx)},{f(h)}) {{{nom}\\\\${sci(a)}$}};\n"
    s += f"\\node[legG,anchor=north,align=center] at ({f(3.5 * e)},-0.6) {{échelle logarithmique :\\\\chaque graduation multiplie par 10}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c4_corrige"] = c4_corrige()


# ====================================================================== c5 : programme Python (trois points du cercle)
POINTS["c5"] = {"R": 0.50, "T": 2.0, "tau": 0.10}


def c5_corrige():
    P = POINTS["c5"]
    e = 4.0                                                    # 1 m -> 4 cm
    R = P["R"] * e
    w = 2 * pi * P["tau"] / P["T"]
    pts = [(P["R"] * cos(i * w), P["R"] * sin(i * w)) for i in range(3)]
    ax = (pts[2][0] - 2 * pts[1][0] + pts[0][0]) / P["tau"] ** 2
    ay = (pts[2][1] - 2 * pts[1][1] + pts[0][1]) / P["tau"] ** 2
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[trajet] (-8:{f(R)}) arc[start angle=-8,end angle=60,radius={f(R)}];\n"
    s += "\\fill[otInk] (0,0) circle (1.6pt); \\node[legG,anchor=north east] at (-0.04,-0.04) {$O$};\n"
    s += f"\\draw[axeF] (-0.4,0) -- ({f(R + 0.45)},0) node[legG,anchor=south] {{$x$}};\n"
    s += f"\\draw[axeF] (0,-0.4) -- (0,{f(R + 0.5)}) node[legG,anchor=south] {{$y$}};\n"
    for i, (x, y) in enumerate(pts):
        s += f"\\fill[otNavy] ({f(x * e)},{f(y * e)}) circle (2.3pt);\n"
        if i == 0:
            s += f"\\node[legN,anchor=north west] at ({f(x * e + 0.1)},-0.1) {{point 0}};\n"
        else:
            s += f"\\node[legN,anchor=west] at ({f(x * e + 0.14)},{f(y * e + 0.06)}) {{point {i}}};\n"
    k = 0.30                                                   # 1 cm pour 3,3 m/s²
    x1, y1 = pts[1][0] * e, pts[1][1] * e
    s += f"\\draw[vecV] ({f(x1)},{f(y1)}) -- ++({f(ax * k)},{f(ay * k)});\n"
    s += f"\\node[legV,anchor=south east] at ({f(x1 + ax * k * 0.55 - 0.05)},{f(y1 + ay * k * 0.55 + 0.08)}) {{$\\vec{{a}}$}};\n"
    s += f"\\node[legV,anchor=north west,align=left] at (0.3,-0.65) {{approchée : $4{{,}}9$ m/s$^2$, vers $O$\\\\exacte : $\\dfrac{{4\\pi^2 R}}{{T^2}} \\approx 4{{,}}9$ m/s$^2$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c5_corrige"] = c5_corrige()


# ====================================================================== épreuve : le karting
POINTS["ex"] = {"k": 1.5, "tB": 6.0, "R": 40.0, "afrein": 6.0}   # x = k t² sur AB ; virage demi-cercle ; freinage


def ex_enonce():
    P = POINTS["ex"]
    e = 1 / 15                                                 # 1 cm pour 15 m
    vB = 2 * P["k"] * P["tB"]
    AB = P["k"] * P["tB"] ** 2 * e
    R = P["R"] * e
    CD = vB ** 2 / (2 * P["afrein"]) * e
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!45,line width=5pt] (0,0) -- ({f(AB)},0) arc[start angle=-90,end angle=90,radius={f(R)}] -- ({f(AB - CD - 0.6)},{f(2 * R)});\n"
    s += f"\\draw[otInk!80,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,0) -- ({f(AB)},0) arc[start angle=-90,end angle=90,radius={f(R)}] -- ({f(AB - CD - 0.6)},{f(2 * R)});\n"
    s += f"\\fill[otInk] ({f(AB)},{f(R)}) circle (1.5pt); \\node[legG,anchor=east] at ({f(AB - 0.08)},{f(R)}) {{$O$}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.7mm]}}-{{Stealth[length=1.7mm]}}] ({f(AB + 0.05)},{f(R)}) -- ({f(AB + R - 0.12)},{f(R)});\n"
    s += f"\\node[legG,anchor=south] at ({f(AB + R / 2)},{f(R + 0.05)}) {{$R = 40$ m}};\n"
    for nom, (x, y), anc in (("A", (0, 0), "north"), ("B", (AB, 0), "north"), ("C", (AB, 2 * R), "south"), ("D", (AB - CD, 2 * R), "south")):
        s += f"\\fill[otNavy] ({f(x)},{f(y)}) circle (2.4pt);\n"
        s += f"\\node[leg,font=\\otMedium\\fontsize{{10}}{{12}}\\selectfont,anchor={anc}] at ({f(x)},{f(y + (-0.18 if anc == 'north' else 0.18))}) {{{nom}}};\n"
    s += f"\\draw[vecG] ({f(AB * 0.3)},-0.55) -- ({f(AB * 0.7)},-0.55);\n"
    s += f"\\node[legG,anchor=north] at ({f(AB * 0.5)},-0.62) {{départ arrêté en A}};\n"
    s += f"\\draw[vecG] ({f(AB - CD * 0.3)},{f(2 * R + 0.55)}) -- ({f(AB - CD * 0.7)},{f(2 * R + 0.55)});\n"
    s += f"\\node[legG,anchor=south] at ({f(AB - CD * 0.5)},{f(2 * R + 0.62)}) {{freinage, arrêt en D}};\n"
    s += f"\\node[legG,anchor=west,align=left] at ({f(AB + R + 0.25)},{f(R + 0.9)}) {{virage :\\\\vitesse\\\\constante}};\n"
    s += f"\\node[legG,anchor=west] at (-0.2,{f(R)}) {{vue de dessus}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex_enonce"] = ex_enonce()

FIGURES["x3_corrige"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, width=6.0cm, height=4.4cm, xmin=0, xmax=7.2, ymin=0, ymax=22, xtick={0,1,...,6},
  ytick={0,6,12,18}, axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west},
  y label style={at={(rel axis cs:0,1)},anchor=south}, xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
\fill[otGreen!25] (axis cs:0,0) -- (axis cs:6,18) -- (axis cs:6,0) -- cycle;
\addplot[otNavy,line width=1.3pt] coordinates {(0,0) (6,18)};
\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,18) -- (axis cs:6,18);
\node[legV,align=center] at (axis cs:4.35,4.8) {aire : $\tfrac{1}{2} \times 6{,}0 \times 18$\\$= 54$ m};
\node[legN,anchor=south east] at (axis cs:2.9,10.5) {$v = 3{,}0\,t$};
\end{axis}
\end{tikzpicture}"""

FIGURES["x4_corrige"] = frenet(theta_deg=35, vt=1.3, at=0.0, an=1.35, vert=True, legende_a=r"\vec{a}", R=2.2).replace(
    "\\end{tikzpicture}", r"\node[leg,text=otGreenDark,anchor=west,align=left] at (2.5,-0.5) {$a_t = 0$ ; $a = a_n = \dfrac{v^2}{R}$\\[2pt]$= \dfrac{18^2}{40} \approx 8{,}1$ m/s$^2$\\vers le centre};" + "\n\\end{tikzpicture}")

FIGURES["x6_corrige"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, width=5.6cm, height=4.4cm, xmin=0, xmax=3.8, ymin=0, ymax=22, xtick={0,1,2,3},
  ytick={0,6,12,18}, axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west},
  y label style={at={(rel axis cs:0,1)},anchor=south}, xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
\fill[otGreen!25] (axis cs:0,0) -- (axis cs:0,18) -- (axis cs:3,0) -- cycle;
\addplot[otNavy,line width=1.3pt] coordinates {(0,18) (3,0)};
\node[legV,align=center] at (axis cs:0.95,5.2) {aire :\\$\tfrac{1}{2} \times 3{,}0 \times 18$\\$= 27$ m};
\node[legN,anchor=south west,align=left] at (axis cs:1.75,9.5) {pente :\\$-6{,}0$ m/s$^2$};
\end{axis}
\end{tikzpicture}"""


def x8_corrige():
    P = POINTS["ex"]
    vB = 2 * P["k"] * P["tB"]
    t1 = P["tB"]
    t2 = pi * P["R"] / vB
    t3 = vB / P["afrein"]
    e = 0.42                                                   # 1 s -> 0,42 cm
    s = "\\begin{tikzpicture}\n"
    x = 0.0
    for nom, d, coul in (("ligne droite AB", t1, "otNavy!18"), ("virage BC", t2, "otGreen!25"), ("freinage CD", t3, "otOrange!25")):
        s += f"\\filldraw[fill={coul},draw=otInk!60,line width=0.5pt] ({f(x)},0) rectangle ({f(x + d * e)},0.55);\n"
        s += f"\\node[leg,anchor=south,align=center] at ({f(x + d * e / 2)},0.62) {{{nom}}};\n"
        s += f"\\node[legV,anchor=north] at ({f(x + d * e / 2)},-0.06) {{${nombre(d, 1)}$ s}};\n"
        x += d * e
    s += f"\\draw[otGreenDark,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0,-0.75) -- ({f(x)},-0.75);\n"
    s += f"\\node[legV,anchor=north] at ({f(x / 2)},-0.8) {{total : $6{{,}}0 + 7{{,}}0 + 3{{,}}0 \\approx 16$ s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x8_corrige"] = x8_corrige()


# Dans les corrigés, le vert « réponse » est écrit en clair (otGreenDark), comme le demande le contrôle des quiz
for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
