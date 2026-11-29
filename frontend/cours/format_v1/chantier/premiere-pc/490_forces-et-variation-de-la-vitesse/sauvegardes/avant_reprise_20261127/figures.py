# -*- coding: utf-8 -*-
"""Figures de la notion « Forces et variation de la vitesse » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Chronophotographies calculées (positions exactes du mouvement), vecteurs vitesse et vecteurs variation de vitesse
construits à partir des positions, avec les échelles indiquées sur chaque figure.
"""
from math import cos, sin, radians, pi, exp

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}
CV, CDV, CF = "otNavy", "otOrange!85!black", "otGreenDark"
G = 9.8


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fl(x, d=2):
    return f"{x:.{d}f}".replace(".", "{,}")


def fleche(x, y, dx, dy, c, lab=None, anc=None, style="leg"):
    s = f"\\draw[vec,{c}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"
    if lab:
        s += f"\\node[{style},text={c},anchor={anc or 'south'}] at ({x + dx:.3f},{y + dy:.3f}) {{{lab}}};\n"
    return s


def echelle(x, y, L, txt):
    return (f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x + L:.2f},{y:.2f});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y - 0.07:.2f}) -- ({x:.2f},{y + 0.07:.2f}) ({x + L:.2f},{y - 0.07:.2f}) -- ({x + L:.2f},{y + 0.07:.2f});\n"
            f"\\node[legG,anchor=north] at ({x + L / 2:.2f},{y - 0.08:.2f}) {{{txt}}};\n")


def tir(v0x, v0y, tau, n, h=0.0):
    return [(v0x * i * tau, h + v0y * i * tau - 0.5 * G * (i * tau) ** 2) for i in range(n)]


def vit(P, i, tau):
    return ((P[i + 1][0] - P[i - 1][0]) / (2 * tau), (P[i + 1][1] - P[i - 1][1]) / (2 * tau))


# ====================================================================== tir oblique : chronophotographie
TIR = tir(3.0, 4.0, 0.10, 9)      # mètres
K_TIR = 3.0                        # cm de dessin par mètre
KV_TIR = 0.4                       # cm par m/s


def chrono_tir(vecs=(), dv=None):
    D = [(K_TIR * x, K_TIR * y) for x, y in TIR]
    s = "\\begin{tikzpicture}\n\\draw[otRule,line width=0.5pt] (-0.3,0) -- (7.6,0);\n"
    for i, (x, y) in enumerate(D):
        s += f"\\fill[otInk] ({x:.3f},{y:.3f}) circle (0.05);\n"
        if i in (0, 2, 3, 4, 5, 6, 8):
            if dv == i:      # Δv part vers le bas depuis ce point : nom à droite de la flèche
                s += f"\\node[leg,anchor=north west] at ({x + 0.1:.3f},{y - 0.02:.3f}) {{$M_{{{i}}}$}};\n"
            else:
                s += f"\\node[leg,anchor=north] at ({x:.3f},{y - 0.05:.3f}) {{$M_{{{i}}}$}};\n"
    for i in vecs:
        vx, vy = vit(TIR, i, 0.10)
        s += fleche(D[i][0], D[i][1], KV_TIR * vx, KV_TIR * vy, CV, f"$\\vec v_{{{i}}}$", "south west" if vy > 0 else "west")
    if dv:
        v1, v2 = vit(TIR, dv - 1, 0.10), vit(TIR, dv + 1, 0.10)
        s += fleche(D[dv][0], D[dv][1], KV_TIR * (v2[0] - v1[0]), KV_TIR * (v2[1] - v1[1]), CDV, f"$\\Delta\\vec v_{{{dv}}}$", "north")
    s += echelle(0.0, -0.75, 1.5, "$0{,}50$ m")
    s += "\\node[legG,anchor=north west] at (2.0,-0.62) {$\\tau = 0{,}10$ s ; vitesses : $1$ cm pour $2{,}5\\ \\mathrm{m\\cdot s^{-1}}$};\n" if (vecs or dv) else \
        "\\node[legG,anchor=north west] at (2.0,-0.62) {$\\tau = 0{,}10$ s};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chrono"] = chrono_tir(vecs=(3, 6))
