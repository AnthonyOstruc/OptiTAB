# -*- coding: utf-8 -*-
r"""Figures du quiz « Cohésion, dissolution et extraction » (physique-chimie Première, notion 484).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes dessins que le cours (../../figures/figures.py) : ions, molécules d'eau, tubes, ampoule à décanter, ions
carboxylate et micelles. Phase aqueuse en cyan pâle, phase organique en jaune pâle ; δ+ en bleu, δ− en rouge.
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
Les valeurs recalculées par verif_quiz.py sont rangées dans POINTS.
"""
import importlib.util
from math import cos, sin, radians
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig484_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
lewis, A, ion, hydrate, tube, ampoule = _cours.lewis, _cours.A, _cours.ion, _cours.hydrate, _cours.tube, _cours.ampoule
queue, tete, legende, EAU, ORG = _cours.queue, _cours.tete, _cours.legende, _cours.EAU, _cours.ORG

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legB/.style={leg,text=blue!70!black},
  legR/.style={leg,text=red!70!black},
  atome/.style={font=\otRegular\fontsize{12.5}{14}\selectfont,text=otInk,inner sep=0pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, h=0.55, pas=0.85, x=0.0, y=0.0):
    """Boîtes empilées reliées par des flèches ; items = [(texte, verte)]."""
    s = ""
    for i, (t, v) in enumerate(items):
        yc = y - pas * i
        s += boite(x, yc, t, w, h, v)
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(x)},{f(yc - h / 2)}) -- ({f(x)},{f(yc - pas + h / 2)});\n"
    return s


def fin(tikz, ajout):
    """Ajoute des éléments à une figure complète du cours (ampoule)."""
    assert tikz.count("\\end{tikzpicture}") == 1
    return tikz.replace("\\end{tikzpicture}", ajout + "\\end{tikzpicture}\n")


def micelle(xc, yc, R, rg, txt, coul="yellow!45"):
    s = f"\\fill[{coul}] ({f(xc)},{f(yc)}) circle ({f(rg)});\n" + noeud(xc, yc, txt, "leg")
    for k in range(12):
        th = 30 * k + 15
        xh, yh = xc + R * cos(radians(th)), yc + R * sin(radians(th))
        s += queue(xh - 0.13 * cos(radians(th)), yh - 0.13 * sin(radians(th)), th + 180, n=4, pas=0.16)
        s += tete(xh, yh)
    return s


# ====================================================================== quiz 1
# a1 : fluorure de calcium, attraction entre ions de signes opposés
_s = ion(0, 0, 0.3, "green!40", "$-$", 8) + ion(1.6, 0, 0.28, "violet!35", "$2+$", 7) + ion(3.2, 0, 0.3, "green!40", "$-$", 8)
for _a, _b in ((0.37, 0.75), (1.25, 0.87), (1.95, 2.33), (2.83, 2.45)):
    _s += f"\\draw[{VD},line width=1.0pt,{FLECHE}] ({f(_a)},0) -- ({f(_b)},0);\n"
_s += noeud(0, -0.36, r"$\mathrm{F^-}$", "legG", "north") + noeud(1.6, -0.36, r"$\mathrm{Ca^{2+}}$", "legG", "north")
_s += noeud(3.2, -0.36, r"$\mathrm{F^-}$", "legG", "north")
TOLERE["a1_corrige"] = ("charge « 2+ » écrite dans le disque de l'ion calcium, comme les ions du cours : "
                        "aucun trait sous le texte (relu à 400 dpi)")
FIGURES["a1_corrige"] = fig(_s + notes(-0.35, -1.0, [("attraction électrostatique entre", LV),
                                                      ("ions de signes opposés : forte", LV),
                                                      (r"d'où la fusion à $1\,418$ °C", "legG")]))


