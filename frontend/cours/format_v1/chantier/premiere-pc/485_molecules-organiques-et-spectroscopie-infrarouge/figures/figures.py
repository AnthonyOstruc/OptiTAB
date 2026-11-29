# -*- coding: utf-8 -*-
"""Figures de la notion « Molécules organiques et spectroscopie infrarouge » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Formules semi-développées dessinées à partir de descriptions (groupes, liaisons simples ou doubles, groupe
caractéristique surligné) ; spectres infrarouges calculés (somme de bandes gaussiennes, nombre d'onde décroissant).
"""
from math import hypot

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  grp/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1pt},
}
"""

FIGURES = {}
LECT = r"otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt"
TRAIT = "otInk,line width=0.9pt"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


# ====================================================================== formules semi-développées
def demi(txt):
    """Demi-largeur et demi-hauteur approchées d'un groupe d'atomes écrit en LaTeX."""
    n = len(txt.replace("_", "").replace("$", "").replace("\\mathrm", "").replace("{", "").replace("}", ""))
    return 0.07 + 0.12 * n, 0.19


def formule(at, li, dx=0.0, dy=0.0, groupes=(), couleur="otOrange"):
    """at : dict id -> (texte, x, y) ; li : (a, b, ordre) ; groupes : liste de (ids, étiquette) surlignés."""
    s = ""
    P = {k: (x + dx, y + dy) for k, (t, x, y) in at.items()}
    for ids, lab in groupes:
        xs = [P[i][0] for i in ids]
        ys = [P[i][1] for i in ids]
        ws = [demi(at[i][0])[0] for i in ids]
        x0 = min(x - w for x, w in zip(xs, ws)) - 0.1
        x1 = max(x + w for x, w in zip(xs, ws)) + 0.1
        y0, y1 = min(ys) - 0.3, max(ys) + 0.3
        s += f"\\filldraw[fill={couleur}!12,draw={couleur}!70,line width=0.6pt,rounded corners=4pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
        if lab:
            s += f"\\node[legO,anchor=north] at ({(x0 + x1) / 2:.3f},{y0 - 0.02:.3f}) {{{lab}}};\n"
    for k, (t, x, y) in at.items():
        X, Y = P[k]
        s += f"\\node[grp] at ({X:.3f},{Y:.3f}) {{{t}}};\n"
    for a, b, n in li:
        (xa, ya), (xb, yb) = P[a], P[b]
        L = hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L

        def sortie(t, u):
            w, h = demi(t)
            tx = w / abs(u[0]) if abs(u[0]) > 1e-9 else 1e9
            ty = h / abs(u[1]) if abs(u[1]) > 1e-9 else 1e9
            return min(tx, ty) + 0.05

        ra, rb = sortie(at[a][0], (ux, uy)), sortie(at[b][0], (ux, uy))
        x0, y0, x1, y1 = xa + ux * ra, ya + uy * ra, xb - ux * rb, yb - uy * rb
        nx, ny = -uy, ux
        for o in ({1: [0], 2: [-0.05, 0.05], 3: [-0.075, 0, 0.075]}[n]):
            s += f"\\draw[{TRAIT}] ({x0 + nx * o:.3f},{y0 + ny * o:.3f}) -- ({x1 + nx * o:.3f},{y1 + ny * o:.3f});\n"
    return s


C3, C2, CH, C, OH, O, H = r"$\mathrm{CH_3}$", r"$\mathrm{CH_2}$", r"$\mathrm{CH}$", r"$\mathrm{C}$", r"$\mathrm{OH}$", r"$\mathrm{O}$", r"$\mathrm{H}$"
MOL = {
    "ethanol": ({"a": (C3, 0, 0), "b": (C2, 1.15, 0), "c": (OH, 2.25, 0)}, [("a", "b", 1), ("b", "c", 1)], [(["c"], "hydroxyle")]),
    "ethanal": ({"a": (C3, 0, 0), "b": (C, 1.1, 0), "o": (O, 1.1, 0.95), "h": (H, 2.0, 0)},
                [("a", "b", 1), ("b", "o", 2), ("b", "h", 1)], [(["b", "o", "h"], "carbonyle")]),
    "propanone": ({"a": (C3, 0, 0), "b": (C, 1.1, 0), "o": (O, 1.1, 0.95), "c": (C3, 2.2, 0)},
                  [("a", "b", 1), ("b", "o", 2), ("b", "c", 1)], [(["b", "o"], "carbonyle")]),
    "acide": ({"a": (C3, 0, 0), "b": (C, 1.1, 0), "o": (O, 1.1, 0.95), "c": (OH, 2.15, 0)},
              [("a", "b", 1), ("b", "o", 2), ("b", "c", 1)], [(["b", "o", "c"], "carboxyle")]),
    "butane": ({"a": (C3, 0, 0), "b": (C2, 1.15, 0), "c": (C2, 2.3, 0), "d": (C3, 3.45, 0)},
               [("a", "b", 1), ("b", "c", 1), ("c", "d", 1)], []),
    "methylpropane": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "c": (C3, 2.2, 0), "d": (C3, 1.1, -0.95)},
                      [("a", "b", 1), ("b", "c", 1), ("b", "d", 1)], []),
    "methylbutane": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "c": (C2, 2.25, 0), "d": (C3, 3.4, 0), "e": (C3, 1.1, -0.95)},
                     [("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("b", "e", 1)], []),
    "propan1ol": ({"a": (C3, 0, 0), "b": (C2, 1.15, 0), "c": (C2, 2.3, 0), "d": (OH, 3.4, 0)},
                  [("a", "b", 1), ("b", "c", 1), ("c", "d", 1)], [(["d"], "")]),
    "propan2ol": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "c": (C3, 2.2, 0), "d": (OH, 1.1, 0.95)},
                  [("a", "b", 1), ("b", "c", 1), ("b", "d", 1)], [(["d"], "")]),
    "butan2ol": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "c": (C2, 2.25, 0), "d": (C3, 3.4, 0), "e": (OH, 1.1, 0.95)},
                 [("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("b", "e", 1)], [(["e"], "")]),
    "methylpropan1ol": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "c": (C2, 2.25, 0), "d": (OH, 3.35, 0), "e": (C3, 1.1, -0.95)},
                        [("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("b", "e", 1)], [(["d"], "")]),
    "propanal": ({"a": (C3, 0, 0), "b": (C2, 1.15, 0), "c": (C, 2.25, 0), "o": (O, 2.25, 0.95), "h": (H, 3.15, 0)},
                 [("a", "b", 1), ("b", "c", 1), ("c", "o", 2), ("c", "h", 1)], [(["c", "o", "h"], "")]),
    "butanone": ({"a": (C3, 0, 0), "b": (C, 1.1, 0), "o": (O, 1.1, 0.95), "c": (C2, 2.25, 0), "d": (C3, 3.4, 0)},
                 [("a", "b", 1), ("b", "o", 2), ("b", "c", 1), ("c", "d", 1)], [(["b", "o"], "")]),
    "acide_propanoique": ({"a": (C3, 0, 0), "b": (C2, 1.15, 0), "c": (C, 2.25, 0), "o": (O, 2.25, 0.95), "d": (OH, 3.3, 0)},
                          [("a", "b", 1), ("b", "c", 1), ("c", "o", 2), ("c", "d", 1)], [(["c", "o", "d"], "")]),
    "lactique": ({"a": (C3, 0, 0), "b": (CH, 1.1, 0), "e": (OH, 1.1, -0.95), "c": (C, 2.2, 0), "o": (O, 2.2, 0.95),
                  "d": (OH, 3.25, 0)},
                 [("a", "b", 1), ("b", "e", 1), ("b", "c", 1), ("c", "o", 2), ("c", "d", 1)],
                 [(["e"], "hydroxyle"), (["c", "o", "d"], "carboxyle")]),
}


def mol(nom, dx=0.0, dy=0.0, surligne=True, titre=None, yt=None, couleur="otOrange"):
    at, li, gr = MOL[nom]
    s = formule(at, li, dx, dy, gr if surligne else (), couleur)
    if titre:
        xs = [p[1] for p in at.values()]
        ys = [p[2] for p in at.values()]
        y = yt if yt is not None else min(ys) - 0.75
        s += f"\\node[legN,anchor=north,align=center] at ({dx + (min(xs) + max(xs)) / 2:.3f},{dy + y:.3f}) {{{titre}}};\n"
    return s


def grille(liste, ncol, px, py, yt=None):
    s = ""
    for k, (nom, titre, surl) in enumerate(liste):
        r, c = divmod(k, ncol)
        s += mol(nom, dx=c * px, dy=-r * py, surligne=surl, titre=titre, yt=yt)
    return s


FIGURES["c_familles"] = tikz(grille([("ethanol", "éthanol : un alcool", True), ("ethanal", "éthanal : un aldéhyde", True),
                                     ("propanone", "propanone : une cétone", True),
                                     ("acide", "acide éthanoïque :\\\\un acide carboxylique", True)], 2, 4.1, 2.6, yt=-0.95))


def c_squelettes():
    s = mol("butane", titre="butane : chaîne linéaire", yt=-0.75)
    s += mol("methylpropane", dy=-2.0, titre="méthylpropane : chaîne ramifiée", yt=-1.3)
    import math
    at, li = {}, []
    for k in range(6):
        a = math.radians(90 + 60 * k)
        at[f"c{k}"] = (C2, 1.0 * math.cos(a), 1.0 * math.sin(a))
    for k in range(6):
        li.append((f"c{k}", f"c{(k + 1) % 6}", 1))
    s += formule(at, li, dx=5.6, dy=-1.1)
    s += "\\node[legN,anchor=north] at (5.6,-2.45) {cyclohexane :\\\\chaîne cyclique};\n"
    return tikz(s)


FIGURES["c_squelettes"] = c_squelettes()


def numerote(nom, nums, dx=0.0, dy=0.0, titre=None, yt=None, surligne=False, cote=1):
    """nums : dict id -> numéro affiché au-dessus (cote=1) ou au-dessous (cote=-1) du groupe."""
    s = mol(nom, dx, dy, surligne=surligne, titre=titre, yt=yt)
    at = MOL[nom][0]
    for k, n in nums.items():
        t, x, y = at[k]
        s += f"\\node[legO,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({dx + x:.3f},{dy + y + 0.38 * cote:.3f}) {{{n}}};\n"
    return s


FIGURES["c_nomenclature"] = tikz(
    numerote("methylbutane", {"a": 1, "b": 2, "c": 3, "d": 4}, titre="2-méthylbutane : chaîne principale de 4 carbones,\\\\groupe méthyl sur le carbone 2", yt=-1.35),
    numerote("butan2ol", {"a": 1, "b": 2, "c": 3, "d": 4}, dy=-3.8, titre="butan-2-ol : groupe OH sur le carbone 2", yt=-0.85,
             surligne=True, cote=-1))


# ====================================================================== spectres infrarouges
def spectre(bandes, notes=(), largeur=7.0, hauteur=4.4, titre=None):
    """bandes : (σ, profondeur en %, largeur) ; notes : (σ, transmittance du texte, texte, ancre).
    L'axe horizontal porte -σ, pour que le nombre d'onde décroisse vers la droite avec l'axe des T à gauche."""
    expr = "96" + "".join(f"-{p}*exp(-((-x-{c})/{w})^2)" for c, p, w in bandes)
    corps = f"\\addplot[otNavy,line width=1.0pt,domain=-4000:-500,samples=700] {{{expr}}};\n"
    for sig, T, txt, anc in notes:
        corps += f"\\node[legV,anchor={anc},fill=white,inner sep=1pt,align=center] at (axis cs:{-sig},{T}) {{{txt}}};\n"
    titre_opt = f"title={{{titre}}}, title style={{font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text=otMuted}}, " if titre else ""
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, " + titre_opt +
        f"width={largeur}cm, height={hauteur}cm, xmin=-4000, xmax=-500, ymin=0, ymax=105, "
        "xtick={-4000,-3500,-3000,-2500,-2000,-1500,-1000}, "
        "xticklabels={$4\\,000$,$3\\,500$,$3\\,000$,$2\\,500$,$2\\,000$,$1\\,500$,$1\\,000$,$500$}, "
        "ytick={0,20,...,100}, minor x tick num=1, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\sigma$ (cm$^{-1}$)}, ylabel={$T$ (\\%)}]\n" + corps + "\\end{axis}\n")