FIGURES["en7_parabole"] = chrono_tir()
FIGURES["ex7_cor"] = chrono_tir(vecs=(3, 5), dv=4)


def construction(v1, v2, lab1, lab2, labdv, grille=False):
    s = "\\begin{tikzpicture}\n"
    if grille:
        s += f"\\draw[otRule,line width=0.4pt] (-0.5,-0.5) grid (5.5,3.0);\n"
    s += "\\fill[otInk] (0,0) circle (0.05);\n\\node[leg,anchor=north east] at (0,0) {$O$};\n"
    s += fleche(0, 0, v1[0], v1[1], CV, lab1, "north west" if v1[1] >= 0 else "west")
    s += fleche(0, 0, v2[0], v2[1], "otNavy!55", lab2, "north west" if v2[1] < 0 else "south east")
    if labdv:
        s += fleche(v1[0], v1[1], v2[0] - v1[0], v2[1] - v1[1], CDV)
        s += f"\\node[legO,anchor=west] at ({(v1[0] + v2[0]) / 2 + 0.08:.3f},{(v1[1] + v2[1]) / 2:.3f}) {{{labdv}}};\n"
    ymin = min(0, v1[1], v2[1])
    s += f"\\node[legG,anchor=north west] at (-0.4,{ymin - 0.6:.2f}) {{échelle : $1$ cm pour $1\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    return s + "\\end{tikzpicture}"


V3, V5 = vit(TIR, 3, 0.10), vit(TIR, 5, 0.10)
FIGURES["c_delta_v"] = construction(V3, V5, "$\\vec v_3$", "$\\vec v_5$", "$\\Delta\\vec v_4 = \\vec v_5 - \\vec v_3$")
FIGURES["en2_vecteurs"] = construction((4, 0), (3, 2), "$\\vec v_1$", "$\\vec v_2$", None, grille=True)
FIGURES["ex2_cor"] = construction((4, 0), (3, 2), "$\\vec v_1$", "$\\vec v_2$", "$\\Delta\\vec v$", grille=True)


# ====================================================================== mouvement circulaire uniforme
def cercle(cor=False, n=12, R=1.8, kv=0.6):
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (0,0) circle ({R});\n\\fill[otInk] (0,0) circle (0.05);\n\\node[leg,anchor=north] at (0,-0.05) {{$O$}};\n"
    P = [(R * cos(2 * pi * i / n), R * sin(2 * pi * i / n)) for i in range(n)]
    for x, y in P:
        s += f"\\fill[otInk] ({x:.3f},{y:.3f}) circle (0.05);\n"
    s += f"\\node[leg,anchor=north west] at ({P[0][0] + 0.05:.3f},{P[0][1] - 0.02:.3f}) {{$M_0$}};\n"
    s += f"\\node[leg,anchor=south west] at ({P[1][0] + 0.06:.3f},{P[1][1] + 0.04:.3f}) {{$M_1$}};\n"
    s += f"\\node[leg,anchor=south west] at ({P[2][0] + 0.06:.3f},{P[2][1] + 0.04:.3f}) {{$M_2$}};\n"
    t0, t2 = (0.0, 1.0), (-sin(radians(60)), cos(radians(60)))
    s += fleche(P[0][0], P[0][1], kv * t0[0], kv * t0[1], CV, "$\\vec v_0$", "west")
    s += fleche(P[2][0], P[2][1], kv * t2[0], kv * t2[1], CV, "$\\vec v_2$", "south east")
    if cor:
        x1, y1 = P[1]
        dvx, dvy = kv * (t2[0] - t0[0]), kv * (t2[1] - t0[1])
        s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({x1 + dvx:.3f},{y1 + dvy:.3f}) -- (0.08,0.05);\n"
        s += fleche(x1, y1, dvx, dvy, CDV)
        s += f"\\node[legO,anchor=south east] at ({x1 + dvx - 0.02:.3f},{y1 + dvy + 0.05:.3f}) {{$\\Delta\\vec v_1$}};\n"
        s += f"\\node[legO,anchor=north west,align=left] at ({R + 0.4:.2f},-0.5) {{$\\Delta\\vec v$ dirigé\\\\vers le centre $O$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_circulaire"] = cercle(cor=True)
