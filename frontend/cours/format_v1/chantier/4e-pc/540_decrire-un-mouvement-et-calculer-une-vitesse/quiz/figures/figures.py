# -*- coding: utf-8 -*-
r"""Figures du quiz « Décrire un mouvement et calculer une vitesse » (physique-chimie 4e, notion 540).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : personnage, voiture, courbes distance-temps).
Rigueur : chronophotographies à l'échelle (positions calculées : départ x = 0,7 t² toutes les 0,5 s, palet de curling
freiné régulièrement toutes les 2 s) ; graphiques distance-temps tracés à partir des données (footing, aviron,
marcheuse, trottinette) ; vitesse sur un cercle tangente à la trajectoire, flèches de même longueur pour une valeur
constante ; chute sans élan selon la verticale. Énoncés et contexte sans vert et sans réponse ; aucun texte posé sur un
trait ; vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig540_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flVd/.style={otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"
DONNEES = {}                                  # figure -> données tracées (relues par la vérification)


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def trait(x0, y0, x1, y1, st):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), hs=None):
    hs = hs or [h] * len(lignes)
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    ys = [0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], ys[i], ys[i + 1]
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
    for y in ys:
        s += f"\\draw[tabT] (0,{f(y)}) -- ({f(xs[-1])},{f(y)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(ys[-1])});\n"
    return s, xs, ys


def vchaine(items, ops, larg=4.6, dy=1.15):
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, vert=(k == len(items) - 1))
    for k, op in enumerate(ops):
        y0, y1 = -dy * k - 0.32, -dy * (k + 1) + 0.32
        s += trait(0, y0, 0, y1, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
        if op:
            s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def graphe(nom, series, xmax, ymax, xtick, ytick, xlabel, ylabel, extra="", width="6.0cm", height="5.0cm"):
    DONNEES[nom] = [pts for pts, _, _ in series]
    return _c.courbe(series, xmax, 0, ymax, xtick, ytick, xlabel=xlabel, ylabel=ylabel, width=width, height=height,
                     extra=extra, points=True) + "\n"


def guide(x, y, col=VD):
    """Pointillés de lecture d'un point (x, y) vers les deux axes."""
    return (f"\\draw[{col},dashed,line width=0.9pt] (axis cs:{x:g},0) -- (axis cs:{x:g},{y:g}) -- (axis cs:0,{y:g});\n"
            f"\\fill[{col}] (axis cs:{x:g},{y:g}) circle (2.2pt);\n")


def sous(t, rel=-0.34, st=LV, rx=0.5):
    return f"\\node[{st},anchor=north] at (rel axis cs:{rx:g},{rel:g}) {{{t}}};\n"


def chrono(pos, k, y=0.0, col="otNavy!70", r=0.1):
    s = trait(pos[0] * k - 0.2, y - 0.28, pos[-1] * k + 0.25, y - 0.28, "otInk!35,line width=0.5pt")
    for p in pos:
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.4pt] ({f(p * k)},{f(y)}) circle ({r});\n"
    return s


def regle(x0, x1, k, pas, lab_pas, y=-0.75, unite="m"):
    s = trait(x0 * k, y, x1 * k, y, "otInk!70,line width=0.7pt")
    v = x0
    while v <= x1 + 1e-9:
        s += trait(v * k, y - 0.08, v * k, y + 0.08, "otInk!70,line width=0.5pt")
        if abs(v / lab_pas - round(v / lab_pas)) < 1e-9:
            s += noeud(v * k, y - 0.12, f"${_c.fmt(v)}$", "legP", "north")
        v += pas
    s += noeud(x1 * k + 0.2, y, unite, "legP", "west")
    return s


