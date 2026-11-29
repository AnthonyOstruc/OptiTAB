# -*- coding: utf-8 -*-
"""Figures de la notion « Les signaux lumineux » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : rayons lumineux rectilignes, fléchés de la source vers l'œil ; ombres construites avec les rayons tangents à
l'objet ; spectre du violet au rouge, infrarouge au-delà du rouge et ultraviolet au-delà du violet ; distances et durées
recalculées avec c = 3,0 × 10^8 m/s (2,0 × 10^8 m/s dans le verre d'une fibre) et relues par verif_532.py ;
les schémas d'énoncé ne portent jamais la réponse.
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
  rayon/.style={yellow!60!orange,line width=1.2pt,postaction={decorate},decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.6mm,width=2.2mm]}}}},
  rayonF/.style={otOrange!90!black,line width=1.2pt,postaction={decorate},decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.6mm,width=2.2mm]}}}},
  rappel/.style={otMuted,line width=0.45pt},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  aller/.style={red!70!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  retour/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  onde/.style={blue!60!black,line width=0.8pt},
}
\usetikzlibrary{decorations.markings}
"""

FIGURES = {}
C_LUM, V_FIBRE, V_SON = 3.0e8, 2.0e8, 340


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


def bateau(x, y, s=1.0):
    t = f"\\filldraw[fill=red!60!black,draw=otInk!70,line width=0.6pt] ({x - 1.0 * s:.3f},{y + 0.3 * s:.3f}) -- ({x + 1.1 * s:.3f},{y + 0.3 * s:.3f}) -- ({x + 0.8 * s:.3f},{y - 0.2 * s:.3f}) -- ({x - 0.8 * s:.3f},{y - 0.2 * s:.3f}) -- cycle;\n"
    t += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x - 0.45 * s:.3f},{y + 0.3 * s:.3f}) rectangle ({x + 0.35 * s:.3f},{y + 0.75 * s:.3f});\n"
    t += f"\\fill[cyan!30] ({x - 0.32 * s:.3f},{y + 0.47 * s:.3f}) rectangle ({x - 0.1 * s:.3f},{y + 0.65 * s:.3f});\n\\fill[cyan!30] ({x + 0.02 * s:.3f},{y + 0.47 * s:.3f}) rectangle ({x + 0.24 * s:.3f},{y + 0.65 * s:.3f});\n"
    t += f"\\fill[otInk!80] ({x - 0.08 * s:.3f},{y - 0.27 * s:.3f}) rectangle ({x + 0.08 * s:.3f},{y - 0.2 * s:.3f});\n"
    return t


def mer(x0, x1, y_surf, y_fond):
    t = f"\\fill[cyan!8] ({x0:.3f},{y_fond:.3f}) rectangle ({x1:.3f},{y_surf:.3f});\n"
    pts = [(x0 + (x1 - x0) * k / 40, y_surf + 0.05 * math.sin(k * 1.3)) for k in range(41)]
    t += "\\draw[blue!55,line width=0.8pt] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + ";\n"
    pf = [(x0 + (x1 - x0) * k / 30, y_fond + 0.08 * math.sin(k * 0.9) + 0.04 * math.cos(k * 2.1)) for k in range(31)]
    t += "\\fill[brown!25] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pf) + f" -- ({x1:.3f},{y_fond - 0.4:.3f}) -- ({x0:.3f},{y_fond - 0.4:.3f}) -- cycle;\n"
    return t


def ray(x1, y1, x2, y2, st="rayon"):
    return f"\\draw[{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


# ====================================================================== dessins
def oeil(x, y, s=1.0, sens=-1):
    t = (f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] ({x - 0.38 * s:.3f},{y:.3f}) .. controls ({x - 0.12 * s:.3f},{y + 0.3 * s:.3f}) and ({x + 0.12 * s:.3f},{y + 0.3 * s:.3f}) .. "
         f"({x + 0.38 * s:.3f},{y:.3f}) .. controls ({x + 0.12 * s:.3f},{y - 0.3 * s:.3f}) and ({x - 0.12 * s:.3f},{y - 0.3 * s:.3f}) .. cycle;\n")
    t += f"\\fill[blue!45!teal!60] ({x + sens * 0.12 * s:.3f},{y:.3f}) circle ({0.14 * s:.3f});\n\\fill[black] ({x + sens * 0.14 * s:.3f},{y:.3f}) circle ({0.06 * s:.3f});\n"
    return t


