# -*- coding: utf-8 -*-
r"""Figures du quiz « Actions mécaniques et forces » (physique-chimie 3e, notion 524).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : chaque force part de son point d'application (poids et poussée d'Archimède en G, action d'une corde ou
d'une sangle à son point d'attache et le long de celle-ci, frottements au contact), une couleur par force, longueurs
à l'échelle annoncée (constantes ci-dessous, relues par verif_quiz.py) ; deux forces qui se compensent ont des
flèches de même longueur. Énoncés sans vert ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig524_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
personnage, echelle, PEAU = _cours.personnage, _cours.echelle, _cours.PEAU

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB, LM = "legV", "legO", "legN", "legG", "legR", "legB", "legM"
CR, CB, CO, CM = "red!70!black", "blue!65!black", "otOrange", "violet!75!black"   # poids, poussée/support, traction, frottements

# ---------------------------------------------------------------- données relues par verif_quiz.py
A4 = [("La laisse du chien", 5, 15), ("Le poids du sac de courses", 3.4, 25),
      ("La poussée sur la balançoire", 2, 65), ("Le vent sur le parasol", 0.8, 250)]   # (force, longueur cm, N par cm)
A5 = {"L_cm": 4, "ech": 35, "attache": (0.9, 0.6), "mains": (5.0, 1.55)}
C2 = {"L_cm": 2.4, "ech": 250}
C4 = {"P": 3, "A": 24, "ech": 8}                     # N, N, N par cm
X = {"P": 24000, "F": 750, "ech": 8000, "ech_h": 500}  # épreuve : poids, corde (N), échelles (N par cm)
X8 = {"A": 2, "B": 3, "C": -3}                       # longueur (cm) de la flèche du poids, signe = sens (négatif : vers le haut)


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
    """Coche verte (réponse validée), coin bas-gauche en (x, y)."""
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    """Notes précédées d'une coche verte sur la dernière ligne."""
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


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


def doi(objets, liens, systeme):
    """Diagramme objet-interaction : objets {nom: (x, y)}, liens (a, b, contact, couleur)."""
    s = ""
    for nom, (x, y) in objets.items():
        st = "objet,fill=otOrange!20" if nom == systeme else "objet"
        s += f"\\node[{st}] ({nom.replace(' ', '')}) at ({f(x)},{f(y)}) {{{nom}}};\n"
    for a, b, contact, col in liens:
        st = f"{col},line width=1.1pt" + ("" if contact else ",dashed")
        s += f"\\draw[{st}] ({a.replace(' ', '')}) -- ({b.replace(' ', '')});\n"
    return s


def legende_doi(y, col_plein="otNavy", col_tirets="otNavy"):
    s = f"\\draw[{col_plein},line width=1.1pt] (0.0,{f(y)}) -- (0.7,{f(y)});\n" + noeud(0.8, y, "contact", "leg", "west")
    s += f"\\draw[{col_tirets},line width=1.1pt,dashed] (2.9,{f(y)}) -- (3.6,{f(y)});\n" + noeud(3.7, y, "à distance", "leg", "west")
    return s


def sol(x0, x1, y=0.0):
    return f"\\fill[brown!22] ({f(x0)},{f(y - 0.25)}) rectangle ({f(x1)},{f(y)});\n"


def eau(x0, x1, y0=0.0, y1=-0.6):
    return (f"\\fill[blue!10] ({f(x0)},{f(y1)}) rectangle ({f(x1)},{f(y0)});\n"
            f"\\draw[blue!45,line width=0.7pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y0)});\n")


# ====================================================================== quiz 1 : actions mécaniques, forces
def a1():
    s = sol(-0.3, 5.2) + noeud(1.0, -0.3, "Terre", LG, "north")
    s += "\\filldraw[fill=red!55,draw=otInk!70,line width=0.6pt] (0.05,3.0) ellipse (0.27 and 0.33);\n"
    s += "\\draw[brown!60!black,line width=2pt,line cap=round] (0.05,2.67) -- (0.05,2.3);\n"
    s += f"\\draw[{VD},dashed,line width=0.9pt] (1.0,1.78) -- (1.0,0.03);\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (1.0,2.0) circle (0.22);\n"
    s += notes(1.55, 3.1, [("l’air touche la balle :", LN), ("contact", LN), ("la raquette ne la touche plus", LG)])
    s += notes_coche(1.55, 1.55, [("la Terre l’attire sans", LV), ("la toucher : action", LV), ("à distance (le poids)", LV)])
    return fig(s)


