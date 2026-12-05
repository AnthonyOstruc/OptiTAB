# -*- coding: utf-8 -*-
r"""Figures du quiz « Les constituants de l'atome » (physique-chimie 3e, notion 519).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Atomes dessinés particule par particule avec la fonction atome(Z, N) du cours (proton rouge, neutron gris,
électron bleu) ; verif_quiz.py recompte les boules dans le code TikZ. Les modèles sont « sans échelle », comme dans
le cours. Échelle des tailles de b4 en puissances de 10 (0,42 cm par facteur 10), positions recalculées par
verif_quiz.py. Énoncés sans vert ; largeur ≤ 6,8 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
from math import cos, log10, pi, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig519_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
atome, legende, couches = _cours.atome, _cours.legende, _cours.couches
C_P, C_N, C_E = _cours.C_P, _cours.C_N, _cours.C_E

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"

# Données relues par verif_quiz.py
DONNEES = {
    "a1": (5, 6),            # atome dessiné (Z, N)
    "a2": (7, 7),
    "a3": (15, 16),          # phosphore 31
    "a5": (4, 5),            # atome de l'énoncé (non nommé)
    "c1": (2, 2),
    "b2": (39, 19),          # potassium 39 : (A, Z)
    "b3": [(24, 12), (26, 12)],
    "b5": {"balle_cm": 4, "rapport": 100000},
    "c2": {"A": 19, "Z": 9, "m_nucleon": 1.67},          # × 10⁻²⁷ kg
    "c3": {"m_atome": 3.2e-26, "electrons": 9, "m_e": 9.11e-31},
    "c4": {"Z": 20, "charge": 2},
    "c5": {"Z": 16, "gagnes": 2},
    "zn": {"Z": 30, "A": 66, "d_atome": 2.7e-10, "d_noyau": 1e-14, "m_nucleon": 1.67e-27, "perdus": 2},
}
# b4 : (objet, mantisse, exposant) dans l'ordre croissant
B4 = [
    ("noyau d’hydrogène", 1.7, -15),
    ("atome de potassium", 4.5, -10),
    ("virus de la grippe", 1, -7),
    ("globule rouge", 7, -6),
    ("grain de sable fin", 2, -4),
]
KB4 = 0.42          # cm par facteur 10
SANS_ECHELLE = _cours.SANS_ECHELLE


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


FLV = f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}"


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def pile(items, larg, dy=1.0, h=0.56, etiquettes=()):
    """Boîtes empilées reliées par des flèches ; la dernière en vert. etiquettes : texte à droite de chaque flèche."""
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, h=h, vert=(k == len(items) - 1))
    for k in range(len(items) - 1):
        s += fleche(0, -dy * k - h / 2, 0, -dy * (k + 1) + h / 2, FLV)
        if k < len(etiquettes) and etiquettes[k]:
            s += noeud(0.2, -dy * k - dy / 2, etiquettes[k], LN, "west")
    return s


def coche(x, y):
    return (f"\\draw[{VD},line width=1.2pt,line join=round] ({f(x - .11)},{f(y + .01)}) -- ({f(x - .03)},{f(y - .08)}) "
            f"-- ({f(x + .12)},{f(y + .13)});\n")


def croix(x, y):
    return (f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y - .09)}) -- ({f(x + .09)},{f(y + .09)});\n"
            f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y + .09)}) -- ({f(x + .09)},{f(y - .09)});\n")


def verdicts(lignes, dy=0.56):
    s = ""
    for k, (t, ok) in enumerate(lignes):
        y = -dy * k
        s += (coche if ok else croix)(0, y)
        s += noeud(0.3, y, t, LV if ok else LO, "west")
    return s


def electron(Z, i, j):
    """Position de l'électron j de la couche i, comme dans atome() du cours."""
    k = couches(Z)[i]
    R = 0.75 + 0.42 * i
    a = pi / 2 + 2 * pi * j / k + 0.35 * i
    return R * cos(a), R * sin(a)


def rayon_atome(Z):
    return 0.75 + 0.42 * (len(couches(Z)) - 1) + 0.18


# ====================================================================== quiz 1
def a1():
    Z, N = DONNEES["a1"]
    s = atome(0, 0, Z, N)
    s += rappel(0.18, 0.18, 1.62, 0.85) + noeud(1.67, 0.85, "noyau : protons\\\\et neutrons", LV, "west")
    ex, ey = electron(Z, 1, 2)
    s += rappel(ex + 0.06, ey - 0.03, 1.62, -0.55) + noeud(1.67, -0.55, "électrons :\\\\autour du noyau", LN, "west")
    s += noeud(0, -rayon_atome(Z) - 0.12, "schéma sans échelle", LG, "north")
    return fig(s)


