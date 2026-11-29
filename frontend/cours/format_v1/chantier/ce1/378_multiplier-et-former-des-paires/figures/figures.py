# -*- coding: utf-8 -*-
"""Figures « album » de la notion 378 « Multiplier et former des paires » (CE1), refonte du 23/11.
Code couleur : nombre de groupes en violet, taille d’un groupe en bleu nuit, résultat en vert ;
groupe ajouté en vert, groupe retiré en pointillé ; paires entourées en violet, objet seul en rouge."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
PAS = 0.46


def bas_rect(lignes):
    return -(lignes - 1) * PAS - PAS / 2


def milieu_rect(colonnes):
    return (colonnes - 1) * PAS / 2


def eq(a, b, res, x, y, **kw):
    return ecriture(a, b, res, x, y, "big", "north", **kw)


def ligne_calc(x, y, texte, col="otMuted"):
    return t(x, y, texte, f"moy,text={col}", "north")


# ---------------------------------------------------------------- séries de 5 images pour un rectangle (lignes de taille b)
def R_lignes(L, C, deux=False):
    o = rectangle_points(L, C)
    y = bas_rect(L) - 0.35
    o += eq(L, C, L * C, milieu_rect(C), y)
    if deux:
        o += eq(C, L, L * C, milieu_rect(C), y - 1.05)
    return tikz(o)


def R_colonnes(L, C, legende=None):
    """L lignes et C colonnes, groupes = colonnes : C × L."""
    o = rectangle_points(L, C, par="colonnes") + eq(C, L, L * C, milieu_rect(C), bas_rect(L) - 0.35)
    if legende:
        o += ligne_calc(milieu_rect(C), bas_rect(L) - 1.4, legende, "otGreenDark")
    return tikz(o)


def R_ajout(L, C):
    o = rectangle_points(L, C, ajout=1)
    o += t((C - 1) * PAS + PAS / 2 + 0.15, -L * PAS, f"+ {C}", "moy,text=otGreenDark", "west")
    y = bas_rect(L + 1) - 0.35
    o += eq(L + 1, C, (L + 1) * C, milieu_rect(C), y)
    o += ligne_calc(milieu_rect(C), y - 1.05, f"{L * C} + {C} = {(L + 1) * C}")
    return tikz(o)


def R_numeros(L, C):
    o = rectangle_points(L, C, numeros=True)
    return tikz(o + eq(L, C, L * C, milieu_rect(C), bas_rect(L) - 0.35, vert="a"))


def R_retire(L, C):
    o = rectangle_points(L, C, retire=1)
    o += t((C - 1) * PAS + PAS / 2 + 0.15, -(L - 1) * PAS, f"− {C}", "moy,text=red!70!black", "west")
    y = bas_rect(L) - 0.35
    o += eq(L - 1, C, (L - 1) * C, milieu_rect(C), y)
    o += ligne_calc(milieu_rect(C), y - 1.05, f"{L * C} − {C} = {(L - 1) * C}")
    return tikz(o)


# ---------------------------------------------------------------- séries pour des sacs
def larg_sacs(n, taille, par_ligne, ecart=0.3):
    w, _ = taille_sac(taille)
    k = min(n, par_ligne)
    return k * w + (k - 1) * ecart


def haut_sacs(n, taille, par_ligne, numeros=False, ecart=0.3):
    _, h = taille_sac(taille)
    rangs = -(-n // par_ligne)
    return (0.45 if numeros else 0) + rangs * h + (rangs - 1) * (ecart + (0.45 if numeros else 0))


def G(n, taille, pl, motif="point", **kw):
    """Sacs + écriture ; kw : ajout, retire, numeros, vides, eq=(a, b, res, options), calc=texte."""
    ajout, retire, numeros = kw.get("ajout", 0), kw.get("retire", 0), kw.get("numeros", False)
    o = groupes(n, taille, 0, 0, pl, ajout, retire, motif, numeros, kw.get("vides", False))
    tot = n + ajout
    xm = larg_sacs(tot, taille, pl) / 2
    y = -haut_sacs(tot, taille, pl, numeros) - 0.4
    if "eq" in kw:
        a, b, r, opt = kw["eq"]
        o += eq(a, b, r, xm, y, **opt)
        y -= 1.05
    if "calc" in kw:
        o += ligne_calc(xm, y, kw["calc"], kw.get("calc_col", "otMuted"))
    return tikz(o)


# ---------------------------------------------------------------- séries pour des paires
def P(n, ajout=0, retire=0, motif="cube", texte=None, col="otGreenDark"):
    o = paires(n, 0, 0, ajout=ajout, retire=retire, motif=motif)
    if texte:
        larg = (max(-(-n // 2) + retire, 1) - 1) * 0.62 + 0.34
        o += t(larg / 2, -0.95, texte, f"moy,text={col}", "north")
    return tikz(o)


def cartes(*calc, w=3.2):
    o = ""
    for k, c in enumerate(calc):
        o += carte(w / 2 + (k % 2) * (w + 0.3), -(k // 2) * 1.35, c, w, 1.0, "otNavy", "big,text=otNavy", 7)
    return tikz(o)


# ====================================================================== cours (exemples avec 9, 13, 14, 52 : jamais ceux des exercices)
def c_groupes():
    o = groupes(2, 9, 0, 0, 2)
    xm = larg_sacs(2, 9, 2) / 2
    y = -haut_sacs(2, 9, 2)
    o += t(xm, y - 0.25, "\\textcolor{colG}{2 groupes} de \\textcolor{otNavy}{9}", "a", "north")
    o += eq(2, 9, 18, xm, y - 0.85)
    return tikz(o)


def c_pas_egaux():
    w, h = taille_sac(4)
    o = ""
    for k, n in enumerate((4, 2, 3)):
        o += sac(w / 2 + k * (w + 0.3), 0, n, w, h)
    o += croix(3 * w + 0.95, 0) + t(3 * w + 0.95, -0.35, "pas égaux", "petit,text=red!70!black", "north")
    for k in range(3):
        o += sac(w / 2 + k * (w + 0.3), -1.75, 3, w, h)
    o += coche(3 * w + 0.95, -1.75) + t(3 * w + 0.95, -2.1, "égaux", "petit,text=otGreenDark", "north")
    o += eq(3, 3, 9, (3 * w + 0.6) / 2, -2.45)
    return tikz(o)


def c_addition():
    o = carte(2.4, 0, "9 + 9 = 18", 4.4, 1.05, "otNavy", "big,text=otNavy", 7)
    o += t(2.4, -0.7, "on ajoute 2 fois 9", "aG", "north")
    o += fleche(2.4, -1.25, 2.4, -1.85)
    o += eq(2, 9, 18, 2.4, -1.95)
    return tikz(o)


FIGURES["c_groupes"] = c_groupes()
FIGURES["c_pas_egaux"] = c_pas_egaux()
FIGURES["c_addition"] = c_addition()
FIGURES["c_lignes"] = R_lignes(2, 9)
FIGURES["c_colonnes"] = R_colonnes(2, 9, "même total : 18")
FIGURES["c_ajout"] = R_ajout(2, 9)
FIGURES["c_un"] = G(1, 9, 1, eq=(1, 9, 9, {}), calc="1 seul groupe de 9")
FIGURES["c_zero"] = G(3, 0, 3, eq=(3, 0, 0, {}), calc="3 groupes vides")
FIGURES["c_impair"] = P(13, texte="13 est impair", col="red!70!black")
FIGURES["c_pair"] = P(14, texte="14 est pair")
FIGURES["c_chiffres"] = tikz(chiffres_parite())
FIGURES["c_unites"] = tikz(carte_parite(256, 1.2, 0) + carte_parite(347, 4.6, 0))
FIGURES["c_suite"] = tikz(bande(["52", "54", "56", "58", "60"], w=1.2, sauts="+2"))

# ====================================================================== exercice 1 (5029) : 4 lignes de 6
FIGURES["en1"] = tikz(rectangle_points(4, 6, par=None, cotes=False))
FIGURES["ex1_q1"] = R_lignes(4, 6, deux=True)
FIGURES["ex1_q2"] = R_colonnes(4, 6)
FIGURES["ex1_q3"] = R_ajout(4, 6)
FIGURES["ex1_q4"] = R_numeros(4, 6)
FIGURES["ex1_q5"] = R_retire(4, 6)

# ====================================================================== exercice 2 (5030) : 7 + 7 + 7 + 7
FIGURES["en2"] = tikz(carte(2.07, 1.0, "7 + 7 + 7 + 7", 5.2, 1.05, "otNavy", "big,text=otNavy", 7)
                      + groupes(4, 7, 0, 0, 2))
FIGURES["ex2_q1"] = G(4, 7, 2, eq=(4, 7, 28, {}))
FIGURES["ex2_q2"] = R_colonnes(4, 7)
FIGURES["ex2_q3"] = G(4, 7, 2, ajout=1, eq=(5, 7, 35, {}), calc="28 + 7 = 35")
FIGURES["ex2_q4"] = G(4, 7, 2, numeros=True, eq=(4, 7, 28, {"vert": "a"}))
FIGURES["ex2_q5"] = G(4, 7, 2, retire=1, eq=(3, 7, 21, {}), calc="28 − 7 = 21")

# ====================================================================== exercice 3 (5031) : 5 groupes de 3
FIGURES["en3"] = G(5, 3, 3, vides=True, calc="3 points dans chaque groupe", calc_col="otNavy")
FIGURES["ex3_q1"] = G(5, 3, 3, eq=(5, 3, 15, {}))
FIGURES["ex3_q2"] = R_colonnes(5, 3)
FIGURES["ex3_q3"] = G(5, 3, 3, ajout=1, eq=(6, 3, 18, {}), calc="15 + 3 = 18")
FIGURES["ex3_q4"] = G(5, 3, 3, numeros=True, eq=(5, 3, 15, {"vert": "a"}))
FIGURES["ex3_q5"] = G(5, 3, 3, retire=1, eq=(4, 3, 12, {}), calc="15 − 3 = 12")


# ====================================================================== exercice 4 (5032) : pairs et impairs
def grille_parite(nombres, montre):
    o = ""
    for k, n in enumerate(nombres):
        o += carte_parite(n, 1.1 + (k % 2) * 3.2, -(k // 2) * (2.45 if montre else 1.45), montre=montre, w=2.2)
    return tikz(o)


FIGURES["en4"] = grille_parite((124, 305, 678, 911), False)
FIGURES["ex4_q1"] = grille_parite((124, 305, 678, 911), True)
FIGURES["ex4_q2"] = tikz(moitie([(100, 50), (20, 10), (4, 2)], total="62 paires, 0 seul"))
FIGURES["ex4_q3"] = tikz(moitie([(300, 150), (4, 2)], seul=1, total="152 paires et 1 seul"))
FIGURES["ex4_q4"] = tikz(carte_parite(678, 1.1, 0, w=2.2) + fleche(2.4, 0, 3.6, 0) + t(3.0, 0.15, "+ 1", "a,text=otNavy", "south")
                         + carte_parite(679, 4.9, 0, w=2.2))
FIGURES["ex4_q5"] = tikz(carte_parite(912, 2.53, 2.4, w=2.2) + moitie([(900, 450), (12, 6)], 0.75, 0, total="456 paires"))

# ====================================================================== exercice 5 (5033) : de 2 en 2
PAIRS = ["768", "770", "772", "774", "776", "778"]
FIGURES["en5"] = tikz(bande(["768", "?", "?", "?", "?", "778"], w=1.2, sauts="+2", police="a"))
FIGURES["ex5_q1"] = tikz(bande(PAIRS, w=1.2, sauts="+2", trouves=(1, 2, 3, 4), police="a"))
FIGURES["ex5_q2"] = tikz(bande(["776", "778", "780"], w=1.5, sauts="+2", trouves=(2,)))
FIGURES["ex5_q3"] = tikz(bande(["766", "768", "770"], w=1.5, sauts="+2", trouves=(0,)))
FIGURES["ex5_q4"] = tikz(carte_parite(773, 1.1, 0, w=2.2) + t(2.6, 0, "3 est un chiffre\\\\impair", "a,text=red!70!black", "west"))
FIGURES["ex5_q5"] = tikz(bande(PAIRS, w=1.2, police="a") + "".join(t(0.6 + k * 1.35, -0.7, str(k + 1), "aGr", "north") for k in range(6))
                         + t(3.975, -1.3, "6 nombres", "moy,text=otGreenDark", "north"))


# ====================================================================== exercice 6 (5034) : fois 1 et fois 0
def ex6_q1():
    w, h = taille_sac(8)
    o = ecriture(1, 8, 8, 0, 0, "moy", "west") + sac(4.4, 0, 8, w, h)
    o += ecriture(0, 6, 0, 0, -1.45, "moy", "west") + t(3.0, -1.45, "aucun groupe", "a,text=otMuted", "west")
    o += ecriture(5, 0, 0, 0, -2.7, "moy", "west")
    for k in range(5):
        o += sac(3.25 + k * 0.78, -2.7, 0, 0.56, 0.55)
    return tikz(o)


FIGURES["en6"] = cartes("1 × 8", "0 × 6", "5 × 0", w=2.4)
FIGURES["ex6_q1"] = ex6_q1()
FIGURES["ex6_q2"] = G(8, 1, 4, eq=(8, 1, 8, {}), calc="8 groupes de 1")
FIGURES["ex6_q3"] = G(1, 8, 2, ajout=1, eq=(2, 8, 16, {}), calc="8 + 8 = 16")
FIGURES["ex6_q4"] = G(1, 8, 2, numeros=True, eq=(1, 8, 8, {"vert": "a"}))
FIGURES["ex6_q5"] = G(1, 8, 2, retire=1, eq=(0, 8, 0, {}), calc="aucun groupe")


# ====================================================================== exercice 7 (5035) : 6 tables de 4
def T(n, **kw):
    ajout, retire, numeros = kw.get("ajout", 0), kw.get("retire", 0), kw.get("numeros", False)
    tot = n + ajout
    o = tables(n, 0, 0, 4, ajout, retire, numeros)
    xm = (min(tot, 4) - 1) * 1.65 / 2 + 0.6
    y = -0.75 - (-(-tot // 4) - 1) * 1.85 - 0.95
    if "eq" in kw:
        a, b, r, opt = kw["eq"]
        o += eq(a, b, r, xm, y, **opt)
        y -= 1.05
    if "calc" in kw:
        o += ligne_calc(xm, y, kw["calc"])
    return tikz(o)


FIGURES["en7"] = T(6)
FIGURES["ex7_q1"] = T(6, eq=(6, 4, 24, {}))
FIGURES["ex7_q2"] = R_colonnes(6, 4)
FIGURES["ex7_q3"] = T(6, ajout=1, eq=(7, 4, 28, {}), calc="24 + 4 = 28")
FIGURES["ex7_q4"] = T(6, numeros=True, eq=(6, 4, 24, {"vert": "a"}))
FIGURES["ex7_q5"] = T(6, retire=1, eq=(5, 4, 20, {}), calc="24 − 4 = 20")

# ====================================================================== exercice 8 (5036) : 17 cubes en paires
FIGURES["en8"] = tikz(tas(17))
FIGURES["ex8_q1"] = P(17, texte="8 paires et 1 seul")
FIGURES["ex8_q2"] = P(18, ajout=1, texte="17 + 1 = 18 : 9 paires")
FIGURES["ex8_q3"] = P(16, retire=1, texte="17 − 1 = 16 : 8 paires")
FIGURES["ex8_q4"] = P(19, ajout=2, texte="17 + 2 = 19 : 9 paires et 1 seul")
FIGURES["ex8_q5"] = tikz(carte_parite(17, 1.0, 0, w=2.0) + fleche(2.2, 0, 3.4, 0) + t(2.8, 0.15, "+ 1", "a,text=otNavy", "south")
                         + carte_parite(18, 4.6, 0, w=2.0))

# ====================================================================== exercice 9 (5037) : l’avis d’Aya
FIGURES["en9"] = tikz(bulle(milieu_rect(8), 2.2, "3 × 8 et 8 × 3,\\\\ce n’est pas pareil !", w=4.9, h=1.35)
                      + t(milieu_rect(8) - 2.45 + 0.25, 1.08, "Aya", "aG", "north") + rectangle_points(3, 8, -0.0, 0, par=None, cotes=False))
FIGURES["ex9_q1"] = R_lignes(3, 8)
FIGURES["ex9_q2"] = R_colonnes(3, 8, "même total : 24")
FIGURES["ex9_q3"] = R_ajout(3, 8)
FIGURES["ex9_q4"] = R_numeros(3, 8)
FIGURES["ex9_q5"] = R_retire(3, 8)

# ====================================================================== exercice 10 (6421) : 8 sachets de 2 bracelets
FIGURES["en10"] = G(8, 2, 4, motif="anneau")
FIGURES["ex10_q1"] = G(8, 2, 4, motif="anneau", eq=(8, 2, 16, {}))
FIGURES["ex10_q2"] = P(16, motif="anneau", texte="16 est pair")
FIGURES["ex10_q3"] = P(17, ajout=1, motif="anneau", texte="17 est impair", col="red!70!black")
FIGURES["ex10_q4"] = G(8, 2, 4, motif="anneau", numeros=True, eq=(8, 2, 16, {"vert": "a"}))
FIGURES["ex10_q5"] = P(18, ajout=1, motif="anneau", texte="17 + 1 = 18 : 9 paires")
