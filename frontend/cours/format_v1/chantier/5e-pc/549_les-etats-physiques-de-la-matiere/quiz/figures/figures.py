# -*- coding: utf-8 -*-
r"""Figures du quiz « Les états physiques de la matière » (physique-chimie 5e, notion 549).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins et modèle particulaire repris du cours (../../figures/figures.py) : billes, gaz dispersé, liquide déposé,
loupe à grains, balance électronique, bécher, bouteille, Soleil, « fumée » de gouttelettes.
Rigueur : la surface libre est tracée horizontale dans le verre penché, à la hauteur qui conserve l'aire d'eau du verre
droit ; le verre penché repose sur un coin ; la tige d'une pompe ou d'une seringue suit son piston ; le piston de la
seringue est exactement face à la graduation lue ; un gaz comprimé garde ses particules (comptées) ; la bouteille de
plongée et l'air libre sont à la même échelle (2 400 L = cube de 1,34 m) ; vapeur d'eau invisible, buée, rosée, nuage et
« fumée » = gouttelettes d'eau liquide. Énoncés et contexte sans vert et sans la réponse ; vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig549_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG = "legG"
LN = "legN"
LB = "legB"
L = "leg"
EAU, HUILE, MIEL = _c.EAU_C, _c.HUILE_C, _c.MIEL_C
R = _c.R
tikz, lab, fleche, carte = _c.tikz, _c.lab, _c.fleche, _c.carte
balance2, becher2, bouteille, billes, disperse = _c.balance2, _c.becher2, _c.bouteille, _c.billes, _c.disperse
zoom_liquide, fleches_agitation, tas_sucre, loupe_grains, soleil, fumee = (
    _c.zoom_liquide, _c.fleches_agitation, _c.tas_sucre, _c.loupe_grains, _c.soleil, _c.fumee)
ACIER = "yellow!55!orange!55"                    # bouteille de plongée

# Données relues par verif_quiz.py
D = {
    "a1": {"ang": 25, "w": 0.9, "h": 1.5, "lvl0": 0.75},     # verre : inclinaison (°), largeur, hauteur, niveau droit (cm)
    "a2": {"L": 2.4, "avant": 2.25, "apres": 1.3, "tige": 1.4},
    "a3": {"v0": 50, "v": 35, "vmax": 60, "pas": 5, "lab": 10, "k": 0.07, "tige": 1.95},
    "b3": {"n": 10, "L1": 2.9, "div": 2, "tige": 1.7},
    "x": {"vb": 12, "vair": 2400, "vide": 14.6, "pleine": 17.5, "g_par_L": 1.2},
    "echelle": 1.5,                                            # x2 : cm de dessin par mètre
    "bloc": {"d": 0.17, "h": 0.66},                            # bouteille de 12 L : diamètre, hauteur (m)
}
GEOM = {}                                        # positions dessinées, relues par la vérification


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


# ====================================================================== a1 : le verre penché
def rot(px, py, ang, x, y):
    a = math.radians(ang)
    return (px + (x - px) * math.cos(a) - (y - py) * math.sin(a), py + (x - px) * math.sin(a) + (y - py) * math.cos(a))


def aire_sous(poly, H):
    """Aire de la partie du polygone située sous la droite horizontale y = H (Sutherland-Hodgman + lacet)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        pin, qin = p[1] <= H, q[1] <= H
        if pin:
            out.append(p)
        if pin != qin:
            t = (H - p[1]) / (q[1] - p[1])
            out.append((p[0] + t * (q[0] - p[0]), H))
    return abs(sum(out[i][0] * out[(i + 1) % len(out)][1] - out[(i + 1) % len(out)][0] * out[i][1] for i in range(len(out)))) / 2


def verre_penche(x, y, d, eau=True, cor=False):
    """Verre (bécher sans bec) incliné de d['ang'] degrés, posé sur son coin bas gauche en (x - w/2, y). La surface libre
    est horizontale, à la hauteur qui garde l'aire d'eau du verre droit (w × lvl0)."""
    ang, w, h = d["ang"], d["w"], d["h"]
    px, py = x - w / 2, y
    coins = [rot(px, py, ang, *c) for c in ((x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h))]
    cible = w * d["lvl0"]
    lo, hi = coins[1][1], min(coins[2][1], coins[3][1])
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if aire_sous(coins, mid) < cible else (lo, mid)
    lvl = (lo + hi) / 2
    GEOM["a1"] = {"coins": coins, "lvl": lvl, "aire": aire_sous(coins, lvl), "cible": cible}
    rr = f"rotate around={{{ang}:{P(px, py)}}}"
    s = ""
    if eau:
        s += (f"\\begin{{scope}}\n\\clip[{rr}] {P(x - w / 2, y)} rectangle {P(x + w / 2, y + h)};\n"
              f"\\fill[{EAU}] {P(x - 2, y - 1)} rectangle {P(x + 2, lvl)};\n"
              f"\\draw[blue!55!black,line width=0.8pt] {P(x - 2, lvl)} -- {P(x + 2, lvl)};\n\\end{{scope}}\n")
    s += f"\\draw[verre,{rr}] {P(x - w / 2, y + h)} -- {P(x - w / 2, y)} -- {P(x + w / 2, y)} -- {P(x + w / 2, y + h)};\n"
    if cor:
        (bx, by), (tx, ty) = coins[1], coins[2]
        t = (lvl - by) / (ty - by)
        xi = bx + t * (tx - bx)
        s += f"\\draw[{VD},line width=0.8pt,dashed] {P(xi + 0.06, lvl)} -- {P(xi + 1.0, lvl)};\n"
        s += lab(xi + 1.06, lvl, "horizontale", LV, "west")
    return s


