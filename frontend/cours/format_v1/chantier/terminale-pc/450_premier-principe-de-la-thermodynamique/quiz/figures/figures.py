# -*- coding: utf-8 -*-
r"""Figures du quiz « Premier principe de la thermodynamique » (physique-chimie Terminale, notion 450).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, mol, vit, recu, cede, paroi, boite) ;
ajouts : fleche (flèche neutre des énoncés), cote, coteV, vecN, liaison, glace, boiteV, boiteO.
Comme le cours : transferts reçus en vert, cédés en orange ; dans les corrigés, ce que l'élève trouve est en vert.
Énoncés sans vert (aucune réponse). Les grandeurs utiles sont CALCULÉES ici (barres d'énergie à l'échelle, courbes
de température, températures d'équilibre) ; valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import cos, exp, hypot, radians, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig450_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  fleche/.style={otMuted,line width=0.9pt,-{Stealth[length=2.2mm]}},
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}},
  liaison/.style={otMuted,line width=0.7pt},
  glace/.style={fill=white,draw=otNavy!60,line width=0.7pt,rounded corners=1pt},
  boiteV/.style={boite,draw=otGreenDark,fill=otGreen!12},
  boiteO/.style={boite,draw=otOrange!80!black,fill=otOrange!12},
}
"""
FIGURES = {}
POINTS = {}
G = 9.81
C_EAU = 4180

