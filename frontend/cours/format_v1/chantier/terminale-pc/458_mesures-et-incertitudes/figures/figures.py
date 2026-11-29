# -*- coding: utf-8 -*-
"""Figures de la notion « Mesures et incertitudes » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Histogrammes, intervalles x ± 2u et droites de modélisation ; corrigés en vert.
"""
from math import exp, pi, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!65!black},
  gradu/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=1pt},
}
"""

FIGURES = {}


def nb(x, d=2):
    return f"{x:.{d}f}".replace(".", "{,}")


# ====================================================================== histogramme des 50 chronométrages
CLASSES = [(0.40, 3), (0.42, 10), (0.44, 19), (0.46, 12), (0.48, 6)]


def histogramme():
    kx, ky = 0.55, 0.13  # cm par 0,02 s ; cm par mesure
    s = "\\begin{tikzpicture}\n"
    for i, (a, n) in enumerate(CLASSES):
        x = i * kx * 2
        s += f"\\filldraw[fill=otNavy!35,draw=otNavy,line width=0.6pt] ({x:.2f},0) rectangle ({x + 2 * kx:.2f},{n * ky:.3f});\n"
        s += f"\\node[gradu,anchor=south] at ({x + 0.6 * kx:.2f},{n * ky + 0.02:.3f}) {{{n}}};\n"
    for i in range(6):
        x = i * kx * 2
        s += f"\\draw[otMuted,line width=0.45pt] ({x:.2f},0) -- ({x:.2f},-0.1);\n"
        s += f"\\node[gradu,anchor=north] at ({x:.2f},-0.12) {{{nb(0.40 + 0.02 * i)}}};\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({5 * 2 * kx + 0.5:.2f},0);\n"
    s += f"\\node[legG,anchor=west] at ({5 * 2 * kx + 0.55:.2f},0) {{$t$ (s)}};\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{21 * ky:.2f});\n"
    s += f"\\node[legG,anchor=south] at (0,{21 * ky + 0.05:.2f}) {{effectif}};\n"
    xm = (0.452 - 0.40) / 0.02 * 2 * kx
    s += f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] ({xm:.3f},0) -- ({xm:.3f},{22 * ky:.3f});\n"
    s += f"\\node[legO,anchor=south west] at ({xm + 0.05:.3f},{21.5 * ky:.3f}) {{moyenne $0{{,}}452$ s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_histogramme"] = histogramme()


# ====================================================================== intervalles de compatibilité
def compat(x, u, refs, unite, dec=2, titre=None, echelle=None):
    """Axe horizontal ; intervalle [x - 2u ; x + 2u] ; références (valeur, nom, compatible)."""
    vals = [x - 3 * u, x + 3 * u] + [r[0] for r in refs]
    lo, hi = min(vals), max(vals)
    marge = 0.08 * (hi - lo)
    lo, hi = lo - marge, hi + marge
    L = 6.0
    k = L / (hi - lo)

    def X(v):
        return (v - lo) * k

    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({L + 0.3:.2f},0);\n"
    s += f"\\node[legG,anchor=west] at ({L + 0.35:.2f},0) {{{unite}}};\n"
    s += f"\\fill[otGreen!25] ({X(x - 2 * u):.3f},-0.18) rectangle ({X(x + 2 * u):.3f},0.18);\n"
    s += f"\\draw[otGreenDark,line width=0.8pt] ({X(x - 2 * u):.3f},-0.18) -- ({X(x - 2 * u):.3f},0.18) ({X(x + 2 * u):.3f},-0.18) -- ({X(x + 2 * u):.3f},0.18);\n"
    s += f"\\fill[otNavy] ({X(x):.3f},0) circle (2.3pt);\n"
    s += f"\\node[legN,anchor=north] at ({X(x):.3f},-0.25) {{mesure {nb(x, dec)}}};\n"
    s += f"\\node[legV,anchor=north] at ({X(x):.3f},-0.62) {{intervalle $x \\pm 2u$}};\n"
    for ref in refs:
        v, nom, ok = ref[:3]
        ancre = ref[3] if len(ref) > 3 else "south"
        col = "otGreenDark" if ok else "red!65!black"
        s += f"\\draw[{col},line width=1.2pt] ({X(v):.3f},-0.35) -- ({X(v):.3f},0.35);\n"
        s += f"\\node[leg,text={col},anchor={ancre}] at ({X(v):.3f},0.62) {{{nom}}};\n"
    if titre:
        s += f"\\node[legG,anchor=south west] at (0,1.1) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_compat"] = compat(9.75, 0.04, [(9.81, "réf. A\\\\compatible", True, "south east"), (9.95, "réf. B\\\\non compatible", False, "south west")],
                             r"$g$ (m·s$^{-2}$)")
FIGURES["ex4_cor"] = compat(9.75, 0.04, [(9.81, "réf. $9{,}81$ : $z = 1{,}5$", True)], r"$g$ (m·s$^{-2}$)")
FIGURES["ex10_cor"] = compat(9.79, 0.15, [(9.81, "réf. $9{,}81$ : $z \\approx 0{,}1$", True)], r"$g$ (m·s$^{-2}$)")
FIGURES["ex11_cor"] = compat(0.0620, 0.0007, [(0.0600, "étiquette : $z \\approx 2{,}9$", False)],
                             r"$c$ (mol·L$^{-1}$)", dec=4)


# ====================================================================== exercice 7 : deux méthodes
FIGURES["ex7_cor"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.6pt] (0,0) -- (0,2.3);
\draw[otMuted,line width=0.6pt] (0,0) -- (4.2,0);
\filldraw[fill=red!45,draw=red!65!black,line width=0.6pt] (0.5,0) rectangle (1.5,2.0);
\filldraw[fill=otGreen!45,draw=otGreenDark,line width=0.6pt] (2.5,0) rectangle (3.5,0.07);
\node[legR,anchor=south] at (1.0,2.05) {$28\ \%$};
\node[legV,anchor=south] at (3.0,0.12) {$1\ \%$};
\node[leg,anchor=north] at (1.0,-0.08) {différence\\de deux piles};
\node[leg,anchor=north] at (3.0,-0.08) {pile de\\20 feuilles};
\node[legG,anchor=south] at (0,2.35) {incertitude relative};
\end{tikzpicture}"""


