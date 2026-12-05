# -*- coding: utf-8 -*-
r"""Figures du quiz « L'Univers et le système solaire » (physique-chimie 4e, notion 539).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : astres, Saturne et ses anneaux devant et derrière la planète,
étoiles, galaxies, axes gradués, personnage).
Rigueur : axes de distances à l'échelle (UA, millions d'al) et calculés à partir des données ; échelles de puissances
de dix logarithmiques (une graduation = × 10) avec des positions calculées (log10) ; Voie lactée de 100 000 al avec le
Soleil à 26 000 al du centre et le Grand Nuage de Magellan à 160 000 al, à la même échelle ; la lumière ne part que
des étoiles (Soleil, Altaïr), les planètes et satellites la renvoient. Contexte sans vert et sans réponse ; aucun
texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig539_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  dbl/.style={line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}},
  lum/.style={yellow!70!orange,line width=1.3pt,-{Stealth[length=2.4mm]}},
  lumR/.style={otInk!55,line width=1.1pt,-{Stealth[length=2.3mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"
POS = {}                                      # figure -> positions calculées (relues par la vérification)
COL = {p[0]: p[4] for p in _c.PLANETES}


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


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), hs=None):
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


def soleil_r(x, y, r=0.45):
    """Soleil (étoile) avec ses rayons : il produit sa lumière."""
    s = _c.astre(x, y, r, "yellow!80!orange")
    for k in range(12):
        a = k * math.pi / 6
        s += trait(x + (r + 0.07) * math.cos(a), y + (r + 0.07) * math.sin(a), x + (r + 0.22) * math.cos(a), y + (r + 0.22) * math.sin(a),
                   "orange!80!black,line width=0.7pt")
    return s


def telescope(x, y, ang=40, L=1.25):
    """Télescope sur trépied, pieds en y ; renvoie (code, extrémité avant du tube)."""
    mx, my = x, y + 0.95
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    nx, ny = -dy, dx
    s = ""
    for px in (x - 0.42, x + 0.42):
        s += trait(mx, my, px, y, "otInk!70,line width=0.9pt")
    s += trait(mx, my, x, y, "otInk!70,line width=0.9pt")
    a0, a1, w = -0.35 * L, 0.65 * L, 0.13
    pts = [(mx + a0 * dx + w * nx, my + a0 * dy + w * ny), (mx + a1 * dx + w * nx, my + a1 * dy + w * ny),
           (mx + a1 * dx - w * nx, my + a1 * dy - w * ny), (mx + a0 * dx - w * nx, my + a0 * dy - w * ny)]
    s += "\\filldraw[fill=otNavy!55,draw=otInk!75,line width=0.6pt] " + " -- ".join(f"({f(px)},{f(py)})" for px, py in pts) + " -- cycle;\n"
    ox, oy = mx + (a0 - 0.12) * dx, my + (a0 - 0.12) * dy
    s += trait(mx + a0 * dx, my + a0 * dy, ox, oy, "otInk!75,line width=2.2pt")
    s += f"\\fill[otInk!75] ({f(mx)},{f(my)}) circle (0.06);\n"
    return s, (mx + a1 * dx, my + a1 * dy)


def axe_log(x0, y0, emin, emax, k, labels, unite="m"):
    """Échelle de puissances de dix : une graduation = × 10 ; renvoie (code, position d'une longueur)."""
    s = trait(x0 - 0.15, y0, x0 + (emax - emin) * k + 0.35, y0, "otInk!70,line width=0.8pt,-{Stealth[length=2mm]}")
    for e in range(emin, emax + 1):
        xx = x0 + (e - emin) * k
        s += trait(xx, y0 - 0.08, xx, y0 + 0.08, "otInk!70,line width=0.6pt")
        if e in labels:
            t = "$1$" if e == 0 else f"$10^{{{e}}}$"
            s += noeud(xx, y0 - 0.12, t + (f" {unite}" if unite and e == labels[-1] else ""), "legP", "north")
    return s, (lambda v: x0 + (math.log10(v) - emin) * k)


def dbl(x0, x1, y, col="otNavy"):
    return trait(x0, y, x1, y, f"dbl,{col}")


# ====================================================================== quiz 1 : système solaire, UA
def a1():
    roch = ["Mercure", "Vénus", "Terre", "Mars"]
    gaz = ["Jupiter", "Saturne", "Uranus", "Neptune"]
    t, xs, ys = tableau([["planètes\\\\rocheuses", "planètes\\\\gazeuses"]] + [[r, g] for r, g in zip(roch, gaz)], [3.2, 3.2],
                        hs=[0.95, 0.55, 0.55, 0.55, 0.55], verts={(3, 1)})
    s = t
    for i, (r, g) in enumerate(zip(roch, gaz)):
        yc = (ys[i + 1] + ys[i + 2]) / 2
        s += _c.astre(0.4, yc, 0.13, COL[r]) + _c.astre(3.6, yc, 0.17, COL[g])
    s += notes(0.0, ys[-1] - 0.15, [("rocheuses : avant les astéroïdes, petites.", LG), ("gazeuses : après, très grosses.", LG)], pas=0.45)
    return fig(s)


FIGURES["a1_corrige"] = a1()


def a2():
    s = soleil_r(0.0, 0.0, 0.48)
    s += _c.astre(4.6, 0.0, 0.42, COL["Jupiter"])
    s += trait(0.8, 0.0, 4.1, 0.0, "lum")
    s += noeud(2.45, 0.12, "lumière du Soleil", "leg", "south")
    s += noeud(-0.45, -0.85, "le Soleil :\\\\une étoile qui\\\\produit sa\\\\lumière", LV, "north west")
    s += noeud(4.6, -0.6, "Jupiter :\\\\une planète,\\\\éclairée par\\\\le Soleil", "leg", "north")
    return fig(s)


FIGURES["a2_corrige"] = a2()


def a3():
    t, xs, ys = tableau([["rang", "planète", "distance\\\\au Soleil"], ["$2$", "Vénus", "$0{,}72$ UA"], ["$4$", "Mars", "$1{,}52$ UA"],
                         ["$6$", "Saturne", "$9{,}5$ UA"], ["$7$", "Uranus", "$19{,}2$ UA"]], [1.3, 2.1, 2.3],
                        hs=[0.95, 0.55, 0.55, 0.55, 0.55], verts={(i, 1) for i in range(1, 5)})
    s = t + noeud(xs[-1] / 2, ys[-1] - 0.15, "« Me Voici Tout Mouillé,\\\\J’ai Suivi Un Nuage »", LG, "north")
    return fig(s)


FIGURES["a3_corrige"] = a3()


def a4():
    k = 1.65
    s, pos = _c.axe(0.0, 0.0, 3 * k, 3, 1, "", zero=False, fin="UA")
    s += _c.astre(0.0, 0.0, 0.16, "yellow!80!orange") + noeud(-0.25, 0.0, "Soleil", "leg", "east")
    s += _c.astre(pos(1), 0.0, 0.1, COL["Terre"]) + noeud(pos(1), 0.2, "Terre", "leg", "south")
    s += _c.astre(pos(2.8), 0.0, 0.07, "gray!60") + noeud(pos(2.8), 0.2, "Cérès", "leg", "south")
    s += dbl(0.0, pos(2.8), 0.95) + noeud(pos(1.4), 1.0, "$2{,}8$ UA", LN, "south")
    s += f"\\draw[otNavy,line width=0.7pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] (0,-0.55) -- ({f(pos(1))},-0.55);\n"
    s += noeud(pos(0.5), -0.75, "$1$ UA $\\approx 150$\\\\millions de km", LN, "north")
    s += noeud(pos(2.8), -0.6, "$2{,}8 \\times 150 = 420$\\\\millions de km", LV, "north")
    POS["a4"] = {"Terre": pos(1), "Cérès": pos(2.8)}
    return fig(s)


FIGURES["a4_corrige"] = a4()


def a5():
    k = 0.072
    s, pos = _c.axe(0.0, 0.0, 70 * k, 70, 10, "", zero=False, fin="UA")
    s += _c.astre(0.0, 0.0, 0.12, "yellow!80!orange") + noeud(-0.22, 0.0, "Soleil", "leg", "east")
    s += _c.astre(pos(1), 0.0, 0.05, COL["Terre"]) + noeud(pos(1) + 0.05, 0.15, "Terre", "legP", "south west")
    s += _c.astre(pos(30), 0.0, 0.09, COL["Neptune"]) + _c.astre(pos(68), 0.0, 0.06, "gray!60")
    s += trait(pos(30), 0.1, pos(30), 0.8, "rappel,dashed") + trait(pos(68), 0.08, pos(68), 1.6, "rappel,dashed")
    s += dbl(0.0, pos(30), 0.8) + noeud(pos(15), 0.85, "Neptune : $30$ UA", "leg", "south")
    s += dbl(0.0, pos(68), 1.6, VD) + noeud(pos(34), 1.65, "Éris : $10~200 \\div 150 = 68$ UA", LV, "south")
    s += noeud(pos(35), -0.6, "Éris : $68$ fois plus loin\\\\du Soleil que la Terre", LV, "north")
    POS["a5"] = {"Neptune": pos(30), "Éris": pos(68), "k": k}
    return fig(s)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : lumière, galaxies
def b1():
    s = _c.etoile(0.0, 0.0, 0.26)
    s += trait(0.4, 0.0, 5.6, 0.0, "lum")
    s += noeud(3.0, 0.12, "la lumière voyage $1$ an", LG, "south")
    s += trait(0.0, -0.32, 0.0, -0.75, "rappel") + trait(5.6, -0.12, 5.6, -0.75, "rappel")
    s += dbl(0.0, 5.6, -0.65, VD)
    s += noeud(2.8, -0.75, "$1$ année-lumière $\\approx 9{,}46 \\times 10^{12}$ km :\\\\c’est une distance", LV, "north")
    return fig(s)


FIGURES["b1_corrige"] = b1()

FIGURES["b2_corrige"] = fig(vchaine(["$90$ millions de km $= 90~000~000$ km", "$90~000~000 \\div 300~000 = 300$ s", "$300 \\div 60 = 5$ min"],
                                    ["$\\div 300~000$ km/s", "$\\div 60$"], larg=5.6))

AL_CM = 1.1 / 50000                           # b3 : 1,1 cm pour 50 000 al (Voie lactée de 100 000 al)


def b3():
    R = 50000 * AL_CM
    s = _c.galaxie(0.0, 0.0, R, 3)
    xs = 26000 * AL_CM
    xl = xs + 160000 * AL_CM
    s += f"\\fill[red!80!black] ({f(xs)},0) circle (0.05);\n"
    s += trait(xs + 0.03, 0.05, 1.05, 0.95, "rappel") + noeud(1.05, 0.95, "Soleil", "legR", "south west")
    s += noeud(-0.2, R + 0.08, "Voie lactée", LN, "south")
    s += f"\\shade[inner color=otNavy!40,outer color=otNavy!6] ({f(xl)},0) ellipse (0.36 and 0.22);\n"
    s += trait(xs + 0.12, 0.0, xl - 0.42, 0.0, "dbl,otNavy") + noeud((xs + xl) / 2 + 0.25, 0.1, "$160~000$ al", LN, "south")
    s += noeud(xl, -0.32, "Grand Nuage\\\\de Magellan", "leg", "north")
    s += noeud(xl, -1.15, "hors de la\\\\Voie lactée", LV, "north")
    s += trait(-R, -R - 0.15, -R, -R - 0.45, "rappel") + trait(R, -R - 0.15, R, -R - 0.45, "rappel")
    s += dbl(-R, R, -R - 0.35, VD) + noeud(0.0, -R - 0.45, "$100~000$ al", LV, "north")
    s += noeud(1.8, -2.25, "distances à l’échelle", LG, "north")
    POS["b3"] = {"R": R, "soleil": xs, "lmc": xl}
    return fig(s)


FIGURES["b3_corrige"] = b3()


def b4():
    t, xs, ys = tableau([["", "description"], ["étoile\\\\(Sirius)", "boule de gaz\\\\très chaude qui\\\\produit sa lumière"],
                         ["système\\\\solaire", "le Soleil, huit\\\\planètes et des\\\\petits corps"],
                         ["Voie lactée", "plus de $100$\\\\milliards d’étoiles,\\\\dont le Soleil"],
                         ["Univers", "des centaines\\\\de milliards\\\\de galaxies"]], [2.3, 3.9],
                        hs=[0.55, 1.3, 1.3, 1.3, 1.3], verts={(i, 1) for i in range(1, 5)})
    s = t + trait(-0.3, ys[1] - 0.1, -0.3, ys[-1] + 0.1, "fl")
    s += f"\\node[legN,rotate=90,anchor=south] at ({f(-0.42)},{f((ys[1] + ys[-1]) / 2)}) {{de plus en plus grand}};\n"
    return fig(s)


FIGURES["b4_corrige"] = b4()


def b5():
    k = 0.38
    s = ""
    for j, (nom, v, col) in enumerate((("Proxima\\\\du Centaure", 4.2, "otNavy!30"), ("Sirius", 8.6, "otGreen!35"))):
        y = -1.0 * j
        s += f"\\filldraw[fill={col},draw=otInk!60,line width=0.5pt] (0,{f(y)}) rectangle ({f(v * k)},{f(y + 0.45)});\n"
        s += noeud(-0.1, y + 0.225, nom, "leg", "east")
        s += noeud(v * k + 0.1, y + 0.225, f"${_c.fr(v)}$ al", LV if j else "leg", "west")
    s += trait(4.2 * k, -1.0, 4.2 * k, -0.55, "otInk!60,dashed,line width=0.6pt")
    s += noeud(4.3 * k, -1.1, "$8{,}6 \\div 4{,}2 \\approx 2$ : deux fois plus loin", LV, "north")
    s += noeud(4.3 * k, -1.6, "$8{,}6 \\times 9{,}46 \\times 10^{12} \\approx 8{,}1 \\times 10^{13}$ km", LV, "north")
    s += noeud(4.3 * k, -2.1, "toute lumière : $300~000$ km/s", LG, "north")
    POS["b5"] = {"k": k}
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : puissances de dix, passé
def c1():
    chiffres = "6800000"
    p = 0.5
    s = ""
    for i, ch in enumerate(chiffres):
        s += noeud(p * i, 0.0, f"${ch}$", "leg,font=\\otRegular\\fontsize{13}{15}\\selectfont")

    def g(i):
        return p * i + p / 2
    s += noeud(g(6), -0.12, ",", "leg,text=otMuted,font=\\otRegular\\fontsize{13}{15}\\selectfont")
    s += noeud(g(0), -0.12, ",", f"leg,text={VD},font=\\otRegular\\fontsize{{13}}{{15}}\\selectfont")
    for i in range(6, 0, -1):
        s += (f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({f(g(i))},0.3) to[out=120,in=60] ({f(g(i - 1))},0.3);\n")
    s += noeud(g(3), 0.62, "la virgule recule de $6$ rangs", LV, "south")
    s += noeud(g(3), -0.5, "$6~800~000 = 6{,}8 \\times 10^{6}$", LV, "north")
    s += noeud(g(3), -1.05, "$6{,}8$ est compris entre $1$ et $10$", LG, "north")
    return fig(s)


FIGURES["c1_corrige"] = c1()

C2 = [("virus", 1e-7), ("pollen", 3e-5), ("fourmi", 0.005), ("Everest", 8849)]


def c2():
    k = 0.52
    s, pos = axe_log(0.0, 0.0, -7, 4, k, [-7, -5, -3, -1, 1, 3])
    hauts = [0.25, 0.85, 0.25, 0.25]
    for n, ((nom, v), h) in enumerate(zip(C2, hauts)):
        x = pos(v)
        s += f"\\fill[otOrange!85!black] ({f(x)},0) circle (0.06);\n"
        if h > 0.5:
            s += trait(x, 0.08, x, h, "rappel")
        s += noeud(x, h, f"${n + 1}$ {nom}", LV, "south")
    s += noeud(pos(1e-1), -0.65, "longueur ; une graduation $= \\times 10$", LG, "north")
    POS["c2"] = {nom: pos(v) for nom, v in C2}
    return fig(s)


FIGURES["c2_corrige"] = c2()


def c3():
    k = 0.38
    s, pos = axe_log(0.0, 0.0, -7, 7, k, [-7, 0, 7])
    for nom, v in (("virus", 1e-7), ("Mars", 1e7)):
        s += f"\\fill[otOrange!85!black] ({f(pos(v))},0) circle (0.06);\n" + noeud(pos(v), 0.15, nom, "leg", "south")
    s += f"\\draw[{VD},line width=0.8pt,decorate,decoration={{brace,amplitude=6pt}}] ({f(pos(1e-7))},0.7) -- ({f(pos(1e7))},0.7);\n"
    s += noeud(pos(1), 0.95, "$7 - (-7) = 14$ puissances de dix", LV, "south")
    s += noeud(pos(1), -0.65, "chaque graduation : $\\times 10$", LG, "north")
    POS["c3"] = {"virus": pos(1e-7), "Mars": pos(1e7)}
    return fig(s)


FIGURES["c3_corrige"] = c3()


def c4():
    s = _c.etoile(0.0, 0.0, 0.26, "white!70!yellow")
    s += _c.astre(6.0, 0.0, 0.22, COL["Terre"])
    for xx in (0.55, 1.75, 2.95, 4.15):
        s += trait(xx, 0.0, xx + 0.8, 0.0, "lum")
    s += trait(0.0, 0.32, 0.0, 0.85, "rappel") + trait(6.0, 0.3, 6.0, 0.85, "rappel")
    s += dbl(0.0, 6.0, 0.75) + noeud(3.0, 0.8, "$16{,}7$ al", LN, "south")
    s += noeud(0.0, -0.35, "Altaïr", "leg", "north") + noeud(6.0, -0.3, "Terre", "leg", "north")
    s += noeud(2.95, -0.2, "lumière déjà partie,\\\\encore en route", LG, "north")
    s += noeud(3.0, -1.15, "elle met $16{,}7$ ans à arriver : on verrait\\\\encore Altaïr pendant $16{,}7$ ans", LV, "north")
    return fig(s)


FIGURES["c4_corrige"] = c4()


def c5():
    k = 1.9
    s, pos = _c.axe(0.0, 0.0, 3 * k, 3, 1, "", zero=False)
    s += _c.astre(0.0, 0.0, 0.1, COL["Terre"]) + noeud(0.0, -0.15, "Terre", "leg", "north")
    for nom, v, st, ax, ancre in (("Andromède", 2.5, "leg", -0.12, "north east"), ("Triangle", 2.7, LV, 0.32, "north")):
        s += f"\\fill[otOrange!85!black] ({f(pos(v))},0) circle (0.06);\n"
        s += trait(pos(v), -0.07, pos(v) + ax, -0.55, "rappel") + noeud(pos(v) + ax, -0.55, nom, st, ancre)
    s += noeud(pos(1.5), -1.05, "distance à la Terre (millions d’al)", LG, "north")
    s += trait(pos(2.7), 0.08, pos(2.7), 1.8, "rappel,dashed")
    s += trait(pos(2.7), 0.5, pos(0) + 0.12, 0.5, f"{VD},line width=1.2pt,-{{Stealth[length=2.4mm]}}")
    s += noeud(pos(1.2), 0.58, "lumière reçue aujourd’hui :\\\\partie il y a $2{,}7$\\\\millions d’années", LV, "south")
    s += trait(pos(2.7), 1.8, pos(1.7), 1.8, "otOrange!85!black,line width=1.2pt,-{Stealth[length=2.4mm]}")
    s += noeud(pos(2.7), 1.88, "émise il y a $1$ million\\\\d’années : encore en route", LO, "south east")
    POS["c5"] = {"Andromède": pos(2.5), "Triangle": pos(2.7), "front": pos(1.7)}
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le club d'astronomie
def contexte():
    s = "\\filldraw[fill=otNavy!7,draw=otNavy!35,line width=0.6pt,rounded corners=4pt] (-0.1,1.55) rectangle (6.8,3.6);\n"
    s += _c.saturne(0.9, 2.75, 0.32) + _c.astre(1.62, 3.12, 0.06, "orange!55!brown")
    s += noeud(0.9, 2.2, "Saturne", "leg", "north") + noeud(1.75, 3.12, "Titan", "legP", "west")
    s += _c.etoile(3.45, 2.75, 0.22, "white!60!yellow") + noeud(3.45, 2.2, "Arcturus", "leg", "north")
    s += _c.galaxie(5.65, 2.8, 0.5, 9) + noeud(5.65, 2.2, "galaxie M81", "leg", "north")
    s += trait(-0.1, 0.0, 6.8, 0.0, "otInk!45,line width=0.7pt")
    s += _c.personnage(2.55, 0.0, 1.3, "otOrange!75")
    t, _ = telescope(3.35, 0.0, 38)
    s += t + noeud(2.55, -0.1, "Inès", "leg", "north")
    s += noeud(6.65, 0.15, "dessin,\\\\pas à l’échelle", LG, "south east")
    return fig(s)


FIGURES["x_contexte"] = contexte()


def x1():
    t, xs, ys = tableau([["astre", "nature", "sa lumière"], ["Arcturus", "étoile", "produite"], ["Saturne", "planète", "renvoyée"],
                         ["Titan", "satellite", "renvoyée"], ["la Lune", "satellite", "renvoyée"]], [2.0, 2.0, 2.2],
                        hs=[0.55] * 5, verts={(1, 0), (1, 1), (1, 2)})
    s = t + noeud(0.0, ys[-1] - 0.15, "seules les étoiles produisent leur lumière", LG, "north west")
    return fig(s)


FIGURES["x1_corrige"] = x1()


def x2():
    s = soleil_r(0.0, 1.3, 0.42)
    s += _c.saturne(3.1, 1.15, 0.28) + _c.astre(3.45, 1.9, 0.07, "orange!55!brown")
    t, (ox, oy) = telescope(5.7, 0.0, 148)
    s += t
    s += trait(0.72, 1.4, 3.33, 1.88, "lum")
    s += trait(3.55, 1.85, ox - 0.05, oy + 0.07, "lumR")
    s += noeud(-0.45, 0.6, "Soleil :\\\\il produit\\\\la lumière", "leg", "north west")
    s += noeud(3.45, 2.05, "Titan, éclairé,\\\\renvoie la lumière", LV, "south")
    s += noeud(3.1, 0.75, "Saturne", "leg", "north")
    s += noeud(5.7, -0.1, "télescope", "leg", "north")
    return fig(s)


FIGURES["x2_corrige"] = x2()

FIGURES["x3_corrige"] = fig(vchaine(["distance : $1~350$ millions de km", "$1~350 \\div 150 = 9$ UA"], ["$\\div 150$"],
                                    larg=5.4, dy=1.25)
                            + noeud(0.0, -1.65, "car $1$ UA $= 150$ millions de km", LG, "north"))

FIGURES["x4_corrige"] = fig(vchaine(["$1~350$ millions de km $= 1~350~000~000$ km", "$1~350~000~000 \\div 300~000 = 4~500$ s",
                                     "$4~500 \\div 60 = 75$ min"], ["$\\div 300~000$ km/s", "$\\div 60$"], larg=6.6))


def x5():
    R = 1.1
    s = _c.galaxie(0.0, 0.0, R, 3)
    s += f"\\fill[red!80!black] (-0.55,-0.2) circle (0.05);\n" + _c.etoile(-0.36, -0.12, 0.09, "white!60!yellow")
    s += noeud(-0.2, R + 0.08, "Voie lactée : $100~000$ al", LN, "south")
    s += noeud(0.0, -1.25, "Arcturus, à $37$ al :\\\\tout près du Soleil,\\\\dans notre galaxie", LV, "north")
    s += _c.galaxie(3.7, 0.0, 0.5, 9)
    s += trait(1.2, 0.0, 2.05, 0.0, "otNavy,line width=0.8pt,{Stealth[length=2mm]}-")
    s += trait(2.35, 0.0, 3.12, 0.0, "otNavy,line width=0.8pt,-{Stealth[length=2mm]}")
    s += trait(2.05, -0.15, 2.17, 0.15, "otNavy,line width=0.8pt") + trait(2.23, -0.15, 2.35, 0.15, "otNavy,line width=0.8pt")
    s += noeud(2.3, 0.15, "$12$ millions\\\\d’al", LN, "south")
    s += noeud(3.7, -0.65, "M81 : une\\\\autre galaxie", LV, "north")
    s += f"\\fill[red!80!black] (2.75,-1.6) circle (0.05);\n" + noeud(2.9, -1.6, "Soleil", "legP", "west")
    s += _c.etoile(2.75, -1.95, 0.09, "white!60!yellow") + noeud(2.9, -1.95, "Arcturus", "legP", "west")
    s += noeud(2.6, -2.25, "schéma pas\\\\à l’échelle", LG, "north west")
    return fig(s)


FIGURES["x5_corrige"] = x5()

FIGURES["x6_corrige"] = fig(vchaine(["$12$ millions d’al $= 1{,}2 \\times 10^{7}$ al",
                                     "$1{,}2 \\times 10^{7} \\times 9{,}46 \\times 10^{12} \\approx 11{,}4 \\times 10^{19}$ km",
                                     "$\\approx 1{,}1 \\times 10^{20}$ km : ordre $10^{20}$ km"],
                                    ["$\\times 9{,}46 \\times 10^{12}$ km par al", "notation scientifique"], larg=6.6))


def x7():
    t, xs, ys = tableau([["astre", "distance", "lumière\\\\partie il y a"], ["Saturne", "$1~350$ millions\\\\de km", "$75$ min"],
                         ["Arcturus", "$37$ al", "$37$ ans"]], [1.9, 2.7, 2.2], hs=[0.95, 0.95, 0.55], verts={(1, 2), (2, 2)})
    s = t + notes(0.0, ys[-1] - 0.15, [("on voit chaque astre tel qu’il était", LV), ("au départ de sa lumière ; même vitesse", LV),
                                         ("pour toutes : $300~000$ km/s.", LV)], pas=0.45)
    return fig(s)


FIGURES["x7_corrige"] = x7()


def x8():
    s = trait(-0.1, 0.0, 5.5, 0.0, "otInk!70,line width=0.8pt,-{Stealth[length=2mm]}") + noeud(5.55, 0.0, "temps", LG, "west")
    for xx in (0.3, 5.0):
        s += trait(xx, -0.08, xx, 0.08, "otInk!70,line width=0.6pt")
    s += _c.etoile(0.3, 0.6, 0.2, "red!45!yellow") + _c.astre(5.0, 0.6, 0.18, COL["Terre"])
    s += trait(0.6, 0.6, 4.7, 0.6, "lum")
    s += noeud(2.65, 0.95, "la lumière voyage $12$ millions d’années", "leg", "south")
    s += noeud(0.0, -0.15, "explosion : il y a\\\\$12$ millions d’années", LV, "north west")
    s += noeud(5.0, -0.15, "$2026$ :\\\\observation", "leg", "north")
    return fig(s)


FIGURES["x8_corrige"] = x8()
