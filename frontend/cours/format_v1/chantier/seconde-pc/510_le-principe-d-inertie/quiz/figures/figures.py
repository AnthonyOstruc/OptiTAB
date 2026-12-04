# -*- coding: utf-8 -*-
r"""Figures du quiz « Le principe d’inertie » (physique-chimie Seconde, notion 510).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : système modélisé par un point G d'où partent toutes les
forces ; longueur = norme / échelle (échelle écrite sur le schéma) ; une couleur par force (poids rouge, support bleu,
frottements orange, force motrice, poussée ou action des hélices sarcelle, somme violette) ; vecteurs vitesse gris,
Δv cyan, v_i reporté en pointillés ; positions calculées par les lois du mouvement. Énoncés sans force et sans vert ;
corrigés avec le vert ; largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from math import atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig510_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, sol, construction = _cours.fr, _cours.sol, _cours.construction

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flN/.style={otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}},
  copieT/.style={teal!70!black,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  copieO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  copieR/.style={red!75!black,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  copieS/.style={violet!75!black,line width=1.0pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  vitV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = "legV"
G_T = 9.8


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def chaine(items, larg, dy=1.0, hs=None):
    """Boîtes empilées reliées par des flèches vertes ; la dernière en vert."""
    hs = hs or [0.55] * len(items)
    s = ""
    for k, t in enumerate(items):
        s += bvert(larg / 2, -dy * k, t, larg, hs[k]) if k == len(items) - 1 else boite(larg / 2, -dy * k, t, w=larg, h=hs[k])
    for k in range(len(items) - 1):
        s += f"\\draw[flV] ({f(larg / 2)},{f(-dy * k - hs[k] / 2 - 0.05)}) -- ({f(larg / 2)},{f(-dy * (k + 1) + hs[k + 1] / 2 + 0.05)});\n"
    return s


def pt(x, y, col="otInk"):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle (0.05);\n"


def vec(x, y, dx, dy, style):
    return f"\\draw[{style}] ({f(x)},{f(y)}) -- ({f(x + dx)},{f(y + dy)});\n"


def force(x, y, dx, dy, style):
    """Flèche de force depuis le point d'application (x, y)."""
    return pt(x, y) + vec(x, y, dx, dy, style)


def angle_droit(x, y, ux, uy, vx, vy, a=0.2):
    return (f"\\draw[otInk!55,line width=0.45pt] ({f(x + a * ux)},{f(y + a * uy)}) -- ({f(x + a * ux + a * vx)},{f(y + a * uy + a * vy)}) "
            f"-- ({f(x + a * vx)},{f(y + a * vy)});\n")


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
                st = f"cel,text={VD}"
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


# ====================================================================== épreuve : le drone et le colis
M_TOT, M_COLIS, F_AIR, V_DR, DT_X = 4.0, 1.5, 12.0, 8.0, 0.20
M_DRONE = M_TOT - M_COLIS
P_TOT, P_DRONE = M_TOT * G_T, M_DRONE * G_T
S_PF = sqrt(P_TOT ** 2 + F_AIR ** 2)                       # ‖P + f‖ = ‖F‖ avant le largage
SOMME_APRES = P_TOT - P_DRONE                                # somme verticale, vers le haut, après le largage
K_POS = 1.5                                                  # m par cm (chronophotographie)
T_X = [DT_X * i for i in range(5)]
POS_X = [(V_DR * t, 20.0 - 0.5 * G_T * t * t) for t in T_X]
TAB_X = [(round(x, 1), round(y, 2)) for x, y in POS_X]       # valeurs du tableau du contexte
V_TAB = [((TAB_X[i + 1][0] - TAB_X[i][0]) / DT_X, (TAB_X[i + 1][1] - TAB_X[i][1]) / DT_X) for i in range(4)]


def drone(x, y, k=1.0, colis=True):
    """Corps centré en (x, y) ; colis suspendu sous le corps (centre en (x, y − 0.3 k))."""
    s = (f"\\draw[otInk!70,line width=0.8pt] ({f(x - 0.42 * k)},{f(y + 0.13 * k)}) -- ({f(x - 0.2 * k)},{f(y)}) "
         f"({f(x + 0.42 * k)},{f(y + 0.13 * k)}) -- ({f(x + 0.2 * k)},{f(y)});\n")
    for sx in (-1, 1):
        s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.5pt] ({f(x + sx * 0.42 * k)},{f(y + 0.16 * k)}) ellipse ({f(0.2 * k)} and {f(0.04 * k)});\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otInk!80,line width=0.6pt,rounded corners=1pt] ({f(x - 0.22 * k)},{f(y - 0.07 * k)}) rectangle ({f(x + 0.22 * k)},{f(y + 0.07 * k)});\n"
    if colis:
        s += colis_(x, y - 0.3 * k, k)
    return s


def colis_(x, y, k=1.0):
    return f"\\filldraw[fill=brown!45,draw=otInk!75,line width=0.5pt] ({f(x - 0.12 * k)},{f(y - 0.11 * k)}) rectangle ({f(x + 0.12 * k)},{f(y + 0.11 * k)});\n"


