"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 383."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_tout", "c_calcul", "c_somme", "c_somme_posee", "c_retrait", "c_retrait_barre", "c_ajout", "c_ajout_barre", "c_changement", "c_verifier"]
ids = [5074, 5075, 5076, 5077, 5078, 5079, 5080, 5081, 5082, 6426]
alt = {
    "c_tout": "Barre du tout : 480 perles ; parties : 230 rouges et une partie inconnue",
    "c_calcul": "Soustraction posée : 480 moins 230 égale 250",
    "c_somme": "Parties 156 et 125, tout inconnu",
    "c_somme_posee": "Addition posée : 156 plus 125 égale 281",
    "c_retrait": "Départ inconnu, moins 40, il reste 75",
    "c_retrait_barre": "Barre du départ 115 : il reste 75, perdu 40",
    "c_ajout": "Départ inconnu, plus 30, on arrive à 210",
    "c_ajout_barre": "Barre de 210 : départ 180 et 30 reçus",
    "c_changement": "Barre de 90 : il reste 64, perdu 26",
    "c_verifier": "Addition posée de vérification : 75 plus 40 égale 115",
}
DONNEES = {
    1: ("360 perles : 145 vertes et des bleues", "360 moins 145", "360 moins 145 égale 215", "215 plus 145 égale 360", "215 moins 10 égale 205"),
    2: ("Deux bacs de 238 et 174 cubes, total inconnu", "238 plus 174", "238 plus 174 égale 412", "412 moins 174 égale 238", "412 plus 8 égale 420"),
    3: ("Album de 500 places : 367 photos et des places libres", "500 moins 367", "500 moins 367 égale 133", "133 plus 367 égale 500",
        "133 moins 20 égale 113"),
    4: ("Départ inconnu, on donne 57, il reste 186", "186 plus 57", "186 plus 57 égale 243", "243 moins 57 égale 186", "243 moins 50 égale 193"),
    5: ("Départ inconnu, on reçoit 48, on a 302", "302 moins 48", "302 moins 48 égale 254", "254 plus 48 égale 302", "254 plus 50 égale 304"),
    6: ("125 fruits : 89 restent, cueillis inconnus", "125 moins 89", "125 moins 89 égale 36", "36 plus 89 égale 125", "89 moins 10 égale 79"),
    8: ("Départ inconnu, on perd 126, il reste 384", "384 plus 126", "384 plus 126 égale 510", "510 moins 126 égale 384", "510 moins 100 égale 410"),
    10: ("Départ inconnu, on reçoit 35 livres, on a 340", "340 moins 35", "340 moins 35 égale 305", "305 plus 35 égale 340", "305 plus 40 égale 345"),
}
for k, (en, calc, q3, q4, q5) in DONNEES.items():
    alt.update({f"en{k}": en, f"ex{k}_q1": en + " : ce que l’on cherche", f"ex{k}_q2": "Schéma en barres et calcul " + calc,
                f"ex{k}_q3": "Opération posée : " + q3, f"ex{k}_q4": "Vérification : " + q4, f"ex{k}_q5": "Droite : " + q5})
alt.update({
    "en7": "Photos de Lina 278 et de Noé 85, album de 350 places",
    "ex7_q1": "On compare 350 au total des photos de Lina et Noé",
    "ex7_q2": "Addition posée : 278 plus 85 égale 363",
    "ex7_q3": "363 est plus grand que 350 : l’album ne suffit pas",
    "ex7_q4": "Barres 363 et 350 : il manque 13 places",
    "ex7_q5": "Addition posée : 350 plus 13 égale 363",
    "en9": "Le calcul 140 plus 25, on a donné 25 objets",
    "ex9_q1": "Départ inconnu, on donne 25, il reste 140",
    "ex9_q2": "Histoire : j’ai donné 25 cartes, il m’en reste 140, combien au départ ?",
    "ex9_q3": "Addition posée : 140 plus 25 égale 165",
    "ex9_q4": "165 moins 25 égale 140",
    "ex9_q5": "165 moins 30 égale 135",
})
plan = {"cours": {"384": cours}, "fiches": {"322": ["c_tout", "c_somme", "c_retrait_barre", "c_ajout_barre"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
