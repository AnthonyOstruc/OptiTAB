# -*- coding: utf-8 -*-
"""Figures de la notion « Interactions fondamentales et champs » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Charges et forces de Coulomb, champs de gravitation et électrostatique, lignes de champ calculées (charge ponctuelle,
dipôle, condensateur plan), situations des exercices (ballon frotté, pendule, Terre-Lune, gouttelette, électrofiltre).
Vecteurs tracés à l'échelle indiquée sur chaque figure.
"""
from math import cos, sin, radians, hypot, atan2, degrees, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.3pt,-{Stealth[length=2.6mm,width=2mm]}},
  ligne/.style={otNavy!70,line width=0.7pt},
  plaque/.style={fill=otInk!25,draw=otInk!70,line width=0.6pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}
CP, CN = "otRed!85", "otNavy!80"   # couleurs des charges positives et négatives


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def leader(xa, ya, xt, yt, txt, anc="west", style="leg"):
    al = "left" if anc == "west" else "right" if anc == "east" else "center"
    dx = 0.03 if anc == "west" else -0.03 if anc == "east" else 0
    return (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
            f"\\node[{style},anchor={anc},align={al}] at ({xt + dx:.2f},{yt:.2f}) {{{txt}}};\n")


def charge(x, y, signe, r=0.22, lab=None, pos="below"):
    c = CP if signe > 0 else CN
    s = f"\\shade[ball color={c}] ({x:.3f},{y:.3f}) circle ({r});\n"
    t = 0.45 * r
    s += f"\\draw[white,line width={1.6 if r > 0.18 else 1.1}pt] ({x - t:.3f},{y:.3f}) -- ({x + t:.3f},{y:.3f});\n"
    if signe > 0:
        s += f"\\draw[white,line width={1.6 if r > 0.18 else 1.1}pt] ({x:.3f},{y - t:.3f}) -- ({x:.3f},{y + t:.3f});\n"
    if lab:
        s += f"\\node[leg,{pos}=3pt] at ({x:.3f},{y - (r if pos == 'below' else -r) :.3f}) {{{lab}}};\n"
    return s


def vecteur(x, y, dx, dy, couleur, lab=None, pos="above", style="leg"):
    s = f"\\draw[vec,{couleur}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"
    if lab:
        s += f"\\node[{style},text={couleur},{pos}=2pt] at ({x + dx / 2:.3f},{y + dy / 2:.3f}) {{{lab}}};\n"
    return s


# ====================================================================== interactions entre charges
def deux_charges(s1, s2, x0, titre):
    s = charge(x0, 0, s1) + charge(x0 + 2.0, 0, s2)
    if s1 * s2 > 0:
        s += vecteur(x0 - 0.25, 0, -0.9, 0, "otOrange!85!black") + vecteur(x0 + 2.25, 0, 0.9, 0, "otOrange!85!black")
    else:
        s += vecteur(x0 + 0.25, 0, 0.75, 0, "otOrange!85!black") + vecteur(x0 + 1.75, 0, -0.75, 0, "otOrange!85!black")
    s += f"\\node[legN,anchor=north] at ({x0 + 1.0:.2f},-0.4) {{{titre}}};\n"
    return s


FIGURES["c_charges"] = tikz(deux_charges(1, 1, 0, "même signe : répulsion"),
                            "\\begin{scope}[yshift=-1.3cm]\n" + deux_charges(-1, -1, 0, "même signe : répulsion") + "\\end{scope}\n",
                            "\\begin{scope}[xshift=4.6cm,yshift=-0.65cm]\n" + deux_charges(1, -1, 0, "signes contraires :\\\\attraction") + "\\end{scope}\n")


def coulomb(cours=True):
    s = "\\begin{tikzpicture}\n"
    s += charge(0, 0, 1) + charge(4.0, 0, 1)
    s += "\\node[leg,anchor=north east] at (-0.12,-0.22) {$A$ ($q_A$)};\n\\node[leg,anchor=north west] at (4.12,-0.22) {$B$ ($q_B$)};\n"
    s += vecteur(0.0, 0.55, 0.8, 0, "otGreenDark", "$\\vec u_{AB}$", "above")
    s += vecteur(4.25, 0, 1.3, 0, "otOrange!85!black", "$\\vec F_{A/B}$", "above")
    s += vecteur(-0.25, 0, -1.3, 0, "otOrange!85!black", "$\\vec F_{B/A}$", "above")
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.95) -- (4.0,-0.95);\n"
    s += "\\node[legG,fill=white,inner sep=1pt] at (2.0,-0.95) {$d$};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0,-0.3) -- (0,-1.05) (4.0,-0.3) -- (4.0,-1.05);\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_coulomb"] = coulomb()


