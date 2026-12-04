# -*- coding: utf-8 -*-
r"""Figures du quiz « Transferts thermiques et bilans » (physique-chimie Terminale, notion 451).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, fl, ir, paroi, cote, guide) ;
ajouts : fleche (flèche neutre des énoncés), recu (vert), cede (orange).
Courbes de température CALCULÉES (loi de Newton), parois et profils de température calculés depuis R = e/(λS),
bilans radiatifs calculés ; valeurs dans POINTS, relues par verif_quiz.py. Énoncés sans vert.
"""
import importlib.util
from math import exp, log
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig451_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  fleche/.style={otMuted,line width=0.9pt,-{Stealth[length=2.2mm]}},
  recu/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.8mm]}},
  cede/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.8mm]}},
}
"""
FIGURES = {}
POINTS = {}
SIGMA = 5.67e-8

AXES_GAUCHE = (r"axis x line=bottom, axis y line=left, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")
C_N = r"otNavy,line width=1.3pt"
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


# ====================================================================== a1 : la doudoune (corrigé)
def a1_corrige():
    s = "\\fill[otRule!25] (0,0) rectangle (3.0,1.6);\n"
    for i in range(6):
        for j in range(3):
            x, y = 0.3 + 0.48 * i, 0.3 + 0.5 * j
            s += f"\\filldraw[fill=white,draw=otMuted!80,line width=0.4pt] {P(x, y)} ellipse (0.17 and 0.15);\n"
    for i in range(5):
        x = 0.54 + 0.48 * i
        s += (f"\\draw[otInk!45,line width=0.6pt] {P(x, 0.1)} .. controls {P(x + 0.12, 0.45)} and {P(x - 0.12, 0.65)} .. {P(x, 0.8)}"
              f" .. controls {P(x + 0.12, 0.95)} and {P(x - 0.12, 1.25)} .. {P(x, 1.5)};\n")
    s += "\\draw[paroi] (0,0) -- (0,1.6);\n\\draw[paroi] (3.0,0) -- (3.0,1.6);\n"
    s += "\\node[legN,anchor=east] at (-0.1,0.8) {corps\\\\$33\\ ^\\circ$C};\n"
    s += "\\node[legN,anchor=west] at (3.1,0.8) {air froid\\\\$0\\ ^\\circ$C};\n"
    s += "\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=2mm]}] (0,-0.3) -- (3.0,-0.3);\n"
    s += "\\node[legO,anchor=north] at (1.5,-0.38) {faible flux, par conduction};\n"
    s += "\\node[legG,anchor=south] at (1.5,1.65) {cellules d’air entre les plumes};\n"
    s += ("\\node[legV,anchor=north,align=center] at (1.5,-0.85) {l’air emprisonné ne circule pas (pas de\\\\"
          "convection) et, immobile, conduit très mal};\n")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

# ====================================================================== a3 : quatre parois de 1 m²
PAROIS = [("verre", 0.004, 1.0, "4 mm"), ("béton", 0.25, 1.75, "25 cm"), ("bois", 0.05, 0.15, "5 cm"),
          ("laine de verre", 0.08, 0.040, "8 cm")]
POINTS["a3"] = {nom: lam / e for nom, e, lam, _ in PAROIS}


def a3_corrige():
    k = 5.0  # cm de dessin par mètre d'épaisseur
    s = ""
    for i, (nom, e, lam, txt) in enumerate(PAROIS):
        xc = 0.75 + 1.65 * i
        w = max(e * k, 0.03)
        s += f"\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.5pt] {P(xc - w / 2, 0.3)} rectangle {P(xc + w / 2, 1.7)};\n"
        style = "legV" if nom == "verre" else "legN"
        flux = f"{lam / e:.1f}".replace(".0", "").replace(".", "{,}")
        nom_aff = "laine de\\\\verre" if nom == "laine de verre" else nom
        s += f"\\node[leg,anchor=north,align=center] at {P(xc, 0.2)} {{\\strut {nom_aff}\\\\{txt}}};\n"
        s += f"\\node[{style},anchor=south] at {P(xc, 1.78)} {{${flux}$ W/K}};\n"
    s += "\\node[legG,anchor=south] at (3.2,2.25) {flux par kelvin d’écart, pour $1\\ \\mathrm{m^2}$ : $\\lambda / e$};\n"
    s += "\\node[legV,anchor=north,align=center] at (3.2,-1.25) {la vitre, très mince, laisse passer\\\\le plus grand flux (épaisseurs à l’échelle)};\n"
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

# ====================================================================== a4 : une vitre simple
POINTS["a4"] = {"S": 1.5, "e": 0.004, "lam": 1.0, "T1": 9.0, "T2": 8.5}
POINTS["a4"]["R"] = POINTS["a4"]["e"] / (POINTS["a4"]["lam"] * POINTS["a4"]["S"])
POINTS["a4"]["phi"] = (POINTS["a4"]["T1"] - POINTS["a4"]["T2"]) / POINTS["a4"]["R"]


def a4(corrige=False):
    s = "\\fill[otNavy!10] (1.5,0) rectangle (1.75,2.2);\n\\draw[otInk!70,line width=0.7pt] (1.5,0) rectangle (1.75,2.2);\n"
    s += "\\node[legN,anchor=east,align=right] at (1.4,1.6) {face intérieure\\\\$9{,}0\\ ^\\circ$C};\n"
    s += "\\node[legN,anchor=west,align=left] at (1.85,1.6) {face extérieure\\\\$8{,}5\\ ^\\circ$C};\n"
    s += "\\node[legG,anchor=north] at (1.62,-0.1) {vitre : $S = 1{,}5\\ \\mathrm{m^2}$, $e = 4{,}0$ mm (épaisseur agrandie)};\n"
    if corrige:
        s += "\\draw[recu] (0.6,0.6) -- (2.65,0.6);\n"
        s += ("\\node[legV,anchor=north,align=center] at (1.62,-0.6) {$R_{\\mathrm{th}} = \\dfrac{0{,}004\\,0}{1{,}0 \\times 1{,}5}"
              " \\approx 2{,}67 \\times 10^{-3}$ K/W\\\\$\\Phi = \\dfrac{0{,}5}{2{,}67 \\times 10^{-3}} \\approx 188$ W};\n")
    return fig(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

# ====================================================================== a5 : un double vitrage
POINTS["a5"] = {"S": 1.5, "ev": 0.004, "ea": 0.016, "lv": 1.0, "la": 0.025, "T1": 18.0, "T2": 2.0}
_a = POINTS["a5"]
_a["Rv"] = _a["ev"] / (_a["lv"] * _a["S"])
_a["Ra"] = _a["ea"] / (_a["la"] * _a["S"])
_a["R"] = 2 * _a["Rv"] + _a["Ra"]
_a["phi"] = (_a["T1"] - _a["T2"]) / _a["R"]
_a["dTa"] = _a["Ra"] * _a["phi"]
_a["dTv"] = _a["Rv"] * _a["phi"]
K5 = 0.12  # cm de dessin par mm
X5 = [0.0, 4 * K5, 20 * K5, 24 * K5]


def a5(corrige=False):
    x0, x1, x2, x3 = X5
    s = ""
    for a, b in ((x0, x1), (x2, x3)):
        s += f"\\filldraw[fill=otNavy!10,draw=otInk!70,line width=0.6pt] {P(a, 0)} rectangle {P(b, 2.4)};\n"
        s += f"\\node[leg,anchor=south,align=center] at {P((a + b) / 2, 2.48)} {{verre\\\\4 mm}};\n"
    s += f"\\fill[otRule!20] {P(x1, 0)} rectangle {P(x2, 2.4)};\n"
    s += f"\\draw[otInk!50,line width=0.4pt] {P(x1, 0)} -- {P(x2, 0)};\n\\draw[otInk!50,line width=0.4pt] {P(x1, 2.4)} -- {P(x2, 2.4)};\n"
    s += "\\node[legN,anchor=east,align=right] at (-0.1,1.2) {face\\\\intérieure\\\\$18\\ ^\\circ$C};\n"
    s += f"\\node[legN,anchor=west,align=left] at {P(x3 + 0.1, 1.2)} {{face\\\\extérieure\\\\$2\\ ^\\circ$C}};\n"
    s += f"\\node[legG,anchor=north] at {P(x3 / 2, -0.1)} {{$S = 1{{,}}5\\ \\mathrm{{m^2}}$ (épaisseurs à l’échelle)}};\n"
    if not corrige:
        s += f"\\node[leg,align=center] at {P((x1 + x2) / 2, 1.2)} {{air\\\\immobile\\\\16 mm}};\n"
        return fig(s)
    y = lambda T: 0.35 + 0.1 * T  # noqa: E731
    Ta = _a["T1"] - _a["dTv"]
    Tb = Ta - _a["dTa"]
    pts = [(x0, _a["T1"]), (x1, Ta), (x2, Tb), (x3, _a["T2"])]
    POINTS["a5"]["profil"] = pts
    s += "\\draw[otGreenDark,line width=1.4pt] " + " -- ".join(P(x, y(T)) for x, T in pts) + ";\n"
    for x, T in pts:
        s += f"\\fill[otGreenDark] {P(x, y(T))} circle (1.7pt);\n"
    s += ("\\node[legV,anchor=north,align=center] at " + P(x3 / 2, -0.6) + " {même flux $\\Phi \\approx 37$ W dans les trois\\\\"
          "couches ; l’air porte $\\Delta T \\approx 15{,}8$ K,\\\\chaque vitre à peine $0{,}1$ K};\n")
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)

# ====================================================================== b1 : la constante de temps
def b1_corrige():
    t0, te, tau = 60, 20, 10
    yt = te + (t0 - te) * exp(-1)
    POINTS["b1"] = {"y_tau": yt}
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,{te}) -- (axis cs:62,{te});\n"
    corps += f"\\addplot[{C_N},domain=0:60,samples=100] {{{te}+{t0 - te}*exp(-x/{tau})}};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:{tau},0) -- (axis cs:{tau},{yt:.3f}) -- (axis cs:0,{yt:.3f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:{tau},{yt:.3f}) circle (2.2pt);\n"
    corps += f"\\node[legV,anchor=south west,align=left] at (axis cs:{tau + 2},{yt + 4:.3f}) {{à $t = \\tau$ : il reste\\\\$37\\ \\%$ de l’écart initial}};\n"
    corps += "\\node[legG,anchor=north] at (axis cs:44,18.5) {$5\\tau$ : équilibre presque atteint};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=62, ymin=0, ymax=68, grid=none, "
                   "xtick={10,50}, xticklabels={$\\tau$,$5\\tau$}, ytick={20,60}, yticklabels={$T_{\\mathrm{ext}}$,$T_0$}, "
                   "xlabel={$t$}, ylabel={$T$}", corps))


FIGURES["b1_corrige"] = b1_corrige()

# ====================================================================== b2 : la canette qui se réchauffe (choix)
CANETTE = {"T0": 5, "Te": 25, "tau": 12}
COURBES_B2 = {"b2_a": "5+0.5*x", "b2_b": "25-20*exp(-x/12)", "b2_c": "5+20*(x/60)^2", "b2_d": "5*exp(-x/20)"}
POINTS["b2"] = {"courbes": COURBES_B2, "bonne": "b2_b", **CANETTE}


def b2(nom, corrige=False):
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,25) -- (axis cs:62,25);\n"
    corps += f"\\addplot[{C_N},domain=0:60,samples=100] {{{COURBES_B2[nom]}}};\n"
    corps += "\\node[legG,anchor=south west] at (axis cs:2,25.5) {pièce : $25\\ ^\\circ$C};\n"
    if corrige:
        corps += f"\\draw[{GUIDE_V}] (axis cs:0,5) -- (axis cs:12,25);\n"
        corps += "\\draw[otGreenDark,line width=0.5pt] (axis cs:12,25) -- (axis cs:12,0);\n"
        corps += ("\\node[legV,anchor=north west,align=left] at (axis cs:13.5,15) {tangente à l’origine :\\\\"
                  "elle atteint $25\\ ^\\circ$C à $t = \\tau$};\n")
    return fig(axe(AXES_GAUCHE + "width=5.6cm, height=4.0cm, xmin=0, xmax=62, ymin=0, ymax=36, grid=none, "
                   "xtick={0,20,40,60}, ytick={0,10,20,30}, xlabel={$t$ (min)}, ylabel={$\\theta$ ($^\\circ$C)}", corps))


for _n in COURBES_B2:
    FIGURES[_n] = b2(_n)
FIGURES["b2_corrige"] = b2("b2_b", corrige=True)

# ====================================================================== b4 : la bouillotte
POINTS["b4"] = {"T0": 70, "Te": 18, "tau": 2.9, "t": 4.0}
_b = POINTS["b4"]
_b["T"] = _b["Te"] + (_b["T0"] - _b["Te"]) * exp(-_b["t"] / _b["tau"])


def b4_corrige():
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,18) -- (axis cs:10.4,18);\n"
    corps += f"\\addplot[{C_N},domain=0:10,samples=100] {{18+52*exp(-x/2.9)}};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:4,0) -- (axis cs:4,{_b['T']:.3f}) -- (axis cs:0,{_b['T']:.3f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:4,{_b['T']:.3f}) circle (2.2pt);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:4.3,{_b['T'] + 2:.3f}) {{$4{{,}}0$ h : $31{{,}}1\\ ^\\circ$C}};\n"
    corps += "\\node[legG,anchor=north east] at (axis cs:10,16.5) {chambre : $18\\ ^\\circ$C};\n"
    return fig(axe(AXES_GAUCHE + "width=6.0cm, height=4.2cm, xmin=0, xmax=10.4, ymin=0, ymax=78, grid=none, "
                   "xtick={0,2,...,10}, ytick={0,20,...,60}, xlabel={$t$ (h)}, ylabel={$\\theta$ ($^\\circ$C)}", corps))


FIGURES["b4_corrige"] = b4_corrige()

# ====================================================================== b5 : la barre d'aluminium
POINTS["b5"] = {"T0": 200, "Te": 20, "tau": 8.0, "T": 50}
_d = POINTS["b5"]
_d["t"] = _d["tau"] * log((_d["T0"] - _d["Te"]) / (_d["T"] - _d["Te"]))


def b5_corrige():
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,20) -- (axis cs:41,20);\n"
    corps += f"\\addplot[{C_N},domain=0:40,samples=100] {{20+180*exp(-x/8)}};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:0,50) -- (axis cs:{_d['t']:.3f},50) -- (axis cs:{_d['t']:.3f},0);\n"
    corps += f"\\fill[otGreenDark] (axis cs:{_d['t']:.3f},50) circle (2.2pt);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:{_d['t'] + 1:.3f},55) {{$50\\ ^\\circ$C à $14{{,}}3$ min}};\n"
    corps += "\\node[legG,anchor=south west] at (axis cs:1,23) {air : $20\\ ^\\circ$C};\n"
    return fig(axe(AXES_GAUCHE + "width=6.0cm, height=4.2cm, xmin=0, xmax=41, ymin=0, ymax=215, grid=none, "
                   "xtick={0,10,...,40}, ytick={0,50,...,200}, xlabel={$t$ (min)}, ylabel={$\\theta$ ($^\\circ$C)}", corps))


FIGURES["b5_corrige"] = b5_corrige()

# ====================================================================== c2 : neige et toundra
POINTS["c2"] = {"E": 500, "A_neige": 0.85, "A_toundra": 0.20}
_e = POINTS["c2"]
_e["abs_neige"] = (1 - _e["A_neige"]) * _e["E"]
_e["abs_toundra"] = (1 - _e["A_toundra"]) * _e["E"]


def c2_corrige():
    k = 0.005
    s = ""
    for xc, nom, absorbe, cote in ((1.6, "neige\\\\fraîche\\\\$A = 0{,}85$", _e["abs_neige"], "east"),
                                   (3.4, "toundra\\\\$A = 0{,}20$", _e["abs_toundra"], "west")):
        s += f"\\fill[otGreen!55] {P(xc - 0.45, 0)} rectangle {P(xc + 0.45, absorbe * k)};\n"
        s += f"\\fill[otRule!60] {P(xc - 0.45, absorbe * k)} rectangle {P(xc + 0.45, _e['E'] * k)};\n"
        s += f"\\draw[otInk!60,line width=0.5pt] {P(xc - 0.45, 0)} rectangle {P(xc + 0.45, _e['E'] * k)};\n"
        s += f"\\node[leg,anchor=north,align=center] at {P(xc, -0.1)} {{{nom}}};\n"
        xl = xc + 0.5 if cote == "west" else xc - 0.5
        s += f"\\node[legV,anchor={cote}] at {P(xl, absorbe * k / 2)} {{absorbé : ${absorbe:.0f}$}};\n"
        s += f"\\node[legG,anchor={cote}] at {P(xl, (absorbe + _e['E']) * k / 2)} {{réfléchi}};\n"
    s += "\\node[legG,anchor=south] at (2.5,2.6) {pour $500\\ \\mathrm{W\\cdot m^{-2}}$ reçus (barres à l’échelle)};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.5,-1.4) {$\\dfrac{400}{75} \\approx 5{,}3$ : la toundra\\\\"
          "absorbe environ $5$ fois plus};\n")
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


# ====================================================================== c4 : l'effet de serre
def c4_corrige():
    s = "\\fill[otOrange!25] (0,0) rectangle (6.2,0.3);\n\\draw[otOrange!70!black,line width=0.6pt] (0,0.3) -- (6.2,0.3);\n"
    s += "\\node[legG,anchor=east] at (-0.05,0.15) {sol};\n"
    s += "\\fill[otNavy!8] (0,1.7) rectangle (6.2,2.4);\n"
    s += "\\node[legN,anchor=east] at (6.1,2.05) {atmosphère};\n"
    s += "\\draw[otOrange!85!black,fl] (0.6,3.4) -- (1.3,0.35);\n"
    s += "\\node[legO,anchor=west,align=left] at (0.95,3.15) {visible du Soleil :\\\\traverse l’atmosphère};\n"
    s += "\\draw[ir] (1.95,0.35) -- (1.95,1.75);\n"
    s += "\\node[legR,anchor=west,align=left] at (2.1,1.0) {infrarouge\\\\du sol};\n"
    s += "\\draw[ir] (4.35,1.65) -- (4.35,0.35);\n"
    s += "\\node[legV,anchor=west,align=left] at (4.5,1.0) {renvoyé\\\\vers le sol};\n"
    s += "\\draw[ir] (5.95,2.45) -- (5.95,3.2);\n"
    s += "\\node[legR,anchor=south east] at (6.2,3.3) {vers l’espace};\n"
    s += ("\\node[legV,anchor=north,align=center] at (3.4,-0.1) {le sol reçoit le visible et l’infrarouge\\\\"
          "renvoyé par l’atmosphère : il est plus chaud};\n")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

# ====================================================================== c5 : la température de Mars
POINTS["c5"] = {"C": 586, "A": 0.25}
_m = POINTS["c5"]
_m["recu"] = _m["C"] / 4
_m["abs"] = (1 - _m["A"]) * _m["recu"]
_m["T"] = (_m["abs"] / SIGMA) ** 0.25


def c5_corrige():
    s = "\\fill[otOrange!25] (0,0) rectangle (6.2,0.35);\n\\draw[otOrange!70!black,line width=0.6pt] (0,0.35) -- (6.2,0.35);\n"
    s += "\\draw[otOrange!85!black,fl] (1.6,3.1) -- (2.5,0.4);\n"
    s += "\\node[legO,anchor=east,align=right] at (1.75,2.0) {reçu\\\\$\\dfrac{586}{4} = 146{,}5$};\n"
    s += "\\draw[otOrange!85!black,fl,dash pattern=on 3pt off 2pt] (2.7,0.4) -- (3.6,3.1);\n"
    s += "\\node[legO,anchor=west,align=left] at (3.65,2.4) {réfléchi\\\\$36{,}6$ ($25\\ \\%$)};\n"
    s += "\\draw[ir] (5.4,0.4) -- (5.4,3.1);\n"
    s += "\\node[legR,anchor=west,align=left] at (5.55,1.6) {émis\\\\$\\sigma T^4$};\n"
    s += "\\node[legV,anchor=north] at (2.6,-0.05) {absorbé par le sol : $109{,}9$};\n"
    s += "\\node[legG,anchor=south,align=center] at (3.1,3.3) {sol de Mars, moyenne sur toute la planète\\\\(puissances en $\\mathrm{W\\cdot m^{-2}}$)};\n"
    s += "\\node[legV,anchor=north] at (3.1,-0.6) {$\\sigma T^4 = 109{,}9$, d’où $T \\approx 210$ K ($-63\\ ^\\circ$C)};\n"
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ====================================================================== épreuve : une nuit au refuge
POINTS["ex"] = {"R": 2.5e-3, "C": 2.9e7, "Ti": 18.0, "Te": -10.0, "nuit_h": 9.0, "E": 600, "A": 0.85, "T_toit": -15.0}
_x = POINTS["ex"]
_x["phi"] = (_x["Ti"] - _x["Te"]) / _x["R"]
_x["tau"] = _x["R"] * _x["C"]
_x["T7"] = _x["Te"] + (_x["Ti"] - _x["Te"]) * exp(-_x["nuit_h"] * 3600 / _x["tau"])
_x["Qnuit"] = _x["C"] * (_x["T7"] - _x["Ti"])
_x["abs"] = (1 - _x["A"]) * _x["E"]
_x["M_toit"] = SIGMA * (_x["T_toit"] + 273.15) ** 4


def refuge(corrige=False):
    s = "\\draw[otInk!60,line width=0.8pt] (-0.1,0) -- (5.6,0);\n"
    s += "\\filldraw[fill=otOrange!7,draw=otInk!75,line width=1.6pt] (0.3,0) rectangle (4.4,1.9);\n"
    s += "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.9pt] (0.05,1.9) -- (2.35,3.0) -- (4.65,1.9) -- cycle;\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt] (0.6,0.02) rectangle (1.2,0.65);\n"
    s += "\\draw[otInk!70,line width=2.2pt] (0.9,0.65) -- (0.9,2.75);\n"
    s += "\\node[legG,anchor=north] at (0.9,-0.08) {poêle};\n"
    if not corrige:
        s += "\\node[legN] at (2.6,1.25) {intérieur : $18\\ ^\\circ$C};\n"
        s += "\\node[legN,anchor=west,align=left] at (4.55,0.75) {dehors :\\\\$-10\\ ^\\circ$C};\n"
        s += ("\\node[legG,anchor=north,align=center] at (2.6,-0.55) {parois : $R_{\\mathrm{th}} = 2{,}5 \\times 10^{-3}$ K/W ;\\\\"
              "capacité thermique : $C = 2{,}9 \\times 10^{7}$ J/K};\n")
        return fig(s)
    s += "\\draw[cede] (4.15,1.25) -- (5.0,1.25);\n\\node[legV,anchor=north west] at (4.5,1.15) {conduction};\n"
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.3,0.7) .. controls (1.6,0.9) and (1.5,1.4) .. (1.8,1.6);\n"
    s += "\\node[legV,anchor=west] at (1.9,1.6) {convection};\n"
    s += "\\draw[ir] (1.25,0.32) -- (1.75,0.32);\n\\node[legV,anchor=west] at (1.8,0.32) {rayonnement};\n"
    s += "\\node[legG,anchor=north,align=center] at (2.6,-0.55) {conduction à travers les murs, convection de l’air,\\\\rayonnement du poêle};\n"
    return fig(s)


def x2_corrige():
    k = 0.008
    xa, xe = _x["abs"] * k, _x["E"] * k
    s = f"\\fill[otGreen!55] (0,0.6) rectangle ({f(xa)},1.0);\n"
    s += f"\\fill[otRule!60] ({f(xa)},0.6) rectangle ({f(xe)},1.0);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0.6) rectangle ({f(xe)},1.0);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({f(xa)},0.6) -- ({f(xa)},1.0);\n"
    s += "\\node[legG,anchor=south west] at (0,1.05) {reçu : $600\\ \\mathrm{W\\cdot m^{-2}}$ (barre à l’échelle)};\n"
    s += "\\node[legV,anchor=north west] at (0,0.52) {absorbé : $90$};\n"
    s += f"\\node[legG,anchor=north east] at ({f(xe)},0.52) {{réfléchi : $510$}};\n"
    s += f"\\node[legV,anchor=north] at ({f(xe / 2)},-0.05) {{$(1 - 0{{,}}85) \\times 600 = 90\\ \\mathrm{{W\\cdot m^{{-2}}}}$ absorbés}};\n"
    return fig(s)


def x3_corrige():
    s = "\\fill[otRule!70] (1.6,0) rectangle (2.2,1.8);\n\\draw[paroi] (1.6,0) rectangle (2.2,1.8);\n"
    s += "\\node[legN,anchor=east] at (1.5,1.35) {$18\\ ^\\circ$C};\n\\node[legN,anchor=west] at (2.3,1.35) {$-10\\ ^\\circ$C};\n"
    s += "\\draw[recu] (0.6,0.6) -- (3.2,0.6);\n"
    s += ("\\node[legV,anchor=north,align=center] at (1.9,-0.12) {$\\Phi = \\dfrac{18 - (-10)}{2{,}5 \\times 10^{-3}}"
          " = 1{,}12 \\times 10^{4}$ W\\\\vers l’extérieur, plus froid};\n")
    return fig(s)


def x6_corrige():
    th = _x["tau"] / 3600
    POINTS["ex"]["tau_h"] = th
    corps = f"\\draw[{GUIDE_G}] (axis cs:0,-10) -- (axis cs:24.5,-10);\n"
    corps += f"\\addplot[{C_N},domain=0:24,samples=100] {{-10+28*exp(-x/{th:.4f})}};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:0,18) -- (axis cs:{th:.3f},-10);\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:9,-16) -- (axis cs:9,{_x['T7']:.3f}) -- (axis cs:0,{_x['T7']:.3f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:9,{_x['T7']:.3f}) circle (2.2pt);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:9.6,{_x['T7'] + 1:.3f}) {{7 h : $7{{,}}9\\ ^\\circ$C}};\n"
    corps += "\\node[legG,anchor=north east] at (axis cs:24,-10.6) {dehors : $-10\\ ^\\circ$C};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.4cm, xmin=0, xmax=24.5, ymin=-16, ymax=21, grid=none, "
                   "xtick={0,6,...,24}, ytick={-10,0,10,20}, xlabel={$t$ (h)}, ylabel={$\\theta$ ($^\\circ$C)}", corps)
               + ("\\node[legG,anchor=north,align=center] at ([yshift=-0.75cm]current axis.south) {$t = 0$ : $22$ h, poêle éteint ;"
                  "\\\\la tangente à l’origine coupe l’asymptote à $t = \\tau \\approx 20$ h};\n"))


def x8_corrige():
    s = "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.9pt] (0,0) -- (2.2,1.1) -- (4.4,0) -- cycle;\n"
    for x in (0.9, 2.2, 3.5):
        y = 1.1 - abs(x - 2.2) / 2.2 * 1.1
        s += f"\\draw[ir] {P(x, y + 0.08)} -- {P(x, y + 1.4)};\n"
    s += "\\node[legR,anchor=south] at (2.2,2.6) {infrarouge émis vers le ciel nocturne};\n"
    s += "\\node[leg,anchor=north] at (2.2,-0.1) {toit enneigé : $-15\\ ^\\circ$C $= 258{,}15$ K};\n"
    s += "\\node[legV,anchor=north] at (2.2,-0.6) {$\\sigma T^4 = 5{,}67 \\times 10^{-8} \\times 258{,}15^4 \\approx 252\\ \\mathrm{W\\cdot m^{-2}}$};\n"
    return fig(s)


FIGURES["ex_enonce"] = refuge(False)
FIGURES["x1_corrige"] = refuge(True)
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x8_corrige"] = x8_corrige()

for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
