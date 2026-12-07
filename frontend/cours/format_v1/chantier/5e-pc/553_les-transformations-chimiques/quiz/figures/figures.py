# -*- coding: utf-8 -*-
r"""Figures du quiz « Les transformations chimiques » (physique-chimie 5e, notion 553).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : tubes à essai, bulles, eau de chaux limpide ou troublée, tube à
dégagement, bouchon, flacon de dioxygène, cuillère à combustion et charbon de bois, balance, coupelle de sulfate de
cuivre anhydre, flamme.
Rigueur : réactifs à gauche de la flèche, produits à droite (carbone + dioxygène → dioxyde de carbone) ; l'eau de chaux
se trouble au contact du dioxyde de carbone, le sulfate de cuivre anhydre bleuit au contact de l'eau ; le charbon brûle
plus vivement dans le dioxygène que dans l'air ; masse consommée = différence des pesées ; nuage du seau = eau
(vaporisation puis liquéfaction). Énoncés et contexte sans vert et sans la réponse ; vert foncé = réponses ;
orange = pièges.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig553_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG, LN, LB, LR, L = "legG", "legN", "legB", "legR", "leg"
EAU, VINAIGRE, CHAUX, TROUBLE = _c.EAU_C, _c.VINAIGRE_C, _c.CHAUX_C, _c.TROUBLE_C
ROUILLE, BLEU_CU = _c.ROUILLE, _c.BLEU_CU
INCOLORE, JAUNE_L, JAUNE_S = "otInk!3", "yellow!22", "yellow!70!orange"
tikz, lab, fleche, rep, surface = _c.tikz, _c.lab, _c.fleche, _c.rep, _c.surface
balance2, becher2, bouteille, tube_v, bulles, points = _c.balance2, _c.becher2, _c.bouteille, _c.tube_v, _c.bulles, _c.points
chaux, degagement, bouchon, flacon_o2, cuillere_comb, charbon = _c.chaux, _c.degagement, _c.bouchon, _c.flacon_o2, _c.cuillere_comb, _c.charbon
flamme, coupelle_cu, verre = _c.flamme, _c.coupelle_cu, _c.verre

# Données relues par verif_quiz.py
D = {
    "a3": {"avant": 3.2, "apres": 1.4},                          # g de coquille
    "b3": [("un feu d’artifice qui éclate", True), ("une flaque qui s’évapore", False),
           ("du sirop de grenadine dans l’eau", False), ("une pâte à pizza qui dore au four", True),
           ("un sorbet qui fond dans sa coupe", False), ("une allumette qui s’enflamme", True)],
    "x": {"debit": 2.5, "duree": 7},                             # kg de charbon par heure, h
    "bilan": (("carbone", "dioxygène"), ("dioxyde de carbone",)),
}
GEOM = {}


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def fr(v):
    return f"{v:g}".replace(".", "{,}")


def tab(lignes, larg, h=0.56, verts=(), oranges=(), x0=0.0, y0=0.0):
    """Tableau : en-tête et première colonne bleutés ; cases vertes (réponses) ou orange (pièges)."""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            xa, xb, ya, yb = xs[j], xs[j + 1], y0 - h * i, y0 - h * (i + 1)
            if (i, j) in verts:
                fill, st = "otGreen!16", LV
            elif (i, j) in oranges:
                fill, st = "otOrange!14", LO
            elif i == 0:
                fill, st = "otNavy!8", LN
            elif j == 0:
                fill, st = "otNavy!8", L
            else:
                fill, st = "white", L
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] {P(xa, yb)} rectangle {P(xb, ya)};\n"
            if t:
                s += f"\\node[{st}] at {P((xa + xb) / 2, (ya + yb) / 2)} {{{t}}};\n"
    return s, xs, y0 - h * len(lignes)


def num_v(x, y, n):
    """Numéro vert dans un rond (corrigés)."""
    return (f"\\node[circle,draw=otGreenDark,line width=0.7pt,fill=white,inner sep=0.6pt,minimum size=0.42cm,"
            f"font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont,text=otGreenDark] at {P(x, y)} {{{n}}};\n")


def fleches_prop(xs, y_haut, y_bas, txt):
    x1, x2 = (xs[1] + xs[2]) / 2, (xs[2] + xs[3]) / 2
    s = f"\\draw[flV] {P(x1, y_haut + 0.06)} to[bend left=40] {P(x2, y_haut + 0.06)};\n"
    s += lab((x1 + x2) / 2, y_haut + 0.32, txt, LV, "south")
    s += f"\\draw[flV] {P(x1, y_bas - 0.06)} to[bend right=40] {P(x2, y_bas - 0.06)};\n"
    s += lab((x1 + x2) / 2, y_bas - 0.32, txt, LV, "north")
    return s


def bilan(items, titres, cols, larg=2.3, gap=0.75, h=1.05, x0=0.0, y0=0.0):
    """Cadres reliés par une flèche : réactifs à gauche, produits à droite."""
    s = ""
    for k, (t, c, st) in enumerate(zip(items, cols, (LN, LV))):
        x = x0 + k * (larg + gap)
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] {P(x, y0)} rectangle {P(x + larg, y0 + h)};\n"
        s += lab(x + larg / 2, y0 + h / 2, t, st if c == VD else L, "center") + lab(x + larg / 2, y0 + h + 0.08, titres[k], LN, "south")
    s += fleche(x0 + larg + 0.1, y0 + h / 2, x0 + larg + gap - 0.1, y0 + h / 2, "flN")
    return s


BILAN_T = ["carbone\\\\$+$ dioxygène", "dioxyde\\\\de carbone"]   # réactifs à gauche, produit à droite


def vapeur(x, y, n=3, dx=0.3):
    s = ""
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * dx
        s += (f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] {P(xx, y)} .. controls {P(xx + 0.12, y + 0.18)} and "
              f"{P(xx - 0.12, y + 0.32)} .. {P(xx, y + 0.5)};\n")
    return s


# ====================================================================== a1 : le solide jaune
def tube_jaune(x, y, graine=4):
    s = tube_v(x, y, [(0.14, JAUNE_S), (0.86, JAUNE_L)])
    return s + points(x - 0.16, y + 0.2, x + 0.16, y + 0.92, 22, graine, JAUNE_S, 0.03)


def solide_jaune(cor=False):
    s = tube_v(0.0, 0.0, [(0.7, INCOLORE)]) + tube_v(0.9, 0.0, [(0.7, INCOLORE)]) + lab(0.45, 0.95, "$+$", LN, "center")
    s += fleche(1.45, 1.0, 2.35, 1.0, "flN") + tube_jaune(2.9, 0.0)
    s += lab(0.45, -0.15, "deux solutions\\\\incolores", L, "north") + lab(2.9, -0.15, "aussitôt\\\\après", L, "north")
    if cor:
        s += rep(3.1, 0.1, 3.55, 1.25, "un solide jaune\\\\apparaît :\\\\nouvelle substance", "west", LV)
    return tikz(s)


FIGURES["a1_enonce"] = solide_jaune()
FIGURES["a1_corrige"] = solide_jaune(True)

# ====================================================================== a2 : le bilan de la combustion
FIGURES["a2_enonce"] = tikz(_c.combustion(), rep(0.5, 1.4, 1.0, 1.6, "dioxygène", "west"), rep(0.12, 1.0, 1.0, 0.85, "charbon de bois", "west"))
_R, _PR = D["bilan"]
FIGURES["a2_corrige"] = tikz(bilan(BILAN_T, ("réactifs", "produit"), ("otNavy", VD), larg=2.7, gap=0.9),
                             lab(3.15, -0.2, "le bilan écrit à l’envers est faux", LO, "north"))

# ====================================================================== a3 : la coquille d'œuf
def coquille(x, y, r=0.38, abimee=False):
    st = "dash pattern=on 2pt off 1pt" if abimee else "solid"
    return (f"\\filldraw[fill=yellow!6,draw=otInk!60,line width=0.7pt,{st}] {P(x - r, y + 0.8 * r)} arc[start angle=180,end angle=360,"
            f"x radius={r},y radius={0.8 * r}] -- cycle;\n")


def coquille_a3(cor=False):
    d = D["a3"]
    s = balance2(0.0, 0.0, f"${fr(d['avant'])}$ g") + coquille(0.0, 0.88)
    xb = 2.35
    s += f"\\fill[{VINAIGRE}] {P(xb - 0.47, 0.03)} rectangle {P(xb + 0.47, 0.95)};\n" + surface(xb - 0.47, xb + 0.47, 0.95)
    s += coquille(xb, 0.08, 0.3) + bulles(xb, 0.25, 0.6, 6, 3, 0.5) + becher2(xb, 0.0, 0, EAU, 1.0, 1.2)
    s += balance2(4.7, 0.0, f"${fr(d['apres'])}$ g") + coquille(4.7, 0.88, 0.26, True)
    s += lab(0.0, -0.15, "avant", L, "north") + lab(xb, -0.15, "une nuit dans\\\\le vinaigre", L, "north") + lab(4.7, -0.15, "après", L, "north")
    if cor:
        r = round(d["avant"] - d["apres"], 1)
        GEOM["a3"] = r
        s += lab(2.35, -1.05, f"${fr(d['avant'])} - {fr(d['apres'])} = {fr(r)}$ g de coquille consommés", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = coquille_a3()
FIGURES["a3_corrige"] = coquille_a3(True)


# ====================================================================== a4 : le gaz du bicarbonate
def pot(x, y, txt_n=False):
    s = f"\\filldraw[fill=white,draw=otInk!65,line width=0.7pt,rounded corners=2pt] {P(x - 0.35, y)} rectangle {P(x + 0.35, y + 0.6)};\n"
    s += f"\\filldraw[fill=otNavy!30,draw=otInk!65,line width=0.6pt] {P(x - 0.38, y + 0.6)} rectangle {P(x + 0.38, y + 0.75)};\n"
    s += _c.cristaux(x - 0.25, y + 0.06, x + 0.25, y + 0.3, 18, 7, 0.025)
    return s


def tube_coude(x, y):
    """Bouchon muni d'un tube à dégagement coudé, posé seul."""
    return bouchon(x, y) + degagement(f"{P(x, y + 0.05)} -- {P(x, y + 0.5)} -- {P(x + 0.8, y + 0.5)} -- {P(x + 0.8, y + 0.1)}")


