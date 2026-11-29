# -*- coding: utf-8 -*-
"""Figures de la notion « Mouvement dans un champ uniforme » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Trajectoires CALCULÉES à partir des équations horaires des énoncés. Vitesses en bleu marine, forces et
champs en orange ; corrigés en vert.
"""
from math import cos, radians, sin, sqrt, tan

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
  axeF/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  traj/.style={otNavy,line width=1.1pt},
  trajV/.style={otGreenDark,line width=1.1pt},
  tirets/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt},
  plaque/.style={fill=otInk!25,draw=otInk!70,line width=0.6pt},
  pt/.style={circle,fill=otInk,inner sep=0pt,minimum size=3.6pt},
}
"""

FIGURES = {}
g = 9.81


def f(x):
    return f"{x:.3f}"


def parabole(v0, al_deg, h, ech, xmax=None, n=60):
    a = radians(al_deg)
    vx, vz = v0 * cos(a), v0 * sin(a)
    tf = (vz + sqrt(vz * vz + 2 * g * h)) / g
    pts = []
    for i in range(n + 1):
        t = tf * i / n
        x, z = vx * t, h + vz * t - g * t * t / 2
        if xmax is not None and x > xmax:
            break
        pts.append((x * ech, z * ech))
    return pts, vx, vz, tf


# ====================================================================== cours : trajectoire
def trajectoire_cours():
    ech = 0.55
    pts, vx, vz, tf = parabole(8.0, 50, 1.5, ech)
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axeF] (0,0) -- ({f(pts[-1][0] + 0.8)},0) node[legG,anchor=west] {{$x$}};\n"
    s += f"\\draw[axeF] (0,0) -- (0,{f(max(p[1] for p in pts) + 0.9)}) node[legG,anchor=south] {{$z$}};\n"
    s += f"\\draw[traj] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    h = 1.5 * ech
    s += f"\\node[legG,anchor=east] at (-0.08,{f(h)}) {{$h$}}; \\draw[tirets] (0,{f(h)}) -- (0.25,{f(h)});\n"
    s += f"\\draw[vecN] (0,{f(h)}) -- ++(50:1.5) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    s += f"\\draw[otMuted,line width=0.5pt] (0.75,{f(h)}) arc[start angle=0,end angle=50,radius=0.75];\n"
    s += f"\\node[legG,anchor=west] at (0.8,{f(h + 0.3)}) {{$\\alpha$}};\n"
    s += f"\\draw[tirets] (0,{f(h)}) -- (1.2,{f(h)});\n"
    ts = vz / g
    xs, zs = vx * ts * ech, (1.5 + vz * ts - g * ts * ts / 2) * ech
    s += f"\\node[pt] at ({f(xs)},{f(zs)}) {{}}; \\node[leg,anchor=south] at ({f(xs)},{f(zs + 0.1)}) {{sommet}};\n"
    s += f"\\draw[tirets] ({f(xs)},{f(zs)}) -- ({f(xs)},0);\n"
    s += f"\\draw[vecO] ({f(xs + 1.4)},{f(zs - 0.2)}) -- ++(0,-1.0) node[legO,anchor=west] {{$\\vec{{g}}$}};\n"
    s += f"\\node[pt] at ({f(pts[-1][0])},0) {{}}; \\node[leg,anchor=north] at ({f(pts[-1][0])},-0.1) {{point de chute}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_trajectoire"] = trajectoire_cours()


# ====================================================================== condensateur
def condensateur(L=4.0, d=2.0, labels=True, electron=None, vert=False, gouttelette=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[plaque] (0,{d}) rectangle ({L},{d + 0.15});\n"
    s += f"\\fill[plaque] (0,-0.15) rectangle ({L},0);\n"
    # signes des plaques à gauche, cote d à droite (la sortie du faisceau est à droite, en haut)
    s += f"\\node[legO,anchor=east] at (-0.1,{d + 0.08}) {{$+$}};\n"
    s += f"\\node[legO,anchor=east] at (-0.1,-0.08) {{$-$}};\n"
    xs = [0.5, 1.0, 3.0, 3.5] if gouttelette else [k * L / 5 for k in range(2, 5)] if electron else [k * L / 5 for k in range(1, 5)]
    for x in xs:
        s += f"\\draw[otOrange!70!black,line width=0.6pt,-{{Stealth[length=2mm]}}] ({f(x)},{d - 0.1}) -- ({f(x)},0.1);\n"
    if labels:
        s += f"\\node[legO,anchor=west] at ({f(xs[-1] + 0.08)},{d * 0.5}) {{$\\vec{{E}}$}};\n"
        s += f"\\draw[otMuted,line width=0.5pt,<->] ({L + 0.45},0) -- ({L + 0.45},{d}); \\node[legG,anchor=west] at ({L + 0.5},{d * 0.3}) {{$d$}};\n"
    if electron == "deviation":
        st = "trajV" if vert else "traj"
        pts = [(x, d / 2 + 0.55 * (x / L) ** 2 * d * 0.5) for x in [L * i / 30 for i in range(31)]]
        s += f"\\draw[{st}] (-1.0,{d / 2}) -- (0,{d / 2});\n"
        s += f"\\draw[{st}] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(y)})' for x, y in pts)}}};\n"
        xe, ye = pts[-1]
        s += f"\\draw[{st},-{{Stealth[length=2.4mm]}}] ({f(xe)},{f(ye)}) -- ({f(xe + 1.4)},{f(ye + 0.42)});\n"
        s += f"\\node[pt] at (0,{d / 2}) {{}}; \\node[leg,anchor=north east] at (-0.05,{d / 2 - 0.05}) {{$O$}};\n"
        s += f"\\draw[vecN] (-1.0,{d / 2 + 0.25}) -- (-0.2,{d / 2 + 0.25}) node[legN,anchor=south] {{$\\vec{{v}}_0$}};\n"
        s += f"\\node[legG,anchor=north] at ({L / 2},-0.25) {{longueur $L$}};\n"
    if gouttelette:
        s += f"\\filldraw[fill=otOrange!40,draw=otOrange!80!black,line width=0.5pt] ({L / 2},{d / 2}) circle (0.12);\n"
        s += f"\\node[leg,anchor=south] at ({L / 2},{d / 2 + 0.18}) {{gouttelette}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_condensateur"] = condensateur()
FIGURES["c_deviation"] = condensateur(electron="deviation")
FIGURES["ex7_plaques"] = condensateur(electron="deviation")
FIGURES["ex12_millikan"] = condensateur(gouttelette=True)


# ====================================================================== exercice 3 : bille qui quitte la table
def table():
    ech = 2.5
    h, v0 = 0.80, 1.5
    t_f = sqrt(2 * h / g)
    pts = [(v0 * t * ech, (h - g * t * t / 2) * ech) for t in [t_f * i / 30 for i in range(31)]]
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!60] (-2.2,{f(h * ech)}) rectangle (0,{f(h * ech - 0.15)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (-2.2,{f(h * ech)}) -- (0,{f(h * ech)}) -- (0,{f(h * ech - 0.15)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (-0.15,{f(h * ech - 0.15)}) -- (-0.15,0);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-2.4,0) -- (2.6,0);\n"
    s += f"\\filldraw[fill=otNavy!40,draw=otNavy] (0,{f(h * ech + 0.1)}) circle (0.1);\n"
    s += f"\\draw[tirets] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    s += f"\\draw[vecN] (0.12,{f(h * ech + 0.1)}) -- (1.0,{f(h * ech + 0.1)}) node[legN,anchor=south] {{$\\vec{{v}}_0$}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-0.5,0) -- (-0.5,{f(h * ech)}); \\node[legG,anchor=east] at (-0.55,{f(h * ech / 2)}) {{$h$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_table"] = table()


# ====================================================================== exercice 6 : lancer du poids
FIGURES["ex6_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=3.4cm, xmin=0, xmax=21, ymin=0, ymax=6.5, xtick={0,5,...,20},
  ytick={0,2,4,6}, grid=both, xlabel={$x$ (m)}, ylabel={$z$ (m)},
  yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}]
\addplot[otGreenDark,line width=1.2pt,domain=0:19.09,samples=80] {-0.049458*x^2 + 0.839100*x + 2.0};
\fill[otGreenDark] (axis cs:8.48,5.56) circle (2pt);
\node[legV,anchor=south] at (axis cs:8.48,5.7) {sommet : $5{,}6$ m};
\fill[otGreenDark] (axis cs:19.09,0) circle (2pt);
\end{axis}
\end{tikzpicture}"""