FIGURES["en6_cercle"] = cercle()
FIGURES["ex6_cor"] = cercle(cor=True)


# ====================================================================== effets d'une force (résumé)
def effets():
    s = "\\begin{tikzpicture}\n"
    cas = [("$\\sum\\vec F = \\vec 0$", None, "vitesse constante\\\\(principe d’inertie)"),
           ("force dans le sens\\\\du mouvement", 0, "la vitesse\\\\augmente"),
           ("force de sens opposé\\\\au mouvement", 180, "la vitesse\\\\diminue"),
           ("force perpendiculaire\\\\au mouvement", 270, "la direction\\\\change")]
    for i, (titre, a, effet) in enumerate(cas):
        y = -1.45 * i
        s += f"\\node[leg,anchor=east,align=right] at (2.3,{y:.2f}) {{{titre}}};\n"
        s += f"\\shade[ball color=otMuted!50] (3.2,{y:.2f}) circle (0.12);\n"
        s += fleche(3.2, y + 0.35, 0.85, 0, CV, "$\\vec v$", "west")
        if a is not None:
            L = 0.65
            dx, dy = L * cos(radians(a)), L * sin(radians(a))
            x0, y0 = 3.2 + 0.13 * cos(radians(a)), y + 0.13 * sin(radians(a))
            s += fleche(x0, y0, dx, dy, CF)
            anc = {0: "west", 180: "north", 270: "west"}[a]
            if a == 180:
                dx, dy = dx / 2, -0.1
            s += f"\\node[legV,anchor={anc}] at ({x0 + dx + (0.02 if a == 270 else 0):.3f},{y0 + dy + (0.05 if a == 270 else 0):.3f}) {{$\\vec F$}};\n"
        s += f"\\node[legN,anchor=west,align=left] at (4.7,{y:.2f}) {{{effet}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_effets"] = effets()


# ====================================================================== exercice 1 : patineur
def patineur(cor=False):
    s = "\\begin{tikzpicture}\n\\draw[otRule,line width=0.5pt] (-0.3,0) -- (7.0,0);\n"
    for i in range(7):
        s += f"\\fill[otInk] ({1.1 * i:.2f},0) circle (0.05);\n\\node[leg,anchor=north] at ({1.1 * i:.2f},-0.05) {{$M_{i}$}};\n"
    s += echelle(0, 0.85, 1.1, "$0{,}50$ m")
    s += "\\node[legG,anchor=west] at (1.6,0.85) {$\\tau = 0{,}20$ s};\n"
    if cor:
        for i in (2, 4):
            s += fleche(1.1 * i, 0.3, 1.25, 0, CV, f"$\\vec v_{i}$", "west")
        s += "\\node[legG,anchor=north west] at (-0.3,-0.6) {vitesses : $1$ cm pour $2\\ \\mathrm{m\\cdot s^{-1}}$ ; $\\vec v_4 = \\vec v_2$, donc $\\Delta\\vec v_3 = \\vec 0$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_patineur"] = patineur()
FIGURES["ex1_cor"] = patineur(cor=True)


# ====================================================================== exercice 3 : chute verticale
Z3 = [4.9 * (0.05 * i) ** 2 for i in range(7)]   # mètres
K3 = 20.0                                          # cm de dessin par mètre


