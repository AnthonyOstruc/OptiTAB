# -*- coding: utf-8 -*-
r"""Figures du quiz « Les signaux lumineux » (physique-chimie 3e, notion 532).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : toutes les valeurs affichées sont recalculées ici (t = d / c, d = c × t, écho d = c × t / 2 avec
c = 3,0 × 10⁸ m/s, 200 000 km/s dans le verre, 340 m/s pour le son ; année-lumière 9,5 × 10¹⁵ m) et relues par
verif_quiz.py ; rayons tracés à la règle (propagation rectiligne), ombres limitées par les rayons qui frôlent
l'objet, cône d'ombre de la Lune calculé. Couleurs : lumière en jaune-orangé, aller en rouge, écho en bleu ; jamais
de vert hors réponses ; énoncés sans vert et sans réponse ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig532_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
fr, personnage, source, soleil, lune, terre, oeil, fibre = _c.fr, _c.personnage, _c.source, _c.soleil, _c.lune, _c.terre, _c.oeil, _c.fibre
COULEURS = _c.COULEURS

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!80!black},
  rayon/.style={yellow!60!orange,line width=1.2pt,postaction={decorate},decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.6mm,width=2.2mm]}}}},
  rayonR/.style={red!75!black,line width=1.2pt,postaction={decorate},decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.6mm,width=2.2mm]}}}},
  bord/.style={yellow!60!orange,line width=0.9pt},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  rappel/.style={otMuted,line width=0.45pt},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  allerQ/.style={red!70!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  retourQ/.style={blue!65!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  onde/.style={blue!60!black,line width=0.8pt},
  tabT/.style={otMuted,line width=0.6pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
\usetikzlibrary{decorations.markings,decorations.pathmorphing}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"
ALLER, RETOUR = "allerQ", "retourQ"

# ---------------------------------------------------------------- données relues par verif_quiz.py
C = 3.0e8                   # m/s
C_VERRE = 2.0e8             # m/s (200 000 km/s)
V_SON = 340                 # m/s
AL = 9.5e15                 # m
B2 = {"t": 0.01}
B3 = {"d": 1.08e11}
B4 = (("$3$ km", 3e3, "$10$ µs"), ("$4\\,500$ km", 4.5e6, "$15$ ms"), ("$1{,}2 \\times 10^{9}$ m", 1.2e9, "$4$ s"),
      ("$2{,}4 \\times 10^{11}$ m", 2.4e11, "$13$ min $20$ s"))
B5 = {"al": 8.6}
C4 = {"t_ms": 0.12}
C5 = {"L_km": 120}
X = {"d_cycliste": 54, "t7_us": 0.4, "t8_us": 0.3}


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def coche(x, y):
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


def ray(x1, y1, x2, y2, st="rayon"):
    return f"\\draw[{st}] ({f(x1)},{f(y1)}) -- ({f(x2)},{f(y2)});\n"


def tableau(lignes, larg, h=0.5, verts=()):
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


def barres_h(items, k, h=0.36, pas=0.7):
    s = ""
    for j, (nom, v, txt, col) in enumerate(items):
        y = -pas * j
        s += noeud(-0.12, y, nom, "leg", "east")
        s += f"\\fill[{col}] (0,{f(y - h / 2)}) rectangle ({f(v * k)},{f(y + h / 2)});\n"
        s += noeud(v * k + 0.1, y, txt, "leg", "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.4) -- (0,{f(-pas * (len(items) - 1) - 0.4)});\n"
    return s


def sol(x0, x1):
    return f"\\draw[otInk!40,line width=0.8pt] ({f(x0)},0) -- ({f(x1)},0);\n"


# ---------------------------------------------------------------- dessins
def voiture(x, s=0.7):
    """Voiture vue de profil, avant (phare) en x, roulant vers la droite."""
    P = lambda a, b: f"({f(x + a * s)},{f(b * s)})"
    t = (f"\\filldraw[fill=blue!40,draw=otInk!70,line width=0.6pt,rounded corners=3pt] {P(-2.2, 0.2)} -- {P(-2.2, 0.7)} -- {P(-1.6, 0.76)} -- {P(-1.25, 1.15)} "
         f"-- {P(-0.6, 1.15)} -- {P(-0.25, 0.76)} -- {P(0, 0.66)} -- {P(0, 0.2)} -- cycle;\n")
    t += f"\\fill[cyan!15] {P(-1.5, 0.8)} -- {P(-1.2, 1.08)} -- {P(-0.65, 1.08)} -- {P(-0.38, 0.8)} -- cycle;\n"
    for a in (-1.75, -0.45):
        t += f"\\filldraw[fill=otInk!80,draw=otInk] {P(a, 0.2)} circle ({f(0.2 * s)});\n\\fill[otInk!25] {P(a, 0.2)} circle ({f(0.08 * s)});\n"
    t += f"\\fill[yellow!85!orange] {P(-0.03, 0.5)} ellipse ({f(0.05 * s)} and {f(0.09 * s)});\n"
    return t


def camion(x, s=1.0, sens=1):
    """Camion de profil : arrière (caisse) en x, cabine du côté sens."""
    P = lambda a, b: f"({f(x + sens * a * s)},{f(b * s)})"
    t = f"\\filldraw[fill=otInk!22,draw=otInk!65,line width=0.6pt] {P(0, 0.3)} rectangle {P(2.4, 1.7)};\n"
    t += f"\\filldraw[fill=red!45,draw=otInk!65,line width=0.6pt,rounded corners=2pt] {P(2.45, 0.3)} -- {P(2.45, 1.2)} -- {P(2.85, 1.2)} -- {P(3.05, 0.75)} -- {P(3.05, 0.3)} -- cycle;\n"
    t += f"\\fill[cyan!15] {P(2.55, 0.8)} -- {P(2.55, 1.1)} -- {P(2.8, 1.1)} -- {P(2.93, 0.8)} -- cycle;\n"
    for a in (0.45, 1.9, 2.7):
        t += f"\\filldraw[fill=otInk!80,draw=otInk] {P(a, 0.2)} circle ({f(0.2 * s)});\n"
    return t


def cycliste(x, y=0.0, gilet="yellow!80!orange"):
    """Cycliste vers la droite, roue arrière en x - 0.45."""
    t = ""
    for dx in (-0.45, 0.45):
        t += f"\\draw[otInk!75,line width=0.9pt] ({f(x + dx)},{f(y + 0.28)}) circle (0.28);\n"
    t += f"\\draw[otInk!70,line width=0.9pt] ({f(x - 0.45)},{f(y + 0.28)}) -- ({f(x - 0.05)},{f(y + 0.3)}) -- ({f(x + 0.3)},{f(y + 0.68)}) -- ({f(x - 0.15)},{f(y + 0.68)}) -- cycle ({f(x + 0.3)},{f(y + 0.68)}) -- ({f(x + 0.45)},{f(y + 0.28)});\n"
    t += f"\\draw[blue!45!black,line width=2.2pt,line cap=round] ({f(x - 0.15)},{f(y + 0.72)}) -- ({f(x + 0.05)},{f(y + 0.45)}) -- ({f(x - 0.02)},{f(y + 0.3)});\n"
    t += f"\\draw[{gilet},line width=4pt,line cap=round] ({f(x - 0.15)},{f(y + 0.75)}) -- ({f(x + 0.05)},{f(y + 1.15)});\n"
    t += f"\\draw[orange!30!white!80!brown,line width=1.4pt,line cap=round] ({f(x + 0.05)},{f(y + 1.08)}) -- ({f(x + 0.32)},{f(y + 0.75)});\n"
    t += f"\\fill[orange!30!white] ({f(x + 0.12)},{f(y + 1.32)}) circle (0.12);\n"
    return t


def chevreuil(x, y=0.0):
    t = f"\\fill[brown!60!black!80] ({f(x)},{f(y + 0.62)}) ellipse (0.42 and 0.2);\n"
    for dx in (-0.3, -0.18, 0.2, 0.32):
        t += f"\\draw[brown!60!black,line width=1.2pt] ({f(x + dx)},{f(y + 0.5)}) -- ({f(x + dx)},{f(y)});\n"
    t += f"\\draw[brown!60!black!80,line width=3pt,line cap=round] ({f(x + 0.32)},{f(y + 0.7)}) -- ({f(x + 0.5)},{f(y + 1.0)});\n"
    t += f"\\fill[brown!60!black!80] ({f(x + 0.6)},{f(y + 1.02)}) ellipse (0.14 and 0.08);\n"
    t += f"\\draw[brown!40!black,line width=0.8pt] ({f(x + 0.5)},{f(y + 1.08)}) -- ({f(x + 0.45)},{f(y + 1.3)}) ({f(x + 0.53)},{f(y + 1.08)}) -- ({f(x + 0.6)},{f(y + 1.28)});\n"
    return t


def camera(x, y):
    t = f"\\filldraw[fill=otInk!70,draw=otInk,line width=0.6pt,rounded corners=2pt] ({f(x)},{f(y - 0.22)}) rectangle ({f(x + 0.7)},{f(y + 0.22)});\n"
    t += f"\\filldraw[fill=otInk!40,draw=otInk,line width=0.6pt] ({f(x)},{f(y)}) circle (0.16);\n"
    return t


def avion(x, y, s=1.0):
    P = lambda a, b: f"({f(x + a * s)},{f(y + b * s)})"
    t = f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.6pt,rounded corners=3pt] {P(-0.9, -0.08)} -- {P(0.8, -0.08)} -- {P(0.95, 0)} -- {P(0.8, 0.1)} -- {P(-0.9, 0.1)} -- cycle;\n"
    t += f"\\fill[otInk!45] {P(-0.15, 0)} -- {P(0.2, 0)} -- {P(-0.25, -0.45)} -- {P(-0.45, -0.45)} -- cycle;\n"
    t += f"\\fill[otInk!45] {P(-0.75, 0.1)} -- {P(-0.6, 0.1)} -- {P(-0.85, 0.42)} -- {P(-0.95, 0.42)} -- cycle;\n"
    return t


def antenne(x):
    t = f"\\draw[otInk!65,line width=1.4pt] ({f(x)},0) -- ({f(x)},1.0);\n"
    t += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({f(x - 0.1)},{f(1.35)}) arc[start angle=110,end angle=250,radius=0.38] -- cycle;\n"
    t += f"\\draw[otInk!65,line width=0.8pt] ({f(x - 0.05)},1.0) -- ({f(x - 0.12)},1.0);\n"
    return t


def etoile(x, y, r=0.32):
    pts = []
    for k in range(10):
        a = math.radians(90 + 36 * k)
        rr = r if k % 2 == 0 else r * 0.42
        pts.append(f"({f(x + rr * math.cos(a))},{f(y + rr * math.sin(a))})")
    return f"\\filldraw[fill=cyan!15,draw=blue!50!black,line width=0.6pt] " + " -- ".join(pts) + " -- cycle;\n"


def livre(x, y=0.0):
    t = f"\\filldraw[fill=red!55,draw=red!50!black,line width=0.6pt] ({f(x - 0.5)},{f(y)}) -- ({f(x + 0.5)},{f(y)}) -- ({f(x + 0.6)},{f(y + 0.15)}) -- ({f(x - 0.4)},{f(y + 0.15)}) -- cycle;\n"
    t += f"\\fill[white] ({f(x - 0.4)},{f(y + 0.15)}) -- ({f(x + 0.55)},{f(y + 0.15)}) -- ({f(x + 0.55)},{f(y + 0.2)}) -- ({f(x - 0.35)},{f(y + 0.2)}) -- cycle;\n"
    return t


def num(x, y, k):
    """Numéro d'étape vert dans un rond."""
    return f"\\filldraw[fill=otGreen!16,draw={VD},line width=0.7pt] ({f(x)},{f(y)}) circle (0.17);\n" + noeud(x, y, f"{k}", f"legP,text={VD}")


