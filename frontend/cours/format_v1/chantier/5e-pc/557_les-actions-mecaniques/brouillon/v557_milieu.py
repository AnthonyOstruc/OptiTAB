TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig557", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["559"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["497"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : jamais « force », « newton », « poids », « vecteur », ni équilibre des forces
for mot_ in (r"\b[Ff]orces?\b", r"\bnewtons?\b", r"\b\d+\s*N\b", r"\bpoids\b", r"\bvecteurs?\b", r"\bcompens", r"s’équilibrent", r"\b[Ii]ons?\b", r"\batomes?\b",
             r"\bmolécules?\b", r"Type brevet", r"\bgravitation"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
for nom_, fig_ in F_.items():
    ok(re.search(r"\bforces?\b|\bnewton|\bpoids\b", fig_) is None, f"{nom_} : aucun vocabulaire de 4e dans la figure")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- aimants : pôles face à face
def face_(g, d):
    """Pôles face à face : dernier pôle de l'aimant de gauche, premier de l'aimant de droite."""
    return g[-1], d[0]


def nature_(g, d):
    a, b = face_(g, d)
    return "répulsion" if a == b else "attraction"


ok(nature_("NS", "NS") == "attraction" and nature_("NS", "SN") == "répulsion", "c_aimants : 1re rangée attraction, 2e rangée répulsion")
ok(F_["c_aimants"].count("s’attirent") == 1 and F_["c_aimants"].count("se repoussent") == 1, "c_aimants : légendes présentes")
ok(nature_("NS", "SN") == "répulsion" and face_("NS", "SN") == ("S", "S") and "S face à S : répulsion" in F_["ex6_cor"], "ex6 A : S face à S, répulsion")
ok(nature_("NS", "NS") == "attraction" and face_("NS", "NS") == ("S", "N") and "S face à N : attraction" in F_["ex6_cor"], "ex6 B : S face à N, attraction")
ok("S face à S" in CORRIGES_[5] and "S face à N" in CORRIGES_[5] and "N face à N" not in CORRIGES_[5], "ex6 : corrigé cohérent avec le schéma")

# ---------------------------------------------------------------- diagrammes objet-interactions : contact = trait plein, distance = pointillés
def traits_(nom):
    f = F_[nom]
    return f.count("line width=1.3pt,solid"), f.count("line width=1.3pt,dashed")


attendus_ = {"c_doi_ballon": (2, 1), "ex5_cor": (1, 1), "ex5_cor2": (2, 1), "ex8_cor": (1, 1), "ex9_cor2": (2, 1), "ex10_cor": (2, 1)}
for nom_, (pl_, pt_) in attendus_.items():
    p_, d_ = traits_(nom_)
    ok((p_ - 1, d_ - 1) == (pl_, pt_), f"{nom_} : {pl_} trait(s) plein(s) (contact) et {pt_} en pointillés (Terre, à distance) + légende")
for nom_ in attendus_:
    ok("Terre" in F_[nom_], f"{nom_} : la Terre figure dans le diagramme")
ok(traits_("c_doi_livre") == (1, 1), "c_doi_livre : table en contact, Terre à distance")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_situations"] for m in ("acteur", "receveur", "contact", "distance")), "ex1 : réponses absentes du schéma")
ok(all(m not in F_["en2_actions"] for m in ("contact", "distance", "Terre")), "ex2 : réponses absentes du schéma")
ok(all(m not in F_["en3_effets"] for m in ("mouvement", "vitesse", "trajectoire", "déform")), "ex3 : effets absents du schéma de l’énoncé")
ok(all(m not in F_["en4_loc"] for m in ("localisée", "répartie")), "ex4 : réponses absentes du schéma")
ok(all(m not in F_["en6_aimants"] for m in ("attraction", "répulsion")), "ex6 : réponses absentes du schéma")
ok(all(m not in F_["en7_but"] + F_["en9_billard"] for m in ("contact", "distance", "Terre", "dashed,-")), "ex7, ex9 : réponses absentes des schémas")
ok("Terre" not in F_["en8_parachute"] + F_["en10_voilier"], "ex8, ex10 : la Terre n’est pas nommée dans les énoncés")
