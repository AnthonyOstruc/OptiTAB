# -*- coding: utf-8 -*-
r"""Figures du quiz « Mesures et incertitudes » (physique-chimie Terminale, notion 458).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, gradu).
Toutes les positions sont CALCULÉES à partir des valeurs (axes gradués, histogrammes, intervalles x ± 2u, barres
d'incertitudes relatives, triangle des incertitudes) ; mesures en bleu marine, références en orange, corrigés en
vert ; énoncés sans vert. Valeurs dans POINTS, relues par verif_quiz.py.
"""
import importlib.util
from math import sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig458_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  guide/.style={otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  guideO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt},
  axeH/.style={otInk!80,line width=0.7pt,-{Stealth[length=2mm]}},
}
"""
FIGURES = {}
POINTS = {}

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"y label style={at={(rel axis cs:0,1)},anchor=south}, ylabel style={rotate=-90}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, clip=false, xmajorgrids=false, ymajorgrids=false, "
        r"/pgf/number format/use comma, /pgf/number format/1000 sep={\,}, "
        r"every tick label/.append style={font=\otRegular\fontsize{9}{11}\selectfont}, ")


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


class Echelle:
    """Axe horizontal gradué : valeurs vmin → vmax dessinées de x0 à x1 (cm), à l'ordonnée y."""

    def __init__(self, vmin, vmax, x0=0.0, x1=8.0, y=0.0):
        self.vmin, self.vmax, self.x0, self.x1, self.y = vmin, vmax, x0, x1, y

    def X(self, val):
        return self.x0 + (val - self.vmin) / (self.vmax - self.vmin) * (self.x1 - self.x0)

    def trace(self, graduations, nd, unite, pas_etiquette=1):
        s = f"\\draw[axeH] {p(self.x0 - 0.15, self.y)} -- {p(self.x1 + 0.35, self.y)};\n"
        for k, g in enumerate(graduations):
            x = self.X(g)
            s += f"\\draw[otInk!80,line width=0.6pt] {p(x, self.y - 0.07)} -- {p(x, self.y + 0.07)};\n"
            if k % pas_etiquette == 0:
                s += f"\\node[gradu,anchor=north] at {p(x, self.y - 0.1)} {{{v(g, nd)}}};\n"
        s += f"\\node[gradu,anchor=north west] at {p(self.x1 + 0.1, self.y - 0.1)} {{{unite}}};\n"
        return s


def grad(a, b, pas):
    n = round((b - a) / pas)
    return [a + k * pas for k in range(n + 1)]


def intervalle(E, centre, demi, y, style, ep=0.16):
    """Barre d'intervalle [centre − demi ; centre + demi] avec ses deux butées et le point central."""
    xa, xb, xc = E.X(centre - demi), E.X(centre + demi), E.X(centre)
    s = f"\\draw[{style},line width=1.6pt] {p(xa, y)} -- {p(xb, y)};\n"
    s += f"\\draw[{style},line width=1.0pt] {p(xa, y - ep)} -- {p(xa, y + ep)};\n\\draw[{style},line width=1.0pt] {p(xb, y - ep)} -- {p(xb, y + ep)};\n"
    s += f"\\fill[{style}] {p(xc, y)} circle (2.6pt);\n"
    return s


# ====================================================================== quiz 1
A1 = {"vraie": 25.0, "decal": 0.4,
      "mesures": {25.32: 1, 25.34: 1, 25.36: 2, 25.38: 3, 25.40: 6, 25.42: 3, 25.44: 2, 25.46: 1, 25.48: 1}}


def a1_corrige():
    E = Echelle(24.9, 25.7, 0.3, 7.5, 0.0)
    s = E.trace(grad(24.9, 25.6, 0.1), 1, "$m$ (g)")
    for m, n in A1["mesures"].items():
        for k in range(n):
            s += f"\\fill[otNavy] {p(E.X(m), 0.2 + 0.19 * k)} circle (2.2pt);\n"
    n = sum(A1["mesures"].values())
    moy = sum(m * c for m, c in A1["mesures"].items()) / n
    xv, xm = E.X(A1["vraie"]), E.X(moy)
    s += f"\\draw[guideO] {p(xv, 0)} -- {p(xv, 2.0)};\n\\node[legO,anchor=south] at {p(xv, 2.05)} {{masse vraie $25{{,}}0$ g}};\n"
    s += f"\\draw[guideV] {p(xm, 1.35)} -- {p(xm, 2.0)};\n\\node[legV,anchor=south] at {p(xm, 2.05)} {{moyenne $25{{,}}4$ g}};\n"
    s += f"\\draw[coteV] {p(xv, 1.7)} -- {p(xm, 1.7)};\n"
    s += f"\\node[legV,anchor=north] at {p((xv + xm) / 2, 1.62)} {{décalage de $0{{,}}4$ g}};\n"
    s += f"\\node[legN,anchor=west,align=left] at {p(E.X(25.5), 0.55)} {{les $20$ pesées\\\\(points bleus)}};\n"
    POINTS["a1"] = {"moy": moy, "n": n}
    return fig(s)