def bande_spectre(x0, w_inv=1.3, w_col=0.5, h=0.45, y=0.0):
    """Infrarouge | sept couleurs du rouge au violet | ultraviolet ; renvoie (dessin, abscisses des centres IR, visible, UV)."""
    s = f"\\fill[red!30!otInk!25] ({f(x0)},{f(y)}) rectangle ({f(x0 + w_inv)},{f(y + h)});\n"
    x = x0 + w_inv
    for col in reversed(COULEURS):
        s += f"\\fill[{col}] ({f(x)},{f(y)}) rectangle ({f(x + w_col)},{f(y + h)});\n"
        x += w_col
    s += f"\\fill[violet!35!otInk!25] ({f(x)},{f(y)}) rectangle ({f(x + w_inv)},{f(y + h)});\n"
    s += f"\\draw[otInk!50,line width=0.5pt] ({f(x0)},{f(y)}) rectangle ({f(x + w_inv)},{f(y + h)});\n"
    return s, x0 + w_inv / 2, x0 + w_inv + 3.5 * w_col, x + w_inv / 2


# ====================================================================== quiz 1 : sources, vision, propagation
def a1():
    pts = [(0.3 + 0.9 * k, 1.0 - 0.5 * math.sin(math.pi * (0.3 + 0.9 * k) / 5.1)) for k in range(6)]
    s = "\\draw[otInk!60,line width=0.8pt] (0,1.0) -- " + " -- ".join(f"({f(a)},{f(b)})" for a, b in pts) + " -- (5.1,1.0);\n"
    for (a, b), col in zip(pts, ("red!70", "yellow!85!orange", "blue!60", "orange", "violet!70", "cyan!60")):
        s += f"\\fill[yellow!60,opacity=0.45] ({f(a)},{f(b - 0.2)}) circle (0.24);\n\\fill[{col}] ({f(a)},{f(b - 0.2)}) circle (0.11);\n"
    s += notes_coche(0, -0.1, [("la guirlande allumée produit sa propre", LV), ("lumière : c’est une source primaire", LV)])
    return s + notes(0.42, -1.25, [("miroir, panneau, Jupiter : ils renvoient", LG), ("seulement la lumière qu’ils reçoivent", LG)])


