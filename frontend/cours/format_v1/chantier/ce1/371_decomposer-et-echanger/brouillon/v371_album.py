TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_album import chiffres_tableau, compteurs, pieces, val  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig371", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES


def tab_(nom, n):
    ok(chiffres_tableau(F_[nom]) == list(f"{n:03d}"), f"{nom} : tableau de {n} ({chiffres_tableau(F_[nom])})")


def rang_(nom, *attendus):
    """Les compteurs dessinés, dans l’ordre, et la même valeur pour chaque rangement de trois cartes."""
    ok(compteurs(F_[nom]) == list(attendus), f"{nom} : compteurs {compteurs(F_[nom])} ≠ {list(attendus)}")


# ---------------------------------------------------------------- cours
ok(pieces(F_["c_decomp"]) == (3, 5, 2) and val(3, 5, 2) == 352, "cours : 352")
tab_("c_tab352", 352)
rang_("c_13u", 13, 1, 3)
ok(13 == 10 * 1 + 3, "cours : 13 unités")
rang_("c_11d", 11, 1, 1)
ok(val(0, 11, 0) == val(1, 1, 0), "cours : 11 dizaines")
rang_("c_sans_plaque", 2, 0, 8, 0, 20, 8)
ok(val(2, 0, 8) == val(0, 20, 8) == 208, "cours : 208")
tab_("c_chiffre", 467)
ok(467 // 10 == 46 and (467 // 10) % 10 == 6, "cours : 46 dizaines, chiffre 6")
rang_("c_ranger", 3, 12, 4, 4, 2, 4)
ok(val(3, 12, 4) == val(4, 2, 4) == 424, "cours : 424")

# ---------------------------------------------------------------- exercices
ok(pieces(F_["en1"]) == (4, 1, 6), "en1 : 416")
tab_("ex1_q1", 416)
rang_("ex1_q2", 4, 1, 6, 3, 11, 6)
rang_("ex1_q3", 0, 41, 6)
ok(val(4, 1, 6) == val(3, 11, 6) == val(0, 41, 6) == 416 and val(3, 1, 16) == 326, "ex1 valeurs")
rang_("en2", 5, 12, 7)
rang_("ex2_q2", 5, 12, 7, 6, 2, 7)
tab_("ex2_q3", 627)
ok(val(5, 12, 7) == val(6, 2, 7) == 627 and 12 * 10 == 120, "ex2 valeurs")
ok(F_["en3"].count("\\fill[colD!18]") == 28, "en3 : 28 barres")
ok(pieces(F_["ex3_q2"]) == (2, 8, 0), "ex3 : 2 plaques, 8 barres")
tab_("ex3_q3", 280)
tab_("ex3_q4", 270)
ok(28 * 10 == 280 and 280 - 10 == 270, "ex3 valeurs")
tab_("ex4_q1", 305)
rang_("ex4_q2", 0, 30, 5)
rang_("ex4_q3", 2, 10, 5)
ok(val(0, 30, 5) == val(2, 10, 5) == 305 and val(0, 3, 5) == 35, "ex4 valeurs")
ok(pieces(F_["en5"]) == (2, 9, 14), "en5 : 2, 9, 14")
rang_("ex5_q1", 2, 9, 14, 2, 10, 4)
rang_("ex5_q3", 2, 10, 4, 3, 0, 4)
tab_("ex5_q4", 304)
ok(val(2, 9, 14) == val(2, 10, 4) == val(3, 0, 4) == 304, "ex5 valeurs")
rang_("en6", 5, 8, 3)
for nom_ in ("ex6_q1", "ex6_q2", "ex6_q3"):
    tab_(nom_, 583)
rang_("ex6_q4", 5, 8, 3, 4, 18, 3)
ok(583 // 10 == 58 and 583 % 10 == 3 and 583 // 100 == 5 and 583 % 100 == 83 and val(4, 18, 3) == 583, "ex6 valeurs")
for nom_, r_ in (("ex7_q1", (2, 3, 6)), ("ex7_q2", (1, 13, 6)), ("ex7_q3", (0, 23, 6)), ("ex7_q4", (2, 2, 16))):
    rang_(nom_, *r_)
    ok(val(*r_) == 236, f"{nom_} : 236")
rang_("en8", 4, 8, 17)
rang_("ex8_q1", 4, 8, 17, 4, 9, 7)
rang_("ex8_q2", 4, 9, 7)
tab_("ex8_q3", 497)
rang_("ex8_q4", 4, 97)
ok(val(4, 8, 17) == val(4, 9, 7) == val(4, 0, 97) == 497, "ex8 valeurs")
rang_("en9", 4, 7, 0)
tab_("ex9_q1", 470)
rang_("ex9_q3", 4, 0, 7)
rang_("ex9_q4", 0, 40, 7)
ok(val(4, 7, 0) == 470 and val(4, 0, 7) == val(0, 40, 7) == val(3, 10, 7) == 407, "ex9 valeurs")
rang_("en10", 1, 24, 15)
rang_("ex10_q1", 24)
rang_("ex10_q3", 1, 24, 15, 3, 5, 5)
rang_("ex10_q4", 2, 15, 5)
ok(val(1, 24, 15) == val(3, 5, 5) == val(2, 15, 5) == 355 and val(0, 35, 5) == 355, "ex10 valeurs")
ok("100 + 240 + 15 = 355" in F_["ex10_q2"], "ex10 : addition")

# ---------------------------------------------------------------- énoncés sans réponse
for nom_, interdit_ in (("en1", "{416}"), ("en2", "{627}"), ("en3", "{280}"), ("en4", "{30}"), ("en5", "{304}"),
                        ("en6", "{58}"), ("en7", "{13}"), ("en8", "{497}"), ("en9", "{470}"), ("en10", "{3}")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
