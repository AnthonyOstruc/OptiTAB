# -*- coding: utf-8 -*-
"""Figures de la notion « Lumière : ondes et photons » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Échelle des ondes électromagnétiques logarithmique et calculée, spectres dessinés raie par raie à leur longueur d'onde
exacte (couleur calculée à partir de λ), diagrammes d'énergie à l'échelle (interruption d'axe signalée quand il y en a).
"""
from math import log10, sin, pi

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.1pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  niveau/.style={otInk,line width=1.1pt},
  photon/.style={decorate,decoration={snake,amplitude=0.9mm,segment length=2.4mm,post length=2.2mm},
    line width=0.9pt,-{Stealth[length=2.2mm,width=1.8mm]}},
}
"""

FIGURES = {}
H, C, E = 6.63e-34, 3.00e8, 1.60e-19


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    """Nombre à la française (virgule décimale)."""
    return f"{x:.{nd}f}".replace(".", "{,}")


def fr3(x):
    """Trois chiffres significatifs, virgule décimale (−13,6 ; −3,40 ; −0,850)."""
    from math import floor, log10 as lg
    nd = max(0, 2 - int(floor(lg(abs(x)))))
    return fr(x, nd)


def lam_rgb(l):
    """Couleur approchée d'une radiation monochromatique de longueur d'onde l (nm)."""
    if l < 440:
        r, g, b = (440 - l) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, (510 - l) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, (645 - l) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 1.0
    if l > 700:
        f = 0.35 + 0.65 * (780 - l) / 80
    elif l < 420:
        f = 0.35 + 0.65 * (l - 380) / 40
    return tuple(max(0, min(255, round(255 * f * v))) for v in (r, g, b))


_ncoul = [0]


def coul(l):
    """Définit une couleur TikZ pour la longueur d'onde l et renvoie (définition, nom)."""
    _ncoul[0] += 1
    nom = f"lam{_ncoul[0]}"
    r, g, b = lam_rgb(l)
    return f"\\definecolor{{{nom}}}{{RGB}}{{{r},{g},{b}}}\n", nom


# ====================================================================== bandes de spectre
def bande_continue(x0, y0, l0, l1, k, h=0.45, pas=2):
    s = ""
    l = l0
    while l < l1:
        d, n = coul(l + pas / 2)
        s += d + f"\\fill[{n}] ({x0 + (l - l0) * k:.4f},{y0}) rectangle ({x0 + (min(l + pas, l1) - l0) * k + 0.002:.4f},{y0 + h});\n"
        l += pas
    return s


def bande_emission(x0, y0, l0, l1, k, raies, h=0.45):
    s = f"\\fill[black] ({x0},{y0}) rectangle ({x0 + (l1 - l0) * k:.3f},{y0 + h});\n"
    for l in raies:
        d, n = coul(l)
        s += d + f"\\fill[{n}] ({x0 + (l - l0) * k - 0.022:.4f},{y0}) rectangle ({x0 + (l - l0) * k + 0.022:.4f},{y0 + h});\n"
    return s


def bande_absorption(x0, y0, l0, l1, k, raies, h=0.45):
    s = bande_continue(x0, y0, l0, l1, k, h)
    for l in raies:
        s += f"\\fill[black] ({x0 + (l - l0) * k - 0.02:.4f},{y0}) rectangle ({x0 + (l - l0) * k + 0.02:.4f},{y0 + h});\n"
    return s


def graduations(x0, y0, l0, l1, k, pas=50, etiq=100, titre="$\\lambda$ (nm)"):
    s = f"\\draw[otInk!70,line width=0.5pt] ({x0},{y0}) -- ({x0 + (l1 - l0) * k:.3f},{y0});\n"
    l = l0 + (-l0) % pas
    while l <= l1 + 1e-9:
        x = x0 + (l - l0) * k
        grand = l % etiq == 0
        s += f"\\draw[otInk!70,line width=0.5pt] ({x:.3f},{y0}) -- ({x:.3f},{y0 - (0.12 if grand else 0.07)});\n"
        if grand:
            s += f"\\node[leg,anchor=north] at ({x:.3f},{y0 - 0.12}) {{{l}}};\n"
        l += pas
    s += f"\\node[legG,anchor=north west] at ({x0 + (l1 - l0) * k + 0.38:.3f},{y0 - 0.12}) {{{titre}}};\n"
    return s


# ====================================================================== échelle des ondes électromagnétiques
KL = 0.55          # cm par décade
L_MIN = -12        # log10 de λ (m) au bord gauche
L_MAX = 2
DOM = [(-12, -11, "$\\gamma$"), (-11, -8, "X"), (-8, log10(4e-7), "UV"), (log10(8e-7), -3, "IR"), (-3, 0, "micro-\\\\ondes"),
       (0, 2, "radio")]