def chrono_colis(drones=False):
    P_ = [(x / K_POS, (y - 20.0) / K_POS) for x, y in POS_X]
    s = "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({f(x)},{f(y)})" for x, y in P_) + "};\n"
    for i, (x, y) in enumerate(P_):
        if i or drones:
            s += colis_(x, y, 0.75)
        s += pt(x, y)
    yd = 0.45
    if drones:
        for i, (x, y) in enumerate(P_):
            s += drone(x, yd, 0.8, colis=False)
            if i:
                s += f"\\draw[rappel] ({f(x)},{f(yd - 0.1)}) -- ({f(x)},{f(y + 0.12)});\n"
    else:
        s += drone(0, yd, 1.0, colis=False) + colis_(0, 0, 1.0)
        s += f"\\draw[otNavy!50,line width=0.5pt,dash pattern=on 2pt off 2pt] (0.55,{f(yd)}) -- (3.3,{f(yd)});\n"
        s += f"\\draw[flN] (3.3,{f(yd)}) -- (4.3,{f(yd)});\n" + noeud(3.8, yd + 0.08, "$8{,}0$ m/s", "legN", "south")
    noms = ["M$_{%d}$" % i for i in range(5)]
    s += noeud(-0.2, 0, noms[0], "leg", "east")
    for i in range(1, 5):
        x, y = P_[i]
        s += noeud(x - 0.14, y - 0.06, noms[i], "leg", "north east")
    return s, P_


_s, _P = chrono_colis()
_c = _s + noeud(-0.6, -2.55, "échelle : $1$ cm pour $1{,}5$ m (le sol est $20$ m plus bas)", "legG", "north west")
FIGURES["ex_enonce"] = fig(_c)
POINTS["ex"] = {"pos": POS_X, "tab": TAB_X, "v": V_TAB}

# x1 : vol rectiligne uniforme
_c = ""
for _i in range(4):
    _c += drone(1.3 * _i, 0, 0.8, colis=True)
_c += f"\\draw[otNavy!45,line width=0.5pt,dash pattern=on 2pt off 2pt] (-0.4,-0.62) -- (4.4,-0.62);\n"
for _i in range(3):
    _c += f"\\draw[otInk!60,line width=0.5pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(1.3 * _i)},-0.85) -- ({f(1.3 * _i + 1.3)},-0.85);\n"
    _c += noeud(1.3 * _i + 0.65, -0.9, "$1{,}6$ m", "legG", "north")
_c += notes(-0.4, -1.4, [("toutes les $0{,}20$ s : même distance,", LV), ("en ligne droite : rectiligne uniforme", LV),
                         ("$\\Rightarrow$ les forces se compensent", LV)])
FIGURES["x1_corrige"] = fig(_c)

# x2 : le drone modélisé par le point G (1 cm pour 25 N)
ECH_X2 = 25.0
_c = drone(0.2, 0.5, 1.1)
_c += "\\draw[flN] (1.2,0.35) -- (2.0,0.35);\n" + noeud(1.6, 0.43, "modèle", "legN", "south")
_c += force(3.4, 0.35, 0, -P_TOT / ECH_X2, "fP") + vec(3.4, 0.35, -F_AIR / ECH_X2, 0, "fF")
_c += noeud(3.5, 0.35 - P_TOT / ECH_X2 + 0.25, "$\\vec{P}$", "legR", "west") + noeud(3.4 - F_AIR / ECH_X2 / 2, 0.42, "$\\vec{f}$", "legO", "south")
_c += noeud(3.5, 0.42, "G ($4{,}0$ kg)", "leg", "south west")
_c += notes(-0.3, -1.85, [("toute la masse en G ; toutes les forces", LV), ("partent de G (celle des hélices aussi)", LV),
                          ("$1$ cm pour $25$ N", "legG")])
FIGURES["x2_corrige"] = fig(_c)
POINTS["x2"] = {"P": P_TOT / ECH_X2, "f": F_AIR / ECH_X2}

# x3 : P + f bout à bout (1 cm pour 10 N)
ECH_X3 = 10.0
_LP, _Lf = P_TOT / ECH_X3, F_AIR / ECH_X3
_c = force(0, 0, 0, -_LP, "fP") + vec(0, 0, -_Lf, 0, "fF")
_c += vec(0, -_LP, -_Lf, 0, "copieO") + vec(0, 0, -_Lf, -_LP, "fS") + angle_droit(0, -_LP, 0, 1, -1, 0)
_c += noeud(0.1, 0, "G", "leg", "west") + noeud(-_Lf / 2, 0.08, "$\\vec{f}$ : $12$ N", "legO", "south")
_c += noeud(0.1, -_LP / 2, "$\\vec{P}$ : $39{,}2$ N", "legR", "west") + noeud(-_Lf / 2, -_LP - 0.1, "$\\vec{f}$ reporté", "legO", "north")
_c += noeud(-_Lf / 2 - 0.12, -_LP / 2, "$\\vec{P} + \\vec{f}$", "legP", "east")
_c += notes(-2.6, -4.6, [("$\\sqrt{39{,}2^2 + 12^2} \\approx 41$ N", LV), ("flèche de $4{,}1$ cm ($1$ cm pour $10$ N)", "legG")])
FIGURES["x3_corrige"] = fig(_c)
POINTS["x3"] = {"P": _LP, "f": _Lf, "somme": sqrt(_LP ** 2 + _Lf ** 2), "N": S_PF}

