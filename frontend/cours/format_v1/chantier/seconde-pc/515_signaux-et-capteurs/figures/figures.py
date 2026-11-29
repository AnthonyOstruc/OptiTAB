# -*- coding: utf-8 -*-
"""Figures de la notion « Signaux et capteurs » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- symboles normalisés : générateur (cercle traversé par le fil, borne + marquée), conducteur ohmique (rectangle),
  lampe (cercle et croix), ampèremètre EN SÉRIE, voltmètre EN DÉRIVATION, thermistance (rectangle barré), photorésistance
  (rectangle et deux flèches de lumière) ;
- sens conventionnel du courant : il sort par la borne + du générateur ;
- flèches de tension : convention récepteur (flèche opposée au courant) pour les récepteurs, convention générateur (même
  sens que le courant) pour le générateur ; loi des mailles relue avec ces flèches ;
- courbes calculées : conducteurs ohmiques U = R I, lampes U = a I + b I³, piles U = E − k I (données comme des courbes,
  sans formule en Seconde), thermistances R = R25 exp(B (1/T − 1/298,15)), photorésistance R = R10 (E/10)^(−0,7) ;
- les schémas d’énoncé ne portent jamais la réponse.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legP/.style={leg,text=violet!75!black},
  legO/.style={leg,text=otOrange!80!black},
  fil/.style={otInk!85,line width=0.9pt},
  courant/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.5mm,width=2.1mm]}},
  tens/.style={blue!65!black,line width=0.9pt,-{Stealth[length=2.3mm]}},
  grille/.style={otRule,line width=0.4pt},
  courbe/.style={otNavy,line width=1.1pt},
  courbe2/.style={otGreenDark,line width=1.1pt},
  lecture/.style={violet!75!black,line width=0.7pt,dash pattern=on 3pt off 2pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otSky,rounded corners=3pt,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=center,inner sep=4pt,minimum height=0.75cm},
  fleche/.style={otNavy,line width=1.0pt,-{Stealth[length=2.4mm]}},
  parcours/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.3mm]}},
}
"""

FIGURES = {}


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.055):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def ligne(*pts, st="fil"):
    return f"\\draw[{st}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"


# ====================================================================== dipôles
DEMI = {"R": 0.45, "CTN": 0.45, "LDR": 0.45, "L": 0.25, "G": 0.32, "A": 0.3, "V": 0.3}


def corps(kind, txt="", col="otInk"):
    if kind == "R":
        return "\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
    if kind == "CTN":
        return ("\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
                "\\draw[otInk!85,line width=0.7pt] (-0.4,-0.38) -- (0.3,0.38) -- (0.55,0.38);\n")
    if kind == "LDR":
        return ("\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
                "\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=1.7mm]}] (-0.5,0.75) -- (-0.22,0.24);\n"
                "\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=1.7mm]}] (-0.08,0.75) -- (0.2,0.24);\n")
    if kind == "L":
        return ("\\draw[fil,fill=white] (0,0) circle (0.25);\n"
                "\\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);\n")
    if kind == "G":
        return "\\draw[fil,fill=white] (0,0) circle (0.32);\n\\draw[fil] (-0.32,0) -- (0.32,0);\n"
    # appareil de mesure
    return f"\\draw[fil,fill=white] (0,0) circle (0.3);\n\\node[leg,text={col}] at (0,0) {{{txt}}};\n"


def dip(x1, y1, x2, y2, kind, txt="", col="otInk", plus=False, pointille=False):
    """Dipôle centré sur le segment (axe horizontal ou vertical) ; plus=True : borne + du côté de (x2, y2)."""
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    h = DEMI[kind]
    ang = math.degrees(math.atan2(uy, ux))
    s = f"\\draw[fil] ({x1:.3f},{y1:.3f}) -- ({cx - ux * h:.3f},{cy - uy * h:.3f}) ({cx + ux * h:.3f},{cy + uy * h:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    c = corps(kind, txt, col)
    if pointille:
        c = c.replace("[fil,fill=white]", "[otMuted,line width=0.8pt,dash pattern=on 2pt off 1.5pt,fill=white]").replace("[fil]", "[otMuted,line width=0.8pt,dash pattern=on 2pt off 1.5pt]")
    s += f"\\begin{{scope}}[shift={{({cx:.3f},{cy:.3f})}},rotate={ang:.1f}]\n" + c + "\\end{scope}\n"
    if plus:
        nx, ny = -uy, ux
        px, py = cx + ux * (h + 0.13) + nx * 0.24, cy + uy * (h + 0.13) + ny * 0.24
        s += f"\\node[legR,inner sep=0pt] at ({px:.3f},{py:.3f}) {{$+$}};\n"
    return s


