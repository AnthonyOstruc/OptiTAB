# -*- coding: utf-8 -*-
r"""Figures du quiz « Diffraction et interférences » (physique-chimie Terminale, notion 453).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, laser, guide) ;
ajouts : cote, coteN, coteV (cotes à deux flèches), couleurs bleuL (450 et 480 nm) et orangeL (594 nm).
Figures d'écran CALCULÉES : éclairement sinc² (une fente) et sinc² × cos² (deux fentes), rendu par bandes
(couleur du laser mêlée au blanc, ou blanc sur noir pour les photographies), positions des franges et bords
de tache exacts ; géométrie des haut-parleurs à l'échelle ; valeurs dans POINTS, relues par verif_quiz.py.
Énoncés sans vert ; la photographie de l'épreuve est en noir et blanc (la couleur donnerait le laser).
"""
import importlib.util
from math import atan, cos, degrees, pi, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig453_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\colorlet{bleuL}{blue!78!black}
\colorlet{orangeL}{orange!92!black}
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  fl/.style={line width=0.8pt,-{Stealth[length=2.0mm]}},
}
"""
FIGURES = {}
POINTS = {}

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt}, clip=false, xmajorgrids=false, ymajorgrids=false, ")


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def sinc2(u):
    return 1.0 if abs(u) < 1e-12 else (sin(u) / u) ** 2


def bande(y, x0, x1, inten, coul, h=0.42, n=220, gamma=0.5, fond="white"):
    """Bande d'écran entre x0 et x1 (cm) : éclairement inten(x) entre 0 et 1, couleur coul mêlée au fond."""
    s = f"\\fill[{fond}] ({f(x0)},{f(y - h / 2)}) rectangle ({f(x1)},{f(y + h / 2)});\n"
    dx = (x1 - x0) / n
    for j in range(n):
        xa = x0 + j * dx
        p = round(100 * max(0.0, min(1.0, inten(xa + dx / 2))) ** gamma)
        if p < 2:
            continue
        s += f"\\fill[{coul}!{p}!{fond}] ({f(xa)},{f(y - h / 2)}) rectangle ({f(min(x1, xa + dx + 0.006))},{f(y + h / 2)});\n"
    return s + f"\\draw[otMuted,line width=0.4pt] ({f(x0)},{f(y - h / 2)}) rectangle ({f(x1)},{f(y + h / 2)});\n"


def deux_fentes(demi, i):
    """Éclairement de deux fentes : enveloppe de diffraction (premier zéro en ±demi) × franges d'interfrange i."""
    return lambda x: sinc2(pi * x / demi) * cos(pi * x / i) ** 2


# ====================================================================== a1 : fente plus fine, tache plus large
def a1_corrige():
    s = ""
    for y, demi, titre, lab in ((0.0, 0.25, r"fente de $0{,}30$ mm", r"$L$"),
                                (-1.8, 1.25, r"fente de $0{,}06$ mm", r"$5\,L$")):
        s += f"\\node[leg,anchor=south west] at (-3.0,{f(y + 0.29)}) {{{titre}}};\n"
        s += bande(y, -3.0, 3.0, lambda x, d=demi: sinc2(pi * x / d), "laser")
        s += f"\\draw[coteV] ({f(-demi)},{f(y - 0.42)}) -- ({f(demi)},{f(y - 0.42)});\n"
        s += f"\\node[legV,anchor=north] at (0,{f(y - 0.47)}) {{{lab}}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-2.8) {même laser, même écran : $L = \\frac{2\\,\\lambda\\,D}{a}$\\\\"
          "fente $5$ fois plus fine : tache $5$ fois plus large};\n")
    POINTS["a1"] = {"demi": (0.25, 1.25)}
    return fig(s)


# ====================================================================== a2 : rapports a / lambda
A2 = [("houle", 35.0, 70.0), ("son", 1.0, 0.80), ("fente", 500e-9, 25e-6), ("trou", 520e-9, 5.0e-3), ("fenêtre", 0.5e-6, 1.0)]


def a2_corrige():
    r = [a / lam for _, lam, a in A2]
    POINTS["a2"] = r
    etiq = [(r"$2{,}0$", "west", 1.4), (r"$0{,}8$", "west", 1.4), (r"$50$", "east", 0.72),
            (r"$\approx 10^{4}$", "west", 1.4), (r"$2 \times 10^{6}$", "east", 0.72)]
    corps = r"\fill[otGreen!15] (axis cs:0.3,0.4) rectangle (axis cs:100,5.6);" "\n"
    corps += r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:100,0.4) -- (axis cs:100,5.6);" "\n"
    for k, (ratio, (txt, anc, fac)) in enumerate(zip(r, etiq)):
        y = 5 - k
        corps += f"\\fill[otNavy] (axis cs:{ratio:.6g},{y}) circle (2.3pt);\n"
        corps += f"\\node[legN,anchor={anc}] at (axis cs:{ratio * fac:.6g},{y}) {{{txt}}};\n"
    corps += r"\node[legV,anchor=west,align=left] at (axis cs:0.36,1.5) {diffraction\\nette};" "\n"
    return fig(r"\begin{semilogxaxis}[otWeb, width=6.6cm, height=4.4cm, " + AXES
               + r"xmin=0.3, xmax=1e7, ymin=0.4, ymax=5.6, ytick={1,2,3,4,5}, "
               r"yticklabels={fenêtre,trou,fente,son,houle}, xtick={1,10,100,1000,1e4,1e5,1e6}, "
               r"xlabel={$\frac{a}{\lambda}$}, ylabel={}]" "\n" + corps + "\\end{semilogxaxis}\n")