AXES_GAUCHE = (r"axis x line=bottom, axis y line=left, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")
C_N = r"otNavy,line width=1.3pt"
C_O = r"otOrange!85!black,line width=1.3pt"
C_V = r"otGreenDark,line width=1.3pt"
GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def P(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def molecules(liste, L, ox=0.0, oy=0.0):
    """Molécules (x, y, angle) avec une flèche d'agitation de longueur L : flèches d'abord, disques par-dessus."""
    s = ""
    for x, y, a in liste:
        s += f"\\draw[vit] {P(x + ox, y + oy)} -- {P(x + ox + L * cos(radians(a)), y + oy + L * sin(radians(a)))};\n"
    for x, y, _ in liste:
        s += f"\\node[mol] at {P(x + ox, y + oy)} {{}};\n"
    return s


# ====================================================================== a1 : un glaçon qui fond à 0 °C
def verre(x0, a, legende):
    s = f"\\fill[eau] {P(x0 + 0.06, 0.06)} rectangle {P(x0 + 1.74, 1.30)};\n"
    gx = x0 + 0.62
    s += f"\\draw[glace] {P(gx - a / 2, 1.30 - 0.85 * a)} rectangle {P(gx + a / 2, 1.30 + 0.15 * a)};\n"
    s += f"\\draw[otNavy!45,line width=0.5pt] {P(x0 + 0.06, 1.30)} -- {P(gx - a / 2, 1.30)};\n"
    s += f"\\draw[otNavy!45,line width=0.5pt] {P(gx + a / 2, 1.30)} -- {P(x0 + 1.74, 1.30)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] {P(x0 + 1.30, 0.30)} rectangle {P(x0 + 1.42, 2.15)};\n"
    s += f"\\fill[otOrange!85!black] {P(x0 + 1.36, 0.30)} circle (0.10);\n"
    s += f"\\fill[otOrange!85!black] {P(x0 + 1.335, 0.30)} rectangle {P(x0 + 1.385, 0.80)};\n"
    s += f"\\draw[paroi] {P(x0, 1.95)} -- {P(x0, 0)} -- {P(x0 + 1.8, 0)} -- {P(x0 + 1.8, 1.95)};\n"
    s += f"\\node[legN,anchor=west] at {P(x0 + 1.48, 2.05)} {{$0\\ ^\\circ$C}};\n"
    s += f"\\node[leg,anchor=north] at {P(x0 + 0.9, -0.12)} {{{legende}}};\n"
    return s


POINTS["a1"] = {"a_debut": 0.62, "a_fin": 0.36}
FIGURES["a1_enonce"] = fig(verre(0.0, 0.62, "au début") + verre(3.3, 0.36, "$10$ min plus tard")
                           + "\\node[legG,anchor=south] at (2.95,2.45) {glaçon flottant dans l’eau, thermomètre dans l’eau};\n")

SOLIDE = [(0.35 + 0.5 * i, 0.35 + 0.45 * j) for j in range(3) for i in range(4)]
ANG_S = [45, 135, 225, 315, 135, 45, 315, 225, 45, 315, 135, 225]
LIQUIDE = [(0.30, 0.35), (0.78, 0.28), (1.28, 0.40), (1.82, 0.30),
           (0.52, 0.85), (1.02, 0.78), (1.55, 0.88), (1.95, 0.72),
           (0.32, 1.30), (0.85, 1.25), (1.38, 1.32), (1.88, 1.22)]
ANG_L = [100, 20, 290, 160, 200, 60, 280, 120, 340, 250, 30, 200]
LIAISONS_L = [(1, 2), (4, 5), (10, 11), (8, 4), (6, 7)]
L_AGIT = 0.30
POINTS["a1c"] = {"L": L_AGIT, "solide": [(x, y, a) for (x, y), a in zip(SOLIDE, ANG_S)],
                 "liquide": [(x, y, a) for (x, y), a in zip(LIQUIDE, ANG_L)], "ox": 3.0}


def a1_corrige():
    s = ""
    for ox in (0.0, 3.0):
        s += f"\\filldraw[fill=otNavy!4,draw=otMuted,line width=0.6pt,rounded corners=3pt] {P(ox, 0)} rectangle {P(ox + 2.2, 1.6)};\n"
    for i, (x, y) in enumerate(SOLIDE):
        if i % 4 < 3:
            s += f"\\draw[liaison] {P(x, y)} -- {P(x + 0.5, y)};\n"
        if i < 8:
            s += f"\\draw[liaison] {P(x, y)} -- {P(x, y + 0.45)};\n"
    for i, j in LIAISONS_L:
        s += f"\\draw[liaison] {P(LIQUIDE[i][0] + 3.0, LIQUIDE[i][1])} -- {P(LIQUIDE[j][0] + 3.0, LIQUIDE[j][1])};\n"
    s += molecules(POINTS["a1c"]["solide"], L_AGIT) + molecules(POINTS["a1c"]["liquide"], L_AGIT, ox=3.0)
    s += "\\node[leg,anchor=north] at (1.1,-0.12) {glace à $0\\ ^\\circ$C};\n"
    s += "\\node[leg,anchor=north] at (4.1,-0.12) {eau liquide à $0\\ ^\\circ$C};\n"
    s += "\\node[legG,anchor=south] at (2.6,1.72) {traits gris : liaisons entre molécules};\n"
    s += ("\\node[legV,anchor=north] at (2.6,-0.62) {même température : même agitation (flèches) ;\\\\"
          "des liaisons se rompent : l’énergie\\\\d’interaction, donc $U$, augmente};\n")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

# ====================================================================== a2 : un avion en vol (corrigé)
CERCLE = (5.0, 1.15, 0.85)
AIR = [(4.55, 1.50, 20), (5.25, 1.62, 150), (5.55, 0.75, 200)]
KERO = [(4.45, 0.80), (4.70, 0.98), (4.95, 0.80), (5.20, 0.98)]
POINTS["a2"] = {"cercle": CERCLE, "air": AIR, "kero": KERO}


def a2_corrige():
    cx, cy, r = CERCLE
    s = "\\draw[otInk!60,line width=0.8pt] (-0.2,0) -- (3.4,0);\n"
    s += "\\filldraw[fill=otRule!50,draw=otInk!70,line width=0.7pt,rounded corners=0.18cm] (0.3,1.85) rectangle (2.3,2.25);\n"
    s += "\\filldraw[fill=otRule!85,draw=otInk!70,line width=0.6pt] (1.05,2.0) -- (1.55,2.0) -- (1.15,1.45) -- (0.95,1.45) -- cycle;\n"
    s += "\\filldraw[fill=otRule!85,draw=otInk!70,line width=0.6pt] (0.35,2.2) -- (0.5,2.6) -- (0.7,2.6) -- (0.8,2.2) -- cycle;\n"
    s += "\\draw[vecN] (2.4,2.05) -- (3.3,2.05);\n\\node[legN,anchor=south] at (2.85,2.1) {$\\vec{v}$};\n"
    s += "\\draw[cote] (-0.1,0) -- (-0.1,1.85);\n\\node[leg,anchor=east] at (-0.16,0.92) {$h$};\n"
    s += f"\\draw[{GUIDE_G}] (2.1,1.95) -- (4.22,1.52);\n\\draw[{GUIDE_G}] (2.1,1.95) -- (4.40,0.58);\n"
    s += f"\\filldraw[fill=otNavy!4,draw=otMuted,line width=0.7pt] {P(cx, cy)} circle ({r});\n"
    for (x1, y1), (x2, y2) in zip(KERO, KERO[1:]):
        s += f"\\draw[otInk!65,line width=1.0pt] {P(x1, y1)} -- {P(x2, y2)};\n"
    for x, y in KERO:
        s += f"\\filldraw[fill=otOrange!60,draw=otOrange!80!black,line width=0.4pt] {P(x, y)} circle (0.07);\n"
    s += molecules(AIR, L_AGIT)
    s += ("\\node[legV,anchor=north,align=center] at (1.35,-0.15) {$E_{\\mathrm{m}}$ : vitesse $v$\\\\et altitude $h$\\\\"
          "(macroscopique)};\n")
    s += (f"\\node[legV,anchor=north,align=center] at {P(cx, cy - r - 0.12)} {{$U$ : agitation des\\\\molécules d’air,"
          "\\\\liaisons du kérosène\\\\(microscopique)};\n")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

# ====================================================================== a4 : la bougie chauffe-plat
POINTS["a4"] = {"m": 12, "e": 42e3, "duree_h": 4.0}
POINTS["a4"]["E"] = POINTS["a4"]["m"] * POINTS["a4"]["e"]
POINTS["a4"]["P"] = POINTS["a4"]["E"] / (POINTS["a4"]["duree_h"] * 3600)

FLAMME = ("\\fill[otOrange!70] (0.6,0.76) .. controls (0.80,0.92) and (0.74,1.22) .. (0.6,1.46)"
          " .. controls (0.46,1.22) and (0.40,0.92) .. (0.6,0.76);\n"
          "\\fill[otOrange!30] (0.6,0.80) .. controls (0.70,0.90) and (0.67,1.06) .. (0.6,1.18)"
          " .. controls (0.53,1.06) and (0.50,0.90) .. (0.6,0.80);\n")


def a4_enonce():
    s = "\\filldraw[fill=otRule!35,draw=otInk!70,line width=0.7pt] (0,0) rectangle (1.2,0.55);\n"
    s += "\\fill[otOrange!10] (0.08,0.08) rectangle (1.12,0.50);\n"
    s += "\\node[legG] at (0.6,0.27) {cire};\n"
    s += "\\draw[otInk!85,line width=0.9pt] (0.6,0.50) -- (0.6,0.80);\n" + FLAMME
    s += "\\node[leg,anchor=west,align=left] at (1.5,1.15) {bougie chauffe-plat :\\\\$12$ g de paraffine,\\\\brûlée en $4{,}0$ h};\n"
    s += "\\node[legG,anchor=west,align=left] at (1.5,-0.05) {$42$ kJ libérés par\\\\gramme brûlé};\n"
    return fig(s)


def a4_corrige():
    s = "\\node[boiteO,minimum width=3.6cm] (b) at (0,0) {liaisons de la paraffine et du\\\\dioxygène : énergie interne};\n"
    s += "\\node[boite,minimum width=3.6cm] (p) at (0,-2.2) {pièce : transfert thermique\\\\et rayonnement};\n"
    s += "\\draw[cede] (b.south) -- (p.north);\n"
    s += "\\node[legO,anchor=west,align=left] at (0.15,-1.1) {$12 \\times 42 = 504$ kJ\\\\en $14\\,400$ s};\n"
    s += "\\node[legV,anchor=north] at (0,-2.85) {$P = \\dfrac{504 \\times 10^{3}}{14\\,400} \\approx 35$ W};\n"
    return fig(s)


FIGURES["a4_enonce"] = a4_enonce()
FIGURES["a4_corrige"] = a4_corrige()

# ====================================================================== a5 : pâte à modeler qui s'écrase (diagrammes)
AVANT = (1.0, 1.0)  # (U, Em) en unités de hauteur
CHOIX_A5 = {"a5_a": (1.0, 0.0), "a5_b": (2.0, 1.0), "a5_c": (2.0, 0.0), "a5_d": (0.5, 0.0)}
POINTS["a5"] = {"avant": AVANT, "choix": CHOIX_A5, "bonne": "a5_c"}


def barre(x, u, em):
    s = ""
    if u > 0:
        s += f"\\filldraw[fill=otOrange!50,draw=otInk!60,line width=0.5pt] {P(x, 0)} rectangle {P(x + 0.8, u)};\n"
    if em > 0:
        s += f"\\filldraw[fill=otNavy!50,draw=otInk!60,line width=0.5pt] {P(x, u)} rectangle {P(x + 0.8, u + em)};\n"
    return s


def a5(nom, corrige=False):
    u2, e2 = CHOIX_A5[nom]
    s = "\\draw[otMuted,line width=0.6pt] (0,0) -- (3.2,0);\n"
    s += barre(0.3, *AVANT) + barre(2.0, u2, e2)
    s += "\\node[leg,anchor=north] at (0.7,-0.1) {avant};\n\\node[leg,anchor=north] at (2.4,-0.1) {après};\n"
    s += "\\filldraw[fill=otNavy!50,draw=otInk!60,line width=0.5pt] (3.5,2.25) rectangle (3.75,2.5);\n"
    s += "\\node[legN,anchor=west] at (3.8,2.37) {$E_{\\mathrm{m}}$};\n"
    s += "\\filldraw[fill=otOrange!50,draw=otInk!60,line width=0.5pt] (3.5,1.75) rectangle (3.75,2.0);\n"
    s += "\\node[legO,anchor=west] at (3.8,1.87) {$U$};\n"
    if corrige:
        s += f"\\draw[{GUIDE_V}] (0.15,2.0) -- (3.05,2.0);\n"
        s += "\\node[legV,anchor=south] at (1.55,2.05) {$E = E_{\\mathrm{m}} + U$ constante};\n"
        s += ("\\node[legV,anchor=north,align=center] at (1.9,-0.55) {l’énergie mécanique perdue\\\\"
              "devient énergie interne\\\\(boule, sol et air plus chauds)};\n")
    return fig(s)


for _n in CHOIX_A5:
    FIGURES[_n] = a5(_n)
FIGURES["a5_corrige"] = a5("a5_c", corrige=True)

# ====================================================================== b1 : bloc de granit et bille d'acier
def b1(corrige=False):
    s = "\\filldraw[fill=otRule!55,draw=otInk!70,line width=0.8pt] (0,0) rectangle (3.7,1.3);\n"
    s += "\\node[leg] at (1.35,0.65) {bloc de granit\\\\$50$ kg, $10\\ ^\\circ$C};\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.7pt] (3.0,1.52) circle (0.22);\n"
    s += "\\draw[otMuted,line width=0.4pt] (3.18,1.66) -- (3.42,1.92);\n"
    s += "\\node[leg,anchor=south west,align=left] at (3.37,1.9) {bille d’acier\\\\$20$ g, $60\\ ^\\circ$C};\n"
    if corrige:
        s += "\\draw[recu] (3.0,1.22) -- (3.0,0.40);\n\\node[legV,anchor=west] at (3.08,0.80) {$Q$};\n"
        s += ("\\node[legV,anchor=north,align=center] at (1.85,-0.15) {transfert thermique de la bille (chaude)\\\\"
              "vers le bloc (froid), jusqu’à ce que\\\\les deux aient la même température};\n")
    return fig(s)


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)

