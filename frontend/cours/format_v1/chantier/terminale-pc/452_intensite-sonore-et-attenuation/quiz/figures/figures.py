# -*- coding: utf-8 -*-
r"""Figures du quiz « Intensité sonore et atténuation » (physique-chimie Terminale, notion 452).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, paroi, guide) ;
ajouts : fl (flèche), cote (cote à deux flèches).
Courbes L(r) CALCULÉES (L = L1 − 20 log(r/r1)), barres d'intensité À L'ÉCHELLE, durées d'exposition calculées
(8 h à 85 dB, ÷ 2 tous les 3 dB), éolienne et maison à l'échelle ; valeurs dans POINTS, relues par verif_quiz.py.
Énoncés sans vert.
"""
import importlib.util
from math import log10, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig452_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  fl/.style={line width=1.0pt,-{Stealth[length=2.4mm]}},
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""
FIGURES = {}
POINTS = {}
I0 = 1e-12

AXES_GAUCHE = (r"axis x line=bottom, axis y line=left, "
               r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
               r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")
C_N = r"otNavy,line width=1.3pt"
GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_R = r"red!65!black,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"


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


def niveau(I):
    return 10 * log10(I / I0)


def intensite(L):
    return I0 * 10 ** (L / 10)


def sous_axe(texte, dy=0.75):
    return f"\\node[legV,anchor=north,align=center] at ([yshift=-{dy}cm]current axis.south) {{{texte}}};\n"


# ====================================================================== a1 : distance doublée, intensité ÷ 4
def a1_corrige():
    s = "\\draw[otOrange!85!black,line width=0.5pt] (0,1.2) -- (4.0,2.0);\n\\draw[otOrange!85!black,line width=0.5pt] (0,1.2) -- (4.0,0.4);\n"
    s += "\\fill[otOrange!85!black] (0,1.2) circle (2.2pt);\n\\node[legO,anchor=east] at (-0.12,1.2) {source};\n"
    s += "\\draw[otNavy,line width=1.6pt] (2.0,0.8) -- (2.0,1.6);\n\\draw[otNavy,line width=1.6pt] (4.0,0.4) -- (4.0,2.0);\n"
    s += "\\node[legN,anchor=west] at (2.08,1.2) {$a$};\n\\node[legN,anchor=west] at (4.08,1.2) {$2a$};\n"
    s += "\\draw[cote] (0,0.05) -- (2.0,0.05);\n\\node[legG,anchor=north] at (1.0,0.0) {$3{,}0$ m};\n"
    s += "\\draw[cote] (0,-0.45) -- (4.0,-0.45);\n\\node[legG,anchor=north] at (2.0,-0.5) {$6{,}0$ m};\n"
    s += "\\filldraw[fill=otNavy!12,draw=otNavy,line width=0.7pt] (1.6,-1.9) rectangle (2.4,-1.1);\n"
    s += "\\filldraw[fill=otNavy!12,draw=otNavy,line width=0.7pt] (3.2,-2.7) rectangle (4.8,-1.1);\n"
    s += "\\draw[otNavy,line width=0.5pt] (4.0,-2.7) -- (4.0,-1.1);\n\\draw[otNavy,line width=0.5pt] (3.2,-1.9) -- (4.8,-1.9);\n"
    s += "\\node[legN,anchor=north] at (2.0,-1.95) {$S$};\n\\node[legN,anchor=north] at (4.0,-2.75) {$4S$};\n"
    s += "\\node[legG,anchor=east,align=right] at (1.45,-1.5) {vues\\\\de face};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.4,-3.2) {même puissance sur une surface 4 fois plus grande :\\\\"
          "l’intensité est divisée par 4, et non par 2};\n")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()

# ====================================================================== a2 : double échelle I / L
A2 = [(-10, 20), (-7, 50), (-3, 90), (-1, 110)]
POINTS["a2"] = A2


