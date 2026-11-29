# -*- coding: utf-8 -*-
"""Figures de la notion « Les signaux sonores » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : frise des fréquences à l'échelle logarithmique (limites 20 Hz et 20 kHz) ; oscillogrammes tracés à partir de
leur période ; distances recalculées (d = v × t, écho d = v × t / 2) avec 340 m/s dans l'air et 1 500 m/s dans l'eau ;
niveaux sonores à l'échelle ; valeurs relues par verif_531.py ; les schémas d'énoncé ne portent jamais la réponse.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!80!black},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  courbe/.style={otNavy,line width=1.2pt},
  rappel/.style={otMuted,line width=0.45pt},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  onde/.style={blue!60!black,line width=0.8pt},
  aller/.style={red!70!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  retour/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
}
"""

FIGURES = {}
V_AIR, V_EAU = 340, 1500


def fr(x, nd=1):
    s = f"{x:,.{nd}f}".replace(",", " ").replace(".", "{,}")
    return s.replace(" ", "\\,")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


PEAU, CHEVEUX, PANTALON = "orange!30!white", "brown!65!black", "blue!45!black"


def personnage(x, y, h=1.2, haut="otOrange!75", bras=None, assis=None, sens=1, cheveux=True):
    """Silhouette réaliste (formes pleines). Debout : pieds en (x, y). Assis : bassin en (x, y),
    assis="plie" (jambes pliées, pieds au sol) ou "tendu" (jambes allongées devant, comme sur une luge).
    bras : liste de 1 ou 2 points où vont les mains ; sens = 1 regarde vers la droite, -1 vers la gauche."""
    L = lambda f: f"{f * h:.3f}cm"
    s = ""
    if assis:
        yb = y
        if assis == "tendu":
            xp = x + sens * 0.5 * h
            s += f"\\draw[{PANTALON},line width={L(0.12)},line cap=round] ({x:.3f},{yb + 0.05 * h:.3f}) -- ({xp:.3f},{yb + 0.05 * h:.3f});\n"
            s += f"\\fill[black!80] ({xp + sens * 0.03 * h:.3f},{yb + 0.09 * h:.3f}) ellipse ({0.035 * h:.3f} and {0.07 * h:.3f});\n"
        else:
            xg = x + sens * 0.26 * h
            s += f"\\draw[{PANTALON},line width={L(0.12)},line cap=round,line join=round] ({x:.3f},{yb + 0.05 * h:.3f}) -- ({xg:.3f},{yb + 0.05 * h:.3f}) -- ({xg:.3f},{yb - 0.2 * h:.3f});\n"
            s += f"\\fill[black!80] ({xg + sens * 0.04 * h:.3f},{yb - 0.23 * h:.3f}) ellipse ({0.075 * h:.3f} and {0.035 * h:.3f});\n"
        y0 = yb - 0.45 * h
    else:
        y0 = y
        for dx in (-0.055, 0.055):
            s += f"\\draw[{PANTALON},line width={L(0.1)},line cap=round] ({x + dx * h:.3f},{y0 + 0.47 * h:.3f}) -- ({x + 1.4 * dx * h:.3f},{y0 + 0.06 * h:.3f});\n"
            s += f"\\fill[black!80] ({x + 1.4 * dx * h + sens * 0.03 * h:.3f},{y0 + 0.03 * h:.3f}) ellipse ({0.06 * h:.3f} and {0.03 * h:.3f});\n"
    s += f"\\fill[{haut},rounded corners={L(0.05)}] ({x - 0.11 * h:.3f},{y0 + 0.44 * h:.3f}) rectangle ({x + 0.11 * h:.3f},{y0 + 0.8 * h:.3f});\n"
    s += f"\\fill[{PEAU}] ({x:.3f},{y0 + 0.905 * h:.3f}) circle ({0.088 * h:.3f});\n"
    if cheveux:
        s += f"\\fill[{CHEVEUX}] ({x - 0.09 * h:.3f},{y0 + 0.92 * h:.3f}) arc[start angle=170,end angle=10,radius={0.092 * h:.3f}] -- cycle;\n"
    eg, ed = (x - 0.09 * h, y0 + 0.76 * h), (x + 0.09 * h, y0 + 0.76 * h)
    if not bras:
        cibles = [(x - 0.15 * h, y0 + 0.5 * h), (x + 0.15 * h, y0 + 0.5 * h)]
    elif len(bras) == 1:
        cibles = [bras[0], (x - sens * 0.15 * h, y0 + 0.5 * h)]
    else:
        cibles = list(bras)
    for t in cibles:
        e = ed if t[0] >= x else eg
        s += f"\\draw[{haut},line width={L(0.075)},line cap=round] ({e[0]:.3f},{e[1]:.3f}) -- ({t[0]:.3f},{t[1]:.3f});\n"
        s += f"\\fill[{PEAU}] ({t[0]:.3f},{t[1]:.3f}) circle ({0.04 * h:.3f});\n"
    return s


def arcs(x, y, n=4, r0=0.35, dr=0.3, a=35, sens=1, st="onde"):
    """Fronts d'onde (arcs) émis depuis (x, y), vers la droite (sens = 1) ou la gauche."""
    s = ""
    for k in range(n):
        r = r0 + dr * k
        a0, a1 = (-a, a) if sens > 0 else (180 - a, 180 + a)
        s += f"\\draw[{st}] ({x + r * math.cos(math.radians(a0)):.3f},{y + r * math.sin(math.radians(a0)):.3f}) arc[start angle={a0},end angle={a1},radius={r:.3f}];\n"
    return s


