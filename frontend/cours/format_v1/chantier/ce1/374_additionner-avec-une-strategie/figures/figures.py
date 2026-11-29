# -*- coding: utf-8 -*-
"""Figures « album » de la notion 374 « Additionner avec une stratégie » (CE1), refonte du 23/11.
Droites vides avec des sauts : au-dessus on ajoute (bleu), en dessous on retire (rouge)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def D(valeurs, sauts, **kw):
    return tikz(droite_sauts(valeurs, sauts, **kw))


def detour(depart, ajout, rond, vertes=True, cache=False):
    """depart + ajout par le détour : + rond, puis − (rond − ajout)."""
    arrivee, haut = depart + ajout, depart + rond
    return D([depart, haut, arrivee], [(depart, haut, f"+{rond}"), (haut, arrivee, f"−{rond - ajout}")],
             vertes=(arrivee,) if vertes else (), cachees=(arrivee,) if cache else ())


def addition(texte, ok_=True):
    return t(0, 0, texte, "big", "west")


# ====================================================================== cours
FIGURES["c_dizaines"] = D([352, 392], [(352, 392, "+40")], vertes=(392,))
FIGURES["c_centaine"] = D([380, 400, 430], [(380, 400, "+20"), (400, 430, "+30")], vertes=(430,))
FIGURES["c_centaines"] = D([215, 515], [(215, 515, "+300")], vertes=(515,))
FIGURES["c_decomposer"] = D([143, 243, 263, 268], [(143, 243, "+100"), (243, 263, "+20"), (263, 268, "+5")], vertes=(268,))
FIGURES["c_plus9"] = detour(246, 9, 10)
FIGURES["c_plus29"] = detour(133, 29, 30)
FIGURES["c_complement"] = D([382, 390, 400], [(382, 390, "+8"), (390, 400, "+10")]) .replace("\\end{tikzpicture}", t(0.6, -1.1, "8 + 10 = 18", "big", "north west") + "\\end{tikzpicture}")
FIGURES["c_erreur"] = tikz(faux_vrai("257", "255", legende_f="+10 puis +1", legende_v="+10 puis −1"))


def choisir():
    o = ""
    for k, (calc, idee) in enumerate((("246 + 9", "presque 10 : détour"), ("352 + 40", "des dizaines"), ("143 + 125", "je décompose"))):
        y = -1.35 * k
        o += carte(1.5, y, calc, 3.0, 1.0, "otNavy", "moy,text=otNavy", 7) + t(3.25, y, idee, "aN", "west")
    return tikz(o)


FIGURES["c_choisir"] = choisir()
FIGURES["c_ordre"] = tikz(t(0, 0.7, "8 + 175 = 175 + 8 = 183", "big", "west") + t(0, -0.2, "je pars du plus grand nombre", "aG", "west"))


# ====================================================================== exercice 1 : 234 + 60…
FIGURES["en1"] = None
FIGURES["ex1_q1"] = D([234, 294], [(234, 294, "+60")], vertes=(294,))
FIGURES["ex1_q2"] = D([407, 607], [(407, 607, "+200")], vertes=(607,))
FIGURES["ex1_q3"] = D([650, 700, 720], [(650, 700, "+50"), (700, 720, "+20")], vertes=(720,))
FIGURES["ex1_q4"] = D([234, 294], [(234, 294, "+60")])


# ====================================================================== exercice 2 : + 9, + 19, + 29
def cartes(*calc):
    o = ""
    for k, c in enumerate(calc):
        o += carte(1.6 + (k % 2) * 3.45, -(k // 2) * 1.35, c, 3.2, 1.0, "otNavy", "a,text=otNavy", 7)
    return tikz(o)


FIGURES["en1"] = cartes("234 + 60", "407 + 200", "650 + 70", "234 + ? = 294")
FIGURES["en2"] = cartes("168 + 9", "472 + 19", "351 + 29", "168 + ? = 177")
FIGURES["ex2_q1"] = detour(168, 9, 10)
FIGURES["ex2_q2"] = detour(472, 19, 20)
FIGURES["ex2_q3"] = detour(351, 29, 30)
FIGURES["ex2_q4"] = D([168, 177], [(168, 177, "+9")])


# ====================================================================== exercice 3 : détour par vingt (175 + 19)
FIGURES["en3"] = cartes("175 + 19")
FIGURES["ex3_q1"] = D([175, 195], [(175, 195, "+20")], vertes=(195,))
FIGURES["ex3_q2"] = detour(175, 19, 20)
FIGURES["ex3_q3"] = D([175, 194], [(175, 194, "+19")])
FIGURES["ex3_q4"] = detour(175, 29, 30)


# ====================================================================== exercice 4 : additions courtes
FIGURES["en4"] = cartes("60 + 29", "401 + 9", "60 + 39", "60 + ? = 89")
FIGURES["ex4_q1"] = detour(60, 29, 30)
FIGURES["ex4_q2"] = detour(401, 9, 10)
FIGURES["ex4_q3"] = detour(60, 39, 40)
FIGURES["ex4_q4"] = D([60, 89], [(60, 89, "+29")])


# ====================================================================== exercice 5 : compléter
FIGURES["en5"] = cartes("68 + ? = 70", "275 + ? = 300", "68 + 12", "68 + ? = 100")
FIGURES["ex5_q1"] = D([68, 70], [(68, 70, "+2")])
FIGURES["ex5_q2"] = D([275, 280, 300], [(275, 280, "+5"), (280, 300, "+20")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "5 + 20 = 25", "big", "north west") + "\\end{tikzpicture}")
FIGURES["ex5_q3"] = D([68, 70, 80], [(68, 70, "+2"), (70, 80, "+10")], vertes=(80,))
FIGURES["ex5_q4"] = D([68, 70, 100], [(68, 70, "+2"), (70, 100, "+30")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "2 + 30 = 32", "big", "north west") + "\\end{tikzpicture}")


# ====================================================================== exercice 6 : décomposer le nombre ajouté
FIGURES["en6"] = cartes("246 + 132", "378 + 45", "246 + ? = 378", "246 + 142")
FIGURES["ex6_q1"] = D([246, 346, 376, 378], [(246, 346, "+100"), (346, 376, "+30"), (376, 378, "+2")], vertes=(378,))
FIGURES["ex6_q2"] = D([378, 418, 423], [(378, 418, "+40"), (418, 423, "+5")], vertes=(423,))
FIGURES["ex6_q3"] = D([246, 346, 376, 378], [(246, 346, "+100"), (346, 376, "+30"), (376, 378, "+2")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "100 + 30 + 2 = 132", "big", "north west") + "\\end{tikzpicture}")
FIGURES["ex6_q4"] = D([246, 346, 386, 388], [(246, 346, "+100"), (346, 386, "+40"), (386, 388, "+2")], vertes=(388,))


# ====================================================================== exercice 7 : les cahiers
FIGURES["en7"] = tikz(carte(1.4, 0, "287", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "cahiers", "aG", "north")
                      + t(3.1, 0, "+", "big,text=otMuted") + carte(4.6, 0, "80", 2.2, 1.1, "colC", "bigC", 12) + t(4.6, -0.75, "livrés", "aC", "north"))
FIGURES["ex7_q1"] = D([287, 367], [(287, 367, "+80")], vertes=(367,))
FIGURES["ex7_q2"] = D([287, 367, 368], [(287, 367, "+80"), (367, 368, "+1")], vertes=(368,))
FIGURES["ex7_q3"] = D([287, 377], [(287, 377, "+90")], vertes=(377,))
FIGURES["ex7_q4"] = D([287, 290, 300], [(287, 290, "+3"), (290, 300, "+10")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "3 + 10 = 13", "big", "north west") + "\\end{tikzpicture}")


# ====================================================================== exercice 8 : l’erreur de Lina (327 + 29)
FIGURES["en8"] = tikz(bulle(2.8, 1.55, "327 + 29 :\\\\j’ajoute 30, puis encore 1", w=6.6, h=1.45) + carte(2.8, -0.2, "358", 2.4, 1.1, "otNavy", "big,text=otNavy", 7)
                      + t(2.8, -0.95, "le résultat de Lina", "aG", "north"))
FIGURES["ex8_q1"] = D([327, 357], [(327, 357, "+30")], vertes=(357,))
FIGURES["ex8_q2"] = D([327, 357, 358], [(327, 357, "+30"), (357, 358, "+1")]).replace("\\end{tikzpicture}", croix(7.7, 1.45, 1.0) + "\\end{tikzpicture}")
FIGURES["ex8_q3"] = detour(327, 29, 30)
FIGURES["ex8_q4"] = detour(327, 39, 40)


# ====================================================================== exercice 9 : les livres
FIGURES["en9"] = tikz(carte(1.4, 0, "456", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "livres", "aG", "north")
                      + t(3.1, 0, "+", "big,text=otMuted") + carte(4.6, 0, "19", 2.2, 1.1, "colC", "bigC", 12) + t(4.6, -0.75, "reçus", "aC", "north"))
FIGURES["ex9_q1"] = detour(456, 19, 20)
FIGURES["ex9_q2"] = detour(456, 29, 30)
FIGURES["ex9_q3"] = D([456, 460, 500], [(456, 460, "+4"), (460, 500, "+40")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "4 + 40 = 44", "big", "north west") + "\\end{tikzpicture}")
FIGURES["ex9_q4"] = D([475, 480, 500], [(475, 480, "+5"), (480, 500, "+20")], vertes=(500,))


# ====================================================================== exercice 10 : les cartes
FIGURES["en10"] = tikz(carte(1.4, 0, "238", 2.8, 1.1, "otNavy", "big,text=otNavy", 7) + t(1.4, -0.75, "cartes au départ", "aG", "north"))
FIGURES["ex10_q1"] = D([238, 278, 285], [(238, 278, "+40"), (278, 285, "+7")], vertes=(285,))
FIGURES["ex10_q2"] = D([238, 288, 295], [(238, 288, "+50"), (288, 295, "+7")], vertes=(295,))
FIGURES["ex10_q3"] = detour(238, 29, 30)
FIGURES["ex10_q4"] = D([238, 240, 300], [(238, 240, "+2"), (240, 300, "+60")]).replace("\\end{tikzpicture}", t(0.2, -1.1, "2 + 60 = 62", "big", "north west") + "\\end{tikzpicture}")
FIGURES["ex10_q5"] = tikz(faux_vrai("269", "267", legende_f="+30 puis +1", legende_v="+30 puis −1"))
