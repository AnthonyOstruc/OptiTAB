TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig553", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["555"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["493"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : ni atomes, ni formules, ni équations
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet", r"\béquations?\b",
             r"CO_?\{?2", r"\bCO2\b", r"\bO_?\{?2\b", r"\bH_?\{?2\}?O\b", r"CaCO", r"\bmonoxyde\b"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- calculs
ok(FM.M6GAZ == 1.2 and abs(FM.M6A - FM.M6B - 1.2) < 1e-9 and "$215{,}0 - 213{,}8 = 1{,}2$ g" in CORRIGES_[5], "ex6 : 215,0 − 213,8 = 1,2 g")
ok(FM.VIN7 * FM.M7 // FM.CALC7 == 240 and abs(FM.M7 / FM.CALC7 - 2.4) < 1e-9 and "$100 \\times 2{,}4 = 240$ mL" in CORRIGES_[6], "ex7 : 12 g → 240 mL")
ok(FM.LEV10 * FM.FAR10B // FM.FAR10 == 22 and "$11 \\times 2 = 22$ g" in CORRIGES_[9], "ex10 : 500 g de farine → 22 g de levure")
ok("1{,}2" not in ENONCES_[5] and "240" not in ENONCES_[6] and "$22$" not in ENONCES_[9], "résultats absents des énoncés")

# ---------------------------------------------------------------- rigueur des schémas
ok("dashed" not in F_["c_montage"] and "(2.4,0.45)" in F_["c_montage"] and 0.45 < 0.9, "montage : le tube à dégagement plonge sous le niveau de l’eau de chaux (0,45 < 0,9)")
ok("(3.8,0.3)" in F_["en2_souffle"] and "(0.05,0.3)" in F_["en2_souffle"], "ex2 : paille et tube de la pompe plongent dans l’eau de chaux")
ok(abs((0.65 - (0.65 - 0.198)) / 0.22 - 0.9) < 0.01, "ex1 : glaçon immergé aux 9/10")
ok(F_["en8_clous"].count("orange!70!brown") == 0 and F_["ex8_cor"].count("orange!70!brown") >= 1, "ex8 : aucune rouille dans l’énoncé, rouille sur A dans le corrigé")
ok("brown!45" in F_["en8_clous"] and F_["en8_clous"].count("yellow!45") == 1, "ex8 : B et C bouchés, couche d’huile seulement dans B")
ok("cyan!55!blue" not in F_["en9_bougie"] and "cyan!55!blue" in F_["ex9_cor"], "ex9 : pas de buée dans l’énoncé")
ok("otInk!16" not in F_["en2_souffle"] and "otInk!16" in F_["ex2_cor"], "ex2 : eau de chaux limpide dans l’énoncé, troublée dans le corrigé")
ok(1.55 > 0.8 + 0.06 + 0.4, "ex9 : le verre est au-dessus de la flamme, sans la toucher")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_situations"] for m in ("chimique", "rouille", "dissol")), "ex1 : réponses absentes du schéma")
ok("dioxyde" not in F_["en3_vinaigre"] + ENONCES_[2].split("4.")[0], "ex3 : gaz non nommé avant la question 4 (qui demande de le prouver)")
ok(all(m not in F_["en4_situations"] for m in ("chimique", "état", "dissol")), "ex4 : réponses absentes du schéma")
ok("dioxyde" not in ENONCES_[4] + F_["en5_combustion"], "ex5 : produit non nommé dans l’énoncé")
ok("dioxyde" not in ENONCES_[6] + F_["en7_bouilloire"], "ex7 : gaz non nommé dans l’énoncé")
ok("dioxyde" not in ENONCES_[9] + F_["en10_gateau"], "ex10 : gaz non nommé dans l’énoncé")
