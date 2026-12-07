# -*- coding: utf-8 -*-
r"""Figures du quiz « Masse et volume » (physique-chimie 5e, notion 548).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Balance électronique (touche TARE), éprouvettes graduées, bouteille et cubes repris du cours (../../figures/figures.py).
Rigueur : valeurs définies une fois (D) et relues par verif_quiz.py ; le bas du ménisque est tracé exactement au niveau
lu (K cm par mL) ; un objet immergé a une surface dessinée ≈ montée du niveau × largeur intérieure de l'éprouvette
(GEOM) ; les trois cubes de même taille sont dessinés identiques ; masses de 100 mL : eau 100 g, huile 92 g, éthanol
79 g, lait 103 g, eau salée 120 g. Énoncés et contexte sans vert et sans la réponse ; aucun texte posé sur un trait ;
vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig548_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG = "legG"
LN = "legN"
L = "leg"
EAU, HUILE = _c.EAU_C, _c.HUILE_C
K = 0.035                                        # cm par mL dans les éprouvettes de 100 mL (comme le cours)
DEMI = 0.35                                      # demi-largeur intérieure d'une éprouvette (cm)
X2 = 4.4                                         # abscisse de la seconde éprouvette (avant / après)
tikz, lab, fr, fleche, carte = _c.tikz, _c.lab, _c.fr, _c.fleche, _c.carte
balance2, becher2, bouteille, eprouvette_g, menisque, oeil, cube3d, chaine = (
    _c.balance2, _c.becher2, _c.bouteille, _c.eprouvette_g, _c.menisque, _c.oeil, _c.cube3d, _c.chaine)

# Données relues par verif_quiz.py
D = {
    "a1": 1.35,                                  # melon (kg)
    "a2": 75,                                    # gourde (cL)
    "a3": {"v": 38, "vmin": 20, "vmax": 50, "pas": 2, "lab": 10, "k": 0.12},
    "a4": (62, 78),                              # figurine : V1, V2 (mL)
    "a5": [("lait", "$0{,}4$ L", "$400$ mL"), ("farine", "$0{,}25$ kg", "$250$ g"),
           ("sucre vanillé", "$7~500$ mg", "$7{,}5$ g"), ("eau de fleur d’oranger", "$2$ cL", "$20$ cm$^3$")],
    "b1": {"cote": 2, "cubes": [("bois", 0.7), ("aluminium", 2.7), ("cuivre", 8.96)]},
    "b2": 12,                                    # feuille d'aluminium (g)
    "b3": (100, 103, 250),                       # lait : volume (mL), masse (g), volume demandé (mL)
    "b4": {"v": 40, "m": 31.6, "table": [("eau", 100), ("éthanol", 79), ("eau salée", 120)]},
    "b5": {"becher": 60, "total": 106, "v": 50},
    "huile": 92,                                 # masse de 100 mL d'huile (g)
    "x": {"bol": 148, "beurre": 150, "recette": 0.2, "pain": 480, "savons": 6, "fois": 3},
    "x3": {"v": 186, "vmin": 160, "vmax": 200, "pas": 2, "lab": 10, "k": 0.1},
    "x4": (54, 72, 3),                           # étoiles : V1, V2 (mL), nombre d'étoiles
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


def zoom(nom, d, fill=EAU, x=0.0, demi=0.5, cor=False):
    """Partie agrandie d'une éprouvette : traits tous les d['pas'] mL, nombres tous les d['lab'] mL ; le bas du
    ménisque est exactement au niveau d['v']. Correction : œil à la hauteur du ménisque et valeur lue."""
    v, vmin, vmax, pas, k = d["v"], d["vmin"], d["vmax"], d["pas"], d["k"]
    H = (vmax - vmin) * k
    yv = (v - vmin) * k
    s = menisque(x, yv, demi, fill, bas=0.0)
    s += f"\\draw[verre] {P(x - demi, 0)} -- {P(x - demi, H)} {P(x + demi, 0)} -- {P(x + demi, H)};\n"
    for yy in (0.0, H):
        s += f"\\draw[otInk!55,line width=0.6pt,dashed] {P(x - demi - 0.15, yy)} -- {P(x + demi, yy)};\n"
    traits, nombres = [], []
    for i in range(round((vmax - vmin) / pas) + 1):
        vv = vmin + i * pas
        long_ = vv % d["lab"] == 0
        yy = i * pas * k
        traits.append(vv)
        s += (f"\\draw[otInk!80,line width={0.6 if long_ else 0.4}pt] {P(x + demi, yy)} -- "
              f"{P(x + demi - (0.3 if long_ else 0.15), yy)};\n")
        if long_:
            nombres.append(vv)
            s += f"\\node[leg,anchor=west] at {P(x + demi + 0.08, yy)} {{{vv}}};\n"
    if cor:
        s += oeil(x - 2.2, yv, 1) + f"\\draw[{VD},line width=0.8pt,dashed] {P(x - 1.88, yv)} -- {P(x - demi - 0.05, yv)};\n"
        s += lab(x - 1.55, yv + 0.2, f"$V = {v}$ mL", LV, "south")
    GEOM[nom] = {"niveau": yv, "traits": traits, "nombres": nombres, "k": k, "vmin": vmin}
    return s


# ====================================================================== QUIZ 1 : masse, volume, mesures
def melon(x, y):
    s = f"\\filldraw[fill=yellow!50!green!40,draw=otInk!70,line width=0.6pt] {P(x, y + 0.34)} ellipse (0.56 and 0.34);\n"
    for dx in (-0.36, -0.12, 0.12, 0.36):
        s += (f"\\draw[green!45!black!55,line width=0.5pt] {P(x, y + 0.01)} .. controls {P(x + dx, y + 0.12)} and "
              f"{P(x + dx, y + 0.56)} .. {P(x, y + 0.67)};\n")
    s += f"\\draw[green!40!black,line width=1.1pt,line cap=round] {P(x, y + 0.67)} -- {P(x + 0.07, y + 0.8)};\n"
    return s


def a1(cor):
    s = balance2(0.0, 0.0, "$1{,}35$ kg") + melon(0.0, 0.88) + lab(0.0, -0.15, "le melon de Yanis", L, "north")
    if cor:
        s += "\\begin{scope}[shift={(2.1,0.3)}]\n" + chaine(["kg", "g"], gap=1.5) + "\\end{scope}\n"
        s += lab(3.85, -0.15, "$1{,}35 \\times 1~000 = 1~350$ g", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


def gourde(x):
    return bouteille(x, 0.0, 0.8, EAU, h=1.9, w=0.85) + lab(x, -0.15, "gourde de $75$ cL", L, "north")


FIGURES["a2_enonce"] = tikz(gourde(0.0))
FIGURES["a2_corrige"] = tikz(gourde(0.0), carte([("$1$ cL $= 10$ mL", L), ("$75$ cL $= 75 \\times 10 = 750$ mL", LV),
                                                ("$1$ mL $= 1$ cm$^3$, donc $750$ cm$^3$", LV)], larg=5.4, x=3.7, y=0.0))

FIGURES["a3_enonce"] = tikz(zoom("a3_enonce", D["a3"]), lab(0.0, -0.2, "partie agrandie de l’éprouvette", LG, "north"))
FIGURES["a3_corrige"] = tikz(zoom("a3_corrige", D["a3"], cor=True),
                             lab(-0.3, -0.2, "$10 \\div 5 = 2$ mL entre deux traits", LV, "north"),
                             lab(-0.3, -0.75, "bas du ménisque : $30 + 4 \\times 2 = 38$ mL", LV, "north"))


def pion(x, y, s_=1.1):
    """Figurine (pion) en métal : polygones (base, corps, col, tête), mis à l'échelle s_."""
    base = [(-0.27, 0.0), (0.27, 0.0), (0.22, 0.12), (-0.22, 0.12)]
    corps = [(-0.15, 0.12), (0.15, 0.12), (0.07, 0.72), (-0.07, 0.72)]
    col = [(-0.15, 0.72), (0.15, 0.72), (0.15, 0.79), (-0.15, 0.79)]
    tete = [(0.19 * math.cos(2 * math.pi * i / 24), 0.98 + 0.19 * math.sin(2 * math.pi * i / 24)) for i in range(24)]
    polys = [[(x + a * s_, y + b * s_) for a, b in p] for p in (base, corps, col, tete)]
    s = "".join("\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.5pt,line join=round] "
                + " -- ".join(P(a, b) for a, b in p) + " -- cycle;\n" for p in polys)
    return s, polys


