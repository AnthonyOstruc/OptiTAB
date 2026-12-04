# -*- coding: utf-8 -*-
r"""Figures du quiz « Description d’un fluide au repos » (physique-chimie Première, notion 489).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Fonction du cours réutilisée (../../figures/figures.py) : boite_gaz (modèle microscopique d'un gaz). Dessins à la
largeur du téléphone (≤ 6,5 cm). Forces pressantes : perpendiculaires à la surface, dirigées du fluide vers la surface,
tracées depuis le centre de la face pressée et à l'échelle indiquée (POINTS, vérifiés par verif_quiz.py) ; quand deux
fluides pressent les deux faces d'une plaque, chaque force est dessinée sur sa propre vignette pour ne pas se
superposer. Hauteurs de liquide, rayons des bulles et graphiques calculés. Énoncés sans vert ; corrigés en vert
(otGreenDark) ; aucun texte posé sur un trait.
"""
import importlib.util
from math import cos, sin, radians
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig489_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
boite_gaz = _cours.boite_gaz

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
  paroi/.style={otInk!75,line width=1.0pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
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
EAU = "cyan!18"
RHO_MER, G0, PATM = 1025.0, 9.8, 1.013e5


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, etiquettes=None, lignes=None):
    """Boîtes empilées reliées par des flèches ; items = [(texte, verte)] ou [(texte, verte, hauteur)]."""
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            e = ecart + (0.18 if etiquettes and i in etiquettes else 0)
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - e)});\n"
            if etiquettes and i in etiquettes:
                et = etiquettes[i]
                t_, st_ = et if isinstance(et, tuple) else (et, "legG")
                s += noeud(0.12, y - e / 2, t_, st_, "west")
            y -= e
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fl(x0, y0, x1, y1, coul, style="vec"):
    return f"\\draw[{style},{coul}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_v(x, y0, y1, texte, st="legG", cote="east"):
    s = (f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(x)},{f(y0)}) -- "
         f"({f(x)},{f(y1)});\n")
    if cote == "east":
        return s + noeud(x + 0.06, (y0 + y1) / 2, texte, st, "west")
    return s + noeud(x - 0.06, (y0 + y1) / 2, texte, st, "east")


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, coul="otInk", r=0.045):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def plaques(panneaux, fond, fond_haut, larg=1.3, ep=0.12, ecart=2.1, titre_y=-0.65, fond_h=0.45, x_c0=0.85):
    """Une vignette par force : plaque horizontale, fluide d'un côté, force tracée depuis le centre de la face pressée
    (départ « haut », « bas ») ou depuis le centre de la plaque pour la résultante (« centre »)."""
    s = ""
    for i, p in enumerate(panneaux):
        c = x_c0 + i * ecart
        x0, x1 = c - larg / 2, c + larg / 2
        if fond_haut:
            s += f"\\fill[{fond}] ({f(x0)},{f(ep / 2)}) rectangle ({f(x1)},{f(ep / 2 + fond_h)});\n"
        else:
            s += f"\\fill[{fond}] ({f(x0)},{f(-ep / 2 - fond_h)}) rectangle ({f(x1)},{f(-ep / 2)});\n"
        s += (f"\\filldraw[fill=otSky,draw=otInk!70,line width=0.6pt] ({f(x0)},{f(-ep / 2)}) rectangle "
              f"({f(x1)},{f(ep / 2)});\n")
        y0 = {"haut": ep / 2, "bas": -ep / 2, "centre": 0.0}[p["depart"]]
        s += fl(c, y0, c, y0 + p["L"], p["coul"])
        s += point(c, y0, p["coul"], 0.04)
        s += noeud(c + 0.12, p["ylab"], p["nom"], p["stl"], "west")
        s += noeud(c, titre_y, p["titre"], p["st"], "north")
    return s


def courbe(corps, xmax, ymax, xtick, ytick, xlab, ylab, xticklabels=None, yticklabels=None, larg="6.3cm", haut="4.6cm",
           apres=""):
    opt = (f"otWeb, axis lines=left, yticklabel style={{anchor=east,xshift=-1.5pt}}, width={larg}, height={haut}, "
           f"xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, xtick={{{xtick}}}, ytick={{{ytick}}}, scaled y ticks=false, "
           "scaled x ticks=false, grid=both, ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,"
           f"xshift=-2pt}}, xlabel={{{xlab}}}, ylabel={{{ylab}}}")
    if xticklabels:
        opt += f", xticklabels={{{xticklabels}}}"
    if yticklabels:
        opt += f", yticklabels={{{yticklabels}}}"
    return fig(f"\\begin{{axis}}[{opt}]\n" + corps + "\\end{axis}\n" + apres)


def p_hpa(rho, d, p0=1013.0):
    return p0 + rho * G0 * d / 100


# ====================================================================== quiz 1 : deux échelles, pression et force pressante
FIGURES["a1_corrige"] = fig(boite_gaz(0, 10, 0.22, "à l’ombre", 5) + boite_gaz(3.2, 10, 0.42, "au soleil", 5)
                            + notes(0, -0.65, [("mêmes molécules, même taille", "legG"),
                                               ("au soleil : vitesses plus grandes,", LV),
                                               ("chocs plus nombreux et plus violents", LV)], pas=0.45))

