# -*- coding: utf-8 -*-
"""Figures de la notion « Mouvement dans un champ de gravitation » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Ellipses CALCULÉES par l'équation de Kepler (excentricité 0,6, comme l'exercice 10) : les secteurs
balayés pendant des durées égales ont réellement la même aire. Corrigés en vert.
"""
from math import cos, pi, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.5mm]}},
  orbite/.style={otInk!60,line width=0.8pt},
  pt/.style={circle,fill=otInk,inner sep=0pt,minimum size=3.6pt},
}
"""

FIGURES = {}
A_, E_ = 2.6, 0.6                     # demi-grand axe (cm) et excentricité
B_ = A_ * sqrt(1 - E_ ** 2)
C_ = A_ * E_


def f(x):
    return f"{x:.3f}"


def position(t):
    """Position à la fraction de période t (périhélie à t = 0), foyer (astre) à l'origine."""
    M = 2 * pi * t
    E = M
    for _ in range(60):
        E = E - (E - E_ * sin(E) - M) / (1 - E_ * cos(E))
    return A_ * (cos(E) - E_), B_ * sin(E)


def ellipse_base(etoile="S"):
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[orbite] ({f(-C_)},0) ellipse ({f(A_)} and {f(B_)});\n"
    s += f"\\fill[otOrange!80] (0,0) circle (0.16); \\node[legO,anchor=north] at (0,-0.2) {{{etoile}}};\n"
    xp, xa = A_ - C_, -A_ - C_
    s += f"\\node[pt] at ({f(xp)},0) {{}}; \\node[leg,anchor=west] at ({f(xp + 0.08)},0) {{P}};\n"
    s += f"\\node[pt] at ({f(xa)},0) {{}}; \\node[leg,anchor=east] at ({f(xa - 0.08)},0) {{A}};\n"
    return s


def secteur(t0, t1, couleur):
    pts = [position(t0 + (t1 - t0) * k / 20) for k in range(21)]
    return f"\\fill[{couleur}] (0,0) -- {' -- '.join(f'({f(x)},{f(y)})' for x, y in pts)} -- cycle;\n"


# ====================================================================== cours : orbite circulaire
FIGURES["c_orbite"] = r"""\begin{tikzpicture}
\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.4);
\filldraw[fill=otNavy!25,draw=otNavy,line width=0.7pt] (0,0) circle (0.75);
\node[legN] at (0,0) {Terre};
\node[pt] at (40:2.4) {};
\node[leg,anchor=west] at ($(40:2.4)+(0.3,0.0)$) {satellite};
\draw[vecN] (40:2.4) -- ++(130:1.4) node[legN,anchor=south] {$\vec{v}$};
\draw[vecO] (40:2.4) -- (40:1.05);
\node[legO,anchor=north west] at (40:1.55) {$\vec{a}$};
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-35:0.78) -- (-35:2.4);
\node[legG,anchor=north east] at (-35:1.5) {$r$};
\end{tikzpicture}"""


# ====================================================================== cours : lois de Kepler
def kepler_cours():
    s = ellipse_base()
    s += secteur(-0.035, 0.035, "otNavy!25")
    s += secteur(0.465, 0.535, "otGreen!30")
    s += f"\\draw[orbite] ({f(-C_)},0) ellipse ({f(A_)} and {f(B_)});\n"
    s += f"\\fill[otOrange!80] (0,0) circle (0.16);\n"
    # étiquettes au-dessus de l'ellipse (jamais sur l'orbite)
    s += f"\\node[legN,anchor=south] at (1.2,{f(B_ + 0.05)}) {{aire balayée en\\\\une durée $\\Delta t$}};\n"
    s += f"\\node[legV,anchor=south] at ({f(-A_ - C_ + 0.6)},{f(B_ + 0.05)}) {{même aire,\\\\même durée $\\Delta t$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_kepler"] = kepler_cours()


# ====================================================================== exercice 3 : comète
FIGURES["ex3_comete"] = ellipse_base() + "\\end{tikzpicture}"