# ====================================================================== exercice 8 : énergies du volant
T8 = [0.1 * i for i in range(10)]
V8 = [13.42, 10.04, 7.95, 6.59, 5.70, 5.15, 4.88, 4.81, 4.89, 5.04]
Z8 = [1.50, 1.98, 2.28, 2.43, 2.48, 2.42, 2.28, 2.06, 1.77, 1.42]
EC8 = [0.0050 * v * v / 2 for v in V8]
EP8 = [0.0050 * g * z for z in Z8]
EM8 = [a + b for a, b in zip(EC8, EP8)]


def coords(xs, ys):
    return " ".join(f"({x:.2f},{y:.4f})" for x, y in zip(xs, ys))


FIGURES["ex8_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.0cm, height=4.0cm, xmin=0, xmax=0.95, ymin=0, ymax=0.66,
  xtick={0,0.2,...,0.8}, ytick={0,0.1,...,0.6}, grid=both, xlabel={$t$ (s)}, ylabel={énergie (J)},
  legend style={at={(0.97,0.97)},anchor=north east,draw=otRule,fill=white,font=\otRegular\fontsize{9}{11}\selectfont},
  xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1},
  yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt,/pgf/number format/fixed,/pgf/number format/precision=1}]
""" + (f"\\addplot[otGreenDark,line width=1.2pt,mark=*,mark size=1.4pt] coordinates {{{coords(T8, EM8)}}};\n"
       f"\\addplot[otNavy,line width=1.0pt,mark=*,mark size=1.2pt] coordinates {{{coords(T8, EC8)}}};\n"
       f"\\addplot[otOrange!85!black,line width=1.0pt,mark=*,mark size=1.2pt] coordinates {{{coords(T8, EP8)}}};\n") + r"""