def chute(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.7,0.3) -- (-0.7,-6.6);\n\\node[leg,anchor=north] at (-0.7,-6.6) {$z$};\n"
    for i in range(6):
        y = -K3 * Z3[i]
        anc, dy = {0: ("south west", 0.01), 1: ("north west", -0.01)}.get(i, ("west", 0))
        s += f"\\shade[ball color=otOrange!70] (0,{y:.3f}) circle (0.09);\n\\node[leg,anchor={anc}] at (0.15,{y + dy:.3f}) {{$M_{i}$}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (2.2,0.3) {$\\tau = 0{,}050$ s\\\\positions : $1$ cm\\\\pour $5$ cm};\n"
    if cor:
        kv = 1.0
        for i in (2, 4):
            v = (Z3[i + 1] - Z3[i - 1]) / 0.10
            y = -K3 * Z3[i]
            s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.75,{y:.3f}) -- (1.3,{y:.3f});\n"
            s += fleche(1.3, y, 0, -kv * v, CV, f"$\\vec v_{i}$", "west")
        s += "\\node[legG,anchor=north west,align=left] at (2.2,-3.6) {vitesses : $1$ cm\\\\pour $1\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_chute"] = chute()
FIGURES["ex3_cor"] = chute(cor=True)


# ====================================================================== exercice 4 : freinage
def voiture(x):
    s = f"\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.7pt] ({x - 0.7:.2f},0.12) rectangle ({x + 0.7:.2f},0.5);\n"
    s += f"\\filldraw[fill=otNavy!25,draw=otInk!70,line width=0.7pt] ({x - 0.4:.2f},0.5) -- ({x - 0.25:.2f},0.78) -- ({x + 0.3:.2f},0.78) -- ({x + 0.45:.2f},0.5) -- cycle;\n"
    s += f"\\fill[otInk!80] ({x - 0.4:.2f},0.12) circle (0.13) ({x + 0.4:.2f},0.12) circle (0.13);\n"
    return s


def freinage(cor=False):
    kv = 0.1
    s = "\\begin{tikzpicture}\n\\draw[otInk!60,line width=0.8pt] (-1.2,0) -- (6.6,0);\n"
    s += voiture(0) + voiture(4.4)
    s += fleche(0, 1.1, 25 * kv, 0, CV) + "\\node[legN,anchor=south] at (1.25,1.15) {$\\vec v_1$ : $25\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    s += fleche(4.4, 1.1, 15 * kv, 0, CV) + "\\node[legN,anchor=south] at (5.15,1.15) {$\\vec v_2$ : $15\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    s += "\\node[legG,anchor=north] at (0,-0.1) {$t_1$};\n\\node[legG,anchor=north] at (4.4,-0.1) {$t_2 = t_1 + 2{,}0$ s};\n"
    s += "\\node[legG,anchor=north west] at (-1.2,-0.6) {vitesses : $1$ cm pour $10\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    if cor:
        s += fleche(4.4, 1.85, -10 * kv, 0, CDV) + "\\node[legO,anchor=west] at (4.5,1.85) {$\\Delta\\vec v$ : $10\\ \\mathrm{m\\cdot s^{-1}}$ vers l’arrière};\n"
        s += fleche(3.65, 0.32, -1.0, 0, CF) + "\\node[legV,anchor=south] at (3.15,0.36) {$\\sum\\vec F$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_voiture"] = freinage()
FIGURES["ex4_cor"] = freinage(cor=True)


# ====================================================================== exercice 5 : deux chariots
def chariot(y, m, kdv=None, lab=None):
    s = f"\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.7pt] (0,{y + 0.15:.2f}) rectangle (1.4,{y + 0.75:.2f});\n"
    s += f"\\fill[otInk!80] (0.3,{y + 0.15:.2f}) circle (0.12) (1.1,{y + 0.15:.2f}) circle (0.12);\n"
    s += f"\\node[leg] at (0.7,{y + 0.45:.2f}) {{${m}$ kg}};\n"
    s += f"\\draw[vec,{CF}] (-1.0,{y + 0.45:.2f}) -- (-0.02,{y + 0.45:.2f});\n\\node[legV,anchor=south] at (-0.5,{y + 0.5:.2f}) {{$\\vec F$}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (-1.2,{y:.2f}) -- (6.4,{y:.2f});\n"
    if kdv:
        s += fleche(1.55, y + 0.45, kdv, 0, CDV) + f"\\node[legO,anchor=west] at ({1.6 + kdv:.2f},{y + 0.45:.2f}) {{{lab}}};\n"
    return s