def comete_cor():
    s = ellipse_base()
    xp, xa = A_ - C_, -A_ - C_
    s += f"\\draw[vecV] ({f(xp)},0) -- ({f(xp)},1.6) node[legV,anchor=south] {{$\\vec{{v}}_{{\\mathrm{{P}}}}$}};\n"
    s += f"\\draw[vecV] ({f(xa)},0) -- ({f(xa)},-0.4);\n"
    s += f"\\node[legV,anchor=east] at ({f(xa - 0.15)},-0.3) {{$\\vec{{v}}_{{\\mathrm{{A}}}}$}};\n"
    s += f"\\node[legV,anchor=west,align=left] at ({f(xp + 0.35)},-0.9) {{rapide\\\\au périhélie}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = comete_cor()


# ====================================================================== exercice 10 : aires
def aires():
    s = ellipse_base()
    p, p2 = position(0), position(0.01)
    a, a2 = position(0.5), position(0.51)
    # triangles agrandis (durée × 4) pour être visibles, comme indiqué
    p2v, a2v = position(0.04), position(0.54)
    s += f"\\fill[otNavy!25] (0,0) -- ({f(p[0])},{f(p[1])}) -- ({f(p2v[0])},{f(p2v[1])}) -- cycle;\n"
    s += f"\\fill[otOrange!35] (0,0) -- ({f(a[0])},{f(a[1])}) -- ({f(a2v[0])},{f(a2v[1])}) -- cycle;\n"
    s += f"\\draw[orbite] ({f(-C_)},0) ellipse ({f(A_)} and {f(B_)});\n"
    s += f"\\fill[otOrange!80] (0,0) circle (0.16);\n"
    s += f"\\node[pt] at ({f(p2v[0])},{f(p2v[1])}) {{}}; \\node[leg,anchor=west] at ({f(p2v[0] + 0.1)},{f(p2v[1])}) {{P$'$}};\n"
    s += f"\\node[pt] at ({f(a2v[0])},{f(a2v[1])}) {{}}; \\node[leg,anchor=north east] at ({f(a2v[0] - 0.05)},{f(a2v[1] - 0.05)}) {{A$'$}};\n"
    s += f"\\node[legG,anchor=north] at ({f(-C_)},{f(-B_ - 0.15)}) {{(durées agrandies pour la lisibilité)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_aires"] = aires()


# ====================================================================== refonte du 2026-11-11
GM_T = 6.67e-11 * 5.97e24


def axes_xy(xmax, ymax, lx, ly, gx, gy, ex, ey):
    s = (f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- ({f(xmax * ex + 0.35)},0) node[legG,anchor=west] {{{lx}}};\n"
         f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- (0,{f(ymax * ey + 0.35)}) node[legG,anchor=south] {{{ly}}};\n")
    for x in gx:
        s += (f"\\draw[otMuted,line width=0.5pt] ({f(x * ex)},0) -- ({f(x * ex)},-0.08);\n"
              f"\\node[legG,anchor=north] at ({f(x * ex)},-0.1) {{{x}}};\n")
    for y in gy:
        s += (f"\\draw[otMuted,line width=0.5pt] (0,{f(y * ey)}) -- (-0.08,{f(y * ey)});\n"
              f"\\node[legG,anchor=east] at (-0.1,{f(y * ey)}) {{{y}}};\n")
    return s


# cours : vitesse d'un satellite terrestre en fonction du rayon de son orbite
def vitesse_rayon():
    ex, ey = 0.13, 0.4
    s = "\\begin{tikzpicture}\n"
    s += axes_xy(45, 9, "$r$ ($10^3$ km)", "$v$ (km/s)", (10, 20, 30, 40), (2, 4, 6, 8), ex, ey)
    pts = []
    for i in range(81):
        r = 6.37 + (44 - 6.37) * (i / 80) ** 1.6
        pts.append((r * ex, sqrt(GM_T / (r * 1e6)) / 1e3 * ey))
    s += f"\\draw[otNavy,line width=1.2pt] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(y)})' for x, y in pts)}}};\n"
    for nom, r, ancre, dx, dy in (("ISS", 6.77, "south west", 0.12, 0.12), ("GPS", 26.6, "south", 0.0, 0.25),
                                  ("géostationnaire", 42.2, "north", 0.0, -0.15)):
        v = sqrt(GM_T / (r * 1e6)) / 1e3
        s += f"\\fill[otOrange!85!black] ({f(r * ex)},{f(v * ey)}) circle (2.2pt);\n"
        s += f"\\node[legO,anchor={ancre}] at ({f(r * ex + dx)},{f(v * ey + dy)}) {{{nom}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_vitesse_rayon"] = vitesse_rayon()


