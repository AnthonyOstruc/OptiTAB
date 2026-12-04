# -*- coding: utf-8 -*-
r"""Figures du quiz « Vers des entités plus stables » (physique-chimie Seconde, notion 502).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Schémas de Lewis dessinés avec le module du cours (../../figures/figures.py : lewis, configuration) ; couches
électroniques en cercles (noyau rouge, électrons en points, couche externe en vert dans les corrigés) ; cations en
orange, anions en vert. Valeurs relues par verif_quiz.py (POINTS). Énoncés sans vert ; largeur ≤ 6,5 cm ;
aucun texte posé sur un trait ; atomes dessinés sans respecter l'échelle.
"""
import importlib.util
from math import cos, radians, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig502_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
lewis, A, configuration, charge_ion, SYMBOLES = _cours.lewis, _cours.A, _cours.configuration, _cours.charge_ion, _cours.SYMBOLES
M_COURS = _cours.M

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
  atome/.style={font=\otRegular\fontsize{12.5}{14}\selectfont,text=otInk,inner sep=0pt},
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


def rappel(x0, y0, x1, y1, t, st="petit", ancre="north"):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n" + noeud(x1, y1 - 0.03, t, st, ancre)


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


def couches(x, y, nb, r0=0.3, pas=0.26, vert=True):
    """Noyau (rouge) et couches électroniques (cercles) ; nb = électrons par couche ; couche externe verte si vert."""
    s = f"\\shade[ball color=red!60] ({f(x)},{f(y)}) circle (0.1);\n"
    for k, n in enumerate(nb):
        R = r0 + pas * k
        s += f"\\draw[otInk!40,line width=0.5pt] ({f(x)},{f(y)}) circle ({f(R)});\n"
        c = VD if (vert and k == len(nb) - 1) else "otNavy"
        for i in range(n):
            a = radians(90 + 360 * i / n + (22.5 if n == 8 else 0))
            s += f"\\fill[{c}] ({f(x + R * cos(a))},{f(y + R * sin(a))}) circle (0.055);\n"
    return s


def bille(x, y, t, r, cation):
    rem, cont = ("otOrange!16", OR) if cation else ("otGreen!18", VD)
    return f"\\filldraw[fill={rem},draw={cont},line width=0.7pt] ({f(x)},{f(y)}) circle ({f(r)});\n" + noeud(x, y, t, "petit")


def barres(donnees, ech, h=0.42, pas=0.62, xg=1.15):
    """Barres horizontales : (étiquette, valeur en eV, couleur de remplissage, couleur du texte)."""
    s = ""
    for i, (lab, v, rem, tx) in enumerate(donnees):
        y = -pas * i
        s += noeud(xg - 0.1, y, lab, f"cel,text={tx}", "east")
        s += f"\\filldraw[fill={rem},draw=otInk!50,line width=0.5pt] ({f(xg)},{f(y - h / 2)}) rectangle ({f(xg + v * ech)},{f(y + h / 2)});\n"
        s += noeud(xg + v * ech + 0.08, y, f"${str(v).replace('.', '{,}')}$ eV", f"cel,text={tx}", "west")
    return s


def eclat(n, cap=None):
    return [n] if cap is None else [n, cap]


# molécules du quiz (mêmes conventions que le cours : d = angles des doublets non liants, e = électrons seuls)
MQ = {
    "HF": ({"h": A("H", 0, 0), "f": A("F", 1.0, 0, d=[90, 0, 270])}, [("h", "f", 1)]),
    "CH3Cl": ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9),
               "cl": A("Cl", 1.1, 0, d=[90, 0, 270])},
              [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "cl", 1)]),
    "H2O2": ({"h1": A("H", -0.85, -0.5), "o1": A("O", 0, 0, d=[105, 285]), "o2": A("O", 1.0, 0, d=[105, 285]),
              "h2": A("H", 1.85, 0.5)},
             [("h1", "o1", 1), ("o1", "o2", 1), ("o2", "h2", 1)]),
    "CO2": M_COURS["CO2"],
    "F2": ({"a": A("F", 0, 0, d=[90, 180, 270]), "b": A("F", 1.05, 0, d=[90, 0, 270])}, [("a", "b", 1)]),
}


def doublets(nom):
    at, li = MQ[nom]
    return sum(n for _, _, n in li), sum(len(v.get("d", [])) for v in at.values())


def autour(nom, cle):
    at, li = MQ[nom]
    return 2 * len(at[cle].get("d", [])) + 2 * sum(n for a, b, n in li if cle in (a, b))


