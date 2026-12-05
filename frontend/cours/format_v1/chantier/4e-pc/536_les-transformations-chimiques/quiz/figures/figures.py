# -*- coding: utf-8 -*-
r"""Figures du quiz « Les transformations chimiques » (physique-chimie 4e, notion 536).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Balance, tubes, coupelles, compte-gouttes, bûchettes, bulles, fumée et casserole repris du cours (../../figures/figures.py).
Rigueur : tests du programme de 4e (eau : sulfate de cuivre anhydre blanc qui bleuit ; dioxyde de carbone : eau de
chaux qui se trouble ; dioxygène : bûchette incandescente qui se rallume) ; masses définies une fois (DONNEES) et
relues par verif_quiz.py (récipient fermé : masse inchangée ; ouvert : le gaz formé s'échappe ; un réactif pris à
l'air s'ajoute) ; flamme d'alcool bleue ; aucune formule chimique (les atomes sont au chapitre suivant).
Énoncés et contexte sans vert et sans la réponse ; aucun texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig536_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
LR = "leg,text=red!70!black"
EAU, CHAUX, TROUBLE, SULF_BLANC, SULF_BLEU, ROUILLE = _c.EAU, _c.CHAUX, _c.TROUBLE, _c.SULF_BLANC, _c.SULF_BLEU, _c.ROUILLE
VIN, VINAIGRE, CITRON, CAFE = "red!55!black!60", "yellow!50!orange!40", "yellow!35", "brown!55!orange!55"

# Données relues par verif_quiz.py (masses en g)
DONNEES = {
    "c1": 236.8,                                # flacon fermé : craie + jus de citron, avant = après
    "c2": (184.7, 183.6),                       # bécher ouvert : craie + jus de citron, début, fin
    "c3": (0.36, 0.60),                         # magnésium brûlé, oxyde de magnésium obtenu
    "x7": (46, 96, 88, 54),                     # éthanol + dioxygène -> dioxyde de carbone + eau
    "x8": (1.12, 0.48),                         # fer + dioxygène -> rouille
}
D = DONNEES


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
    """Tableau : en-tête bleu clair ; cellules « verts » en vert (réponses) ; hs = hauteurs des lignes (sinon h)."""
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
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches vertes, opération à droite."""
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


def bilan(reac, prod, lr=2.4, lp=3.0, gap=0.8, prod_vert=True, titres=True):
    """Bilan en mots : boîte des réactifs (rouge), flèche, boîte des produits (verte, ou grise s'ils restent à trouver)."""
    n = max(len(reac), len(prod))
    H = 0.5 * n + 0.3
    s = f"\\filldraw[fill=red!6,draw=red!55!black,line width=0.7pt,rounded corners=4pt] (0,0) rectangle ({f(lr)},{f(H)});\n"
    rem, cont, st = ("otGreen!14", VD, LV) if prod_vert else ("otInk!5", "otMuted", LG)
    x0 = lr + gap
    s += f"\\filldraw[fill={rem},draw={cont},line width=0.7pt,rounded corners=4pt] ({f(x0)},0) rectangle ({f(x0 + lp)},{f(H)});\n"
    for k, t in enumerate(reac):
        s += noeud(lr / 2, H / 2 + 0.25 * (len(reac) - 1) - 0.5 * k, ("$+$ " if k else "") + t, "leg")
    for k, t in enumerate(prod):
        s += noeud(x0 + lp / 2, H / 2 + 0.25 * (len(prod) - 1) - 0.5 * k, ("$+$ " if k else "") + t, st)
    s += f"\\draw[otNavy,line width=1.2pt,-{{Stealth[length=2.6mm]}}] ({f(lr + 0.12)},{f(H / 2)}) -- ({f(x0 - 0.12)},{f(H / 2)});\n"
    if titres:
        s += noeud(lr / 2, H + 0.06, "réactifs :\\\\consommés", "legR", "south")
        s += noeud(x0 + lp / 2, H + 0.06, "produits :\\\\formés", "legV" if prod_vert else "legG", "south")
    return s


