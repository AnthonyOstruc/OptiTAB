# -*- coding: utf-8 -*-
r"""Figures du quiz « Modèle du gaz parfait » (physique-chimie Terminale, notion 449).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, mol, vit, paroi) ; ajouts : vecO, vecN
(forces pressantes, une couleur par force), cote, pt, boite (états d'un gaz).
Molécules en bleu marine, vitesses en orange (comme le cours) ; dans les corrigés, ce que l'élève trouve est en vert.
Les grandeurs utiles sont CALCULÉES (forces à l'échelle, barres de températures en kelvins, cube de 7,0 m³ et
bouteille à la même échelle, graphiques tracés depuis pV = nRT) ; valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import pi
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig449_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}},
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  fleche/.style={otMuted,line width=0.7pt,-{Stealth[length=1.8mm]}},
  pt/.style={circle,fill=otInk,inner sep=1.1pt},
  boite/.style={draw=otInk!55,line width=0.6pt,rounded corners=3pt,fill=white,inner sep=4pt,align=left,
                font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
}
"""
FIGURES = {}
POINTS = {}
R = 8.314
molecules = _c.molecules
axe, tikz, AXES_GAUCHE = _c.axe, _c.tikz, _c.AXES_GAUCHE
C_N, C_O, C_V, GUIDE_V, GUIDE_G = _c.C_N, _c.C_O, _c.C_V, _c.GUIDE_V, _c.GUIDE_G


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def P(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def boite(x0, y0, w=2.4, h=1.8):
    return (f"\\fill[otNavy!5] {P(x0, y0)} rectangle {P(x0 + w, y0 + h)};\n"
            f"\\draw[paroi] {P(x0, y0)} rectangle {P(x0 + w, y0 + h)};\n")


def mols(liste, L, ox=0.0, oy=0.0):
    """Molécules (x, y, angle) avec une flèche vitesse de longueur L (cm), dans une boîte d'origine (ox, oy)."""
    from math import cos, radians, sin
    return molecules([(x, y, L * cos(radians(a)), L * sin(radians(a))) for x, y, a in liste], ox=ox, oy=oy)


# ====================================================================== a1 : masse volumique (deux boîtes)
MOL10 = [(0.35, 0.45, 35), (0.85, 0.35, 60), (1.35, 0.55, 300), (1.85, 0.40, 20), (2.10, 0.95, 70),
         (0.40, 1.35, 250), (0.90, 1.00, 100), (1.40, 1.40, 30), (1.75, 1.00, 240), (2.05, 1.50, 200)]
MOL5 = [MOL10[i] for i in (0, 2, 4, 5, 7)]
POINTS["a1"] = {"nA": len(MOL5), "nB": len(MOL10)}


def a1(corrige=False):
    s = boite(0, 0) + boite(3.0, 0)
    s += mols(MOL5, 0.42) + mols(MOL10, 0.42, ox=3.0)
    s += "\\node[leg,anchor=north] at (1.2,-0.12) {boîte A};\n\\node[leg,anchor=north] at (4.2,-0.12) {boîte B};\n"
    s += "\\node[legG,anchor=south] at (2.7,1.95) {même gaz, même température, même volume};\n"
    if corrige:
        s += ("\\node[legV,anchor=north,align=center] at (2.7,-0.6) {B : deux fois plus de molécules\\\\dans le même volume,"
              " donc deux fois\\\\plus de masse : $\\rho_{\\mathrm{B}} = 2\\,\\rho_{\\mathrm{A}}$};\n")
    return fig(s)


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)

# ====================================================================== a3 : flacon chauffé (corrigé)
MOL6 = [(0.45, 0.50, 30), (1.20, 0.35, 160), (1.90, 0.55, 70), (0.50, 1.35, 300), (1.25, 1.15, 60), (1.95, 1.40, 240)]
POINTS["a3"] = {"L_froid": 0.33, "L_chaud": 0.55}


