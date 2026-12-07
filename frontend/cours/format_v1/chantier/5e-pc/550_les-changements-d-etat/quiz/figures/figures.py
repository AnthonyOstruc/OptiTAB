# -*- coding: utf-8 -*-
r"""Figures du quiz « Les changements d'état » (physique-chimie 5e, notion 550).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : coupelle, compte-gouttes, glaçon, bocal, casserole, balance,
thermomètre, « fumée » de gouttelettes, courbes de température, modèle particulaire.
Rigueur : un palier de température pour un corps pur (acide stéarique vers 70 °C ; neige à 0 °C puis ébullition à
90 °C à 3 000 m) ; la courbe de chauffage de la neige suit un chauffage régulier (pentes et durées tirées des capacités
thermiques de la glace et de l'eau et de la chaleur de fusion, relues par verif_quiz.py) ; masse conservée dans un pot
fermé ; 100 mL d'eau liquide → environ 109 cm³ de glace ; sulfate de cuivre anhydre blanc → bleu ; vapeur d'eau
invisible, buée et « nuage » = gouttelettes d'eau liquide, au-dessus d'un intervalle transparent. Énoncés et contexte
sans vert et sans la réponse ; vert foncé = réponses ; orange = pièges.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig550_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG, LN, LB, LR, L = "legG", "legN", "legB", "legR", "leg"
EAU, GLACE, BLEU_CU = _c.EAU_C, _c.GLACE_C, _c.BLEU_CU
CIRE_S, CIRE_L = _c.CIRE_S, _c.CIRE_L
CHOCO, CHOCO_L = "brown!70!black", "brown!70!black!75"
R = _c.R
tikz, lab, fleche, graphe_t = _c.tikz, _c.lab, _c.fleche, _c.graphe_t
balance2, becher2, bocal, glacon, coupelle, compte_gouttes = _c.balance2, _c.becher2, _c.bocal, _c.glacon, _c.coupelle, _c.compte_gouttes
casserole, thermometre, fumee, soleil, oeil, cube3d, billes = _c.casserole, _c.thermometre, _c.fumee, _c.soleil, _c.oeil, _c.cube3d, _c.billes

# Données relues par verif_quiz.py
D = {
    "a3": {"pts": [(0, 90), (4, 70), (14, 70), (20, 45)]},           # refroidissement de l'acide stéarique (min, °C)
    "x": {"m": 600, "t0": -10, "teb": 90, "c_glace": 2.1, "c_eau": 4.18, "Lf": 334, "P": 25050,   # g, °C, J/(g·°C), J/g, J/min
          "pts": [(0, -10), (0.5, 0), (8.5, 0), (17.5, 90), (24, 90)],
          "pts2": [(0, -10), (0.25, 0), (4.25, 0), (8.75, 90), (24, 90)]},                         # réchaud deux fois plus fort
    "b1": {"m": 350},
    "b3": {"glace": 327, "eau": 300},
    "x5": {"eau": 500, "glace": 545},
    "gel": (100, 109),                                               # 100 mL d'eau liquide → 109 cm³ de glace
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


# ====================================================================== a1 : la bougie
def bougie(x, y, h=1.4, w=0.7):
    s = f"\\filldraw[fill={CIRE_S},draw=otInk!60,line width=0.6pt] {P(x - w / 2, y)} rectangle {P(x + w / 2, y + h)};\n"
    s += (f"\\filldraw[fill={CIRE_L},draw=otOrange!60,line width=0.4pt] {P(x - w / 2 + 0.07, y + h)} .. controls {P(x - 0.16, y + h - 0.2)} and "
          f"{P(x + 0.16, y + h - 0.2)} .. {P(x + w / 2 - 0.07, y + h)} -- cycle;\n")
    yb = y + h + 0.1
    s += (f"\\filldraw[fill=yellow!65!orange!80,draw=otOrange!85!black,line width=0.5pt] {P(x, yb)} .. controls {P(x + 0.24, yb + 0.1)} and "
          f"{P(x + 0.12, yb + 0.5)} .. {P(x, yb + 0.78)} .. controls {P(x - 0.12, yb + 0.5)} and {P(x - 0.24, yb + 0.1)} .. {P(x, yb)} -- cycle;\n")
    s += (f"\\fill[otOrange!70] {P(x, yb + 0.05)} .. controls {P(x + 0.12, yb + 0.1)} and {P(x + 0.06, yb + 0.32)} .. {P(x, yb + 0.45)} .. controls "
          f"{P(x - 0.06, yb + 0.32)} and {P(x - 0.12, yb + 0.1)} .. {P(x, yb + 0.05)} -- cycle;\n")
    s += f"\\draw[black!80,line width=1.1pt] {P(x, y + h - 0.12)} -- {P(x, yb + 0.22)};\n"
    return s


def bougie_noms(x=0.0, y=0.0, h=1.4):
    s = bougie(x, y, h)
    s += f"\\draw[rappel] {P(x + 0.12, y + h - 0.06)} -- {P(x + 0.95, y + h + 0.3)};\n" + lab(x + 1.0, y + h + 0.3, "cire liquide", L, "west")
    s += f"\\draw[rappel] {P(x + 0.39, y + 0.6)} -- {P(x + 0.95, y + 0.6)};\n" + lab(x + 1.0, y + 0.6, "cire solide", L, "west")
    s += f"\\draw[rappel] {P(x - 0.16, y + h + 0.5)} -- {P(x - 0.75, y + h + 0.5)};\n" + lab(x - 0.8, y + h + 0.5, "flamme", L, "east")
    return s


FIGURES["a1_enonce"] = tikz(bougie_noms())
FIGURES["a1_corrige"] = tikz(bougie_noms(),
                             "\\node[etat] at (-0.8,-0.9) {cire solide};\n", "\\node[etat] at (3.4,-0.9) {cire liquide};\n",
                             fleche(0.35, -0.9, 2.15, -0.9, "flR"), lab(1.25, -0.8, "fusion", LR, "south"),
                             lab(1.3, -1.5, "la flamme chauffe la cire : fusion,\\\\de l’état solide à l’état liquide", LV, "north"))


# ====================================================================== a2 : le bol oublié
def bol(x, y, niv, w0=0.55, w1=0.8, h=0.6):
    """Bol (coupe trapézoïdale) posé en (x, y) ; eau jusqu'à la hauteur niv (cm)."""
    s = ""
    if niv > 0:
        k = w0 + (w1 - w0) * niv / h
        s += f"\\fill[{EAU}] {P(x - w0, y)} -- {P(x + w0, y)} -- {P(x + k, y + niv)} -- {P(x - k, y + niv)} -- cycle;\n"
        s += f"\\draw[blue!55!black,line width=0.7pt] {P(x - k, y + niv)} -- {P(x + k, y + niv)};\n"
    s += f"\\draw[otInk!75,line width=1.0pt,line join=round] {P(x - w1, y + h)} -- {P(x - w0, y)} -- {P(x + w0, y)} -- {P(x + w1, y + h)};\n"
    return s


