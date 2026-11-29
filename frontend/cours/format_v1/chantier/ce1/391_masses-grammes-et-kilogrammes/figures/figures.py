# -*- coding: utf-8 -*-
"""Figures « album » de la notion 391 « Masses : grammes et kilogrammes » (CE1), refonte du 23/11.
Balance à plateaux (équilibre ou plateau le plus bas = le plus lourd), masses marquées, balance numérique,
barre de 1 kg = 1 000 g, droites à bonds pour ajouter ou retirer des grammes. Résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
KG = "1\\,000 g"


def T(corps, texte=None, y=-0.6, col="otNavy", x=0.0):
    if texte:
        corps += t(x, y, texte, f"moy,text={col}", "north")
    return tikz(corps)


def T2(corps, l1, l2, y=-0.5, col="otNavy", x=0.0):
    return tikz(corps + t(x, y, l1, f"moy,text={col}", "north") + t(x, y - 0.62, l2, f"moy,text={col}", "north"))


def m(v):
    return ("masse", v)


def bo(txt="", w=1.1, h=0.8, col="colC"):
    return ("boite", txt, w, h, col)


def droite2(a, c):
    b = a + c
    return tikz(droite_sauts(sorted((a, b)), [(a, b, (f"+{c} g" if c > 0 else f"−{-c} g"))], largeur=5.0, vertes=(b,)))


def cartes_g(*vals, w=2.0, vert=None, st="moy"):
    o = ""
    for k, v in enumerate(vals):
        cx = w / 2 + k * (w + 0.25)
        if vert is not None and k == vert:
            o += carte(cx, 0, v, w, 0.9, "otGreenDark", f"{st},text=otGreenDark", 12, epais=1.3)
        else:
            o += carte(cx, 0, v, w, 0.9, "otNavy", f"{st},text=otNavy", 7)
    return tikz(o)


def range_cartes(vals, w=1.7):
    o = ""
    for k, v in enumerate(vals):
        cx = w / 2 + k * (w + 0.7)
        o += carte(cx, 0, v, w, 0.85, "otGreenDark", "a,text=otGreenDark", 10)
        if k:
            o += t(cx - (w + 0.7) / 2, 0, "$<$", "moy,text=otMuted")
    return tikz(o)


def kilo(parties, noms, vert=None, cache=None):
    return tikz(schema_barres(1000, parties, noms, cache=cache, vert=vert, tout_nom="g").replace("{1,000 g}", "{1\\,000 g}"))


# ====================================================================== cours (exemples : 300 g + 100 g + 50 g, 2 kg, 600 g — absents des exercices)
FIGURES["c_balance"] = T(balance([bo("boîte")], [m("300 g"), m("100 g"), m("50 g")]), "équilibre : la boîte pèse 450 g", -0.5, "otGreenDark")
FIGURES["c_penche"] = T2(balance([bo("lourd", 1.35, 1.0)], [bo("léger", 1.35, 0.6, "colD")], penche=-1), "le plateau le plus bas :", "le plus lourd")
FIGURES["c_kilo"] = tikz("".join(f"\\filldraw[fill=colD!{12 + 6 * (k % 2)},draw=otNavy,line width=0.8pt] ({k * 0.6:.3f},-0.6) rectangle ({(k + 1) * 0.6:.3f},0);\n" for k in range(10))
                         + t(3.0, -0.7, "10 fois 100 g", "a,text=otNavy", "north") + t(3.0, 0.15, f"1 kg = {KG}", "moy,text=otGreenDark", "south"))
FIGURES["c_deux_kg"] = cartes_g("2 kg", f"2\\,000 g", w=2.6, vert=1)
FIGURES["c_numerique"] = T(balance_num(0, 0, "380 g", [bo("farine", 1.4, 0.9)]), "la balance affiche la masse", -1.35)
FIGURES["c_tare"] = T(balance_num(0, 0, "0 g", [bo("bol", 1.4, 0.5, "colD")]), "la tare : le bol vide affiche 0 g", -1.35)
FIGURES["c_ajouter"] = droite2(300, 150)
FIGURES["c_comparer"] = range_cartes(["90 g", "300 g", "800 g", "1 kg"])
FIGURES["c_unite"] = tikz(faux_vrai("5 kg", "5 g", w=2.6, legende_f="une pièce de\\\\5 kg : impossible", legende_v="une pièce légère"))
FIGURES["c_complement"] = kilo([700, 300], ["j’ai", "il manque"], vert=1)

# ====================================================================== 5146 : additionner les masses marquées
BAL1_ = balance([bo("boîte")], [m("500 g"), m("200 g"), m("20 g")])
FIGURES["en1"] = tikz(BAL1_)
FIGURES["ex1_q1"] = T2(BAL1_, "équilibre : les deux plateaux", "ont la même masse", col="otGreenDark")
FIGURES["ex1_q2"] = cartes_g("500 g", "200 g", "20 g")
FIGURES["ex1_q3"] = T(BAL1_, "500 + 200 = 700 g", -0.5, "otGreenDark")
FIGURES["ex1_q4"] = T(BAL1_, "700 + 20 = 720 g", -0.5, "otGreenDark")
FIGURES["ex1_q5"] = kilo([720, 280], ["boîte", "il manque"], vert=1)

# ====================================================================== 5147 : un kilogramme en grammes
FIGURES["en2"] = tikz(boite_obj(1.1, 0, "sucre 1 kg", 2.2, 1.6) + boite_obj(3.8, 0, "100 g", 1.3, 0.7, "colD"))
FIGURES["ex2_q1"] = FIGURES["c_kilo"]
FIGURES["ex2_q2"] = cartes_g("1 kg", KG, w=2.7, vert=1)
FIGURES["ex2_q3"] = T(balance([bo("100 g", 1.3, 0.6, "colD")], [bo("1 kg", 1.4, 1.2)], penche=1), "le sachet est plus léger", -0.5, "otGreenDark")
FIGURES["ex2_q4"] = tikz("".join(boite_obj(0.35 + k * 0.62, 0, "", 0.5, 0.6, "colD") for k in range(10))
                         + t(3.1, -0.15, "10 sachets de 100 g = 1 kg", "moy,text=otGreenDark", "north"))
FIGURES["ex2_q5"] = T(balance([bo("10 × 100 g", 2.3, 0.8, "colD")], [m("1 kg")]), "équilibre : 1 kg", -0.5, "otGreenDark")

# ====================================================================== 5148 : ranger quatre objets
FIGURES["en3"] = cartes_g("750 g", "1 kg", "80 g", "500 g", w=1.95)
FIGURES["ex3_q1"] = cartes_g("750 g", "1 kg", "80 g", "500 g", w=1.95, vert=1)
FIGURES["ex3_q2"] = cartes_g("1 kg", KG, w=2.7, vert=1)
FIGURES["ex3_q3"] = cartes_g("750 g", "1 kg", "80 g", "500 g", w=1.95, vert=2)
FIGURES["ex3_q4"] = range_cartes(["80 g", "500 g", "750 g", "1 kg"])
FIGURES["ex3_q5"] = droite2(750, 250)

# ====================================================================== 5149 : la masse d’une gomme
GOMME_ = "\\filldraw[fill=red!15,draw=red!60!black,line width=1.0pt,rounded corners=3pt] (0,0) rectangle (1.4,0.6);\n"
FIGURES["en4"] = tikz(GOMME_ + carte(3.25, 0.3, "20 g ?", 2.1, 0.8, "otNavy", "moy,text=otNavy", 7) + carte(5.85, 0.3, "20 kg ?", 2.4, 0.8, "otNavy", "moy,text=otNavy", 7))
FIGURES["ex4_q1"] = tikz(faux_vrai("20 kg", "20 g", w=3.0, legende_f="bien trop lourd", legende_v="une gomme légère"))
FIGURES["ex4_q2"] = T(GOMME_ + croix(2.1, 0.3) + t(2.5, 0.3, "20 kg : plus lourd qu’un\\\\gros sac de pommes de terre", "a,text=red!70!black", "west"))
FIGURES["ex4_q3"] = T(balance_num(0, 0, "? g", [bo("gomme", 1.85, 0.5, "red")]), "on vérifie avec une balance", -1.35)
FIGURES["ex4_q4"] = T(balance_num(0, 0, "20 g", [bo("gomme", 1.85, 0.5, "red")]), "unité : le gramme (g)", -1.35, "otGreenDark")
FIGURES["ex4_q5"] = T(balance_num(0, 0, "0 g", [bo("bol", 1.4, 0.5, "colD")]), "tare : le récipient vide affiche 0 g", -1.35)

# ====================================================================== 5150 : ajouter une masse dans une boîte
FIGURES["en5"] = tikz(balance_num(0, 0, "400 g", [bo("boîte", 1.4, 0.9)]) + carte(3.0, 0.5, "+ 250 g", 2.4, 0.85, "otNavy", "moy,text=otNavy", 7))
FIGURES["ex5_q1"] = tikz(balance_num(0, 0, "400 g", [bo("boîte", 1.4, 0.9)]) + fleche(2.4, -0.6, 2.4, 0.6) + t(2.6, 0.0, "la masse\\\\augmente", "a,text=otGreenDark", "west"))
FIGURES["ex5_q2"] = droite2(400, 200)
FIGURES["ex5_q3"] = droite2(600, 50)
FIGURES["ex5_q4"] = tikz(comparer_barres(1000, 650, "1 kg", "total", vert_ecart=False) + t(3.2, -2.1, "650 g est plus léger que 1 kg", "moy,text=otGreenDark", "north"))
FIGURES["ex5_q5"] = droite2(650, -250)

# ====================================================================== 5151 : compléter un kilogramme
FIGURES["en6"] = tikz(balance([m("800 g")], [m("1 kg")], penche=1))
FIGURES["ex6_q1"] = cartes_g("1 kg", KG, w=2.7, vert=1)
FIGURES["ex6_q2"] = kilo([800, 200], ["j’ai", "il manque"], vert=1)
FIGURES["ex6_q3"] = T(cartes_g("100 g", "100 g", w=2.1).replace("\\end{tikzpicture}", "") .replace("\\begin{tikzpicture}\n", "")
                      , "100 + 100 = 200 g", -0.6, "otGreenDark", 2.2)
FIGURES["ex6_q4"] = tikz(faux_vrai("820 g", KG, w=3.7, ecart=0.8, legende_f="800 + 20 :\\\\pas assez", legende_v="le but"))
FIGURES["ex6_q5"] = T(balance([m("800 g"), m("100 g"), m("100 g")], [m("1 kg")]), "équilibre", -0.5, "otGreenDark")

# ====================================================================== 5152 : retirer une partie du sachet
FIGURES["en7"] = tikz(boite_obj(1.0, 0, "850 g", 1.8, 1.4, "otGreenDark") + carte(3.7, 0.7, "− 175 g", 2.4, 0.85, "red!70!black", "moy,text=red!70!black", 6))
FIGURES["ex7_q1"] = tikz(boite_obj(1.0, 0, "850 g", 1.8, 1.4, "otGreenDark") + t(2.2, 0.7, "au départ : 850 g", "moy,text=otNavy", "west"))
FIGURES["ex7_q2"] = droite2(850, -100)
FIGURES["ex7_q3"] = droite2(750, -70)
FIGURES["ex7_q4"] = droite2(680, -5)
FIGURES["ex7_q5"] = tikz(addition_posee([675, 175]) + t(1.4, -3.78, "675 + 175 = 850", "moy,text=otGreenDark", "north"))

# ====================================================================== 5153 : grand ne signifie pas lourd
CARTON_ = boite_obj(1.2, 0, "vide", 2.2, 1.8, "brown") + boite_obj(4.3, 0, "cailloux", 1.7, 0.8, "otMuted")
FIGURES["en8"] = tikz(CARTON_)
FIGURES["ex8_q1"] = T(CARTON_ + t(2.9, 1.2, "?", "big,text=otMuted"), "en regardant : on ne sait pas", -0.2, x=2.7)
FIGURES["ex8_q2"] = T(CARTON_, "je soupèse avec mes mains", -0.2, x=2.7)
FIGURES["ex8_q3"] = T(balance([bo("carton", 1.65, 1.1, "brown")], [bo("cailloux", 1.7, 0.7, "otMuted")]), "une balance compare", -0.5)
FIGURES["ex8_q4"] = T2(balance([bo("carton", 1.65, 1.1, "brown")], [bo("cailloux", 1.7, 0.7, "otMuted")], penche=1),
                      "le plateau le plus bas :", "le plus lourd", col="otGreenDark")
FIGURES["ex8_q5"] = T(balance([bo("A", 1.0, 0.8)], [bo("B", 1.0, 0.8, "colD")]), "équilibre : même masse", -0.5, "otGreenDark")

# ====================================================================== 5154 : peser puis ranger
FIGURES["en9"] = cartes_g("A : 80 g", "B : 250 g", "C : 1 kg", w=2.4, st="a")
FIGURES["ex9_q1"] = tikz(carte(3.9, 0, "objet — nombre — unité", 7.8, 0.9, "colG", "moy,text=otNavy", 6) + t(3.9, -0.65, "exemple : A — 80 — g", "a,text=otNavy", "north"))
FIGURES["ex9_q2"] = cartes_g("1 kg", KG, w=2.7, vert=1)
FIGURES["ex9_q3"] = range_cartes(["A : 80 g", "B : 250 g", "C : 1 kg"], w=2.3)
FIGURES["ex9_q4"] = droite2(80, 170)
FIGURES["ex9_q5"] = T(balance_num(0, 0, "0 g"), "je vérifie le zéro, puis je pèse à nouveau", -1.35)

# ====================================================================== 6434 : le bol de graines
FIGURES["en10"] = tikz(balance_num(0, 0, "50 g", [bo("bol", 1.4, 0.5, "colD")]) + balance_num(3.8, 0, "450 g", [bo("bol + graines", 2.8, 0.8, "colD")]))
FIGURES["ex10_q1"] = tikz(schema_barres(450, [50, 400], ["bol", "graines"], vert=1, tout_nom="g"))
FIGURES["ex10_q2"] = droite2(400, 200)
FIGURES["ex10_q3"] = kilo([600, 400], ["graines", "à ajouter"], vert=1)
FIGURES["ex10_q4"] = T(carte(2.3, 0, "600 g + 400 g", 4.6, 0.9, "otNavy", "moy,text=otNavy", 7), f"= {KG}", -0.65, "otGreenDark", x=2.3)
FIGURES["ex10_q5"] = T(balance_num(0, 0, "0 g", [bo("bol", 1.4, 0.5, "colD")]), "tare avec le bol vide, puis les graines", -1.35)
