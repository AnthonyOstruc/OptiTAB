# -*- coding: utf-8 -*-
r"""Figures du quiz « Les molécules et les états de la matière » (physique-chimie 4e, notion 533).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Modèle particulaire, seringue, flacon, balance, bécher et courbes repris du cours (../../figures/figures.py).
Rigueur : une bille = une molécule ; dans un « avant / après », les MÊMES molécules, en même nombre (COMPTES, relus par
verif_quiz.py) ; solide rangé, liquide au contact et en désordre posé au fond, gaz éloigné dans tout le récipient ;
flèches orange d'agitation plus longues quand il fait plus chaud. Courbes et valeurs définies une fois (DONNEES).
Énoncés sans vert et sans la réponse ; largeur ≤ 6,9 cm ; aucun texte posé sur un trait. Vert foncé = réponses.
"""
import importlib.util
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig533_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
COMPTES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"

# Données relues par verif_quiz.py
DONNEES = {
    "a5": {"avant": 45, "apres": 15, "n": 4},
    "b5": {5: 40, 25: 15, 70: 4},
    "c3": 128.4,
    "c4": {"courbe": [(0, 40), (3, 69), (9, 69), (12, 85)],
           "table": {"acide stéarique": 69, "acide palmitique": 63, "naphtalène": 80}, "paraffine": (50, 60)},
    "c5": {"A": [(0, 30), (4, 17), (12, 17), (16, 5)], "B": [(0, 12), (4, 2), (10, -5), (16, -12)]},
    "chocolat": {"courbe": [(0, 20), (4, 29), (10, 34), (13, 45)], "m": 400, "V_liq": 320, "V_sol": 312},
    "x8": {"menthol": [(0, 30), (3, 43), (8, 43), (10, 55)], "beurre": [(0, 22), (2, 30), (8, 36), (10, 45)]},
}


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def courbe(*a, **k):
    """Axe pgfplots du cours, sans son tikzpicture (pour ajouter des notes autour)."""
    s = _c.courbe(*a, **k)
    debut, fin = "\\begin{tikzpicture}\n", "\\end{tikzpicture}"
    assert s.startswith(debut) and s.endswith(fin)
    return s[len(debut):-len(fin)]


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


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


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


def deux_etats(y, a, b, nom, endo, gap=4.9):
    s = f"\\node[etat] at (0,{f(y)}) {{{a}}};\n\\node[etat] at ({f(gap)},{f(y)}) {{{b}}};\n"
    s += fleche(1.05, y, gap - 1.05, y, "flR" if endo else "flB")
    s += noeud(gap / 2, y + 0.1, nom, LV, "south")
    return s


def boite_gaz(x0, pts, longueur, graine, larg=1.9, haut=1.9):
    return (_c.boite_fermee(x0, 0, larg, haut) + _c.billes(pts)
            + _c.fleches_agitation(pts, longueur=longueur, graine=graine, centre=(x0 + larg / 2, haut / 2)))


# ====================================================================== QUIZ 1 : échelles et états
_t, _w, _b = tableau([["phrase de Noa", "échelle"],
                      ["les molécules glissent", "microscopique"],
                      ["$25$ cL d’eau", "macroscopique"],
                      ["$18$ °C", "macroscopique"],
                      ["$250$ g", "macroscopique"]],
                     [4.1, 2.9], h=0.52, verts={(1, 0), (1, 1)})
FIGURES["a1_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("ce que l’on voit, ce que l’on mesure :", LG),
                                                          ("échelle macroscopique ;", LG),
                                                          ("les molécules : microscopique.", LV)]))

_PL = _c.desordonne(18, 0, 0, 1.9, 7)


def a2(corrige):
    s = _c.boite(0, 0, 1.9, 1.9) + _c.billes(_PL)
    if not corrige:
        return fig(s)
    s += noeud(0.95, -0.1, "liquide", LV, "north")
    pg = _c.disperse(7, 3.0, 0, 4.9, 1.9, 5)                # un autre échantillon, à l'état gazeux (comparaison)
    s += _c.boite_fermee(3.0, 0, 1.9, 1.9) + _c.billes(pg)
    s += noeud(3.95, -0.1, "un gaz (récipient\\\\fermé) : molécules\\\\éloignées, partout", LG, "north")
    s += notes(-0.1, -1.55, [("au contact, en désordre, posées au fond :", LV), ("c’est un liquide, pas un gaz.", LV)])
    return fig(s)


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)