\legend{$E_{\mathrm{m}}$, $E_{\mathrm{c}}$, $E_{\mathrm{p}}$}
\end{axis}
\end{tikzpicture}"""


# ====================================================================== exercice 9 : basket
def basket():
    ech = 0.75
    a = radians(50)
    v0 = sqrt(g * 4.6 ** 2 / (2 * cos(a) ** 2 * (4.6 * tan(a) - 1.05)))
    pts = []
    for i in range(41):
        x = 4.6 * i / 40
        z = -g * x * x / (2 * v0 ** 2 * cos(a) ** 2) + x * tan(a) + 2.0
        pts.append((x * ech, z * ech))
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (4.6,0);\n"
    s += f"\\draw[tirets] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otNavy] (0,{f(2.0 * ech)}) circle (0.12);\n"
    xp, zp = 4.6 * ech, 3.05 * ech
    s += f"\\draw[otOrange!85!black,line width=1.6pt] ({f(xp - 0.25)},{f(zp)}) -- ({f(xp + 0.25)},{f(zp)});\n"
    s += f"\\draw[otInk!70,line width=1pt] ({f(xp + 0.25)},{f(zp)}) -- ({f(xp + 0.45)},{f(zp)}) -- ({f(xp + 0.45)},0);\n"
    s += f"\\node[leg,anchor=south west] at ({f(xp + 0.5)},{f(zp)}) {{panier}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (0,-0.3) -- ({f(xp)},-0.3); \\node[legG,anchor=north] at ({f(xp / 2)},-0.35) {{$D = 4{{,}}60$ m}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-0.4,0) -- (-0.4,{f(2.0 * ech)}); \\node[legG,anchor=east] at (-0.45,{f(ech)}) {{$2{{,}}00$ m}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] ({f(xp + 1.6)},0) -- ({f(xp + 1.6)},{f(zp)}); \\node[legG,anchor=west] at ({f(xp + 1.65)},{f(zp / 2)}) {{$3{{,}}05$ m}};\n"
    s += f"\\draw[vecN] (0,{f(2.0 * ech)}) -- ++(50:1.1) node[legN,anchor=south east] {{$\\vec{{v}}_0$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_basket"] = basket()


# ====================================================================== exercice 10 : accélérateur linéaire
def accelerateur():
    s = "\\begin{tikzpicture}\n"
    x = 0.0
    longueurs = [0.7, 0.95, 1.15, 1.32]
    bornes = []
    for k, L in enumerate(longueurs):
        s += f"\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.6pt] ({f(x)},-0.3) rectangle ({f(x + L)},0.3);\n"
        bornes.append((x, x + L))
        x += L + 0.45
    s += f"\\draw[otNavy,line width=0.8pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2.2mm]}}] (-0.8,0) -- ({f(x - 0.1)},0);\n"
    s += "\\node[legN,anchor=east] at (-0.9,0) {protons};\n"
    for k, (a, b) in enumerate(bornes):
        c = (a + b) / 2
        s += f"\\draw[otInk!60,line width=0.6pt] ({f(c)},-0.3) -- ({f(c)},-0.85);\n"
        s += f"\\node[legG,anchor=north] at ({f(c)},0.75) {{tube {k + 1}}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({f((bornes[0][0] + bornes[0][1]) / 2)},-0.85) -- ({f((bornes[-1][0] + bornes[-1][1]) / 2)},-0.85);\n"
    s += f"\\node[leg,anchor=north] at ({f(x / 2 - 0.3)},-0.95) {{générateur de tension alternative}};\n"
    s += f"\\node[legO,anchor=north] at ({f(bornes[0][1] + 0.225)},-0.08) {{$U$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_accel"] = accelerateur()


# ====================================================================== exercice 11 : tennis
FIGURES["ex11_tennis"] = r"""\begin{tikzpicture}[x=0.27cm,y=1cm]
\draw[otInk!70,line width=0.8pt] (-1,0) -- (24,0);
\fill[otInk] (0,2.5) circle (2pt);
\draw[otInk!60,line width=0.6pt] (0,0) -- (0,2.5);
\node[leg,anchor=south] at (0,2.6) {balle};
\draw[otInk!80,line width=1.6pt] (11.9,0) -- (11.9,0.914);
\node[leg,anchor=south] at (11.9,0.95) {filet};
\draw[otOrange!85!black,line width=1.2pt] (18.3,0) -- (18.3,0.18);
\node[legO,anchor=south] at (18.3,0.2) {ligne de service};
\draw[vecN] (0,2.5) -- (4,2.5); \node[legN,anchor=south] at (2.6,2.55) {$\vec{v}_0$};
\draw[otMuted,line width=0.5pt,<->] (0,-0.3) -- (11.9,-0.3); \node[legG,anchor=north] at (5.95,-0.35) {$11{,}9$ m};
\draw[otMuted,line width=0.5pt,<->] (11.9,-0.3) -- (18.3,-0.3); \node[legG,anchor=north] at (15.1,-0.35) {$6{,}4$ m};
\draw[otMuted,line width=0.5pt,<->] (-2.5,0) -- (-2.5,2.5); \node[legG,anchor=east] at (-2.7,1.25) {$2{,}50$ m};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-11
# cours : portée selon l'angle de tir (v0 = 10 m/s, depuis le sol)
def portee():
    ech, v0 = 0.5, 10.0
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[axeF] (0,0) -- (5.9,0) node[legG,anchor=west] {$x$ (m)};\n"
    s += "\\draw[axeF] (0,0) -- (0,2.45) node[legG,anchor=south] {$z$ (m)};\n"
    styles = {30: "otOrange!85!black", 45: "otGreenDark", 60: "otNavy"}
    for al, coul in styles.items():
        a = radians(al)
        xmax = v0 ** 2 * sin(2 * a) / g
        pts = []
        for i in range(61):
            x = xmax * i / 60
            pts.append((x * ech, (x * tan(a) - g * x * x / (2 * v0 ** 2 * cos(a) ** 2)) * ech))
        s += f"\\draw[{coul},line width=1.1pt] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
        xs, zs = xmax / 2 * ech, (v0 * sin(a)) ** 2 / (2 * g) * ech
        s += f"\\node[leg,text={coul},anchor=south] at ({f(xs)},{f(zs + 0.08)}) {{${al}^\\circ$}};\n"
    for val, txt in ((v0 ** 2 * sin(radians(60)) / g, "8,8"), (v0 ** 2 / g, "10,2")):
        s += f"\\fill[otInk] ({f(val * ech)},0) circle (1.6pt);\n"
        s += f"\\node[legG,anchor=north] at ({f(val * ech)},-0.08) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_portee"] = portee()


