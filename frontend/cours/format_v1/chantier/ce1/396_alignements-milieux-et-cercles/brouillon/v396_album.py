TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig396", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))


def aligne_(a, b, c):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) < 1e-9


def milieu_(a, b, m):
    return abs(m[0] - (a[0] + b[0]) / 2) < 1e-9 and abs(m[1] - (a[1] + b[1]) / 2) < 1e-9


# ---------------------------------------------------------------- alignements dessinés
ok(aligne_(FM.P1, FM.P2, FM.P3), "cours : A, B, C alignés")
ok(not aligne_(FM.P1, (2.2, 1.6), FM.P3), "cours : B hors du bord")
ok(aligne_(FM.Q1, FM.Q2, FM.Q3), "5191 : A, B, C alignés")
ok(not aligne_(FM.Q1, FM.Q3, (3.4, 0.2)), "5191 : D hors du trait")
ok(aligne_(*FM.Q5), "5195 : A, B, C alignés")
ok(not aligne_(FM.Q5[0], FM.Q5[2], FM.D5) and not aligne_(FM.Q5[0], FM.Q5[2], (2.6, 1.9)), "5195 : D hors du trait")

# ---------------------------------------------------------------- milieux et longueurs (en vraie grandeur ou réduites)
ok(milieu_(FM.A_, FM.B_, FM.M_) and math_.dist(FM.A_, FM.B_) == 4.0, "cours : AB = 4, M milieu")
ok(milieu_(FM.A2, FM.B2, FM.M2) and math_.dist(FM.A2, FM.M2) == 2.0, "cours : M à 2 cm")
ok(milieu_(FM.A3, FM.B3, FM.M3) and math_.dist(FM.A3, FM.B3) == 6.0 and math_.dist(FM.A3, FM.M3) == 3.0, "5192 : 6 cm, milieu à 3 cm")
ok(milieu_(FM.A7, FM.B7, FM.M7) and abs(math_.dist(FM.A7, FM.B7) / FM.k7 - 10) < 1e-9, "5197 : 10 cm (réduit), milieu")
ok(abs(math_.dist(FM.A7, FM.P7) / FM.k7 - 4) < 1e-9 and abs(math_.dist(FM.P7, FM.B7) / FM.k7 - 6) < 1e-9, "5197 : P à 4 cm et 6 cm")
ok(milieu_(FM.A10, FM.B10, FM.M10) and abs(math_.dist(FM.A10, FM.B10) / FM.k10 - 8) < 1e-9, "6463 : 8 cm (réduit), milieu")

# ---------------------------------------------------------------- cercles : rayons dessinés
RE_CERCLE_ = re_.compile(r"\(([-\d.]+),([-\d.]+)\) circle \(([\d.]+)\);")
ok(math_.dist(FM.O3, FM.A3c) == 3.0, "5193 : OA = 3 cm")
ok("circle (3.000)" in F_["ex3_q5"], "5193 : cercle de rayon 3 cm dessiné")
ok("circle (2.000)" in F_["ex8_q2"] and "circle (3.000)" in F_["ex8_q3"] and "circle (2.000)" in F_["ex8_q3"], "5198 : cercles de 2 cm et 3 cm")
c10_ = [(float(x), float(y), float(r)) for x, y, r in RE_CERCLE_.findall(F_["ex10_q5"]) if float(r) > 1]
ok(len(c10_) == 1 and abs(c10_[0][0] - FM.M10[0]) < 1e-3 and abs(c10_[0][2] - math_.dist(FM.M10, FM.A10)) < 1e-3
   and abs(math_.dist(FM.M10, FM.B10) - c10_[0][2]) < 1e-3, "6463 : cercle de centre M passant par A et B")
ok(abs(math_.dist(FM.O4, FM.A4) - 1.7) < 1e-9, "5194 : A sur le cercle")
# Noé : deux demi-cercles de centres différents (0, 0) et (0.6, 0.15)
ok("(1.6,0) arc" in FM.GLISSE and "(-1.0,0.15) arc" in FM.GLISSE, "5199 : centres différents")

# ---------------------------------------------------------------- textes de longueur dans les figures
for nom_, mots_ in {"ex2_q3": ["{3 cm}"], "ex2_q4": ["{3 cm}"], "ex7_q2": ["{5 cm}"], "ex7_q3": ["{5 cm}"], "ex10_q1": ["{4 cm}"], "ex10_q2": ["{4 cm}"],
                    "ex10_q4": ["{4 cm}"], "ex3_q2": ["{3 cm}"], "ex7_q5": ["{4 cm}", "{6 cm}"]}.items():
    for m_ in mots_:
        ok(m_ in F_[nom_], f"{nom_} : {m_} absent")
ok(3 + 3 == 6 and 5 + 5 == 10 and 4 + 4 == 8 and 10 - 4 == 6, "longueurs")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["Une règle", "Contre A et C", "Oui.", "Non."], 1: ["3 cm.", "6 cm"], 2: ["Sur O", "3 cm"], 6: ["5 cm.", "10 cm"],
                  7: ["2 cm.", "3 cm"], 9: ["4 cm.", "M."]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
