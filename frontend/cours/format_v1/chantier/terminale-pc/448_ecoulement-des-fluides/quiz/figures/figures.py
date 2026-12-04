# -*- coding: utf-8 -*-
r"""Figures du quiz « Écoulement des fluides » (physique-chimie Terminale, notion 448).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, vecO, vecN, vecV, paroi, cote, eau) ;
ajouts : vecR / legR (poussée d'Archimède, rouge), surf (surface libre), pt (point).
Une couleur par force : poids en orange, poussée d'Archimède en rouge, tension du fil en vert quand c'est la réponse.
Vitesses en bleu marine ; dans les corrigés, ce que l'élève trouve est en vert.
Les longueurs utiles sont CALCULÉES (forces à l'échelle, vecteurs vitesse dans le rapport des sections,
tranches de volume S v Δt) ; valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import pi, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig448_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  vecR/.style={otRed!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  legR/.style={leg,text=otRed!85!black},
  surf/.style={otNavy!45,line width=0.5pt},
  pt/.style={circle,fill=otInk,inner sep=1.1pt},
  fleche/.style={otMuted,line width=0.7pt,-{Stealth[length=1.8mm]}},
}
"""
FIGURES = {}
POINTS = {}
G = 9.81


def f(x):
    return f"{x:.3f}"


def P(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


# ====================================================================== quiz 1 : poussée d'Archimède
def a1(cor):
    s = "\\fill[eau] (-2.4,-3.2) rectangle (2.4,0);\n"
    s += "\\draw[surf] (-2.4,0) -- (2.4,0);\n"
    s += "\\draw[paroi] (-2.4,0.4) -- (-2.4,-3.2) -- (2.4,-3.2) -- (2.4,0.4);\n"
    for x, y, n in ((-1.1, -0.6, "A"), (1.1, -2.5, "B")):
        s += f"\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.8pt] {P(x - 0.35, y - 0.35)} rectangle {P(x + 0.35, y + 0.35)};\n"
        s += f"\\node[leg,anchor=east] at {P(x - 0.45, y)} {{{n}}};\n"
    s += "\\node[legG,anchor=south west] at (-2.3,-3.15) {eau};\n"
    if cor:
        for x, y, n, dy in ((-1.1, -0.6, "A", 0.86), (1.1, -2.5, "B", 0.85)):
            s += f"\\draw[vecV] {P(x, y)} -- {P(x, y + 1.0)};\n"
            s += f"\\node[legV,anchor=west] at {P(x + 0.1, y + dy)} {{$\\vec{{\\Pi}}_{{\\mathrm{{{n}}}}}$}};\n"
        s += ("\\node[legV,anchor=north] at (0,-3.35) {même liquide, même volume immergé :\\\\"
              "$\\Pi_{\\mathrm{A}} = \\Pi_{\\mathrm{B}} = \\rho\\,V\\,g$};\n")
    return fig(s)


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


def a2(cor):
    s = "\\fill[eau] (-2.8,-3.0) rectangle (2.8,0);\n"
    s += "\\draw[surf] (-2.8,0) -- (2.8,0);\n"
    s += "\\draw[paroi] (-2.8,-3.0) -- (2.8,-3.0);\n"
    s += "\\filldraw[fill=otOrange!35,draw=otInk!70,line width=0.8pt] (0,-1.3) circle (0.55);\n"
    s += "\\draw[otInk!70,line width=0.9pt,dash pattern=on 1.6pt off 1pt] (0,-1.85) -- (0,-2.85);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!70] (-0.3,-3.0) rectangle (0.3,-2.85);\n"
    s += "\\node[leg,anchor=west,align=left] at (0.7,-1.3) {bouée\\\\$V = 0{,}30\\ \\mathrm{m^3}$};\n"
    s += "\\node[leg,anchor=east] at (-0.15,-2.35) {chaîne};\n"
    s += "\\node[legG,anchor=north west] at (-2.7,-0.12) {eau de mer};\n"
    if cor:
        s += "\\draw[vecV] (0,-1.3) -- (0,-0.3);\n"
        s += "\\node[legV,anchor=west] at (0.12,-0.45) {$\\Pi \\approx 3{,}02\\ \\mathrm{kN}$};\n"
        s += "\\node[legG,anchor=north] at (0,-3.15) {seule la poussée $\\vec{\\Pi}$ est représentée};\n"
    return fig(s)


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)

# pièce d'aluminium au dynamomètre : forces à l'échelle 1 cm pour 10 N
_m3, _rho_al = 1.62, 2700
_V3 = _m3 / _rho_al
POINTS["a3"] = {"m": _m3, "rho": _rho_al, "k": 0.1, "G": (0, -1.4), "haut": (0, -0.6),
                "P": _m3 * G, "Pi": 1000 * _V3 * G, "T": _m3 * G - 1000 * _V3 * G}


