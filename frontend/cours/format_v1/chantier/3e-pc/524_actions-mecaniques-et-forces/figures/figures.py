# -*- coding: utf-8 -*-
"""Figures de la notion « Actions mécaniques et forces » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque force part de son point d'application (poids en G, action d'un support au contact, action d'un
fil à son point d'attache, le long du fil), sa longueur respecte l'échelle annoncée (valeurs dans les constantes
*_N et ECH_*), une couleur par force. Les énoncés ne montrent pas les forces à tracer. verif_523 relit les longueurs.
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
  legM/.style={leg,text=violet!75!black},
  rappel/.style={otMuted,line width=0.45pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  fR/.style={red!70!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fV/.style={green!45!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fO/.style={otOrange,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fB/.style={blue!65!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  fM/.style={violet!75!black,line width=1.4pt,-{Stealth[length=2.6mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
  objet/.style={draw=otNavy,line width=0.8pt,ellipse,minimum width=1.7cm,minimum height=0.8cm,leg},
}
"""

FIGURES = {}
COUL = {"fR": "red!70!black", "fV": "green!45!black", "fO": "otOrange", "fB": "blue!65!black", "fM": "violet!75!black"}
LEGC = {"fR": "legR", "fV": "legV", "fO": "legO", "fB": "legB", "fM": "legM"}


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
    """Segment fléché partant du point d'application (x, y), de longueur en cm, orienté selon angle (degrés)."""
    a = math.radians(angle)
    x2, y2 = x + longueur * math.cos(a), y + longueur * math.sin(a)
    if anc in ("west", "east") and abs(math.cos(a)) < 0.3:      # écarter l'étiquette de la pointe de la flèche
        dx += 0.1 if anc == "west" else -0.1
    s = f"\\fill[{COUL[style]}] ({x:.3f},{y:.3f}) circle (0.06);\n\\draw[{style}] ({x:.3f},{y:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    lab = texte if texte is not None else f"$\\vec{{{nom}}}$"
    s += f"\\node[{LEGC[style]},anchor={anc}] at ({x2 + dx:.3f},{y2 + dy:.3f}) {{{lab}}};\n"
    return s


def echelle(x, y, cm, texte):
    s = f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x + cm:.2f},{y:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({x:.2f},{y - 0.08:.2f}) -- ({x:.2f},{y + 0.08:.2f});\n\\draw[otInk!70,line width=0.6pt] ({x + cm:.2f},{y - 0.08:.2f}) -- ({x + cm:.2f},{y + 0.08:.2f});\n"
    s += f"\\node[leg,anchor=west] at ({x + cm + 0.1:.2f},{y:.2f}) {{{texte}}};\n"
    return s


def bonhomme(x, y, h=1.2, bras=None):
    """Personnage : pieds en (x, y) ; bras = (xm, ym) point où vont les mains."""
    r = 0.12 * h
    s = f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - r:.2f}) circle ({r:.3f});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + h - 2 * r:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.15 * h:.2f},{y:.2f}) -- ({x:.2f},{y + 0.42 * h:.2f}) -- ({x + 0.15 * h:.2f},{y:.2f});\n"
    if bras:
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},{y + 0.68 * h:.2f}) -- ({bras[0]:.2f},{bras[1]:.2f});\n"
    else:
        s += f"\\draw[otInk!80,line width=0.9pt] ({x - 0.2 * h:.2f},{y + 0.5 * h:.2f}) -- ({x:.2f},{y + 0.68 * h:.2f}) -- ({x + 0.2 * h:.2f},{y + 0.5 * h:.2f});\n"
    return s