def materiel_a4():
    y1 = 2.8
    s = tube_v(0.0, y1, [], h=1.8) + lab(0.0, y1 - 0.15, "tube\\\\à essai", L, "north")
    s += pot(2.1, y1) + lab(2.1, y1 - 0.15, "bicarbonate\\\\de soude", L, "north")
    s += bouteille(4.2, y1, 0.75, VINAIGRE, h=1.4, w=0.6) + lab(4.2, y1 - 0.15, "vinaigre", L, "north")
    s += tube_coude(0.6, 0.2) + lab(1.0, -0.15, "bouchon et tube\\\\à dégagement", L, "north")
    s += chaux(3.6, 0.0, h=1.5) + lab(3.6, -0.15, "eau de\\\\chaux", L, "north")
    return tikz(s)


def montage_a4():
    s = tube_v(0.0, 0.0, [(0.08, "white"), (0.7, VINAIGRE)]) + _c.cristaux(-0.17, 0.04, 0.17, 0.14, 12, 9, 0.025)
    s += bulles(0.0, 0.15, 0.55, 5, 6, 0.3) + bouchon(0.0, 2.0)
    s += chaux(3.2, 0.0, True, bulles_=4, graine=7)
    s += degagement("(0.0,1.9) -- (0.0,2.55) -- (3.2,2.55) -- (3.2,0.45)")
    s += num_v(-0.55, 0.2, 1) + num_v(-0.55, 2.0, 2) + num_v(1.6, 2.95, 3) + num_v(3.75, 0.6, 4)
    s += lab(0.0, -0.15, "bicarbonate\\\\et vinaigre", L, "north")
    s += lab(3.2, -0.15, "elle se trouble :\\\\dioxyde de carbone", LV, "north")
    return tikz(s)


