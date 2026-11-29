TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig386", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 20, f"au moins 20 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
PLAT_ = (TOUT + " ; " + TXT_FIG_).replace("**", "")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 40, f"multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
for n_, a_, b_, r_ in re_.findall(r"(\d+) = (\d+) × (\d+) \+ (\d+)", PLAT_):
    ok(int(a_) * int(b_) + int(r_) == int(n_) and int(r_) < int(b_), f"écriture fausse : {n_} = {a_} × {b_} + {r_}")


# ---------------------------------------------------------------- dessins : objets dans les sacs + reste = total
def points_(nom):
    return len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", F_[nom]))


def reste_(nom):
    m = re_.search(r"\{reste (\d+)\}", F_[nom])
    return int(m.group(1)) if m else 0


DONNEES_ = {1: (36, 9, 4, 0, "sacs"), 2: (54, 9, 6, 0, "sacs"), 3: (80, 8, 10, 0, "sacs"), 4: (120, 12, 10, 0, "barres"), 5: (25, 2, 10, 5, "barres"),
            6: (41, 6, 6, 5, "sacs"), 7: (150, 30, 5, 0, "sacsbarres"), 8: (189, 18, 10, 9, "barres"), 9: (75, 12, 6, 3, "sacs"), 10: (27, 6, 4, 3, "sacs")}
for k_, (N_, a_, b_, r_, sorte_) in DONNEES_.items():
    ok(a_ * b_ + r_ == N_, f"ex{k_} : données")
    for q_ in ("q2", "q3", "q4"):
        nom_ = f"ex{k_}_{q_}"
        f_ = F_[nom_]
        if sorte_ == "sacs":
            ok(points_(nom_) == N_, f"{nom_} : {points_(nom_)} objets dessinés au lieu de {N_}")
            ok(f_.count("rounded corners=9pt]") >= (a_ if k_ in (2, 6, 9) else b_), f"{nom_} : nombre de sacs")
        elif sorte_ == "barres":
            ok(f_.count("\\fill[colD!18]") == a_ and f_.count("\\filldraw[fill=colU!28") == r_, f"{nom_} : barres et cubes")
        else:
            ok(f_.count("\\fill[colD!18]") == 15 and f_.count("rounded corners=8pt]") == 5, f"{nom_} : 5 sacs de 3 barres")
    ok(reste_(f"ex{k_}_q3") == r_ or (r_ == 0 and "reste 0" in F_[f"ex{k_}_q3"]) or (r_ and f"{N_} − {a_ * b_} = {r_}" in F_[f"ex{k_}_q3"]),
       f"ex{k_} Q3 : reste")
    ok(f"{a_} × {b_} = {a_ * b_}" in F_[f"ex{k_}_q5"] and f"{a_ * b_} + {r_} = {N_}" in F_[f"ex{k_}_q5"], f"ex{k_} Q5 : vérification")
    ok(f"{a_} × {b_} = {a_ * b_}" in F_[f"ex{k_}_q2"], f"ex{k_} Q2 : produit")
ok(13 * 6 == 78 > 75 and "pas 13" in F_["ex9_q4"], "5109 : Noé")
ok("3 pages" in F_["ex5_q4"] and "19 pages" in F_["ex8_q4"], "pages en plus")
ok(points_("c_reste") == 17 and reste_("c_reste") == 2 and points_("c_partager") == 20, "cours : 17 et 20")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
for c_ in ("17", "35"):
    ok(c_ not in re_.findall(r"\d+", EXOS), f"le cours réutilise {c_}")
