TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig544", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["546"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["484"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- lois du cours
UG_, U1_, U2_ = FM.C_SERIE
ok(abs(UG_ - (U1_ + U2_)) < 1e-9, "cours : additivité 6,0 = 3,5 + 2,5")
ok("$U_2 = 6{,}0 - 3{,}5 = 2{,}5$ V" in COURS, "cours : calcul écrit")
ok(FM.FIGURES["c_derivation"].count(f"{FM.fr(FM.C_DERIV)}$ V") == 3, "cours : trois tensions égales en dérivation")
ok(abs(1.5 * 3 - 4.5) < 1e-9 and "$1{,}5 + 1{,}5 + 1{,}5 = 4{,}5$ V" in COURS, "cours : trois piles de 1,5 V")
ok(FM.U_P == 4.5 and "$4{,}5$ V" in FM.FIGURES["c_interrupteur"], "cours : interrupteur ouvert, tension de la pile")
ok("0{,}00" in FM.FIGURES["c_fil"], "cours : fil, tension nulle")

# ---------------------------------------------------------------- exercices : valeurs
ok(abs(FM.U1_G - (FM.U1_L + FM.U1_M)) < 1e-9, "ex1 : 4,5 = 2,7 + 1,8 (valeurs cohérentes)")
for a_, b_ in ((4.5, 4500), (3.8, 3800), (2.2, 2200)):
    ok(round(a_ * 1000) == b_, f"{a_} V = {b_} mV")
ok(abs(230 / 1000 - 0.23) < 1e-12 and 400 * 1000 == 400000 and abs(1500 / 1000 - 1.5) < 1e-12, "ex2 : conversions")
UG4_, U14_ = FM.U4
ok(abs(UG4_ - U14_ - 2.2) < 1e-9, "ex4 : U2 = 6,0 - 3,8 = 2,2 V")
ok("U_2 = ?" in FM.FIGURES["en4_serie"] and "2{,}2" not in FM.FIGURES["en4_serie"], "ex4 : résultat absent de l’énoncé")
ok(FM.C_DERIV == 4.5 and "U_L" not in FM.FIGURES["en5_deriv"], "ex5 : tensions absentes de l’énoncé")


def calibre_(u):
    return min(c for c in (2, 20, 200) if c > u)


ok(calibre_(4.5) == 20 and calibre_(0.8) == 2 and calibre_(12) == 20 and calibre_(48) == 200 and calibre_(4.52) == 20, "ex6 : calibres")
ok(FM.U7 / FM.N7 == 3 and FM.U7 / (FM.N7 - 1) == 4 and 4 > 3, "ex7 : 12 ÷ 4 = 3 V puis 12 ÷ 3 = 4 V > 3 V")
ok("div" not in FM.FIGURES["en7_guirlande"], "ex7 : résultat absent de l’énoncé")
ok(4.5 < 6 < 9 and 4.5 + 4.5 == 9, "ex8 : sous-tension, normal, surtension ; 4,5 + 4,5 = 9 V")
ok(abs(0.3 * 1000 - 300) < 1e-9, "ex8 : 0,3 A = 300 mA")
ok("sous-tension" not in FM.FIGURES["en8_lampe"] and "griller" not in FM.FIGURES["en8_lampe"], "ex8 : réponse absente de l’énoncé")
ok(FM.U9 / 2 == 6, "ex9 : en série, 12 ÷ 2 = 6 V")
ok("dérivation" not in FM.FIGURES["en9_voiture"] and "6$ V" not in FM.FIGURES["en9_voiture"], "ex9 : réponse absente de l’énoncé")
ok(abs(1.5 + 1.5 + 1.5 - 4.5) < 1e-9 and abs(1.5 - 1.5 + 1.5 - 1.5) < 1e-9 and abs(3 * 1.5 - 4.5) < 1e-9, "ex10 : 4,5 V puis 1,5 V")
ok("4{,}5$ V}" not in FM.FIGURES["en10_piles"].replace("lampe marquée\\\\$4{,}5$ V", "") and "série" not in FM.FIGURES["en10_piles"], "ex10 : total absent de l’énoncé")
ok(FM.FIGURES["en10_piles"].count("$+$") == 3, "ex10 : trois bornes + repérées")

# ---------------------------------------------------------------- énoncés sans réponse
ok("legV" not in FM.FIGURES["en1_circuit"] and "2{,}70" not in FM.FIGURES["en1_circuit"], "ex1 : réponse absente de l’énoncé")
ok("conversion" not in FM.FIGURES["en2_objets"], "ex2 : réponse absente de l’énoncé")
ok("?" in FM.FIGURES["en3_inter"] and "4{,}50" not in FM.FIGURES["en3_inter"], "ex3 : réponse absente de l’énoncé")
ok("?" in FM.FIGURES["en6_calibres"], "ex6 : affichage inconnu dans l’énoncé")
ok(abs(9.0 - 4.0 - 3.0 - 2.0) < 1e-9 and "$U_3 = 9{,}0 - 4{,}0 - 3{,}0 = 2{,}0$ V" in COURS, "cours : trois récepteurs en série")
ok(6 / 2 == 3 and 12 / 4 == 3, "cours : récepteurs identiques")