def verre_droit(x, y, d):
    w, h = d["w"], d["h"]
    return (f"\\fill[{EAU}] {P(x - w / 2 + 0.03, y + 0.03)} rectangle {P(x + w / 2 - 0.03, y + d['lvl0'])};\n"
            f"\\draw[blue!55!black,line width=0.8pt] {P(x - w / 2 + 0.03, y + d['lvl0'])} -- {P(x + w / 2 - 0.03, y + d['lvl0'])};\n"
            f"\\draw[verre] {P(x - w / 2, y + h)} -- {P(x - w / 2, y)} -- {P(x + w / 2, y)} -- {P(x + w / 2, y + h)};\n")


XA1 = 4.0


def a1(cor=False):
    d = D["a1"]
    s = verre_droit(0.0, 0.0, d) + verre_penche(XA1, 0.0, d, eau=cor, cor=cor)
    s += f"\\draw[otInk!70,line width=0.9pt] {P(-0.9, 0)} -- {P(XA1 + 2.0, 0)};\n"
    s += fleche(0.7, 0.6, 2.7, 0.6, "flN") + lab(1.7, 0.75, "Mia penche\\\\le verre", LN, "south")
    s += lab(0.0, -0.15, "verre droit", L, "north") + lab(XA1 - 0.2, -0.15, "verre penché,\\\\eau immobile", L, "north")
    if not cor:
        cx, cy = rot(XA1 - d["w"] / 2, 0.0, d["ang"], XA1, 0.75)
        s += f"\\node[font=\\otRegular\\fontsize{{14}}{{16}}\\selectfont,text=otNavy] at {P(cx, cy)} {{?}};\n"
    else:
        s += lab(2.0, -0.95, "au repos, la surface libre reste horizontale,\\\\parallèle à la table, pas au fond du verre", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = a1()
FIGURES["a1_corrige"] = a1(True)


# ====================================================================== a2 : la pompe bouchée ; b3 : son modèle
def pompe(x, y, xp, L_, tige, demi=0.27, fill="otInk!6", pts=None, depart=None):
    """Pompe (ou seringue) horizontale bouchée à gauche ; l'air va de x à x + xp ; la tige suit le piston."""
    s = f"\\fill[{fill}] {P(x, y - demi + 0.02)} rectangle {P(x + xp, y + demi - 0.02)};\n"
    if pts:
        s += billes(pts)
    s += (f"\\draw[verre] {P(x + L_, y + 0.07)} -- {P(x + L_, y + demi)} -- {P(x, y + demi)} -- {P(x, y - demi)} -- "
          f"{P(x + L_, y - demi)} -- {P(x + L_, y - 0.07)};\n")
    s += f"\\draw[otInk!70,line width=0.8pt] {P(x, y + 0.07)} -- {P(x - 0.35, y + 0.07)} {P(x, y - 0.07)} -- {P(x - 0.35, y - 0.07)};\n"
    s += f"\\filldraw[fill=otInk!65,draw=otInk!85] {P(x - 0.47, y - 0.12)} rectangle {P(x - 0.35, y + 0.12)};\n"
    if depart is not None:
        s += f"\\draw[otInk!45,line width=0.6pt,dashed] {P(x + depart, y - demi + 0.02)} rectangle {P(x + depart + 0.1, y + demi - 0.02)};\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!80] {P(x + xp, y - demi + 0.02)} rectangle {P(x + xp + 0.1, y + demi - 0.02)};\n"
    s += f"\\draw[otInk!70,line width=2pt] {P(x + xp + 0.1, y)} -- {P(x + xp + 0.1 + tige, y)};\n"
    s += f"\\draw[otInk!80,line width=1.8pt,line cap=round] {P(x + xp + 0.1 + tige, y - 0.34)} -- {P(x + xp + 0.1 + tige, y + 0.34)};\n"
    return s


def a2(cor=False):
    d = D["a2"]
    xp = d["apres"] if cor else d["avant"]
    s = pompe(0.0, 0.0, xp, d["L"], d["tige"], depart=d["avant"] if cor else None)
    s += lab(xp / 2, 0.0, "air", L, "center") if xp > 1.0 else ""
    s += lab(-0.6, 0.0, "embout\\\\bouché", L, "east")
    poignee = xp + 0.1 + d["tige"]
    GEOM["a2" + ("c" if cor else "e")] = {"piston": xp, "poignee": poignee, "fin": d["L"]}
    if not cor:
        s += fleche(poignee + 1.6, 0.0, poignee + 0.25, 0.0, "flN") + lab(poignee + 0.95, 0.42, "Jade pousse", LN, "south")
    else:
        s += lab(d["avant"] + 0.05, -0.35, "piston\\\\au départ", LG, "north")
        s += lab(1.2, -1.15, "le piston avance : l’air se laisse comprimer,\\\\il occupe un volume plus petit", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = a2()
FIGURES["a2_corrige"] = a2(True)


def b3(cor=False):
    d = D["b3"]
    n, L1, tige = d["n"], d["L1"], d["tige"]
    L2 = L1 / d["div"]
    yh, demi = 1.75, 0.6
    pts1 = disperse(n, 0.0, yh - demi, L1, yh + demi, 4, dmin=0.55)
    s = pompe(0.0, yh, L1, L1 + 0.15, tige, demi=demi, fill="white", pts=pts1)
    s += lab(L1 + 0.25 + tige, yh, f"${n}$ particules", L, "west")
    if cor:
        pts2 = disperse(n, 0.0, -demi, L2, demi, 10, dmin=0.36)
        s += pompe(0.0, 0.0, L2, L1 + 0.15, tige, demi=demi, fill="white", pts=pts2, depart=L1)
        s += lab(1.5, -0.8, "toujours $10$ particules, plus rapprochées,\\\\en désordre : rien n’est entré ni sorti", LV, "north")
        GEOM["b3"] = {"n1": len(pts1), "n2": len(pts2), "L1": L1, "L2": L2, "pts2": pts2}
    else:
        s += pompe(0.0, 0.0, L2, L1 + 0.15, tige, demi=demi, fill="white")
        s += f"\\node[font=\\otRegular\\fontsize{{14}}{{16}}\\selectfont,text=otNavy] at {P(L2 / 2, 0.0)} {{?}};\n"
    s += lab(L2 + 0.25 + tige, 0.0, "volume\\\\divisé par $2$", L, "west")
    return tikz(s)


FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(True)


# ====================================================================== a3 : la seringue graduée
def seringue_g(x, y, d, cor=False):
    k, v, vmax, demi = d["k"], d["v"], d["vmax"], 0.3
    L_ = vmax * k + 0.1
    s = pompe(x, y, v * k, L_, d["tige"], demi=demi, depart=d["v0"] * k if cor else None)
    traits, nombres = [], []
    for g in range(d["pas"], vmax + 1, d["pas"]):
        long_ = g % d["lab"] == 0
        traits.append(g)
        s += f"\\draw[otInk!75,line width={0.6 if long_ else 0.4}pt] {P(x + g * k, y + demi)} -- {P(x + g * k, y + demi + (0.2 if long_ else 0.11))};\n"
        if long_:
            nombres.append(g)
            s += f"\\node[legP,anchor=south] at {P(x + g * k, y + demi + 0.22)} {{{g}}};\n"
    s += lab(x + vmax * k + 0.32, y + demi + 0.22, "mL", "legP", "south west")
    GEOM["a3" + ("c" if cor else "e")] = {"x0": x, "k": k, "piston": x + v * k, "traits": traits, "nombres": nombres}
    return s


def a3(cor=False):
    d = D["a3"]
    s = seringue_g(0.0, 0.0, d, cor)
    s += lab(-0.6, 0.0, "bouchée", L, "east")
    xp = d["v"] * d["k"]
    if cor:
        s += fleche(xp, -1.3, xp, -0.36, "flV") + lab(xp, -1.35, "piston face au trait $35$ :\\\\$V = 35$ mL", LV, "north")
        s += lab(d["v0"] * d["k"] + 0.05, -0.36, "départ :\\\\$50$ mL", LG, "north")
        s += lab(1.7, -2.3, "$10 \\div 2 = 5$ mL entre deux traits ; $30 + 5 = 35$ mL", LV, "north")
        s += lab(1.7, -2.8, "l’air est passé de $50$ mL à $35$ mL : il est comprimé", LG, "north")
    return tikz(s)


FIGURES["a3_enonce"] = a3()
FIGURES["a3_corrige"] = a3(True)


# ====================================================================== a4 : semoule et huile
def a4(cor=False):
    s = tas_sucre(0.0, 0.0) + becher2(2.8, 0.0, 0.5, HUILE, 1.1, 1.2)
    if not cor:
        s += lab(0.0, -0.15, "semoule", L, "north") + lab(2.8, -0.15, "huile", L, "north")
    else:
        s += lab(0.0, -0.15, "semoule :\\\\surface\\\\en tas", LV, "north") + lab(2.8, -0.15, "huile :\\\\surface plane\\\\et horizontale", LV, "north")
        s += loupe_grains(5.5, 0.75, 0.7) + lab(5.5, -0.15, "à la loupe :\\\\des grains\\\\solides", LV, "north")
        s += lab(2.8, -1.45, "les deux prennent la forme du bécher ;\\\\la semoule est un solide en poudre", LG, "north")
    return tikz(s)


FIGURES["a4_enonce"] = a4()
FIGURES["a4_corrige"] = a4(True)


# ====================================================================== a5 : quatre observations
def piece(x, y):
    return (f"\\filldraw[fill=yellow!50!orange!40,draw=otInk!70,line width=0.7pt] {P(x, y + 0.4)} circle (0.36);\n"
            f"\\draw[otInk!55,line width=0.5pt] {P(x, y + 0.4)} circle (0.27);\n")


def theiere(x, y):
    s = f"\\filldraw[fill=brown!30,draw=otInk!75,line width=0.7pt] {P(x + 0.38, y + 0.38)} -- {P(x + 0.78, y + 0.78)} -- {P(x + 0.84, y + 0.72)} -- {P(x + 0.42, y + 0.22)} -- cycle;\n"
    s += f"\\draw[otInk!75,line width=1.6pt] {P(x - 0.42, y + 0.55)} .. controls {P(x - 0.85, y + 0.6)} and {P(x - 0.8, y + 0.15)} .. {P(x - 0.4, y + 0.2)};\n"
    s += f"\\filldraw[fill=brown!30,draw=otInk!75,line width=0.7pt] {P(x, y + 0.4)} ellipse (0.47 and 0.4);\n"
    s += f"\\filldraw[fill=brown!45,draw=otInk!75,line width=0.6pt] {P(x - 0.06, y + 0.8)} rectangle {P(x + 0.06, y + 0.9)};\n"
    return s


def pot_miel(x, y):
    s = f"\\fill[{MIEL}] {P(x - 0.33, y + 0.03)} rectangle {P(x + 0.33, y + 0.6)};\n"
    s += f"\\draw[otInk!75,line width=0.8pt,rounded corners=2pt] {P(x - 0.36, y + 0.78)} -- {P(x - 0.36, y)} -- {P(x + 0.36, y)} -- {P(x + 0.36, y + 0.78)};\n"
    s += f"\\filldraw[fill=otOrange!60,draw=otInk!75,line width=0.6pt] {P(x - 0.42, y + 0.78)} rectangle {P(x + 0.42, y + 0.92)};\n"
    return s


def soupe(x, y):
    s = f"\\fill[orange!35] {P(x - 0.43, y + 0.03)} rectangle {P(x + 0.43, y + 0.4)};\n"
    s += f"\\draw[otInk!80,line width=1.0pt] {P(x - 0.46, y + 0.55)} -- {P(x - 0.46, y)} -- {P(x + 0.46, y)} -- {P(x + 0.46, y + 0.55)};\n"
    s += f"\\draw[black!75,line width=2.5pt,line cap=round] {P(x + 0.48, y + 0.42)} -- {P(x + 0.95, y + 0.5)};\n"
    for dx in (-0.25, 0.0, 0.25):
        s += (f"\\draw[otInk!40,line width=0.7pt] {P(x + dx, y + 0.65)} .. controls {P(x + dx + 0.12, y + 0.8)} and {P(x + dx - 0.12, y + 0.95)} .. "
              f"{P(x + dx, y + 1.1)};\n")
    return s


def a5_dessins():
    s = piece(0.0, 0.0) + theiere(2.0, 0.0) + pot_miel(3.9, 0.0) + soupe(5.6, 0.0)
    for x, t in ((0.0, "pièce"), (2.0, "thé : $250$ mL"), (3.9, "miel"), (5.6, "soupe")):
        s += lab(x, -0.15, t, L, "north")
    return s


FIGURES["a5_enonce"] = tikz(a5_dessins())
_t5, _x5, _b5 = tab([["observation", "propriété"], ["pièce :\\\\même forme", "solide :\\\\forme propre"],
                     ["thé :\\\\toujours $250$ mL", "liquide :\\\\volume propre"], ["miel :\\\\forme du pot", "liquide : pas\\\\de forme propre"],
                     ["odeur dans\\\\toute la cuisine", "gaz : occupe\\\\tout l’espace"]], [3.2, 3.2], h=0.9,
                    verts={(i, 1) for i in range(1, 5)})
FIGURES["a5_corrige"] = tikz(_t5, lab(_x5[2] / 2, _b5 - 0.15, "un liquide garde son volume,\\\\mais prend la forme du récipient", LG, "north"))


# ====================================================================== b1 : l'huile et le modèle
def b1(cor=False):
    s = bouteille(0.0, 0.0, 0.75, HUILE, h=1.9, w=0.9)
    cx, cy, RR = 2.9, 0.9, 0.85
    s += f"\\draw[otInk!60,line width=0.6pt] {P(0.0, 0.55)} circle (0.16);\n"
    s += f"\\draw[otInk!40,line width=0.5pt] {P(0.12, 0.66)} -- {P(cx - 0.35, cy + 0.78)} {P(0.12, 0.44)} -- {P(cx - 0.35, cy - 0.78)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=1.2pt] {P(cx, cy)} circle ({RR});\n"
    s += lab(0.0, -0.15, "huile", L, "north")
    if cor:
        pts = [p for p in _c.desordonne(90, cx - RR, cy - RR - 0.02, 2 * RR, 18) if math.hypot(p[0] - cx, p[1] - cy) <= RR - R - 0.015]
        GEOM["b1"] = {"pts": pts, "c": (cx, cy, RR)}
        s += billes(pts) + lab(cx, -0.15, "serrées et en désordre :\\\\elles glissent\\\\les unes sur les autres", LV, "north")
    else:
        s += f"\\node[font=\\otRegular\\fontsize{{14}}{{16}}\\selectfont,text=otNavy] at {P(cx, cy)} {{?}};\n"
        s += lab(cx, -0.15, "modèle des particules", L, "north")
    return tikz(s)


FIGURES["b1_enonce"] = b1()
FIGURES["b1_corrige"] = b1(True)


# ====================================================================== b2 : la rosée
BRINS = [(0.3, 0.95, 1), (0.7, 1.15, -1), (1.1, 0.85, 1), (1.5, 1.2, 1), (1.9, 0.9, -1), (2.3, 1.1, 1), (2.7, 0.95, -1),
         (3.1, 1.2, 1), (3.5, 0.9, 1), (3.9, 1.05, -1)]


def bez(p0, p1, p2, t):
    return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))