N1, N2 = 0.48, 0.28


def bols(cor=False):
    s = "\\draw[brown!60!black,line width=2pt] (-1.1,0) -- (4.6,0);\n"
    s += bol(0.0, 0.0, N1) + bol(3.4, 0.0, N2)
    k = 0.55 + 0.25 * N1 / 0.6
    s += f"\\draw[otMuted,line width=0.6pt,dashed] {P(3.4 - k, N1)} -- {P(3.4 + k + 0.35, N1)};\n"
    s += lab(3.4 + k + 0.4, N1, "niveau\\\\de lundi", LG, "west")
    s += thermometre(1.7, 0.15, 1.2, 0.4) + lab(1.85, 1.0, "$20$ °C", LR, "west")
    s += lab(0.0, -0.15, "lundi", L, "north") + lab(3.4, -0.15, "vendredi", L, "north")
    if cor:
        for dx in (-0.25, 0.05, 0.35):
            s += (f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] {P(3.4 + dx, N2 + 0.12)} .. controls {P(3.4 + dx + 0.12, N2 + 0.35)} "
                  f"and {P(3.4 + dx - 0.12, N2 + 0.6)} .. {P(3.4 + dx, N2 + 0.85)};\n")
        s += lab(3.4, 1.45, "vapeur d’eau (invisible)", LG, "south")
        s += lab(1.9, -0.75, "évaporation à $20$ °C : lente,\\\\à la surface de l’eau", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = bols()
FIGURES["a2_corrige"] = bols(True)

# ====================================================================== a3 : refroidissement de l'acide stéarique
A3 = D["a3"]["pts"]
(t0_, _), (ta3, th3), (tb3, _), _ = A3
GEOM["a3"] = {"debut": ta3, "fin": tb3, "theta": th3}
FIGURES["a3_enonce"] = graphe_t([(A3, "blue!65!black")], 20, 30, 105, "0,2,...,20", "30,40,...,100")
FIGURES["a3_corrige"] = graphe_t([(A3, "blue!65!black")], 20, 30, 105, "0,2,...,20", "30,40,...,100",
                                 extra=(f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:{ta3},30) -- (axis cs:{ta3},{th3});\n"
                                        f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:{tb3},30) -- (axis cs:{tb3},{th3});\n"
                                        f"\\draw[{VD},line width=0.8pt,<->,>={{Stealth[length=2mm]}}] (axis cs:{ta3},38) -- (axis cs:{tb3},38);\n"),
                                 legende=f"palier de ${ta3}$ à ${tb3}$ min : ${tb3} - {ta3} = {tb3 - ta3}$ min")


