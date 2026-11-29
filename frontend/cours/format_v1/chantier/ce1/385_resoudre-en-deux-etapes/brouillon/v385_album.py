TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig385", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 30, f"au moins 30 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
PLAT_ = (TOUT + " ; " + TXT_FIG_).replace("**", "")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 15, f"multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+)\} = \\textcolor\{otGreenDark\}\{(\d+)\}")
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        n_obj_ = len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!(?:45|70),", f_))
        ok(n_obj_ == int(c_), f"{nom_} : {n_obj_} objets pour {a_} × {b_} = {c_}")


# ---------------------------------------------------------------- étapes : l’étape 2 part du résultat de l’étape 1
def vert_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))[::-1]


ETAPES_ = {1: ("125 + 38", 163, "163 − 47", 116), 2: ("86 + 74", 160, "245 − 160", 85), 3: ("43 − 18", 25, "25 + 27", 52),
           4: ("6 × 2", 12, "12 + 5", 17), 5: ("7 × 4", 28, "50 − 28", 22), 6: ("3 + 2", 5, "8 × 5", 40), 7: ("5 × 6", 30, "30 + 9", 39),
           8: ("135 + 78", 213, "260 − 213", 47), 9: ("4 × 5", 20, "30 − 20", 10), 10: ("4 × 8", 32, "32 − 11", 21)}
for k_, (c1_, r1_, c2_, r2_) in ETAPES_.items():
    ok(eval(c1_.replace("×", "*").replace("−", "-")) == r1_ and eval(c2_.replace("×", "*").replace("−", "-")) == r2_, f"ex{k_} : calculs")
    ok(str(r1_) in re_.findall(r"\d+", c2_), f"ex{k_} : l’étape 2 utilise le résultat de l’étape 1")
    f3_ = F_[f"ex{k_}_q3"]
    ok(f"{{{c1_} = {r1_}}}" in f3_ and f"{{{c2_} = ?}}" in f3_, f"ex{k_} Q3 : cartes des deux étapes")
    ok(f"{c1_} = {r1_}" in EXOS and f"{c2_} = {r2_}" in EXOS, f"ex{k_} : étapes écrites")
    if "×" not in c2_:
        ok(vert_(f"ex{k_}_q4") == str(r2_), f"ex{k_} Q4 : résultat posé {vert_(f'ex{k_}_q4')}")
    if "×" not in c1_ and k_ != 6:
        ok(vert_(f"ex{k_}_q2") == str(r1_), f"ex{k_} Q2 : résultat posé {vert_(f'ex{k_}_q2')}")
for nom_, r_ in {"c_pose1": 75, "c_pose2": 45, "c_verifier": 75, "c_barres_pose": 210}.items():
    ok(vert_(nom_) == str(r_), f"{nom_} : résultat posé")
ok(30 - 4 == 26 and 30 - 4 * 5 == 10, "5100 : l’erreur de Lina")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
for c_ in ("50 + 25", "75 − 30", "140 + 70", "300 − 210", "3 × 6", "18 + 4"):
    ok(c_ not in EXOS, f"le cours réutilise {c_}")