def xl(lg):
    return (lg - L_MIN) * KL


def echelle_em(lettres=None, zoom=True, ticks=True):
    s = "\\begin{tikzpicture}\n"
    for i, (a, b, nom) in enumerate(DOM):
        s += f"\\fill[otNavy!{10 if i % 2 == 0 else 22}] ({xl(a):.3f},0) rectangle ({xl(b):.3f},0.45);\n"
    # tranche visible : arc-en-ciel
    a, b = log10(4e-7), log10(8e-7)
    nb = 12
    for j in range(nb):
        d, n = coul(400 + 400 * (j + 0.5) / nb * 0.88)
        s += d + f"\\fill[{n}] ({xl(a) + (xl(b) - xl(a)) * j / nb:.4f},0) rectangle ({xl(a) + (xl(b) - xl(a)) * (j + 1) / nb + 0.002:.4f},0.45);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({xl(L_MAX):.3f},0.45);\n"
    for a, b, nom in DOM:
        s += f"\\node[leg,anchor=north] at ({(xl(a) + xl(b)) / 2:.3f},-0.05) {{{nom}}};\n"
    xv = (xl(log10(4e-7)) + xl(log10(8e-7))) / 2
    s += f"\\draw[otInk!70,line width=0.5pt] ({xv:.3f},0) -- ({xv:.3f},-0.62);\n\\node[leg,anchor=north] at ({xv:.3f},-0.62) {{visible}};\n"
    if ticks:
        for lg in range(L_MIN, L_MAX + 1, 3):
            s += f"\\draw[otInk!70,line width=0.5pt] ({xl(lg):.3f},0.45) -- ({xl(lg):.3f},0.57);\n"
            txt = "$1$" if lg == 0 else f"$10^{{{lg}}}$"
            s += f"\\node[leg,anchor=south] at ({xl(lg):.3f},0.57) {{{txt}}};\n"
        s += f"\\node[legG,anchor=south west] at ({xl(L_MAX) + 0.05:.3f},0.5) {{$\\lambda$ (m)}};\n"
    if lettres:
        for nom, lam, haut, anc in lettres:
            x = xl(log10(lam))
            s += f"\\fill[otInk] ({x:.3f},0.45) circle (0.045);\n\\draw[otInk,line width=0.5pt] ({x:.3f},0.45) -- ({x:.3f},{0.45 + haut:.2f});\n"
            s += f"\\node[leg,anchor={anc}] at ({x:.3f},{0.45 + haut:.2f}) {{{nom}}};\n"
        s += f"\\node[legG,anchor=south west] at ({xl(L_MAX) + 0.05:.3f},0.5) {{$\\lambda$ croît}};\n"
    y = -1.25
    if zoom:
        k = 6.0 / 400
        x0 = xv - 3.0
        yb = y - 0.3          # haut de la bande agrandie du visible
        s += (f"\\draw[otInk!50,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({xv - 0.12:.3f},-1.05) -- ({x0:.3f},{yb:.3f}) "
              f"({xv + 0.12:.3f},-1.05) -- ({x0 + 6.0:.3f},{yb:.3f});\n")
        s += bande_continue(x0, yb - 0.45, 400, 800, k)
        s += f"\\draw[otInk!60,line width=0.5pt] ({x0:.3f},{yb - 0.45:.3f}) rectangle ({x0 + 6.0:.3f},{yb:.3f});\n"
        s += graduations(x0, yb - 0.45, 400, 800, k, pas=50, etiq=100)
        y = yb - 1.3
    # sens des grandeurs
    s += f"\\draw[vec,otInk!70] (0.3,{y - 0.05}) -- ({xl(L_MAX) - 0.3:.3f},{y - 0.05});\n"
    s += f"\\node[leg,anchor=north] at ({xl(L_MAX) / 2:.3f},{y - 0.1}) {{longueur d'onde $\\lambda$ croissante}};\n"
    s += f"\\draw[vec,otOrange] ({xl(L_MAX) - 0.3:.3f},{y - 0.75}) -- (0.3,{y - 0.75});\n"
    s += f"\\node[legO,anchor=north] at ({xl(L_MAX) / 2:.3f},{y - 0.8}) {{énergie des photons croissante}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_spectre_em"] = echelle_em()
FIGURES["en1_domaines"] = echelle_em(zoom=False)
LET1 = [("A", 1.0e-10, 0.35, "south"), ("B", 254e-9, 0.35, "south east"), ("C", 532e-9, 0.85, "south"),
        ("D", 940e-9, 0.35, "south west"), ("E", 3.00e8 / 2.45e9, 0.35, "south"), ("F", 3.00e8 / 100e6, 0.35, "south")]
FIGURES["ex1_cor"] = echelle_em(lettres=LET1, zoom=False, ticks=False)


