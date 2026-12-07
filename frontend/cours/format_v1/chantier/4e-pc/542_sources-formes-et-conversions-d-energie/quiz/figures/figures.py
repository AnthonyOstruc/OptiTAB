# -*- coding: utf-8 -*-
r"""Figures du quiz « Sources, formes et conversions d'énergie » (physique-chimie 4e, notion 542).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les conventions du cours (figures/figures.py) : réservoir en ellipse orange, convertisseur en rectangle bleu,
flèches de transfert colorées selon la forme d'énergie (COUL) et légendées à côté du trait ; reçue = utile + perdue ;
E = P × t avec des unités cohérentes. Barres d'énergie à l'échelle (BARRES, relues par verif_quiz.py).
Énoncés et contexte sans vert et sans réponse ; vert foncé = réponses ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig542_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
BARRES = {}                                   # figure -> [(valeur, longueur en cm)] (relu par la vérification)
VD = "otGreenDark"
ROUGE = "red!70!black"
COUL = _c.COUL


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(corps) + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, st = {
        "navy": ("otSky", "otNavy", "cel"),
        "vert": ("otGreen!18", VD, f"cel,text={VD}"),
        "rouge": ("red!8", ROUGE, f"cel,text={ROUGE}"),
    }[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def pile_boites(lignes, w=5.0, pas=0.4):
    """Cases empilées reliées par des flèches : lignes = [(texte, ton, hauteur)]."""
    s, y = "", 0.0
    for i, (t, ton, h) in enumerate(lignes):
        s += boite(w / 2, y - h / 2, w, h, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += fleche(w / 2, y - h - 0.04, w / 2, y - h - pas + 0.04, f"fl,{col}")
        y -= h + pas
    return s


def tableau(lignes, larg, h=0.56, styles=None):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            s += noeud((xs[j] + xs[j + 1]) / 2, -i * h - h / 2, t, styles[i][j] if styles else "cel")
    H = len(lignes) * h
    s += f"\\draw[tabT] (0,0) rectangle ({f(xs[-1])},{f(-H)});\n"
    for x in xs[1:-1]:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(-H)});\n"
    for i in range(1, len(lignes)):
        s += f"\\draw[tabT] (0,{f(-i * h)}) -- ({f(xs[-1])},{f(-i * h)});\n"
    return s


def barre(nom, total, parts, k, y=0.0, h=0.55, unite="J"):
    """Barre d'énergie à l'échelle k (cm par unité) : parts = [(valeur, couleur de fond, couleur du texte, légende)]."""
    BARRES[nom] = [(total, total * k)] + [(v, v * k) for v, *_ in parts]
    s, x = "", 0.0
    for v, fond, coul, leg in parts:
        w = v * k
        s += f"\\draw[{coul},fill={fond},line width=0.7pt] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});\n"
        s += noeud(x + w / 2, y + h / 2, f"${v}$", f"cel,text={coul}")
        s += noeud(x + w / 2, y - 0.08, leg, f"cel,text={coul}", "north")
        x += w
    s += (f"\\draw[decorate,decoration={{brace,amplitude=5pt}},otNavy,line width=0.8pt] (0,{f(y + h + 0.1)}) -- "
          f"({f(total * k)},{f(y + h + 0.1)});\n")
    s += noeud(total * k / 2, y + h + 0.4, f"énergie reçue : ${total}$ {unite}", "cel,text=otNavy", "south")
    return s


# ====================================================================== dessins propres au quiz
def boule_bowling(x, y, lignes=None):
    s = f"\\shade[ball color=otNavy!70] ({f(x)},{f(y)}) circle (0.3);\n"
    for dx, dy in ((-0.08, 0.1), (0.06, 0.13), (0.0, -0.02)):
        s += f"\\fill[otInk] ({f(x + dx)},{f(y + dy)}) circle (0.035);\n"
    if lignes:
        for dy in (-0.15, 0.0, 0.15):
            s += f"\\draw[{lignes},line width=0.8pt] ({f(x - 1.0)},{f(y + dy)}) -- ({f(x - 0.45)},{f(y + dy)});\n"
    return s


def quille(x, y):
    return (f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({f(x)},{f(y)}) .. controls ({f(x - 0.22)},{f(y + 0.25)}) and "
            f"({f(x - 0.2)},{f(y + 0.45)}) .. ({f(x - 0.07)},{f(y + 0.55)}) .. controls ({f(x - 0.12)},{f(y + 0.75)}) and "
            f"({f(x - 0.06)},{f(y + 0.85)}) .. ({f(x)},{f(y + 0.85)}) .. controls ({f(x + 0.06)},{f(y + 0.85)}) and "
            f"({f(x + 0.12)},{f(y + 0.75)}) .. ({f(x + 0.07)},{f(y + 0.55)}) .. controls ({f(x + 0.2)},{f(y + 0.45)}) and "
            f"({f(x + 0.22)},{f(y + 0.25)}) .. ({f(x)},{f(y)});\n"
            f"\\draw[red!70!black,line width=1.2pt] ({f(x - 0.07)},{f(y + 0.62)}) -- ({f(x + 0.07)},{f(y + 0.62)});\n")


def bowling(lignes=None):
    s = "\\fill[brown!25] (-0.6,0) rectangle (5.2,0.06);\n\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (5.2,0);\n"
    s += boule_bowling(1.4, 0.36, lignes)
    for x in (4.1, 4.5, 4.9):
        s += quille(x, 0.0)
    return s


def valise_armoire(x, y):
    s = f"\\filldraw[fill=brown!30,draw=brown!60!black,line width=0.7pt] ({f(x - 0.45)},{f(y)}) rectangle ({f(x + 0.45)},{f(y + 1.1)});\n"
    s += f"\\draw[brown!60!black,line width=0.6pt] ({f(x)},{f(y + 0.05)}) -- ({f(x)},{f(y + 1.05)});\n"
    s += f"\\filldraw[fill=otOrange!60,draw=otOrange!80!black,line width=0.7pt,rounded corners=1.5pt] ({f(x - 0.32)},{f(y + 1.1)}) rectangle ({f(x + 0.32)},{f(y + 1.48)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({f(x - 0.1)},{f(y + 1.48)}) -- ({f(x - 0.1)},{f(y + 1.56)}) -- ({f(x + 0.1)},{f(y + 1.56)}) -- ({f(x + 0.1)},{f(y + 1.48)});\n"
    return s


def chocolat(x, y):
    s = f"\\filldraw[fill=brown!55!black!80,draw=brown!40!black,line width=0.7pt,rounded corners=1pt] ({f(x - 0.6)},{f(y)}) rectangle ({f(x + 0.6)},{f(y + 0.8)});\n"
    for i in (1, 2, 3):
        s += f"\\draw[brown!30!black,line width=0.5pt] ({f(x - 0.6 + 0.3 * i)},{f(y + 0.04)}) -- ({f(x - 0.6 + 0.3 * i)},{f(y + 0.76)});\n"
    s += f"\\draw[brown!30!black,line width=0.5pt] ({f(x - 0.56)},{f(y + 0.4)}) -- ({f(x + 0.56)},{f(y + 0.4)});\n"
    return s


def bouillotte(x, y):
    s = f"\\filldraw[fill=red!45,draw=red!60!black,line width=0.7pt,rounded corners=6pt] ({f(x - 0.5)},{f(y)}) rectangle ({f(x + 0.5)},{f(y + 0.85)});\n"
    s += f"\\filldraw[fill=red!45,draw=red!60!black,line width=0.7pt] ({f(x - 0.12)},{f(y + 0.85)}) rectangle ({f(x + 0.12)},{f(y + 1.05)});\n"
    for dx in (-0.3, 0.0, 0.3):
        xx = x + dx
        s += (f"\\draw[red!60,line width=0.7pt] ({f(xx)},{f(y + 1.12)}) .. controls ({f(xx + 0.1)},{f(y + 1.22)}) and "
              f"({f(xx - 0.1)},{f(y + 1.32)}) .. ({f(xx)},{f(y + 1.42)});\n")
    return s


def tuile(x, y, dessin, txt, coul=VD, w=2.6, h=1.75):
    return (f"\\draw[cadre] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});\n" + dessin
            + noeud(x + w / 2, y - 0.08, txt, f"cel,text={coul}", "north"))


def cuve(x, y):
    s = f"\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.8pt] ({f(x - 0.75)},{f(y)}) -- ({f(x - 0.75)},{f(y + 0.7)}) arc (180:0:0.75) -- ({f(x + 0.75)},{f(y)}) -- cycle;\n"
    s += f"\\fill[brown!45] ({f(x - 0.72)},{f(y + 0.03)}) rectangle ({f(x + 0.72)},{f(y + 0.45)});\n"
    return s


def machine(x, y, w, h, txt):
    return (f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=3pt] ({f(x - w / 2)},{f(y)}) rectangle ({f(x + w / 2)},{f(y + h)});\n"
            + noeud(x, y + h / 2, txt, "cel"))


def pylone(x, y, h=1.6):
    s = f"\\draw[otInk!75,line width=0.8pt] ({f(x - 0.35)},{f(y)}) -- ({f(x - 0.08)},{f(y + h)}) -- ({f(x + 0.08)},{f(y + h)}) -- ({f(x + 0.35)},{f(y)});\n"
    s += f"\\draw[otInk!75,line width=0.7pt] ({f(x - 0.4)},{f(y + h - 0.35)}) -- ({f(x + 0.4)},{f(y + h - 0.35)});\n"
    s += f"\\draw[otInk!75,line width=0.6pt] ({f(x - 0.27)},{f(y + 0.4)}) -- ({f(x + 0.2)},{f(y + 0.95)}) ({f(x + 0.27)},{f(y + 0.4)}) -- ({f(x - 0.2)},{f(y + 0.95)});\n"
    return s


def installation():
    """Ferme : cuve à biogaz → moteur → alternateur → réseau (sans forme d'énergie ni valeur)."""
    s = cuve(0.75, 0.0)
    s += f"\\draw[otInk!60,line width=2pt] (1.3,1.3) -- (1.6,1.3) -- (1.6,0.55) -- (1.75,0.55);\n"
    s += machine(2.5, 0.15, 1.5, 0.8, "moteur")
    s += f"\\draw[otInk!70,line width=2.2pt] (3.25,0.55) -- (3.4,0.55);\n"
    s += machine(4.5, 0.15, 2.2, 0.8, "alternateur")
    s += f"\\draw[otInk!60,line width=0.8pt] (5.6,0.55) -- (5.75,0.55) -- (5.98,1.5);\n"
    s += pylone(6.2, 0.0)
    s += "\\draw[otInk!70,line width=0.8pt] (-0.2,0) -- (6.65,0);\n"
    s += noeud(0.75, -0.12, "cuve à biogaz", "cel,text=otMuted", "north")
    s += noeud(6.2, -0.12, "réseau", "cel,text=otMuted", "north")
    return s


# ====================================================================== quiz 1
FIGURES["a1_enonce"] = fig(bowling("otNavy!60"))
FIGURES["a1_corrige"] = fig(
    bowling(VD),
    f"\\draw[{VD},line width=1.4pt,-{{Stealth[length=2.6mm]}}] (1.85,0.36) -- (3.1,0.36);\n",
    noeud(2.2, 1.05, r"elle se déplace :\\énergie de mouvement", f"cel,text={VD}", "south"))

s = "\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.7pt] (0,0) rectangle (1.3,3.4);\n"
for yy in (0.35, 1.45, 2.55):
    s += f"\\draw[otInk!50,line width=0.6pt] (0.3,{f(yy)}) rectangle (1.0,{f(yy + 0.6)});\n"
s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (1.3,2.25) rectangle (2.6,2.37);\n"
s += "\\draw[otInk!70,line width=0.7pt] (2.6,2.37) -- (2.6,2.9) (1.3,2.9) -- (2.6,2.9);\n"
for xx in (1.6, 1.9, 2.2):
    s += f"\\draw[otInk!55,line width=0.5pt] ({f(xx)},2.37) -- ({f(xx)},2.9);\n"
s += "\\filldraw[fill=otOrange!65,draw=otOrange!80!black,line width=0.7pt] (2.25,2.9) -- (2.33,3.25) -- (2.67,3.25) -- (2.75,2.9) -- cycle;\n"
s += "\\fill[green!45!black] (2.5,3.42) ellipse (0.2 and 0.14);\n"
s += "\\draw[otInk!80,line width=0.8pt] (-0.3,0) -- (4.6,0);\n"
s += "\\draw[brown!70!black,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (3.05,0.05) -- (3.05,2.85);\n"
s += noeud(3.2, 1.45, "hauteur", "cel,text=brown!70!black", "west")
s += noeud(3.2, 3.15, r"en hauteur :\\énergie\\de position", f"cel,text={VD}", "south west")
FIGURES["a2_corrige"] = fig(s)

FIGURES["a3_corrige"] = fig(
    tuile(0, 2.55, "\\shade[ball color=otNavy!55] (1.6,2.95) circle (0.22);\n"
          + "".join(f"\\draw[otNavy!60,line width=0.7pt] (0.45,{f(2.95 + d)}) -- (1.2,{f(2.95 + d)});\n" for d in (-0.12, 0.0, 0.12))
          + "\\draw[otInk!70,line width=0.7pt] (0.3,2.73) -- (2.3,2.73);\n", r"énergie\\de mouvement"),
    tuile(2.85, 2.55, valise_armoire(4.15, 2.65), r"énergie\\de position"),
    tuile(0, -0.4, chocolat(1.3, 0.05), r"énergie\\chimique"),
    tuile(2.85, -0.4, bouillotte(4.15, -0.25), r"énergie\\thermique"))

FIGURES["a4_corrige"] = fig(tableau(
    [["renouvelables", "non renouvelables"],
     ["Soleil, vent", "pétrole $\\to$ fioul"],
     ["eau, bois", "charbon, gaz"]],
    [3.4, 3.4],
    styles=[["cel,text=otNavy", f"cel,text={ROUGE}"], ["cel", f"cel,text={VD}"], ["cel"] * 2])
    + f"\\draw[{VD},line width=1.2pt,rounded corners=2pt] (3.46,-0.6) rectangle (6.74,-1.08);\n"
    + noeud(5.1, -1.8, r"ses réserves s’épuisent", f"cel,text={VD}", "north"))

FIGURES["a5_corrige"] = fig(tableau(
    [["renouvelables", "non renouvelables"],
     ["marées", r"kérosène : rejette du\\dioxyde de carbone"],
     ["géothermie", "uranium"]],
    [2.7, 4.1], h=0.9,
    styles=[["cel,text=otNavy", f"cel,text={ROUGE}"]] + [[f"cel,text={VD}", "cel"]] * 2)
    + noeud(3.4, -2.95, r"renouvelable $\ne$ sans effet sur\\les paysages et les milieux", "cel,text=otMuted", "north"))

# ====================================================================== quiz 2
FIGURES["b1_corrige"] = fig(_c.chaine([("res", "réseau électrique"), ("conv", "moteur du ventilateur")], ["électrique"],
                                      [("de mouvement", "utile"), ("thermique", "perdue")], w=4.4))

FIGURES["b2_corrige"] = fig(_c.chaine([("res", "batterie"), ("conv", "moteur de la perceuse")], ["électrique"],
                                      [("de mouvement", "utile"), ("thermique", "perdue")], w=4.4))

FIGURES["b3_corrige"] = fig(tableau(
    [["appareil", "reçue $\\to$ fournie"],
     [r"dynamo\\de vélo", r"mouvement $\to$ électrique"],
     ["grille-pain", r"électrique $\to$ thermique"],
     [r"tondeuse\\à essence", r"chimique $\to$ mouvement"],
     [r"phare\\de voiture", r"électrique $\to$ lumineuse"]],
    [2.3, 4.5], h=0.85,
    styles=[["cel,text=otMuted"] * 2] + [["cel", f"cel,text={VD}"]] * 4))

s = _c.casserole(1.3, 0.0, larg=1.6, haut=0.85, eau=0.6, manche=0.7)
s += f"\\draw[{VD},line width=1.4pt,-{{Stealth[length=2.6mm]}}] (1.3,-0.55) -- (1.3,-0.05);\n"
s = (_c.chaine([("res", "réseau électrique"), ("conv", "plaque de cuisson")], ["électrique"], [], w=3.2)
     + f"\\draw[{COUL['thermique']},line width=1.4pt,-{{Stealth[length=2.6mm]}}] (-0.6,-2.22) -- (-1.75,-3.05);\n"
     + noeud(-1.75, -3.1, r"énergie thermique\\vers la casserole :\\utile", f"cel,text={VD}", "north")
     + f"\\draw[{COUL['thermique']},line width=1.4pt,-{{Stealth[length=2.6mm]}}] (0.6,-2.22) -- (1.75,-3.05);\n"
     + noeud(1.75, -3.1, r"énergie thermique\\vers l’air :\\perdue", f"cel,text={ROUGE}", "north"))
FIGURES["b4_corrige"] = fig(s)

FIGURES["b5_corrige"] = fig(_c.chaine([("res", "batterie"), ("conv", "moteur de la trottinette")], ["électrique"],
                                      [("de mouvement", "utile"), ("thermique", "perdue")], w=4.9)
                            + noeud(0.0, -4.55, r"batterie $\to$ moteur : énergie électrique,\\pas énergie de mouvement",
                                    f"cel,text={VD}", "north"))

# ====================================================================== quiz 3
s = pile_boites([(r"énergie de mouvement\\du skateur", "navy", 0.92),
                 (r"énergie thermique :\\la semelle et le sol chauffent\\(et un peu de son)", "vert", 1.3)], w=5.8, pas=0.55)
s += noeud(3.05, -1.195, "frottement", "cel,text=otMuted", "west")
s += noeud(2.9, -2.95, r"l’énergie ne disparaît pas :\\elle se transforme", f"cel,text={VD}", "north")
FIGURES["c1_corrige"] = fig(s)

K2 = 0.0068
FIGURES["c2_corrige"] = fig(barre("c2_corrige", 750, [(540, "otGreen!25", VD, "utile"), (210, "red!12", ROUGE, "perdue")], K2),
                            noeud(750 * K2 / 2, -0.75, r"$750 - 540 = 210$ J perdus", f"cel,text={VD}", "north"))

FIGURES["c3_corrige"] = fig(pile_boites([
    (r"$P = 140$ W $= 0{,}14$ kW", "navy", 0.62),
    (r"$t = 2$ h $30$ min $= 2{,}5$ h", "navy", 0.62),
    (r"$E = 0{,}14 \times 2{,}5 = 0{,}35$ kWh", "vert", 0.62)], w=4.6))

K4 = 8.0
s = ""
for j, (nom, v, det) in enumerate([("aspirateur", 0.3, r"$1{,}8 \times 1/6$"), ("box", 0.36, r"$0{,}015 \times 24$")]):
    y = -1.05 * j
    s += f"\\filldraw[fill={'otNavy!25' if j == 0 else 'otGreen!35'},draw={'otNavy' if j == 0 else VD},line width=0.6pt] (0,{f(y)}) rectangle ({f(v * K4)},{f(y + 0.5)});\n"
    s += noeud(-0.1, y + 0.25, nom, "cel", "east")
    s += noeud(v * K4 + 0.1, y + 0.25, f"${str(v).replace('.', '{,}')}$ kWh", f"cel,text={VD if j else 'otNavy'}", "west")
    s += noeud(v * K4 / 2, y - 0.04, det, "cel,text=otMuted", "north")
BARRES["c4_corrige"] = [(0.3, 0.3 * K4), (0.36, 0.36 * K4)]
s += noeud(1.2, -1.9, r"la box consomme plus : $0{,}36 > 0{,}3$", f"cel,text={VD}", "north")
FIGURES["c4_corrige"] = fig(s)

FIGURES["c5_corrige"] = fig(pile_boites([
    (r"$2{,}2$ kW $\times$ $3$ h $= 6{,}6$ kWh par jour", "vert", 0.62),
    (r"$6{,}6 \times 30 = 198$ kWh en $30$ jours", "navy", 0.62),
    (r"$198 \times 0{,}25 = 49{,}50$ €", "vert", 0.62)], w=5.6),
    noeud(2.8, -2.85, r"$6{,}6$ kWh $= 6{,}6 \times 3~600~000$ J", f"cel,text={VD}", "north"))

# ====================================================================== épreuve
FIGURES["x_contexte"] = fig(installation())

FIGURES["x1_corrige"] = fig(
    cuve(0.9, 0.0),
    noeud(0.9, 0.95, "biogaz", "cel", "center"),
    _c.flamme_(3.0, 0.1, h=0.9, w=0.32),
    f"\\draw[otNavy,line width=0.8pt,-{{Stealth[length=2.2mm]}}] (1.75,0.6) -- (2.55,0.6);\n",
    noeud(3.5, 0.55, r"il brûle :\\son énergie\\était stockée", "cel,text=otMuted", "west"),
    noeud(2.6, -0.2, r"énergie chimique", f"cel,text={VD}", "north"))

s = boite(2.6, 0, 3.4, 0.62, r"récolte et fumier", "vert")
s += boite(2.6, -1.25, 3.4, 0.62, r"cuve : biogaz", "navy")
s += boite(2.6, -2.5, 3.4, 0.62, r"électricité", "navy")
s += fleche(2.6, -0.35, 2.6, -0.9) + fleche(2.6, -1.6, 2.6, -2.15)
s += f"\\draw[{VD},line width=1pt,-{{Stealth[length=2.2mm]}},rounded corners=6pt] (0.9,-2.5) -- (0.25,-2.5) -- (0.25,0) -- (0.85,0);\n"
s += noeud(0.15, -1.25, r"chaque\\année", f"cel,text={VD}", "east")
s += noeud(2.6, -3.0, r"se reconstitue vite : renouvelable", f"cel,text={VD}", "north")
FIGURES["x2_corrige"] = fig(s)

FIGURES["x3_corrige"] = fig(_c.chaine([("res", "biogaz"), ("conv", "moteur"), ("conv", "alternateur")],
                                      ["chimique", "de mouvement"], [("électrique", "utile : réseau"), ("thermique", "perdue")], w=2.8)
                            + noeud(-1.6, 0.0, "1", f"cel,text={VD}") + noeud(-1.6, -1.8, "2", f"cel,text={VD}")
                            + noeud(-1.6, -3.6, "3", f"cel,text={VD}"))

FIGURES["x4_corrige"] = fig(_c.chaine([("res", "biogaz"), ("conv", "moteur")], ["chimique"],
                                      [("de mouvement", "utile : alternateur"), ("thermique", "perdue")], w=2.8)
                            + noeud(0.0, -4.6, r"la chaleur du moteur ne sert pas\\au but : c’est de l’énergie perdue", f"cel,text={VD}", "north"))

K5 = 0.0082
FIGURES["x5_corrige"] = fig(barre("x5_corrige", 650, [(270, "otGreen!25", VD, r"utile\\(mouvement)"), (380, "red!12", ROUGE, r"perdue\\(thermique)")], K5, unite="kJ"),
                            noeud(650 * K5 / 2, -1.2, r"$650 - 270 = 380$ kJ perdus", f"cel,text={VD}", "north"))

BILAN = [("moteur", 650, 270, 380), ("alternateur", 270, 240, 30), ("installation", 650, 240, 410)]
FIGURES["x6_corrige"] = fig(tableau(
    [["en kJ", "reçue", "utile", "perdue"]] + [[nom, f"${r}$", f"${u}$", f"${p}$"] for nom, r, u, p in BILAN],
    [2.4, 1.5, 1.5, 1.5],
    styles=[["cel,text=otMuted"] * 4, ["cel"] * 4, ["cel"] * 3 + [f"cel,text={VD}"], [f"cel,text={VD}"] * 4]),
    noeud(3.45, -2.4, r"reçue $=$ utile $+$ perdue, sur chaque ligne", f"cel,text={VD}", "north"))

FIGURES["x7_corrige"] = fig(pile_boites([
    (r"$P = 250$ kW \quad $t = 20$ h", "navy", 0.62),
    (r"$E = P \times t = 250 \times 20 = 5~000$ kWh", "vert", 0.62)], w=5.2))

FIGURES["x8_corrige"] = fig(pile_boites([
    (r"énergie d’une journée : $5~000$ kWh", "navy", 0.62),
    (r"$5~000 \times 0{,}18 = 900$ €", "vert", 0.62)], w=6.0),
    noeud(3.0, -1.85, r"$250 \times 0{,}18 = 45$ € : puissance, faux", f"cel,text={ROUGE}", "north"))