# x4 : F = −(P + f) (1 cm pour 25 N)
ECH_X4 = 25.0
_LP, _Lf = P_TOT / ECH_X4, F_AIR / ECH_X4
_c = force(0, 0, 0, -_LP, "fP") + vec(0, 0, -_Lf, 0, "fF") + vec(0, 0, -_Lf, -_LP, "copieS") + vec(0, 0, _Lf, _LP, "fM")
_c += noeud(0.1, -0.05, "G", "leg", "north west") + noeud(-_Lf - 0.08, 0, "$\\vec{f}$", "legO", "east")
_c += noeud(0.1, -_LP + 0.2, "$\\vec{P}$", "legR", "west") + noeud(-_Lf / 2 - 0.1, -_LP / 2 - 0.2, "$\\vec{P} + \\vec{f}$", "legP", "east")
_c += noeud(_Lf / 2 + 0.12, _LP / 2, "$\\vec{F}$ (hélices) : $41$ N", "legM", "west")
_c += notes(-1.8, -2.35, [("$\\vec{F} = -(\\vec{P} + \\vec{f})$ : vers le haut", LV), ("et vers l'avant ; $1$ cm pour $25$ N", LV)])
FIGURES["x4_corrige"] = fig(_c)
POINTS["x4"] = {"F": (_Lf, _LP), "angle": degrees(atan2(_Lf, _LP))}

# x5 : construction de Δv en M2 (1 cm pour 2,5 m/s)
K_V5 = 2.5
_c = construction(0, 0, V_TAB[1], V_TAB[2], K_V5, "M$_2$", "$\\vec{v}_1$", "$\\vec{v}_2$")
_c += notes(-0.6, -2.4, [("$\\vec{v}_1\\,(8{,}0 \\,;\\, -2{,}9)$ ; $\\vec{v}_2\\,(8{,}0 \\,;\\, -4{,}9)$", "leg"),
                         ("$\\Delta\\vec{v}\\,(0 \\,;\\, -2{,}0)$ : vertical, vers le bas", LV), ("$1$ cm pour $2{,}5$ m/s", "legG")])
FIGURES["x5_corrige"] = fig(_c)
POINTS["x5"] = {"v1": V_TAB[1], "v2": V_TAB[2], "dv": (V_TAB[2][0] - V_TAB[1][0], V_TAB[2][1] - V_TAB[1][1]),
                "L_dv": abs(V_TAB[2][1] - V_TAB[1][1]) / K_V5}

# x6 : le colis reste sous le drone
_s, _P = chrono_colis(drones=True)
_c = _s + notes(-0.6, -2.5, [("drone et colis avancent de $1{,}6$ m", LV), ("toutes les $0{,}20$ s : le colis reste", LV),
                              ("sous le drone ; $\\Delta v \\approx g\\,\\Delta t \\approx 1{,}96$ m/s", LV), ("$1$ cm pour $1{,}5$ m", "legG")])
FIGURES["x6_corrige"] = fig(_c)
POINTS["x6"] = [x for x, _ in _P]

# x7 : le drone allégé (1 cm pour 10 N)
ECH_X7 = 10.0
_FX, _FY = F_AIR / ECH_X7, P_TOT / ECH_X7
_LP7, _LS = P_DRONE / ECH_X7, SOMME_APRES / ECH_X7
_c = force(0, 0, _FX, _FY, "fM") + vec(0, 0, -_FX, 0, "fF") + vec(0, 0, 0, -_LP7, "fP") + vec(-0.0, 0, 0, _LS, "fS")
_c += noeud(_FX / 2 + 0.12, _FY / 2, "$\\vec{F}$ : $41$ N", "legM", "west") + noeud(-_FX - 0.08, 0, "$\\vec{f}$", "legO", "east")
_c += noeud(0.1, -_LP7 + 0.25, "$\\vec{P'}$ : $24{,}5$ N", "legR", "west") + noeud(-0.1, _LS / 2 + 0.15, "$\\sum\\vec{F}$", "legP", "east")
_c += noeud(0.12, -0.08, "G", "leg", "north west")
_c += notes(-1.6, -2.8, [("$\\vec{F} + \\vec{f}$ : $39{,}2$ N vers le haut", "leg"), ("$\\sum F = 39{,}2 - 24{,}5 = 14{,}7$ N, vers le haut", LV),
                         ("$\\Delta v \\approx 14{,}7 \\times 0{,}10 \\div 2{,}5 \\approx 0{,}59$ m/s", LV), ("$1$ cm pour $10$ N", "legG")])
FIGURES["x7_corrige"] = fig(_c)
POINTS["x7"] = {"F": (_FX, _FY), "P": _LP7, "somme": _LS, "N": SOMME_APRES, "dv": SOMME_APRES * 0.10 / M_DRONE}

# x8 : le programme
_vy = [TAB_X[i + 1][1] - TAB_X[i][1] for i in range(4)]
_lignes = [["$i$", "\\texttt{v1}", "\\texttt{v2}", "affiché"]]
for _i in range(3):
    _lignes.append([f"${_i}$", f"${fr(_vy[_i] / DT_X)}$", f"${fr(_vy[_i + 1] / DT_X)}$", f"\\texttt{{{round(_vy[_i + 1] / DT_X - _vy[_i] / DT_X, 1)}}}"])
_t, _w, _b = tableau(_lignes, [0.8, 1.5, 1.5, 1.6], verts=((1, 3), (2, 3), (3, 3)))
_t += notes(0, _b - 0.15, [("proches de $-g\\,\\Delta t = -1{,}96$ m/s", LV), ("en $x$ : $8{,}0$ m/s constant, variations nulles", LV)])
FIGURES["x8_corrige"] = fig(_t)
POINTS["x8"] = [round(_vy[i + 1] / DT_X - _vy[i] / DT_X, 1) for i in range(3)]


