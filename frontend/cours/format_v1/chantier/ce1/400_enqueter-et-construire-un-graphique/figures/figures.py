# -*- coding: utf-8 -*-
"""Figures « album » de la notion 400 « Enquêter et construire un graphique » (CE1), refonte du 23/11.
Chaque réponse a sa couleur, la même partout : relevé (étiquettes), tableau de marques, tableau d’effectifs,
diagramme en barres à cases (une case = une personne). Le plus fréquent en vert, l’écart en rouge."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403
from album_ce1 import _f  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
TOLERE = {n: "petits numéros au centre des cases du diagramme, vérifiés à l’œil" for n in ("c_diagramme", "ex2_q3", "ex7_q1")}
V = "otGreenDark"
R_ = "red!70!black"
CASE = 0.42

ACT = ["Lecture", "Dessin", "Ballon"]
N_ACT = [4, 3, 5]
RELEVE = ["Lecture", "Ballon", "Dessin", "Ballon", "Lecture", "Dessin", "Lecture", "Ballon", "Dessin", "Ballon", "Lecture", "Ballon"]
FRUITS = ["Pomme", "Poire", "Banane"]
N_FR = [6, 4, 3]
TRANS = ["À pied", "Vélo", "Bus"]
N_TR = [4, 0, 4]
COURS_C = ["Rouge", "Bleu", "Vert"]
N_CO = [3, 5, 2]
COL = {"Lecture": "colD", "Dessin": "colG", "Ballon": "colC", "Pomme": "red!70!black", "Poire": "otGreenDark", "Banane": "otOrange!85!black",
       "À pied": "colD", "Vélo": "colG", "Bus": "colC", "Rouge": "red!70!black", "Bleu": "colD", "Vert": "otGreenDark"}


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def releve(mots, par_ligne=4, w=1.75, h=0.6, x0=0.0, y0=0.0):
    o = ""
    for k, m in enumerate(mots):
        cx = x0 + (k % par_ligne) * (w + 0.15) + w / 2
        cy = y0 - (k // par_ligne) * (h + 0.15)
        c = COL[m]
        o += f"\\filldraw[fill={c}!12,draw={c},line width=0.9pt,rounded corners=3pt] ({cx - w / 2:.3f},{cy - h / 2:.3f}) rectangle ({cx + w / 2:.3f},{cy + h / 2:.3f});\n"
        o += t(cx, cy, m, f"petit,text={c}")
    return o


def tableau(cats, valeurs, titre="Effectif", marques=False, vides=False, total=None, x0=0.0, y0=0.0, w1=2.2, w2=2.6, h=0.62, surl=None):
    """Tableau à 2 colonnes : catégorie | effectif (ou marques). vides : cases à remplir ; total : ligne finale."""
    lignes = [("Choix", titre)] + [(c, ("" if vides else (" ".join(["I"] * v) if marques else str(v)))) for c, v in zip(cats, valeurs)]
    if total is not None:
        lignes.append(("Total", str(total)))
    o = ""
    for k, (a, b) in enumerate(lignes):
        y = y0 - k * h
        entete = k == 0
        tot = total is not None and k == len(lignes) - 1
        f = "otSky" if entete else ("otGreenDark!10" if tot else "white")
        o += f"\\filldraw[fill={f},draw=otNavy,line width=0.8pt] ({x0:.3f},{y - h:.3f}) rectangle ({x0 + w1:.3f},{y:.3f});\n"
        o += f"\\filldraw[fill={f},draw=otNavy,line width=0.8pt] ({x0 + w1:.3f},{y - h:.3f}) rectangle ({x0 + w1 + w2:.3f},{y:.3f});\n"
        ca = "otNavy" if (entete or tot) else COL.get(a, "otNavy")
        cb = V if (surl is not None and k - 1 == surl) or tot else ("otNavy" if entete else ca)
        o += t(x0 + w1 / 2, y - h / 2, a, f"a,text={ca}") + (t(x0 + w1 + w2 / 2, y - h / 2, b, f"a,text={cb}") if b else "")
    return o


def diagramme(cats, valeurs, vmax=6, surl=(), ecart=None, valeurs_haut=True, faux=None, x0=0.0, y0=0.0, pas=2.0, larg=1.0, numeros=False):
    """Diagramme en barres à cases : axe gradué de 0 à vmax, une case par personne."""
    o = ""
    L = len(cats) * pas + 0.2
    for k in range(vmax + 1):
        y = y0 + k * CASE
        o += f"\\draw[otMuted!40,line width=0.4pt] ({x0:.3f},{y:.3f}) -- ({x0 + L:.3f},{y:.3f});\n"
        o += t(x0 - 0.12, y, str(k), "petit,text=otNavy", "east")
    o += f"\\draw[otNavy,line width=1.2pt] ({x0:.3f},{y0 + vmax * CASE + 0.2:.3f}) -- ({x0:.3f},{y0:.3f}) -- ({x0 + L:.3f},{y0:.3f});\n"
    for i, (c, v) in enumerate(zip(cats, valeurs)):
        xc = x0 + 0.2 + i * pas + pas / 2 - 0.1
        col = V if i in surl else COL[c]
        hv = v if faux is None or i not in faux else faux[i]
        for k in range(hv):
            o += f"\\filldraw[fill={col}!35,draw={col},line width=0.8pt] ({xc - larg / 2:.3f},{y0 + k * CASE:.3f}) rectangle ({xc + larg / 2:.3f},{y0 + (k + 1) * CASE:.3f});\n"
            if numeros:
                o += t(xc, y0 + (k + 0.5) * CASE, str(k + 1), f"petit,text={col},font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont")
        o += t(xc, y0 - 0.12, c, f"a,text height=0.34cm,text depth=0.1cm,text={COL[c] if i not in surl else V}", "north")
        if valeurs_haut:
            o += t(xc, y0 + hv * CASE + 0.08, str(hv), f"a,text={col},fill=white,inner sep=0.5pt", "south")
    if ecart:
        a, b = ecart
        xa = x0 + 0.2 + a * pas + pas / 2 - 0.1
        xb = x0 + 0.2 + b * pas + pas / 2 - 0.1
        ha, hb = valeurs[a] * CASE, valeurs[b] * CASE
        xm = xb + larg / 2 + 0.2
        o += f"\\draw[{R_},line width=1.0pt,dash pattern=on 3pt off 2pt] ({xa + larg / 2:.3f},{y0 + ha:.3f}) -- ({xm + 0.1:.3f},{y0 + ha:.3f});\n"
        o += f"\\draw[{R_},line width=1.6pt,<->,>={{Stealth[length=2mm]}}] ({xm:.3f},{y0 + hb:.3f}) -- ({xm:.3f},{y0 + ha:.3f});\n"
    return o


def egalite(vals, total, cats):
    """Carte « 4 + 3 + 5 = 12 » avec les couleurs des catégories."""
    txt = " + ".join(str(v) for v in vals) + f" = {total}"
    return carte(2.6, 0, txt, 5.2, 0.9, V, "moy,text=otGreenDark", 12, epais=1.3)


def bulle_q(x, y, txt, w=6.4, h=1.45):
    return bulle(x, y, txt, w=w, h=h)


# ====================================================================== cours (exemple : couleur préférée, 10 personnes : 3, 5, 2)
RELEVE_C = ["Bleu", "Rouge", "Bleu", "Vert", "Bleu", "Rouge", "Bleu", "Vert", "Rouge", "Bleu"]
FIGURES["c_question"] = tikz(bulle_q(3.3, 1.0, "Quelle couleur préfères-tu :\\\\rouge, bleu ou vert ?") + t(0.2, -0.3, "une seule réponse", "a,text=otNavy", "north west"))
FIGURES["c_releve"] = T(releve(RELEVE_C, 5, 1.55), ["le relevé : une étiquette", "par personne"], -1.25, "otNavy", 4.25)
FIGURES["c_marques"] = T(tableau(COURS_C, N_CO, "Marques", marques=True), ["une marque par réponse"], -2.65, "otNavy", 2.4)
FIGURES["c_effectifs"] = T(tableau(COURS_C, N_CO), ["je compte les marques :", "l’effectif"], -2.65, "otNavy", 2.4)
FIGURES["c_total"] = T(tableau(COURS_C, N_CO, total=10), ["3 + 5 + 2 = 10 personnes"], -3.25, x=2.4)
FIGURES["c_diagramme"] = T(diagramme(COURS_C, N_CO, vmax=5, numeros=True), ["une case = une personne"], -0.75, "otNavy", 3.0)
FIGURES["c_hauteur"] = T(diagramme(COURS_C, N_CO, vmax=5), ["la hauteur de la barre :", "le nombre de réponses"], -0.75, "otNavy", 3.0)
FIGURES["c_plus"] = T(diagramme(COURS_C, N_CO, vmax=5, surl=(1,)), ["la plus haute barre :", "le choix le plus fréquent"], -0.75, x=3.0)
FIGURES["c_ecart"] = T(diagramme(COURS_C, N_CO, vmax=5, ecart=(1, 2)), ["l’écart : 5 − 2 = 3"], -0.75, R_, 3.0)
FIGURES["c_controle"] = tikz(tableau(COURS_C, N_CO, total=10) + f"\\draw[fl] (5.0,-1.2) -- (5.6,-1.2);\n" + diagramme(COURS_C, N_CO, vmax=5, x0=6.2, y0=-2.4, pas=1.25, larg=0.8, valeurs_haut=False)
                             .replace("{Rouge}", "{R}").replace("{Bleu}", "{B}").replace("{Vert}", "{V}")
                             + t(5.0, -3.25, "mêmes nombres, total 10", "moy,text=otGreenDark", "north"))

# ====================================================================== série « activités » (12 personnes : 4, 3, 5)
REL12 = releve(RELEVE, 4)
TAB12 = tableau(ACT, N_ACT)
DIA12 = diagramme(ACT, N_ACT)
TOT12 = T(tableau(ACT, N_ACT, total=12), ["4 + 3 + 5 = 12 personnes"], -3.25, x=2.4)
MAX12 = T(diagramme(ACT, N_ACT, surl=(2,)), ["Ballon : 5 réponses"], -0.75, x=3.0)
ECA12 = T(diagramme(ACT, N_ACT, ecart=(2, 1)), ["5 − 3 = 2 réponses"], -0.75, R_, 3.0)
DIA12T = T(DIA12, ["barres : 4, 3, 5"], -0.75, x=3.0)
MAR12 = tableau(ACT, N_ACT, "Marques", marques=True)

# 5228 : des marques au tableau
FIGURES["en1"] = tikz(REL12 + tableau(ACT, N_ACT, vides=True, x0=0.0, y0=-2.6))
FIGURES["ex1_q1"] = T(TAB12, ["4, 3 et 5"], -2.65, x=2.4)
FIGURES["ex1_q2"] = TOT12
FIGURES["ex1_q3"] = DIA12T
FIGURES["ex1_q4"] = MAX12
FIGURES["ex1_q5"] = ECA12

# 5229 : dessiner les barres
FIGURES["en2"] = tikz(REL12 + diagramme(ACT, [0, 0, 0], valeurs_haut=False, x0=0.6, y0=-5.3))
FIGURES["ex2_q1"] = T(MAR12, ["je compte les marques :", "4, 3, 5"], -2.65, x=2.4)
FIGURES["ex2_q2"] = TOT12
FIGURES["ex2_q3"] = T(diagramme(ACT, N_ACT, numeros=True, valeurs_haut=False), ["je colorie une case", "par personne"], -0.75, x=3.0)
FIGURES["ex2_q4"] = MAX12
FIGURES["ex2_q5"] = ECA12

# 5227 : recueillir une réponse par personne
FIGURES["en3"] = T(tableau(ACT, N_ACT, "Marques", vides=True), ["une marque par personne"], -2.65, "otNavy", 2.4)
FIGURES["ex3_q1"] = T(MAR12, ["exemple : 12 marques"], -2.65, x=2.4)
FIGURES["ex3_q2"] = TOT12
FIGURES["ex3_q3"] = DIA12T
FIGURES["ex3_q4"] = MAX12
FIGURES["ex3_q5"] = ECA12

# 5230 : annoncer le choix préféré
FIGURES["en4"] = tikz(REL12)
FIGURES["ex4_q1"] = MAX12
FIGURES["ex4_q2"] = TOT12
FIGURES["ex4_q3"] = DIA12T
FIGURES["ex4_q4"] = T(diagramme(ACT, N_ACT, surl=()),
                      ["Dessin 3, Lecture 4 :", "pas d’égalité"], -0.75, R_, 3.0)
FIGURES["ex4_q5"] = ECA12

# 5231 : contrôler les deux totaux
FIGURES["en5"] = tikz(REL12)
FIGURES["ex5_q1"] = T(TAB12, ["4, 3 et 5"], -2.65, x=2.4)
FIGURES["ex5_q2"] = TOT12
FIGURES["ex5_q3"] = DIA12T
FIGURES["ex5_q4"] = MAX12
FIGURES["ex5_q5"] = T(diagramme(ACT, N_ACT, faux={2: 4}) + croix(5.6, 2.4, 1.0), ["11 cases au lieu de 12 :", "il manque 1 case"], -0.75, R_, 3.0)

# 5232 : une seule réponse autorisée
FIGURES["en6"] = tikz(REL12 + bulle(4.6, -2.9, "lecture et dessin", w=4.8, h=0.85) + t(1.6, -3.75, "13e personne", "aG", "north"))
FIGURES["ex6_q1"] = tikz(bulle(3.6, 0.9, "choisis une seule activité", w=6.8, h=0.9) + t(0.6, 0.0, "moi", "aG", "north")
                         + t(3.4, -0.7, "une personne = une réponse", "moy,text=otGreenDark", "north"))
FIGURES["ex6_q2"] = T(tableau(ACT, N_ACT, total=12), ["toujours 12 réponses validées"], -3.25, x=2.4)
FIGURES["ex6_q3"] = DIA12T
FIGURES["ex6_q4"] = MAX12
FIGURES["ex6_q5"] = T(tableau(ACT, [5, 3, 5], total=13, surl=0), ["Lecture : 4 + 1 = 5", "total : 13"], -3.25, x=2.4)

# ====================================================================== série « fruits » (13 personnes : 6, 4, 3)
MARF = tableau(FRUITS, N_FR, "Marques", marques=True, w2=3.0)
TABF = tableau(FRUITS, N_FR)
DIAF = T(diagramme(FRUITS, N_FR), ["barres : 6, 4, 3"], -0.75, x=3.0)
TOTF = T(tableau(FRUITS, N_FR, total=13), ["6 + 4 + 3 = 13 personnes"], -3.25, x=2.4)
MAXF = T(diagramme(FRUITS, N_FR, surl=(0,)), ["Pomme : 6 réponses"], -0.75, x=3.0)
ECAF = T(diagramme(FRUITS, N_FR, ecart=(0, 2)), ["6 − 3 = 3 réponses"], -0.75, R_, 3.0)

# 5235 : ce que raconte une hauteur
FIGURES["en7"] = T(MARF, ["13 personnes, un fruit chacune"], -2.65, "otNavy", 2.6)
FIGURES["ex7_q1"] = T(diagramme(FRUITS, N_FR, surl=(0,), numeros=True, valeurs_haut=False), ["hauteur 6 :", "6 personnes ont choisi Pomme"], -0.75, x=3.0)
FIGURES["ex7_q2"] = TOTF
FIGURES["ex7_q3"] = DIAF
FIGURES["ex7_q4"] = MAXF
FIGURES["ex7_q5"] = ECAF

# 5234 : deux représentations des réponses
FIGURES["en8"] = T(MARF, ["les marques du relevé"], -2.65, "otNavy", 2.6)
FIGURES["ex8_q1"] = T(TABF, ["6, 4 et 3"], -2.65, x=2.4)
FIGURES["ex8_q2"] = TOTF
FIGURES["ex8_q3"] = DIAF
FIGURES["ex8_q4"] = MAXF
FIGURES["ex8_q5"] = tikz(tableau(FRUITS, N_FR, total=13, w1=2.2, w2=1.9) + f"\\draw[{V},line width=1.4pt,<->,>={{Stealth[length=2mm]}}] (4.3,-1.5) -- (4.9,-1.5);\n"
                         + diagramme(FRUITS, N_FR, x0=5.6, y0=-2.9, pas=1.7, larg=0.8).replace("{Banane}", "{Ban.}").replace("[a,text height=0.34cm", "[petit,text height=0.28cm")
                         + t(5.3, -3.5, "mêmes nombres, même total", "moy,text=otGreenDark", "north"))

# 5233 : préparer une nouvelle enquête
FIGURES["en9"] = T(MARF, ["exemple d’enquête"], -2.65, "otNavy", 2.6)
FIGURES["ex9_q1"] = tikz(bulle_q(3.3, 1.0, "Quel fruit préfères-tu :\\\\pomme, poire ou banane ?") + t(0.2, -0.3, "une question, 2 à 5 choix", "a,text=otGreenDark", "north west"))
FIGURES["ex9_q2"] = TOTF
FIGURES["ex9_q3"] = DIAF
FIGURES["ex9_q4"] = MAXF
FIGURES["ex9_q5"] = ECAF

# ====================================================================== 6491 : zéro réponse et égalité (8 élèves : 4, 0, 4)
FIGURES["en10"] = tikz(t(3.0, 0.4, "8 élèves, une réponse chacun", "moy,text=otNavy")
                       + "".join(carte(1.0 + 2.0 * k, -0.6, c, 1.8, 0.75, COL[c], f"a,text={COL[c]}", 10) for k, c in enumerate(TRANS)))
FIGURES["ex10_q1"] = T(tableau(TRANS, N_TR), ["4, 0 et 4"], -2.65, x=2.4)
FIGURES["ex10_q2"] = T(tableau(TRANS, N_TR, total=8), ["4 + 0 + 4 = 8 élèves"], -3.25, x=2.4)
FIGURES["ex10_q3"] = T(diagramme(TRANS, N_TR, vmax=5), ["barres : 4, 0, 4"], -0.75, x=3.0)
FIGURES["ex10_q4"] = T(diagramme(TRANS, N_TR, vmax=5, surl=(0, 2)), ["À pied et Bus :", "4 chacun, à égalité"], -0.75, x=3.0)
FIGURES["ex10_q5"] = T(diagramme(TRANS, N_TR, vmax=5), ["Vélo : 0", "aucun élève"], -0.75, R_, 3.0)
