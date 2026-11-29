# -*- coding: utf-8 -*-
"""Figures « album » de la notion 383 « Le tout, les parties et le départ » (CE1), refonte du 23/11.
Schémas en barres (le tout en haut, les parties dessous, « ? » pour la quantité cherchée), droites à bonds pour les
histoires de départ (on ajoute au-dessus en bleu, on retire en dessous en rouge), opérations posées, réponses en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def SB(tout, parts, noms, cache=None, vert=None, tout_nom="", texte=None, col="otNavy"):
    o = schema_barres(tout, parts, noms, cache, vert, tout_nom)
    if texte:
        o += t(3.2, -2.55, texte, f"moy,text={col}", "north")
    return tikz(o)


def calcul(tout, parts, noms, cache, txt):
    """Schéma + carte du calcul à faire (sans résultat)."""
    o = schema_barres(tout, parts, noms, cache)
    o += carte(3.2, -3.1, txt, 3.6, 0.95, "otNavy", "moy,text=otNavy", 7)
    return tikz(o)


def histoire(depart, change, cache_depart=True, vert_fin=False, legende=None):
    """Départ → arrivée sur une droite : bond au-dessus (+) ou en dessous (−)."""
    fin = depart + change
    txt = f"+{change}" if change > 0 else f"−{-change}"
    o = droite_sauts(sorted((depart, fin)), [(depart, fin, txt)], largeur=5.0,
                     cachees=(depart,) if cache_depart else (), vertes=(fin,) if vert_fin else ())
    if legende:
        o += t(2.5, -2.7 if change < 0 else -1.2, legende, "moy,text=otNavy", "north")
    return tikz(o)


def pose_add(ops, legende=None):
    o = addition_posee(ops)
    if legende:
        o += t(1.4, -3.78, legende, "moy,text=otGreenDark", "north")
    return tikz(o)


def pose_sous(a, b, legende=None):
    o = soustraction_posee(a, b)
    if legende:
        o += t(1.4, -3.78, legende, "moy,text=otGreenDark", "north")
    return tikz(o)


# ====================================================================== cours (exemples : 480, 156 + 125, 115, 210, 90 — absents des exercices)
FIGURES["c_tout"] = SB(480, [230, 250], ["rouges", "jaunes"], cache=1, tout_nom="perles")
FIGURES["c_calcul"] = pose_sous(480, 230, "250 perles jaunes")
FIGURES["c_somme"] = SB(281, [156, 125], ["bac 1", "bac 2"], cache="tout")
FIGURES["c_somme_posee"] = pose_add([156, 125], "281 cubes")
FIGURES["c_retrait"] = histoire(115, -40, legende="perdu 40, il reste 75")
FIGURES["c_retrait_barre"] = SB(115, [75, 40], ["il reste", "perdu"], vert="tout")
FIGURES["c_ajout"] = histoire(180, 30, legende="reçu 30, j’en ai 210")
FIGURES["c_ajout_barre"] = SB(210, [180, 30], ["départ", "reçu"], vert=0)
FIGURES["c_changement"] = SB(90, [64, 26], ["il reste", "perdu"], vert=1)
FIGURES["c_verifier"] = pose_add([75, 40], "75 + 40 = 115 : juste")


# ====================================================================== tout / parties : 5074, 5075, 5076, 5079
def serie_parties(k, tout, parts, noms, cache, tout_nom, phrase_q1, calc_txt, q3, q4, q5, en=None):
    FIGURES[f"en{k}"] = en or SB(tout, parts, noms, cache=cache, tout_nom=tout_nom)
    FIGURES[f"ex{k}_q1"] = SB(tout, parts, noms, cache=cache, tout_nom=tout_nom, texte=phrase_q1)
    FIGURES[f"ex{k}_q2"] = calcul(tout, parts, noms, cache, calc_txt)
    FIGURES[f"ex{k}_q3"] = q3
    FIGURES[f"ex{k}_q4"] = q4
    FIGURES[f"ex{k}_q5"] = q5


serie_parties(1, 360, [145, 215], ["vertes", "bleues"], 1, "perles", "une partie : plus petite que 360", "360 − 145",
              pose_sous(360, 145, "215 perles bleues"), pose_add([215, 145], "215 + 145 = 360"), histoire(215, -10, False, True))
serie_parties(2, 412, [238, 174], ["bac 1", "bac 2"], "tout", "", "le tout : plus grand que 238", "238 + 174",
              pose_add([238, 174], "412 cubes"), pose_sous(412, 174, "412 − 174 = 238"), histoire(412, 8, False, True))
serie_parties(3, 500, [367, 133], ["photos", "libres"], 1, "places", "une partie : plus petite que 500", "500 − 367",
              pose_sous(500, 367, "133 places libres"), pose_add([133, 367], "133 + 367 = 500"), histoire(133, -20, False, True))
serie_parties(6, 125, [89, 36], ["il reste", "cueillis"], 1, "fruits", "une partie : plus petite que 125", "125 − 89",
              pose_sous(125, 89, "36 fruits cueillis"), pose_add([36, 89], "36 + 89 = 125"), histoire(89, -10, False, True))


# ====================================================================== histoires de départ : 5077, 5078, 5081, 6426
def serie_depart(k, depart, change, noms, calc_txt, q3, q5_change):
    fin = depart + change
    parts = [fin, -change] if change < 0 else [depart, change]
    tout = depart if change < 0 else fin
    cache = "tout" if change < 0 else 0
    FIGURES[f"en{k}"] = histoire(depart, change)
    FIGURES[f"ex{k}_q1"] = histoire(depart, change, legende="le départ : plus grand" if change < 0 else "le départ : plus petit")
    FIGURES[f"ex{k}_q2"] = calcul(tout, parts, noms, cache, calc_txt)
    FIGURES[f"ex{k}_q3"] = q3
    FIGURES[f"ex{k}_q4"] = histoire(depart, change, False, True)
    FIGURES[f"ex{k}_q5"] = histoire(depart, q5_change, False, True)


serie_depart(4, 243, -57, ["il reste", "donné"], "186 + 57", pose_add([186, 57], "243 images au départ"), -50)
serie_depart(5, 254, 48, ["départ", "reçu"], "302 − 48", pose_sous(302, 48, "254 cartes au départ"), 50)
serie_depart(8, 510, -126, ["il reste", "perdu"], "384 + 126", pose_add([384, 126], "510 feuilles au départ"), -100)
serie_depart(10, 305, 35, ["avant", "livrés"], "340 − 35", pose_sous(340, 35, "305 livres au départ"), 40)

# ====================================================================== 5080 : l’album sera-t-il assez grand ?
FIGURES["en7"] = tikz(schema_barres(363, [278, 85], ["Lina", "Noé"], cache="tout")
                      + carte(3.2, -3.0, "album : 350 places", 5.6, 0.9, "colG", "moy,text=otNavy", 6))
FIGURES["ex7_q1"] = tikz(schema_barres(363, [278, 85], ["Lina", "Noé"], cache="tout")
                         + t(3.2, -2.55, "on compare 350 au total", "moy,text=otNavy", "north"))
FIGURES["ex7_q2"] = pose_add([278, 85], "363 photos")
FIGURES["ex7_q3"] = tikz(compare("363", ">", "350", juste=True) + t(2.55, -1.0, "l’album ne suffit pas", "moy,text=red!70!black", "north"))
FIGURES["ex7_q4"] = tikz(comparer_barres(363, 350, "photos", "album", vert_ecart=True)
                         + t(3.2, -2.1, "il manque 13 places", "moy,text=otGreenDark", "north"))
FIGURES["ex7_q5"] = pose_add([350, 13], "350 + 13 = 363")

# ====================================================================== 5082 : inventer une histoire de départ
FIGURES["en9"] = tikz(carte(3.0, 0, "140 + 25", 4.3, 1.1, "otNavy", "big,text=otNavy", 7)
                      + t(3.0, -0.75, "on a donné 25 objets", "moy,text=otNavy", "north"))
FIGURES["ex9_q1"] = histoire(165, -25, legende="140 : ce qui reste")
FIGURES["ex9_q2"] = tikz(bulle(3.75, 0.9, "J’ai donné 25 cartes,\\\\il m’en reste 140.\\\\Combien en avais-je\\\\au départ ?", w=6.0, h=2.6))
FIGURES["ex9_q3"] = pose_add([140, 25], "165 cartes au départ")
FIGURES["ex9_q4"] = histoire(165, -25, False, True)
FIGURES["ex9_q5"] = histoire(165, -30, False, True)