# ====================================================================== champ de gravitation de la Terre
def terre(cx, cy, R, lab=True):
    s = f"\\shade[inner color=otSky,outer color=otNavy!45] ({cx:.2f},{cy:.2f}) circle ({R});\n"
    s += f"\\draw[otNavy!70,line width=0.6pt] ({cx:.2f},{cy:.2f}) circle ({R});\n"
    if lab:
        s += f"\\node[legN] at ({cx:.2f},{cy:.2f}) {{Terre}};\n"
    return s


def champ_terre():
    s = "\\begin{tikzpicture}\n" + terre(0, 0, 0.8)
    for k in range(12):
        a = radians(30 * k + 15)
        s += (f"\\draw[ligne,-{{Stealth[length=1.8mm]}}] ({2.0 * cos(a):.3f},{2.0 * sin(a):.3f}) -- "
              f"({0.9 * cos(a):.3f},{0.9 * sin(a):.3f});\n")
    s += "\\fill[otInk] (2.3,0) circle (0.04);\n\\node[leg,anchor=north] at (2.3,-0.05) {$M_1$};\n"
    s += "\\draw[vec,otOrange!85!black] (2.3,0) -- (1.75,0);\n"
    s += "\\node[legO,anchor=south] at (2.0,0.02) {$\\vec g_1$};\n"
    s += "\\fill[otInk] (3.4,0) circle (0.04);\n\\node[leg,anchor=north] at (3.4,-0.05) {$M_2$};\n"
    s += "\\draw[vec,otOrange!85!black] (3.4,0) -- (3.15,0);\n"
    s += "\\node[legO,anchor=south] at (3.3,0.05) {$\\vec g_2$};\n"
    s += "\\node[legG,anchor=north,align=center] at (0.7,-2.15) {lignes de champ dirigées vers le centre de la Terre ;\\\\plus loin, champ plus faible};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_champ_g"] = champ_terre()


# ====================================================================== charge ponctuelle : lignes de champ
def radiales(cx, cy, signe, R=1.5, n=12):
    s = charge(cx, cy, signe)
    for k in range(n):
        a = radians(360 / n * k + 15)
        x0, y0 = cx + 0.32 * cos(a), cy + 0.32 * sin(a)
        x1, y1 = cx + R * cos(a), cy + R * sin(a)
        if signe > 0:
            s += f"\\draw[ligne,-{{Stealth[length=1.8mm]}}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
        else:
            s += f"\\draw[ligne,-{{Stealth[length=1.8mm]}}] ({x1:.3f},{y1:.3f}) -- ({x0 + 0.03 * cos(a):.3f},{y0 + 0.03 * sin(a):.3f});\n"
    return s


FIGURES["c_champ_e"] = tikz(radiales(0, 0, 1), "\\node[legN,anchor=north] at (0,-1.65) {charge positive :\\\\champ sortant};\n",
                            radiales(4.2, 0, -1), "\\node[legN,anchor=north] at (4.2,-1.65) {charge négative :\\\\champ entrant};\n")


