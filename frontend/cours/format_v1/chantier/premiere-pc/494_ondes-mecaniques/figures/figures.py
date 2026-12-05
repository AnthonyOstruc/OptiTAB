# -*- coding: utf-8 -*-
"""Figures de la notion « Ondes mécaniques » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Perturbations et sinusoïdes calculées (positions décalées de v·Δt, retards τ = d/v, λ = vT), enregistrements
reconstruits à partir des valeurs des exercices, échelles indiquées.
"""
from math import sin, cos, pi, exp, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  sol/.style={otInk!60,line width=0.8pt},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  pointille/.style={otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fl(x, d=1):
    t = f"{abs(x):,.{d}f}".replace(",", "\\,").replace(".", "{,}")
    return ("-" if x < 0 and round(abs(x), d) != 0 else "") + t


def axe(xmin, xmax, ymin, ymax, xt, yt, xl, yl, corps, w="7.2cm", h="4.2cm", xtl=None, ytl=None, grille=True):
    xtl = f"xticklabels={{{xtl}}}, " if xtl else ""
    ytl = f"yticklabels={{{ytl}}}, " if ytl else ""
    g = "grid=both, minor grid style={otRule!45,line width=0.25pt}, " if grille else ""
    # axes à gauche et en bas (graduations hors de la zone des courbes) ; ligne de zéro tracée à part
    zero = f"\\draw[otInk!55,line width=0.6pt] (axis cs:{xmin},0) -- (axis cs:{xmax},0);\n" if ymin < 0 < ymax else ""
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        f"width={w}, height={h}, xmin={xmin}, xmax={xmax}, ymin={ymin}, ymax={ymax}, xtick={{{xt}}}, ytick={{{yt}}}, {xtl}{ytl}{g}"
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        f"xlabel={{{xl}}}, ylabel={{{yl}}}]\n" + zero + corps + "\\end{axis}\n")


# ====================================================================== cours : perturbation le long d'une corde
def bosse(x, x0, a=0.45, s=0.32):
    return a * exp(-((x - x0) / s) ** 2)


def corde(t_lab=("$t_1$", "$t_2 = t_1 + 0{,}40$ s"), x0s=(1.4, 4.4), cor=False, point=4.6):
    """M est sur le front de la bosse à t2 (x > x0) : il monte ; à t1, l'onde ne l'a pas encore atteint (repos)."""
    s = "\\begin{tikzpicture}\n"
    ecart = 1.9
    for i, (lab, x0) in enumerate(zip(t_lab, x0s)):
        y0 = -ecart * i
        pts = [(0.05 * j, bosse(0.05 * j, x0)) for j in range(0, 141)]
        s += "\\draw[otNavy,line width=1.1pt] " + " -- ".join(f"({x:.3f},{y0 + y:.3f})" for x, y in pts) + ";\n"
        s += f"\\fill[otInk!70] (-0.12,{y0 - 0.15:.2f}) rectangle (0,{y0 + 0.15:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.2,{y0:.2f}) {{{lab}}};\n"
        ym = y0 + bosse(point, x0)
        s += f"\\fill[red!70!black] ({point},{ym:.3f}) circle (0.06);\n"
        s += f"\\draw[pointille] ({x0},{y0:.2f}) -- ({x0},{y0 + 0.62:.2f});\n"
        if i == 0:
            s += f"\\node[legR,anchor=north] at ({point},{y0 - 0.08:.2f}) {{$M$ (au repos)}};\n"
        else:
            s += f"\\draw[vec,red!70!black] ({point},{ym + 0.1:.3f}) -- ({point},{ym + 0.5:.3f});\n"
            s += f"\\node[legR,anchor=south west] at ({point + 0.08},{ym + 0.08:.3f}) {{$M$ monte, sur place}};\n"
    s += "\\draw[vec,otGreenDark] (5.4,0.55) -- (6.6,0.55);\n\\node[legV,anchor=south] at (6.0,0.6) {propagation};\n"
    if cor:
        s += f"\\draw[cote] ({x0s[0]},-0.75) -- ({x0s[1]},-0.75);\n\\node[leg,anchor=north] at ({(x0s[0] + x0s[1]) / 2},-0.8) {{$d = v\\,(t_2 - t_1)$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_corde"] = corde(cor=True)