def b2(cor=False):
    s = f"\\fill[brown!22] {P(0.0, -0.25)} rectangle {P(4.3, 0.0)};\n\\draw[otInk!70,line width=0.9pt] {P(0.0, 0.0)} -- {P(4.3, 0.0)};\n"
    gouttes = []
    for x, h, sg in BRINS:
        p0, p1, p2 = (x, 0.0), (x + 0.05 * sg, 0.55 * h), (x + 0.24 * sg, h)
        s += f"\\draw[olive!65!black,line width=1.3pt,line cap=round] {P(*p0)} .. controls {P(*p1)} .. {P(*p2)};\n"
        gouttes += [bez(p0, p1, p2, 0.62), p2]
    for gx, gy in gouttes:
        s += f"\\filldraw[fill=cyan!30,draw=blue!55!black,line width=0.4pt] {P(gx, gy)} circle (0.06);\n"
    s += soleil(5.0, 1.0, 0.25)
    if not cor:
        s += lab(2.15, -0.4, "le matin, des gouttes sur l’herbe du jardin", LG, "north")
    else:
        s += lab(2.15, 1.75, "vapeur d’eau de l’air : invisible", LB, "south")
        for gx, gy in (gouttes[5], gouttes[13]):
            s += f"\\draw[blue!55!black,line width=0.8pt,dashed,-{{Stealth[length=2mm]}}] {P(gx, 1.7)} -- {P(gx, gy + 0.12)};\n"
        s += lab(2.15, -0.4, "sur l’herbe refroidie par la nuit, la vapeur d’eau\\\\devient des gouttes d’eau liquide : la rosée", LV, "north")
    return tikz(s)