# ====================================================================== quiz 1
# a1 : ballon de rugby
def ballon(x, y, ang, rx=0.34, ry=0.2):
    return (f"\\filldraw[fill=brown!55,draw=otInk!80,line width=0.6pt,rotate around={{{ang}:({f(x)},{f(y)})}}] ({f(x)},{f(y)}) ellipse ({rx} and {ry});\n"
            f"\\draw[white,line width=0.6pt,rotate around={{{ang}:({f(x)},{f(y)})}}] ({f(x - 0.12)},{f(y)}) -- ({f(x + 0.12)},{f(y)});\n")


def traj_a1(x):
    return 1.6 * (1 - ((x - 2.6) / 2.6) ** 2)


_tr = "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({f(0.2 * i)},{f(traj_a1(0.2 * i))})" for i in range(27)) + "};\n"
_c = _tr + ballon(1.3, traj_a1(1.3), 35) + sol(-0.2, 5.6, 0, False)
_c += f"\\draw[otNavy,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(1.3 + 0.48)},{f(traj_a1(1.3))}) arc[start angle=0,end angle=150,radius=0.48];\n"
_c += noeud(1.3, traj_a1(1.3) + 0.55, "il tourne sur lui-même", "legN", "south")
_c += noeud(2.6, 0.12, "trajectoire", "legG", "south")
FIGURES["a1_enonce"] = fig(_c)
_c = _tr + sol(-0.2, 5.6, 0, False)
for _x, _a in ((0.7, 20), (1.9, 95), (3.1, 170), (4.3, 245)):
    _c += ballon(_x, traj_a1(_x), _a) + pt(_x, traj_a1(_x), "otInk")
_c += noeud(3.1, traj_a1(3.1) + 0.25, "G", "leg", "south")
_c += notes(-0.2, -0.2, [("G, qui porte toute la masse, suit la", LV), ("trajectoire ; la rotation n'est plus décrite", LV)])
FIGURES["a1_corrige"] = fig(_c)

# a2 : 35 N et 15 N opposées (1 cm pour 10 N)
_c = force(0, 0, 3.5, 0, "fF") + vec(3.5, 0.3, -1.5, 0, "copieT") + f"\\draw[rappel] (3.5,0) -- (3.5,0.3);\n"
_c += force(0, -0.7, 2.0, 0, "fS")
_c += noeud(1.75, -0.08, "$35$ N", "legO", "north") + noeud(2.75, 0.38, "$15$ N reportée", "legM", "south")
_c += noeud(2.1, -0.7, "somme : $20$ N", "legP", "west")
_c += notes(0, -1.15, [("$35 - 15 = 20$ N, dans le sens", LV), ("de la force de $35$ N", LV), ("$1$ cm pour $10$ N", "legG")])
FIGURES["a2_corrige"] = fig(_c)
POINTS["a2"] = 2.0

# a3 : bouée poussée par le vent et le courant (1 cm pour 40 N)
F1_3, F2_3, ECH_3 = 120.0, 50.0, 40.0


def bouee(x, y):
    return (f"\\filldraw[fill=red!60,draw=otInk!80,line width=0.6pt] ({f(x)},{f(y)}) circle (0.26);\n"
            f"\\filldraw[fill=white,draw=otInk!60,line width=0.4pt] ({f(x)},{f(y)}) circle (0.11);\n")


def rose(x, y):
    return (f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(x)},{f(y)}) -- ({f(x)},{f(y + 0.5)});\n"
            f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(x)},{f(y)}) -- ({f(x + 0.5)},{f(y)});\n"
            + noeud(x, y + 0.52, "N", "legG", "south") + noeud(x + 0.52, y, "E", "legG", "west"))


_c = "\\fill[otSky!40] (-0.9,-1.0) rectangle (4.6,2.4);\n" + bouee(0.9, 0.5) + noeud(0.9, 0.16, "bouée", "leg", "north")
for _y in (1.75, 2.05):
    _c += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (-0.6,{_y}) -- (0.8,{_y});\n"
_c += noeud(0.9, 1.9, "vent", "legG", "west")
for _x in (2.4, 2.75):
    _c += f"\\draw[otMuted,line width=0.7pt,-{{Stealth[length=1.8mm]}}] ({_x},-0.85) -- ({_x},0.45);\n"
_c += noeud(2.575, 0.5, "courant", "legG", "south") + rose(3.6, 1.5)
FIGURES["a3_enonce"] = fig(_c)
_a, _b = F1_3 / ECH_3, F2_3 / ECH_3
_c = force(0, 0, _a, 0, "fF") + vec(0, 0, 0, _b, "fM") + vec(_a, 0, 0, _b, "copieT") + vec(0, 0, _a, _b, "fS")
_c += angle_droit(0, 0, 1, 0, 0, 1) + noeud(-0.1, -0.05, "G", "leg", "north east")
_c += noeud(_a / 2, -0.08, "$\\vec{F}_1$ (vent) : $120$ N", "legO", "north") + noeud(-0.1, _b * 0.6, "$\\vec{F}_2$ : $50$ N", "legM", "east")
_c += noeud(_a + 0.1, _b / 2, "$\\vec{F}_2$ reportée", "legM", "west") + noeud(_a / 2 - 0.2, _b / 2 + 0.2, "$130$ N", "legP", "south east")
_c += notes(-1.0, -0.6, [("$\\sqrt{120^2 + 50^2} = 130$ N", LV), ("flèche de $3{,}25$ cm ($1$ cm pour $40$ N)", "legG")])
FIGURES["a3_corrige"] = fig(_c)
POINTS["a3"] = {"F1": _a, "F2": _b, "somme": sqrt(_a ** 2 + _b ** 2)}