# cours et exercice 4 : orbite géostationnaire dans le plan de l'équateur
def geostationnaire():
    th = -0.7
    xs, ys = 2.6 * cos(th), 0.65 * sin(th)
    tx, ty = -2.6 * sin(th), 0.65 * cos(th)
    n = sqrt(tx * tx + ty * ty)
    tx, ty = 0.85 * tx / n, 0.85 * ty / n
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[orbite] (0,0) ellipse (2.6 and 0.65);\n"
    s += "\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.7pt] (0,0) circle (0.8);\n"
    s += "\\draw[otNavy!70,line width=0.6pt] (0,0) ellipse (0.8 and 0.2);\n"
    s += "\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,-1.25) -- (0,1.3);\n"
    s += "\\node[legG,anchor=south] at (0,1.32) {axe des pôles};\n"
    s += "\\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]}] (-0.45,0.92) arc[start angle=200,end angle=340,x radius=0.48,y radius=0.16];\n"
    s += f"\\fill[otOrange!85!black] ({f(xs)},{f(ys)}) circle (2.6pt);\n"
    s += f"\\draw[vecN] ({f(xs)},{f(ys)}) -- ({f(xs + tx)},{f(ys + ty)});\n"
    s += f"\\node[legN,anchor=west] at ({f(xs + tx + 0.05)},{f(ys + ty)}) {{$\\vec{{v}}$}};\n"
    s += f"\\node[legO,anchor=north] at ({f(xs)},{f(ys - 0.12)}) {{satellite}};\n"
    s += "\\node[legG,anchor=south west,align=left] at (1.7,0.6) {orbite dans le plan\\\\de l’équateur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_geostationnaire"] = geostationnaire()


# exercice 1 (corrigé) : la Lune, force et accélération vers la Terre, vitesse tangente
FIGURES["ex1_cor"] = r"""\begin{tikzpicture}
\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.4);
\filldraw[fill=otNavy!25,draw=otNavy,line width=0.7pt] (0,0) circle (0.75);
\node[legN] at (0,0) {Terre};
\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (40:2.4) circle (0.16);
\node[leg,anchor=west] at ($(40:2.4)+(0.3,0.05)$) {Lune};
\draw[vecV] (40:2.4) -- ++(130:1.4) node[legV,anchor=south] {$\vec{v}$};
\draw[vecV] (40:2.25) -- (40:1.05);
\node[legV,anchor=north west] at (40:1.6) {$\vec{F}$ et $\vec{a}$};
\end{tikzpicture}"""


# exercice 7 (corrigé) : orbites GPS et géostationnaire à l'échelle (1 cm pour 15 000 km)
def orbites_gps():
    k = 1 / 15000
    rt, rg, rgeo = 6370 * k, 26600 * k, 42100 * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!50,line width=0.5pt] ({f(-rgeo - 0.2)},0) -- ({f(rgeo + 0.2)},0);\n"
    s += f"\\filldraw[fill=otNavy!25,draw=otNavy,line width=0.6pt] ({f(rt)},0) arc[start angle=0,end angle=180,radius={f(rt)}] -- cycle;\n"
    s += f"\\draw[otGreenDark,line width=1.0pt] ({f(rg)},0) arc[start angle=0,end angle=180,radius={f(rg)}];\n"
    s += f"\\draw[otOrange!85!black,line width=1.0pt] ({f(rgeo)},0) arc[start angle=0,end angle=180,radius={f(rgeo)}];\n"
    s += f"\\node[legV] at (120:{f((rg + rgeo) / 2)}) {{GPS}};\n"
    s += f"\\node[legO,anchor=south west] at (55:{f(rgeo + 0.05)}) {{géostationnaire}};\n"
    s += f"\\node[legN,anchor=north] at (0,-0.1) {{Terre}};\n"
    s += f"\\node[legV,anchor=north] at ({f(rg)},-0.1) {{$26\\,600$ km}};\n"
    s += f"\\node[legO,anchor=north] at ({f(-rgeo)},-0.1) {{$42\\,100$ km}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor"] = orbites_gps()