FIGURES["en5_chariots"] = tikz(chariot(0, 20), chariot(-1.4, 40),
                               "\\node[legG,anchor=north] at (1.8,-1.55) {même force $F = 200$ N pendant $0{,}50$ s};\n")
FIGURES["ex5_cor"] = tikz(chariot(0, 20, 2.0, "$\\Delta v = 5{,}0\\ \\mathrm{m\\cdot s^{-1}}$"),
                          chariot(-1.4, 40, 1.0, "$\\Delta v = 2{,}5\\ \\mathrm{m\\cdot s^{-1}}$"),
                          "\\node[legG,anchor=north] at (1.8,-1.55) {$\\Delta v$ : $1$ cm pour $2{,}5\\ \\mathrm{m\\cdot s^{-1}}$};\n")


# ====================================================================== exercice 8 : parachutiste
def v_para(t):
    if t <= 25:
        return 55 * (1 - exp(-9.8 * t / 55))
    return 5 + (55 * (1 - exp(-9.8 * 25 / 55)) - 5) * exp(-(t - 25) / 0.9)


def vt_parachute():
    corps = "\\addplot[otNavy,line width=1.1pt,domain=0:25,samples=100] {55*(1-exp(-9.8*x/55))};\n"
    corps += f"\\addplot[otNavy,line width=1.1pt,domain=25:40,samples=80] {{5+({v_para(25):.4f}-5)*exp(-(x-25)/0.9)}};\n"
    corps += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (axis cs:0,0) -- (axis cs:6,58.8);\n"
    for t, lab, anc in ((2, "A", "north west"), (14, "B", "south"), (32, "C", "south")):
        corps += f"\\fill[otOrange] (axis cs:{t},{v_para(t):.2f}) circle (2.2pt);\n\\node[legO,anchor={anc}] at (axis cs:{t + 0.6},{v_para(t) + (1.5 if anc == 'south' else 0):.2f}) {{{lab}}};\n"
    corps += "\\node[legG,anchor=south west,align=left,fill=white,inner sep=1pt] at (axis cs:26.5,30) {ouverture\\\\du parachute};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7.2cm, height=4.8cm, xmin=0, xmax=40, ymin=0, ymax=65, xtick={0,5,...,40}, ytick={0,10,...,60}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$t$ (s)}, ylabel={$v$ ($\\mathrm{m\\cdot s^{-1}}$)}]\n" + corps + "\\end{axis}\n")


FIGURES["en8_vt"] = vt_parachute()


def parachutiste_forces():
    s = "\\begin{tikzpicture}\n"
    for i, (nom, P, f, txt) in enumerate((("A", 1.4, 0.26, "frottements\\\\faibles :\\\\la vitesse\\\\augmente vite"),
                                          ("B", 1.4, 1.4, "frottements\\\\égaux au poids :\\\\vitesse\\\\constante"),
                                          ("C", 1.4, 2.2, "frottements plus\\\\grands que le\\\\poids : la vitesse\\\\diminue"))):
        x = 3.3 * i
        s += f"\\shade[ball color=otNavy!50] ({x:.2f},0) circle (0.14);\n\\node[legN,anchor=east] at ({x - 0.2:.2f},0) {{{nom}}};\n"
        s += f"\\draw[vec,{CV}] ({x:.2f},-0.15) -- ({x:.2f},{-0.15 - P:.2f});\n\\node[legN,anchor=west] at ({x + 0.05:.2f},{-0.15 - P / 2:.2f}) {{$\\vec P$}};\n"
        s += f"\\draw[vec,{CF}] ({x:.2f},0.15) -- ({x:.2f},{0.15 + f:.2f});\n\\node[legV,anchor=west] at ({x + 0.05:.2f},{0.15 + f / 2 + (0.1 if f < 0.5 else 0):.2f}) {{$\\vec f$}};\n"
        s += f"\\node[legG,anchor=north,align=center] at ({x:.2f},-1.8) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = parachutiste_forces()


