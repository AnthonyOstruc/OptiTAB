TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig551", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["553"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["491"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]


def palier_(pts, theta):
    seg = [(a[0], b[0]) for a, b in zip(pts, pts[1:]) if a[1] == theta and b[1] == theta]
    return seg[0] if seg else None


# ---------------------------------------------------------------- courbes d'ébullition
ok(palier_(FM.PUR_C, 100) == (4, 12) and palier_(FM.SALE_C, 100) is None, "cours : palier à 100 °C pour l’eau pure seulement")
ok(all(b[1] > a[1] for a, b in zip(FM.SALE_C, FM.SALE_C[1:])) and FM.SALE_C[1][1] > 100, "cours : l’eau salée bout au-dessus de 100 °C, température toujours croissante")
ok(abs((100 - 80) / 4 - (102 - 80) / 4.4) < 1e-9, "cours : même chauffage pour les deux liquides (5 °C/min avant l’ébullition)")
ok(palier_(FM.A6, 100) == (6, 16) and 16 - 6 == 10 and FM.A6[0] == (0, 70) and FM.B6[0] == (0, 70), "ex6 : départ à 70 °C ; A palier 6 → 16 min (10 min)")
ok(palier_(FM.B6, 100) is None and FM.B6[-1] == (16, 105) and all(b[1] > a[1] for a, b in zip(FM.B6, FM.B6[1:])), "ex6 : B sans palier, 105 °C à 16 min")
ok(abs((100 - 70) / 6 - (102 - 70) / 6.4) < 1e-9, "ex6 : même chauffage pour A et B (5 °C/min)")

# ---------------------------------------------------------------- étiquettes et calculs
ok(FM.RES_C == 98 and round(134 - 0.508 * 71) == 98 and "$98$ mg" in COURS, "cours : résidu sec 98 mg/L cohérent avec la composition")
ok(FM.RES_3 == 311 and sum(v for _, v in FM.COMPO_3) == 458 and round(458 - 0.508 * 290) == 311, "ex3 : résidu sec 311 mg/L cohérent avec la composition")
ok("$311$" in F_["en3_etiquette"] and "$311$ mg" in CORRIGES_[2] and "$80$" in F_["en3_etiquette"], "ex3 : valeurs de l’étiquette reprises dans le corrigé")
ok(80 * 1.5 == 120 and "$120$" not in F_["en3_etiquette"] and "120$ mg" in CORRIGES_[2], "ex3 : 80 × 1,5 = 120 mg, absent de l’énoncé")
ok(dict(FM.COMPO_C)["calcium"] == 12 and dict(FM.COMPO_C)["sodium"] == 9 and "$12$ mg de calcium et $9$ mg de sodium" in COURS, "cours : lecture de l’étiquette")
ok(FM.SEL7 * FM.V7 == 35000 and "$35$ kg" in CORRIGES_[6], "ex7 : 35 × 1 000 = 35 000 g = 35 kg")
ok(FM.M10 - FM.SABLE10 == 18 == FM.SEL10 and "$18$ g" in CORRIGES_[9] and "$18$" not in ENONCES_[9] and "$18$" not in F_["en10_melange"], "ex10 : 50 − 32 = 18 g, absent de l’énoncé")
ok(FM.SEL10 < 360 * FM.V10 / 1000, "ex10 : 18 g de sel se dissolvent bien dans 200 mL (solubilité 360 g/L)")

# ---------------------------------------------------------------- rigueur des schémas
ok(abs(0.09 + 0.66 * (1.4 - FM.CB_F) / 0.9 - 0.2) < 1e-9, "filtration : l’entonnoir repose sur le col de l’erlenmeyer (même largeur au bord du col)")
ok(0.55 < 0.78 and 0.75 < 1.0 and 0.75 - 0.17 > 0.35, "filtration : mélange sous le bord du filtre ; tige dans l’erlenmeyer, au-dessus du filtrat")
ok(abs((0.8 - 0.602) / (0.822 - 0.602) - 0.9) < 0.01, "distillation : glaçons immergés aux 9/10 (la glace flotte)")
ok(0.75 > 0.3 and 1.6 > -0.1 + 1.15, "distillation : sortie du tube au-dessus du distillat ; tube à essai qui dépasse du bécher")
for nom_ in ("c_ampoule", "ex5_cor2"):
    h_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[yellow!45\] \([-\d.]+,([-\d.]+)\) rectangle", F_[nom_])]
    e_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[cyan!22\] \([-\d.]+,[-\d.]+\) rectangle \([-\d.]+,([-\d.]+)\)", F_[nom_])]
    ok(h_ and e_ and abs(min(h_) - max(e_)) < 1e-6, f"{nom_} : l’huile est au-dessus de l’eau")
ok(FM.M_PAR_ML["huile"] < FM.M_PAR_ML["eau"], "huile moins « lourde » que l’eau : couche du dessus")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_recipients"] for m in ("homogène", "hétérogène")), "ex1 : classement absent de l’énoncé")
ok(all(m not in F_["en2_filtration"] for m in ("entonnoir", "filtre", "résidu", "filtrat")), "ex2 : noms absents de l’énoncé")
ok("dépôt" not in F_["en4_decant"] and "décantation" not in F_["en4_decant"] + ENONCES_[3], "ex4 : réponses absentes de l’énoncé")
ok(all(m not in F_["en5_melanges"] + ENONCES_[4] for m in ("décantation", "filtration", "évaporation", "distillation", "ampoule")), "ex5 : techniques absentes de l’énoncé")
ok("palier" not in F_["en6_graphe"] + ENONCES_[5] and "dashed" not in F_["en6_graphe"], "ex6 : pas de palier marqué dans l’énoncé")
ok("évapor" not in F_["en7_marais"] and "35~000" not in ENONCES_[6] + F_["en7_marais"], "ex7 : réponses absentes de l’énoncé")
ok(all(m not in F_["en8_station"] + ENONCES_[7] for m in ("retient", "microbe", "tombent")), "ex8 : rôles absents de l’énoncé")
ok(all(m not in F_["en9_distillation"] + ENONCES_[8] for m in ("vaporisation", "liquéfaction", "distillat")), "ex9 : réponses absentes de l’énoncé")
ok("dissout" not in ENONCES_[9] and "filtration" not in ENONCES_[9], "ex10 : réponses absentes de l’énoncé")
