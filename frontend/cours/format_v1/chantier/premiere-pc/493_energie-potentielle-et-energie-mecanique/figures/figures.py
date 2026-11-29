# -*- coding: utf-8 -*-
"""Figures de la notion « Énergie potentielle et énergie mécanique » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Altitudes et énergies calculées (E_pp = m g z, E_c = m v²/2), courbes d'énergie tracées à partir des équations du
mouvement, géométrie du pendule exacte (h = L(1 − cos θ)), rebonds calculés, bilans en barres et en cascade.
"""
from math import cos, sin, radians, sqrt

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
G = 9.8
C_EC, C_EPP, C_EM = "otOrange!75", "otNavy!60", "otGreenDark!60"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fl(x, d=1):
    """Nombre à la française : virgule décimale, espace fine entre les milliers."""
    t = f"{abs(x):,.{d}f}".replace(",", "\\,").replace(".", "{,}")
    return ("-" if x < 0 and round(abs(x), d) != 0 else "") + t


# ====================================================================== barres groupées Ec / Epp / Em
def groupes(titre, positions, unite, k, d=1, legende=True):
    """positions : liste (nom, Ec, Epp) ; Em = Ec + Epp."""
    s = "\\begin{tikzpicture}\n"
    x = 0.0
    hmax = max(ec + ep for _, ec, ep in positions)
    for nom, ec, ep in positions:
        for j, (val, c) in enumerate(((ec, C_EC), (ep, C_EPP), (ec + ep, C_EM))):
            xx = x + 0.66 * j
            if val * k > 0.005:
                s += f"\\fill[{c}] ({xx:.2f},0) rectangle ({xx + 0.5:.2f},{val * k:.3f});\n"
            s += f"\\node[leg,anchor=south,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({xx + 0.25:.2f},{val * k + 0.03:.3f}) {{${fl(val, d)}$}};\n"
        s += f"\\node[legG,anchor=north,align=center] at ({x + 0.91:.2f},-0.08) {{{nom}}};\n"
        x += 2.5
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.2,0) -- ({x - 0.5:.2f},0);\n"
    s += f"\\node[legN,anchor=south west] at (-0.2,{hmax * k + 0.45:.3f}) {{{titre} (en {unite})}};\n"
    if legende:
        y = -1.05
        for j, (nom, c) in enumerate((("$E_c$", C_EC), ("$E_{pp}$", C_EPP), ("$E_m$", C_EM))):
            s += f"\\fill[{c}] ({0.0 + 1.5 * j:.2f},{y - 0.12:.2f}) rectangle ({0.3 + 1.5 * j:.2f},{y + 0.12:.2f});\n"
            s += f"\\node[leg,anchor=west] at ({0.35 + 1.5 * j:.2f},{y:.2f}) {{{nom}}};\n"
    return s + "\\end{tikzpicture}"


# ====================================================================== cascade (bilan avec frottements)
def cascade(titre, etapes, unite, k, d=0):
    s = "\\begin{tikzpicture}\n"
    niveau, x, hmax = 0.0, 0.0, 0.0
    for nom, v, t in etapes:
        if t == "niv":
            bas, haut, c = 0.0, v, C_EM
            niveau = v
        else:
            bas, haut = (niveau, niveau + v) if v >= 0 else (niveau + v, niveau)
            c = "otGreenDark!60" if v >= 0 else "red!55"
            s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({x - 0.55:.2f},{niveau * k:.3f}) -- ({x:.2f},{niveau * k:.3f});\n"
            niveau += v
        s += f"\\fill[{c}] ({x:.2f},{bas * k:.3f}) rectangle ({x + 1.1:.2f},{haut * k:.3f});\n"
        val = f"${'+' if (t == 'var' and v > 0) else ''}{fl(v, d)}$ {unite}"
        s += f"\\node[leg,anchor=south] at ({x + 0.55:.2f},{max(haut, bas) * k + 0.04:.3f}) {{{val}}};\n"
        s += f"\\node[legG,anchor=north,align=center] at ({x + 0.55:.2f},-0.1) {{{nom}}};\n"
        hmax = max(hmax, haut, bas)
        x += 1.65
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.25,0) -- ({x - 0.3:.2f},0);\n"
    s += f"\\node[legN,anchor=south west] at (-0.25,{hmax * k + 0.5:.3f}) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