def a2_corrige():
    k = 0.32
    s = f"\\draw[otInk!70,line width=0.8pt] (0,0) -- (0,{12 * k + 0.25:.3f});\n"
    for e in range(-12, 1):
        y = (e + 12) * k
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.08,{y:.3f}) -- (0.08,{y:.3f});\n"
    s += f"\\node[legG,anchor=south east] at (-0.05,{12 * k + 0.3:.3f}) {{$I$ ($\\mathrm{{W\\cdot m^{{-2}}}}$)}};\n"
    s += f"\\node[legG,anchor=south west] at (0.05,{12 * k + 0.3:.3f}) {{$L$ (dB)}};\n"
    s += "\\node[leg,anchor=east] at (-0.15,0) {$10^{-12}$};\n\\node[leg,anchor=west] at (0.15,0) {$0$ dB};\n"
    for e, L in A2:
        y = (e + 12) * k
        s += f"\\fill[otGreenDark] (0,{y:.3f}) circle (2.2pt);\n"
        s += f"\\node[legV,anchor=east] at (-0.15,{y:.3f}) {{$10^{{{e}}}$}};\n"
        s += f"\\node[legV,anchor=west] at (0.15,{y:.3f}) {{${L}$ dB}};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-0.3) {chaque facteur $10$ sur $I$\\\\ajoute $10$ dB à $L$};\n"
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

# ====================================================================== a4 : l'alarme
POINTS["a4"] = {"I": 5.0e-3, "r": 2.0}
POINTS["a4"]["S"] = 4 * 3.141592653589793 * POINTS["a4"]["r"] ** 2
POINTS["a4"]["P"] = POINTS["a4"]["I"] * POINTS["a4"]["S"]


def a4(corrige=False):
    s = "\\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle (1.7);\n"
    s += "\\fill[otOrange!85!black] (0,0) circle (2.4pt);\n\\node[legO,anchor=north] at (0,-0.12) {alarme};\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,0) -- (1.7,0);\n\\node[legG,anchor=south] at (0.85,0.05) {$r = 2{,}0$ m};\n"
    s += "\\fill[otNavy] (1.7,0) circle (2.2pt);\n"
    s += "\\node[legN,anchor=west,align=left] at (1.85,0) {intensité mesurée :\\\\$5{,}0 \\times 10^{-3}\\ \\mathrm{W\\cdot m^{-2}}$};\n"
    s += "\\node[legG,anchor=south west] at (-1.7,1.75) {sphère de rayon $r$ centrée sur l’alarme};\n"
    if corrige:
        s += ("\\node[legV,anchor=north,align=center] at (1.5,-1.85) {la puissance traverse toute la sphère :\\\\"
              "$S = 4\\pi r^2 \\approx 50{,}3\\ \\mathrm{m^2}$ et $P = I \\times S \\approx 0{,}25$ W};\n")
    return fig(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

# ====================================================================== a5 : la bibliothèque
POINTS["a5"] = {"fond": 35, "un": 30, "cible": 45}
_b = POINTS["a5"]
_b["n"] = 29


def a5_corrige():
    k = 0.15  # cm par 10^-9 W/m²
    fond = intensite(35) / 1e-9
    un = intensite(30) / 1e-9
    n = _b["n"]
    x0 = fond * k
    s = f"\\fill[otRule!80] (0,0) rectangle ({f(x0)},0.5);\n"
    for i in range(n):
        s += f"\\filldraw[fill=otGreen!45,draw=white,line width=0.3pt] ({f(x0 + i * un * k)},0) rectangle ({f(x0 + (i + 1) * un * k)},0.5);\n"
    xt = x0 + n * un * k
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({f(xt)},0.5);\n"
    xc = intensite(45) / 1e-9 * k
    POINTS["a5"]["x_cible"] = xc
    POINTS["a5"]["x_total"] = xt
    s += f"\\draw[{GUIDE_V}] ({f(xc)},0) -- ({f(xc)},0.85);\n"
    s += f"\\node[legV,anchor=south] at ({f(xc)},0.88) {{$45$ dB}};\n"
    s += "\\node[legG,anchor=south west] at (0,0.55) {bruit de fond : $3{,}2$};\n"
    s += "\\node[legV,anchor=north] at (2.5,-0.08) {29 chuchotements : $29 \\times 1{,}0 = 29{,}0$};\n"
    s += ("\\node[legV,anchor=north,align=center] at (2.5,-0.58) {total : $32{,}2$, soit $45{,}1$ dB, au moins $45$ dB\\\\"
          "(avec 28 : $31{,}2$, soit $44{,}9$ dB seulement)};\n")
    s += "\\node[legG,anchor=north] at (2.5,-1.5) {intensités en $10^{-9}\\ \\mathrm{W\\cdot m^{-2}}$, barre à l’échelle};\n"
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ====================================================================== b1 : −6 dB par doublement, pas par mètre
B1 = [(2.5, 92), (5, 86), (10, 80), (20, 74)]
POINTS["b1"] = B1


def b1_corrige():
    corps = f"\\addplot[{C_N},domain=2:21.5,samples=150] {{92-20*log10(x/2.5)}};\n"
    for r, L in B1:
        corps += f"\\fill[otGreenDark] (axis cs:{r},{92 - 20 * log10(r / 2.5):.3f}) circle (2.2pt);\n"
    corps += "\\node[legV,anchor=west] at (axis cs:3.0,92.5) {$92$ dB};\n"
    corps += "\\node[legV,anchor=south west] at (axis cs:5.4,86.4) {$86$ dB};\n"
    corps += "\\node[legV,anchor=south west] at (axis cs:10.4,80.4) {$80$ dB};\n"
    corps += "\\node[legV,anchor=north] at (axis cs:19,73.4) {$74$ dB};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.2cm, xmin=0, xmax=22, ymin=70, ymax=96, grid=none, "
                   "xtick={0,2.5,5,10,20}, xticklabels={0,$2{,}5$,5,10,20}, ytick={70,75,...,95}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}", corps)
               + sous_axe("$-6$ dB à chaque doublement de la distance,\\\\et non à chaque mètre"))


