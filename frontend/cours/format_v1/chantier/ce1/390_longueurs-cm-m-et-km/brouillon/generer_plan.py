"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 390."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_regle", "c_decale", "c_erreur", "c_metre", "c_convertir", "c_m_cm", "c_km", "c_unites", "c_comparer", "c_trajet"]
ids = [5137, 5138, 5139, 5140, 5141, 5142, 5143, 5144, 5145, 6433]
alt = {
    "c_regle": "Règle : segment de A au 0 à B au 6, 6 cm", "c_decale": "Segment de 2 à 8 sur la règle : 6 cm comptés",
    "c_erreur": "8 cm barré, 6 cm coché : regarder le départ", "c_metre": "Une bande de 1 m égale 100 cm",
    "c_convertir": "4 bandes de 1 m : 400 cm", "c_m_cm": "1 m et 30 cm égale 130 cm", "c_km": "10 fois 100 m : 1 km égale 1 000 m",
    "c_unites": "Livre en cm, porte en m, villes en km", "c_comparer": "Bandes de 130 cm et 95 cm : écart de 35 cm",
    "c_trajet": "Maison, parc, école : 250 m plus 350 m égale 600 m",
}
D = {1: ["Règle avec un segment de 1 à 8", "Unité : le centimètre", "Départ du segment : 1 cm", "Arrivée du segment : 8 cm",
         "Les centimètres de 1 à 8 comptés : 7 cm", "8 cm barré, 7 cm coché"],
     2: ["Cartes : 1 m égale ? cm et 1 km égale ? m", "1 m égale 100 cm", "1 km égale 10 fois 100 m, 1 000 m", "Un cahier mesuré en centimètres",
         "2 bandes de 1 m : 200 cm", "1 km égale 1 000 m, même trajet"],
     3: ["Règle pour tracer 8 cm", "Point A en face du 0", "Point B en face du 8", "Segment tracé de A à B", "Contrôle : 8 cm",
         "Segments de 8 cm et 5 cm : 3 cm de moins"],
     4: ["Cartes : 2 m, 1 m 47 cm, 3 m 5 cm", "2 m égale 200 cm", "1 m et 47 cm égale 147 cm", "3 m égale 300 cm", "3 m et 5 cm égale 305 cm",
         "350 cm barré, 305 cm coché"],
     5: ["A : 1 m et 8 cm ; B : 98 cm", "Même unité pour comparer", "1 m et 8 cm égale 108 cm", "Bande A de 108 cm plus longue que B de 98 cm",
         "Écart de 10 cm entre les bandes", "Bandes alignées, on mesure le bout"],
     6: ["Segment entre 6 et 7 cm sur la règle", "Plus long que 6 cm", "Plus court que 7 cm", "Entre 6 cm et 7 cm", "5 cm : trop court",
         "Le bout du segment entre 6 et 7"],
     7: ["Bande de 136 cm : 48 cm coupés, reste inconnu", "Au départ : 136 cm", "Barres et calcul 136 moins 48", "136 moins 40 égale 96",
         "96 moins 8 égale 88", "48 plus 88 égale 136"],
     8: ["Trajet école, mairie, piscine : 450 m et 350 m", "Les deux étapes du trajet", "400 plus 300 égale 700 m", "50 plus 50 égale 100 m",
         "700 plus 100 égale 800 m", "1 000 m : 800 parcourus, il manque 200 m"],
     9: ["Un livre, une porte, deux villes", "Le livre : en centimètres", "La porte : en mètres", "Entre deux villes : en kilomètres",
         "Une trousse : 20 cm coché", "Mesurer le livre avec la règle"],
     10: ["Règle avec un segment de 2 à 9", "Départ 2 cm, arrivée 9 cm", "9 moins 2 égale 7 cm", "1 m et 25 cm égale 125 cm",
          "Bande de 125 cm : 7 cm coupés, reste 118 cm", "118 plus 7 égale 125"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"391": cours}, "fiches": {"329": ["c_decale", "c_m_cm", "c_km", "c_unites"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
