# -*- coding: utf-8 -*-
"""Figures de la notion « Description d'un fluide au repos » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Modèle microscopique d'un gaz, forces pressantes, seringue et loi de Mariotte, colonne de liquide et loi
fondamentale de la statique des fluides, situations des exercices (fenêtre, manomètre, plongeur, Torricelli,
tube en U, bouteille, barrage, capteur, presse hydraulique, ludion). Valeurs des graphiques calculées.
"""
import random
from math import cos, sin, radians

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}
EAU = "cyan!18"
FPRESS = "otOrange!85!black"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def leader(xa, ya, xt, yt, txt, anc="west", style="leg"):
    al = "left" if anc == "west" else "right" if anc == "east" else "center"
    dx = 0.03 if anc == "west" else -0.03 if anc == "east" else 0
    return (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
            f"\\node[{style},anchor={anc},align={al}] at ({xt + dx:.2f},{yt:.2f}) {{{txt}}};\n")


# ====================================================================== modèle microscopique d'un gaz
def boite_gaz(x0, n, vit, titre, graine=3, w=2.6):
    rnd = random.Random(graine)
    s = f"\\draw[otInk!70,line width=0.9pt] ({x0:.2f},0) rectangle ({x0 + w:.2f},2.2);\n"
    pts = []
    dmin = 0.16 if w > 2 else 0.09
    while len(pts) < n:
        x, y = x0 + 0.2 + (w - 0.4) * rnd.random(), 0.25 + 1.7 * rnd.random()
        if all((x - a) ** 2 + (y - b) ** 2 > dmin for a, b in pts):
            pts.append((x, y))
    for x, y in pts:
        a = radians(rnd.uniform(0, 360))
        L = vit * rnd.uniform(0.7, 1.1)
        cx, cy = cos(a), sin(a)
        if not (x0 + 0.1 < x + L * cx < x0 + w - 0.1):
            cx = -cx
        if not (0.1 < y + L * cy < 2.1):
            cy = -cy
        s += f"\\draw[otNavy!70,line width=0.7pt,-{{Stealth[length=1.4mm]}}] ({x:.3f},{y:.3f}) -- ({x + L * cx:.3f},{y + L * cy:.3f});\n"
        s += f"\\shade[ball color=otOrange!70] ({x:.3f},{y:.3f}) circle (0.07);\n"
    s += f"\\node[legN,anchor=north,align=center] at ({x0 + w / 2:.2f},-0.1) {{{titre}}};\n"
    return s


FIGURES["c_micro"] = tikz(boite_gaz(0, 12, 0.32, "gaz : molécules\\\\éloignées, en\\\\mouvement désordonné"),
                          "\\begin{scope}[xshift=3.6cm]\n" + "".join(
                              f"\\shade[ball color=cyan!50!blue] ({0.2 + 0.24 * i:.2f},{0.18 + 0.24 * j:.2f}) circle (0.11);\n"
                              for i in range(11) for j in range(5)) +
                          "\\draw[otInk!70,line width=0.9pt] (0,2.2) -- (0,0) -- (2.6,0) -- (2.6,2.2);\n"
                          "\\node[legN,anchor=north,align=center] at (1.3,-0.1) {liquide : molécules\\\\au contact les unes\\\\des autres};\n"
                          "\\end{scope}\n")
FIGURES["en1_boites"] = tikz(boite_gaz(0, 10, 0.22, "récipient A", 5), boite_gaz(3.4, 10, 0.45, "récipient B", 5))
FIGURES["ex1_cor"] = tikz(boite_gaz(0, 10, 0.22, "A : volume $V$", 5),
                          boite_gaz(3.4, 10, 0.22, "volume $V/2$ :\\\\chocs deux fois\\\\plus fréquents", 8, w=1.3))