# ====================================================================== cours : énergie potentielle (pot de fleurs)
def immeuble_pot():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!60] (0,0) rectangle (1.6,4.4);\n"
    s += "\\draw[sol] (-0.6,0) -- (5.6,0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (1.6,3.6) -- (2.4,3.6) -- (2.4,3.9);\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!70] (1.9,3.6) -- (2.15,3.6) -- (2.2,3.9) -- (1.85,3.9) -- cycle;\n"
    s += "\\fill[otGreenDark!70] (2.02,4.05) circle (0.13);\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (3.0,-0.1) -- (3.0,4.5);\n\\node[leg,anchor=south] at (3.0,4.5) {$z$};\n"
    for z, txt in ((0.0, "sol : $z = 0$, $E_{pp} = 0$"), (1.8, "$z = 3{,}0$ m : $E_{pp} \\approx 59$ J"),
                   (3.6, "$z = 6{,}0$ m : $E_{pp} \\approx 118$ J")):
        s += f"\\draw[otInk!70] (2.92,{z:.2f}) -- (3.08,{z:.2f});\n"
        s += f"\\node[leg,anchor=west] at (3.15,{z + (0.18 if z == 0 else 0):.2f}) {{{txt}}};\n"
    s += "\\draw[pointille] (2.2,3.6) -- (2.92,3.6);\n"
    s += "\\node[legG,anchor=north west] at (-0.6,-0.1) {pot de fleurs : $m = 2{,}0$ kg ; axe $(Oz)$ vers le haut, origine au sol};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_epp"] = immeuble_pot()

FIGURES["c_chute"] = groupes("bille de $0{,}50$ kg lâchée de $10$ m", [("$z = 10$ m", 0, 49), ("$z = 5{,}0$ m", 24.5, 24.5), ("au sol", 49, 0)],
                             "J", 0.05)


# ====================================================================== pendule
def pendule(theta=30, L=3.2, cor=False, energies=True):
    t = radians(theta)
    ox, oy = 0.0, 0.0
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otInk!25] (-1.4,0) rectangle (1.4,0.15);\n\\draw[otInk!70,line width=0.8pt] (-1.4,0) -- (1.4,0);\n"
    ax, ay = -L * sin(t), -L * cos(t)
    cx, cy = L * sin(t), -L * cos(t)
    s += f"\\draw[pointille] (0,0) -- (0,{-L - 0.35:.2f});\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] ({ax:.3f},{ay:.3f}) arc[start angle={-90 - theta},end angle={-90 + theta},radius={L}];\n"
    s += f"\\draw[otInk!80,line width=0.8pt] (0,0) -- ({ax:.3f},{ay:.3f});\n"
    s += f"\\draw[otInk!35,line width=0.6pt] (0,0) -- ({cx:.3f},{cy:.3f}) (0,0) -- (0,{-L:.2f});\n"
    s += f"\\shade[ball color=otOrange!70] ({ax:.3f},{ay:.3f}) circle (0.14);\n"
    s += f"\\draw[otInk!50,line width=0.6pt,fill=white] (0,{-L:.3f}) circle (0.14) ({cx:.3f},{cy:.3f}) circle (0.14);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,-0.9) arc[start angle=-90,end angle={-90 - theta},radius=0.9];\n"
    s += f"\\node[leg] at ({-1.3 * sin(t / 2):.3f},{-1.3 * cos(t / 2):.3f}) {{${theta}°$}};\n"
    s += "\\node[leg,anchor=south east] at (-0.05,0.02) {$O$};\n"
    s += f"\\node[leg,anchor=south east] at ({ax - 0.1:.3f},{ay + 0.1:.3f}) {{$A$}};\n\\node[leg,anchor=north] at (0,{-L - 0.16:.3f}) {{$B$}};\n"
    s += f"\\node[leg,anchor=west] at ({cx + 0.18:.3f},{cy:.3f}) {{$C$}};\n"
    s += f"\\node[leg,anchor=south] at ({ax / 2 - 0.25:.3f},{ay / 2:.3f}) {{$L$}};\n"
    # hauteur h entre A et B
    s += f"\\draw[pointille] ({ax:.3f},{ay:.3f}) -- ({-L * sin(t) - 0.9:.3f},{ay:.3f}) (0,{-L:.3f}) -- ({-L * sin(t) - 0.9:.3f},{-L:.3f});\n"
    s += f"\\draw[cote] ({-L * sin(t) - 0.8:.3f},{-L:.3f}) -- ({-L * sin(t) - 0.8:.3f},{ay:.3f});\n"
    s += f"\\node[leg,anchor=east] at ({-L * sin(t) - 0.85:.3f},{(ay - L) / 2:.3f}) {{$h$}};\n"
    if cor:
        s += f"\\draw[cote,otNavy] (2.1,0) -- (2.1,{ay:.3f});\n\\draw[pointille] (1.4,0) -- (2.2,0);\n"
        s += f"\\node[legN,anchor=west,align=left] at (2.2,{ay / 2:.2f}) {{$L \\cos\\theta$ : hauteur de $A$\\\\sous le point d’attache}};\n"
        s += f"\\node[legN,anchor=north west,align=left] at (2.2,{ay - 0.3:.2f}) {{$h = L - L\\cos\\theta$\\\\$h = L(1 - \\cos\\theta)$}};\n"
    elif energies:
        s += f"\\node[legG,anchor=south west,align=left] at (2.1,{ay + 0.9:.2f}) {{en $A$ et en $C$ : $v = 0$,\\\\$E_{{pp}}$ maximale}};\n"
        s += f"\\node[legG,anchor=north west,align=left] at (2.3,{ay - 0.2:.2f}) {{en $B$ : $E_{{pp}}$ minimale,\\\\$E_c$ et $v$ maximales}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_pendule"] = pendule()
