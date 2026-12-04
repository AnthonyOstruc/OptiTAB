# -*- coding: utf-8 -*-
r"""Figures du quiz « Mouvement dans un champ uniforme » (physique-chimie Terminale, notion 446).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : traj, vecN, vecO, vecV, plaque, tirets…). Vitesses en bleu marine, forces et
champs en orange ; dans les corrigés, ce que l'élève trouve est en vert.
Les trajectoires sont CALCULÉES à partir des équations horaires et des données (valeurs dans POINTS, relues par
verif_quiz.py). Les schémas de l'imprimante agrandissent les déviations (indiqué sur la figure).
"""
import importlib.util
from math import cos, floor, log10, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig446_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
G = 9.81
E_CH = 1.6e-19                                              # charge élémentaire (C)
M_E = 9.11e-31                                              # masse de l'électron (kg)
M_P = 1.67e-27                                              # masse du proton (kg)


def f(x):
    return f"{x:.3f}"


def nombre(x, dec):
    return f"{x:.{dec}f}".replace(".", "{,}")


def sci(x, dec=1):
    e = floor(log10(abs(x)))
    m = x / 10 ** e
    if round(abs(m), dec) >= 10:
        m, e = m / 10, e + 1
    return f"{nombre(m, dec)} \\times 10^{{{e}}}"


def courbe(pts):
    return " ".join(f"({f(x)},{f(y)})" for x, y in pts)


def sol(x0, x1, y=0.0, prof=0.18):
    return (f"\\fill[otRule!45] ({f(x0)},{f(y - prof)}) rectangle ({f(x1)},{f(y)});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n")


def lancer(v0, al, h, n=60):
    """Positions (x, z) en mètres d'un projectile lancé de la hauteur h, jusqu'au sol (z = 0)."""
    a = radians(al)
    vx, vz = v0 * cos(a), v0 * sin(a)
    tf = (vz + sqrt(vz * vz + 2 * G * h)) / G
    return [(vx * t, h + vz * t - G * t * t / 2) for t in [tf * i / n for i in range(n + 1)]], vx, vz, tf


def angle(x, y, al, r=0.6, nom="$\\alpha$"):
    """Arc de l'angle de tir et sa lettre, avec la demi-droite horizontale de référence."""
    s = f"\\draw[tirets] ({f(x)},{f(y)}) -- ({f(x + r + 0.45)},{f(y)});\n"
    s += f"\\draw[otMuted,line width=0.5pt] ({f(x + r)},{f(y)}) arc[start angle=0,end angle={al},radius={r}];\n"
    s += f"\\node[legG,anchor=west] at ({f(x + (r + 0.05) * cos(radians(al / 2)))},{f(y + (r + 0.05) * sin(radians(al / 2)))}) {{{nom}}};\n"
    return s


# ====================================================================== a1 : l'accélération au sommet
POINTS["a1"] = {"v0": 9.0, "alpha": 55.0}


def a1(corrige=False):
    P = POINTS["a1"]
    e = 0.8                                                    # cm par mètre
    pts, vx, vz, tf = lancer(P["v0"], P["alpha"], 0.0)
    xm = pts[-1][0] * e
    s = "\\begin{tikzpicture}\n" + sol(-0.6, xm + 0.6)
    s += f"\\draw[{'trajV' if corrige else 'traj'}] plot[smooth] coordinates {{{courbe([(x * e, z * e) for x, z in pts])}}};\n"
    s += "\\filldraw[draw=otInk!80,fill=otInk!35,line width=0.5pt] (0,0.08) circle (0.08);\n"
    ts = vz / G
    S = (vx * ts * e, (vz * ts - G * ts * ts / 2) * e)
    s += f"\\node[pt] at ({f(S[0])},{f(S[1])}) {{}};\n"
    if not corrige:
        s += f"\\draw[vecN] (0,0) -- ++({P['alpha']}:1.0);\n\\node[legN,anchor=east] at (0.22,0.6) {{$\\vec{{v}}_0$}};\n"
        s += f"\\node[leg,anchor=south] at ({f(S[0])},{f(S[1] + 0.1)}) {{sommet S}};\n"
        return s + "\\end{tikzpicture}"
    kv, kg = 0.09, 0.6                                          # cm par m/s ; longueur de la flèche g
    for frac in (0.3, 0.5, 0.8):
        t = tf * frac
        M = (vx * t * e, (vz * t - G * t * t / 2) * e)
        s += f"\\node[pt] at ({f(M[0])},{f(M[1])}) {{}};\n"
        s += f"\\draw[vecN] ({f(M[0])},{f(M[1])}) -- ++({f(vx * kv)},{f((vz - G * t) * kv)});\n"
        s += f"\\draw[vecV] ({f(M[0])},{f(M[1])}) -- ++(0,{f(-kg)});\n"
    t1 = tf * 0.3
    M1 = (vx * t1 * e, (vz * t1 - G * t1 * t1 / 2) * e)
    s += f"\\node[legV,anchor=west] at ({f(S[0] + 0.07)},{f(S[1] - 0.5)}) {{$\\vec{{a}} = \\vec{{g}}$}};\n"
    s += f"\\node[legN,anchor=south east] at ({f(M1[0] + 0.05)},{f(M1[1] + 0.08)}) {{$\\vec{{v}}$}};\n"
    s += f"\\node[legV,anchor=south] at ({f(S[0])},{f(S[1] + 0.12)}) {{sommet S}};\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(xm / 2)},-0.35) {{même accélération $\\vec{{a}} = \\vec{{g}}$ en tout point, sommet compris ;\\\\au sommet, $\\vec{{v}}$ est horizontale : seule $v_z$ s’annule}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