# ====================================================================== condensateur plan
def condensateur(U="U", d="d", elec=None, gouttelette=None, vec_e=True, cor=None, lignes=True):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[plaque] (0,2.0) rectangle (4.4,2.18);\n\\filldraw[plaque] (0,0) rectangle (4.4,-0.18);\n"
    for x in (0.3, 0.9, 1.5, 2.1, 2.7, 3.3, 3.9):
        s += f"\\node[text=otRed!85,font=\\otRegular\\fontsize{{10}}{{10}}\\selectfont] at ({x + 0.05:.2f},2.33) {{$+$}};\n"
        s += f"\\node[text=otNavy!80,font=\\otRegular\\fontsize{{10}}{{10}}\\selectfont] at ({x + 0.05:.2f},-0.33) {{$-$}};\n"
    for x in ((0.35, 0.95, 2.3, 2.9, 3.95) if lignes else ()):
        s += f"\\draw[ligne,-{{Stealth[length=1.8mm]}},otNavy!35] ({x:.2f},1.95) -- ({x:.2f},0.05);\n"
    # générateur
    s += "\\draw[otInk!70,line width=0.6pt] (4.4,2.09) -- (5.3,2.09) -- (5.3,1.25) (5.3,0.75) -- (5.3,-0.09) -- (4.4,-0.09);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (5.05,1.25) -- (5.55,1.25);\n\\draw[otInk!80,line width=0.8pt] (5.15,0.75) -- (5.45,0.75);\n"
    s += f"\\node[leg,anchor=west] at (5.65,1.0) {{${'U' if U == 'U' else 'U = ' + U}$}};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.35,2.0) -- (-0.35,0);\n"
    s += f"\\node[legG,anchor=east] at (-0.4,1.0) {{${'d' if d == 'd' else 'd = ' + d}$}};\n"
    if vec_e:
        s += "\\draw[vec,otGreenDark] (3.4,1.55) -- (3.4,0.55);\n\\node[legV,anchor=west] at (3.45,1.05) {$\\vec E$};\n"
    if elec:
        s += charge(1.6, 1.0, -1, r=0.14)
        if cor:
            s += "\\draw[vec,otOrange!85!black] (1.6,1.16) -- (1.6,1.75);\n\\node[legO,anchor=east] at (1.52,1.5) {$\\vec F$};\n"
    if gouttelette:
        s += "\\shade[ball color=yellow!70!orange] (1.6,1.0) circle (0.13);\n"
        if cor:
            s += "\\draw[vec,otOrange!85!black] (1.6,1.15) -- (1.6,1.8);\n\\node[legO,anchor=east] at (1.52,1.5) {$\\vec F_e$};\n"
            s += "\\draw[vec,otNavy] (1.6,0.85) -- (1.6,0.2);\n\\node[legN,anchor=east] at (1.52,0.5) {$\\vec P$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_condensateur"] = condensateur()
FIGURES["en6_condo"] = condensateur("200\\ \\mathrm{V}", "4{,}0\\ \\mathrm{cm}", elec=True, vec_e=False, lignes=False)
FIGURES["ex6_cor"] = condensateur("200\\ \\mathrm{V}", "4{,}0\\ \\mathrm{cm}", elec=True, cor=True)
FIGURES["en10_millikan"] = condensateur("500\\ \\mathrm{V}", "1{,}0\\ \\mathrm{cm}", gouttelette=True, vec_e=False, lignes=False)
FIGURES["ex10_cor"] = condensateur("500\\ \\mathrm{V}", "1{,}0\\ \\mathrm{cm}", gouttelette=True, cor=True)


# ====================================================================== lignes de champ d'un dipôle (calculées)
def champ(x, y, charges):
    ex = ey = 0.0
    for q, cx, cy in charges:
        dx, dy = x - cx, y - cy
        r3 = (dx * dx + dy * dy) ** 1.5
        ex += q * dx / r3
        ey += q * dy / r3
    return ex, ey


def lignes(charges, depart, n=14, boite=(-3.2, 3.2, -2.2, 2.2), pas=0.02):
    s = ""
    q, cx, cy = depart
    for k in range(n):
        a = radians(360 / n * k + 360 / n / 2)
        x, y = cx + 0.22 * cos(a), cy + 0.22 * sin(a)
        pts = [(x, y)]
        for _ in range(2000):
            ex, ey = champ(x, y, charges)
            nrm = hypot(ex, ey)
            x2, y2 = x + pas * ex / nrm / 2, y + pas * ey / nrm / 2
            ex2, ey2 = champ(x2, y2, charges)
            n2 = hypot(ex2, ey2)
            x, y = x + pas * ex2 / n2, y + pas * ey2 / n2
            pts.append((x, y))
            if not (boite[0] < x < boite[1] and boite[2] < y < boite[3]):
                break
            if any(hypot(x - c[1], y - c[2]) < 0.24 for c in charges if c[0] < 0):
                break
        pts = pts[::4] + [pts[-1]]
        s += "\\draw[ligne] " + " -- ".join(f"({px:.3f},{py:.3f})" for px, py in pts) + ";\n"
        m = len(pts) // 2
        (xa, ya), (xb, yb) = pts[m], pts[m + 1]
        s += f"\\draw[ligne,-{{Stealth[length=2mm]}}] ({xa:.3f},{ya:.3f}) -- ({xb:.3f},{yb:.3f});\n"
    return s