FIGURES["b1_corrige"] = b1_corrige()

# ====================================================================== b3 : le groupe électrogène
POINTS["b3"] = {"L1": 84, "r1": 4.0, "r2": 12.0}
POINTS["b3"]["L2"] = 84 - 20 * log10(12.0 / 4.0)
K3 = 0.42  # cm par mètre


def sonometre(x, texte, style="legN"):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt] ({f(x - 0.17)},0.0) rectangle ({f(x + 0.17)},0.62);\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!80] ({f(x)},0.72) circle (0.07);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({f(x)},0.62) -- ({f(x)},0.65);\n"
    s += f"\\node[{style},anchor=south] at ({f(x)},0.82) {{{texte}}};\n"
    return s


def b3_enonce():
    s = "\\draw[otInk!60,line width=0.8pt] (-0.6,0) -- (5.6,0);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.35,0) rectangle (0.35,0.55);\n"
    s += "\\node[legG,anchor=south,align=center] at (-0.1,0.6) {groupe\\\\électrogène};\n"
    s += sonometre(4.0 * K3, "$84$ dB") + sonometre(12.0 * K3, "$L$ ?")
    s += f"\\draw[cote] (0,-0.3) -- ({f(4.0 * K3)},-0.3);\n\\node[legG,anchor=north] at ({f(2.0 * K3)},-0.35) {{$4{{,}}0$ m}};\n"
    s += f"\\draw[cote] (0,-0.95) -- ({f(12.0 * K3)},-0.95);\n\\node[legG,anchor=north] at ({f(6.0 * K3)},-1.0) {{$12$ m}};\n"
    return fig(s)


def b3_corrige():
    L2 = POINTS["b3"]["L2"]
    corps = f"\\addplot[{C_N},domain=3:13,samples=120] {{84-20*log10(x/4)}};\n"
    corps += "\\fill[otNavy] (axis cs:4,84) circle (2.2pt);\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:12,70) -- (axis cs:12,{L2:.3f}) -- (axis cs:0,{L2:.3f});\n"
    corps += f"\\fill[otGreenDark] (axis cs:12,{L2:.3f}) circle (2.2pt);\n"
    corps += "\\node[legN,anchor=south west] at (axis cs:4.4,84.4) {$84$ dB à $4{,}0$ m};\n"
    corps += f"\\node[legV,anchor=north east] at (axis cs:11.6,{L2 - 0.7:.3f}) {{$74{{,}}5$ dB à $12$ m}};\n"
    return fig(axe(AXES_GAUCHE + "width=6.2cm, height=4.2cm, xmin=0, xmax=13.5, ymin=70, ymax=92, grid=none, "
                   "xtick={0,4,8,12}, ytick={70,75,...,90}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}", corps)
               + sous_axe("distance $\\times 3$ : $A = 20\\log 3 \\approx 9{,}5$ dB"))


FIGURES["b3_enonce"] = b3_enonce()
FIGURES["b3_corrige"] = b3_corrige()

