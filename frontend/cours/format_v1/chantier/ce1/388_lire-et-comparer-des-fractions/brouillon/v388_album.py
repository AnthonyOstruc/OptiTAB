TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
from fractions import Fraction as Fr_

spec_ = importlib.util.spec_from_file_location("fig388", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- toutes les comparaisons écrites dans le texte
CMP_ = re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}\s*([<>=])\s*(?:\\frac\{(\d+)\}\{(\d+)\}|(1))", TOUT)
ok(len(CMP_) >= 20, f"comparaisons relues ({len(CMP_)})")
for a_, b_, s_, c_, d_, un_ in CMP_:
    x_, y_ = Fr_(int(a_), int(b_)), (Fr_(1) if un_ else Fr_(int(c_), int(d_)))
    ok({"<": x_ < y_, ">": x_ > y_, "=": x_ == y_}[s_], f"comparaison fausse : {a_}/{b_} {s_} {y_}")
for a_, b_ in re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}\$ = (?:\*\*)?1", TOUT):
    ok(a_ == b_, f"{a_}/{b_} = 1 ?")
NOMBRES_ = {"trois huitièmes": (3, 8), "trois quarts": (3, 4), "deux cinquièmes": (2, 5), "cinq cinquièmes": (5, 5), "six sixièmes": (6, 6)}
for mot_, (k_, n_) in NOMBRES_.items():
    if mot_ in TOUT:
        ok(f"\\frac{{{k_}}}{{{n_}}}" in TOUT or mot_ in COURS, f"« {mot_} »")

# ---------------------------------------------------------------- comparaisons écrites dans les figures = bandes dessinées
FIGCMP_ = re_.compile(r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otGreenDark\}\{\$([<>=])\$\} "
                      r"(?:\\textcolor\{otGreenDark\}\{\$\\displaystyle\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\}|\\textcolor\{otGreenDark\}\{(1)\})")
n_fig_ = 0
for nom_, f_ in F_.items():
    for a_, b_, s_, c_, d_, un_ in FIGCMP_.findall(f_):
        x_, y_ = Fr_(int(a_), int(b_)), (Fr_(1) if un_ else Fr_(int(c_), int(d_)))
        ok({"<": x_ < y_, ">": x_ > y_, "=": x_ == y_}[s_], f"{nom_} : {a_}/{b_} {s_} {y_}")
        n_fig_ += 1
ok(n_fig_ >= 15, f"comparaisons dessinées ({n_fig_})")


def bandes_(nom):
    """Pour chaque bande dessinée (de gauche à droite à x = 0) : (nombre de parts, nombre de parts coloriées)."""
    f = F_[nom]
    out = []
    for y in sorted({float(v) for v in re_.findall(r"\\draw\[otNavy,line width=1\.4pt\] \(0\.000,([-\d.]+)\) rectangle", f)}, reverse=True):
        traits = re_.findall(rf"\\draw\[otNavy,line width=1\.0pt\] \(([-\d.]+),{y:.3f}\) -- ", f)
        col = re_.findall(rf"\\fill\[colG!38\] \([-\d.]+,{y:.3f}\) rectangle", f)
        out.append((len(traits) + 1, len(col)))
    return out


ATT_ = {"ex1_q1": [(8, 3)], "ex2_q1": [(4, 3)], "ex3_q1": [(6, 2), (6, 5), (8, 4), (8, 3)], "ex4_q1": [(3, 1), (6, 1)],
        "ex5_q1": [(5, 1), (10, 1), (8, 1), (4, 1)], "ex7_q1": [(10, 7), (10, 4)], "ex9_q1": [(4, 2), (2, 1)], "ex10_q2": [(5, 2), (5, 4)],
        "ex10_q3": [(4, 1), (8, 1)], "ex6_q1": [(5, 5)], "ex6_q5": [(8, 8)], "ex9_q2": [(4, 4)], "ex9_q3": [(2, 2)], "c_meme_den": [(6, 3), (6, 5)],
        "c_num1": [(3, 1), (4, 1)], "c_egal": [(4, 2), (2, 1)], "c_tout": [(6, 6)], "ex1_q5": [(8, 3)], "ex2_q5": [(4, 3)], "ex6_q4": [(5, 4)]}
for nom_, att_ in ATT_.items():
    ok(bandes_(nom_)[:len(att_)] == att_, f"{nom_} : bandes {bandes_(nom_)} ≠ {att_}")
for nom_, r_ in (("ex1_q5", 5), ("ex2_q5", 1), ("ex6_q4", 1), ("c_reste", 1)):
    ok(f"il reste {r_} part" in F_[nom_] and F_[nom_].count("\\fill[otGreenDark!18]") == r_, f"{nom_} : parts restantes")
ok("{pas la même taille}" in F_["ex8_q1"], "5126 : touts différents")
