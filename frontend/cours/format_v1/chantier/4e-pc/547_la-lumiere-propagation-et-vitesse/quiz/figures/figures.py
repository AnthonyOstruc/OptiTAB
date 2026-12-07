# -*- coding: utf-8 -*-
r"""Figures du quiz « La lumière : propagation et vitesse » (physique-chimie 4e, notion 547).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : ampoule, oeil, soleil, lune, terre, astre, rayon, ombre, carte,
cote_h, personnage) : la lumière va de la source vers l'œil, en ligne droite (rayons fléchés dans le sens de
propagation) ; ombre construite avec les rayons tangents au ballon (calculés) ; schémas d'astres signalés « tailles et
distances non respectées ». Réponses en vert foncé ; énoncés et contexte sans vert et sans réponse ; aucun texte posé
sur un trait ; largeur ≤ 730 px. Points et intersections relus par verif_quiz.py (VISEE, BRANCHE).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig547_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
lab, fleche, cote_h, rayon, carte = _c.lab, _c.fleche, _c.cote_h, _c.rayon, _c.carte
ampoule, oeil, soleil, lune, terre, astre, personnage = _c.ampoule, _c.oeil, _c.soleil, _c.lune, _c.terre, _c.astre, _c.personnage
NON_RESPECTE = "(tailles et distances non respectées)"


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(corps) + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, st = {"navy": ("otSky", "otNavy", "cel"), "vert": ("otGreen!18", VD, f"cel,text={VD}")}[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def pile_boites(lignes, w=5.0, pas=0.4):
    s, y = "", 0.0
    for i, (t, ton, h) in enumerate(lignes):
        s += boite(w / 2, y - h / 2, w, h, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += f"\\draw[fl,{col}] ({f(w / 2)},{f(y - h - 0.04)}) -- ({f(w / 2)},{f(y - h - pas + 0.04)});\n"
        y -= h + pas
    return s


def tableau(lignes, larg, h=0.56, styles=None):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne_ in enumerate(lignes):
        for j, t in enumerate(ligne_):
            s += noeud((xs[j] + xs[j + 1]) / 2, -i * h - h / 2, t, styles[i][j] if styles else "cel")
    H = len(lignes) * h
    s += f"\\draw[tabT] (0,0) rectangle ({f(xs[-1])},{f(-H)});\n"
    for x in xs[1:-1]:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(-H)});\n"
    for i in range(1, len(lignes)):
        s += f"\\draw[tabT] (0,{f(-i * h)}) -- ({f(xs[-1])},{f(-i * h)});\n"
    return s


def etoile(x, y, r=0.22, fill="yellow!65", draw="otOrange!85!black"):
    pts = []
    for k in range(10):
        a = math.radians(90 + 36 * k)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"({f(x + rr * math.cos(a))},{f(y + rr * math.sin(a))})")
    return f"\\filldraw[fill={fill},draw={draw},line width=0.6pt,line join=round] " + " -- ".join(pts) + " -- cycle;\n"


def planete(x, y, r, fill="orange!35!yellow!50", draw="otOrange!80!black", bandes=False):
    s = astre(x, y, r, fill, draw)
    if bandes:
        for dy in (-0.35, 0.0, 0.35):
            w = r * math.sqrt(1 - dy * dy)
            s += f"\\draw[brown!55,line width=0.8pt] ({f(x - w * 0.92)},{f(y + dy * r)}) -- ({f(x + w * 0.92)},{f(y + dy * r)});\n"
    return s


# ====================================================================== quiz 1 : voir, propagation
FIGURES["a1_corrige"] = fig(
    tableau([["source primaire", "objets diffusants"], ["guirlande allumée", "planète Vénus"], ["", "panneau routier"], ["", "feuille blanche"]],
            [3.5, 3.2], h=0.52,
            styles=[["cel,text=otMuted"] * 2, [f"cel,text={VD}", "cel"], ["cel", "cel"], ["cel", "cel"]]),
    lab(3.2, -2.25, "seule la guirlande produit\\\\sa propre lumière ; les autres objets\\\\renvoient la lumière qu’ils reçoivent", LV, "north"))


def plafonnier(x, y, r=0.24):
    s = f"\\draw[otInk!70,line width=0.8pt] ({f(x)},{f(y + r + 0.55)}) -- ({f(x)},{f(y + r + 0.2)});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({f(x - 0.13)},{f(y + r - 0.03)}) rectangle ({f(x + 0.13)},{f(y + r + 0.2)});\n"
    for k in range(5):
        a = math.radians(-180 + 45 * k)
        s += (f"\\draw[otOrange!85!black,line width=0.7pt] ({f(x + (r + 0.07) * math.cos(a))},{f(y + (r + 0.07) * math.sin(a))}) -- "
              f"({f(x + (r + 0.2) * math.cos(a))},{f(y + (r + 0.2) * math.sin(a))});\n")
    return s + f"\\filldraw[fill=yellow!60,draw=otInk!75,line width=0.7pt] ({f(x)},{f(y)}) circle ({r});\n"


def pomme(x, y, r=0.2):
    s = f"\\filldraw[fill=red!65,draw=red!50!black,line width=0.6pt] ({f(x)},{f(y)}) circle ({r});\n"
    s += f"\\draw[brown!60!black,line width=0.8pt] ({f(x)},{f(y + r - 0.03)}) -- ({f(x + 0.04)},{f(y + r + 0.12)});\n"
    s += f"\\fill[green!50!black!70] ({f(x + 0.13)},{f(y + r + 0.07)}) ellipse (0.09 and 0.045);\n"
    return s


def cuisine():
    s = plafonnier(1.3, 2.4)
    s += "\\filldraw[fill=brown!30,draw=brown!60!black,line width=0.7pt] (1.9,0.72) rectangle (4.3,0.84);\n"
    s += "\\draw[brown!60!black,line width=1.2pt] (2.1,0.72) -- (2.1,0.0) (4.1,0.72) -- (4.1,0.0);\n"
    s += pomme(3.3, 1.04) + oeil(5.6, 1.9)
    s += lab(1.3, 3.25, "plafonnier", "leg", "south") + lab(3.03, 1.04, "pomme", "leg", "east") + lab(5.6, 1.6, "œil d’Inès", "leg", "north")
    s += rayon((1.48, 2.24), (3.12, 1.14)) + rayon((3.5, 1.12), (5.26, 1.82))
    s += rayon((3.38, 1.26), (3.75, 2.05))
    return s


FIGURES["a2_corrige"] = fig(cuisine(), lab(3.0, -0.15, "la pomme renvoie dans toutes\\\\les directions une partie de la\\\\lumière reçue ; une partie entre\\\\dans l’œil d’Inès", LV, "north"))

VISEE = {"oeil": (0.0, 0.0), "piquets": [(1.5, 0.0), (3.0, 0.0), (4.5, 0.0)]}


def visee(cor=False):
    s = oeil(0.0, 0.0, 1)
    for k, (x, y) in enumerate(VISEE["piquets"], 1):
        s += f"\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.7pt] ({f(x)},{f(y)}) circle (0.13);\n"
        s += lab(x, y + 0.25, f"n° {k}", "leg", "south")
    s += lab(2.25, 0.85, "piquets", "leg", "south")
    s += lab(0.0, -0.32, "œil du\\\\jardinier", "leg", "north") + lab(4.5, -0.35, "vue de dessus", "legG", "north")
    if cor:
        (x1, _), (x2, _), (x3, _) = VISEE["piquets"]
        s += rayon((x3 - 0.15, 0), (x2 + 0.15, 0)) + rayon((x2 - 0.15, 0), (x1 + 0.15, 0)) + rayon((x1 - 0.15, 0), (0.34, 0))
        s += lab(2.3, -1.15, "la lumière des piquets n° 2 et n° 3\\\\est arrêtée par le piquet n° 1 :\\\\l’œil et les trois piquets sont alignés", LV, "north")
    return fig(s)


FIGURES["a3_enonce"] = visee()
FIGURES["a3_corrige"] = visee(True)
OMBRE = {"S": (0.0, 1.2), "C": (2.0, 1.2), "r": 0.45, "xe": 4.6}
FIGURES["a4_corrige"] = fig(
    _c.ombre(rayons=True, noms=False, S=OMBRE["S"], C=OMBRE["C"], r=OMBRE["r"], xe=OMBRE["xe"]),
    lab(0.0, 0.6, "lampe", "leg", "north"), lab(2.0, 0.35, "ballon", "leg", "north"), lab(4.6, 3.25, "mur", "leg", "south"),
    lab(2.3, -1.0, "aucune lumière n’atteint le mur entre\\\\les deux rayons qui frôlent le ballon :\\\\c’est l’ombre portée", LV, "north"))

# rayon de soleil dans une chambre : fente du volet entre y = 2.6 et y = 2.8, direction (1 ; -0,7)
PENTE = -0.7
POUSSIERES = [(0.8, 2.12), (1.3, 1.82), (1.75, 1.45), (2.15, 1.2), (2.6, 0.9), (3.05, 0.55), (1.05, 1.95), (2.4, 0.98), (3.4, 0.3)]


def chambre(cor=False):
    s = "\\fill[yellow!28] (0,2.8) -- (4.0,0) -- (3.714,0) -- (0,2.6) -- cycle;\n"
    for x, y in POUSSIERES:
        s += f"\\fill[otInk!55] ({f(x)},{f(y)}) circle (0.03);\n"
    s += "\\draw[otInk!80,line width=2.4pt] (0,0) -- (0,2.6) (0,2.8) -- (0,3.4);\n"
    s += "\\draw[otInk!70,line width=0.9pt] (0,0) -- (5.6,0);\n"
    s += soleil(-0.9, 3.33, 0.22)
    s += lab(-0.9, 3.75, "Soleil", "leg", "south") + lab(-0.12, 1.6, "volet\\\\(fente)", "leg", "east")
    s += lab(2.8, -0.1, "sol de la chambre", "leg", "north") + oeil(5.0, 1.7)
    s += lab(5.0, 1.38, "œil", "leg", "north")
    if cor:
        s += rayon((-0.62, 3.13), (3.83, 0.02)) + rayon((0.0, 2.6), (3.70, 0.01))
        s += f"\\draw[otOrange!85!black,line width=0.7pt,dashed,-{{Stealth[length=1.8mm]}}] (2.15,1.2) -- (4.66,1.66);\n"
        s += lab(2.6, -0.65, "les poussières renvoient un peu\\\\de lumière vers l’œil ; le faisceau,\\\\rectiligne, va du Soleil vers le sol", LV, "north")
    else:
        s += lab(1.5, 2.35, "poussières", "leg", "west")
    return fig(s)


FIGURES["a5_enonce"] = chambre()
FIGURES["a5_corrige"] = chambre(True)

# ====================================================================== quiz 2 : vitesse, année-lumière
FIGURES["b1_corrige"] = fig(carte([("distance : $d = v \\times t$", LV), ("durée : $t = d \\div v$", LV), ("vitesse : $v = d \\div t$", LV),
                                    ("lumière : $300~000$ km/s", LV)], titre="les relations à connaître", larg=5.8))


def soleil_venus(cor=False):
    s = soleil(0.0, 0.0, 0.42) + planete(5.0, 0.0, 0.16, "yellow!25!white", "otInk!60")
    s += lab(0.0, -0.75, "Soleil", "leg", "north") + lab(5.0, -0.3, "Vénus", "leg", "north")
    s += rayon((0.72, 0.0), (4.8, 0.0)) + lab(2.75, 0.12, "lumière", "legO", "south")
    s += cote_h(0.0, 5.0, -1.45, "$d = 108$ millions de km", "leg")
    if cor:
        s += lab(2.5, -2.15, "$t = 108~000~000 \\div 300~000 = 360$ s,\\\\soit $6$ min", LV, "north")
        s += lab(2.5, -3.15, NON_RESPECTE, "legG", "north")
    else:
        s += lab(2.5, -2.1, "$t = ?$", "leg", "north") + lab(2.5, -2.65, NON_RESPECTE, "legG", "north")
    return fig(s)


FIGURES["b2_enonce"] = soleil_venus()
FIGURES["b2_corrige"] = soleil_venus(True)
FIGURES["b3_corrige"] = fig(pile_boites([("$d = 3$ km ; $v = 300~000$ km/s", "navy", 0.55),
                                         ("$t = 3 \\div 300~000 = 0{,}000~01$ s", "vert", 0.55),
                                         ("son du tonnerre : $3~000 \\div 340 \\approx 9$ s", "navy", 0.55)], w=5.8),
                            lab(2.9, -2.6, "on voit l’éclair presque aussitôt,\\\\le tonnerre arrive bien après", LV, "north"))


def terre_etoile(nom, al, cor_txt=None):
    s = terre(0.0, 0.0, 0.4) + etoile(5.2, 0.0, 0.3)
    s += lab(0.0, -0.55, "Terre", "leg", "north") + lab(5.2, -0.45, nom, "leg", "north")
    s += f"\\draw[otOrange!90!black,line width=1.0pt,-{{Stealth[length=2.4mm]}}] (4.85,0.0) -- (0.5,0.0);\n"
    s += lab(2.65, 0.12, "lumière de l’étoile", "legO", "south")
    s += cote_h(0.0, 5.2, -1.2, al, LV if cor_txt else "leg")
    if cor_txt:
        s += lab(2.6, -1.9, cor_txt, LV, "north")
    s += lab(2.6, -1.9 - (0.95 if cor_txt else 0.05), NON_RESPECTE, "legG", "north")
    return fig(s)


FIGURES["b4_corrige"] = terre_etoile("Rigel", "$860$ a.l. : une distance",
                                     "la lumière met $860$ ans à faire ce trajet ;\\\\ce n’est pas l’âge de l’étoile")
FIGURES["b5_enonce"] = terre_etoile("Altaïr", "$17$ a.l.")
FIGURES["b5_corrige"] = fig(carte([("lumière partie il y a $17$ ans", LV), ("$d \\approx 17 \\times 9{,}46 \\times 10^{12}$ km", "leg"),
                                    ("$d \\approx 1{,}6 \\times 10^{14}$ km", LV), ("plus loin que Proxima ($4{,}2$ a.l.)", LV)],
                                   titre="Altaïr, à $17$ a.l.", larg=6.0))

# ====================================================================== quiz 3 : invisible, dangers
COULEURS = ["violet!80", "blue!70", "cyan!70", "green!65", "yellow!85", "orange!85", "red!75"]


def spectre_q(cor_ir=True):
    s = "\\filldraw[fill=violet!14,draw=otInk!55,line width=0.6pt] (0,0) rectangle (1.3,0.55);\n"
    for k, c in enumerate(COULEURS):
        s += f"\\fill[{c}] ({f(1.3 + 0.45 * k)},0) rectangle ({f(1.75 + 0.45 * k)},0.55);\n"
    s += "\\draw[otInk!55,line width=0.6pt] (1.3,0) rectangle (4.45,0.55);\n"
    s += "\\filldraw[fill=red!12,draw=otInk!55,line width=0.6pt] (4.45,0) rectangle (5.75,0.55);\n"
    s += lab(0.65, 0.65, "ultraviolets\\\\(UV)", "legN", "south") + lab(2.875, 0.65, "lumière visible", "legN", "south")
    s += lab(5.1, 0.65, "infrarouges\\\\(IR)", LV if cor_ir else "legN", "south")
    s += lab(1.3, -0.08, "violet", "legP", "north") + lab(4.45, -0.08, "rouge", "legP", "north")
    s += lab(0.65, -0.5, "invisibles", "legG", "north") + lab(2.875, -0.5, "visible", "legG", "north")
    s += lab(5.1, -0.5, "invisibles", LV if cor_ir else "legG", "north")
    return s


FIGURES["c1_corrige"] = fig(spectre_q(), lab(2.875, -1.15, "les infrarouges sont au-delà du rouge :\\\\ils sont invisibles", LV, "north"))


def soleil_rayonnements():
    s = soleil(0.0, 0.0, 0.5)
    for dy, col, txt in ((0.75, "violet!70!black", "ultraviolets : invisibles"), (0.0, "otOrange!90!black", "lumière visible"),
                         (-0.75, "red!70!black", "infrarouges : invisibles")):
        s += f"\\draw[{col},line width=1.0pt,-{{Stealth[length=2.3mm]}}] (0.85,{f(dy * 0.55)}) -- (2.4,{f(dy)});\n"
        s += lab(2.5, dy, txt, "leg", "west")
    s += lab(0.0, -0.85, "Soleil", "leg", "north")
    s += lab(2.4, -1.55, "la lumière visible n’est qu’une partie\\\\des rayonnements émis par le Soleil", LV, "north")
    return fig(s)


FIGURES["c2_corrige"] = soleil_rayonnements()
FIGURES["c3_corrige"] = fig(tableau([["situation", "rayonnement"], ["lampe chauffante", "infrarouges"], ["encre du billet", "ultraviolets"],
                                     ["arc-en-ciel", "lumière visible"], ["poste de radio", "ondes radio"]], [3.4, 3.0], h=0.52,
                                    styles=[["cel,text=otMuted"] * 2] + [["cel", f"cel,text={VD}"]] * 4))


def oeil_laser():
    s = "\\filldraw[fill=otInk!60,draw=otInk!85,line width=0.6pt,rounded corners=1pt] (0,-0.1) rectangle (1.0,0.1);\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (3.2,0) circle (0.95);\n"
    s += "\\draw[red!75!black,line width=2.2pt] ([shift={(-40:0.95)}]3.2,0) arc[start angle=-40,end angle=40,radius=0.95];\n"
    s += "\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.6pt] (2.42,0) ellipse (0.11 and 0.42);\n"
    s += "\\draw[red!80,line width=0.9pt] (1.0,0.06) -- (2.42,0.06) -- (4.13,0.0) (1.0,-0.06) -- (2.42,-0.06) -- (4.13,0.0);\n"
    s += "\\fill[red!85!black] (4.13,0) circle (0.07);\n"
    s += lab(0.5, 0.22, "pointeur laser", "leg", "south") + lab(2.1, -0.62, "cristallin", "leg", "east")
    s += "\\draw[otMuted,line width=0.5pt] (2.2,-0.58) -- (2.38,-0.36);\n"
    s += lab(4.25, 0.55, "rétine", "leg", "west")
    s += lab(2.3, -1.2, "la lumière concentrée sur la rétine\\\\peut la brûler, même sans douleur", LV, "north")
    return fig(s)


FIGURES["c4_corrige"] = oeil_laser()
FIGURES["c5_corrige"] = fig(carte([("crème solaire", LV), ("lunettes filtrantes", LV), ("chapeau", LV),
                                    ("invisibles, mais ils brûlent la peau", "legR"), ("jamais le Soleil en face", "legR")],
                                   titre="se protéger des ultraviolets", larg=6.0))

# ====================================================================== épreuve : la soirée d'astronomie de Lina


def telescope(x, y):
    s = f"\\draw[otInk!75,line width=0.9pt] ({f(x)},{f(y + 0.75)}) -- ({f(x - 0.3)},{f(y)}) ({f(x)},{f(y + 0.75)}) -- ({f(x + 0.3)},{f(y)});\n"
    s += (f"\\filldraw[fill=otInk!25,draw=otInk!80,line width=0.7pt,rotate around={{35:({f(x)},{f(y + 0.85)})}}] "
          f"({f(x - 0.45)},{f(y + 0.75)}) rectangle ({f(x + 0.45)},{f(y + 0.95)});\n")
    return s


def contexte():
    s = "\\draw[otInk!70,line width=0.9pt] (-0.3,0) -- (6.3,0);\n"
    s += personnage(0.6, 0.0, 1.25) + personnage(2.4, 0.0, 1.45, "otNavy!60") + telescope(4.3, 0.0)
    s += lune(5.4, 3.0, 0.34) + planete(3.9, 2.6, 0.13, bandes=False)
    for x, y in ((0.4, 3.0), (1.6, 3.3), (2.6, 2.9), (4.6, 3.5), (6.1, 3.6), (0.9, 2.3)):
        s += etoile(x, y, 0.1)
    s += lab(0.6, -0.1, "Lina", "leg", "north") + lab(2.4, -0.1, "animateur", "leg", "north") + lab(4.3, -0.1, "télescope", "leg", "north")
    s += lab(5.4, 2.55, "Lune", "leg", "north") + lab(3.9, 2.38, "Jupiter", "leg", "north")
    return fig(s)


FIGURES["x_contexte"] = contexte()


def jupiter_vue():
    s = soleil(0.0, 1.6, 0.42) + planete(3.4, 1.6, 0.3, bandes=True) + terre(5.1, 0.3, 0.32)
    s += rayon((0.72, 1.6), (3.08, 1.6)) + rayon((3.66, 1.40), (4.81, 0.52))
    s += lab(0.0, 0.95, "Soleil :\\\\source primaire", "leg", "north") + lab(3.4, 2.0, "Jupiter :\\\\objet diffusant", LV, "south")
    s += lab(5.1, -0.1, "Terre\\\\(Lina)", "leg", "north")
    s += lab(2.8, -1.05, "Jupiter renvoie vers la Terre\\\\une partie de la lumière du Soleil", LV, "north")
    s += lab(2.8, -2.05, NON_RESPECTE, "legG", "north")
    return fig(s)


FIGURES["x1_corrige"] = jupiter_vue()

BRANCHE = {"etoile": (0.3, 2.8), "A": (4.0, 0.3), "B": (5.4, 0.3), "branche": ((2.0, 1.0), (2.55, 1.5))}


def intersection(p1, p2, p3, p4):
    """Point commun aux segments [p1 p2] et [p3 p4], ou None."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-12:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1)) if 0 <= t <= 1 and 0 <= u <= 1 else None


