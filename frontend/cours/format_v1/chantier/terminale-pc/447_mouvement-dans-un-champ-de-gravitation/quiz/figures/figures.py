# -*- coding: utf-8 -*-
r"""Figures du quiz « Mouvement dans un champ de gravitation » (physique-chimie Terminale, notion 447).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legN, legO, vecN, vecO, vecV, orbite, pt). Vitesses en bleu marine,
forces et accélérations en orange ; dans les corrigés, ce que l'élève trouve est en vert.
Tout est CALCULÉ : longueurs des vecteurs à l'échelle (champs, vitesses), orbites à l'échelle quand c'est indiqué,
ellipses par l'équation de Kepler (secteurs balayés en des durées égales), vitesses par la loi des aires.
Valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig447_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
G = 6.67e-11
M_T = 5.97e24
R_T = 6.37e6
GM_T = G * M_T


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def pol(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def P(x, y):
    return f"({f(x)},{f(y)})"


def terre(R, nom="Terre", y_nom=None):
    s = f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.7pt] (0,0) circle ({f(R)});\n\\fill[otInk] (0,0) circle (1.3pt);\n"
    if nom:
        s += f"\\node[legN] at (0,{f(-0.45 * R if y_nom is None else y_nom)}) {{{nom}}};\n"
    return s


def cote(r0, r1, ang, txt, style="legG", d=0.22, couleur="otMuted"):
    """Cote le long d'un rayon (de r0 à r1, angle ang) ; texte décalé perpendiculairement, jamais sur le trait."""
    s = f"\\draw[{couleur},line width=0.5pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] {P(*pol(r0, ang))} -- {P(*pol(r1, ang))};\n"
    m = pol((r0 + r1) / 2, ang)
    return s + f"\\node[{style}] at {P(m[0] + d * cos(radians(ang + 90)), m[1] + d * sin(radians(ang + 90)))} {{{txt}}};\n"


def kepler(t, e):
    """Anomalie excentrique à la fraction de période t (périhélie à t = 0)."""
    M = 2 * pi * t
    E = M
    for _ in range(80):
        E = E - (E - e * sin(E) - M) / (1 - e * cos(E))
    return E


def point_ellipse(a, e, t):
    """Position (astre au foyer, à l'origine ; périhélie sur +x) et direction unitaire de la vitesse (sens direct)."""
    b = a * sqrt(1 - e * e)
    E = kepler(t, e)
    x, y = a * (cos(E) - e), b * sin(E)
    dx, dy = -a * sin(E), b * cos(E)
    n = sqrt(dx * dx + dy * dy)
    return x, y, dx / n, dy / n


def vitesse_relative(a, x, y):
    """v proportionnelle à sqrt(2/r - 1/a) (relation de l'énergie, utilisée seulement pour dessiner à l'échelle)."""
    return sqrt(2 / sqrt(x * x + y * y) - 1 / a)


def secteurs(a, e, demi, couleurs=("otNavy!22", "otGreen!30")):
    """Secteurs balayés pendant la même durée (2 × demi période) autour du périhélie et de l'aphélie."""
    s = ""
    for t0, coul in zip((0.0, 0.5), couleurs):
        pts = [point_ellipse(a, e, t0 - demi + 2 * demi * i / 24)[:2] for i in range(25)]
        s += f"\\fill[{coul}] (0,0) -- {' -- '.join(P(*p) for p in pts)} -- cycle;\n"
    return s


# ====================================================================== a1 : champ à l'altitude h = R_T
POINTS["a1"] = {"R": 1.2, "k": 0.1}                       # rayon terrestre dessiné (cm) ; cm par N/kg


def a1(corrige=False):
    R, k = POINTS["a1"]["R"], POINTS["a1"]["k"]
    g0 = GM_T / R_T ** 2
    s = "\\begin{tikzpicture}\n" + terre(R, y_nom=-0.55)
    s += f"\\node[pt] at (0,{f(R)}) {{}};\n\\node[pt] at (0,{f(2 * R)}) {{}};\n"
    s += cote(0, R - 0.03, 160, "$R_{\\mathrm{T}}$", d=-0.2)
    s += f"\\draw[otOrange!85!black,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (-0.45,{f(R)}) -- (-0.45,{f(2 * R)});\n"
    s += f"\\node[legO,anchor=east] at (-0.52,{f(1.5 * R)}) {{$h = R_{{\\mathrm{{T}}}}$}};\n"
    if not corrige:
        s += f"\\node[leg,anchor=west] at (0.12,{f(R + 0.2)}) {{A (au sol)}};\n"
        s += f"\\node[leg,anchor=west] at (0.12,{f(2 * R + 0.06)}) {{B}};\n"
        return s + "\\end{tikzpicture}"
    s += f"\\draw[vecV,-{{Stealth[length=1.6mm]}}] (0,{f(R)}) -- (0,{f(R - k * g0)});\n"
    s += f"\\draw[vecV,-{{Stealth[length=1.6mm]}}] (0,{f(2 * R)}) -- (0,{f(2 * R - k * g0 / 4)});\n"
    s += f"\\node[legV,anchor=west] at (0.12,{f(R + 0.2)}) {{A : $g_{{\\mathrm{{A}}}} = 9{{,}}81\\ \\mathrm{{N\\cdot kg^{{-1}}}}$}};\n"
    s += f"\\node[legV,anchor=west] at (0.12,{f(2 * R + 0.06)}) {{B : $g_{{\\mathrm{{B}}}} = \\dfrac{{g_{{\\mathrm{{A}}}}}}{{4}} \\approx 2{{,}}45\\ \\mathrm{{N\\cdot kg^{{-1}}}}$}};\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(-R - 0.15)}) {{distance au centre doublée ($r = 2R_{{\\mathrm{{T}}}}$) :\\\\champ divisé par $2^2 = 4$ (vecteurs à l’échelle)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


