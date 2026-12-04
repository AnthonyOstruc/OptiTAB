# -*- coding: utf-8 -*-
r"""Figures du quiz « Effet Doppler » (physique-chimie Terminale, notion 454).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, guide) ; ajouts : cote, coteN,
coteO, coteV (cotes à deux flèches), flO, flN, flV (vitesses et ondes), crete (crêtes), sol.
Figures CALCULÉES : fronts d'onde (centres successifs de l'émetteur), crêtes à l'échelle (λ = v/f), courbes
f_R(v_E), niveau sonore en 1/d², spectres zoomés à l'échelle, droites et courbes de décalage, barres d'incertitude ;
valeurs dans POINTS, relues par verif_quiz.py. Énoncés sans vert ; émetteur en orange, récepteur en bleu.
"""
import importlib.util
from math import tanh
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig454_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteO/.style={otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  flO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.2mm]}},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.2mm]}},
  crete/.style={otNavy,line width=1.1pt},
  sol/.style={otInk!55,line width=0.8pt},
}
"""
FIGURES = {}
POINTS = {}

V = 340.0      # vitesse du son dans l'air (quiz 1 et 2)
VT = 343.0     # vitesse du son à 20 °C (travaux pratiques, épreuve)
C = 3.00e8     # vitesse de la lumière

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"y label style={at={(rel axis cs:0,1)},anchor=south}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, clip=false, xmajorgrids=false, ymajorgrids=false, ")


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def sol(x0, x1, y=0.0):
    return f"\\draw[sol] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"


def voiture(x, y=0.0, coul="otOrange", k=1.0, sens=1):
    """Voiture de profil, roues posées sur y ; x = centre ; sens = 1 : avant à droite."""
    def p(dx, dy):
        return f"({f(x + sens * dx * k)},{f(y + dy * k)})"
    s = f"\\filldraw[fill={coul}!22,draw={coul}!85!black,line width=0.7pt] {p(-0.8, 0.12)} rectangle {p(0.8, 0.5)};\n"
    s += (f"\\filldraw[fill={coul}!22,draw={coul}!85!black,line width=0.7pt] {p(-0.5, 0.5)} -- {p(-0.35, 0.82)} -- "
          f"{p(0.25, 0.82)} -- {p(0.5, 0.5)} -- cycle;\n")
    s += f"\\filldraw[fill=otInk!75,draw=otInk] {p(-0.48, 0.14)} circle ({f(0.14 * k)}) {p(0.48, 0.14)} circle ({f(0.14 * k)});\n"
    return s


def personne(x, y=0.0, k=1.0):
    c = "otInk!80"
    s = f"\\draw[{c},line width=0.9pt] ({f(x)},{f(y + 0.86 * k)}) circle ({f(0.12 * k)});\n"
    s += (f"\\draw[{c},line width=0.9pt] ({f(x)},{f(y + 0.74 * k)}) -- ({f(x)},{f(y + 0.38 * k)}) "
          f"({f(x - 0.17 * k)},{f(y)}) -- ({f(x)},{f(y + 0.38 * k)}) -- ({f(x + 0.17 * k)},{f(y)}) "
          f"({f(x - 0.2 * k)},{f(y + 0.46 * k)}) -- ({f(x)},{f(y + 0.64 * k)}) -- ({f(x + 0.2 * k)},{f(y + 0.46 * k)});\n")
    return s


def micro(x, y=0.0, h=0.7):
    return (f"\\draw[otInk!70,line width=0.8pt] ({f(x)},{f(y)}) -- ({f(x)},{f(y + h)});\n"
            f"\\filldraw[draw=otInk!70,fill=otInk!40,line width=0.6pt,rounded corners=1pt] ({f(x - 0.11)},{f(y + h)}) "
            f"rectangle ({f(x + 0.11)},{f(y + h + 0.32)});\n")


def drone(x, y):
    s = (f"\\filldraw[fill=otOrange!30,draw=otOrange!85!black,line width=0.7pt,rounded corners=2pt] "
         f"({f(x - 0.28)},{f(y - 0.1)}) rectangle ({f(x + 0.28)},{f(y + 0.1)});\n")
    s += (f"\\draw[otInk!70,line width=0.8pt] ({f(x - 0.28)},{f(y + 0.04)}) -- ({f(x - 0.55)},{f(y + 0.2)}) "
          f"({f(x + 0.28)},{f(y + 0.04)}) -- ({f(x + 0.55)},{f(y + 0.2)});\n")
    s += (f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({f(x - 0.55)},{f(y + 0.24)}) ellipse (0.3 and 0.05) "
          f"({f(x + 0.55)},{f(y + 0.24)}) ellipse (0.3 and 0.05);\n")
    return s


def cretes(xs, y=0.0, h=0.36, sens=1, style="crete"):
    """Crêtes vues de profil : « ) » si l'onde va vers la droite (sens = 1), « ( » sinon."""
    b = "bend right=25" if sens == 1 else "bend left=25"
    return "".join(f"\\draw[{style}] ({f(x)},{f(y - h)}) to[{b}] ({f(x)},{f(y + h)});\n" for x in xs)


def radar(x0, y0):
    return f"\\filldraw[fill=otInk!60,draw=otInk!80] ({f(x0)},{f(y0 - 0.35)}) rectangle ({f(x0 + 0.45)},{f(y0 + 0.35)});\n"


# ====================================================================== a1 : fréquence constante pendant l'approche
A1 = {"fE": 1500.0, "vE": 4.0, "d0": 9.0, "d1": 1.0, "L0": 60.0}
A1["fR"] = A1["fE"] * V / (V - A1["vE"])                 # 1 517,9 Hz
A1["t1"] = (A1["d0"] - A1["d1"]) / A1["vE"]              # 2,0 s
POINTS["a1"] = A1


def a1_enonce():
    s = sol(-0.4, 7.0)
    s += voiture(1.0, 0.0, "otNavy", k=0.75)
    s += "\\filldraw[draw=otOrange!85!black,fill=otOrange!50,line width=0.6pt] (0.88,0.615) rectangle (1.12,0.8);\n"
    s += "\\node[legO,anchor=south] at (1.0,0.86) {buzzer : $1\\,500$ Hz};\n"
    s += "\\draw[flO] (1.85,0.32) -- (2.95,0.32);\n"
    s += "\\node[legO,anchor=south] at (2.45,0.44) {$v_{\\mathrm{E}} = 4{,}0\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    s += micro(6.3, 0.0, 0.7)
    s += "\\node[leg,anchor=south] at (6.3,1.1) {micro fixe};\n"
    s += "\\node[legG,anchor=north] at (3.3,-0.08) {piste rectiligne, micro dans l’axe du mouvement};\n"
    return fig(s)


