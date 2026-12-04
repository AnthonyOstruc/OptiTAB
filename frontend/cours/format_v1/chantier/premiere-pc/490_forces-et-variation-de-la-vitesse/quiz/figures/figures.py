# -*- coding: utf-8 -*-
r"""Figures du quiz « Forces et variation de la vitesse » (physique-chimie Première, notion 490).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins à la largeur du téléphone (≤ 6,5 cm). Positions des chronophotographies et vecteurs vitesse calculés, à
l'échelle indiquée sur chaque figure (POINTS, vérifiés par verif_quiz.py) ; vecteurs variation de vitesse construits
« de l'extrémité de l'ancien à l'extrémité du nouveau » ; quand deux vecteurs sont colinéaires, chacun est tracé sur sa
propre ligne pour rester lisible ; forces tracées depuis le centre du système ; simulations recalculées comme dans les
programmes Python des énoncés. Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
"""
from math import cos, sin, radians, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  vecf/.style={line width=1.0pt,-{Stealth[length=1.7mm,width=1.5mm]}},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  code/.style={font=\ttfamily\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
OR = "otOrange!85!black"
NV = "otNavy"
G0 = 9.8


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, lignes=None):
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fl(x0, y0, x1, y1, coul, style="vec"):
    return f"\\draw[{style},{coul}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, coul="otInk", r=0.045):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_h(x0, x1, y, texte, st="legG"):
    s = (f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(x0)},{f(y)}) -- "
         f"({f(x1)},{f(y)});\n")
    return s + noeud((x0 + x1) / 2, y - 0.06, texte, st, "north")


def courbe(corps, xmin, xmax, ymin, ymax, xtick, ytick, xlab, ylab, xticklabels=None, yticklabels=None,
           larg="6.3cm", haut="4.6cm", apres="", extra=""):
    opt = (f"otWeb, axis lines=left, yticklabel style={{anchor=east,xshift=-1.5pt}}, width={larg}, height={haut}, "
           f"xmin={xmin}, xmax={xmax}, ymin={ymin}, ymax={ymax}, xtick={{{xtick}}}, ytick={{{ytick}}}, "
           "scaled y ticks=false, scaled x ticks=false, grid=both, ylabel style={at={(axis description cs:0,1)},"
           f"anchor=south east,rotate=0,xshift=-2pt}}, xlabel={{{xlab}}}, ylabel={{{ylab}}}")
    if xticklabels:
        opt += f", xticklabels={{{xticklabels}}}"
    if yticklabels:
        opt += f", yticklabels={{{yticklabels}}}"
    if extra:
        opt += ", " + extra
    return fig(f"\\begin{{axis}}[{opt}]\n" + corps + "\\end{axis}\n" + apres)


def lignes_vecteurs(rangs, x0=0.0, pas=0.45, y0=0.0):
    """Vecteurs colinéaires (horizontaux) tracés chacun sur sa ligne : rangs = [(xa, xb, coul, etiquette, st)]."""
    s = ""
    for i, (xa, xb, coul, et, st) in enumerate(rangs):
        y = y0 - pas * i
        s += fl(x0 + xa, y, x0 + xb, y, coul, "vecf")
        s += noeud(x0 + min(xa, xb) - 0.08, y, et, st, "east")
    return s


# ====================================================================== quiz 1 : vecteur vitesse et variation de vitesse
A1 = {"ech_pos": 6.0, "M1M3": 24.0, "tau": 0.040, "ech_v": 2.0}
A1["v2"] = A1["M1M3"] / 100 / (2 * A1["tau"])
A1["L"] = A1["v2"] / A1["ech_v"]
POINTS["a1"] = A1