def I_fl(x, y, sens, txt="", ancre=None, st="legR", d=0.14):
    """Flèche de courant posée sur le fil en (x, y) ; sens parmi d, g, h, b ; étiquette décalée de d."""
    dx, dy = {"d": (1, 0), "g": (-1, 0), "h": (0, 1), "b": (0, -1)}[sens]
    s = f"\\draw[courant] ({x - dx * 0.2:.3f},{y - dy * 0.2:.3f}) -- ({x + dx * 0.2:.3f},{y + dy * 0.2:.3f});\n"
    if txt:
        ox, oy = {"south": (0, d), "north": (0, -d), "west": (d, 0), "east": (-d, 0)}[ancre]
        s += lab(x + ox, y + oy, txt, st, ancre)
    return s


def U_fl(x1, y1, x2, y2, txt="", lx=0.0, ly=0.0, ancre="west", st="legB"):
    s = f"\\draw[tens] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    return s + (lab(lx, ly, txt, st, ancre) if txt else "")


def noeud(x, y, nom="", ancre="south", d=0.1):
    s = pt(x, y)
    if nom:
        ox, oy = {"south": (0, d), "north": (0, -d), "west": (d, 0), "east": (-d, 0), "south west": (d, d), "south east": (-d, d)}[ancre]
        s += lab(x + ox, y + oy, nom, "leg", ancre)
    return s


# ====================================================================== repères (dessinés à la main, mêmes conventions que 510)
def graphe(xmax, ymax, kx, ky, pas_x, pas_y, fx, fy, titre_x, titre_y):
    W, H = xmax * kx, ymax * ky
    s = ""
    x = pas_x
    while x <= xmax + 1e-9:
        s += f"\\draw[grille] ({x * kx:.3f},0) -- ({x * kx:.3f},{H:.3f});\n" + lab(x * kx, -0.08, fx(x), "legG", "north")
        x += pas_x
    y = pas_y
    while y <= ymax + 1e-9:
        s += f"\\draw[grille] (0,{y * ky:.3f}) -- ({W:.3f},{y * ky:.3f});\n" + lab(-0.08, y * ky, fy(y), "legG", "east")
        y += pas_y
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({W + 0.35:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{H + 0.35:.3f});\n"
    s += lab(-0.08, -0.08, "$0$", "legG", "north east")
    s += lab(W + 0.35, -0.45, titre_x, "leg", "north east")
    s += lab(0, H + 0.42, titre_y, "leg", "south")
    return s


def courbe(pts, kx, ky, st="courbe"):
    return f"\\draw[{st}] plot[smooth] coordinates {{" + " ".join(f"({a * kx:.3f},{b * ky:.3f})" for a, b in pts) + "};\n"


def droite(pts, kx, ky, st="courbe"):
    return f"\\draw[{st}] " + " -- ".join(f"({a * kx:.3f},{b * ky:.3f})" for a, b in pts) + ";\n"


def points(pts, kx, ky, col="otOrange!85!black"):
    return "".join(f"\\fill[{col}] ({a * kx:.3f},{b * ky:.3f}) circle (0.065);\n" for a, b in pts)


def lecture_xy(x, y, kx, ky):
    """Pointillés de lecture : de l’axe des abscisses au point, puis du point à l’axe des ordonnées."""
    return (f"\\draw[lecture] ({x * kx:.3f},0) -- ({x * kx:.3f},{y * ky:.3f}) -- (0,{y * ky:.3f});\n"
            + f"\\fill[violet!75!black] ({x * kx:.3f},{y * ky:.3f}) circle (0.07);\n")


def entier(v):
    return f"${v:.0f}$"


def dec(nd):
    return lambda v: f"${fr(v, nd)}$"


# ====================================================================== modèles
def ctn(R25, B, t):
    return R25 * math.exp(B * (1 / (t + 273.15) - 1 / 298.15))


def lampe_c(I):        # lampe du cours (I en A, U en V)
    return 8 * I + 150 * I ** 3


def lampe_7(I):        # lampe de l’exercice 7
    return 6 * I + 100 * I ** 3


def intersection(f, E, k):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) < E - k * m:
            lo = m
        else:
            hi = m
    return lo, E - k * lo


def ldr(E):
    return 40.0 * (E / 10) ** -0.7


# données
R_C = 220.0                                    # Ω, caractéristique du cours
E_PILE_C, K_PILE_C = 4.5, 2.0                  # pile du cours (courbe donnée)
P_C = intersection(lampe_c, E_PILE_C, K_PILE_C)
CTN_C = (10.0, 3950)                           # kΩ, K
THETA_C = list(range(0, 70, 10))
CTN8 = (4.7, 3500)
R8_TABLE = [13.8, 8.8, 5.7, 3.9, 2.7, 1.9, 1.4]
CTN12 = (2.2, 3900)
E_PILE_7, K_PILE_7 = 6.0, 4.0
P_7 = intersection(lampe_7, E_PILE_7, K_PILE_7)
I6 = [0, 5, 10, 15, 20, 25]
U6 = [0, 0.74, 1.52, 2.23, 3.01, 3.74]
I9 = [0.05, 0.10, 0.15, 0.20]
U9 = [3.4, 6.7, 10.3, 13.6]
E10 = [5, 10, 20, 50, 100, 200]
R10_TABLE = [65.0, 40.0, 24.6, 13.0, 8.0, 4.9]