def a1_corrige():
    fR, fE, t1 = A1["fR"], A1["fE"], A1["t1"]
    haut = (r"\begin{axis}[otWeb, name=haut, width=5.6cm, height=2.4cm, " + AXES
            + r"xmin=0, xmax=2.2, ymin=1485, ymax=1530, xtick={0,0.5,1,1.5,2}, xticklabels={}, ytick={1500,1520}, "
            r"xlabel={}, ylabel={$f$ (Hz)}]" "\n")
    haut += f"\\addplot[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,domain=0:2.2] {{{fE:.0f}}};\n"
    haut += f"\\addplot[otNavy,line width=1.4pt,domain=0:{t1:.1f},samples=2] {{{fR:.3f}}};\n"
    haut += r"\node[legG,anchor=north east] at (axis cs:2.15,1498) {$f_{\mathrm{E}} = 1\,500$ Hz};" "\n"
    haut += r"\node[legV,anchor=south] at (axis cs:1.0,1520.5) {$f_{\mathrm{R}} \approx 1\,518$ Hz : constante};" "\n"
    haut += "\\end{axis}\n"
    bas = (r"\begin{axis}[otWeb, at={(haut.south west)}, anchor=north west, yshift=-0.8cm, width=5.6cm, height=2.4cm, " + AXES
           + r"xmin=0, xmax=2.2, ymin=55, ymax=85, xtick={0,0.5,1,1.5,2}, ytick={60,70,80}, "
           r"xlabel={$t$ (s)}, ylabel={$L$ (dB)}]" "\n")
    bas += (f"\\addplot[otOrange!85!black,line width=1.3pt,domain=0:{t1:.1f},samples=120] "
            f"{{{A1['L0']:.0f} + 20*log10({A1['d0']:.1f}/({A1['d0']:.1f}-{A1['vE']:.1f}*x))}};\n")
    bas += r"\node[legO,anchor=north west] at (axis cs:0.05,84) {niveau sonore : il augmente};" "\n"
    bas += "\\end{axis}\n"
    return fig(haut + bas)


# ====================================================================== a2 : qui se rapproche de qui ?
def a2_corrige():
    def E(x, y, nom, cote="north", d=0.2):
        dy = -d if cote == "north" else d
        return (f"\\fill[otOrange!85!black] ({f(x)},{f(y)}) circle (0.13);\n"
                f"\\node[legO,anchor={cote}] at ({f(x)},{f(y + dy)}) {{{nom}}};\n")

    def R(x, y, nom, cote="north", d=0.2):
        dy = -d if cote == "north" else d
        return (f"\\fill[otNavy] ({f(x - 0.12)},{f(y - 0.12)}) rectangle ({f(x + 0.12)},{f(y + 0.12)});\n"
                f"\\node[legN,anchor={cote}] at ({f(x)},{f(y + dy)}) {{{nom}}};\n")

    def verdict(y, texte):
        return f"\\node[legV,anchor=west,align=left] at (3.45,{f(y)}) {{{texte}}};\n"

    s = "\\node[legG,anchor=south west] at (-0.25,0.5) {E : émetteur ; R : récepteur ; flèche : vitesse};\n"
    y = 0.0
    s += E(0.3, y, "scooter") + "\\draw[flO] (0.5,0) -- (1.25,0);\n" + R(2.8, y, "piéton")
    s += verdict(y, "ils se rapprochent :\\\\plus aigu")
    y = -1.4
    s += f"\\draw[otInk!50,line width=0.6pt,rounded corners=3pt] (0.85,{f(y - 0.24)}) rectangle (1.95,{f(y + 0.24)});\n"
    s += E(1.15, y, "klaxon", "south", 0.32) + R(1.65, y, "pilote", "north", 0.32)
    s += f"\\draw[otInk!70,line width=1.0pt,-{{Stealth[length=2mm]}}] (2.1,{f(y)}) -- (2.85,{f(y)});\n"
    s += verdict(y, "pas de mouvement\\\\relatif : inchangé")
    y = -2.8
    s += R(0.3, y, "cycliste") + f"\\draw[flN] (0.5,{f(y)}) -- (1.25,{f(y)});\n" + E(2.8, y, "cloche")
    s += verdict(y, "ils se rapprochent :\\\\plus aigu")
    y = -4.0
    s += R(0.3, y, "passant") + E(1.9, y, "camion") + f"\\draw[flO] (2.1,{f(y)}) -- (2.85,{f(y)});\n"
    s += verdict(y, "ils s’éloignent :\\\\plus grave")
    y = -5.2
    s += R(0.3, y, "voiture 2") + f"\\draw[flN] (0.5,{f(y)}) -- (1.25,{f(y)});\n"
    s += E(1.9, y, "voiture 1") + f"\\draw[flO] (2.1,{f(y)}) -- (2.85,{f(y)});\n"
    s += verdict(y, "même vitesse :\\\\son inchangé")
    return fig(s)


# ====================================================================== a3 : quels fronts d'onde ?
A3 = {"vt": 0.4, "n": 4}


def fronts_q(s_rel, cor=False):
    """Crêtes émises aux instants -kT (k = 1..n), de rayon k v T, centrées en -k s_rel v T ; émetteur en 0, vers la droite."""
    vt, n = A3["vt"], A3["n"]
    # cadre de même taille pour les quatre choix, centré sur le contenu (cercles et flèche)
    xmin = min(-k * s_rel * vt - k * vt for k in range(1, n + 1))
    xmax = max(0.75, max(-k * s_rel * vt + k * vt for k in range(1, n + 1)))
    xc = (xmin + xmax) / 2
    s = f"\\useasboundingbox ({f(xc - 2.2)},-1.75) rectangle ({f(xc + 2.2)},1.75);\n" if not cor else ""
    for k in range(1, n + 1):
        s += f"\\draw[otNavy,line width=0.7pt] ({f(-k * s_rel * vt)},0) circle ({f(k * vt)});\n"
    if cor:
        for k in range(1, n + 1):
            s += f"\\fill[otInk!70] ({f(-k * s_rel * vt)},0) circle (1.1pt);\n"
    s += "\\fill[otOrange!85!black] (0,0) circle (2.6pt);\n"
    s += "\\draw[flO] (0.12,0) -- (0.75,0);\n"
    return s


def a3_corrige():
    s = fronts_q(0.4, cor=True)
    s += "\\node[legG,anchor=south,align=center] at (-0.64,1.66) {petits points : positions de l’émetteur\\\\aux émissions successives};\n"
    s += "\\node[legV,anchor=north east,align=right] at (-0.75,-1.7) {derrière : crêtes\\\\espacées, plus grave};\n"
    s += "\\node[legV,anchor=north west,align=left] at (-0.55,-1.7) {devant : crêtes\\\\serrées, plus aigu};\n"
    return fig(s)


# ====================================================================== a4 : la voiture de police
A4 = {"fE": 635.0, "kmh": 81.0, "K": 3.4, "x0": 0.2}
A4["vE"] = A4["kmh"] / 3.6                               # 22,5 m/s
A4["fR"] = A4["fE"] * V / (V - A4["vE"])                 # 680,0 Hz
A4["lam"] = V / A4["fE"]                                 # 0,535 m
A4["lamR"] = (V - A4["vE"]) / A4["fE"]                   # 0,500 m
A4["x"] = [A4["x0"] + k * A4["lam"] * A4["K"] for k in range(4)]
A4["xR"] = [A4["x0"] + k * A4["lamR"] * A4["K"] for k in range(4)]
POINTS["a4"] = A4