def a2():
    Z, N = DONNEES["a2"]
    R = 0.75 + 0.42
    a = 10 * pi / 180
    s = atome(0, 0, Z, N)
    s += rappel(R * cos(a), R * sin(a), 1.62, 0.75) + noeud(1.67, 0.75, "pointillés : un simple\\\\repère du dessin", LO, "west")
    s += notes(-rayon_atome(Z), -rayon_atome(Z) - 0.15, [("électrons : répartis autour du noyau,", LV),
                                                         ("sans trajet précis", LV)])
    return fig(s)


def a3():
    Z, N = DONNEES["a3"]
    r = rayon_atome(Z)
    s = atome(0, 0, Z, N)
    s += notes(-r, -r - 0.15, [(f"${Z}$ protons : charge $+{Z}\\,e$", LN), (f"${N}$ neutrons : aucune charge", LG),
                               (f"atome neutre : ${Z}$ électrons", LV), (f"charge des électrons : $-{Z}\\,e$", LV)])
    return fig(s)


def a4():
    s, _, bas = tableau([["particule", "charge"], ["proton", "$+e$"], ["électron", "$-e$"], ["neutron", "aucune"],
                         ["noyau d’azote", "$7 \\times (+e) = +7\\,e$"]], [2.8, 3.6], verts={(1, 1), (2, 1), (3, 1), (4, 1)})
    s += notes(0, bas - 0.12, [("les $7$ neutrons n’ajoutent aucune charge", LN)])
    return fig(s)


def a5(cor=False):
    Z, N = DONNEES["a5"]
    r = rayon_atome(Z)
    s = atome(0, 0, Z, N)
    if not cor:
        s += legende(1.85, 0.4)
        s += noeud(0, -r - 0.12, "schéma sans échelle", LG, "north")
        return fig(s)
    s += notes(1.7, 0.95, [(f"${Z}$ protons : $+{Z}\\,e$", LN), (f"${N}$ neutrons : $0$", LG),
                           (f"${Z}$ électrons : $-{Z}\\,e$", LN), ("total : $0$", LV)])
    s += notes(-r, -r - 0.15, [("neutre : autant d’électrons", LV), (f"que de protons (${Z}$ et ${Z}$)", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ====================================================================== quiz 2
def b1():
    c = 1.7
    s = f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.8pt] (0,0) rectangle ({c},{c});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{11}}{{13}}\\selectfont,text={VD},anchor=north west,inner sep=1.5pt] at (0.05,{f(c - 0.05)}) {{14}};\n"
    s += f"\\node[font=\\otRegular\\fontsize{{22}}{{26}}\\selectfont,text=otNavy] at ({f(c / 2)},0.82) {{Si}};\n"
    s += noeud(c / 2, 0.25, "silicium", LG)
    s += rappel(0.68, 1.45, 2.05, 1.45) + noeud(2.1, 1.45, "numéro atomique $Z = 14$", LV, "west")
    s += noeud(2.1, 0.95, "$14$ protons dans le noyau", LV, "west")
    s += notes(0, -0.12, [("la case ne donne pas $A$ :", LO), ("ni les neutrons, ni les nucléons", LO)])
    return fig(s)


def b2():
    A, Z = DONNEES["b2"]
    s = noeud(3.1, 0.65, f"${{}}^{{{A}}}_{{{Z}}}\\mathrm{{K}}$", "cel,font=\\otRegular\\fontsize{22}{26}\\selectfont,text=otNavy")
    t, _, bas = tableau([["nombre", "signification"], [f"en haut : $A = {A}$", "nucléons"], [f"en bas : $Z = {Z}$", "protons"],
                         [f"$N = {A} - {Z}$", f"${A - Z}$ neutrons"]], [3.2, 3.0], verts={(3, 0), (3, 1)})
    return fig(s + t)


def b3():
    (A1, Z1), (A2, Z2) = DONNEES["b3"]
    s, _, bas = tableau([["", f"${{}}^{{{A1}}}_{{{Z1}}}\\mathrm{{Mg}}$", f"${{}}^{{{A2}}}_{{{Z2}}}\\mathrm{{Mg}}$"],
                         ["protons ($Z$)", f"${Z1}$", f"${Z2}$"],
                         ["neutrons", f"${A1} - {Z1} = {A1 - Z1}$", f"${A2} - {Z2} = {A2 - Z2}$"]],
                        [2.4, 2.1, 2.1], h=0.6, verts={(1, 1), (1, 2)})
    s += notes(0, bas - 0.12, [("neutrons : $N = A - Z$", LN), ("mêmes protons : même élément", LV),
                               ("neutrons différents : deux isotopes", LV)])
    return fig(s)


def y_b4(m, e):
    return (log10(m) + e + 15) * KB4


