"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 380."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_six", "c_sept", "c_huit", "c_neuf", "c_carre", "c_facteur", "c_table6", "c_table7", "c_table8", "c_table9"]
ids = [5047, 5048, 5049, 5050, 5051, 5052, 5053, 5054, 5055, 6423]


def rect(k, L, C, nom="ligne", quoi="points"):
    f = "e" if nom in ("ligne", "boîte", "équipe") else ""
    return {f"ex{k}_q2": f"Les {quoi} en {C} colonnes de {L} : {C} fois {L} égale {L * C}",
            f"ex{k}_q3": f"Un{f} {nom} verte de {C} en plus : {L + 1} fois {C} égale {(L + 1) * C}",
            f"ex{k}_q4": f"Les {L} {nom}s numérotées : {L} fois {C} égale {L * C}",
            f"ex{k}_q5": f"Le dernier groupe retiré : {L - 1} fois {C} égale {(L - 1) * C}"}


alt = {
    "c_six": "6 lignes de 4 coupées en 5 lignes et 1 ligne : 20 plus 4 égale 24",
    "c_sept": "7 lignes de 4 coupées en 5 lignes et 2 lignes : 20 plus 8 égale 28",
    "c_huit": "8 lignes de 4 coupées en deux fois 4 lignes : 16 plus 16 égale 32",
    "c_neuf": "10 lignes de 3, la dernière retirée : 30 moins 3 égale 27",
    "c_carre": "Un carré de 5 lignes de 5 points : 5 fois 5 égale 25",
    "c_facteur": "7 lignes de 4 numérotées : 7 fois 4 égale 28",
    "c_table6": "La table de 6 sur une ligne graduée, de 0 à 60",
    "c_table7": "La table de 7 sur une ligne graduée, de 0 à 70",
    "c_table8": "La table de 8 sur une ligne graduée, de 0 à 80",
    "c_table9": "La table de 9 sur une ligne graduée, de 0 à 90",
    "en1": "42 points rangés en 6 lignes de 7",
    "ex1_q1": "6 lignes de 7 coupées en 5 lignes et 1 ligne : 35 plus 7 égale 42",
    "en2": "Cartes : 6 fois 6, 7 fois 8, 9 fois 4",
    "ex2_q1": "6 lignes de 6 : 36 ; 7 lignes de 8 : 56 ; 9 lignes de 4 : 36",
    "en3": "Cartes : 8 fois ? égale 48, 7 fois ? égale 63, ? fois 9 égale 72",
    "ex3_q1": "8 lignes de 6 : 48 ; 7 lignes de 9 : 63 ; 8 lignes de 9 : 72",
    "en4": "63 points rangés en 9 lignes de 7",
    "ex4_q1": "10 lignes de 7, la dernière retirée : 70 moins 7 égale 63",
    "en5": "8 sacs de 6 points",
    "ex5_q1": "8 lignes de 6 coupées en deux fois 4 lignes : 24 plus 24 égale 48",
    "ex5_q2": "Les points en 6 colonnes de 8 : 6 fois 8 égale 48",
    "ex5_q3": "Un neuvième sac vert de 6 : 9 fois 6 égale 54",
    "ex5_q4": "Les 8 sacs numérotés : 8 fois 6 égale 48",
    "ex5_q5": "Le huitième sac retiré : 7 fois 6 égale 42",
    "en6": "Cartes : 8 fois 8, 9 fois 9, 7 fois 7",
    "ex6_q1": "Carrés de 8 sur 8 : 64 ; 9 sur 9 : 81 ; 7 sur 7 : 49",
    "en7": "7 sacs de 9 balles",
    "ex7_q1": "7 sacs de 9 balles : 7 fois 9 égale 63",
    "ex7_q2": "Les balles en 9 colonnes de 7 : 9 fois 7 égale 63",
    "ex7_q3": "Un huitième sac vert de 9 : 8 fois 9 égale 72",
    "ex7_q4": "Les 7 sacs numérotés : 7 fois 9 égale 63",
    "ex7_q5": "Le septième sac retiré : 6 fois 9 égale 54",
    "en8": "56 enfants à répartir en équipes de 8",
    "ex8_q1": "7 équipes de 8 enfants : 7 fois 8 égale 56",
    "ex8_q2": "Les enfants en 8 colonnes de 7 : 8 fois 7 égale 56",
    "ex8_q3": "Une huitième équipe verte : 8 fois 8 égale 64",
    "ex8_q4": "Les 7 équipes numérotées : 7 fois 8 égale 56",
    "ex8_q5": "La septième équipe retirée : 6 fois 8 égale 48",
    "en9": "Lina dit : je sais 7 fois 8 égale 56, mais 8 fois 7 ?",
    "ex9_q1": "7 lignes de 8 comptées en 8 colonnes de 7 : 8 fois 7 égale 56",
    "ex9_q2": "7 lignes de 8 points : 7 fois 8 égale 56",
    "ex9_q3": "Une neuvième ligne verte de 7 : 9 fois 7 égale 63",
    "ex9_q4": "Les 8 lignes numérotées : 8 fois 7 égale 56",
    "ex9_q5": "La huitième ligne retirée : 7 fois 7 égale 49",
    "en10": "9 boîtes de 8 billes",
    "ex10_q1": "9 boîtes de 8 billes : 9 fois 8 égale 72",
    "ex10_q2": "Les billes en 8 colonnes de 9 : 8 fois 9 égale 72",
    "ex10_q3": "Une dixième boîte verte : 10 fois 8 égale 80",
    "ex10_q4": "Les 9 boîtes numérotées : 9 fois 8 égale 72",
    "ex10_q5": "La neuvième boîte retirée : 8 fois 8 égale 64",
}
for k, L, C in ((1, 6, 7), (2, 6, 6), (3, 8, 6), (4, 9, 7), (6, 8, 8)):
    alt.update(rect(k, L, C))
plan = {"cours": {"381": cours}, "fiches": {"319": ["c_sept", "c_huit", "c_neuf", "c_carre"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