def a2():
    s = eau(-0.2, 6.4, 0.0, -0.3)
    s += "\\filldraw[fill=otOrange!50,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (0.9,0) rectangle (3.1,0.12);\n"
    s += "\\draw[otInk!75,line width=1.0pt] (2.3,0.12) -- (2.3,2.5);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,line join=round] (2.28,0.45) -- (2.28,2.45) -- (1.15,0.55) -- cycle;\n"
    for y in (0.85, 1.35, 1.85):
        xh = 1.15 + (y - 0.55) / 1.9 * 1.13
        s += f"\\draw[flN] (-0.1,{f(y)}) -- ({f(xh - 0.07)},{f(y)});\n" + point(xh, y, 0.06, VD)
    s += noeud(0.35, 1.95, "vent", LN, "south")
    s += notes(2.75, 2.35, [("le vent : de l’air", LN), ("en mouvement", LN)])
    s += notes_coche(2.75, 1.35, [("il touche la voile :", LV), ("action de contact", LV)])
    return fig(s)


def a3():
    lignes = [["situation", "effet"], ["voiture", "mettre en mouvement"], ["pétanque", "arrêter"],
              ["billard", "modifier la trajectoire"], ["arc", "déformer"]]
    s, w, bas = tableau(lignes, [1.9, 4.5], h=0.52, verts={(i, 1) for i in range(1, 5)})
    s += notes(0, bas - 0.12, [("elle peut aussi arrêter, dévier, déformer", LG)])
    return fig(s)


def a4():
    s = ""
    for i, (nom, L, e) in enumerate(sorted(A4, key=lambda t: t[1] * t[2])):
        y = -1.05 * i
        s += f"\\node[num,draw={VD},text={VD}] at (-0.4,{f(y)}) {{{i + 1}}};\n"
        s += noeud(0, y + 0.14, f"{nom[0].lower() + nom[1:]} : ${fr(L) if L % 1 else int(L)} \\times {e}$", LN, "south west")
        s += fo(0, y, L, 0, CB)
        s += noeud(L + 0.14, y, f"$= {round(L * e)}$ N", LV, "west")
    s += notes(-0.6, -3.75, [("$75 < 85 < 130 < 200$ (en N)", LV), ("la flèche la plus longue n’est pas", LO), ("la force la plus forte", LO)])
    return fig(s)