# ====================================================================== forces pressantes
def forces_pressantes():
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[{EAU}] (0,0) rectangle (3.2,2.4);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0,2.8) -- (0,0) -- (3.2,0) -- (3.2,2.8);\n"
    s += "\\draw[otNavy!60,line width=0.5pt] (0,2.4) -- (3.2,2.4);\n"
    for y, L in ((2.0, 0.25), (1.3, 0.5), (0.6, 0.75)):
        s += f"\\draw[vec,{FPRESS}] (0.02,{y:.2f}) -- ({-L:.2f},{y:.2f});\n"
        s += f"\\draw[vec,{FPRESS}] (3.18,{y:.2f}) -- ({3.2 + L:.2f},{y:.2f});\n"
    for x in (0.8, 1.6, 2.4):
        s += f"\\draw[vec,{FPRESS}] ({x:.2f},0.02) -- ({x:.2f},-0.85);\n"
    s += "\\node[legO,anchor=west,align=left] at (4.15,1.3) {forces pressantes :\\\\perpendiculaires\\\\aux parois, plus\\\\grandes en profondeur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_forces"] = forces_pressantes()


# ====================================================================== seringue et capteur
def seringue(V=None):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (0,0) rectangle (4.0,0.8);\n"
    s += "\\fill[otSky] (0.02,0.02) rectangle (2.4,0.78);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!70] (2.4,0.02) rectangle (2.6,0.78);\n"
    s += "\\draw[otInk!70,line width=1.4pt] (2.6,0.4) -- (4.9,0.4);\n\\filldraw[fill=otInk!35,draw=otInk!70] (4.9,0.05) rectangle (5.05,0.75);\n"
    for k in range(9):
        x = 0.2 + 0.4 * k
        s += f"\\draw[otInk!60,line width=0.4pt] ({x:.2f},0.8) -- ({x:.2f},{0.95 if k % 2 == 0 else 0.88:.2f});\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.3) -- (-0.6,0.3) (0,0.5) -- (-0.6,0.5);\n"
    s += "\\filldraw[fill=otNavy!15,draw=otNavy,line width=0.8pt] (-2.9,-0.15) rectangle (-0.6,0.95);\n"
    s += "\\node[legN,align=center] at (-1.75,0.4) {capteur de\\\\pression};\n"
    s += leader(1.2, 0.4, 1.2, -0.45, "air emprisonné", "north")
    s += leader(4.0, 0.4, 4.3, -0.45, "piston", "north")
    if V:
        s += f"\\node[legG,anchor=south] at (2.0,1.0) {{graduations : volume $V$ en mL}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_seringue"] = seringue(True)
FIGURES["en4_seringue"] = seringue(True)

V4 = [60, 50, 40, 30, 20]
P4 = [1010, 1212, 1515, 2020, 3030]


def courbe_mariotte(cor=False):
    corps = "\\addplot[only marks,mark=*,mark size=2pt,otNavy] coordinates {" + " ".join(f"({1000 / v:.2f},{p})" for v, p in zip(V4, P4)) + "};\n"
    if cor:
        corps += "\\addplot[otOrange!85!black,line width=1.0pt,domain=0:55] {60.6*x};\n"
        corps += "\\node[legO,anchor=north west,fill=white,inner sep=1pt] at (axis cs:7,3150) {droite passant par\\\\l’origine : $P \\times V$ constant};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=5cm, xmin=0, xmax=55, ymin=0, ymax=3500, xtick={0,10,...,50}, ytick={0,500,...,3500}, "
        "scaled y ticks=false, yticklabels={$0$,$500$,$1\\,000$,$1\\,500$,$2\\,000$,$2\\,500$,$3\\,000$,$3\\,500$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\dfrac{1}{V}$ ($\\mathrm{L^{-1}}$)}, ylabel={$P$ (hPa)}]\n" + corps + "\\end{axis}\n")


FIGURES["c_mariotte"] = courbe_mariotte(True)
FIGURES["ex4_cor"] = courbe_mariotte(True)


