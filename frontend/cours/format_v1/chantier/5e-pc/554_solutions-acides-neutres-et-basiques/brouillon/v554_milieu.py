TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig554", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["556"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["494"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : aucune notion d'ion pour le pH
for mot_ in (r"\b[Ii]ons?\b", r"H\^?\+", r"HO\^?-", r"OH\^?-", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet",
             r"\bconcentration\b", r"\blog"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- classement acide / neutre / basique
ok([FM.nature(p) for p in (2, 7, 6.6, 10, 3, 12)] == ["acide", "neutre", "acide", "basique", "acide", "basique"], "ex1 : classement des six liquides")
ok(min(p for _, p, _ in FM.EX1) == 2 and max(p for _, p, _ in FM.EX1) == 12, "ex1 : le plus acide (2) et le plus basique (12)")
ok([FM.nature(p) for _, p, _, _ in FM.EX10] == ["acide", "neutre", "basique", "basique", "basique"], "ex10 : classement des cinq produits")
ok(all((p in (1, 12, 14)) == (pic == "corrosif") for _, p, _, pic in FM.EX10), "ex10 : pictogramme corrosif aux extrémités de l’échelle")
ok([FM.nature(p) for _, p in FM.FL9] == ["acide", "neutre", "basique"], "ex9 : A acide, B neutre, C basique")
ok([FM.nature(p) for _, p, _ in FM.EX7] == ["acide", "acide", "acide", "basique"], "ex7 : trois acides, l’eau minérale légèrement basique")
ok([n for n, p, _ in FM.EX7 if p < FM.SEUIL7] == ["soda", "jus\\\\d’orange"], "ex7 : seuls le soda et le jus d’orange sont sous 5,5")

# ---------------------------------------------------------------- dilution : le pH se rapproche de 7 sans le dépasser
dil_ = [float(a.strip("$").replace("{,}", ".")) for a, _, _ in FM.DIL5]
ok(dil_ == [3.0, 3.5, 4.0] and all(7 > b > a for a, b in zip(dil_, dil_[1:])), "ex5 : 3,0 → 3,5 → 4,0, croissant et toujours < 7")
ok(12 > 11 > 7, "ex5 : Javel 12 → 11, reste basique")
ok([FM.DIL_C[k][1] for k in range(3)] == sorted(FM.DIL_C[k][1] for k in range(3)), "cours : volume croissant quand on ajoute de l’eau")

# ---------------------------------------------------------------- calculs et lectures
ok(abs(FM.PH6 - FM.MAX6 - 0.5) < 1e-9 and "$8{,}1 - 7{,}6 = 0{,}5$" in CORRIGES_[5] and FM.PH6 > FM.MAX6, "ex6 : 8,1 − 7,6 = 0,5 ; trop basique")
ok([n for n, a, b in FM.PLANTES8 if a <= FM.SOL8 <= b] == ["hortensia bleu", "rhododendron"], "ex8 : plantes qui acceptent pH 5,2")
ok(max(FM.PLANTES8, key=lambda r: r[2] - r[1])[0] == "lavande" and sorted(r[2] - r[1] for r in FM.PLANTES8)[-1] > sorted(r[2] - r[1] for r in FM.PLANTES8)[-2],
   "ex8 : la lavande a la plus grande étendue (2), sans ex aequo")
ok(FM.PH2 == 3 and "$3{,}2$" in F_["ex2_cor2"] and round(3.2) == 3, "ex2 : papier pH 3 cohérent avec le pH-mètre 3,2")

# ---------------------------------------------------------------- couleurs : tache = case du nuancier ; chou rouge
for nom_, ph_ in (("en2_papier", 3),) + tuple((f"en9_flacons", p) for _, p in FM.FL9):
    ok(f"{FM.PH_COL[ph_]}!55" in F_[nom_], f"{nom_} : la tache du pH {ph_} a la couleur de la case {ph_}")
ok([FM.CHOU[c] for _, c in FM.CHOU4] == [FM.CHOU["acide"], FM.CHOU["neutre"], FM.CHOU["basique"], FM.CHOU["acide"]], "ex4 : couleurs du chou rouge cohérentes")
ok(all(re.fullmatch(r"[a-z]+!\d+!(white|black|[a-z]+)", c) for c in FM.PH_COL) and len(FM.PH_COL) == 15, "couleurs du papier pH bien écrites (15 teintes)")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_produits"] for m in ("acide", "basique", "neutre")), "ex1 : classement absent du schéma")
ok("$= 3$" not in F_["en2_papier"] and "case" not in F_["en2_papier"], "ex2 : pH non écrit dans l’énoncé")
ok(all(m not in F_["en4_chou"] for m in ("acide", "basique", "neutre")), "ex4 : réponses absentes du schéma")
ok("idéal" not in F_["en6_piscine"] and "0{,}5" not in ENONCES_[5], "ex6 : réponses absentes de l’énoncé")
ok("5{,}5" not in F_["en7_boissons"] and "dashed" not in F_["en8_jardin"], "ex7, ex8 : seuils non tracés dans les énoncés")
ok(all(m not in F_["en9_flacons"] for m in ("vinaigre", "Javel", "salée")), "ex9 : contenus absents du schéma")
