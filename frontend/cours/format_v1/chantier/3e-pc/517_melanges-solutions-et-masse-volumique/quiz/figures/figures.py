# -*- coding: utf-8 -*-
r"""Figures du quiz « Mélanges, solutions et masse volumique » (physique-chimie 3e, notion 517).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie reprise du cours (../../figures/figures.py : becher, eprouvette, lecture, balance, coupelle, entonnoir).
Rigueur : niveaux d'éprouvette à l'échelle des graduations ; barres de x4 à l'échelle (360 g / 155 g) ; planche de c4
enfoncée de 0,45 de son épaisseur (rapport des masses volumiques) ; pomme de terre de x7 qui dépasse juste de la
surface (98 % du volume immergé) ; positions dans les liquides déduites des masses volumiques. Valeurs relues par
verif_quiz.py (DONNEES). Énoncés sans vert ; largeur ≤ 6,9 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig517_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
becher, eprouvette, lecture, balance, coupelle, entonnoir = (_cours.becher, _cours.eprouvette, _cours.lecture,
                                                             _cours.balance, _cours.coupelle, _cours.entonnoir)
EAU = _cours.EAU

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
GRENADINE, SAUMURE, POMME, PETROLE, SABLE = "red!45", "otNavy!10", "yellow!55!brown!60", "brown!45!black", "yellow!45!brown!70"

# Données relues par verif_quiz.py
DONNEES = {
    "b2": {"eau": 160, "sucre": 12},
    "b3": {"sel": 60, "V": 0.15, "solubilite": 360},
    "c1": {"m": 39.0, "V": 30.0},
    "c2": {"m": 36.5, "avant": 22.0, "apres": 27.0},
    "c4": {"sapin": 450},
    "c5": {"PP": 0.91, "PET": 1.38, "ethanol": 0.79, "eau": 1.00, "dense": 1.60},
    "saumure": {"V_eau": 1.000, "sel": 155, "V": 1050, "solubilite": 360, "pomme": 1.08, "bois": 0.65, "dilue": 1.05},
}
B2, B3, C1, C2, C5, S = DONNEES["b2"], DONNEES["b3"], DONNEES["c1"], DONNEES["c2"], DONNEES["c5"], DONNEES["saumure"]


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def rappel(x0, y0, x1, y1, t, st="leg", ancre="west"):
    """Trait de rappel de (x0, y0) à (x1, y1), texte au bout (jamais sur le trait)."""
    dx = 0.02 if ancre == "west" else -0.02
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n" + noeud(x1 + dx, y1, t, st, ancre)


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


FLV = f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}"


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


def vchaine(items, larg=5.6, dy=0.92):
    """Étapes verticales : boîtes (la dernière en vert) reliées par des flèches vertes."""
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, h=0.56, vert=(k == len(items) - 1))
    for k in range(len(items) - 1):
        s += fleche(0, -dy * k - 0.29, 0, -dy * (k + 1) + 0.29, FLV)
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


def bille(x, y, r, couleur):
    return f"\\shade[ball color={couleur}] ({f(x)},{f(y)}) circle ({r});\n"


def coupelle_g(x, y, contenu=None, k=2.2):
    """Coupelle du cours agrandie (échelle k)."""
    return f"\\begin{{scope}}[shift={{({f(x)},{f(y)})}},scale={k}]\n" + coupelle(0, 0, contenu) + "\\end{scope}\n"


def pomme(x, y, rx=0.4, ry=0.25):
    return f"\\filldraw[fill={POMME},draw=brown!60!black,line width=0.6pt] ({f(x)},{f(y)}) ellipse ({rx} and {ry});\n"


# ====================================================================== quiz 1 : corps purs et mélanges
# a1 : un corps pur (atomes de cuivre, rangés) et un mélange (eau du robinet : molécules d'eau et sels dissous)
CUIVRE = [(0.3 + 0.4 * i, 0.3 + 0.42 * j) for j in range(4) for i in range(5)]
R_CU, R_EAU, R_ION = 0.17, 0.12, 0.08
BOITE2 = (3.5, 5.7, 0.0, 1.9)


def _liquide(n_eau=18, n_ion=4, graine=517):
    """Placement aléatoire (graine fixe) sans chevauchement : molécules d'eau puis ions dissous."""
    x0, x1, y0, y1 = BOITE2
    g = random.Random(graine)
    pts = []
    for n, r in ((n_eau, R_EAU), (n_ion, R_ION)):
        k = 0
        while k < n:
            p = (round(g.uniform(x0 + 0.15, x1 - 0.15), 3), round(g.uniform(y0 + 0.15, y1 - 0.15), 3), r)
            if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= p[2] + q[2] + 0.04 for q in pts):
                pts.append(p)
                k += 1
    return pts