def a3_corrige():
    p = POINTS["a3"]
    s = boite(0, 0) + boite(3.0, 0)
    s += mols(MOL6, p["L_froid"]) + mols(MOL6, p["L_chaud"], ox=3.0)
    s += "\\node[leg,anchor=base] at (1.2,-0.42) {avant};\n\\node[leg,anchor=base] at (4.2,-0.42) {au soleil};\n"
    s += "\\node[legO,anchor=south] at (2.7,1.95) {flèches : vitesses des molécules};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.7,-0.6) {mêmes molécules, même volume,\\\\mais plus rapides :"
          " chocs plus\\\\fréquents et plus violents, $p$ augmente};\n")
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

# ====================================================================== a4 : bocal de confiture
POINTS["a4"] = {"d": 0.080, "p_ext": 101300.0, "p_int": 70000.0, "k": 0.0025, "lid": (0.0, 2.51)}


def a4(corrige=False):
    p = POINTS["a4"]
    S = pi * (p["d"] / 2) ** 2
    Fe, Fi = p["p_ext"] * S, p["p_int"] * S
    s = "\\fill[otRed!22] (-1.5,0) rectangle (1.5,1.0);\n\\fill[otNavy!5] (-1.5,1.0) rectangle (1.5,2.4);\n"
    s += "\\draw[paroi,rounded corners=5pt] (-1.5,2.4) -- (-1.5,0) -- (1.5,0) -- (1.5,2.4);\n"
    s += "\\filldraw[fill=otMuted!35,draw=otInk!70,line width=0.7pt] (-1.58,2.4) rectangle (1.58,2.62);\n"
    s += "\\node[leg] at (0,0.5) {confiture};\n"
    s += "\\node[leg,anchor=west,align=left] at (1.75,1.9) {air extérieur :\\\\$p_{\\mathrm{ext}} = 1\\,013$ hPa};\n"
    if not corrige:
        s += "\\node[leg,align=center] at (0,1.7) {air enfermé :\\\\$p_{\\mathrm{int}} = 700$ hPa};\n"
        s += "\\draw[cote] (-1.5,2.95) -- (1.5,2.95);\n\\node[leg,anchor=south] at (0,3.0) {$8{,}0$ cm};\n"
        return fig(s)
    x, y = p["lid"]
    le, li = p["k"] * Fe, p["k"] * Fi
    POINTS["a4"].update({"Fe": Fe, "Fi": Fi, "le": round(le, 3), "li": round(li, 3)})
    s += "\\node[leg,align=center] at (-0.78,1.75) {air :\\\\$700$ hPa};\n"
    s += f"\\draw[vecO] {P(x, y)} -- {P(x, y - le)};\n"
    s += f"\\draw[vecN] {P(x, y)} -- {P(x, y + li)};\n"
    s += f"\\node[pt] at {P(x, y)} {{}};\n"
    s += "\\node[legO,anchor=west,align=left] at (0.12,1.75) {$\\vec{F}_{\\mathrm{ext}}$\\\\$509$ N};\n"
    s += f"\\node[legN,anchor=west] at {P(0.14, y + li - 0.12)} {{$\\vec{{F}}_{{\\mathrm{{int}}}}$ : $352$ N}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (1.0,-0.15) {forces à l’échelle, appliquées\\\\au centre du couvercle ;"
          " résultante :\\\\$509 - 352 \\approx 157$ N, vers le bas};\n")
    return fig(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

# ====================================================================== a5 : 27 °C -> 54 °C (corrigé)
POINTS["a5"] = {"k": 0.012, "T0": 273.15, "T1": 300.15, "T2": 327.15}


def a5_corrige():
    p = POINTS["a5"]
    k, T0 = p["k"], p["T0"]
    s = "\\draw[otMuted,line width=0.6pt] (0,0.1) -- (0,1.6);\n"
    for y, T, txt in ((1.0, p["T1"], "$300$ K, soit $27\\ ^\\circ$C"), (0.3, p["T2"], "$327$ K, soit $54\\ ^\\circ$C")):
        s += f"\\fill[otNavy!22] (0,{f(y)}) rectangle {P(T0 * k, y + 0.45)};\n"
        s += f"\\fill[otOrange!55] {P(T0 * k, y)} rectangle {P(T * k, y + 0.45)};\n"
        s += f"\\draw[otInk!55,line width=0.4pt] (0,{f(y)}) rectangle {P(T * k, y + 0.45)};\n"
        s += f"\\node[leg,anchor=west] at {P(T * k + 0.08, y + 0.225)} {{{txt}}};\n"
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt] {P(T0 * k, 0.12)} -- {P(T0 * k, 1.62)};\n"
    s += f"\\node[legG,anchor=south] at {P(T0 * k, 1.64)} {{$0\\ ^\\circ$C}};\n"
    s += "\\node[legG,anchor=south] at (0,1.64) {$0$ K};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.6,-0.1) {la partie orange double (de $27$ à $54$),\\\\"
          "mais la barre entière, $T$,\\\\n’est multipliée que par $1{,}09$\\\\(barres à l’échelle)};\n")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ====================================================================== b1 : isotherme p(V)