FIGURES["a4_enonce"] = materiel_a4()
FIGURES["a4_corrige"] = montage_a4()


# ====================================================================== a5 : dans l'air ou dans le dioxygène
def braise_faible(x, y, r=0.16):
    return charbon(x, y, "noir", r) + f"\\fill[red!75!orange] {P(x, y)} ellipse ({0.45 * r:.3f} and {0.3 * r:.3f});\n"


def air_o2(cor=False):
    xo, xc = 2.7, 5.4
    s = f"\\draw[otInk!70,line width=1.1pt] {P(0.0, 2.45)} -- {P(0.0, 0.9)};\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] {P(-0.24, 0.93)} arc[start angle=180,end angle=360,radius=0.24] -- cycle;\n"
    s += braise_faible(0.0, 0.97) if cor else charbon(0.0, 0.97, "noir")
    s += flacon_o2(xo, 0.0) + cuillere_comb(xo, 2.45, 0.85, "vive" if cor else "noir")
    s += f"\\draw[otInk!70,line width=1.6pt] {P(xo - 0.3, 2.05)} -- {P(xo + 0.3, 2.05)};\n"
    s += flacon_o2(xc, 0.0, chaux_=True, trouble=True) + f"\\draw[otInk!70,line width=1.6pt] {P(xc - 0.3, 2.05)} -- {P(xc + 0.3, 2.05)};\n"
    if cor:
        s += lab(0.0, -0.15, "dans l’air :\\\\il rougeoie\\\\lentement", LO, "north")
        s += lab(xo, -0.15, "dans le\\\\dioxygène :\\\\il brûle\\\\vivement", LV, "north")
        s += lab(xc, -0.15, "eau de chaux\\\\troublée :\\\\dioxyde\\\\de carbone", LV, "north")
    else:
        s += lab(0.0, -0.15, "dans l’air", L, "north") + lab(xo, -0.15, "dans un flacon\\\\de dioxygène", L, "north")
        s += lab(xc, -0.15, "ensuite :\\\\eau de chaux\\\\agitée", L, "north")
    return tikz(s)