# ====================================================================== cours 1 et exercice 1 : contact ou à distance
def vignettes(mode="cours"):
    s = ""
    # A : pied et ballon
    s += "\\filldraw[fill=otNavy!50,draw=otNavy,rounded corners=3pt] (0,0.15) -- (0.55,0.15) -- (0.55,0.45) -- (0.15,0.75) -- (0,0.75) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] (0.9,0.42) circle (0.33);\n"
    # B : aimant et trombone
    s += "\\fill[red!60] (2.3,0.25) rectangle (2.75,0.6);\n\\fill[blue!50] (2.75,0.25) rectangle (3.2,0.6);\n"
    s += "\\draw[otInk!70,line width=0.8pt,rounded corners=1.5pt] (3.55,0.3) rectangle (3.95,0.55);\n"
    # C : parachutiste (attiré par la Terre, freiné par l'air)
    s += "\\filldraw[fill=otOrange!60,draw=otOrange!80!black] (4.75,1.05) arc[start angle=180,end angle=0,radius=0.5] -- cycle;\n"
    s += "\\draw[otInk!60,line width=0.5pt] (4.75,1.05) -- (5.25,0.55) -- (5.75,1.05);\n\\fill[otInk!80] (5.25,0.48) circle (0.08);\n"
    s += "\\fill[green!35!brown!40] (4.4,-0.25) rectangle (6.1,0.0);\n"
    # D : main et valise
    s += "\\filldraw[fill=brown!45,draw=brown!70!black,rounded corners=2pt] (6.9,0.0) rectangle (7.9,0.6);\n\\draw[brown!70!black,line width=1.2pt] (7.2,0.6) -- (7.2,0.8) -- (7.6,0.8) -- (7.6,0.6);\n"
    s += "\\fill[orange!40!white] (7.4,0.95) ellipse (0.25 and 0.12);\n"
    xs = (0.5, 3.1, 5.25, 7.4)
    for i, x in enumerate(xs):
        s += f"\\node[legN,num,anchor=north] at ({x:.2f},-0.35) {{{'ABCD'[i]}}};\n"
    if mode in ("cours", "cor"):
        txt = ("contact", "à distance", "à distance\\\\(Terre)", "contact")
        for x, t in zip(xs, txt):
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.85) {{{t}}};\n"
    return tikz(s)


FIGURES["c_actions"] = vignettes("cours")
FIGURES["en1_actions"] = vignettes("en")
FIGURES["ex1_cor"] = vignettes("cor")


# ====================================================================== cours 2 : caractéristiques d'une force
ECH_C = 10      # N par cm
F_C = 30        # N


def caracteristiques():
    s = "\\fill[otInk!15] (-0.5,-0.25) rectangle (6.4,0);\n\\fill[orange!25] (0,0) rectangle (2,1.2);\n"
    s += force(2, 0.6, F_C / ECH_C, 0, "fO", "F", anc="west", dx=0.1)
    s += "\\draw[rappel] (2,0.54) -- (2,-0.6);\n\\node[leg,anchor=north] at (2,-0.6) {point d’application};\n"
    s += "\\node[legO,anchor=south west] at (2.1,0.72) {action de la corde sur la caisse};\n"
    s += "\\node[leg,anchor=north west,align=left] at (3.8,-0.35) {direction : horizontale\\\\sens : vers la droite\\\\valeur : $30$ N ($3$ cm)};\n"
    s += echelle(-0.4, 1.65, 1, "$1$ cm $\\leftrightarrow 10$ N")
    return tikz(s)


FIGURES["c_force"] = caracteristiques()


# ====================================================================== cours 3 : diagramme objet-interaction
def doi(objets, liens, systeme):
    s = ""
    for nom, (x, y) in objets.items():
        style = "objet,fill=otOrange!20" if nom == systeme else "objet"
        s += f"\\node[{style}] ({nom.replace(' ', '')}) at ({x},{y}) {{{nom}}};\n"
    for a, b, contact in liens:
        st = "otNavy,line width=1.0pt" if contact else "otNavy,line width=1.0pt,dashed"
        s += f"\\draw[{st}] ({a.replace(' ', '')}) -- ({b.replace(' ', '')});\n"
    return s