def a4_enonce():
    s = sol(-0.4, 7.0)
    s += voiture(1.2, 0.0, "otNavy", k=0.9)
    s += "\\filldraw[draw=otOrange!85!black,fill=otOrange!60,line width=0.6pt] (1.02,0.738) rectangle (1.3,0.88);\n"
    s += "\\node[legO,anchor=south] at (1.15,0.94) {sirène : $635$ Hz};\n"
    s += "\\draw[flO] (2.2,0.35) -- (3.3,0.35);\n"
    s += "\\node[legO,anchor=south] at (2.75,0.45) {$81\\ \\mathrm{km\\cdot h^{-1}}$};\n"
    s += personne(6.2, 0.0)
    s += "\\node[leg,anchor=south] at (6.2,1.05) {piéton immobile};\n"
    return fig(s)


def a4_corrige():
    s = "\\node[legG,anchor=south west] at (0,0.5) {sirène à l’arrêt};\n"
    s += cretes(A4["x"], 0.0)
    s += f"\\draw[coteN] ({f(A4['x'][0])},-0.55) -- ({f(A4['x'][1])},-0.55);\n"
    s += f"\\node[legN,anchor=north] at ({f((A4['x'][0] + A4['x'][1]) / 2)},-0.62) {{$\\lambda = 0{{,}}535$ m}};\n"
    y = -2.1
    s += f"\\node[legG,anchor=south west] at (0,{f(y + 0.5)}) {{devant la voiture qui roule}};\n"
    s += cretes(A4["xR"], y)
    s += f"\\draw[guide,dash pattern=on 2pt off 1.5pt] ({f(A4['x'][3])},-0.45) -- ({f(A4['x'][3])},{f(y - 0.4)});\n"
    s += f"\\draw[coteV] ({f(A4['xR'][0])},{f(y - 0.55)}) -- ({f(A4['xR'][1])},{f(y - 0.55)});\n"
    s += (f"\\node[legV,anchor=north west] at ({f(A4['xR'][0] - 0.15)},{f(y - 0.62)}) "
          f"{{$\\lambda_{{\\mathrm{{R}}}} = (v - v_{{\\mathrm{{E}}}})\\,T_{{\\mathrm{{E}}}} = 0{{,}}500$ m}};\n")
    s += (f"\\node[legV,anchor=north west] at ({f(A4['xR'][0] - 0.15)},{f(y - 1.12)}) "
          f"{{$f_{{\\mathrm{{R}}}} = \\dfrac{{v}}{{\\lambda_{{\\mathrm{{R}}}}}} = \\dfrac{{340}}{{0{{,}}500}} = 680$ Hz}};\n")
    return fig(s)


# ====================================================================== a5 : le bateau qui s'éloigne
A5 = {"fE": 504.0, "fR": 480.0}
A5["vE"] = V * (A5["fE"] - A5["fR"]) / A5["fR"]          # 17,0 m/s
POINTS["a5"] = A5


def a5_enonce():
    s = "\\filldraw[fill=otInk!20,draw=otInk!60,line width=0.6pt] (-0.3,-0.55) rectangle (1.2,0.2);\n"
    s += "\\node[legG,anchor=north] at (0.45,-0.6) {quai};\n"
    s += personne(0.5, 0.2, 0.9)
    s += "\\draw[otNavy!50,line width=0.8pt] (1.2,0) -- (7.2,0);\n"
    s += "\\node[legG,anchor=north] at (6.6,-0.08) {mer};\n"
    s += "\\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=0.7pt] (3.75,-0.12) -- (5.25,-0.12) -- (5.55,0.32) -- (3.45,0.32) -- cycle;\n"
    s += "\\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=0.7pt] (3.9,0.32) rectangle (4.75,0.72);\n"
    s += "\\filldraw[draw=otOrange!85!black,fill=otOrange!60,line width=0.6pt] (4.82,0.32) rectangle (4.98,0.6);\n"
    s += "\\node[legO,anchor=south] at (4.5,0.8) {corne de brume : $504$ Hz};\n"
    s += "\\draw[flO] (5.75,0.22) -- (6.85,0.22);\n"
    s += "\\node[leg,anchor=south west,align=left] at (-0.3,1.12) {sur le quai :\\\\$480$ Hz};\n"
    return fig(s)


def a5_corrige():
    fE, fR, vE = A5["fE"], A5["fR"], A5["vE"]
    corps = (f"\\addplot[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,domain=0:42] {{{fE:.0f}}};\n"
             f"\\addplot[otNavy,line width=1.3pt,domain=0:40,samples=80] {{{fE:.0f}*{V:.0f}/({V:.0f}+x)}};\n"
             f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,{fR:.0f}) -- (axis cs:{vE:.2f},{fR:.0f}) -- (axis cs:{vE:.2f},450);\n"
             f"\\fill[otGreenDark] (axis cs:{vE:.2f},{fR:.0f}) circle (2pt);\n"
             r"\node[legG,anchor=south east] at (axis cs:41.5,504.8) {$f_{\mathrm{E}} = 504$ Hz};" "\n"
             r"\node[legN,anchor=north east] at (axis cs:41.5,498) {éloignement : $f_{\mathrm{R}} = f_{\mathrm{E}}\,\frac{v}{v + v_{\mathrm{E}}}$};" "\n"
             r"\node[legV,anchor=north west] at (axis cs:0.8,478.5) {$f_{\mathrm{R}} = 480$ Hz};" "\n"
             f"\\node[legV,anchor=south west] at (axis cs:{vE + 0.8:.2f},451.5) {{$17{{,}}0\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n")
    return fig(r"\begin{axis}[otWeb, width=5.8cm, height=3.6cm, " + AXES
               + r"xmin=0, xmax=42, ymin=450, ymax=512, xtick={0,10,20,30,40}, ytick={460,480,500}, "
               r"xlabel={$v_{\mathrm{E}}$ ($\mathrm{m\cdot s^{-1}}$)}, ylabel={$f_{\mathrm{R}}$ (Hz)}]" "\n" + corps + "\\end{axis}\n")


# ====================================================================== spectres zoomés (b1, b4)
def spectre(l0, l1, K, raies, fond, pas, fmt, cor=None):
    """Deux bandes (laboratoire en haut, astre en bas) entre l0 et l1 nm, K cm/nm ; raies = (labo, astre)."""
    X = lambda lam: (lam - l0) * K
    w = X(l1)
    s = ""
    for (y, nom), lam in zip(((1.0, "laboratoire"), (0.0, nom_astre[0])), raies):
        s += f"\\filldraw[fill={fond},draw=otMuted,line width=0.4pt] (0,{f(y)}) rectangle ({f(w)},{f(y + 0.45)});\n"
        s += f"\\fill[black] ({f(X(lam) - 0.03)},{f(y)}) rectangle ({f(X(lam) + 0.03)},{f(y + 0.45)});\n"
        s += f"\\node[leg,anchor=south east] at ({f(w)},{f(y + 0.48)}) {{{nom}}};\n"
    s += f"\\draw[otMuted,line width=0.6pt] (0,-0.2) -- ({f(w)},-0.2);\n"
    lam = l0
    while lam <= l1 + 1e-9:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(X(lam))},-0.2) -- ({f(X(lam))},-0.28);\n"
        s += f"\\node[legG,anchor=north] at ({f(X(lam))},-0.3) {{${fmt(lam)}$}};\n"
        lam += pas
    s += f"\\node[legG,anchor=west] at ({f(w + 0.45)},-0.2) {{$\\lambda$ (nm)}};\n"
    if cor:
        s += cor(X)
    return s


