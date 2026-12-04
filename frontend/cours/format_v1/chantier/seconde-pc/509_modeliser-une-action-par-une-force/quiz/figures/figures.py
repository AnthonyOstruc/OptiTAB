# -*- coding: utf-8 -*-
r"""Figures du quiz « Modéliser une action par une force » (physique-chimie Seconde, notion 509).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : chaque force part de son point d'application (poids en G ;
action d'un support au centre de la surface de contact, sur la verticale de G à l'équilibre ; action d'un fil au point
d'attache, le long du fil), longueur = norme / échelle, une couleur par type de force (poids rouge, support bleu,
fil vert, gravitation violet, autres orange ou bleu marine). Énoncés sans force et sans vert ; corrigés avec le vert ;
largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from math import atan2, cos, radians, sin, sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig509_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, sol, bonhomme = _cours.fr, _cours.sol, _cours.bonhomme

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legP/.style={leg,text=violet!75!black},
  legO/.style={leg,text=otOrange!80!black},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  fP/.style={red!75!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fR/.style={blue!65!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fT/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fG/.style={violet!75!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fA/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fN/.style={otNavy,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
  cote/.style={otInk!60,line width=0.5pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}},
  coteV/.style={otGreenDark,line width=0.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}},
  interC/.style={otInk!75,line width=1.0pt},
  interD/.style={otInk!75,line width=1.0pt,dash pattern=on 4pt off 2.5pt},
  objet/.style={draw=otNavy!70,line width=0.7pt,fill=otNavy!5,rounded corners=8pt,minimum width=1.9cm,minimum height=0.75cm,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
  systeme/.style={objet,draw=otOrange!85!black,line width=1.2pt,fill=otOrange!10},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = "legV"
G_U = 6.67e-11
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


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def pt(x, y, col="otInk"):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle (0.05);\n"


def force(x, y, dx, dy, style):
    """Flèche de force depuis le point d'application (x, y)."""
    return pt(x, y) + f"\\draw[{style}] ({f(x)},{f(y)}) -- ({f(x + dx)},{f(y + dy)});\n"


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


def doi(objets, liens):
    """Diagramme objet-interactions. objets : (id, texte, x, y, système) ; liens : (id1, id2, contact)."""
    s = ""
    for i, t, x, y, sy in objets:
        s += f"\\node[{'systeme' if sy else 'objet'}] ({i}) at ({f(x)},{f(y)}) {{{t}}};\n"
    for a, b, contact in liens:
        s += f"\\draw[{'interC' if contact else 'interD'}] ({a}) -- ({b});\n"
    return s


def legende_doi(x, y):
    return (f"\\draw[interC] ({f(x)},{f(y)}) -- ({f(x + 0.8)},{f(y)});\n" + noeud(x + 0.9, y, "contact", "leg", "west")
            + f"\\draw[interD] ({f(x + 2.6)},{f(y)}) -- ({f(x + 3.4)},{f(y)});\n" + noeud(x + 3.5, y, "à distance", "leg", "west"))


def chaine(items, larg, dy=1.0, hs=None):
    """Boîtes empilées reliées par des flèches vertes ; la dernière en vert."""
    hs = hs or [0.55] * len(items)
    s = ""
    for k, t in enumerate(items):
        s += bvert(larg / 2, -dy * k, t, larg, hs[k]) if k == len(items) - 1 else boite(larg / 2, -dy * k, t, w=larg, h=hs[k])
    for k in range(len(items) - 1):
        s += fleche(larg / 2, -dy * k - hs[k] / 2 - 0.05, larg / 2, -dy * (k + 1) + hs[k + 1] / 2 + 0.05, "flV")
    return s


def barre(y, L, texte, valeur, coul="violet!35"):
    return (noeud(0, y + 0.15, texte, "leg", "south west")
            + f"\\filldraw[fill={coul},draw=violet!70!black,line width=0.5pt] (0,{f(y - 0.1)}) rectangle ({f(L)},{f(y + 0.1)});\n"
            + noeud(L + 0.1, y, valeur, LV, "west"))


# ====================================================================== épreuve : une sonde sur Titan
M_TI, R_TI, M_SO, ECH_X = 1.35e23, 2.57e6, 450, 200.0
F_TI = G_U * M_TI * M_SO / R_TI ** 2
G_TI = F_TI / M_SO
POINTS["ex"] = {"F": F_TI, "g": G_TI}