def doi_cours():
    s = doi({"livre": (2.2, 1.8), "table": (0, 0), "Terre": (4.4, 0)}, [("livre", "table", True), ("livre", "Terre", False), ("table", "Terre", True)], "livre")
    s += "\\draw[otNavy,line width=1.0pt] (0.0,-1.0) -- (0.8,-1.0);\n\\node[leg,anchor=west] at (0.9,-1.0) {contact};\n"
    s += "\\draw[otNavy,line width=1.0pt,dashed] (2.8,-1.0) -- (3.6,-1.0);\n\\node[leg,anchor=west] at (3.7,-1.0) {à distance};\n"
    return tikz(s)


FIGURES["c_doi"] = doi_cours()


# ====================================================================== cours 4 : livre posé sur une table (deux forces qui se compensent)
ECH_L, P_L = 2, 4         # N par cm, N


def livre():
    s = "\\draw[otInk!70,line width=1.0pt] (-0.8,0) -- (3.4,0);\n\\draw[otInk!70,line width=1.0pt] (-0.5,0) -- (-0.5,-2.3);\n\\draw[otInk!70,line width=1.0pt] (3.1,0) -- (3.1,-2.3);\n"
    s += "\\fill[blue!10] (0,0) rectangle (2.4,0.5);\n\\fill[otInk!80] (1.2,0.25) circle (0.04);\n\\node[leg,anchor=east] at (0.98,0.28) {G};\n"
    s += force(1.2, 0.25, P_L / ECH_L, -90, "fR", "P", anc="west", dx=0.1, dy=0.15)
    s += force(1.2, 0.0, P_L / ECH_L, 90, "fV", "R", anc="west", dx=0.1, dy=-0.15)
    s += echelle(3.7, 1.6, 1, "$1$ cm $\\leftrightarrow 2$ N")
    s += "\\node[leg,anchor=west,align=left] at (3.7,0.6) {$\\vec{P}$ : poids, en G\\\\$\\vec{R}$ : action de la table,\\\\au contact};\n"
    return tikz(s)


FIGURES["c_equilibre"] = livre()


# ====================================================================== cours 5 et exercice 6 : actions réciproques
def reciproque(mode="cours"):
    if mode == "cours":
        s = "\\fill[red!55] (0,-0.25) rectangle (0.8,0.25);\n\\fill[blue!45] (0.8,-0.25) rectangle (1.6,0.25);\n"
        s += "\\fill[red!55] (2.8,-0.25) rectangle (3.6,0.25);\n\\fill[blue!45] (3.6,-0.25) rectangle (4.4,0.25);\n"
        s += force(0.8, 0, 1.2, 0, "fO", "", anc="south", dx=-0.6, dy=0.28, texte="$\\vec{F}_{B/A}$")
        s += force(3.6, 0, 1.2, 180, "fB", "", anc="south", dx=0.6, dy=0.28, texte="$\\vec{F}_{A/B}$")
        s += "\\node[leg,anchor=north] at (0.8,-0.35) {aimant A};\n\\node[leg,anchor=north] at (3.6,-0.35) {aimant B};\n"
        s += "\\node[legG,anchor=north] at (2.2,-0.95) {même direction, sens opposés, même valeur};\n"
        return tikz(s)
    # exercice 6 : deux élèves sur des planches à roulettes qui se poussent
    s = "\\fill[otInk!15] (-1.2,-0.3) rectangle (5.2,-0.15);\n"
    for x in (0.4, 3.6):
        s += f"\\fill[otInk!60] ({x - 0.5:.2f},-0.05) rectangle ({x + 0.5:.2f},0.03);\n\\fill[otInk!80] ({x - 0.35:.2f},-0.1) circle (0.07);\n\\fill[otInk!80] ({x + 0.35:.2f},-0.1) circle (0.07);\n"
    s += personnage(0.4, 0.06, 1.5, haut="violet!55", bras=[(1.98, 1.08), (1.98, 1.0)]) + personnage(3.6, 0.06, 1.5, haut="teal!65", sens=-1, bras=[(2.02, 1.08), (2.02, 1.0)])
    s += "\\node[leg,anchor=north] at (0.4,-0.35) {Alice};\n\\node[leg,anchor=north] at (3.6,-0.35) {Bilal};\n"
    if mode == "cor":
        s += force(2.0, 1.05, 1.2, 0, "fB", "", anc="south", dx=-0.45, dy=0.12, texte="$\\vec{F}_{\\text{A/B}}$")
        s += force(2.0, 1.05, 1.2, 180, "fO", "", anc="south", dx=0.45, dy=0.12, texte="$\\vec{F}_{\\text{B/A}}$")
        s += "\\node[legG,anchor=north] at (2.0,-0.95) {même valeur, sens opposés};\n"
    return tikz(s)


