TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
from fractions import Fraction as Fr_

spec_ = importlib.util.spec_from_file_location("fig389", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs de fractions écrits dans le texte
OPS_ = re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}([+-])\\frac\{(\d+)\}\{(\d+)\}=(?:\\frac\{(\d+)\}\{(\d+)\}|(1))", TOUT)
ok(len(OPS_) >= 30, f"calculs de fractions relus ({len(OPS_)})")
for a_, n1_, op_, b_, n2_, r_, n3_, un_ in OPS_:
    ok(n1_ == n2_ and (un_ or n3_ == n1_), f"dénominateurs différents : {a_}/{n1_} {op_} {b_}/{n2_}")
    v_ = Fr_(int(a_), int(n1_)) + (Fr_(int(b_), int(n2_)) if op_ == "+" else -Fr_(int(b_), int(n2_)))
    ok(v_ == (1 if un_ else Fr_(int(r_), int(n3_))), f"calcul faux : {a_}/{n1_} {op_} {b_}/{n2_}")
import sys as sys_
sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(calculs(TOUT))

# ---------------------------------------------------------------- figures : parts violettes, bleues, barrées, complément
def parts_(nom):
    f = F_[nom]
    return (f.count("\\fill[colG!38]"), f.count("\\fill[colD!35]") + f.count("\\fill[otGreenDark!35]"),
            f.count("\\draw[red!70!black,line width=1.4pt]"), f.count("\\fill[otGreenDark!18]"))


FIGEQ_ = re_.compile(r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otMuted\}\{([+−])\} \\textcolor\{[^}]+\}\{\$\\displaystyle"
                     r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otMuted\}\{=\} (?:\\textcolor\{[^}]+\}\{\$\\displaystyle\\frac\{\\text\{(\d+)\}\}"
                     r"\{\\text\{(\d+)\}\}\$\}|\\textcolor\{otGreenDark\}\{(1)\})")
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, n1_, op_, b_, n2_, r_, n3_, un_ in FIGEQ_.findall(f_):
        v_ = Fr_(int(a_), int(n1_)) + (Fr_(int(b_), int(n2_)) if op_ == "+" else -Fr_(int(b_), int(n2_)))
        ok(n1_ == n2_ and v_ == (1 if un_ else Fr_(int(r_), int(n3_))), f"{nom_} : {a_}/{n1_} {op_} {b_}/{n2_}")
        n_eq_ += 1
ok(n_eq_ >= 25, f"calculs dessinés ({n_eq_})")

SERIES_ = {1: (6, 1, 3, "+"), 2: (8, 2, 3, "+"), 3: (6, 5, 2, "-"), 5: (4, 3, 1, "+"), 6: (10, 4, 3, "+"), 8: (4, 1, 2, "+"), 10: (8, 7, 2, "-")}
for k_, (n_, a_, b_, op_) in SERIES_.items():
    r_ = a_ + b_ if op_ == "+" else a_ - b_
    att_ = (a_, b_, 0, 0) if op_ == "+" else (a_, 0, b_, 0)
    ok(parts_(f"ex{k_}_q2") == att_, f"ex{k_} Q2 : {parts_(f'ex{k_}_q2')} ≠ {att_}")
    p4_ = parts_(f"ex{k_}_q4")
    ok(p4_[3] == n_ - (a_ + b_ if op_ == "+" else a_), f"ex{k_} Q4 : complément dessiné {p4_[3]}")
    ok(f"{{\\text{{{n_ - r_}}}}}{{\\text{{{n_}}}}}" in F_[f"ex{k_}_q5"] or n_ - r_ == 0, f"ex{k_} Q5 : complément écrit")
    ok(len(re_.findall(r"\\draw\[otNavy,line width=1\.0pt\]", F_[f"ex{k_}_q1"])) == n_ - 1, f"ex{k_} Q1 : {n_} parts")
ok(parts_("ex7_q2")[1] == 3 and F_["ex7_q2"].count("\\fill[red!25]") == 7, "5134 : 3 bleues, 7 rouges")
ok(parts_("ex4_q2")[3] == 3 and parts_("ex4_q3")[3] == 5, "5131 : compléments dessinés")
ok(parts_("c_enlever") == (4, 0, 2, 0) and parts_("c_complement") == (2, 0, 0, 1), "cours : enlever et compléter")