A2 = {"ech": 4.0, "H": 0.5, "k": 1300.0, "z": (0.125, 0.25, 0.375), "W": 2.6}
A2["L"] = [p_hpa(1000, d) / A2["k"] for d in A2["z"]]
A2["Lf"] = p_hpa(1000, A2["H"]) / A2["k"]
POINTS["a2"] = A2


def a2():
    W, Hc = A2["W"], A2["H"] * A2["ech"]
    s = f"\\fill[{EAU}] (0,0) rectangle ({f(W)},{f(Hc)});\n"
    s += f"\\draw[paroi] (0,{f(Hc + 0.35)}) -- (0,0) -- ({f(W)},0) -- ({f(W)},{f(Hc + 0.35)});\n"
    s += f"\\draw[otNavy!60,line width=0.5pt] (0,{f(Hc)}) -- ({f(W)},{f(Hc)});\n"
    for d, L in zip(A2["z"], A2["L"]):
        y = Hc - d * A2["ech"]
        s += fl(W, y, W + L, y, VD) + fl(0, y, -L, y, VD)
    for x in (0.65, 1.3, 1.95):
        s += fl(x, 0, x, -A2["Lf"], VD)
    s += noeud(W, Hc + 0.4, "vitre de devant", "legN", "south")
    s += noeud(W / 2, 1.25, "eau", "legN")
    s += notes(-0.85, -1.0, [("forces perpendiculaires aux parois,", LV),
                             ("de l’eau vers la paroi", LV),
                             ("à peine plus grandes en bas : $+49$ hPa", "legG")], pas=0.45)
    return s


FIGURES["a2_corrige"] = fig(a2())

A3 = {"ech": 100.0, "F": 6.0e5 * 2.5e-4}
A3["L"] = A3["F"] / A3["ech"]
POINTS["a3"] = A3


def a3():
    s = "\\fill[otInk!8] (0,-0.4) rectangle (1.0,0.6);\n"
    s += "\\draw[paroi] (0,-0.4) -- (0,1.25) (1.0,-0.4) -- (1.0,1.25);\n"
    s += "\\filldraw[fill=otOrange!30,draw=otOrange!70!black,line width=0.7pt] (0.04,0.6) rectangle (0.96,1.5);\n"
    s += fl(0.5, 0.6, 0.5, 0.6 + A3["L"], VD)
    s += point(0.5, 0.6, VD, 0.045)
    s += noeud(0.62, 1.95, r"$\vec F$", LV, "west")
    s += noeud(0.5, 0.1, "gaz", "legG")
    s += notes(1.5, 2.1, [(r"$S = 2{,}5 \times 10^{-4}\ \mathrm{m^2}$", "legG"),
                          (r"$F = P \times S$", "legG"),
                          (r"$F = 150$ N, vers le haut,", LV),
                          ("du gaz vers le bouchon", LV),
                          ("échelle : 1 cm pour 100 N", "legG")], pas=0.48)
    return s


FIGURES["a3_corrige"] = fig(a3())