FIGURES["a5_enonce"] = air_o2()
FIGURES["a5_corrige"] = air_o2(True)


# ====================================================================== b1 : la banane qui brunit
def rondelles(x, y, brune=False):
    fill = "brown!45!orange!55" if brune else "yellow!15"
    s = f"\\filldraw[fill=white,draw=otInk!55,line width=0.7pt] {P(x, y)} ellipse (0.95 and 0.22);\n"
    for dx in (-0.5, 0.0, 0.5):
        s += f"\\filldraw[fill={fill},draw=yellow!50!brown,line width=0.6pt] {P(x + dx, y + 0.1)} ellipse (0.24 and 0.12);\n"
        s += f"\\fill[brown!60!black] {P(x + dx - 0.05, y + 0.1)} circle (0.015) {P(x + dx + 0.05, y + 0.11)} circle (0.015) {P(x + dx, y + 0.06)} circle (0.015);\n"
    return s


def banane(cor=False):
    s = rondelles(0.0, 0.0) + rondelles(2.9, 0.0, True) + fleche(1.1, 0.1, 1.8, 0.1, "flN") + lab(1.45, 0.18, "$1$ h", LN, "south")
    s += lab(0.0, -0.35, "au début :\\\\jaune pâle", L, "north") + lab(2.9, -0.35, "une heure plus tard :\\\\brune", L, "north")
    if cor:
        s += lab(1.45, -1.25, "une nouvelle substance brune :\\\\transformation chimique", LV, "north")
    return tikz(s)


FIGURES["b1_enonce"] = banane()
FIGURES["b1_corrige"] = banane(True)