# ====================================================================== a2 : pierre lancée du haut d'une falaise
POINTS["a2"] = {"h": 20.0, "v0": 15.0, "alpha": 30.0}


def a2(corrige=False):
    P = POINTS["a2"]
    e = 0.12
    pts, vx, vz, tf = lancer(P["v0"], P["alpha"], P["h"])
    H = P["h"] * e
    xm = pts[-1][0] * e
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otNavy!8] (0,-0.3) rectangle ({f(xm + 0.9)},0);\n\\draw[otNavy!45,line width=0.6pt] (0,0) -- ({f(xm + 0.9)},0);\n"
    s += f"\\filldraw[draw=otInk!70,fill=otRule!60,line width=0.7pt] (-1.3,-0.3) -- (-1.3,{f(H)}) -- (0,{f(H)}) -- (0,-0.3);\n"
    s += f"\\draw[axeF] (0,0) -- ({f(xm + 1.1)},0) node[legG,anchor=west] {{$x$}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(H + 1.25)}) node[legG,anchor=south] {{$z$}};\n"
    s += "\\node[legG,anchor=north west] at (0.04,-0.04) {$O$};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-1.55,0) -- (-1.55,{f(H)});\n\\node[legG,anchor=east] at (-1.6,{f(H / 2)}) {{$h = 20$ m}};\n"
    st = "trajV" if corrige else "tirets"
    s += f"\\draw[{st}] plot[smooth] coordinates {{{courbe([(x * e, z * e) for x, z in pts])}}};\n"
    s += f"\\filldraw[draw=otInk!85,fill=otInk!55,line width=0.5pt] (0,{f(H)}) circle (0.07);\n"
    s += f"\\draw[vecN] (0,{f(H)}) -- ++({P['alpha']}:1.15) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    s += angle(0, H, P["alpha"], r=0.55)
    s += "\\node[legG,anchor=north] at (-0.65,-0.35) {falaise};\n"
    if corrige:
        ts = vz / G
        S = (vx * ts * e, (P["h"] + vz * ts - G * ts * ts / 2) * e)
        s += f"\\node[pt] at ({f(S[0])},{f(S[1])}) {{}};\n\\node[legV,anchor=south] at ({f(S[0] + 0.3)},{f(S[1] + 0.08)}) {{$v_z = 0$}};\n"
        s += (f"\\node[legV,anchor=north,align=center] at ({f(xm / 2)},-0.75) {{$v_{{0z}} = v_0\\sin\\alpha = 7{{,}}5$ m/s et $z(0) = h = 20$ m :\\\\"
              f"$z(t) = -\\tfrac{{1}}{{2}}\\,g\\,t^2 + v_{{0z}}\\,t + h = -4{{,}}9\\,t^2 + 7{{,}}5\\,t + 20$}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)


# ====================================================================== a3 : ballon frappé depuis le sol (portée)
POINTS["a3"] = {"v0": 12.0, "alpha": 35.0}


def a3(corrige=False):
    P = POINTS["a3"]
    e = 0.36
    pts, vx, vz, tf = lancer(P["v0"], P["alpha"], 0.0)
    xm = pts[-1][0] * e
    s = "\\begin{tikzpicture}\n" + sol(-0.5, xm + 0.6)
    s += f"\\draw[{'trajV' if corrige else 'tirets'}] plot[smooth] coordinates {{{courbe([(x * e, z * e) for x, z in pts])}}};\n"
    s += "\\filldraw[draw=otInk!80,fill=white,line width=0.6pt] (0,0.1) circle (0.1);\n"
    s += f"\\draw[vecN] (0,0.1) -- ++({P['alpha']}:1.2) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    s += angle(0, 0.1, P["alpha"], r=0.55)
    if corrige:
        xp = P["v0"] ** 2 * sin(radians(2 * P["alpha"])) / G
        s += f"\\draw[tirets] ({f(xm)},-0.05) -- ({f(xm)},-0.6);\n\\draw[tirets] (0,-0.05) -- (0,-0.6);\n"
        s += f"\\draw[otGreenDark,line width=0.6pt,<->] (0,-0.5) -- ({f(xm)},-0.5);\n"
        s += f"\\node[legV,anchor=north] at ({f(xm / 2)},-0.55) {{portée $x_{{\\mathrm{{P}}}} = \\dfrac{{v_0^2\\sin 2\\alpha}}{{g}} = \\dfrac{{12^2 \\times \\sin 70^\\circ}}{{9{{,}}81}} \\approx {nombre(xp, 1)}$ m}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a3_enonce"] = a3(False)
FIGURES["a3_corrige"] = a3(True)


# ====================================================================== a5 : jet d'eau, de l'équation de la trajectoire aux conditions initiales
POINTS["a5"] = {"A": -0.20, "B": 1.0, "C": 0.50}               # z = A x² + B x + C (mètres)


