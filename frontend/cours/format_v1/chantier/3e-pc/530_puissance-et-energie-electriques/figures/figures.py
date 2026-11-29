# -*- coding: utf-8 -*-
"""Figures de la notion « Puissance et énergie électriques » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : toutes les valeurs affichées sont recalculées ici (I = P / U, E = P × t, conversions Wh ↔ kWh ↔ J) et relues
par verif_530.py ; barres et droites à l'échelle ; forces du drone tracées depuis le centre de gravité G, à l'échelle
1 cm pour 5 N ; les schémas d'énoncé ne portent jamais la réponse.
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
  force/.style={line width=1.4pt,-{Stealth[length=2.6mm,width=2.2mm]}},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.85cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
}
"""

FIGURES = {}
PRIX = 0.20                     # €/kWh (prix fixé dans les énoncés)


def fr(x, nd=1):
    s = f"{x:,.{nd}f}".replace(",", " ").replace(".", "{,}")
    return s.replace(" ", "\\,")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def graphe(xmax, ymax, kx, ky, xpas, ypas, xlab, ylab, fx=None, fy=None):
    L, H = xmax * kx, ymax * ky
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,0) -- (0,{H + 0.35:.2f});\n"
    n = 0
    while n * xpas <= xmax + 1e-9:
        v = n * xpas
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * kx:.3f},0.06) -- ({v * kx:.3f},-0.06);\n\\node[leg,anchor=north] at ({v * kx:.3f},-0.08) {{${(fx or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    n = 1
    while n * ypas <= ymax + 1e-9:
        v = n * ypas
        s += f"\\draw[otInk!70,line width=0.5pt] (0.06,{v * ky:.3f}) -- (-0.06,{v * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{v * ky:.3f}) {{${(fy or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south] at (0,{H + 0.4:.2f}) {{{ylab}}};\n"
    return s


def virg(nd):
    return lambda z: "0" if abs(z) < 1e-12 else f"{z:.{nd}f}".replace(".", "{,}")


def barres(items, k, unite, nd=0, h=0.36, pas=0.7, st_val="leg"):
    """Barres horizontales : items = (nom, valeur, couleur) ; nom à gauche, valeur à droite de la barre."""
    s = ""
    for j, (nom, v, col) in enumerate(items):
        y = -pas * j
        s += lab(-0.12, y, nom, "leg", "east")
        s += f"\\fill[{col}] (0,{y - h / 2:.3f}) rectangle ({max(v * k, 0.04):.3f},{y + h / 2:.3f});\n"
        s += lab(max(v * k, 0.04) + 0.1, y, f"${fr(v, nd)}$ {unite}", st_val, "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,{0.4:.2f}) -- (0,{-pas * (len(items) - 1) - 0.4:.2f});\n"
    return s


def plaque_sig(x, y, lignes, w=2.4):
    hh = 0.36 * len(lignes) + 0.2
    s = f"\\filldraw[fill=otInk!5,draw=otInk!60,line width=0.6pt,rounded corners=2pt] ({x - w / 2:.3f},{y - hh / 2:.3f}) rectangle ({x + w / 2:.3f},{y + hh / 2:.3f});\n"
    for j, l in enumerate(lignes):
        s += f"\\node[legP] at ({x:.3f},{y + hh / 2 - 0.28 - 0.36 * j:.3f}) {{{l}}};\n"
    return s


# ====================================================================== dessins d'objets
def bouilloire(x, y, s=1.0):
    P = lambda pts: " -- ".join(f"({x + s * a:.3f},{y + s * b:.3f})" for a, b in pts)
    t = f"\\fill[otInk!75,rounded corners=1pt] {P([(-0.72, -0.14), (0.72, -0.14), (0.72, 0.0), (-0.72, 0.0)])} -- cycle;\n"
    t += f"\\draw[otInk!70,line width={3 * s:.1f}pt,line cap=round,rounded corners=6pt] {P([(0.48, 1.15), (0.95, 1.05), (0.98, 0.45), (0.56, 0.3)])};\n"
    t += f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.7pt,rounded corners=3pt] {P([(-0.6, 0.02), (0.6, 0.02), (0.46, 1.32), (-0.46, 1.32)])} -- cycle;\n"
    t += f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.7pt] {P([(-0.53, 1.0), (-0.88, 1.28), (-0.82, 1.34), (-0.5, 1.2)])} -- cycle;\n"
    t += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] ({x:.3f},{y + s * 1.36:.3f}) ellipse ({0.42 * s:.3f} and {0.08 * s:.3f});\n"
    t += f"\\filldraw[fill=cyan!20,draw=otInk!50,line width=0.4pt,rounded corners=1pt] {P([(-0.38, 0.25), (-0.28, 0.25), (-0.24, 1.0), (-0.32, 1.0)])} -- cycle;\n"
    return t


def seche_cheveux(x, y, s=1.0):
    P = lambda pts: " -- ".join(f"({x + s * a:.3f},{y + s * b:.3f})" for a, b in pts)
    t = f"\\draw[otInk!70,line width=1pt] ({x + s * 0.35:.3f},{y:.3f}) .. controls ({x + s * 0.3:.3f},{y - s * 0.4:.3f}) and ({x - s * 0.4:.3f},{y - s * 0.2:.3f}) .. ({x - s * 0.7:.3f},{y - s * 0.45:.3f});\n"
    t += f"\\filldraw[fill=violet!45,draw=otInk!70,line width=0.7pt,rounded corners=3pt] {P([(0.15, 0.0), (0.55, 0.0), (0.75, 1.05), (0.3, 1.05)])} -- cycle;\n"
    t += f"\\filldraw[fill=violet!45,draw=otInk!70,line width=0.7pt,rounded corners=6pt] {P([(-0.2, 0.95), (1.5, 0.95), (1.5, 1.6), (-0.2, 1.6)])} -- cycle;\n"
    t += f"\\filldraw[fill=violet!25,draw=otInk!70,line width=0.7pt] {P([(1.5, 1.0), (2.0, 1.12), (2.0, 1.43), (1.5, 1.55)])} -- cycle;\n"
    t += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - s * 0.2:.3f},{y + s * 1.275:.3f}) ellipse ({0.12 * s:.3f} and {0.32 * s:.3f});\n"
    for k in range(3):
        yy = 1.18 + 0.1 * k
        t += f"\\draw[otOrange!80,line width=0.8pt,line cap=round] ({x + s * 2.12:.3f},{y + s * yy:.3f}) -- ({x + s * 2.5:.3f},{y + s * yy:.3f});\n"
    return t