FIGURES["c_reciproque"] = reciproque("cours")
FIGURES["en6_skates"] = reciproque("en")
FIGURES["ex6_cor"] = reciproque("cor")


# ====================================================================== exercice 2 : la luge tirée (lire une force)
ECH_2, F_2 = 20, 60      # N par cm, N


def luge2(cor=False):
    s = "\\fill[blue!8] (-0.5,-0.3) rectangle (6.4,0);\n"
    s += "\\fill[otInk!60] (0,0) rectangle (2.0,0.08);\n\\fill[brown!50] (0.15,0.3) rectangle (1.9,0.45);\n"
    s += "\\draw[brown!60!black,line width=1.1pt] (0.3,0.08) -- (0.3,0.3);\n\\draw[brown!60!black,line width=1.1pt] (1.7,0.08) -- (1.7,0.3);\n"
    s += force(1.9, 0.38, F_2 / ECH_2, 0, "fO", "F", anc="south", dx=-0.3, dy=0.08)
    s += echelle(-0.4, 1.3, 1, "$1$ cm $\\leftrightarrow 20$ N")
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (2.0,-0.4) {point d’application : attache de la corde\\\\direction : horizontale ; sens : vers l’avant\\\\valeur : $3$ cm $\\times 20$ N $= 60$ N};\n"
    return tikz(s)


FIGURES["en2_luge"] = luge2()
FIGURES["ex2_cor"] = luge2(cor=True)


# ====================================================================== exercice 3 : la lampe suspendue
def lampe(cor=False):
    s = "\\fill[otInk!15] (-1.0,2.6) rectangle (1.0,2.8);\n\\draw[otInk!70,line width=0.9pt] (0,2.6) -- (0,1.2);\n"
    s += "\\filldraw[fill=yellow!55,draw=otInk!70,line width=0.7pt] (-0.15,1.2) -- (0.15,1.2) -- (0.55,0.55) -- (-0.55,0.55) -- cycle;\n"
    s += "\\node[leg,anchor=west] at (0.25,2.05) {fil};\n\\node[leg,anchor=west] at (0.65,0.85) {lampe};\n\\node[leg,anchor=west] at (1.1,2.7) {plafond};\n"
    if cor:
        s += doi({"plafond": (4.2, 2.4), "fil": (4.2, 1.1), "lampe": (4.2, -0.2), "Terre": (6.6, -0.2)},
                 [("plafond", "fil", True), ("fil", "lampe", True), ("lampe", "Terre", False)], "lampe")
        s += "\\node[legG,anchor=north] at (5.4,-0.85) {trait plein : contact ; pointillés : à distance};\n"
    return tikz(s)


FIGURES["en3_lampe"] = lampe()
FIGURES["ex3_cor"] = lampe(cor=True)


# ====================================================================== exercice 4 : la caisse poussée qui ne bouge pas
ECH_4 = 100                       # N par cm
P_4, F_4 = 300, 150               # N


