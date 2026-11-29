# -*- coding: utf-8 -*-
"""Figures de la notion « Vers des entités plus stables » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Schémas de Lewis dessinés à partir de descriptions (même module que la Première, notion 483) ;
ions : cations en orange, anions en vert ; toutes les données (configurations, charges, énergies) sont
définies ici et relues par verif_502.py.
"""
from math import cos, sin, radians, hypot

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  petit/.style={leg,font=\otRegular\fontsize{8}{9.5}\selectfont},
  gros/.style={leg,font=\otRegular\fontsize{14}{16}\selectfont},
  atome/.style={font=\otRegular\fontsize{12.5}{14}\selectfont,text=otInk,inner sep=0pt},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
  boite/.style={draw=otNavy,line width=0.7pt,fill=otNavy!5,rounded corners=3pt,align=center,minimum width=3.0cm,minimum height=1.2cm,
               font=\otRegular\fontsize{9.5}{12}\selectfont},
}
"""

FIGURES = {}
TRAIT = "otInk,line width=0.9pt"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


# ====================================================================== données atomiques
SYMBOLES = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne",
            11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P", 16: "S", 17: "Cl", 18: "Ar"}
SOUS = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)]
COLONNES = ["1", "2", "13", "14", "15", "16", "17", "18"]
GAZ_NOBLES = [2, 10, 18]


def configuration(n_el):
    res, reste = [], n_el
    for nom, cap in SOUS:
        n = min(reste, cap)
        if n > 0:
            res.append((nom, n))
        reste -= n
    return res


def conf_tex(n_el):
    return "$" + "\\,".join(f"{nom}^{{{n}}}" for nom, n in configuration(n_el)) + "$"


def position(Z):
    if Z <= 2:
        return 1, (0 if Z == 1 else 7)
    if Z <= 10:
        return 2, Z - 3
    return 3, Z - 11


def valence(Z):
    conf = configuration(Z)
    nmax = max(int(nom[0]) for nom, _ in conf)
    return sum(n for nom, n in conf if int(nom[0]) == nmax)


def charge_ion(Z):
    """Charge (en e) de l'ion monoatomique obtenu en atteignant le gaz noble le plus proche (Z ≠ 4, 5, 6, 7, 14, 15)."""
    g = min(GAZ_NOBLES, key=lambda g_: abs(Z - g_))
    return Z - g


# ions monoatomiques usuels du tableau (Z <= 18)
IONS = {1: "H$^+$", 3: "Li$^+$", 11: "Na$^+$", 12: "Mg$^{2+}$", 13: "Al$^{3+}$", 8: "O$^{2-}$", 16: "S$^{2-}$",
        9: "F$^-$", 17: "Cl$^-$"}
CHARGES_IONS = {1: 1, 3: 1, 11: 1, 12: 2, 13: 3, 8: -2, 16: -2, 9: -1, 17: -1}


# ====================================================================== module de Lewis (repris de la notion 483)
def rayon(sym):
    return 0.27 if len(sym) > 1 else 0.2


def lewis(atomes, liaisons, dx=0.0, dy=0.0, titre=None, ytitre=None):
    """atomes : dict id -> dict(s=symbole, p=(x, y), d=[angles des doublets non liants], e=[angles d'électrons seuls]) ;
    liaisons : liste (a, b, ordre)."""
    s = ""
    P = {k: (v["p"][0] + dx, v["p"][1] + dy) for k, v in atomes.items()}
    for k, v in atomes.items():
        x, y = P[k]
        s += f"\\node[atome] at ({x:.3f},{y:.3f}) {{{v['s']}}};\n"
        R = rayon(v["s"]) + 0.08
        for a in v.get("d", []):
            cx, cy = x + R * cos(radians(a)), y + R * sin(radians(a))
            tx, ty = -sin(radians(a)) * 0.12, cos(radians(a)) * 0.12
            s += f"\\draw[{TRAIT}] ({cx - tx:.3f},{cy - ty:.3f}) -- ({cx + tx:.3f},{cy + ty:.3f});\n"
        for a in v.get("e", []):
            cx, cy = x + R * cos(radians(a)), y + R * sin(radians(a))
            s += f"\\fill[otInk] ({cx:.3f},{cy:.3f}) circle (0.045);\n"
    for a, b, n in liaisons:
        (xa, ya), (xb, yb) = P[a], P[b]
        L = hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        ra, rb = rayon(atomes[a]["s"]), rayon(atomes[b]["s"])
        x0, y0 = xa + ux * ra, ya + uy * ra
        x1, y1 = xb - ux * rb, yb - uy * rb
        nx, ny = -uy, ux
        for o in {1: [0], 2: [-0.055, 0.055], 3: [-0.08, 0, 0.08]}[n]:
            s += f"\\draw[{TRAIT}] ({x0 + nx * o:.3f},{y0 + ny * o:.3f}) -- ({x1 + nx * o:.3f},{y1 + ny * o:.3f});\n"
    if titre:
        xs = [p[0] for p in P.values()]
        ys = [p[1] for p in P.values()]
        yt = ytitre if ytitre is not None else min(ys) - 0.6
        s += f"\\node[legN,anchor=north] at ({(min(xs) + max(xs)) / 2:.3f},{yt:.3f}) {{{titre}}};\n"
    return s


