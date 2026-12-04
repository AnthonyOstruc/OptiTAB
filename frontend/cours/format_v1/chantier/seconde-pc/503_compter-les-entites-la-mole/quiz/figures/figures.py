# -*- coding: utf-8 -*-
r"""Figures du quiz « Compter les entités : la mole » (physique-chimie Seconde, notion 503).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Molécules en modèle compact avec les couleurs du cours (../../figures/figures.py : sphere, balance, tas, COULEURS) ;
chaînes de calcul verticales (boîtes reliées par des flèches, opération écrite à droite de la flèche) ; tableaux de
contributions des atomes. Valeurs relues par verif_quiz.py (POINTS). Énoncés sans vert ; largeur ≤ 6,5 cm ;
aucun texte posé sur un trait ; atomes dessinés sans respecter l'échelle.
"""
import importlib.util
from math import cos, radians, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig503_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
sphere, balance, tas = _cours.sphere, _cours.balance, _cours.tas

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  atome/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1.5pt},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flO/.style={otOrange!80!black,line width=0.9pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.55):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def rappel(x0, y0, x1, y1, t, st="leg", ancre="west"):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n" + noeud(x1 + (0.04 if ancre == "west" else 0), y1, t, st, ancre)


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), st_corps="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = st_corps
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def vchaine(items, ops, larg=4.0, dy=1.2, x=0.0, y=0.0):
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches, opération à droite."""
    s = ""
    for k, t in enumerate(items):
        yk = y - dy * k
        s += bvert(x, yk, t, larg) if k == len(items) - 1 else boite(x, yk, t, w=larg)
    for k, op in enumerate(ops):
        y0, y1 = y - dy * k - 0.33, y - dy * (k + 1) + 0.33
        s += fleche(x, y0, x, y1, "flV")
        s += noeud(x + 0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def sci(v, ch=3):
    """Écriture scientifique française pour les figures : 1{,}06 \\times 10^{-25}."""
    e = 0
    while abs(v) >= 10:
        v /= 10
        e += 1
    while abs(v) < 1:
        v *= 10
        e -= 1
    return f"{v:.{ch - 1}f}".replace(".", "{,}") + f" \\times 10^{{{e}}}"


# ====================================================================== données (relues par verif_quiz.py)
NA = 6.02e23
M = {"H": 1.67e-27, "He": 6.65e-27, "C": 1.99e-26, "N": 2.33e-26, "O": 2.66e-26, "Ne": 3.35e-26, "Mg": 4.04e-26,
     "Al": 4.48e-26, "Si": 4.66e-26, "S": 5.32e-26, "Ar": 6.63e-26, "Ti": 7.95e-26, "Zn": 1.09e-25, "Ag": 1.79e-25,
     "Pb": 3.44e-25}
ELECTRON = 9.11e-31


def m_ent(formule):
    return sum(k * M[el] for el, k in formule.items())


# ====================================================================== molécules en modèle compact
def so2(x, y):
    a = radians(30)
    return (sphere(x - 0.58 * cos(a), y - 0.58 * sin(a), 0.36, "O") + sphere(x + 0.58 * cos(a), y - 0.58 * sin(a), 0.36, "O")
            + sphere(x, y + 0.05, 0.42, "S"))


def n2o(x, y):
    return sphere(x - 0.62, y, 0.36, "N") + sphere(x, y, 0.36, "N") + sphere(x + 0.6, y, 0.37, "O")


def ethane(x, y):
    s = ""
    for cx, angs in ((x - 0.36, (120, 180, 240)), (x + 0.36, (60, 0, -60))):
        for a in angs:
            s += sphere(cx + 0.5 * cos(radians(a)), y + 0.5 * sin(radians(a)), 0.25, "H")
    return s + sphere(x - 0.36, y, 0.38, "C") + sphere(x + 0.36, y, 0.38, "C")


# ====================================================================== quiz 1
# a1 : dioxyde de soufre
_m = so2(0, 0)
_e = _m + rappel(0.22, 0.38, 0.95, 0.75, "atome de soufre") + rappel(0.78, -0.45, 0.95, -0.75, "atome d’oxygène")
_e += noeud(0, -0.85, "molécule $\\mathrm{SO_2}$", "legN", "north")
FIGURES["a1_enonce"] = fig(_e)
_c = _m + rappel(0.22, 0.38, 0.95, 0.75, "S : $5{,}32 \\times 10^{-26}$ kg") + rappel(0.78, -0.45, 0.95, -0.75, "O : $2{,}66 \\times 10^{-26}$ kg")
_c += noeud(0, -0.85, "molécule $\\mathrm{SO_2}$", "legN", "north")
_c += notes(-1.0, -1.4, [("$m = 5{,}32 \\times 10^{-26} + 2 \\times 2{,}66 \\times 10^{-26}$", LV),
                         (f"$m = 10{{,}}64 \\times 10^{{-26}} = {sci(m_ent({'S': 1, 'O': 2}))}$ kg", LV)])
FIGURES["a1_corrige"] = fig(_c)
POINTS["a1"] = {"m": m_ent({"S": 1, "O": 2})}

# a2 : atome et ion magnésium
_c = f"\\shade[ball color=gray!45] (0,0) circle (0.42);\n\\shade[ball color=gray!45] (3.2,0) circle (0.42);\n"
_c += noeud(3.68, 0.38, "$2+$", "legO", "west")
_c += fleche(0.65, 0, 2.55, 0, "flO") + noeud(1.6, 0.12, "perd $2$ électrons", "petit,text=" + OR, "south")
_c += noeud(0, -0.55, "atome Mg\\\\$4{,}04 \\times 10^{-26}$ kg", "leg", "north")
_c += noeud(3.2, -0.55, "ion $\\mathrm{Mg^{2+}}$\\\\$\\approx 4{,}04 \\times 10^{-26}$ kg", "legV", "north")
_perdu = 2 * ELECTRON
_c += notes(-0.45, -1.6, [(f"électrons perdus : ${sci(_perdu)}$ kg", "legG"),
                          ("soit $0{,}0045\\,\\%$ de la masse : négligeable", LV)])
FIGURES["a2_corrige"] = fig(_c)
POINTS["a2"] = {"perdu": _perdu, "rapport": _perdu / M["Mg"]}

# a3 : ruban de magnésium sur une balance
_r = "\\draw[gray!70,line width=1.3pt,line join=round] (-0.6,0.66) -- (-0.42,0.86) -- (-0.24,0.66) -- (-0.06,0.86) -- (0.12,0.66) -- (0.3,0.86) -- (0.48,0.66) -- (0.6,0.8);\n"
FIGURES["a3_enonce"] = fig(balance(0, 0, "$1{,}50$ g", "ruban de magnésium") + _r)
_N3 = 1.50e-3 / M["Mg"]
FIGURES["a3_corrige"] = fig(vchaine(["$m = 1{,}50 \\times 10^{-3}$ kg", f"$N = {sci(_N3)}$ atomes"],
                                    ["$\\div\\ 4{,}04 \\times 10^{-26}$ kg"], larg=3.6))
POINTS["a3"] = {"N": _N3}

# a4 : quatre échantillons de 2,0 g
_ech = [("hélium", "He"), ("magnésium", "Mg"), ("titane", "Ti"), ("argent", "Ag")]
_N4 = {el: 2.0e-3 / M[el] for _, el in _ech}
_lig = [["$2{,}0$ g de", "$m_{\\text{atome}}$ (kg)", "$N$"]]
_lig += [[nom, f"${sci(M[el])}$", f"${sci(_N4[el], 2)}$"] for nom, el in _ech]
_t, _w, _b = tableau(_lig, [2.3, 2.3, 1.9], h=0.5, verts={(i, 2) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("atome plus lourd : moins d’atomes dans $2{,}0$ g", "legG")]))
POINTS["a4"] = _N4

# a5 : vitamine C
_VC = {"C": 6, "H": 8, "O": 6}
_lig = [["atome", "nombre", "masse (kg)"]]
_lig += [[el, f"${k}$", f"${sci(k * M[el])}$"] for el, k in _VC.items()]
_lig += [["molécule", f"${sum(_VC.values())}$", f"${sci(m_ent(_VC))}$"]]
_t, _w, _b = tableau(_lig, [1.9, 1.6, 2.6], h=0.5, verts={(4, 1), (4, 2)})
_N5 = 2.50e-4 / m_ent(_VC)
FIGURES["a5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [(f"$N = 2{{,}}50 \\times 10^{{-4}} \\div {sci(m_ent(_VC))}$", "legG"),
                                                        (f"$N = {sci(_N5)}$ molécules", LV)], pas=0.5))
POINTS["a5"] = {"m": m_ent(_VC), "N": _N5, "atomes": sum(_VC.values()), "part_H": 8 * M["H"] / m_ent(_VC)}

# ====================================================================== quiz 2
# b1 : 1,50 mol d'hélium = une mole et demie
_c = ""
for x0, x1, nom in ((0, 2.0, "$1$ mol"), (2.3, 3.3, "$0{,}50$ mol")):
    _c += f"\\draw[{VD},fill=otGreen!12,line width=0.7pt,rounded corners=3pt] ({f(x0)},0) rectangle ({f(x1)},0.8);\n"
    _nc = round((x1 - x0) * 4)                      # points sur une grille légèrement décalée : même densité
    for i in range(_nc):
        for j in range(3):
            xx = x0 + (i + 0.5) * (x1 - x0) / _nc + 0.06 * ((i * 7 + j * 3) % 3 - 1)
            yy = 0.17 + 0.23 * j + 0.04 * ((i * 5 + j) % 3 - 1)
            _c += f"\\fill[otNavy] ({f(xx)},{f(yy)}) circle (0.04);\n"
    _c += noeud((x0 + x1) / 2, -0.08, nom, "legV", "north")
_c += noeud(1.0, 0.92, "$6{,}02 \\times 10^{23}$ atomes", "legG", "south")
_c += notes(-0.2, -0.75, [("$n = \\dfrac{9{,}03 \\times 10^{23}}{6{,}02 \\times 10^{23}} = 1{,}50$ mol", LV)])
FIGURES["b1_corrige"] = fig(_c)
POINTS["b1"] = {"n": 9.03e23 / NA}

# b2 : protoxyde d'azote
_c = n2o(0, 0)
_c += noeud(-0.31, 0.45, "$2$ atomes N", "legV", "south")
_c += noeud(0.6, -0.45, "$1$ atome O", "legG", "north west")
_c += notes(-1.3, -1.05, [("$1$ mol de $\\mathrm{N_2O}$ : $6{,}02 \\times 10^{23}$ molécules", "legG"),
                          ("donc $2$ mol d’atomes N", LV),
                          (f"$N(\\mathrm{{N}}) = 2 \\times 6{{,}}02 \\times 10^{{23}} = {sci(2 * NA)}$", LV)])
FIGURES["b2_corrige"] = fig(_c)
POINTS["b2"] = {"N_azote": 2 * NA}

# b3 : plaque de zinc
_N = 4.36e-3 / M["Zn"]
FIGURES["b3_corrige"] = fig(vchaine(["$m = 4{,}36 \\times 10^{-3}$ kg", f"$N = {sci(_N)}$", f"$n = {sci(_N / NA)}$ mol"],
                                    ["$\\div\\ 1{,}09 \\times 10^{-25}$ kg", "$\\div\\ 6{,}02 \\times 10^{23}$"], larg=3.6))
POINTS["b3"] = {"N": _N, "n": _N / NA}

# b4 : médaille d'argent
_N = 0.15 * NA
_m = _N * M["Ag"]
FIGURES["b4_corrige"] = fig(vchaine(["$n = 0{,}15$ mol", f"$N = {sci(_N)}$", f"$m = {sci(_m)}$ kg $= {round(_m * 1000)}$ g"],
                                    ["$\\times\\ 6{,}02 \\times 10^{23}$", "$\\times\\ 1{,}79 \\times 10^{-25}$ kg"], larg=4.3))
POINTS["b4"] = {"N": _N, "m": _m, "sans_NA": 0.15 * M["Ag"]}

# b5 : caféine
_mc = 3.22e-25
_N = 8.0e-5 / _mc
_lig = [["grandeur", "valeur"], ["$m$", "$8{,}0 \\times 10^{-5}$ kg"], ["$N$", f"${sci(_N, 2)}$"], ["$n$", f"${sci(_N / NA, 2)}$ mol"]]
_t, _w, _b = tableau(_lig, [2.0, 3.0], h=0.5, verts={(3, 1)})
FIGURES["b5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("eau : molécule $11$ fois plus légère", "legO"),
                                                        ("donc $11$ fois plus de molécules", "legG")], pas=0.5))
_eau = m_ent({"H": 2, "O": 1})
POINTS["b5"] = {"N": _N, "n": _N / NA, "rapport_eau": _mc / _eau, "m_cafeine": m_ent({"C": 8, "H": 10, "N": 4, "O": 2}), "m_eau": _eau}

# ====================================================================== quiz 3
# c1 : une mole de néon
_m = NA * M["Ne"]
FIGURES["c1_corrige"] = fig(vchaine(["$1$ atome : $3{,}35 \\times 10^{-26}$ kg", f"$1$ mol : ${sci(_m)}$ kg $= {_m * 1000:.1f}$ g".replace(".", "{,}")],
                                    ["$\\times\\ 6{,}02 \\times 10^{23}$"], larg=4.6))
POINTS["c1"] = {"m": _m, "erreur_div": M["Ne"] / NA}

# c2 : une mole de plomb, une mole d'aluminium
_c = tas(0, 0, "otInk!45", larg=0.72, haut=0.62) + tas(2.9, 0, "otInk!18", larg=0.55, haut=0.48)
_mp, _ma = NA * M["Pb"], NA * M["Al"]
_c += noeud(0, -0.08, f"plomb\\\\$1$ mol : ${round(_mp * 1000)}$ g", "leg", "north")
_c += noeud(2.9, -0.08, f"aluminium\\\\$1$ mol : ${_ma * 1000:.1f}$ g".replace(".", "{,}"), "leg", "north")
_c += notes(-0.95, -1.05, [("même nombre d’atomes : $6{,}02 \\times 10^{23}$", LV),
                           ("un atome Pb pèse environ $8$ atomes Al", "legG")], pas=0.5)
FIGURES["c2_corrige"] = fig(_c)
POINTS["c2"] = {"Pb": _mp, "Al": _ma, "rapport": M["Pb"] / M["Al"]}

# c3 : éthane
_ET = {"C": 2, "H": 6}
FIGURES["c3_enonce"] = fig(ethane(0, 0) + noeud(0, -0.62, "molécule d’éthane", "legN", "north"))
_lig = [["atome", "nombre", "masse (kg)"]]
_lig += [[el, f"${k}$", f"${sci(k * M[el])}$"] for el, k in _ET.items()]
_lig += [["molécule", f"${sum(_ET.values())}$", f"${sci(m_ent(_ET))}$"]]
_t, _w, _b = tableau(_lig, [1.9, 1.6, 2.6], h=0.5, verts={(3, 2)})
_m = NA * m_ent(_ET)
FIGURES["c3_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [(f"$1$ mol : $6{{,}}02 \\times 10^{{23}} \\times {sci(m_ent(_ET))}$ kg", "legG"),
                                                        (f"$1$ mol : ${sci(_m)}$ kg $= {_m * 1000:.1f}$ g".replace(".", "{,}"), LV)], pas=0.5))
POINTS["c3"] = {"m_entite": m_ent(_ET), "m_mole": _m, "un_H": NA * (2 * M["C"] + M["H"]), "C_seul": NA * 2 * M["C"],
                "H_faux": NA * (2 * M["C"] + 6 * 1.67e-26)}

# c4 : quatre gaz
_gaz = [("dihydrogène", "\\mathrm{H_2}", {"H": 2}), ("hélium", "\\mathrm{He}", {"He": 1}),
        ("diazote", "\\mathrm{N_2}", {"N": 2}), ("argon", "\\mathrm{Ar}", {"Ar": 1})]
_lig = [["gaz", "entité", "masse de $1$ mol"]]
_mm = {}
for nom, form, comp in _gaz:
    _mm[nom] = NA * m_ent(comp) * 1000
    _fmt = f"{_mm[nom]:.2f}" if _mm[nom] < 10 else f"{_mm[nom]:.1f}"
    _lig.append([nom, f"${form}$", f"${_fmt}$ g".replace(".", "{,}")])
_t, _w, _b = tableau(_lig, [2.35, 1.25, 2.85], h=0.5, verts={(i, 2) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$\\mathrm{H_2}$ et $\\mathrm{N_2}$ : $2$ atomes par molécule", "legO")]))
POINTS["c4"] = _mm

# c5 : programme du silicium
_rows = []
for n in (0.5, 1, 2):
    _N = n * NA
    _rows.append((n, _N, _N * M["Si"] * 1000))
_lig = [["\\texttt{n}", "\\texttt{N}", "\\texttt{m} (g)", "affichage"]]
_lig += [[f"${str(n).replace('.', '{,}')}$", f"${sci(N_)}$", f"${round(mg, 1)}$".replace(".", "{,}"), f"\\texttt{{{n} {round(mg, 1)}}}"]
         for n, N_, mg in _rows]
_t, _w, _b = tableau(_lig, [0.85, 2.05, 1.25, 1.95], h=0.5, verts={(i, 3) for i in range(1, 4)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$n$ double : la masse double", LV),
                                                        ("\\texttt{m * 1000} : des kilogrammes aux grammes", "legG")], pas=0.5))
POINTS["c5"] = {"lignes": [f"{n} {round(mg, 1)}" for n, _, mg in _rows]}

# ====================================================================== épreuve : le gaz d'un briquet
_BU = {"C": 4, "H": 10}


def briquet(x, y, niveau):
    s = f"\\draw[otNavy,fill=white,line width=0.7pt,rounded corners=2pt] ({f(x - 0.2)},{f(y + 0.6)}) rectangle ({f(x + 0.2)},{f(y + 1.45)});\n"
    s += f"\\fill[otSky!80!otNavy!30,rounded corners=1pt] ({f(x - 0.15)},{f(y + 0.65)}) rectangle ({f(x + 0.15)},{f(y + 0.65 + niveau)});\n"
    s += f"\\draw[otInk!60,fill=otInk!25,line width=0.6pt] ({f(x - 0.2)},{f(y + 1.45)}) rectangle ({f(x + 0.2)},{f(y + 1.7)});\n"
    return s


_c = balance(0, 0, "$18{,}40$ g", "avant") + briquet(0, 0, 0.6)
_c += balance(3.1, 0, "$15{,}50$ g", "après") + briquet(3.1, 0, 0.32)
_c += fleche(1.15, 0.95, 1.95, 0.95, "fl") + noeud(1.55, 1.07, "allumages", "petit", "south")
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"avant": 18.40, "apres": 15.50}

# x1 : formule développée du butane
_c = ""
_xs = [0, 0.8, 1.6, 2.4]
for i, x in enumerate(_xs):
    _c += f"\\node[atome] (C{i}) at ({f(x)},0) {{C}};\n\\node[atome,text=otMuted] (Hh{i}) at ({f(x)},0.75) {{H}};\n"
    _c += f"\\node[atome,text=otMuted] (Hb{i}) at ({f(x)},-0.75) {{H}};\n"
    _c += f"\\draw[otInk!70,line width=0.7pt] (C{i}) -- (Hh{i});\n\\draw[otInk!70,line width=0.7pt] (C{i}) -- (Hb{i});\n"
    if i:
        _c += f"\\draw[otInk!70,line width=0.7pt] (C{i - 1}) -- (C{i});\n"
_c += "\\node[atome,text=otMuted] (Hg) at (-0.8,0) {H};\n\\node[atome,text=otMuted] (Hd) at (3.2,0) {H};\n"
_c += "\\draw[otInk!70,line width=0.7pt] (Hg) -- (C0);\n\\draw[otInk!70,line width=0.7pt] (C3) -- (Hd);\n"
_c += notes(-0.95, -1.15, [("$4$ atomes C + $10$ atomes H = $14$ atomes", LV)])
FIGURES["x1_corrige"] = fig(_c)
POINTS["x1"] = {"C": 4, "H": 2 * 4 + 2}

# x2 : masse d'une molécule de butane
_lig = [["atome", "nombre", "masse (kg)"]]
_lig += [[el, f"${k}$", f"${sci(k * M[el])}$"] for el, k in _BU.items()]
_lig += [["molécule", f"${sum(_BU.values())}$", f"${sci(m_ent(_BU))}$"]]
_t, _w, _b = tableau(_lig, [1.9, 1.6, 2.6], h=0.5, verts={(3, 2)})
FIGURES["x2_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$1{,}67 \\times 10^{-26}$ : même puissance que $7{,}96 \\times 10^{-26}$", "legO")]))
POINTS["x2"] = {"m": m_ent(_BU)}

# x3 : molécules libérées
_ml = (18.40 - 15.50) * 1e-3
_N = _ml / m_ent(_BU)
_c = noeud(0, 0.35, "$18{,}40 - 15{,}50 = 2{,}90$ g", "legG", "south")
_c += vchaine(["$m = 2{,}90 \\times 10^{-3}$ kg", f"$N = {sci(_N)}$ molécules"], ["$\\div\\ 9{,}63 \\times 10^{-26}$ kg"], larg=4.5)
FIGURES["x3_corrige"] = fig(_c)
POINTS["x3"] = {"m": _ml, "N": _N, "avant": 18.40e-3 / m_ent(_BU), "apres": 15.50e-3 / m_ent(_BU)}

# x4 : molécules et atomes en moles
_n = _N / NA
_c = boite(0, 0, f"$N = {sci(_N)}$", w=3.3)
_c += fleche(0, -0.33, 0, -0.87, "flV") + noeud(0.15, -0.6, "$\\div\\ N_A$", "cel", "west")
_c += bvert(0, -1.2, f"$n(\\mathrm{{C_4H_{{10}}}}) = {sci(_n)}$ mol", 4.4)
_c += fleche(-0.6, -1.53, -1.5, -2.07, "flV") + noeud(-1.45, -1.72, "$\\times\\ 4$", "cel", "east")
_c += fleche(0.6, -1.53, 1.5, -2.07, "flV") + noeud(1.45, -1.72, "$\\times\\ 10$", "cel", "west")
_c += bvert(-1.5, -2.4, f"$n(\\mathrm{{C}}) = {4 * _n:.3f}$ mol".replace(".", "{,}"), 2.8)
_c += bvert(1.6, -2.4, f"$n(\\mathrm{{H}}) = {10 * _n:.3f}$ mol".replace(".", "{,}"), 2.8)
FIGURES["x4_corrige"] = fig(_c)
POINTS["x4"] = {"N": _N, "n": _n, "nC": 4 * _n, "nH": 10 * _n}

# x5 : masse d'un briquet neuf
_N = 0.12 * NA
_m = _N * m_ent(_BU)
FIGURES["x5_corrige"] = fig(vchaine(["$n = 0{,}12$ mol", f"$N = {sci(_N)}$", f"$m = {sci(_m)}$ kg $\\approx {_m * 1000:.1f}$ g".replace(".", "{,}")],
                                    ["$\\times\\ 6{,}02 \\times 10^{23}$", "$\\times\\ 9{,}63 \\times 10^{-26}$ kg"], larg=4.4))
POINTS["x5"] = {"N": _N, "m": _m}

# x6 : propane contre butane
_np, _nb = 2.90 / 44.0, 2.90 / 58.0
_c = ""
for i, (nom, v, rem, tx) in enumerate((("propane", _np, "otGreen!22", VD), ("butane", _nb, "otInk!10", "otInk"))):
    y = -0.62 * i
    _c += noeud(1.3, y, nom, f"cel,text={tx}", "east")
    _c += f"\\filldraw[fill={rem},draw=otInk!50,line width=0.5pt] (1.4,{f(y - 0.21)}) rectangle ({f(1.4 + v * 45)},{f(y + 0.21)});\n"
    _c += noeud(1.48 + v * 45, y, f"${v:.4f}$ mol".replace(".", "{,}"), f"cel,text={tx}", "west")
_c += notes(-0.1, -1.0, [("même masse, $2{,}90$ g : les molécules", "legG"), ("plus légères sont plus nombreuses", LV)], pas=0.5)
FIGURES["x6_corrige"] = fig(_c)
POINTS["x6"] = {"propane": _np, "butane": _nb, "M_propane": NA * m_ent({"C": 3, "H": 8}) * 1000, "M_butane": NA * m_ent(_BU) * 1000}

# x7 : part du carbone dans la masse d'une molécule
_pc = 4 * M["C"] / m_ent(_BU)
_L = 5.0
_c = f"\\filldraw[fill=otGreen!22,draw=otInk!55,line width=0.6pt] (0,0) rectangle ({f(_L * _pc)},0.45);\n"
_c += f"\\filldraw[fill=otInk!8,draw=otInk!55,line width=0.6pt] ({f(_L * _pc)},0) rectangle ({f(_L)},0.45);\n"
_c += noeud(_L * _pc / 2, 0.55, f"carbone : ${round(_pc * 100)}\\,\\%$", "legV", "south")
_c += noeud(_L * (1 + _pc) / 2, 0.55, f"H : ${round((1 - _pc) * 100)}\\,\\%$", "leg", "south")
_c += noeud(_L / 2, -0.08, "masse d’une molécule : $9{,}63 \\times 10^{-26}$ kg", "legG", "north")
_c += notes(-0.1, -0.7, [(f"$1$ mol : ${NA * m_ent(_BU) * 1000:.1f}$ g".replace(".", "{,}"), LV),
                         ("$2{,}90$ g $\\div$ $58{,}0$ g $= 0{,}0500$ mol", LV)], pas=0.5)
FIGURES["x7_corrige"] = fig(_c)
POINTS["x7"] = {"part_C": _pc, "M": NA * m_ent(_BU) * 1000}

# x8 : déroulé du programme des pesées
_rows = []
for p in (18.40, 17.24, 15.50):
    mk = (18.40 - p) / 1000
    nn = mk / 9.63e-26 / NA
    _rows.append((p, mk, nn))


def _kg(v):
    return "$0$" if v == 0 else f"${sci(v)}$"


_lig = [["\\texttt{p}", "\\texttt{m} (kg)", "\\texttt{n} (mol)", "affichage"]]
_lig += [[f"${p:.2f}$".replace(".", "{,}"), _kg(mk), ("$0$" if nn == 0 else f"${nn:.4f}$".replace(".", "{,}")), f"\\texttt{{{p} {round(nn, 3)}}}"] for p, mk, nn in _rows]
_t, _w, _b = tableau(_lig, [1.05, 1.95, 1.4, 1.85], h=0.5, verts={(i, 3) for i in range(1, 4)})
FIGURES["x8_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("\\texttt{n} : quantité libérée, pas restante", "legO")]))
POINTS["x8"] = {"lignes": [f"{p} {round(nn, 3)}" for p, _, nn in _rows]}