# ====================================================================== colonne de liquide : loi de la statique
def colonne(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[{EAU}] (0,0) rectangle (2.6,3.0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0,3.4) -- (0,0) -- (2.6,0) -- (2.6,3.4);\n"
    s += "\\draw[otNavy!60,line width=0.6pt] (0,3.0) -- (2.6,3.0);\n"
    s += "\\draw[otInk!70,line width=0.6pt,-{Stealth[length=2mm]}] (3.3,0.0) -- (3.3,3.6);\n\\node[leg,anchor=west] at (3.35,3.55) {$z$};\n"
    for nom, x, z in (("A", 0.9, 2.2), ("B", 0.9, 0.8), ("C", 1.9, 0.8)):
        s += f"\\fill[otInk] ({x},{z}) circle (0.05);\n\\node[leg,anchor=south west] at ({x + 0.02},{z + 0.02}) {{${nom}$}};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.9,2.2) -- (3.3,2.2) (0.9,0.8) -- (3.3,0.8);\n"
    s += "\\node[leg,anchor=west] at (3.4,2.2) {$z_A$};\n\\node[leg,anchor=west] at (3.4,0.8) {$z_B$};\n"
    s += "\\node[legG,anchor=south] at (1.3,3.42) {air : $P_{\\text{atm}}$};\n"
    if cor:
        s += "\\draw[otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (4.1,0.8) -- (4.1,2.2);\n"
        s += "\\node[legO,anchor=west,align=left] at (4.2,1.5) {$P_B - P_A = \\rho g (z_A - z_B)$};\n"
        s += "\\node[legG,anchor=north] at (1.4,-0.1) {$B$ et $C$ à la même hauteur : $P_B = P_C$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_statique"] = colonne(True)


# ====================================================================== exercice 2 : fenêtre
def fenetre():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otSky,draw=otInk!70,line width=1.2pt] (0,0) rectangle (2.4,1.6);\n"
    s += "\\draw[otInk!50,line width=0.6pt] (1.2,0) -- (1.2,1.6);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.3) -- (2.4,-0.3);\n"
    s += "\\node[legG,anchor=north] at (1.2,-0.35) {$1{,}20$ m};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.3,0) -- (-0.3,1.6);\n"
    s += "\\node[legG,anchor=east] at (-0.35,0.8) {$0{,}80$ m};\n"
    s += "\\node[legN,anchor=west,align=left] at (2.7,1.2) {air extérieur :\\\\$P = 1{,}013 \\times 10^{5}$ Pa};\n"
    s += "\\node[legN,anchor=west,align=left] at (2.7,0.35) {air intérieur :\\\\même pression};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_fenetre"] = fenetre()


def fenetre_cor():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky] (-0.06,0) rectangle (0.06,2.4);\n\\draw[otInk!70,line width=1.0pt] (-0.06,0) rectangle (0.06,2.4);\n"
    for y in (0.5, 1.2, 1.9):
        s += f"\\draw[vec,{FPRESS}] (-1.1,{y:.2f}) -- (-0.08,{y:.2f});\n\\draw[vec,{FPRESS}] (1.1,{y:.2f}) -- (0.08,{y:.2f});\n"
    s += "\\node[legO,anchor=south east] at (-0.2,2.45) {extérieur};\n\\node[legO,anchor=south west] at (0.2,2.45) {intérieur};\n"
    s += "\\node[legG,anchor=north,align=center] at (0,-0.1) {vitre vue de profil : deux forces\\\\pressantes égales et opposées};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor"] = fenetre_cor()


# ====================================================================== exercice 3 : manomètre
def manometre(val, cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=1.2pt] (0,0) circle (1.4);\n"
    for k in range(0, 41):
        v = k / 10
        a = radians(225 - 270 * v / 4)
        r1 = 1.2 if k % 5 else 1.08
        s += f"\\draw[otInk!70,line width={0.8 if k % 5 == 0 else 0.4}pt] ({1.3 * cos(a):.3f},{1.3 * sin(a):.3f}) -- ({r1 * cos(a):.3f},{r1 * sin(a):.3f});\n"
        if k % 10 == 0:
            s += f"\\node[leg] at ({1.68 * cos(a):.3f},{1.68 * sin(a):.3f}) {{${k // 10}$}};\n"
    s += "\\node[legG] at (0,-0.55) {bar};\n"
    a = radians(225 - 270 * val / 4)
    s += f"\\draw[otRed!85,line width=1.4pt] (0,0) -- ({1.15 * cos(a):.3f},{1.15 * sin(a):.3f});\n\\fill[otInk] (0,0) circle (0.07);\n"
    s += "\\node[legG,anchor=north,align=center] at (0,-1.5) {manomètre d’une station de gonflage :\\\\il indique la surpression};\n"
    if cor:
        s += f"\\node[legO,anchor=west,align=left] at (2.0,0.9) {{lecture :\\\\${str(val).replace('.', '{,}')}$ bar}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_manometre"] = manometre(2.2)
