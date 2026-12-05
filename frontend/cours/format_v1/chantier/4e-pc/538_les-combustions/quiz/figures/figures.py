# -*- coding: utf-8 -*-
r"""Figures du quiz « Les combustions » (physique-chimie 4e, notion 538).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : triangle du feu, flammes, verrerie, tests, balance, Soleil).
Rigueur : triangle du feu (combustible à gauche, comburant à droite, source de chaleur à la base) ; flammes dirigées
vers le haut ; air (dioxygène) qui entre par le bas d'un foyer ; eau de chaux troublée = dioxyde de carbone, sulfate
de cuivre anhydre bleui = eau ; effet de serre : la lumière traverse la couche de gaz, l'infrarouge émis par le sol
est en partie renvoyé vers le sol ; barres de masses à l'échelle. Contexte sans vert et sans réponse ; aucun texte
posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig538_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
MASSES_BARRES = {}                              # figure -> {nom: masse} (relu par la vérification)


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
        if op:
            s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def tri(textes, vert=None, barre=None, c=3.0):
    """Triangle du feu du cours ; textes = (combustible, comburant, source de chaleur) ; le côté « vert » en vert foncé."""
    s = _c.triangle_feu(0, 0, c, None, barre=barre, ep=2.4)
    h = c * math.sqrt(3) / 2
    cols = (_c.COMB, _c.COMBUR, _c.CHAL)

    def st(i):
        return LV if i == vert else f"leg,text={cols[i]}"
    s += noeud(c / 4 - 0.42, h / 2, textes[0], st(0), "east")
    s += noeud(3 * c / 4 + 0.42, h / 2, textes[1], st(1), "west")
    s += noeud(c / 2, -0.38, textes[2], st(2), "north")
    return s


# ====================================================================== quiz 1
FIGURES["a1_corrige"] = fig(tri(("combustible :\\\\les herbes\\\\sèches", "comburant :\\\\le dioxygène\\\\de l’air",
                                 "source de chaleur : le mégot"), vert=1)
                            + notes(-1.1, -0.95, [("la fumée : un produit, pas un réactif.", LG)]))

FIGURES["a2_corrige"] = fig(tri(("combustible :\\\\papier, bois…", "dioxygène\\\\de l’air", "il manque la source de chaleur :\\\\pas de combustion"),
                                vert=2, barre="chaleur"))


def a3():
    t, w, b = tableau([["geste", "effet sur le feu"], ["débroussailler", "combustible\\\\retiré"], ["couverture\\\\anti-feu", "plus de\\\\dioxygène"],
                       ["arroser d’eau", "refroidi"], ["fenêtres\\\\ouvertes", "plus d’air :\\\\le feu redouble"]],
                      [2.5, 3.3], hs=[0.55, 0.95, 0.95, 0.6, 0.95], verts={(1, 1), (2, 1), (3, 1)}, oranges={(4, 1)})
    t += notes(0, b - 0.2, [("un côté du triangle en moins :", LV), ("le feu s’arrête.", LV)])
    return fig(t)


FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = fig(vchaine(["carbone $2{,}4$ g $+$ dioxygène $6{,}4$ g", "réactifs : $2{,}4 + 6{,}4 = 8{,}8$ g",
                                     "dioxyde de carbone : $8{,}8$ g"], ["on additionne", "un seul produit"], larg=6.2))


def a5():
    s = "\\filldraw[fill=otInk!50,draw=otInk!85,line width=0.7pt] (-1.5,1.6) arc[start angle=180,end angle=360,x radius=1.5,y radius=0.9] -- cycle;\n"
    s += "\\filldraw[fill=black!80,draw=otInk!85,line width=0.5pt] (-1.0,0.95) rectangle (-0.45,1.25);\n"
    for x in (-0.88, -0.74, -0.6):
        s += f"\\fill[otInk!20] ({f(x)},1.0) rectangle ({f(x + 0.06)},1.2);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (-0.95,0.86) -- (-1.25,0.0);\n\\draw[otInk!80,line width=1.4pt] (0.95,0.86) -- (1.25,0.0);\n"
    for x in (-1.0, -0.5, 0.0, 0.5, 1.0):
        s += _c.charbon(x, 1.74, "rouge", 0.21)
    s += fleche(-2.3, 0.6, -1.05, 1.06, "flB")
    s += noeud(-2.3, 0.48, "air :\\\\dioxygène", "legB", "north")
    s += fleche(-0.3, 2.05, -0.3, 2.75, "flV") + fleche(0.3, 2.05, 0.3, 2.75, "flV")
    s += noeud(0.0, 2.85, "dioxyde de carbone\\\\(trouble l’eau de chaux)", LV, "south")
    s += "\\begin{scope}[shift={(-2.0,-0.75)}]\n" + _c.equation(*_c.EQ_CARBONE) + "\\end{scope}\n"
    s += notes(-2.3, -2.2, [("$2$ atomes O de chaque côté ;", LV), ("pas d’hydrogène : pas d’eau.", LV)])
    return fig(s)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
def b1():
    s = noeud(2.45, 3.35, "méthane $+$ dioxygène", LN, "south")
    s += noeud(2.45, 2.85, "$\\rightarrow$ dioxyde de carbone $+$ eau", LV, "south")
    s += _c.coupelle_poudre(0.9, 1.45, "blue!55")
    s += noeud(0.9, 1.3, "sulfate de cuivre\\\\anhydre bleui :\\\\de l’eau", LV, "north")
    s += _c.verre(4.0, 1.25, liq=_c.CHAUX, trouble=True)
    s += noeud(4.0, 1.1, "eau de chaux\\\\troublée : du\\\\dioxyde de carbone", LV, "north")
    s += notes(-0.3, -0.45, [("ni suie ni monoxyde de carbone :", LG), ("le dioxygène ne manque pas.", LG)])
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = ""
    y = 0.0
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.3,-0.78) rectangle (0.3,-0.68);\n"
    s += _c.flamme_bleue(0.0, -0.68, 0.5, 0.15)
    s += _c.verre(0.0, -0.08, w_bas=0.6, w_haut=0.8, h=0.8, retourne=True, buee=True)
    s += noeud(0.9, 0.05, "1. un verre froid au-dessus\\\\de la flamme : de la buée", "leg", "west")
    y = -1.75
    s += _c.coupelle_poudre(0.0, y - 0.2, "blue!55")
    s += noeud(0.9, y, "2. sulfate de cuivre anhydre\\\\sur la buée : il bleuit (eau)", "leg", "west")
    y = -3.2
    s += _c.verre(0.0, y - 0.45, w_bas=0.6, w_haut=0.8, h=0.9, liq=_c.CHAUX, trouble=True)
    s += noeud(0.9, y, "3. eau de chaux, on agite :\\\\trouble (dioxyde de carbone)", "leg", "west")
    s += noeud(-0.4, -4.35, "4. bilan : méthane $+$ dioxygène\\\\$\\rightarrow$ dioxyde de carbone $+$ eau", LV, "north west")
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    s = ""
    for i in range(3):
        s += _c.molecule(0.45 + 0.85 * i, 2.35, "CH4")
    s += noeud(2.75, 2.35, "$3\\,\\mathrm{CH_4}$", LN, "west")
    for i in range(6):
        s += _c.molecule(0.45 + 0.95 * i, 1.45, "O2")
    s += noeud(5.6, 1.45, "$6\\,\\mathrm{O_2}$", LN, "west")
    t, w, b = tableau([["", "méthane", "dioxygène"], ["équation", "$1$", "$2$"], ["ici", "$3$", "$3 \\times 2 = 6$"]],
                      [1.9, 1.9, 2.2], h=0.52, verts={(2, 2)})
    s += "\\begin{scope}[shift={(0,0.85)}]\n" + t + "\\end{scope}\n"
    s += notes(0, 0.85 + b - 0.2, [("trois fois plus de méthane :", LV), ("trois fois plus de dioxygène.", LV)])
    return fig(s)


FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = fig(vchaine(["réactifs : $4{,}8 + 19{,}2 = 24{,}0$ g", "produits : $24{,}0$ g en tout",
                                     "eau : $24{,}0 - 13{,}2 = 10{,}8$ g"], ["rien ne se perd", "on retire $13{,}2$ g"], larg=5.4))


def b5():
    t, w, b = tableau([["atome", "vient de", "se retrouve dans"], ["C", "l’octane", "$\\mathrm{CO_2}$"], ["H", "l’octane", "$\\mathrm{H_2O}$"],
                       ["O", "le dioxygène", "$\\mathrm{CO_2}$ et $\\mathrm{H_2O}$"]], [1.3, 2.3, 2.9], h=0.52,
                      verts={(1, 1), (2, 1), (3, 1)})
    t += notes(0, b - 0.2, [("hydrogène : $2 \\times 18 = 36$ à gauche,", LV), ("$18 \\times 2 = 36$ à droite.", LV)])
    return fig(t)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3
def c1():
    s = "\\fill[yellow!22] (-0.66,0.05) rectangle (0.66,0.45);\n"
    s += "\\draw[otInk!75,line width=0.8pt,rounded corners=5pt] (-0.7,0.0) rectangle (0.7,0.72);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] (-0.3,0.72) rectangle (0.3,0.95);\n"
    s += "\\fill[black!85] (-0.07,0.95) rectangle (0.07,1.3);\n"
    s += _c.flamme(0.0, 1.27, 1.3, 0.28)
    for sg in (-1, 1):
        s += (f"\\fill[black!75,opacity=0.7] ({f(sg * 0.24)},2.45) -- ({f(sg * 0.24)},3.0) -- ({f(sg * 0.31)},3.0) -- "
              f"({f(sg * 0.31)},2.45) -- cycle;\n")
        s += (f"\\draw[verre,line width=0.9pt] ({f(sg * 0.3)},0.95) .. controls ({f(sg * 0.78)},1.4) and ({f(sg * 0.78)},2.0) .. "
              f"({f(sg * 0.32)},2.4) -- ({f(sg * 0.32)},3.0);\n")
    s += _c.fumee_noire(0.02, 3.15)
    s += rappel(0.24, 3.45, 0.95, 3.45) + noeud(1.0, 3.45, "fumée noire", "leg", "west")
    s += rappel(0.33, 2.75, 0.95, 2.75) + noeud(1.0, 2.75, "dépôt noir : suie\\\\(du carbone)", LV, "west")
    s += rappel(0.2, 1.85, 0.95, 1.85) + noeud(1.0, 1.85, "flamme trop grande :\\\\le dioxygène manque", LV, "west")
    s += rappel(0.08, 1.15, 0.95, 0.95) + noeud(1.0, 0.95, "mèche trop haute", "leg", "west")
    s += notes(-0.75, -0.2, [("combustion incomplète : suie", LV), ("et monoxyde de carbone.", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = fig(vchaine(["1. ouvrir portes et fenêtres", "2. arrêter les appareils", "3. sortir de la maison",
                                     "4. dehors : appeler le $18$ ou le $112$"], ["", "", ""], larg=5.8, dy=1.0))


def lampe_huile(x, y, h_huile=0.32):
    s = f"\\fill[yellow!40] ({f(x - 0.32)},{f(y + 0.04)}) rectangle ({f(x + 0.32)},{f(y + h_huile)});\n"
    s += f"\\draw[verre,line width=0.9pt,rounded corners=3pt] ({f(x - 0.36)},{f(y + 0.6)}) -- ({f(x - 0.36)},{f(y)}) -- ({f(x + 0.36)},{f(y)}) -- ({f(x + 0.36)},{f(y + 0.6)});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] ({f(x - 0.4)},{f(y + 0.6)}) rectangle ({f(x + 0.4)},{f(y + 0.68)});\n"
    s += f"\\draw[black!85,line width=1pt] ({f(x)},{f(y + 0.68)}) -- ({f(x)},{f(y + 0.8)});\n"
    s += _c.flamme(x, y + 0.76, 0.5, 0.15)
    return s


def c3():
    s = _c.balance(0.0, 0.0, "$412{,}5$ g") + lampe_huile(0.0, 0.63, 0.38)
    s += _c.balance(2.8, 0.0, "$409{,}7$ g") + lampe_huile(2.8, 0.63, 0.22)
    s += noeud(0.0, -0.06, "au début", "leg", "north") + noeud(2.8, -0.06, "plus tard", "leg", "north")
    for dx in (-0.2, 0.2):
        s += f"\\draw[flG] ({f(2.8 + dx)},2.0) -- ({f(2.8 + 1.8 * dx)},2.55);\n"
    s += noeud(2.6, 2.6, "dioxyde de carbone et eau\\\\partent dans l’air", LG, "south")
    s += fleche(4.15, 1.6, 3.1, 1.5, "flB") + noeud(4.2, 1.6, "dioxygène\\\\de l’air", "legB", "west")
    s += notes(-1.0, -0.65, [("huile brûlée : $412{,}5 - 409{,}7 = 2{,}8$ g ;", LV), ("produits : $2{,}8$ g $+$ dioxygène consommé,", LV),
                              ("donc plus de $2{,}8$ g.", LV)])
    return fig(s)


FIGURES["c3_corrige"] = c3()


def c4():
    snake = "decorate,decoration={snake,amplitude=0.6mm,segment length=2.2mm,post length=2.5mm},-{Stealth[length=2.3mm]}"
    s = "\\fill[cyan!10] (0,2.2) rectangle (6.2,2.75);\n"
    s += "\\fill[brown!35] (0,0) rectangle (6.2,0.35);\n\\fill[brown!55!black!45] (0,0.35) rectangle (6.2,0.42);\n"
    s += _c.soleil(0.45, 3.65)
    s += "\\draw[yellow!70!orange,line width=1.6pt,-{Stealth[length=2.6mm]}] (0.85,3.3) -- (2.0,0.5);\n"
    s += noeud(1.05, 1.5, "lumière\\\\du Soleil", "leg", "east")
    s += f"\\draw[red!70!black,line width=1.2pt,{snake}] (2.9,0.5) -- (3.3,2.12);\n"
    s += f"\\draw[{VD},line width=1.4pt,{snake}] (3.75,2.12) -- (4.15,0.5);\n"
    s += f"\\draw[red!70!black,line width=1.2pt,{snake}] (4.95,0.5) -- (5.3,3.6);\n"
    s += noeud(5.45, 3.5, "vers\\\\l’espace", "legP", "west")
    s += noeud(3.2, 2.82, "gaz à effet de serre\\\\(dont $\\mathrm{CO_2}$)", LN, "south")
    s += noeud(3.1, -0.06, "infrarouge émis par le sol chauffé ;", "legR", "north")
    s += noeud(3.1, -0.56, "une partie renvoyée vers le sol :\\\\la Terre se réchauffe", LV, "north")
    return fig(s)


FIGURES["c4_corrige"] = c4()


def c5():
    s = noeud(3.1, 0.12, "$\\mathrm{2\\,C_3H_8 + 7\\,O_2 \\rightarrow 6\\,CO + 8\\,H_2O}$", LN, "south")
    t, w, b = tableau([["atome", "à gauche", "à droite"], ["C", "$2 \\times 3 = 6$", "$6 \\times 1 = 6$"], ["H", "$2 \\times 8 = 16$", "$8 \\times 2 = 16$"],
                       ["O", "$7 \\times 2 = 14$", "$6 + 8 = 14$"]], [1.4, 2.4, 2.4], h=0.52, verts={(3, 1), (3, 2)})
    s += t
    s += notes(0, b - 0.2, [("$\\mathrm{CO}$ : un seul atome d’oxygène ;", LO), ("incolore, inodore et très toxique.", LO)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve
def x_contexte():
    s = "\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.7pt,rounded corners=2pt] (1.4,0.8) rectangle (4.6,1.5);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (1.7,0.8) -- (1.7,0.0);\n\\draw[otInk!80,line width=1.4pt] (4.3,0.8) -- (4.3,0.0);\n"
    for k in range(8):
        s += _c.flamme_bleue(1.75 + 0.357 * k, 1.5, 0.32, 0.08)
    s += "\\draw[otInk!85,line width=2.2pt,dash pattern=on 3pt off 2pt] (1.3,1.95) -- (4.7,1.95);\n"
    s += "\\filldraw[fill=red!65!black,draw=red!35!black,line width=0.5pt] (1.75,1.15) circle (0.1);\n"
    s += rappel(1.63, 1.15, 1.1, 1.15) + noeud(1.05, 1.15, "allumeur", "leg", "east")
    s += rappel(1.62, 1.62, 1.2, 1.85) + noeud(1.15, 1.85, "brûleur", "leg", "east")
    s += noeud(3.0, 2.05, "grille", "leg", "south")
    s += "\\filldraw[fill=otInk!22,draw=otInk!75,line width=0.7pt,rounded corners=6pt] (5.15,0.0) rectangle (6.05,1.7);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] (5.35,1.7) rectangle (5.85,1.86);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.5pt] (5.52,1.86) rectangle (5.68,2.04);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.5pt] (5.6,2.1) ellipse (0.2 and 0.06);\n"
    s += "\\draw[black!70,line width=1.3pt] (5.5,1.96) .. controls (5.0,2.3) and (4.95,1.25) .. (4.6,1.2);\n"
    s += noeud(5.6, 2.2, "robinet", "leg", "south")
    s += noeud(5.6, -0.06, "bouteille de\\\\propane", "leg", "north")
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = fig(tri(("combustible :\\\\le propane", "comburant :\\\\le dioxygène\\\\de l’air",
                                 "source de chaleur :\\\\l’étincelle de l’allumeur"), vert=0))
FIGURES["x2_corrige"] = fig(tri(("robinet fermé :\\\\plus de propane", "dioxygène\\\\de l’air :\\\\toujours là", "étincelle : inutile sans gaz"),
                                vert=0, barre="combustible")
                            + notes(-0.6, -0.95, [("il manque le combustible,", LV), ("pas le comburant.", LV)]))


def x3():
    s = _c.bocal(0.0, 0.0, w=1.3, h=1.6, couvercle=False, chaux="trouble")
    s += noeud(0.0, -0.06, "eau de chaux\\\\troublée :\\\\dioxyde de carbone", LV, "north")
    s += _c.coupelle_poudre(3.4, 0.2, "blue!55")
    s += noeud(3.4, -0.06, "sulfate de\\\\cuivre anhydre\\\\bleui : de l’eau", LG, "north")
    return fig(s)


FIGURES["x3_corrige"] = x3()


def x4():
    t, w, b = tableau([["à droite", "atomes O"], ["$\\mathrm{3\\,CO_2}$", "$3 \\times 2 = 6$"], ["$\\mathrm{4\\,H_2O}$", "$4 \\times 1 = 4$"],
                       ["total", "$6 + 4 = 10$"]], [2.6, 2.8], h=0.55, verts={(3, 0), (3, 1)})
    t += notes(0, b - 0.2, [("à gauche : $\\mathrm{5\\,O_2}$, soit $5 \\times 2 = 10$ :", LV), ("l’oxygène est équilibré.", LV)])
    return fig(t)


FIGURES["x4_corrige"] = x4()


def x5():
    t, w, b = tableau([["", "propane", "dioxygène"], ["équation", "$1$", "$5$"], ["ici", "$4$", "$4 \\times 5 = 20$"]],
                      [2.2, 1.9, 2.4], h=0.55, verts={(2, 2)})
    t += notes(0, b - 0.2, [("quatre fois plus de propane :", LV), ("quatre fois plus de dioxygène.", LV)])
    return fig(t)


FIGURES["x5_corrige"] = x5()


def x6():
    t, w, b = tableau([["observation", "explication"], ["flamme jaune\\\\qui fume", "trop peu de\\\\dioxygène :\\\\incomplète"],
                       ["dépôt noir", "suie : du carbone"], ["gaz incolore\\\\et inodore", "monoxyde de\\\\carbone, toxique"],
                       ["flamme bleue\\\\après nettoyage", "assez d’air :\\\\complète"]],
                      [3.0, 3.6], hs=[0.55, 1.3, 0.6, 0.95, 0.95], verts={(i, 1) for i in (1, 2, 3, 4)})
    return fig(t)


FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = fig(vchaine(["propane brûlé : $10{,}6 - 9{,}5 = 1{,}1$ kg", "réactifs : $1{,}1 + 4{,}0 = 5{,}1$ kg",
                                     "dioxyde de carbone : $5{,}1 - 1{,}8 = 3{,}3$ kg"], ["$+$ dioxygène", "on retire l’eau"], larg=6.6))

K = 1.05                                        # cm par kg


def x8():
    s = ""
    lignes = (("réactifs", 1.45, [("propane", 1.1, "otInk!30"), ("dioxygène", 4.0, "red!30")], LN),
              ("produits", -0.25, [("dioxyde de carbone", 3.3, "otGreen!30"), ("eau", 1.8, "cyan!25")], LV))
    for titre, yb, segs, st in lignes:
        x = 0.0
        for nom, m, col in segs:
            s += f"\\filldraw[fill={col},draw=otInk!60,line width=0.5pt] ({f(x)},{f(yb)}) rectangle ({f(x + m * K)},{f(yb + 0.45)});\n"
            s += noeud(x + m * K / 2, yb - 0.05, nom, "legP", "north")
            MASSES_BARRES[nom] = (m, m * K)
            x += m * K
        tot = sum(m for _, m, _ in segs)
        s += noeud(0, yb + 0.55, f"{titre} : $" + " + ".join(fr(m) for _, m, _ in segs) + f" = {fr(tot)}$ kg", st, "south west")
    s += notes(0, -0.85, [("le dioxyde de carbone contient", LV), ("les atomes O du dioxygène :", LV), ("$3{,}3$ kg, plus que $1{,}1$ kg ;", LV),
                          ("un gaz à effet de serre, issu", LV), ("d’un combustible fossile.", LV)])
    return fig(s)


FIGURES["x8_corrige"] = x8()