def graphe(xmax, ymin, ymax, kx, ky, xpas, xlab, ylab, fx=None):
    """Repère pour un signal alternatif : graduations du temps sous le tracé (la courbe descend sous l'axe)."""
    L = xmax * kx
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,{ymin * ky - 0.1:.2f}) -- (0,{ymax * ky + 0.35:.2f});\n"
    yb = ymin * ky - 0.15
    s += f"\\draw[otInk!50,line width=0.4pt] (0,{yb:.3f}) -- ({L:.3f},{yb:.3f});\n"
    n = 0
    while n * xpas <= xmax + 1e-9:
        v = n * xpas
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * kx:.3f},0.06) -- ({v * kx:.3f},-0.06);\n"
        s += f"\\draw[otInk!50,line width=0.4pt] ({v * kx:.3f},{yb:.3f}) -- ({v * kx:.3f},{yb - 0.08:.3f});\n"
        s += f"\\node[legP,anchor=north] at ({v * kx:.3f},{yb - 0.08:.3f}) {{${(fx or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south east] at (0.1,{ymax * ky + 0.4:.2f}) {{{ylab}}};\n"
    return s


def barres(items, k, unite, nd=0, h=0.34, pas=0.62, valeur_a_gauche=False):
    s = ""
    for j, (nom, v, col) in enumerate(items):
        y = -pas * j
        txt = f"{nom} (${fr(v, nd)}$ {unite})" if valeur_a_gauche else nom
        s += lab(-0.12, y, txt, "leg", "east")
        s += f"\\fill[{col}] (0,{y - h / 2:.3f}) rectangle ({v * k:.3f},{y + h / 2:.3f});\n"
        if not valeur_a_gauche:
            s += lab(v * k + 0.1, y, f"${fr(v, nd)}$ {unite}", "leg", "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.4) -- (0,{-pas * (len(items) - 1) - 0.4:.2f});\n"
    return s


# ====================================================================== dessins
def haut_parleur(x, y, s=1.0):
    t = f"\\fill[otInk!75,rounded corners=1pt] ({x - 0.55 * s:.3f},{y - 0.25 * s:.3f}) rectangle ({x - 0.2 * s:.3f},{y + 0.25 * s:.3f});\n"
    t += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] ({x - 0.2 * s:.3f},{y - 0.2 * s:.3f}) -- ({x + 0.35 * s:.3f},{y - 0.7 * s:.3f}) -- ({x + 0.35 * s:.3f},{y + 0.7 * s:.3f}) -- ({x - 0.2 * s:.3f},{y + 0.2 * s:.3f}) -- cycle;\n"
    t += f"\\draw[otInk!85,line width=1.6pt] ({x + 0.35 * s:.3f},{y - 0.72 * s:.3f}) -- ({x + 0.35 * s:.3f},{y + 0.72 * s:.3f});\n"
    return t


def guitare(x, y):
    t = f"\\filldraw[fill=orange!45!brown!55,draw=brown!60!black,line width=0.7pt] ({x:.3f},{y:.3f}) ellipse (0.75 and 0.62);\n"
    t += f"\\filldraw[fill=orange!45!brown!55,draw=brown!60!black,line width=0.7pt] ({x + 0.95:.3f},{y:.3f}) ellipse (0.55 and 0.48);\n"
    t += f"\\fill[orange!45!brown!55] ({x + 0.2:.3f},{y - 0.4:.3f}) rectangle ({x + 0.7:.3f},{y + 0.4:.3f});\n"
    t += f"\\fill[brown!30!black] ({x + 0.45:.3f},{y:.3f}) circle (0.2);\n"
    t += f"\\fill[brown!50!black] ({x + 1.4:.3f},{y - 0.08:.3f}) rectangle ({x + 3.6:.3f},{y + 0.08:.3f});\n"
    t += f"\\fill[brown!40!black,rounded corners=2pt] ({x + 3.6:.3f},{y - 0.14:.3f}) rectangle ({x + 4.05:.3f},{y + 0.14:.3f});\n"
    t += f"\\fill[otInk!70] ({x - 0.35:.3f},{y - 0.1:.3f}) rectangle ({x - 0.25:.3f},{y + 0.1:.3f});\n"
    return t


def corde(x0, x1, y, amp=0.12):
    t = f"\\fill[otInk!12] ({x0:.3f},{y:.3f}) .. controls ({(2 * x0 + x1) / 3:.3f},{y + amp * 1.3:.3f}) and ({(x0 + 2 * x1) / 3:.3f},{y + amp * 1.3:.3f}) .. ({x1:.3f},{y:.3f}) .. controls ({(x0 + 2 * x1) / 3:.3f},{y - amp * 1.3:.3f}) and ({(2 * x0 + x1) / 3:.3f},{y - amp * 1.3:.3f}) .. ({x0:.3f},{y:.3f});\n"
    t += f"\\draw[otInk!85,line width=0.6pt] ({x0:.3f},{y:.3f}) -- ({x1:.3f},{y:.3f});\n"
    return t