def a5(cor):
    (ax, ay), (mx, my) = A5["attache"], A5["mains"]
    u = ((mx - ax), (my - ay))
    n = math.hypot(*u)
    ang = math.degrees(math.atan2(u[1], u[0]))
    s = sol(-0.2, 6.0)
    s += "\\filldraw[fill=brown!35,draw=brown!60!black,line width=0.7pt] (0,0) rectangle (0.9,0.75);\n"
    s += "\\draw[brown!60!black,line width=0.5pt] (0.45,0.75) -- (0.45,0.45);\n"
    s += f"\\draw[brown!70!black,line width=1.1pt] ({f(ax)},{f(ay)}) -- ({f(mx)},{f(my)});\n"
    s += personnage(5.45, 0, 2.0, haut="teal!60", bras=[(mx, my)], sens=-1)
    s += fo(ax, ay, A5["L_cm"], ang, CO)
    mid = (ax + 2 * u[0] / n, ay + 2 * u[1] / n)
    s += noeud(mid[0] - 0.33 * u[1] / n, mid[1] + 0.33 * u[0] / n, "$\\vec{F}$", LO, "south")
    s += noeud(3.8, 0.95, "sangle", LG, "north") + noeud(0.45, -0.3, "carton", LG, "north") + noeud(5.3, -0.3, "déménageur", LG, "north")
    s += echelle(-0.2, 2.75, 1, f"$1$ cm $\\leftrightarrow {A5['ech']}$ N")
    if cor:
        s += f"\\draw[{VD},line width=0.9pt] ({f(ax)},{f(ay)}) circle (0.14);\n"
        s += rappel(ax - 0.1, ay + 0.12, 0.6, 1.62) + noeud(0.6, 1.62, "point d’attache", LV, "south")
        s += notes(-0.2, -0.85, [("direction : celle de la sangle, inclinée", LV), ("sens : vers le haut, vers le déménageur", LV),
                                 (f"valeur : ${A5['L_cm']} \\times {A5['ech']} = {A5['L_cm'] * A5['ech']}$ N", LV),
                                 ("la sangle touche le carton : contact", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ====================================================================== quiz 2 : diagramme objet-interaction, actions réciproques
def b1():
    s = doi({"oiseau": (2.6, 1.5), "air": (0.9, 0), "Terre": (4.3, 0)},
            [("oiseau", "air", True, "otNavy"), ("oiseau", "Terre", False, VD)], "oiseau")
    s += legende_doi(-0.95, "otNavy", VD)
    s += notes(0.0, -1.4, [("la Terre agit sans toucher l’oiseau :", LV), ("trait en pointillés", LV)])
    return fig(s)


def b2_enonce():
    s = "\\fill[otInk!6] (-0.2,-0.2) rectangle (4.6,3.45);\n" + noeud(-0.1, 3.38, "mur", LG, "north west")
    s += "\\draw[otInk!70,line width=0.7pt,line join=round] (1.2,2.2) -- (2.0,3.0) -- (2.8,2.2);\n"
    s += "\\fill[otInk!85] (2.0,3.0) circle (0.065);\n"
    s += "\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.8pt] (0.9,0.5) rectangle (3.1,2.2);\n"
    s += "\\fill[cyan!15] (1.1,0.7) rectangle (2.9,2.0);\n"
    s += "\\fill[brown!30] (1.1,0.7) -- (1.1,1.2) .. controls (1.8,1.6) and (2.3,1.0) .. (2.9,1.3) -- (2.9,0.7) -- cycle;\n"
    s += "\\fill[yellow!70] (2.45,1.65) circle (0.18);\n"
    s += rappel(2.07, 3.0, 3.05, 3.0) + noeud(3.1, 3.0, "clou", LN, "west")
    s += rappel(2.45, 2.6, 3.35, 2.6) + noeud(3.4, 2.6, "ficelle", LN, "west")
    s += noeud(2.0, 0.42, "tableau, vu de face", LN, "north")
    return fig(s)


def b2_corrige():
    s = doi({"tableau": (3.0, 1.4), "ficelle": (3.0, 2.9), "clou": (0.9, 2.9), "mur": (1.0, 0.1), "Terre": (5.0, 0.1)},
            [("tableau", "ficelle", True, VD), ("tableau", "mur", True, VD), ("tableau", "Terre", False, VD), ("ficelle", "clou", True, "otMuted")],
            "tableau")
    s += legende_doi(-0.75, VD, VD)
    s += notes_coche(0.0, -1.15, [("trois traits partent du tableau : 3 forces", LV)])
    s += notes(0.0, -1.65, [("le clou touche la ficelle, pas le tableau", LG)])
    return fig(s)


def quille(x):
    g = [(-0.15, 0.02), (-0.3, 0.45), (-0.27, 0.7), (-0.12, 0.98), (-0.14, 1.15), (-0.11, 1.35), (0.0, 1.45)]
    pts = g + [(-a, b) for a, b in reversed(g[:-1])]
    return (f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt,line join=round] plot[smooth cycle] coordinates "
            f"{{{' '.join(f'({f(x + a)},{f(b)})' for a, b in pts)}}};\n"
            f"\\fill[red!60] ({f(x - 0.13)},1.02) rectangle ({f(x + 0.13)},1.1);\n")


def b3():
    s = "\\fill[brown!15] (-0.7,-0.2) rectangle (4.6,0);\n"
    s += "\\filldraw[fill=otInk!70,draw=otInk!90,line width=0.6pt] (1.3,0.5) circle (0.5);\n"
    for dx, dy in ((-0.12, 0.2), (0.08, 0.25), (-0.02, 0.05)):
        s += point(1.3 + dx, 0.5 + dy, 0.05, "white")
    s += quille(2.1)
    s += fo(1.8, 0.5, 1.2, 0, CB, "$\\vec{F}_{B/Q}$", LB, "west")
    s += fo(1.8, 0.5, 1.2, 180, CO, "$\\vec{F}_{Q/B}$", LO, "east", dx=-0.1)
    s += notes(-0.7, -0.35, [("B : boule ; Q : quille", LG), ("même direction, sens opposés", LV)])
    s += notes_coche(-0.7, -1.31, [("même longueur : même valeur", LV)])
    return fig(s)


def b4():
    s = eau(-0.7, 5.6, 0.0, -1.35)
    s += "\\filldraw[fill=brown!45,draw=brown!65!black,line width=0.7pt,line join=round] (1.0,0.35) -- (3.6,0.35) -- (3.3,-0.25) -- (1.3,-0.25) -- cycle;\n"
    s += personnage(2.3, 0.45, 1.1, haut="teal!60", assis="plie", sens=-1, bras=[(1.75, 0.85)])
    s += "\\draw[brown!70!black,line width=1.2pt,line cap=round] (1.75,0.85) -- (0.55,-0.45);\n"
    s += "\\filldraw[fill=brown!60,draw=brown!70!black] (0.5,-0.5) ellipse (0.09 and 0.2);\n"
    s += fo(0.5, -0.5, 1.0, 180, CO) + fo(0.5, -0.5, 1.0, 0, VD)
    s += noeud(0.0, -0.66, "rames sur l’eau", LO, "north") + noeud(1.35, -0.66, "eau sur les rames", LV, "north west")
    s += "\\draw[flN] (3.0,1.75) -- (4.3,1.75);\n" + noeud(3.65, 1.92, "sens du mouvement", LN, "south")
    s += notes_coche(-0.7, -1.55, [("l’eau pousse les rames vers l’avant :", LV), ("c’est elle qui fait avancer la barque", LV)])
    return fig(s)


def b5():
    s = "\\fill[otInk!12] (-0.3,-0.12) rectangle (5.0,0);\n"
    s += "\\filldraw[fill=otNavy!22,draw=otInk!75,line width=0.7pt] (0,0.3) rectangle (2.0,1.6);\n"
    s += "\\filldraw[fill=otNavy!40,draw=otInk!75,line width=0.7pt,rounded corners=2pt] (2.0,0.3) rectangle (2.8,1.15);\n"
    s += "\\fill[white] (2.35,0.75) rectangle (2.7,1.05);\n"
    for x in (0.45, 1.5, 2.4):
        s += f"\\fill[otInk!85] ({x},0.27) circle (0.27);\n\\fill[otInk!30] ({x},0.27) circle (0.1);\n"
    s += "\\filldraw[fill=red!40,draw=otInk!75,line width=0.7pt,line join=round] (2.8,0.22) -- (4.6,0.22) -- (4.6,0.7) -- (4.25,0.7) -- (4.0,1.02) -- (3.3,1.02) -- (3.05,0.7) -- (2.8,0.7) -- cycle;\n"
    for x in (3.2, 4.2):
        s += f"\\fill[otInk!85] ({x},0.22) circle (0.22);\n\\fill[otInk!30] ({x},0.22) circle (0.08);\n"
    s += fo(2.8, 0.48, 1.3, 0, CB) + fo(2.8, 0.48, 1.3, 180, CO)
    s += noeud(1.0, 1.65, "camion", LG, "south") + noeud(3.7, 1.07, "voiture", LG, "south")
    s += notes(-0.3, -0.3, [("bleue : camion sur voiture", LB), ("orange : voiture sur camion", LO),
                            ("même valeur, même direction,", LV), ("sens opposés", LV)])
    s += notes_coche(-0.3, -2.22, [("sur deux objets différents :", LV), ("elles ne se compensent pas", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_enonce"] = b2_enonce()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : forces qui se compensent, poussée d'Archimède
def c1():
    s = "\\fill[otInk!20] (0.2,3.25) rectangle (2.2,3.45);\n\\draw[otInk!70,line width=0.9pt] (1.2,3.25) -- (1.2,1.6);\n"
    s += "\\filldraw[fill=otSky,draw=otInk!75,line width=0.8pt] (0.5,0) rectangle (1.9,1.6);\n\\draw[otInk!50,line width=0.6pt] (1.2,0.08) -- (1.2,1.25);\n"
    s += fo(1.2, 1.6, 1.4, 90, CB, "$\\vec{T}$", LB, "west", dy=-0.25)
    s += point(1.2, 0.8, 0.05) + noeud(1.12, 0.8, "G", "leg", "east")
    s += fo(1.2, 0.8, 1.4, -90, CR, "$\\vec{P}$", LR, "west", dy=0.2)
    s += "\\draw[flN] (0.1,0.2) -- (0.1,1.4);\n" + noeud(0.0, 0.8, "monte", LN, "east")
    s += notes(2.45, 3.3, [("$\\vec{T}$ : câble ; $\\vec{P}$ : poids", LG), ("ligne droite, vitesse", LN), ("constante :", LN)])
    s += notes_coche(2.45, 1.86, [("les forces se", LV), ("compensent", LV)])
    s += notes(2.45, 0.72, [("même longueur,", LV), ("sens opposés", LV)])
    return fig(s)


def c2():
    L = C2["L_cm"]
    s = sol(-2.3, 4.6)
    s += "\\filldraw[fill=otNavy!30,draw=otInk!75,line width=0.7pt,rounded corners=2pt] (0,0.6) rectangle (1.6,1.3);\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.7pt] (0,1.3) -- (0,1.6) .. controls (0.1,1.95) and (0.7,1.95) .. (0.85,1.3) -- cycle;\n"
    for x in (0.35, 1.25):
        s += f"\\draw[otInk!80,line width=0.8pt] ({x},0.35) circle (0.33);\n\\fill[otInk!80] ({x},0.35) circle (0.05);\n"
    s += "\\draw[otInk!75,line width=1.0pt] (1.6,0.8) -- (1.9,0.8);\n"
    s += fo(1.9, 0.8, L, 0, VD, "$\\vec{F}$ (cheval)", LV, "south", dx=-L / 2, dy=0.1)
    s += fo(0.35, 0.0, L, 180, CM, "$\\vec{f}$ (frottements)", LM, "north", dx=L / 2, dy=-0.3)
    s += echelle(-2.2, 2.3, 1, f"$1$ cm $\\leftrightarrow {C2['ech']}$ N")
    v = round(L * C2["ech"])
    s += notes(-2.3, -0.95, [(f"$f = {fr(L)} \\times {C2['ech']} = {v}$ N", LV)])
    s += notes_coche(-2.3, -1.43, [(f"vitesse constante : $F = f = {v}$ N", LV)])
    return fig(s)


def c3():
    s = sol(-1.6, 5.0)
    s += "\\filldraw[fill=red!40,draw=otInk!75,line width=0.7pt,line join=round] (0,0.22) -- (2.4,0.22) -- (2.4,0.72) -- (2.0,0.72) -- (1.75,1.12) -- (0.75,1.12) -- (0.5,0.72) -- (0,0.72) -- cycle;\n"
    for x in (0.5, 1.9):
        s += f"\\fill[otInk!85] ({x},0.22) circle (0.22);\n\\fill[otInk!30] ({x},0.22) circle (0.08);\n"
    s += fo(1.9, 0.0, 1.3, 0, CO, "$\\vec{F}$", LO, "south", dx=-0.65, dy=0.05)
    s += fo(0.0, 0.47, 1.3, 180, CM, "$\\vec{f}$", LM, "south", dx=0.65, dy=0.08)
    s += "\\draw[flN] (2.9,1.3) -- (4.2,1.3);\n" + noeud(3.55, 1.47, "sens du mouvement", LN, "south")
    s += notes(-1.6, -0.45, [("$\\vec{F}$ : force motrice ; $\\vec{f}$ : frottements", LG)])
    s += notes_coche(-1.6, -0.93, [("même longueur : $F = f$,", LV), ("elles se compensent", LV)])
    s += notes(-1.6, -1.89, [("si $F > f$, la voiture accélère", LO)])
    return fig(s)


def c4():
    k = C4["ech"]
    s = f"\\fill[blue!10] (-0.5,-2.95) rectangle (4.0,3.5);\n\\draw[blue!45,line width=0.7pt] (-0.5,3.5) -- (4.0,3.5);\n"
    s += "\\filldraw[fill=yellow!60!orange,draw=otInk!70,line width=0.6pt,rounded corners=1.5pt] (0,-0.12) rectangle (2.0,0.12);\n"
    s += f"\\draw[{PEAU},line width=3.2mm,line cap=round] (1.75,0.35) -- (2.55,1.75);\n\\fill[{PEAU}] (1.62,0.28) ellipse (0.24 and 0.14);\n"
    s += noeud(2.75, 1.8, "main", LG, "west")
    s += fo(1.0, 0.0, C4["A"] / k, 90, CB, "$\\vec{A}$", LB, "west", dy=-0.2)
    s += fo(1.0, 0.0, C4["P"] / k, -90, CR, "$\\vec{P}$", LR, "east", dx=-0.12, dy=0.05)
    s += fo(1.6, 0.12, (C4["A"] - C4["P"]) / k, -90, VD, "$\\vec{F}_{\\text{main}}$", LV, "west", dy=0.15)
    s += echelle(-0.4, -3.35, 1, f"$1$ cm $\\leftrightarrow {k}$ N")
    s += notes(-0.5, -3.75, [(f"vers le haut : $A = {C4['A']}$ N", LB), (f"vers le bas : $P = {C4['P']}$ N et la main", LR)])
    s += notes_coche(-0.5, -4.71, [("immobile : $P + F_{\\text{main}} = A$", LV), (f"$F_{{\\text{{main}}}} = {C4['A']} - {C4['P']} = {C4['A'] - C4['P']}$ N", LV)])
    return fig(s)


def verre_glacon():
    s = "\\fill[blue!12] (0.17,0.1) -- (1.93,0.1) -- (2.0,2.0) -- (0.1,2.0) -- cycle;\n"
    s += "\\filldraw[fill=cyan!12,draw=cyan!50!black,line width=0.7pt,rounded corners=1.5pt] (0.65,1.28) rectangle (1.45,2.08);\n"
    s += "\\draw[blue!50,line width=0.7pt] (0.1,2.0) -- (0.65,2.0);\n\\draw[blue!50,line width=0.7pt] (1.45,2.0) -- (2.0,2.0);\n"
    s += "\\draw[otInk!70,line width=0.9pt,line join=round] (0.0,2.7) -- (0.15,0.0) -- (1.95,0.0) -- (2.1,2.7);\n"
    s += fo(1.05, 1.68, 1.3, 90, CB, "$\\vec{A}$", LB, "west")
    s += fo(1.05, 1.68, 1.3, -90, CR, "$\\vec{P}$", LR, "west")
    s += noeud(1.11, 1.56, "G", "leg", "west")
    s += rappel(1.47, 1.85, 2.55, 2.3) + noeud(2.6, 2.3, "glaçon", LN, "west")
    s += rappel(1.85, 0.8, 2.55, 0.8) + noeud(2.6, 0.8, "eau", LN, "west")
    return s


def c5(cor):
    s = verre_glacon()
    if cor:
        s += notes(-0.2, -0.3, [("$\\vec{A}$ : action de l’eau, de contact", LB), ("$\\vec{P}$ : action de la Terre, à distance", LR),
                                ("même longueur : elles se compensent", LV)])
        s += notes_coche(-0.2, -1.74, [("un seul objet (le glaçon), deux acteurs :", LV), ("ce ne sont pas des actions réciproques", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ====================================================================== épreuve : le voilier remorqué
H_CORDE = 0.75                     # hauteur de la corde (taquet de proue)


def voilier(x0, k=1.0, taquet=True):
    """Voilier, voiles baissées (proue à droite). Renvoie (dessin, G, A) : G centre du voilier, A point d'attache de la corde."""
    L = 2.4 * k
    s = (f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,line join=round] ({f(x0)},{f(0.35 * k)}) -- ({f(x0 + L)},{f(0.35 * k)}) "
         f"-- ({f(x0 + L - 0.5 * k)},{f(-0.25 * k)}) -- ({f(x0 + 0.15 * k)},{f(-0.25 * k)}) -- cycle;\n")
    s += f"\\draw[otNavy!70,line width=1.2pt] ({f(x0 + 0.06 * k)},{f(0.2 * k)}) -- ({f(x0 + L - 0.15 * k)},{f(0.2 * k)});\n"
    xm = x0 + 0.9 * k
    s += f"\\draw[otInk!75,line width=1.0pt] ({f(xm)},{f(0.35 * k)}) -- ({f(xm)},{f(2.0 * k)});\n"
    s += f"\\draw[otInk!75,line width=0.9pt] ({f(xm)},{f(0.6 * k)}) -- ({f(x0 + 0.15 * k)},{f(0.6 * k)});\n"
    s += f"\\filldraw[fill=otInk!10,draw=otInk!50,line width=0.5pt,rounded corners=1.5pt] ({f(x0 + 0.2 * k)},{f(0.62 * k)}) rectangle ({f(xm - 0.05 * k)},{f(0.74 * k)});\n"
    A = (x0 + L - 0.2 * k, H_CORDE * k)
    if taquet:
        s += f"\\draw[otInk!75,line width=1.0pt] ({f(A[0])},{f(0.35 * k)}) -- ({f(A[0])},{f(A[1])});\n"
    G = (x0 + 1.25 * k, 0.05 * k)
    return s, G, A


def bateau_moteur(x0):
    s = ("\\filldraw[fill=red!40,draw=otInk!75,line width=0.8pt,line join=round] "
         f"({f(x0)},0.35) -- ({f(x0 + 1.95)},0.35) -- ({f(x0 + 1.55)},-0.22) -- ({f(x0 + 0.1)},-0.22) -- cycle;\n")
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] ({f(x0 + 0.55)},0.35) rectangle ({f(x0 + 1.3)},0.8);\n"
    s += f"\\fill[cyan!25] ({f(x0 + 0.95)},0.48) rectangle ({f(x0 + 1.2)},0.7);\n"
    s += f"\\draw[otInk!75,line width=1.0pt] ({f(x0 + 0.12)},0.35) -- ({f(x0 + 0.12)},{f(H_CORDE)});\n"
    return s, (x0 + 0.12, H_CORDE)


def x_contexte():
    s = eau(-0.2, 6.3)
    v, G, A = voilier(0)
    b, B = bateau_moteur(4.25)
    s += v + b + f"\\draw[brown!70!black,line width=1.0pt] ({f(A[0])},{f(A[1])}) -- ({f(B[0])},{f(B[1])});\n"
    xd = 3.3
    s += f"\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.6pt] ({f(xd - 0.28)},{f(H_CORDE - 0.09)}) rectangle ({f(xd + 0.28)},{f(H_CORDE + 0.09)});\n"
    s += rappel(xd, H_CORDE + 0.1, xd, 1.25) + noeud(xd, 1.25, "dynamomètre : $750$ N", LN, "south")
    s += noeud(2.7, H_CORDE - 0.15, "corde", LG, "north west")
    s += "\\draw[flN] (3.7,2.2) -- (5.0,2.2);\n" + noeud(4.35, 2.37, "sens du mouvement", LN, "south")
    s += noeud(1.6, -0.65, "voilier (voiles baissées)", LG, "north") + noeud(5.2, -0.65, "bateau à moteur", LG, "north")
    return fig(s)


def x1():
    s = eau(-0.3, 3.3)
    v, G, A = voilier(0)
    s += v + f"\\draw[brown!70!black,line width=1.0pt] ({f(A[0])},{f(A[1])}) -- (3.3,{f(A[1])});\n"
    s += f"\\draw[{VD},dashed,line width=0.9pt] ({f(G[0])},{f(G[1])}) -- ({f(G[0])},-1.0);\n" + point(G[0], G[1], 0.05)
    s += noeud(G[0], -1.05, "Terre", LV, "north")
    s += notes(3.5, 2.35, [("corde : contact", LN), ("eau : contact", LN)])
    s += notes_coche(3.5, 1.39, [("Terre : à distance", LV), ("(le poids)", LV)])
    return fig(s)


def x2():
    s = eau(-0.3, 4.8)
    v, G, A = voilier(0)
    s += v + f"\\draw[brown!70!black,line width=1.0pt] ({f(A[0])},{f(A[1])}) -- (4.8,{f(A[1])});\n"
    s += fo(A[0], A[1], 1.6, 0, VD, "$\\vec{F}$ (corde)", LV, "south", dx=-0.8, dy=0.1)
    s += f"\\draw[{VD},line width=0.9pt] ({f(A[0])},{f(A[1])}) circle (0.14);\n"
    s += rappel(A[0] + 0.1, A[1] - 0.12, 3.3, -0.85) + noeud(3.3, -0.85, "point d’attache de la corde", LV, "north")
    s += notes_coche(-0.3, -1.45, [("horizontale, le long de la corde,", LV), ("vers l’avant (vers le bateau à moteur)", LV)])
    return fig(s)


def x3():
    s = doi({"voilier": (2.7, 1.6), "corde": (0.85, 0.35), "eau": (2.7, -0.2), "Terre": (4.55, 0.35)},
            [("voilier", "corde", True, VD), ("voilier", "eau", True, VD), ("voilier", "Terre", False, "otNavy")], "voilier")
    s += legende_doi(-1.05, VD, "otNavy")
    s += notes_coche(0.0, -1.45, [("2 traits pleins : la corde et l’eau", LV)])
    s += notes(0.0, -1.95, [("1 trait en pointillés : la Terre", LN)])
    return fig(s)


def x4():
    s = eau(-0.3, 4.6)
    v, G, A = voilier(0)
    s += v + f"\\draw[brown!70!black,line width=1.0pt] ({f(A[0])},{f(A[1])}) -- (4.6,{f(A[1])});\n"
    s += fo(A[0], A[1], 1.1, 0, CO, "$750$ N", LO, "south", dx=-0.55, dy=0.1)
    s += fo(A[0], A[1], 1.1, 180, VD, "$750$ N", LV, "south", dx=0.55, dy=0.1)
    s += notes(-0.3, -0.8, [("sur le voilier : corde $\\rightarrow$ vers l’avant", LO), ("sur la corde : voilier $\\rightarrow$ vers l’arrière", LV)])
    s += notes_coche(-0.3, -1.76, [("même direction, sens opposés,", LV), ("même valeur : $750$ N", LV)])
    return fig(s)


def x5():
    k = X["ech_h"]
    L = X["F"] / k
    s = eau(-0.3, 6.0, 0.0, -0.75)
    v, G, A = voilier(1.7)
    s += v + f"\\draw[brown!70!black,line width=1.0pt] ({f(A[0])},{f(A[1])}) -- (6.0,{f(A[1])});\n"
    s += fo(A[0], A[1], L, 0, CO, "$\\vec{F}$ (corde)", LO, "south", dx=-L / 2, dy=0.1)
    S = (1.7 + 0.9, -0.12)
    s += fo(S[0], S[1], L, 180, VD, "$\\vec{f}$ (eau)", LV, "north", dx=L / 2, dy=-0.12)
    s += echelle(-0.2, 2.45, 1, f"$1$ cm $\\leftrightarrow {k}$ N")
    s += notes(-0.3, -1.0, [("ligne droite, vitesse constante :", LN), ("les forces se compensent", LV)])
    s += notes_coche(-0.3, -1.96, [(f"$f = F = {X['F']}$ N (flèches de ${fr(L)}$ cm)", LV)])
    return fig(s)


def x6():
    s = notes(0, 0, [("à l’horizontale : corde et frottements", LN), (f"se compensent (${X['F']}$ N chacun)", LV),
                     ("à la verticale : poids et poussée", LN), ("se compensent ($24\\,000$ N chacun)", LV)])
    s += notes_coche(0, -2.1, [("corde plus forte : le voilier accélère", LV), ("corde cassée : il ralentit", LV)])
    s += notes(0, -3.2, [("le poids (vertical) ne compense pas", LO), ("la corde (horizontale)", LO)])
    return fig(s)


def x7():
    k = X["ech"]
    L = X["P"] / k
    s = eau(-0.3, 6.5, 0.0, -3.3)
    v, G, A = voilier(0.5)
    s += v
    s += fo(G[0], G[1], L, 90, VD, "$\\vec{A}$ (poussée de l’eau)", LV, "west", dy=-0.15)
    s += fo(G[0], G[1], L, -90, CR, "$\\vec{P}$ (poids)", LR, "west", dy=0.15)
    s += rappel(G[0] - 0.08, G[1] - 0.06, 0.55, -0.9) + noeud(0.5, -0.9, "G", "leg", "east")
    s += echelle(2.75, -2.3, 1, f"$1$ cm $\\leftrightarrow 8\\,000$ N")
    s += notes(2.75, 2.2, [("à la verticale, immobile :", LN)])
    s += notes_coche(2.75, 1.72, [("$A = P = 24\\,000$ N", LV), ("$24\\,000 \\div 8\\,000 = 3$ cm", LV)])
    return fig(s)


def x8(cor):
    k = X["ech"]
    s = ""
    for i, (lettre, x0) in enumerate((("A", 0.0), ("B", 2.35), ("C", 4.7))):
        v, G, A = voilier(x0, k=0.8, taquet=False)
        s += eau(x0 - 0.15, x0 + 2.05, 0.0, -0.45) + v
        L = X8[lettre]
        s += fo(G[0], G[1], abs(L), -90 if L > 0 else 90, CR, "$\\vec{P}$", LR, "west")
        s += point(G[0], G[1], 0.04, "black")
        s += f"\\node[legN,num] at ({f(x0 + 0.15)},2.15) {{{lettre}}};\n"
        if cor:
            if lettre == "B":
                s += f"\\draw[{VD},line width=1.2pt,rounded corners=4pt] ({f(x0 - 0.2)},-3.25) rectangle ({f(x0 + 2.1)},2.5);\n"
                s += noeud(x0 + 0.95, -3.35, "juste : G, vers", LV, "north") + noeud(x0 + 0.95, -3.75, "le bas, $3$ cm", LV, "north")
            elif lettre == "A":
                s += noeud(x0 + 0.95, -3.35, "$2$ cm :", LO, "north") + noeud(x0 + 0.95, -3.75, "$16\\,000$ N", LO, "north")
            else:
                s += noeud(x0 + 0.95, -3.35, "dirigée", LO, "north") + noeud(x0 + 0.95, -3.75, "vers le haut", LO, "north")
    s += echelle(0.0, -4.45 if cor else -3.45, 1, f"$1$ cm $\\leftrightarrow 8\\,000$ N ; point noir : G")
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
