TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig542", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["544"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["482"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- conservation de l'énergie dans les figures
for nom_, (r_, u_, p_) in (("c_conservation", (100, 80, 20)), ("ex3_cor2", (100, 30, 70))):
    ok(u_ + p_ == r_ and f"${u_} + {p_} = {r_}$" in FM.FIGURES[nom_], f"{nom_} : reçue = utile + perdue")
# chaque chaîne a au moins une sortie utile ; les sorties thermiques des appareils non chauffants sont « perdue »
for nom_ in ("c_chaine_lampe", "c_eolienne", "c_panneau", "ex5_cor", "ex8_cor", "ex9_cor", "ex10_cor"):
    ok("(utile)" in FM.FIGURES[nom_] and "thermique\\\\(perdue)" in FM.FIGURES[nom_], f"{nom_} : sortie utile et chaleur perdue")
ok("thermique\\\\(utile)" in FM.FIGURES["ex5_cor2"], "sèche-cheveux : la chaleur est utile")

# ---------------------------------------------------------------- cours
ok(1 * 3600 * 1000 == 3600000, "1 kWh = 3 600 000 J")
ok(1.5 * 3 == 4.5 and 10 * 60 == 600 and 80 + 20 == 100, "cours : exemples")
ok("$E = 1{,}5 \\times 3 = 4{,}5$ kWh" in COURS and "$E = 10 \\times 60 = 600$ J" in COURS, "cours : calculs écrits")

# ---------------------------------------------------------------- ex1, ex2
ok([f for _, f in FM.SIT1] == ["de mouvement", "thermique", "lumineuse", "chimique", "de position", "chimique"], "ex1 : formes")
ok("énergie" not in FM.FIGURES["en1_situations"], "ex1 : formes absentes de l’énoncé")
ok("renouvelable" not in FM.FIGURES["en2_cartes"], "ex2 : classement absent de l’énoncé")

# ---------------------------------------------------------------- ex3
ok(100 - 30 == 70, "ex3 : 70 J")

# ---------------------------------------------------------------- ex4
egal(FM.E4_RAD, 4.5, 1, "ex4 : 4,5 kWh")
ok(FM.E4_BOU_J == 360000, "ex4 : 360 000 J")
egal(FM.E4_BOU, 0.1, 1, "ex4 : 0,1 kWh")
ok(2 * 0.05 == 0.1 and 3 / 60 == 0.05, "ex4 : 2 kW × 0,05 h")
ok(2000 * 3 == 6000, "ex4 : erreur 6 000")
ok("kWh" not in FM.FIGURES["en4_appareils"], "ex4 : résultats absents de l’énoncé")

# ---------------------------------------------------------------- ex6
egal(FM.E6, 12, 0, "ex6 : 12 kWh")
egal(FM.E6 * FM.PRIX6, 2.4, 2, "ex6 : 2,40 €")
egal(2.4 * 12, 28.8, 1, "ex6 : 28,80 € par an")
ok(4517 + 12 == 4529 and 120 / 24 == 5, "ex6 : compteur et 5 jours")
ok("0~4~5~2~9" in FM.FIGURES["ex6_cor2"] and "0~4~5~2~9" not in FM.FIGURES["en6_tele"], "ex6 : compteur final dans le corrigé seulement")

# ---------------------------------------------------------------- ex7
ok(FM.E7_INC == 60 and FM.E7_LED == 8, "ex7 : 60 et 8 kWh")
egal(60 / 8, 7.5, 1, "ex7 : 7,5 fois")
egal(52 * 0.20, 10.4, 2, "ex7 : 10,40 €")
egal(8 * 0.20, 1.6, 2, "ex7 : 1,60 €")

# ---------------------------------------------------------------- ex8
ok(FM.E8_KWH == 2400000 and FM.E8_KWH / FM.FOYER8 == 500, "ex8 : 2 400 000 kWh et 500 foyers")
ok("électrique" not in FM.FIGURES["en8_barrage"], "ex8 : chaîne absente de l’énoncé")

# ---------------------------------------------------------------- ex9
egal(FM.AUTO9, 333, 0, "ex9 : 333 km")
egal(FM.T9, 7.1, 1, "ex9 : 7,1 h")
egal(0.1 * 60, 6, 0, "ex9 : 6 min")

# ---------------------------------------------------------------- ex10
ok(FM.PROD10 * FM.J10 == 300 and FM.CONSO10 * FM.J10 == 360, "ex10 : 300 et 360 kWh")
egal(300 / 360 * 100, 83, 0, "ex10 : 83 %")
egal(300 * FM.PRIX10, 60, 0, "ex10 : 60 €")