def valence_mol(nom):
    v = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7}
    return sum(v[a["s"]] for a in MQ[nom][0].values())


# ====================================================================== quiz 1
# a1 : argon, octet
_c = couches(0.95, 0.0, [2, 8, 8])
_c += notes(2.1, 0.75, [("$1s^2\\,2s^2\\,2p^6\\,3s^2\\,3p^6$", "legN"), ("couche externe $n = 3$ :", LV),
                        ("$2 + 6 = 8$ électrons", LV), ("octet : atome stable (argon)", LV)], pas=0.45)
FIGURES["a1_corrige"] = fig(_c + notes(-0.05, -1.05, [("couches $n = 1$, $2$, $3$ de l’intérieur vers l’extérieur", "legG")]))
POINTS["a1"] = {"couches": [2, 8, 8]}

# a2 : duet de l'hélium, octet du néon
_c = couches(0.65, 0.0, [2]) + couches(3.6, 0.0, [2, 8])
_c += noeud(0.65, -0.72, "hélium : $1s^2$", "cel", "north") + noeud(3.6, -0.72, "néon : $1s^2\\,2s^2\\,2p^6$", "cel", "north")
FIGURES["a2_corrige"] = fig(_c + notes(-0.2, -1.3, [("hélium : couche $n = 1$ pleine avec $2$ e : duet", LV),
                                                    ("néon : couche $n = 2$ pleine avec $8$ e : octet", LV),
                                                    ("tous deux stables", LV)], pas=0.5))
POINTS["a2"] = {"He": [2], "Ne": [2, 8]}

# a3 : Be → Be2+
_c = couches(0.6, 0.0, [2, 2]) + couches(3.9, 0.0, [2])
_c += fleche(1.35, 0.0, 3.35, 0.0, "flO") + noeud(2.35, 0.1, "perd $2$ électrons", "petit,text=otOrange!80!black", "south")
_c += noeud(0.6, -0.72, "atome Be : $4$ e", "cel", "north") + noeud(3.9, -0.72, "ion Be$^{2+}$ : $2$ e", f"cel,text={VD}", "north")
FIGURES["a3_corrige"] = fig(_c + notes(-0.2, -1.3, [("$4$ protons ; $4 - 2 = 2$ électrons", LV),
                                                    ("$1s^2$ : la configuration de l’hélium", LV)], pas=0.5))
POINTS["a3"] = {"atome": [2, 2], "ion": [2]}

# a4 : quatre atomes, quatre ions
_Z4 = [12, 11, 8, 17]
_lig = [["$Z$", "gaz noble", "écart", "ion"]]
_noms = {11: "Na", 12: "Mg", 8: "O", 17: "Cl"}
_gaz = {10: "Ne", 18: "Ar", 2: "He"}
for _z in _Z4:
    _q = charge_ion(_z)
    _g = _z - _q
    _ech = f"perd ${_q}$" if _q > 0 else f"gagne ${-_q}$"
    _sg = "" if abs(_q) == 1 else str(abs(_q))
    _lig.append([f"${_z}$", f"{_gaz[_g]} (${_g}$)", _ech, f"{_noms[_z]}$^{{{_sg}{'+' if _q > 0 else '-'}}}$"])
_t, _w, _b = tableau(_lig, [0.9, 1.7, 1.8, 1.4], h=0.52, verts={(i, 3) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("pour $Z = 17$ : l’argon ($1$ case), pas le néon", "legO")]))
POINTS["a4"] = {"Z": _Z4, "charges": [charge_ion(z) for z in _Z4]}

# a5 : Al(OH)3
_c = bille(0.55, 0.0, "Al$^{3+}$", 0.42, True)
for _k, _y in enumerate((0.78, 0.0, -0.78)):
    _c += bille(1.75, _y, "HO$^{-}$", 0.34, False)
_c += noeud(2.35, 0.25, "$+3e$", f"cel,text={OR}", "west") + noeud(2.35, -0.25, "$3 \\times (-e)$", f"cel,text={VD}", "west")
FIGURES["a5_corrige"] = fig(_c + notes(-0.1, -1.3, [("$+3 - 3 = 0$ : $\\mathrm{Al(OH)_3}$", LV),
                                                    ("de même : $\\mathrm{Al(NO_3)_3}$", LV),
                                                    ("Al$^{3+}$ : $13 - 3 = 10$ électrons", "legG")], pas=0.5))