# ====================================================================== cours : retard entre deux points
def retard_graph(tau=0.20, t0=0.30, w=0.06, xmax=1.0, lab_tau="$\\tau$", xt="0,0.2,...,1.0", xtl="$0$,$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$,$1{,}0$",
                 xl="$t$ (s)", noms=("$M$", "$N$"), cor=True):
    corps = f"\\addplot[otNavy,line width=1.1pt,domain=0:{xmax},samples=200] {{exp(-((x-{t0})/{w})^2)}};\n"
    corps += f"\\addplot[otOrange,line width=1.1pt,domain=0:{xmax},samples=200] {{exp(-((x-{t0 + tau})/{w})^2)}};\n"
    corps += f"\\node[legN,anchor=south east] at (axis cs:{t0 - 0.02},0.85) {{{noms[0]}}};\n\\node[legO,anchor=south west] at (axis cs:{t0 + tau + 0.02},0.85) {{{noms[1]}}};\n"
    if cor:
        corps += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (axis cs:{t0},0) -- (axis cs:{t0},1.12) (axis cs:{t0 + tau},0) -- (axis cs:{t0 + tau},1.12);\n"
        corps += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{t0},1.1) -- (axis cs:{t0 + tau},1.1);\n"
        corps += f"\\node[leg,anchor=south] at (axis cs:{t0 + tau / 2},1.12) {{{lab_tau}}};\n"
    return axe(0, xmax * 1.05, -0.15, 1.45, xt, "0", xl, "élongation", corps, xtl=xtl, ytl="$0$", grille=False)


FIGURES["c_retard"] = retard_graph(lab_tau="retard $\\tau = d / v$")


# ====================================================================== cours : sinusoïdes
def sin_t(T=2.0, A=1.0, xmax=5.0, notes=True, xt="0,1,...,5", xl="$t$ (ms)", yl="$y$", ytl=None, yt="-1,0,1", lab="$T$"):
    corps = f"\\addplot[otNavy,line width=1.1pt,domain=0:{xmax},samples=200] {{{A}*sin(deg(2*pi*x/{T}))}};\n"
    if notes:
        t1, t2 = T / 4, T / 4 + T
        corps += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (axis cs:{t1},{A}) -- (axis cs:{t1},{1.45 * A}) (axis cs:{t2},{A}) -- (axis cs:{t2},{1.45 * A});\n"
        corps += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{t1},{1.35 * A}) -- (axis cs:{t2},{1.35 * A});\n"
        corps += f"\\node[leg,anchor=south] at (axis cs:{(t1 + t2) / 2},{1.37 * A}) {{{lab}}};\n"
        corps += f"\\draw[otOrange!85!black,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{2.25 * T},0) -- (axis cs:{2.25 * T},{A});\n"
        corps += f"\\node[legO,anchor=south] at (axis cs:{2.25 * T},{1.04 * A}) {{amplitude $A$}};\n"
    return axe(0, xmax * 1.05, -1.3 * A, 1.75 * A, xt, yt, xl, yl, corps, ytl=ytl)


FIGURES["c_sinus_t"] = sin_t(lab="période $T$")


def sin_x(lam=2.0, A=1.0, xmax=5.0, notes=True, xt="0,1,...,5", xl="$x$ (m)", yl="$y$", ytl=None, yt="-1,0,1", lab="$\\lambda$", phase=0.0):
    corps = f"\\addplot[otGreenDark,line width=1.1pt,domain=0:{xmax},samples=200] {{{A}*sin(deg(2*pi*(x/{lam})+{phase}))}};\n"
    if notes:
        x1 = (0.25 - phase / (2 * pi)) * lam
        while x1 < 0:
            x1 += lam
        x2 = x1 + lam
        corps += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (axis cs:{x1:.4f},{A}) -- (axis cs:{x1:.4f},{1.45 * A}) (axis cs:{x2:.4f},{A}) -- (axis cs:{x2:.4f},{1.45 * A});\n"
        corps += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{x1:.4f},{1.35 * A}) -- (axis cs:{x2:.4f},{1.35 * A});\n"
        corps += f"\\node[leg,anchor=south] at (axis cs:{(x1 + x2) / 2:.4f},{1.37 * A}) {{{lab}}};\n"
        corps += f"\\draw[vec,otNavy] (axis cs:{0.78 * xmax},{-1.15 * A}) -- (axis cs:{0.98 * xmax},{-1.15 * A});\n"
        corps += f"\\node[legN,anchor=east] at (axis cs:{0.77 * xmax},{-1.15 * A}) {{propagation}};\n"
    return axe(0, xmax * 1.05, -1.45 * A, 1.75 * A, xt, yt, xl, yl, corps, ytl=ytl)