_t, _w, _b = tableau([["observation", "explication"],
                      ["miel : forme\\\\du pot", "les molécules glissent\\\\les unes sur les autres"],
                      ["cuivre : garde\\\\sa forme", "les molécules restent\\\\à leur place et vibrent"],
                      ["hélium : tout\\\\le ballon", "molécules éloignées,\\\\qui se déplacent partout"],
                      ["huile : ne se\\\\comprime pas", "les molécules sont\\\\déjà au contact"]],
                     [2.6, 4.5], h=0.92, verts={(i, 1) for i in range(1, 5)})
FIGURES["a3_corrige"] = fig(_t)

FIGURES["a4_corrige"] = fig(vchaine(["$3$ mm $= 3 \\times 10^{-3}$ m",
                                     "$3 \\times 10^{-3} \\div (6 \\times 10^{-10}) = 5 \\times 10^{6}$",
                                     "$5$ millions de molécules"],
                                    ["même unité : le mètre", "$10^{6}$ : un million"], larg=5.4))


RS = 0.1                                   # rayon des molécules dans la seringue (comme dans le cours)
# Air comprimé à 15 mL : positions choisies dans la place laissée par le piston (centres à 0,25 cm au moins les uns des
# autres) ; à 45 mL, ce sont les MÊMES molécules, écartées dans le sens de la seringue (abscisses étirées).
_AIR_15 = [(0.0, 0.08), (0.10, 0.36), (0.22, 0.0), (0.32, 0.27)]


def air_seringue(x, y, vol):
    """Centres des molécules d'air pour un piston à vol mL : jamais sous le piston ni contre les parois."""
    xa, ya = x + 0.05 + RS, y + 0.06 + RS                 # premier centre possible (embout, paroi du bas)
    fin = lambda v: x + v * 2.4 / 60 - 0.03 - RS          # dernier centre possible, devant le piston  # noqa: E731
    k = (fin(vol) - xa) / (fin(DONNEES["a5"]["apres"]) - xa)
    return [(xa + px * k, ya + py) for px, py in _AIR_15]


def a5(corrige):
    A = DONNEES["a5"]
    assert A["n"] == len(_AIR_15)
    s = ""
    COMPTES["a5"], COMPTES["a5_pts"] = [], []
    for (vol, yb, pousse, nom) in ((A["avant"], 1.5, False, "avant"), (A["apres"], 0.0, True, "après")):
        code, n0 = _c.seringue(0.5, yb, vol, "air", 0, pousse=pousse, legende=f"{nom} :\\\\${vol}$ mL")
        assert n0 == 0
        pts = air_seringue(0.5, yb, vol)
        s += code + _c.billes(pts, RS)
        COMPTES.setdefault("a5", []).append(len(pts))
        COMPTES.setdefault("a5_pts", []).append((vol, yb, pts))
    if corrige:
        s += notes(-0.1, -0.35, [(f"mêmes ${A['n']}$ molécules, même masse ;", LV),
                                 ("elles sont seulement plus serrées :", LV), ("$45 \\div 15 = 3$, volume divisé par $3$.", LV)])
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)

# ====================================================================== QUIZ 2 : température et agitation
_PG = _c.disperse(7, 0, 0, 1.9, 1.9, 9)


def b1():
    pg3 = [(x + 4.0, y) for x, y in _PG]
    s = boite_gaz(0, _PG, 0.12, 2) + boite_gaz(4.0, pg3, 0.36, 2)
    s += fleche(2.1, 0.95, 3.8, 0.95, "flR") + noeud(2.95, 1.05, "on chauffe", "legR", "south")
    s += noeud(0.95, -0.1, "froid : lentes", LG, "north") + noeud(4.95, -0.1, "chaud : rapides", LV, "north")
    s += notes(-0.1, -0.7, [("mêmes molécules, en même nombre ;", LV), ("elles se déplacent plus vite.", LV)])
    COMPTES["b1"] = (len(_PG), len(pg3))
    return fig(s)


FIGURES["b1_corrige"] = b1()


