# -*- coding: utf-8 -*-
"""Figures de la notion « Lunette astronomique » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Tracés de rayons CALCULÉS (lentilles minces) ; lumière en orange, image intermédiaire en bleu marine.
"""
from math import atan, degrees, radians, tan

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  axe/.style={otMuted,line width=0.5pt,dash pattern=on 4pt off 1.5pt on 1pt off 1.5pt},
  lentille/.style={otInk!80,line width=1.1pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}},
  rayon/.style={otOrange!85!black,line width=0.8pt},
  cote/.style={otMuted,line width=0.5pt,<->},
}
"""

FIGURES = {}


def p(x, y):
    return f"({x:.3f},{y:.3f})"


def lunette(f1=4.0, f2=1.2, alpha_deg=8.0, hauteurs=(0.55, 0.0, -0.55), h1=0.95, h2=1.05,
            noms=True, angles=None, xmin=-1.6, xmax=None):
    """Lunette afocale : rayons parallèles inclinés de alpha, image intermédiaire en x = f1."""
    ta = tan(radians(alpha_deg))
    xb, yb = f1, -f1 * ta
    x2 = f1 + f2
    xmax = xmax if xmax is not None else x2 + 1.6
    tap = -yb / f2  # pente de sortie (montante)
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] {p(xmin, 0)} -- {p(xmax, 0)};\n"
    s += f"\\draw[lentille] {p(0, -h1)} -- {p(0, h1)};\n\\draw[lentille] {p(x2, -h2)} -- {p(x2, h2)};\n"
    for yi in hauteurs:
        x0 = xmin
        y0 = yi + (0 - x0) * ta
        s += f"\\draw[rayon] {p(x0, y0)} -- {p(0, yi)} -- {p(xb, yb)};\n"
        sl = (yb - yi) / f1
        y2 = yb + f2 * sl
        s += f"\\draw[rayon] {p(xb, yb)} -- {p(x2, y2)} -- {p(xmax - 0.1, y2 + (xmax - 0.1 - x2) * tap)};\n"
    # image intermédiaire
    s += f"\\draw[otNavy,line width=1.2pt,-{{Stealth[length=2mm]}}] {p(xb, 0)} -- {p(xb, yb)};\n"
    s += f"\\fill[otNavy] {p(xb, 0)} circle (1.6pt);\n"
    s += f"\\node[legN,anchor=south] at {p(xb, 0.08)} {{$F'_1 = F_2$}};\n"
    s += f"\\node[legN,anchor=north east] at {p(xb - 0.05, yb - 0.02)} {{$B_1$}};\n"
    if noms:
        s += f"\\node[leg,anchor=south] at {p(0, h1 + 0.05)} {{objectif $L_1$}};\n"
        s += f"\\node[leg,anchor=south] at {p(x2, h2 + 0.05)} {{oculaire $L_2$}};\n"
    # angles
    a_txt, ap_txt = angles if angles else (r"$\alpha$", r"$\alpha'$")
    r1 = 0.95
    s += (f"\\draw[otGreenDark,line width=0.7pt] {p(-r1, 0)} arc[start angle=180,end angle={180 - alpha_deg:.2f},radius={r1}];\n")
    s += f"\\node[legV,anchor=north east] at {p(-r1 + 0.1, -0.06)} {{{a_txt}}};\n"
    ap = degrees(atan(tap))
    r2 = 0.5
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 2.5pt off 1.5pt] {p(xb, yb)} -- {p(x2 + 0.6, 0.6 * tap)};\n"
    s += f"\\draw[otGreenDark,line width=0.7pt] {p(x2 + r2, 0)} arc[start angle=0,end angle={ap:.2f},radius={r2}];\n"
    s += f"\\node[legV,anchor=south west] at {p(x2 + 0.55, 0.6 * tap + 0.04)} {{{ap_txt}}};\n"
    # cotes des focales
    yc = -h1 - 0.35
    s += f"\\draw[cote] {p(0, yc)} -- {p(xb, yc)};\n\\node[legG,anchor=north] at {p(xb / 2, yc - 0.05)} {{$f'_1$}};\n"
    s += f"\\draw[cote] {p(xb, yc)} -- {p(x2, yc)};\n\\node[legG,anchor=north] at {p((xb + x2) / 2, yc - 0.05)} {{$f'_2$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_lunette"] = lunette()
FIGURES["ex9_cor"] = lunette(f1=3.0, f2=1.0, alpha_deg=10.0, hauteurs=(0.6, 0.3, 0.0), h1=0.85, h2=1.0,
                             angles=(r"$10^\circ$", r"$27{,}9^\circ$"), xmin=-1.8)


# ====================================================================== exercice 2 : une lentille et deux étoiles
def lentille_etoiles():
    f = 3.6
    ta = tan(radians(9.0))
    yb = -f * ta
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] {p(-2.0, 0)} -- {p(4.6, 0)};\n\\draw[lentille] {p(0, -1.0)} -- {p(0, 1.0)};\n"
    for yi in (0.6, -0.6):
        s += f"\\draw[otNavy,line width=0.8pt] {p(-2.0, yi)} -- {p(0, yi)} -- {p(f, 0)};\n"
    for yi in (0.55, 0.0, -0.55):
        y0 = yi + 2.0 * ta
        s += f"\\draw[rayon] {p(-2.0, y0)} -- {p(0, yi)} -- {p(f, yb)};\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] {p(f, 0.9)} -- {p(f, -1.0)};\n"
    s += f"\\fill[otNavy] {p(f, 0)} circle (1.7pt);\n\\fill[otOrange!85!black] {p(f, yb)} circle (1.7pt);\n"
    s += f"\\node[legN,anchor=south west] at {p(f + 0.05, 0.05)} {{$A_1 = F'$}};\n"
    s += f"\\node[legO,anchor=north west] at {p(f + 0.05, yb - 0.02)} {{$B_1$}};\n"
    s += f"\\node[legG,anchor=south] at {p(f, 0.95)} {{plan focal image}};\n"
    s += f"\\node[legN,anchor=east] at {p(-2.05, -0.6)} {{étoile $A$}};\n"
    s += f"\\node[legO,anchor=east] at {p(-2.05, 0.55 + 2.0 * ta)} {{étoile $B$}};\n"
    s += f"\\node[leg,anchor=north] at {p(0, -1.05)} {{$O$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor"] = lentille_etoiles()


# ====================================================================== exercice 10 : cercle oculaire
def cercle_oculaire():
    f1, f2, h = 3.6, 0.9, 0.9
    x2 = f1 + f2
    xc = x2 + f2 * x2 / f1
    yc = -h * (xc - x2) / x2
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] {p(-0.6, 0)} -- {p(xc, 0)};\n"
    s += f"\\draw[lentille] {p(0, -h)} -- {p(0, h)};\n\\draw[lentille] {p(x2, -0.7)} -- {p(x2, 0.7)};\n"
    s += f"\\fill[otOrange!85!black] {p(0, h)} circle (1.7pt);\n\\fill[otOrange!85!black] {p(0, -h)} circle (1.7pt);\n"
    for sgn in (1, -1):
        y = sgn * h
        # rayon passant par O2 (non dévié)
        s += f"\\draw[rayon] {p(0, y)} -- {p(xc, -y * (xc - x2) / x2)};\n"
    s += f"\\draw[otGreenDark,line width=1.4pt] {p(xc, yc)} -- {p(xc, -yc)};\n"
    s += f"\\node[legV,anchor=west,align=left] at {p(xc + 0.15, 0)} {{cercle\\\\oculaire :\\\\l’œil ici}};\n"
    s += f"\\node[leg,anchor=south] at {p(0, h + 0.05)} {{objectif}};\n"
    s += f"\\node[leg,anchor=south] at {p(x2, 0.75)} {{oculaire}};\n"
    s += f"\\draw[cote] {p(x2, 1.15)} -- {p(xc, 1.15)};\n"
    s += f"\\node[legG,anchor=south] at {p((x2 + xc) / 2 + 0.15, 1.2)} {{$\\approx f'_2$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_cor"] = cercle_oculaire()


# ====================================================================== exercice 12 : jumelles
FIGURES["ex12_jumelles"] = r"""\begin{tikzpicture}
\draw[lentille] (0,-0.75) -- (0,0.75);
\node[leg,anchor=south] at (0,0.8) {objectif};
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.7pt] (1.6,0.7) -- (2.4,-0.1) -- (1.6,-0.9) -- cycle;
\filldraw[fill=otNavy!10,draw=otNavy,line width=0.7pt] (2.8,-0.9) -- (2.0,-1.7) -- (2.8,-2.5) -- cycle;
\draw[rayon] (-1.0,0.4) -- (0,0.4) -- (2.0,0.3);
\draw[rayon] (2.0,0.3) -- (2.0,-1.3);
\draw[rayon] (2.0,-1.3) -- (2.4,-1.7) -- (4.2,-1.7);
\draw[lentille] (4.2,-2.3) -- (4.2,-1.1);
\node[leg,anchor=north] at (4.2,-2.35) {oculaire};
\node[legN,anchor=west] at (2.9,-0.1) {prismes :};
\node[legN,anchor=west] at (2.9,-0.5) {trajet replié,};
\node[legN,anchor=west] at (3.3,-0.9) {image redressée};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : les trois rayons particuliers (objet à 2f, image renversée de même taille)
def trois_rayons():
    f, xa, h = 1.5, -3.0, 0.8
    xi = 1 / (1 / f + 1 / xa)          # 3,0
    yi = h * xi / xa                    # -0,8
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] {p(-3.5, 0)} -- {p(3.6, 0)};\n"
    s += f"\\draw[lentille] {p(0, -1.1)} -- {p(0, 1.1)};\n"
    # rayon 1 : parallèle à l'axe puis par F'
    s += f"\\draw[rayon] {p(xa, h)} -- {p(0, h)} -- {p(xi, yi)};\n"
    # rayon 2 : par O, non dévié
    s += f"\\draw[rayon] {p(xa, h)} -- {p(xi, yi)};\n"
    # rayon 3 : par F puis parallèle à l'axe
    s += f"\\draw[rayon] {p(xa, h)} -- {p(0, yi)} -- {p(xi, yi)};\n"
    s += f"\\draw[otNavy,line width=1.3pt,-{{Stealth[length=2mm]}}] {p(xa, 0)} -- {p(xa, h)};\n"
    s += f"\\draw[otNavy,line width=1.3pt,-{{Stealth[length=2mm]}}] {p(xi, 0)} -- {p(xi, yi)};\n"
    for x in (-f, f):
        s += f"\\fill[otInk] {p(x, 0)} circle (1.5pt);\n"
    s += f"\\node[leg,anchor=north east] at {p(-f - 0.05, -0.05)} {{$F$}};\n"
    s += f"\\node[leg,anchor=south west] at {p(f + 0.05, 0.05)} {{$F'$}};\n"
    s += f"\\node[leg,anchor=north east] at {p(-0.1, -0.04)} {{$O$}};\n"
    s += f"\\node[legN,anchor=north] at {p(xa, -0.05)} {{$A$}};\n"
    s += f"\\node[legN,anchor=east] at {p(xa - 0.05, h)} {{$B$}};\n"
    s += f"\\node[legN,anchor=south] at {p(xi, 0.05)} {{$A'$}};\n"
    s += f"\\node[legN,anchor=west] at {p(xi + 0.08, yi)} {{$B'$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_rayons"] = trois_rayons()