def branche_fig():
    E, A, B = BRANCHE["etoile"], BRANCHE["A"], BRANCHE["B"]
    b0, b1 = BRANCHE["branche"]
    I = intersection(E, A, b0, b1)
    s = etoile(*E, 0.2)
    s += f"\\draw[brown!60!black,line width=3pt,line cap=round] ({f(b0[0])},{f(b0[1])}) -- ({f(b1[0])},{f(b1[1])});\n"
    s += oeil(A[0], A[1]) + oeil(B[0], B[1])
    u = ((A[0] - E[0]), (A[1] - E[1]))
    n = math.hypot(*u)
    s += rayon((E[0] + 0.25 * u[0] / n, E[1] + 0.25 * u[1] / n), (I[0] - 0.06 * u[0] / n, I[1] - 0.06 * u[1] / n))
    v = ((B[0] - E[0]), (B[1] - E[1]))
    m = math.hypot(*v)
    s += rayon((E[0] + 0.25 * v[0] / m, E[1] + 0.25 * v[1] / m), (B[0] - 0.36 * v[0] / m, B[1] - 0.36 * v[1] / m))
    s += lab(E[0], E[1] + 0.25, "étoile", "leg", "south") + lab(1.9, 1.0, "branche", "leg", "east")
    s += lab(3.6, 0.3, "1re place :\\\\étoile cachée", "legR", "east") + lab(B[0], -0.05, "après un pas\\\\de côté : vue", LV, "north")
    s += lab(2.9, -0.95, "la lumière va en ligne droite :\\\\la branche, opaque, l’arrêtait", LV, "north")
    return fig(s)