def compteur(x, y, affichage):
    t = f"\\filldraw[fill=lime!35!yellow!25,draw=otInk!60,line width=0.7pt,rounded corners=5pt] ({x - 1.05:.3f},{y - 1.1:.3f}) rectangle ({x + 1.05:.3f},{y + 1.1:.3f});\n"
    t += f"\\filldraw[fill=green!8,draw=otInk!60,line width=0.6pt,rounded corners=2pt] ({x - 0.92:.3f},{y + 0.22:.3f}) rectangle ({x + 0.92:.3f},{y + 0.88:.3f});\n"
    t += f"\\node[legP,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({x:.3f},{y + 0.55:.3f}) {{{affichage}}};\n"
    t += f"\\filldraw[fill=otInk!25,draw=otInk!60] ({x:.3f},{y - 0.15:.3f}) circle (0.1);\n"
    t += f"\\fill[otInk!50,rounded corners=1pt] ({x - 0.6:.3f},{y - 0.9:.3f}) rectangle ({x + 0.6:.3f},{y - 0.6:.3f});\n"
    return t


def ampoule_inc(x, y, s=1.0, glow=False):
    t = ""
    if glow:
        t += f"\\fill[yellow!50,opacity=0.35] ({x:.3f},{y + s * 1.0:.3f}) circle ({0.78 * s:.3f});\n"
    t += f"\\filldraw[fill=yellow!12,draw=otInk!65,line width=0.7pt] ({x - s * 0.22:.3f},{y + s * 0.45:.3f}) .. controls ({x - s * 0.25:.3f},{y + s * 0.62:.3f}) and ({x - s * 0.55:.3f},{y + s * 0.75:.3f}) .. ({x - s * 0.55:.3f},{y + s * 1.05:.3f}) arc[start angle=180,end angle=0,radius={0.55 * s:.3f}] .. controls ({x + s * 0.55:.3f},{y + s * 0.75:.3f}) and ({x + s * 0.25:.3f},{y + s * 0.62:.3f}) .. ({x + s * 0.22:.3f},{y + s * 0.45:.3f}) -- cycle;\n"
    t += f"\\draw[otInk!55,line width=0.5pt] ({x - s * 0.08:.3f},{y + s * 0.5:.3f}) -- ({x - s * 0.15:.3f},{y + s * 1.0:.3f}) ({x + s * 0.08:.3f},{y + s * 0.5:.3f}) -- ({x + s * 0.15:.3f},{y + s * 1.0:.3f});\n"
    t += f"\\draw[otOrange!85!black,line width=0.8pt] ({x - s * 0.15:.3f},{y + s * 1.0:.3f}) -- ({x - s * 0.08:.3f},{y + s * 1.08:.3f}) -- ({x:.3f},{y + s * 1.0:.3f}) -- ({x + s * 0.08:.3f},{y + s * 1.08:.3f}) -- ({x + s * 0.15:.3f},{y + s * 1.0:.3f});\n"
    t += culot(x, y, s)
    return t


def culot(x, y, s=1.0):
    t = f"\\filldraw[fill=otInk!30,draw=otInk!65,line width=0.6pt] ({x - s * 0.22:.3f},{y + s * 0.08:.3f}) rectangle ({x + s * 0.22:.3f},{y + s * 0.45:.3f});\n"
    for k in range(3):
        yy = 0.15 + 0.1 * k
        t += f"\\draw[otInk!60,line width=0.5pt] ({x - s * 0.22:.3f},{y + s * yy:.3f}) -- ({x + s * 0.22:.3f},{y + s * (yy + 0.05):.3f});\n"
    t += f"\\fill[otInk!70] ({x - s * 0.08:.3f},{y:.3f}) rectangle ({x + s * 0.08:.3f},{y + s * 0.08:.3f});\n"
    return t