A = lambda s, x, y, **k: dict(s=s, p=(x, y), **k)

M = {}
# cours
M["H2O"] = ({"o": A("O", 0, 0, d=[55, 125]), "h1": A("H", -0.72, -0.55), "h2": A("H", 0.72, -0.55)},
            [("o", "h1", 1), ("o", "h2", 1)])
M["CO2"] = ({"c": A("C", 0, 0), "o1": A("O", -0.95, 0, d=[90, 270]), "o2": A("O", 0.95, 0, d=[90, 270])},
            [("c", "o1", 2), ("c", "o2", 2)])
M["N2"] = ({"a": A("N", 0, 0, d=[180]), "b": A("N", 1.0, 0, d=[0])}, [("a", "b", 3)])
M["H2"] = ({"a": A("H", 0, 0), "b": A("H", 0.9, 0)}, [("a", "b", 1)])
# exercices
M["Cl2"] = ({"a": A("Cl", 0, 0, d=[90, 180, 270]), "b": A("Cl", 1.1, 0, d=[90, 0, 270])}, [("a", "b", 1)])
M["HCl"] = ({"a": A("H", 0, 0), "b": A("Cl", 1.0, 0, d=[90, 0, 270])}, [("a", "b", 1)])
M["NH3"] = ({"n": A("N", 0, 0, d=[90]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9)},
            [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1)])
M["H2S"] = ({"s": A("S", 0, 0, d=[55, 125]), "h1": A("H", -0.75, -0.55), "h2": A("H", 0.75, -0.55)},
            [("s", "h1", 1), ("s", "h2", 1)])
M["CCl4"] = ({"c": A("C", 0, 0), "a": A("Cl", -1.05, 0, d=[90, 180, 270]), "b": A("Cl", 1.05, 0, d=[90, 0, 270]),
              "u": A("Cl", 0, 1.05, d=[0, 90, 180]), "w": A("Cl", 0, -1.05, d=[0, 180, 270])},
             [("c", "a", 1), ("c", "b", 1), ("c", "u", 1), ("c", "w", 1)])
M["HCN"] = ({"h": A("H", -0.9, 0), "c": A("C", 0, 0), "n": A("N", 0.95, 0, d=[0])}, [("h", "c", 1), ("c", "n", 3)])
M["CH2O"] = ({"c": A("C", 0, 0), "o": A("O", 0, 0.95, d=[0, 180]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
             [("c", "o", 2), ("c", "h1", 1), ("c", "h2", 1)])
M["CH3OH"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9),
               "o": A("O", 0.95, 0, d=[90, 270]), "h4": A("H", 1.85, 0)},
              [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "o", 1), ("o", "h4", 1)])
M["CH4"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9), "h4": A("H", 0, 0.9)},
            [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "h4", 1)])


def doublets(nom):
    """(doublets liants, doublets non liants) d'une molécule décrite dans M."""
    at, li = M[nom]
    return sum(n for _, _, n in li), sum(len(v.get("d", [])) for v in at.values())


def electrons_autour(nom, cle):
    """Électrons « autour » d'un atome dans le schéma : 2 par doublet non liant et 2 par liaison (règle de l'octet / du duet)."""
    at, li = M[nom]
    return 2 * len(at[cle].get("d", [])) + 2 * sum(n for a, b, n in li if cle in (a, b))


# ====================================================================== cours : formation des ions
def flux(lignes):
    s = "\\begin{tikzpicture}\n"
    for k, (gauche, action, droite, note) in enumerate(lignes):
        y = -2.6 * k
        s += f"\\node[boite] at (1.5,{y:.2f}) {{{gauche}}};\n"
        s += f"\\draw[fl] (3.15,{y:.2f}) -- (5.2,{y:.2f});\n"
        s += f"\\node[legV,anchor=south] at (4.17,{y + 0.08:.2f}) {{{action}}};\n"
        s += f"\\node[boite,draw=otGreenDark,fill=green!6] at (6.85,{y:.2f}) {{{droite}}};\n"
        s += f"\\node[legG,anchor=north] at (6.85,{y - 0.78:.2f}) {{{note}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_ions"] = flux([
    (f"atome Mg\\\\($Z = 12$)\\\\{conf_tex(12)}", "perd\\\\$2$ électrons", f"ion Mg$^{{2+}}$\\\\$10$ électrons\\\\{conf_tex(10)}",
     "configuration du néon"),
    (f"atome O\\\\($Z = 8$)\\\\{conf_tex(8)}", "gagne\\\\$2$ électrons", f"ion O$^{{2-}}$\\\\$10$ électrons\\\\{conf_tex(10)}",
     "configuration du néon"),
])