FIGURES["c_sinus_x"] = sin_x(lab="longueur d’onde $\\lambda$")


# ====================================================================== exercice 1 : la ola
def ola(cor=False):
    s = "\\begin{tikzpicture}\n"
    pas = 0.32
    bas = -2.2 if cor else -1.75
    for r, (y0, debout, lab) in enumerate(((0.0, range(4, 8), "$t_1$"), (bas, range(10, 14), "$t_1 + 0{,}25$ s"))):
        s += f"\\draw[otInk!50,line width=0.6pt] (-0.1,{y0:.2f}) -- ({22 * pas:.2f},{y0:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.15,{y0 + 0.35:.2f}) {{{lab}}};\n"
        for i in range(22):
            x = i * pas + 0.15
            h = 0.75 if i in debout else 0.42
            c = "otOrange!80" if i in debout else "otNavy!45"
            s += f"\\draw[{c},line width=2.2pt,line cap=round] ({x:.2f},{y0 + 0.02:.2f}) -- ({x:.2f},{y0 + h - 0.14:.2f});\n"
            s += f"\\fill[{c}] ({x:.2f},{y0 + h:.2f}) circle (0.08);\n"
    s += f"\\node[legG,anchor=north west] at (-0.1,{bas - 0.1:.2f}) {{un siège tous les $50$ cm ; en orange : spectateurs debout}};\n"
    s += "\\draw[vec,otGreenDark] (5.2,1.05) -- (6.6,1.05);\n\\node[legV,anchor=south] at (5.9,1.1) {sens de la vague};\n"
    if cor:
        # même repère sur les deux rangées : le premier spectateur debout (siège 4 à t1, siège 10 à t1 + 0,25 s)
        xa, xb, yc = 4 * pas + 0.15, 10 * pas + 0.15, bas + 1.05
        s += f"\\draw[pointille] ({xa:.2f},-0.08) -- ({xa:.2f},{yc:.2f});\n"
        s += f"\\draw[pointille] ({xb:.2f},{yc:.2f}) -- ({xb:.2f},{bas + 0.75 + 0.12:.2f});\n"
        s += f"\\draw[otInk!75,line width=0.7pt,-{{Stealth[length=1.8mm]}}] ({xa:.2f},{yc:.2f}) -- ({xb:.2f},{yc:.2f});\n"
        s += f"\\node[leg,anchor=south west] at ({xa + 0.1:.2f},{yc + 0.06:.2f}) {{décalage : $6$ sièges $= 3{{,}}0$ m}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_ola"] = ola()
FIGURES["ex1_cor"] = ola(cor=True)


# ====================================================================== exercice 2 : photographies d'une corde
def corde2(cor=False):
    k = 2.0       # cm par m
    s = "\\begin{tikzpicture}\n"
    for i, (lab, x0) in enumerate((("$t_1 = 0$", 0.70), ("$t_2 = 0{,}25$ s", 1.45))):
        y0 = -1.4 * i
        pts = [(0.025 * j, bosse(0.025 * j * k, x0 * k, 0.40, 0.30)) for j in range(0, 141)]
        s += "\\draw[otNavy,line width=1.1pt] " + " -- ".join(f"({x * k:.3f},{y0 + y:.3f})" for x, y in pts) + ";\n"
        s += f"\\node[leg,anchor=east] at (-0.2,{y0:.2f}) {{{lab}}};\n\\fill[otInk!70] (-0.12,{y0 - 0.15:.2f}) rectangle (0,{y0 + 0.15:.2f});\n"
        for xg in range(0, 4):
            s += f"\\draw[otInk!40] ({xg * k:.2f},{y0 - 0.06:.2f}) -- ({xg * k:.2f},{y0 + 0.06:.2f});\n"
        if cor:
            s += f"\\draw[pointille] ({x0 * k:.2f},{y0:.2f}) -- ({x0 * k:.2f},{y0 + 0.55:.2f});\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (0,-2.0) -- (7.2,-2.0);\n\\node[leg,anchor=west] at (7.2,-2.0) {$x$ (m)};\n"
    for xg in range(0, 4):
        s += f"\\draw[otInk!60] ({xg * k:.2f},-2.06) -- ({xg * k:.2f},-1.94);\n\\node[leg,anchor=north] at ({xg * k:.2f},-2.06) {{${xg}$}};\n"
    if cor:
        s += f"\\draw[cote] ({0.70 * k:.2f},-0.55) -- ({1.45 * k:.2f},-0.55);\n\\node[leg,anchor=north,fill=white,inner sep=1pt] at ({1.075 * k:.2f},-0.58) {{$0{{,}}75$ m}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_corde"] = corde2()