def diapason(x, y):
    t = f"\\draw[otInk!60,line width=3pt,line cap=round,rounded corners=6pt] ({x - 0.25:.3f},{y + 1.5:.3f}) -- ({x - 0.25:.3f},{y + 0.5:.3f}) -- ({x + 0.25:.3f},{y + 0.5:.3f}) -- ({x + 0.25:.3f},{y + 1.5:.3f});\n"
    t += f"\\draw[otInk!60,line width=3pt,line cap=round] ({x:.3f},{y + 0.5:.3f}) -- ({x:.3f},{y:.3f});\n"
    for sg in (-1, 1):
        for k in range(2):
            xx = x + sg * (0.42 + 0.12 * k)
            t += f"\\draw[otOrange!85!black,line width=0.7pt] ({xx:.3f},{y + 1.15:.3f}) -- ({xx:.3f},{y + 1.45:.3f});\n"
    return t


def cloche(x, y, vide=False):
    t = f"\\fill[otInk!45] ({x - 1.2:.3f},{y - 0.15:.3f}) rectangle ({x + 1.2:.3f},{y:.3f});\n"
    t += f"\\filldraw[fill=cyan!6,draw=otInk!55,line width=0.8pt] ({x - 0.95:.3f},{y:.3f}) -- ({x - 0.95:.3f},{y + 1.0:.3f}) arc[start angle=180,end angle=0,radius=0.95] -- ({x + 0.95:.3f},{y:.3f});\n"
    t += f"\\fill[otInk!30,rounded corners=1pt] ({x - 0.4:.3f},{y:.3f}) rectangle ({x + 0.4:.3f},{y + 0.18:.3f});\n"
    t += f"\\filldraw[fill=white,draw=red!65!black,line width=1pt] ({x:.3f},{y + 0.65:.3f}) circle (0.38);\n"
    t += f"\\draw[otInk!80,line width=0.8pt] ({x:.3f},{y + 0.65:.3f}) -- ({x:.3f},{y + 0.9:.3f}) ({x:.3f},{y + 0.65:.3f}) -- ({x + 0.17:.3f},{y + 0.6:.3f});\n"
    for sg in (-1, 1):
        t += f"\\fill[red!65!black] ({x + sg * 0.26:.3f},{y + 1.08:.3f}) circle (0.12);\n"
    t += f"\\draw[otInk!60,line width=2pt] ({x + 1.2:.3f},{y - 0.08:.3f}) -- ({x + 1.7:.3f},{y - 0.08:.3f});\n"
    t += f"\\filldraw[fill=otInk!20,draw=otInk!60,line width=0.6pt,rounded corners=2pt] ({x + 1.7:.3f},{y - 0.4:.3f}) rectangle ({x + 2.5:.3f},{y + 0.25:.3f});\n"
    if not vide:
        t += arcs(x - 0.95, y + 1.0, 3, 0.25, 0.22, 30, sens=-1)
        t += arcs(x + 0.95, y + 1.25, 3, 0.25, 0.22, 30, sens=1)
    return t


def nuage(x, y, s=1.0):
    t = ""
    for dx, dy, r in ((0, 0, 0.5), (0.55, 0.15, 0.6), (1.15, 0.0, 0.5), (0.55, -0.15, 0.45)):
        t += f"\\fill[otInk!35] ({x + dx * s:.3f},{y + dy * s:.3f}) circle ({r * s:.3f});\n"
    return t


def eclair(x, y, s=1.0):
    pts = [(0, 0), (-0.25, -0.7), (0.0, -0.7), (-0.3, -1.6), (0.25, -0.55), (0.0, -0.55), (0.2, 0)]
    return "\\fill[yellow!80!orange] " + " -- ".join(f"({x + a * s:.3f},{y + b * s:.3f})" for a, b in pts) + " -- cycle;\n"


def maison(x, y, s=1.0):
    t = f"\\filldraw[fill=orange!15,draw=otInk!65,line width=0.6pt] ({x - 0.5 * s:.3f},{y:.3f}) rectangle ({x + 0.5 * s:.3f},{y + 0.7 * s:.3f});\n"
    t += f"\\filldraw[fill=red!50!brown!60,draw=otInk!65,line width=0.6pt] ({x - 0.62 * s:.3f},{y + 0.7 * s:.3f}) -- ({x:.3f},{y + 1.15 * s:.3f}) -- ({x + 0.62 * s:.3f},{y + 0.7 * s:.3f}) -- cycle;\n"
    t += f"\\fill[brown!55!black] ({x - 0.12 * s:.3f},{y:.3f}) rectangle ({x + 0.12 * s:.3f},{y + 0.38 * s:.3f});\n"
    return t


def bateau(x, y, s=1.0):
    t = f"\\filldraw[fill=red!60!black,draw=otInk!70,line width=0.6pt] ({x - 1.0 * s:.3f},{y + 0.3 * s:.3f}) -- ({x + 1.1 * s:.3f},{y + 0.3 * s:.3f}) -- ({x + 0.8 * s:.3f},{y - 0.2 * s:.3f}) -- ({x - 0.8 * s:.3f},{y - 0.2 * s:.3f}) -- cycle;\n"
    t += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x - 0.45 * s:.3f},{y + 0.3 * s:.3f}) rectangle ({x + 0.35 * s:.3f},{y + 0.75 * s:.3f});\n"
    t += f"\\fill[cyan!30] ({x - 0.32 * s:.3f},{y + 0.47 * s:.3f}) rectangle ({x - 0.1 * s:.3f},{y + 0.65 * s:.3f});\n\\fill[cyan!30] ({x + 0.02 * s:.3f},{y + 0.47 * s:.3f}) rectangle ({x + 0.24 * s:.3f},{y + 0.65 * s:.3f});\n"
    t += f"\\fill[otInk!80] ({x - 0.08 * s:.3f},{y - 0.27 * s:.3f}) rectangle ({x + 0.08 * s:.3f},{y - 0.2 * s:.3f});\n"
    return t


