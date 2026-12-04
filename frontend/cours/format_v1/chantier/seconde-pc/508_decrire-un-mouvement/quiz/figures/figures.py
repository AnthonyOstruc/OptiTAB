# -*- coding: utf-8 -*-
r"""Figures du quiz « Décrire un mouvement » (physique-chimie Seconde, notion 508).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : chronophotographies calculées à partir des positions
réelles et d'une échelle (cm de dessin par mètre) ; vecteurs vitesse rouges tracés depuis M_i, dans la direction de
M_iM_(i+1), de longueur v / échelle des vitesses. Énoncés sans vert ; corrigés avec le vert ; largeur ≤ 6,5 cm ;
aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from math import cos, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig508_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fleche_vitesse, barre_echelle, fleche_echelle, fr = _cours.fleche_vitesse, _cours.barre_echelle, _cours.fleche_echelle, _cours.fr

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=violet!70!black},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  num/.style={circle,draw=otNavy,fill=white,line width=0.6pt,inner sep=0.5pt,minimum size=4.4mm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  numV/.style={num,draw=otGreenDark,text=otGreenDark},
  traj/.style={otMuted,line width=0.5pt,dash pattern=on 2.5pt off 2pt},
  trajV/.style={otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 2pt},
  vit/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  fl/.style={otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flB/.style={violet!70!black,line width=0.9pt,-{Stealth[length=2.2mm]}},
  flG/.style={otInk!55,line width=0.8pt,-{Stealth[length=2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  cote/.style={otInk!60,line width=0.5pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}},
  sol/.style={otInk!70,line width=0.8pt},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = "legV"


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


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, col="otNavy", r=0.055):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle ({r});\n"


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
                st = "cel,text=otOrange!80!black"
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


def conversion(gauche, droite):
    """m/s → km/h : deux boîtes, × 3,6 vers la droite (vert), ÷ 3,6 vers la gauche (gris)."""
    s = boite(0.95, 0, gauche, w=1.9) + bvert(4.55, 0, droite, 1.9)
    s += fleche(1.95, 0.13, 3.55, 0.13, "flV") + fleche(3.55, -0.13, 1.95, -0.13, "flG")
    s += noeud(2.75, 0.27, "$\\times 3{,}6$", LV, "south") + noeud(2.75, -0.27, "$\\div 3{,}6$", "legG", "north")
    s += noeud(2.75, -0.95, "$1$ m/s $= 3{,}6$ km/h", "leg", "north")
    return s


# ====================================================================== épreuve : le lancer du poids
DT = 0.10
KE = 0.31                    # cm de dessin par mètre


def pos(t):
    return 10 * t, 2.0 + 8.5 * t - 4.9 * t * t


T_SOL = (8.5 + sqrt(8.5 ** 2 + 4 * 4.9 * 2.0)) / 9.8      # la boule touche le sol (≈ 1,94 s)
T_S = 8.5 / 9.8                                           # sommet (vitesse verticale nulle)
N_PTS = int(T_SOL / DT) + 1                               # positions M0 … M19 enregistrées avant l'impact


def P(t, k=KE):
    x, y = pos(t)
    return k * x, k * y


def lancer(k=KE, etiquettes=True, st_traj="traj", athlete=True, cote=True):
    s = f"\\draw[sol] (-0.5,0) -- ({f(k * pos(T_SOL)[0] + 0.3)},0);\n"
    pts = [P(T_SOL * i / 60, k) for i in range(61)]
    s += f"\\draw[{st_traj}] plot[smooth] coordinates {{" + " ".join(f"({f(x)},{f(y)})" for x, y in pts) + "};\n"
    if athlete:
        xa = -0.5 * k
        s += f"\\draw[otInk,line width=0.7pt] ({f(xa)},{f(1.52 * k)}) -- ({f(xa)},{f(0.95 * k)}) ({f(xa - 0.2 * k)},0) -- ({f(xa)},{f(0.95 * k)}) -- ({f(xa + 0.2 * k)},0);\n"
        s += f"\\draw[otInk,line width=0.7pt] ({f(xa)},{f(1.40 * k)}) -- (0,{f(2.0 * k)});\n"
        s += f"\\fill[otInk] ({f(xa)},{f(1.65 * k)}) circle ({f(0.12 * k)});\n"
    for i in range(N_PTS):
        s += point(*P(i * DT, k))
    if etiquettes:
        place = [("north west", 0.06, -0.06), ("south east", -0.05, 0.05), ("north west", 0.05, -0.05), ("south east", -0.05, 0.05)]
        for i, (a, dx, dy) in enumerate(place):
            x, y = P(i * DT, k)
            s += noeud(x + dx, y + dy, f"M$_{i}$", "leg", a)
    if cote:
        xs = k * pos(T_SOL)[0]
        s += f"\\draw[rappel] (0,-0.05) -- (0,-0.4) ({f(xs)},-0.05) -- ({f(xs)},-0.4);\n"
        s += f"\\draw[cote] (0,-0.3) -- ({f(xs)},-0.3);\n" + noeud(xs / 2, -0.36, "environ $19$ m", "leg", "north")
    return s


_c = lancer() + barre_echelle(3.9, 2.05, 5 * KE, "$5$ m")
_c += noeud(-0.5, 2.65, "positions toutes les $0{,}10$ s", "legG", "north west")
FIGURES["ex_enonce"] = fig(_c)
POINTS["ex"] = {"k": KE, "n": N_PTS, "x_sol": pos(T_SOL)[0], "sommet": pos(T_S), "M": [pos(i * DT) for i in range(4)]}

# x1 : la boule est petite devant sa trajectoire
_c = lancer(etiquettes=False)
_c += f"\\draw[otInk!70,fill=otMuted!30,line width=0.6pt] (0.45,-1.6) circle (0.38);\n" + point(0.45, -1.6, VD)
_c += "\\draw[flG] (0.45,-1.6) ++(25:0.52) arc (25:155:0.52);\n"
_c += noeud(0.45, -2.05, "centre", LV, "north")
_c += notes(1.25, -0.95, [("boule : $0{,}12$ m", "leg"), ("trajet : environ $19$ m", "leg"), ("$19 \\div 0{,}12 \\approx 160$", LV),
                          ("on suit le centre, sans", LV), ("décrire la rotation", LV)])
FIGURES["x1_corrige"] = fig(_c)
POINTS["x1"] = 19 / 0.12

# x2 : caméra et spectateur dans le même référentiel
_c = boite(1.4, 0, "caméra fixée\\\\au sol", w=2.6, h=0.85) + boite(4.6, 0, "spectateur\\\\assis", w=2.6, h=0.85)
_c += fleche(1.6, -0.48, 2.6, -1.22, "flV") + fleche(4.4, -0.48, 3.4, -1.22, "flV")
_c += bvert(3.0, -1.55, "immobiles par rapport au sol", 5.4)
_c += fleche(3.0, -1.85, 3.0, -2.35, "flV")
_c += bvert(3.0, -2.8, "même référentiel :\\\\même trajectoire", 3.6, 0.85)
FIGURES["x2_corrige"] = fig(_c)

# x3 : trajectoire curviligne
_c = lancer(etiquettes=False, st_traj="trajV", cote=False)
_c += notes(-0.5, 2.75, [("ni droite ni cercle :", LV), ("trajectoire curviligne", LV)], 0.45)
_c += notes(-0.5, -0.15, [("écarts plus petits près du sommet :", "leg"), ("la vitesse varie aussi", "leg")])
FIGURES["x3_corrige"] = fig(_c)

# x4 : M0M1 agrandi
K4 = 2.6
_m0, _m1 = pos(0), pos(DT)
_dx, _dy = _m1[0] - _m0[0], _m1[1] - _m0[1]
_c = f"\\draw[rappel,dash pattern=on 2pt off 1.5pt] (0,0) -- ({f(K4 * _dx)},0) -- ({f(K4 * _dx)},{f(K4 * _dy)});\n"
_c += f"\\draw[{VD},line width=1.0pt] (0,0) -- ({f(K4 * _dx)},{f(K4 * _dy)});\n" + point(0, 0) + point(K4 * _dx, K4 * _dy)
_c += noeud(-0.1, 0, "M$_0$", "leg", "east") + noeud(K4 * _dx, K4 * _dy + 0.08, "M$_1$", "leg", "south")
_c += noeud(K4 * _dx / 2, -0.08, f"${fr(_dx)}$ m", "leg", "north") + noeud(K4 * _dx + 0.1, K4 * _dy / 2, f"${fr(_dy, 2)}$ m", "leg", "west")
_c += noeud(K4 * _dx / 2 - 0.2, K4 * _dy / 2 + 0.15, "$1{,}28$ m", LV, "south east")
_c += notes(-0.5, -0.6, [("$\\Delta t = 0{,}10$ s de M$_0$ à M$_1$", "leg"), ("$v = 1{,}28 \\div 0{,}10 = 12{,}8$ m/s", LV)])
FIGURES["x4_corrige"] = fig(_c)
POINTS["x4"] = {"dx": _dx, "dy": _dy, "d": sqrt(_dx ** 2 + _dy ** 2)}

# x5 : conversion
FIGURES["x5_corrige"] = fig(conversion("$12{,}8$ m/s", "$\\approx 46$ km/h"))

# x6 : vecteurs vitesse en M0 et au sommet (1 cm pour 5 m/s)
VEC6 = 5.0
_c = lancer(etiquettes=False, cote=False)
_m0p, _m1p = P(0), P(DT)
_c += noeud(_m0p[0] + 0.06, _m0p[1] - 0.06, "M$_0$", "leg", "north west")
_c += noeud(_m1p[0] - 0.05, _m1p[1] + 0.05, "M$_1$", "leg", "south east")
_v0 = sqrt(_dx ** 2 + _dy ** 2) / DT
_b0, _code = fleche_vitesse(_m0p, _m1p, _v0, VEC6)
_c += _code + noeud(_b0[0], _b0[1] + 0.03, "$\\vec{v}_0$", "legR", "south west")
_s = P(T_S)
_vs = 10.0
_bs, _code = fleche_vitesse(_s, (_s[0] + 1, _s[1]), _vs, VEC6)
_c += _code + noeud(_bs[0] + 0.06, _bs[1], "$\\vec{v}_{\\mathrm{S}}$", "legR", "west")
_c += noeud(_s[0], _s[1] - 0.14, "sommet", "leg", "north")
_c += fleche_echelle(4.0, 2.6, 1.0, "$5$ m/s")
_c += notes(-0.5, -0.15, [("$\\vec{v}_0$ : $12{,}8 \\div 5 \\approx 2{,}6$ cm, vers M$_1$", LV), ("au sommet : $\\vec{v}_{\\mathrm{S}}$ horizontal", LV),
                          ("sa direction change sans cesse", "leg")])
FIGURES["x6_corrige"] = fig(_c)
POINTS["x6"] = {"L0": sqrt((_b0[0] - _m0p[0]) ** 2 + (_b0[1] - _m0p[1]) ** 2), "LS": _bs[0] - _s[0], "v0": _v0, "dirS": _bs[1] - _s[1]}

# x7 : vu du sol, vu du chariot
K7 = 0.25
_c = "\\begin{scope}[yshift=2.7cm]\n" + lancer(K7, etiquettes=False, cote=False) + "\\end{scope}\n"
_c += noeud(-0.5, 2.7 + K7 * 5.7 + 0.2, "vu du sol", "legN", "south west")
_c += f"\\draw[sol] (-0.3,0) -- (4.6,0);\n"
_c += "\\filldraw[fill=otMuted!25,draw=otInk!70,line width=0.6pt] (0,0.16) rectangle (1.0,0.55);\n"
_c += "\\filldraw[fill=otInk!60,draw=otInk] (0.2,0.08) circle (0.08) (0.8,0.08) circle (0.08);\n"
_c += "\\filldraw[fill=otNavy!50,draw=otInk!80,line width=0.5pt] (0.35,0.55) rectangle (0.7,0.78);\n"
_c += "\\filldraw[fill=otNavy!50,draw=otInk!80,line width=0.5pt] (0.7,0.6) -- (0.84,0.54) -- (0.84,0.79) -- (0.7,0.73) -- cycle;\n"
_c += fleche(0, -0.3, 1.0, -0.3) + noeud(1.1, -0.3, "$10$ m/s", "legN", "west")
_xv = 3.0
_ytop = K7 * pos(T_S)[1]
_c += f"\\draw[trajV] ({f(_xv)},0) -- ({f(_xv)},{f(_ytop)});\n" + point(_xv, K7 * 2.0) + point(_xv, _ytop)
_c += fleche(_xv - 0.25, K7 * 2.0 + 0.05, _xv - 0.25, _ytop - 0.05, "flG") + fleche(_xv + 0.25, _ytop - 0.05, _xv + 0.25, 0.1, "flG")
_c += noeud(_xv - 0.35, (K7 * 2.0 + _ytop) / 2, "monte", "leg", "east") + noeud(_xv + 0.35, _ytop / 2 + 0.1, "redescend", "leg", "west")
_c += noeud(-0.5, _ytop + 0.25, "vu du chariot", "legN", "south west")
_c += notes(-0.5, -0.7, [("segment vertical : trajectoire", LV), ("rectiligne dans ce référentiel", LV)])
FIGURES["x7_corrige"] = fig(_c)
POINTS["x7"] = [round(pos(i * DT)[0] - 10 * i * DT, 9) for i in range(N_PTS)]

# x8 : les affichages du programme
_t, _w, _b = tableau([["$i$", "$v_x$ (m/s)", "$v_y$ (m/s)", "affichage"],
                      ["$0$", "$10$", "$8$", "\\texttt{10 8}"],
                      ["$1$", "$10$", "$7$", "\\texttt{10 7}"],
                      ["$2$", "$10$", "$6$", "\\texttt{10 6}"]], [0.7, 1.75, 1.75, 1.95], verts=((1, 3), (2, 3), (3, 3)))
_c = _t + notes(0, _b - 0.2, [("$v_x$ constant ; $v_y$ diminue", LV), ("$4$ positions : $3$ intervalles, $3$ lignes", LV)])
FIGURES["x8_corrige"] = fig(_c)


# ====================================================================== quiz 1
# a1 : drone de livraison
def drone(cx, cy):
    s = ""
    for sx in (-1, 1):
        for sy in (-1, 1):
            s += f"\\draw[otInk!70,line width=1.2pt] ({f(cx)},{f(cy)}) -- ({f(cx + 0.5 * sx)},{f(cy + 0.5 * sy)});\n"
            s += f"\\draw[otInk!60,fill=otSky,line width=0.6pt] ({f(cx + 0.5 * sx)},{f(cy + 0.5 * sy)}) circle (0.22);\n"
    s += f"\\filldraw[fill=otNavy!60,draw=otInk,line width=0.6pt] ({f(cx - 0.17)},{f(cy - 0.17)}) rectangle ({f(cx + 0.17)},{f(cy + 0.17)});\n"
    return s


def route(x0, y0, x1, y1):
    return (f"\\draw[traj,line width=0.8pt] ({f(x0)},{f(y0)}) .. controls ({f(x0 + 1.4)},{f(y0 - 0.2)}) and ({f(x1 - 1.4)},{f(y1 + 0.3)}) .. ({f(x1)},{f(y1)});\n"
            f"\\filldraw[fill=otMuted!40,draw=otInk!70] ({f(x0 - 0.12)},{f(y0 - 0.12)}) rectangle ({f(x0 + 0.12)},{f(y0 + 0.12)});\n"
            f"\\filldraw[fill=otOrange!40,draw=otInk!70] ({f(x1 - 0.12)},{f(y1 - 0.12)}) rectangle ({f(x1 + 0.12)},{f(y1 + 0.12)});\n")


_c = drone(0.8, 0.3)
_c += "\\draw[rappel] (0.08,-0.45) -- (0.08,-0.75) (1.52,-0.45) -- (1.52,-0.75);\n\\draw[cote] (0.08,-0.65) -- (1.52,-0.65);\n"
_c += noeud(0.8, -0.72, "$50$ cm", "leg", "north")
_c += route(2.4, -0.5, 6.0, 0.9)
_c += noeud(2.4, -0.68, "entrepôt", "leg", "north") + noeud(6.0, 1.08, "client", "leg", "south")
_c += noeud(4.0, 0.45, "$4{,}0$ km", "leg", "south east")
FIGURES["a1_enonce"] = fig(_c)
_c = route(0.3, -0.5, 6.0, 0.9) + point(3.15, 0.08, VD, 0.08)
_c += noeud(0.3, -0.68, "entrepôt", "leg", "north") + noeud(6.0, 1.08, "client", "leg", "south")
_c += noeud(3.05, 0.2, "le drone : un point", LV, "south east")
_c += notes(0, -1.2, [("gardé : la position à chaque instant,", LV), ("donc la trajectoire et la durée", LV),
                      ("perdu : l'orientation, les hélices", "legO")])
FIGURES["a1_corrige"] = fig(_c)
POINTS["a1"] = 4000 / 0.50


# a2 : télécabine
def telecabine():
    s = "\\fill[otMuted!18] (0,0) -- (6.0,2.4) -- (6.0,-0.25) -- (0,-0.25) -- cycle;\n\\draw[sol] (0,0) -- (6.0,2.4);\n"
    s += "\\draw[otInk!80,line width=0.8pt] (0,1.25) -- (6.0,3.65);\n"
    s += "\\draw[otInk!70,line width=1.4pt] (4.3,1.72) -- (4.3,2.97);\n\\draw[otInk!70,line width=1.0pt] (4.12,2.97) -- (4.48,2.97);\n"
    s += "\\draw[otInk!80,line width=0.9pt] (1.6,1.89) -- (1.6,1.58);\n"
    s += "\\filldraw[fill=otOrange!45,draw=otInk!80,line width=0.7pt,rounded corners=2pt] (1.22,0.95) rectangle (1.98,1.58);\n"
    s += "\\filldraw[fill=otSky,draw=otInk!60,line width=0.4pt] (1.32,1.15) rectangle (1.88,1.48);\n"
    s += "\\fill[otInk] (1.6,1.36) circle (0.065);\n\\draw[otInk,line width=0.8pt] (1.6,1.3) -- (1.6,1.15);\n"
    s += fleche(2.3, 2.45, 3.3, 2.85) + noeud(3.2, 3.0, "la cabine monte", "legN", "south east")
    s += noeud(5.7, 3.72, "câble", "legG", "south east")
    return s


FIGURES["a2_enonce"] = fig(telecabine())
FIGURES["a2_corrige"] = fig(telecabine() + notes(0, -0.45, [("référentiel de la cabine : immobile", LV),
                                                              ("référentiel terrestre : en mouvement", "leg")]))


# a3 : kayak
def riviere():
    s = "\\fill[otSky!70] (0,0) rectangle (6.3,2.4);\n\\draw[sol] (0,0) -- (6.3,0) (0,2.4) -- (6.3,2.4);\n"
    s += noeud(0, 2.45, "berge", "legG", "south west") + noeud(0, -0.05, "berge", "legG", "north west")
    s += "\\filldraw[fill=otOrange!50,draw=otInk!80,line width=0.6pt] (1.2,1.5) ellipse (0.75 and 0.15);\n"
    s += "\\draw[otInk,line width=1.0pt] (1.05,1.1) -- (1.35,1.9);\n\\fill[otInk] (1.2,1.5) circle (0.08);\n"
    s += fleche(2.1, 1.5, 3.6, 1.5) + noeud(1.6, 1.62, "$2{,}5$ m/s par rapport à l'eau", "legN", "south west")
    s += fleche(4.7, 0.6, 5.6, 0.6, "flB") + noeud(4.6, 0.6, "courant : $1{,}5$ m/s", "legB", "east")
    return s


FIGURES["a3_enonce"] = fig(riviere())
_c = noeud(0, 1.75, "en une seconde :", "legG", "south west")
_c += fleche(0, 1.2, 2.5, 1.2) + fleche(2.5, 1.2, 4.0, 1.2, "flB")
_c += noeud(1.25, 1.3, "$2{,}5$ m", "legN", "south") + noeud(3.25, 1.3, "$1{,}5$ m", "legB", "south")
_c += "\\draw[rappel,dash pattern=on 2pt off 1.5pt] (0,0.5) -- (0,1.2) (4.0,0.5) -- (4.0,1.2);\n"
_c += fleche(0, 0.5, 4.0, 0.5, "flV") + noeud(2.0, 0.4, "$4{,}0$ m", LV, "north")
_c += fleche(0, -0.35, 0.5, -0.35) + noeud(0.62, -0.35, "kayak par rapport à l'eau", "legN", "west")
_c += fleche(0, -0.85, 0.5, -0.85, "flB") + noeud(0.62, -0.85, "eau par rapport à la berge", "legB", "west")
_c += fleche(0, -1.35, 0.5, -1.35, "flV") + noeud(0.62, -1.35, "kayak par rapport à la berge", LV, "west")
_c += noeud(0, -1.75, "$v = 2{,}5 + 1{,}5 = 4{,}0$ m/s", LV, "north west")
FIGURES["a3_corrige"] = fig(_c)
POINTS["a3"] = 2.5 + 1.5

# a4 : les référentiels
_t, _w, _b = tableau([["mouvement", "référentiel"], ["satellite météo", "géocentrique"], ["comète de Halley", "héliocentrique"],
                      ["cycliste au col", "terrestre"], ["passager du ferry", "du ferry"]], [3.2, 2.9],
                     verts=((1, 1), (2, 1), (3, 1), (4, 1)))
FIGURES["a4_corrige"] = fig(_t)

# a5 : modéliser par un point ?
A5 = [("Terre", 940e6 / 12700), ("toupie", None), ("camion", 1000e3 / 16), ("plongeur", None), ("paquebot", 750e3 / 300)]


A5_TXT = {"Terre": "$\\approx 74\\,000$", "camion": "$62\\,500$", "paquebot": "$2\\,500$"}
_lignes = [["système", "trajet / taille", "point ?"]]
for _n, _r in A5:
    _lignes.append([_n, A5_TXT.get(_n, "rotation étudiée"), "oui" if _r else "non"])
_t, _w, _b = tableau(_lignes, [1.9, 2.9, 1.4], verts=tuple((i + 1, 2) for i, (_n, _r) in enumerate(A5) if _r),
                     oranges=tuple((i + 1, 2) for i, (_n, _r) in enumerate(A5) if not _r))
FIGURES["a5_corrige"] = fig(_t)
POINTS["a5"] = {n: r for n, r in A5}


# ====================================================================== quiz 2
# b1 : aiguille des secondes
CB, RB, RIM = (1.6, 0.0), 1.1, 1.45


def horloge(cor):
    s = f"\\draw[otInk!70,line width=0.9pt,fill=otSky!40] ({f(CB[0])},{f(CB[1])}) circle ({RIM});\n"
    for k in range(12):
        a = radians(90 - 30 * k)
        s += f"\\draw[otInk!60,line width=0.6pt] ({f(CB[0] + 1.3 * cos(a))},{f(CB[1] + 1.3 * sin(a))}) -- ({f(CB[0] + 1.42 * cos(a))},{f(CB[1] + 1.42 * sin(a))});\n"
    if cor:
        s += f"\\draw[trajV] ({f(CB[0])},{f(CB[1])}) circle ({RB});\n"
    s += f"\\draw[otInk,line width=0.9pt] ({f(CB[0])},{f(CB[1])}) -- ({f(CB[0])},{f(CB[1] + RB - 0.12)});\n" + point(*CB, "otInk", 0.07)
    for k in range(12):
        a = radians(90 - 30 * k)
        s += point(CB[0] + RB * cos(a), CB[1] + RB * sin(a))
    return s


_c = horloge(False) + notes(0, -1.6, [("pointe de l'aiguille des secondes,", "legG"), ("repérée toutes les $5$ s", "legG")])
FIGURES["b1_enonce"] = fig(_c)
_c = horloge(True) + noeud(CB[0], CB[1] - 0.12, "axe", LV, "north")
_c += notes(0, -1.6, [("même distance de l'axe :", LV), ("trajectoire circulaire", LV), ("écarts égaux : mouvement uniforme", LV)])
FIGURES["b1_corrige"] = fig(_c)

# b2 : Station spatiale, Terre et orbite à l'échelle
CE, RT = (1.6, 0.0), 1.5
RO = RT * 6770 / 6370
A_ISS = 40


def terre_iss(cor):
    s = f"\\fill[otSky] ({f(CE[0])},{f(CE[1])}) circle ({RT});\n\\draw[otNavy!60,line width=0.6pt] ({f(CE[0])},{f(CE[1])}) circle ({RT});\n"
    s += f"\\draw[traj] ({f(CE[0])},{f(CE[1])}) circle ({f(RO)});\n" + point(*CE, "otInk")
    s += noeud(CE[0], CE[1] - 0.1, "centre de\\\\la Terre", "leg", "north")
    xs, ys = CE[0] + RO * cos(radians(A_ISS)), CE[1] + RO * sin(radians(A_ISS))
    s += f"\\fill[otNavy] ({f(xs)},{f(ys)}) circle (0.07);\n"
    s += f"\\draw[rappel] ({f(xs + 0.07)},{f(ys + 0.07)}) -- (3.35,1.5);\n" + noeud(3.38, 1.5, "Station spatiale", "leg", "west")
    if cor:
        s += f"\\draw[flV] ({f(CE[0])},{f(CE[1])}) ++(55:1.95) arc (55:115:1.95);\n"
        s += notes(3.4, 0.15, [("un tour en $1$ h $30$,", LV), ("environ $28\\,000$ km/h :", LV), ("l'astronaute est", LV), ("en mouvement", LV)], 0.45)
    else:
        s += notes(3.4, 0.15, [("à l'échelle :", "legG"), ("orbite à environ", "legG"), ("$400$ km d'altitude", "legG")], 0.45)
    return s


FIGURES["b2_enonce"] = fig(terre_iss(False))
FIGURES["b2_corrige"] = fig(terre_iss(True))
POINTS["b2"] = {"RT": RT, "RO": RO, "alt_km": (RO / RT - 1) * 6370}


# b3 : trottinette (0,25 s ; 1 cm pour 2,0 m ; 0,8 cm)
def chrono(xs, i_cote, cote_txt):
    s = f"\\draw[traj] ({f(xs[0] - 0.3)},0) -- ({f(xs[-1] + 0.3)},0);\n"
    for i, x in enumerate(xs):
        s += point(x, 0) + noeud(x, -0.12, f"M$_{i}$", "leg", "north")
    a, b = xs[i_cote], xs[i_cote + 1]
    s += f"\\draw[rappel] ({f(a)},0.1) -- ({f(a)},0.5) ({f(b)},0.1) -- ({f(b)},0.5);\n\\draw[cote] ({f(a)},0.4) -- ({f(b)},0.4);\n"
    s += noeud((a + b) / 2, 0.47, cote_txt, "leg", "south")
    return s


XS3 = [0.3 + 0.8 * k for k in range(6)]
_c3 = chrono(XS3, 2, "$0{,}8$ cm") + barre_echelle(0.3, -0.95, 1.0, "$2{,}0$ m") + noeud(3.0, -0.95, "$\\Delta t = 0{,}25$ s", "leg", "west")
FIGURES["b3_enonce"] = fig(_c3)
FIGURES["b3_corrige"] = fig(_c3 + notes(0, -1.4, [("$0{,}8$ cm $\\rightarrow$ $0{,}8 \\times 2{,}0 = 1{,}6$ m", LV), ("$v = 1{,}6 \\div 0{,}25 = 6{,}4$ m/s", LV)]))
POINTS["b3"] = {"ecart": XS3[3] - XS3[2], "v": (XS3[3] - XS3[2]) * 2.0 / 0.25}

# b4 : guépard (0,080 s ; 1 cm pour 1,6 m ; 1,5 cm)
XS4 = [0.25 + 1.5 * k for k in range(5)]
_c4 = chrono(XS4, 2, "$1{,}5$ cm") + barre_echelle(0.25, -0.95, 1.0, "$1{,}6$ m") + noeud(3.0, -0.95, "$\\Delta t = 0{,}080$ s", "leg", "west")
FIGURES["b4_enonce"] = fig(_c4)
_et = ["$1{,}5$ cm mesurés sur le document", "$1{,}5 \\times 1{,}6 = 2{,}4$ m", "$2{,}4 \\div 0{,}080 = 30$ m/s",
       "$30 \\times 3{,}6 = 108$ km/h", "plus de $100$ km/h : plausible"]
_c = _c4
for _i, _e in enumerate(_et):
    _y = -1.65 - 0.55 * _i
    _c += f"\\node[numV] at (0.45,{f(_y)}) {{{_i + 1}}};\n" + noeud(0.8, _y, _e, LV, "west")
FIGURES["b4_corrige"] = fig(_c)
POINTS["b4"] = {"ecart": XS4[3] - XS4[2], "v": (XS4[3] - XS4[2]) * 1.6 / 0.080}

# b5 : skieur sur une piste droite (écarts 0,6 ; 1,0 ; 1,4 ; 1,8 cm)
A5P = radians(-20)
U5, N5 = (cos(A5P), sin(A5P)), (-sin(A5P), cos(A5P))
O5 = (0.3, 2.0)
S5 = [0, 0.6, 1.6, 3.0, 4.8]


def sur_piste(s, n=0.0):
    return O5[0] + s * U5[0] + n * N5[0], O5[1] + s * U5[1] + n * N5[1]


def piste():
    a, b = sur_piste(-0.3, -0.12), sur_piste(5.4, -0.12)
    s = f"\\draw[sol] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
    for i, si in enumerate(S5):
        s += point(*sur_piste(si)) + noeud(*sur_piste(si, 0.42), f"M$_{i}$", "leg")
    return s


FIGURES["b5_enonce"] = fig(piste() + noeud(0, -0.15, "même durée entre deux positions", "legG", "north west"))
_c = piste()
for _i in range(4):
    _c += noeud(*sur_piste((S5[_i] + S5[_i + 1]) / 2, -0.52), f"${fr(S5[_i + 1] - S5[_i])}$", LV)
_c += notes(0, -0.15, [("écarts croissants : mouvement accéléré", LV), ("$1{,}8 \\div 0{,}6 = 3$ : vitesse triplée", LV)])
FIGURES["b5_corrige"] = fig(_c)
POINTS["b5"] = [round(S5[i + 1] - S5[i], 6) for i in range(4)]


# ====================================================================== quiz 3
# c1 : service au tennis
FIGURES["c1_corrige"] = fig(conversion("$50$ m/s", "$180$ km/h"))

# c2 : pale d'éolienne (rotation dans le sens horaire)
CT, RP = (1.5, 0.2), 1.3


def eolienne(cor):
    s = "\\draw[sol] (0.2,-2.1) -- (2.8,-2.1);\n"
    s += f"\\filldraw[fill=otMuted!40,draw=otInk!60,line width=0.5pt] (1.42,-2.1) -- (1.58,-2.1) -- (1.54,{f(CT[1])}) -- (1.46,{f(CT[1])}) -- cycle;\n"
    s += f"\\draw[traj] ({f(CT[0])},{f(CT[1])}) circle ({RP});\n"
    for a in (90, 210, 330):
        r = radians(a)
        bx, by = CT[0] + 1.2 * cos(r), CT[1] + 1.2 * sin(r)
        px, py = -sin(r) * 0.1, cos(r) * 0.1
        s += (f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({f(CT[0] + px)},{f(CT[1] + py)}) -- ({f(bx)},{f(by)}) -- "
              f"({f(CT[0] - px)},{f(CT[1] - py)}) -- cycle;\n")
    s += f"\\filldraw[fill=otInk!60,draw=otInk] ({f(CT[0])},{f(CT[1])}) circle (0.1);\n"
    s += f"\\draw[flG] ({f(CT[0])},{f(CT[1])}) ++(65:0.5) arc (65:-25:0.5);\n"
    for k in range(8):
        r = radians(90 - 45 * k)
        s += point(CT[0] + RP * cos(r), CT[1] + RP * sin(r))
    if cor:
        for a in (90, 0, 180):
            r = radians(a)
            p = (CT[0] + RP * cos(r), CT[1] + RP * sin(r))
            q = (p[0] + sin(r), p[1] - cos(r))            # tangente, sens horaire
            s += fleche_vitesse(p, q, 0.9, 1.0)[1]
        s += notes(0, -2.25, [("même longueur : vitesse constante", LV), ("mais la direction change :", LV), ("le vecteur n'est pas constant", LV)])
    else:
        s += notes(0, -2.25, [("positions de l'extrémité d'une pale,", "legG"), ("à intervalles de temps égaux", "legG")])
    return s


FIGURES["c2_enonce"] = fig(eolienne(False))
FIGURES["c2_corrige"] = fig(eolienne(True))

# c3 : semi-marathon
_c = boite(2.7, 0, "$d = 21{,}1$ km $= 21\\,100$ m", w=5.0) + boite(2.7, -0.9, "$\\Delta t = 75$ min $= 75 \\times 60 = 4\\,500$ s", w=5.0)
_c += fleche(2.7, -1.22, 2.7, -1.68, "flV") + bvert(2.7, -2.0, "$v = 21\\,100 \\div 4\\,500 \\approx 4{,}7$ m/s", 5.0)
FIGURES["c3_corrige"] = fig(_c)
POINTS["c3"] = 21100 / (75 * 60)


# c4 : vecteurs vitesse et mouvements
def rangee(y, longueurs, departs):
    s = ""
    for L, x in zip(longueurs, departs):
        s += point(x, y) + f"\\draw[vit] ({f(x)},{f(y)}) -- ({f(x + L)},{f(y)});\n"
    return s


_c = rangee(0, [0.8, 0.8, 0.8], [0, 1.05, 2.1]) + noeud(3.3, 0, "rectiligne uniforme", LV, "west")
_c += rangee(-0.8, [0.5, 0.75, 1.0], [0, 0.8, 1.85]) + noeud(3.3, -0.8, "rectiligne accéléré", LV, "west")
_c += rangee(-1.6, [1.0, 0.75, 0.5], [0, 1.25, 2.3]) + noeud(3.3, -1.6, "rectiligne ralenti", LV, "west")
_cc, _rc = (1.4, -3.55), 0.85
_c += f"\\draw[traj] ({f(_cc[0])},{f(_cc[1])}) ++(165:{_rc}) arc (165:15:{_rc});\n"
for _a in (150, 90, 30):
    _r = radians(_a)
    _p = (_cc[0] + _rc * cos(_r), _cc[1] + _rc * sin(_r))
    _c += point(*_p) + fleche_vitesse(_p, (_p[0] + sin(_r), _p[1] - cos(_r)), 0.6, 1.0)[1]
_c += noeud(3.3, -2.9, "circulaire uniforme", LV, "west")
FIGURES["c4_corrige"] = fig(_c)

# c5 : vélo électrique (positions toutes les 0,30 s)
K5 = 1.2
X5 = [0, 0.6, 1.5, 2.7, 4.2]
_c5 = "\\draw[sol,-{Stealth[length=2mm]}] (-0.2,0) -- (5.6,0);\n"
for _m in range(5):
    _c5 += f"\\draw[otInk!70,line width=0.5pt] ({f(K5 * _m)},0) -- ({f(K5 * _m)},-0.08);\n" + noeud(K5 * _m, -0.1, f"${_m}$", "leg", "north")
_c5 += noeud(5.6, -0.1, "$x$ (m)", "leg", "north")
for _i, _x in enumerate(X5):
    _c5 += point(K5 * _x, 0, "otNavy", 0.065) + noeud(K5 * _x, 0.1, f"M$_{_i}$", "leg", "south")
_c5 += noeud(-0.2, 0.65, "positions toutes les $0{,}30$ s", "legG", "south west")
FIGURES["c5_enonce"] = fig(_c5)
_lignes = [["intervalle", "écart (m)", "$v$ (m/s)"]]
for _i in range(4):
    _e = X5[_i + 1] - X5[_i]
    _lignes.append([f"M$_{_i}$M$_{_i + 1}$", f"${fr(_e)}$", f"${fr(_e / 0.30)}$"])
_t, _w, _b = tableau(_lignes, [1.9, 1.9, 1.7], verts=tuple((i, 2) for i in range(1, 5)))
_c = _t + notes(0, _b - 0.2, [("quatre intervalles : quatre valeurs", LV), ("$+1{,}0$ m/s à chaque fois : accéléré", LV)])
FIGURES["c5_corrige"] = fig(_c)
POINTS["c5"] = [round((X5[i + 1] - X5[i]) / 0.30, 6) for i in range(4)]