# ====================================================================== b2 : la chaîne rouillée
def chaine(x, y, rouille=False, n=5):
    col, bord = (ROUILLE, "brown!60!black") if rouille else ("otInk!25", "otInk!70")
    s = ""
    for k in range(n):
        xx = x + 0.36 * k
        s += f"\\draw[{bord},line width=2.2pt,rounded corners=2.5pt] {P(xx, y - 0.1)} rectangle {P(xx + 0.46, y + 0.1)};\n"
        s += f"\\draw[{col},line width=1.2pt,rounded corners=2.5pt] {P(xx, y - 0.1)} rectangle {P(xx + 0.46, y + 0.1)};\n"
    if rouille:
        s += points(x, y - 0.25, x + 0.36 * n, y - 0.15, 10, 3, "orange!60!brown", 0.025)
    return s


def chaine_b2(cor=False):
    s = chaine(0.0, 0.0) + chaine(3.0, 0.0, True)
    s += lab(0.95, -0.4, "chaîne neuve", L, "north") + lab(3.95, -0.4, "après l’hiver dehors", L, "north")
    if cor:
        s += lab(0.95, 0.25, "fer, gris", LV, "south") + lab(3.95, 0.25, "rouille, orange :\\\\nouvelle substance", LV, "south")
        s += lab(2.45, -1.0, "le fer s’est transformé au contact de l’eau et de l’air", LV, "north")
    return tikz(s)


FIGURES["b2_enonce"] = chaine_b2()
FIGURES["b2_corrige"] = chaine_b2(True)

# ====================================================================== b3 : six situations
_l3 = [["n°", "situation"]] + [[str(k + 1), t] for k, (t, _) in enumerate(D["b3"])]
FIGURES["b3_enonce"] = tikz(tab(_l3, [0.7, 6.0], h=0.55)[0])
_l3c = [["n°", "nouvelle substance ?", "donc"]]
_ph = {1: "changement d’état", 2: "mélange", 4: "changement d’état"}
for k, (t, chim) in enumerate(D["b3"]):
    _l3c.append([str(k + 1), "oui" if chim else "non", "chimique" if chim else _ph[k]])
GEOM["b3"] = sum(1 for _, chim in D["b3"] if chim)
FIGURES["b3_corrige"] = tikz(tab(_l3c, [0.7, 3.7, 3.6], h=0.55, verts={(k + 1, j) for k, (_, ch) in enumerate(D["b3"]) if ch for j in (1, 2)})[0],
                             lab(4.0, -4.05, f"${GEOM['b3']}$ transformations chimiques", LV, "north"))


# ====================================================================== b4 : quatre observations
def casserole(x, y):
    s = f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] {P(x - 0.6, y - 0.18)} rectangle {P(x + 0.6, y)};\n"
    s += f"\\fill[red!60] {P(x - 0.4, y - 0.05)} rectangle {P(x + 0.4, y)};\n"
    s += f"\\fill[{EAU}] {P(x - 0.42, y + 0.05)} rectangle {P(x + 0.42, y + 0.5)};\n" + surface(x - 0.42, x + 0.42, y + 0.5)
    s += bulles(x, y - 0.02, 0.4, 5, 8, 0.6)
    s += f"\\draw[otInk!80,line width=1.0pt] {P(x - 0.46, y + 0.7)} -- {P(x - 0.46, y + 0.02)} -- {P(x + 0.46, y + 0.02)} -- {P(x + 0.46, y + 0.7)};\n"
    s += f"\\draw[black!75,line width=2.5pt,line cap=round] {P(x + 0.48, y + 0.6)} -- {P(x + 0.95, y + 0.66)};\n"
    return s


def cloture(x, y):
    s = ""
    for k in range(4):
        xx = x - 0.45 + 0.3 * k
        s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.5pt] {P(xx - 0.05, y)} rectangle {P(xx + 0.05, y + 1.2)};\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.5pt] {P(x - 0.6, y + 0.85)} rectangle {P(x + 0.6, y + 0.95)};\n"
    s += f"\\fill[{ROUILLE}] {P(x - 0.05, y + 0.85)} ellipse (0.3 and 0.12);\n"
    return s