# exercice 9 (corrigé) : Phobos et Deimos à l'échelle (1 cm pour 10 000 km), vitesses (0,4 cm par km/s)
def lunes_mars():
    k = 1 / 10000
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otOrange!30,draw=otOrange!80!black,line width=0.6pt] (0,0) circle ({f(3390 * k)});\n"
    s += "\\node[legO,anchor=north] at (0,-0.4) {Mars};\n"
    for nom, r, v, ind in (("Phobos", 9380, 2.14, "P"), ("Deimos", 23460, 1.35, "D")):
        R = r * k
        s += f"\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle ({f(R)});\n"
        x, y = R * cos(pi / 6), R * sin(pi / 6)
        s += f"\\fill[otInk] ({f(x)},{f(y)}) circle (2pt);\n"
        L = 0.4 * v
        xe, ye = x + L * cos(2 * pi / 3), y + L * sin(2 * pi / 3)
        s += f"\\draw[vecV] ({f(x)},{f(y)}) -- ({f(xe)},{f(ye)});\n"
        s += f"\\node[legV,anchor=south] at ({f(xe)},{f(ye + 0.02)}) {{$\\vec{{v}}_{{\\mathrm{{{ind}}}}}$}};\n"
        s += f"\\node[leg,anchor=west] at ({f(x + 0.12)},{f(y - 0.08)}) {{{nom}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = lunes_mars()


# exercice 12 (corrigé) : T² en fonction de r³ pour trois planètes de TRAPPIST-1
def trappist():
    UA = 1.496e11
    ex, ey = 0.07, 0.13
    s = "\\begin{tikzpicture}\n"
    s += axes_xy(80, 26, "$r^3$ ($10^{28}$ m$^3$)", "$T^2$ ($10^{11}$ s$^2$)", (20, 40, 60, 80), (10, 20), ex, ey)
    s += f"\\draw[otGreenDark,line width=0.9pt] (0,0) -- ({f(82 * ex)},{f(0.331 * 82 * ey)});\n"
    for nom, T, a, ancre, dx, dy in (("b", 1.511, 0.01154, "south", 0.25, 0.3), ("e", 6.10, 0.02925, "north west", 0.18, -0.02),
                                     ("h", 18.77, 0.0619, "west", 0.12, 0.0)):
        x = (a * UA) ** 3 / 1e28
        y = (T * 86400) ** 2 / 1e11
        s += f"\\fill[otOrange!85!black] ({f(x * ex)},{f(y * ey)}) circle (2.2pt);\n"
        s += f"\\node[legO,anchor={ancre}] at ({f(x * ex + dx)},{f(y * ey + dy)}) {{{nom}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor"] = trappist()