_t, _w, _b = tableau([("notre échelle", "échelle des entités"),
                      ("masse\\\\volumique", "nombre et masse des\\\\entités par $\\mathrm{m^3}$"),
                      ("température", "vitesse moyenne\\\\des entités"),
                      ("pression", "chocs des entités\\\\sur les parois"),
                      ("gaz\\\\compressible", "espaces vides\\\\entre les entités")],
                     (2.5, 3.9), 0.9, {(i, 1) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t)


def a5_enonce():
    s = "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.9pt,rounded corners=0.55cm] (0,0) rectangle (4.6,1.5);\n"
    s += "\\draw[otInk!70,line width=0.9pt] (0.8,0) -- (0.6,-0.3) (3.8,0) -- (4.0,-0.3);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] (0.6,1.5) rectangle (1.6,1.64);\n"
    s += "\\draw[otInk!70,line width=1.2pt] (3.4,1.5) -- (3.4,1.9);\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (3.4,2.27) circle (0.37);\n"
    for k in range(11):
        a = radians(225 - 27 * k)
        s += (f"\\draw[otInk!60,line width=0.4pt] ({f(3.4 + 0.27 * cos(a))},{f(2.27 + 0.27 * sin(a))}) -- "
              f"({f(3.4 + 0.33 * cos(a))},{f(2.27 + 0.33 * sin(a))});\n")
    a = radians(225 - 27 * 6.5)
    s += f"\\draw[red!70!black,line width=1.0pt] (3.4,2.27) -- ({f(3.4 + 0.25 * cos(a))},{f(2.27 + 0.25 * sin(a))});\n"
    s += point(3.4, 2.27, "otInk", 0.04)
    s += noeud(3.85, 2.27, r"$6{,}5$ bar", "leg", "west")
    s += noeud(3.4, 2.7, "manomètre", "legG", "south")
    s += noeud(1.1, 1.75, "couvercle\\\\$S = 50\\ \\mathrm{cm^2}$", "leg", "south")
    s += noeud(2.3, 0.75, "air comprimé", "legN")
    return s


FIGURES["a5_enonce"] = fig(a5_enonce())

A5 = {"ech": 1000.0, "F1": 7.5e5 * 5.0e-3, "F2": 1.0e5 * 5.0e-3}
A5["L"] = [A5["F1"] / A5["ech"], -A5["F2"] / A5["ech"], (A5["F1"] - A5["F2"]) / A5["ech"]]
POINTS["a5"] = A5
FIGURES["a5_corrige"] = fig(
    plaques([{"L": A5["L"][0], "coul": OR, "depart": "bas", "nom": r"$\vec F_1$", "stl": "legO", "ylab": 1.5,
              "titre": "intérieur\\\\$F_1 = 3\\,750$ N", "st": "legO"},
             {"L": A5["L"][1], "coul": OR, "depart": "haut", "nom": r"$\vec F_2$", "stl": "legO", "ylab": 0.4,
              "titre": "extérieur\\\\$F_2 = 500$ N", "st": "legO"},
             {"L": A5["L"][2], "coul": VD, "depart": "centre", "nom": r"$\vec F$", "stl": LV, "ylab": 2.6,
              "titre": "bilan\\\\$F = 3\\,250$ N", "st": LV}],
            "otInk!8", False, ecart=2.25)
    + notes(0.1, -1.6, [("couvercle vu de profil, air de la cuve dessous,", "legG"),
                        ("air extérieur au-dessus", "legG"),
                        ("bilan : vers l’extérieur de la cuve", LV),
                        ("échelle : 1 cm pour 1 000 N", "legG")], pas=0.45))


# ====================================================================== quiz 2 : la loi de Mariotte
B1 = {"ech": 1 / 12, "V1": 12, "V2": 36, "P1": 1020}
B1["P2"] = B1["P1"] * B1["V1"] / B1["V2"]
POINTS["b1"] = B1


def seringue(y, V, lab, st):
    L = V * B1["ech"]
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (0,{f(y)}) rectangle (3.3,{f(y + 0.6)});\n"
    s += f"\\fill[otSky] (0.02,{f(y + 0.02)}) rectangle ({f(L)},{f(y + 0.58)});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70] ({f(L)},{f(y + 0.02)}) rectangle ({f(L + 0.12)},{f(y + 0.58)});\n"
    s += f"\\draw[otInk!70,line width=1.4pt] ({f(L + 0.12)},{f(y + 0.3)}) -- ({f(L + 2.1)},{f(y + 0.3)});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70] ({f(L + 2.1)},{f(y + 0.05)}) rectangle ({f(L + 2.22)},{f(y + 0.55)});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (-0.3,{f(y + 0.22)}) rectangle (0,{f(y + 0.38)});\n"
    s += f"\\fill[otInk!75] (-0.42,{f(y + 0.16)}) rectangle (-0.3,{f(y + 0.44)});\n"
    s += noeud(1.6, y - 0.08, lab, st, "north")
    return s


FIGURES["b1_corrige"] = fig(seringue(1.55, B1["V1"], r"état 1 : $V_1 = 12$ mL ; $P_1 = 1\,020$ hPa", "legN")
                            + seringue(0, B1["V2"], r"état 2 : $V_2 = 36$ mL ; $P_2 = 340$ hPa", LV)
                            + notes(-0.4, -0.65, [(r"$P_2 = \dfrac{P_1 V_1}{V_2} = \dfrac{1\,020 \times 12}{36} = 340$ hPa", LV),
                                                  ("volume $\\times 3$ : pression $\\div 3$", "legG")], pas=0.9))

FIGURES["b2_corrige"] = fig(boite_gaz(0, 10, 0.22, "volume $V$", 5) + boite_gaz(3.4, 10, 0.22, "volume $V/2$", 8, w=1.3)
                            + notes(0, -0.65, [("même vitesse des molécules ;", "legG"),
                                               ("deux fois plus de molécules par $\\mathrm{cm^3}$ :", LV),
                                               ("chocs deux fois plus fréquents", LV)], pas=0.45))

B3 = {"P1": 1010, "V1": 0.90, "P2": 700}
B3["V2"] = B3["P1"] * B3["V1"] / B3["P2"]
B3["k"] = B3["P1"] * B3["V1"]
POINTS["b3"] = B3


def b3():
    k = B3["k"]
    c = f"\\addplot[otNavy,line width=1.0pt,domain=0.55:1.65,samples=80] {{{k:g}/x}};\n"
    for v, p, coul in ((B3["V1"], B3["P1"], "otNavy"), (B3["V2"], B3["P2"], VD)):
        c += (f"\\draw[{coul},line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:{v:.4f},0) -- (axis cs:{v:.4f},{p}) "
              f"-- (axis cs:0,{p});\n")
        c += f"\\addplot[only marks,mark=*,mark size=2.2pt,{coul}] coordinates {{({v:.4f},{p})}};\n"
    c += "\\node[legN,anchor=south west,fill=white,inner sep=1pt] at (axis cs:0.93,1040) {bord de mer};\n"
    c += f"\\node[legV,anchor=south west,fill=white,inner sep=1pt] at (axis cs:{B3['V2'] + 0.03:.4f},730) {{col}};\n"
    return courbe(c, 1.7, 1700, "0,0.4,0.8,1.2,1.6", "0,400,800,1200,1600", "$V$ (L)", "$P$ (hPa)",
                  "$0$,$0{,}4$,$0{,}8$,$1{,}2$,$1{,}6$", "$0$,$400$,$800$,$1\\,200$,$1\\,600$",
                  apres=notes(-0.3, -1.05, [(r"$P V$ constant : branche d’hyperbole", "legG"),
                                            (r"$V_2 = \dfrac{1\,010 \times 0{,}90}{700} = 1{,}3$ L", LV)], pas=0.5))


FIGURES["b3_corrige"] = b3()

FIGURES["b4_corrige"] = fig(pile([("1. vérifier : même quantité\\\\d’air, même température", False, 0.95),
                                  (r"2. $P_1 V_1 = P_2 V_2$", False),
                                  (r"3. $V_2 = \dfrac{P_1 V_1}{P_2}$", False, 0.95),
                                  ("4. calcul : pressions\\\\dans la même unité", True, 0.95)], 5.4))

B5 = {"V": [50, 40, 25, 20], "P": [100, 125, 200, 250], "Vp": 12.5}
B5["k"] = B5["V"][0] * B5["P"][0]
B5["Pp"] = B5["k"] / B5["Vp"]
POINTS["b5"] = B5


def b5(cor=False):
    pts = " ".join(f"({1000 / v:g},{p})" for v, p in zip(B5["V"], B5["P"]))
    c = ""
    if cor:
        pente = B5["k"] / 1000
        c += f"\\addplot[{OR},line width=1.0pt,domain=0:88] {{{pente:g}*x}};\n"
        c += "\\node[legO,anchor=south east,fill=white,inner sep=1pt] at (axis cs:88,25) {droite : $P V$ constant};\n"
        xp = 1000 / B5["Vp"]
        c += f"\\addplot[only marks,mark=*,mark size=2.4pt,{VD}] coordinates {{({xp:g},{B5['Pp']:g})}};\n"
        c += f"\\node[legV,anchor=south east,fill=white,inner sep=1pt] at (axis cs:{xp - 3:g},{B5['Pp'] + 5:g}) {{$P = 400$ kPa}};\n"
    c += "\\addplot[only marks,mark=*,mark size=2pt,otNavy] coordinates {" + pts + "};\n"
    return courbe(c, 90, 450, "0,20,...,80", "0,100,...,400", "$\\dfrac{1}{V}$ ($\\mathrm{L^{-1}}$)", "$P$ (kPa)")


FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)