FIGURES["en5_pendule"] = pendule(energies=False)
FIGURES["ex5_cor"] = pendule(cor=True)

FIGURES["c_ski"] = cascade("skieuse, de $A$ à $B$ (en kJ)", [("$E_m(A)$", 23.5, "niv"), ("frottements", -11.5, "var"), ("$E_m(B)$", 12.0, "niv")],
                           "kJ", 0.11, 1)


# ====================================================================== exercice 1 : immeuble
NIV1 = [("parking", -3.0), ("rez-de-chaussée", 0.0), ("$5^e$ étage", 15.0), ("$10^e$ étage", 30.0)]


def immeuble(cor=False):
    k = 0.11
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otInk!10,draw=otInk!60] (0,{-3.0 * k:.3f}) rectangle (1.8,{33 * k:.3f});\n"
    s += f"\\fill[otInk!25] (0,{-3.0 * k:.3f}) rectangle (1.8,0);\n"
    s += "\\draw[sol] (-0.6,0) -- (0,0) (1.8,0) -- (2.0,0);\n"

    def y_lab(z):
        # parking : au milieu du sous-sol ; rez-de-chaussée : juste au-dessus du sol ; étages : au-dessus du plancher
        return -0.2 if z < 0 else (0.2 if z == 0 else z * k + 0.17)

    for nom, z in NIV1:
        s += f"\\draw[otInk!50,line width=0.5pt] (0,{z * k:.3f}) -- (1.8,{z * k:.3f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y_lab(z):.3f}) {{{nom}}};\n"
    s += f"\\filldraw[fill=otOrange!40,draw=otInk!70] (0.75,{30 * k:.3f}) rectangle (1.05,{30 * k + 0.35:.3f});\n"
    if cor:
        for nom, z in NIV1:
            e1, e2 = 60 * G * z, 60 * G * (z + 3.0)
            s += f"\\node[legN,anchor=west] at (2.1,{y_lab(z):.3f}) {{${fl(e1, 0)}$ J}};\n"
            s += f"\\node[legO,anchor=west] at (4.5,{y_lab(z):.3f}) {{${fl(e2, 0)}$ J}};\n"
        s += f"\\node[legN,anchor=south west] at (2.1,{33 * k + 0.05:.3f}) {{origine au sol}};\n"
        s += f"\\node[legO,anchor=south west] at (4.5,{33 * k + 0.05:.3f}) {{origine au parking}};\n"
    else:
        s += f"\\node[legG,anchor=west,align=left] at (2.1,{20 * k:.3f}) {{hauteurs par rapport au sol :\\\\parking : $-3{{,}}0$ m\\\\$5^e$ étage : $15$ m\\\\$10^e$ étage : $30$ m}};\n"
        s += f"\\node[legG,anchor=west] at (2.1,{4 * k:.3f}) {{personne : $m = 60$ kg}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_immeuble"] = immeuble()
FIGURES["ex1_cor"] = immeuble(cor=True)