# ====================================================================== b4 : le studio
POINTS["b4"] = {"L1": 98, "r_vitre": 2.0, "r": 4.0, "A_vitre": 35}
POINTS["b4"]["L"] = 98 - 20 * log10(4.0) - 35
K4 = 1.3


def b4_enonce():
    s = f"\\draw[otMuted,line width=0.5pt] (0,-0.25) -- ({f(4.25 * K4)},-0.25);\n"
    for m in range(5):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(m * K4)},-0.32) -- ({f(m * K4)},-0.18);\n"
        s += f"\\node[legG,anchor=north] at ({f(m * K4)},-0.34) {{{m} m}};\n"
    s += "\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.7pt] (0,0.42) ellipse (0.32 and 0.26);\n"
    s += "\\node[legO,anchor=south] at (0,0.72) {batterie};\n"
    s += f"\\fill[otNavy] ({f(K4)},0.42) circle (2.2pt);\n\\node[legN,anchor=south] at ({f(K4)},0.52) {{$98$ dB}};\n"
    s += f"\\draw[otNavy!45,line width=2.4pt] ({f(2 * K4)},0.0) -- ({f(2 * K4)},1.25);\n"
    s += f"\\node[legN,anchor=south,align=center] at ({f(2 * K4)},1.3) {{vitre\\\\(atténue de $35$ dB)}};\n"
    s += f"\\fill[otNavy] ({f(4 * K4)},0.42) circle (2.2pt);\n"
    s += f"\\node[legN,anchor=south,align=center] at ({f(4 * K4)},0.52) {{ingénieur\\\\du son : $L$ ?}};\n"
    s += f"\\node[legG,anchor=north] at ({f(2 * K4)},-0.75) {{distance à la batterie}};\n"
    return fig(s)


def b4_corrige():
    corps = f"\\addplot[{C_N},domain=1:2,samples=60] {{98-20*log10(x)}};\n"
    corps += f"\\draw[{C_N}] (axis cs:2,{98 - 20 * log10(2):.3f}) -- (axis cs:2,{63 - 20 * log10(2):.3f});\n"
    corps += f"\\addplot[{C_N},domain=2:4,samples=60] {{63-20*log10(x)}};\n"
    corps += "\\fill[otNavy] (axis cs:1,98) circle (2.2pt);\n"
    corps += f"\\fill[otGreenDark] (axis cs:4,{POINTS['b4']['L']:.3f}) circle (2.2pt);\n"
    corps += "\\node[legN,anchor=west] at (axis cs:1.12,99.5) {$98$ dB};\n"
    corps += "\\node[legV,anchor=west,align=left] at (axis cs:2.1,76) {vitre :\\\\$-35$ dB};\n"
    corps += f"\\node[legV,anchor=south] at (axis cs:3.85,{POINTS['b4']['L'] + 2.5:.3f}) {{$\\approx 51$ dB}};\n"
    return fig(axe(AXES_GAUCHE + "width=6.0cm, height=4.4cm, xmin=0, xmax=4.4, ymin=40, ymax=105, grid=none, "
                   "xtick={0,1,...,4}, ytick={40,50,...,100}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}", corps)
               + sous_axe("$98 - 20\\log 4 - 35 \\approx 98 - 12 - 35 = 51$ dB"))


FIGURES["b4_enonce"] = b4_enonce()
FIGURES["b4_corrige"] = b4_corrige()

# ====================================================================== b5 : le feu d'artifice (échelle logarithmique)
POINTS["b5"] = {"L1": 125, "r1": 15, "L": 100}
POINTS["b5"]["r"] = 15 * 10 ** ((125 - 100) / 20)


def b5_corrige():
    r = POINTS["b5"]["r"]
    corps = f"\\addplot[{C_N},domain=11:400,samples=60] {{125-20*log10(x/15)}};\n"
    for k in range(5):
        corps += f"\\fill[otNavy] (axis cs:{15 * 2 ** k},{125 - 20 * log10(2 ** k):.3f}) circle (1.8pt);\n"
    corps += f"\\draw[{GUIDE_G}] (axis cs:10,100) -- (axis cs:420,100);\n"
    corps += "\\node[legG,anchor=north west] at (axis cs:11,99.2) {limite : $100$ dB};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:{r:.3f},90) -- (axis cs:{r:.3f},100);\n"
    corps += f"\\fill[otGreenDark] (axis cs:{r:.3f},100) circle (2.2pt);\n"
    corps += "\\node[legV,anchor=south east] at (axis cs:250,91.5) {$r \\approx 267$ m};\n"
    return fig(axe(AXES_GAUCHE + "xmode=log, log basis x=10, width=6.2cm, height=4.4cm, xmin=10, xmax=420, ymin=90, ymax=130, "
                   "grid=none, xtick={15,30,60,120}, xticklabels={15,30,60,120}, minor xtick={}, ytick={90,100,...,130}, "
                   "xlabel={$r$ (m)}, ylabel={$L$ (dB)}", corps)
               + sous_axe("en échelle logarithmique, $L(r)$ est une droite :\\\\$-6$ dB à chaque doublement ($15$, $30$, $60$, $120$ m…)"))


