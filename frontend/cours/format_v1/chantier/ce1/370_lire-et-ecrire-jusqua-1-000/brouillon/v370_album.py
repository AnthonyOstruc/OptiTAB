TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig370", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

UNITES_ = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
           "treize", "quatorze", "quinze", "seize"]
DIZ_ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def moins_de_cent_(n):
    if n < 17:
        return UNITES_[n]
    if n < 20:
        return "dix-" + UNITES_[n - 10]
    d, u = divmod(n, 10)
    if d in DIZ_:
        return DIZ_[d] + ("" if u == 0 else "-et-un" if u == 1 else "-" + UNITES_[u])
    if d == 7:
        return "soixante-" + ("et-onze" if u == 1 else moins_de_cent_(10 + u))
    if d == 8:
        return "quatre-vingts" if u == 0 else "quatre-vingt-" + UNITES_[u]
    return "quatre-vingt-" + moins_de_cent_(10 + u)


def lettres_(n):
    """Orthographe rectifiée de 1990 (traits d’union partout), comme dans les programmes de l’école."""
    if n == 1000:
        return "mille"
    c, r = divmod(n, 100)
    if c == 0:
        return moins_de_cent_(r)
    debut = "cent" if c == 1 else UNITES_[c] + "-cent" + ("s" if r == 0 else "")
    return debut if r == 0 else debut + "-" + moins_de_cent_(r)


ok(lettres_(80) == "quatre-vingts" and lettres_(83) == "quatre-vingt-trois" and lettres_(200) == "deux-cents", "fonction lettres")
ok(lettres_(205) == "deux-cent-cinq" and lettres_(71) == "soixante-et-onze" and lettres_(91) == "quatre-vingt-onze", "fonction lettres 2")

# ---------------------------------------------------------------- chaque nombre écrit en lettres est juste
BAS_ = TOUT.lower()
for n_ in (368, 304, 200, 205, 80, 83, 325, 107, 460, 902, 180, 508, 790, 1000, 215, 381, 600, 427, 405, 614):
    ok(lettres_(n_) in BAS_, f"{n_} écrit « {lettres_(n_)} » quelque part")
for faux_ in ("quatre-vingts-un", "quatre-vingts-trois", "quatre-cents-vingt", "dix-cinq", "dix-quatre", "neuf-dix", "milles"):
    i_ = BAS_.find(faux_)
    while i_ != -1:
        ok(BAS_.rfind("«", 0, i_) > BAS_.rfind("»", 0, i_), f"« {faux_} » n’apparaît que cité comme erreur")
        i_ = BAS_.find(faux_, i_ + 1)

# ---------------------------------------------------------------- calculs du cours et des exercices
egal(300 + 60 + 8, 368, 0, "cours 368")
ok(FM.decomp(368) == (3, 6, 8) and FM.decomp(304) == (3, 0, 4), "cours décompositions")
ok("300 + 60 + 8 = 368" in FM.FIGURES["c_compter"], "cours : addition sur le schéma")
egal(10 * 100, 1000, 0, "10 centaines")
egal(325 + 10, 335, 0, "ex1 une barre de plus")
ok(FM.decomp(325) == (3, 2, 5), "ex1")
for n_, d_ in ((107, (1, 0, 7)), (460, (4, 6, 0)), (902, (9, 0, 2)), (427, (4, 2, 7)), (472, (4, 7, 2)), (405, (4, 0, 5)), (614, (6, 1, 4)), (604, (6, 0, 4))):
    ok(FM.decomp(n_) == d_, f"décomposition de {n_}")
egal(400 + 20 + 7, 427, 0, "ex7 stock A")
egal(400 + 70 + 2, 472, 0, "ex7 stock B")
egal(4 + 2 + 7, 13, 0, "ex7 erreur citée")
egal(10 * 10, 100, 0, "ex8 barres")
egal(1000 - 1, 999, 0, "ex5 avant 1 000")
egal(799 + 1, 800, 0, "ex5 après 799")
ok([397 + k for k in range(5)] == [397, 398, 399, 400, 401], "ex5 suite 1")
ok([598 + k for k in range(5)] == [598, 599, 600, 601, 602], "ex5 suite 2")
ok([250 + 100 * k for k in range(5)] == [250, 350, 450, 550, 650], "ex6 suite 1")
ok([125 + 100 * k for k in range(5)] == [125, 225, 325, 425, 525], "ex6 suite 2")
ok([125 + 100 * k for k in range(4)] == [125, 225, 325, 425], "cours de 100 en 100")

# ---------------------------------------------------------------- schémas : bonnes données, énoncés sans réponse
FIG_ = FM.FIGURES


def chiffres_tableau_(nom):
    import re
    return re.findall(r"\\node\[big[CDU]?,anchor=center\][^{]*\{(\d|\?)\}", FIG_[nom])


for nom_, n_ in (("c_tableau", 368), ("ex1_q2", 325), ("ex2_q1", 107), ("ex2_q2", 460), ("ex2_q3", 902), ("ex9_q2", 405),
                 ("ex10_q1", 614), ("ex10_q3", 604)):
    ok(chiffres_tableau_(nom_) == list(f"{n_:03d}"), f"{nom_} : tableau de {n_} ({chiffres_tableau_(nom_)})")
ok(FIG_["en1"].count("\\fill[colC!20]") == 3 and FIG_["en1"].count("\\fill[colD!18]") == 2 and FIG_["en1"].count("fill=colU!28") == 5, "en1 : 3 plaques, 2 barres, 5 cubes")
ok(FIG_["ex1_q4"].count("\\fill[colD!18]") == 3, "ex1 Q4 : 3 barres")
ok(FIG_["c_zero"].count("\\fill[colC!20]") == 3 and FIG_["c_zero"].count("\\fill[colD!18]") == 0 and FIG_["c_zero"].count("fill=colU!28") == 4, "cours : 3 plaques, 0 barre, 4 cubes")
ok(FIG_["ex9_q1"].count("\\fill[colC!20]") == 4 and FIG_["ex9_q1"].count("fill=colU!28") == 5, "ex9 : 4 plaques, 5 cubes")
ok(FIG_["en8"].count("\\fill[colC!20]") == 10 and FIG_["c_mille"].count("\\fill[colC!20]") == 10, "dix plaques")
ok(FIG_["c_compter"].count("\\fill[colC!20]") == 3 and FIG_["c_compter"].count("\\fill[colD!18]") == 6 and FIG_["c_compter"].count("fill=colU!28") == 8, "cours : 368")
ok(FIG_["en7"].count("{100}") == 8 and FIG_["en7"].count("{10}") == 9, "en7 : boîtes des deux stocks")
for nom_, interdit_ in (("en1", "325"), ("en2", "107"), ("en3", "quatre"), ("en4", "deux-cent"), ("en5", "399"), ("en6", "450"),
                        ("en7", "427"), ("en8", "1\\,000"), ("en9", "405"), ("en10", "614")):
    cle_ = interdit_ if interdit_[0].isalpha() else "{" + interdit_ + "}"
    ok(cle_ not in FIG_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")