def poisson(x, y, s=0.3, col="otOrange!80", sens=1):
    X = lambda u: x + sens * s * u
    t = f"\\fill[{col}] ({X(-0.8):.3f},{y:.3f}) .. controls ({X(-0.3):.3f},{y + 0.55 * s:.3f}) and ({X(0.5):.3f},{y + 0.5 * s:.3f}) .. ({X(0.9):.3f},{y:.3f}) .. controls ({X(0.5):.3f},{y - 0.5 * s:.3f}) and ({X(-0.3):.3f},{y - 0.55 * s:.3f}) .. ({X(-0.8):.3f},{y:.3f}) -- cycle;\n"
    t += f"\\fill[{col}] ({X(-0.7):.3f},{y:.3f}) -- ({X(-1.2):.3f},{y + 0.35 * s:.3f}) -- ({X(-1.2):.3f},{y - 0.35 * s:.3f}) -- cycle;\n"
    t += f"\\fill[otInk] ({X(0.5):.3f},{y + 0.1 * s:.3f}) circle ({0.07 * s:.3f});\n"
    return t


def mer(x0, x1, y_surf, y_fond):
    t = f"\\fill[cyan!8] ({x0:.3f},{y_fond:.3f}) rectangle ({x1:.3f},{y_surf:.3f});\n"
    pts = [(x0 + (x1 - x0) * k / 40, y_surf + 0.05 * math.sin(k * 1.3)) for k in range(41)]
    t += "\\draw[blue!55,line width=0.8pt] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + ";\n"
    pf = [(x0 + (x1 - x0) * k / 30, y_fond + 0.08 * math.sin(k * 0.9) + 0.04 * math.cos(k * 2.1)) for k in range(31)]
    t += "\\fill[brown!25] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pf) + f" -- ({x1:.3f},{y_fond - 0.4:.3f}) -- ({x0:.3f},{y_fond - 0.4:.3f}) -- cycle;\n"
    return t


def dauphin(x, y, s=1.0):
    P = lambda pts: " .. ".join(f"({x + s * a:.3f},{y + s * b:.3f})" for a, b in pts)
    t = (f"\\fill[blue!25!otInk!45] ({x - 1.2 * s:.3f},{y:.3f}) .. controls ({x - 0.8 * s:.3f},{y + 0.35 * s:.3f}) and ({x + 0.3 * s:.3f},{y + 0.45 * s:.3f}) .. "
         f"({x + 0.9 * s:.3f},{y + 0.12 * s:.3f}) -- ({x + 1.35 * s:.3f},{y + 0.05 * s:.3f}) -- ({x + 0.95 * s:.3f},{y - 0.05 * s:.3f}) .. controls ({x + 0.3 * s:.3f},{y - 0.3 * s:.3f}) and ({x - 0.6 * s:.3f},{y - 0.25 * s:.3f}) .. ({x - 1.2 * s:.3f},{y:.3f}) -- cycle;\n")
    t += f"\\fill[blue!25!otInk!45] ({x - 1.1 * s:.3f},{y + 0.02 * s:.3f}) -- ({x - 1.55 * s:.3f},{y + 0.35 * s:.3f}) -- ({x - 1.45 * s:.3f},{y:.3f}) -- ({x - 1.55 * s:.3f},{y - 0.3 * s:.3f}) -- cycle;\n"
    t += f"\\fill[blue!25!otInk!45] ({x - 0.1 * s:.3f},{y + 0.33 * s:.3f}) -- ({x - 0.3 * s:.3f},{y + 0.7 * s:.3f}) -- ({x + 0.25 * s:.3f},{y + 0.36 * s:.3f}) -- cycle;\n"
    t += f"\\fill[otInk] ({x + 0.65 * s:.3f},{y + 0.1 * s:.3f}) circle ({0.04 * s:.3f});\n"
    return t


def baleine(x, y, s=1.0):
    t = (f"\\fill[blue!35!otInk!60] ({x - 1.6 * s:.3f},{y + 0.05 * s:.3f}) .. controls ({x - 0.9 * s:.3f},{y + 0.55 * s:.3f}) and ({x + 0.9 * s:.3f},{y + 0.65 * s:.3f}) .. "
         f"({x + 1.6 * s:.3f},{y + 0.2 * s:.3f}) .. controls ({x + 1.75 * s:.3f},{y - 0.05 * s:.3f}) and ({x + 1.5 * s:.3f},{y - 0.35 * s:.3f}) .. ({x + 1.0 * s:.3f},{y - 0.4 * s:.3f}) "
         f".. controls ({x:.3f},{y - 0.5 * s:.3f}) and ({x - 1.0 * s:.3f},{y - 0.3 * s:.3f}) .. ({x - 1.6 * s:.3f},{y + 0.05 * s:.3f}) -- cycle;\n")
    t += f"\\fill[blue!35!otInk!60] ({x - 1.5 * s:.3f},{y + 0.05 * s:.3f}) -- ({x - 2.1 * s:.3f},{y + 0.5 * s:.3f}) -- ({x - 1.95 * s:.3f},{y + 0.05 * s:.3f}) -- ({x - 2.1 * s:.3f},{y - 0.35 * s:.3f}) -- cycle;\n"
    t += f"\\fill[otInk] ({x + 1.15 * s:.3f},{y + 0.05 * s:.3f}) circle ({0.05 * s:.3f});\n"
    t += f"\\draw[blue!15!white,line width=0.6pt] ({x + 0.4 * s:.3f},{y - 0.3 * s:.3f}) -- ({x + 1.3 * s:.3f},{y - 0.25 * s:.3f});\n"
    return t