EAU_ROBINET = _liquide()


def a1():
    s = "\\draw[otMuted,line width=0.6pt,rounded corners=3pt] (0,0) rectangle (2.2,1.9);\n"
    s += "".join(bille(x, y, R_CU, "brown!55!orange") for x, y in CUIVRE)
    x0, x1, y0, y1 = BOITE2
    s += f"\\draw[otMuted,line width=0.6pt,rounded corners=3pt] ({x0},{y0}) rectangle ({x1},{y1});\n"
    s += "".join(bille(x, y, r, "otNavy!60" if r == R_EAU else "violet!70") for x, y, r in EAU_ROBINET)
    s += noeud(1.1, -0.1, "fil de cuivre", "leg", "north")
    s += noeud(1.1, -0.55, "une seule espèce :\\\\corps pur", LV, "north")
    s += noeud((x0 + x1) / 2, -0.1, "eau du robinet", "leg", "north")
    s += noeud((x0 + x1) / 2, -0.55, "eau et sels dissous :\\\\mélange", LN, "north")
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    s = becher(0, 0, [(0.95, EAU)], larg=1.0, haut=1.3) + noeud(0, -0.08, "eau de source", "leg", "north")
    s += fleche(0.8, 0.75, 2.3, 0.75) + noeud(1.62, 0.85, "on chauffe", LN, "south")
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (2.55,0) rectangle (4.15,0.32);\n"
    s += coupelle_g(3.35, 0.32)
    s += "".join(f"\\fill[white!70!otInk] ({f(3.35 + dx)},{f(0.47 + dy)}) circle (0.05);\n"
                 for dx, dy in ((-0.25, 0), (-0.1, 0.02), (0.05, 0), (0.2, 0.01), (-0.17, 0.08), (0.12, 0.08)))
    s += rappel(3.7, 0.5, 4.4, 0.95, "dépôt\\\\blanc", LV)
    s += notes(-0.5, -0.6, [("toute l’eau s’est évaporée, il reste", LV), ("un dépôt : l’eau contenait des espèces", LV),
                            ("dissoutes, c’est un mélange.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()

FIGURES["a3_corrige"] = fig(verdicts([
    ("thé sucré : homogène", True),
    ("soupe à morceaux : hétérogène", False),
    ("eau et vinaigre : homogène", True),
    ("salade de fruits : hétérogène", False),
    ("eau à bulles : hétérogène", False),
]))


def a4():
    s = coupelle_g(0, 0, "white!78!otInk") + noeud(0, -0.1, "avant : poudre\\\\blanche", LG, "north")
    s += fleche(0.95, 0.3, 2.45, 0.3) + noeud(1.7, 0.4, "quelques gouttes\\\\du liquide", LN, "south")
    s += coupelle_g(3.4, 0, "cyan!55!blue") + noeud(3.4, -0.1, "après : poudre\\\\bleue", LV, "north")
    s += notes(-0.8, -1.05, [("la poudre bleuit : le liquide contient", LV), ("de l’eau, pure ou mélangée à", LV),
                             ("d’autres espèces.", LV)])
    return fig(s)


FIGURES["a4_corrige"] = a4()

A5 = [("eau et\\\\pétrole", [(0.72, EAU), (0.28, PETROLE)], None, None, "deux\\\\couches"),
      ("eau et\\\\sable", [(1.0, EAU)], None, SABLE, "dépôt\\\\au fond"),
      ("eau et\\\\farine", [(1.0, "otInk!10")], "otInk!45", None, "trouble"),
      ("eau et\\\\sucre", [(1.0, EAU)], None, None, "limpide")]


def a5():
    s = ""
    for i, (nom, liq, grains, depot, rep) in enumerate(A5):
        x = 1.75 * i
        s += becher(x, 0, liq, larg=1.0, haut=1.3, grains=grains, depot=depot)
        s += noeud(x, -0.08, nom, "leg", "north")
        s += noeud(x, -0.95, rep, LV, "north")
    return fig(s)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : solutions et séparation
def b1():
    s = coupelle_g(0, 0.1, "violet!70!black") + noeud(0, -0.05, "soluté :\\\\permanganate", LV, "north")
    s += noeud(1.2, 0.5, "$+$", "leg")
    s += becher(2.3, 0, [(0.9, EAU)], larg=1.0, haut=1.2) + noeud(2.3, -0.05, "solvant :\\\\eau", LV, "north")
    s += fleche(3.0, 0.6, 3.75, 0.6)
    s += becher(4.5, 0, [(0.92, "violet!45")], larg=1.0, haut=1.2) + noeud(4.5, -0.05, "solution\\\\violette", LV, "north")
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = boite_t(0, 0, f"eau : ${B2['eau']}$ g", 2.3) + noeud(1.6, 0, "$+$", "leg")
    s += boite_t(3.2, 0, f"sucre : ${B2['sucre']}$ g", 2.3)
    s += fleche(0, -0.32, 0.9, -1.08, FLV) + fleche(3.2, -0.32, 2.3, -1.08, FLV)
    s += boite_t(1.6, -1.4, f"eau sucrée : ${B2['eau']} + {B2['sucre']} = {B2['eau'] + B2['sucre']}$ g", 5.0, vert=True)
    s += notes(-0.9, -1.9, [("la masse se conserve : le sucre", LV), ("dissous est toujours là.", LV)])
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    mx = B3["solubilite"] * B3["V"]
    s = becher(0, 0, [(1.0, EAU)], larg=1.3, haut=1.5, depot="white!75!otInk")
    s += rappel(0.5, 0.1, 1.0, 0.1, f"${B3['sel'] - mx:.0f}$ g de sel au fond", LV)
    s += rappel(0.7, 0.75, 1.0, 0.75, "solution saturée", LV)
    s += notes(-0.7, -0.25, [(f"au plus : $360 \\times 0{{,}}15 = {mx:.0f}$ g dissous ;", LV),
                             (f"${B3['sel']} > {mx:.0f}$ : tout le sel ne se dissout pas.", LV)])
    return fig(s)


FIGURES["b3_corrige"] = b3()

ETAPES_B4 = ["1. décanter : le sable se dépose", "2. filtrer le liquide du dessus", "3. verser le filtrat en coupelle",
             "4. chauffer : l’eau s’évapore", "5. récupérer le sel resté"]
FIGURES["b4_corrige"] = fig(vchaine(ETAPES_B4, larg=6.0))


def b5():
    s = "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (-0.75,0) rectangle (0.75,0.32);\n"
    s += "\\fill[red!70!black] (-0.55,0.16) circle (0.05);\n"
    s += "\\begin{scope}\n\\clip (0,0.9) circle (0.55);\n\\fill[otNavy!14] (-0.6,0.3) rectangle (0.6,0.95);\n\\end{scope}\n"
    s += "\\draw[verre] (-0.1,1.441) arc[start angle=100.5,end angle=439.5,radius=0.55];\n"
    s += "\\draw[verre] (-0.1,1.441) -- (-0.1,2.1);\n\\draw[verre] (0.1,1.441) -- (0.1,1.9);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] (-0.14,2.1) rectangle (0.14,2.25);\n"
    s += "\\draw[verre] (0.1,2.1) -- (0.1,2.0);\n"
    # tube réfrigérant incliné, de P0 à P1, manchon d'eau froide entre 25 % et 80 %
    p0, p1 = (0.1, 1.95), (3.85, 1.15)
    d = (p1[0] - p0[0], p1[1] - p0[1])
    lg = math.hypot(*d)
    u, nrm = (d[0] / lg, d[1] / lg), (-d[1] / lg, d[0] / lg)
    pt = lambda t, e: (p0[0] + d[0] * t + nrm[0] * e, p0[1] + d[1] * t + nrm[1] * e)  # noqa: E731
    a, b, c, e_ = pt(0.25, 0.18), pt(0.8, 0.18), pt(0.8, -0.18), pt(0.25, -0.18)
    s += (f"\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.7pt] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])}) -- "
          f"({f(c[0])},{f(c[1])}) -- ({f(e_[0])},{f(e_[1])}) -- cycle;\n")
    for e in (0.05, -0.05):
        q0, q1 = pt(0, e), pt(1, e)
        s += f"\\draw[verre] ({f(q0[0])},{f(q0[1])}) -- ({f(q1[0])},{f(q1[1])});\n"
    s += becher(3.85, 0, [(0.22, EAU)], larg=0.9, haut=0.8)
    s += "\\fill[otNavy!60] (3.85,0.98) circle (0.045);\n"
    s += noeud(0, 2.3, "vaporisation", LV, "south")
    s += noeud(2.6, 1.95, "liquéfaction", LV, "south")
    s += noeud(1.75, 1.2, "eau froide", LG, "north")
    s += rappel(4.32, 0.2, 4.6, 0.5, "eau\\\\pure", LV)
    s += notes(-0.75, -0.3, [("on chauffe l’eau salée ; l’eau recueillie", LV), ("est pure, le sel reste dans le ballon.", LV)])
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : masse volumique, flotter ou couler
K1 = 0.04


def c1(cor=False):
    s = eprouvette(0, 0, C1["V"], v_max=50, k=K1, graduations=5, couleur=GRENADINE) + lecture(0, 0, C1["V"], K1, "$30{,}0$ mL")
    s += balance(3.7, 0, "$39{,}0$ g", nom="masse du sirop seul")
    if cor:
        s += notes(-0.6, -0.6, [("$\\rho = \\dfrac{m}{V} = \\dfrac{39{,}0}{30{,}0} = 1{,}30$ g/mL", LV)])
    return fig(s)


FIGURES["c1_enonce"] = c1()
FIGURES["c1_corrige"] = c1(cor=True)
K2 = 0.065


def figurine(x, y):
    """Petite figurine (aire 0,22 cm² : 5 mL à cette échelle valent 0,7 × 5 × 0,065 = 0,23 cm²)."""
    return (f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt,rounded corners=1pt] ({f(x - 0.17)},{f(y + 0.03)}) "
            f"rectangle ({f(x + 0.17)},{f(y + 0.5)});\n"
            f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] ({f(x)},{f(y + 0.62)}) circle (0.12);\n")


def c2(cor=False):
    s = eprouvette(0, 0, C2["avant"], v_max=30, k=K2, graduations=5, nom="avant") + lecture(0, 0, C2["avant"], K2, "$22{,}0$ mL")
    s += eprouvette(3.0, 0, C2["apres"], v_max=30, k=K2, graduations=5, nom="après") + figurine(3.0, 0)
    s += lecture(3.0, 0, C2["apres"], K2, "$27{,}0$ mL")
    if cor:
        s += notes(-0.6, -0.65, [("$V = 27{,}0 - 22{,}0 = 5{,}0$ mL $= 5{,}0$ cm³", LV),
                                 ("$\\rho = 36{,}5 \\div 5{,}0 = 7{,}3$ g/cm³", LV)])
    return fig(s)


FIGURES["c2_enonce"] = c2()
FIGURES["c2_corrige"] = c2(cor=True)

FIGURES["c3_corrige"] = fig(verdicts([
    ("même matière : même $\\rho$", True),
    ("même masse ? non : $\\rho$ différentes", False),
    ("$1$ g/cm³ $= 1$ kg/L", True),
    ("$1$ g/mL $= 1\\,000$ kg/m³, pas $1$", False),
    ("$m = \\rho \\times V$", True),
]))

EPAIS_C4, EAU_C4 = 0.5, 1.2
ENFONCE_C4 = DONNEES["c4"]["sapin"] / 1000 * EPAIS_C4        # 0,45 × épaisseur : rapport des masses volumiques


def c4():
    s = f"\\fill[{EAU}] (0.03,0) rectangle (2.97,{EAU_C4});\n"
    yb = EAU_C4 - ENFONCE_C4
    s += f"\\filldraw[fill=brown!35,draw=brown!60!black,line width=0.6pt] (0.7,{f(yb)}) rectangle (2.3,{f(yb + EPAIS_C4)});\n"
    s += "\\draw[verre] (0,1.8) -- (0,0) -- (3.0,0) -- (3.0,1.8);\n"
    s += noeud(1.5, 0.45, "eau : $1{,}00$ g/cm³", LN)
    s += f"\\draw[rappel] (1.5,{f(yb + EPAIS_C4)}) -- (1.5,2.0);\n" + noeud(1.5, 2.02, "planche de sapin", "leg", "south")
    s += notes(-0.5, -0.15, [("$450$ kg/m³ $= 0{,}45$ g/cm³ ;", LV), ("$0{,}45 < 1{,}00$ : la planche flotte.", LV),
                             ("comparer $450$ à $1$ : unités différentes.", LO)])
    return fig(s)


FIGURES["c4_corrige"] = c4()
X5 = lambda v: (v - 0.7) * 5.0  # noqa: E731


def c5():
    s = f"\\fill[otGreen!35] ({f(X5(C5['PP']))},-0.07) rectangle ({f(X5(C5['PET']))},0.07);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f(X5(1.75))},0);\n"
    liquides = [("éthanol", C5["ethanol"], False, 0.45), ("eau", C5["eau"], True, 1.25), ("très dense", C5["dense"], False, 0.45)]
    for nom, v, bon, h in liquides:
        st = LV if bon else LN
        s += f"\\fill[{VD if bon else 'otNavy'}] ({f(X5(v))},0) circle (0.06);\n"
        s += f"\\draw[rappel] ({f(X5(v))},0.1) -- ({f(X5(v))},{f(h)});\n"
        s += noeud(X5(v), h + 0.02, f"{nom}\\\\${v:.2f}$".replace(".", "{,}"), st, "south")
    for nom, v in (("PP", C5["PP"]), ("PET", C5["PET"])):
        s += f"\\draw[otInk,line width=0.8pt] ({f(X5(v))},-0.12) -- ({f(X5(v))},0.12);\n"
        s += f"\\draw[rappel] ({f(X5(v))},-0.14) -- ({f(X5(v))},-0.45);\n"
        s += noeud(X5(v), -0.47, f"{nom}\\\\${v:.2f}$".replace(".", "{,}"), "leg", "north")
    s += noeud(X5(1.75) + 0.05, -0.1, "g/cm³", LG, "north west")
    s += notes(-0.3, -1.45, [("le liquide doit être entre $0{,}91$ et $1{,}38$ :", LV),
                             ("dans l’eau, le PP flotte, le PET coule.", LV)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : la saumure de Lucie
def contexte():
    lignes = [["Donnée", "Valeur"],
              ["eau du robinet", "$1{,}000$ L"],
              ["gros sel", "$155$ g"],
              ["saumure obtenue", "$1\\,050$ mL"],
              ["solubilité du sel", "$360$ g/L à $20$ °C"],
              ["pomme de terre", "$1{,}08$ g/mL"]]
    s, _, _ = tableau(lignes, [3.7, 3.0], h=0.52)
    return fig(s)


FIGURES["x_contexte"] = contexte()


def x1():
    s = becher(0, 0, [(1.0, SAUMURE)], larg=1.2, haut=1.4) + noeud(0, -0.08, "saumure", "leg", "north")
    s += rappel(0.45, 0.6, 0.9, 0.6, "un seul liquide limpide :\\\\mélange homogène", LV)
    s += notes(-0.6, -0.6, [("on ne voit plus le sel, mais il est là :", LV), ("eau et sel dissous.", LV)])
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = becher(0, 0, [(1.05, SAUMURE)], larg=1.3, haut=1.5) + noeud(0, -0.08, "saumure", "leg", "north")
    s += rappel(0.5, 0.85, 1.0, 1.1, "solvant : l’eau", LV)
    s += rappel(0.5, 0.5, 1.0, 0.55, "soluté : le sel dissous", "leg")
    s += rappel(0.5, 0.15, 1.0, 0.0, "solution : la saumure", "leg")
    return fig(s)


FIGURES["x2_corrige"] = x2()


def x3():
    s = boite_t(0, 0, "eau : $1\\,000$ g", 2.5) + noeud(1.6, 0, "$+$", "leg")
    s += boite_t(3.1, 0, "sel : $155$ g", 2.1)
    s += fleche(0, -0.32, 0.95, -1.08, FLV) + fleche(3.1, -0.32, 2.15, -1.08, FLV)
    s += boite_t(1.55, -1.4, "saumure : $1\\,000 + 155 = 1\\,155$ g", 5.0, vert=True)
    s += notes(-1.25, -1.9, [("$1{,}000$ L d’eau a une masse de $1\\,000$ g", "leg"), ("(eau : $\\rho = 1{,}00$ g/mL).", "leg")])
    return fig(s)


FIGURES["x3_corrige"] = x3()
KX4 = 5.0 / 360


def x4():
    mx = S["solubilite"] * S["V_eau"]
    s = noeud(0, 1.55, f"au plus : $360 \\times 1{{,}}000 = {mx:.0f}$ g", LN, "south west")
    s += f"\\filldraw[fill=otNavy!25,draw=otNavy,line width=0.6pt] (0,1.0) rectangle ({f(mx * KX4)},1.5);\n"
    s += noeud(0, 0.6, f"sel versé : ${S['sel']}$ g", LV, "south west")
    s += f"\\filldraw[fill=otGreen!30,draw={VD},line width=0.6pt] (0,0.05) rectangle ({f(S['sel'] * KX4)},0.55);\n"
    s += notes(0, -0.15, [(f"${S['sel']} < {mx:.0f}$ : tout le sel se dissout ;", LV), ("la saumure n’est pas saturée.", LV)])
    return fig(s)


FIGURES["x4_corrige"] = x4()


def x5():
    s = entonnoir(0, 0.6, filtrat=SAUMURE, residu="brown!55!black")
    s += rappel(0.18, 1.7, 0.9, 1.95, "le filtre retient\\\\les grains d’argile", LV)
    s += rappel(0.5, 0.2, 0.9, 0.2, "filtrat : saumure limpide", LV)
    return fig(s)


FIGURES["x5_corrige"] = x5()
K6 = 0.0018


def x6():
    s = eprouvette(0, 0, S["V"], v_max=1200, k=K6, graduations=100, couleur=SAUMURE) + lecture(0, 0, S["V"], K6, "$1\\,050$ mL")
    s += balance(3.9, 0, "$1\\,155$ g", nom="masse de la saumure seule")
    s += notes(-0.6, -0.65, [("$\\rho = \\dfrac{m}{V} = \\dfrac{1\\,155}{1\\,050} = 1{,}10$ g/mL", LV)])
    return fig(s)


FIGURES["x6_corrige"] = x6()
NIV7, RY7 = 1.2, 0.25
EMERGE7 = 0.168 * RY7    # calotte d'un ellipsoïde : 2 % du volume au-dessus de la surface (1 − 1,08/1,10 ≈ 0,018)


def x7():
    s = becher(0, 0, [(NIV7, SAUMURE)], larg=1.6, haut=1.6)
    s += pomme(0, NIV7 + EMERGE7 - RY7, ry=RY7)
    s += rappel(0.42, NIV7 - 0.12, 1.1, 1.35, "pomme de terre\\\\$1{,}08$ g/mL", "leg")
    s += rappel(0.78, 0.35, 1.1, 0.35, "saumure\\\\$1{,}10$ g/mL", LN)
    s += notes(-0.8, -0.15, [("$1{,}08 < 1{,}10$ : la pomme de terre", LV), ("flotte, presque entièrement immergée.", LV)])
    return fig(s)


FIGURES["x7_corrige"] = x7()

X8 = [("eau du\\\\robinet", 1.00), ("saumure\\\\diluée", S["dilue"]), ("saumure\\\\de Lucie", (S["sel"] + S["V_eau"] * 1000) / S["V"])]


def x8():
    s = ""
    for i, (nom, rho) in enumerate(X8):
        x = 2.15 * i
        s += becher(x, 0, [(1.0, SAUMURE if i else EAU)], larg=1.2, haut=1.35)
        flotte = S["pomme"] < rho
        s += pomme(x, 1.0 + 0.168 * 0.2 - 0.2 if flotte else 0.22, rx=0.32, ry=0.2)
        s += noeud(x, -0.08, nom, "leg", "north")
        s += noeud(x, -0.95, f"${rho:.2f}$ g/mL : ".replace(".", "{,}") + ("\\\\flotte" if flotte else "\\\\coule"), LV, "north")
    s += notes(-0.6, -1.95, [("bois ($0{,}65$ g/mL) : il flotte ;", LV),
                             ("moitiés : même $\\rho$, elles flottent ;", LV), ("plus d’eau : saumure moins dense.", LO)])
    return fig(s)


FIGURES["x8_corrige"] = x8()