# ====================================================================== a3 : fente horizontale
def a3_enonce():
    s = "\\fill[otInk!55] (0,0) rectangle (2.4,2.4);\n"
    s += "\\fill[white] (0.25,1.15) rectangle (2.15,1.25);\n"
    s += "\\draw[laser,line width=0.8pt,dash pattern=on 2pt off 1.5pt] (1.2,1.2) circle (0.32);\n"
    s += "\\draw[otMuted,line width=0.5pt] (1.48,1.36) -- (2.7,1.95);\n"
    s += "\\node[legR,anchor=west] at (2.72,1.95) {faisceau laser};\n"
    s += "\\draw[otMuted,line width=0.5pt] (2.05,1.2) -- (2.7,0.9);\n"
    s += "\\node[leg,anchor=west] at (2.72,0.9) {fente horizontale};\n"
    s += "\\node[legG,anchor=north] at (1.2,-0.08) {plaque vue de face};\n"
    return fig(s)


def ecran_face(motif):
    s = "\\fill[otInk!5] (-1.3,-1.3) rectangle (1.3,1.3);\n\\draw[otMuted,line width=0.5pt] (-1.3,-1.3) rectangle (1.3,1.3);\n"
    if motif in ("h", "v"):
        taches = [(0.0, 0.55, 0.17, "laser"), (0.8, 0.2, 0.13, "laser!60"), (-0.8, 0.2, 0.13, "laser!60"),
                  (1.13, 0.07, 0.09, "laser!30"), (-1.13, 0.07, 0.09, "laser!30")]
        for c, rl, rt, col in taches:
            x, y, rx, ry = (c, 0.0, rl, rt) if motif == "h" else (0.0, c, rt, rl)
            s += f"\\fill[{col}] ({f(x)},{f(y)}) ellipse ({f(rx)} and {f(ry)});\n"
    elif motif == "point":
        s += "\\fill[laser] (0,0) circle (0.17);\n"
    else:
        s += "\\fill[laser] (0,0) circle (0.42);\n"
        s += "\\draw[laser!55,line width=2.2pt] (0,0) circle (0.7);\n\\draw[laser!30,line width=1.6pt] (0,0) circle (1.0);\n"
    return fig(s)


# ====================================================================== montages à une fente (a4, a5)
XF, XE = 0.9, 3.9


def montage(laser_txt, coul, obstacle, obst_txt, D_txt, L_txt, cor=False, calc=None, demi=0.8):
    s = "\\filldraw[fill=otInk!70,draw=otInk!80] (-0.6,-0.16) rectangle (0,0.16);\n"
    s += f"\\node[leg,anchor=north,align=center] at (-0.3,-0.24) {{laser\\\\{laser_txt}}};\n"
    s += f"\\draw[{coul},line width=1.2pt] (0,0) -- ({f(XF)},0);\n"
    s += f"\\fill[{coul}!14] ({f(XF)},0) -- ({f(XE)},{f(demi)}) -- ({f(XE)},{f(-demi)}) -- cycle;\n"
    s += f"\\draw[{coul},line width=0.6pt] ({f(XF)},0) -- ({f(XE)},{f(demi)}) ({f(XF)},0) -- ({f(XE)},{f(-demi)});\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(XF)},0) -- ({f(XE)},0);\n"
    if obstacle == "fente":
        s += f"\\fill[otInk!70] ({f(XF - 0.06)},0.1) rectangle ({f(XF + 0.06)},1.3);\n"
        s += f"\\fill[otInk!70] ({f(XF - 0.06)},-0.1) rectangle ({f(XF + 0.06)},-1.3);\n"
    else:
        s += f"\\fill[otOrange!85!black] ({f(XF - 0.025)},-1.3) rectangle ({f(XF + 0.025)},1.3);\n"
    s += f"\\node[leg,anchor=south,align=center] at ({f(XF)},1.36) {{{obst_txt}}};\n"
    s += f"\\draw[otInk!70,line width=1.2pt] ({f(XE)},-1.75) -- ({f(XE)},1.75);\n"
    s += f"\\node[leg,anchor=south] at ({f(XE)},1.8) {{écran}};\n"
    s += f"\\fill[{coul}] ({f(XE + 0.03)},{f(-demi)}) rectangle ({f(XE + 0.17)},{f(demi)});\n"
    for sg in (1, -1):
        y0, y1 = sorted((sg * demi * 1.14, sg * demi * 1.86))
        s += f"\\fill[{coul}!50] ({f(XE + 0.03)},{f(y0)}) rectangle ({f(XE + 0.13)},{f(y1)});\n"
    xc = XE + 0.42
    s += f"\\draw[{'coteV' if cor else 'coteN'}] ({f(xc)},{f(-demi)}) -- ({f(xc)},{f(demi)});\n"
    s += f"\\draw[guide] ({f(XE + 0.22)},{f(demi)}) -- ({f(xc + 0.1)},{f(demi)}) ({f(XE + 0.22)},{f(-demi)}) -- ({f(xc + 0.1)},{f(-demi)});\n"
    s += f"\\node[{'legV' if cor else 'legN'},anchor=west,align=left] at ({f(xc + 0.1)},0) {{{L_txt}}};\n"
    s += f"\\draw[cote] ({f(XF)},-1.62) -- ({f(XE)},-1.62);\n"
    s += f"\\node[legG,anchor=north] at ({f((XF + XE) / 2)},-1.66) {{{D_txt}}};\n"
    if cor:
        ang = degrees(atan(demi / (XE - XF)))
        s += f"\\draw[otGreenDark,line width=0.7pt] ({f(XF + 1.8)},0) arc[start angle=0,end angle={ang:.2f},radius=1.8];\n"
        s += f"\\node[legV,anchor=west] at ({f(XF + 1.86)},0.22) {{$\\theta$}};\n"
        s += f"\\node[legV,anchor=north,align=center] (calc) at ({f((XF + XE) / 2)},-2.05) {{{calc}}};\n"
        s += "\\node[legG,anchor=north] at (calc.south) {angles agrandis pour la lisibilité};\n"
    else:
        s += f"\\node[legG,anchor=north] at ({f((XF + XE) / 2)},-2.05) {{angles agrandis pour la lisibilité}};\n"
    return fig(s)


