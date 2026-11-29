TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig556", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["558"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["496"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet", r"\brelativit"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
# v = d / t seulement pour calculer v : jamais d = v × t ni t = d / v
for mot_ in (r"d\s*=\s*v", r"t\s*=\s*\\?d", r"t\s*=\s*\\dfrac\{d\}", r"\\times\s*t\b", r"v\s*\\times"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de calcul de d ou de t (« {mot_} »)")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- chronophotographies : écarts
def ecarts_(pos):
    return [round(b - a, 6) for a, b in zip(pos, pos[1:])]


ok(len(set(ecarts_(FM.CHRONO["uniforme"]))) == 1, "chrono uniforme : écarts égaux")
ok(all(b > a for a, b in zip(ecarts_(FM.CHRONO["accéléré"]), ecarts_(FM.CHRONO["accéléré"])[1:])), "chrono accéléré : écarts strictement croissants")
ok(all(b < a for a, b in zip(ecarts_(FM.CHRONO["ralenti"]), ecarts_(FM.CHRONO["ralenti"])[1:])), "chrono ralenti : écarts strictement décroissants")
ok(FM.CHR4 == ("accéléré", "uniforme", "ralenti"), "ex4 : A accéléré, B uniforme, C ralenti")
ok(ecarts_(FM.POS3) == [1] * 5 and 5 * FM.TAU3 == 2.5 and 5 / 2.5 == 2, "ex3 : écarts de 1 m ; 2,5 s ; 2 m/s")
e8_ = ecarts_(FM.POS8)
ok(FM.POS8[-1] == 100 and len(FM.POS8) == 11 and e8_[:3] == [5, 9, 11] and e8_[3:9] == [11] * 6 and e8_[9] == 9, "ex8 : accélère (5, 9, 11), 11 m/s de 3 à 9 s, 9 m la dernière seconde")
ok(all(str(FM.POS8[i]) in F_["en8_sprint"] for i in range(0, 11, 2)), "ex8 : tableau de l’énoncé cohérent avec les positions")
for p_ in FM.POS8:
    ok(f"$ {p_}" not in "" and str(p_) in ENONCES_[7], f"ex8 : la position {p_} m figure dans l’énoncé")

# ---------------------------------------------------------------- vitesses et conversions
ok([d / t for _, d, t in FM.EX5] == [15, 4, 300] and 300 / 15 == 20, "ex5 : 15, 4, 300 km/h ; 20 fois")
ok(72000 / 3600 == 20 and abs(72 / 3.6 - 20) < 1e-9 and abs(10 * 3.6 - 36) < 1e-9, "ex6 : 72 km/h = 20 m/s ; 10 m/s = 36 km/h")
ok(FM.D7 / 0.5 == 24 and FM.T7_MIN == 30, "ex7 : 12 km en 0,5 h = 24 km/h")
ok(100 / 10 == 10 and abs(11 * 3.6 - 39.6) < 1e-9, "ex8 : 10 m/s ; 11 m/s = 39,6 km/h")
ok(FM.D9 / FM.T9 == 250 and round(250 / 3.6) == 69, "ex9 : 250 km/h ≈ 69 m/s")
ok(FM.PER10 / FM.T10 == 0.5 and abs(0.5 * 3.6 - 1.8) < 1e-9 and 5 * 60 == FM.T10, "ex10 : 300 s ; 0,5 m/s ; 1,8 km/h")
ok(36000 / 3600 == 10 and "$36~000 \\div 3~600 = 10$ m/s" in F_["c_conversion"], "cours : 36 km/h = 10 m/s")
ok(150 / 2 == 75 and 400 / 80 == 5 and "$v = 150 \\div 2 = 75$ km/h" in COURS, "cours : 75 km/h ; 5 m/s")

# ---------------------------------------------------------------- compteurs : aiguille sur la bonne valeur
for nom_, v_ in (("c_compteur", 50), ("en6_compteur", 72), ("ex7_cor2", 40)):
    a_ = math.radians(FM.angle_v(v_))
    R_ = 1.3
    ok(f"-- ({0.55 * R_ * math.cos(a_):.3f},{0.55 * R_ * math.sin(a_):.3f});" in F_[nom_], f"{nom_} : aiguille sur {v_} km/h")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en2_scenes"] for m in ("rectiligne", "circulaire", "curviligne", "dashed")), "ex2 : trajectoires absentes de l’énoncé")
ok(all(m not in F_["en4_chronos"] for m in ("écarts", "vitesse", "accéléré")), "ex4 : réponses absentes de l’énoncé")
ok("km/h" not in F_["en5_trajets"] and "$15$" not in ENONCES_[4], "ex5 : vitesses absentes de l’énoncé")
ok("$20$ m/s" not in ENONCES_[5] and "$24$" not in ENONCES_[6] + F_["en7_bus"], "ex6, ex7 : résultats absents des énoncés")
ok("$250$" not in ENONCES_[8] + F_["en9_tgv"] and "$0{,}5$ m/s" not in ENONCES_[9] and "trajectoire" not in F_["en10_roue"], "ex9, ex10 : résultats absents des énoncés")