# ====================================================================== a2 : champ de gravitation à la surface de Mars
POINTS["a2"] = {"M": 6.42e23, "R": 3.39e6, "k": 0.22}       # cm par N/kg


def a2(corrige=False):
    Pm = POINTS["a2"]
    R = 1.2
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otOrange!22,draw=otOrange!70!black,line width=0.7pt] (0,0) circle ({f(R)});\n\\fill[otInk] (0,0) circle (1.3pt);\n"
    s += "\\node[legO,anchor=north] at (0,-0.15) {Mars};\n"
    s += cote(0, R - 0.03, 150, "$R$", style="leg", d=-0.22, couleur="otInk!70")
    s += f"\\node[pt] at (0,{f(R)}) {{}};\n\\node[leg,anchor=south] at (0,{f(R + 0.1)}) {{sol martien}};\n"
    s += f"\\node[legG,anchor=north,align=center] at (0,{f(-R - 0.12)}) {{$M = 6{{,}}42 \\times 10^{{23}}\\ \\mathrm{{kg}}$ ; $R = 3\\,390\\ \\mathrm{{km}}$}};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    g = G * Pm["M"] / Pm["R"] ** 2
    g0 = GM_T / R_T ** 2
    k = Pm["k"]
    s += f"\\draw[vecV] (0,{f(R)}) -- (0,{f(R - k * g)});\n"
    s += f"\\node[legV,anchor=west] at (0.12,{f(R - 0.42)}) {{$\\vec{{g}}$}};\n"
    x0 = 2.2
    s += f"\\draw[otMuted,line width=0.5pt] ({f(x0 - 0.3)},{f(R)}) -- ({f(x0 + 1.5)},{f(R)});\n"
    s += f"\\draw[vecV] ({f(x0)},{f(R)}) -- ({f(x0)},{f(R - k * g)});\n"
    s += f"\\draw[otMuted,line width=1.1pt,-{{Stealth[length=2.5mm]}}] ({f(x0 + 1.2)},{f(R)}) -- ({f(x0 + 1.2)},{f(R - k * g0)});\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(x0)},{f(R - k * g - 0.08)}) {{Mars\\\\$3{{,}}73$}};\n"
    s += f"\\node[legG,anchor=north,align=center] at ({f(x0 + 1.2)},{f(R - k * g0 - 0.08)}) {{Terre\\\\$9{{,}}81$}};\n"
    s += f"\\node[legG,anchor=south,align=center] at ({f(x0 + 0.6)},{f(R + 0.08)}) {{$g$ en $\\mathrm{{N\\cdot kg^{{-1}}}}$\\\\(à l’échelle)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)


# ====================================================================== a3 : vecteurs vitesse et accélération (choix en figures)
POINTS["a3"] = {"R": 0.7, "r": 1.6, "angle": 40.0, "Lv": 1.1, "La": 0.8}


def a3(cas, corrige=False):
    Pp = POINTS["a3"]
    th = Pp["angle"]
    S = pol(Pp["r"], th)
    s = "\\begin{tikzpicture}\n" + terre(Pp["R"], nom=None)
    s += f"\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle ({f(Pp['r'])});\n"
    tan_, cen, out = th + 90, th + 180, th
    dv, da = {"juste": (tan_, cen), "nul": (tan_, None), "inverse": (cen, tan_), "centrifuge": (tan_, out)}[cas]
    styv, stya = ("vecV", "vecV") if corrige else ("vecN", "vecO")
    lv, la = ("legV", "legV") if corrige else ("legN", "legO")
    Ev = (S[0] + Pp["Lv"] * cos(radians(dv)), S[1] + Pp["Lv"] * sin(radians(dv)))
    s += f"\\draw[{styv}] {P(*S)} -- {P(*Ev)};\n"
    if dv == tan_:
        s += f"\\node[{lv},anchor=south] at {P(Ev[0], Ev[1] + 0.05)} {{$\\vec{{v}}$}};\n"
    else:
        m = ((S[0] + Ev[0]) / 2 + 0.22 * cos(radians(dv - 90)), (S[1] + Ev[1]) / 2 + 0.22 * sin(radians(dv - 90)))
        s += f"\\node[{lv}] at {P(*m)} {{$\\vec{{v}}$}};\n"
    if da is None:
        s += f"\\node[{la},anchor=west] at {P(S[0] + 0.45, S[1] - 0.35)} {{$\\vec{{a}} = \\vec{{0}}$}};\n"
    else:
        Ea = (S[0] + Pp["La"] * cos(radians(da)), S[1] + Pp["La"] * sin(radians(da)))
        s += f"\\draw[{stya}] {P(*S)} -- {P(*Ea)};\n"
        if da == cen:
            m = ((S[0] + Ea[0]) / 2 + 0.25 * cos(radians(da + 90)), (S[1] + Ea[1]) / 2 + 0.25 * sin(radians(da + 90)))
            s += f"\\node[{la}] at {P(*m)} {{$\\vec{{a}}$}};\n"
        elif da == tan_:
            s += f"\\node[{la},anchor=south] at {P(Ea[0], Ea[1] + 0.05)} {{$\\vec{{a}}$}};\n"
        else:
            s += f"\\node[{la},anchor=south west] at {P(Ea[0] + 0.02, Ea[1] + 0.02)} {{$\\vec{{a}}$}};\n"
    s += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.5pt] {P(*S)} circle (0.09);\n"
    if corrige:
        s += "\\node[legV,anchor=north,align=center] at (0,-1.7) {$\\vec{v}$ tangente à l’orbite ;\\\\$\\vec{a}$ dirigée vers le centre de la Terre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a3_a"] = a3("juste")
