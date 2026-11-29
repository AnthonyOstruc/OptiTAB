# -*- coding: utf-8 -*-
"""Figures « album » de la notion 375 « Additionner en colonnes » (CE1), refonte du 23/11.
Additions posées dans une grille colorée, étape par étape : colonne entourée, retenues en rouge, résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def A(ops, **kw):
    return tikz(addition_posee(ops, **kw))


def etapes(nom, ops):
    """Énoncé (grille vide) puis : posée, unités, dizaines, centaines (résultat)."""
    FIGURES[f"en{nom}"] = tikz(addition_posee(ops, vide=True) + t(-0.6, 0.55, " + ".join(str(v) for v in ops), "aN", "south west"))
    FIGURES[f"ex{nom}_q1"] = A(ops, montre=0)
    FIGURES[f"ex{nom}_q2"] = A(ops, montre=1, colonne=0)
    FIGURES[f"ex{nom}_q3"] = A(ops, montre=2, colonne=1)
    FIGURES[f"ex{nom}_q4"] = A(ops)


# ====================================================================== cours
FIGURES["c_poser"] = A([352, 41], montre=0)
FIGURES["c_sans_retenue"] = A([352, 41])
FIGURES["c_unites"] = A([268, 155], montre=1, colonne=0)
FIGURES["c_dizaines"] = A([268, 155], montre=2, colonne=1)
FIGURES["c_centaines"] = A([268, 155], montre=3, colonne=2)
FIGURES["c_echange"] = tikz(compteur(0, 0, "U", 13, alerte=True) + fleche(1.25, 0, 2.05, 0) + compteur(3.25, 0, "D", 1) + compteur(5.65, 0, "U", 3)
                            + t(2.8, -1.4, "13 unités = 1 dizaine (la retenue) et 3 unités", "aG", "north"))
FIGURES["c_trois"] = A([125, 46, 231])
FIGURES["c_zero"] = A([254, 146])
FIGURES["c_mille"] = A([563, 437])


def erreur_alignement(ops, i):
    o = addition_posee(ops, montre=0, decale=(i, 1), entetes=True)
    o += addition_posee(ops, x=4.6, montre=0)
    o += croix(1.45, 1.0, 1.0) + coche(6.05, 1.0, 1.0)
    return tikz(o)


FIGURES["c_aligner"] = erreur_alignement([234, 41], 1)


# ====================================================================== exercices 1 à 6 et 8 à 10 : même déroulé
etapes(1, [234, 125])
etapes(2, [405, 78])
etapes(3, [368, 247])
etapes(4, [642, 358])
etapes(5, [579, 321])
etapes(6, [186, 47, 238])
etapes(8, [278, 146])
etapes(9, [185, 76, 239])
etapes(10, [307, 286])

# ====================================================================== exercice 7 : le 7 mal placé (234 + 7)
FIGURES["en7"] = tikz(addition_posee([234, 7], montre=0, decale=(1, 2)) + t(-0.6, 0.55, "la pose de Noé", "aG", "south west"))
FIGURES["ex7_q1"] = tikz(addition_posee([234, 7], montre=0, decale=(1, 2)) + addition_posee([234, 7], x=4.6, montre=0)
                         + croix(1.45, 1.0, 1.0) + coche(6.05, 1.0, 1.0))
FIGURES["ex7_q2"] = A([234, 7], montre=1, colonne=0)
FIGURES["ex7_q3"] = A([234, 7], montre=2, colonne=1)
FIGURES["ex7_q4"] = A([234, 7])