# ====================================================================== exercice 2 : pomme
def pommier():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=brown!45,draw=otInk!60] (-0.12,0) rectangle (0.12,2.2);\n"
    s += "\\fill[otGreenDark!35] (0,3.0) ellipse (1.3 and 0.9);\n"
    s += "\\draw[sol] (-1.6,0) -- (1.3,0);\n"
    k = 0.9
    for nom, z in (("A", 3.0), ("B", 1.5), ("C", 0.0)):
        y = z * k + 0.12
        if nom == "A":
            s += f"\\shade[ball color=red!65] (0.9,{y:.2f}) circle (0.12);\n"
        else:
            s += f"\\draw[otInk!50,fill=white] (0.9,{y:.2f}) circle (0.12);\n"
        s += f"\\node[leg,anchor=west] at (1.08,{y:.2f}) {{${nom}$}};\n"
        s += f"\\draw[pointille] (1.4,{y:.2f}) -- (2.9,{y:.2f});\n"
        val = "0" if z == 0 else fl(z)
        s += f"\\node[leg,anchor=west] at (3.0,{y:.2f}) {{$z_{nom} = {val}$" + (" m" if z else "") + "};\n"
    s += "\\node[legG,anchor=north] at (1.5,-0.1) {pomme : $m = 0{,}15$ kg, lâchée sans vitesse en $A$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_pommier"] = pommier()
E2 = 0.15 * G * 3.0
FIGURES["ex2_cor"] = groupes("pomme", [("en $A$", 0, 4.41), ("en $B$", 2.20, 2.21), ("en $C$", 4.41, 0)], "J", 0.45, 2)


# ====================================================================== exercice 3 : courbes d'énergie
M3, V3 = 0.20, 10.0
T3 = 2 * V3 / G


def courbes3(cor=False):
    ec = f"0.5*{M3}*({V3}-9.8*x)^2"
    ep = f"{M3}*9.8*({V3}*x-4.9*x^2)"
    corps = f"\\addplot[otOrange,line width=1.1pt,domain=0:{T3:.4f},samples=80] {{{ec}}};\n"
    corps += f"\\addplot[otNavy,line width=1.1pt,domain=0:{T3:.4f},samples=80] {{{ep}}};\n"
    corps += f"\\addplot[otGreenDark,line width=1.1pt,domain=0:{T3:.4f}] {{{0.5 * M3 * V3 ** 2}}};\n"
    noms = ("$E_c$", "$E_{pp}$", "$E_m$") if cor else ("1", "2", "3")
    # étiquettes posées là où les courbes sont bien séparées (t = 0,62 s : Ec ≈ 1,5 J, Epp ≈ 8,5 J)
    for (tx, ty, anc), nom, st in zip(((0.62, 2.1, "south"), (0.62, 7.6, "north"), (1.45, 10.4, "south")), noms, ("legO", "legN", "legV")):
        corps += f"\\node[{st},anchor={anc},inner sep=1pt] at (axis cs:{tx},{ty}) {{{nom}}};\n"
    if cor:
        corps += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:1.02,0) -- (axis cs:1.02,10);\n"
        corps += "\\node[legG,anchor=north east,align=right,inner sep=1pt] at (axis cs:0.98,6.4) {sommet :\\\\$t \\approx 1{,}0$ s\\\\$E_c = 0$};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=2.2, ymin=0, ymax=12, xtick={0,0.5,...,2}, ytick={0,2,...,12}, "
        "xticklabels={$0$,$0{,}5$,$1$,$1{,}5$,$2$}, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$t$ (s)}, ylabel={énergie (J)}]\n" + corps + "\\end{axis}\n")


FIGURES["en3_courbes"] = courbes3()
FIGURES["ex3_cor"] = courbes3(cor=True)


# ====================================================================== exercice 4 : montagnes russes
PTS4 = [("A", 0.4, 30.0), ("B", 2.6, 5.0), ("C", 4.4, 20.0), ("D", 6.0, 12.0)]


def montagnes():
    k = 0.1
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.4,0) -- (7.4,0);\n"
    s += ("\\draw[otNavy!70,line width=1.6pt] (-0.2,3.0) -- (0.4,3.0) .. controls (1.2,3.0) and (1.6,0.5) .. (2.6,0.5) "
          ".. controls (3.5,0.5) and (3.6,2.0) .. (4.4,2.0) .. controls (5.1,2.0) and (5.3,1.2) .. (6.0,1.2) -- (7.2,1.2);\n")
    for nom, x, z in PTS4:
        s += f"\\fill[otInk] ({x},{z * k:.2f}) circle (0.06);\n\\node[leg,anchor=south] at ({x},{z * k + 0.08:.2f}) {{${nom}$}};\n"
        s += f"\\draw[pointille] ({x},0) -- ({x},{z * k - 0.08:.2f});\n\\node[legG,anchor=north] at ({x},-0.05) {{${fl(z, 0)}$ m}};\n"
    s += "\\node[legG,anchor=west,align=left] at (0.6,3.6) {wagon de $500$ kg, en $A$ à $2{,}0\\ \\mathrm{m\\cdot s^{-1}}$ ; frottements négligés};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_montagnes"] = montagnes()