def a5(corrige=False):
    P = POINTS["a5"]
    e = 0.85
    xs = (-P["B"] - sqrt(P["B"] ** 2 - 4 * P["A"] * P["C"])) / (2 * P["A"])   # retour au sol
    pts = [(x * e, (P["A"] * x * x + P["B"] * x + P["C"]) * e) for x in [xs * i / 60 for i in range(61)]]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] (0,0) -- ({f(6.3 * e)},0) node[legG,anchor=west] {{$x$ (m)}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(2.3 * e)}) node[legG,anchor=south] {{$z$ (m)}};\n"
    for k in range(1, 7):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(k * e)},0) -- ({f(k * e)},-0.08) node[legG,anchor=north] {{${k}$}};\n"
    for k in (1, 2):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(k * e)}) -- (-0.08,{f(k * e)}) node[legG,anchor=east] {{${k}$}};\n"
    s += "\\node[legG,anchor=north east] at (-0.02,-0.02) {$0$};\n"
    zc = P["C"] * e
    s += f"\\filldraw[draw=otInk!80,fill=otInk!40,line width=0.5pt] (-0.5,{f(zc - 0.07)}) rectangle (0,{f(zc + 0.07)});\n"
    s += f"\\node[legG,anchor=east] at (-0.55,{f(zc)}) {{buse}};\n"
    s += f"\\draw[{'trajV' if corrige else 'traj'}] plot[smooth] coordinates {{{courbe(pts)}}};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    s += f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{f(zc)}) -- (1.25,{f(zc + 1.25)});\n"
    s += angle(0, zc, 45, r=0.6, nom="$45^\\circ$")
    s += (f"\\node[legV,anchor=north,align=center] at ({f(3.0 * e)},-0.6) {{tangente au départ : $\\tan\\alpha = 1{{,}}0$, $\\alpha = 45^\\circ$\\\\"
          f"$\\dfrac{{g}}{{2\\,v_0^2\\cos^2\\alpha}} = 0{{,}}20$ : $v_0^2 = \\dfrac{{9{{,}}81}}{{2 \\times 0{{,}}20 \\times 0{{,}}50}} \\approx 49$\\\\donc $v_0 \\approx 7{{,}}0$ m/s}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== condensateurs (b1, b2, b4, b5)
def plaques(L=4.0, d=1.6, signes=("+", "-"), xs_E=(), cote=None):
    s = f"\\fill[plaque] (0,{f(d)}) rectangle ({f(L)},{f(d + 0.15)});\n\\fill[plaque] (0,-0.15) rectangle ({f(L)},0);\n"
    if signes:
        s += f"\\node[legO,anchor=east] at (-0.1,{f(d + 0.08)}) {{{signes[0]}}};\n\\node[legO,anchor=east] at (-0.1,-0.08) {{{signes[1]}}};\n"
    for x in xs_E:
        s += f"\\draw[otOrange!70!black,line width=0.6pt,-{{Stealth[length=2mm]}}] ({f(x)},{f(d - 0.1)}) -- ({f(x)},0.1);\n"
    if cote:
        s += f"\\draw[otMuted,line width=0.5pt,<->] ({f(L + 0.35)},0) -- ({f(L + 0.35)},{f(d)});\n\\node[legG,anchor=west] at ({f(L + 0.4)},{f(d / 2)}) {{{cote}}};\n"
    return s


POINTS["b1"] = {"U": 300.0, "d": 0.015}


def b1(corrige=False):
    P = POINTS["b1"]
    s = "\\begin{tikzpicture}\n" + plaques(signes=("$+$", "$-$"), xs_E=(0.8, 1.6, 2.4, 3.2) if corrige else (), cote="$d = 1{,}5$ cm")
    s += "\\node[leg,anchor=east] at (-0.55,0.8) {$U = 300$ V};\n"
    if corrige:
        s += "\\node[legO,anchor=west] at (3.28,0.8) {$\\vec{E}$};\n"
        s += (f"\\node[legV,anchor=north,align=center] at (2.0,-0.3) {{$\\vec{{E}}$ de la plaque $+$ vers la plaque $-$ :\\\\"
              f"$E = \\dfrac{{U}}{{d}} = \\dfrac{{300}}{{0{{,}}015}} = {sci(P['U'] / P['d'])}$ V/m}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


def b2(corrige=False):
    s = "\\begin{tikzpicture}\n" + plaques(signes=("$+$", "$-$"), xs_E=(0.45, 2.05, 3.78) if corrige else ())
    s += "\\filldraw[draw=otOrange!80!black,fill=otOrange!35,line width=0.6pt] (1.4,0.8) circle (0.1);\n"
    s += "\\node[leg,anchor=south] at (1.4,0.95) {proton};\n"
    s += "\\filldraw[draw=otNavy,fill=otNavy!30,line width=0.6pt] (2.9,0.8) circle (0.1);\n"
    s += "\\node[legN,anchor=north] at (2.9,0.65) {électron};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    s += "\\draw[vecV] (1.4,0.7) -- (1.4,0.2);\n\\node[legV,anchor=west] at (1.5,0.4) {$\\vec{F}$};\n"
    s += "\\draw[vecV] (2.9,0.9) -- (2.9,1.4);\n\\node[legV,anchor=west] at (3.0,1.2) {$\\vec{F}'$};\n"
    s += "\\node[legO,anchor=west] at (3.86,0.8) {$\\vec{E}$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.0,-0.3) {$\\vec{F} = e\\,\\vec{E}$ et $\\vec{F}' = -e\\,\\vec{E}$ : même valeur, sens opposés ;\\\\"
          "accélérations très différentes : $m_p \\approx 1\\,800\\,m_e$};\n")
    return s + "\\end{tikzpicture}"


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)


POINTS["b4"] = {"E": 2.0e4}