# ====================================================================== tableau des éléments et des ions
def table(contenu_ions=IONS, surligne=(), couleur_surligne="otOrange!25", ions_visibles=True, ligne_charges=True,
          vert=()):
    c, h = 0.95, 1.05
    s = "\\begin{tikzpicture}\n"
    for Z in range(1, 19):
        p, j = position(Z)
        X, Y = j * c, -(p - 1) * h
        fill = couleur_surligne if Z in surligne else "white"
        s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({X:.2f},{Y:.2f}) rectangle ({X + c:.2f},{Y - h:.2f});\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{7.5}}{{9}}\\selectfont,anchor=north west] at ({X + 0.03:.2f},{Y - 0.02:.2f}) {{{Z}}};\n"
        s += f"\\node[leg] at ({X + c / 2:.2f},{Y - 0.45:.2f}) {{{SYMBOLES[Z]}}};\n"
        if ions_visibles and Z in contenu_ions:
            s += f"\\node[legV,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({X + c / 2:.2f},{Y - 0.82:.2f}) {{{contenu_ions[Z]}}};\n"
    for j, col in enumerate(COLONNES):
        s += f"\\node[legG,anchor=south] at ({j * c + c / 2:.2f},0.02) {{{col}}};\n"
    for p in (1, 2, 3):
        s += f"\\node[legG,anchor=east] at (-0.08,{-(p - 1) * h - h / 2:.2f}) {{{p}}};\n"
    s += "\\node[legG,anchor=east] at (-0.08,0.22) {colonne};\n"
    s += f"\\node[legG,rotate=90,anchor=south] at (-0.45,{-1.5 * h:.2f}) {{période}};\n"
    if ligne_charges:
        ch = ["$+e$", "$+2e$", "$+3e$", "—", "—", "$-2e$", "$-e$", "—"]
        for j, t in enumerate(ch):
            s += f"\\node[legV,anchor=north] at ({j * c + c / 2:.2f},{-3 * h - 0.08:.2f}) {{{t}}};\n"
        s += f"\\node[legV,anchor=east] at (-0.08,{-3 * h - 0.28:.2f}) {{charge}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_tableau_ions"] = table()


# ====================================================================== cours : schémas de Lewis
def lewis_cours():
    s = "\\begin{tikzpicture}\n"
    s += lewis(*M["H2O"], dx=2.4, dy=0, titre="eau $\\mathrm{H_2O}$", ytitre=-0.95)
    # repères : doublets non liants (en haut) et doublet liant (à droite)
    s += "\\draw[rappel] (2.22,0.32) -- (1.75,0.95);\n\\draw[rappel] (2.58,0.32) -- (3.05,0.95);\n"
    s += "\\node[legO,anchor=south] at (2.4,1.0) {doublets non liants};\n"
    s += "\\draw[rappel] (2.78,-0.3) -- (3.55,-0.05);\n\\node[legO,anchor=west] at (3.57,-0.05) {doublet liant};\n"
    s += lewis(*M["CO2"], dx=1.2, dy=-2.5, titre="dioxyde de carbone $\\mathrm{CO_2}$", ytitre=-3.15)
    s += lewis(*M["N2"], dx=4.4, dy=-2.5, titre="diazote $\\mathrm{N_2}$", ytitre=-3.15)
    return s + "\\end{tikzpicture}"


FIGURES["c_lewis"] = lewis_cours()


# ====================================================================== énergie de liaison
def energie(mol, e_ev, titre_bas, titre_haut, atomes_haut):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,3.4);\n"
    s += "\\node[legG,rotate=90,anchor=south] at (-0.05,1.7) {énergie};\n"
    s += "\\draw[otNavy,line width=1.1pt] (0.4,0.5) -- (4.6,0.5);\n\\draw[otNavy,line width=1.1pt] (0.4,2.7) -- (4.6,2.7);\n"
    at, li = M[mol]
    s += lewis(at, li, dx=1.9 - (max(v["p"][0] for v in at.values()) / 2), dy=0.95)
    s += f"\\node[legN,anchor=north] at (2.2,0.42) {{{titre_bas}}};\n"
    for k, a in enumerate(atomes_haut):
        s += lewis({"x": a}, [], dx=1.35 + 1.25 * k - a["p"][0], dy=3.05 - a["p"][1])
    s += f"\\node[legN,anchor=north] at (2.2,2.62) {{{titre_haut}}};\n"
    s += "\\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}] (4.25,0.55) -- (4.25,2.65);\n"
    s += f"\\node[legV,anchor=west,align=left] at (4.4,1.6) {{énergie de liaison :\\\\${str(e_ev).replace('.', '{,}')}$ eV}};\n"
    return s + "\\end{tikzpicture}"


E_HH = 4.5      # eV (cours)
FIGURES["c_energie"] = energie("H2", E_HH, "molécule $\\mathrm{H_2}$", "atomes H séparés",
                               [A("H", 0, 0, e=[0]), A("H", 0, 0, e=[180])])


