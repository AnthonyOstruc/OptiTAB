# -*- coding: utf-8 -*-
"""Figures « album » de la notion 377 « Soustraire en colonnes » (CE1), refonte du 23/11.
Soustractions posées par échanges : chiffre du haut barré, nouvelle valeur au-dessus en rouge ; vérification par l’addition."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}

OPS = {1: (468, 235), 2: (325, 147), 3: (602, 278), 4: (741, 68), 5: (500, 186), 6: (1000, 375), 7: (420, 287), 8: (603, 258),
       9: (402, 168), 10: (704, 286)}


def S(a, b, **kw):
    return tikz(soustraction_posee(a, b, **kw))


def verif(a, b):
    return tikz(addition_posee([a - b, b]) + t(-0.6, 0.55, f"{a - b} + {b} = {nb(a)}", "aV", "south west"))


# ====================================================================== cours
FIGURES["c_poser"] = S(586, 243, montre=0)
FIGURES["c_sans"] = S(586, 243)


def casser():
    o = barre(0, 0) + t(0.065, -0.2, "1 dizaine", "aD", "north") + egal(1.05, 0.65, "=")
    o += "".join(cube(1.7 + k * 0.19, 0.58) for k in range(10)) + t(2.65, -0.2, "10 unités", "aU", "north")
    return tikz(o)


FIGURES["c_casser"] = casser()
FIGURES["c_unites"] = S(432, 158, montre=1, colonne=0)
FIGURES["c_dizaines"] = S(432, 158, montre=2, colonne=1)
FIGURES["c_centaines"] = S(432, 158, montre=3, colonne=2)
FIGURES["c_zero1"] = S(503, 167, montre=1, colonne=0)
FIGURES["c_zero"] = S(503, 167)
FIGURES["c_mille"] = S(1000, 462)
FIGURES["c_verifier"] = verif(432, 158)

# ====================================================================== exercices : poser / unités / dizaines / centaines / vérifier
for n, (a, b) in OPS.items():
    if n == 9:
        continue
    FIGURES[f"en{n}"] = tikz(soustraction_posee(a, b, vide=True) + t(-0.6, 0.55, f"{nb(a)} − {b}", "aN", "south west"))
    FIGURES[f"ex{n}_q1"] = S(a, b, montre=0)
    FIGURES[f"ex{n}_q2"] = S(a, b, montre=1, colonne=0)
    FIGURES[f"ex{n}_q3"] = S(a, b, montre=2, colonne=1)
    FIGURES[f"ex{n}_q4"] = S(a, b, colonne=2 if a < 1000 else None)
    FIGURES[f"ex{n}_q5"] = verif(a, b)

# exercice 9 : Noé annonce 366 pour 402 − 168
FIGURES["en9"] = tikz(bulle(2.6, 1.45, "402 − 168 = 366", w=4.6) + t(2.6, 0.25, "le résultat de Noé", "aG"))
FIGURES["ex9_q1"] = tikz(addition_posee([366, 168]) + t(-0.6, 0.55, "366 + 168 = 534, pas 402", "aR", "south west"))
FIGURES["ex9_q2"] = S(402, 168, montre=1, colonne=0)
FIGURES["ex9_q3"] = S(402, 168, montre=2, colonne=1)
FIGURES["ex9_q4"] = S(402, 168, colonne=2)
FIGURES["ex9_q5"] = verif(402, 168)
