TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig374", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- tous les calculs écrits sont justes
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 30, f"au moins 30 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
for _ in TOUS_:
    OK[0] += 1

# ---------------------------------------------------------------- résultats des exercices
for a_, b_, c_ in ((234, 60, 294), (407, 200, 607), (650, 70, 720), (168, 9, 177), (472, 19, 491), (351, 29, 380), (175, 19, 194),
                   (175, 29, 204), (60, 29, 89), (401, 9, 410), (60, 39, 99), (68, 2, 70), (275, 25, 300), (68, 12, 80), (68, 32, 100),
                   (246, 132, 378), (378, 45, 423), (246, 142, 388), (287, 80, 367), (287, 81, 368), (287, 90, 377), (287, 13, 300),
                   (327, 29, 356), (327, 39, 366), (456, 19, 475), (456, 29, 485), (456, 44, 500), (475, 25, 500), (238, 47, 285),
                   (238, 57, 295), (238, 29, 267), (238, 62, 300), (352, 40, 392), (380, 50, 430), (215, 300, 515), (143, 125, 268),
                   (246, 9, 255), (133, 29, 162), (382, 18, 400), (8, 175, 183)):
    ok(a_ + b_ == c_, f"{a_} + {b_} = {c_}")

# ---------------------------------------------------------------- schémas : les sauts mènent au bon nombre
import re as re_


def sauts_(nom):
    return re_.findall(r"\{([+−]\d+)\}", F_[nom])


def valeurs_(nom):
    return [int(v.replace("\\,", "")) for v in re_.findall(r"anchor=north\] at \([^)]*\) \{(\d+(?:\\,\d+)?)\}", F_[nom])]


for nom_, depart_, arrivee_ in (("ex1_q1", 234, 294), ("ex1_q3", 650, 720), ("ex2_q1", 168, 177), ("ex2_q2", 472, 491), ("ex2_q3", 351, 380),
                                ("ex3_q2", 175, 194), ("ex3_q4", 175, 204), ("ex4_q1", 60, 89), ("ex4_q2", 401, 410), ("ex4_q3", 60, 99),
                                ("ex5_q3", 68, 80), ("ex6_q1", 246, 378), ("ex6_q2", 378, 423), ("ex6_q4", 246, 388), ("ex7_q1", 287, 367),
                                ("ex7_q2", 287, 368), ("ex7_q3", 287, 377), ("ex8_q3", 327, 356), ("ex8_q4", 327, 366), ("ex9_q1", 456, 475),
                                ("ex9_q2", 456, 485), ("ex9_q4", 475, 500), ("ex10_q1", 238, 285), ("ex10_q2", 238, 295), ("ex10_q3", 238, 267),
                                ("c_plus9", 246, 255), ("c_plus29", 133, 162), ("c_decomposer", 143, 268), ("c_centaine", 380, 430)):
    total_ = depart_ + sum(int(s_.replace("−", "-")) for s_ in sauts_(nom_))
    ok(total_ == arrivee_, f"{nom_} : {depart_} et les sauts {sauts_(nom_)} donnent {total_}, pas {arrivee_}")
for nom_, interdit_ in (("en1", "{294}"), ("en2", "{177}"), ("en5", "{25}"), ("en8", "{356}"), ("en9", "{475}"), ("en10", "{285}")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