# ====================================================================== exercice 1 : gaz nobles
def gaz_nobles(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\node[legN,anchor=south west] at (-0.1,0.15) {colonne 18 : les gaz nobles};\n"
    for k, Z in enumerate(GAZ_NOBLES):
        y = -1.0 * k
        s += f"\\filldraw[fill=otNavy!12,draw=otInk!55,line width=0.5pt] (0,{y:.2f}) rectangle (0.95,{y - 1.0:.2f});\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{7.5}}{{9}}\\selectfont,anchor=north west] at (0.03,{y - 0.02:.2f}) {{{Z}}};\n"
        s += f"\\node[leg] at (0.475,{y - 0.5:.2f}) {{{SYMBOLES[Z]}}};\n"
        if cor:
            regle = "duet" if Z == 2 else "octet"
            s += f"\\node[legV,anchor=west] at (1.15,{y - 0.5:.2f}) {{{conf_tex(Z)} : {regle}}};\n"
    if not cor:
        s += "\\node[leg,anchor=west,align=left] at (1.2,-1.5) {ne réagissent\\\\pratiquement avec\\\\aucune espèce};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_gaz_nobles"] = gaz_nobles()
FIGURES["ex1_cor"] = gaz_nobles(cor=True)


# ====================================================================== exercice 2 : charge des ions
Z2 = [3, 13, 9, 16]       # Li, Al, F, S
FIGURES["en2_tableau"] = table(surligne=Z2, ions_visibles=False, ligne_charges=False)
FIGURES["ex2_cor"] = table(contenu_ions={z: IONS[z] for z in Z2}, surligne=Z2, couleur_surligne="green!14", ligne_charges=False)


# ====================================================================== exercice 3 : composition d'ions
IONS3 = [("K", 19, 39, "+"), ("Ca", 20, 40, "2+"), ("Cl", 17, 37, "-"), ("H", 1, 1, "+")]
CH3 = {"+": 1, "2+": 2, "-": -1}


def cartes_ions(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (sym, Z, A_, q) in enumerate(IONS3):
        x = 2.25 * i
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x - 0.98:.2f},-0.6) rectangle ({x + 0.98:.2f},0.6);\n"
        # charge écrite en exposant mathématique : avec mhchem, le signe moins sort en double trait dans cette police
        s += f"\\node[gros] at ({x:.2f},0) {{\\ce{{^{{{A_}}}_{{{Z}}}{sym}}}$^{{{q}}}$}};\n"
        if cor:
            ne = Z - CH3[q]
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.68) {{${Z}$ p\\\\${A_ - Z}$ n\\\\${ne}$ e$^-$}};\n"
    if cor:
        s += "\\node[legG,anchor=north west] at (-0.98,-2.05) {p : protons ; n : neutrons ; e$^-$ : électrons};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_ions"] = cartes_ions()
FIGURES["ex3_cor"] = cartes_ions(cor=True)


# ====================================================================== solides ioniques (exercices 4 et 10)
def rayon_ion(nom, q):
    """Cation : petit cercle ; anion : plus grand ; ion polyatomique (formule avec indice) : encore plus grand."""
    if q > 0:
        return 0.41 if "{" in nom else 0.3      # Mg$^{2+}$, Al$^{3+}$ : étiquette plus large
    return 0.55 if "_" in nom else 0.36


def bille(x, y, nom, q):
    """Ion dessiné : cation orange, anion vert ; q = charge en e."""
    r = rayon_ion(nom, q)
    if q > 0:
        return (f"\\filldraw[fill=otOrange!28,draw=otOrange!80!black,line width=0.6pt] ({x:.2f},{y:.2f}) circle ({r});\n"
                f"\\node[petit] at ({x:.2f},{y:.2f}) {{{nom}}};\n")
    return (f"\\filldraw[fill=green!16,draw=otGreenDark,line width=0.6pt] ({x:.2f},{y:.2f}) circle ({r});\n"
            f"\\node[petit] at ({x:.2f},{y:.2f}) {{{nom}}};\n")


def solides(composes, cor, ncol=2, px=4.0):
    """composes : liste (cation, q+, anion, q-, n+, n-, formule), disposés en grille de ncol colonnes.
    Énoncé : un exemplaire de chaque ion ; corrigé : le bon nombre d'ions et la somme des charges."""
    py = 3.8 if cor else 1.9
    s = "\\begin{tikzpicture}\n"
    for i, (cat, qc, an, qa, nc, na, formule) in enumerate(composes):
        rg, cl = divmod(i, ncol)
        x0, y0 = px * cl, -py * rg
        rc, ra = rayon_ion(cat, qc), rayon_ion(an, qa)
        xc, xa = x0 - rc - 0.12, x0 + ra + 0.12
        if not cor:
            s += bille(xc, y0, cat, qc) + bille(xa, y0, an, qa)
            s += f"\\node[leg,anchor=north] at ({x0:.2f},{y0 - ra - 0.12:.2f}) {{formule ?}};\n"
            continue
        dc, da = 2 * rc + 0.12, 2 * ra + 0.1
        for k in range(nc):
            s += bille(xc, y0 + dc * ((nc - 1) / 2 - k), cat, qc)
        for k in range(na):
            s += bille(xa, y0 + da * ((na - 1) / 2 - k), an, qa)
        ytxt = y0 - max(nc * dc, na * da) / 2 - 0.1
        somme = nc * qc + na * qa
        s += f"\\node[legV,anchor=north] at ({x0:.2f},{ytxt:.2f}) {{{formule}\\\\${nc} \\times ({qc:+d}) + {na} \\times ({qa:+d}) = {somme}$}};\n"
    return s + "\\end{tikzpicture}"