nom_astre = ["étoile"]
B1 = {"lab": 486.1, "obs": 485.9, "l0": 485.6, "l1": 486.4, "K": 7.5}
POINTS["b1"] = B1


def virgule(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}")


def b1_corrige():
    nom_astre[0] = "étoile"

    def cor(X):
        xl, xo = X(B1["lab"]), X(B1["obs"])
        s = f"\\draw[guide,dash pattern=on 2pt off 1.5pt] ({f(xl)},1.0) -- ({f(xl)},0.0);\n"
        s += f"\\draw[flV] ({f(xl)},0.225) -- ({f(xo + 0.05)},0.225);\n"
        s += ("\\node[legV,anchor=north,align=center] at (3.0,-0.78) {$485{,}9$ nm $<$ $486{,}1$ nm : décalage vers le bleu,\\\\"
              "l’étoile s’approche de la Terre};\n")
        return s
    return fig(spectre(B1["l0"], B1["l1"], B1["K"], (B1["lab"], B1["obs"]), "cyan!22", 0.2,
                       lambda l: virgule(l), cor))


# ====================================================================== b3 : radar et limitation à 70 km/h
B3 = {"fE": 34.7e9, "df": 4.90e3, "lim": 70.0}
B3["u"] = B3["df"] * C / (2 * B3["fE"])                  # 21,18 m/s
B3["kmh"] = B3["u"] * 3.6                                # 76,25 km/h
B3["pente"] = 2 * B3["fE"] / C / 3.6 / 1000              # kHz par km/h
POINTS["b3"] = B3


def b3_enonce():
    s = sol(-0.7, 7.1)
    s += "\\draw[otInk!70,line width=0.8pt] (-0.25,0) -- (-0.25,0.55);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80] (-0.5,0.55) rectangle (0.0,1.05);\n"
    s += "\\node[leg,anchor=south west] at (-0.6,1.1) {radar : $f_{\\mathrm{E}} = 34{,}7$ GHz};\n"
    s += "\\draw[flN] (0.15,0.85) -- (3.7,0.85);\n"
    s += voiture(4.8, 0.0, "otOrange", k=0.9, sens=-1)
    s += "\\draw[flO] (3.75,0.3) -- (2.75,0.3);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (6.55,0) -- (6.55,0.72);\n"
    s += "\\filldraw[fill=white,draw=red!70!black,line width=1.8pt] (6.55,1.04) circle (0.3);\n"
    s += "\\node[leg,font=\\otRegular\\fontsize{9}{10}\\selectfont] at (6.55,1.04) {70};\n"
    return fig(s)


def b3_corrige():
    p, u = B3["pente"], B3["kmh"]
    corps = (f"\\addplot[otNavy,line width=1.3pt,domain=0:100,samples=2] {{{p:.6f}*x}};\n"
             f"\\draw[red!65!black,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:70,0) -- (axis cs:70,6.3);\n"
             r"\node[legR,anchor=south] at (axis cs:70,6.35) {limite : $70\ \mathrm{km\cdot h^{-1}}$};" "\n"
             f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,4.90) -- (axis cs:{u:.2f},4.90) -- (axis cs:{u:.2f},0);\n"
             f"\\fill[otGreenDark] (axis cs:{u:.2f},4.90) circle (2pt);\n"
             r"\node[legV,anchor=south west] at (axis cs:2,4.97) {$\Delta f = 4{,}90$ kHz};" "\n"
             f"\\node[legV,anchor=west,align=left] at (axis cs:{u + 2.5:.2f},1.6) {{$76\\ \\mathrm{{km\\cdot h^{{-1}}}}$ :\\\\excès de vitesse}};\n")
    return fig(r"\begin{axis}[otWeb, width=5.6cm, height=3.6cm, " + AXES
               + r"xmin=0, xmax=100, ymin=0, ymax=7, xtick={0,20,40,60,80,100}, ytick={0,2,4,6}, "
               r"xlabel={$v$ ($\mathrm{km\cdot h^{-1}}$)}, ylabel={$\Delta f$ (kHz)}]" "\n" + corps + "\\end{axis}\n")


# ====================================================================== b4 : la galaxie
B4 = {"lab": 486.1, "obs": 490.0, "l0": 485.0, "l1": 492.0, "K": 0.9}
B4["v"] = C * (B4["obs"] - B4["lab"]) / B4["lab"]        # 2,41e6 m/s
POINTS["b4"] = B4


def b4(cor):
    nom_astre[0] = "galaxie"

    def corr(X):
        xl, xo = X(B4["lab"]), X(B4["obs"])
        s = f"\\draw[guide,dash pattern=on 2pt off 1.5pt] ({f(xl)},1.0) -- ({f(xl)},0.0);\n"
        s += f"\\draw[coteV] ({f(xl)},0.225) -- ({f(xo)},0.225);\n"
        s += f"\\node[legV,anchor=south] at ({f((xl + xo) / 2)},0.5) {{$\\Delta\\lambda = 3{{,}}9$ nm}};\n"
        s += ("\\node[legV,anchor=north,align=center] at (3.15,-0.78) {vers les grandes longueurs d’onde (le rouge) :\\\\"
              "la galaxie s’éloigne}; \n")
        return s
    return fig(spectre(B4["l0"], B4["l1"], B4["K"], (B4["lab"], B4["obs"]), "otInk!6", 1.0,
                       lambda l: f"{l:.0f}", corr if cor else None))


# ====================================================================== b5 : échographie Doppler
B5 = {"fE": 7.5e6, "df": -6.0e3, "vus": 1540.0}
B5["u"] = abs(B5["df"]) * B5["vus"] / (2 * B5["fE"])     # 0,616 m/s
POINTS["b5"] = B5


def b5_corrige():
    s = radar(-0.45, 0.0)
    s += "\\node[leg,anchor=east] at (-0.5,0) {sonde};\n"
    s += "\\draw[flN] (0.15,0.15) -- (4.1,0.15);\n"
    s += "\\node[legN,anchor=south] at (2.2,0.24) {émis : $7{,}5$ MHz};\n"
    s += "\\draw[flV] (4.1,-0.2) -- (0.15,-0.2);\n"
    s += "\\node[legV,anchor=north] at (2.2,-0.3) {renvoyés : $\\Delta f = -6{,}0$ kHz};\n"
    s += "\\filldraw[fill=red!35,draw=red!65!black,line width=0.7pt] (4.55,0) ellipse (0.26 and 0.17);\n"
    s += "\\draw[red!65!black,line width=1.1pt,-{Stealth[length=2.2mm]}] (4.95,0) -- (5.75,0);\n"
    s += "\\node[legR,anchor=south] at (4.9,0.3) {globule rouge};\n"
    s += "\\node[legR,anchor=north] at (5.35,-0.12) {$u$};\n"
    s += ("\\node[legV,anchor=north,align=left] at (2.4,-0.85) {1. le globule reçoit l’onde : récepteur mobile ;\\\\"
          "2. il la renvoie : émetteur mobile ;\\\\"
          "deux décalages : $|\\Delta f| = \\dfrac{2\\,f_{\\mathrm{E}}\\,u}{v_{\\mathrm{us}}}$\\\\"
          "d’où $u \\approx 0{,}62\\ \\mathrm{m\\cdot s^{-1}}$};\n")
    return fig(s)