# ====================================================================== reprise du 2026-11-19
# ---------------------------------------------------------------------- cours : le boulet de canon de Newton
def _canon():
    R = 2.0
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otNavy!15,draw=otNavy!60,line width=0.6pt] (0,0) circle ({R});\n"
    s += "\\fill[otInk!55] (-0.22,1.98) -- (0,2.45) -- (0.22,1.98) -- cycle;\n"
    s += "\\node[pt] at (0,2.45) {};\n"
    # chutes de plus en plus longues (arcs approximés par des courbes de Bézier), puis l'orbite circulaire
    s += "\\draw[otOrange!85!black,line width=0.9pt] (0,2.45) .. controls (0.45,2.45) and (0.75,2.25) .. (0.82,1.83);\n"
    s += "\\draw[otOrange!85!black,line width=0.9pt] (0,2.45) .. controls (0.95,2.45) and (1.6,2.0) .. (1.72,1.03);\n"
    s += "\\draw[otNavy,line width=1.1pt] (0,0) circle (2.45);\n"
    s += "\\draw[otGreenDark,line width=0.9pt] (0,-0.325) ellipse (2.756 and 2.775);\n"
    s += "\\node[legG,anchor=north] at (0,-0.15) {Terre};\n"
    s += "\\node[legO,anchor=north,align=center] at (0,-3.25) {lancé lentement, le boulet retombe sur la Terre ;};\n"
    s += "\\node[legN,anchor=north,align=center] at (0,-3.7) {à une vitesse précise : orbite circulaire ;};\n"
    s += "\\node[legV,anchor=north,align=center] at (0,-4.15) {plus vite encore : orbite elliptique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_newton_canon"] = _canon()

# ---------------------------------------------------------------------- cours : l'ellipse, ses foyers, périhélie et aphélie
def _ellipse_def():
    a, b = 3.0, 1.8
    c = (a * a - b * b) ** 0.5
    th = 1.15
    M = (a * cos(th), b * sin(th))
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[orbite] (0,0) ellipse ({a} and {b});\n"
    s += f"\\shade[ball color=otOrange!70] ({f(c)},0) circle (0.16);\n"
    s += f"\\fill[otInk] ({f(-c)},0) circle (1.6pt);\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(-a)},0) -- ({f(a)},0);\n"
    s += f"\\draw[otNavy,line width=0.8pt] ({f(-c)},0) -- ({f(M[0])},{f(M[1])}) -- ({f(c)},0);\n"
    s += f"\\fill[otNavy] ({f(M[0])},{f(M[1])}) circle (2pt); \\node[legN,anchor=south] at ({f(M[0])},{f(M[1] + 0.08)}) {{$M$}};\n"
    s += f"\\node[legO,anchor=north] at ({f(c)},-0.2) {{$S$}};\n"
    s += f"\\node[legG,anchor=north] at ({f(-c)},-0.12) {{$F$}};\n"
    s += f"\\fill[otInk] ({f(a)},0) circle (1.8pt); \\node[leg,anchor=west] at ({f(a + 0.08)},0) {{P}};\n"
    s += f"\\fill[otInk] ({f(-a)},0) circle (1.8pt); \\node[leg,anchor=east] at ({f(-a - 0.08)},0) {{A}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f(-a)},{f(-b - 0.35)}) -- ({f(a)},{f(-b - 0.35)});\n"
    s += f"\\node[legG,anchor=north] at (0,{f(-b - 0.42)}) {{grand axe $2a$ ; $\\mathrm{{SP}} + \\mathrm{{SA}} = 2a$}};\n"
    s += f"\\node[legN,anchor=south west] at ({f(-a - 0.2)},{f(b + 0.15)}) {{$MF + MS = 2a$ pour tout point $M$}};\n"
    s += f"\\node[legG,anchor=north] at (0,{f(-b - 0.85)}) {{$S$ : Soleil, à un foyer ; $F$ : second foyer}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_ellipse"] = _ellipse_def()

# ---------------------------------------------------------------------- cours et exercice 8 : T en fonction de a pour les planètes
_pl = [("Mercure", 0.387, 0.241), ("Vénus", 0.723, 0.615), ("Terre", 1.0, 1.0), ("Mars", 1.524, 1.881),
       ("Jupiter", 5.203, 11.86), ("Saturne", 9.537, 29.45)]
