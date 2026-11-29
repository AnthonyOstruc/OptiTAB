# -*- coding: utf-8 -*-
"""Figures « album » de la notion 376 « Soustraire de tête » (CE1), refonte du 23/11.
Droites vides : on retire en rouge sous la droite, on rajoute en bleu au-dessus."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def chemin(depart, pas):
    vals, sauts, v = [depart], [], depart
    for p in pas:
        w = v + p
        sauts.append((v, w, f"+{p}" if p > 0 else f"−{-p}"))
        vals.append(w)
        v = w
    return vals, sauts, v


def C(depart, pas, vert=True, legende=None):
    """Droite de départ avec les sauts ; le point d’arrivée en vert ; légende éventuelle sous la droite."""
    vals, sauts, fin = chemin(depart, pas)
    o = droite_sauts(vals, sauts, vertes=(fin,) if vert else ())
    if legende:
        o += t(0.2, -2.0 if any(p < 0 for p in pas) else -1.1, legende, "big", "north west")
    return tikz(o)


def cartes(*calc):
    o = ""
    for k, c in enumerate(calc):
        o += carte(1.6 + (k % 2) * 3.45, -(k // 2) * 1.35, c, 3.2, 1.0, "otNavy", "a,text=otNavy", 7)
    return tikz(o)


# ====================================================================== cours
FIGURES["c_dizaines"] = C(486, [-30])
FIGURES["c_centaines"] = C(742, [-300])
FIGURES["c_dizaine"] = C(263, [-3, -4])
FIGURES["c_centaine"] = C(403, [-3, -2])
FIGURES["c_moins9"] = C(254, [-10, 1])
FIGURES["c_moins19"] = C(172, [-20, 1])
FIGURES["c_rond"] = C(800, [-3])
FIGURES["c_verifier"] = C(256, [7])
FIGURES["c_enleve"] = C(296, [4], vert=False, legende="300 − 4 = 296")
FIGURES["c_erreur"] = tikz(faux_vrai("243", "245", legende_f="−10 puis −1", legende_v="−10 puis +1"))

# ====================================================================== exercice 1
FIGURES["en1"] = cartes("541 − 20", "765 − 200", "380 − 60", "521 + 20")
FIGURES["ex1_q1"] = C(541, [-20])
FIGURES["ex1_q2"] = C(765, [-200])
FIGURES["ex1_q3"] = C(380, [-60])
FIGURES["ex1_q4"] = C(521, [20])
# ====================================================================== exercice 2
FIGURES["en2"] = cartes("157 − 5", "302 − 6", "600 − 4", "296 + 6")
FIGURES["ex2_q1"] = C(157, [-5])
FIGURES["ex2_q2"] = C(302, [-2, -4])
FIGURES["ex2_q3"] = C(600, [-4])
FIGURES["ex2_q4"] = C(296, [4, 2])
# ====================================================================== exercice 3
FIGURES["en3"] = cartes("432 − 7")
FIGURES["ex3_q1"] = C(432, [-2, -5])
FIGURES["ex3_q2"] = C(425, [5, 2])
FIGURES["ex3_q3"] = C(432, [-2, -6])
FIGURES["ex3_q4"] = C(425, [7], vert=False, legende="425 + 7 = 432")
# ====================================================================== exercice 4
FIGURES["en4"] = cartes("450 − 30", "708 − 400", "510 − 2", "450 − 31")
FIGURES["ex4_q1"] = C(450, [-30])
FIGURES["ex4_q2"] = C(708, [-400])
FIGURES["ex4_q3"] = C(510, [-2])
FIGURES["ex4_q4"] = C(450, [-30, -1])
# ====================================================================== exercice 5
FIGURES["en5"] = cartes("375 − 9", "821 − 9", "375 − 10", "366 + 9")
FIGURES["ex5_q1"] = C(375, [-10, 1])
FIGURES["ex5_q2"] = C(821, [-10, 1])
FIGURES["ex5_q3"] = C(375, [-10])
FIGURES["ex5_q4"] = C(366, [4, 5])
# ====================================================================== exercice 6
FIGURES["en6"] = cartes("346 + ? = 350", "700 − ? = 695", "700 − 6", "700 − 4")
FIGURES["ex6_q1"] = C(346, [4], vert=False, legende="346 + 4 = 350")
FIGURES["ex6_q2"] = C(695, [5], vert=False, legende="695 + 5 = 700")
FIGURES["ex6_q3"] = C(700, [-6])
FIGURES["ex6_q4"] = C(700, [-4])
# ====================================================================== exercice 7 : l’erreur de Lina
FIGURES["en7"] = tikz(bulle(2.8, 1.5, "402 − 7 = 405", w=4.4) + t(2.8, 0.3, "le calcul de Lina", "aG"))
FIGURES["ex7_q1"] = tikz(faux_vrai("405", "395", legende_f="plus grand\\\\que 402 !", legende_v="plus petit\\\\que 402"))
FIGURES["ex7_q2"] = C(402, [-2, -5])
FIGURES["ex7_q3"] = C(395, [5, 2])
FIGURES["ex7_q4"] = C(402, [-2, -6])
# ====================================================================== exercice 8 : les vis
FIGURES["en8"] = tikz(carte(1.4, 0, "624", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "vis", "aG", "north")
                      + t(3.1, 0, "−", "big,text=otMuted") + carte(4.6, 0, "8", 2.2, 1.1, "red!70!black", "bigR", 7) + t(4.6, -0.75, "prises", "aR", "north"))
FIGURES["ex8_q1"] = C(624, [-4, -4])
FIGURES["ex8_q2"] = C(616, [4, 4])
FIGURES["ex8_q3"] = C(624, [-10, 1])
FIGURES["ex8_q4"] = C(616, [8], vert=False, legende="616 + 8 = 624")
# ====================================================================== exercice 9 : les feuilles
FIGURES["en9"] = tikz(carte(1.4, 0, "389", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "feuilles", "aG", "north")
                      + t(3.1, 0, "−", "big,text=otMuted") + carte(4.6, 0, "9", 2.2, 1.1, "red!70!black", "bigR", 7) + t(4.6, -0.75, "prises", "aR", "north"))
FIGURES["ex9_q1"] = C(389, [-9])
FIGURES["ex9_q2"] = C(380, [9])
FIGURES["ex9_q3"] = C(389, [-10])
FIGURES["ex9_q4"] = C(389, [-8])
# ====================================================================== exercice 10 : la réserve de 500 feuilles
FIGURES["en10"] = tikz(carte(1.4, 0, "500", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "feuilles au départ", "aG", "north"))
FIGURES["ex10_q1"] = C(500, [-7])
FIGURES["ex10_q2"] = C(493, [7])
FIGURES["ex10_q3"] = C(500, [-8])
FIGURES["ex10_q4"] = C(493, [7], vert=False, legende="493 + 7 = 500")
FIGURES["ex10_q5"] = C(500, [-6])
