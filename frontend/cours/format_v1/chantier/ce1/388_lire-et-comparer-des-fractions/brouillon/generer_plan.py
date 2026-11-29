"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 388."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_lire", "c_bande", "c_meme_den", "c_num1", "c_tout", "c_moins_tout", "c_reste", "c_meme_tout", "c_touts_diff", "c_egal"]
ids = [5119, 5120, 5121, 5122, 5123, 5124, 5125, 5126, 5127, 6431]
alt = {
    "c_lire": "Deux cinquièmes : numérateur 2 parts choisies, dénominateur 5 parts égales",
    "c_bande": "Bande en 5 parts égales, 2 coloriées : deux cinquièmes",
    "c_meme_den": "Trois sixièmes plus petit que cinq sixièmes",
    "c_num1": "Un tiers plus grand qu’un quart",
    "c_tout": "Six sixièmes coloriés : 1, le tout",
    "c_moins_tout": "Sept huitièmes plus petit que le tout",
    "c_reste": "Sept huitièmes coloriés, il reste 1 part",
    "c_meme_tout": "Deux bandes de même longueur : le même tout",
    "c_touts_diff": "Une petite et une grande bande coupées en 2 : on ne compare pas",
    "c_egal": "Deux quarts égalent un demi",
}
D = {
    1: ["Bande en 8 parts égales, 3 coloriées", "Trois huitièmes", "Numérateur 3 : 3 parts choisies", "Dénominateur 8 : 8 parts égales",
        "Trois huitièmes plus petit que le tout", "Il reste 5 parts"],
    2: ["Bande en 4 parts égales", "Trois quarts coloriés", "Numérateur 3 : 3 parts choisies", "Dénominateur 4 : 4 parts égales",
        "Trois quarts plus petit que le tout", "Il reste 1 part"],
    3: ["Cartes : deux sixièmes, cinq sixièmes, quatre huitièmes, trois huitièmes", "Deux sixièmes plus petit que cinq sixièmes ; quatre huitièmes plus grand que trois huitièmes",
        "Deux bandes de même longueur : le même tout", "Même dénominateur : parts de même taille", "La plus petite : deux sixièmes",
        "Un dixième plus petit qu’un cinquième"],
    4: ["Bandes : un tiers et un sixième", "Un tiers plus grand qu’un sixième", "Deux bandes de même longueur : le même tout",
        "Dénominateurs différents : parts de tailles différentes", "La plus petite : un sixième", "Un dixième plus petit qu’un cinquième"],
    5: ["Cartes : un cinquième, un dixième, un huitième, un quart", "Un cinquième plus grand qu’un dixième ; un huitième plus petit qu’un quart",
        "Deux bandes de même longueur : le même tout", "Dénominateurs différents : parts de tailles différentes", "La plus petite : un dixième",
        "Un dixième plus petit qu’un cinquième"],
    6: ["Bandes : cinq cinquièmes et quatre cinquièmes", "Cinq cinquièmes égale 1 : le tout", "Le 5 du bas : 5 parts égales numérotées",
        "Le 5 du haut : 5 parts choisies", "Quatre cinquièmes : il reste 1 part", "Huit huitièmes égale 1"],
    7: ["Bandes de Lina et Noé : sept dixièmes et quatre dixièmes", "Sept dixièmes plus grand que quatre dixièmes : Lina",
        "Deux bandes de même longueur : le même tout", "Même dénominateur : parts de même taille", "La plus petite : quatre dixièmes, Noé",
        "Un dixième plus petit qu’un cinquième"],
    8: ["Une petite et une grande bande, chacune coupée en 2", "Moitiés de tailles différentes, barré", "Un demi de chaque bande",
        "Il faut aussi connaître le tout", "Deux bandes identiques", "Un demi égale un demi sur des bandes identiques"],
    9: ["Bandes : deux quarts et une moitié", "Deux quarts égalent un demi", "4 quarts numérotés : le tout", "2 moitiés numérotées : le tout",
        "Un quart plus petit qu’un demi", "Bandes entières identiques"],
    10: ["Quatre bandes : deux cinquièmes, quatre cinquièmes, un quart, un huitième", "Deux cinquièmes : numérateur et dénominateur",
         "Deux cinquièmes plus petit que quatre cinquièmes", "Un quart plus grand qu’un huitième", "Cinq cinquièmes égale 1", "Même tout de référence"],
}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"389": cours}, "fiches": {"327": ["c_lire", "c_meme_den", "c_num1", "c_meme_tout"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