def a4(cor):
    v1, v2 = D["a4"]
    fig_, polys = pion(X2, 0.03)
    GEOM["a4"] = polys
    s = eprouvette_g(0.0, 0.0, v1, 100, K, 2, 10) + eprouvette_g(X2, 0.0, v2, 100, K, 2, 10, objet=fig_)
    s += _c.lecture(0.0, 0.0, v1, K, f"$V_1 = {v1}$ mL", "gauche") + _c.lecture(X2, 0.0, v2, K, f"$V_2 = {v2}$ mL", "gauche")
    s += fleche(1.3, 3.35, X2 - 0.7, 3.35, "flN") + lab((X2 + 0.6) / 2, 3.45, "on plonge\\\\la figurine", LN, "south")
    s += lab(0.0, -0.3, "avant", L, "north") + lab(X2, -0.3, "figurine plongée", L, "north")
    if cor:
        s += lab(X2 / 2, -0.95, f"$V = {v2} - {v1} = {v2 - v1}$ mL $= {v2 - v1}$ cm$^3$", LV, "north")
    return tikz(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

FIGURES["a5_enonce"] = tikz(carte([(f"{n} : {q}", L) for n, q, _ in D["a5"]], larg=6.0, titre="pâte à crêpes de Maëlle"))
_t, _xs, _b = tab([["ingrédient", "quantité", "égale à"]] + [[n.replace("eau de ", ""), q, r] for n, q, r in D["a5"]],
                  [3.0, 2.2, 2.2], verts={(i, 2) for i in range(1, 5)})
FIGURES["a5_corrige"] = tikz(_t, lab(3.7, _b - 0.15, "$1$ kg $= 1~000$ g ; $1$ g $= 1~000$ mg", LG, "north"),
                             lab(3.7, _b - 0.7, "$1$ L $= 100$ cL $= 1~000$ mL ; $1$ mL $= 1$ cm$^3$", LG, "north"))


# ====================================================================== QUIZ 2 : comparer masse et volume
COUL_CUBES = {"bois": ("brown!30", "brown!16", "brown!45"), "aluminium": ("otInk!14", "otInk!6", "otInk!26"),
              "cuivre": ("orange!55!brown!45", "orange!45!brown!28", "orange!60!brown!62")}


def b1(cor):
    a = 0.62
    d = 0.35 * a
    s = ""
    GEOM["b1"] = []
    for i, (nom, rho) in enumerate(D["b1"]["cubes"]):
        x = 2.7 * i
        m = D["b1"]["cote"] ** 3 * rho
        s += balance2(x, 0.0, f"${fr(m)}$ g") + cube3d(x - (a + d) / 2, 0.88, a, *COUL_CUBES[nom])
        s += lab(x, -0.15, nom, L, "north")
        GEOM["b1"].append(a)
    s += lab(2.7, -0.75, "trois cubes de $2$ cm de côté", LG, "north")
    if cor:
        s += lab(2.7, -1.3, "même volume : $2 \\times 2 \\times 2 = 8$ cm$^3$ ; masses différentes", LV, "north")
    return tikz(s)


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


def feuille(x, y):
    return f"\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.6pt] {P(x - 0.72, y)} -- {P(x + 0.5, y)} -- {P(x + 0.72, y + 0.14)} -- {P(x - 0.5, y + 0.14)} -- cycle;\n"


def boule(x, y, r=0.22):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!65,line width=0.6pt] {P(x, y + r)} circle ({r});\n"
    for (a, b), (c, e) in (((-0.12, 0.1), (0.02, 0.2)), ((0.0, 0.32), (0.13, 0.22)), ((-0.08, 0.3), (-0.02, 0.14))):
        s += f"\\draw[otInk!45,line width=0.4pt] {P(x + a, y + b)} -- {P(x + c, y + e)};\n"
    return s