# ====================================================================== a4 : quatre observations
def gel(x, y):
    s = f"\\filldraw[fill=cyan!6,draw=otInk!70,line width=0.7pt,rounded corners=2pt] {P(x - 0.32, y)} rectangle {P(x + 0.32, y + 0.9)};\n"
    s += f"\\fill[cyan!28] {P(x - 0.27, y + 0.05)} rectangle {P(x + 0.27, y + 0.55)};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] {P(x - 0.09, y + 0.9)} rectangle {P(x + 0.09, y + 1.1)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] {P(x - 0.2, y + 1.1)} rectangle {P(x + 0.2, y + 1.24)};\n"
    s += f"\\draw[otInk!70,line width=1.3pt] {P(x + 0.15, y + 1.17)} -- {P(x + 0.48, y + 1.17)};\n"
    s += f"\\fill[cyan!45] {P(x + 0.5, y + 1.02)} circle (0.05);\n"
    return s


def toile(x, y, r=0.62):
    cx, cy = x, y + r + 0.05
    s = ""
    for k in range(8):
        a = k * math.pi / 4 + 0.2
        s += f"\\draw[otInk!50,line width=0.4pt] {P(cx, cy)} -- {P(cx + r * math.cos(a), cy + r * math.sin(a))};\n"
    for rr in (0.2, 0.38, 0.56):
        pts = [(cx + rr * math.cos(k * math.pi / 4 + 0.2), cy + rr * math.sin(k * math.pi / 4 + 0.2)) for k in range(8)]
        s += f"\\draw[otInk!50,line width=0.4pt] " + " -- ".join(P(a, b) for a, b in pts) + " -- cycle;\n"
        for a, b in pts:
            s += f"\\filldraw[fill=white,draw=cyan!50!blue,line width=0.35pt] {P(a, b)} circle (0.04);\n"
    return s


def volcan(x, y):
    s = (f"\\filldraw[fill=brown!40,draw=brown!60!black,line width=0.7pt,line join=round] {P(x - 0.85, y)} -- {P(x - 0.18, y + 1.0)} -- "
         f"{P(x + 0.18, y + 1.0)} -- {P(x + 0.85, y)} -- cycle;\n")
    s += f"\\fill[orange!85!red] {P(x - 0.12, y + 1.0)} -- {P(x + 0.06, y + 1.0)} -- {P(x - 0.2, y + 0.42)} -- {P(x - 0.38, y + 0.42)} -- cycle;\n"
    s += f"\\fill[black!60] {P(x - 0.38, y + 0.42)} -- {P(x - 0.2, y + 0.42)} -- {P(x - 0.36, y + 0.02)} -- {P(x - 0.6, y + 0.02)} -- cycle;\n"
    return s


def carbonique(x, y):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt] {P(x, y + 0.08)} ellipse (0.7 and 0.14);\n"
    s += f"\\draw[otMuted,line width=0.6pt,dashed] {P(x - 0.42, y + 0.1)} rectangle {P(x + 0.42, y + 0.92)};\n"
    s += cube3d(x - 0.25, y + 0.1, 0.4, "white", "otInk!3", "otInk!12")
    return s


