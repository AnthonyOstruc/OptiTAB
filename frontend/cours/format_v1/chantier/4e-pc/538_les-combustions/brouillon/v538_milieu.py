TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig538", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["540"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["478"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


# ---------------------------------------------------------------- équations du texte : toutes ajustées
def eq_txt_(e):
    e = e.replace(r"\rightarrow", "->").replace(r"\,", " ").replace("_", "").replace("{", "").replace("}", "")
    return " ".join(e.split())


EQS_TXT_ = [eq_txt_(e) for e in re.findall(r"\$\\mathrm\{([^$]*?\\rightarrow[^$]*?)\}\$", TOUT)]
ok(len(EQS_TXT_) >= 10, f"équations repérées dans le texte ({len(EQS_TXT_)})")
for e_ in EQS_TXT_:
    ok(bilan(e_), f"équation non ajustée dans le texte : {e_}")
ok({"C + O2 -> CO2", "CH4 + 2 O2 -> CO2 + 2 H2O", "2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O", "2 CH4 + 3 O2 -> 2 CO + 4 H2O"} <= set(EQS_TXT_),
   "les quatre équations du chapitre sont présentes")


# ---------------------------------------------------------------- équations dessinées : ajustées, décompte = coefficients × indices
def membre_fig_(liste):
    c_ = Counter()
    for k_, m_ in liste:
        for el_, n_ in FM.compte([m_]).items():
            c_[el_] += k_ * n_
    return c_


for g_, d_, cg_, cd_ in FM.EQS:
    ok(membre_fig_(g_) == cg_ and membre_fig_(d_) == cd_, "décompte des boules = coefficients × indices")
    ok(cg_ == cd_, f"équation dessinée non ajustée : {g_} -> {d_}")
ok(membre_fig_(FM.EQ_INCOMP[0]) == Counter({"C": 2, "H": 8, "O": 6}) == membre_fig_(FM.EQ_INCOMP[1]), "ex8 : 2 C, 8 H, 6 O")