# ====================================================================== quiz 3 : la loi fondamentale de la statique
C1 = {"h": 1.6, "ech": 1.6 / 30}
POINTS["c1"] = C1


def c1(cor=False):
    h = C1["h"]
    s = f"\\fill[{EAU}] (0.4,0) -- (1.2,0) -- ({f(1.2 + 0.4 * h / 2)},{f(h)}) -- ({f(0.4 - 0.4 * h / 2)},{f(h)}) -- cycle;\n"
    s += f"\\fill[{EAU}] (1.95,0) rectangle (2.65,{f(h)});\n"
    s += f"\\fill[{EAU}] (3.1,0) -- (4.4,0) -- (3.925,1.0) -- (3.925,{f(h)}) -- (3.575,{f(h)}) -- (3.575,1.0) -- cycle;\n"
    s += "\\draw[paroi] (0,2.0) -- (0.4,0) -- (1.2,0) -- (1.6,2.0);\n"
    s += "\\draw[paroi] (1.95,2.0) -- (1.95,0) -- (2.65,0) -- (2.65,2.0);\n"
    s += "\\draw[paroi] (3.575,2.0) -- (3.575,1.0) -- (3.1,0) -- (4.4,0) -- (3.925,1.0) -- (3.925,2.0);\n"
    for x0, x1 in ((0.4 - 0.4 * h / 2, 1.2 + 0.4 * h / 2), (1.95, 2.65), (3.575, 3.925)):
        s += f"\\draw[otNavy!60,line width=0.5pt] ({f(x0)},{f(h)}) -- ({f(x1)},{f(h)});\n"
    for nom, x in (("A", 0.8), ("B", 2.3), ("C", 3.75)):
        s += point(x, 0.12) + noeud(x, -0.06, f"${nom}$", "leg", "north")
    s += tiret(3.925, h, 4.85, h) + tiret(4.4, 0, 4.85, 0)
    s += cote_v(4.75, 0, h, "$h$", "legG")
    if cor:
        s += tiret(-0.1, h, 4.0, h, VD, 0.7)
        s += notes(-0.1, -0.5, [(r"$P_A = P_B = P_C = P_{\text{atm}} + \rho g h$", LV),
                                ("même profondeur $h$ : même pression,", "legG"),
                                ("quelle que soit la forme du récipient", "legG")], pas=0.45)
    return s


FIGURES["c1_enonce"] = fig(c1())
FIGURES["c1_corrige"] = fig(c1(cor=True))

C2 = {"niveau": 1.5, "a": 50.0, "P0": (2.2, 0.45), "L": 2.3, "dm": 0.13}
POINTS["c2"] = C2