# ====================================================================== diagrammes d'énergie
def diagramme(niveaux, k, larg=3.2, gauche=True, droite=None, coupure=None, x0=0.0):
    """niveaux : liste (énergie en eV, étiquette gauche, étiquette droite, style).  k : cm par eV.
    coupure : (E_haut_bas, decalage) pour interrompre l'axe vertical sous le niveau E_haut_bas."""
    s = ""
    for en, eg, ed, st in niveaux:
        y = y_niv(en, k, coupure)
        s += f"\\draw[niveau,{st}] ({x0},{y:.3f}) -- ({x0 + larg},{y:.3f});\n"
        if eg:
            s += f"\\node[leg,anchor=east] at ({x0 - 0.08},{y:.3f}) {{{eg}}};\n"
        if ed:
            s += f"\\node[leg,anchor=west] at ({x0 + larg + 0.08},{y:.3f}) {{{ed}}};\n"
    return s


def y_niv(en, k, coupure=None):
    if coupure and en < coupure[0] - 1e-9:
        return coupure[0] * k - coupure[1]
    return en * k


def fleche_niv(x, e1, e2, k, couleur="otInk", coupure=None, epaisseur="1.1pt"):
    y1, y2 = y_niv(e1, k, coupure), y_niv(e2, k, coupure)
    return f"\\draw[{couleur},line width={epaisseur},-{{Stealth[length=2.4mm,width=1.9mm]}}] ({x:.3f},{y1:.3f}) -- ({x:.3f},{y2:.3f});\n"


def coupure_axe(x, y):
    """Petit double trait oblique signalant une interruption de l'échelle verticale."""
    return (f"\\fill[white] ({x - 0.16},{y - 0.07}) rectangle ({x + 0.16},{y + 0.07});\n"
            f"\\draw[otInk!70,line width=0.6pt] ({x - 0.14},{y - 0.1}) -- ({x + 0.14},{y - 0.02}) ({x - 0.14},{y + 0.02}) -- ({x + 0.14},{y + 0.1});\n")


def axe_energie(x, ybas, yhaut, coupure_y=None):
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] ({x},{ybas:.3f}) -- ({x},{yhaut:.3f});\n"
    s += f"\\node[leg,anchor=south] at ({x},{yhaut:.3f}) {{$E$ (eV)}};\n"
    if coupure_y is not None:
        s += coupure_axe(x, coupure_y)
    return s


def niveaux_principe():
    """Cours : absorption (à gauche) et émission (à droite) entre deux niveaux d'un atome."""
    s = "\\begin{tikzpicture}\n"
    for x0, titre in ((0.0, "absorption"), (4.3, "émission")):
        s += f"\\node[legN,anchor=south] at ({x0 + 1.2},2.6) {{{titre}}};\n"
        for y, nom in ((0.0, "$E_1$"), (1.7, "$E_2$"), (2.45, "$E_3$")):
            s += f"\\draw[niveau] ({x0},{y}) -- ({x0 + 2.4},{y});\n\\node[leg,anchor=east] at ({x0 - 0.05},{y}) {{{nom}}};\n"
    # absorption : photon incident (entre E1 et E2), montée E1 -> E2
    s += "\\draw[vec,otInk] (1.6,0.03) -- (1.6,1.67);\n"
    s += "\\draw[photon,otOrange] (-0.25,0.85) -- (1.45,0.85);\n"
    s += "\\node[legO,anchor=north] at (1.2,-0.2) {photon absorbé :\\\\$h\\nu = E_2 - E_1$};\n"
    # émission : descente E2 -> E1, photon émis
    s += "\\draw[vec,otInk] (5.1,1.67) -- (5.1,0.03);\n"
    s += "\\draw[photon,otOrange] (5.25,0.85) -- (7.0,0.85);\n"
    s += "\\node[legO,anchor=north] at (5.5,-0.2) {photon émis :\\\\$h\\nu = E_2 - E_1$};\n"
    s += ("\\node[legG,anchor=north west,align=left] at (-0.5,-1.25) "
          "{flèche droite : l'atome change de niveau ;\\\\flèche ondulée : photon absorbé ou émis};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_niveaux"] = niveaux_principe()


# ====================================================================== spectres de raies de l'hydrogène (cours)
RAIES_H = [410.2, 434.0, 486.1, 656.3]


