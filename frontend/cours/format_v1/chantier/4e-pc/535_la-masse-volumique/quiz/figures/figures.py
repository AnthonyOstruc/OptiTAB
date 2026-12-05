# -*- coding: utf-8 -*-
r"""Figures du quiz « La masse volumique » (physique-chimie 4e, notion 535).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Balance, éprouvettes, bécher, cubes et flottaison repris du cours (../../figures/figures.py).
Rigueur : rho = m / V ; valeurs définies une fois (DONNEES) et relues par verif_quiz.py ; niveaux d'éprouvette à
l'échelle des graduations (K cm par mL) et objets immergés de surface ≈ montée du niveau × largeur intérieure ;
un objet qui flotte est immergé de la fraction rho_objet / rho_liquide de sa hauteur (objets de section constante) ;
à une interface, fraction dans le liquide du bas = (rho_objet - rho_haut) / (rho_bas - rho_haut) ; liquides non
miscibles rangés du plus dense en bas au moins dense en haut ; cubes de volumes comparés à l'échelle (arête ∝ V^(1/3)).
Énoncés sans vert et sans la réponse ; aucun texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig535_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"
EAU = _c.EAU
K = 0.03                                        # cm par mL dans les éprouvettes (comme le cours)
LARG_INT = 0.7                                  # largeur intérieure d'une éprouvette (cm)
ZINC = ("otInk!30", "otInk!15", "otInk!45")
CIRE = ("yellow!55!orange!45", "yellow!40!orange!25", "yellow!60!orange!60")
JUS, SIROP, HUILE, LIN, SALEE = "yellow!45!orange!35", "brown!45!orange!45", _c.HUILE, "yellow!55!orange!40", "cyan!32"

# Données relues par verif_quiz.py
DONNEES = {
    "zinc": 7.1, "a1_v": 40,
    "a2": {"canette": (13.5, 5), "cadre": (1620, 600)},
    "a3": (75, 30),
    "a4": [("$0{,}8$ g/cm³", "$800$ kg/m³"), ("$4\\,500$ kg/m³", "$4{,}5$ g/cm³"), ("$1{,}8$ g/L", "$1{,}8$ kg/m³"),
           ("$1{,}5$ kg/L", "$1\\,500$ kg/m³")],
    "mercure": 13.6,
    "b1": (80, 1.05),                           # jus de pomme : volume (mL), masse volumique (g/mL)
    "b2": (70, 93.1),                           # sirop d'érable : volume (mL), masse (g)
    "b3": {20: 0.998, 80: 0.972},               # eau (g/cm³)
    "b4": (45, 57, 31.2),                       # galet : V1, V2 (mL), masse (g)
    "b5": (35, 41, 51.0),                       # clé en laiton
    "c1": (4.5, 10),                            # titane (g/cm³), volume (cm³)
    "c2": (1260, 10.5),                         # lingot d'argent : masse (g), masse volumique
    "c3": 2.5,
    "c4": [("paraffine", 0.90), ("hêtre", 0.70), ("balsa", 0.16), ("polystyrène", 0.03)],
    "c5": {"huile": 0.92, "eau salée": 1.10, "polypropylène": 0.90, "polyéthylène": 0.96, "nylon": 1.14},
    "x": [("cire d’abeille", 0.96), ("paraffine", 0.90), ("huile de lin", 0.93), ("eau douce", 1.00), ("eau de mer", 1.03)],
    "x3": (60, 85), "x5": 24.0, "x6": (976, 150), "x8": 2.5,
}
RX = dict(DONNEES["x"])
GEOM = {}                                       # positions dessinées, relues par la vérification


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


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


def fr(x, nd=1):
    return _c.fr(x, nd)


def bas_chaine(n, dy=1.15):
    return -dy * (n - 1) - 0.3


def lecture(x, v, txt, cote="droite"):
    return _c.lecture(x, 0.0, v, K, txt, cote)


def eprouvette(x, v, couleur=EAU):
    return _c.eprouvette(x, 0.0, v, 100, None, couleur, K)


# ====================================================================== QUIZ 1 : définition et unités
def a1():
    rho, v = DONNEES["zinc"], DONNEES["a1_v"]
    a0 = 0.32
    a_g = a0 * v ** (1 / 3)                    # arêtes dans le rapport des racines cubiques des volumes
    s = _c.cube(-(a0 * 1.35) / 2, 0.63, a0, *ZINC) + _c.balance(0, 0, f"${fr(rho)}$ g", "$1$ cm³", VD)
    s += _c.cube(3.0 - (a_g * 1.35) / 2, 0.63, a_g, *ZINC) + _c.balance(3.0, 0, f"${round(rho * v)}$ g", f"${v}$ cm³", VD)
    s += notes(-1.0, -0.62, [("chaque cm³ de zinc : $7{,}1$ g ;", LV), (f"${v}$ cm³ : ${v} \\times 7{{,}}1 = {round(rho * v)}$ g.", LV),
                             ("la masse change avec la taille,", LV), ("la masse volumique reste $7{,}1$ g/cm³.", LV)])
    GEOM["a1"] = (a0, a_g)
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    (m1, v1), (m2, v2) = DONNEES["a2"]["canette"], DONNEES["a2"]["cadre"]
    t, w, b = tableau([["objet", "masse", "volume", "$\\rho$ (g/cm³)"],
                       ["canette", f"${fr(m1)}$ g", f"${v1}$ cm³", f"${fr(m1 / v1)}$"],
                       ["cadre", "$1\\,620$ g", f"${v2}$ cm³", f"${fr(m2 / v2)}$"]],
                      [1.6, 1.45, 1.6, 2.0], verts={(1, 3), (2, 3)})
    s = t + notes(-0.1, b - 0.12, [(f"${fr(m1)} \\div {v1} = 2{{,}}7$ ; $1\\,620 \\div {v2} = 2{{,}}7$", LV),
                                   ("même matière : même masse volumique.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()

FIGURES["a3_corrige"] = fig(vchaine(["$m = 75$ g ; $V = 30$ cm³", "$\\rho = 75 \\div 30$", "$\\rho = 2{,}5$ g/cm³"],
                                    ["$\\rho = m \\div V$", "g et cm³ : g/cm³"], larg=4.2))


def a4():
    lignes = [["masse volumique", "égale à"]] + [[g, d] for g, d in DONNEES["a4"]]
    t, w, b = tableau(lignes, [3.3, 2.9], verts={(i, 1) for i in range(1, 5)})
    s = t + notes(-0.1, b - 0.12, [("$1$ g/cm³ $= 1$ kg/L $= 1\\,000$ kg/m³ ;", LG), ("$1$ g/L $= 1$ kg/m³.", LG)])
    return fig(s)


FIGURES["a4_corrige"] = a4()

FIGURES["a5_corrige"] = fig(vchaine(["$13{,}6$ g/cm³", "$13{,}6$ g/mL $= 13{,}6$ kg/L", "$13\\,600$ kg/m³"],
                                    ["$1$ cm³ $= 1$ mL", "$\\times\\ 1\\,000$"], larg=4.4)
                            + notes(-2.2, bas_chaine(3) - 0.15, [("$1$ L de mercure : $13{,}6$ kg,", LO), ("et non $13{,}6$ g.", LO)]))


# ====================================================================== QUIZ 2 : mesurer une masse volumique
def b1():
    v, rho = DONNEES["b1"]
    m = round(v * rho, 1)
    s = eprouvette(0, v, JUS) + lecture(0, v, f"${v}$ mL")
    s += _c.becher(2.7, 0.63, [], larg=1.0, haut=1.0) + _c.balance(2.7, 0, "$0{,}0$ g")
    s += _c.becher(5.0, 0.63, [(v * 0.009, JUS)], larg=1.0, haut=1.0) + _c.balance(5.0, 0, f"${fr(m)}$ g", None, VD)
    for x, t, y in ((0, "1. volume", -0.2), (2.7, "2. tare", -0.2), (5.0, "3. pesée", -0.2)):
        s += noeud(x, y, t, "leg", "north")
    s += notes(-0.6, -0.72, [("tare : la balance affiche $0{,}0$ g avec", LV), ("le bécher vide ; elle pèse ensuite", LV),
                             (f"le jus seul : ${fr(m)}$ g.", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2(corrige):
    v, m = DONNEES["b2"]
    s = eprouvette(0, v, SIROP) + lecture(0, v, f"${v}$ mL")
    s += _c.becher(3.2, 0.63, [(v * 0.009, SIROP)], larg=1.0, haut=1.0) + _c.balance(3.2, 0, f"${fr(m)}$ g")
    s += noeud(0, -0.2, "1. volume", "leg", "north") + noeud(3.2, -0.08, "2. masse\\\\(balance tarée)", "leg", "north")
    if corrige:
        s = vchaine([f"$m = {fr(m)}$ g ; $V = {v}$ mL", f"$\\rho = {fr(m)} \\div {v}$", f"$\\rho = {fr(m / v, 2)}$ g/mL"],
                    ["$\\rho = m \\div V$", "g et mL : g/mL"], larg=4.4)
    return fig(s)


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)

_b3 = DONNEES["b3"]
FIGURES["b3_corrige"] = fig(vchaine([f"à $20$ °C : ${fr(_b3[20], 3)}$ g/cm³", f"à $80$ °C : ${fr(_b3[80], 3)}$ g/cm³"],
                                    ["on chauffe"], larg=4.4)
                            + notes(-2.2, bas_chaine(2) - 0.15, [("même masse, volume un peu plus grand :", LV),
                                                                 ("$\\rho = m \\div V$ diminue un peu.", LV)]))


def galet(x, y, s_=1.4):
    return _c.caillou(x, y, s_)


def cle(x, y, s_=1.0):
    """Clé posée à plat : anneau, tige, deux dents (laiton)."""
    c = "fill=yellow!55!brown!55,draw=brown!60!black,line width=0.5pt"
    return (f"\\filldraw[{c},even odd rule] ({f(x - 0.2 * s_)},{f(y + 0.14 * s_)}) circle ({f(0.14 * s_)}) "
            f"({f(x - 0.2 * s_)},{f(y + 0.14 * s_)}) circle ({f(0.06 * s_)});\n"
            f"\\filldraw[{c}] ({f(x - 0.07 * s_)},{f(y + 0.1 * s_)}) rectangle ({f(x + 0.3 * s_)},{f(y + 0.18 * s_)});\n"
            f"\\filldraw[{c}] ({f(x + 0.14 * s_)},{f(y + 0.02 * s_)}) rectangle ({f(x + 0.2 * s_)},{f(y + 0.1 * s_)});\n"
            f"\\filldraw[{c}] ({f(x + 0.24 * s_)},{f(y + 0.04 * s_)}) rectangle ({f(x + 0.3 * s_)},{f(y + 0.1 * s_)});\n")


def mesure_solide(v1, v2, m, objet, noms, corrige=False):
    """Balance (objet sec), éprouvette avant (V1), éprouvette après (V2, objet immergé)."""
    s = (galet(0, 0.64) if objet == "galet" else cle(0.05, 0.64)) + _c.balance(0, 0, f"${fr(m)}$ g")
    s += eprouvette(1.8, v1) + lecture(1.8, v1, f"${v1}$ mL")
    s += eprouvette(4.2, v2) + (galet(4.2, 0.05) if objet == "galet" else cle(4.15, 0.05))
    s += lecture(4.2, v2, f"${v2}$ mL")
    for x, t, y in ((0, noms[0], -0.2), (1.8, noms[1], -0.2), (4.2, noms[2], -0.2)):
        s += noeud(x, y, t, "leg", "north")
    return s


_V1, _V2, _M4 = DONNEES["b4"]
FIGURES["b4_corrige"] = fig(mesure_solide(_V1, _V2, _M4, "galet", ("1. peser", "2. lire $V_1$", "3. lire $V_2$"))
                            + notes(-1.0, -0.72, [(f"4. $V = {_V2} - {_V1} = {_V2 - _V1}$ cm³ ;", LV),
                                                  (f"$\\rho = {fr(_M4)} \\div {_V2 - _V1} = {fr(_M4 / (_V2 - _V1))}$ g/cm³.", LV)]))

_W1, _W2, _M5 = DONNEES["b5"]
FIGURES["b5_enonce"] = fig(mesure_solide(_W1, _W2, _M5, "cle", ("clé sèche", "avant", "clé immergée")))
FIGURES["b5_corrige"] = fig(vchaine([f"$V = {_W2} - {_W1} = {_W2 - _W1}$ cm³", f"$\\rho = {fr(_M5)} \\div {_W2 - _W1}$",
                                     f"$\\rho = {fr(_M5 / (_W2 - _W1))}$ g/cm³"],
                                    ["$\\rho = m \\div V$", "g et cm³ : g/cm³"], larg=4.2)
                            + notes(-2.1, bas_chaine(3) - 0.15, [("erreur de $1$ mL : $51 \\div 5 = 10{,}2$", LO),
                                                                 ("ou $51 \\div 7 \\approx 7{,}3$ g/cm³.", LO)]))


# ====================================================================== QUIZ 3 : calculer, flotter ou couler
def c1():
    s = boite_t(0, 0, "$\\rho = m \\div V$", 2.6) + boite_t(0, -0.85, "$m = \\rho \\times V$", 2.6, vert=True)
    s += boite_t(0, -1.7, "$V = m \\div \\rho$", 2.6)
    s += noeud(1.45, 0, "définition", LG, "west") + noeud(1.45, -0.85, "pour une masse", LV, "west")
    s += noeud(1.45, -1.7, "pour un volume", LG, "west")
    rho, v = DONNEES["c1"]
    s += notes(-1.3, -2.25, [(f"titane : ${fr(rho)}$ g/cm³ ; ${v}$ cm³ :", LG),
                             (f"$m = {fr(rho)} \\times {v} = {round(rho * v)}$ g.", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()

_m2, _r2 = DONNEES["c2"]
FIGURES["c2_corrige"] = fig(vchaine(["$m = 1\\,260$ g ; $\\rho = 10{,}5$ g/cm³", "$V = 1\\,260 \\div 10{,}5$",
                                     f"$V = {round(_m2 / _r2)}$ cm³"],
                                    ["$V = m \\div \\rho$", "g ÷ g/cm³ : cm³"], larg=4.6))


def c3():
    s = _c.becher(0, 0, [(1.1, EAU)], larg=1.6, haut=1.5)
    s += "\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.6pt] (0.25,0.13) circle (0.1);\n"
    s += "\\draw[rappel] (0.36,0.13) -- (1.05,0.13);\n" + noeud(1.07, 0.13, "bille de verre :\\\\$2{,}5$ g/cm³", "leg", "west")
    s += "\\draw[rappel] (0.45,0.85) -- (1.05,0.95);\n" + noeud(1.07, 0.95, "eau : $1{,}0$ g/cm³", "leg", "west")
    s += notes(-0.8, -0.5, [("$2{,}5 > 1{,}0$ : la bille coule,", LV), ("même si elle ne pèse que $2$ g.", LV)])
    GEOM["c3"] = (0.13, 0.1)
    return fig(s)


FIGURES["c3_corrige"] = c3()


def c4():
    ye, h, w = 1.3, 0.9, 0.7
    s = f"\\fill[{EAU}] (0.04,0.04) rectangle (6.36,{f(ye)});\n\\draw[cyan!50!black,line width=0.6pt] (0.04,{f(ye)}) -- (6.36,{f(ye)});\n"
    fills = {"paraffine": "yellow!15", "hêtre": "brown!30!orange!40", "balsa": "brown!15!orange!20", "polystyrène": "white"}
    geo = []
    for k, (nom, rho) in enumerate(DONNEES["c4"]):
        x = 0.8 + 1.6 * k
        code, top = _c.bloc_flottant(x, ye, w, h, rho, 1.0, fills[nom])
        s += code
        geo.append((nom, top - h, top))
        s += noeud(x, 2.85, nom, "leg", "south") + noeud(x, 2.32, f"${round(rho * 100)}$ \\%", LV, "south")
    s += "\\draw[verre,line width=1pt] (0,2.2) -- (0,0) -- (6.4,0) -- (6.4,2.2);\n"
    s += notes(-0.1, -0.15, [("partie immergée $= \\rho \\div 1{,}0$ de la hauteur :", LV),
                             ("plus $\\rho$ est grande, plus le bloc s’enfonce.", LV)])
    GEOM["c4"] = (ye, h, geo)
    return fig(s)


FIGURES["c4_corrige"] = c4()


def c5():
    d = DONNEES["c5"]
    yi, yh, hb = 1.2, 2.2, 0.4                   # interface, surface de l'huile, hauteur des objets
    s = f"\\fill[{SALEE}] (0.04,0.04) rectangle (1.56,{f(yi)});\n\\fill[{HUILE}] (0.04,{f(yi)}) rectangle (1.56,{f(yh)});\n"
    s += f"\\draw[otInk!45,line width=0.5pt] (0.04,{f(yi)}) -- (1.56,{f(yi)});\n\\draw[otInk!45,line width=0.5pt] (0.04,{f(yh)}) -- (1.56,{f(yh)});\n"
    f_pp = d["polypropylène"] / d["huile"]                                  # dans l'huile, flotte à sa surface
    y_pp = yh - f_pp * hb
    f_pe = (d["polyéthylène"] - d["huile"]) / (d["eau salée"] - d["huile"])  # part dans l'eau salée, à l'interface
    y_pe = yi - f_pe * hb
    s += f"\\filldraw[fill=red!45,draw=otInk!75,line width=0.6pt] (0.25,{f(y_pp)}) rectangle (0.75,{f(y_pp + hb)});\n"
    s += f"\\filldraw[fill=otSky,draw=otInk!75,line width=0.6pt] (0.95,{f(y_pe)}) rectangle (1.3,{f(y_pe + hb)});\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!85,line width=0.6pt] (0.35,0.04) rectangle (0.85,0.16);\n"
    s += "\\draw[verre,line width=1pt] (0,2.7) -- (0,0) -- (1.6,0) -- (1.6,2.7);\n"
    s += "\\draw[rappel] (0.25,2.02) -- (-0.3,2.45);\n" + noeud(-0.32, 2.45, "polypropylène :\\\\$0{,}90$", "leg", "east")
    s += f"\\draw[rappel] (0.95,{f(y_pe + 0.2)}) -- (-0.3,{f(y_pe + 0.2)});\n" + noeud(-0.32, y_pe + 0.2, "polyéthylène :\\\\$0{,}96$", "leg", "east")
    s += "\\draw[rappel] (0.35,0.1) -- (-0.3,0.25);\n" + noeud(-0.32, 0.25, "nylon : $1{,}14$", "leg", "east")
    s += f"\\draw[rappel] (1.62,{f((yi + yh) / 2)}) -- (1.95,{f((yi + yh) / 2)});\n" + noeud(1.97, (yi + yh) / 2, "huile :\\\\$0{,}92$", "leg", "west")
    s += "\\draw[rappel] (1.62,0.6) -- (1.95,0.6);\n" + noeud(1.97, 0.6, "eau salée :\\\\$1{,}10$", "leg", "west")
    s += notes(-2.6, -0.2, [("le plus dense en bas ; chaque objet", LV), ("s’arrête sur le liquide juste plus", LV),
                            ("dense que lui (en g/cm³).", LV)])
    GEOM["c5"] = {"yi": yi, "yh": yh, "hb": hb, "pp": (y_pp, y_pp + hb), "pe": (y_pe, y_pe + hb), "nylon": (0.04, 0.16)}
    return fig(s)


FIGURES["c5_corrige"] = c5()

# ====================================================================== épreuve : la cire d'abeille
_t, _w, _b = tableau([["matière", "$\\rho$ (g/cm³)"]] + [[n, f"${fr(r, 2)}$"] for n, r in DONNEES["x"]], [2.8, 2.2])
FIGURES["x_contexte"] = fig(_t)


def x1():
    a_g, a_p = 1.35, 0.45                      # arêtes : rapport 3, volumes : rapport 27
    s = _c.cube(0, 0, a_g, *CIRE) + _c.cube(2.6, 0, a_p, *CIRE)
    s += noeud(0.9, -0.08, "bloc", "leg", "north") + noeud(2.85, -0.08, "morceau", "leg", "north")
    s += notes(-0.1, -0.65, [("volume $27$ fois plus petit,", LV), ("masse $27$ fois plus petite :", LV),
                             ("$m \\div V$ ne change pas.", LV)])
    GEOM["x1"] = (a_g, a_p)
    return fig(s)


FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = fig(vchaine(["$0{,}96$ g/cm³", "$0{,}96 \\times 1\\,000 = 960$ kg/m³"], ["$\\times\\ 1\\,000$"], larg=4.4))

_X1, _X2 = DONNEES["x3"]
_W_CIRE, _DX_CIRE = 0.4, -0.07
_H_CIRE = (_X2 - _X1) * K * LARG_INT / _W_CIRE   # surface du morceau = montée du niveau × largeur intérieure


def morceau_tige(x, y0=0.3, w=_W_CIRE):
    """Morceau de cire maintenu sous l'eau par une tige très fine qui sort de l'éprouvette."""
    x += _DX_CIRE
    s = f"\\filldraw[fill={CIRE[0]},draw=otInk!70,line width=0.6pt] ({f(x - w / 2)},{f(y0)}) rectangle ({f(x + w / 2)},{f(y0 + _H_CIRE)});\n"
    s += f"\\draw[otInk!80,line width=0.7pt] ({f(x)},{f(y0 + _H_CIRE)}) -- ({f(x)},{f(100 * K + 0.75)});\n"
    GEOM["morceau"] = (y0, y0 + _H_CIRE, w)
    return s


def x3(corrige):
    s = eprouvette(0, _X1) + lecture(0, _X1, f"${_X1}$ mL")
    s += eprouvette(2.6, _X2) + morceau_tige(2.6) + lecture(2.6, _X2, f"${_X2}$ mL")
    s += noeud(2.6 + _DX_CIRE, 100 * K + 0.8, "tige fine", "leg", "south")
    s += noeud(0, -0.2, "avant", "leg", "north") + noeud(2.6, -0.2, "morceau enfoncé", "leg", "north")
    if corrige:
        s += notes(-0.6, -0.72, [(f"$V = {_X2} - {_X1} = {_X2 - _X1}$ mL $= {_X2 - _X1}$ cm³ ;", LV),
                                 ("la tige est si fine que son", LV), ("volume est négligeable.", LV)])
    return fig(s)


FIGURES["x3_enonce"] = x3(False)
FIGURES["x3_corrige"] = x3(True)


def x4():
    s = eprouvette(0, _X2) + morceau_tige(0)
    s += "\\draw[rappel] (0.13,1.2) -- (0.95,1.2);\n" + noeud(0.97, 1.2, "tout le morceau\\\\sous l’eau", "leg", "west")
    s += f"\\draw[rappel] ({f(_DX_CIRE + 0.02)},{f(100 * K + 0.5)}) -- (0.95,{f(100 * K + 0.5)});\n" + noeud(0.97, 100 * K + 0.5, "tige très fine", "leg", "west")
    s += notes(-0.6, -0.3, [("la cire est moins dense que l’eau :", LV), ("seule, elle flotterait et une petite", LV),
                            ("partie dépasserait de l’eau.", LV)])
    return fig(s)


FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = fig(vchaine(["$m = 24{,}0$ g ; $V = 25$ cm³", "$\\rho = 24{,}0 \\div 25 = 0{,}96$ g/cm³"],
                                    ["$\\rho = m \\div V$"], larg=4.8)
                            + notes(-2.4, bas_chaine(2) - 0.15, [("comme la cire d’abeille ($0{,}96$),", LV),
                                                                 ("pas la paraffine ($0{,}90$).", LV)]))
_r6, (_m6, _v6) = RX["cire d’abeille"], DONNEES["x6"]
FIGURES["x6_corrige"] = fig(vchaine([f"$1$ moule : $0{{,}}96 \\times {_v6} = {round(_r6 * _v6)}$ g",
                                     f"${_m6} \\div {round(_r6 * _v6)} \\approx {fr(_m6 / (_r6 * _v6))}$",
                                     f"${int(_m6 // (_r6 * _v6))}$ bougies entières"],
                                    [f"pour ${_m6}$ g", "partie entière"], larg=4.4))


def x7():
    hb, wb = 0.7, 0.6
    rc = RX["cire d’abeille"]
    s = ""
    geo = {}
    for x, nom, col in ((0, "huile de lin", LIN), (2.1, "eau douce", EAU), (4.2, "eau de mer", "cyan!30")):
        rl = RX[nom]
        ye = 1.25
        s += f"\\fill[{col}] ({f(x - 0.67)},0.03) rectangle ({f(x + 0.67)},{f(ye)});\n"
        s += f"\\draw[otInk!45,line width=0.5pt] ({f(x - 0.67)},{f(ye)}) -- ({f(x + 0.67)},{f(ye)});\n"
        if rc > rl:
            s += f"\\filldraw[fill={CIRE[0]},draw=otInk!75,line width=0.6pt] ({f(x - wb / 2)},0.05) rectangle ({f(x + wb / 2)},{f(0.05 + hb)});\n"
            geo[nom] = (0.05, 0.05 + hb, ye)
            txt = "coule"
        else:
            code, top = _c.bloc_flottant(x, ye, wb, hb, rc, rl, CIRE[0])
            s += code
            geo[nom] = (top - hb, top, ye)
            txt = f"flotte : ${round(100 * rc / rl)}$ \\%"
        s += _c.becher(x, 0, [], larg=1.4, haut=1.6)
        s += noeud(x, 1.68, txt, LV, "south")
        s += noeud(x, -0.08, f"{nom}\\\\${fr(rl, 2)}$", "leg", "north")
    s += notes(-0.7, -1.05, [("cire : $0{,}96$ g/cm³ ; elle coule dans", LV), ("un liquide moins dense qu’elle,", LV),
                             ("et flotte sur un liquide plus dense.", LV)])
    GEOM["x7"] = (hb, geo)
    return fig(s)


FIGURES["x7_corrige"] = x7()


def x8():
    ech = 0.8                                   # 0,8 cm sur le dessin pour 1 cm réel
    e = DONNEES["x8"]
    rc = RX["cire d’abeille"]
    ye = 2.4
    h = e * ech
    yb = ye - rc / RX["eau douce"] * h
    s = f"\\fill[{EAU}] (-0.26,0.04) rectangle (5.56,{f(ye)});\n\\draw[cyan!50!black,line width=0.6pt] (-0.26,{f(ye)}) -- (5.56,{f(ye)});\n"
    s += f"\\filldraw[fill={CIRE[0]},draw=otInk!75,line width=0.6pt] (0.4,{f(yb)}) rectangle (3.6,{f(yb + h)});\n"
    s += f"\\draw[black!80,line width=1pt] (2.0,{f(yb + h)}) -- (2.0,{f(yb + h + 0.25)});\n"
    s += "\\draw[verre,line width=1pt] (-0.3,2.8) -- (-0.3,0) -- (5.6,0) -- (5.6,2.8);\n"
    s += f"\\draw[{VD},line width=0.9pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (3.9,{f(yb)}) -- (3.9,{f(ye)});\n"
    s += noeud(4.0, (yb + ye) / 2, "$2{,}4$ cm", LV, "west")
    s += f"\\draw[rappel] (3.3,{f(yb + h + 0.01)}) -- (3.0,2.9);\n" + noeud(2.6, 2.9, "$0{,}1$ cm dépasse", LV, "south west")
    s += notes(-0.3, -0.15, [("sous l’eau : $0{,}96 \\times 2{,}5 = 2{,}4$ cm ;", LV), ("hors de l’eau : $2{,}5 - 2{,}4 = 0{,}1$ cm.", LV),
                             ("(dessin à l’échelle $0{,}8$)", LG)])
    GEOM["x8"] = (ech, yb, yb + h, ye)
    return fig(s)


FIGURES["x8_corrige"] = x8()
