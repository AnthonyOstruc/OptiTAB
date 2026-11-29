# -*- coding: utf-8 -*-
"""Figures « album » de la notion 381 « Multiplier par 10 et décomposer » (CE1), refonte du 23/11.
Fois 10 : chaque chiffre glisse d’un rang vers la gauche (tableau C | D | U) et un 0 vient aux unités.
Décomposer : L groupes de C = 10 groupes + le reste (colonnes de points coupées après la dixième)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
W = 2.15
PV = 0.34      # pas des points dans les grilles coupées
GAP = 0.22     # écart ajouté après la 10e colonne


def chiffres3(n):
    s = str(n)
    return tuple([""] * (3 - len(s)) + list(s))


def decalage(n, eq=None):
    """n puis n × 10 dans le tableau des rangs ; flèches vers la gauche ; écriture éventuelle dessous."""
    o = tableau(0, 0, chiffres3(n), w=W) + tableau(0, -2.75, chiffres3(n * 10), w=W, entete=False)
    for k, ch in enumerate(chiffres3(n)):
        if ch:
            o += fleche(k * W + W / 2 - 0.05, -1.78, (k - 1) * W + W / 2 + 0.15, -2.68, "fl")
    o += t(3 * W + 0.1, -2.2, "× 10", "moy,text=otNavy", "west")
    if eq:
        a, b, r, opt = eq
        o += eq_bas(a, b, r, 1.5 * W, -4.15, **opt)
    return tikz(o)


def rangs(n):
    """Tableau de n et sa collection (plaques, barres, cubes ; rang vide en pointillé)."""
    c, d, u = (n // 100) % 10, (n // 10) % 10, n % 10
    g, larg = collection(c, d, u, 0, -3.35, s=0.115, etiquettes=True)
    return tikz(tableau(0, 0, chiffres3(n), w=W) + g)


def plus10(n):
    o = chaine([str(n * 10), str(n * 10 + 10)], ["+ 10"], w=1.6, ecart=1.6)
    o += t(0.8, -0.6, f"{n} × 10", "petit,text=otNavy", "north") + t(4.0, -0.6, f"{n + 1} × 10", "petit,text=otNavy", "north")
    return tikz(o + eq_bas(n + 1, 10, (n + 1) * 10, 2.4, -1.15))


def fois10(lignes):
    """Lignes de cartes : n → n × 10 (le 0 ajouté en vert) ; « ? » si inconnu."""
    o = ""
    for k, (n, inconnu) in enumerate(lignes):
        y = -k * 1.35
        a = "?" if inconnu == "a" else str(n)
        r = "?" if inconnu == "r" else str(n * 10)
        o += carte(0.8, y, a, 1.6, 0.95, "otNavy", "moy,text=otNavy", 7)
        o += fleche(1.7, y, 3.0, y) + t(2.35, y + 0.12, "× 10", "petit,text=otNavy", "south")
        rr = r if r == "?" else r[:-1] + "\\textcolor{otGreenDark}{0}"
        o += carte(4.1, y, rr, 2.0, 0.95, "otGreenDark" if r != "?" else "otMuted", "moy", 10)
    return tikz(o)


def fois10_rep(lignes):
    """Comme fois10, avec les réponses (pas de « ? »)."""
    return fois10([(n, None) for n, _ in lignes])


def grille(L, C, mode="tout", eq=True):
    """C lignes et L colonnes de points (L groupes de C, un groupe = une colonne), coupées après la 10e colonne.
    mode : tout, dix (le reste pâle), reste (les 10 premières pâles), manque (reste pâle + « il manque »), retire, nu."""
    r = L - 10
    o = ""
    for j in range(L):
        for i in range(C):
            if mode == "retire":
                et = "pale" if j == L - 1 else ""
            elif mode in ("dix", "manque"):
                et = "pale" if j >= 10 else ""
            elif mode == "reste":
                et = "pale" if j < 10 else ""
            else:
                et = ""
            o += objet(j * PV + (GAP if j >= 10 else 0), -i * PV, "point", et, 0.11)
    yb = -(C - 1) * PV - PV / 2
    if mode not in ("retire", "nu"):
        xc = 9.5 * PV + GAP / 2
        o += f"\\draw[red!70!black,line width=1.3pt,dash pattern=on 4pt off 2pt] ({xc:.3f},{PV / 2 + 0.08:.3f}) -- ({xc:.3f},{yb - 0.08:.3f});\n"
        o += t(4.5 * PV, PV / 2 + 0.12, f"10 × {C} = {10 * C}", "a,text=" + ("otMuted" if mode == "reste" else "otNavy"), "south")
        o += t(10 * PV + GAP - 0.12, yb - 0.12, f"{r} × {C} = {r * C}", "a,text=" + ("otMuted" if mode in ("dix", "manque") else "otNavy"), "north west")
    xm = ((L - 1) * PV + (GAP if L > 10 else 0)) / 2
    y = yb - 0.85
    if mode == "tout":
        o += eq_bas(L, C, L * C, xm, y) + calc_bas(xm, y - 1.05, f"{10 * C} + {r * C} = {L * C}")
    elif mode == "dix":
        o += eq_bas(10, C, 10 * C, xm, y)
    elif mode == "reste":
        o += eq_bas(r, C, r * C, xm, y)
    elif mode == "manque":
        o += calc_bas(xm, y, f"il manque {r} × {C} = {r * C}", "red!70!black")
    elif mode == "retire":
        o += t((L - 1) * PV + GAP + 0.25, -(C - 1) * PV / 2, f"− {C}", "moy,text=red!70!black", "west")
        y = yb - 0.4
        o += eq_bas(L - 1, C, (L - 1) * C, xm, y) + calc_bas(xm, y - 1.05, f"{L * C} − {C} = {(L - 1) * C}")
    return tikz(o)


def parts(lignes):
    """Lignes « 10 × C » + « r × C » = total : deux cartes, « + », carte verte ; légendes dessous."""
    o = ""
    for k, (L, C) in enumerate(lignes):
        y, r = -k * 1.75, L - 10
        o += t(0, y, f"{L} × {C}", "moy,text=otNavy", "west")
        o += carte(2.9, y, str(10 * C), 1.3, 0.9, "otNavy", "moy,text=otNavy", 7) + t(2.9, y - 0.52, f"10 × {C}", "petit,text=otNavy", "north")
        o += t(3.95, y, "+", "moy,text=otMuted")
        o += carte(5.0, y, str(r * C), 1.3, 0.9, "otNavy", "moy,text=otNavy", 7) + t(5.0, y - 0.52, f"{r} × {C}", "petit,text=otNavy", "north")
        o += t(6.05, y, "=", "moy,text=otMuted")
        o += carte(7.1, y, str(L * C), 1.3, 0.9, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
    return tikz(o)


def serie_dix(k, L, C):
    FIGURES[f"ex{k}_q1"] = grille(L, C)
    FIGURES[f"ex{k}_q2"] = grille(L, C, "dix")
    FIGURES[f"ex{k}_q3"] = grille(L, C, "reste")
    FIGURES[f"ex{k}_q4"] = grille(L, C, "manque")
    FIGURES[f"ex{k}_q5"] = grille(L, C, "retire")


def zero_unite(n):
    """La collection de n (un nombre de dizaines entières) : aucun cube, donc 0 au rang des unités."""
    g, larg = collection(n // 100, (n // 10) % 10, 0, 0, 0, s=0.115, etiquettes=True)
    return tikz(g + t(larg / 2, -1.45, "que des dizaines entières :\\\\aucune unité seule", "a,text=otGreenDark", "north"))


def serie_fois10(k, n):
    FIGURES[f"ex{k}_q2"] = rangs(10 * n)
    FIGURES[f"ex{k}_q3"] = decalage(n, (n, 10, 10 * n, {"vert": "a"}))
    FIGURES[f"ex{k}_q4"] = plus10(n)
    FIGURES[f"ex{k}_q5"] = zero_unite(10 * n)


# ====================================================================== cours (exemples : 43, 16 × 2, 11 × 9, 52 — absents des exercices)
FIGURES["c_glisse"] = decalage(43, (43, 10, 430, {}))
FIGURES["c_dizaines"] = tikz(collection(0, 4, 3, 0, 0, etiquettes=True, vides=False)[0])
FIGURES["c_plaques"] = rangs(430)
FIGURES["c_fois10"] = fois10_rep([(52, None), (80, None)])
FIGURES["c_grille"] = grille(16, 2)
FIGURES["c_dix"] = grille(16, 2, "dix")
FIGURES["c_reste"] = grille(16, 2, "reste")
FIGURES["c_oubli"] = grille(16, 2, "manque")
FIGURES["c_parts"] = parts([(11, 9)])
FIGURES["c_plus10"] = plus10(52)

# ====================================================================== exercice 1 (5056) : 37 × 10
FIGURES["en1"] = tikz(tableau(0, 0, chiffres3(37), w=W) + t(1.5 * W, -2.1, "37 × 10 = ?", "big,text=otNavy", "north"))
FIGURES["ex1_q1"] = decalage(37, (37, 10, 370, {}))
serie_fois10(1, 37)

# ====================================================================== exercice 2 (5057) : 24, 60, 99 × 10
FIGURES["en2"] = fois10([(24, "r"), (60, "r"), (99, "r")])
FIGURES["ex2_q1"] = fois10_rep([(24, None), (60, None), (99, None)])
serie_fois10(2, 24)

# ====================================================================== exercice 3 (5058) : 13 × 4 et 16 × 3
FIGURES["en3"] = cartes_calcul("13 × 4", "16 × 3", w=2.9)
serie_dix(3, 13, 4)
FIGURES["ex3_q1"] = parts([(13, 4), (16, 3)])

# ====================================================================== exercice 4 (5059) : 18 × 5, 17 × 4, 19 × 6
FIGURES["en4"] = cartes_calcul("18 × 5", "17 × 4", "19 × 6", w=2.9)
serie_dix(4, 18, 5)
FIGURES["ex4_q1"] = parts([(18, 5), (17, 4), (19, 6)])

# ====================================================================== exercice 5 (5060) : 7 × 15 = 15 colonnes de 7
FIGURES["en5"] = grille(15, 7, "nu")
serie_dix(5, 15, 7)

# ====================================================================== exercice 6 (5061) : … × 10 = 450 ; 28 × 10
FIGURES["en6"] = fois10([(45, "a"), (28, "r")])
FIGURES["ex6_q1"] = fois10_rep([(45, None), (28, None)])
serie_fois10(6, 45)

# ====================================================================== exercice 7 (5062) : 10 paquets de 25
FIGURES["en7"] = tikz("".join(carte(0.75 + (k % 5) * 1.45, -(k // 5) * 1.25, "25", 1.2, 0.95, "colG", "moy,text=otNavy", 6) for k in range(10))
                      + t(3.65, -1.95, "10 paquets de 25 cartes", "a,text=otNavy", "north"))
FIGURES["ex7_q1"] = decalage(25, (10, 25, 250, {}))
serie_fois10(7, 25)

# ====================================================================== exercice 8 (5063) : 14 × 8
FIGURES["en8"] = tikz(grille(14, 8, "nu").replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")
                      + t(13 * PV / 2, -8 * PV - 0.05, "8 boîtes de 14 crayons", "a,text=otNavy", "north"))
serie_dix(8, 14, 8)

# ====================================================================== exercice 9 (5064) : l’erreur de Noé sur 17 × 3
FIGURES["en9"] = tikz(bulle(2.75, 1.0, "17 × 3 : je fais 30 + 7 = 37", w=6.3) + t(-0.3, 0.1, "Noé", "aG", "north"))
serie_dix(9, 17, 3)

# ====================================================================== exercice 10 (6424) : 12 sachets de 6 graines
FIGURES["en10"] = G_sacs(12, 6, 4)
serie_dix(10, 12, 6)
