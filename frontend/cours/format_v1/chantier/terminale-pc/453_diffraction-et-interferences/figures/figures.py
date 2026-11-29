# -*- coding: utf-8 -*-
"""Figures de la notion « Diffraction et interférences » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Lumière laser en rouge, ondes en bleu marine ; corrigés en vert.
"""
from math import sqrt

PREAMBULE_EXTRA = r"""
\colorlet{laser}{red!75!black}
\colorlet{eau}{otNavy!12}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=laser},
  paroi/.style={otInk!70,line width=0.9pt},
  cote/.style={otMuted,line width=0.5pt,<->},
  guide/.style={otMuted,line width=0.4pt},
}
"""

FIGURES = {}


def nb(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}")


# ====================================================================== diffraction par une fente
FIGURES["c_diffraction"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!70,draw=otInk!80] (-0.9,-0.18) rectangle (0,0.18);
\node[leg,anchor=north] at (-0.45,-0.25) {laser};
\draw[laser,line width=1.2pt] (0,0) -- (1.6,0);
\fill[otInk!70] (1.6,0.12) rectangle (1.72,1.4);
\fill[otInk!70] (1.6,-0.12) rectangle (1.72,-1.4);
\node[leg,anchor=south] at (1.66,1.45) {fente\\de largeur $a$};
\fill[laser!20] (1.72,0) -- (5.6,0.95) -- (5.6,-0.95) -- cycle;
\draw[laser,line width=0.7pt] (1.72,0) -- (5.6,0.95);
\draw[laser,line width=0.7pt] (1.72,0) -- (5.6,-0.95);
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (1.72,0) -- (5.6,0);
\draw[otGreenDark,line width=0.7pt] (3.1,0) arc[start angle=0,end angle=13.8,radius=1.38];
\node[legV,anchor=west] at (3.15,0.17) {$\theta$};
\draw[otInk!70,line width=1.2pt] (5.6,-1.6) -- (5.6,1.6);
\fill[laser] (5.62,-0.95) rectangle (5.78,0.95);
\fill[laser!60] (5.62,1.1) rectangle (5.72,1.45);
\fill[laser!60] (5.62,-1.45) rectangle (5.72,-1.1);
\node[leg,anchor=south] at (5.6,1.65) {écran};
\draw[cote] (6.0,-0.95) -- (6.0,0.95);
\draw[guide] (5.8,0.95) -- (6.1,0.95) (5.8,-0.95) -- (6.1,-0.95);
\node[legR,anchor=west] at (6.05,0) {$L$};
\draw[cote] (1.72,-1.75) -- (5.6,-1.75);
\node[legG,anchor=north] at (3.66,-1.8) {$D$};
\end{tikzpicture}"""


# ====================================================================== somme de deux signaux
def signaux():
    s = "\\begin{tikzpicture}\n"
    for ligne, (dephase, titre) in enumerate(((0, "en phase"), (180, "en opposition de phase"))):
        y0 = -ligne * 2.6
        s += f"\\draw[otMuted,line width=0.5pt,-{{Stealth[length=2mm]}}] (0,{y0}) -- (5.4,{y0});\n"
        s += (f"\\draw[otNavy,line width=1.0pt,dash pattern=on 3pt off 1.5pt,domain=0:5.0,samples=120] "
              f"plot (\\x,{{{y0}+0.5*sin(144*\\x)}});\n")
        s += (f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 1.5pt off 1.5pt,domain=0:5.0,samples=120] "
              f"plot (\\x,{{{y0}+0.5*sin(144*\\x+{dephase})}});\n")
        if dephase == 0:
            s += (f"\\draw[otGreenDark,line width=1.3pt,domain=0:5.0,samples=120] "
                  f"plot (\\x,{{{y0}+1.0*sin(144*\\x)}});\n")
        else:
            s += f"\\draw[otGreenDark,line width=1.6pt] (0,{y0}) -- (5.0,{y0});\n"
        s += f"\\node[leg,anchor=south west] at (0,{y0 + 1.05}) {{{titre}}};\n"
    s += "\\node[legN,anchor=west] at (5.6,0.55) {$s_1$};\n"
    s += "\\node[legO,anchor=west] at (5.6,0.0) {$s_2$};\n"
    s += "\\node[legV,anchor=west] at (5.6,-0.55) {$s_1 + s_2$};\n"
    s += "\\node[legV,anchor=west,align=left] at (5.6,-2.6) {somme\\\\nulle};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_signaux"] = signaux()


# ====================================================================== fentes d'Young
def young(cor=False):
    s = r"""\begin{tikzpicture}