FIGURES["b2_enonce"] = b2()
FIGURES["b2_corrige"] = b2(True)


# ====================================================================== b4 : le voyage de l'eau
def b4(cor=False):
    s = f"\\fill[cyan!30] {P(0.0, 0.0)} rectangle {P(2.8, 0.45)};\n\\draw[blue!55!black,line width=0.8pt] {P(0.0, 0.45)} -- {P(2.8, 0.45)};\n"
    s += (f"\\filldraw[fill=brown!25,draw=brown!60!black,line width=0.7pt,line join=round] {P(2.8, 0.0)} -- {P(2.8, 0.45)} -- {P(3.4, 0.6)} -- "
          f"{P(4.6, 1.0)} -- {P(5.6, 0.8)} -- {P(6.4, 0.7)} -- {P(6.4, 0.0)} -- cycle;\n")
    s += f"\\draw[otInk!70,line width=0.9pt] {P(0.0, 0.0)} -- {P(6.4, 0.0)};\n"
    s += soleil(0.7, 2.6, 0.3)
    for cx, cy, r in ((4.4, 2.55, 0.32), (5.3, 2.55, 0.32), (4.85, 2.7, 0.42)):
        s += f"\\filldraw[fill=otInk!10,draw=otInk!35,line width=0.5pt] {P(cx, cy)} circle ({r});\n"
    for k in range(6):
        xa = 4.35 + 0.2 * k
        s += f"\\draw[blue!55!black,line width=0.7pt] {P(xa, 2.1)} -- {P(xa - 0.15, 1.45)};\n"
    s += lab(1.4, 0.22, "mer", L, "center") + lab(1.35, 2.6, "Soleil", L, "west") + lab(5.8, 2.65, "nuage", L, "west")
    s += lab(5.45, 1.75, "pluie", L, "west")
    if cor:
        s += num_v(1.4, 0.75, 1)
        s += f"\\draw[{VD},line width=1.0pt,dashed,-{{Stealth[length=2.3mm]}}] {P(1.7, 0.9)} -- {P(3.9, 2.3)};\n"
        s += num_v(2.57, 1.95, 2) + num_v(4.85, 3.4, 3) + num_v(3.95, 1.7, 4)
        s += lab(3.2, -0.15, "1 évaporation ; 2 vapeur invisible qui monte ;\\\\3 gouttelettes du nuage ; 4 pluie", LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = b4()
FIGURES["b4_corrige"] = b4(True)


# ====================================================================== b5 : les notes de Sofia
def bol_chocolat(x, y):
    s = (f"\\filldraw[fill=otInk!10,draw=otInk!75,line width=0.8pt] {P(x - 0.62, y + 0.55)} arc[start angle=180,end angle=360,"
         f"x radius=0.62,y radius=0.55] -- cycle;\n")
    s += f"\\filldraw[fill=brown!55,draw=otInk!75,line width=0.6pt] {P(x, y + 0.55)} ellipse (0.62 and 0.08);\n"
    return s


def cafe(x, y):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!65,line width=0.6pt] {P(x, y + 0.05)} ellipse (0.75 and 0.1);\n"
    s += f"\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.5pt,rounded corners=2pt] {P(x - 0.55, y + 0.09)} -- {P(x, y + 0.55)} -- {P(x + 0.55, y + 0.09)} -- cycle;\n"
    for dx, dy in ((-0.25, 0.17), (0.0, 0.3), (0.2, 0.2), (-0.08, 0.15), (0.32, 0.13), (0.05, 0.42), (-0.15, 0.27)):
        s += f"\\fill[brown!75!black] {P(x + dx, y + dy)} rectangle {P(x + dx + 0.04, y + dy + 0.04)};\n"
    return s