FIGURES["ex2_cor"] = corde2(cor=True)


# ====================================================================== exercice 3 : l'orage
def orage():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!25] (0,2.0) ellipse (1.0 and 0.35);\n\\fill[otInk!30] (0.6,2.15) ellipse (0.8 and 0.3);\n"
    s += "\\draw[otOrange,line width=1.4pt] (0.2,1.75) -- (-0.05,1.2) -- (0.2,1.2) -- (-0.1,0.4) -- (0.05,0.0);\n"
    s += "\\draw[sol] (-1.2,0) -- (6.6,0);\n"
    s += "\\filldraw[fill=otOrange!25,draw=otInk!70] (5.4,0) rectangle (6.2,0.6);\n\\filldraw[fill=red!40,draw=otInk!70] (5.3,0.6) -- (5.8,1.0) -- (6.3,0.6) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0.05,-0.35) -- (5.8,-0.35);\n"
    s += "\\node[leg,anchor=north] at (2.9,-0.4) {distance $d$ ?};\n"
    s += "\\node[legG,anchor=south,align=center] at (3.7,1.3) {éclair vu, puis tonnerre\\\\entendu $4{,}5$ s plus tard};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_orage"] = orage()


def chrono_orage():
    s = "\\begin{tikzpicture}\n"
    k = 1.2
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({5.3 * k:.2f},0);\n\\node[leg,anchor=west] at ({5.3 * k:.2f},0) {{$t$ (s)}};\n"
    for t in range(6):
        s += f"\\draw[otInk!60] ({t * k:.2f},-0.06) -- ({t * k:.2f},0.06);\n\\node[leg,anchor=north] at ({t * k:.2f},-0.08) {{${t}$}};\n"
    s += "\\fill[otOrange] (0,0) circle (0.08);\n\\node[legO,anchor=south,align=center] at (0,0.15) {éclair vu\\\\(lumière : $5\\ \\mu$s)};\n"
    s += f"\\fill[otNavy] ({4.5 * k:.2f},0) circle (0.08);\n\\node[legN,anchor=south,align=center] at ({4.5 * k:.2f},0.15) {{tonnerre\\\\entendu}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0,-0.75) -- ({4.5 * k:.2f},-0.75);\n"
    s += f"\\node[leg,anchor=north] at ({2.25 * k:.2f},-0.8) {{$\\Delta t = 4{{,}}5$ s : $d = 340 \\times 4{{,}}5 \\approx 1{{,}}5$ km}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = chrono_orage()


# ====================================================================== exercice 4 : sismogramme
TP4, TS4 = 28.0, 48.0


def sismo(cor=False):
    import random
    random.seed(4)
    pts = []
    for i in range(0, 801):
        t = i * 0.1
        y = 0.03 * (random.random() - 0.5)
        if t >= TP4:
            y += 0.35 * exp(-(t - TP4) / 6) * sin(2 * pi * (t - TP4) / 0.9)
        if t >= TS4:
            y += 0.85 * exp(-(t - TS4) / 9) * sin(2 * pi * (t - TS4) / 1.6)
        pts.append((t, y))
    corps = "\\addplot[otInk!80,line width=0.6pt] coordinates {" + " ".join(f"({t:.1f},{y:.3f})" for t, y in pts) + "};\n"
    corps += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (axis cs:{TP4},-1.0) -- (axis cs:{TP4},1.05);\n\\node[legN,anchor=south] at (axis cs:{TP4},1.05) {{ondes P}};\n"
    corps += f"\\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 3pt off 2pt] (axis cs:{TS4},-1.0) -- (axis cs:{TS4},1.05);\n\\node[legO,anchor=south] at (axis cs:{TS4},1.05) {{ondes S}};\n"
    if cor:
        corps += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{TP4},-1.15) -- (axis cs:{TS4},-1.15);\n"
        corps += f"\\node[leg,anchor=north] at (axis cs:{(TP4 + TS4) / 2},-1.18) {{$\\Delta t = 20$ s}};\n"
    return axe(0, 82, -1.5 if cor else -1.1, 1.45, "0,10,...,80", "0", "$t$ (s)", "", corps, w="7.6cm", h="4.0cm", ytl="$0$", grille=False)