A2 = {"classes": [(41, 1), (42, 3), (43, 6), (44, 5), (45, 3), (46, 2)]}


def a2_fig(cor):
    kx, ky, x0 = 1.0, 0.42, 0.6
    s = f"\\draw[otInk!80,line width=0.7pt,-{{Stealth[length=2mm]}}] {p(x0 - 0.2, 0)} -- {p(x0 + 6 * kx + 0.5, 0)};\n"
    s += f"\\draw[otInk!80,line width=0.7pt,-{{Stealth[length=2mm]}}] {p(x0 - 0.2, 0)} -- {p(x0 - 0.2, 6 * ky + 0.75)};\n"
    for k in range(0, 7):
        s += f"\\draw[otInk!80,line width=0.6pt] {p(x0 - 0.27, k * ky)} -- {p(x0 - 0.13, k * ky)};\n"
        s += f"\\node[gradu,anchor=east] at {p(x0 - 0.3, k * ky)} {{{k}}};\n"
    s += f"\\node[gradu,anchor=south] at {p(x0 - 0.2, 6 * ky + 0.8)} {{effectif}};\n"
    for i, (val, n) in enumerate(A2["classes"]):
        xa = x0 + i * kx + 0.1
        s += f"\\filldraw[fill=otNavy!30,draw=otNavy,line width=0.7pt] {p(xa, 0)} rectangle {p(xa + kx - 0.2, n * ky)};\n"
        s += f"\\node[legN,anchor=south] at {p(xa + (kx - 0.2) / 2, n * ky + 0.02)} {{{n}}};\n"
        s += f"\\node[gradu,anchor=north] at {p(xa + (kx - 0.2) / 2, -0.08)} {{{val}}};\n"
    s += f"\\node[gradu,anchor=north west] at {p(x0 + 6 * kx + 0.35, -0.08)} {{portée (cm)}};\n"
    n = sum(c for _, c in A2["classes"])
    moy = sum(val * c for val, c in A2["classes"]) / n
    if cor:
        xm = x0 + (moy - 41) * kx + 0.1 + (kx - 0.2) / 2
        s += f"\\fill[otGreenDark] {p(xm, -0.52)} -- {p(xm - 0.13, -0.75)} -- {p(xm + 0.13, -0.75)} -- cycle;\n"
        s += f"\\node[legV,anchor=north] at {p(xm, -0.78)} {{moyenne $43{{,}}6$ cm}};\n"
        s += (f"\\node[legV,anchor=west,align=left] at {p(x0 + 4 * kx + 0.15, 6 * ky + 0.25)} "
              f"{{$\\bar{{x}} = \\dfrac{{872}}{{20}} = 43{{,}}6$ cm}};\n")
    POINTS["a2"] = {"n": n, "moy": moy}
    return fig(s)


A3 = {"moy": 14.62, "s": 0.24, "n": 16}


def a3_corrige():
    E = Echelle(14.3, 14.95, 0.3, 7.5, 0.0)
    s = E.trace(grad(14.3, 14.9, 0.1), 1, "$V_E$ (mL)")
    u = A3["s"] / sqrt(A3["n"])
    s += intervalle(E, A3["moy"], A3["s"], 1.9, "otNavy")
    s += f"\\node[legN,anchor=south] at {p(E.X(A3['moy']), 2.1)} {{une mesure isolée : $\\pm\\, s = \\pm\\, 0{{,}}24$ mL}};\n"
    s += intervalle(E, A3["moy"], u, 0.6, "otGreenDark")
    s += (f"\\node[legV,anchor=south] at {p(E.X(A3['moy']), 0.82)} "
          f"{{moyenne des $16$ mesures : $\\pm\\, s/\\sqrt{{16}} = \\pm\\, 0{{,}}06$ mL}};\n")
    POINTS["a3"] = {"u": u}
    return fig(s)