FIGURES["ex3_cor"] = manometre(2.2, cor=True)


# ====================================================================== exercice 5 : plongeur
def plongeur():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[cyan!12] (0,0) rectangle (4.2,3.0);\n\\draw[otNavy!60,line width=0.8pt] (0,3.0) -- (4.2,3.0);\n"
    s += "\\node[legN,anchor=south west] at (0.05,3.02) {surface : $P_0 = 1{,}013 \\times 10^{5}$ Pa};\n"
    s += "\\fill[otInk!50] (1.6,1.0) ellipse (0.45 and 0.13);\n\\fill[otInk!60] (2.0,1.03) circle (0.1);\n"
    s += "\\fill[otInk!50] (1.1,1.0) -- (0.85,0.9) -- (0.85,1.1) -- cycle;\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (3.4,3.0) -- (3.4,1.0);\n"
    s += "\\node[legG,anchor=west] at (3.45,2.0) {$h = 20$ m};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (2.15,1.0) -- (3.4,1.0);\n"
    s += "\\node[legN,anchor=north] at (1.6,0.8) {plongeur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_plongeur"] = plongeur()


def courbe_profondeur():
    corps = "\\addplot[otNavy,line width=1.1pt,domain=0:40] {1.013+0.1004*x};\n"
    corps += "\\fill[otOrange] (axis cs:20,3.02) circle (2.2pt);\n"
    corps += "\\node[legO,anchor=south east,fill=white,inner sep=1pt] at (axis cs:19,3.15) {$20$ m : $3{,}0 \\times 10^{5}$ Pa};\n"
    corps += "\\node[legG,anchor=north west,fill=white,inner sep=1pt] at (axis cs:21,2.1) {$+1$ bar environ\\\\tous les $10$ m};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=40, ymin=0, ymax=5.5, xtick={0,10,...,40}, ytick={0,1,...,5}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$h$ (m)}, ylabel={$P$ ($10^{5}$ Pa)}]\n" + corps + "\\end{axis}\n")


FIGURES["ex5_cor"] = courbe_profondeur()


# ====================================================================== exercice 6 : baromètre de Torricelli
def torricelli(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!35] (-1.2,0) rectangle (1.2,0.5);\n\\draw[otInk!70,line width=0.9pt] (-1.2,0.8) -- (-1.2,0) -- (1.2,0) -- (1.2,0.8);\n"
    s += "\\fill[otInk!35] (-0.15,0.2) rectangle (0.15,3.2);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (-0.17,0.2) -- (-0.17,4.0) arc[start angle=180,end angle=0,radius=0.17] -- (0.17,0.2);\n"
    s += "\\node[legG,anchor=west,align=left] at (0.35,3.75) {vide};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.6,0.5) -- (-0.6,3.2);\n"
    s += "\\node[legG,anchor=east] at (-0.65,1.85) {$h$};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.6,3.2) -- (-0.15,3.2);\n"
    s += leader(0.8, 0.3, 1.5, 0.6, "cuve de mercure")
    s += "\\fill[otInk] (0,0.5) circle (0.045);\n\\node[leg,anchor=north west] at (0.18,0.48) {$A$};\n" if cor else ""
    s += "\\fill[otInk] (0.9,0.5) circle (0.045);\n\\node[leg,anchor=south] at (0.9,0.55) {$B$};\n" if cor else ""
    s += "\\fill[otInk] (0,3.2) circle (0.045);\n\\node[leg,anchor=west] at (0.2,3.2) {$S$};\n" if cor else ""
    if cor:
        s += "\\node[legO,anchor=west,align=left] at (1.5,2.0) {$P_A = P_B = P_{\\text{atm}}$\\\\$P_S = 0$ (vide)\\\\$P_{\\text{atm}} = \\rho g h$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_torricelli"] = torricelli()