FIGURES["a3_b"] = a3("nul")
FIGURES["a3_c"] = a3("inverse")
FIGURES["a3_d"] = a3("centrifuge")
FIGURES["a3_corrige"] = a3("juste", True)


# ====================================================================== a4 : le satellite Jason-3 (h = 1 336 km)
POINTS["a4"] = {"h": 1.336e6}


def a4(corrige=False):
    Rd, rd = 1.7, 2.3
    s = "\\begin{tikzpicture}\n" + terre(Rd, y_nom=-1.0)
    s += f"\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle ({f(rd)});\n"
    s += cote(0, Rd - 0.03, 200, "$R_{\\mathrm{T}}$", d=-0.22)
    S = pol(rd, 35)
    xy = f"{f(S[0])},{f(S[1])}"
    s += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.6pt] ($({xy})+(-0.17,-0.07)$) rectangle ($({xy})+(0.17,0.07)$);\n"
    s += f"\\node[leg,anchor=south west] at {P(S[0] + 0.12, S[1] + 0.08)} {{Jason-3}};\n"
    s += f"\\draw[otOrange!85!black,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {P(*pol(Rd + 0.02, -10))} -- {P(*pol(rd - 0.02, -10))};\n"
    s += f"\\node[legO,anchor=west] at {P(*pol(rd + 0.1, -10))} {{$h = 1\\,336\\ \\mathrm{{km}}$}};\n"
    s += "\\node[legG,anchor=north] at (0,-2.45) {échelle non respectée};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    s += f"\\draw[otGreenDark,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0,0) -- {P(*pol(rd - 0.12, 35))};\n"
    s += f"\\node[legV,anchor=south east] at {P(0.62, 0.68)} {{$r = R_{{\\mathrm{{T}}}} + h$}};\n"
    E = (S[0] + 1.0 * cos(radians(125)), S[1] + 1.0 * sin(radians(125)))
    s += f"\\draw[vecV] {P(*S)} -- {P(*E)};\n"
    s += f"\\node[legV,anchor=south west] at {P(E[0] - 0.1, E[1] + 0.05)} {{$v \\approx 7{{,}}19\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)


# ====================================================================== a5 : deux satellites, r_B = 4 r_A (à l'échelle)
POINTS["a5"] = {"rA": 1.0e7, "rB": 4.0e7, "k": 1 / 1.4e7, "kv": 0.15}   # cm par m ; cm par km/s


def a5(corrige=False):
    Pp = POINTS["a5"]
    k = Pp["k"]
    rT, rA, rB = R_T * k, Pp["rA"] * k, Pp["rB"] * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.6pt] (0,0) circle ({f(rT)});\n"
    s += f"\\draw[orbite] (0,0) circle ({f(rA)});\n\\draw[orbite] (0,0) circle ({f(rB)});\n"
    A, B = pol(rA, 30), pol(rB, 60)
    s += f"\\fill[otInk] {P(*A)} circle (1.8pt);\n\\fill[otInk] {P(*B)} circle (1.8pt);\n"
    s += f"\\node[leg,anchor=south west] at {P(A[0] + 0.04, A[1] + 0.02)} {{A}};\n"
    s += f"\\node[leg,anchor=south west] at {P(B[0] + 0.08, B[1] + 0.08)} {{B}};\n"
    s += f"\\node[legG,anchor=north,align=center] at (0,{f(-rB - 0.12)}) {{Terre au centre ; à l’échelle :\\\\$r_{{\\mathrm{{A}}}} = 10\\,000\\ \\mathrm{{km}}$ ; $r_{{\\mathrm{{B}}}} = 40\\,000\\ \\mathrm{{km}} = 4\\,r_{{\\mathrm{{A}}}}$}};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    for (X, th, r, nom) in ((A, 30, Pp["rA"], "A"), (B, 60, Pp["rB"], "B")):
        v = sqrt(GM_T / r) / 1e3
        E = (X[0] + Pp["kv"] * v * cos(radians(th + 90)), X[1] + Pp["kv"] * v * sin(radians(th + 90)))
        s += f"\\draw[vecV] {P(*X)} -- {P(*E)};\n"
        anc = "south east" if nom == "A" else "south"
        s += f"\\node[legV,anchor={anc}] at {P(E[0], E[1] + 0.03)} {{$\\vec{{v}}_{{\\mathrm{{{nom}}}}}$}};\n"
    s += f"\\node[legV,anchor=west,align=left] at ({f(rB + 0.25)},0.55) {{$v_{{\\mathrm{{A}}}} \\approx 6{{,}}3\\ \\mathrm{{km\\cdot s^{{-1}}}}$\\\\$v_{{\\mathrm{{B}}}} \\approx 3{{,}}2\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
    s += f"\\node[legV,anchor=west,align=left] at ({f(rB + 0.25)},-0.65) {{$T_{{\\mathrm{{A}}}} \\approx 2{{,}}8\\ \\mathrm{{h}}$\\\\$T_{{\\mathrm{{B}}}} \\approx 22\\ \\mathrm{{h}} = 8\\,T_{{\\mathrm{{A}}}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== b1 : le Soleil au centre de l'ellipse ?
POINTS["b1"] = {"a": 2.4, "e": 0.6}