# ====================================================================== b3 : le gaz d'un cylindre chauffé
POINTS["b3"] = {"Q": 900, "W": -350}
POINTS["b3"]["dU"] = POINTS["b3"]["Q"] + POINTS["b3"]["W"]


def b3_enonce():
    s = "\\fill[otNavy!8] (0.05,0.05) rectangle (1.55,1.3);\n"
    s += "\\node[legN] at (0.8,0.65) {gaz};\n"
    s += "\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] (0.04,1.3) rectangle (1.56,1.5);\n"
    s += "\\draw[otInk!70,line width=1.8pt] (0.8,1.5) -- (0.8,2.45);\n"
    s += "\\draw[paroi] (0,2.1) -- (0,0) -- (1.6,0) -- (1.6,2.1);\n"
    for x in (0.45, 0.8, 1.15):
        s += (f"\\fill[otOrange!75] {P(x, -0.62)} .. controls {P(x + 0.16, -0.48)} and {P(x + 0.10, -0.25)} .. {P(x, -0.08)}"
              f" .. controls {P(x - 0.10, -0.25)} and {P(x - 0.16, -0.48)} .. {P(x, -0.62)};\n")
    s += "\\draw[fleche] (1.2,1.7) -- (1.2,2.3);\n"
    s += "\\node[leg,anchor=west,align=left] at (1.85,1.95) {fournit un travail\\\\de $350$ J au piston};\n"
    s += "\\node[leg,anchor=west,align=left] at (1.85,-0.35) {reçoit $900$ J par\\\\transfert thermique};\n"
    return fig(s)