A4 = {"lam": 450e-9, "a": 75e-6, "D": 3.0}
A4["theta"] = A4["lam"] / A4["a"]
A4["L"] = 2 * A4["D"] * A4["theta"]
A5 = {"lam": 635e-9, "D": 2.40, "L": 3.81e-2}
A5["theta"] = A5["L"] / (2 * A5["D"])
A5["a"] = A5["lam"] / A5["theta"]
POINTS["a4"], POINTS["a5"] = A4, A5


def a4(cor):
    return montage(r"$450$ nm", "bleuL", "fente", r"fente\\$a = 75\ \mu$m", r"$D = 3{,}0$ m",
                   r"$L \approx$\\$36$ mm" if cor else r"$L$ ?", cor,
                   r"$\theta = \frac{\lambda}{a} = 6{,}0 \times 10^{-3}$ rad\\[3pt]$L = 2\,D\,\theta \approx 36$ mm")


def a5(cor):
    return montage(r"$635$ nm", "laser", "fil", r"fil de nylon\\diamètre $a$ ?", r"$D = 2{,}40$ m",
                   r"$L =$\\$3{,}81$ cm", cor,
                   r"$\theta = \frac{L}{2D} \approx 7{,}94 \times 10^{-3}$ rad\\[3pt]$a =\frac{\lambda}{\theta} \approx 80\ \mu$m")


# ====================================================================== b1 : opposition de phase
def sinus(y0, amp, deph, dom, coul, style="", T=2.0):
    return (f"\\draw[{coul},line width=1.1pt{style},domain=0:{dom},samples=140] "
            f"plot (\\x,{{{y0}+{amp}*sin(360*\\x/{T}+{deph})}});\n")


def b1_corrige():
    s = "\\draw[otMuted,line width=0.5pt,-{Stealth[length=2mm]}] (0,0) -- (4.3,0);\n\\node[legG,anchor=north] at (4.3,-0.06) {$t$};\n"
    s += sinus(0, 0.5, 0, 4.05, "otNavy", ",dash pattern=on 3pt off 1.5pt", T=1.8)
    s += sinus(0, 0.5, 180, 4.05, "otOrange!85!black", ",dash pattern=on 1.2pt off 1.5pt", T=1.8)
    s += "\\draw[otGreenDark,line width=1.6pt] (0,0) -- (4.05,0);\n"
    s += "\\node[legN,anchor=west] at (4.5,0.5) {$s_1$};\n\\node[legO,anchor=west] at (4.5,-0.5) {$s_2$};\n"
    s += "\\node[legV,anchor=west] at (4.5,0) {somme $\\approx 0$};\n"
    s += "\\node[legV,anchor=south west] at (0,0.72) {$\\delta = 1{,}20$ m $= 1{,}5\\,\\lambda$ : opposition de phase};\n"
    return fig(s)


# ====================================================================== b3 : deux haut-parleurs et un micro (à l'échelle, 1 cm pour 1 m)
B3 = {"e": 1.2, "d1": 4.00, "d2": 4.50}
_yM = (B3["d2"] ** 2 - B3["d1"] ** 2) / (4 * B3["e"] / 2)
_xM = sqrt(B3["d1"] ** 2 - (_yM - B3["e"] / 2) ** 2)
B3["M"] = (_xM, _yM)
POINTS["b3"] = B3


def hp(x, y):
    return (f"\\filldraw[fill=otInk!60,draw=otInk!80] ({f(x - 0.3)},{f(y - 0.1)}) rectangle ({f(x - 0.14)},{f(y + 0.1)});\n"
            f"\\filldraw[fill=otInk!40,draw=otInk!80] ({f(x - 0.14)},{f(y - 0.1)}) -- ({f(x)},{f(y - 0.22)}) -- ({f(x)},{f(y + 0.22)}) -- ({f(x - 0.14)},{f(y + 0.1)}) -- cycle;\n")