POINTS["b1"] = {"pV": 6.0, "V1": 2.0, "V2": 6.0}


def b1(corrige=False):
    p = POINTS["b1"]
    pv, V1, V2 = p["pV"], p["V1"], p["V2"]
    corps = f"\\addplot[{C_N}, domain=0.95:8.3, samples=160] {{{pv}/x}};\n"
    corps += f"\\draw[{GUIDE_G}] (axis cs:{V1},0) -- (axis cs:{V1},{pv / V1}) -- (axis cs:0,{pv / V1});\n"
    corps += f"\\fill[otNavy] (axis cs:{V1},{pv / V1}) circle (2.1pt);\n"
    corps += f"\\node[legN,anchor=south west] at (axis cs:{V1 + 0.15},{pv / V1 + 0.12}) {{$2{{,}}0$ L ; $3{{,}}0$ bar}};\n"
    corps += "\\node[legG,anchor=north east,align=right] at (axis cs:8.6,6.5) {même quantité d’air,\\\\température constante};\n"
    if corrige:
        corps += f"\\draw[{GUIDE_V}] (axis cs:{V2},0) -- (axis cs:{V2},{pv / V2}) -- (axis cs:0,{pv / V2});\n"
        corps += f"\\fill[otGreenDark] (axis cs:{V2},{pv / V2}) circle (2.3pt);\n"
        corps += ("\\node[legV,anchor=south west,align=left] at (axis cs:4.7,1.7) "
                  "{$6{,}0$ L ; $1{,}0$ bar :\\\\$p\\,V = 6{,}0$ bar$\\cdot$L};\n")
    # sans quadrillage : les pointillés de lecture suffisent et aucune étiquette ne coupe un trait
    return tikz(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=8.6, ymin=0, ymax=6.6, grid=none, "
                    "xtick={0,1,...,8}, ytick={0,1,...,6}, xlabel={$V$ (L)}, ylabel={$p$ (bar)}", corps))


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)

# ====================================================================== b3 : p en fonction de θ (°C), récipient rigide
POINTS["b3"] = {"p0": 1.0, "zero": -273.15}
_AXES_THETA = (r"axis x line=bottom, axis y line=middle, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=3pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(axis cs:0,1.75)},anchor=south,font=\normalsize,text=otMuted}, "
               r"xmin=-300, xmax=125, ymin=0, ymax=1.7, xtick={-200,-100,0,100}, ytick=\empty, grid=none, "
               r"xlabel={$\theta$ (°C)}, ylabel={$p$}, ")