COMPOSES4 = [("Na$^+$", 1, "Cl$^-$", -1, 1, 1, "NaCl"), ("Al$^{3+}$", 3, "Cl$^-$", -1, 1, 3, "AlCl$_3$"),
             ("Na$^+$", 1, "S$^{2-}$", -2, 2, 1, "Na$_2$S"), ("Al$^{3+}$", 3, "O$^{2-}$", -2, 2, 3, "Al$_2$O$_3$")]
FIGURES["en4_ions"] = solides(COMPOSES4, cor=False)
FIGURES["ex4_cor"] = solides(COMPOSES4, cor=True)


# ====================================================================== exercice 5 : Lewis de molécules diatomiques
def atomes5():
    s = "\\begin{tikzpicture}\n"
    s += lewis({"h": A("H", 0, 0, e=[0])}, [], titre="atome H :\\\\$1$ électron\\\\de valence", ytitre=-0.5)
    s += lewis({"c": A("Cl", 0, 0, d=[90, 180, 270], e=[0])}, [], dx=3.4, titre="atome Cl :\\\\$7$ électrons\\\\de valence", ytitre=-0.5)
    return s + "\\end{tikzpicture}"


FIGURES["en5_atomes"] = atomes5()
FIGURES["ex5_cor"] = tikz(lewis(*M["H2"], titre="$\\mathrm{H_2}$", ytitre=-0.65),
                          lewis(*M["Cl2"], dx=2.3, titre="$\\mathrm{Cl_2}$", ytitre=-0.65),
                          lewis(*M["HCl"], dx=4.9, titre="$\\mathrm{HCl}$", ytitre=-0.65))


# ====================================================================== exercice 6 : nombre de liaisons
def atomes6():
    s = "\\begin{tikzpicture}\n"
    L = [("N", [90], [0, 180, 270], "azote"), ("S", [90, 180], [0, 270], "soufre"), ("C", [], [0, 90, 180, 270], "carbone"),
         ("Cl", [90, 180, 270], [0], "chlore"), ("H", [], [0], "hydrogène")]
    for i, (sym, d, e, nom) in enumerate(L):
        s += lewis({"a": A(sym, 0, 0, d=d, e=e)}, [], dx=1.7 * i, titre=nom, ytitre=-0.5)
    return s + "\\end{tikzpicture}"


FIGURES["en6_atomes"] = atomes6()
FIGURES["ex6_cor"] = tikz(lewis(*M["NH3"], titre="$\\mathrm{NH_3}$", ytitre=-1.25),
                          lewis(*M["H2S"], dx=2.9, titre="$\\mathrm{H_2S}$", ytitre=-1.25),
                          lewis(*M["CCl4"], dx=6.0, titre="$\\mathrm{CCl_4}$", ytitre=-1.75))


# ====================================================================== exercice 7 : doublets
MOL7 = ["HCN", "CH2O", "CH3OH"]
NOMS7 = ["cyanure d’hydrogène", "méthanal", "méthanol"]


def mol7(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (m, nom) in enumerate(zip(MOL7, NOMS7)):
        dx, dy = [(0.6, 0.0), (4.4, 0.0), (2.0, -3.4)][i]
        t = nom
        if cor:
            dl, dnl = doublets(m)
            t += f"\\\\{dl} liants, {dnl} non liant{'s' if dnl > 1 else ''}"
        s += lewis(*M[m], dx=dx, dy=dy, titre=t, ytitre=-1.25 + dy)
    return s + "\\end{tikzpicture}"


FIGURES["en7_molecules"] = mol7()
FIGURES["ex7_cor"] = mol7(cor=True)


# ====================================================================== exercice 8 : énergies de liaison
ENERGIES8 = [("Cl–Cl", 2.5), ("H–Cl", 4.5), ("O=O", 5.2), ("N≡N", 9.8)]     # eV


def barres():
    k = 0.62     # cm par eV
    s = "\\begin{tikzpicture}\n"
    for i, (nom, e) in enumerate(ENERGIES8):
        y = -0.7 * i
        s += f"\\fill[otNavy!55] (0,{y - 0.22:.2f}) rectangle ({e * k:.3f},{y + 0.22:.2f});\n"
        etiquette = nom.replace("≡", "$\\equiv$")      # le symbole ≡ manque dans la police du texte
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{etiquette}}};\n"
        s += f"\\node[leg,anchor=west] at ({e * k + 0.08:.3f},{y:.2f}) {{${str(e).replace('.', '{,}')}$ eV}};\n"
    s += "\\draw[otInk!70,line width=0.7pt] (0,0.4) -- (0,-2.45);\n"
    s += "\\node[legG,anchor=north west] at (-1.2,-2.5) {énergies de liaison (énergie pour rompre une liaison)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_energies"] = barres()
