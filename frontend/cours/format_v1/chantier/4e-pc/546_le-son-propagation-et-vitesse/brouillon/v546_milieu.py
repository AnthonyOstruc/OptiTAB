TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig546", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["548"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["486"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


VA_, VE_, VS_ = FM.V_AIR, FM.V_EAU, FM.V_ACIER
ok((VA_, VE_, VS_) == (340, 1500, 5000), "vitesses retenues : 340, 1 500, 5 000 m/s")
ok(VA_ < VE_ < VS_, "le son est plus rapide dans l’eau et l’acier que dans l’air")

# ---------------------------------------------------------------- cours
ok(proche_(170 / VA_, 0.5) and "$t = 170 \\div 340 = 0{,}5$ s" in COURS, "cours : 170 ÷ 340 = 0,5 s")
ok(VA_ * 3 == 1020 and VA_ * 6 == 2040, "cours : 3 s ≈ 1 km ; 6 s → 2 040 m")
ok(proche_(VE_ * 0.080, 120) and proche_(120 / 2, 60), "cours : sonar 120 m puis 60 m")
ok(VA_ * 2 == 680 and VE_ * 2 == 3000, "cours : 680 m et 3 000 m en 2 s")
ok(proche_(1700 / VA_, 5), "cours : 1 700 ÷ 340 = 5 s")
ok(VA_ * 3 == 1020 and 1020 / 2 == 510, "cours : écho en montagne 510 m")
ok(proche_(8 / 2 ** 5, 0.25), "cours : 8 h divisé 5 fois par 2 = 15 min")
ok(300000000 / VA_ > 800000, "cours : lumière près d’un million de fois plus rapide")

# ---------------------------------------------------------------- exercices
ok([f for _, f in FM.SONS3] == [10, 440, 15000, 40000], "ex3 : fréquences")
ok(10 < 20 and 20 <= 440 <= 20000 and 20 <= 15000 <= 20000 and 40000 > 20000, "ex3 : A infrason, B et C audibles, D ultrason")
xs_ = [FM.x_freq(f) for _, f in FM.SONS3]
ok(xs_[0] < 1.4 < xs_[1] < xs_[2] < 5.6 < xs_[3], "ex3 : marques placées dans la bonne zone")
ok(proche_(VA_ * FM.T4, 1530) and proche_(1530 / 1000, 1.53) and proche_(FM.T4 / 3, 1.5), "ex4 : 1 530 m ; 1,5 km")
ok(proche_(VA_ / FM.T4, 75.5555555556, 1e-6) and VA_ * 4 == 1360, "ex4 : contrôles (environ 76 ; 1 360 m)")
ok("1~530" not in FM.FIGURES["en4_orage"], "ex4 : réponse absente de l’énoncé")
ok(proche_(FM.D5 / VA_, 0.5) and round(10 / VA_, 2) == 0.03 and proche_(0.5 - 0.03, 0.47), "ex5 : 0,5 s ; 0,03 s")
ok(proche_(FM.D5_EAU / VE_, 0.2) and round(FM.D5_EAU / VA_, 2) == 0.88 and FM.D5_EAU / VA_ / (FM.D5_EAU / VE_) > 4, "ex5 : 0,2 s ; 0,88 s")
ok("0{,}5" not in FM.FIGURES["en5_concert"], "ex5 : réponse absente de l’énoncé")
ok(proche_(FM.T6_ACIER, 0.2) and round(FM.T6_AIR, 2) == 2.94 and round(FM.T6_AIR - FM.T6_ACIER, 2) == 2.74, "ex6 : 0,20 s ; 2,94 s ; 2,74 s")
ok(proche_(VS_ / FM.D6, 5), "ex6 : erreur 5 s")
ok(VA_ * FM.T7 == 680 and VA_ * FM.T7 / 2 == 340, "ex7 : 680 m ; 340 m")
ok(proche_(VA_ * FM.T7b, 408) and proche_(VA_ * FM.T7b / 2, 204) and proche_(VA_ * 0.1, 34) and proche_(VA_ * 0.1 / 2, 17), "ex7 : 408 / 204 m ; 34 / 17 m")
ok("340" not in FM.FIGURES["en7_echo"], "ex7 : réponse absente de l’énoncé")
ok(proche_(VE_ * FM.T8, 120) and proche_(VE_ * FM.T8 / 2, 60) and proche_(VE_ * 0.040, 60), "ex8 : 120 m ; 60 m")
ok(proche_(VE_ * FM.T8b, 30) and proche_(VE_ * FM.T8b / 2, 15), "ex8 : 30 m ; 15 m")
ok(proche_(VA_ * FM.T8, 27.2) and proche_(VA_ * FM.T8 / 2, 13.6) and 60 / 13.6 > 4, "ex8 : erreur 13,6 m")
ok(proche_(VE_ * 0.80, 1200), "ex8 : erreur 1 200 m")
ok("$60$" not in FM.FIGURES["en8_sonar"] and "?" in FM.FIGURES["en8_sonar"], "ex8 : réponse absente de l’énoncé")
ok(VA_ * FM.T9a == 3060 and VA_ * FM.T9b == 1020 and 3060 - 1020 == 2040, "ex9 : 3 060 m ; 1 020 m ; 2 040 m")
ok(proche_(2040 / FM.DT9, 3.4) and round(3.4 * 3.6) == 12 and proche_(2040 / 10, 204), "ex9 : 3,4 m/s ; 12 km/h")
ok(proche_(3060 / 3e8, 1.02e-5, 1e-12) and round(3060 / 3e8, 5) == 0.00001, "ex9 : lumière 0,00001 s")
ok([v for v, _ in FM.EXPO] == [85, 88, 91, 94, 97, 100] and (100 - 85) / 3 == 5, "ex10 : 5 paliers de 3 dB")
ok(proche_(60 / 15, 4), "ex10 : 1 h = 4 fois 15 min")
ok(all(v > 85 for v, _ in FM.DB10[2:]) and all(v < 85 for v, _ in FM.DB10[:2]), "ex10 : classement des situations")
ok("danger" not in FM.FIGURES["en10_niveaux"] and "85" not in FM.FIGURES["en10_niveaux"], "ex10 : seuil absent du schéma d’énoncé")
ok("presque vide" not in FM.FIGURES["en2_cloche"], "ex2 : résultat absent de l’énoncé")
ok("vibre" not in FM.FIGURES["en1_sources"], "ex1 : réponse absente de l’énoncé")
ok(round(15000 / 440) == 34 and 340 - 204 == 136 and round(2.94 / 0.2) == 15, "contrôles ajoutés : 34 fois ; 136 m ; 15 fois")