def spectres_h():
    k, l0, l1 = 0.018, 400, 700
    s = "\\begin{tikzpicture}\n"
    rangs = [("spectre\\\\continu", bande_continue(0, 0, l0, l1, k)),
             ("émission\\\\(hydrogène)", bande_emission(0, -1.1, l0, l1, k, RAIES_H)),
             ("absorption\\\\(hydrogène)", bande_absorption(0, -2.2, l0, l1, k, RAIES_H))]
    for i, (nom, corps) in enumerate(rangs):
        y = -1.1 * i
        s += corps + f"\\draw[otInk!60,line width=0.5pt] (0,{y}) rectangle ({(l1 - l0) * k},{y + 0.45});\n"
        s += f"\\node[leg,anchor=east] at (-0.4,{y + 0.225:.3f}) {{{nom}}};\n"
    s += graduations(0, -2.2, l0, l1, k, pas=50, etiq=100)
    s += "\\node[legG,anchor=north west] at (-0.1,-3.05) {mêmes longueurs d'onde : 410, 434, 486 et 656 nm};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_raies"] = spectres_h()


# ====================================================================== diagramme de l'hydrogène (cours, ex9, ex10)
EH = {n: -13.6 / n ** 2 for n in range(1, 7)}
KH = 1.4
COUP_H = (-3.40, 1.3)   # sous le niveau n = 2, l'axe est interrompu


MESURE_H = {3: 656, 4: 486, 5: 434, 6: 410}


def arrondi(x):
    """Arrondi à l'unité, demi vers le haut (convention des calculs à la main)."""
    return int(x + 0.5 + 1e-9)


def hydrogene(balmer=(3, 4, 5), valeurs=True, n_max=5, lambdas="mesure", inconnu=False):
    s = "\\begin{tikzpicture}\n"
    niv = []
    for n in range(1, n_max + 1):
        eg = "$E_{%d} = ?$" % n if inconnu else f"${fr3(EH[n])}$"
        niv.append((EH[n], eg, f"$n = {n}$", ""))
    niv.append((0.0, "$0$", "$n = \\infty$", "dash pattern=on 3pt off 2pt"))
    s += diagramme(niv, KH, larg=3.4, coupure=COUP_H, x0=0.0)
    yb = y_niv(EH[1], KH, COUP_H)
    s += axe_energie(-1.75 if not inconnu else -1.85, yb - 0.2, 0.55, coupure_y=(y_niv(EH[2], KH, COUP_H) + yb) / 2)
    for i, n in enumerate(balmer):
        x = 0.8 + 0.85 * i
        lam = H * C / ((EH[n] - EH[2]) * E) * 1e9
        d, nm = coul(lam)
        s += d + fleche_niv(x, EH[n], EH[2], KH, couleur=nm, coupure=COUP_H, epaisseur="1.4pt")
        if lambdas:
            val = MESURE_H[n] if lambdas == "mesure" else arrondi(lam)
            s += f"\\node[leg,anchor=north] at ({x:.2f},{y_niv(EH[2], KH, COUP_H) - 0.08:.3f}) {{{val}\\\\nm}};\n"
    if lambdas and balmer:
        quoi = "mesurées" if lambdas == "mesure" else "calculées"
        s += (f"\\node[legG,anchor=north west,align=left] at (-1.9,{yb - 0.5:.3f}) {{flèches : retour au niveau 2 (série de Balmer),\\\\"
              f"longueurs d'onde {quoi} ; axe interrompu sous $n = 2$}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_hydrogene"] = hydrogene()


# ====================================================================== exercice 2 : deux lasers
def lasers(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 6.0 / (3 * 650)
    for y, lam, nom, coulr in ((0.0, 650, "laser rouge", "cR"), (-1.5, 532, "laser vert", "cV")):
        d, nm = coul(lam)
        s += d
        L = 3 * 650 * k
        s += f"\\draw[{nm},line width=1.2pt,domain=0:{L:.3f},samples=220,smooth] plot (\\x,{{{y}+0.32*sin(360*\\x/{lam * k:.4f})}});\n"
        s += f"\\draw[otInk!40,line width=0.4pt] (0,{y}) -- ({L:.3f},{y});\n"
        # cote d'une longueur d'onde entre deux crêtes
        xc = lam * k / 4
        s += f"\\draw[cote] ({xc:.3f},{y + 0.5}) -- ({xc + lam * k:.3f},{y + 0.5});\n"
        s += f"\\draw[otInk!50,line width=0.4pt] ({xc:.3f},{y + 0.36}) -- ({xc:.3f},{y + 0.58}) ({xc + lam * k:.3f},{y + 0.36}) -- ({xc + lam * k:.3f},{y + 0.58});\n"
        s += f"\\node[leg,anchor=south] at ({xc + lam * k / 2:.3f},{y + 0.52}) {{$\\lambda = {lam}$ nm}};\n"
        s += f"\\node[leg,anchor=west] at ({L + 0.15:.3f},{y + (0.12 if cor else 0)}) {{{nom}}};\n"
        if cor:
            ej = H * C / (lam * 1e-9)
            s += f"\\node[legO,anchor=west] at ({L + 0.15:.3f},{y - 0.32}) {{photon : ${fr(ej / E)}$ eV}};\n"
    s += "\\node[legG,anchor=north west] at (0,-2.0) {les deux ondes sont dessinées à la même échelle};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_lasers"] = lasers()