FIGURES["ex8_kepler_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.8cm, height=4.8cm, xmin=0, xmax=33, ymin=0, ymax=190,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,5,...,30}, ytick={0,50,...,150}, xlabel={$a$ (UA)}, ylabel={$T$ (années)}, clip=false]
\addplot[otNavy,line width=1.0pt,domain=0:31.5,samples=80] {x^1.5};
\addplot[only marks,mark=*,mark size=2.0pt,otNavy] coordinates {""" + " ".join(f"({a},{T})" for _, a, T in _pl) + r"""};
\addplot[only marks,mark=*,mark size=2.4pt,otGreenDark] coordinates {(19.18,84.0) (30.07,164.9)};
\node[legN,anchor=south east] at (axis cs:5.0,13) {Jupiter};
\node[legN,anchor=north west] at (axis cs:9.9,29) {Saturne};
\node[legV,anchor=south east] at (axis cs:18.8,85) {Uranus};
\node[legV,anchor=south east] at (axis cs:29.7,166) {Neptune};
\node[legN,anchor=north west,align=left] at (axis cs:1.2,175) {courbe $T = a^{1{,}5}$\\(soit $T^2 = a^3$)};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 2 : décalage des passages d'un satellite défilant (vue du pôle Nord)
def _defilant():
    R = 1.9
    d = 25.3 * pi / 180
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otNavy!12,draw=otNavy!60,line width=0.7pt] (0,0) circle ({R});\n"
    s += "\\fill[otInk] (0,0) circle (1.4pt); \\node[legG,anchor=north] at (0,-0.1) {pôle Nord};\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (0,0) -- (0,{R});\n"
    s += f"\\draw[otGreenDark,line width=0.8pt] (0,0) -- ({f(-R * sin(d))},{f(R * cos(d))});\n"
    s += f"\\fill[otInk] (0,{R}) circle (2pt); \\fill[otGreenDark] ({f(-R * sin(d))},{f(R * cos(d))}) circle (2pt);\n"
    s += f"\\draw[otGreenDark,line width=0.6pt] (0,0.9) arc[start angle=90,end angle={90 + 25.3},radius=0.9];\n"
    s += "\\node[legV] at (-0.27,1.22) {$25^\\circ$};\n"
    s += f"\\node[leg,anchor=south west,align=left] at (0.12,{R + 0.1}) {{point survolé\\\\au passage $n$}};\n"
    s += f"\\node[legV,anchor=south east,align=right] at ({f(-R * sin(d) - 0.12)},{f(R * cos(d) + 0.1)}) {{point survolé\\\\au passage $n + 1$}};\n"
    s += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=2mm]}}] (-30:{R + 0.35}) arc[start angle=-30,end angle=20,radius={R + 0.35}];\n"
    s += f"\\node[legG,anchor=west,align=left] at ({f((R + 0.45) * cos(-0.1))},{f((R + 0.45) * sin(-0.1))}) {{rotation\\\\de la Terre}};\n"
    s += f"\\node[legG,anchor=north,align=center] at (0,{-R - 0.15}) {{entre deux passages, la Terre tourne de $25^\\circ$ :\\\\le satellite survole un point situé\\\\$2\\,800$ km plus à l’ouest}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_defilant_cor"] = _defilant()

# ---------------------------------------------------------------------- exercice 5 : Io et Europe à l'échelle
def _jupiter():
    k = 0.5                         # cm pour 10^5 km
    rJ, rI, rE = 0.71492 * k, 4.22 * k, 6.72 * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\shade[ball color=otOrange!55] (0,0) circle ({f(rJ)});\n"
    s += f"\\draw[orbite] (0,0) circle ({f(rI)}); \\draw[orbite] (0,0) circle ({f(rE)});\n"
    s += f"\\fill[otNavy] (40:{f(rI)}) circle (2.2pt); \\fill[otGreenDark] (15:{f(rE)}) circle (2.4pt);\n"
    s += f"\\node[legN,anchor=south west] at (40:{f(rI + 0.05)}) {{Io}};\n"
    s += f"\\node[legV,anchor=west] at (15:{f(rE + 0.08)}) {{Europe}};\n"
    s += f"\\node[legN,anchor=north] at (0,{f(-rI + 0.75)}) {{$T = 1{{,}}769$ j}};\n"
    s += f"\\node[legV,anchor=north] at (0,{f(-rE + 0.7)}) {{$T = 3{{,}}551$ j}};\n"
    s += f"\\node[legO,anchor=north] at (0,{f(-rJ - 0.05)}) {{Jupiter}};\n"
    s += f"\\node[legG,anchor=north] at (0,{f(-rE - 0.15)}) {{à l’échelle : rayons $4{{,}}22$ et $6{{,}}72 \\times 10^{{5}}$ km}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_jupiter_cor"] = _jupiter()

