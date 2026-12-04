# -*- coding: utf-8 -*-
r"""Figures du quiz « Transformations chimiques » (physique-chimie Seconde, notion 505).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Molécules en modèle compact reprises du cours (../../figures/figures.py : sphere, mol, thermometre) ; tableaux de
comptage d'atomes et de bilans ; courbe n(H2) = f(n(H+)) tracée à partir de l'équation ; énoncés sans vert ;
corrigés avec le vert ; largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig505_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
sphere, mol, thermometre = _cours.sphere, _cours.mol, _cours.thermometre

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
  grand/.style={font=\otRegular\fontsize{11}{13}\selectfont,text=otGreenDark,inner sep=1.5pt},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  proj/.style={otMuted,line width=0.45pt,dashed},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flG/.style={otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flVV/.style={otGreenDark,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"
CUIVRE = "orange!65!brown"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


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


def becher(x, rem="otNavy!10", larg=1.1, haut=1.35, niveau=0.95):
    """Bécher vu de face, centré en x, fond en y = 0."""
    a, b = x - larg / 2, x + larg / 2
    return (f"\\fill[{rem}] ({f(a + 0.03)},0.03) rectangle ({f(b - 0.03)},{f(niveau)});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({f(a)},{f(haut)}) -- ({f(a)},0) -- ({f(b)},0) -- ({f(b)},{f(haut)});\n")


def bilan(lignes, larg=(1.45, 2.45, 2.25), verts=None):
    """Tableau état initial / état final, colonne finale en vert."""
    lig = [["espèce", "initial (mol)", "final (mol)"]] + lignes
    return tableau(lig, list(larg), h=0.5, verts=verts if verts is not None else {(i, 2) for i in range(1, len(lig))})


def eq(s):
    return f"$\\mathrm{{{s}}}$"


def vert(t):
    return f"{{\\color{{otGreenDark}}{t}}}"


def comptage(lignes, larg=(1.7, 2.2, 2.5)):
    """Tableau élément / réactifs / produits, deux dernières colonnes en vert."""
    lig = [["élément", "réactifs", "produits"]] + lignes
    return tableau(lig, list(larg), h=0.5, verts={(i, j) for i in range(1, len(lig)) for j in (1, 2)})


# ====================================================================== quiz 1
# a1 : la pluie d'or (énoncé : deux solutions mélangées ; corrigé : rôle de chaque espèce)
_c = becher(0) + becher(2.1) + noeud(1.05, 0.55, "$+$", "leg")
_c += fleche(2.8, 0.6, 3.55, 0.6, "flG")
_c += becher(4.35)
for x, y in ((4.0, 0.12), (4.2, 0.1), (4.4, 0.13), (4.6, 0.1), (4.75, 0.14), (4.1, 0.22), (4.32, 0.24), (4.55, 0.22),
             (4.7, 0.3), (4.25, 0.34), (4.48, 0.36), (3.98, 0.3)):
    _c += f"\\fill[yellow!75!orange] ({f(x)},{f(y)}) circle (0.055);\n"
_c += noeud(0, -0.1, "iodure de\\\\potassium", "petit", "north")
_c += noeud(2.1, -0.1, "nitrate\\\\de plomb", "petit", "north")
_c += noeud(4.35, -0.1, "solide jaune\\\\au fond", "petit", "north")
FIGURES["a1_enonce"] = fig(_c)

A1 = [("Pb^{2+}", "diminue", "réactif"), ("I^-", "diminue", "réactif"), ("PbI_2", "apparaît", "produit"),
      ("K^+", "ne change pas", "spectatrice"), ("NO_3^-", "ne change pas", "spectatrice")]
_lig = [["espèce", "quantité", "rôle"]] + [[eq(e), q, r] for e, q, r in A1]
_t, _w, _b = tableau(_lig, [1.35, 2.65, 2.15], verts={(i, j) for i in (4, 5) for j in (1, 2)})
FIGURES["a1_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("équation, sans les spectatrices :", "legG"),
                                                        (eq("Pb^{2+}(aq) + 2\\,I^-(aq) \\rightarrow PbI_2(s)"), LV)]))
POINTS["a1"] = A1

# a2 : l'eau qui bout
_c = "\\fill[cyan!15] (0.04,0.04) rectangle (2.16,1.0);\n"
_c += "\\draw[otInk!75,line width=0.9pt] (0,1.15) -- (0,0) -- (2.2,0) -- (2.2,1.15);\n"
for x, y, r in ((0.45, 0.3, 0.1), (0.8, 0.62, 0.13), (1.3, 0.4, 0.12), (1.8, 0.85, 0.11), (1.1, 0.8, 0.09), (0.35, 0.72, 0.08)):
    _c += f"\\draw[cyan!50!black,fill=white,line width=0.5pt] ({f(x)},{f(y)}) circle ({f(r)});\n"
for x in (0.5, 1.1, 1.7):
    _c += (f"\\fill[orange!80!red] ({f(x - 0.15)},-0.45) .. controls ({f(x - 0.12)},-0.2) and ({f(x - 0.02)},-0.15) .. "
           f"({f(x)},-0.08) .. controls ({f(x + 0.02)},-0.15) and ({f(x + 0.12)},-0.2) .. ({f(x + 0.15)},-0.45) -- cycle;\n")
_c += "\\draw[rappel] (1.88,0.96) -- (2.957,2.014);\n"
_c += "\\draw[cyan!50!black,fill=white,line width=0.6pt] (3.3,2.35) circle (0.48);\n" + mol("H2O", 3.3, 2.4)[0]
_c += noeud(3.3, 2.9, "bulle : vapeur\\\\d’eau $\\mathrm{H_2O(g)}$", LV, "south")
_c += notes(-0.1, -0.65, [("liquide : $\\mathrm{H_2O(l)}$, la même espèce", "legG"),
                          ("pas d’espèce nouvelle :", LV), ("transformation physique", LV)])
FIGURES["a2_corrige"] = fig(_c)

# a3 : l'acétylène
ACETYLENE = ({"C": 2, "H": 2}, 2, 5, [({"C": 1, "O": 2}, 4), ({"H": 2, "O": 1}, 2)])   # 2 C2H2 + 5 O2 -> 4 CO2 + 2 H2O
_t, _w, _b = comptage([["C", "$2 \\times 2 = 4$", "$4 \\times 1 = 4$"],
                       ["H", "$2 \\times 2 = 4$", "$2 \\times 2 = 4$"],
                       ["O", "$5 \\times 2 = 10$", "$4 \\times 2 + 2 = 10$"]])
FIGURES["a3_corrige"] = fig(noeud(0, 0.45, eq("2\\,C_2H_2 + " + vert("5") + "\\,O_2 \\rightarrow 4\\,CO_2 + 2\\,H_2O"), "cel", "west")
                            + _t + notes(-0.1, _b - 0.1, [("avec $\\tfrac{5}{2}\\,\\mathrm{O_2}$ : on double tout", "legG")]))
POINTS["a3"] = ACETYLENE

# a4 : quatre équations complétées
A4 = [("x\\,H_2O_2 \\rightarrow 2\\,H_2O + O_2", 2), ("Fe^{3+} + x\\,HO^- \\rightarrow Fe(OH)_3", 3),
      ("P_4 + x\\,O_2 \\rightarrow P_4O_{10}", 5), ("2\\,C_2H_6 + x\\,O_2 \\rightarrow 4\\,CO_2 + 6\\,H_2O", 7)]
_c = ""
for i, (e, x) in enumerate(A4):
    _c += noeud(0, -0.6 * i, eq(e.replace("x\\,", vert(str(x)) + "\\,")), "cel", "west")
_c += notes(-0.1, -2.15, [("O : $4$ ; $10$ ; $4 \\times 2 + 6 = 14$ atomes", LV),
                          ("charges : $+3 + 3 \\times (-1) = 0$", LV)])
FIGURES["a4_corrige"] = fig(_c)
POINTS["a4"] = A4

# a5 : l'arbre de Diane (énoncé : avant / après ; corrigé : comptage et charges)
_c = becher(0, "otNavy!8", larg=1.1, haut=1.5, niveau=1.1) + becher(3.1, "blue!30!cyan!35", larg=1.1, haut=1.5, niveau=1.1)
for x0 in (0, 3.1):
    _c += f"\\draw[{CUIVRE},line width=2.2pt] ({f(x0)},1.85) -- ({f(x0)},0.25);\n"
for y in (0.35, 0.55, 0.75, 0.95):
    for s in (-1, 1):
        _c += f"\\draw[otInk!55,line width=0.9pt] (3.1,{f(y)}) -- ({f(3.1 + s * 0.22)},{f(y + 0.13)});\n"
        _c += f"\\draw[otInk!55,line width=0.6pt] ({f(3.1 + s * 0.12)},{f(y + 0.07)}) -- ({f(3.1 + s * 0.15)},{f(y + 0.2)});\n"
_c += fleche(0.85, 0.75, 2.25, 0.75, "flG")
_c += noeud(0, -0.1, "avant :\\\\fil de cuivre", "petit", "north")
_c += noeud(3.1, -0.1, "après : cristaux\\\\d’argent", "petit", "north")
FIGURES["a5_enonce"] = fig(_c)

A5 = [["Cu", "$1$", "$1$"], ["Ag", "$2$", "$2$"], ["charge", "$2 \\times (+1) = +2$", "$+2$"]]
_t, _w, _b = comptage(A5, larg=(1.7, 2.5, 1.75))
FIGURES["a5_corrige"] = fig(noeud(0, 0.45, eq("Cu + 2\\,Ag^+ \\rightarrow Cu^{2+} + 2\\,Ag"), LV, "west") + _t
                            + notes(-0.1, _b - 0.1, [("avec un seul $\\mathrm{Ag^+}$ : $+1 \\neq +2$", "legO"),
                                                     ("$\\mathrm{NO_3^-}$ spectateurs : non écrits", "legG")]))
POINTS["a5"] = A5

# ====================================================================== quiz 2
# b1 : le cuivre qui noircit
_c = sphere(0.25, 0.0, 0.24, "C").replace("otInk!75", CUIVRE) + sphere(0.25, -0.62, 0.24, "C").replace("otInk!75", CUIVRE)
_c += noeud(0.85, -0.31, "$+$", "leg") + mol("O2", 1.55, -0.31)[0]
_c += fleche(2.15, -0.31, 2.95, -0.31, "flV")
for y in (0.0, -0.62):
    _c += sphere(3.45, y, 0.24, "C").replace("otInk!75", CUIVRE) + sphere(3.88, y, 0.22, "O")
_c += noeud(0.9, -1.0, "$2\\,\\mathrm{Cu} + \\mathrm{O_2}$", "legG", "north")
_c += noeud(3.65, -1.0, "$2\\,\\mathrm{CuO}$", LV, "north")
_c += notes(-0.1, -1.6, [("Cu : $2$ → $2$ ; O : $2$ → $2$", LV), ("formules jamais modifiées", "legG")])
FIGURES["b1_corrige"] = fig(_c)


# b2 : proportions en entités, pas en masses
def _co(x, y):
    return sphere(x - 0.2, y, 0.22, "C") + sphere(x + 0.2, y, 0.24, "O")


_c = _co(0.35, 0.35) + _co(0.35, -0.35) + noeud(1.05, 0, "$+$", "leg") + mol("O2", 1.7, 0)[0]
_c += fleche(2.3, 0, 3.05, 0, "flV")
_c += mol("CO2", 3.85, 0.35)[0] + mol("CO2", 3.85, -0.35)[0]
_c += noeud(0.35, -0.75, "$2$ CO", "legG", "north") + noeud(1.7, -0.75, "$1$ $\\mathrm{O_2}$", "legG", "north")
_c += noeud(3.85, -0.75, "$2$ $\\mathrm{CO_2}$", "legG", "north")
_c += notes(-0.1, -1.35, [("$2$ entités pour $1$ : $2$ mol pour $1$ mol", LV), ("en masse : $2$ g de CO pour $1{,}1$ g de $\\mathrm{O_2}$", LV)])
FIGURES["b2_corrige"] = fig(_c)
M_CO, M_O2 = 4.65e-26, 5.31e-26
POINTS["b2"] = {"m_O2": (2e-3 / M_CO) / 2 * M_O2 * 1e3}       # masse de O2 (g) pour 2 g de CO

# b3 : brûler du glucose
GLU, O2_3 = 0.010, 0.075
_c = bvert(2.6, 0, "glucose : $0{,}010 / 1 = 0{,}010$", 5.2)
_c += boite(2.6, -0.75, "dioxygène : $0{,}075 / 6 = 0{,}0125$", w=5.2)
_c += fleche(2.6, -1.1, 2.6, -1.85, "flV") + noeud(2.75, -1.475, "$x = 0{,}010$ mol, puis $\\times 6$", "cel", "west")
_c += bvert(2.6, -2.2, "$n(\\mathrm{CO_2}) = 6 \\times 0{,}010 = 0{,}060$ mol", 5.2)
_c += notes(-0.1, -2.65, [("plus petit quotient : glucose limitant", LV)])
FIGURES["b3_corrige"] = fig(_c)
POINTS["b3"] = {"q": (GLU / 1, O2_3 / 6), "CO2": 6 * min(GLU / 1, O2_3 / 6)}

# b4 : dioxyde de soufre et dioxygène
SO2, O2_4 = 0.50, 0.20
_x4 = min(SO2 / 2, O2_4 / 1)
B4 = [(eq("SO_2"), SO2, SO2 - 2 * _x4), (eq("O_2"), O2_4, O2_4 - _x4), (eq("SO_3"), 0, 2 * _x4)]


def _mol(v):
    return "$0$" if abs(v) < 1e-12 else f"${v:.2f}$".replace(".", "{,}")


_t, _w, _b = bilan([[e, _mol(a), _mol(b)] for e, a, b in B4])
FIGURES["b4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$x = 0{,}20$ mol : $\\mathrm{O_2}$ limitant", LV),
                                                        ("soufre : $0{,}10 + 0{,}40 = 0{,}50$ mol", LV)]))
POINTS["b4"] = {"x": _x4, "bilan": B4}

# b5 : aluminium (0,020 mol) et ions hydrogène en quantité croissante
AL5 = 0.020
H_STOE = 6 * AL5 / 2                     # n(H+) pour un mélange stœchiométrique
H2_MAX = 3 * AL5 / 2
COURBE5 = [(0, 0), (H_STOE, H2_MAX), (0.10, H2_MAX)]
_AX5 = ("\\begin{axis}[otWeb, grid=none, axis lines=left, width=6.1cm, height=4.4cm, xmin=0, xmax=0.112, ymin=0, ymax=0.04, "
        "xtick={0.02,0.04,0.06,0.08,0.1}, xticklabels={0{,}02,0{,}04,0{,}06,0{,}08,0{,}10}, "
        "ytick={0.01,0.02,0.03}, yticklabels={0{,}01,0{,}02,0{,}03},scaled x ticks=false, scaled y ticks=false, "
        "xlabel={$n(\\mathrm{H^+})$ (mol)}, ylabel={$n(\\mathrm{H_2})$ (mol)}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
_co5 = " ".join(f"({x:g},{y:g})" for x, y in COURBE5)
_proj5 = "\\draw[proj] (axis cs:0.06,0) -- (axis cs:0.06,0.03);\n\\draw[proj] (axis cs:0,0.03) -- (axis cs:0.06,0.03);\n"
_trace5 = f"\\addplot[red!70!black,line width=1.2pt] coordinates {{{_co5}}};\n"
FIGURES["b5_enonce"] = fig(_AX5 + _proj5 + _trace5 + "\\end{axis}\n")
_b5 = (f"\\fill[{VD}] (axis cs:0.06,0.03) circle (2.2pt);\n"
       "\\node[legV,anchor=west] at (axis cs:0.019,0.0045) {$\\mathrm{H^+}$ limitant};\n"
       "\\node[legV,anchor=south] at (axis cs:0.083,0.0325) {Al limitant};\n")
FIGURES["b5_corrige"] = fig(_AX5 + _proj5 + _trace5 + _b5 + "\\end{axis}\n"
                            + notes(-0.4, -1.1, [("point anguleux : stœchiométrique", LV),
                                                 ("palier : $3 \\times 0{,}010 = 0{,}030$ mol", LV)]))
POINTS["b5"] = {"courbe": COURBE5}

# ====================================================================== quiz 3
# c1 : le plat auto-chauffant
_c = "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,rounded corners=2pt] (0,0) rectangle (2.7,0.65);\n"
_c += noeud(1.35, 0.325, "chaux vive + eau", "petit")
_c += "\\filldraw[fill=otOrange!22,draw=otOrange!70!black,line width=0.7pt,rounded corners=2pt] (0.15,1.3) rectangle (2.55,2.0);\n"
_c += noeud(1.35, 1.65, "repas", "petit")
for x in (0.55, 1.35, 2.15):
    _c += fleche(x, 0.72, x, 1.23, "flV")
_c += thermometre(3.35, 0.15, 80, "red!65", h=1.85, tmin=0, tmax=100)
_c += noeud(3.6, 1.35, "$20$ °C", "legG", "west") + noeud(3.6, 0.9, "→ $80$ °C", LV, "west")
_c += notes(-0.1, -0.35, [("énergie cédée au milieu :", LV), ("transformation exothermique", LV)])
FIGURES["c1_corrige"] = fig(_c)
POINTS["c1"] = (20, 80)

# c2 : la levure chimique dans le four
_c = "\\draw[otInk!70,line width=0.9pt,rounded corners=3pt] (0,0) rectangle (3.0,2.0);\n"
_c += ("\\draw[red!70,line width=1.1pt] (0.3,0.25) -- (0.5,0.4) -- (0.7,0.25) -- (0.9,0.4) -- (1.1,0.25) -- (1.3,0.4) -- (1.5,0.25)"
       " -- (1.7,0.4) -- (1.9,0.25) -- (2.1,0.4) -- (2.3,0.25) -- (2.5,0.4) -- (2.7,0.25);\n")
_c += "\\filldraw[fill=otOrange!25,draw=otOrange!70!black,line width=0.7pt] (0.75,1.05) rectangle (2.25,1.65);\n"
for x, y in ((1.0, 1.25), (1.35, 1.45), (1.7, 1.22), (2.0, 1.45)):
    _c += f"\\draw[otInk!50,fill=white,line width=0.4pt] ({f(x)},{f(y)}) circle (0.06);\n"
for x in (1.0, 1.5, 2.0):
    _c += fleche(x, 0.5, x, 0.98, "flV")
_c += noeud(3.15, 1.35, "gâteau : bulles\\\\de $\\mathrm{CO_2}$", "petit", "west")
_c += noeud(3.15, 0.45, "énergie reçue\\\\du four", LV, "west")
_c += notes(-0.1, -0.2, [("la décomposition reçoit de l’énergie :", LV), ("transformation endothermique", LV)])
FIGURES["c2_corrige"] = fig(_c)

# c3 : hydroxyde de baryum et chlorure d'ammonium (énoncé : deux thermomètres ; corrigé : variation)
T0, T1 = 21.0, -8.5
_c = ""
for x, t, coul, txt in ((0.6, T0, "red!65", "au début\\\\$21{,}0$ °C"), (3.0, T1, "blue!55", "à la fin\\\\$-8{,}5$ °C")):
    _c += becher(x, "otInk!8", larg=1.2, haut=1.2, niveau=0.6)
    _c += thermometre(x + 0.2, 0.25, t, coul, h=1.9, tmin=-20, tmax=30)
    _c += noeud(x, -0.25, txt, "petit", "north")
_c += fleche(1.5, 0.9, 2.1, 0.9, "flG")
FIGURES["c3_enonce"] = fig(_c)


def _y3(t):
    return (t + 15) * 0.075


_c = f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (0,{f(_y3(-15))}) -- (0,{f(_y3(28))});\n"
for t in (-10, 0, 10, 20):
    _c += f"\\draw[otInk!70,line width=0.6pt] (-0.08,{f(_y3(t))}) -- (0.08,{f(_y3(t))});\n" + noeud(-0.15, _y3(t), f"${t}$", "petit", "east")
_c += noeud(0, _y3(28) + 0.05, "$\\theta$ (°C)", "petit", "south")
for t in (T0, T1):
    _c += f"\\draw[proj] (0,{f(_y3(t))}) -- (0.75,{f(_y3(t))});\n"
_c += f"\\draw[flVV] (0.6,{f(_y3(T0))}) -- (0.6,{f(_y3(T1))});\n"
_c += noeud(0.95, _y3(T0), "début : $21{,}0$ °C", "legG", "west") + noeud(0.95, _y3(T1), "fin : $-8{,}5$ °C", "legG", "west")
_c += noeud(0.95, (_y3(T0) + _y3(T1)) / 2, "variation : $-29{,}5$ °C", LV, "west")
_c += notes(-0.6, -0.35, [("négative : le milieu se refroidit,", LV), ("transformation endothermique", LV)])
FIGURES["c3_corrige"] = fig(_c)
POINTS["c3"] = (T0, T1)

# c4 : énergie des liaisons (cas exothermique)
_c = "\\draw[otInk!80,line width=1.4pt] (0,1.0) -- (1.2,1.0);\n\\draw[otInk!80,line width=1.4pt] (1.6,3.0) -- (2.8,3.0);\n"
_c += "\\draw[otInk!80,line width=1.4pt] (3.2,0) -- (4.4,0);\n"
_c += noeud(0.6, 0.92, "réactifs", "petit", "north") + noeud(2.2, 3.08, "atomes séparés", "petit", "south")
_c += noeud(3.8, -0.08, "produits", "petit", "north")
_c += fleche(1.4, 1.0, 1.4, 2.95, "fl") + noeud(1.28, 2.05, "rompre :\\\\demande", "legN", "east")
_c += fleche(3.0, 3.0, 3.0, 0.05, "flV") + noeud(3.12, 1.6, "former :\\\\libère", LV, "west")
_c += notes(-0.1, -0.6, [("libérée > demandée : exothermique", LV), ("demandée > libérée : endothermique", "legG")])
FIGURES["c4_corrige"] = fig(_c)

# c5 : déroulé du programme (sodium et dichlore)
NA5 = 0.30
_rows5 = []
for ncl in (0.05, 0.15, 0.25):
    x = NA5 / 2
    if ncl < x:
        x = ncl
    _rows5.append((ncl, NA5 / 2, x, f"{ncl} {round(2 * x, 2)}"))
_lig = [["\\texttt{nCl2}", "\\texttt{nNa / 2}", "\\texttt{x}", "affichage"]]
_lig += [[f"\\texttt{{{a}}}", f"\\texttt{{{b}}}", f"\\texttt{{{round(c, 2)}}}", f"\\texttt{{{d}}}"] for a, b, c, d in _rows5]
_t, _w, _b = tableau(_lig, [1.25, 1.65, 1.0, 2.0], h=0.5, verts={(i, 3) for i in range(1, 4)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$0{,}15$ mol : stœchiométrique", LV),
                                                        ("au-delà : Na limitant,", LV), ("NaCl plafonne à $0{,}30$ mol", LV)]))
POINTS["c5"] = {"lignes": [r[3] for r in _rows5]}

# ====================================================================== épreuve : souder des rails
_c = ""
for a, b in ((0, 2.25), (2.75, 5.0)):
    _c += f"\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.7pt] ({f(a)},0) rectangle ({f(b)},0.45);\n"
_c += "\\filldraw[fill=otOrange!18,draw=otOrange!70!black,line width=0.7pt] (1.95,-0.35) -- (3.05,-0.35) -- (3.05,0.75) -- (2.75,0.75) -- (2.75,0) -- (2.25,0) -- (2.25,0.75) -- (1.95,0.75) -- cycle;\n"
_c += "\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.8pt] (1.85,2.75) -- (3.15,2.75) -- (2.7,1.55) -- (2.3,1.55) -- cycle;\n"
_c += "\\draw[otInk!75,line width=0.8pt] (2.42,1.55) -- (2.42,1.15) (2.58,1.55) -- (2.58,1.15);\n"
for x, y in ((2.2, 2.45), (2.45, 2.3), (2.75, 2.45), (2.55, 2.05), (2.35, 1.85), (2.65, 1.75), (2.9, 2.3), (2.1, 2.6)):
    _c += f"\\fill[otInk!55] ({f(x)},{f(y)}) circle (0.045);\n"
_c += noeud(3.3, 2.4, "creuset : $\\mathrm{Fe_2O_3}$\\\\et Al en poudre", "petit", "west")
_c += noeud(3.3, 0.9, "moule", "petit", "west")
_c += f"\\draw[rappel] (3.08,0.6) -- (3.3,0.85);\n"
_c += noeud(0.9, -0.08, "rail", "petit", "north") + noeud(4.2, -0.08, "rail", "petit", "north")
FIGURES["ex_enonce"] = fig(_c)
OX, AL = 50, 90
X_EP = min(OX / 1, AL / 2)
POINTS["epreuve"] = {"ox": OX, "al": AL, "x": X_EP}

# x1 : réactifs et produits
X1 = [("Fe_2O_3", "diminue", "réactif"), ("Al", "diminue", "réactif"), ("Fe", "apparaît", "produit"), ("Al_2O_3", "apparaît", "produit")]
_t, _w, _b = tableau([["espèce", "quantité", "rôle"]] + [[eq(e), q, r] for e, q, r in X1], [1.6, 2.0, 1.8],
                     verts={(i, j) for i in (3, 4) for j in (1, 2)})
FIGURES["x1_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("produits : fer et oxyde d’aluminium", LV)]))
POINTS["x1"] = X1

# x2 : une transformation exothermique
_c = boite(2.3, 1.0, "système :\\\\$\\mathrm{Fe_2O_3}$ et Al", w=2.3, h=0.95)
_c += fleche(1.1, 1.0, 0.35, 1.0, "flV") + fleche(3.5, 1.0, 4.25, 1.0, "flV") + fleche(2.3, 1.53, 2.3, 2.2, "flV")
_c += noeud(2.3, 2.28, "énergie cédée au milieu", LV, "south")
_c += noeud(2.3, 0.45, "creuset, rails, air : leur", "legG", "north") + noeud(2.3, 0.0, "température augmente", "legG", "north")
_c += notes(0.0, -0.6, [("transformation exothermique", LV)])
FIGURES["x2_corrige"] = fig(_c)

# x3 : comptage des atomes
X3 = [["Fe", "$2$", "$2 \\times 1 = 2$"], ["O", "$3$", "$3$"], ["Al", "$2 \\times 1 = 2$", "$2$"]]
_t, _w, _b = comptage(X3, larg=(1.7, 2.1, 2.1))
FIGURES["x3_corrige"] = fig(noeud(0, 0.45, eq("Fe_2O_3 + " + vert("2") + "\\,Al \\rightarrow Al_2O_3 + " + vert("2") + "\\,Fe"), "cel", "west")
                            + _t + notes(-0.1, _b - 0.1, [("$\\mathrm{Fe}$, pas $\\mathrm{Fe_2}$ : formule inchangée", "legG")]))
POINTS["x3"] = X3

# x4 : les quotients
_c = ""
for i, (nom, n, nu, rem, st) in enumerate(((eq("Fe_2O_3"), OX, 1, "otInk!15", "cel"), ("Al", AL, 2, "otGreen!25", f"cel,text={VD}"))):
    y = -0.75 * i
    q = n / nu
    _c += noeud(1.2, y, nom, st, "east")
    _c += f"\\filldraw[fill={rem},draw=otInk!50,line width=0.5pt] (1.3,{f(y - 0.2)}) rectangle ({f(1.3 + q * 0.055)},{f(y + 0.2)});\n"
    _c += noeud(1.38 + q * 0.055, y, f"${n} / {nu} = {q:g}$", st, "west")
_c += notes(-0.1, -1.25, [("plus petit quotient : Al limitant", LV), ("$x = 45$ mol", LV)])
FIGURES["x4_corrige"] = fig(_c)

# x5 : le fer formé
FIGURES["x5_corrige"] = fig(vchaine([f"Al limitant : $x = {AL} / 2 = {X_EP:g}$ mol", f"$n(\\mathrm{{Fe}}) = 2 \\times {X_EP:g} = {2 * X_EP:g}$ mol"],
                                    ["$\\times\\ 2$ ($2\\,\\mathrm{Fe}$ dans l’équation)"], larg=4.9))
POINTS["x5"] = 2 * X_EP

# x6 : état final
X6 = [(eq("Fe_2O_3"), OX, OX - X_EP), (eq("Al"), AL, AL - 2 * X_EP), (eq("Al_2O_3"), 0, X_EP), (eq("Fe"), 0, 2 * X_EP)]
_t, _w, _b = bilan([[e, f"${a:g}$", f"${b:g}$"] for e, a, b in X6])
FIGURES["x6_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("atomes de fer : $2 \\times 50 = 100$ mol", LV),
                                                        ("puis $2 \\times 5 + 90 = 100$ mol", LV)]))
POINTS["x6"] = X6

# x7 : mélange stœchiométrique
FIGURES["x7_corrige"] = fig(vchaine([f"${OX}$ mol de $\\mathrm{{Fe_2O_3}}$", f"$n(\\mathrm{{Al}}) = 2 \\times {OX} = {2 * OX}$ mol"],
                                    ["$\\times\\ 2$ (quotients égaux)"], larg=4.2)
                            + notes(-2.1, -1.65, [(f"la charge : ${AL}$ mol, il en manque ${2 * OX - AL}$", "legO")]))
POINTS["x7"] = 2 * OX

# x8 : déroulé du programme
_x8 = OX
if AL / 2 < _x8:
    _x8 = AL / 2
X8 = [f"x = {_x8}", f"fer : {2 * _x8}", f"oxyde restant : {OX - _x8}"]
_c = "\\filldraw[fill=otInk!6,draw=otInk!45,line width=0.6pt,rounded corners=2pt] (0,0) rectangle (4.2,-1.65);\n"
for i, l in enumerate(X8):
    _c += noeud(0.2, -0.3 - 0.5 * i, f"\\texttt{{{l}}}", f"cel,text={VD}", "west")
_c += noeud(0, 0.08, "affichage", "legG", "south west")
_c += notes(-0.1, -1.85, [("\\texttt{n\\_al / 2} $= 45 < 50$ : \\texttt{x} devient $45{,}0$", "legG"),
                          ("avec \\texttt{n\\_al = 120} : $60 > 50$,", LV), ("\\texttt{x} reste $50$, oxyde restant $0$", LV)])
FIGURES["x8_corrige"] = fig(_c)
POINTS["x8"] = {"lignes": X8}
