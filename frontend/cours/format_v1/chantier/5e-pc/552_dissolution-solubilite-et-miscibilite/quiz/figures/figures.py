# -*- coding: utf-8 -*-
r"""Figures du quiz « Dissolution, solubilité et miscibilité » (physique-chimie 5e, notion 552).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : béchers, balance à tare, cuillère, morceau de sucre, grains,
tube à essai à couches, éprouvette graduée, bol, thermomètre, soleil, bouteille.
Rigueur : la masse se conserve lors d'une dissolution (pesées identiques, masse du soluté = différence) ; masse maximale
= solubilité × volume (sel 360 g/L, sucre 2 000 g/L à 20 °C), le reste au fond ; dépôt de sel des béchers dessiné à
l'épaisseur du sel non dissous ; 1 mL d'huile = 0,92 g (tournesol), 0,91 g (olive), 1 mL de saumure ≈ 1,05 g : l'huile
au-dessus ; sirop d'érable plus « lourd » que l'eau : au fond avant d'agiter, une seule phase après. Énoncés et contexte
sans vert et sans la réponse ; vert foncé = réponses ; orange = pièges.
"""
import importlib.util
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig552_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG, LN, LB, LR, L = "legG", "legN", "legB", "legR", "leg"
EAU, HUILE, SABLE = _c.EAU_C, _c.HUILE_C, _c.SABLE_C
CITRON, SIROP_E, MIX_E, TISANE = "yellow!18", "brown!55!orange!75", "orange!22", "orange!30!brown!35"
tikz, lab, fleche, rep = _c.tikz, _c.lab, _c.fleche, _c.rep
balance2, becher2, bouteille, surface, cristaux = _c.balance2, _c.becher2, _c.bouteille, _c.surface, _c.cristaux
tube_v, morceau, thermometre, soleil, bol, eprouvette_g = _c.tube_v, _c.morceau, _c.thermometre, _c.soleil, _c.bol, _c.eprouvette_g
SOLU = _c.SOLU

# Données relues par verif_quiz.py
D = {
    "a2": {"m": 268},                                         # g, avant comme après
    "a3": {"eau": 480, "sol": 517},                           # g (carafe tarée)
    "a4": {"v": 100, "peu": 15, "beaucoup": 60},              # mL d'eau, g de sel
    "a5": {"m": 3000, "v": 1.2, "s": SOLU["sucre"]},          # g de sucre, L d'eau, g/L
    "b2": {"m": 6},                                           # g de sucre (morceau et poudre)
    "b3": {"v": 75, "k": 0.92},                               # mL d'huile, g par mL
    "x": {"eau": 1500, "sel": 120, "v": 1.5, "s": SOLU["sel"], "recette": 600, "saumure": 1.05, "olive": 0.91},
}
GEOM = {}


def P(x, y):
    return f"({x:.3f},{y:.3f})"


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
    """Flèches « × k » de la colonne 1 à la colonne 2 d'un tableau de proportionnalité, au-dessus et au-dessous."""
    x1, x2 = (xs[1] + xs[2]) / 2, (xs[2] + xs[3]) / 2
    s = f"\\draw[flV] {P(x1, y_haut + 0.06)} to[bend left=40] {P(x2, y_haut + 0.06)};\n"
    s += lab((x1 + x2) / 2, y_haut + 0.32, txt, LV, "south")
    s += f"\\draw[flV] {P(x1, y_bas - 0.06)} to[bend right=40] {P(x2, y_bas - 0.06)};\n"
    s += lab((x1 + x2) / 2, y_bas - 0.32, txt, LV, "north")
    return s


def vapeur(x, y, n=3, dx=0.3):
    s = ""
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * dx
        s += (f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] {P(xx, y)} .. controls {P(xx + 0.12, y + 0.18)} and "
              f"{P(xx - 0.12, y + 0.32)} .. {P(xx, y + 0.5)};\n")
    return s


def agite(x, y, rx=0.22):
    """Flèche courbe d'agitation, au-dessus de la surface."""
    return f"\\draw[agit] {P(x - rx * 0.94, y)} arc[start angle=160,end angle=20,x radius={rx},y radius=0.1];\n"


def verre(x, y, fill, niv=0.85, w=0.85, h=1.15):
    """Bécher ou verre contenant un liquide limpide."""
    return (f"\\fill[{fill}] {P(x - w / 2 + 0.03, y + 0.03)} rectangle {P(x + w / 2 - 0.03, y + niv)};\n"
            + surface(x - w / 2 + 0.03, x + w / 2 - 0.03, y + niv) + becher2(x, y, 0, EAU, w, h))


def gros_grains(x, y, n, graine, larg=0.45, haut=0.32, a=0.075):
    """Tas de gros grains (petits carrés tournés) posés en (x, y)."""
    g = random.Random(graine)
    s = ""
    for _ in range(n):
        u = g.uniform(-1, 1)
        xx, yy = x + larg * u, y + a + g.uniform(0, max(0.0, haut * (1 - u * u)))
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.35pt,rotate around={{{g.uniform(0, 90):.0f}:{P(xx, yy)}}}] {P(xx - a / 2, yy - a / 2)} rectangle {P(xx + a / 2, yy + a / 2)};\n"
    return s