def b3_corrige():
    s = "\\node[boite,minimum width=2.6cm,minimum height=1.1cm] (g) at (0,0) {gaz\\\\$\\Delta U = W + Q$};\n"
    s += "\\draw[recu] (-0.6,-1.5) -- (-0.6,-0.6);\n"
    s += "\\node[legV,anchor=east,align=right] at (-0.7,-1.05) {$Q = +900$ J\\\\(reçu)};\n"
    s += "\\draw[cede] (0.6,0.6) -- (0.6,1.5);\n"
    s += "\\node[legO,anchor=west,align=left] at (0.7,1.05) {$W = -350$ J\\\\(cédé au piston)};\n"
    s += "\\node[legV,anchor=north] at (0,-1.65) {$\\Delta U = -350 + 900 = +550$ J};\n"
    return fig(s)


FIGURES["b3_enonce"] = b3_enonce()
FIGURES["b3_corrige"] = b3_corrige()

# ====================================================================== b4 : le moteur d'une perceuse
POINTS["b4"] = {"Pe": 600, "Pm": 450, "dt": 60}
POINTS["b4"]["We"] = POINTS["b4"]["Pe"] * POINTS["b4"]["dt"]
POINTS["b4"]["Wm"] = -POINTS["b4"]["Pm"] * POINTS["b4"]["dt"]
POINTS["b4"]["Q"] = -(POINTS["b4"]["We"] + POINTS["b4"]["Wm"])


def b4(corrige=False):
    texte = "moteur :\\\\$\\Delta U = 0$" if corrige else "moteur de\\\\la perceuse"
    s = f"\\node[boite,minimum width=2.4cm,minimum height=1.0cm] (m) at (0,0) {{{texte}}};\n"
    if corrige:
        s += "\\draw[recu] (0,1.5) -- (m.north);\n\\node[legV,anchor=west] at (0.1,1.05) {$W_{\\mathrm{e}} = +36$ kJ};\n"
        s += "\\draw[cede] (m.east) -- ++(0.8,0);\n"
        s += "\\node[legO,anchor=west,align=left] at ([xshift=0.85cm]m.east) {$W_{\\mathrm{m}}$\\\\$= -27$ kJ};\n"
        s += "\\draw[cede] (m.south) -- ++(0,-0.85);\n"
        s += "\\node[legO,anchor=west] at ([xshift=0.1cm,yshift=-0.45cm]m.south) {$Q = -9{,}0$ kJ};\n"
        s += ("\\node[legV,anchor=north,align=center] at ([yshift=-0.95cm]m.south) {température constante : $\\Delta U = 0$\\\\"
              "en $1{,}0$ min : $36 - 27 - 9{,}0 = 0$};\n")
    else:
        s += "\\draw[fleche] (0,1.5) -- (m.north);\n\\node[leg,anchor=west] at (0.1,1.05) {électrique : $600$ W};\n"
        s += "\\draw[fleche] (m.east) -- ++(0.8,0);\n"
        s += "\\node[leg,anchor=west,align=left] at ([xshift=0.85cm]m.east) {mécanique :\\\\$450$ W};\n"
        s += f"\\draw[{GUIDE_G}] (m.south) -- ++(0,-0.7);\n"
        s += "\\node[leg,anchor=north] at ([yshift=-0.75cm]m.south) {air ambiant : $Q$ = ?};\n"
    return fig(s)


FIGURES["b4_enonce"] = b4(False)
FIGURES["b4_corrige"] = b4(True)

# ====================================================================== b5 : le cycliste qui descend en freinant
POINTS["b5"] = {"m": 85, "h": 120, "v1": 5.0, "v2": 15.0}
_p = POINTS["b5"]
_p["dEc"] = 0.5 * _p["m"] * (_p["v2"] ** 2 - _p["v1"] ** 2)
_p["dEpp"] = -_p["m"] * G * _p["h"]
_p["dEm"] = _p["dEc"] + _p["dEpp"]
_p["dU"] = -_p["dEm"]
PENTE = ((0.0, 2.0), (4.2, 0.3))
_dx, _dy = PENTE[1][0] - PENTE[0][0], PENTE[1][1] - PENTE[0][1]
_n = hypot(_dx, _dy)
U_P, N_P = (_dx / _n, _dy / _n), (-_dy / _n, _dx / _n)
K_V = 0.07  # cm par m/s


