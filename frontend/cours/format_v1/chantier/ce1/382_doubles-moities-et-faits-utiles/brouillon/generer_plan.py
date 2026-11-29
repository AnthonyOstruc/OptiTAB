"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 382."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_double", "c_double_parts", "c_moitie", "c_moitie_parts", "c_verifier", "c_ronds", "c_chaine", "c_cent", "c_faits", "c_impair"]
ids = [5066, 5065, 5067, 5068, 5069, 5070, 5071, 5072, 5073, 6425]


def moitie(k, n, aya):
    h = n // 2
    return {f"ex{k}_q2": f"Bande de {n} en deux parts de {h} : {h} plus {h} égale {n}",
            f"ex{k}_q3": f"Bande de {n + 2} en deux parts de {h + 1}",
            f"ex{k}_q4": f"Bande de {n - 2} en deux parts de {h - 1}",
            f"ex{k}_q5": f"{aya} est faux car {aya} plus {aya} égale {2 * aya} ; la bonne moitié est {h}"}


def double(k, b, noe):
    return {f"ex{k}_q2": f"Bande de {2 * b} en deux parts de {b}",
            f"ex{k}_q3": f"Deux parts de {b + 10} : le double est {2 * (b + 10)}",
            f"ex{k}_q4": f"Bande de {2 * (b + 10)} en deux parts de {b + 10}",
            f"ex{k}_q5": f"{noe} est faux, un double est toujours pair ; le double de {b} est {2 * b}"}


alt = {
    "c_double": "Deux parts de 34 : le double de 34 est 68",
    "c_double_parts": "34 égale 30 plus 4 : doubles 60 et 8, double de 34 égale 68",
    "c_moitie": "Bande de 68 en deux parts égales de 34",
    "c_moitie_parts": "840 égale 800 plus 40 : moitiés 400 et 20, moitié de 840 égale 420",
    "c_verifier": "Deux parts de 420 redonnent 840",
    "c_ronds": "Moitiés : 40 donne 20, 80 donne 40, 200 donne 100, 400 donne 200",
    "c_chaine": "80, la moitié 40, la moitié 20",
    "c_cent": "Deux parts de 50 : 50 plus 50 égale 100",
    "c_faits": "Cartes : 2 fois 50, 5 fois 20, 10 fois 10, 20 fois 5, toutes égales à 100",
    "c_impair": "9 cubes : 4 paires et 1 seul, 9 est impair",
    "en1": "Doubles à trouver de 12, 15, 25 et 45",
    "ex1_q1": "Doubles : 24, 30, 50 et 90",
    "en2": "Bande de 560 à partager en deux parts égales",
    "ex2_q1": "560 égale 500 plus 60 : moitiés 250 et 30, total 280",
    "en3": "Moitiés à trouver de 26, 50, 70 et 90",
    "ex3_q1": "Moitiés : 13, 25, 35 et 45",
    "en4": "Doubles à trouver de 150, 250, 300 et 500",
    "ex4_q1": "Doubles : 300, 500, 600 et 1 000",
    "en5": "Moitiés à trouver de 300, 500, 600 et 1 000",
    "ex5_q1": "Moitiés : 150, 250, 300 et 500",
    "en6": "Cartes : 2 fois 25, 3 fois 25, 4 fois 25",
    "ex6_q1": "Bonds de 25 : 25, 50, 75, 100",
    "ex6_q2": "Deux parts de 25 : 25 fois 2 égale 50",
    "ex6_q3": "Trois bonds de 25 : 3 fois 25 égale 75",
    "ex6_q4": "Deux bonds de 25 numérotés : 2 fois 25 égale 50",
    "ex6_q5": "Un bond de 25 : 1 fois 25 égale 25",
    "en7": "Deux classes de 135 cartes, total à trouver",
    "ex7_q1": "Deux parts de 135 : 135 plus 135 égale 270",
    "en8": "Bande de 486 perles à partager en deux parts égales",
    "ex8_q1": "486 égale 400 plus 80 plus 6 : moitiés 200, 40 et 3, total 243",
    "en9": "738 coupé en 600, 120 et 18, moitiés à trouver",
    "ex9_q1": "Moitiés de 600, 120 et 18 : 300, 60 et 9, total 369",
    "en10": "Bande de 470 graines pour deux jardiniers",
    "ex10_q1": "470 égale 400 plus 70 : moitiés 200 et 35, total 235",
}
for k, n, aya in ((2, 560, 281), (3, 26, 14), (5, 300, 151), (8, 486, 244), (9, 738, 370), (10, 470, 236)):
    alt.update(moitie(k, n, aya))
for k, b, noe in ((1, 12, 25), (4, 150, 301), (7, 135, 271)):
    alt.update(double(k, b, noe))
plan = {"cours": {"383": cours}, "fiches": {"321": ["c_double", "c_moitie", "c_moitie_parts", "c_verifier"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
