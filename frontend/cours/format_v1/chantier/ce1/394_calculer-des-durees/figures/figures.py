# -*- coding: utf-8 -*-
"""Figures « album » de la notion 394 « Calculer des durées » (CE1), refonte du 23/11.
Frise du temps (flèche vers la droite) : horaires sous les traits, bonds au-dessus (on avance, en bleu) ou en dessous
(on recule, en rouge), résultat en vert ; barres de minutes (1 h = 60 min) ; cadrans colorés pour les quarts d’heure.
Petite aiguille ORANGE (heures), grande BLEUE (minutes), comme au chapitre 393."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
VERT = "otGreenDark"
Q = [(0, 15, "colD"), (15, 30, "colG"), (30, 45, "colD"), (45, 60, "colG")]


def hm(v):
    h, m = divmod(v, 60)
    return f"{h} h" if m == 0 else f"{h} h {m:02d}"


def lignes(x, y, textes, st="moy,text=otGreenDark", pas=0.62):
    return "".join(t(x, y - k * pas, tx, st, "north") for k, tx in enumerate(textes))


def frise(pts, sauts=(), k=0.1, vertes=(), caches=(), noms=None, mini=2.1, textes=(), col_txt=VERT):
    """pts : instants en minutes depuis minuit ; sauts : (de, à, texte, couleur) — au-dessus si on avance, dessous si on recule.
    noms : {instant: mot} écrit sous l’horaire (début, fin) ; textes : lignes de légende sous la frise."""
    vs = sorted(set(pts))
    pos, xp = {}, None
    for v in vs:
        x = (v - vs[0]) * k
        if xp is not None and x - xp < mini:
            x = xp + mini
        pos[v] = x
        xp = x
    L = pos[vs[-1]]
    o = f"\\draw[otInk!80,line width=1.1pt,-{{Stealth[length=2.6mm]}}] (-0.6,0) -- ({L + 0.8:.3f},0);\n"
    for v in vs:
        x = pos[v]
        o += f"\\draw[otInk!80,line width=1.1pt] ({x:.3f},-0.13) -- ({x:.3f},0.13);\n"
        if v in caches:
            o += carte(x, -0.58, "?", 1.0, 0.55, "otMuted", "a,text=otMuted", fond=4, tirets=True)
        elif v in vertes:
            o += carte(x, -0.58, hm(v), 0.45 + 0.2 * len(hm(v)), 0.58, VERT, "a,text=otGreenDark", fond=12, epais=1.2)
        else:
            o += t(x, -0.27, hm(v), "a", "north")
        if noms and v in noms:
            o += t(x, -1.0, noms[v], "petit,text=otMuted", "north")
    bas = -1.45 if noms else -1.05
    for de, a_, txt, col in sauts:
        x1, x2 = pos[de], pos[a_]
        h = min(0.9, 0.3 + 0.12 * abs(x2 - x1))
        if a_ > de:
            o += f"\\draw[fl,draw={col}] ({x1:.3f},0.2) .. controls ({x1:.3f},{0.2 + h:.3f}) and ({x2:.3f},{0.2 + h:.3f}) .. ({x2:.3f},0.2);\n"
            o += t((x1 + x2) / 2, 0.2 + 0.75 * h + 0.1, txt, f"a,text={col}", "south")
        else:
            o += f"\\draw[fl,draw={col}] ({x1:.3f},{bas:.3f}) .. controls ({x1:.3f},{bas - h:.3f}) and ({x2:.3f},{bas - h:.3f}) .. ({x2:.3f},{bas:.3f});\n"
            o += t((x1 + x2) / 2, bas - 0.75 * h - 0.1, txt, f"a,text={col}", "north")
            bas = bas - h - 0.55
    if textes:
        o += lignes(L / 2, bas - 0.1, list(textes), f"moy,text={col_txt}")
    return tikz(o)


def deux(h1, m1, h2, m2, t1, t2, r=1.3, ecart=3.7, kw1=None, kw2=None, haut=None):
    o = horloge(h1, m1, 0, 0, r, **(kw1 or {})) + horloge(h2, m2, ecart, 0, r, **(kw2 or {}))
    o += lignes(0, -r - 0.3, t1, "moy,text=otNavy") + lignes(ecart, -r - 0.3, t2, "moy,text=otNavy")
    if haut:
        o += t(0, r + 0.2, haut[0], "moy,text=otNavy", "south") + t(ecart, r + 0.2, haut[1], "moy,text=otNavy", "south")
    return tikz(o)


def cadran(secteurs, textes, col=VERT, r=1.5):
    return tikz(horloge(None, 0, 0, 0, r, secteurs=secteurs) + lignes(0, -r - 0.3, textes, f"moy,text={col}"))


def barres(tout, parts, textes=(), vert=None, cache=None, noms=None, w=6.4):
    o = schema_barres(tout, parts, noms, cache=cache, vert=vert, tout_nom="min", w=w)
    y = -2.0 - (0.45 if noms else 0)
    return tikz(o + lignes(w / 2, y, list(textes)))


def fleche_cartes(a, b, op="", st="moy"):
    o = carte(1.35, 0, a, 2.7, 1.0, "otNavy", f"{st},text=otNavy", 8)
    o += f"\\draw[fl] (2.85,0) -- (4.15,0);\n" + (t(3.5, 0.12, op, "a,text=otNavy", "south") if op else "")
    o += carte(5.95, 0, b, 3.6, 1.0, VERT, f"{st},text=otGreenDark", 12, epais=1.3)
    return tikz(o)


def H_(h, m):
    return 60 * h + m


# ====================================================================== cours (exemples : 13 h 45 → 14 h 20, 11 h 10 + 20 min, fin 19 h, 1 h 20 min, 70 min)
FIGURES["c_instant"] = tikz(horloge(8, 0, 0, 0, 1.3) + t(0, -1.6, "un horaire :", "a,text=otNavy", "north") + t(0, -2.15, "8 h", "moy,text=otNavy", "north")
                            + horloge(None, 0, 3.8, 0, 1.3, secteurs=[(0, 20, VERT)]) + t(3.8, -1.6, "une durée :", "a,text=otGreenDark", "north")
                            + t(3.8, -2.15, "20 min", "moy,text=otGreenDark", "north"))
FIGURES["c_heure"] = barres(60, [15, 15, 15, 15], ["1 h = 60 min"], noms=["1 quart"] * 4)
FIGURES["c_quarts"] = tikz("".join(horloge(None, 0, k * 3.5, 0, 1.1, secteurs=[(0, m, "colD")]) + t(k * 3.5, -1.35, f"{m} min", "moy,text=otNavy", "north")
                                   + t(k * 3.5, -1.95, mot, "petit,text=otNavy", "north")
                                   for k, (m, mot) in enumerate([(15, "un quart d’heure"), (30, "une demi-heure"), (45, "trois quarts")])))
FIGURES["c_frise"] = frise([H_(13, 45), H_(14, 0), H_(14, 20)], [(H_(13, 45), H_(14, 0), "15 min", "otNavy"), (H_(14, 0), H_(14, 20), "20 min", "otNavy")],
                           k=0.12, noms={H_(13, 45): "début", H_(14, 20): "fin"})
FIGURES["c_total"] = frise([H_(13, 45), H_(14, 0), H_(14, 20)], [(H_(13, 45), H_(14, 0), "15 min", "otNavy"), (H_(14, 0), H_(14, 20), "20 min", "otNavy")],
                           k=0.12, textes=["15 + 20 = 35 min"])
FIGURES["c_fin"] = frise([H_(11, 10), H_(11, 30)], [(H_(11, 10), H_(11, 30), "+ 20 min", "otNavy")], k=0.12, vertes=(H_(11, 30),),
                         noms={H_(11, 10): "début", H_(11, 30): "fin"}, mini=2.6)
FIGURES["c_debut"] = frise([H_(18, 0), H_(19, 0)], [(H_(19, 0), H_(18, 0), "− 1 h", "red!70!black")], k=0.06, vertes=(H_(18, 0),),
                           noms={H_(18, 0): "début", H_(19, 0): "fin"}, mini=3.4)
FIGURES["c_convertir"] = barres(80, [60, 20], ["1 h 20 min = 80 min"], noms=["1 h", "20 min"])
FIGURES["c_comparer"] = tikz(comparer_barres(70, 60, "70 min", "1 h", vert_ecart=True) + lignes(3.2, -2.0, ["70 min dure plus que 1 h"]))
FIGURES["c_piege"] = tikz(faux_vrai("100 min", "60 min", w=3.7, ecart=0.8, legende_f="pas 100 minutes", legende_v="1 h = 60 min"))

# ====================================================================== 5173 : 9 h 30 → 10 h 15
A1, B1, C1 = H_(9, 30), H_(10, 0), H_(10, 15)
FIGURES["en1"] = deux(9, 30, 10, 15, ["début"], ["fin"])
FIGURES["ex1_q1"] = frise([A1, B1, C1], vertes=(B1,), k=0.12, textes=["une heure entière : 10 h"])
FIGURES["ex1_q2"] = frise([A1, B1, C1], [(A1, B1, "30 min", VERT)], k=0.12)
FIGURES["ex1_q3"] = frise([A1, B1, C1], [(A1, B1, "30 min", "otNavy"), (B1, C1, "15 min", VERT)], k=0.12)
FIGURES["ex1_q4"] = frise([A1, B1, C1], [(A1, B1, "30 min", "otNavy"), (B1, C1, "15 min", "otNavy")], k=0.12, textes=["30 + 15 = 45 min"])
FIGURES["ex1_q5"] = frise([A1, C1], [(A1, C1, "+ 45 min", "otNavy")], k=0.12, vertes=(C1,), textes=["on retrouve 10 h 15"])

# ====================================================================== 5174 : des heures en minutes
FIGURES["en2"] = tikz(carte(1.0, 0, "1 h", 2.0, 0.95, "otNavy", "moy,text=otNavy", 8) + carte(3.3, 0, "2 h", 2.0, 0.95, "otNavy", "moy,text=otNavy", 8)
                      + carte(6.4, 0, "1 h 30 min", 3.6, 0.95, "otNavy", "moy,text=otNavy", 8) + t(3.6, -0.75, "en minutes ?", "moy,text=otMuted", "north"))
FIGURES["ex2_q1"] = barres(60, [15, 15, 15, 15], ["1 h = 60 min"], noms=["1 quart"] * 4)
FIGURES["ex2_q2"] = barres(120, [60, 60], ["60 + 60 = 120 min"], noms=["1 h", "1 h"])
FIGURES["ex2_q3"] = barres(90, [60, 30], ["60 + 30 = 90 min"], noms=["1 h", "une demi-heure"])
FIGURES["ex2_q4"] = fleche_cartes("90 min", "1 h 30 min")
FIGURES["ex2_q5"] = tikz(faux_vrai("130 min", "90 min", w=3.7, ecart=0.8, legende_f="1 h n’est pas 100 min", legende_v="60 + 30"))

# ====================================================================== 5175 : 2 h ou 130 min
FIGURES["en3"] = tikz(carte(1.2, 0, "2 h", 2.4, 1.0, "otNavy", "moy,text=otNavy", 8) + t(3.1, 0, "?", "big,text=otMuted")
                      + carte(5.0, 0, "130 min", 2.6, 1.0, "otNavy", "moy,text=otNavy", 8))
FIGURES["ex3_q1"] = tikz(carte(1.2, 0, "2 h", 2.4, 1.0, "otNavy", "moy,text=otNavy", 8) + t(3.1, 0, "≠", "big,text=red!70!black")
                         + carte(5.0, 0, "130 min", 2.6, 1.0, "otNavy", "moy,text=otNavy", 8)
                         + t(3.1, -0.8, "pas la même unité", "moy,text=red!70!black", "north"))
FIGURES["ex3_q2"] = barres(120, [60, 60], ["2 h = 120 min"], noms=["1 h", "1 h"])
FIGURES["ex3_q3"] = tikz(comparer_barres(130, 120, "130 min", "2 h") + lignes(3.2, -2.0, ["130 min est plus long"]))
FIGURES["ex3_q4"] = tikz(comparer_barres(130, 120, "130 min", "2 h", vert_ecart=True) + lignes(3.2, -2.0, ["130 − 120 = 10 min"]))
FIGURES["ex3_q5"] = barres(130, [120, 10], ["130 min = 2 h 10 min"], noms=["2 h", "10 min"])

# ====================================================================== 5176 : 15 h 45 → 16 h 15
A4, B4, C4 = H_(15, 45), H_(16, 0), H_(16, 15)
FIGURES["en4"] = deux(3, 45, 4, 15, ["début", "15 h 45"], ["fin", "16 h 15"])
FIGURES["ex4_q1"] = frise([A4, B4, C4], vertes=(B4,), k=0.12, textes=["l’heure ronde : 16 h"])
FIGURES["ex4_q2"] = frise([A4, B4, C4], [(A4, B4, "15 min", VERT)], k=0.12)
FIGURES["ex4_q3"] = frise([A4, B4, C4], [(A4, B4, "15 min", "otNavy"), (B4, C4, "15 min", VERT)], k=0.12)
FIGURES["ex4_q4"] = frise([A4, B4, C4], [(A4, B4, "15 min", "otNavy"), (B4, C4, "15 min", "otNavy")], k=0.12, textes=["15 + 15 = 30 min"])
FIGURES["ex4_q5"] = cadran([(0, 30, VERT)], ["30 min :", "une demi-heure"])

# ====================================================================== 5177 : deux jeux successifs
FIGURES["en5"] = tikz(horloge(None, 0, 0, 0, 1.3, secteurs=[(0, 15, "colD")]) + t(0, -1.6, "jeu 1 :", "a,text=otNavy", "north")
                      + t(0, -2.15, "un quart d’heure", "a,text=otNavy", "north")
                      + horloge(None, 0, 4.4, 0, 1.3, secteurs=[(0, 30, "colG")]) + t(4.4, -1.6, "jeu 2 :", "a,text=colG", "north")
                      + t(4.4, -2.15, "une demi-heure", "a,text=colG", "north"))
FIGURES["ex5_q1"] = cadran([(0, 15, VERT)], ["jeu 1 : 15 min"])
FIGURES["ex5_q2"] = cadran([(0, 30, VERT)], ["jeu 2 : 30 min"])
FIGURES["ex5_q3"] = cadran([(0, 15, "colD"), (15, 45, "colG")], ["15 + 30 = 45 min"])
FIGURES["ex5_q4"] = cadran(Q[:3], ["3 quarts d’heure"])
FIGURES["ex5_q5"] = cadran([(0, 45, "colD"), (45, 60, VERT)], ["il manque 15 min"])

# ====================================================================== 5178 : 10 h 30 + une demi-heure
A6, B6 = H_(10, 30), H_(11, 0)
FIGURES["en6"] = tikz(horloge(10, 30, 0, 0, 1.4) + t(0, -1.7, "début", "moy,text=otNavy", "north")
                      + carte(4.6, 0, "dure 30 min", 4.0, 1.0, "otNavy", "moy,text=otNavy", 8))
FIGURES["ex6_q1"] = cadran([(0, 30, VERT)], ["une demi-heure", "= 30 min"])
FIGURES["ex6_q2"] = frise([A6, B6], vertes=(B6,), k=0.12, mini=3.0, textes=["après 10 h 30 : 11 h"])
FIGURES["ex6_q3"] = frise([A6, B6], [(A6, B6, "30 min", VERT)], k=0.12, mini=3.0)
FIGURES["ex6_q4"] = tikz(horloge(11, 0, 0, 0, 1.5, vert=True) + lignes(0, -1.8, ["fin : 11 h"]))
FIGURES["ex6_q5"] = frise([A6, H_(10, 45)], [(A6, H_(10, 45), "15 min", "red!70!black")], k=0.12, mini=2.6,
                         textes=["seulement un quart d’heure"], col_txt="red!70!black")

# ====================================================================== 5179 : lire puis dessiner
A7, B7, C7 = H_(14, 15), H_(15, 0), H_(15, 30)
FIGURES["en7"] = frise([A7, B7, C7], [(A7, B7, "lecture", "otNavy"), (B7, C7, "dessin 30 min", "colG")], k=0.08, caches=(C7,))
FIGURES["ex7_q1"] = frise([A7, B7], [(A7, B7, "45 min", VERT)], k=0.08, mini=3.0)
FIGURES["ex7_q2"] = cadran([(0, 30, VERT)], ["dessin : 30 min"])
FIGURES["ex7_q3"] = barres(75, [45, 30], ["45 + 30 = 75 min"], noms=["lecture", "dessin"])
FIGURES["ex7_q4"] = barres(75, [60, 15], ["75 min = 1 h 15 min"], noms=["1 h", "15 min"])
FIGURES["ex7_q5"] = frise([A7, B7, C7], [(A7, B7, "45 min", "otNavy"), (B7, C7, "30 min", "otNavy")], k=0.08, vertes=(C7,))

# ====================================================================== 5180 : le début du film
A8, B8 = H_(16, 30), H_(17, 30)
NOMS8 = {A8: "début", B8: "fin"}
FIGURES["en8"] = frise([A8, B8], [(A8, B8, "film : 1 h", "otNavy")], k=0.06, caches=(A8,), noms=NOMS8, mini=3.4)
FIGURES["ex8_q1"] = frise([A8, B8], k=0.06, caches=(A8,), vertes=(B8,), noms=NOMS8, mini=3.4, textes=["je connais la fin"])
FIGURES["ex8_q2"] = frise([A8, B8], [(B8, A8, "je recule de 1 h", "red!70!black")], k=0.06, caches=(A8,), noms=NOMS8, mini=3.4)
FIGURES["ex8_q3"] = frise([A8, B8], [(B8, A8, "− 1 h", "red!70!black")], k=0.06, vertes=(A8,), noms=NOMS8, mini=3.4)
FIGURES["ex8_q4"] = frise([A8, B8], [(A8, B8, "+ 1 h", VERT)], k=0.06, vertes=(B8,), noms=NOMS8, mini=3.4, textes=["on retrouve 17 h 30"])
FIGURES["ex8_q5"] = tikz(faux_vrai("18 h 30", "16 h 30", w=3.0, legende_f="après la fin", legende_v="avant la fin")
                         .replace("bigR", "moy,text=red!70!black").replace("bigV", "moy,text=otGreenDark"))

# ====================================================================== 5181 : soixante minutes dans une heure
A9, B9, C9 = H_(8, 30), H_(9, 0), H_(9, 15)
FIGURES["en9"] = tikz(bulle(3.3, 1.0, "915 − 830 = 85 min", w=5.4, h=1.0) + t(0.1, -0.2, "Noé", "aG", "north"))
FIGURES["ex9_q1"] = tikz(faux_vrai("1 h = 100 min", "1 h = 60 min", w=3.7, ecart=0.8, legende_f="faux", legende_v="vrai")
                         .replace("bigR", "a,text=red!70!black").replace("bigV", "a,text=otGreenDark"))
FIGURES["ex9_q2"] = frise([A9, B9, C9], [(A9, B9, "30 min", VERT)], k=0.12)
FIGURES["ex9_q3"] = frise([A9, B9, C9], [(A9, B9, "30 min", "otNavy"), (B9, C9, "15 min", VERT)], k=0.12)
FIGURES["ex9_q4"] = frise([A9, B9, C9], [(A9, B9, "30 min", "otNavy"), (B9, C9, "15 min", "otNavy")], k=0.12, textes=["30 + 15 = 45 min"])
FIGURES["ex9_q5"] = frise([A9, B9, C9], [(A9, B9, "30 min", VERT), (B9, C9, "15 min", VERT)], k=0.12, textes=["deux bonds : 45 min"])

# ====================================================================== 6449 : l’atelier de l’après-midi
A10, B10, C10 = H_(15, 45), H_(16, 0), H_(16, 30)
FIGURES["en10"] = frise([A10, C10], k=0.12, noms={A10: "début", C10: "fin"}, mini=4.0, textes=["durée ?"], col_txt="otMuted")
FIGURES["ex10_q1"] = frise([A10, B10, C10], [(A10, B10, "15 min", VERT)], k=0.12)
FIGURES["ex10_q2"] = frise([A10, B10, C10], [(A10, B10, "15 min", "otNavy"), (B10, C10, "30 min", VERT)], k=0.12)
FIGURES["ex10_q3"] = frise([A10, B10, C10], [(A10, B10, "15 min", "otNavy"), (B10, C10, "30 min", "otNavy")], k=0.12, textes=["15 + 30 = 45 min"])
FIGURES["ex10_q4"] = tikz(comparer_barres(45, 30, "45 min", "30 min", vert_ecart=True) + lignes(3.2, -2.0, ["15 min de plus"]))
FIGURES["ex10_q5"] = frise([A10, C10], [(C10, A10, "− 45 min", "red!70!black")], k=0.12, vertes=(A10,), mini=4.0)
