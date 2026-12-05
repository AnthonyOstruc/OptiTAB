# -*- coding: utf-8 -*-
r"""Figures du quiz « États et changements d'état de la matière » (physique-chimie 3e, notion 516).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Modèle particulaire et courbes repris du cours (../../figures/figures.py : boite, courbe). Courbe de chauffage de l'eau
(c3) à l'échelle d'un chauffage régulier (durées proportionnelles aux énergies reçues) ; aires des liquides du schéma a1
égales ; volumes de c4 à l'échelle. Valeurs relues par verif_quiz.py (DONNEES). Énoncés sans vert ; largeur ≤ 6,9 cm ;
aucun texte posé sur un trait. Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig516_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
recipient = _cours.boite


def courbe(*a, **k):
    """Axe pgfplots du cours, sans son tikzpicture (pour ajouter des notes autour)."""
    s = _cours.courbe(*a, **k)
    debut, fin = "\\begin{tikzpicture}\n", "\\end{tikzpicture}"
    assert s.startswith(debut) and s.endswith(fin)
    return s[len(debut):-len(fin)]

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"

# Données relues par verif_quiz.py
DONNEES = {
    "a1": {"V": 250, "verre": (0.8, 1.5), "bol": (2.4, 0.5)},           # largeur × hauteur du liquide (cm) : même aire
    "c1": [(0, 35), (5, 15), (14, 15), (20, 3)],                          # refroidissement d'un liquide inconnu
    "c2": [(0, 84), (4, 120), (12, 120), (14, 138)],                      # chauffage d'un solide blanc
    "eau": {"c_glace": 2.1, "L_fus": 334, "c_eau": 4.18, "L_vap": 2257, "c_vap": 2.0, "t0": -30, "t1": 130, "duree": 40},
    "c4": {"m": 120, "dilat": 1.09},
    "c5": {"V": 600, "dilat": 1.09},
    "azote": {"fusion": -210, "ebullition": -196, "masse_L": 808, "V_gaz_L": 700, "V_verse": 0.25, "cuisine": 20},
}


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


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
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


def vchaine(items, ops, larg=4.0, dy=1.15):
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches vertes, opération à droite."""
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, vert=(k == len(items) - 1))
    for k, op in enumerate(ops):
        y0, y1 = -dy * k - 0.32, -dy * (k + 1) + 0.32
        s += fleche(0, y0, 0, y1, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
        s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def coche(x, y):
    return (f"\\draw[{VD},line width=1.2pt,line join=round] ({f(x - .11)},{f(y + .01)}) -- ({f(x - .03)},{f(y - .08)}) "
            f"-- ({f(x + .12)},{f(y + .13)});\n")


def croix(x, y):
    return (f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y - .09)}) -- ({f(x + .09)},{f(y + .09)});\n"
            f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y + .09)}) -- ({f(x + .09)},{f(y - .09)});\n")


def verdicts(lignes, dy=0.56):
    s = ""
    for k, (t, ok) in enumerate(lignes):
        y = -dy * k
        s += (coche if ok else croix)(0, y)
        s += noeud(0.3, y, t, LV if ok else LO, "west")
    return s


def bille(x, y, r=0.09):
    return f"\\shade[ball color=otNavy!55] ({f(x)},{f(y)}) circle ({r});\n"