def a2():
    s = soleil(0, 0, 0.45) + terre(5.4, 0, 0.45)
    for dy in (0.25, 0.0, -0.25):
        s += ray(0.75, dy, 4.85, dy)
    s += noeud(2.8, 0.42, "vide : aucune matière", LG, "south")
    s += noeud(0, -0.8, "Soleil", LG, "north") + noeud(5.4, -0.6, "Terre", LG, "north")
    s += notes_coche(-0.6, -1.3, [("la lumière du Soleil traverse le vide :", LV), ("l’affirmation est fausse", LV)])
    return s + notes(-0.18, -2.35, [("le son, lui, ne traverse pas le vide", LG)])


def a3():
    s = source(0, 1.6, 0.25) + noeud(0, 1.1, "lampe", LG, "north")
    s += f"\\fill[otInk!30] (1.8,-0.04) rectangle (3.2,0);\n" + livre(2.5) + noeud(2.5, -0.08, "livre", LG, "north")
    s += oeil(5.1, 1.2, 1.0, sens=-1) + noeud(5.25, 0.8, "œil de Léna", LG, "north")
    s += ray(0.3, 1.45, 2.4, 0.24) + ray(2.65, 0.24, 4.7, 1.14)
    for a in (110, 135, 160):
        s += f"\\draw[yellow!60!orange,line width=0.7pt,dashed,-{{Stealth[length=1.8mm]}}] (2.55,0.26) -- ({f(2.55 + 0.75 * math.cos(math.radians(a)))},{f(0.26 + 0.75 * math.sin(math.radians(a)))});\n"
    s += num(0.55, 2.05, 1) + num(1.6, 1.05, 2) + num(2.8, 1.15, 3) + num(3.85, 1.15, 4)
    return s + notes_coche(-0.2, -0.6, [("lampe, puis page (diffusion),", LV), ("puis œil de Léna", LV)])