FIGURES["x2_corrige"] = branche_fig()
FIGURES["x3_corrige"] = fig(pile_boites([("$d = 630~000~000$ km ; $v = 300~000$ km/s", "navy", 0.55),
                                         ("$t = 630~000~000 \\div 300~000$\\\\$t = 2~100$ s", "vert", 0.85),
                                         ("$2~100 \\div 60 = 35$ min", "vert", 0.55)], w=6.0))
FIGURES["x4_corrige"] = fig(pile_boites([("$1$ h $20$ min $= 80$ min $= 4~800$ s", "navy", 0.55),
                                         ("$d = 300~000 \\times 4~800$", "navy", 0.55),
                                         ("$d = 1~440~000~000$ km\\\\$= 1~440$ millions de km", "vert", 0.85)], w=5.6))


def frise_arcturus():
    s = "\\draw[otInk!75,line width=0.9pt,-{Stealth[length=2.3mm]}] (0,0) -- (5.6,0);\n"
    for x, t, txt, st in ((0.9, "il y a $37$ ans", "la lumière\\\\quitte Arcturus", "leg"), (4.4, "ce soir", "elle entre dans\\\\l’œil de Lina", LV)):
        s += f"\\draw[otInk!80,line width=0.9pt] ({f(x)},-0.12) -- ({f(x)},0.12);\n"
        s += lab(x, 0.18, t, LV if x < 2 else "leg", "south") + lab(x, -0.2, txt, st, "north")
    s += lab(5.65, 0, "temps", "legG", "west")
    s += f"\\draw[otOrange!90!black,line width=0.8pt,dashed,-{{Stealth[length=2mm]}}] (0.9,0.85) -- (4.4,0.85);\n"
    s += lab(2.65, 0.95, "$37$ ans de trajet de la lumière", "legO", "south")
    return fig(s)