FIGURES["ex2_cor"] = lasers(cor=True)


# ====================================================================== exercice 3 : atome fictif
N3 = [(-10.0, "$-10{,}0$", "$E_1$ (fondamental)"), (-6.0, "$-6{,}0$", "$E_2$"), (-4.0, "$-4{,}0$", "$E_3$")]
K3 = 0.42


def atome3(cor=False):
    s = "\\begin{tikzpicture}\n"
    niv = [(e, g, d, "") for e, g, d in N3] + [(0.0, "$0$", "ionisation", "dash pattern=on 3pt off 2pt")]
    s += diagramme(niv, K3, larg=4.3)
    s += axe_energie(-1.05, -10.0 * K3 - 0.2, 0.5)
    if cor:
        for x, e1, e2 in ((0.6, -4.0, -6.0), (1.9, -4.0, -10.0), (3.1, -6.0, -10.0)):
            s += fleche_niv(x, e1, e2, K3, couleur="otOrange")
            s += f"\\node[legO,anchor=west] at ({x + 0.08},{(e1 + e2) / 2 * K3:.3f}) {{${fr(e1 - e2, 1)}$ eV}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_diagramme"] = atome3()
FIGURES["ex3_cor"] = atome3(cor=True)


# ====================================================================== exercice 4 : sodium
N4 = [(-5.14, "$-5{,}14$", "$E_1$ (fondamental)"), (-3.03, "$-3{,}03$", "$E_2$"), (-1.94, "$-1{,}94$", "$E_3$")]
K4 = 1.0


def sodium(cor=False):
    s = "\\begin{tikzpicture}\n"
    niv = [(e, g, d, "") for e, g, d in N4] + [(0.0, "$0$", "ionisation", "dash pattern=on 3pt off 2pt")]
    s += diagramme(niv, K4, larg=3.6)
    s += axe_energie(-1.05, -5.14 * K4 - 0.2, 0.5)
    if cor:
        d, nm = coul(589)
        s += d + fleche_niv(1.0, -3.03, -5.14, K4, couleur=nm, epaisseur="1.5pt")
        s += f"\\node[leg,anchor=west] at (1.1,{(-3.03 - 5.14) / 2 * K4:.3f}) {{$2{{,}}11$ eV : $589$ nm}};\n"
        s += fleche_niv(2.4, -1.94, -3.03, K4, couleur="red!55!black", epaisseur="1.5pt")
        s += f"\\node[leg,anchor=west] at (2.5,{(-1.94 - 3.03) / 2 * K4:.3f}) {{$1{{,}}09$ eV : $1\\,140$ nm (IR)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_sodium"] = sodium()
FIGURES["ex4_cor"] = sodium(cor=True)


# ====================================================================== exercice 5 : spectres d'une étoile
RAIES_NA = [589.0, 589.6]
RAIES_ETOILE = [410.2, 434.0, 486.1, 527.0, 589.3, 656.3]


def etoile(cor=False):
    k, l0, l1 = 0.02, 400, 700
    s = "\\begin{tikzpicture}\n"
    rangs = [("hydrogène\\\\(émission)", bande_emission(0, 0, l0, l1, k, RAIES_H)),
             ("sodium\\\\(émission)", bande_emission(0, -1.1, l0, l1, k, RAIES_NA)),
             ("étoile\\\\(absorption)", bande_absorption(0, -2.2, l0, l1, k, RAIES_ETOILE))]
    for i, (nom, corps) in enumerate(rangs):
        y = -1.1 * i
        s += corps + f"\\draw[otInk!60,line width=0.5pt] (0,{y}) rectangle ({(l1 - l0) * k},{y + 0.45});\n"
        s += f"\\node[leg,anchor=east] at (-0.4,{y + 0.225:.3f}) {{{nom}}};\n"
    s += graduations(0, -2.2, l0, l1, k, pas=50, etiq=100)
    if cor:
        for l in RAIES_H:
            s += f"\\draw[otInk!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({(l - l0) * k:.3f},0) -- ({(l - l0) * k:.3f},-1.75);\n"
        s += f"\\draw[otInk!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({(589.3 - l0) * k:.3f},-1.1) -- ({(589.3 - l0) * k:.3f},-1.75);\n"
        for l, nom in ((410.2, "H"), (434.0, "H"), (486.1, "H"), (527.0, "?"), (589.3, "Na"), (656.3, "H")):
            s += f"\\node[legN,anchor=north] at ({(l - l0) * k:.3f},-2.92) {{{nom}}};\n"
        s += "\\node[legG,anchor=north west] at (-1.7,-3.35) {H : hydrogène ; Na : sodium ; ? : autre élément};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_spectres"] = etoile()
