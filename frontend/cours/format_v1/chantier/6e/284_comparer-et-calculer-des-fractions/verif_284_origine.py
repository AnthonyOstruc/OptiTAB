# -*- coding: utf-8 -*-
"""Vérifications de la notion 284 (6e : Comparer et calculer des fractions) — fractions exactes.

    python verif_284.py
"""
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


# cours
verifie(F(3, 4) == F(6, 8) == F(15, 20), "cours : égalités")
verifie(F(1, 2) != F(2, 3) and F(2, 3) > F(6, 10), "cours : ajouter ne conserve pas")
verifie(F(24, 36) == F(2, 3) and F(12, 18) == F(6, 9) == F(2, 3), "cours : simplification")
verifie([F(1, 4), F(1, 2), F(3, 4), F(3, 2), F(4, 2), F(5, 2)] == [F("0.25"), F("0.5"), F("0.75"), F("1.5"), 2, F("2.5")], "cours : écritures décimales")
verifie(F(7, 4) == 1 + F(3, 4) and F(17, 5) == 3 + F(2, 5) and 2 + F(1, 3) == F(7, 3), "cours : nombres mixtes")
verifie(F(5, 7) > F(4, 7) and F(3, 5) > F(3, 8) and F(2, 3) > F(7, 12) and F(7, 6) > F(9, 10), "cours : comparaisons")
verifie(3 < F(17, 5) < 4 and F(1, 8) < F(1, 4), "cours : encadrement")
verifie(F(2, 7) + F(3, 7) == F(5, 7) and F(5, 9) - F(2, 9) == F(1, 3) and F(2, 3) + F(1, 6) == F(5, 6) and F(1, 2) + F(1, 2) == 1, "cours : additions")
verifie(3 * F(2, 5) == F(6, 5) and F(3, 4) * 12 == 9 and F(2, 3) * 12 == 8 and F(3, 4) * 10 == F("7.5"), "cours : produits")
verifie(F(1, 2) + F(1, 4) == F(3, 4) and 12 * F(1, 4) == 3 and F(2, 5) * 30 == 12, "cours : randonnée et problème inventé")

# 3294
verifie(F(2, 3) == F(8, 12) and F(5, 4) == F(15, 12) and F(12, 18) == F(2, 3) and F(15, 25) == F(3, 5), "3294 q1-q2")
verifie([x == F(2, 3) for x in (F(6, 9), F(10, 15), F(4, 5), F(14, 21))] == [True, True, False, True], "3294 q4")
verifie(F(3 + 2, 5 + 2) != F(3, 5) and F(5, 7) > F("0.7"), "3294 q5")
# 3296
L = [F(5, 6), F(2, 3), F(3, 4), F(7, 12)]
verifie(sorted(L) == [F(7, 12), F(2, 3), F(3, 4), F(5, 6)] and [x * 12 for x in L] == [10, 8, 9, 7], "3296")
# 3293
verifie(F(1, 4) * 60 == 15 and F(3, 4) * 60 == 45 and F(2, 5) * 60 == 24 and F(2, 3) * 60 == 40 and F(50, 60) == F(5, 6), "3293")
# 3299
verifie(F(1, 2) + F(1, 4) == F(3, 4) and F(5, 6) - F(1, 3) == F(1, 2) and F(3, 4) + F(3, 8) == F(9, 8) == 1 + F(1, 8), "3299")
verifie(F(2, 6) < F(1, 2), "3299 : l'erreur de Léo donne moins que 1/2")
# 3301
N = [F(7, 4), 1 + F(1, 2), F(5, 4), 2 + F(1, 4), F(11, 4)]
verifie([x * 4 for x in N] == [7, 6, 5, 9, 11] and F(11, 4) == 2 + F(3, 4) and F(7, 4) < 2 < 2 + F(1, 4), "3301")
# 3306
verifie(3 * F(2, 5) == F(6, 5) and 4 * F(3, 8) == F(3, 2) and 6 * F(3, 4) == F(9, 2) == F("4.5"), "3306")
verifie(5 * F(2, 7) == F(10, 7) and F(10, 35) == F(2, 7), "3306 : erreur d'Inès")
# 3295
u = [F(3, 8), F(1, 4), F(1, 8)]
verifie(sum(u) == F(3, 4) and 1 - sum(u) == F(1, 4) and sum(u) * 80 == 60 and F(3, 8) * 80 == 30 and F(3, 8) > F(1, 4), "3295")
# 3297
a, b = F(2, 5), F(3, 10)
c = 1 - a - b
verifie(c == F(3, 10) and (a * 500, b * 500, c * 500) == (200, 150, 150), "3297 : parts")
verifie(F(300, 500) == F(6, 10) and 1 - F(6, 10) - F(3, 10) == F(1, 10) and F(3, 4) + F(3, 10) == F("1.05"), "3297 : suite")
# 3300
verifie(3 < F(17, 5) < 4 and F(1, 2) < F(5, 8) < F(3, 4) and F(1, 2) < F(9, 16) < F(5, 8)
        and F(1, 2) < F(17, 32) < F(19, 32) < F(5, 8), "3300")
verifie([n for n in range(1, 16) if F(1, 2) < F(n, 16) < F(5, 8)] == [9], "3300 : une seule fraction en seizièmes")
# 3312
verifie(F(1, 2) + F(1, 6) == F(2, 3) and 1 - F(2, 3) == F(1, 3) and (18 * F(1, 2), 18 * F(1, 6), 18 * F(1, 3)) == (9, 3, 6), "3312")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3294", "3296", "3293", "3299", "3301", "3306", "3295", "3297", "3300", "3312"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "pas de brevet")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_284 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