# ====================================================================== quiz 1 : référence et trajectoire
def a1():
    s = "\\fill[otInk!8] (0,0) -- (6.2,2.48) -- (6.2,0) -- cycle;\n" + trait(0, 0, 6.2, 2.48, "otInk!55,line width=0.9pt")
    for x in (1.3, 4.9, 5.6):
        y = 0.4 * x
        s += f"\\fill[otInk!45] ({f(x - 0.22)},{f(y + 0.12)}) -- ({f(x)},{f(y + 0.75)}) -- ({f(x + 0.22)},{f(y + 0.12)}) -- cycle;\n"
        s += trait(x, y, x, y + 0.12, "brown!55!black,line width=1.4pt")
    s += "\\filldraw[fill=otOrange!30,draw=otInk!70,line width=0.6pt] (0.05,0.02) rectangle (0.75,0.75);\n"
    s += "\\filldraw[fill=otOrange!50,draw=otInk!70,line width=0.6pt] (-0.05,0.75) -- (0.4,1.05) -- (0.85,0.75) -- cycle;\n"
    s += trait(0.4, 1.95, 6.2, 4.27, "otInk!75,line width=0.9pt")
    xc, yc = 3.2, 1.95 + 0.4 * 2.8
    s += trait(xc, yc, xc, yc - 0.32, "otInk!75,line width=1pt")
    s += f"\\filldraw[fill=otOrange!65,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({f(xc - 0.42)},{f(yc - 1.12)}) rectangle ({f(xc + 0.42)},{f(yc - 0.32)});\n"
    s += f"\\fill[cyan!15] ({f(xc - 0.3)},{f(yc - 0.82)}) rectangle ({f(xc + 0.3)},{f(yc - 0.45)});\n"
    s += f"\\fill[orange!30!white] ({f(xc)},{f(yc - 0.62)}) circle (0.1);\n"
    s += f"\\fill[brown!65!black] ({f(xc - 0.1)},{f(yc - 0.6)}) arc[start angle=170,end angle=10,radius=0.102] -- cycle;\n"
    s += trait(4.1, 3.36, 5.1, 3.76, "fl") + noeud(4.55, 3.7, "la cabine monte", LN, "south east")
    s += noeud(0.4, -0.15, "gare", LG, "north")
    s += notes(0.9, -0.35, [("immobile par rapport à la cabine ;", LV), ("en mouvement par rapport aux", "leg"),
                            ("sapins, à la gare et au skieur.", "leg")], pas=0.45)
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    s = "\\filldraw[fill=otOrange!20,draw=otInk!70,line width=0.7pt] (0,0) rectangle (1.2,3.3);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (1.2,2.55) rectangle (1.9,2.68);\n"
    s += trait(1.2, 2.68, 1.2, 3.05, "otInk!70,line width=0.6pt") + trait(1.9, 2.68, 1.9, 3.0, "otInk!70,line width=0.6pt")
    s += trait(1.9, 3.0, 1.2, 3.0, "otInk!70,line width=0.6pt")
    s += trait(-0.2, 0, 5.4, 0, "otInk!60,line width=0.9pt")
    s += trait(1.65, 2.45, 1.65, 0.12, f"{VD},dashed,line width=1pt")
    for n in range(5):
        y = 2.45 - 0.13 * n * n
        s += f"\\filldraw[fill=otOrange!80,draw=otInk!70,line width=0.4pt] (1.65,{f(y)}) circle (0.06);\n"
    s += "\\draw[otMuted,dotted,line width=1pt] (1.95,2.5) .. controls (2.6,2.55) and (3.0,1.8) .. (3.2,0.1);\n"
    s += noeud(3.35, 1.6, "si elle était\\\\lancée : une\\\\courbe", LG, "west")
    s += noeud(-0.1, -0.1, "lâchée sans élan : trajectoire\\\\rectiligne (une droite verticale)", LV, "north west")
    return fig(s)


FIGURES["a2_corrige"] = a2()

FIGURES["a3_corrige"] = fig(vchaine(["$1$. référence : la piste", "$2$. trajectoire : une droite", "$3$. vitesse : elle diminue",
                                     "$4$. mouvement rectiligne ralenti"], [None, None, None], larg=5.4, dy=1.0))


