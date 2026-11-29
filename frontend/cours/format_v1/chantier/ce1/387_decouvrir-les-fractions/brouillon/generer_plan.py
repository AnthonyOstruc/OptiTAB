"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 387."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_tout", "c_egal", "c_moitie", "c_quart", "c_tiers", "c_lire", "c_noms", "c_recouvrir", "c_petit", "c_disque"]
ids = [5110, 5111, 5112, 5113, 5114, 5115, 5116, 5117, 5118, 6430]
NOMS = {2: ("un demi", "demis"), 3: ("un tiers", "tiers"), 4: ("un quart", "quarts"), 5: ("un cinquième", "cinquièmes"),
        6: ("un sixième", "sixièmes"), 8: ("un huitième", "huitièmes"), 10: ("un dixième", "dixièmes")}
alt = {
    "c_tout": "Une bande entière : le tout",
    "c_egal": "Bande en 4 morceaux inégaux barrée ; bande en 4 parts égales cochée",
    "c_moitie": "Carré partagé en 2 parts égales, une coloriée : un demi",
    "c_quart": "Carré partagé en 4 parts égales, une coloriée : un quart",
    "c_tiers": "Disque partagé en 3 parts égales, une coloriée : un tiers",
    "c_lire": "Fraction un quart : en haut 1 part choisie, en bas 4 parts égales",
    "c_noms": "Cartes : un demi, un tiers, un quart, un cinquième, un sixième, un huitième, un dixième",
    "c_recouvrir": "4 quarts numérotés refont la bande entière",
    "c_petit": "Bandes : un demi, un quart, un huitième, de plus en plus petits",
    "c_disque": "Disque partagé en 6 parts égales, une coloriée : un sixième",
}


def std(k, n, en):
    nom, pl = NOMS[n]
    return {f"en{k}": en, f"ex{k}_q1": f"Bande en {n} parts égales, une coloriée : {nom}",
            f"ex{k}_q2": f"Fraction 1 sur {n} : en bas, {n} parts égales", f"ex{k}_q3": f"Fraction 1 sur {n} : en haut, 1 part choisie",
            f"ex{k}_q4": f"{n} {pl} numérotés refont la bande", f"ex{k}_q5": f"Morceaux inégaux barrés, parts égales cochées : des {pl}"}


alt.update(std(1, 5, "Bande en 5 parts égales, une coloriée"))
alt.update(std(2, 2, "Bande entière à partager en 2 parts égales"))
alt.update(std(3, 3, "Bande en 3 parts égales"))
alt.update(std(4, 5, "Cartes : un demi, un tiers, un quart, un cinquième à lire"))
alt["ex4_q1"] = "Cartes lues : un demi, un tiers, un quart, un cinquième"
alt.update(std(5, 10, "Cartes : un sixième, un huitième, un dixième à lire"))
alt["ex5_q1"] = "Cartes lues : un sixième, un huitième, un dixième"
alt.update(std(6, 6, "Bande en 6 parts égales, une coloriée"))
alt.update(std(9, 8, "Bande en 8 parts égales"))
alt.update({
    "en7": "Bande de Lina en 4 morceaux de tailles différentes", "ex7_q1": "Morceaux inégaux barrés : pas des quarts",
    "ex7_q2": "Morceaux inégaux barrés, parts égales cochées", "ex7_q3": "Bande en 4 parts égales",
    "ex7_q4": "Bande en 4 parts égales, une coloriée : un quart", "ex7_q5": "4 quarts numérotés refont la bande",
    "en8": "Une bouteille pleine et 4 verres vides", "ex8_q1": "4 verres remplis pareil : un quart chacun",
    "ex8_q2": "La bouteille pleine : le tout", "ex8_q3": "4 verres remplis différemment, barré : pas des quarts",
    "ex8_q4": "4 verres pareils : 4 quarts font toute la bouteille", "ex8_q5": "3 verres pareils et un vide : un tiers chacun",
    "en10": "Disque en 4 secteurs égaux, un colorié", "ex10_q1": "Le disque entier colorié : le tout",
    "ex10_q2": "Disque en 4 parts égales numérotées", "ex10_q3": "Disque en 4 parts, une coloriée : un quart",
    "ex10_q4": "4 quarts numérotés refont le disque", "ex10_q5": "Deux disques avec un secteur différent colorié : toujours un quart",
})
plan = {"cours": {"388": cours}, "fiches": {"326": ["c_egal", "c_lire", "c_noms", "c_recouvrir"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), tous - set(alt)
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
