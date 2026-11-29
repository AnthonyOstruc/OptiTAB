# -*- coding: utf-8 -*-
"""Figures de la notion « Transformations chimiques » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Molécules en modèle compact (O rouge, C gris foncé, H blanc, N bleu) ; quantités de matière en diagrammes en barres.
Toutes les données (coefficients, quantités, températures) sont définies ici et relues par verif_505.py,
qui vérifie aussi la conservation des atomes dans chaque schéma moléculaire.
"""
from math import cos, sin, radians

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  gros/.style={leg,font=\otRegular\fontsize{12}{14}\selectfont},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.6mm]}},
  cadre/.style={draw=otNavy!60,line width=0.6pt,fill=otNavy!3,rounded corners=4pt},
}
"""

FIGURES = {}
COULEURS = {"H": "white", "C": "otInk!75", "O": "red!70", "N": "blue!60"}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def sphere(x, y, r, el):
    return f"\\shade[ball color={COULEURS[el]}] ({x:.3f},{y:.3f}) circle ({r});\n"


# ====================================================================== molécules (modèle compact) et comptage d'atomes
def mol(nom, x, y):
    """Dessine une entité ; renvoie (code, atomes)."""
    if nom == "H2":
        return sphere(x - 0.13, y, 0.17, "H") + sphere(x + 0.13, y, 0.17, "H"), {"H": 2}
    if nom == "O2":
        return sphere(x - 0.18, y, 0.24, "O") + sphere(x + 0.18, y, 0.24, "O"), {"O": 2}
    if nom == "H2O":
        a = radians(52)
        return (sphere(x - 0.28 * sin(a), y - 0.28 * cos(a), 0.16, "H") + sphere(x + 0.28 * sin(a), y - 0.28 * cos(a), 0.16, "H")
                + sphere(x, y, 0.25, "O")), {"H": 2, "O": 1}
    if nom == "CO2":
        return sphere(x, y, 0.22, "C") + sphere(x - 0.38, y, 0.24, "O") + sphere(x + 0.38, y, 0.24, "O"), {"C": 1, "O": 2}
    if nom == "C":
        return sphere(x, y, 0.22, "C"), {"C": 1}
    raise ValueError(nom)


def boite(x0, y0, larg, haut, entites, titre):
    """Cadre contenant des entités [(nom, x, y)] ; renvoie (code, total des atomes)."""
    s = f"\\filldraw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + larg:.2f},{y0 + haut:.2f});\n"
    tot = {}
    for nom, x, y in entites:
        c, at = mol(nom, x0 + x, y0 + y)
        s += c
        for k, v in at.items():
            tot[k] = tot.get(k, 0) + v
    s += f"\\node[legN,anchor=north] at ({x0 + larg / 2:.2f},{y0 - 0.05:.2f}) {{{titre}}};\n"
    return s, tot


def compter(entites):
    tot = {}
    for nom, _, _ in entites:
        for k, v in mol(nom, 0, 0)[1].items():
            tot[k] = tot.get(k, 0) + v
    return tot


def avant_apres(initial, final, t_init, t_fin, larg=3.2, haut=2.2, legende=None):
    s = "\\begin{tikzpicture}\n"
    c1, _ = boite(0, 0, larg, haut, initial, t_init)
    c2, _ = boite(larg + 1.4, 0, larg, haut, final, t_fin)
    s += c1 + c2 + f"\\draw[fl] ({larg + 0.2:.2f},{haut / 2:.2f}) -- ({larg + 1.2:.2f},{haut / 2:.2f});\n"
    if legende:
        s += legende
    return s + "\\end{tikzpicture}"


def legende_atomes(y, x0=0.0, els=("C", "O", "H")):
    s = ""
    for k, el in enumerate(els):
        s += sphere(x0 + 2.1 * k, y, 0.13, el) + f"\\node[leg,anchor=west] at ({x0 + 0.18 + 2.1 * k:.2f},{y:.2f}) {{atome {el}}};\n"
    return s


# ---------------------------------------------------------------- cours 1 : combustion du carbone (dioxygène en excès)
SYS_INIT = [("C", 0.5, 0.45), ("C", 1.1, 0.4), ("C", 0.8, 0.85), ("O2", 2.4, 1.75), ("O2", 1.5, 1.8), ("O2", 2.6, 0.95),
            ("O2", 0.7, 1.55), ("O2", 2.3, 0.35)]
SYS_FIN = [("CO2", 0.65, 1.7), ("CO2", 2.3, 1.7), ("CO2", 1.5, 1.05), ("O2", 0.7, 0.4), ("O2", 2.4, 0.45)]
FIGURES["c_systeme"] = avant_apres(SYS_INIT, SYS_FIN, "état initial :\\\\carbone et dioxygène", "état final : dioxyde de\\\\carbone et dioxygène restant",
                                   legende=legende_atomes(-1.25, 0.3, ("C", "O")))


# ---------------------------------------------------------------- cours 2 : ajuster l'équation de combustion du propane
def ajuster(eq, lignes, titre=None):
    s = "\\begin{tikzpicture}\n"
    s += f"\\node[gros,anchor=west] at (0,0) {{{eq}}};\n"
    s += "\\node[legG,anchor=west] at (0,-0.65) {élément : dans les réactifs → dans les produits};\n"
    for k, l in enumerate(lignes):
        s += f"\\node[legV,anchor=west] at (0.2,{-1.15 - 0.5 * k:.2f}) {{{l}}};\n"
    return s + "\\end{tikzpicture}"


PROPANE = ({"C": 3, "H": 8}, 1, 5, [({"C": 1, "O": 2}, 3), ({"H": 2, "O": 1}, 4)])     # C3H8 + 5 O2 -> 3 CO2 + 4 H2O
FIGURES["c_ajuster"] = ajuster("$\\mathrm{C_3H_8 + 5\\,O_2 \\rightarrow 3\\,CO_2 + 4\\,H_2O}$",
                               ["C : $3$ → $3 \\times 1 = 3$",
                                "H : $8$ → $4 \\times 2 = 8$",
                                "O : $5 \\times 2 = 10$ → $3 \\times 2 + 4 \\times 1 = 10$"])


# ---------------------------------------------------------------- cours 3 : réactif limitant (2 H2 + O2 -> 2 H2O)
LIM_INIT = [("H2", 0.5, 1.75), ("H2", 1.4, 1.8), ("H2", 2.5, 1.7), ("H2", 0.6, 0.4), ("H2", 1.5, 0.35), ("H2", 2.6, 0.45),
            ("O2", 1.0, 1.05), ("O2", 2.2, 1.05)]
LIM_FIN =[("H2O", 0.6, 1.75), ("H2O", 1.6, 1.75), ("H2O", 2.6, 1.75), ("H2O", 1.1, 0.95), ("H2", 2.3, 0.95), ("H2", 1.5, 0.35)]
FIGURES["c_limitant"] = avant_apres(LIM_INIT, LIM_FIN, "état initial :\\\\$6$ $\\mathrm{H_2}$ et $2$ $\\mathrm{O_2}$",
                                    "état final : $4$ $\\mathrm{H_2O}$\\\\et $2$ $\\mathrm{H_2}$ restants",
                                    legende=legende_atomes(-1.25, 0.3, ("O", "H")))


# ---------------------------------------------------------------- cours 4 : effets thermiques
def thermometre(x, y, t, couleur, h=2.0, tmin=0, tmax=40):
    s = f"\\filldraw[fill=white,draw=otInk!60,line width=0.6pt,rounded corners=1.5pt] ({x - 0.09:.2f},{y:.2f}) rectangle ({x + 0.09:.2f},{y + h:.2f});\n"
    hl = h * (t - tmin) / (tmax - tmin)
    s += f"\\fill[{couleur}] ({x - 0.045:.3f},{y:.2f}) rectangle ({x + 0.045:.3f},{y + hl:.3f});\n"
    s += f"\\filldraw[fill={couleur},draw=otInk!60,line width=0.6pt] ({x:.2f},{y - 0.05:.2f}) circle (0.15);\n"
    return s


def becher_thermo(x, t0, t1, titre, couleur):
    s = f"\\fill[otNavy!12] ({x - 0.6:.2f},0.03) rectangle ({x + 0.6:.2f},0.8);\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - 0.6:.2f},1.4) -- ({x - 0.6:.2f},0) -- ({x + 0.6:.2f},0) -- ({x + 0.6:.2f},1.4);\n"
    s += thermometre(x + 0.25, 0.3, t1, couleur, h=2.0)
    s += f"\\node[leg,anchor=east,align=right] at ({x + 0.05:.2f},1.75) {{${t0}$ °C\\\\→ ${t1}$ °C}};\n"
    s += f"\\node[leg,anchor=north] at ({x:.2f},-0.12) {{{titre}}};\n"
    return s


FIGURES["c_thermique"] = tikz(becher_thermo(0, 20, 31, "transformation\\\\exothermique :\\\\le milieu se réchauffe", "red!65"),
                              becher_thermo(4.2, 20, 12, "transformation\\\\endothermique :\\\\le milieu se refroidit", "blue!55"))


# ====================================================================== exercice 1 : magnésium et acide chlorhydrique
def tube_mg(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!12] (-0.3,0.25) -- (-0.3,1.6) -- (0.3,1.6) -- (0.3,0.25) arc[start angle=0,end angle=-180,radius=0.3] -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.3,2.4) -- (-0.3,0.25) arc[start angle=180,end angle=360,radius=0.3] -- (0.3,2.4);\n"
    s += "\\draw[otInk!55,line width=1.6pt] (-0.1,0.15) -- (0.12,0.9);\n"
    for dx, dy in ((0.0, 1.0), (0.12, 1.25), (-0.08, 1.45), (0.05, 1.15), (-0.12, 0.8)):
        s += f"\\draw[otInk!50,line width=0.4pt] ({dx:.2f},{dy:.2f}) circle (0.05);\n"
    s += "\\draw[rappel] (0.08,0.6) -- (0.8,0.45);\n\\node[leg,anchor=west] at (0.82,0.45) {ruban de magnésium};\n"
    s += "\\draw[rappel] (0.12,1.25) -- (0.8,1.3);\n\\node[leg,anchor=west] at (0.82,1.3) {bulles de dihydrogène};\n"
    s += "\\node[leg,anchor=west,align=left] at (0.82,2.15) {acide chlorhydrique :\\\\ions $\\mathrm{H^+}$ et $\\mathrm{Cl^-}$};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.9,-0.25) {$\\mathrm{Mg(s) + 2\\,H^+(aq) \\rightarrow Mg^{2+}(aq) + H_2(g)}$\\\\"
              "ions $\\mathrm{Cl^-}$ : spectateurs};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en1_magnesium"] = tube_mg()
FIGURES["ex1_cor"] = tube_mg(cor=True)


# ====================================================================== exercice 2 : ajuster des équations
EQ2 = [  # (réactifs, produits) avec coefficients corrects
    ([(1, "N_2"), (3, "H_2")], [(2, "NH_3")]),
    ([(4, "Al"), (3, "O_2")], [(2, "Al_2O_3")]),
    ([(1, "C_2H_6O"), (3, "O_2")], [(2, "CO_2"), (3, "H_2O")]),
    ([(1, "Cu^{2+}"), (2, "HO^-")], [(1, "Cu(OH)_2")]),
]
COMPO2 = {"N_2": {"N": 2}, "H_2": {"H": 2}, "NH_3": {"N": 1, "H": 3}, "Al": {"Al": 1}, "O_2": {"O": 2},
          "Al_2O_3": {"Al": 2, "O": 3}, "C_2H_6O": {"C": 2, "H": 6, "O": 1}, "CO_2": {"C": 1, "O": 2},
          "H_2O": {"H": 2, "O": 1}, "Cu^{2+}": {"Cu": 1}, "HO^-": {"O": 1, "H": 1}, "Cu(OH)_2": {"Cu": 1, "O": 2, "H": 2}}
CHARGES2 = {"Cu^{2+}": 2, "HO^-": -1}


def ecrire(cote, cor):
    morceaux = []
    for c, f in cote:
        if cor:
            morceaux.append((f"{c}\\," if c != 1 else "") + f"\\mathrm{{{f}}}")
        else:
            morceaux.append(f"\\ldots\\,\\mathrm{{{f}}}")
    return " + ".join(morceaux)


def equations2(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (r, p) in enumerate(EQ2):
        y = -0.85 * k
        s += f"\\node[leg,anchor=west] at (-0.4,{y:.2f}) {{{'abcd'[k]})}};\n"
        txt = f"${ecrire(r, cor)} \\rightarrow {ecrire(p, cor)}$"
        s += f"\\node[{'legV' if cor else 'leg'},anchor=west,font=\\otRegular\\fontsize{{11}}{{13}}\\selectfont] at (0.1,{y:.2f}) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_equations"] = equations2()
FIGURES["ex2_cor"] = equations2(cor=True)


# ====================================================================== exercice 3 : produits de combustion d'une bougie
def bougie(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!12,draw=otInk!60,line width=0.6pt] (-0.25,0) rectangle (0.25,1.0);\n"
    s += "\\draw[otInk!80,line width=0.8pt] (0,1.0) -- (0,1.12);\n"
    s += "\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] (0,1.12) .. controls (0.16,1.3) and (0.08,1.55) .. (0,1.7) .. controls (-0.08,1.55) and (-0.16,1.3) .. (0,1.12);\n"
    s += "\\node[leg,anchor=north] at (0,-0.05) {bougie\\\\(paraffine)};\n"
    # test 1 : eau de chaux
    s += "\\fill[white!85!otInk] (2.15,0.25) -- (2.15,1.0) -- (2.65,1.0) -- (2.65,0.25) arc[start angle=0,end angle=-180,radius=0.25] -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.7pt] (2.15,1.6) -- (2.15,0.25) arc[start angle=180,end angle=360,radius=0.25] -- (2.65,1.6);\n"
    s += "\\node[leg,anchor=north] at (2.4,-0.05) {eau de chaux\\\\qui se\\\\trouble};\n"
    # test 2 : sulfate de cuivre anhydre
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.6pt] (4.4,0.0) -- (5.4,0.0) -- (5.25,0.25) -- (4.55,0.25) -- cycle;\n"
    s += "\\fill[cyan!55!blue] (4.62,0.25) .. controls (4.75,0.45) and (5.05,0.45) .. (5.18,0.25) -- cycle;\n"
    s += "\\node[leg,anchor=north] at (4.9,-0.05) {sulfate de\\\\cuivre anhydre\\\\qui bleuit};\n"
    s += "\\node[legG,anchor=south] at (3.65,1.75) {tests sur les gaz de combustion};\n"
    if cor:
        s += "\\node[legV,anchor=north] at (2.4,-1.35) {dioxyde\\\\de carbone};\n\\node[legV,anchor=north] at (4.9,-1.35) {eau};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_bougie"] = bougie()
FIGURES["ex3_cor"] = bougie(cor=True)


# ====================================================================== diagrammes en barres de quantités de matière
def barres(series, ymax, titre, k=0.55, larg=0.55, pas=1.2, cor_couleur=None):
    """series : liste (nom, valeur en mol) ; échelle k cm par mol."""
    s = ""
    for i, (nom, v) in enumerate(series):
        x = pas * i
        if v > 0:
            s += f"\\fill[{cor_couleur or 'otNavy!55'}] ({x:.2f},0) rectangle ({x + larg:.2f},{v * k:.3f});\n"
        val = "0" if abs(v) < 1e-9 else fr(v, 2 if v < 1 else 1)
        s += f"\\node[leg,anchor=south] at ({x + larg / 2:.2f},{v * k + 0.03:.3f}) {{${val}$}};\n"
        s += f"\\node[leg,anchor=north] at ({x + larg / 2:.2f},-0.05) {{{nom}}};\n"
    s += f"\\draw[otInk!70,line width=0.7pt] (-0.15,0) -- ({pas * len(series) - 0.4:.2f},0);\n"
    s += f"\\node[legN,anchor=south west] at (-0.2,{ymax * k + 0.35:.2f}) {{{titre}}};\n"
    return s


def deux_diagrammes(initial, final, ymax, k=0.55, decal=4.4):
    s = "\\begin{tikzpicture}\n" + barres(initial, ymax, "état initial (mol)", k)
    s += "\\begin{scope}[xshift=" + f"{decal}" + "cm]\n" + barres(final, ymax, "état final (mol)", k, cor_couleur="otGreenDark!55") + "\\end{scope}\n"
    return s + "\\end{tikzpicture}"


def un_diagramme(series, ymax, titre, k=0.55):
    return "\\begin{tikzpicture}\n" + barres(series, ymax, titre, k) + "\\end{tikzpicture}"


# exercice 4 : 2 H2 + O2 -> 2 H2O ; n(H2) = 3,0 ; n(O2) = 2,0
N4 = {"H2": 3.0, "O2": 2.0}
X4 = min(N4["H2"] / 2, N4["O2"] / 1)
FIN4 = {"H2": N4["H2"] - 2 * X4, "O2": N4["O2"] - X4, "H2O": 2 * X4}
FIGURES["en4_initial"] = un_diagramme([("$\\mathrm{H_2}$", N4["H2"]), ("$\\mathrm{O_2}$", N4["O2"])], 3.0, "état initial (mol)")
FIGURES["ex4_cor"] = deux_diagrammes([("$\\mathrm{H_2}$", N4["H2"]), ("$\\mathrm{O_2}$", N4["O2"])],
                                     [("$\\mathrm{H_2}$", FIN4["H2"]), ("$\\mathrm{O_2}$", FIN4["O2"]), ("$\\mathrm{H_2O}$", FIN4["H2O"])], 3.0)


# exercice 5 : CH4 + 2 O2 -> CO2 + 2 H2O ; 0,20 et 0,50 mol
N5 = {"CH4": 0.20, "O2": 0.50}
X5 = min(N5["CH4"] / 1, N5["O2"] / 2)
FIN5 = {"CH4": N5["CH4"] - X5, "O2": N5["O2"] - 2 * X5, "CO2": X5, "H2O": 2 * X5}


def bruleur(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.15,0) rectangle (0.15,1.1);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (-0.5,-0.15) rectangle (0.5,0);\n"
    s += "\\filldraw[fill=blue!25,draw=blue!60,line width=0.5pt] (0,1.1) .. controls (0.25,1.35) and (0.12,1.75) .. (0,1.95) .. controls (-0.12,1.75) and (-0.25,1.35) .. (0,1.1);\n"
    s += "\\node[leg,anchor=north] at (0,-0.2) {brûleur à méthane};\n"
    s += "\\node[leg,anchor=west,align=left] at (0.8,1.2) {$\\mathrm{CH_4 + 2\\,O_2 \\rightarrow CO_2 + 2\\,H_2O}$\\\\état initial : $0{,}20$ mol de $\\mathrm{CH_4}$\\\\et $0{,}50$ mol de $\\mathrm{O_2}$};\n"
    s += "\\end{tikzpicture}"
    if not cor:
        return s
    return deux_diagrammes([("$\\mathrm{CH_4}$", N5["CH4"]), ("$\\mathrm{O_2}$", N5["O2"])],
                           [("$\\mathrm{CH_4}$", FIN5["CH4"]), ("$\\mathrm{O_2}$", FIN5["O2"]), ("$\\mathrm{CO_2}$", FIN5["CO2"]),
                            ("$\\mathrm{H_2O}$", FIN5["H2O"])], 0.5, k=4.0, decal=3.4)


FIGURES["en5_bruleur"] = bruleur()
FIGURES["ex5_cor"] = bruleur(cor=True)


# ====================================================================== exercice 6 : ballons (vinaigre + bicarbonate)
V6 = [5, 10, 15, 20]          # mL de vinaigre (même masse de bicarbonate dans chaque erlenmeyer)
V6_STOECH = 10                # au-delà de 10 mL, le bicarbonate est limitant
R6 = [0.62 * (min(v, V6_STOECH) / V6_STOECH) ** (1 / 3) for v in V6]   # volume du ballon proportionnel au gaz formé : rayon en racine cubique


def ballons(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (v, r) in enumerate(zip(V6, R6)):
        x = 2.4 * i
        s += f"\\fill[otNavy!10] ({x - 0.55:.2f},0.03) -- ({x + 0.55:.2f},0.03) -- ({x + 0.35:.2f},{0.15 + 0.12 * i:.2f}) -- ({x - 0.35:.2f},{0.15 + 0.12 * i:.2f}) -- cycle;\n"
        s += f"\\draw[otInk!70,line width=0.7pt] ({x - 0.12:.2f},1.25) -- ({x - 0.12:.2f},0.95) -- ({x - 0.6:.2f},0) -- ({x + 0.6:.2f},0) -- ({x + 0.12:.2f},0.95) -- ({x + 0.12:.2f},1.25);\n"
        s += f"\\filldraw[fill=otOrange!45,draw=otOrange!70!black,line width=0.6pt] ({x:.2f},{1.25 + r:.3f}) circle ({r:.3f});\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{${v}$ mL}};\n"
        if cor:
            lim = "vinaigre" if v < V6_STOECH else ("aucun" if v == V6_STOECH else "bicarbonate")
            s += f"\\node[legV,anchor=base] at ({x:.2f},-0.95) {{{lim}}};\n"
    if cor:
        s += "\\node[legG,anchor=north west] at (-0.7,-1.05) {volume de vinaigre versé ; en vert : réactif limitant};\n"
    else:
        s += "\\node[legG,anchor=north west] at (-0.7,-0.5) {volume de vinaigre versé (même masse de bicarbonate)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_ballons"] = ballons()
FIGURES["ex6_cor"] = ballons(cor=True)


# ====================================================================== exercice 7 : effets thermiques mesurés
T7 = [("A", "acide\\\\chlorhydrique\\\\+ soude", 20, 27), ("B", "bicarbonate\\\\+ acide\\\\citrique", 20, 13),
      ("C", "zinc +\\\\sulfate\\\\de cuivre", 20, 26)]


def thermo7(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (l, titre, t0, t1) in enumerate(T7):
        x = 3.0 * i
        coul = "red!65" if t1 > t0 else "blue!55"
        s += becher_thermo(x, t0, t1, f"{l} : {titre}", coul)
        if cor:
            s += f"\\node[{'legR' if t1 > t0 else 'legB'},anchor=north] at ({x:.2f},-1.5) {{{'exothermique' if t1 > t0 else 'endothermique'}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_thermo"] = thermo7()
FIGURES["ex7_cor"] = thermo7(cor=True)


# ====================================================================== exercice 8 : fer et dioxygène
N8 = {"Fe": 0.40, "O2": 0.40}          # 4 Fe + 3 O2 -> 2 Fe2O3
X8 = min(N8["Fe"] / 4, N8["O2"] / 3)
FIN8 = {"Fe": N8["Fe"] - 4 * X8, "O2": N8["O2"] - 3 * X8, "Fe2O3": 2 * X8}
FIGURES["en8_fer"] = un_diagramme([("Fe", N8["Fe"]), ("$\\mathrm{O_2}$", N8["O2"])], 0.4, "état initial (mol)", k=4.0)
FIGURES["ex8_cor"] = deux_diagrammes([("Fe", N8["Fe"]), ("$\\mathrm{O_2}$", N8["O2"])],
                                     [("Fe", FIN8["Fe"]), ("$\\mathrm{O_2}$", FIN8["O2"]), ("$\\mathrm{Fe_2O_3}$", FIN8["Fe2O3"])], 0.4, k=4.0)


# ====================================================================== exercice 9 : Python (2 A + B -> C)
N9 = {"A": 4.0, "B": 1.5}
X9 = min(N9["A"] / 2, N9["B"] / 1)
FIN9 = {"A": N9["A"] - 2 * X9, "B": N9["B"] - X9}
FIGURES["en9_initial"] = un_diagramme([("A", N9["A"]), ("B", N9["B"])], 4.0, "état initial (mol)", k=0.45)
FIGURES["ex9_cor"] = deux_diagrammes([("A", N9["A"]), ("B", N9["B"])], [("A", FIN9["A"]), ("B", FIN9["B"]), ("C", X9)], 4.0, k=0.45, decal=3.4)


# ====================================================================== exercice 10 : briquet (butane)
N10_BUTANE = 0.010         # mol ; 2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O


def briquet(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!15,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (0,0) rectangle (0.8,1.8);\n"
    s += "\\fill[otNavy!35] (0.06,0.06) rectangle (0.74,0.9);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (0,1.8) rectangle (0.8,2.1);\n"
    s += "\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] (0.4,2.1) .. controls (0.58,2.3) and (0.48,2.55) .. (0.4,2.75) .. controls (0.32,2.55) and (0.22,2.3) .. (0.4,2.1);\n"
    s += "\\node[leg,anchor=north] at (0.4,-0.05) {butane $\\mathrm{C_4H_{10}}$};\n"
    if cor:
        s += ("\\node[legV,anchor=west,align=left] at (1.2,1.4) {$\\mathrm{2\\,C_4H_{10} + 13\\,O_2 \\rightarrow 8\\,CO_2 + 10\\,H_2O}$\\\\"
              "C : $2 \\times 4 = 8$ et $8$\\\\H : $2 \\times 10 = 20$ et $10 \\times 2 = 20$\\\\O : $13 \\times 2 = 26$ et $8 \\times 2 + 10 = 26$};\n")
    else:
        s += "\\node[leg,anchor=west,align=left] at (1.2,1.4) {$\\mathrm{\\ldots\\,C_4H_{10} + \\ldots\\,O_2 \\rightarrow \\ldots\\,CO_2 + \\ldots\\,H_2O}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_briquet"] = briquet()
FIGURES["ex10_cor"] = briquet(cor=True)


# ====================================================================== exercice 11 : voiture à hydrogène
M11_H2 = 5.0          # kg ; m(H) = 1,67e-27 kg ; NA = 6,02e23


def voiture(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.7pt,rounded corners=10pt] (0,0) rectangle (2.6,1.1);\n"
    s += "\\node[leg] at (1.3,0.55) {réservoir :\\\\$5{,}0$ kg de $\\mathrm{H_2}$};\n"
    s += "\\draw[fl] (2.7,0.55) -- (3.3,0.55);\n"
    s += "\\filldraw[fill=otGreenDark!8,draw=otGreenDark,line width=0.7pt,rounded corners=3pt] (3.4,0) rectangle (5.9,1.1);\n"
    s += "\\node[leg] at (4.65,0.55) {pile à\\\\combustible};\n"
    s += "\\draw[fl] (6.0,0.55) -- (6.7,0.55);\n\\node[leg,anchor=west] at (6.8,0.55) {eau};\n"
    s += "\\draw[fl] (4.65,1.8) -- (4.65,1.2);\n\\node[leg,anchor=south] at (4.65,1.8) {dioxygène de l’air};\n"
    if cor:
        n = M11_H2 / (2 * 1.67e-27) / 6.02e23
        s += (f"\\node[legV,anchor=north west,align=left] at (-0.1,-0.25) {{$\\mathrm{{2\\,H_2 + O_2 \\rightarrow 2\\,H_2O}}$\\\\"
              f"$n(\\mathrm{{H_2}}) = 2{{,}}5 \\times 10^{{3}}$ mol\\\\$n(\\mathrm{{O_2}}) = 1{{,}}2 \\times 10^{{3}}$ mol\\\\eau : $45$ kg}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en11_voiture"] = voiture()
FIGURES["ex11_cor"] = voiture(cor=True)


# ====================================================================== exercice 12 : coussin gonflable (airbag)
M12_AZOTURE = 65e-3       # kg de NaN3 ; m(Na) = 3,82e-26 kg ; m(N) = 2,33e-26 kg


def airbag(cor=False):
    s = "\\begin{tikzpicture}\n"
    # vue de profil : colonne de direction, volant (vu par la tranche), coussin qui se déploie vers le conducteur
    s += "\\draw[otInk!55,line width=3pt] (-1.5,-1.1) -- (-0.05,0);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.8pt] (0,0) ellipse (0.14 and 0.95);\n"
    s += "\\filldraw[fill=otNavy!8,draw=otInk!60,line width=0.7pt] (0.1,0.3) .. controls (0.7,1.35) and (2.3,1.2) .. (2.3,0.0) .. controls (2.3,-1.2) and (0.7,-1.35) .. (0.1,-0.3) -- cycle;\n"
    s += "\\draw[rappel] (-0.05,0.85) -- (-0.6,1.25);\n\\node[leg,anchor=east] at (-0.62,1.25) {volant};\n"
    s += "\\node[leg,anchor=north] at (1.2,-1.12) {coussin gonflé\\\\par le diazote};\n"
    s += "\\node[leg,anchor=north west,align=left] at (-1.6,-2.15) {$65$ g d’azoture de sodium $\\mathrm{NaN_3}$\\\\$\\mathrm{\\ldots\\,NaN_3 \\rightarrow \\ldots\\,Na + \\ldots\\,N_2}$};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-1.6,-3.2) {$\\mathrm{2\\,NaN_3 \\rightarrow 2\\,Na + 3\\,N_2}$\\\\"
              "$n(\\mathrm{NaN_3}) = 1{,}00$ mol\\\\$n(\\mathrm{N_2}) = 1{,}50$ mol};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en12_airbag"] = airbag()
FIGURES["ex12_cor"] = airbag(cor=True)


# ====================================================================== reprise du 27/11 (audit) : acide et calcaire, schémas de corrigé
def tube(x, haut=2.2, r=0.3, liquide=1.3, couleur="otNavy!12"):
    s = f"\\fill[{couleur}] ({x - r:.2f},{r:.2f}) -- ({x - r:.2f},{liquide:.2f}) -- ({x + r:.2f},{liquide:.2f}) -- ({x + r:.2f},{r:.2f}) arc[start angle=0,end angle=-180,radius={r}] -- cycle;\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - r:.2f},{haut:.2f}) -- ({x - r:.2f},{r:.2f}) arc[start angle=180,end angle=360,radius={r}] -- ({x + r:.2f},{haut:.2f});\n"
    return s


def bulles(x, pts):
    return "".join(f"\\draw[otInk!50,line width=0.4pt] ({x + dx:.2f},{dy:.2f}) circle (0.05);\n" for dx, dy in pts)


def calcaire():
    """Cours II : l'acide chlorhydrique attaque le calcaire ; le gaz formé trouble l'eau de chaux."""
    s = "\\begin{tikzpicture}\n"
    s += tube(0)
    s += "\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] (-0.18,0.12) -- (0.12,0.08) -- (0.2,0.36) -- (-0.1,0.42) -- cycle;\n"
    s += bulles(0, ((0.0, 0.65), (0.12, 0.9), (-0.1, 1.05), (0.06, 1.2), (-0.14, 0.8)))
    s += "\\filldraw[fill=otInk!20,draw=otInk!60,line width=0.5pt] (-0.34,2.2) rectangle (0.34,2.38);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0.0,2.38) -- (0.0,2.75) -- (3.2,2.75) -- (3.2,0.6);\n"
    s += tube(3.2, liquide=1.25, couleur="white!78!otInk")
    s += bulles(3.2, ((0.0, 0.75), (0.08, 0.95), (-0.06, 1.1)))
    s += "\\node[leg,anchor=north] at (0,-0.05) {calcaire dans\\\\l’acide :\\\\effervescence};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.05) {eau de chaux :\\\\elle se trouble};\n"
    s += "\\node[legG,anchor=south] at (1.6,2.8) {tube à dégagement};\n"
    return s + "\\end{tikzpicture}"


def detonation():
    """Ex. 1 Q2 : on approche une flamme de l'ouverture du tube : petite détonation, c'est du dihydrogène."""
    s = "\\begin{tikzpicture}\n"
    s += tube(0, haut=2.0, liquide=0.9)
    s += "\\draw[otInk!55,line width=1.6pt] (-0.1,0.15) -- (0.1,0.6);\n"
    s += bulles(0, ((0.0, 0.7), (0.1, 0.8), (-0.08, 0.6)))
    s += "\\draw[otOrange!85!black,line width=1.0pt] (0.55,2.6) -- (1.3,3.1);\n"
    s += "\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] (0.55,2.6) .. controls (0.42,2.45) and (0.38,2.3) .. (0.3,2.2) .. controls (0.5,2.25) and (0.62,2.42) .. (0.55,2.6);\n"
    for a in (100, 130, 160):
        s += f"\\draw[red!70!black,line width=0.7pt] (0,2.15) ++({a}:0.35) -- ++({a}:0.25);\n"
    s += "\\node[legR,anchor=east] at (-0.55,2.6) {« pop » : petite détonation};\n"
    s += "\\node[leg,anchor=north] at (0,-0.05) {flamme approchée\\\\de l’ouverture};\n"
    s += "\\node[legV,anchor=west,align=left] at (1.0,1.2) {le gaz formé\\\\est du dihydrogène};\n"
    return s + "\\end{tikzpicture}"


def bougie_verre():
    """Ex. 3 Q4 : sous un verre retourné, la flamme consomme le dioxygène de l'air enfermé puis s'éteint."""
    s = "\\begin{tikzpicture}\n"
    for k, eteinte in enumerate((False, True)):
        x = 4.0 * k
        s += f"\\filldraw[fill=otOrange!12,draw=otInk!60,line width=0.6pt] ({x - 0.2:.2f},0) rectangle ({x + 0.2:.2f},0.8);\n"
        s += f"\\draw[otInk!80,line width=0.8pt] ({x:.2f},0.8) -- ({x:.2f},0.92);\n"
        if not eteinte:
            s += (f"\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] ({x:.2f},0.92) .. controls ({x + 0.13:.2f},1.07) "
                  f"and ({x + 0.07:.2f},1.27) .. ({x:.2f},1.4) .. controls ({x - 0.07:.2f},1.27) and ({x - 0.13:.2f},1.07) .. ({x:.2f},0.92);\n")
        else:
            s += f"\\draw[otInk!35,line width=0.8pt] ({x:.2f},0.95) .. controls ({x + 0.15:.2f},1.15) and ({x - 0.15:.2f},1.3) .. ({x:.2f},1.5);\n"
        s += f"\\draw[otInk!70,line width=0.8pt] ({x - 0.75:.2f},0) -- ({x - 0.75:.2f},1.9) -- ({x + 0.75:.2f},1.9) -- ({x + 0.75:.2f},0);\n"
        s += f"\\draw[otInk!80,line width=1.0pt] ({x - 1.1:.2f},0) -- ({x + 1.1:.2f},0);\n"
    s += "\\node[leg,anchor=north] at (0,-0.08) {la flamme consomme\\\\le dioxygène};\n"
    s += "\\node[leg,anchor=north] at (4.0,-0.08) {plus assez de\\\\dioxygène : elle s’éteint};\n"
    s += "\\draw[otInk!60,line width=0.9pt,-{Stealth[length=2.2mm]}] (1.1,1.0) -- (2.9,1.0);\n"
    return s + "\\end{tikzpicture}"


def energie_becher(endo):
    """Ex. 7 : A exothermique, l'énergie va au milieu ; B endothermique, l'énergie est prise au milieu (et à la main)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!12] (-0.6,0.03) rectangle (0.6,0.8);\n\\draw[otInk!70,line width=0.8pt] (-0.6,1.4) -- (-0.6,0) -- (0.6,0) -- (0.6,1.4);\n"
    coul = "blue!60" if endo else "red!65"
    for a, (x1, y1) in enumerate(((-0.7, 0.5), (0.7, 0.5), (0.0, -0.1))):
        x2, y2 = (x1 * 2.0, y1 if a < 2 else -0.75)
        if a == 2:
            x2 = 0.0
        if endo:
            s += f"\\draw[{coul},line width=1.1pt,-{{Stealth[length=2.3mm]}}] ({x2:.2f},{y2:.2f}) -- ({x1:.2f},{y1:.2f});\n"
        else:
            s += f"\\draw[{coul},line width=1.1pt,-{{Stealth[length=2.3mm]}}] ({x1:.2f},{y1:.2f}) -- ({x2:.2f},{y2:.2f});\n"
    if endo:
        s += "\\node[legB,anchor=north] at (0,-0.85) {B : la transformation prend de l’énergie\\\\au mélange, au bécher et à la main :\\\\la main se refroidit};\n"
    else:
        s += "\\node[legR,anchor=north] at (0,-0.85) {A : l’énergie cédée par la transformation\\\\réchauffe la solution, le bécher et l’air};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_calcaire"] = calcaire()
FIGURES["ex1_cor2"] = detonation()
FIGURES["ex3_cor2"] = bougie_verre()
FIGURES["ex7_cor3"] = energie_becher(False)
FIGURES["ex7_cor4"] = energie_becher(True)