# exercice 3 (corrigé) : trajectoire et point d'impact
def table_cor():
    ech = 2.5
    h, v0 = 0.80, 1.5
    t_f = sqrt(2 * h / g)
    xi = v0 * t_f * ech
    pts = [(v0 * t * ech, (h - g * t * t / 2) * ech) for t in [t_f * i / 30 for i in range(31)]]
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!60] (-2.2,{f(h * ech)}) rectangle (0,{f(h * ech - 0.15)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (-2.2,{f(h * ech)}) -- (0,{f(h * ech)}) -- (0,{f(h * ech - 0.15)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (-0.15,{f(h * ech - 0.15)}) -- (-0.15,0);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-2.4,0) -- (2.6,0);\n"
    s += f"\\draw[trajV] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    s += f"\\filldraw[fill=otGreenDark,draw=otGreenDark] ({f(xi)},0) circle (2pt);\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (0,-0.3) -- ({f(xi)},-0.3); \\node[legV,anchor=north] at ({f(xi / 2)},-0.35) {{$0{{,}}61$ m}};\n"
    s += f"\\draw[otMuted,line width=0.5pt,<->] (-0.5,0) -- (-0.5,{f(h * ech)}); \\node[legG,anchor=east] at (-0.55,{f(h * ech / 2)}) {{$0{{,}}80$ m}};\n"
    s += f"\\node[legV,anchor=south west] at ({f(xi * 0.55)},{f(h * ech * 0.75)}) {{$t \\approx 0{{,}}40$ s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = table_cor()


# exercice 7 (corrigé) : électron dévié vers la plaque positive, force opposée au champ
def deviation_cor():
    s = condensateur(electron="deviation", vert=True).replace("\\end{tikzpicture}", "")
    y = 1.0 + 0.55 * (0.8 / 4.0) ** 2 * 1.0
    s += f"\\draw[vecO] (0.8,{f(y)}) -- (0.8,{f(y + 0.6)});\n"
    s += f"\\node[legO,anchor=west] at (0.88,{f(y + 0.42)}) {{$\\vec{{F}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor"] = deviation_cor()


# exercice 9 (corrigé) : deux tirs, 7,5 m/s (panier) et 7,0 m/s (trop court)
def basket_cor():
    ech = 0.75
    a = radians(50)
    v_ok = sqrt(g * 4.6 ** 2 / (2 * cos(a) ** 2 * (4.6 * tan(a) - 1.05)))
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (4.6,0);\n"
    for v0, st in ((v_ok, "otGreenDark,line width=1.2pt"), (7.0, "otNavy,line width=1.0pt,dash pattern=on 4pt off 2.5pt")):
        pts = []
        for i in range(41):
            x = 4.6 * i / 40
            pts.append((x * ech, (-g * x * x / (2 * v0 ** 2 * cos(a) ** 2) + x * tan(a) + 2.0) * ech))
        s += f"\\draw[{st}] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otNavy] (0,{f(2.0 * ech)}) circle (0.12);\n"
    xp, zp = 4.6 * ech, 3.05 * ech
    s += f"\\draw[otOrange!85!black,line width=1.6pt] ({f(xp - 0.25)},{f(zp)}) -- ({f(xp + 0.25)},{f(zp)});\n"
    s += f"\\draw[otInk!70,line width=1pt] ({f(xp + 0.25)},{f(zp)}) -- ({f(xp + 0.45)},{f(zp)}) -- ({f(xp + 0.45)},0);\n"
    s += f"\\node[leg,anchor=south west] at ({f(xp + 0.5)},{f(zp)}) {{panier}};\n"
    s += "\\draw[otGreenDark,line width=1.2pt] (0.3,0.75) -- (0.8,0.75);\n"
    s += "\\node[legV,anchor=west] at (0.9,0.75) {$7{,}5$ m/s : panier};\n"
    s += "\\draw[otNavy,line width=1.0pt,dash pattern=on 4pt off 2.5pt] (0.3,0.35) -- (0.8,0.35);\n"
    s += "\\node[legN,anchor=west] at (0.9,0.35) {$7{,}0$ m/s : raté};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = basket_cor()


# exercice 11 (corrigé) : services à 50 m/s (faute) et 25,6 m/s (sur la ligne)
def tennis_cor():
    s = "\\begin{tikzpicture}[x=0.19cm,y=1cm]\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-1,0) -- (38,0);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,0) -- (0,2.5);\n"
    s += "\\fill[otInk] (0,2.5) circle (2pt);\n"
    s += "\\draw[otInk!80,line width=1.6pt] (11.9,0) -- (11.9,0.914);\n"
    s += "\\node[leg,anchor=east] at (11.4,0.5) {filet};\n"
    s += "\\draw[otOrange!85!black,line width=1.2pt] (18.3,0) -- (18.3,0.18);\n"
    for v0, st in ((50.0, "otNavy,line width=1.0pt,dash pattern=on 4pt off 2.5pt"),
                   (18.3 / sqrt(2 * 2.5 / g), "otGreenDark,line width=1.2pt")):
        xmax = v0 * sqrt(2 * 2.5 / g)
        pts = [(xmax * i / 50, 2.5 - g * (xmax * i / 50) ** 2 / (2 * v0 ** 2)) for i in range(51)]
        s += f"\\draw[{st}] plot[smooth] coordinates {{{' '.join(f'({f(x)},{f(z)})' for x, z in pts)}}};\n"
    s += "\\node[legG,anchor=north] at (0,-0.1) {0};\n"
    s += "\\node[legG,anchor=north] at (11.9,-0.1) {$11{,}9$};\n"
    s += "\\node[legO,anchor=north] at (18.3,-0.1) {$18{,}3$};\n"
    s += "\\node[legN,anchor=north] at (35.7,-0.1) {$35{,}7$};\n"
    s += "\\node[legG,anchor=west] at (38.3,0) {$x$ (m)};\n"
    s += "\\draw[otNavy,line width=1.0pt,dash pattern=on 4pt off 2.5pt] (21,2.55) -- (24,2.55);\n"
    s += "\\node[legN,anchor=west] at (24.5,2.55) {$50$ m/s : faute};\n"
    s += "\\draw[otGreenDark,line width=1.2pt] (21,2.15) -- (24,2.15);\n"
    s += "\\node[legV,anchor=west] at (24.5,2.15) {$25{,}6$ m/s : sur la ligne};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor"] = tennis_cor()


# exercice 12 (corrigé) : forces sur la gouttelette immobile
def millikan_cor():
    s = condensateur(gouttelette=True).replace("\\end{tikzpicture}", "")
    s = s.replace("\\node[leg,anchor=south] at (2.0,1.18) {gouttelette};\n", "")
    s += "\\draw[vecV] (2.0,1.12) -- (2.0,1.8);\n\\node[legV,anchor=west] at (2.1,1.55) {$\\vec{F}$};\n"
    s += "\\draw[vecV] (2.0,0.88) -- (2.0,0.2);\n\\node[legV,anchor=west] at (2.1,0.45) {$\\vec{P}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor"] = millikan_cor()


