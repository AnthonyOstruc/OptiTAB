"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 396."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_aligne", "c_pas_aligne", "c_milieu", "c_pliage", "c_mesure", "c_compas", "c_cercle", "c_rayon", "c_disque", "c_glisse"]
ids = [5191, 5192, 5193, 5194, 5195, 5196, 5197, 5198, 5199, 6463]
alt = {
    "c_aligne": "Règle posée contre A et C : B touche le bord, les points sont alignés",
    "c_pas_aligne": "B n’est pas sur le bord de la règle : pas alignés",
    "c_milieu": "Segment AB et son milieu M : AM égale MB",
    "c_pliage": "Bande pliée : A posé sur B, le pli donne le milieu",
    "c_mesure": "AB de 4 cm : M placé à 2 cm de A",
    "c_compas": "Compas : pointe sur le centre O, la mine trace le cercle",
    "c_cercle": "Cercle : tous les points à la même distance de O",
    "c_rayon": "Ouverture du compas égale à la distance OA",
    "c_disque": "Cercle : le contour ; disque : contour et intérieur",
    "c_glisse": "Pointe qui glisse : tracé faux ; pointe fixe : vrai cercle",
}
D = {1: ["Trois points A, B et C", "La règle, outil pour vérifier", "Règle posée contre A et C", "B touche le même bord", "A, B et C alignés",
         "D hors du trait : pas alignés"],
     2: ["Segment AB de 6 cm sur une bande", "Pliage : A posé sur B", "Le pli coupe le segment en M, le milieu", "Longueur AM égale 3 cm",
         "Longueur MB égale 3 cm", "3 plus 3 égale 6 cm"],
     3: ["Points O et A à 3 cm", "Pointe du compas sur O", "Ouverture de O à A, 3 cm", "Arc en cours : la pointe reste sur O",
         "Ouverture qui change : tracé faux", "Chaque point du cercle à 3 cm de O"],
     4: ["Cercle de centre O avec le point A", "Le centre du cercle : O", "A sur le contour", "O à l’intérieur, pas sur le contour",
         "Distances égales entre O et le cercle", "Le compas refait le cercle"],
     5: ["Règle : A, B, C alignés et D en dehors", "A, B et C sur un même trait", "D en dehors du trait", "La règle posée contre A et C",
         "Le bord touche A, B, C mais pas D", "Contrôle à la règle"],
     6: ["Un cercle à colorier", "Le cercle : le contour", "Intérieur colorié", "Un disque colorié", "Le centre O est dans le disque", "Cercle et disque côte à côte"],
     7: ["Segment AB de 10 cm et son milieu M", "Deux parties de même longueur", "Longueur AM égale 5 cm", "Longueur MB égale 5 cm", "5 plus 5 égale 10 cm",
         "Point à 4 cm et 6 cm : pas le milieu"],
     8: ["Centre O et ouvertures de 2 cm et 3 cm", "Le même centre O", "Premier cercle de 2 cm", "Second cercle de 3 cm, même centre",
         "Les deux cercles ne se touchent pas", "Mesures 2 cm et 3 cm depuis O"],
     9: ["Tracé de Noé avec la pointe qui a glissé", "O devait rester fixe", "La pointe bouge : le centre change", "Ce n’est pas le cercle demandé",
         "Pointe fixe sur O", "Même distance à O en plusieurs points"],
     10: ["Segment AB de 8 cm", "Longueur AM égale 4 cm", "Longueur MB égale 4 cm", "Le centre du cercle : M", "Compas ouvert de M à A : 4 cm",
          "Cercle de centre M passant par A et B"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"397": cours}, "fiches": {"335": ["c_aligne", "c_milieu", "c_cercle", "c_disque"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