def a4():
    s = ""
    # ascenseur
    s += "\\draw[otInk!60,line width=0.7pt] (0.3,-1.6) rectangle (1.3,0.2);\n"
    s += "\\filldraw[fill=otNavy!25,draw=otInk!75,line width=0.6pt] (0.45,-1.2) rectangle (1.15,-0.55);\n"
    s += trait(1.55, -1.3, 1.55, 0.1, "flVd")
    s += noeud(0.8, -1.75, "droite verticale", LV, "north")
    # valise
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt,rounded corners=3pt] (3.4,-1.3) rectangle (6.3,-1.08);\n"
    for x in (3.55, 4.3, 5.05, 5.8):
        s += f"\\fill[otInk!55] ({f(x)},-1.19) circle (0.06);\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!75,line width=0.6pt,rounded corners=2pt] (3.8,-1.08) rectangle (4.55,-0.6);\n"
    s += trait(4.0, -0.6, 4.0, -0.5, "otInk!75,line width=0.8pt") + trait(4.35, -0.6, 4.35, -0.5, "otInk!75,line width=0.8pt")
    s += trait(4.0, -0.5, 4.35, -0.5, "otInk!75,line width=0.8pt")
    s += trait(4.75, -0.82, 6.1, -0.82, "flVd")
    s += noeud(4.85, -1.75, "droite horizontale", LV, "north")
    # horloge
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.9pt] (0.8,-3.3) circle (0.62);\n"
    s += f"\\draw[{VD},dashed,line width=1pt] (0.8,-3.3) circle (0.5);\n"
    s += trait(0.8, -3.3, 0.8 + 0.5 * math.cos(math.radians(30)), -3.3 + 0.5 * math.sin(math.radians(30)), "otInk!85,line width=1.2pt")
    s += trait(0.8, -3.3, 0.8, -3.0, "otInk!85,line width=1.8pt") + "\\fill[otInk!85] (0.8,-3.3) circle (0.05);\n"
    s += noeud(0.8, -4.05, "cercle", LV, "north")
    # tennis
    s += "\\draw[otInk!60,line width=0.9pt] (3.4,-4.0) -- (6.3,-4.0);\n" + trait(4.85, -4.0, 4.85, -3.5, "otInk!70,line width=1.6pt")
    s += f"\\draw[{VD},dashed,line width=1pt] (3.6,-3.75) .. controls (4.4,-2.4) and (5.3,-2.4) .. (6.1,-3.9);\n"
    s += "\\filldraw[fill=yellow!70!green!60,draw=otInk!70,line width=0.4pt] (3.6,-3.75) circle (0.09);\n"
    s += noeud(4.85, -4.05, "courbe", LV, "north")
    return fig(s)


FIGURES["a4_corrige"] = a4()


def a5():
    t, xs, ys = tableau([["", "par rapport\\\\à la rame", "par rapport\\\\au quai"], ["Lina", "immobile", "en\\\\mouvement"],
                         ["Tom", "en\\\\mouvement", "en\\\\mouvement"], ["l’agent", "en\\\\mouvement", "immobile"]], [1.6, 2.5, 2.5],
                        hs=[0.95, 0.95, 0.95, 0.95], verts={(i, j) for i in (1, 2, 3) for j in (1, 2)})
    s = t + notes(0.0, ys[-1] - 0.15, [("Tom marche : il bouge aussi", LG), ("par rapport à Lina ; l’agent", LG),
                                         ("bouge par rapport à Lina.", LG)], pas=0.45)
    return fig(s)


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : chronophotographie, vitesse moyenne
CURLING = [0, 4.0, 7.6, 10.8, 13.6, 16.0]           # m, toutes les 2 s
K_CURL = 0.38


def curling(cor):
    s = "\\fill[cyan!6] (-0.35,-0.42) rectangle (6.45,0.42);\n"
    for p in CURLING:
        x = p * K_CURL
        s += f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.5pt] ({f(x)},0) circle (0.15);\n"
        s += f"\\fill[red!65!black] ({f(x - 0.05)},0.12) rectangle ({f(x + 0.05)},0.2);\n"
    s += regle(0, 16, K_CURL, 1, 4)
    s += noeud(3.05, 0.5, "positions toutes les $2$ s (de gauche à droite)", LG, "south")
    if cor:
        for a, b in zip(CURLING, CURLING[1:]):
            s += noeud((a + b) / 2 * K_CURL, -0.12, f"${_c.fmt(b - a)}$", f"legP,text={VD}", "north")
        s += noeud(3.05, -1.25, "écarts qui diminuent : mouvement ralenti", LV, "north")
    DONNEES["curling"] = CURLING
    return fig(s)