def b3(cas, corrige=False):
    p0 = POINTS["b3"]["p0"]
    taille = "width=6.2cm, height=4.0cm, " if corrige else "width=4.9cm, height=3.3cm, "
    if cas == "a":
        corps = f"\\addplot[{C_N}, domain=0:115, samples=2] {{x/100}};\n"
    elif cas == "b":
        corps = f"\\addplot[{C_N}, domain=-60:115, samples=2] {{{p0}*(1+x/273.15)}};\n"
    elif cas == "c":
        corps = f"\\addplot[{C_N}, domain=-60:115, samples=100] {{{p0}*273.15/(x+273.15)}};\n"
    else:
        corps = f"\\addplot[{C_N}, domain=-60:115, samples=2] {{{p0}}};\n"
    if corrige:
        corps += f"\\draw[{GUIDE_V}] (axis cs:-273.15,0) -- (axis cs:-60,{p0 * (1 - 60 / 273.15):.4f});\n"
        corps += "\\fill[otGreenDark] (axis cs:-273.15,0) circle (2.3pt);\n"
        corps += f"\\fill[otNavy] (axis cs:0,{p0}) circle (2.1pt);\n"
        corps += ("\\node[legV,anchor=south west,align=left] at (axis cs:-290,0.95) "
                  "{$p = 0$ à $-273\\ ^\\circ$C,\\\\soit $T = 0$ K};\n")
        corps += "\\node[legN,anchor=north west,align=left] at (axis cs:8,0.9) {à $0\\ ^\\circ$C :\\\\$p \\neq 0$};\n"
    return tikz(axe(_AXES_THETA + taille.rstrip(", "), corps))


for _c_ in "abcd":
    FIGURES[f"b3_{_c_}"] = b3(_c_)
FIGURES["b3_corrige"] = b3("b", True)

# ====================================================================== b4 : sachet de chips (deux états)
POINTS["b4"] = {"p1": 1013.0, "V1": 1.2, "T1": 298.15, "p2": 800.0, "T2": 295.15}


def b4(corrige=False):
    s = ("\\node[boite,anchor=north west] (e1) at (0,0) {état 1 : au sol\\\\$p_1 = 1\\,013$ hPa\\\\"
         "$V_1 = 1{,}2$ L\\\\$\\theta_1 = 25\\ ^\\circ$C};\n")
    v2 = "\\textcolor{otGreenDark}{$V_2 \\approx 1{,}50$ L}" if corrige else "$V_2$ ?"
    s += ("\\node[boite,anchor=north west] (e2) at (4.3,0) {état 2 : en vol\\\\$p_2 = 800$ hPa\\\\"
          + v2 + "\\\\$\\theta_2 = 22\\ ^\\circ$C};\n")
    s += "\\draw[fleche] (e1.east) -- (e2.west) node[midway,above,legG] {même $n$};\n"
    if corrige:
        s += ("\\node[legV,anchor=north,align=center] at (3.3,-2.05) {$V_2 = V_1 \\times \\dfrac{p_1}{p_2} \\times \\dfrac{T_2}{T_1}$\\\\"
              "$= 1{,}2 \\times \\dfrac{1\\,013}{800} \\times \\dfrac{295{,}15}{298{,}15}$};\n")
    return fig(s)


FIGURES["b4_enonce"] = b4(False)
FIGURES["b4_corrige"] = b4(True)

# ====================================================================== b5 : masse molaire d'un gaz par pesée
POINTS["b5"] = {"m_vide": 85.212, "m_plein": 85.662, "V": 2.5e-4, "p": 101300.0, "T": 298.15, "k": 0.11,
                "gaz": [("He", 4.0, 0.3), ("N_2", 28.0, 0.3), ("O_2", 32.0, 0.72), ("Ar", 39.9, 0.72), ("CO_2", 44.0, 0.3)]}