def quatre():
    s = gel(0.0, 0.0) + toile(2.1, 0.0) + volcan(4.2, 0.0) + carbonique(6.3, 0.0)
    for x, t in ((0.0, "gel sur\\\\les mains"), (2.1, "toile\\\\givrée"), (4.2, "lave qui\\\\refroidit"), (6.3, "glace\\\\carbonique")):
        s += lab(x, -0.2, t, L, "north")
    return s


FIGURES["a4_enonce"] = tikz(quatre())
_t4, _, _ = tab([["observation", "changement", "nom"],
                 ["gel des mains", "liquide $\\to$ gaz", "vaporisation"],
                 ["toile givrée", "gaz $\\to$ solide", "condensation"],
                 ["lave refroidie", "liquide $\\to$ solide", "solidification"],
                 ["glace carbonique", "solide $\\to$ gaz", "sublimation"]],
                [3.3, 2.9, 2.6], verts=((1, 2), (2, 2), (3, 2), (4, 2)))
FIGURES["a4_corrige"] = tikz(_t4)


# ====================================================================== a5 : la marmite et le torchon
def marmite_torchon(cor=False):
    s = casserole(0.0, 0.0, larg=1.8, haut=1.15, eau=0.85, bulles=True, manche=0.8)
    s += "\\draw[otInk!60,line width=1.2pt] (3.9,0) -- (3.9,1.75) (6.0,0) -- (6.0,1.75);\n\\draw[otInk!60,line width=0.6pt] (3.9,1.7) -- (6.0,1.7);\n"
    s += "\\filldraw[fill=red!12,draw=red!50!black,line width=0.6pt] (4.4,0.75) rectangle (5.5,1.7);\n"
    s += "\\draw[red!55!black,line width=0.7pt] (4.4,0.95) -- (5.5,0.95) (4.4,1.5) -- (5.5,1.5);\n"
    s += "\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.4pt] (4.52,1.62) rectangle (4.62,1.84) (5.28,1.62) rectangle (5.38,1.84);\n"
    s += "\\fill[cyan!50] (4.7,0.6) circle (0.04) (5.15,0.5) circle (0.04);\n"
    s += fleche(2.15, 1.0, 3.3, 1.0, "flG") + fleche(2.15, 1.35, 3.3, 1.35, "flG") + lab(2.72, 1.45, "vent", LG, "south")
    if cor:
        s += lab(0.0, -0.45, "ébullition : bulles de\\\\vapeur d’eau dans tout\\\\le liquide, vers $100$ °C", LV, "north")
        s += lab(4.95, -0.15, "évaporation lente,\\\\en surface ; le vent\\\\l’accélère", LV, "north")
    else:
        s += lab(0.0, -0.45, "marmite d’eau\\\\pour le riz", L, "north") + lab(4.95, -0.15, "torchon\\\\mouillé", L, "north")
    return tikz(s)


FIGURES["a5_enonce"] = marmite_torchon()
FIGURES["a5_corrige"] = marmite_torchon(True)


# ====================================================================== b1 : le pot de chocolat
def pot(x, y, apres):
    s = ""
    if apres:
        s += f"\\fill[{CHOCO_L}] {P(x - 0.47, y + 0.03)} rectangle {P(x + 0.47, y + 0.25)};\n"
        s += f"\\draw[{CHOCO},line width=0.6pt] {P(x - 0.47, y + 0.25)} -- {P(x + 0.47, y + 0.25)};\n"
    else:
        for j in range(3):
            for i in range(5 if j % 2 == 0 else 4):
                px = x - 0.36 + 0.18 * i + (0.09 if j % 2 else 0.0)
                s += f"\\fill[{CHOCO}] {P(px, y + 0.1 + 0.12 * j)} circle (0.07);\n"
    return s + bocal(x, y, 1.0, 1.1, None)