# ====================================================================== QUIZ 1 : états et modèle particulaire
def a1():
    A = DONNEES["a1"]
    (wv, hv), (wb, hb) = A["verre"], A["bol"]
    s = f"\\fill[cyan!22] (0.04,0.04) rectangle ({f(wv - 0.04)},{f(hv)});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] (0.04,{f(hv)}) -- ({f(wv - 0.04)},{f(hv)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (0,2.0) -- (0,0) -- ({f(wv)},0) -- ({f(wv)},2.0);\n"
    x0 = 2.6
    s += f"\\fill[cyan!22] ({f(x0 + 0.04)},0.04) rectangle ({f(x0 + wb - 0.04)},{f(hb)});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] ({f(x0 + 0.04)},{f(hb)}) -- ({f(x0 + wb - 0.04)},{f(hb)});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({f(x0)},0.8) -- ({f(x0)},0) -- ({f(x0 + wb)},0) -- ({f(x0 + wb)},0.8);\n"
    s += fleche(1.1, 1.25, 2.4, 1.25) + noeud(1.75, 1.35, "on verse", LN, "south")
    s += noeud(wv / 2, -0.08, "$250$ mL", "leg", "north") + noeud(x0 + wb / 2, -0.08, "$250$ mL", "leg", "north")
    s += notes(-0.1, -0.6, [("même volume : $250$ mL ;", LV), ("la forme change : celle du récipient.", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()

PARFUM = [(1.2, 0.35), (1.9, 0.9), (0.6, 1.25), (2.7, 0.4), (3.3, 1.5), (1.4, 1.9), (4.1, 0.7), (2.4, 1.75), (3.8, 1.95),
          (0.4, 2.0), (3.1, 0.95), (4.2, 1.55), (2.0, 0.3), (1.0, 0.8)]


def a2():
    s = "\\draw[otInk!70,line width=0.8pt] (0,0) rectangle (4.6,2.4);\n"
    s += "\\filldraw[fill=otOrange!15,draw=otInk!70,line width=0.6pt,rounded corners=1.5pt] (0.18,0.04) rectangle (0.5,0.5);\n"
    s += "\\draw[otInk!70,line width=0.6pt] (0.27,0.5) -- (0.27,0.62) -- (0.41,0.62) -- (0.41,0.5);\n"
    for x, y in PARFUM:
        s += f"\\fill[{OR}] ({f(x)},{f(y)}) circle (0.06);\n"
    s += noeud(2.3, -0.08, "pièce fermée, flacon ouvert", LG, "north")
    s += notes(-0.1, -0.6, [("le parfum gazeux (points orange) occupe", LV), ("tout l’espace disponible de la pièce.", LV)])
    return fig(s)


FIGURES["a2_corrige"] = a2()

_t, _w, _b = tableau([["propriété", "le modèle"],
                      ["gaz :\\\\compressible", "particules éloignées,\\\\du vide entre elles"],
                      ["solide :\\\\forme propre", "particules rangées,\\\\qui vibrent sur place"],
                      ["liquide : forme\\\\du récipient", "particules qui\\\\glissent"],
                      ["liquide : presque\\\\incompressible", "particules qui\\\\se touchent déjà"]],
                     [3.1, 3.7], h=0.92, verts={(i, 1) for i in range(1, 5)})
FIGURES["a3_corrige"] = fig(_t)

BALLON_AVANT = [(-0.45, 0.35), (0.3, 0.55), (-0.1, -0.1), (0.55, -0.2), (-0.6, -0.35), (0.05, 0.75), (-0.25, -0.65),
                (0.35, -0.6)]
BALLON_APRES = BALLON_AVANT + [(-0.7, 0.05), (0.7, 0.2), (-0.3, 0.7), (0.25, 0.1), (-0.15, 0.35), (0.65, -0.45),
                               (-0.5, -0.65), (0.0, -0.4)]
R_BALLON = 0.95


def ballon(cx, cy, pts, titre, st="leg", vert=False):
    s = f"\\draw[{VD if vert else 'otInk!70'},line width=0.8pt,fill=otInk!3] ({f(cx)},{f(cy)}) circle ({R_BALLON});\n"
    s += f"\\draw[otInk!70,line width=0.7pt] ({f(cx + R_BALLON)},{f(cy - 0.08)}) -- ({f(cx + R_BALLON + 0.25)},{f(cy - 0.08)});\n"
    s += f"\\draw[otInk!70,line width=0.7pt] ({f(cx + R_BALLON)},{f(cy + 0.08)}) -- ({f(cx + R_BALLON + 0.25)},{f(cy + 0.08)});\n"
    for x, y in pts:
        s += bille(cx + x, cy + y)
    s += noeud(cx, cy - R_BALLON - 0.1, titre, st, "north")
    return s


def a4(corrige):
    if not corrige:
        s = ballon(1.0, 1.0, BALLON_AVANT, "avant de pomper")
        s += fleche(3.05, 1.0, 2.3, 1.0) + noeud(3.1, 1.0, "air ajouté\\\\par la pompe", LN, "west")
        return fig(s)
    s = ballon(1.0, 1.0, BALLON_AVANT, "avant :\\\\$8$ particules")
    s += ballon(4.0, 1.0, BALLON_APRES, "après :\\\\$16$ particules", LV, vert=True)
    s += notes(-0.1, -1.0, [("plus de particules, plus rapprochées,", LV), ("toujours en désordre : c’est un gaz.", LV)])
    return fig(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)

FIGURES["a5_corrige"] = fig(verdicts([("glaçon : molécules qui vibrent sur place", True),
                                      ("vapeur : molécules plus grosses : faux", False),
                                      ("gaz : particules dans tout le récipient", True),
                                      ("liquide : particules éloignées : faux", False),
                                      ("glace, eau, vapeur : mêmes molécules", True)]))


# ====================================================================== QUIZ 2 : les six changements d'état
def deux_etats(y, a, b, nom, endo, vert=True, gap=4.9):
    s = f"\\node[etat] at (0,{f(y)}) {{{a}}};\n\\node[etat] at ({f(gap)},{f(y)}) {{{b}}};\n"
    s += fleche(1.05, y, gap - 1.05, y, "flR" if endo else "flB")
    s += noeud(gap / 2, y + 0.1, nom, LV if vert else LN, "south")
    return s


def b1():
    s = deux_etats(0, "liquide", "solide", "solidification", False)
    s += noeud(2.45, -0.1, "on refroidit", "legB", "north")
    s += notes(-0.95, -0.75, [("L’étain liquide refroidit dans le moule", LV), ("et devient solide : solidification.", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()

_t, _w, _b = tableau([["situation", "changement\\\\d’état"],
                      ["buée sur\\\\les lunettes", "liquéfaction\\\\(g → l)"],
                      ["naphtaline\\\\qui disparaît", "sublimation\\\\(s → g)"],
                      ["glace sur les\\\\parois", "condensation\\\\(g → s)"],
                      ["bonhomme de\\\\neige qui fond", "fusion\\\\(s → l)"]],
                     [3.0, 3.0], h=0.95, verts={(i, 1) for i in range(1, 5)})
FIGURES["b2_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("s : solide ; l : liquide ; g : gaz", LG)]))


def b3():
    s = deux_etats(0, "gaz", "liquide", "liquéfaction", False)
    s += deux_etats(-1.3, "gaz", "solide", "condensation", False)
    s += notes(-0.95, -1.95, [("Buée : gaz → liquide, liquéfaction ;", LO),
                              ("« condensation » est réservé au", LO), ("passage gaz → solide (le givre).", LO)])
    return fig(s)


FIGURES["b3_corrige"] = b3()

_t, _w, _b = tableau([["changement", "sens", "il faut…"],
                      ["fusion", "s → l", "chauffer"],
                      ["solidification", "l → s", "refroidir"],
                      ["vaporisation", "l → g", "chauffer"],
                      ["liquéfaction", "g → l", "refroidir"],
                      ["sublimation", "s → g", "chauffer"]],
                     [2.7, 1.4, 2.0], h=0.52, verts={(1, 2), (3, 2), (5, 2)}, oranges={(2, 2), (4, 2)})
FIGURES["b4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("vers le gaz : il faut chauffer,", LV), ("le corps reçoit de l’énergie.", LV)]))


def b5():
    s = "\\fill[cyan!22] (0.04,0.04) rectangle (2.16,1.0);\n\\draw[cyan!50!black,line width=0.6pt] (0.04,1.0) -- (2.16,1.0);\n"
    for x, y, r in ((0.35, 0.25, .07), (0.8, 0.55, .09), (1.3, 0.2, .06), (1.7, 0.7, .08), (0.55, 0.8, .06), (1.15, 0.6, .07),
                    (1.9, 0.3, .07)):
        s += f"\\draw[otNavy,fill=white,line width=0.5pt] ({f(x)},{f(y)}) circle ({r});\n"
    s += "\\draw[otInk!70,line width=0.9pt] (0,1.3) -- (0,0) -- (2.2,0) -- (2.2,1.3);\n"
    s += "\\draw[otInk!70,line width=1.4pt] (2.2,1.15) -- (2.9,1.25);\n"
    for x in (0.5, 1.1, 1.7):
        s += fleche(x, -0.55, x, -0.12, "flR")
    s += noeud(1.1, -0.6, "casserole :\\\\ébullition", LV, "north")
    s += "\\fill[cyan!22] (3.94,0.04) rectangle (4.76,0.75);\n\\draw[cyan!50!black,line width=0.6pt] (3.94,0.75) -- (4.76,0.75);\n"
    s += "\\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (3.94,1.3) -- (4.76,1.3);\n"
    s += "\\draw[otInk!70,line width=0.9pt] (3.9,1.7) -- (3.9,0) -- (4.8,0) -- (4.8,1.7);\n"
    s += fleche(5.0, 1.3, 5.0, 0.8) + noeud(5.08, 1.05, "niveau\\\\qui baisse", "legG", "west")
    s += noeud(4.35, -0.6, "verre :\\\\évaporation", LV, "north")
    s += notes(-0.1, -1.55, [("ébullition : des bulles dans tout", LV), ("le liquide, à $100$ °C ;", LV),
                             ("évaporation : lente, à la surface,", LV), ("à $20$ °C.", LV)])
    return fig(s)


FIGURES["b5_corrige"] = b5()


# ====================================================================== QUIZ 3 : corps pur, mélange, conservation
def c1(corrige):
    pts = DONNEES["c1"]
    extra = ""
    s = ""
    if corrige:
        extra = ("\\addplot[otGreenDark,line width=2.2pt] coordinates {(5,15) (14,15)};\n"
                 "\\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,15) -- (axis cs:5,15);\n")
        s = notes(-0.4, -1.2, [("palier à $15$ °C, de $t = 5$ à $t = 14$ min :", LV),
                               ("solidification d’un corps pur ;", LV), ("avant : liquide ; après : solide.", LV)])
    return fig(courbe([(pts, "blue!65!black", "1.3pt")], 20, 0, 38, "0,2,...,20", "0,5,...,35", extra=extra) + s)


FIGURES["c1_enonce"] = c1(False)
FIGURES["c1_corrige"] = c1(True)


def c2(corrige):
    pts = DONNEES["c2"]
    extra = ""
    s = ""
    if corrige:
        extra = ("\\addplot[otGreenDark,line width=2.2pt] coordinates {(4,120) (12,120)};\n"
                 "\\draw[otGreenDark,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:4,128) -- (axis cs:12,128);\n"
                 "\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:4,80) -- (axis cs:4,120);\n"
                 "\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:12,80) -- (axis cs:12,120);\n")
        s = notes(-0.4, -1.2, [("palier à $120$ °C, de $t = 4$ à $t = 12$ min :", LV),
                               ("la fusion dure $12 - 4 = 8$ min.", LV)])
    return fig(courbe([(pts, "red!70!black", "1.3pt")], 14, 80, 145, "0,2,...,14", "80,90,...,140", extra=extra) + s)


FIGURES["c2_enonce"] = c2(False)
FIGURES["c2_corrige"] = c2(True)


def chauffage_eau():
    """Points (t, θ) d'un chauffage régulier de 1 g de glace de −30 °C à 130 °C, durées ∝ énergies reçues."""
    E = DONNEES["eau"]
    q = [E["c_glace"] * (0 - E["t0"]), E["L_fus"], E["c_eau"] * 100, E["L_vap"], E["c_vap"] * (E["t1"] - 100)]
    k = E["duree"] / sum(q)
    t, pts = 0.0, [(0.0, E["t0"])]
    for dq, th in zip(q, (0, 0, 100, 100, E["t1"])):
        t += dq * k
        pts.append((round(t, 2), th))
    return pts


C3 = chauffage_eau()


def c3():
    p = C3
    reperes = [(3.4, -24, 1), ((p[1][0] + p[2][0]) / 2, 12, 2), ((p[2][0] + p[3][0]) / 2 - 2.6, 55, 3),
               ((p[3][0] + p[4][0]) / 2, 112, 4), (p[5][0] - 2.2, 124, 5)]
    extra = "".join(f"\\node[num,draw=otGreenDark,text=otGreenDark] at (axis cs:{x:.2f},{y}) {{{n}}};\n" for x, y, n in reperes)
    s = courbe([(p, "red!70!black", "1.3pt")], 40, -40, 140, "0,10,...,40", "-40,-20,...,120", extra=extra)
    s += notes(-0.4, -1.2, [("1 : la glace se réchauffe ;", LV), ("2 : fusion à $0$ °C (palier) ;", LV),
                            ("3 : l’eau liquide se réchauffe ;", LV), ("4 : ébullition à $100$ °C (palier) ;", LV),
                            ("5 : la vapeur se réchauffe.", LV)])
    return fig(s)


FIGURES["c3_corrige"] = c3()


def c4():
    D = DONNEES["c4"]
    vg, ve = D["m"] * D["dilat"], D["m"]
    ech = 0.014                       # cm par mL
    s = ""
    for x, v, fond, nom in ((0.0, vg, "cyan!8", "glace"), (2.6, ve, "cyan!22", "eau liquide")):
        h = v * ech
        s += f"\\fill[{fond}] ({f(x)},0) rectangle ({f(x + 1.2)},{f(h)});\n"
        s += f"\\draw[cyan!50!black,line width=0.7pt] ({f(x)},0) rectangle ({f(x + 1.2)},{f(h)});\n"
        s += noeud(x + 0.6, h + 0.08, f"${('%g' % v).replace('.', '{,}')}$ mL", "leg", "south")
        s += noeud(x + 0.6, -0.08, nom, "leg", "north")
    s += fleche(1.4, 0.9, 2.4, 0.9) + noeud(1.9, 1.0, "fusion", LN, "south")
    s += notes(-0.1, -0.6, [("masse : $120$ g avant et après ;", LV),
                            ("volume : $130{,}8$ mL, puis $120$ mL.", LV)])
    return fig(s)


FIGURES["c4_corrige"] = c4()

FIGURES["c5_corrige"] = fig(vchaine(["$V_{\\text{eau}} = 600$ mL", "$V_{\\text{glace}} = 600 \\times 1{,}09 = 654$ mL"],
                                    ["$\\times\\, 1{,}09$"], larg=4.9)
                            + notes(-2.45, -1.65, [("la masse reste $600$ g ;", LV), ("le volume augmente.", LV)]))


# ====================================================================== ÉPREUVE : la glace minute du chef Hugo
AZ = DONNEES["azote"]
_t, _w, _b = tableau([["azote (corps pur)", "valeur"],
                      ["fusion", "$-210$ °C"],
                      ["ébullition", "$-196$ °C"],
                      ["masse de $1{,}0$ L\\\\d’azote liquide", "$808$ g"],
                      ["gaz obtenu à $20$ °C avec\\\\$1{,}0$ L d’azote liquide", "environ\\\\$700$ L"]],
                     [4.2, 2.0], h=0.95)
FIGURES["x_contexte"] = fig(_t)

_t, _w, _b = tableau([["état", "forme propre", "volume propre"],
                      ["solide", "oui", "oui"],
                      ["liquide", "non", "oui"],
                      ["gaz", "non", "non"]],
                     [1.6, 2.55, 2.75], h=0.56, verts={(2, 0), (2, 1), (2, 2)})
FIGURES["x1_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("l’azote liquide prend la forme du", LV),
                                                         ("récipient et garde son volume.", LV)]))

FIGURES["x3_corrige"] = fig(recipient(0, "gaz") + notes(2.15, 1.75, [("azote gazeux :", LV), ("particules éloignées", LV),
                                                                      ("et désordonnées, qui", LV), ("se déplacent dans", LV),
                                                                      ("toute la cuisine.", LV)], pas=0.42))

_t, _w, _b = tableau([["ce qui se passe", "changement\\\\d’état"],
                      ["l’azote liquide\\\\devient gaz", "vaporisation"],
                      ["la crème durcit", "solidification"],
                      ["givre sur le bol", "condensation"],
                      ["la glace fond\\\\en bouche", "fusion"]],
                     [3.2, 2.9], h=0.92, verts={(i, 1) for i in range(1, 5)})
FIGURES["x4_corrige"] = fig(_t)


def x4():
    s = "\\begin{scope}\\clip (0,1.0) arc (180:360:1.2 and 0.9) -- cycle;\n\\fill[cyan!12] (0,0) rectangle (2.4,0.75);\n\\end{scope}\n"
    s += "\\draw[otInk!70,line width=0.9pt] (0,1.0) arc (180:360:1.2 and 0.9);\n"
    for x, y, r in ((0.5, 1.35, .3), (0.95, 1.55, .35), (1.45, 1.45, .32), (1.85, 1.3, .25), (1.2, 1.85, .28), (0.7, 1.8, .22)):
        s += f"\\fill[otInk!12] ({f(x)},{f(y)}) circle ({r});\n"
    s += noeud(2.65, 1.6, "nuage blanc :\\\\gouttelettes d’eau", LV, "west")
    s += noeud(2.65, 0.55, "azote gazeux :\\\\invisible", LN, "west")
    s += notes(-0.1, -0.15, [("La vapeur d’eau de l’air, refroidie,", LV),
                             ("forme de fines gouttelettes : on les", LV), ("voit, pas l’azote gazeux.", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x4()

T0, T1, ECH = -220, -186, 0.18           # axe des températures de l'azote (cm par °C)


def axe_azote(points):
    """Axe −220 → −186 °C, zones solide / liquide / gaz ; points = [(θ, texte, juste ?)]."""
    X = lambda th: (th - T0) * ECH  # noqa: E731
    s = f"\\fill[otNavy!10] (0,0) rectangle ({f(X(AZ['fusion']))},0.45);\n"
    s += f"\\fill[cyan!18] ({f(X(AZ['fusion']))},0) rectangle ({f(X(AZ['ebullition']))},0.45);\n"
    s += f"\\fill[otOrange!10] ({f(X(AZ['ebullition']))},0) rectangle ({f(X(T1))},0.45);\n"
    s += f"\\draw[otInk,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f(X(T1) + 0.3)},0);\n"
    s += noeud(X(AZ["fusion"]) / 2, 0.225, "solide", "leg")
    s += noeud((X(AZ["fusion"]) + X(AZ["ebullition"])) / 2, 0.225, "liquide", "leg")
    s += noeud((X(AZ["ebullition"]) + X(T1)) / 2, 0.225, "gaz", "leg")
    for th in (AZ["fusion"], AZ["ebullition"]):
        s += f"\\draw[otInk,line width=0.6pt] ({f(X(th))},0.45) -- ({f(X(th))},-0.08);\n"
        s += noeud(X(th), -0.1, f"${th}$", "legG", "north")
    s += noeud(X(T1) + 0.3, -0.1, "°C", "legG", "north")
    for th, t, ok in points:
        col = VD if ok else OR
        s += f"\\draw[{col},line width=0.8pt] ({f(X(th))},0.45) -- ({f(X(th))},0.7);\n"
        s += f"\\fill[{col}] ({f(X(th))},0.7) circle (0.06);\n"
        s += noeud(X(th), 0.8, t, LV if ok else LO, "south")
    return s


FIGURES["x5_corrige"] = fig(axe_azote([(-200, "$-200$ °C :\\\\liquide", True)])
                            + notes(-0.1, -0.6, [("$-210 < -200 < -196$ : entre la fusion et", LV),
                                                 ("l’ébullition, l’azote est liquide.", LV)]))

FIGURES["x6_corrige"] = fig(axe_azote([(-215, "$-215$ °C :\\\\solide", True), (-205, "$-205$ °C :\\\\liquide", True),
                                       (-196, "liquide\\\\+ gaz", True)])
                            + notes(-0.1, -0.6, [("$-100$ °C est au-dessus de $-196$ °C :", LO),
                                                 ("gaz, pas liquide ;", LO), ("ébullition : palier, la température", LO),
                                                 ("reste à $-196$ °C, elle ne monte pas.", LO)]))

FIGURES["x7_corrige"] = fig(vchaine(["$1{,}0$ L d’azote liquide : $808$ g",
                                     "$0{,}25$ L : $0{,}25 \\times 808 = 202$ g",
                                     "azote gazeux : $202$ g"],
                                    ["$\\times\\, 0{,}25$", "masse conservée"], larg=5.3))


def x8():
    s = "\\draw[otInk!70,line width=0.8pt] (0,1.0) -- (0,0) -- (1.0,0) -- (1.0,1.0);\n"
    liq = [(0.15, 0.13), (0.42, 0.14), (0.7, 0.12), (0.86, 0.38), (0.28, 0.38), (0.57, 0.4), (0.14, 0.64), (0.43, 0.66),
           (0.72, 0.63), (0.3, 0.9)]
    gaz = [(1.75, 0.3), (2.5, 1.45), (3.3, 0.55), (4.2, 1.2), (2.2, 0.9), (3.8, 0.25), (4.55, 0.6), (2.95, 1.25),
           (1.85, 1.5), (3.6, 1.6)]
    for x, y in liq + gaz:
        s += bille(x, y)
    s += "\\draw[otGreenDark,line width=0.8pt] (1.5,1.9) -- (1.5,0) -- (4.8,0) -- (4.8,1.9);\n"
    s += noeud(0.5, -0.08, "liquide :\\\\$0{,}25$ L", "leg", "north")
    s += noeud(3.15, -0.08, "gaz : environ $175$ L", LV, "north")
    s += notes(-0.1, -1.05, [("même nombre de particules : $202$ g ;", LV), ("elles sont seulement très éloignées.", LV),
                             ("(volumes non à l’échelle)", LG)])
    return fig(s)


FIGURES["x8_corrige"] = x8()
