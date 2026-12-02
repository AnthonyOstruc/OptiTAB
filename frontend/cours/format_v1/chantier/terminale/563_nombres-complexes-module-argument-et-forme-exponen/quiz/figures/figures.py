# -*- coding: utf-8 -*-
"""Figures du quiz « Nombres complexes : module, argument et forme exponentielle » (maths expertes, notion 563).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Points calculés ici (POINTS, recoupés par verif_quiz.py) ; réponses en vert ; étiquettes hors des traits.
"""
import cmath
import math

FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  cercle/.style={otNavy!55,line width=0.7pt},
  poly/.style={otGreenDark,line width=1.2pt,line join=round},
  pointille/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  ang/.style={otGreenDark,line width=1pt,-{Stealth[length=2mm]}},
}
"""


def f(v):
    return f"{v:.4f}"


def debut(R, unite):
    return [rf"\begin{{tikzpicture}}[x={unite}cm,y={unite}cm,line cap=round,line join=round]",
            rf"\draw[axe] ({-R - 0.55},0) -- ({R + 0.7},0);",
            rf"\draw[axe] (0,{-R - 0.55}) -- (0,{R + 0.7});",
            rf"\draw[cercle] (0,0) circle ({R});"]


def point(z, couleur="otGreenDark"):
    return rf"\fill[{couleur}] ({f(z.real)},{f(z.imag)}) circle (2.3pt);"


def nom(z, texte, ancre, couleur="otGreenDark", d=0.12):
    u = z / abs(z)
    return rf"\node[lab,text={couleur},anchor={ancre}] at ({f(z.real + d * u.real)},{f(z.imag + d * u.imag)}) {{{texte}}};"


# --------------------------------------------------------------- a3 : z = −√3 − i, module 2, argument −5π/6
z = complex(-math.sqrt(3), -1)
POINTS["a3"] = (abs(z), cmath.phase(z))
T = debut(2, 0.95)
T += [
    rf"\draw[pointille] (0,0) -- ({f(z.real)},{f(z.imag)});",
    rf"\draw[ang] (0.75,0) arc[start angle=0,end angle={math.degrees(cmath.phase(z)):.3f},radius=0.75];",
    point(z, "otNavy"),
    nom(z, r"$M(-\sqrt{3} - \mathrm{i})$", "north east", "otNavy"),
    r"\node[legendeV,anchor=north west] at (0.45,-0.62) {$\theta = -\frac{5\pi}{6}$};",
    r"\node[lab,text=otMuted,anchor=north west] at (0.04,-0.04) {$O$};" if False else "",
    r"\node[legendeV,anchor=south west] at (0.1,2.05) {$OM = 2$};",
    r"\end{tikzpicture}",
]
FIGURES["a3_corrige"] = "\n".join(t for t in T if t)


# --------------------------------------------------------------- c3 : U4, carré de côté √2 ; c4 : U3, triangle de côté √3
def polygone(R, sommets, noms_, legende, unite):
    T = debut(R, unite)
    pts = " -- ".join(f"({f(s.real)},{f(s.imag)})" for s in sommets) + " -- cycle"
    T.append(rf"\draw[poly] {pts};")
    for s, (texte, ancre) in zip(sommets, noms_):
        T.append(point(s))
        if abs(s.real) < 1e-9:      # sommet sur l'axe imaginaire : étiquette décalée à droite de l'axe
            T.append(rf"\node[lab,text=otGreenDark,anchor={ancre}] at (0.1,{f(s.imag * (1 + 0.1 / abs(s)))}) {{{texte}}};")
        else:
            T.append(nom(s, texte, ancre))
    T.append(legende)
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


U4 = [cmath.exp(2j * math.pi * k / 4) for k in range(4)]
POINTS["c3"] = U4
FIGURES["c3_corrige"] = polygone(1, U4, [("$1$", "north west"), (r"$\mathrm{i}$", "south west"), ("$-1$", "north east"),
                                         (r"$-\mathrm{i}$", "north west")],
                                 r"\node[legendeV,anchor=south west] at (0.8,0.8) {côté $\sqrt{2}$};", 1.6)

U3 = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]
POINTS["c4"] = U3
FIGURES["c4_corrige"] = polygone(1, U3, [("$1$", "north west"), ("$j$", "south east"), ("$j^2$", "north east")],
                                 r"\node[legendeV,anchor=north west] at (0.3,-1.15) {côté $\sqrt{3}$};", 1.6)

# --------------------------------------------------------------- épreuve : z³ = 8i, solutions 2e^(iπ/6), 2e^(5iπ/6), −2i
S = [2 * cmath.exp(1j * (math.pi / 6 + 2 * k * math.pi / 3)) for k in range(3)]
POINTS["ex"] = S
FIGURES["x6_corrige"] = polygone(2, S, [(r"$z_0 = \sqrt{3} + \mathrm{i}$", "south west"), (r"$z_1 = -\sqrt{3} + \mathrm{i}$", "south east"),
                                        (r"$z_2 = -2\mathrm{i}$", "north west")],
                                 r"\node[legendeV,anchor=south west] at (0.9,2.0) {côté $2\sqrt{3}$};", 0.9)