DIP = [(1, -1.0, 0), (-1, 1.0, 0)]


def carte(points=(), vecteurs=False):
    s = "\\begin{tikzpicture}\n\\begin{scope}\n\\clip (-3.2,-2.2) rectangle (3.2,2.2);\n"
    s += lignes(DIP, DIP[0])
    s += "\\end{scope}\n"
    s += charge(-1.0, 0, 1) + charge(1.0, 0, -1)
    s += "\\draw[otRule,line width=0.5pt] (-3.2,-2.2) rectangle (3.2,2.2);\n"
    for nom, x, y, anc in points:
        if vecteurs:
            ex, ey = champ(x, y, DIP)
            nrm = hypot(ex, ey)
            L = min(0.75, 0.5 * sqrt(nrm / 0.35))
            s += f"\\draw[vec,otOrange!85!black] ({x:.3f},{y:.3f}) -- ({x + L * ex / nrm:.3f},{y + L * ey / nrm:.3f});\n"
    for nom, x, y, anc in points:
        s += f"\\fill[otInk] ({x:.2f},{y:.2f}) circle (0.05);\n\\node[leg,fill=white,inner sep=1pt,anchor={anc}] at ({x:.2f},{y:.2f}) {{${nom}$}};\n"
    return s + "\\end{tikzpicture}"


PTS7 = [("A", 0.0, 0.0, "north east"), ("B", 0.0, 1.35, "south east"), ("C", -2.2, -1.2, "south west")]
FIGURES["c_dipole"] = carte()
FIGURES["en7_carte"] = carte(PTS7)
FIGURES["ex7_cor"] = carte(PTS7, vecteurs=True)


# ====================================================================== exercice 1 : ballon frotté
def ballon(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[ball color=otRed!60] (0,1.2) ellipse (0.85 and 1.0);\n\\draw[otInk!60,line width=0.5pt] (0,1.2) ellipse (0.85 and 1.0);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,0.2) -- (-0.08,0.05) -- (0.08,0.05) -- cycle;\n"
    s += "\\fill[otOrange!30] (1.6,0.0) rectangle (3.4,2.4);\n"
    s += "\\draw[otOrange!60!black,line width=0.5pt] (1.6,0.0) rectangle (3.4,2.4);\n"
    for y in (0.3, 0.7, 1.1, 1.5, 1.9):
        s += f"\\draw[otOrange!60!black,line width=0.4pt,decorate,decoration={{snake,amplitude=0.4mm,segment length=2mm}}] (1.7,{y:.2f}) -- (3.3,{y:.2f});\n" if False else f"\\draw[otOrange!60!black,line width=0.4pt] (1.7,{y:.2f}) -- (3.3,{y:.2f});\n"
    s += "\\node[legN,anchor=north] at (0,0.0) {ballon};\n\\node[legN,anchor=north] at (2.5,-0.05) {pull en laine};\n"
    if cor:
        for x, y in ((0.45, 1.7), (0.55, 1.2), (0.45, 0.7), (0.15, 1.95), (0.2, 0.45)):
            s += f"\\node[text=white,font=\\otRegular\\fontsize{{11}}{{11}}\\selectfont] at ({x:.2f},{y:.2f}) {{$-$}};\n"
        for x, y in ((1.85, 1.7), (1.85, 1.3), (1.85, 0.9), (2.15, 2.1), (2.15, 0.5)):
            s += f"\\node[text=otRed!85,font=\\otRegular\\fontsize{{11}}{{11}}\\selectfont] at ({x:.2f},{y:.2f}) {{$+$}};\n"
        s += "\\draw[vec,otNavy] (1.55,1.25) -- (0.95,1.25);\n\\node[legN,anchor=south] at (1.25,2.45) {électrons};\n"
        s += "\\draw[otMuted,line width=0.4pt] (1.25,2.45) -- (1.25,1.4);\n"
    else:
        s += "\\draw[otMuted,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (0.95,1.25) -- (1.5,1.25);\n"
        s += "\\node[legG,anchor=south] at (1.25,2.45) {frottement};\n\\draw[otMuted,line width=0.4pt] (1.25,2.45) -- (1.25,1.4);\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_ballon"] = ballon()