def _balance(x0, masse, plein):
    s = f"\\filldraw[fill=otRule!70,draw=otInk!60,line width=0.6pt,rounded corners=2pt] {P(x0 - 1.1, 0)} rectangle {P(x0 + 1.1, 0.85)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] {P(x0 - 0.8, 0.2)} rectangle {P(x0 + 0.8, 0.62)};\n"
    s += f"\\node[leg] at {P(x0, 0.41)} {{${masse}$ g}};\n"
    s += f"\\fill[otInk!45] {P(x0 - 0.85, 0.85)} rectangle {P(x0 + 0.85, 0.95)};\n"
    remplissage = "otOrange!18" if plein else "white"
    s += f"\\filldraw[fill={remplissage},draw=otInk!70,line width=0.7pt] {P(x0, 1.47)} circle (0.5);\n"
    s += f"\\filldraw[fill={remplissage},draw=otInk!70,line width=0.7pt] {P(x0 - 0.11, 1.93)} rectangle {P(x0 + 0.11, 2.35)};\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!70] {P(x0 - 0.2, 2.35)} rectangle {P(x0 + 0.2, 2.47)};\n"
    s += f"\\fill[otInk!45] {P(x0 - 0.3, 0.95)} rectangle {P(x0 + 0.3, 1.0)};\n"
    return s


def b5(corrige=False):
    p = POINTS["b5"]
    if not corrige:
        s = _balance(1.1, "85{,}212", False) + _balance(4.0, "85{,}662", True)
        s += "\\node[leg,anchor=north,align=center] at (1.1,-0.12) {flacon vidé\\\\de son air};\n"
        s += "\\node[leg,anchor=north,align=center] at (4.0,-0.12) {flacon rempli\\\\du gaz étudié};\n"
        s += ("\\node[legG,anchor=north,align=center] at (2.55,-0.95) {$V = 250$ mL ; $\\theta = 25\\ ^\\circ$C ;\\\\"
              "$p = 1{,}013 \\times 10^{5}$ Pa};\n")
        return fig(s)
    k = p["k"]
    M = (p["m_plein"] - p["m_vide"]) * R * p["T"] / (p["p"] * p["V"])
    POINTS["b5"]["M"] = M
    s = "\\draw[otInk!60,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (5.75,0);\n"
    s += "\\node[legG,anchor=north] at (2.9,-0.5) {masse molaire $M$ (g/mol)};\n"
    for v in range(0, 51, 10):
        s += f"\\draw[otInk!60,line width=0.5pt] {P(v * k, 0)} -- {P(v * k, -0.08)};\n\\node[legG,anchor=north] at {P(v * k, -0.1)} {{${v}$}};\n"
    for nom, m, h in p["gaz"]:
        s += f"\\draw[otNavy,line width=0.9pt] {P(m * k, 0)} -- {P(m * k, 0.16)};\n"
        s += f"\\node[legN,anchor=south] at {P(m * k, h)} {{$\\mathrm{{{nom}}}$}};\n"
    s += f"\\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2mm]}}] {P(M * k, 1.7)} -- {P(M * k, 0.72)};\n"
    s += f"\\node[legV,anchor=south] at {P(M * k - 0.6, 1.72)} {{mesure : $M \\approx 44{{,}}0$ g/mol}};\n"
    s += "\\node[legV,anchor=north] at (2.9,-0.95) {le gaz est du dioxyde de carbone, $\\mathrm{CO_2}$};\n"
    return fig(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)

# ====================================================================== c1 : faible et très haute pression (corrigé)
MOL_BAS = [(0.5, 0.5, 30), (1.7, 0.45, 150), (0.8, 1.3, 300), (1.9, 1.35, 210)]


def c1_corrige():
    s = boite(0, 0) + boite(3.6, 0)
    s += mols(MOL_BAS, 0.42)
    serrees = []
    for j in range(5):
        for i in range(6):
            x = 0.27 + i * 0.38 + (0.19 if j % 2 else 0)
            if x < 2.25:
                serrees.append((x, 0.25 + j * 0.33, 0, 0))
    s += "".join(f"\\node[mol] at {P(x + 3.6, y)} {{}};\n" for x, y, _, _ in serrees)
    s += "\\node[leg,anchor=north,align=center] at (1.2,-0.12) {faible pression};\n"
    s += "\\node[leg,anchor=north,align=center] at (4.8,-0.12) {très haute pression};\n"
    s += ("\\node[legV,anchor=north,align=center] at (3.0,-0.6) {serrées, les molécules occupent\\\\"
          "une part notable du volume et\\\\interagissent : le modèle du gaz\\\\parfait ne s’applique plus};\n")
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