def a4():
    xs, rs, xl, rl, xt, rt = 0.0, 0.55, 3.2, 0.22, 5.4, 0.5
    xa = xt - rt
    ya = rs + (rl - rs) / (xl - xs) * (xa - xs)
    s = f"\\fill[otInk!55] ({f(xl)},{f(rl)}) -- ({f(xa)},{f(ya)}) -- ({f(xa)},{f(-ya)}) -- ({f(xl)},{f(-rl)}) -- cycle;\n"
    s += f"\\draw[bord] ({f(xs)},{f(rs)}) -- ({f(xa)},{f(ya)});\n\\draw[bord] ({f(xs)},{f(-rs)}) -- ({f(xa)},{f(-ya)});\n"
    s += soleil(xs, 0, rs) + lune(xl, 0, rl) + terre(xt, 0, rt)
    s += noeud(xs, -0.9, "Soleil", LG, "north") + noeud(xl, -0.4, "Lune", LG, "north") + noeud(xt, -0.6, "Terre", LG, "north")
    s += noeud(xl + 0.15, 0.85, "(pas à l’échelle)", LG, "south")
    return s + notes_coche(-0.6, -1.4, [("la Lune passe entre le Soleil et la Terre :", LV), ("son ombre portée atteint la Terre", LV)])


XS, YS, XO, YH, YB, XE = 0.0, 1.0, 2.2, 1.6, 0.5, 5.4


def a5(cor):
    s = f"\\fill[otInk!8] ({f(XE)},-0.8) rectangle ({f(XE + 0.12)},2.8);\n\\draw[otInk!45,line width=0.5pt] ({f(XE)},-0.8) rectangle ({f(XE + 0.12)},2.8);\n"
    if cor:
        yh = YS + (YH - YS) / (XO - XS) * (XE - XS)
        yb = YS + (YB - YS) / (XO - XS) * (XE - XS)
        s += f"\\fill[otInk!70] ({f(XE)},{f(yb)}) rectangle ({f(XE + 0.12)},{f(yh)});\n"
        s += ray(XS + 0.2, YS + 0.2 * (YH - YS) / (XO - XS), XE, yh) + ray(XS + 0.2, YS + 0.2 * (YB - YS) / (XO - XS), XE, yb)
    s += source(XS, YS, 0.18) + noeud(XS, YS - 0.4, "lampe", LG, "north")
    s += f"\\draw[otInk!85,line width=3pt] ({f(XO)},{f(YB)}) -- ({f(XO)},{f(YH)});\n\\draw[brown!55!black,line width=1.2pt] ({f(XO)},{f(YB)}) -- ({f(XO)},-0.5);\n"
    s += noeud(XO - 0.1, -0.55, "silhouette en carton", LG, "north") + noeud(XE + 0.12, 2.85, "drap blanc", LG, "south east")
    if not cor:
        return s
    return s + notes_coche(-0.3, -1.15, [("les rayons qui frôlent la silhouette", LV), ("limitent l’ombre portée (gris foncé)", LV)]) + notes(
        0.12, -2.2, [("plus près du drap : ombre plus petite", LG)])