# ====================================================================== c1 : buzzer grave ou aigu
C1 = {"vE": 0.80, "f1": 400.0, "f2": 6000.0, "K": 0.3}
C1["d1"] = C1["f1"] * VT / (VT - C1["vE"]) - C1["f1"]   # 0,94 Hz
C1["d2"] = C1["f2"] * VT / (VT - C1["vE"]) - C1["f2"]   # 14,0 Hz
POINTS["c1"] = C1


def c1_corrige():
    K = C1["K"]
    s = ""
    for y, f0, fE, dF, titre, note in (
            (0.0, 396.0, C1["f1"], C1["d1"], "buzzer de $400$ Hz",
             "décalage de $0{,}9$ Hz, plus petit que l’incertitude :\\\\mesure impossible"),
            (-3.0, 5996.0, C1["f2"], C1["d2"], "buzzer de $6\\,000$ Hz",
             "décalage de $14$ Hz, bien plus grand que $1$ Hz :\\\\mesure fiable")):
        X = lambda fr, f0=f0: (fr - f0) * K
        fR = fE + dF
        s += f"\\node[leg,anchor=south west] at (0,{f(y + 1.15)}) {{{titre}}};\n"
        s += f"\\draw[otMuted,line width=0.6pt] (0,{f(y)}) -- (6.0,{f(y)});\n"
        for j in range(6):
            fr = f0 + 4 * j
            s += f"\\draw[otMuted,line width=0.5pt] ({f(X(fr))},{f(y)}) -- ({f(X(fr))},{f(y - 0.08)});\n"
            nb = f"{fr:,.0f}".replace(",", "\\,")
            s += f"\\node[legG,anchor=north] at ({f(X(fr))},{f(y - 0.1)}) {{${nb}$}};\n"
        s += f"\\node[legG,anchor=west] at (6.6,{f(y)}) {{$f$ (Hz)}};\n"
        for fr, h, coul, lab, anc in ((fE, 0.55, "otNavy", "$f_{\\mathrm{E}}$", "south"),
                                      (fR, 0.3, "otOrange!85!black", "$f_{\\mathrm{R}}$", "west")):
            x = X(fr)
            s += f"\\draw[{coul},line width=0.5pt,dash pattern=on 1.5pt off 1pt] ({f(x)},{f(y)}) -- ({f(x)},{f(y + h)});\n"
            s += (f"\\draw[{coul},line width=0.9pt] ({f(X(fr - 1))},{f(y + h)}) -- ({f(X(fr + 1))},{f(y + h)}) "
                  f"({f(X(fr - 1))},{f(y + h - 0.07)}) -- ({f(X(fr - 1))},{f(y + h + 0.07)}) "
                  f"({f(X(fr + 1))},{f(y + h - 0.07)}) -- ({f(X(fr + 1))},{f(y + h + 0.07)});\n")
            s += f"\\fill[{coul}] ({f(x)},{f(y + h)}) circle (1.8pt);\n"
            if anc == "south":
                s += f"\\node[leg,text={coul},anchor=south] at ({f(x)},{f(y + h + 0.1)}) {{{lab}}};\n"
            else:
                s += f"\\node[leg,text={coul},anchor=west] at ({f(X(fr + 1) + 0.1)},{f(y + h)}) {{{lab}}};\n"
        s += f"\\node[legV,anchor=north,align=center] at (3.0,{f(y - 0.55)}) {{{note}}};\n"
    s += "\\node[legG,anchor=north] at (3.0,-4.45) {barres : incertitude de $\\pm 1$ Hz de l’application};\n"
    return fig(s)


# ====================================================================== c2 : le montage
def c2_enonce():
    s = sol(-0.2, 6.3)
    s += "\\filldraw[fill=otNavy!20,draw=otNavy,line width=0.7pt] (0.4,0.12) rectangle (1.4,0.45);\n"
    s += "\\filldraw[fill=otInk!75,draw=otInk] (0.6,0.08) circle (0.08) (1.2,0.08) circle (0.08);\n"
    s += "\\filldraw[draw=otOrange!85!black,fill=otOrange!50,line width=0.6pt] (0.78,0.45) rectangle (1.02,0.62);\n"
    s += "\\node[legO,anchor=south] at (0.9,0.68) {buzzer};\n"
    s += "\\draw[flO] (1.6,0.3) -- (2.4,0.3);\n"
    for x, nom in ((3.0, "A"), (4.8, "B")):
        s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({x},-0.15) -- ({x},0.75);\n"
        s += f"\\node[legG,anchor=south] at ({x},0.78) {{repère {nom}}};\n"
    s += "\\draw[cote] (3.0,-0.35) -- (4.8,-0.35);\n"
    s += "\\node[legG,anchor=north] at (3.9,-0.42) {distance $AB$ connue};\n"
    s += "\\draw[otInk!70,line width=0.8pt] (6.6,-0.3) -- (6.6,0.45);\n"
    s += "\\filldraw[draw=otInk!70,fill=otInk!20,line width=0.6pt,rounded corners=2pt] (6.42,0.45) rectangle (6.78,1.1);\n"
    s += "\\node[leg,anchor=south,align=center] at (6.6,1.15) {smartphone\\\\(analyse spectrale)};\n"
    s += "\\node[legG,anchor=north] at (1.2,-0.08) {rail horizontal};\n"
    return fig(s)


# ====================================================================== c3 : l'automobiliste et la sonnerie
C3 = {"fE": 1200.0, "kmh": 45.0, "dt": 0.010, "x0": 0.22, "K": 1.75}
C3["vR"] = C3["kmh"] / 3.6                                    # 12,5 m/s
C3["fR"] = C3["fE"] * (V + C3["vR"]) / V                      # 1 244,1 Hz
C3["lam"] = V / C3["fE"]                                      # 0,2833 m
C3["L0"] = V * C3["dt"]                                       # 3,40 m
C3["L1"] = (V + C3["vR"]) * C3["dt"]                          # 3,525 m
C3["cretes"] = [C3["x0"] + k * C3["lam"] for k in range(13)]
POINTS["c3"] = C3


def c3_enonce():
    s = sol(-0.4, 7.2)
    s += voiture(1.2, 0.0, "otNavy", k=0.9)
    s += "\\draw[flN] (2.2,0.35) -- (3.3,0.35);\n"
    s += "\\node[legN,anchor=south] at (2.75,0.45) {$45\\ \\mathrm{km\\cdot h^{-1}}$};\n"
    s += "\\draw[otInk!70,line width=0.8pt] (6.2,0) -- (6.2,1.25);\n"
    s += "\\draw[red!65!black,line width=2.2pt] (5.92,0.78) -- (6.48,1.12) (5.92,1.12) -- (6.48,0.78);\n"
    s += "\\filldraw[draw=otOrange!85!black,fill=otOrange!60,line width=0.6pt] (6.04,1.25) arc[start angle=180,end angle=0,radius=0.16] -- cycle;\n"
    s += "\\node[legO,anchor=south] at (6.0,1.5) {sonnerie fixe : $1\\,200$ Hz};\n"
    s += "\\node[legG,anchor=north] at (6.2,-0.08) {passage à niveau};\n"
    return fig(s)