def b1(corrige=False):
    a, e = POINTS["b1"]["a"], POINTS["b1"]["e"]
    b, c = a * sqrt(1 - e * e), a * e
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[orbite] (0,0) ellipse ({f(a)} and {f(b)});\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(-a)},0) -- ({f(a)},0);\n"
    s += "\\fill[otInk] (0,0) circle (1.6pt);\n"
    s += f"\\fill[otInk] ({f(c)},0) circle (1.6pt);\n\\fill[otInk] ({f(-c)},0) circle (1.6pt);\n"
    s += "\\node[leg,anchor=north] at (0,-0.1) {O};\n"
    s += f"\\node[{'legV' if corrige else 'leg'},anchor=north] at ({f(c)},-0.24) {{{'F : Soleil' if corrige else 'F'}}};\n\\node[leg,anchor=north] at ({f(-c)},-0.1) {{F$'$}};\n"
    M = (a * cos(radians(115)), b * sin(radians(115)))
    s += f"\\filldraw[fill=otNavy!35,draw=otNavy,line width=0.5pt] {P(*M)} circle (0.1);\n"
    s += f"\\node[legN,anchor=south] at {P(M[0], M[1] + 0.12)} {{planète}};\n"
    if not corrige:
        s += f"\\node[legG,anchor=north,align=center] at (0,{f(-b - 0.12)}) {{O : centre de l’ellipse ; F et F$'$ : ses foyers}};\n"
        return s + "\\end{tikzpicture}"
    s += f"\\draw[otGreenDark,line width=0.7pt] {P(*M)} -- ({f(c)},0);\n"
    s += f"\\shade[ball color=otOrange!70] ({f(c)},0) circle (0.17);\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(-b - 0.12)}) {{le Soleil occupe un FOYER ; le centre O est vide\\\\(dans un cercle, foyers et centre sont confondus)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


# ====================================================================== b3 : où la vitesse est-elle la plus faible ? (loi des aires)
POINTS["b3"] = {"a": 2.4, "e": 0.6, "t": (0.0, 0.18, 0.5, 0.8), "kv": 1.0}


def b3(corrige=False):
    Pp = POINTS["b3"]
    a, e = Pp["a"], Pp["e"]
    b, c = a * sqrt(1 - e * e), a * e
    s = "\\begin{tikzpicture}\n"
    if corrige:
        s += secteurs(a, e, 0.04)
    s += f"\\draw[orbite] ({f(-c)},0) ellipse ({f(a)} and {f(b)});\n"
    s += "\\shade[ball color=otOrange!70] (0,0) circle (0.16);\n\\node[legO,anchor=north] at (0,-0.2) {S};\n"
    ancres = ("west", "south west", "east", "north")
    decal = ((0.1, 0), (0.06, 0.06), (-0.1, 0), (0, -0.1))
    for i, t in enumerate(Pp["t"]):
        x, y, ux, uy = point_ellipse(a, e, t)
        s += f"\\node[pt] at {P(x, y)} {{}};\n"
        dx, dy = decal[i]
        if corrige:
            v = Pp["kv"] * vitesse_relative(a, x, y)
            s += f"\\draw[vecV,-{{Stealth[length=1.8mm]}}] {P(x, y)} -- {P(x + v * ux, y + v * uy)};\n"
            if i == 0:
                dx, dy = 0.1, -0.25
        s += f"\\node[leg,anchor={ancres[i]}] at {P(x + dx, y + dy)} {{$M_{i + 1}$}};\n"
    if corrige:
        s += f"\\node[legV,anchor=north,align=center] at ({f(-c)},{f(-b - 0.55)}) {{secteurs de même aire, balayés en des durées égales :\\\\vitesse minimale en $M_3$, le point le plus éloigné de S}};\n"
    else:
        s += f"\\node[legG,anchor=north,align=center] at ({f(-c)},{f(-b - 0.55)}) {{S : Soleil ; orbite d’une comète,\\\\parcourue dans le sens direct}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


# ====================================================================== b4, b5 : la comète 67P/Tchourioumov-Guérassimenko (à l'échelle)
POINTS["b4"] = {"dP": 1.24, "dA": 5.68, "k": 0.65, "vP": 34.3, "kv": 0.05}   # UA ; cm par UA ; km/s ; cm par km/s