def ampoule_led(x, y, s=1.0, glow=False):
    t = ""
    if glow:
        t += f"\\fill[yellow!50,opacity=0.35] ({x:.3f},{y + s * 1.0:.3f}) circle ({0.78 * s:.3f});\n"
    t += f"\\filldraw[fill=white,draw=otInk!65,line width=0.7pt] ({x - s * 0.5:.3f},{y + s * 0.95:.3f}) arc[start angle=180,end angle=0,radius={0.5 * s:.3f}] -- cycle;\n"
    t += f"\\filldraw[fill=otInk!8,draw=otInk!65,line width=0.7pt] ({x - s * 0.5:.3f},{y + s * 0.95:.3f}) -- ({x + s * 0.5:.3f},{y + s * 0.95:.3f}) -- ({x + s * 0.24:.3f},{y + s * 0.45:.3f}) -- ({x - s * 0.24:.3f},{y + s * 0.45:.3f}) -- cycle;\n"
    for k in range(3):
        yy = 0.6 + 0.11 * k
        t += f"\\draw[otInk!35,line width=0.5pt] ({x - s * (0.3 + 0.12 * k):.3f},{y + s * yy:.3f}) -- ({x + s * (0.3 + 0.12 * k):.3f},{y + s * yy:.3f});\n"
    t += culot(x, y, s)
    return t


def disjoncteur(x, y, calibre, coupe=False):
    t = f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt,rounded corners=1pt] ({x - 0.25:.3f},{y - 0.55:.3f}) rectangle ({x + 0.25:.3f},{y + 0.55:.3f});\n"
    t += f"\\filldraw[fill=otInk!15,draw=otInk!50,line width=0.4pt] ({x - 0.13:.3f},{y - 0.22:.3f}) rectangle ({x + 0.13:.3f},{y + 0.22:.3f});\n"
    yl = -0.12 if coupe else 0.12
    t += f"\\fill[{'red!70!black' if coupe else 'otInk!85'},rounded corners=1pt] ({x - 0.1:.3f},{y + yl - 0.08:.3f}) rectangle ({x + 0.1:.3f},{y + yl + 0.08:.3f});\n"
    t += lab(x, y - 0.6, f"${calibre}$ A", "legP", "north")
    return t


def cuiseur(x, y):
    t = f"\\filldraw[fill=otInk!8,draw=otInk!65,line width=0.7pt,rounded corners=8pt] ({x - 0.65:.3f},{y:.3f}) rectangle ({x + 0.65:.3f},{y + 0.85:.3f});\n"
    t += f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.7pt] ({x - 0.6:.3f},{y + 0.85:.3f}) arc[start angle=180,end angle=0,x radius=0.6,y radius=0.3] -- cycle;\n"
    t += f"\\fill[otInk!60] ({x - 0.1:.3f},{y + 1.13:.3f}) rectangle ({x + 0.1:.3f},{y + 1.2:.3f});\n"
    t += f"\\filldraw[fill=green!40,draw=otInk!50,line width=0.4pt] ({x:.3f},{y + 0.4:.3f}) circle (0.08);\n"
    return t


def micro_ondes(x, y):
    t = f"\\filldraw[fill=otInk!10,draw=otInk!65,line width=0.7pt,rounded corners=3pt] ({x - 0.95:.3f},{y:.3f}) rectangle ({x + 0.95:.3f},{y + 1.1:.3f});\n"
    t += f"\\filldraw[fill=otInk!60,draw=otInk!70,line width=0.5pt,rounded corners=2pt] ({x - 0.82:.3f},{y + 0.14:.3f}) rectangle ({x + 0.35:.3f},{y + 0.96:.3f});\n"
    for k in range(3):
        t += f"\\fill[otInk!50] ({x + 0.65:.3f},{y + 0.3 + 0.22 * k:.3f}) circle (0.06);\n"
    return t


def console(x, y):
    t = f"\\filldraw[fill=red!55,draw=otInk!70,line width=0.7pt,rounded corners=10pt] ({x - 1.7:.3f},{y - 0.75:.3f}) rectangle ({x + 1.7:.3f},{y + 0.75:.3f});\n"
    t += f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.5pt,rounded corners=2pt] ({x - 0.95:.3f},{y - 0.55:.3f}) rectangle ({x + 0.95:.3f},{y + 0.55:.3f});\n"
    t += f"\\fill[cyan!30] ({x - 0.85:.3f},{y - 0.45:.3f}) rectangle ({x + 0.85:.3f},{y + 0.45:.3f});\n"
    t += f"\\fill[otInk!80] ({x - 1.4:.3f},{y - 0.07:.3f}) rectangle ({x - 1.12:.3f},{y + 0.07:.3f});\n\\fill[otInk!80] ({x - 1.33:.3f},{y - 0.14:.3f}) rectangle ({x - 1.19:.3f},{y + 0.14:.3f});\n"
    for dx, dy in ((1.25, 0.12), (1.45, -0.05), (1.25, -0.22)):
        t += f"\\fill[otInk!80] ({x + dx:.3f},{y + dy:.3f}) circle (0.07);\n"
    return t


