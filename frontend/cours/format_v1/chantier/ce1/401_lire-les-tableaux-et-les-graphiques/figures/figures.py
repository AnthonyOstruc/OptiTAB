# -*- coding: utf-8 -*-
"""Figures « album » de la notion 401 « Lire les tableaux et les graphiques » (CE1), refonte du 23/11.
Tableaux à double entrée : la ligne lue en bleu, la colonne en violet, la case trouvée en vert.
Diagrammes en barres : une graduation = un vote ; le plus grand en vert, l’écart en rouge, les ajouts en orange."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
V = "otGreenDark"
R_ = "red!70!black"
CASE = 0.42


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    if x is None:
        x, y = LW[0] / 2, LB[0] - 0.2
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


LW = [0.0]
LB = [0.0]


def tab2(titre, lignes, colonnes, data, case=None, ligne=None, colonne=None, w0=2.4, w=1.6, h=0.8):
    """Tableau à double entrée. case = (i, j) en vert ; ligne = i surlignée en bleu ; colonne = j surlignée en violet."""
    o = ""
    nl, nc = len(lignes), len(colonnes)
    w0 = max(w0, 0.7 + 0.3 * max(len(x) for x in lignes), 0.6 + 0.24 * len(titre))
    w = max(w, 0.7 + 0.3 * max(len(x) for x in colonnes))
    LW[0] = w0 + nc * w
    LB[0] = -(nl + 1) * h
    for r in range(nl + 1):
        for c in range(nc + 1):
            x0 = 0 if c == 0 else w0 + (c - 1) * w
            x1 = w0 if c == 0 else x0 + w
            y1 = -r * h
            y0 = y1 - h
            f = "otSky" if (r == 0 or c == 0) else "white"
            if r >= 1 and c >= 1:
                if ligne is not None and r - 1 == ligne:
                    f = "colD!15"
                if colonne is not None and c - 1 == colonne:
                    f = "colG!15"
                if case is not None and (r - 1, c - 1) == tuple(case):
                    f = "otGreenDark!18"
            o += f"\\filldraw[fill={f},draw=otNavy,line width=0.8pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
            if r == 0 and c == 0:
                txt, st = titre, "petit,text=otNavy"
            elif r == 0:
                txt, st = colonnes[c - 1], "moy,text=" + ("colG" if colonne == c - 1 else "otNavy")
            elif c == 0:
                txt, st = lignes[r - 1], "moy,text=" + ("colD" if ligne == r - 1 else "otNavy")
            else:
                txt = str(data[r - 1][c - 1])
                st = "moy,text=" + (V if case is not None and (r - 1, c - 1) == tuple(case) else "otNavy")
            o += t((x0 + x1) / 2, (y0 + y1) / 2, txt, st + ",text height=0.36cm,text depth=0.1cm")
    return o


def diag(cats, vals, vmax=7, surl=(), ecart=None, ajout=None, noms=True, x0=0.0, y0=0.0, pas=2.2, larg=0.9, numeros=False, haut=True):
    o = ""
    L = len(cats) * pas + 0.2
    for k in range(vmax + 1):
        y = y0 + k * CASE
        o += f"\\draw[otMuted!40,line width=0.4pt] ({x0:.3f},{y:.3f}) -- ({x0 + L:.3f},{y:.3f});\n"
        o += t(x0 - 0.12, y, str(k), "petit,text=otNavy", "east")
    o += f"\\draw[otNavy,line width=1.2pt] ({x0:.3f},{y0 + vmax * CASE + 0.2:.3f}) -- ({x0:.3f},{y0:.3f}) -- ({x0 + L:.3f},{y0:.3f});\n"
    for i, (c, v) in enumerate(zip(cats, vals)):
        xc = x0 + 0.2 + i * pas + pas / 2 - 0.1
        col = V if i in surl else "colD"
        n = v + (ajout[1] if ajout and ajout[0] == i else 0)
        for k in range(n):
            cl = "colC" if k >= v else col
            o += f"\\filldraw[fill={cl}!35,draw={cl},line width=0.8pt] ({xc - larg / 2:.3f},{y0 + k * CASE:.3f}) rectangle ({xc + larg / 2:.3f},{y0 + (k + 1) * CASE:.3f});\n"
            if numeros:
                o += t(xc, y0 + (k + 0.5) * CASE, str(k + 1), f"petit,text={cl}")
        o += t(xc, y0 - 0.12, c if noms else "?", f"a,text height=0.34cm,text depth=0.1cm,text={col if noms else 'red!70!black'}", "north")
        if haut:
            o += t(xc, y0 + n * CASE + 0.08, str(n), f"a,fill=white,inner sep=0.5pt,text={col if not (ajout and ajout[0] == i) else 'colC!80!black'}", "south")
    if ecart:
        a, b = ecart
        xa = x0 + 0.2 + a * pas + pas / 2 - 0.1
        xb = x0 + 0.2 + b * pas + pas / 2 - 0.1
        ha, hb = vals[a] * CASE, vals[b] * CASE
        sg = 1 if xa > xb else -1
        xm = (xa + xb) / 2 if abs(a - b) == 1 else xb + sg * (larg / 2 + 0.3)
        o += f"\\draw[{R_},line width=1.0pt,dash pattern=on 3pt off 2pt] ({xa - sg * larg / 2:.3f},{y0 + ha:.3f}) -- ({xm:.3f},{y0 + ha:.3f});\n"
        o += f"\\draw[{R_},line width=1.6pt,<->,>={{Stealth[length=2mm]}}] ({xm:.3f},{y0 + hb:.3f}) -- ({xm:.3f},{y0 + ha:.3f});\n"
    return o


# ---------------------------------------------------------------- données
DEP_L, DEP_C, DEP = ["À pied", "À vélo"], ["Lundi", "Mardi"], [[8, 10], [5, 7]]
ACT, VOTES = ["Lecture", "Dessin", "Ballon"], [4, 3, 6]
BIB_L, BIB_C, BIB = ["BD", "Albums"], ["Équipe A", "Équipe B"], [[3, 5], [4, 2]]
GO_L, GO_C, GO = ["Fruit", "Gâteau"], ["Jeudi", "Vendredi"], [[6, 9], [4, 3]]       # cours
COUL, NCOUL = ["Rouge", "Bleu", "Vert"], [5, 2, 4]                                 # cours


def dep(**kw):
    return tab2("Déplacement", DEP_L, DEP_C, DEP, **kw)


# ====================================================================== cours
FIGURES["c_tableau"] = T(tab2("Goûter", GO_L, GO_C, GO), ["un tableau à double entrée :", "des lignes et des colonnes"], -2.05, "otNavy", x=None)
FIGURES["c_case"] = T(tab2("Goûter", GO_L, GO_C, GO, case=(0, 1), ligne=0, colonne=1), ["ligne Fruit, colonne Vendredi :", "la case 9"], -2.05, x=None)
FIGURES["c_colonne"] = T(tab2("Goûter", GO_L, GO_C, GO, colonne=0), ["toute la colonne Jeudi :", "6 + 4 = 10"], -2.05, "colG", x=None)
FIGURES["c_ligne"] = T(tab2("Goûter", GO_L, GO_C, GO, ligne=1), ["la ligne Gâteau :", "4 jeudi, 3 vendredi"], -2.05, "colD", x=None)
FIGURES["c_ecart"] = T(tab2("Goûter", GO_L, GO_C, GO, ligne=0), ["Fruit : 9 − 6 = 3", "de plus vendredi"], -2.05, R_, x=None)
FIGURES["c_graphique"] = T(diag(COUL, NCOUL, vmax=6), ["un diagramme en barres"], -0.75, "otNavy", 3.4)
FIGURES["c_graduation"] = T(diag(COUL, NCOUL, vmax=6, numeros=True, haut=False), ["une graduation = un vote"], -0.75, "otNavy", 3.4)
FIGURES["c_lire"] = T(diag(COUL, NCOUL, vmax=6, surl=(0,)), ["la plus haute : Rouge, 5"], -0.75, x=3.4)
FIGURES["c_total"] = T(diag(COUL, NCOUL, vmax=6), ["5 + 2 + 4 = 11 votes"], -0.75, x=3.4)
FIGURES["c_noms"] = tikz(diag(COUL, NCOUL, vmax=6, noms=False, pas=1.5, larg=0.8) + t(2.4, -0.75, "sans nom sous les barres :", "moy,text=red!70!black", "north")
                         + t(2.4, -1.37, "on ne sait pas qui gagne", "moy,text=red!70!black", "north"))

# ====================================================================== tableau des déplacements (5238, 5236, 5237, 5244, 5242)
D_EN = T(dep(), ["élèves à pied ou à vélo"], -2.05, "otNavy", x=None)
D_VM = T(dep(case=(1, 1), ligne=1, colonne=1), ["à vélo le mardi : 7"], -2.05, x=None)
D_LU = T(dep(colonne=0), ["lundi : 8 + 5 = 13"], -2.05, x=None)
D_MA = T(dep(colonne=1), ["mardi : 10 + 7 = 17"], -2.05, x=None)
D_VE = T(dep(ligne=1), ["à vélo : 5 lundi, 7 mardi :", "mardi, 7 − 5 = 2 de plus"], -2.05, x=None)
D_DI = T(dep(), ["17 − 13 = 4 de plus", "le mardi"], -2.05, x=None)
ORDRE = {"en": D_EN, "vm": D_VM, "lu": D_LU, "ma": D_MA, "ve": D_VE, "di": D_DI}
for k, seq in ((1, ["ve", "lu", "ma", "vm", "di"]), (2, ["vm", "lu", "ma", "ve", "di"]), (3, ["lu", "vm", "ma", "ve", "di"]), (9, ["ma", "lu", "vm", "ve", "di"])):
    FIGURES[f"en{k}"] = D_EN
    for q, cle in enumerate(seq, 1):
        FIGURES[f"ex{k}_q{q}"] = ORDRE[cle]
# 5244 : inventer deux questions
FIGURES["en8"] = D_EN
FIGURES["ex8_q1"] = T(dep(case=(1, 0), ligne=1, colonne=0), ["une seule case :", "à vélo lundi, 5"], -2.05, x=None)
FIGURES["ex8_q2"] = T(dep(colonne=1), ["une addition :", "mardi, 10 + 7 = 17"], -2.05, x=None)
FIGURES["ex8_q3"] = D_MA
FIGURES["ex8_q4"] = D_VE
FIGURES["ex8_q5"] = D_DI

# ====================================================================== votes (5241, 5240, 5239, 5243)
V_EN = T(diag(ACT, VOTES), ["les votes"], -0.75, "otNavy", 3.4)
V_EC = T(diag(ACT, VOTES, ecart=(2, 1)), ["Ballon − Dessin :", "6 − 3 = 3 votes"], -0.75, R_, 3.4)
V_TO = T(diag(ACT, VOTES), ["4 + 3 + 6 = 13 personnes"], -0.75, x=3.4)
V_MX = T(diag(ACT, VOTES, surl=(2,)), ["Ballon : 6 votes,", "Dessin : 3 votes"], -0.75, x=3.4)
V_LE = T(diag(ACT, VOTES, surl=(0,)), ["Lecture : 4 votes"], -0.75, x=3.4)
V_NO = T(diag(ACT, VOTES, ajout=(1, 2)), ["Dessin : 3 + 2 = 5,", "total : 13 + 2 = 15 votes"], -0.75, x=3.4)
VO = {"ec": V_EC, "to": V_TO, "mx": V_MX, "le": V_LE, "no": V_NO}
for k, seq in ((4, ["ec", "to", "mx", "le", "no"]), (5, ["to", "mx", "ec", "le", "no"]), (6, ["mx", "to", "ec", "le", "no"])):
    FIGURES[f"en{k}"] = V_EN
    for q, cle in enumerate(seq, 1):
        FIGURES[f"ex{k}_q{q}"] = VO[cle]
# 5243 : des barres sans noms
FIGURES["en7"] = tikz(diag(ACT, VOTES, noms=False, pas=1.3, larg=0.7) + t(2.0, -0.75, "sans noms", "a,text=red!70!black", "north")
                      + diag(ACT, VOTES, x0=5.0, pas=1.3, larg=0.7).replace("{Lecture}", "{Lect.}").replace("{Dessin}", "{Dess.}").replace("{Ballon}", "{Ball.}")
                      + t(7.0, -0.75, "complet", "a,text=otNavy", "north"))
FIGURES["ex7_q1"] = T(diag(ACT, VOTES, noms=False), ["qui a 6 votes ?", "il manque les noms"], -0.75, R_, 3.4)
FIGURES["ex7_q2"] = V_TO
FIGURES["ex7_q3"] = V_EC
FIGURES["ex7_q4"] = V_LE
FIGURES["ex7_q5"] = V_NO

# ====================================================================== 6600 : bibliothèque
def bib(**kw):
    return tab2("Livre", BIB_L, BIB_C, BIB, w=2.0, **kw)


FIGURES["en10"] = T(bib(), ["14 élèves, un livre chacun"], -2.05, "otNavy", x=None)
FIGURES["ex10_q1"] = T(bib(case=(0, 1), ligne=0, colonne=1), ["BD, équipe B : 5"], -2.05, x=None)
FIGURES["ex10_q2"] = T(bib(case=(1, 0), ligne=1, colonne=0), ["albums, équipe A : 4"], -2.05, x=None)
FIGURES["ex10_q3"] = T(bib(colonne=0), ["équipe A : 3 + 4 = 7"], -2.05, "colG", x=None)
FIGURES["ex10_q4"] = T(bib(colonne=1), ["équipe B : 5 + 2 = 7"], -2.05, "colG", x=None)
FIGURES["ex10_q5"] = T(bib(ligne=0), ["BD : 3 pour A, 5 pour B :", "B, 5 − 3 = 2 de plus"], -2.05, x=None)