def jatte(x, y, niv=0.55, fill=EAU, depot=0.0, graine=1, lb=1.2, lh=1.8, h=0.8):
    """Jatte vue de face (parois évasées) ; depot = épaisseur de sel non dissous au fond."""
    a, b = lb / 2, lh / 2

    def bord(yy, sg):
        return x + sg * (a + (b - a) * (yy - y) / h)

    s = ""
    if niv > 0:
        s += (f"\\fill[{fill}] {P(bord(y, -1) + 0.04, y + 0.03)} -- {P(bord(y, 1) - 0.04, y + 0.03)} -- {P(bord(y + niv, 1) - 0.04, y + niv)} -- "
              f"{P(bord(y + niv, -1) + 0.04, y + niv)} -- cycle;\n" + surface(bord(y + niv, -1) + 0.04, bord(y + niv, 1) - 0.04, y + niv))
    if depot > 0:
        s += (f"\\fill[otInk!8] {P(bord(y, -1) + 0.04, y + 0.03)} -- {P(bord(y, 1) - 0.04, y + 0.03)} -- {P(bord(y + depot, 1) - 0.04, y + depot)} -- "
              f"{P(bord(y + depot, -1) + 0.04, y + depot)} -- cycle;\n")
        s += cristaux(x - a + 0.08, y + 0.06, x + a - 0.08, y + depot - 0.01, int(14 + 160 * depot), graine)
    s += (f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(bord(y + h, -1) - 0.06, y + h + 0.03)} -- {P(bord(y + h, -1), y + h)} -- "
          f"{P(x - a, y)} -- {P(x + a, y)} -- {P(bord(y + h, 1), y + h)} -- {P(bord(y + h, 1) + 0.06, y + h + 0.03)};\n")
    return s


# ====================================================================== a1 : l'arrosoir et l'engrais
BLEU = "blue!30!cyan!40"


def arrosoir(x, y, fill=EAU, niv=0.62):
    s = (f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,line join=round] {P(x + 0.42, y + 0.18)} -- {P(x + 1.0, y + 0.9)} -- "
         f"{P(x + 1.07, y + 0.84)} -- {P(x + 0.48, y + 0.34)} -- cycle;\n")
    s += (f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt,line join=round] {P(x + 0.95, y + 0.95)} -- {P(x + 1.16, y + 1.1)} -- "
          f"{P(x + 1.26, y + 0.96)} -- {P(x + 1.08, y + 0.8)} -- cycle;\n")
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.9pt,rounded corners=3pt] {P(x - 0.5, y)} rectangle {P(x + 0.5, y + 1.0)};\n"
    s += f"\\fill[{fill}] {P(x - 0.46, y + 0.04)} rectangle {P(x + 0.46, y + niv)};\n" + surface(x - 0.46, x + 0.46, y + niv)
    s += f"\\draw[otInk!75,line width=1.3pt] {P(x - 0.5, y + 0.82)} .. controls {P(x - 0.92, y + 0.82)} and {P(x - 0.92, y + 0.3)} .. {P(x - 0.5, y + 0.3)};\n"
    return s


def cuillere_bleue(x, y, n=8):
    s = f"\\draw[otInk!70,line width=1.6pt,line cap=round] {P(x + 0.26, y + 0.03)} -- {P(x + 1.0, y + 0.3)};\n"
    s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] {P(x, y)} ellipse (0.3 and 0.11);\n"
    s += "".join(f"\\filldraw[fill=blue!60,draw=blue!40!black,line width=0.3pt] {P(x - 0.2 + 0.055 * j, y + 0.03 + 0.03 * (j % 2))} circle (0.03);\n"
                 for j in range(n))
    return s


def engrais(cor=False):
    s = arrosoir(0.0, 0.0) + lab(1.5, 0.4, "$+$", LN, "center") + cuillere_bleue(2.05, 0.55)
    s += fleche(3.3, 0.55, 4.05, 0.55, "flN") + lab(3.62, 0.47, "on remue", LN, "north")
    s += arrosoir(5.4, 0.0, BLEU)
    if cor:
        txt = (("eau :\\\\le solvant", LV), ("engrais :\\\\le soluté", LV), ("eau bleue :\\\\la solution", LV))
    else:
        txt = (("eau", L), ("engrais\\\\en poudre", L), ("eau bleue,\\\\limpide", L))
    for xx, (t, st) in zip((0.0, 2.3, 5.4), txt):
        s += lab(xx, -0.15, t, st, "north")
    return tikz(s)


FIGURES["a1_enonce"] = engrais()
FIGURES["a1_corrige"] = engrais(True)


# ====================================================================== a2 : la pesée de Margaux
def sachet(x, y, plein=True):
    if plein:
        s = f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt] {P(x - 0.32, y)} rectangle {P(x + 0.32, y + 0.55)};\n"
        s += (f"\\draw[otInk!65,line width=0.6pt] {P(x - 0.32, y + 0.55)} -- {P(x - 0.21, y + 0.61)} -- {P(x - 0.11, y + 0.55)} -- {P(x, y + 0.61)} -- "
              f"{P(x + 0.11, y + 0.55)} -- {P(x + 0.21, y + 0.61)} -- {P(x + 0.32, y + 0.55)};\n")
        s += cristaux(x - 0.22, y + 0.08, x + 0.22, y + 0.42, 20, 5)
    else:
        s = (f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt,line join=round] {P(x - 0.34, y)} -- {P(x + 0.34, y)} -- {P(x + 0.28, y + 0.1)} -- "
             f"{P(x - 0.3, y + 0.08)} -- cycle;\n")
    return s


