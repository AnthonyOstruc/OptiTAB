# -*- coding: utf-8 -*-
r"""Figures du quiz « Mélanges et corps purs » (physique-chimie 5e, notion 551).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : récipients et mélanges, décantation, coupelle à résidu,
filtration (entonnoir posé sur l'erlenmeyer, papier filtre, résidu, filtrat), plaque chauffante, balance, courbes.
Rigueur : un corps pur bout à température constante (palier du distillat à 100 °C) ; l'eau salée commence à bouillir
au-dessus de 100 °C et sa température continue de monter (pas de palier) ; le sel dissous traverse le filtre ; une eau
limpide peut laisser un résidu ; masses et proportionnalités relues par verif_quiz.py. Énoncés et contexte sans vert
et sans la réponse ; vert foncé = réponses ; orange = pièges.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig551_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG, LN, LB, LR, L = "legG", "legN", "legB", "legR", "leg"
EAU, HUILE = _c.EAU_C, _c.HUILE_C
BOUE, DEPOT = _c.BOUE_C, _c.DEPOT_C
tikz, lab, fleche, graphe_t, carte, rep = _c.tikz, _c.lab, _c.fleche, _c.graphe_t, _c.carte, _c.rep
balance2, becher2, bouteille, plaque, coupelle2 = _c.balance2, _c.becher2, _c.bouteille, _c.plaque, _c.coupelle2
recipient, decant, filtration, points, surface = _c.recipient, _c.decant, _c.filtration, _c.points, _c.surface
PTS_F, CB_F = _c.PTS_F, _c.CB_F

# Données relues par verif_quiz.py
D = {
    "a3": {"filtre": 1.3, "total": 2.1},                     # g
    "b2": {"pts": [(0, 90), (3, 101), (12, 105)]},           # eau salée : début d'ébullition vers 101 °C, pas de palier
    "b3": {"v": 400, "c": 30},                               # mL, g/L
    "x": {"v": 250, "m": 150, "pts": [(0, 20), (8, 100), (14, 100)]},   # mL de filtrat, mg de résidu ; distillat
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


def liquide(x, y, fill, niv=0.85, w=0.9, h=1.15):
    """Bécher contenant un liquide homogène (limpide)."""
    return (f"\\fill[{fill}] {P(x - w / 2 + 0.03, y + 0.03)} rectangle {P(x + w / 2 - 0.03, y + niv)};\n"
            + surface(x - w / 2 + 0.03, x + w / 2 - 0.03, y + niv) + becher2(x, y, 0, EAU, w, h))


# ====================================================================== a1 : un corps pur
def lingot(x, y):
    s = (f"\\filldraw[fill=yellow!60!orange!75,draw=orange!60!black,line width=0.7pt,line join=round] {P(x - 0.55, y)} -- {P(x + 0.55, y)} -- "
         f"{P(x + 0.42, y + 0.36)} -- {P(x - 0.42, y + 0.36)} -- cycle;\n")
    s += (f"\\filldraw[fill=yellow!45!orange!45,draw=orange!60!black,line width=0.7pt,line join=round] {P(x - 0.42, y + 0.36)} -- "
          f"{P(x + 0.42, y + 0.36)} -- {P(x + 0.3, y + 0.52)} -- {P(x - 0.3, y + 0.52)} -- cycle;\n")
    return s


def brique(x, y):
    s = f"\\filldraw[fill=violet!30,draw=otInk!70,line width=0.7pt] {P(x - 0.35, y)} rectangle {P(x + 0.35, y + 1.15)};\n"
    s += f"\\filldraw[fill=violet!18,draw=otInk!70,line width=0.7pt] {P(x - 0.35, y + 1.15)} -- {P(x, y + 1.32)} -- {P(x + 0.35, y + 1.15)} -- cycle;\n"
    s += f"\\draw[otOrange!80,line width=1.6pt] {P(x + 0.12, y + 1.25)} -- {P(x + 0.3, y + 1.65)};\n"
    s += f"\\fill[violet!55] {P(x - 0.2, y + 0.45)} circle (0.07) {P(x - 0.05, y + 0.58)} circle (0.07) {P(x + 0.1, y + 0.45)} circle (0.07) {P(x - 0.05, y + 0.32)} circle (0.07);\n"
    return s


XA1 = (0.0, 2.2, 4.4, 6.6)


def quatre_a1(cor=False):
    s = lingot(XA1[0], 0.0) + bouteille(XA1[1], 0.0, 0.85, EAU, h=1.5, w=0.7) + brique(XA1[2], 0.0) + liquide(XA1[3], 0.0, "red!22", 0.75, 0.8, 1.0)
    if cor:
        txt = (("une seule\\\\substance :\\\\corps pur", LV), ("mélange :\\\\eau et sels", LO), ("mélange :\\\\eau, sucres…", LO),
               ("mélange :\\\\eau, sucre…", LO))
    else:
        txt = (("lingot\\\\d’or pur", L), ("eau de source\\\\limpide", L), ("jus « $100$~\\%\\\\pur jus »", L), ("sirop de\\\\fraise dilué", L))
    for x, (t, st) in zip(XA1, txt):
        s += lab(x, -0.15, t, st, "north")
    return tikz(s)


FIGURES["a1_enonce"] = quatre_a1()
FIGURES["a1_corrige"] = quatre_a1(True)


# ====================================================================== a2 : l'eau colorée
def flacon_colorant(x, y):
    s = f"\\filldraw[fill=blue!70!cyan,draw=otInk!75,line width=0.7pt,rounded corners=2pt] {P(x - 0.25, y)} rectangle {P(x + 0.25, y + 0.7)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] {P(x - 0.07, y + 0.7)} -- {P(x + 0.07, y + 0.7)} -- {P(x + 0.03, y + 1.0)} -- {P(x - 0.03, y + 1.0)} -- cycle;\n"
    return s


def eau_bleue(cor=False):
    s = flacon_colorant(0.0, 0.0) + lab(0.0, -0.15, "colorant\\\\alimentaire", L, "north")
    s += liquide(2.6, 0.0, "blue!40!cyan!45", 0.9, 1.0, 1.2) + f"\\fill[blue!70!cyan] {P(2.6, 1.45)} circle (0.05);\n"
    if cor:
        s += lab(1.9, -0.25, "une seule partie visible :\\\\mélange homogène,\\\\coloré mais limpide", LV, "north")
        s = s.replace(lab(0.0, -0.15, "colorant\\\\alimentaire", L, "north"), "")
    else:
        s += lab(2.6, -0.15, "eau et trois gouttes\\\\de colorant", L, "north")
    return tikz(s)


FIGURES["a2_enonce"] = eau_bleue()
FIGURES["a2_corrige"] = eau_bleue(True)


# ====================================================================== a3 : la pesée du filtre
def fr_(v):
    return f"{v:.1f}".replace(".", "{,}")


def pesees_filtre(cor=False):
    d = D["a3"]
    s = balance2(0.0, 0.0, f"${fr_(d['filtre'])}$ g") + f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] {P(0.0, 0.95)} ellipse (0.6 and 0.07);\n"
    s += balance2(3.4, 0.0, f"${fr_(d['total'])}$ g") + f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] {P(3.4, 0.95)} ellipse (0.6 and 0.07);\n"
    s += f"\\fill[{DEPOT}] {P(3.4, 0.97)} ellipse (0.32 and 0.05);\n"
    s += lab(0.0, -0.15, "papier filtre\\\\sec", L, "north") + lab(3.4, -0.15, "filtre et résidu\\\\séchés", L, "north")
    if cor:
        r = round(d["total"] - d["filtre"], 1)
        GEOM["a3"] = r
        s += lab(1.7, -1.1, f"${fr_(d['total'])} - {fr_(d['filtre'])} = {fr_(r)}$ g de résidu", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = pesees_filtre()
FIGURES["a3_corrige"] = pesees_filtre(True)

# ====================================================================== a4 : trouble, dépôt, résidu, filtrat
XF4 = 4.7


def mots_a4(cor=False):
    s = recipient(0.0, 0.0, "boue", graine=3) + decant(2.1, 0.0, 2, graine=6) + filtration(XF4, 0.0)
    if cor:
        s += lab(0.0, -0.15, "liquide\\\\trouble", LV, "north") + lab(2.1, -0.15, "dépôt\\\\au fond", LV, "north")
        xr, yr = PTS_F["residu"]
        xf, yf = PTS_F["filtrat"]
        s += rep(XF4 + xr, yr, XF4 + 1.05, yr + 0.15, "résidu", "west", LV) + rep(XF4 + xf, yf, XF4 + 1.05, yf + 0.1, "filtrat", "west", LV)
    else:
        s += lab(0.0, -0.15, "avant", L, "north") + lab(2.1, -0.15, "après\\\\le repos", L, "north") + lab(XF4, -0.15, "filtration", L, "north")
    return tikz(s)


FIGURES["a4_enonce"] = mots_a4()
FIGURES["a4_corrige"] = mots_a4(True)


# ====================================================================== a5 : deux eaux limpides
def deux_eaux(cor=False):
    s = ""
    for x0, res, nom, txt in ((0.0, True, "eau de source", "résidu blanc :\\\\mélange homogène"), (3.4, False, "eau déminéralisée", "aucun\\\\résidu visible")):
        s += bouteille(x0, -0.3, 0.85, EAU, h=1.5, w=0.65) + plaque(x0 + 1.3, 0.0, 1.6) + coupelle2(x0 + 1.3, 0.2, res, graine=5)
        s += lab(x0 + 0.65, -0.45, txt if cor else nom, LV if cor else L, "north")
    return tikz(s)


FIGURES["a5_enonce"] = deux_eaux()
FIGURES["a5_corrige"] = deux_eaux(True)


# ====================================================================== b1 : récupérer le sel
def gros_sel(x, y):
    g = random.Random(3)
    return "".join(f"\\filldraw[fill=white,draw=otInk!55,line width=0.35pt] {P(x + g.uniform(-0.35, 0.35), y + 0.04 + 0.08 * (k % 3))} circle (0.05);\n"
                   for k in range(18))


FIGURES["b1_enonce"] = tikz(gros_sel(0.0, 0.0), lab(0.0, -0.15, "gros sel", L, "north"), fleche(0.55, 0.5, 1.35, 0.5, "flN"),
                            liquide(2.1, 0.0, "cyan!10", 0.85, 1.0, 1.2), lab(2.1, -0.15, "eau salée\\\\limpide", L, "north"))
FIGURES["b1_corrige"] = tikz(plaque(0.0, 0.0, 1.8), coupelle2(0.0, 0.2, True, graine=7), vapeur(0.0, 0.45),
                             lab(0.0, 1.0, "vapeur d’eau", LG, "south"),
                             lab(0.0, -0.45, "évaporation : l’eau part,\\\\le sel reste dans la coupelle", LV, "north"))

# ====================================================================== b2 : pas de palier
B2 = D["b2"]["pts"]
FIGURES["b2_enonce"] = graphe_t([(B2, "otOrange!85!black")], 12, 85, 110, "0,2,...,12", "85,90,...,105")
FIGURES["b2_corrige"] = graphe_t([(B2, "otOrange!85!black")], 12, 85, 110, "0,2,...,12", "85,90,...,105",
                                 extra=f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:0,100) -- (axis cs:12,100);\n",
                                 legende="pas de palier : la température monte pendant\\\\l’ébullition, c’est un mélange ;\\\\"
                                         "en pointillés : le palier de l’eau pure, à $100$ °C")

# ====================================================================== b3 : évaporation à sec
G3 = D["b3"]
m3 = G3["v"] * G3["c"] / 1000
GEOM["b3"] = m3
FIGURES["b3_enonce"] = tikz(liquide(0.0, 0.0, "cyan!12", 0.95, 1.0, 1.2), lab(0.0, -0.15, f"${G3['v']}$ mL d’eau salée\\\\(${G3['c']}$ g de sel par litre)", L, "north"),
                            fleche(0.75, 0.6, 2.25, 0.6, "flR"), lab(1.5, 0.7, "tout\\\\évaporer", LR, "south"),
                            plaque(3.2, 0.0, 1.8), coupelle2(3.2, 0.2, True, graine=9), lab(3.2, -0.45, "sel : ? g", L, "north"))
_t3, _x3, _y3 = tab([["eau salée (L)", "$1$", f"${fr_(G3['v'] / 1000)}$"], ["sel (g)", f"${G3['c']}$", f"${m3:g}$"]], [2.7, 1.3, 1.3], h=0.6,
                    verts=((1, 2),))
FIGURES["b3_corrige"] = tikz(_t3, fleches_prop(_x3, 0.0, _y3, f"$\\times {fr_(G3['v'] / 1000)}$"),
                             lab(2.65, _y3 - 0.95, f"${G3['c']} \\times {fr_(G3['v'] / 1000)} = {m3:g}$ g de sel", LV, "north"))


# ====================================================================== b4 : quatre mélanges
def riz(x, y):
    g = random.Random(4)
    s = f"\\fill[{EAU}] {P(x - 0.42, y + 0.03)} rectangle {P(x + 0.42, y + 0.85)};\n" + surface(x - 0.42, x + 0.42, y + 0.85)
    for k in range(22):
        cx, cy, a = x + g.uniform(-0.33, 0.33), y + 0.08 + 0.07 * (k % 4), g.uniform(-40, 40)
        s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt,rotate around={{{a:.0f}:{P(cx, cy)}}}] {P(cx, cy)} ellipse (0.07 and 0.03);\n"
    return s + becher2(x, y, 0, EAU, 0.9, 1.15)


XB4 = (0.0, 2.3, 4.6, 6.9)
FIGURES["b4_enonce"] = tikz(riz(XB4[0], 0.0), liquide(XB4[1], 0.0, "blue!40!cyan!45"), liquide(XB4[2], 0.0, "blue!55!black!45"),
                            recipient(XB4[3], 0.0, "eau_huile"),
                            lab(XB4[0], -0.15, "riz et eau\\\\de cuisson", L, "north"), lab(XB4[1], -0.15, "sulfate de\\\\cuivre dissous", L, "north"),
                            lab(XB4[2], -0.15, "eau et\\\\encre", L, "north"), lab(XB4[3], -0.15, "eau et huile\\\\de colza", L, "north"))
_t4, _, _ = tab([["mélange", "technique"], ["riz et eau", "filtration"], ["sulfate de cuivre", "évaporation"], ["eau et encre", "distillation"],
                 ["eau et huile", "ampoule à décanter"]], [3.1, 3.8], verts=((1, 1), (2, 1), (3, 1), (4, 1)))
FIGURES["b4_corrige"] = tikz(_t4)


# ====================================================================== b5 : eau salée filtrée et shampoing
def shampoing(x, y):
    s = f"\\filldraw[fill=pink!45,draw=otInk!75,line width=0.7pt,rounded corners=4pt] {P(x - 0.38, y)} rectangle {P(x + 0.38, y + 1.3)};\n"
    s += f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.6pt,rounded corners=1pt] {P(x - 0.2, y + 1.3)} rectangle {P(x + 0.2, y + 1.5)};\n"
    s += f"\\fill[white] {P(x - 0.26, y + 0.45)} rectangle {P(x + 0.26, y + 0.85)};\n\\fill[green!45!black] {P(x - 0.05, y + 0.65)} ellipse (0.12 and 0.06);\n"
    return s


def salee_shampoing(cor=False):
    s = filtration(0.0, 0.0, melange="cyan!14", filtrat="cyan!14", residu=None) + shampoing(3.8, 0.0)
    if cor:
        xf, yf = PTS_F["filtrat"]
        s += rep(xf, yf, 1.05, 0.45, "filtrat :\\\\encore salé", "west", LV)
        s += lab(0.0, -0.15, "le sel dissous\\\\traverse le filtre", LV, "north")
        s += lab(3.8, -0.15, "mélange de\\\\nombreuses\\\\substances", LV, "north")
    else:
        s += lab(0.0, -0.15, "eau salée\\\\filtrée", L, "north") + lab(3.8, -0.15, "shampoing\\\\« $100$~\\% naturel »", L, "north")
    return tikz(s)


FIGURES["b5_enonce"] = salee_shampoing()
FIGURES["b5_corrige"] = salee_shampoing(True)

# ====================================================================== épreuve : l'eau de la mare
X = D["x"]
DIST = X["pts"]


def courbe_x(extra="", legende=None, st_leg="legV"):
    return graphe_t([(DIST, "blue!65!black")], 14, 0, 115, "0,2,...,14", "0,20,...,100", extra=extra, legende=legende, st_leg=st_leg)


FIGURES["x_contexte"] = courbe_x(legende="chauffage du distillat", st_leg="legN")


def bocal_mare(x, y, w=1.1, h=1.5, niv=1.2):
    xl, xr = x - w / 2 + 0.03, x + w / 2 - 0.03
    s = f"\\fill[brown!14] {P(xl, y + 0.03)} rectangle {P(xr, y + niv)};\n"
    s += f"\\fill[{DEPOT}] {P(xl, y + 0.03)} rectangle {P(xr, y + 0.17)};\n"
    s += points(xl + 0.05, y + 0.25, xr - 0.05, y + niv - 0.12, 26, 8)
    s += surface(xl, xr, y + niv)
    for dx, a in ((-0.3, 15), (0.05, -20), (0.3, 30)):
        s += f"\\fill[green!45!black,rotate around={{{a}:{P(x + dx, y + niv + 0.01)}}}] {P(x + dx, y + niv + 0.01)} ellipse (0.11 and 0.035);\n"
    s += f"\\draw[verre] {P(x - w / 2, y + h)} -- {P(x - w / 2, y)} -- {P(x + w / 2, y)} -- {P(x + w / 2, y + h)};\n"
    return s


FIGURES["x1_corrige"] = tikz(bocal_mare(0.0, 0.0),
                             carte([("eau", L), ("terre", L), ("débris de feuilles", L), ("sels minéraux dissous", L)],
                                   larg=4.3, h_l=0.5, titre="constituants", x=3.35, y=-0.15),
                             lab(1.7, -0.5, "plusieurs constituants : c’est un mélange", LV, "north"))
FIGURES["x2_corrige"] = tikz(bocal_mare(0.0, 0.0),
                             rep(0.3, 1.23, 0.95, 1.6, "débris de feuilles qui flottent", "west"),
                             rep(0.4, 0.75, 0.95, 0.8, "eau trouble", "west"),
                             rep(0.4, 0.1, 0.95, 0.05, "dépôt de terre", "west"),
                             lab(1.6, -0.3, "au moins deux parties visibles :\\\\mélange hétérogène", LV, "north"))


def etapes_x3():
    xs = (0.0, 2.3, 4.6, 6.9)
    s = decant(xs[0], 0.0, 2, graine=6) + liquide(xs[1], 0.0, "brown!8", 0.85, 1.0, 1.2) + points(xs[1] - 0.4, 0.1, xs[1] + 0.4, 0.75, 6, 2)
    s += filtration(xs[2], 0.0, melange="brown!8") + plaque(xs[3], 0.0, 1.8) + coupelle2(xs[3], 0.2, True, graine=5)
    for k, (x, t) in enumerate(zip(xs, ("repos :\\\\un dépôt", "eau du\\\\dessus", "filtration :\\\\filtrat\\\\limpide", "évaporation :\\\\un résidu"))):
        s += num_v(x, 2.5, k + 1) + lab(x, -0.45, t, LV if k == 3 else L, "north")
        if k < 3:
            s += fleche(x + 0.75, 0.6, x + 1.45 if k != 1 else x + 1.5, 0.6, "flN")
    return tikz(s)


FIGURES["x3_corrige"] = etapes_x3()
_k4 = 1000 // X["v"]
_t4x, _x4x, _y4x = tab([["filtrat (mL)", f"${X['v']}$", "$1~000$"], ["résidu (mg)", f"${X['m']}$", f"${X['m'] * _k4}$"]], [2.7, 1.3, 1.3], h=0.6,
                       verts=((1, 2),))
FIGURES["x4_corrige"] = tikz(_t4x, fleches_prop(_x4x, 0.0, _y4x, f"$\\times {_k4}$"),
                             lab(2.65, _y4x - 0.95, f"${X['m']} \\times {_k4} = {X['m'] * _k4}$ mg de résidu par litre", LV, "north"))
FIGURES["x5_corrige"] = courbe_x(extra=f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:0,100) -- (axis cs:{DIST[1][0]},100);\n",
                                 legende="palier à $100$ °C : le distillat\\\\est un corps pur, de l’eau")
_t6, _, _ = tab([["but", "technique"], ["enlever la terre", "filtration"], ["garder les sels dissous", "évaporation"],
                 ["obtenir l’eau pure", "distillation"], ["retirer les feuilles", "filtration"]], [4.2, 2.6],
                verts=((1, 1), (2, 1), (3, 1), (4, 1)))
FIGURES["x6_corrige"] = tikz(_t6, lab(3.4, -3.05, "filtrer encore ne retient pas ce qui est dissous", LO, "north"))


def filtre_noms():
    s = filtration(0.0, 0.0)
    xr, yr = PTS_F["residu"]
    xf, yf = PTS_F["filtrat"]
    s += rep(xr, yr, 1.05, yr + 0.15, "résidu : reste\\\\sur le filtre", "west", LV)
    s += rep(xf, yf, 1.05, yf + 0.1, "filtrat : liquide\\\\recueilli", "west", LV)
    return tikz(s)


FIGURES["x7_corrige"] = filtre_noms()


def interdit_gouter(x, y):
    s = liquide(x, y + 0.05, "cyan!14", 0.6, 0.7, 0.85)
    s += f"\\draw[red!75!black,line width=1.6pt] {P(x, y + 0.5)} circle (0.62);\n"
    s += f"\\draw[red!75!black,line width=1.6pt] {P(x - 0.44, y + 0.06)} -- {P(x + 0.44, y + 0.94)};\n"
    return s


FIGURES["x8_corrige"] = tikz(plaque(0.0, 0.0, 1.8), coupelle2(0.0, 0.2, True, graine=5),
                             lab(0.0, -0.45, "le filtrat évaporé\\\\laisse un résidu :\\\\ce n’est pas de l’eau pure", LV, "north"),
                             interdit_gouter(3.5, 0.0), lab(3.5, -0.45, "au laboratoire,\\\\on ne goûte jamais", LV, "north"))