# a4 : tableau des sommes
_t, _w, _b = tableau([["les deux forces", "leur somme"], ["$12$ N et $9$ N,\\\\même sens", "$12 + 9 = 21$ N"],
                      ["$12$ N et $9$ N,\\\\sens opposés", "$12 - 9 = 3$ N"], ["$12$ N et $12$ N,\\\\sens opposés", "$\\vec{0}$ : compensées"],
                      ["$11$ N et $60$ N,\\\\perpendiculaires", "$\\sqrt{11^2 + 60^2}$\\\\$= 61$ N"]], [3.2, 3.2], h=0.8,
                     verts=((1, 1), (2, 1), (3, 1), (4, 1)))
FIGURES["a4_corrige"] = fig(_t)

# a5 : sac de ciment (1 cm pour 100 N)
M_SAC, ECH_SAC = 25.0, 100.0
_c = sol(-0.3, 3.2, 0)
for _x in (0.0, 1.05, 2.1):
    _c += f"\\filldraw[fill=brown!40,draw=otInk!70,line width=0.5pt] ({f(_x)},0) rectangle ({f(_x + 0.3)},0.18);\n"
_c += "\\filldraw[fill=brown!30,draw=otInk!70,line width=0.5pt] (-0.1,0.18) rectangle (2.5,0.3);\n"
_c += "\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.6pt,rounded corners=6pt] (0.15,0.3) rectangle (2.25,1.15);\n"
_c += noeud(1.2, 0.72, "ciment", "legG") + noeud(2.6, 0.2, "palette", "leg", "west")
FIGURES["a5_enonce"] = fig(_c)
_L = M_SAC * G_T / ECH_SAC
_c = force(0, 0, 0, -_L, "fP") + vec(0, 0, 0, _L, "fR")
_c += noeud(0.1, -_L + 0.25, "$\\vec{P}$ : $245$ N", "legR", "west") + noeud(0.1, _L - 0.25, "$\\vec{R}$ : $245$ N", "legB", "west")
_c += noeud(-0.12, 0, "sac (point G)", "leg", "east")
_c += notes(1.4, 0.6, [("$\\vec{P} + \\vec{R} = \\vec{0}$", LV), ("même système :", LV), ("elles se compensent", LV), ("$1$ cm pour $100$ N", "legG")])
FIGURES["a5_corrige"] = fig(_c)
POINTS["a5"] = _L

# ====================================================================== quiz 2
# b1 : glaçon sur un plan lisse
_c = "\\draw[otInk!75,line width=0.8pt] (-0.2,0) -- (5.4,0);\n"
_c += "\\filldraw[fill=cyan!12,draw=cyan!45!black,line width=0.6pt,rounded corners=1.5pt] (0.2,0) rectangle (0.6,0.4);\n"
_c += "\\draw[flN] (0.8,0.2) -- (1.9,0.2);\n" + noeud(1.35, 0.28, "lancé", "legN", "south")
_c += noeud(5.4, -0.08, "plan horizontal lisse", "legG", "north east")
FIGURES["b1_enonce"] = fig(_c)
X_B1 = [0.4, 1.6, 2.8, 4.0, 5.2]
_c = "\\draw[otInk!75,line width=0.8pt] (-0.2,0) -- (5.6,0);\n"
for _i, _x in enumerate(X_B1):
    _c += f"\\filldraw[fill=cyan!12,draw=cyan!45!black,line width=0.5pt,rounded corners=1.5pt] ({f(_x - 0.2)},0) rectangle ({f(_x + 0.2)},0.4);\n" + pt(_x, 0.2)
for _i in range(4):
    _c += f"\\draw[otInk!60,line width=0.5pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(X_B1[_i])},-0.2) -- ({f(X_B1[_i + 1])},-0.2);\n"
_c += noeud(2.8, -0.3, "écarts égaux, en ligne droite", "legG", "north")
_c += force(0.9, -1.7, 0, 0.7, "fR") + vec(0.9, -1.7, 0, -0.7, "fP")
_c += noeud(1.0, -1.15, "$\\vec{R}$", "legB", "west") + noeud(1.0, -2.25, "$\\vec{P}$", "legR", "west") + noeud(0.78, -1.7, "G", "leg", "east")
_c += notes(1.6, -1.05, [("modèle du point : $\\vec{P} + \\vec{R} = \\vec{0}$", LV), ("$\\Rightarrow$ mouvement rectiligne", LV), ("uniforme", LV)])
FIGURES["b1_corrige"] = fig(_c)