A5 = {"m1": 52.37, "m2": 77.42, "a": 0.05}


def balance(x, valeur, titre):
    s = f"\\filldraw[fill=otInk!10,draw=otInk!80,line width=0.8pt] {p(x, 0)} -- {p(x + 3.0, 0)} -- {p(x + 2.8, 0.9)} -- {p(x + 0.2, 0.9)} -- cycle;\n"
    s += f"\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.8pt] {p(x + 0.45, 0.9)} rectangle {p(x + 2.55, 1.02)};\n"
    s += f"\\filldraw[fill=otNavy!8,draw=otNavy,line width=0.8pt] {p(x + 0.55, 0.18)} rectangle {p(x + 2.45, 0.68)};\n"
    s += f"\\node[legN,font=\\otMedium\\bfseries\\fontsize{{11}}{{13}}\\selectfont] at {p(x + 1.5, 0.43)} {{{valeur} g}};\n"
    s += f"\\node[leg,anchor=north] at {p(x + 1.5, -0.08)} {{{titre}}};\n"
    return s


def becher(x, y, eau):
    s = ""
    if eau:
        s += f"\\fill[otNavy!18] {p(x + 0.05, y)} rectangle {p(x + 0.95, y + 0.62)};\n"
    s += f"\\draw[otInk!80,line width=0.9pt] {p(x, y + 0.95)} -- {p(x, y)} -- {p(x + 1.0, y)} -- {p(x + 1.0, y + 0.95)};\n"
    return s


def a5_fig(cor):
    s = balance(0, "52{,}37", "bécher vide : $m_1$") + becher(1.0, 1.02, False)
    s += balance(4.2, "77{,}42", "bécher et eau : $m_2$") + becher(5.2, 1.02, True)
    if cor:
        u1 = A5["a"] / sqrt(3)
        s += f"\\node[legV,anchor=south] at {p(1.5, 2.1)} {{$u(m_1) = \\dfrac{{0{{,}}05}}{{\\sqrt{{3}}}} \\approx 0{{,}}029$ g}};\n"
        s += f"\\node[legV,anchor=south] at {p(5.7, 2.1)} {{$u(m_2) \\approx 0{{,}}029$ g}};\n"
        s += (r"\node[legV,anchor=north] at (3.6,-0.65) {$m = m_2 - m_1$ : "
              r"$u(m) = \sqrt{0{,}029^2 + 0{,}029^2} \approx 0{,}041$ g};" "\n")
        POINTS["a5"] = {"u1": u1, "u": sqrt(2) * u1}
    else:
        s += r"\node[legN,anchor=south] at (3.6,2.15) {balance de précision $\pm\, 0{,}05$ g};" "\n"
    return fig(s)


# ====================================================================== quiz 2
B4 = {"u": 0.12}


def b4_corrige():
    k = 22.0  # cm par °C
    u = B4["u"]
    uc = sqrt(2) * u
    a = u * k
    s = f"\\draw[otNavy,line width=1.6pt] (0,0) -- {p(a, 0)};\n\\draw[otOrange!85!black,line width=1.6pt] {p(a, 0)} -- {p(a, a)};\n"
    s += f"\\draw[otGreenDark,line width=1.8pt] (0,0) -- {p(a, a)};\n"
    s += f"\\draw[otInk!70,line width=0.5pt] {p(a - 0.25, 0)} -- {p(a - 0.25, 0.25)} -- {p(a, 0.25)};\n"
    s += f"\\node[legN,anchor=north] at {p(a / 2, -0.06)} {{$u(\\theta_1) = 0{{,}}12$ °C}};\n"
    s += f"\\node[legO,anchor=west] at {p(a + 0.08, a / 2)} {{$u(\\theta_2) = 0{{,}}12$ °C}};\n"
    s += (f"\\node[legV,anchor=south east,align=right] at {p(a / 2 - 0.1, a / 2 + 0.12)} "
          f"{{$u(\\Delta\\theta) = \\sqrt{{0{{,}}12^2 + 0{{,}}12^2}}$\\\\$\\approx 0{{,}}17$ °C}};\n")
    # comparaison avec la somme simple
    y = -1.25
    s += f"\\draw[otNavy,line width=1.6pt] {p(0, y)} -- {p(a, y)};\n\\draw[otOrange!85!black,line width=1.6pt] {p(a, y)} -- {p(2 * a, y)};\n"
    s += f"\\draw[otMuted,line width=0.6pt] {p(0, y - 0.12)} -- {p(0, y + 0.12)};\n\\draw[otMuted,line width=0.6pt] {p(2 * a, y - 0.12)} -- {p(2 * a, y + 0.12)};\n"
    s += f"\\node[legG,anchor=north] at {p(a, y - 0.2)} {{somme simple : $0{{,}}12 + 0{{,}}12 = 0{{,}}24$ °C, trop grande}};\n"
    POINTS["b4"] = {"uc": uc}
    return fig(s)