# a2 : deux molécules d'éthanol reliées par un pont hydrogène
def ethanol(xo, y):
    s = lewis({"o": A("O", xo, y, d=[90, 270]), "h": A("H", xo + 0.9, y)}, [("o", "h", 1)])
    s += noeud(xo - 0.62, y, r"C$_2$H$_5$", "atome", "east")
    s += f"\\draw[otInk,line width=0.9pt] ({f(xo - 0.6)},{f(y)}) -- ({f(xo - 0.22)},{f(y)});\n"
    return s


_s = ethanol(1.0, 0) + ethanol(1.9, -1.35)
_s += f"\\draw[otOrange!85!black,line width=1.1pt,dash pattern=on 2pt off 1.6pt] (1.9,-0.25) -- (1.9,-0.98);\n"
_s += noeud(2.05, -0.62, "pont hydrogène", "legO", "west")
FIGURES["a2_corrige"] = fig(_s + notes(-0.55, -1.85, [("ébullition : ponts hydrogène rompus", LV),
                                                      ("liaisons covalentes O–H : intactes", LV)]))

# a3 : qui peut former des ponts hydrogène ?
_t, _w, _b = tableau([["espèce", "H sur O ?", "pont H ?"], ["méthanol", "oui", "oui"], ["méthanal", "non", "non"],
                      ["chlorométhane", "non", "non"], ["propane", "non", "non"]], [2.95, 1.85, 1.65], verts={(1, 1), (1, 2)})
FIGURES["a3_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("méthanal : aucun H lié à l'oxygène", "legG"), ("il faut un H lié à O, N ou F", "legG"),
                                                         ("seul le méthanol en forme", LV)]))
POINTS["a3"] = {"méthanol": ("C", "O"), "méthanal": ("C",), "chlorométhane": ("C",), "propane": ("C",)}   # atomes liés à H

# a4 : nitrate de calcium, de la masse à la concentration des ions
_n = 3.28 / 164.1
_c = _n / 0.2000
FIGURES["a4_corrige"] = fig(pile([(r"$n = 3{,}28 / 164{,}1 = 2{,}00 \times 10^{-2}$ mol", False),
                                  (r"$c = n / V = 0{,}100$ mol/L", False),
                                  (r"$[\cm{NO3-}] = 2c = 0{,}200$ mol/L", True)], 5.6)
                            + notes(-2.8, -2.05, [(r"neutralité : $2 \times 0{,}100 = 0{,}200$", "legG")]))
POINTS["a4"] = {"n": _n, "c": _c, "NO3": 2 * _c, "Ca": _c}

# a5 : phosphate de sodium, concentrations des ions
_k = 12.0
_s = ""
for _i, (_nom, _v, _col) in enumerate(((r"$\mathrm{Na^+}$", 0.120, "violet!35"), (r"$\mathrm{PO_4^{3-}}$", 0.040, "blue!30"))):
    _x = 1.1 * _i
    _s += f"\\fill[{_col}] ({f(_x)},0) rectangle ({f(_x + 0.7)},{f(_v * _k)});\n"
    _s += noeud(_x + 0.35, _v * _k + 0.03, f"${_v:.3f}$".replace(".", "{,}"), "leg", "south")
    _s += noeud(_x + 0.35, -0.06, _nom, "leg", "north")
_s += "\\draw[otInk!60,line width=0.5pt] (-0.15,0) -- (2.0,0);\n"
_s += noeud(-0.15, 2.0, "concentrations (mol/L)", "legG", "south west")
_s += notes(2.35, 1.45, [(r"$[\mathrm{Na^+}] = 3c$", LV), (r"$[\mathrm{PO_4^{3-}}] = c$", LV),
                         (r"$0{,}120 = 3 \times 0{,}040$", LV)])
_s += notes(-0.15, -0.65, [(r"$\cm{Na3PO4(s) -> 3 Na+(aq) + PO4^3-(aq)}$", "legG")])
FIGURES["a5_corrige"] = fig(_s)
POINTS["a5"] = {"c": 0.040, "Na": 0.120, "PO4": 0.040}

