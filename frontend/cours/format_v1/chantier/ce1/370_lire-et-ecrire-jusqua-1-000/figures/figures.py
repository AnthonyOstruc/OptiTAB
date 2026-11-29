# -*- coding: utf-8 -*-
"""Figures « album » de la notion 370 « Lire et écrire jusqu’à 1 000 » (CE1), refonte du 23/11 :
moins de texte, une image par idée du cours et par question des corrigés. Code couleur : centaines orange,
dizaines bleu, unités vert (outils/album_ce1.py)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
TW = 2.0          # largeur d’une colonne du tableau


def decomp(n):
    return n // 100, (n // 10) % 10, n % 10


def tab(n, surligne=()):
    c, d, u = decomp(n)
    return tikz(tableau(0, 0, (str(c), str(d), str(u)), surligne=surligne))


def lettres(n, morceaux):
    return tikz(nombre_colore(0, 1.1, n, "west") + mots(morceaux))


# ====================================================================== cours
def c_materiel():
    o = cube(0.0, 0.0) + t(0.065, -0.25, "1 unité", "aU", "north")
    o += barre(2.45, 0.0) + t(2.515, -0.25, "1 dizaine\\\\= 10", "aD", "north")
    o += plaque(4.6, 0.0) + t(5.25, -0.25, "1 centaine\\\\= 100", "aC", "north")
    return tikz(o)


def c_echange():
    o = t(0.0, 1.55, "10 unités", "aU", "west")
    o += "".join(cube(k * (S + 0.06), 0.58, S) for k in range(10))
    o += egal(2.45, 0.65, "=") + barre(2.95, 0.0) + t(3.3, 0.65, "1 dizaine", "aD", "west")
    o += t(0.0, -0.35, "10 dizaines", "aD", "west")
    o += "".join(barre(k * (S + 0.06), -2.1, S) for k in range(10))
    o += egal(2.45, -1.45, "=") + plaque(2.95, -2.1) + t(4.45, -1.45, "1 centaine", "aC", "west")
    return tikz(o)


def accolade(x1, x2, y, col, texte, st):
    return (f"\\draw[{col},line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});\n"
            + t((x1 + x2) / 2, y - 0.25, texte, st, "north"))


def c_compter():
    o, w = collection(3, 6, 8)
    xc2 = 3 * 1.3 + 2 * 0.18
    xd = xc2 + 0.55
    wd = 6 * S + 5 * 0.1
    xu = xd + wd + 0.55
    wu = 2 * S + 0.07
    o += accolade(0, xc2, -0.15, "colC", "300", "bigC") + accolade(xd, xd + wd, -0.15, "colD", "60", "bigD")
    o += accolade(xu, xu + wu, -0.15, "colU", "8", "bigU")
    o += t(w / 2, -1.5, "300 + 60 + 8 = 368", "big", "north")
    return tikz(o)


def c_valeur():
    o = tableau(0, 0, ("3", "3", "3"))
    for k, (v, r) in enumerate((("300", "C"), ("30", "D"), ("3", "U"))):
        x = TW / 2 + k * TW
        o += fleche(x, -1.85, x, -2.4, f"fl,draw={COUL[r]}") + t(x, -2.5, v, "big" + r, "north")
    return tikz(o)


def c_zero():
    o, w = collection(3, 0, 4)
    o += fleche(w / 2, -0.15, w / 2, -0.75)
    o += tableau(w / 2 - 1.5 * TW, -0.9, ("3", "0", "4"))
    return tikz(o)


def c_cents():
    o = ""
    for k, (n, morceaux, col) in enumerate((("200", [("deux-cents", "C")], "colC"), ("205", [("deux-cent", "C"), ("cinq", "U")], "colC"),
                                            ("80", [("quatre-vingts", "D")], "colD"), ("83", [("quatre-vingt", "D"), ("trois", "U")], "colD"))):
        y = -1.4 * k
        o += carte(1.0, y, n, 2.0, 1.0, col, "moy,text=" + col + ("!80!black" if col == "colC" else ""), 12)
        o += mots(morceaux, 2.4, y, "m" + str(k))
    return tikz(o)


def mille(texte):
    o, w = groupe_plaques(10, 0, 0)
    return tikz(o + t(w / 2, -1.75, texte, "aC", "north"))


FIGURES["c_materiel"] = c_materiel()
FIGURES["c_echange"] = c_echange()
FIGURES["c_compter"] = c_compter()
FIGURES["c_tableau"] = tab(368)
FIGURES["c_valeur"] = c_valeur()
FIGURES["c_zero"] = c_zero()
FIGURES["c_zero_erreur"] = tikz(faux_vrai("34", "304", legende_f="zéro oublié", legende_v="trois-cent-quatre"))
FIGURES["c_lettres"] = lettres(368, [("trois-cent", "C"), ("soixante", "D"), ("huit", "U")])
FIGURES["c_cents"] = c_cents()
FIGURES["c_mille"] = mille("10 centaines = 1\\,000 = mille")
FIGURES["c_suite"] = tikz(bande(["397", "398", "399", "400", "401"], 0, 0, sauts="+1", surligne=(3,)))
FIGURES["c_cent_en_cent"] = tikz(bande(["125", "225", "325", "425"], 0, 0, sauts="+100"))


# ====================================================================== exercice 1 : compter le matériel (325)
FIGURES["en1"] = tikz(collection(3, 2, 5)[0])
FIGURES["ex1_q1"] = tikz(collection(3, 2, 5, etiquettes=True)[0])
FIGURES["ex1_q2"] = tab(325)
FIGURES["ex1_q3"] = lettres(325, [("trois-cent", "C"), ("vingt", "D"), ("cinq", "U")])
FIGURES["ex1_q4"] = tikz(collection(3, 3, 5, nouveaux_d=1)[0] + t(2.6, -0.35, "une barre de plus : 335", "aV", "north"))


# ====================================================================== exercice 2 : nombres dictés
def dictee():
    o = ""
    for k, m in enumerate(("cent-sept", "quatre-cent-soixante", "neuf-cent-deux")):
        o += bulle(2.6, -1.5 * k, m, w=5.2)
    return tikz(o)


FIGURES["en2"] = dictee()
FIGURES["ex2_q1"] = tab(107)
FIGURES["ex2_q2"] = tab(460)
FIGURES["ex2_q3"] = tab(902)
FIGURES["ex2_q4"] = tikz(collection(1, 0, 7, etiquettes=True)[0])


# ====================================================================== exercice 3 : lire des cartes
def cartes3():
    o = ""
    for k, (lettre, n) in enumerate((("A", "180"), ("B", "508"), ("C", "790"), ("D", "1\\,000"))):
        x = 1.45 + (k % 2) * 3.4
        y = -(k // 2) * 1.9
        o += carte(x, y, n, 2.9, 1.15, "otNavy", "big,text=otNavy", 8) + t(x - 1.45, y + 0.62, lettre, "aG", "south west")
    return tikz(o)


FIGURES["en3"] = cartes3()
FIGURES["ex3_q1"] = lettres(180, [("cent", "C"), ("quatre-vingts", "D")])
FIGURES["ex3_q2"] = lettres(508, [("cinq-cent", "C"), ("huit", "U")])
FIGURES["ex3_q3"] = lettres(790, [("sept-cent", "C"), ("quatre-vingt-dix", "D")])
FIGURES["ex3_q4"] = mille("1\\,000 : mille")


# ====================================================================== exercice 4 : écrire les mots
def cartes4():
    o = ""
    for k, n in enumerate(("215", "381", "600", "80 et 83")):
        o += carte(1.5 + (k % 2) * 3.4, -(k // 2) * 1.6, n, 2.9, 1.15, "otNavy", "moy,text=otNavy", 8)
    return tikz(o)


FIGURES["en4"] = cartes4()
FIGURES["ex4_q1"] = lettres(215, [("deux-cent", "C"), ("quinze", "D")])
FIGURES["ex4_q2"] = lettres(381, [("trois-cent", "C"), ("quatre-vingt", "D"), ("un", "U")])
FIGURES["ex4_q3"] = tikz(nombre_colore(0, 1.1, 600, "west") + mots([("six-cents", "C")]) + t(0, -0.75, "rien après « cent » : il prend un s", "aG", "north west"))
FIGURES["ex4_q4"] = tikz(carte(0.9, 0.8, "80", 1.8, 1.0, "colD", "moy,text=colD", 12) + mots([("quatre-vingts", "D")], 2.2, 0.8, "a")
                         + carte(0.9, -0.6, "83", 1.8, 1.0, "colD", "moy,text=colD", 12) + mots([("quatre-vingt", "D"), ("trois", "U")], 2.2, -0.6, "b"))


# ====================================================================== exercice 5 : franchir une centaine
FIGURES["en5"] = tikz(bande(["397", "398", "?", "?", "401"], 0, 0) + bande(["598", "?", "600", "?", "602"], 0, -1.6))
FIGURES["ex5_q1"] = tikz(bande(["397", "398", "399", "400", "401"], 0, 0, sauts="+1", trouves=(2, 3)))
FIGURES["ex5_q2"] = tikz(bande(["598", "599", "600", "601", "602"], 0, 0, sauts="+1", trouves=(1, 3)))
FIGURES["ex5_q3"] = tikz(bande(["798", "799", "800"], 0, 0, sauts="+1", trouves=(2,)))
FIGURES["ex5_q4"] = tikz(bande(["998", "999", "1\\,000"], 0, 0, w=2.05, sauts="+1", trouves=(1,)))


# ====================================================================== exercice 6 : de cent en cent
FIGURES["en6"] = tikz(bande(["250", "350", "?", "?", "?"], 0, 0) + bande(["125", "?", "?", "?", "?"], 0, -1.6))
FIGURES["ex6_q1"] = tikz(bande(["250", "350", "450", "550", "650"], 0, 0, sauts="+100", trouves=(2, 3, 4)))
FIGURES["ex6_q2"] = tikz(bande(["125", "225", "325", "425", "525"], 0, 0, sauts="+100", trouves=(1, 2, 3, 4)))


def memes_chiffres():
    o = ""
    for k, n in enumerate(("125", "225", "325", "425", "525")):
        o += t(k * 1.75, 0, f"\\textcolor{{colC!80!black}}{{{n[0]}}}\\textcolor{{otMuted}}{{{n[1:]}}}", "moy", "west")
    o += t(0, -0.75, "seul le chiffre des centaines change", "aC", "north west")
    return tikz(o)


FIGURES["ex6_q3"] = memes_chiffres()


# ====================================================================== exercice 7 : le stock de cubes
def boite(x, y, v, col):
    w, h = (1.15, 0.75) if v == "100" else (0.8, 0.6)
    return carte(x + w / 2, y + h / 2, v, w, h, col, "a,text=" + col + ("!80!black" if col == "colC" else ""), 16)


def stock(c, d, u, x0=0.0, y0=0.0, titre=""):
    """Boîtes de 100 sur une première ligne, boîtes de 10 et cubes isolés sur la ligne du dessous."""
    o, x = "", x0
    for k in range(c):
        o += boite(x, y0, "100", "colC")
        x += 1.27
    x = x0
    for k in range(d):
        o += boite(x, y0 - 0.85, "10", "colD")
        x += 0.9
    o += groupe_cubes(u, x + 0.15, y0 - 0.85, par_col=4)[0]
    if titre:
        o += t(x0, y0 + 1.0, titre, "aN", "west")
    return o


FIGURES["en7"] = tikz(stock(4, 2, 7, 0, 0, "stock A") + stock(4, 7, 2, 0, -2.6, "stock B"))
FIGURES["ex7_q1"] = tikz(stock(4, 2, 7) + t(0, -1.15, "400 + 20 + 7 = 427", "big", "north west"))
FIGURES["ex7_q2"] = lettres(427, [("quatre-cent", "C"), ("vingt", "D"), ("sept", "U")])
FIGURES["ex7_q3"] = tikz(stock(4, 7, 2) + t(0, -1.15, "400 + 70 + 2 = 472", "big", "north west"))
FIGURES["ex7_q4"] = tikz(tableau(0, 0, ("4", "2", "7"), surligne=(1,)) + t(1.5 * TW, -2.0, "le 2 vaut 2 dizaines = 20", "aD", "north"))


# ====================================================================== exercice 8 : dix centaines
def dix_plaques(numeros=False):
    o, w = groupe_plaques(10, 0, 0)
    if numeros:
        for k in range(10):
            i, j = k % 5, k // 5
            o += t(i * 1.48 + 0.65, -j * 1.48 + 0.65, str(k + 1), "aC")
    return o, w


FIGURES["en8"] = tikz(dix_plaques()[0])
FIGURES["ex8_q1"] = tikz(dix_plaques(True)[0])
FIGURES["ex8_q2"] = mille("10 centaines = 1\\,000 unités")
FIGURES["ex8_q3"] = tikz(carte(1.4, 0, "1\\,000", 2.8, 1.15, "colC", "bigC", 12) + mots([("mille", "C")], 3.2, 0, "m"))
FIGURES["ex8_q4"] = tikz(plaque(0, 0) + egal(1.9, 0.65, "=") + "".join(barre(2.4 + k * (S + 0.06), 0) for k in range(10))
                         + t(0, -0.3, "1 plaque = 10 barres\\\\10 plaques = 100 barres", "aD", "north west"))


# ====================================================================== exercice 9 : le zéro oublié
FIGURES["en9"] = tikz(bulle(2.6, 1.4, "quatre-cent-cinq", w=5.2) + carte(2.6, -0.3, "45", 2.4, 1.15, "otNavy", "big,text=otNavy", 8)
                      + t(2.6, -1.05, "ce qu’a écrit Noé", "aG", "north"))
FIGURES["ex9_q1"] = tikz(collection(4, 0, 5, etiquettes=True)[0])
FIGURES["ex9_q2"] = tab(405)
FIGURES["ex9_q3"] = tikz(faux_vrai("45", "405", legende_f="pas de dizaines\\\\écrites", legende_v="0 dizaine :\\\\on écrit 0"))


# ====================================================================== exercice 10 : cartes à indices
def indices():
    o = ""
    for k, (lettre, d) in enumerate((("A", "1 dizaine"), ("B", "0 dizaine"))):
        x = 1.6 + k * 3.7
        o += carte(x, 0, "", 3.2, 2.1, "otNavy", fond=5) + t(x - 1.6, 1.12, "carte " + lettre, "aN", "south west")
        o += t(x, 0.55, "6 centaines", "aC") + t(x, 0, d, "aD") + t(x, -0.55, "4 unités", "aU")
    return tikz(o)


FIGURES["en10"] = indices()
FIGURES["ex10_q1"] = tab(614)
FIGURES["ex10_q2"] = lettres(614, [("six-cent", "C"), ("quatorze", "D")])
FIGURES["ex10_q3"] = tab(604)
FIGURES["ex10_q4"] = tikz(faux_vrai("640", "604", legende_f="4 dizaines :\\\\faux", legende_v="0 dizaine,\\\\4 unités"))