def a1():
    d = A1["M1M3"] / 2 / A1["ech_pos"]
    s = tiret(-0.4, 0, 2 * d + 0.5, 0, "otMuted!60")
    for i in range(3):
        s += point(i * d, 0) + noeud(i * d, -0.08, f"$M_{i + 1}$", "leg", "north")
    s += fl(d, 0, d + A1["L"], 0, VD)
    s += noeud(d + A1["L"] / 2, 0.08, r"$\vec v_2$", LV, "south")
    s += cote_h(0, 2 * d, -0.75, r"$M_1M_3 = 24$ cm (réel)")
    s += notes(-0.4, -1.3, [(r"$v_2 = \dfrac{M_1M_3}{2\tau} = \dfrac{0{,}24}{0{,}080} = 3{,}0\ \mathrm{m\cdot s^{-1}}$", LV),
                            (r"échelle des vitesses : 1 cm pour $2\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.85)
    return s


FIGURES["a1_corrige"] = fig(a1())

A2 = {"R": 3.0, "th": 35.0, "L": 1.6}
POINTS["a2"] = A2


def a2():
    R, th = A2["R"], radians(A2["th"])
    pm = (-R * sin(th), -R + R * cos(th))
    pp = (R * sin(th), -R + R * cos(th))
    a0 = radians(90 + A2["th"] + 8)
    s = (f"\\draw[otNavy!60,line width=0.8pt] ({f(R * cos(a0))},{f(-R + R * sin(a0))}) arc[start angle={90 + A2['th'] + 8},"
         f"end angle={90 - A2['th'] - 8},radius={f(R)}];\n")
    s += tiret(pm[0], pm[1], pp[0], pp[1])
    s += f"\\draw[red!70!black,line width=0.7pt,dash pattern=on 3pt off 2pt,{FLECHE}] (0,0) -- ({f(pp[0])},{f(pp[1])});\n"
    s += fl(0, 0, A2["L"], 0, VD)
    for (x, y), nom, anc, dx in ((pm, "M_{i-1}", "south east", -0.06), ((0, 0), "M_i", "south", 0), (pp, "M_{i+1}", "south west", 0.06)):
        s += point(x, y) + noeud(x + dx, y + 0.08, f"${nom}$", "leg", anc)
    s += noeud(A2["L"] - 0.1, 0.08, r"$\vec v_i$", LV, "south west")
    s += notes(-2.3, -1.0, [(r"$\vec v_i$ parallèle à $[M_{i-1}M_{i+1}]$ : tangent", LV),
                            (r"direction de $M_i$ vers $M_{i+1}$ : pas tangente", "legR")], pas=0.48)
    return s


FIGURES["a2_corrige"] = fig(a2())

A3 = {"v1": (12.0, 0.0), "v3": (9.6, 7.2), "ech": 4.0}
POINTS["a3"] = A3


def a3():
    e = A3["ech"]
    x1, y1 = A3["v1"][0] / e, A3["v1"][1] / e
    x3, y3 = A3["v3"][0] / e, A3["v3"][1] / e
    s = point(0, 0)
    s += fl(0, 0, x1, y1, NV, "vecf") + fl(0, 0, x3, y3, NV, "vecf")
    s += fl(x1, y1, x3, y3, VD, "vecf")
    s += noeud(x1 / 2, -0.06, r"$\vec v_1$", "legN", "north")
    s += noeud(x3 / 2 - 0.05, y3 / 2 + 0.05, r"$\vec v_3$", "legN", "south east")
    s += noeud((x1 + x3) / 2 + 0.1, (y1 + y3) / 2, r"$\Delta \vec v_2$", LV, "west")
    s += notes(-0.3, -0.6, [(r"$\Delta \vec v_2\,(-2{,}4\ ;\ 7{,}2)$ ; $\Delta v_2 = 7{,}6\ \mathrm{m\cdot s^{-1}}$", LV),
                            ("vers l’intérieur du virage", LV),
                            (r"échelle : 1 cm pour $4\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.48)
    return s


FIGURES["a3_corrige"] = fig(a3())


def mini(x0, y0, cas):
    s = ""
    pas = 0.42
    if cas in ("frein", "accel", "const"):
        la, lb = {"frein": (1.8, 1.0), "accel": (1.0, 1.8), "const": (1.5, 1.5)}[cas]
        s += fl(x0, y0, x0 + la, y0, NV, "vecf") + noeud(x0 + la + 0.05, y0, "avant", "legG", "west")
        s += fl(x0, y0 - pas, x0 + lb, y0 - pas, NV, "vecf") + noeud(x0 + lb + 0.05, y0 - pas, "après", "legG", "west")
        if cas == "const":
            s += noeud(x0, y0 - 2 * pas, r"$\Delta \vec v = \vec 0$", LV, "west")
        else:
            s += fl(x0 + la, y0 - 2 * pas, x0 + lb, y0 - 2 * pas, VD, "vecf")
            s += noeud(x0 + max(la, lb) + 0.05, y0 - 2 * pas, r"$\Delta \vec v$", LV, "west")
    else:
        a = radians(40)
        L = 1.6
        bx, by = x0 + L * cos(a), y0 - 0.85 + L * sin(a)
        s += fl(x0, y0 - 0.85, x0 + L, y0 - 0.85, NV, "vecf") + noeud(x0 + L + 0.05, y0 - 0.85, "avant", "legG", "west")
        s += fl(x0, y0 - 0.85, bx, by, NV, "vecf") + noeud(bx, by + 0.03, "après", "legG", "south")
        s += fl(x0 + L, y0 - 0.85, bx, by, VD, "vecf")
        s += noeud((x0 + L + bx) / 2 + 0.12, (y0 - 0.85 + by) / 2 + 0.05, r"$\Delta \vec v$", LV, "west")
    return s


def a4():
    y2 = -2.9
    s = mini(0, 0, "frein") + mini(3.3, 0, "accel")
    s += noeud(1.2, -1.1, "freinage :\\\\vers l’arrière", LV, "north") + noeud(4.5, -1.1, "accélération :\\\\vers l’avant", LV, "north")
    s += mini(0, y2, "virage") + mini(3.3, y2, "const")
    s += noeud(1.2, y2 - 1.1, "virage :\\\\vers l’intérieur", LV, "north") + noeud(4.5, y2 - 1.1, "vitesse constante :\\\\nul", LV, "north")
    s += notes(-0.2, y2 - 2.05, [(r"bleu : vitesses avant et après ; vert : $\Delta \vec v$", "legG")])
    return s


FIGURES["a4_corrige"] = fig(a4())

A5 = {"d": [15, 13, 11, 9, 7], "tau": 0.25, "ech_pos": 10.0, "ech_v": 0.8, "ech_c": 0.2}
A5["x"] = [0.0]
for _d in A5["d"]:
    A5["x"].append(A5["x"][-1] + _d)
A5["v2"] = (A5["x"][3] - A5["x"][1]) / 100 / (2 * A5["tau"])
A5["v4"] = (A5["x"][5] - A5["x"][3]) / 100 / (2 * A5["tau"])
POINTS["a5"] = A5


def a5(cor=False):
    e = A5["ech_pos"]
    s = tiret(-0.3, 0, A5["x"][-1] / e + 0.4, 0, "otMuted!60")
    for i, x in enumerate(A5["x"]):
        s += point(x / e, 0) + noeud(x / e, 0.1, f"$M_{i}$", "leg", "south")
    s += f"\\draw[otInk,line width=0.8pt] (0,-0.55) -- (1,-0.55);\n\\draw[otInk,line width=0.6pt] (0,-0.47) -- (0,-0.63) (1,-0.47) -- (1,-0.63);\n"
    s += noeud(0.5, -0.65, "$10$ cm", "leg", "north")
    if cor:
        for i, v in ((2, A5["v2"]), (4, A5["v4"])):
            x = A5["x"][i] / e
            s += fl(x, 0, x + v / A5["ech_v"], 0, VD, "vecf")
            s += noeud(x + v / A5["ech_v"] / 2, -0.08, f"$\\vec v_{i}$", LV, "north")
        s += noeud(1.5, -0.65, r"vitesses : 1 cm pour $0{,}8\ \mathrm{m\cdot s^{-1}}$", "legG", "north west")
        c = A5["ech_c"]
        s += noeud(-0.3, -1.3, r"construction de $\Delta \vec v_3$ (1 cm pour $0{,}2\ \mathrm{m\cdot s^{-1}}$) :", "legG", "north west")
        s += lignes_vecteurs([(0, A5["v2"] / c, NV, r"$\vec v_2$", "legN"), (0, A5["v4"] / c, NV, r"$\vec v_4$", "legN"),
                              (A5["v2"] / c, A5["v4"] / c, VD, r"$\Delta \vec v_3$", LV)], x0=1.0, y0=-2.05)
        s += notes(-0.3, -3.2, [(r"$v_2 = 0{,}48$ ; $v_4 = 0{,}32\ \mathrm{m\cdot s^{-1}}$ ; $\Delta \vec v_3$ vers l’arrière", LV),
                                (r"$\dfrac{\Delta v}{\Delta t} = \dfrac{0{,}16}{0{,}50} = 0{,}32\ \mathrm{m\cdot s^{-2}}$", LV)], pas=0.55)
    return s


FIGURES["a5_enonce"] = fig(a5())
FIGURES["a5_corrige"] = fig(a5(cor=True))


# ====================================================================== quiz 2 : forces et variation de vitesse
B1 = {"L": 1.2}
POINTS["b1"] = B1


def b1():
    s = "\\filldraw[fill=cyan!25,draw=otNavy!70,line width=0.6pt] (0,0) circle (0.22);\n"
    s += fl(0, 0, 0, -B1["L"], NV) + fl(0, 0, 0, B1["L"], OR)
    s += point(0, 0, "otInk", 0.04)
    s += noeud(0.12, -B1["L"] + 0.25, r"$\vec P$", "legN", "west")
    s += noeud(0.12, B1["L"] - 0.25, r"$\vec F_{\text{air}}$", "legO", "west")
    s += notes(1.2, 0.95, [("vitesse constante :", "legG"), (r"$\Delta \vec v = \vec 0$", "legG"),
                           (r"$\vec P + \vec F_{\text{air}} = \vec 0$", LV), ("même valeur,", LV), ("sens opposés", LV)], pas=0.45)
    return s


FIGURES["b1_corrige"] = fig(b1())


def b2():
    s = fl(0, 0, 0, 1.0, NV, "vecf") + noeud(0, -0.06, r"$\vec v_{\text{avant}}$", "legN", "north")
    s += fl(0.9, 0, 0.9, -1.0, NV, "vecf") + noeud(0.9, 0.06, r"$\vec v_{\text{après}}$", "legN", "south")
    s += fl(1.9, 1.0, 1.9, -1.0, VD, "vecf") + noeud(1.97, 0.3, r"$\Delta \vec v$", LV, "west")
    s += tiret(0, 1.0, 1.9, 1.0) + tiret(0.9, -1.0, 1.9, -1.0)
    s += "\\shade[ball color=otOrange!60] (3.9,0.6) circle (0.16);\n"
    s += fl(3.9, 0.6, 3.9, -0.4, NV) + noeud(3.98, -0.15, r"$\vec P$", "legN", "west")
    s += noeud(3.9, 0.82, r"sommet : $\vec v = \vec 0$", "legG", "south")
    s += notes(-0.5, -1.5, [(r"$\Delta \vec v$ vers le bas, non nul", LV), ("le poids agit toujours, même au sommet", LV)], pas=0.48)
    return s


FIGURES["b2_corrige"] = fig(b2())

FIGURES["b3_corrige"] = fig(pile([(r"$\Delta v = 6{,}0\ \mathrm{m\cdot s^{-1}}$ en $\Delta t = 1{,}5$ s", False),
                                  (r"$\dfrac{\Delta v}{\Delta t} = \dfrac{6{,}0}{1{,}5} = 4{,}0\ \mathrm{m\cdot s^{-2}}$", False, 0.95),
                                  (r"$\sum F = 75 \times 4{,}0 = 300$ N", True)], 5.0,
                                 lignes=[(r"vers l’avant, dans le sens de $\Delta \vec v$", LV)]))

FIGURES["b4_corrige"] = fig(pile([("1. système : le skieur ;\\\\référentiel terrestre", False, 0.95),
                                  ("2. inventaire : poids, neige,\\\\perche, frottements", False, 0.95),
                                  (r"3. vecteurs et somme $\sum \vec F$", False),
                                  (r"4. comparer $\sum \vec F$ et $\Delta \vec v$", True)], 5.0))

B5 = {"m": 1100.0, "v": 10.0, "R": 20.0, "dt": 0.50, "ech_c": 2.5, "ech_r": 10.0, "ech_v": 5.0}
B5["th"] = B5["v"] / B5["R"] * B5["dt"]
B5["dv"] = 2 * B5["v"] * sin(B5["th"] / 2)
POINTS["b5"] = B5


def b5_enonce():
    R = B5["R"] / B5["ech_r"]
    s = "\\fill[otInk!12] (0,0) circle (1.3);\n"
    s += f"\\draw[otNavy!60,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle ({f(R)});\n"
    s += point(0, 0) + noeud(0, -0.08, "$O$", "leg", "north")
    L = B5["v"] / B5["ech_v"]
    s += point(0, R) + fl(0, R, -L, R, NV, "vecf")
    s += noeud(-L / 2, R + 0.06, r"$\vec v$", "legN", "south") + noeud(0.08, R + 0.05, "$M$", "leg", "south west")
    s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(R * cos(radians(-20)))},{f(R * sin(radians(-20)))}) arc[start angle=-20,end angle=20,radius={f(R)}];\n"
    s += noeud(R + 0.12, 0, "sens du\\\\mouvement", "legG", "west")
    s += notes(-2.2, -2.3, [(r"rond-point de rayon $20$ m ; $v = 10\ \mathrm{m\cdot s^{-1}}$", "legG"),
                            (r"vitesses : 1 cm pour $5\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.45)
    return s


FIGURES["b5_enonce"] = fig(b5_enonce())


def b5_corrige():
    c = B5["ech_c"]
    L = B5["v"] / c
    ox, oy = 4.4, 0.0
    a1 = radians(180) - B5["th"] / 2
    a3 = radians(180) + B5["th"] / 2
    t1 = (ox + L * cos(a1), oy + L * sin(a1))
    t3 = (ox + L * cos(a3), oy + L * sin(a3))
    s = point(ox, oy) + fl(ox, oy, *t1, NV, "vecf") + fl(ox, oy, *t3, NV, "vecf")
    s += fl(*t1, *t3, VD, "vecf")
    s += noeud(ox - L / 2, oy + 0.32, r"$\vec v$", "legN", "south") + noeud(ox - L / 2, oy - 0.32, r"$\vec v\,'$", "legN", "north")
    s += noeud(t1[0] - 0.1, (t1[1] + t3[1]) / 2, r"$\Delta \vec v$", LV, "east")
    B5["t"] = (t1, t3)
    # croquis : Δv au point M, dirigé vers le centre
    cx, cy, r = 2.2, 2.6, 1.6
    s += f"\\draw[otNavy!60,line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(cx)},{f(cy)}) circle ({f(r)});\n"
    s += point(cx, cy) + noeud(cx + 0.08, cy, "$O$", "leg", "west")
    s += point(cx, cy + r) + noeud(cx - 0.08, cy + r + 0.05, "$M$", "leg", "south east")
    s += fl(cx, cy + r, cx, cy + r - B5["dv"] / c, VD, "vecf") + noeud(cx + 0.08, cy + r - 0.5, r"$\Delta \vec v$", LV, "west")
    s += notes(-0.1, -1.0, [(r"$\Delta v = 2{,}5\ \mathrm{m\cdot s^{-1}}$, vers le centre $O$", LV),
                            (r"$\sum F = 1\,100 \times \dfrac{2{,}5}{0{,}50} = 5{,}5 \times 10^{3}$ N", LV),
                            (r"échelle : 1 cm pour $2{,}5\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.78)
    return s


FIGURES["b5_corrige"] = fig(b5_corrige())


# ====================================================================== quiz 3 : masse, inertie et simulation
C1 = {"F": 40.0, "dt": 0.40, "m": (8.0, 32.0), "ech": 1.0}
C1["dv"] = [C1["F"] * C1["dt"] / m for m in C1["m"]]
POINTS["c1"] = C1


def c1():
    s = noeud(0, 0, "vide, $8{,}0$ kg", "legN", "east") + fl(0.1, 0, 0.1 + C1["dv"][0] / C1["ech"], 0, NV, "vecf")
    s += noeud(0.15 + C1["dv"][0] / C1["ech"], 0, r"$2{,}0\ \mathrm{m\cdot s^{-1}}$", "legN", "west")
    s += noeud(0, -0.6, "chargée, $32$ kg", LV, "east") + fl(0.1, -0.6, 0.1 + C1["dv"][1] / C1["ech"], -0.6, VD, "vecf")
    s += noeud(0.15 + C1["dv"][1] / C1["ech"], -0.6, r"$0{,}50\ \mathrm{m\cdot s^{-1}}$", LV, "west")
    s += notes(-2.6, -1.1, [(r"$\Delta v = \dfrac{F \times \Delta t}{m}$ : masse $\times 4$, $\Delta v \div 4$", LV),
                            (r"flèches : $\Delta v$ à l’échelle 1 cm pour $1\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.88)
    return s


FIGURES["c1_corrige"] = fig(c1())


def chute(h, dt):
    v, z, t = 0.0, h, 0.0
    pts = [(t, z)]
    while z > 0:
        v = v - G0 * dt
        z = z + v * dt
        t = t + dt
        pts.append((round(t, 4), z))
    return pts


C2 = {"h": 30.0, "dts": (0.5, 0.1)}
C2["sim"] = {dt: chute(C2["h"], dt) for dt in C2["dts"]}
POINTS["c2"] = C2


def c2():
    c = f"\\addplot[{NV},line width=1.0pt,domain=0:2.47,samples=60] {{30-4.9*x^2}};\n"
    for dt, coul, mk in ((0.5, OR, "square*"), (0.1, VD, "*")):
        pts = " ".join(f"({t:.2f},{z:.3f})" for t, z in C2["sim"][dt] if z >= -1)
        c += f"\\addplot[only marks,mark={mk},mark size={1.9 if dt == 0.5 else 1.2}pt,{coul}] coordinates {{{pts}}};\n"
    return courbe(c, 0, 2.7, -2, 32, "0,0.5,1,1.5,2,2.5", "0,10,20,30", "$t$ (s)", "$z$ (m)",
                  "$0$,$0{,}5$,$1$,$1{,}5$,$2$,$2{,}5$", None,
                  apres=notes(-0.3, -1.05, [("courbe bleue : chute exacte de $30$ m", "legN"),
                                            (r"carrés orange : pas $\Delta t = 0{,}5$ s, loin de la courbe", "legO"),
                                            (r"points verts : pas $\Delta t = 0{,}1$ s, bien plus proches", LV)], pas=0.45))


FIGURES["c2_corrige"] = c2()

C3 = {"m": 120.0, "v0": 2.0, "F": 60.0, "dt": 3.0, "ech": 1.0}
C3["dv"] = C3["F"] / C3["m"] * C3["dt"]
POINTS["c3"] = C3


def c3():
    e = C3["ech"]
    a, b = C3["v0"] / e, (C3["v0"] + C3["dv"]) / e
    s = fl(0, 0.5, a, 0.5, NV, "vecf") + noeud(a / 2, 0.56, r"$v_0 = 2{,}0$", "legN", "south")
    s += fl(a, 0.5, b, 0.5, OR, "vecf") + noeud((a + b) / 2, 0.56, r"$\Delta v = 1{,}5$", "legO", "south")
    s += fl(0, 0, b, 0, VD, "vecf") + noeud(b / 2, -0.06, r"$v = 3{,}5\ \mathrm{m\cdot s^{-1}}$", LV, "north")
    s += notes(-0.2, -0.65, [(r"$\Delta v = \dfrac{\sum F}{m}\,\Delta t = \dfrac{60}{120} \times 3{,}0 = 1{,}5\ \mathrm{m\cdot s^{-1}}$", "legG"),
                             (r"échelle : 1 cm pour $1\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.92)
    return s


FIGURES["c3_corrige"] = fig(c3())


def c4():
    w, h, e = 6.0, 0.95, 0.32
    items = [(r"\texttt{v, z, t = 8.0, 1.5, 0.0}", "départ : vitesse, hauteur, instant"),
             (r"\texttt{while z > 0:}", "répéter jusqu’au sol"),
             (r"\texttt{v = v - g * dt}", "le poids fait varier la vitesse"),
             (r"\texttt{z = z + v * dt}", "la vitesse fait varier la hauteur")]
    s, y, cy = "", 0.0, []
    for i, (code, role) in enumerate(items):
        yc = y - h / 2
        cy.append(yc)
        s += (f"\\filldraw[fill=white,draw=otNavy!60,line width=0.6pt,rounded corners=2pt] ({f(-w / 2)},{f(yc - h / 2)}) "
              f"rectangle ({f(w / 2)},{f(yc + h / 2)});\n")
        s += noeud(0, yc + 0.2, code, "code") + noeud(0, yc - 0.2, role, LV)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - e)});\n"
            y -= e
    xb = w / 2 + 0.35
    s += (f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(w / 2)},{f(cy[3])}) -- ({f(xb)},{f(cy[3])}) -- ({f(xb)},{f(cy[1])}) "
          f"-- ({f(w / 2)},{f(cy[1])});\n")
    s += noeud(xb + 0.05, (cy[1] + cy[3]) / 2, "boucle", "legG", "west")
    s += notes(-w / 2, y - 0.15, [(r"durée affichée : environ $1{,}8$ s", "legG")])
    return s


FIGURES["c4_corrige"] = fig(c4())


def palet(dt, m=0.50, f_=2.0, v0=3.0):
    v, t = v0, 0.0
    pts = [(t, v)]
    while v > 0:
        v = v - f_ / m * dt
        t = t + dt
        pts.append((t, v))
    return pts


C5 = {"sim": palet(0.1), "arret": 3.0 / (2.0 / 0.50)}
POINTS["c5"] = C5


def c5():
    c = f"\\addplot[{NV},line width=1.0pt,domain=0:0.75] {{3-4*x}};\n"
    pts = " ".join(f"({t:.2f},{v:.3f})" for t, v in C5["sim"])
    c += f"\\addplot[only marks,mark=*,mark size=1.6pt,{OR}] coordinates {{{pts}}};\n"
    c += f"\\addplot[only marks,mark=*,mark size=2.4pt,{VD}] coordinates {{(0.75,0)}};\n"
    return courbe(c, 0, 0.9, -0.6, 3.2, "0,0.2,0.4,0.6,0.8", "0,1,2,3", "$t$ (s)", "$v$ ($\\mathrm{m\\cdot s^{-1}}$)",
                  "$0$,$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$", None,
                  apres=notes(-0.3, -1.05, [("droite bleue : $v = 3{,}0 - 4{,}0\\,t$", "legN"),
                                            ("points orange : simulation, $-0{,}40\\ \\mathrm{m\\cdot s^{-1}}$ par pas,", "legO"),
                                            ("le dernier à $-0{,}2$ (pas trop grand)", "legO"),
                                            ("point vert : arrêt réel à $0{,}75$ s", LV)], pas=0.45))


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : un avion au décollage
EX = {"tau": 2.0, "v0": 20.0, "a": 2.0, "m": 7.0e4, "Fp": 1.6e5, "ech": 75.0}
EX["x"] = [EX["v0"] * (EX["tau"] * i) + EX["a"] / 2 * (EX["tau"] * i) ** 2 for i in range(7)]
EX["v"] = {i: (EX["x"][i + 1] - EX["x"][i - 1]) / (2 * EX["tau"]) for i in range(1, 6)}
POINTS["ex"] = EX


def piste(ech, idx=range(7), y=0.0):
    s = f"\\fill[otInk!10] (-0.3,{f(y - 0.22)}) rectangle ({f(EX['x'][-1] / ech + 0.4)},{f(y + 0.22)});\n"
    s += tiret(-0.3, y, EX["x"][-1] / ech + 0.4, y, "white", 1.0)
    for i in idx:
        x = EX["x"][i] / ech
        s += point(x, y) + noeud(x, y + 0.27, f"$M_{i}$", "leg", "south")
    return s


def ex_enonce():
    e = EX["ech"]
    s = piste(e)
    for d in (0, 100, 200, 300):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(d / e)},-0.3) -- ({f(d / e)},-0.4);\n" + noeud(d / e, -0.42, f"${d}$", "legG", "north")
    s += noeud(400 / e - 0.1, -0.42, "$x$ (m)", "legG", "north west")
    s += f"\\draw[otMuted,line width=0.7pt,{FLECHE}] (3.3,1.0) -- (4.6,1.0);\n" + noeud(3.25, 1.0, "sens du mouvement", "legG", "east")
    return s


FIGURES["ex_enonce"] = fig(ex_enonce())


def x1():
    e, ev = POINTS["x1"]["e"], POINTS["x1"]["ev"]
    s = tiret(1.0, 0, 5.7, 0, "otMuted!60")
    for i in (1, 2, 3):
        x = EX["x"][i] / e
        s += point(x, 0) + noeud(x, -0.08, f"$M_{i}$", "leg", "north")
    x2 = EX["x"][2] / e
    s += fl(x2, 0, x2 + EX["v"][2] / ev, 0, VD)
    s += noeud(x2 + EX["v"][2] / ev / 2, 0.08, r"$\vec v_2$", LV, "south")
    s += cote_h(EX["x"][1] / e, EX["x"][3] / e, -0.75, r"$M_1M_3 = 156 - 44 = 112$ m")
    s += notes(0.6, -1.3, [(r"$v_2 = \dfrac{112}{2 \times 2{,}0} = 28\ \mathrm{m\cdot s^{-1}}$", LV)])
    s += notes(0.6, -2.15, [(r"positions : 1 cm pour 30 m", "legG"),
                            (r"vitesses : 1 cm pour $20\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.45)
    return s


POINTS["x1"] = {"e": 30.0, "ev": 20.0}
FIGURES["x1_corrige"] = fig(x1())


def x2():
    ev = 10.0
    s = ""
    for k, i in enumerate(range(1, 6)):
        y = -0.45 * k
        v = EX["v"][i]
        s += fl(0, y, v / ev, y, VD, "vecf")
        s += noeud(-0.08, y, f"$\\vec v_{i}$", LV, "east")
        s += noeud(v / ev + 0.08, y, f"${v:.0f}\\ \\mathrm{{m\\cdot s^{{-1}}}}$", "legG", "west")
    s += notes(-0.7, -2.2, [("même direction, même sens,", LV), (r"valeur : $+4{,}0\ \mathrm{m\cdot s^{-1}}$ toutes les $2{,}0$ s", LV),
                            (r"échelle : 1 cm pour $10\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.45)
    return s


FIGURES["x2_corrige"] = fig(x2())

FIGURES["x3_corrige"] = fig(pile([(r"$M_3M_5 = x_5 - x_3 = 300 - 156 = 144$ m", False),
                                  (r"durée : $2\tau = 4{,}0$ s", False),
                                  (r"$v_4 = \dfrac{144}{4{,}0} = 36\ \mathrm{m\cdot s^{-1}}$", True, 0.95)], 5.4))


def x4():
    ev = 10.0
    a, b = EX["v"][2] / ev, EX["v"][4] / ev
    s = lignes_vecteurs([(0, a, NV, r"$\vec v_2$", "legN"), (0, b, NV, r"$\vec v_4$", "legN"), (a, b, VD, r"$\Delta \vec v_3$", LV)],
                        x0=1.0, y0=0.0, pas=0.5)
    s = s.replace(f"anchor=east] at ({f(1.0 + a - 0.08)},{f(-1.0)})", f"anchor=east] at ({f(1.0 - 0.08)},{f(-1.0)})")
    s += tiret(1.0 + a, 0.0, 1.0 + a, -1.0) + tiret(1.0 + b, -0.5, 1.0 + b, -1.0)
    s += notes(-0.2, -1.4, [(r"$\Delta v_3 = 36 - 28 = 8{,}0\ \mathrm{m\cdot s^{-1}}$, vers l’avant", LV),
                            (r"échelle : 1 cm pour $10\ \mathrm{m\cdot s^{-1}}$", "legG")], pas=0.48)
    return s


FIGURES["x4_corrige"] = fig(x4())

FIGURES["x5_corrige"] = fig(pile([(r"$\dfrac{\Delta v}{\Delta t} = \dfrac{8{,}0}{4{,}0} = 2{,}0\ \mathrm{m\cdot s^{-2}}$", False, 0.95),
                                  (r"$\sum F = m\,\dfrac{\Delta v}{\Delta t} = 7{,}0 \times 10^{4} \times 2{,}0$", False, 0.95),
                                  (r"$\sum F = 1{,}4 \times 10^{5}$ N, vers l’avant", True)], 5.4))

X6 = {"ech": 0.4e5, "Fp": 1.6e5}
X6["f"] = X6["Fp"] - EX["m"] * EX["a"]
POINTS["x6"] = X6


def x6():
    e = X6["ech"]
    gx = 0.9
    s = point(gx, 0) + noeud(gx, -0.08, "$G$", "leg", "north")
    s += fl(gx, 0, gx + X6["Fp"] / e, 0, OR) + noeud(gx + X6["Fp"] / e / 2 + 0.3, 0.08, r"$\vec F_p$ (poussée)", "legO", "south")
    s += fl(gx, 0, gx - X6["f"] / e, 0, "red!70!black") + noeud(gx - X6["f"] / e - 0.05, 0.08, r"$\vec f$", "legR", "south east")
    S = X6["Fp"] - X6["f"]
    s += point(gx, -0.8, VD) + fl(gx, -0.8, gx + S / e, -0.8, VD) + noeud(gx + S / e / 2, -0.72, r"$\sum \vec F$", LV, "south")
    s += notes(-0.3, -1.3, [(r"$f = F_p - \sum F = 1{,}6 \times 10^{5} - 1{,}4 \times 10^{5} = 2{,}0 \times 10^{4}$ N", LV),
                            ("poids et réaction, verticaux, se compensent", "legG"),
                            (r"échelle : 1 cm pour $0{,}4 \times 10^{5}$ N", "legG")], pas=0.48)
    return s


FIGURES["x6_corrige"] = fig(x6())


def x7():
    c = f"\\addplot[{VD},line width=1.0pt,domain=0:27] {{20+2*x}};\n"
    pts = " ".join(f"({EX['tau'] * i:g},{EX['v'][i]:g})" for i in range(1, 6))
    c += f"\\addplot[only marks,mark=*,mark size=1.8pt,{NV}] coordinates {{{pts}}};\n"
    c += f"\\draw[{VD},line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:27,0) -- (axis cs:27,74) -- (axis cs:0,74);\n"
    c += f"\\addplot[only marks,mark=*,mark size=2.4pt,{VD}] coordinates {{(27,74)}};\n"
    return courbe(c, 0, 31, 0, 85, "0,5,...,25", "0,20,40,60,80", "$t$ (s)", "$v$ ($\\mathrm{m\\cdot s^{-1}}$)",
                  apres=notes(-0.3, -1.05, [(r"points bleus : vitesses mesurées $v_1$ à $v_5$", "legN"),
                                            (r"droite verte : $v = 20 + 2{,}0\,t$", LV),
                                            (r"$+2{,}0\ \mathrm{m\cdot s^{-1}}$ par seconde : $\dfrac{74 - 20}{2{,}0} = 27$ s", LV)],
                              pas=0.5))


FIGURES["x7_corrige"] = x7()

X8 = {"ex": 0.2, "ey": 0.04, "n": 27}
X8["sim"] = sum(20 + 2 * k for k in range(1, 28))
X8["exact"] = 20 * 27 + 27 ** 2
POINTS["x8"] = X8


def x8():
    ex, ey = X8["ex"], X8["ey"]
    s = ""
    for k in range(1, X8["n"] + 1):
        s += (f"\\filldraw[fill=otOrange!25,draw=otOrange!70!black,line width=0.3pt] ({f((k - 1) * ex)},0) rectangle "
              f"({f(k * ex)},{f((20 + 2 * k) * ey)});\n")
    s += f"\\draw[{NV},line width=1.0pt] (0,{f(20 * ey)}) -- ({f(27 * ex)},{f(74 * ey)});\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{FLECHE}] (0,0) -- ({f(29.5 * ex)},0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{FLECHE}] (0,0) -- (0,{f(85 * ey)});\n"
    for t in (0, 10, 20, 27):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(t * ex)},0) -- ({f(t * ex)},-0.08);\n" + noeud(t * ex, -0.1, f"${t}$", "legG", "north")
    for v in (20, 40, 60, 80):
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{f(v * ey)}) -- (-0.08,{f(v * ey)});\n" + noeud(-0.1, v * ey, f"${v}$", "legG", "east")
    s += noeud(29.5 * ex, -0.1, "$t$ (s)", "legG", "north west")
    s += noeud(-0.1, 85 * ey, r"$v$ ($\mathrm{m\cdot s^{-1}}$)", "legG", "south west")
    s += notes(-0.9, -0.65, [("rectangles : vitesse de fin de pas,", "legO"), (r"aire $= 1\,296$ m (simulation)", "legO"),
                             (r"sous la droite : $1\,269$ m (exact)", "legN"),
                             (r"écart : $27$ triangles de $1$ m ; $dt$ plus petit le réduit", LV)], pas=0.45)
    return s


FIGURES["x8_corrige"] = fig(x8())