EMPREINTE = [(1450, 22, 14), (1380, 18, 10), (1100, 25, 18), (900, 20, 15), (800, 12, 12)]
SP = {
    "ethanol": [(3350, 62, 170), (2970, 48, 35), (2890, 30, 25), (1050, 62, 22), (1090, 40, 18), (880, 35, 14), (1380, 22, 12), (1450, 20, 14)],
    "propanol": [(3340, 60, 170), (2960, 55, 35), (2880, 38, 25), (1060, 58, 22), (970, 30, 14), (1460, 25, 14), (1380, 18, 10)],
    "acide": [(3000, 50, 330), (1712, 80, 28), (1290, 52, 25), (1410, 28, 15), (940, 25, 30), (630, 20, 20)],
    "propanone": [(3005, 15, 30), (2925, 12, 25), (1716, 82, 24), (1360, 60, 14), (1222, 55, 20), (1420, 28, 14), (530, 25, 15)],
    "propanal": [(2985, 40, 35), (2900, 28, 25), (2820, 22, 14), (2720, 22, 14), (1730, 82, 24), (1460, 25, 14), (1390, 28, 12), (1100, 22, 18)],
    "butane": [(2962, 70, 30), (2875, 55, 25), (1465, 35, 14), (1380, 25, 10), (970, 15, 15), (740, 12, 12)],
    "lactique": [(3200, 55, 380), (1725, 80, 28), (1220, 50, 25), (1125, 42, 20), (1045, 35, 18), (1460, 22, 14)],
}