FIGURES["b1_enonce"] = curling(False)
FIGURES["b1_corrige"] = curling(True)
FIGURES["b2_corrige"] = fig(vchaine(["$2$ min $30$ s $= 120 + 30 = 150$ s", "$v = 1~950 \\div 150 = 13$ m/s"], ["$v = d \\div t$"], larg=5.4))


def b3():
    k = 4.4
    s = f"\\filldraw[fill=otNavy!15,draw=otInk!70,line width=0.6pt] (0,0) rectangle ({f(k)},0.5);\n"
    s += f"\\filldraw[fill=otGreen!25,draw={VD},line width=0.8pt] ({f(k)},0) rectangle ({f(1.25 * k)},0.5);\n"
    for i in range(6):
        x = i * k / 4
        s += trait(x, -0.08, x, 0.0, "otInk!70,line width=0.6pt") + noeud(x, -0.12, f"${15 * i}$", "legP", "north")
    s += noeud(1.25 * k + 0.12, -0.12, "min", "legP", "north west")
    for i in (1, 2, 3):
        s += trait(i * k / 4, 0.0, i * k / 4, 0.5, "otInk!40,line width=0.4pt")
    s += f"\\draw[otNavy,line width=0.7pt,decorate,decoration={{brace,amplitude=5pt}}] (0,0.62) -- ({f(k)},0.62);\n"
    s += noeud(k / 2, 0.85, "$60$ min $= 1$ h", LN, "south")
    s += f"\\draw[{VD},line width=0.7pt,decorate,decoration={{brace,amplitude=5pt}}] ({f(k)},0.62) -- ({f(1.25 * k)},0.62);\n"
    s += noeud(1.125 * k, 0.85, "$0{,}25$ h", LV, "south")
    s += noeud(1.25 * k / 2, -0.6, "$15$ min $= \\dfrac{1}{4}$ h $= 0{,}25$ h,\\\\donc $1$ h $15$ min $= 1{,}25$ h", LV, "north")
    return fig(s)


FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = fig(vchaine(["$2$ h $30$ min $= 2{,}5$ h", "$d = v \\times t = 7 \\times 2{,}5 = 17{,}5$ km"], ["on cherche $d$ : $d = v \\times t$"],
                                    larg=5.4))


def b5():
    t, xs, ys = tableau([["calcul", "résultat"], ["$d = 30 \\times 20$", "$600$ m"], ["$30 \\times 3{,}6$", "$108$ km/h"],
                         ["$t = 1~000 \\div 30$", "$\\approx 33$ s"], ["$108$ km/h et $50$ km/h", "$108 > 50$"]], [3.6, 2.4],
                        hs=[0.55] * 5, verts={(i, 1) for i in range(1, 5)})
    s = t + noeud(xs[-1] / 2, ys[-1] - 0.15, "m/s $\\times 3{,}6$ = km/h", LG, "north")
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : caractériser une vitesse, graphiques
def c1():
    s = trait(-1.9, 0, 4.4, 0, "otInk!60,line width=1pt") + _c.voiture(2.6, 0.0, sens=-1)
    s += trait(1.2, 0.62, -1.6, 0.62, "flVd")
    s += noeud(-1.6, 0.8, "vitesse", LV, "south west")
    s += notes(-1.9, -0.2, [("direction : celle de la route (horizontale)", LV), ("sens : vers la gauche", LV),
                            ("valeur : $70$ km/h (longueur de la flèche)", LV)], pas=0.45)
    return fig(s)


FIGURES["c1_corrige"] = c1()


def satellite(x, y):
    s = f"\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.4pt] ({f(x - 0.08)},{f(y - 0.08)}) rectangle ({f(x + 0.08)},{f(y + 0.08)});\n"
    return s


def cercle_vitesses(R, n, lg, centre_txt, obj):
    s = f"\\draw[otNavy,dashed,line width=0.9pt] (0,0) circle ({R});\n" + centre_txt
    for k in range(n):
        a = math.pi / 4 + 2 * math.pi * k / n
        px, py = R * math.cos(a), R * math.sin(a)
        s += obj(px, py)
        s += trait(px, py, px - lg * math.sin(a), py + lg * math.cos(a), "flVd")
    return s


