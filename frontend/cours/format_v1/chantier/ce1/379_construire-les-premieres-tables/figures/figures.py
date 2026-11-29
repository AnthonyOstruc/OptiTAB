# -*- coding: utf-8 -*-
"""Figures « album » de la notion 379 « Construire les premières tables » (CE1), refonte du 23/11.
Tables sur une ligne graduée (bonds réguliers), doubles en chaîne de cartes, groupes, boîtes de feutres, plateaux de verres.
Code couleur : nombre de groupes en violet, taille d’un groupe en bleu nuit, résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
W_CH, E_CH = 1.4, 1.65          # largeur d’une carte de chaine() et écart


def centre_carte(k):
    return W_CH / 2 + k * (W_CH + E_CH)


def chaine_eq(valeurs, fleches, a, b, res, legendes=None):
    """Chaîne de cartes, légendes sous les cartes (« 2 × 8 »), écriture a × b = res dessous."""
    o = chaine(valeurs, fleches, w=W_CH, ecart=E_CH)
    y = -0.65
    if legendes:
        o += "".join(t(centre_carte(k), -0.6, lg, "petit,text=otNavy", "north") for k, lg in enumerate(legendes) if lg)
        y = -1.15
    larg = len(valeurs) * W_CH + (len(valeurs) - 1) * E_CH
    return tikz(o + eq_bas(a, b, res, larg / 2, y))


def petits_rects(lignes):
    """Plusieurs petits rectangles de points empilés, chacun avec son écriture à droite.
    lignes = [(L, C, options d’écriture)]."""
    o, y, p = "", 0.0, 0.3
    for L, C, opt in lignes:
        o += rectangle_points(L, C, 0, y, pas=p, r=0.1, par=None, cotes=False)
        o += ecriture(L, C, L * C, 3.2, y - (L - 1) * p / 2, "moy", "west", **opt)
        y -= L * p + 0.45
    return tikz(o)


# ====================================================================== cours (exemples : 2, 4 × 8, 3 × 3, 5, 7 × 10, 6 × 2 — absents des exercices)
FIGURES["c_table2"] = tikz(table_sauts(2))
FIGURES["c_double"] = chaine_eq(["8", "16", "32"], ["double", "double"], 4, 8, 32, ["1 × 8", "2 × 8", "4 × 8"])


def c_lien():
    o = t(0, 0, "table de 2", "aG", "west") + t(0, -3.1, "table de 4", "aGr", "north west")
    o += bande(["2", "4", "6", "8", "10"], 0, -0.75, w=1.2, ecart=0.25)
    o += bande(["4", "8", "12", "16", "20"], 0, -2.5, w=1.2, ecart=0.25, trouves=(0, 1, 2, 3, 4))
    for k in range(5):
        cx = 0.6 + k * 1.45
        o += fleche(cx, -1.25, cx, -1.98, "flG")
    o += t(0.75, -1.62, "× 2", "a,text=otNavy", "west")
    return tikz(o)


FIGURES["c_lien"] = c_lien()
FIGURES["c_table4"] = tikz(table_sauts(4))
FIGURES["c_trois"] = G_sacs(2, 3, 3, ajout=1, eq=(3, 3, 9, {}), calc="2 × 3 = 6, puis 6 + 3 = 9")
FIGURES["c_table5"] = tikz(table_sauts(5))


def c_dix():
    o = "".join(barre(k * 0.42, 0) for k in range(7))
    o += t(1.33, -0.2, "7 dizaines", "aD", "north")
    return tikz(o + eq_bas(7, 10, 70, 1.33, -0.85))


FIGURES["c_dix"] = c_dix()
FIGURES["c_table10"] = tikz(table_sauts(10))
FIGURES["c_facteur"] = tikz(ligne(0, 32, 4, unite=0.78, sauts=[(4 * k, 4 * k + 4, str(k + 1)) for k in range(8)])
                            + t(-0.2, 1.75, "8 bonds de 4", "a,text=colG", "west") + eq_bas(8, 4, 32, 3.12, -0.95, vert="a"))
FIGURES["c_proche"] = chaine_eq(["10", "12"], ["+ 2"], 6, 2, 12, ["5 × 2", "6 × 2"])

# ====================================================================== exercice 1 (5038) : 5 rangées de 4
FIGURES["en1"] = tikz(rectangle_points(5, 4, par=None, cotes=False))
FIGURES["ex1_q1"] = R_lignes(5, 4)
FIGURES["ex1_q2"] = R_colonnes(5, 4)
FIGURES["ex1_q3"] = R_ajout(5, 4)
FIGURES["ex1_q4"] = R_numeros(5, 4)
FIGURES["ex1_q5"] = R_retire(5, 4)

# ====================================================================== exercice 2 (5039) : tables de 2, 3, 4
FIGURES["en2"] = cartes_calcul("2 × 8", "3 × 6", "4 × 7", w=2.6)
FIGURES["ex2_q1"] = petits_rects([(2, 8, {}), (3, 6, {}), (4, 7, {})])
FIGURES["ex2_q2"] = R_colonnes(2, 8)
FIGURES["ex2_q3"] = R_ajout(2, 8)
FIGURES["ex2_q4"] = R_numeros(2, 8)
FIGURES["ex2_q5"] = R_retire(2, 8)


# ====================================================================== exercice 3 (5040) : 5 et 10 groupes
def ex3_q1():
    o = rectangle_points(5, 9, 0, 0, pas=0.3, r=0.1, par=None, cotes=False)
    o += ecriture(5, 9, 45, 3.3, -0.6, "moy", "west")
    o += "".join(barre(k * 0.42, -3.0) for k in range(6)) + ecriture(10, 6, 60, 3.3, -2.35, "moy", "west")
    o += t(1.12, -3.15, "6 dizaines", "aD", "north")
    o += "".join(barre(k * 0.42, -5.4) for k in range(3)) + ecriture(3, 10, 30, 3.3, -4.75, "moy", "west")
    o += t(0.5, -5.55, "3 dizaines", "aD", "north")
    return tikz(o)


FIGURES["en3"] = cartes_calcul("5 × 9", "10 × 6", "3 × 10", w=2.9)
FIGURES["ex3_q1"] = ex3_q1()
FIGURES["ex3_q2"] = R_colonnes(5, 9)
FIGURES["ex3_q3"] = R_ajout(5, 9)
FIGURES["ex3_q4"] = R_numeros(5, 9)
FIGURES["ex3_q5"] = R_retire(5, 9)

# ====================================================================== exercice 4 (5042) : la table de 3
FIGURES["en4"] = tikz(table_sauts(3, unite=0.7, etiquettes=[0]))
FIGURES["ex4_q1"] = tikz(table_sauts(3, unite=0.7))
FIGURES["ex4_q2"] = R_colonnes(5, 3)
FIGURES["ex4_q3"] = G_sacs(5, 3, 3, ajout=1, eq=(6, 3, 18, {}), calc="15 + 3 = 18")
FIGURES["ex4_q4"] = G_sacs(5, 3, 3, numeros=True, eq=(5, 3, 15, {"vert": "a"}))
FIGURES["ex4_q5"] = G_sacs(5, 3, 3, retire=1, eq=(4, 3, 12, {}), calc="15 − 3 = 12")

# ====================================================================== exercice 5 (5043) : doubler deux fois
FIGURES["en5"] = tikz(chaine(["9", "?", "?"], ["double", "double"], w=W_CH, ecart=E_CH, derniere_verte=False)
                      + "".join(t(centre_carte(k), -0.6, lg, "petit,text=otNavy", "north") for k, lg in enumerate(["1 × 9", "2 × 9", "4 × 9"])))
FIGURES["ex5_q1"] = chaine_eq(["9", "18", "36"], ["double", "double"], 4, 9, 36, ["1 × 9", "2 × 9", "4 × 9"])
FIGURES["ex5_q2"] = R_colonnes(4, 9)
FIGURES["ex5_q3"] = R_ajout(4, 9)
FIGURES["ex5_q4"] = R_numeros(4, 9)
FIGURES["ex5_q5"] = R_retire(4, 9)

# ====================================================================== exercice 6 (5041) : retrouver un facteur
FIGURES["en6"] = cartes_calcul("4 × ? = 24", "? × 5 = 35", "18 = 3 × ?", w=3.3, st="moy")
FIGURES["ex6_q1"] = petits_rects([(4, 6, {"vert": "b"}), (7, 5, {"vert": "a"}), (3, 6, {"vert": "b"})])
FIGURES["ex6_q2"] = R_colonnes(4, 6)
FIGURES["ex6_q3"] = R_ajout(4, 6)
FIGURES["ex6_q4"] = R_numeros(4, 6)
FIGURES["ex6_q5"] = R_retire(4, 6)

# ====================================================================== exercice 7 (5044) : 8 boîtes de 5 feutres
FIGURES["en7"] = G_boites(8)
FIGURES["ex7_q1"] = G_boites(8, eq=(8, 5, 40, {}))
FIGURES["ex7_q2"] = R_colonnes(8, 5)
FIGURES["ex7_q3"] = G_boites(8, ajout=1, eq=(9, 5, 45, {}), calc="40 + 5 = 45")
FIGURES["ex7_q4"] = G_boites(8, numeros=True, eq=(8, 5, 40, {"vert": "a"}))
FIGURES["ex7_q5"] = G_boites(8, retire=1, eq=(7, 5, 35, {}), calc="40 − 5 = 35")

# ====================================================================== exercice 8 (5045) : 30 cartes en 3 paquets
FIGURES["en8"] = tikz(tas(30, par_ligne=10, motif="cube") + t(2.66, -1.95, "3 paquets égaux", "a,text=otNavy", "north"))
FIGURES["ex8_q1"] = G_sacs(3, 10, 3, motif="cube", eq=(3, 10, 30, {"vert": "b"}))
FIGURES["ex8_q2"] = R_colonnes(3, 10)
FIGURES["ex8_q3"] = G_sacs(3, 10, 2, motif="cube", ajout=1, eq=(4, 10, 40, {}), calc="30 + 10 = 40")
FIGURES["ex8_q4"] = G_sacs(3, 10, 3, motif="cube", numeros=True, eq=(3, 10, 30, {"vert": "a"}))
FIGURES["ex8_q5"] = G_sacs(3, 10, 3, motif="cube", retire=1, eq=(2, 10, 20, {}), calc="30 − 10 = 20")

# ====================================================================== exercice 9 (5046) : cinq cartes de calcul
FIGURES["en9"] = cartes_calcul("4 × 7", "3 × 8", "5 × 9", "4 × 9", "3 × 7", w=2.6)
FIGURES["ex9_q1"] = chaine_eq(["7", "14", "28"], ["double", "double"], 4, 7, 28, ["1 × 7", "2 × 7", "4 × 7"])
FIGURES["ex9_q2"] = chaine_eq(["16", "24"], ["+ 8"], 3, 8, 24, ["2 × 8", "3 × 8"])
FIGURES["ex9_q3"] = chaine_eq(["36", "45"], ["+ 9"], 5, 9, 45, ["4 × 9", "5 × 9"])
FIGURES["ex9_q4"] = chaine_eq(["9", "18", "36"], ["double", "double"], 4, 9, 36, ["1 × 9", "2 × 9", "4 × 9"])
FIGURES["ex9_q5"] = chaine_eq(["14", "21"], ["+ 7"], 3, 7, 21, ["2 × 7", "3 × 7"])

# ====================================================================== exercice 10 (6422) : 6 plateaux de 3 verres
FIGURES["en10"] = G_plateaux(6)
FIGURES["ex10_q1"] = G_plateaux(6, eq=(6, 3, 18, {}))
FIGURES["ex10_q2"] = G_plateaux(5, ajout=1, eq=(6, 3, 18, {}), calc="15 + 3 = 18")
FIGURES["ex10_q3"] = G_plateaux(6, numeros=True, eq=(6, 3, 18, {"vert": "a"}))
FIGURES["ex10_q4"] = G_plateaux(6, retire=1, eq=(5, 3, 15, {}), calc="18 − 3 = 15")
FIGURES["ex10_q5"] = R_lignes(3, 6, vert="b")