def a3(cor):
    p = POINTS["a3"]
    s = "\\draw[paroi,line width=1.3pt] (-0.7,3.45) -- (0.7,3.45);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,3.45) -- (0,3.2);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (-0.22,1.5) rectangle (0.22,3.2);\n"
    for i in range(7):
        y = 1.75 + 0.2 * i
        s += f"\\draw[otMuted,line width=0.5pt] (-0.12,{f(y)}) -- (0.12,{f(y)});\n"
    s += "\\draw[otInk!70,line width=0.6pt] (0,1.5) -- (0,-0.6);\n"
    s += "\\fill[eau] (-1.3,-3.25) rectangle (1.3,0);\n"
    s += "\\draw[surf] (-1.3,0) -- (1.3,0);\n"
    s += "\\draw[paroi] (-1.3,0.35) -- (-1.3,-3.25) -- (1.3,-3.25) -- (1.3,0.35);\n"
    s += "\\filldraw[fill=otInk!18,draw=otInk!70,line width=0.8pt] (-0.6,-2.2) rectangle (0.6,-0.6);\n"
    s += "\\node[leg,anchor=west] at (0.35,2.35) {dynamomètre};\n"
    s += "\\node[leg,anchor=west,align=left] at (1.45,-1.4) {aluminium\\\\$m = 1{,}62\\ \\mathrm{kg}$};\n"
    s += "\\node[legG,anchor=south west] at (-1.2,-3.2) {eau};\n"
    if cor:
        k = p["k"]
        gx, gy = p["G"]
        hx, hy = p["haut"]
        s += f"\\draw[vecO] {P(gx, gy)} -- {P(gx, gy - k * p['P'])};\n"
        s += f"\\draw[vecR] {P(gx, gy)} -- {P(gx, gy + k * p['Pi'])};\n"
        s += f"\\draw[vecV] {P(hx, hy)} -- {P(hx, hy + k * p['T'])};\n"
        s += f"\\node[pt] at {P(gx, gy)} {{}};\n"
        s += f"\\node[legG,anchor=east] at {P(gx - 0.08, gy)} {{G}};\n"
        s += f"\\node[legO,anchor=west] at {P(gx + 0.1, gy - k * p['P'] + 0.25)} {{$\\vec{{P}}$}};\n"
        s += f"\\node[legR,anchor=west] at {P(gx + 0.1, gy + k * p['Pi'] - 0.2)} {{$\\vec{{\\Pi}}$}};\n"
        s += f"\\node[legV,anchor=west] at {P(hx + 0.12, hy + k * p['T'] + 0.12)} {{$\\vec{{T}}$}};\n"
        s += ("\\node[leg,anchor=north,align=center] at (0.6,-3.4) {échelle : $1\\ \\mathrm{cm}$ pour $10\\ \\mathrm{N}$\\\\"
              "$P = 15{,}9\\ \\mathrm{N}$ ; $\\Pi = 5{,}9\\ \\mathrm{N}$};\n")
        s += "\\node[legV,anchor=north] at (0.6,-4.25) {$T = P - \\Pi = 10{,}0\\ \\mathrm{N}$};\n"
    return fig(s)


FIGURES["a3_enonce"] = a3(False)
FIGURES["a3_corrige"] = a3(True)

# l'œuf (1 030 kg/m³) dans cinq liquides : tableau trié par masse volumique
POINTS["a4"] = {"oeuf": 1030, "liquides": [("glycérine", 1260), ("eau très salée", 1100), ("eau de mer", 1025),
                                           ("eau douce", 1000), ("huile", 920)]}


def a4_corrige():
    p = POINTS["a4"]
    s = "\\node[legG,anchor=west] at (0,0) {liquide};\n"
    s += "\\node[legG,anchor=east] at (3.6,0) {$\\rho$ ($\\mathrm{kg\\cdot m^{-3}}$)};\n"
    s += "\\node[legG,anchor=west] at (3.9,0) {l'œuf};\n"
    s += "\\draw[otRule,line width=0.6pt] (0,-0.28) -- (5.0,-0.28);\n"
    lignes = [(n, r) for n, r in p["liquides"] if r > p["oeuf"]] + [("œuf", p["oeuf"])] + \
             [(n, r) for n, r in p["liquides"] if r < p["oeuf"]]
    y = -0.6
    for n, r in lignes:
        nombre = f"{r // 1000}\\,{r % 1000:03d}" if r >= 1000 else str(r)
        if n == "œuf":
            s += f"\\draw[otOrange,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0,{f(y + 0.25)}) -- (5.0,{f(y + 0.25)});\n"
            s += f"\\draw[otOrange,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0,{f(y - 0.25)}) -- (5.0,{f(y - 0.25)});\n"
            s += f"\\node[legO,anchor=west] at (0,{f(y)}) {{œuf}};\n"
            s += f"\\node[legO,anchor=east] at (3.6,{f(y)}) {{${nombre}$}};\n"
        else:
            sty, mot = ("legV", "flotte") if r > p["oeuf"] else ("leg", "coule")
            s += f"\\node[leg,anchor=west] at (0,{f(y)}) {{{n}}};\n"
            s += f"\\node[leg,anchor=east] at (3.6,{f(y)}) {{${nombre}$}};\n"
            s += f"\\node[{sty},anchor=west] at (3.9,{f(y)}) {{{mot}}};\n"
        y -= 0.5
    s += f"\\node[legV,anchor=north] at (2.5,{f(y + 0.05)}) {{plus dense que l'œuf : il y flotte}};\n"
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

# densimètre : 16 g ; tige de 0,40 cm² ; eau puis alcool (Δℓ = 10 cm, dessiné 0,8 cm : sans échelle)
POINTS["a5"] = {"m": 16, "s": 0.40, "rho_eau": 1.000, "rho_alc": 0.800, "dy": -0.8}


def densimetre(x0, dy):
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] {P(x0, -1.5 + dy)} ellipse (0.3 and 0.6);\n"
    s += f"\\fill[otInk!65] {P(x0, -1.92 + dy)} circle (0.13);\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] {P(x0 - 0.07, -0.93 + dy)} rectangle {P(x0 + 0.07, 1.3 + dy)};\n"
    for i in range(6):
        y = 0.25 + 0.17 * i + dy
        s += f"\\draw[otMuted,line width=0.4pt] {P(x0 - 0.07, y)} -- {P(x0, y)};\n"
    s += f"\\draw[otOrange,line width=1.1pt] {P(x0 - 0.12, dy)} -- {P(x0 + 0.12, dy)};\n"
    return s


def becher(x0, bas=-3.1):
    s = f"\\fill[eau] {P(x0 - 0.9, bas)} rectangle {P(x0 + 0.9, 0)};\n"
    s += f"\\draw[surf] {P(x0 - 0.9, 0)} -- {P(x0 + 0.9, 0)};\n"
    s += f"\\draw[paroi] {P(x0 - 0.9, 0.35)} -- {P(x0 - 0.9, bas)} -- {P(x0 + 0.9, bas)} -- {P(x0 + 0.9, 0.35)};\n"
    return s