def pesee_a2(cor=False):
    m = D["a2"]["m"]
    s = balance2(0.0, 0.0, f"${m}$ g") + becher2(-0.4, 0.88, 0.5, EAU, 0.7, 0.8) + sachet(0.45, 0.88)
    apres = f"${m}$ g" if cor else "? g"
    s += balance2(3.0, 0.0, apres, VD if cor else "otInk") + becher2(2.6, 0.88, 0.53, EAU, 0.7, 0.8) + sachet(3.45, 0.88, False)
    s += lab(0.0, -0.15, "avant", L, "north") + lab(3.0, -0.15, "après : le sucre\\\\est dissous", L, "north")
    if cor:
        s += lab(1.5, -1.05, "même masse : la masse se conserve", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = pesee_a2()
FIGURES["a2_corrige"] = pesee_a2(True)


# ====================================================================== a3 : la carafe tarée d'Ilyes
def carafe(x, y, niv=0.6, fill=EAU, h=1.15):
    def bord(yy, sg):
        return x + sg * (0.42 - 0.1 * (yy - y) / h)

    s = (f"\\fill[{fill}] {P(bord(y, -1) + 0.04, y + 0.03)} -- {P(bord(y, 1) - 0.04, y + 0.03)} -- {P(bord(y + niv, 1) - 0.04, y + niv)} -- "
         f"{P(bord(y + niv, -1) + 0.04, y + niv)} -- cycle;\n" + surface(bord(y + niv, -1) + 0.04, bord(y + niv, 1) - 0.04, y + niv))
    s += (f"\\draw[verre,line join=round] {P(bord(y + h, -1) - 0.12, y + h + 0.1)} -- {P(bord(y + h, -1), y + h - 0.05)} -- {P(x - 0.42, y)} -- "
          f"{P(x + 0.42, y)} -- {P(bord(y + h, 1), y + h)};\n")
    s += f"\\draw[otInk!70,line width=1.2pt] {P(x + 0.37, y + 0.95)} .. controls {P(x + 0.75, y + 0.95)} and {P(x + 0.75, y + 0.35)} .. {P(x + 0.4, y + 0.35)};\n"
    return s


def pesee_a3(cor=False):
    d = D["a3"]
    s = balance2(0.0, 0.0, f"${d['eau']}$ g") + carafe(0.0, 0.88, 0.62)
    s += balance2(3.4, 0.0, f"${d['sol']}$ g") + carafe(3.4, 0.88, 0.65)
    s += fleche(1.25, 1.5, 2.15, 1.5, "flN") + lab(1.7, 1.58, "on ajoute\\\\du sucre", LN, "south")
    s += lab(0.0, -0.15, "eau seule", L, "north") + lab(3.4, -0.15, "eau sucrée", L, "north")
    if cor:
        r = d["sol"] - d["eau"]
        GEOM["a3"] = r
        s += lab(1.7, -0.8, f"${d['sol']} - {d['eau']} = {r}$ g de sucre dissous", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = pesee_a3()
FIGURES["a3_corrige"] = pesee_a3(True)


# ====================================================================== a4 : les trois béchers d'Elio
XA4 = (0.0, 2.5, 5.0)
W4, H4, N4 = 0.9, 1.15, 0.85


def becher_sable(x, y, graine=8):
    xl, xr = x - W4 / 2 + 0.03, x + W4 / 2 - 0.03
    s = f"\\fill[{EAU}] {P(xl, y + 0.03)} rectangle {P(xr, y + N4)};\n" + surface(xl, xr, y + N4)
    s += f"\\fill[{SABLE}] {P(xl, y + 0.03)} rectangle {P(xr, y + 0.12)};\n"
    s += _c.points(xl + 0.03, y + 0.05, xr - 0.03, y + 0.11, 18, graine, "brown!60!black", 0.025)
    return s + becher2(x, y, 0, EAU, W4, H4)


def trois_bechers(cor=False):
    d = D["a4"]
    s = _c.bech_sel(XA4[0], 0.0, d["peu"], d["v"], W4, H4, N4, graine=3) + _c.bech_sel(XA4[1], 0.0, d["beaucoup"], d["v"], W4, H4, N4, graine=5)
    s += becher_sable(XA4[2], 0.0)
    for xx, t in zip(XA4, ("un peu\\\\de sel", "beaucoup\\\\de sel", "un peu\\\\de sable")):
        s += lab(xx, -0.15, t, L, "north")
    reste = d["beaucoup"] - SOLU["sel"] * d["v"] / 1000
    GEOM["a4"] = reste
    if cor:
        s += rep(XA4[0], 0.55, XA4[0], 1.45, "solution\\\\non saturée", "south", LV)
        s += rep(XA4[1], 0.6, XA4[1], 1.45, "solution\\\\saturée", "south", LV)
        s += rep(XA4[1] - 0.2, 0.1, XA4[1] - 0.6, 0.35, "soluté\\\\en trop", "east", LV)
        s += rep(XA4[2] + 0.1, 0.08, XA4[2] + 0.1, 1.45, "solide\\\\insoluble", "south", LV)
    else:
        s += lab(XA4[1], -1.1, "chaque bécher a été agité longtemps", L, "north")
    return tikz(s)


FIGURES["a4_enonce"] = trois_bechers()
FIGURES["a4_corrige"] = trois_bechers(True)


# ====================================================================== a5 : le sirop des abeilles
def seau(x, y, niv=0.6, fill=EAU, depot=0.0, graine=2, h=1.1):
    def bord(yy, sg):
        return x + sg * (0.5 + 0.18 * (yy - y) / h)

    s = (f"\\fill[{fill}] {P(bord(y, -1) + 0.04, y + 0.03)} -- {P(bord(y, 1) - 0.04, y + 0.03)} -- {P(bord(y + niv, 1) - 0.04, y + niv)} -- "
         f"{P(bord(y + niv, -1) + 0.04, y + niv)} -- cycle;\n" + surface(bord(y + niv, -1) + 0.04, bord(y + niv, 1) - 0.04, y + niv))
    if depot > 0:
        s += (f"\\fill[otInk!8] {P(bord(y, -1) + 0.04, y + 0.03)} -- {P(bord(y, 1) - 0.04, y + 0.03)} -- {P(bord(y + depot, 1) - 0.04, y + depot)} -- "
              f"{P(bord(y + depot, -1) + 0.04, y + depot)} -- cycle;\n")
        s += cristaux(x - 0.42, y + 0.06, x + 0.42, y + depot - 0.01, int(20 + 160 * depot), graine)
    s += (f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(bord(y + h, -1), y + h)} -- {P(x - 0.5, y)} -- {P(x + 0.5, y)} -- "
          f"{P(bord(y + h, 1), y + h)};\n")
    s += f"\\draw[otInk!60,line width=0.8pt] {P(bord(y + h, -1) + 0.03, y + h - 0.06)} .. controls {P(x - 0.5, y + h + 0.6)} and {P(x + 0.5, y + h + 0.6)} .. {P(bord(y + h, 1) - 0.03, y + h - 0.06)};\n"
    return s


def sac_sucre(x, y):
    s = f"\\filldraw[fill=otInk!4,draw=otInk!65,line width=0.7pt,rounded corners=2pt] {P(x - 0.55, y)} rectangle {P(x + 0.55, y + 1.05)};\n"
    s += f"\\draw[otInk!50,line width=0.5pt] {P(x - 0.55, y + 0.9)} -- {P(x + 0.55, y + 0.9)};\n"
    s += lab(x, y + 0.62, "sucre", "legP", "center") + lab(x, y + 0.32, "$3$ kg", "legP", "center")
    return s


def abeilles(cor=False):
    d = D["a5"]
    if not cor:
        s = seau(0.0, 0.0) + lab(0.0, -0.15, "$1{,}2$ L d’eau\\\\à $20$ °C", L, "north")
        s += sac_sucre(2.4, 0.0) + lab(2.4, -0.15, "sac de sucre", L, "north")
        return tikz(s)
    mmax = round(d["s"] * d["v"])
    reste = d["m"] - mmax
    GEOM["a5"] = (mmax, reste)
    s = seau(0.0, 0.0, 0.62, depot=0.14, graine=4)
    s += rep(0.3, 0.08, 1.0, 0.1, "$600$ g de sucre au fond", "west", LV)
    s += rep(0.25, 0.45, 1.0, 0.8, "sirop saturé", "west", LV)
    s += lab(1.4, -0.45, f"au plus $2~000 \\times 1{{,}}2 = 2~400$ g dissous", LV, "north")
    s += lab(1.4, -0.95, f"$3~000 - 2~400 = 600$ g restent au fond", LV, "north")
    s += lab(1.4, -1.45, "en chauffant l’eau : davantage de sucre dissous", LV, "north")
    return tikz(s)


FIGURES["a5_enonce"] = abeilles()
FIGURES["a5_corrige"] = abeilles(True)


# ====================================================================== b1 : quatre observations
def bassine(x, y):
    s = bol(x, y, EAU, 1.3, 0.55, 0.42)
    g = random.Random(6)
    for k in range(5):
        xx, yy = x - 0.22 + 0.11 * k, y + 0.12 + g.uniform(0, 0.15)
        s += f"\\filldraw[fill=violet!12,draw=otInk!55,line width=0.35pt,rotate around={{{g.uniform(0, 90):.0f}:{P(xx, yy)}}}] {P(xx - 0.04, yy - 0.04)} rectangle {P(xx + 0.04, yy + 0.04)};\n"
    for xx, yy in ((x - 0.12, y + 0.85), (x + 0.05, y + 1.0), (x + 0.18, y + 0.8)):
        s += f"\\filldraw[fill=violet!12,draw=otInk!55,line width=0.35pt] {P(xx - 0.045, yy - 0.045)} rectangle {P(xx + 0.045, yy + 0.045)};\n"
    return s


def bonhomme(x, y):
    s = f"\\fill[{EAU}] {P(x, y + 0.05)} ellipse (0.55 and 0.07);\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.7pt] {P(x, y + 0.37)} circle (0.32);\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.7pt] {P(x, y + 0.88)} circle (0.21);\n"
    s += f"\\fill[otInk] {P(x - 0.07, y + 0.93)} circle (0.025) {P(x + 0.07, y + 0.93)} circle (0.025);\n"
    s += f"\\fill[orange!80] {P(x, y + 0.87)} -- {P(x + 0.2, y + 0.84)} -- {P(x, y + 0.81)} -- cycle;\n"
    return s + soleil(x + 0.6, y + 1.25, 0.14)


def bougie(x, y):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!60,line width=0.6pt] {P(x, y)} ellipse (0.36 and 0.06);\n"
    s += f"\\filldraw[fill=yellow!12,draw=otInk!65,line width=0.7pt] {P(x - 0.18, y + 0.03)} rectangle {P(x + 0.18, y + 0.85)};\n"
    s += f"\\filldraw[fill=yellow!40,draw=otInk!50,line width=0.4pt] {P(x, y + 0.85)} ellipse (0.15 and 0.035);\n"
    s += f"\\filldraw[fill=yellow!40,draw=otInk!50,line width=0.4pt] {P(x + 0.18, y + 0.84)} .. controls {P(x + 0.24, y + 0.7)} and {P(x + 0.22, y + 0.6)} .. {P(x + 0.18, y + 0.55)} -- cycle;\n"
    s += f"\\draw[otInk,line width=0.8pt] {P(x, y + 0.86)} -- {P(x, y + 0.98)};\n"
    s += (f"\\filldraw[fill=orange!65,draw=orange!60!black,line width=0.5pt] {P(x, y + 0.95)} .. controls {P(x + 0.14, y + 1.02)} and "
          f"{P(x + 0.05, y + 1.2)} .. {P(x, y + 1.33)} .. controls {P(x - 0.05, y + 1.2)} and {P(x - 0.14, y + 1.02)} .. {P(x, y + 0.95)} -- cycle;\n")
    return s