FIGURES["en4_sismo"] = sismo()
FIGURES["ex4_cor"] = sismo(cor=True)


# ====================================================================== exercice 5 : deux microphones
def micros(cor=False):
    corps = ""
    for dec, c, nom, t0 in ((0.0, "otNavy", "micro 1", 1.0), (-1.4, "otOrange", "micro 2", 3.5)):
        corps += f"\\addplot[{c},line width=1.0pt,domain=0:8,samples=400] {{{dec}+ (x>{t0})*0.55*exp(-(x-{t0})/0.6)*sin(deg(2*pi*(x-{t0})/0.5))}};\n"
        corps += f"\\node[leg,text={c},anchor=west] at (axis cs:6.2,{dec + 0.35}) {{{nom}}};\n"
    if cor:
        corps += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (axis cs:1.0,0.5) -- (axis cs:1.0,-1.9) (axis cs:3.5,-0.9) -- (axis cs:3.5,-1.9);\n"
        corps += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (axis cs:1.0,-1.85) -- (axis cs:3.5,-1.85);\n"
        corps += "\\node[leg,anchor=north] at (axis cs:2.25,-1.88) {$\\tau = 2{,}5$ ms};\n"
    return axe(0, 8.3, -2.3 if cor else -2.0, 0.8, "0,1,...,8", "0", "$t$ (ms)", "", corps, w="7.4cm", h="4.4cm", ytl=" ", grille=True)


FIGURES["en5_micros"] = micros()
FIGURES["ex5_cor"] = micros(cor=True)


# ====================================================================== exercice 6 : la houle
def houle(cor=False):
    k = 0.05          # cm par m
    lam = 60
    s = "\\begin{tikzpicture}\n"
    pts = [(x * k, 0.35 * sin(2 * pi * x / lam)) for x in range(0, 141)]
    s += "\\fill[otSky!35] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + " -- (7.0,-0.9) -- (0,-0.9) -- cycle;\n"
    s += "\\draw[otNavy,line width=1.1pt] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + ";\n"
    # bateau sur une crête (x = 75 m)
    bx = 75 * k
    s += f"\\filldraw[fill=otOrange!50,draw=otInk!70] ({bx - 0.35:.2f},0.33) -- ({bx + 0.35:.2f},0.33) -- ({bx + 0.25:.2f},0.55) -- ({bx - 0.25:.2f},0.55) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({bx:.2f},0.55) -- ({bx:.2f},1.05);\n"
    s += "\\draw[vec,otGreenDark] (5.4,1.05) -- (6.6,1.05);\n\\node[legV,anchor=south] at (6.0,1.1) {propagation};\n"
    s += "\\node[legG,anchor=north west,align=left] at (0,-0.95) {échelle horizontale : $1$ cm pour $20$ m\\\\(hauteur des vagues exagérée)};\n"
    if cor:
        x1, x2 = 15 * k, 75 * k
        s += f"\\draw[pointille] ({x1:.2f},0.35) -- ({x1:.2f},1.0) ({x2 + 0.4:.2f},1.0) -- ({x2 + 0.4:.2f},1.0);\n"
        s += f"\\draw[cote] ({x1:.2f},0.85) -- ({x2:.2f},0.85);\n\\node[leg,anchor=south,fill=white,inner sep=1pt] at ({(x1 + x2) / 2:.2f},0.88) {{$\\lambda = 60$ m}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_houle"] = houle()
FIGURES["ex6_cor"] = houle(cor=True)


# ====================================================================== exercice 7 : deux graphiques
FIGURES["en7_yt"] = sin_t(T=0.40, A=2.0, xmax=1.0, notes=False, xt="0,0.2,...,1.0", xl="$t$ (s)", yl="$y_M$ (cm)", yt="-2,0,2")
FIGURES["ex7_cor"] = sin_x(lam=1.2, A=2.0, xmax=3.0, xt="0,0.6,...,3.0", xl="$x$ (m)", yl="$y$ (cm)", yt="-2,0,2", lab="$\\lambda = 1{,}2$ m")


