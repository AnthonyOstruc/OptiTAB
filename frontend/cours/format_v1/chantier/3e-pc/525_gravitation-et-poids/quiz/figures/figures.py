# -*- coding: utf-8 -*-
r"""Figures du quiz « Gravitation et poids » (physique-chimie 3e, notion 525).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : le poids part de G, vertical, vers le centre de l'astre ; les deux forces d'une interaction
gravitationnelle sont sur la droite des centres, opposées et de même longueur ; une force de câble part du point
d'attache ; longueurs = valeur / échelle (constantes ci-dessous, relues par verif_quiz.py) ; une couleur par force.
Énoncés sans vert ; largeur ≤ 7 cm ; aucun texte posé sur un trait. Vert foncé = réponses, orange = erreurs.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig525_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
personnage, echelle = _cours.personnage, _cours.echelle

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"
CR, CB, CO, CN = "red!70!black", "blue!65!black", "otOrange", "otNavy"   # poids / attraction, autre attraction, câble, vitesse
TERRE, LUNE, SOL_L = "blue!18", "black!16", "black!12"

# ---------------------------------------------------------------- données relues par verif_quiz.py
G_T, G_L, G_M, G_J = 9.8, 1.6, 3.7, 24.8          # N/kg (valeurs du cours)
GRAV = 6.67e-11
HUBBLE = {"m": 1.1e4, "d": 6.91e6, "mT": 5.97e24}  # kg, m, kg
A5 = {"m": 0.60, "ech": 4, "ball": (1.9, None)}    # ballon de basket : kg, N par cm
B2 = {"m_g": 190}
B3 = {"P": 29.4}
B4 = [("Le sac de 3 kg sur la Lune", 3, G_L, "sac, Lune"), ("La caisse de 2 kg sur Mars", 2, G_M, "caisse, Mars"),
      ("La gourde de 0,8 kg sur la Terre", 0.8, G_T, "gourde, Terre"), ("Le casque de 0,4 kg sur Jupiter", 0.4, G_J, "casque, Jupiter")]
B5 = {"m": 60, "ech": 200}                          # station météo : kg, N par cm
C3 = {"max": 300, "m": 8}
C4 = {"vide_t": 4.5, "sable": 1300}
C5 = {"m": 600, "max": 10500, "ech": 3000, "lourd": 1100, "leger": 950}
X = {"m": 140, "bras": 104, "ech": 80}              # robot lunaire : kg ; poids maximal soulevé (N) ; N par cm
X8 = {"A": ("G", X["m"] / X["ech"]), "B": ("contact", X["m"] * G_L / X["ech"]), "C": ("G", X["m"] * G_L / X["ech"])}


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def point(x, y, r=0.06, col="otInk!85"):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle ({r});\n"


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def fo(x, y, L, ang, col, lab="", st="leg", anc="west", dx=0.1, dy=0.0):
    """Force : point d'application (x, y), longueur L (cm), angle (degrés), couleur, étiquette à la pointe."""
    a = math.radians(ang)
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    s = point(x, y, 0.06, col) + f"\\draw[{col},line width=1.4pt,-{{Stealth[length=2.6mm]}}] ({f(x)},{f(y)}) -- ({f(x2)},{f(y2)});\n"
    if lab:
        s += noeud(x2 + dx, y2 + dy, lab, st, anc)
    return s


def coche(x, y):
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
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


def boite(x, y, w, t, vert=False, h=0.56):
    """Boîte de calcul centrée en (x, y)."""
    if vert:
        st, cad = f"cel,text={VD}", f"fill=otGreen!16,draw={VD}"
    else:
        st, cad = "cel", "fill=otSky,draw=otInk!45"
    return (f"\\filldraw[{cad},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle ({f(x + w / 2)},{f(y + h / 2)});\n"
            + noeud(x, y, t, st))


def chaine(x, y, items, ops, fl=1.3):
    """Boîtes (texte, largeur, vert) reliées par des flèches ; l'opération est écrite au-dessus de chaque flèche."""
    s, xc = "", x
    for i, (t, w, v) in enumerate(items):
        s += boite(xc + w / 2, y, w, t, v)
        xc += w
        if i < len(ops):
            s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(xc + 0.08)},{f(y)}) -- ({f(xc + fl - 0.08)},{f(y)});\n"
            s += noeud(xc + fl / 2, y + 0.1, ops[i], LN, "south")
            xc += fl
    return s


def astre(x, y, r, col, nom="", st=LG, anc="north", dy=-0.05):
    s = f"\\fill[{col}] ({f(x)},{f(y)}) circle ({r});\n"
    if nom:
        s += noeud(x, y - r + dy if anc == "north" else y, nom, st, anc)
    return s