B5 = {"U": 6.12, "uU": 0.03, "I": 48.5e-3, "uI": 0.6e-3}


def barres_relatives(lignes, kx, titre_total):
    """lignes : (étiquette, valeur en %, style, style de légende) ; la dernière est le résultat."""
    s = ""
    y = 0.0
    for etiq, val, st, lg in lignes:
        s += f"\\node[{lg},anchor=east] at {p(-0.15, y)} {{{etiq}}};\n"
        s += f"\\fill[{st}] {p(0, y - 0.17)} rectangle {p(val * kx, y + 0.17)};\n"
        s += f"\\node[{lg},anchor=west] at {p(val * kx + 0.12, y)} {{{v(val, 2)} \\%}};\n"
        y -= 0.62
    s += f"\\draw[otInk!80,line width=0.7pt] {p(0, 0.35)} -- {p(0, y + 0.3)};\n"
    s += f"\\node[legG,anchor=north west] at {p(0, y + 0.22)} {{{titre_total}}};\n"
    return s


def b5_corrige():
    rU, rI = B5["uU"] / B5["U"] * 100, B5["uI"] / B5["I"] * 100
    rR = sqrt(rU ** 2 + rI ** 2)
    s = barres_relatives([(r"$u(U)/U$", rU, "otNavy!70", "legN"), (r"$u(I)/I$", rI, "otOrange!75", "legO"),
                          (r"$u(R)/R$", rR, "otGreenDark!80", "legV")], 3.6,
                         "incertitudes relatives : celle de $I$ domine")
    POINTS["b5"] = {"rU": rU, "rI": rI, "rR": rR}
    return fig(s)


# ====================================================================== quiz 3
C1 = {"x": 4.05, "u": 0.08, "ref": 4.18}


def c1_corrige():
    E = Echelle(3.8, 4.48, 0.3, 7.5, 0.0)
    s = E.trace(grad(3.8, 4.4, 0.1), 1, "kJ·kg$^{-1}$·K$^{-1}$")
    s += f"\\fill[otGreenDark!14] {p(E.X(C1['x'] - 2 * C1['u']), 0.25)} rectangle {p(E.X(C1['x'] + 2 * C1['u']), 1.15)};\n"
    s += intervalle(E, C1["x"], 2 * C1["u"], 0.7, "otGreenDark")
    s += f"\\node[legV,anchor=south] at {p(E.X(C1['x']), 1.2)} {{$c \\pm 2u = 4{{,}}05 \\pm 0{{,}}16$}};\n"
    xr = E.X(C1["ref"])
    s += f"\\draw[guideO] {p(xr, 0)} -- {p(xr, 1.15)};\n\\fill[otOrange!85!black] {p(xr, 0.7)} circle (2.4pt);\n"
    s += f"\\node[legO,anchor=west,align=left] at {p(xr + 0.12, 1.55)} {{référence $4{{,}}18$\\\\dans l'intervalle}};\n"
    s += (r"\node[legV,anchor=north] at " + p(E.X(4.1), -0.55)
          + r" {$z = \dfrac{|4{,}05 - 4{,}18|}{0{,}08} \approx 1{,}6 \le 2$ : compatible};" "\n")
    POINTS["c1"] = {"z": abs(C1["x"] - C1["ref"]) / C1["u"]}
    return fig(s)


