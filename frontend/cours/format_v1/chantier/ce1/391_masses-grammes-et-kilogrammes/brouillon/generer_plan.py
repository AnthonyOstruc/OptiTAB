"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 391."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_balance", "c_penche", "c_kilo", "c_deux_kg", "c_numerique", "c_tare", "c_ajouter", "c_comparer", "c_unite", "c_complement"]
ids = [5146, 5147, 5148, 5149, 5150, 5151, 5152, 5153, 5154, 6434]
alt = {
    "c_balance": "Balance en équilibre : boîte contre 300 g, 100 g et 50 g, 450 g", "c_penche": "Balance penchée : le plateau le plus bas porte le plus lourd",
    "c_kilo": "10 fois 100 g : 1 kg égale 1 000 g", "c_deux_kg": "2 kg égale 2 000 g", "c_numerique": "Balance numérique : farine 380 g",
    "c_tare": "Tare : le bol vide affiche 0 g", "c_ajouter": "300 g plus 150 g égale 450 g", "c_comparer": "90 g, 300 g, 800 g, 1 kg rangés",
    "c_unite": "5 kg barré, 5 g coché pour une petite pièce", "c_complement": "1 000 g : 700 g, il manque 300 g",
}
D = {1: ["Balance en équilibre : boîte contre 500 g, 200 g et 20 g", "Équilibre : même masse sur les deux plateaux", "Masses : 500 g, 200 g et 20 g",
         "500 plus 200 égale 700 g", "700 plus 20 égale 720 g", "1 000 g : 720 g, il manque 280 g"],
     2: ["Paquet de sucre 1 kg et sachet de 100 g", "10 fois 100 g : 1 kg égale 1 000 g", "1 kg et 1 000 g : même masse",
         "Le sachet de 100 g monte : plus léger que 1 kg", "10 sachets de 100 g égale 1 kg", "10 contenus contre 1 kg : équilibre"],
     3: ["Cartes : 750 g, 1 kg, 80 g, 500 g", "1 kg à réécrire", "1 kg égale 1 000 g", "80 g : la plus légère", "80 g, 500 g, 750 g, 1 kg rangés",
         "750 g plus 250 g égale 1 000 g"],
     4: ["Une gomme : 20 g ou 20 kg ?", "20 kg barré, 20 g coché", "20 kg : beaucoup trop lourd pour une gomme", "Balance numérique pour vérifier",
         "La gomme pèse 20 g", "Tare : le récipient vide affiche 0 g"],
     5: ["Boîte de 400 g, on ajoute 250 g", "La masse augmente", "400 g plus 200 g égale 600 g", "600 g plus 50 g égale 650 g",
         "650 g plus léger que 1 kg", "650 g moins 250 g égale 400 g"],
     6: ["Balance : 800 g contre 1 kg", "1 kg égale 1 000 g", "1 000 g : 800 g, il manque 200 g", "100 g plus 100 g égale 200 g",
         "820 g barré : pas assez", "800 g, 100 g, 100 g contre 1 kg : équilibre"],
     7: ["Sachet de 850 g, on retire 175 g", "Au départ : 850 g", "850 g moins 100 g égale 750 g", "750 g moins 70 g égale 680 g",
         "680 g moins 5 g égale 675 g", "675 plus 175 égale 850"],
     8: ["Un gros carton vide et une petite boîte de cailloux", "En regardant, on ne sait pas", "On soupèse avec les mains", "La balance compare",
         "Le plateau des cailloux descend : le plus lourd", "Balance en équilibre : même masse"],
     9: ["Relevé : A 80 g, B 250 g, C 1 kg", "Noter objet, nombre, unité", "1 kg égale 1 000 g", "A, B, C rangés du plus léger au plus lourd",
         "80 g plus 170 g égale 250 g", "Balance à zéro, on pèse à nouveau"],
     10: ["Bol vide 50 g ; bol avec graines 450 g", "450 g : bol 50 g et graines 400 g", "400 g plus 200 g égale 600 g",
          "1 000 g : 600 g de graines, il manque 400 g", "600 g plus 400 g égale 1 000 g", "Tare avec le bol vide, puis les graines"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"392": cours}, "fiches": {"330": ["c_balance", "c_kilo", "c_tare", "c_complement"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