def satellite(x, y, k=1.0):
    """Satellite : corps carré, deux panneaux verticaux (haut et bas)."""
    c = 0.14 * k
    s = f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] ({f(x - c)},{f(y - c)}) rectangle ({f(x + c)},{f(y + c)});\n"
    for sg in (1, -1):
        y0, y1 = y + sg * (c + 0.06 * k), y + sg * (c + 0.52 * k)
        s += f"\\draw[otInk!60,line width=0.5pt] ({f(x)},{f(y + sg * c)}) -- ({f(x)},{f(y0)});\n"
        s += f"\\filldraw[fill=blue!25,draw=blue!50!black,line width=0.4pt] ({f(x - 0.1 * k)},{f(min(y0, y1))}) rectangle ({f(x + 0.1 * k)},{f(max(y0, y1))});\n"
    return s


def robot(x0, y0, k=1.0, bras=True):
    """Robot à six roues (trois visibles). Renvoie (tikz, G, point de contact de la roue du milieu)."""
    s = ""
    if bras:
        s += f"\\draw[otInk!70,line width={f(1.6 * k)}pt,line cap=round,line join=round] ({f(x0 + 0.12 * k)},{f(y0 + 0.7 * k)}) -- ({f(x0 - 0.22 * k)},{f(y0 + 1.0 * k)}) -- ({f(x0 - 0.42 * k)},{f(y0 + 0.72 * k)});\n"
    s += f"\\draw[otInk!70,line width={f(1.4 * k)}pt] ({f(x0 + 1.0 * k)},{f(y0 + 0.78 * k)}) -- ({f(x0 + 1.0 * k)},{f(y0 + 1.25 * k)});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.5pt] ({f(x0 + 0.86 * k)},{f(y0 + 1.22 * k)}) rectangle ({f(x0 + 1.2 * k)},{f(y0 + 1.42 * k)});\n"
    s += f"\\filldraw[fill=otOrange!35,draw=otInk!75,line width=0.6pt,rounded corners=1.5pt] ({f(x0 + 0.02 * k)},{f(y0 + 0.33 * k)}) rectangle ({f(x0 + 1.28 * k)},{f(y0 + 0.78 * k)});\n"
    for xr in (0.2, 0.65, 1.1):
        s += f"\\filldraw[fill=otInk!70,draw=otInk!85,line width=0.5pt] ({f(x0 + xr * k)},{f(y0 + 0.16 * k)}) circle ({f(0.16 * k)});\n"
        s += f"\\fill[otInk!25] ({f(x0 + xr * k)},{f(y0 + 0.16 * k)}) circle ({f(0.05 * k)});\n"
    return s, (x0 + 0.65 * k, y0 + 0.555 * k), (x0 + 0.65 * k, y0)


def sol_lunaire(x0, x1, y=0.0, ep=0.3):
    return (f"\\fill[{SOL_L}] ({f(x0)},{f(y - ep)}) rectangle ({f(x1)},{f(y)});\n"
            f"\\draw[black!45,line width=0.7pt] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n")


def sol(x0, x1, y=0.0):
    return f"\\fill[brown!22] ({f(x0)},{f(y - 0.25)}) rectangle ({f(x1)},{f(y)});\n"


def station(x, y):
    """Station météo : boîtier sur trépied, mât et anémomètre. Pieds au sol (y). Renvoie (tikz, G)."""
    s = f"\\draw[otInk!70,line width=0.9pt] ({f(x - 0.35)},{f(y)}) -- ({f(x - 0.12)},{f(y + 0.55)}) ({f(x + 0.35)},{f(y)}) -- ({f(x + 0.12)},{f(y + 0.55)});\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({f(x + 0.25)},{f(y + 0.85)}) -- ({f(x + 0.25)},{f(y + 1.35)});\n"
    s += f"\\draw[otInk!70,line width=0.7pt] ({f(x + 0.05)},{f(y + 1.35)}) -- ({f(x + 0.45)},{f(y + 1.35)});\n"
    s += f"\\fill[otInk!60] ({f(x + 0.05)},{f(y + 1.35)}) circle (0.05) ({f(x + 0.45)},{f(y + 1.35)}) circle (0.05);\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt,rounded corners=1.5pt] ({f(x - 0.4)},{f(y + 0.55)}) rectangle ({f(x + 0.4)},{f(y + 0.95)});\n"
    for k in range(3):
        yy = y + 0.63 + 0.12 * k
        s += f"\\draw[otInk!40,line width=0.5pt] ({f(x - 0.3)},{f(yy)}) -- ({f(x + 0.3)},{f(yy)});\n"
    return s, (x, y + 0.75)