FIGURES["ex5_cor"] = etoile(cor=True)


# ====================================================================== exercice 6 : flux de photons
def flux(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,rounded corners=2pt] (0,-0.3) rectangle (1.6,0.3);\n"
    s += "\\node[leg,anchor=north] at (0.8,-0.35) {laser vert};\n"
    d, nm = coul(532)
    s += d + f"\\draw[{nm},line width=2.2pt,opacity=0.35] (1.6,0) -- (7.0,0);\n"
    for i in range(9):
        x = 2.0 + 0.6 * i
        s += f"\\fill[{nm}] ({x:.2f},0) circle (0.075);\n"
    s += "\\draw[otInk!60,line width=0.5pt] (3.22,0.08) -- (3.5,0.45);\n"
    s += "\\node[leg,anchor=south] at (3.5,0.45) {un photon (très agrandi)};\n"
    s += "\\node[leg,anchor=north west,align=left] at (1.9,-0.35) {$\\lambda = 532$ nm ; puissance $P = 1{,}0$ mW};\n"
    if cor:
        s += "\\node[legO,anchor=north west,align=left] at (1.9,-0.85) {chaque photon : $3{,}74 \\times 10^{-19}$ J\\\\$N \\approx 2{,}7 \\times 10^{15}$ photons par seconde};\n"
    s += (f"\\node[legG,anchor=north west,align=left] at (0,{-1.95 if cor else -1.0}) "
          "{schéma : en réalité, les photons sont\\\\beaucoup plus nombreux et plus serrés};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en6_photons"] = flux()
FIGURES["ex6_cor"] = flux(cor=True)


# ====================================================================== exercice 7 : absorption sélective par l'hydrogène
N7 = [(-13.6, "$-13{,}6$", "$E_1$"), (-3.40, "$-3{,}40$", "$E_2$"), (-1.51, "$-1{,}51$", "$E_3$")]
K7 = 0.3
PH7 = [("a", 10.2), ("b", 11.0), ("c", 12.09), ("d", 1.89)]


def absorption7(cor=False):
    s = "\\begin{tikzpicture}\n"
    x0 = 4.5
    niv = [(e, g, d, "") for e, g, d in N7] + [(0.0, "$0$", "ionisation", "dash pattern=on 3pt off 2pt")]
    s += diagramme(niv, K7, larg=2.6, x0=x0)
    s += axe_energie(x0 - 1.15, -13.6 * K7 - 0.2, 0.5)
    for i, (nom, en) in enumerate(PH7):
        y = -0.6 - 0.75 * i
        s += f"\\draw[photon,otOrange] (0.0,{y:.2f}) -- (1.25,{y:.2f});\n"
        s += f"\\node[leg,anchor=south west] at (-0.05,{y + 0.12:.2f}) {{photon {nom} : ${fr(en, 2 if en == 12.09 else (2 if en == 1.89 else 1))}$ eV}};\n"
        if cor:
            ok = en in (10.2, 12.09)
            s += f"\\node[{'legV' if ok else 'legR'},anchor=west] at (1.35,{y:.2f}) {{{'absorbé' if ok else 'non'}}};\n"
    if cor:
        s += fleche_niv(x0 + 0.8, -13.6, -3.40, K7, couleur="otGreenDark")
        s += f"\\node[legV,anchor=west] at ({x0 + 0.88},{(-13.6 - 3.40) / 2 * K7:.3f}) {{a}};\n"
        s += fleche_niv(x0 + 1.7, -13.6, -1.51, K7, couleur="otGreenDark")
        s += f"\\node[legV,anchor=west] at ({x0 + 1.78},{(-13.6 - 1.51) / 2 * K7 - 0.4:.3f}) {{c}};\n"
    s += "\\node[legG,anchor=north west] at (0,-4.45) {atome d'hydrogène dans son état fondamental};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_absorption"] = absorption7()
FIGURES["ex7_cor"] = absorption7(cor=True)


# ====================================================================== exercice 8 : lampe à vapeur de mercure
RAIES_HG = [254, 436, 546, 578]


