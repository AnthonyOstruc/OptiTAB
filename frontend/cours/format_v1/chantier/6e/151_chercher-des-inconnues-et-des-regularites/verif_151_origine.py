# -*- coding: utf-8 -*-
"""Vérifications de la notion 151 (6e : Chercher des inconnues et des régularités).

    python verif_151.py
"""
import importlib.util
import re
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig151", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES

ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def unique(cond, rng=range(0, 2001)):
    """Solutions entières (ou au centime) d'une condition, par essais exhaustifs."""
    return [x for x in rng if cond(x)]


# cours
n, iso, tot = D["COURS_SACHETS"]
verifie(unique(lambda s: n * s + iso == tot) == [8], "cours : sachets")
verifie(unique(lambda z: z + 4 * z == 35) == [7], "cours : fois plus")
verifie(unique(lambda p: p + (p + 8) == 30) == [11], "cours : somme écart")
verifie(unique(lambda c: 4 * c + 1 == c + 9 + 0 * c) == [], "cours : contrôle formulation")
(a, b), (c2, d) = D["COURS_BAL"]
verifie(unique(lambda s: a * s + b == c2 * s + d) == [4], "cours : balance")
verifie(D["cours_motif"] == [5, 9, 13] and 4 * 10 + 1 == 41 and (61 - 1) // 4 == 15, "cours : croix")
verifie((30 - 1) % 4 != 0, "cours : 30 impossible")
verifie((20 - 1) % 3 + 1 == 2 and 21 % 3 == 0, "cours : collier rouge-rouge-bleu")
verifie(unique(lambda c: c + (c + 4) + 3 * c == 29) == [5], "cours : cahier livre sac")
verifie(unique(lambda v: v + 3 * v == 1200) == [300], "cours : trois fois moins")
verifie(unique(lambda c: c + (c + 600) == 960) == [180], "cours : 9,60 € en centimes")
verifie(unique(lambda q: q + Fr(q, 4) == 15) == [12], "cours : papyrus Rhind")
verifie(2 * 25 + 1 == 51, "cours : triangles")

# 3335 à 3341
n, iso, tot = D["E35"]
verifie(unique(lambda s: n * s + iso == tot) == [8] and 4 * 8 + 5 == 37, "3335")
k, tot = D["E36"]
verifie(unique(lambda x: x + k * x == tot) == [12] and 36 - 24 == 12, "3336")
s, e = D["E37"]
verifie(unique(lambda p: p + p + e == s) == [18], "3337")
(a, b), (c2, d) = D["E38"]
verifie(unique(lambda x: a * x + b == c2 * x + d) == [4] and 2 * 4 + 3 == 11 == 4 + 7, "3338")
verifie(D["ex3339"] == [4, 7, 10] and 3 * 10 + 1 == 31 and 3 * 50 + 1 == 151 and unique(lambda m: 3 * m + 1 == 61) == [20], "3339")
verifie(D["ex3340"] == [4, 6, 8] and 2 * 12 + 2 == 26 and unique(lambda m: 2 * m + 2 == 40) == [19], "3340")
tot, plus = D["E41"]
c = unique(lambda x: x + (x + 500) + 2 * x == tot * 100, range(0, 10000))
verifie(c == [1025] and 1025 + 1525 + 2050 == 4600 and 2050 < 1025 + 1525, "3341 (centimes)")
(a, b), (c2, d) = D["E49"]
verifie(unique(lambda x: a * x + b == c2 * x + d) == [7] and 5 * 7 + 4 == 39 == 2 * 7 + 25, "3349")
verifie(D["ex3354"] == [8, 10, 12] and 2 * 20 + 6 == 46 and unique(lambda m: 2 * m + 6 == 40) == [17]
        and unique(lambda m: 2 * m + 6 == 51) == [], "3354")
col = fig.COLLIER
perle = lambda r: col[(r - 1) % 5]
verifie(perle(12) == "rouge" and perle(47) == "rouge" and perle(50) == "bleu", "3351 : couleurs")
verifie(sum(1 for r in range(1, 51) if perle(r) == "bleu") == 30 and (24 // 2) * 5 == 60, "3351 : comptages")
verifie(unique(lambda g: 3 * g - 2 * g == 18) == [18] and 18 * 5 == 90, "3351 : écart 18")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3335", "3336", "3337", "3338", "3339", "3340", "3341", "3349", "3354", "3351"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower() and "équation" not in ex.lower(), "ni brevet ni équation (cycle 4)")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_151 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