def dynamometre(x, ytop, lecture=None):
    """Dynamomètre suspendu à un support (ytop) ; crochet en bas. Renvoie (tikz, y du crochet)."""
    s = f"\\fill[otInk!20] ({f(x - 0.6)},{f(ytop)}) rectangle ({f(x + 0.6)},{f(ytop + 0.15)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({f(x)},{f(ytop)}) -- ({f(x)},{f(ytop - 0.2)});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,rounded corners=2pt] ({f(x - 0.2)},{f(ytop - 1.7)}) rectangle ({f(x + 0.2)},{f(ytop - 0.2)});\n"
    for k in range(6):
        yy = ytop - 0.35 - 0.25 * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(x - 0.2)},{f(yy)}) -- ({f(x - 0.06)},{f(yy)});\n"
    s += f"\\fill[red!70!black] ({f(x - 0.18)},{f(ytop - 1.12)}) rectangle ({f(x + 0.18)},{f(ytop - 1.07)});\n"
    yc = ytop - 2.0
    s += f"\\draw[otInk!70,line width=0.8pt] ({f(x)},{f(ytop - 1.7)}) -- ({f(x)},{f(yc)});\n"
    if lecture:
        s += rappel(x + 0.2, ytop - 1.1, x + 0.6, ytop - 1.1) + noeud(x + 0.65, ytop - 1.1, lecture, LN, "west")
    return s, yc


def helico(x, y):
    """Hélicoptère vu de côté, centre de la cabine en (x, y). Renvoie (tikz, point d'attache du câble)."""
    s = f"\\draw[otNavy!70,line width=2.6pt,line cap=round] ({f(x + 0.55)},{f(y + 0.08)}) -- ({f(x + 1.85)},{f(y + 0.22)});\n"
    s += f"\\draw[otNavy!70,line width=1.0pt] ({f(x + 1.85)},{f(y - 0.05)}) -- ({f(x + 1.85)},{f(y + 0.5)});\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otNavy!80,line width=0.7pt] ({f(x)},{f(y)}) ellipse (0.75 and 0.36);\n"
    s += f"\\fill[blue!12] ({f(x - 0.68)},{f(y + 0.02)}) arc[start angle=180,end angle=95,x radius=0.68,y radius=0.3] -- ({f(x - 0.15)},{f(y + 0.02)}) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=1.0pt] ({f(x)},{f(y + 0.36)}) -- ({f(x)},{f(y + 0.56)});\n"
    s += f"\\draw[otInk!70,line width=1.2pt] ({f(x - 1.3)},{f(y + 0.56)}) -- ({f(x + 1.3)},{f(y + 0.56)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({f(x - 0.45)},{f(y - 0.3)}) -- ({f(x - 0.5)},{f(y - 0.52)}) ({f(x + 0.4)},{f(y - 0.3)}) -- ({f(x + 0.45)},{f(y - 0.52)});\n"
    s += f"\\draw[otInk!70,line width=1.1pt,line cap=round] ({f(x - 0.75)},{f(y - 0.52)}) -- ({f(x + 0.7)},{f(y - 0.52)});\n"
    return s, (x, y - 0.36)


def bloc(x, yc, w=1.1, h=0.62):
    return f"\\filldraw[fill=black!25,draw=otInk!75,line width=0.7pt] ({f(x - w / 2)},{f(yc - h / 2)}) rectangle ({f(x + w / 2)},{f(yc + h / 2)});\n"


def ballon(x, y, r=0.17):
    s = f"\\filldraw[fill=otOrange!80,draw=otOrange!50!black,line width=0.5pt] ({f(x)},{f(y)}) circle ({r});\n"
    s += f"\\draw[otOrange!40!black,line width=0.4pt] ({f(x - r)},{f(y)}) -- ({f(x + r)},{f(y)}) ({f(x)},{f(y - r)}) -- ({f(x)},{f(y + r)});\n"
    return s


def barres(lignes, k, x_lab=0.0, h=0.32, pas=0.5):
    """Barres horizontales (étiquette, valeur, texte de valeur, vert) ; la première en haut."""
    s = ""
    n = len(lignes)
    for i, (lab, v, tv, vert) in enumerate(lignes):
        y = pas * (n - 1 - i)
        col = "otGreen!45" if vert else "otNavy!35"
        s += noeud(x_lab - 0.08, y, lab, "leg", "east")
        s += f"\\fill[{col}] ({f(x_lab)},{f(y - h / 2)}) rectangle ({f(x_lab + v * k)},{f(y + h / 2)});\n"
        s += noeud(x_lab + v * k + 0.08, y, tv, LV if vert else LN, "west")
    s += f"\\draw[otInk!70,line width=0.6pt] ({f(x_lab)},{f(-0.3)}) -- ({f(x_lab)},{f(pas * (n - 1) + 0.3)});\n"
    return s


# ====================================================================== quiz 1 : interaction gravitationnelle, poids
def a1():
    s = astre(0, 0, 0.6, TERRE, "Terre", LB)
    xs = 4.6
    s += satellite(xs, 0) + noeud(xs, -0.85, "satellite", LG, "north")
    s += f"\\draw[otInk!40,line width=0.5pt,dashed] (0.7,0) -- ({f(xs - 0.25)},0);\n"
    s += fo(xs, 0, 1.2, 180, CR, "$\\vec{F}_{T/S}$", LR, "south", dx=0.45, dy=0.1)
    s += fo(0, 0, 1.2, 0, CB, "$\\vec{F}_{S/T}$", LB, "south", dx=-0.15, dy=0.1)
    s += notes_coche(-0.6, -1.45, [("à distance et attractive :", LV), ("forces opposées, de même valeur", LV)])
    return fig(s)