def a5(cor):
    if not cor:
        s = becher(0) + densimetre(0, 0)
        s += "\\node[leg,anchor=east] at (-0.15,1.1) {densimètre};\n"
        s += "\\node[leg,anchor=west,align=left] at (0.25,1.0) {tige de section\\\\$s = 0{,}40\\ \\mathrm{cm^2}$};\n"
        s += "\\node[legO,anchor=west] at (1.05,0) {repère « 1,000 »};\n"
        s += "\\node[legG,anchor=south west] at (-0.85,-3.05) {eau};\n"
        return fig(s)
    dy = POINTS["a5"]["dy"]
    s = becher(-1.6) + densimetre(-1.6, 0) + becher(1.6) + densimetre(1.6, dy)
    s += f"\\draw[cote,draw=otGreenDark] {P(1.95, dy)} -- {P(1.95, 0)};\n"
    s += f"\\node[legV,anchor=west] at {P(2.0, dy / 2)} {{$\\Delta\\ell$}};\n"
    s += ("\\node[leg,anchor=north,align=center] at (-1.6,-3.2) {eau\\\\$V_{\\mathrm{imm}} = 16\\ \\mathrm{cm^3}$};\n"
          "\\node[leg,anchor=north,align=center] at (1.6,-3.2) {alcool\\\\$V_{\\mathrm{imm}} = 20\\ \\mathrm{cm^3}$};\n")
    s += ("\\node[legV,anchor=north,align=center] at (0,-4.15) {$4{,}0\\ \\mathrm{cm^3}$ immergés en plus, dans la tige :\\\\"
          "$\\Delta\\ell = 4{,}0 / 0{,}40 = 10\\ \\mathrm{cm}$ (sans échelle)};\n")
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== quiz 2 : débit
def conduite(x0, xa, xb, x1, h1, h2):
    """Tuyau horizontal : demi-hauteur h1 de x0 à xa, raccord jusqu'à xb, demi-hauteur h2 jusqu'à x1."""
    haut = [(x0, h1), (xa, h1), (xb, h2), (x1, h2)]
    bas = [(x, -y) for x, y in haut]
    s = "\\fill[eau] " + " -- ".join(P(x, y) for x, y in haut + bas[::-1]) + " -- cycle;\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in haut) + ";\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in bas) + ";\n"
    return s


# b1 : tranches de volume S1 v1 Δt et S2 v2 Δt (rapport des sections = (h1/h2)², tuyau circulaire)
POINTS["b1"] = {"h1": 0.8, "h2": 0.45, "L1": 0.45}
POINTS["b1"]["L2"] = POINTS["b1"]["L1"] * (POINTS["b1"]["h1"] / POINTS["b1"]["h2"]) ** 2


def b1(cor):
    p = POINTS["b1"]
    s = conduite(-3.0, -0.6, 0.2, 3.0, p["h1"], p["h2"])
    s += "\\draw[fleche] (-2.6,1.15) -- (-1.5,1.15);\n"
    s += "\\node[legG,anchor=west] at (-1.4,1.15) {sens de l'écoulement};\n"
    if not cor:
        s += "\\draw[otNavy,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (-2.0,-0.8) -- (-2.0,0.8);\n"
        s += "\\draw[otNavy,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (1.8,-0.45) -- (1.8,0.45);\n"
        s += "\\node[legN,anchor=north] at (-2.0,-0.9) {section $S_1$};\n"
        s += "\\node[legN,anchor=north] at (1.8,-0.55) {section $S_2$};\n"
        return fig(s)
    xa, xb = -2.5, 1.0
    s += f"\\fill[otGreen!40] {P(xa, -p['h1'])} rectangle {P(xa + p['L1'], p['h1'])};\n"
    s += f"\\fill[otGreen!40] {P(xb, -p['h2'])} rectangle {P(xb + p['L2'], p['h2'])};\n"
    s += f"\\draw[vecN] {P(xa, -0.15)} -- {P(xa + p['L1'], -0.15)};\n"
    s += f"\\draw[vecN] {P(xb, -0.15)} -- {P(xb + p['L2'], -0.15)};\n"
    s += f"\\node[legN,anchor=south] at {P(xa + p['L1'] / 2, -0.05)} {{$v_1\\,\\Delta t$}};\n"
    s += f"\\node[legN,anchor=south] at {P(xb + p['L2'] / 2, -0.05)} {{$v_2\\,\\Delta t$}};\n"
    s += "\\node[legV,anchor=north] at (-2.0,-0.9) {$S_1\\,v_1\\,\\Delta t$};\n"
    s += f"\\node[legV,anchor=north] at {P(xb + p['L2'] / 2, -0.55)} {{$S_2\\,v_2\\,\\Delta t$}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-1.45) {même volume pendant $\\Delta t$ :\\\\"
          "$D_{\\mathrm{v}} = S_1\\,v_1 = S_2\\,v_2$};\n")
    return fig(s)


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)

# b2 : canal rectangulaire, vue en perspective cavalière (1 cm pour 1 m)
POINTS["b2"] = {"l": 3.0, "h": 1.2, "v": 0.75, "d": (1.3, 0.75)}


def b2(cor):
    p = POINTS["b2"]
    l, h = p["l"], p["h"]
    dx, dy = p["d"]
    s = f"\\fill[otNavy!10] (0,{f(h)}) -- ({f(l)},{f(h)}) -- ({f(l + dx)},{f(h + dy)}) -- ({f(dx)},{f(h + dy)}) -- cycle;\n"
    s += f"\\fill[otNavy!18] ({f(l)},0) -- ({f(l + dx)},{f(dy)}) -- ({f(l + dx)},{f(h + dy)}) -- ({f(l)},{f(h)}) -- cycle;\n"
    s += f"\\fill[otNavy!28] (0,0) rectangle ({f(l)},{f(h)});\n"
    s += (f"\\draw[otNavy!70,line width=0.6pt] (0,0) rectangle ({f(l)},{f(h)}) ({f(l)},0) -- ({f(l + dx)},{f(dy)}) -- "
          f"({f(l + dx)},{f(h + dy)}) -- ({f(dx)},{f(h + dy)}) -- (0,{f(h)}) ({f(l)},{f(h)}) -- ({f(l + dx)},{f(h + dy)});\n")
    t = 0.72
    x0, y0 = 1.0, h + 0.1
    s += f"\\draw[vecN] {P(x0, y0)} -- {P(x0 + t * dx, y0 + t * dy)};\n"
    s += f"\\node[legN,anchor=south] at ({f(1.9)},{f(h + dy + 0.12)}) {{$\\vec{{v}}$ : $v = 0{{,}}75\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += f"\\draw[cote] (0,-0.25) -- ({f(l)},-0.25);\n"
    s += f"\\node[leg,anchor=north] at ({f(l / 2)},-0.32) {{$3{{,}}0\\ \\mathrm{{m}}$}};\n"
    s += f"\\draw[cote] (-0.25,0) -- (-0.25,{f(h)});\n"
    s += f"\\node[leg,anchor=east] at (-0.32,{f(h / 2)}) {{$1{{,}}2\\ \\mathrm{{m}}$}};\n"
    if cor:
        s += f"\\node[legV] at ({f(l / 2)},{f(h / 2)}) {{$S = 3{{,}}6\\ \\mathrm{{m^2}}$}};\n"
        s += ("\\node[legV,anchor=north,align=center] at (1.6,-0.85) {$D_{\\mathrm{v}} = S\\,v = 3{,}6 \\times 0{,}75$\\\\"
              "$D_{\\mathrm{v}} = 2{,}7\\ \\mathrm{m^3\\cdot s^{-1}}$};\n")
    else:
        s += f"\\node[leg] at ({f(l / 2)},{f(h / 2)}) {{section $S$}};\n"
    return fig(s)


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)