FIGURES["ex8_cor"] = energie("N2", 9.8, "molécule $\\mathrm{N_2}$", "atomes N séparés",
                             [A("N", 0, 0, d=[180], e=[0, 90, 270]), A("N", 0, 0, d=[0], e=[90, 180, 270])])


# ====================================================================== exercice 9 : gaz noble le plus proche (Python)
def droite_z(cor=False):
    u = 0.45
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=0.7pt] ({u * 1:.2f},0) -- ({u * 18:.2f},0);\n"
    for z in range(1, 19):
        gn = z in GAZ_NOBLES
        s += f"\\draw[otInk!70,line width=0.6pt] ({u * z:.2f},0.08) -- ({u * z:.2f},-0.08);\n"
        if gn:
            s += f"\\fill[otNavy] ({u * z:.2f},0) circle (0.09);\n\\node[legN,anchor=south] at ({u * z:.2f},0.12) {{{SYMBOLES[z]}}};\n"
        if z in (1, 2, 5, 9, 10, 12, 14, 15, 18) or z % 5 == 0:
            s += f"\\node[petit,anchor=north] at ({u * z:.2f},-0.1) {{{z}}};\n"
    s += f"\\node[legG,anchor=west] at ({u * 18 + 0.15:.2f},0) {{$Z$}};\n"
    if cor:
        s += f"\\draw[fl] ({u * 12:.2f},0.75) -- ({u * 10 + 0.05:.2f},0.75);\n\\node[legV,anchor=south] at ({u * 11:.2f},0.8) {{Mg : perd $2$ e$^-$}};\n"
        s += f"\\draw[fl] ({u * 9:.2f},-0.75) -- ({u * 10 - 0.05:.2f},-0.75);\n\\node[legV,anchor=north] at ({u * 9.5:.2f},-0.8) {{F : gagne $1$ e$^-$}};\n"
        s += f"\\draw[otOrange!85!black,line width=0.8pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({u * 10 + 0.05:.2f},-1.45) -- ({u * 18 - 0.05:.2f},-1.45);\n"
        s += f"\\node[legO,anchor=north] at ({u * 14:.2f},-1.5) {{Si ($Z = 14$) : à $4$ du néon et à $4$ de l’argon}};\n"
        s += f"\\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 2pt off 2pt] ({u * 14:.2f},-0.55) -- ({u * 14:.2f},-1.4);\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_droite"] = droite_z()
FIGURES["ex9_cor"] = droite_z(cor=True)


# ====================================================================== exercice 10 : eau minérale
ETIQUETTE10 = [("Calcium", "Ca$^{2+}$", 80), ("Magnésium", "Mg$^{2+}$", 26), ("Sodium", "Na$^+$", 6), ("Potassium", "K$^+$", 1),
               ("Hydrogénocarbonates", "HCO$_3^-$", 360), ("Sulfates", "SO$_4^{2-}$", 13), ("Chlorures", "Cl$^-$", 7),
               ("Nitrates", "NO$_3^-$", 4)]


def etiquette():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.8pt,rounded corners=5pt] (0,0) rectangle (6.8,-4.45);\n"
    s += "\\node[legN,anchor=north] at (3.4,-0.1) {eau minérale : composition (mg/L)};\n"
    for k, (nom, ion, v) in enumerate(ETIQUETTE10):
        y = -0.95 - 0.42 * k
        s += f"\\node[leg,anchor=west] at (0.2,{y:.2f}) {{{nom} {ion}}};\n"
        s += f"\\node[leg,anchor=east] at (6.6,{y:.2f}) {{${v}$}};\n"
    return s + "\\end{tikzpicture}"


COMPOSES10 = [("Ca$^{2+}$", 2, "SO$_4^{2-}$", -2, 1, 1, "CaSO$_4$"), ("Mg$^{2+}$", 2, "NO$_3^-$", -1, 1, 2, "Mg(NO$_3$)$_2$"),
              ("Na$^+$", 1, "SO$_4^{2-}$", -2, 2, 1, "Na$_2$SO$_4$"), ("Ca$^{2+}$", 2, "HCO$_3^-$", -1, 1, 2, "Ca(HCO$_3$)$_2$")]
FIGURES["en10_etiquette"] = etiquette()
FIGURES["ex10_cor"] = solides(COMPOSES10, cor=True)


# ====================================================================== exercice 11 : méthane
E_CH = 4.3       # eV


def methane_atomes():
    s = "\\begin{tikzpicture}\n"
    s += lewis({"c": A("C", 0, 0, e=[0, 90, 180, 270])}, [], titre="$1$ atome C", ytitre=-0.55)
    for k in range(4):
        s += lewis({"h": A("H", 0, 0, e=[180])}, [], dx=1.6 + 0.85 * k)
    s += "\\node[legN,anchor=north] at (2.875,-0.55) {$4$ atomes H};\n"
    s += "\\node[legG,anchor=north west] at (-0.6,-1.15) {gaz naturel : le méthane};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_methane"] = methane_atomes()