def sonde(x, y, w=0.8, h=0.6):
    """Corps de la sonde (bas à gauche en (x, y)), deux pieds jusqu'à y - 0.4 ; renvoie (code, G)."""
    s = f"\\filldraw[fill=otNavy!25,draw=otInk!80,line width=0.7pt,rounded corners=1.5pt] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});\n"
    s += f"\\draw[otInk!80,line width=0.9pt] ({f(x + 0.08)},{f(y)}) -- ({f(x - 0.15)},{f(y - 0.4)}) ({f(x + w - 0.08)},{f(y)}) -- ({f(x + w + 0.15)},{f(y - 0.4)});\n"
    s += f"\\draw[otInk!80,line width=1.2pt] ({f(x - 0.27)},{f(y - 0.4)}) -- ({f(x - 0.03)},{f(y - 0.4)}) ({f(x + w + 0.03)},{f(y - 0.4)}) -- ({f(x + w + 0.27)},{f(y - 0.4)});\n"
    return s, (x + w / 2, y + h / 2)


def parachute(cx, haut, w=2.2, h=0.6):
    return (f"\\filldraw[fill=otOrange!30,draw=otOrange!80!black,line width=0.7pt] ({f(cx - w / 2)},{f(haut - h)}) "
            f"arc (180:0:{f(w / 2)} and {f(h)}) -- cycle;\n")


def descente(cor=False):
    s = parachute(1.3, 3.5)
    c, g = sonde(0.9, 0.6)
    s += c
    att = [(0.95, 1.2), (1.65, 1.2)]
    bords = [(0.2, 2.9), (0.75, 2.9), (1.85, 2.9), (2.4, 2.9)]
    for (bx, by), a in zip(bords, (att[0], att[0], att[1], att[1])):
        s += f"\\draw[otInk!60,line width=0.5pt] ({f(a[0])},{f(a[1])}) -- ({f(bx)},{f(by)});\n"
    return s, g, att, bords


def posee(x0):
    s = sol(x0 - 1.1, x0 + 1.1, 0)
    c, g = sonde(x0 - 0.5, 0.4, w=1.0)
    return s + c, g


_d, _gd, _att, _bords = descente()
_p, _gp = posee(4.8)
_c = _d + _p
_c += noeud(2.45, 2.0, "suspentes", "leg", "west") + noeud(2.45, 3.25, "parachute", "leg", "west")
_c += noeud(0.8, 0.9, "sonde", "leg", "east")
_c += noeud(1.3, -0.15, "descente", "legN", "north") + noeud(4.8, -0.3, "posée, immobile", "legN", "north")
FIGURES["ex_enonce"] = fig(_c)

# x1 : diagramme objet-interactions pendant la descente
_c = doi([("su", "suspentes", 1.0, 1.0, False), ("at", "atmosphère", 5.3, 1.0, False), ("so", "sonde", 3.15, 0, True),
          ("ti", "Titan", 3.15, -1.5, False)], [("su", "so", True), ("at", "so", True), ("so", "ti", False)])
_c += legende_doi(0.05, -2.45) + noeud(0.05, -2.95, "seul Titan agit à distance (tirets)", LV, "west")
FIGURES["x1_corrige"] = fig(_c)


# x2 : le poids part de G
def sonde_posee_poids(x0=0.9, avec_R=False):
    s, g = posee(x0)
    L = F_TI / ECH_X
    s += force(g[0], g[1], 0, -L, "fP") + noeud(g[0] - 0.08, g[1], "G", "leg", "east")
    s += noeud(g[0] + 0.12, g[1] - L + 0.3, "$\\vec{P}$", "legR", "west")
    if avec_R:
        s += force(g[0], 0, 0, L, "fR") + noeud(g[0] + 0.12, L - 0.3, "$\\vec{R}$", "legB", "west")
    return s, g, L


_s, _g, _L = sonde_posee_poids()
_c = _s + notes(2.3, 0.9, [("le poids part de G,", LV), ("pas du contact", LV), ("avec le sol", LV), ("$1$ cm pour $200$ N", "legG")])
FIGURES["x2_corrige"] = fig(_c)
POINTS["x2"] = {"L": _L, "G": _g}

# x3 et x4 : calculs
FIGURES["x3_corrige"] = fig(chaine(["$d = R = 2{,}57 \\times 10^{6}$ m", "$R^2 \\approx 6{,}60 \\times 10^{12}$ m²",
                                     "$F = G\\,\\dfrac{M\\,m}{R^2} \\approx 613$ N"], 5.0, 1.1, [0.55, 0.55, 0.95]))
FIGURES["x4_corrige"] = fig(chaine(["$P = F \\approx 613$ N", "$g = \\dfrac{P}{m} = \\dfrac{613}{450} \\approx 1{,}36$ N/kg"], 5.0, 1.15, [0.55, 0.95])
                            + notes(0, -1.8, [("sur Terre : $9{,}8$ N/kg,", "leg"), ("soit environ $7$ fois plus", "leg")]))


