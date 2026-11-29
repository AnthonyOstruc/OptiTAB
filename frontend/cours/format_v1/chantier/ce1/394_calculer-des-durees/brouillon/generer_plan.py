"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 394."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_instant", "c_heure", "c_quarts", "c_frise", "c_total", "c_fin", "c_debut", "c_convertir", "c_comparer", "c_piege"]
ids = [5173, 5174, 5175, 5176, 5177, 5178, 5179, 5180, 5181, 6449]
alt = {
    "c_instant": "Un horaire : horloge à 8 h ; une durée : 20 minutes colorées sur un cadran",
    "c_heure": "Barre de 60 minutes partagée en quatre quarts d’heure de 15 minutes",
    "c_quarts": "Cadrans : 15 min un quart d’heure, 30 min une demi-heure, 45 min trois quarts",
    "c_frise": "Frise de 13 h 45 à 14 h 20 : bonds de 15 min puis de 20 min",
    "c_total": "Frise : 15 plus 20 égale 35 minutes",
    "c_fin": "Frise : 11 h 10 plus 20 minutes, fin à 11 h 30",
    "c_debut": "Frise : on recule d’une heure depuis 19 h, début à 18 h",
    "c_convertir": "Barre de 80 minutes : 1 h et 20 min",
    "c_comparer": "Barres : 70 min dure 10 min de plus que 1 h",
    "c_piege": "Une heure ne vaut pas 100 minutes mais 60 minutes",
}
D = {1: ["Horloges du début 9 h 30 et de la fin 10 h 15", "Frise : l’heure entière 10 h", "Frise : bond de 30 min jusqu’à 10 h",
         "Frise : bond de 15 min jusqu’à 10 h 15", "Frise : 30 plus 15 égale 45 minutes", "Frise : 9 h 30 plus 45 min donne 10 h 15"],
     2: ["Cartes 1 h, 2 h et 1 h 30 min à convertir", "Barre : 1 h égale 60 minutes", "Barre : 60 plus 60 égale 120 minutes",
         "Barre : 60 plus 30 égale 90 minutes", "90 min s’écrit 1 h 30 min", "130 min barré, 90 min juste"],
     3: ["Cartes 2 h et 130 min à comparer", "2 h et 130 min : pas la même unité", "Barre : 2 h égale 120 minutes",
         "Barres : 130 min plus long que 120 min", "Écart de 10 minutes", "130 min égale 2 h 10 min"],
     4: ["Horloges du début 15 h 45 et de la fin 16 h 15", "Frise : l’heure ronde 16 h", "Frise : bond de 15 min jusqu’à 16 h",
         "Frise : bond de 15 min jusqu’à 16 h 15", "Frise : 15 plus 15 égale 30 minutes", "Cadran : 30 minutes, une demi-heure"],
     5: ["Cadrans des deux jeux : quart d’heure et demi-heure", "Cadran : jeu 1, 15 minutes", "Cadran : jeu 2, 30 minutes",
         "Cadran : 15 plus 30 égale 45 minutes", "Cadran : trois quarts d’heure", "Cadran : il manque 15 minutes pour 1 h"],
     6: ["Horloge du début 10 h 30, durée 30 minutes", "Cadran : une demi-heure, 30 minutes", "Frise : après 10 h 30 vient 11 h",
         "Frise : bond de 30 minutes jusqu’à 11 h", "Horloge de la fin : 11 h", "Frise : 10 h 45 ne donne que 15 minutes"],
     7: ["Frise : lecture de 14 h 15 à 15 h, puis dessin de 30 min", "Frise : lecture de 45 minutes", "Cadran : dessin de 30 minutes",
         "Barre : 45 plus 30 égale 75 minutes", "Barre : 75 min égale 1 h 15 min", "Frise : fin du dessin à 15 h 30"],
     8: ["Frise : film d’une heure, fin à 17 h 30, début inconnu", "Frise : on connaît la fin 17 h 30", "Frise : on recule d’une heure",
         "Frise : début du film à 16 h 30", "Frise : 16 h 30 plus 1 h donne 17 h 30", "18 h 30 barré, 16 h 30 juste"],
     9: ["Noé dit : 915 moins 830 égale 85 minutes", "1 h égale 100 min barré, 1 h égale 60 min juste", "Frise : de 8 h 30 à 9 h, 30 minutes",
         "Frise : de 9 h à 9 h 15, 15 minutes", "Frise : 30 plus 15 égale 45 minutes", "Frise : deux bonds font 45 minutes"],
     10: ["Frise de l’atelier : de 15 h 45 à 16 h 30", "Frise : bond de 15 minutes jusqu’à 16 h", "Frise : bond de 30 minutes jusqu’à 16 h 30",
          "Frise : 15 plus 30 égale 45 minutes", "Barres : 45 min, 15 min de plus que 30 min", "Frise : on recule de 45 min jusqu’à 15 h 45"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"395": cours}, "fiches": {"333": ["c_heure", "c_frise", "c_debut", "c_piege"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