# b2 : cycliste (point G)
_c = force(0, 0, 0, -1.4, "fP") + vec(0, 0, 0, 1.4, "fR") + vec(0, 0, 1.0, 0, "fM") + vec(0, 0, -1.0, 0, "fF")
_c += noeud(0.1, -1.15, "$\\vec{P}$", "legR", "west") + noeud(0.1, 1.15, "$\\vec{R}$", "legB", "west")
_c += noeud(1.05, 0, "$\\vec{F}$ motrice", "legM", "west") + noeud(-1.05, 0, "$\\vec{f}$", "legO", "east")
_c += noeud(-0.08, -0.08, "G", "leg", "north east")
_c += notes(-1.4, -1.8, [("$P = R$ et $F = f$ : $\\sum\\vec{F} = \\vec{0}$", LV), ("mouvement rectiligne uniforme", LV)])
FIGURES["b2_corrige"] = fig(_c)

# b3 : montgolfière (1 cm pour 1 500 N)
M_MG, F_MG, ECH_MG = 600.0, 360.0, 1500.0
_c = "\\filldraw[fill=otOrange!35,draw=otInk!75,line width=0.6pt] (1.0,2.05) circle (0.8);\n"
_c += "\\filldraw[fill=otOrange!35,draw=otInk!75,line width=0.6pt] (0.36,1.57) -- (0.78,1.0) -- (1.22,1.0) -- (1.64,1.57);\n"
_c += "\\draw[otInk!60,line width=0.5pt] (0.8,1.0) -- (0.82,0.62) (1.2,1.0) -- (1.18,0.62);\n"
_c += "\\filldraw[fill=brown!45,draw=otInk!75,line width=0.6pt] (0.78,0.3) rectangle (1.22,0.62);\n"
_c += "\\draw[flN] (2.3,0.7) -- (2.3,2.1);\n" + noeud(2.42, 1.4, "monte à vitesse\\\\constante", "legN", "west")
FIGURES["b3_enonce"] = fig(_c)
_P3 = M_MG * G_T
_c = noeud(0, 0.15, "vers le haut : poussée de l'air", "leg", "south west")
_c += f"\\filldraw[fill=teal!45,draw=teal!70!black,line width=0.5pt] (0,-0.1) rectangle ({f((_P3 + F_MG) / ECH_MG)},0.1);\n"
_c += noeud((_P3 + F_MG) / ECH_MG + 0.1, 0, "$6\\,240$ N", LV, "west")
_c += noeud(0, -0.85, "vers le bas : poids + frottement", "leg", "south west")
_c += f"\\filldraw[fill=red!45,draw=red!70!black,line width=0.5pt] (0,-1.2) rectangle ({f(_P3 / ECH_MG)},-1.0);\n"
_c += f"\\filldraw[fill=otOrange!60,draw=otOrange!85!black,line width=0.5pt] ({f(_P3 / ECH_MG)},-1.2) rectangle ({f((_P3 + F_MG) / ECH_MG)},-1.0);\n"
_c += noeud((_P3 + F_MG) / ECH_MG + 0.1, -1.1, "$5\\,880 + 360$", "leg", "west")
_c += notes(0, -1.5, [("même longueur : les forces se compensent", LV), ("$1$ cm pour $1\\,500$ N", "legG")])
FIGURES["b3_corrige"] = fig(_c)
POINTS["b3"] = {"haut": (_P3 + F_MG) / ECH_MG, "P": _P3 / ECH_MG, "f": F_MG / ECH_MG}

# b4 : satellite en orbite circulaire
R_T4, R_O4 = 0.7, 1.9
ANG4 = [90, 45, 0, -45, -90]


def orbite(cor=False):
    s = "\\filldraw[fill=otSky!80,draw=otNavy!60,line width=0.6pt] (0,0) circle (0.7);\n" + noeud(0, 0, "Terre", "legN")
    s += f"\\draw[traj] (0,0) circle ({R_O4});\n"
    for a in ANG4:
        x, y = R_O4 * cos(radians(a)), R_O4 * sin(radians(a))
        s += f"\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.5pt] ({f(x - 0.09)},{f(y - 0.09)}) rectangle ({f(x + 0.09)},{f(y + 0.09)});\n"
    s += noeud(0, R_O4 + 0.15, "satellite", "leg", "south")
    if not cor:
        s += f"\\draw[flN] ({f(R_O4 * cos(radians(150)))},{f(R_O4 * sin(radians(150)))}) arc[start angle=150,end angle=115,radius={R_O4}];\n"
        s += noeud(2.25, 0, "positions à\\\\intervalles\\\\égaux", "legG", "west")
    else:
        for a in (45, -45):
            x, y = R_O4 * cos(radians(a)), R_O4 * sin(radians(a))
            tx, ty = sin(radians(a)), -cos(radians(a))
            s += vec(x, y, 0.9 * tx, 0.9 * ty, "vit")
        x, y = R_O4 * cos(radians(45)), R_O4 * sin(radians(45))
        s += noeud(x + 0.6, y - 0.05, "$\\vec{v}$", "leg", "north west")
        x, y = R_O4, 0
        s += force(x, y, -0.8, 0, "fP") + noeud(x - 0.4, 0.08, "$\\vec{F}$", "legR", "south")
        s += notes(-1.9, -2.15, [("$\\vec{v}$ change de direction : forces non", LV), ("compensées ; seule l'attraction $\\vec{F}$", LV),
                                 ("de la Terre agit, vers son centre", LV)])
    return s


FIGURES["b4_enonce"] = fig(orbite())
FIGURES["b4_corrige"] = fig(orbite(True))

