# -*- coding: utf-8 -*-
r"""Figures du quiz « Combustions et énergie chimique » (physique-chimie Première, notion 487).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins du cours (../../figures/figures.py) repris à la largeur du téléphone (≤ 6,5 cm) : triangle du feu, tests de
l'eau et du dioxyde de carbone, canette chauffée par une bougie, barres d'émission de dioxyde de carbone ; tableaux
de liaisons et calculs en étapes. Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
Les valeurs recalculées par verif_quiz.py sont rangées dans POINTS.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig487_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
flamme, leader, barres2 = _cours.flamme, _cours.leader, _cours.barres2

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
  grp/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  sym/.style={font=\otRegular\fontsize{14}{16}\selectfont,text=otInk},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"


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


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, etiquettes=None, lignes=None):
    """Boîtes empilées reliées par des flèches ; items = [(texte, verte)] ou [(texte, verte, hauteur)].
    etiquettes : {i: texte ou (texte, style)} écrit à droite de la flèche qui part de la boîte i ;
    lignes : notes [(texte, style)] écrites sous la pile, alignées sur son bord gauche."""
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            e = ecart + (0.18 if etiquettes and i in etiquettes else 0)
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - e)});\n"
            if etiquettes and i in etiquettes:
                et = etiquettes[i]
                t_, st_ = et if isinstance(et, tuple) else (et, "legG")
                s += noeud(0.12, y - e / 2, t_, st_, "west")
            y -= e
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fin(tikz, ajout):
    """Ajoute des éléments à une figure complète du cours."""
    assert tikz.count("\\end{tikzpicture}") == 1
    return tikz.replace("\\end{tikzpicture}", ajout + "\\end{tikzpicture}\n")


# ====================================================================== triangle du feu (étroit)
def triangle_feu(combustible, comburant, activation, verts=()):
    """Triangle du feu ; verts : côtés écrits en vert parmi « combustible », « comburant », « activation »."""
    def st(cle):
        return LV if cle in verts else "leg"
    s = "\\filldraw[fill=otOrange!12,draw=otOrange!80!black,line width=1.1pt] (0,0) -- (2.2,0) -- (1.1,2.0) -- cycle;\n"
    s += ("\\fill[otOrange!80] (1.1,0.32) .. controls (0.78,0.6) and (0.9,0.95) .. (1.1,1.22) .. controls (1.3,0.95) "
          "and (1.42,0.6) .. (1.1,0.32);\n")
    s += ("\\fill[yellow!70] (1.1,0.45) .. controls (0.96,0.62) and (1.02,0.85) .. (1.1,0.98) .. controls (1.18,0.85) "
          "and (1.24,0.62) .. (1.1,0.45);\n")
    s += noeud(0.4, 1.05, combustible, st("combustible"), "east")
    s += noeud(1.9, 1.05, activation, st("activation"), "west")
    s += noeud(1.1, -0.1, comburant, st("comburant"), "north")
    return s


FIGURES["a1_corrige"] = fig(triangle_feu("combustible :\\\\la paraffine", "comburant : le dioxygène de l'air",
                                         "énergie\\\\d'activation :\\\\l'allumette", verts=("comburant",)))
FIGURES["x1_corrige"] = fig(triangle_feu("combustible :\\\\le kérosène", "comburant : le dioxygène de l'air",
                                         "énergie\\\\d'activation :\\\\étincelle", verts=("combustible", "comburant")))


# ====================================================================== les deux tests (eau, dioxyde de carbone)
def _lampe(x):
    s = (f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.7pt] ({f(x - 0.45)},0) -- ({f(x - 0.45)},0.3) "
         f"-- ({f(x + 0.45)},0.3) -- ({f(x + 0.45)},0) -- cycle;\n")
    s += f"\\fill[yellow!35] ({f(x - 0.43)},0.02) rectangle ({f(x + 0.43)},0.18);\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({f(x)},0.3) -- ({f(x)},0.42);\n"
    return s + flamme(x, 0.42, 0.62, jaune=True)


def deux_tests():
    s = _lampe(0)
    s += "\\draw[verre] (-0.7,1.3) -- (-0.7,2.6) -- (0.7,2.6) -- (0.7,1.3);\n"
    for x, y in ((-0.57, 2.1), (-0.59, 1.75), (0.57, 2.0), (0.59, 1.65), (-0.3, 2.47), (0.25, 2.47), (0.0, 2.44)):
        s += f"\\fill[cyan!55!blue!60] ({f(x)},{f(y)}) circle (0.04);\n"
    s += noeud(0, -0.12, "1. buée sur la\\\\paroi : de l'eau", "legN", "north")
    s += f"\\draw[otMuted,line width=0.7pt,{FLECHE}] (1.05,1.6) -- (2.05,1.6);\n"
    s += noeud(1.55, 1.68, "puis", "legG", "south")
    s += "\\fill[otInk!12] (2.75,0.02) rectangle (4.05,0.8);\n"
    for x, y in ((2.95, 0.3), (3.25, 0.55), (3.55, 0.25), (3.85, 0.6), (3.15, 0.15), (3.7, 0.45), (3.4, 0.7)):
        s += f"\\fill[white] ({f(x)},{f(y)}) circle (0.05);\n"
    s += "\\draw[verre] (2.75,2.0) -- (2.75,0) -- (4.05,0) -- (4.05,2.0);\n"
    s += noeud(3.4, -0.12, "2. eau de chaux\\\\troublée : $\\ce{CO2}$", LV, "north")
    return s


FIGURES["a2_corrige"] = fig(deux_tests())


# ====================================================================== équations ajustées
FIGURES["a3_corrige"] = fig(pile([(r"C : $6 \to 6\,\ce{CO2}$ ; H : $14 \to 7\,\ce{H2O}$", False),
                                  (r"O à droite : $6 \times 2 + 7 = 19$ atomes", False),
                                  (r"soit $19/2$ $\ce{O2}$ par mole d'hexane", False),
                                  (r"$\ce{2 C6H14 + 19 O2 -> 12 CO2 + 14 H2O}$", True)], 6.0,
                                 etiquettes={2: r"on double tout"}))

A4 = [("éthane", "C2H6", 2, 3, 3.5), ("méthanol", "CH4O", 1, 2, 1.5), ("heptane", "C7H16", 7, 8, 11),
      ("butan-1-ol", "C4H10O", 4, 5, 6)]
POINTS["a4"] = A4


def _v(x):
    return f"${x:g}$".replace(".", "{,}")


_t, _w, _b = tableau([["pour 1 mol", r"$\ce{CO2}$", r"$\ce{H2O}$", r"$\ce{O2}$"]]
                     + [[nom, _v(c), _v(h), _v(o)] for nom, _, c, h, o in A4],
                     [2.3, 1.2, 1.2, 1.2], verts=[(i, 3) for i in range(1, 5)])
FIGURES["a4_corrige"] = fig(_t + notes(-0.05, _b - 0.12, [("alcool : un O vient de la molécule", "legG"),
                                                         (r"$\ce{O2}$ en demi-mole : on double tout", LV)]))

FIGURES["a5_corrige"] = fig(pile([(r"$\ce{C3H8O}$ : $3\,\ce{CO2}$ et $4\,\ce{H2O}$", False),
                                  (r"O à droite : $3 \times 2 + 4 = 10$", False),
                                  (r"l'alcool apporte $1$ O :\\il en manque $9$, soit $9/2$ $\ce{O2}$", False, 0.95),
                                  (r"$\ce{2 C3H8O + 9 O2 -> 6 CO2 + 8 H2O}$", True)], 5.6,
                                 lignes=[(r"propane $\ce{C3H8}$ : $5$ $\ce{O2}$ ; propan-1-ol : $4{,}5$", "legG")]))


# ====================================================================== énergie libérée
FIGURES["b1_corrige"] = fig(boite(0, 0, "système :\\\\méthanol et dioxygène", 4.2, 0.95)
                            + f"\\draw[otOrange!85!black,line width=1.1pt,{FLECHE}] (0,-0.52) -- (0,-1.68);\n"
                            + noeud(0.15, -1.1, "énergie cédée :\\\\$638$ kJ par mole", LV, "west")
                            + noeud(-0.15, -1.1, "$E_r < 0$", "legO", "east")
                            + boite(0, -2.2, "extérieur : air,\\\\flamme, eau chauffée", 4.2, 0.95))

FIGURES["b2_corrige"] = fig(pile([(r"$44{,}8$ MJ pour $1$ kg", False),
                                  (r"$44{,}8 \times 10^3$ kJ pour $10^3$ g", False),
                                  (r"$44{,}8$ kJ pour $1$ g", True)], 4.6,
                                 etiquettes={0: r"MJ $\to$ kJ et kg $\to$ g", 1: r"$\div 10^3$ en haut et en bas"}))

FIGURES["b3_corrige"] = fig(pile([(r"$m = 50{,}0$ g", False),
                                  (r"$n = 50{,}0 / 32{,}0 = 1{,}56$ mol", False),
                                  (r"$Q = 1{,}5625 \times 638$", False),
                                  (r"$Q \approx 997$ kJ $\approx 1$ MJ", True)], 4.6,
                                 etiquettes={0: r"$\div M$", 1: r"$\times |E_r|$"}))

FIGURES["b4_corrige"] = fig(pile([("1. formules développées", False),
                                  ("2. somme des liaisons rompues", False),
                                  ("3. somme des liaisons formées", False),
                                  (r"4. $E_r \approx \sum D_{\text{rompues}} - \sum D_{\text{formées}}$", False, 0.7),
                                  (r"5. contrôle : $E_r < 0$ (combustion)", True)], 6.0))


def bilan_liaisons(rompues, formees, er_txt, note=None):
    """Deux petits tableaux (liaisons rompues, liaisons formées) et le bilan en vert."""
    def lignes(liste):
        tot = sum(n * d for _, n, d in liste)
        return ([["liaison", r"nombre $\times D$", "kJ"]]
                + [[l, f"${_n(n)} \\times {d}$", f"${_e(n * d)}$"] for l, n, d in liste]
                + [["total", "", f"${_e(tot)}$"]]), tot
    l1, t1 = lignes(rompues)
    l2, t2 = lignes(formees)
    larg = [1.3, 2.2, 1.6]
    a, _, b1 = tableau(l1, larg)
    c, _, b2 = tableau(l2, larg, verts=[(len(l2) - 1, 2)])
    s = noeud(-0.05, 0.08, "rompues : énergie à fournir", "legO", "south west") + a
    y2 = b1 - 0.75
    s += noeud(-0.05, y2 + 0.08, "formées : énergie libérée", LV, "south west")
    s += f"\\begin{{scope}}[yshift={f(y2)}cm]\n{c}\\end{{scope}}\n"
    yb = y2 + b2 - 0.15
    s += noeud(-0.05, yb, er_txt, LV + ",align=left", "north west")
    if note:
        s += noeud(-0.05, yb - 1.05, note, "legG,align=left", "north west")
    return s, t1, t2


def _n(n):
    return f"{n:g}".replace(".", "{,}")


def _e(v):
    v = round(v)
    return f"{v:,}".replace(",", "\\,")


B5_R = [("C–H", 20, 415), ("C–C", 8, 348), ("O=O", 14, 498)]
B5_F = [("C=O", 18, 804), ("O–H", 20, 463)]
POINTS["b5"] = (B5_R, B5_F)
_s, _r, _fo = bilan_liaisons(B5_R, B5_F, f"$E_r \\approx {_e(18056)} - {_e(23732)}$\\\\$\\approx -{_e(5676)}$ kJ/mol")
FIGURES["b5_corrige"] = fig(_s)


# ====================================================================== canette chauffée par une bougie
def canette_bougie(cor=False):
    s = "\\draw[otInk!60,line width=0.8pt] (-1.9,0) -- (1.1,0);\n"
    s += "\\fill[otInk!50] (-1.9,0) rectangle (-1.0,0.12);\n\\draw[otInk!70,line width=1.6pt] (-1.6,0.12) -- (-1.6,4.4);\n"
    s += "\\draw[otInk!70,line width=1.2pt] (-1.6,3.0) -- (-0.62,3.0);\n"
    s += "\\filldraw[fill=otInk!6,draw=otInk!70,line width=0.8pt] (-0.22,0) rectangle (0.22,0.95);\n"
    s += "\\draw[otInk!80,line width=0.8pt] (0,0.95) -- (0,1.05);\n"
    s += flamme(0, 1.05, 0.72, jaune=True)
    s += "\\fill[cyan!15] (-0.55,1.95) rectangle (0.55,3.05);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (-0.55,3.4) -- (-0.55,1.95) -- (0.55,1.95) -- (0.55,3.4);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.55,3.4) -- (-0.45,3.55) (0.55,3.4) -- (0.45,3.55);\n"
    s += "\\draw[otInk!70,line width=1.2pt] (0.2,4.3) -- (0.2,2.25);\n\\fill[red!65] (0.2,2.22) circle (0.07);\n"
    s += leader(0.2, 4.1, 0.9, 4.2, "thermomètre : $\\Delta\\theta$")
    s += leader(0.55, 3.3, 0.95, 3.5, "canette")
    s += leader(0.45, 2.4, 0.95, 2.55, "eau : masse connue")
    s += leader(0.15, 1.45, 0.95, 1.5, "flamme")
    if cor:
        s += leader(0.22, 0.45, 0.95, 0.55, "bougie pesée avant\\\\et après : $\\Delta m$", "west", LV)
    else:
        s += leader(0.22, 0.45, 0.95, 0.55, "bougie (paraffine)")
    return s


FIGURES["c1_enonce"] = fig(canette_bougie())
FIGURES["c1_corrige"] = fig(canette_bougie(cor=True))

FIGURES["c2_corrige"] = fig(pile([("chaudière mal réglée :\\\\combustion incomplète", False, 0.95),
                                  ("monoxyde de carbone $\\ce{CO}$ :\\\\gaz toxique", False, 0.95),
                                  ("incolore et inodore :\\\\on ne le sent pas", False, 0.95),
                                  ("détecteur de monoxyde de\\\\carbone et entretien", True, 0.95)], 4.8))

FIGURES["c3_corrige"] = fig(pile([(r"$\Delta\theta = 30{,}5 - 15{,}5 = 15{,}0$ °C", False),
                                  (r"$Q = 300 \times 4{,}18 \times 15{,}0 = 18\,810$ J", False),
                                  (r"$PC \approx 18{,}8 / 0{,}95 \approx 19{,}8$ kJ/g", True)], 5.9,
                                 etiquettes={0: r"$Q = m\,c\,\Delta\theta$", 1: r"$\div \Delta m$ (en g)"},
                                 lignes=[(r"tables : environ $42$ kJ/g ;", "legG"),
                                         ("le reste chauffe l'air et la canette", "legG")]))

_t, _w, _b = tableau([["risque", "cause"],
                      ["intoxication", "$\\ce{CO}$ : combustion\\\\incomplète"],
                      ["explosion", "fuite de gaz\\\\et étincelle"],
                      ["effet de serre", "$\\ce{CO2}$ de toute\\\\combustion carbonée"],
                      ["air pollué", "particules,\\\\oxydes d'azote"]],
                     [2.5, 3.9], h=0.9, verts=[(i, 1) for i in range(1, 5)])
FIGURES["c4_corrige"] = fig(_t)

C5 = [("éthane", "C2H6", 1428), ("hexane", "C6H14", 3855)]
POINTS["c5"] = C5
FIGURES["c5_corrige"] = fin(barres2("$\\ce{CO2}$ émis par MJ libéré",
                                    [("éthane", 61.6, VD + "!65"), ("hexane", 68.5, "otNavy!55")], "g/MJ", 0.04, 1),
                            notes(-1.35, -1.15, [("éthane : $3$ H par C ; hexane : $2{,}3$", "legG"),
                                                 ("plus d'hydrogène par carbone :", LV),
                                                 ("moins de $\\ce{CO2}$ par MJ", LV)]))


# ====================================================================== épreuve de synthèse : le kérosène
LIAISONS = [("C–H", 415), ("C–C", 348), ("O=O", 498), ("C=O", 804), ("O–H", 463)]
POINTS["liaisons"] = LIAISONS
_t, _w, _b = tableau([["liaison", "$D$ (kJ/mol)"]] + [[l, f"${d}$"] for l, d in LIAISONS], [1.7, 2.4])
FIGURES["ex_enonce"] = fig(_t + noeud(-0.05, _b - 0.12, "C=O : dans le dioxyde de carbone", "legG", "north west"))

FIGURES["x2_corrige"] = fig(pile([(r"C : $12 \to 12\,\ce{CO2}$ ; H : $26 \to 13\,\ce{H2O}$", False),
                                  (r"O à droite : $24 + 13 = 37$ atomes", False),
                                  (r"soit $37/2$ $\ce{O2}$ par mole", False),
                                  (r"$\ce{2 C12H26 + 37 O2 -> 24 CO2 + 26 H2O}$", True)], 6.2,
                                 etiquettes={2: "on double tout"},
                                 lignes=[("C : $24$ ; H : $52$ ; O : $74$ de chaque côté", "legG")]))

FIGURES["x3_corrige"] = fig(pile([(r"$PC = |E_r| / M$", False),
                                  (r"$7\,514 / 170 = 44{,}2$ kJ/g", False),
                                  (r"$44{,}2$ kJ/g $= 44{,}2$ MJ/kg", True)], 4.6,
                                 etiquettes={1: r"$10^3$ kJ $/ 10^3$ g"}))

FIGURES["x4_corrige"] = fig(pile([(r"$V = 3\,000$ L", False),
                                  (r"$m = 0{,}75 \times 3\,000 = 2\,250$ kg", False),
                                  (r"$Q = 2\,250 \times 44{,}2 = 99\,450$ MJ", False),
                                  (r"$Q \approx 9{,}9 \times 10^4$ MJ", True)], 5.6,
                                 etiquettes={0: r"$\times \rho$ (kg/L)", 1: r"$\times PC$ (MJ/kg)"},
                                 lignes=[(r"$\approx 27\,600$ kWh ($1$ kWh $= 3{,}6$ MJ)", LV)]))

X5_R = [("C–H", 26, 415), ("C–C", 11, 348), ("O=O", 18.5, 498)]
X5_F = [("C=O", 24, 804), ("O–H", 26, 463)]
POINTS["x5"] = (X5_R, X5_F)
_s, _r, _fo = bilan_liaisons(X5_R, X5_F, f"$E_r \\approx {_e(23831)} - {_e(31334)}$\\\\$\\approx -{_e(7503)}$ kJ/mol",
                             note="données : $-7\\,514$ kJ/mol ;\\\\méthode valable pour des gaz")
FIGURES["x5_corrige"] = fig(_s)

FIGURES["x6_corrige"] = fig(pile([(r"$Q = 420 \times 4{,}18 \times 12{,}5 = 21\,945$ J", False),
                                  (r"$PC = 21{,}9 / 0{,}85 \approx 25{,}8$ kJ/g", False),
                                  (r"écart $= \dfrac{44{,}2 - 25{,}8}{44{,}2} \approx 42\ \%$", True, 0.95)], 6.0,
                                 lignes=[("pertes : air chauffé, canette", "legG")]))

FIGURES["x7_corrige"] = fig(pile([(r"$m = 2\,250$ kg $= 2{,}25 \times 10^6$ g", False),
                                  (r"$n = \dfrac{2{,}25 \times 10^6}{170} = 1{,}32 \times 10^4$ mol", False, 0.95),
                                  (r"$n_{\ce{CO2}} = 12\,n = 1{,}59 \times 10^5$ mol", False),
                                  (r"$m_{\ce{CO2}} = 1{,}59 \times 10^5 \times 44{,}0$ g $\approx 7{,}0$ t", True)], 6.2))


def cycle_carbone():
    s = pile([(r"$\ce{CO2}$ de l'air", False), ("plantes, puis huile", True), ("biokérosène", False)], 3.6,
             etiquettes={0: ("photosynthèse", LV), 1: "fabrication"})
    yt, yb = -0.275, -0.275 - 2 * (0.55 + 0.5)
    s += (f"\\draw[otOrange!85!black,line width=0.9pt,{FLECHE}] (-1.8,{f(yb)}) -- (-2.25,{f(yb)}) -- (-2.25,{f(yt)}) "
          f"-- (-1.8,{f(yt)});\n")
    s += f"\\node[legO,rotate=90,anchor=south] at (-2.33,{f((yt + yb) / 2)}) {{combustion}};\n"
    s += notes(-2.6, yb - 0.45, [("le carbone revient à l'air d'où il vient ;", LV),
                                 ("le kérosène fossile, lui, ajoute du carbone", "legG"),
                                 ("stocké depuis des millions d'années", "legG")])
    return s


FIGURES["x8_corrige"] = fig(cycle_carbone())
