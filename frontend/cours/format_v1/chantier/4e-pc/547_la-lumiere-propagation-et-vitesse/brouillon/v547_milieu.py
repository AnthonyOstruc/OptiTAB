TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math
import json as js_

spec_ = importlib.util.spec_from_file_location("fig547", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["549"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["487"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


C_ = FM.C_LUM
AN_ = 365 * 24 * 3600
AL_ = C_ * AN_
ok(C_ == 300000 and AN_ == 31536000 and AL_ == 9460800000000, "1 an = 31 536 000 s ; 1 a.l. = 9 460 800 000 000 km")
ok(round(AL_ / 1e12, 2) == 9.46, "1 a.l. ≈ 9,46 × 10^12 km")

# ---------------------------------------------------------------- cours
ok(proche_(FM.D_SOLEIL / C_, 500) and 8 * 60 + 20 == 500, "cours : Soleil 500 s = 8 min 20 s")
ok(proche_(FM.D_LUNE / C_, 1.28) and proche_(FM.D_LUNE * 1000, 3.84e8), "cours : Lune 1,28 s ; 3,84 × 10^8 m")
ok(300000000 / 340 > 800000, "cours : près d’un million de fois plus rapide que le son")
ok(round(4.2 * 9.46, 1) == 39.7 and round(4.2 * 9.46 / 10) == 4, "cours : Proxima ≈ 4 × 10^13 km")
ok(2026 - 8.6 > 2017 and 2026 - 8.6 < 2018, "cours / ex8 : lumière de Sirius partie vers 2017")

# ---------------------------------------------------------------- ombre : rayons tangents calculés
S_, Cb_, r_ = (0.0, 1.2), (2.8, 1.2), 0.55
a_ = math.asin(r_ / math.hypot(Cb_[0] - S_[0], Cb_[1] - S_[1]))
ok(0.15 < a_ < 0.25, "c_ombre : demi-angle du cône d’ombre cohérent")
a2_ = math.asin(r_ / 2.0)
ok(a2_ > a_, "lampe plus proche : rayons plus écartés, ombre plus grande")

# ---------------------------------------------------------------- exercices
ok([n for n, src in FM.OBJ1 if src].__len__() == 4 and [i + 1 for i, (n, src) in enumerate(FM.OBJ1) if not src] == [2, 4], "ex1 : sources 1, 3, 5, 6 ; diffusants 2, 4")
ok("rayon" not in FM.FIGURES["en2_lune"], "ex2 : aucun rayon dans l’énoncé")
ok("rayon" not in FM.FIGURES["en3_cartons"], "ex3 : aucun rayon dans l’énoncé")
ok(round(FM.D_SOLEIL / FM.D_LUNE) == 391 or round(FM.D_SOLEIL / FM.D_LUNE, -1) == 390, "ex4 : Soleil environ 390 fois plus loin")
ok("1{,}28" not in FM.FIGURES["en4_distances"] and "500" not in FM.FIGURES["en4_distances"], "ex4 : réponse absente de l’énoncé")
ok("ombre" not in FM.FIGURES["en5_ombre"], "ex5 : ombres absentes de l’énoncé")
ok(60 * 60 == 3600 and 3600 * 24 == 86400 and 86400 * 365 == 31536000, "ex6 : 3 600 ; 86 400 ; 31 536 000 s")
ok(proche_(4.2 * 9.46, 39.732) and round(4.2 * 9.46 / 10, 2) == 3.97, "ex6 : Proxima 3,97 × 10^13 km")
ok(proche_(C_ * FM.T7, 768000) and proche_(C_ * FM.T7 / 2, 384000) and proche_(C_ * FM.T7 / 2, FM.D_LUNE), "ex7 : 768 000 km ; 384 000 km")
ok(proche_(FM.T7 / 2, 1.28), "ex7 : aller seul 1,28 s")
ok("384" not in FM.FIGURES["en7_laser"], "ex7 : réponse absente de l’énoncé")
ok(round(8.6 * 9.46, 1) == 81.4 and round(8.6 * 9.46 / 10, 2) == 8.14, "ex8 : Sirius 8,14 × 10^13 km")
ok("ultraviolet" not in FM.FIGURES["en9_spectre"] and "infrarouge" not in FM.FIGURES["en9_spectre"], "ex9 : noms absents de l’énoncé")
ok(proche_(FM.D10 / C_, 750) and 12 * 60 + 30 == 750 and proche_(750 / 60, 12.5), "ex10 : 750 s = 12 min 30 s")
ok(2 * 750 == 1500 and 1500 / 60 == 25, "ex10 : aller-retour 25 min")
ok(round(FM.D_LUNE / C_, 1) == 1.3 and round(2 * FM.D_LUNE / C_, 1) == 2.6, "ex10 : Lune 1,3 s ; 2,6 s")
ok("750" not in FM.FIGURES["en10_mars"], "ex10 : réponse absente de l’énoncé")
ok(300000 / 40000 > 7, "ex4 : plus de 7 fois le tour de la Terre en une seconde")