def batterie12(x, y):
    t = f"\\filldraw[fill=otInk!75,draw=otInk,line width=0.7pt,rounded corners=3pt] ({x - 1.0:.3f},{y:.3f}) rectangle ({x + 1.0:.3f},{y + 1.2:.3f});\n"
    t += f"\\fill[red!70!black] ({x - 0.75:.3f},{y + 1.2:.3f}) rectangle ({x - 0.45:.3f},{y + 1.38:.3f});\n\\fill[otInk] ({x + 0.45:.3f},{y + 1.2:.3f}) rectangle ({x + 0.75:.3f},{y + 1.38:.3f});\n"
    t += f"\\node[legR] at ({x - 0.6:.3f},{y + 1.62:.3f}) {{$+$}};\n\\node[legB] at ({x + 0.6:.3f},{y + 1.62:.3f}) {{$-$}};\n"
    return t


def frigo(x, y):
    t = f"\\filldraw[fill=white,draw=otInk!65,line width=0.7pt,rounded corners=2pt] ({x - 0.45:.3f},{y:.3f}) rectangle ({x + 0.45:.3f},{y + 1.5:.3f});\n"
    t += f"\\draw[otInk!65,line width=0.6pt] ({x - 0.45:.3f},{y + 1.05:.3f}) -- ({x + 0.45:.3f},{y + 1.05:.3f});\n"
    t += f"\\draw[otInk!65,line width=1.2pt,line cap=round] ({x + 0.3:.3f},{y + 1.15:.3f}) -- ({x + 0.3:.3f},{y + 1.35:.3f}) ({x + 0.3:.3f},{y + 0.65:.3f}) -- ({x + 0.3:.3f},{y + 0.9:.3f});\n"
    return t


def plaque_cuisson(x, y, induction=True):
    t = f"\\filldraw[fill=otInk!85,draw=otInk,line width=0.6pt,rounded corners=4pt] ({x - 1.0:.3f},{y:.3f}) rectangle ({x + 1.0:.3f},{y + 1.4:.3f});\n"
    if induction:
        t += f"\\draw[white!80!otInk,line width=0.6pt] ({x:.3f},{y + 0.7:.3f}) circle (0.5);\n"
    else:
        for r in (0.15, 0.27, 0.39, 0.5):
            t += f"\\draw[red!70!orange,line width=1.2pt] ({x:.3f},{y + 0.7:.3f}) circle ({r});\n"
    return t


def panneau_solaire(x, y):
    t = f"\\draw[otInk!60,line width=1.2pt] ({x:.3f},{y:.3f}) -- ({x:.3f},{y + 0.9:.3f});\n"
    A, B, C, D = (x - 1.1, y + 0.7), (x + 1.1, y + 0.7), (x + 0.8, y + 1.6), (x - 1.4, y + 1.6)
    t += f"\\filldraw[fill=blue!55!black,draw=otInk!70,line width=0.6pt] ({A[0]:.3f},{A[1]:.3f}) -- ({B[0]:.3f},{B[1]:.3f}) -- ({C[0]:.3f},{C[1]:.3f}) -- ({D[0]:.3f},{D[1]:.3f}) -- cycle;\n"
    for k in range(1, 4):
        f_ = k / 4
        t += f"\\draw[cyan!40,line width=0.4pt] ({A[0] + (B[0] - A[0]) * f_:.3f},{A[1]:.3f}) -- ({D[0] + (C[0] - D[0]) * f_:.3f},{D[1]:.3f});\n"
    t += f"\\draw[cyan!40,line width=0.4pt] ({(A[0] + D[0]) / 2:.3f},{(A[1] + D[1]) / 2:.3f}) -- ({(B[0] + C[0]) / 2:.3f},{(B[1] + C[1]) / 2:.3f});\n"
    return t


def velo_simple(x, y, s=1.0):
    t = ""
    for u in (0.0, 1.5):
        t += f"\\draw[otInk!80,line width=1.4pt] ({x + s * u:.3f},{y + s * 0.38:.3f}) circle ({0.38 * s:.3f});\n"
    pts = [(0.0, 0.38), (0.65, 0.38), (1.2, 0.95), (0.5, 0.95), (0.0, 0.38)]
    t += "\\draw[teal!70!black,line width=1.8pt,line join=round] " + " -- ".join(f"({x + s * a:.3f},{y + s * b:.3f})" for a, b in pts) + ";\n"
    t += f"\\draw[teal!70!black,line width=1.8pt] ({x + s * 0.65:.3f},{y + s * 0.38:.3f}) -- ({x + s * 0.45:.3f},{y + s * 1.1:.3f}) ({x + s * 1.5:.3f},{y + s * 0.38:.3f}) -- ({x + s * 1.25:.3f},{y + s * 1.15:.3f});\n"
    t += f"\\fill[black] ({x + s * 0.32:.3f},{y + s * 1.08:.3f}) rectangle ({x + s * 0.58:.3f},{y + s * 1.15:.3f});\n"
    t += f"\\fill[otInk!70,rounded corners=1pt] ({x + s * 0.62:.3f},{y + s * 0.7:.3f}) rectangle ({x + s * 0.95:.3f},{y + s * 0.85:.3f});\n"
    return t