def b3(cor):
    e = B3["e"]
    xM, yM = B3["M"]
    s = hp(0, e / 2) + hp(0, -e / 2)
    s += f"\\node[legN,anchor=east] at (-0.36,{f(e / 2)}) {{$S_1$}};\n\\node[legN,anchor=east] at (-0.36,{f(-e / 2)}) {{$S_2$}};\n"
    s += f"\\draw[otOrange!85!black,line width=0.9pt] (0,{f(e / 2)}) -- ({f(xM)},{f(yM)});\n"
    s += f"\\draw[otNavy,line width=0.9pt] (0,{f(-e / 2)}) -- ({f(xM)},{f(yM)});\n"
    s += f"\\fill[otInk] ({f(xM)},{f(yM)}) circle (2.2pt);\n\\node[leg,anchor=west] at ({f(xM + 0.12)},{f(yM)}) {{micro $M$}};\n"
    s += "\\node[legO,anchor=south] at (1.6,1.47) {$d_1 = 4{,}00$ m};\n"
    s += "\\node[legN,anchor=north] at (2.4,0.2) {$d_2 = 4{,}50$ m};\n"
    s += "\\node[legG,anchor=north,align=center] at (1.9,-1.0) {même générateur : $S_1$ et $S_2$ émettent en phase\\\\(distances à l'échelle)};\n"
    if cor:
        s += ("\\node[legV,anchor=north,align=center] at (1.9,-1.85) {$\\delta = d_2 - d_1 = 0{,}50$ m $= \\frac{\\lambda}{2}$ pour $k = 0$\\\\"
              "$\\lambda = 1{,}00$ m, $f = \\frac{v}{\\lambda} = 340$ Hz};\n")
    return fig(s)


# ====================================================================== b4 : delta = 1,25 lambda, amplitude 1,41
def b4_corrige():
    corps = (r"\addplot[otNavy,line width=1.0pt,dash pattern=on 3pt off 1.5pt,domain=0:0.875,samples=120] {sin(360*x)};" "\n"
             r"\addplot[otOrange!85!black,line width=1.0pt,dash pattern=on 1.2pt off 1.5pt,domain=0:0.875,samples=120] {sin(360*x+90)};" "\n"
             r"\addplot[otGreenDark,line width=1.4pt,domain=0:0.875,samples=120] {sin(360*x)+sin(360*x+90)};" "\n"
             r"\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,1.4142) -- (axis cs:0.125,1.4142);" "\n"
             r"\node[legV,anchor=south west] at (axis cs:0.14,1.45) {amplitude $1{,}41$};" "\n"
             r"\node[legN,anchor=west] at (axis cs:0.9,-0.7071) {$s_1$};" "\n"
             r"\node[legO,anchor=west] at (axis cs:0.9,0.7071) {$s_2$};" "\n"
             r"\node[legV,anchor=west] at (axis cs:0.9,0) {$s_1 + s_2$};" "\n")
    return fig(r"\begin{axis}[otWeb, width=5.6cm, height=4.0cm, " + AXES
               + r"xmin=0, xmax=1, ymin=-1.6, ymax=1.9, xtick={0,0.25,0.5,0.75,1}, "
               r"xticklabels={$0$,$\frac{T}{4}$,$\frac{T}{2}$,$\frac{3T}{4}$,$T$}, ytick={-1,0,1}, "
               r"xlabel={$t$}, ylabel={signal}]" "\n" + corps + "\\end{axis}\n"
               r"\node[legV,anchor=north,align=center] at (2.3,-0.75) {$\varphi = 2\pi\,\frac{\delta}{\lambda} = 2\pi + \frac{\pi}{2}$ :\\même effet que $\varphi = \frac{\pi}{2}$};" "\n")


# ====================================================================== b5 : retard d'une demi-période (250 Hz, T = 4,0 ms)
def b5_corrige():
    corps = (r"\addplot[otNavy,line width=1.0pt,dash pattern=on 3pt off 1.5pt,domain=0:7,samples=160] {sin(90*x)};" "\n"
             r"\addplot[otOrange!85!black,line width=1.0pt,dash pattern=on 1.2pt off 1.5pt,domain=0:7,samples=160] {sin(90*(x-2))};" "\n"
             r"\draw[otGreenDark,line width=1.5pt] (axis cs:0,0) -- (axis cs:7,0);" "\n"
             r"\draw[guide] (axis cs:1,1) -- (axis cs:1,1.38) (axis cs:3,1) -- (axis cs:3,1.38);" "\n"
             r"\draw[coteV] (axis cs:1,1.3) -- (axis cs:3,1.3);" "\n"
             r"\node[legV,anchor=south] at (axis cs:2,1.36) {$\tau = 2{,}0$ ms};" "\n"
             r"\draw[guide] (axis cs:3,-1) -- (axis cs:3,-1.38) (axis cs:7,-1) -- (axis cs:7,-1.38);" "\n"
             r"\draw[cote] (axis cs:3,-1.3) -- (axis cs:7,-1.3);" "\n"
             r"\node[legG,anchor=north] at (axis cs:5,-1.36) {$T = 4{,}0$ ms};" "\n"
             r"\node[legN,anchor=west] at (axis cs:7.15,-1) {$s$};" "\n"
             r"\node[legO,anchor=west] at (axis cs:7.15,1) {$s'$};" "\n"
             r"\node[legV,anchor=west] at (axis cs:7.15,0) {$s + s'$};" "\n")
    return fig(r"\begin{axis}[otWeb, width=5.9cm, height=4.4cm, " + AXES
               + r"xmin=0, xmax=8, ymin=-1.9, ymax=1.9, xtick={0,2,4,6,8}, ytick=\empty, "
               r"xlabel={$t$ (ms)}, ylabel={}]" "\n" + corps + "\\end{axis}\n"
               r"\node[legG,anchor=north,align=center] at (2.3,-0.85) {$s$ : bourdonnement ; $s'$ : copie retardée de $\frac{T}{2}$};" "\n")