\filldraw[fill=otInk!70,draw=otInk!80] (-0.9,-0.18) rectangle (0,0.18);
\node[leg,anchor=north] at (-0.45,-0.25) {laser};
\draw[laser,line width=1.2pt] (0,0) -- (1.6,0);
\fill[otInk!70] (1.6,0.42) rectangle (1.72,1.4);
\fill[otInk!70] (1.6,0.24) rectangle (1.72,-0.24);
\fill[otInk!70] (1.6,-0.42) rectangle (1.72,-1.4);
\draw[laser!60,line width=0.5pt] (1.72,0.33) -- (5.0,1.2) (1.72,0.33) -- (5.0,-1.2) (1.72,-0.33) -- (5.0,1.2) (1.72,-0.33) -- (5.0,-1.2);
\draw[cote] (1.35,-0.33) -- (1.35,0.33);
\node[legG,anchor=north east] at (1.28,-0.1) {$b$};
\draw[otInk!70,line width=1.2pt] (5.0,-1.5) -- (5.0,1.5);
"""
    i = 0.42
    for k in range(-3, 4):
        s += f"\\fill[laser] (5.05,{k * i - 0.09:.3f}) rectangle (5.35,{k * i + 0.09:.3f});\n"
    s += f"\\draw[cote] (5.6,0) -- (5.6,{i});\n"
    s += f"\\draw[guide] (5.38,0) -- (5.7,0) (5.38,{i}) -- (5.7,{i});\n"
    s += f"\\node[{'legV' if cor else 'legR'},anchor=west] at (5.68,{i / 2:.3f}) {{$i$}};\n"
    s += "\\node[leg,anchor=south] at (5.1,1.55) {écran};\n"
    s += "\\node[leg,anchor=south] at (1.66,1.45) {deux fentes};\n"
    s += "\\draw[cote] (1.72,-1.75) -- (5.0,-1.75);\n\\node[legG,anchor=north] at (3.36,-1.8) {$D$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_young"] = young()


# ====================================================================== graphiques
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


A_4 = [40, 60, 80, 100, 120]
L_4 = [40.0, 26.5, 20.0, 16.0, 13.3]
FIGURES["ex4_cor"] = tikz(axe(
    r"width=6.4cm, height=4.4cm, xmin=0, xmax=2.8, ymin=0, ymax=46, xtick={0,0.5,...,2.5}, "
    r"ytick={0,10,...,40}, xlabel={$\frac{1}{a}$ ($10^{4}\ \mathrm{m^{-1}}$)}, ylabel={$L$ (mm)}",
    r"\addplot[otGreenDark,line width=1.2pt,domain=0:2.75,samples=2] {16*x};" "\n"
    + "".join(f"\\fill[otNavy] (axis cs:{100 / a:.4f},{L}) circle (2.1pt);\n" for a, L in zip(A_4, L_4))
    + r"\node[legV,anchor=north west,align=left] at (axis cs:1.35,14) {pente :\\$1{,}6 \times 10^{-6}\ \mathrm{m^2}$};" "\n"))

FIGURES["ex8_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=6.8, ymin=0, ymax=2.4, "
    r"xtick={0,1.5708,3.1416,4.7124,6.2832}, xticklabels={0,$\frac{\pi}{2}$,$\pi$,$\frac{3\pi}{2}$,$2\pi$}, "
    r"ytick={0,0.5,...,2}, yticklabel style={/pgf/number format/fixed}, xlabel={$\varphi$}, ylabel={amplitude}",
    r"\addplot[otNavy,line width=1.3pt,domain=0:6.2832,samples=150] {2*abs(cos(deg(x/2)))};" "\n"
    r"\fill[otGreenDark] (axis cs:2.0944,1) circle (2.3pt);" "\n"
    r"\draw[otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:2.0944,0) -- (axis cs:2.0944,1) -- (axis cs:0,1);" "\n"
    r"\node[legV,anchor=south west] at (axis cs:2.2,1.05) {$\frac{2\pi}{3}$ : $1{,}0$};" "\n"
    r"\node[legN,anchor=south west] at (axis cs:0.15,2.05) {en phase};" "\n"))


# ====================================================================== cuve à ondes
def cuve():
    lam = 0.5
    s1, s2 = (0.0, 0.0), (3 * lam, 0.0)
    s = "\\begin{tikzpicture}\n\\begin{scope}\n\\clip (-2.6,0) rectangle (4.2,2.6);\n"
    s += "\\fill[eau] (-2.6,0) rectangle (4.2,2.6);\n"
    for k in range(1, 8):
        s += f"\\draw[otNavy!55,line width=0.5pt] {s1} circle ({k * lam});\n"
        s += f"\\draw[otOrange!70,line width=0.5pt] {s2} circle ({k * lam});\n"
    s += "\\end{scope}\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-2.6,0) -- (4.2,0);\n"
    for (x, y), nom in ((s1, "S_1"), (s2, "S_2")):
        s += f"\\fill[otInk] ({x},{y}) circle (2pt);\n\\node[leg,anchor=north] at ({x},{y - 0.05}) {{${nom}$}};\n"
    xm = (16 - 36 + 9) / 6 * lam
    ym = sqrt(16 - (xm / lam) ** 2) * lam
    xn = ((10 / 3) ** 2 - (29 / 6) ** 2 + 9) / 6 * lam
    yn = sqrt((10 / 3) ** 2 - (xn / lam) ** 2) * lam
    s += f"\\fill[otGreenDark] ({xm:.3f},{ym:.3f}) circle (2.2pt);\n"
    s += f"\\node[legV,fill=white,inner sep=1pt,anchor=south east] at ({xm - 0.08:.3f},{ym + 0.06:.3f}) {{$M$}};\n"
    s += f"\\fill[red!65!black] ({xn:.3f},{yn:.3f}) circle (2.2pt);\n"
    s += f"\\node[leg,text=red!65!black,fill=white,inner sep=1pt,anchor=south west] at ({xn + 0.08:.3f},{yn + 0.06:.3f}) {{$N$}};\n"
    s += "\\node[legG,anchor=north] at (0.8,-0.45) {cercles : crêtes des ondes issues de $S_1$ et de $S_2$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cuve"] = cuve()


# ====================================================================== franges en lumière blanche
def blanche():
    k = 0.42  # cm par mm
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({12.6 * k:.3f},0);\n"
    s += f"\\node[legG,anchor=west] at ({12.7 * k:.3f},0) {{$x$ (mm)}};\n"
    for j in range(0, 13, 2):
        s += f"\\draw[otMuted,line width=0.45pt] ({j * k:.3f},0) -- ({j * k:.3f},-0.1);\n"
        s += f"\\node[legG,anchor=north,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({j * k:.3f},-0.12) {{{j}}};\n"
    for m in range(0, 5):
        x = 2.8 * m * k
        s += f"\\fill[red!75!black] ({x - 0.05:.3f},0.75) rectangle ({x + 0.05:.3f},1.15);\n"
    for m in range(0, 8):
        x = 1.6 * m * k
        s += f"\\fill[violet!80!black] ({x - 0.05:.3f},0.2) rectangle ({x + 0.05:.3f},0.6);\n"
    s += "\\node[leg,text=red!75!black,anchor=east] at (-0.15,0.95) {rouge};\n"
    s += "\\node[leg,text=violet!80!black,anchor=east] at (-0.15,0.4) {violet};\n"
    s += f"\\draw[otGreenDark,line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({11.2 * k:.3f},0) -- ({11.2 * k:.3f},1.4);\n"
    s += f"\\node[legV,anchor=south] at ({11.2 * k:.3f},1.45) {{11,2 mm}};\n"
    s += "\\node[legG,anchor=south west] at (0,1.45) {franges brillantes};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = blanche()


# ====================================================================== intervalle de mesure
FIGURES["ex10_cor"] = r"""\begin{tikzpicture}[x=0.018cm]
\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (380,0) -- (680,0);
\node[legG,anchor=west] at (683,0) {$\lambda$ (nm)};
\foreach \v in {400,450,...,650}{\draw[otMuted,line width=0.45pt] (\v,0) -- (\v,-0.1); \node[legG,anchor=north,font=\otRegular\fontsize{8.5}{10}\selectfont] at (\v,-0.12) {\v};}
\fill[otGreen!35] (513,0.15) rectangle (543,0.45);
\draw[otGreenDark,line width=1.2pt] (528,0.05) -- (528,0.55);
\node[legV,anchor=south] at (528,0.6) {mesure : $528 \pm 15$};
\foreach \v/\c in {405/blue!70!black,532/otGreenDark,650/red!75!black}{\fill[\c] (\v,-0.75) circle (2.4pt);}
\node[leg,text=blue!70!black,anchor=north] at (405,-0.85) {bleu 405};
\node[legV,anchor=north] at (532,-0.85) {vert 532};
\node[leg,text=red!75!black,anchor=north] at (650,-0.85) {rouge 650};
\end{tikzpicture}"""


# ====================================================================== port
FIGURES["ex11_port"] = r"""\begin{tikzpicture}
\fill[eau] (-3,-2.6) rectangle (3,2.2);
\foreach \y in {0.75,1.35,1.95}{\draw[otNavy,line width=0.8pt] (-2.9,\y) -- (2.9,\y);}
\fill[otInk!55] (-3,-0.1) rectangle (-0.375,0.15);
\fill[otInk!55] (0.375,-0.1) rectangle (3,0.15);
\begin{scope}
\clip (-3,-2.6) rectangle (3,-0.1);
\foreach \r in {0.6,1.2,1.8,2.4}{\draw[otNavy,line width=0.8pt] (0,0) circle (\r);}
\end{scope}
\draw[otMuted,line width=0.5pt,<->] (-0.375,0.3) -- (0.375,0.3);
\node[leg,anchor=south] at (0,0.32) {$a$};
\node[leg,anchor=east] at (-3.1,1.35) {houle\\(large)};
\node[leg,anchor=east] at (-3.1,0.0) {digues};
\node[leg,anchor=east] at (-3.1,-1.6) {port};
\fill[otOrange!80!black] (-2.1,-1.3) rectangle (-1.8,-1.15);
\end{tikzpicture}"""


# ====================================================================== deux enceintes
def enceintes(cor):
    s = "\\begin{tikzpicture}\n"
    for y in (0.6, -0.6):
        s += f"\\filldraw[fill=otInk!60,draw=otInk!80] (-0.3,{y - 0.25}) rectangle (0,{y + 0.25});\n"
    s += "\\draw[cote] (-0.55,-0.6) -- (-0.55,0.6);\n\\node[legG,anchor=east] at (-0.6,0) {$b$};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0,0) -- (4.2,0);\n"
    s += "\\draw[otInk!60,line width=0.8pt,-{Stealth[length=2mm]}] (4.2,-0.4) -- (4.2,3.2);\n"
    s += "\\node[leg,anchor=west] at (4.25,3.1) {$x$};\n"
    u = 0.42  # cm par mètre
    for xm in ((0.0, 2.0, 4.0, 6.0) if cor else ()):
        s += f"\\fill[otGreenDark] (4.2,{xm * u:.3f}) circle (2.2pt);\n"
        s += f"\\node[legV,anchor=west] at (4.35,{xm * u:.3f}) {{{xm:.0f} m : fort}};\n"
    for xm in ((1.0, 3.0, 5.0) if cor else ()):
        s += f"\\fill[red!65!black] (4.2,{xm * u:.3f}) circle (2.2pt);\n"
        s += f"\\node[leg,text=red!65!black,anchor=west] at (4.35,{xm * u:.3f}) {{{xm:.0f} m : faible}};\n"
    s += "\\draw[cote] (0,-0.85) -- (4.2,-0.85);\n\\node[legG,anchor=north] at (2.1,-0.9) {$D = 6{,}0$ m};\n"
    s += "\\node[leg,anchor=north] at (-0.15,-1.0) {enceintes};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_enceintes"] = enceintes(False)
FIGURES["ex12_cor"] = enceintes(True)


# ====================================================================== reprise du 2026-11-19
from math import atan2 as _atan2, cos as _cos, sin as _sin, radians as _rad


# ---------------------------------------------------------------------- cours : différence de marche
def _marche():
    S1, S2, M = (0.0, 0.7), (0.0, -0.7), (4.6, 1.9)
    s = "\\begin{tikzpicture}\n"
    for (x, y), nom in ((S1, "S_1"), (S2, "S_2")):
        s += f"\\fill[otNavy] ({x},{y}) circle (2.2pt); \\node[legN,anchor=east] at ({x - 0.12},{y}) {{${nom}$}};\n"
    s += f"\\fill[otInk] ({M[0]},{M[1]}) circle (2.2pt); \\node[leg,anchor=west] at ({M[0] + 0.12},{M[1]}) {{$M$}};\n"
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({S1[0]},{S1[1]}) -- ({M[0]},{M[1]});\n"
    s += f"\\draw[otGreenDark,line width=0.9pt] ({S2[0]},{S2[1]}) -- ({M[0]},{M[1]});\n"
    for (x, y), col, nom, cote in ((S1, "legO", "d_1", 1), (S2, "legV", "d_2", -1)):
        mx, my = (x + M[0]) / 2, (y + M[1]) / 2
        ang = _atan2(M[1] - y, M[0] - x)
        nx, ny = -_sin(ang) * cote, _cos(ang) * cote
        s += f"\\node[{col}] at ({mx + 0.3 * nx:.3f},{my + 0.3 * ny:.3f}) {{${nom}$}};\n"
    s += "\\node[legG,anchor=north,align=center] at (2.3,-1.1) {différence de marche : $\\delta = d_2 - d_1$ ;\\\\constructives si $\\delta = k\\lambda$, destructives si $\\delta = \\left(k + \\frac{1}{2}\\right)\\lambda$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_marche"] = _marche()

# ---------------------------------------------------------------------- cours : une fente, deux fentes (profils d'éclairement)
_env = "(sin(deg(pi*x))/(pi*x))^2"
FIGURES["c_profils"] = r"""\begin{tikzpicture}
\pgfplotsset{pf/.style={otWeb, width=6.6cm, height=3.0cm, xmin=-2.6, xmax=2.6, ymin=0, ymax=1.15, axis lines=left,
  x label style={at={(rel axis cs:1,0)},anchor=west}, xtick=\empty, ytick=\empty, xlabel={$x$}, ylabel={}, clip=false}}