# ---------------------------------------------------------------------- objets propres au quiz
def flamme_bleue(x, y, h=0.6, w=0.22):
    """Flamme d'alcool (bleue), base en (x, y)."""
    s = (f"\\filldraw[fill=blue!16,draw=blue!55!black,line width=0.5pt] ({f(x)},{f(y)}) .. controls ({f(x - w)},{f(y + 0.3 * h)}) "
         f"and ({f(x - 0.4 * w)},{f(y + 0.75 * h)}) .. ({f(x)},{f(y + h)}) .. controls ({f(x + 0.4 * w)},{f(y + 0.75 * h)}) "
         f"and ({f(x + w)},{f(y + 0.3 * h)}) .. ({f(x)},{f(y)});\n")
    s += f"\\fill[blue!35] ({f(x)},{f(y + 0.28 * h)}) ellipse ({f(0.3 * w)} and {f(0.2 * h)});\n"
    return s


def rechaud(x, y, flamme=True):
    """Réchaud à alcool : godet en métal posé en (x, y) ; flamme bleue de 0,6 cm au-dessus (haut de la flamme : y + 1,1)."""
    s = f"\\filldraw[fill=otInk!28,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({f(x - 0.5)},{f(y)}) rectangle ({f(x + 0.5)},{f(y + 0.42)});\n"
    s += f"\\draw[otInk!75,line width=0.6pt] ({f(x - 0.5)},{f(y + 0.3)}) -- ({f(x + 0.5)},{f(y + 0.3)});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({f(x - 0.22)},{f(y + 0.42)}) rectangle ({f(x + 0.22)},{f(y + 0.5)});\n"
    return s + (flamme_bleue(x, y + 0.5) if flamme else "")


def trepied(x, y, h=1.35, w=0.9):
    return f"\\draw[otInk!70,line width=1.1pt] ({f(x - w)},{f(y)}) -- ({f(x - w + 0.1)},{f(y + h)}) -- ({f(x + w - 0.1)},{f(y + h)}) -- ({f(x + w)},{f(y)});\n"


def scene(xc=0.0):
    """Réchaud à alcool sous une casserole d'eau posée sur un trépied."""
    return rechaud(xc, 0) + trepied(xc, 0) + _c.casserole(xc, 1.37, larg=1.6, haut=0.85, eau=0.6, plaque_=False, manche=0.8)


def bouteille(x, y, liq, niveau=1.15, bouchon=False, points=0, graine=1):
    """Bouteille posée en (x, y) : liquide jusqu'à « niveau » ; points = gaz dissous (petits points gris)."""
    s = f"\\fill[{liq}] ({f(x - 0.36)},{f(y + 0.04)}) rectangle ({f(x + 0.36)},{f(y + niveau)});\n"
    if points:
        rnd = random.Random(graine)
        for _ in range(points):
            s += f"\\fill[otInk!55] ({f(x + rnd.uniform(-0.28, 0.28))},{f(y + rnd.uniform(0.12, niveau - 0.08))}) circle (0.025);\n"
    s += (f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({f(x - 0.12)},{f(y + 1.8)}) -- ({f(x - 0.12)},{f(y + 1.5)}) "
          f"-- ({f(x - 0.4)},{f(y + 1.2)}) -- ({f(x - 0.4)},{f(y)}) -- ({f(x + 0.4)},{f(y)}) -- ({f(x + 0.4)},{f(y + 1.2)}) "
          f"-- ({f(x + 0.12)},{f(y + 1.5)}) -- ({f(x + 0.12)},{f(y + 1.8)});\n")
    if bouchon:
        s += f"\\filldraw[fill=blue!40,draw=blue!50!black,line width=0.5pt] ({f(x - 0.15)},{f(y + 1.8)}) rectangle ({f(x + 0.15)},{f(y + 1.98)});\n"
    return s


def bocal(x, y, retourne=False, couvercle=False, liq=None, trouble=False, niv=0.4):
    """Bocal en verre posé en (x, y) (ouverture en haut), ou retourné (ouverture en bas, en y)."""
    if retourne:
        pts = [(-0.38, 0), (-0.38, 0.15), (-0.55, 0.28), (-0.55, 1.35), (0.55, 1.35), (0.55, 0.28), (0.38, 0.15), (0.38, 0)]
    else:
        pts = [(-0.38, 1.35), (-0.38, 1.2), (-0.55, 1.07), (-0.55, 0), (0.55, 0), (0.55, 1.07), (0.38, 1.2), (0.38, 1.35)]
    s = ""
    if liq and not retourne:
        col = TROUBLE if trouble else liq
        s += f"\\fill[{col}] ({f(x - 0.52)},{f(y + 0.03)}) rectangle ({f(x + 0.52)},{f(y + niv)});\n"
        s += f"\\draw[cyan!45!black,line width=0.5pt] ({f(x - 0.52)},{f(y + niv)}) -- ({f(x + 0.52)},{f(y + niv)});\n"
        if trouble:
            for dx, dy in ((-0.3, 0.12), (0.05, 0.25), (0.3, 0.1), (-0.12, 0.3), (0.2, 0.32), (-0.38, 0.28)):
                if dy < niv - 0.05:
                    s += f"\\fill[white] ({f(x + dx)},{f(y + dy)}) circle (0.03);\n"
    s += "\\draw[verre,rounded corners=2pt] " + " -- ".join(f"({f(x + a)},{f(y + b)})" for a, b in pts) + ";\n"
    if couvercle and not retourne:
        s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] ({f(x - 0.44)},{f(y + 1.35)}) rectangle ({f(x + 0.44)},{f(y + 1.5)});\n"
    return s