def source(x, y, r=0.3):
    t = f"\\fill[yellow!60,opacity=0.4] ({x:.3f},{y:.3f}) circle ({r * 1.7:.3f});\n\\filldraw[fill=yellow!80!orange,draw=otOrange!80!black,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    return t


def soleil(x, y, r=0.55):
    t = ""
    for k in range(12):
        a = math.radians(30 * k)
        t += f"\\draw[yellow!80!orange,line width=1.4pt,line cap=round] ({x + 1.15 * r * math.cos(a):.3f},{y + 1.15 * r * math.sin(a):.3f}) -- ({x + 1.45 * r * math.cos(a):.3f},{y + 1.45 * r * math.sin(a):.3f});\n"
    t += f"\\filldraw[fill=yellow!85!orange,draw=otOrange!80!black,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    return t


def lune(x, y, r=0.35):
    t = f"\\filldraw[fill=otInk!20,draw=otInk!55,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    for dx, dy, rr in ((-0.3, 0.25, 0.18), (0.25, -0.2, 0.14), (0.1, 0.35, 0.1)):
        t += f"\\fill[otInk!35] ({x + dx * r:.3f},{y + dy * r:.3f}) circle ({rr * r:.3f});\n"
    return t


def terre(x, y, r=0.6):
    t = f"\\filldraw[fill=blue!45,draw=blue!60!black,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    t += f"\\fill[green!50!black!70] ({x - 0.3 * r:.3f},{y + 0.25 * r:.3f}) ellipse ({0.35 * r:.3f} and {0.25 * r:.3f});\n"
    t += f"\\fill[green!50!black!70] ({x + 0.3 * r:.3f},{y - 0.3 * r:.3f}) ellipse ({0.25 * r:.3f} and {0.35 * r:.3f});\n"
    return t


def mars(x, y, r=0.35):
    t = f"\\filldraw[fill=orange!70!red,draw=red!50!black,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    t += f"\\fill[red!50!brown] ({x - 0.25 * r:.3f},{y + 0.2 * r:.3f}) ellipse ({0.3 * r:.3f} and {0.15 * r:.3f});\n"
    return t


def pomme(x, y, r=0.32):
    t = f"\\fill[red!70] ({x - 0.35 * r:.3f},{y:.3f}) circle ({0.75 * r:.3f});\n\\fill[red!70] ({x + 0.35 * r:.3f},{y:.3f}) circle ({0.75 * r:.3f});\n"
    t += f"\\draw[brown!60!black,line width=1.2pt] ({x:.3f},{y + 0.6 * r:.3f}) -- ({x + 0.1 * r:.3f},{y + 1.05 * r:.3f});\n"
    t += f"\\fill[green!50!black] ({x + 0.12 * r:.3f},{y + 0.9 * r:.3f}) .. controls ({x + 0.5 * r:.3f},{y + 1.25 * r:.3f}) and ({x + 0.7 * r:.3f},{y + 0.9 * r:.3f}) .. ({x + 0.12 * r:.3f},{y + 0.9 * r:.3f});\n"
    return t


def lampe_torche(x, y, s=1.0):
    t = f"\\filldraw[fill=otInk!70,draw=otInk,line width=0.6pt,rounded corners=2pt] ({x - 1.0 * s:.3f},{y - 0.15 * s:.3f}) rectangle ({x:.3f},{y + 0.15 * s:.3f});\n"
    t += f"\\filldraw[fill=otInk!55,draw=otInk,line width=0.6pt] ({x:.3f},{y - 0.15 * s:.3f}) -- ({x + 0.35 * s:.3f},{y - 0.28 * s:.3f}) -- ({x + 0.35 * s:.3f},{y + 0.28 * s:.3f}) -- ({x:.3f},{y + 0.15 * s:.3f}) -- cycle;\n"
    t += f"\\fill[otInk!40] ({x - 0.65 * s:.3f},{y + 0.15 * s:.3f}) rectangle ({x - 0.45 * s:.3f},{y + 0.21 * s:.3f});\n"
    return t


def prisme(x, y, s=1.0):
    return (f"\\filldraw[fill=cyan!10,draw=otInk!60,line width=0.8pt,opacity=0.95] ({x - 0.8 * s:.3f},{y - 0.6 * s:.3f}) -- ({x + 0.8 * s:.3f},{y - 0.6 * s:.3f}) -- ({x:.3f},{y + 0.8 * s:.3f}) -- cycle;\n")