def c3_corrige():
    K = C3["K"]
    s = "\\node[legG,anchor=south west] at (-1.3,1.1) {crêtes à $t = 0$, à l’échelle ; durée $\\Delta t = 10$ ms};\n"
    s += "\\fill[otNavy] (-0.12,-0.12) rectangle (0.12,0.12);\n"
    s += "\\node[legN,anchor=east] at (-0.2,0) {voiture};\n"
    s += "\\draw[flN] (-0.1,0.58) -- (0.55,0.58);\n"
    s += cretes([x * K for x in C3["cretes"]], 0.0, sens=-1)
    s += "\\draw[flN] (6.85,0.0) -- (6.5,0.0);\n"
    s += "\\node[legG,anchor=west] at (6.9,0.0) {son};\n"
    x0, x1 = C3["L0"] * K, C3["L1"] * K
    s += f"\\draw[coteN] (0,-0.75) -- ({f(x0)},-0.75);\n"
    s += (f"\\node[legN,anchor=north west] at (0,-0.82) "
          f"{{$v\\,\\Delta t = 3{{,}}40$ m $= 12\\,\\lambda$ (voiture à l’arrêt)}};\n")
    s += f"\\draw[coteV] (0,-1.55) -- ({f(x1)},-1.55);\n"
    s += (f"\\node[legV,anchor=north west,align=left] at (0,-1.62) "
          f"{{$(v + v_{{\\mathrm{{R}}}})\\,\\Delta t = 3{{,}}525$ m $= 12{{,}}44\\,\\lambda$ (en roulant)\\\\[4pt]"
          f"$f_{{\\mathrm{{R}}}} = \\dfrac{{12{{,}}44}}{{0{{,}}010\\ \\mathrm{{s}}}} \\approx 1\\,244$ Hz}};\n")
    s += f"\\draw[otGreenDark,line width=0.6pt] ({f(x0)},0.45) -- ({f(x0)},-1.42);\n"
    s += f"\\draw[otGreenDark,line width=0.6pt] ({f(x1)},0.45) -- ({f(x1)},-1.42);\n"
    s += f"\\draw[otGreenDark,line width=2.2pt] ({f(x0)},0.45) -- ({f(x1)},0.45);\n"
    s += f"\\node[legV,anchor=south east] at ({f(x1 + 0.05)},0.55) {{$v_{{\\mathrm{{R}}}}\\,\\Delta t = 0{{,}}125$ m}};\n"
    return fig(s)


# ====================================================================== c4 : programme Python
C4 = {"fE": 800.0, "v": VT, "vitesses": (5, 15, 25)}
C4["exact"] = [C4["fE"] * C4["v"] / (C4["v"] - u) - C4["fE"] for u in C4["vitesses"]]
C4["approx"] = [C4["fE"] * u / C4["v"] for u in C4["vitesses"]]
POINTS["c4"] = C4


def c4_corrige():
    fE, v = C4["fE"], C4["v"]
    corps = (f"\\addplot[otMuted,line width=0.9pt,dash pattern=on 3pt off 2pt,domain=0:30,samples=2] {{{fE:.0f}*x/{v:.0f}}};\n"
             f"\\addplot[otNavy,line width=1.3pt,domain=0:30,samples=60] {{{fE:.0f}*x/({v:.0f}-x)}};\n")
    for u, d in zip(C4["vitesses"], C4["exact"]):
        corps += f"\\fill[otGreenDark] (axis cs:{u},{d:.3f}) circle (2pt);\n"
        corps += f"\\node[legV,anchor=south east] at (axis cs:{u - 0.4:.1f},{d + 2.5:.2f}) {{${round(d)}$}};\n"
    return fig(r"\begin{axis}[otWeb, width=5.6cm, height=3.8cm, " + AXES
               + r"xmin=0, xmax=31, ymin=0, ymax=87, xtick={0,5,...,30}, ytick={0,20,40,60,80}, "
               r"xlabel={$v_{\mathrm{E}}$ ($\mathrm{m\cdot s^{-1}}$)}, ylabel={$f_{\mathrm{a}} - f_{\mathrm{E}}$ (Hz)}]" "\n"
               + corps + "\\end{axis}\n"
               r"\node[legG,anchor=north,align=center] at (2.8,-0.75) {trait plein : écart exact, affiché par le programme ;\\"
               r"pointillés : approximation $f_{\mathrm{E}}\,\frac{v_{\mathrm{E}}}{v}$, un peu trop petite};" "\n")


# ====================================================================== c5 : précision de la mesure
C5 = {"fE": 3430.0, "vE": 0.50, "u": 1.0, "K": 12.0}
C5["df"] = C5["fE"] * VT / (VT - C5["vE"]) - C5["fE"]   # 5,0 Hz
C5["vmin"] = VT * (C5["df"] - C5["u"]) / C5["fE"]        # 0,40 m/s
C5["vmax"] = VT * (C5["df"] + C5["u"]) / C5["fE"]        # 0,60 m/s
POINTS["c5"] = C5


def c5_corrige():
    K, v0 = C5["K"], 0.30
    X = lambda u: (u - v0) * K
    s = "\\draw[otMuted,line width=0.6pt] (0,0) -- (4.8,0);\n"
    for j in range(5):
        u = 0.30 + 0.10 * j
        s += f"\\draw[otMuted,line width=0.5pt] ({f(X(u))},0) -- ({f(X(u))},-0.08);\n"
        s += f"\\node[legG,anchor=north] at ({f(X(u))},-0.1) {{${virgule(u, 2)}$}};\n"
    s += "\\node[legG,anchor=west] at (5.25,0) {$v_{\\mathrm{E}}$ ($\\mathrm{m\\cdot s^{-1}}$)};\n"
    a, b = X(C5["vmin"]), X(C5["vmax"])
    s += f"\\draw[otGreenDark,line width=2.2pt] ({f(a)},0.35) -- ({f(b)},0.35);\n"
    s += f"\\draw[otGreenDark,line width=0.8pt] ({f(a)},0.2) -- ({f(a)},0.5) ({f(b)},0.2) -- ({f(b)},0.5);\n"
    s += f"\\fill[otGreenDark] ({f(X(0.5))},0.35) circle (2.2pt);\n"
    s += f"\\node[legG,anchor=south] at ({f(a)},0.55) {{$\\Delta f = 4$ Hz}};\n"
    s += f"\\node[legG,anchor=south] at ({f(b)},0.55) {{$\\Delta f = 6$ Hz}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.4,-0.6) {$\\Delta f = 5{,}0 \\pm 1$ Hz : $v_{\\mathrm{E}}$ entre "
          "$0{,}40$ et $0{,}60\\ \\mathrm{m\\cdot s^{-1}}$,\\\\soit $0{,}50\\ \\mathrm{m\\cdot s^{-1}}$ à $\\pm 20\\ \\%$ près};\n")
    return fig(s)