POINTS["a5"] = {"cation": 3, "anions": [-1, -1, -1]}

# ====================================================================== quiz 2
# b1 : ion polyatomique
_lig = [["ion", "atomes", "type"],
        ["$\\mathrm{NO_3^{-}}$", "$1 + 3 = 4$", "polyatomique"],
        ["$\\mathrm{F^{-}}$", "$1$", "monoatomique"],
        ["$\\mathrm{Mg^{2+}}$", "$1$", "monoatomique"],
        ["$\\mathrm{O^{2-}}$", "$1$", "monoatomique"]]
_t, _w, _b = tableau(_lig, [1.3, 1.7, 3.1], h=0.52, verts={(1, 0), (1, 1), (1, 2)})
FIGURES["b1_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("l’exposant donne la charge, pas les atomes", "legG")]))
POINTS["b1"] = {"atomes": {"NO3-": 4, "F-": 1, "Mg2+": 1, "O2-": 1}}

# b2 : un électron de chaque atome
_c = lewis({"h": A("H", 0, 0, e=[0])}, [])
_c += noeud(0.62, 0.0, "$+$", "cel")
_c += lewis({"f": A("F", 1.3, 0, d=[90, 0, 270], e=[180])}, [])
_c += fleche(1.95, 0.0, 2.75, 0.0, "flV")
_c += lewis(*MQ["HF"], dx=3.25)
_c += rappel(3.75, -0.06, 3.75, -0.62, "doublet liant", f"petit,text={VD}")
FIGURES["b2_corrige"] = fig(_c + notes(-0.25, -1.05, [("un électron apporté par chaque atome", LV),
                                                      ("H : duet ; F : octet", LV)], pas=0.5))
POINTS["b2"] = {"H": 1, "F": 7}

# b3 : Al2(SO4)3
_c = bille(0.5, 0.48, "Al$^{3+}$", 0.4, True) + bille(0.5, -0.48, "Al$^{3+}$", 0.4, True)
for _y in (0.92, 0.0, -0.92):
    _c += bille(1.75, _y, "SO$_4^{2-}$", 0.4, False)
_c += noeud(2.35, 0.3, "$2 \\times (+3e) = +6e$", f"cel,text={OR}", "west")
_c += noeud(2.35, -0.3, "$3 \\times (-2e) = -6e$", f"cel,text={VD}", "west")
FIGURES["b3_corrige"] = fig(_c + notes(-0.1, -1.5, [("$\\mathrm{Al_2(SO_4)_3}$ : charge totale nulle", LV)]))
POINTS["b3"] = {"cations": [3, 3], "anions": [-2, -2, -2]}

# b4 : chlorométhane
_c = lewis(*MQ["CH3Cl"], dx=0.9)
_c += notes(2.95, 0.75, [("C : $4$ liaisons", "legN"), ("H : $1$ ; Cl : $1$", "legN"), ("Cl : $3$ doublets", LV),
                         ("non liants", LV)], pas=0.42)
FIGURES["b4_corrige"] = fig(_c + notes(-0.2, -1.25, [("$8$ électrons autour de C et de Cl", LV), ("$2$ autour de chaque H", LV)], pas=0.5))
POINTS["b4"] = {"doublets": doublets("CH3Cl"), "C": autour("CH3Cl", "c"), "Cl": autour("CH3Cl", "cl"), "H": autour("CH3Cl", "h1")}

# b5 : peroxyde d'hydrogène
_c = lewis(*MQ["H2O2"], dx=1.0, dy=0.0)
FIGURES["b5_corrige"] = fig(_c + notes(-0.2, -0.95, [("$3$ doublets liants, tous simples", LV),
                                                     ("$2$ doublets non liants par oxygène", LV),
                                                     ("$3 + 4 = 7$ doublets $= 14$ électrons", LV),
                                                     ("chaque H : $2$ électrons (duet)", "legG")], pas=0.5))
POINTS["b5"] = {"doublets": doublets("H2O2"), "valence": valence_mol("H2O2"), "O": autour("H2O2", "o1"), "H": autour("H2O2", "h1")}

# ====================================================================== quiz 3
# c1 : rompre ou former la liaison C–O
_c = "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,2.75);\n"
_c += noeud(-0.08, 1.35, "énergie", "petit,text=otMuted,rotate=90", "south")
_c += "\\draw[otNavy,line width=1.1pt] (0.3,0.4) -- (5.6,0.4);\n\\draw[otNavy,line width=1.1pt] (0.3,2.25) -- (5.6,2.25);\n"
_c += noeud(0.4, 0.32, "atomes liés : C–O", "legN", "north west") + noeud(0.4, 2.33, "atomes C et O séparés", "legN", "south west")
_c += fleche(1.3, 0.48, 1.3, 2.17, "flV") + noeud(1.45, 1.62, "rompre : fournir $3{,}7$ eV", LV, "west")
_c += fleche(5.3, 2.17, 5.3, 0.48, "flO") + noeud(5.15, 1.0, "former : libère $3{,}7$ eV", "legO", "east")
FIGURES["c1_corrige"] = fig(_c)
POINTS["c1"] = {"E": 3.7}

# c2 : liaisons carbone–azote
_c = barres([("C–N", 3.2, "otOrange!14", OR), ("C=N", 6.4, "otSky", "otNavy"), ("C$\\equiv$N", 9.2, "otGreen!20", VD)], 0.42)
FIGURES["c2_corrige"] = fig(_c + notes(-0.05, -1.65, [("triple : la plus difficile à rompre", LV)]))
POINTS["c2"] = {"C-N": 3.2, "C=N": 6.4, "C#N": 9.2}

# c3 : dioxyde de carbone
FIGURES["c3_enonce"] = fig(lewis(*MQ["CO2"], dx=1.4) + noeud(1.4, -0.75, "dioxyde de carbone", "legG", "north"))
_c = lewis(*MQ["CO2"], dx=1.4)
_c += rappel(0.93, -0.08, 0.6, -0.65, "$8{,}3$ eV", f"cel,text={VD}") + rappel(1.87, -0.08, 2.2, -0.65, "$8{,}3$ eV", f"cel,text={VD}")
FIGURES["c3_corrige"] = fig(_c + notes(-0.4, -1.25, [("$2$ liaisons doubles : $2 \\times 8{,}3 = 16{,}6$ eV", LV),
                                                     ("et non $4 \\times 8{,}3$ (une double $=$ une liaison)", "legO")], pas=0.5))
POINTS["c3"] = {"liaisons_doubles": sum(1 for _, _, n in MQ["CO2"][1] if n == 2), "E": 2 * 8.3}

# c4 : eV → J
_lig = [["eV", "$\\times 1{,}60$", "joules"],
        ["$2{,}0$", "$3{,}2$", "$3{,}2 \\times 10^{-19}$"],
        ["$5{,}0$", "$8{,}0$", "$8{,}0 \\times 10^{-19}$"],
        ["$0{,}50$", "$0{,}80$", "$8{,}0 \\times 10^{-20}$"],
        ["$10$", "$16$", "$1{,}6 \\times 10^{-18}$"]]
_t, _w, _b = tableau(_lig, [1.3, 1.5, 2.6], h=0.52, verts={(i, 2) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("on multiplie par $1{,}60 \\times 10^{-19}$", "legG")]))
POINTS["c4"] = {"eV": [2.0, 5.0, 0.5, 10.0], "J": [3.2e-19, 8.0e-19, 8.0e-20, 1.6e-18]}