def phare(x, y, s=1.0):
    t = f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x - 0.35 * s:.3f},{y:.3f}) -- ({x + 0.35 * s:.3f},{y:.3f}) -- ({x + 0.2 * s:.3f},{y + 2.0 * s:.3f}) -- ({x - 0.2 * s:.3f},{y + 2.0 * s:.3f}) -- cycle;\n"
    for k in range(2):
        y0 = y + (0.4 + 0.7 * k) * s
        w0, w1 = 0.35 - 0.15 * (0.4 + 0.7 * k) / 2.0, 0.35 - 0.15 * (0.75 + 0.7 * k) / 2.0
        t += f"\\fill[red!65] ({x - w0 * s:.3f},{y0:.3f}) -- ({x + w0 * s:.3f},{y0:.3f}) -- ({x + w1 * s:.3f},{y0 + 0.35 * s:.3f}) -- ({x - w1 * s:.3f},{y0 + 0.35 * s:.3f}) -- cycle;\n"
    t += f"\\filldraw[fill=yellow!70,draw=otInk!70,line width=0.6pt] ({x - 0.2 * s:.3f},{y + 2.0 * s:.3f}) rectangle ({x + 0.2 * s:.3f},{y + 2.35 * s:.3f});\n"
    t += f"\\fill[otInk!70] ({x - 0.25 * s:.3f},{y + 2.35 * s:.3f}) -- ({x + 0.25 * s:.3f},{y + 2.35 * s:.3f}) -- ({x:.3f},{y + 2.6 * s:.3f}) -- cycle;\n"
    return t


def satellite(x, y, s=1.0):
    t = f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x - 0.3 * s:.3f},{y - 0.25 * s:.3f}) rectangle ({x + 0.3 * s:.3f},{y + 0.25 * s:.3f});\n"
    for sg in (-1, 1):
        x0 = x + sg * 0.35 * s
        x1 = x + sg * 1.35 * s
        t += f"\\filldraw[fill=blue!55!black,draw=otInk!70,line width=0.5pt] ({min(x0, x1):.3f},{y - 0.18 * s:.3f}) rectangle ({max(x0, x1):.3f},{y + 0.18 * s:.3f});\n"
        for k in range(1, 4):
            xx = x0 + (x1 - x0) * k / 4
            t += f"\\draw[cyan!40,line width=0.4pt] ({xx:.3f},{y - 0.18 * s:.3f}) -- ({xx:.3f},{y + 0.18 * s:.3f});\n"
        t += f"\\draw[otInk!60,line width=0.8pt] ({x + sg * 0.3 * s:.3f},{y:.3f}) -- ({x0:.3f},{y:.3f});\n"
    t += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x - 0.22 * s:.3f},{y - 0.25 * s:.3f}) arc[start angle=180,end angle=360,x radius={0.22 * s:.3f},y radius={0.12 * s:.3f}] -- cycle;\n"
    return t


def fumee(x, y, s=1.0):
    t = ""
    for dx, dy, r in ((0, 0, 0.55), (0.5, 0.35, 0.5), (0.45, -0.4, 0.5), (-0.1, 0.6, 0.45), (0.0, -0.6, 0.45), (0.9, 0.0, 0.45)):
        t += f"\\fill[otInk!45,opacity=0.55] ({x + dx * s:.3f},{y + dy * s:.3f}) circle ({r * s:.3f});\n"
    return t


# ====================================================================== cours 1 : voir un objet
def vision(cor=True, x0=0.0):
    s = source(x0, 1.4) + lab(x0, 0.9, "source de\\\\lumière", "legG", "north")
    s += f"\\filldraw[fill=red!55,draw=red!50!black,line width=0.6pt] ({x0 + 2.4:.3f},0.0) -- ({x0 + 3.4:.3f},0.0) -- ({x0 + 3.5:.3f},0.15) -- ({x0 + 2.5:.3f},0.15) -- cycle;\n"
    s += f"\\fill[white] ({x0 + 2.5:.3f},0.15) -- ({x0 + 3.45:.3f},0.15) -- ({x0 + 3.45:.3f},0.2) -- ({x0 + 2.55:.3f},0.2) -- cycle;\n"
    s += lab(x0 + 2.95, -0.1, "objet diffusant\\\\(livre)", "legG", "north")
    s += oeil(x0 + 5.6, 1.2, 1.0, sens=-1) + lab(x0 + 5.6, 0.82, "œil", "legG", "north")
    if cor:
        s += ray(x0 + 0.35, 1.25, x0 + 2.85, 0.22) + ray(x0 + 3.05, 0.22, x0 + 5.2, 1.13)
    return s