# ====================================================================== exercice 9 : frappe d'un ballon
def frappe(cor=False):
    s = "\\begin{tikzpicture}\n\\draw[otInk!60,line width=0.8pt] (-1.5,0) -- (5.6,0);\n"
    s += "\\shade[ball color=white!80!otInk] (0,0.22) circle (0.22);\n\\draw[otInk!60] (0,0.22) circle (0.22);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80] (-1.25,0.05) -- (-0.3,0.05) -- (-0.22,0.3) -- (-0.75,0.42) -- (-0.95,0.95) -- (-1.25,0.95) -- cycle;\n"
    s += "\\node[legG,anchor=north] at (-0.3,-0.1) {avant : ballon immobile};\n"
    s += "\\shade[ball color=white!80!otInk] (3.6,0.22) circle (0.22);\n\\draw[otInk!60] (3.6,0.22) circle (0.22);\n"
    s += fleche(3.85, 0.22, 1.25, 0, CV) + "\\node[legN,anchor=south] at (4.45,0.5) {$\\vec v$ : $25\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    s += "\\node[legG,anchor=north] at (3.9,-0.1) {après $10$ ms de contact};\n"
    if cor:
        s += fleche(0.25, 0.22, 1.1, 0, CF) + "\\node[legV,anchor=south] at (0.8,0.5) {$\\vec F$ moyenne};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_frappe"] = frappe()
FIGURES["ex9_cor"] = frappe(cor=True)


# ====================================================================== exercice 10 : simulation d'une chute
def euler(dt=0.1, z0=20.0):
    v, z, t = 0.0, z0, 0.0
    pts = [(t, z)]
    while z > 0:
        v = v - G * dt
        z = z + v * dt
        t = t + dt
        pts.append((t, z))
    return pts


def courbe_euler():
    corps = "\\addplot[otNavy,line width=1.1pt,domain=0:2.1,samples=80] {20-4.9*x^2};\n"
    corps += "\\addplot[only marks,mark=*,mark size=1.6pt,otOrange] coordinates {" + " ".join(f"({t:.2f},{z:.3f})" for t, z in euler()) + "};\n"
    corps += "\\node[legN,anchor=south west,align=left,fill=white,inner sep=1pt] at (axis cs:0.08,6.5) {courbe : chute\\\\libre exacte};\n"
    corps += "\\node[legO,anchor=south west,align=left,fill=white,inner sep=1pt] at (axis cs:0.08,0.3) {points : simulation,\\\\$\\Delta t = 0{,}1$ s};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=2.3, ymin=-2, ymax=22, xtick={0,0.5,...,2}, ytick={0,5,...,20}, "
        "xticklabels={$0$,$0{,}5$,$1$,$1{,}5$,$2$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$t$ (s)}, ylabel={$z$ (m)}]\n" + corps + "\\end{axis}\n")


FIGURES["ex10_cor"] = courbe_euler()


def balle_lachee():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70] (-0.6,2.6) rectangle (0.0,2.75);\n"
    s += "\\shade[ball color=otOrange!70] (0.2,2.48) circle (0.14);\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-1.0,0) -- (2.4,0);\n"
    s += "\\draw[otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (1.2,0) -- (1.2,2.48);\n"
    s += "\\node[legG,anchor=west] at (1.25,1.24) {$z_0 = 20$ m};\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.34,2.48) -- (1.2,2.48);\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.8,0) -- (-0.8,3.2);\n\\node[leg,anchor=south] at (-0.8,3.2) {$z$};\n"
    s += "\\node[legG,anchor=north] at (0.7,-0.1) {sol : $z = 0$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_balle"] = balle_lachee()


# ====================================================================== exercice 11 : tir au basket
BASK = tir(4.0, 5.0, 0.10, 11, h=2.0)
K_B = 1.5