def c2():
    terre = "\\shade[ball color=blue!55!cyan] (0,0) circle (0.42);\n"
    s = cercle_vitesses(1.35, 4, 0.9, terre, satellite)
    s += noeud(0.0, -0.55, "Terre", "leg", "north")
    s += noeud(2.45, 0.75, "flèches de même\\\\longueur : valeur\\\\constante", LV, "west")
    s += noeud(2.45, -0.85, "directions\\\\différentes : la\\\\vitesse change", LV, "west")
    return fig(s)


FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = fig(vchaine(["$1$. un point loin de l’origine", "$2$. lire $t$ (abscisse) et $d$ (ordonnée)",
                                     "$3$. convertir si besoin", "$4$. calculer $v = d \\div t$, avec l’unité"],
                                    [None, None, None], larg=6.2, dy=1.0))
AVIRON = [(0, 0), (50, 225), (100, 450), (150, 675), (200, 900)]
GA = dict(xmax=200, ymax=1000, xtick="0,50,100,150,200", ytick="0,150,300,450,600,750,900", xlabel="temps $t$ (s)",
          ylabel="distance $d$ (m)")
FIGURES["c4_enonce"] = graphe("c4_enonce", [(AVIRON, "otNavy", "1.3pt")], **GA)
FIGURES["c4_corrige"] = graphe("c4_corrige", [(AVIRON, "otNavy", "1.3pt")], **GA,
                               extra=guide(200, 900) + sous("$v = 900 \\div 200 = 4{,}5$ m/s"))
MARCHE = [(0, 0), (6, 600)]
TROTT = [(0, 0), (6, 1800)]
GC = dict(xmax=6, ymax=1900, xtick="0,1,2,3,4,5,6", ytick="0,300,600,900,1200,1500,1800", xlabel="temps $t$ (min)",
          ylabel="distance $d$ (m)", width="6.0cm")
NOMS5 = ("\\node[leg,text=otNavy,anchor=north] at (rel axis cs:0.5,-0.3) {en bleu : la trottinette};\n"
         "\\node[leg,text=otOrange!80!black,anchor=north] at (rel axis cs:0.5,-0.42) {en orange : la marcheuse};\n")
FIGURES["c5_enonce"] = graphe("c5_enonce", [(TROTT, "otNavy", "1.3pt"), (MARCHE, "otOrange!85!black", "1.3pt")], **GC, extra=NOMS5)
FIGURES["c5_corrige"] = graphe("c5_corrige", [(TROTT, "otNavy", "1.3pt"), (MARCHE, "otOrange!85!black", "1.3pt")], **GC,
                               extra=NOMS5 + guide(6, 1800) + guide(6, 600)
                               + sous("trottinette : $1~800$ m en $6$ min $\\to 18$ km/h", -0.56)
                               + sous("marcheuse : $600$ m en $6$ min $\\to 6$ km/h", -0.68))

# ====================================================================== épreuve : le footing de Yanis
FOOT = [(0, 0), (4, 840), (6, 840), (10, 1500)]
GF = dict(xmax=10, ymax=1600, xtick="0,1,2,3,4,5,6,7,8,9,10", ytick="0,300,600,840,1200,1500", xlabel="temps $t$ (min)",
          ylabel="distance $d$ (m)", width="6.0cm", height="5.2cm")
FIGURES["x_contexte"] = graphe("x_contexte", [(FOOT, "otNavy", "1.3pt")], **GF)


def x1():
    t, xs, ys = tableau([["par rapport…", "la montre est…"], ["au poignet", "immobile"], ["à l’allée", "en mouvement"],
                         ["au bassin", "en mouvement"], ["à un banc", "en mouvement"]], [2.6, 3.0], hs=[0.55] * 5,
                        verts={(1, 0), (1, 1)})
    s = t + noeud(xs[-1] / 2, ys[-1] - 0.15, "elle est attachée au poignet", LG, "north")
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = "\\fill[otInk!10] (-0.2,-0.3) rectangle (3.0,0.3);\n"
    s += trait(0.0, 0.0, 2.8, 0.0, "otNavy,dashed,line width=1pt")
    for k in range(5):
        s += f"\\fill[otInk!45] ({f(3.05 + 0.1 * k)},-0.3) rectangle ({f(3.1 + 0.1 * k)},0.3);\n"
    s += "\\filldraw[fill=cyan!18,draw=cyan!45!black,line width=0.6pt] (5.0,0) circle (0.85);\n"
    s += f"\\draw[{VD},dashed,line width=1.1pt] (5.0,0) circle (1.08);\n"
    s += trait(3.55, 0.0, 3.92, 0.0, "otNavy,dashed,line width=1pt")
    s += noeud(5.0, 0.0, "bassin", "legP")
    s += noeud(1.4, -0.42, "allée : trajectoire\\\\rectiligne", LN, "north")
    s += noeud(5.0, -1.2, "autour du bassin :\\\\trajectoire circulaire", LV, "north")
    s += noeud(3.25, 0.42, "passage\\\\piéton", LG, "south")
    return fig(s)