EM4 = 0.5 * 500 * 2.0 ** 2 + 500 * G * 30
FIGURES["ex4_cor"] = groupes("wagon", [(f"en ${n}$", (EM4 - 500 * G * z) / 1000, 500 * G * z / 1000) for n, _, z in PTS4], "kJ", 0.016, 0)


# ====================================================================== exercice 6 : saut à la perche
def perche(cor=False):
    """Dessin à l'échelle verticale : 0,5 cm pour 1 m (G à 1,0 m, barre à 5,9 m, G au sommet à 5,6 m)."""
    k = 0.5
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.9,0) -- (7.0,0);\n"
    # perchiste de 1,85 m environ (silhouette), centre de gravité à 1,0 m
    s += f"\\fill[otInk!70] (0.5,{1.75 * k:.3f}) circle (0.08);\n"
    s += (f"\\draw[otInk!70,line width=1.8pt,line cap=round] (0.5,{1.62 * k:.3f}) -- (0.48,{0.95 * k:.3f}) -- (0.3,0.0) "
          f"(0.48,{0.95 * k:.3f}) -- (0.68,0.02) (0.5,{1.45 * k:.3f}) -- (0.78,{1.2 * k:.3f});\n")
    s += f"\\draw[otOrange!85!black,line width=1.2pt] (0.78,{1.2 * k:.3f}) -- (3.0,{2.0 * k:.3f});\n"
    s += f"\\fill[otInk] (0.48,{1.0 * k:.3f}) circle (0.04);\n\\node[leg,anchor=south east] at (0.42,{1.0 * k + 0.02:.3f}) {{$G$}};\n"
    s += f"\\draw[vec,otInk!80] (0.3,{2.4 * k:.3f}) -- (1.5,{2.4 * k:.3f});\n\\node[leg,anchor=south] at (0.9,{2.4 * k + 0.05:.3f}) {{$v = 9{{,}}5\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += f"\\draw[otInk!60,line width=1.0pt] (5.6,0) -- (5.6,{6.2 * k:.3f}) (6.6,0) -- (6.6,{6.2 * k:.3f});\n\\draw[red!60,line width=1.4pt] (5.5,{5.9 * k:.3f}) -- (6.7,{5.9 * k:.3f});\n"
    s += f"\\node[legG,anchor=south] at (6.1,{6.2 * k + 0.02:.3f}) {{barre}};\n"
    s += f"\\draw[cote] (-0.5,0) -- (-0.5,{1.0 * k:.3f});\n\\draw[pointille] (-0.5,{1.0 * k:.3f}) -- (0.4,{1.0 * k:.3f});\n\\node[leg,anchor=east] at (-0.55,{0.5 * k:.3f}) {{$1{{,}}0$ m}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.9,-0.1) {perchiste : $m = 70$ kg ; $G$ : centre de gravité ;\\\\échelle verticale : $1$ cm pour $2$ m};\n"
    if cor:
        zt = (1.0 + 9.5 ** 2 / (2 * G)) * k
        s += f"\\fill[otInk] (4.3,{zt:.3f}) circle (0.05);\n\\node[leg,anchor=south east] at (4.35,{zt + 0.05:.3f}) {{$G$ au sommet : $5{{,}}6$ m}};\n"
        s += f"\\draw[cote,otNavy] (3.6,{1.0 * k:.3f}) -- (3.6,{zt:.3f});\n\\draw[pointille] (0.55,{1.0 * k:.3f}) -- (3.7,{1.0 * k:.3f}) (3.5,{zt:.3f}) -- (4.2,{zt:.3f});\n"
        s += f"\\node[legN,anchor=west] at (3.65,{(1.0 * k + zt) / 2:.3f}) {{$\\Delta z = 4{{,}}6$ m}};\n"
        s += f"\\node[legN,anchor=north east,align=right] at (3.5,{zt - 0.25:.3f}) {{$E_c$ de la course\\\\$\\to E_{{pp}}$ au sommet}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_perche"] = perche()
FIGURES["ex6_cor"] = perche(cor=True)


# ====================================================================== exercice 7 : rebonds
H7 = [1.00 * 0.64 ** n for n in range(5)]