FIGURES["b5_corrige"] = b5_corrige()


# ====================================================================== c1, c3 : durées d'exposition
def duree_h(L):
    return 8 / 2 ** ((L - 85) / 3)


def doses(niveaux, verts, facteurs=False, legende=""):
    k, w, pas = 0.33, 0.6, 1.05
    s = f"\\draw[otInk!60,line width=0.6pt] (-0.2,0) -- ({f(pas * (len(niveaux) - 1) + w + 0.2)},0);\n"
    for i, L in enumerate(niveaux):
        d = duree_h(L)
        x = pas * i
        coul = "otGreen!55" if L in verts else "otNavy!22"
        s += f"\\filldraw[fill={coul},draw=otInk!60,line width=0.5pt] ({f(x)},0) rectangle ({f(x + w)},{f(d * k)});\n"
        txt = f"${d:g}$ h".replace(".", "{,}") if d >= 1 else f"${d * 60:.0f}$ min"
        st = "legV" if L in verts else "legN"
        s += f"\\node[{st},anchor=south] at ({f(x + w / 2)},{f(d * k + 0.04)}) {{{txt}}};\n"
        s += f"\\node[leg,anchor=north] at ({f(x + w / 2)},-0.05) {{${L}$ dB}};\n"
        if facteurs:
            s += f"\\node[legG,anchor=north] at ({f(x + w / 2)},-0.45) {{$I \\times {2 ** i}$}};\n"
    s += f"\\node[legG,anchor=south] at ({f((pas * (len(niveaux) - 1) + w) / 2)},{f(8 * k + 0.45)}) {{durée maximale par jour}};\n"
    y = -0.95 if facteurs else -0.55
    s += f"\\node[legV,anchor=north,align=center] at ({f((pas * (len(niveaux) - 1) + w) / 2)},{y}) {{{legende}}};\n"
    return fig(s)


FIGURES["c1_corrige"] = doses([85, 88, 91], [85, 91], facteurs=True,
                              legende="intensité $\\times 4$ et durée $\\div 4$ :\\\\même énergie reçue")
FIGURES["c3_corrige"] = doses([85, 88, 91, 94, 97], [97],
                              legende="$12$ dB de plus : quatre divisions par $2$,\\\\$8$ h $\\div 16 = 30$ min")
POINTS["c3"] = {"L": 97, "duree_min": duree_h(97) * 60}


# ====================================================================== barres d'intensité (c4, c5, épreuve)
def barres(lignes, k, unite, legende=""):
    """lignes : liste de (titre, [(valeur, style, étiquette, style_étiquette[, position])]) de haut en bas.

    position : « c » (sous le milieu, par défaut), « ne » (fin alignée sur le bord droit du morceau),
    « nw » (début aligné sur le bord gauche du morceau) ; évite les étiquettes qui se touchent.
    """
    s = ""
    y = 0.0
    hauteurs = []
    for titre, morceaux in lignes:
        hauteurs.append((titre, morceaux, y))
        y -= 1.35
    for titre, morceaux, y in hauteurs:
        x = 0.0
        s += f"\\node[legG,anchor=south west] at (0,{f(y + 0.5)}) {{{titre}}};\n"
        for v, style, etiq, st, *pos in morceaux:
            pos = pos[0] if pos else "c"
            s += f"\\fill[{style}] ({f(x)},{f(y)}) rectangle ({f(x + v * k)},{f(y + 0.45)});\n"
            s += f"\\draw[otInk!60,line width=0.5pt] ({f(x)},{f(y)}) rectangle ({f(x + v * k)},{f(y + 0.45)});\n"
            if etiq:
                ancre, xe = {"c": ("north", x + v * k / 2), "ne": ("north east", x + v * k - 0.08),
                             "nw": ("north west", x + 0.08)}[pos]
                s += f"\\node[{st},anchor={ancre}] at ({f(xe)},{f(y - 0.04)}) {{{etiq}}};\n"
            x += v * k
    yb = hauteurs[-1][2] - 0.5
    s += f"\\node[legG,anchor=north] at (2.3,{f(yb)}) {{{unite}}};\n"
    if legende:
        s += f"\\node[legV,anchor=north,align=center] at (2.3,{f(yb - 0.45)}) {{{legende}}};\n"
    return fig(s)


