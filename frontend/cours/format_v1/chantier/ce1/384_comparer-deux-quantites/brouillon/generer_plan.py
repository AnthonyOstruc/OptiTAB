"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 384."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_barres", "c_ecart", "c_ecart_pose", "c_plus", "c_plus_pose", "c_moins", "c_moins_pose", "c_egal", "c_verifier", "c_change"]
ids = [5083, 5084, 5085, 5086, 5087, 5088, 5089, 5090, 5091, 6427]
alt = {
    "c_barres": "Deux barres : Tom 150 en haut, Léa 120 dessous, l’écart au bout",
    "c_ecart": "Écart inconnu entre 150 et 120",
    "c_ecart_pose": "Soustraction posée : 150 moins 120 égale 30",
    "c_plus": "Eva 75, Ali inconnu avec 15 de plus",
    "c_plus_pose": "Addition posée : 75 plus 15 égale 90",
    "c_moins": "Ali 90, Eva inconnue avec 15 de moins",
    "c_moins_pose": "Soustraction posée : 90 moins 15 égale 75",
    "c_egal": "Deux barres égales de 64 : écart 0",
    "c_verifier": "Addition posée : 120 plus 30 égale 150",
    "c_change": "Léa passe à 125 : l’écart devient 25",
}
D = {1: ("Noé", 153, "Lina", 125, "Noé inconnu, 28 cartes de plus que Lina 125", "125 plus 28 égale 153", "153 moins 125 égale 28"),
     2: ("école 1", 238, "école 2", 196, "Écoles de 238 et 196 élèves, écart inconnu", "238 moins 196 égale 42", "196 plus 42 égale 238"),
     3: ("rouge", 221, "bleu", 175, "Bac bleu 175, bac rouge inconnu avec 46 de plus", "175 plus 46 égale 221", "221 moins 175 égale 46"),
     4: ("Mila", 304, "Zoé", 226, "Mila 304, Zoé inconnue avec 78 de moins", "304 moins 78 égale 226", "226 plus 78 égale 304"),
     5: ("ficelle 1", 140, "ficelle 2", 95, "Ficelles de 140 cm et 95 cm, écart inconnu", "140 moins 95 égale 45", "95 plus 45 égale 140"),
     7: ("autre jeu", 50, "jeu", 38, "Jeu à 38 €, autre jeu inconnu avec 12 € de plus", "38 plus 12 égale 50", "50 moins 38 égale 12"),
     9: ("A", 240, "B", 185, "A 240 cartes, B 185 cartes", "240 moins 185 égale 55", "185 plus 55 égale 240"),
     10: ("équipe B", 103, "équipe A", 86, "Équipe B 103, équipe A 86, écart inconnu", "103 moins 86 égale 17", "86 plus 17 égale 103")}
for k, (gn, g, pn, p, en, q3, q4) in D.items():
    alt.update({f"en{k}": en, f"ex{k}_q1": en + " : le plus grand est " + gn, f"ex{k}_q2": "Barres et calcul à faire",
                f"ex{k}_q3": "Opération posée : " + q3, f"ex{k}_q4": "Vérification : " + q4,
                f"ex{k}_q5": f"{pn} passe à {p + 5} : l’écart devient {g - p - 5}"})
alt["ex9_q2"] = "Question inventée : combien A a-t-il de cartes de plus que B ?"
alt.update({
    "en6": "Lina et Sami ont chacun 125 cartes", "ex6_q1": "Deux barres égales : autant de cartes", "ex6_q2": "Barres égales et calcul 125 moins 125",
    "ex6_q3": "125 moins 125 égale 0", "ex6_q4": "125 plus 0 égale 125", "ex6_q5": "Lina 130, Sami 125 : écart 5",
    "en8": "Lina dit : j’ai 63 billes, 9 de plus que Noé, donc Noé en a 72",
    "ex8_q1": "Lina 63, Noé inconnu avec 9 de moins", "ex8_q2": "Barres et calcul 63 moins 9", "ex8_q3": "Soustraction posée : 63 moins 9 égale 54",
    "ex8_q4": "Addition posée : 54 plus 9 égale 63", "ex8_q5": "Noé passe à 59 : l’écart devient 4",
})
plan = {"cours": {"385": cours}, "fiches": {"323": ["c_ecart", "c_plus", "c_moins", "c_verifier"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