def c2_corrige():
    corps = r"\addplot[otNavy,line width=1.3pt,domain=1:20,samples=120] {1/sqrt(x)};" "\n"
    for n, txt, anc in ((1, "$n = 1$", "south west"), (4, "$n = 4$ : $\\times\\,1/2$", "south west"),
                        (16, "$n = 16$ : $\\times\\,1/4$", "south")):
        corps += f"\\fill[otGreenDark] (axis cs:{n},{1 / sqrt(n):.4f}) circle (2.4pt);\n"
        corps += f"\\node[legV,anchor={anc}] at (axis cs:{n + 0.35},{1 / sqrt(n) + 0.04:.4f}) {{{txt}}};\n"
    s = axe(r"width=7.4cm, height=4.6cm, xmin=0, xmax=20, ymin=0, ymax=1.15, xtick={0,4,...,20}, ytick={0,0.25,0.5,0.75,1}, "
            r"xlabel={$n$}, ylabel={$u(\bar{x})/s$}", corps)
    return fig(s)


C3 = {"f1": 20.4, "u1": 0.3, "f2": 19.6, "u2": 0.4}


def c3_fig(cor):
    E = Echelle(18.8, 21.5, 0.3, 7.5, 0.0)
    s = E.trace(grad(18.8, 21.2, 0.4), 1, "$f'$ (cm)")
    s += intervalle(E, C3["f1"], C3["u1"], 1.55, "otNavy")
    s += (f"\\node[legN,anchor=west,align=left] at {p(E.X(C3['f1'] + C3['u1']) + 0.15, 1.55)} "
          f"{{méthode 1\\\\$20{{,}}4 \\pm 0{{,}}3$}};\n")
    s += intervalle(E, C3["f2"], C3["u2"], 0.75, "otOrange!85!black")
    s += (f"\\node[legO,anchor=east,align=right] at {p(E.X(C3['f2'] - C3['u2']) - 0.15, 0.75)} "
          f"{{méthode 2\\\\$19{{,}}6 \\pm 0{{,}}4$}};\n")
    if cor:
        x1, x2 = E.X(C3["f1"]), E.X(C3["f2"])
        s += f"\\draw[guideV] {p(x1, 1.55)} -- {p(x1, 2.25)};\n\\draw[guideV] {p(x2, 0.75)} -- {p(x2, 2.25)};\n"
        s += f"\\draw[coteV] {p(x2, 2.25)} -- {p(x1, 2.25)};\n"
        s += (f"\\node[legV,anchor=south] at {p((x1 + x2) / 2, 2.32)} "
              f"{{écart $0{{,}}8$ cm ; $\\sqrt{{0{{,}}3^2 + 0{{,}}4^2}} = 0{{,}}5$ cm ; $z = 1{{,}}6$}};\n")
    zc = abs(C3["f1"] - C3["f2"]) / sqrt(C3["u1"] ** 2 + C3["u2"] ** 2)
    POINTS["c3"] = {"z": zc}
    return fig(s)


C5 = {"moy": 337.2, "s": 3.0, "n": 9, "ref": 343.2}


def c5_corrige():
    E = Echelle(330, 348.5, 0.3, 7.5, 0.0)
    s = E.trace(grad(330, 346, 2), 0, "m·s$^{-1}$")
    u = C5["s"] / sqrt(C5["n"])
    s += intervalle(E, C5["moy"], 2 * u, 0.6, "otGreenDark")
    s += (f"\\node[legV,anchor=east,align=right] at {p(E.X(C5['moy'] - 2 * u) - 0.15, 0.6)} "
          f"{{bon : $\\pm\\, 2u$,\\\\$u = s/\\sqrt{{9}} = 1{{,}}0$}};\n")
    s += intervalle(E, C5["moy"], 2 * C5["s"], 1.5, "otMuted")
    s += f"\\node[legG,anchor=south] at {p(E.X(C5['moy']), 1.72)} {{faux : $\\pm\\, 2s$ avec l'écart-type d'une mesure}};\n"
    xr = E.X(C5["ref"])
    s += f"\\draw[guideO] {p(xr, 0)} -- {p(xr, 1.3)};\n\\fill[otOrange!85!black] {p(xr, 0.6)} circle (2.4pt);\n"
    s += f"\\node[legO,anchor=west,align=left] at {p(xr + 0.12, 0.62)} {{réf.\\\\$343{{,}}2$}};\n"
    s += r"\node[legV,anchor=north] at " + p(E.X(338), -0.55) + r" {$z = \dfrac{6{,}0}{1{,}0} = 6{,}0 > 2$ : non compatible};" "\n"
    POINTS["c5"] = {"u": u, "z": (C5["ref"] - C5["moy"]) / u}
    return fig(s)