# ====================================================================== exercice 8 : distribution simulée
def simulation():
    m, s = 2.705, 0.029
    corps = ""
    for i in range(-8, 8):
        a = m + i * 0.0145
        b = a + 0.0145
        c = (a + b) / 2
        h = exp(-((c - m) / s) ** 2 / 2)
        corps += f"\\fill[otNavy!35] (axis cs:{a:.4f},0) rectangle (axis cs:{b:.4f},{h:.3f});\n"
        corps += f"\\draw[otNavy,line width=0.5pt] (axis cs:{a:.4f},0) rectangle (axis cs:{b:.4f},{h:.3f});\n"
    corps += f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] (axis cs:{m},0) -- (axis cs:{m},1.12);\n"
    corps += f"\\draw[otGreenDark,line width=0.8pt,<->] (axis cs:{m},0.62) -- (axis cs:{m + s},0.62);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:{m + s + 0.004},0.62) {{$s \\approx 0{{,}}029$}};\n"
    corps += f"\\node[legO,anchor=south] at (axis cs:{m},1.13) {{moyenne $2{{,}}705$}};\n"
    return ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, axis lines*=left, width=5.6cm, height=4.0cm, "
            "xmin=2.58, xmax=2.83, ymin=0, ymax=1.3, xtick={2.60,2.65,2.70,2.75,2.80}, ytick=\\empty, "
            "xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,/pgf/number format/fixed zerofill}, "
            "xlabel={$\\rho$ (g·mL$^{-1}$)}, ylabel={nombre de tirages}, grid=none, "
            "every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\\normalsize,text=otMuted}, "
            "every axis y label/.style={at={(current axis.north west)},anchor=south,font=\\normalsize,text=otMuted}]\n"
            + corps + "\\end{axis}\n\\end{tikzpicture}")


FIGURES["ex8_cor"] = simulation()


# ====================================================================== exercice 9 : loi d'Ohm
I9 = [10, 20, 30, 40, 50]
U9 = [0.99, 1.96, 2.98, 3.94, 4.93]
FIGURES["ex9_ohm"] = (
    "\\begin{tikzpicture}\n\\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
    "width=6.2cm, height=4.2cm, xmin=0, xmax=56, ymin=0, ymax=5.6, xtick={0,10,...,50}, ytick={0,1,...,5}, "
    "xlabel={$I$ (mA)}, ylabel={$U$ (V)}]\n"
    "\\addplot[otGreenDark,line width=1.1pt,domain=0:54,samples=2] {0.0987*x};\n"
    + "".join(f"\\fill[otNavy] (axis cs:{i},{u}) circle (2.1pt);\n" for i, u in zip(I9, U9))
    + "\\node[legV,anchor=north west] at (axis cs:30,2.2) {modèle : $U = a\\,I$};\n"
    + "\\end{axis}\n\\end{tikzpicture}")


