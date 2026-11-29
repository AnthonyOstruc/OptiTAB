"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 399 (ordre des exercices identique à la version en ligne)."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_plan", "c_legende", "c_repere", "c_pion", "c_avancer", "c_tourner", "c_droite", "c_trajet", "c_programme", "c_verifier"]
ids = [5218, 5219, 5220, 5223, 5221, 5222, 5225, 5224, 5226, 6490]
alt = {
    "c_plan": "Plan d’une école vu de dessus : classe, cour, cantine",
    "c_legende": "Plan avec une légende de couleurs",
    "c_repere": "Pièce vue de dessus : le bureau près de la porte, l’armoire loin",
    "c_pion": "Pion orange sur un quadrillage, flèche verte du regard",
    "c_avancer": "Le pion avance de 3 cases tout droit",
    "c_tourner": "Le pion tourne à droite : un quart de tour sur place",
    "c_droite": "Pion qui regarde vers le bas : sa droite est à gauche du plan",
    "c_trajet": "Trajet : avance de 2, tourne à droite, avance de 3",
    "c_programme": "Programme : départ, regard, puis les instructions",
    "c_verifier": "Trajet refait pour vérifier l’arrivée",
}
D = {1: ["Plateau : pion en D regardant vers le haut, consignes", "Regard vers le haut", "Il avance de 2 cases", "Quart de tour sur place, même case",
         "Une case vers la droite du plan", "Arrivée : 2 au-dessus et 1 à droite de D"],
     2: ["Exemple de plan d’école vu de dessus", "On regarde les lieux de dessus", "La classe, la cour et la cantine coloriées",
         "Plan avec une légende", "Flèches entre lieux voisins", "Plan simple et lisible"],
     3: ["Pièce vue de dessus avec une porte", "La porte comme repère", "Le bureau, près de la porte", "L’armoire, loin de la porte",
         "Le même repère pour vérifier", "L’armoire près du mur du fond, loin de la porte"],
     4: ["Plateau avec un départ D, trajet à coder", "Le départ D et la flèche du regard", "Tourner à droite ou à gauche, sans avancer",
         "Avancer de 3 cases", "Programme de 7 instructions et 3 virages", "Un camarade suit le trajet"],
     5: ["Pion qui regarde vers la droite", "Regard vers la droite du plan", "Après le quart de tour : vers le bas", "Toujours sur la même case",
         "Une case vers le bas", "Quart de tour à gauche : vers le haut"],
     6: ["Plateau : pion en D, cinq consignes", "2 cases au-dessus de D", "Déplacement vers la droite", "Déplacement vers le bas",
         "Arrivée sur la même ligne que D", "3 cases à droite de D, regard vers le bas"],
     7: ["Photo vue du dessus et plan du même lieu", "L’école et la cour repérées sur les deux", "Le plan simplifie la photo",
         "Les deux dans le même sens", "Mêmes places et mêmes voisins", "Un repère commun sur les deux"],
     8: ["Plateau : pion en D, huit consignes", "1 vers le haut puis 2 vers la droite", "1 vers le bas puis 2 vers la gauche",
         "Retour au départ D", "Regard vers le haut après le dernier virage", "4 déplacements et 4 virages"],
     9: ["Noé croit que tourner, c’est aller à droite", "Le pion reste sur sa case", "Seul le regard change", "Il faut connaître le regard du pion",
         "Regard à gauche, tourne à droite : vers le haut", "Pion déplacé barré, pion pivoté juste"],
     10: ["Plateau : pion de Lina en D, cinq consignes", "Regard vers la droite du plan", "2 cases à droite de D", "Quart de tour à gauche : vers le haut",
          "Dernière avancée vers la droite", "Arrivée : 3 à droite, 1 au-dessus, regard à droite"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"400": cours}, "fiches": {"338": ["c_plan", "c_avancer", "c_tourner", "c_trajet"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