# x5 : actions réciproques Titan / sonde (1 cm pour 400 N)
def deux_corps(xa, ra, coul_a, nom_a, xb, nom_b, Lf, lab_ab, lab_ba, sonde_b=True):
    s = f"\\filldraw[fill={coul_a},draw=otInk!60,line width=0.6pt] ({f(xa)},0) circle ({f(ra)});\n" + noeud(xa, ra * 0.55, nom_a, "leg")
    if sonde_b:
        s += f"\\filldraw[fill=otNavy!25,draw=otInk!80,line width=0.6pt] ({f(xb - 0.15)},-0.15) rectangle ({f(xb + 0.15)},0.15);\n"
    else:
        s += f"\\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] ({f(xb)},0) circle (0.14);\n"
    s += noeud(xb, -0.25, nom_b, "leg", "north")
    s += force(xb, 0, -Lf, 0, "fG") + noeud(xb - Lf / 2, 0.08, lab_ab, "legP", "south")
    s += force(xa, 0, Lf, 0, "fG") + noeud(xa + Lf / 2 - 0.05, -0.08, lab_ba, "legP", "north")
    return s


ECH5 = 400.0
_c = deux_corps(1.2, 1.2, "otOrange!25", "Titan", 5.6, "sonde", F_TI / ECH5, "$\\vec{F}_{\\mathrm{T/S}}$", "$\\vec{F}_{\\mathrm{S/T}}$")
_c += notes(-0.1, -1.4, [("même direction, même norme : $613$ N", LV), ("sens opposés, sur deux objets", LV), ("$1$ cm pour $400$ N ; tailles", "legG"),
                         ("et distance non respectées", "legG")])
FIGURES["x5_corrige"] = fig(_c)
POINTS["x5"] = F_TI / ECH5


# x6 : suspentes, puis sol et poids
def x6():
    s, g, att, bords = descente()
    for a, b in zip(att, (bords[0], bords[3])):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = sqrt(dx * dx + dy * dy)
        s += force(a[0], a[1], 0.9 * dx / n, 0.9 * dy / n, "fT")
    s += noeud(1.3, 2.3, "$\\vec{T}$", "legV") + noeud(1.3, -0.15, "descente", "legN", "north")
    p, gp, L = sonde_posee_poids(4.6, avec_R=True)
    s += p
    return s, gp, L


_s, _g6, _L6 = x6()
_c = _s + notes(-0.2, -0.75, [("suspentes : le long du fil,", LV), ("vers le parachute", LV), ("posée : $R = P \\approx 613$ N", LV),
                              ("$613 \\div 200 \\approx 3{,}1$ cm", LV)])
FIGURES["x6_corrige"] = fig(_c)
POINTS["x6"] = _L6

# x7 : la force selon la distance et la masse (barres : 2,5 cm pour 613 N)
KB = 2.5 / F_TI
_c = barre(0, KB * F_TI, "à la surface : $d = R$", "$613$ N")
_c += barre(-1.0, KB * F_TI / 4, "à l'altitude $R$ : $d = 2R$", "$613 \\div 4 \\approx 153$ N")
_c += barre(-2.0, KB * 2 * F_TI, "sonde de $900$ kg, à la surface", "$1\\,227$ N")
_c += noeud(0, -2.55, "$g = G\\,\\dfrac{M}{R^2}$ : la masse $m$ n'y figure pas", LV, "north west")
FIGURES["x7_corrige"] = fig(_c)
POINTS["x7"] = {"surface": F_TI, "altitude_R": G_U * M_TI * M_SO / (2 * R_TI) ** 2, "double": G_U * M_TI * 2 * M_SO / R_TI ** 2}

# x8 : le programme
_t, _w, _b = tableau([["calcul", "résultat"], ["\\texttt{g}, avant la boucle", "$\\approx 1{,}36$ N/kg"],
                      ["\\texttt{m = 450}", "\\texttt{450 613.5}"], ["\\texttt{m = 900}", "\\texttt{900 1227.0}"]], [3.0, 2.9],
                     verts=((2, 1), (3, 1)))
_c = _t + notes(0, _b - 0.2, [("$1\\,227{,}0 = 2 \\times 613{,}5$ :", LV), ("le poids est proportionnel à la masse", LV), ("valeurs en newtons, pas en kg", LV)])
FIGURES["x8_corrige"] = fig(_c)