def deux_graphes():
    return sin_x(lam=1.2, A=2.0, xmax=3.0, notes=False, xt="0,0.6,...,3.0", xl="$x$ (m)", yl="$y$ (cm)", yt="-2,0,2")


FIGURES["en7_yx"] = deux_graphes()


# ====================================================================== exercice 8 : sonar
def sonar(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!30] (-0.5,0) rectangle (6.5,-3.0);\n\\draw[otNavy!60,line width=0.8pt] (-0.5,0) -- (6.5,0);\n"
    s += "\\fill[brown!35] (-0.5,-3.0) rectangle (6.5,-3.3);\n\\draw[otInk!60,line width=0.8pt] (-0.5,-3.0) -- (6.5,-3.0);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70] (0.6,0.0) -- (2.4,0.0) -- (2.7,0.45) -- (0.3,0.45) -- cycle;\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!70] (1.4,-0.05) rectangle (1.6,-0.2);\n"
    for fx, fy in ((1.2, -0.9), (1.55, -0.8), (1.85, -0.95), (1.4, -1.05), (1.7, -1.1)):
        s += f"\\fill[otInk!55] ({fx},{fy}) ellipse (0.13 and 0.05);\n"
    s += "\\node[legG,anchor=west] at (2.2,-0.95) {banc de poissons};\n\\node[legG,anchor=west] at (2.2,-2.75) {fond};\n"
    s += "\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=2mm]}] (1.5,-0.2) -- (1.5,-0.7);\n"
    if cor:
        s += "\\draw[cote] (4.9,0) -- (4.9,-0.95);\n\\node[leg,anchor=west] at (4.95,-0.47) {$9{,}0$ m};\n"
        s += "\\draw[cote] (6.0,0) -- (6.0,-3.0);\n\\node[leg,anchor=west] at (6.05,-1.5) {$30$ m};\n"
    else:
        s += "\\node[legG,anchor=west,align=left] at (3.6,-1.8) {émetteur-récepteur\\\\d’ultrasons : $50$ kHz};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_sonar"] = sonar()


def echos():
    s = "\\begin{tikzpicture}\n"
    k = 0.15
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({44 * k:.2f},0);\n\\node[leg,anchor=west] at ({44 * k:.2f},0) {{$t$ (ms)}};\n"
    for t in range(0, 45, 10):
        s += f"\\draw[otInk!60] ({t * k:.2f},-0.06) -- ({t * k:.2f},0.06);\n\\node[leg,anchor=north] at ({t * k:.2f},-0.08) {{${t}$}};\n"
    for t, h, c, lab in ((0, 1.0, "otOrange", "émission"), (12, 0.45, "otNavy", "écho des poissons"), (40, 0.65, "otGreenDark", "écho du fond")):
        s += f"\\draw[{c},line width=2pt] ({t * k:.2f},0) -- ({t * k:.2f},{h:.2f});\n\\node[leg,text={c},anchor=south] at ({t * k:.2f},{h + 0.03:.2f}) {{{lab}}};\n"
    s += f"\\node[leg,anchor=north west,align=left] at (0,-0.55) {{poissons : $1\\,500 \\times 0{{,}}012 / 2 = 9{{,}}0$ m ; fond : $1\\,500 \\times 0{{,}}040 / 2 = 30$ m}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = echos()


# ====================================================================== exercice 9 : tsunami
def tsunami():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!35] (0,0) -- (7.0,0) -- (7.0,-0.05) .. controls (6.4,-0.1) and (6.0,-1.7) .. (5.4,-1.9) -- (0,-1.9) -- cycle;\n"
    s += "\\fill[brown!30] (0,-1.9) -- (5.4,-1.9) .. controls (6.0,-1.7) and (6.4,-0.1) .. (7.0,-0.05) -- (7.4,0.3) -- (7.4,-2.2) -- (0,-2.2) -- cycle;\n"
    s += "\\draw[otNavy!70,line width=0.8pt] (0,0) -- (7.0,0);\n"
    s += "\\draw[otNavy,line width=1.2pt] (0.5,0) .. controls (0.9,0.12) and (1.3,0.12) .. (1.7,0);\n"
    s += "\\draw[vec,otGreenDark] (1.9,0.35) -- (3.2,0.35);\n\\node[legV,anchor=south] at (2.55,0.4) {vers la côte};\n"
    s += "\\draw[cote] (1.1,0) -- (1.1,-1.9);\n\\node[leg,anchor=west] at (1.15,-1.0) {$h = 4\\,000$ m};\n"
    s += "\\node[leg,anchor=north east,align=right] at (6.0,-0.2) {près de la côte :\\\\$h = 10$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (0,-2.25) {profondeurs non représentées à l’échelle ;\\\\période de l’onde : $T = 15$ min};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_tsunami"] = tsunami()


