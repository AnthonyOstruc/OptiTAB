TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig545", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["547"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["485"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


# ---------------------------------------------------------------- cours
ok(FM.I_A > FM.I_B and "$0{,}30$ A" in COURS and "$0{,}12$ A" in COURS, "cours : la résistance diminue l’intensité (0,30 → 0,12 A)")
ok(proche_(220 * 0.020, 4.4) and "$U = 220 \\times 0{,}020 = 4{,}4$ V" in COURS, "cours : 220 × 0,020 = 4,4 V")
ok(proche_(6.0 / 150, 0.040) and "$I = 6{,}0 \\div 150 = 0{,}040$ A" in COURS, "cours : 6,0 ÷ 150 = 0,040 A")
ok(proche_(9.0 / 0.045, 200) and "$R = 9{,}0 \\div 0{,}045 = 200~\\Omega$" in COURS, "cours : 9,0 ÷ 0,045 = 200 Ω")
ok(proche_(4.5 - 3.0, 1.5) and proche_(1.5 / 0.20, 7.5) and "$R = 1{,}5 \\div 0{,}20 = 7{,}5~\\Omega$" in COURS, "cours : lampe adaptée, 7,5 Ω")
ok(proche_(3.0 / 0.030, 100) and all(proche_(u, FM.R_C * i / 1000) for i, u in FM.PTS_C), "cours : caractéristique de 100 Ω")
ok(220 * 20 == 4400, "cours : contre-exemple 220 × 20 = 4 400")
ok(proche_(4.7 * 1000, 4700) and proche_(2200 / 1000, 2.2) and proche_(0.5 * 1e6, 500000), "cours : conversions")
# code des couleurs : rouge (2), rouge (2), marron (× 10) = 220 Ω ; jaune (4), violet (7), marron (× 10) = 470 Ω
CODE_ = {"rouge": 2, "jaune": 4, "violet": 7}
ok((CODE_["rouge"] * 10 + CODE_["rouge"]) * 10 == 220 and "0{,}220" in FM.FIGURES["c_ohmmetre"], "c_ohmmetre : anneaux et affichage = 220 Ω")
ok(FM.BANDES2[:3] == ("jaune", "violet", "brun") and (CODE_["jaune"] * 10 + CODE_["violet"]) * 10 == 470, "ex2 : anneaux = 470 Ω")

# ---------------------------------------------------------------- exercices
ok(FM.I1_A > FM.I1_B and proche_(FM.I1_A - FM.I1_B, 0.12), "ex1 : 0,30 − 0,18 = 0,12 A")
ok("otOrange" not in FM.FIGURES["en1_circuits"], "ex1 : lampes non allumées dans l’énoncé")
ok(proche_(0.470 * 1000, 470) and proche_(4.7 * 1000, 4700) and proche_(2200 / 1000, 2.2), "ex2 : 470 Ω, 4 700 Ω, 2,2 kΩ")
ok("470~" not in FM.FIGURES["en2_ohmmetre"], "ex2 : réponse absente de l’énoncé")
ok(proche_(FM.R4 * FM.I4, 4.4) and proche_(FM.R4 * 0.030, 6.6) and proche_(5.5 / FM.R4, 0.025), "ex4 : 4,4 V ; 6,6 V ; 25 mA")
ok(proche_(6.6 / 4.4, 1.5), "ex4 : rapport 1,5")
ok("4{,}40" not in FM.FIGURES["en4_montage"] and "?" in FM.FIGURES["en4_montage"], "ex4 : réponse absente de l’énoncé")
ok(proche_(FM.U5 / FM.I5, 120) and proche_(FM.U5 / FM.I5b, 500) and proche_(6.0 / 0.12, 50) and proche_(6.0 / 50.0, 0.12), "ex5 : 120 Ω, 500 Ω et erreurs")
ok("120~" not in FM.FIGURES["en5_mesures"], "ex5 : réponse absente de l’énoncé")
ok(all(proche_(u, FM.R6 * i / 1000) for i, u in FM.PTS6) and proche_(3.0 / 0.020, 150) and proche_(4.5 / 0.030, 150), "ex6 : 150 Ω")
ok(proche_(FM.R6 * 0.060, 9.0) and proche_(3.0 / 20, 0.15), "ex6 : 9,0 V et erreur 0,15")
ok("dashed" not in FM.FIGURES["en6_graphe"], "ex6 : pas de lecture dans l’énoncé")
UR7_ = FM.U7_G - FM.U7_D
ok(proche_(UR7_, 2.5) and proche_(UR7_ / FM.I7_D, 125) and proche_(FM.U7_G / FM.I7_D, 225), "ex7 : 2,5 V ; 125 Ω ; erreur 225 Ω")
ok(proche_(UR7_ / 100, 0.025) and round(UR7_ / 150 * 1000) == 17 and UR7_ / 150 < FM.I7_D < UR7_ / 100, "ex7 : 25 mA et 17 mA")
ok("2{,}5" not in FM.FIGURES["en7_del"], "ex7 : réponse absente de l’énoncé")
ok(all(proche_(u / (i / 1000), FM.R8) for u, i in FM.MES8 if i), "ex8 : U ÷ I = 100 Ω pour chaque mesure")
ok(proche_(9.0 / FM.R8, 0.090) and proche_(3.0 / 30, 0.1) and proche_(9.0 / 6.0, 1.5), "ex8 : 90 mA")
ok("100~" not in FM.FIGURES["en8_tableau"], "ex8 : réponse absente de l’énoncé")
ok(proche_(FM.U9 / FM.R9, 5) and proche_(FM.R9 / FM.U9, 0.2) and 3 * 5 < FM.DISJ9 < 4 * 5, "ex9 : 5 A ; 15 A < 16 A < 20 A")
ok("5$ A" not in FM.FIGURES["en9_radiateur"], "ex9 : réponse absente de l’énoncé")
ok(proche_(FM.U10 / FM.R10_M, 0.115) and proche_(FM.U10 / FM.R10_S, 0.0046), "ex10 : 115 mA et 4,6 mA")
ok(proche_(115 / 4.6, 25) and 3.5 < 115 / FM.SEUIL10 < 4, "ex10 : 25 fois plus ; presque 4 fois le seuil")
ok("115$" not in FM.FIGURES["en10_danger"], "ex10 : réponse absente de l’énoncé")