# c5 : déroulé du programme
_rows = []
for _nom, _v in (("H", 1), ("C", 4), ("N", 5), ("O", 6), ("Cl", 7)):
    _cib = 2 if _nom == "H" else 8
    _rows.append((_nom, _v, _cib, _cib - _v, (_v - (_cib - _v)) // 2))
_lig = [["\\texttt{nom}", "\\texttt{v}", "\\texttt{cible}", "\\texttt{liaisons}", "\\texttt{doublets}"]]
_lig += [[f"\\texttt{{{a}}}", f"${b}$", f"${c}$", f"${d}$", f"${e}$"] for a, b, c, d, e in _rows]
_t, _w, _b = tableau(_lig, [1.05, 0.8, 1.3, 1.7, 1.7], h=0.48, verts={(1, 2), (1, 3), (1, 4)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("sans le test : $8 - 1 = 7$ et $(1 - 7)$ \\texttt{//} $2 = -3$", "legO"),
                                                        ("\\texttt{doublets} : doublets non liants", "legG")], pas=0.5))
POINTS["c5"] = {"lignes": [f"{a} {d} {e}" for a, b, c, d, e in _rows], "sans_if_H": (8 - 1, (1 - 7) // 2)}

# ====================================================================== épreuve : le fluor du dentifrice
_c = "\\draw[otNavy,fill=otSky,line width=0.7pt,rounded corners=4pt] (0,0) rectangle (1.9,0.7);\n"
_c += "\\draw[otInk!60,fill=otInk!25,line width=0.6pt] (1.9,0.18) rectangle (2.25,0.52);\n"
_c += "\\draw[otNavy,line width=0.6pt] (0.12,0.08) -- (0.12,0.62);\n"
_c += noeud(1.1, -0.12, "dentifrice\\\\(fluorure de sodium)", "petit", "north")
_x, _y, _a, _o = 2.9, 0.0, 0.62, (0.26, 0.2)
_c += f"\\filldraw[fill=otOrange!14,draw=otInk!60,line width=0.6pt] ({f(_x)},{f(_y)}) rectangle ({f(_x + _a)},{f(_y + _a)});\n"
_c += (f"\\filldraw[fill=otOrange!8,draw=otInk!60,line width=0.6pt] ({f(_x)},{f(_y + _a)}) -- ({f(_x + _o[0])},{f(_y + _a + _o[1])}) -- "
       f"({f(_x + _a + _o[0])},{f(_y + _a + _o[1])}) -- ({f(_x + _a)},{f(_y + _a)}) -- cycle;\n")
_c += (f"\\filldraw[fill=otOrange!24,draw=otInk!60,line width=0.6pt] ({f(_x + _a)},{f(_y)}) -- ({f(_x + _a + _o[0])},{f(_y + _o[1])}) -- "
       f"({f(_x + _a + _o[0])},{f(_y + _a + _o[1])}) -- ({f(_x + _a)},{f(_y + _a)}) -- cycle;\n")
_c += noeud(_x + 0.42, -0.12, "fluorine", "petit", "north")
_c += "\\filldraw[fill=yellow!22,draw=otInk!60,line width=0.6pt] (5.15,0.32) circle (0.36);\n"
_c += "\\filldraw[fill=yellow!22,draw=otInk!60,line width=0.6pt] (5.03,0.66) rectangle (5.27,0.98);\n"
_c += noeud(5.15, -0.12, "difluor\\\\gazeux", "petit", "north")
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"F": 9, "Ne": 10, "Na": 11, "E_FF": 1.6}

# x1 : le néon, le plus proche
_c = ""
_per2 = list(range(3, 11))
for _k, _z in enumerate(_per2):
    _fill = "otOrange!14" if _z == 9 else ("otGreen!20" if _z == 10 else "white")
    _c += f"\\filldraw[fill={_fill},draw=otInk!55,line width=0.5pt] ({f(0.7 * _k)},0) rectangle ({f(0.7 * _k + 0.7)},-0.7);\n"
    _c += noeud(0.7 * _k + 0.35, -0.25, SYMBOLES[_z], "cel")
    _c += noeud(0.7 * _k + 0.35, -0.55, f"${_z}$", "petit,text=otMuted")
_c += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=1.8mm]}}] (4.6,0.05) to[bend left=50] (5.25,0.05);\n"
_c += noeud(4.92, 0.33, "$1$ case", f"petit,text={VD}", "south")
FIGURES["x1_corrige"] = fig(_c + notes(-0.1, -0.85, [("fluor $Z = 9$ → néon $Z = 10$", LV),
                                                     ("hélium : $7$ cases ; argon : $9$ cases", "legG")], pas=0.5))