# ====================================================================== reprise du 2026-11-19
from math import sqrt as _sqrt


def _f(x):
    return f"{x:.3f}"


# ---------------------------------------------------------------------- cours : indépendance des mouvements
def _independance():
    h, c, dx = 3.0, 0.12, 0.75
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otRule!45] (-0.6,-0.18) rectangle (4.4,0);\n\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (4.4,0);\n"
    for k in range(1, 5):
        z = h - c * k * k
        s += f"\\draw[tirets] (0.12,{_f(z)}) -- ({_f(dx * k - 0.12)},{_f(z)});\n"
    for k in range(6):
        z = h - c * k * k
        s += f"\\fill[otOrange!85!black] (0,{_f(z)}) circle (2.4pt);\n"
        s += f"\\fill[otNavy] ({_f(dx * k)},{_f(z)}) circle (2.4pt);\n"
    s += "\\draw[vecN] (0.15,3.25) -- (0.95,3.25);\n\\node[legN,anchor=west] at (1.0,3.25) {$\\vec{v}_0$ horizontale};\n"
    s += "\\node[legO,anchor=east,align=right] at (-0.2,1.6) {balle\\\\lâchée};\n"
    s += "\\node[legN,anchor=west,align=left] at (2.65,1.9) {balle lancée\\\\horizontalement};\n"
    s += "\\node[legG,anchor=north,align=center] at (1.9,-0.3) {une image tous les $\\tau$ : à chaque date,\\\\les deux balles sont à la même hauteur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_independance"] = _independance()