\begin{axis}[pf, name=h]
\node[legG,anchor=south west] at (rel axis cs:0.02,1.0) {éclairement};
\addplot[laser,line width=1.1pt,domain=-2.5:2.5,samples=400] {""" + _env + r"""};
\node[leg,anchor=south west,align=left] at (axis cs:0.75,0.62) {une fente :\\diffraction};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:-1,1.08) -- (axis cs:1,1.08);
\node[legG,anchor=west] at (axis cs:1.08,1.08) {tache centrale};
\end{axis}
\begin{axis}[pf, at={(h.south west)}, anchor=north west, yshift=-1.0cm]
\node[legG,anchor=south west] at (rel axis cs:0.02,1.0) {éclairement};
\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,domain=-2.5:2.5,samples=400] {""" + _env + r"""};
\addplot[laser,line width=1.0pt,domain=-2.5:2.5,samples=600] {""" + _env + r"""*cos(deg(4*pi*x))^2};
\node[leg,anchor=south west,align=left] at (axis cs:0.75,0.62) {deux fentes :\\franges dans la tache};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 1 : rapport a / lambda (corrigé)
FIGURES["ex1_rapports_cor"] = r"""\begin{tikzpicture}
\begin{semilogxaxis}[otWeb, width=7.4cm, height=4.4cm, xmin=0.5, xmax=1e7, ymin=0.4, ymax=4.6,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, ytick=\empty, ylabel={}, xlabel={$\dfrac{a}{\lambda}$}, clip=false,
  xtick={1,10,100,1e3,1e4,1e5,1e6}]
\fill[otGreen!15] (axis cs:0.5,0.4) rectangle (axis cs:100,4.6);
\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:100,0.4) -- (axis cs:100,4.6);
\addplot[only marks,mark=*,mark size=2.4pt,otNavy] coordinates {(1.5,4) (1.32,3) (26,2) (1.5e6,1)};
\node[legN,anchor=west] at (axis cs:2.2,4) {houle};
\node[legN,anchor=west,align=left] at (axis cs:2.0,3) {son\\grave};
\node[legN,anchor=east,align=right] at (axis cs:19,2) {son\\aigu};
\node[legN,anchor=east] at (axis cs:9e5,1) {lumière};
\node[legV,anchor=west,align=left] at (axis cs:0.62,1) {diffraction\\nette};
\end{semilogxaxis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------- exercice 11 : diffraction de la houle par la passe (corrigé, vue de dessus)
def _houle():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!8] (-3.2,-2.6) rectangle (3.2,1.6);\n"
    s += "\\draw[otInk!75,line width=2.2pt] (-3.2,0) -- (-0.6,0) (0.6,0) -- (3.2,0);\n"
    for y in (0.6, 1.0, 1.4):
        s += f"\\draw[otNavy!60,line width=0.7pt] (-2.8,{y}) -- (2.8,{y});\n"
    s += "\\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (2.95,1.5) -- (2.95,0.6);\n"
    for th, col, dash, lab, anc in ((46, "otOrange!85!black", "", r"$\lambda = 96$ m : $\theta \approx 46^\circ$", "north east"),
                                    (14, "otGreenDark", ",dash pattern=on 3pt off 2pt", r"$\lambda = 30$ m : $\theta \approx 14^\circ$", "north west")):
        t = _rad(th)
        L = 2.4
        for sg in (-1, 1):
            s += f"\\draw[{col},line width=0.9pt{dash}] (0,0) -- ({sg * L * _sin(t):.3f},{-L * _cos(t):.3f});\n"
    s += "\\node[legO,anchor=north] at (0,-2.7) {trait plein, $\\lambda = 96$ m : $\\theta \\approx 46^\\circ$};\n"
    s += "\\node[legV,anchor=north] at (0,-3.15) {pointillés, $\\lambda = 30$ m : $\\theta \\approx 14^\\circ$};\n"
    s += "\\node[leg,anchor=north] at (-2.2,-0.1) {digue};\n\\node[leg,anchor=north] at (2.2,-0.1) {digue};\n"
    s += "\\node[legG,anchor=south] at (0,0.1) {passe $120$ m};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_houle_cor"] = _houle()


# ---------------------------------------------------------------------- exercice 5 : cheveu vertical, figure horizontale (corrigé)
FIGURES["ex5_cheveu_cor"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.6pt,fill=otNavy!5] (-5.4,-0.95) rectangle (-3.6,0.6);
\fill[laser!30] (-4.5,-0.17) circle (0.28);
\draw[otInk,line width=1.3pt] (-4.5,-0.95) -- (-4.5,0.6);
\node[leg,anchor=north] at (-4.5,-1.05) {cheveu vertical};
\draw[laser,line width=1.0pt,-{Stealth[length=2.2mm]}] (-3.45,-0.17) -- (-2.05,-0.17);
\draw[otMuted,line width=0.6pt,fill=otNavy!5] (-1.95,-0.95) rectangle (1.95,0.6);
\fill[laser] (0,-0.17) ellipse (0.6 and 0.27);
\foreach \x/\o in {0.93/0.75,1.55/0.45} {
  \fill[laser,opacity=\o] (\x,-0.17) ellipse (0.28 and 0.2);
  \fill[laser,opacity=\o] (-\x,-0.17) ellipse (0.28 and 0.2);
}
\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.6,-0.58) -- (0.6,-0.58);
\node[legG,anchor=north] at (0,-0.62) {$L$};
\node[leg,anchor=north] at (0,-1.05) {figure horizontale};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 6 : franges dans la tache de diffraction (corrigé)
_envmm = "(sin(deg(pi*x/25.32))/(pi*x/25.32))^2"
FIGURES["ex6_tache_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=3.8cm, xmin=-36, xmax=36, ymin=0, ymax=1.18, axis lines=left,
  x label style={at={(rel axis cs:1,0)},anchor=west}, ytick=\empty, ylabel={}, xlabel={$x$ (mm)}, clip=false,
  xtick={-25.32,0,25.32}, xticklabels={$-25{,}3$,$0$,$25{,}3$}, xmajorgrids=false, ymajorgrids=false]
\node[legG,anchor=south west] at (rel axis cs:0.02,1.0) {éclairement};
\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,domain=-35:35,samples=600] {""" + _envmm + r"""};
\addplot[laser,line width=1.0pt,domain=-35:35,samples=900] {""" + _envmm + r"""*cos(deg(pi*x/5.064))^2};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:-25.32,1.08) -- (axis cs:25.32,1.08);
\node[legG,anchor=south] at (axis cs:0,1.1) {$50{,}6$ mm};
\node[leg,anchor=west,align=left] at (axis cs:27,0.55) {$9$ franges\\brillantes};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : montages des énoncés (écran vierge)
def montage_laser(obstacle, nom_obstacle, laser_txt, D_txt):
    s = r"""\begin{tikzpicture}