# ====================================================================== quiz 2
_t, _w, _b = tableau([["solvant", "polaire ?", "urée"], ["eau", "oui", "très soluble"], ["cyclohexane", "non", "peu soluble"],
                      ["huile", "non", "peu soluble"], ["white-spirit", "non", "peu soluble"]], [2.35, 1.7, 2.3], verts={(1, 2)})
FIGURES["b1_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("urée : polaire, liaisons N–H", "legG"),
                                                         ("qui se ressemble s'assemble", LV)]))

FIGURES["b2_corrige"] = fig(tube(0, [(1.8, EAU)])
                            + notes(1.0, 2.05, [("eau + méthanol", "leg"), ("une seule phase :", LV), ("liquides miscibles", LV),
                                                ("tous deux polaires", "legG")]))

# b3 : acide benzoïque, solution saturée
_k = 5.0
_dis = 2.4 * 0.200
_s = f"\\fill[otGreen!30] (0,-0.2) rectangle ({f(_dis * _k)},0.2);\n"
_s += f"\\fill[otInk!22] ({f(_dis * _k)},-0.2) rectangle ({f(1.00 * _k)},0.2);\n"
_s += f"\\draw[otInk!60,line width=0.5pt] (0,-0.2) rectangle ({f(1.00 * _k)},0.2);\n"
_s += noeud(2.5, 0.27, r"$1{,}00$ g introduit", "legG", "south")
_s += noeud(_dis * _k / 2, -0.27, r"$0{,}48$ g dissous", LV, "north")
_s += noeud((_dis + 1.00) * _k / 2, -0.27, r"$0{,}52$ g au fond", LV, "north")
FIGURES["b3_corrige"] = fig(_s + notes(-0.1, -0.95, [(r"$m_{\max} = 2{,}4 \times 0{,}200 = 0{,}48$ g", "legG"),
                                                     (r"reste : $1{,}00 - 0{,}48 = 0{,}52$ g", LV),
                                                     ("la solution est saturée", "legG")]))
POINTS["b3"] = {"dissous": _dis, "reste": 1.00 - _dis}

# b4 : trois solvants versés dans l'eau
_TUBES = [("acétate\\\\d'éthyle", 0.90, False, [(1.0, EAU), (1.8, ORG)], "au-dessus"),
          ("1,2-dichloro-\\\\éthane", 1.25, False, [(1.0, ORG), (1.8, EAU)], "en dessous"),
          ("acétone", None, True, [(1.8, EAU)], "une phase")]
_s = ""
for _i, (_nom, _d, _mis, _ph, _verdict) in enumerate(_TUBES):
    _x = 2.2 * _i
    _s += tube(_x, _ph)
    _s += noeud(_x + 0.3, -0.1, _nom, "leg", "north")
    _s += noeud(_x + 0.3, -1.05, _verdict, LV, "north")
for _i, (_col, _lab) in enumerate(((EAU, "eau"), (ORG, "solvant"))):
    _x = 0.6 + 2.2 * _i
    _s += f"\\filldraw[fill={_col},draw=otInk!50,line width=0.4pt] ({f(_x)},-1.85) rectangle ({f(_x + 0.35)},-1.6);\n"
    _s += noeud(_x + 0.45, -1.725, _lab, "legG", "west")
FIGURES["b4_corrige"] = fig(_s)
POINTS["b4"] = [(d, mis, ph, v) for _n_, d, mis, ph, v in _TUBES]

# b5 : extraction du β-carotène
FIGURES["b5_corrige"] = fin(ampoule("orange!35", EAU, "cyclohexane +\\\\$\\beta$-carotène\\\\(orangé)", "phase aqueuse"),
                            notes(-1.6, -0.25, [("dégazer : tête en bas, robinet ouvert", LV),
                                                ("ôter le bouchon avant le robinet", LV),
                                                (r"$2 \times 10$ mL fait mieux que $1 \times 20$ mL", LV)]))

