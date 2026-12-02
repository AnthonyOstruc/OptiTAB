# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), band(),
bandes(), grille_bandes(), droite_frac() du chapitre). Les fractions dessinées sont recalculées ici en fractions
exactes (TRX) et recontrôlées dans verif_transition_293.py."""
from fractions import Fraction as _Fr

TRX = {}


def _carte(L, x, y, txt, w=1.2, h=.95, fond="otSky", bord="otNavy", tc="otNavy"):
    L.append(rf"\filldraw[fill={fond},draw={bord},line width=.8pt,rounded corners=3pt] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});")
    L.append(node(f"{x + w / 2:.3f}", f"{y + h / 2:.3f}", txt, tc))


# ====================================================================== COURS
def cours_parts():
    L = []
    for y, k, n, t in [(0, 3, 8, r"$\dfrac38$"), (-.9, 5, 8, r"$\dfrac58$"), (-3.05, 1, 3, r"$\dfrac13$"), (-3.95, 1, 6, r"$\dfrac16$")]:
        band(L, n, k, y, width=4.8)
        L.append(node(5.05, f"{y + .27:.2f}", t, "otNavy", "west"))
    L.append(node(0, -1.42, r"même dénominateur : $\dfrac38<\dfrac58$", "otGreenDark", "north west"))
    L.append(node(0, -4.47, r"même numérateur : $\dfrac16<\dfrac13$ (parts plus petites)", "otGreenDark", "north west"))
    TRX["cours_parts"] = (_Fr(3, 8) < _Fr(5, 8), _Fr(1, 6) < _Fr(1, 3))
    return tikz(L)


def cours_vie():
    L, r = [], 1.1
    for i in range(8):
        a0, a1 = 90 - 45 * i, 90 - 45 * (i + 1)
        if i < 3:
            L.append(rf"\fill[otOrange!30] (0,0) -- ({a0}:{r}) arc ({a0}:{a1}:{r}) -- cycle;")
        L.append(rf"\draw[otNavy,line width=.6pt] (0,0)--({a0}:{r});")
    L.append(rf"\draw[otNavy,line width=.8pt] (0,0) circle ({r});")
    L.append(node(0, -1.3, r"$\dfrac38$ de la pizza", "otInk", "north"))
    c, x0, y0 = .55, 2.6, .8
    for k in range(12):
        i, j = k % 4, k // 4
        fond = "otNavy!25" if k < 5 else "white"
        L.append(rf"\filldraw[fill={fond},draw=otNavy,line width=.6pt] ({x0 + i * c:.2f},{y0 - j * c:.2f}) rectangle ({x0 + (i + 1) * c:.2f},{y0 - (j + 1) * c:.2f});")
    L.append(node(f"{x0 + 2 * c:.2f}", -1.3, r"$\dfrac{5}{12}$ de la tablette", "otInk", "north"))
    TRX["cours_vie"] = (3, 8, 5, 12)
    return tikz(L)


for _nom in ("cours_parts", "cours_vie"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr3893_enonce():
    L = []
    noms = {6: "sixièmes", 12: "douzièmes", 8: "huitièmes", 15: "quinzièmes"}
    for j, n in enumerate((6, 12, 8, 15)):
        y = -j * .85
        band(L, n, 0, y, width=4.8)
        L.append(node(5.05, f"{y + .27:.2f}", rf"une unité : ${n}$ {noms[n]}", "otInk", "west"))
    TRX["3893_enonce"] = (6, 12, 8, 15)
    return tikz(L)


def tr3895_enonce():
    L, u = [], 1.4
    L.append(rf"\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({5 * u + .4:.2f},0);")
    for k in range(6):
        L.append(rf"\draw[otNavy,line width=.65pt] ({k * u:.2f},-.13)--({k * u:.2f},.13);")
        L.append(node(f"{k * u:.2f}", -.32, f"${k}$", "otInk", "north"))
    for i, t in enumerate([r"$\dfrac{23}{8}$", r"$\dfrac{119}{30}$", r"$\dfrac{61}{60}$"]):
        _carte(L, .5 + i * 2.3, .7, t, w=1.3)
    L.append(node(3.5, 2.0, r"entre quels entiers consécutifs ?", "otNavy", "south"))
    TRX["3895_enonce"] = 5
    return tikz(L)


for _nom in ("tr3893_enonce", "tr3895_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3889_q2_corrige():
    TRX["3889_q2"] = divmod(5, 4)
    return bandes(4, 5, True, r"$\dfrac54=1+\dfrac14$")


def tr3893_q1_corrige():
    L, yb = grille_bandes(6, 29, w=3.6)
    L.append(r"\draw[otGreenDark,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (3.8,.45)--(3.8,-2.4);")
    L.append(node(4.05, -.98, r"$4$ unités : $24$ sixièmes", "otGreenDark", "west"))
    L.append(node(4.05, -2.98, r"$5$ sixièmes restants", "otGreenDark", "west"))
    L.append(node(1.8, f"{yb - .35:.2f}", r"$\dfrac{29}{6}=4+\dfrac56$", "otGreenDark", "north"))
    TRX["3893_q1"] = (divmod(29, 6), divmod(59, 12))
    return tikz(L)


def tr3893_q3_corrige():
    L, yb = grille_bandes(6, 18, w=3.6)
    L.append(node(3.9, -.58, r"$\dfrac{18}{6}=3$ : trois unités pleines", "otGreenDark", "west"))
    L.append(node(0, f"{yb - .3:.2f}", r"$2+\dfrac66$ : la troisième unité est pleine, on la compte", "otOrange!85!black", "north west"))
    TRX["3893_q3"] = (_Fr(18, 6), 2 + _Fr(6, 6))
    return tikz(L)


def tr3895_q1_corrige():
    L = droite_frac(2, 3, 8, 6.0, [(7, r"$\dfrac{23}{8}$", "otGreenDark")])
    L.append(node(3.0, -1.0, r"$2=\dfrac{16}{8}$ et $3=\dfrac{24}{8}$ ; $16<23<24$", "otOrange!85!black", "north"))
    L.append(node(3.0, -1.95, r"$2<\dfrac{23}{8}<3$", "otGreenDark", "north"))
    TRX["3895_q1"] = (2 < _Fr(23, 8) < 3, 2 * 8, 3 * 8)
    return tikz(L)


def tr3895_q3_corrige():
    L = droite_frac(2, 4, 12, 7.2, [(12, r"$\dfrac{36}{12}$", "otGreenDark")])
    L.append(node(3.6, -1.0, r"$36=3\times12$ : la fraction est l'entier $3$", "otGreenDark", "north"))
    L.append(node(3.6, -1.65, r"$3\leq\dfrac{36}{12}<4$", "otGreenDark", "north"))
    TRX["3895_q3"] = _Fr(36, 12)
    return tikz(L)


def tr3903_q1_corrige():
    w = 6.4
    L = droite_frac(2, 3, 8, w, [])
    L.append(rf"\draw[otGreenDark,line width=.6pt,decorate,decoration={{brace,amplitude=4pt}}] (0,.22)--({w / 8:.2f},.22);")
    L.append(node(f"{w / 16:.2f}", .42, r"$\dfrac18$ km", "otGreenDark", "south"))
    L.append(node(3.2, -1.0, r"$1$ km partagé en $8$ intervalles égaux", "otGreenDark", "north"))
    TRX["3903_q1"] = _Fr(3 - 2, 8)
    return tikz(L)


for _nom in ("tr3889_q2_corrige", "tr3893_q1_corrige", "tr3893_q3_corrige", "tr3895_q1_corrige", "tr3895_q3_corrige",
             "tr3903_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
