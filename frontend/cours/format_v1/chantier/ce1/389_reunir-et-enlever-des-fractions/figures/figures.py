# -*- coding: utf-8 -*-
"""Figures « album » de la notion 389 « Réunir et enlever des fractions » (CE1), refonte du 23/11.
Une bande = le tout, partagée en n parts égales. Première fraction en violet, fraction ajoutée en bleu, parts enlevées
barrées en rouge, complément (ce qui manque pour faire le tout) en vert pâle. Le calcul est écrit dessous."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
WB, HB = 6.0, 0.85


def bande_op(n, a, b=0, enleve=0, complement=False, numeros=False, y=0.0, coul_b="colD"):
    """a parts violettes, puis b parts bleues ; les `enleve` dernières parts violettes barrées en rouge ; complément vert."""
    o = ""
    pw = WB / n
    for j in range(n):
        x0, x1 = j * pw, (j + 1) * pw
        if j < a:
            o += f"\\fill[colG!38] ({x0:.3f},{y - HB:.3f}) rectangle ({x1:.3f},{y:.3f});\n"
        elif j < a + b:
            o += f"\\fill[{coul_b}!35] ({x0:.3f},{y - HB:.3f}) rectangle ({x1:.3f},{y:.3f});\n"
        elif complement:
            o += f"\\fill[otGreenDark!18] ({x0 + 0.03:.3f},{y - HB + 0.03:.3f}) rectangle ({x1 - 0.03:.3f},{y - 0.03:.3f});\n"
    for j in range(a - enleve, a):
        x0, x1 = j * pw, (j + 1) * pw
        o += f"\\fill[white] ({x0:.3f},{y - HB:.3f}) rectangle ({x1:.3f},{y:.3f});\n"
        o += f"\\draw[red!70!black,line width=1.4pt] ({x0 + 0.08:.3f},{y - HB + 0.08:.3f}) -- ({x1 - 0.08:.3f},{y - 0.08:.3f}) ({x0 + 0.08:.3f},{y - 0.08:.3f}) -- ({x1 - 0.08:.3f},{y - HB + 0.08:.3f});\n"
    o += bande_frac(n, (), 0, y, WB, HB, numeros=numeros)
    return o


def F(k, n, col="otNavy"):
    return frac_txt(k, n, col=col)


def eq_frac(termes, ops, res, y, col_res="otGreenDark", res_un=False):
    """termes = [(k, n)], ops = ["+", "−"], res = (k, n) ou None (« ? »)."""
    txt = F(*termes[0])
    for op, tm in zip(ops, termes[1:]):
        txt += f" \\textcolor{{otMuted}}{{{op}}} " + F(*tm)
    txt += " \\textcolor{otMuted}{=} "
    if res_un:
        txt += f"\\textcolor{{{col_res}}}{{1}}"
    elif res is None:
        txt += "\\textcolor{otMuted}{?}"
    else:
        txt += F(*res, col=col_res)
    return t(WB / 2, y, txt, "moy", "north")


def T(corps, texte=None, y=-1.25, col="otNavy"):
    if texte:
        corps += t(WB / 2, y, texte, f"moy,text={col}", "north")
    return tikz(corps)


def serie(k, n, a, b, op, en=None, q3=None, deuxieme=None):
    """Série standard : a/n op b/n = r/n, complément n − r."""
    r = a + b if op == "+" else a - b
    c = n - r
    if op == "+":
        dessin = lambda **kw: bande_op(n, a, b, **kw)
        dessin_r = bande_op(n, a, b, complement=True)
    else:
        dessin = lambda **kw: bande_op(n, a, 0, enleve=b, **kw)
        dessin_r = bande_op(n, a, 0, enleve=b, complement=True)
    FIGURES[f"en{k}"] = en or tikz(dessin())
    FIGURES[f"ex{k}_q1"] = T(bande_op(n, 0, numeros=True), f"dénominateur {n} : {n} parts égales", -1.55)
    FIGURES[f"ex{k}_q2"] = T(dessin(), f"{r} part{'s' if r > 1 else ''}", col="otGreenDark")
    corps = dessin() + eq_frac([(a, n), (b, n)], [op if op == "+" else "−"], (r, n), -1.25)
    if deuxieme:
        n2, a2, b2, op2 = deuxieme
        r2 = a2 + b2 if op2 == "+" else a2 - b2
        corps += eq_frac([(a2, n2), (b2, n2)], [op2 if op2 == "+" else "−"], (r2, n2), -2.75)
    FIGURES[f"ex{k}_q3"] = q3 or tikz(corps)
    FIGURES[f"ex{k}_q4"] = T(dessin_r, f"il manque {c} part{'s' if c > 1 else ''}" if c else "il ne manque aucune part", col="otGreenDark")
    FIGURES[f"ex{k}_q5"] = tikz(dessin_r + eq_frac([(r, n), (c, n)], ["+"], None, -1.25, res_un=True))


# ====================================================================== cours (exemples en tiers et en cinquièmes)
FIGURES["c_reunir"] = T(bande_op(3, 1, 1), "un tiers et encore un tiers")
FIGURES["c_calc_add"] = tikz(bande_op(3, 1, 1) + eq_frac([(1, 3), (1, 3)], ["+"], (2, 3), -1.25))
FIGURES["c_compter"] = T(bande_op(3, 1, 1, numeros=True), "1 tiers + 1 tiers = 2 tiers", -1.55)
FIGURES["c_erreur"] = tikz(faux_vrai("{\\fontsize{18}{21}\\selectfont " + frac_txt(2, 6, col="red!70!black") + "}",
                                           "{\\fontsize{18}{21}\\selectfont " + frac_txt(2, 3, col="otGreenDark") + "}", h=1.75, legende_f="on n’ajoute pas\\\\les dénominateurs", legende_v="des tiers restent\\\\des tiers"))
FIGURES["c_enlever"] = T(bande_op(5, 4, 0, enleve=2), "4 cinquièmes, on en enlève 2")
FIGURES["c_calc_sous"] = tikz(bande_op(5, 4, 0, enleve=2) + eq_frac([(4, 5), (2, 5)], ["−"], (2, 5), -1.25))
FIGURES["c_complement"] = T(bande_op(3, 2, 0, complement=True), "il manque 1 tiers", col="otGreenDark")
FIGURES["c_tout"] = T(bande_op(3, 3, numeros=True), "3 tiers = 1 : le tout", -1.55, "otGreenDark")
FIGURES["c_verifier"] = tikz(bande_op(3, 2, 0, complement=True) + eq_frac([(2, 3), (1, 3)], ["+"], None, -1.25, res_un=True))
FIGURES["c_deux"] = tikz(bande_op(5, 2, 1) + t(WB / 2, -1.25, "2 cinquièmes et 1 cinquième :", "moy,text=otNavy", "north")
                          + t(WB / 2, -1.95, "3 cinquièmes", "moy,text=otNavy", "north"))

# ====================================================================== exercices
serie(1, 6, 1, 3, "+")
serie(2, 8, 2, 3, "+", en=tikz(bande_op(8, 2, 3) + bande_op(10, 4, 2, y=-1.3)), deuxieme=(10, 4, 2, "+"))
serie(3, 6, 5, 2, "−", en=tikz(bande_op(6, 5) + bande_op(5, 3, y=-1.3)), deuxieme=(5, 3, 1, "−"))
serie(5, 4, 3, 1, "+")
serie(6, 10, 4, 3, "+")
serie(8, 4, 1, 2, "+", en=tikz(bulle(3.6, 1.0, "Un quart plus deux quarts\\\\font trois huitièmes.", w=7.2, h=1.5) + t(-0.15, -0.3, "Noé", "aG", "north")),
      q3=tikz(bande_op(4, 1, 2) + eq_frac([(1, 4), (2, 4)], ["+"], (3, 4), -1.25)
               + t(WB / 2, -2.75, "pas des huitièmes :", "a,text=red!70!black", "north") + t(WB / 2, -3.3, "les parts restent des quarts", "a,text=red!70!black", "north")))
serie(10, 8, 7, 2, "−")

# 5131 : compléter jusqu’au tout
FIGURES["en4"] = tikz(bande_op(5, 2) + bande_op(8, 3, y=-1.3))
FIGURES["ex4_q1"] = T(bande_op(5, 5, numeros=True), "5 cinquièmes = 1 : le tout", -1.55, "otGreenDark")
FIGURES["ex4_q2"] = tikz(bande_op(5, 2, 0, complement=True) + eq_frac([(2, 5), (3, 5)], ["+"], None, -1.25, res_un=True).replace(F(3, 5), F(3, 5, "otGreenDark")))
FIGURES["ex4_q3"] = tikz(bande_op(8, 3, 0, complement=True) + eq_frac([(3, 8), (5, 8)], ["+"], None, -1.25, res_un=True).replace(F(5, 8), F(5, 8, "otGreenDark")))
FIGURES["ex4_q4"] = tikz(bande_op(5, 2, 3, coul_b="otGreenDark") + eq_frac([(2, 5), (3, 5)], ["+"], None, -1.25, res_un=True))
FIGURES["ex4_q5"] = tikz(bande_op(8, 3, 5, coul_b="otGreenDark") + eq_frac([(3, 8), (5, 8)], ["+"], None, -1.25, res_un=True))

# 5134 : le reste en rouge
FIGURES["en7"] = T(bande_op(10, 0, 3, coul_b="colD"), "3 dixièmes en bleu, le reste en rouge")
FIGURES["ex7_q1"] = T(bande_op(10, 0, numeros=True), "dénominateur 10 : 10 parts égales", -1.55)
FIGURES["ex7_q2"] = T(bande_op(10, 0, 3, coul_b="colD") + "".join(f"\\fill[red!25] ({j * 0.6:.3f},{-HB:.3f}) rectangle ({(j + 1) * 0.6:.3f},0);\n" for j in range(3, 10))
                      + bande_frac(10, (), 0, 0, WB, HB), "7 parts rouges", col="red!70!black")
FIGURES["ex7_q3"] = tikz(bande_op(10, 10, 0, enleve=3) + eq_frac([(10, 10), (3, 10)], ["−"], (7, 10), -1.25))
FIGURES["ex7_q4"] = T(bande_op(10, 7, 0, complement=True), "le complément : 3 dixièmes", col="otGreenDark")
FIGURES["ex7_q5"] = tikz(bande_op(10, 7, 0, complement=True) + eq_frac([(7, 10), (3, 10)], ["+"], None, -1.25, res_un=True))

# 5136 : fabriquer quatre sixièmes
FIGURES["en9"] = T(bande_op(6, 0), "obtenir 4 sixièmes")
FIGURES["ex9_q1"] = tikz(bande_op(6, 1, 3) + eq_frac([(1, 6), (3, 6)], ["+"], (4, 6), -1.25))
FIGURES["ex9_q2"] = tikz(bande_op(6, 2, 2) + eq_frac([(2, 6), (2, 6)], ["+"], (4, 6), -1.25))
FIGURES["ex9_q3"] = T(bande_op(6, 2, 2, numeros=True), "les parts restent des sixièmes", -1.55)
FIGURES["ex9_q4"] = T(bande_op(6, 4, 0, complement=True), "il manque 2 parts", col="otGreenDark")
FIGURES["ex9_q5"] = tikz(bande_op(6, 4, 0, complement=True) + eq_frac([(4, 6), (2, 6)], ["+"], None, -1.25, res_un=True))