# b5 : trois mobiles A, B, C (positions toutes les 0,20 s, vue de dessus)
XA5 = [0.0, 0.9, 1.8, 2.7, 3.6]
XB5 = [0.0, 0.4, 1.1, 2.1, 3.4]
C5C, C5R = (1.8, -4.1), 1.8
ANG5 = [150, 120, 90, 60, 30]
Y5 = (0.0, -1.4)


def mobiles(cor=False):
    s = ""
    for x in XA5:
        s += pt(x, Y5[0])
    for x in XB5:
        s += pt(x, Y5[1])
    PC = [(C5C[0] + C5R * cos(radians(a)), C5C[1] + C5R * sin(radians(a))) for a in ANG5]
    for x, y in PC:
        s += pt(x, y)
    s += f"\\draw[traj] (0,{Y5[0]}) -- (3.6,{Y5[0]}) (0,{Y5[1]}) -- (3.4,{Y5[1]});\n"
    s += f"\\draw[traj] ({f(PC[0][0])},{f(PC[0][1])}) arc[start angle=150,end angle=30,radius={C5R}];\n"
    s += noeud(-0.3, Y5[0], "A", "legN", "east") + noeud(-0.3, Y5[1], "B", "legN", "east") + noeud(PC[0][0] - 0.3, PC[0][1], "C", "legN", "east")
    if cor:
        s += noeud(0, Y5[0] - 0.12, "alignés, écarts égaux : compensées", LV, "north west")
        s += noeud(0, Y5[1] - 0.12, "écarts croissants : non compensées", LV, "north west")
        s += noeud(-0.3, PC[0][1] - 0.2, "trajectoire courbe : non compensées", LV, "north west")
    else:
        s += noeud(-0.3, PC[0][1] - 0.2, "sens du mouvement : de gauche à droite", "legG", "north west")
    return s, PC


_s, _PC5 = mobiles()
FIGURES["b5_enonce"] = fig(_s)
FIGURES["b5_corrige"] = fig(mobiles(True)[0])
POINTS["b5"] = {"A": [XA5[i + 1] - XA5[i] for i in range(4)], "B": [round(XB5[i + 1] - XB5[i], 3) for i in range(4)],
                "C": [round(sqrt((_PC5[i + 1][0] - _PC5[i][0]) ** 2 + (_PC5[i + 1][1] - _PC5[i][1]) ** 2), 4) for i in range(4)]}

# ====================================================================== quiz 3
# c1 : skieuse sur une piste rectiligne
A1, B1 = (0.0, 2.4), (6.2, 0.0)
_n = sqrt((B1[0] - A1[0]) ** 2 + (B1[1] - A1[1]) ** 2)
U1 = ((B1[0] - A1[0]) / _n, (B1[1] - A1[1]) / _n)
N1 = (-U1[1], U1[0])
S1 = [0.2, 0.8, 1.6, 2.6, 3.8]
H1 = 0.14
K1 = 2.0                     # longueur du vecteur vitesse = K1 × écart sur le schéma


def piste(cor=False):
    s = f"\\fill[otSky!45] ({A1[0]},{A1[1]}) -- ({B1[0]},{B1[1]}) -- (0,0) -- cycle;\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({A1[0]},{A1[1]}) -- ({B1[0]},{B1[1]});\n"
    M = [(A1[0] + s_ * U1[0] + H1 * N1[0], A1[1] + s_ * U1[1] + H1 * N1[1]) for s_ in S1]
    for i, (x, y) in enumerate(M):
        s += pt(x, y) + noeud(x - 0.5 * N1[0], y - 0.5 * N1[1], f"M$_{i}$", "leg")
    if not cor:
        s += noeud(0.15, 0.15, "piste", "legG", "south west")
        return s
    L1, L2 = K1 * (S1[2] - S1[1]), K1 * (S1[3] - S1[2])
    x2, y2 = M[2]
    o2, oc = 0.4, 0.75
    vx, vy = x2 + o2 * N1[0], y2 + o2 * N1[1]
    cx, cy = x2 + oc * N1[0], y2 + oc * N1[1]
    s += f"\\draw[rappel] ({f(x2)},{f(y2)}) -- ({f(cx)},{f(cy)});\n"
    s += vec(vx, vy, L2 * U1[0], L2 * U1[1], "vit") + vec(cx, cy, L1 * U1[0], L1 * U1[1], "copieV")
    s += vec(cx + L1 * U1[0], cy + L1 * U1[1], (L2 - L1) * U1[0], (L2 - L1) * U1[1], "dv")
    s += noeud(cx + 0.5 * L1 * U1[0] + 0.2 * N1[0], cy + 0.5 * L1 * U1[1] + 0.2 * N1[1], "$\\vec{v}_1$ reporté", "legG", "south")
    s += noeud(cx + (L1 + L2) / 2 * U1[0] + 0.25 * N1[0], cy + (L1 + L2) / 2 * U1[1] + 0.25 * N1[1], "$\\Delta\\vec{v}$", "legC", "south west")
    s += noeud(vx + (L2 + 0.15) * U1[0], vy + (L2 + 0.15) * U1[1], "$\\vec{v}_2$", "leg", "west")
    s += notes(0.0, -0.12, [("$\\Delta\\vec{v}$ : parallèle à la piste,", LV), ("dans le sens du mouvement", LV)])
    return s


FIGURES["c1_enonce"] = fig(piste())
FIGURES["c1_corrige"] = fig(piste(True))
POINTS["c1"] = {"v1": K1 * (S1[2] - S1[1]), "v2": K1 * (S1[3] - S1[2]), "ecarts": [round(S1[i + 1] - S1[i], 3) for i in range(4)]}

