"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 395."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_angle", "c_droit", "c_trois", "c_longueur", "c_carre", "c_rectangle", "c_triangle", "c_polygone", "c_tourne", "c_losange"]
ids = [5182, 5183, 5184, 5185, 5186, 5187, 5188, 5189, 5190, 6450]
alt = {
    "c_angle": "Un angle : un sommet et deux côtés, l’ouverture marquée par un arc",
    "c_droit": "Angle droit : l’équerre colle aux deux côtés, petit carré vert",
    "c_trois": "Trois angles : aigu, droit codé par un petit carré, obtus",
    "c_longueur": "Même angle avec des traits courts puis longs",
    "c_carre": "Carré : quatre côtés égaux et quatre angles droits codés",
    "c_rectangle": "Rectangle : quatre angles droits, côtés opposés égaux",
    "c_triangle": "Triangle rectangle : trois sommets numérotés, un angle droit codé",
    "c_polygone": "Polygone à cinq côtés : cinq sommets numérotés",
    "c_tourne": "Carré tourné avec ses angles droits : toujours un carré",
    "c_losange": "Figure aux quatre côtés égaux sans angle droit : pas un carré",
}
D = {1: ["Trois angles A, B et C à comparer", "Angle A droit : l’équerre colle", "Angle B aigu, moins ouvert que l’équerre",
         "Angle C obtus, plus ouvert que l’équerre", "Même angle avec des traits plus longs", "Le petit carré code l’angle droit"],
     2: ["Figures A, B et C : carré penché, rectangle, triangle", "A : un carré tourné, angles droits codés", "B : un rectangle qui n’est pas carré",
         "C : un triangle rectangle", "Carré penché puis redressé : le même carré", "L’équerre contrôle les angles droits"],
     3: ["Un rectangle à décrire", "Les quatre côtés numérotés", "Les quatre sommets numérotés", "Les quatre angles droits codés",
         "Côtés opposés de même longueur", "Un carré : un rectangle aux côtés égaux"],
     4: ["Une règle, une équerre et le point A", "Premier côté tracé à la règle depuis A", "Coin droit de l’équerre sur A",
         "Un bord de l’équerre sur le premier côté", "Second côté tracé le long de l’équerre", "Angle droit codé par un petit carré"],
     5: ["Figure aux quatre côtés égaux sans angle droit", "Les quatre côtés numérotés", "Quatre côtés égaux comme le carré",
         "Le carré a des angles droits, pas cette figure", "Ce n’est pas un carré", "L’équerre ne colle pas aux coins"],
     6: ["Plan du triangle ABC rectangle en A", "Segment AB de 4 cm", "Coin droit de l’équerre en A", "C placé à 3 cm de A le long de l’équerre",
         "Le côté BC ferme le triangle", "Angle droit en A codé"],
     7: ["Une forme à cinq côtés", "Les cinq côtés numérotés", "Les cinq sommets numérotés", "Un polygone à cinq côtés",
         "Forme tournée : toujours cinq sommets", "Départ marqué pour suivre le contour"],
     8: ["Une feuille, un cahier et des ciseaux", "Coin de feuille : angle droit", "Coin de cahier : angle droit",
         "Ciseaux ouverts : le gabarit ne colle pas", "Ciseaux peu ouverts aigu, très ouverts obtus", "Contrôle d’un coin avec le gabarit"],
     9: ["Rectangle penché ; Lina doute", "Rectangle penché et redressé : mêmes côtés", "Rectangle penché : quatre angles droits",
         "Le rectangle penché reste un rectangle", "Côtés opposés égaux", "Penché pas rectangle barré ; tourné rectangle juste"],
     10: ["Deux triangles A et B", "Trois côtés numérotés dans chaque figure", "A : triangle rectangle vérifié à l’équerre",
          "B : aucun angle droit", "Le code d’angle droit seulement en A", "A tourné reste un triangle rectangle"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"396": cours}, "fiches": {"334": ["c_trois", "c_droit", "c_carre", "c_rectangle"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