def caisse4(cor=False):
    s = "\\fill[otInk!15] (-1.6,-0.3) rectangle (4.3,0);\n\\fill[orange!20] (0,0) rectangle (3,1.0);\n"
    s += personnage(-0.75, 0, 1.4, haut="otNavy!60", bras=[(-0.04, 0.58), (-0.04, 0.46)])
    s += force(1.5, 0.5, P_4 / ECH_4, -90, "fR", "P", anc="west", dx=0.1, dy=0.2)
    s += force(1.5, 0.0, P_4 / ECH_4, 90, "fV", "R", anc="west", dx=0.1, dy=-0.2)
    s += force(0.0, 0.5, F_4 / ECH_4, 0, "fO", "F", anc="south", dx=-0.3, dy=0.06)
    s += force(1.5, 0.0, F_4 / ECH_4, 180, "fM", "f", anc="north", dx=0.35, dy=-0.05)
    s += "\\fill[otInk!80] (1.5,0.5) circle (0.04);\n\\node[leg,anchor=west] at (1.57,0.62) {G};\n"
    s += echelle(3.1, 3.0, 1, "$1$ cm $\\leftrightarrow 100$ N")
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (3.1,1.6) {$P = R = 300$ N\\\\$F = f = 150$ N};\n"
    return tikz(s)


FIGURES["en4_caisse"] = caisse4()
FIGURES["ex4_cor"] = caisse4(cor=True)


# ====================================================================== exercice 5 : le cerf-volant (tracer à l'échelle)
ECH_5, T_5, P_5 = 4, 12, 2        # N par cm, N, N
ANG_5 = 225                       # le fil tire vers le bas et vers l'enfant (45° sous l'horizontale, vers la gauche)
VENT_5 = (-T_5 * math.cos(math.radians(ANG_5)), -T_5 * math.sin(math.radians(ANG_5)) + P_5)   # composantes du vent


def cerf5(cor=False):
    xk, yk = 4.5, 2.6
    s = f"\\filldraw[fill=otOrange!45,draw=otOrange!80!black,line width=0.7pt] ({xk},{yk + 0.7}) -- ({xk + 0.45},{yk}) -- ({xk},{yk - 0.9}) -- ({xk - 0.45},{yk}) -- cycle;\n"
    xm, ym = 1.15, -0.3
    s += f"\\draw[otInk!55,line width=0.6pt] ({xk},{yk}) -- ({xm},{ym});\n"
    s += personnage(0.75, -1.4, 1.4, haut="red!55", bras=[(xm, ym)])
    s += "\\fill[green!35!brown!40] (-0.2,-1.65) rectangle (6.3,-1.4);\n"
    s += f"\\node[leg,anchor=west] at ({xk + 0.5},{yk + 0.35}) {{cerf-volant}};\n\\node[leg,anchor=south east] at (2.3,1.05) {{fil}};\n"
    s += echelle(-0.2, 3.3, 1, "$1$ cm $\\leftrightarrow 4$ N")
    if cor:
        s += force(xk, yk, T_5 / ECH_5, ANG_5, "fB", "T", anc="north west", dx=0.12, dy=-0.02)
        s += force(xk, yk, P_5 / ECH_5, -90, "fR", "P", anc="west", dx=0.0, dy=0.0, texte="")
        s += f"\\draw[rappel] ({xk + 0.05},{yk - 0.5}) -- ({xk + 0.8},{yk - 1.0});\n\\node[legR,anchor=west] at ({xk + 0.82},{yk - 1.0}) {{$\\vec{{P}}$}};\n"
        vv = math.hypot(*VENT_5)
        s += force(xk, yk, vv / ECH_5, math.degrees(math.atan2(VENT_5[1], VENT_5[0])), "fO", "", anc="south", dx=0.0, dy=0.08, texte="action du vent")
    return tikz(s)


FIGURES["en5_cerf"] = cerf5()
FIGURES["ex5_cor"] = cerf5(cor=True)


# ====================================================================== exercice 7 : le dynamomètre
LECT_7 = 4.5          # N
K7 = 0.3              # cm par N