def orbite_67p(corr=""):
    Pp = POINTS["b4"]
    k = Pp["k"]
    a = (Pp["dP"] + Pp["dA"]) / 2
    c = a - Pp["dP"]
    b = sqrt(a * a - c * c)
    e = c / a
    xP, xA = Pp["dP"] * k, -Pp["dA"] * k
    s = "\\begin{tikzpicture}\n"
    if corr == "b5":
        s += secteurs(a * k, e, 0.025)
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) circle ({f(1.0 * k)});\n"
    s += f"\\node[legG,anchor=south] at (0,{f(1.0 * k + 0.02)}) {{Terre}};\n"
    if corr != "b5":
        s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (156:{f(5.20 * k)}) arc[start angle=156,end angle=204,radius={f(5.20 * k)}];\n"
        s += f"\\node[legG,anchor=west,align=left] at ({f(-5.20 * k + 0.12)},0.0) {{orbite de\\\\Jupiter}};\n"
    s += f"\\draw[otNavy,line width=1.0pt] ({f(-c * k)},0) ellipse ({f(a * k)} and {f(b * k)});\n"
    s += "\\shade[ball color=otOrange!70] (0,0) circle (0.11);\n"
    s += f"\\fill[otInk] ({f(xP)},0) circle (1.8pt);\n\\fill[otInk] ({f(xA)},0) circle (1.8pt);\n"
    s += f"\\node[leg,anchor=west] at ({f(xP + 0.08)},-0.15) {{P}};\n"
    s += f"\\node[leg,anchor=east] at ({f(xA - 0.08)},0.15) {{A}};\n"
    y0 = -b * k - 0.35
    for x in (xA, xP):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},-0.1) -- ({f(x)},{f(y0)});\n"
    s += f"\\draw[otMuted,line width=0.5pt] (0,-0.14) -- (0,{f(y0)});\n"
    s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(xA)},{f(y0)}) -- (0,{f(y0)});\n"
    s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0,{f(y0)}) -- ({f(xP)},{f(y0)});\n"
    s += f"\\node[leg,anchor=north] at ({f(xA / 2)},{f(y0 - 0.05)}) {{$5{{,}}68$ UA}};\n"
    s += f"\\node[leg,anchor=north] at ({f(xP / 2)},{f(y0 - 0.05)}) {{$1{{,}}24$ UA}};\n"
    if corr == "":
        s += f"\\node[legG,anchor=north,align=center] at ({f(-c * k)},{f(y0 - 0.5)}) {{à l’échelle ; P : périhélie, A : aphélie\\\\en pointillés, à la même échelle : orbite\\\\de la Terre (1 UA) et portion de celle\\\\de Jupiter (5,2 UA)}};\n"
    if corr == "b4":
        yh = b * k + 0.35
        s += f"\\draw[otMuted,line width=0.5pt] ({f(xA)},0.32) -- ({f(xA)},{f(yh)});\n\\draw[otMuted,line width=0.5pt] ({f(xP)},0.1) -- ({f(xP)},{f(yh)});\n"
        s += f"\\draw[otGreenDark,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(xA)},{f(yh)}) -- ({f(xP)},{f(yh)});\n"
        s += f"\\node[legV,anchor=south,align=center] at ({f((xA + xP) / 2)},{f(yh + 0.05)}) {{$2a = 1{{,}}24 + 5{{,}}68 = 6{{,}}92$ UA\\\\donc $a = 3{{,}}46$ UA}};\n"
        s += f"\\node[legV,anchor=north,align=center] at ({f(-c * k)},{f(y0 - 0.5)}) {{$T = a^{{1{{,}}5}} = 3{{,}}46^{{1{{,}}5}} \\approx 6{{,}}44$ ans}};\n"
    if corr == "b5":
        vA = Pp["vP"] * Pp["dP"] / Pp["dA"]
        s += f"\\draw[vecV] ({f(xP)},0) -- ({f(xP)},{f(Pp['kv'] * Pp['vP'])});\n"
        s += f"\\node[legV,anchor=south] at ({f(xP)},{f(Pp['kv'] * Pp['vP'] + 0.05)}) {{$v_{{\\mathrm{{P}}}} = 34{{,}}3\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
        s += f"\\draw[vecV,-{{Stealth[length=1.6mm]}}] ({f(xA)},0) -- ({f(xA)},{f(-Pp['kv'] * vA)});\n"
        s += f"\\node[legV,anchor=north west] at ({f(xA + 0.12)},-0.15) {{$v_{{\\mathrm{{A}}}} \\approx 7{{,}}5\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
        s += f"\\node[legV,anchor=north,align=center] at ({f(-c * k)},{f(y0 - 0.5)}) {{secteurs balayés en des durées égales : même aire ;\\\\$v_{{\\mathrm{{P}}}} \\times 1{{,}}24 = v_{{\\mathrm{{A}}}} \\times 5{{,}}68$ (vecteurs à l’échelle)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["b4_enonce"] = orbite_67p()
FIGURES["b4_corrige"] = orbite_67p("b4")
FIGURES["b5_corrige"] = orbite_67p("b5")


# ====================================================================== c1 : géostationnaire, immobile dans quel référentiel ? (vue du pôle Nord)
POINTS["c1"] = {"r": 2.1, "R": 2.1 * 6371 / 42164, "angle": 20.0, "dt": 90.0}


def c1(corrige=False):
    Pp = POINTS["c1"]
    r, R, th = Pp["r"], Pp["R"], Pp["angle"]
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle ({f(r)});\n"
    s += f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.6pt] (0,0) circle ({f(R)});\n"
    s += f"\\draw[otNavy,line width=0.7pt,-{{Stealth[length=1.6mm]}}] {P(*pol(R + 0.2, 120))} arc[start angle=120,end angle=190,radius={f(R + 0.2)}];\n"
    s += f"\\node[legN,anchor=north] at (0,{f(-R - 0.05)}) {{Terre}};\n"

    def paire(ang, coul, st, nomS, anc, dec):
        S, Gp = pol(r, ang), pol(R, ang)
        o = f"\\draw[{coul},line width=0.5pt,dash pattern=on 2pt off 1.5pt] {P(*Gp)} -- {P(*S)};\n"
        o += f"\\fill[{coul}] {P(*Gp)} circle (1.6pt);\n"
        o += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.5pt] {P(*S)} circle (0.09);\n"
        return o + f"\\node[{st},anchor={anc}] at {P(S[0] + dec[0], S[1] + dec[1])} {{{nomS}}};\n"
    s += paire(th, "otInk", "leg", "S", "west", (0.14, 0))
    Gp = pol(R, th)
    s += f"\\node[leg,anchor=north west] at {P(Gp[0] + 0.04, Gp[1] - 0.08)} {{G}};\n"
    s += f"\\node[legG,anchor=north,align=center] at (0,{f(-r - 0.12)}) {{vue depuis le pôle Nord, à l’échelle ;\\\\S : satellite ; G : point de l’équateur sous S}};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    s += paire(th + Pp["dt"], "otGreenDark", "legV", "6 h plus tard", "south east", (-0.1, 0.1))
    s += f"\\draw[otGreenDark,line width=0.8pt,-{{Stealth[length=2mm]}}] {P(*pol(r + 0.25, th + 8))} arc[start angle={th + 8},end angle={th + Pp['dt'] - 8},radius={f(r + 0.25)}];\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(-r - 0.95)}) {{référentiel géocentrique : S tourne à $3{{,}}07\\ \\mathrm{{km\\cdot s^{{-1}}}}$ ;\\\\il reste au-dessus de G : immobile par rapport au SOL}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c1_enonce"] = c1(False)
