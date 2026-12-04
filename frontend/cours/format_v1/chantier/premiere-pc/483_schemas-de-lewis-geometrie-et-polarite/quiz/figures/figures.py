# -*- coding: utf-8 -*-
r"""Figures du quiz « Schémas de Lewis, géométrie et polarité » (physique-chimie Première, notion 483).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Schémas de Lewis dessinés avec la fonction du cours (../../figures/figures.py) à partir des descriptions LEWIS
(atomes, doublets non liants, liaisons, charge) : verif_quiz.py recontrôle chacune atome par atome (total d'électrons,
duet / octet, atome qui porte la charge). Charges partielles δ+ en bleu, δ− en rouge (comme le cours).
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig483_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
lewis, A, liaison_pol, dpl = _cours.lewis, _cours.A, _cours.liaison_pol, _cours.dpl

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legB/.style={leg,text=blue!70!black},
  legR/.style={leg,text=red!70!black},
  atome/.style={font=\otRegular\fontsize{12.5}{14}\selectfont,text=otInk,inner sep=0pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def croix(x, y, coul):
    return (f"\\draw[{coul},line width=0.9pt] ({f(x - 0.08)},{f(y - 0.08)}) -- ({f(x + 0.08)},{f(y + 0.08)}) "
            f"({f(x - 0.08)},{f(y + 0.08)}) -- ({f(x + 0.08)},{f(y - 0.08)});\n")


BLEU, ROUGE = "blue!70!black", "red!70!black"

# ====================================================================== schémas de Lewis (relus par verif_quiz.py)
LEWIS = {}
LEWIS["HF"] = ({"h": A("H", 0, 0), "f": A("F", 1.0, 0, d=[90, 0, 270])}, [("h", "f", 1)], 0)
LEWIS["F2"] = ({"a": A("F", 0, 0, d=[90, 180, 270]), "b": A("F", 1.05, 0, d=[90, 0, 270])}, [("a", "b", 1)], 0)
LEWIS["SiH4"] = ({"si": A("Si", 0, 0), "h1": A("H", -1.05, 0), "h2": A("H", 1.05, 0), "h3": A("H", 0, -1.0),
                  "h4": A("H", 0, 1.0)}, [("si", "h1", 1), ("si", "h2", 1), ("si", "h3", 1), ("si", "h4", 1)], 0)
LEWIS["N2H4"] = ({"n1": A("N", 0, 0, d=[90]), "n2": A("N", 1.0, 0, d=[90]), "h1": A("H", -0.9, 0), "h2": A("H", 0, -0.9),
                  "h3": A("H", 1.0, -0.9), "h4": A("H", 1.9, 0)},
                 [("n1", "n2", 1), ("n1", "h1", 1), ("n1", "h2", 1), ("n2", "h3", 1), ("n2", "h4", 1)], 0)
LEWIS["C2H2"] = ({"h1": A("H", -0.9, 0), "c1": A("C", 0, 0), "c2": A("C", 1.0, 0), "h2": A("H", 1.9, 0)},
                 [("h1", "c1", 1), ("c1", "c2", 3), ("c2", "h2", 1)], 0)
LEWIS["CS2"] = ({"s1": A("S", -1.0, 0, d=[90, 270]), "c": A("C", 0, 0), "s2": A("S", 1.0, 0, d=[90, 270])},
                [("s1", "c", 2), ("c", "s2", 2)], 0)
LEWIS["OF2"] = ({"o": A("O", 0, 0, d=[90, 270]), "f1": A("F", -1.0, 0, d=[90, 180, 270]), "f2": A("F", 1.0, 0, d=[90, 0, 270])},
                [("o", "f1", 1), ("o", "f2", 1)], 0)
LEWIS["NCl3"] = ({"n": A("N", 0, 0, d=[90]), "c1": A("Cl", -1.1, 0, d=[90, 180, 270]), "c2": A("Cl", 1.1, 0, d=[90, 0, 270]),
                  "c3": A("Cl", 0, -1.1, d=[0, 180, 270])}, [("n", "c1", 1), ("n", "c2", 1), ("n", "c3", 1)], 0)
LEWIS["NF3"] = ({"n": A("N", 0, 0, d=[90]), "f1": A("F", -1.0, 0, d=[90, 180, 270]), "f2": A("F", 1.0, 0, d=[90, 0, 270]),
                 "f3": A("F", 0, -1.0, d=[0, 180, 270])}, [("n", "f1", 1), ("n", "f2", 1), ("n", "f3", 1)], 0)
LEWIS["NH2-"] = ({"n": A("N", 0, 0, d=[90, 270], q=("-", 45)), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
                 [("n", "h1", 1), ("n", "h2", 1)], -1)
LEWIS["COCl2"] = ({"c": A("C", 0, 0), "o": A("O", 0, 0.95, d=[0, 180]), "cl1": A("Cl", -1.1, 0, d=[90, 180, 270]),
                   "cl2": A("Cl", 1.1, 0, d=[90, 0, 270])}, [("c", "o", 2), ("c", "cl1", 1), ("c", "cl2", 1)], 0)
LEWIS["HOCl"] = ({"h": A("H", -0.78, -0.6), "o": A("O", 0, 0, d=[60, 120]), "cl": A("Cl", 0.88, -0.66, d=[53, -37, -127])},
                 [("o", "h", 1), ("o", "cl", 1)], 0)
LEWIS["CH3NH2"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9),
                    "n": A("N", 1.0, 0, d=[90]), "h4": A("H", 1.0, -0.9), "h5": A("H", 1.9, 0)},
                   [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "n", 1), ("n", "h4", 1), ("n", "h5", 1)], 0)
LEWIS["CF4"] = ({"c": A("C", 0, 0), "f1": A("F", 0, 1), "f2": A("F", -1, 0), "f3": A("F", 1, 0), "f4": A("F", 0, -1)},
                [("c", "f1", 1), ("c", "f2", 1), ("c", "f3", 1), ("c", "f4", 1)], 0)
for _k in ("f1", "f2", "f3", "f4"):
    LEWIS["CF4"][0][_k]["d"] = [0, 90, 180]                      # 3 doublets (positions sans objet : non dessiné)
LEWIS["CHF3"] = ({"c": A("C", 0, 0), "h": A("H", 0, 1), "f2": A("F", -1, 0, d=[0, 90, 180]), "f3": A("F", 1, 0, d=[0, 90, 180]),
                  "f4": A("F", 0, -1, d=[0, 90, 180])}, [("c", "h", 1), ("c", "f2", 1), ("c", "f3", 1), ("c", "f4", 1)], 0)
LEWIS["H2O2"] = ({"h1": A("H", -0.9, 0), "o1": A("O", 0, 0, d=[90, 270]), "o2": A("O", 1.0, 0, d=[90, 270]), "h2": A("H", 1.9, 0)},
                 [("h1", "o1", 1), ("o1", "o2", 1), ("o2", "h2", 1)], 0)
LEWIS["HO2-"] = ({"h": A("H", -0.9, 0), "o1": A("O", 0, 0, d=[90, 270]), "o2": A("O", 1.0, 0, d=[90, 0, 270], q=("-", 45))},
                 [("h", "o1", 1), ("o1", "o2", 1)], -1)
POINTS["lewis"] = LEWIS


def dessin(nom, dx=0.0, dy=0.0, titre=None, ytitre=None):
    at, li, _q = LEWIS[nom]
    return lewis(at, li, dx=dx, dy=dy, titre=titre, ytitre=ytitre)


# ====================================================================== quiz 1
# a1 / a2 : extrait du tableau périodique (lignes 2 et 3, colonnes 14 à 17)
_s = ""
for _j, _col in enumerate((14, 15, 16, 17)):
    _s += noeud(1.35 + 1.0 * _j, 0.25, f"{_col}", "leg,text=otMuted")
for _i, (_lig, _els) in enumerate(((2, "C N O F"), (3, "Si P S Cl"))):
    _y = -0.5 - 1.0 * _i
    _s += noeud(0.75, _y, f"ligne {_lig}", "leg,text=otMuted", "east")
    for _j, _el in enumerate(_els.split()):
        _x = 0.85 + 1.0 * _j
        _s += f"\\filldraw[fill=otSky!60,draw=otInk!55,line width=0.5pt] ({f(_x)},{f(_y + 0.5)}) rectangle ({f(_x + 1.0)},{f(_y - 0.5)});\n"
        _s += noeud(_x + 0.5, _y, _el, "atome")
FIGURES["a1_enonce"] = fig(_s + noeud(2.85, 0.55, "colonne", "leg,text=otMuted", "south"))

FIGURES["a1_corrige"] = fig(dessin("HF", 0.6, 0)
                            + notes(-0.2, -0.65, [(r"F : $7$ e$^-$ de valence, il en manque $1$", "legG"),
                                                  (r"$1$ liaison $+ 3$ doublets $= 8$ électrons", LV)]))
FIGURES["a2_corrige"] = fig(dessin("SiH4", 1.2, 0)
                            + noeud(2.55, 0.35, r"Si : $4$ doublets\\liants $= 8$ e$^-$", LV, "west")
                            + noeud(2.55, -0.75, r"H : $1$ doublet\\$= 2$ e$^-$", LV, "west"))
FIGURES["a3_corrige"] = fig(dessin("N2H4", 0.9, 0)
                            + notes(-0.2, -1.25, [(r"$5$ liants $+ 2$ non liants $= 7$ doublets", LV),
                                                  (r"$14$ électrons de valence $= 7$ doublets", "legG")]))
FIGURES["a4_corrige"] = fig(dessin("C2H2", 0.9, 0, r"$\cm{C2H2}$ : liaison triple", -0.6)
                            + dessin("CS2", 4.75, 0, r"$\cm{CS2}$ : 2 doubles", -0.6)
                            + dessin("OF2", 1.35, -2.0, r"$\cm{OF2}$ : 2 non liants sur O", -3.75)
                            + dessin("NCl3", 4.65, -2.0, r"$\cm{NCl3}$ : 1 sur N", -3.75)
                            + notes(-0.2, -4.2, [("octet partout ; duet pour H", LV)]))
FIGURES["a5_corrige"] = fig(dessin("NH2-", 1.2, 0)
                            + notes(-0.2, -0.65, [(r"$5 + 2 + 1 = 8$ électrons : $4$ doublets", "legG"),
                                                  (r"N : $2 + 2 \times 2 = 6$ e$^-$ au lieu de $5$", LV), (r"l'azote porte la charge $-$", LV)]))

# ====================================================================== quiz 2
# b1 : NF3 en Cram (doublets des fluors non dessinés, comme dans le cours)
_at = {"n": A("N", 0, 0, d=[90]), "f2": A("F", -0.95, -0.4), "f3": A("F", 0.45, -0.85), "f4": A("F", 0.95, -0.25)}
_li = [("n", "f2", 1), ("n", "f3", 1, "coin"), ("n", "f4", 1, "hach")]
FIGURES["b1_corrige"] = fig(lewis(_at, _li, dx=1.6, dy=0)
                            + notes(-0.2, -1.3, [("pyramidale : 3 liaisons et 1 doublet", LV),
                                                 ("(doublets des fluors non dessinés)", "legG")]))

# b2 : éthyne linéaire
FIGURES["b2_corrige"] = fig(dessin("C2H2", 1.1, 0)
                            + noeud(1.1, -0.4, r"$180°$", "legO", "north") + noeud(2.1, -0.4, r"$180°$", "legO", "north")
                            + notes(-0.2, -0.95, [("2 directions par carbone", "legG"), ("molécule linéaire", LV)]))

# b3 : phosgène
FIGURES["b3_corrige"] = fig(dessin("COCl2", 1.5, 0)
                            + notes(-0.2, -0.65, [(r"$4$ doublets liants (C=O, 2 C–Cl)", "legG"),
                                                  (r"$2 + 3 + 3 = 8$ doublets non liants", LV)]))

# b4 : acide hypochloreux coudé
FIGURES["b4_corrige"] = fig(dessin("HOCl", 1.0, 0)
                            + notes(-0.2, -1.35, [("autour de O : 4 directions", "legG"),
                                                  ("molécule coudée", LV)]))

# b5 : méthylamine
FIGURES["b5_corrige"] = fig(dessin("CH3NH2", 0.9, 0)
                            + notes(-0.2, -1.35, [("autour de C : tétraédrique", LV),
                                                  ("autour de N : pyramidale", LV)]))

# ====================================================================== quiz 3
FIGURES["c1_corrige"] = fig(liaison_pol("H", "F", 2.20, 3.98, 1.0, 0)
                            + notes(-0.2, -0.95, [(r"le fluor attire le doublet : $\delta-$ sur F", LV)]))

# c2 : S–H sous le seuil
_k = 8.0
_s = f"\\fill[otInk!30] (0,-0.2) rectangle ({f(0.38 * _k)},0.2);\n"
_s += noeud(-0.1, 0, "S–H", "leg", "east")
_s += noeud(0.38 * _k - 0.45, -0.24, r"$0{,}38$", "leg", "north")
_s += f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] ({f(0.4 * _k)},0.45) -- ({f(0.4 * _k)},-0.45);\n"
_s += noeud(0.4 * _k, 0.47, r"seuil $0{,}4$", "legO", "south")
_s += "\\draw[otInk!60,line width=0.6pt] (0,0.35) -- (0,-0.35);\n"
FIGURES["c2_corrige"] = fig(_s + notes(-0.9, -0.8, [(r"$\Delta\chi = 2{,}58 - 2{,}20 = 0{,}38 < 0{,}4$", LV),
                                                    ("considérée comme non polarisée", "legG")]))
POINTS["c2"] = {"d": round(2.58 - 2.20, 2)}

# c3 : OF2 coudée, polaire
_at = {"o": A("O", 0, 0), "f1": A("F", -0.75, -0.58), "f2": A("F", 0.75, -0.58)}
_s = lewis(_at, [("o", "f1", 1), ("o", "f2", 1)], dx=1.3, dy=0)
_s += dpl(1.3, 0.22, r"$2\delta+$", "+") + dpl(0.55, -0.8, r"$\delta-$", "-", "north") + dpl(2.05, -0.8, r"$\delta-$", "-", "north")
_s += croix(1.3, -0.58, ROUGE) + noeud(1.3, -0.72, r"$G_-$", f"leg,text={ROUGE}", "north")
_s += noeud(1.6, 0.05, r"$G_+$ en O", f"leg,text={BLEU}", "west")
FIGURES["c3_corrige"] = fig(_s + notes(-0.2, -1.4, [(r"coudée : $G_+$ et $G_-$ distincts", LV), ("molécule polaire", LV)]))

# c4 : énoncé (Cram) et corrigé (tableau)
def _tetra(x0, y0, haut):
    at = {"c": A("C", 0, 0), "a1": A(haut, 0, 1.0), "a2": A("F", -0.95, -0.4), "a3": A("F", 0.45, -0.85), "a4": A("F", 0.95, -0.25)}
    li = [("c", "a1", 1), ("c", "a2", 1), ("c", "a3", 1, "coin"), ("c", "a4", 1, "hach")]
    return lewis(at, li, dx=x0, dy=y0)


_s = _tetra(1.0, 0, "F") + noeud(1.0, -1.25, r"$\cm{CF4}$", "legN", "north")
_s += _tetra(4.2, 0, "H") + noeud(4.2, -1.25, r"$\cm{CHF3}$", "legN", "north")
_s += lewis({"h": A("H", 0, 0), "f": A("F", 1.0, 0)}, [("h", "f", 1)], dx=0.5, dy=-2.35) + noeud(1.0, -2.75, r"$\cm{HF}$", "legN", "north")
_s += lewis({"a": A("F", 0, 0), "b": A("F", 1.05, 0)}, [("a", "b", 1)], dx=3.7, dy=-2.35) + noeud(4.2, -2.75, r"$\cm{F2}$", "legN", "north")
FIGURES["c4_enonce"] = fig(_s + noeud(2.6, -3.3, "(doublets non liants non dessinés)", "legG", "north"))
_t, _w, _b = tableau([["", "liaisons polarisées", "polarité"],
                      [r"$\cm{CF4}$", "4 C–F (tétraèdre)", "apolaire"],
                      [r"$\cm{CHF3}$", "3 C–F (C–H : non)", "polaire"],
                      [r"$\cm{HF}$", "H–F", "polaire"],
                      [r"$\cm{F2}$", "aucune", "apolaire"]], [1.1, 3.35, 1.75], verts={(i, 2) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"$\Delta\chi$ : C–F $1{,}43$ ; C–H $0{,}35$ ; H–F $1{,}78$", "legG")]))
POINTS["c4"] = {"CF": round(3.98 - 2.55, 2), "CH": round(2.55 - 2.20, 2), "HF": round(3.98 - 2.20, 2)}

# c5 : affichage du programme
_aff = [("Si-H -0.3", "non polarisée", "leg,text=otMuted"), ("S-H 0.38", "non polarisée", "leg,text=otMuted"),
        ("H-F -1.78", "polarisée", LV)]
_s = "\\fill[otInk!6] (0,0.35) rectangle (2.55,-1.55);\n\\draw[otInk!45,line width=0.6pt] (0,0.35) rectangle (2.55,-1.55);\n"
_s += noeud(0.05, 0.55, "affichage", "leg,text=otMuted", "south west")
for _i, (_l, _c, _st) in enumerate(_aff):
    _s += noeud(0.15, -0.6 * _i, f"\\texttt{{{_l}}}", "leg", "west")
    _s += noeud(2.75, -0.6 * _i, _c, _st, "west")
FIGURES["c5_corrige"] = fig(_s + notes(-0.1, -1.75, [(r"on compare $|d|$ au seuil $0{,}4$", LV)]))
POINTS["c5"] = {"affiche": [l for l, _c, _s2 in _aff]}

# ====================================================================== épreuve : l'eau oxygénée
# Cram « livre ouvert » : O–O dans le plan ; un H vers l'avant (coin), l'autre vers l'arrière (hachures) ;
# vue choisie le long de la bissectrice des deux plans H–O–O : les deux H du même côté de O–O.
H2O2_CRAM = ({"o1": A("O", 0, 0), "o2": A("O", 1.15, 0), "h1": A("H", -0.3, 0.9), "h2": A("H", 1.45, 0.9)},
             [("o1", "o2", 1), ("o1", "h1", 1, "coin"), ("o2", "h2", 1, "hach")])


def h2o2_cram(dx, dy):
    return lewis(*H2O2_CRAM, dx=dx, dy=dy)


FIGURES["ex_enonce"] = fig(h2o2_cram(1.0, 0) + noeud(1.575, -0.4, r"$\cm{H2O2}$ en Cram", "legN", "north")
                           + noeud(1.575, -0.85, "coin : vers l'avant\\\\hachures : vers l'arrière", "legG", "north"))

_t, _w, _b = tableau([["atome", "nombre", "valence", "total"], ["H", "2", "1", "2"], ["O", "2", "6", "12"],
                      ["", "", "molécule", "14"]], [1.4, 1.5, 1.85, 1.2], verts={(3, 2), (3, 3)})
FIGURES["x1_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"$14$ électrons, soit $7$ doublets", LV)]))

FIGURES["x2_corrige"] = fig(lewis({"o": A("O", 0, 0, d=[90, 180], e=[0, 270])}, [], dx=0.6, dy=0)
                            + noeud(1.25, 0, r"$6$ électrons de valence", "leg", "west")
                            + notes(-0.2, -0.65, [(r"il en manque $2$ : $2$ liaisons", LV)]))
FIGURES["x3_corrige"] = fig(dessin("H2O2", 0.9, 0)
                            + notes(-0.2, -0.65, [(r"$3$ liants $+ 4$ non liants $= 7$ doublets", "legG"),
                                                  (r"$2$ doublets non liants sur chaque O", LV)]))
FIGURES["x4_corrige"] = fig(dessin("H2O2", 0.9, 0)
                            + "".join(noeud(0.9 + x, -0.45, t, LV, "north") for x, t in
                                      ((-0.9, r"$2$ e$^-$"), (0.0, r"$8$ e$^-$"), (1.0, r"$8$ e$^-$"), (1.9, r"$2$ e$^-$")))
                            + notes(-0.2, -1.05, [("duet pour H, octet pour O", LV)]))
FIGURES["x5_corrige"] = fig(lewis({"o": A("O", 0, 0, d=[60, 120]), "h": A("H", -0.78, -0.6), "x": A("O", 0.84, -0.64)},
                                  [("o", "h", 1), ("o", "x", 1)], dx=1.1, dy=0)
                            + noeud(2.25, -0.64, "(l'autre O)", "legG", "west")
                            + notes(-0.2, -1.2, [("2 liaisons + 2 doublets", "legG"),
                                                 ("autour de chaque O : coudée", LV)]))
FIGURES["x6_corrige"] = fig(liaison_pol("O", "H", 3.44, 2.20, 1.0, 0) + liaison_pol("O", "O", 3.44, 3.44, 1.0, -1.5)
                            + notes(-0.2, -2.45, [("seules les 2 liaisons O–H sont polarisées", LV)]))

_s = h2o2_cram(1.0, 0)
_s += dpl(1.0, -0.3, r"$\delta-$", "-", "north") + dpl(2.15, -0.3, r"$\delta-$", "-", "north")
_s += dpl(0.48, 0.9, r"$\delta+$", "+", "east") + dpl(2.67, 0.9, r"$\delta+$", "+", "west")
_s += croix(1.575, 0.0, ROUGE) + noeud(1.575, -0.18, r"$G_-$", f"leg,text={ROUGE}", "north")
_s += croix(1.575, 0.9, BLEU) + noeud(1.575, 1.04, r"$G_+$", f"leg,text={BLEU}", "south")
FIGURES["x7_corrige"] = fig(_s + notes(-0.2, -0.75, [(r"$G_+$ (milieu des H) $\neq$ $G_-$ (milieu de O–O)", LV),
                                                     ("molécule polaire", LV)]))
POINTS["x7"] = {"Gp": (1.575, 0.9), "Gm": (1.575, 0.0)}
FIGURES["x8_corrige"] = fig(dessin("HO2-", 0.9, 0)
                            + notes(-0.2, -0.65, [(r"$14$ électrons : $2$ liants, $5$ non liants", "legG"),
                                                  (r"O terminal : $1 + 3 \times 2 = 7$ e$^-$", LV), (r"au lieu de $6$ : charge $-$", LV)]))