# ====================================================================== épreuve : le drone de livraison
EX = {"fa": 714.0, "fe": 658.0, "v": VT, "v35": 352.0, "fR": 10.525e9, "dfR": 1010.0}
EX["vE"] = EX["v"] * (EX["fa"] - EX["fe"]) / (EX["fa"] + EX["fe"])          # 14,0 m/s
EX["fE"] = 2 * EX["fa"] * EX["fe"] / (EX["fa"] + EX["fe"])                    # 684,9 Hz
EX["vE35"] = EX["v35"] * (EX["fa"] - EX["fe"]) / (EX["fa"] + EX["fe"])        # 14,37 m/s
EX["u"] = EX["dfR"] * C / (2 * EX["fR"])                                      # 14,39 m/s
EX["la"], EX["le"] = EX["v"] / EX["fa"], EX["v"] / EX["fe"]                   # 0,480 et 0,521 m
EX["K1"] = 2.0
POINTS["ex"] = EX


def ex_enonce():
    s = sol(-0.4, 7.5)
    s += drone(1.2, 1.3)
    s += "\\node[legO,anchor=south] at (1.2,1.62) {drone};\n"
    s += "\\draw[flO] (2.2,1.3) -- (3.2,1.3);\n"
    s += "\\node[legO,anchor=south] at (2.7,1.38) {$v_{\\mathrm{E}}$};\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (3.35,1.3) -- (7.4,1.3);\n"
    s += "\\node[legG,anchor=south] at (5.9,1.36) {trajectoire rectiligne};\n"
    s += micro(5.1, 0.0, 0.62)
    s += "\\node[leg,anchor=north] at (5.1,-0.08) {micro fixe};\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80] (6.55,0) rectangle (7.05,0.45);\n"
    s += "\\node[leg,anchor=north] at (6.8,-0.08) {radar};\n"
    s += "\\node[legG,anchor=north] at (2.0,-0.08) {piste d’essai};\n"
    return fig(s)


def x1_corrige():
    K = EX["K1"]
    xa = [k * EX["la"] * K for k in (1, 2, 3)]
    xe = [-k * EX["le"] * K for k in (1, 2, 3)]
    s = "\\fill[otOrange!85!black] (0,0) circle (0.13);\n"
    s += "\\node[legO,anchor=north] at (0,-0.2) {drone};\n"
    s += "\\draw[flO] (0.18,0) -- (0.72,0);\n"
    s += cretes(xa, 0.0, sens=1) + cretes(xe, 0.0, sens=-1)
    s += f"\\node[legG,anchor=south,align=center] at ({f(xa[1])},0.5) {{devant :\\\\crêtes resserrées}};\n"
    s += f"\\node[legG,anchor=south,align=center] at ({f(xe[1])},0.5) {{derrière :\\\\crêtes espacées}};\n"
    s += f"\\draw[coteV] ({f(xa[0])},-0.62) -- ({f(xa[1])},-0.62);\n"
    s += f"\\node[legV,anchor=north] at ({f((xa[0] + xa[1]) / 2)},-0.68) {{$\\lambda_{{\\mathrm{{a}}}} = 0{{,}}480$ m}};\n"
    s += f"\\draw[coteV] ({f(xe[1])},-0.62) -- ({f(xe[0])},-0.62);\n"
    s += f"\\node[legV,anchor=north] at ({f((xe[0] + xe[1]) / 2)},-0.68) {{$\\lambda_{{\\mathrm{{e}}}} = 0{{,}}521$ m}};\n"
    s += f"\\node[legV,anchor=north] at ({f((xa[0] + xa[1]) / 2)},-1.15) {{$f_{{\\mathrm{{a}}}} = \\frac{{v}}{{\\lambda_{{\\mathrm{{a}}}}}} = 714$ Hz}};\n"
    s += f"\\node[legV,anchor=north] at ({f((xe[0] + xe[1]) / 2)},-1.15) {{$f_{{\\mathrm{{e}}}} = \\frac{{v}}{{\\lambda_{{\\mathrm{{e}}}}}} = 658$ Hz}};\n"
    POINTS["x1"] = {"xa": xa, "xe": xe}
    return fig(s)


def x3_corrige():
    corps = (r"\addplot[otNavy,line width=1.3pt,domain=0:8,samples=200] {686-28*tanh((x-4)/0.35)};" "\n"
             r"\draw[guide,dash pattern=on 2pt off 1.5pt] (axis cs:4,664) -- (axis cs:4,708);" "\n"
             r"\node[legG,anchor=west] at (axis cs:4.1,703) {passage};" "\n"
             r"\node[legN,anchor=south west] at (axis cs:0.15,716) {approche : $f_{\mathrm{a}} = 714$ Hz};" "\n"
             r"\node[legN,anchor=north east] at (axis cs:7.85,656) {éloignement : $f_{\mathrm{e}} = 658$ Hz};" "\n")
    return fig(r"\begin{axis}[otWeb, width=5.8cm, height=3.6cm, " + AXES
               + r"xmin=0, xmax=8, ymin=640, ymax=730, xtick={0,2,4,6,8}, ytick={650,670,690,710}, "
               r"xlabel={$t$ (s)}, ylabel={$f$ (Hz)}]" "\n" + corps + "\\end{axis}\n"
               r"\node[legV,anchor=north] at (2.9,-0.75) {$v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{a}} - f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}} = 343 \times \dfrac{56}{1\,372} = 14{,}0\ \mathrm{m\cdot s^{-1}}$};" "\n")


def x4_corrige():
    K, f0 = 0.09, 650.0
    X = lambda fr: (fr - f0) * K
    s = "\\draw[otMuted,line width=0.6pt] (0,0) -- (6.3,0);\n"
    for j in range(8):
        fr = f0 + 10 * j
        s += f"\\draw[otMuted,line width=0.5pt] ({f(X(fr))},0) -- ({f(X(fr))},-0.08);\n"
        s += f"\\node[legG,anchor=north] at ({f(X(fr))},-0.1) {{${fr:.0f}$}};\n"
    s += "\\node[legG,anchor=west] at (6.75,0) {$f$ (Hz)};\n"
    for fr, coul, lab in ((EX["fe"], "otNavy", "$f_{\\mathrm{e}} = 658$"),
                          (EX["fE"], "otGreenDark", "$f_{\\mathrm{E}} \\approx 685$"),
                          (EX["fa"], "otOrange!85!black", "$f_{\\mathrm{a}} = 714$")):
        s += f"\\draw[{coul},line width=0.9pt] ({f(X(fr))},0) -- ({f(X(fr))},0.45);\n"
        s += f"\\fill[{coul}] ({f(X(fr))},0.45) circle (1.8pt);\n"
        s += f"\\node[leg,text={coul},anchor=south] at ({f(X(fr))},0.55) {{{lab}}};\n"
    s += f"\\draw[coteV] ({f(X(EX['fe']))},1.15) -- ({f(X(EX['fE']))},1.15);\n"
    s += f"\\draw[coteV] ({f(X(EX['fE']))},1.15) -- ({f(X(EX['fa']))},1.15);\n"
    s += f"\\node[legV,anchor=south] at ({f((X(EX['fe']) + X(EX['fE'])) / 2)},1.22) {{$27$ Hz}};\n"
    s += f"\\node[legV,anchor=south] at ({f((X(EX['fE']) + X(EX['fa'])) / 2)},1.22) {{$29$ Hz}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (3.15,-0.6) {$f_{\\mathrm{E}} = \\dfrac{2\\,f_{\\mathrm{a}}\\,f_{\\mathrm{e}}}"
          "{f_{\\mathrm{a}} + f_{\\mathrm{e}}}$ : un peu plus proche de $f_{\\mathrm{e}}$ que de $f_{\\mathrm{a}}$};\n")
    return fig(s)