def b4(corrige=False):
    s = "\\begin{tikzpicture}\n" + plaques(signes=("$+$", "$-$"), xs_E=(0.5, 1.1, 2.9, 3.5))
    s += "\\filldraw[draw=otNavy,fill=otNavy!30,line width=0.6pt] (2.0,0.8) circle (0.1);\n"
    s += "\\node[legN,anchor=north] at (2.0,0.62) {électron};\n"
    s += "\\node[legO,anchor=west] at (3.58,0.8) {$\\vec{E}$};\n"
    s += "\\node[legO,anchor=north] at (2.0,-0.25) {$E = 2{,}0 \\times 10^{4}$ V/m};\n"
    if corrige:
        a = E_CH * POINTS["b4"]["E"] / M_E
        s += "\\draw[vecV] (2.0,0.9) -- (2.0,1.45);\n\\node[legV,anchor=west] at (2.1,1.2) {$\\vec{a}$};\n"
        s += f"\\node[legV,anchor=north,align=center] at (2.0,-0.75) {{$q = -e$ : $\\vec{{a}} = \\dfrac{{-e\\,\\vec{{E}}}}{{m}}$ est opposée à $\\vec{{E}}$ (vers la plaque $+$)\\\\$a = \\dfrac{{e\\,E}}{{m_e}} \\approx {sci(a)}$ m/s$^2$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b4_enonce"] = b4(False)
FIGURES["b4_corrige"] = b4(True)


# ====================================================================== b3 : trajectoire d'un électron (figures de choix)
POINTS["b3"] = {"L": 2.6, "d": 1.4, "ye": 0.55, "apres": 1.6}


def b3_panneau(cas, vert=False):
    P = POINTS["b3"]
    L, d, ye = P["L"], P["d"], P["ye"]
    y0 = d / 2
    st = "trajV" if vert else "traj"
    s = "\\begin{tikzpicture}\n" + plaques(L=L, d=d, signes=("$+$", "$-$"))
    s += f"\\draw[{st}] (-1.0,{f(y0)}) -- (0,{f(y0)});\n"
    s += f"\\draw[vecN] (-1.0,{f(y0 + 0.25)}) -- (-0.3,{f(y0 + 0.25)}) node[legN,anchor=south] {{$\\vec{{v}}_0$}};\n"
    sg = -1 if cas == "b" else 1
    xe = L + P["apres"]
    if cas == "c":
        pts = [(0, y0), (xe, y0)]
    elif cas == "d":
        pts = [(x, y0 + ye * (x / L) ** 2) for x in [xe * i / 40 for i in range(41)]]
    else:
        pts = [(x, y0 + sg * ye * (x / L) ** 2) for x in [L * i / 30 for i in range(31)]]
        pts.append((xe, y0 + sg * (ye + 2 * ye / L * P["apres"])))
    if cas in ("a", "b"):
        s += f"\\draw[{st}] plot[smooth] coordinates {{{courbe(pts[:-1])}}};\n"
        s += f"\\draw[{st},-{{Stealth[length=2.4mm]}}] ({f(pts[-2][0])},{f(pts[-2][1])}) -- ({f(pts[-1][0])},{f(pts[-1][1])});\n"
    else:
        s += f"\\draw[{st},-{{Stealth[length=2.4mm]}}] plot[smooth] coordinates {{{courbe(pts)}}};\n"
    if vert:
        xF = 0.9
        yF = y0 + ye * (xF / L) ** 2
        s += f"\\draw[vecV] ({f(xF)},{f(yF)}) -- ({f(xF)},{f(yF + 0.42)});\n\\node[legV,anchor=east] at ({f(xF - 0.05)},{f(yF + 0.3)}) {{$\\vec{{F}}$}};\n"
        s += (f"\\node[legV,anchor=north,align=center] at ({f(xe / 2)},-0.3) {{entre les plaques : force vers la plaque $+$, parabole ;\\\\"
              f"après les plaques : plus de force, ligne droite}};\n")
    else:
        s += f"\\path (-1.1,-0.3) rectangle ({f(xe + 0.2)},{f(y0 + ye + 2 * ye / L * P['apres'] + 0.45)});\n"
    return s + "\\end{tikzpicture}"


for _c3 in "abcd":
    FIGURES["b3_" + _c3] = b3_panneau(_c3)
FIGURES["b3_corrige"] = b3_panneau("a", vert=True)


# ====================================================================== b5 : déviation d'un électron
POINTS["b5"] = {"v0": 2.0e7, "L": 0.050, "E": 1.0e4}


def b5(corrige=False):
    P = POINTS["b5"]
    L, d = 4.0, 2.0
    y = E_CH * P["E"] * P["L"] ** 2 / (2 * M_E * P["v0"] ** 2)          # déviation en mètres
    yf = y / P["L"] * L                                                # même échelle que L
    s = "\\begin{tikzpicture}\n" + plaques(L=L, d=d, signes=("$+$", "$-$"), xs_E=(0.8, 1.6, 2.4, 3.2))
    s += "\\node[legO,anchor=west] at (3.28,0.45) {$\\vec{E}$};\n"
    s += f"\\draw[{'trajV' if corrige else 'traj'}] (-1.0,1.0) -- (0,1.0);\n"
    s += "\\node[pt] at (0,1.0) {}; \\node[leg,anchor=north east] at (-0.05,0.95) {$O$};\n"
    s += "\\draw[vecN] (-1.0,1.3) -- (-0.25,1.3) node[legN,anchor=south] {$\\vec{v}_0$};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (0,-0.4) -- ({f(L)},-0.4);\n\\node[legG,anchor=north] at ({f(L / 2)},-0.45) {{$L = 5{{,}}0$ cm}};\n"
    if corrige:
        pts = [(x, 1.0 + yf * (x / L) ** 2) for x in [L * i / 30 for i in range(31)]]
        s += f"\\draw[trajV] plot[smooth] coordinates {{{courbe(pts)}}};\n"
        s += f"\\draw[tirets] (0,1.0) -- ({f(L + 0.45)},1.0);\n\\draw[tirets] ({f(L)},{f(1.0 + yf)}) -- ({f(L + 0.45)},{f(1.0 + yf)});\n"
        s += f"\\draw[otGreenDark,line width=0.6pt,<->] ({f(L + 0.35)},1.0) -- ({f(L + 0.35)},{f(1.0 + yf)});\n"
        s += f"\\node[legV,anchor=west] at ({f(L + 0.45)},{f(1.0 + yf / 2)}) {{$y \\approx {nombre(y * 1e3, 1)}$ mm}};\n"
        s += (f"\\node[legV,anchor=north,align=center] at ({f(L / 2)},-0.95) {{$y = \\dfrac{{e\\,E}}{{2\\,m\\,v_0^2}}\\,L^2 = "
              f"\\dfrac{{1{{,}}6 \\times 10^{{-19}} \\times 1{{,}}0 \\times 10^{{4}} \\times 0{{,}}050^2}}{{2 \\times 9{{,}}11 \\times 10^{{-31}} \\times (2{{,}}0 \\times 10^{{7}})^2}}$}};\n")
    else:
        s += "\\node[legN,anchor=east] at (-1.05,1.0) {électron};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== c2 : pierre lancée d'un pont (énergie)