# ====================================================================== reprise du 2026-11-19

# ---------------------------------------------------------------------- cours : les deux triangles du grossissement
FIGURES["c_triangles"] = r"""\begin{tikzpicture}
\fill[otNavy!9] (0,0) -- (4.2,0) -- (4.2,-1.2) -- cycle;
\fill[otGreen!16] (4.2,0) -- (5.6,0) -- (4.2,-1.2) -- cycle;
\draw[otMuted,line width=0.5pt,dash pattern=on 6pt off 2pt on 1pt off 2pt] (-1.1,0) -- (6.8,0);
\draw[otInk,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (0,-1.45) -- (0,1.45);
\draw[otInk,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (5.6,-1.45) -- (5.6,1.45);
\node[leg,anchor=south] at (0,1.5) {objectif $L_1$};
\node[leg,anchor=south] at (5.6,1.5) {oculaire $L_2$};
\draw[otOrange!85!black,line width=1.0pt] (-1.0,0.286) -- (4.2,-1.2);
\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] (4.2,-1.2) -- (5.6,0);
\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2mm]}] (5.6,0) -- (6.6,0.857);
\draw[otNavy,line width=1.3pt,-{Stealth[length=2mm]}] (4.2,0) -- (4.2,-1.2);
\draw[otNavy,line width=0.6pt] (1.2,0) arc[start angle=0,end angle=-15.95,radius=1.2];
\node[legN] at (1.485,-0.209) {$\alpha$};
\draw[otGreenDark,line width=0.6pt] (6.2,0) arc[start angle=0,end angle=40.6,radius=0.6];
\node[legV] at (6.397,0.295) {$\alpha'$};
\node[legN,anchor=east] at (4.1,-0.6) {$A_1B_1$};
\node[leg,anchor=south] at (4.2,0.06) {$A_1 = F'_1 = F_2$};
\node[leg,anchor=north] at (4.2,-1.27) {$B_1$};
\node[leg,anchor=north east] at (-0.1,-0.08) {$O_1$};
\node[leg,anchor=north west] at (5.7,-0.08) {$O_2$};
\draw[cote] (0,-1.85) -- (4.2,-1.85);
\node[legG,anchor=north] at (2.1,-1.9) {$f'_1$};
\draw[cote] (4.2,-1.85) -- (5.6,-1.85);
\node[legG,anchor=north] at (4.9,-1.9) {$f'_2$};
\node[legG,anchor=north] at (2.8,-2.35) {angles exagérés pour la lisibilité};
\end{tikzpicture}"""