def rebonds(cor=False):
    k, kx = 2.6, 0.7
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.5,0) -- (7.4,0);\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.3,-0.1) -- (-0.3,3.0);\n\\node[leg,anchor=south] at (-0.3,3.0) {$z$ (m)};\n"
    x = 0.0
    pts = []
    # descente initiale (demi-parabole), puis rebonds (paraboles complètes), durées ∝ racine de la hauteur
    def arc(x0, h, montee, descente):
        w = sqrt(h)
        seg = []
        n = 24
        for i in range(n + 1):
            u = -1 + 2 * i / n if montee and descente else (i / n if not montee else -1 + i / n)
            seg.append((x0 + (u + (1 if montee else 0)) * w * kx * 1.4, h * (1 - u * u) * k))
        return seg
    seg = arc(x, H7[0], False, True)
    pts += seg
    x = seg[-1][0]
    sommets = [(0.0, H7[0])]
    for h in H7[1:]:
        seg = arc(x, h, True, True)
        pts += seg[1:]
        sommets.append(((seg[0][0] + seg[-1][0]) / 2, h))
        x = seg[-1][0]
    s += "\\draw[otNavy!70,line width=1.0pt] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + ";\n"
    s += f"\\shade[ball color=otOrange!70] (0,{H7[0] * k:.3f}) circle (0.1);\n"
    for i, (sx, h) in enumerate(sommets[:4]):
        s += f"\\draw[pointille] (-0.3,{h * k:.3f}) -- ({(5.9 if cor else sx):.3f},{h * k:.3f});\n"
        if not cor:
            s += f"\\node[leg,anchor=south] at ({sx + (0.35 if i == 0 else 0):.3f},{h * k + 0.05:.3f}) {{${fl(h, 2)}$ m}};\n"
    if cor:
        # hauteur et énergie mécanique de chaque sommet, en colonne à droite de la trajectoire
        for i, (sx, h) in enumerate(sommets[:4]):
            s += f"\\node[legV,anchor=west] at (5.95,{h * k:.3f}) {{${fl(h, 2)}$ m : $E_m = {fl(0.050 * G * h, 2)}$ J}};\n"
    s += "\\node[legG,anchor=north west] at (-0.5,-0.1) {balle : $m = 50$ g ; hauteurs des sommets successifs};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_rebonds"] = rebonds()
FIGURES["ex7_cor"] = rebonds(cor=True)


# ====================================================================== exercice 8 : piste de ski
def piste():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!25] (0,2.5) .. controls (2.0,2.4) and (3.5,0.4) .. (6.0,0.2) -- (6.0,0) -- (0,0) -- cycle;\n"
    s += "\\draw[sol] (-0.4,2.5) -- (0,2.5) .. controls (2.0,2.4) and (3.5,0.4) .. (6.0,0.2) -- (7.0,0.2);\n\\draw[otInk!35] (-0.4,0) -- (7.0,0);\n"
    s += "\\fill[otInk] (0.2,2.5) circle (0.06) (6.0,0.2) circle (0.06);\n"
    s += "\\node[leg,anchor=south] at (0.2,2.56) {$A$};\n\\node[leg,anchor=south] at (6.0,0.26) {$B$};\n"
    s += "\\draw[cote] (6.7,0.2) -- (6.7,2.5);\n\\draw[pointille] (0.3,2.5) -- (6.8,2.5);\n\\node[leg,anchor=west] at (6.75,1.35) {$50$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.4,-0.1) {skieur : $m = 70$ kg, départ sans vitesse en $A$ ;\\\\$200$ m de piste ; $v_B = 25\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_piste"] = piste()
FIGURES["ex8_cor"] = cascade("du départ $A$ à l’arrivée $B$ (en kJ)",
                             [("$E_m(A)$", 34.3, "niv"), ("frottements", -12.4, "var"), ("$E_m(B)$", 21.9, "niv")], "kJ", 0.075, 1)


# ====================================================================== exercice 9 : barrage
def barrage():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!45] (-0.4,0.4) -- (-0.4,3.0) -- (1.2,3.0) -- (1.2,0.4) -- cycle;\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (1.2,0) -- (1.2,3.3) -- (1.7,3.3) -- (2.4,0) -- cycle;\n"
    s += "\\draw[otInk!70,line width=1.4pt] (1.0,0.8) -- (1.4,0.8) .. controls (2.6,0.8) and (3.0,0.35) .. (4.0,0.35);\n"
    s += "\\filldraw[fill=otOrange!40,draw=otInk!70] (4.0,0.1) rectangle (4.8,0.65);\n\\node[leg] at (4.4,0.38) {T};\n"
    s += "\\draw[otInk!60,line width=0.8pt] (4.8,0.38) -- (5.3,0.38);\n\\filldraw[fill=otGreenDark!35,draw=otInk!70] (5.3,0.1) rectangle (6.1,0.65);\n\\node[leg] at (5.7,0.38) {A};\n"
    s += "\\draw[sol] (-0.6,0) -- (7.0,0);\n"
    s += "\\draw[cote] (6.6,0.35) -- (6.6,3.0);\n\\draw[pointille] (-0.4,3.0) -- (6.7,3.0) (6.15,0.35) -- (6.7,0.35);\n\\node[leg,anchor=west] at (6.65,1.67) {$100$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.6,-0.1) {T : turbine ; A : alternateur ; débit $50\\ \\mathrm{m^3 \\cdot s^{-1}}$ ;\\\\hauteur de chute $100$ m ; rendement de la conversion $85\\ \\%$};\n"
    s += "\\node[legN] at (0.4,2.2) {lac};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_barrage"] = barrage()