# b3 : diamètre doublé, section ×4, vitesse ÷4 (vecteurs à l'échelle)
POINTS["b3"] = {"h1": 0.4, "h2": 0.8, "v1": 1.6}


def b3_corrige():
    p = POINTS["b3"]
    s = conduite(-3.0, -0.4, 0.4, 3.0, p["h1"], p["h2"])
    s += f"\\draw[vecN] (-2.7,-0.12) -- {P(-2.7 + p['v1'], -0.12)};\n"
    s += f"\\node[legN,anchor=south] at {P(-2.7 + p['v1'] / 2, -0.06)} {{$\\vec{{v}}$}};\n"
    v2 = p["v1"] * (p["h1"] / p["h2"]) ** 2
    s += f"\\draw[vecV] (1.5,-0.12) -- {P(1.5 + v2, -0.12)};\n"
    s += f"\\node[legV,anchor=south] at {P(1.5 + v2 / 2, -0.06)} {{$\\vec{{v}}\\,'$}};\n"
    s += "\\node[leg,anchor=north] at (-1.7,-0.5) {diamètre $d$};\n"
    s += "\\node[leg,anchor=north] at (1.7,-0.9) {diamètre $2\\,d$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-1.4) {diamètre $\\times 2$, section $\\times 4$ :\\\\"
          "$v' = v / 4$};\n")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

# b4 : diamètre divisé par 2 entre A et B (section ÷ 4) ; quatre propositions de vecteurs
POINTS["b4"] = {"h1": 1.0, "h2": 0.5, "A": (-2.0, -0.12), "B": (0.6, -0.12),
                "choix": {"b4_a": (0.4, 1.6), "b4_b": (0.4, 0.8), "b4_c": (0.7, 0.7), "b4_d": (1.2, 0.3)}}


def b4(nom, cor=False):
    p = POINTS["b4"]
    vA, vB = p["choix"][nom]
    s = conduite(-2.5, -0.5, 0.3, 2.5, p["h1"], p["h2"])
    for (x, y), n, v in ((p["A"], "A", vA), (p["B"], "B", vB)):
        s += f"\\draw[vecN] {P(x, y)} -- {P(x + v, y)};\n"
        s += f"\\node[pt] at {P(x, y)} {{}};\n"
        s += f"\\node[leg,anchor=east] at {P(x - 0.08, y)} {{{n}}};\n"
        s += f"\\node[legN,anchor=south] at {P(x + max(v, 0.5) / 2, y + 0.06)} {{$\\vec{{v}}_{{\\mathrm{{{n}}}}}$}};\n"
    if cor:
        s += "\\node[legV,anchor=north,align=center] at (0,-1.15) {section divisée par $4$ :\\\\$v_{\\mathrm{B}} = 4\\,v_{\\mathrm{A}}$};\n"
    return fig(s)


for _n in POINTS["b4"]["choix"]:
    FIGURES[_n] = b4(_n)
FIGURES["b4_corrige"] = b4("b4_a", cor=True)

# b5 : canalisation de 10 cm qui alimente 4 tuyaux de 2,5 cm (dessin : 1 cm pour 10 cm de diamètre... à l'échelle des diamètres)
POINTS["b5"] = {"d1": 0.10, "v1": 1.2, "d2": 0.025, "n": 4, "h1": 0.5, "h2": 0.125, "yc": (-0.975, -0.325, 0.325, 0.975)}


def b5(cor):
    p = POINTS["b5"]
    h1, h2, ys = p["h1"], p["h2"], p["yc"]
    xg, xc, xd, xf = -2.8, -0.4, 0.0, 1.8
    hc = 1.3
    s = f"\\fill[eau] {P(xg, -h1)} rectangle {P(xc, h1)};\n"
    s += f"\\fill[eau] {P(xc, -hc)} rectangle {P(xd, hc)};\n"
    for y in ys:
        s += f"\\fill[eau] {P(xd, y - h2)} rectangle {P(xf, y + h2)};\n"
    s += f"\\draw[paroi] {P(xg, h1)} -- {P(xc, h1)} -- {P(xc, hc)} -- {P(xd, hc)} -- {P(xd, ys[3] + h2)} -- {P(xf, ys[3] + h2)};\n"
    s += f"\\draw[paroi] {P(xg, -h1)} -- {P(xc, -h1)} -- {P(xc, -hc)} -- {P(xd, -hc)} -- {P(xd, ys[0] - h2)} -- {P(xf, ys[0] - h2)};\n"
    for y1, y2 in zip(ys[:-1], ys[1:]):
        s += f"\\draw[paroi] {P(xf, y1 + h2)} -- {P(xd, y1 + h2)} -- {P(xd, y2 - h2)} -- {P(xf, y2 - h2)};\n"
    s += f"\\draw[vecN] {P(-2.6, -0.12)} -- {P(-1.9, -0.12)};\n"
    s += f"\\node[legN,anchor=south] at {P(-2.25, -0.06)} {{$\\vec{{v}}_1$}};\n"
    s += f"\\node[leg,anchor=south] at {P(-1.6, h1 + 0.08)} {{$d_1 = 10\\ \\mathrm{{cm}}$}};\n"
    s += f"\\node[leg,anchor=north] at {P(-1.6, -h1 - 0.08)} {{$v_1 = 1{{,}}2\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += f"\\node[leg,anchor=south] at {P(0.9, hc + 0.08)} {{4 tuyaux, $d_2 = 2{{,}}5\\ \\mathrm{{cm}}$}};\n"
    if cor:
        for y in ys:
            s += f"\\node[legV,anchor=west] at {P(xf + 0.08, y)} {{$4{{,}}8\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
        s += ("\\node[legV,anchor=north,align=center] at (0.3,-1.5) {$D_{\\mathrm{v}} = 9{,}4\\ \\mathrm{L\\cdot s^{-1}}$ partagé en $4$ :\\\\"
              "$2{,}36\\ \\mathrm{L\\cdot s^{-1}}$ par tuyau};\n")
    return fig(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== quiz 3 : relation de Bernoulli
def venturi(h2):
    haut = [(-3.0, 0.8), (-1.0, 0.8), (-0.3, h2), (0.7, h2), (1.4, 0.8), (3.0, 0.8)]
    bas = [(x, -y) for x, y in haut]
    s = "\\fill[eau] " + " -- ".join(P(x, y) for x, y in haut + bas[::-1]) + " -- cycle;\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in haut) + ";\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in bas) + ";\n"
    return s