FIGURES["c_vision"] = tikz(vision())


# ====================================================================== cours 2 : le modèle du rayon lumineux
def faisceau():
    s = lampe_torche(0.0, 0.0)
    s += "\\fill[yellow!50,opacity=0.35] (0.35,0.28) -- (5.2,1.25) -- (5.2,-1.25) -- (0.35,-0.28) -- cycle;\n"
    s += ray(0.35, 0.0, 5.2, 0.0) + ray(0.35, 0.22, 5.2, 1.1) + ray(0.35, -0.22, 5.2, -1.1)
    s += lab(2.8, 1.25, "faisceau de lumière", "legO", "south")
    s += lab(2.8, -1.25, "rayon lumineux : une droite fléchée,\\\\de la source vers l’objet éclairé", "legN", "north")
    return s


FIGURES["c_rayon"] = tikz(faisceau())


# ====================================================================== cours 3 : ombre propre et ombre portée
def ombre(cor=True):
    xs, ys = 0.0, 0.8          # source ponctuelle
    xb, yb, rb = 2.4, 0.8, 0.45  # balle
    xe = 5.4                     # écran
    s = source(xs, ys, 0.2)
    s += f"\\fill[otInk!12] ({xe:.3f},-1.2) rectangle ({xe + 0.15:.3f},2.8);\n"
    d = math.hypot(xb - xs, yb - ys)
    a = math.asin(rb / d)
    pts_e = []
    for sg in (1, -1):
        ang = sg * a
        ye = ys + (xe - xs) * math.tan(ang)
        pts_e.append(ye)
    s += f"\\fill[otInk!70] ({xe:.3f},{pts_e[1]:.3f}) rectangle ({xe + 0.15:.3f},{pts_e[0]:.3f});\n"
    s += f"\\filldraw[fill=orange!70,draw=otInk!70,line width=0.6pt] ({xb:.3f},{yb:.3f}) circle ({rb:.3f});\n"
    s += f"\\fill[otInk!75] ({xb:.3f},{yb + rb:.3f}) arc[start angle=90,end angle=-90,radius={rb:.3f}] -- cycle;\n"
    if cor:
        for ye in pts_e:
            s += f"\\draw[yellow!60!orange,line width=0.9pt] ({xs:.3f},{ys:.3f}) -- ({xe:.3f},{ye:.3f});\n"
        s += lab(xe + 0.25, (pts_e[0] + pts_e[1]) / 2, "ombre\\\\portée", "leg", "west")
        s += f"\\draw[rappel] ({xb + 0.3:.3f},{yb - 0.25:.3f}) -- ({xb + 0.75:.3f},-0.5);\n" + lab(xb + 0.75, -0.5, "ombre propre", "leg", "north")
    s += lab(xs, ys - 0.45, "source", "legG", "north") + lab(2.1, 1.65, "objet opaque", "legG", "south east") + lab(xe + 0.07, 2.85, "écran", "legG", "south")
    return s


FIGURES["c_ombre"] = tikz(ombre())


# ====================================================================== cours 4 : la lumière va très vite (laser Terre-Lune)
T_LUNE = 2.56          # s, aller-retour


def laser_lune(cor=True):
    s = terre(0.0, 0.0, 0.8) + lune(6.4, 0.0, 0.32)
    s += "\\draw[aller] (0.85,0.15) -- (6.0,0.15);\n\\draw[retour] (6.0,-0.15) -- (0.85,-0.15);\n"
    s += lab(3.4, 0.25, "aller", "legR", "south") + lab(3.4, -0.25, "retour", "legV", "north")
    s += lab(0.0, -0.9, "Terre", "legG", "north") + lab(6.4, -0.45, "Lune", "legG", "north")
    if cor:
        s += f"\\draw[cote] (0.0,-1.55) -- (6.4,-1.55);\n" + lab(3.2, -1.6, f"$d = \\dfrac{{c \\times t}}{{2}} \\approx 384\\,000$ km", "legN", "north")
    return s


FIGURES["c_vitesse"] = tikz(laser_lune())