def a2():
    s = f"\\draw[brown!55!black,line width=4pt,line cap=round] (0,2.3) -- (3.2,2.05);\n"
    s += "\\fill[green!40!black!60] (0.7,2.45) ellipse (0.32 and 0.13) (2.6,2.25) ellipse (0.3 and 0.12);\n".replace("green!40!black!60", "olive!70")
    xg, yg = 1.8, 1.25
    s += f"\\draw[brown!55!black,line width=1.2pt] (1.8,2.14) -- (1.8,1.72);\n"
    s += f"\\fill[yellow!55!orange!70] (1.8,1.25) ellipse (0.34 and 0.44);\n"
    s += point(1.8, 1.72, 0.05, "otOrange") + rappel(1.86, 1.7, 2.3, 1.55) + noeud(2.33, 1.55, "tige", LO, "west")
    s += fo(xg, yg, 1.2, -90, CR, "$\\vec{P}$", LR, "west")
    s += f"\\fill[otInk] ({f(xg)},{f(yg)}) circle (0.05);\n" + rappel(1.74, 1.22, 1.0, 1.0) + noeud(0.97, 1.0, "G", "leg", "east")
    s += notes_coche(-0.6, -0.3, [("le poids part de G,", LV), ("centre de gravité de la poire", LV)])
    s += notes(-0.6, -1.45, [("la tige agit au point d’attache :", LO), ("c’est une autre force", LO)])
    return fig(s)


def a3():
    lignes = [["changement", "$d^2$", "$F$"],
              ["$m_A \\times 2$", "inchangé", "$F \\times 2$"],
              ["$d \\times 2$", "$d^2 \\times 4$", "$F \\div 4$"],
              ["$d \\div 2$", "$d^2 \\div 4$", "$F \\times 4$"],
              ["$d \\times 3$", "$d^2 \\times 9$", "$F \\div 9$"]]
    t, L, bas = tableau(lignes, [2.4, 1.8, 1.8], verts={(i, 2) for i in range(1, 5)})
    s = t + notes_coche(0.0, bas - 0.2, [("$F = G \\times \\dfrac{m_A \\times m_B}{d^2}$ : la masse au numérateur,", LV),
                                         ("la distance au carré au dénominateur", LV)], pas=0.78)
    return fig(s)


def a4():
    h = HUBBLE
    s = astre(0, 0, 0.7, TERRE)
    s += noeud(0, 0.75, "Terre", LB, "south")
    xh = 2.6
    s += satellite(xh, 0, 0.9) + noeud(xh + 0.25, 0.3, "Hubble", LG, "west")
    s += point(0, 0, 0.05, "otInk")
    s += fo(xh, 0, 1.0, 180, VD, "$\\vec{F}$", LV, "south", dx=0.3, dy=0.08)
    s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0,-1.3) -- ({f(xh)},-1.3);\n"
    s += noeud(xh / 2, -1.36, "$d = 6{,}91 \\times 10^{6}$ m (entre les centres)", "leg", "north")
    s += notes(-1.0, -1.95, [("$m_T \\times m \\approx 6{,}57 \\times 10^{28}$ ; $d^2 \\approx 4{,}77 \\times 10^{13}$", LN)])
    s += notes_coche(-1.0, -2.45, [("$F \\approx 9{,}2 \\times 10^{4}$ N", LV)])
    s += noeud(1.3, -3.4, "tailles et distances non respectées", LG, "north")
    return fig(s)


PARAB = {"x0": 0.6, "y0": 1.75, "xs": 3.4, "ys": 3.2}


def _y_parab(x):
    p = PARAB
    a = (p["y0"] - p["ys"]) / (p["x0"] - p["xs"]) ** 2
    return a * (x - p["xs"]) ** 2 + p["ys"]


