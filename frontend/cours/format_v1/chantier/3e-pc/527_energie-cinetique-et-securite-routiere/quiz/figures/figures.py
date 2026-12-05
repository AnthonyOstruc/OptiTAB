# -*- coding: utf-8 -*-
r"""Figures du quiz « Énergie cinétique et sécurité routière » (physique-chimie 3e, notion 527).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : Ec = ½ m v² recalculée pour chaque valeur ; km/h ÷ 3,6 = m/s ; d_R = v × t_R ; d_F donnée par
l'énoncé (v²/14 voiture sur route sèche, v²/10 sur route mouillée, v²/12 et v²/8 pour le minibus) ; barres
d'énergie et de distance à l'échelle (constantes ci-dessous, relues par verif_quiz.py).
Une couleur par forme d'énergie (cinétique cyan, thermique rouge, électrique bleu), jamais de vert : le vert foncé
est réservé aux réponses. Énoncés sans vert ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig527_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
voiture, bus, panneau, route = _c.voiture, _c.bus, _c.panneau, _c.route

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  rappel/.style={otMuted,line width=0.45pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.8cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR = "legV", "legO", "legN", "legG", "legR"
COUL = {"électrique": "blue!65!black", "thermique": "red!70!black", "cinétique": "cyan!55!black"}
REAC, FREIN = "black!18", "red!25"          # barres : distance de réaction, distance de freinage

# ---------------------------------------------------------------- données relues par verif_quiz.py
A2 = {"v": 12}
A3 = {"m_g": 58, "v": 50}
A4 = [("Un joggeur", 9), ("Un cycliste", 27), ("Une voiture", 63), ("Un train", 153)]
A5 = {"m": 1.6, "vk": 46.8}
B1 = {"k": 3}
B2 = [("La trottinette de 95 kg à 7 m/s", 95, 7, "trottinette"), ("Le cycliste de 70 kg à 9 m/s", 70, 9, "cycliste"),
      ("Le skieur de 55 kg à 11 m/s", 55, 11, "skieur"), ("Le poney de 300 kg à 5 m/s", 300, 5, "poney")]
B3 = {"m": 2800, "E": 315000}
B5 = {"m": 1600, "vk": 81}
C2 = {"vk": 117, "tr": 1.4}
C3 = {"v1": 35, "d1": 15, "v2": 70}
C4 = {"v": 28}
C5 = {"v1k": 126, "v2k": 108}
X = {"m": 3200, "v": 24, "lim": 80, "obst": 75, "k_sec": 12, "k_mou": 8, "tr": 1, "tr_tel": 2, "v2": 12, "choix8": (18, 20, 22, 24)}


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def nb(x):
    """Nombre en écriture française : entier si possible, sinon décimales utiles (virgule, espace des milliers)."""
    if abs(x - round(x)) < 1e-9:
        return mill(round(x))
    e = int(x)
    dec = f"{x:.3f}".split(".")[1].rstrip("0")
    return mill(e) + "{,}" + dec


def mill(n):
    s = str(int(round(n)))
    out = ""
    while len(s) > 3:
        out = "\\," + s[-3:] + out
        s = s[:-3]
    return s + out


def ec(m, v):
    return 0.5 * m * v * v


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


def boite(x, y, w, t, h=0.56):
    return (f"\\filldraw[fill=otSky,draw=otInk!45,line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle ({f(x + w / 2)},{f(y + h / 2)});\n"
            + noeud(x, y, t, "cel"))


def barres(lignes, k, x_lab=0.0, h=0.32, pas=0.5):
    """Barres horizontales (étiquette, valeur, texte, couleur, style du texte) ; la première en haut."""
    s = ""
    n = len(lignes)
    for i, (lab, v, tv, col, st) in enumerate(lignes):
        y = pas * (n - 1 - i)
        s += noeud(x_lab - 0.08, y, lab, "leg", "east")
        s += f"\\fill[{col}] ({f(x_lab)},{f(y - h / 2)}) rectangle ({f(x_lab + v * k)},{f(y + h / 2)});\n"
        s += noeud(x_lab + v * k + 0.08, y, tv, st, "west")
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(x_lab)},{f(-0.3)}) -- ({f(x_lab)},{f(pas * (n - 1) + 0.3)});\n"
    return s


def empile(y, segs, k, x0=0.0, h=0.34):
    """Barre empilée : segs = [(longueur en m, couleur)] ; renvoie (tikz, abscisse de fin)."""
    s, x = "", x0
    for v, col in segs:
        s += f"\\fill[{col}] ({f(x)},{f(y - h / 2)}) rectangle ({f(x + v * k)},{f(y + h / 2)});\n"
        x += v * k
    return s, x


def legende(x, y):
    return (f"\\fill[{REAC}] ({f(x)},{f(y - 0.1)}) rectangle ({f(x + 0.3)},{f(y + 0.1)});\n" + noeud(x + 0.36, y, "réaction", "leg", "west")
            + f"\\fill[{FREIN}] ({f(x + 2.0)},{f(y - 0.1)}) rectangle ({f(x + 2.3)},{f(y + 0.1)});\n" + noeud(x + 2.36, y, "freinage", "leg", "west"))


def fleche_v(x0, x1, y, t):
    return f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2mm]}}] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n" + noeud((x0 + x1) / 2, y + 0.08, t, LN, "south")


def conversion(x, y, entree, sortie, conv="freins", lg=1.9):
    """Diagramme simple : forme reçue → convertisseur → forme cédée (couleur de chaque forme)."""
    ce, cs = COUL[entree], COUL[sortie]
    s = f"\\node[conv] (C) at ({f(x + lg + 0.85)},{f(y)}) {{{conv}}};\n"
    s += f"\\draw[flE,{ce}] ({f(x)},{f(y)}) -- (C.west);\n" + noeud(x + lg / 2, y + 0.26, entree, f"leg,text={ce}", "south")
    s += f"\\draw[flE,{cs}] (C.east) -- ++({f(lg)},0);\n" + noeud(x + lg + 1.7 + lg / 2, y + 0.26, sortie, f"leg,text={cs}", "south")
    return s


# ---------------------------------------------------------------- petits dessins
def balle(x, y, r=0.3):
    s = f"\\filldraw[fill=yellow!75,draw=otInk!60,line width=0.6pt] ({f(x)},{f(y)}) circle ({f(r)});\n"
    s += f"\\draw[white,line width=1.0pt] ({f(x - r * 0.75)},{f(y + r * 0.62)}) arc[start angle=200,end angle=340,radius={f(r * 0.8)}];\n"
    s += f"\\draw[white,line width=1.0pt] ({f(x - r * 0.75)},{f(y - r * 0.62)}) arc[start angle=160,end angle=20,radius={f(r * 0.8)}];\n"
    return s


def drone(x, y):
    s = f"\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt,rounded corners=2pt] ({f(x - 0.35)},{f(y - 0.1)}) rectangle ({f(x + 0.35)},{f(y + 0.1)});\n"
    for d in (-1, 1):
        s += f"\\draw[otInk!80,line width=1.2pt] ({f(x + d * 0.3)},{f(y + 0.05)}) -- ({f(x + d * 0.75)},{f(y + 0.28)});\n"
        s += f"\\fill[otInk!80] ({f(x + d * 0.75)},{f(y + 0.28)}) rectangle ({f(x + d * 0.75 + 0.03)},{f(y + 0.36)});\n"
        s += f"\\fill[otInk!35] ({f(x + d * 0.75 + 0.015)},{f(y + 0.38)}) ellipse (0.34 and 0.04);\n"
    return s


def camionnette(x, y, s=1.0):
    X = lambda u: x + s * u
    Y = lambda v: y + s * v
    pts = [(0, 0.3), (0, 1.3), (1.7, 1.3), (2.2, 0.85), (2.4, 0.8), (2.4, 0.3)]
    t = "\\filldraw[fill=otOrange!40,draw=otInk!75,line width=0.7pt,rounded corners=2pt] " + " -- ".join(f"({f(X(u))},{f(Y(v))})" for u, v in pts) + " -- cycle;\n"
    t += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.5pt] ({f(X(1.78))},{f(Y(1.2))}) -- ({f(X(2.12))},{f(Y(0.88))}) -- ({f(X(1.78))},{f(Y(0.88))}) -- cycle;\n"
    for u in (0.5, 1.9):
        t += f"\\filldraw[fill=otInk!80,draw=otInk!90] ({f(X(u))},{f(Y(0.3))}) circle ({f(0.28 * s)});\n\\fill[otInk!25] ({f(X(u))},{f(Y(0.3))}) circle ({f(0.11 * s)});\n"
    return t


def camion(x, y, s=1.0):
    X = lambda u: x + s * u
    Y = lambda v: y + s * v
    t = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt] ({f(X(0))},{f(Y(0.35))}) rectangle ({f(X(2.2))},{f(Y(1.4))});\n"
    t += f"\\filldraw[fill=red!45,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({f(X(2.3))},{f(Y(0.35))}) -- ({f(X(2.3))},{f(Y(1.15))}) -- ({f(X(2.8))},{f(Y(1.15))}) -- ({f(X(3.0))},{f(Y(0.75))}) -- ({f(X(3.0))},{f(Y(0.35))}) -- cycle;\n"
    t += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.5pt] ({f(X(2.45))},{f(Y(0.8))}) rectangle ({f(X(2.8))},{f(Y(1.05))});\n"
    for u in (0.45, 1.75, 2.65):
        t += f"\\filldraw[fill=otInk!80,draw=otInk!90] ({f(X(u))},{f(Y(0.3))}) circle ({f(0.28 * s)});\n\\fill[otInk!25] ({f(X(u))},{f(Y(0.3))}) circle ({f(0.11 * s)});\n"
    return t


def tracteur(x, y, s=1.0):
    X = lambda u: x + s * u
    Y = lambda v: y + s * v
    t = f"\\filldraw[fill=red!50,draw=otInk!75,line width=0.6pt,rounded corners=1.5pt] ({f(X(0.25))},{f(Y(0.35))}) rectangle ({f(X(1.2))},{f(Y(0.62))});\n"
    t += f"\\draw[otInk!80,line width=0.8pt] ({f(X(0.05))},{f(Y(0.62))}) rectangle ({f(X(0.55))},{f(Y(1.15))});\n"
    t += f"\\fill[cyan!15] ({f(X(0.1))},{f(Y(0.67))}) rectangle ({f(X(0.5))},{f(Y(1.1))});\n"
    t += f"\\draw[otInk!80,line width=1.2pt] ({f(X(0.95))},{f(Y(0.62))}) -- ({f(X(0.95))},{f(Y(0.95))});\n"
    t += f"\\filldraw[fill=otInk!85,draw=otInk!95] ({f(X(0.3))},{f(Y(0.34))}) circle ({f(0.34 * s)});\n\\fill[otInk!30] ({f(X(0.3))},{f(Y(0.34))}) circle ({f(0.14 * s)});\n"
    t += f"\\filldraw[fill=otInk!85,draw=otInk!95] ({f(X(1.08))},{f(Y(0.18))}) circle ({f(0.18 * s)});\n\\fill[otInk!30] ({f(X(1.08))},{f(Y(0.18))}) circle ({f(0.07 * s)});\n"
    return t


# ====================================================================== quiz 1 : énergie cinétique, conversions de vitesse
def a1():
    s = noeud(3.3, 0.55, "$E_c = \\dfrac{1}{2} \\times m \\times v^2$", "leg", "center")
    lignes = [["grandeur", "unité"], ["énergie cinétique $E_c$", "joule (J)"], ["masse $m$", "kilogramme (kg)"],
              ["vitesse $v$", "m/s"]]
    t, L, bas = tableau(lignes, [3.8, 2.9], verts={(1, 1)})
    s += t + notes_coche(0.0, bas - 0.2, [("une énergie s’exprime en joules", LV)])
    return fig(s)


def a2():
    s = boite(0.8, 0.0, 1.4, "m/s") + boite(4.8, 0.0, 1.4, "km/h")
    s += f"\\draw[{VD},line width=1.0pt,-{{Stealth[length=2mm]}}] (1.6,0.14) -- (4.0,0.14);\n" + noeud(2.8, 0.22, "$\\times 3{,}6$", LV, "south")
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2mm]}] (4.0,-0.14) -- (1.6,-0.14);\n" + noeud(2.8, -0.22, "$\\div 3{,}6$", LN, "north")
    v = A2["v"]
    s += notes_coche(0.0, -0.95, [(f"${v}$ m/s $= {v} \\times 3{{,}}6 = {nb(v * 3.6)}$ km/h", LV)])
    s += notes(0.0, -1.5, [("en km/h, le nombre est plus grand", LN)])
    return fig(s)


def a3():
    m, v = A3["m_g"], A3["v"]
    s = balle(0.35, 0.35) + fleche_v(0.8, 2.0, 0.35, f"${v}$ m/s")
    s += notes(2.5, 0.9, [(f"$m = {m}$ g $= {nb(m / 1000)}$ kg", LN), (f"$v^2 = {v}^2 = {mill(v * v)}$", LN)])
    s += notes_coche(0.0, -0.3, [(f"$E_c = 0{{,}}5 \\times {nb(m / 1000)} \\times {mill(v * v)} = {nb(ec(m / 1000, v))}$ J", LV)])
    return fig(s)


def a4():
    lignes = [["", "en km/h", "en m/s"]] + [[o.split()[1], f"${vk}$", f"${nb(vk / 3.6)}$"] for o, vk in A4]
    t, L, bas = tableau(lignes, [2.0, 1.8, 1.8], verts={(i, 2) for i in range(1, 5)})
    s = t + notes_coche(0.0, bas - 0.2, [("km/h → m/s : on divise par $3{,}6$", LV)])
    return fig(s)


def a5():
    m, vk = A5["m"], A5["vk"]
    v = vk / 3.6
    s = drone(0.8, 0.3)
    s += notes_coche(1.9, 0.75, [(f"$v = {nb(vk)} \\div 3{{,}}6 = {nb(v)}$ m/s", LV)])
    s += notes_coche(0.0, -0.3, [(f"$E_c = 0{{,}}5 \\times {nb(m)} \\times {nb(v)}^2 = {nb(ec(m, v))}$ J", LV),
                                 ("posé au sol : $v = 0$, $E_c = 0$", LV)])
    s += notes(0.0, -1.4, [("en marche arrière : même $E_c$,", LN), ("jamais négative", LN)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : masse et vitesse, freinage
def b1():
    k = B1["k"]
    s = barres([("à la vitesse $v$", k * k, "$E_c$", "cyan!30", "leg"), (f"à la vitesse $v \\div {k}$", 1, f"$E_c \\div {k * k}$", "cyan!30", LV)], 0.4, x_lab=2.4)
    s += notes_coche(0.0, -0.55, [(f"$\\left(\\dfrac{{1}}{{{k}}}\\right)^2 = \\dfrac{{1}}{{{k * k}}}$ : divisée par ${k * k}$", LV)], pas=0.7)
    return fig(s)


def b2():
    vals = sorted(((lab, ec(m, v)) for _, m, v, lab in B2), key=lambda t: t[1])
    k = 3.0 / vals[-1][1]
    s = barres([(lab, e, f"${nb(e)}$ J", "cyan!30", "leg") for lab, e in vals], k, x_lab=1.9)
    s += notes(0.0, -0.55, [("$E_c = \\dfrac{1}{2} \\times m \\times v^2$ pour chacun", LN)], pas=0.6)
    s += notes_coche(0.0, -1.25, [("la vitesse compte au carré", LV)])
    return fig(s)


def b3():
    m, E = B3["m"], B3["E"]
    v2 = 2 * E / m
    s = camionnette(0.0, 0.0, 0.6)
    s += notes(1.8, 0.85, [(f"$m = {mill(m)}$ kg", LN), (f"$E_c = {mill(E)}$ J", LN)])
    s += notes(0.0, -0.3, [(f"$v^2 = \\dfrac{{2 \\times {mill(E)}}}{{{mill(m)}}} = {nb(v2)}$", LN)], pas=0.75)
    s += notes_coche(0.0, -1.15, [(f"$v = \\sqrt{{{nb(v2)}}} = {nb(v2 ** 0.5)}$ m/s", LV)])
    return fig(s)


def b4():
    s = conversion(0.0, 0.0, "cinétique", "thermique")
    s += notes_coche(0.0, -0.7, [("les disques chauffent : l’énergie", LV), ("cinétique devient thermique", LV)])
    return fig(s)


def b5(cor=False):
    m, vk = B5["m"], B5["vk"]
    s = voiture(2.0, 0.0, 0.42, "blue!30") + fleche_v(3.2, 4.4, 0.45, f"${vk}$ km/h")
    s += noeud(2.0, -0.12, f"voiture électrique : ${mill(m)}$ kg", LN, "north")
    if not cor:
        return fig(s)
    v = vk / 3.6
    s += notes(-0.2, -0.75, [(f"$v = {vk} \\div 3{{,}}6 = {nb(v)}$ m/s", LN)])
    s += notes_coche(-0.2, -1.25, [(f"$E_c = 0{{,}}5 \\times {mill(m)} \\times {nb(v)}^2 = {mill(ec(m, v))}$ J", LV)])
    s += notes(-0.2, -1.85, [("freins : cinétique → thermique", "leg,text=red!70!black")])
    s += notes_coche(-0.2, -2.35, [("récupératif : une partie → électrique", LV), ("choc : déformation + thermique", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== quiz 3 : distance d'arrêt, facteurs
def c1():
    v = 20
    dr, dfr = v * 1.0, v * v / 14
    k = 0.1
    s = route(-1.2, 5.2, 0.0)
    s += voiture(-0.25 * 2.125, 0.02, 0.25, "red!55")
    t1, x1 = empile(-0.95, [(dr, REAC)], k)
    t2, x2 = empile(-0.95, [(dfr, FREIN)], k, x0=x1)
    s += t1 + t2
    s += noeud(x1 / 2, -1.2, "réaction :\\\\vitesse\\\\constante", "leg", "north") + noeud((x1 + x2) / 2, -1.2, "freinage :\\\\la vitesse\\\\diminue", "leg", "north")
    s += notes_coche(-1.2, -2.6, [("pendant la réaction, on ne freine pas :", LV), ("la voiture garde la même vitesse", LV)])
    return fig(s)


def c2():
    vk, tr = C2["vk"], C2["tr"]
    v = vk / 3.6
    k = 0.1
    s = route(-0.6, 5.6, 0.0) + voiture(0.5 - 0.25 * 2.125, 0.02, 0.25, "red!55")
    s += f"\\draw[cote] (0.5,-0.75) -- ({f(0.5 + v * tr * k)},-0.75);\n" + noeud(0.5 + v * tr * k / 2, -0.82, f"$d_R = {nb(v * tr)}$ m", LV, "north")
    s += notes(-0.6, -1.4, [(f"$v = {vk} \\div 3{{,}}6 = {nb(v)}$ m/s", LN)])
    s += notes_coche(-0.6, -1.9, [(f"$d_R = v \\times t_R = {nb(v)} \\times {nb(tr)} = {nb(v * tr)}$ m", LV)])
    return fig(s)


def c3(cor=False):
    v1, d1, v2 = C3["v1"], C3["d1"], C3["v2"]
    d2 = d1 * (v2 / v1) ** 2
    k = 0.07
    s = camion(0.0, 1.0, 0.45)
    s += noeud(1.55, 0.5, f"${v1}$ km/h", "leg", "east") + f"\\fill[{FREIN}] (1.65,0.34) rectangle ({f(1.65 + d1 * k)},0.66);\n" + noeud(1.73 + d1 * k, 0.5, f"${d1}$ m", "leg", "west")
    s += noeud(1.55, -0.05, f"${v2}$ km/h", "leg", "east")
    if not cor:
        s += noeud(1.73, -0.05, "?", "leg", "west")
        return fig(s)
    s += f"\\fill[{FREIN}] (1.65,-0.21) rectangle ({f(1.65 + d2 * k)},0.11);\n" + noeud(1.73 + d2 * k, -0.05, f"${nb(d2)}$ m", LV, "west")
    s += notes(0.0, -0.55, [(f"vitesse $\\times {nb(v2 / v1)}$ : $d_F \\times {nb(v2 / v1)}^2 = \\times {nb((v2 / v1) ** 2)}$", LN)])
    s += notes_coche(0.0, -1.05, [(f"${d1} \\times {nb((v2 / v1) ** 2)} = {nb(d2)}$ m, et non ${nb(d1 * v2 / v1)}$ m", LV)])
    return fig(s)


def c4():
    v = C4["v"]
    k = 0.03
    s = noeud(0.0, 1.0, f"même vitesse : ${v}$ m/s", LN, "west")
    for i, (lab, a) in enumerate((("route sèche", 14), ("route mouillée", 10))):
        y = 0.45 - 0.6 * i
        t, xe = empile(y, [(v * 1.0, REAC), (v * v / a, FREIN)], k, x0=2.3)
        s += noeud(2.2, y, lab, "leg", "east") + t + noeud(xe + 0.08, y, f"${nb(v + v * v / a)}$ m", "leg", "west")
    s += legende(0.0, -0.72)
    s += notes_coche(0.0, -1.1, [("même distance de réaction ; seule la", LV), ("distance de freinage s’allonge", LV)])
    return fig(s)


def c5():
    k = 0.025
    s = noeud(0.0, 1.05, "route mouillée : $d_F = \\dfrac{v^2}{10}$", LN, "west")
    for i, vk in enumerate((C5["v1k"], C5["v2k"])):
        v = vk / 3.6
        y = 0.3 - 0.6 * i
        t, xe = empile(y, [(v, REAC), (v * v / 10, FREIN)], k, x0=1.6)
        s += noeud(1.5, y, f"${vk}$ km/h", "leg", "east") + t + noeud(xe + 0.08, y, f"${nb(v + v * v / 10)}$ m", "leg", "west")
    s += legende(0.0, -0.82)
    lignes = []
    for vk in (C5["v1k"], C5["v2k"]):
        v = vk / 3.6
        lignes.append((f"${vk}$ km/h $= {nb(v)}$ m/s : ${nb(v)} + {nb(v * v / 10)} = {nb(v + v * v / 10)}$ m", LN))
    s += notes(0.0, -1.15, lignes)
    d1 = C5["v1k"] / 3.6 + (C5["v1k"] / 3.6) ** 2 / 10
    d2 = C5["v2k"] / 3.6 + (C5["v2k"] / 3.6) ** 2 / 10
    s += notes_coche(0.0, -2.15, [(f"à ${C5['v2k']}$ km/h : ${nb(d2)}$ m au lieu de ${nb(d1)}$ m", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le minibus et le tracteur
KX = 0.048    # cm par mètre sur la route du contexte


def x_contexte():
    xa = 1.2                         # avant du minibus
    s = route(-0.7, 6.1, 0.0)
    s += bus(xa - 0.9, 0.02, 0.3)
    s += tracteur(xa + X["obst"] * KX, 0.02, 0.75)
    s += fleche_v(-0.3, 0.9, 0.85, f"${X['v']}$ m/s")
    s += panneau(3.0, 1.25, X["lim"], r=0.3, sol=0.0)
    s += noeud(xa + X["obst"] * KX + 0.45, 1.05, "tracteur\\\\arrêté", LG, "south")
    s += f"\\draw[cote] ({f(xa)},-0.75) -- ({f(xa + X['obst'] * KX)},-0.75);\n" + noeud(xa + X["obst"] * KX / 2, -0.82, f"${X['obst']}$ m", "leg", "north")
    s += noeud(-0.8, -1.35, f"minibus : ${mill(X['m'])}$ kg", LN, "north west")
    return fig(s)


def x1():
    m, v = X["m"], X["v"]
    s = notes(0.0, 0.0, [("$E_c = \\dfrac{1}{2} \\times m \\times v^2$", LN), (f"$E_c = 0{{,}}5 \\times {mill(m)} \\times {v}^2$", LN),
                         (f"$E_c = 0{{,}}5 \\times {mill(m)} \\times {v * v}$", LN)], pas=0.7)
    s += notes_coche(0.0, -2.1, [(f"$E_c = {mill(ec(m, v))}$ J", LV)])
    return fig(s)


def x2():
    v = X["v"]
    s = panneau(0.45, 0.6, X["lim"], r=0.38, sol=-0.3)
    s += notes(1.2, 0.95, [(f"${v}$ m/s $= {v} \\times 3{{,}}6$ km/h", LN)])
    s += notes_coche(1.2, 0.35, [(f"$= {nb(v * 3.6)}$ km/h", LV), (f"${nb(v * 3.6)} > {X['lim']}$ : trop vite", LV)])
    return fig(s)


def x3():
    m, v, v2 = X["m"], X["v"], X["v2"]
    k = 3.6 / ec(m, v)
    s = barres([(f"${v}$ m/s", ec(m, v), f"${mill(ec(m, v))}$ J", "cyan!30", "leg"), (f"${v2}$ m/s", ec(m, v2), f"${mill(ec(m, v2))}$ J", "cyan!30", LV)], k, x_lab=1.2)
    s += notes_coche(0.0, -0.55, [(f"vitesse $\\div 2$ : $E_c \\div 2^2 = \\div 4$", LV)])
    return fig(s)


def x4():
    m, v, v2 = X["m"], X["v"], X["v2"]
    E1, E2 = ec(m, v), ec(m, v2)
    k = 3.6 / E1
    s = barres([("avant", E1, f"${mill(E1)}$ J", "cyan!30", "leg"), ("après", E2, f"${mill(E2)}$ J", "cyan!30", "leg"),
                ("freins", E1 - E2, f"${mill(E1 - E2)}$ J", "red!25", LV)], k, x_lab=1.2)
    s += notes(0.0, -0.55, [("convertie en énergie thermique :", "leg,text=red!70!black")])
    s += notes_coche(0.0, -1.05, [(f"${mill(E1)} - {mill(E2)} = {mill(E1 - E2)}$ J", LV)])
    return fig(s)


def obstacle(x0, k, y0, y1):
    xo = x0 + X["obst"] * k
    return (f"\\draw[otOrange!80!black,line width=0.8pt,dashed] ({f(xo)},{f(y0)}) -- ({f(xo)},{f(y1)});\n"
            + noeud(xo, y1 + 0.05, f"tracteur : ${X['obst']}$ m", LO, "south"))


def x5():
    v = X["v"]
    dr, dfr = v * X["tr"], v * v / X["k_sec"]
    k = 0.06
    t, xe = empile(0.0, [(dr, REAC), (dfr, FREIN)], k)
    s = t + obstacle(0.0, k, -0.35, 0.5) + legende(0.0, -0.65)
    s += notes(0.0, -1.0, [(f"$d_R = {v} \\times {X['tr']} = {nb(dr)}$ m", LN), (f"$d_F = \\dfrac{{{v}^2}}{{{X['k_sec']}}} = {nb(dfr)}$ m", LN)], pas=0.6)
    s += notes_coche(0.0, -2.65, [(f"$d_A = {nb(dr)} + {nb(dfr)} = {nb(dr + dfr)}$ m", LV)])
    return fig(s)


def x6():
    k = 0.06
    s = ""
    lignes = []
    for i, v in enumerate((X["v"], X["v2"])):
        y = 0.4 - 0.6 * i
        dr, dfr = v * X["tr"], v * v / X["k_sec"]
        t, xe = empile(y, [(dr, REAC), (dfr, FREIN)], k, x0=1.1)
        s += noeud(1.0, y, f"${v}$ m/s", "leg", "east") + t
        lignes.append((f"${v}$ m/s : $d_A = {nb(dr)} + {nb(dfr)} = {nb(dr + dfr)}$ m", LN))
    s += obstacle(1.1, k, -0.45, 0.75) + legende(0.0, -0.75)
    s += notes(0.0, -1.1, lignes)
    s += notes_coche(0.0, -2.1, [(f"arrêt ${nb(X['obst'] - X['v'] - X['v'] ** 2 / X['k_sec'])}$ m avant le tracteur", LV),
                                  (f"à ${X['v2']}$ m/s : $d_F \\div 4$, $d_A = {nb(X['v2'] + X['v2'] ** 2 / X['k_sec'])}$ m", LV)])
    return fig(s)


def x7():
    v = X["v"]
    dr, dfr = v * X["tr_tel"], v * v / X["k_mou"]
    k = 0.045
    t, xe = empile(0.0, [(dr, REAC), (dfr, FREIN)], k)
    s = t + obstacle(0.0, k, -0.35, 0.5) + legende(0.0, -0.65)
    s += notes(0.0, -1.0, [(f"téléphone : $d_R = {v} \\times {X['tr_tel']} = {nb(dr)}$ m", LN), (f"mouillée : $d_F = \\dfrac{{{v}^2}}{{{X['k_mou']}}} = {nb(dfr)}$ m", LN)], pas=0.6)
    s += notes_coche(0.0, -2.65, [(f"$d_A = {nb(dr)} + {nb(dfr)} = {nb(dr + dfr)}$ m $> {X['obst']}$ m", LV)])
    return fig(s)


def x8():
    rows = [["$v$ (m/s)", "$d_A$ sur route mouillée (m)"]]
    bonne = max(v for v in X["choix8"] if v + v * v / X["k_mou"] < X["obst"])
    verts = set()
    for i, v in enumerate(X["choix8"]):
        d = v * X["tr"] + v * v / X["k_mou"]
        rows.append([f"${v}$", f"${nb(v)} + {nb(v * v / X['k_mou'])} = {nb(d)}$"])
        if v == bonne:
            verts |= {(i + 1, 0), (i + 1, 1)}
    t, L, bas = tableau(rows, [1.4, 4.6], verts=verts)
    s = t + notes_coche(0.0, bas - 0.2, [(f"${bonne}$ m/s : ${nb(bonne + bonne ** 2 / X['k_mou'])}$ m $< {X['obst']}$ m", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
