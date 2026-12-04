# -*- coding: utf-8 -*-
r"""Figures du quiz « Mesure et incertitudes » (physique-chimie Seconde, notion 573).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : nuages de points sur un axe gradué, histogrammes à classes
de même largeur, résultats « valeur ± u » avec barre, référence en tirets rouges. Toutes les séries sont définies une
seule fois ici et relues par verif_quiz.py. Énoncés sans vert et sans réponse ; corrigés complétés en vert ; titres
d'axe sous l'axe (largeur ≤ 6,5 cm) ; aucun texte posé sur un trait ni dans une zone quadrillée.
"""
import importlib.util
import statistics as st
from math import sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig573_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr = _cours.fr

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  moyV/.style={otGreenDark,line width=1.3pt},
  coteV/.style={otGreenDark,line width=0.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteG/.style={otInk!45,line width=0.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}},
  flecheV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.4mm]}},
  fl/.style={otInk!70,line width=0.9pt,-{Stealth[length=2.3mm]}},
  cadre/.style={draw=otInk!60,fill=otInk!5,rounded corners=2pt,inner sep=4pt,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=center},
  cadreV/.style={cadre,draw=otGreenDark,fill=otGreenDark!10,text=otGreenDark},
  refR/.style={red!65!black,line width=1pt,dash pattern=on 3pt off 2pt},
  code/.style={font=\ttfamily\fontsize{8.5}{10}\selectfont,text=otNavy,inner sep=1pt},
  chif/.style={font=\otRegular\fontsize{11}{13}\selectfont,text=otInk,inner sep=0pt},
  chifV/.style={chif,text=otGreenDark},
}
"""
FIGURES = {}

# ====================================================================== séries (source unique, relues par verif_quiz.py)
DUREES = [15.65, 15.35, 15.86, 15.49, 15.74, 15.60, 15.29, 15.79, 15.54, 15.59]     # épreuve : dix oscillations (s)
T_FAB = 1.55                                                                       # épreuve : période annoncée (s)
TABLE = [160.2, 159.8, 160.0, 160.3, 159.9]                                        # a1 (cm)
MAIN60 = [8.32, 8.47, 8.25, 8.58, 8.39, 8.51, 8.29, 8.44, 8.36, 8.49]              # a2 : à la main (s)
CELL60 = [8.40, 8.41, 8.40, 8.39, 8.40, 8.41, 8.40, 8.40, 8.39, 8.41]              # a2 : cellules (s)
BOUCHON = [12.6, 12.9, 12.7, 12.8, 12.5]                                           # a3 (g)
PORTE = [203.2, 203.4, 203.6, 203.7, 203.8, 203.8, 203.9, 203.9, 204.0, 204.0, 204.1, 204.1, 204.2,
         204.2, 204.3, 204.4, 204.4, 204.5, 204.6, 204.7, 204.8, 204.9, 205.0, 205.2, 205.4]   # a5 (cm)
REBOND = [62.4, 61.8, 62.9, 62.1, 62.7, 61.9, 62.5, 62.1]                          # c5 (cm)


def stats(v):
    m = st.mean(v)
    s = st.stdev(v)
    return m, s, s / sqrt(len(v))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def lab(x, y, t, style="leg", anchor="center"):
    return f"\\node[{style},anchor={anchor}] at ({x:.3f},{y:.3f}) {{{t}}};\n"


def notes(x, y, lignes, dy=0.42):
    """lignes : liste de (texte, style) posées l'une sous l'autre (ancre nord-ouest)."""
    s = ""
    for i, (t, sty) in enumerate(lignes):
        s += lab(x, y - dy * i, t, sty, "north west")
    return s


# ====================================================================== axe gradué et nuage de points
def axe(vmin, vmax, pas, nd, larg, titre, y=0.0):
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = f"\\draw[otInk!70,line width=0.6pt] (0,{y:.3f}) -- ({larg:.3f},{y:.3f});\n"
    v = vmin
    while v <= vmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},{y:.3f}) -- ({X(v):.3f},{y - 0.08:.3f});\n"
        s += lab(X(v), y - 0.1, f"${fr(v, nd)}$", "leg", "north")
        v += pas
    s += lab(larg + 0.1, y - 0.52, titre, "legG", "north east")
    return s


def nuage(vals, X, y, r=0.065, dmin=0.16, dy=0.16, couleur="otNavy", vert=()):
    """Points posés sur l'axe ; un point trop proche d'un autre au même niveau monte d'un cran.
    vert : valeurs dont le point est tracé en vert. Renvoie (code, hauteur du plus haut point)."""
    places = []
    s = ""
    for v in sorted(vals):
        niv = 0
        while any(n == niv and abs(X(v) - xx) < dmin for xx, n in places):
            niv += 1
        places.append((X(v), niv))
        col = "otGreenDark" if any(abs(v - w) < 1e-9 for w in vert) else couleur
        s += f"\\fill[{col}] ({X(v):.3f},{y + 0.12 + dy * niv:.3f}) circle ({r});\n"
    return s, y + 0.12 + dy * max(n for _, n in places) + r


def bande(X, a, b, y0, y1, teinte):
    return f"\\fill[otGreenDark!{teinte}] ({X(a):.3f},{y0:.3f}) rectangle ({X(b):.3f},{y1:.3f});\n"


def pastille(x, y, teinte):
    return f"\\fill[otGreenDark!{teinte}] ({x:.3f},{y - 0.12:.3f}) rectangle ({x + 0.3:.3f},{y + 0.12:.3f});\n"


def resultat(X, x, u, y, couleur="otNavy"):
    return (f"\\draw[{couleur},line width=1.2pt] ({X(x - u):.3f},{y:.3f}) -- ({X(x + u):.3f},{y:.3f});\n"
            f"\\draw[{couleur},line width=1.2pt] ({X(x - u):.3f},{y - 0.1:.3f}) -- ({X(x - u):.3f},{y + 0.1:.3f}) "
            f"({X(x + u):.3f},{y - 0.1:.3f}) -- ({X(x + u):.3f},{y + 0.1:.3f});\n"
            f"\\fill[{couleur}] ({X(x):.3f},{y:.3f}) circle (0.075);\n")


# ====================================================================== épreuve : le pendule
def f_ex_enonce():
    import math
    L, a = 2.2, 22
    xr, yr = L * math.sin(math.radians(a)), -L * math.cos(math.radians(a))
    s = "\\fill[otInk!22] (-0.9,0) rectangle (0.9,0.16);\n\\draw[otInk!70,line width=0.6pt] (-0.9,0) -- (0.9,0);\n"
    s += f"\\draw[otInk!35,line width=0.5pt,dash pattern=on 2pt off 2pt] (0,0) -- (0,{-L - 0.25:.3f});\n"
    s += f"\\draw[otInk!35,line width=0.7pt] (0,0) -- ({-xr:.3f},{yr:.3f});\n"
    s += f"\\filldraw[fill=otNavy!15,draw=otNavy!45,line width=0.6pt] ({-xr:.3f},{yr:.3f}) circle (0.17);\n"
    s += f"\\draw[otInk!80,line width=0.8pt] (0,0) -- ({xr:.3f},{yr:.3f});\n"
    s += f"\\filldraw[fill=otNavy!60,draw=otNavy,line width=0.6pt] ({xr:.3f},{yr:.3f}) circle (0.17);\n"
    s += "\\fill[otInk] (0,0) circle (0.045);\n"
    s += f"\\draw[fl] ({-90 - a}:2.6) arc[start angle={-90 - a},end angle={-90 + a},radius=2.6];\n"
    s += f"\\draw[fl] ({-90 + a}:2.88) arc[start angle={-90 + a},end angle={-90 - a},radius=2.88];\n"
    s += lab(0, -3.0, "une oscillation :\\\\un aller et un retour", "leg", "north")
    # chronomètre
    cx, cy = 3.05, -1.0
    s += f"\\fill[otInk!60] ({cx - 0.09:.3f},{cy + 0.55:.3f}) rectangle ({cx + 0.09:.3f},{cy + 0.72:.3f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.9pt] ({cx:.3f},{cy:.3f}) circle (0.55);\n"
    for k in range(12):
        import math as _m
        ang = _m.radians(90 - 30 * k)
        s += (f"\\draw[otInk!55,line width=0.5pt] ({cx + 0.43 * _m.cos(ang):.3f},{cy + 0.43 * _m.sin(ang):.3f}) -- "
              f"({cx + 0.5 * _m.cos(ang):.3f},{cy + 0.5 * _m.sin(ang):.3f});\n")
    s += f"\\draw[otOrange!85!black,line width=1pt] ({cx:.3f},{cy:.3f}) -- ({cx + 0.26:.3f},{cy + 0.25:.3f});\n"
    s += f"\\fill[otInk] ({cx:.3f},{cy:.3f}) circle (0.04);\n"
    s += lab(cx, cy - 0.68, "dix oscillations\\\\à la main", "leg", "north")
    return fig(s)


FIGURES["ex_enonce"] = f_ex_enonce()

_XD = (15.2, 15.9, 0.1, 1, 5.2)


def nuage_durees(vert=()):
    vmin, vmax, pas, nd, larg = _XD
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    pts, haut = nuage(DUREES, X, 0, vert=vert)
    return X, pts, haut, axe(vmin, vmax, pas, nd, larg, "$d$ (s)")


def f_x1():
    s = lab(0, 0, "dix oscillations : durée $10\\,T$\\\\erreur de réaction $e$", "cadre")
    s += "\\draw[flecheV] (0,-0.5) -- (0,-1.3);\n"
    s += lab(0.15, -0.9, "on divise par $10$", "legV", "west")
    s += lab(0, -1.8, "une période : durée $T$\\\\erreur $e \\div 10$", "cadreV")
    s += lab(0, -2.45, "l'erreur sur $T$ est dix fois plus petite", "legV", "north")
    return fig(s)


def f_x2():
    X, pts, haut, ax = nuage_durees(vert=(min(DUREES), max(DUREES)))
    yc = haut + 0.28
    s = pts + ax
    s += f"\\draw[coteV] ({X(min(DUREES)):.3f},{yc:.3f}) -- ({X(max(DUREES)):.3f},{yc:.3f});\n"
    s += lab(X((min(DUREES) + max(DUREES)) / 2), yc + 0.06, "étendue : $15{,}86 - 15{,}29 = 0{,}57$ s", "legV", "south")
    return fig(s)


def f_x3():
    X, pts, haut, ax = nuage_durees()
    m = st.mean(DUREES)
    s = f"\\draw[moyV] ({X(m):.3f},-0.1) -- ({X(m):.3f},{haut + 0.25:.3f});\n" + pts + ax
    s += lab(X(m), haut + 0.3, f"moyenne : ${fr(m, 2)}$ s", "legV", "south")
    s += notes(-0.1, -1.05, [("somme : $155{,}90$ s, divisée par $10$", "legG")])
    return fig(s)


def f_x4():
    X, pts, haut, ax = nuage_durees()
    m, sd, u = stats(DUREES)
    s = bande(X, m - sd, m + sd, 0, haut + 0.12, 16) + bande(X, m - u, m + u, 0, haut + 0.12, 45)
    s += f"\\draw[moyV] ({X(m):.3f},-0.1) -- ({X(m):.3f},{haut + 0.2:.3f});\n" + pts + ax
    s += pastille(-0.1, -1.25, 16) + lab(0.32, -1.25, "moyenne $\\pm\\,\\sigma$, $\\sigma = 0{,}182$ s : une mesure", "legG", "west")
    s += pastille(-0.1, -1.7, 45) + lab(0.32, -1.7, "moyenne $\\pm\\,u$, $u = 0{,}058$ s : la moyenne", "legV", "west")
    return fig(s)


def grille(lignes, n_int, n_dec, col_vert, nom_col, res, lv=()):
    """lignes : (étiquette, nombre écrit avec une virgule) ; chiffres alignés sur la virgule.
    col_vert : rang décimal (1 = dixième) surligné en vert ; lv : indices des lignes écrites en vert."""
    w, wv, h = 0.42, 0.2, 0.5
    xs = {}
    for k in range(n_int):
        xs[("i", k)] = w * k + w / 2          # k = 0 : chiffre le plus à gauche
    xv = w * n_int + wv / 2
    for k in range(1, n_dec + 1):
        xs[("d", k)] = w * n_int + wv + w * (k - 1) + w / 2
    x0 = xs[("d", col_vert)] - w / 2
    ytop = 0.3
    ybas = -h * (len(lignes) - 1) - 0.3
    s = f"\\fill[otGreenDark!14] ({x0:.3f},{ybas:.3f}) rectangle ({x0 + w:.3f},{ytop:.3f});\n"
    s += lab(x0 + w / 2, ytop + 0.05, nom_col, "legV", "south")
    for i, (et, nb) in enumerate(lignes):
        y = -h * i
        sty = "chifV" if i in lv else "chif"
        s += lab(-0.2, y, et, "legV" if i in lv else "leg", "east")
        ent, dec = nb.split(",")
        for j, c in enumerate(reversed(ent)):
            s += lab(xs[("i", n_int - 1 - j)], y, c, sty)
        s += lab(xv, y - 0.08, ",", sty)
        for k, c in enumerate(dec, start=1):
            s += lab(xs[("d", k)], y, c, sty)
    s += lab(-1.6, ybas - 0.2, res, "legV", "north west")
    return fig(s)


def f_x5():
    return grille([("$\\bar{T}$", "1,559"), ("$u$", "0,0058"), ("$u$ arrondie", "0,006")], 1, 4, 3, "millième",
                  "$T = 1{,}559 \\pm 0{,}006$ s", lv=(2,))


def f_x6():
    vmin, vmax, larg = 1.54, 1.58, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    T, u = 1.559, 0.006
    s = bande(X, T - 2 * u, T + 2 * u, -0.17, 0.17, 16) + resultat(X, T, u, 0)
    s += f"\\draw[refR] ({X(T_FAB):.3f},-0.5) -- ({X(T_FAB):.3f},0.95);\n"
    s += lab(X(T_FAB), 0.98, "fabricant", "legR", "south")
    s += f"\\draw[coteV] ({X(T_FAB):.3f},0.45) -- ({X(T):.3f},0.45);\n"
    s += lab(X(T) + 0.1, 0.45, "écart : $0{,}009$ s", "legV", "west")
    s += axe(vmin, vmax, 0.01, 2, larg, "$T$ (s)", y=-0.5)
    s += pastille(-0.1, -1.55, 16) + lab(0.32, -1.55, "de $T - 2u$ à $T + 2u$", "legG", "west")
    s += lab(-0.1, -1.85, "$0{,}009 \\div 0{,}006 = 1{,}5$ : accord", "legV", "north west")
    return fig(s)


def f_x7():
    m, sd, u = stats(DUREES)
    rangs = [("n", "$10$"), ("m", f"${fr(m, 2)}$"), ("s", f"${fr(sd, 3)}$"), ("u", f"${fr(u, 3)}$"),
             ("T", f"${fr(m / 10, 3)}$"), ("uT", f"${fr(u / 10, 4)}$")]
    s = lab(0, 0.45, "variable", "legG", "west") + lab(1.5, 0.45, "valeur", "legG", "west")
    s += "\\draw[otInk!40,line width=0.5pt] (0,0.22) -- (3.2,0.22);\n"
    for i, (v, val) in enumerate(rangs):
        y = -0.4 * i
        s += lab(0.05, y, v, "code", "west") + lab(1.5, y, val, "leg", "west")
    y = -0.4 * len(rangs) - 0.1
    s += lab(0, y, "affichage : \\texttt{1.559 0.0058}", "legV", "north west")
    s += lab(0, y - 0.42, "résultat : $T = 1{,}559 \\pm 0{,}006$ s", "legV", "north west")
    return fig(s)


def barres(rangs, larg_max, vert):
    """rangs : (étiquette, longueur relative, texte de droite) ; vert : indice de la barre verte."""
    s = ""
    for i, (et, r, txt) in enumerate(rangs):
        y = -0.62 * i
        col = "fill=otGreenDark!35,draw=otGreenDark" if i == vert else "fill=otNavy!25,draw=otNavy!70"
        s += f"\\filldraw[{col},line width=0.6pt] (0,{y - 0.16:.3f}) rectangle ({larg_max * r:.3f},{y + 0.16:.3f});\n"
        s += lab(-0.15, y, et, "legV" if i == vert else "leg", "east")
        s += lab(larg_max * r + 0.12, y, txt, "legV" if i == vert else "leg", "west")
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0.3) -- (0,{-0.62 * (len(rangs) - 1) - 0.3:.3f});\n"
    return s


def f_x8():
    m, sd, u = stats(DUREES)
    uT = u / 10
    s = barres([("$10$ mesures", 1, f"${fr(uT, 4)}$ s"), ("$20$ mesures", 1 / sqrt(2), f"${fr(uT / sqrt(2), 4)}$ s"),
                ("$40$ mesures", 0.5, f"${fr(uT / 2, 4)}$ s")], 2.9, 2)
    s += lab(-1.75, -1.75, "incertitude-type sur la période", "legG", "north west")
    s += lab(-1.75, -2.17, "$4$ fois plus de mesures : $u$ divisée par $2$", "legV", "north west")
    return fig(s)


FIGURES["x1_corrige"] = f_x1()
FIGURES["x2_corrige"] = f_x2()
FIGURES["x3_corrige"] = f_x3()
FIGURES["x4_corrige"] = f_x4()
FIGURES["x5_corrige"] = f_x5()
FIGURES["x6_corrige"] = f_x6()
FIGURES["x7_corrige"] = f_x7()
FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1 : variabilité et série de mesures
def f_a1():
    vmin, vmax, larg = 159.6, 160.4, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    pts, haut = nuage(TABLE, X, 0)
    yc = haut + 0.28
    s = pts + axe(vmin, vmax, 0.2, 1, larg, "$\\ell$ (cm)")
    s += f"\\draw[coteV] ({X(min(TABLE)):.3f},{yc:.3f}) -- ({X(max(TABLE)):.3f},{yc:.3f});\n"
    s += lab(X((min(TABLE) + max(TABLE)) / 2), yc + 0.06, "cinq valeurs proches", "legV", "south")
    s += notes(-0.1, -1.05, [("causes : départ du ruban, tension, lecture", "legG"),
                             ("une mesure répétée varie : c'est normal", "legV")])
    return fig(s)


def f_a2():
    vmin, vmax, larg = 8.2, 8.6, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = ""
    p1, h1 = nuage(MAIN60, X, 0, r=0.055, dmin=0.12, dy=0.13)
    p2, h2 = nuage(CELL60, X, -1.9, r=0.05, dmin=0.105, dy=0.12)
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) -- ({larg},0);\n" + p1
    s += f"\\draw[coteG] ({X(min(MAIN60)):.3f},{h1 + 0.15:.3f}) -- ({X(max(MAIN60)):.3f},{h1 + 0.15:.3f});\n"
    s += lab(0, h1 + 0.3, "à la main", "leg", "south west")
    s += p2 + axe(vmin, vmax, 0.1, 1, larg, "$t$ (s)", y=-1.9)
    s += f"\\draw[coteV] ({X(min(CELL60)) - 0.25:.3f},{h2 + 0.15:.3f}) -- ({X(max(CELL60)) + 0.25:.3f},{h2 + 0.15:.3f});\n"
    s += lab(0, h2 + 0.3, "cellules photoélectriques", "legV", "south west")
    s += notes(-0.1, -2.95, [("sans temps de réaction :", "legV"), ("dispersion bien plus faible", "legV")])
    return fig(s)


def f_a3():
    vmin, vmax, larg = 12.4, 13.0, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    m = st.mean(BOUCHON)
    pts, haut = nuage(BOUCHON, X, 0)
    s = f"\\draw[moyV] ({X(m):.3f},-0.1) -- ({X(m):.3f},{haut + 0.25:.3f});\n" + pts
    s += axe(vmin, vmax, 0.1, 1, larg, "$m$ (g)")
    s += lab(X(m), haut + 0.3, f"moyenne : ${fr(m, 2)}$ g", "legV", "south")
    s += notes(-0.1, -1.05, [("somme : $63{,}5$ g, divisée par $5$", "legG")])
    return fig(s)


def f_a4():
    eff = [1, 3, 5, 4, 2]
    w, h, x0 = 0.9, 0.3, 0.2
    s = ""
    for k, n in enumerate(eff):
        s += f"\\filldraw[fill=otNavy!40,draw=white,line width=1.2pt] ({x0 + w * k:.3f},0) rectangle ({x0 + w * (k + 1):.3f},{n * h:.3f});\n"
    s += "\\draw[otInk!70,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (5.1,0);\n"
    s += "\\draw[otInk!70,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (0,2.3);\n"
    s += lab(0.1, 2.3, "effectif", "legV", "west")
    cent = [x0 + w * (k + 0.5) for k in range(5)]
    m = sum(n * c for n, c in zip(eff, cent)) / sum(eff)
    sd = sqrt(sum(n * (c - m) ** 2 for n, c in zip(eff, cent)) / (sum(eff) - 1))
    s += f"\\draw[moyV] ({m:.3f},0) -- ({m:.3f},2.05);\n"
    s += lab(m, 2.1, "moyenne", "legV", "south")
    s += f"\\draw[coteV] ({m:.3f},1.72) -- ({m + sd:.3f},1.72);\n"
    s += lab(m + sd + 0.1, 1.72, "écart-type", "legV", "west")
    s += "\\draw[coteV] (0.28,-0.3) -- (4.62,-0.3);\n"
    s += lab(2.45, -0.38, "étendue : de la plus petite à la plus grande valeur", "legV", "north")
    s += lab(-0.1, -0.9, "histogramme : effectif de chaque classe", "legV", "north west")
    return fig(s)


def histo_porte(cor=False):
    eff = _cours.effectifs(PORTE, 203.0, 0.5, 5)
    w, h, x0 = 0.95, 0.2, 0.3
    X = lambda v: x0 + (v - 203.0) / 0.5 * w
    m, sd, u = stats(PORTE)
    s = ""
    if cor:
        s += bande(X, m - sd, m + sd, 0, 2.05, 16)
    for k, n in enumerate(eff):
        if cor and n == max(eff):
            s += f"\\filldraw[fill=otNavy!40,draw=otGreenDark,line width=1.4pt] ({X(203.0 + 0.5 * k):.3f},0) rectangle ({X(203.5 + 0.5 * k):.3f},{n * h:.3f});\n"
        else:
            s += f"\\filldraw[fill=otNavy!40,draw=white,line width=1.2pt] ({X(203.0 + 0.5 * k):.3f},0) rectangle ({X(203.5 + 0.5 * k):.3f},{n * h:.3f});\n"
        s += lab(X(203.25 + 0.5 * k), n * h + 0.03, f"${n}$", "legN", "south")
    s += "\\draw[otInk!70,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (5.55,0);\n"
    s += "\\draw[otInk!70,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (0,2.45);\n"
    s += lab(0.1, 2.45, "effectif", "leg", "west")
    for k in range(6):
        g = 203.0 + 0.5 * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(g):.3f},0) -- ({X(g):.3f},-0.08);\n"
        s += lab(X(g), -0.1, f"${fr(g, 1)}$", "leg", "north")
    s += lab(5.6, -0.52, "$h$ (cm)", "legG", "north east")
    if cor:
        s += pastille(-0.1, -1.2, 16) + lab(0.32, -1.2, "de $\\bar{h} - \\sigma$ à $\\bar{h} + \\sigma$ : $203{,}7$ à $204{,}8$ cm", "legV", "west")
        s += (f"\\draw[otGreenDark,line width=1.4pt] (-0.1,-1.77) rectangle (0.2,-1.53);\n"
              + lab(0.32, -1.65, "classe la plus fréquente : $9$ mesures", "legV", "west"))
    return fig(s)


FIGURES["a1_corrige"] = f_a1()
FIGURES["a2_corrige"] = f_a2()
FIGURES["a3_corrige"] = f_a3()
FIGURES["a4_corrige"] = f_a4()
FIGURES["a5_enonce"] = histo_porte(False)
FIGURES["a5_corrige"] = histo_porte(True)


# ====================================================================== quiz 2 : incertitude-type et écriture
def f_b1():
    s = barres([("$6$ mesures", 1, "$u$"), ("$24$ mesures", 0.5, "$u \\div 2$"), ("$96$ mesures", 0.25, "$u \\div 4$")],
               3.2, 1)
    s += lab(-1.75, -1.75, "$4$ fois plus de mesures :", "legV", "north west")
    s += lab(-1.75, -2.17, "$u$ divisée par $\\sqrt{4} = 2$", "legV", "north west")
    return fig(s)


def f_b2():
    car = ["0", ",", "0", "4", "8", "0"]
    xs, x = [], 0.0
    for c in car:
        xs.append(x + (0.12 if c == "," else 0.22))
        x += 0.24 if c == "," else 0.44
    s = ""
    for i, (c, xx) in enumerate(zip(car, xs)):
        sty = "chifV" if i >= 3 else "chif"
        s += lab(xx, -0.08 if c == "," else 0, c, sty)
    s += lab(x + 0.12, 0, "m", "leg", "west")
    s += f"\\draw[otGreenDark,line width=1pt,rounded corners=2pt] ({xs[3] - 0.24:.3f},-0.28) rectangle ({xs[5] + 0.24:.3f},0.28);\n"
    s += lab((xs[3] + xs[5]) / 2, 0.36, "$3$ chiffres significatifs", "legV", "south")
    s += f"\\draw[otInk!45,line width=0.7pt] ({xs[0] - 0.18:.3f},-0.36) -- ({xs[0] - 0.18:.3f},-0.44) -- ({xs[2] + 0.18:.3f},-0.44) -- ({xs[2] + 0.18:.3f},-0.36);\n"
    s += lab((xs[0] + xs[2]) / 2, -0.52, "ne comptent pas", "legG", "north")
    s += lab(-0.3, -0.95, "le zéro final compte", "legV", "north west")
    return fig(s)


def f_b3():
    s = lab(0, 0, "$\\sigma = 0{,}36$ °C", "cadre")
    s += "\\draw[flecheV] (0,-0.35) -- (0,-1.15);\n"
    s += lab(0.15, -0.75, "neuf mesures : $\\div \\sqrt{9} = 3$", "legV", "west")
    s += lab(0, -1.5, "$u = 0{,}12$ °C", "cadreV")
    s += lab(0, -2.0, "arrondie : $u \\approx 0{,}1$ °C", "legV", "north")
    return fig(s)


def f_b4():
    return grille([("$\\bar{m}$", "25,4372"), ("$u$", "0,0618"), ("$u$ arrondie", "0,06"), ("$\\bar{m}$ arrondie", "25,44")],
                  2, 4, 2, "centième", "$m = 25{,}44 \\pm 0{,}06$ g", lv=(2, 3))


def f_b5():
    rangs = [("$\\ell = 12{,}46 \\pm 0{,}03$ cm", "juste", True), ("$T = 1{,}9 \\pm 0{,}04$ s", "écrire $1{,}90$", False),
             ("$m = 3{,}205 \\pm 0{,}0062$ kg", "écrire $0{,}006$", False), ("$V = 98{,}7 \\pm 0{,}2$ mL", "juste", True),
             ("$\\theta = 21{,}30 \\pm 0{,}05$ °C", "juste", True)]
    s = ""
    for i, (e, v, ok) in enumerate(rangs):
        y = -0.5 * i
        s += lab(0, y, e, "leg", "west")
        s += lab(3.75, y, v, "legV" if ok else "legR", "west")
    s += "\\draw[otInk!35,line width=0.5pt] (3.6,0.25) -- (3.6,-2.25);\n"
    s += lab(0, -2.45, "$u$ : un chiffre significatif, valeur arrêtée au même rang", "legG", "north west")
    return fig(s)


FIGURES["b1_corrige"] = f_b1()
FIGURES["b2_corrige"] = f_b2()
FIGURES["b3_corrige"] = f_b3()
FIGURES["b4_corrige"] = f_b4()
FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3 : comparer, Python
def f_c1():
    vmin, vmax, larg = 9.6, 9.9, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    g, u, ref = 9.74, 0.05, 9.81
    s = bande(X, g - 2 * u, g + 2 * u, -0.17, 0.17, 16) + resultat(X, g, u, 0)
    s += f"\\draw[refR] ({X(ref):.3f},-0.5) -- ({X(ref):.3f},0.95);\n"
    s += lab(X(ref), 0.98, "référence", "legR", "south")
    s += f"\\draw[coteV] ({X(g):.3f},0.45) -- ({X(ref):.3f},0.45);\n"
    s += lab(X(g) - 0.1, 0.45, "écart : $0{,}07$", "legV", "east")
    s += axe(vmin, vmax, 0.1, 2, larg, "$g$ (N/kg)", y=-0.5)
    s += pastille(-0.1, -1.55, 16) + lab(0.32, -1.55, "de $g - 2u$ à $g + 2u$", "legG", "west")
    s += lab(-0.1, -1.85, "$0{,}07 \\div 0{,}05 = 1{,}4$ : accord", "legV", "north west")
    return fig(s)


def f_c2():
    vmin, vmax, larg = 199.0, 201.0, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = ""
    for i, (nom, x, u) in enumerate([("A", 200.8, 0.1), ("B", 199.8, 0.3)]):
        y = -0.75 * i
        s += f"\\draw[otInk!30,line width=0.4pt,dash pattern=on 1pt off 1.5pt] (0,{y:.3f}) -- ({larg},{y:.3f});\n"
        s += bande(X, x - 2 * u, x + 2 * u, y - 0.17, y + 0.17, 16) + resultat(X, x, u, y)
        s += lab(-0.15, y, nom, "leg", "east")
    s += f"\\draw[refR] ({X(200.0):.3f},-1.25) -- ({X(200.0):.3f},0.5);\n"
    s += lab(X(200.0), 0.53, "masse marquée", "legR", "south")
    s += axe(vmin, vmax, 0.5, 1, larg, "$m$ (g)", y=-1.25)
    s += notes(-0.4, -2.3, [("A : écart $0{,}8$ g, soit $8\\,u$ : désaccord", "legV"),
                            ("B : écart $0{,}2$ g, moins de $u$ : accord", "legV")])
    return fig(s)


def f_c3():
    vmin, vmax, larg = 172, 182, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    t, u, ref = 173.6, 0.8, 180
    s = resultat(X, t, u, 0)
    s += f"\\draw[refR] ({X(ref):.3f},-0.5) -- ({X(ref):.3f},1.05);\n"
    s += lab(X(ref), 1.08, "durée annoncée", "legR", "south")
    s += f"\\draw[otGreenDark,line width=0.9pt] ({X(t):.3f},0.5) -- ({X(ref):.3f},0.5);\n"
    for k in range(9):
        xk = X(t + k * u)
        s += f"\\draw[otGreenDark,line width=0.9pt] ({xk:.3f},0.42) -- ({xk:.3f},0.58);\n"
    s += lab(X(t) - 0.12, 0.5, "$8\\,u$", "legV", "east")
    s += axe(vmin, vmax, 2, 0, larg, "$t$ (s)", y=-0.5)
    s += notes(-0.1, -1.55, [("écart : $180 - 173{,}6 = 6{,}4$ s", "legG"),
                             ("$6{,}4 \\div 0{,}8 = 8$ : désaccord", "legV")])
    return fig(s)


def f_c4():
    rangs = [("n = len(t)", "le nombre de mesures"), ("m = sum(t) / n", "la moyenne"),
             ("s = sqrt(somme / (n - 1))", "l'écart-type"), ("u = s / sqrt(n)", "l'incertitude-type sur la moyenne")]
    s = ""
    for i, (c, r) in enumerate(rangs):
        y = -0.88 * i
        s += lab(0, y, c, "code", "west")
        s += lab(0.25, y - 0.4, "$\\to$ " + r, "legV", "west")
    return fig(s)


def f_c5():
    vmin, vmax, larg = 61.6, 63.0, 5.0
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    m, sd, u = stats(REBOND)
    pts, haut = nuage(REBOND, X, 0)
    s = bande(X, m - sd, m + sd, 0, haut + 0.12, 16) + bande(X, m - u, m + u, 0, haut + 0.12, 45)
    s += f"\\draw[moyV] ({X(m):.3f},-0.1) -- ({X(m):.3f},{haut + 0.25:.3f});\n" + pts
    s += lab(X(m), haut + 0.3, f"moyenne : ${fr(m, 1)}$ cm", "legV", "south")
    s += axe(vmin, vmax, 0.2, 1, larg, "$h$ (cm)")
    s += pastille(-0.1, -1.25, 16) + lab(0.32, -1.25, f"moyenne $\\pm\\,\\sigma$, $\\sigma = {fr(sd, 2)}$ cm", "legG", "west")
    s += pastille(-0.1, -1.7, 45) + lab(0.32, -1.7, f"moyenne $\\pm\\,u$, $u = {fr(u, 2)}$ cm", "legV", "west")
    s += lab(-0.1, -2.05, "résultat : $h = 62{,}3 \\pm 0{,}1$ cm", "legV", "north west")
    return fig(s)


FIGURES["c1_corrige"] = f_c1()
FIGURES["c2_corrige"] = f_c2()
FIGURES["c3_corrige"] = f_c3()
FIGURES["c4_corrige"] = f_c4()
FIGURES["c5_corrige"] = f_c5()