# c4 : le ventilateur et le bruit de fond (en 10^-8 W/m²)
POINTS["c4"] = {"total": 52, "fond": 49}
_v = POINTS["c4"]
_v["I_vent"] = intensite(52) - intensite(49)
_v["L_vent"] = niveau(_v["I_vent"])
FIGURES["c4_corrige"] = barres(
    [("mesuré, ventilateur en marche : $52$ dB", [(intensite(52) / 1e-8, "otNavy!25", "$15{,}8$", "legN")]),
     ("$=$ bruit de fond ($49$ dB) $+$ ventilateur", [(intensite(49) / 1e-8, "otRule!80", "fond : $7{,}9$", "legG"),
                                       (_v["I_vent"] / 1e-8, "otGreen!45", "ventilateur : $7{,}9$", "legV")])],
    0.28, "intensités en $10^{-8}\\ \\mathrm{W\\cdot m^{-2}}$, barres à l’échelle",
    "ventilateur seul : $10\\log(7{,}9 \\times 10^{4}) \\approx 49$ dB")


# c5 : tester une cloison malgré le bruit de fond (en 10^-6 W/m²)
POINTS["c5"] = {"L1": 92.0, "L2": 66.5, "fond": 60.0}
_t = POINTS["c5"]
_t["I_hp"] = intensite(66.5) - intensite(60.0)
_t["L_hp"] = niveau(_t["I_hp"])
_t["A"] = 92.0 - _t["L_hp"]


def c5_enonce():
    s = "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (0,0.3) rectangle (0.25,0.8);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (0.25,0.3) -- (0.55,0.05) -- (0.55,1.05) -- (0.25,0.8) -- cycle;\n"
    s += "\\node[legG,anchor=north] at (0.3,-0.05) {haut-parleur};\n"
    s += "\\fill[otRule!90] (2.3,-0.1) rectangle (2.55,1.4);\n\\draw[paroi] (2.3,-0.1) rectangle (2.55,1.4);\n"
    s += "\\node[legN,anchor=south] at (2.42,1.45) {cloison testée};\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt] (4.2,0.2) rectangle (4.55,0.85);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80] (4.2,0.55) circle (0.07);\n"
    s += "\\node[legG,anchor=north] at (4.38,-0.05) {sonomètre};\n"
    s += "\\draw[cote] (0.55,-0.75) -- (4.2,-0.75);\n\\node[legG,anchor=north] at (2.4,-0.8) {distance fixe};\n"
    return fig(s)


FIGURES["c5_enonce"] = c5_enonce()
FIGURES["c5_corrige"] = barres(
    [("avec la cloison : $66{,}5$ dB mesurés", [(intensite(60.0) / 1e-6, "otRule!80", "fond : $1{,}00$", "legG", "ne"),
                                               (_t["I_hp"] / 1e-6, "otGreen!45", "haut-parleur : $3{,}47$", "legV", "nw")])],
    0.95, "intensités en $10^{-6}\\ \\mathrm{W\\cdot m^{-2}}$, barre à l’échelle",
    "haut-parleur seul : $65{,}4$ dB,\\\\d’où $A = 92{,}0 - 65{,}4 = 26{,}6$ dB")

# ====================================================================== épreuve : l'éolienne et la maison
POINTS["ex"] = {"P": 0.050, "h": 120.0, "d": 500.0, "fond": 36.0, "emergence_max": 3.0}
_x = POINTS["ex"]
_x["r"] = sqrt(_x["h"] ** 2 + _x["d"] ** 2)
_x["I"] = _x["P"] / (4 * 3.141592653589793 * _x["r"] ** 2)
_x["L"] = niveau(_x["I"])
_x["I_fond"] = intensite(_x["fond"])
_x["L_tot"] = niveau(_x["I"] + _x["I_fond"])
_x["emergence"] = _x["L_tot"] - _x["fond"]
_x["r36"] = _x["r"] * 10 ** ((_x["L"] - 36) / 20)
_x["I_max"] = intensite(_x["fond"] + 3) - _x["I_fond"]
_x["P_max"] = _x["P"] * _x["I_max"] / _x["I"]
KX = 0.009  # cm par mètre