def gouttiere(x, y):
    s = f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt,rounded corners=2pt] {P(x - 0.62, y + 1.1)} rectangle {P(x + 0.45, y + 1.26)};\n"
    for dx, bas in ((-0.42, 0.55), (-0.12, 0.7), (0.18, 0.6)):
        s += (f"\\filldraw[fill=cyan!8,draw=cyan!45!black,line width=0.5pt,line join=round] {P(x + dx - 0.08, y + 1.1)} -- {P(x + dx + 0.08, y + 1.1)} -- "
              f"{P(x + dx, y + bas)} -- cycle;\n")
        s += f"\\fill[cyan!45] {P(x + dx, y + bas - 0.22)} circle (0.03);\n"
    s += f"\\fill[{EAU}] {P(x - 0.12, y + 0.05)} ellipse (0.45 and 0.06);\n"
    return s + soleil(x + 0.62, y + 0.7, 0.14)


def observations(cor=False):
    s = ""
    dy = -3.6 if cor else -2.6
    noms = ("sel de bain\\\\dans l’eau", "bonhomme de\\\\neige au soleil", "bougie\\\\allumée", "glace sous\\\\une gouttière")
    for (x, y), f, t in zip(((0.0, 0.0), (3.3, 0.0), (0.0, dy), (3.3, dy)), (bassine, bonhomme, bougie, gouttiere), noms):
        s += f(x, y) + lab(x, y - 0.15, t, L, "north")
        if cor:
            s += (lab(x, y - 0.9, "dissolution :\\\\sans chauffer", LV, "north") if f is bassine
                  else lab(x, y - 0.9, "fusion : chauffée,\\\\seule", LO, "north"))
    return tikz(s)