FIGURES["b5_enonce"] = tikz(bouteille(0.0, 0.0, 0.0, EAU, h=1.7, w=0.8), cafe(2.5, 0.0), bol_chocolat(5.1, 0.0), fumee(5.1, 1.05, 1.0, 1.0),
                            lab(0.0, -0.15, "bouteille\\\\« vide »", L, "north"), lab(2.5, -0.15, "café moulu\\\\versé", L, "north"),
                            lab(5.1, -0.15, "chocolat chaud et\\\\« fumée » blanche", L, "north"))
FIGURES["b5_corrige"] = tikz(carte([("bouteille « vide » : pleine d’air", LV),
                                    ("café moulu : un solide, pas un liquide", LO),
                                    ("« fumée » : gouttes d’eau liquide", LV),
                                    ("l’air invisible a une masse", LO),
                                    ("eau au repos : surface horizontale", LV)], larg=6.6, titre="les notes de Sofia"),
                             lab(0.0, -0.15, "vert : juste ; orange : faux, corrigé", LG, "north"))


# ====================================================================== épreuve : le baptême de plongée de Samir
def bloc(x, y, w=0.66, h=1.55, nom=None):
    """Bouteille de plongée debout, posée en (x, y) : corps arrondi en haut, robinet."""
    s = (f"\\filldraw[fill={ACIER},draw=otInk!75,line width=0.7pt] {P(x - w / 2, y)} -- {P(x - w / 2, y + h - w / 2)} "
         f"arc[start angle=180,end angle=0,radius={w / 2:.3f}] -- {P(x + w / 2, y)} -- cycle;\n")
    s += f"\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.5pt] {P(x - 0.06, y + h)} rectangle {P(x + 0.06, y + h + 0.13)};\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.5pt] {P(x - 0.17, y + h + 0.13)} rectangle {P(x + 0.17, y + h + 0.21)};\n"
    if nom:
        s += lab(x, y + 0.6, nom, "legP", "center")
    return s


