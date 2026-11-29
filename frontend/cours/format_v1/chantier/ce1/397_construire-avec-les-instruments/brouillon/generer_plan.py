"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 397."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_outils", "c_quadrillage", "c_etape1", "c_etape2", "c_etape3", "c_fermer", "c_controle", "c_triangle", "c_cercle", "c_verifier"]
ids = [5200, 5201, 5202, 5203, 5204, 5205, 5206, 5207, 5208, 6464]
alt = {
    "c_outils": "La règle, l’équerre et le compas",
    "c_quadrillage": "Modèle sur quadrillage et copie : on compte 3 carreaux puis 2",
    "c_etape1": "Étape 1 : AB de 6 cm tracé à la règle",
    "c_etape2": "Étape 2 : équerre en A, AD de 3 cm",
    "c_etape3": "Étape 3 : équerre en B, BC de 3 cm",
    "c_fermer": "Étape 4 : on relie C et D",
    "c_controle": "Étape 5 : rectangle contrôlé, quatre angles droits",
    "c_triangle": "Triangle ABC rectangle en A : 5 cm et 2 cm",
    "c_cercle": "Rectangle et cercle de centre A passant par D",
    "c_verifier": "On vérifie chaque angle à l’équerre",
}
D = {1: ["Carré oblique modèle et quadrillage vide", "De A à B : 2 à droite, 2 en haut", "De B à C : 2 à droite, 2 en bas",
         "Mêmes déplacements, retour à A", "Équerre à chaque sommet", "Quatre côtés égaux, quatre angles droits"],
     2: ["Plan du rectangle de 5 cm sur 3 cm", "AB de 5 cm tracé", "AD de 3 cm avec l’équerre en A", "BC de 3 cm avec l’équerre en B",
         "On relie C et D", "Rectangle contrôlé : 5 cm, 3 cm, angles droits"],
     3: ["Début du rectangle : AB 4 cm, AD 2 cm", "AB et AD déjà tracés", "BC égale AD : 2 cm", "CD égale AB : 4 cm",
         "C placé à 2 cm de B, à angle droit", "Rectangle contrôlé : 4 cm et 2 cm"],
     4: ["Plan du triangle rectangle en A, 4 cm et 3 cm", "AB de 4 cm tracé", "Coin droit de l’équerre sur A", "C placé à 3 cm de A",
         "On relie B et C", "L’angle en A est droit"],
     5: ["Plan du carré de 3 cm et du segment AC", "Quatre côtés de 3 cm", "Les quatre angles droits", "On relie A et C",
         "Deux triangles rectangles", "Pliés sur AC, ils se superposent"],
     6: ["Triangle modèle sur quadrillage et quadrillage vide", "De A à B : 4 carreaux", "De A à C : 3 carreaux",
         "B placé 4 carreaux à droite de A", "C placé 3 carreaux au-dessus de A, triangle fermé", "Modèle et copie identiques"],
     7: ["Plan du rectangle 6 cm sur 2 cm et du cercle", "Côtés de 6 cm, 2 cm, 6 cm et 2 cm", "Les quatre angles droits",
         "Pointe du compas sur A", "Ouverture de A à D : 2 cm", "Rectangle et cercle de centre A passant par D"],
     8: ["Figure de Lina aux quatre côtés égaux", "Quatre côtés de même longueur", "Les quatre angles : droits ou non ?", "Une équerre pour vérifier",
         "Pas encore un carré : angles non vérifiés", "Carré aux angles droits vérifiés"],
     9: ["Consigne : rectangle de 5 cm sur 2 cm", "Les longueurs 5 cm et 2 cm", "Et quatre angles droits", "Première étape : AB de 5 cm",
         "Côtés de 2 cm à angle droit, puis fermer", "Deux rectangles comparés : mêmes mesures"],
     10: ["Début du carré : AB et AD de 4 cm", "BC doit mesurer 4 cm", "CD doit mesurer 4 cm", "C à 4 cm au-dessus de B, angle droit en B",
          "Les quatre angles droits codés", "C à 3 cm de B : faux"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"398": cours}, "fiches": {"336": ["c_outils", "c_quadrillage", "c_etape2", "c_controle"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