def b4():
    haut = 12 * KB4
    s = fleche(0, -0.15, 0, haut + 0.25)
    for k in range(13):
        s += f"\\draw[otNavy,line width=0.5pt] (-0.1,{f(k * KB4)}) -- (0,{f(k * KB4)});\n"
    for rang, (nom, m, e) in enumerate(B4, 1):
        y = y_b4(m, e)
        mant = f"{m}".replace(".", "{,}") if m != int(m) else f"{int(m)}"
        s += f"\\fill[{VD}] (0,{f(y)}) circle (0.06);\n"
        s += noeud(0.2, y, f"{rang}. {nom} : ${mant} \\times 10^{{{e}}}$ m", LV, "west")
    s += noeud(0, haut + 0.32, "plus grand", LG, "south")
    s += noeud(-0.2, -0.2, "un cran : longueur $\\times 10$", LG, "north west")
    return fig(s)


def b5():
    d = DONNEES["b5"]
    s = pile([f"noyau agrandi : balle de ${d['balle_cm']}$ cm", "atome : $4 \\times 100\\,000 = 400\\,000$ cm",
              "$400\\,000$ cm $= 4\\,000$ m $= 4$ km"], 5.6, dy=1.1, etiquettes=["$\\times 100\\,000$", "conversion"])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3
def c1():
    Z, N = DONNEES["c1"]
    s = atome(0, 0, Z, N)
    s += rappel(0.1, 0.1, 1.45, 0.6) + noeud(1.5, 0.6, "noyau : presque\\\\toute la masse", LV, "west")
    ex, ey = electron(Z, 0, 1)
    s += rappel(ex + 0.07, ey, 1.45, -0.6) + noeud(1.5, -0.6, "électrons : le volume,\\\\masse négligeable", LN, "west")
    s += notes(-rayon_atome(Z), -rayon_atome(Z) - 0.3, [("$1$ nucléon $\\approx 1\\,800$ électrons", LN),
                                                       ("schéma sans échelle", LG)])
    return fig(s)


def c2():
    d = DONNEES["c2"]
    s = pile([f"${d['A']}$ nucléons ${{}} \\times 1{{,}}67 \\times 10^{{-27}}$ kg", "$= 31{,}73 \\times 10^{-27}$ kg",
              "$m \\approx 31{,}7 \\times 10^{-27}$ kg"], 5.4)
    s += notes(-2.7, -2.5, [(f"les ${d['Z']}$ électrons sont négligés", LG)])
    return fig(s)


def c3():
    s, _, bas = tableau([["", "masse"], ["atome de fluor", "$\\approx 3{,}2 \\times 10^{-26}$ kg"],
                         ["$9$ électrons", "$\\approx 8{,}2 \\times 10^{-30}$ kg"]], [2.9, 3.4], h=0.55)
    s += notes(0, bas - 0.12, [("rapport : environ $3\\,900$", LV), ("part des électrons : négligeable", LV)])
    return fig(s)


def c4():
    d = DONNEES["c4"]
    Z, q = d["Z"], d["charge"]
    s, _, bas = tableau([["", "atome Ca", "ion Ca$^{2+}$"], ["protons", f"${Z}$", f"${Z}$"],
                         ["électrons", f"${Z}$", f"${Z} - {q} = {Z - q}$"], ["charge", "$0$", f"$+{q}\\,e$"]],
                        [2.2, 1.9, 2.5], verts={(1, 2), (2, 2), (3, 2)})
    s += notes(0, bas - 0.12, [(f"${q}$ électrons perdus : ion positif", LV), ("le noyau ne change pas", LV)])
    return fig(s)


def ion(haut, bas_, fleche_t, notes_):
    s = boite_t(0, 0, haut, 4.6, h=0.9)
    s += fleche(0, -0.45, 0, -1.25, FLV) + noeud(0.2, -0.85, fleche_t, LN, "west")
    s += boite_t(0, -1.7, bas_, 4.6, h=0.9, vert=True)
    s += notes(-2.3, -2.3, notes_)
    return fig(s)


def c5():
    Z, g = DONNEES["c5"]["Z"], DONNEES["c5"]["gagnes"]
    return ion(f"atome S\\\\${Z}$ protons, ${Z}$ électrons", f"ion S$^{{2-}}$\\\\${Z}$ protons, ${Z + g}$ électrons",
               f"$+\\,{g}$ électrons",
               [(f"charge : $+{Z}\\,e - {Z + g}\\,e = -{g}\\,e$", LV), (f"toujours ${Z}$ protons : du soufre,", LN),
                ("pas de l’argon ($18$ protons)", LO)])


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le zinc
ZN = DONNEES["zn"]