# ====================================================================== quiz 1
# a1 : boussole
def boussole(cx=1.2):
    s = f"\\filldraw[fill=otSky!40,draw=otInk!70,line width=0.9pt] ({f(cx)},0) circle (1.15);\n"
    for t, a in (("N", 90), ("E", 0), ("S", 270), ("O", 180)):
        s += noeud(cx + 0.86 * cos(radians(a)), 0.86 * sin(radians(a)), t, "legG")
    s += f"\\filldraw[fill=red!65!black,draw=otInk!80,line width=0.5pt] ({f(cx)},0.6) -- ({f(cx + 0.11)},0) -- ({f(cx - 0.11)},0) -- cycle;\n"
    s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.5pt] ({f(cx)},-0.6) -- ({f(cx + 0.11)},0) -- ({f(cx - 0.11)},0) -- cycle;\n"
    s += f"\\fill[otInk] ({f(cx)},0) circle (0.045);\n"
    return s


_c = boussole() + notes(2.6, 0.5, [("aiguille aimantée,", "legG"), ("posée sur un pivot ;", "legG"), ("personne ne la touche", "legG")])
FIGURES["a1_enonce"] = fig(_c)
_c = doi([("pi", "pivot", 1.0, 1.0, False), ("ai", "aiguille", 3.2, 0, True), ("te", "Terre", 5.4, 1.0, False)],
         [("pi", "ai", True), ("ai", "te", False)])
_c += legende_doi(0.05, -1.0) + notes(0.05, -1.4, [("la Terre agit à distance (tirets) :", LV), ("c'est elle qui oriente l'aiguille", LV)])
FIGURES["a1_corrige"] = fig(_c)


# a2 : fléchette
def cible(cx, cy):
    s = ""
    for r, c in ((0.55, "white"), (0.4, "red!55"), (0.25, "white"), (0.1, "red!55")):
        s += f"\\filldraw[fill={c},draw=otInk!70,line width=0.5pt] ({f(cx)},{f(cy)}) circle ({r});\n"
    return s


def flechette(x, y):
    return (f"\\draw[otInk,line width=1.2pt] ({f(x)},{f(y)}) -- ({f(x + 0.7)},{f(y)});\n"
            f"\\fill[otInk] ({f(x + 0.7)},{f(y - 0.04)}) -- ({f(x + 0.85)},{f(y)}) -- ({f(x + 0.7)},{f(y + 0.04)}) -- cycle;\n"
            f"\\fill[otOrange!80] ({f(x)},{f(y)}) -- ({f(x - 0.18)},{f(y + 0.14)}) -- ({f(x + 0.12)},{f(y)}) -- ({f(x - 0.18)},{f(y - 0.14)}) -- cycle;\n")


_j, _gj = bonhomme(0.4, 0, h=1.7)
_c = _j + f"\\draw[otNavy,line width=1.0pt] (0.4,{f(0.62 * 1.7)}) -- (0.85,{f(0.95 * 1.7)});\n"
_c += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 2pt] (1.0,1.65) .. controls (2.2,1.9) .. (3.0,1.72);\n"
_c += flechette(3.1, 1.68) + cible(5.6, 1.5)
_c += f"\\draw[otInk!70,line width=0.8pt] (5.6,0.95) -- (5.6,0);\n" + sol(-0.2, 6.3, 0, False)
_c += noeud(3.5, 1.35, "fléchette en vol", "leg", "north") + noeud(0.4, -0.1, "joueur", "leg", "north")
FIGURES["a2_enonce"] = fig(_c)
_c = doi([("te", "Terre", 0.9, -1.2, False), ("fl", "fléchette", 3.0, 0, True), ("ai", "air", 5.1, -1.2, False)], [("te", "fl", False), ("fl", "ai", True)])
_c += legende_doi(0.05, -2.1) + notes(0.05, -2.5, [("la main n'y figure plus :", LV), ("elle ne touche plus la fléchette", LV)])
FIGURES["a2_corrige"] = fig(_c)

# a3 : remorqueur (9 000 N ; 1 cm pour 2 000 N)
A3 = (1.05, 0.38)
TUG = (5.95, 0.3)
F3, ECH3 = 9000, 2000


