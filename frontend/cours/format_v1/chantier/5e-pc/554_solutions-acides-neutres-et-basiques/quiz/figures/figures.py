# -*- coding: utf-8 -*-
r"""Figures du quiz « Solutions acides, neutres et basiques » (physique-chimie 5e, notion 554).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : échelle de pH colorée (0 à 14, une unité = 0,5 cm), repères,
pH-mètre (bécher, sonde, afficheur), papier pH et nuancier, pictogramme « corrosif », lunettes, gants, flacons.
Rigueur : acide si pH < 7, neutre si pH = 7, basique si pH > 7 ; chaque repère est placé à sa valeur exacte sur
l'échelle ; la dilution rapproche le pH de 7 sans le dépasser ; papier pH = valeur entière approchée, pH-mètre = valeur
au dixième ; chou rouge : rouge (acide), violet (neutre), vert (basique). Énoncés et contexte sans vert de réponse
(les couleurs du papier pH sont celles du nuancier) ; vert foncé = réponses ; orange = pièges.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig554_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LN, LR, LB, L = "legN", "legR", "legB", "leg"
EAU = _c.EAU_C
U = _c.U
tikz, lab, fleche, rep, surface = _c.tikz, _c.lab, _c.fleche, _c.rep, _c.surface
becher2, bouteille, tube_v = _c.becher2, _c.bouteille, _c.tube_v
bande, marque, phmetre, papier, nuancier = _c.bande, _c.marque, _c.phmetre, _c.papier, _c.nuancier
picto, lunettes_p, gant, flacon_p, CHOU = _c.picto, _c.lunettes_p, _c.gant, _c.flacon_p, _c.CHOU
TISANE, ANANAS, PAMPLE = "yellow!30!orange!22", "yellow!45", "red!12!orange!18"
CITRON, CITRON_D, POMME = "yellow!40", "yellow!12", "yellow!40!orange!25"

# Données relues par verif_quiz.py
D = {
    "a1": 6.2,
    "a2": {"café": 5.1, "eau de chaux": 12.4},
    "a3": [6.8, 7.0, 9.6, 1.7, 7.3, 4.9],
    "a4": 3.6,
    "a5": {"papier": 3, "phmetre": 3.1},
    "b1": 2.4,
    "b3": {"par_L": 25, "V": 20},
    "b5": 6.9,
    "x": {"jus de pomme": 3.4, "eau gazeuse": 5.7, "solution de bicarbonate": 8.3, "nettoyant pour four": 13.2},
}
GEOM = {}


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def fr(v):
    return f"{v:g}".replace(".", "{,}")


def frd(v):
    """Valeur au dixième, avec la virgule (7,0 garde son zéro)."""
    return f"{v:.1f}".replace(".", "{,}")


def X(ph):
    """Abscisse d'un pH sur l'échelle du cours."""
    return ph * U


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


def cotes(pa=2.4, pb=11.6):
    """Mots « acide » et « basique » de part et d'autre de 7, au-dessus de l'échelle."""
    return lab(X(pa), 0.45, "acide", LR, "south") + lab(X(pb), 0.45, "basique", LB, "south")


def double_fleche(xa, xb, y, col):
    return f"\\draw[{col},line width=1.0pt,{{Stealth[length=2.1mm]}}-{{Stealth[length=2.1mm]}}] {P(xa, y)} -- {P(xb, y)};\n"


def pissette(x, y):
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=3pt] {P(x - 0.3, y)} rectangle {P(x + 0.3, y + 0.95)};\n"
    s += f"\\fill[{EAU}] {P(x - 0.26, y + 0.04)} rectangle {P(x + 0.26, y + 0.6)};\n" + surface(x - 0.26, x + 0.26, y + 0.6)
    s += f"\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.6pt] {P(x - 0.15, y + 0.95)} rectangle {P(x + 0.15, y + 1.1)};\n"
    s += f"\\draw[otInk!70,line width=1.2pt,line cap=round,line join=round] {P(x, y + 1.1)} -- {P(x, y + 1.35)} -- {P(x + 0.45, y + 1.55)} -- {P(x + 0.55, y + 1.42)};\n"
    return s


def sonde(x, yb, h=1.5):
    s = f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.6pt] {P(x - 0.07, yb)} rectangle {P(x + 0.07, yb + h)};\n"
    return s + f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] {P(x, yb)} circle (0.09);\n"


def afficheur(x, y, aff):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.7pt,rounded corners=2pt] {P(x - 0.5, y)} rectangle {P(x + 0.5, y + 0.6)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] {P(x - 0.4, y + 0.1)} rectangle {P(x + 0.4, y + 0.5)};\n"
    return s + f"\\node[font=\\otRegular\\fontsize{{10}}{{12}}\\selectfont,text=otInk] at {P(x, y + 0.3)} {{{aff}}};\n"


def agitateur(xa, ya, xb, yb):
    return f"\\draw[otInk!55,line width=2.2pt,line cap=round] {P(xa, ya)} -- {P(xb, yb)};\n"


# ====================================================================== a1 : la tisane
FIGURES["a1_enonce"] = tikz(phmetre(0.0, 0.0, f"${fr(D['a1'])}$", TISANE), lab(0.0, -0.15, "tisane à la menthe", L, "north"))
FIGURES["a1_corrige"] = tikz(bande(), cotes(), marque(D["a1"], f"tisane : ${fr(D['a1'])}$", True, st=LV, dy=0.6),
                             lab(X(7), -0.55, f"${fr(D['a1'])} < 7$ : légèrement acide", LV, "north"))

# ====================================================================== a2 : café et eau de chaux
FIGURES["a2_enonce"] = tikz(bande(), *[marque(v, n, True) for n, v in D["a2"].items()])
FIGURES["a2_corrige"] = tikz(bande(), *[marque(v, n, True) for n, v in D["a2"].items()],
                             *[marque(v, _c.nature(v), False, st=LR if v < 7 else LB) for v in D["a2"].values()],
                             lab(X(7), -1.45, "une seule des deux solutions est acide", LV, "north"))

# ====================================================================== a3 : six solutions
_l3 = [["n°", "pH"]] + [[str(k + 1), f"${frd(v)}$"] for k, v in enumerate(D["a3"])]
FIGURES["a3_enonce"] = tikz(tab(_l3, [0.9, 1.4], h=0.5)[0])
_l3c = [["n°", "pH", "nature"]] + [[str(k + 1), f"${frd(v)}$", _c.nature(v)] for k, v in enumerate(D["a3"])]
GEOM["a3"] = sum(1 for v in D["a3"] if v < 7)
_t3c, _xs3, _yb3 = tab(_l3c, [0.9, 1.4, 1.9], h=0.5, verts={(k + 1, j) for k, v in enumerate(D["a3"]) if v < 7 for j in (1, 2)})
FIGURES["a3_corrige"] = tikz(_t3c, lab(2.1, _yb3 - 0.2, f"${GEOM['a3']}$ solutions acides", LV, "north"))


# ====================================================================== a4 : le pH-mètre
def materiel_a4():
    s = pissette(0.0, 0.0) + lab(0.0, -0.15, "eau\\\\distillée", L, "north")
    s += becher2(1.8, 0.0, 0.75, ANANAS, 1.0, 1.15) + surface(1.33, 2.27, 0.75) + lab(1.8, -0.15, "jus\\\\d’ananas", L, "north")
    s += tube_v(3.6, 0.0, [(0.7, EAU)], h=1.3) + sonde(3.6, 0.25)
    s += f"\\draw[otInk!70,line width=0.9pt] {P(3.6, 1.75)} .. controls {P(3.6, 2.2)} and {P(4.9, 2.05)} .. {P(4.9, 1.2)};\n"
    s += afficheur(4.9, 0.6, "") + lab(3.6, -0.15, "sonde dans\\\\son étui", L, "north") + lab(4.9, 0.45, "afficheur", L, "north")
    return tikz(s)


def montage_a4():
    s = pissette(0.0, 0.0) + lab(0.0, -0.15, "eau\\\\distillée", L, "north")
    s += num_v(-0.62, 0.35, 1) + num_v(-0.62, 0.9, 4)
    s += phmetre(2.2, 0.0, f"${fr(D['a4'])}$", ANANAS) + num_v(1.4, 0.3, 2) + num_v(4.05, 1.15, 3)
    s += lab(2.2, -0.15, "jus d’ananas", L, "north")
    s += lab(1.9, -0.85, "1 et 4 : rincer la sonde à l’eau distillée\\\\2 : plonger la sonde ; 3 : lire une valeur stable", LV, "north")
    return tikz(s)


FIGURES["a4_enonce"] = materiel_a4()
FIGURES["a4_corrige"] = montage_a4()


# ====================================================================== a5 : trois tests
def trois_tests():
    d = D["a5"]
    s = papier(-0.8, 0.0, d["papier"], 1.6) + lab(0.0, -0.15, "papier pH", L, "north")
    s += phmetre(2.2, 0.0, f"${fr(d['phmetre'])}$", PAMPLE) + lab(2.2, -0.15, "pH-mètre", L, "north")
    s += tube_v(5.4, 0.0, [(1.0, CHOU["acide"])]) + lab(5.4, -0.15, "jus de pamplemousse\\\\et chou rouge", L, "north")
    return tikz(s)


FIGURES["a5_enonce"] = trois_tests()
_t5, _xs5, _yb5 = tab([["test", "résultat", "ce qu’il indique"], ["papier pH", f"${D['a5']['papier']}$", "valeur entière\\\\approchée"],
                       ["pH-mètre", f"${fr(D['a5']['phmetre'])}$", "valeur au dixième :\\\\la plus précise"],
                       ["chou rouge", "rouge", "seulement\\\\« acide »"]], [2.2, 1.6, 3.6], h=0.8, verts={(i, 2) for i in (1, 2, 3)})
FIGURES["a5_corrige"] = tikz(_t5, lab(3.7, _yb5 - 0.2, "les trois tests : le jus est acide", LV, "north"))


# ====================================================================== b1 : le citron dilué
def citron_dilue():
    s = phmetre(0.0, 0.0, f"${fr(D['b1'])}$", CITRON, 1.0, 1.15, 0.45) + lab(0.3, -0.15, "jus de citron pur", L, "north")
    s += fleche(1.9, 0.6, 2.9, 0.6, "flN") + lab(2.4, 0.68, "$+$ eau", LN, "south")
    s += phmetre(3.6, 0.0, "?", CITRON_D, 1.0, 1.15, 1.0) + lab(3.9, -0.15, "après ajout\\\\d’eau", L, "north")
    return tikz(s)


FIGURES["b1_enonce"] = citron_dilue()
FIGURES["b1_corrige"] = tikz(bande(), cotes(5.0), marque(D["b1"], f"citron pur : ${fr(D['b1'])}$", True, dy=0.6),
                             fleche(X(D["b1"]) + 0.05, -0.75, X(7) - 0.05, -0.75, "flV"),
                             lab((X(D["b1"]) + X(7)) / 2, -0.85, "avec de l’eau,\\\\le pH monte vers $7$", LV, "north"),
                             lab(X(7) + 0.1, -0.75, "sans jamais dépasser $7$", LV, "west"))

# ====================================================================== b2 : le pictogramme
FIGURES["b2_enonce"] = tikz(flacon_p(0.0, 0.0, "cyan!15", "corrosif", 1.8, 0.9), lab(0.0, -0.15, "gel détartrant\\\\pour WC", L, "north"),
                            picto(2.9, 0.9, "corrosif", 0.6), lab(2.9, -0.15, "le pictogramme", L, "north"))
FIGURES["b2_corrige"] = tikz(picto(0.0, 0.9, "corrosif", 0.6), lab(0.0, 0.15, "corrosif : ronge la peau,\\\\les yeux, les matériaux", LV, "north"),
                             lunettes_p(4.0, 1.55), gant(3.6, 0.2), gant(4.4, 0.2), lab(4.0, -0.2, "gants et lunettes", LV, "north"))


# ====================================================================== b3 : la bassine
def bassine(x, y):
    s = f"\\fill[{EAU}] {P(x - 0.92, y + 0.04)} -- {P(x + 0.92, y + 0.04)} -- {P(x + 1.12, y + 0.7)} -- {P(x - 1.12, y + 0.7)} -- cycle;\n"
    s += surface(x - 1.12, x + 1.12, y + 0.7)
    return s + f"\\draw[otInk!75,line width=0.9pt,line join=round] {P(x - 1.2, y + 0.95)} -- {P(x - 0.95, y)} -- {P(x + 0.95, y)} -- {P(x + 1.2, y + 0.95)};\n"


_B = D["b3"]
FIGURES["b3_enonce"] = tikz(bassine(0.0, 0.0), lab(0.0, -0.15, f"bassine :\\\\${_B['V']}$ L d’eau", L, "north"),
                            bouteille(2.4, 0.0, 0.75, "yellow!12", 1.5, 0.7), lab(2.4, -0.15, "eau de\\\\Javel", L, "north"),
                            becher2(3.95, 0.0, 0.3, "yellow!12", 0.5, 0.6), lab(3.95, -0.15, "doseur", L, "north"))
GEOM["b3"] = _B["par_L"] * _B["V"]
_t3b, _xs3b, _yb3b = tab([["eau (L)", "$1$", f"${_B['V']}$"], ["eau de Javel (mL)", f"${_B['par_L']}$", f"${GEOM['b3']}$"]], [3.0, 1.0, 1.1],
                         verts={(1, 2)})
FIGURES["b3_corrige"] = tikz(_t3b, fleches_prop(_xs3b, 0.0, _yb3b, f"$\\times {_B['V']}$"),
                             lab(2.55, _yb3b - 0.8, f"${_B['par_L']} \\times {_B['V']} = {GEOM['b3']}$ mL d’eau de Javel", LV, "north"),
                             lab(2.55, _yb3b - 1.3, "on verse l’eau de Javel dans l’eau", LV, "north"))

# ====================================================================== b4 : l'affiche de sécurité
FIGURES["b4_enonce"] = tikz(flacon_p(0.0, 0.0, "cyan!15", "corrosif", 1.6, 0.8), lab(0.0, -0.15, "détartrant", L, "north"),
                            lab(1.15, 0.8, "$+$", LN, "center"), bouteille(2.3, 0.0, 0.75, "yellow!12", 1.6, 0.8), lab(2.3, -0.15, "eau de Javel", L, "north"),
                            lab(3.35, 0.8, "?", LN, "center"))
FIGURES["b4_corrige"] = tikz(tab([["situation", "règle"], ["reste de produit", "emballage d’origine,\\\\hors de portée des enfants"],
                                  ["mélanger\\\\deux produits", "jamais :\\\\gaz toxique"],
                                  ["produit avalé", "appeler le $15$ ou\\\\un centre antipoison"],
                                  ["produit inconnu", "lire l’étiquette,\\\\repérer les pictogrammes"]], [2.7, 4.6], h=0.85,
                                 verts={(i, 1) for i in range(1, 5)})[0])


# ====================================================================== b5 : le cahier
def cahier(cor=False):
    s = flacon_p(0.0, 0.0, "violet!12", "corrosif", 1.6, 0.8) + lab(0.0, -0.15, "déboucheur", L, "north")
    s += phmetre(2.6, 0.0, f"${fr(D['b5'])}$", "otInk!5") + lab(2.9, -0.15, "une solution", L, "north")
    s += papier(4.9, 0.2, 4, 1.6) + agitateur(5.45, 0.42, 5.9, 1.25) + lab(5.7, -0.15, "papier pH", L, "north")
    if cor:
        s += lab(0.0, -0.75, "très basique :\\\\corrosif", LV, "north")
        s += lab(2.9, -0.75, f"${fr(D['b5'])} < 7$ :\\\\légèrement acide", LV, "north")
        s += lab(5.7, -0.75, "une goutte,\\\\sans tremper", LV, "north")
        s += lab(2.9, -1.75, "on ne goûte jamais une solution", LO, "north")
    return tikz(s)


FIGURES["b5_enonce"] = cahier()
FIGURES["b5_corrige"] = cahier(True)


# ====================================================================== épreuve : le stand du pH
def bulles_g(x, y0, y1, n=6):
    return "".join(f"\\draw[otInk!45,line width=0.4pt] {P(x + (0.12 if k % 2 else -0.1), y0 + (y1 - y0) * (k + 0.5) / n)} circle (0.035);\n"
                   for k in range(n))


XS = (0.0, 1.95, 3.95, 5.95)


def contexte():
    s = f"\\filldraw[fill=brown!35,draw=brown!55!black,line width=0.6pt] {P(-0.6, -0.15)} rectangle {P(8.25, 0.0)};\n"
    s += bouteille(XS[0], 0.0, 0.75, POMME, 1.5, 0.7) + bouteille(XS[1], 0.0, 0.75, "cyan!10", 1.5, 0.7) + bulles_g(XS[1], 0.1, 0.7)
    s += bouteille(XS[2], 0.0, 0.75, "otInk!5", 1.5, 0.7) + flacon_p(XS[3], 0.0, "orange!12", "corrosif", 1.5, 0.7)
    s += lunettes_p(7.55, 1.4) + gant(7.15, 0.25) + gant(7.95, 0.25)
    for x, t in zip(XS + (7.55,), ("jus de\\\\pomme", "eau\\\\gazeuse", "solution de\\\\bicarbonate", "nettoyant\\\\pour four", "gants et\\\\lunettes")):
        s += lab(x, -0.3, t, L, "north")
    return tikz(s)


_XV = D["x"]
FIGURES["x_contexte"] = contexte()
FIGURES["x1_corrige"] = tikz(bande(), cotes(), marque(_XV["eau gazeuse"], f"eau gazeuse : ${fr(_XV['eau gazeuse'])}$", True, st=LV, dy=0.6),
                             lab(X(7), -0.55, f"${fr(_XV['eau gazeuse'])} < 7$ : acide", LV, "north"))
_HB = {"jus de pomme": (True, "jus de pomme"), "eau gazeuse": (False, "eau gazeuse"), "solution de bicarbonate": (True, "bicarbonate"),
       "nettoyant pour four": (False, "nettoyant\\\\pour four")}
FIGURES["x2_corrige"] = tikz(bande(), *[marque(v, _HB[n][1], _HB[n][0]) for n, v in _XV.items()],
                             fleche(0.2, -2.0, X(14) - 0.2, -2.0, "flV"), lab(X(7), -2.1, "du plus acide au plus basique", LV, "north"))
_J, _N = _XV["jus de pomme"], _XV["nettoyant pour four"]
GEOM["x3"] = round(_N - 7, 1)
FIGURES["x3_corrige"] = tikz(bande(), marque(_J, f"jus de pomme : ${fr(_J)}$", True), marque(_N, f"nettoyant : ${fr(_N)}$", True),
                             double_fleche(X(_J), X(7), -0.75, "otNavy"), lab((X(_J) + X(7)) / 2, -0.85, f"$7 - {fr(_J)} = {fr(round(7 - _J, 1))}$", LN, "north"),
                             double_fleche(X(7), X(_N), -1.45, "otGreenDark"),
                             lab((X(7) + X(_N)) / 2, -1.55, f"${fr(_N)} - 7 = {fr(GEOM['x3'])}$", LV, "north"))


def papier_x4():
    s = papier(0.0, 1.3, 3) + agitateur(0.55, 1.48, 1.05, 2.35)
    s += lab(1.15, 2.2, "une goutte déposée avec\\\\un agitateur propre", LV, "west")
    s += nuancier(0.0, 0.0) + f"\\draw[flV] {P(0.6, 1.25)} to[bend right=15] {P(1.03, 0.4)};\n"
    s += lab(1.6, 0.85, "même couleur que la case $3$ : pH environ $3$", LV, "west")
    s += lab(2.94, -0.45, "nuancier de la boîte", LN, "north")
    s += lab(2.94, -0.95, "rincer l’agitateur entre deux liquides", LV, "north")
    s += lab(2.94, -1.45, "ne jamais tremper la bandelette", LO, "north")
    return tikz(s)


FIGURES["x4_corrige"] = papier_x4()
FIGURES["x5_corrige"] = tikz(bande(), marque(_J, f"jus pur : ${fr(_J)}$", False),
                             f"\\draw[otGreenDark,line width=1.0pt] {P(X(_J), 0.45)} -- {P(X(_J), 0.6)} -- {P(X(7), 0.6)} -- {P(X(7), 0.45)};\n",
                             lab((X(_J) + X(7)) / 2, 0.68, f"jus dilué : pH entre ${fr(_J)}$ et $7$", LV, "south"))


def rincer_x6():
    s = f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] {P(-1.2, 2.3)} rectangle {P(0.12, 2.5)};\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] {P(-0.12, 2.3)} rectangle {P(0.12, 2.05)};\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] {P(-0.75, 2.5)} rectangle {P(-0.55, 2.7)};\n"
    s += f"\\fill[cyan!30] {P(-0.07, 2.05)} rectangle {P(0.07, 0.95)};\n"
    s += f"\\filldraw[fill=orange!25!white,draw=otInk!60,line width=0.6pt] {P(0.0, 0.7)} ellipse (0.5 and 0.24);\n"
    s += f"\\filldraw[fill=orange!25!white,draw=otInk!60,line width=0.6pt,rotate around={{25:{P(-0.45, 0.75)}}}] {P(-0.75, 0.68)} rectangle {P(-0.4, 0.82)};\n"
    s += lab(0.9, 1.65, "rincer immédiatement\\\\et longuement à l’eau", LV, "west") + lab(0.9, 0.7, "puis prévenir\\\\un adulte", LV, "west")
    s += lab(0.9, -0.05, "jamais d’autre produit sur la peau", LO, "north")
    return tikz(s)


FIGURES["x6_corrige"] = rincer_x6()
FIGURES["x7_corrige"] = tikz(tab([["phrase fausse", "correction"], ["« l’eau gazeuse\\\\est neutre »", f"${fr(_XV['eau gazeuse'])} < 7$ : acide"],
                                  ["« basique, donc\\\\sans danger »", "corrosif : gants\\\\et lunettes"],
                                  ["« dilué, il deviendrait\\\\basique »", "il se rapproche de $7$\\\\sans le dépasser"],
                                  ["« je trempe\\\\le papier pH »", "une seule goutte,\\\\agitateur propre"]], [3.9, 3.7], h=0.95,
                                 verts={(i, 1) for i in range(1, 5)})[0])
_BI = _XV["solution de bicarbonate"]
FIGURES["x8_corrige"] = tikz(bande(), marque(_BI, f"bicarbonate : ${fr(_BI)}$", True), marque(_N, f"nettoyant : ${fr(_N)}$", False),
                             "\\begin{scope}[shift={" + P(X(_N), 1.05) + "},scale=0.6]\n" + picto(0, 0, "corrosif") + "\\end{scope}\n",
                             lab(X(7), -1.6, f"légèrement basique ($+{fr(round(_BI - 7, 1))}$) ou très basique ($+{fr(round(_N - 7, 1))}$) :\\\\seul le nettoyant est corrosif",
                                 LV, "north"))