def axe_temp(tmin, tmax, ech, points, graduations, titre_fleche):
    """Axe des températures ; points = [(θ, texte, au-dessus ?, vert ?)]."""
    X = lambda t: (t - tmin) * ech  # noqa: E731
    s = fleche(0, 0, X(tmax) + 0.15, 0, "otMuted,line width=0.7pt,-{Stealth[length=2mm]}")
    s += noeud(X(tmax) + 0.2, 0, "°C", LG, "west")
    for g in graduations:
        s += f"\\draw[otMuted,line width=0.6pt] ({f(X(g))},-0.07) -- ({f(X(g))},0.07);\n"
        s += noeud(X(g), -0.12, f"${g}$", "legP", "north")
    for t, txt, haut, vert in points:
        col = VD if vert else "otNavy"
        s += f"\\fill[{col}] ({f(X(t))},0) circle (2.4pt);\n"
        s += f"\\draw[{col},line width=0.5pt] ({f(X(t))},{0.1 if haut else -0.55}) -- ({f(X(t))},{0.45 if haut else -0.75});\n"
        s += noeud(X(t), 0.5 if haut else -0.8, txt, LV if vert else LN, "south" if haut else "north")
    y = 1.55
    s += fleche(X(tmin) + 0.1, y, X(tmax) - 0.1, y, f"{VD},line width=1pt,-{{Stealth[length=2.4mm]}}")
    s += noeud((X(tmin) + X(tmax)) / 2, y + 0.08, titre_fleche, LV, "south")
    return s


FIGURES["b2_corrige"] = fig(axe_temp(-30, 110, 0.045, [(-18, "glaçon\\\\$-18$ °C", True, True), (12, "carafe\\\\$12$ °C", False, True),
                                                       (65, "thé\\\\$65$ °C", True, True), (100, "vapeur\\\\$100$ °C", False, True)],
                                     [-20, 0, 20, 40, 60, 80, 100], "agitation de plus en plus forte"))

FIGURES["b3_corrige"] = fig(axe_temp(-25, 5, 0.19, [(-18, "glaçon\\\\à $-18$ °C", True, False), (-5, "glaçon\\\\à $-5$ °C", True, True)],
                                     [-25, -20, -15, -10, -5, 0, 5], "plus chaud : vibrations plus fortes"))

FIGURES["b4_corrige"] = fig(vchaine(["$470$ m parcourus en $1$ s",
                                     "$470 \\times 3\\,600 = 1\\,692\\,000$ m en $1$ h",
                                     "$1\\,692$ km/h"],
                                    ["$1$ h $= 3\\,600$ s", "$1$ km $= 1\\,000$ m"], larg=5.4))


def b5_enonce():
    s = ""
    for k, t in enumerate(sorted(DONNEES["b5"])):
        x = 0.8 + 2.25 * k
        s += _c.becher(x, 0, [(1.15, _c.EAU)], larg=1.4, haut=1.5)
        s += f"\\fill[violet!60] ({f(x)},0.13) ellipse (0.26 and 0.09);\n"
        s += noeud(x, 1.6, f"eau à ${t}$ °C", "leg", "south")
    s += noeud(3.05, -0.1, "une goutte d’encre au fond\\\\de chaque verre, sans remuer", LG, "north")
    return fig(s)


FIGURES["b5_enonce"] = b5_enonce()
_D5 = DONNEES["b5"]
_t, _w, _b = tableau([["eau", "couleur uniforme", "agitation"],
                      ["$5$ °C", f"en ${_D5[5]}$ min", "faible"],
                      ["$25$ °C", f"en ${_D5[25]}$ min", "moyenne"],
                      ["$70$ °C", f"en ${_D5[70]}$ min", "forte"]],
                     [1.4, 3.3, 2.0], h=0.52, verts={(3, 0), (3, 1), (3, 2)})
FIGURES["b5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("plus l’eau est chaude,", LV), ("plus vite l’encre se répand ;", LV),
                                                          ("à $50$ °C : entre $4$ et $15$ min.", LV)]))

# ====================================================================== QUIZ 3 : changements d'état, corps pur
FIGURES["c1_corrige"] = fig(deux_etats(0, "gaz", "liquide", "liquéfaction", False)
                            + noeud(2.45, -0.55, "refroidie au contact de l’herbe", "legB", "north")
                            + notes(-0.95, -1.15, [("vapeur d’eau de l’air (gaz) → rosée (liquide) ;", LV),
                                                    ("gaz → solide serait une condensation.", LO)]))

FIGURES["c2_corrige"] = fig(vchaine(["$330$ mL d’eau liquide", "$330 \\times 1{,}09 = 359{,}7$ mL de glace"],
                                    ["$\\times\\ 1{,}09$ (l’eau gonfle)"], larg=5.0)
                            + notes(-2.5, -1.75, [("même masse : les mêmes molécules,", LG),
                                                  ("seulement un peu plus écartées.", LG)]))

_GAZ_FL = _c.disperse(9, -0.5, 0.67, 0.5, 1.84, 3, dmin=0.3, r=0.07)