# ---------------------------------------------------------------------- exercice 6 : l'orbite de la comète de Halley
def _halley():
    k = 0.2                         # cm par UA
    dP, dA = 0.59, 35.3
    a = (dP + dA) / 2
    c = a - dP
    b = (a * a - c * c) ** 0.5
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otNavy,line width=1.0pt] ({f(c * k)},0) ellipse ({f(a * k)} and {f(b * k)});\n"
    s += "\\shade[ball color=otOrange!70] (0,0) circle (0.11);\n"
    s += f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (-9:{f(30 * k)}) arc[start angle=-9,end angle=9,radius={f(30 * k)}];\n"
    s += f"\\node[legV,anchor=south] at (9:{f(30 * k + 0.05)}) {{Neptune ($30$ UA)}};\n"
    s += f"\\fill[otInk] ({f(dA * k)},0) circle (1.8pt); \\node[leg,anchor=west] at ({f(dA * k + 0.08)},0) {{A}};\n"
    s += "\\node[legO,anchor=east] at (-0.2,0) {$S$};\n"
    s += f"\\node[legG,anchor=north,align=center] at ({f(c * k)},{f(-b * k - 0.15)}) {{$S$ : Soleil ; périhélie à $0{{,}}59$ UA du Soleil ;\\\\A : aphélie, à $35{{,}}3$ UA}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f(-dP * k)},{f(b * k + 0.75)}) -- ({f(dA * k)},{f(b * k + 0.75)});\n"
    s += f"\\node[legG,anchor=south] at ({f(c * k)},{f(b * k + 0.8)}) {{$2a \\approx 35{{,}}9$ UA}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_halley_cor"] = _halley()


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé (sans vecteurs)
FIGURES["en1_terre_lune"] = r"""\begin{tikzpicture}
\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.4);
\filldraw[fill=otNavy!25,draw=otNavy,line width=0.7pt] (0,0) circle (0.75);
\node[legN] at (0,0.35) {Terre};
\fill[otInk] (0,0) circle (1.4pt);
\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (40:2.4) circle (0.16);
\node[leg,anchor=west] at ($(40:2.4)+(0.3,0.05)$) {Lune};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,0) -- (-30:2.38);
\node[legG,anchor=south west] at (-30:1.2) {$r$};
\node[legG,anchor=north] at (0,-2.55) {référentiel géocentrique ; échelle non respectée};
\end{tikzpicture}"""


def orbite_basse(nom, h_txt):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[orbite,dash pattern=on 3pt off 2pt] (0,0) circle (2.3);\n"
    s += "\\filldraw[fill=otNavy!25,draw=otNavy,line width=0.7pt] (0,0) circle (1.7);\n\\node[legN] at (0,0.45) {Terre};\n"
    s += "\\fill[otInk] (0,0) circle (1.4pt);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,0) -- (200:1.68);\n"
    s += "\\node[legG,anchor=north] at (200:0.85) {$R_{\\mathrm{T}}$};\n"
    s += "\\filldraw[fill=otMuted!45,draw=otInk!70,line width=0.6pt] ($(35:2.3)+(-0.17,-0.07)$) rectangle ($(35:2.3)+(0.17,0.07)$);\n"
    s += f"\\node[leg,anchor=south west] at ($(35:2.3)+(0.12,0.08)$) {{{nom}}};\n"
    s += "\\draw[otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-10:1.72) -- (-10:2.28);\n"
    s += f"\\node[legO,anchor=west] at (-10:2.4) {{{h_txt}}};\n"
    s += "\\node[legG,anchor=north] at (0,-2.45) {échelle non respectée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_satellite"] = orbite_basse("satellite", "altitude $h = 800$ km")
FIGURES["en11_hubble"] = orbite_basse("Hubble", "altitude $h = 540$ km")