# ====================================================================== épreuve : longueur d'onde d'un laser
EX = {"L": [47.2, 47.8, 46.9, 52.4, 47.5, 48.1, 47.4, 47.0, 47.7], "a": 0.200, "ua_fab": 0.005, "D": 1.500,
      "grad_D": 0.01, "ref": 650.0}
EX_RET = [x for x in EX["L"] if x != 52.4]


def ex_enonce():
    rouge = "red!75!black"
    s = r"\filldraw[fill=otInk!80,draw=otInk] (0,1.0) rectangle (1.5,1.6);" "\n"
    s += r"\node[leg,anchor=north] at (0.75,0.92) {laser};" "\n"
    s += f"\\draw[{rouge},line width=1.2pt] (1.5,1.3) -- (3.0,1.3);\n"
    # plaque percée de deux fentes (écart très agrandi)
    s += r"\fill[otInk!80] (2.95,0.25) rectangle (3.05,1.12);" "\n" r"\fill[otInk!80] (2.95,1.20) rectangle (3.05,1.40);" "\n"
    s += r"\fill[otInk!80] (2.95,1.48) rectangle (3.05,2.35);" "\n"
    s += r"\draw[cote] (3.28,1.16) -- (3.28,1.44);" "\n" r"\node[leg,anchor=west] at (3.36,1.30) {$a$};" "\n"
    s += r"\node[leg,anchor=south] at (3.0,2.42) {deux fentes};" "\n"
    s += f"\\fill[red!25,opacity=0.6] (3.05,1.16) -- (7.5,0.35) -- (7.5,2.25) -- (3.05,1.44) -- cycle;\n"
    s += r"\filldraw[fill=otInk!12,draw=otInk!80,line width=0.8pt] (7.5,0.1) rectangle (7.62,2.5);" "\n"
    s += r"\node[leg,anchor=south] at (7.56,2.57) {écran};" "\n"
    s += r"\draw[cote] (3.0,-0.05) -- (7.5,-0.05);" "\n" r"\node[leg,anchor=north] at (5.25,-0.12) {$D$};" "\n"
    # vue de face de l'écran : 11 franges brillantes
    y0, pas, x0 = -1.75, 0.6, 1.15
    s += f"\\fill[otInk!88] {p(x0 - 0.55, y0 - 0.35)} rectangle {p(x0 + 10 * pas + 0.55, y0 + 0.35)};\n"
    for k in range(11):
        s += f"\\fill[red!80] {p(x0 + k * pas - 0.09, y0 - 0.3)} rectangle {p(x0 + k * pas + 0.09, y0 + 0.3)};\n"
    s += f"\\draw[cote] {p(x0, y0 + 0.55)} -- {p(x0 + 10 * pas, y0 + 0.55)};\n"
    s += f"\\node[leg,anchor=south] at {p(x0 + 5 * pas, y0 + 0.6)} {{$L$ = largeur de $10$ interfranges : $L = 10\\,i$}};\n"
    s += f"\\node[legG,anchor=north] at {p(x0 + 5 * pas, y0 - 0.42)} {{l'écran vu de face (franges brillantes en rouge)}};\n"
    return fig(s)


def x1_corrige():
    E = Echelle(46.5, 53.0, 0.3, 7.5, 0.0)
    s = E.trace(grad(46.5, 53.0, 0.5), 1, "$L$ (mm)", pas_etiquette=2)
    for x in EX["L"]:
        if x == 52.4:
            continue
        s += f"\\fill[otNavy] {p(E.X(x), 0.3)} circle (2.4pt);\n"
    xa = E.X(52.4)
    s += f"\\fill[otGreenDark] {p(xa, 0.3)} circle (2.6pt);\n\\draw[otGreenDark,line width=0.9pt] {p(xa, 0.3)} circle (0.2);\n"
    s += f"\\draw[coteV] {p(E.X(46.9), 0.75)} -- {p(E.X(48.1), 0.75)};\n"
    s += f"\\node[legN,anchor=south] at {p(E.X(47.5), 0.82)} {{$8$ valeurs groupées}};\n"
    s += (f"\\node[legV,anchor=south,align=center] at {p(xa, 0.6)} "
          f"{{$52{{,}}4$ : isolée\\\\$\\dfrac{{52{{,}}4}}{{11}} \\approx 4{{,}}76$ mm}};\n")
    return fig(s)