X = D["x"]


def f_kg(m):
    return f"${str(m).replace('.', '{,}')}$ kg"


def pesees():
    s = balance2(0.0, 0.0, f_kg(X["vide"])) + bloc(0.0, 0.88, nom=f"${X['vb']}$ L")
    s += balance2(3.4, 0.0, f_kg(X["pleine"])) + bloc(3.4, 0.88, nom=f"${X['vb']}$ L")
    s += lab(0.0, -0.15, "bouteille\\\\presque vide", L, "north") + lab(3.4, -0.15, "bouteille\\\\gonflée", L, "north")
    return s


FIGURES["x_contexte"] = tikz(pesees())
FIGURES["x8_corrige"] = tikz(pesees(), lab(1.7, -1.05, f"masse de l’air ajouté : $17{{,}}5 - 14{{,}}6 = 2{{,}}9$ kg", LV, "north"),
                             lab(1.7, -1.55, "l’air est invisible, mais c’est de la matière :\\\\il a une masse", LO, "north"))
_t1, _x1, _b1 = tab([["sous l’eau", "état", "pourquoi"], ["plombs", "solide", "forme et\\\\volume propres"],
                     ["eau de mer", "liquide", "volume propre,\\\\elle coule"], ["bulles d’air", "gaz", "ni forme ni\\\\volume propres"]],
                    [2.2, 1.7, 2.9], h=0.85, verts={(i, 1) for i in range(1, 4)})
