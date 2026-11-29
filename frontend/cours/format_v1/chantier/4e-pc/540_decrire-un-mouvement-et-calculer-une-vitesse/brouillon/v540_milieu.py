TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig540", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["542"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["480"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- cours
ok(30 / 1.5 == 20 and 100 / 12.5 == 8 and 90 * 2 == 180 and 150 / 100 == 1.5, "cours : exemples")
egal(10 * 3.6, 36, 0, "10 m/s = 36 km/h")
egal(72 / 3.6, 20, 0, "72 km/h = 20 m/s")
ok(45 / 60 == 0.75, "45 min = 0,75 h")
ok(15 / 10 == 1.5 and FM.FIGURES["c_graphe"].count("(10,15)") == 1, "c_graphe : 15 m en 10 s")
ok("$v = 30 \\div 1{,}5 = 20$ km/h" in COURS and "$v = 100 \\div 12{,}5 = 8$ m/s" in COURS, "cours : calculs écrits")

# chronophotographies : uniforme, accéléré, ralenti
d_ = lambda pos: [round(b - a, 6) for a, b in zip(pos, pos[1:])]
ok(len(set(d_(FM.CH_UNI))) == 1, "uniforme : écarts égaux")
ok(all(a < b for a, b in zip(d_(FM.CH_ACC), d_(FM.CH_ACC)[1:])), "accéléré : écarts croissants")
ok(all(a > b for a, b in zip(d_(FM.CH_RAL), d_(FM.CH_RAL)[1:])), "ralenti : écarts décroissants")
ok(min(d_(FM.CH_ACC) + d_(FM.CH_RAL)) >= 0.3, "points distincts (écart ≥ 0,3)")
ok("$0{,}3$ ; $0{,}5$ ; $0{,}7$ ; $0{,}9$ ; $1{,}1$ ; $1{,}3$" in EXOS and "$1{,}5$ ; $1{,}3$ ; $1{,}1$ ; $0{,}9$ ; $0{,}7$ ; $0{,}5$" in EXOS, "ex3 : écarts écrits")
ok("uniforme" not in FM.FIGURES["en3_chrono"], "ex3 : réponses absentes de l’énoncé")

# ---------------------------------------------------------------- ex1 / ex2
ok("immobile" not in FM.FIGURES["en1_bus"], "ex1 : réponse absente de l’énoncé")
ok("rectiligne" not in FM.FIGURES["en2_situations"] and "dashed" not in FM.FIGURES["en2_situations"], "ex2 : trajectoires absentes de l’énoncé")

# ---------------------------------------------------------------- ex4
ok(FM.V4_I == 4 and abs(FM.V4_I * 3.6 - 14.4) < 1e-9 and FM.V4_V == 20, "ex4 : 4 m/s, 14,4 km/h, 20 km/h")
egal(20 - 14.4, 5.6, 1, "ex4 : 5,6 km/h")

# ---------------------------------------------------------------- ex5
ok(300 * 2 == 600 and 300 * 1.5 == 450 and 750 / 250 == 3 and 750 / 300 == 2.5, "ex5 : distances et durées")
egal(300 / 3.6, 83.3, 1, "ex5 : 83,3 m/s")
egal(300 * 3.6, 1080, 0, "ex5 : erreur 1 080 m/s")

# ---------------------------------------------------------------- ex6
egal(FM.P6, 188.4, 1, "ex6 : 188,4 m")
egal(FM.P6 / FM.T6, 0.31, 2, "ex6 : 0,31 m/s")
ok("vitesse en A" not in FM.FIGURES["en6_roue"], "ex6 : vitesses absentes de l’énoncé")

# ---------------------------------------------------------------- ex7
ok((33 * 60 + 55) - (32 * 60 + 10) == FM.DT7 == 105, "ex7 : 105 s")
egal(FM.V7_MS, 25.7, 1, "ex7 : 25,7 m/s")
egal(FM.V7_KMH, 92.6, 1, "ex7 : 92,6 km/h")
egal(FM.V7_RET, 87.6, 1, "ex7 : 87,6 km/h")
ok(FM.V7_RET < FM.LIM7 < FM.V7_KMH, "ex7 : pas d’infraction après la marge")
egal(25.7 * 3.6, 92.5, 1, "ex7 : erreur d’arrondi 92,5")
egal(26 * 3.6, 93.6, 1, "ex7 : erreur d’arrondi 93,6")
ok("92" not in FM.FIGURES["en7_troncon"], "ex7 : résultat absent de l’énoncé")

# ---------------------------------------------------------------- ex8
ok(d_(FM.POS8) == [0.5, 1.0, 1.5, 1.5, 1.5, 1.5], "ex8 : écarts")
ok([round(v, 6) for v in FM.V8] == [1, 2, 3, 3, 3, 3], "ex8 : vitesses")
egal(3 * 3.6, 10.8, 1, "ex8 : 10,8 km/h")
egal(FM.POS8[-1] / (6 * FM.DT8), 2.5, 1, "ex8 : 2,5 m/s")

# ---------------------------------------------------------------- ex9
egal(FM.P9 / 1e6, 942, 0, "ex9 : 942 millions de km")
ok(FM.H9 == 8760, "ex9 : 8 760 h")
egal(FM.V9_KMH, 107534, 0, "ex9 : vitesse en km/h")
ok(round(FM.V9_KMH, -2) == 107500, "ex9 : 107 500 km/h")
egal(FM.V9_KMS, 30, 0, "ex9 : 30 km/s")

# ---------------------------------------------------------------- ex10
p_ = FM.PTS10
ok((p_[1][1] - p_[0][1]) / ((p_[1][0] - p_[0][0]) / 60) == 12, "ex10 : 12 km/h")
ok(p_[2][1] == p_[1][1], "ex10 : arrêt")
ok((p_[3][1] - p_[2][1]) / ((p_[3][0] - p_[2][0]) / 60) == 20, "ex10 : 20 km/h")
ok(p_[3][1] / (p_[3][0] / 60) == 14 and (12 + 20) / 2 == 16, "ex10 : 14 km/h et non 16")
ok("phase" not in FM.FIGURES["en10_graphe"], "ex10 : phases absentes de l’énoncé")