def remorquage(cor=False):
    s = "\\fill[otSky!60] (-0.2,-0.35) rectangle (6.55,0.12);\n"
    s += "\\filldraw[fill=otNavy!25,draw=otInk!80,line width=0.6pt] (0,0) -- (0.95,0) -- (1.1,0.42) -- (-0.1,0.42) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (0.1,0.42) rectangle (0.6,0.75);\n"
    s += "\\filldraw[fill=otOrange!45,draw=otInk!80,line width=0.6pt] (5.85,0) -- (6.4,0) -- (6.5,0.3) -- (5.85,0.3) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (6.1,0.3) rectangle (6.35,0.52);\n"
    s += f"\\draw[otInk!55,line width=0.6pt] ({f(A3[0])},{f(A3[1])}) -- ({f(TUG[0])},{f(TUG[1])});\n" + pt(*A3)
    s += noeud(A3[0] + 0.02, A3[1] + 0.08, "A", "leg", "south west")
    s += noeud(0, -0.4, "navire", "leg", "north west") + noeud(6.5, -0.4, "remorqueur", "leg", "north east")
    if cor:
        dx, dy = TUG[0] - A3[0], TUG[1] - A3[1]
        n = sqrt(dx * dx + dy * dy)
        L = F3 / ECH3
        s += f"\\draw[fA] ({f(A3[0])},{f(A3[1])}) -- ({f(A3[0] + L * dx / n)},{f(A3[1] + L * dy / n)});\n"
        s += noeud(3.3, 0.5, "$\\vec{F}_{\\mathrm{câble/navire}}$", "legO", "south")
        s += notes(0, -0.95, [("$L = 9\\,000 \\div 2\\,000 = 4{,}5$ cm", LV), ("depuis A, le long du câble", LV)])
    else:
        s += noeud(3.5, 0.45, "câble", "legG", "south")
    return s


FIGURES["a3_enonce"] = fig(remorquage())
FIGURES["a3_corrige"] = fig(remorquage(True))
POINTS["a3"] = {"L": F3 / ECH3, "cable": sqrt((TUG[0] - A3[0]) ** 2 + (TUG[1] - A3[1]) ** 2)}

# a4 : qui agit ?
_t, _w, _b = tableau([["situation", "auteur : type d'action"], ["voile", "le vent : contact"], ["parachutiste", "la Terre : à distance"],
                      ["cheveux", "le peigne : à distance"], ["barque", "l'amarre : contact"]], [2.45, 4.05], verts=((1, 1), (2, 1), (3, 1), (4, 1)))
FIGURES["a4_corrige"] = fig(_t)

# a5 : laisse (30 N ; 1 cm pour 10 N)
C5 = (2.0, 0.87)
MAIN5 = (-1.0, 2.4)
F5, ECH5b = 30, 10


def chien(cor=False):
    s = sol(-1.2, 3.0, 0, False)
    s += "\\filldraw[fill=otOrange!35,draw=otInk!80,line width=0.6pt] (1.15,0.6) ellipse (0.8 and 0.3);\n"
    for x in (0.6, 0.8, 1.45, 1.65):
        s += f"\\draw[otInk!80,line width=1.0pt] ({x},0.4) -- ({x},0);\n"
    s += "\\draw[otInk!80,line width=0.9pt] (0.37,0.7) -- (0.15,0.98);\n"
    s += "\\draw[otInk!80,line width=4.2pt] (1.85,0.75) -- (2.2,1.02);\n"
    s += "\\draw[otOrange!35,line width=3.0pt] (1.85,0.75) -- (2.2,1.02);\n"
    s += "\\filldraw[fill=otOrange!35,draw=otInk!80,line width=0.6pt] (2.35,1.15) circle (0.22);\n"
    s += "\\fill[otInk] (2.42,1.22) circle (0.025);\n\\fill[otInk] (2.56,1.1) circle (0.035);\n"
    s += f"\\draw[otInk!55,line width=0.7pt] ({f(C5[0])},{f(C5[1])}) -- ({f(MAIN5[0])},{f(MAIN5[1])});\n" + pt(*C5)
    s += f"\\filldraw[fill=otOrange!20,draw=otInk!70,line width=0.6pt] ({f(MAIN5[0])},{f(MAIN5[1])}) circle (0.12);\n"
    s += noeud(C5[0] + 0.1, C5[1] - 0.1, "C", "leg", "north west") + noeud(MAIN5[0] - 0.15, MAIN5[1], "main", "leg", "east")
    if cor:
        dx, dy = MAIN5[0] - C5[0], MAIN5[1] - C5[1]
        n = sqrt(dx * dx + dy * dy)
        L = F5 / ECH5b
        s += f"\\draw[fT] ({f(C5[0])},{f(C5[1])}) -- ({f(C5[0] + L * dx / n)},{f(C5[1] + L * dy / n)});\n"
        s += noeud(1.0, 1.55, "$\\vec{F}_{\\mathrm{laisse/chien}}$", LV, "south west")
        s += notes(-1.2, -0.2, [("depuis C, le long de la laisse", LV), ("$30 \\div 10 = 3{,}0$ cm", LV)])
    return s


FIGURES["a5_enonce"] = fig(chien())
FIGURES["a5_corrige"] = fig(chien(True))
POINTS["a5"] = {"L": F5 / ECH5b, "laisse": sqrt((MAIN5[0] - C5[0]) ** 2 + (MAIN5[1] - C5[1]) ** 2)}