def velo(c1, c2, n):
    """Vélo et cycliste : roues de centres c1, c2 ; n = normale au sol (vers le haut)."""
    r = 0.16
    mx, my = (c1[0] + c2[0]) / 2 + n[0] * 0.28, (c1[1] + c2[1]) / 2 + n[1] * 0.28
    hx, hy = mx + n[0] * 0.42, my + n[1] * 0.42
    s = f"\\draw[otInk!75,line width=0.8pt] {P(*c1)} circle ({r});\n\\draw[otInk!75,line width=0.8pt] {P(*c2)} circle ({r});\n"
    s += f"\\draw[otNavy,line width=1.0pt] {P(*c1)} -- {P(mx, my)} -- {P(*c2)};\n"
    s += f"\\draw[otNavy,line width=1.4pt] {P(mx, my)} -- {P(hx - n[0] * 0.1, hy - n[1] * 0.1)};\n"
    s += f"\\fill[otNavy] {P(hx, hy)} circle (0.085);\n"
    return s


def b5_enonce():
    (x0, y0), (x1, y1) = PENTE
    s = f"\\fill[otRule!40] {P(x0, y0)} -- {P(x1, y1)} -- (5.7,{f(y1)}) -- (5.7,0) -- (0,0) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=0.8pt] {P(x0, y0)} -- {P(x1, y1)} -- (5.7,{f(y1)});\n"
    t = 0.55
    a = (x0 + U_P[0] * t, y0 + U_P[1] * t)
    c1 = (a[0] + N_P[0] * 0.16, a[1] + N_P[1] * 0.16)
    c2 = (c1[0] + U_P[0] * 0.5, c1[1] + U_P[1] * 0.5)
    s += velo(c1, c2, N_P)
    base = (c2[0] + U_P[0] * 0.3 + N_P[0] * 0.3, c2[1] + U_P[1] * 0.3 + N_P[1] * 0.3)
    bout = (base[0] + U_P[0] * K_V * _p["v1"], base[1] + U_P[1] * K_V * _p["v1"])
    s += f"\\draw[vecN] {P(*base)} -- {P(*bout)};\n"
    s += f"\\node[legN,anchor=south west] at {P(bout[0] + 0.05, bout[1] + 0.05)} {{$v_1 = 5{{,}}0$ m/s}};\n"
    POINTS["b5"]["v1_fleche"] = (base, bout)
    yb = y1 + 0.16
    s += velo((4.45, yb), (4.95, yb), (0.0, 1.0))
    s += f"\\draw[vecN] (4.55,{f(yb + 0.95)}) -- ({f(4.55 + K_V * _p['v2'])},{f(yb + 0.95)});\n"
    s += f"\\node[legN,anchor=south] at (5.05,{f(yb + 1.0)}) {{$v_2 = 15$ m/s}};\n"
    ya = a[1]
    s += f"\\draw[{GUIDE_G}] {P(a[0], ya)} -- (-0.4,{f(ya)});\n\\draw[{GUIDE_G}] (-0.4,{f(y1)}) -- {P(x1, y1)};\n"
    s += f"\\draw[cote] (-0.25,{f(y1)}) -- (-0.25,{f(ya)});\n"
    s += f"\\node[leg,anchor=west] at (-0.12,{f((y1 + ya) / 2 - 0.15)}) {{$120$ m}};\n"
    POINTS["b5"].update({"haut": a, "bas_y": y1})
    return fig(s)


def b5_corrige():
    k, x0 = 0.025, 2.6
    ec, ep, du = _p["dEc"] / 1e3, _p["dEpp"] / 1e3, _p["dU"] / 1e3
    POINTS["b5"]["k"] = k
    s = f"\\fill[otNavy!55] ({x0},1.05) rectangle ({f(x0 + ec * k)},1.35);\n"
    s += f"\\fill[otNavy!30] ({f(x0 + ep * k)},0.45) rectangle ({x0},0.75);\n"
    s += f"\\fill[otGreen!55] ({x0},-0.15) rectangle ({f(x0 + du * k)},0.15);\n"
    s += f"\\draw[otMuted,line width=0.6pt] ({x0},-0.35) -- ({x0},1.55);\n"
    s += f"\\node[legN,anchor=west] at ({f(x0 + ec * k + 0.08)},1.2) {{$\\Delta E_{{\\mathrm{{c}}}} = +8{{,}}5$ kJ}};\n"
    s += f"\\node[legN,anchor=west] at ({x0 + 0.08},0.6) {{$\\Delta E_{{\\mathrm{{pp}}}} = -100{{,}}1$ kJ}};\n"
    s += f"\\node[legV,anchor=north] at ({f(x0 + du * k / 2)},-0.2) {{$\\Delta U = +91{{,}}6$ kJ}};\n"
    s += f"\\node[legG,anchor=south] at ({x0},1.6) {{barres à l’échelle}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at ({x0},-0.75) {{$\\Delta E_{{\\mathrm{{m}}}} + \\Delta U = 0$, donc\\\\"
          "$\\Delta U = -\\Delta E_{\\mathrm{m}} \\approx +92$ kJ (freins, pneus)};\n")
    return fig(s)


FIGURES["b5_enonce"] = b5_enonce()
FIGURES["b5_corrige"] = b5_corrige()

# ====================================================================== c1 : un écart en °C est le même en K
POINTS["c1"] = {"th1": 20, "th2": 35, "y1": 1.0, "y2": 2.2}