FIGURES["ex6_cor"] = torricelli(cor=True)


# ====================================================================== exercice 7 : tube en U
def tube_u(cor=False):
    s = "\\begin{tikzpicture}\n"
    # eau dans le fond et la branche droite, huile dans la branche gauche
    s += "\\fill[cyan!18] (0,0.3) arc[start angle=180,end angle=360,radius=1.0] -- (2.0,3.36) -- (1.6,3.36) -- (1.6,0.3) arc[start angle=360,end angle=180,radius=0.6] -- (0.4,1.2) -- (0,1.2) -- cycle;\n"
    s += "\\fill[yellow!35] (0,1.2) rectangle (0.4,3.6);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (0,4.0) -- (0,0.3) arc[start angle=180,end angle=360,radius=1.0] -- (2.0,4.0);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (0.4,4.0) -- (0.4,0.3) arc[start angle=180,end angle=360,radius=0.6] -- (1.6,4.0);\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.4,1.2) -- (2.5,1.2);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.3,1.2) -- (-0.3,3.6);\n"
    s += "\\node[legG,anchor=east] at (-0.35,2.4) {$h_h = 12{,}0$ cm};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (2.3,1.2) -- (2.3,3.36);\n"
    s += "\\node[legG,anchor=west] at (2.35,2.28) {$h_e = 10{,}8$ cm};\n"
    s += leader(0.2, 3.3, -0.6, 3.9, "huile", "east")
    s += leader(1.8, 3.1, 2.6, 3.75, "eau", "west")
    if cor:
        s += "\\fill[otInk] (0.2,1.2) circle (0.045);\n\\node[leg,anchor=north] at (0.2,1.15) {$A$};\n"
        s += "\\fill[otInk] (1.8,1.2) circle (0.045);\n\\node[leg,anchor=north] at (1.8,1.15) {$B$};\n"
        s += "\\node[legO,anchor=north,align=center] at (1.0,-0.85) {$A$ et $B$ dans l’eau, à la même hauteur :\\\\$P_A = P_B$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_tube"] = tube_u()
FIGURES["ex7_cor"] = tube_u(cor=True)


# ====================================================================== exercice 8 : bouteille de plongée
def bouteille():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!30,draw=otInk!75,line width=0.9pt] (0,0) -- (0,2.6) arc[start angle=180,end angle=0,radius=0.5] -- (1.0,0) -- cycle;\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75] (0.4,3.1) rectangle (0.6,3.45);\n\\filldraw[fill=otInk!25,draw=otInk!75] (0.3,3.45) rectangle (0.7,3.6);\n"
    s += "\\node[leg,align=center] at (0.5,1.3) {$12$ L};\n"
    s += "\\node[legN,anchor=west,align=left] at (1.3,2.2) {air comprimé :\\\\$P = 200$ bar};\n"
    s += "\\node[legG,anchor=west,align=left] at (1.3,1.0) {réserve de sécurité :\\\\remonter à $50$ bar};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_bouteille"] = bouteille()


def barres_air():
    s = "\\begin{tikzpicture}\n"
    vals = [("à la surface ($1$ bar)", 20), ("à $10$ m ($2$ bar)", 40), ("à $20$ m ($3$ bar)", 60)]
    for i, (nom, v) in enumerate(vals):
        y = -0.6 * i
        s += f"\\fill[otNavy!55] (0,{y - 0.2:.2f}) rectangle ({v * 0.06:.2f},{y + 0.2:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n\\node[leg,anchor=west] at ({v * 0.06 + 0.06:.2f},{y:.2f}) {{${v}$ L/min}};\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,0.32) -- (0,-1.52);\n"
    s += "\\node[legN,anchor=south west] at (-3.0,0.4) {air puisé dans la bouteille, compté à $1$ bar};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = barres_air()