def radiateur(x, y):
    t = f"\\filldraw[fill=white,draw=otInk!65,line width=0.7pt,rounded corners=3pt] ({x - 1.3:.3f},{y + 0.15:.3f}) rectangle ({x + 1.3:.3f},{y + 1.35:.3f});\n"
    for k in range(1, 9):
        xx = x - 1.3 + 0.289 * k
        t += f"\\draw[otInk!35,line width=0.6pt] ({xx:.3f},{y + 0.3:.3f}) -- ({xx:.3f},{y + 1.2:.3f});\n"
    t += f"\\fill[otInk!60] ({x - 1.1:.3f},{y:.3f}) rectangle ({x - 0.95:.3f},{y + 0.15:.3f});\n\\fill[otInk!60] ({x + 0.95:.3f},{y:.3f}) rectangle ({x + 1.1:.3f},{y + 0.15:.3f});\n"
    return t


def drone(x, y, s=1.0):
    t = ""
    for sg in (-1, 1):
        t += f"\\draw[otInk!80,line width=2pt] ({x + sg * s * 0.4:.3f},{y + s * 0.1:.3f}) -- ({x + sg * s * 1.2:.3f},{y + s * 0.2:.3f});\n"
        t += f"\\fill[otInk!70] ({x + sg * s * 1.12:.3f},{y + s * 0.18:.3f}) rectangle ({x + sg * s * 1.28:.3f},{y + s * 0.38:.3f});\n"
        t += f"\\fill[otInk!40,opacity=0.8] ({x + sg * s * 1.2:.3f},{y + s * 0.42:.3f}) ellipse ({0.55 * s:.3f} and {0.05 * s:.3f});\n"
        t += f"\\draw[otInk!70,line width=1pt] ({x + sg * s * 0.35:.3f},{y - s * 0.12:.3f}) -- ({x + sg * s * 0.55:.3f},{y - s * 0.45:.3f}) -- ({x + sg * s * 0.75:.3f},{y - s * 0.45:.3f});\n"
    t += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt,rounded corners=4pt] ({x - s * 0.45:.3f},{y - s * 0.12:.3f}) rectangle ({x + s * 0.45:.3f},{y + s * 0.25:.3f});\n"
    t += f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.5pt] ({x:.3f},{y - s * 0.22:.3f}) circle ({0.1 * s:.3f});\n"
    return t


# ====================================================================== cours 1 : la plaque signalétique
P_BOUIL = 2200
FIGURES["c_plaque"] = tikz(
    bouilloire(0.0, 0.0, 1.2),
    plaque_sig(2.75, 0.8, ["$230$ V $\\sim$ $50$ Hz", f"${fr(P_BOUIL, 0)}$ W"], w=2.0),
    "\\draw[rappel] (3.75,0.98) -- (4.15,1.35);\n", lab(4.2, 1.35, "tension nominale", "legB", "west"),
    "\\draw[rappel] (3.75,0.62) -- (4.15,0.25);\n", lab(4.2, 0.25, "puissance nominale", "legR", "west"),
    lab(0.0, -0.3, "bouilloire", "legG", "north"))


# ====================================================================== cours 2 : puissances usuelles
PUISSANCES_C = (("lampe à DEL", 8, "yellow!70!orange"), ("ordinateur", 60, "blue!50"), ("téléviseur", 100, "blue!50"),
                ("aspirateur", 800, "otOrange"), ("bouilloire", 2200, "red!60"), ("four", 3000, "red!60"))
FIGURES["c_puissances"] = tikz(barres(PUISSANCES_C, 0.0017, "W"))


# ====================================================================== cours 3 : énergie et durée de fonctionnement
def energie_c():
    kx, ky = 0.5, 4.0
    s = graphe(10, 0.7, kx, ky, 1, 0.1, "$t$ (h)", "$E$ (kWh)", fy=virg(1))
    for P, nom, col in ((60, "ampoule de $60$ W", "red!70!black"), (8, "lampe à DEL\\\\de $8$ W", "otGreenDark")):
        e = P * 10 / 1000
        s += f"\\draw[{col},line width=1.2pt] (0,0) -- ({10 * kx:.3f},{e * ky:.3f});\n"
        tt = 8 if P == 60 else 10
        s += lab(tt * kx, P * tt / 1000 * ky + 0.12, nom, "legR" if P == 60 else "legV", "south east")
    return s


FIGURES["c_energie"] = tikz(energie_c())


# ====================================================================== cours 4 : le compteur électrique
FIGURES["c_compteur"] = tikz(compteur(0.0, 0.0, "$04\\,512$ kWh"), lab(1.25, 0.55, "énergie consommée\\\\depuis la pose", "legN", "west"),
                             lab(0.0, -1.2, "compteur électrique", "legG", "north"))


# ====================================================================== cours 5 : le tableau électrique
TABLEAU_C = ((16, "prises"), (10, "éclairage"), (20, "lave-linge"), (32, "plaques"))


