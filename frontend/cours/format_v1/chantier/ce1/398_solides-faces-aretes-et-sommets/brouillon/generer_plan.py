"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 398."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_solides", "c_ronds", "c_face", "c_arete", "c_sommet", "c_compter", "c_pave", "c_pyramide", "c_cache", "c_objets"]
ids = [5209, 5210, 5211, 5212, 5213, 5214, 5215, 5216, 5217, 6477]
alt = {
    "c_solides": "Un cube, un pavé droit et une pyramide",
    "c_ronds": "Une boule, un cylindre et un cône",
    "c_face": "Cube avec une face coloriée : une surface plate",
    "c_arete": "Cube aux arêtes en bleu : là où deux faces se touchent",
    "c_sommet": "Cube aux sommets en rouge : les coins",
    "c_compter": "Cube : 6 faces, 12 arêtes, 8 sommets",
    "c_pave": "Pavé droit aux faces rectangulaires",
    "c_pyramide": "Pyramide à base carrée : 5 faces, 5 sommets",
    "c_cache": "Pavé droit : arêtes cachées en tirets",
    "c_objets": "Un dé est un cube, une boîte un pavé, une conserve un cylindre",
}
D = {1: ["Six solides A à F", "A : un cube ; B : un pavé droit", "C : une boule toute ronde", "D : un cylindre", "E : un cône à pointe", "F : une pyramide à base carrée"],
     2: ["Un cube vu en perspective", "Une face : un carré", "3 faces vues et 3 cachées : 6 faces", "Les 12 arêtes en bleu",
         "Les 8 sommets numérotés", "Ce qui est compté est marqué en vert"],
     3: ["Un pavé droit en perspective", "Des faces rectangulaires", "3 faces vues et 3 cachées : 6 faces", "Les 12 arêtes en bleu",
         "Les 8 sommets numérotés", "Cube aux carrés égaux, pavé aux rectangles"],
     4: ["Une pyramide à base carrée", "La base : un carré", "La base a 4 côtés", "4 faces triangulaires",
         "4 triangles et 1 carré : 5 faces", "Ne pas oublier la base carrée"],
     5: ["Squelette de cube : tiges et boules", "Une tige est une arête", "Une boule est un sommet", "12 tiges pour les arêtes", "8 boules pour les sommets",
         "3 tiges se rejoignent à chaque boule"],
     6: ["Patron réduit : un carré et quatre triangles", "La base est le carré", "Les 4 triangles numérotés",
         "Bases des triangles contre les côtés du carré", "Les 4 pointes réunies au sommet", "Pyramide assemblée et vérifiée"],
     7: ["Une boîte de conserve et une balle pleine", "La conserve est un cylindre", "La balle est une boule", "La boule n’a aucune face plate",
         "Le cylindre a 2 bases plates en disque", "Cylindre et boule : formes différentes"],
     8: ["Pavé droit dessiné : 3 faces visibles", "Le pavé réel a 6 faces", "3 faces vues coloriées", "3 faces cachées en rouge",
         "Les faces cachées existent", "On tourne la boîte pour voir les 6 faces"],
     9: ["Modèle : deux cubes et un troisième sur celui de gauche", "Trois cubes séparés", "Deux cubes côte à côte",
         "Le troisième sur le cube de gauche", "À droite : ce n’est plus le modèle", "Modèle et copie identiques"],
     10: ["Squelette de pyramide à base carrée", "4 tiges autour de la base", "4 tiges vers la pointe", "4 plus 4 égale 8 tiges",
          "4 boules pour la base", "4 plus 1 égale 5 boules"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"399": cours}, "fiches": {"337": ["c_solides", "c_ronds", "c_compter", "c_cache"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