def pesee_choco(cor=False):
    m = D["b1"]["m"]
    s = balance2(0.0, 0.0, f"${m}$ g") + pot(0.0, 0.88, False)
    s += balance2(3.8, 0.0, f"${m}$ g" if cor else "?") + pot(3.8, 0.88, True)
    s += fleche(0.8, 1.45, 3.0, 1.45, "flN") + lab(1.9, 1.55, "au bain-marie", LN, "south")
    s += lab(0.0, -0.15, "avant : pépites\\\\de chocolat", L, "north") + lab(3.8, -0.15, "après : chocolat\\\\fondu", L, "north")
    if cor:
        s += lab(1.9, -1.1, f"pot fermé : rien n’entre, rien ne sort ;\\\\la masse reste ${m}$ g", LV, "north")
    GEOM.setdefault("b1", {})["cor" if cor else "enonce"] = (m, m if cor else None)
    return tikz(s)


FIGURES["b1_enonce"] = pesee_choco()
FIGURES["b1_corrige"] = pesee_choco(True)


# ====================================================================== b2 : la couleur du test
def flacon_brun(x, y):
    s = f"\\filldraw[fill=brown!55!black!75,draw=otInk!80,line width=0.7pt,rounded corners=2pt] {P(x - 0.35, y)} rectangle {P(x + 0.35, y + 0.9)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] {P(x - 0.27, y + 0.25)} rectangle {P(x + 0.27, y + 0.6)};\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.6pt] {P(x - 0.22, y + 0.9)} rectangle {P(x + 0.22, y + 1.1)};\n"
    return s


FIGURES["b2_enonce"] = tikz(flacon_brun(0.0, 0.0), lab(0.0, -0.15, "sulfate de cuivre\\\\anhydre (flacon fermé)", L, "north"),
                            coupelle(2.6, 0.2, "otInk!4"), lab(2.6, -0.15, "coupelle\\\\vide", L, "north"),
                            becher2(4.6, 0.0, 0.5, EAU, 0.8, 0.8), compte_gouttes(4.6, 0.3), lab(4.6, -0.15, "eau", L, "north"))
FIGURES["b2_corrige"] = tikz(coupelle(0.0, 0.0, "white"), lab(0.0, -0.3, "sans eau :\\\\poudre blanche", L, "north"),
                             fleche(0.9, 0.0, 2.1, 0.0, "flN"), lab(1.5, 0.12, "+ eau", LN, "south"),
                             coupelle(3.0, 0.0, "white", BLEU_CU), lab(3.0, -0.3, "avec de l’eau :\\\\elle devient bleue", LB, "north"),
                             lab(1.5, -1.3, "c’est l’inverse : blanc sans eau,\\\\bleu avec de l’eau", LV, "north"))

# ====================================================================== b3 : le bloc de glace
G3 = D["b3"]
FIGURES["b3_enonce"] = tikz(glacon(-0.6, 0.0, 1.1), lab(0.0, -0.15, f"bloc de glace :\\\\${G3['glace']}$ cm$^3$", L, "north"),
                            fleche(1.15, 0.7, 2.45, 0.7, "flR"), lab(1.8, 0.8, "il fond", LR, "south"),
                            becher2(3.4, 0.0, 0.75, EAU, 1.0, 1.2), lab(3.4, -0.15, "eau liquide :\\\\? mL", L, "north"))
_t3, _x3, _y3 = tab([["glace (cm$^3$)", f"${D['gel'][1]}$", f"${G3['glace']}$"],
                     ["eau liquide (mL)", f"${D['gel'][0]}$", f"${G3['eau']}$"]], [2.9, 1.3, 1.3], h=0.6, verts=((1, 2),))
_k3 = G3["glace"] // D["gel"][1]
FIGURES["b3_corrige"] = tikz(_t3, fleches_prop(_x3, 0.0, _y3, f"$\\times {_k3}$"),
                             lab(2.75, _y3 - 0.95, f"${G3['glace']} \\div {D['gel'][1]} = {_k3}$ ; ${D['gel'][0]} \\times {_k3} = {G3['eau']}$ mL", LV, "north"))


# ====================================================================== b4 : le test de Théo
FIGURES["b4_enonce"] = tikz(flacon_brun(0.0, 0.0), lab(0.0, -0.15, "sulfate de cuivre\\\\anhydre", L, "north"),
                            coupelle(2.45, 0.2, "otInk!4"), lab(2.45, -0.15, "coupelle", L, "north"),
                            compte_gouttes(4.5, 0.3), lab(4.5, -0.15, "compte-\\\\gouttes", L, "north"),
                            becher2(6.6, 0.0, 0.6, "cyan!6", 0.8, 0.9), lab(6.6, -0.15, "liquide\\\\à tester", L, "north"))