# ====================================================================== c1 : b divisé par 2, i doublé
def c1_corrige():
    s = ""
    for y, i, titre, lab in ((0.0, 0.4, r"$b = 0{,}44$ mm", r"$i$"), (-1.8, 0.8, r"$b = 0{,}22$ mm", r"$2\,i$")):
        s += f"\\node[leg,anchor=south west] at (-3.0,{f(y + 0.29)}) {{{titre}}};\n"
        s += bande(y, -3.0, 3.0, lambda x, ii=i: cos(pi * x / ii) ** 2, "laser")
        s += f"\\draw[coteV] (0,{f(y - 0.42)}) -- ({f(i)},{f(y - 0.42)});\n"
        s += f"\\draw[otGreenDark,line width=0.4pt] (0,{f(y - 0.21)}) -- (0,{f(y - 0.5)}) ({f(i)},{f(y - 0.21)}) -- ({f(i)},{f(y - 0.5)});\n"
        s += f"\\node[legV,anchor=north] at ({f(i / 2)},{f(y - 0.47)}) {{{lab}}};\n"
    s += ("\\node[legV,anchor=north,align=center] at (0,-2.8) {$i = \\frac{\\lambda\\,D}{b}$ : fentes deux fois plus proches,\\\\"
          "franges deux fois plus espacées};\n")
    POINTS["c1"] = (0.4, 0.8)
    return fig(s)


# ====================================================================== c2 : effet de chaque modification
C2 = [("référence : laser rouge", "leg", 0.5, 2.0, "laser"),
      (r"$D \times 2$ : $i \times 2$ (tout s'agrandit)", "legV", 1.0, 4.0, "laser"),
      (r"$b \times 2$ : $i \div 2$", "legV", 0.25, 2.0, "laser"),
      (r"laser bleu : $i \times 0{,}75$", "legV", 0.375, 1.5, "bleuL"),
      (r"$a \times 2$ : $i$ inchangé, tache plus étroite", "legV", 0.5, 1.0, "laser")]
POINTS["c2"] = C2


def c2_corrige():
    s = ""
    for k, (titre, st, i, demi, coul) in enumerate(C2):
        y = -1.05 * k
        s += f"\\node[{st},anchor=south west] at (-3.0,{f(y + 0.25)}) {{{titre}}};\n"
        s += bande(y, -3.0, 3.0, deux_fentes(demi, i), coul, h=0.38)
    return fig(s)


# ====================================================================== montage d'Young (c3, épreuve)
def young(laser_txt, coul, plaque_txt, D_txt, i_txt=None, cor=False, calc=None, franges=True, i_fig=0.45, xs=0.0):
    s = f"\\begin{{scope}}[xshift={xs}cm]\n"
    s += "\\filldraw[fill=otInk!70,draw=otInk!80] (-0.6,-0.16) rectangle (0,0.16);\n"
    s += f"\\node[leg,anchor=north,align=center] at (-0.3,-0.24) {{{laser_txt}}};\n"
    s += f"\\draw[{coul},line width=1.2pt] (0,0) -- ({f(XF)},0);\n"
    for yf in (0.33, -0.33):
        s += f"\\fill[{coul}!12] ({f(XF + 0.06)},{f(yf)}) -- ({f(XE)},1.5) -- ({f(XE)},-1.5) -- cycle;\n"
    s += f"\\fill[otInk!70] ({f(XF - 0.06)},0.42) rectangle ({f(XF + 0.06)},1.3);\n"
    s += f"\\fill[otInk!70] ({f(XF - 0.06)},-0.24) rectangle ({f(XF + 0.06)},0.24);\n"
    s += f"\\fill[otInk!70] ({f(XF - 0.06)},-1.3) rectangle ({f(XF + 0.06)},-0.42);\n"
    s += f"\\draw[cote] ({f(XF + 0.22)},-0.33) -- ({f(XF + 0.22)},0.33);\n"
    s += f"\\node[legG,anchor=west] at ({f(XF + 0.26)},0) {{$b$}};\n"
    s += f"\\node[leg,anchor=south,align=center] at ({f(XF)},1.36) {{{plaque_txt}}};\n"
    s += f"\\draw[otInk!70,line width=1.2pt] ({f(XE)},-1.75) -- ({f(XE)},1.75);\n"
    s += f"\\node[leg,anchor=south] at ({f(XE)},1.8) {{écran}};\n"
    if franges:
        for k in range(-3, 4):
            s += f"\\fill[{coul}] ({f(XE + 0.03)},{f(k * i_fig - 0.08)}) rectangle ({f(XE + 0.2)},{f(k * i_fig + 0.08)});\n"
        xc = XE + 0.45
        s += f"\\draw[{'coteV' if cor else 'coteN'}] ({f(xc)},0) -- ({f(xc)},{f(i_fig)});\n"
        s += f"\\draw[guide] ({f(XE + 0.24)},0) -- ({f(xc + 0.1)},0) ({f(XE + 0.24)},{f(i_fig)}) -- ({f(xc + 0.1)},{f(i_fig)});\n"
        s += f"\\node[{'legV' if cor else 'legN'},anchor=west,align=left] at ({f(xc + 0.1)},{f(i_fig / 2)}) {{{i_txt}}};\n"
    s += f"\\draw[cote] ({f(XF)},-1.62) -- ({f(XE)},-1.62);\n"
    s += f"\\node[legG,anchor=north] at ({f((XF + XE) / 2)},-1.66) {{{D_txt}}};\n"
    if cor:
        s += f"\\node[legV,anchor=north,align=center] (calc) at ({f((XF + XE) / 2)},-2.05) {{{calc}}};\n"
        s += "\\node[legG,anchor=north] at (calc.south) {$b$ et franges agrandis pour la lisibilité};\n"
    elif franges:
        s += f"\\node[legG,anchor=north] at ({f((XF + XE) / 2)},-2.05) {{$b$ et franges agrandis pour la lisibilité}};\n"
    return s + "\\end{scope}\n"