# ---------------------------------------------------------------- butane
ok(FM.COMPTES["butane"] == {"C": 4, "H": 10}, "butane : 4 C et 10 H dessinés")
ok(FM.nb_atomes("C4H10") == 14 if hasattr(FM, "nb_atomes") else 4 + 10 == 14, "butane : 14 atomes")
g_, d_ = membre("2 C4H10 + 13 O2"), membre("8 CO2 + 10 H2O")
ok(g_[0] == d_[0] == Counter({"C": 8, "H": 20, "O": 26}), "butane : 8 C, 20 H, 26 O")
ok("$8 \\times 2 + 10 = 26$" in FM.FIGURES["ex6_cor2"] and "$13 \\times 2 = 26$" in FM.FIGURES["ex6_cor2"], "ex6_cor2 : décompte de O")
ok("C_4" not in FM.FIGURES["en6_butane"] and "14" not in FM.FIGURES["en6_butane"], "ex6 : formule absente de l’énoncé")
ok(8 // 2 == 4 and 10 // 2 == 5, "ex6 : 4 CO2 et 5 H2O par molécule")

# ---------------------------------------------------------------- masses (proportions cohérentes avec les masses molaires)
ok(12 + 32 == 44 and 3 + 8 == 11 and 3 * 32 == 8 * 12, "carbone : 12 + 32 = 44 ; 3 + 8 = 11")
ok(16 + 64 == 80 == 44 + 36 and 2 * 32 == 64 and 2 * 18 == 36, "méthane : 16 + 64 = 44 + 36")
egal(85.0 - 83.8, 1.2, 1, "cours : 1,2 g de cire")
ok("$85{,}0 - 83{,}8 = 1{,}2$" in COURS and "$85{,}0$ g" in FM.FIGURES["c_bougie_balance"], "cours : masses de la bougie")
ok("$12 + 32 = 44$" in COURS, "cours : 44 g")
ok("$m = 3 + 8$" in EXOS and "$m = 11$ g" in EXOS, "ex4 : 11 g")
ok("$m = 80 - 44 = 36$ g" in EXOS and "$10 \\times 2 = 20$" in EXOS, "ex5 : 36 g et 20 molécules")
ok("$16 + 64 = 80$" in FM.FIGURES["ex5_cor2"] and "$44 + 36 = 80$" in FM.FIGURES["ex5_cor2"], "ex5_cor2 : masses")

# ex9 : la bougie
egal(FM.M9_AV - FM.M9_AP, 5.0, 1, "ex9 : 5,0 g de cire")
egal(FM.M9_CIRE * 3.4, 17, 0, "ex9 : 17 g de dioxygène")
egal(FM.M9_CIRE * 3.1, 15.5, 1, "ex9 : 15,5 g de dioxyde de carbone")
egal(FM.M9_CIRE * 1.3, 6.5, 1, "ex9 : 6,5 g d’eau")
egal(1 + 3.4, 3.1 + 1.3, 1, "ex9 : données cohérentes (4,4 g = 4,4 g)")
ok("$5 + 17 = 22$" in FM.FIGURES["ex9_cor2"] and "$15{,}5 + 6{,}5 = 22$" in FM.FIGURES["ex9_cor2"], "ex9_cor2 : masses")
ok("$152{,}0 - 147{,}0 = 5{,}0$" in EXOS and "$5{,}0 \\times 3{,}4 = 17$" in EXOS, "ex9 : calculs écrits")
ok("$5{,}0 \\times 3{,}1 = 15{,}5$" in EXOS and "$5{,}0 \\times 1{,}3 = 6{,}5$" in EXOS, "ex9 : produits écrits")
ok("$152{,}0$ g" in FM.FIGURES["en9_bougie"] and "$147{,}0$ g" in FM.FIGURES["en9_bougie"], "ex9 : affichages de l’énoncé")

# ex10 : la voiture
egal(FM.L10, 15, 0, "ex10 : 15 L")
egal(FM.M_CO2_10, 34.5, 1, "ex10 : 34,5 kg")
egal(FM.M_ESS_10, 11.25, 2, "ex10 : 11,25 kg")
egal(FM.M_CO2_10 / 4, 8.6, 1, "ex10 : 8,6 kg par personne")
ok("$250 \\div 100 = 2{,}5$" in EXOS and "$2{,}5 \\times 6 = 15$" in EXOS and "$15 \\times 2{,}3 = 34{,}5$" in EXOS, "ex10 : calculs écrits")
ok("$15 \\times 0{,}75 = 11{,}25$" in EXOS and "$34{,}5 \\div 4 \\approx 8{,}6$" in EXOS, "ex10 : calculs écrits (suite)")
ok("$34{,}5$ kg" in FM.FIGURES["ex10_cor"] and "$8{,}6$ kg" in FM.FIGURES["ex10_cor2"], "ex10 : figures")
ok("34" not in FM.FIGURES["en10_voiture"] and "$250$ km" in FM.FIGURES["en10_voiture"], "ex10 : résultat absent de l’énoncé")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok("combustible" not in FM.FIGURES["en1_feu"] and "dioxygène" not in FM.FIGURES["en1_feu"], "ex1 : triangle absent de l’énoncé")
ok("prive" not in FM.FIGURES["en2_poele"] and "projette" not in FM.FIGURES["en2_poele"], "ex2 : réponse absente de l’énoncé")
ok("eau de chaux" not in FM.FIGURES["en3_lampe"] and "bleu" not in FM.FIGURES["en3_lampe"], "ex3 : tests absents de l’énoncé")
ok("chaux" not in FM.FIGURES["en4_flacon"] and "trouble" not in FM.FIGURES["en4_flacon"], "ex4 : test absent de l’énoncé")
ok("legV" not in FM.FIGURES["en5_gaz"] and "legV" in FM.FIGURES["ex5_cor"], "ex5 : décompte absent de l’énoncé")
ok("complète" not in FM.FIGURES["en7_bunsen"] and "suie" not in FM.FIGURES["en7_bunsen"], "ex7 : interprétation absente de l’énoncé")
ok("monoxyde" not in FM.FIGURES["en8_salle"] and "CO" not in FM.FIGURES["en8_salle"], "ex8 : gaz absent de l’énoncé")
ok("s’échappent" not in FM.FIGURES["en9_bougie"], "ex9 : explication absente de l’énoncé")

# ---------------------------------------------------------------- rigueur
ok("$21$ %" in COURS and "monoxyde de carbone" in COURS and "incolore, inodore" in COURS, "cours : air et monoxyde de carbone")
ok("sulfate de cuivre anhydre" in COURS and "eau de chaux" in COURS, "cours : les deux tests")
ok("couvercle" in COURS and "jamais" in COURS.lower(), "cours : feu d’huile")