def tableau(circuits, coupe=None, x0=0.0, pas=1.5):
    s = f"\\filldraw[fill=otInk!6,draw=otInk!60,line width=0.7pt,rounded corners=4pt] ({x0 - 0.6:.2f},-0.95) rectangle ({x0 + pas * (len(circuits) - 1) + 0.6:.2f},0.95);\n"
    for k, (cal, nom) in enumerate(circuits):
        x = x0 + pas * k
        s += disjoncteur(x, 0.15, cal, coupe == k)
        s += lab(x, -1.05, nom, "legP,text=otMuted", "north")
    return s


FIGURES["c_tableau"] = tikz(tableau(TABLEAU_C, pas=1.75), lab(2.6, 1.05, "tableau électrique : un disjoncteur par circuit", "legN", "south"))


# ====================================================================== exercice 1 : le sèche-cheveux
P1, U1, T1_MIN = 1800, 230, 10


def ex1(cor=False):
    s = seche_cheveux(0.0, 0.0, 1.0)
    s += plaque_sig(4.2, 0.9, ["$230$ V $\\sim$ $50$ Hz", f"${fr(P1, 0)}$ W"], w=2.0)
    if cor:
        s += lab(4.2, 0.15, f"$I = {fr(P1, 0)} \\div 230 \\approx {fr(P1 / U1)}$ A", "legV", "north")
        s += lab(4.2, -0.35, f"en ${T1_MIN}$ min : $E = {fr(P1 / 1000 * T1_MIN / 60, 2)}$ kWh", "legV", "north")
    return tikz(s)