# ====================================================================== quiz 3
FIGURES["c1_enonce"] = ampoule("otInk!5", "yellow!18", "phase 1", "phase 2")
_g = "".join(f"\\filldraw[fill=cyan!45,draw=cyan!60!black,line width=0.3pt] ({f(_x)},{f(_y)}) circle (0.05);\n"
             for _x, _y in ((-0.12, 3.02), (0.1, 2.9), (0.0, 3.12)))
FIGURES["c1_corrige"] = fin(ampoule("otInk!5", "yellow!18", "phase 1 : aqueuse", "phase 2 : solvant"),
                            _g + notes(-1.6, -0.25, [("exemple : les gouttes d'eau ajoutées", "legG"),
                                                     ("se mêlent à la phase 1 :", LV),
                                                     ("c'est la phase aqueuse", LV)]))

_s = tete(1.4, 0) + queue(1.53, 0, 0, n=11)
FIGURES["c2_corrige"] = fig(_s + noeud(1.4, -0.3, r"tête $-\mathrm{COO^-}$\\hydrophile", LV, "north")
                            + noeud(2.45, 0.25, "queue carbonée : lipophile", LV, "south")
                            + notes(0.2, -1.35, [("l'ion est amphiphile", "legG")]))

FIGURES["c3_corrige"] = fig(pile([("1. verser la solution, puis le solvant", True), ("2. boucher et agiter", True),
                                  ("3. dégazer : tête en bas, robinet", True), ("4. laisser décanter sur le support", True),
                                  ("5. ôter le bouchon, puis recueillir", True)], 6.0, h=0.5, pas=0.78))

_s = tete(1.4, 0) + queue(1.53, 0, 0, n=12)
_s += noeud(1.4, -0.3, "partie 1", "legN", "north") + noeud(2.55, 0.25, "partie 2", "legN", "south")
FIGURES["c4_enonce"] = fig(_s + noeud(2.0, -0.95, r"ion dodécylsulfate $\cm{C12H25OSO3-}$", "legN", "north"))
FIGURES["c4_corrige"] = fig(_s + notes(-0.1, -0.95, [("1 : tête chargée, hydrophile", LV),
                                                     ("2 : chaîne carbonée, lipophile", LV),
                                                     ("ion amphiphile : tensioactif", "legG")]))

FIGURES["c5_corrige"] = fig(micelle(2.0, 0, 1.45, 0.85, "huile") + noeud(3.85, 1.35, "eau", "legG", "west")
                            + notes(-0.2, -1.85, [("queues lipophiles : dans l'huile", LV),
                                                  (r"têtes $-\mathrm{COO^-}$ : côté eau", LV),
                                                  ("micelles emportées au rinçage", "legG")]))

# ====================================================================== épreuve : le limonène de l'orange
_SOLV = [("propan-2-ol", True, 0.79, "inflammable"), ("heptane", False, 0.68, "inflammable"), ("chloroforme", False, 1.48, "toxique")]
_t, _w, _b = tableau([["solvant", "miscible ?", "densité"]]
                     + [[n, "oui" if m else "non", f"${d:.2f}$".replace(".", "{,}")] for n, m, d, dg in _SOLV],
                     [2.35, 1.85, 1.4])
FIGURES["ex_enonce"] = fig(_t + notes(-0.1, _b - 0.12, [(r"miscible : avec l'eau ; eau : $d = 1{,}00$", "legG"),
                                                        ("propan-2-ol, heptane : inflammables", "legG"),
                                                        ("chloroforme : toxique", "legG")]))
POINTS["solvants"] = _SOLV

FIGURES["x1_corrige"] = fig(noeud(0, 0.62, r"limonène $\cm{C10H16}$ : C et H seulement", "legN", "south")
                            + pile([("des ions ? non", False), ("H lié à O, N ou F ? non", False),
                                    ("van der Waals seulement", True)], 4.4))

