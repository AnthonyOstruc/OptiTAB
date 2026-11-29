# -*- coding: utf-8 -*-
"""Figures de la notion « Gravitation et poids » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : le poids part de G et pointe vers le centre de la Terre (verticale du lieu) ; les forces d'interaction
gravitationnelle sont opposées et de même longueur ; longueurs = valeur / échelle (constantes ECH_*) ; intensités de
pesanteur (G_ASTRES) et mesures (MESURES_*) relues par verif_525.py.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  fR/.style={red!70!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fV/.style={green!45!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fO/.style={otOrange,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fB/.style={blue!65!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}
COUL = {"fR": "red!70!black", "fV": "green!45!black", "fO": "otOrange", "fB": "blue!65!black"}
LEGC = {"fR": "legR", "fV": "legV", "fO": "legO", "fB": "legB"}
G_TERRE = 9.8


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"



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


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def force(x, y, longueur, angle, style, nom, anc="west", dx=0.1, dy=0.0, texte=None):
    a = math.radians(angle)
    x2, y2 = x + longueur * math.cos(a), y + longueur * math.sin(a)
    if anc in ("west", "east") and abs(math.cos(a)) < 0.3:
        dx += 0.1 if anc == "west" else -0.1
    s = f"\\fill[{COUL[style]}] ({x:.3f},{y:.3f}) circle (0.06);\n\\draw[{style}] ({x:.3f},{y:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    lab = texte if texte is not None else f"$\\vec{{{nom}}}$"
    if lab:
        s += f"\\node[{LEGC[style]},anchor={anc}] at ({x2 + dx:.3f},{y2 + dy:.3f}) {{{lab}}};\n"
    return s


def echelle(x, y, cm, texte):
    s = f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x + cm:.2f},{y:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({x:.2f},{y - 0.08:.2f}) -- ({x:.2f},{y + 0.08:.2f});\n\\draw[otInk!70,line width=0.6pt] ({x + cm:.2f},{y - 0.08:.2f}) -- ({x + cm:.2f},{y + 0.08:.2f});\n"
    s += f"\\node[leg,anchor=west] at ({x + cm + 0.1:.2f},{y:.2f}) {{{texte}}};\n"
    return s


def bonhomme(x, y, h=1.2, casque=False):
    r = 0.12 * h
    s = f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - r:.2f}) circle ({r:.3f});\n"
    if casque:
        s += f"\\draw[otInk!60,line width=0.6pt] ({x:.2f},{y + h - r:.2f}) circle ({1.6 * r:.3f});\n"
        s += f"\\fill[otInk!25] ({x - 0.17 * h:.2f},{y + 0.42 * h:.2f}) rectangle ({x + 0.17 * h:.2f},{y + h - 2.6 * r:.2f});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - 2 * r:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.15 * h:.2f},{y:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f}) -- ({x + 0.15 * h:.2f},{y:.2f});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.22 * h:.2f},{y + 0.5 * h:.2f}) -- ({x:.2f},{y + 0.66 * h:.2f}) -- ({x + 0.22 * h:.2f},{y + 0.5 * h:.2f});\n"
    return s


def graphe(xmax, ymax, kx, ky, xpas, ypas, xlab, ylab, fmtx=None, fmty=None):
    L, H = xmax * kx, ymax * ky
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,0) -- (0,{H + 0.35:.2f});\n"
    n = 0
    while n * xpas <= xmax + 1e-9:
        v = n * xpas
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * kx:.3f},0.06) -- ({v * kx:.3f},-0.06);\n\\node[leg,anchor=north] at ({v * kx:.3f},-0.08) {{${(fmtx or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    n = 1
    while n * ypas <= ymax + 1e-9:
        v = n * ypas
        s += f"\\draw[otInk!70,line width=0.5pt] (0.06,{v * ky:.3f}) -- (-0.06,{v * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{v * ky:.3f}) {{${(fmty or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south] at (0,{H + 0.4:.2f}) {{{ylab}}};\n"
    return s


def virg(z, nd=1):
    return f"{z:.{nd}f}".replace(".", "{,}")


# ====================================================================== cours 1 : interaction gravitationnelle
def gravitation():
    s = "\\fill[otNavy!35] (0,0) circle (0.5);\n\\fill[otOrange!45] (4.6,0) circle (0.3);\n"
    s += "\\node[legN,anchor=north] at (0,-0.55) {objet A ($m_A$)};\n\\node[legO,anchor=north] at (4.6,-0.55) {objet B ($m_B$)};\n"
    s += force(0, 0, 1.3, 0, "fB", "", anc="south", dx=-0.55, dy=0.12, texte="$\\vec{F}_{B/A}$")
    s += force(4.6, 0, 1.3, 180, "fO", "", anc="south", dx=0.55, dy=0.12, texte="$\\vec{F}_{A/B}$")
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,-1.25) -- (4.6,-1.25);\n\\node[leg,anchor=north] at (2.3,-1.3) {distance $d$ entre les centres};\n"
    return tikz(s)


FIGURES["c_gravitation"] = gravitation()


# ====================================================================== cours 2 et exercice 3 : le poids pointe vers le centre de la Terre
R_GLOBE = 1.3
LIEUX3 = [("France", 60), ("Équateur", 0), ("Australie", 235), ("Argentine", 210)]


def globe(mode="cours"):
    """Balles posées au sol en différents lieux : le poids de chacune part de son centre et vise le centre de la Terre."""
    s = f"\\fill[blue!12] (0,0) circle ({R_GLOBE});\n\\fill[otInk!80] (0,0) circle (0.04);\n\\node[leg,anchor=north] at (0,-0.08) {{centre}};\n"
    for nom, a in LIEUX3:
        c, si = math.cos(math.radians(a)), math.sin(math.radians(a))
        rb = 0.13
        gx, gy = (R_GLOBE + rb) * c, (R_GLOBE + rb) * si
        s += f"\\fill[otOrange!70] ({gx:.3f},{gy:.3f}) circle ({rb});\n"
        if mode in ("cours", "cor"):
            s += force(gx, gy, 0.6, a + 180, "fR", "P", texte="")
        lx, ly = (R_GLOBE + 0.45) * c, (R_GLOBE + 0.45) * si
        anc = "west" if c > 0.3 else ("east" if c < -0.3 else ("south" if si > 0 else "north"))
        s += f"\\node[leg,anchor={anc}] at ({lx:.3f},{ly:.3f}) {{{nom}}};\n"
    if mode in ("cours", "cor"):
        s += "\\node[legR,anchor=north] at (0,-2.0) {$\\vec{P}$ : vers le centre de la Terre};\n"
    s += f"\\node[legG,anchor=north] at (0,{-2.45 if mode != 'en' else -2.0}) {{tailles non respectées}};\n"
    return tikz(s)


FIGURES["c_globe"] = globe("cours")
FIGURES["en3_globe"] = globe("en")
FIGURES["ex3_cor"] = globe("cor")


# ====================================================================== cours 3 : le poids est proportionnel à la masse
MESURES_C = [(0.1, 1.0), (0.2, 2.0), (0.3, 2.9), (0.4, 3.9), (0.5, 4.9)]    # kg, N


def droite_cours():
    kx, ky = 11.0, 0.55
    s = graphe(0.6, 6, kx, ky, 0.1, 1, "$m$ (kg)", "$P$ (N)", fmtx=lambda z: virg(z))
    s += f"\\draw[otNavy,line width=1.0pt] (0,0) -- ({0.6 * kx:.3f},{0.6 * G_TERRE * ky:.3f});\n"
    for m, p in MESURES_C:
        s += f"\\draw[red!70!black,line width=1.0pt] ({m * kx - 0.08:.3f},{p * ky - 0.08:.3f}) -- ({m * kx + 0.08:.3f},{p * ky + 0.08:.3f}) ({m * kx - 0.08:.3f},{p * ky + 0.08:.3f}) -- ({m * kx + 0.08:.3f},{p * ky - 0.08:.3f});\n"
    s += f"\\node[legN,anchor=north west] at ({0.33 * kx:.2f},{2.4 * ky:.2f}) {{droite passant par l’origine :\\\\$P = m \\times g$ avec $g \\approx 9{{,}}8$ N/kg}};\n"
    return tikz(s)


FIGURES["c_droite"] = droite_cours()


# ====================================================================== cours 4 et exercice 6 : intensité de la pesanteur sur différents astres
G_ASTRES = [("Lune", 1.6), ("Mars", 3.7), ("Vénus", 8.9), ("Terre", 9.8), ("Jupiter", 24.8)]


def astres(mode="cours"):
    k = 0.28
    s = ""
    n = len(G_ASTRES)
    for i, (nom, g) in enumerate(G_ASTRES):
        y = 0.45 * (n - 1 - i)
        col = "otNavy!40"
        if mode == "cor" and nom == "Mars":
            col = "red!60"
        s += f"\\fill[{col}] (0,{y - 0.14:.2f}) rectangle ({g * k:.3f},{y + 0.14:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[leg,anchor=west] at ({g * k + 0.08:.3f},{y:.2f}) {{${virg(g)}$}};\n"
    s += "\\draw[otInk!70,line width=0.6pt] (0,-0.3) -- (0,2.1);\n"
    s += "\\node[legG,anchor=north] at (3.4,-0.35) {intensité de la pesanteur $g$ (N/kg) à la surface};\n"
    if mode == "cor":
        s += "\\node[legV,anchor=west] at (2.2,1.25) {rover sur Mars : $P = 1\\,025 \\times 3{,}7 \\approx 3\\,800$ N};\n"
    return tikz(s)


FIGURES["c_astres"] = astres("cours")
FIGURES["en6_astres"] = astres("en")
FIGURES["ex6_cor"] = astres("cor")


# ====================================================================== cours 5 : la Lune retenue par la Terre
def orbite():
    s = "\\fill[blue!35] (0,0) circle (0.55);\n\\node[legB,anchor=north] at (0,-0.6) {Terre};\n\\draw[otInk!45,line width=0.6pt,dashed] (0,0) circle (2.6);\n"
    a = math.radians(35)
    x, y = 2.6 * math.cos(a), 2.6 * math.sin(a)
    s += f"\\fill[otInk!45] ({x:.3f},{y:.3f}) circle (0.16);\n"
    s += force(x, y, 0.95, 35 + 180, "fR", "", texte="")
    s += "\\node[legR,anchor=north west,align=left] at (0.65,0.75) {attraction\\\\de la Terre};\n"
    vx, vy = -math.sin(a), math.cos(a)
    s += f"\\draw[otInk!50,line width=0.6pt,dotted] ({x:.3f},{y:.3f}) -- ({x + 2.4 * vx:.3f},{y + 2.4 * vy:.3f});\n"
    s += force(x, y, 1.1, 125, "fB", "", texte="")
    s += f"\\node[legB,anchor=south west] at ({x + 0.15:.3f},{y + 0.25:.3f}) {{vitesse de la Lune}};\n"
    s += f"\\node[legG,anchor=east] at ({x + 2.4 * vx - 0.05:.3f},{y + 2.4 * vy:.3f}) {{sans attraction :\\\\tout droit}};\n"
    s += "\\node[legG,anchor=north] at (0,-2.75) {distances et tailles non respectées};\n"
    return tikz(s)


FIGURES["c_orbite"] = orbite()


# ====================================================================== exercice 1 : balance et dynamomètre
M_1 = 2.0


def instruments(cor=False):
    s = "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (0,0) rectangle (2.4,0.7);\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (0.55,0.15) rectangle (1.85,0.55);\n\\node[leg] at (1.2,0.35) {$2{,}000$ kg};\n"
    s += "\\fill[otInk!40] (0.7,0.7) rectangle (1.7,1.25);\n\\node[leg,anchor=north] at (1.2,-0.1) {balance};\n"
    x = 5.0
    s += f"\\fill[otInk!15] ({x - 0.5},2.6) rectangle ({x + 0.5},2.75);\n\\draw[otInk!70,line width=0.8pt] ({x},2.6) -- ({x},2.4);\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,rounded corners=2pt] ({x - 0.2},0.9) rectangle ({x + 0.2},2.4);\n"
    for k in range(6):
        y = 2.25 - 0.26 * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({x - 0.2},{y:.2f}) -- ({x - 0.05},{y:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x},0.9) -- ({x},0.6);\n\\fill[otInk!40] ({x - 0.3},0.0) rectangle ({x + 0.3},0.55);\n"
    s += f"\\node[leg,anchor=north] at ({x},-0.1) {{dynamomètre}};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (1.2,-0.55) {mesure la masse (kg)};\n"
        s += f"\\node[legV,anchor=north] at ({x},-0.55) {{mesure le poids (N)}};\n"
    return tikz(s)


FIGURES["en1_instruments"] = instruments()
FIGURES["ex1_cor"] = instruments(cor=True)


# ====================================================================== exercice 2 : le poids d'un cartable
M_2, ECH_2 = 6.5, 20         # kg, N par cm


def cartable(cor=False):
    s = "\\filldraw[fill=otOrange!35,draw=otOrange!80!black,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (1.6,2.0);\n"
    s += "\\draw[otOrange!80!black,line width=1.2pt] (0.4,2.0) .. controls (0.4,2.45) and (1.2,2.45) .. (1.2,2.0);\n"
    s += "\\filldraw[fill=otOrange!20,draw=otOrange!80!black,line width=0.6pt,rounded corners=3pt] (0.25,0.2) rectangle (1.35,0.9);\n"
    s += "\\fill[otInk!80] (0.8,1.2) circle (0.05);\n\\draw[rappel] (0.85,1.25) -- (2.1,1.7);\n\\node[leg,anchor=west] at (2.12,1.7) {G};\n"
    s += echelle(2.2, 0.4, 1, "$1$ cm $\\leftrightarrow 20$ N")
    if cor:
        p = M_2 * G_TERRE
        s += force(0.8, 1.2, p / ECH_2, -90, "fR", "P", anc="west", dx=0.15, dy=0.2)
        s += "\\node[legV,anchor=west] at (2.2,-0.6) {$P = 6{,}5 \\times 9{,}8 \\approx 64$ N : $3{,}2$ cm};\n"
    return tikz(s)


FIGURES["en2_cartable"] = cartable()
FIGURES["ex2_cor"] = cartable(cor=True)


# ====================================================================== exercice 4 : mesurer le poids de masses marquées
MESURES_4 = [(50, 0.50), (100, 1.00), (150, 1.45), (200, 1.95), (250, 2.45)]     # g, N


def graphe4(cor=False):
    kx, ky = 0.024, 1.15
    s = graphe(300, 3, kx, ky, 50, 0.5, "$m$ (g)", "$P$ (N)", fmty=lambda z: virg(z))
    for m, p in MESURES_4:
        s += f"\\draw[red!70!black,line width=1.0pt] ({m * kx - 0.08:.3f},{p * ky - 0.08:.3f}) -- ({m * kx + 0.08:.3f},{p * ky + 0.08:.3f}) ({m * kx - 0.08:.3f},{p * ky + 0.08:.3f}) -- ({m * kx + 0.08:.3f},{p * ky - 0.08:.3f});\n"
    if cor:
        s += f"\\draw[otNavy,line width=1.0pt] (0,0) -- ({300 * kx:.3f},{0.300 * G_TERRE * ky:.3f});\n"
        s += f"\\draw[rappel,dashed] ({0.75 / G_TERRE * 1000 * kx:.3f},0) -- ({0.75 / G_TERRE * 1000 * kx:.3f},{0.75 * ky:.3f});\n"
        s += f"\\node[legN,anchor=north west] at ({150 * kx:.2f},{0.95 * ky:.2f}) {{droite passant par l’origine :\\\\$P$ proportionnel à $m$ ; $g \\approx 9{{,}}8$ N/kg}};\n"
    return tikz(s)


FIGURES["en4_mesures"] = graphe4()
FIGURES["ex4_cor"] = graphe4(cor=True)


# ====================================================================== exercice 5 : l'astronaute sur la Terre et sur la Lune
M_5, G_LUNE, ECH_5 = 150, 1.6, 500      # kg (astronaute + combinaison), N/kg, N par cm


def astronaute(cor=False):
    s = ""
    for x, sol, nom, g in ((0, "green!35!brown!40", "sur la Terre", G_TERRE), (3.4, "otInk!20", "sur la Lune", G_LUNE)):
        s += f"\\fill[{sol}] ({x - 1.0},-0.2) rectangle ({x + 1.0},0);\n"
        s += f"\\fill[otInk!15] ({x - 0.18},0) rectangle ({x - 0.04},0.55);\n\\fill[otInk!15] ({x + 0.04},0) rectangle ({x + 0.18},0.55);\n"
        s += f"\\fill[otInk!15] ({x - 0.3},0.55) rectangle ({x + 0.3},1.35);\n\\fill[otInk!15] ({x},1.6) circle (0.25);\n\\fill[blue!25] ({x + 0.05},1.62) circle (0.14);\n"
        s += f"\\node[leg,anchor=south] at ({x},1.9) {{{nom}}};\n"
        if cor:
            s += force(x, 0.95, M_5 * g / ECH_5, -90, "fR", "", anc="west", dx=0.12, dy=0.15, texte=f"${fr(M_5 * g, 0)}$ N")
    s += echelle(5.0, 1.8, 1, "$1$ cm $\\leftrightarrow 500$ N")
    return tikz(s)


FIGURES["en5_astronaute"] = astronaute()
FIGURES["ex5_cor"] = astronaute(cor=True)


# ====================================================================== exercice 7 : l'interaction Terre-Lune
GRAV = 6.67e-11
M_TERRE, M_LUNE, D_TL = 5.97e24, 7.35e22, 3.84e8
F_TL = GRAV * M_TERRE * M_LUNE / D_TL ** 2


def terre_lune(cor=False):
    s = "\\fill[blue!35] (0,0) circle (0.7);\n\\fill[otInk!45] (5.4,0) circle (0.22);\n"
    s += "\\node[legB,anchor=north] at (0,-0.75) {Terre};\n\\node[leg,anchor=north] at (5.4,-0.3) {Lune};\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0,-1.35) -- (5.4,-1.35);\n\\node[leg,anchor=north] at (2.7,-1.4) {$d = 3{,}84 \\times 10^{8}$ m};\n"
    s += "\\node[legG,anchor=north] at (2.7,-1.9) {distances et tailles non respectées};\n"
    if cor:
        s += force(0, 0, 1.4, 0, "fB", "", anc="south", dx=-0.5, dy=0.12, texte="$\\vec{F}_{L/T}$")
        s += force(5.4, 0, 1.4, 180, "fO", "", anc="south", dx=0.5, dy=0.12, texte="$\\vec{F}_{T/L}$")
        s += "\\node[legV,anchor=south] at (2.7,0.75) {$F \\approx 2{,}0 \\times 10^{20}$ N pour chacune};\n"
    return tikz(s)


FIGURES["en7_terrelune"] = terre_lune()
FIGURES["ex7_cor"] = terre_lune(cor=True)


# ====================================================================== exercice 8 : la grue de chantier
CHARGE_MAX_8, M_PAL_8, ECH_8 = 12000, 450, 4000     # N, kg, N par cm


def grue(cor=False):
    s = "\\fill[otInk!20] (-1.0,-0.2) rectangle (6.4,0);\n"
    s += "\\draw[yellow!60!orange,line width=2.4pt] (0,0) -- (0,4.2);\n\\draw[yellow!60!orange,line width=2.0pt] (-0.9,4.2) -- (5.8,4.2);\n"
    s += "\\fill[otInk!60] (-0.95,3.85) rectangle (-0.45,4.15);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (5.0,4.2) -- (5.0,1.6);\n"
    s += "\\fill[brown!50] (4.4,1.0) rectangle (5.6,1.55);\n\\fill[brown!50] (4.4,0.35) rectangle (5.6,0.9);\n"
    s += "\\node[leg,anchor=west] at (0.15,3.6) {charge maximale : $12\\,000$ N};\n"
    s += "\\node[leg,anchor=east] at (4.3,1.25) {deux palettes};\n"
    if cor:
        p = 2 * M_PAL_8 * G_TERRE
        s += "\\fill[otInk!80] (5.0,0.95) circle (0.04);\n"
        s += force(5.0, 0.95, p / ECH_8, -90, "fR", "P", anc="west", dx=0.12, dy=0.25)
        s += "\\node[legV,anchor=west] at (0.2,-1.5) {$P = 8\\,820$ N $< 12\\,000$ N};\n"
        s += echelle(0.2, -0.9, 1, "$1$ cm $\\leftrightarrow 4\\,000$ N")
    return tikz(s)


FIGURES["en8_grue"] = grue()
FIGURES["ex8_cor"] = grue(cor=True)


# ====================================================================== exercice 9 : la neige sur le toit de l'abri
S_9, E_9, RHO_9, MAX_9, ECH_9 = 6.0, 0.30, 150, 2000, 1000     # m², m, kg/m³, N, N par cm


def abri(cor=False):
    s = "\\fill[green!35!brown!40] (-0.6,-0.25) rectangle (4.6,0);\n"
    s += "\\filldraw[fill=brown!25,draw=brown!60!black,line width=0.8pt] (0.2,0) rectangle (3.8,1.6);\n"
    s += "\\filldraw[fill=brown!50,draw=brown!60!black,line width=0.8pt] (0,1.6) rectangle (4.0,1.8);\n"
    s += "\\filldraw[fill=white,draw=otInk!50,line width=0.7pt,rounded corners=3pt] (0,1.8) rectangle (4.0,2.4);\n"
    s += "\\filldraw[fill=white,draw=brown!60!black,line width=0.6pt] (1.6,0) rectangle (2.4,1.1);\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (4.25,1.8) -- (4.25,2.4);\n\\node[leg,anchor=west] at (4.3,2.1) {$30$ cm de neige};\n"
    s += "\\node[leg,anchor=west] at (4.3,1.55) {toit : $6{,}0$ m$^2$};\n"
    if cor:
        p = S_9 * E_9 * RHO_9 * G_TERRE
        s += "\\fill[otInk!80] (2.0,2.1) circle (0.04);\n"
        s += force(2.0, 2.1, p / ECH_9, -90, "fR", "P", anc="east", dx=-0.15, dy=0.25)
        s += "\\node[legV,anchor=west] at (4.3,0.5) {$P \\approx 2\\,650$ N $> 2\\,000$ N};\n"
        s += echelle(4.3, -0.6, 1, "$1$ cm $\\leftrightarrow 1\\,000$ N")
    return tikz(s)


FIGURES["en9_abri"] = abri()
FIGURES["ex9_cor"] = abri(cor=True)


# ====================================================================== exercice 10 : peser sur une planète inconnue
M_10, LECT_10 = 5.0, 18.5
K10 = 0.15


def dyna10(cor=False):
    s = "\\fill[otInk!15] (-0.6,3.65) rectangle (0.6,3.8);\n\\draw[otInk!70,line width=0.8pt] (0,3.65) -- (0,3.45);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,rounded corners=2pt] (-0.25,0.2) rectangle (0.25,3.45);\n"
    for n in range(0, 21):
        y = 3.25 - n * K10
        L = 0.18 if n % 5 == 0 else 0.09
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.25,{y:.3f}) -- ({-0.25 + L:.3f},{y:.3f});\n"
        if n % 5 == 0:
            s += f"\\node[leg,anchor=east] at (-0.3,{y:.3f}) {{${n}$}};\n"
    yp = 3.25 - LECT_10 * K10
    s += f"\\fill[red!70!black] (0.02,{yp - 0.03:.3f}) rectangle (0.24,{yp + 0.03:.3f});\n\\draw[otInk!70,line width=0.8pt] (0,{yp:.3f}) -- (0,0.2);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.2) -- (0,-0.05);\n\\filldraw[fill=otInk!40,draw=otInk!70] (-0.3,-0.05) rectangle (0.3,-0.65);\n"
    s += "\\node[leg,anchor=west] at (0.4,-0.35) {masse : $5{,}0$ kg};\n\\node[leg,anchor=west] at (0.4,3.0) {graduations en N};\n"
    if cor:
        s += f"\\draw[rappel] (0.26,{yp:.3f}) -- (1.2,{yp:.3f});\n\\node[legV,anchor=west] at (1.25,{yp:.3f}) {{$18{{,}}5$ N ; $g = 18{{,}}5 \\div 5{{,}}0 = 3{{,}}7$ N/kg}};\n"
    return tikz(s)


FIGURES["en10_dynamometre"] = dyna10()
FIGURES["ex10_cor"] = dyna10(cor=True)


# ====================================================================== exercice 11 : le bombardier d'eau
M_VIDE_11, V_EAU_11, ECH_11 = 12500, 6000, 100000     # kg, L, N par cm


def avion(cor=False):
    s = "\\fill[blue!12] (-0.8,-1.9) rectangle (6.6,-1.3);\n\\node[legB,anchor=north east] at (6.55,-1.35) {lac};\n"
    s += "\\fill[red!60] (0.6,0.1) .. controls (1.0,0.55) and (4.4,0.55) .. (5.2,0.25) -- (5.2,0.0) .. controls (4.2,-0.35) and (1.2,-0.35) .. (0.6,0.1);\n"
    s += "\\fill[red!75!black] (1.9,0.05) -- (3.7,0.05) -- (3.3,-0.55) -- (2.4,-0.55) -- cycle;\n"
    s += "\\fill[red!75!black] (0.65,0.15) -- (0.25,0.85) -- (0.55,0.85) -- (1.1,0.3) -- cycle;\n"
    s += "\\fill[yellow!70] (3.9,-0.15) rectangle (4.6,0.05);\n"
    s += "\\node[leg,anchor=north] at (2.9,-2.0) {masse à vide : $12\\,500$ kg ; eau embarquée : $6\\,000$ L};\n"
    if cor:
        p = (M_VIDE_11 + V_EAU_11) * G_TERRE
        s += "\\fill[otInk!80] (2.8,0.05) circle (0.04);\n"
        s += force(2.8, 0.05, p / ECH_11, -90, "fR", "P", anc="west", dx=0.15, dy=0.25)
        s += force(2.8, 0.05, p / ECH_11, 90, "fV", "", anc="west", dx=0.15, dy=-0.2, texte="portance")
        s += echelle(4.0, -0.9, 1, "$1$ cm $\\leftrightarrow 10^{5}$ N")
    return tikz(s)


FIGURES["en11_avion"] = avion()
FIGURES["ex11_cor"] = avion(cor=True)


# ====================================================================== exercice 12 : le saut à l'élastique
M_12, R_TERRE, ECH_12 = 75, 6.37e6, 250      # kg, m, N par cm
F_12 = GRAV * M_TERRE * M_12 / R_TERRE ** 2


def elastique(cor=False):
    s = "\\fill[otInk!35] (-1.2,3.6) rectangle (2.4,3.9);\n\\draw[otInk!60,line width=0.8pt] (-1.2,3.9) -- (-1.2,4.4) (2.4,3.9) -- (2.4,4.4) (-1.2,4.4) -- (2.4,4.4);\n"
    zig = " -- ".join(f"({0.6 + (0.07 if k % 2 else -0.07) * (0 < k < 18):.2f},{3.6 - 0.105 * k:.3f})" for k in range(19))
    s += f"\\draw[orange!80!black,line width=1.0pt] {zig};\n"
    s += "\\begin{scope}[shift={(0.6,1.7)},rotate=180]\n" + personnage(0, 0, 1.45, haut="teal!65", bras=[(-0.25, 1.55), (0.25, 1.55)]) + "\\end{scope}\n"
    s += "\\node[leg,anchor=west] at (0.75,2.7) {élastique};\n\\node[leg,anchor=west] at (2.5,3.75) {pont};\n"
    if cor:
        s += "\\fill[otInk!80] (0.6,0.98) circle (0.04);\n"
        s += force(0.6, 0.98, M_12 * G_TERRE / ECH_12, -90, "fR", "P", anc="west", dx=0.15, dy=0.25)
        s += "\\node[legV,anchor=west] at (1.2,0.2) {$P = 75 \\times 9{,}8 \\approx 735$ N : $2{,}9$ cm};\n"
        s += echelle(1.2, -0.5, 1, "$1$ cm $\\leftrightarrow 250$ N")
    return tikz(s)


FIGURES["en12_elastique"] = elastique()
FIGURES["ex12_cor"] = elastique(cor=True)