def mercure(cor=False):
    k, l0, l1 = 0.014, 200, 700
    s = "\\begin{tikzpicture}\n"
    W = (l1 - l0) * k
    s += f"\\fill[black] (0,0) rectangle ({W:.3f},0.45);\n"
    for l in RAIES_HG:
        x = (l - l0) * k
        if l < 400:
            s += f"\\fill[white!55!black] ({x - 0.022:.4f},0) rectangle ({x + 0.022:.4f},0.45);\n"
        else:
            d, nm = coul(l)
            s += d + f"\\fill[{nm}] ({x - 0.022:.4f},0) rectangle ({x + 0.022:.4f},0.45);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({W:.3f},0.45);\n"
    # domaines UV / visible au-dessus
    xv = (400 - l0) * k
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0.62) -- ({xv - 0.04:.3f},0.62) ({xv + 0.04:.3f},0.62) -- ({W:.3f},0.62);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({xv - 0.04:.3f},0.55) -- ({xv - 0.04:.3f},0.69) ({xv + 0.04:.3f},0.55) -- ({xv + 0.04:.3f},0.69);\n"
    s += f"\\node[leg,anchor=south] at ({xv / 2:.3f},0.66) {{UV (invisible)}};\n"
    s += f"\\node[leg,anchor=south] at ({(xv + W) / 2:.3f},0.66) {{visible}};\n"
    s += graduations(0, 0, l0, l1, k, pas=50, etiq=100)
    if cor:
        for i, l in enumerate(RAIES_HG):
            x = (l - l0) * k
            en = H * C / (l * 1e-9) / E
            s += f"\\node[legO,anchor=north] at ({x:.3f},{-0.6 - 0.42 * (i % 2):.2f}) {{${fr(en)}$ eV}};\n"
    s += f"\\node[legG,anchor=north west] at (0,{-1.5 if cor else -0.65}) {{raie UV dessinée en gris : l'œil ne la voit pas}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_mercure"] = mercure()
FIGURES["ex8_cor"] = mercure(cor=True)


# ====================================================================== exercices 9 et 10 : hydrogène, série de Balmer
FIGURES["en9_hydrogene"] = hydrogene(balmer=(), inconnu=True, lambdas=None)
FIGURES["ex9_cor"] = hydrogene(balmer=(3, 4), lambdas="calcul")


def balmer_diag():
    """Énoncé 10 : partie haute du diagramme de l'hydrogène (n = 2 à 6), quatre transitions vers n = 2."""
    k = 1.4
    s = "\\begin{tikzpicture}\n"
    for n in range(2, 7):
        y = EH[n] * k
        s += f"\\draw[niveau] (0,{y:.3f}) -- (3.6,{y:.3f});\n"
        if n <= 4:
            s += f"\\node[leg,anchor=east] at (-0.08,{y:.3f}) {{${fr3(EH[n])}$}};\n\\node[leg,anchor=west] at (3.68,{y:.3f}) {{$n = {n}$}};\n"
    s += "\\draw[niveau,dash pattern=on 3pt off 2pt] (0,0) -- (3.6,0);\n\\node[leg,anchor=east] at (-0.08,0) {$0$};\n\\node[leg,anchor=west] at (3.68,0.08) {$n = \\infty$};\n"
    s += f"\\node[leg,anchor=west] at (3.68,{(EH[5] + EH[6]) / 2 * k - 0.05:.3f}) {{$n = 5$ et $6$}};\n"
    for i, n in enumerate(range(3, 7)):
        x = 0.6 + 0.8 * i
        s += f"\\draw[otInk,line width=1.2pt,-{{Stealth[length=2.4mm,width=1.9mm]}}] ({x:.2f},{EH[n] * k:.3f}) -- ({x:.2f},{EH[2] * k:.3f});\n"
    s += f"\\node[legG,anchor=north west] at (-1.3,{EH[2] * k - 0.3:.3f}) {{flèches : transitions de $n = 3$, $4$, $5$ et $6$ vers $n = 2$}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (-1.2,{EH[2] * k - 0.2:.3f}) -- (-1.2,0.5);\n\\node[leg,anchor=south] at (-1.2,0.5) {{$E$ (eV)}};\n"
    return s + "\\end{tikzpicture}"


def balmer_spectre():
    k, l0, l1 = 0.02, 400, 700
    s = "\\begin{tikzpicture}\n"
    calc = [H * C / ((EH[n] - EH[2]) * E) * 1e9 for n in range(3, 7)]
    s += bande_emission(0, 0, l0, l1, k, calc)
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({(l1 - l0) * k},0.45);\n"
    s += graduations(0, 0, l0, l1, k, pas=50, etiq=100)
    for n, lam in zip(range(3, 7), calc):
        x = (lam - l0) * k
        if n == 6:   # raie trop proche de celle à 435 nm : étiquette surélevée, reliée par un trait
            s += f"\\draw[otInk!60,line width=0.5pt] ({x:.3f},0.47) -- ({x:.3f},0.95);\n"
            s += f"\\node[leg,anchor=south east] at ({x + 0.03:.3f},0.95) {{${fr(lam, 1)}$}};\n"
        else:
            s += f"\\node[leg,anchor=south] at ({x:.3f},0.5) {{${fr(lam, 1)}$}};\n"
    s += "\\node[legG,anchor=north west] at (0,-0.65) {longueurs d'onde calculées par le programme (en nm)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_balmer"] = balmer_diag()