FIGURES["x1_corrige"] = tikz(_t1)


def x2():
    e, bd = D["echelle"], D["bloc"]
    a = (X["vair"] / 1000) ** (1 / 3) * e
    w, h = bd["d"] * e, bd["h"] * e
    GEOM["x2"] = {"a": a, "w": w, "h": h}
    dd = 0.35 * a
    s = f"\\draw[otInk!55,line width=0.7pt,dashed] {P(0, 0)} rectangle {P(a, a)} {P(0, a)} -- {P(dd, a + dd)} -- {P(a + dd, a + dd)} -- {P(a, a)} {P(a + dd, a + dd)} -- {P(a + dd, dd)} -- {P(a, 0)};\n"
    s += lab(a / 2, a / 2, "$2~400$ L\\\\d’air libre", L, "center")
    xb = a + dd + 2.7
    s += bloc(xb, 0.0, w=w, h=h)
    s += f"\\draw[otInk!70,line width=0.9pt] {P(-0.3, 0)} -- {P(xb + 0.7, 0)};\n"
    s += fleche(a + dd + 0.3, 0.75, xb - 0.45, 0.75, "flV") + lab((a + dd + xb) / 2 - 0.1, 0.85, "compresseur", LV, "south")
    s += lab(xb, -0.15, "bouteille\\\\de $12$ L", L, "north")
    s += lab((a + dd + xb) / 2 - 0.3, -1.05, "un gaz se comprime :\\\\tout cet air tient dans la bouteille", LV, "north")
    s += lab((a + dd + xb) / 2 - 0.3, -1.95, "dessin à l’échelle : un cube de $1{,}34$ m de côté", LG, "north")
    return tikz(s)


FIGURES["x2_corrige"] = x2()


def boite_txt(x, y, w, t, col="otNavy"):
    return (f"\\filldraw[fill={col}!6,draw={col},line width=0.8pt,rounded corners=4pt] {P(x, y)} rectangle {P(x + w, y + 0.7)};\n"
            f"\\node[legN] at {P(x + w / 2, y + 0.35)} {{{t}}};\n")


FIGURES["x3_corrige"] = tikz(boite_txt(0.0, 0.0, 1.6, "$2~400$ L"), boite_txt(3.6, 0.0, 1.3, "$12$ L"),
                             fleche(1.75, 0.35, 3.45, 0.35, "flV"), lab(2.6, 0.45, "$\\div 200$", LV, "south"),
                             lab(0.8, -0.15, "air libre", L, "north"), lab(4.25, -0.15, "dans la bouteille", L, "north"),
                             lab(2.45, -0.75, "$2~400 \\div 12 = 200$ ; on vérifie : $12 \\times 200 = 2~400$", LV, "north"))


def x4():
    s = f"\\filldraw[fill=orange!25!white,draw=otInk!55,line width=0.6pt,rounded corners=4pt] {P(-1.2, -0.2)} rectangle {P(1.2, 0.0)};\n"
    s += f"\\filldraw[fill=white!92!otInk,draw=otInk!55,line width=0.5pt,rounded corners=3pt] {P(-0.85, 0.0)} -- {P(-0.3, 0.35)} -- {P(0.0, 0.5)} -- {P(0.3, 0.35)} -- {P(0.85, 0.0)} -- cycle;\n"
    for dx, dy in ((-0.45, 0.08), (-0.2, 0.2), (0.05, 0.32), (0.25, 0.15), (0.5, 0.07), (-0.05, 0.12), (0.12, 0.05)):
        s += f"\\fill[otInk!35] {P(dx, dy)} rectangle {P(dx + 0.04, dy + 0.04)};\n"
    s += lab(0.0, -0.35, "talc dans la main :\\\\un petit tas", L, "north")
    s += loupe_grains(3.0, 0.45, 0.7) + lab(3.0, -0.35, "à la loupe :\\\\des grains solides", LV, "north")
    s += lab(1.5, -1.3, "le talc coule, mais c’est un solide en poudre", LV, "north")
    return tikz(s)


