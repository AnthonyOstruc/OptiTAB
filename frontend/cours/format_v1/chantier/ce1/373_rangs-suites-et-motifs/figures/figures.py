# -*- coding: utf-8 -*-
"""Figures « album » de la notion 373 « Rangs, suites et motifs » (CE1), refonte du 23/11.
Motifs en formes de couleur (A disque orange, B carré bleu, C triangle vert), files de personnages, suites avec leur règle."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def e(n):
    """Rang écrit à la française : 1er, 2e, 63e."""
    return "1\\textsuperscript{er}" if n == 1 else f"{n}\\textsuperscript{{e}}"


def lettre_au_rang(motif, r):
    return motif[(r - 1) % len(motif)]


def extrait(motif, debut, fin, surligne_rang=None):
    lettres = [lettre_au_rang(motif, r) for r in range(debut, fin + 1)]
    s = () if surligne_rang is None else (surligne_rang - debut,)
    return frise(lettres, numeros=debut, surligne=s)


def rangs(debut, fin, vert=(), orange=(), w=1.15):
    return bande([e(r) for r in range(debut, fin + 1)], 0, 0, w=w, ecart=0.1,
                 trouves=tuple(r - debut for r in vert), surligne=tuple(r - debut for r in orange), police="a")


# ====================================================================== cours
def c_rang():
    o = ""
    for k in range(6):
        o += bonhomme(k * 0.9, 0, "colC" if k == 2 else "otNavy") + t(k * 0.9, -0.2, e(k + 1), "a" if k != 2 else "aC", "north")
    o += f"\\draw[flG] (-0.3,1.45) -- (0.9,1.45);\n" + t(-0.3, 1.65, "tête de la file", "petit", "south west")
    return tikz(o + t(1.8, -0.85, "troisième", "aC", "north"))


FIGURES["c_rang"] = c_rang()
FIGURES["c_devant"] = tikz(file_personnes(4, 3, e(5)))
FIGURES["c_total"] = tikz(carte(1.0, 0, "4", 1.6, 1.0, "otNavy", "big,text=otNavy", 7) + t(1.0, -0.7, "devant", "aN", "north")
                          + t(2.15, 0, "+", "big,text=otMuted") + carte(3.3, 0, "1", 1.6, 1.0, "colC", "bigC", 12) + t(3.3, -0.7, "toi", "aC", "north")
                          + t(4.45, 0, "+", "big,text=otMuted") + carte(5.6, 0, "3", 1.6, 1.0, "otGreenDark", "big,text=otGreenDark", 10)
                          + t(5.6, -0.7, "derrière", "aV", "north") + t(6.75, 0, "= 8", "big", "west"))
FIGURES["c_motif"] = tikz(frise(list("ABCABCABC"), numeros=1, groupes=3))
FIGURES["c_loin"] = tikz(frise([lettre_au_rang("ABC", r) for r in range(10, 16)], numeros=10, groupes=3, surligne=(4,)))
FIGURES["c_plus5"] = tikz(bande(["40", "45", "50", "55", "60"], 0, 0, w=1.3, sauts="+5"))
FIGURES["c_double"] = None
FIGURES["c_grandit"] = tikz(bande(["2", "3", "5", "8", "12"], 0, 0, w=1.3) +
                            "".join(t(0.65 + k * 1.45 + 0.725, 0.95, f"+{k + 1}", "a,text=otNavy", "south") +
                                    f"\\draw[flG] ({0.65 + k * 1.45 + 0.12:.3f},0.535) to[bend left=55] ({0.65 + (k + 1) * 1.45 - 0.12:.3f},0.535);\n"
                                    for k in range(4)))
FIGURES["c_rang_valeur"] = tikz(bande(["40", "45", "50", "55"], 0, 0, w=1.3, surligne=(2,))
                                + "".join(t(0.65 + k * 1.45, -0.62, e(k + 1), "petit", "north") for k in range(4))
                                + t(0, -1.25, "le 3\\textsuperscript{e} nombre vaut 50", "aC", "north west"))
FIGURES["c_mots_rangs"] = tikz(mots([("premier", "N")], 0, 1.4, "a") + t(3.0, 1.4, "1\\textsuperscript{er}", "big", "west")
                               + mots([("deuxième", "N")], 0, 0, "b") + t(3.0, 0, "2\\textsuperscript{e}", "big", "west")
                               + mots([("centième", "N")], 0, -1.4, "c") + t(3.0, -1.4, "100\\textsuperscript{e}", "big", "west"))


# ====================================================================== exercice 1 : motif AB
FIGURES["en1"] = tikz(frise(list("ABABAB") + ["…"], numeros=1))
FIGURES["ex1_q1"] = tikz(frise(list("ABABAB"), numeros=1, groupes=2))
FIGURES["ex1_q2"] = tikz(extrait("AB", 37, 41, 39))
FIGURES["ex1_q3"] = tikz(extrait("AB", 37, 41, 38))
FIGURES["ex1_q4"] = tikz(extrait("AB", 37, 41, 40))
FIGURES["ex1_q5"] = tikz(extrait("AB", 37, 41, 41))


# ====================================================================== exercice 2 : 63e
FIGURES["en2"] = tikz(bonhomme(0, 0, "colC", 1.3, 1.3) + carte(1.9, 0.7, e(63), 1.6, 1.0, "colC", "bigC", 12) + t(0, -0.2, "le coureur", "aC", "north"))
FIGURES["ex2_q1"] = tikz(file_personnes(62, 0, e(63), legendes=True))
FIGURES["ex2_q2"] = tikz(rangs(61, 65, vert=(62,), orange=(63,)))
FIGURES["ex2_q3"] = tikz(rangs(61, 65, vert=(64,), orange=(63,)))
FIGURES["ex2_q4"] = tikz(file_personnes(69, 0, e(70)))
FIGURES["ex2_q5"] = tikz(rangs(63, 70, vert=(64, 65, 66, 67, 68, 69, 70), orange=(63,), w=1.05) + t(0, -0.85, "7 coureurs derrière", "aV", "north west"))


# ====================================================================== exercice 3 : la 100e place
FIGURES["en3"] = tikz(bande([e(1), e(2), e(3), "…", e(104), e(105)], 0, 0, w=1.3, ecart=0.1, police="a") + t(0, -0.85, "une file de 105 places", "aG", "north west"))
FIGURES["ex3_q1"] = tikz(rangs(98, 101, vert=(100,), orange=(99,), w=1.4) + t(0, -0.85, "après le 99\\textsuperscript{e} : le centième", "aV", "north west"))
FIGURES["ex3_q2"] = tikz(rangs(97, 100, vert=(98,), orange=(99,), w=1.4))
FIGURES["ex3_q3"] = tikz(file_personnes(99, 0, e(100)))
FIGURES["ex3_q4"] = tikz(rangs(100, 105, vert=(101, 102, 103, 104, 105), orange=(100,), w=1.3) + t(0, -0.85, "5 personnes derrière", "aV", "north west"))
FIGURES["ex3_q5"] = tikz(file_personnes(100, 0, e(101)))


# ====================================================================== exercice 4 : motif ABC
FIGURES["en4"] = tikz(frise(list("ABCABCABC") + ["…"], numeros=1))
FIGURES["ex4_q1"] = tikz(frise(list("ABCABCABC"), numeros=1, groupes=3))
FIGURES["ex4_q2"] = tikz(extrait("ABC", 58, 63, 60))
FIGURES["ex4_q3"] = tikz(extrait("ABC", 58, 63, 59))
FIGURES["ex4_q4"] = tikz(extrait("ABC", 58, 63, 61))
FIGURES["ex4_q5"] = tikz(extrait("ABC", 58, 63, 63))


# ====================================================================== exercices 5 à 8 : suites de nombres
def suite(vals, regle, inconnues=(), trouves=(), w=1.3):
    nombres = ["?" if k in inconnues else str(v) for k, v in enumerate(vals)]
    return tikz(bande(nombres, 0, 0, w=w, ecart=0.12, sauts=regle, trouves=trouves))


def suite_grandit(vals, inconnues=(), trouves=(), w=1.15):
    nombres = ["?" if k in inconnues else str(v) for k, v in enumerate(vals)]
    o = bande(nombres, 0, 0, w=w, ecart=0.12, trouves=trouves)
    for k in range(len(vals) - 1):
        x1 = k * (w + 0.12) + w / 2 + 0.12
        x2 = (k + 1) * (w + 0.12) + w / 2 - 0.12
        o += f"\\draw[flG] ({x1:.3f},0.535) to[bend left=55] ({x2:.3f},0.535);\n" + t((x1 + x2) / 2, 0.98, "?" if (k + 1) in inconnues else f"+{vals[k + 1] - vals[k]}", "a,text=otNavy", "south")
    return tikz(o)


S5 = [125, 135, 145, 155, 165]
FIGURES["en5"] = suite(S5, "+10", inconnues=(3, 4))
FIGURES["ex5_q1"] = suite(S5, "+10", trouves=(3, 4))
FIGURES["ex5_q2"] = suite(S5[:4], "+10", trouves=(0, 1, 2, 3))
FIGURES["ex5_q3"] = suite([155, 165, 175], "+10", trouves=(2,))
FIGURES["ex5_q4"] = tikz(bande([str(v) for v in S5], 0, 0, w=1.3, ecart=0.12) + "".join(t(0.65 + k * 1.42, -0.62, str(k + 1), "petit", "north") for k in range(5))
                         + t(0, -1.2, "5 nombres", "aN", "north west"))
FIGURES["ex5_q5"] = tikz(faux_vrai("165", "175", legende_f="recopié", legende_v="165 + 10"))

S6 = [2, 4, 8, 16, 32, 64]
FIGURES["en6"] = suite_grandit(S6[:4] + [32, 64], inconnues=(4, 5), w=1.1)
FIGURES["ex6_q1"] = suite_grandit(S6, trouves=(4, 5), w=1.1)
FIGURES["ex6_q2"] = suite_grandit(S6[:4], trouves=(0, 1, 2, 3), w=1.2)
FIGURES["ex6_q3"] = suite_grandit([32, 64, 128], trouves=(2,), w=1.4)
FIGURES["c_double"] = suite_grandit([3, 6, 12, 24, 48], w=1.25)
FIGURES["ex6_q4"] = tikz(bande([str(v) for v in S6], 0, 0, w=1.15, ecart=0.1) + "".join(t(0.575 + k * 1.25, -0.62, str(k + 1), "petit", "north") for k in range(6))
                         + t(0, -1.2, "6 nombres", "aN", "north west"))
FIGURES["ex6_q5"] = tikz(faux_vrai("64", "128", legende_f="recopié", legende_v="le double de 64"))

S7 = [1 + 2 * k for k in range(12)]
FIGURES["en7"] = suite(S7[:4] + [9], "+2", inconnues=(4,), w=1.15)


def douze():
    o = bande([str(v) for v in S7[:6]], 0, 0, w=1.0, ecart=0.1) + bande([str(v) for v in S7[6:]], 0, -1.7, w=1.0, ecart=0.1, trouves=(5,))
    o += "".join(t(0.5 + k * 1.1, -0.6, e(k + 1), "petit", "north") for k in range(6))
    o += "".join(t(0.5 + k * 1.1, -2.3, e(k + 7), "petit", "north") for k in range(6))
    return tikz(o)


FIGURES["ex7_q1"] = douze()
FIGURES["ex7_q2"] = suite(S7[:4], "+2", trouves=(0, 1, 2, 3), w=1.15)
FIGURES["ex7_q3"] = suite([21, 23, 25], "+2", trouves=(2,))
FIGURES["ex7_q4"] = tikz(t(0, 0, "du 1\\textsuperscript{er} au 12\\textsuperscript{e} : 12 nombres", "a", "west"))
FIGURES["ex7_q5"] = tikz(faux_vrai("23", "25", legende_f="recopié", legende_v="23 + 2"))

S8 = [1, 2, 4, 7, 11, 16, 22]
FIGURES["en8"] = suite_grandit(S8[:5] + [16, 22], inconnues=(5, 6), w=1.0)
FIGURES["ex8_q1"] = suite_grandit(S8, trouves=(5, 6), w=1.0)
FIGURES["ex8_q2"] = suite_grandit(S8[:4], trouves=(0, 1, 2, 3))
FIGURES["ex8_q3"] = suite_grandit([16, 22, 29], trouves=(2,), w=1.3)
FIGURES["ex8_q4"] = tikz(bande([str(v) for v in S8], 0, 0, w=1.0, ecart=0.1) + "".join(t(0.5 + k * 1.1, -0.62, str(k + 1), "petit", "north") for k in range(7))
                         + t(0, -1.2, "7 nombres", "aN", "north west"))
FIGURES["ex8_q5"] = tikz(faux_vrai("22", "29", legende_f="recopié", legende_v="22 + 7"))


# ====================================================================== exercice 9 : 37e sur 100
FIGURES["en9"] = tikz(file_personnes(36, 63, e(37), legendes=False))
FIGURES["ex9_q1"] = tikz(file_personnes(36, 63, e(37), cotes=("derriere",)))
FIGURES["ex9_q2"] = tikz(file_personnes(36, 63, e(37), cotes=("devant",)))
FIGURES["ex9_q3"] = tikz(carte(1.0, 0, "36", 1.6, 1.0, "otNavy", "big,text=otNavy", 7) + t(1.0, -0.7, "devant", "aN", "north")
                         + t(2.15, 0, "+", "big,text=otMuted") + carte(3.3, 0, "1", 1.6, 1.0, "colC", "bigC", 12) + t(3.3, -0.7, "toi", "aC", "north")
                         + t(4.45, 0, "+", "big,text=otMuted") + carte(5.6, 0, "63", 1.6, 1.0, "otGreenDark", "big,text=otGreenDark", 10)
                         + t(5.6, -0.7, "derrière", "aV", "north") + t(6.75, 0, "= 100", "big", "west"))
FIGURES["ex9_q4"] = tikz(rangs(35, 38, vert=(36,), orange=(37,), w=1.3) + t(0, -0.85, "on prend la place du 36\\textsuperscript{e}", "aV", "north west"))
FIGURES["ex9_q5"] = tikz(file_personnes(35, 64, e(36)))


# ====================================================================== exercice 10 : frise AAB
FIGURES["en10"] = tikz(frise(list("AABAABAAB") + ["…"], numeros=1))
FIGURES["ex10_q1"] = tikz(frise(list("AABAABAAB"), numeros=1, groupes=3))
FIGURES["ex10_q2"] = tikz(extrait("AAB", 28, 31, 30))
FIGURES["ex10_q3"] = tikz(extrait("AAB", 28, 31, 31))
FIGURES["ex10_q4"] = tikz(frise(list("AABAAB"), numeros=1, groupes=3, surligne=(2, 5)) + t(0, -1.2, "1 B par motif ; 30 places = 10 motifs : 10 B", "aD", "north west"))
FIGURES["ex10_q5"] = tikz(t(0, 0, "30 places : 10 motifs, donc 20 A", "aC", "west") + t(0, -0.7, "la 31\\textsuperscript{e} place : encore un A", "aC", "west")
                          + t(0, -1.55, "20 + 1 = 21", "big", "west"))