def voiture_arriere(x, y, s=1.0):
    """Arrière d'une voiture vue de profil (elle recule vers la gauche) : pare-chocs à gauche en x."""
    t = f"\\filldraw[fill=blue!40,draw=otInk!70,line width=0.7pt,rounded corners=4pt] ({x:.3f},{y + 0.3 * s:.3f}) -- ({x:.3f},{y + 0.95 * s:.3f}) -- ({x + 0.35 * s:.3f},{y + 1.5 * s:.3f}) -- ({x + 2.6 * s:.3f},{y + 1.5 * s:.3f}) -- ({x + 2.6 * s:.3f},{y + 0.3 * s:.3f}) -- cycle;\n"
    t += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.5pt] ({x + 0.45 * s:.3f},{y + 1.0 * s:.3f}) -- ({x + 0.62 * s:.3f},{y + 1.38 * s:.3f}) -- ({x + 1.5 * s:.3f},{y + 1.38 * s:.3f}) -- ({x + 1.5 * s:.3f},{y + 1.0 * s:.3f}) -- cycle;\n"
    t += f"\\filldraw[fill=otInk!80,draw=otInk] ({x + 0.85 * s:.3f},{y + 0.32 * s:.3f}) circle ({0.32 * s:.3f});\n\\fill[otInk!25] ({x + 0.85 * s:.3f},{y + 0.32 * s:.3f}) circle ({0.13 * s:.3f});\n"
    t += f"\\fill[otInk!80,rounded corners=1pt] ({x - 0.06 * s:.3f},{y + 0.35 * s:.3f}) rectangle ({x + 0.3 * s:.3f},{y + 0.55 * s:.3f});\n"
    t += f"\\fill[red!70] ({x + 0.02 * s:.3f},{y + 0.75 * s:.3f}) rectangle ({x + 0.1 * s:.3f},{y + 0.92 * s:.3f});\n"
    return t


# ====================================================================== cours 1 : production et propagation d'un son
def hp_c():
    s = haut_parleur(0.0, 0.0) + arcs(0.45, 0.0, 4, 0.35, 0.4, 36)
    s += personnage(4.0, -0.95, 1.9, haut="otNavy!50", sens=-1)
    s += lab(0.0, -0.85, "la membrane\\\\vibre", "legG", "north")
    s += lab(1.9, 1.15, "le son se propage dans l’air", "legB", "south")
    return s


FIGURES["c_propagation"] = tikz(hp_c())


# ====================================================================== cours 2 : la cloche à vide
FIGURES["c_vide"] = tikz(cloche(0.0, 0.0, vide=False), lab(0.0, -0.25, "air dans la cloche :\\\\on entend la sonnerie", "legB", "north"),
                         cloche(4.4, 0.0, vide=True), lab(4.4, -0.25, "vide dans la cloche :\\\\on n’entend plus rien", "legR", "north"),
                         lab(6.5, 0.3, "pompe", "legG", "south"))


# ====================================================================== cours 3 : la frise des fréquences
K_LOG = 1.25


def xlog(f):
    return math.log10(f) * K_LOG


def frise(points=(), ymin=-0.35, ymax=0.35):
    """Frise logarithmique ; points = (fréquence, nom) repérés par des numéros, légende sous la frise."""
    haut = ymax + (0.45 if points else 0.0)
    s = ""
    for f0, f1, col, nom in ((1, 20, "violet!10", "infrasons"), (20, 20000, "green!10", "sons audibles"), (20000, 1e6, "blue!10", "ultrasons")):
        s += f"\\fill[{col}] ({xlog(f0):.3f},{ymin:.3f}) rectangle ({xlog(f1):.3f},{haut:.3f});\n"
        s += lab((xlog(f0) + xlog(f1)) / 2, (ymin + ymax) / 2 + (0.07 if points else 0), nom, "leg", "center")
    s += f"\\draw[axe] (0,{ymin:.2f}) -- ({xlog(1e6) + 0.3:.3f},{ymin:.2f});\n"
    for k, txt in enumerate(("1 Hz", "10 Hz", "100 Hz", "1 kHz", "10 kHz", "100 kHz", "1 MHz")):
        xx = k * K_LOG
        s += f"\\draw[otInk!70,line width=0.5pt] ({xx:.3f},{ymin + 0.06:.2f}) -- ({xx:.3f},{ymin - 0.06:.2f});\n"
        s += lab(xx, ymin - 0.08, txt, "legP", "north")
    for f, txt in ((20, "20 Hz"), (20000, "20 kHz")):
        s += f"\\draw[red!70!black,line width=0.8pt,dashed] ({xlog(f):.3f},{ymin:.2f}) -- ({xlog(f):.3f},{haut + 0.2:.2f});\n"
        s += lab(xlog(f), haut + 0.2, txt, "legR", "south")
    legende = []
    for j, (f, nom) in enumerate(points):
        xx = xlog(f)
        s += f"\\fill[otNavy] ({xx - 0.08:.3f},{ymin + 0.14:.3f}) -- ({xx + 0.08:.3f},{ymin + 0.14:.3f}) -- ({xx:.3f},{ymin + 0.01:.3f}) -- cycle;\n"
        s += f"\\filldraw[fill=white,draw=otNavy,line width=0.6pt] ({xx:.3f},{haut - 0.18:.3f}) circle (0.14);\n"
        s += f"\\node[legP,text=otNavy] at ({xx:.3f},{haut - 0.18:.3f}) {{{j + 1}}};\n"
        legende.append(f"{j + 1} : {nom}")
    if legende:
        moitie = (len(legende) + 1) // 2
        s += lab(xlog(1e6) / 2, ymin - 0.55, " ; ".join(legende[:moitie]) + "\\\\" + " ; ".join(legende[moitie:]), "legN", "north")
    return s