POINTS["c2"] = {"h": 12.0, "v0": 5.0, "alpha": 30.0}


def c2(corrige=False):
    P = POINTS["c2"]
    e = 0.2
    pts, vx, vz, tf = lancer(P["v0"], P["alpha"], P["h"])
    H = P["h"] * e
    xm = pts[-1][0] * e
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otNavy!8] (-2.6,-1.35) rectangle ({f(xm + 1.6)},0);\n\\draw[otNavy!45,line width=0.6pt] (-2.6,0) -- ({f(xm + 1.6)},0);\n"
    s += f"\\filldraw[draw=otInk!70,fill=otRule!60,line width=0.7pt] (-2.2,{f(H - 0.2)}) rectangle (0,{f(H)});\n"
    s += f"\\filldraw[draw=otInk!70,fill=otRule!60,line width=0.7pt] (-1.3,-1.35) rectangle (-0.95,{f(H - 0.2)});\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-2.45,0) -- (-2.45,{f(H)});\n\\node[legG,anchor=east] at (-2.5,{f(H / 2)}) {{$h = 12$ m}};\n"
    s += "\\node[legG,anchor=west] at (-0.8,-1.0) {rivière};\n"
    s += f"\\draw[{'trajV' if corrige else 'tirets'}] plot[smooth] coordinates {{{courbe([(x * e, z * e) for x, z in pts])}}};\n"
    s += f"\\filldraw[draw=otInk!85,fill=otInk!55,line width=0.5pt] (0,{f(H)}) circle (0.07);\n"
    s += f"\\draw[vecN] (0,{f(H)}) -- ++({P['alpha']}:1.0) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    if corrige:
        vzf = vz - G * tf
        v = sqrt(vx ** 2 + vzf ** 2)
        k = 0.065
        s += f"\\node[pt] at ({f(xm)},0) {{}};\n"
        s += f"\\draw[vecV] ({f(xm)},0) -- ++({f(vx * k)},{f(vzf * k)});\n"
        s += f"\\node[legV,anchor=west] at ({f(xm + vx * k + 0.1)},{f(vzf * k / 2)}) {{$v \\approx {nombre(v, 1)}$ m/s}};\n"
        s += (f"\\node[legV,anchor=north,align=center] at ({f((xm - 2.6) / 2 + 0.6)},-1.45) {{conservation de l’énergie mécanique :\\\\$\\tfrac{{1}}{{2}}\\,m\\,v^2 = \\tfrac{{1}}{{2}}\\,m\\,v_0^2 + m\\,g\\,h$, d’où $v = \\sqrt{{v_0^2 + 2\\,g\\,h}}$\\\\"
              f"la direction de $\\vec{{v}}_0$ ne compte pas}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)


# ====================================================================== c3 : accélérateur linéaire (ions He2+)
POINTS["c3"] = {"U": 4.0e4, "n": 6, "z": 2}                  # tension entre deux tubes, intervalles, charge en e


def c3_enonce():
    n = POINTS["c3"]["n"]
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[draw=otInk!70,fill=otInk!30,line width=0.6pt] (-1.1,-0.3) rectangle (-0.5,0.3);\n"
    s += "\\node[leg,anchor=north,align=center] at (-0.8,-0.38) {source\\\\d’ions He$^{2+}$};\n"
    x, gap = 0.0, 0.3
    milieux = []
    for i in range(1, n + 2):
        lg = 0.32 * sqrt(i)
        s += f"\\filldraw[draw=otInk!60,fill=otRule!55,line width=0.6pt] ({f(x)},-0.25) rectangle ({f(x + lg)},0.25);\n"
        x += lg
        if i <= n:
            milieux.append(x + gap / 2)
            x += gap
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 2pt off 1.5pt,-{{Stealth[length=2mm]}}] (-0.5,0) -- ({f(x + 0.6)},0);\n"
    for k, xm in enumerate(milieux, 1):
        s += f"\\node[legO,anchor=north] at ({f(xm)},-0.3) {{{k}}};\n"
    s += f"\\node[legO,anchor=north,align=center] at ({f(x / 2)},-0.75) {{intervalles numérotés de 1 à 6 :\\\\tension $U = 40$ kV entre deux tubes voisins}};\n"
    s += f"\\node[legG,anchor=south] at ({f(x / 2)},0.35) {{tubes métalliques, de plus en plus longs}};\n"
    return s + "\\end{tikzpicture}"