def c1_corrige():
    p = POINTS["c1"]
    s = "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=0.12cm] (-0.15,0) rectangle (0.15,3.0);\n"
    s += "\\filldraw[fill=otOrange!85!black,draw=otInk!70,line width=0.7pt] (0,-0.12) circle (0.25);\n"
    s += f"\\fill[otOrange!85!black] (-0.06,0) rectangle (0.06,{p['y2']});\n"
    for th, y in ((p["th1"], p["y1"]), (p["th2"], p["y2"])):
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.15,{y}) -- (-0.35,{y});\n\\draw[otInk!70,line width=0.6pt] (0.15,{y}) -- (0.35,{y});\n"
        s += f"\\node[leg,anchor=east] at (-0.4,{y}) {{${th}\\ ^\\circ$C}};\n"
        s += f"\\node[leg,anchor=west] at (0.4,{y}) {{${f'{th + 273.15:.2f}'.replace('.', '{,}')}$ K}};\n"
    ym = (p["y1"] + p["y2"]) / 2
    s += f"\\draw[coteV] (-1.5,{p['y1']}) -- (-1.5,{p['y2']});\n\\node[legV,anchor=east] at (-1.56,{ym}) {{$15\\ ^\\circ$C}};\n"
    s += f"\\draw[coteV] (1.95,{p['y1']}) -- (1.95,{p['y2']});\n\\node[legV,anchor=west] at (2.01,{ym}) {{$15$ K}};\n"
    s += "\\node[legV,anchor=north] at (0.2,-0.5) {même écart : $\\Delta T = \\Delta\\theta = 15$ K};\n"
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

# ====================================================================== c3 : aluminium dans un calorimètre
POINTS["c3"] = {"m_al": 0.250, "c_al": 897, "th_al": 75, "m_e": 0.400, "th_e": 15}
_q = POINTS["c3"]
_q["Ce"], _q["Ca"] = _q["m_e"] * C_EAU, _q["m_al"] * _q["c_al"]
_q["thf"] = (_q["Ce"] * _q["th_e"] + _q["Ca"] * _q["th_al"]) / (_q["Ce"] + _q["Ca"])


def c3_enonce():
    s = "\\filldraw[fill=otRule!45,draw=otInk!70,line width=0.9pt] (-1.4,-0.15) rectangle (1.4,2.55);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (-1.1,0.15) rectangle (1.1,2.55);\n"
    s += "\\fill[eau] (-1.1,0.15) rectangle (1.1,1.95);\n\\draw[otNavy!45,line width=0.5pt] (-1.1,1.95) -- (1.1,1.95);\n"
    s += "\\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (-1.55,2.55) rectangle (1.55,2.8);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.7pt] (-0.4,0.3) rectangle (0.4,0.7);\n"
    s += "\\node[leg] at (0,1.3) {aluminium\\\\$250$ g, $75\\ ^\\circ$C};\n"
    s += "\\node[legN,anchor=west,align=left] at (1.7,1.3) {eau : $400$ g\\\\à $15\\ ^\\circ$C};\n"
    s += "\\node[legG,anchor=north] at (0,-0.3) {calorimètre de capacité thermique négligeable};\n"
    return fig(s)


def c3_corrige():
    t = _q["thf"]
    corps = f"\\addplot[{C_O},domain=0:60,samples=60] {{{t:.3f}+{_q['th_al'] - t:.3f}*exp(-x/8)}};\n"
    corps += f"\\addplot[{C_N},domain=0:60,samples=60] {{{t:.3f}-{t - _q['th_e']:.3f}*exp(-x/8)}};\n"
    corps += f"\\addplot[{GUIDE_V},domain=0:60] {{{t:.3f}}};\n"
    corps += "\\node[legO,anchor=west] at (axis cs:9,72) {aluminium : $75 \\to 22{,}1\\ ^\\circ$C};\n"
    corps += "\\node[legN,anchor=west] at (axis cs:16,8) {eau : $15 \\to 22{,}1\\ ^\\circ$C};\n"
    corps += f"\\node[legV,anchor=south east] at (axis cs:59,{t + 2:.3f}) {{$\\theta_{{\\mathrm{{f}}}} \\approx 22{{,}}1\\ ^\\circ$C}};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=60, ymin=0, ymax=85, grid=none, "
                   "xtick=\\empty, ytick={0,20,...,80}, xlabel={temps}, ylabel={$\\theta$ ($^\\circ$C)}", corps)
               + "\\node[legV,anchor=north,align=center] at ([yshift=-0.35cm]current axis.south) "
               "{$\\Delta U_{\\mathrm{alu}} + \\Delta U_{\\mathrm{eau}} = 0$ : l’eau, de plus grande\\\\"
               "capacité thermique, varie beaucoup moins};\n")


FIGURES["c3_enonce"] = c3_enonce()
FIGURES["c3_corrige"] = c3_corrige()

# ====================================================================== c4 : un bac à glaçons au congélateur
POINTS["c4"] = {"m": 0.320, "th": 22, "Lf": 334e3}
_r = POINTS["c4"]
_r["Q1"] = _r["m"] * C_EAU * _r["th"]
_r["Q2"] = _r["m"] * _r["Lf"]
_r["Q"] = -(_r["Q1"] + _r["Q2"])


def c4_corrige():
    q1, qt = _r["Q1"] / 1e3, -_r["Q"] / 1e3
    corps = f"\\addplot[{C_N}] coordinates {{(0,{_r['th']}) ({q1:.3f},0) ({qt:.3f},0)}};\n"
    corps += f"\\fill[otGreenDark] (axis cs:{q1:.3f},0) circle (2.1pt);\n\\fill[otGreenDark] (axis cs:{qt:.3f},0) circle (2.1pt);\n"
    corps += "\\node[legN,anchor=south west,align=left] at (axis cs:24,12) {refroidissement :\\\\$29{,}4$ kJ};\n"
    corps += "\\node[legO,anchor=south,align=center] at (axis cs:85,1.2) {solidification à $0\\ ^\\circ$C :\\\\$106{,}9$ kJ};\n"
    return fig(axe(AXES_GAUCHE + "width=5.8cm, height=4.2cm, xmin=0, xmax=150, ymin=-6, ymax=26, grid=none, "
                   "xtick={0,50,100,150}, ytick={0,10,20}, xlabel={$|Q|$ (kJ)}, ylabel={$\\theta$ ($^\\circ$C)}", corps)
               + "\\node[legV,anchor=north,align=center] at ([yshift=-0.75cm]current axis.south) "
               "{énergie cédée par l’eau : $|Q| \\approx 136$ kJ,\\\\donc $Q = -(29{,}4 + 106{,}9) \\approx -136$ kJ};\n")