# ====================================================================== cours 5 : décomposition de la lumière blanche
COULEURS = ("violet!80!blue", "blue!80", "cyan!70!blue", "green!65!black", "yellow!85!orange", "orange", "red!80")


def spectre(cor=True, invisibles=True):
    """Prisme pointe en haut : la lumière est déviée vers la base, le violet plus que le rouge."""
    s = "\\draw[white!60!otInk,line width=3pt] (-2.2,0.15) -- (-0.37,0.15);\n\\draw[otInk!40,line width=0.5pt] (-2.2,0.27) -- (-0.4,0.27) (-2.2,0.03) -- (-0.34,0.03);\n"
    s += lab(-1.5, 0.35, "lumière" + chr(92) * 2 + "blanche", "legG", "south")
    s += prisme(0.0, 0.0)
    if cor:
        for k, col in enumerate(reversed(COULEURS)):
            y = -0.55 - 0.22 * k
            s += f"\\draw[{col},line width=1.6pt] (0.3,-0.05) -- (3.2,{y:.3f});\n"
        s += "\\fill[otInk!10] (3.2,-2.45) rectangle (3.35,0.15);\n"
        s += lab(3.45, -0.55, "rouge", "legP,text=red!70!black", "west") + lab(3.45, -0.55 - 0.22 * 6, "violet", "legP,text=violet!80!black", "west")
        if invisibles:
            s += lab(3.45, -0.15, "infrarouge (invisible)", "legP,text=otMuted", "west") + lab(3.45, -2.32, "ultraviolet (invisible)", "legP,text=otMuted", "west")
    return s


FIGURES["c_spectre"] = tikz(spectre())


# ====================================================================== cours 6 : la fibre optique
def fibre():
    L = 6.0
    s = f"\\filldraw[fill=otInk!12,draw=otInk!60,line width=0.7pt,rounded corners=4pt] (0,-0.55) rectangle ({L},0.55);\n"
    s += f"\\fill[cyan!12] (0,-0.32) rectangle ({L},0.32);\n\\draw[otInk!40,line width=0.4pt] (0,-0.32) -- ({L},-0.32) (0,0.32) -- ({L},0.32);\n"
    pts = [(0.0, 0.0)] + [(0.5 + 1.0 * k, 0.3 if k % 2 == 0 else -0.3) for k in range(6)] + [(L, 0.0)]
    for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
        s += f"\\draw[red!75!black,line width=1.1pt,postaction={{decorate}},decoration={{markings,mark=at position 0.55 with {{\\arrow{{Stealth[length=2.2mm]}}}}}}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    s += lab(L / 2, 0.65, "gaine", "legG", "south") + lab(L / 2, -0.65, "cœur de verre : la lumière est guidée\\\\par des réflexions successives", "legN", "north")
    return s


FIGURES["c_fibre"] = tikz(fibre())


# ====================================================================== exercice 1 : comment voit-on ?
def ex1(cor=False):
    s = soleil(0.0, 1.6, 0.4) + lab(0.0, 0.85, "Soleil", "legG", "north")
    s += lune(2.6, 1.6, 0.3) + lab(2.6, 1.15, "Lune", "legG", "north")
    s += oeil(5.4, 0.5, 1.0, sens=-1) + lab(5.4, 0.12, "observateur", "legG", "north")
    if cor:
        s += ray(0.6, 1.6, 2.25, 1.6) + ray(2.85, 1.42, 5.0, 0.58)
    return tikz(s)