# ---------------------------------------------------------------------- cours : énergies du ballon (programme Python)
FIGURES["c_energies"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=1.75, ymin=0, ymax=34,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,0.4,...,1.6}, ytick={0,10,20,30}, xticklabel style={/pgf/number format/fixed,/pgf/number format/use comma},
  xlabel={$t$ (s)}, ylabel={énergie (J)}, clip=false]
\addplot[otGreenDark,line width=1.2pt,domain=0:1.6] {29.905};
\addplot[otNavy,line width=1.2pt,domain=0:1.6,samples=60] {0.25*(36+(8-9.81*x)^2)};
\addplot[otOrange!85!black,line width=1.2pt,domain=0:1.6,samples=60] {4.905*(1+8*x-4.905*x^2)};
\node[legV,anchor=west] at (axis cs:1.62,29.9) {$E_{\mathrm{m}}$};
\node[legN,anchor=west] at (axis cs:1.62,24.3) {$E_{\mathrm{c}}$};
\node[legO,anchor=west] at (axis cs:1.62,5.6) {$E_{\mathrm{p}}$};
\node[legG,anchor=north] at (axis cs:0.82,8.6) {sommet : $E_{\mathrm{c}} = 9{,}0$ J};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 1 : z(t) de la chute (corrigé)
FIGURES["ex1_chute_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.4cm, height=4.6cm, xmin=0, xmax=2.2, ymin=0, ymax=23,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,0.5,...,2}, ytick={0,5,...,20}, xticklabel style={/pgf/number format/fixed,/pgf/number format/use comma},
  xlabel={$t$ (s)}, ylabel={$z$ (m)}, clip=false]
