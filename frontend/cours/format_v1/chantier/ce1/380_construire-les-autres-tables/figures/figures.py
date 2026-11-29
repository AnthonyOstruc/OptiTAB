# -*- coding: utf-8 -*-
"""Figures « album » de la notion 380 « Construire les autres tables » (CE1), refonte du 23/11.
Rectangles coupés (6 = 5 + 1, 7 = 5 + 2, 8 = 4 + 4), dix lignes moins une (fois 9), carrés, sacs.
Code couleur : nombre de groupes en violet, taille d’un groupe en bleu nuit, résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
P = PAS_R


def coupe(L, C, k):
    """L lignes de C coupées après k lignes (trait rouge) ; à droite, le produit de chaque morceau ; dessous L × C et la somme."""
    o = rectangle_points(L, C)
    yc = -(k - 0.5) * P
    xd = (C - 1) * P + P / 2
    o += f"\\draw[red!70!black,line width=1.3pt,dash pattern=on 4pt off 2pt] ({-P / 2 - 0.05:.3f},{yc:.3f}) -- ({xd + 0.1:.3f},{yc:.3f});\n"
    o += t(xd + 0.25, -(k - 1) * P / 2, f"{k} × {C} = {k * C}", "moy,text=otNavy", "west")
    o += t(xd + 0.25, -(k + (L - 1)) * P / 2, f"{L - k} × {C} = {(L - k) * C}", "moy,text=otNavy", "west")
    y = -(L - 1) * P - P / 2 - 0.35
    xm = (C - 1) * P / 2
    o += eq_bas(L, C, L * C, xm, y)
    return tikz(o + calc_bas(xm, y - 1.05, f"{k * C} + {(L - k) * C} = {L * C}"))


def dix_moins(C):
    """10 lignes de C, la dernière retirée : 9 × C = 10 × C − C."""
    o = rectangle_points(10, C, retire=1)
    o += t((C - 1) * P + P / 2 + 0.15, -9 * P, f"− {C}", "moy,text=red!70!black", "west")
    o += t((C - 1) * P + P / 2 + 0.15, -4 * P, f"10 × {C}\\\\= {10 * C}", "a,text=otNavy", "west")
    y = -9 * P - P / 2 - 0.35
    o += eq_bas(9, C, 9 * C, (C - 1) * P / 2, y)
    return tikz(o + calc_bas((C - 1) * P / 2, y - 1.05, f"{10 * C} − {C} = {9 * C}"))


def petits_rects(lignes, p=0.26):
    """Petits rectangles empilés, chacun avec son écriture à droite : lignes = [(L, C, options)]."""
    o, y = "", 0.0
    for L, C, opt in lignes:
        o += rectangle_points(L, C, 0, y, pas=p, r=0.085, par=None, cotes=False)
        o += ecriture(L, C, L * C, 2.9, y - (L - 1) * p / 2, "moy", "west", **opt)
        y -= L * p + 0.4
    return tikz(o)


# ====================================================================== cours (exemples avec 4, 3 et 5 × 5 : absents des exercices)
FIGURES["c_six"] = coupe(6, 4, 5)
FIGURES["c_sept"] = coupe(7, 4, 5)
FIGURES["c_huit"] = coupe(8, 4, 4)
FIGURES["c_neuf"] = dix_moins(3)
FIGURES["c_carre"] = R_lignes(5, 5)
FIGURES["c_facteur"] = R_numeros(7, 4)
for b_ in (6, 7, 8, 9):
    FIGURES[f"c_table{b_}"] = tikz(table_sauts(b_))

# ====================================================================== exercice 1 (5047) : 6 rangées de 7
FIGURES["en1"] = tikz(rectangle_points(6, 7, par=None, cotes=False))
FIGURES["ex1_q1"] = coupe(6, 7, 5)
FIGURES["ex1_q2"] = R_colonnes(6, 7)
FIGURES["ex1_q3"] = R_ajout(6, 7)
FIGURES["ex1_q4"] = R_numeros(6, 7)
FIGURES["ex1_q5"] = R_retire(6, 7)

# ====================================================================== exercice 2 (5048) : 6 × 6, 7 × 8, 9 × 4
FIGURES["en2"] = cartes_calcul("6 × 6", "7 × 8", "9 × 4", w=2.6)
FIGURES["ex2_q1"] = petits_rects([(6, 6, {}), (7, 8, {}), (9, 4, {})])
FIGURES["ex2_q2"] = R_colonnes(6, 6, "même total : 36")
FIGURES["ex2_q3"] = R_ajout(6, 6)
FIGURES["ex2_q4"] = R_numeros(6, 6)
FIGURES["ex2_q5"] = R_retire(6, 6)

# ====================================================================== exercice 3 (5049) : facteurs manquants, 8 lignes de 6
FIGURES["en3"] = cartes_calcul("8 × ? = 48", "7 × ? = 63", "? × 9 = 72", w=3.3, st="moy")
FIGURES["ex3_q1"] = petits_rects([(8, 6, {"vert": "b"}), (7, 9, {"vert": "b"}), (8, 9, {"vert": "a"})])
FIGURES["ex3_q2"] = R_colonnes(8, 6)
FIGURES["ex3_q3"] = R_ajout(8, 6)
FIGURES["ex3_q4"] = R_numeros(8, 6)
FIGURES["ex3_q5"] = R_retire(8, 6)

# ====================================================================== exercice 4 (5050) : dix groupes moins un
FIGURES["en4"] = tikz(rectangle_points(9, 7, par=None, cotes=False))
FIGURES["ex4_q1"] = dix_moins(7)
FIGURES["ex4_q2"] = R_colonnes(9, 7)
FIGURES["ex4_q3"] = R_ajout(9, 7)
FIGURES["ex4_q4"] = R_numeros(9, 7)
FIGURES["ex4_q5"] = R_retire(9, 7)

# ====================================================================== exercice 5 (5051) : doubler quatre groupes
FIGURES["en5"] = G_sacs(8, 6, 4)
FIGURES["ex5_q1"] = coupe(8, 6, 4)
FIGURES["ex5_q2"] = R_colonnes(8, 6, "même total : 48")
FIGURES["ex5_q3"] = G_sacs(8, 6, 4, ajout=1, eq=(9, 6, 54, {}), calc="48 + 6 = 54")
FIGURES["ex5_q4"] = G_sacs(8, 6, 4, numeros=True, eq=(8, 6, 48, {"vert": "a"}))
FIGURES["ex5_q5"] = G_sacs(8, 6, 4, retire=1, eq=(7, 6, 42, {}), calc="48 − 6 = 42")

# ====================================================================== exercice 6 (5052) : les carrés
FIGURES["en6"] = cartes_calcul("8 × 8", "9 × 9", "7 × 7", w=2.6)
FIGURES["ex6_q1"] = petits_rects([(8, 8, {}), (9, 9, {}), (7, 7, {})])
FIGURES["ex6_q2"] = R_colonnes(8, 8, "même total : 64")
FIGURES["ex6_q3"] = R_ajout(8, 8)
FIGURES["ex6_q4"] = R_numeros(8, 8)
FIGURES["ex6_q5"] = R_retire(8, 8)

# ====================================================================== exercice 7 (5053) : 7 sacs de 9 balles
FIGURES["en7"] = G_sacs(7, 9, 3)
FIGURES["ex7_q1"] = G_sacs(7, 9, 3, eq=(7, 9, 63, {}))
FIGURES["ex7_q2"] = R_colonnes(7, 9)
FIGURES["ex7_q3"] = G_sacs(7, 9, 3, ajout=1, eq=(8, 9, 72, {}), calc="63 + 9 = 72")
FIGURES["ex7_q4"] = G_sacs(7, 9, 3, numeros=True, eq=(7, 9, 63, {"vert": "a"}))
FIGURES["ex7_q5"] = G_sacs(7, 9, 3, retire=1, eq=(6, 9, 54, {}), calc="63 − 9 = 54")

# ====================================================================== exercice 8 (5054) : équipes de 8 avec 56 enfants
FIGURES["en8"] = tikz(tas(56, par_ligne=10, motif="point", pas=0.5) + t(2.4, -3.2, "56 enfants, des équipes de 8", "a,text=otNavy", "north"))
FIGURES["ex8_q1"] = G_sacs(7, 8, 3, eq=(7, 8, 56, {"vert": "a"}), calc="7 équipes de 8", calc_col="otGreenDark")
FIGURES["ex8_q2"] = R_colonnes(7, 8)
FIGURES["ex8_q3"] = G_sacs(7, 8, 3, ajout=1, eq=(8, 8, 64, {}), calc="56 + 8 = 64")
FIGURES["ex8_q4"] = G_sacs(7, 8, 3, numeros=True, eq=(7, 8, 56, {"vert": "a"}))
FIGURES["ex8_q5"] = G_sacs(7, 8, 3, retire=1, eq=(6, 8, 48, {}), calc="56 − 8 = 48")

# ====================================================================== exercice 9 (5055) : Lina et 8 × 7
FIGURES["en9"] = tikz(bulle(1.6, 1.0, "Je sais 7 × 8 = 56.\\\\Mais 8 × 7 ?", w=4.4, h=1.35) + t(-0.35, -0.1, "Lina", "aG", "north"))
FIGURES["ex9_q1"] = R_colonnes(7, 8, "même total : 56")
FIGURES["ex9_q2"] = R_lignes(7, 8)
FIGURES["ex9_q3"] = R_ajout(8, 7)
FIGURES["ex9_q4"] = R_numeros(8, 7)
FIGURES["ex9_q5"] = R_retire(8, 7)

# ====================================================================== exercice 10 (6423) : 9 boîtes de 8 billes
FIGURES["en10"] = G_sacs(9, 8, 3)
FIGURES["ex10_q1"] = G_sacs(9, 8, 3, eq=(9, 8, 72, {}))
FIGURES["ex10_q2"] = R_colonnes(9, 8)
FIGURES["ex10_q3"] = G_sacs(9, 8, 3, ajout=1, eq=(10, 8, 80, {}), calc="72 + 8 = 80")
FIGURES["ex10_q4"] = G_sacs(9, 8, 3, numeros=True, eq=(9, 8, 72, {"vert": "a"}))
FIGURES["ex10_q5"] = G_sacs(9, 8, 3, retire=1, eq=(8, 8, 64, {}), calc="72 − 8 = 64")
