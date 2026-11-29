"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 386."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_question", "c_partager", "c_grouper", "c_table", "c_reste", "c_reste_part", "c_erreur", "c_dix", "c_page", "c_verifier"]
ids = [5101, 5102, 5103, 5104, 5105, 5106, 5107, 5108, 5109, 6429]
alt = {
    "c_question": "Partager : une part ? Grouper : combien de groupes ?",
    "c_partager": "20 objets partagés en 4 sacs de 5",
    "c_grouper": "20 objets en 4 groupes de 5 numérotés",
    "c_table": "Table de 5 : bonds de 5 jusqu’à 20 ; dans 17 il y a 3 fois 5",
    "c_reste": "17 objets : 3 groupes de 5 et un reste de 2",
    "c_reste_part": "3 groupes complets de 5, reste 2",
    "c_erreur": "4 groupes de 5 font 20, trop ; 3 groupes et reste 2",
    "c_dix": "35 : 3 barres de dix et un reste de 5",
    "c_page": "35 photos rangées : 3 pages pleines et 1 page de plus",
    "c_verifier": "3 fois 5 égale 15, puis 15 plus 2 égale 17",
}
D = {1: ("36 cartes pour 4 enfants", "4 sacs de 9 cartes", "9 cartes par enfant", "9 fois 4 égale 36, plus 0"),
     2: ("54 enfants en équipes de 6", "9 groupes de 6 enfants", "9 équipes numérotées", "9 fois 6 égale 54, plus 0"),
     3: ("80 perles en 10 parts", "10 sacs de 8 perles", "8 perles par part", "8 fois 10 égale 80, plus 0"),
     4: ("120 cartes en paquets de 10", "12 barres de dix", "12 paquets numérotés", "12 fois 10 égale 120, plus 0"),
     5: ("25 photos en pages de 10", "2 barres de dix et 5 photos", "2 pages pleines et 1 page de plus : 3 pages", "2 fois 10 égale 20, plus 5 égale 25"),
     6: ("41 œufs en boîtes de 6", "6 boîtes de 6 et un reste de 5", "6 boîtes complètes numérotées", "6 fois 6 égale 36, plus 5 égale 41"),
     7: ("150 cartes pour 5 groupes", "5 sacs de 3 barres de dix", "30 cartes par groupe", "30 fois 5 égale 150, plus 0"),
     8: ("189 images en pages de 10", "18 barres de dix et un reste de 9", "18 pages pleines et 1 page de plus : 19 pages",
         "18 fois 10 égale 180, plus 9 égale 189"),
     9: ("Noé dit : 75 œufs, il faut 13 boîtes de 6", "12 boîtes de 6 et un reste de 3", "12 boîtes, pas 13", "12 fois 6 égale 72, plus 3 égale 75"),
     10: ("27 billes dans 4 sachets", "4 sachets de 6 billes et un reste de 3", "6 billes par sachet", "6 fois 4 égale 24, plus 3 égale 27")}
for k, (en, dessin, rep, verif) in D.items():
    alt.update({f"en{k}": en, f"ex{k}_q1": en + " : ce que l’on cherche", f"ex{k}_q2": dessin + " : le produit",
                f"ex{k}_q3": dessin + " : le reste", f"ex{k}_q4": rep, f"ex{k}_q5": "Vérification : " + verif})
plan = {"cours": {"387": cours}, "fiches": {"325": ["c_question", "c_reste_part", "c_page", "c_verifier"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