# c2 : boule de bowling et balle de golf (Δt = 0,20 s ; 1 cm pour 2 m/s)
DT_C2, ECH_C2 = 0.20, 2.0
V_C2 = [G_T * DT_C2 * i for i in (1, 2, 3)]


def colonnes(x0, nom):
    s = f"\\draw[otInk!40,line width=0.5pt] ({f(x0 - 0.35)},0) -- ({f(x0 + 1.65)},0);\n" + noeud(x0 + 0.65, 0.08, nom, "leg", "south")
    for i, v in enumerate(V_C2):
        x = x0 + 0.65 * i
        s += vec(x, 0, 0, -v / ECH_C2, "vit")
        if i:
            s += vec(x - 0.22, -V_C2[i - 1] / ECH_C2, 0, -(v - V_C2[i - 1]) / ECH_C2, "dv")
    return s


_c = colonnes(0.3, "boule ($7{,}0$ kg)") + colonnes(3.5, "balle ($46$ g)")
_c += noeud(2.45, -1.5, "mêmes\\\\vitesses", "legG")
_c += notes(-0.2, -3.2, [("$v$ : $1{,}96$ ; $3{,}92$ ; $5{,}88$ m/s pour les deux", "leg"), ("$\\Delta v \\approx g\\,\\Delta t = 1{,}96$ m/s (cyan)", LV),
                         ("$1$ cm pour $2$ m/s", "legG")])
FIGURES["c2_corrige"] = fig(_c)
POINTS["c2"] = V_C2

# c3 : tir au football (1 cm pour 500 N ; 1 cm pour 10 m/s)
M_C3, F_C3, DT_C3 = 0.43, 860.0, 0.010
_c = sol(-0.2, 3.4, 0, False)
_c += "\\filldraw[fill=white,draw=otInk!80,line width=0.7pt] (2.0,0.3) circle (0.3);\n"
_c += "\\fill[otInk!80] (2.0,0.3) -- (2.08,0.36) -- (2.05,0.45) -- (1.95,0.45) -- (1.92,0.36) -- cycle;\n"
_c += "\\filldraw[fill=otNavy!35,draw=otInk!80,line width=0.6pt] (1.0,1.5) -- (1.0,0.32) -- (1.66,0.2) -- (1.7,0.42) -- (1.28,0.55) -- (1.28,1.5);\n"
_c += noeud(0.9, 1.0, "pied", "leg", "east") + noeud(2.4, 0.55, "ballon", "leg", "south west")
FIGURES["c3_enonce"] = fig(_c)
_LF, _LV = F_C3 / 500.0, F_C3 * DT_C3 / M_C3 / 10.0
_c = force(0, 0, _LF, 0, "fM") + noeud(-0.1, 0, "ballon (G)", "leg", "east") + noeud(_LF / 2 + 0.25, 0.08, "$\\vec{F}$ du pied : $860$ N", "legM", "south")
_c += force(0, -0.8, _LV, 0, "dv") + noeud(_LV / 2, -0.88, "$\\Delta\\vec{v}$ : $20$ m/s", "legC", "north")
_c += notes(-1.7, -1.55, [("$\\Delta v \\approx 860 \\times 0{,}010 \\div 0{,}43 = 20$ m/s", LV), ("même direction, même sens que $\\vec{F}$", LV),
                          ("$1$ cm pour $500$ N ; $1$ cm pour $10$ m/s", "legG")], pas=0.6)
FIGURES["c3_corrige"] = fig(_c)
POINTS["c3"] = {"F": _LF, "dv": _LV, "v": F_C3 * DT_C3 / M_C3}

# c4 : sens de Δv
_t, _w, _b = tableau([["situation", "$\\Delta\\vec{v}$"], ["train qui\\\\démarre", "sens du\\\\mouvement"], ["balle qui monte", "opposé\\\\(vers le bas)"],
                      ["nacelle de\\\\grande roue", "perpendiculaire"], ["escalator à\\\\vitesse constante", "nul"]], [3.1, 3.3], h=0.8,
                     verts=((1, 1), (2, 1), (3, 1), (4, 1)))
_t += notes(0, _b - 0.15, [("accélère, ralentit, tourne, ou garde", LV), ("le même vecteur vitesse", LV)])
FIGURES["c4_corrige"] = fig(_t)

# c5 : caillou dans un puits (programme)
Y_C5 = [0, 0.0176, 0.0706, 0.1588, 0.2822]
DT_C5 = 0.06
V_C5 = [(Y_C5[i + 1] - Y_C5[i]) / DT_C5 for i in range(4)]
_t, _w, _b = tableau([["liste", "valeurs"], ["\\texttt{v} (m/s)", "$0{,}29$ ; $0{,}88$ ; $1{,}47$ ; $2{,}06$"],
                      ["\\texttt{dv} (m/s)", "$0{,}59$ ; $0{,}59$ ; $0{,}59$"], ["\\texttt{dv / dt}", "\\texttt{9.8} trois fois"]], [2.0, 4.3],
                     verts=((3, 1),))
_t += notes(0, _b - 0.15, [("$\\Delta v \\div \\Delta t = g$ : seul le poids agit,", LV), ("quelle que soit la masse : chute libre", LV)], pas=0.6)
FIGURES["c5_corrige"] = fig(_t)
POINTS["c5"] = V_C5