FIGURES["c1_corrige"] = c1(True)


# ====================================================================== c2 : pourquoi l'équateur ? (corrigé)
POINTS["c2"] = {"R": 0.75, "r": 2.2, "elev": 13.0, "lat": 48.9}


def c2_corrige():
    """Perspective cavalière cohérente : vue d'un peu au-dessus du plan de l'équateur (élévation e).
    Un cercle horizontal de rayon ρ devient une ellipse (ρ, ρ sin e) ; une hauteur z devient z cos e.
    Moitié arrière d'un cercle (haut de l'ellipse) : cachée derrière la Terre ou en pointillés sur la sphère ;
    moitié avant (bas de l'ellipse) : dessinée APRÈS la Terre, donc devant elle."""
    Pp = POINTS["c2"]
    R, r, e, lat = Pp["R"], Pp["r"], radians(Pp["elev"]), radians(Pp["lat"])
    k = sin(e)
    s = "\\begin{tikzpicture}\n"
    # orbite équatoriale : moitié arrière d'abord (la Terre la cache au milieu)
    s += f"\\draw[otGreenDark,line width=1.0pt] ({f(r)},0) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(r * k)}];\n"
    s += f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.7pt] (0,0) circle ({R});\n"
    # équateur de la Terre : moitié arrière cachée (pointillés), moitié avant en trait plein
    s += f"\\draw[otNavy!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(R)},0) arc[start angle=0,end angle=180,x radius={f(R)},y radius={f(R * k)}];\n"
    s += f"\\draw[otNavy!70,line width=0.6pt] ({f(R)},0) arc[start angle=0,end angle=-180,x radius={f(R)},y radius={f(R * k)}];\n"
    s += "\\fill[otInk] (0,0) circle (1.3pt);\n"
    s += "\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,-1.1) -- (0,2.2);\n"
    s += "\\node[legG,anchor=south] at (0,2.22) {axe des pôles};\n"
    # orbite équatoriale : moitié avant, devant la Terre
    s += f"\\draw[otGreenDark,line width=1.0pt] ({f(r)},0) arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(r * k)}];\n"
    # Paris, sur le méridien vu de profil (bord droit de la sphère) : (R cos φ, R sin φ cos e)
    Pa = (R * cos(lat), R * sin(lat) * cos(e))
    s += f"\\fill[otOrange!85!black] {P(*Pa)} circle (1.6pt);\n\\node[legO,anchor=west] at {P(Pa[0] + 0.12, Pa[1] + 0.16)} {{Paris}};\n"
    # orbite « au-dessus de Paris » : cercle de latitude φ, à la même distance r du centre de la Terre
    rho, yc = r * cos(lat), r * sin(lat) * cos(e)
    s += f"\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] (0,{f(yc)}) ellipse ({f(rho)} and {f(rho * k)});\n"
    s += f"\\fill[otInk] (0,{f(yc)}) circle (1.3pt);\n"
    Sx, Sy = rho * cos(radians(200)), yc + rho * k * sin(radians(200))
    s += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.5pt] {P(Sx, Sy)} circle (0.08);\n"
    L = 0.8
    n = sqrt(Sx * Sx + Sy * Sy)
    E = (Sx - L * Sx / n, Sy - L * Sy / n)
    s += f"\\draw[vecO] {P(Sx, Sy)} -- {P(*E)};\n"
    s += f"\\node[legO,anchor=north east] at {P(Sx - 0.06, Sy - 0.1)} {{$\\vec{{F}}$}};\n"
    S2 = (r * cos(radians(-60)), r * k * sin(radians(-60)))
    s += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.5pt] {P(*S2)} circle (0.08);\n"
    s += "\\node[legO,anchor=north,align=center] at (0,-1.2) {en pointillés : orbite « au-dessus de Paris »,\\\\IMPOSSIBLE : $\\vec{F}$ vise le centre de la Terre,\\\\pas le centre de ce cercle};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-2.45) {en vert : orbite équatoriale,\\\\centrée sur la Terre};\n"
    s += "\\end{tikzpicture}"
    return s


FIGURES["c2_corrige"] = c2_corrige()


# ====================================================================== c3 : peser Saturne grâce à Titan
POINTS["c3"] = {"r": 1.22e9, "T_j": 15.9}


def c3(corrige=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.3);\n"
    # anneaux vus en perspective : la moitié arrière (haut de l'ellipse) passe DERRIÈRE la planète,
    # la moitié avant (bas de l'ellipse) passe DEVANT elle
    s += "\\draw[otOrange!70!black,line width=0.7pt] (1.0,0) arc[start angle=0,end angle=180,x radius=1.0,y radius=0.22];\n"
    s += "\\shade[ball color=otOrange!35] (0,0) circle (0.55);\n"
    s += "\\draw[otOrange!70!black,line width=0.7pt] (1.0,0) arc[start angle=0,end angle=-180,x radius=1.0,y radius=0.22];\n"
    s += "\\fill[otInk] (0,0) circle (1.2pt);\n"
    s += "\\node[legO,anchor=north] at (0,-0.6) {Saturne};\n"
    T = pol(2.3, 40)
    s += f"\\filldraw[fill=otOrange!60,draw=otInk!70,line width=0.5pt] {P(*T)} circle (0.13);\n"
    s += f"\\node[leg,anchor=west] at {P(T[0] + 0.2, T[1] + 0.1)} {{Titan}};\n"
    # r : du CENTRE de Saturne jusqu'à l'orbite
    s += cote(0.0, 2.28, -35, "$r$", d=0.2)
    s += "\\node[legG,anchor=north] at (0,-2.45) {échelle non respectée};\n"
    if not corrige:
        return s + "\\end{tikzpicture}"
    s += f"\\draw[vecV] {P(*T)} -- {P(*pol(1.35, 40))};\n"
    s += f"\\node[legV,anchor=north west] at {P(*pol(1.7, 30))} {{$\\vec{{F}}$}};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-2.85) {$M = \\dfrac{4\\pi^2 r^3}{G\\,T^2} \\approx 5{,}7 \\times 10^{26}\\ \\mathrm{kg}$\\\\(environ $95$ fois la masse de la Terre)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)


