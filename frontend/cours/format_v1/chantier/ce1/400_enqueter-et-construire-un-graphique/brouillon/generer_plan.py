"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 400 (ordre des exercices identique à la version en ligne)."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_question", "c_releve", "c_marques", "c_effectifs", "c_total", "c_diagramme", "c_hauteur", "c_plus", "c_ecart", "c_controle"]
ids = [5228, 5229, 5227, 5230, 5231, 5232, 5235, 5234, 5233, 6491]
alt = {
    "c_question": "Question : quelle couleur préfères-tu, rouge, bleu ou vert",
    "c_releve": "Relevé : une étiquette de couleur par personne",
    "c_marques": "Tableau de marques : une marque par réponse",
    "c_effectifs": "Tableau des effectifs : rouge 3, bleu 5, vert 2",
    "c_total": "Total : 3 plus 5 plus 2 égale 10 personnes",
    "c_diagramme": "Diagramme en barres : une case par personne, numérotées",
    "c_hauteur": "La hauteur de chaque barre est l’effectif",
    "c_plus": "La barre la plus haute : bleu, le plus fréquent",
    "c_ecart": "Écart entre bleu et vert : 5 moins 2 égale 3",
    "c_controle": "Tableau et diagramme : mêmes nombres, total 10",
}
A12 = ["Tableau des effectifs : 4, 3 et 5", "Total : 4 plus 3 plus 5 égale 12", "Diagramme : barres de 4, 3 et 5 cases",
       "Ballon : la barre la plus haute, 5", "Écart : 5 moins 3 égale 2"]
A13 = ["Total : 6 plus 4 plus 3 égale 13", "Diagramme : barres de 6, 4 et 3 cases", "Pomme : la barre la plus haute, 6", "Écart : 6 moins 3 égale 3"]
D = {1: ["Relevé de 12 réponses et tableau vide"] + A12,
     2: ["Relevé de 12 réponses et diagramme vide", "Tableau de marques : 4, 3, 5"] + A12[1:2] + ["Cases coloriées et numérotées : 4, 3, 5"] + A12[3:],
     3: ["Tableau de marques à remplir", "Exemple de relevé : 12 marques"] + A12[1:],
     4: ["Relevé de 12 réponses", "Ballon : 5 réponses, le plus fréquent", A12[1], A12[2], "Dessin 3 et Lecture 4 : pas d’égalité", A12[4]],
     5: ["Relevé de 12 réponses"] + A12[:4] + ["Graphique faux : 11 cases au lieu de 12"],
     6: ["Relevé et 13e réponse : lecture et dessin", "Une seule activité par personne", "Toujours 12 réponses validées", A12[2], A12[3],
         "Nouveaux effectifs : 5, 3, 5, total 13"],
     7: ["Tableau de marques des fruits", "Barre Pomme : 6 personnes"] + A13,
     8: ["Tableau de marques des fruits", "Tableau des effectifs : 6, 4 et 3"] + A13[:3] + ["Tableau et diagramme : mêmes nombres, total 13"],
     9: ["Exemple d’enquête sur les fruits", "Une question et ses choix"] + A13,
     10: ["Trois choix : à pied, vélo, bus, 8 élèves", "Effectifs : 4, 0 et 4", "Total : 4 plus 0 plus 4 égale 8", "Diagramme : barres de 4, 0 et 4",
          "À pied et Bus à égalité : 4 chacun", "Vélo : 0, aucun élève"]}
for k, lst in D.items():
    assert len(lst) == 6, k
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"401": cours}, "fiches": {"339": ["c_marques", "c_total", "c_diagramme", "c_plus"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