# ====================================================================== c3 : réservoir de dihydrogène à 700 bar
POINTS["c3"] = {"p": 7.0e7, "V": 0.100, "T": 288.15, "m": 4.0, "M": 2.016e-3, "k": 0.8}


def c3(corrige=False):
    p = POINTS["c3"]
    if not corrige:
        s = "\\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.9pt,rounded corners=0.42cm] (0,0) rectangle (4.2,0.9);\n"
        s += "\\filldraw[fill=otInk!55,draw=otInk!70,line width=0.6pt] (4.2,0.33) rectangle (4.5,0.57);\n"
        s += "\\node[legN] at (2.1,0.45) {dihydrogène : $4{,}0$ kg};\n"
        s += "\\node[leg,anchor=south] at (2.1,1.0) {réservoir rigide de $100$ L};\n"
        s += "\\node[leg,anchor=north] at (2.1,-0.1) {$p = 700$ bar ; $\\theta = 15\\ ^\\circ$C};\n"
        return fig(s)
    k = p["k"]
    m_gp = p["p"] * p["V"] / (R * p["T"]) * p["M"]
    POINTS["c3"]["m_gp"] = m_gp
    s = f"\\fill[otOrange!45] (0,0.9) rectangle {P(m_gp * k, 1.35)};\n"
    s += f"\\fill[otNavy!35] (0,0) rectangle {P(p['m'] * k, 0.45)};\n"
    s += "\\node[legO,anchor=south west] at (0,1.37) {modèle du gaz parfait : $5{,}9$ kg};\n"
    s += "\\node[legN,anchor=south west] at (0,0.47) {masse réelle : $4{,}0$ kg};\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,-0.1) -- (0,1.9);\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.4,-0.2) {à mêmes $p$, $V$ et $T$ : $Z = \\dfrac{5{,}9}{4{,}0} \\approx 1{,}47$ ;\\\\"
          "le modèle surestime la masse de $47~\\%$};\n")
    return fig(s)


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)

# ====================================================================== c5 : bouteille de propane et cube de gaz (corrigé)
POINTS["c5"] = {"m": 13.0, "M": 44.1e-3, "T": 288.15, "p": 101300.0, "ech": 1.2, "h_b": 0.58, "d_b": 0.30}


def c5_corrige():
    p = POINTS["c5"]
    V = p["m"] / p["M"] * R * p["T"] / p["p"]
    a = V ** (1 / 3)
    e = p["ech"]
    A = a * e
    dx = dy = 0.5 * A * 0.7071
    POINTS["c5"].update({"V": V, "a": a, "A": A})
    s = ""
    # faces visibles (cube vu de face, en perspective cavalière à 45°, coefficient 0,5)
    s += f"\\fill[otGreen!10] (0,0) rectangle {P(A, A)};\n"
    s += f"\\fill[otGreen!18] (0,{f(A)}) -- {P(dx, A + dy)} -- {P(A + dx, A + dy)} -- {P(A, A)} -- cycle;\n"
    s += f"\\fill[otGreen!26] ({f(A)},0) -- {P(A + dx, dy)} -- {P(A + dx, A + dy)} -- {P(A, A)} -- cycle;\n"
    # arêtes cachées (issues du sommet arrière en bas à gauche) en pointillés
    s += (f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] {P(dx, dy)} -- (0,0) "
          f"{P(dx, dy)} -- {P(A + dx, dy)} {P(dx, dy)} -- {P(dx, A + dy)};\n")
    # arêtes visibles
    s += (f"\\draw[otGreenDark,line width=0.8pt] (0,0) rectangle {P(A, A)} (0,{f(A)}) -- {P(dx, A + dy)} -- {P(A + dx, A + dy)} -- {P(A, A)} "
          f"({f(A)},0) -- {P(A + dx, dy)} -- {P(A + dx, A + dy)};\n")
    # bouteille de propane, à la même échelle, posée au même niveau
    hb, rb = p["h_b"] * e, p["d_b"] * e / 2
    xb = A + dx + 0.5 + rb
    s += f"\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt,rounded corners=2.5pt] {P(xb - rb, 0)} rectangle {P(xb + rb, hb * 0.86)};\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.5pt] {P(xb - rb * 0.55, hb * 0.86)} rectangle {P(xb + rb * 0.55, hb)};\n"
    s += f"\\node[leg,anchor=south west,align=left] at {P(xb + rb + 0.1, 0.0)} {{$13$ kg de\\\\propane\\\\liquide :\\\\$25{{,}}5$ L}};\n"
    s += f"\\node[legV,anchor=south] at {P(A / 2 + dx / 2, A + dy + 0.05)} {{gazeux : $7{{,}}0\\ \\mathrm{{m^3}}$}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at {P((xb + rb) / 2 + 0.3, -0.12)} "
          "{à la même échelle : cube\\\\de $1{,}9$ m de côté, environ\\\\$270$ fois le volume du liquide};\n")
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ====================================================================== épreuve : les ballons de la fête
POINTS["ex"] = {"Vb": 0.020, "pb": 1.5e7, "T": 293.15, "V1": 6.0e-3, "p1": 1.05e5, "T2": 318.15, "Z": 1.07}