FIGURES["b1_enonce"] = observations()
FIGURES["b1_corrige"] = observations(True)


# ====================================================================== b2 : la citronnade d'Alice
def citronnade(cor=False):
    m = D["b2"]["m"]
    s = verre(0.0, 0.0, CITRON) + morceau(-0.13 + (0.03 if cor else 0.0), 0.04, 0.2 if cor else 0.26)
    s += verre(2.6, 0.0, CITRON)
    if not cor:
        s += cristaux(2.25, 0.06, 2.95, 0.15, 40, 3, 0.022)
    s += lab(0.0, -0.15, f"un morceau\\\\de ${m}$ g", L, "north") + lab(2.6, -0.15, f"${m}$ g de sucre\\\\en poudre", L, "north")
    if cor:
        s += lab(1.3, 1.95, "quelques minutes plus tard, sans remuer", L, "south")
        s += lab(0.0, 1.35, "encore là", LO, "south") + lab(2.6, 1.35, "déjà dissous", LV, "south")
        s += lab(1.3, -1.0, "même masse : en poudre, plus vite", LV, "north")
    else:
        s += lab(1.3, -1.0, "citronnade froide, sans remuer", L, "north")
    return tikz(s)


FIGURES["b2_enonce"] = citronnade()
FIGURES["b2_corrige"] = citronnade(True)


