# -*- coding: utf-8 -*-
"""Figures « album » de la notion 392 « Euros, centimes et prix à virgule » (CE1), refonte du 23/11.
Pièces (euros bicolores, centimes dorés ou cuivrés), billets, étiquettes de prix ; tout se calcule en centimes.
Dessins schématiques, sans échelle. Résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


ST_PIECE = "petit,text=otInk,font=\\otRegular\\fontsize{9.5}{11}\\selectfont"


def piece(cx, cy, val, entoure=False):
    """val : "2 €", "1 €", "50 c", "20 c", "10 c", "5 c", "2 c", "1 c" (tailles relatives respectées, texte toujours dans la pièce)."""
    r = {"2 €": 0.64, "1 €": 0.6, "50 c": 0.62, "20 c": 0.57, "10 c": 0.53, "5 c": 0.55, "2 c": 0.5, "1 c": 0.46}[val]
    if val.endswith("€"):
        ext, inte = ("otOrange!45", "otMuted!35") if val == "2 €" else ("otMuted!35", "otOrange!45")
        o = f"\\filldraw[fill={ext},draw=otInk!70,line width=0.9pt] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"
        o += f"\\filldraw[fill={inte},draw=otInk!50,line width=0.6pt] ({cx:.3f},{cy:.3f}) circle ({r * 0.72:.3f});\n"
    else:
        fill = "otOrange!40" if val in ("50 c", "20 c", "10 c") else "brown!35"
        o = f"\\filldraw[fill={fill},draw=otInk!70,line width=0.9pt] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"
    o += t(cx, cy, val, ST_PIECE)
    if entoure:
        o += f"\\draw[otGreenDark,line width=2.0pt] ({cx:.3f},{cy:.3f}) circle ({r + 0.12:.3f});\n"
    return o


def pieces(vals, x=0.0, y=0.0, pas=1.5, entoure=()):
    return "".join(piece(x + k * pas, y, v, k in entoure) for k, v in enumerate(vals))


def billet(cx, cy, val, w=2.2, h=1.15):
    """Billet : rectangle bleu à double bord, valeur au centre."""
    o = f"\\filldraw[fill=colD!15,draw=colD,line width=1.0pt,rounded corners=3pt] ({cx - w / 2:.3f},{cy - h / 2:.3f}) rectangle ({cx + w / 2:.3f},{cy + h / 2:.3f});\n"
    o += f"\\draw[colD!55,line width=0.6pt,rounded corners=2pt] ({cx - w / 2 + 0.12:.3f},{cy - h / 2 + 0.12:.3f}) rectangle ({cx + w / 2 - 0.12:.3f},{cy + h / 2 - 0.12:.3f});\n"
    return o + t(cx, cy, val, "moy,text=colD")


def etiquette(cx, cy, prix, vert=False, w=None):
    """Étiquette de prix (forme d’étiquette avec un trou)."""
    w = w or 0.5 + 0.3 * len(prix)
    col = "otGreenDark" if vert else "otNavy"
    o = (f"\\filldraw[fill={col}!{12 if vert else 6},draw={col},line width={1.3 if vert else 1.0}pt,line join=round] "
         f"({cx - w / 2 + 0.3:.3f},{cy + 0.4:.3f}) -- ({cx + w / 2:.3f},{cy + 0.4:.3f}) -- ({cx + w / 2:.3f},{cy - 0.4:.3f}) -- "
         f"({cx - w / 2 + 0.3:.3f},{cy - 0.4:.3f}) -- ({cx - w / 2:.3f},{cy:.3f}) -- cycle;\n")
    o += f"\\draw[{col},line width=0.8pt] ({cx - w / 2 + 0.22:.3f},{cy:.3f}) circle (0.07);\n"
    return o + t(cx + 0.18, cy, prix, f"moy,text={col}")


def etiquettes(prix, vert=(), pas=None, rel=None, vertical=False):
    o = ""
    ecart = 0.8 if rel else 0.35
    w = max(0.95 + 0.26 * len(x) for x in prix)
    p = pas or w + ecart
    par_ligne = 2 if len(prix) * p - ecart > 9.3 else len(prix)      # trop large pour un téléphone : deux rangées
    for k, v in enumerate(prix):
        if vertical:
            o += etiquette(w / 2, -k * 1.15, v, k in vert, w)
        else:
            col, lig = k % par_ligne, k // par_ligne
            o += etiquette(w / 2 + col * p, -lig * 1.25, v, k in vert, w)
            if rel and k:
                if col:
                    o += t(col * p - ecart / 2, -lig * 1.25, "$<$", "moy,text=otMuted")
                else:                                               # suite du rangement : « < » en bout de rangée précédente
                    o += t(par_ligne * p - ecart / 2, -(lig - 1) * 1.25, "$<$", "moy,text=otMuted")
    return tikz(o)


def larg(txt):
    return max(2.2, 0.6 + 0.3 * len(txt.replace("\\,", "")))


def egal(gauche, droite, sous=None, col="otGreenDark"):
    """Carte « gauche = droite » (conversion) ; l’une sous l’autre si elles ne tiennent pas sur une ligne."""
    wg, wd = larg(gauche), larg(droite)
    fond, ep = (12, 1.3) if col == "otGreenDark" else (7, 0.9)
    if wg + wd + 1.2 <= 8.4:
        o = carte(wg / 2, 0, gauche, wg, 0.95, "otNavy", "moy,text=otNavy", 7) + t(wg + 0.6, 0, "=", "big,text=otMuted")
        o += carte(wg + 1.2 + wd / 2, 0, droite, wd, 0.95, col, f"moy,text={col}", fond, epais=ep)
        xm, yb = (wg + 1.2 + wd) / 2, -0.7
    else:
        W = max(wg, wd)
        o = carte(W / 2, 0, gauche, W, 0.95, "otNavy", "moy,text=otNavy", 7) + t(W / 2, -0.85, "=", "big,text=otMuted")
        o += carte(W / 2, -1.7, droite, W, 0.95, col, f"moy,text={col}", fond, epais=ep)
        xm, yb = W / 2, -2.4
    if sous:
        o += t(xm, yb, sous, "a,text=otNavy", "north")
    return tikz(o)


def T(corps, texte, y, col="otGreenDark", x=2.5):
    return tikz(corps + t(x, y, texte, f"moy,text={col}", "north"))


def rendre(a, b, unite=" c"):
    return tikz(droite_sauts([a, b], [(a, b, f"+{b - a}{unite}")], largeur=5.0, vertes=(b,)))


def pose(ops, legende):
    return tikz(addition_posee(ops) + t(1.4, -3.78, legende, "moy,text=otGreenDark", "north"))


# ====================================================================== cours (exemples : 2 € 30 c, 3,05 €, 0,60 €, 10 € − 6,50 € — absents des exercices)
FIGURES["c_pieces"] = tikz(pieces(["2 €", "1 €", "50 c", "20 c", "10 c"], 0.7) + pieces(["5 c", "2 c", "1 c"], 2.2, -1.45)
                           + t(3.7, -2.2, "pièces d’euros et de centimes", "a,text=otNavy", "north"))
FIGURES["c_cent"] = egal("1 €", "100 centimes")
FIGURES["c_lire"] = T(pieces(["2 €", "20 c", "10 c"], 0.6), "2 € et 30 c = 2,30 €", -0.85, x=2.1)
FIGURES["c_virgule"] = tikz(etiquette(1.4, 0, "3,05 €", w=2.4) + t(3.0, 0.25, "3 : les euros", "a,text=otNavy", "west")
                            + t(3.0, -0.3, "05 : les centimes", "a,text=colC!80!black", "west"))
FIGURES["c_zero"] = tikz(faux_vrai("3,5 €", "3,05 €", w=2.7, legende_f="3 € et 50 c", legende_v="3 € et 5 c"))
FIGURES["c_convertir"] = egal("3,05 €", "305 centimes")
FIGURES["c_comparer"] = etiquettes(["0,60 €", "1 €", "2,30 €"], rel=True)
FIGURES["c_somme"] = pose([230, 60], "290 c = 2,90 €")
FIGURES["c_monnaie"] = rendre(650, 1000)
FIGURES["c_billets"] = tikz(billet(1.2, 0, "5 €") + billet(3.7, 0, "10 €") + billet(6.2, 0, "20 €"))

# ====================================================================== 5155 : lire une collection de pièces
P1_ = ["1 €", "50 c", "10 c", "5 c"]
FIGURES["en1"] = tikz(pieces(P1_, 0.6))
FIGURES["ex1_q1"] = T(pieces(P1_, 0.6, entoure=(0,)), "la pièce de 1 €", -0.9, x=2.85)
FIGURES["ex1_q2"] = T(pieces(P1_[1:], 0.6), "50 + 10 + 5 = 65 c", -0.85, x=2.1)
FIGURES["ex1_q3"] = egal("1 € et 65 c", "1 € 65 c")
FIGURES["ex1_q4"] = tikz(etiquette(1.4, 0, "1,65 €", True, 2.4) + t(3.0, 0.25, "1 : l’euro", "a,text=otNavy", "west") + t(3.0, -0.3, "65 : les centimes", "a,text=colC!80!black", "west"))
FIGURES["ex1_q5"] = T(pieces(P1_, 0.6), "100 + 65 = 165 c", -0.85, x=2.85)

# ====================================================================== 5156 : écrire les prix en centimes
FIGURES["en2"] = etiquettes(["1 €", "2,40 €", "0,85 €"])
FIGURES["ex2_q1"] = egal("1 €", "100 c")
FIGURES["ex2_q2"] = egal("2,40 €", "240 c", "200 c + 40 c")
FIGURES["ex2_q3"] = egal("0,85 €", "85 c", "0 euro et 85 centimes")
FIGURES["ex2_q4"] = etiquettes(["1 €", "2,40 €", "0,85 €"], vert=(2,))
FIGURES["ex2_q5"] = egal("240 c", "2,40 €")

# ====================================================================== 5157 : garder la place des centimes
FIGURES["en3"] = cartes_calcul("4 € et 5 c", "4 € et 50 c", "9 €", w=3.8, st="moy")
FIGURES["ex3_q1"] = egal("4 € et 5 c", "4,05 €", "le 0 garde la place")
FIGURES["ex3_q2"] = egal("4 € et 50 c", "4,50 €")
FIGURES["ex3_q3"] = egal("9 €", "9,00 €", "0 centime")
FIGURES["ex3_q4"] = tikz(compare("4,05 €", "<", "4,50 €", w=2.6, juste=True))
FIGURES["ex3_q5"] = rendre(405, 450)

# ====================================================================== 5158 : ranger les étiquettes
FIGURES["en4"] = etiquettes(["2,50 €", "2,05 €", "1,90 €", "2 €"])
FIGURES["ex4_q1"] = egal("2 €", "2,00 €")
FIGURES["ex4_q2"] = etiquettes(["2,50 €", "2,05 €", "1,90 €", "2 €"], vert=(2,))
FIGURES["ex4_q3"] = etiquettes(["2,50 €", "2,05 €", "1,90 €", "2 €"], vert=(0,))
FIGURES["ex4_q4"] = etiquettes(["1,90 €", "2 €", "2,05 €", "2,50 €"], vert=(0, 1, 2, 3), rel=True)
FIGURES["ex4_q5"] = rendre(190, 200)

# ====================================================================== 5159 : constituer quatre-vingts centimes
FIGURES["en5"] = tikz(pieces(["50 c", "20 c", "10 c"], 0.6))
FIGURES["ex5_q1"] = T(pieces(["50 c", "20 c", "10 c"], 0.6), "50 + 20 + 10 = 80 c", -0.85, x=2.1)
FIGURES["ex5_q2"] = T(pieces(["20 c"] * 4, 0.6), "20 + 20 + 20 + 20 = 80 c", -0.85, x=2.85)
FIGURES["ex5_q3"] = tikz(pieces(["50 c", "20 c", "10 c"], 0.6) + t(6.05, 0, "3 pièces", "a,text=otNavy", "west")
                         + pieces(["20 c"] * 4, 0.6, -1.45) + t(6.05, -1.45, "4 pièces", "a,text=otNavy", "west"))
FIGURES["ex5_q4"] = egal("3 pièces : 80 c", "4 pièces : 80 c", "même valeur")
FIGURES["ex5_q5"] = tikz(schema_barres(100, [80, 20], ["j’ai", "il manque"], vert=1, tout_nom="c"))

# ====================================================================== 5160 : un cahier et un crayon
FIGURES["en6"] = etiquettes(["cahier 1,25 €", "crayon 0,75 €"], vertical=True)
FIGURES["ex6_q1"] = egal("1,25 €", "125 c")
FIGURES["ex6_q2"] = egal("0,75 €", "75 c")
FIGURES["ex6_q3"] = pose([125, 75], "200 centimes")
FIGURES["ex6_q4"] = egal("200 c", "2 €")
FIGURES["ex6_q5"] = T(piece(1.0, 0, "2 €", True), "2 € = 200 c : juste", -0.95, x=1.0)

# ====================================================================== 5161 : la monnaie sur cinq euros
FIGURES["en7"] = tikz(etiquette(1.3, 0, "3,80 €", w=2.4) + billet(4.3, 0, "5 €"))
FIGURES["ex7_q1"] = egal("5 €", "500 c")
FIGURES["ex7_q2"] = egal("3,80 €", "380 c")
FIGURES["ex7_q3"] = rendre(380, 500)
FIGURES["ex7_q4"] = T(pieces(["1 €", "20 c"], 0.6), "1 € et 20 c = 1,20 €", -0.85, x=1.35)
FIGURES["ex7_q5"] = pose([380, 120], "380 c + 120 c = 500 c = 5 €")

# ====================================================================== 5162 : deux achats et la monnaie
FIGURES["en8"] = tikz(etiquette(1.3, 0.7, "2,45 €", w=2.4) + etiquette(1.3, -0.5, "1,35 €", w=2.4) + billet(4.3, 0.1, "5 €"))
FIGURES["ex8_q1"] = tikz(etiquette(1.3, 0.6, "2,45 €", w=2.4) + t(2.8, 0.6, "= 245 c", "moy,text=otGreenDark", "west")
                         + etiquette(1.3, -0.6, "1,35 €", w=2.4) + t(2.8, -0.6, "= 135 c", "moy,text=otGreenDark", "west"))
FIGURES["ex8_q2"] = pose([245, 135], "380 centimes")
FIGURES["ex8_q3"] = egal("380 c", "3,80 €")
FIGURES["ex8_q4"] = rendre(380, 500)
FIGURES["ex8_q5"] = T(pieces(["1 €", "20 c"], 0.6), "1,20 € de monnaie", -0.85, x=1.35)

# ====================================================================== 5163 : comparer des unités différentes
FIGURES["en9"] = tikz(bulle(3.7, 1.0,"12 € valent moins que 60 c,\\\\car 12 est plus petit que 60.", w=7.6, h=1.45) + t(-0.15, -0.3, "Lina", "aG", "north"))
FIGURES["ex9_q1"] = tikz(carte(1.3, 0, "12 €", 2.2, 0.95, "otNavy", "moy,text=otNavy", 7) + carte(4.3, 0, "60 c", 2.2, 0.95, "otNavy", "moy,text=otNavy", 7)
                         + t(2.8, -0.7, "deux unités différentes", "a,text=red!70!black", "north"))
FIGURES["ex9_q2"] = egal("1 €", "100 c")
FIGURES["ex9_q3"] = tikz(schema_barres(100, [60, 40], ["60 c", "manque"], tout_nom="c = 1 €"))
FIGURES["ex9_q4"] = egal("12 €", "1\\,200 c", "plus grand que 60 c")
FIGURES["ex9_q5"] = tikz(carte(3.9, 0, "même unité pour comparer", 7.8, 0.95, "otGreenDark", "a,text=otGreenDark", 12, epais=1.3))

# ====================================================================== 6435 : deux objets et une pièce rendue
FIGURES["en10"] = tikz(etiquette(1.3, 0.7, "2,05 €", w=2.4) + etiquette(1.3, -0.5, "0,95 €", w=2.4) + billet(4.3, 0.1, "5 €"))
FIGURES["ex10_q1"] = tikz(etiquette(1.3, 0.6, "2,05 €", w=2.4) + t(2.8, 0.6, "= 205 c", "moy,text=otGreenDark", "west")
                          + etiquette(1.3, -0.6, "0,95 €", w=2.4) + t(2.8, -0.6, "= 95 c", "moy,text=otGreenDark", "west"))
FIGURES["ex10_q2"] = pose([205, 95], "300 c = 3 €")
FIGURES["ex10_q3"] = rendre(300, 500)
FIGURES["ex10_q4"] = T(piece(1.0, 0, "2 €", True), "une pièce de 2 € suffit", -0.95, x=1.0)
FIGURES["ex10_q5"] = egal("3 € + 2 €", "5 €", "achats + monnaie = billet")
