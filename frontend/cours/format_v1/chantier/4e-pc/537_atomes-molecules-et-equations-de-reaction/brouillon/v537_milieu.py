TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig537", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for bloc_ in EXOS.split("\n===\n"):
    if "Id: " not in bloc_:
        continue
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(PLAN_["exercices"][id_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in PLAN_["exercices"].values() for n in v), "texte de remplacement pour chaque figure")
ok(all(n in PLAN_["alt"] for v in PLAN_["cours"].values() for n in v), "texte de remplacement pour chaque figure du cours")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- équations du texte : toutes ajustées, sauf les contre-exemples
def eq_txt_(e):
    e = e.replace(r"\rightarrow", "->").replace(r"\,", " ").replace("_", "").replace("{", "").replace("}", "")
    return " ".join(e.split())


EQS_TXT_ = [eq_txt_(e) for e in re.findall(r"\$\\mathrm\{([^$]*?\\rightarrow[^$]*?)\}\$", TOUT)]
FAUSSES_ = {"CH4 + O2 -> CO2 + H2O", "CH4 + 2 O2 -> CO2 + H2O", "H2 + O2 -> H2O"}
ok(len(EQS_TXT_) >= 12, f"équations repérées dans le texte ({len(EQS_TXT_)})")
for e_ in EQS_TXT_:
    if e_ in FAUSSES_:
        ok(not bilan(e_), f"contre-exemple bien non ajusté : {e_}")
    else:
        ok(bilan(e_), f"équation non ajustée dans le texte : {e_}")
ok(FAUSSES_ <= set(EQS_TXT_), "les trois contre-exemples sont bien présents")
for e_ in ("2 N2O -> 2 N2 + O2", "N2 + 3 H2 -> 2 NH3", "2 H2 + O2 -> 2 H2O", "C + O2 -> CO2",
           "2 CH4 + 4 O2 -> 2 CO2 + 4 H2O"):
    ok(bilan(e_), f"équation {e_}")


# ---------------------------------------------------------------- équations dessinées : ajustées (sauf ex7_cor2)
def membre_fig_(liste):
    c_ = Counter()
    for k_, m_ in liste:
        for el_, n_ in FM.compte([m_]).items():
            c_[el_] += k_ * n_
    return c_


for g_, d_, cg_, cd_ in FM.EQS:
    ok(membre_fig_(g_) == cg_ and membre_fig_(d_) == cd_, "décompte des boules = coefficients × indices")
    if (g_, d_) == FM.EQ_FAUX:
        ok(cg_ != cd_, "ex7_cor2 : l’équation fausse est bien non ajustée")
    else:
        ok(cg_ == cd_, f"équation dessinée non ajustée : {g_} -> {d_}")
ok(len(FM.EQS) >= 10, "équations dessinées")
cg_, cd_ = membre_fig_(FM.EQ_FAUX[0]), membre_fig_(FM.EQ_FAUX[1])
ok((cg_["H"], cg_["O"], cd_["H"], cd_["O"]) == (4, 2, 2, 3), "ex7 : 4 H, 2 O à gauche ; 2 H, 3 O à droite")
ok("$4$ H à gauche mais $2$ à droite, $2$ O à gauche mais $3$ à droite" in EXOS, "ex7 : décompte écrit")

# ---------------------------------------------------------------- formules et nombres d’atomes
for f_, n_ in (("H2O", 3), ("CO2", 3), ("CH4", 5), ("N2O", 3), ("NH3", 4), ("C3H8", 11)):
    ok(sum(FM.compte([f_]).values()) == n_, f"{f_} : {n_} atomes (modèle)")
    ok(FM.nb_atomes(f_) == n_, f"{f_} : {n_} atomes (formule)")
ok([FM.nb_atomes(f) for _, f in FM.FORM4] == [11, 9, 24, 24], "ex4 : 11, 9, 24, 24 atomes")
ok(sorted(FM.FORM4, key=lambda t: FM.nb_atomes(t[1]))[0][0] == "éthanol", "ex4 : l’éthanol est la plus petite")
ok(FM.COMPTES["propane"] == {"C": 3, "H": 8}, "ex4_cor : 3 C et 8 H dessinés")
ok("$3 + 8 = 11$" in EXOS, "ex4 : 11 atomes écrits")

# ex1 : le méthane a le plus d’atomes
ok(max(FM.MOD1, key=lambda t: sum(FM.compte([t[1]]).values()))[1] == "CH4", "ex1 : le méthane est la plus grosse molécule")
ok("modèle A" in FM.FIGURES["en1_modeles"] and "méthane" not in FM.FIGURES["en1_modeles"], "ex1 : noms absents de l’énoncé")
ok("méthane" in FM.FIGURES["ex1_cor"], "ex1 : noms dans le corrigé")