# ====================================================================== b3 : l'huile de Kenza
def huile_b3(cor=False):
    d = D["b3"]
    m = round(d["v"] * d["k"], 2)
    GEOM["b3"] = m
    aff = f"${m:g}$ g" if cor else "? g"
    s = balance2(0.0, 0.0, aff, VD if cor else "otInk")
    s += eprouvette_g(0.0, 1.0, d["v"], v_max=100, k=0.02, pas=5, pas_lab=25, fill=HUILE)
    s += rep(-0.2, 1.6, -0.75, 1.6, f"${d['v']}$ mL\\\\d’huile", "east", L)
    s += lab(0.0, -0.15, "balance tarée", L, "north")
    if cor:
        t, xs, yb = tab([["volume (mL)", "$1$", f"${d['v']}$"], ["masse (g)", "$0{,}92$", f"${m:g}$"]], [2.35, 0.95, 0.95],
                        verts={(1, 2)}, x0=1.4, y0=2.5)
        s += t + fleches_prop(xs, 2.5, yb, f"$\\times {d['v']}$")
        s += lab(3.55, 0.75, f"${d['v']} \\times 0{{,}}92 = {m:g}$ g", LV, "north")
        s += lab(3.55, 0.25, f"${d['v']}$ mL d’eau : ${d['v']}$ g", L, "north")
    return tikz(s)


FIGURES["b3_enonce"] = huile_b3()
FIGURES["b3_corrige"] = huile_b3(True)


# ====================================================================== b4 : le test de Hana
def bouchon(x, y):
    return (f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt,line join=round] {P(x - 0.2, y - 0.12)} -- {P(x + 0.2, y - 0.12)} -- "
            f"{P(x + 0.26, y + 0.15)} -- {P(x - 0.26, y + 0.15)} -- cycle;\n")


def materiel_b4():
    s = tube_v(0.0, 0.0, [], h=1.8) + lab(0.0, -0.15, "tube\\\\à essai", L, "north")
    s += verre(1.4, 0.0, EAU, 0.6, 0.8, 0.95) + lab(1.4, -0.15, "eau", L, "north")
    s += bouteille(2.75, 0.0, 0.75, SIROP_E, h=1.4, w=0.6) + lab(2.75, -0.15, "sirop\\\\d’érable", L, "north")
    s += bouchon(4.3, 0.12) + lab(4.3, -0.15, "bouchon", L, "north")
    return tikz(s)


def etapes_b4():
    s = ""
    X = (0.0, 1.7, 3.4, 5.1)
    s += tube_v(X[0], 0.0, [(0.45, SIROP_E), (0.75, EAU)], h=1.8)
    s += rep(X[0] + 0.1, 0.9, X[0] + 0.45, 1.15, "eau", "west", L) + rep(X[0] + 0.1, 0.2, X[0] + 0.45, 0.3, "sirop", "west", L)
    s += tube_v(X[1], 0.0, [(0.45, SIROP_E), (0.75, EAU)], h=1.8) + bouchon(X[1], 1.8)
    s += tube_v(X[2], 0.0, [(1.2, MIX_E)], h=1.8) + bouchon(X[2], 1.8)
    s += f"\\draw[agit] {P(X[2] - 0.42, 0.55)} arc[start angle=200,end angle=160,radius=1.1];\n"
    s += f"\\draw[agit] {P(X[2] + 0.42, 1.25)} arc[start angle=20,end angle=-20,radius=1.1];\n"
    s += tube_v(X[3], 0.0, [(1.2, MIX_E)], h=1.8)
    for k, (x, t) in enumerate(zip(X, ("verser", "boucher", "agiter", "laisser\\\\reposer"))):
        s += num_v(x, 2.3, k + 1) + lab(x, -0.15, t, L, "north")
    s += lab(X[3], -0.95, "une seule phase :\\\\miscibles", LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = materiel_b4()
FIGURES["b4_corrige"] = etapes_b4()


# ====================================================================== b5 : le cahier de Rose
def tasse(x, y, fill=TISANE):
    s = f"\\fill[{fill}] {P(x - 0.34, y + 0.55)} -- {P(x - 0.28, y + 0.04)} -- {P(x + 0.28, y + 0.04)} -- {P(x + 0.34, y + 0.55)} -- cycle;\n"
    s += surface(x - 0.34, x + 0.34, y + 0.55)
    s += f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(x - 0.4, y + 0.75)} -- {P(x - 0.3, y)} -- {P(x + 0.3, y)} -- {P(x + 0.4, y + 0.75)};\n"
    s += f"\\draw[otInk!75,line width=1.1pt] {P(x + 0.37, y + 0.6)} .. controls {P(x + 0.7, y + 0.6)} and {P(x + 0.7, y + 0.2)} .. {P(x + 0.32, y + 0.2)};\n"
    return s