FIGURES["a1_corrige"] = fig(a1())
FIGURES["a2_corrige"] = fig(a2())
FIGURES["a3_corrige"] = fig(a3())
FIGURES["a4_corrige"] = fig(a4())
FIGURES["a5_enonce"] = fig(a5(False))
FIGURES["a5_corrige"] = fig(a5(True))


# ====================================================================== quiz 2 : la vitesse de la lumière
def b1():
    s, w, bas = tableau([["signal", "vitesse"], ["lumière (vide)", r"$3{,}0 \times 10^{8}$ m/s"], ["son (air)", r"$340$ m/s"]], [2.6, 3.2], 0.55, verts={(1, 1)})
    return s + notes_coche(0, bas - 0.3, [(r"$c \approx 3{,}0 \times 10^{8}$ m/s $= 300\,000$ km/s", LV)])


def b2():
    t = B2["t"]
    d = C * t
    s = source(0, 0, 0.22) + ray(0.3, 0, 5.4, 0) + "\\draw[otInk!60,line width=0.6pt] (5.45,-0.3) -- (5.45,0.3);\n"
    s += noeud(2.85, 0.12, f"en ${fr(t, 2)}$ s", LO, "south")
    s += notes(0, -0.6, [(r"$d = c \times t = 3{,}0 \times 10^{8} \times 0{,}01$", LN)])
    return s + notes_coche(0, -1.1, [(f"$d = 3{{,}}0 \\times 10^{{6}}$ m $= {fr(d / 1000, 0)}$ km : vrai", LV)])


def b3():
    t = B3["d"] / C
    s = soleil(0, 0, 0.45) + f"\\filldraw[fill=yellow!35!brown!30,draw=otInk!60,line width=0.6pt] (5.4,0) circle (0.18);\n"
    s += ray(0.75, 0, 5.15, 0) + noeud(0, -0.8, "Soleil", LG, "north") + noeud(5.4, -0.3, "Vénus", LG, "north")
    s += "\\draw[cote] (0,-1.35) -- (5.4,-1.35);\n" + noeud(2.7, -1.43, r"$d = 1{,}08 \times 10^{11}$ m", LN, "north")
    s += notes(0, -2.0, [(r"$t = \dfrac{d}{c} = \dfrac{1{,}08 \times 10^{11}}{3{,}0 \times 10^{8}}$", LN)], pas=0.95)
    return s + notes_coche(0, -2.95, [(f"$t = {fr(t, 0)}$ s, soit ${fr(t / 60, 0)}$ min", LV)])


def b4():
    lignes = [["distance $d$", "$t = d \\div c$", "durée"]]
    for txt, d, dur in B4:
        lignes.append([txt, sci(d / C), dur])
    s, w, bas = tableau(lignes, [2.3, 2.2, 2.2], 0.55, verts={(i, 2) for i in range(1, 5)})
    return s + notes_coche(0, bas - 0.3, [(r"$d$ en m, $c = 3{,}0 \times 10^{8}$ m/s : $t$ en s", LV)])


def sci(v):
    """Durée en secondes : écriture scientifique si v < 1."""
    if v >= 1:
        return f"${fr(v, 0)}$ s"
    e = math.floor(math.log10(v))
    m = v / 10 ** e
    mt = fr(m, 0) if abs(m - round(m)) < 1e-9 else fr(m)
    return f"${mt} \\times 10^{{{e}}}$ s"


def b5():
    al = B5["al"]
    s = etoile(0.2, 0.4) + terre(5.5, 0.4, 0.35) + ray(0.6, 0.4, 5.05, 0.4)
    s += noeud(0.2, -0.05, "Sirius", LG, "north") + noeud(5.5, -0.05, "Terre", LG, "north")
    s += noeud(2.8, 0.52, f"voyage de ${fr(al)}$ ans", LO, "south")
    s += notes(0, -0.75, [(r"$1$ année-lumière $= 9{,}5 \times 10^{15}$ m", LN)])
    return s + notes_coche(0, -1.25, [(f"$d = {fr(al)} \\times 9{{,}}5 \\times 10^{{15}} \\approx {fr(al * AL / 1e16)} \\times 10^{{16}}$ m", LV),
                                      (f"on voit Sirius tel qu’il était il y a ${fr(al)}$ ans", LV)])