FIGURES["c4_corrige"] = c4_corrige()

# ====================================================================== c5 : le fer à cheval du forgeron
POINTS["c5"] = {"m_f": 0.400, "c_f": 444, "th_f": 850, "m_e": 5.0, "th_e": 16}
_s = POINTS["c5"]
_s["Ce"], _s["Cf"] = _s["m_e"] * C_EAU, _s["m_f"] * _s["c_f"]
_s["thf"] = (_s["Ce"] * _s["th_e"] + _s["Cf"] * _s["th_f"]) / (_s["Ce"] + _s["Cf"])
_s["dUe"] = _s["Ce"] * (_s["thf"] - _s["th_e"])


def c5_enonce():
    s = "\\fill[eau] (0,0) -- (2.4,0) -- (2.55,1.2) -- (-0.15,1.2) -- cycle;\n"
    s += "\\draw[otNavy!45,line width=0.5pt] (-0.15,1.2) -- (2.55,1.2);\n"
    s += "\\draw[paroi] (-0.2,1.6) -- (0,0) -- (2.4,0) -- (2.6,1.6);\n"
    s += "\\node[legN] at (1.2,0.55) {eau : $5{,}0$ L\\\\à $16\\ ^\\circ$C};\n"
    cx, cy, r = 1.2, 2.45, 0.27
    s += (f"\\draw[otOrange!85!black,line width=3.4pt] {P(cx + r * cos(radians(200)), cy + r * sin(radians(200)))}"
          f" arc[start angle=200,end angle=-20,radius={r}];\n")
    s += "\\draw[fleche] (1.2,2.05) -- (1.2,1.42);\n"
    s += "\\node[leg,anchor=west,align=left] at (1.65,2.5) {fer à cheval :\\\\$400$ g, $850\\ ^\\circ$C};\n"
    return fig(s)


def c5_corrige():
    k, x0 = 0.015, 2.6
    d = _s["dUe"] / 1e3
    POINTS["c5"]["k"] = k
    s = f"\\fill[otOrange!55] ({f(x0 - d * k)},0.75) rectangle ({x0},1.05);\n"
    s += f"\\fill[otGreen!55] ({x0},0.0) rectangle ({f(x0 + d * k)},0.3);\n"
    s += f"\\draw[otMuted,line width=0.6pt] ({x0},-0.08) -- ({x0},1.13);\n"
    s += (f"\\node[legO,anchor=south east,align=right] at ({x0 - 0.08},1.12) {{fer : $\\Delta U \\approx -147$ kJ\\\\"
          "($850 \\to 23\\ ^\\circ$C)};\n")
    s += (f"\\node[legV,anchor=north west,align=left] at ({x0 + 0.08},-0.1) {{eau : $\\Delta U \\approx +147$ kJ\\\\"
          "($16 \\to 23\\ ^\\circ$C)};\n")
    s += (f"\\node[legV,anchor=north,align=center] at ({x0},-1.0) {{même énergie, mais l’eau, de capacité\\\\"
          "thermique près de $120$ fois plus grande,\\\\ne gagne que $7\\ ^\\circ$C : $\\theta_{\\mathrm{f}} \\approx 23\\ ^\\circ$C};\n")
    return fig(s)


FIGURES["c5_enonce"] = c5_enonce()
FIGURES["c5_corrige"] = c5_corrige()

# ====================================================================== épreuve : la casserole oubliée sur le feu
POINTS["ex"] = {"m_e": 2.0, "th0": 12, "m_c": 0.600, "c_c": 500, "Pe": 1800, "eta": 0.70, "Lv": 2257e3,
                "duree_eb": 600, "m_reste": 1.67, "th_fin": 40}
_e = POINTS["ex"]
_e["C"] = _e["m_e"] * C_EAU + _e["m_c"] * _e["c_c"]
_e["Q"] = _e["C"] * (100 - _e["th0"])
_e["Pu"] = _e["eta"] * _e["Pe"]
_e["dt"] = _e["Q"] / _e["Pu"]
_e["m_vap"] = _e["Pu"] * _e["duree_eb"] / _e["Lv"]
_e["Q7"] = (_e["m_reste"] * C_EAU + _e["m_c"] * _e["c_c"]) * (_e["th_fin"] - 100)