C3 = {"lam": 594e-9, "b": 0.27e-3, "D": 1.75}
C3["i"] = C3["lam"] * C3["D"] / C3["b"]
POINTS["c3"] = C3


def c3(cor):
    return fig(young(r"laser\\$594$ nm", "orangeL", r"deux fentes\\$b = 0{,}27$ mm", r"$D = 1{,}75$ m",
                     r"$i \approx$\\$3{,}85$ mm" if cor else r"$i$ ?", cor,
                     r"$i = \frac{\lambda\,D}{b} = \frac{594 \times 10^{-9} \times 1{,}75}{0{,}27 \times 10^{-3}}$\\$i \approx 3{,}85 \times 10^{-3}$ m"))


# ====================================================================== c4 : photographie en noir et blanc, 7 franges sur 18,0 mm
K4 = 0.3  # cm par mm
C4 = {"n": 7, "long": 18.0, "b": 0.24e-3, "D": 1.35, "x1": 1.0, "x7": 19.0}
C4["i"] = C4["long"] / (C4["n"] - 1) * 1e-3
C4["lam"] = C4["i"] * C4["b"] / C4["D"]
POINTS["c4"] = C4


def c4(cor):
    inten = lambda x: cos(pi * (x / K4 - C4["x1"]) / 3.0) ** 2  # noqa: E731
    s = bande(0, 0, 20 * K4, inten, "white", h=0.6, n=240, gamma=1.0, fond="black")
    for xm in (C4["x1"], C4["x7"]):
        s += f"\\fill[otNavy] ({f(xm * K4)},0.36) -- ({f(xm * K4 - 0.08)},0.5) -- ({f(xm * K4 + 0.08)},0.5) -- cycle;\n"
    s += f"\\draw[coteN] ({f(C4['x1'] * K4)},0.62) -- ({f(C4['x7'] * K4)},0.62);\n"
    s += f"\\node[legN,anchor=south] at ({f(10 * K4)},0.66) {{$18{{,}}0$ mm}};\n"
    if cor:
        for j in range(6):
            xa, xb = (C4["x1"] + 3 * j) * K4, (C4["x1"] + 3 * (j + 1)) * K4
            s += f"\\draw[coteV] ({f(xa)},-0.45) -- ({f(xb)},-0.45);\n"
            s += f"\\node[legV,anchor=north] at ({f((xa + xb) / 2)},-0.5) {{{j + 1}}};\n"
        s += ("\\node[legV,anchor=north,align=center] at (3.0,-0.95) {$7$ franges : $6$ interfranges, $i = \\frac{18{,}0}{6} = 3{,}00$ mm\\\\"
              "$\\lambda = \\frac{i\\,b}{D} \\approx 533$ nm};\n")
    else:
        s += "\\node[legG,anchor=north] at (3.0,-0.4) {photographie de l'écran (noir et blanc)};\n"
    return fig(s)


# ====================================================================== c5 : franges dans la tache de diffraction (2b/a = 6)
C5 = {"lam": 635e-9, "a": 0.060e-3, "b": 0.18e-3, "D": 2.2}
C5["demi"] = C5["lam"] * C5["D"] / C5["a"] * 1e3  # mm
C5["i"] = C5["lam"] * C5["D"] / C5["b"] * 1e3      # mm
POINTS["c5"] = C5


def c5_corrige():
    Lh, i = C5["demi"], C5["i"]
    env = f"(sin(deg(pi*x/{Lh:.4f}))/(pi*x/{Lh:.4f}))^2"
    corps = r"\node[legG,anchor=south west] at (rel axis cs:0.02,1.0) {éclairement};" "\n"
    corps += f"\\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,domain=-32:32,samples=600] {{{env}}};\n"
    corps += f"\\addplot[laser,line width=1.0pt,domain=-32:32,samples=900] {{{env}*cos(deg(pi*x/{i:.4f}))^2}};\n"
    I5 = lambda x: sinc2(pi * x / Lh) * cos(pi * x / i) ** 2  # noqa: E731
    maxima = []
    for k in range(-2, 3):  # maximum réel de chaque frange (légèrement décalé vers le centre par l'enveloppe)
        xm = max((k * i + j * 0.001 for j in range(-1500, 1501)), key=I5)
        maxima.append((xm, I5(xm)))
        corps += f"\\fill[otGreenDark] (axis cs:{xm:.4f},{I5(xm) + 0.05:.4f}) circle (1.8pt);\n"
    POINTS["c5"]["maxima"] = maxima
    corps += r"\node[legV,anchor=south west,align=left] at (axis cs:-31,0.55) {$5$ franges\\brillantes};" "\n"
    corps += f"\\node[legV,anchor=south,align=center] at (axis cs:26,0.34) {{ordre $3$\\\\éteint}};\n"
    corps += f"\\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (axis cs:26,0.33) -- (axis cs:{Lh + 0.4:.3f},0.04);\n"
    return fig(r"\begin{axis}[otWeb, width=6.6cm, height=3.9cm, " + AXES
               + f"xmin=-32, xmax=32, ymin=0, ymax=1.18, ytick=\\empty, ylabel={{}}, xlabel={{$x$ (mm)}}, "
               + f"xtick={{{-Lh:.3f},0,{Lh:.3f}}}, xticklabels={{$-23{{,}}3$,$0$,$23{{,}}3$}}]\n"
               + corps + "\\end{axis}\n"
               + r"\node[legV,anchor=north,align=center] at (2.6,-0.75) {$\frac{L}{i} = \frac{2\,b}{a} = 6$ : ordres $\pm 3$ sur les bords sombres};" "\n")


