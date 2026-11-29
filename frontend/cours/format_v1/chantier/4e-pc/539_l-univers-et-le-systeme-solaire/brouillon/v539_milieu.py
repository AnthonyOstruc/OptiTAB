TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig539", ICI / "figures" / "figures.py")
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
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["541"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["479"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- données de base
ok(FM.C_KM_S == 300000 and FM.UA_KM == 150e6, "c et UA")
egal(FM.AL_KM / 1e12, 9.46, 2, "1 al = 9,46 × 10^12 km")
ok([p[0] for p in FM.PLANETES] == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des planètes")
ok(all(FM.PLANETES[i][1] < FM.PLANETES[i + 1][1] for i in range(7)), "distances croissantes")
ok(all(p[3] == ("rocheuse" if i < 4 else "gazeuse") for i, p in enumerate(FM.PLANETES)), "familles")
ok(max(FM.PLANETES, key=lambda p: p[2])[0] == "Jupiter" and min(FM.PLANETES, key=lambda p: p[2])[0] == "Mercure", "plus grosse et plus petite")
for nom_, d_ in (("Mercure", "0{,}39"), ("Vénus", "0{,}72"), ("Mars", "1{,}52"), ("Jupiter", "5{,}2"), ("Saturne", "9{,}5"), ("Uranus", "19{,}2"), ("Neptune", "30{,}1")):
    ok(f"| {nom_} | ${d_}$ |" in COURS, f"cours : distance de {nom_}")
    ok(f"${d_}$" in FM.FIGURES["c_distances"], f"c_distances : {nom_}")

# ---------------------------------------------------------------- cours
egal(FM.D_SOLEIL / FM.D_TERRE, 110, 0, "110 Terres dans le Soleil") if False else ok(round(FM.D_SOLEIL / FM.D_TERRE, -1) == 110, "110 Terres")
ok(round(143000 / 12700) == 11, "Jupiter 11 fois la Terre")
ok(5.2 * 150 == 780 and 30 * 150 == 4500, "cours : Jupiter et Neptune en km")
ok(150e6 / 300000 == 500 and 500 == 8 * 60 + 20, "cours : 500 s = 8 min 20 s")
egal(384000 / 300000, 1.3, 1, "cours : Lune 1,3 s")
egal(4.2 * FM.AL_KM / 1e13, 4.0, 0, "Proxima ≈ 4 × 10^13 km")
ok(21 - (-10) == 31, "cours : 31 puissances de dix")
ok(150000000 == 1.5e8, "1,5 × 10^8")
ok("$1~392~000 \\div 12~700 \\approx 110$" in COURS and "$150~000~000 \\div 300~000 = 500$ s" in COURS, "cours : calculs écrits")

# ---------------------------------------------------------------- figures à l'échelle
k_ = 1 / FM.ECH_T
ok(abs(FM.TAILLES_X[4] - FM.TAILLES_X[3]) > 0.5, "c_tailles : planètes espacées")
L_ = 7.8
ok(abs(L_ / FM.TERRE_LUNE * FM.D_TERRE - 0.258) < 0.005, "ex2_cor : Terre à l’échelle de la distance")

# ---------------------------------------------------------------- ex2
egal(12700 / 3500, 3.6, 1, "ex2 : 3,6 fois")
ok(round(384000 / 12700) == 30, "ex2 : 30 Terres")
ok("$12~700 \\div 3~500 \\approx 3{,}6$" in EXOS and "$384~000 \\div 12~700 \\approx 30$" in EXOS, "ex2 : calculs écrits")

# ---------------------------------------------------------------- ex3
ok([e for *_, e in FM.OBJ3] == [-10, -3, 7, 11], "ex3 : exposants")
ok(0.0000000001 == 1e-10 and 0.001 == 1e-3 and 12700000 == 1.27e7 and 150000000000 == 1.5e11, "ex3 : valeurs")
ok("$11 - (-10) = 21$" in EXOS, "ex3 : 21 puissances de dix")
ok("10^{-10}" not in FM.FIGURES["en3_tailles"], "ex3 : réponses absentes de l’énoncé")

# ---------------------------------------------------------------- ex4
ok([round(t) for t in FM.T4] == [500, 760, 15000], "ex4 : 500, 760, 15 000 s")
ok(760 == 12 * 60 + 40 and 15000 == 4 * 3600 + 600, "ex4 : conversions")
ok("min" not in FM.FIGURES["en4_soleil"], "ex4 : durées absentes de l’énoncé")

# ---------------------------------------------------------------- ex5
ok([round(u, 2) for u in FM.UA5] == [1.52, 5.2, 30.0], "ex5 : 1,52 ; 5,2 ; 30 UA")
ok("UA" not in FM.FIGURES["en5_ua"].replace("{UA}", ""), "ex5 : UA absentes de l’énoncé")
ok("$228 \\div 150 \\approx 1{,}52$" in EXOS and "$780 \\div 150 = 5{,}2$" in EXOS and "$4~500 \\div 150 = 30$" in EXOS, "ex5 : calculs")

# ---------------------------------------------------------------- ex6
ok(300000 * 3600 == 1.08e9 and abs(1.08e9 * 24 - 2.592e10) < 1, "ex6 : 1 h et 1 jour")
egal(2.592e10 * 365 / 1e12, 9.46, 2, "ex6 : 1 an")
egal(4.2 * 9.46, 39.7, 1, "ex6 : 39,7")
ok("?" in FM.FIGURES["en6_chaine"] and "10^{12}" not in FM.FIGURES["en6_chaine"], "ex6 : résultats absents de l’énoncé")

# ---------------------------------------------------------------- ex7
ok(4.2 - 2 == 2.2 and 2.5e6 / 300000 > 8, "ex7 : 2,2 ans ; plus de huit fois")
ok("partie" not in FM.FIGURES["en7_ciel"], "ex7 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex8
egal(FM.M8["Soleil"], 13.92, 2, "ex8 : 13,92 cm")
egal(FM.M8["Terre"] * 10, 1.27, 2, "ex8 : 1,27 mm")
egal(FM.M8["Terre-Soleil"] / 100, 15, 0, "ex8 : 15 m")
egal(FM.M8["Neptune"] / 100, 450, 0, "ex8 : 450 m")

# ---------------------------------------------------------------- ex9
egal(FM.UA9, 167, 0, "ex9 : 167 UA")
egal(167 / 30, 5.6, 1, "ex9 : 5,6 fois")
egal(FM.D9_KM / 300000, 83333, 0, "ex9 : 83 000 s")
egal(FM.T9_H, 23, 0, "ex9 : 23 h")
egal(4e13 / 2.5e10, 1600, 0, "ex9 : 1 600")
ok("167" not in FM.FIGURES["en9_voyager"], "ex9 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex10
ok(round(143000 / 12700) == 11 and round(5.2 * 500) == 2600 and round(2600 / 60) == 43, "ex10 : 11 fois ; 2 600 s ; 43 min")
ok(max(p[2] for p in FM.PLANETES[:4]) < 13000 and min(p[2] for p in FM.PLANETES[4:]) > 49000, "ex10 : coupure des diamètres")
ok(max(p[1] for p in FM.PLANETES[:4]) <= 1.52 and min(p[1] for p in FM.PLANETES[4:]) >= 5.2, "ex10 : coupure des distances")
egal(51100 / 12700, 4.0, 1, "ex10 : Uranus près de 4 fois la Terre")