# ====================================================================== c4 : rayon de l'orbite en fonction de la période (corrigé)
POINTS["c4"] = {"T_geo": 86164.0, "T": 6.0}


def r_orbite(T_s):
    return (GM_T * T_s ** 2 / (4 * pi ** 2)) ** (1 / 3)


def c4_corrige():
    ex, ey = 0.24, 0.09                                       # cm par heure ; cm par 1 000 km
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- ({f(26 * ex + 0.3)},0) node[legG,anchor=west] {{$T$ (h)}};\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- (0,{f(48 * ey + 0.3)}) node[legG,anchor=south] {{$r$ ($10^3$ km)}};\n"
    for x in (6, 12, 18, 24):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x * ex)},0) -- ({f(x * ex)},-0.08);\n\\node[legG,anchor=north] at ({f(x * ex)},-0.1) {{{x}}};\n"
    for y in (10, 20, 30, 40):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(y * ey)}) -- (-0.08,{f(y * ey)});\n\\node[legG,anchor=east] at (-0.1,{f(y * ey)}) {{{y}}};\n"
    pts = [(26 * i / 80 * ex, r_orbite(26 * i / 80 * 3600) / 1e6 * ey) for i in range(1, 81)]
    s += f"\\draw[otGreenDark,line width=1.1pt] (0,0) -- plot[smooth] coordinates {{{' '.join(P(*p) for p in pts)}}};\n"
    Tg = POINTS["c4"]["T_geo"] / 3600
    rg = r_orbite(POINTS["c4"]["T_geo"]) / 1e6
    r6 = r_orbite(6 * 3600) / 1e6
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,0) -- ({f(Tg * ex)},{f(rg * ey)});\n"
    s += f"\\fill[otGreenDark] ({f(6 * ex)},{f(r6 * ey)}) circle (2.2pt);\n"
    s += f"\\fill[otOrange!85!black] ({f(Tg * ex)},{f(rg * ey)}) circle (2.2pt);\n"
    s += f"\\fill[otMuted] ({f(6 * ex)},{f(rg * 6 / Tg * ey)}) circle (1.8pt);\n"
    s += f"\\node[legV,anchor=south east] at ({f(6 * ex - 0.06)},{f(r6 * ey + 0.04)}) {{$r_6$}};\n"
    s += f"\\node[legO,anchor=south east] at ({f(Tg * ex - 0.08)},{f(rg * ey + 0.02)}) {{géostationnaire}};\n"
    s += f"\\node[legG,anchor=north west] at ({f(6 * ex + 0.1)},{f(rg * 6 / Tg * ey - 0.02)}) {{proportionnalité (FAUX)}};\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(13 * ex)},-0.65) {{$r^3$ proportionnel à $T^2$ : $r = \\left(\\dfrac{{G\\,M\\,T^2}}{{4\\pi^2}}\\right)^{{1/3}}$\\\\pour $T = 6$ h : $r_6 = 16\\,758$ km}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c4_corrige"] = c4_corrige()


# ====================================================================== c5 : avec T = 24 h, l'orbite serait trop haute (corrigé)
def c5_corrige():
    r = 2.0
    R = r * 6371 / 42164
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.6pt] (0,0) circle ({f(R)});\n"
    s += f"\\node[legN,anchor=north] at (0,{f(-R - 0.05)}) {{Terre}};\n"
    s += f"\\draw[otGreenDark,line width=1.0pt] (0,0) circle ({f(r)});\n"
    s += f"\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] (0,0) circle ({f(r + 0.25)});\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(-r - 0.35)}) {{en vert : orbite géostationnaire,\\\\$T = 23$ h $56$ min}};\n"
    s += f"\\node[legO,anchor=north,align=center] at (0,{f(-r - 1.25)}) {{en pointillés : $T = 24$ h,\\\\orbite $77$ km trop haute (écart agrandi)}};\n"
    S = pol(r + 0.25, 100)
    s += f"\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.5pt] {P(*S)} circle (0.08);\n"
    # vu du pôle Nord, l'est est le sens direct (anti-horaire) : la dérive vers l'OUEST se fait dans le sens HORAIRE
    s += f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=2mm]}}] {P(*pol(r + 0.5, 96))} arc[start angle=96,end angle=68,radius={f(r + 0.5)}];\n"
    s += f"\\node[legO,anchor=south,align=center] at (1.0,{f(r + 0.72)}) {{dérive vers l’ouest :\\\\près de $1^\\circ$ par jour}};\n"
    s += f"\\node[legG,anchor=north,align=center] at (0,{f(-r - 2.15)}) {{vue depuis le pôle Nord ;\\\\la Terre tourne dans le sens direct}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c5_corrige"] = c5_corrige()


# ====================================================================== épreuve : l'exoplanète 51 Pegasi b
POINTS["ex"] = {"r": 7.8e9, "T_j": 4.23, "m": 8.7e26, "r_merc": 5.79e10, "T_merc_j": 88.0}


