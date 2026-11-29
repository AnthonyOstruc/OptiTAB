TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig536", ICI / "figures" / "figures.py")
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
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok(re.search(r"\b(O_?\{?2|CO_?\{?2|H_?\{?2O|Fe)\b", TOUT) is None, "pas de formules chimiques (atomes au chapitre suivant)")
ok("bûchette incandescente" in COURS and "eau de chaux" in COURS and "sulfate de cuivre anhydre" in COURS, "cours : les trois tests")

# ---------------------------------------------------------------- cours
egal(FM.M_OUVERT_AV_C - FM.M_OUVERT_AP_C, 1.3, 1, "cours : 1,3 g échappé")
ok("$312{,}4$ g" in COURS and "$268{,}5 - 267{,}2 = 1{,}3$" in COURS, "cours : masses écrites")

# ---------------------------------------------------------------- figures : réponses absentes des énoncés
ok("physique" not in FM.FIGURES["en1_situations"] and "chimique" in FM.FIGURES["ex1_cor"], "ex1 : classement absent de l’énoncé")
ok("dioxygène" not in FM.FIGURES["en2_tests"] and "dioxygène" in FM.FIGURES["ex2_cor"], "ex2 : conclusions absentes de l’énoncé")
ok("? g" in FM.FIGURES["en3_comprime"], "ex3 : masse finale absente de l’énoncé")
ok("pas de" not in FM.FIGURES["en4_tubes"] and "rouille}" in FM.FIGURES["ex4_cor"], "ex4 : résultat absent de l’énoncé")
ok("bleu" not in FM.FIGURES["en5_coupelles"] and "blue!55" not in FM.FIGURES["en5_coupelles"], "ex5 : couleurs absentes de l’énoncé")
ok("brown!70!orange" not in FM.FIGURES["en6_sucre"] and "brown!70!orange" in FM.FIGURES["ex6_cor"], "ex6 : caramel seulement dans le corrigé")
ok("buée" not in FM.FIGURES["en7_bougie"], "ex7 : buée non dessinée dans l’énoncé")
ok("sucre" not in FM.FIGURES["en10_poudres"] and "sucre" in FM.FIGURES["ex10_cor"], "ex10 : identités absentes de l’énoncé")

# ---------------------------------------------------------------- calculs
egal(152.0 - 151.2, 0.8, 1, "ex3 : 0,8 g")
egal(FM.M4_AP - FM.M4_AV, 0.62, 2, "ex4 : 0,62 g de dioxygène")
egal(FM.M6_EAU + FM.M6_SUCRE, 210.0, 1, "ex6 : 210,0 g")
egal(FM.M8_FERME - FM.M8_OUVERT, 1.3, 1, "ex8 : 1,3 g")
egal(1.3 / 1.8, 0.72, 2, "ex8 : 0,72 L")
egal(FM.V8_GAZ, 0.72, 2, "ex8 : volume de la figure")
egal(44 / 24.0, 1.8, 1, "ex8 : dioxyde de carbone 1,8 g/L à 20 °C")
egal(FM.M9_PATE - FM.M9_PAIN, 130, 0, "ex9 : 130 g")
ok("$720$ g" in FM.FIGURES["en9_pain"], "ex9 : masse du pain dans l’énoncé")