def c2():
    a = radians(C2["a"])
    dx, dy = cos(a), sin(a)
    nx, ny = -sin(a), cos(a)
    x0, y0 = C2["P0"]
    dm = C2["dm"]

    def mur(sg):
        xs, ys = x0 + sg * dm * nx, y0 + sg * dm * ny
        t0 = (2.2 - xs) / dx
        return (2.2, ys + t0 * dy), (xs + C2["L"] * dx, ys + C2["L"] * dy)

    (xu0, yu0), (xu1, yu1) = mur(1)
    (xl0, yl0), (xl1, yl1) = mur(-1)
    C2["murs"] = (yu0, yl0)
    n = C2["niveau"]
    s = f"\\fill[{EAU}] (0,0) rectangle (2.2,{f(n)});\n"
    s += (f"\\begin{{scope}}\\clip ({f(xl0)},{f(yl0)}) -- ({f(xl1)},{f(yl1)}) -- ({f(xu1)},{f(yu1)}) -- "
          f"({f(xu0)},{f(yu0)}) -- cycle;\n\\fill[{EAU}] (2.1,0) rectangle (4.0,{f(n)});\n\\end{{scope}}\n")
    s += f"\\draw[paroi] (0,2.0) -- (0,0) -- (2.2,0) -- (2.2,{f(yl0)});\n"
    s += f"\\draw[paroi] (2.2,2.0) -- (2.2,{f(yu0)});\n"
    s += f"\\draw[paroi] ({f(xl0)},{f(yl0)}) -- ({f(xl1)},{f(yl1)});\n"
    s += f"\\draw[paroi] ({f(xu0)},{f(yu0)}) -- ({f(xu1)},{f(yu1)});\n"
    s += "\\draw[paroi] (0,1.75) arc[start angle=90,end angle=270,radius=0.45];\n"
    s += f"\\draw[otNavy!60,line width=0.5pt] (0,{f(n)}) -- (2.2,{f(n)});\n"
    tl = (n - yl0) / dy
    tu = (n - yu0) / dy
    C2["bec"] = (xu0 + tu * dx, xl0 + tl * dx)
    s += f"\\draw[otNavy!60,line width=0.5pt] ({f(C2['bec'][0])},{f(n)}) -- ({f(C2['bec'][1])},{f(n)});\n"
    s += tiret(-0.55, n, 4.0, n, VD, 0.7)
    s += noeud(4.05, n, "même niveau", LV, "west")
    s += noeud(1.1, 0.75, "réservoir", "legN")
    s += noeud(3.55, 0.55, "bec", "legN")
    s += notes(-0.55, -0.15, [(r"surfaces libres à la pression $P_{\text{atm}}$", "legG"),
                              ("vases communicants : même niveau,", LV),
                              ("quelle que soit la largeur du bec", LV)], pas=0.45)
    return s


FIGURES["c2_corrige"] = fig(c2())


def profondeur(ech, h, lab_a, st_a, lab_b, st_b, lab_h, st_h, W=4.8, marge=0.5, xp=0.45):
    """Eau vue en coupe : point A à la surface libre, point B à la profondeur h (à l'échelle ech cm/m)."""
    yA = h * ech
    s = f"\\fill[{EAU}] (0,{f(-marge)}) rectangle ({f(W)},{f(yA)});\n"
    s += f"\\draw[otNavy!60,line width=0.6pt] (0,{f(yA)}) -- ({f(W)},{f(yA)});\n"
    s += (f"\\draw[{st_h.split('text=')[-1] if 'text=' in st_h else 'otMuted'},line width=0.6pt,"
          f"{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(xp)},0.06) -- ({f(xp)},{f(yA - 0.06)});\n")
    s += noeud(xp + 0.08, yA / 2, lab_h, st_h, "west")
    s += point(xp, yA) + point(xp, 0)
    s += noeud(xp - 0.05, yA + 0.05, lab_a, st_a, "south west")
    s += noeud(xp + 0.1, -0.02, lab_b, st_b, "north west")
    return s


C3 = {"ech": 0.15, "h": 15.0, "PA": 0.80e5}
C3["PB"] = C3["PA"] + 1000 * G0 * C3["h"]
POINTS["c3"] = C3
FIGURES["c3_corrige"] = fig(
    profondeur(C3["ech"], C3["h"], r"$A$ : $P_A = 0{,}80 \times 10^{5}$ Pa", "legN",
               r"$B$ : $P_B = 2{,}27 \times 10^{5}$ Pa", LV, r"$15$ m", "legG", W=5.2, marge=0.55)
    + notes(0, -0.7, [(r"$P_B = P_A + \rho g (z_A - z_B)$", "legG"),
                      (r"$= 0{,}80 \times 10^{5} + 1{,}47 \times 10^{5}$ Pa", "legG")], pas=0.48))

