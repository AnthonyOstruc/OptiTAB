# -*- coding: utf-8 -*-
r"""Figures du quiz « Transformations physiques » (physique-chimie Seconde, notion 504).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Modèle particulaire repris du cours (../../figures/figures.py : boite, glacon) ; courbe de chauffage de 200 g d'acide
éthanoïque tracée à l'échelle de l'énergie reçue (paliers proportionnels à L) ; chaînes de calcul verticales ; flèches
d'énergie en vert dans les corrigés. Valeurs relues par verif_quiz.py (POINTS). Énoncés sans vert ; largeur ≤ 6,5 cm ;
aucun texte posé sur un trait.
"""
import importlib.util
from math import cos, radians, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig504_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
recipient, glacon = _cours.boite, _cours.glacon
L_FUS, L_VAP = _cours.L_FUS, _cours.L_VAP

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  grand/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otGreenDark,inner sep=1.5pt},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  proj/.style={otMuted,line width=0.45pt,dashed},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flG/.style={otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flVV/.style={otGreenDark,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.55):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), st_corps="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = st_corps
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def vchaine(items, ops, larg=4.0, dy=1.2, x=0.0, y=0.0):
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches, opération à droite."""
    s = ""
    for k, t in enumerate(items):
        yk = y - dy * k
        s += bvert(x, yk, t, larg) if k == len(items) - 1 else boite(x, yk, t, w=larg)
    for k, op in enumerate(ops):
        y0, y1 = y - dy * k - 0.33, y - dy * (k + 1) + 0.33
        s += fleche(x, y0, x, y1, "flV")
        s += noeud(x + 0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def cadre_vert(x0, y0, x1, y1):
    return f"\\draw[{VD},line width=1.1pt,rounded corners=4pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"


# ====================================================================== quiz 1
# a1 : les trois états, le liquide encadré
_c = recipient(0, "solide", "solide") + recipient(2.25, "liquide") + recipient(4.5, "gaz", "gaz")
_c += noeud(3.2, -0.08, "liquide", LV, "north") + cadre_vert(2.12, -0.55, 4.28, 2.02)
_c += notes(0.3, -0.8, [("mercure liquide : rapprochées", LV), ("et désordonnées", LV)], pas=0.5)
FIGURES["a1_corrige"] = fig(_c)

# a2 : paraffine solide et fondue
_c = recipient(0, "solide", "paraffine solide") + recipient(3.0, "liquide", "paraffine fondue")
_c += fleche(2.05, 1.0, 2.9, 1.0, "flG") + noeud(2.47, 1.12, "fusion", "petit", "south")
_c += notes(0.2, -0.75, [("les mêmes molécules :", LV), ("seuls l’ordre et le mouvement changent", LV)], pas=0.5)
FIGURES["a2_corrige"] = fig(_c)

# a3 : situations et changements d'état
A3 = [("antimites", "s → g", "sublimation"), ("chocolat", "l → s", "solidification"),
      ("canette", "g → l", "liquéfaction"), ("bougie", "s → l", "fusion")]
_lig = [["situation", "états", "changement"]] + [[a, b, c] for a, b, c in A3]
_t, _w, _b = tableau(_lig, [1.95, 1.45, 2.6], h=0.5, verts={(i, 2) for i in range(1, 5)})
FIGURES["a3_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("s : solide ; l : liquide ; g : gaz", "legG")]))
POINTS["a3"] = A3

# a4 : la masse se conserve, pas le volume
RHO_GLACE, RHO_EAU, V_GLACE = 0.92, 1.00, 750
_m = RHO_GLACE * V_GLACE
_c = "\\filldraw[fill=cyan!12,draw=cyan!50!black,line width=0.7pt,rounded corners=2pt] (0,0) rectangle (1.2,1.2);\n"
_c += "\\draw[white,line width=1.2pt] (0.25,0.85) -- (0.45,1.0);\n"
_c += fleche(1.4, 0.6, 2.7, 0.6, "flG") + noeud(2.05, 0.72, "fusion", "petit", "south")
_c += "\\fill[cyan!18] (2.92,0.02) rectangle (4.08,1.0);\n\\draw[otInk!70,line width=0.8pt] (2.9,1.45) -- (2.9,0) -- (4.1,0) -- (4.1,1.45);\n"
_c += noeud(0.6, -0.08, f"glace\\\\${V_GLACE}$ mL, ${_m:.0f}$ g", "leg", "north")
_c += noeud(3.5, -0.08, f"eau liquide\\\\${_m / RHO_EAU:.0f}$ mL, ${_m:.0f}$ g", LV, "north")
_c += notes(-0.3, -1.05, [("la masse se conserve, pas le volume", LV)])
FIGURES["a4_corrige"] = fig(_c)
POINTS["a4"] = {"m": _m, "V": _m / RHO_EAU}

# a5 : équations correctes
A5 = [("plomb", "\\mathrm{Pb(l) \\rightarrow Pb(s)}", True), ("diiode", "\\mathrm{I_2(s) \\rightarrow I_2(g)}", True),
      ("éthanol", "\\mathrm{C_2H_6O(l) \\rightarrow C_2H_6O(g)}", False), ("diazote", "\\mathrm{N_2(g) \\rightarrow N_2(l)}", False),
      ("soufre", "\\mathrm{S(s) \\rightarrow S(l)}", True)]
_lig = [["espèce", "équation juste"]] + [[e, f"${q}$"] for e, q, _ in A5]
_t, _w, _b = tableau(_lig, [1.75, 3.95], h=0.5, verts={(i + 1, 1) for i, a in enumerate(A5) if a[2]},
                     oranges={(i + 1, 1) for i, a in enumerate(A5) if not a[2]})
FIGURES["a5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("en orange : équations corrigées", "legO"),
                                                        ("même formule des deux côtés", LV)], pas=0.5))
POINTS["a5"] = A5

# ====================================================================== quiz 2
# b1 : la cruche en terre poreuse
_c = ("\\filldraw[fill=otOrange!22,draw=otOrange!70!black,line width=0.8pt] (0.35,0) .. controls (-0.25,0.6) and (-0.2,1.3) .. "
      "(0.5,1.6) -- (0.5,1.9) -- (1.1,1.9) -- (1.1,1.6) .. controls (1.8,1.3) and (1.85,0.6) .. (1.25,0) -- cycle;\n")
for y in (0.45, 0.9, 1.3):
    _c += f"\\filldraw[fill=cyan!25,draw=cyan!50!black,line width=0.4pt] (1.86,{f(y)}) circle (0.07);\n"
    _c += f"\\draw[otMuted,line width=0.5pt] (2.0,{f(y + 0.05)}) .. controls (2.15,{f(y + 0.2)}) and (2.25,{f(y)}) .. (2.4,{f(y + 0.15)});\n"
    _c += fleche(1.15, y, 1.72, y, "flV")
_c += noeud(2.5, 1.45, "eau qui s’évapore", "petit", "west")
_c += noeud(2.5, 0.55, "énergie prélevée\\\\à la cruche", LV, "west")
_c += notes(-0.2, -0.2, [("évaporation : endothermique", LV)])
FIGURES["b1_corrige"] = fig(_c)

# b2 : le bronze dans son moule
_c = "\\filldraw[fill=otInk!22,draw=otInk!70,line width=0.7pt] (0,0) rectangle (2.4,1.4);\n"
_c += "\\filldraw[fill=otOrange!30,draw=otOrange!70!black,line width=0.6pt] (0.45,0.45) rectangle (1.95,1.4);\n"
_c += fleche(0.6, 0.9, 0.1, 0.9, "flV") + fleche(1.8, 0.9, 2.3, 0.9, "flV") + fleche(1.2, 0.55, 1.2, 0.1, "flV")
_c += noeud(1.2, 1.5, "bronze qui se solidifie", "legG", "south")
_c += noeud(2.55, 0.75, "énergie cédée\\\\au moule", LV, "west")
_c += notes(-0.1, -0.2, [("solidification : exothermique", LV)])
FIGURES["b2_corrige"] = fig(_c)

# b3 : fondre 2,0 kg d'aluminium
L_AL = 3.97e5
_Q3 = 2.0 * L_AL
FIGURES["b3_corrige"] = fig(vchaine(["$m = 2{,}0$ kg", f"$Q = 7{{,}}94 \\times 10^{{5}}$ J $= {_Q3 / 1000:.0f}$ kJ"],
                                    ["$\\times\\ 3{,}97 \\times 10^{5}$ J/kg"], larg=4.3))
POINTS["b3"] = {"Q": _Q3}

# b4 : la vapeur du hammam
_m4 = 6.78e6 / L_VAP
FIGURES["b4_corrige"] = fig(vchaine(["$Q = 6{,}78 \\times 10^{6}$ J", f"$m = {_m4:.2f}$ kg".replace(".", "{,}")],
                                    ["$\\div\\ 2{,}26 \\times 10^{6}$ J/kg"], larg=3.6))
POINTS["b4"] = {"m": _m4, "avec_Lfus": 6.78e6 / L_FUS}

# b5 : gallium et glace, 40 g
Q_GA, M_GA = 3.2e3, 0.040
_qg = M_GA * L_FUS
_c = noeud(-0.1, 0.55, "énergie pour fondre $40$ g :", "legG", "west")
for i, (nom, q, rem, tx) in enumerate((("gallium", Q_GA, "otGreen!22", VD), ("glace", _qg, "otInk!10", "otInk"))):
    y = -0.6 * i
    _c += noeud(1.25, y, nom, f"cel,text={tx}", "east")
    _c += f"\\filldraw[fill={rem},draw=otInk!50,line width=0.5pt] (1.35,{f(y - 0.2)}) rectangle ({f(1.35 + q / 1000 * 0.24)},{f(y + 0.2)});\n"
    _c += noeud(1.43 + q / 1000 * 0.24, y, f"${q / 1000:.1f}$ kJ".replace(".", "{,}"), f"cel,text={tx}", "west")
_c += notes(-0.1, -1.0, [("$L = 3{,}2 \\times 10^{3} \\div 0{,}040$", LV), ("$L = 8{,}0 \\times 10^{4}$ J/kg", LV)], pas=0.5)
FIGURES["b5_corrige"] = fig(_c)
POINTS["b5"] = {"L": Q_GA / M_GA, "glace": _qg}

# ====================================================================== quiz 3 : courbe de chauffage de 200 g d'acide éthanoïque
M_AC, L_FUS_AC, L_VAP_AC, T_FUS, T_EB = 0.200, 1.9e5, 4.0e5, 17, 118
_q = [0, 8]
_q += [_q[-1] + M_AC * L_FUS_AC / 1000]       # fin de la fusion
_q += [_q[-1] + 38]                            # liquide de 17 à 118 °C
_q += [_q[-1] + M_AC * L_VAP_AC / 1000]       # fin de l'ébullition
_q += [_q[-1] + 8]
COURBE = list(zip("ABCDEF", _q, [-10, T_FUS, T_FUS, T_EB, T_EB, 135]))
POINTS["courbe"] = COURBE

_AX = ("\\begin{axis}[otWeb, grid=none, axis lines=left, width=6.4cm, height=4.7cm, xmin=0, xmax=190, ymin=-25, ymax=150, "
       "xtick={" + ",".join(f"{q:g}" for _, q, _ in COURBE[1:5]) + "}, ytick={17,118}, scaled x ticks=false, "
       "xlabel={$Q$ (kJ)}, ylabel={$\\theta$ (°C)}, "
       "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
_LETTRES = {"A": (-3, -10, "east"), "B": (8, 22, "south"), "C": (49, 13, "north west"),
            "D": (84, 123, "south"), "E": (168, 113, "north west"), "F": (176, 135, "west")}


def courbe(proj=True, extra=""):
    s = _AX
    if proj:
        for nom, q, t in COURBE[1:5]:
            s += f"\\draw[proj] (axis cs:{q:g},{t}) -- (axis cs:{q:g},-25);\n"
        s += "\\draw[proj] (axis cs:0,17) -- (axis cs:8,17);\n\\draw[proj] (axis cs:0,118) -- (axis cs:84,118);\n"
    coords = " ".join(f"({q:g},{t})" for _, q, t in COURBE)
    s += f"\\addplot[red!70!black,line width=1.2pt] coordinates {{{coords}}};\n"
    for nom, (x, y, a) in _LETTRES.items():
        s += f"\\node[leg,anchor={a}] at (axis cs:{x},{y}) {{{nom}}};\n"
    return s + extra + "\\end{axis}\n"


FIGURES["c_courbe"] = fig(courbe())
_DE = f"\\addplot[{VD},line width=2.2pt] coordinates {{(84,118) (164,118)}};\n"
FIGURES["c1_corrige"] = fig(courbe(extra=_DE + "\\node[legV,anchor=south] at (axis cs:124,122) {ébullition};\n"
                                   "\\node[legG,anchor=north] at (axis cs:27,13) {fusion};\n"))
_c3 = _DE + "\\draw[flVV] (axis cs:84,100) -- (axis cs:164,100);\n\\node[legV,anchor=north] at (axis cs:124,96) {$80$ kJ};\n"
FIGURES["c3_corrige"] = fig(courbe(extra=_c3) + notes(-0.4, -1.15, [("$L_{\\text{vap}} = 8{,}0 \\times 10^{4} \\div 0{,}200$", LV),
                                                                   ("$L_{\\text{vap}} = 4{,}0 \\times 10^{5}$ J/kg", LV)], pas=0.5))
POINTS["c3"] = {"Q": COURBE[4][1] - COURBE[3][1], "L": (COURBE[4][1] - COURBE[3][1]) * 1000 / M_AC}
_c4 = ("\\node[legV,anchor=west] at (axis cs:12,-12) {s};\n\\node[legV,anchor=north] at (axis cs:27,13) {s + l};\n"
       "\\node[legV,anchor=west] at (axis cs:72,60) {l};\n\\node[legV,anchor=north] at (axis cs:124,112) {l + g};\n")
FIGURES["c4_corrige"] = fig(courbe(proj=False, extra=_c4) + notes(-0.4, -1.15, [("s : solide ; l : liquide ; g : gaz", "legG")]))

# c2 : corps pur et mélange
_c = ""
for x0, pts, nom, st in ((0, [(0, 0.2), (0.7, 0.9), (1.7, 0.9), (2.4, 1.6)], "acide pur :\\\\palier net", LV),
                         (3.2, [(0, 0.2), (0.7, 0.9), (1.7, 1.25), (2.4, 1.7)], "vinaigre :\\\\pas de palier", "legO")):
    _c += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=1.8mm]}}] ({f(x0)},0) -- ({f(x0)},2.0);\n"
    _c += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=1.8mm]}}] ({f(x0)},0) -- ({f(x0 + 2.7)},0);\n"
    _c += f"\\node[petit,anchor=east] at ({f(x0 - 0.05)},1.9) {{$\\theta$}};\n\\node[petit,anchor=north] at ({f(x0 + 2.6)},-0.05) {{$Q$}};\n"
    _c += f"\\draw[red!70!black,line width=1.1pt] " + " -- ".join(f"({f(x0 + px + 0.1)},{f(py)})" for px, py in pts) + ";\n"
    _c += noeud(x0 + 1.25, -0.35, nom, st, "north")
_c += f"\\draw[{VD},line width=2.2pt] (0.8,0.9) -- (1.8,0.9);\n"
FIGURES["c2_corrige"] = fig(_c)

# c5 : déroulé du programme des durées
P5 = 250
_rows = [("fusion", L_FUS_AC), ("vaporisation", L_VAP_AC)]
_lig = [["palier", "$L$ (J/kg)", "$Q$ (J)", "$t$ (s)"]]
_lig += [[nom, f"${L / 1e5:.1f} \\times 10^{{5}}$".replace(".", "{,}"), f"${round(M_AC * L):,}$".replace(",", "\\,"),
          f"${round(M_AC * L / P5)}$"] for nom, L in _rows]
_t, _w, _b = tableau(_lig, [2.4, 1.95, 1.3, 0.85], h=0.5, verts={(1, 3), (2, 3)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [(f"${round(M_AC * L_VAP_AC / P5)} \\div {round(M_AC * L_FUS_AC / P5)} = "
                                                         f"{M_AC * L_VAP_AC / P5 / round(M_AC * L_FUS_AC / P5):.1f}$".replace(".", "{,}"), LV),
                                                        ("$P$ plus grande : paliers plus courts", "legG")], pas=0.5))
POINTS["c5"] = {"lignes": [f"{L} {round(M_AC * L)} {round(M_AC * L / P5)}" for _, L in _rows]}

# ====================================================================== épreuve : la neige de culture
_c = "\\filldraw[fill=white,draw=otInk!45,line width=0.6pt] (-0.4,0) -- (5.6,0) -- (5.6,0.12) .. controls (5.0,0.3) and (4.6,0.5) .. (4.2,0.55) .. controls (3.8,0.5) and (3.5,0.3) .. (3.1,0.12) -- (-0.4,0.12) -- cycle;\n"
_c += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] (0.3,0.12) rectangle (0.44,1.6);\n"
_c += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt,rotate around={25:(0.37,1.7)}] (0.0,1.45) rectangle (1.25,1.95);\n"
for a in (14, 24, 34):                          # gouttelettes : trajectoires paraboliques depuis la bouche du canon
    for k in range(10):
        s_ = 0.25 + 0.24 * k + 0.05 * (a % 3)
        _c += (f"\\fill[cyan!55!black] ({f(1.25 + s_ * cos(radians(a)))},"
               f"{f(2.07 + s_ * sin(radians(a)) - 0.12 * s_ * s_)}) circle (0.03);\n")
for x, y in ((3.6, 1.45), (4.1, 1.15), (4.6, 1.4), (3.9, 0.8), (4.45, 0.75), (5.0, 0.95)):
    _c += (f"\\draw[otNavy!70,line width=0.5pt] ({f(x - 0.08)},{f(y)}) -- ({f(x + 0.08)},{f(y)}) "
           f"({f(x - 0.04)},{f(y - 0.07)}) -- ({f(x + 0.04)},{f(y + 0.07)}) ({f(x - 0.04)},{f(y + 0.07)}) -- ({f(x + 0.04)},{f(y - 0.07)});\n")
_c += noeud(2.5, 2.95, "gouttelettes d’eau à $0$ °C", "petit", "south")
_c += noeud(0.37, -0.08, "enneigeur", "petit", "north")
_c += noeud(4.3, -0.08, "neige de culture", "petit", "north")
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"debit": 6.0, "L": L_FUS}

# x1 : la neige, un solide
FIGURES["x1_corrige"] = fig(recipient(0, "solide") + notes(2.15, 1.5, [("cristal de neige :", LV), ("molécules", LV),
                                                                       ("rapprochées", LV), ("et ordonnées", LV)], pas=0.45))

# x2 : solidification ou condensation
_c = ""
for y, a, b, nom, st, fl, leg in ((0, "liquide", "solide", "solidification", "cel", "flV", ("enneigeur : gouttelettes → neige", LV)),
                                  (-1.45, "gaz", "solide", "condensation", "cel", "flG", ("nuages : vapeur → neige naturelle", "legG"))):
    _c += boite(0.75, y, a, w=1.5) + boite(5.05, y, b, w=1.5) + fleche(1.6, y, 4.2, y, fl)
    _c += noeud(2.9, y + 0.1, nom, LV if fl == "flV" else "legG", "south")
    _c += noeud(2.9, y - 0.35, leg[0], f"petit,text={'otGreenDark' if leg[1] == LV else 'otMuted'}", "north")
FIGURES["x2_corrige"] = fig(_c)

# x3 : l'équation
_c = noeud(0, 0, "$\\mathrm{H_2O(l) \\rightarrow H_2O(s)}$", "grand", "center")
_c += notes(-2.0, -0.45, [("$(l)$ : état initial, liquide", LV), ("$(s)$ : état final, solide", LV),
                          ("même formule : transformation physique", "legG")], pas=0.5)
FIGURES["x3_corrige"] = fig(_c)

# x4 : la gouttelette cède de l'énergie
_c = "\\filldraw[fill=cyan!12,draw=cyan!50!black,line width=0.7pt] (0,0) circle (0.35);\n"
for a in (0, 90, 180, 270):
    _c += fleche(0.45 * cos(radians(a)), 0.45 * sin(radians(a)), 1.0 * cos(radians(a)), 1.0 * sin(radians(a)), "flV")
_c += noeud(1.15, 0, "énergie cédée\\\\à l’air froid", LV, "west")
_c += noeud(-1.15, 0, "gouttelette\\\\qui gèle", "legG", "east")
_c += notes(-2.3, -1.25, [("solidification : exothermique", LV)])
FIGURES["x4_corrige"] = fig(_c)

# x5 : énergie cédée en une seconde
_Q5 = 6.0 * L_FUS
FIGURES["x5_corrige"] = fig(vchaine(["$m = 6{,}0$ kg", f"$Q = {_Q5 / 1e6:.1f} \\times 10^{{6}}$ J $= {_Q5 / 1e6:.1f}$ MJ".replace(".", "{,}")],
                                    ["$\\times\\ 3{,}34 \\times 10^{5}$ J/kg"], larg=4.4))
POINTS["x5"] = {"Q": _Q5}

# x6 : refroidissement d'une gouttelette
REFROID = [(0, 4), (2, 0), (8, 0), (10, -8)]
_AX6 = ("\\begin{axis}[otWeb, grid=none, axis lines=left, width=6.2cm, height=4.4cm, xmin=0, xmax=11, ymin=-10, ymax=6, "
        "xtick={0,2,...,10}, ytick={-8,-4,0,4}, xlabel={$t$ (s)}, ylabel={$\\theta$ (°C)}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
_co = " ".join(f"({t},{T})" for t, T in REFROID)
FIGURES["x6_enonce"] = fig(_AX6 + f"\\addplot[blue!65!black,line width=1.2pt] coordinates {{{_co}}};\n\\end{{axis}}\n")
_x6 = (f"\\addplot[blue!65!black,line width=1.2pt] coordinates {{{_co}}};\n\\addplot[{VD},line width=2.2pt] coordinates {{(2,0) (8,0)}};\n"
       "\\node[legV,anchor=south] at (axis cs:5,0.5) {liquide + glace};\n\\node[legG,anchor=west] at (axis cs:1.3,3.4) {eau liquide};\n"
       "\\node[legG,anchor=east] at (axis cs:8.7,-5) {glace};\n")
FIGURES["x6_corrige"] = fig(_AX6 + _x6 + "\\end{axis}\n" + notes(-0.4, -1.1, [("palier à $0$ °C : solidification", LV)]))
POINTS["x6"] = REFROID

# x7 : l'air se radoucit
_m7 = 1.5e6 / L_FUS
FIGURES["x7_corrige"] = fig(vchaine(["$Q = 1{,}5 \\times 10^{6}$ J", f"$m = {_m7:.1f}$ kg".replace(".", "{,}")],
                                    ["$\\div\\ 3{,}34 \\times 10^{5}$ J/kg"], larg=3.6)
                            + notes(-1.8, -1.65, [(f"${_m7:.1f}$ kg $< 6{{,}}0$ kg : réduire le débit".replace(".", "{,}"), "legO")]))
POINTS["x7"] = {"m": _m7}

# x8 : déroulé du programme
_rows = []
for h in (1, 2, 8):
    m = 6.0 * 3600 * h
    _rows.append((h, m, round(m * L_FUS / 1e6)))
_lig = [["\\texttt{h}", "\\texttt{m} (kg)", "\\texttt{MJ}", "affichage"]]
_lig += [[f"${h}$", f"${m:,.0f}$".replace(",", "\\,"), f"${mj:,}$".replace(",", "\\,"), f"\\texttt{{{h} {m / 1000} {mj}}}"] for h, m, mj in _rows]
_t, _w, _b = tableau(_lig, [0.7, 1.5, 1.3, 2.75], h=0.5, verts={(i, 3) for i in range(1, 4)})
FIGURES["x8_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("\\texttt{m / 1000} : des kilogrammes aux tonnes", "legG"),
                                                        ("énergie cédée par l’eau qui gèle", LV)], pas=0.5))
POINTS["x8"] = {"lignes": [f"{h} {m / 1000} {mj}" for h, m, mj in _rows]}