def x2_corrige():
    E = Echelle(46.6, 48.6, 0.3, 7.5, 0.0)
    s = E.trace(grad(46.6, 48.4, 0.2), 1, "$L$ (mm)", pas_etiquette=2)
    for x in sorted(EX_RET):
        s += f"\\fill[otNavy] {p(E.X(x), 0.3)} circle (2.4pt);\n"
    m = sum(EX_RET) / len(EX_RET)
    xm = E.X(m)
    s += f"\\draw[guideV] {p(xm, 0)} -- {p(xm, 1.0)};\n"
    s += f"\\node[legV,anchor=south] at {p(xm, 1.05)} {{$\\bar{{L}} = \\dfrac{{379{{,}}6}}{{8}} = 47{{,}}45$ mm}};\n"
    POINTS["x2"] = {"moy": m}
    return fig(s)


def contributions():
    ua = EX["ua_fab"] / sqrt(3)
    m = sum(EX_RET) / len(EX_RET)
    i = m / 10
    lam = EX["a"] * i / (EX["D"] * 1e3) * 1e6
    ra, ri, rD = 0.0029 / EX["a"] * 100, 0.015 / i * 100, 0.003 / EX["D"] * 100
    rl = sqrt(ra ** 2 + ri ** 2 + rD ** 2)
    return {"ua": ua, "i": i, "lam": lam, "ra": ra, "ri": ri, "rD": rD, "rl": rl, "ul": rl / 100 * lam}


def x6_corrige():
    c = contributions()
    s = barres_relatives([(r"$u(a)/a$", c["ra"], "otNavy!70", "legN"), (r"$u(i)/i$", c["ri"], "otNavy!70", "legN"),
                          (r"$u(D)/D$", c["rD"], "otNavy!70", "legN"), (r"$u(\lambda)/\lambda$", c["rl"], "otGreenDark!80", "legV")],
                         4.0, "l'écart $a$ des fentes domine : $u(\\lambda) \\approx 1{,}50\\ \\% \\times 633 \\approx 9{,}5$ nm")
    POINTS["x6"] = c
    return fig(s)


def compat_lam(lignes):
    E = Echelle(605, 670, 0.3, 7.5, 0.0)
    s = E.trace(grad(610, 665, 5), 0, "$\\lambda$ (nm)", pas_etiquette=2)
    c = contributions()
    y = 0.65
    for demi, txt, st, lg in lignes:
        s += intervalle(E, c["lam"], 2 * demi, y, st)
        s += f"\\node[{lg},anchor=east,align=right] at {p(E.X(c['lam'] - 2 * demi) - 0.15, y)} {{{txt}}};\n"
        y += 0.85
    xr = E.X(EX["ref"])
    s += f"\\draw[guideO] {p(xr, 0)} -- {p(xr, y - 0.35)};\n\\node[legO,anchor=south] at {p(xr, y - 0.3)} {{$650$ nm}};\n"
    return s


def x8_corrige():
    c = contributions()
    s = compat_lam([(c["ul"], "$633 \\pm 2u$\\\\($u = 9{,}5$ nm)", "otGreenDark", "legV")])
    s += r"\node[legV,anchor=north] at (4.3,-0.55) {$z = \dfrac{|633 - 650|}{9{,}5} \approx 1{,}8 \le 2$ : compatible};" "\n"
    POINTS["x8"] = {"z": abs(c["lam"] - EX["ref"]) / c["ul"]}
    return fig(s)


def x9_corrige():
    c = contributions()
    s = compat_lam([(c["ul"] / 3, "$u$ divisée par $3$ :\\\\$z \\approx 5{,}5$", "otGreenDark", "legV"),
                    (c["ul"], "$u = 9{,}5$ nm :\\\\$z \\approx 1{,}8$", "otNavy", "legN")])
    POINTS["x9"] = {"z3": abs(c["lam"] - EX["ref"]) / (c["ul"] / 3)}
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_enonce"], FIGURES["a2_corrige"] = a2_fig(False), a2_fig(True)
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5_fig(False), a5_fig(True)
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3_fig(False), c3_fig(True)
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x8_corrige"] = x8_corrige()
FIGURES["x9_corrige"] = x9_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n], _n