def chaine_barrage():
    s = "\\begin{tikzpicture}\n"
    s += "\\node[boite,text width=2.3cm] (a) at (0,0) {énergie potentielle\\\\de l’eau\\\\$49$ MW};\n"
    s += "\\node[boite,text width=2.2cm] (b) at (3.6,0) {turbine et\\\\alternateur};\n"
    s += "\\node[boite,text width=2.2cm,draw=otGreenDark,fill=otGreenDark!8] (c) at (7.0,0) {électrique\\\\$41{,}65$ MW};\n"
    s += "\\draw[vec,otNavy] (a) -- (b);\n\\draw[vec,otGreenDark] (b) -- (c);\n"
    s += "\\draw[vec,red!65] (b.south) -- ++(0,-0.9) node[legR,anchor=north] {pertes thermiques : $7{,}35$ MW};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = chaine_barrage()


# ====================================================================== exercice 10 : mesures et programme
Z10 = [2.00, 1.80, 1.23, 0.31]
V10 = [0.00, 1.94, 3.76, 5.38]
T10 = [0.0, 0.2, 0.4, 0.6]


def mesures10():
    k = 1.5
    s = "\\begin{tikzpicture}\n\\draw[sol] (-1.2,0) -- (5.6,0);\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.6,-0.1) -- (-0.6,3.4);\n\\node[leg,anchor=south] at (-0.6,3.4) {$z$};\n"
    y_txt = [3.25, 2.45, 1.65, 0.6]           # étiquettes régulièrement espacées, reliées à chaque position
    for i, (t, z, v) in enumerate(zip(T10, Z10, V10)):
        y = z * k
        s += f"\\shade[ball color=otOrange!70] (0,{y:.3f}) circle (0.09);\n"
        s += f"\\draw[pointille] (-0.6,{y:.3f}) -- (-0.1,{y:.3f});\n"
        s += f"\\draw[otMuted,line width=0.4pt] (0.12,{y:.3f}) -- (0.75,{y_txt[i]:.3f});\n"
        s += f"\\node[leg,anchor=west] at (0.8,{y_txt[i]:.3f}) {{$t = {fl(t)}$ s : $z = {fl(z, 2)}$ m, $v = {fl(v, 2)}\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += "\\node[legG,anchor=north west] at (-1.2,-0.1) {balle de $50$ g lâchée ; mesures obtenues par pointage vidéo};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_mesures"] = mesures10()


def courbes10():
    m = 0.050
    ec = [0.5 * m * v * v for v in V10]
    ep = [m * G * z for z in Z10]
    em = [a + b for a, b in zip(ec, ep)]
    corps = ""
    for vals, c, nom in ((ec, "otOrange", "$E_c$"), (ep, "otNavy", "$E_{pp}$"), (em, "otGreenDark", "$E_m$")):
        corps += f"\\addplot[{c},line width=1.1pt,mark=*,mark size=1.8pt] coordinates {{" + " ".join(f"({t},{v:.4f})" for t, v in zip(T10, vals)) + "};\n"
        corps += f"\\node[leg,text={c},anchor=west,inner sep=1pt] at (axis cs:0.615,{vals[-1]:.4f}) {{{nom}}};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=0.7, ymin=0, ymax=1.1, xtick={0,0.2,0.4,0.6}, ytick={0,0.2,...,1.0}, "
        "xticklabels={$0$,$0{,}2$,$0{,}4$,$0{,}6$}, yticklabels={$0$,$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$,$1{,}0$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$t$ (s)}, ylabel={énergie (J)}]\n" + corps + "\\end{axis}\n")


FIGURES["ex10_cor"] = courbes10()


