# -*- coding: utf-8 -*-
r"""Figures du quiz « Atomes, molécules et transformations chimiques » (physique-chimie 3e, notion 518).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Modèles moléculaires dessinés atome par atome à partir de GEOM (couleurs conventionnelles du cours : H blanc, C noir,
O rouge, N bleu ; S jaune, Mg gris) ; angles réalistes (NO2 ≈ 131°, SO2 ≈ 119°). Équations illustrées ajustées et
recomptées par verif_quiz.py ; barres de x6 à l'échelle (0,9 cm par gramme). Énoncés sans vert ; largeur ≤ 6,9 cm ;
aucun texte posé sur un trait. Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
from collections import Counter
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig518_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
balance = _cours.balance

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

COUL = dict(_cours.COUL, S="yellow!85!orange", Mg="gray!55")
RAYON = dict(_cours.RAYON, S=0.24, Mg=0.24)
# géométries (cm) : atomes périphériques d'abord, atome central en dernier (dessiné devant)
GEOM = {
    "NO2": [("O", -0.33, -0.15), ("O", 0.33, -0.15), ("N", 0, 0)],
    "SO2": [("O", -0.34, -0.2), ("O", 0.34, -0.2), ("S", 0, 0)],
    "O2": [("O", -0.17, 0), ("O", 0.17, 0)],
    "S": [("S", 0, 0)],
    "Mg": [("Mg", 0, 0)],
    "MgO": [("Mg", -0.2, 0), ("O", 0.22, 0)],
}

# Données relues par verif_quiz.py
DONNEES = {
    "a3": {"C": 7, "H": 16},                                   # heptane C7H16
    "b5": {"C2H4": 1, "O2": 3, "CO2": 2, "H2O": 2},
    "c2": {"fer": 5.6, "soufre": 3.2},
    "c3": {"avant": 215.0, "apres": 213.7},
    "mg": {"ruban": 3.6, "O2": 2.4},
}
EQ_C1 = ([(1, "S"), (1, "O2")], [(1, "SO2")])
EQ_X4 = ([(2, "Mg"), (1, "O2")], [(2, "MgO")])
A5 = [(0.0, "NO2"), (1.5, "NO2")]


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


def vchaine(items, larg=6.0, dy=0.92):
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


def boule(x, y, el):
    return f"\\shade[ball color={COUL[el]}] ({f(x)},{f(y)}) circle ({RAYON[el]});\n"


def molecule(x, y, nom):
    return "".join(boule(x + dx, y + dy, el) for el, dx, dy in GEOM[nom])


def compte(liste):
    """Atomes d'une liste de (coefficient, molécule)."""
    c = Counter()
    for k, m in liste:
        for el, _, _ in GEOM[m]:
            c[el] += k
    return c


def indices(t):
    """« SO2 » → « SO$_2$ »."""
    out = ""
    for ch in t:
        out += f"$_{ch}$" if ch.isdigit() else ch
    return out


def triangle(vert, nomme=None, notes_=(), y_notes=-0.65):
    """Triangle du feu ; côté vert : 'combustible' (bas), 'comburant' (gauche) ou 'chaleur' (droite)."""
    nomme = nomme or {}
    A, B, C = (0, 0), (3.0, 0), (1.5, 2.6)
    cotes = {"combustible": (A, B, (1.5, -0.1), "north"), "comburant": (A, C, (0.42, 1.45), "east"),
             "chaleur": (B, C, (2.58, 1.45), "west")}
    s = ""
    for nom, (p, q, pos, ancre) in cotes.items():
        st = f"{VD},line width=2.4pt" if nom == vert else "otNavy,line width=1.2pt"
        s += f"\\draw[{st},line cap=round] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
        s += noeud(*pos, nomme.get(nom, nom), LV if nom == vert else LN, ancre)
    return s + notes(-0.9, y_notes, list(notes_))


# ====================================================================== quiz 1 : atomes et molécules
FIGURES["a1_corrige"] = fig(tableau([["symbole", "atome"], ["N", "azote"], ["Na", "sodium"], ["Cl", "chlore"], ["Cu", "cuivre"]],
                                    [2.0, 2.6], h=0.5, verts={(2, 0), (2, 1)})[0])