FIGURES["ex10_cor"] = balmer_spectre()


# ====================================================================== exercice 11 : spectre du Soleil
RAIES_SOLEIL = [("a", 396.8), ("b", 434.0), ("c", 486.1), ("d", 518.4), ("e", 589.3), ("f", 656.3)]
ELEM11 = {"a": "Ca", "b": "H", "c": "H", "d": "Mg", "e": "Na", "f": "H"}


def soleil(cor=False):
    k, l0, l1 = 0.02, 380, 700
    s = "\\begin{tikzpicture}\n"
    s += bande_absorption(0, 0, l0, l1, k, [l for _, l in RAIES_SOLEIL])
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({(l1 - l0) * k},0.45);\n"
    s += graduations(0, 0, l0, l1, k, pas=20, etiq=100)
    for nom, l in RAIES_SOLEIL:
        x = (l - l0) * k
        s += f"\\node[leg,anchor=south] at ({x:.3f},0.48) {{{nom}}};\n"
        if cor:
            s += f"\\node[legN,anchor=south] at ({x:.3f},0.9) {{{ELEM11[nom]}}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (0,-0.65) {spectre de la lumière du Soleil :\\\\raies sombres repérées par des lettres};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_soleil"] = soleil()
FIGURES["ex11_cor"] = soleil(cor=True)


# ====================================================================== exercice 12 : télémètre laser
DT12 = 0.40   # µs


def telemetre(cor=False):
    s = "\\begin{tikzpicture}\n"
    # montage vu de côté
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,rounded corners=2pt] (0,1.7) rectangle (1.1,2.3);\n\\node[leg,anchor=north] at (0.55,1.66) {télémètre};\n"
    s += "\\fill[otInk!25] (6.6,1.2) rectangle (6.85,2.8);\n\\draw[otInk!60,line width=0.4pt] (6.6,1.2) rectangle (6.85,2.8);\n\\node[leg,anchor=south] at (6.72,2.82) {mur};\n"
    s += "\\draw[vec,red!65!black] (1.1,2.12) -- (6.6,2.12);\n\\draw[vec,red!65!black,dash pattern=on 3pt off 2pt] (6.6,1.88) -- (1.1,1.88);\n"
    s += "\\node[leg,anchor=south] at (3.85,2.22) {impulsion émise (IR, $905$ nm)};\n\\node[leg,anchor=north] at (3.85,1.86) {écho};\n"
    s += "\\draw[cote] (1.1,1.12) -- (6.6,1.12);\n\\node[leg,fill=white,inner sep=1pt] at (3.85,1.12) {$d$};\n"
    # chronogramme
    k = 12.0
    y0 = -0.6
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,{y0}) -- (7.3,{y0});\n\\node[leg,anchor=north] at (7.2,{y0 - 0.12}) {{$t$ (µs)}};\n"
    for i in range(0, 6):
        t = i / 10
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},{y0}) -- ({t * k:.2f},{y0 - 0.08});\n"
        s += f"\\node[leg,anchor=north] at ({t * k:.2f},{y0 - 0.1}) {{${fr(t, 1)}$}};\n"
    s += f"\\draw[red!65!black,line width=1.1pt] (-0.3,{y0}) -- (-0.06,{y0}) -- (-0.06,{y0 + 1.0}) -- (0.06,{y0 + 1.0}) -- (0.06,{y0}) -- ({DT12 * k - 0.06:.2f},{y0}) -- ({DT12 * k - 0.06:.2f},{y0 + 0.3}) -- ({DT12 * k + 0.06:.2f},{y0 + 0.3}) -- ({DT12 * k + 0.06:.2f},{y0}) -- (6.9,{y0});\n"
    s += f"\\node[leg,anchor=west] at (0.15,{y0 + 0.85}) {{émis}};\n\\node[leg,anchor=south] at ({DT12 * k:.2f},{y0 + 0.32}) {{reçu}};\n"
    s += f"\\draw[cote] (0,{y0 + 1.25}) -- ({DT12 * k:.2f},{y0 + 1.25});\n\\node[leg,anchor=south] at ({DT12 * k / 2:.2f},{y0 + 1.27}) {{$\\Delta t$}};\n"
    if cor:
        s += f"\\node[legO,anchor=north west,align=left] at (0,{y0 - 0.6}) {{$\\Delta t = 0{{,}}40$ µs, donc $d = \\dfrac{{c \\, \\Delta t}}{{2}} = 60$ m}};\n"
    s += f"\\node[legG,anchor=north west,align=left] at (0,{y0 - (1.25 if cor else 0.6)}) {{chronogramme : intensité lumineuse reçue par le capteur\\\\(sans échelle verticale)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_telemetre"] = telemetre()
FIGURES["ex12_cor"] = telemetre(cor=True)