POINTS["x1"] = {"ecarts": {2: 9 - 2, 10: 10 - 9, 18: 18 - 9}}

# x2 : F → F−
_c = couches(0.6, 0.0, [2, 7]) + couches(4.35, 0.0, [2, 8])
_c += fleche(1.3, 0.0, 3.65, 0.0, "flV") + noeud(2.475, 0.1, "gagne $1$ électron", f"petit,text={VD}", "south")
_c += noeud(0.6, -0.72, "atome F : $9$ e", "cel", "north") + noeud(4.35, -0.72, "ion F$^{-}$ : $10$ e", f"cel,text={VD}", "north")
FIGURES["x2_corrige"] = fig(_c + notes(-0.2, -1.3, [("$(9 - 10) \\times e = -e$ : un anion", LV)]))
POINTS["x2"] = {"atome": [2, 7], "ion": [2, 8]}

# x3 : CaF2
_c = bille(0.55, 0.0, "Ca$^{2+}$", 0.42, True) + bille(1.75, 0.45, "F$^{-}$", 0.34, False) + bille(1.75, -0.45, "F$^{-}$", 0.34, False)
_c += noeud(2.35, 0.25, "$+2e$", f"cel,text={OR}", "west") + noeud(2.35, -0.25, "$2 \\times (-e)$", f"cel,text={VD}", "west")
FIGURES["x3_corrige"] = fig(_c + notes(-0.1, -1.05, [("$+2 - 2 = 0$ : $\\mathrm{CaF_2}$", LV), ("le cation s’écrit en premier", "legG")], pas=0.5))
POINTS["x3"] = {"cation": 2, "anions": [-1, -1]}