# ====================================================================== exercice 12 : dispositif
FIGURES["ex12_dispositif"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!60,draw=otInk!80] (-0.5,-0.3) rectangle (-0.1,0.3);
\filldraw[fill=otInk!30,draw=otInk!80] (-0.1,-0.3) -- (0.25,-0.55) -- (0.25,0.55) -- (-0.1,0.3) -- cycle;
\node[leg,anchor=north] at (-0.15,-0.6) {haut-parleur};
\foreach \x in {1.4,4.6}{\filldraw[fill=otNavy!20,draw=otNavy,line width=0.7pt] (\x,0) circle (0.18); \draw[otNavy,line width=0.7pt] (\x,-0.18) -- (\x,-0.9);}
\node[legN,anchor=south] at (1.4,0.25) {micro 1};
\node[legN,anchor=south] at (4.6,0.25) {micro 2};
\draw[otMuted,line width=0.5pt,<->] (1.4,0.85) -- (4.6,0.85);
\node[legG,anchor=south] at (3.0,0.9) {$d = 1{,}000$ m};
\draw[otNavy,line width=0.7pt] (1.4,-0.9) -- (2.6,-1.3) (4.6,-0.9) -- (3.4,-1.3);
\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] (2.4,-1.9) rectangle (3.6,-1.3);
\node[leg,anchor=north] at (3.0,-1.95) {oscilloscope};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : distribution simulée de la vitesse v = d / t (Monte-Carlo)
def simulation_v():
    m, s = 2.213, 0.025
    pas = s / 2
    corps = ""
    for i in range(-8, 8):
        a = m + i * pas
        b = a + pas
        c = (a + b) / 2
        h = exp(-((c - m) / s) ** 2 / 2)
        corps += f"\\fill[otNavy!35] (axis cs:{a:.4f},0) rectangle (axis cs:{b:.4f},{h:.3f});\n"
        corps += f"\\draw[otNavy,line width=0.5pt] (axis cs:{a:.4f},0) rectangle (axis cs:{b:.4f},{h:.3f});\n"
    corps += f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] (axis cs:{m},0) -- (axis cs:{m},1.12);\n"
    corps += f"\\draw[otGreenDark,line width=0.8pt,<->] (axis cs:{m},0.62) -- (axis cs:{m + s},0.62);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:{m + s + 0.004},0.62) {{$s \\approx 0{{,}}025$}};\n"
    corps += f"\\node[legO,anchor=south] at (axis cs:{m},1.13) {{moyenne $2{{,}}213$}};\n"
    return ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, axis lines*=left, width=5.6cm, height=4.0cm, "
            "xmin=2.10, xmax=2.33, ymin=0, ymax=1.3, xtick={2.10,2.15,2.20,2.25,2.30}, ytick=\\empty, "
            "xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,/pgf/number format/fixed zerofill}, "
            "xlabel={$v$ (m·s$^{-1}$)}, ylabel={nombre de tirages}, grid=none, "
            "every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\\normalsize,text=otMuted}, "
            "every axis y label/.style={at={(current axis.north west)},anchor=south,font=\\normalsize,text=otMuted}]\n"
            + corps + "\\end{axis}\n\\end{tikzpicture}")


FIGURES["c_monte"] = simulation_v()


