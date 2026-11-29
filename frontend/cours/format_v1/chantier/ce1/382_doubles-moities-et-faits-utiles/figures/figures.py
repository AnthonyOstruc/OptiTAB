# -*- coding: utf-8 -*-
"""Figures « album » de la notion 382 « Doubles, moitiés et faits utiles » (CE1), refonte du 23/11.
Bandes coupées en deux parts égales (double = les deux parts, moitié = une part), décompositions en morceaux faciles,
bonds de 25. La réponse est écrite en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
WB = 5.2


def B(total, part, vert="", calc=None, calc_col="otMuted"):
    o = bande_deux(total, part, None, 0, 0, WB, vert=vert)
    if calc:
        st = "a" if "\\\\" in calc else "moy"
        o += t(WB / 2, -1.15, calc, f"{st},text={calc_col}", "north")
    return tikz(o)


def Mi(lignes, vert="parts"):
    return tikz(mini_bandes(lignes, vert=vert))


def erreur(faux_, vrai_, lf, lv):
    return tikz(faux_vrai(str(faux_), str(vrai_), legende_f=lf, legende_v=lv))


def serie_moitie(k, n, aya, q1, en):
    h = n // 2
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = q1
    FIGURES[f"ex{k}_q2"] = B(n, h, "total", f"{h} + {h} = {n}")
    FIGURES[f"ex{k}_q3"] = B(n + 2, h + 1, "parts", "2 de plus au total :\\\\1 de plus dans chaque part")
    FIGURES[f"ex{k}_q4"] = B(n - 2, h - 1, "parts", "2 de moins au total :\\\\1 de moins dans chaque part")
    FIGURES[f"ex{k}_q5"] = erreur(aya, h, f"{aya} + {aya} = {2 * aya}", f"{h} + {h} = {n}")


def serie_double(k, b, noe, q1, en):
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = q1
    FIGURES[f"ex{k}_q2"] = B(2 * b, b, "parts", f"{b} + {b} = {2 * b}")
    FIGURES[f"ex{k}_q3"] = B(2 * (b + 10), b + 10, "total", f"{b + 10} + {b + 10} = {2 * (b + 10)}")
    FIGURES[f"ex{k}_q4"] = B(2 * (b + 10), b + 10, "parts", f"{b + 10} + {b + 10} = {2 * (b + 10)}")
    FIGURES[f"ex{k}_q5"] = erreur(noe, 2 * b, "un double est\\\\toujours pair", f"{b} + {b} = {2 * b}")


def M(parts, txt, total):
    return tikz(morceaux(parts, txt, total=total))


# ====================================================================== cours (exemples : 34, 68, 840, 9, 50 — absents des exercices)
FIGURES["c_double"] = B(68, 34, "total", "34 + 34 = 68")
FIGURES["c_double_parts"] = M([(30, 60), (4, 8)], "double", "double de 34 : 68")
FIGURES["c_moitie"] = B(68, 34, "parts", "deux parts égales")
FIGURES["c_moitie_parts"] = M([(800, 400), (40, 20)], "moitié", "moitié de 840 : 420")
FIGURES["c_verifier"] = B(840, 420, "total", "420 + 420 = 840")
FIGURES["c_ronds"] = Mi([(40, 20), (80, 40), (200, 100), (400, 200)])
FIGURES["c_chaine"] = tikz(chaine(["80", "40", "20"], ["moitié", "moitié"], w=1.4, ecart=1.65))
FIGURES["c_cent"] = B(100, 50, "total", "50 + 50 = 100")
FIGURES["c_faits"] = cartes_calcul("2 × 50 = 100", "5 × 20 = 100", "10 × 10 = 100", "20 × 5 = 100", w=3.75, st="moy")
FIGURES["c_impair"] = tikz(paires(9, legendes=False) + t(1.15, -0.22, "4 paires", "aGr", "north")
                         + t(3.12, 0.17, "1 seul", "a,text=red!70!black", "west") + t(1.55, -1.0, "9 est impair : il reste 1 objet", "moy,text=red!70!black", "north"))

# ====================================================================== 1 (5066) : doubles de 12, 15, 25, 45
serie_double(1, 12, 25, Mi([(24, 12), (30, 15), (50, 25), (90, 45)], "total"), Mi([("?", 12), ("?", 15), ("?", 25), ("?", 45)], ""))
# ====================================================================== 2 (5065) : moitié de 560
serie_moitie(2, 560, 281, M([(500, 250), (60, 30)], "moitié", "moitié de 560 : 280"), B(560, "?"))
# ====================================================================== 3 (5067) : moitiés de 26, 50, 70, 90
serie_moitie(3, 26, 14, Mi([(26, 13), (50, 25), (70, 35), (90, 45)]), Mi([(26, "?"), (50, "?"), (70, "?"), (90, "?")], ""))
# ====================================================================== 4 (5068) : doubles de 150, 250, 300, 500
serie_double(4, 150, 301, Mi([(300, 150), (500, 250), (600, 300), ("1\\,000", 500)], "total"),
             Mi([("?", 150), ("?", 250), ("?", 300), ("?", 500)], ""))
# ====================================================================== 5 (5069) : moitiés de 300, 500, 600, 1 000
serie_moitie(5, 300, 151, Mi([(300, 150), (500, 250), (600, 300), ("1\\,000", 500)]),
             Mi([(300, "?"), (500, "?"), (600, "?"), ("1\\,000", "?")], ""))


# ====================================================================== 6 (5070) : de 25 en 25
def bonds25(n, num=False, eq=None):
    sauts = [(25 * k, 25 * k + 25, str(k + 1) if num else "+25") for k in range(n)]
    o = ligne(0, 25 * max(n, 1), 25, unite=1.5, sauts=sauts)
    if eq:
        a, b, r, opt = eq
        o += eq_bas(a, b, r, 25 * n / 25 * 1.5 / 2, -1.0, **opt)
    return tikz(o)


FIGURES["en6"] = cartes_calcul("2 × 25", "3 × 25", "4 × 25", w=2.6)
FIGURES["ex6_q1"] = bonds25(4)
FIGURES["ex6_q2"] = tikz(bande_deux(50, 25, None, 0, 0, WB, vert="total") + eq_bas(25, 2, 50, WB / 2, -1.15))
FIGURES["ex6_q3"] = bonds25(3, eq=(3, 25, 75, {}))
FIGURES["ex6_q4"] = bonds25(2, num=True, eq=(2, 25, 50, {"vert": "a"}))
FIGURES["ex6_q5"] = bonds25(1, eq=(1, 25, 25, {}))

# ====================================================================== 7 (5071) : deux classes de 135 cartes
serie_double(7, 135, 271, B(270, 135, "total", "135 + 135 = 270"), B("?", 135, "", "deux classes de 135 cartes", "otNavy"))
# ====================================================================== 8 (5072) : moitié de 486 perles
serie_moitie(8, 486, 244, M([(400, 200), (80, 40), (6, 3)], "moitié", "moitié de 486 : 243"), B(486, "?", "", "deux parts égales", "otNavy"))
# ====================================================================== 9 (5073) : moitié de 738
serie_moitie(9, 738, 370, M([(600, 300), (120, 60), (18, 9)], "moitié", "moitié de 738 : 369"),
             tikz(morceaux([(600, 0), (120, 0), (18, 0)], "moitié", inconnu=True)))
# ====================================================================== 10 (6425) : 470 graines pour deux jardiniers
serie_moitie(10, 470, 236, M([(400, 200), (70, 35)], "moitié", "moitié de 470 : 235"), B(470, "?", "", "deux jardiniers, parts égales", "otNavy"))
