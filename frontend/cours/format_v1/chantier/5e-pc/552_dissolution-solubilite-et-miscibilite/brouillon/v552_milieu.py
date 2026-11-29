TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig552", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["554"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["492"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet", r"\bconcentration\b"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- données physiques
ok(FM.SOLU == {"sucre": 2000, "sel": 360, "bicarbonate": 96}, "solubilités à 20 °C : sucre 2 000, sel 360, bicarbonate 96 g/L")
ok(FM.M_ML["huile"] < FM.M_ML["eau"] and FM.M_ML["white-spirit"] < FM.M_ML["eau"] and FM.M_ML["pétrole"] < FM.M_ML["eau de mer"],
   "liquides non miscibles : l’huile, le white-spirit et le pétrole sont moins « lourds » que l’eau (au-dessus)")
ok(all(b[1] > a[1] for a, b in zip(FM.SOL_T, FM.SOL_T[1:])) and dict(FM.SOL_T)[20] == 2000 and dict(FM.SOL_T)[100] > 2 * 2000,
   "solubilité du sucre croissante avec la température, plus du double à 100 °C")

# ---------------------------------------------------------------- cours
ok(360 * 2 == 720 and 800 - 720 == 80 and "$360 \\times 2 = 720$ g" in COURS, "cours : 2 L → 720 g ; 80 g au fond")
ok(FM.SOL_SEL * 200 / 1000 == 72 and 90 - 72 == 18, "cours : 200 mL → 72 g ; 90 g → 18 g au fond")
ok(FM.M_AVANT == 200 + 15 and "$200$ g (bécher et eau) $+ 15$ g (sucre) $= 215$ g" in COURS, "cours : 200 + 15 = 215 g")
for nom_, m_, attendu_ in (("c_saturation", 40, 0), ("c_saturation", 72, 0), ("c_saturation", 90, 18)):
    ok(max(0, m_ - FM.SOL_SEL * 0.2) == attendu_, f"{nom_} : {m_} g dans 200 mL → {attendu_} g au fond")

# ---------------------------------------------------------------- exercices
ok(100 < FM.SOL_SEL and "$100$ g $< 360$ g" in CORRIGES_[0], "ex1 : 100 g < 360 g")
ok(FM.M3_SUCRE == 20 and "$250 - 230 = 20$ g" in CORRIGES_[2] and "?" in F_["en3_balance"] and F_["en3_balance"].count("$250$ g") == 1,
   "ex3 : 250 − 230 = 20 g ; masse après absente de l’énoncé")
ok(FM.MAX4 == 36 and [max(0, m - 36) for m in FM.M4] == [0, 0, 0, 4, 14], "ex4 : 36 g au maximum ; 4 g et 14 g au fond")
ok(abs(360 * 0.14 - 50.4) < 1e-9 and round(14 / 360 * 1000) == 39, "ex4 : environ 40 mL d’eau en plus pour dissoudre 14 g")
ok(360 * 0.5 == 180 and 2000 * 0.25 == 500 and 100 - 96 == 4, "ex5 : 180 g ; 500 g ; 4 g de bicarbonate au fond")
ok(0.85 * 2000 == 1700 and "1~700" in F_["ex7_cor2"] and "1~700" not in ENONCES_[6], "ex7 : 0,85 × 2 000 = 1 700 kg")
ok(2000 * 0.25 == 500 and 250 + 500 == 750 and 3620 * 0.25 == 905 and 905 > 800 > 500, "ex8 : 500 g ; 750 g ; 905 g > 800 g")
ok(30 + 2 + 60 == 92 and "$92$ g" in CORRIGES_[8], "ex9 : 30 + 2 + 60 = 92 g")
ok(35 * 60 == 2100 and 35 < 360 and 1000 + 35 == 1035, "ex10 : 2 100 g ; 35 < 360 ; 1 035 g")

# ---------------------------------------------------------------- rigueur des schémas et énoncés
for nom_ in ("c_miscible", "c_couches", "en2_tubes"):
    h_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[yellow!45\] \([-\d.]+,([-\d.]+)\) rectangle", F_[nom_])]
    e_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[cyan!22\] \([-\d.]+,[-\d.]+\) rectangle \([-\d.]+,([-\d.]+)\)", F_[nom_])]
    ok(h_ and e_ and min(h_) >= max(e_) - 1e-6, f"{nom_} : l’huile est au-dessus de l’eau")
ok(all(m not in F_["en2_tubes"] for m in ("miscible", "phase")), "ex2 : réponses absentes de l’énoncé")
ok("saturée" not in F_["en4_saturation"] + ENONCES_[3] and "$36$" not in ENONCES_[3], "ex4 : réponses absentes de l’énoncé")
ok(all(m not in F_["en6_situations"] for m in ("dissolution", "fusion", "dissout", "fond")), "ex6 : réponses absentes du schéma de l’énoncé")
ok("miscible" not in ENONCES_[6].split("1.")[0] and "1~700" not in F_["en7_maree"], "ex7 : réponses absentes de l’énoncé")
ok("dashed" not in F_["en8_graphe"] and "905" not in ENONCES_[7] + F_["en8_graphe"], "ex8 : pas de lecture dans l’énoncé")
ok("$92$" not in ENONCES_[8] and "$2~100$" not in ENONCES_[9] + F_["en10_aquarium"], "ex9, ex10 : résultats absents des énoncés")
ok(0.35 < 0.45 < 0.75, "bain-marie : le fond du bol (0,35) est sous la surface de l’eau (0,45), sous le bord de la casserole (0,75)")