def eolienne(corrige=False):
    h, d = _x["h"] * KX, _x["d"] * KX
    s = f"\\draw[otInk!60,line width=0.8pt] (-0.6,0) -- ({f(d + 0.35)},0);\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.5pt] (-0.04,0) -- (0.04,0) -- (0.02,{f(h)}) -- (-0.02,{f(h)}) -- cycle;\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.05,{f(h - 0.04)}) rectangle (0.12,{f(h + 0.04)});\n"
    for a in (30, 150, 270):
        s += f"\\draw[otInk!75,line width=1.1pt] (-0.06,{f(h)}) -- ++({a}:0.45);\n"
    s += f"\\fill[otInk!80] (-0.06,{f(h)}) circle (1.4pt);\n"
    s += f"\\node[legG,anchor=south] at (0,{f(h + 0.32)}) {{nacelle (source)}};\n"
    s += f"\\draw[{'otGreenDark' if corrige else 'otNavy'},line width=0.8pt,dash pattern=on 3pt off 2pt] (0,{f(h)}) -- ({f(d)},0.0);\n"
    s += f"\\filldraw[fill=otOrange!20,draw=otInk!75,line width=0.6pt] ({f(d - 0.16)},0) rectangle ({f(d + 0.16)},0.2);\n"
    s += f"\\filldraw[fill=otOrange!50,draw=otInk!75,line width=0.6pt] ({f(d - 0.21)},0.2) -- ({f(d)},0.36) -- ({f(d + 0.21)},0.2) -- cycle;\n"
    s += f"\\node[legG,anchor=south] at ({f(d)},0.38) {{maison}};\n"
    s += f"\\draw[cote] (-0.3,0) -- (-0.3,{f(h)});\n\\node[legG,anchor=east,align=right] at (-0.35,0.5) {{$h =$\\\\$120$ m}};\n"
    s += f"\\draw[cote] (0,-0.3) -- ({f(d)},-0.3);\n\\node[legG,anchor=north] at ({f(d / 2)},-0.35) {{$d = 500$ m}};\n"
    if corrige:
        s += f"\\node[legV,anchor=south west] at ({f(d / 2 + 0.1)},{f(h / 2 + 0.12)}) {{$r \\approx 514$ m}};\n"
        s += ("\\node[legV,anchor=north] at " + P(d / 2, -0.85) +
              " {$r = \\sqrt{120^2 + 500^2} \\approx 514$ m (Pythagore)};\n")
    else:
        s += f"\\node[legN,anchor=south west] at ({f(d / 2 + 0.1)},{f(h / 2 + 0.12)}) {{$r$}};\n"
        s += "\\node[legG,anchor=north] at " + P(d / 2, -0.85) + " {distances à l’échelle (maison agrandie)};\n"
    return fig(s)


FIGURES["ex_enonce"] = eolienne(False)
FIGURES["x2_corrige"] = eolienne(True)

FIGURES["x5_corrige"] = barres(
    [("éolienne en marche, la nuit", [(_x["I_fond"] / 1e-9, "otRule!80", "fond : $4{,}0$", "legG"),
                                      (_x["I"] / 1e-9, "otGreen!45", "éolienne : $15{,}0$", "legV")])],
    0.24, "intensités en $10^{-9}\\ \\mathrm{W\\cdot m^{-2}}$, barre à l’échelle",
    "on additionne les intensités :\\\\$10\\log(1{,}90 \\times 10^{4}) \\approx 42{,}8$ dB")