def a5(cor=False):
    s = sol(-0.3, 6.5)
    s += personnage(0.25, 0, 1.5, haut="otNavy!60", bras=[(0.5, 1.6), (0.62, 1.68)])
    pts = " -- ".join(f"({f(x)},{f(_y_parab(x))})" for x in [0.6 + 0.1 * i for i in range(51)])
    s += f"\\draw[otInk!45,line width=0.7pt,dashed] {pts};\n"
    s += noeud(3.4, 3.35, "trajectoire du ballon", LG, "south")
    s += "\\fill[otInk!55] (6.05,0) rectangle (6.15,2.9);\n\\draw[otInk!70,line width=1pt] (6.0,2.25) -- (6.0,3.0);\n"
    s += "\\draw[red!60!black,line width=1.3pt] (5.45,2.3) -- (5.98,2.3);\n" + noeud(5.95, 2.15, "panier", LG, "north east")
    xb = 1.9
    yb = _y_parab(xb)
    s += ballon(xb, yb)
    s += noeud(2.12, yb - 0.25, "ballon en vol", LG, "north west")
    if cor:
        L = A5["m"] * G_T / A5["ech"]
        s += fo(xb, yb, L, -90, CR, "$\\vec{P}$", LR, "east", dx=-0.1)
        s += f"\\fill[otInk] ({f(xb)},{f(yb)}) circle (0.04);\n"
        s += echelle(2.8, 1.1, 1.0, "$1$ cm $\\leftrightarrow 4$ N")
        s += notes_coche(-0.3, -0.45, [("en vol aussi : $P = 0{,}60 \\times 9{,}8 \\approx 5{,}9$ N,", LV), ("en G, vertical, vers le bas", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== quiz 2 : masse et poids, autres astres
def b1():
    s = "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (0,0) rectangle (2.4,0.6);\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (0.5,0.12) rectangle (1.9,0.48);\n" + noeud(1.2, 0.3, "$1{,}000$ kg", "leg")
    s += "\\filldraw[fill=yellow!22,draw=otInk!60,line width=0.6pt] (0.6,0.6) rectangle (1.8,2.2);\n"
    s += noeud(1.2, 1.75, "farine", "leg") + noeud(1.2, 1.15, "$1$ kg", LN)
    s += noeud(1.2, -0.08, "balance", LG, "north")
    s += notes(2.65, 2.1, [("kg : unité de masse ;", LN), ("balance : masse", LN)])
    s += notes_coche(2.65, 1.1, [("« $1$ kg » : la masse", LV), ("du paquet", LV)])
    return fig(s)


def b2():
    s = notes(0.0, 1.0, [("$190$ g $= 0{,}190$ kg (diviser par $1\\,000$)", LN)])
    s += chaine(0.0, -0.05, [("$0{,}190$ kg", 1.6, False), ("$\\approx 1{,}9$ N", 1.6, True)], ["$\\times 9{,}8$"])
    s += noeud(0.8, -0.42, "masse", LG, "north") + noeud(3.7, -0.42, "poids", LV, "north")
    s += notes_coche(0.0, -1.0, [("$P = 0{,}190 \\times 9{,}8 = 1{,}862$ N", LV)])
    return fig(s)


def b3():
    d, yc = dynamometre(0.6, 3.0, "$29{,}4$ N")
    s = d + f"\\draw[otInk!70,line width=0.8pt] (0.6,{f(yc)}) -- (0.6,{f(yc - 0.15)});\n"
    s += f"\\filldraw[fill=blue!18,draw=otInk!70,line width=0.6pt] (0.6,{f(yc - 0.15)}) .. controls (1.15,{f(yc - 0.25)}) and (1.05,{f(yc - 0.95)}) .. (0.6,{f(yc - 0.95)}) .. controls (0.15,{f(yc - 0.95)}) and (0.05,{f(yc - 0.25)}) .. cycle;\n"
    s += noeud(0.6, yc - 1.02, "sac de billes", LG, "north")
    s += notes(2.55, 2.55, [("sur Terre : $m = \\dfrac{P}{g}$", LN)])
    s += notes_coche(2.55, 1.6, [("$m = \\dfrac{29{,}4}{9{,}8} = 3$ kg", LV)], pas=0.6)
    return fig(s)


def b4():
    lignes = [(lab, m * g, "$" + fr(m * g, 2 if abs(m * g * 10 - round(m * g * 10)) > 1e-9 else 1) + "$ N", False) for _, m, g, lab in B4]
    s = barres(lignes, 0.35, x_lab=2.2)
    s += notes_coche(0.0, -0.55, [("$4{,}8 < 7{,}4 < 7{,}84 < 9{,}92$ (en N)", LV)])
    s += notes(0.0, -1.1, [("$P = m \\times g$, avec le $g$ de l’astre", LN)])
    return fig(s)


def b5():
    m, k = B5["m"], B5["ech"]
    s = ""
    for i, (nom, g, vert) in enumerate((("Terre", G_T, False), ("Mars", G_M, True), ("Lune", G_L, True))):
        x = 0.55 + 2.25 * i
        st, G = station(x, 0)
        s += f"\\draw[black!45,line width=0.8pt] ({f(x - 0.75)},0) -- ({f(x + 0.75)},0);\n" + st
        P = m * g
        s += fo(G[0], G[1], P / k, -90, CR)
        s += f"\\fill[otInk] ({f(G[0])},{f(G[1])}) circle (0.04);\n"
        s += noeud(x, 1.55, nom, LB, "south")
        s += noeud(G[0] + 0.45, G[1] - P / k, f"${round(P)}$ N", LV if vert else LN, "west")
    s += echelle(0.0, -2.75, 1.0, "$1$ cm $\\leftrightarrow 200$ N")
    s += notes_coche(0.0, -3.2, [("masse : $60$ kg partout ; $P = 60 \\times g$", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : mouvements des astres, situations concrètes
def c1():
    R = 2.2
    s = astre(0, 0, 0.6, TERRE, "Terre", LB)
    s += f"\\draw[otInk!40,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    a = math.radians(45)
    x, y = R * math.cos(a), R * math.sin(a)
    s += satellite(x, y, 0.75)
    s += fo(x, y, 0.95, 225, VD, "$\\vec{F}$", LV, "north west", dx=0.0, dy=-0.02)
    s += fo(x, y, 1.0, 135, CN, "$\\vec{v}$", LN, "south", dy=0.05)
    s += notes(-2.3, -2.45, [("$\\vec{v}$ : vitesse du satellite (tangente)", LN)])
    s += notes_coche(-2.3, -2.95, [("$\\vec{F}$ : attraction de la Terre, vers son", LV), ("centre : elle courbe la trajectoire", LV)])
    return fig(s)


def c2():
    s = astre(0, 0, 0.6, TERRE, "Terre", LB)
    R = 2.3
    s += f"\\draw[otInk!40,line width=0.6pt,dashed] ({f(R * math.cos(math.radians(30)))},{f(R * math.sin(math.radians(30)))}) arc[start angle=30,end angle=150,radius={R}];\n"
    s += astre(0, R, 0.2, LUNE)
    s += f"\\draw[{VD},line width=1.0pt,dash pattern=on 1.5pt off 2pt] (-1.1,{f(R)}) -- (-3.0,{f(R)});\n"
    s += noeud(-3.0, R + 0.12, "sans attraction :\\\\tout droit", LV, "south west")
    s += fo(0, R, 0.85, -90, CR, "$\\vec{F}$", LR, "west")
    s += fo(0, R, 1.0, 180, CN, "", "leg")
    s += noeud(-0.75, R - 0.12, "$\\vec{v}$", LN, "north")
    s += notes(-3.0, -1.2, [("$\\vec{F}$ : attraction de la Terre ; $\\vec{v}$ : vitesse", LN)])
    s += notes_coche(-3.0, -1.7, [("sans $\\vec{F}$ : ligne droite, vitesse constante", LV)])
    return fig(s)


def c3():
    P1 = C3["m"] * G_T
    lignes = [["cartons", "poids total", "$\\leq 300$ N ?"]]
    for n in range(1, 5):
        lignes.append([str(n), f"${fr(n * P1)}$ N", "oui" if n * P1 <= C3["max"] else "non"])
    t, L, bas = tableau(lignes, [1.6, 2.2, 1.9], verts={(3, 0), (3, 1), (3, 2)}, oranges={(4, 0), (4, 1), (4, 2)})
    s = notes(0.0, 0.95, [("un carton : $P = 8 \\times 9{,}8 = 78{,}4$ N", LN)]) + t
    s += notes_coche(0.0, bas - 0.2, [("$3$ cartons au maximum", LV)])
    return fig(s)


def camion(x0, y0):
    s = f"\\filldraw[fill=otOrange!45,draw=otInk!75,line width=0.6pt] ({f(x0 + 3.0)},{f(y0 + 0.35)}) -- ({f(x0 + 3.0)},{f(y0 + 1.25)}) -- ({f(x0 + 3.5)},{f(y0 + 1.25)}) -- ({f(x0 + 3.8)},{f(y0 + 0.8)}) -- ({f(x0 + 3.8)},{f(y0 + 0.35)}) -- cycle;\n"
    s += f"\\fill[blue!15] ({f(x0 + 3.12)},{f(y0 + 0.85)}) rectangle ({f(x0 + 3.45)},{f(y0 + 1.15)});\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.6pt] ({f(x0)},{f(y0 + 0.35)}) rectangle ({f(x0 + 2.9)},{f(y0 + 0.95)});\n"
    s += f"\\fill[yellow!50!brown!60] ({f(x0 + 0.15)},{f(y0 + 0.95)}) .. controls ({f(x0 + 0.9)},{f(y0 + 1.6)}) and ({f(x0 + 2.0)},{f(y0 + 1.6)}) .. ({f(x0 + 2.75)},{f(y0 + 0.95)}) -- cycle;\n"
    for xr in (0.5, 1.2, 3.35):
        s += f"\\filldraw[fill=otInk!75,draw=otInk!90] ({f(x0 + xr)},{f(y0 + 0.2)}) circle (0.2);\n\\fill[otInk!25] ({f(x0 + xr)},{f(y0 + 0.2)}) circle (0.07);\n"
    return s


def c4():
    s = camion(0.3, 0)
    s += rappel(1.45, 1.4, 1.45, 1.85) + noeud(1.45, 1.88, "sable : $1\\,300$ kg", LN, "south")
    s += noeud(2.2, -0.08, "camion à vide : $4{,}5$ t $= 4\\,500$ kg", LN, "north")
    s += notes(0.0, -0.65, [("masses : $4\\,500 + 1\\,300 = 5\\,800$ kg", LN)])
    s += chaine(0.0, -1.55, [("$5\\,800$ kg", 1.7, False), ("$56\\,840$ N", 1.8, True)], ["$\\times 9{,}8$"])
    s += notes_coche(0.0, -2.05, [("additionner les masses, puis calculer $P$", LV)])
    return fig(s)


def c5(cor=False):
    if not cor:
        s, att = helico(2.4, 3.9)
        yb = 1.0
        s += f"\\draw[otInk!75,line width=0.9pt] ({f(att[0])},{f(att[1])}) -- ({f(att[0])},{f(yb + 0.31)});\n"
        s += bloc(2.4, yb)
        s += noeud(2.3, 2.3, "câble", LG, "east")
        s += noeud(3.05, yb, "bloc de béton", LG, "west")
        s += sol(0.0, 5.4, -0.3)
        return fig(s)
    k = C5["ech"]
    P = C5["m"] * G_T
    xb, yb = 1.2, 0.0
    s = f"\\draw[otInk!60,line width=0.9pt] ({f(xb)},0.31) -- ({f(xb)},2.7);\n" + bloc(xb, yb)
    s += fo(xb, 0.31, P / k, 90, CO, "$\\vec{T}$ (câble)", LO, "west")
    s += fo(xb, yb, P / k, -90, CR, "$\\vec{P}$ (poids)", LR, "west")
    s += f"\\fill[otInk] ({f(xb)},{f(yb)}) circle (0.04);\n" + rappel(1.1, -0.06, 0.35, -0.55) + noeud(0.32, -0.6, "G", "leg", "east")
    s += echelle(2.3, 2.6, 1.0, "$1$ cm $\\leftrightarrow 3\\,000$ N")
    s += notes(2.3, 1.75, [("immobile : $T = P$", LN), ("$P = 600 \\times 9{,}8 = 5\\,880$ N", LN)])
    s += notes_coche(2.3, 0.75, [("$5\\,880$ N $< 10\\,500$ N :", LV), ("le câble tient", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ====================================================================== épreuve : le robot lunaire
def x_contexte():
    s = sol_lunaire(-0.2, 6.3)
    s += "\\fill[black!20] (4.6,-0.02) ellipse (0.55 and 0.08);\n"
    r, G, _ = robot(1.6, 0, 1.2)
    s += r + noeud(2.4, 1.85, "robot", LN, "south")
    s += astre(5.3, 2.6, 0.32, TERRE)
    s += noeud(5.3, 2.2, "la Terre, au loin", LG, "north")
    s += noeud(3.05, -0.36, "sol lunaire", LG, "north")
    s += noeud(3.05, -0.84, "(tailles et distances non respectées)", LG, "north")
    return fig(s)


def x1():
    s = astre(0, 0, 0.6, LUNE, "Lune", LG)
    xr = 4.5
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({f(xr - 0.25)},-0.3) -- ({f(xr - 0.12)},0.3) -- ({f(xr + 0.12)},0.3) -- ({f(xr + 0.25)},-0.3) -- cycle;\n"
    s += noeud(xr, -0.4, "vaisseau et robot", LG, "north")
    s += f"\\draw[otInk!40,line width=0.5pt,dashed] (0.7,0) -- ({f(xr - 0.3)},0);\n"
    s += fo(xr, 0, 1.2, 180, VD, "$\\vec{F}_{L/R}$", LV, "south", dx=0.45, dy=0.1)
    s += fo(0, 0, 1.2, 0, CB, "$\\vec{F}_{R/L}$", LB, "south", dx=-0.15, dy=0.1)
    s += notes_coche(-0.6, -1.2, [("même droite, sens opposés,", LV), ("même valeur : même longueur", LV)])
    return fig(s)


def x2():
    s = sol_lunaire(-0.3, 4.6)
    r, G, _ = robot(1.4, 0, 1.2)
    s += r + fo(G[0], G[1], 1.5, -90, CR, "$\\vec{P}$", LR, "west", dx=0.12)
    s += f"\\fill[otInk] ({f(G[0])},{f(G[1])}) circle (0.045);\n"
    s += rappel(G[0] + 0.06, G[1], 3.3, G[1]) + noeud(3.35, G[1], "G", "leg", "west")
    s += noeud(G[0] + 0.2, G[1] - 1.5 - 0.3, "vers le centre de la Lune", LR, "north west")
    s += notes_coche(-0.3, -1.65, [("sur la Lune, le robot a un poids :", LV), ("l’attraction de la Lune", LV)])
    return fig(s)


def x3():
    P = X["m"] * G_T
    s = chaine(0.0, 0.0, [("$140$ kg", 1.5, False), ("$1\\,372$ N", 1.7, True)], ["$\\times 9{,}8$"])
    s += noeud(0.75, -0.38, "masse", LG, "north") + noeud(3.65, -0.38, "poids sur Terre", LV, "north")
    s += notes(0.0, -1.0, [("le dynamomètre mesure le poids :", LN)])
    s += notes_coche(0.0, -1.48, [(f"$P = 140 \\times 9{{,}}8 = 1\\,372$ N", LV)])
    assert round(P) == 1372
    return fig(s)


def x4():
    lignes = [["", "Terre", "Lune"], ["masse", "$140$ kg", "$140$ kg"], ["$g$ (N/kg)", "$9{,}8$", "$1{,}6$"], ["poids", "$1\\,372$ N", "plus petit"]]
    t, L, bas = tableau(lignes, [1.8, 1.9, 1.9], verts={(1, 2), (3, 2)})
    s = t + notes_coche(0.0, bas - 0.2, [("la masse ne dépend pas du lieu ;", LV), ("le poids dépend de l’astre", LV)])
    return fig(s)


def x5():
    PT, PL = X["m"] * G_T, X["m"] * G_L
    s = barres([("Terre", PT, "$1\\,372$ N", False), ("Lune", PL, "$224$ N", True)], 0.0033, x_lab=1.0)
    s += notes(0.0, -0.6, [("$P_{\\text{Lune}} = 140 \\times 1{,}6$", LN)])
    s += notes_coche(0.0, -1.1, [("$P = 224$ N : environ $6$ fois moins", LV)])
    return fig(s)


def x6():
    R = 2.0
    s = astre(0, 0, 0.6, LUNE, "Lune", LG)
    s += f"\\draw[otInk!40,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    a = math.radians(60)
    x, y = R * math.cos(a), R * math.sin(a)
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({f(x - 0.15)},{f(y - 0.17)}) -- ({f(x - 0.07)},{f(y + 0.17)}) -- ({f(x + 0.07)},{f(y + 0.17)}) -- ({f(x + 0.15)},{f(y - 0.17)}) -- cycle;\n"
    tx, ty = math.cos(a + math.pi / 2), math.sin(a + math.pi / 2)
    s += f"\\draw[otInk!50,line width=0.7pt,dash pattern=on 1.5pt off 2pt] ({f(x + 0.2 * tx)},{f(y + 0.2 * ty)}) -- ({f(x + 1.6 * tx)},{f(y + 1.6 * ty)});\n"
    s += noeud(x + 1.6 * tx - 0.05, y + 1.6 * ty, "sans attraction :\\\\tout droit", LG, "east")
    s += fo(x, y, 0.9, 240, VD, "$\\vec{F}$", LV, "west", dx=0.08)
    s += notes_coche(-2.6, -2.3, [("$\\vec{F}$ : attraction de la Lune,", LV), ("vers son centre : elle courbe", LV), ("la trajectoire du vaisseau", LV)])
    return fig(s)


def x7():
    s = chaine(0.0, 0.0, [("$104$ N", 1.4, False), ("$65$ kg", 1.4, True)], ["$\\div 1{,}6$"], fl=1.9)
    s += noeud(0.7, -0.38, "poids maximal", LG, "north") + noeud(4.0, -0.38, "masse maximale", LV, "north")
    s += notes(0.0, -1.0, [("sur la Lune : $m = \\dfrac{P}{g_{\\text{Lune}}}$", LN)], pas=0.6)
    s += notes_coche(0.0, -1.75, [("$m = \\dfrac{104}{1{,}6} = 65$ kg", LV)])
    return fig(s)


def x8(cor=False):
    s = sol_lunaire(-0.5, 5.9, 0.0, 0.25)
    k = 0.85
    for i, lettre in enumerate("ABC"):
        x0 = 2.2 * i
        r, G, C = robot(x0, 0, k, bras=False)
        s += r
        dep, L = X8[lettre]
        P0 = G if dep == "G" else C
        s += fo(P0[0], P0[1], L, -90, CR, "$\\vec{P}$", LR, "west", dx=0.08)
        s += f"\\fill[otInk] ({f(G[0])},{f(G[1])}) circle (0.045);\n"
        s += noeud(G[0], 1.65, lettre, "num", "south")
        if cor and lettre == "C":
            s += coche(G[0] + 0.35, 1.7)
    s += echelle(-0.5, -3.3, 1.0, "$1$ cm $\\leftrightarrow 80$ N ; point noir : G")
    if cor:
        s += noeud(0.55, -1.75, "$1{,}75$ cm", LO, "north") + noeud(0.55, -2.15, "($140$ N)", LO, "north")
        s += noeud(2.9, -1.0, "pas en G", LO, "west")
        s += notes_coche(-0.5, -3.75, [("C : depuis G, vertical, vers le bas,", LV), ("$224 \\div 80 = 2{,}8$ cm", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_enonce"] = x8(False)
FIGURES["x8_corrige"] = x8(True)