def barres_tsunami():
    """Deux diagrammes l'un sous l'autre : célérité, puis longueur d'onde, au large et près de la côte."""
    s = "\\begin{tikzpicture}\n"
    rows = [("au large", 198, 178, "otNavy!55"), ("près de la côte", 9.9, 8.9, "otOrange!70")]
    for b, (titre, idx, unite) in enumerate((("célérité", 1, "$\\mathrm{m\\cdot s^{-1}}$"), ("longueur d’onde", 2, "km"))):
        y0 = -2.0 * b
        s += f"\\node[legN,anchor=south west] at (-2.4,{y0 + 0.3:.2f}) {{{titre}}};\n"
        for i, r in enumerate(rows):
            nom, val, c = r[0], r[idx], r[3]
            y = y0 - 0.5 * i
            s += f"\\fill[{c}] (0,{y - 0.17:.2f}) rectangle ({val * 0.02:.3f},{y + 0.17:.2f});\n"
            s += f"\\node[leg,anchor=west] at ({val * 0.02 + 0.05:.3f},{y:.2f}) {{${fl(val, 0 if val > 50 else 1)}$ {unite}}};\n"
            s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        s += f"\\draw[otInk!60,line width=0.6pt] (0,{y0 + 0.25:.2f}) -- (0,{y0 - 0.75:.2f});\n"
    s += "\\node[legG,anchor=north west,align=left] at (-2.4,-2.95) {même période $T = 15$ min : $\\lambda = v T$ diminue\\\\avec $v$ ; la vague ralentit et grossit};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = barres_tsunami()


# ====================================================================== exercice 10 : simulation Python
A10, T10, L10, t10 = 2.0, 0.50, 1.20, 1.1
X10 = [0.0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8]


def y10(x, t=t10):
    return A10 * sin(2 * pi * (t / T10 - x / L10))


def corde10():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70] (-0.5,-0.4) rectangle (-0.1,0.4);\n\\node[leg,anchor=north] at (-0.3,-0.45) {source $S$};\n"
    s += "\\draw[otInk!50,line width=0.8pt] (-0.1,0) -- (6.4,0);\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.1,-0.9) -- (6.6,-0.9);\n\\node[leg,anchor=west] at (6.6,-0.9) {$x$ (m)};\n"
    for i, x in enumerate((0, 0.6, 1.2, 1.8)):
        s += f"\\draw[otInk!60] ({x * 3:.2f},-0.96) -- ({x * 3:.2f},-0.84);\n\\node[leg,anchor=north] at ({x * 3:.2f},-0.98) {{${fl(x, 1) if x else '0'}$}};\n"
    s += "\\node[legG,anchor=south west,align=left] at (0.2,0.35) {corde au repos ; à $t = 0$, la source commence à osciller :\\\\amplitude $2{,}0$ cm, période $0{,}50$ s ; célérité $2{,}4\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_corde"] = corde10()


def courbe10():
    corps = f"\\addplot[otGreenDark!70,line width=0.9pt,domain=0:1.8,samples=200] {{{A10}*sin(deg(2*pi*({t10}/{T10} - x/{L10})))}};\n"
    corps += "\\addplot[only marks,mark=*,mark size=2pt,otOrange] coordinates {" + " ".join(f"({x},{y10(x, t10):.3f})" for x in X10) + "};\n"
    return axe(0, 1.95, -2.9, 2.9, "0,0.3,...,1.8", "-2,0,2", "$x$ (m)", "$y$ (cm)", corps,
               xtl="$0$,$0{,}3$,$0{,}6$,$0{,}9$,$1{,}2$,$1{,}5$,$1{,}8$")


FIGURES["ex10_cor"] = courbe10()