FIGURES["c_ir_ethanol"] = spectre(SP["ethanol"], [(3350, 28, "O–H (alcool) :\\\\bande large", "north"),
                                                  (2930, 40, "C–H", "north"), (1050, 28, "C–O", "north")],
                                  titre="éthanol")
FIGURES["c_ir_acide"] = spectre(SP["acide"], [(3000, 40, "O–H (acide) :\\\\très large", "north"),
                                             (1660, 14, "C=O : fine\\\\et intense", "west")], titre="acide éthanoïque")
FIGURES["c_ir_propanone"] = spectre(SP["propanone"], [(1670, 14, "C=O", "west"), (3950, 80, "pas de bande O–H", "north west")],
                                    titre="propanone")
FIGURES["en6_ir"] = spectre(SP["propanol"])
FIGURES["ex6_cor"] = spectre(SP["propanol"], [(3340, 30, "O–H lié :\\\\alcool", "north"), (2920, 38, "C–H", "north"),
                                             (1060, 30, "C–O", "north")])
FIGURES["en7_ir"] = spectre(SP["propanal"])
FIGURES["ex7_cor"] = spectre(SP["propanal"], [(1680, 14, "C=O", "west"), (2770, 50, "C–H de\\\\l’aldéhyde", "north"),
                                             (3950, 80, "pas de\\\\O–H", "north west")])