FIGURES["en1_seche"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : puissance ou énergie ?
P2 = 3000


def ex2(cor=False):
    s = plaque_sig(0.0, 0.8, ["four", "$230$ V $\\sim$ $50$ Hz", f"${fr(P2, 0)}$ W"], w=2.0)
    s += lab(0.0, 1.5, "A", "legN", "south")
    s += compteur(3.6, 0.6, "$04\\,512$ kWh") + lab(3.6, 1.75, "B", "legN", "south")
    if cor:
        s += lab(0.0, -0.05, "puissance (W)", "legV", "north") + lab(3.6, -0.55, "énergie (kWh)", "legV", "north")
    return tikz(s)


FIGURES["en2_unites"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : l'ancienne ampoule et la lampe à DEL
P3_INC, P3_LED, H3, J3 = 60, 8, 5, 365


def ex3_en():
    s = ampoule_inc(0.0, 0.0, 1.2, glow=True) + lab(0.0, -0.1, "ampoule à incandescence\\\\$60$ W", "leg", "north")
    s += ampoule_led(4.0, 0.0, 1.2, glow=True) + lab(4.0, -0.1, "lampe à DEL\\\\$8$ W", "leg", "north")
    s += lab(2.0, 2.15, "même lumière émise", "legG", "south")
    return s


FIGURES["en3_lampes"] = tikz(ex3_en())
E3 = (("incandescence", P3_INC * H3 * J3 / 1000, "red!60"), ("DEL", P3_LED * H3 * J3 / 1000, "otGreenDark!70"))
FIGURES["ex3_cor"] = tikz(barres(E3, 0.038, "kWh", nd=1, pas=0.8), lab(2.0, 0.6, "énergie consommée en un an ($5$ h par jour)", "legN", "south"))


# ====================================================================== exercice 4 : trois appareils sur le même circuit
U4, CAL4 = 230, 16
APP4 = (("bouilloire", 2200), ("cuiseur à riz", 700), ("micro-ondes", 1200))


def ex4(cor=False):
    s = bouilloire(0.0, 0.0, 0.9) + cuiseur(2.4, 0.0) + micro_ondes(5.0, 0.0)
    for x, (nom, P) in zip((0.0, 2.4, 5.0), APP4):
        txt = f"{nom}\\\\${fr(P, 0)}$ W" + (f"\\\\\\textcolor{{otGreenDark}}{{${fr(P / U4)}$ A}}" if cor else "")
        s += lab(x, -0.25, txt, "leg", "north")
    s += f"\\draw[otInk!70,line width=1pt] (-0.9,2.15) -- (6.0,2.15);\n"
    for x in (0.0, 2.4, 5.0):
        s += f"\\draw[otInk!70,line width=1pt] ({x:.2f},2.15) -- ({x:.2f},1.75);\n\\fill[otInk] ({x:.2f},2.15) circle (0.05);\n"
        s += f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt,rounded corners=1pt] ({x - 0.2:.2f},1.47) rectangle ({x + 0.2:.2f},1.75);\n\\fill[otInk!70] ({x - 0.07:.2f},1.61) circle (0.03) ({x + 0.07:.2f},1.61) circle (0.03);\n"
    s += disjoncteur(-1.5, 2.15, CAL4, coupe=cor) + f"\\draw[otInk!70,line width=1pt] (-1.25,2.15) -- (-0.9,2.15);\n"
    if cor:
        tot = sum(P for _, P in APP4) / U4
        s += lab(-1.5, 2.8, f"$I \\approx {fr(tot)}$ A $> {CAL4}$ A : le disjoncteur coupe", "legR", "south west")
    return tikz(s)


FIGURES["en4_cuisine"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : la console portable
E5, P5, P5_VEILLE, P5_CHARGE = 16.0, 6.4, 0.2, 18.0      # Wh, W, W, W


def ex5_en():
    return console(0.0, 0.0) + lab(0.0, -0.95, f"batterie : ${fr(E5, 0)}$ Wh", "leg", "north")


FIGURES["en5_console"] = tikz(ex5_en())


def ex5_cor():
    kx, ky = 1.6, 0.18
    s = graphe(3, 16, kx, ky, 0.5, 4, "$t$ (h)", "$E$ restante (Wh)", fx=virg(1))
    t_fin = E5 / P5
    s += f"\\draw[courbe] (0,{E5 * ky:.3f}) -- ({t_fin * kx:.3f},0);\n\\fill[red!70!black] ({t_fin * kx:.3f},0) circle (0.06);\n"
    s += f"\\draw[rappel] ({t_fin * kx:.3f},0.08) -- ({t_fin * kx + 0.15:.3f},0.9);\n"
    s += lab(t_fin * kx + 0.15, 0.9, f"batterie vide : ${fr(t_fin)}$ h", "legR", "south west")
    return s


FIGURES["ex5_cor"] = tikz(ex5_cor())


# ====================================================================== exercice 6 : le bilan d'une journée
APP6 = (("box internet", 10, 24, "blue!50"), ("réfrigérateur", 100, 8, "blue!50"), ("téléviseur", 80, 3, "blue!50"), ("$5$ lampes à DEL", 40, 5, "yellow!70!orange"))
FIGURES["en6_puissances"] = tikz(barres([(n, P, c) for n, P, _, c in APP6], 0.04, "W"), lab(2.0, 0.55, "puissance de chaque appareil", "legN", "south"))
FIGURES["ex6_cor"] = tikz(barres([(n, P * t, "otGreenDark!70") for n, P, t, _ in APP6], 0.0045, "Wh"), lab(2.0, 0.55, "énergie consommée en une journée", "legN", "south"))


# ====================================================================== exercice 7 : la batterie du camping-car
U7, E7, P7_LAMPE, P7_FRIGO = 12.0, 1200.0, 6.0, 60.0


def ex7(cor=False):
    s = batterie12(0.0, 0.0) + lab(0.0, -0.1, f"batterie ${fr(U7, 0)}$ V\\\\${fr(E7, 0)}$ Wh", "leg", "north")
    s += ampoule_led(3.0, 0.0, 0.9) + lab(3.0, -0.1, f"lampe\\\\${fr(P7_LAMPE, 0)}$ W", "leg", "north")
    s += frigo(5.0, 0.0) + lab(5.0, -0.1, f"glacière\\\\${fr(P7_FRIGO, 0)}$ W", "leg", "north")
    if cor:
        s += lab(3.0, 1.35, f"${fr(P7_LAMPE / U7)}$ A", "legV", "south") + lab(5.0, 1.6, f"${fr(P7_FRIGO / U7)}$ A", "legV", "south")
    return tikz(s)


FIGURES["en7_camping"] = ex7()
FIGURES["ex7_cor"] = ex7(cor=True)


# ====================================================================== exercice 8 : induction ou plaque radiante
P8_IND, T8_IND, P8_RAD, T8_RAD = 1.8, 6, 2.0, 9             # kW, min


def ex8_en():
    s = plaque_cuisson(0.0, 0.0, True) + lab(0.0, -0.1, f"induction\\\\${fr(P8_IND)}$ kW, ${T8_IND}$ min", "leg", "north")
    s += plaque_cuisson(3.4, 0.0, False) + lab(3.4, -0.1, f"plaque radiante\\\\${fr(P8_RAD)}$ kW, ${T8_RAD}$ min", "leg", "north")
    s += lab(1.7, 1.55, "faire bouillir $1$ L d’eau", "legG", "south")
    return s


FIGURES["en8_plaques"] = tikz(ex8_en())
E8 = (("induction", P8_IND * T8_IND / 60, "otGreenDark!70"), ("radiante", P8_RAD * T8_RAD / 60, "red!60"))
FIGURES["ex8_cor"] = tikz(barres(E8, 12, "kWh", nd=2, pas=0.8), lab(2.0, 0.6, "énergie pour faire bouillir l’eau", "legN", "south"))


# ====================================================================== exercice 9 : la borne de recharge solaire
E9_JOUR, E9_BAT, P9_CHARGE = 1.6, 0.5, 100       # kWh, kWh, W


def ex9_en():
    s = panneau_solaire(0.0, 0.0) + lab(0.0, -0.1, "panneau solaire", "legG", "north")
    s += f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.6pt,rounded corners=2pt] (2.3,0) rectangle (2.7,1.6);\n\\fill[green!50!black] (2.42,1.2) rectangle (2.58,1.35);\n"
    s += f"\\draw[otInk!70,line width=1pt] (0.0,0.9) .. controls (1.0,0.3) and (1.8,1.5) .. (2.3,1.0);\n"
    s += f"\\draw[otInk!70,line width=1pt] (2.7,1.0) .. controls (3.0,1.0) and (3.1,0.9) .. (3.35,0.8);\n"
    s += velo_simple(3.2, 0.0, 0.95) + lab(2.5, 1.7, "borne", "legG", "south") + lab(3.95, -0.1, "vélo électrique", "legG", "north")
    return s


FIGURES["en9_borne"] = tikz(ex9_en())


def ex9_cor():
    s = "\\node[conv] (P) at (2.4,0) {panneau};\n\\node[conv] (B) at (6.2,0) {batterie\\\\du vélo};\n"
    s += "\\draw[flE,yellow!70!orange] (-0.6,0) -- (P.west);\n\\node[leg,anchor=south,text=orange!85!black] at (0.45,0.12) {lumineuse};\n"
    s += "\\draw[flE,blue!65!black] (P.east) -- (B.west);\n\\node[leg,anchor=south,text=blue!65!black] at (4.2,0.12) {électrique};\n"
    s += "\\draw[flE,red!70!black] (P.south) -- ++(0,-0.8);\n\\node[leg,anchor=west,text=red!70!black] at (2.5,-0.95) {thermique (perdue)};\n"
    s += lab(3.4, -1.55, f"${fr(E9_JOUR)}$ kWh par jour, soit ${fr(E9_JOUR / E9_BAT)}$ fois ${fr(E9_BAT)}$ kWh :\\\\$3$ recharges complètes par jour", "legV", "north")
    return s


FIGURES["ex9_cor"] = tikz(ex9_cor())


# ====================================================================== exercice 10 : le radiateur et le thermostat
P10, H10, J10, BAISSE10 = 1500, 4, 150, 0.14


def ex10_en():
    s = radiateur(0.0, 0.0) + lab(0.0, -0.1, "radiateur $1\\,500$ W", "leg", "north")
    s += "\\filldraw[fill=white,draw=otInk!65,line width=0.6pt,rounded corners=3pt] (2.4,0.55) rectangle (3.6,1.25);\n"
    s += lab(3.0, 0.9, "$21$ °C", "leg", "center") + lab(3.0, 0.45, "thermostat", "legG", "north")
    return s


FIGURES["en10_radiateur"] = tikz(ex10_en())
E10 = P10 * H10 * J10 / 1000
FIGURES["ex10_cor"] = tikz(barres((("$21$ °C", E10, "red!60"), ("$19$ °C", E10 * (1 - BAISSE10), "otGreenDark!70")), 0.005, "kWh", nd=0, pas=0.8),
                           lab(2.2, 0.6, "énergie consommée en un hiver", "legN", "south"))


# ====================================================================== exercice 11 : la maison et ses disjoncteurs
U11, P11_PLAQUES, CAL11_PLAQUES, P11_PRISES, CAL11_PRISES = 230, 7000, 32, 4000, 16


def ex11(cor=False):
    s = tableau(((CAL11_PLAQUES, "plaques"), (CAL11_PRISES, "prises\\\\cuisine"), (10, "éclairage")), coupe=1 if cor else None)
    if cor:
        s += lab(3.75, 0.65, f"plaques : ${fr(P11_PLAQUES / U11)}$ A $< 32$ A", "legV", "west")
        s += lab(3.75, 0.05, f"prises : ${fr(P11_PRISES / U11)}$ A $> 16$ A", "legR", "west")
        s += lab(3.75, -0.45, "le disjoncteur $16$ A coupe", "legR", "west")
    return tikz(s)


FIGURES["en11_tableau"] = ex11()
FIGURES["ex11_cor"] = ex11(cor=True)


# ====================================================================== exercice 12 : le drone de photographie
M12, E12, P12, V12, G12 = 1.2, 55.0, 150.0, 10.0, 9.8     # kg, Wh, W, m/s, N/kg
ECH12 = 5.0                                              # N par cm


def ex12(cor=False):
    s = drone(0.0, 0.0, 1.2)
    s += lab(1.9, 0.0, f"drone : ${fr(M12)}$ kg\\\\batterie : ${fr(E12, 0)}$ Wh", "leg", "west")
    if cor:
        P = M12 * G12
        L = P / ECH12
        s += f"\\draw[force,red!70!black] (0,0.08) -- (0,{0.08 - L:.3f});\n\\draw[force,otGreenDark] (0,0.08) -- (0,{0.08 + L:.3f});\n"
        s += "\\fill[otInk] (0,0.08) circle (0.05);\n" + lab(-0.12, 0.08, "G", "leg", "east")
        s += lab(0.12, 0.08 - L + 0.25, f"$\\vec{{P}}$ : ${fr(P)}$ N", "legR", "west")
        s += lab(0.12, 0.08 + L - 0.15, f"$\\vec{{F}}$ (air) : ${fr(P)}$ N", "legV", "west")
        s += lab(1.9, -1.2, "échelle : $1$ cm pour $5$ N", "legG", "west")
    return tikz(s)


FIGURES["en12_drone"] = ex12()
FIGURES["ex12_cor"] = ex12(cor=True)
