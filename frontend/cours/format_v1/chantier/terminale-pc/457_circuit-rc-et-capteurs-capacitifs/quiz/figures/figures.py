# -*- coding: utf-8 -*-
r"""Figures du quiz « Circuit RC et capteurs capacitifs » (physique-chimie Terminale, notion 457).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, fil, fltension, flcourant, armature).
Courbes CALCULÉES (charge, décharge, rampe de tension, droite d'étalonnage) ; schémas de circuits en convention
récepteur (flèche de tension opposée à la flèche du courant). Tensions en bleu marine, intensités en orange,
corrigés en vert ; énoncés sans vert. Valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import exp, log
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig457_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  guide/.style={otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
}
"""
FIGURES = {}
POINTS = {}

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"y label style={at={(rel axis cs:0,1)},anchor=south}, ylabel style={rotate=-90}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, clip=false, xmajorgrids=false, ymajorgrids=false, "
        r"/pgf/number format/use comma, /pgf/number format/1000 sep={\,}, "
        r"every tick label/.append style={font=\otRegular\fontsize{9}{11}\selectfont}, ")
GRILLE = (r"grid=both, major grid style={otRule,line width=0.35pt}, minor grid style={otRule!55,line width=0.25pt}, ")
NAVY = r"otNavy,line width=1.3pt"
ORANGE = r"otOrange!85!black,line width=1.3pt"


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def p(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def v(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


def axe(options, corps):
    return f"\\begin{{axis}}[{AXES}{options}]\n{corps}\\end{{axis}}\n"


# ====================================================================== éléments de circuit
def generateur(x, y0, y1):
    """Source de tension verticale entre y0 et y1 : pôle + (grand trait fin) en haut."""
    ym = (y0 + y1) / 2
    s = f"\\draw[fil] {p(x, y0)} -- {p(x, ym - 0.12)};\n\\draw[fil] {p(x, ym + 0.13)} -- {p(x, y1)};\n"
    s += f"\\draw[otInk!85,line width=2.2pt] {p(x - 0.18, ym - 0.12)} -- {p(x + 0.18, ym - 0.12)};\n"
    s += f"\\draw[otInk!85,line width=1.0pt] {p(x - 0.35, ym + 0.13)} -- {p(x + 0.35, ym + 0.13)};\n"
    return s


def condensateur_v(x, y0, y1):
    ym = (y0 + y1) / 2
    s = f"\\draw[fil] {p(x, y1)} -- {p(x, ym + 0.15)};\n\\draw[fil] {p(x, ym - 0.15)} -- {p(x, y0)};\n"
    s += f"\\draw[armature] {p(x - 0.35, ym + 0.15)} -- {p(x + 0.35, ym + 0.15)};\n"
    s += f"\\draw[armature] {p(x - 0.35, ym - 0.15)} -- {p(x + 0.35, ym - 0.15)};\n"
    return s


def resistance_v(x, y0, y1):
    ym = (y0 + y1) / 2
    s = f"\\draw[fil] {p(x, y1)} -- {p(x, ym + 0.5)};\n\\draw[fil] {p(x, ym - 0.5)} -- {p(x, y0)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!85,line width=0.9pt] {p(x - 0.16, ym - 0.5)} rectangle {p(x + 0.16, ym + 0.5)};\n"
    return s


def resistance_h(x0, x1, y):
    xm = (x0 + x1) / 2
    s = f"\\draw[fil] {p(x0, y)} -- {p(xm - 0.5, y)};\n\\draw[fil] {p(xm + 0.5, y)} -- {p(x1, y)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!85,line width=0.9pt] {p(xm - 0.5, y - 0.16)} rectangle {p(xm + 0.5, y + 0.16)};\n"
    return s


def noeud(x, y):
    return f"\\fill[otInk] {p(x, y)} circle (1.5pt);\n"


# ====================================================================== quiz 1 : intensité et condensateur
A1 = {"I": 25e-3, "dt": 120.0}


def a1_corrige():
    q = A1["I"] * A1["dt"]
    s = axe(r"width=7.0cm, height=4.6cm, xmin=0, xmax=135, ymin=0, ymax=3.4, xtick={0,20,...,120}, ytick={0,0.5,...,3}, "
            r"xlabel={$t$ (s)}, ylabel={$q$ (C)}",
            f"\\addplot[{ORANGE},domain=0:130] {{{A1['I']}*x}};\n"
            f"\\draw[guide] (axis cs:120,0) -- (axis cs:120,{q});\n\\draw[guide] (axis cs:0,{q}) -- (axis cs:120,{q});\n"
            f"\\fill[otGreenDark] (axis cs:120,{q}) circle (2.4pt);\n"
            r"\node[legV,anchor=south] at (axis cs:75,3.5) {$q = I\,\Delta t = 0{,}025 \times 120 = 3{,}0$ C};" "\n")
    POINTS["a1"] = {"q": q}
    return fig(s)


A2 = {"q1": 4.5, "t1": 3.0, "t2": 6.0}


def a2_fig(cor):
    corps = f"\\addplot[{ORANGE}] coordinates {{(0,0) ({A2['t1']},{A2['q1']}) ({A2['t2']},{A2['q1']})}};\n"
    if cor:
        corps += f"\\draw[guideV] (axis cs:0,{A2['q1']}) -- (axis cs:{A2['t1']},{A2['q1']});\n"
        corps += f"\\draw[coteV] (axis cs:{A2['t1'] + 0.25},0) -- (axis cs:{A2['t1'] + 0.25},{A2['q1']});\n"
        corps += f"\\node[legV,anchor=west] at (axis cs:{A2['t1'] + 0.35},2.0) {{$\\Delta q = 4{{,}}5$ mC}};\n"
        corps += r"\node[legV,anchor=south,align=center] at (axis cs:4.5,5.0) {$i = \dfrac{4{,}5 \times 10^{-3}}{3{,}0} = 1{,}5$ mA, puis $i = 0$};" "\n"
    s = axe(r"width=7.0cm, height=4.6cm, xmin=0, xmax=6.5, ymin=0, ymax=5.5, xtick={0,1,...,6}, ytick={0,1.5,3,4.5}, "
            r"xlabel={$t$ (s)}, ylabel={$q$ (mC)}", corps)
    POINTS["a2"] = {"i": A2["q1"] * 1e-3 / A2["t1"]}
    return fig(s)


def a3_enonce():
    s = "\\fill[otInk!75] (0,0) rectangle (3.2,0.14);\n\\fill[otInk!75] (0,1.04) rectangle (3.2,1.18);\n"
    s += "\\fill[otSky!20] (0,0.14) rectangle (3.2,1.04);\n\\node[legG] at (1.6,0.59) {air};\n"
    s += "\\draw[cote] (3.5,0.14) -- (3.5,1.04);\n\\node[leg,anchor=west] at (3.6,0.59) {$e = 0{,}050$ mm};\n"
    s += "\\node[leg,anchor=south] at (1.6,1.22) {armatures en regard : $S = 4{,}0\\ \\mathrm{cm^2}$};\n"
    s += "\\node[legG,anchor=north] at (1.6,-0.05) {(épaisseur très agrandie)};\n"
    return fig(s)


def a4_corrige():
    # condensateur vertical au centre, générateur à gauche ; électrons dans les fils seulement
    s = generateur(0, 0, 2.4)
    s += "\\draw[fil] (0,2.4) -- (2.2,2.4) -- (2.2,1.35);\n\\draw[fil] (2.2,1.05) -- (2.2,0) -- (0,0);\n"
    s += "\\draw[armature] (1.6,1.35) -- (2.8,1.35);\n\\draw[armature] (1.6,1.05) -- (2.8,1.05);\n"
    for x in (1.75, 2.05, 2.35, 2.65):
        s += f"\\node[legO,anchor=south] at {p(x, 1.4)} {{$+$}};\n\\node[legN,anchor=north] at {p(x, 1.0)} {{$-$}};\n"
    s += "\\node[leg,anchor=south] at (-0.55,1.25) {$+$};\n"
    # électrons : quittent l'armature reliée au +, arrivent sur l'autre
    s += "\\fill[otNavy] (1.2,2.4) circle (2.2pt);\n\\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (1.05,2.6) -- (0.45,2.6);\n"
    s += "\\fill[otNavy] (1.2,0) circle (2.2pt);\n\\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (0.45,-0.2) -- (1.05,-0.2);\n"
    s += "\\node[legN,anchor=south] at (0.75,2.65) {électrons};\n\\node[legN,anchor=north] at (0.75,-0.25) {électrons};\n"
    s += "\\node[legV,anchor=west,align=left] at (3.1,1.2) {isolant : aucun électron\\\\ne le traverse ;\\\\charges $+q$ et $-q$};\n"
    return fig(s)


A5 = {"C": 82e-6, "u1": 4.8, "t1": 1.2, "t2": 2.0}


def a5_fig(cor):
    corps = f"\\addplot[{NAVY}] coordinates {{(0,0) ({A5['t1']},{A5['u1']}) ({A5['t2']},{A5['u1']})}};\n"
    pente = A5["u1"] / A5["t1"]
    i = A5["C"] * pente
    if cor:
        corps += f"\\draw[guideV] (axis cs:0,0) -- (axis cs:{A5['t1']},0) -- (axis cs:{A5['t1']},{A5['u1']});\n"
        corps += r"\node[legV,anchor=north west,align=left] at (axis cs:0.05,6.45) {$\dfrac{\mathrm{d}u}{\mathrm{d}t} = \dfrac{4{,}8}{1{,}2} = 4{,}0$ V$\cdot$s$^{-1}$};" "\n"
        corps += r"\node[legV,anchor=north,align=center] at (axis cs:1.62,4.6) {ensuite $i = 0$};" "\n"
    s = axe(r"width=7.0cm, height=4.6cm, xmin=0, xmax=2.1, ymin=0, ymax=6.4, xtick={0,0.4,...,2.0}, ytick={0,1.2,...,4.8}, "
            r"xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps)
    POINTS["a5"] = {"pente": pente, "i": i}
    return fig(s)


# ====================================================================== quiz 2 : le circuit RC série
B1 = {"E": 24.0, "R": 33e3, "C": 47e-6}


def b1_corrige():
    E, tau = B1["E"], B1["R"] * B1["C"]
    u1 = E * (1 - exp(-1))
    corps = f"\\addplot[{NAVY},domain=0:9,samples=150] {{{E}*(1-exp(-x/{tau:.4f}))}};\n"
    corps += f"\\draw[guide] (axis cs:0,{E}) -- (axis cs:9,{E});\n"
    corps += f"\\draw[guideV] (axis cs:{tau:.4f},0) -- (axis cs:{tau:.4f},{u1:.3f}) -- (axis cs:0,{u1:.3f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:{tau:.4f},{u1:.3f}) circle (2.4pt);\n"
    corps += f"\\draw[guide] (axis cs:{5 * tau:.4f},0) -- (axis cs:{5 * tau:.4f},{E + 1.2});\n"
    corps += f"\\node[leg,anchor=south] at (axis cs:{5 * tau:.4f},{E + 1.2}) {{$5\\tau \\approx 7{{,}}8$ s : chargé}};\n"
    corps += f"\\node[leg,anchor=south west] at (axis cs:0.15,{E + 0.2}) {{$E = 24$ V}};\n"
    corps += (f"\\node[legV,anchor=north west,align=left] at (axis cs:{tau + 0.35:.4f},{u1 - 1.2:.3f}) "
              f"{{à $t = \\tau \\approx 1{{,}}55$ s :\\\\$u = 0{{,}}63\\,E \\approx {v(u1, 1)}$ V}};\n")
    s = axe(r"width=7.4cm, height=5.0cm, xmin=0, xmax=9, ymin=0, ymax=27, xtick={0,1,...,9}, ytick={0,5,...,25}, "
            r"xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps)
    POINTS["b1"] = {"tau": tau, "u1": u1}
    return fig(s)


def circuit_rc(cor):
    s = generateur(0, 0, 2.4)
    s += "\\draw[fil] (0,2.4) -- (0.9,2.4);\n\\fill[otInk] (0.9,2.4) circle (1.4pt);\n\\draw[fil] (0.9,2.4) -- (1.4,2.72);\n"
    s += "\\fill[otInk] (1.5,2.4) circle (1.4pt);\n\\node[leg,anchor=south] at (1.15,2.78) {$K$};\n"
    s += resistance_h(1.5, 3.9, 2.4)
    s += "\\draw[fil] (3.9,2.4) -- (4.4,2.4);\n"
    s += condensateur_v(4.4, 0, 2.4)
    s += "\\draw[fil] (4.4,0) -- (0,0);\n"
    s += "\\node[leg,anchor=south] at (2.7,2.6) {$R$};\n\\node[leg,anchor=east] at (3.98,1.2) {$C$};\n"
    s += "\\draw[flcourant] (3.95,2.4) -- (4.35,2.4);\n\\node[legO,anchor=south] at (4.15,2.45) {$i$};\n"
    s += "\\draw[fltension] (-0.65,0.8) -- (-0.65,1.6);\n\\node[legN,anchor=east] at (-0.7,1.2) {$E$};\n"
    s += "\\draw[fltension] (3.2,2.0) -- (2.2,2.0);\n\\node[legN,anchor=north] at (2.7,1.95) {$u_R$};\n"
    s += "\\draw[fltension] (5.05,0.8) -- (5.05,1.6);\n\\node[legN,anchor=west] at (5.1,1.12) {$u$};\n"
    if cor:
        s += ("\\node[legV,anchor=north,align=left] at (2.3,-0.25) {loi des mailles : $E = u_R + u$\\\\"
              "$u_R = R\\,i$ et $i = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$\\\\"
              "donc $R\\,C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$};\n")
    return fig(s)


B4 = {"U0": 10.0, "R": 12e3, "C": 1.5e-6}


def b4_fig(cor):
    U0, tau = B4["U0"], B4["R"] * B4["C"] * 1e3      # τ en ms
    u37 = U0 * exp(-1)
    corps = f"\\addplot[{NAVY},domain=0:100,samples=160] {{{U0}*exp(-x/{tau:.4f})}};\n"
    if cor:
        corps += f"\\draw[guideV] (axis cs:0,{u37:.4f}) -- (axis cs:{tau:.4f},{u37:.4f});\n"
        corps += f"\\draw[guideV] (axis cs:{tau:.4f},0) -- (axis cs:{tau:.4f},9.0);\n"
        corps += f"\\draw[otGreenDark,line width=0.9pt] (axis cs:0,{U0}) -- (axis cs:{tau:.4f},0);\n"
        corps += f"\\fill[otGreenDark] (axis cs:{tau:.4f},{u37:.4f}) circle (2.4pt);\n"
        corps += f"\\node[legV,anchor=south west] at (axis cs:{tau + 4:.4f},{u37 + 0.25:.4f}) {{$0{{,}}37\\,U_0 \\approx 3{{,}}7$ V atteint à $t = \\tau$}};\n"
        corps += f"\\node[legV,anchor=west,align=left] at (axis cs:{tau + 1.5:.4f},8.0) {{$\\tau \\approx 18$ ms\\\\(la tangente à l'origine\\\\coupe l'axe en $\\tau$)}};\n"
    s = axe(("" if cor else GRILLE) + r"width=7.2cm, height=5.0cm, xmin=0, xmax=100, ymin=0, ymax=11, xtick={0,10,...,100}, minor x tick num=1, "
            r"ytick={0,1,...,10}, minor y tick num=1, xlabel={$t$ (ms)}, ylabel={$u$ (V)}", corps)
    POINTS["b4"] = {"tau_ms": tau, "u37": u37}
    return fig(s)


B5 = {"E": 7.2, "u": 5.4, "t": 2.1}


def b5_corrige():
    E = B5["E"]
    tau = B5["t"] / log(1 / (1 - B5["u"] / E))
    u63 = E * (1 - exp(-1))
    corps = f"\\addplot[{NAVY},domain=0:8,samples=150] {{{E}*(1-exp(-x/{tau:.4f}))}};\n"
    corps += f"\\draw[guide] (axis cs:0,{E}) -- (axis cs:8,{E});\n"
    corps += f"\\draw[guide] (axis cs:{B5['t']},0) -- (axis cs:{B5['t']},{B5['u']});\n"
    corps += f"\\fill[otNavy] (axis cs:{B5['t']},{B5['u']}) circle (2.4pt);\n"
    corps += f"\\node[legN,anchor=north west] at (axis cs:{B5['t'] + 0.15},{B5['u'] - 0.1}) {{mesure : $5{{,}}4$ V à $2{{,}}1$ s}};\n"
    corps += f"\\draw[guideV] (axis cs:{tau:.4f},0) -- (axis cs:{tau:.4f},{u63:.4f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:{tau:.4f},{u63:.4f}) circle (2.4pt);\n"
    corps += (f"\\node[legV,anchor=west,align=left] at (axis cs:2.3,1.6) {{point vert : $t = \\tau \\approx 1{{,}}51$ s,\\\\"
              f"$u = 0{{,}}63\\,E \\approx {v(u63)}$ V}};\n")
    corps += f"\\node[leg,anchor=south west] at (axis cs:4.3,{E + 0.1}) {{$E = 7{{,}}2$ V}};\n"
    s = axe(r"width=7.2cm, height=4.8cm, xmin=0, xmax=8, ymin=0, ymax=8.2, xtick={0,1,...,8}, ytick={0,1,...,8}, "
            r"xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps)
    POINTS["b5"] = {"tau": tau}
    return fig(s)


# ====================================================================== quiz 3 : intensité de charge et capteurs
C1 = {"E": 4.5, "R": 1.5e3}


def c1_corrige():
    I0 = C1["E"] / C1["R"] * 1e3
    commun = r"width=4.3cm, height=3.8cm, xmin=-0.7, xmax=5.2, xtick={1,2,...,5}, xticklabels={$\tau$,$2\tau$,$3\tau$,$4\tau$,$5\tau$}, xlabel={$t$}, "
    g = axe(commun + r"ymin=0, ymax=5.2, ytick={0,4.5}, ylabel={$u$ (V)}",
            f"\\addplot[{NAVY}] coordinates {{(-0.6,0) (0,0)}};\n"
            f"\\addplot[{NAVY},domain=0:5,samples=100] {{{C1['E']}*(1-exp(-x))}};\n"
            r"\node[legV,anchor=north west,align=left] at (axis cs:1.3,2.4) {pas de saut :\\$u$ part de $0$};" "\n")
    d = (f"\\begin{{scope}}[xshift=5.2cm]\n" + axe(commun + r"ymin=0, ymax=3.6, ytick={0,3}, ylabel={$i$ (mA)}",
         f"\\addplot[{ORANGE}] coordinates {{(-0.6,0) (0,0) (0,{I0})}};\n"
         f"\\addplot[{ORANGE},domain=0:5,samples=100] {{{I0}*exp(-x)}};\n"
         r"\node[legV,anchor=south west,align=left] at (axis cs:0.9,1.6) {saut de $0$ à\\$\dfrac{E}{R} = 3{,}0$ mA};" "\n")
         + "\\end{scope}\n")
    POINTS["c1"] = {"I0": I0}
    return fig(g + d)


def c2_corrige():
    s = ""
    # 1. distance e
    x = 0.0
    s += f"\\fill[otInk!75] {p(x, 0)} rectangle {p(x + 1.8, 0.12)};\n\\fill[otNavy!70] {p(x, 0.82)} rectangle {p(x + 1.8, 0.94)};\n"
    s += f"\\draw[coteV] {p(x + 2.05, 0.12)} -- {p(x + 2.05, 0.82)};\n\\node[legV,anchor=west] at {p(x + 2.1, 0.47)} {{$e$}};\n"
    s += f"\\draw[otNavy,line width=0.8pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {p(x + 0.9, 1.02)} -- {p(x + 0.9, 1.45)};\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(x + 0.95, -0.1)} {{accéléromètre :\\\\$e$ varie}};\n"
    # 2. isolant ε
    x = 3.0
    s += f"\\fill[otInk!75] {p(x, 0)} rectangle {p(x + 1.8, 0.12)};\n\\fill[otInk!75] {p(x, 0.82)} rectangle {p(x + 1.8, 0.94)};\n"
    s += f"\\fill[otGreen!30] {p(x, 0.12)} rectangle {p(x + 1.8, 0.82)};\n"
    s += f"\\node[legV] at {p(x + 0.9, 0.47)} {{$\\varepsilon$}};\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(x + 0.9, -0.1)} {{humidité :\\\\$\\varepsilon$ varie}};\n"
    # 3. surface S
    x = 5.9
    s += f"\\fill[otInk!75] {p(x, 0)} rectangle {p(x + 1.8, 0.12)};\n\\fill[otNavy!70] {p(x + 0.7, 0.82)} rectangle {p(x + 2.5, 0.94)};\n"
    s += f"\\draw[otNavy,line width=0.8pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {p(x + 1.0, 1.15)} -- {p(x + 2.2, 1.15)};\n"
    s += f"\\draw[coteV] {p(x + 0.7, 0.47)} -- {p(x + 1.8, 0.47)};\n\\node[legV,anchor=south] at {p(x + 1.25, 0.5)} {{$S$}};\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(x + 1.25, -0.1)} {{déplacement :\\\\$S$ en regard varie}};\n"
    s += "\\node[legV,anchor=south] at (4.3,1.6) {mesure : $\\tau = R\\,C$, puis $C = \\dfrac{\\tau}{R}$};\n"
    return fig(s)


C3 = {"C0": 120.0, "C7": 148.0, "R": 2.0e6, "tau": 272e-6}


def c3_fig(cor):
    corps = f"\\addplot[{NAVY},domain=0:7] {{{C3['C0']} + {(C3['C7'] - C3['C0']) / 7}*x}};\n"
    Cm = C3["tau"] / C3["R"] * 1e12
    Pm = (Cm - C3["C0"]) / ((C3["C7"] - C3["C0"]) / 7)
    if cor:
        corps += f"\\draw[guideV] (axis cs:0,{Cm:.3f}) -- (axis cs:{Pm:.3f},{Cm:.3f}) -- (axis cs:{Pm:.3f},115);\n"
        corps += f"\\fill[otGreenDark] (axis cs:{Pm:.3f},{Cm:.3f}) circle (2.4pt);\n"
        corps += (r"\node[legV,anchor=north west,align=left] at (axis cs:4.25,130.5) "
                  r"{$C = \dfrac{\tau}{R} = 136$ pF\\$\Rightarrow P = 4{,}0$ bar};" "\n")
    s = axe(("" if cor else GRILLE) + r"width=7.2cm, height=5.0cm, xmin=0, xmax=7, ymin=115, ymax=150, xtick={0,1,...,7}, minor x tick num=1, "
            r"ytick={115,120,...,150}, minor y tick num=1, xlabel={$P$ (bar)}, ylabel={$C$ (pF)}", corps)
    POINTS["c3"] = {"C": Cm, "P": Pm}
    return fig(s)


def c4_corrige():
    corps = f"\\addplot[{NAVY},domain=0:5,samples=120] {{1-exp(-x)}};\n"
    corps += r"\addplot[otGreenDark,line width=1.3pt,domain=0:5,samples=120] {1-exp(-2*x)};" "\n"
    corps += r"\draw[guide] (axis cs:0,1) -- (axis cs:5,1);" "\n"
    corps += r"\node[legN,anchor=north west] at (axis cs:1.6,0.6) {$R$ et $C$ : $\tau$};" "\n"
    corps += r"\node[legV,anchor=south west] at (axis cs:0.9,1.04) {$2R$ et $\dfrac{C}{4}$ : $\tau' = \dfrac{\tau}{2}$, même valeur finale $E$};" "\n"
    s = axe(r"width=7.2cm, height=4.6cm, xmin=0, xmax=5, ymin=0, ymax=1.35, xtick={1,2,...,5}, "
            r"xticklabels={$\tau$,$2\tau$,$3\tau$,$4\tau$,$5\tau$}, ytick={0,0.63,1}, yticklabels={$0$,$0{,}63\,E$,$E$}, "
            r"xlabel={$t$}, ylabel={$u$}", corps)
    return fig(s)


C5 = {"S": 2.0e-4, "e": 0.40e-3, "R": 4.0e6, "tau2": 22.1e-6}
EPS0 = 8.85e-12


def c5_fig(cor):
    k = 2.2                                    # cm par mm (épaisseurs très agrandies)
    e1 = C5["e"] * 1e3 * k
    C2 = C5["tau2"] / C5["R"]
    e2 = EPS0 * C5["S"] / C2 * 1e3
    s = "\\fill[otInk!75] (0,0) rectangle (3.2,0.14);\n\\node[leg,anchor=north] at (1.6,-0.05) {armature fixe};\n"
    if cor:
        y2 = 0.14 + e2 * k
        s += f"\\draw[otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt] {p(0, 0.14 + e1)} rectangle {p(3.2, 0.28 + e1)};\n"
        s += f"\\fill[otNavy!70] {p(0, y2)} rectangle {p(3.2, y2 + 0.14)};\n"
        s += f"\\draw[cote] {p(-0.3, 0.14)} -- {p(-0.3, 0.14 + e1)};\n\\node[legG,anchor=east] at {p(-0.35, 0.14 + e1 / 2)} {{$0{{,}}40$ mm}};\n"
        s += f"\\draw[coteV] {p(3.5, 0.14)} -- {p(3.5, y2)};\n\\node[legV,anchor=west] at {p(3.6, 0.14 + e2 * k / 2)} {{$e' \\approx 0{{,}}32$ mm}};\n"
        s += f"\\node[legV,anchor=south] at {p(1.6, 0.32 + e1)} {{armature rapprochée}};\n"
    else:
        s += f"\\fill[otNavy!70] {p(0, 0.14 + e1)} rectangle {p(3.2, 0.28 + e1)};\n"
        s += f"\\draw[cote] {p(3.5, 0.14)} -- {p(3.5, 0.14 + e1)};\n\\node[leg,anchor=west] at {p(3.6, 0.14 + e1 / 2)} {{$e = 0{{,}}40$ mm}};\n"
        s += f"\\node[legN,anchor=south] at {p(1.6, 0.32 + e1)} {{armature mobile, $S = 2{{,}}0\\ \\mathrm{{cm^2}}$}};\n"
    s += f"\\node[legG] at {p(1.6, 0.14 + e1 / 2)} {{air}};\n"
    POINTS["c5"] = {"C1": EPS0 * C5["S"] / C5["e"], "C2": C2, "e2_mm": e2}
    return fig(s)


# ====================================================================== épreuve de synthèse : la minuterie
EX = {"U0": 15.0, "C": 680e-6, "R": 100e3, "Us": 3.0, "Us2": 7.5}
TAU = EX["R"] * EX["C"]


def ex_enonce():
    s = generateur(0, 0, 2.4)
    s += "\\draw[fil] (0,2.4) -- (0.9,2.4);\n"
    # bouton poussoir
    s += "\\fill[otInk] (0.9,2.4) circle (1.4pt);\n\\fill[otInk] (1.6,2.4) circle (1.4pt);\n"
    s += "\\draw[otInk,line width=0.9pt] (0.85,2.66) -- (1.65,2.66);\n\\draw[otInk,line width=0.9pt] (1.25,2.66) -- (1.25,2.92);\n"
    s += "\\draw[otInk,line width=0.9pt] (1.1,2.92) -- (1.4,2.92);\n"
    s += "\\node[leg,anchor=south] at (1.25,2.96) {bouton $K$};\n"
    s += "\\draw[fil] (1.6,2.4) -- (5.6,2.4);\n"
    s += condensateur_v(2.5, 0, 2.4) + resistance_v(3.7, 0, 2.4)
    s += "\\draw[fil] (5.6,2.4) -- (5.6,1.6);\n\\draw[fil] (5.6,0.8) -- (5.6,0);\n\\draw[fil] (5.6,0) -- (0,0);\n"
    s += noeud(2.5, 2.4) + noeud(3.7, 2.4) + noeud(2.5, 0) + noeud(3.7, 0)
    s += "\\draw[otInk!85,line width=0.9pt] (4.5,0.8) rectangle (6.7,1.6);\n\\node[leg] at (5.6,1.2) {commande};\n"
    s += "\\draw[fil] (6.7,1.2) -- (7.1,1.2);\n\\draw[otInk!85,line width=0.9pt] (7.35,1.2) circle (0.25);\n"
    s += "\\draw[otInk!85,line width=0.7pt] (7.17,1.02) -- (7.53,1.38);\n\\draw[otInk!85,line width=0.7pt] (7.17,1.38) -- (7.53,1.02);\n"
    s += "\\node[leg,anchor=north] at (7.35,0.9) {lampe};\n"
    s += "\\node[leg,anchor=east] at (2.1,1.62) {$C$};\n\\node[leg,anchor=east] at (3.48,1.2) {$R$};\n"
    s += "\\draw[fltension] (-0.65,0.8) -- (-0.65,1.6);\n\\node[legN,anchor=east] at (-0.7,1.2) {$U_0$};\n"
    s += "\\draw[fltension] (1.55,0.8) -- (1.55,1.6);\n\\node[legN,anchor=east] at (1.5,1.2) {$u$};\n"
    return fig(s)


def decharge(cor_extra, tmax=360, ymax=17, opts=""):
    U0 = EX["U0"]
    corps = f"\\addplot[{NAVY},domain=0:{tmax},samples=180] {{{U0}*exp(-x/{TAU:.4f})}};\n" + cor_extra
    return axe(r"width=7.2cm, height=4.8cm, xmin=0, " + f"xmax={tmax}, ymin=0, ymax={ymax}, " + opts
               + r"ytick={0,3,...,15}, xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps)


def x3_corrige():
    u1 = EX["U0"] * exp(-1)
    c = f"\\draw[otGreenDark,line width=0.9pt] (axis cs:0,{EX['U0']}) -- (axis cs:{TAU:.3f},0);\n"
    c += f"\\draw[guideV] (axis cs:{TAU:.3f},0) -- (axis cs:{TAU:.3f},{u1:.3f});\n\\fill[otGreenDark] (axis cs:{TAU:.3f},{u1:.3f}) circle (2.4pt);\n"
    c += f"\\node[legV,anchor=south west] at (axis cs:{TAU + 12:.3f},7.4) {{$\\tau = 68$ s : $u \\approx {v(u1, 1)}$ V ($37\\ \\%$)}};\n"
    c += f"\\draw[guide] (axis cs:{5 * TAU:.3f},0) -- (axis cs:{5 * TAU:.3f},4.5);\n"
    c += f"\\node[leg,anchor=east] at (axis cs:{5 * TAU - 6:.3f},3.5) {{$5\\tau = 340$ s : déchargé}};\n"
    POINTS["x3"] = {"u1": u1}
    return fig(decharge(c, opts=r"xtick={0,60,...,360}, "))


def x4_corrige():
    ts = TAU * log(EX["U0"] / EX["Us"])
    c = f"\\draw[guideV] (axis cs:0,{EX['Us']}) -- (axis cs:200,{EX['Us']});\n"
    c += f"\\draw[guideV] (axis cs:{ts:.3f},0) -- (axis cs:{ts:.3f},{EX['Us']});\n\\fill[otGreenDark] (axis cs:{ts:.3f},{EX['Us']}) circle (2.4pt);\n"
    c += f"\\node[legV,anchor=west] at (axis cs:202,{EX['Us']}) {{seuil $3{{,}}0$ V}};\n"
    c += f"\\node[legV,anchor=south west,align=left] at (axis cs:{ts + 6:.3f},{EX['Us'] + 2.4:.3f}) {{lampe éteinte à\\\\$t = \\tau \\ln 5 \\approx 109$ s}};\n"
    POINTS["x4"] = {"ts": ts}
    return fig(decharge(c, tmax=240, opts=r"xtick={0,40,...,240}, "))


def x6_corrige():
    ts = TAU * log(EX["U0"] / EX["Us"])
    q0, q1 = EX["C"] * EX["U0"] * 1e3, EX["C"] * EX["Us"] * 1e3
    corps = f"\\addplot[{ORANGE},domain=0:200,samples=150] {{{q0:.4f}*exp(-x/{TAU:.4f})}};\n"
    corps += f"\\draw[otGreenDark,line width=0.9pt] (axis cs:0,{q0:.4f}) -- (axis cs:{ts:.3f},{q1:.4f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:0,{q0:.4f}) circle (2.3pt);\n\\fill[otGreenDark] (axis cs:{ts:.3f},{q1:.4f}) circle (2.3pt);\n"
    corps += f"\\draw[guideV] (axis cs:{ts:.3f},0) -- (axis cs:{ts:.3f},{q1:.4f});\n"
    corps += (f"\\node[legV,anchor=south west,align=left] at (axis cs:{ts + 8:.3f},{q1 + 2.6:.4f}) "
              f"{{$\\Delta q = C\\,(15 - 3{{,}}0) \\approx 8{{,}}2$ mC\\\\en $109$ s : $i_{{\\text{{moy}}}} \\approx 75\\ \\mu$A}};\n")
    s = axe(r"width=7.2cm, height=4.8cm, xmin=0, xmax=200, ymin=0, ymax=11.5, xtick={0,40,...,200}, ytick={0,2,...,10}, "
            r"xlabel={$t$ (s)}, ylabel={$q$ (mC)}", corps)
    POINTS["x6"] = {"dq": (q0 - q1) * 1e-3, "ts": ts}
    return fig(s)


def x7_corrige():
    t3 = TAU * log(EX["U0"] / EX["Us"])
    t75 = TAU * log(EX["U0"] / EX["Us2"])
    c = ""
    for us, ts, txt, anc in ((EX["Us2"], t75, "seuil $7{,}5$ V : $47$ s", "south west"), (EX["Us"], t3, "seuil $3{,}0$ V : $109$ s", "south west")):
        c += f"\\draw[guideV] (axis cs:0,{us}) -- (axis cs:{ts:.3f},{us}) -- (axis cs:{ts:.3f},0);\n"
        c += f"\\fill[otGreenDark] (axis cs:{ts:.3f},{us}) circle (2.4pt);\n"
        c += f"\\node[legV,anchor={anc}] at (axis cs:{ts + 6:.3f},{us + 0.3}) {{{txt}}};\n"
    c += r"\node[legV,anchor=north east,align=right] at (axis cs:238,14.6) {$\dfrac{109}{47} \approx 2{,}3$ et non $2{,}5$};" "\n"
    POINTS["x7"] = {"t3": t3, "t75": t75}
    return fig(decharge(c, tmax=240, opts=r"xtick={0,40,...,240}, "))


def x8_corrige():
    t1 = TAU * log(EX["U0"] / EX["Us"])
    t2 = 2 * t1
    corps = f"\\addplot[{NAVY},domain=0:300,samples=180] {{{EX['U0']}*exp(-x/{TAU:.4f})}};\n"
    corps += f"\\addplot[otGreenDark,line width=1.3pt,domain=0:300,samples=180] {{{EX['U0']}*exp(-x/{2 * TAU:.4f})}};\n"
    corps += f"\\draw[guide] (axis cs:0,{EX['Us']}) -- (axis cs:300,{EX['Us']});\n"
    for t, st in ((t1, "otNavy"), (t2, "otGreenDark")):
        corps += f"\\draw[{st},line width=0.6pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:{t:.3f},0) -- (axis cs:{t:.3f},{EX['Us']});\n"
        corps += f"\\fill[{st}] (axis cs:{t:.3f},{EX['Us']}) circle (2.3pt);\n"
    corps += r"\node[legN,anchor=north west] at (axis cs:118,16.4) {$C$ : $\tau = 68$ s, lampe éteinte à $109$ s};" "\n"
    corps += r"\node[legV,anchor=north west] at (axis cs:118,14.2) {$2C$ : $\tau = 136$ s, éteinte à $219$ s};" "\n"
    corps += r"\node[leg,anchor=west] at (axis cs:302,3) {seuil};" "\n"
    s = axe(r"width=7.2cm, height=4.8cm, xmin=0, xmax=300, ymin=0, ymax=17, xtick={0,50,...,300}, ytick={0,3,...,15}, "
            r"xlabel={$t$ (s)}, ylabel={$u$ (V)}", corps)
    POINTS["x8"] = {"t1": t1, "t2": t2}
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_enonce"], FIGURES["a2_corrige"] = a2_fig(False), a2_fig(True)
FIGURES["a3_enonce"] = a3_enonce()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5_fig(False), a5_fig(True)
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_enonce"], FIGURES["b2_corrige"] = circuit_rc(False), circuit_rc(True)
FIGURES["b4_enonce"], FIGURES["b4_corrige"] = b4_fig(False), b4_fig(True)
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3_fig(False), c3_fig(True)
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_enonce"], FIGURES["c5_corrige"] = c5_fig(False), c5_fig(True)
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

# le vert est réservé aux corrigés (et le contrôle commun repère le vert par « otGreenDark »)
for _nom in [n for n in FIGURES if n.endswith("_corrige")]:
    FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
for _nom, _code in FIGURES.items():
    if not _nom.endswith("_corrige"):
        assert all(m not in _code for m in ("legV", "otGreen", "coteV", "guideV")), _nom
