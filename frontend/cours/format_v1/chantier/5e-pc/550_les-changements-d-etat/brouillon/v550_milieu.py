TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig550", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["552"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["490"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")


def palier_(pts, theta):
    """Durées de début et de fin du palier horizontal à theta dans une liste de points."""
    seg = [(a[0], b[0]) for a, b in zip(pts, pts[1:]) if a[1] == theta and b[1] == theta]
    return seg[0] if seg else None


# ---------------------------------------------------------------- courbes : paliers exacts
ok(palier_(FM.CHAUFF, 0) == (2, 8) and palier_(FM.CHAUFF, 100) == (18, 25), "cours : paliers à 0 °C (2 → 8 min) et 100 °C")
ok(palier_(FM.EAU_PURE, 0) == (6, 16) and palier_(FM.EAU_SALEE, 0) is None and all(b[1] < a[1] for a, b in zip(FM.EAU_SALEE, FM.EAU_SALEE[1:])),
   "cours : eau pure avec palier, eau salée sans palier (toujours décroissante)")
ok(palier_(FM.CH4, 0) == (4, 12) and 12 - 4 == 8 and FM.CH4[0] == (0, -20), "ex4 : −20 °C ; palier 4 → 12 min ; 8 min")
# états à 2, 8, 16 min
ok(-20 + (0 + 20) * 2 / 4 == -10 and 0 + 30 * (16 - 12) / 6 == 20, "ex4 : −10 °C à 2 min ; 20 °C à 16 min")
ok(palier_(FM.A5, 0) == (6, 16) and palier_(FM.B5, 0) is None, "ex5 : A palier 6 → 16 min ; B sans palier")
ok(palier_(FM.EB8, 100) == (8, 16) and FM.EB8[0] == (0, 20), "ex8 : 20 °C ; ébullition à 8 min")
ok(palier_(FM.GEL10, 0) == (30, 90) and 90 - 30 == 60 and FM.GEL10[-1] == (120, -18), "ex10 : palier 30 → 90 min (60 min) ; −18 °C")

# ---------------------------------------------------------------- masses et volumes
ok(FM.M_GL == 150 and FM.M6 == 162 and FM.VG6 == 27 and FM.VE6 == 25 and 27 - 25 == 2, "ex6 : 162 g ; 25 g ; 27 cm³ → 25 mL")
ok(FM.V_EAU == 100 and FM.V_GLACE == 109 and 109 * 10 == 1090 and 1090 - 1000 == 90 and 109 * 9 == 981 < 1000, "ex7 : 1 090 cm³ ; 90 cm³ ; 981 cm³")
ok(abs(25 / 27 - 100 / 109) < 0.01 and abs(200 / 0.917 - 218) < 1 and 2 * 109 == 218, "glace : environ 9 % de volume en plus (25 g ↔ 27 cm³ ; 200 g ↔ 218 cm³)")
ok("?" in FM.FIGURES["en6_glacon"] and FM.FIGURES["en6_glacon"].count("$162$ g") == 1, "ex6 : masse après fusion absente de l’énoncé")
ok(FM.RES2 == (True, False, True) and FM.BLEU_CU not in FM.FIGURES["en2_coupelles"], "ex2 : résultats absents de l’énoncé")
ok("fusion" not in FM.FIGURES["en1_situations"] and "vaporisation" not in FM.FIGURES["en9_cycle"], "ex1, ex9 : noms absents des énoncés")
ok("évaporation" not in FM.FIGURES["en3_situations"] and "ébullition" not in FM.FIGURES["en3_situations"], "ex3 : réponses absentes de l’énoncé")
ok("dashed" not in FM.FIGURES["en4_graphe"] and "dashed" not in FM.FIGURES["en10_graphe"] and "dashed" not in FM.FIGURES["en8_ebullition"],
   "ex4, ex8, ex10 : pas de lecture dans l’énoncé")
ok("palier" not in FM.FIGURES["en5_courbes"], "ex5 : réponse absente de l’énoncé")
ok((100 - 20) / 8 == 10, "ex8 : 10 °C par minute")
ok(100 - 85 == 15 and abs(200 / 218 - 0.917) < 0.01, "ex8 : 15 °C de moins ; ex10 : environ 0,9 g par cm³")
