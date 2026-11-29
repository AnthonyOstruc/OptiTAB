# -*- coding: utf-8 -*-
"""Figures « album » de la notion 372 « Comparer et placer jusqu’à 1 000 » (CE1), refonte du 23/11.
Lignes graduées calculées (pas, intervalles), comparaisons avec les signes < > =."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def ordre(nombres, signe="<", x=0.0, y=0.0, w=1.55, h=1.0, vert=()):
    """Cartes rangées, séparées par un signe."""
    o = ""
    for k, n in enumerate(nombres):
        cx = x + k * (w + 0.5) + w / 2
        pol = "moy" if len(nombres) <= 4 else "a"
        if k in vert:
            o += carte(cx, y, n, w, h, "otGreenDark", pol + ",text=otGreenDark", 12, epais=1.3)
        else:
            o += carte(cx, y, n, w, h, "otNavy", pol + ",text=otNavy", 7)
        if k < len(nombres) - 1:
            o += t(cx + w / 2 + 0.25, y, f"${signe}$", "moy,text=colC!80!black")
    return o


def colore(n, rang_vif):
    """Nombre de trois chiffres ; seul le chiffre du rang indiqué est en couleur (les autres en gris)."""
    s = str(n)
    out = ""
    for k, ch in enumerate(s):
        r = "CDU"[k]
        out += f"\\textcolor{{{COUL[r]}{'!80!black' if r == 'C' else ''}}}{{{ch}}}" if r == rang_vif else f"\\textcolor{{otMuted}}{{{ch}}}"
    return out


def compare_rang(a, signe, b, rang, legende):
    o = carte(1.2, 0, colore(a, rang), 2.4, 1.2, "otNavy", "big", 6) + carte(4.8, 0, colore(b, rang), 2.4, 1.2, "otNavy", "big", 6)
    o += t(3.0, 0, f"${signe}$", "big,text=colC!80!black")
    return tikz(o + t(3.0, -0.85, legende, "a" + rang, "north"))


# ====================================================================== cours
FIGURES["c_centaines"] = compare_rang(528, "<", 613, "C", "5 centaines < 6 centaines")
FIGURES["c_dizaines"] = compare_rang(347, "<", 374, "D", "centaines égales ; 4 dizaines < 7 dizaines")
FIGURES["c_longueur"] = tikz(compare("95", "<", "102") + t(2.6, -0.85, "2 chiffres < 3 chiffres", "aG", "north"))
FIGURES["c_signes"] = tikz(compare("285", "<", "290") + compare("640", ">", "604", 0, -1.6) + compare("300", "=", "300", 0, -3.2))
FIGURES["c_croissant"] = tikz(ordre(["129", "192", "219", "291"]) + t(0, -0.8, "du plus petit au plus grand", "aG", "north west"))
FIGURES["c_decroissant"] = tikz(ordre(["291", "219", "192", "129"], ">") + t(0, -0.8, "du plus grand au plus petit", "aG", "north west"))
FIGURES["c_encadrer"] = tikz(ligne(350, 360, 1, unite=0.6, etiquettes=[350, 355, 360], points={356: "356"})
                             + t(3.0, -1.0, "350 < 356 < 360", "big", "north"))
FIGURES["c_intercaler"] = tikz(bande(["497", "498", "499", "500", "501", "502"], 0, 0, w=1.35, ecart=0.1, trouves=(1, 2, 3, 4), police="a")
                               + t(0, -0.85, "les nombres entre 497 et 502", "aG", "north west"))
FIGURES["c_ligne"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 200, 400, 600, 800, 1000], points={300: "A"}))
FIGURES["c_pas"] = tikz(ligne(200, 260, 10, unite=1.0, etiquettes=[200, 210], sauts=[(200, 210, "+10"), (210, 220, "+10")])
                        + t(0, -1.0, "deux traits voisins : 210 − 200 = 10", "aN", "north west"))


# ====================================================================== exercice 1 : de 400 à 500, pas 10
L1 = dict(unite=0.62, etiquettes=[400, 500])
FIGURES["en1"] = tikz(ligne(400, 500, 10, points={420: "A", 450: "B", 480: "C"}, **L1))
FIGURES["ex1_q1"] = tikz(ligne(400, 500, 10, unite=0.62, etiquettes=[400, 500], trouves=[420, 450, 480], points={420: "A", 450: "B", 480: "C"}))
FIGURES["ex1_q2"] = tikz(ligne(400, 500, 10, sauts=[(400 + 10 * k, 410 + 10 * k, str(k + 1)) for k in range(10)], **L1)
                         + t(3.1, -1.0, "10 intervalles", "aN", "north"))
FIGURES["ex1_q3"] = tikz(ligne(420, 460, 10, unite=1.2, etiquettes=[420, 430, 450, 460], trouves=[440], sauts=[(440, 450, "+10")]))
FIGURES["ex1_q4"] = tikz(ligne(460, 500, 10, unite=1.2, etiquettes=[460, 470, 480, 490], trouves=[500], sauts=[(480, 490, "+10"), (490, 500, "+10")]))
FIGURES["ex1_q5"] = tikz(ordre(["480", "450", "420"], ">"))


# ====================================================================== exercice 2 : comparer les bons rangs
FIGURES["en2"] = tikz(compare("306", "?", "360") + compare("721", "?", "719", 0, -1.6) + compare("500", "?", "500", 0, -3.2))
FIGURES["ex2_q1"] = tikz(compare("306", "<", "360") + compare("721", ">", "719", 0, -1.6) + compare("500", "=", "500", 0, -3.2))
FIGURES["ex2_q2"] = tikz(ordre(["306", "360", "500", "719", "721"], vert=(0,), w=1.38) + t(0, -0.8, "le plus petit : 306", "aV", "north west"))
FIGURES["ex2_q3"] = tikz(ordre(["306", "360", "500"]))
FIGURES["ex2_q4"] = tikz(ligne(710, 720, 1, unite=0.6, etiquettes=[710, 715, 720], points={719: "719"}) + t(3.0, -1.0, "710 < 719 < 720", "big", "north"))
FIGURES["ex2_q5"] = tikz(compare("720", "<", "721") + t(2.6, -0.85, "après 719 vient 720", "aG", "north"))


# ====================================================================== exercice 3 : cinq étiquettes
def cartes3(nombres):
    o = ""
    for k, n in enumerate(nombres):
        o += carte(0.8 + k * 1.75, 0, n, 1.55, 1.0, "otNavy", "moy,text=otNavy", 7)
    return tikz(o)


FIGURES["en3"] = cartes3(["423", "342", "432", "324", "400"])
FIGURES["ex3_q1"] = tikz(ordre(["324", "342", "400", "423", "432"], w=1.38))
FIGURES["ex3_q2"] = tikz(ordre(["324", "342", "400", "423", "432"], w=1.38, vert=(4,)) + t(0, -0.8, "le plus grand : 432", "aV", "north west"))
FIGURES["ex3_q3"] = tikz(ordre(["324", "342", "400", "423", "432"], w=1.38, vert=(2,)) + t(0, -0.8, "juste avant 423 : 400", "aV", "north west"))
FIGURES["ex3_q4"] = tikz(ligne(300, 400, 10, unite=0.62, etiquettes=[300, 340, 400], points={342: "342"}) + t(3.1, -1.0, "300 < 342 < 400", "big", "north"))
FIGURES["ex3_q5"] = tikz(ordre(["342", "400", "423", "430", "432"], w=1.38, vert=(3,)))


# ====================================================================== exercice 4 : autour de 568
FIGURES["en4"] = tikz(carte(1.3, 0, "568", 2.6, 1.2, "otNavy", "big,text=otNavy", 7))
FIGURES["ex4_q1"] = tikz(ligne(500, 600, 10, unite=0.62, etiquettes=[500, 550, 600], points={568: "568"}) + t(3.1, -1.0, "500 < 568 < 600", "big", "north"))
FIGURES["ex4_q2"] = tikz(ligne(560, 570, 1, unite=0.6, etiquettes=[560, 565, 570], points={568: "568"}) + t(3.0, -1.0, "560 < 568 < 570", "big", "north"))
FIGURES["ex4_q3"] = tikz(ligne(560, 570, 1, unite=0.6, etiquettes=[560, 570], sauts=[(560, 568, "8")], pastilles={568: "colC"}))
FIGURES["ex4_q4"] = tikz(ligne(560, 570, 1, unite=0.6, etiquettes=[560, 570], sauts=[(568, 570, "2")], pastilles={568: "colC"}))
FIGURES["ex4_q5"] = tikz(ligne(560, 570, 1, unite=0.6, etiquettes=[560, 570], sauts=[(560, 568, "8"), (568, 570, "2")], pastilles={568: "colC"})
                         + t(3.0, -1.0, "568 est plus près de 570", "aV", "north"))


# ====================================================================== exercice 5 : entre 799 et 802
FIGURES["en5"] = tikz(ligne(798, 803, 1, unite=1.1, etiquettes=[799, 802], inconnues=[800, 801]))
FIGURES["ex5_q1"] = tikz(ligne(798, 803, 1, unite=1.1, etiquettes=[799, 802], trouves=[800, 801]))
FIGURES["ex5_q2"] = tikz(ordre(["800", "801"]) + t(0, -0.8, "le plus petit : 800 ; le plus grand : 801", "aV", "north west"))
FIGURES["ex5_q3"] = tikz(ligne(798, 803, 1, unite=1.1, etiquettes=[799, 802], trouves=[800, 801], sauts=[(799, 800, "1"), (800, 801, "2")]))
FIGURES["ex5_q4"] = tikz(ligne(800, 810, 1, unite=0.6, etiquettes=[800, 805, 810], points={801: "801"}) + t(3.0, -1.0, "800 < 801 < 810", "big", "north"))


# ====================================================================== exercice 6 : de 100 en 100
L6 = dict(unite=0.62, etiquettes=[0, 1000])
FIGURES["en6"] = tikz(ligne(0, 1000, 100, points={600: "A"}, **L6))
FIGURES["ex6_q1"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 1000], trouves=[600], points={600: "A"}))
FIGURES["ex6_q2"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 1000], trouves=[500], points={600: "A"}))
FIGURES["ex6_q3"] = tikz(ligne(500, 1000, 100, unite=1.3, etiquettes=[500, 600, 1000], trouves=[800], pastilles={600: "colC"},
                               sauts=[(600, 700, "+100"), (700, 800, "+100")]) + t(1.3, -1.05, "A", "aC", "north"))
FIGURES["ex6_q4"] = tikz(ligne(500, 1000, 100, unite=1.3, etiquettes=[500, 600, 1000], pastilles={600: "colC"},
                               sauts=[(600 + 100 * k, 700 + 100 * k, str(k + 1)) for k in range(4)]) + t(1.3, -1.05, "A", "aC", "north"))
FIGURES["ex6_q5"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 1000], points={600: "A", 400: "B"})
                         + t(3.1, -1.0, "B est à gauche de A : 400 < 600", "aN", "north"))


# ====================================================================== exercice 7 : deux écoles
FIGURES["en7"] = tikz(carte(1.3, 0, "398", 2.6, 1.15, "otNavy", "big,text=otNavy", 7) + t(1.3, -0.8, "école 1", "aG", "north")
                      + carte(4.4, 0, "403", 2.6, 1.15, "otNavy", "big,text=otNavy", 7) + t(4.4, -0.8, "école 2", "aG", "north"))
FIGURES["ex7_q1"] = tikz(compare_rang(398, "<", 403, "C", "3 centaines < 4 centaines").replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""))
L7 = dict(unite=0.7, etiquettes=[398, 400, 403])
FIGURES["ex7_q2"] = tikz(ligne(396, 405, 1, pastilles={398: "colC", 403: "colC"}, **L7) + t(3.15, -1.0, "398 < 400", "big", "north"))
FIGURES["ex7_q3"] = tikz(ligne(396, 405, 1, sauts=[(398, 400, "2")], pastilles={398: "colC"}, **L7))
FIGURES["ex7_q4"] = tikz(ligne(396, 405, 1, sauts=[(400, 403, "3")], pastilles={403: "colC"}, **L7))
FIGURES["ex7_q5"] = tikz(ligne(396, 405, 1, sauts=[(398, 400, "2"), (400, 403, "3")], pastilles={398: "colC", 403: "colC"}, **L7)
                         + t(3.15, -1.0, "2 + 3 = 5", "big", "north"))


# ====================================================================== exercice 8 : pas de 1
L8 = dict(unite=1.0, etiquettes=[240, 241, 242])
FIGURES["en8"] = tikz(ligne(238, 246, 1, **L8))
FIGURES["ex8_q1"] = tikz(ligne(238, 244, 1, unite=1.0, etiquettes=[240, 241, 242], sauts=[(240, 241, "+1"), (241, 242, "+1")]))
FIGURES["ex8_q2"] = tikz(ligne(238, 246, 1, trouves=[246], sauts=[(242, 246, "+4")], **L8))
FIGURES["ex8_q3"] = tikz(ligne(238, 246, 1, trouves=[238], sauts=[(238, 242, "4")], **L8))
FIGURES["ex8_q4"] = tikz(ligne(240, 250, 1, unite=0.6, etiquettes=[240, 245, 250], points={246: "246"}) + t(3.0, -1.0, "240 < 246 < 250", "big", "north"))
FIGURES["ex8_q5"] = tikz(ligne(238, 246, 1, unite=1.0, etiquettes=[238, 246], sauts=[(238, 246, "8 intervalles")],
                               pastilles={238: "colC", 246: "colC"}))


# ====================================================================== exercice 9 : 509 et 490
FIGURES["en9"] = tikz(bulle(3.0, 1.4, "509 avant 490, car 0 < 9", w=6.0) + ordre(["509", "490"], "<", 1.3, -0.3) + croix(3.0, 0.45, 0.8))
FIGURES["ex9_q1"] = compare_rang(490, "<", 509, "C", "4 centaines < 5 centaines")
FIGURES["ex9_q2"] = tikz(ligne(500, 600, 10, unite=0.62, etiquettes=[500, 600], points={509: "509"}) + t(3.1, -1.0, "500 < 509 < 600", "big", "north"))
L9 = dict(unite=1.3, etiquettes=[480, 500, 520])
FIGURES["ex9_q3"] = tikz(ligne(480, 520, 10, points={490: "490", 509: "509"}, pastilles={500: "otGreenDark"}, **L9)
                         + t(2.6, -1.0, "490 < 500 < 509", "big", "north"))
FIGURES["ex9_q4"] = tikz(ligne(480, 520, 10, sauts=[(490, 500, "10")], pastilles={490: "colC"}, **L9))
FIGURES["ex9_q5"] = tikz(ligne(480, 520, 10, sauts=[(490, 500, "10"), (500, 509, "9")], pastilles={490: "colC", 509: "colC"}, **L9)
                         + t(2.6, -1.0, "10 + 9 = 19", "big", "north"))


# ====================================================================== exercice 10 : le compteur
L10 = dict(unite=1.0, etiquettes=[940, 960, 1000])
FIGURES["en10"] = tikz(ligne(940, 1000, 10, points={970: "A"}, **L10))
FIGURES["ex10_q1"] = tikz(ligne(940, 1000, 10, sauts=[(940, 950, "?"), (950, 960, "?")], **L10) + t(3.0, -1.0, "2 pas = 20, donc 1 pas = 10", "aN", "north"))
FIGURES["ex10_q2"] = tikz(ligne(940, 1000, 10, unite=1.0, etiquettes=[940, 1000], trouves=[970],
                                sauts=[(940, 950, "1"), (950, 960, "2"), (960, 970, "3")]))
FIGURES["ex10_q3"] = tikz(ligne(900, 1000, 10, unite=0.62, etiquettes=[900, 1000], points={970: "970"}) + t(3.1, -1.0, "900 < 970 < 1\\,000", "big", "north"))
FIGURES["ex10_q4"] = compare_rang(907, "<", 970, "D", "0 dizaine < 7 dizaines")
FIGURES["ex10_q5"] = tikz(ligne(940, 1000, 10, unite=1.0, etiquettes=[940, 960, 970, 1000], pastilles={970: "colC"}, sauts=[(970, 1000, "30")]))
