"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 389."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_reunir", "c_calc_add", "c_compter", "c_erreur", "c_enlever", "c_calc_sous", "c_complement", "c_tout", "c_verifier", "c_deux"]
ids = [5128, 5129, 5130, 5131, 5132, 5133, 5134, 5135, 5136, 6432]
NOMS = {3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 8: "huitièmes", 10: "dixièmes"}
alt = {
    "c_reunir": "Bande en 3 parts : un tiers violet et un tiers bleu",
    "c_calc_add": "Un tiers plus un tiers égale deux tiers",
    "c_compter": "1 tiers plus 1 tiers égale 2 tiers, parts numérotées",
    "c_erreur": "Deux sixièmes barré, deux tiers coché : on n’ajoute pas les dénominateurs",
    "c_enlever": "4 cinquièmes coloriés, 2 barrés en rouge",
    "c_calc_sous": "Quatre cinquièmes moins deux cinquièmes égale deux cinquièmes",
    "c_complement": "Deux tiers coloriés, il manque un tiers en vert",
    "c_tout": "Trois tiers numérotés : 1, le tout",
    "c_verifier": "Deux tiers plus un tiers égale 1",
    "c_deux": "2 cinquièmes violets et 1 cinquième bleu : 3 cinquièmes",
}


def std(k, n, a, b, op):
    r = a + b if op == "+" else a - b
    c = n - r
    nom = NOMS[n]
    mot = "plus" if op == "+" else "moins"
    return {f"en{k}": f"Bande en {n} parts : {a} {nom} {'et ' + str(b) + ' de plus' if op == '+' else 'dont ' + str(b) + ' à enlever'}",
            f"ex{k}_q1": f"Bande en {n} parts égales numérotées : dénominateur {n}",
            f"ex{k}_q2": f"Après l’opération : {r} parts", f"ex{k}_q3": f"{a} {nom} {mot} {b} {nom} égale {r} {nom}",
            f"ex{k}_q4": f"Complément en vert : {c} parts", f"ex{k}_q5": f"{r} {nom} plus {c} {nom} égale 1"}


for k, n, a, b, op in ((1, 6, 1, 3, "+"), (2, 8, 2, 3, "+"), (3, 6, 5, 2, "-"), (5, 4, 3, 1, "+"), (6, 10, 4, 3, "+"), (8, 4, 1, 2, "+"), (10, 8, 7, 2, "-")):
    alt.update(std(k, n, a, b, op))
alt.update({
    "en2": "Deux bandes : 2 huitièmes et 3 huitièmes ; 4 dixièmes et 2 dixièmes", "en3": "Deux bandes : 5 sixièmes et 3 cinquièmes",
    "en8": "Noé dit : un quart plus deux quarts font trois huitièmes",
    "ex8_q3": "Un quart plus deux quarts égale trois quarts, pas des huitièmes",
    "en4": "Bandes : 2 cinquièmes et 3 huitièmes coloriés", "ex4_q1": "5 cinquièmes numérotés : le tout",
    "ex4_q2": "2 cinquièmes et le complément 3 cinquièmes égale 1", "ex4_q3": "3 huitièmes et le complément 5 huitièmes égale 1",
    "ex4_q4": "Vérification : 2 cinquièmes plus 3 cinquièmes égale 1", "ex4_q5": "Vérification : 3 huitièmes plus 5 huitièmes égale 1",
    "en7": "3 dixièmes en bleu, le reste en rouge", "ex7_q1": "Bande en 10 parts égales numérotées : dénominateur 10",
    "ex7_q2": "Les 7 parts rouges de la bande", "ex7_q3": "10 dixièmes moins 3 dixièmes égale 7 dixièmes", "ex7_q4": "Complément : 3 dixièmes",
    "ex7_q5": "7 dixièmes plus 3 dixièmes égale 1",
    "en9": "Bande en 6 parts : obtenir 4 sixièmes", "ex9_q1": "Un sixième plus trois sixièmes égale quatre sixièmes",
    "ex9_q2": "Deux sixièmes plus deux sixièmes égale quatre sixièmes", "ex9_q3": "Les parts restent des sixièmes",
    "ex9_q4": "Il manque 2 parts", "ex9_q5": "4 sixièmes plus 2 sixièmes égale 1",
})
plan = {"cours": {"390": cours}, "fiches": {"328": ["c_calc_add", "c_calc_sous", "c_complement", "c_verifier"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