def c3_corrige():
    P = POINTS["c3"]
    dE = P["z"] * E_CH * P["U"]
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.7pt] (0,0) -- (4.3,0);\n\\draw[axeF] (0,0) -- (0,2.35) node[legG,anchor=south] {$E_{\\mathrm{c}}$};\n"
    for k in range(1, P["n"] + 1):
        x = 0.6 * k
        s += f"\\filldraw[draw=otGreenDark,fill=otGreenDark!20,line width=0.6pt] ({f(x - 0.18)},0) rectangle ({f(x + 0.18)},{f(0.3 * k)});\n"
        s += f"\\node[legG,anchor=north] at ({f(x)},-0.05) {{{k}}};\n"
    s += "\\node[legG,anchor=west] at (4.35,0) {$n$};\n"
    s += f"\\node[legV,anchor=south] at (3.6,{f(0.3 * P['n'] + 0.05)}) {{${sci(P['n'] * dE)}$ J}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at (2.1,-0.45) {{à chaque intervalle : $\\Delta E_{{\\mathrm{{c}}}} = |q|\\,U = 2\\,e\\,U = {sci(dE, 2)}$ J\\\\"
          f"après $6$ intervalles : $E_{{\\mathrm{{c}}}} = 6 \\times {sci(dE, 2)} \\approx {sci(P['n'] * dE)}$ J}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c3_enonce"] = c3_enonce()
FIGURES["c3_corrige"] = c3_corrige()


# ====================================================================== c4 : énergie cinétique au cours d'un lancer (Python)
POINTS["c4"] = {"m": 0.20, "vx": 4.0, "v0z": 6.0}


def ec_c4(t):
    P = POINTS["c4"]
    return P["m"] * (P["vx"] ** 2 + (P["v0z"] - G * t) ** 2) / 2


def c4_corrige():
    P = POINTS["c4"]
    ex, ey = 3.0, 0.35                                         # cm par s, cm par J
    tf = 2 * P["v0z"] / G
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] (0,0) -- ({f(1.35 * ex)},0) node[legG,anchor=west] {{$t$ (s)}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(6.6 * ey)}) node[legG,anchor=south] {{$E_{{\\mathrm{{c}}}}$ (J)}};\n"
    for t, lab in ((0.5, "0{,}5"), (1.0, "1")):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(t * ex)},0) -- ({f(t * ex)},-0.08) node[legG,anchor=north] {{${lab}$}};\n"
    for k in (2, 4, 6):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(k * ey)}) -- (-0.08,{f(k * ey)}) node[legG,anchor=east] {{${k}$}};\n"
    s += "\\node[legG,anchor=north east] at (-0.02,-0.02) {$0$};\n"
    pts = [(t * ex, ec_c4(t) * ey) for t in [tf * i / 60 for i in range(61)]]
    s += f"\\draw[traj] plot[smooth] coordinates {{{courbe(pts)}}};\n"
    ts = P["v0z"] / G
    em = ec_c4(ts)
    s += f"\\draw[otGreenDark,line width=1.0pt] ({f(ts * ex)},{f(em * ey)}) circle (0.12);\n"
    s += f"\\draw[tirets] (0,{f(em * ey)}) -- ({f(ts * ex - 0.14)},{f(em * ey)});\n"
    s += f"\\draw[otGreenDark,line width=0.4pt] ({f(ts * ex + 0.12)},{f(em * ey - 0.05)}) -- ({f(1.0 * ex - 0.25)},{f(em * ey)});\n"
    s += f"\\node[legV,anchor=west] at ({f(1.0 * ex - 0.22)},{f(em * ey)}) {{sommet : $\\tfrac{{1}}{{2}}\\,m\\,v_x^2 = {nombre(em, 1)}$ J}};\n"
    s += f"\\node[legN,anchor=west] at (0.15,{f(ec_c4(0) * ey + 0.18)}) {{lancer : $E_{{\\mathrm{{c}}}} = {nombre(ec_c4(0), 1)}$ J}};\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(0.7 * ex)},-0.55) {{au sommet ($t \\approx 0{{,}}62$ s), $v_z = 0$ mais $v_x = 4{{,}}0$ m/s :\\\\l’énergie cinétique ne s’annule pas}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c4_corrige"] = c4_corrige()


# ====================================================================== c5 : travail des frottements sur un ballon
POINTS["c5"] = {"m": 0.60, "v0": 9.0, "h": 2.0, "vB": 10.0, "alpha": 40.0}


def c5_enonce():
    P = POINTS["c5"]
    e = 0.4
    pts, vx, vz, tf = lancer(P["v0"], P["alpha"], P["h"])
    xm = pts[-1][0] * e
    H = P["h"] * e
    s = "\\begin{tikzpicture}\n" + sol(-1.2, xm + 1.3, prof=0.75)
    s += f"\\draw[tirets] plot[smooth] coordinates {{{courbe([(x * e, z * e) for x, z in pts])}}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-0.45,0) -- (-0.45,{f(H)});\n\\node[legG,anchor=east] at (-0.5,{f(H / 2)}) {{$h = 2{{,}}0$ m}};\n"
    s += f"\\draw[tirets] (-0.55,{f(H)}) -- (-0.05,{f(H)});\n"
    s += f"\\node[pt] at (0,{f(H)}) {{}}; \\node[leg,anchor=south east] at (-0.05,{f(H + 0.05)}) {{A}};\n"
    s += f"\\draw[vecN] (0,{f(H)}) -- ++({P['alpha']}:1.1) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    vzf = vz - G * tf
    k = 0.06
    s += f"\\node[pt] at ({f(xm)},0) {{}}; \\node[leg,anchor=south west] at ({f(xm + 0.05)},0.05) {{B}};\n"
    s += f"\\draw[vecN] ({f(xm)},0) -- ++({f(vx * k)},{f(vzf * k)}) node[legN,anchor=west] {{$\\vec{{v}}_{{\\mathrm{{B}}}}$}};\n"
    return s + "\\end{tikzpicture}"