XB4 = (0.0, 2.0, 4.0, 6.0)


def observations(cor=False):
    s = chaux(XB4[0], 0.0, True, graine=5, bulles_=3) + degagement(f"{P(XB4[0] - 0.7, 2.3)} -- {P(XB4[0], 2.3)} -- {P(XB4[0], 0.5)}")
    s += coupelle_cu(XB4[1], 0.35, True) + casserole(XB4[2], 0.18) + cloture(XB4[3], 0.0)
    noms = ("eau de chaux\\\\et un gaz", "sulfate\\\\de cuivre\\\\anhydre", "eau sur\\\\le feu", "clôture\\\\en fer")
    for x, t in zip(XB4, noms):
        s += lab(x, -0.15, t, L, "north")
    if cor:
        for x, t in zip(XB4, ("dioxyde de\\\\carbone", "eau", "vapeur d’eau", "rouille")):
            s += lab(x, -1.6, t, LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = observations()
FIGURES["b4_corrige"] = observations(True)


# ====================================================================== b5 : le cahier de Lucas
def cahier(cor=False):
    """Quatre croquis en deux rangées : eau qui bout, sucre dans l'eau ; eau de chaux, charbon qui brûle."""
    yh, dx = (4.0 if cor else 2.9), 3.2
    s = casserole(0.0, yh + 0.18) + verre(dx, yh, EAU, 0.6, 0.8, 0.95) + _c.cristaux(dx - 0.3, yh + 0.95, dx + 0.3, yh + 1.15, 8, 4, 0.025)
    s += chaux(0.0, 0.0, cor, h=1.5, graine=6)
    s += f"\\draw[otInk!70,line width=1.1pt] {P(dx, 1.6)} -- {P(dx, 0.4)};\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] {P(dx - 0.24, 0.43)} arc[start angle=180,end angle=360,radius=0.24] -- cycle;\n"
    s += charbon(dx, 0.47, "vive")
    pos = ((0.0, yh), (dx, yh), (0.0, 0.0), (dx, 0.0))
    for (x, y), t in zip(pos, ("eau qui bout", "sucre dans\\\\l’eau", "eau de chaux", "charbon\\\\qui brûle")):
        s += lab(x, y - 0.15, t, L, "north")
    if cor:
        for (x, y), t in zip(pos, ("vapeur d’eau :\\\\pas chimique", "toujours\\\\du sucre",
                                   "se trouble, sans\\\\devenir du dioxyde\\\\de carbone", "il se transforme\\\\en dioxyde\\\\de carbone")):
            s += lab(x, y - 1.0, t, LV, "north")
    return tikz(s)


FIGURES["b5_enonce"] = cahier()
FIGURES["b5_corrige"] = cahier(True)


# ====================================================================== épreuve : la forge d'Armand
def foyer(x, y, vif=False):
    s = f"\\filldraw[fill=brown!45!red!35,draw=brown!50!black,line width=0.7pt] {P(x - 0.9, y)} rectangle {P(x + 0.9, y + 0.7)};\n"
    for yy in (0.23, 0.47):
        s += f"\\draw[brown!50!black,line width=0.4pt] {P(x - 0.9, y + yy)} -- {P(x + 0.9, y + yy)};\n"
    g = random.Random(3)
    for k in range(7):
        xx = x - 0.65 + 0.21 * k
        s += charbon(xx, y + 0.82 + 0.05 * (k % 2), "vive" if (vif or k % 2 == 0) else "noir", 0.11 if not vif else 0.12)
    return s


def soufflet(x, y, air=True, st="flG"):
    s = (f"\\filldraw[fill=brown!55!orange!60,draw=brown!50!black,line width=0.7pt,line join=round] {P(x - 0.7, y + 0.35)} -- {P(x, y + 0.08)} -- "
         f"{P(x, y - 0.08)} -- {P(x - 0.7, y - 0.35)} -- cycle;\n")
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] {P(x, y - 0.05)} rectangle {P(x + 0.3, y + 0.05)};\n"
    s += f"\\draw[brown!50!black,line width=1.2pt] {P(x - 0.7, y + 0.35)} -- {P(x - 1.05, y + 0.45)} {P(x - 0.7, y - 0.35)} -- {P(x - 1.05, y - 0.45)};\n"
    if air:
        s += f"\\draw[{st}] {P(x + 0.35, y)} -- {P(x + 0.8, y + 0.15)};\n\\draw[{st}] {P(x + 0.35, y - 0.06)} -- {P(x + 0.8, y - 0.02)};\n"
    return s