def erlen(x, y, liq=CITRON, gonfle=False, craie=1.0):
    """Erlenmeyer posé en (x, y), fermé par un ballon (gonflé ou non) ; morceaux de craie de taille relative « craie »."""
    hl = 0.45
    bl = 0.6 - 0.45 * hl / 1.1
    s = f"\\fill[{liq}] ({f(x - 0.57)},{f(y + 0.03)}) -- ({f(x - bl + 0.03)},{f(y + hl)}) -- ({f(x + bl - 0.03)},{f(y + hl)}) -- ({f(x + 0.57)},{f(y + 0.03)}) -- cycle;\n"
    s += f"\\draw[cyan!45!black,line width=0.5pt] ({f(x - bl + 0.03)},{f(y + hl)}) -- ({f(x + bl - 0.03)},{f(y + hl)});\n"
    for dx in (-0.28, 0.02, 0.27):
        a = 0.11 * craie
        s += f"\\filldraw[fill=white,draw=otInk!45,line width=0.4pt] ({f(x + dx - a)},{f(y + 0.05)}) rectangle ({f(x + dx + a)},{f(y + 0.05 + 1.3 * a)});\n"
    s += (f"\\draw[verre] ({f(x - 0.15)},{f(y + 1.45)}) -- ({f(x - 0.15)},{f(y + 1.1)}) -- ({f(x - 0.6)},{f(y)}) -- ({f(x + 0.6)},{f(y)}) "
          f"-- ({f(x + 0.15)},{f(y + 1.1)}) -- ({f(x + 0.15)},{f(y + 1.45)});\n")
    if gonfle:
        s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({f(x)},{f(y + 1.9)}) ellipse (0.4 and 0.48);\n"
        s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({f(x - 0.17)},{f(y + 1.37)}) rectangle ({f(x + 0.17)},{f(y + 1.5)});\n"
    else:
        s += (f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({f(x - 0.17)},{f(y + 1.37)}) -- ({f(x + 0.17)},{f(y + 1.37)}) "
              f"-- ({f(x + 0.09)},{f(y + 1.8)}) -- ({f(x - 0.09)},{f(y + 1.8)}) -- cycle;\n")
    return s


def becher_craie(x, y, debut=True, gaz=False):
    """Bécher ouvert (jus de citron + craie) posé en (x, y) ; effervescence au début ; gaz qui s'échappe si gaz=True."""
    s = _c.becher(x, y, [(0.6, CITRON)], larg=1.1, haut=1.2)
    a = 0.12 if debut else 0.07
    for dx in (-0.25, 0.05, 0.27):
        s += f"\\filldraw[fill=white,draw=otInk!45,line width=0.4pt] ({f(x + dx - a)},{f(y + 0.05)}) rectangle ({f(x + dx + a)},{f(y + 0.05 + 1.3 * a)});\n"
    if debut:
        s += _c.bulles(x, y + 0.25, 0.3, 4, 6, 0.75)
    if gaz:
        for k in range(3):
            xx = x - 0.2 + 0.2 * k
            s += (f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({f(xx)},{f(y + 1.3)}) .. controls ({f(xx - 0.1)},{f(y + 1.5)}) "
                  f"and ({f(xx + 0.1)},{f(y + 1.6)}) .. ({f(xx)},{f(y + 1.8)});\n")
    return s