# ====================================================================== quiz 2
# b1 : fusée et gaz
def fusee(cor=False):
    s = "\\filldraw[fill=otOrange!60,draw=otOrange!80!black,line width=0.5pt] (0.85,0.8) -- (1.25,0.8) -- (1.38,0.15) -- (1.05,-0.35) -- (0.72,0.15) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!80,line width=0.7pt] (0.8,0.8) rectangle (1.3,3.0);\n"
    s += "\\filldraw[fill=red!55,draw=otInk!80,line width=0.6pt] (0.8,3.0) -- (1.05,3.5) -- (1.3,3.0) -- cycle;\n"
    s += "\\filldraw[fill=otNavy!35,draw=otInk!80,line width=0.6pt] (0.8,0.8) -- (0.55,0.8) -- (0.8,1.3) -- cycle (1.3,0.8) -- (1.55,0.8) -- (1.3,1.3) -- cycle;\n"
    if cor:
        s += force(1.05, 0.8, 0, 1.2, "fA") + force(1.05, 0.8, 0, -1.2, "fN")
        s += noeud(0.5, 1.6, "$\\vec{F}_{\\mathrm{gaz/fusée}}$", "legO", "east") + noeud(0.6, -0.15, "$\\vec{F}_{\\mathrm{fusée/gaz}}$", "legN", "east")
        s += notes(1.75, 2.6, [("même norme,", LV), ("sens opposés :", LV), ("les gaz poussent", LV), ("la fusée vers le haut", LV)])
    else:
        s += noeud(1.45, 2.2, "fusée", "leg", "west") + noeud(1.5, 0.2, "gaz éjectés", "leg", "west")
    return s


FIGURES["b1_enonce"] = fig(fusee())
FIGURES["b1_corrige"] = fig(fusee(True))

# b2 : distance triplée (barres)
_c = barre(0, 4.5, "distance $d$ : force $F$", "$F$")
_c += barre(-1.0, 4.5 / 9, "distance $3d$", "$F \\div 9$")
_c += noeud(0, -1.55, "$(3d)^2 = 9\\,d^2$ : la force est divisée par $9$", LV, "north west")
FIGURES["b2_corrige"] = fig(_c)

# b3 : Jupiter et Europe
M_J, M_EU, D_JE = 1.90e27, 4.80e22, 6.71e8
F_JE = G_U * M_J * M_EU / D_JE ** 2
POINTS["b3"] = F_JE


def jupiter(cor=False):
    s = "\\filldraw[fill=otOrange!25,draw=otInk!60,line width=0.6pt] (1.2,0) circle (1.2);\n"
    for y in (-0.6, 0.15, 0.7):
        w = sqrt(1.44 - y * y)
        s += f"\\draw[otOrange!70!black,line width=1.2pt,opacity=0.5] ({f(1.2 - w + 0.05)},{f(y)}) -- ({f(1.2 + w - 0.05)},{f(y)});\n"
    s += pt(1.2, 0) + f"\\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (5.6,0) circle (0.14);\n"
    s += noeud(1.2, 0.4, "Jupiter", "leg") + noeud(5.6, 0.22, "Europe", "leg", "south")
    s += "\\draw[rappel] (1.2,-0.05) -- (1.2,-1.55) (5.6,-0.2) -- (5.6,-1.55);\n\\draw[cote] (1.2,-1.45) -- (5.6,-1.45);\n"
    s += noeud(3.4, -1.5, "$d = 6{,}71 \\times 10^{8}$ m", "leg", "north")
    if cor:
        s += force(5.6, 0, -1.4, 0, "fG") + noeud(4.9, -0.08, "$\\vec{F}_{\\mathrm{J/E}}$", "legP", "north")
        s += force(1.2, 0, 1.4, 0, "fG") + noeud(1.75, -0.08, "$\\vec{F}_{\\mathrm{E/J}}$", "legP", "north")
        s += notes(-0.1, -2.05, [("$F \\approx 1{,}35 \\times 10^{22}$ N", LV), ("tailles et distance non respectées", "legG")])
    else:
        s += noeud(-0.1, -2.05, "tailles et distance non respectées", "legG", "north west")
    return s


FIGURES["b3_enonce"] = fig(jupiter())
FIGURES["b3_corrige"] = fig(jupiter(True))

# b4 : sonde au-dessus de Vénus
M_VE, R_VE, H_VE, M_SV = 4.87e24, 6050e3, 250e3, 1200
F_VE = G_U * M_VE * M_SV / (R_VE + H_VE) ** 2
POINTS["b4"] = F_VE