def _bouteille(x0, haut=2.4, larg=0.9, contenu="He"):
    s = (f"\\filldraw[fill=otRule!45,draw=otInk!70,line width=0.9pt,rounded corners=0.3cm] {P(x0, 0)} rectangle "
         f"{P(x0 + larg, haut)};\n")
    s += f"\\filldraw[fill=otInk!50,draw=otInk!70,line width=0.6pt] {P(x0 + larg / 2 - 0.13, haut)} rectangle {P(x0 + larg / 2 + 0.13, haut + 0.25)};\n"
    if contenu:
        s += f"\\node[legN] at {P(x0 + larg / 2, haut * 0.5)} {{{contenu}}};\n"
    return s


def _ballon(x, y, rx=0.55, ry=0.68):
    s = f"\\filldraw[fill=otOrange!22,draw=otOrange!80!black,line width=0.7pt] {P(x, y)} ellipse ({f(rx)} and {f(ry)});\n"
    s += f"\\fill[otOrange!80!black] {P(x - 0.06, y - ry - 0.1)} -- {P(x + 0.06, y - ry - 0.1)} -- {P(x, y - ry + 0.01)} -- cycle;\n"
    return s


def ex_enonce():
    s = _bouteille(0)
    # manomètre à gauche du robinet ; tuyau vers le col (en bas) du ballon, sans croiser de texte
    s += "\\draw[otInk!70,line width=0.7pt] (0.32,2.55) -- (0.0,2.8);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (-0.17,2.95) circle (0.24);\n"
    s += "\\draw[otRed!80!black,line width=0.8pt] (-0.17,2.95) -- (-0.05,3.07);\n"
    s += ("\\draw[otInk!60,line width=1.3pt] (0.45,2.65) .. controls (0.45,3.45) and (2.1,3.35) .. (2.3,2.1)"
          " .. controls (2.45,1.25) and (3.4,1.15) .. (3.4,1.72);\n")
    s += _ballon(3.4, 2.5)
    s += "\\node[leg,anchor=north,align=center] at (0.45,-0.12) {bouteille rigide :\\\\$20$ L ; $150$ bar};\n"
    s += "\\node[leg,anchor=west,align=left] at (4.05,2.5) {ballon gonflé :\\\\$6{,}0$ L ;\\\\$1{,}05 \\times 10^{5}$ Pa};\n"
    s += "\\node[legG,anchor=north] at (2.6,-1.05) {température : $20\\ ^\\circ$C partout};\n"
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x5_corrige():
    p = POINTS["ex"]
    RT = R * p["T"]
    n0, nf, n1 = p["pb"] * p["Vb"] / RT, p["p1"] * p["Vb"] / RT, p["p1"] * p["V1"] / RT
    POINTS["ex"].update({"n0": n0, "nf": nf, "n1": n1, "N": int((n0 - nf) / n1)})
    s = _bouteille(0, 1.6, 0.6, "") + _bouteille(2.6, 1.6, 0.6, "")
    s += "\\node[leg,anchor=north,align=center] at (0.3,-0.12) {départ :\\\\$150$ bar\\\\$n_0 = 123{,}1$ mol};\n"
    s += "\\node[leg,anchor=north,align=center] at (2.9,-0.12) {fin :\\\\$1{,}05$ bar\\\\$n_f = 0{,}86$ mol};\n"
    s += "\\draw[fleche] (0.75,0.8) -- (2.45,0.8) node[midway,above,legG] {gonflage};\n"
    for i, x in enumerate((4.0, 4.65, 5.3)):
        s += _ballon(x, 1.25, 0.26, 0.33)
    s += "\\node[legV,anchor=north] at (4.65,0.55) {$472$ ballons};\n"
    s += "\\node[leg,anchor=south] at (4.65,1.7) {$0{,}258$ mol chacun};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.9,-1.45) {$\\dfrac{n_0 - n_f}{n_1} = \\dfrac{122{,}23}{0{,}2585} \\approx 472{,}9$\\\\"
          "donc $472$ ballons complets};\n")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    p = POINTS["ex"]
    p2 = 150 * p["T2"] / p["T"]
    POINTS["ex"]["p2"] = p2
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,0) -- (axis cs:{p['T']},150);\n"
    corps += f"\\draw[{C_V}] (axis cs:{p['T']},150) -- (axis cs:340,{150 * 340 / p['T']:.3f});\n"
    corps += f"\\draw[{GUIDE_G}] (axis cs:{p['T']},0) -- (axis cs:{p['T']},150) -- (axis cs:0,150);\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:{p['T2']},0) -- (axis cs:{p['T2']},{p2:.3f}) -- (axis cs:0,{p2:.3f});\n"
    corps += f"\\fill[otNavy] (axis cs:{p['T']},150) circle (2.1pt);\n"
    corps += f"\\fill[otGreenDark] (axis cs:{p['T2']},{p2:.3f}) circle (2.3pt);\n"
    corps += "\\node[legN,anchor=north west] at (axis cs:14,146) {$20\\ ^\\circ$C : $150$ bar};\n"
    corps += f"\\node[legV,anchor=south east] at (axis cs:300,{p2 + 5:.3f}) {{$45\\ ^\\circ$C : $163$ bar}};\n"
    return tikz(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=360, ymin=0, ymax=222, grid=none, "
                    "xtick={0,100,200,300}, ytick={0,50,...,200}, xlabel={$T$ (K)}, ylabel={$p$ (bar)}", corps),
                "\\node[legG,anchor=north] at ([yshift=-0.75cm]current axis.south) "
                "{$V$ et $n$ fixés : $p$ proportionnelle à $T$};\n")


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    p = POINTS["ex"]
    n0 = p["n0"]
    nr = n0 / p["Z"]
    Nr = int((nr - p["nf"]) / p["n1"])
    POINTS["ex"].update({"nr": nr, "Nr": Nr})
    k = 0.035
    s = f"\\fill[otOrange!45] (0,0.9) rectangle {P(n0 * k, 1.35)};\n"
    s += f"\\fill[otGreen!45] (0,0) rectangle {P(nr * k, 0.45)};\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,-0.1) -- (0,1.9);\n"
    s += "\\node[legO,anchor=south west] at (0,1.37) {gaz parfait : $123$ mol ($472$ ballons)};\n"
    s += "\\node[legV,anchor=south west] at (0,0.47) {réel, $Z \\approx 1{,}07$ : $115$ mol ($441$ ballons)};\n"
    s += "\\node[legG,anchor=north,align=center] at (2.2,-0.15) {hélium de la bouteille pleine\\\\(barres à l’échelle)};\n"
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