# ====================================================================== exercice 9 : barrage
def barrage(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[cyan!15] (0,0) rectangle (3.0,3.0);\n\\draw[otNavy!60,line width=0.8pt] (0,3.0) -- (3.0,3.0);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.9pt] (3.0,0) -- (3.0,3.4) -- (3.5,3.4) -- (4.6,0) -- cycle;\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-0.2,0) -- (5.0,0);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0.4,3.0) -- (0.4,0);\n"
    s += "\\node[legG,anchor=west] at (0.45,1.5) {$50$ m};\n"
    s += "\\node[legN,anchor=south] at (1.5,3.05) {retenue d’eau};\n\\node[legN,anchor=south] at (3.5,3.45) {barrage};\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!80] (2.95,0.15) rectangle (3.05,0.65);\n"
    s += leader(3.05, 0.4, 4.8, 0.9, "vanne de\\\\fond")
    if cor:
        for y in (0.5, 1.2, 1.9, 2.6):
            L = 0.22 * (3.0 - y) + 0.08
            s += f"\\draw[vec,{FPRESS}] ({2.98 - L * 2.2:.2f},{y:.2f}) -- (2.98,{y:.2f});\n"
        s += "\\node[legO,anchor=north,align=center] at (2.2,-0.1) {forces pressantes de l’eau :\\\\plus grandes en profondeur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_barrage"] = barrage()
FIGURES["ex9_cor"] = barrage(cor=True)


# ====================================================================== exercice 10 : capteur dans une éprouvette
def capteur():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[cyan!18] (0,0) rectangle (1.2,4.0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0,4.4) -- (0,0) -- (1.2,0) -- (1.2,4.4);\n\\draw[otNavy!60,line width=0.6pt] (0,4.0) -- (1.2,4.0);\n"
    s += "\\draw[otInk!80,line width=1.2pt] (0.6,4.8) -- (0.6,1.6);\n\\filldraw[fill=otNavy!40,draw=otInk!80] (0.45,1.45) rectangle (0.75,1.6);\n"
    s += "\\draw[otInk!70,line width=0.6pt] (0.6,4.8) -- (1.8,4.8) -- (1.8,4.6);\n"
    s += "\\filldraw[fill=otNavy!12,draw=otNavy,line width=0.8pt] (1.4,4.0) rectangle (4.5,4.6);\n\\node[legN] at (2.95,4.3) {microcontrôleur};\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.3,4.0) -- (-0.3,1.6);\n"
    s += "\\node[legG,anchor=east] at (-0.35,2.8) {profondeur $p$};\n"
    s += leader(0.75, 1.52, 1.6, 1.2, "capteur de pression\\\\(au bout d’un tube)")
    return s + "\\end{tikzpicture}"


FIGURES["en10_capteur"] = capteur()
D10 = [0, 10, 20, 30, 40]
P10 = [1013, 1023, 1033, 1042, 1052]


def courbe_capteur():
    corps = "\\addplot[only marks,mark=*,mark size=2pt,otNavy] coordinates {" + " ".join(f"({d},{p})" for d, p in zip(D10, P10)) + "};\n"
    corps += "\\addplot[otOrange!85!black,line width=1.0pt,domain=0:45] {1013+0.975*x};\n"
    corps += "\\node[legO,anchor=north west,fill=white,inner sep=1pt] at (axis cs:2,1056) {pente : $0{,}975$ hPa/cm\\\\soit $9{,}75 \\times 10^{3}$ Pa/m};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=45, ymin=1005, ymax=1060, xtick={0,10,...,40}, ytick={1010,1020,...,1060}, "
        "scaled y ticks=false, yticklabels={$1\\,010$,$1\\,020$,$1\\,030$,$1\\,040$,$1\\,050$,$1\\,060$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$p$ (cm)}, ylabel={$P$ (hPa)}]\n" + corps + "\\end{axis}\n")


FIGURES["ex10_cor"] = courbe_capteur()