FIGURES["b1_corrige"] = fig(b1())
FIGURES["b2_corrige"] = fig(b2())
FIGURES["b3_corrige"] = fig(b3())
FIGURES["b4_corrige"] = fig(b4())
FIGURES["b5_corrige"] = fig(b5())


# ====================================================================== quiz 3 : couleurs, rayonnements, transmission
def tomate(x, y, r=0.38):
    t = f"\\filldraw[fill=red!70,draw=red!50!black,line width=0.6pt] ({f(x)},{f(y)}) ellipse ({f(r * 1.1)} and {f(r)});\n"
    t += f"\\draw[brown!50!black,line width=1.2pt] ({f(x)},{f(y + r)}) -- ({f(x + 0.05)},{f(y + r + 0.15)});\n"
    return t


def c1():
    s = source(0, 1.7, 0.22) + noeud(0.35, 1.95, "lumière blanche", LO, "south west")
    s += tomate(2.3, 0) + noeud(2.3, -0.45, "tomate", LG, "north")
    s += ray(0.25, 1.5, 2.0, 0.3) + ray(2.65, 0.25, 4.55, 1.05, "rayonR") + oeil(5.0, 1.15, 1.0, sens=-1)
    s += noeud(3.25, 0.3, "lumière rouge", LR, "north west")
    s += notes_coche(-0.2, -1.05, [("la tomate diffuse surtout le rouge", LV), ("et absorbe les autres couleurs", LV)])
    return s


def c2():
    noms = ("ondes radio", "micro-ondes", "infrarouge", "visible", "ultraviolet", "rayons X")
    w = 0.95
    s = ""
    for k, nom in enumerate(noms):
        x0 = k * w
        if nom == "visible":
            for j, col in enumerate(reversed(COULEURS)):
                s += f"\\fill[{col}] ({f(x0 + j * w / 7)},0) rectangle ({f(x0 + (j + 1) * w / 7)},0.45);\n"
        else:
            s += f"\\fill[otInk!{12 + 6 * k}] ({f(x0)},0) rectangle ({f(x0 + w)},0.45);\n"
        s += f"\\draw[otInk!50,line width=0.5pt] ({f(x0)},0) rectangle ({f(x0 + w)},0.45);\n"
        s += noeud(x0 + w / 2, 0.52 if k % 2 == 0 else -0.07, nom, "legP", "south" if k % 2 == 0 else "north")
    return s + notes_coche(0, -0.65, [("ondes électromagnétiques :", LV), ("toutes traversent le vide à $c$ ;", LV), ("l’affirmation est fausse", LV)])


C3 = (("chauffer des poussins", "infrarouge"), ("stériliser l’eau", "ultraviolet"),
      ("écouter la radio", "ondes radio"), ("radiographier un poignet", "rayons X"))


def c3():
    lignes = [["utilisation", "rayonnement"]] + [[u, r] for u, r in C3]
    s, w, bas = tableau(lignes, [4.3, 2.75], 0.55, verts={(i, 1) for i in range(1, 5)})
    return s + notes_coche(0, bas - 0.3, [("tous invisibles pour l’œil humain", LV)])


def c4():
    t = C4["t_ms"] * 1e-3
    d = C * t / 2
    s = sol(-0.4, 5.9) + antenne(0) + noeud(0, -0.05, "radar", LG, "north") + avion(5.2, 1.35)
    s += f"\\draw[{ALLER}] (0.35,1.5) -- (4.2,1.5);\n" + noeud(2.3, 1.57, "aller", LR, "south")
    s += f"\\draw[{RETOUR}] (4.2,1.05) -- (0.35,1.05);\n" + noeud(2.3, 0.98, "retour : l’écho", LB, "north")
    s += "\\draw[cote] (0,-0.5) -- (5.2,-0.5);\n" + noeud(2.6, -0.58, "$d$", "leg", "north")
    s += notes(0, -1.05, [(r"$t = 0{,}12$ ms $= 1{,}2 \times 10^{-4}$ s", LN)])
    return s + notes_coche(0, -1.55, [(r"$d = \dfrac{3{,}0 \times 10^{8} \times 1{,}2 \times 10^{-4}}{2}$", LV),
                                      (f"$d = 1{{,}}8 \\times 10^{{4}}$ m, soit ${fr(d / 1000, 0)}$ km", LV)], pas=0.95)


def c5():
    L = C5["L_km"]
    s = fibre()
    tv, t0 = L / (C_VERRE / 1000) * 1000, L / (C / 1000) * 1000
    s += notes(0, -1.65, [(f"verre : $t = \\dfrac{{{L}}}{{200\\,000}} = {fr(tv)}$ ms", LN)], pas=0.95)
    return s + notes_coche(0, -2.6, [(f"vide : $t = \\dfrac{{{L}}}{{300\\,000}} = {fr(t0)}$ ms", LV),
                                     ("plus lente dans le verre", LV)], pas=0.95)