# ====================================================================== épreuve : la plaque à deux fentes
EX = {"b": 0.350e-3, "a": 0.070e-3, "D": 2.10, "lam": 450e-9, "n": 9, "long": 21.6, "xP": 4.05e-3}
EX["i"] = EX["lam"] * EX["D"] / EX["b"]          # 2,70 mm
EX["demi"] = EX["lam"] * EX["D"] / EX["a"]       # 13,5 mm
EX["deltaP"] = EX["b"] * EX["xP"] / EX["D"]      # 675 nm
EX["L"] = 2 * EX["demi"]
POINTS["ex"] = EX
KX = 0.2  # cm par mm sur les photographies
I_MM, DEMI_MM = EX["i"] * 1e3, EX["demi"] * 1e3


def photo(y, coul, fond, gamma=0.5, h=0.45, k=KX, xm=16):
    return bande(y, -xm * k, xm * k, lambda x: deux_fentes(DEMI_MM, I_MM)(x / k), coul, h=h, n=320, gamma=gamma, fond=fond)


KXE = 0.17  # cm par mm sur la photographie de l'énoncé (figure plus étroite pour le téléphone)


def ex_enonce():
    s = young(r"laser\\étiquette\\effacée", "otMuted", r"deux fentes, largeur $a$\\$b = 0{,}350$ mm", r"$D = 2{,}10$ m",
              franges=False, xs=-1.6)
    s += photo(-3.0, "white", "black", gamma=0.6, k=KXE, xm=15)
    s += f"\\draw[coteN] ({f(-4 * I_MM * KXE)},-2.62) -- ({f(4 * I_MM * KXE)},-2.62);\n"
    s += "\\node[legN,anchor=south] at (0,-2.58) {$21{,}6$ mm};\n"
    s += "\\node[legG,anchor=north,align=center] at (0,-3.3) {photographie de l'écran\\\\(noir et blanc, zone centrale)};\n"
    return fig(s)


def x2_corrige():
    s = "\\fill[otInk!70] (-0.06,0.53) rectangle (0.06,1.2);\n\\fill[otInk!70] (-0.06,-0.37) rectangle (0.06,0.37);\n"
    s += "\\fill[otInk!70] (-0.06,-1.2) rectangle (0.06,-0.53);\n"
    s += "\\node[legN,anchor=east] at (-0.14,0.45) {$S_1$};\n\\node[legN,anchor=east] at (-0.14,-0.45) {$S_2$};\n"
    s += "\\draw[otInk!70,line width=1.2pt] (4.2,-1.3) -- (4.2,1.3);\n\\node[leg,anchor=south] at (4.2,1.35) {écran};\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.06,0) -- (4.2,0);\n"
    s += "\\draw[otOrange!85!black,line width=0.9pt] (0.06,0.45) -- (4.2,0);\n\\draw[otNavy,line width=0.9pt] (0.06,-0.45) -- (4.2,0);\n"
    s += "\\fill[otGreenDark] (4.2,0) circle (2.3pt);\n\\node[legV,anchor=west] at (4.3,0) {$O$};\n"
    s += "\\node[legO,anchor=south] at (2.1,0.33) {$d_1$};\n\\node[legN,anchor=north] at (2.1,-0.33) {$d_2$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.1,-1.45) {médiatrice : $d_1 = d_2$, $\\delta = 0 = 0 \\times \\lambda$\\\\"
          "frange brillante pour toute longueur d'onde};\n")
    return fig(s)


def x4_corrige():
    s = photo(0, "bleuL", "white")
    s += f"\\draw[coteV] ({f(-4 * I_MM * KX)},0.42) -- ({f(4 * I_MM * KX)},0.42);\n"
    s += "\\node[legV,anchor=south] at (0,0.46) {$8\\,i = 21{,}6$ mm};\n"
    for k in range(-4, 4):
        xa, xb = k * I_MM * KX, (k + 1) * I_MM * KX
        s += f"\\draw[otGreenDark,line width=0.5pt] ({f(xa + 0.04)},-0.32) -- ({f(xb - 0.04)},-0.32);\n"
        s += f"\\node[legV,anchor=north] at ({f((xa + xb) / 2)},-0.34) {{{k + 5}}};\n"
    s += "\\node[legV,anchor=north] at (0,-0.75) {$9$ franges, $8$ interfranges : $i = \\frac{21{,}6}{8} = 2{,}70$ mm};\n"
    return fig(s)


def x5_corrige():
    k = 0.016
    X = lambda lam: (lam - 380) * k  # noqa: E731
    s = f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f(X(705))},0);\n"
    s += f"\\node[legG,anchor=west] at ({f(X(707))},0) {{$\\lambda$ (nm)}};\n"
    for v in range(400, 701, 50):
        s += f"\\draw[otMuted,line width=0.45pt] ({f(X(v))},0) -- ({f(X(v))},-0.1);\n"
        s += f"\\node[legG,anchor=north,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({f(X(v))},-0.12) {{{v}}};\n"
    for lam, col in ((405, "violet!80!black"), (450, "bleuL"), (520, "green!50!black"), (635, "laser")):
        s += f"\\fill[{col}] ({f(X(lam))},0.32) circle (2.6pt);\n"
    s += f"\\draw[otGreenDark,line width=1.2pt] ({f(X(450))},0.55) -- ({f(X(450))},0.95);\n"
    s += f"\\node[legV,anchor=south] at ({f(X(450))},1.0) {{mesure : $450$ nm}};\n"
    s += f"\\node[leg,anchor=north,align=center] at ({f(X(540))},-0.6) {{lasers du document : violet $405$, bleu $450$,\\\\vert $520$, rouge $635$}};\n"
    return fig(s)