def seau(x, y, nuage=True):
    s = f"\\fill[{EAU}] {P(x - 0.42, y + 0.03)} -- {P(x + 0.42, y + 0.03)} -- {P(x + 0.48, y + 0.6)} -- {P(x - 0.48, y + 0.6)} -- cycle;\n"
    s += surface(x - 0.48, x + 0.48, y + 0.6)
    s += f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(x - 0.55, y + 0.85)} -- {P(x - 0.45, y)} -- {P(x + 0.45, y)} -- {P(x + 0.55, y + 0.85)};\n"
    if nuage:
        for dx, dy, r in ((-0.25, 1.15, 0.2), (0.05, 1.3, 0.25), (0.32, 1.12, 0.18), (0.0, 1.05, 0.18)):
            s += f"\\filldraw[fill=white,draw=otInk!30,line width=0.5pt] {P(x + dx, y + dy)} circle ({r});\n"
    return s


def contexte():
    s = foyer(0.0, 0.0) + soufflet(-1.2, 0.85)
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] {P(0.1, 1.05)} rectangle {P(1.6, 1.15)};\n"
    s += f"\\fill[red!70!orange] {P(0.1, 1.05)} rectangle {P(0.55, 1.15)};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!65,line width=0.7pt] {P(-0.8, 2.0)} -- {P(0.8, 2.0)} -- {P(0.3, 2.5)} -- {P(0.3, 3.0)} -- {P(-0.3, 3.0)} -- {P(-0.3, 2.5)} -- cycle;\n"
    s += seau(3.0, 0.0)
    s += lab(0.0, -0.15, "foyer : charbon de bois", L, "north") + lab(-1.6, 1.35, "soufflet", L, "south")
    s += rep(1.3, 1.15, 1.75, 1.6, "barre de fer", "west") + lab(3.0, -0.15, "seau d’eau", L, "north")
    s += rep(0.3, 2.75, 0.75, 2.85, "cheminée", "west")
    return tikz(s)


FIGURES["x_contexte"] = contexte()
FIGURES["x1_corrige"] = tikz(bilan(["charbon de bois\\\\(carbone)\\\\$+$ dioxygène", "dioxyde\\\\de carbone\\\\$+$ cendres"], ("consommés", "nouvelles substances"),
                                   ("otNavy", VD), larg=3.0, gap=0.9, h=1.6),
                             lab(3.45, -0.2, "le charbon brûle : transformation chimique", LV, "north"))
FIGURES["x2_corrige"] = tikz(chaux(0.0, 0.0), lab(0.0, -0.15, "eau de chaux\\\\limpide", L, "north"),
                             fleche(0.45, 0.7, 2.15, 0.7, "flN"), lab(1.3, 0.78, "gaz de la\\\\cheminée", LN, "south"),
                             chaux(2.6, 0.0, True, graine=5), lab(2.6, -0.15, "elle se trouble :\\\\dioxyde de carbone", LV, "north"))
_X = D["x"]
GEOM["x3"] = round(_X["debit"] * _X["duree"], 2)
_t3, _xs3, _yb3 = tab([["durée (h)", "$1$", f"${_X['duree']}$"], ["charbon (kg)", f"${fr(_X['debit'])}$", f"${fr(GEOM['x3'])}$"]],
                      [2.4, 1.0, 1.1], verts={(1, 2)})