FIGURES["en9_ir"] = spectre(SP["acide"])
FIGURES["ex9_cor"] = spectre(SP["acide"], [(3000, 40, "O–H acide :\\\\très large", "north"), (1662, 14, "C=O", "west")])
FIGURES["en10_avant"] = spectre(SP["ethanol"], titre="vin frais")
FIGURES["en10_apres"] = spectre(SP["acide"], titre="vinaigre (extrait sec)")
FIGURES["en11_A"] = spectre(SP["propanone"], titre="spectre A")
FIGURES["en11_B"] = spectre(SP["propanol"][:0] + [(3350, 60, 170), (2970, 52, 35), (2885, 30, 25), (1130, 50, 20), (950, 35, 15),
                                                 (1380, 25, 12), (1460, 22, 14)], titre="spectre B")
FIGURES["en12_ir"] = spectre(SP["lactique"])
FIGURES["ex12_cor"] = spectre(SP["lactique"], [(3200, 35, "O–H (alcool\\\\et acide) :\\\\très large", "north"),
                                              (1675, 14, "C=O", "west")])
FIGURES["en8_butane"] = spectre(SP["butane"], titre="butane")


# ====================================================================== formules des exercices
FIGURES["en1_formules"] = tikz(grille([("butane", "A", False), ("propan2ol", "B", False), ("propanal", "C", False)], 2, 4.7, 2.7))
FIGURES["en2_familles"] = tikz(grille([("propan1ol", "A", False), ("butanone", "B", False), ("acide_propanoique", "C", False),
                                       ("propanal", "D", False), ("methylbutane", "E", False)], 2, 4.7, 2.7))