FIGURES["ex1_cor"] = ballon(cor=True)


# ====================================================================== exercice 2 : deux charges à l'échelle
def ex2(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += charge(0, 0, 1, lab="$A$ : $q_A = 2{,}0$ µC") + charge(5.0, 0, -1, lab="$B$ : $q_B = -3{,}0$ µC")
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,0.85) -- (5.0,0.85);\n"
    s += "\\node[legG,anchor=south] at (2.5,0.88) {$d = 30$ cm};\n"
    if cor:
        s += vecteur(0.25, 0, 1.5, 0, "otOrange!85!black") + "\\node[legO,anchor=south] at (1.0,0.08) {$\\vec F_{B/A}$};\n"
        s += vecteur(4.75, 0, -1.5, 0, "otOrange!85!black") + "\\node[legO,anchor=south] at (4.0,0.08) {$\\vec F_{A/B}$};\n"
        s += "\\node[legG,anchor=north] at (2.5,-0.75) {échelle : $1$ cm pour $0{,}40$ N};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_charges"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : la Station spatiale
def iss(cor=False):
    s = "\\begin{tikzpicture}\n" + terre(0, 0, 1.6, lab=False) + "\\node[legN] at (0,-0.7) {Terre};\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (0,0) circle (2.3);\n"
    s += "\\fill[otInk] (0,0) circle (0.04);\n"
    s += "\\fill[otInk] (1.6,0) circle (0.045);\n\\node[leg,anchor=north west] at (1.62,-0.02) {$S$};\n"
    a = radians(40)
    xi, yi = 2.3 * cos(a), 2.3 * sin(a)
    s += f"\\filldraw[fill=otMuted!40,draw=otInk!70] ({xi - 0.16:.3f},{yi - 0.06:.3f}) rectangle ({xi + 0.16:.3f},{yi + 0.06:.3f});\n"
    s += f"\\node[leg,anchor=south west] at ({xi + 0.1:.3f},{yi + 0.05:.3f}) {{ISS}};\n"
    s += "\\node[legG,anchor=west,align=left] at (2.45,-0.8) {orbite à\\\\$h = 400$ km\\\\(échelle non\\\\respectée)};\n"
    if cor:
        k = 0.13
        s += f"\\draw[vec,otOrange!85!black] (1.6,0) -- ({1.6 - 9.8 * k:.3f},0);\n"
        s += f"\\node[legO,anchor=south] at ({1.6 - 9.8 * k / 2:.3f},0.03) {{$\\vec g_0$}};\n"
        s += f"\\draw[vec,otOrange!85!black] ({xi:.3f},{yi:.3f}) -- ({xi - 8.7 * k * cos(a):.3f},{yi - 8.7 * k * sin(a):.3f});\n"
        s += "\\node[legO,anchor=south east] at (1.2,1.45) {$\\vec g$};\n"
        s += "\\node[legG,anchor=north] at (0,-2.4) {échelle : $1$ cm pour $7{,}7\\ \\mathrm{N\\cdot kg^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_iss"] = iss()
FIGURES["ex3_cor"] = iss(cor=True)


# ====================================================================== exercice 4 : atome d'hydrogène
def hydrogene(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (0,0) circle (2.0);\n"
    s += charge(0, 0, 1, r=0.25) + charge(2.0, 0, -1, r=0.13)
    s += "\\node[leg,anchor=north] at (0,-0.3) {proton};\n\\node[leg,anchor=west] at (2.2,0.25) {électron};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.75) -- (2.0,-0.75);\n"
    s += "\\node[legG,fill=white,inner sep=1pt] at (1.0,-0.75) {$d$};\n"
    if cor:
        s += "\\draw[vec,otOrange!85!black] (1.85,0) -- (1.0,0);\n\\node[legO,anchor=south] at (1.42,0.05) {$\\vec F_e$};\n"
        s += "\\draw[vec,otOrange!85!black] (0.27,0.0) -- (1.0 - 0.02,0.0);\n" if False else ""
        s += "\\node[legG,anchor=north,align=center] at (0.6,-2.1) {force de gravitation :\\\\$10^{39}$ fois plus faible,\\\\invisible à toute échelle};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_atome"] = hydrogene()