def etapes_test():
    s = ""
    xs = (0.0, 2.3, 4.6, 6.9)
    s += coupelle(xs[0], 0.0, "white")
    s += coupelle(xs[1], 0.0, "white") + compte_gouttes(xs[1] + 0.05, 0.4) + f"\\fill[cyan!45] {P(xs[1] + 0.05, 0.28)} circle (0.035);\n"
    s += coupelle(xs[2], 0.0, "white", BLEU_CU) + oeil(xs[2] - 0.15, 0.75, 1)
    s += coupelle(xs[3], 0.0, "white", BLEU_CU)
    for k, (x, t, st) in enumerate(zip(xs, ("poudre\\\\blanche", "gouttes du\\\\liquide", "observer\\\\la couleur",
                                             "bleu : il y a\\\\de l’eau"), (L, L, L, LV))):
        s += num_v(x, 1.45, k + 1) + lab(x, -0.3, t, st, "north")
        if k < 3:
            s += fleche(x + 0.72, 0.0, x + 1.58, 0.0, "flN")
    return tikz(s)


FIGURES["b4_corrige"] = etapes_test()


# ====================================================================== b5 : le cahier de Maëlle
def vitre(x, y):
    s = f"\\filldraw[fill=cyan!5,draw=otInk!75,line width=1.2pt] {P(x - 0.6, y)} rectangle {P(x + 0.6, y + 1.5)};\n"
    s += f"\\fill[otInk!12] {P(x - 0.54, y + 0.06)} rectangle {P(x + 0.54, y + 0.95)};\n"
    for i in range(7):
        for j in range(5):
            s += f"\\fill[otInk!45] {P(x - 0.45 + 0.15 * i + (0.07 if j % 2 else 0.0), y + 0.15 + 0.17 * j)} circle (0.025);\n"
    return s


def trois(cor=False):
    s = vitre(0.0, 0.0)
    s += balance2(3.0, 0.0, "$80$ g") + bocal(3.0, 0.88, 1.0, 1.1) + glacon(2.78, 0.92, 0.4)
    s += casserole(6.2, 0.0, larg=1.4, haut=0.8, eau=0.55, bulles=True, manche=0.55) + fumee(6.2, 1.35, 1.1, 1.0)
    if cor:
        s += lab(0.0, -0.15, "buée :\\\\gouttelettes\\\\d’eau liquide", LV, "north")
        s += lab(3.0, -0.15, "après la fusion :\\\\toujours $80$ g", LV, "north")
        s += lab(6.2, -0.45, "« nuage » :\\\\gouttelettes ;\\\\vapeur invisible", LV, "north")
    else:
        s += lab(0.0, -0.15, "vitre\\\\embuée", L, "north") + lab(3.0, -0.15, "glaçon dans un\\\\bocal fermé", L, "north")
        s += lab(6.2, -0.45, "casserole\\\\qui bout", L, "north")
    return tikz(s)


FIGURES["b5_enonce"] = trois()
FIGURES["b5_corrige"] = trois(True)

# ====================================================================== épreuve : le camping de Lila
X = D["x"]


def courbe_x(extra="", legende=None, st_leg="legV", series=None):
    return graphe_t(series or [(X["pts"], "red!70!black")], 24, -15, 105, "0,4,...,24", "-10,0,...,100", extra=extra,
                    legende=legende, st_leg=st_leg, height="5.6cm")


FIGURES["x_contexte"] = courbe_x(legende="chauffage régulier de $600$ g de neige\\\\à $3~000$ m d’altitude", st_leg="legN")