FIGURES["ex11_cor"] = tikz(lewis(*M["CH4"], titre="méthane $\\mathrm{CH_4}$", ytitre=-1.25),
                           "\\node[legV,anchor=west,align=left] at (1.5,0.2) {$4$ doublets liants C–H\\\\"
                           "rompre les $4$ liaisons :\\\\$4 \\times 4{,}3 = 17{,}2$ eV};\n")


# ====================================================================== exercice 12 : sel de cuisine
def cristal():
    s = "\\begin{tikzpicture}\n"
    for i in range(4):
        for j in range(4):
            x, y = 0.75 * i, -0.75 * j
            if (i + j) % 2 == 0:
                s += f"\\filldraw[fill=green!16,draw=otGreenDark,line width=0.5pt] ({x:.2f},{y:.2f}) circle (0.36);\n"
            else:
                s += f"\\filldraw[fill=otOrange!28,draw=otOrange!80!black,line width=0.5pt] ({x:.2f},{y:.2f}) circle (0.22);\n"
    s += "\\filldraw[fill=green!16,draw=otGreenDark,line width=0.5pt] (3.6,-0.6) circle (0.36);\n\\node[leg,anchor=west] at (4.05,-0.6) {ion chlorure};\n"
    s += "\\filldraw[fill=otOrange!28,draw=otOrange!80!black,line width=0.5pt] (3.6,-1.5) circle (0.22);\n\\node[leg,anchor=west] at (4.05,-1.5) {ion sodium};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.4,-2.75) {une face d’un cristal de chlorure de sodium\\\\(échelle non respectée)};\n"
    return s + "\\end{tikzpicture}"


A12_NA, A12_CL, M12_SEL = 23, 35, 1.0e-3     # kg
FIGURES["en12_cristal"] = cristal()
FIGURES["ex12_cor"] = flux([
    (f"atome Na\\\\($Z = 11$)\\\\{conf_tex(11)}", "perd\\\\$1$ électron", f"ion Na$^+$\\\\$10$ électrons\\\\{conf_tex(10)}",
     "configuration du néon"),
    (f"atome Cl\\\\($Z = 17$)\\\\{conf_tex(17)}", "gagne\\\\$1$ électron", f"ion Cl$^-$\\\\$18$ électrons\\\\{conf_tex(18)}",
     "configuration de l’argon"),
])


# ====================================================================== reprise du 27/11 (audit) : stabilité des gaz nobles, schémas de corrigé
import math as _m


def couche(x, y, sym, n_ext, R=0.55, interne=None, depart=0):
    """Symbole au centre, couche externe (cercle) portant n_ext électrons ; interne : électrons d'une couche intérieure
    (cercle plus petit) ; depart : nombre d'électrons externes dessinés en pointillés (électrons qui partent)."""
    s = f"\\node[leg,font=\\otRegular\\fontsize{{11}}{{13}}\\selectfont] at ({x:.2f},{y:.2f}) {{{sym}}};\n"
    if interne:
        r2 = R * 0.62
        s += f"\\draw[otInk!35,line width=0.4pt] ({x:.2f},{y:.2f}) circle ({r2:.2f});\n"
        for k in range(interne):
            a = _m.radians(90 + 360 * k / interne)
            s += f"\\fill[{ELEC}] ({x + r2 * _m.cos(a):.3f},{y + r2 * _m.sin(a):.3f}) circle (0.045);\n"
    s += f"\\draw[otInk!55,line width=0.5pt] ({x:.2f},{y:.2f}) circle ({R:.2f});\n"
    for k in range(n_ext):
        # électrons groupés par paires (positions de l'octet), sauf s'il y en a 1 ou 2
        paire, cote = divmod(k, 2)
        a = _m.radians(90 + 90 * paire + (14 if cote else -14) * (n_ext > 2))
        if n_ext <= 2:
            a = _m.radians(90 + 180 * k)
        style = f"draw={ELEC},fill=white,line width=0.5pt" if k >= n_ext - depart else f"fill={ELEC}"
        s += f"\\path[{style}] ({x + R * _m.cos(a):.3f},{y + R * _m.sin(a):.3f}) circle (0.06);\n"
    return s


ELEC = "otNavy"


def stabilite():
    """Cours I : couche externe des gaz nobles (duet, octet) ; sodium et chlore à côté."""
    s = "\\begin{tikzpicture}\n"
    for k, (sym, n, txt) in enumerate((("He", 2, "duet"), ("Ne", 8, "octet"), ("Ar", 8, "octet"))):
        x = 2.5 * k
        s += couche(x, 0, sym, n)
        s += f"\\node[legV,anchor=north] at ({x:.2f},-0.65) {{{txt}\\\\({n} électrons)}};\n"
    s += "\\node[legN,anchor=south west] at (-0.6,0.7) {gaz nobles : couche externe pleine, stables};\n"
    y = -2.9
    s += couche(0.3, y, "Na", 1)
    s += f"\\node[leg,anchor=north] at (0.3,{y - 0.65:.2f}) {{sodium : $1$ électron\\\\externe, perdu}};\n"
    s += couche(4.2, y, "Cl", 7)
    s += f"\\node[leg,anchor=north] at (4.2,{y - 0.65:.2f}) {{chlore : $7$ électrons\\\\externes, en gagne $1$}};\n"
    s += f"\\node[legG,anchor=south west] at (-0.6,{y + 0.7:.2f}) {{autres atomes : couche externe incomplète}};\n"
    s += f"\\node[legG,anchor=north west] at (-0.6,{y - 1.55:.2f}) {{points : électrons de la couche externe seulement}};\n"
    return s + "\\end{tikzpicture}"