_s = boite(0.9, 0, "limonène\\\\apolaire", 1.8, 0.9)
_s += boite(4.72, 0.65, "heptane, apolaire :\\\\très soluble", 3.5, 0.9, True)
_s += boite(4.72, -0.65, r"eau, polaire :\\$0{,}014$ g/L", 3.5, 0.9, st="cel,text=red!70!black")
_s += f"\\draw[{VD},line width=1.0pt,{FLECHE}] (1.85,0.2) -- (2.85,0.6);\n"
_s += f"\\draw[red!70!black,line width=1.0pt,dash pattern=on 3pt off 2pt,{FLECHE}] (1.85,-0.2) -- (2.85,-0.6);\n"
FIGURES["x2_corrige"] = fig(_s + notes(-0.0, -1.3, [("qui se ressemble s'assemble", LV)]))

FIGURES["x3_corrige"] = fig(pile([(r"$s = 0{,}014$ g/L ; $V = 0{,}080$ L", False),
                                  (r"$m = s \times V = 0{,}014 \times 0{,}080$", False),
                                  (r"$m = 1{,}1 \times 10^{-3}$ g $= 1{,}1$ mg", True)], 5.4)
                            + notes(-2.7, -2.05, [("le reste forme les gouttelettes", "legG")]))
POINTS["x3"] = {"m_mg": 0.014 * 0.080 * 1000}

FIGURES["x4_corrige"] = fig(hydrate(0.9, 0, "+") + noeud(0.9, -1.0, r"ion $\mathrm{Na^+}$ hydraté", "legN", "north")
                            + notes(2.05, 0.75, [(r"O ($\delta-$)", LV), ("tourné vers l'ion", LV)])
                            + legende(2.2, -0.35, [("red!55", 0.14, "", "atome O"), ("white", 0.085, "", "atome H")]))

_t, _w, _b = tableau([["solvant", "jugement"], ["propan-2-ol", "écarté : miscible"], ["chloroforme", "toxique : à éviter"],
                      ["heptane", "retenu"]], [2.35, 3.6], verts={(3, 0), (3, 1)})
FIGURES["x5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("d'abord non miscible,", "legG"), ("puis le moins dangereux", "legG")]))

FIGURES["x6_enonce"] = ampoule("otInk!4", "otInk!12", "phase 1", "phase 2")
FIGURES["x6_corrige"] = fin(ampoule("yellow!22", EAU, "phase 1 : heptane\\\\+ limonène", "phase 2 : eau\\\\salée"),
                            notes(-1.6, -0.25, [(r"organique : $0{,}68 < d < 0{,}84$", "legG"),
                                                (r"aqueuse salée : $d > 1$", "legG"),
                                                ("la moins dense, au-dessus : phase 1", LV)]))
POINTS["x6"] = {"haut": "organique", "d_org": (0.68, 0.84), "d_aq": 1.0}

_b7 = ("\\fill[cyan!12] (-0.45,-1.15) rectangle (0.45,-0.8);\n"
       "\\draw[otInk!70,line width=0.8pt] (-0.45,-0.3) -- (-0.45,-1.15) -- (0.45,-1.15) -- (0.45,-0.3);\n"
       "\\filldraw[fill=cyan!45,draw=cyan!60!black,line width=0.3pt] (0,-0.12) circle (0.045);\n")
FIGURES["x7_corrige"] = fin(ampoule("yellow!22", EAU, "phase organique\\\\(limonène)", "phase aqueuse"),
                            _b7 + notes(0.65, -0.45, [("sort en premier :", LV), ("la phase aqueuse", LV)])
                            + notes(-1.6, -1.45, [("le limonène reste au-dessus", LV)]))

FIGURES["x8_corrige"] = fig(micelle(2.0, 0, 1.6, 0.95, "limonène", "yellow!35") + noeud(4.0, 1.45, "eau", "legG", "west")
                            + notes(-0.2, -2.0, [("queues dans le limonène,", LV), ("têtes chargées côté eau", LV),
                                                 ("micelles emportées au rinçage", "legG")]))