def basket(cor=False):
    D = [(K_B * x, K_B * y) for x, y in BASK]
    s = "\\begin{tikzpicture}\n\\draw[otInk!60,line width=0.8pt] (-0.3,0) -- (7.0,0);\n"
    s += "\\draw[otMuted,line width=0.6pt] (6.6,0) -- (6.6,4.9) (6.0,4.57) -- (6.6,4.57);\n\\node[legG,anchor=south] at (6.3,4.9) {panier};\n"
    for i, (x, y) in enumerate(D):
        s += f"\\fill[otInk] ({x:.3f},{y:.3f}) circle (0.05);\n"
        if i in (0, 3, 4, 5, 10):
            if cor and i in (4, 5):      # flèches au-dessus et en dessous : nom en bas à droite
                s += f"\\node[leg,anchor=north west] at ({x + 0.08:.3f},{y - 0.02:.3f}) {{$M_{{{i}}}$}};\n"
            else:
                s += f"\\node[leg,anchor=north] at ({x:.3f},{y - 0.05:.3f}) {{$M_{{{i}}}$}};\n"
    s += echelle(0.0, -0.55, K_B, "$1{,}0$ m")
    s += "\\node[legG,anchor=north west] at (2.0,-0.42) {$\\tau = 0{,}10$ s};\n"
    if cor:
        kv = 0.3
        v3, v5 = vit(BASK, 3, 0.10), vit(BASK, 5, 0.10)
        s += fleche(D[3][0], D[3][1], kv * v3[0], kv * v3[1], CV, "$\\vec v_3$", "south east")
        s += fleche(D[5][0], D[5][1], kv * v5[0], kv * v5[1], CV, "$\\vec v_5$", "south west")
        s += fleche(D[4][0], D[4][1], kv * (v5[0] - v3[0]), kv * (v5[1] - v3[1]), CDV, "$\\Delta\\vec v_4$", "north")
        s += "\\node[legG,anchor=north west] at (3.6,-0.42) {vitesses : $1$ cm pour $3{,}3\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_basket"] = basket()
FIGURES["ex11_cor"] = basket(cor=True)


# ====================================================================== exercice 12 : pierre de curling
C12 = [2.0 * 0.5 * i - 0.5 * 0.2 * (0.5 * i) ** 2 for i in range(7)]   # v0 = 2,0 m/s, décélération 0,20 m/s²


def curling():
    k = 1.4
    s = "\\begin{tikzpicture}\n\\draw[cyan!25,line width=6pt] (-0.4,0) -- (7.6,0);\n"
    s += "".join(f"\\fill[otInk] ({k * x:.3f},0) circle (0.06);\n\\node[leg,anchor=north] at ({k * x:.3f},-0.15) {{$M_{i}$}};\n"
                 for i, x in enumerate(C12))
    s += echelle(0, 0.75, k, "$1{,}0$ m")
    s += "\\node[legG,anchor=west] at (1.9,0.75) {$\\tau = 0{,}50$ s};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_curling"] = curling()


def curling_cor():
    v1 = (C12[2] - C12[0]) / 1.0
    v5 = (C12[6] - C12[4]) / 1.0
    k = 2.0
    s = "\\begin{tikzpicture}\n"
    s += fleche(0, 1.2, k * v1, 0, CV) + f"\\node[legN,anchor=west] at ({k * v1 + 0.1:.2f},1.2) {{$\\vec v_1$ : ${fl(v1)}\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += fleche(0, 0.5, k * v5, 0, CV) + f"\\node[legN,anchor=west] at ({k * v1 + 0.1:.2f},0.5) {{$\\vec v_5$ : ${fl(v5)}\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({k * v5:.2f},0.5) -- ({k * v5:.2f},-0.2) ({k * v1:.2f},1.2) -- ({k * v1:.2f},-0.2);\n"
    s += fleche(k * v1, -0.2, k * (v5 - v1), 0, CDV)
    s += f"\\node[legO,anchor=north] at ({k * (v1 + v5) / 2:.2f},-0.3) {{$\\Delta\\vec v$ : ${fl(abs(v5 - v1))}\\ \\mathrm{{m\\cdot s^{{-1}}}}$, vers l’arrière}};\n"
    s += "\\node[legG,anchor=north west] at (0,-0.9) {vitesses : $1$ cm pour $0{,}50\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor"] = curling_cor()