def flacon_acetone(x, y, etat):
    s = _c.flacon(x, y, None)
    if etat == "liquide":
        s += f"\\fill[otSky] ({f(x - 0.51)},{f(y + 0.04)}) rectangle ({f(x + 0.51)},{f(y + 0.16)});\n"
        s += f"\\draw[otNavy!50,line width=0.5pt] ({f(x - 0.51)},{f(y + 0.16)}) -- ({f(x + 0.51)},{f(y + 0.16)});\n"
    else:
        s += "".join(f"\\shade[ball color=otNavy!55] ({f(px + x)},{f(py + y - 0.63)}) circle (0.07);\n" for px, py in _GAZ_FL)
    return s


def c3(corrige):
    m = f"${_c.fr(DONNEES['c3'])}$ g"
    s = flacon_acetone(0, 0.63, "liquide") + _c.balance(0, 0, m, "acétone liquide")
    if corrige:
        s += flacon_acetone(3.6, 0.63, "gaz") + _c.balance(3.6, 0, m, "acétone gazeuse", col=VD)
        s += "\\draw[flR] (1.25,1.3) -- (2.35,1.3);\n\\node[legR,anchor=south] at (1.8,1.38) {vaporisation};\n"
        s += notes(-1.0, -0.6, [("flacon fermé : aucune molécule ne sort ;", LV), ("la masse se conserve.", LV)])
    return fig(s)


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)

_C4 = DONNEES["c4"]


def c4(corrige):
    extra, s = "", ""
    if corrige:
        extra = ("\\addplot[otGreenDark,line width=2.2pt] coordinates {(3,69) (9,69)};\n"
                 "\\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,69) -- (axis cs:3,69);\n")
    s += courbe([(_C4["courbe"], "red!70!black", "1.3pt")], 12, 30, 96, "0,2,...,12", "30,40,...,90", extra=extra, height="4.6cm")
    T = _C4["table"]
    lignes = [["espèce", "fusion"]] + [[nom, f"${t}$ °C"] for nom, t in T.items()] + [["paraffine", "de $50$ à $60$ °C"]]
    t, w, b = tableau(lignes, [3.0, 2.6], h=0.46, verts={(1, 0), (1, 1)} if corrige else ())
    s += f"\\begin{{scope}}[shift={{(0,-1.35)}}]\n{t}\\end{{scope}}\n"
    if corrige:
        s += notes(-0.1, -1.35 + b - 0.12, [("palier à $69$ °C : corps pur ;", LV), ("c’est l’acide stéarique.", LV)])
    return fig(s)


FIGURES["c4_enonce"] = c4(False)
FIGURES["c4_corrige"] = c4(True)

_C5 = DONNEES["c5"]


def c5(corrige):
    extra = ("\\node[legN,anchor=south west] at (axis cs:0.4,30) {A};\n"
             "\\node[legO,anchor=south west] at (axis cs:0.4,12) {B};\n")
    s = ""
    if corrige:
        extra += "\\addplot[otGreenDark,line width=2.2pt] coordinates {(4,17) (12,17)};\n"
        s = notes(-0.4, -1.2, [("A : palier à $17$ °C (en vert), corps pur ;", LV), ("B : pas de palier, mélange.", LV)])
    return fig(courbe([(_C5["A"], "otNavy", "1.3pt"), (_C5["B"], OR, "1.3pt")], 16, -15, 35, "0,2,...,16", "-15,-10,...,30",
                      extra=extra) + s)


FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)

# ====================================================================== épreuve : l'atelier du chocolatier
_CH = DONNEES["chocolat"]


def courbe_chocolat(corrige):
    extra, s = "", ""
    if corrige:
        extra = "\\addplot[otOrange!85!black,line width=2.4pt] coordinates {(4,29) (10,34)};\n"
        s = notes(-0.4, -1.2, [("de $4$ à $10$ min (en orange) : la", LO), ("température monte moins vite, mais", LO),
                               ("aucune partie n’est horizontale :", LV), ("pas de palier, c’est un mélange.", LV)])
    return fig(courbe([(_CH["courbe"], "red!70!black", "1.3pt")], 14, 15, 53, "0,2,...,14", "15,20,...,50", extra=extra) + s)


FIGURES["x_courbe"] = courbe_chocolat(False)
FIGURES["x7_corrige"] = courbe_chocolat(True)


SORTES_CHOCOLAT = "abcabbcacbabccabac"         # trois sortes de molécules, mêlées (relu par verif_quiz.py)