# ====================================================================== quiz 1 : reconnaître, réactifs et produits
def a1():
    s = bouteille(0, 0, VIN, niveau=0.9) + bouteille(3.6, 0, VINAIGRE, niveau=0.9)
    s += fleche(0.6, 0.7, 3.0, 0.7, "flN")
    s += noeud(1.8, 0.82, "laissé à l’air,\\\\des semaines", LN, "south")
    s += noeud(0, -0.06, "le vin contient\\\\de l’éthanol", "leg", "north")
    s += noeud(3.6, -0.06, "le vinaigre contient\\\\de l’acide acétique", "leg", "north")
    s += notes(-1.3, -1.05, [("l’éthanol disparaît ;", LR), ("l’acide acétique apparaît :", LV), ("c’est une transformation chimique.", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    s = bouteille(0, 0, EAU, bouchon=True, points=16, graine=4)
    s += bouteille(3.4, 0, EAU, points=6, graine=7) + _c.bulles(3.4, 0.1, 1.0, 7, 5, 0.5)
    s += fleche(0.6, 0.7, 2.8, 0.7, "flN") + noeud(1.7, 0.82, "on ouvre", LN, "south")
    s += noeud(0, -0.06, "fermée : gaz\\\\dissous dans l’eau", "leg", "north")
    s += noeud(3.4, -0.06, "ouverte : le gaz\\\\sort de l’eau", "leg", "north")
    s += notes(-1.2, -1.05, [("le gaz était déjà là, dissous ;", LV), ("aucune espèce nouvelle :", LV), ("transformation physique.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()


def a3():
    s = bilan(["butane", "dioxygène"], ["dioxyde de carbone", "eau"], lr=2.2, lp=4.1, gap=0.6)
    s += notes(0, -0.2, [("à gauche de la flèche : les réactifs ;", "leg"), ("à droite : les produits.", LV)])
    return fig(s)


FIGURES["a3_corrige"] = a3()

A4 = [("charbon de bois\\\\qui rougeoie", "carbone $+$ dioxygène\\\\$\\rightarrow$ dioxyde de carbone"),
      ("eau oxygénée\\\\et rondelle de\\\\pomme de terre","eau oxygénée\\\\$\\rightarrow$ eau $+$ dioxygène"),
      ("fil de cuivre\\\\chauffé", "cuivre $+$ dioxygène\\\\$\\rightarrow$ oxyde de cuivre"),
      ("soufre\\\\qui brûle", "soufre $+$ dioxygène\\\\$\\rightarrow$ dioxyde de soufre")]


def a4():
    lignes = [["transformation", "bilan"]] + [list(p) for p in A4]
    t, w, b = tableau(lignes, [3.05, 3.9], hs=[0.5, 0.95, 1.35, 0.95, 0.95], verts={(i, 1) for i in range(1, 5)})
    return fig(t)


FIGURES["a4_corrige"] = a4()


def a5():
    s = "\\draw[black!75,line width=2.2pt,line cap=round] (-0.9,1.55) -- (-0.05,2.05);\n"
    s += "\\draw[otInk!50,line width=1.6pt] (-0.05,2.05) -- (0.55,2.4);\n"
    s += "\\fill[yellow!25] (0.62,2.44) circle (0.36);\n\\fill[white] (0.62,2.44) circle (0.17);\n"
    for k in range(8):
        a = k * math.pi / 4
        s += f"\\draw[yellow!70!orange,line width=0.8pt] ({f(0.62 + 0.42 * math.cos(a))},{f(2.44 + 0.42 * math.sin(a))}) -- ({f(0.62 + 0.58 * math.cos(a))},{f(2.44 + 0.58 * math.sin(a))});\n"
    s += noeud(-0.3, 1.4, "ruban de\\\\magnésium", "leg", "north")
    s += fleche(1.5, 2.0, 2.7, 2.0, "flN")
    s += _c.coupelle_poudre(3.7, 1.75, "white")
    s += noeud(3.7, 1.69, "poudre blanche :\\\\oxyde de magnésium", LV, "north")
    s += "\\begin{scope}[shift={(-0.95,-1.2)}]\n" + bilan(["magnésium", "dioxygène"], ["oxyde de\\\\magnésium"], lr=2.3, lp=2.8, gap=0.7, titres=False) + "\\end{scope}\n"
    s += notes(-0.95, -1.4, [("la lumière : de l’énergie libérée,", LO), ("pas une espèce chimique.", LO)])
    return fig(s)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : tests, physique ou chimique
def b1():
    s = _c.coupelle_poudre(0, 0, SULF_BLANC) + _c.compte_gouttes(0, 0.75, "cyan!25")
    s += noeud(0.3, 1.75, "liquide\\\\à tester", "leg", "west")
    s += fleche(0.9, 0.3, 2.5, 0.3, "flN")
    s += _c.coupelle_poudre(3.4, 0, SULF_BLEU)
    s += noeud(0, -0.06, "sulfate de cuivre\\\\anhydre : blanc", "leg", "north")
    s += noeud(3.4, -0.06, "il devient bleu :\\\\le liquide\\\\contient de l’eau", LV, "north")
    s += notes(-1.5, -1.5, [("s’il reste blanc, le liquide", LG), ("ne contient pas d’eau.", LG)])
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = ""
    pan = [(0.0, 3.8), (3.5, 3.8), (0.0, 0.0), (3.5, 0.0)]
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pan
    s += _c.buchette(x1, y1 + 0.4, "enflammee")
    s += _c.buchette(x2, y2 + 0.4, "incandescente")
    for dy in (0.3, 0.48, 0.66):
        s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=1.3mm]}}] ({f(x2 - 0.9)},{f(y2 + dy + 0.1)}) -- ({f(x2 - 0.3)},{f(y2 + dy)});\n"
    s += _c.tube(x3, y3 + 0.25, None, h=2.0) + _c.buchette(x3, y3 + 0.9, "incandescente")
    s += _c.tube(x4, y4 + 0.25, None, h=2.0) + _c.buchette(x4, y4 + 0.9, "enflammee")
    s += noeud(x1, y1 + 0.15, "1. allumer\\\\la bûchette", "leg", "north")
    s += noeud(x2, y2 + 0.15, "2. souffler :\\\\un point rouge", "leg", "north")
    s += noeud(x3, y3 + 0.15, "3. l’introduire\\\\dans le tube", "leg", "north")
    s += noeud(x4, y4 + 0.15, "4. elle se rallume :\\\\dioxygène", LV, "north")
    s += noeud(x3 + 0.35, y3 + 1.15, "gaz\\\\recueilli", LG, "west")
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    s = _c.tube(0, 0, CHAUX, 1.0, h=2.0) + _c.tube(2.9, 0, CHAUX, 1.0, h=2.0, trouble=True)
    s += "\\draw[otOrange!70,line width=2.2pt,rounded corners=3pt] (2.95,0.3) -- (2.95,2.4) -- (3.35,2.8);\n"
    s += _c.bulles(2.95, 0.3, 0.6, 4, 2, 0.2)
    s += noeud(3.35, 2.88, "on souffle\\\\l’air expiré", "leg", "south")
    s += fleche(0.5, 1.0, 2.35, 1.0, "flN")
    s += noeud(0, -0.06, "eau de chaux\\\\limpide", "leg", "north")
    s += noeud(2.9, -0.06, "elle\\\\se trouble", LV, "north")
    s += notes(-1.1, -1.1, [("l’air expiré contient", LV), ("du dioxyde de carbone.", LV)])
    return fig(s)


FIGURES["b3_corrige"] = b3()


def b4():
    lignes = [["transformation", "type"], ["le beurre fond", "physique"], ["une pomme brunit", "chimique"],
              ["un feu d’artifice", "chimique"], ["le magnésium brûle", "chimique"]]
    t, w, b = tableau(lignes, [3.6, 2.4], h=0.55, verts={(1, 0), (1, 1)})
    t += notes(0, b - 0.2, [("refroidi, le beurre redevient solide :", LV), ("c’est toujours du beurre.", LV)])
    return fig(t)


FIGURES["b4_corrige"] = b4()


def b5():
    s = _c.becher(0, 0, [(1.0, EAU)], larg=1.4, haut=1.6)
    s += "\\filldraw[fill=otInk!8,draw=otInk!55,line width=0.5pt] (-0.35,0.04) rectangle (0.2,0.36);\n"
    s += _c.bulles(-0.05, 0.4, 0.55, 5, 9, 0.5)
    s += _c.fumee(0, 1.15, larg=1.1, haut=1.0)
    s += noeud(0, -0.06, "glace\\\\carbonique", "leg", "north")
    s += boite_t(3.4, 2.1, "dioxyde de carbone\\\\solide", 3.7, h=0.9)
    s += boite_t(3.4, 0.4, "dioxyde de carbone\\\\gazeux", 3.7, h=0.9, vert=True)
    s += fleche(3.4, 1.6, 3.4, 0.9, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
    s += noeud(3.55, 1.25, "changement\\\\d’état", "cel", "west")
    s += notes(-0.9, -0.95, [("même espèce avant et après :", LV), ("transformation physique.", LV),
                             ("bulles : un signe, pas une preuve.", LO)])
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : la masse se conserve, la rouille
def c1():
    m = D["c1"]
    s = erlen(0, 0.63) + _c.balance(0, 0, f"${fr(m)}$ g", "au début")
    s += erlen(3.6, 0.63, gonfle=True, craie=0.55) + _c.balance(3.6, 0, f"${fr(m)}$ g", "à la fin")
    s += fleche(1.1, 1.3, 2.5, 1.3, "flN")
    s += notes(-1.0, -0.55, [("flacon fermé : rien n’entre, rien ne sort ;", LV), ("la masse totale reste la même.", LV)])
    return fig(s)


def c2(corrige):
    m0, m1 = D["c2"]
    s = becher_craie(0, 0.63, debut=True, gaz=corrige) + _c.balance(0, 0, f"${fr(m0)}$ g", "au début")
    s += becher_craie(3.6, 0.63, debut=False) + _c.balance(3.6, 0, f"${fr(m1)}$ g", "à la fin")
    s += fleche(1.1, 1.3, 2.5, 1.3, "flN")
    if corrige:
        s += noeud(0.4, 2.3, "gaz qui\\\\s’échappe", LG, "west")
        s += notes(-1.0, -0.55, [(f"gaz échappé : ${fr(m0)} - {fr(m1)} = {fr(m0 - m1)}$ g", LV),
                                 ("il est dans l’air, pas disparu.", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)


def c3():
    mg, ox = D["c3"]
    s = "\\draw[otInk!55,line width=1.4pt,rounded corners=1pt] (-0.4,0.72) -- (-0.2,0.86) -- (0.0,0.72) -- (0.2,0.86) -- (0.4,0.72);\n"
    s += _c.balance(0, 0, f"${fr(mg, 2)}$ g", "magnésium")
    s += "\\filldraw[fill=white,draw=otInk!45,line width=0.5pt] (3.6,0.64) .. controls (3.75,0.95) and (4.25,0.95) .. (4.4,0.64) -- cycle;\n"
    s += _c.balance(4.0, 0, f"${fr(ox, 2)}$ g", "oxyde de\\\\magnésium")
    s += fleche(1.1, 1.0, 2.9, 1.0, "flN")
    s += noeud(2.0, 1.1, "$+$ dioxygène\\\\de l’air", LV, "south")
    s += notes(-1.0, -0.95, [("dioxygène de l’air fixé :", LV), (f"${fr(ox, 2)} - {fr(mg, 2)} = {fr(ox - mg, 2)}$ g ;", LV),
                             (f"réactifs : ${fr(mg, 2)} + {fr(ox - mg, 2)} = {fr(ox, 2)}$ g", LV), ("$=$ masse du produit : conservée.", LV)])
    return fig(s)


FIGURES["c3_corrige"] = c3()


def c4():
    lignes = [["situation", "eau", "air", "rouille"],
              ["dehors,\\\\sous la pluie", "oui", "oui", "vite"],
              ["dans un bocal\\\\d’huile", "non", "non", "non"],
              ["sous vide,\\\\bien sèche", "non", "non", "non"],
              ["tiroir sec", "très peu", "oui", "très\\\\lente"]]
    t, w, b = tableau(lignes, [2.6, 1.75, 1.1, 1.4], hs=[0.5, 0.9, 0.9, 0.9, 0.9], verts={(1, j) for j in range(4)})
    t += notes(0, b - 0.2, [("il faut à la fois de l’eau et de l’air.", LV)])
    return fig(t)


FIGURES["c4_corrige"] = c4()


def c5():
    s = "\\filldraw[fill=red!55,draw=red!45!black,line width=0.4pt] (0,-0.14) rectangle (5.4,0);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] (0,0) rectangle (5.4,0.4);\n"
    s += "\\filldraw[fill=red!55,draw=red!45!black,line width=0.4pt] (0,0.4) rectangle (2.6,0.54);\n"
    s += "\\filldraw[fill=red!55,draw=red!45!black,line width=0.4pt] (3.0,0.4) rectangle (5.4,0.54);\n"
    s += f"\\fill[{ROUILLE}] (2.6,0.3) rectangle (3.0,0.42);\n"
    for dx in (2.68, 2.8, 2.92):
        s += f"\\fill[brown!75!black] ({f(dx)},0.36) circle (0.03);\n"
    for x, y in ((0.5, 1.0), (1.1, 1.3), (1.7, 0.95), (2.3, 1.3), (2.8, 0.95)):
        s += f"\\fill[cyan!50!black] ({f(x)},{f(y)}) circle (0.05);\n\\fill[cyan!50!black] ({f(x - 0.05)},{f(y + 0.01)}) -- ({f(x)},{f(y + 0.13)}) -- ({f(x + 0.05)},{f(y + 0.01)}) -- cycle;\n"
    s += rappel(2.95, 0.5, 3.45, 1.0) + noeud(3.45, 1.0, "rayure : le fer\\\\à nu rouille", LV, "south west")
    s += rappel(5.4, 0.2, 5.7, 0.2) + noeud(5.72, 0.2, "fer", "leg", "west")
    s += rappel(0.8, -0.14, 0.8, -0.45) + noeud(0.0, -0.47, "peinture : isole le fer\\\\de l’air et de l’eau", LV + ",align=left", "north west")
    s += notes(0.0, -1.35, [("rouille : fer $+$ dioxygène", LV), ("$\\rightarrow$ oxyde de fer, avec de l’eau ;", LV),
                            ("la rouille fixe du dioxygène :", LV), ("l’objet devient plus lourd.", LV)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le réchaud du camp
def x_contexte():
    s = scene()
    s += noeud(0, -0.06, "réchaud à alcool (éthanol)", "leg", "north")
    s += rappel(-0.8, 1.75, -1.25, 1.75) + noeud(-1.3, 1.75, "casserole\\\\d’eau", "leg", "east")
    s += rappel(0.12, 0.85, 1.2, 0.85) + noeud(1.25, 0.85, "flamme\\\\bleue", "leg", "west")
    return fig(s)


FIGURES["x_contexte"] = x_contexte()


def x1():
    s = scene()
    s += noeud(0, -0.06, "réchaud à alcool", "leg", "north")
    s += rappel(0.12, 0.85, 1.2, 0.85) + noeud(1.25, 0.85, "flamme", LV, "west")
    for dx in (-0.45, 0.45):
        s += f"\\draw[agit] ({f(dx)},0.75) -- ({f(dx * 1.1)},1.25);\n"
    s += rappel(-0.53, 1.05, -1.25, 1.05) + noeud(-1.3, 1.05, "chaleur", LV, "east")
    s += notes(-2.2, -0.6, [("flamme et chaleur : signes", LV), ("d’une transformation chimique ;", LV),
                            ("l’eau qui bout : physique.", LG)])
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = bilan(["éthanol", "dioxygène de l’air"], ["à identifier"], lr=3.9, lp=2.4, gap=0.6, prod_vert=False)
    s += notes(0, -0.2, [("réactifs : l’éthanol et le dioxygène,", LV), ("consommés pendant la combustion.", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x2()


def x3():
    s = rechaud(0, 0)
    s += "\\draw[otInk!80,line width=1.1pt,rounded corners=2pt] (-0.75,2.05) -- (-0.75,1.35) -- (0.75,1.35) -- (0.75,2.05);\n"
    s += "\\draw[black!75,line width=3pt,line cap=round] (0.77,1.87) -- (1.5,2.0);\n"
    for x in (-0.5, -0.25, 0.0, 0.25, 0.5):
        s += f"\\fill[cyan!50!black] ({f(x)},1.27) circle (0.035);\n"
    s += noeud(0, 2.12, "casserole froide", "leg", "south")
    s += fleche(1.3, 0.75, 2.5, 0.75, "flN") + noeud(1.9, 0.85, "gouttes", LN, "south")
    s += _c.coupelle_poudre(3.4, 0.5, SULF_BLEU)
    s += noeud(3.4, 0.44, "sulfate de cuivre\\\\anhydre : bleu", LV, "north")
    s += notes(-1.0, -0.55, [("le liquide contient de l’eau :", LV), ("la combustion forme de l’eau.", LV)])
    return fig(s)


FIGURES["x3_corrige"] = x3()


def x4():
    pan = [(0.0, 3.4), (3.5, 3.4), (0.0, 0.0), (3.5, 0.0)]
    (x1_, y1), (x2_, y2), (x3_, y3), (x4_, y4) = pan
    s = rechaud(x1_, y1 + 0.25) + bocal(x1_, y1 + 1.55, retourne=True)
    s += bocal(x2_, y2 + 0.25, couvercle=True)
    s += bocal(x3_, y3 + 0.25, couvercle=True, liq=CHAUX)
    s += f"\\draw[agit] ({f(x3_ - 0.75)},{f(y3 + 0.5)}) arc[start angle=200,end angle=160,radius=1.2];\n"
    s += f"\\draw[agit] ({f(x3_ + 0.75)},{f(y3 + 0.5)}) arc[start angle=-20,end angle=20,radius=1.2];\n"
    s += bocal(x4_, y4 + 0.25, couvercle=True, liq=CHAUX, trouble=True)
    s += noeud(x1_, y1 + 0.15, "1. bocal retourné\\\\au-dessus\\\\de la flamme", "leg", "north")
    s += noeud(x2_, y2 + 0.15, "2. le boucher\\\\aussitôt", "leg", "north")
    s += noeud(x3_, y3 + 0.15, "3. eau de chaux,\\\\agiter", "leg", "north")
    s += noeud(x4_, y4 + 0.15, "4. elle se trouble :\\\\dioxyde de carbone", LV, "north")
    return fig(s)


FIGURES["x4_corrige"] = x4()


def x5():
    s = _c.becher(0, 0, [(0.9, EAU)], larg=1.2, haut=1.4)
    s += "\\draw[otInk!60,line width=1.6pt,line cap=round] (0.95,2.15) -- (0.35,1.85);\n"
    s += f"\\filldraw[fill={CAFE},draw=otInk!60,line width=0.5pt] (0.18,1.8) ellipse (0.2 and 0.09);\n"
    for x, y in ((0.12, 1.55), (0.2, 1.38), (0.08, 1.22), (0.18, 1.05)):
        s += f"\\fill[brown!65!black] ({f(x)},{f(y)}) circle (0.03);\n"
    s += _c.becher(3.4, 0, [(0.9, CAFE)], larg=1.2, haut=1.4)
    s += fleche(0.8, 0.7, 2.6, 0.7, "flN")
    s += noeud(0, -0.06, "eau chaude\\\\$+$ café soluble", "leg", "north")
    s += noeud(3.4, -0.06, "eau brune :\\\\café dissous", "leg", "north")
    s += notes(-1.2, -1.05, [("dissolution : pas d’espèce nouvelle,", LV), ("c’est une transformation physique ;", LV),
                             ("l’eau évaporée, le café reste.", LG)])
    return fig(s)


FIGURES["x5_corrige"] = x5()


def x6():
    s = rechaud(0, 0)
    for dx in (-0.2, 0.0, 0.2):
        s += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({f(dx)},1.2) -- ({f(dx * 1.8)},1.95);\n"
    s += noeud(0.45, 1.65, "produits gazeux :\\\\ils partent\\\\dans l’air", "leg", "west")
    s += fleche(-1.35, 0.75, -0.4, 0.75, "flN")
    s += noeud(-1.4, 0.75, "dioxygène\\\\de l’air", LN, "east")
    s += noeud(0, -0.06, "réchaud", "leg", "north")
    s += notes(-3.0, -0.6, [("récipient ouvert : la balance ne pèse", LV), ("ni les gaz partis, ni le dioxygène pris ;", LV),
                            ("les produits pèsent plus de $46$ g.", LV)])
    return fig(s)


FIGURES["x6_corrige"] = x6()


def x7():
    e, o, co2, h2o = D["x7"]
    s = vchaine([f"${e}$ g d’éthanol $+$ ${o}$ g de dioxygène", f"réactifs : ${e} + {o} = {e + o}$ g", f"produits : ${e + o}$ g"],
                ["on additionne", "rien ne se perd"], larg=6.0)
    s += notes(-3.0, bas_chaine(3) - 0.2, [(f"soit ${co2}$ g de dioxyde de carbone", LG), (f"et ${h2o}$ g d’eau.", LG)])
    return fig(s)


FIGURES["x7_corrige"] = x7()


def x8():
    fe, o2 = D["x8"]
    s = vchaine([f"${fr(fe, 2)}$ g de fer $+$ ${fr(o2, 2)}$ g de dioxygène", f"${fr(fe, 2)} + {fr(o2, 2)} = {fr(fe + o2, 2)}$ g",
                 f"rouille : ${fr(fe + o2, 2)}$ g"], ["on additionne", "rien ne se perd"], larg=6.0)
    s += notes(-3.0, bas_chaine(3) - 0.2, [("fer $+$ dioxygène $\\rightarrow$ oxyde de fer ;", LV),
                                           ("la rouille pèse plus que le fer :", LG), ("elle contient le dioxygène fixé.", LG)])
    return fig(s)


FIGURES["x8_corrige"] = x8()
