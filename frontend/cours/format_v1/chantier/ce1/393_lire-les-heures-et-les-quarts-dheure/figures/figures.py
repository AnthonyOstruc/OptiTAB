# -*- coding: utf-8 -*-
"""Figures « album » de la notion 393 « Lire les heures et les quarts d’heure » (CE1), refonte du 23/11.
Code couleur constant : petite aiguille ORANGE (les heures), grande aiguille BLEUE (les minutes), temps écoulé en
quartiers colorés, résultat en vert ; soleil = matin ou après-midi, lune = soir."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
R = 1.6


def lignes(x, y, textes, st="moy,text=otGreenDark", pas=0.62):
    o = ""
    for k, tx in enumerate(textes):
        o += t(x, y - k * pas, tx, st, "north")
    return o


def H(h=None, m=0, textes=(), col="otGreenDark", icone=None, bas=None, **kw):
    """Une horloge centrée en (0, 0) avec une ou deux lignes de texte dessous ; icone = "soleil" / "lune" en haut à droite."""
    r = kw.pop("r", R)
    o = horloge(h, m, 0, 0, r, **kw)
    if icone == "soleil":
        o += soleil(r + 0.55, r - 0.15)
    elif icone == "lune":
        o += lune(r + 0.55, r - 0.15)
    y = bas if bas is not None else (-r - (0.7 if kw.get("minutes") else 0.3))
    return tikz(o + lignes(0, y, list(textes), f"moy,text={col}"))


def legende(x, y, mise=None):
    """Légende des aiguilles : trait orange épais = petite (heures), trait bleu = grande (minutes)."""
    o = f"\\draw[colC,line width=3.4pt,line cap=round] ({x:.3f},{y:.3f}) -- ({x + 0.55:.3f},{y:.3f});\n"
    o += t(x + 1.05, y, "petite : les heures", "aC" if mise != "grande" else "aG", "west")
    o += f"\\draw[colD,line width=2.2pt,line cap=round] ({x:.3f},{y - 0.8:.3f}) -- ({x + 0.85:.3f},{y - 0.8:.3f});\n"
    o += t(x + 1.05, y - 0.8, "grande : les minutes", "aD" if mise != "petite" else "aG", "west")
    return o


def deux(h1, m1, h2, m2, t1, t2, r=1.3, ecart=3.6, i1=None, i2=None, kw1=None, kw2=None, haut=None, sous=None):
    """Deux horloges côte à côte, chacune avec son texte ; haut = (texte1, texte2) au-dessus (A, B…)."""
    o = horloge(h1, m1, 0, 0, r, **(kw1 or {})) + horloge(h2, m2, ecart, 0, r, **(kw2 or {}))
    for cx, ic in ((0, i1), (ecart, i2)):
        if ic == "soleil":
            o += soleil(cx + r + 0.3, r + 0.05, 0.24)
        elif ic == "lune":
            o += lune(cx + r + 0.3, r + 0.05, 0.3)
    o += lignes(0, -r - 0.3, t1 if isinstance(t1, list) else [t1]) + lignes(ecart, -r - 0.3, t2 if isinstance(t2, list) else [t2])
    if haut:
        o += t(0, r + 0.2, haut[0], "moy,text=otNavy", "south") + t(ecart, r + 0.2, haut[1], "moy,text=otNavy", "south")
    if sous:
        n = max(len(t1) if isinstance(t1, list) else 1, len(t2) if isinstance(t2, list) else 1)
        o += t(ecart / 2, -r - 0.45 - 0.62 * n, sous, "moy,text=otNavy", "north")
    return tikz(o)


def plus12(a, b, op="+ 12", sous=None):
    """Carte « a » → flèche (op) → carte verte « b »."""
    o = carte(1.2, 0, a, 2.4, 1.0, "otNavy", "moy,text=otNavy", 8)
    o += f"\\draw[fl] (2.55,0) -- (4.15,0);\n" + t(3.35, 0.12, op, "a,text=otNavy", "south")
    o += carte(5.5, 0, b, 2.4, 1.0, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
    if sous:
        o += t(3.35, -0.8, sous, "a,text=otMuted", "north")
    return tikz(o)


Q = [(0, 15, "colD"), (15, 30, "colG"), (30, 45, "colD"), (45, 60, "colG")]
VERT = "otGreenDark"

# ====================================================================== cours (exemples : 3 h, 7 h, 1 h, 8 h…, 5 h 30, 1 h 45, 8 h 15 / 20 h 15, 15 h 30, 4 h 15 — absents des exercices)
FIGURES["c_aiguilles"] = tikz(horloge(3, 0, 0, 0, R) + legende(2.1, 0.45) + t(0, -R - 0.3, "il est 3 h", "moy,text=otGreenDark", "north"))
FIGURES["c_pile"] = deux(7, 0, 1, 0, "7 h", "1 h", sous="grande sur 12 : heure pile")
FIGURES["c_tour"] = H(None, textes=["1 tour de la grande", "= 60 minutes"], col="otNavy", minutes=True)
o = ""
for k, (m, mot) in enumerate([(0, "pile"), (15, "et quart"), (30, "et demie"), (45, "moins le quart")]):
    cx, cy = (k % 2) * 3.9, -(k // 2) * 4.3
    o += horloge(1, m, cx, cy, 1.25, secteurs=[(0, m, "colD")] if m else ())
    o += t(cx, cy - 1.45, f"1 h {m}" if m else "1 h", "moy,text=otGreenDark", "north") + t(cx, cy - 2.03, mot, "a,text=otNavy", "north")
FIGURES["c_quarts"] = tikz(o)
FIGURES["c_avance"] = deux(5, 0, 5, 30, "5 h", "5 h 30", kw2={"surligne": (5, 6)}, sous="la petite avance aussi")
FIGURES["c_moins"] = tikz(horloge(1, 45, 0, 0, R) + fleche_arc(0, 0, R, 45, 60, texte="15 min")
                          + lignes(0, -R - 0.3, ["1 h 45", "2 h moins le quart"]))
FIGURES["c_journee"] = deux(8, 15, 8, 15, ["8 h 15", "le matin"], ["20 h 15", "le soir"], i1="soleil", i2="lune",
                            sous="même position des aiguilles")
o = ""
for k, (a, b, s) in enumerate([("3 h", "15 h", "l’après-midi"), ("7 h", "19 h", "le soir")]):
    y = -k * 2.0
    o += carte(1.2, y, a, 2.4, 1.0, "otNavy", "moy,text=otNavy", 8)
    o += f"\\draw[fl] (2.55,{y:.3f}) -- (4.15,{y:.3f});\n" + t(3.35, y + 0.12, "+ 12", "a,text=otNavy", "south")
    o += carte(5.5, y, b, 2.4, 1.0, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
    o += t(3.35, y - 0.6, s, "a,text=otMuted", "north")
FIGURES["c_plus12"] = tikz(o)
FIGURES["c_numerique"] = tikz(horloge(3, 30, 0, 0, 1.5) + soleil(1.95, 1.35, 0.24) + ecran(4.3, 0, "15:30")
                              + t(4.3, -0.75, "15 h 30", "moy,text=otGreenDark", "north"))
FIGURES["c_dessiner"] = deux(4, 15, 4, 15, ["1. la grande", "sur 3"], ["2. la petite", "juste après 4"], ecart=4.1, kw1={"petite": False})

# ====================================================================== 5164 : A 9 h 15, B 11 h 30 (matin)
FIGURES["en1"] = deux(9, 15, 11, 30, [], [], haut=("A", "B"), i2="soleil")
FIGURES["ex1_q1"] = tikz(horloge(9, 15, 0, 0, R) + legende(2.1, 0.45, mise="grande"))
FIGURES["ex1_q2"] = H(9, 15, ["15 minutes"], minutes=True, secteurs=[(0, 15, "colD")])
FIGURES["ex1_q3"] = H(9, 15, ["9 h 15"], icone="soleil")
FIGURES["ex1_q4"] = H(11, 30, ["11 h 30"], icone="soleil", secteurs=[(0, 30, "colD")])
FIGURES["ex1_q5"] = H(11, 30, ["la petite avance :", "entre 11 et 12"], surligne=(11, 12))

# ====================================================================== 5165 : dessiner 6 h 45
FIGURES["en2"] = H(None, 0, ["dessine 6 h 45"], col="otNavy")
FIGURES["ex2_q1"] = H(None, 0, ["3 quarts d’heure"], secteurs=Q[:3])
FIGURES["ex2_q2"] = H(6, 45, ["grande sur 9"], petite=False)
FIGURES["ex2_q3"] = H(6, 45, ["petite entre 6 et 7"], surligne=(6, 7))
FIGURES["ex2_q4"] = H(6, 45, ["plus près du 7"], surligne=(7,))
FIGURES["ex2_q5"] = tikz(horloge(6, 45, 0, 0, R) + fleche_arc(0, 0, R, 45, 60, texte="15 min")
                         + lignes(0, -R - 0.3, ["7 h moins le quart"]))

# ====================================================================== 5166 : 4 h de l’après-midi
FIGURES["en3"] = H(4, 0, ["4 h de l’après-midi"], col="otNavy", icone="soleil")
FIGURES["ex3_q1"] = H(4, 0, ["grande sur 12"], petite=False)
FIGURES["ex3_q2"] = H(4, 0, ["petite sur 4"], grande=False, surligne=(4,))
FIGURES["ex3_q3"] = plus12("4 h", "16 h", sous="l’après-midi")
FIGURES["ex3_q4"] = deux(4, 0, 4, 0, "4 h", "16 h", i1="lune", i2="soleil", sous="même position")
FIGURES["ex3_q5"] = tikz(horloge(4, 0, 0, 0, 1.5) + soleil(1.95, 1.35, 0.24) + ecran(4.3, 0, "16:00")
                         + t(4.3, -0.75, "16 h", "moy,text=otGreenDark", "north"))

# ====================================================================== 5167 : A 14 h 15, B 17 h 45
FIGURES["en4"] = deux(2, 15, 5, 45, [], [], haut=("A", "B"), i2="soleil")
FIGURES["ex4_q1"] = H(2, 15, ["15 minutes"], minutes=True, secteurs=[(0, 15, "colD")])
FIGURES["ex4_q2"] = H(2, 15, ["2 h a commencé"], surligne=(2,))
FIGURES["ex4_q3"] = plus12("2 h 15", "14 h 15", sous="l’après-midi")
FIGURES["ex4_q4"] = H(5, 45, ["45 minutes"], minutes=True, secteurs=Q[:3])
FIGURES["ex4_q5"] = plus12("5 h 45", "17 h 45", sous="l’après-midi")

# ====================================================================== 5168 : quarts et demies
FIGURES["en5"] = H(None, 0, ["1 heure = 60 minutes"], col="otNavy", secteurs=Q)
FIGURES["ex5_q1"] = H(None, 0, ["une demi-heure", "30 minutes"], secteurs=[(0, 30, VERT)])
FIGURES["ex5_q2"] = H(None, 0, ["un quart d’heure", "15 minutes"], secteurs=[(0, 15, VERT)])
FIGURES["ex5_q3"] = H(None, 0, ["15 + 15 = 30 minutes"], secteurs=Q[:2])
FIGURES["ex5_q4"] = tikz(horloge(None, 0, 0, 0, 1.3, secteurs=Q[:2]) + t(1.8, 0, "=", "big,text=otMuted")
                         + horloge(None, 0, 3.6, 0, 1.3, secteurs=[(0, 30, VERT)])
                         + t(0, -1.6, "2 quarts", "moy,text=otNavy", "north") + t(3.6, -1.6, "1 demie", "moy,text=otGreenDark", "north"))
FIGURES["ex5_q5"] = H(None, 0, ["15 + 15 + 15", "= 45 minutes"], secteurs=Q[:3])

# ====================================================================== 5169 : dessiner 20 h 30
FIGURES["en6"] = H(None, 0, ["dessine 20 h 30"], col="otNavy", icone="lune")
FIGURES["ex6_q1"] = plus12("20 h", "8 h", op="− 12", sous="le soir")
FIGURES["ex6_q2"] = H(8, 30, ["grande sur 6"], petite=False)
FIGURES["ex6_q3"] = H(8, 30, ["petite au milieu", "de 8 et 9"], surligne=(8, 9))
FIGURES["ex6_q4"] = H(8, 30, ["8 h et demie", "du soir"], icone="lune")
FIGURES["ex6_q5"] = tikz(horloge(8, 30, 0, 0, 1.5, vert=True) + lune(1.95, 1.35, 0.3) + ecran(4.3, 0, "20:30")
                         + coche(4.3, -1.05, 0.9))

# ====================================================================== 5170 : 10 h 45
FIGURES["en7"] = H(10, 45, ["10 h 45 le matin"], col="otNavy", icone="soleil")
FIGURES["ex7_q1"] = H(11, 0, ["11 h"], vert=True)
FIGURES["ex7_q2"] = tikz(horloge(10, 45, 0, 0, R) + fleche_arc(0, 0, R, 45, 60, texte="15 min")
                         + lignes(0, -R - 0.3, ["il manque 15 minutes"]))
FIGURES["ex7_q3"] = H(None, 0, ["15 minutes :", "un quart d’heure"], secteurs=[(45, 60, VERT)])
FIGURES["ex7_q4"] = H(10, 45, ["10 h 45 =", "11 h moins le quart"], secteurs=[(45, 60, VERT)])
FIGURES["ex7_q5"] = H(10, 45, ["grande sur 9"], petite=False)

# ====================================================================== 5171 : Noé laisse la petite sur 7 à 7 h 30
f8 = horloge(7, 30, 0, 0, R, petite=False) + aiguille(0, 0, ang_h(7), R * 0.37, "colC", 3.4) + "\\fill[otInk] (0,0) circle (0.075);\n"
FIGURES["en8"] = tikz(f8 + t(0, -R - 0.3, "l’horloge de Noé", "moy,text=otNavy", "north"))
FIGURES["ex8_q1"] = H(None, 0, ["30 minutes :", "une demi-heure"], secteurs=[(0, 30, VERT)])
FIGURES["ex8_q2"] = deux(7, 0, 7, 30, "7 h", "7 h 30", kw2={"surligne": (7, 8)}, sous="la petite avance aussi")
FIGURES["ex8_q3"] = H(7, 30, ["au milieu", "de 7 et 8"], surligne=(7, 8))
FIGURES["ex8_q4"] = H(7, 30, ["grande sur 6"], petite=False)
f8b = horloge(7, 30, 0, 0, 1.3, petite=False) + aiguille(0, 0, ang_h(7), 1.3 * 0.37, "colC", 3.4) + "\\fill[otInk] (0,0) circle (0.075);\n"
FIGURES["ex8_q5"] = tikz(f8b + horloge(7, 30, 3.6, 0, 1.3, vert=True, surligne=(7, 8)) + croix(0, 1.75, 0.8) + coche(3.6, 1.75, 0.8)
                         + t(0, -1.6, "Noé", "moy,text=red!70!black", "north") + t(3.6, -1.6, "corrigé", "moy,text=otGreenDark", "north"))

# ====================================================================== 5172 : le film à 18 h 15
FIGURES["en9"] = tikz(t(0, 1.05, "début du film", "moy,text=otNavy", "south") + ecran(0, 0.3, "18:15", w=2.8, h=1.1) + lune(1.9, 0.5, 0.3))
FIGURES["ex9_q1"] = plus12("18 h", "6 h", op="− 12", sous="le soir")
FIGURES["ex9_q2"] = H(None, 0, ["15 minutes :", "un quart d’heure"], secteurs=[(0, 15, VERT)])
FIGURES["ex9_q3"] = H(6, 15, ["6 h et quart", "du soir"], icone="lune")
FIGURES["ex9_q4"] = H(6, 15, ["grande sur 3"], petite=False)
FIGURES["ex9_q5"] = H(6, 15, ["un peu après 6"], surligne=(6, 7))

# ====================================================================== 6436 : le spectacle à 21 h 45
FIGURES["en10"] = tikz(horloge(None, 0, 0, 0, 1.5) + lune(1.95, 1.35, 0.3) + ecran(4.3, 0, "21:45"))
FIGURES["ex10_q1"] = plus12("21 h", "9 h", op="− 12", sous="le soir")
FIGURES["ex10_q2"] = H(9, 45, ["grande sur 9"], petite=False)
FIGURES["ex10_q3"] = H(9, 45, ["entre 9 et 10,", "plus près du 10"], surligne=(9, 10))
FIGURES["ex10_q4"] = tikz(horloge(9, 45, 0, 0, R) + fleche_arc(0, 0, R, 45, 60, texte="15 min") + lune(R + 0.55, -R + 0.2)
                          + lignes(0, -R - 0.3, ["10 h moins le quart", "du soir"]))
FIGURES["ex10_q5"] = tikz(t(0, 1.05, "affichage", "moy,text=otNavy", "south") + ecran(0, 0.3, "21:45", w=2.8, h=1.1)
                          + t(0, -0.45, "21 h 45", "moy,text=otGreenDark", "north"))