def piezo(x, y0, niveau):
    s = f"\\fill[eau] {P(x - 0.12, y0)} rectangle {P(x + 0.12, niveau)};\n"
    s += f"\\fill[white] {P(x - 0.13, y0 - 0.02)} rectangle {P(x + 0.13, y0 + 0.02)};\n" if False else ""
    s += f"\\draw[paroi,line width=0.7pt] {P(x - 0.15, y0)} -- {P(x - 0.15, 3.1)} {P(x + 0.15, y0)} -- {P(x + 0.15, 3.1)};\n"
    s += f"\\draw[otNavy!50,line width=0.5pt] {P(x - 0.12, niveau)} -- {P(x + 0.12, niveau)};\n"
    return s


POINTS["c1"] = {"h2": 0.8 / sqrt(3), "n1": 2.4, "n2": 1.5}


def c1(cor):
    p = POINTS["c1"]
    h2 = p["h2"]
    s = venturi(h2)
    s += "\\node[pt] at (-2.0,0) {};\n\\node[leg,anchor=east] at (-2.1,0) {1};\n"
    s += "\\node[pt] at (0.2,0) {};\n\\node[leg,anchor=east] at (0.1,0) {2};\n"
    if not cor:
        s += "\\draw[fleche] (-2.6,1.15) -- (-1.5,1.15);\n"
        s += "\\node[legG,anchor=west] at (-1.4,1.15) {sens de l'écoulement};\n"
        return fig(s)
    s += piezo(-2.0, 0.8, p["n1"]) + piezo(0.2, h2, p["n2"])
    s += "\\node[leg,anchor=south] at (-2.0,3.15) {tube 1};\n\\node[leg,anchor=south] at (0.2,3.15) {tube 2};\n"
    s += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-1.85,{f(p['n1'])}) -- (0.85,{f(p['n1'])});\n"
    s += f"\\draw[cote,draw=otGreenDark] (0.7,{f(p['n2'])}) -- (0.7,{f(p['n1'])});\n"
    s += f"\\node[legV,anchor=west] at (0.78,{f((p['n1'] + p['n2']) / 2)}) {{$\\Delta h$}};\n"
    s += "\\draw[vecN] (-2.75,-0.4) -- (-2.25,-0.4);\n\\node[legN,anchor=west] at (-2.2,-0.4) {$\\vec{v}_1$};\n"
    s += "\\draw[vecN] (-0.25,-0.25) -- (0.65,-0.25);\n\\node[legN,anchor=west] at (0.7,-0.22) {$\\vec{v}_2$};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-0.95) {$v_2 > v_1$, donc $p_2 < p_1$ :\\\\l'eau monte moins haut dans le tube 2};\n"
    return fig(s)


FIGURES["c1_enonce"] = c1(False)
FIGURES["c1_corrige"] = c1(True)


def c2(cor):
    s = "\\fill[eau] (-2.2,-3.3) rectangle (2.2,0);\n"
    s += "\\draw[surf] (-2.2,0) -- (2.2,0);\n"
    s += "\\draw[paroi] (-2.2,-3.3) -- (2.2,-3.3);\n"
    s += "\\node[pt] at (-1.2,0) {};\n"
    s += "\\node[pt] at (0,-2.7) {};\n\\node[leg,anchor=east] at (-0.12,-2.7) {P (plongeuse)};\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.08,-2.7) -- (0.95,-2.7);\n"
    s += "\\draw[cote] (0.9,0) -- (0.9,-2.7);\n"
    s += "\\node[leg,anchor=west] at (1.0,-1.35) {$h = 18\\ \\mathrm{m}$};\n"
    s += "\\node[legG,anchor=north west] at (-2.1,-0.15) {eau de mer};\n"
    s += "\\node[legG,anchor=south west] at (0.4,0.08) {air : $p_{\\mathrm{atm}}$};\n"
    if cor:
        s += "\\node[legV,anchor=south] at (-1.2,0.08) {A : $p_{\\mathrm{A}} = p_{\\mathrm{atm}}$};\n"
        s += ("\\node[legV,anchor=north,align=center] at (0,-3.45) {$p_{\\mathrm{P}} = p_{\\mathrm{atm}} + \\rho\\,g\\,h$\\\\"
              "$p_{\\mathrm{P}} \\approx 2{,}82 \\times 10^{5}\\ \\mathrm{Pa}$};\n")
    else:
        s += "\\node[leg,anchor=south] at (-1.2,0.08) {A};\n"
    return fig(s)


FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)

# c3 : robinet 45 cm sous la surface (dessin : 1 cm pour 20 cm) ; jet parabolique à v = 3,0 m/s
POINTS["c3"] = {"h": 0.45, "echelle": 0.2, "zs": 0.8}
POINTS["c3"]["zB"] = POINTS["c3"]["zs"] - POINTS["c3"]["h"] / POINTS["c3"]["echelle"]


