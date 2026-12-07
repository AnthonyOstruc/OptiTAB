# -*- coding: utf-8 -*-
r"""Figures du quiz « Opérations et priorités » (5e, notion 261).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py et figures_transition.py : arbre(), deux(), ecran(), division(),
barre(), ligne_calcul(), tableau()) : arbres de calcul dont les valeurs sont recalculées en fractions exactes,
calculs étape par étape, modèle d'aire du calcul mental, écrans de calculatrice, division posée, schémas en barres.
Réponses en vert foncé ; erreurs fréquentes en orange ; contexte sans vert et sans réponse ; aucun texte posé sur
un trait ; largeur ≤ 730 px. Les valeurs affichées sont relues par verif_quiz.py (VALEURS).
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig261_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VALEURS = {}
VD = "otGreenDark"
OR = "otOrange!85!black"
fr, evalue, arbre, ecran, division, barre = _c.fr, _c.evalue, _c.arbre, _c.ecran, _c.division, _c.barre


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(c if c.endswith("\n") else c + "\n" for c in corps if c) + "\\end{tikzpicture}\n"


def noeud(x, y, t, coul="otInk", ancre="center", st="cel"):
    return f"\\node[{st},text={coul},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, coul = {"navy": ("otSky", "otNavy", "otInk"), "vert": ("otGreen!18", VD, VD)}[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, coul))


def pile_boites(lignes, w=5.0, pas=0.4):
    s, y = "", 0.0
    for i, (t, ton, h) in enumerate(lignes):
        s += boite(w / 2, y - h / 2, w, h, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += f"\\draw[fl,{col}] ({f(w / 2)},{f(y - h - 0.04)}) -- ({f(w / 2)},{f(y - h - pas + 0.04)});\n"
        y -= h + pas
    return s


def arbre_leg(nom, expr, lignes, sep=1.4, dy=1.75):
    """Un arbre de calcul corrigé (cases vertes) et des légendes dessous : lignes = [(texte, couleur)]."""
    code, racine, fe = arbre(expr, "corrige", sep=sep, dy=dy, pref=nom)
    VALEURS[nom] = evalue(expr)
    xm = (fe[0]["x"] + fe[-1]["x"]) / 2
    s = [code]
    for i, (t, c) in enumerate(lignes):
        s.append(noeud(xm, -0.52 - 0.5 * i, t, c, "north"))
    return fig(*s)


def aire_retire(k, garde, rond, retire, lignes, w=5.4, h=1.4, b=0.42):
    """Calcul mental k × garde = k × rond − k × retire : le rectangle k × rond, dont on retire une bande k × retire."""
    s = [f"\\fill[otGreen!14] (0,0) rectangle ({f(w - b)},{f(h)});",
         f"\\fill[otOrange!40] ({f(w - b)},0) rectangle ({f(w)},{f(h)});",
         f"\\draw[seg] (0,0) rectangle ({f(w)},{f(h)});",
         f"\\draw[seg] ({f(w - b)},0) -- ({f(w - b)},{f(h)});",
         f"\\draw[accol] (.05,{f(h + .12)}) -- ({f(w - b - .05)},{f(h + .12)}) node[midway,above=5pt,text=otInk] {{${garde}$}};",
         f"\\draw[accol] ({f(w - b + .03)},{f(h + .12)}) -- ({f(w - .03)},{f(h + .12)}) node[midway,above=5pt,text={OR}] {{${retire}$}};",
         f"\\draw[accol] (.05,{f(h + .95)}) -- ({f(w - .05)},{f(h + .95)}) node[midway,above=5pt,text=otInk] {{${rond}$}};",
         f"\\draw[accol] (-.12,.05) -- (-.12,{f(h - .05)}) node[midway,left=6pt,text=otInk] {{${k}$}};",
         noeud((w - b) / 2, h / 2, f"${k} \\times {garde}$", VD)]
    for i, (t, c) in enumerate(lignes):
        s.append(noeud(0, -0.25 - 0.55 * i, t, c, "north west"))
    return fig(*s)


def deux_ecrans(faux, juste):
    """Deux écrans de calculatrice : la saisie fautive (orange) au-dessus, la bonne saisie (vert) dessous."""
    (s1, r1, t1), (s2, r2, t2) = faux, juste
    return fig(ecran("e1", 0, 0, s1, r1, coul_res=OR, titre=t1, coul_titre=OR),
               ecran("e2", 0, -2.35, s2, r2, coul_res=VD, titre=t2, coul_titre=VD))


# ====================================================================== quiz 1 : vocabulaire, priorités, parenthèses
FIGURES["a1_corrige"] = arbre_leg("a1", ("-", "14", ("/", "6", "2")),
                                  [(r"$\div$ d’abord, on finit par $-$ :", VD), ("c’est une différence", VD)])

FIGURES["a2_corrige"] = _c.deux(("-", "20", ("*", "4", "3")), ("*", ("-", "20", "4"), "3"),
                                r"$20 - 4 \times 3$", r"$(20 - 4) \times 3$",
                                r"juste : $\times$ d’abord", r"un autre calcul", faux2=True, nom="a2", sep=1.12, gap=1.45)
VALEURS["a2"] = (evalue(("-", "20", ("*", "4", "3"))), evalue(("*", ("-", "20", "4"), "3")))

FIGURES["a3_corrige"] = arbre_leg("a3", ("-", "45", ("*", ("/", "15", "5"), "2")),
                                  [(r"$\div$ puis $\times$ (de gauche à droite),", VD), (r"puis $-$", VD)])

FIGURES["a4_corrige"] = arbre_leg("a4", ("*", "3", ("-", "20", ("*", ("+", "2", "5"), "2"))),
                                  [("de la parenthèse intérieure", VD), ("jusqu’au sommet de l’arbre", VD)], sep=1.2, dy=1.45)


def a5():
    expr = ("/", ("-", "36", ("*", "4", "6")), ("+", "2", "1"))
    sans = ("+", ("-", "36", ("/", ("*", "4", "6"), "2")), "1")
    VALEURS["a5"] = (evalue(expr), evalue(sans))
    code, racine, fe = arbre(expr, "corrige", sep=1.2, dy=1.55, pref="g")
    xm = (fe[0]["x"] + fe[-1]["x"]) / 2
    return fig(code,
               noeud(xm, -0.52, r"$G = 12 \div 3 = 4$ : un quotient", VD, "north"),
               noeud(xm, -1.02, "sans parenthèses :", OR, "north"),
               noeud(xm, -1.52, r"$36 - 4 \times 6 \div 2 + 1 = 36 - 12 + 1 = 25$", OR, "north"))


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : phrases, calcul mental, calculatrice, problème
def b1():
    L, W, H = _c.tableau(["premier mot", "calculé avant", "expression"],
                         [["produit", r"$3 + 8$", r"$5 \times (3 + 8)$"],
                          ["somme", r"$3 \times 8$", r"$5 + 3 \times 8$"],
                          ["produit", r"$8 - 3$", r"$(8 - 3) \times 5$"],
                          ["quotient", r"$3 + 5$", r"$8 \div (3 + 5)$"]],
                         [2.3, 2.4, 2.1], h=0.56, verts=[(i, 2) for i in range(4)])
    return fig(*L, noeud(W / 2, H - 0.25, "le premier mot nomme l’opération", VD, "north"),
               noeud(W / 2, H - 0.75, "du sommet de l’arbre", VD, "north"))


FIGURES["b1_corrige"] = b1()

FIGURES["b2_corrige"] = fig(pile_boites([
    (r"$25 \times 13 \times 4$", "navy", 0.6),
    (r"$= 25 \times 4 \times 13$ \quad (on change l’ordre)", "navy", 0.6),
    (r"$= 100 \times 13$ \quad ($25 \times 4 = 100$)", "vert", 0.6),
    (r"$= 1\,300$", "vert", 0.6)], w=5.6))

FIGURES["b3_corrige"] = aire_retire("12", "98", "100", "2", [
    (r"bande retirée : $12 \times 2 = 24$", OR),
    (r"$12 \times 98 = 12 \times 100 - 12 \times 2$", VD),
    (r"$= 1\,200 - 24 = 1\,176$", VD)])

FIGURES["b4_corrige"] = deux_ecrans((r"(48+36)÷4×3", "63", r"Sans parenthèses en bas : $84 \div 4 \times 3$"),
                                    (r"(48+36)÷(4×3)", "7", r"Bonne saisie : $84 \div 12$"))


def b5():
    k = 6.0 / 390
    code, xf = barre([(225 * k, r"$30$ maillots\\$30 \times 7{,}5 = 225$", "otSky", "otInk"),
                      (165 * k, r"logo\\$165$", "otOrange!30", "otInk")], y=0, h=1.1)
    return fig(code,
               f"\\draw[accolV] ({f(xf)},-.12) -- (0,-.12) node[midway,below=6pt,text={VD}] {{coût total : $165 + 225 = 390$ €}};",
               noeud(xf / 2, -1.05, r"$390 \div 30 = 13$ € par élève", VD, "north"))


FIGURES["b5_corrige"] = b5()


# ====================================================================== épreuve : le stand de crêpes de Noé
def contexte():
    s = []
    # auvent rayé, festonné
    for i in range(12):
        x = i * 0.5
        coul = "otOrange!40" if i % 2 == 0 else "white"
        s.append(f"\\fill[{coul}] ({f(x)},3.2) rectangle ({f(x + .5)},3.7);")
        s.append(f"\\fill[{coul}] ({f(x)},3.2) arc (180:360:.25);")
        s.append(f"\\draw[otOrange!85!black,line width=.6pt] ({f(x)},3.2) arc (180:360:.25);")
    s.append("\\draw[otOrange!85!black,line width=.7pt] (0,3.2) -- (0,3.7) -- (6,3.7) -- (6,3.2);")
    # montants et comptoir
    s.append("\\draw[otInk!70,line width=1.6pt] (.25,1.1) -- (.25,2.95);")
    s.append("\\draw[otInk!70,line width=1.6pt] (5.75,1.1) -- (5.75,2.95);")
    s.append("\\draw[otNavy,fill=otSky,line width=.8pt,rounded corners=2pt] (0,0) rectangle (6,1.1);")
    s.append(noeud(3, 0.55, "le stand de la classe de Noé", "otNavy"))
    # tableau des prix
    s.append("\\draw[otNavy,fill=white,line width=.8pt,rounded corners=3pt] (1.5,1.3) rectangle (4.5,2.85);")
    s.append(noeud(3, 2.55, r"\textbf{Crêpes}", "otNavy"))
    s.append(noeud(3, 2.05, r"au sucre : $1{,}50$ €"))
    s.append(noeud(3, 1.6, r"au chocolat : $2$ €"))
    # crêpes sur des assiettes
    for x in (0.85, 5.15):
        s.append(f"\\fill[otInk!12] ({f(x)},1.22) ellipse (.42 and .11);")
        s.append(f"\\fill[orange!35!yellow!55,draw=orange!60!brown,line width=.5pt] ({f(x)},1.27) ellipse (.32 and .08);")
    s.append(noeud(3, -0.3, r"ingrédients achetés : $38{,}40$ €", "otInk", "north"))
    return fig(*s)


FIGURES["x_contexte"] = contexte()

FIGURES["x1_corrige"] = arbre_leg("x1", ("+", ("*", "12", "1,5"), ("*", "9", "2")),
                                  [(r"$\times$ d’abord, on finit par $+$ :", VD), ("c’est une somme", VD)])


def x2():
    s = _c.ligne_calcul("m", [r"12 \times 1{,}5", r"{} + {}", r"9 \times 2"], 0, [(0, 0, "18"), (2, 2, "18")], VD)
    s.append(noeud(0, -1.35, r"$= 18 + 18 = 36$ € le matin", VD, "west"))
    s.append(noeud(0, -1.95, r"de gauche à droite : $(18 + 9) \times 2 = 54$ (faux)", OR, "west"))
    return fig(*s)


FIGURES["x2_corrige"] = x2()

FIGURES["x3_corrige"] = fig(pile_boites([
    (r"$B = \left[(12 + 20) \times 1{,}5 + (9 + 15) \times 2\right] - 38{,}4$", "navy", 0.62),
    (r"$B = \left[32 \times 1{,}5 + 24 \times 2\right] - 38{,}4$", "vert", 0.62),
    (r"$B = \left[48 + 48\right] - 38{,}4$", "vert", 0.62),
    (r"$B = 96 - 38{,}4 = 57{,}6$", "vert", 0.62)], w=6.4))

FIGURES["x4_corrige"] = _c.deux(("*", ("-", "32", "8"), "2"), ("-", "32", ("*", "8", "2")),
                                r"$(32 - 8) \times 2$", r"$32 - 8 \times 2$",
                                r"un produit", r"la phrase proposée", faux2=True, nom="x4", sep=1.12, gap=1.45)
VALEURS["x4"] = (evalue(("*", ("-", "32", "8"), "2")), evalue(("-", "32", ("*", "8", "2"))))

FIGURES["x5_corrige"] = aire_retire("3", "99", "100", "1", [
    (r"un ticket de trop : $3 \times 1 = 3$ €", OR),
    (r"$99 \times 3 = 100 \times 3 - 1 \times 3$", VD),
    (r"$= 300 - 3 = 297$ €", VD)])


def x6():
    code = division("200", 3, "12", "16", [("12", 1, True), ("80", 2, False), ("72", 2, True), ("8", 2, False)])
    ajout = (noeud(-0.3, 0.75, r"$20 \div 1{,}2 = 200 \div 12$", "otNavy", "south west")
             + noeud(-0.3, -3.0, r"$16 \times 1{,}2 = 19{,}2 \leqslant 20$ : possible", VD, "north west")
             + noeud(-0.3, -3.55, r"$17 \times 1{,}2 = 20{,}4 > 20$ : trop cher", OR, "north west"))
    return code.replace("\\end{tikzpicture}", ajout + "\\end{tikzpicture}")


FIGURES["x6_corrige"] = x6()

FIGURES["x7_corrige"] = fig(
    ecran("e1", 0, 0, r"45+63÷12+15", "65,25", coul_res=OR, titre=r"Sans parenthèses : seul $63$ est divisé", coul_titre=OR),
    ecran("e2", 0, -2.35, r"(45+63)÷(12+15)", "4", coul_res=VD, titre=r"Bonne saisie : $108 \div 27$", coul_titre=VD),
    noeud(-3.2, -3.35, r"ordre de grandeur : $110 \div 30 \approx 3{,}7$", VD, "north west"))


def x8():
    k = 6.0 / 98.4
    code, xf = barre([(60 * k, r"bénéfice voulu\\$60$", "otGreen!14", "otInk"),
                      (38.4 * k, r"ingrédients\\$38{,}40$", "otOrange!30", "otInk")], y=0, h=1.1)
    return fig(code,
               f"\\draw[accolV] ({f(xf)},-.12) -- (0,-.12) node[midway,below=6pt,text={VD}] {{à encaisser : $60 + 38{{,}}4 = 98{{,}}4$ €}};",
               noeud(0, -1.05, r"$98{,}4 \div 2 = 49{,}2$ crêpes", VD, "north west"),
               noeud(0, -1.6, r"$49$ crêpes : $98$ €, trop peu", OR, "north west"),
               noeud(0, -2.15, r"il faut $50$ crêpes ($100$ €)", VD, "north west"))


FIGURES["x8_corrige"] = x8()