FIGURES["c1_corrige"] = fig(c1())
FIGURES["c2_corrige"] = fig(c2())
FIGURES["c3_corrige"] = fig(c3())
FIGURES["c4_corrige"] = fig(c4())
FIGURES["c5_corrige"] = fig(c5())


# ====================================================================== épreuve : la route de nuit
KT = 8.0        # cm par µs


def impulsion(t0, h, col, larg=0.03):
    x0, x1 = t0 * KT, (t0 + larg) * KT
    return f"\\fill[{col}] ({f(x0)},0) rectangle ({f(x1)},{f(h)});\n"


def contexte():
    s = f"\\draw[axe] (0,0) -- ({f(0.6 * KT + 0.3)},0);\n" + noeud(0.6 * KT + 0.35, 0, "$t$ (µs)", "leg", "west")
    for k in range(7):
        x = 0.1 * k * KT
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(x)},0.06) -- ({f(x)},-0.06);\n" + noeud(x, -0.1, f"${nbv(0.1 * k)}$", "legP", "north")
    s += impulsion(0, 1.0, "red!65") + impulsion(X["t7_us"], 0.5, "blue!55")
    s += noeud(0.35, 1.0, "impulsion émise", LR, "west") + noeud(X["t7_us"] * KT + 0.35, 0.35, "écho reçu", LB, "west")
    return s + noeud(0, -0.6, "radar anticollision : émission puis écho", LG, "north west")


def nbv(v):
    return f"{round(v, 3):g}".replace(".", "{,}")


def x1():
    s = sol(-1.65, 4.6) + voiture(0) + cycliste(3.8) + oeil(-0.66, 0.66, 0.35, sens=1)
    s += ray(0.05, 0.35, 3.55, 0.85) + ray(3.6, 1.02, -0.5, 0.68)
    s += noeud(3.8, -0.05, "cycliste", LG, "north") + noeud(-0.8, -0.05, "voiture", LG, "north")
    return s + notes_coche(-1.65, -0.65, [("le cycliste, éclairé, diffuse la lumière", LV), ("des phares vers l’œil de Sacha", LV)])


def x2():
    s = sol(-1.0, 5.85) + f"\\fill[otInk!10] (3.8,0) rectangle (5.85,2.5);\n" + voiture(0.6) + camion(1.2, s=0.85) + personnage(4.8, 0, 1.4, haut="otOrange!75", sens=-1)
    xa, ya = 0.6, 0.35
    s += f"\\draw[yellow!60!orange,line width=1.1pt] ({f(xa)},{f(ya)}) -- ({f(xa + (2.5 - ya) * (1.2 - xa) / (1.7 * 0.85 - ya))},2.5);\n"
    s += f"\\draw[yellow!60!orange,line width=1.1pt,-{{Stealth[length=2.2mm]}}] ({f(xa)},{f(ya)}) -- (1.15,{f(ya)});\n"
    s += noeud(4.82, 2.42, "zone d’ombre", "legP,text=otInk!60", "north") + noeud(2.5, -0.05, "camion arrêté", LG, "north") + noeud(4.8, -0.05, "piéton", LG, "north")
    return s + notes_coche(-1.0, -0.65, [("la lumière se propage en ligne droite :", LV), ("le camion opaque cache le piéton : vrai", LV)])


def x3():
    d = X["d_cycliste"]
    t = d / C
    s = sol(-1.65, 4.6) + voiture(0) + cycliste(3.8) + ray(0.05, 0.35, 3.55, 0.85)
    s += "\\draw[cote] (0,-0.35) -- (3.8,-0.35);\n" + noeud(1.9, -0.43, f"${d}$ m", LN, "north")
    s += notes(-1.7, -1.0, [(f"$t = \\dfrac{{d}}{{c}} = \\dfrac{{{d}}}{{3{{,}}0 \\times 10^{{8}}}} = {fr(t * 1e7)} \\times 10^{{-7}}$ s", LN)], pas=0.95)
    return s + notes_coche(-1.7, -1.95, [(f"$t = {fr(t * 1e9, 0)}$ ns (1 ns $= 10^{{-9}}$ s)", LV)])