# ex2 : surlignage
ok(set(FM.SUR2) <= {s for l in FM.TABLEAU for s in l}, "ex2 : symboles surlignés présents")
ok("yellow" not in FM.FIGURES["en2_tableau"] and "yellow" in FM.FIGURES["ex2_cor"], "ex2 : réponses absentes de l’énoncé")

# ex3 : la boîte de modèles
ok(FM.KIT3 == {"H": 4, "C": 2, "O": 4}, "ex3 : contenu de la boîte")
ok(FM.COMPTES["ex3_cor"] == {"C": 2, "O": 4, "H": 4}, "ex3 : 2 CO2 + 2 H2 utilisent toute la boîte")
ok(FM.KIT3["H"] < 2 * 4, "ex3 : 2 molécules de méthane demanderaient 8 H")

# ---------------------------------------------------------------- masses
ok(12 + 32 == 44, "cours/ex5 : 44 g")
ok(4 + 32 == 36, "ex6 : 36 g")
ok(16 + 64 == 44 + 36 == 80, "cours : combustion du méthane en grammes")
ok(16 * 4 == 64 and 2 * 32 == 64 and 2 * 18 == 36, "cours : 16 g de méthane avec 64 g de dioxygène")
ok(88 - 56 == 32 and 2 * 44 == 88 and 2 * 28 == 56, "ex9 : 32 g de dioxygène")
ok(28 + 6 == 34 and 3 * 2 == 6 and 2 * 17 == 34, "ex10 : 34 g d’ammoniac")
ok("$12 + 32 = 44$" in COURS and "$16 + 64 = 80$" in COURS and "$44 + 36 = 80$" in COURS, "cours : masses écrites")
ok("$m = 88 - 56 = 32$" in EXOS and "$28 + 6 = 34$" in EXOS, "ex9/ex10 : calculs écrits")
egal(1e-3 / 1e-10, 1e7, 0, "cours : 10 millions d’atomes sur 1 mm")
for nom_, (r_, p_) in (("ex5_cor2", ((12, 32), 44)), ("ex6_cor2", ((4, 32), 36)), ("ex10_cor2", ((28, 6), 34))):
    ok(f"${' + '.join(map(str, r_))} = {sum(r_)}$" in FM.FIGURES[nom_] and sum(r_) == p_, f"{nom_} : masses de la figure")

# ---------------------------------------------------------------- ex8 : le mélange
av_, ap_ = FM.COMPTES["ex8"]
ok(av_ == ap_ == {"C": 2, "H": 8, "O": 10}, "ex8 : 2 C, 8 H, 10 O avant comme après")
ok(sum(av_.values()) == 20 and len(FM.AVANT8) == len(FM.APRES8) == 7, "ex8 : 20 atomes, 7 molécules")
ok(FM.AVANT8.count("CH4") == 2 and FM.AVANT8.count("O2") == 5, "ex8 : 2 CH4 et 5 O2 au départ")
ok(FM.APRES8.count("CO2") == 2 and FM.APRES8.count("H2O") == 4 and FM.APRES8.count("O2") == 5 - 2 * 2, "ex8 : 1 O2 en excès")
ok("$2 \\times 2 + 4 + 2 = 10$" in EXOS and "$5 - 4 = 1$" in EXOS, "ex8 : calculs écrits")
ok("C, " not in FM.FIGURES["en8_melange"] and "excès" in FM.FIGURES["ex8_cor2"], "ex8 : décompte absent de l’énoncé")
ok(len(set(FM.POS8)) == 7, "ex8 : sept positions distinctes")

# ---------------------------------------------------------------- ex9 / ex10 : réponses absentes des énoncés
ok("atomes" not in FM.FIGURES["en9_cartouche"] and "N_" not in FM.FIGURES["en9_cartouche"] and "N}_" not in FM.FIGURES["en9_cartouche"], "ex9 : formule absente de l’énoncé")
ok("legV" not in FM.FIGURES["en10_ammoniac"] and "legV" in FM.FIGURES["ex10_cor"], "ex10 : décompte absent de l’énoncé")
ok("legV" not in FM.FIGURES["en5_carbone"] and "legV" not in FM.FIGURES["en6_fusee"], "ex5/ex6 : décompte absent de l’énoncé")
ok(3 * 5 == 15 and 15 * 2 == 30 == 10 * 3, "ex10 : 15 molécules de dihydrogène")
ok("$3 \\times 5 = 15$" in EXOS, "ex10 : 15 écrit")

# ---------------------------------------------------------------- figures du cours
ok(FM.COMPTES["c_masse"][0] == FM.COMPTES["c_masse"][1], "cours : mêmes atomes avant et après")
ok(len(PLAN_["cours"]["539"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["477"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