def c3(cor):
    p = POINTS["c3"]
    zs, zb = p["zs"], p["zB"]
    s = f"\\fill[eau] (-1.6,-1.9) rectangle (0.6,{f(zs)});\n"
    s += f"\\fill[eau] {P(0.6, zb - 0.1)} rectangle {P(1.0, zb + 0.1)};\n"
    s += f"\\draw[surf] (-1.6,{f(zs)}) -- (0.6,{f(zs)});\n"
    s += f"\\draw[paroi] (-1.6,1.3) -- (-1.6,-1.9) -- (0.6,-1.9) -- {P(0.6, zb - 0.1)} -- {P(1.0, zb - 0.1)};\n"
    s += f"\\draw[paroi] (0.6,1.3) -- {P(0.6, zb + 0.1)} -- {P(1.0, zb + 0.1)};\n"
    s += f"\\draw[cote] (-1.3,{f(zs)}) -- {P(-1.3, zb)};\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] {P(-1.35, zb)} -- {P(0.55, zb)};\n"
    s += f"\\node[pt] at (-0.3,{f(zs)}) {{}};\n"
    s += f"\\node[pt] at {P(1.0, zb)} {{}};\n"
    if not cor:
        s += f"\\node[leg,anchor=west,align=left] at {P(-1.2, (zs + zb) / 2)} {{$h =$\\\\$45\\ \\mathrm{{cm}}$}};\n"
        s += f"\\node[leg,anchor=south] at (-0.3,{f(zs + 0.08)}) {{A}};\n"
        s += f"\\node[leg,anchor=south west] at {P(1.05, zb + 0.05)} {{B}};\n"
        return fig(s)
    s += f"\\node[leg,anchor=west] at {P(-1.2, (zs + zb) / 2)} {{$h$}};\n"
    s += f"\\node[legV,anchor=south] at (-0.3,{f(zs + 0.08)}) {{A : $v_{{\\mathrm{{A}}}} \\approx 0$}};\n"
    # jet : x = v t, y = -g t²/2, en mètres, ramenés à l'échelle du dessin
    v, e = 3.0, p["echelle"]
    pts = []
    for i in range(13):
        t = 0.0125 * i
        pts.append(P(1.0 + v * t / e, zb - G * t * t / 2 / e))
    s += "\\draw[otNavy!35,line width=2.2pt] " + " -- ".join(pts) + ";\n"
    s += f"\\draw[vecV] {P(1.0, zb)} -- {P(1.9, zb)};\n"
    s += f"\\node[legV,anchor=south west] at {P(1.0, zb + 0.12)} {{B : $v_{{\\mathrm{{B}}}} \\approx 3{{,}}0\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += "\\node[legV,anchor=north] at (0.4,-2.05) {$v_{\\mathrm{B}} = \\sqrt{2\\,g\\,h}$};\n"
    return fig(s)


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)


def c4_corrige():
    s = "\\fill[otOrange!22] (-0.9,-2.2) rectangle (0.9,-1.2);\n"
    s += "\\draw[otOrange!70,line width=0.5pt] (-0.9,-1.2) -- (0.9,-1.2);\n"
    s += "\\draw[paroi] (-0.25,-0.6) -- (-0.9,-0.6) -- (-0.9,-2.2) -- (0.9,-2.2) -- (0.9,-0.6) -- (0.25,-0.6);\n"
    s += "\\fill[otOrange!22] (-0.12,-2.0) rectangle (0.12,0.15);\n"
    s += "\\draw[otInk!70,line width=0.6pt] (-0.14,-2.0) -- (-0.14,0.15) (0.14,-2.0) -- (0.14,0.15);\n"
    s += "\\fill[otNavy!8] (-2.8,0.22) rectangle (-0.25,0.52);\n"
    s += "\\draw[paroi] (-2.8,0.52) -- (-0.25,0.52) (-2.8,0.22) -- (-0.25,0.22);\n"
    s += "\\draw[vecN] (-2.5,0.37) -- (-1.3,0.37);\n"
    s += "\\draw[vecN] (-0.15,0.37) -- (1.9,0.37);\n"
    s += "\\node[legN,anchor=south] at (-1.55,0.6) {air soufflé};\n"
    s += "\\node[legN,anchor=south] at (1.0,0.45) {air rapide};\n"
    s += "\\node[legV,anchor=north west] at (0.22,0.12) {$p < p_{\\mathrm{atm}}$};\n"
    s += "\\draw[otGreenDark,line width=0.9pt,-{Stealth[length=1.8mm]}] (0,-1.75) -- (0,-0.1);\n"
    s += "\\node[legG,anchor=south] at (-0.5,-1.15) {$p_{\\mathrm{atm}}$};\n"
    s += "\\node[leg,anchor=west] at (1.0,-1.7) {parfum};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-2.35) {la pression atmosphérique sur le parfum\\\\"
          "le pousse vers la zone de basse pression};\n")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

# c5 : S1 = 6,0 cm² → S2 = 2,0 cm² (rapport des diamètres √3) ; v1 = 0,60 m/s → v2 = 1,8 m/s ; Δh = 14,7 cm
POINTS["c5"] = {"S1": 6.0e-4, "S2": 2.0e-4, "v1": 0.60, "h2": 0.8 / sqrt(3), "n1": 2.5, "n2": 1.5}


def c5(cor):
    p = POINTS["c5"]
    h2 = p["h2"]
    s = venturi(h2)
    s += piezo(-2.0, 0.8, p["n1"]) + piezo(0.2, h2, p["n2"])
    s += "\\node[leg,anchor=south] at (-2.0,3.15) {tube 1};\n\\node[leg,anchor=south] at (0.2,3.15) {tube 2};\n"
    s += "\\draw[vecN] (-2.75,-0.15) -- (-2.15,-0.15);\n\\node[legN,anchor=south] at (-2.45,-0.1) {$\\vec{v}_1$};\n"
    s += "\\node[leg,anchor=north] at (-2.0,-0.9) {$S_1$};\n\\node[leg,anchor=north] at (0.2,-0.55) {$S_2$};\n"
    vert = "otGreenDark" if cor else "otMuted"
    s += f"\\draw[{vert},line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-1.85,{f(p['n1'])}) -- (0.85,{f(p['n1'])});\n"
    s += f"\\draw[cote,draw={vert}] (0.7,{f(p['n2'])}) -- (0.7,{f(p['n1'])});\n"
    if cor:
        s += "\\draw[vecV] (-0.25,-0.15) -- (1.55,-0.15);\n\\node[legV,anchor=south] at (0.65,-0.1) {$\\vec{v}_2$};\n"
        s += f"\\node[legV,anchor=west] at (0.78,{f((p['n1'] + p['n2']) / 2)}) {{$\\Delta h \\approx 14{{,}}7\\ \\mathrm{{cm}}$}};\n"
        s += ("\\node[legV,anchor=north,align=center] at (0,-1.35) {$v_2 = 3\\,v_1 = 1{,}8\\ \\mathrm{m\\cdot s^{-1}}$\\\\"
              "$p_1 - p_2 = 1{,}44 \\times 10^{3}\\ \\mathrm{Pa}$};\n")
    else:
        s += f"\\node[leg,anchor=west] at (0.78,{f((p['n1'] + p['n2']) / 2)}) {{$\\Delta h = \\,?$}};\n"
    return fig(s)


FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ====================================================================== épreuve : le bateau-pompe
def coque(cabine=True):
    s = "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.8pt] (-2.6,0.5) -- (1.8,0.5) -- (1.45,-0.45) -- (-2.3,-0.45) -- cycle;\n"
    if cabine:
        s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (-2.2,0.5) rectangle (-1.0,1.2);\n"
        s += "\\draw[otInk!50,line width=0.6pt] (-2.0,0.8) rectangle (-1.6,1.05) (-1.45,0.8) rectangle (-1.15,1.05);\n"
    return s


def ex_enonce():
    s = "\\fill[eau] (-3.1,-1.4) rectangle (3.2,0);\n"
    s += "\\draw[surf] (-3.1,0) -- (3.2,0);\n"
    s += coque()
    s += "\\filldraw[fill=otOrange!30,draw=otInk!70,line width=0.7pt] (-0.6,0.5) rectangle (-0.1,0.85);\n"
    s += "\\draw[otNavy!55,line width=2.2pt] (-0.1,0.62) -- (0.98,0.62) -- (0.98,0.95);\n"
    s += "\\draw[otInk!70,line width=2.6pt] (1.0,0.95) -- (1.287,1.410);\n"
    s += "\\draw[otInk!55,line width=0.8pt,dash pattern=on 2pt off 1.5pt] (-0.35,0.5) -- (-0.35,-0.8);\n"
    x0, y0, k = 1.287, 1.410, 0.232
    pts = [P(x0 + 0.574 * u, y0 + 0.819 * u - k * u * u) for u in [i * 0.25 for i in range(14)]]
    s += "\\draw[otNavy!40,line width=1.6pt] " + " -- ".join(pts) + ";\n"
    s += "\\node[leg,anchor=south] at (-0.35,0.9) {pompe};\n"
    s += "\\node[leg,anchor=north] at (0.45,0.44) {tuyau};\n"
    s += "\\node[leg,anchor=west] at (1.12,0.78) {lance};\n"
    s += "\\node[legN,anchor=south] at (2.3,2.2) {jet};\n"
    s += "\\node[legG,anchor=west] at (-0.25,-0.95) {prise d'eau de mer};\n"
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()

POINTS["ex"] = {"m": 18e3, "rho": 1025, "Dv_L_min": 3000, "dA": 0.10, "dB": 0.040, "dm": 2500, "Sf": 40}


def x1_corrige():
    s = "\\fill[eau] (-3.1,-1.55) rectangle (2.4,0);\n"
    s += coque()
    s += "\\fill[otGreen!45] (-2.442,0) -- (1.616,0) -- (1.45,-0.45) -- (-2.3,-0.45) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-2.6,0.5) -- (1.8,0.5) -- (1.45,-0.45) -- (-2.3,-0.45) -- cycle;\n"
    s += "\\draw[surf] (-3.1,0) -- (-2.442,0) (1.616,0) -- (2.4,0);\n"
    s += "\\node[legV,anchor=north,align=center] at (-0.4,-0.6) {partie immergée :\\\\$V_{\\mathrm{imm}} = m / \\rho \\approx 17{,}6\\ \\mathrm{m^3}$};\n"
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    s = "\\fill[eau] (-2.4,-1.3) rectangle (2.4,0.5);\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.8pt] (-1.6,1.2) -- (1.6,1.2) -- (1.6,-0.3) -- (1.1,-0.75) -- (-1.1,-0.75) -- (-1.6,-0.3) -- cycle;\n"
    s += "\\fill[otGreen!45] (-1.6,0) rectangle (1.6,0.5);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-1.6,1.2) -- (1.6,1.2) -- (1.6,-0.3) -- (1.1,-0.75) -- (-1.1,-0.75) -- (-1.6,-0.3) -- cycle;\n"
    s += "\\draw[otNavy!60,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (-2.4,0) -- (-1.6,0) (1.6,0) -- (2.4,0);\n"
    s += "\\draw[surf] (-2.4,0.5) -- (-1.6,0.5) (1.6,0.5) -- (2.4,0.5);\n"
    s += "\\node[legG,anchor=west] at (2.45,0) {avant};\n"
    s += "\\node[legN,anchor=west] at (2.45,0.5) {après};\n"
    s += "\\draw[cote,draw=otGreenDark] (-1.85,0) -- (-1.85,0.5);\n"
    s += "\\node[legV,anchor=east] at (-1.9,0.25) {$\\Delta h$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-1.4) {$\\Delta V = \\Delta m / \\rho \\approx 2{,}44\\ \\mathrm{m^3}$\\\\"
          "$\\Delta h = \\Delta V / S_{\\mathrm{f}} \\approx 6{,}1\\ \\mathrm{cm}$ (exagéré)};\n")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = "\\filldraw[fill=eau,draw=otInk!70,line width=0.9pt] (0,0) circle (1.1);\n"
    s += "\\draw[cote] (-1.1,0) -- (1.1,0);\n"
    s += "\\node[leg,anchor=south] at (0,0.05) {$d_{\\mathrm{A}} = 10\\ \\mathrm{cm}$};\n"
    s += "\\node[legG,anchor=north] at (0,-0.1) {section};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-1.25) {$S_{\\mathrm{A}} = \\pi\\,d_{\\mathrm{A}}^2 / 4 \\approx 7{,}85 \\times 10^{-3}\\ \\mathrm{m^2}$\\\\"
          "$v_{\\mathrm{A}} = D_{\\mathrm{v}} / S_{\\mathrm{A}} \\approx 6{,}4\\ \\mathrm{m\\cdot s^{-1}}$};\n")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()