# ---------------------------------------------------------------------- exercice 5 : la Lune dans le champ de l'oculaire (corrigé)
def _champ():
    R = 1.2
    s = "\\begin{tikzpicture}\n"
    for cx, rl, mx, my in ((0.0, R * 0.315 / 0.87, 0.0, 0.0), (4.6, R * 1.575 / 0.87, 1.4, -0.6)):
        s += f"\\fill[otInk!88] ({cx},0) circle ({R});\n"
        s += f"\\begin{{scope}}\\clip ({cx},0) circle ({R});\n"
        s += f"\\fill[otOrange!28] ({cx + mx:.3f},{my:.3f}) circle ({rl:.3f});\n"
        k = rl / 2.17
        for dx, dy, r in ((-0.35, 0.3, 0.12), (0.25, -0.2, 0.09), (-0.1, -0.5, 0.07), (0.45, 0.45, 0.06)):
            s += f"\\draw[otOrange!60!black,line width=0.4pt] ({cx + mx + dx * k * 2.2:.3f},{my + dy * k * 2.2:.3f}) circle ({r * k * 2.2:.3f});\n"
        s += "\\end{scope}\n"
        s += f"\\draw[otMuted,line width=0.8pt] ({cx},0) circle ({R});\n"
    s += "\\node[leg,anchor=north,align=center] at (0,-1.35) {$G = 35$ : Lune entière\\\\$G\\,\\alpha \\approx 0{,}32$ rad};\n"
    s += "\\node[leg,anchor=north,align=center] at (4.6,-1.35) {$G = 175$ : une partie seulement\\\\$G\\,\\alpha \\approx 1{,}6$ rad};\n"
    s += "\\node[legG,anchor=south] at (2.3,1.3) {champ de l’oculaire : $0{,}87$ rad};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_champ_cor"] = _champ()


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé (rayons incidents seulement)
def en2_etoiles():
    f = 3.6
    ta = tan(radians(9.0))
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] {p(-2.0, 0)} -- {p(4.6, 0)};\n\\draw[lentille] {p(0, -1.0)} -- {p(0, 1.0)};\n"
    for yi in (0.6, -0.6):
        s += f"\\draw[otNavy,line width=0.8pt,-{{Stealth[length=2mm]}}] {p(-2.0, yi)} -- {p(-0.05, yi)};\n"
    for yi in (0.55, 0.0, -0.55):
        y0 = yi + 2.0 * ta
        s += f"\\draw[rayon,-{{Stealth[length=2mm]}}] {p(-2.0, y0)} -- {p(-0.05, yi + 0.05 * ta)};\n"
    s += f"\\fill[otInk] {p(f, 0)} circle (1.5pt);\n\\node[leg,anchor=north] at {p(f, -0.08)} {{$F'$}};\n"
    s += f"\\node[legN,anchor=east] at {p(-2.05, -0.6)} {{étoile $A$}};\n"
    s += f"\\node[legO,anchor=east] at {p(-2.05, 0.55 + 2.0 * ta)} {{étoile $B$}};\n"
    s += f"\\node[leg,anchor=north] at {p(0, -1.05)} {{$O$}};\n"
    s += f"\\node[legG,anchor=north west] at {p(0.3, -0.55)} {{angle $\\alpha$ agrandi pour la lisibilité}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_etoiles"] = en2_etoiles()