FIGURES["x4_corrige"] = x4()


def x5():
    p1 = disperse(8, 0.0, 0.0, 2.6, 1.9, 3, dmin=0.6)
    x0, y0, c = 3.7, 0.3, 1.3
    p2 = disperse(8, x0, y0, x0 + c, y0 + c, 7, dmin=0.42)
    GEOM["x5"] = {"n1": len(p1), "n2": len(p2), "p1": p1, "p2": p2}
    s = _c.boite_fermee(0.0, 0.0, 2.6, 1.9) + billes(p1) + fleches_agitation(p1, graine=3, centre=(1.3, 0.95))
    s += _c.boite_fermee(x0, y0, c, c) + billes(p2) + fleches_agitation(p2, longueur=0.15, graine=4, centre=(x0 + c / 2, y0 + c / 2))
    s += lab(1.3, -0.15, "air libre", L, "north") + lab(x0 + c / 2, y0 - 0.15, "air comprimé\\\\(bouteille)", L, "north")
    s += lab(2.3, -0.95, "les mêmes $8$ particules, plus rapprochées,\\\\toujours en désordre et agitées : c’est encore un gaz", LV, "north")
    return tikz(s)


FIGURES["x5_corrige"] = x5()


def x6():
    s = f"\\draw[otInk!80,line width=1.4pt] {P(-1.15, 0.5)} -- {P(-1.6, 0.55)} {P(1.15, 0.5)} -- {P(1.6, 0.55)};\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!85,line width=1.8pt,rounded corners=6pt] {P(-1.15, 0.0)} rectangle {P(1.15, 1.05)};\n"
    s += f"\\filldraw[fill=otInk!10,draw=otInk!55,line width=0.6pt,rounded corners=4pt] {P(-0.98, 0.14)} rectangle {P(0.98, 0.9)};\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!85,line width=1.0pt,rounded corners=2pt] {P(-0.3, 0.0)} -- {P(-0.2, -0.45)} -- {P(0.2, -0.45)} -- {P(0.3, 0.0)} -- cycle;\n"
    for dx, dy in ((-0.75, 0.3), (-0.5, 0.65), (-0.2, 0.4), (0.1, 0.72), (0.35, 0.3), (0.6, 0.55), (0.8, 0.75), (-0.8, 0.75), (0.75, 0.3)):
        s += f"\\fill[cyan!45!blue!45] {P(dx, dy)} circle (0.045);\n"
    s += lab(0.0, 1.2, "vitre refroidie par l’eau", LG, "south")
    s += f"\\draw[otGreenDark,line width=0.5pt] {P(0.84, 0.55)} -- {P(1.75, 0.2)};\n" + lab(1.8, 0.2, "buée : gouttelettes\\\\d’eau liquide", LV, "west")
    s += f"\\draw[blue!55!black,line width=0.8pt,dashed,-{{Stealth[length=2mm]}}] {P(0.0, -0.32)} -- {P(0.0, 0.3)};\n"
    s += lab(0.0, -0.8, "souffle par le nez : vapeur d’eau, invisible", LB, "north")
    s += lab(0.3, -1.35, "au contact de la vitre froide, la vapeur d’eau\\\\devient des gouttelettes d’eau liquide", LV, "north")
    return tikz(s)


FIGURES["x6_corrige"] = x6()


def x7():
    s = f"\\draw[otInk!70,line width=0.9pt] {P(-0.8, 0)} -- {P(0.8, 0)};\n" + bloc(0.0, 0.0, nom=f"${X['vb']}$ L")
    cx, cy, RR = 2.9, 0.95, 0.8
    pts = disperse(5, cx - 0.55, cy - 0.55, cx + 0.55, cy + 0.55, 4, dmin=0.4)
    GEOM["x7"] = pts
    s += f"\\draw[otInk!60,line width=0.6pt] {P(0.0, 1.1)} circle (0.16);\n"
    s += f"\\draw[otInk!40,line width=0.5pt] {P(0.12, 1.21)} -- {P(cx - 0.3, cy + 0.74)} {P(0.12, 0.99)} -- {P(cx - 0.3, cy - 0.74)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=1.2pt] {P(cx, cy)} circle ({RR});\n" + billes(pts)
    s += fleches_agitation(pts, longueur=0.2, graine=5, centre=(cx, cy))
    s += lab(0.0, -0.15, "bouteille\\\\« vide »", L, "north") + lab(cx, -0.15, "encore de l’air :\\\\il occupe les $12$ L", LV, "north")
    s += lab(1.25, -1.05, "un gaz occupe tout l’espace qui lui est offert", LG, "north")
    return tikz(s)


FIGURES["x7_corrige"] = x7()