C4 = [("eau", 1000.0, -10.0), ("mercure", 13600.0, -1.0), ("huile", 920.0, -2.0), ("air", 1.2, 100.0)]
POINTS["c4"] = C4
_t, _w, _b = tableau([("fluide", r"$\rho$", r"$\Delta z$", r"$\Delta P$ (Pa)"),
                      ("eau", r"$1\,000$", r"$-10$ m", r"$+9{,}8 \times 10^{4}$"),
                      ("mercure", r"$13\,600$", r"$-1{,}0$ m", r"$+1{,}3 \times 10^{5}$"),
                      ("huile", r"$920$", r"$-2{,}0$ m", r"$+1{,}8 \times 10^{4}$"),
                      ("air", r"$1{,}2$", r"$+100$ m", r"$-1{,}2 \times 10^{3}$")],
                     (1.65, 1.15, 1.4, 2.15), 0.55, {(i, 3) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(0, _b - 0.15, [(r"$\Delta P = -\rho g\,\Delta z$, axe $(Oz)$ vers le haut", "legG"),
                                                      ("on descend : $P$ augmente", LV),
                                                      ("on monte : $P$ diminue", LV)], pas=0.45))

C5 = {"ech": 0.08, "h": 22.0, "yL": 1.0, "rho": 1000.0}
C5["yR"] = C5["yL"] + C5["h"] * C5["ech"]
C5["dP"] = C5["rho"] * G0 * C5["h"] / 100
POINTS["c5"] = C5


def c5(cor=False):
    yL, yR = C5["yL"], C5["yR"]
    s = (f"\\fill[{EAU}] (0,{f(yL)}) -- (0,0.3) arc[start angle=180,end angle=360,radius=1.0] -- (2.0,{f(yR)}) -- "
         f"(1.6,{f(yR)}) -- (1.6,0.3) arc[start angle=360,end angle=180,radius=0.6] -- (0.4,{f(yL)}) -- cycle;\n")
    s += f"\\fill[otOrange!14] (0,{f(yL)}) rectangle (0.4,3.7);\n\\fill[otOrange!14] (-1.0,3.3) rectangle (0.4,3.7);\n"
    s += "\\draw[paroi] (-1.0,3.3) -- (0,3.3) -- (0,0.3) arc[start angle=180,end angle=360,radius=1.0] -- (2.0,3.3);\n"
    s += "\\draw[paroi] (-1.0,3.7) -- (0.4,3.7) -- (0.4,0.3) arc[start angle=180,end angle=360,radius=0.6] -- (1.6,3.3);\n"
    s += f"\\draw[otNavy!60,line width=0.5pt] (0,{f(yL)}) -- (0.4,{f(yL)}) (1.6,{f(yR)}) -- (2.0,{f(yR)});\n"
    s += noeud(-0.3, 3.75, "conduite de gaz", "legG", "south")
    s += noeud(1.8, 3.35, r"air : $P_{\text{atm}}$", "legG", "south")
    s += f"\\draw[otMuted,line width=0.4pt] (0.2,2.5) -- (-0.45,2.5);\n" + noeud(-0.48, 2.5, "gaz", "leg", "east")
    s += "\\draw[otMuted,line width=0.4pt] (1.0,-0.5) -- (1.55,-0.95);\n" + noeud(1.58, -0.95, "eau", "leg", "west")
    s += tiret(0.4, yL, 2.45, yL) + tiret(2.0, yR, 2.45, yR)
    s += cote_v(2.35, yL, yR, r"$h = 22$ cm", "legG")
    if cor:
        s += tiret(0.2, yL, 1.8, yL, VD, 0.8)
        s += point(0.2, yL, VD) + point(1.8, yL, VD)
        s += noeud(0.2, yL - 0.06, "$A$", LV, "north") + noeud(1.8, yL - 0.06, "$B$", LV, "north")
        s += notes(-1.55, -1.35, [(r"$P_A = P_{\text{gaz}}$ ; $P_B = P_{\text{atm}} + \rho g h$", "legG"),
                                  (r"$P_A = P_B$ : surpression $= \rho g h$", LV),
                                  (r"$= 1\,000 \times 9{,}8 \times 0{,}22 \approx 22$ hPa", LV)], pas=0.48)
    return s


FIGURES["c5_enonce"] = fig(c5())
FIGURES["c5_corrige"] = fig(c5(cor=True))


# ====================================================================== épreuve : le bassin d'un aquarium public
EX = {"ech": 0.3, "W": 4.4, "H": 8.0, "capteur": 4.0, "plongeuse": 6.0, "fen": (1.6, 2.8), "couloir": (1.1, 3.3),
      "M": 0.25, "N": 2.2}
POINTS["ex"] = EX


def bassin(plongeuse=True, capteur=True, cote=True):
    e, W = EX["ech"], EX["W"]
    Hc = EX["H"] * e
    f0, f1 = EX["fen"]
    c0, c1_ = EX["couloir"]
    s = f"\\fill[{EAU}] (0,0) rectangle ({f(W)},{f(Hc)});\n"
    s += f"\\draw[paroi] (0,{f(Hc + 0.35)}) -- (0,0) -- ({f(f0)},0) ({f(f1)},0) -- ({f(W)},0) -- ({f(W)},{f(Hc + 0.35)});\n"
    s += f"\\draw[otNavy!60,line width=0.6pt] (0,{f(Hc)}) -- ({f(W)},{f(Hc)});\n"
    s += f"\\filldraw[fill=otSky,draw=otInk!70,line width=0.6pt] ({f(f0)},-0.06) rectangle ({f(f1)},0.06);\n"
    s += f"\\draw[paroi] ({f(c0)},0) -- ({f(c0)},-0.9) -- ({f(c1_)},-0.9) -- ({f(c1_)},0);\n"
    s += noeud((c0 + f0) / 2 + 0.05, -0.5, "couloir", "legG", "west")
    s += f"\\draw[otMuted,line width=0.4pt] ({f(f1 - 0.15)},-0.04) -- (3.6,-0.5);\n" + noeud(3.63, -0.5, "baie vitrée", "leg", "west")
    s += noeud(W / 2, Hc + 0.1, r"air : $P_{\text{atm}}$", "legG", "south")
    if plongeuse:
        yp = Hc - EX["plongeuse"] * e
        s += f"\\fill[otInk!60] (0.85,{f(yp)}) ellipse (0.28 and 0.08);\n"
        s += f"\\fill[otInk!60] (1.2,{f(yp + 0.02)}) circle (0.075);\n"
        s += f"\\fill[otInk!60] (0.58,{f(yp)}) -- (0.4,{f(yp + 0.1)}) -- (0.42,{f(yp - 0.1)}) -- cycle;\n"
        for bx, by, br in ((1.29, 0.2, 0.03), (1.31, 0.35, 0.04), (1.28, 0.52, 0.045)):
            s += f"\\draw[otNavy!70,line width=0.5pt] ({f(bx)},{f(yp + by)}) circle ({br});\n"
        s += noeud(1.5, yp + 0.15, "soigneuse", "leg", "west")
    if capteur:
        yc = Hc - EX["capteur"] * e
        s += f"\\filldraw[fill=otNavy!40,draw=otNavy,line width=0.5pt] ({f(W - 0.15)},{f(yc - 0.08)}) rectangle ({f(W)},{f(yc + 0.08)});\n"
        s += noeud(W - 0.22, yc, "capteur", "leg", "east")
    s += point(EX["M"], 0) + noeud(EX["M"] + 0.05, 0.05, "$M$", "leg", "south west")
    s += point(EX["N"], 0) + noeud(EX["N"] + 0.05, 0.08, "$N$", "leg", "south west")
    if cote:
        s += tiret(W, Hc, W + 0.45, Hc) + tiret(W, 0, W + 0.45, 0)
        s += cote_v(W + 0.35, 0, Hc, "$H$", "legG")
    return s


FIGURES["ex_enonce"] = fig(bassin())


def x1():
    s = "\\draw[otInk!70,line width=0.9pt] (0,0) rectangle (2.2,1.5);\n"
    for i in range(9):
        for j in range(6):
            s += f"\\shade[ball color=cyan!50!blue] ({f(0.17 + 0.233 * i)},{f(0.15 + 0.24 * j)}) circle (0.11);\n"
    s += "\\draw[otInk!70,line width=0.9pt] (2.9,0) rectangle (5.1,1.5);\n"
    for x, y in ((3.2, 0.3), (3.9, 1.15), (4.6, 0.45), (3.5, 0.85), (4.8, 1.2), (4.2, 0.2), (3.15, 1.25)):
        s += f"\\shade[ball color=otOrange!70] ({f(x)},{f(y)}) circle (0.11);\n"
    s += noeud(1.1, -0.1, "eau liquide : entités\\\\au contact", LV, "north")
    s += noeud(4.0, -0.1, "air : entités\\\\très éloignées", "legN", "north")
    s += notes(0, -1.05, [("presque pas d’espace libre dans l’eau :", LV), ("son volume ne diminue pratiquement pas", LV)],
               pas=0.45)
    return s


FIGURES["x1_corrige"] = fig(x1())


def x2():
    Hc = EX["H"] * EX["ech"]
    s = bassin(plongeuse=False, capteur=False, cote=False)
    for x in (EX["M"], EX["N"]):
        s += f"\\draw[{VD},line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(x)},0.06) -- ({f(x)},{f(Hc - 0.06)});\n"
        s += noeud(x + 0.06, Hc * 0.6, "$H$", LV, "west")
    s += notes(0, -1.05, [(r"$M$ et $N$ à la même profondeur $H$ :", LV),
                          (r"$P_M = P_N = P_{\text{atm}} + \rho g H$", LV)], pas=0.48)
    return s


FIGURES["x2_corrige"] = fig(x2())

X3 = {"PF": PATM + RHO_MER * G0 * EX["H"]}
POINTS["x3"] = X3
FIGURES["x3_corrige"] = fig(
    profondeur(EX["ech"], EX["H"], r"surface : $P_{\text{atm}} = 1{,}013 \times 10^{5}$ Pa", "legN",
               r"fond : $P = 1{,}82 \times 10^{5}$ Pa", LV, r"$H = 8{,}0$ m", "legG", W=5.4, marge=0.55)
    + notes(0, -0.75, [(r"$P = P_{\text{atm}} + \rho g H$", "legG"),
                       (r"$\rho g H = 1\,025 \times 9{,}8 \times 8{,}0 = 8{,}04 \times 10^{4}$ Pa", "legG")], pas=0.48))

X4 = {"ech": 1.0e5, "S": 1.5}
X4["Feau"] = X3["PF"] * X4["S"]
X4["Fair"] = PATM * X4["S"]
X4["L"] = [-X4["Feau"] / X4["ech"], X4["Fair"] / X4["ech"], -(X4["Feau"] - X4["Fair"]) / X4["ech"]]
POINTS["x4"] = X4
FIGURES["x4_corrige"] = fig(
    plaques([{"L": X4["L"][0], "coul": VD, "depart": "haut", "nom": r"$\vec F_{\text{eau}}$", "stl": LV, "ylab": -1.4,
              "titre": "baie vitrée", "st": "legN"}], EAU, True, titre_y=-2.85)
    + notes(2.0, 0.55, [(r"$P_{\text{fond}} = 1{,}82 \times 10^{5}$ Pa", "legG"),
                        (r"$S = 1{,}5\ \mathrm{m^2}$", "legG"),
                        (r"$F_{\text{eau}} = P_{\text{fond}} \times S$", "legG"),
                        (r"$F_{\text{eau}} = 2{,}7 \times 10^{5}$ N", LV),
                        ("perpendiculaire à la vitre,", LV),
                        ("de l’eau vers la vitre : vers le bas", LV),
                        (r"échelle : 1 cm pour $10^{5}$ N", "legG")], pas=0.48))

X5 = {"V1": 5.0, "P1": PATM + RHO_MER * G0 * EX["plongeuse"], "P2": PATM, "r1": 0.40}
X5["V2"] = X5["V1"] * X5["P1"] / X5["P2"]
X5["r2"] = X5["r1"] * (X5["V2"] / X5["V1"]) ** (1 / 3)
POINTS["x5"] = X5


def x5():
    s = f"\\fill[{EAU}] (0,-0.2) rectangle (4.4,2.3);\n\\draw[otNavy!60,line width=0.6pt] (0,2.3) -- (4.4,2.3);\n"
    s += noeud(2.2, 2.4, r"air : $P_{\text{atm}}$", "legG", "south")
    s += f"\\filldraw[fill=white,draw=otNavy,line width=0.8pt] (1.0,0.45) circle ({f(X5['r1'])});\n"
    s += f"\\filldraw[fill=white,draw={VD},line width=0.8pt] (3.0,1.65) circle ({f(X5['r2'])});\n"
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt,{FLECHE}] (1.45,0.75) -- (2.45,1.4);\n"
    s += noeud(1.45, 0.3, "1", "legN", "west") + noeud(3.52, 1.65, "2", LV, "west")
    s += notes(0, -0.35, [(r"bulle 1, à $6{,}0$ m : $5{,}0\ \mathrm{cm^3}$", "legN"),
                          (r"$P_1 = 1{,}62 \times 10^{5}$ Pa", "legG"),
                          (r"bulle 2, en surface : $8{,}0\ \mathrm{cm^3}$", LV),
                          (r"$P_2 = 1{,}013 \times 10^{5}$ Pa ; $P_1 V_1 = P_2 V_2$", "legG")], pas=0.45)
    return s