def dynamometre(cor=False):
    s = "\\fill[otInk!15] (-0.6,4.0) rectangle (0.6,4.2);\n\\draw[otInk!70,line width=0.8pt] (0,4.0) -- (0,3.7);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,rounded corners=2pt] (-0.25,0.2) rectangle (0.25,3.7);\n"
    for n in range(0, 11):
        y = 3.4 - n * K7
        L = 0.18 if n % 2 == 0 else 0.1
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.25,{y:.3f}) -- ({-0.25 + L:.3f},{y:.3f});\n"
        if n % 2 == 0:
            s += f"\\node[leg,anchor=east] at (-0.3,{y:.3f}) {{${n}$}};\n"
    yp = 3.4 - LECT_7 * K7
    s += f"\\fill[red!70!black] (0.02,{yp - 0.03:.3f}) rectangle (0.24,{yp + 0.03:.3f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (0,{yp:.3f}) -- (0,0.2);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.2) -- (0,-0.05) arc[start angle=90,end angle=-200,radius=0.12];\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70] (-0.3,-0.35) rectangle (0.3,-0.95);\n"
    s += "\\node[leg,anchor=west] at (0.4,-0.65) {objet suspendu};\n\\node[leg,anchor=west] at (0.4,2.6) {graduations en newtons (N)};\n"
    if cor:
        s += f"\\draw[rappel] (0.26,{yp:.3f}) -- (1.3,{yp:.3f});\n\\node[legV,anchor=west] at (1.35,{yp:.3f}) {{lecture : $4{{,}}5$ N}};\n"
    return tikz(s)


FIGURES["en7_dynamometre"] = dynamometre()
FIGURES["ex7_cor"] = dynamometre(cor=True)


# ====================================================================== exercice 8 : la montgolfière (choisir le bon schéma)
ECH_8, P_8, F_8 = 4000, 6000, 7000     # N par cm, N, N


def montgolfiere(x, P_haut=False, F_lg=None):
    s = f"\\filldraw[fill=red!35,draw=red!60!black,line width=0.6pt] ({x},0) circle (0.6);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({x - 0.45},-0.4) -- ({x - 0.15},-0.95) ({x + 0.45},-0.4) -- ({x + 0.15},-0.95);\n"
    s += f"\\fill[brown!55] ({x - 0.18},-1.2) rectangle ({x + 0.18},-0.95);\n"
    lf = (F_lg if F_lg is not None else F_8) / ECH_8
    lp = P_8 / ECH_8
    if P_haut:
        s += force(x, 0, lp, 90, "fR", "P", anc="west", dx=0.08, dy=-0.1)
        s += force(x, 0, lf, -90, "fO", "F", anc="west", dx=0.08, dy=0.1)
    else:
        s += force(x, 0, lf, 90, "fO", "F", anc="west", dx=0.08, dy=-0.1)
        s += force(x, 0, lp, -90, "fR", "P", anc="west", dx=0.08, dy=0.1)
    return s


def schemas8(cor=False):
    s = montgolfiere(0) + montgolfiere(2.6, F_lg=5000) + montgolfiere(5.2, P_haut=True)
    for i, x in enumerate((0, 2.6, 5.2)):
        s += f"\\node[legN,num] at ({x - 0.85:.2f},1.3) {{{'ABC'[i]}}};\n"
    s += echelle(-0.6, -2.4, 1, "$1$ cm $\\leftrightarrow 4\\,000$ N")
    if cor:
        s += "\\draw[green!45!black,line width=1.2pt,rounded corners=4pt] (-1.15,-2.0) rectangle (0.95,2.05);\n"
        s += "\\node[legV,anchor=west] at (-0.6,-2.95) {schéma A : $F > P$, la montgolfière décolle};\n"
    return tikz(s)


FIGURES["en8_montgolfiere"] = schemas8()
FIGURES["ex8_cor"] = schemas8(cor=True)


# ====================================================================== exercice 9 : la luge sur la neige (mouvement uniforme)
ECH_9, P_9, T_9 = 80, 240, 60          # N par cm, N, N