FIGURES["ex2_cor"] = tikz(grille([("propan1ol", "A : alcool", True), ("butanone", "B : cétone", True),
                                  ("acide_propanoique", "C : acide carboxylique", True), ("propanal", "D : aldéhyde", True),
                                  ("methylbutane", "E : alcane, aucun groupe", False)], 2, 4.9, 2.9))
FIGURES["en3_alcanes"] = tikz(grille([("butane", "A", False), ("methylpropane", "B", False), ("methylbutane", "C", False)], 2, 4.9, 2.9))
FIGURES["ex3_cor"] = tikz(numerote("butane", {"a": 1, "b": 2, "c": 3, "d": 4}, titre="A : butane", yt=-0.75),
                          numerote("methylpropane", {"a": 1, "b": 2, "c": 3}, dx=4.9, titre="B : méthylpropane", yt=-1.35),
                          numerote("methylbutane", {"a": 1, "b": 2, "c": 3, "d": 4}, dy=-2.75, titre="C : 2-méthylbutane", yt=-1.35))
FIGURES["en4_alcools"] = tikz(grille([("propan1ol", "A", False), ("propan2ol", "B", False), ("butan2ol", "C", False),
                                      ("methylpropan1ol", "D", False)], 2, 5.0, 2.6))
FIGURES["ex4_cor"] = tikz(numerote("propan1ol", {"a": 3, "b": 2, "c": 1}, titre="A : propan-1-ol", yt=-0.85, surligne=True, cote=-1),
                          numerote("propan2ol", {"a": 1, "b": 2, "c": 3}, dx=5.0, titre="B : propan-2-ol", yt=-0.85, surligne=True, cote=-1),
                          numerote("butan2ol", {"a": 1, "b": 2, "c": 3, "d": 4}, dy=-2.9, titre="C : butan-2-ol", yt=-0.85, surligne=True, cote=-1),
                          numerote("methylpropan1ol", {"a": 3, "b": 2, "c": 1}, dx=5.0, dy=-2.9, titre="D : 2-méthylpropan-1-ol",
                                   yt=-1.35, surligne=True))
FIGURES["ex5_cor"] = tikz(grille([("propanal", "propanal", True), ("butanone", "butanone", True),
                                  ("acide_propanoique", "acide propanoïque", True), ("butan2ol", "butan-2-ol", True)], 2, 5.0, 2.6))
FIGURES["en12_lactique"] = tikz(mol("lactique", surligne=False, titre="acide lactique", yt=-1.5))
FIGURES["ex12_groupes"] = tikz(mol("lactique", surligne=True, titre="deux groupes caractéristiques", yt=-1.9))
FIGURES["ex11_cor"] = tikz(mol("propan2ol", titre="propan-2-ol (alcool) :\\\\spectre B", yt=-0.85),
                           "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.85,0) -- (4.25,0);\n"
                           "\\node[legN,anchor=south] at (3.55,0.12) {oxydation};\n",
                           mol("propanone", dx=5.15, titre="propanone (cétone) :\\\\spectre A", yt=-0.85))


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 10, question 4 : éthanol et acide éthanoïque, groupes caractéristiques surlignés
FIGURES["ex10_groupes_cor"] = tikz(grille([("ethanol", "éthanol", True),
                                           ("acide", "acide éthanoïque", True)], 2, 4.1, 2.6, yt=-0.95))