FIGURES["x3_corrige"] = tikz(_t3, fleches_prop(_xs3, 0.0, _yb3, f"$\\times {_X['duree']}$"),
                             lab(2.25, _yb3 - 0.8, f"${fr(_X['debit'])} \\times {_X['duree']} = {fr(GEOM['x3'])}$ kg de charbon consommés", LV, "north"))
FIGURES["x4_corrige"] = tikz(foyer(0.0, 0.0, True), soufflet(-1.2, 0.85, st="flV"), lab(-0.95, 1.35, "air : davantage\\\\de dioxygène", LV, "south"),
                             lab(0.0, -0.15, "braises plus vives", LV, "north"),
                             bilan(BILAN_T, ("réactifs", "produit"), ("otNavy", VD), larg=2.5, gap=0.9, x0=-2.95, y0=-2.4))


def seau_x5():
    s = seau(0.0, 0.0)
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] {P(-0.15, 0.25)} rectangle {P(-0.05, 1.0)};\n"
    s += vapeur(0.45, 0.7, 2, 0.2)
    s += rep(0.3, 0.35, 0.9, 0.35, "eau liquide", "west", LV) + rep(0.25, 1.35, 0.9, 1.5, "gouttelettes d’eau\\\\(nuage blanc)", "west", LV)
    s += lab(0.6, -0.15, "vaporisation puis liquéfaction :\\\\changements d’état, l’eau reste de l’eau", LV, "north")
    return tikz(s)


FIGURES["x5_corrige"] = seau_x5()
FIGURES["x6_corrige"] = tikz(tab([["changement", "retour possible ?"], ["charbon $\\to$ gaz et cendres", "non"], ["barre rouge $\\to$ grise", "oui"],
                                  ["eau $\\to$ vapeur $\\to$ eau", "oui"], ["barre tordue $\\to$ redressée", "oui"]], [5.0, 3.1], h=0.58,
                                 verts={(1, 0), (1, 1)})[0])
FIGURES["x7_corrige"] = tikz(tab([["phrase fausse", "correction"], ["« il fond »", "il brûle"], ["dioxyde de carbone\\\\« réactif »", "c’est un produit"],
                                  ["« l’eau de chaux devient\\\\du dioxyde de carbone »", "elle se trouble"], ["« disparu sans\\\\rien former »", "transformé en\\\\dioxyde de carbone"]],
                                 [4.4, 3.4], h=0.95, verts={(i, 1) for i in range(1, 5)})[0])


def lampe(x, y):
    s = f"\\filldraw[fill=yellow!30,draw=otInk!65,line width=0.7pt] {P(x, y + 0.75)} circle (0.42);\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] {P(x - 0.2, y)} rectangle {P(x + 0.2, y + 0.38)};\n"
    s += (f"\\draw[orange!80!red,line width=1.0pt] {P(x - 0.1, y + 0.4)} -- {P(x - 0.1, y + 0.75)} -- {P(x - 0.05, y + 0.85)} -- {P(x, y + 0.75)} -- "
          f"{P(x + 0.05, y + 0.85)} -- {P(x + 0.1, y + 0.75)} -- {P(x + 0.1, y + 0.4)};\n")
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        s += f"\\draw[orange!80!yellow,line width=0.7pt] {P(x + 0.52 * math.cos(a), y + 0.75 + 0.52 * math.sin(a))} -- {P(x + 0.66 * math.cos(a), y + 0.75 + 0.66 * math.sin(a))};\n"
    return s


def brille_x8():
    s = f"\\filldraw[fill=red!65!orange,draw=otInk!75,line width=0.6pt] {P(-0.8, 0.5)} rectangle {P(0.8, 0.62)};\n"
    s += lab(0.0, -0.15, "barre de fer très\\\\chaude : elle brille", L, "north")
    s += lampe(3.2, 0.0) + lab(3.2, -0.15, "lampe à filament :\\\\elle brille aussi", L, "north")
    s += lab(1.6, -1.15, "briller ne prouve pas qu’une nouvelle substance\\\\s’est formée : il faut la mettre en évidence", LV, "north")
    return tikz(s)


FIGURES["x8_corrige"] = brille_x8()