def x6_corrige():
    k = 0.65
    X = lambda mm: (mm + 0.5) * k  # noqa: E731
    s = bande(0, X(-0.5), X(8.6), lambda x: deux_fentes(DEMI_MM, I_MM)(x / k - 0.5), "bleuL", h=0.5, n=260)
    for j in range(4):
        s += f"\\node[legG,anchor=south] at ({f(X(j * I_MM))},0.3) {{$k = {j}$}};\n"
    xP = EX["xP"] * 1e3
    s += f"\\draw[otGreenDark,line width=0.8pt,-{{Stealth[length=1.8mm]}}] ({f(X(xP))},-0.75) -- ({f(X(xP))},-0.3);\n"
    s += f"\\node[legV,anchor=north] at ({f(X(xP))},-0.78) {{$P$ : $x = 4{{,}}05$ mm $= 1{{,}}5\\,i$}};\n"
    s += (f"\\node[legV,anchor=north,align=center] at ({f(X(4.05))},-1.2) {{$\\delta = \\frac{{b\\,x}}{{D}} = 675$ nm $= 1{{,}}5\\,\\lambda$ :\\\\"
          "frange sombre};\n")
    return fig(s)


def x7_corrige():
    env = f"(sin(deg(pi*x/{DEMI_MM:.4f}))/(pi*x/{DEMI_MM:.4f}))^2"
    corps = r"\node[legG,anchor=south west] at (rel axis cs:0.02,1.0) {éclairement};" "\n"
    corps += f"\\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,domain=-16:16,samples=600] {{{env}}};\n"
    corps += f"\\addplot[bleuL,line width=1.0pt,domain=-16:16,samples=900] {{{env}*cos(deg(pi*x/{I_MM:.4f}))^2}};\n"
    corps += f"\\draw[coteV] (axis cs:0,1.08) -- (axis cs:{I_MM:.4f},1.08);\n"
    corps += f"\\node[legV,anchor=west] at (axis cs:{I_MM + 0.3:.3f},1.08) {{$i$}};\n"
    corps += r"\node[legG,anchor=south west,align=left] at (axis cs:-15.8,0.55) {enveloppe :\\une fente};" "\n"
    corps += r"\node[legV,anchor=south,align=center] at (axis cs:13.3,0.36) {ordre $5$\\éteint};" "\n"
    corps += f"\\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (axis cs:13.3,0.35) -- (axis cs:{DEMI_MM:.3f},0.04);\n"
    return fig(r"\begin{axis}[otWeb, width=6.4cm, height=3.9cm, " + AXES
               + f"xmin=-16, xmax=16, ymin=0, ymax=1.18, ytick=\\empty, ylabel={{}}, xlabel={{$x$ (mm)}}, "
               + f"xtick={{{-DEMI_MM:.3f},0,{DEMI_MM:.3f}}}, xticklabels={{$-13{{,}}5$,$0$,$13{{,}}5$}}]\n"
               + corps + "\\end{axis}\n"
               + r"\node[legV,anchor=north,align=center] at (2.5,-0.75) {bord de la tache : $\frac{\lambda\,D}{a} = 5\,i = 5\,\frac{\lambda\,D}{b}$\\$a = \frac{b}{5} = 70\ \mu$m};" "\n")


def x8_corrige():
    s = "\\node[leg,anchor=south] at (0,0.27) {deux fentes};\n"
    s += photo(0, "bleuL", "white")
    s += "\\node[leg,anchor=south] at (0,-1.03) {une fente masquée};\n"
    s += bande(-1.3, -16 * KX, 16 * KX, lambda x: sinc2(pi * x / (DEMI_MM * KX)), "bleuL", n=320)
    for sg in (1, -1):
        s += f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({f(sg * DEMI_MM * KX)},-0.24) -- ({f(sg * DEMI_MM * KX)},-1.06);\n"
    s += f"\\draw[coteV] ({f(-DEMI_MM * KX)},-1.72) -- ({f(DEMI_MM * KX)},-1.72);\n"
    s += "\\node[legV,anchor=north] at (0,-1.76) {$L = \\frac{2\\,\\lambda\\,D}{a} = 27{,}0$ mm $= 10\\,i$};\n"
    return fig(s)


# ====================================================================== registre
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_enonce"] = a3_enonce()
for _n, _m in zip("abcd", ("h", "v", "point", "anneaux")):
    FIGURES[f"a3_{_n}"] = ecran_face(_m)
FIGURES["a4_enonce"], FIGURES["a4_corrige"] = a4(False), a4(True)
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5(False), a5(True)
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b3_enonce"], FIGURES["b3_corrige"] = b3(False), b3(True)
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3(False), c3(True)
FIGURES["c4_enonce"], FIGURES["c4_corrige"] = c4(False), c4(True)
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

# le vert est réservé aux corrigés (et le contrôle commun repère le vert par « otGreenDark »)
for _nom in [n for n in FIGURES if n.endswith("_corrige")]:
    FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
for _nom, _code in FIGURES.items():
    if not _nom.endswith("_corrige"):
        assert "legV" not in _code and "otGreen" not in _code and "coteV" not in _code, _nom