def tente(cor=True):
    s = "\\draw[otInk!60,line width=0.8pt] (-0.4,0) -- (3.0,0);\n"
    s += "\\filldraw[fill=otOrange!20,draw=otOrange!75!black,line width=1.0pt,line join=round] (0,0) -- (1.3,1.7) -- (2.6,0) -- cycle;\n"
    gouttes = []
    for t in (0.22, 0.36, 0.5, 0.64, 0.78):
        gouttes.append((t * 1.3 + 0.09 * 0.794, t * 1.7 - 0.09 * 0.607))
        gouttes.append((2.6 - t * 1.3 - 0.09 * 0.794, t * 1.7 - 0.09 * 0.607))
    for a, b in gouttes:
        s += f"\\fill[cyan!45!blue!60] {P(a, b)} circle (0.045);\n"
    s += f"\\draw[rappel] {P(gouttes[5][0] + 0.06, gouttes[5][1])} -- {P(2.95, 1.35)};\n" + lab(3.0, 1.35, "gouttelettes\\\\d’eau liquide", L, "west")
    s += f"\\draw[rappel] {P(1.3, 0.45)} -- {P(2.95, 0.35)};\n" + lab(3.0, 0.35, "vapeur d’eau de l’air\\\\(gaz invisible)", L, "west")
    s += f"\\draw[rappel] {P(0.5, 0.654)} -- {P(-0.2, 1.1)};\n" + lab(-0.25, 1.1, "toile froide", LB, "east")
    return s


FIGURES["x1_corrige"] = tikz(tente(), "\\node[etat] at (-0.2,-1.0) {gaz};\n", "\\node[etat] at (4.0,-1.0) {liquide};\n",
                             fleche(0.85, -1.0, 2.95, -1.0, "flB"), lab(1.9, -0.9, "liquéfaction", LB, "south"),
                             lab(1.9, -1.6, "la toile froide refroidit la vapeur d’eau :\\\\gaz $\\to$ liquide, c’est une liquéfaction", LV, "north"))


def chaussette(x, yt):
    pts = [(x, yt), (x + 0.32, yt), (x + 0.32, yt - 0.7), (x + 0.6, yt - 0.82), (x + 0.62, yt - 0.97), (x + 0.1, yt - 1.05), (x, yt - 0.9)]
    s = (f"\\filldraw[fill=otNavy!30,draw=otNavy!80!black,line width=0.7pt,rounded corners=2pt] "
         + " -- ".join(P(a, b) for a, b in pts) + " -- cycle;\n")
    s += f"\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.4pt] {P(x + 0.11, yt - 0.08)} rectangle {P(x + 0.21, yt + 0.12)};\n"
    return s


FIGURES["x2_corrige"] = tikz(
    "\\filldraw[fill=otNavy!30,draw=otNavy!80!black,line width=0.7pt] (0,0.5) circle (0.45);\n",
    "\\draw[otNavy!80!black,line width=0.5pt] (-0.38,0.7) .. controls (0,0.45) .. (0.4,0.72) (-0.42,0.35) .. controls (0,0.6) .. (0.38,0.28);\n",
    lab(0.0, -0.1, "en boule :\\\\peu de surface,\\\\séchage lent", LO, "north"),
    "\\draw[otInk!60,line width=1.2pt] (2.2,0) -- (2.2,1.6) (5.2,0) -- (5.2,1.6);\n\\draw[otInk!60,line width=0.6pt] (2.2,1.5) -- (5.2,1.5);\n",
    chaussette(2.6, 1.5), chaussette(3.9, 1.5), soleil(6.0, 1.6),
    lab(3.7, -0.1, "étalées : beaucoup\\\\de surface, séchage\\\\plus rapide", LV, "north"))
FIGURES["x3_corrige"] = courbe_x(extra=f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:0,{X['teb']}) -- (axis cs:{X['pts'][3][0]},{X['teb']});\n",
                                 legende="second palier, à $90$ °C : l’eau bout")
FIGURES["x4_corrige"] = courbe_x(extra=(f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:{X['pts'][1][0]},-15) -- (axis cs:{X['pts'][1][0]},0);\n"
                                        f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:{X['pts'][2][0]},-15) -- (axis cs:{X['pts'][2][0]},0);\n"),
                                 legende="premier palier, à $0$ °C : la neige fond ;\\\\neige et eau liquide sont mélangées")
_t5, _x5, _y5 = tab([["eau liquide (mL)", f"${D['gel'][0]}$", f"${D['x5']['eau']}$"],
                     ["glace (cm$^3$)", f"${D['gel'][1]}$", f"${D['x5']['glace']}$"]], [2.9, 1.3, 1.3], h=0.6, verts=((1, 2),))
