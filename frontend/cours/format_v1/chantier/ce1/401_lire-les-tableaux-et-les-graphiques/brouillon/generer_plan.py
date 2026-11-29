"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 401 (ordre des exercices identique à la version en ligne)."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_tableau", "c_case", "c_colonne", "c_ligne", "c_ecart", "c_graphique", "c_graduation", "c_lire", "c_total", "c_noms"]
ids = [5238, 5236, 5237, 5241, 5240, 5239, 5243, 5244, 5242, 6600]
alt = {
    "c_tableau": "Tableau du goûter : fruit et gâteau, jeudi et vendredi",
    "c_case": "Case au croisement de la ligne Fruit et de la colonne Vendredi : 9",
    "c_colonne": "Colonne Jeudi : 6 plus 4 égale 10",
    "c_ligne": "Ligne Gâteau : 4 jeudi, 3 vendredi",
    "c_ecart": "Ligne Fruit : 9 moins 6 égale 3 de plus vendredi",
    "c_graphique": "Diagramme en barres : rouge 5, bleu 2, vert 4",
    "c_graduation": "Graduations numérotées : une graduation, un vote",
    "c_lire": "La barre la plus haute : rouge, 5 votes",
    "c_total": "Total : 5 plus 2 plus 4 égale 11 votes",
    "c_noms": "Barres sans noms : on ne sait pas qui gagne",
}
T_ = {"en": "Tableau : élèves à pied ou à vélo, lundi et mardi", "vm": "Case à vélo, mardi : 7 élèves", "lu": "Colonne lundi : 8 plus 5 égale 13",
      "ma": "Colonne mardi : 10 plus 7 égale 17", "ve": "Ligne à vélo : 5 lundi, 7 mardi, 2 de plus", "di": "17 moins 13 égale 4 de plus le mardi"}
V_ = {"en": "Diagramme des votes : Lecture 4, Dessin 3, Ballon 6", "ec": "Écart Ballon Dessin : 6 moins 3 égale 3", "to": "Total : 4 plus 3 plus 6 égale 13",
      "mx": "Ballon : 6 votes, Dessin : 3 votes", "le": "Lecture : 4 votes", "no": "Dessin 3 plus 2 égale 5, total 15 votes"}
D = {1: [T_[k] for k in ["en", "ve", "lu", "ma", "vm", "di"]],
     2: [T_[k] for k in ["en", "vm", "lu", "ma", "ve", "di"]],
     3: [T_[k] for k in ["en", "lu", "vm", "ma", "ve", "di"]],
     4: [V_[k] for k in ["en", "ec", "to", "mx", "le", "no"]],
     5: [V_[k] for k in ["en", "to", "mx", "ec", "le", "no"]],
     6: [V_[k] for k in ["en", "mx", "to", "ec", "le", "no"]],
     7: ["Deux diagrammes : sans noms et complet", "Barres sans noms : qui a 6 votes ?", V_["to"], V_["ec"], V_["le"], V_["no"]],
     8: [T_["en"], "Une seule case : à vélo lundi, 5", "Une addition : mardi, 10 plus 7 égale 17", T_["ma"], T_["ve"], T_["di"]],
     9: [T_[k] for k in ["en", "ma", "lu", "vm", "ve", "di"]],
     10: ["Tableau : BD et albums, équipes A et B", "BD, équipe B : 5", "Albums, équipe A : 4", "Équipe A : 3 plus 4 égale 7",
          "Équipe B : 5 plus 2 égale 7", "BD : B a 2 élèves de plus que A"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"402": cours}, "fiches": {"340": ["c_case", "c_colonne", "c_graduation", "c_total"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