# ====================================================================== exercice 11 : cuve à ondes
def cuve(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!20] (-0.4,-2.0) rectangle (6.6,2.0);\n\\draw[otInk!40,line width=0.5pt] (-0.4,-2.0) rectangle (6.6,2.0);\n"
    lam_cm = 1.2
    k = 1.0        # 1 cm de dessin pour 1 cm réel
    s += "\\begin{scope}\n\\clip (-0.4,-2.0) rectangle (6.6,2.0);\n"
    for n in range(1, 6):
        r = n * lam_cm * k
        s += f"\\draw[otNavy!70,line width=1.0pt] (0,0) circle ({r:.2f});\n"
    s += "\\end{scope}\n"
    s += "\\fill[otInk] (0,0) circle (0.07);\n\\node[leg,anchor=east,fill=otSky!20,inner sep=1pt] at (-0.08,0) {$S$};\n"
    # règle posée sous la photographie
    s += "\\filldraw[fill=otOrange!15,draw=otInk!60] (-0.2,-2.75) rectangle (6.4,-2.35);\n"
    for i in range(7):
        s += f"\\draw[otInk!70] ({i:.2f},-2.35) -- ({i:.2f},-2.5);\n\\node[leg,anchor=north,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at ({i:.2f},-2.48) {{${i}$}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.4,-2.85) {photographie de dessus, à l’échelle $1$ (règle en cm) ;\\\\fréquence du vibreur : $20$ Hz};\n"
    if cor:
        s += f"\\draw[red!70!black,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({lam_cm:.2f},0) -- ({lam_cm:.2f},-2.35) ({5 * lam_cm:.2f},0) -- ({5 * lam_cm:.2f},-2.35);\n"
        s += f"\\draw[cote,red!70!black] ({lam_cm:.2f},-2.2) -- ({5 * lam_cm:.2f},-2.2);\n"
        s += f"\\node[legR,anchor=west] at (6.7,-2.2) {{$4\\lambda = 4{{,}}8$ cm}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_cuve"] = cuve()
FIGURES["ex11_cor"] = cuve(cor=True)


# ====================================================================== exercice 12 : radar de recul
def recul():
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.5,0) -- (6.8,0);\n"
    # voiture vue de profil, capot à gauche, arrière (avec le capteur) tourné vers le mur
    s += "\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.7pt] (-0.5,0.15) -- (1.6,0.15) -- (1.6,1.1) -- (0.3,1.1) -- (0.0,0.72) -- (-0.5,0.72) -- cycle;\n"
    s += "\\fill[otInk!80] (0.1,0.15) circle (0.15) (1.15,0.15) circle (0.15);\n"
    s += "\\filldraw[fill=otOrange!70,draw=otInk!70] (1.6,0.38) rectangle (1.72,0.52);\n\\node[legO,anchor=south west] at (1.62,0.78) {capteur};\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70] (5.9,0) rectangle (6.4,1.6);\n\\node[legG,anchor=south] at (6.15,1.62) {mur};\n"
    for r in (0.3, 0.55, 0.8):
        s += f"\\draw[otOrange!80,line width=0.7pt] (1.72,0.45) ++(-25:{r}) arc[start angle=-25,end angle=25,radius={r}];\n"
    s += "\\draw[cote] (1.72,-0.35) -- (5.9,-0.35);\n\\node[leg,anchor=north] at (3.8,-0.4) {distance $d$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_recul"] = recul()


def oscillo12():
    corps = ""
    for t0, c, nom in ((1.0, "otOrange", "émission"), (6.0, "otNavy", "réception")):
        amp = 1.0 if t0 == 1.0 else 0.45
        corps += f"\\addplot[{c},line width=0.9pt,domain=0:9,samples=600] {{(x>{t0})*(x<{t0 + 0.8})*{amp}*sin(deg(2*pi*(x-{t0})/0.1))}};\n"
        corps += f"\\node[leg,text={c},anchor=south] at (axis cs:{t0 + 0.4},{amp + 0.08}) {{{nom}}};\n"
    corps += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (axis cs:1.0,-1.25) -- (axis cs:6.0,-1.25);\n"
    corps += "\\node[leg,anchor=north] at (axis cs:3.5,-1.28) {$\\Delta t = 5{,}0$ ms};\n"
    corps += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (axis cs:1.0,-1.3) -- (axis cs:1.0,0) (axis cs:6.0,-1.3) -- (axis cs:6.0,0);\n"
    return axe(0, 9.4, -1.7, 1.55, "0,1,...,9", "0", "$t$ (ms)", "", corps, w="7.4cm", h="4.2cm", ytl=" ", grille=True)


FIGURES["ex12_cor"] = oscillo12()