def luge9(cor=False):
    s = "\\fill[blue!8] (-0.6,-0.3) rectangle (5.4,0);\n"
    s += "\\fill[otInk!60] (0,0) rectangle (2.4,0.08);\n\\fill[brown!50] (0.15,0.3) rectangle (2.3,0.45);\n"
    s += "\\draw[brown!60!black,line width=1.1pt] (0.35,0.08) -- (0.35,0.3);\n\\draw[brown!60!black,line width=1.1pt] (2.05,0.08) -- (2.05,0.3);\n"
    s += personnage(0.75, 0.47, 0.95, haut="red!55", assis="tendu", bras=[(1.3, 0.62)])

    s += "\\draw[otInk!70,line width=0.8pt] (2.3,0.38) -- (4.6,0.38);\n\\node[leg,anchor=south] at (4.0,0.42) {corde};\n"
    s += "\\draw[flN] (3.2,1.6) -- (4.4,1.6);\n\\node[legN,anchor=south] at (3.8,1.65) {sens du mouvement};\n"
    if cor:
        s += "\\fill[otInk!80] (1.0,0.6) circle (0.04);\n\\draw[rappel] (0.95,0.63) -- (-0.05,1.45);\n\\node[leg,anchor=east] at (-0.07,1.45) {G};\n"
        s += force(1.0, 0.6, P_9 / ECH_9, -90, "fR", "P", anc="west", dx=0.1, dy=0.2)
        s += force(1.0, 0.0, P_9 / ECH_9, 90, "fV", "R", anc="west", dx=0.1, dy=-0.1)
        s += force(2.3, 0.38, T_9 / ECH_9, 0, "fO", "T", anc="north", dx=0.0, dy=-0.08)
        s += force(1.0, 0.0, T_9 / ECH_9, 180, "fM", "f", anc="north", dx=0.0, dy=-0.06)
        s += echelle(3.0, -0.75, 1, "$1$ cm $\\leftrightarrow 80$ N")
    return tikz(s)


FIGURES["en9_luge"] = luge9()
FIGURES["ex9_cor"] = luge9(cor=True)


# ====================================================================== exercice 10 : le plongeur et ses plombs
ECH_10, P_10, A_10, PLOMB_10 = 300, 850, 900, 10       # N par cm, N, N, N


def plongeur(cor=False):
    s = "\\fill[blue!10] (-2.2,-3.2) rectangle (3.4,3.4);\n\\draw[blue!50!black,line width=0.8pt] (-2.2,3.4) -- (3.4,3.4);\n"
    s += "\\node[legB,anchor=south west] at (-2.2,3.45) {surface de l’eau};\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!80] (-1.3,0.05) ellipse (0.25 and 0.2);\n\\fill[otInk!55] (0,0) ellipse (1.0 and 0.32);\n"
    s += "\\node[leg,anchor=north] at (-0.95,-0.4) {plongeur};\n\\fill[otInk!70] (1.0,-0.12) -- (1.7,-0.35) -- (1.7,0.15) -- cycle;\n\\fill[yellow!70!orange] (-0.4,0.3) rectangle (0.4,0.55);\n"
    if cor:
        s += "\\fill[white] (0,0) circle (0.05);\n"
        s += force(0, 0, P_10 / ECH_10, -90, "fR", "P", anc="west", dx=0.1, dy=0.25)
        s += force(0, 0, A_10 / ECH_10, 90, "fB", "A", anc="west", dx=0.1, dy=-0.2)
        s += "\\node[legG,anchor=north east] at (3.3,-2.6) {$1$ cm $\\leftrightarrow 300$ N};\n"
    return tikz(s)


FIGURES["en10_plongeur"] = plongeur()
FIGURES["ex10_cor"] = plongeur(cor=True)


# ====================================================================== exercice 11 : le décollage de la fusée (choisir le schéma)
ECH_11, F_11, P_11 = 4e6, 1.2e7, 7.0e6     # N par cm, N, N


