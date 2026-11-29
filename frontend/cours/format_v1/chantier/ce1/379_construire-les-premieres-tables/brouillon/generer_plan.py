"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 379."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_table2", "c_double", "c_lien", "c_table4", "c_trois", "c_table5", "c_dix", "c_table10", "c_facteur", "c_proche"]
ids = [5038, 5039, 5040, 5042, 5043, 5041, 5044, 5045, 5046, 6422]


def serie(k, L, C, quoi="points"):
    return {f"ex{k}_q2": f"Les mêmes {quoi} en {C} colonnes de {L} : {C} fois {L} égale {L * C}",
            f"ex{k}_q3": f"Une ligne verte de {C} en plus : {L + 1} fois {C} égale {(L + 1) * C}",
            f"ex{k}_q4": f"Les {L} lignes numérotées : {L} fois {C} égale {L * C}",
            f"ex{k}_q5": f"La dernière ligne retirée : {L - 1} fois {C} égale {(L - 1) * C}"}


alt = {
    "c_table2": "La table de 2 sur une ligne graduée : bonds de 2 de 0 à 20",
    "c_double": "8, le double 16, le double 32 : 4 fois 8 égale 32",
    "c_lien": "Table de 2 : 2, 4, 6, 8, 10 ; en doublant, table de 4 : 4, 8, 12, 16, 20",
    "c_table4": "La table de 4 sur une ligne graduée : bonds de 4 de 0 à 40",
    "c_trois": "2 sacs de 3 et un troisième sac vert : 3 fois 3 égale 9",
    "c_table5": "La table de 5 sur une ligne graduée : bonds de 5 de 0 à 50",
    "c_dix": "7 barres de dizaines : 7 fois 10 égale 70",
    "c_table10": "La table de 10 sur une ligne graduée : bonds de 10 de 0 à 100",
    "c_facteur": "8 bonds de 4 pour aller de 0 à 32 : 8 fois 4 égale 32",
    "c_proche": "5 fois 2 égale 10, plus 2 : 6 fois 2 égale 12",
    "en1": "20 points rangés en 5 lignes de 4",
    "ex1_q1": "5 lignes de 4 points entourées : 5 fois 4 égale 20",
    "en2": "Cartes : 2 fois 8, 3 fois 6, 4 fois 7",
    "ex2_q1": "2 lignes de 8 : 16 ; 3 lignes de 6 : 18 ; 4 lignes de 7 : 28",
    "en3": "Cartes : 5 fois 9, 10 fois 6, 3 fois 10",
    "ex3_q1": "5 lignes de 9 : 45 ; 6 barres de dizaines : 60 ; 3 barres : 30",
    "en4": "Ligne graduée de 0 à 30 avec des bonds de 3, nombres à écrire",
    "ex4_q1": "La table de 3 : 0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30",
    "ex4_q2": "5 lignes de 3 comptées en 3 colonnes de 5 : 3 fois 5 égale 15",
    "ex4_q3": "6 sacs de 3 dont un vert : 6 fois 3 égale 18",
    "ex4_q4": "5 sacs de 3 numérotés : 5 fois 3 égale 15",
    "ex4_q5": "Le cinquième sac retiré : 4 fois 3 égale 12",
    "en5": "9, puis deux doubles à trouver pour 4 fois 9",
    "ex5_q1": "9, le double 18, le double 36 : 4 fois 9 égale 36",
    "en6": "Cartes : 4 fois ? égale 24, ? fois 5 égale 35, 18 égale 3 fois ?",
    "ex6_q1": "4 lignes de 6 : 24 ; 7 lignes de 5 : 35 ; 3 lignes de 6 : 18",
    "en7": "8 boîtes de 5 feutres",
    "ex7_q1": "8 boîtes de 5 feutres : 8 fois 5 égale 40",
    "ex7_q2": "40 points en 5 colonnes de 8 : 5 fois 8 égale 40",
    "ex7_q3": "Une neuvième boîte verte : 9 fois 5 égale 45",
    "ex7_q4": "Les 8 boîtes numérotées : 8 fois 5 égale 40",
    "ex7_q5": "La huitième boîte retirée : 7 fois 5 égale 35",
    "en8": "30 cartes à ranger en 3 paquets égaux",
    "ex8_q1": "3 paquets de 10 cartes : 3 fois 10 égale 30",
    "ex8_q2": "30 points en 10 colonnes de 3 : 10 fois 3 égale 30",
    "ex8_q3": "Un quatrième paquet vert de 10 : 4 fois 10 égale 40",
    "ex8_q4": "Les 3 paquets numérotés : 3 fois 10 égale 30",
    "ex8_q5": "Le troisième paquet retiré : 2 fois 10 égale 20",
    "en9": "Cinq cartes : 4 fois 7, 3 fois 8, 5 fois 9, 4 fois 9, 3 fois 7",
    "ex9_q1": "7, le double 14, le double 28 : 4 fois 7 égale 28",
    "ex9_q2": "2 fois 8 égale 16, plus 8 : 3 fois 8 égale 24",
    "ex9_q3": "4 fois 9 égale 36, plus 9 : 5 fois 9 égale 45",
    "ex9_q4": "9, le double 18, le double 36 : 4 fois 9 égale 36",
    "ex9_q5": "2 fois 7 égale 14, plus 7 : 3 fois 7 égale 21",
    "en10": "6 plateaux portant chacun 3 verres",
    "ex10_q1": "6 plateaux de 3 verres : 6 fois 3 égale 18",
    "ex10_q2": "5 plateaux et un sixième plateau vert : 15 plus 3 égale 18",
    "ex10_q3": "Les 6 plateaux numérotés : 6 fois 3 égale 18",
    "ex10_q4": "Le sixième plateau retiré : 5 fois 3 égale 15",
    "ex10_q5": "18 points en 3 rangées de 6 : 3 fois 6 égale 18",
}
for k, L, C in ((1, 5, 4), (2, 2, 8), (3, 5, 9), (5, 4, 9), (6, 4, 6)):
    alt.update(serie(k, L, C))
plan = {"cours": {"380": cours}, "fiches": {"318": ["c_table2", "c_double", "c_dix", "c_proche"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