def x5_corrige():
    s = radar(-0.45, 0.0)
    s += "\\node[leg,anchor=east] at (-0.5,0) {radar};\n"
    s += "\\draw[flN] (0.15,0.15) -- (4.2,0.15);\n"
    s += "\\node[legN,anchor=south] at (2.25,0.24) {émise : $f_{\\mathrm{radar}} = 10{,}525$ GHz};\n"
    s += "\\draw[flV] (4.2,-0.2) -- (0.15,-0.2);\n"
    s += "\\node[legV,anchor=north] at (2.25,-0.3) {réfléchie : $\\Delta f = +1\\,010$ Hz};\n"
    s += drone(5.3, -0.05)
    s += "\\draw[flO] (5.75,0.62) -- (4.85,0.62);\n"
    s += "\\node[legO,anchor=south] at (5.3,0.7) {le drone approche};\n"
    s += ("\\node[legV,anchor=north] at (2.4,-0.85) {$u = \\dfrac{\\Delta f\\,c}{2\\,f_{\\mathrm{radar}}} = "
          "\\dfrac{1\\,010 \\times 3{,}00 \\times 10^{8}}{2 \\times 10{,}525 \\times 10^{9}} \\approx 14{,}4\\ \\mathrm{m\\cdot s^{-1}}$};\n")
    return fig(s)


def x7_corrige():
    K, v0 = 4.0, 13.6
    X = lambda u: (u - v0) * K
    s = "\\draw[otMuted,line width=0.6pt] (0,0) -- (4.8,0);\n"
    for j in range(7):
        u = v0 + 0.2 * j
        s += f"\\draw[otMuted,line width=0.5pt] ({f(X(u))},0) -- ({f(X(u))},-0.08);\n"
        s += f"\\node[legG,anchor=north] at ({f(X(u))},-0.1) {{${virgule(u)}$}};\n"
    s += "\\node[legG,anchor=west] at (5.25,0) {$v_{\\mathrm{E}}$ ($\\mathrm{m\\cdot s^{-1}}$)};\n"
    for y, u, coul, lab in ((1.3, EX["vE"], "otOrange!85!black", "son, $v = 343\\ \\mathrm{m\\cdot s^{-1}}$ : $14{,}0$"),
                            (0.85, EX["vE35"], "otGreenDark", "son, $v = 352\\ \\mathrm{m\\cdot s^{-1}}$ : $14{,}4$"),
                            (0.4, EX["u"], "otNavy", "radar : $14{,}4$")):
        s += f"\\draw[{coul},line width=0.5pt,dash pattern=on 1.5pt off 1pt] ({f(X(u))},0) -- ({f(X(u))},{f(y)});\n"
        s += f"\\fill[{coul}] ({f(X(u))},{f(y)}) circle (2pt);\n"
        s += f"\\node[leg,text={coul},anchor=west] at ({f(X(u) + 0.15)},{f(y)}) {{{lab}}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.4,-0.6) {écart avec le radar : $2{,}7\\ \\%$ avec $343\\ \\mathrm{m\\cdot s^{-1}}$,\\\\"
          "$0{,}2\\ \\%$ avec la vitesse du son à $35\\ ^\\circ$C};\n")
    POINTS["x7"] = {"X": [X(EX["vE"]), X(EX["vE35"]), X(EX["u"])]}
    return fig(s)


def x8_corrige():
    fE, v, u = EX["fE"], EX["v35"], EX["vE35"]
    d1 = fE * u / (v - u)
    d2 = fE * 2 * u / (v - 2 * u)
    POINTS["x8"] = {"d1": d1, "d2": d2}
    corps = (f"\\addplot[otMuted,line width=0.9pt,dash pattern=on 3pt off 2pt,domain=0:32,samples=2] {{{d1 / u:.5f}*x}};\n"
             f"\\addplot[otNavy,line width=1.3pt,domain=0:32,samples=60] {{{fE:.3f}*x/({v:.0f}-x)}};\n"
             f"\\fill[otNavy] (axis cs:{u:.3f},{d1:.3f}) circle (2pt);\n"
             f"\\node[legN,anchor=south east] at (axis cs:{u - 0.6:.2f},{d1 + 2:.2f}) {{$29{{,}}1$}};\n"
             f"\\fill[otGreenDark] (axis cs:{2 * u:.3f},{d2:.3f}) circle (2pt);\n"
             f"\\node[legV,anchor=south east] at (axis cs:{2 * u - 0.6:.2f},{d2 + 2:.2f}) {{$60{{,}}9$}};\n"
             f"\\draw[otMuted,line width=0.8pt] (axis cs:{2 * u:.3f},{2 * d1:.3f}) circle (2pt);\n"
             f"\\node[legG,anchor=north west] at (axis cs:{2 * u + 0.5:.2f},{2 * d1 - 1.5:.2f}) {{$58{{,}}3$}};\n")
    return fig(r"\begin{axis}[otWeb, width=5.6cm, height=3.8cm, " + AXES
               + r"xmin=0, xmax=33, ymin=0, ymax=87, xtick={0,10,20,30}, ytick={0,20,40,60,80}, "
               r"xlabel={$v_{\mathrm{E}}$ ($\mathrm{m\cdot s^{-1}}$)}, ylabel={$f_{\mathrm{a}} - f_{\mathrm{E}}$ (Hz)}]" "\n"
               + corps + "\\end{axis}\n"
               r"\node[legV,anchor=north,align=center] at (2.8,-0.75) {vitesse doublée : écart de $60{,}9$ Hz,\\"
               r"et non $2 \times 29{,}1 = 58{,}3$ Hz (pointillés)};" "\n")


# ====================================================================== enregistrement
FIGURES["a1_enonce"], FIGURES["a1_corrige"] = a1_enonce(), a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
for _n, _s in zip("abcd", (0.4, 0.0, -0.4, 1.0)):
    FIGURES[f"a3_{_n}"] = fig(fronts_q(_s))
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_enonce"], FIGURES["a4_corrige"] = a4_enonce(), a4_corrige()
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5_enonce(), a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b3_enonce"], FIGURES["b3_corrige"] = b3_enonce(), b3_corrige()
FIGURES["b4_enonce"], FIGURES["b4_corrige"] = b4(False), b4(True)
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_enonce"] = c2_enonce()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3_enonce(), c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

# le vert est réservé aux corrigés (et le contrôle commun repère le vert par « otGreenDark »)
for _nom in [n for n in FIGURES if n.endswith("_corrige")]:
    FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
for _nom, _code in FIGURES.items():
    if not _nom.endswith("_corrige"):
        assert all(m not in _code for m in ("legV", "otGreen", "coteV", "flV")), _nom