_k5 = D["x5"]["eau"] // D["gel"][0]
FIGURES["x5_corrige"] = tikz(_t5, fleches_prop(_x5, 0.0, _y5, f"$\\times {_k5}$"),
                             lab(2.75, _y5 - 0.95, f"${D['gel'][1]} \\times {_k5} = {D['x5']['glace']}$ : la glace occupe\\\\environ ${D['x5']['glace']}$ cm$^3$", LV, "north"))
FIGURES["x6_corrige"] = tikz(coupelle(0.0, 0.0, "white"), lab(0.0, -0.3, "poudre\\\\blanche", L, "north"),
                             fleche(0.8, 0.0, 2.2, 0.0, "flN"), lab(1.5, 0.3, "+ gouttelettes", LN, "south"),
                             coupelle(3.0, 0.0, "white", BLEU_CU), lab(3.0, -0.3, "bleu : les gouttelettes\\\\contiennent de l’eau", LV, "north"),
                             lab(1.5, -1.3, "le test ne dit pas si l’eau est pure", LO, "north"))
FIGURES["x7_corrige"] = courbe_x(series=[(X["pts"], "red!70!black"), (X["pts2"], "otOrange!85!black,dashed")],
                                 extra=f"\\draw[{VD},line width=0.8pt,dashed] (axis cs:0,{X['teb']}) -- (axis cs:{X['pts2'][3][0]},{X['teb']});\n",
                                 legende="pendant l’ébullition : palier à $90$ °C ;\\\\en pointillés, réchaud plus fort : même palier")


def tasse(x, y):
    s = f"\\fill[{CHOCO_L}] {P(x - 0.39, y + 0.03)} -- {P(x + 0.39, y + 0.03)} -- {P(x + 0.47, y + 0.75)} -- {P(x - 0.47, y + 0.75)} -- cycle;\n"
    s += f"\\draw[otInk!75,line width=1.0pt,line join=round] {P(x - 0.52, y + 0.9)} -- {P(x - 0.42, y)} -- {P(x + 0.42, y)} -- {P(x + 0.52, y + 0.9)};\n"
    s += f"\\draw[otInk!75,line width=1.2pt] {P(x - 0.5, y + 0.72)} .. controls {P(x - 0.88, y + 0.72)} and {P(x - 0.88, y + 0.25)} .. {P(x - 0.45, y + 0.25)};\n"
    return s


def loupe_sucre(cx, cy, RR):
    pts = [p for p in _c.desordonne(90, cx - RR, cy - RR - 0.02, 2 * RR, 7) if math.hypot(p[0] - cx, p[1] - cy) <= RR - R - 0.015]
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] {P(cx, cy)} circle ({RR});\n"
    s += "".join(_c.bille(a, b, R, _c.SUCRE if k % 5 == 2 else _c.MOL) for k, (a, b) in enumerate(pts))
    GEOM["x8"] = {"n": len(pts), "sucre": sum(1 for k in range(len(pts)) if k % 5 == 2), "pts": pts, "c": (cx, cy, RR)}
    s += _c.bille(cx + RR + 0.3, cy + 0.3, R, _c.SUCRE) + lab(cx + RR + 0.5, cy + 0.3, "sucre", L, "west")
    s += _c.bille(cx + RR + 0.3, cy - 0.15, R, _c.MOL) + lab(cx + RR + 0.5, cy - 0.15, "boisson", L, "west")
    return s


_caramel = casserole(0.0, 0.0, larg=1.2, haut=0.7, eau=0.35, manche=0.6).replace(f"\\fill[{EAU}]", "\\fill[orange!45]").replace(
    "cyan!50!black", "orange!60!black")
FIGURES["x8_corrige"] = tikz(_caramel, lab(0.0, -0.45, "fusion :\\\\sucre seul\\\\vers $185$ °C", LO, "north"),
                             tasse(3.0, 0.0), f"\\draw[otInk!55,line width=0.6pt] {P(3.25, 0.5)} -- {P(4.1, 0.56)};\n", loupe_sucre(4.9, 0.85, 0.85),
                             lab(4.0, -0.25, "dissolution : le sucre\\\\se disperse dans le liquide", LV, "north"))