def venus(cor=False):
    s = "\\filldraw[fill=otOrange!30,draw=otInk!60,line width=0.6pt] (1.4,0) circle (1.3);\n" + pt(1.4, 0)
    s += "\\draw[otInk!70,line width=0.7pt] (1.4,0) -- (1.4,1.3);\n" + noeud(1.3, 0.62, "$R$", "leg", "east")
    s += "\\filldraw[fill=otNavy!35,draw=otInk!80,line width=0.5pt] (1.29,1.69) rectangle (1.51,1.85);\n"
    s += "\\draw[cote] (1.4,1.32) -- (1.4,1.67);\n" + noeud(1.6, 1.5, "altitude", "leg", "west")
    s += noeud(1.4, -0.1, "centre", "leg", "north") + noeud(1.6, 1.95, "sonde", "leg", "south west")
    s += noeud(-0.1, -1.45, "tailles et altitude non respectées", "legG", "north west")
    if cor:
        s += "\\draw[rappel,dash pattern=on 2pt off 1.5pt] (1.45,0) -- (3.45,0) (1.55,1.77) -- (3.45,1.77);\n\\draw[coteV] (3.35,0.02) -- (3.35,1.75);\n"
        s += noeud(3.45, 0.88, "$d = 6\\,300$ km", LV, "west")
        s += notes(-0.1, -1.95, [("$d = 6{,}30 \\times 10^{6}$ m ; $d^2 \\approx 3{,}97 \\times 10^{13}$", LV), ("$F \\approx 9{,}8 \\times 10^{3}$ N", LV)])
    return s


FIGURES["b4_enonce"] = fig(venus())
FIGURES["b4_corrige"] = fig(venus(True))


# b5 : marteau et clou (2 000 N ; 1 cm pour 2 000 N)
def marteau(cor=False):
    s = "\\filldraw[fill=otOrange!30!brown!45,draw=otInk!70,line width=0.6pt] (0,-0.7) rectangle (3.0,0);\n"
    s += "\\draw[otInk!45,line width=1.6pt] (1.5,-0.4) -- (1.5,0.92);\n\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.5pt] (1.28,0.92) rectangle (1.72,1.0);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.7pt] (0.95,1.0) rectangle (2.05,1.5);\n"
    s += "\\filldraw[fill=otOrange!30!brown!55,draw=otInk!70,line width=0.6pt] (2.05,1.15) rectangle (4.6,1.35);\n"
    if cor:
        L = 2000 / 2000
        s += force(1.5, 1.0, 0, -L, "fA") + force(1.5, 1.0, 0, L, "fN")
        s += noeud(1.62, 0.45, "$\\vec{F}_{\\mathrm{M/C}}$", "legO", "west") + noeud(1.38, 1.8, "$\\vec{F}_{\\mathrm{C/M}}$", "legN", "east")
        s += notes(-0.1, -0.85, [("M : marteau ; C : clou ; $1$ cm pour $2\\,000$ N", "legG"), ("même norme, sens opposés,", LV), ("sur deux objets différents", LV)])
    else:
        s += noeud(1.5, 1.55, "marteau", "leg", "south") + noeud(1.6, 0.45, "clou", "leg", "west") + noeud(1.5, -0.75, "planche", "leg", "north")
    return s


FIGURES["b5_enonce"] = fig(marteau())
FIGURES["b5_corrige"] = fig(marteau(True))

# ====================================================================== quiz 3
# c1 : valise
FIGURES["c1_corrige"] = fig(chaine(["$m = 23$ kg ; $g = 9{,}8$ N/kg", "$P = m\\,g = 23 \\times 9{,}8 \\approx 225$ N"], 5.0, 1.1)
                            + notes(0, -1.7, [("masse en kg, poids en N", LV)]))

# c2 : pot de fleurs suspendu (3,0 kg ; 1 cm pour 25 N)
M_POT, ECH_POT = 3.0, 25.0
A_POT, G_POT = (1.5, 2.0), (1.5, 0.95)