# ====================================================================== exercice 11 : élévateur hydraulique
def presse(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[yellow!30] (0,0) rectangle (5.0,0.6);\n\\fill[yellow!30] (0.2,0.6) rectangle (0.7,2.0);\n\\fill[yellow!30] (2.6,0.6) rectangle (4.8,1.6);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (0.2,2.6) -- (0.2,0.6) -- (0,0.6) -- (0,0) -- (5.0,0) -- (5.0,0.6) -- (4.8,0.6) -- (4.8,2.4);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (0.7,2.6) -- (0.7,0.6) -- (2.6,0.6) -- (2.6,2.4);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!80] (0.2,2.0) rectangle (0.7,2.15);\n\\filldraw[fill=otInk!40,draw=otInk!80] (2.6,1.6) rectangle (4.8,1.78);\n"
    s += "\\filldraw[fill=otRed!45,draw=otInk!70] (2.9,1.78) rectangle (4.5,2.25);\n\\fill[otInk!70] (3.2,1.78) circle (0.12) (4.2,1.78) circle (0.12);\n"
    s += "\\node[leg,anchor=south] at (0.45,3.35) {petit piston $S_1$};\n\\node[leg,anchor=south] at (3.7,2.45) {grand piston $S_2$};\n"
    s += leader(1.6, 0.3, 1.6, -0.45, "huile", "north")
    if cor:
        s += "\\draw[vec,otOrange!85!black] (0.45,3.25) -- (0.45,2.18);\n\\node[legO,anchor=east] at (0.38,2.95) {$\\vec F_1$};\n"
        s += "\\draw[vec,otGreenDark] (3.7,1.0) -- (3.7,1.55);\n\\node[legV,anchor=west] at (3.75,1.2) {$\\vec F_2$};\n"
        s += "\\node[legO,anchor=north,align=center] at (2.5,-1.05) {même pression sous les deux pistons :\\\\$\\dfrac{F_1}{S_1} = \\dfrac{F_2}{S_2}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_presse"] = presse()
FIGURES["ex11_cor"] = presse(cor=True)


# ====================================================================== exercice 12 : ludion
def ludion(presse=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[cyan!15] (0,0) rectangle (1.8,3.8);\n"
    s += "\\draw[otInk!75,line width=1.0pt] (0.6,4.6) -- (0.6,4.2) .. controls (0.6,4.0) and (0,3.9) .. (0,3.6) -- (0,0) -- (1.8,0) -- (1.8,3.6) .. controls (1.8,3.9) and (1.2,4.0) .. (1.2,4.2) -- (1.2,4.6);\n"
    s += "\\fill[otInk!50] (0.55,4.6) rectangle (1.25,4.75);\n"
    y = 1.0 if presse else 3.0
    h = 0.32 if presse else 0.45
    s += f"\\draw[otInk!75,line width=0.8pt] (0.7,{y + 0.6:.2f}) -- (0.7,{y:.2f}) -- (1.1,{y:.2f}) -- (1.1,{y + 0.6:.2f}) arc[start angle=0,end angle=180,radius=0.2];\n"
    s += f"\\fill[white] (0.72,{y + 0.6 - h:.2f}) rectangle (1.08,{y + 0.6:.2f});\n"
    s += f"\\node[legG,anchor=west] at (1.85,{y + 0.45:.2f}) {{bulle d’air}};\n"
    s += f"\\draw[otMuted,line width=0.4pt] (1.0,{y + 0.45:.2f}) -- (1.85,{y + 0.45:.2f});\n"
    if presse:
        s += "\\draw[vec,otOrange!85!black] (-0.7,2.0) -- (-0.05,2.0);\n\\draw[vec,otOrange!85!black] (2.5,2.0) -- (1.85,2.0);\n"
        s += "\\node[legO,anchor=north] at (0.9,-0.1) {on presse la bouteille : le ludion coule};\n"
    else:
        s += "\\node[legN,anchor=north] at (0.9,-0.1) {bouteille fermée, non pressée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_ludion"] = ludion()
FIGURES["ex12_cor"] = ludion(presse=True)