FIGURES["ex4_cor"] = hydrogene(cor=True)


# ====================================================================== exercice 5 : champ d'une charge ponctuelle
def ex5(cor=False):
    s = "\\begin{tikzpicture}\n" + charge(0, 0, 1, lab="$O$ : $q = 5{,}0$ nC", pos="below")
    for nom, x, y, anc in (("M_1", 2.5, 0, "north"), ("M_2", 5.0, 0, "north"), ("M_3", 0, 2.5, "east")):
        s += f"\\fill[otInk] ({x},{y}) circle (0.05);\n\\node[leg,anchor={anc}] at ({x + (-0.08 if anc == 'east' else 0)},{y - (0.08 if anc == 'north' else 0)}) {{${nom}$}};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.3,0) -- (5.0,0) (0,0.3) -- (0,2.5);\n"
    s += "\\node[legG,anchor=south] at (1.25,0.03) {$10$ cm};\n\\node[legG,anchor=south] at (3.75,0.03) {$10$ cm};\n"
    s += "\\node[legG,anchor=east] at (-0.1,1.25) {$10$ cm};\n"
    if cor:
        k = 1 / 2000
        s += f"\\draw[vec,otOrange!85!black] (2.5,0) -- ({2.5 + 4500 * k:.3f},0);\n\\node[legO,anchor=north] at (3.6,-0.08) {{$\\vec E_1$}};\n"
        s += f"\\draw[vec,otOrange!85!black] (5.0,0) -- ({5.0 + 1125 * k:.3f},0);\n\\node[legO,anchor=south] at ({5.0 + 1125 * k / 2:.3f},0.08) {{$\\vec E_2$}};\n"
        s += f"\\draw[vec,otOrange!85!black] (0,2.5) -- (0,{2.5 + 4500 * k:.3f});\n\\node[legO,anchor=west] at (0.08,{2.5 + 4500 * k / 2:.3f}) {{$\\vec E_3$}};\n"
        s += "\\node[legG,anchor=west,align=left] at (1.6,3.2) {échelle : $1$ cm\\\\pour $2\\,000\\ \\mathrm{V\\cdot m^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_points"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 8 : pendule électrostatique
def pendule(cor=False):
    a = radians(10)
    L = 3.2
    bx, by = L * sin(a), 3.4 - L * cos(a)
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!30] (-0.8,3.4) rectangle (0.8,3.55);\n\\draw[otInk!70,line width=0.6pt] (-0.8,3.4) -- (0.8,3.4);\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (0,3.4) -- (0,2.1);\n"
    s += f"\\draw[otInk!80,line width=0.7pt] (0,3.4) -- ({bx:.3f},{by:.3f});\n"
    s += "\\draw[otInk!70,line width=0.5pt] (0,2.6) arc[start angle=-90,end angle=-80,radius=0.8];\n"
    s += "\\node[leg,anchor=west] at (0.2,2.55) {$\\alpha$};\n"
    s += f"\\shade[ball color=otRed!60] ({bx:.3f},{by:.3f}) circle (0.14);\n"
    s += f"\\shade[ball color=otRed!60] ({bx - 1.0:.3f},{by:.3f}) circle (0.3);\n"
    s += f"\\draw[otInk!70,line width=1.2pt] ({bx - 1.0:.3f},{by - 0.3:.3f}) -- ({bx - 1.0:.3f},{by - 1.2:.3f});\n"
    s += f"\\fill[otInk!40] ({bx - 1.4:.3f},{by - 1.3:.3f}) rectangle ({bx - 0.6:.3f},{by - 1.2:.3f});\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({bx:.3f},{by - 0.16:.3f}) -- ({bx:.3f},{by - 0.6:.3f});\n"
    s += f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({bx - 0.68:.3f},{by - 0.5:.3f}) -- ({bx:.3f},{by - 0.5:.3f});\n"
    s += f"\\node[legG,anchor=north] at ({bx - 0.34:.3f},{by - 0.53:.3f}) {{$d$}};\n"
    s += f"\\node[leg,anchor=north east] at ({bx - 1.32:.3f},{by - 0.2:.3f}) {{sphère fixe}};\n"
    if cor:
        s += f"\\draw[vec,otNavy] ({bx:.3f},{by:.3f}) -- ({bx:.3f},{by - 1.42:.3f});\n\\node[legN,anchor=west] at ({bx + 0.08:.3f},{by - 1.15:.3f}) {{$\\vec P$}};\n"
        s += f"\\draw[vec,otOrange!85!black] ({bx:.3f},{by:.3f}) -- ({bx + 0.25:.3f},{by:.3f});\n\\node[legO,anchor=west] at ({bx + 0.28:.3f},{by + 0.05:.3f}) {{$\\vec F_e$}};\n"
        tx, ty = -sin(a), cos(a)
        T = 1.42 / cos(a)
        s += f"\\draw[vec,otGreenDark] ({bx:.3f},{by:.3f}) -- ({bx + T * tx:.3f},{by + T * ty:.3f});\n"
        s += f"\\node[legV,anchor=west] at ({bx + 0.55 * T * tx + 0.08:.3f},{by + 0.55 * T * ty:.3f}) {{$\\vec T$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_pendule"] = pendule()