# ====================================================================== circuit de mesure (cours, ex. 1, 5, 12)
def mesure(kind="R", app=("A", "V"), nom="$R$", notes=False, vals=None, fleches=True, amp_bas=False, courant_partout=False,
           note_bas="", nom_gauche=False):
    s = "\\begin{tikzpicture}\n"
    s += dip(0, -1.4, 0, 1.4, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    ca = "otNavy" if app[0] == "A" else "otInk"
    cv = "otNavy" if app[1] == "V" else "otInk"
    if amp_bas:
        s += ligne((0, 1.4), (3.2, 1.4)) + dip(3.2, -1.4, 0, -1.4, "A", app[0], ca)
    else:
        s += dip(0, 1.4, 3.2, 1.4, "A", app[0], ca) + ligne((3.2, -1.4), (0, -1.4))
    if nom_gauche:
        s += dip(3.2, 1.4, 3.2, -1.4, kind) + lab({"L": 2.88, "CTN": 2.55}.get(kind, 2.75), 0, nom, "leg", "east")
    else:
        s += dip(3.2, 1.4, 3.2, -1.4, kind) + lab(3.42 if kind != "L" else 3.5, 0, nom, "leg", "west")
    s += ligne((3.2, 0.85), (4.4, 0.85)) + dip(4.4, 0.85, 4.4, -0.85, "V", app[1], cv) + ligne((4.4, -0.85), (3.2, -0.85))
    s += noeud(3.2, 0.85) + noeud(3.2, -0.85)
    if fleches:
        s += I_fl(0.6, 1.4, "d", "$I$", "south")
    if courant_partout:
        s += I_fl(3.2, 1.12, "b") + I_fl(2.4, -1.4, "g") + I_fl(0, 0.75, "h")
    if notes:
        if amp_bas:
            s += lab(1.6, -1.75, "ampèremètre : en série", "legG", "north")
        else:
            s += lab(1.6, 1.78, "ampèremètre : en série", "legG", "south")
        s += lab(4.8, 0.08, "voltmètre :\\\\en dérivation", "legG", "south west")
    if vals:
        if amp_bas:
            s += lab(1.6, -1.05, vals[0], "legO", "south")
        else:
            s += lab(1.6, 1.05, vals[0], "legO", "north")
        s += lab(4.8, -0.08 if notes else 0, vals[1], "legO", "north west" if notes else "west")
    if note_bas:
        s += lab(-0.75, -1.95, note_bas, "legR", "north west")
    return s + "\\end{tikzpicture}"


def mesure_tensions():
    """Cours : même circuit, avec les flèches de tension (convention récepteur pour R, générateur pour G)."""
    s = mesure(notes=True)
    s = s.replace("\\end{tikzpicture}", "")
    s += U_fl(2.72, -0.45, 2.72, 0.45, "$U_R$", 2.6, 0, "east")
    s += U_fl(0.5, -0.45, 0.5, 0.45, "$U_G$", 0.62, 0, "west")
    return s + "\\end{tikzpicture}"


FIGURES["c_mesure"] = mesure_tensions()


# ====================================================================== circuit à deux mailles (cours, ex. 11)
def deux_mailles(tensions=True, courants=True, ex11=False, lampe_retiree=False, parcours=False, legende=(), val_A=""):
    s = "\\begin{tikzpicture}\n"
    xn, x2 = (3.4, 5.3) if ex11 else (2.8, 4.6)
    s += dip(0, -1.5, 0, 1.5, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    if ex11:
        s += dip(0, 1.5, 1.6, 1.5, "A", "A", "otNavy") + dip(1.6, 1.5, xn, 1.5, "R")
        xr1 = (1.6 + xn) / 2
        if val_A:
            s += lab(0.8, 1.88, val_A, "legO", "south")
    else:
        s += dip(0, 1.5, xn, 1.5, "R")
        xr1 = xn / 2
    s += ligne((xn, 1.5), (x2, 1.5)) + ligne((x2, -1.5), (0, -1.5))
    if lampe_retiree:
        s += ligne((xn, 1.5), (xn, 0.55)) + ligne((xn, -0.55), (xn, -1.5))
        s += "\\draw[otMuted,line width=0.8pt,dash pattern=on 2pt off 1.5pt] (" + f"{xn:.3f}" + ",0) circle (0.25);\n"
        s += lab(xn + 0.33, 0.05, "lampe\\\\retirée", "legG", "west")
    else:
        s += dip(xn, 1.5, xn, -1.5, "L") + lab(xn + 0.3, -0.35, "$L$", "leg", "west")
    s += dip(x2, 1.5, x2, -1.5, "R") + lab(x2 - 0.2, -0.75 if ex11 else -0.35, "$R_2$", "leg", "east")
    s += noeud(xn, 1.5, "N", "south") + noeud(xn, -1.5, "M", "north")
    s += lab(xr1, 1.33, "$R_1$", "leg", "north")
    if ex11:
        s += I_fl(0.75, -1.5, "g", "$I$", "south")
    else:
        s += I_fl(0.55, 1.5, "d", "$I$", "north")
    if tensions:
        s += U_fl(0.5, -0.45, 0.5, 0.45, "$U_G$", 0.62, 0.0, "west")
        s += U_fl(xr1 + 0.45, 1.95, xr1 - 0.45, 1.95, "$U_1$", xr1, 2.03, "south")
        if not lampe_retiree:
            s += U_fl(xn - 0.45, -0.45, xn - 0.45, 0.45, "$U_L$", xn - 0.57, 0.0, "east")
        s += U_fl(x2 + 0.45, -0.45, x2 + 0.45, 0.45, "$U_2$", x2 + 0.57, 0, "west")
    if courants:
        if not lampe_retiree:
            s += I_fl(xn, 1.0, "b", "$I_L$", "west")
        s += I_fl(x2, 1.0, "b", "$I_2$" if not lampe_retiree else "$I$", "west")
    if parcours:
        s += "\\draw[parcours] (1.0,0.75) arc (180:-150:0.36);\n"
    for k, t in enumerate(legende):
        s += lab(-0.8, -2.0 - 0.45 * k, t, "legP" if k else "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_lois"] = deux_mailles()


# ====================================================================== caractéristique d’un conducteur ohmique (cours)
def c_ohm():
    kx, ky = 0.2, 0.6
    s = "\\begin{tikzpicture}\n" + graphe(30, 7, kx, ky, 5, 1, entier, entier, "$I$ (mA)", "$U$ (V)")
    s += droite([(0, 0), (30, R_C * 0.030)], kx, ky)
    s += f"\\draw[otGreenDark,line width=0.9pt] ({5 * kx:.3f},{1.1 * ky:.3f}) -- ({25 * kx:.3f},{1.1 * ky:.3f}) -- ({25 * kx:.3f},{5.5 * ky:.3f});\n"
    s += pt(25 * kx, 5.5 * ky, "otGreenDark", 0.06)
    s += lab(0, -0.85, "$\\Delta I = 20$ mA ; $\\Delta U = 4{,}4$ V", "legV", "north west")
    s += lab(0, -1.35, "$R = \\dfrac{4{,}4}{0{,}020} = 220\\ \\Omega$", "legV", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_ohm"] = c_ohm()


# ====================================================================== point de fonctionnement (cours, ex. 7)
def fonctionnement(f, E, k, P, imax_l, xmax=0.45, ymax=7, cor_p=True, rapports=None, titre_l="lampe", titre_g="pile"):
    kx, ky = 14.0, 0.6
    s = "\\begin{tikzpicture}\n" + graphe(xmax, ymax, kx, ky, 0.1, 1, dec(1), entier, "$I$ (A)", "$U$ (V)")
    s += courbe([(i / 100, f(i / 100)) for i in range(0, int(imax_l * 100) + 1)], kx, ky, "courbe")
    s += droite([(0, E), (xmax, E - k * xmax)], kx, ky, "courbe2")
    yl = f(imax_l)
    s += lab(imax_l * kx + 0.1, yl * ky, titre_l, "legN", "west")
    s += lab(xmax * kx + 0.1, (E - k * xmax) * ky, titre_g, "legV", "west")
    if rapports:
        for I in rapports:
            s += lecture_xy(I, f(I), kx, ky)
    if cor_p:
        s += lecture_xy(P[0], P[1], kx, ky)
        s += lab(P[0] * kx + 0.12, P[1] * ky - 0.12, "P", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_fonctionnement"] = fonctionnement(lampe_c, E_PILE_C, K_PILE_C, P_C, 0.29)


# ====================================================================== courbe d’étalonnage d’une thermistance (cours, ex. 8, ex. 12)
def etalonnage(R25B, tmax, rmax, kx, ky, pas_t, pas_r, table=None, modele=True, lire=None, fy=entier):
    s = "\\begin{tikzpicture}\n" + graphe(tmax, rmax, kx, ky, pas_t, pas_r, entier, fy, "$\\theta$ (°C)", "$R$ (k$\\Omega$)")
    if modele:
        s += courbe([(t, ctn(*R25B, t)) for t in range(0, tmax + 1)], kx, ky)
    if table:
        s += points(table, kx, ky)
    if lire:
        s += lecture_xy(lire[0], lire[1], kx, ky)
    return s + "\\end{tikzpicture}"


FIGURES["c_etalonnage"] = etalonnage(CTN_C, 60, 35, 0.1, 0.12, 10, 5,
                                     table=[(t, round(ctn(*CTN_C, t), 1)) for t in THETA_C], lire=(40, 5.3))


# ====================================================================== chaîne de mesure (cours, ex. 3, ex. 10, ex. 12)
def chaine(boites, notes=None, titre=""):
    s = "\\begin{tikzpicture}\n"
    for j, b in enumerate(boites):
        pos = "at (0,0)" if j == 0 else f"[below=0.42cm of b{j - 1}]"
        if j == 0:
            s += f"\\node[boite,text width=3.6cm] (b0) at (0,0) {{{b}}};\n"
        else:
            s += f"\\node[boite,text width=3.6cm,below=0.42cm of b{j - 1}] (b{j}) {{{b}}};\n"
            s += f"\\draw[fleche] (b{j - 1}.south) -- (b{j}.north);\n"
        if notes and notes[j]:
            s += f"\\node[legG,anchor=west] at ([xshift=0.3cm]b{j}.east) {{{notes[j]}}};\n"
    if titre:
        s += f"\\node[legN,anchor=south] at ([yshift=0.12cm]b0.north) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chaine"] = chaine(["grandeur physique", "capteur", "signal électrique", "microcontrôleur\\\\(programme)", "affichage ou action"],
                             ["ex. : la température", "ex. : une thermistance", "ex. : sa résistance", "il calcule et décide",
                              "ex. : afficher $21$ °C"])


# ====================================================================== exercice 1 : mesurer I et U
FIGURES["en1_circuit"] = mesure("L", ("1", "2"), "$L$", fleches=False)
FIGURES["ex1_cor"] = mesure("L", ("A", "V"), "$L$", notes=True, vals=("$0{,}18$ A", "$4{,}5$ V"), fleches=False)
FIGURES["ex1_cor2"] = mesure("L", ("A", "V"), "$L$", fleches=True, courant_partout=True,
                             note_bas="le courant sort par la borne $+$ du générateur")
FIGURES["ex1_cor3"] = mesure("L", ("A", "V"), "$L$", fleches=False, amp_bas=True, vals=("$0{,}18$ A", ""),
                             note_bas="")


# ====================================================================== exercice 2 : loi des nœuds
def noeuds2(vals=("$0{,}45$ A", "$0{,}20$ A", "?"), fl_N=False, fl_M=False, devissee=False):
    s = "\\begin{tikzpicture}\n"
    s += dip(0, -1.6, 0, 1.6, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.6, 2.6, 1.6, "A", "A", "otNavy") + ligne((2.6, 1.6), (4.6, 1.6)) + ligne((4.6, -1.6), (0, -1.6))
    s += dip(2.6, 1.6, 2.6, -0.1, "A", "A", "otNavy") + dip(4.6, 1.6, 4.6, -0.1, "A", "A", "otNavy")
    s += lab(2.6 + 0.33, 0.95, "A$_1$", "legN", "west") + lab(4.6 + 0.33, 0.95, "A$_2$", "legN", "west")
    s += dip(2.6, -0.1, 2.6, -1.6, "L", pointille=devissee) + dip(4.6, -0.1, 4.6, -1.6, "L")
    if devissee:
        s += lab(2.3, -0.85, "L$_1$\\\\dévissée", "legG", "east")
    else:
        s += lab(2.9, -0.85, "L$_1$", "leg", "west")
    s += lab(4.9, -0.85, "L$_2$", "leg", "west")
    s += noeud(2.6, 1.6, "N", "south") + noeud(2.6, -1.6, "M", "north")
    s += lab(1.3, 1.98, vals[0], "legO", "south")
    s += lab(2.6 + 0.33, 0.6, vals[1], "legO", "north west")
    s += lab(4.6 + 0.33, 0.6, vals[2], "legO", "north west")
    if fl_N:
        s += I_fl(2.05, 1.6, "d", "$I$", "south") + I_fl(2.6, 1.3, "b", "$I_1$", "west") + I_fl(3.6, 1.6, "d", "$I_2$", "north")
    if fl_M:
        s += I_fl(2.6, -1.28, "b", "$I_1$", "east") + I_fl(3.6, -1.6, "g", "$I_2$", "south") + I_fl(1.3, -1.6, "g", "$I$", "south")
    return s + "\\end{tikzpicture}"


FIGURES["en2_circuit"] = noeuds2()
FIGURES["ex2_cor"] = noeuds2(("$0{,}45$ A", "$0{,}20$ A", "$0{,}25$ A"), fl_N=True)
FIGURES["ex2_cor2"] = noeuds2(("$0{,}45$ A", "$0{,}20$ A", "$0{,}25$ A"), fl_M=True)
FIGURES["ex2_cor3"] = noeuds2(("$0{,}25$ A", "$0$ A", "$0{,}25$ A"), devissee=True)


# ====================================================================== exercice 3 : capteurs
FIGURES["en3_chaine"] = chaine(["grandeur physique : ?", "capteur : ?", "signal électrique", "microcontrôleur", "action : ?"],
                               titre="thermostat d’un radiateur")


def symboles():
    s = "\\begin{tikzpicture}\n"
    s += dip(0, 0, 1.8, 0, "CTN") + lab(0.9, -0.5, "thermistance (CTN)", "legN", "north")
    s += lab(0.9, -1.0, "$\\theta$ augmente :\\\\$R$ diminue", "legR", "north")
    s += dip(3.6, 0, 5.4, 0, "LDR") + lab(4.5, -0.5, "photorésistance", "legN", "north")
    s += lab(4.5, -1.0, "éclairement augmente :\\\\$R$ diminue", "legR", "north")
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = symboles()
FIGURES["ex3_cor2"] = chaine(["grandeur physique :\\\\la température", "capteur : une\\\\thermistance (CTN)", "signal électrique :\\\\sa résistance",
                              "microcontrôleur :\\\\compare à la consigne", "action : radiateur\\\\allumé ou éteint"],
                             titre="thermostat d’un radiateur")


# ====================================================================== exercice 4 : loi des mailles
def mailles4(vals=("$U_G = 9{,}0$ V", "$U_R = 3{,}6$ V", "$U_L = $ ?"), parcours=False, signes=False, derivation=False):
    s = "\\begin{tikzpicture}\n"
    s += dip(0, -1.4, 0, 1.4, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.4, 3.2, 1.4, "R") + lab(1.6, 1.22, "$R$", "leg", "north")
    s += dip(3.2, 1.4, 3.2, -1.4, "L") + lab(2.95, -0.45, "$L$", "leg", "east") + ligne((3.2, -1.4), (0, -1.4))
    s += I_fl(0.55, 1.4, "d", "$I$", "north")
    s += U_fl(0.5, -0.45, 0.5, 0.45, vals[0], 0.62, 0, "west")
    s += U_fl(2.05, 1.85, 1.15, 1.85, vals[1], 1.6, 1.93, "south")
    xl = 5.1 if derivation else 3.65
    if derivation:
        s += ligne((3.2, 0.9), (4.6, 0.9)) + dip(4.6, 0.9, 4.6, -0.9, "L") + ligne((4.6, -0.9), (3.2, -0.9))
        s += noeud(3.2, 0.9) + noeud(3.2, -0.9) + lab(4.35, -0.45, "$L'$", "leg", "east")
        s += U_fl(3.65, -0.45, 3.65, 0.45)
        s += U_fl(xl, -0.45, xl, 0.45, vals[2], xl + 0.12, 0, "west")
    else:
        s += U_fl(xl, -0.45, xl, 0.45, vals[2], xl + 0.12, 0, "west")
    if parcours:
        s += "\\draw[parcours] (1.84,0.62) arc (180:-150:0.36);\n"
        s += lab(-0.8, -1.75, "sens de parcours (vert) : $U_G - U_R - U_L = 0$", "legV", "north west")
    if signes:
        s += lab(0.6, 0.62, "$+$", "legV", "south west") + lab(1.6, 2.4, "$-$", "legV", "south")
        s += lab(xl + 0.12, 0.62, "$-$", "legV", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["en4_circuit"] = mailles4()
FIGURES["ex4_cor"] = mailles4(("$U_G = 9{,}0$ V", "$U_R = 3{,}6$ V", "$U_L = 5{,}4$ V"), parcours=True, signes=True)
FIGURES["ex4_cor2"] = mailles4(("$U_G = 9{,}0$ V", "$U_R = 4{,}2$ V", "$U_L = U_{L'} = 4{,}8$ V"), derivation=True)


# ====================================================================== exercice 5 : loi d’Ohm
FIGURES["en5_circuit"] = mesure("R", ("A", "V"), "$R = 470\\ \\Omega$", vals=("$7{,}0$ mA", "$3{,}3$ V"), fleches=True, nom_gauche=True)


def ohm5():
    kx, ky = 0.3, 0.42
    s = "\\begin{tikzpicture}\n" + graphe(20, 10, kx, ky, 5, 2, entier, entier, "$I$ (mA)", "$U$ (V)")
    s += droite([(0, 0), (20, 0.47 * 20)], kx, ky)
    for n, (i, u) in enumerate(((12, 0.47 * 12), (9.0 / 0.47, 9.0), (7.0, 3.3)), 1):
        s += pt(i * kx, u * ky, "violet!75!black", 0.075) + lab(i * kx - 0.12, u * ky + 0.1, f"{n}", "legP", "south east")
    s += lab(0, -0.85, "1 : $12$ mA, $5{,}6$ V ; 2 : $19$ mA, $9{,}0$ V ; 3 : $7{,}0$ mA, $3{,}3$ V", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex5_cor"] = ohm5()


# ====================================================================== exercice 6 : tracer une caractéristique
def carac6(droite_=False, triangle=False, lectures=False):
    kx, ky = 0.15, 0.65
    s = "\\begin{tikzpicture}\n" + graphe(40, 6.5, kx, ky, 5, 1, entier, entier, "$I$ (mA)", "$U$ (V)")
    if droite_:
        s += droite([(0, 0), (40, 6.0)], kx, ky)
    s += points(list(zip(I6, U6)), kx, ky)
    if triangle:
        s += f"\\draw[otGreenDark,line width=0.9pt] ({10 * kx:.3f},{1.5 * ky:.3f}) -- ({30 * kx:.3f},{1.5 * ky:.3f}) -- ({30 * kx:.3f},{4.5 * ky:.3f});\n"
        s += lab(0, -0.85, "$\\Delta I = 20$ mA ; $\\Delta U = 3{,}0$ V : $R = 150\\ \\Omega$", "legV", "north west")
    if lectures:
        s += lecture_xy(40, 6.0, kx, ky) + lecture_xy(30, 4.5, kx, ky)
        s += lab(0, -0.85, "$40$ mA $\\rightarrow$ $6{,}0$ V ; $4{,}5$ V $\\rightarrow$ $30$ mA", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en6_points"] = carac6()
FIGURES["ex6_cor"] = carac6(droite_=True, triangle=True)
FIGURES["ex6_cor2"] = carac6(droite_=True, lectures=True)


# ====================================================================== exercice 7 : lampe et point de fonctionnement
FIGURES["en7_courbes"] = fonctionnement(lampe_7, E_PILE_7, K_PILE_7, P_7, 0.34, cor_p=False)
FIGURES["ex7_cor"] = fonctionnement(lampe_7, E_PILE_7, K_PILE_7, P_7, 0.34, cor_p=False, rapports=(0.10, 0.30))
FIGURES["ex7_cor2"] = fonctionnement(lampe_7, E_PILE_7, K_PILE_7, P_7, 0.34, cor_p=True)


def reconnaitre7():
    s = fonctionnement(lampe_7, E_PILE_7, K_PILE_7, P_7, 0.34, cor_p=False).replace("\\end{tikzpicture}", "")
    s += "\\draw[violet!75!black,line width=1.0pt,fill=violet!75!black] (0,0) circle (0.085);\n"
    s += f"\\draw[violet!75!black,line width=1.0pt,fill=violet!75!black] (0,{E_PILE_7 * 0.6:.3f}) circle (0.085);\n"
    s += lab(0, -0.85, "courbe bleue : $U = 0$ pour $I = 0$, c’est la lampe", "legN", "north west")
    s += lab(0, -1.3, "droite verte : $U = 6{,}0$ V pour $I = 0$, c’est la pile", "legV", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor1"] = reconnaitre7()


def rapports9():
    kx, ky = 1.2, 0.05
    s = "\\begin{tikzpicture}\n" + graphe(4, 80, kx, ky, 1, 10, entier, entier, "mesure n°", "$\\dfrac{U}{I}$ ($\\Omega$)")
    rs = [u / i for i, u in zip(I9, U9)]
    rm = sum(rs) / len(rs)
    s += f"\\draw[lecture] (0,{rm * ky:.3f}) -- ({4.3 * kx:.3f},{rm * ky:.3f});\n"
    s += points([(k + 1, r) for k, r in enumerate(rs)], kx, ky)
    s += lab(0, -0.85, f"moyenne : $R_m \\approx {fr(rm)}\\ \\Omega$, affichée $68$", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor1"] = rapports9()


# ====================================================================== exercice 8 : étalonner une thermistance
T8 = list(zip(THETA_C, R8_TABLE))
FIGURES["en8_points"] = etalonnage(CTN8, 60, 15, 0.1, 0.28, 10, 2, table=T8, modele=False)
FIGURES["ex8_cor"] = etalonnage(CTN8, 60, 15, 0.1, 0.28, 10, 2, table=T8)
FIGURES["ex8_cor2"] = etalonnage(CTN8, 60, 15, 0.1, 0.28, 10, 2, table=T8, lire=(25, 4.7))


# ====================================================================== exercice 9 : nuage de points et modèle
def nuage9(modele=False):
    kx, ky = 25.0, 0.23
    s = "\\begin{tikzpicture}\n" + graphe(0.25, 18, kx, ky, 0.05, 2, dec(2), entier, "$I$ (A)", "$U$ (V)")
    if modele:
        s += droite([(0, 0), (0.25, 68 * 0.25)], kx, ky)
        s += lab(0, -0.85, "modèle : $U = 68 \\times I$", "legN", "north west")
    s += points(list(zip(I9, U9)), kx, ky)
    return s + "\\end{tikzpicture}"


FIGURES["en9_nuage"] = nuage9()
FIGURES["ex9_cor"] = nuage9(modele=True)


# ====================================================================== exercice 10 : photorésistance et éclairage automatique
def ldr10(modele=False, lire=False):
    kx, ky = 0.03, 0.06
    s = "\\begin{tikzpicture}\n" + graphe(200, 70, kx, ky, 50, 10, entier, entier, "$E$ (lux)", "$R$ (k$\\Omega$)")
    if modele:
        s += courbe([(e, ldr(e)) for e in [5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 65, 80, 100, 130, 160, 200]], kx, ky)
    s += points(list(zip(E10, R10_TABLE)), kx, ky)
    if lire:
        s += lecture_xy(20, ldr(20), kx, ky)
        s += lab(0, -0.85, "$20$ lux $\\rightarrow$ $R \\approx 25$ k$\\Omega$", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en10_courbe"] = ldr10()
FIGURES["ex10_cor"] = ldr10(modele=True, lire=True)
FIGURES["ex10_cor2"] = chaine(["grandeur physique :\\\\l’éclairement", "capteur :\\\\une photorésistance", "signal électrique :\\\\sa résistance $R$",
                               "microcontrôleur :\\\\$R > 25$ k$\\Omega$ ?", "action : allumer\\\\ou éteindre la lampe"],
                              titre="éclairage automatique")


# ====================================================================== exercice 11 : circuit à deux mailles
FIGURES["en11_circuit"] = deux_mailles(courants=False, ex11=True, val_A="$0{,}25$ A",
                                       legende=("$U_G = 12{,}0$ V ; $R_1 = 20\\ \\Omega$ ; $R_2 = 50\\ \\Omega$",))
FIGURES["ex11_cor"] = deux_mailles(courants=False, ex11=True, val_A="$0{,}25$ A", parcours=True,
                                   legende=("sens de parcours (vert) : $U_G - U_1 - U_L = 0$",
                                            "$U_1 = 5{,}0$ V ; $U_L = U_2 = 7{,}0$ V"))
FIGURES["ex11_cor2"] = deux_mailles(tensions=False, ex11=True, val_A="$0{,}25$ A",
                                    legende=("nœud N : $I = I_L + I_2$",
                                             "$0{,}25$ A $= 0{,}11$ A $+ 0{,}14$ A"))
FIGURES["ex11_cor3"] = deux_mailles(ex11=True, lampe_retiree=True, val_A="$0{,}17$ A",
                                    legende=("$I = 0{,}17$ A ; $U_1 = 3{,}4$ V ; $U_2 = 8{,}6$ V",))


# ====================================================================== exercice 12 : thermomètre de serre
FIGURES["en12_montage"] = mesure("CTN", ("A", "V"), "CTN", vals=("$0{,}60$ mA", "$2{,}4$ V"), fleches=True, nom_gauche=True)
T12 = [(t, round(ctn(*CTN12, t), 2)) for t in range(0, 45, 5)]
FIGURES["en12_courbe"] = etalonnage(CTN12, 40, 8, 0.15, 0.5, 5, 1, table=T12)
FIGURES["ex12_cor"] = etalonnage(CTN12, 40, 8, 0.15, 0.5, 5, 1, table=T12, lire=(12, ctn(*CTN12, 12)))
FIGURES["ex12_cor3"] = etalonnage(CTN12, 40, 8, 0.15, 0.5, 5, 1, table=T12, lire=(25, ctn(*CTN12, 25)))
FIGURES["ex12_cor2"] = chaine(["température :\\\\$\\theta \\approx 12$ °C", "consigne :\\\\$15$ °C", "$12$ °C $<$ $15$ °C",
                               "chauffage allumé"], titre="décision du microcontrôleur")


# ====================================================================== reprise du 27/11 (audit) : nuage de points tracé par Python
I_NUAGE = [0.010, 0.020, 0.030, 0.040]
U_NUAGE = [2.3, 4.4, 6.5, 8.8]
M_NUAGE = sum(u / i for i, u in zip(I_NUAGE, U_NUAGE)) / len(I_NUAGE)


def nuage():
    """Cours III.4 : nuage de points (I ; U) et droite du modèle U = 222 × I, tels que les trace le programme."""
    kx, ky = 6.0 / 0.05, 3.6 / 12
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle ({0.05 * kx:.2f},{12 * ky:.2f});\n"
    for k in range(6):
        x = 0.01 * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({x * kx:.2f},0) -- ({x * kx:.2f},-0.07);\n\\node[leg,anchor=north] at ({x * kx:.2f},-0.14) {{${fr(x, 2)}$}};\n"
    for u in range(0, 13, 4):
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{u * ky:.2f}) -- (-0.07,{u * ky:.2f});\n\\node[leg,anchor=east] at (-0.14,{u * ky:.2f}) {{${u}$}};\n"
    s += f"\\node[leg,anchor=north] at ({0.025 * kx:.2f},-0.5) {{$I$ (A)}};\n\\node[leg,anchor=south west] at (0,{12 * ky + 0.05:.2f}) {{$U$ (V)}};\n"
    s += f"\\draw[otOrange!85!black,line width=1.0pt] (0,0) -- ({0.05 * kx:.2f},{M_NUAGE * 0.05 * ky:.3f});\n"
    for i, u in zip(I_NUAGE, U_NUAGE):
        s += f"\\fill[otNavy] ({i * kx:.3f},{u * ky:.3f}) circle (0.07);\n"
    s += f"\\node[legO,anchor=north west] at ({0.022 * kx:.2f},{1.8 * ky:.2f}) {{modèle : $U = 222 \\times I$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_nuage"] = nuage()