def ex(cas=""):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.2);\n"
    s += "\\shade[ball color=otOrange!75] (0,0) circle (0.42);\n\\fill[otInk] (0,0) circle (1.2pt);\n"
    s += "\\node[legO,anchor=north] at (0,-0.5) {étoile 51 Pegasi};\n"
    B = pol(2.2, 35)
    s += f"\\filldraw[fill=otNavy!35,draw=otNavy,line width=0.5pt] {P(*B)} circle (0.13);\n"
    s += f"\\node[legN,anchor=west] at {P(B[0] + 0.22, B[1] - 0.12)} {{51 Pegasi b}};\n"
    s += cote(0.0, 2.18, 160, "$r$", d=-0.2)          # r : du centre de l'étoile jusqu'à l'orbite
    s += "\\node[legG,anchor=north] at (0,-2.35) {échelle non respectée ; sens de rotation : direct};\n"
    if cas in ("x1", "x3"):
        Ev = (B[0] + 1.0 * cos(radians(125)), B[1] + 1.0 * sin(radians(125)))
        s += f"\\draw[vecN] {P(*B)} -- {P(*Ev)};\n"
        txt = "$\\vec{v}$ (tangente)" if cas == "x1" else "$v \\approx 134\\ \\mathrm{km\\cdot s^{-1}}$"
        s += f"\\node[legN,anchor=south west] at {P(Ev[0] - 0.1, Ev[1] + 0.05)} {{{txt}}};\n"
        s += f"\\draw[vecV] {P(*B)} -- {P(*pol(1.2, 35))};\n"
        s += f"\\node[legV,anchor=north west] at {P(*pol(1.6, 26))} {{{'$\\vec{F}$' if cas == 'x1' else '$\\vec{a}$'}}};\n"
    if cas == "x1":
        s += "\\node[legV,anchor=north,align=center] at (0,-2.75) {référentiel lié au centre de l’étoile ; une seule force :\\\\la gravitation de l’étoile, dirigée vers son centre};\n"
    if cas == "x3":
        s += "\\node[legV,anchor=north,align=center] at (0,-2.75) {mouvement uniforme : $\\dfrac{\\mathrm{d}v}{\\mathrm{d}t} = 0$ ;\\\\$\\vec{a}$ centripète, $a = \\dfrac{v^2}{r} \\approx 2{,}3\\ \\mathrm{m\\cdot s^{-2}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex_enonce"] = ex()
FIGURES["x1_corrige"] = ex("x1")
FIGURES["x3_corrige"] = ex("x3")


def x6_corrige():
    Pp = POINTS["ex"]
    k = 2.0 / Pp["r_merc"]                                     # même échelle pour les deux systèmes
    kv = 0.012                                                 # cm par km/s
    rb, rm = Pp["r"] * k, Pp["r_merc"] * k
    vb = 2 * pi * Pp["r"] / (Pp["T_j"] * 86400) / 1e3
    vm = 2 * pi * Pp["r_merc"] / (Pp["T_merc_j"] * 86400) / 1e3
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[ball color=otOrange!75] (0,0) circle (0.1);\n"
    s += f"\\draw[orbite] (0,0) circle ({f(rb)});\n"
    s += f"\\fill[otNavy] (0,{f(rb)}) circle (1.6pt);\n"
    s += f"\\draw[vecV] (0,{f(rb)}) -- ({f(-kv * vb)},{f(rb)});\n"
    s += f"\\node[legV,anchor=south] at ({f(-kv * vb / 2)},{f(rb + 0.08)}) {{$134\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
    s += "\\node[legO,anchor=north,align=center] at (0,-0.45) {51 Pegasi\\\\et 51 Pegasi b};\n"
    x0 = 3.7
    s += f"\\shade[ball color=otOrange!75] ({f(x0)},0) circle (0.1);\n"
    s += f"\\draw[orbite] ({f(x0)},0) circle ({f(rm)});\n"
    s += f"\\fill[otInk] ({f(x0)},{f(rm)}) circle (1.6pt);\n"
    s += f"\\draw[vecN] ({f(x0)},{f(rm)}) -- ({f(x0 - kv * vm)},{f(rm)});\n"
    s += f"\\node[legN,anchor=south] at ({f(x0 - kv * vm / 2)},{f(rm + 0.08)}) {{Mercure : $47{{,}}8\\ \\mathrm{{km\\cdot s^{{-1}}}}$}};\n"
    s += f"\\node[legO,anchor=north] at ({f(x0)},-0.15) {{Soleil}};\n"
    s += f"\\node[legV,anchor=north,align=center] at ({f(x0 / 2)},{f(-rm - 0.15)}) {{même échelle : orbite $7{{,}}4$ fois plus petite,\\\\vitesse presque $3$ fois plus grande}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x6_corrige"] = x6_corrige()


def x8_corrige():
    r1 = 0.3
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[ball color=otOrange!75] (0,0) circle (0.1);\n"
    s += f"\\draw[orbite] (0,0) circle ({f(r1)});\n\\draw[otGreenDark,line width=1.0pt] (0,0) circle ({f(9 * r1)});\n"
    s += f"\\fill[otNavy] {P(*pol(r1, 60))} circle (1.5pt);\n\\fill[otGreenDark] {P(*pol(9 * r1, 40))} circle (2pt);\n"
    s += "\\node[legN,anchor=south,align=center] at (0,0.42) {orbite de 51 Pegasi b :\\\\$r$ et $T = 4{,}23$ j};\n"
    s += f"\\node[legV,anchor=south west] at {P(*pol(9 * r1 + 0.05, 40))} {{$r' = 9\\,r$}};\n"
    s += f"\\node[legV,anchor=north,align=center] at (0,{f(-9 * r1 - 0.15)}) {{$\\dfrac{{T'^2}}{{r'^3}} = \\dfrac{{T^2}}{{r^3}}$ (même étoile) :\\\\$T' = 9^{{1{{,}}5}}\\,T = 27\\,T \\approx 114$ jours}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["x8_corrige"] = x8_corrige()


for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
