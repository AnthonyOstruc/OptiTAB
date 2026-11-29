TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig391", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 20, f"calculs relus ({len(TOUS_)})")
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
PLAT_ = (TOUT + " ; " + TXT_FIG_).replace("**", "").replace("\u00a0", "").replace("\\,", "")
ok("1 kg = 1000 g" in PLAT_, "1 kg = 1 000 g")
for k_, g_ in re_.findall(r"(\d+) kg = (\d+) g", PLAT_):
    ok(1000 * int(k_) == int(g_), f"conversion fausse : {k_} kg = {g_} g")


# ---------------------------------------------------------------- balances : équilibre = même total ; penche du côté le plus lourd
def masses_(nom):
    return [int(v) for v in re_.findall(r"\\node\[petit,text=otInk,anchor=center\][^{]*\{(\d+) g\}", F_[nom])]


ok(sum(masses_("en1")) == 720 and sorted(masses_("en1")) == [20, 200, 500], "5146 : masses 500, 200, 20")
ok(sum(masses_("c_balance")) == 450, "cours : 450 g")
ok(sorted(masses_("ex6_q5")) == [100, 100, 800] and "{1 kg}" in F_["ex6_q5"] and 800 + 100 + 100 == 1000, "5151 : équilibre 800 + 100 + 100 = 1 kg")
for nom_ in ("ex2_q3", "ex8_q4", "c_penche", "en6"):
    m_ = re_.search(r"\\draw\[otInk,line width=1\.6pt,line cap=round\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,([-\d.]+)\)", F_[nom_])
    ok(m_ and float(m_.group(1)) != float(m_.group(2)), f"{nom_} : la balance penche")
m_ = re_.search(r"\\draw\[otInk,line width=1\.6pt,line cap=round\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,([-\d.]+)\)", F_["en6"])
ok(float(m_.group(2)) < float(m_.group(1)), "5151 : 1 kg (à droite) plus lourd que 800 g")
m_ = re_.search(r"\\draw\[otInk,line width=1\.6pt,line cap=round\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,([-\d.]+)\)", F_["c_penche"])
ok(float(m_.group(1)) < float(m_.group(2)), "cours : le lourd (à gauche) plus bas")
for nom_ in ("en1", "ex1_q1", "c_balance", "ex6_q5", "ex8_q5", "ex2_q5"):
    m_ = re_.search(r"\\draw\[otInk,line width=1\.6pt,line cap=round\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,([-\d.]+)\)", F_[nom_])
    ok(float(m_.group(1)) == float(m_.group(2)), f"{nom_} : équilibre")

# ---------------------------------------------------------------- droites et barres
for nom_, (a_, c_) in {"ex3_q5": (750, 250), "ex5_q2": (400, 200), "ex5_q3": (600, 50), "ex5_q5": (650, -250), "ex7_q2": (850, -100), "ex7_q3": (750, -70),
                       "ex7_q4": (680, -5), "ex9_q4": (80, 170), "ex10_q2": (400, 200), "c_ajouter": (300, 150)}.items():
    f_ = F_[nom_].replace("1\,000", "1000")
    ok(f"{{{a_}}}" in f_ and f"{{{a_ + c_}}}" in f_ and (f"{{+{c_} g}}" in f_ if c_ > 0 else f"{{−{-c_} g}}" in f_), f"{nom_} : {a_} puis {a_ + c_}")
for nom_, parts_ in {"ex1_q5": (720, 280), "ex6_q2": (800, 200), "ex10_q3": (600, 400), "c_complement": (700, 300)}.items():
    ok(sum(parts_) == 1000 and all(f"{{{p}}}" in F_[nom_] for p in parts_), f"{nom_} : {parts_}")
ok(450 - 50 == 400 and "{400}" in F_["ex10_q1"], "6434 : graines seules")
for v_ in ("380 g", "2 000 g"):
    ok(v_ not in EXOS.replace("\u00a0", " "), f"le cours réutilise {v_}")