def x6_corrige():
    k = 0.25
    y = lambda L: (L - 30) * k  # noqa: E731
    s = f"\\draw[otInk!70,line width=0.8pt] (0,0) -- (0,{f(y(45))});\n"
    for L in range(30, 46, 5):
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.08,{f(y(L))}) -- (0.08,{f(y(L))});\n"
        s += f"\\node[legG,anchor=east] at (-0.12,{f(y(L))}) {{${L}$}};\n"
    s += f"\\node[legG,anchor=south] at (0,{f(y(45) + 0.1)}) {{$L$ (dB)}};\n"
    s += f"\\fill[otNavy] (0,{f(y(36))}) circle (2.2pt);\n\\node[legN,anchor=west] at (0.2,{f(y(36))}) {{bruit de fond : $36{{,}}0$ dB}};\n"
    s += f"\\draw[{GUIDE_R}] (0,{f(y(39))}) -- (1.0,{f(y(39))});\n\\node[legR,anchor=west] at (1.05,{f(y(39))}) {{limite la nuit : $39{{,}}0$ dB}};\n"
    s += f"\\fill[otGreenDark] (0,{f(y(_x['L_tot']))}) circle (2.2pt);\n"
    s += f"\\node[legV,anchor=west] at (0.2,{f(y(_x['L_tot']))}) {{éolienne en marche : $42{{,}}8$ dB}};\n"
    s += (f"\\draw[otGreenDark,line width=0.8pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] "
          f"(-0.75,{f(y(_x['L_tot']))}) -- (-0.75,{f(y(36))});\n")
    s += f"\\node[legV,anchor=east,align=right] at (-0.9,{f((y(36) + y(_x['L_tot'])) / 2)}) {{émergence\\\\$6{{,}}8$ dB}};\n"
    s += "\\node[legV,anchor=north] at (1.3,-0.3) {$6{,}8$ dB $> 3$ dB : non conforme la nuit};\n"
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    L, r = _x["L"], _x["r"]
    r36 = _x["r36"]
    corps = f"\\addplot[{C_N},domain=110:1850,samples=60] {{{L:.4f}-20*log10(x/{r:.3f})}};\n"
    corps += f"\\fill[otNavy] (axis cs:{r:.3f},{L:.3f}) circle (2.2pt);\n"
    corps += f"\\node[legN,anchor=south west] at (axis cs:{r * 1.1:.3f},{L + 0.6:.3f}) {{$41{{,}}8$ dB à $514$ m}};\n"
    corps += f"\\draw[{GUIDE_G}] (axis cs:100,36) -- (axis cs:2600,36);\n"
    corps += "\\node[legG,anchor=north west] at (axis cs:110,35.4) {bruit de fond : $36$ dB};\n"
    corps += f"\\draw[{GUIDE_V}] (axis cs:{r36:.3f},30) -- (axis cs:{r36:.3f},36);\n"
    corps += f"\\fill[otGreenDark] (axis cs:{r36:.3f},36) circle (2.2pt);\n"
    corps += f"\\node[legV,anchor=south west] at (axis cs:{r36 * 1.08:.3f},36.5) {{$\\approx 1\\,000$ m}};\n"
    return fig(axe(AXES_GAUCHE + "xmode=log, log basis x=10, width=6.2cm, height=4.4cm, xmin=100, xmax=2600, ymin=30, ymax=56, "
                   "grid=none, xtick={125,250,500,1000,2000}, xticklabels={125,250,500,1000,2000}, minor xtick={}, "
                   "ytick={30,35,...,55}, xlabel={$r$ (m)}, ylabel={$L$ (dB)}", corps)
               + sous_axe("$5{,}8$ dB de moins : $r = 514 \\times 10^{5{,}8/20} \\approx 1\\,000$ m"))


FIGURES["x7_corrige"] = x7_corrige()

FIGURES["x8_corrige"] = barres(
    [("éolienne à pleine puissance", [(_x["I_fond"] / 1e-9, "otRule!80", "fond : $4{,}0$", "legG"),
                                      (_x["I"] / 1e-9, "otNavy!25", "éolienne : $15{,}0$", "legN")]),
     ("éolienne bridée", [(_x["I_fond"] / 1e-9, "otRule!80", "fond : $4{,}0$", "legG", "ne"),
                          (_x["I_max"] / 1e-9, "otGreen!45", "éolienne : $4{,}0$", "legV", "nw")])],
    0.24, "intensités en $10^{-9}\\ \\mathrm{W\\cdot m^{-2}}$, barres à l’échelle",
    "limite $39$ dB : $7{,}9$ au total, donc $4{,}0$ pour l’éolienne,\\\\soit $3{,}8$ fois moins : $P_{\\max} \\approx 0{,}013$ W")

for _nom in list(FIGURES):
    if _nom.endswith("_corrige"):
        FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
