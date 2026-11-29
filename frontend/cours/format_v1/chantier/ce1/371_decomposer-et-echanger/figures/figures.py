# -*- coding: utf-8 -*-
"""Figures « album » de la notion 371 « Décomposer et échanger » (CE1), refonte du 23/11 :
une image par idée du cours et par question des corrigés. Compteurs : une pièce et son nombre ; bord rouge
quand un rang contient 10 groupes ou plus (on peut échanger)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
TW = 2.0


def decomp(n):
    return n // 100, (n // 10) % 10, n % 10


def tab(n, surligne=()):
    c, d, u = decomp(n)
    return tableau(0, 0, (str(c), str(d), str(u)), surligne=surligne)


def avant_apres(haut, bas, dy=2.75, x=1.2):
    """Deux rangements l’un sous l’autre, reliés par une flèche vers le bas."""
    return haut + fleche(x, -0.95, x, -dy + 0.85) + bas


def R(c, d, u, y=0.0, alerte=()):
    return rangement(c, d, u, 0, y, alerte=alerte)


def accolade_tab(x1, x2, texte, st):
    """Accolade sous le tableau (de x1 à x2) et son texte."""
    return (f"\\draw[otInk!70,line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=6pt}}] ({x1:.3f},-1.85) -- ({x2:.3f},-1.85);\n"
            + t((x1 + x2) / 2, -2.15, texte, st, "north"))


# ====================================================================== cours
FIGURES["c_decomp"] = tikz(collection(3, 5, 2, etiquettes=True)[0] + t(2.8, -1.6, "300 + 50 + 2 = 352", "big", "north"))
FIGURES["c_tab352"] = tikz(tab(352))
FIGURES["c_ech_u"] = tikz(echange10("U"))
FIGURES["c_13u"] = tikz(compteur(0, 0, "U", 13, alerte=True) + fleche(1.25, 0, 2.05, 0) + compteur(3.25, 0, "D", 1) + compteur(5.65, 0, "U", 3))
FIGURES["c_ech_d"] = tikz(echange10("D"))
FIGURES["c_11d"] = tikz(compteur(0, 0, "D", 11, alerte=True) + fleche(1.25, 0, 2.05, 0) + compteur(3.25, 0, "C", 1) + compteur(5.65, 0, "D", 1))


def defaire():
    o = plaque(0, 0) + t(0.65, -0.2, "1 centaine", "aC", "north") + egal(1.85, 0.65, "=")
    o += "".join(barre(2.35 + k * 0.19, 0) for k in range(10)) + t(3.3, -0.2, "10 dizaines", "aD", "north")
    return tikz(o)


FIGURES["c_defaire"] = defaire()
FIGURES["c_sans_plaque"] = tikz(avant_apres(R(2, 0, 8), R(0, 20, 8, -2.75)) + t(5.95, -1.4, "208", "big", "west"))
FIGURES["c_chiffre"] = tikz(tab(467, surligne=(1,)) + accolade_tab(0.1, 3.9, "46 dizaines en tout", "aD")
                            + t(6.2, -1.15, "chiffre des\\\\dizaines : 6", "aD", "west"))
FIGURES["c_ranger"] = tikz(avant_apres(R(3, 12, 4, alerte="D"), R(4, 2, 4, -2.75)) + t(5.95, -1.4, "424", "big", "west"))


# ====================================================================== exercice 1 : 416
FIGURES["en1"] = tikz(collection(4, 1, 6)[0])
FIGURES["ex1_q1"] = tikz(tab(416) + t(3.0, -1.95, "400 + 10 + 6 = 416", "a", "north"))
FIGURES["ex1_q2"] = tikz(avant_apres(R(4, 1, 6), R(3, 11, 6, -2.75)))
FIGURES["ex1_q3"] = tikz(R(0, 41, 6) + t(2.4, -1.35, "40 dizaines + 1 dizaine = 41 dizaines", "aD", "north"))
FIGURES["ex1_q4"] = tikz(faux_vrai("326", "416", legende_f="3 centaines, 1 dizaine,\\\\16 unités", legende_v="le bon total"))


# ====================================================================== exercice 2 : 5 plaques, 12 barres, 7 cubes
def douze_barres():
    o = "".join(barre(k * 0.23, 0) for k in range(12))
    o += (f"\\draw[colD,line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] (0,-0.15) -- ({9 * 0.23 + S:.3f},-0.15);\n"
          + t((9 * 0.23 + S) / 2, -0.4, "100", "moy,text=colD", "north"))
    o += (f"\\draw[colD,line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] ({10 * 0.23:.3f},-0.15) -- ({11 * 0.23 + S:.3f},-0.15);\n"
          + t((10 * 0.23 + 11 * 0.23 + S) / 2 + 0.15, -0.4, "20", "moy,text=colD", "north"))
    return tikz(o + t(1.4, -1.35, "12 barres = 120", "aD", "north"))


FIGURES["en2"] = tikz(R(5, 12, 7))
FIGURES["ex2_q1"] = douze_barres()
FIGURES["ex2_q2"] = tikz(avant_apres(R(5, 12, 7, alerte="D"), R(6, 2, 7, -2.75)))
FIGURES["ex2_q3"] = tikz(tab(627) + t(3.0, -1.95, "600 + 20 + 7 = 627", "a", "north"))
FIGURES["ex2_q4"] = tikz(echange10("D"))


# ====================================================================== exercice 3 : 28 barres
def barres_lignes(n, etiquettes=False):
    o = ""
    for k in range(n):
        i, j = k % 10, k // 10
        o += barre(i * 0.23, -j * 1.65, S)
    if etiquettes:
        for j in range((n + 9) // 10):
            m = min(10, n - 10 * j)
            o += t(10 * 0.23 + 0.35, -j * 1.65 + 0.65, f"{m} barres = {10 * m}", "aD", "west")
    return o


FIGURES["en3"] = tikz(barres_lignes(28))
FIGURES["ex3_q1"] = tikz(barres_lignes(28, True) + t(0, -3.75, "100 + 100 + 80 = 280", "big", "north west"))
FIGURES["ex3_q2"] = tikz(collection(2, 8, 0, etiquettes=True, vides=False)[0])
FIGURES["ex3_q3"] = tikz(tab(280, surligne=(1,)))
FIGURES["ex3_q4"] = tikz(tab(270) + t(3.0, -1.95, "une barre de moins : 280 − 10 = 270", "a", "north"))


# ====================================================================== exercice 4 : 305 perles sans boîte de 100
def en4():
    o = carte(1.5, 0, "305", 3.0, 1.25, "otNavy", "big,text=otNavy", 8) + t(1.5, -0.85, "perles\\\\à préparer", "aG", "north")
    o += plaque(4.35, -0.65) + croix(5.0, 0.0, 1.6) + t(5.0, -0.85, "pas de boîte\\\\de 100", "aR", "north")
    return tikz(o)


FIGURES["en4"] = en4()
FIGURES["ex4_q1"] = tikz(tab(305))
FIGURES["ex4_q2"] = tikz(R(0, 30, 5) + t(2.4, -1.35, "3 centaines = 30 dizaines", "aD", "north"))
FIGURES["ex4_q3"] = tikz(R(2, 10, 5) + t(2.4, -1.35, "1 centaine ouverte = 10 dizaines", "aD", "north"))
FIGURES["ex4_q4"] = tikz(faux_vrai("35", "305", legende_f="3 dizaines,\\\\5 unités", legende_v="3 centaines,\\\\5 unités"))


# ====================================================================== exercice 5 : deux échanges
FIGURES["en5"] = tikz(collection(2, 9, 14)[0])
FIGURES["ex5_q1"] = tikz(avant_apres(R(2, 9, 14, alerte="U"), R(2, 10, 4, -2.75, alerte="D")))
FIGURES["ex5_q2"] = tikz(echange10("D"))
FIGURES["ex5_q3"] = tikz(avant_apres(R(2, 10, 4, alerte="D"), R(3, 0, 4, -2.75)))
FIGURES["ex5_q4"] = tikz(tab(304) + t(3.0, -1.95, "200 + 90 + 14 = 304", "a", "north"))


# ====================================================================== exercice 6 : 583
FIGURES["en6"] = tikz(R(5, 8, 3))
FIGURES["ex6_q1"] = tikz(tab(583, surligne=(1,)) + t(3.0, -1.95, "chiffre des dizaines : 8", "aD", "north"))
FIGURES["ex6_q2"] = tikz(tab(583) + accolade_tab(0.1, 3.9, "58 dizaines", "aD") + t(5.0, -2.15, "reste 3", "aU", "north"))
FIGURES["ex6_q3"] = tikz(tab(583) + accolade_tab(0.1, 1.9, "5 centaines", "aC") + accolade_tab(2.1, 5.9, "reste 83", "aG"))
FIGURES["ex6_q4"] = tikz(avant_apres(R(5, 8, 3), R(4, 18, 3, -2.75)))


# ====================================================================== exercice 7 : 236 timbres
def en7():
    o = carte(1.6, 0, "236", 3.2, 1.25, "otNavy", "big,text=otNavy", 8) + t(1.6, -0.85, "timbres", "aG", "north")
    o += plaque(4.0, -0.35, 0.07) + t(4.85, 0, "plaque : 100", "aC", "west")
    o += barre(4.3, -1.25, 0.07) + t(4.85, -0.9, "carnet : 10", "aD", "west")
    o += cube(4.25, -1.85, 0.14) + t(4.85, -1.78, "timbre : 1", "aU", "west")
    return tikz(o)


FIGURES["en7"] = en7()
FIGURES["ex7_q1"] = tikz(R(2, 3, 6) + t(2.4, -1.35, "200 + 30 + 6 = 236", "a", "north"))
FIGURES["ex7_q2"] = tikz(R(1, 13, 6) + t(2.4, -1.35, "100 + 130 + 6 = 236", "a", "north"))
FIGURES["ex7_q3"] = tikz(R(0, 23, 6) + t(2.4, -1.35, "230 + 6 = 236", "a", "north"))
FIGURES["ex7_q4"] = tikz(R(2, 2, 16) + t(2.4, -1.35, "200 + 20 + 16 = 236", "a", "north"))


# ====================================================================== exercice 8 : inventaire 4 / 8 / 17
FIGURES["en8"] = tikz(R(4, 8, 17))
FIGURES["ex8_q1"] = tikz(avant_apres(R(4, 8, 17, alerte="U"), R(4, 9, 7, -2.75)))
FIGURES["ex8_q2"] = tikz(R(4, 9, 7) + t(2.4, -1.35, "9 dizaines : moins de 10, rien à échanger", "aD", "north"))
FIGURES["ex8_q3"] = tikz(tab(497))
FIGURES["ex8_q4"] = tikz(compteur(0, 0, "C", 4) + compteur(2.4, 0, "U", 97) + t(3.75, 0, "= 497", "big", "west"))


# ====================================================================== exercice 9 : 407 jetons
def en9():
    o = carte(1.5, 1.6, "407", 3.0, 1.15, "otNavy", "big,text=otNavy", 8) + t(3.2, 1.6, "jetons demandés", "aG", "west")
    return tikz(o + R(4, 7, 0, -0.6) + t(-1.05, -1.95, "la préparation de Mila", "aG", "north west"))


FIGURES["en9"] = en9()
FIGURES["ex9_q1"] = tikz(tab(470) + t(3.0, -1.95, "400 + 70 = 470", "a", "north"))
FIGURES["ex9_q2"] = tikz(faux_vrai("470", "407", legende_f="7 dizaines", legende_v="7 unités"))
FIGURES["ex9_q3"] = tikz(R(4, 0, 7))
FIGURES["ex9_q4"] = tikz(R(0, 40, 7) + t(2.4, -1.35, "4 centaines = 40 dizaines", "aD", "north"))


# ====================================================================== exercice 10 : le robot
FIGURES["en10"] = tikz(R(1, 24, 15) + bulle(2.4, 1.75, "mon total : 355", w=4.0))
FIGURES["ex10_q1"] = tikz(compteur(0, 0, "D", 24) + t(1.35, 0, "= 240", "bigD", "west"))
FIGURES["ex10_q2"] = tikz(t(0, 0, "100 + 240 + 15 = 355", "big", "west") + coche(8.4, 0.05, 1.3))
FIGURES["ex10_q3"] = tikz(avant_apres(R(1, 24, 15, alerte=("D", "U")), R(3, 5, 5, -2.75)))
FIGURES["ex10_q4"] = tikz(R(2, 15, 5) + t(2.4, -1.35, "200 + 150 + 5 = 355", "a", "north"))
