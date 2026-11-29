TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig373", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
L_ = FM.lettre_au_rang

# ---------------------------------------------------------------- motifs
for r_, l_ in ((39, "A"), (38, "B"), (40, "B"), (41, "A")):
    ok(L_("AB", r_) == l_, f"motif AB rang {r_}")
for r_, l_ in ((60, "C"), (59, "B"), (61, "A"), (63, "C"), (14, "B")):
    ok(L_("ABC", r_) == l_, f"motif ABC rang {r_}")
for r_, l_ in ((30, "B"), (31, "A")):
    ok(L_("AAB", r_) == l_, f"motif AAB rang {r_}")
ok(sum(1 for r_ in range(1, 31) if L_("AAB", r_) == "B") == 10, "10 B dans les 30 premières places")
ok(sum(1 for r_ in range(1, 32) if L_("AAB", r_) == "A") == 21, "21 A dans les 31 premières places")
# la lettre entourée sur chaque extrait est bien la bonne
import re as re_
for nom_, motif_, debut_, rang_ in (("ex1_q2", "AB", 37, 39), ("ex1_q3", "AB", 37, 38), ("ex1_q4", "AB", 37, 40), ("ex1_q5", "AB", 37, 41),
                                    ("ex4_q2", "ABC", 58, 60), ("ex4_q3", "ABC", 58, 59), ("ex4_q4", "ABC", 58, 61), ("ex4_q5", "ABC", 58, 63),
                                    ("ex10_q2", "AAB", 28, 30), ("ex10_q3", "AAB", 28, 31)):
    x_ = (rang_ - debut_) * 0.82
    ok(f"\\draw[red!70!black,line width=1.4pt] ({x_:.3f},0.000) circle" in F_[nom_], f"{nom_} : le rang {rang_} est entouré")
    ok(f"{{{rang_}}}" in F_[nom_], f"{nom_} : le rang {rang_} est écrit")

# ---------------------------------------------------------------- rangs et files
ok(63 - 1 == 62 and 69 + 1 == 70 and len(range(64, 71)) == 7, "ex2")
ok(100 - 1 == 99 and len(range(101, 106)) == 5 and 100 + 1 == 101, "ex3")
ok(100 - 37 == 63 and 37 - 1 == 36 and 36 + 1 + 63 == 100 and 100 - 36 == 64, "ex9")
ok(4 + 1 + 3 == 8, "cours : 4 + 1 + 3 = 8")
for nom_, devant_, derriere_ in (("c_devant", 4, 3), ("ex2_q1", 62, 0), ("ex2_q4", 69, 0), ("ex3_q3", 99, 0), ("ex3_q5", 100, 0),
                                 ("ex9_q5", 35, 64)):
    if devant_:
        ok(f"{devant_} devant" in F_[nom_], f"{nom_} : {devant_} devant")
    if derriere_:
        ok(f"{derriere_} derrière" in F_[nom_], f"{nom_} : {derriere_} derrière")
ok("63 derrière" in F_["ex9_q1"] and "36 devant" in F_["ex9_q2"], "ex9 accolades")

# ---------------------------------------------------------------- suites
ok(FM.S5 == [125 + 10 * k for k in range(5)] and 165 + 10 == 175, "ex5")
ok(FM.S6 == [2 * 2 ** k for k in range(6)] and 64 * 2 == 128, "ex6")
ok(FM.S7 == [1 + 2 * k for k in range(12)] and FM.S7[11] == 23 and 23 + 2 == 25, "ex7")
ok(FM.S8 == [1, 2, 4, 7, 11, 16, 22] and all(FM.S8[k + 1] - FM.S8[k] == k + 1 for k in range(6)) and 22 + 7 == 29, "ex8")
ok([40 + 5 * k for k in range(5)] == [40, 45, 50, 55, 60] and [3 * 2 ** k for k in range(5)] == [3, 6, 12, 24, 48], "cours suites")
ok([2, 3, 5, 8, 12] == [2 + sum(range(1, k + 1)) for k in range(5)], "cours : pas qui grandissent")
for nom_, interdit_ in (("en5", "{155}"), ("en6", "{32}"), ("en7", "{23}"), ("en8", "{16}"), ("en1", "red!70"), ("en4", "red!70"), ("en10", "red!70")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