def c5_corrige():
    P = POINTS["c5"]
    ecA = P["m"] * P["v0"] ** 2 / 2
    epA = P["m"] * G * P["h"]
    ecB = P["m"] * P["vB"] ** 2 / 2
    k = 0.06                                                   # cm par joule
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.7pt] (-0.4,0) -- (3.8,0);\n"
    s += f"\\filldraw[draw=otNavy,fill=otNavy!20,line width=0.6pt] (0,0) rectangle (0.8,{f(ecA * k)});\n"
    s += f"\\filldraw[draw=otOrange!80!black,fill=otOrange!25,line width=0.6pt] (0,{f(ecA * k)}) rectangle (0.8,{f((ecA + epA) * k)});\n"
    s += f"\\filldraw[draw=otNavy,fill=otNavy!20,line width=0.6pt] (2.6,0) rectangle (3.4,{f(ecB * k)});\n"
    s += f"\\node[legN,anchor=east] at (-0.1,{f(ecA * k / 2)}) {{$E_{{\\mathrm{{c}}}} = {nombre(ecA, 1)}$ J}};\n"
    s += f"\\node[legO,anchor=east] at (-0.1,{f((ecA + epA / 2) * k)}) {{$E_{{\\mathrm{{p}}}} = {nombre(epA, 1)}$ J}};\n"
    s += f"\\node[legN,anchor=west] at (3.5,{f(ecB * k / 2)}) {{$E_{{\\mathrm{{c}}}} = {nombre(ecB, 1)}$ J}};\n"
    s += "\\node[legG,anchor=north] at (0.4,-0.05) {en A};\n\\node[legG,anchor=north] at (3.0,-0.05) {en B (sol)};\n"
    s += f"\\draw[tirets] (0.8,{f((ecA + epA) * k)}) -- (1.7,{f((ecA + epA) * k)});\n\\draw[tirets] (1.7,{f(ecB * k)}) -- (2.6,{f(ecB * k)});\n"
    s += f"\\draw[vecV] (1.7,{f((ecA + epA) * k)}) -- (1.7,{f(ecB * k)});\n"
    s += f"\\node[legV,anchor=south] at (1.7,{f((ecA + epA) * k + 0.08)}) {{perte : ${nombre(ecB - ecA - epA, 1)}$ J}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at (1.7,-0.55) {{$W(\\vec{{f}}) = E_{{\\mathrm{{m,B}}}} - E_{{\\mathrm{{m,A}}}} = {nombre(ecB, 1)} - {nombre(ecA + epA, 1)} \\approx {nombre(ecB - ecA - epA, 1)}$ J\\\\"
          f"travail négatif : les frottements freinent le ballon}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c5_enonce"] = c5_enonce()
FIGURES["c5_corrige"] = c5_corrige()


# ====================================================================== épreuve : l'imprimante à jet d'encre
POINTS["ex"] = {"m": 1.0e-10, "q": -2.0e-13, "v0": 20.0, "L": 0.010, "d": 2.0e-3, "U": 1.0e3, "D": 0.015}


def ex_enonce():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[draw=otInk!80,fill=otInk!40,line width=0.6pt] (-0.8,-0.15) rectangle (-0.3,0.15);\n\\node[legG,anchor=north] at (-0.55,-0.2) {buse};\n"
    s += "\\draw[tirets] (-0.3,0) -- (7.6,0);\n"
    for x in (0.0, 0.3):
        s += f"\\filldraw[draw=otNavy,fill=otNavy!40,line width=0.4pt] ({x},0) circle (0.06);\n"
    s += "\\draw[vecN] (-0.05,-0.32) -- (0.6,-0.32);\n\\node[legN,anchor=north] at (0.28,-0.38) {$\\vec{v}_0$};\n"
    s += "\\filldraw[draw=otInk!70,fill=otInk!25,line width=0.5pt] (0.75,0.3) rectangle (1.2,0.42) (0.75,-0.42) rectangle (1.2,-0.3);\n"
    s += "\\node[legG,anchor=south east,align=right] at (1.3,0.48) {électrode\\\\de charge};\n"
    s += "\\fill[plaque] (1.6,0.6) rectangle (4.0,0.72);\n\\fill[plaque] (1.6,-0.72) rectangle (4.0,-0.6);\n"
    s += "\\node[leg,anchor=south] at (2.8,0.78) {plaque A};\n\\node[leg,anchor=north] at (2.8,-0.78) {plaque B};\n"
    s += "\\filldraw[draw=otInk!60,fill=otRule!70,line width=0.5pt] (7.6,-1.0) rectangle (7.72,1.0);\n\\node[legG,anchor=south] at (7.66,1.05) {papier};\n"
    s += "\\draw[otMuted,line width=0.5pt,<->] (4.3,-0.6) -- (4.3,0.6);\n\\node[legG,anchor=west] at (4.35,0.3) {$d$};\n"
    s += "\\draw[tirets] (1.6,-0.78) -- (1.6,-1.6) (4.0,-0.78) -- (4.0,-1.6) (7.6,-1.05) -- (7.6,-1.6);\n"
    s += "\\draw[otMuted,line width=0.5pt,<->] (1.6,-1.5) -- (4.0,-1.5);\n\\node[legG,anchor=north] at (2.8,-1.55) {$L$};\n"
    s += "\\draw[otMuted,line width=0.5pt,<->] (4.0,-1.5) -- (7.6,-1.5);\n\\node[legG,anchor=north] at (5.8,-1.55) {$D$};\n"
    s += "\\node[legG,anchor=south west] at (5.0,0.05) {axe de la buse};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    s = "\\begin{tikzpicture}\n" + plaques(L=3.2, d=1.4, signes=("A : $+$", "B : $-$"), xs_E=(0.5, 1.0, 2.3, 2.8))
    s += "\\draw[tirets] (-1.0,0.7) -- (1.5,0.7);\n"
    s += "\\filldraw[draw=otNavy,fill=otNavy!40,line width=0.5pt] (1.6,0.7) circle (0.08);\n"
    s += "\\draw[vecV] (1.6,0.78) -- (1.6,1.22);\n\\node[legV,anchor=west] at (1.68,1.05) {$\\vec{F}$};\n"
    s += "\\node[legO,anchor=west] at (2.88,0.7) {$\\vec{E}$};\n"
    s += "\\node[legV,anchor=north,align=center] at (1.6,-0.3) {$q < 0$ : $\\vec{F} = q\\,\\vec{E}$ est opposée à $\\vec{E}$ ;\\\\pour une force vers le haut, $\\vec{E}$ vers le bas : A positive};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x1_corrige"] = x1_corrige()