def b2(cor):
    m = D["b2"]
    s = balance2(0.0, 0.0, f"${m}$ g") + feuille(0.0, 0.88) + lab(0.0, -0.15, "la feuille", L, "north")
    s += fleche(1.3, 1.0, 2.3, 1.0, "flN") + lab(1.8, 1.1, "froissée", LN, "south")
    s += balance2(3.6, 0.0, f"${m}$ g" if cor else "?", VD if cor else "otInk") + boule(3.6, 0.88)
    s += lab(3.6, -0.15, "la boule", L, "north")
    if cor:
        s += lab(1.8, -0.8, f"rien enlevé, rien ajouté : même masse, ${m}$ g", LV, "north")
    return tikz(s)


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)


def b3(cor):
    v0, m0, v1 = D["b3"]
    m1 = m0 * v1 / v0
    t, xs, bas = tab([["volume de lait", f"${v0}$ mL", f"${v1}$ mL"], ["masse", f"${m0}$ g", f"${fr(m1)}$ g" if cor else "?"]],
                     [2.9, 1.8, 1.8], verts={(1, 2)} if cor else ())
    s = t
    if cor:
        c1, c2 = (xs[1] + xs[2]) / 2, (xs[2] + xs[3]) / 2
        coef = fr(v1 / v0)
        s += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] {P(c1, 0.06)} to[bend left=40] {P(c2, 0.06)};\n"
        s += lab((c1 + c2) / 2, 0.42, f"$\\times {coef}$", LV, "south")
        s += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] {P(c1, bas - 0.06)} to[bend right=40] {P(c2, bas - 0.06)};\n"
        s += lab((c1 + c2) / 2, bas - 0.42, f"$\\times {coef}$", LV, "north")
        s += lab(xs[3] / 2, bas - 1.0, f"$103 \\times {coef} = {fr(m1)}$ g", LV, "north")
    return tikz(s)


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