\addplot[otNavy,line width=1.3pt,domain=0:2.019,samples=60] {20-4.905*x^2};
\draw[tirets] (axis cs:0,10) -- (axis cs:1.428,10) -- (axis cs:1.428,0);
\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 3pt off 2pt] (axis cs:1.01,0) -- (axis cs:1.01,18.6);
\addplot[only marks,mark=*,mark size=2.2pt,otGreenDark] coordinates {(1.428,10)};
\node[legV,anchor=south west] at (axis cs:1.47,10.4) {mi-hauteur :\\$1{,}43$ s};
\node[legO,anchor=south west] at (axis cs:0.98,18.7) {moitié de la durée : $1{,}01$ s};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 2 : forces dans le condensateur (corrigé)
FIGURES["ex2_plaques_cor"] = r"""\begin{tikzpicture}
\draw[plaque] (0,2.4) rectangle (4.6,2.6); \draw[plaque] (0,-0.1) rectangle (4.6,0.1);
\node[leg,anchor=east] at (-0.1,2.5) {A ($+$)}; \node[leg,anchor=east] at (-0.1,0) {($-$)};
\foreach \x in {0.5,1.3}{\draw[vecO] (\x,2.2) -- (\x,0.35);}
\node[legO,anchor=west] at (1.4,1.9) {$\vec{E}$};
\fill[otInk] (2.6,1.25) circle (2.2pt); \node[leg,anchor=north] at (2.6,1.13) {électron};
\draw[vecV] (2.6,1.33) -- (2.6,2.15); \node[legV,anchor=west] at (2.7,1.9) {$\vec{F}$};
\fill[otNavy] (3.9,2.25) circle (2.2pt); \node[leg,anchor=west] at (4.0,2.1) {proton};
\draw[vecN] (3.9,2.15) -- (3.9,0.4); \node[legN,anchor=west] at (4.0,0.75) {$\vec{v}$};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 4 : énergies en fonction de l'altitude (corrigé)
FIGURES["ex4_energies_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=4.8, ymin=0, ymax=2.9,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,1,...,4}, ytick={0,0.5,...,2.5}, yticklabel style={/pgf/number format/fixed,/pgf/number format/use comma},
  xlabel={$z$ (m)}, ylabel={énergie (J)}, clip=false]
\addplot[otGreenDark,line width=1.2pt,domain=0:4.262] {2.5086};
\addplot[otOrange!85!black,line width=1.2pt,domain=0:4.262] {0.5886*x};
\addplot[otNavy,line width=1.2pt,domain=0:4.262] {2.5086-0.5886*x};
\draw[tirets] (axis cs:1,0) -- (axis cs:1,2.5086);
\draw[tirets] (axis cs:4.262,0) -- (axis cs:4.262,2.5086);
\node[legV,anchor=south] at (axis cs:2.6,2.55) {$E_{\mathrm{m}} \approx 2{,}51$ J};
\node[legN,anchor=north east] at (axis cs:0.95,1.6) {$E_{\mathrm{c}}$};
\node[legO,anchor=south east] at (axis cs:3.0,1.85) {$E_{\mathrm{p}}$};
\node[legG,anchor=north] at (axis cs:1,-0.33) {lancer};
\node[legG,anchor=north] at (axis cs:4.262,-0.33) {sommet};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 5 : canon à électrons (corrigé)
FIGURES["ex5_canon_cor"] = r"""\begin{tikzpicture}
\draw[plaque] (-0.1,0) rectangle (0.1,2.4);
\draw[plaque] (3.4,0) rectangle (3.6,1.0); \draw[plaque] (3.4,1.4) rectangle (3.6,2.4);
\node[leg,anchor=south] at (0,2.45) {C ($-$)}; \node[leg,anchor=south] at (3.5,2.45) {A ($+$)};
\draw[vecO] (3.2,1.95) -- (0.35,1.95); \node[legO,anchor=south] at (1.8,2.0) {$\vec{E}$ (de A vers C)};
\fill[otInk] (0.3,1.2) circle (2.2pt);
\draw[vecV] (0.45,1.2) -- (1.6,1.2); \node[legV,anchor=north] at (1.05,1.1) {$\vec{F}$};
\draw[vecN] (3.7,1.2) -- (4.9,1.2); \node[legN,anchor=north west,align=left] at (3.75,1.05) {$v \approx 2{,}7 \times 10^{7}$\\m/s};
\node[legG,anchor=north] at (1.75,-0.1) {$d = 2{,}0$ cm, $U_{\mathrm{AC}} = 2{,}0$ kV};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 10 : vitesse en fonction du nombre d'intervalles (corrigé)
_v1 = _sqrt(2 * 8.0e-15 / 1.67e-27) / 1e6
_pts10 = " ".join(f"({n},{_v1 * _sqrt(n):.4f})" for n in range(1, 11))
FIGURES["ex10_accel_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=10.8, ymin=0, ymax=11.5,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,1,...,10}, ytick={0,2,...,10}, xlabel={$n$}, ylabel={$v$ ($10^6$ m/s)}, clip=false]
\addplot[otNavy,line width=0.8pt,domain=0:10,samples=80] {""" + f"{_v1:.4f}" + r"""*sqrt(x)};
\addplot[only marks,mark=*,mark size=2.2pt,otNavy] coordinates {""" + _pts10 + r"""};
\addplot[only marks,mark=*,mark size=2.8pt,otGreenDark] coordinates {(1,""" + f"{_v1:.4f}" + r""") (4,""" + f"{2 * _v1:.4f}" + r""")};
\node[legV,anchor=north west] at (axis cs:4.2,5.9) {$v_4 = 2\,v_1$};
\node[legN,anchor=south east,align=right] at (axis cs:10,10.2) {$v$ proportionnelle à $\sqrt{n}$};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas des énoncés
# Énoncé ex. 2 : condensateur plan, sans le champ
FIGURES["en2_plaques"] = r"""\begin{tikzpicture}
\draw[plaque] (0,2.4) rectangle (4.6,2.6); \draw[plaque] (0,-0.1) rectangle (4.6,0.1);
\node[leg,anchor=east] at (-0.1,2.5) {A (borne $+$)}; \node[leg,anchor=east] at (-0.1,0) {B};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (5.0,0.1) -- (5.0,2.4);
\node[legG,anchor=west] at (5.1,1.25) {$d = 4{,}0$ cm};
\node[legG,anchor=north] at (2.3,-0.2) {$U = 200$ V entre les plaques};
\end{tikzpicture}"""

# Énoncé ex. 5 : canon à électrons, sans polarité ni champ
FIGURES["en5_canon"] = r"""\begin{tikzpicture}
\draw[plaque] (-0.1,0) rectangle (0.1,2.4);
\draw[plaque] (3.4,0) rectangle (3.6,1.0); \draw[plaque] (3.4,1.4) rectangle (3.6,2.4);
\node[leg,anchor=south] at (0,2.45) {cathode C}; \node[leg,anchor=south] at (3.5,2.45) {anode A};
\fill[otInk] (0.3,1.2) circle (2.2pt);
\node[leg,anchor=west,align=left] at (0.45,1.2) {électron émis\\sans vitesse};
\node[legG,anchor=west] at (3.7,1.2) {trou};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0.1,-0.3) -- (3.4,-0.3);
\node[legG,anchor=north] at (1.75,-0.35) {$d = 2{,}0$ cm, $U_{\mathrm{AC}} = 2{,}0$ kV};
\end{tikzpicture}"""

# Énoncé ex. 6 : le lancer du poids (vitesse initiale, angle, hauteur), sans la trajectoire
FIGURES["en6_lancer"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (-0.6,-0.18) rectangle (6.2,0); \draw[otInk!70,line width=0.9pt] (-0.6,0) -- (6.2,0);
\draw[axeF] (0,0) -- (0,3.2); \node[legG,anchor=south] at (0,3.2) {$z$};
\draw[axeF] (0,0) -- (6.0,0); \node[legG,anchor=west] at (6.0,0.15) {$x$};
\node[legG,anchor=north east] at (0,0) {$O$};
\fill[otInk] (0,2.0) circle (2.2pt);
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-0.35,0) -- (-0.35,2.0);
\node[legG,anchor=east] at (-0.4,1.0) {$h = 2{,}0$ m};
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,2.0) -- (2.0,2.0);
\draw[vecN] (0,2.0) -- ({1.6*cos(40)},{2.0+1.6*sin(40)});
\node[legN,anchor=south] at ({1.6*cos(40)},{2.08+1.6*sin(40)}) {$\vec{v}_0$};
\draw[otNavy,line width=0.6pt] (0.75,2.0) arc[start angle=0,end angle=40,radius=0.75];
\node[legN,anchor=west] at (0.82,2.27) {$\alpha$};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé
# Énoncé ex. 1 : chute libre depuis 20 m, axe Oz vers le haut, origine au sol
FIGURES["en1_chute"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (-1.4,-0.18) rectangle (1.6,0); \draw[otInk!70,line width=0.9pt] (-1.4,0) -- (1.6,0);
\node[legG,anchor=north east] at (1.6,-0.2) {sol};
\draw[axeF] (0,0) -- (0,3.4); \node[legG,anchor=south] at (0,3.4) {$z$};
\node[legG,anchor=north east] at (-0.05,-0.02) {$O$};
\filldraw[draw=otNavy,fill=otNavy!30,line width=0.7pt] (0.45,2.8) circle (0.13);
\node[leg,anchor=west] at (0.65,2.8) {bille lâchée sans vitesse};
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,2.8) -- (0.32,2.8);
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-0.4,0) -- (-0.4,2.8);
\node[legG,anchor=east] at (-0.45,1.4) {$h = 20$ m};
\end{tikzpicture}"""

# Énoncé ex. 4 : la balle lancée verticalement vers le haut depuis 1,0 m
FIGURES["en4_balle"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (-1.4,-0.18) rectangle (1.8,0); \draw[otInk!70,line width=0.9pt] (-1.4,0) -- (1.8,0);
\node[legG,anchor=north east] at (1.8,-0.2) {sol};
\filldraw[draw=otOrange!85!black,fill=otOrange!40,line width=0.7pt] (0,1.0) circle (0.15);
\draw[vecN] (0,1.2) -- (0,2.5); \node[legN,anchor=west] at (0.12,2.2) {$v_0 = 8{,}0$ m/s};
\node[leg,anchor=west] at (0.25,1.0) {balle, $m = 60$ g};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-0.5,0) -- (-0.5,1.0);
\node[legG,anchor=east] at (-0.55,0.5) {$h = 1{,}0$ m};
\end{tikzpicture}"""
