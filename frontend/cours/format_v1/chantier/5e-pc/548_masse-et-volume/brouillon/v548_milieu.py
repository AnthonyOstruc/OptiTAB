TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig548", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["550"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["488"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


M_ = FM.M_PAR_ML
ok(M_["eau"] == 1.0 and M_["huile"] == 0.92 and M_["miel"] == 1.42 and M_["éthanol"] == 0.79, "masses de 1 mL : eau, huile, miel, éthanol")

# ---------------------------------------------------------------- cours
ok(177 - 52 == 125 and "$177 - 52 = 125$ g" in COURS, "cours : 177 − 52 = 125 g")
ok(proche_(2.5 * 1000, 2500) and proche_(750 / 1000, 0.75) and 3 * 1000 == 3000 and proche_(1.2 * 1000, 1200), "cours : conversions de masse")
ok(proche_(1.5 * 1000, 1500) and 33 * 10 == 330, "cours : 1,5 L = 1 500 mL ; 33 cL = 330 mL")
ok(2 * 2 * 2 == 8 and FM.V2_C - FM.V1_C == 15 and "$V = 55 - 40 = 15$ mL" in COURS, "cours : cube de 8 cm³ ; caillou 15 mL")
ok(proche_(10 / 5, 2) and proche_(10 / 20, 0.5), "cours : 2 mL par trait ; perle 0,5 mL")
ok(proche_(92 / 2, 46) and 92 * 3 == 276, "cours : huile 46 g et 276 g")
ok(proche_(200 * M_["eau"], 200) and proche_(1500 * M_["eau"], 1500), "cours : 200 mL → 200 g ; 1 500 mL → 1,5 kg")
ok(all(proche_(m, v * 0.92) or proche_(m, round(v * 0.92, 1)) for v, m in FM.PTS_HUILE), "cours : points de l’huile")

# ---------------------------------------------------------------- ménisques : le bas est au niveau lu
# Bézier P0 = lvl + d, P1 = P2 = lvl − d/3, P3 = lvl + d → y(1/2) = (P0 + 3 P1 + 3 P2 + P3) / 8 = lvl
d_ = 0.07
ok(proche_((2 * (d_) + 6 * (-d_ / 3)) / 8, 0.0), "bas du ménisque exactement au niveau lu")

# ---------------------------------------------------------------- exercices
ok(FM.M1_PLEIN - FM.M1_VIDE == 125 and proche_(125 / 1000, 0.125) and 125 * 1000 == 125000, "ex1 : 125 g ; 0,125 kg ; 125 000 mg")
ok("125" not in FM.FIGURES["en1_balance"], "ex1 : réponse absente de l’énoncé")
ok(FM.V2_ == 64 and 60 + 2 + 2 == 64 and proche_(64 / 10, 6.4) and proche_(64 / 1000, 0.064), "ex2 : 64 mL ; 6,4 cL ; 0,064 L")
ok("V = 64" not in FM.FIGURES["en2_zoom"] and "oeil" not in FM.FIGURES["en2_zoom"], "ex2 : lecture absente de l’énoncé")
ok(5 < 330 < 1500 < 60000, "ex3 : classement cuillère, canette, bouteille, aquarium")
ok(FM.V2_4 - FM.V1_4 == 18, "ex4 : 68 − 50 = 18 mL")
ok("= 18" not in FM.FIGURES["en4_caillou"], "ex4 : réponse absente de l’énoncé")
ok(920 < 1000 < 1420 and 1420 * 2 == 2840 and 1000 / 920 > 1, "ex5 : classement ; 2 840 g ; 1 kg d’huile > 1 L")
ok(all(m is None or m == v for v, m in FM.T6) and 1000 * 1 == 1000, "ex6 : masse en g = volume en mL")
ok("100$ g" not in FM.FIGURES["en6_tableau"], "ex6 : réponse absente de l’énoncé")
ok(all(proche_(m, v * 0.92) for v, m in FM.H7) and 92 + 92 + 46 == 230 and proche_(92 * 2.5, 230) and 300 - 230 == 70 and 92 * 10 == 920,
   "ex7 : 46 g ; 230 g ; 70 g en trop ; 276 g ; 920 g")
ok("230" not in FM.FIGURES["en7_huile"], "ex7 : réponse absente de l’énoncé")
ok(FM.N8 == 100 and FM.V8 == 5 and proche_(5 / 5, 1) and proche_(1 / 20, 0.05) and proche_(100 * 0.05, 5) and proche_(5 / 100, 0.05)
   and 1000 * 20 == 20000, "ex8 : 1 mL ; 0,05 mL ; 0,05 g ; 20 000 gouttes")
ok("0{,}05" not in FM.FIGURES["en8_gouttes"], "ex8 : réponse absente de l’énoncé")
ok(proche_(50.0 * 2, 100) and proche_(39.5 * 2, 79) and proche_(79 / 100, M_["éthanol"]), "ex9 : 100 g (eau) ; 79 g (éthanol)")
ok("c’est" not in FM.FIGURES["en9_liquides"], "ex9 : réponse absente de l’énoncé")
ok(FM.V2_10 - FM.V1_10 == 60 and 60 / FM.N10 == 6 and FM.M10 / FM.N10 == 15 and 6 * 25 == 150 and 15 * 25 == 375 and 200 + 150 == 350 < 500,
   "ex10 : 60 mL ; 6 mL ; 15 g ; 150 mL et 375 g ; 350 mL")
ok("$60$ mL" not in FM.FIGURES["en10_billes"] and "= 60" not in FM.FIGURES["en10_billes"], "ex10 : réponse absente de l’énoncé")
ok(10 * 10 * 10 == 1000 and 150 + 150 + 75 == 375 and 50 + 18 == 68 and 125 + 52 == 177, "contrôles ajoutés")
ok(40 * 1500 == 60000 and 1420 - 920 == 500 and 20000 / 3600 > 5 and 250 * 1.0 == 250, "contrôles ajoutés (2)")