# lance : tuyau de 10 cm puis orifice de 4,0 cm (demi-hauteurs 0,6 et 0,24) ; vitesses à l'échelle 0,06 cm pour 1 m/s
_DvL = 3000 / 60 / 1000
_vA = _DvL / (pi * 0.05 ** 2)
_vB = _DvL / (pi * 0.02 ** 2)
POINTS["lance"] = {"hA": 0.6, "hB": 0.24, "k": 0.06, "vA": _vA, "vB": _vB, "A": (-2.1, 0.0), "B": (0.9, 0.0)}


def lance(mode):
    p = POINTS["lance"]
    hA, hB, k = p["hA"], p["hB"], p["k"]
    haut = [(-2.7, hA), (-0.6, hA), (0.4, hB), (0.9, hB)]
    bas = [(x, -y) for x, y in haut]
    s = "\\fill[eau] " + " -- ".join(P(x, y) for x, y in haut + bas[::-1]) + " -- cycle;\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in haut) + ";\n"
    s += "\\draw[paroi] " + " -- ".join(P(x, y) for x, y in bas) + ";\n"
    (xa, ya), (xb, yb) = p["A"], p["B"]
    s += f"\\draw[vecN] {P(xa, ya)} -- {P(xa + k * p['vA'], ya)};\n"
    s += f"\\draw[{'vecV' if mode == 'v' else 'vecN'}] {P(xb, yb)} -- {P(xb + k * p['vB'], yb)};\n"
    s += f"\\node[pt] at {P(xa, ya)} {{}};\n\\node[leg,anchor=north] at {P(xa, ya - 0.08)} {{A}};\n"
    s += f"\\node[pt] at {P(xb, yb)} {{}};\n\\node[leg,anchor=north west] at {P(xb + 0.02, yb - 0.08)} {{B}};\n"
    s += f"\\node[legN,anchor=south] at {P(xa + k * p['vA'] / 2, ya + 0.06)} {{$\\vec{{v}}_{{\\mathrm{{A}}}}$}};\n"
    s += f"\\node[{'legV' if mode == 'v' else 'legN'},anchor=south] at {P(xb + k * p['vB'] / 2, yb + 0.06)} {{$\\vec{{v}}_{{\\mathrm{{B}}}}$}};\n"
    s += "\\node[leg,anchor=north] at (-1.6,-0.7) {$d_{\\mathrm{A}} = 10\\ \\mathrm{cm}$};\n"
    s += "\\node[leg,anchor=north west] at (0.5,-0.45) {$d_{\\mathrm{B}} = 4{,}0\\ \\mathrm{cm}$};\n"
    if mode == "v":
        s += ("\\node[legV,anchor=north,align=center] at (0.2,-1.2) {$v_{\\mathrm{A}} \\approx 6{,}4\\ \\mathrm{m\\cdot s^{-1}}$ ; "
              "$S_{\\mathrm{A}} / S_{\\mathrm{B}} = 6{,}25$\\\\$v_{\\mathrm{B}} = 6{,}25\\,v_{\\mathrm{A}} \\approx 39{,}8\\ \\mathrm{m\\cdot s^{-1}}$};\n")
    else:
        s += "\\node[legV,anchor=north west] at (1.7,-0.08) {$p_{\\mathrm{B}} = p_{\\mathrm{atm}}$};\n"
        s += "\\node[legV,anchor=south] at (-1.6,0.68) {$p_{\\mathrm{A}} = p_{\\mathrm{atm}} + 7{,}9 \\times 10^{5}\\ \\mathrm{Pa}$};\n"
        s += ("\\node[legV,anchor=north,align=center] at (0.2,-1.2) {$p_{\\mathrm{A}} - p_{\\mathrm{atm}} = "
              "\\tfrac{1}{2}\\,\\rho\\,(v_{\\mathrm{B}}^2 - v_{\\mathrm{A}}^2)$\\\\vitesses à l'échelle : $\\vec{v}_{\\mathrm{B}} = 6{,}25\\,\\vec{v}_{\\mathrm{A}}$};\n")
    return fig(s)


FIGURES["x4_corrige"] = lance("v")
FIGURES["x7_corrige"] = lance("p")

POINTS["x5"] = {"h": _vB ** 2 / (2 * G), "echelle": 3.0 / 81}


def x5_corrige():
    s = "\\fill[otInk!25] (-0.5,-0.35) rectangle (0.5,-0.15);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.7pt] (-0.12,-0.15) -- (0.12,-0.15) -- (0.06,0.2) -- (-0.06,0.2) -- cycle;\n"
    s += "\\fill[otNavy!35] (-0.04,0.2) -- (0.04,0.2) -- (0.07,3.0) -- (-0.07,3.0) -- cycle;\n"
    s += "\\draw[otNavy!35,line width=1.6pt] (0,3.0) .. controls (0.35,3.25) and (0.6,3.0) .. (0.75,2.5);\n"
    s += "\\draw[otNavy!35,line width=1.6pt] (0,3.0) .. controls (-0.35,3.25) and (-0.6,3.0) .. (-0.75,2.5);\n"
    s += "\\node[pt] at (0,0.2) {};\n\\node[pt] at (0,3.0) {};\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.1,0.2) -- (1.35,0.2) (0.1,3.0) -- (1.35,3.0);\n"
    s += "\\draw[cote,draw=otGreenDark] (1.3,0.2) -- (1.3,3.0);\n"
    s += "\\node[legV,anchor=west] at (1.38,1.6) {$h = \\dfrac{v_{\\mathrm{B}}^2}{2\\,g} \\approx 81\\ \\mathrm{m}$};\n"
    s += "\\node[leg,anchor=east] at (-0.15,0.35) {B : $v_{\\mathrm{B}} \\approx 39{,}8\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    s += "\\node[leg,anchor=east] at (-0.85,2.75) {C : $v_{\\mathrm{C}} = 0$};\n"
    s += "\\node[legG,anchor=north] at (0.5,-0.45) {en B et en C : $p = p_{\\mathrm{atm}}$};\n"
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()

for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
