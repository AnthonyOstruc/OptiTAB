"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 392."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_pieces", "c_cent", "c_lire", "c_virgule", "c_zero", "c_convertir", "c_comparer", "c_somme", "c_monnaie", "c_billets"]
ids = [5155, 5156, 5157, 5158, 5159, 5160, 5161, 5162, 5163, 6435]
alt = {
    "c_pieces": "Pièces : 2 €, 1 €, 50, 20, 10, 5, 2 et 1 centimes", "c_cent": "1 € égale 100 centimes", "c_lire": "2 €, 20 c et 10 c : 2,30 €",
    "c_virgule": "3,05 € : 3 pour les euros, 05 pour les centimes", "c_zero": "3,5 € barré, 3,05 € coché pour 3 € et 5 centimes",
    "c_convertir": "3,05 € égale 305 centimes", "c_comparer": "0,60 € plus petit que 1 €, plus petit que 2,30 €", "c_somme": "Addition posée : 230 plus 60 égale 290 c",
    "c_monnaie": "De 650 à 1 000 centimes : 350 centimes rendus", "c_billets": "Billets de 5 €, 10 € et 20 €",
}
D = {1: ["Pièces : 1 €, 50 c, 10 c et 5 c", "La pièce de 1 € entourée", "50 plus 10 plus 5 égale 65 centimes", "1 € et 65 centimes écrits", "Étiquette 1,65 €",
         "100 plus 65 égale 165 centimes"],
     2: ["Étiquettes : 1 €, 2,40 €, 0,85 €", "1 € égale 100 centimes", "2,40 € égale 240 centimes", "0,85 € égale 85 centimes", "0,85 € : le plus petit prix",
         "240 centimes égale 2,40 €"],
     3: ["Cartes : 4 € et 5 c, 4 € et 50 c, 9 €", "4 € et 5 c égale 4,05 €", "4 € et 50 c égale 4,50 €", "9 € égale 9,00 €", "4,05 € plus petit que 4,50 €",
         "De 405 à 450 centimes : 45 centimes"],
     4: ["Étiquettes : 2,50 €, 2,05 €, 1,90 €, 2 €", "2 € égale 2,00 €", "1,90 € : le plus petit", "2,50 € : le plus grand", "1,90 €, 2 €, 2,05 €, 2,50 € rangés",
         "De 190 à 200 centimes : 10 centimes"],
     5: ["Pièces de 50 c, 20 c et 10 c", "50 plus 20 plus 10 égale 80 centimes", "4 pièces de 20 c égale 80 centimes", "3 pièces et 4 pièces",
         "3 pièces ou 4 pièces : 80 c tous les deux", "100 centimes : 80 c, il manque 20 c"],
     6: ["Étiquettes : cahier 1,25 €, crayon 0,75 €", "1,25 € égale 125 centimes", "0,75 € égale 75 centimes", "125 plus 75 égale 200 centimes",
         "200 centimes égale 2 €", "Une pièce de 2 € : juste"],
     7: ["Étiquette 3,80 € et billet de 5 €", "5 € égale 500 centimes", "3,80 € égale 380 centimes", "De 380 à 500 centimes : 120 centimes",
         "1 € et 20 c égale 1,20 €", "380 plus 120 égale 500 centimes"],
     8: ["Étiquettes 2,45 € et 1,35 €, billet de 5 €", "245 centimes et 135 centimes", "245 plus 135 égale 380 centimes", "380 centimes égale 3,80 €",
         "De 380 à 500 centimes : 120 centimes", "1 € et 20 c : 1,20 € de monnaie"],
     9: ["Lina dit : 12 € valent moins que 60 centimes", "12 € et 60 c : deux unités différentes", "1 € égale 100 centimes",
         "60 centimes : moins que 100 centimes", "12 € égale 1 200 centimes", "Même unité pour comparer"],
     10: ["Étiquettes 2,05 € et 0,95 €, billet de 5 €", "205 centimes et 95 centimes", "205 plus 95 égale 300 c, 3 €", "De 300 à 500 centimes : 200 centimes",
          "Une pièce de 2 € suffit", "3 € plus 2 € égale 5 €"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"393": cours}, "fiches": {"331": ["c_cent", "c_virgule", "c_convertir", "c_monnaie"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