def pot(cor=False):
    s = "\\fill[otInk!15] (0.3,4.0) rectangle (2.7,4.2);\n\\draw[otInk!75,line width=0.8pt] (0.3,4.0) -- (2.7,4.0);\n"
    s += "\\draw[otInk!60,line width=0.7pt] (1.5,4.0) -- (1.5,2.0);\n"
    s += "\\draw[otInk!80,line width=0.8pt] (0.92,1.45) .. controls (0.95,2.05) and (2.05,2.05) .. (2.08,1.45);\n"
    s += "\\filldraw[fill=otOrange!50,draw=otInk!80,line width=0.7pt] (1.05,0.4) -- (1.95,0.4) -- (2.12,1.45) -- (0.88,1.45) -- cycle;\n"
    s += "\\fill[brown!60] (0.92,1.33) rectangle (2.08,1.43);\n" + pt(*A_POT)
    s += noeud(A_POT[0] + 0.1, A_POT[1] + 0.12, "A", "leg", "south west")
    if cor:
        L = M_POT * G_T / ECH_POT
        s += f"\\draw[fT] ({f(A_POT[0])},{f(A_POT[1])}) -- ({f(A_POT[0])},{f(A_POT[1] + L)});\n"
        s += force(G_POT[0], G_POT[1], 0, -L, "fP") + noeud(G_POT[0] - 0.08, G_POT[1] + 0.05, "G", "leg", "south east")
        s += noeud(1.62, A_POT[1] + L - 0.3, "$\\vec{T}$", LV, "west") + noeud(1.62, G_POT[1] - L + 0.3, "$\\vec{P}$", "legR", "west")
        s += notes(2.5, 1.4, [("$\\vec{T}$ part de A,", LV), ("pas de G", LV), ("$1$ cm pour $25$ N", "legG")])
    else:
        s += noeud(1.6, 3.2, "corde", "leg", "west") + noeud(2.15, 1.75, "anse", "leg", "west")
    return s


FIGURES["c2_enonce"] = fig(pot())
FIGURES["c2_corrige"] = fig(pot(True))
POINTS["c2"] = {"L": M_POT * G_T / ECH_POT, "plafond": 4.0, "A": A_POT}


# c3 : dynamomètre (34,3 N)
def dynamometre():
    s = "\\fill[otInk!15] (0.4,3.6) rectangle (2.0,3.8);\n\\draw[otInk!75,line width=0.8pt] (0.4,3.6) -- (2.0,3.6);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (1.2,3.6) -- (1.2,3.25);\n"
    s += "\\filldraw[fill=otNavy!15,draw=otInk!80,line width=0.7pt,rounded corners=2pt] (0.55,2.05) rectangle (1.85,3.25);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (0.65,2.42) rectangle (1.75,2.88);\n" + noeud(1.2, 2.65, "$34{,}3$ N", "cel")
    s += "\\draw[otInk!70,line width=0.8pt] (1.2,2.05) -- (1.2,1.7);\n"
    s += "\\filldraw[fill=brown!35,draw=otInk!80,line width=0.7pt] (1.2,1.7) .. controls (0.6,1.55) and (0.55,0.0) .. (1.2,0.0) .. controls (1.85,0.0) and (1.8,1.55) .. (1.2,1.7);\n"
    s += noeud(1.95, 2.65, "dynamomètre", "leg", "west") + noeud(1.9, 0.85, "sac", "leg", "west")
    return s


FIGURES["c3_enonce"] = fig(dynamometre())
FIGURES["c3_corrige"] = fig(chaine(["$P = 34{,}3$ N (affiché)", "$m = \\dfrac{P}{g}$", "$m = \\dfrac{34{,}3}{9{,}8} = 3{,}5$ kg"], 4.6, 1.15, [0.55, 0.95, 0.95]))

# c4 : quatre forces
_t, _w, _b = tableau([["force", "appliquée…", "sens"],
                      ["poids de\\\\l'enceinte", "au centre de\\\\gravité G", "bas"],
                      ["étagère sur\\\\l'enceinte", "au centre de la\\\\surface de contact", "haut"],
                      ["câble sur\\\\le lustre", "au point\\\\d'attache", "haut"],
                      ["enceinte sur\\\\l'étagère", "à l'étagère", "bas"]], [2.2, 3.1, 1.1], h=1.0,
                     verts=tuple((i, j) for i in range(1, 5) for j in (1, 2)))
FIGURES["c4_corrige"] = fig(_t)

# c5 : longueurs des flèches (1 cm pour 5 N)
C5_M = [0.5, 3.0, 4.5]
_lignes = [["$m$ (kg)", "$P$ (N)", "\\texttt{L} (cm)"]]
for _m in C5_M:
    _P = round(_m * G_T, 1)
    _lignes.append([f"${fr(_m)}$", f"${fr(_P)}$", f"${fr(round(_P / 5, 1))}$"])
_t, _w, _b = tableau(_lignes, [1.6, 1.6, 1.6], verts=((1, 2), (2, 2), (3, 2)))
_c = _t
_c += notes(0, _b - 0.2, [("\\texttt{L = P / ech} : $1$ cm pour $5$ N", LV), ("$P$ en newtons, pas en kg", LV)])
FIGURES["c5_corrige"] = fig(_c)
POINTS["c5"] = [(m, round(m * G_T, 1), round(round(m * G_T, 1) / 5, 1)) for m in C5_M]