def a2():
    s = boule(0, 0, "O") + noeud(0.4, 0, "modèle de l’atome\\\\d’oxygène", "leg", "west")
    s += notes(-0.5, -0.5, [("le rouge est une convention du modèle :", LV), ("un vrai atome n’a pas de couleur.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()
A3 = DONNEES["a3"]
FIGURES["a3_corrige"] = fig(tableau([["symbole", "indice", "atomes"], ["C", f"${A3['C']}$", f"${A3['C']}$ de carbone"],
                                     ["H", f"${A3['H']}$", f"${A3['H']}$ d’hydrogène"],
                                     ["total", "", f"${A3['C']} + {A3['H']} = {A3['C'] + A3['H']}$ atomes"]],
                                    [1.7, 1.2, 3.4], h=0.52, verts={(3, 2)})[0])
FIGURES["a4_corrige"] = fig(tableau([["formule", "atomes"], ["O$_3$", "$3$ atomes d’oxygène"], ["SO$_2$", "$1$ soufre et $2$ oxygène"],
                                     ["HCl", "$1$ hydrogène et $1$ chlore"], ["N$_2$", "$2$ atomes d’azote"]],
                                    [1.8, 4.5], h=0.5, verts={(i, 1) for i in range(1, 5)})[0])


def a5(cor=False):
    s = "".join(molecule(x, 0, m) for x, m in A5)
    s += boule(-0.3, -0.85, "N") + noeud(-0.05, -0.85, "azote N", "leg", "west")
    s += boule(1.85, -0.85, "O") + noeud(2.1, -0.85, "oxygène O", "leg", "west")
    if cor:
        s += "".join(noeud(x, 0.3, "NO$_2$", LV, "south") for x, _ in A5)
        s += notes(-0.6, -1.3, [("$2$ molécules, chacune $1$ N et $2$ O :", LV), ("on écrit $2$ NO$_2$.", LV),
                                ("N$_2$O$_4$ : une seule molécule, différente.", LO)])
    return fig(s)


FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ====================================================================== quiz 2 : transformation chimique, équation
FIGURES["b1_corrige"] = fig(verdicts([
    ("œuf qui cuit : chimique", True),
    ("beurre qui fond : physique", False),
    ("flaque qui gèle : physique", False),
    ("sirop dans l’eau : physique", False),
]))


def poele(x, y):
    return (f"\\draw[otInk!75,line width=0.9pt] ({f(x - 0.7)},{f(y + 0.35)}) -- ({f(x - 0.6)},{f(y)}) -- ({f(x + 0.6)},{f(y)}) "
            f"-- ({f(x + 0.7)},{f(y + 0.35)});\n"
            f"\\draw[otInk!75,line width=2.2pt,line cap=round] ({f(x + 0.72)},{f(y + 0.3)}) -- ({f(x + 1.3)},{f(y + 0.45)});\n")


def b2():
    s = "".join(f"\\filldraw[fill=white,draw=otInk!45,line width=0.4pt] ({f(dx - 0.05)},{f(0.04 + dy)}) rectangle ({f(dx + 0.05)},{f(0.14 + dy)});\n"
                for dx, dy in ((-0.4, 0), (-0.25, 0.02), (-0.1, 0), (0.05, 0.01), (0.2, 0), (0.35, 0.02), (-0.18, 0.11), (0.12, 0.11)))
    s += poele(0, 0) + noeud(0, -0.08, "sucre blanc", "leg", "north")
    s += fleche(1.5, 0.75, 2.6, 0.75) + noeud(2.05, 0.85, "on chauffe", LN, "south")
    s += "\\fill[brown!65!black] (3.03,0.03) -- (4.17,0.03) -- (4.21,0.15) -- (2.99,0.15) -- cycle;\n" + poele(3.6, 0)
    for dx in (-0.3, 0.0, 0.3):
        s += (f"\\draw[otInk!35,line width=0.8pt] ({f(3.6 + dx)},0.45) .. controls ({f(3.45 + dx)},0.7) and "
              f"({f(3.75 + dx)},0.85) .. ({f(3.6 + dx)},1.1);\n")
    s += noeud(3.6, -0.08, "caramel brun", "leg", "north")
    s += notes(-0.7, -0.65, [("nouvelle couleur, odeur, fumée : de", LV), ("nouvelles espèces apparaissent, c’est", LV),
                             ("une transformation chimique.", LV)])
    return fig(s)


FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = fig(tableau([["observation", "espèce"], ["eau de chaux\\\\troublée", "dioxyde\\\\de carbone"],
                                     ["bûchette\\\\rallumée", "dioxygène"], ["petite\\\\détonation", "dihydrogène"],
                                     ["sulfate de cuivre\\\\anhydre bleui", "eau"]],
                                    [3.3, 2.6], h=0.92, verts={(i, 1) for i in range(1, 5)})[0])
ETAPES_B4 = ["1. écrire N$_2$ + H$_2$ $\\rightarrow$ NH$_3$", "2. compter : $2$ N à gauche, $1$ à droite",
             "3. $2$ NH$_3$ : $2$ N, mais $6$ H à droite", "4. $3$ H$_2$ : $6$ H de chaque côté",
             "5. N$_2$ + $3$ H$_2$ $\\rightarrow$ $2$ NH$_3$ : ajustée"]
FIGURES["b4_corrige"] = fig(vchaine(ETAPES_B4, larg=6.4))


def b5():
    s = noeud(3.1, 0.3, "C$_2$H$_4$ + $3$ O$_2$ $\\rightarrow$ $2$ CO$_2$ + $2$ H$_2$O", LV, "south")
    t, _, _ = tableau([["atome", "à gauche", "à droite"], ["C", "$2$", "$2 \\times 1 = 2$"], ["H", "$4$", "$2 \\times 2 = 4$"],
                       ["O", "$3 \\times 2 = 6$", "$2 \\times 2 + 2 \\times 1 = 6$"]], [1.5, 2.0, 3.0], h=0.52,
                      verts={(3, 1), (3, 2)})
    return fig(s + t)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : conservation de la masse, combustions
def equation_boules(gauche, droite, pas, y=0.0):
    """Dessine coefficient × molécule de chaque côté ; renvoie (code, abscisses des groupes)."""
    s, x, centres = "", 0.0, []
    for cote, liste in (("g", gauche), ("d", droite)):
        for j, (k, m) in enumerate(liste):
            if j:
                s += noeud(x + 0.2, y, "$+$", "leg")
                x += 0.4
            x0 = x
            for _ in range(k):
                s += molecule(x + pas[m] / 2, y, m)
                x += pas[m]
            centres.append(((x0 + x) / 2, k, m))
        if cote == "g":
            s += fleche(x + 0.12, y, x + 0.82, y)
            x += 0.95
    return s, centres, x


def c1():
    s, centres, x = equation_boules(*EQ_C1, {"S": 0.6, "O2": 0.8, "SO2": 1.1})
    s += "".join(noeud(cx, -0.42, indices(m), LN, "north") for cx, k, m in centres)
    cg, cd = compte(EQ_C1[0]), compte(EQ_C1[1])
    s += noeud((centres[0][0] + centres[1][0]) / 2, -0.95, f"${cg['S']}$ S, ${cg['O']}$ O", LV, "north")
    s += noeud(centres[2][0], -0.95, f"${cd['S']}$ S, ${cd['O']}$ O", LV, "north")
    s += notes(-0.4, -1.5, [("les atomes se réarrangent : aucun", LV), ("n’apparaît, aucun ne disparaît.", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
C2 = DONNEES["c2"]


def c2():
    s = boite_t(0, 0, "fer : $5{,}6$ g", 2.5) + noeud(1.65, 0, "$+$", "leg") + boite_t(3.3, 0, "soufre : $3{,}2$ g", 2.5)
    s += fleche(0, -0.32, 0.95, -1.08, FLV) + fleche(3.3, -0.32, 2.35, -1.08, FLV)
    s += boite_t(1.65, -1.4, "sulfure de fer : $5{,}6 + 3{,}2 = 8{,}8$ g", 5.4, vert=True)
    s += notes(-1.1, -1.9, [("flacon fermé : la masse se conserve.", LV)])
    return fig(s)


FIGURES["c2_corrige"] = c2()
C3 = DONNEES["c3"]


def verre_eau(x, y, comprime=False, bulles=False):
    s = f"\\fill[otNavy!12] ({f(x - 0.37)},{f(y + 0.03)}) rectangle ({f(x + 0.37)},{f(y + 0.75)});\n"
    if comprime:
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({f(x + 0.75)},{f(y + 0.06)}) ellipse (0.2 and 0.06);\n"
    if bulles:
        for dx, dy in ((-0.15, 0.25), (0.1, 0.45), (-0.05, 0.6), (0.18, 0.2)):
            s += f"\\draw[otNavy!60,line width=0.4pt] ({f(x + dx)},{f(y + dy)}) circle (0.045);\n"
    s += f"\\draw[verre] ({f(x - 0.4)},{f(y + 1.0)}) -- ({f(x - 0.4)},{f(y)}) -- ({f(x + 0.4)},{f(y)}) -- ({f(x + 0.4)},{f(y + 1.0)});\n"
    return s


def c3(cor=False):
    s = verre_eau(-0.25, 0.63, comprime=True) + balance(0, 0, "$215{,}0$ g", "au départ")
    s += fleche(1.3, 1.2, 2.3, 1.2)
    s += verre_eau(3.6, 0.63, bulles=True) + balance(3.6, 0, "$213{,}7$ g", "à la fin")
    if cor:
        s += fleche(3.6, 1.75, 3.6, 2.35) + noeud(3.75, 2.05, "gaz qui\\\\s’échappe", LN, "west")
        s += notes(-0.9, -0.65, [("$215{,}0 - 213{,}7 = 1{,}3$ g de gaz", LV), ("sont partis dans l’air.", LV)])
    return fig(s)


FIGURES["c3_enonce"] = c3()
FIGURES["c3_corrige"] = c3(cor=True)
FIGURES["c4_corrige"] = fig(verdicts([
    ("combustible + comburant (dioxygène)", True),
    ("soufre → CO$_2$ ? non : pas de carbone", False),
    ("heptane C$_7$H$_{16}$ : CO$_2$ et eau", True),
    ("absorbe de l’énergie ? non : en libère", False),
    ("manque de dioxygène : CO, mortel", True),
]))
FIGURES["c5_corrige"] = fig(triangle("combustible", notes_=[("coupe-feu : plus de combustible", LV),
                                                             ("devant le feu, qui s’arrête.", LV)]))


# ====================================================================== épreuve : le ruban de magnésium
MG = DONNEES["mg"]


def contexte():
    s, _, _ = tableau([["donnée", "valeur"], ["métal", "magnésium (Mg)"], ["masse du ruban", "$3{,}6$ g"],
                       ["dioxygène utilisé", "$2{,}4$ g"], ["produit", "oxyde MgO"]], [3.5, 3.2], h=0.52)
    return fig(s)


FIGURES["x_contexte"] = contexte()


def x1():
    s = "\\node[font=\\otRegular\\fontsize{26}{28}\\selectfont,text=otNavy] at (0,0) {Mg};\n"
    s += noeud(-0.85, 0, "M : majuscule", LN, "east") + noeud(0.85, 0, "g : minuscule", LN, "west")
    s += notes(-2.4, -0.7, [("un seul symbole : le magnésium.", LV), ("« mg » : le milligramme,", LO),
                            ("une unité de masse.", LO)])
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = molecule(0.5, 0, "O2") + noeud(0.5, -0.35, "O$_2$ :\\\\$1$ molécule", LV, "north")
    s += boule(3.4, 0, "O") + boule(4.1, 0, "O") + noeud(3.75, -0.35, "$2$ O :\\\\$2$ atomes séparés", LN, "north")
    s += notes(-0.6, -1.4, [("l’indice $2$ : $2$ atomes d’oxygène liés", LV), ("dans une seule molécule.", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x2()


def x3():
    s = boite_t(0, 0, "magnésium Mg", 2.8) + noeud(1.7, 0, "$+$", "leg") + boite_t(3.4, 0, "dioxygène O$_2$", 2.8)
    s += fleche(0, -0.32, 1.0, -1.08, FLV) + fleche(3.4, -0.32, 2.4, -1.08, FLV)
    s += boite_t(1.7, -1.4, "oxyde de magnésium MgO", 4.8, vert=True)
    s += notes(-1.4, -1.9, [("réactifs : ils disparaissent ;", LV), ("produit : il apparaît.", LV)])
    return fig(s)


FIGURES["x3_corrige"] = x3()


def x4():
    s, centres, x = equation_boules(*EQ_X4, {"Mg": 0.55, "O2": 0.8, "MgO": 0.95})
    s += "".join(noeud(cx, -0.42, (f"${k}$ " if k > 1 else "") + indices(m), LN, "north") for cx, k, m in centres)
    cg, cd = compte(EQ_X4[0]), compte(EQ_X4[1])
    s += noeud((centres[0][0] + centres[1][0]) / 2, -0.95, f"${cg['Mg']}$ Mg, ${cg['O']}$ O", LV, "north")
    s += noeud(centres[2][0], -0.95, f"${cd['Mg']}$ Mg, ${cd['O']}$ O", LV, "north")
    return fig(s)


FIGURES["x4_corrige"] = x4()


def x5():
    s = boite_t(0, 0, "Mg : $3{,}6$ g", 2.3) + noeud(1.65, 0, "$+$", "leg") + boite_t(3.3, 0, "O$_2$ : $2{,}4$ g", 2.3)
    s += fleche(0, -0.32, 0.95, -1.08, FLV) + fleche(3.3, -0.32, 2.35, -1.08, FLV)
    s += boite_t(1.65, -1.4, "MgO : $3{,}6 + 2{,}4 = 6{,}0$ g", 4.6, vert=True)
    return fig(s)


FIGURES["x5_corrige"] = x5()
KX6 = 0.9


def x6():
    r, o = MG["ruban"] * KX6, MG["O2"] * KX6
    s = noeud(0, 1.55, "ruban : $3{,}6$ g", "leg", "south west")
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (0,1.05) rectangle ({f(r)},1.5);\n"
    s += noeud(0, 0.55, "poudre MgO : $6{,}0$ g", LV, "south west")
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (0,0.05) rectangle ({f(r)},0.5);\n"
    s += f"\\filldraw[fill=red!40,draw=red!60!black,line width=0.6pt] ({f(r)},0.05) rectangle ({f(r + o)},0.5);\n"
    s += noeud(r / 2, -0.05, "magnésium\\\\$3{,}6$ g", "leg", "north") + noeud(r + o / 2, -0.05, "oxygène\\\\$2{,}4$ g", "legR", "north")
    s += notes(0, -0.95, [("les $2{,}4$ g gagnés sont ceux du", LV), ("dioxygène consommé : la masse", LV), ("se conserve.", LV)])
    return fig(s)


FIGURES["x6_corrige"] = x6()


def x7():
    s = boite_t(0, 0, "atomes des réactifs : Mg et O", 5.6)
    s += fleche(0, -0.32, 0, -0.88, FLV)
    s += boite_t(0, -1.2, "atomes du produit : Mg et O", 5.6, vert=True)
    s += notes(-2.8, -1.7, [("aucun atome de carbone : pas de CO$_2$,", LV), ("l’eau de chaux reste limpide.", LV)])
    return fig(s)


FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = fig(triangle("comburant", nomme={"combustible": "combustible\\\\(magnésium)", "comburant": "comburant\\\\(dioxygène)"},
                                     notes_=[("le sable sec étouffe le feu :", LV), ("il le prive de dioxygène.", LV)], y_notes=-1.1))