def deviations():
    P = POINTS["ex"]
    E = P["U"] / P["d"]
    a = abs(P["q"]) * E / P["m"]
    t1 = P["L"] / P["v0"]
    y1 = a * t1 ** 2 / 2
    vy = a * t1
    Y = y1 + P["D"] * vy / P["v0"]
    return E, a, t1, y1, vy, Y


def x5_corrige():
    E, a, t1, y1, vy, Y = deviations()
    L, ye = 4.0, 0.55                                          # déviation agrandie
    s = "\\begin{tikzpicture}\n" + plaques(L=L, d=2.0, signes=("A : $+$", "B : $-$"))
    s += "\\draw[tirets] (-0.9,1.0) -- (4.5,1.0);\n"
    s += "\\node[pt] at (0,1.0) {}; \\node[leg,anchor=north east] at (-0.05,0.95) {$O$};\n"
    pts = [(x, 1.0 + ye * (x / L) ** 2) for x in [L * i / 30 for i in range(31)]]
    s += f"\\draw[trajV] plot[smooth] coordinates {{{courbe(pts)}}};\n"
    s += f"\\draw[tirets] ({f(L)},{f(1.0 + ye)}) -- ({f(L + 0.45)},{f(1.0 + ye)});\n"
    s += f"\\draw[otGreenDark,line width=0.6pt,<->] ({f(L + 0.35)},1.0) -- ({f(L + 0.35)},{f(1.0 + ye)});\n"
    s += f"\\node[legV,anchor=west] at ({f(L + 0.45)},{f(1.0 + ye / 2)}) {{$y(L) \\approx {nombre(y1 * 1e3, 3)}$ mm}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.0,-0.3) {$t_1 = \\dfrac{L}{v_0} = 5{,}0 \\times 10^{-4}$ s ;"
          " $y(L) = 5{,}0 \\times 10^{2} \\times (5{,}0 \\times 10^{-4})^2$\\\\(déviation très agrandie sur le schéma)};\n")
    return s + "\\end{tikzpicture}"


FIGURES["x5_corrige"] = x5_corrige()


def x7_corrige():
    P = POINTS["ex"]
    E, a, t1, y1, vy, Y = deviations()
    L, D = 2.4, 3.6
    ye = 0.25                                                  # déviation agrandie (même agrandissement partout)
    Yf = ye * Y / y1
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[plaque] (0,0.8) rectangle ({L},0.92);\n\\fill[plaque] (0,-0.92) rectangle ({L},-0.8);\n"
    s += "\\draw[tirets] (-0.6,0) -- (6.0,0);\n"
    s += f"\\filldraw[draw=otInk!60,fill=otRule!70,line width=0.5pt] ({L + D},-1.0) rectangle ({L + D + 0.12},1.4);\n"
    s += f"\\node[legG,anchor=north] at ({f(L + D + 0.06)},-1.05) {{papier}};\n"
    pts = [(x, ye * (x / L) ** 2) for x in [L * i / 30 for i in range(31)]]
    s += f"\\draw[trajV] plot[smooth] coordinates {{{courbe(pts)}}};\n"
    s += f"\\draw[trajV] ({L},{f(ye)}) -- ({L + D},{f(Yf)});\n"
    s += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] ({L / 2},0) -- ({L},{f(ye)});\n"
    s += f"\\node[pt] at ({L / 2},0) {{}}; \\node[legV,anchor=north] at ({L / 2},-0.08) {{milieu des plaques}};\n"
    s += f"\\fill[otGreenDark] ({L + D},{f(Yf)}) circle (2.4pt);\n"
    s += f"\\draw[otGreenDark,line width=0.6pt,<->] ({L + D + 0.4},0) -- ({L + D + 0.4},{f(Yf)});\n"
    s += f"\\draw[tirets] ({L + D + 0.15},0) -- ({L + D + 0.5},0);\n"
    s += f"\\node[legV,anchor=west] at ({L + D + 0.48},{f(Yf / 2)}) {{$Y \\approx {nombre(Y * 1e3, 2)}$ mm}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at (3.2,-1.45) {{dans les plaques : parabole ; après : plus de force,\\\\ligne droite tangente à la sortie\\\\"
          f"$Y = y(L) + D\\,\\dfrac{{v_y}}{{v_0}} = 0{{,}}125 + 15 \\times \\dfrac{{0{{,}}50}}{{20}} = {nombre(Y * 1e3, 2)}$ mm\\\\(déviations agrandies)}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["x7_corrige"] = x7_corrige()

# Dans les corrigés, le vert « réponse » est écrit en clair (otGreenDark), comme le demande le contrôle des quiz
for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