FIGURES["x5_corrige"] = fig(x5())

X6 = {"w1": 1.6}
X6["w2"] = round(X6["w1"] * X5["V2"] / X5["V1"], 2)
POINTS["x6"] = X6
FIGURES["x6_corrige"] = fig(boite_gaz(0, 10, 0.22, "à $6{,}0$ m", 4, w=X6["w1"])
                            + boite_gaz(2.3, 10, 0.22, "en surface", 4, w=X6["w2"])
                            + notes(0, -0.65, [("mêmes molécules, même vitesse ;", "legG"),
                                               (r"volume $\times 1{,}6$ : moins de molécules", LV),
                                               ("par unité de volume, chocs moins fréquents", LV)], pas=0.45))

X7 = {"PC": 1.415e5}
X7["h"] = (X7["PC"] - PATM) / (RHO_MER * G0)
POINTS["x7"] = X7
FIGURES["x7_corrige"] = fig(
    profondeur(EX["ech"], X7["h"], r"surface : $P_{\text{atm}} = 1\,013$ hPa", "legN",
               r"capteur : $P_C = 1\,415$ hPa", "legN", r"$h = 4{,}0$ m", LV, W=4.8, marge=0.5)
    + notes(0, -0.75, [(r"$h = \dfrac{P_C - P_{\text{atm}}}{\rho g}$", "legG"),
                       (r"$h = \dfrac{4{,}02 \times 10^{4}}{1\,025 \times 9{,}8} = 4{,}0$ m", LV)], pas=0.95))

FIGURES["x8_corrige"] = fig(
    plaques([{"L": X4["L"][0], "coul": OR, "depart": "haut", "nom": r"$\vec F_{\text{eau}}$", "stl": "legO", "ylab": -1.4,
              "titre": "eau\\\\$2{,}7 \\times 10^{5}$ N", "st": "legO"},
             {"L": X4["L"][1], "coul": OR, "depart": "bas", "nom": r"$\vec F_{\text{air}}$", "stl": "legO", "ylab": 1.0,
              "titre": "air du couloir\\\\$1{,}5 \\times 10^{5}$ N", "st": "legO"},
             {"L": X4["L"][2], "coul": VD, "depart": "centre", "nom": r"$\vec F$", "stl": LV, "ylab": -0.75,
              "titre": "bilan\\\\$1{,}2 \\times 10^{5}$ N", "st": LV}],
            EAU, True, titre_y=-2.85)
    + notes(0.1, -3.85, [("vitre vue de profil, eau au-dessus", "legG"),
                         ("forces opposées : on soustrait", LV),
                         (r"échelle : 1 cm pour $10^{5}$ N", "legG")], pas=0.45))
