# -*- coding: utf-8 -*-
"""Figures « album » de la notion 388 « Lire et comparer des fractions » (CE1), refonte du 23/11.
Bandes de même longueur (le même tout) empilées pour comparer ; parts choisies en violet ; fraction à droite ;
comparaison écrite dessous ; parts restantes en vert pâle ; touts différents barrés en rouge."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
WB, HB, DY = 5.6, 0.8, 1.35
SIG = {"<": "$<$", ">": "$>$", "=": "$=$"}


def bf(n, k, y=0.0, w=WB, etiquette=True, nom=None, reste=False, numeros=False):
    """Bande de n parts égales, k coloriées (les premières) ; fraction k/n à droite ; nom à gauche."""
    o = bande_frac(n, tuple(range(k)), 0, y, w, HB, numeros=numeros)
    if reste:
        for j in range(k, n):
            x0, x1 = w * j / n, w * (j + 1) / n
            o += f"\\fill[otGreenDark!18] ({x0 + 0.03:.3f},{y - HB + 0.03:.3f}) rectangle ({x1 - 0.03:.3f},{y - 0.03:.3f});\n"
    if etiquette:
        o += frac(w + 0.7, y - HB / 2, k, n, "moy")
    if nom:
        o += t(-0.15, y - HB / 2, nom, "a,text=otNavy", "east")
    return o


def rel(a, b, s, c, d, x, y, col="otGreenDark"):
    return t(x, y, f"{frac_txt(a, b, col=col)} \\textcolor{{{col}}}{{{SIG[s]}}} {frac_txt(c, d, col=col)}", "moy", "north")


def comp(paires, relations, noms=None, texte=None):
    """Bandes empilées (paires = [(n, k)]) ; relations = [(i, signe, j)] écrites dessous."""
    o = ""
    for i, (n, k) in enumerate(paires):
        o += bf(n, k, -i * DY, nom=noms[i] if noms else None)
    y = -(len(paires) - 1) * DY - HB - 0.3
    for (i, s, j) in relations:
        (n1, k1), (n2, k2) = paires[i], paires[j]
        o += rel(k1, n1, s, k2, n2, WB / 2, y)
        y -= 1.5
    if texte:
        o += t(WB / 2, y - 0.05, texte, "a,text=otNavy", "north")
    return tikz(o)


def lecture(n, k, quoi):
    o = frac(0.9, 0, k, n, "big") + bande_frac(n, tuple(range(k)), 2.4, 0.4, 4.6, 0.75)
    if quoi in ("haut", "deux"):
        o += fleche(1.4, 0.45, 2.3, 0.95, "flG") + t(2.4, 1.0, f"numérateur {k} : {k} part{'s' if k > 1 else ''} choisie{'s' if k > 1 else ''}", "a,text=colG", "west")
    if quoi in ("bas", "deux"):
        o += fleche(1.4, -0.5, 2.3, -1.2, "flG") + t(2.4, -1.3, f"dénominateur {n} :\\\\{n} parts égales", "a,text=otNavy", "west")
    return tikz(o)


def tout_vs(n, k):
    o = bf(n, k) + bande_frac(1, (0,), 0, -DY, WB, HB, divisee=False) + t(WB + 0.7, -DY - HB / 2, "1", "moy,text=otNavy")
    o += t(-0.15, -DY - HB / 2, "le tout", "a,text=otNavy", "east")
    return tikz(o + rel(k, n, "<", 1, 1, WB / 2, -DY - HB - 0.3).replace(frac_txt(1, 1, col="otGreenDark"), "\\textcolor{otGreenDark}{1}"))


def restant(n, k):
    return tikz(bf(n, k, reste=True) + t(WB / 2, -HB - 0.3, f"il reste {n - k} part{'s' if n - k > 1 else ''}", "moy,text=otGreenDark", "north"))


def meme_tout(n1=None, n2=None, texte="le même tout"):
    o = bande_frac(n1 or 1, (), 0, 0, WB, HB, divisee=bool(n1)) + bande_frac(n2 or 1, (), 0, -DY, WB, HB, divisee=bool(n2))
    o += f"\\draw[otGreenDark,line width=1.0pt,dash pattern=on 3pt off 2pt] (0,0.2) -- (0,{-DY - HB - 0.2:.3f}) ({WB:.3f},0.2) -- ({WB:.3f},{-DY - HB - 0.2:.3f});\n"
    return tikz(o + t(WB / 2, -DY - HB - 0.35, texte, "moy,text=otGreenDark", "north"))


def regle():
    """Correction de la phrase : 1/10 < 1/5 sur deux bandes identiques."""
    return comp([(5, 1), (10, 1)], [(1, "<", 0)], texte="plus de parts : chaque part est plus petite")


def tailles(n1, n2, egales):
    o = bande_frac(n1, (0,), 0, 0, WB, HB) + bande_frac(n2, (0,), 0, -DY, WB, HB)
    if egales:
        o += t(WB / 2, -DY - HB - 0.35, "même dénominateur : parts de même taille", "a,text=otGreenDark", "north")
    else:
        o += t(WB / 2, -DY - HB - 0.35, "dénominateurs différents :\\\\parts de tailles différentes", "a,text=red!70!black", "north")
    return tikz(o)


def cartes(*fr):
    o = ""
    for k, (a, b) in enumerate(fr):
        cx = 1.0 + k * 1.9
        o += carte(cx, 0, "", 1.5, 1.5, "otNavy", "big", 6) + frac(cx, 0, a, b, "moy")
    return tikz(o)


def serie_comp(k, paires, relations, en, petite, noms=None, egales=None):
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = comp(paires, relations, noms)
    FIGURES[f"ex{k}_q2"] = meme_tout()
    (n1, _), (n2, _) = paires[0], paires[1]
    FIGURES[f"ex{k}_q3"] = tailles(n1, n2, n1 == n2)
    i = petite
    o = ""
    for j, (n, kk) in enumerate(paires[:2]):
        o += bf(n, kk, -j * DY, nom=noms[j] if noms else None)
        if j == i:
            o += f"\\draw[otGreenDark,line width=2.0pt,rounded corners=3pt] (-0.1,{-j * DY + 0.1:.3f}) rectangle ({WB + 0.1:.3f},{-j * DY - HB - 0.1:.3f});\n"
    n, kk = paires[i]
    o += t(WB / 2, -DY - HB - 0.35, f"la plus petite : {frac_txt(kk, n, col='otGreenDark')}", "moy,text=otGreenDark", "north")
    FIGURES[f"ex{k}_q4"] = tikz(o)
    FIGURES[f"ex{k}_q5"] = regle()


def serie_lecture(k, n, kk, en, q1):
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = q1
    FIGURES[f"ex{k}_q2"] = lecture(n, kk, "haut")
    FIGURES[f"ex{k}_q3"] = lecture(n, kk, "bas")
    FIGURES[f"ex{k}_q4"] = tout_vs(n, kk)
    FIGURES[f"ex{k}_q5"] = restant(n, kk)


# ====================================================================== cours (exemples : 2/5, 3/6, 1/3 et 1/4, 7/8)
FIGURES["c_lire"] = lecture(5, 2, "deux")
FIGURES["c_bande"] = tikz(bf(5, 2) + t(WB / 2, -HB - 0.3, "deux cinquièmes", "moy,text=colG", "north"))
FIGURES["c_meme_den"] = comp([(6, 3), (6, 5)], [(0, "<", 1)], texte="même dénominateur :\\\\on compare les numérateurs")
FIGURES["c_num1"] = comp([(3, 1), (4, 1)], [(0, ">", 1)], texte="un tiers est plus grand qu’un quart")
FIGURES["c_tout"] = tikz(bf(6, 6) + t(WB / 2, -HB - 0.3, "six sixièmes = 1 : le tout", "moy,text=otGreenDark", "north"))
FIGURES["c_moins_tout"] = tout_vs(8, 7)
FIGURES["c_reste"] = restant(8, 7)
FIGURES["c_meme_tout"] = meme_tout()
FIGURES["c_touts_diff"] = tikz(bande_frac(2, (0,), 0, 0, 2.8, HB) + bande_frac(2, (0,), 0, -DY, WB, HB) + croix(WB + 0.5, -0.65)
                               + t(WB / 2, -DY - HB - 0.35, "touts différents : on ne compare pas", "a,text=red!70!black", "north"))
FIGURES["c_egal"] = comp([(4, 2), (2, 1)], [(0, "=", 1)], texte="deux quarts recouvrent une moitié")

# ====================================================================== exercices
serie_lecture(1, 8, 3, tikz(bande_frac(8, (0, 1, 2), 0, 0, WB, HB)), tikz(bf(8, 3)))
serie_lecture(2, 4, 3, tikz(bande_frac(4, (), 0, 0, WB, HB)), tikz(bf(4, 3)))
serie_comp(3, [(6, 2), (6, 5), (8, 4), (8, 3)], [(0, "<", 1), (2, ">", 3)], cartes((2, 6), (5, 6), (4, 8), (3, 8)), 0)
serie_comp(4, [(3, 1), (6, 1)], [(0, ">", 1)], comp([(3, 1), (6, 1)], []), 1)
serie_comp(5, [(5, 1), (10, 1), (8, 1), (4, 1)], [(0, ">", 1), (2, "<", 3)], cartes((1, 5), (1, 10), (1, 8), (1, 4)), 1)
serie_comp(7, [(10, 7), (10, 4)], [(0, ">", 1)], comp([(10, 7), (10, 4)], [], noms=["Lina", "Noé"]), 1, noms=["Lina", "Noé"])

# 5124 : le tout entier
FIGURES["en6"] = comp([(5, 5), (5, 4)], [])
FIGURES["ex6_q1"] = tikz(bf(5, 5) + t(WB / 2, -HB - 0.3, "cinq cinquièmes = 1 : le tout", "moy,text=otGreenDark", "north"))
FIGURES["ex6_q2"] = tikz(bf(5, 0, etiquette=False, numeros=True) + t(WB / 2, -HB - 0.5, "le 5 du bas : 5 parts égales", "moy,text=otNavy", "north"))
FIGURES["ex6_q3"] = tikz(bf(5, 5, etiquette=False, numeros=True) + t(WB / 2, -HB - 0.5, "le 5 du haut : 5 parts choisies", "moy,text=colG", "north"))
FIGURES["ex6_q4"] = restant(5, 4)
FIGURES["ex6_q5"] = tikz(bf(8, 8) + t(WB / 2, -HB - 0.3, "huit huitièmes = 1", "moy,text=otGreenDark", "north"))

# 5126 : des touts de tailles différentes
PET_ = bande_frac(2, (0,), 0, 0, 2.8, HB) + bande_frac(2, (0,), 0, -DY, WB, HB)
FIGURES["en8"] = tikz(PET_)
FIGURES["ex8_q1"] = tikz(PET_ + croix(WB + 0.5, -0.65) + t(WB / 2, -DY - HB - 0.35, "pas la même taille", "moy,text=red!70!black", "north"))
FIGURES["ex8_q2"] = tikz(PET_ + frac(3.5, -HB / 2, 1, 2, "moy") + frac(WB + 0.7, -DY - HB / 2, 1, 2, "moy"))
FIGURES["ex8_q3"] = tikz(PET_ + t(WB / 2, -DY - HB - 0.35, "il faut aussi connaître le tout", "moy,text=otNavy", "north"))
FIGURES["ex8_q4"] = meme_tout(2, 2, "deux bandes identiques")
FIGURES["ex8_q5"] = comp([(2, 1), (2, 1)], [(0, "=", 1)])

# 5127 : deux quarts et une moitié
FIGURES["en9"] = comp([(4, 2), (2, 1)], [])
FIGURES["ex9_q1"] = comp([(4, 2), (2, 1)], [(0, "=", 1)])
FIGURES["ex9_q2"] = tikz(bf(4, 4, numeros=True) + t(WB / 2, -HB - 0.5, "4 quarts = le tout", "moy,text=otGreenDark", "north"))
FIGURES["ex9_q3"] = tikz(bf(2, 2, numeros=True) + t(WB / 2, -HB - 0.5, "2 moitiés = le tout", "moy,text=otGreenDark", "north"))
FIGURES["ex9_q4"] = comp([(4, 1), (2, 1)], [(0, "<", 1)])
FIGURES["ex9_q5"] = meme_tout(4, 2, "bandes entières identiques")

# 6431 : choisir la bonne comparaison
FIGURES["en10"] = comp([(5, 2), (5, 4), (4, 1), (8, 1)], [])
FIGURES["ex10_q1"] = lecture(5, 2, "deux")
FIGURES["ex10_q2"] = comp([(5, 2), (5, 4)], [(0, "<", 1)])
FIGURES["ex10_q3"] = comp([(4, 1), (8, 1)], [(0, ">", 1)])
FIGURES["ex10_q4"] = tikz(bf(5, 5) + t(WB / 2, -HB - 0.3, "cinq cinquièmes = 1", "moy,text=otGreenDark", "north"))
FIGURES["ex10_q5"] = meme_tout(texte="même tout de référence")
