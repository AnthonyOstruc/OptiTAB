TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig543", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["545"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["483"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- lois et valeurs des figures
I_, I1_, I2_ = FM.C_N
ok(abs(I_ - (I1_ + I2_)) < 1e-9, "cours : loi des nœuds 0,30 = 0,18 + 0,12")
ok("$I = 0{,}18 + 0{,}12 = 0{,}30$ A" in COURS and "$I_2 = 0{,}30 - 0{,}18 = 0{,}12$ A" in COURS, "cours : calculs écrits")
ok(FM.FIGURES["c_unicite"].count(f"${FM.fr(FM.I_U, 2)}$ A") == 2, "cours : deux ampèremètres, même valeur")
ok(abs(FM.I5_L + FM.I5_M - 0.55) < 1e-9, "ex5 : 0,55 A")
ok("I = ?" in FM.FIGURES["en5_noeuds"] and "0{,}55" not in FM.FIGURES["en5_noeuds"], "ex5 : résultat absent de l’énoncé")
ok(abs(2 * FM.I7_PH + FM.I7_RAD - 10.2) < 1e-9 and abs(10.2 + 2 * FM.I7_ANTI - 15.2) < 1e-9, "ex7 : 10,2 A et 15,2 A")
ok(10.2 < FM.FUS7 < 15.2, "ex7 : fusible intact puis fondu")
ok("10{,}2" not in FM.FIGURES["en7_voiture"], "ex7 : total absent de l’énoncé")
ok(abs(sum(i for _, i in FM.APP9) - 13.3) < 1e-9 and abs(13.3 + FM.RAD9 - 19.8) < 1e-9, "ex9 : 13,3 A et 19,8 A")
ok(13.3 < FM.MAX9 < 19.8 and abs(16 - 13.3 - 2.7) < 1e-9, "ex9 : comparaison à 16 A")
ok("13{,}3" not in FM.FIGURES["en9_multiprise"], "ex9 : total absent de l’énoncé")
ok(abs(FM.I10_L + FM.I10_D - 0.32) < 1e-9 and abs(FM.I10_L / FM.I10_D - 15) < 1e-9, "ex10 : 0,32 A et 15 fois")
ok("0{,}32" not in FM.FIGURES["en10_velo"], "ex10 : total absent de l’énoncé")

# ---------------------------------------------------------------- conversions et calibres
for a_, b_ in ((0.25, 250), (0.08, 80), (0.32, 320), (0.15, 150), (0.45, 450), (3.2, 3200), (0.20, 200), (0.35, 350), (0.55, 550), (0.02, 20)):
    ok(round(a_ * 1000) == b_, f"{a_} A = {b_} mA")


def calibre_(i_a):
    return min(c for c in (0.2, 2, 10) if c > i_a)


ok(calibre_(0.32) == 2 and calibre_(0.45) == 2 and calibre_(0.08) == 0.2 and calibre_(3.2) == 10 and calibre_(0.15) == 0.2, "calibres")

# ---------------------------------------------------------------- énoncés sans réponse
ok("legV" not in FM.FIGURES["en1_circuit"] and "num" in FM.FIGURES["en1_circuit"], "ex1 : noms absents de l’énoncé")
ok("boucle" not in FM.FIGURES["en2_circuits"], "ex2 : réponse absente de l’énoncé")
ok("même" not in FM.FIGURES["en4_guirlande"], "ex4 : réponse absente de l’énoncé")
ok("s’éteint" not in FM.FIGURES["en8_court"] and "otOrange" not in FM.FIGURES["en8_court"], "ex8 : lampes non allumées dans l’énoncé")
ok("bloquant" not in FM.FIGURES["en10_velo"], "ex10 : réponse absente de l’énoncé")