def cahier(cor=False):
    s = tasse(0.0, 0.0) + vapeur(0.0, 0.85, 2, 0.25)
    if cor:
        s += lab(0.1, -0.15, "le sucre\\\\se dissout", LV, "north")
    else:
        s += morceau(0.65, 0.95, 0.2) + lab(0.1, -0.15, "tisane chaude\\\\et sucre", L, "north")
    if cor:
        s += _c.bech_sel(2.6, 0.0, 60, 100, 0.9, 1.15, 0.85, graine=7) + agite(2.6, 1.0)
        s += lab(2.6, -0.15, "agiter : plus vite,\\\\pas plus", LV, "north")
        s += tube_v(4.9, 0.0, [(0.65, EAU), (0.55, HUILE)], h=1.8)
        s += rep(5.0, 0.95, 5.35, 1.2, "huile", "west", LV) + rep(5.0, 0.35, 5.35, 0.4, "eau", "west", LV)
        s += lab(4.9, -0.15, "huile\\\\au-dessus", LV, "north")
    else:
        s += verre(2.6, 0.0, EAU) + _c.cuillere(2.35, 1.4, 6) + agite(2.6, 1.0)
        s += lab(2.6, -0.15, "sel dans l’eau,\\\\on agite", L, "north")
        s += bouteille(4.65, 0.0, 0.8, HUILE, h=1.4, w=0.55) + verre(5.4, 0.0, EAU, 0.6, 0.7, 0.9)
        s += lab(5.0, -0.15, "huile\\\\et eau", L, "north")
    return tikz(s)


FIGURES["b5_enonce"] = cahier()
FIGURES["b5_corrige"] = cahier(True)


# ====================================================================== épreuve : les olives en saumure
OLIVE = "violet!35!black"


def olives(x, y, larg, haut, graine=11):
    g = random.Random(graine)
    s = ""
    yy, rang = y + 0.1, 0
    while yy < y + haut:
        xx = x - larg / 2 + 0.12 + (0.11 if rang % 2 else 0.0)
        while xx < x + larg / 2 - 0.1:
            s += f"\\filldraw[fill={OLIVE},draw=black!80,line width=0.3pt,rotate around={{{g.uniform(-30, 30):.0f}:{P(xx, yy)}}}] {P(xx, yy)} ellipse (0.11 and 0.08);\n"
            xx += 0.23
        yy += 0.15
        rang += 1
    return s


def bocal(x, y, saumure=False, huile=False):
    s = ""
    if saumure:
        s += f"\\fill[{EAU}] {P(x - 0.47, y + 0.03)} rectangle {P(x + 0.47, y + 1.0)};\n"
    if huile:
        s += f"\\fill[{HUILE}] {P(x - 0.47, y + 1.0)} rectangle {P(x + 0.47, y + 1.14)};\n" + surface(x - 0.47, x + 0.47, y + 1.14)
    if saumure:
        s += surface(x - 0.47, x + 0.47, y + 1.0)
    s += olives(x, y, 0.94, 0.62)
    s += (f"\\draw[otInk!75,line width=0.9pt,rounded corners=4pt] {P(x - 0.38, y + 1.45)} -- {P(x - 0.38, y + 1.32)} -- {P(x - 0.5, y + 1.22)} -- "
          f"{P(x - 0.5, y)} -- {P(x + 0.5, y)} -- {P(x + 0.5, y + 1.22)} -- {P(x + 0.38, y + 1.32)} -- {P(x + 0.38, y + 1.45)};\n")
    return s


def contexte():
    d = D["x"]
    s = jatte(0.0, 0.0) + lab(0.0, -0.15, "$1{,}5$ L\\\\d’eau froide", L, "north")
    s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] {P(2.0, 0.06)} ellipse (0.55 and 0.08);\n" + gros_grains(2.0, 0.06, 26, 4)
    s += lab(2.0, -0.15, f"${d['sel']}$ g de\\\\gros sel", L, "north")
    s += bouteille(3.45, 0.0, 0.8, HUILE, h=1.5, w=0.6) + lab(3.45, -0.15, "huile\\\\d’olive", L, "north")
    s += bocal(4.85, 0.0) + lab(4.85, -0.15, "bocal\\\\d’olives", L, "north")
    return tikz(s)


FIGURES["x_contexte"] = contexte()


def boites(items, larg=2.0, gap=0.5, h=1.5):
    """Boîtes reliées par + et → ; items = (texte, couleur, style)."""
    s = ""
    for k, (t, c, st) in enumerate(items):
        x = k * (larg + gap)
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] {P(x, 0)} rectangle {P(x + larg, h)};\n"
        s += lab(x + larg / 2, h / 2, t, st, "center")
        if k < len(items) - 1:
            s += lab(x + larg + gap / 2, h / 2, "$+$" if k == 0 else "$\\to$", LN, "center")
    return s


FIGURES["x1_corrige"] = tikz(boites([("sel :\\\\le soluté", "otNavy", L), ("eau :\\\\le solvant", "otNavy", L),
                                    ("saumure :\\\\solution\\\\aqueuse", VD, LV)], h=1.75),
                             lab(3.5, -0.15, "une seule phase, limpide : un mélange homogène", LV, "north"))
GEOM["x2"] = D["x"]["eau"] + D["x"]["sel"]
FIGURES["x2_corrige"] = tikz(boites([("eau\\\\$1~500$ g", "otNavy", L), ("sel\\\\$120$ g", "otNavy", L), ("saumure\\\\$1~620$ g", VD, LV)]),
                             lab(3.5, -0.15, "$1~500 + 120 = 1~620$ g : la masse se conserve", LV, "north"))