FIGURES["x5_corrige"] = frise_arcturus()
FIGURES["x6_corrige"] = fig(carte([("lumière partie il y a", LV), ("$2{,}7$ millions d’années", LV),
                                    ("$d \\approx 2{,}7 \\times 10^{6} \\times 9{,}46 \\times 10^{12}$ km", "leg"),
                                    ("$d \\approx 2{,}6 \\times 10^{19}$ km", LV), ("bien plus loin qu’Arcturus ($37$ a.l.)", "leg")],
                                   titre="la galaxie du Triangle", larg=6.2))


def camera_thermique():
    s = personnage(0.0, 0.0, 1.5) + "\\draw[otInk!70,line width=0.9pt] (-0.6,0) -- (5.6,0);\n"
    for dy in (0.35, 0.0, -0.35):
        s += f"\\draw[red!70!black,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (0.35,{f(0.95 + dy * 0.6)}) -- (3.7,{f(0.95 + dy)});\n"
    s += "\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.7pt,rounded corners=2pt] (3.8,0.6) rectangle (4.9,1.3);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!85,line width=0.6pt] (3.72,0.95) circle (0.16);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (4.35,0.6) -- (4.35,0.0);\n"
    s += lab(2.0, 1.5, "infrarouges (invisibles)", "legR", "south")
    s += lab(0.0, -0.1, "Lina,\\\\corps chaud", "leg", "north") + lab(4.35, -0.1, "caméra\\\\thermique", "leg", "north")
    s += lab(2.4, -1.0, "le corps chaud de Lina émet des\\\\infrarouges, captés par la caméra\\\\même dans le noir", LV, "north")
    return fig(s)


FIGURES["x7_corrige"] = camera_thermique()
FIGURES["x8_corrige"] = fig(carte([("lunettes spéciales homologuées", LV), ("image projetée sur un écran", LV),
                                    ("jamais : lunettes de soleil,", "legR"), ("œil nu, télescope sans filtre", "legR")],
                                   titre="observer une éclipse de Soleil", larg=6.0))