\filldraw[fill=otInk!70,draw=otInk!80] (-0.9,-0.18) rectangle (0,0.18);
"""
    s += f"\\node[leg,anchor=north,align=center] at (-0.45,-0.25) {{laser\\\\{laser_txt}}};\n"
    s += "\\draw[laser,line width=1.2pt] (0,0) -- (1.6,0);\n"
    if obstacle == "fente":
        s += "\\fill[otInk!70] (1.6,0.12) rectangle (1.72,1.4);\n\\fill[otInk!70] (1.6,-0.12) rectangle (1.72,-1.4);\n"
    elif obstacle == "fentes":
        s += ("\\fill[otInk!70] (1.6,0.42) rectangle (1.72,1.4);\n\\fill[otInk!70] (1.6,0.24) rectangle (1.72,-0.24);\n"
              "\\fill[otInk!70] (1.6,-0.42) rectangle (1.72,-1.4);\n")
    else:
        s += "\\fill[otOrange!85!black] (1.64,-1.4) rectangle (1.68,1.4);\n"
    s += f"\\node[leg,anchor=south,align=center] at (1.66,1.45) {{{nom_obstacle}}};\n"
    s += "\\draw[otInk!70,line width=1.2pt] (5.6,-1.6) -- (5.6,1.6);\n\\node[leg,anchor=south] at (5.6,1.65) {écran};\n"
    s += f"\\draw[cote] (1.72,-1.75) -- (5.6,-1.75);\n\\node[legG,anchor=north] at (3.66,-1.8) {{{D_txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_fente"] = montage_laser("fente", "fente\\\\$a = 0{,}10$ mm", "$650$ nm", "$D = 2{,}0$ m")
FIGURES["en5_cheveu"] = montage_laser("cheveu", "cheveu tendu\\\\verticalement", "$650$ nm", "$D = 2{,}00$ m")
FIGURES["en6_young"] = montage_laser("fentes", "deux fentes\\\\$b = 0{,}25$ mm", "$633$ nm", "$D = 2{,}0$ m")
