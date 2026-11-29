"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 381."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_glisse", "c_dizaines", "c_plaques", "c_fois10", "c_plus10", "c_grille", "c_dix", "c_reste", "c_oubli", "c_parts"]
ids = [5056, 5057, 5058, 5059, 5060, 5061, 5062, 5063, 5064, 6424]


def f10(k, n):
    T = 10 * n
    return {f"ex{k}_q2": f"{T} dans le tableau des rangs et en plaques et barres, aucune unité",
            f"ex{k}_q3": f"{n} glisse d’un rang : {n} fois 10 égale {T}",
            f"ex{k}_q4": f"{T} plus 10 égale {T + 10} : {n + 1} fois 10",
            f"ex{k}_q5": f"{T} en plaques et barres : que des dizaines entières, 0 unité"}


def dec(k, L, C):
    r = L - 10
    return {f"ex{k}_q1": f"{L} colonnes de {C} coupées après 10 : {10 * C} plus {r * C} égale {L * C}",
            f"ex{k}_q2": f"Les 10 premières colonnes de {C} : 10 fois {C} égale {10 * C}",
            f"ex{k}_q3": f"Les {r} colonnes restantes : {r} fois {C} égale {r * C}",
            f"ex{k}_q4": f"Seulement 10 groupes : il manque {r} fois {C} égale {r * C}",
            f"ex{k}_q5": f"La dernière colonne retirée : {L - 1} fois {C} égale {(L - 1) * C}"}


alt = {
    "c_glisse": "43 dans le tableau des rangs glisse d’un rang : 43 fois 10 égale 430",
    "c_dizaines": "43 avec le matériel : 4 barres de dizaines et 3 cubes",
    "c_plaques": "430 dans le tableau et en matériel : 4 plaques, 3 barres, 0 cube",
    "c_fois10": "52 fois 10 égale 520 ; 80 fois 10 égale 800",
    "c_plus10": "520 plus 10 égale 530 : 53 fois 10",
    "c_grille": "16 colonnes de 2 points coupées après 10 : 20 plus 12 égale 32",
    "c_dix": "Les 10 premières colonnes de 2 : 10 fois 2 égale 20",
    "c_reste": "Les 6 colonnes restantes : 6 fois 2 égale 12",
    "c_oubli": "Seulement 10 groupes de 2 : il manque 6 fois 2 égale 12",
    "c_parts": "11 fois 9 : 90 plus 9 égale 99",
    "en1": "37 dans le tableau des rangs : 37 fois 10 égale ?",
    "ex1_q1": "Les chiffres de 37 glissent d’un rang : 37 fois 10 égale 370",
    "en2": "24, 60 et 99 à multiplier par 10",
    "ex2_q1": "24 fois 10 égale 240 ; 60 fois 10 égale 600 ; 99 fois 10 égale 990",
    "en3": "Cartes : 13 fois 4 et 16 fois 3",
    "ex3_q1": "13 fois 4 : 40 plus 12 égale 52 ; 16 fois 3 : 30 plus 18 égale 48",
    "en4": "Cartes : 18 fois 5, 17 fois 4, 19 fois 6",
    "ex4_q1": "18 fois 5 égale 90 ; 17 fois 4 égale 68 ; 19 fois 6 égale 114",
    "en5": "105 points en 15 colonnes de 7",
    "en6": "? fois 10 égale 450 et 28 fois 10 égale ?",
    "ex6_q1": "45 fois 10 égale 450 ; 28 fois 10 égale 280",
    "en7": "10 paquets de 25 cartes",
    "ex7_q1": "Les chiffres de 25 glissent d’un rang : 10 fois 25 égale 250",
    "en8": "8 boîtes de 14 crayons, en 14 colonnes de 8 points",
    "en9": "Noé dit : 17 fois 3, je fais 30 plus 7 égale 37",
    "en10": "12 sachets de 6 graines",
}
for k, n in ((1, 37), (2, 24), (6, 45), (7, 25)):
    alt.update(f10(k, n))
for k, L, C in ((3, 13, 4), (4, 18, 5), (5, 15, 7), (8, 14, 8), (9, 17, 3), (10, 12, 6)):
    d = dec(k, L, C)
    if k in (3, 4):
        d.pop(f"ex{k}_q1")
    alt.update(d)
plan = {"cours": {"382": cours}, "fiches": {"320": ["c_glisse", "c_plaques", "c_grille", "c_oubli"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