FIGURES["c_frise"] = tikz(frise(), lab(xlog(20) + 0.1, -1.25, "graves", "legG", "west"), lab(xlog(20000) - 0.1, -1.25, "aigus", "legG", "east"),
                          f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=2mm]}}] ({xlog(20) + 1.3:.3f},-1.25) -- ({xlog(20000) - 1.1:.3f},-1.25);\n")


# ====================================================================== cours 4 : période et fréquence (oscillogramme)
T_C = 2.5          # ms


def oscillo(T, tmax=10, kx=0.55, ky=0.8, marque=True, nom=None, amp=1.0, x0=0.0, rang=1):
    s = f"\\begin{{scope}}[xshift={x0}cm]\n" + graphe(tmax, -1.2, 1.2, kx, ky, 1, "$t$ (ms)", "tension (V)")
    pts = [(k / 20, amp * math.sin(2 * math.pi * k / 20 / T)) for k in range(int(tmax * 20) + 1)]
    s += "\\draw[courbe] " + " -- ".join(f"({t * kx:.3f},{u * ky:.3f})" for t, u in pts) + ";\n"
    if marque:
        t1 = T / 4 + rang * T
        t2 = t1 + T
        yc = amp * ky + 0.25
        s += f"\\draw[rappel,dashed] ({t1 * kx:.3f},{amp * ky:.3f}) -- ({t1 * kx:.3f},{yc + 0.1:.3f}) ({t2 * kx:.3f},{amp * ky:.3f}) -- ({t2 * kx:.3f},{yc + 0.1:.3f});\n"
        s += f"\\draw[cote,red!70!black] ({t1 * kx:.3f},{yc:.3f}) -- ({t2 * kx:.3f},{yc:.3f});\n"
        s += lab((t1 + t2) / 2 * kx, yc + 0.05, f"$T = {fr(T)}$ ms", "legR", "south")
    if nom:
        s += lab(tmax * kx + 0.3, -1.2 * ky, nom, "legN", "south west")
    return s + "\\end{scope}\n"


FIGURES["c_oscillo"] = tikz(oscillo(T_C))


# ====================================================================== cours 5 : niveaux sonores
NIVEAUX_C = (("chuchotement", 30, "green!55"), ("conversation", 60, "green!55"), ("rue animée", 75, "yellow!75!orange"),
             ("concert", 105, "red!60"), ("avion", 130, "red!60"))
SEUIL_DANGER, SEUIL_DOULEUR = 85, 120


def decibels(items, k=0.03):
    s = barres(items, k, "dB", valeur_a_gauche=True)
    yb = -0.62 * (len(items) - 1) - 0.4
    s += f"\\draw[otOrange!85!black,line width=0.9pt,dashed] ({SEUIL_DANGER * k:.3f},0.45) -- ({SEUIL_DANGER * k:.3f},{yb:.3f});\n"
    s += lab(SEUIL_DANGER * k, 0.5, f"danger : ${SEUIL_DANGER}$ dB", "legP,text=otOrange!85!black", "south")
    s += f"\\draw[red!70!black,line width=0.9pt,dashed] ({SEUIL_DOULEUR * k:.3f},0.45) -- ({SEUIL_DOULEUR * k:.3f},{yb:.3f});\n"
    s += lab(SEUIL_DOULEUR * k, yb - 0.05, f"douleur : ${SEUIL_DOULEUR}$ dB", "legP,text=red!70!black", "north")
    return s


FIGURES["c_decibels"] = tikz(decibels(NIVEAUX_C))


# ====================================================================== cours 6 : l'écho et le sonar
PROF_C = 45.0


def sonar(prof_txt="", cor=False, poissons=False, prof=2.4):
    s = mer(-2.9, 3.2, 0.0, -prof) + bateau(0.0, 0.0, 1.0)
    s += f"\\draw[aller] (-0.15,-0.35) -- (-0.15,{-prof + 0.12:.3f});\n\\draw[retour] (0.15,{-prof + 0.12:.3f}) -- (0.15,-0.35);\n"
    s += lab(-0.3, -prof / 2, "émission", "legR", "east") + lab(0.3, -prof / 2, "écho", "legV", "west")
    if poissons:
        for dx, dy in ((1.6, -1.0), (2.1, -1.2), (1.8, -1.45), (2.4, -0.95)):
            s += poisson(dx, dy, 0.25)
    if prof_txt:
        s += f"\\draw[cote] (-2.55,0) -- (-2.55,{-prof:.3f});\n" + lab(-2.45, -prof * 0.72, prof_txt, "leg", "west")
    return s


FIGURES["c_echo"] = tikz(sonar(prof_txt="$d$"), lab(0.15, -2.95, "$d = \\dfrac{v \\times t}{2}$ : l’onde fait l’aller et le retour", "legN", "north"))


# ====================================================================== exercice 1 : comment naît un son ?
F1 = 440