def scene(corrige=False):
    s = "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (0,0) rectangle (3.4,0.35);\n"
    s += "\\fill[eau] (0.48,0.46) rectangle (2.92,1.45);\n\\draw[otNavy!45,line width=0.5pt] (0.48,1.45) -- (2.92,1.45);\n"
    s += "\\draw[otInk!75,line width=1.6pt] (0.4,1.85) -- (0.4,0.38) -- (3.0,0.38) -- (3.0,1.85);\n"
    s += "\\draw[otInk!75,line width=2.6pt,line cap=round] (3.05,1.62) -- (4.1,1.78);\n"
    if not corrige:
        s += "\\node[legN] at (1.7,0.95) {eau : $2{,}0$ L\\\\à $12\\ ^\\circ$C};\n"
        s += "\\node[leg,anchor=south west,align=left] at (3.15,1.9) {casserole en inox :\\\\$600$ g};\n"
        s += "\\node[leg,anchor=north] at (1.7,-0.12) {plaque électrique : $1\\,800$ W,\\\\rendement $70\\ \\%$};\n"
        return fig(s)
    s += "\\node[legN] at (2.05,0.95) {eau};\n"
    s += f"\\draw[{GUIDE_V}] (0.22,0.37) rectangle (4.3,2.05);\n"
    s += "\\draw[recu] (0.95,0.12) -- (0.95,0.95);\n\\node[legV,anchor=west] at (1.02,0.70) {$Q$};\n"
    s += "\\draw[vecN] (-0.95,0.17) -- (-0.04,0.17);\n\\node[legN,anchor=south] at (-0.5,0.25) {$W_{\\mathrm{e}}$};\n"
    s += ("\\node[legV,anchor=south,align=center] at (2.2,2.1) {système \\{eau + casserole\\} :\\\\"
          "transfert thermique reçu, $Q > 0$};\n")
    s += "\\node[legN,anchor=north,align=center] at (1.5,-0.12) {la résistance de la plaque reçoit\\\\le travail électrique $W_{\\mathrm{e}}$};\n"
    return fig(s)


def x4_corrige():
    k = 0.0058
    qe = _e["m_e"] * C_EAU * (100 - _e["th0"]) / 1e3
    qc = _e["m_c"] * _e["c_c"] * (100 - _e["th0"]) / 1e3
    POINTS["ex"].update({"k4": k, "qe": qe, "qc": qc})
    s = f"\\fill[otNavy!55] (0,1.05) rectangle ({f(qe * k)},1.35);\n"
    s += f"\\fill[otOrange!60] (0,0.3) rectangle ({f(qc * k)},0.6);\n"
    s += f"\\fill[otGreen!55] (0,-0.45) rectangle ({f((qe + qc) * k)},-0.15);\n"
    s += "\\node[legN,anchor=south west] at (0,1.37) {eau : $2{,}0 \\times 4\\,180 \\times 88 = 735{,}7$ kJ};\n"
    s += "\\node[legO,anchor=west] at (0.25,0.45) {casserole : $0{,}600 \\times 500 \\times 88 = 26{,}4$ kJ};\n"
    s += "\\node[legV,anchor=north west] at (0,-0.5) {total : $Q = \\Delta U \\approx 762$ kJ (barres à l’échelle)};\n"
    return fig(s)


def x5_corrige():
    s = "\\node[boite,minimum width=3.0cm] (p) at (0,0) {plaque : $1\\,800$ W\\\\électriques};\n"
    s += "\\node[boiteV,minimum width=2.8cm] (u) at (-1.65,-2.0) {eau + casserole :\\\\$1\\,260$ W ($70\\ \\%$)};\n"
    s += "\\node[boiteO,minimum width=2.4cm] (l) at (1.75,-2.0) {pertes :\\\\$540$ W};\n"
    s += "\\draw[recu] (-0.5,-0.52) -- (-1.3,-1.45);\n\\draw[cede] (0.5,-0.52) -- (1.4,-1.45);\n"
    s += ("\\node[legV,anchor=north] at (0,-2.75) {$\\Delta t = \\dfrac{762 \\times 10^{3}}{1\\,260} \\approx 605$ s"
          " $\\approx 10{,}1$ min};\n")
    return fig(s)


def x6_corrige():
    t1 = _e["dt"] / 60
    t2 = t1 + _e["duree_eb"] / 60
    POINTS["ex"].update({"t1": t1, "t2": t2})
    corps = f"\\addplot[{C_N}] coordinates {{(0,{_e['th0']}) ({t1:.3f},100)}};\n"
    corps += f"\\addplot[{C_V}] coordinates {{({t1:.3f},100) ({t2:.3f},100)}};\n"
    corps += f"\\draw[{GUIDE_G}] (axis cs:{t1:.3f},0) -- (axis cs:{t1:.3f},100);\n"
    corps += "\\node[legN,anchor=south west,align=left] at (axis cs:10.7,12) {fin du chauffage :\\\\$t = 10{,}1$ min};\n"
    corps += f"\\node[legV,anchor=north,align=center] at (axis cs:{t1 + 6.3:.3f},94) {{ébullition :\\\\$10$ min, $335$ g\\\\d’eau vaporisés}};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=24, ymin=0, ymax=115, grid=none, "
                   "xtick={0,5,...,20}, ytick={0,20,...,100}, xlabel={$t$ (min)}, ylabel={$\\theta$ ($^\\circ$C)}", corps))


def x7_corrige():
    s = "\\node[boite,minimum width=3.4cm,minimum height=1.0cm] (s) at (0,0) {eau ($1{,}67$ kg) + casserole\\\\$100 \\to 40\\ ^\\circ$C};\n"
    s += "\\node[boite,draw=otMuted,fill=otRule!25,minimum width=2.4cm] (a) at (0,-2.0) {air de la cuisine};\n"
    s += "\\draw[cede] (s.south) -- (a.north);\n"
    s += "\\node[legO,anchor=west] at (0.12,-1.0) {énergie cédée : $Q < 0$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-2.55) {$Q = \\Delta U = 7\\,281 \\times (40 - 100)$\\\\"
          "$\\approx -4{,}37 \\times 10^{5}$ J};\n")
    return fig(s)


FIGURES["ex_enonce"] = scene(False)
FIGURES["x2_corrige"] = scene(True)
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()

for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