FIGURES["en1_lune"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : le bon schéma
def ex2(cor=False):
    s = ""
    for k, nom in enumerate("ABC"):
        y = -1.6 * k
        s += source(0.0, y, 0.2) + pomme(2.4, y - 0.05, 0.3) + oeil(4.6, y, 0.8, sens=-1)
        s += lab(-0.6, y, f"schéma {nom}", "legN", "east")
        if nom == "A":
            s += ray(0.3, y + 0.05, 2.1, y + 0.05) + ray(4.25, y, 2.75, y, "rayonF")
        elif nom == "B":
            s += ray(0.3, y + 0.05, 2.1, y + 0.05) + ray(2.75, y, 4.25, y)
        else:
            s += f"\\draw[yellow!60!orange,line width=1.2pt,-{{Stealth[length=2.6mm]}}] (0.3,{y + 0.05:.3f}) .. controls (1.0,{y + 0.7:.3f}) and (1.6,{y + 0.6:.3f}) .. (2.1,{y + 0.15:.3f});\n"
            s += f"\\draw[yellow!60!orange,line width=1.2pt,-{{Stealth[length=2.6mm]}}] (2.75,{y + 0.1:.3f}) .. controls (3.3,{y - 0.5:.3f}) and (3.8,{y - 0.5:.3f}) .. (4.25,{y:.3f});\n"
        if cor:
            s += lab(5.2, y, "correct" if nom == "B" else "faux", "legV" if nom == "B" else "legR", "west")
    return tikz(s)


FIGURES["en2_schemas"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : l'ombre du ballon
FIGURES["en3_ombre"] = tikz(ombre(cor=False))
FIGURES["ex3_cor"] = FIGURES["c_ombre"]


# ====================================================================== exercice 4 : la lumière du Soleil
D4 = 1.5e11            # m


def ex4(cor=False):
    s = soleil(0.0, 0.0, 0.7) + terre(6.0, 0.0, 0.25)
    s += ray(1.15, 0.0, 5.7, 0.0)
    s += f"\\draw[cote] (0.0,-1.25) -- (6.0,-1.25);\n" + lab(3.0, -1.3, "$150$ millions de km", "leg", "north")
    s += lab(0.0, 1.15, "Soleil", "legG", "south") + lab(6.0, 0.35, "Terre", "legG", "south")
    if cor:
        s += lab(3.4, 0.15, f"$t = {fr(D4 / C_LUM, 0)}$ s", "legV", "south")
    return tikz(s)


FIGURES["en4_soleil"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : le tir laser vers la Lune
FIGURES["en5_lune"] = tikz(laser_lune(cor=False), lab(3.2, -1.3, f"durée de l’aller-retour : ${fr(T_LUNE, 2)}$ s", "legN", "north"))
FIGURES["ex5_cor"] = tikz(laser_lune(cor=True))


# ====================================================================== exercice 6 : le télémètre laser
T6 = 40e-9             # s


def ex6(cor=False):
    s = "\\fill[otInk!20] (-0.8,-0.1) rectangle (6.6,0);\n\\fill[otInk!45] (6.3,0) rectangle (6.6,2.6);\n" + lab(6.45, 2.65, "mur", "leg", "south")
    s += personnage(0.0, 0.0, 1.9, haut="otNavy!55", sens=1, bras=[(0.35, 1.25)])
    s += "\\filldraw[fill=yellow!70!orange,draw=otInk!70,line width=0.5pt,rounded corners=1pt] (0.3,1.18) rectangle (0.62,1.36);\n"
    s += "\\draw[red!80,line width=0.9pt] (0.62,1.27) -- (6.3,1.27);\n"
    s += lab(1.0, 1.4, "télémètre laser", "legG", "south west")
    if cor:
        s += f"\\draw[cote] (0.62,0.75) -- (6.3,0.75);\n" + lab(3.45, 0.7, f"$d = \\dfrac{{c \\times t}}{{2}} = {fr(C_LUM * T6 / 2)}$ m", "legV", "north")
    return tikz(s)


FIGURES["en6_telemetre"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


# ====================================================================== exercice 7 : la lumière blanche et le prisme
FIGURES["en7_prisme"] = tikz(spectre(cor=False), lab(3.45, -1.1, "écran", "legG", "west"), "\\fill[otInk!10] (3.2,-2.3) rectangle (3.35,0.15);\n")
FIGURES["ex7_cor"] = FIGURES["c_spectre"]


# ====================================================================== exercice 8 : un message radio vers Mars
D8, T8_ATT = 1.8e11, 7          # m, min


def ex8(cor=False):
    s = terre(0.0, 0.0, 0.5) + mars(6.0, 0.0, 0.3)
    s += "\\draw[aller] (0.6,0.0) -- (5.6,0.0);\n" + lab(3.0, 0.1, "signal radio", "legR", "south")
    s += lab(0.0, -0.6, "Terre", "legG", "north") + lab(6.0, -0.4, "Mars", "legG", "north")
    s += f"\\draw[cote] (0.0,-1.25) -- (6.0,-1.25);\n" + lab(3.0, -1.3, "$d = 1{,}8 \\times 10^{11}$ m", "leg", "north")
    if cor:
        s += lab(3.0, 0.65, f"durée : ${fr(D8 / C_LUM, 0)}$ s, soit ${fr(D8 / C_LUM / 60, 0)}$ min", "legV", "south")
    return tikz(s)


FIGURES["en8_mars"] = ex8()
FIGURES["ex8_cor"] = ex8(cor=True)


# ====================================================================== exercice 9 : la fibre optique sous l'océan
D9, ALT9 = 6.0e6, 3.6e7          # m


def ex9(cor=False):
    s = fibre()
    if cor:
        s += lab(3.0, -1.55, f"Paris – New York : ${fr(D9 / 1000, 0)}$ km en ${fr(D9 / V_FIBRE * 1000, 0)}$ ms", "legV", "north")
    return tikz(s)


FIGURES["en9_fibre"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : le phare et la corne de brume
D10, T10_ECLATS = 3400.0, 5.0      # m, s


def ex10(cor=False):
    s = mer(-0.8, 7.4, 0.0, -0.6)
    s += "\\fill[otInk!45] (-0.8,0) -- (-0.8,0.45) -- (0.9,0.45) -- (1.3,0) -- cycle;\n" + phare(0.2, 0.45, 0.8)
    s += "\\fill[yellow!60,opacity=0.4] (0.4,2.4) -- (6.4,2.8) -- (6.4,1.9) -- cycle;\n"
    s += bateau(6.4, 0.0, 0.7)
    s += f"\\draw[cote] (0.2,-0.85) -- (6.4,-0.85);\n" + lab(3.3, -0.9, f"${fr(D10, 0)}$ m", "leg", "north")
    s += lab(0.2, 2.75, "phare : un éclat\\\\toutes les $5$ s", "legG", "south")
    if cor:
        s += lab(3.4, 1.3, f"lumière : ${fr(D10 / C_LUM * 1e6, 0)}$ µs ; son : ${fr(D10 / V_SON, 0)}$ s", "legV", "south")
    return tikz(s)


FIGURES["en10_phare"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : l'altimètre radar d'un satellite
ALT11 = 815e3          # m


def ex11(cor=False):
    s = mer(-0.5, 6.5, 0.0, -0.6) + satellite(3.0, 3.0, 0.9)
    s += "\\draw[aller] (2.85,2.7) -- (2.85,0.1);\n\\draw[retour] (3.15,0.1) -- (3.15,2.7);\n"
    s += lab(2.7, 1.4, "onde radar émise", "legR", "east") + lab(3.3, 1.4, "écho", "legV", "west")
    if cor:
        s += f"\\draw[cote] (5.4,0.0) -- (5.4,3.0);\n" + lab(5.5, 2.0, f"${fr(ALT11 / 1000, 0)}$ km", "legV", "west")
        s += lab(3.0, -0.85, f"$t = \\dfrac{{2 \\times h}}{{c}} \\approx {fr(2 * ALT11 / C_LUM * 1000, 2)}$ ms", "legV", "north")
    return tikz(s)


FIGURES["en11_satellite"] = ex11()
FIGURES["ex11_cor"] = ex11(cor=True)


# ====================================================================== exercice 12 : la caméra thermique des pompiers
E12, P12 = 20.0, 5.0     # Wh, W


def ex12(cor=False):
    s = "\\fill[otInk!20] (-0.8,-0.1) rectangle (6.8,0);\n"
    s += personnage(0.0, 0.0, 1.9, haut="red!60!black", sens=1, bras=[(0.45, 1.3)])
    s += "\\fill[yellow!80!orange] (-0.17,1.86) arc[start angle=180,end angle=0,radius=0.17] -- cycle;\n"
    s += "\\filldraw[fill=otInk!80,draw=otInk,line width=0.5pt,rounded corners=1pt] (0.38,1.2) rectangle (0.75,1.45);\n"
    s += fumee(3.0, 1.2, 1.0)
    s += personnage(5.6, 0.0, 1.7, haut="red!70!orange" if cor else "otNavy!50", sens=-1)
    s += lab(5.6, -0.15, "victime", "legG", "north") + lab(3.2, -0.15, "fumée", "legG", "north") + lab(0.0, -0.15, "pompier", "legG", "north")
    if cor:
        s += "\\draw[red!70!black,line width=1.1pt,dashed,-{Stealth[length=2.4mm]}] (5.3,1.2) -- (0.8,1.32);\n"
        s += lab(3.0, 2.45, "le rayonnement infrarouge du corps chaud\\\\traverse la fumée", "legR", "south")
    return tikz(s)


FIGURES["en12_camera"] = ex12()
FIGURES["ex12_cor"] = ex12(cor=True)