def ex1(cor=False):
    s = guitare(0.0, 0.0) + corde(-0.3, 3.6, 0.0, 0.1 if cor else 0.0)
    s += diapason(5.0, -0.8) + lab(5.0, -0.95, f"diapason ${F1}$ Hz", "leg", "north")
    s += lab(1.6, -0.75, "guitare", "leg", "north")
    if cor:
        s += lab(1.6, 0.6, "la corde vibre", "legV", "south") + lab(5.75, 0.5, "les branches\\\\vibrent", "legV", "west")
    return tikz(s)


FIGURES["en1_vibrations"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : le son dans le vide
FIGURES["en2_cloche"] = tikz(cloche(0.0, 0.0, vide=False), lab(0.0, -0.25, "étape 1 : la cloche\\\\contient de l’air", "leg", "north"),
                             lab(2.1, 0.3, "pompe", "legG", "south"))
FIGURES["ex2_cor"] = FIGURES["c_vide"]


# ====================================================================== exercice 3 : classer des fréquences
SONS3 = ((15, "éléphant"), (120, "voix d’homme"), (440, "la du diapason"), (3500, "sifflet"), (50000, "chauve-souris"), (120000, "dauphin"))
FIGURES["en3_frise"] = tikz(frise())
FIGURES["ex3_cor"] = tikz(frise(points=SONS3))


# ====================================================================== exercice 4 : l'orage
T4 = 6.0


def orage(cor=False):
    s = nuage(-0.4, 2.3, 1.0) + eclair(0.25, 2.0, 1.25)
    s += f"\\fill[green!40!brown!35] (-1.0,-0.12) rectangle (6.8,0);\n"
    s += maison(3.2, 0.0, 0.9) + personnage(5.8, 0.0, 1.5, haut="otOrange!75", sens=-1)
    if cor:
        s += f"\\draw[cote] (0.0,-0.45) -- (5.8,-0.45);\n" + lab(2.9, -0.5, f"$d = {V_AIR} \\times {fr(T4, 0)} = {fr(V_AIR * T4, 0)}$ m", "legV", "north")
    else:
        s += lab(2.9, -0.25, f"tonnerre entendu ${fr(T4, 0)}$ s après l’éclair", "legN", "north")
    return tikz(s)


FIGURES["en4_orage"] = orage()
FIGURES["ex4_cor"] = orage(cor=True)


# ====================================================================== exercice 5 : deux oscillogrammes
T5 = (4.0, 1.0)        # ms


def ex5(cor=False):
    s = oscillo(T5[0], tmax=8, kx=0.7, ky=0.6, marque=True if cor else None, nom="son A", rang=0)
    s += "\\begin{scope}[yshift=-3.3cm]\n" + oscillo(T5[1], tmax=8, kx=0.7, ky=0.6, marque=True if cor else None, nom="son B") + "\\end{scope}\n"
    return tikz(s)


FIGURES["en5_oscillos"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 6 : le départ du 400 m
D6 = (3.0, 40.0)       # m : couloir 1 et couloir 8
SEUIL6 = 0.10          # s


def piste(cor=False):
    k = 0.16
    xs0 = -0.6
    s = f"\\fill[red!35!orange!30] (-0.5,0) rectangle (7.0,2.56);\n"
    for j in range(9):
        s += f"\\draw[white,line width=0.8pt] (-0.5,{0.32 * j:.3f}) -- (7.0,{0.32 * j:.3f});\n"
    s += personnage(-1.0, 0.0, 1.3, haut="otNavy!60", sens=1, bras=[(-0.7, 1.15)])
    s += f"\\fill[otInk] (-0.68,1.13) rectangle (-0.55,1.2);\n"
    xs = (xs0 + D6[0] * k, xs0 + D6[1] * k)
    for x, lane in zip(xs, (1, 8)):
        y = 0.16 + 0.32 * (lane - 1)
        s += f"\\filldraw[fill=white,draw=otInk,line width=0.6pt] ({x:.3f},{y:.3f}) circle (0.13);\n" + lab(x, y, f"{lane}", "legP", "center")
    s += f"\\draw[cote] ({xs0:.3f},-0.3) -- ({xs[1]:.3f},-0.3);\n" + lab((xs0 + xs[1]) / 2, -0.35, f"couloir 8 : ${fr(D6[1], 0)}$ m du starter", "leg", "north")
    s += lab(-0.5, 2.7, f"couloir 1 : ${fr(D6[0], 0)}$ m du starter", "leg", "south west")
    if cor:
        s += lab((xs0 + xs[1]) / 2, -0.85, f"durée du trajet du son :\\\\couloir 1 : ${fr(D6[0] / V_AIR, 3)}$ s ; couloir 8 : ${fr(D6[1] / V_AIR, 2)}$ s", "legV", "north")
    return tikz(s)


FIGURES["en6_depart"] = piste()
FIGURES["ex6_cor"] = piste(cor=True)


# ====================================================================== exercice 7 : niveaux sonores et protection
NIVEAUX7 = (("récréation", 80, "yellow!75!orange"), ("concert", 103, "red!60"), ("concert et casque", 78, "green!55"))
FIGURES["en7_decibels"] = tikz(decibels(NIVEAUX7[:2]))
FIGURES["ex7_cor"] = tikz(decibels(NIVEAUX7))


# ====================================================================== exercice 8 : le radar de recul
F8, T8, ALERTE8 = 40000, 0.0030, 0.30          # Hz, s, m


def radar(cor=False):
    k = 3.0                                     # cm par mètre
    d = V_AIR * T8 / 2
    s = f"\\fill[otInk!20] (-0.6,-0.1) rectangle ({d * k + 3.2:.3f},0);\n"
    s += f"\\fill[otInk!45] (-0.6,0) rectangle (-0.3,2.0);\n" + lab(-0.45, 2.05, "mur", "leg", "south")
    s += voiture_arriere(-0.3 + d * k, 0.0, 1.0)
    s += arcs(-0.3 + d * k - 0.05, 0.45, 3, 0.25, 0.3, 30, sens=-1)
    s += lab(-0.3 + d * k + 1.3, 1.75, f"capteur à ultrasons\\\\${fr(F8 / 1000, 0)}$ kHz", "legN", "south")
    if cor:
        s += f"\\draw[cote] (-0.3,-0.35) -- ({-0.3 + d * k:.3f},-0.35);\n" + lab(-0.3 + d * k / 2, -0.4, f"$d = {fr(d, 2)}$ m", "legV", "north")
    return tikz(s)


FIGURES["en8_radar"] = radar()
FIGURES["ex8_cor"] = radar(cor=True)


# ====================================================================== exercice 9 : le sonar du bateau de pêche
T9_BANC, T9_FOND = 0.040, 0.12                  # s


def ex9(cor=False):
    s = sonar(poissons=True, prof=2.4)
    if cor:
        s += f"\\draw[cote] (2.85,0) -- (2.85,-1.2);\n" + lab(2.95, -0.45, f"${fr(V_EAU * T9_BANC / 2, 0)}$ m", "legV", "west")
        s += f"\\draw[cote] (-2.55,0) -- (-2.55,-2.4);\n" + lab(-2.45, -1.75, f"${fr(V_EAU * T9_FOND / 2, 0)}$ m", "legV", "west")
    return tikz(s)


FIGURES["en9_sonar"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : l'écholocation du dauphin
F10, T10 = 100000, 0.020


def ex10(cor=False):
    s = f"\\fill[cyan!8] (-2.0,-1.1) rectangle (5.6,1.2);\n" + dauphin(0.0, 0.0, 1.0) + arcs(1.4, 0.05, 4, 0.25, 0.3, 30)
    s += poisson(4.6, 0.0, 0.35, sens=-1)
    if cor:
        s += f"\\draw[cote] (1.35,-0.75) -- (4.25,-0.75);\n" + lab(2.8, -0.8, f"$d = {fr(V_EAU * T10 / 2, 0)}$ m", "legV", "north")
    else:
        s += lab(2.8, -0.8, f"clics à ${fr(F10 / 1000, 0)}$ kHz", "legN", "north")
    return tikz(s)


FIGURES["en10_dauphin"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : le concert en plein air
D11, L11, P11, H11 = 170.0, 105, 10.0, 3.0      # m, dB, kW, h


def concert(cor=False):
    s = f"\\fill[green!40!brown!35] (-1.6,-0.12) rectangle (6.6,0);\n"
    s += f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.6pt] (-1.4,0) rectangle (1.4,0.5);\n"
    for xx in (-1.25, 0.95):
        s += f"\\filldraw[fill=otInk!65,draw=otInk,line width=0.5pt] ({xx:.2f},0.5) rectangle ({xx + 0.3:.2f},1.6);\n"
        for yy in (0.8, 1.25):
            s += f"\\fill[otInk!30] ({xx + 0.15:.2f},{yy:.2f}) circle (0.1);\n"
    s += f"\\filldraw[fill=cyan!25,draw=otInk!70,line width=0.6pt] (-0.7,1.9) rectangle (0.7,2.75);\n\\draw[otInk!70,line width=1pt] (0,1.9) -- (0,0.5);\n"
    s += lab(0.0, 2.8, "écran géant", "legG", "south")
    s += personnage(-0.3, 0.5, 0.9, haut="red!60") + personnage(0.35, 0.5, 0.9, haut="otNavy!60")
    s += personnage(6.0, 0.0, 1.4, haut="otOrange!75", sens=-1)
    s += f"\\draw[cote] (1.4,-0.4) -- (6.0,-0.4);\n" + lab(3.7, -0.45, f"${fr(D11, 0)}$ m", "leg", "north")
    if cor:
        s += lab(3.7, 1.9, f"le son arrive ${fr(D11 / V_AIR)}$ s\\\\après l’image", "legV", "south")
    return tikz(s)


FIGURES["en11_concert"] = concert()
FIGURES["ex11_cor"] = concert(cor=True)


# ====================================================================== exercice 12 : le chant de la baleine
F12, T12_EAU, M12 = 20, 20.0, 150000.0          # Hz, s, kg


def ex12(cor=False):
    s = mer(-2.3, 5.6, 0.0, -2.0)
    s += baleine(-0.3, -1.0, 0.8) + arcs(1.2, -0.9, 3, 0.3, 0.35, 28)
    s += bateau(4.8, 0.0, 0.7) + f"\\draw[otInk!70,line width=0.8pt] (4.8,-0.2) -- (4.8,-0.9);\n\\fill[otInk!80] (4.8,-0.95) circle (0.08);\n"
    s += lab(4.8, -1.08, "hydrophone", "legG", "north") + lab(-0.3, -1.45, "baleine bleue", "legG", "north")
    if cor:
        s += f"\\draw[cote] (1.6,-0.35) -- (4.7,-0.35);\n" + lab(3.15, -0.4, f"$d = {fr(V_EAU * T12_EAU / 1000, 0)}$ km", "legV", "north")
    return tikz(s)


FIGURES["en12_baleine"] = ex12()
FIGURES["ex12_cor"] = ex12(cor=True)