# ====================================================================== reprise du 2026-11-19
def _cibles():
    pts = [
        [(0.08, 0.05), (-0.1, 0.07), (0.05, -0.09), (-0.06, -0.04), (0.12, -0.02), (-0.02, 0.12)],
        [(0.45, 0.3), (-0.5, 0.2), (0.2, -0.55), (-0.3, -0.4), (0.6, -0.1), (-0.15, 0.6), (0.05, 0.1)],
        [(0.5, 0.4), (0.38, 0.32), (0.47, 0.27), (0.55, 0.33), (0.42, 0.43), (0.36, 0.38)],
    ]
    legendes = [r"mesures\\groupées\\et centrées",
                r"erreurs\\aléatoires :\\mesures\\dispersées",
                r"erreur\\systématique :\\mesures\\décalées"]
    s = "\\begin{tikzpicture}\n"
    for k, (P, lg) in enumerate(zip(pts, legendes)):
        cx = 2.8 * k
        for r in (0.3, 0.6, 0.9):
            s += f"\\draw[otMuted,line width=0.6pt] ({cx},0) circle ({r});\n"
        s += f"\\fill[orange!80!black] ({cx},0) circle (0.05);\n"
        for x, y in P:
            s += f"\\fill[otNavy] ({cx + x:.2f},{y:.2f}) circle (0.055);\n"
        s += f"\\node[leg,anchor=north,align=center] at ({cx},-1.05) {{{lg}}};\n"
    s += "\\node[legG,anchor=south] at (2.8,1.0) {centre : valeur vraie ; points bleus : mesures};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_cibles"] = _cibles()


def _serie():
    vals = [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.44]
    k = 15.0
    X = lambda t: (t - 1.38) * k
    m, sd = 1.434, 0.015
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otGreen!15] ({X(m - 3 * sd):.3f},0) rectangle ({X(m + 3 * sd):.3f},1.05);\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({X(1.78):.3f},0);\n"
    s += f"\\node[legG,anchor=west] at ({X(1.78) + 0.05:.3f},0) {{$T$ (s)}};\n"
    for t in (1.40, 1.50, 1.60, 1.70):
        s += f"\\draw[otMuted,line width=0.5pt] ({X(t):.3f},0) -- ({X(t):.3f},-0.08);\n"
        s += f"\\node[legG,anchor=north] at ({X(t):.3f},-0.1) {{{t:.2f}}};\n".replace(".", "{,}", 1) if False else f"\\node[legG,anchor=north] at ({X(t):.3f},-0.1) {{${str(round(t, 2)).replace('.', '{,}')}0$}};\n" if len(str(round(t, 2))) == 3 else f"\\node[legG,anchor=north] at ({X(t):.3f},-0.1) {{${str(round(t, 2)).replace('.', '{,}')}$}};\n"
    vus = {}
    for v in vals:
        n = vus.get(v, 0)
        vus[v] = n + 1
        s += f"\\fill[otNavy] ({X(v):.3f},{0.2 + 0.24 * n:.2f}) circle (0.07);\n"
    s += f"\\draw[orange!80!black,line width=0.8pt,dash pattern=on 3pt off 2pt] ({X(m):.3f},0) -- ({X(m):.3f},1.05);\n"
    s += f"\\node[legO,anchor=south] at ({X(m):.3f},1.08) {{moyenne $1{{,}}434$ s}};\n"
    s += f"\\node[legV,anchor=north] at ({X(m):.3f},-0.55) {{zone $\\bar{{T}} \\pm 3s$}};\n"
    s += f"\\fill[red!70!black] ({X(1.74):.3f},0.2) circle (0.07);\n"
    s += f"\\node[legR,anchor=south,align=center] at ({X(1.74):.3f},0.32) {{$1{{,}}74$ s : valeur\\\\aberrante}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex1_serie_cor"] = _serie()


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
FIGURES["en10_pendule"] = r"""\begin{tikzpicture}
\fill[otRule!60] (-1.4,0) rectangle (1.4,0.18); \draw[otInk!70,line width=0.8pt] (-1.4,0) -- (1.4,0);
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) -- (0,-3.0);
\draw[otInk!80,line width=0.8pt] (0,0) -- ({2.8*sin(14)},{-2.8*cos(14)});
\filldraw[draw=otNavy,fill=otNavy!35,line width=0.7pt] ({2.8*sin(14)},{-2.8*cos(14)}) circle (0.16);
\draw[otOrange!85!black,line width=0.6pt] (0,-0.9) arc[start angle=-90,end angle=-76,radius=0.9];
\node[legO,anchor=east] at (-0.1,-0.95) {petit angle};
\node[leg,anchor=west] at ({1.4*sin(14)+0.12},{-1.4*cos(14)}) {$L = 0{,}500$ m};
\node[legG,anchor=north,align=center] at (0,-3.15) {$10$ oscillations en $14{,}20$ s};
\end{tikzpicture}"""