def b4_table(x0, verts=()):
    return tab([["liquide", "masse de $100$ mL"]] + [[n, f"${m}$ g"] for n, m in D["b4"]["table"]], [2.2, 3.5], x0=x0,
               verts=verts)


def b4(cor):
    if not cor:
        t, xs, bas = b4_table(0.0)
        s = bouteille(-1.3, bas, 0.7, "cyan!6", h=1.6, w=0.75) + lab(-1.3, bas - 0.15, "liquide\\\\inconnu", L, "north")
        return tikz(t + s)
    v, m = D["b4"]["v"], D["b4"]["m"]
    m100 = m * 100 / v
    i_ = [n for n, mm in D["b4"]["table"]].index("éthanol") + 1
    t, xs, bas = b4_table(0.0, verts={(i_, 0), (i_, 1)})
    s = t
    items = [f"${v}$ mL pèsent ${fr(m)}$ g", f"$100$ mL : ${fr(m)} \\times 100 \\div {v} = {fr(m100, 0)}$ g"]
    xc = xs[-1] / 2
    for k_, it in enumerate(items):
        yy = bas - 0.7 - 0.95 * k_
        s += f"\\filldraw[fill=otSky,draw=otNavy,line width=0.7pt,rounded corners=2pt] {P(xc - 2.9, yy - 0.3)} rectangle {P(xc + 2.9, yy + 0.3)};\n"
        s += f"\\node[leg] at {P(xc, yy)} {{{it}}};\n"
    s += fleche(xc, bas - 1.02, xc, bas - 1.33, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
    s += lab(xc, bas - 2.1, f"${fr(m100, 0)}$ g pour $100$ mL : c’est de l’éthanol", LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = b4(False)
FIGURES["b4_corrige"] = b4(True)


def b5(cor):
    d = D["b5"]
    s = balance2(0.0, 0.0, f"${d['becher']}$ g") + becher2(0.0, 0.88, 0.0) + lab(0.0, -0.15, "bécher vide", L, "north")
    s += balance2(3.2, 0.0, f"${d['total']}$ g") + becher2(3.2, 0.88, 0.45, HUILE)
    s += lab(3.2, -0.15, f"bécher et\\\\${d['v']}$ mL d’huile", L, "north")
    if cor:
        h = d["total"] - d["becher"]
        s += lab(1.6, -1.2, f"huile seule : ${d['total']} - {d['becher']} = {h}$ g", LV, "north")
        s += lab(1.6, -1.75, f"avec TARE, l’écran afficherait directement ${h}$ g", LV, "north")
        s += lab(1.6, -2.3, f"et non ${d['total']}$ g, ni ${d['v']}$ g comme pour l’eau", LO, "north")
    return tikz(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== ÉPREUVE : l'atelier savon de Lina
def bol(x, y, huile=False):
    s = ""
    if huile:
        s += f"\\fill[{HUILE}] {P(x - 0.5, y + 0.32)} .. controls {P(x - 0.42, y + 0.05)} and {P(x + 0.42, y + 0.05)} .. {P(x + 0.5, y + 0.32)} -- cycle;\n"
    s += (f"\\draw[otInk!70,line width=0.7pt] {P(x - 0.62, y + 0.5)} .. controls {P(x - 0.55, y + 0.02)} and "
          f"{P(x + 0.55, y + 0.02)} .. {P(x + 0.62, y + 0.5)};\n")
    s += f"\\draw[otInk!70,line width=0.7pt] {P(x - 0.62, y + 0.5)} -- {P(x + 0.62, y + 0.5)};\n"
    return s


X = D["x"]
FIGURES["x_contexte"] = tikz(zoom("x_contexte", D["x3"], HUILE),
                             lab(0.2, -0.2, "éprouvette de $250$ mL :\\\\partie agrandie", LG, "north"),
                             balance2(4.3, 0.0, f"${X['bol']}$ g") + bol(4.3, 0.75),
                             lab(4.3, -0.15, "bol vide\\\\sur la balance", L, "north"))

FIGURES["x1_corrige"] = tikz(balance2(0.0, 0.0, f"${X['bol']}$ g") + bol(0.0, 0.75), lab(0.0, -0.15, "bol vide", L, "north"),
                             fleche(1.3, 0.5, 2.3, 0.5, "flN"), lab(1.8, 0.6, "TARE", LN, "south"),
                             balance2(3.6, 0.0, "$0$ g", VD) + bol(3.6, 0.75), lab(3.6, -0.15, "après la tare", L, "north"),
                             lab(1.8, -0.75, "l’écran n’affiche plus que ce qu’on verse :", LV, "north"),
                             lab(1.8, -1.25, f"Lina verse le beurre jusqu’à lire ${X['beurre']}$ g", LV, "north"))
FIGURES["x2_corrige"] = tikz(carte([("$1$ L $= 1~000$ mL", L), ("$0{,}2$ L $= 0{,}2 \\times 1~000 = 200$ mL", LV),
                                    ("remplir jusqu’au trait $200$", LV)], larg=5.6, titre="convertir le volume"))
FIGURES["x3_corrige"] = tikz(zoom("x3_corrige", D["x3"], HUILE, cor=True),
                             lab(-0.3, -0.2, "$10 \\div 5 = 2$ mL entre deux traits", LV, "north"),
                             lab(-0.3, -0.75, "bas du ménisque : $180 + 3 \\times 2 = 186$ mL", LV, "north"),
                             lab(-0.3, -1.3, "il manque $200 - 186 = 14$ mL", LG, "north"))


def etoile(x, y, R=0.32, r=0.16):
    pts = [(x + (R if i % 2 == 0 else r) * math.cos(math.pi / 2 + i * math.pi / 5),
            y + (R if i % 2 == 0 else r) * math.sin(math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    return ("\\filldraw[fill=cyan!8,draw=blue!50!black,line width=0.5pt,line join=round] "
            + " -- ".join(P(a, b) for a, b in pts) + " -- cycle;\n"), pts


def x4_fig():
    v1, v2, n = D["x4"]
    s_et, polys = "", []
    for i in range(n):
        e_, pts = etoile(X2, 0.04 + 0.26 + i * 0.6)
        s_et += e_
        polys.append(pts)
    GEOM["x4"] = polys
    s = eprouvette_g(0.0, 0.0, v1, 100, K, 2, 10) + eprouvette_g(X2, 0.0, v2, 100, K, 2, 10, objet=s_et)
    s += _c.lecture(0.0, 0.0, v1, K, f"$V_1 = {v1}$ mL", "gauche") + _c.lecture(X2, 0.0, v2, K, f"$V_2 = {v2}$ mL", "gauche")
    s += fleche(1.3, 3.35, X2 - 0.7, 3.35, "flN") + lab((X2 + 0.6) / 2, 3.45, f"on plonge\\\\${n}$ étoiles", LN, "south")
    s += lab(0.0, -0.3, "avant", L, "north") + lab(X2, -0.3, f"${n}$ étoiles plongées", L, "north")
    s += lab(X2 / 2, -0.95, f"${n}$ étoiles : ${v2} - {v1} = {v2 - v1}$ mL", LV, "north")
    s += lab(X2 / 2, -1.5, f"une étoile : ${v2 - v1} \\div {n} = {(v2 - v1) // n}$ mL $= {(v2 - v1) // n}$ cm$^3$", LV, "north")
    return tikz(s)


FIGURES["x4_corrige"] = x4_fig()


def pain(x, y):
    return f"\\filldraw[fill=violet!22,draw=violet!55!black,line width=0.6pt,rounded corners=2pt] {P(x - 0.75, y)} rectangle {P(x + 0.75, y + 0.45)};\n"


def savons(x, y):
    s = ""
    for i in range(3):
        for j in range(2):
            xa = x - 0.75 + i * 0.52
            ya = y + j * 0.24
            s += f"\\filldraw[fill=violet!22,draw=violet!55!black,line width=0.5pt,rounded corners=1pt] {P(xa, ya)} rectangle {P(xa + 0.46, ya + 0.2)};\n"
    return s


FIGURES["x5_corrige"] = tikz(balance2(0.0, 0.0, f"${X['pain']}$ g") + pain(0.0, 0.88), lab(0.0, -0.15, "le pain", L, "north"),
                             fleche(1.4, 0.4, 3.0, 0.4, "flN"), lab(2.2, 0.5, f"coupé en ${X['savons']}$", LN, "south"),
                             balance2(4.4, 0.0, f"${X['pain']}$ g", VD) + savons(4.4, 0.88),
                             lab(4.4, -0.15, f"les ${X['savons']}$ savons réunis", L, "north"),
                             lab(2.2, -0.8, "la masse ne dépend pas de la forme", LV, "north"),
                             lab(2.2, -1.3, f"un savon : ${X['pain']} \\div {X['savons']} = {X['pain'] // X['savons']}$ g", LG, "north"))

_m6 = D["huile"] * X["fois"] * X["recette"] * 1000 / 100
_t, _xs, _b = tab([["volume d’huile", "$100$ mL", "$600$ mL"], ["masse", f"${D['huile']}$ g", f"${round(_m6)}$ g"]],
                  [3.0, 1.8, 1.8], verts={(1, 2)})
_c1, _c2 = (_xs[1] + _xs[2]) / 2, (_xs[2] + _xs[3]) / 2
FIGURES["x6_corrige"] = tikz(_t, f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] {P(_c1, _b - 0.06)} to[bend right=40] {P(_c2, _b - 0.06)};\n",
                             lab((_c1 + _c2) / 2, _b - 0.42, "$\\times 6$", LV, "north"),
                             lab(_xs[3] / 2, _b - 1.0, "$3 \\times 0{,}2 = 0{,}6$ L, soit $600$ mL", LG, "north"),
                             lab(_xs[3] / 2, _b - 1.5, f"$92 \\times 6 = {round(_m6)}$ g", LV, "north"))

_m7 = D["huile"] * 2
FIGURES["x7_corrige"] = tikz(balance2(0.0, 0.0, f"${_m7}$ g", VD) + bol(0.0, 0.75, huile=True),
                             lab(0.0, -0.15, "$200$ mL d’huile, bol taré", L, "north"),
                             lab(1.6, 1.25, f"$2 \\times 92 = {_m7}$ g", LV, "west"),
                             lab(1.6, 0.75, "et non $200$ g : seule l’eau a", LO, "west"),
                             lab(1.6, 0.3, "une masse de $1$ g par mL", LO, "west"))
FIGURES["x8_corrige"] = tikz(carte([("œil à la hauteur du ménisque : juste", LV),
                                    ("deux traits : $2$ mL, et non $1$ mL", LO),
                                    ("$186$ mL $= 186$ cm$^3$ : juste", LV),
                                    ("sans tare, le bol est compté : juste", LV),
                                    ("une balance ne mesure pas un volume", LO)], larg=7.4, titre="les mesures de Lina"))
