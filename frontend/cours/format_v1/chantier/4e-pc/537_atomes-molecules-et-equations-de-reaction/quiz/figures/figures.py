# -*- coding: utf-8 -*-
r"""Figures du quiz « Atomes, molécules et équations de réaction » (physique-chimie 4e, notion 537).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Modèles compacts aux couleurs conventionnelles du cours : H blanc, C noir, O rouge, N bleu ; soufre jaune et magnésium
gris (légendés). Chaque molécule est dessinée atome par atome (GEO) ; verif_quiz.py recompte les boules de chaque
modèle d'après sa formule, et les boules de chaque équation dessinée (atomes conservés). Équations fournies ajustées.
Énoncés et contexte sans vert et sans la réponse ; aucun texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import re
from collections import Counter
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig537_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"

COUL = {"H": "white", "C": "black!75", "O": "red!75!black", "N": "blue!70!black", "S": "yellow!85!orange", "Mg": "otInk!35"}
RAY = {"H": 0.13, "C": 0.2, "O": 0.2, "N": 0.2, "S": 0.24, "Mg": 0.22}
NOMS = {"H": "hydrogène", "C": "carbone", "O": "oxygène", "N": "azote", "S": "soufre", "Mg": "magnésium"}

# Géométrie des modèles (cm, échelle 1) : (élément, x, y)
GEO = {
    "H2O": [("O", 0, 0.05), ("H", -0.24, -0.15), ("H", 0.24, -0.15)],
    "CO2": [("C", 0, 0), ("O", -0.36, 0), ("O", 0.36, 0)],
    "CO": [("C", -0.17, 0), ("O", 0.17, 0)],
    "O2": [("O", -0.17, 0), ("O", 0.17, 0)],
    "N2": [("N", -0.17, 0), ("N", 0.17, 0)],
    "C": [("C", 0, 0)],
    "S": [("S", 0, 0)],
    "Mg": [("Mg", 0, 0)],
    "MgO": [("Mg", -0.19, 0), ("O", 0.19, 0)],
    "SO2": [("S", 0, 0.08), ("O", -0.36, -0.1), ("O", 0.36, -0.1)],
    "NO2": [("N", 0, 0.08), ("O", -0.31, -0.1), ("O", 0.31, -0.1)],
    "N2O4": [("N", -0.17, 0), ("N", 0.17, 0), ("O", -0.45, 0.22), ("O", -0.45, -0.22), ("O", 0.45, 0.22), ("O", 0.45, -0.22)],
    "H2O2": [("O", -0.17, 0), ("O", 0.17, 0), ("H", -0.35, -0.21), ("H", 0.35, 0.21)],
    "C2H2": [("H", -0.45, 0), ("C", -0.17, 0), ("C", 0.17, 0), ("H", 0.45, 0)],
    "C2H4": [("C", -0.17, 0), ("C", 0.17, 0), ("H", -0.37, 0.2), ("H", -0.37, -0.2), ("H", 0.37, 0.2), ("H", 0.37, -0.2)],
    "C2H6": [("C", -0.17, 0), ("C", 0.17, 0), ("H", -0.45, 0), ("H", -0.25, 0.27), ("H", -0.25, -0.27), ("H", 0.45, 0),
             ("H", 0.25, 0.27), ("H", 0.25, -0.27)],
    "C4H10": [("C", -0.51, 0), ("C", -0.17, 0), ("C", 0.17, 0), ("C", 0.51, 0), ("H", -0.79, 0), ("H", -0.59, 0.27),
              ("H", -0.59, -0.27), ("H", -0.17, 0.28), ("H", -0.17, -0.28), ("H", 0.17, 0.28), ("H", 0.17, -0.28), ("H", 0.79, 0),
              ("H", 0.59, 0.27), ("H", 0.59, -0.27)],
    "C3H6O": [("C", -0.34, 0), ("C", 0, 0), ("C", 0.34, 0), ("O", 0, 0.36), ("H", -0.62, 0), ("H", -0.42, 0.27), ("H", -0.42, -0.27),
              ("H", 0.62, 0), ("H", 0.42, 0.27), ("H", 0.42, -0.27)],
}
ECART = 0.22                                    # espace libre entre deux molécules voisines (cm, échelle 1)


def pas(m):
    """Largeur réelle du modèle (bord gauche de la boule la plus à gauche -> bord droit) + un espace libre."""
    return max(x + RAY[el] for el, x, _ in GEO[m]) - min(x - RAY[el] for el, x, _ in GEO[m]) + ECART


def centre(m):
    """Décalage du centre de la boîte englobante par rapport à l'origine du modèle."""
    return (max(x + RAY[el] for el, x, _ in GEO[m]) + min(x - RAY[el] for el, x, _ in GEO[m])) / 2


