# -*- coding: utf-8 -*-
"""Figures « album » de la notion 384 « Comparer deux quantités » (CE1), refonte du 23/11.
Deux barres alignées à gauche : la plus grande en haut, la plus petite dessous, l’écart en pointillé au bout de la plus
petite. « ? » pour la quantité cherchée, réponse en vert ; opérations posées pour calculer et vérifier."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403
from album_ce1 import _case  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
W, H = 5.4, 0.78


def duo(gn, g, pn, p, cache=None, vert=None, unite=""):
    """Barre du grand (g) en haut, du petit (p) dessous, écart au bout. cache / vert : "g", "p" ou "e"."""
    def lab(cle, v):
        return "?" if cache == cle else f"{nb(v)}{unite if cle != 'e' else ''}"

    def et(cle):
        return "cache" if cache == cle else ("vert" if vert == cle else "")
    e = g - p
    lp = W if e == 0 else min(W * p / g, W - 1.7)
    o = _case(0, W, -H, 0, lab("g", g), et("g")) + t(-0.12, -H / 2, gn, "a,text=otNavy", "east")
    y1, y0 = -H - 0.3, -2 * H - 0.3
    o += _case(0, lp, y0, y1, lab("p", p), et("p")) + t(-0.12, (y0 + y1) / 2, pn, "a,text=otNavy", "east")
    if e > 0:
        if et("e"):
            o += _case(lp, W, y0, y1, lab("e", e), et("e"))
        else:
            o += f"\\draw[otMuted,line width=0.9pt,dash pattern=on 3pt off 2pt] ({lp:.3f},{y0:.3f}) rectangle ({W:.3f},{y1:.3f});\n"
            o += t((lp + W) / 2, (y0 + y1) / 2, lab("e", e), "moy,text=otMuted")
        o += t((lp + W) / 2, y0 - 0.1, "écart", "petit,text=otMuted", "north")
    return o


def D(gn, g, pn, p, cache=None, vert=None, texte=None, col="otNavy", unite=""):
    o = duo(gn, g, pn, p, cache, vert, unite)
    if texte:
        o += t(W / 2, -2.75, texte, f"moy,text={col}", "north")
    return tikz(o)


def calcul(gn, g, pn, p, cache, txt, unite=""):
    return tikz(duo(gn, g, pn, p, cache, None, unite) + carte(W / 2, -3.2, txt, 3.4, 0.95, "otNavy", "moy,text=otNavy", 7))


def pose_add(ops, legende):
    return tikz(addition_posee(ops) + t(1.4, -3.78, legende, "moy,text=otGreenDark", "north"))


def pose_sous(a, b, legende):
    return tikz(soustraction_posee(a, b) + t(1.4, -3.78, legende, "moy,text=otGreenDark", "north"))


def egalite(txt, legende=None):
    o = carte(2.6, 0, txt, 5.2, 1.1, "otGreenDark", "big,text=otGreenDark", 10, epais=1.3)
    if legende:
        o += t(2.6, -0.8, legende, "moy,text=otNavy", "north")
    return tikz(o)


# ====================================================================== cours (exemples : 150 / 120, 75 / 90, 64 / 64 — absents des exercices)
FIGURES["c_barres"] = D("Tom", 150, "Léa", 120, texte="Tom a le plus")
FIGURES["c_ecart"] = D("Tom", 150, "Léa", 120, cache="e", texte="écart = 150 − 120")
FIGURES["c_ecart_pose"] = pose_sous(150, 120, "l’écart est 30")
FIGURES["c_plus"] = D("Ali", 90, "Eva", 75, cache="g", texte="15 de plus que Eva")
FIGURES["c_plus_pose"] = pose_add([75, 15], "Ali a 90 billes")
FIGURES["c_moins"] = D("Ali", 90, "Eva", 75, cache="p", texte="15 de moins que Ali")
FIGURES["c_moins_pose"] = pose_sous(90, 15, "Eva a 75 billes")
FIGURES["c_egal"] = D("Max", 64, "Ana", 64, texte="autant : écart 0")
FIGURES["c_verifier"] = pose_add([120, 30], "120 + 30 = 150 : juste")
FIGURES["c_change"] = D("Tom", 150, "Léa", 125, vert="e", texte="Léa + 5 : l’écart baisse de 5")


# ====================================================================== série standard
def serie(k, gn, g, pn, p, cherche, en_txt, calc_txt, q3, q4, unite=""):
    cache = {"grand": "g", "petit": "p", "ecart": "e"}[cherche]
    plus_grand = gn
    FIGURES[f"en{k}"] = D(gn, g, pn, p, cache=cache, texte=en_txt, unite=unite)
    FIGURES[f"ex{k}_q1"] = D(gn, g, pn, p, cache=cache, texte=f"le plus grand : {plus_grand}", col="otGreenDark", unite=unite)
    FIGURES[f"ex{k}_q2"] = calcul(gn, g, pn, p, cache, calc_txt, unite)
    FIGURES[f"ex{k}_q3"] = q3
    FIGURES[f"ex{k}_q4"] = q4
    FIGURES[f"ex{k}_q5"] = D(gn, g, pn, p + 5, vert="e", texte=f"{pn} + 5 : écart {g - p - 5}", unite=unite)


serie(1, "Noé", 153, "Lina", 125, "grand", "Noé : 28 de plus", "125 + 28", pose_add([125, 28], "Noé a 153 cartes"), pose_sous(153, 125, "153 − 125 = 28"))
serie(2, "école 1", 238, "école 2", 196, "ecart", "l’écart ?", "238 − 196", pose_sous(238, 196, "l’écart est 42"), pose_add([196, 42], "196 + 42 = 238"))
serie(3, "rouge", 221, "bleu", 175, "grand", "le bleu : 46 de moins", "175 + 46", pose_add([175, 46], "221 cubes rouges"), pose_sous(221, 175, "221 − 175 = 46"))
serie(4, "Mila", 304, "Zoé", 226, "petit", "Mila : 78 de plus", "304 − 78", pose_sous(304, 78, "Zoé a 226 perles"), pose_add([226, 78], "226 + 78 = 304"))
serie(5, "ficelle 1", 140, "ficelle 2", 95, "ecart", "de combien plus longue ?", "140 − 95", pose_sous(140, 95, "45 cm de plus"),
      pose_add([95, 45], "95 + 45 = 140"), unite=" cm")
serie(7, "autre jeu", 50, "jeu", 38, "grand", "le jeu : 12 € de moins", "38 + 12", pose_add([38, 12], "l’autre jeu coûte 50 €"),
      pose_sous(50, 38, "50 − 38 = 12"), unite=" €")
serie(9, "A", 240, "B", 185, "ecart", "on compare A et B", "240 − 185", pose_sous(240, 185, "A a 55 cartes de plus"), pose_add([185, 55], "185 + 55 = 240"))
serie(10, "équipe B", 103, "équipe A", 86, "ecart", "l’écart ?", "103 − 86", pose_sous(103, 86, "l’écart est 17 bouchons"), pose_add([86, 17], "86 + 17 = 103"))

# ====================================================================== 5088 : autant de cartes
FIGURES["en6"] = D("Lina", 125, "Sami", 125, texte="chacun 125 cartes")
FIGURES["ex6_q1"] = D("Lina", 125, "Sami", 125, texte="autant : aucune plus grande", col="otGreenDark")
FIGURES["ex6_q2"] = tikz(duo("Lina", 125, "Sami", 125) + carte(W / 2, -3.2, "125 − 125", 3.4, 0.95, "otNavy", "moy,text=otNavy", 7))
FIGURES["ex6_q3"] = egalite("125 − 125 = 0", "l’écart est 0 carte")
FIGURES["ex6_q4"] = egalite("125 + 0 = 125", "on retrouve 125 : juste")
FIGURES["ex6_q5"] = D("Lina", 130, "Sami", 125, vert="e", texte="Lina + 5 : écart 5")

# ====================================================================== 5090 : corriger la comparaison de Lina
FIGURES["en8"] = tikz(bulle(2.6, 1.2, "J’ai 63 billes,\\\\9 de plus que Noé.\\\\Donc Noé en a 72.", w=5.2, h=2.1) + t(-0.15, -0.32, "Lina", "aG", "north"))
FIGURES["ex8_q1"] = D("Lina", 63, "Noé", 54, cache="p", texte="le plus grand : Lina", col="otGreenDark")
FIGURES["ex8_q2"] = calcul("Lina", 63, "Noé", 54, "p", "63 − 9")
FIGURES["ex8_q3"] = pose_sous(63, 9, "Noé a 54 billes, pas 72")
FIGURES["ex8_q4"] = pose_add([54, 9], "54 + 9 = 63")
FIGURES["ex8_q5"] = D("Lina", 63, "Noé", 59, vert="e", texte="Noé + 5 : écart 4")

# 5091 : la question à inventer remplace le calcul
FIGURES["ex9_q2"] = tikz(bulle(2.6, 1.2, "Combien A a-t-il\\\\de cartes de plus\\\\que B ?", w=5.0, h=2.1) + t(-0.15, -0.32, "question", "aG", "north"))