FIGURES["x2_corrige"] = x2()
DEPART = [0.7 * (0.5 * i) ** 2 for i in range(6)]      # m, toutes les 0,5 s
K_DEP = 1.3


def depart(cor):
    s = chrono(DEPART, K_DEP, col="otOrange!80", r=0.055)
    s += regle(0, 4.5, K_DEP, 0.5, 1)
    s += noeud(2.9, 0.3, "positions toutes les $0{,}5$ s", LG, "south")
    if cor:
        ecarts = [b - a for a, b in zip(DEPART, DEPART[1:])]
        t, xs, ys = "", None, None
        larg = 1.18
        for i, e in enumerate(ecarts):
            x0 = i * larg
            s += f"\\draw[tabT] ({f(x0)},-1.55) rectangle ({f(x0 + larg)},-2.05);\n"
            s += noeud(x0 + larg / 2, -1.8, f"${_c.fr(e, 3)}$", f"cel,text={VD}")
        s += noeud(5 * larg + 0.1, -1.8, "m", "cel", "west")
        s += noeud(2.95, -2.15, "écarts qui augmentent :\\\\mouvement accéléré", LV, "north")
    DONNEES["depart"] = DEPART
    return fig(s)


FIGURES["x3_enonce"] = depart(False)
FIGURES["x3_corrige"] = depart(True)
FIGURES["x4_corrige"] = fig(vchaine(["$4$ min $= 4 \\times 60 = 240$ s", "$v = 840 \\div 240 = 3{,}5$ m/s"], ["$v = d \\div t$ (m et s)"], larg=5.2))
FIGURES["x5_corrige"] = fig(vchaine(["$3{,}5$ m/s", "$3{,}5 \\times 3{,}6 = 12{,}6$ km/h"], ["$\\times 3{,}6$"], larg=5.0))


def x6():
    bassin = "\\filldraw[fill=cyan!18,draw=cyan!45!black,line width=0.6pt] (0,0) circle (0.95);\n"

    def coureur(px, py):
        return f"\\filldraw[fill=otOrange!80,draw=otInk!70,line width=0.4pt] ({f(px)},{f(py)}) circle (0.1);\n"
    s = cercle_vitesses(1.2, 4, 0.85, bassin, coureur)
    s += noeud(0.0, 0.0, "bassin", "legP")
    s += noeud(2.3, 0.8, "même longueur :\\\\même valeur", LV, "west")
    s += noeud(2.3, -0.75, "flèches tangentes :\\\\la direction change", LV, "west")
    return fig(s)


FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = graphe("x7_corrige", [(FOOT[0:3], "otNavy", "1.3pt"), (FOOT[2:4], VD, "1.8pt")], **GF,
                               extra=guide(6, 840) + guide(10, 1500)
                               + sous("$1~500 - 840 = 660$ m en $4$ min $= 240$ s", -0.3)
                               + sous("$660 \\div 240 = 2{,}75$ m/s $= 9{,}9$ km/h", -0.42))
FIGURES["x8_corrige"] = graphe("x8_corrige", [(FOOT, "otNavy", "1.3pt")], **GF,
                               extra=f"\\draw[{VD},dashed,line width=1.1pt] (axis cs:0,0) -- (axis cs:10,1500);\n" + guide(10, 1500)
                               + sous("trajet entier : $1~500$ m en $10$ min $= 600$ s", -0.3)
                               + sous("$1~500 \\div 600 = 2{,}5$ m/s $= 9$ km/h", -0.42))