# ====================================================================== exercice 11 : half-pipe
def halfpipe(cor=False):
    R = 1.8
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otInk!12] (0,{R}) arc[start angle=180,end angle=270,radius={R}] -- (4.0,0) arc[start angle=270,end angle=360,radius={R}] -- (5.8,-0.4) -- (0,-0.4) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=1.2pt] (-0.5,{R}) -- (0,{R}) arc[start angle=180,end angle=270,radius={R}] -- (4.0,0) arc[start angle=270,end angle=360,radius={R}] -- (6.3,{R});\n"
    k = R / 3.0
    import math
    zc = 2.0
    ang = math.degrees(math.acos((R - zc * k) / R))
    cx, cy = 4.0 + R * sin(radians(ang)), R - R * cos(radians(ang))
    s += f"\\fill[otInk] (0,{R}) circle (0.06) (2.9,0) circle (0.06) ({cx:.3f},{cy:.3f}) circle (0.06);\n"
    s += f"\\node[leg,anchor=south] at (0,{R + 0.06}) {{$A$}};\n\\node[leg,anchor=south] at (2.9,0.06) {{$B$}};\n"
    s += f"\\node[leg,anchor=east] at ({cx - 0.1:.3f},{cy + 0.05:.3f}) {{$C$}};\n"
    s += f"\\draw[cote] (-0.4,0) -- (-0.4,{R});\n\\node[leg,anchor=east] at (-0.45,{R / 2}) {{$3{{,}}0$ m}};\n\\draw[pointille] (-0.5,0) -- (1.8,0);\n"
    s += f"\\draw[cote] (6.6,0) -- (6.6,{cy:.3f});\n\\draw[pointille] ({cx + 0.1:.3f},{cy:.3f}) -- (6.7,{cy:.3f}) (5.6,0) -- (6.7,0);\n\\node[leg,anchor=west] at (6.65,{cy / 2:.3f}) {{$2{{,}}0$ m}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.5,-0.5) {skateur : $m = 50$ kg ; départ sans vitesse en $A$ ;\\\\passage en $B$ à $7{,}0\\ \\mathrm{m\\cdot s^{-1}}$ ; arrêt en $C$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_halfpipe"] = halfpipe()
FIGURES["ex11_cor"] = cascade("énergie mécanique du skateur (en J)",
                              [("$E_m(A)$", 1470, "niv"), ("pertes\\\\$A \\to B$", -245, "var"), ("$E_m(B)$", 1225, "niv"),
                               ("pertes\\\\$B \\to C$", -245, "var"), ("$E_m(C)$", 980, "niv")], "J", 0.0019)


# ====================================================================== exercice 12 : tremplin de saut à ski
def tremplin():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=1.2pt] (0,4.0) .. controls (1.2,3.6) and (2.0,1.9) .. (2.6,1.7) -- (2.9,1.72);\n"
    s += "\\draw[otInk!50,line width=0.8pt] (2.9,1.72) -- (2.9,1.2) .. controls (3.8,1.1) and (5.2,0.2) .. (6.6,0.1) -- (7.4,0.1);\n"
    s += "\\draw[otNavy!60,line width=0.9pt,dash pattern=on 3pt off 2pt] (2.9,1.72) .. controls (3.8,1.7) and (4.8,1.0) .. (5.4,0.32);\n"
    s += "\\fill[otInk] (0,4.0) circle (0.06) (2.9,1.72) circle (0.06) (5.4,0.32) circle (0.06);\n"
    s += "\\node[leg,anchor=south west] at (0.05,4.02) {$A$};\n\\node[leg,anchor=south] at (2.9,1.8) {$B$};\n\\node[leg,anchor=north east] at (5.35,0.27) {$C$};\n"
    s += "\\draw[cote] (7.6,1.72) -- (7.6,4.0);\n\\draw[pointille] (0.1,4.0) -- (7.7,4.0) (3.0,1.72) -- (7.7,1.72) (5.5,0.32) -- (7.7,0.32);\n"
    s += "\\draw[cote] (7.6,0.32) -- (7.6,1.72);\n\\node[leg,anchor=west] at (7.65,2.86) {$45$ m};\n\\node[leg,anchor=west] at (7.65,1.02) {$35$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (3.3,3.75) {sauteur : $m = 65$ kg\\\\élan de $100$ m de $A$ à $B$\\\\décollage en $B$ à $26\\ \\mathrm{m\\cdot s^{-1}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_tremplin"] = tremplin()
FIGURES["ex12_cor"] = cascade("énergie mécanique du sauteur (en kJ)",
                              [("$E_m(A)$", 51.0, "niv"), ("frottements\\\\sur l’élan", -6.7, "var"), ("$E_m(B)$", 44.3, "niv"),
                               ("$E_m(C)$", 44.3, "niv")], "kJ", 0.06, 1)
