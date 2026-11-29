TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig387", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
NOMS_ = {2: "un demi", 3: "un tiers", 4: "un quart", 5: "un cinquième", 6: "un sixième", 8: "un huitième", 10: "un dixième"}
PL_ = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 8: "huitièmes", 10: "dixièmes"}

# ---------------------------------------------------------------- texte : chaque fraction écrite est suivie de son bon nom
paires_ = re_.findall(r"\$\\frac\{(\d+)\}\{(\d+)\}\$ : \*{0,2}(un \w+)", TOUT)
ok(len(paires_) >= 12, f"fractions nommées relues ({len(paires_)})")
for k_, n_, nom_ in paires_:
    ok(k_ == "1" and NOMS_[int(n_)] == nom_, f"fraction 1/{n_} nommée « {nom_} »")
for m_, pl_ in re_.findall(r"(\d+) (demis|tiers|quarts|cinquièmes|sixièmes|huitièmes|dixièmes) (?:refont|=|font|:)", TOUT):
    n_ = {v: k for k, v in PL_.items()}[pl_]
    ok(int(m_) == n_, f"{m_} {pl_} refont le tout ?")


# ---------------------------------------------------------------- figures : bandes partagées en n parts égales, parts coloriées
def bande_(nom):
    """Nombre de parts (traits intérieurs + 1), parts coloriées, et égalité des parts."""
    f = F_[nom]
    traits = [float(x) for x in re_.findall(r"\\draw\[otNavy,line width=1.0pt\] \(([-\d.]+),[-\d.]+\) -- \(\1,", f)]
    col = len(re_.findall(r"\\fill\[colG!38\] \([-\d.]+,[-\d.]+\) rectangle", f))
    return traits, col


def egales_(xs, w):
    bords = [0.0] + sorted(set(xs)) + [w]
    long = [b - a for a, b in zip(bords, bords[1:])]
    return all(abs(l - long[0]) < 0.01 for l in long)


ATT_ = {}  # nom : (parts, coloriées)
for k_, n_ in {1: 5, 2: 2, 3: 3, 4: 5, 5: 10, 6: 6, 9: 8}.items():
    ATT_.update({f"ex{k_}_q4": (n_, n_)})
    if k_ not in (4, 5):
        ATT_[f"ex{k_}_q1"] = (n_, 1)
ATT_.update({"en1": (5, 1), "en3": (3, 0), "en6": (6, 1), "en9": (8, 0), "ex7_q3": (4, 0), "ex7_q4": (4, 1), "ex7_q5": (4, 4), "c_recouvrir": (4, 4)})
for nom_, (n_, c_) in ATT_.items():
    tr_, col_ = bande_(nom_)
    ok(len(set(tr_)) == n_ - 1 and egales_(tr_, FM.WB), f"{nom_} : {len(set(tr_)) + 1} parts égales au lieu de {n_}")
    ok(col_ == c_, f"{nom_} : {col_} parts coloriées au lieu de {c_}")
    if nom_.endswith("_q1") and c_ == 1:
        ok(f"\\frac{{\\text{{1}}}}{{\\text{{{n_}}}}}" in F_[nom_] and f"{{{NOMS_[n_]}}}" in F_[nom_], f"{nom_} : fraction et nom")
    if c_ == n_ and n_ > 1:
        ok(f"{{{n_} {PL_[n_]} = le tout}}" in F_[nom_], f"{nom_} : « {n_} {PL_[n_]} = le tout »")
for k_, n_ in {1: 5, 2: 2, 3: 3, 4: 5, 5: 10, 6: 6, 9: 8}.items():
    for q_ in ("q2", "q3"):
        ok(f"\\frac{{\\text{{1}}}}{{\\text{{{n_}}}}}" in F_[f"ex{k_}_{q_}"], f"ex{k_} {q_} : fraction 1/{n_}")
    ok(f"{{{n_} parts égales" in F_[f"ex{k_}_q2"] and "{1 part choisie}" in F_[f"ex{k_}_q3"], f"ex{k_} : lecture")
    tr_, _ = bande_(f"ex{k_}_q5")
    ok(f"des {PL_[n_]}}}" in F_[f"ex{k_}_q5"], f"ex{k_} Q5 : nom au pluriel")

# ---------------------------------------------------------------- disques et verres
for nom_, n_, c_ in (("c_tiers", 3, 1), ("c_disque", 6, 1), ("en10", 4, 1), ("ex10_q3", 4, 1), ("ex10_q4", 4, 4)):
    f_ = F_[nom_]
    ok(len(re_.findall(r"\\draw\[otNavy,line width=1.0pt\] \(0\.000,0\.000\) -- ", f_)) == n_, f"{nom_} : {n_} rayons")
    ok(f_.count("\\fill[colG!38]") == c_, f"{nom_} : secteurs coloriés")
ok(F_["ex8_q1"].count("\\fill[colD!30]") == 4 and F_["ex8_q1"].count("\\text{4}") == 4, "5117 : 4 verres, un quart chacun")
ok(F_["ex8_q5"].count("\\fill[colD!30]") == 3 and F_["ex8_q5"].count("\\text{3}") == 3, "5117 : 3 verres, un tiers chacun")
niv_ = re_.findall(r"\\fill\[colD!30\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([-\d.]+)\)", F_["ex8_q1"])
ok(len(set(niv_)) == 1, "5117 : verres remplis pareil")
niv_ = re_.findall(r"\\fill\[colD!30\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([-\d.]+)\)", F_["ex8_q3"])
ok(len(set(niv_)) == 4, "5117 : verres inégaux dans la question 3")
ok("une part sur quatre parts égales reste un quart" in EXOS, "6430 Q5")
