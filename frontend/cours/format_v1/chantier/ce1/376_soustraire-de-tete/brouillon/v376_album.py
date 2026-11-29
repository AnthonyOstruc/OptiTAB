TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig376", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 30, f"au moins 30 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)

for a_, b_, c_ in ((541, 20, 521), (765, 200, 565), (380, 60, 320), (157, 5, 152), (302, 6, 296), (600, 4, 596), (432, 7, 425),
                   (432, 8, 424), (450, 30, 420), (708, 400, 308), (510, 2, 508), (450, 31, 419), (375, 9, 366), (821, 9, 812),
                   (375, 10, 365), (350, 4, 346), (700, 5, 695), (700, 6, 694), (700, 4, 696), (402, 7, 395), (402, 8, 394),
                   (624, 8, 616), (624, 9, 615), (389, 9, 380), (389, 10, 379), (389, 8, 381), (500, 7, 493), (500, 8, 492),
                   (500, 6, 494), (486, 30, 456), (742, 300, 442), (263, 7, 256), (403, 5, 398), (254, 9, 245), (172, 19, 153),
                   (800, 3, 797), (300, 4, 296)):
    ok(a_ - b_ == c_, f"{a_} − {b_} = {c_}")


def sauts_(nom):
    return re_.findall(r"\{([+−]\d+)\}", F_[nom])


for nom_, depart_, arrivee_ in (("ex1_q1", 541, 521), ("ex1_q2", 765, 565), ("ex1_q3", 380, 320), ("ex1_q4", 521, 541),
                                ("ex2_q2", 302, 296), ("ex2_q4", 296, 302), ("ex3_q1", 432, 425), ("ex3_q2", 425, 432), ("ex3_q3", 432, 424),
                                ("ex4_q4", 450, 419), ("ex5_q1", 375, 366), ("ex5_q2", 821, 812), ("ex5_q4", 366, 375), ("ex6_q3", 700, 694),
                                ("ex7_q2", 402, 395), ("ex7_q3", 395, 402), ("ex7_q4", 402, 394), ("ex8_q1", 624, 616), ("ex8_q3", 624, 615),
                                ("ex9_q1", 389, 380), ("ex10_q1", 500, 493), ("ex10_q5", 500, 494), ("c_dizaine", 263, 256),
                                ("c_centaine", 403, 398), ("c_moins9", 254, 245), ("c_moins19", 172, 153), ("c_verifier", 256, 263)):
    total_ = depart_ + sum(int(s_.replace("−", "-")) for s_ in sauts_(nom_))
    ok(total_ == arrivee_, f"{nom_} : {depart_} et {sauts_(nom_)} donnent {total_}, pas {arrivee_}")
for nom_, interdit_ in (("en1", "{521}"), ("en2", "{296}"), ("en3", "{425}"), ("en5", "{366}"), ("en7", "{395}"), ("en8", "{616}"), ("en10", "{493}")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
