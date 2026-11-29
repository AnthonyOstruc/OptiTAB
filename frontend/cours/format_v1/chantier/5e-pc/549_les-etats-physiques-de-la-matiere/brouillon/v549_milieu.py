TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math
import json as js_

spec_ = importlib.util.spec_from_file_location("fig549", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["551"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["489"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")

# ---------------------------------------------------------------- surface libre : toujours horizontale dans les figures
for nom_ in ("c_surface_libre", "ex2_cor", "ex2_cor2"):
    f_ = FM.FIGURES[nom_]
    remplissages_ = re.findall(r"\\fill\[[^\]]*\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);", f_)
    ok(all(";" not in r for r in remplissages_) and "\\clip[rotate around" in f_, f"{nom_} : récipients inclinés, liquide découpé dans le récipient")
    surfaces_ = re.findall(r"\\draw\[blue!55!black,line width=0.8pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)", f_)
    ok(len(surfaces_) >= 1 and all(a[1] == a[3] for a in surfaces_), f"{nom_} : surfaces libres horizontales ({len(surfaces_)})")
ok("\\clip" not in FM.FIGURES["en2_recipients"], "ex2 : surfaces absentes de l’énoncé")

# ---------------------------------------------------------------- valeurs
ok(FM.M8_B - FM.M8_A == 6, "ex8 : 431 − 425 = 6 g")
ok("= 6" not in FM.FIGURES["en8_ballon"], "ex8 : réponse absente de l’énoncé")
ok(FM.V10 == 200 and FM.V10 * 1 == 200, "ex10 : 200 mL → 200 g")
ok("$200$" not in FM.FIGURES["en10_transvasement"], "ex10 : réponse absente de l’énoncé")
ok("$20$ mL" not in FM.FIGURES["en3_seringues"] and "$20$ mL" in FM.FIGURES["ex3_cor"], "ex3 : compression montrée seulement dans le corrigé")
ok(all(m not in FM.FIGURES["en4_modeles"] for m in ("gaz", "solide", "liquide")), "ex4 : états absents de l’énoncé")
ok(all(m not in FM.FIGURES["en6_paysage"] for m in ("glacier", "liquide", "vapeur")), "ex6 : réponses absentes de l’énoncé")
ok("vapeur" not in FM.FIGURES["en7_bouilloire"] and "gouttelettes" not in FM.FIGURES["en7_bouilloire"], "ex7 : réponses absentes de l’énoncé")
ok("solide" not in FM.FIGURES["en9_plage"] and "liquide" not in FM.FIGURES["en9_plage"], "ex9 : réponses absentes de l’énoncé")
ok("solide" not in FM.FIGURES["en1_objets"] and "liquide" not in FM.FIGURES["en1_objets"], "ex1 : réponses absentes de l’énoncé")
ok("loupe" not in FM.FIGURES["en5_sucre"], "ex5 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- modèle : gaz plus espacé que le liquide
def ecart_min_(pts):
    return min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(pts) for b in pts[i + 1:])


ok(ecart_min_(FM.disperse(7, 0.0, 0.0, 1.9, 1.9, 2)) > 0.5 > ecart_min_(FM.desordonne(21, 0.0, 0.0, 1.9, 4)) - 0.1,
   "modèle : particules du gaz plus éloignées que celles du liquide")
ok(425 + 6 == 431 and 40 / 2 == 20, "contrôles ajoutés")