def sodium_neon():
    """Ex. 1 Q5 : le sodium a un électron de plus que le néon ; en le perdant, il prend la configuration du néon."""
    s = "\\begin{tikzpicture}\n"
    s += couche(0, 0, "Na", 1, R=0.75, interne=8, depart=1)
    s += "\\node[leg,anchor=north] at (0,-0.85) {atome Na\\\\$1s^2\\,2s^2\\,2p^6\\,3s^1$};\n"
    s += "\\draw[otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}] (1.05,0.0) -- (2.35,0.0);\n"
    s += "\\node[legV,anchor=south] at (1.7,0.05) {perd $1$ e$^-$};\n"
    s += couche(3.2, 0, "Na$^+$", 8, R=0.55)
    s += "\\node[leg,anchor=north] at (3.2,-0.85) {ion Na$^+$\\\\$1s^2\\,2s^2\\,2p^6$};\n"
    s += "\\node[legV,anchor=west,align=left] at (4.0,0) {même configuration\\\\que le néon : octet};\n"
    s += "\\node[legG,anchor=north west] at (-0.8,-1.75) {électron externe seul, facile à perdre : sodium très réactif};\n"
    return s + "\\end{tikzpicture}"


IONS2 = [("Li", 3, 2), ("F", 9, 10), ("Al", 13, 10), ("S", 16, 18)]   # (symbole, Z, Z du gaz noble le plus proche)


def droite_ions():
    """Ex. 2 Q2 : chaque élément vers le gaz noble le plus proche (nombre d'électrons perdus ou gagnés)."""
    k = 0.42
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({0.5 * k:.2f},0) -- ({18.5 * k:.2f},0);\n"
    for Z in range(1, 19):
        s += f"\\draw[otInk!70,line width=0.5pt] ({Z * k:.2f},-0.07) -- ({Z * k:.2f},0.07);\n"
    for Z, sym in ((2, "He"), (10, "Ne"), (18, "Ar")):
        s += f"\\fill[otNavy] ({Z * k:.2f},0) circle (0.08);\n\\node[legN,anchor=north] at ({Z * k:.2f},-0.12) {{{sym}\\\\{Z}}};\n"
    for i, (sym, Z, Zg) in enumerate(IONS2):
        h = 0.55 + 0.42 * (i % 2)
        s += f"\\fill[otOrange!85!black] ({Z * k:.2f},0) circle (0.07);\n"
        xg = Zg * k + (0.06 if Z > Zg else -0.06) * (Zg == 10)
        s += f"\\draw[otOrange!85!black,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({Z * k:.2f},0.1) -- ({Z * k:.2f},{h:.2f}) -- ({xg:.2f},{h:.2f}) -- ({xg:.2f},0.12);\n"
        d = Z - Zg
        txt = f"{sym} : perd {d}" if d > 0 else f"{sym} : gagne {-d}"
        s += f"\\node[legO,anchor=south] at ({Z * k:.2f},{h + 0.02:.2f}) {{{txt}}};\n"
    s += f"\\node[legG,anchor=north west] at (0,-0.95) {{axe : numéro atomique $Z$ ; en bleu, les gaz nobles}};\n"
    return s + "\\end{tikzpicture}"


def energie_ch4():
    """Ex. 11 Q5 : séparer tous les atomes du méthane demande 4 × 4,3 eV."""
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,3.0);\n"
    s += "\\node[legG,rotate=90,anchor=south] at (-0.05,1.5) {énergie};\n"
    s += "\\draw[otNavy,line width=1.1pt] (0.4,0.5) -- (3.8,0.5);\n\\draw[otNavy,line width=1.1pt] (0.4,2.5) -- (3.8,2.5);\n"
    s += "\\node[legN,anchor=south] at (1.8,0.55) {molécule $\\mathrm{CH_4}$};\n"
    s += "\\node[legN,anchor=south west] at (0.45,2.55) {$1$ atome C et $4$ atomes H séparés};\n"
    s += "\\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}] (3.5,0.55) -- (3.5,2.45);\n"
    s += "\\node[legV,anchor=west,align=left] at (3.65,1.5) {$4 \\times 4{,}3 = 17{,}2$ eV\\\\soit $2{,}8 \\times 10^{-18}$ J};\n"
    s += "\\node[legG,anchor=north west] at (0.15,0.0) {quatre liaisons C–H à rompre, $4{,}3$ eV chacune};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_stabilite"] = stabilite()
FIGURES["ex1_cor2"] = sodium_neon()
FIGURES["ex2_cor0"] = droite_ions()
FIGURES["ex11_cor2"] = energie_ch4()