FIGURES["ex8_cor"] = pendule(cor=True)


# ====================================================================== exercice 9 : Terre et Lune
def terre_lune(cor=False):
    s = "\\begin{tikzpicture}\n" + terre(0, 0, 0.6, lab=False)
    s += "\\node[legN,anchor=north] at (0,-0.65) {Terre};\n"
    s += "\\shade[ball color=otMuted!40] (7.0,0) circle (0.22);\n\\node[legN,anchor=north] at (7.0,-0.65) {Lune};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,1.0) -- (7.0,1.0);\n"
    s += "\\node[legG,anchor=south] at (3.5,1.03) {$D = 3{,}84 \\times 10^{8}$ m};\n"
    xn = 7.0 * 9.01 / 10.01
    s += f"\\fill[otInk] ({xn:.3f},0) circle (0.05);\n\\node[leg,anchor=north] at ({xn:.3f},-0.1) {{$N$}};\n"
    s += "\\node[legG,anchor=north] at (3.5,-1.2) {échelle des distances respectée, pas celle des astres};\n"
    if cor:
        s += f"\\draw[vec,otNavy] ({xn:.3f},0) -- ({xn - 0.45:.3f},0);\n\\node[legN,anchor=south] at ({xn - 0.24:.3f},0.06) {{$\\vec g_T$}};\n"
        s += f"\\draw[vec,otOrange!85!black] ({xn:.3f},0) -- ({xn + 0.45:.3f},0);\n\\node[legO,anchor=south] at ({xn + 0.22:.3f},0.06) {{$\\vec g_L$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_terre_lune"] = terre_lune()
FIGURES["ex9_cor"] = terre_lune(cor=True)


# ====================================================================== exercice 11 : satellites, g en fonction de l'altitude
def satellites():
    s = "\\begin{tikzpicture}\n" + terre(0, 0, 1.0)
    for r, nom, a, ylab in ((2.1, "GPS : $20\\,200$ km", 60, 1.9), (1.35, "ISS : $400$ km", 30, 1.1),
                            (2.8, "géostationnaire :\\\\$35\\,800$ km", 5, 0.25)):
        s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (0,0) circle ({r});\n"
        x, y = r * cos(radians(a)), r * sin(radians(a))
        s += f"\\fill[otNavy] ({x:.3f},{y:.3f}) circle (0.07);\n"
        s += leader(x + 0.07, y, 3.3, ylab, nom)
    s += "\\node[legG,anchor=north] at (0,-2.9) {échelle non respectée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_satellites"] = satellites()
GM, RT = 6.67e-11 * 5.97e24, 6.37e6


