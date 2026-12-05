# -*- coding: utf-8 -*-
r"""Figures du quiz « La matière dans l'Univers » (physique-chimie 3e, notion 522).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Données des planètes (ordre, familles, masses volumiques), 1 ua, vitesse de la lumière, année-lumière : celles du
cours (figures/figures.py de la notion). Axes à l'échelle : ua (UA_CM cm par ua), puissances de dix (DEC_CM cm
par décade), masses volumiques (RHO_CM cm par g/cm³) ; chaque point est placé à sa valeur et relu par
verif_quiz.py. Énoncés sans vert ; largeur ≤ 6,6 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig522_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
etoile, PLANETES = _cours.etoile, _cours.PLANETES
UA_MKM, C_KMS, AL_KM = _cours.UA_MKM, _cours.C_KMS, 9.5e12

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
VEGA_AL = 25                                   # b1 : distance de Véga (a.l.)
ALTAIR_AL = 16.7                               # b2 : distance d'Altaïr (a.l.)
CERES_UA = 2.77                                # b3 : distance Soleil-Cérès (ua)
TAILLES_B4 = [("Phobos", 2, 4), ("la Lune", 3.5, 6), ("Saturne", 1.2, 8), ("le Soleil", 1.4, 9), ("la Voie lactée", 1, 21)]
B5 = {"atome": -10, "bactérie": -6, "rond_cm": 1}   # tailles en puissances de dix (m) ; taille de l'atome sur l'affiche (cm)
EXO_A5 = {"diametre": 9000, "rho": 5.0}        # exoplanète de a5
RHO_C4 = (1.2, 3)                              # c4 : masse volumique de A (g/cm³), rapport des masses B / A
RHO_C5 = 0.4                                   # c5 : exoplanète peu dense
TITAN = {"m": 1.35e23, "V": 7.2e19, "d_km": 1.44e9, "diam_km": 5150}   # épreuve
RHO_REF = {"glace": 0.92, "eau": 1.0, "roches": 3.0, "fer": 7.9}
UA_CM, DEC_CM, RHO_CM = 1.8, 0.3, 0.75
X8_CM = 0.7  # échelle de x8 (g/cm³ vers cm), plus serrée pour tenir sur un téléphone


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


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


def astre(x, y, r, col):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle ({r});\n"


def axe(x0, x1, y=0):
    return f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"


def tic(x, y=0, h=0.08):
    return f"\\draw[otInk!70,line width=0.5pt] ({f(x)},{f(y + h)}) -- ({f(x)},{f(y - h)});\n"


COUL = {p[0]: p[4] for p in PLANETES}


# ====================================================================== quiz 1 : structures, système solaire
def a1():
    s = ""
    boites = [(0, 0, 6.9, 3.3, "Univers : des milliards de galaxies", "otNavy!4", "otNavy!70", LN),
              (0.25, -0.5, 6.4, 2.55, "galaxie : la Voie lactée", "otNavy!8", "otNavy!70", LN),
              (0.5, -1.0, 5.9, 1.8, "système solaire", "yellow!8", "otOrange!80!black", LO)]
    for x, y, w, h, t, rem, bord, st in boites:
        s += (f"\\filldraw[fill={rem},draw={bord},line width=0.7pt,rounded corners=4pt] ({f(x)},{f(y)}) "
              f"rectangle ({f(x + w)},{f(y - h)});\n")
        s += noeud(x + 0.12, y - 0.06, t, st, "north west")
    s += astre(1.05, -2.15, 0.28, "yellow!70!orange")
    s += noeud(1.45, -1.95, "le Soleil : une étoile parmi", LV, "west")
    s += noeud(1.45, -2.4, "plus de $100$ milliards", LV, "west")
    return fig(s)


def a2():
    s = astre(0, 0, 0.42, "yellow!70!orange") + astre(2.6, 1.1, 0.13, COUL["Vénus"]) + astre(4.9, 0, 0.2, COUL["Terre"])
    s += fleche(0.45, 0.2, 2.42, 1.02, f"{OR},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
    s += fleche(2.78, 1.0, 4.68, 0.12, FLV)
    s += noeud(0, -0.5, "Soleil : étoile,\\\\produit sa lumière", "leg", "north")
    s += noeud(2.6, 1.3, "Vénus : planète", LV, "south")
    s += noeud(4.9, -0.28, "Terre", "leg", "north")
    s += notes(1.35, -1.5, [("Vénus renvoie la lumière", LV), ("du Soleil : pas une étoile", LV)])
    return fig(s)


A3 = [("Bételgeuse", "étoile"), ("Neptune", "planète"), ("Triton", "satellite naturel"), ("M33", "galaxie")]


def a3():
    s, _, bas = tableau([["astre", "sorte"]] + [list(l) for l in A3], [2.4, 3.0], verts={(i, 1) for i in range(1, 5)})
    s += notes(0, bas - 0.12, [("produit sa lumière : étoile", LN), ("tourne autour d’une planète : satellite", LN)])
    return fig(s)


ORDRE_A4 = ["Mercure", "Vénus", "Mars", "Jupiter", "Neptune"]


def a4():
    noms = [p[0] for p in PLANETES]
    s = astre(-0.62, 0, 0.2, "yellow!70!orange") + axe(-0.4, 5.9)
    for k, nom in enumerate(noms):
        x = 0.3 + 0.75 * k
        s += astre(x, 0, 0.08, COUL[nom])
        vise = nom in ORDRE_A4
        st = LV if vise else LG
        lab = nom
        s += noeud(x, 0.2 if k % 2 == 0 else -0.2, lab, st, "south" if k % 2 == 0 else "north")
    s += noeud(3.0, -0.75, "distances non respectées", LG, "north")
    return fig(s)


def a5():
    return fig(verdicts([("$5{,}0$ g/cm$^3$ : comme les telluriques", True), ("surtout du gaz ? non : trop dense", False),
                         ("$9\\,000 < 12\\,760$ km : plus petite", True), ("sa propre lumière ? non : planète", False),
                         ("autour d’une autre étoile : exoplanète", True)]))


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : distances, tailles
def lumiere_etoile(nom, al, ligne_v):
    s = etoile(0, 0) + astre(5.2, 0, 0.2, COUL["Terre"])
    s += fleche(0.4, 0, 4.9, 0, f"otOrange,line width=1.0pt,-{{Stealth[length=2.3mm]}}")
    s += noeud(0, -0.38, nom, "leg", "north") + noeud(5.2, -0.3, "Terre", "leg", "north")
    s += noeud(2.65, 0.1, f"${fr(al) if al % 1 else int(al)}$ a.l.", LN, "south")
    s += notes(0.6, -0.95, ligne_v)
    return s


def b1():
    return fig(lumiere_etoile("Véga", VEGA_AL, [(f"lumière partie il y a ${VEGA_AL}$ ans :", LV),
                                                 ("on voit Véga telle qu’elle était", LV)]))


def b2():
    d = ALTAIR_AL * AL_KM
    return fig(lumiere_etoile("Altaïr", ALTAIR_AL, [("$16{,}7 \\times 9{,}5 \\times 10^{12}$", LN),
                                                     (f"$\\approx {fr(d / 1e14, 2)} \\times 10^{{14}}$ km", LV),
                                                     ("$\\approx 1{,}6 \\times 10^{14}$ km : vrai", LV)]))


def b3():
    s = astre(0, 0, 0.17, "yellow!70!orange") + axe(0.2, 5.6)
    for k in range(4):
        s += (tic(k * UA_CM) if k else "") + noeud(k * UA_CM, -0.22, f"${k}$", "leg", "north")
    s += noeud(0, 0.22, "Soleil", "leg", "south")
    s += noeud(5.6, -0.22, "ua", "leg", "north west")
    s += astre(1 * UA_CM, 0, 0.09, COUL["Terre"]) + noeud(1 * UA_CM, 0.12, "Terre", "leg", "south")
    s += astre(CERES_UA * UA_CM, 0, 0.07, "otInk!55") + noeud(CERES_UA * UA_CM, 0.12, "Cérès", LV, "south")
    s += notes(-0.2, -0.65, [("$1$ ua $= 150$ millions de km", LN), ("$2{,}77 \\times 150 = 415{,}5$", LV),
                             ("soit environ $416$ millions de km", LV)])
    return fig(s)


def b4():
    s = ""
    for k, (nom, a, e) in enumerate(TAILLES_B4):
        t = f"{k + 1}. {nom} : " + (f"${fr(a) if a % 1 else int(a)} \\times 10^{{{e}}}$ m" if a != 1 else f"$10^{{{e}}}$ m")
        s += boite_t(0, -0.85 * k, t, 5.4, h=0.52, vert=True)
    for k in range(len(TAILLES_B4) - 1):
        s += fleche(0, -0.85 * k - 0.26, 0, -0.85 * (k + 1) + 0.26, FLV)
    s += noeud(0, -0.85 * len(TAILLES_B4) + 0.3, "on compare d’abord les exposants", LN, "north")
    return fig(s)


def b5():
    k = B5["bactérie"] - B5["atome"]
    s, w, bas = tableau([["objet", "réel", "affiche"], ["atome", f"$10^{{{B5['atome']}}}$ m", "$1$ cm"],
                         ["bactérie", f"$10^{{{B5['bactérie']}}}$ m", "$100$ m"]], [1.7, 1.7, 1.7], verts={(2, 2)})
    s += (f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(w + 0.1)},-0.75) to[bend left=50] ({f(w + 0.1)},-1.25);\n")
    s += noeud(w + 0.4, -1.0, f"$\\times 10^{{{k}}}$", LV, "west")
    s += notes(0, bas - 0.12, [(f"$-6 - (-10) = {k}$ : $10^{{{k}}}$ fois plus grande", LV),
                               ("$10^{4}$ cm $= 10\\,000$ cm $= 100$ m", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : éléments, masses volumiques
def c1():
    s = boite_t(0, 0, "Big Bang : H et He", 3.5, h=0.55) + boite_t(0, -1.2, "étoiles : C, N, O, Fe…", 3.5, h=0.55)
    s += fleche(0, -0.28, 0, -0.92)
    s += noeud(1.95, 0, "hydrogène de l’eau", LV, "west")
    s += noeud(1.95, -1.2, "oxygène de l’eau", LN, "west")
    s += notes(-1.75, -1.75, [("H$_2$O : son hydrogène date du Big Bang", LV)])
    return fig(s)


def c2():
    return fig(verdicts([("hydrogène de l’eau ? non : Big Bang", False), ("calcium des os : étoiles", True),
                         ("silicium du sable : étoiles", True), ("hydrogène de CH$_4$ ? non : Big Bang", False),
                         ("fer du noyau terrestre : étoiles", True)]))


def c3():
    s = etoile(0, 0) + fleche(0.4, 0, 1.9, 0, f"otOrange,line width=1.0pt,-{{Stealth[length=2.3mm]}}")
    s += noeud(0, -0.38, "étoile lointaine", "leg", "north")
    s += boite_t(3.85, 0, "analyse de sa lumière", 3.8, h=0.55)
    s += notes(-0.7, -1.0, [("on y trouve H, He, C, O, Fe…", LN), ("les mêmes éléments que sur Terre", LV)])
    return fig(s)


def c4():
    rho_a, k = RHO_C4
    s = "\\filldraw[fill=otSky,draw=otNavy,line width=0.7pt] (0,0) circle (0.6);\n"
    s += "\\filldraw[fill=otNavy!14,draw=otNavy,line width=0.7pt] (2.4,0) circle (0.6);\n"
    s += noeud(0, 0, "A", "cel") + noeud(2.4, 0, "B", "cel")
    s += noeud(0, -0.7, "masse $m$", "leg", "north") + noeud(2.4, -0.7, f"masse ${k}\\,m$", "leg", "north")
    s += notes(-0.6, -1.3, [("même diamètre : même volume", LN), (f"masse $\\times {k}$ : $\\rho \\times {k}$", LV),
                            (f"${fr(rho_a)} \\times {k} = {fr(rho_a * k)}$ g/cm$^3$", LV)])
    return fig(s)


def x_rho(r, k=RHO_CM):
    return r * k


def echelle_rho(points, rmax, k=RHO_CM):
    """Axe des masses volumiques (g/cm³) à l'échelle k cm par g/cm³ ;
    points = (texte, valeur, style, hauteur de l'étiquette[, ancre])."""
    s = axe(0, x_rho(rmax, k) + 0.3)
    for v in range(0, rmax + 1):
        s += tic(x_rho(v, k)) + noeud(x_rho(v, k), -0.12, f"${v}$", "leg", "north")
    s += noeud(x_rho(rmax, k) + 0.3, -0.12, "g/cm$^3$", "leg", "north west")
    for t, r, st, y, *anc in points:
        s += f"\\fill[otInk] ({f(x_rho(r, k))},0) circle (0.05);\n" + rappel(x_rho(r, k), 0.05, x_rho(r, k), y)
        s += noeud(x_rho(r, k), y, t, st, anc[0] if anc else "south")
    return s


def c5():
    s = echelle_rho([(f"exoplanète : ${fr(RHO_C5)}$", RHO_C5, LV, 0.85, "south west"), ("eau : $1$", RHO_REF["eau"], LN, 0.3, "south west")], rmax=6)
    s += f"\\fill[otNavy!35] ({f(x_rho(4))},-0.05) rectangle ({f(x_rho(5.5))},0.05);\n"
    s += noeud(x_rho(4.75), 0.12, "telluriques", LN, "south")
    s += notes(0, -0.65, [(f"${fr(RHO_C5)} < 1$ : moins dense que l’eau", LV), ("surtout des gaz légers, comme Saturne", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : direction Titan
def x_contexte():
    s, _, _ = tableau([["Titan", "satellite de Saturne"], ["diamètre", "$5\\,150$ km"], ["masse", "$1{,}35 \\times 10^{23}$ kg"],
                       ["volume", "$7{,}2 \\times 10^{19}$ m$^3$"], ["atmosphère", "N$_2$ : $95\\ \\%$ ; CH$_4$ : $5\\ \\%$"],
                       ["Terre-Saturne", "$1{,}44 \\times 10^{9}$ km"]], [2.8, 3.6], h=0.55)
    return fig(s)


def x1():
    s = "\\fill[yellow!20!brown!25] (0,0) circle (0.72);\n\\fill[white] (0,0) circle (0.5);\n"
    s += astre(0, 0, 0.36, COUL["Saturne"])
    s += "\\draw[orbite,dashed] (0,0) circle (1.2);\n"
    s += astre(0.849, 0.849, 0.1, "orange!60!brown")
    s += f"\\draw[otNavy,line width=0.8pt,-{{Stealth[length=2mm]}}] (1.2,0) arc[start angle=0,end angle=35,radius=1.2];\n"
    s += notes(1.55, 1.05, [("Titan tourne", LV), ("autour de Saturne :", LV), ("satellite naturel", LV)])
    s += notes(-1.25, -1.35, [("Saturne et ses anneaux (vue de dessus)", "leg"), ("distances non respectées", LG)], pas=0.45)
    return fig(s)


def x2():
    s, _, bas = tableau([["telluriques", "géantes gazeuses"], ["Mercure, Vénus,", "Jupiter, Saturne,"], ["Terre, Mars", "Uranus, Neptune"]],
                        [2.9, 3.2], verts={(1, 1), (2, 1)})
    s += notes(0, bas - 0.12, [("Saturne : très grosse, surtout du gaz", LV)])
    return fig(s)


def x3():
    t = TITAN["d_km"] / C_KMS
    s = astre(0, 0, 0.2, COUL["Terre"]) + astre(5.3, 0, 0.3, COUL["Saturne"])
    s += fleche(0.3, 0, 4.9, 0, "flN")
    s += noeud(0, -0.3, "Terre", "leg", "north") + noeud(5.3, -0.38, "Saturne", "leg", "north")
    s += noeud(2.6, 0.1, "$d = 1{,}44 \\times 10^{9}$ km", LN, "south")
    s += notes(0.2, -0.85, [("$t = \\dfrac{d}{c} = \\dfrac{1{,}44 \\times 10^{9}}{3{,}0 \\times 10^{5}}$", LV),
                            (f"$t = {int(t):,}$ s, soit ${int(t / 60)}$ min".replace(",", "\\,"), LV)], pas=1.0)
    return fig(s)


def x4():
    n = TITAN["d_km"] / (UA_MKM * 1e6)
    k = 0.6
    s = astre(0, 0, 0.12, COUL["Terre"]) + astre(n * k, 0, 0.2, COUL["Saturne"]) + axe(0.15, n * k + 0.5)
    for i in range(1, int(n) + 1):
        s += tic(i * k)
    s += noeud(0, -0.2, "Terre", "leg", "north") + noeud(n * k, -0.25, "Saturne", "leg", "north")
    s += noeud(0.5 * k, 0.12, "$1$ ua", LN, "south")
    s += notes(0, -0.8, [("$1$ ua $= 1{,}5 \\times 10^{8}$ km", LN), (f"$1{{,}}44 \\times 10^{{9}} \\div 1{{,}}5 \\times 10^{{8}} = {fr(n)}$ ua", LV)])
    return fig(s)


def x5():
    e0, e1 = -10, 7
    s = axe(0, (e1 - e0) * DEC_CM + 0.35)
    for e in range(e0, e1 + 1):
        s += tic((e - e0) * DEC_CM, h=0.05)
    for e in (e0, 0, e1):
        s += noeud((e - e0) * DEC_CM, -0.1, f"$10^{{{e}}}$", "leg", "north")
    s += noeud((e1 - e0) * DEC_CM + 0.35, -0.1, "m", "leg", "north west")
    s += f"\\fill[otInk] (0,0) circle (0.05);\n\\fill[otInk] ({f((e1 - e0) * DEC_CM)},0) circle (0.05);\n"
    s += noeud(0, 0.12, "CH$_4$", "leg", "south west") + noeud((e1 - e0) * DEC_CM, 0.12, "Titan", "leg", "south east")
    s += (f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] (0.1,0.62) -- ({f((e1 - e0) * DEC_CM - 0.1)},0.62);\n")
    s += noeud((e1 - e0) * DEC_CM / 2, 0.68, f"$\\times 10^{{{e1 - e0}}}$", LV, "south")
    s += notes(0, -0.65, [(f"${e1} - ({e0}) = {e1 - e0}$", LV)])
    return fig(s)


def x6():
    return fig(verdicts([("éléments N, C et H", True), ("CH$_4$ un élément ? non : une molécule", False),
                         ("hydrogène : Big Bang", True), ("carbone, azote : cœur des étoiles", True),
                         ("différents de la Terre ? non : les mêmes", False)]))


def x7():
    rho = TITAN["m"] / TITAN["V"]
    s = boite_t(0, 0, "$m = 1{,}35 \\times 10^{23}$ kg", 4.6, h=0.55) + boite_t(0, -0.85, "$V = 7{,}2 \\times 10^{19}$ m$^3$", 4.6, h=0.55)
    s += boite_t(0, -1.95, f"$\\rho = \\dfrac{{m}}{{V}} \\approx {int(rho):,}$ kg/m$^3$".replace(",", "\\,"), 4.6, h=0.95, vert=True)
    s += fleche(0, -1.13, 0, -1.47, FLV)
    s += noeud(0, -2.55, f"soit environ ${fr(rho / 1000)}$ g/cm$^3$", LV, "north")
    return fig(s)


def x8():
    r_t = TITAN["m"] / TITAN["V"] / 1000
    s = echelle_rho([("glace : $0{,}92$", RHO_REF["glace"], LN, 1.4, "south west"),
                     (f"Titan : ${fr(r_t)}$", r_t, LV, 0.85, "south west"),
                     ("roches : $3$", RHO_REF["roches"], LN, 0.3, "south west"), ("fer : $7{,}9$", RHO_REF["fer"], LN, 0.3)],
                    rmax=8, k=X8_CM)
    s += notes(0, -0.65, [("entre la glace et les roches :", LV), ("un mélange de roches et de glace", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