def x1():
    """Deux solides : molécules au contact et rangées ; une seule sorte (sucre pur), trois sortes (chocolat)."""
    pa = _c.ordonne(18, 0.2, 0.15, 6)
    s = _c.boite(0, 0, 1.9, 1.2) + _c.billes(pa)
    s += noeud(0.95, -0.1, "saccharose pur :\\\\une seule sorte\\\\de molécules", LV, "north")
    pb = _c.ordonne(18, 4.2, 0.15, 6)
    col = {"a": _c.MOL, "b": _c.SUCRE, "c": "otOrange!45!black"}
    s += _c.boite(4.0, 0, 1.9, 1.2) + "".join(_c.bille(x, y, col=col[k]) for k, (x, y) in zip(SORTES_CHOCOLAT, pb))
    s += noeud(4.95, -0.1, "chocolat :\\\\plusieurs sortes\\\\de molécules", LG, "north")
    s += notes(-0.1, -1.6, [("un solide = un ensemble de molécules ;", LG), ("une molécule n’est pas « solide » ;", LG),
                            ("toutes sont invisibles au microscope.", LG)])
    COMPTES["x1"] = (len(pa), len(set(SORTES_CHOCOLAT)))
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    p = _c.ordonne(24, 0.2, 0.15, 6)
    s = _c.boite(0, 0, 1.9, 1.9) + _c.billes(p) + _c.fleches_agitation(p[-6:], longueur=0.1, graine=5)
    s += notes(2.2, 1.7, [("tablette solide :", LV), ("molécules au contact,", LV), ("rangées, qui vibrent", LV),
                          ("sur place.", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x2()


def x3():
    pg4 = [(x + 4.0, y) for x, y in _PG]
    s = boite_gaz(0, _PG, 0.12, 7) + boite_gaz(4.0, pg4, 0.36, 7)
    s += noeud(0.95, -0.1, "près de la tablette\\\\froide : lentes", LG, "north")
    s += noeud(4.95, -0.1, "près du chocolat\\\\chaud : rapides", LV, "north")
    s += notes(-0.1, -1.05, [("plus agitées, les molécules odorantes", LV), ("se répandent plus vite dans l’air.", LV)])
    return fig(s)


FIGURES["x3_corrige"] = x3()

_t, _w, _b = tableau([["chocolat", "fondu", "solide"],
                      ["volume", f"${_CH['V_liq']}$ mL", f"${_CH['V_sol']}$ mL"],
                      ["masse", f"${_CH['m']}$ g", f"${_CH['m']}$ g"],
                      ["molécules", "les mêmes", "les mêmes"]],
                     [2.1, 2.2, 2.2], h=0.52, verts={(2, 2)})
FIGURES["x4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("solidification : le volume change,", LV), ("la masse se conserve.", LV)]))

_t, _w, _b = tableau([["situation", "changement"],
                      ["le chocolat fond", "fusion (s → l)"],
                      ["le chocolat durcit", "solidification (l → s)"],
                      ["le niveau d’eau baisse", "vaporisation (l → g)"],
                      ["gouttes au couvercle", "liquéfaction (g → l)"]],
                     [3.8, 3.3], h=0.52, verts={(i, 1) for i in range(1, 5)})
FIGURES["x5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("s : solide ; l : liquide ; g : gaz", LG)]))

_t, _w, _b = tableau([["", "chocolat", "eau"],
                      ["liquide", "$320$ mL", "$320$ mL"],
                      ["solide", "$312$ mL", "$\\approx 349$ mL"],
                      ["volume", "baisse de $8$ mL", "augmente"]],
                     [1.7, 2.8, 2.3], h=0.52, verts={(3, 1), (2, 2)}, oranges={(3, 2)})
FIGURES["x6_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("eau : $320 \\times 1{,}09 \\approx 349$ mL ;", LV),
                                                          ("dans les deux cas, les mêmes molécules,", LV),
                                                          ("en même nombre : même masse.", LV)]))

_X8 = DONNEES["x8"]
FIGURES["x8_corrige"] = fig(courbe([(_X8["menthol"], "otNavy", "1.3pt"), (_X8["beurre"], OR, "1.3pt")], 10, 20, 64,
                                   "0,2,...,10", "20,30,...,60",
                                   extra="\\addplot[otGreenDark,line width=2.2pt] coordinates {(3,43) (8,43)};\n")
                            + "\\draw[otNavy,line width=1.3pt] (-0.4,-1.44) -- (0.1,-1.44);\n"
                            + "\\draw[otOrange!80!black,line width=1.3pt] (-0.4,-2.4) -- (0.1,-2.4);\n"
                            + notes(0.25, -1.2, [("menthol : palier à $43$ °C (en vert) :", LV), ("un corps pur ;", LV),
                                                 ("beurre de cacao : de $30$ à $36$ °C,", LO), ("aucun palier : un mélange.", LO)]))
