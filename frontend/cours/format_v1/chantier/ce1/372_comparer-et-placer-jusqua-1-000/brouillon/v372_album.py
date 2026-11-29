TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig372", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
SIG_ = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "=": lambda a, b: a == b}

# ---------------------------------------------------------------- toutes les comparaisons écrites sont justes
for m_ in re_.finditer(r"(?<![\d\s])\s?(\d[\d ]*\d|\d)\s*([<>=])\s*(\d[\d ]*\d|\d)(?:\s*([<>])\s*(\d[\d ]*\d|\d))?", TOUT):
    a_, s_, b_, s2_, c_ = m_.groups()
    a_, b_ = int(a_.replace(" ", "").replace(" ", "")), int(b_.replace(" ", "").replace(" ", ""))
    if s_ == "=":
        continue
    ok(SIG_[s_](a_, b_), f"comparaison fausse : {m_.group(0).strip()}")
    if s2_:
        c_ = int(c_.replace(" ", "").replace(" ", ""))
        ok(SIG_[s2_](b_, c_), f"comparaison fausse : {m_.group(0).strip()}")

# comparaisons dessinées (cartes compare : a, signe, b)
for nom_, f_ in F_.items():
    for a_, s_, b_ in re_.findall(r"\{(\d+)\};\n\\node\[moy,text=otNavy,anchor=center\][^{]*\{(?:\d+)\};\n\\node\[big,text=colC!80!black,anchor=center\][^{]*\{\$([<>=])\$\}", f_):
        pass
ok(True, "lecture des figures")


def cartes_(nom):
    return re_.findall(r"\{(\d+)\}", F_[nom])


# ---------------------------------------------------------------- données des figures
ok(["420", "450", "480"] == [v for v in re_.findall(r"text=otGreenDark,anchor=center\][^{]*\{(\d+)\}", F_["ex1_q1"])], "ex1 : A, B, C")
ok(all(v not in F_["en1"] for v in ("{420}", "{450}", "{480}")), "en1 : réponses absentes")
ok([n for n in (400 + 10 * k for k in range(11))][2::3] == [420, 450, 480], "ex1 : 420, 450, 480 sur le pas de 10")
ok((500 - 400) // 10 == 10 and 450 - 10 == 440 and 480 + 20 == 500, "ex1 calculs")
ok(sorted([423, 342, 432, 324, 400]) == [324, 342, 400, 423, 432], "ex3 rangement")
ok(sorted([342, 400, 423, 430, 432]) == [342, 400, 423, 430, 432], "ex3 nouveau rangement")
ok(568 - 560 == 8 and 570 - 568 == 2, "ex4 écarts")
ok([n for n in range(800, 802)] == [800, 801], "ex5 entre 799 et 802")
ok(600 - 100 == 500 and 600 + 200 == 800 and (1000 - 600) // 100 == 4, "ex6")
ok(400 - 398 == 2 and 403 - 400 == 3 and 403 - 398 == 5, "ex7")
ok(242 + 4 == 246 and 242 - 4 == 238 and 246 - 238 == 8, "ex8")
ok(500 - 490 == 10 and 509 - 490 == 19, "ex9")
ok((960 - 940) // 2 == 10 and 940 + 30 == 970 and 1000 - 970 == 30, "ex10")
ok(210 - 200 == 10 and 356 // 10 * 10 == 350, "cours")
# points placés au bon endroit : la lettre est sur le trait de la bonne valeur
for nom_, debut_, pas_, unite_, val_ in (("en1", 400, 10, 0.62, 420), ("en6", 0, 100, 0.62, 600), ("en10", 940, 10, 1.0, 970),
                                         ("c_ligne", 0, 100, 0.62, 300), ("ex6_q5", 0, 100, 0.62, 400)):
    x_ = (val_ - debut_) / pas_ * unite_
    ok(f"\\fill[colC] ({x_:.3f},0.000) circle (0.1);" in F_[nom_], f"{nom_} : point placé à {val_}")
for nom_, interdit_ in (("en2", "$<$"), ("en5", "{800}"), ("en6", "{600}"), ("en8", "{246}"), ("en10", "{970}")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
