"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 385."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_histoire", "c_etapes", "c_pose1", "c_pose2", "c_verifier", "c_barres", "c_barres_pose", "c_barres_etapes", "c_achat", "c_achat_etapes"]
ids = [5092, 5093, 5094, 5095, 5096, 5097, 5098, 5099, 5100, 6428]
alt = {
    "c_histoire": "50, plus 25, puis moins 30, sur une droite",
    "c_etapes": "Étape 1 : 50 plus 25 égale 75 ; étape 2 : 75 moins 30 égale 45",
    "c_pose1": "Addition posée : 50 plus 25 égale 75",
    "c_pose2": "Soustraction posée : 75 moins 30 égale 45",
    "c_verifier": "Addition posée : 45 plus 30 égale 75",
    "c_barres": "300 perles : 140 rouges, 70 bleues, vertes inconnues",
    "c_barres_pose": "Addition posée : 140 plus 70 égale 210",
    "c_barres_etapes": "Étape 1 : 140 plus 70 égale 210 ; étape 2 : 300 moins 210 égale 90",
    "c_achat": "3 sacs de 6 : 3 fois 6 égale 18, et un stylo à 4 euros",
    "c_achat_etapes": "Étape 1 : 3 fois 6 égale 18 ; étape 2 : 18 plus 4 égale 22",
}
D = {1: ("125, plus 38, puis moins 47", "125 plus 38 égale 163", "163 moins 47", "163 moins 47 égale 116", "116 plus 47 égale 163"),
     2: ("245 perles : 86 rouges, 74 bleues, vertes inconnues", "86 plus 74 égale 160", "245 moins 160", "245 moins 160 égale 85", "85 plus 160 égale 245"),
     3: ("43, moins 18, puis plus 27", "43 moins 18 égale 25", "25 plus 27", "25 plus 27 égale 52", "52 moins 27 égale 25"),
     4: ("6 sachets de 2 euros et un cahier à 5 euros", "6 fois 2 égale 12", "12 plus 5", "12 plus 5 égale 17", "17 moins 5 égale 12"),
     5: ("7 sachets de 4 euros, on donne 50 euros", "7 fois 4 égale 28", "50 moins 28", "50 moins 28 égale 22", "22 plus 28 égale 50"),
     6: ("Cahier 3 euros et pochette 2 euros pour chacun des 8 enfants", "3 plus 2 égale 5", "8 fois 5", "8 lignes de 5 : 8 fois 5 égale 40",
         "5 colonnes de 8 : 5 fois 8 égale 40"),
     7: ("5 sacs de 6 balles et 9 balles seules", "5 fois 6 égale 30", "30 plus 9", "30 plus 9 égale 39", "39 moins 9 égale 30"),
     8: ("260 places : 135 le matin, 78 l’après-midi, libres inconnues", "135 plus 78 égale 213", "260 moins 213", "260 moins 213 égale 47",
         "47 plus 213 égale 260"),
     9: ("Lina dit : j’ai acheté 4 livres à 5 euros, il me reste 26 euros", "4 fois 5 égale 20", "30 moins 20", "30 moins 20 égale 10, pas 26",
         "10 plus 20 égale 30"),
     10: ("4 boîtes de 8 craies, on utilise 11 craies", "4 fois 8 égale 32", "32 moins 11", "32 moins 11 égale 21", "21 plus 11 égale 32")}
for k, (en, q2, c2, q4, q5) in D.items():
    alt.update({f"en{k}": en, f"ex{k}_q1": en + " : d’abord l’étape 1", f"ex{k}_q2": "Étape 1 : " + q2,
                f"ex{k}_q3": "Les deux étapes : " + q2 + ", puis " + c2, f"ex{k}_q4": "Étape 2 : " + q4, f"ex{k}_q5": "Vérification : " + q5})
plan = {"cours": {"386": cours}, "fiches": {"324": ["c_etapes", "c_barres_etapes", "c_achat_etapes", "c_verifier"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
