# -*- coding: utf-8 -*-
"""Figures « album » de la notion 385 « Résoudre en deux étapes » (CE1), refonte du 23/11.
Chaque histoire est dessinée (droite à deux bonds, barres, groupes), puis les deux étapes sont montrées l’une sous
l’autre : l’étape 1 (en vert quand elle est faite) donne le nombre qui sert à l’étape 2."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def deux_etapes(l1, l2, fait2=False):
    """Deux cartes numérotées : étape 1 (faite, verte) puis étape 2 (à faire, bleue ; verte si fait2)."""
    o = ""
    for k, (txt, fait) in enumerate(((l1, True), (l2, fait2))):
        y = -k * 1.55
        col = "otGreenDark" if fait else "otNavy"
        o += f"\\filldraw[fill={col}!12,draw={col},line width=1.0pt] (0.4,{y:.3f}) circle (0.36);\n" + t(0.4, y, str(k + 1), f"moy,text={col}")
        o += carte(3.85, y, txt, 5.6, 1.0, col, f"moy,text={col}", 10 if fait else 7, epais=1.2 if fait else 0.9)
    o += fleche(3.85, -0.55, 3.85, -1.0)
    return tikz(o)


def avec_texte(corps, texte, x, y, col="otNavy"):
    return tikz(corps + t(x, y, texte, f"moy,text={col}", "north"))


def pose_add(ops, legende):
    return tikz(addition_posee(ops) + t(1.4, -3.78, legende, "moy,text=otGreenDark", "north"))


def pose_sous(a, b, legende):
    return tikz(soustraction_posee(a, b) + t(1.4, -3.78, legende, "moy,text=otGreenDark", "north"))


def histoire2(a, c1, c2, cachees=True, vertes=()):
    """a, puis bond c1, puis bond c2, sur une droite."""
    b, c = a + c1, a + c1 + c2
    txt = lambda v: f"+{v}" if v > 0 else f"−{-v}"
    return droite_sauts([a, b, c], [(a, b, txt(c1)), (b, c, txt(c2))], largeur=6.0, cachees=(b, c) if cachees else (), vertes=vertes, mini=1.6)


def bas_droite(c1, c2):
    """Ordonnée sous la droite (les bonds vers le bas descendent plus bas)."""
    return -2.7 if (c1 < 0 or c2 < 0) else -1.2


def sacs_et(n, taille, pl, extra_txt=None, eq=None):
    o = groupes(n, taille, 0, 0, pl)
    w, h = taille_sac(taille)
    k = min(n, pl)
    larg = k * w + (k - 1) * 0.3
    rangs = -(-n // pl)
    haut = rangs * h + (rangs - 1) * 0.3
    if extra_txt:
        o += carte(max(larg, 5.8) / 2, -haut - 0.75, extra_txt, 5.8, 0.85, "colG", "moy,text=otNavy", 6)
        haut += 1.3
    if eq:
        a_, b_, r_, opt_ = eq
        o += eq_bas(a_, b_, r_, larg / 2, -haut - 0.4, **opt_)
    return o


# ====================================================================== cours (exemples : 50, 300, 3 × 6 — absents des exercices)
FIGURES["c_histoire"] = tikz(histoire2(50, 25, -30) + t(3.0, -2.7, "+25 puis −30", "moy,text=otNavy", "north"))
FIGURES["c_etapes"] = deux_etapes("50 + 25 = 75", "75 − 30 = 45", True)
FIGURES["c_pose1"] = pose_add([50, 25], "étape 1 : 75 images")
FIGURES["c_pose2"] = pose_sous(75, 30, "étape 2 : 45 images")
FIGURES["c_verifier"] = pose_add([45, 30], "45 + 30 = 75 : juste")
FIGURES["c_barres"] = tikz(schema_barres(300, [140, 70, 90], ["rouges", "bleues", "vertes"], cache=2))
FIGURES["c_barres_pose"] = pose_add([140, 70], "étape 1 : 210")
FIGURES["c_barres_etapes"] = deux_etapes("140 + 70 = 210", "300 − 210 = 90", True)
FIGURES["c_achat"] = tikz(sacs_et(3, 6, 3, "et un stylo à 4 €", (3, 6, 18, {})))
FIGURES["c_achat_etapes"] = deux_etapes("3 × 6 = 18", "18 + 4 = 22", True)


# ====================================================================== série : en, q1 (texte « d’abord »), q2 (étape 1), q3 (les deux étapes), q4 (étape 2), q5 (vérifier)
def serie(k, en_corps, x_txt, y_txt, d_abord, q2, e1, e2, q4, q5):
    FIGURES[f"en{k}"] = tikz(en_corps)
    FIGURES[f"ex{k}_q1"] = avec_texte(en_corps, f"d’abord : {d_abord}", x_txt, y_txt)
    FIGURES[f"ex{k}_q2"] = q2
    FIGURES[f"ex{k}_q3"] = deux_etapes(e1, e2)
    FIGURES[f"ex{k}_q4"] = q4
    FIGURES[f"ex{k}_q5"] = q5


serie(1, histoire2(125, 38, -47), 3.0, -2.7, "125 + 38", pose_add([125, 38], "163 livres"), "125 + 38 = 163", "163 − 47 = ?",
      pose_sous(163, 47, "116 livres"), pose_add([116, 47], "116 + 47 = 163"))
serie(2, schema_barres(245, [86, 74, 85], ["rouges", "bleues", "vertes"], cache=2), 3.2, -2.55, "86 + 74", pose_add([86, 74], "160 rouges et bleues"),
      "86 + 74 = 160", "245 − 160 = ?", pose_sous(245, 160, "85 perles vertes"), pose_add([85, 160], "85 + 160 = 245"))
serie(3, histoire2(43, -18, 27), 3.0, -2.7, "43 − 18", pose_sous(43, 18, "25 voyageurs"), "43 − 18 = 25", "25 + 27 = ?",
      pose_add([25, 27], "52 voyageurs"), pose_sous(52, 27, "52 − 27 = 25"))
serie(4, sacs_et(6, 2, 3, "et un cahier à 5 €"), 2.9, -3.1, "6 × 2", tikz(sacs_et(6, 2, 3, eq=(6, 2, 12, {}))), "6 × 2 = 12", "12 + 5 = ?",
      pose_add([12, 5], "17 €"), pose_sous(17, 5, "17 − 5 = 12"))
serie(5, sacs_et(7, 4, 3, "je donne 50 €"), 3.4, -4.25, "7 × 4", tikz(sacs_et(7, 4, 3, eq=(7, 4, 28, {}))), "7 × 4 = 28", "50 − 28 = ?",
      pose_sous(50, 28, "22 € de monnaie"), pose_add([22, 28], "22 + 28 = 50"))
serie(6, schema_barres(5, [3, 2], ["cahier", "pochette"], cache="tout") + t(3.2, -2.55, "pour chacun des 8 enfants", "moy,text=otNavy", "north"),
      3.2, -3.35, "3 + 2", tikz(schema_barres(5, [3, 2], ["cahier", "pochette"], vert="tout") + t(3.2, -2.55, "5 € par enfant", "moy,text=otGreenDark", "north")),
      "3 + 2 = 5", "8 × 5 = ?", R_lignes(8, 5), R_colonnes(8, 5, "même total : 40"))
serie(7, sacs_et(5, 6, 3, "et 9 balles seules"), 2.9, -3.95, "5 × 6", tikz(sacs_et(5, 6, 3, eq=(5, 6, 30, {}))), "5 × 6 = 30", "30 + 9 = ?",
      pose_add([30, 9], "39 balles"), pose_sous(39, 9, "39 − 9 = 30"))
serie(8, schema_barres(260, [135, 78, 47], ["matin", "après-\\\\midi", "libres"], cache=2), 3.2, -2.85, "135 + 78",
      pose_add([135, 78], "213 places réservées"), "135 + 78 = 213", "260 − 213 = ?", pose_sous(260, 213, "47 places libres"), pose_add([47, 213], "47 + 213 = 260"))
serie(9, sacs_et(4, 5, 4, "Lina avait 30 €"), 3.6, -2.55, "4 × 5", tikz(sacs_et(4, 5, 4, eq=(4, 5, 20, {}))), "4 × 5 = 20", "30 − 20 = ?",
      pose_sous(30, 20, "10 €, pas 26 €"), pose_add([10, 20], "10 + 20 = 30"))
FIGURES["en9"] = tikz(bulle(3.1, 1.1, "J’ai acheté 4 livres à 5 €.\\\\Il me reste 26 €.", w=6.4, h=1.5) + t(-0.15, -0.3, "Lina", "aG", "north")
                      + t(2.6, -0.95, "Lina avait 30 €", "moy,text=otNavy", "north"))
FIGURES["en10"] = tikz(boites(4, 0, 0, 2, taille=8) + t(2.8, -3.2, "on utilise 11 craies", "moy,text=otNavy", "north"))
FIGURES["ex10_q1"] = tikz(boites(4, 0, 0, 2, taille=8) + t(2.8, -3.2, "d’abord : 4 × 8", "moy,text=otNavy", "north"))
FIGURES["ex10_q2"] = G_boites(4, pl=2, taille=8, eq=(4, 8, 32, {}))
FIGURES["ex10_q3"] = deux_etapes("4 × 8 = 32", "32 − 11 = ?")
FIGURES["ex10_q4"] = pose_sous(32, 11, "21 craies")
FIGURES["ex10_q5"] = pose_add([21, 11], "21 + 11 = 32")