def fusee(x, mode):
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({x - 0.22},-0.9) rectangle ({x + 0.22},0.75);\n"
    s += f"\\filldraw[fill=otOrange!40,draw=otInk!70,line width=0.7pt] ({x - 0.22},0.75) -- ({x},1.25) -- ({x + 0.22},0.75) -- cycle;\n"
    s += f"\\fill[otInk!50] ({x - 0.32},-0.9) -- ({x - 0.22},-0.55) -- ({x - 0.22},-0.9) -- cycle;\n\\fill[otInk!50] ({x + 0.32},-0.9) -- ({x + 0.22},-0.55) -- ({x + 0.22},-0.9) -- cycle;\n"
    lf, lp = F_11 / ECH_11, P_11 / ECH_11
    if mode == "A":
        s += force(x, 0, lf, 90, "fO", "F", anc="west", dx=0.08, dy=-0.15) + force(x, 0, lp, -90, "fR", "P", anc="west", dx=0.08, dy=0.15)
    elif mode == "B":
        s += force(x, 0, lp, 90, "fO", "F", anc="west", dx=0.08, dy=-0.15) + force(x, 0, lf, -90, "fR", "P", anc="west", dx=0.08, dy=0.15)
    else:
        s += force(x, 0, lf, -90, "fO", "F", anc="west", dx=0.08, dy=0.15) + force(x, 0, lp, 90, "fR", "P", anc="west", dx=0.08, dy=-0.15)
    return s


def schemas11(cor=False):
    s = fusee(0, "A") + fusee(2.6, "B") + fusee(5.2, "C")
    for i, x in enumerate((0, 2.6, 5.2)):
        s += f"\\node[legN,num] at ({x - 0.75:.2f},1.6) {{{'ABC'[i]}}};\n"
    s += echelle(-0.6, -3.5, 1, "$1$ cm $\\leftrightarrow 4 \\times 10^{6}$ N")
    if cor:
        s += "\\draw[green!45!black,line width=1.2pt,rounded corners=4pt] (-1.05,-2.15) rectangle (0.95,3.35);\n"
        s += "\\node[legV,anchor=west] at (-0.6,-4.05) {schéma A : $F > P$, la fusée décolle};\n"
    return tikz(s)


FIGURES["en11_fusee"] = schemas11()
FIGURES["ex11_cor"] = schemas11(cor=True)


# ====================================================================== exercice 12 : le sous-marin suspendu à la grue
ECH_12, P_12, TMAX_12 = 30000, 90000, 120000      # N par cm, N, N


def sousmarin(cor=False):
    s = "\\fill[otInk!70] (-0.3,3.5) rectangle (0.3,3.75);\n\\draw[otInk!70,line width=0.9pt] (0,3.5) -- (0,0.62);\n"
    s += "\\fill[yellow!60!orange] (0,0) ellipse (1.6 and 0.55);\n\\fill[yellow!60!orange] (-0.35,0.4) rectangle (0.35,0.62);\n"
    for xh in (-0.9, -0.3, 0.3, 0.9):
        s += f"\\fill[blue!30] ({xh},0.05) circle (0.12);\n"
    s += "\\node[leg,anchor=west] at (0.15,2.6) {câble};\n\\node[leg,anchor=west] at (1.65,-0.15) {sous-marin};\n"
    if cor:
        s += "\\fill[otInk!80] (0,-0.25) circle (0.04);\n\\draw[rappel] (-0.05,-0.28) -- (-1.9,-0.95);\n\\node[leg,anchor=east] at (-1.92,-0.95) {G};\n"
        s += force(0, -0.25, P_12 / ECH_12, -90, "fR", "P", anc="west", dx=0.1, dy=0.2)
        s += force(0, 0.62, P_12 / ECH_12, 90, "fB", "T", anc="west", dx=0.12, dy=-0.3)
        s += "\\node[legG,anchor=west] at (1.0,-2.9) {$1$ cm $\\leftrightarrow 30\\,000$ N};\n"
    return tikz(s)


FIGURES["en12_sousmarin"] = sousmarin()
FIGURES["ex12_cor"] = sousmarin(cor=True)