_MX = round(D["x"]["s"] * D["x"]["v"])
GEOM["x3"] = (_MX, D["x"]["recette"] - _MX)


def recette(agitation=False):
    s = jatte(0.0, 0.0, 0.6, depot=0.12, graine=9)
    s += rep(0.3, 0.07, 1.2, 0.02, "$60$ g de sel au fond", "west", LV)
    s += rep(0.4, 0.4, 1.3, 0.9, "saumure saturée", "west", LV)
    if agitation:
        s += agite(-0.2, 0.75, 0.25) + lab(0.0, 1.35, "remuer : plus vite, pas plus", LV, "south")
        s += lab(1.1, -0.35, "au plus $540$ g de sel dissous", LV, "north")
    else:
        s += lab(1.1, -0.35, "au plus $360 \\times 1{,}5 = 540$ g de sel dissous", LV, "north")
        s += lab(1.1, -0.85, "$600 - 540 = 60$ g restent au fond", LV, "north")
    return tikz(s)


FIGURES["x3_corrige"] = recette()
FIGURES["x8_corrige"] = recette(True)


def plus_vite():
    s = verre(0.0, 0.0, EAU, 0.75, 0.9, 1.1) + _c.cuillere(0.1, 0.95, 4) + agite(-0.15, 0.85)
    s += lab(0.0, -0.15, "remuer", LV, "north")
    s += gros_grains(1.85, 0.0, 9, 2, 0.3, 0.2, 0.11) + fleche(2.3, 0.2, 2.75, 0.2, "flV")
    s += cristaux(2.95, 0.03, 3.45, 0.16, 36, 5, 0.025)
    s += lab(2.6, -0.15, "grains fins", LV, "north")
    s += verre(5.0, 0.0, EAU, 0.75, 0.9, 1.1) + thermometre(5.15, 0.15, 1.25, 0.55)
    s += lab(5.0, -0.15, "eau tiède", LV, "north")
    s += lab(2.5, -0.8, "plus de sel ou de l’eau froide : pas plus vite", LO, "north")
    return tikz(s)


FIGURES["x4_corrige"] = plus_vite()


def flamme(x, y, h=0.45):
    return (f"\\filldraw[fill=orange!60,draw=orange!60!black,line width=0.5pt] {P(x, y)} .. controls {P(x + 0.22, y + 0.1)} and "
            f"{P(x + 0.1, y + h * 0.7)} .. {P(x, y + h)} .. controls {P(x - 0.1, y + h * 0.7)} and {P(x - 0.22, y + 0.1)} .. {P(x, y)} -- cycle;\n")


def dissoudre_fondre():
    s = jatte(0.0, 0.0, 0.55, lb=1.0, lh=1.5, h=0.75)
    for xx, yy in ((-0.1, 0.95), (0.08, 1.1), (0.2, 0.9)):
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.35pt] {P(xx - 0.045, yy - 0.045)} rectangle {P(xx + 0.045, yy + 0.045)};\n"
    s += lab(0.0, -0.15, "dissolution : sel $+$ eau,\\\\sans chauffer", LV, "north")
    x = 3.9
    s += flamme(x, 0.0)
    s += f"\\draw[otInk!70,line width=0.8pt] {P(x - 0.45, 0.5)} -- {P(x + 0.45, 0.5)};\n"
    s += f"\\fill[orange!35] {P(x - 0.22, 0.55)} -- {P(x + 0.22, 0.55)} -- {P(x + 0.29, 0.82)} -- {P(x - 0.29, 0.82)} -- cycle;\n"
    s += f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(x - 0.33, 0.97)} -- {P(x - 0.25, 0.52)} -- {P(x + 0.25, 0.52)} -- {P(x + 0.33, 0.97)};\n"
    s += lab(x, -0.15, "fusion : le sel seul,\\\\chauffé vers $801$ °C", LO, "north")
    return tikz(s)


FIGURES["x5_corrige"] = dissoudre_fondre()


def bocal_x6():
    d = D["x"]
    s = bocal(0.0, 0.0, True, True)
    s += rep(0.3, 1.07, 0.85, 1.55, "huile d’olive :\\\\$0{,}91$ g par mL", "west", LV)
    s += rep(0.3, 0.85, 0.85, 0.35, "saumure :\\\\$1{,}05$ g par mL", "west", LV)
    s += lab(1.0, -0.15, "le moins « lourd » se place au-dessus", LV, "north")
    GEOM["x6"] = d["olive"] < d["saumure"]
    return tikz(s)


FIGURES["x6_corrige"] = bocal_x6()
_t7, _, _ = tab([["phrase fausse", "correction"], ["« disparu »", "on le retrouve\\\\en évaporant l’eau"], ["« il fond »", "dissolution,\\\\sans chauffer"],
                 ["« eau tiède\\\\inutile »", "chauffer :\\\\plus vite"], ["« l’huile\\\\coule »", "l’huile reste\\\\au-dessus"]],
                [2.4, 3.2], h=0.9, verts={(i, 1) for i in range(1, 5)})
FIGURES["x7_corrige"] = tikz(_t7)