def courbe_g():
    corps = f"\\addplot[otNavy,line width=1.1pt,domain=0:40000,samples=160] {{{GM:.4e}/(({RT:.4e}+1000*x)^2)}};\n".replace("e+", "e")
    pos = {400: (2500, 8.7, "west"), 20200: (21000, 3.2, "south west"), 35786: (39500, 1.2, "south east")}
    for h, nom in ((400, "ISS"), (20200, "GPS"), (35786, "géostationnaire")):
        g = GM / (RT + 1000 * h) ** 2
        xl, yl, anc = pos[h]
        corps += f"\\fill[otOrange] (axis cs:{h},{g:.3f}) circle (2.2pt);\n"
        if h != 400:
            xf = xl if h == 20200 else h
            corps += f"\\draw[otMuted,line width=0.4pt] (axis cs:{h},{g + 0.15:.3f}) -- (axis cs:{xf},{yl - 0.05:.2f});\n"
        val = str(round(g, 2)).replace('.', '{,}')
        sep = " :\\\\" if h == 35786 else " : "
        corps += f"\\node[legO,anchor={anc},align=center,fill=white,inner sep=1pt] at (axis cs:{xl},{yl}) {{{nom}{sep}${val}$}};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7.2cm, height=4.8cm, xmin=0, xmax=40000, ymin=0, ymax=10.5, xtick={0,10000,20000,30000,40000}, "
        "xticklabels={$0$,$10\\,000$,$20\\,000$,$30\\,000$,$40\\,000$}, scaled x ticks=false, ytick={0,2,...,10}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$h$ (km)}, ylabel={$g$ ($\\mathrm{N\\cdot kg^{-1}}$)}]\n" + corps + "\\end{axis}\n")


FIGURES["ex11_cor"] = courbe_g()


# ====================================================================== exercice 12 : électrofiltre
def electrofiltre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[plaque] (0,0) rectangle (0.18,3.2);\n\\filldraw[plaque] (2.6,0) rectangle (2.78,3.2);\n"
    s += "\\node[legR,anchor=north] at (0.09,-0.05) {plaque $+$};\n\\node[legN,anchor=north] at (2.69,-0.05) {plaque $-$};\n"
    for y in (0.35, 1.05, 2.15, 2.85):
        s += f"\\draw[ligne,otNavy!35,-{{Stealth[length=1.6mm]}}] (0.22,{y:.2f}) -- (2.56,{y:.2f});\n"
    s += "\\draw[otMuted,line width=1.0pt,-{Stealth[length=2.4mm]}] (1.39,-0.95) -- (1.39,-0.15);\n"
    s += "\\node[legG,anchor=north] at (1.39,-0.95) {fumées chargées de poussières};\n"
    for x, y in ((0.7, 1.5), (2.0, 2.55), (2.15, 1.6), (1.8, 0.7)):
        s += f"\\fill[otInk!80] ({x:.2f},{y:.2f}) circle (0.06);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0.18,3.45) -- (2.6,3.45);\n"
    s += "\\node[legG,anchor=south] at (1.39,3.48) {$d = 20$ cm};\n"
    s += "\\node[leg,anchor=west] at (3.0,3.0) {$U = 40$ kV};\n"
    s += leader(2.2, 1.6, 3.0, 2.0, "poussière chargée\\\\négativement")
    if cor:
        s += "\\draw[vec,otGreenDark] (0.5,2.5) -- (1.2,2.5);\n\\node[legV,anchor=west] at (1.22,2.5) {$\\vec E$};\n"
        s += "\\draw[vec,otOrange!85!black] (2.1,1.6) -- (1.4,1.6);\n\\node[legO,anchor=east] at (1.38,1.6) {$\\vec F_e$};\n"
        s += "\\node[legG,anchor=west,align=left] at (3.0,0.7) {poids : environ\\\\$3\\,000$ fois plus faible};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_electrofiltre"] = electrofiltre()
FIGURES["ex12_cor"] = electrofiltre(cor=True)


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 2, question 5 : le vecteur unitaire u_AB (de A vers B) et F_A/B = -0,60 u_AB, de sens opposé
def ex2_u_cor():
    s = "\\begin{tikzpicture}\n"
    s += charge(0, 0, 1, lab="$A$") + charge(5.0, 0, -1, lab="$B$")
    s += vecteur(0.25, 0, 0.9, 0, "otNavy") + "\\node[legN,anchor=north] at (0.7,-0.1) {$\\vec u_{AB}$};\n"
    s += vecteur(4.75, 0, -1.5, 0, "otOrange!85!black") + "\\node[legO,anchor=south] at (4.0,0.08) {$\\vec F_{A/B}$};\n"
    s += "\\node[legO,anchor=north] at (2.5,-0.75) {$\\vec F_{A/B} = -0{,}60\\,\\vec u_{AB}$ (en N) : sens opposé à $\\vec u_{AB}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_u_cor"] = ex2_u_cor()