def x_contexte():
    s, _, _ = tableau([["donnée", "valeur"], ["élément", "zinc (Zn)"], ["numéro atomique", f"$Z = {ZN['Z']}$"],
                       ["atome étudié", f"zinc 66 ($A = {ZN['A']}$)"], ["diamètre de l’atome", "$2{,}7 \\times 10^{-10}$ m"],
                       ["diamètre du noyau", "$1 \\times 10^{-14}$ m"], ["masse d’un nucléon", "$1{,}67 \\times 10^{-27}$ kg"]],
                      [3.6, 2.95], h=0.56)
    return fig(s)


def x1():
    s = "\\shade[inner color=blue!20,outer color=blue!3] (0,0) circle (1.3);\n"
    s += f"\\shade[ball color=red!55!otInk] (0,0) circle (0.09);\n"
    s += rappel(0.07, 0.07, 1.55, 0.75) + noeud(1.6, 0.75, f"noyau : ${ZN['Z']}$ protons\\\\et ${ZN['A'] - ZN['Z']}$ neutrons", LV, "west")
    s += rappel(0.95, -0.55, 1.55, -0.6) + noeud(1.6, -0.6, f"nuage de ${ZN['Z']}$\\\\électrons", LV, "west")
    s += notes(-1.3, -1.45, [("abandonnés : bille pleine (Dalton),", LO), ("pâte positive (Thomson)", LO),
                             ("schéma sans échelle", LG)])
    return fig(s)


def x2():
    Z, N = ZN["Z"], ZN["A"] - ZN["Z"]
    s, _, _ = tableau([["particules", "nombre", "charge"], ["protons", f"${Z}$", f"$+{Z}\\,e$"], ["neutrons", f"${N}$", "$0$"],
                       ["électrons", f"${Z}$", f"$-{Z}\\,e$"], ["atome", "", "$0$ : neutre"]], [2.3, 1.6, 2.6],
                      verts={(4, 0), (4, 1), (4, 2)})
    return fig(s)


def x3():
    A, Z = ZN["A"], ZN["Z"]
    s = boite_t(0, 0, f"$A = {A}$ nucléons", 2.9) + noeud(1.75, 0, "$-$", "leg") + boite_t(3.5, 0, f"$Z = {Z}$ protons", 2.9)
    s += fleche(0, -0.32, 1.05, -1.08, FLV) + fleche(3.5, -0.32, 2.45, -1.08, FLV)
    s += boite_t(1.75, -1.4, f"$N = {A} - {Z} = {A - Z}$ neutrons", 4.4, vert=True)
    return fig(s)


def x4():
    A, Z = ZN["A"], ZN["Z"]
    s = noeud(0, 0, f"${{}}^{{{A}}}_{{{Z}}}\\mathrm{{Zn}}$", f"cel,font=\\otRegular\\fontsize{{24}}{{28}}\\selectfont,text={VD}")
    s += noeud(1.05, 0.42, f"en haut : $A = {A}$ nucléons", LV, "west")
    s += noeud(1.05, -0.42, f"en bas : $Z = {Z}$ protons", LV, "west")
    s += notes(-0.8, -0.95, [(f"${A - Z}$ en haut ? non : ${A}$,", LO), ("tous les nucléons", LO)])
    return fig(s)


def x5():
    s = pile(["$2{,}7 \\times 10^{-10} \\div (1 \\times 10^{-14})$", "$= 2{,}7 \\times 10^{-10-(-14)} = 2{,}7 \\times 10^{4}$",
              "l’atome est $27\\,000$ fois plus grand"], 6.0)
    return fig(s)


def x6():
    s = pile([f"${ZN['A']}$ nucléons ${{}} \\times 1{{,}}67 \\times 10^{{-27}}$ kg", "$\\approx 110{,}2 \\times 10^{-27}$ kg",
              "$m \\approx 1{,}10 \\times 10^{-25}$ kg"], 5.6)
    s += notes(-2.8, -2.5, [("électrons négligés", LG)])
    return fig(s)


def x7():
    Z, p = ZN["Z"], ZN["perdus"]
    return ion(f"atome Zn\\\\${Z}$ protons, ${Z}$ électrons", f"ion Zn$^{{2+}}$\\\\${Z}$ protons, ${Z - p}$ électrons",
               f"$-\\,{p}$ électrons", [(f"charge : $+{Z}\\,e - {Z - p}\\,e = +{p}\\,e$", LV)])


def x8():
    Z, N, p = ZN["Z"], ZN["A"] - ZN["Z"], ZN["perdus"]
    return fig(verdicts([(f"noyau : ${Z}$ protons, ${N}$ neutrons", True),
                         (f"charge : $+{Z}\\,e - {Z - p}\\,e = +{p}\\,e$", True),
                         ("ion négatif ? non : positif", False),
                         ("masse : presque celle de l’atome", True),
                         (f"${p}$ protons perdus ? non : ${p}$ électrons", False)]))


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