def x4():
    d = X["d_cycliste"]
    ts = d / V_SON
    k = 25.0
    s = f"\\draw[axe] (0,0) -- ({f(0.2 * k + 0.3)},0);\n" + noeud(0.2 * k + 0.35, 0, "$t$ (s)", "leg", "west")
    for j in range(5):
        x = 0.05 * j * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(x)},0.06) -- ({f(x)},-0.06);\n" + noeud(x, -0.1, f"${nbv(0.05 * j)}$", "legP", "north")
    s += f"\\fill[otOrange] (-0.07,0.3) -- (0.07,0.3) -- (0,0.1) -- cycle;\n" + noeud(0, 0.35, "lumière : $180$ ns", LO, "south west")
    s += f"\\fill[blue!65!black] ({f(ts * k - 0.07)},0.3) -- ({f(ts * k + 0.07)},0.3) -- ({f(ts * k)},0.1) -- cycle;\n" + noeud(ts * k, 0.35, f"klaxon : ${fr(ts, 2)}$ s", LB, "south")
    s += notes(0, -0.75, [(f"$t = \\dfrac{{{d}}}{{340}} \\approx {fr(ts, 2)}$ s", LN)], pas=0.95)
    return s + notes_coche(0, -1.7, [(f"le son du klaxon met environ ${fr(ts, 2)}$ s", LV)])


def x5():
    s = sol(-0.3, 5.7) + chevreuil(0.3) + camera(4.9, 0.9)
    s += "\\draw[red!60!black,line width=1pt,decorate,decoration={snake,amplitude=0.6mm,segment length=3mm},-{Stealth[length=2.2mm]}] (1.15,0.9) -- (4.7,0.9);\n"
    s += noeud(2.95, 1.05, "infrarouge (invisible)", LR, "south") + noeud(0.4, -0.05, "chevreuil", LG, "north") + noeud(5.25, 0.6, "caméra", LG, "north")
    return s + notes_coche(-0.3, -0.65, [("tout corps chaud émet de l’infrarouge ;", LV), ("la caméra le capte, même dans le noir", LV)])


def x6():
    s, xir, xvis, xuv = bande_spectre(0, 1.15, 0.42)
    s += noeud(xir, -0.07, "infrarouge", "legP", "north") + noeud(xvis, -0.07, "visible", "legP", "north") + noeud(xuv, -0.07, "ultraviolet", "legP", "north")
    s += noeud(xvis, 0.52, "phares : toutes ces couleurs", LO, "south")
    return s + notes_coche(0, -0.65, [("ondes électromagnétiques,", LV), ("même vitesse $c$ dans le vide ;", LV),
                                      ("un corps chaud émet de l’infrarouge", LV)]) + notes(0.42, -2.15, [("infrarouge : au-delà du rouge", LG)])


def x7():
    t = X["t7_us"] * 1e-6
    d = C * t / 2
    s = sol(-1.7, 5.2) + voiture(0) + camion(2.9, s=0.7, sens=1)
    s += f"\\draw[{ALLER}] (0.1,0.9) -- (2.82,0.9);\n\\draw[{RETOUR}] (2.82,0.55) -- (0.1,0.55);\n"
    s += noeud(1.45, 0.97, "aller", LR, "south") + noeud(1.45, 0.48, "écho", LB, "north")
    s += "\\draw[cote] (0,-0.35) -- (2.9,-0.35);\n" + noeud(1.45, -0.43, "$d$", "leg", "north")
    s += notes(-1.7, -1.0, [(r"$t = 0{,}4$ µs $= 4 \times 10^{-7}$ s", LN)])
    return s + notes_coche(-1.7, -1.5, [(f"$d = \\dfrac{{3{{,}}0 \\times 10^{{8}} \\times 4 \\times 10^{{-7}}}}{{2}} = {fr(d, 0)}$ m", LV)])


def x8():
    d1, d2 = C * X["t7_us"] * 1e-6 / 2, C * X["t8_us"] * 1e-6 / 2
    s = barres_h([("d’abord", d1, f"${fr(d1, 0)}$ m", "blue!35"), ("$1$ s plus tard", d2, f"${fr(d2, 0)}$ m", "blue!35")], 0.06)
    s += notes(-2.0, -1.2, [(r"$d = \dfrac{3{,}0 \times 10^{8} \times 3 \times 10^{-7}}{2} = " + fr(d2, 0) + "$ m", LN)], pas=0.95)
    return s + notes_coche(-2.0, -2.15, [(f"la distance diminue de ${fr(d1 - d2, 0)}$ m en $1$ s :", LV), ("la voiture se rapproche du camion", LV)])


FIGURES["x_contexte"] = fig(contexte())
FIGURES["x1_corrige"] = fig(x1())
FIGURES["x2_corrige"] = fig(x2())
FIGURES["x3_corrige"] = fig(x3())
FIGURES["x4_corrige"] = fig(x4())
FIGURES["x5_corrige"] = fig(x5())
FIGURES["x6_corrige"] = fig(x6())
FIGURES["x7_corrige"] = fig(x7())
FIGURES["x8_corrige"] = fig(x8())