# x4 : schéma de Lewis du difluor
_c = lewis(*MQ["F2"], dx=1.2)
_c += rappel(1.725, -0.05, 1.725, -0.6, "doublet liant : $1$", f"petit,text={VD}")
FIGURES["x4_corrige"] = fig(_c + notes(-0.2, -1.05, [("$3 + 3 = 6$ doublets non liants", LV),
                                                     ("$6 + 2 = 8$ électrons autour de chaque F", LV),
                                                     ("$7 + 7 = 14$ électrons de valence", LV)], pas=0.5))
POINTS["x4"] = {"doublets": doublets("F2"), "autour": autour("F2", "a"), "valence": valence_mol("F2")}

# x5 : conversion
_c = boite(1.7, 1.55, "$E = 1{,}6$ eV", w=2.4)
_c += fleche(1.7, 1.27, 1.7, 0.55) + noeud(1.85, 0.91, "$\\times\\ 1{,}60 \\times 10^{-19}$", "petit,text=otNavy", "west")
_c += bvert(1.7, 0.25, "$E = 2{,}56 \\times 10^{-19}$ J", w=3.6)
FIGURES["x5_corrige"] = fig(_c + notes(-0.1, -0.25, [("eV → J : on multiplie", LV)]))
POINTS["x5"] = {"E_J": 1.6 * 1.60e-19}

# x6 : une liaison faible
_c = barres([("F–F", 1.6, "otOrange!14", OR), ("C–C", 3.6, "otSky", "otNavy"), ("H–H", 4.5, "otSky", "otNavy")], 0.85)
FIGURES["x6_corrige"] = fig(_c + notes(-0.05, -1.65, [("F–F : la plus faible, la plus facile à rompre", LV)]))
POINTS["x6"] = {"F-F": 1.6, "C-C": 3.6, "H-H": 4.5}

# x7 : ions et molécule
_c = bille(0.45, 0.0, "Na$^{+}$", 0.38, True) + bille(1.35, 0.0, "F$^{-}$", 0.38, False)
_c += noeud(1.95, 0.0, "$+e - e = 0$ : $\\mathrm{NaF}$", LV, "west")
_c += notes(-0.1, -0.6, [("Na$^{+}$ et F$^{-}$ : $10$ électrons, $1s^2\\,2s^2\\,2p^6$", LV)])
_c += lewis(*MQ["F2"], dx=0.45, dy=-1.75)
_c += noeud(2.0, -1.75, "$\\mathrm{F_2}$ : $2$ électrons partagés,", LV, "west") + noeud(2.0, -2.17, "un par atome", LV, "west")
FIGURES["x7_corrige"] = fig(_c)
POINTS["x7"] = {"electrons_Na+": 11 - 1, "electrons_F-": 9 + 1}

# x8 : déroulé du programme
_lig = [["\\texttt{nom}", "\\texttt{Z}", "\\texttt{charge}", "\\texttt{Z - charge}"]]
_lignes8 = []
for _nom, _z in (("Na", 11), ("F", 9), ("Mg", 12), ("O", 8)):
    _lig.append([f"\\texttt{{{_nom}}}", f"${_z}$", f"${_z - 10}$", f"${_z - (_z - 10)}$"])
    _lignes8.append(f"{_nom} {_z - 10} {_z - (_z - 10)}")
_lig.append(["\\texttt{Cl}", "$17$", "$7$ : faux", "Cl$^{-}$ : $-1$"])
_t, _w, _b = tableau(_lig, [1.1, 0.9, 1.9, 2.3], h=0.5, verts={(i, 3) for i in range(1, 5)}, oranges={(5, 2), (5, 3)})
FIGURES["x8_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("\\texttt{Z - charge} : électrons ($10$, comme le néon)", "legG")]))
POINTS["x8"] = {"lignes": _lignes8, "Cl": 17 - 10}

for _n in ("ex_enonce", "c3_enonce"):
    assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and VD not in FIGURES[_n], _n