EQS = {}                                        # figure -> (gauche, droite, atomes dessinés à gauche, à droite)


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def fr(x, nd=1):
    return _c.fr(x, nd)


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


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), hs=None):
    hs = hs or [h] * len(lignes)
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    ys = [0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], ys[i], ys[i + 1]
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otOrange!80!black"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    for y in ys:
        s += f"\\draw[tabT] (0,{f(y)}) -- ({f(xs[-1])},{f(y)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(ys[-1])});\n"
    return s, xs[-1], ys[-1]


def vchaine(items, ops, larg=4.6, dy=1.15):
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, vert=(k == len(items) - 1))
    for k, op in enumerate(ops):
        y0, y1 = -dy * k - 0.32, -dy * (k + 1) + 0.32
        s += fleche(0, y0, 0, y1, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
        s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def bas_chaine(n, dy=1.15):
    return -dy * (n - 1) - 0.3


# ---------------------------------------------------------------------- modèles
def boule(x, y, el, k=1.0):
    return f"\\shade[ball color={COUL[el]}] ({f(x)},{f(y)}) circle ({f(RAY[el] * k)});\n"


def molecule(x, y, nom, k=1.0):
    ordre = sorted(GEO[nom], key=lambda a: (a[0] != "H" or a[2] >= 0, a[0] == "H"))
    return "".join(boule(x + dx * k, y + dy * k, el, k) for el, dx, dy in ordre)


def ftex(nom, n=1):
    """« C2H6 » -> formule LaTeX en romain avec indices ; avec un coefficient n > 1, il est écrit devant."""
    return "$" + (f"{n}\\," if n > 1 else "") + "\\mathrm{" + re.sub(r"(\d+)", r"_{\1}", nom) + "}$"


def formule(nom):
    """Nombre d'atomes de chaque sorte d'après la formule (symbole : majuscule + minuscule éventuelle, indice)."""
    c = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", nom):
        c[el] += int(n or 1)
    return c


def dessinees(nom):
    return Counter(el for el, _, _ in GEO[nom])


def rangee(liste, x, y, k=1.0, etiquettes=True):
    """Groupes (coefficient, molécule) séparés par « + » ; renvoie (code, x de fin, atomes dessinés)."""
    s, at = "", Counter()
    for j, (n, m) in enumerate(liste):
        if j:
            s += noeud(x + 0.17 * k, y, "$+$", "leg")
            x += 0.34 * k
        xa = x
        for _ in range(n):
            s += molecule(x + (pas(m) / 2 - centre(m)) * k, y, m, k)
            at += dessinees(m)
            x += pas(m) * k
        if etiquettes:
            s += noeud((xa + x) / 2, y - 0.4 * max(k, 0.9), ftex(m, n), "legN", "north")
    return s, x, at


def equation(nomfig, gauche, droite, y=0.0, k=1.0, decompte=True, x0=0.0):
    """Équation dessinée : chaque molécule autant de fois que son coefficient ; formule sous chaque groupe."""
    sg, xg, ag = rangee(gauche, x0, y, k)
    s = sg + fleche(xg + 0.1, y, xg + 0.75, y, "flN")
    sd, xd, ad = rangee(droite, xg + 0.85, y, k)
    s += sd
    if decompte:
        ordre = [e for e in ("C", "H", "N", "S", "Mg", "O") if ag[e] or ad[e]]
        for cx, at in (((x0 + xg) / 2, ag), ((xg + 0.85 + xd) / 2, ad)):
            s += noeud(cx, y - 0.95, " ; ".join(f"${at[e]}$ {e}" for e in ordre), LV, "north")
    EQS[nomfig] = (gauche, droite, ag, ad)
    return s


def legende(x, y, els, pas=1.9, xs=None):
    s = ""
    for i, el in enumerate(els):
        xb = x + (xs[i] if xs else pas * i)
        s += boule(xb, y, el) + noeud(xb + 0.28, y, NOMS[el], "leg", "west")
    return s


# ====================================================================== quiz 1
def a1():
    ligne = ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]
    w, h = 0.8, 0.7
    s = ""
    for j, sym in enumerate(ligne):
        fill = "otGreen!18" if sym == "Mg" else "white"
        s += f"\\filldraw[fill={fill},draw=otInk!60,line width=0.5pt] ({f(j * w)},0) rectangle ({f(j * w + w)},{f(h)});\n"
        s += noeud(j * w + w / 2, h / 2, sym, f"cel,text={VD}" if sym == "Mg" else "cel")
    s += noeud(3.2, h + 0.08, "troisième ligne du tableau périodique", LG, "south")
    s += rappel(1.2, -0.02, 1.2, -0.4) + noeud(1.2, -0.42, "magnésium : Mg", LV, "north")
    s += notes(0, -1.05, [("une majuscule, puis une minuscule ;", LV), ("MG, mg, mG : écritures incorrectes.", LG)])
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    s = ""
    for i, el in enumerate(("H", "C", "O", "N")):
        x, y = 0.35 + 3.75 * (i % 2), -0.85 * (i // 2)
        s += boule(x, y, el, 1.6) + noeud(x + 0.45, y, f"{NOMS[el]} ({el})", "leg", "west")
    s += notes(0, -1.45, [("couleurs choisies par convention,", LV), ("pour reconnaître et compter les atomes ;", LV),
                            ("un vrai atome (environ $10^{-10}$ m)", LV), ("n’a pas de couleur.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()


def a3():
    s = molecule(2.4, 0, "C4H10", 2.0)
    s += noeud(2.4, -0.85, "modèle d’une molécule de butane", LG, "north")
    s += notes(0, -1.45, [("$\\mathrm{C_4}$ : $4$ atomes de carbone (noirs) ;", LV), ("$\\mathrm{H_{10}}$ : $10$ atomes d’hydrogène (blancs) ;", LV),
                          ("en tout : $4 + 10 = 14$ atomes.", LV)])
    return fig(s)


FIGURES["a3_corrige"] = a3()

A4 = [("H2O2", "$2$ H et $2$ O"), ("NO2", "$1$ N et $2$ O"), ("N2O4", "$2$ N et $4$ O"), ("C2H4", "$2$ C et $4$ H")]


def a4():
    s = ""
    for i, (m, txt) in enumerate(A4):
        x, y = 3.2 * (i % 2), -2.2 * (i // 2)
        s += molecule(x, y, m, 1.5)
        s += noeud(x, y - 0.6, ftex(m) + " :\\\\" + txt, LV, "north")
    s += legende(-0.4, -4.0, ("H", "C"), pas=2.7) + legende(-0.4, -4.55, ("O", "N"), pas=2.7)
    return fig(s)


FIGURES["a4_corrige"] = a4()


def a5():
    s = molecule(3.0, 0.2, "C3H6O", 2.0)
    s += noeud(3.0, -0.75, "modèle de l’acétone", LG, "north")
    t, w, b = tableau([["atome", "C", "H", "O", "total"], ["nombre", "$3$", "$6$", "$1$", "$10$"]], [1.9, 1.0, 1.0, 1.0, 1.2],
                      verts={(1, 4)})
    s += "\\begin{scope}[shift={(0,-1.35)}]\n" + t + "\\end{scope}\n"
    s += notes(0, -2.55, [("trois sortes d’atomes ; O sans indice : $1$ ;", LV), ("$6 = 2 \\times 3$ : deux fois plus de H que de C.", LV)])
    return fig(s)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
def b1():
    s = equation("b1_corrige", [(1, "N2"), (2, "O2")], [(2, "NO2")], k=1.0)
    s += notes(0, -1.5, [("les molécules se cassent ;", LV), ("les atomes se réassemblent :", LV), ("mêmes atomes, même nombre.", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = "".join(molecule(0.75 + 1.75 * i, 0, "CO2", 1.3) for i in range(3))
    s += noeud(2.5, -0.42, "$3\\,\\mathrm{CO_2}$ : $3$ molécules", "legN", "north")
    s += notes(0, -1.05, [("carbone : $3 \\times 1 = 3$ atomes ;", LV), ("oxygène : $3 \\times 2 = 6$ atomes.", LV)])
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    t, w, b = tableau([["atome", "à gauche", "à droite"], ["fer Fe", "$4$", "$2 \\times 2 = 4$"], ["oxygène O", "$3 \\times 2 = 6$", "$2 \\times 3 = 6$"]],
                      [2.2, 2.2, 2.4], h=0.55, verts={(2, 2)})
    s = noeud(3.4, 0.1, "$\\mathrm{4\\,Fe + 3\\,O_2 \\rightarrow 2\\,Fe_2O_3}$", "legN", "south") + t
    s += notes(0, b - 0.2, [("coefficient $2$ $\\times$ indice $3$ = $6$ atomes O.", LV)])
    return fig(s)


FIGURES["b3_corrige"] = b3()


def b4():
    s = equation("b4_corrige", [(2, "CO"), (1, "O2")], [(2, "CO2")], k=1.0)
    s += notes(0, -1.5, [("à gauche : $2$ C et $2 + 2 = 4$ O ;", LV), ("à droite : $2$ C et $2 \\times 2 = 4$ O : ajustée.", LV)])
    return fig(s)


FIGURES["b4_corrige"] = b4()


def b5():
    s = equation("b5_corrige", [(2, "H2O2")], [(2, "H2O"), (1, "O2")], k=1.0)
    s += notes(0, -1.5, [("$4$ H et $4$ O de chaque côté : ajustée ;", LV), ("$2$ molécules avant, $3$ après.", LV)])
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3
def c1():
    s = equation("c1_corrige", [(1, "S"), (1, "O2")], [(1, "SO2")], k=1.2)
    s += legende(0.2, -1.75, ("S", "O"), pas=2.0)
    s += notes(0, -2.2, [("les mêmes atomes avant et après ;", LV), ("chacun garde sa masse :", LV), ("la masse se conserve.", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()

FIGURES["c2_corrige"] = fig(vchaine(["$4{,}8$ g de soufre $+$ $4{,}8$ g de dioxygène", "réactifs : $4{,}8 + 4{,}8 = 9{,}6$ g",
                                     "dioxyde de soufre : $9{,}6$ g"], ["on additionne", "rien ne se perd"], larg=6.2))


def c3():
    s = equation("c3_corrige", [(2, "C"), (1, "O2")], [(2, "CO")], k=1.3)
    s += notes(0, -1.5, [("$3$ particules avant, $2$ molécules après,", LV), ("mais les mêmes atomes : même masse.", LV)])
    return fig(s)


FIGURES["c3_corrige"] = c3()

MASSES = {"C": 2.0, "O": 2.7}                   # × 10^-23 g


def c4():
    s = molecule(2.6, 0, "CO2", 3.0)
    for el, dx in (("O", -1.08), ("C", 0.0), ("O", 1.08)):
        s += noeud(2.6 + dx, -0.72, f"${fr(MASSES[el])}$", "leg", "north")
    s += noeud(2.6, -1.25, "masses des atomes, en $10^{-23}$ g", LG, "north")
    s += notes(0, -1.85, [(f"$\\mathrm{{CO_2}}$ : ${fr(MASSES['C'])} + {fr(MASSES['O'])} + {fr(MASSES['O'])} = {fr(MASSES['C'] + 2 * MASSES['O'])}$", LV),
                          ("soit $7{,}4 \\times 10^{-23}$ g.", LV)])
    return fig(s)


FIGURES["c4_corrige"] = c4()


def c5():
    s = equation("c5_corrige", [(2, "Mg"), (1, "O2")], [(2, "MgO")], k=1.2)
    s += legende(0.2, -1.75, ("Mg", "O"), pas=3.0)
    s += notes(0, -2.2, [("$2{,}4 + 1{,}6 = 4{,}0$ g d’oxyde de magnésium ;", LV), ("les atomes se conservent, la masse aussi.", LV)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve
def bouteille_gaz(x, y, fill, h=2.4, w=0.7):
    s = f"\\filldraw[fill={fill},draw=otInk!75,line width=0.7pt,rounded corners=6pt] ({f(x - w / 2)},{f(y)}) rectangle ({f(x + w / 2)},{f(y + h)});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({f(x - 0.1)},{f(y + h)}) rectangle ({f(x + 0.1)},{f(y + h + 0.2)});\n"
    return s


def x_contexte():
    s = bouteille_gaz(-0.95, 0, "brown!45") + bouteille_gaz(0.9, 0, "otInk!6")
    s += "\\draw[black!70,line width=1.2pt] (-0.95,2.6) .. controls (-0.75,3.45) and (1.2,3.4) .. (2.0,2.25);\n"
    s += "\\draw[blue!50!black,line width=1.2pt] (0.9,2.6) .. controls (1.1,2.95) and (1.5,2.85) .. (2.0,2.2);\n"
    s += "\\draw[otInk!80,line width=3pt,line cap=round] (1.95,2.25) -- (3.0,1.45);\n"
    s += "\\draw[otInk!80,line width=1.5pt] (3.0,1.45) -- (3.3,1.22);\n"
    s += ("\\filldraw[fill=blue!15,draw=blue!55!black,line width=0.5pt] (3.32,1.2) .. controls (3.45,1.05) and (3.6,0.98) .. "
          "(3.82,0.88) .. controls (3.6,1.05) and (3.5,1.15) .. (3.32,1.2);\n")
    s += "\\filldraw[fill=orange!55!brown,draw=orange!40!black,line width=0.6pt] (3.3,0.62) rectangle (4.9,0.86);\n"
    s += noeud(-0.95, -0.06, "acétylène\\\\$\\mathrm{C_2H_2}$", "leg", "north")
    s += noeud(0.9, -0.06, "dioxygène\\\\$\\mathrm{O_2}$", "leg", "north")
    s += noeud(2.45, 2.2, "chalumeau", "leg", "west")
    s += noeud(4.1, 0.56, "tuyau\\\\en cuivre", "leg", "north")
    s += rappel(3.75, 0.98, 3.9, 1.45) + noeud(3.92, 1.45, "flamme", "leg", "west")
    return fig(s)


FIGURES["x_contexte"] = x_contexte()


def x1():
    t, w, b = tableau([["symbole", "atome"], ["C", "carbone"], ["H", "hydrogène"], ["O", "oxygène"], ["Ca", "calcium"], ["He", "hélium"]],
                      [1.8, 2.35], h=0.5, verts={(i, j) for i in (1, 2, 3) for j in (0, 1)}, oranges={(i, j) for i in (4, 5) for j in (0, 1)})
    t += notes(4.4, -0.55, [("dans $\\mathrm{C_2H_2}$", LV), ("et $\\mathrm{O_2}$ : C, H, O", LV), ("pièges :", LO), ("Ca et He ont", LO), ("une minuscule", LO)])
    return fig(t)


FIGURES["x1_corrige"] = x1()


def x2():
    t, w, b = tableau([["atome", "C", "H", "total"], ["nombre", "$2$", "$2$", "$4$"]], [2.0, 1.2, 1.2, 1.4], verts={(1, 3)})
    t += noeud(2.9, 0.1, "$\\mathrm{C_2H_2}$ : indice $2$ après C, indice $2$ après H", "legN", "south")
    return fig(t)


FIGURES["x2_corrige"] = x2()

X3 = ["C2H4", "C2H2", "H2O2", "C2H6"]


def x3(corrige):
    s = ""
    for i, m in enumerate(X3):
        x = 1.75 * i
        s += molecule(x, 0, m, 1.5)
        if corrige:
            s += noeud(x, -0.6, f"modèle {i + 1}\\\\" + ftex(m), LV if m == "C2H2" else "leg", "north")
            if m == "C2H2":
                s += f"\\draw[{VD},line width=0.9pt,rounded corners=3pt] ({f(x - 0.85)},-1.55) rectangle ({f(x + 0.85)},0.6);\n"
        else:
            s += noeud(x, -0.6, f"modèle {i + 1}", "leg", "north")
    if not corrige:
        s += legende(-0.4, -1.55, ("C", "H", "O"), xs=(0, 2.05, 4.7))
    return fig(s)


FIGURES["x3_enonce"] = x3(False)
FIGURES["x3_corrige"] = x3(True)


def x4():
    t, w, b = tableau([["à gauche", "atomes O"], ["$\\mathrm{2\\,C_2H_2}$", "$0$"], ["$\\mathrm{5\\,O_2}$", "$5 \\times 2 = 10$"], ["total", "$10$"]],
                      [2.6, 2.8], h=0.55, verts={(3, 0), (3, 1)})
    t += notes(0, b - 0.2, [("coefficient $5$ $\\times$ indice $2$.", LV)])
    return fig(t)


FIGURES["x4_corrige"] = x4()


def x5():
    t, w, b = tableau([["atome", "à gauche", "à droite"], ["C", "$2 \\times 2 = 4$", "$4$"], ["H", "$2 \\times 2 = 4$", "$2 \\times 2 = 4$"],
                       ["O", "$5 \\times 2 = 10$", "$4 \\times 2 + 2 = 10$"]], [1.4, 2.4, 2.9], h=0.55,
                      verts={(i, 2) for i in (1, 2, 3)})
    t += notes(0, b - 0.2, [("mêmes nombres des deux côtés : ajustée.", LV)])
    return fig(t)


FIGURES["x5_corrige"] = x5()


def x6():
    gauche, droite = [(2, "C2H2"), (5, "O2")], [(4, "CO2"), (2, "H2O")]
    s = noeud(0, 0.55, "avant : $2 + 5 = 7$ molécules", "legN", "west")
    sg, xg, ag = rangee(gauche, 0, 0, 0.8)
    s += sg + fleche(5.4, -0.95, 5.4, -1.75, "flN")
    s += noeud(0, -1.5, "après : $4 + 2 = 6$ molécules", "legN", "west")
    sd, xd, ad = rangee(droite, 0, -2.15, 0.8)
    s += sd
    s += notes(0, -3.05, [("$4$ C, $4$ H et $10$ O avant comme après ;", LV), ("le carbone passe dans $\\mathrm{CO_2}$,", LV),
                          ("l’hydrogène dans $\\mathrm{H_2O}$.", LV)])
    EQS["x6_corrige"] = (gauche, droite, ag, ad)
    return fig(s)


FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = fig(vchaine(["$2$ molécules $\\mathrm{C_2H_2}$ pour $5$ molécules $\\mathrm{O_2}$", "$10$ molécules $\\mathrm{C_2H_2}$ : $5$ fois plus",
                                     "$5 \\times 5 = 25$ molécules $\\mathrm{O_2}$"], ["$\\times\\ 5$", "$\\times\\ 5$"], larg=6.4))
FIGURES["x8_corrige"] = fig(vchaine(["réactifs : $5{,}2 + 16{,}0 = 21{,}2$ g", "produits : $21{,}2$ g en tout",
                                     "$\\mathrm{CO_2}$ : $21{,}2 - 3{,}6 = 17{,}6$ g"], ["rien ne se perd", "on enlève l’eau"], larg=5.6))
