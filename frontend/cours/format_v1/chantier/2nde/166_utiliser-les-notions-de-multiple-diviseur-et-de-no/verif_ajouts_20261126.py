# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : division euclidienne, parité, fractions irréductibles,
partages et rendez-vous ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_arith.py."""
import re
from fractions import Fraction as F
from math import gcd
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_163.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def ppcm(a, b):
    return a * b // gcd(a, b)


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours
ok(diviseurs(60) == [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60], "cours : diviseurs de 60")
ok(divmod(100, 7) == (14, 2) and 105 == 7 * 15 and 60 % 12 == 0 and 12 % 3 == 0, "cours : division euclidienne, transitivité")
ok(all((15 * n + 10) == 5 * (3 * n + 2) for n in range(-50, 50)), "cours : 15n + 10 = 5(3n + 2)")
ok(1428 == 14 * 100 + 28 and 100 % 4 == 0 and 28 % 4 == 0 and 5040 % 6 == 0, "cours : critères par 4 et 6")
ok(all(n + n + 1 + n + 2 == 3 * (n + 1) for n in range(-50, 50)) and 17 + 18 + 19 == 54 == 3 * 18, "cours : trois consécutifs")
ok(all((2 * k + (2 * q + 1)) % 2 == 1 for k in range(-20, 20) for q in range(-20, 20)), "cours : pair + impair")
ok(all(((2 * k + 1) * (2 * q + 1)) % 2 == 1 for k in range(-20, 20) for q in range(-20, 20)), "cours : impair x impair")
ok(7 * 8 == 56 and 12 * 13 == 156 and all((n * (n + 1)) % 2 == 0 for n in range(-50, 50)), "cours : consécutifs")
ok(6 ** 2 == 4 * 9 and all((2 * k) ** 2 % 4 == 0 for k in range(-50, 50)), "cours : carré d’un pair")
ok(F(90, 150) == F(9, 15) == F(3, 5) and gcd(90, 150) == 30, "cours : 90/150")
ok(126 == 84 * 1 + 42 and 84 == 42 * 2 and gcd(84, 126) == 42, "cours : algorithme d’Euclide")
ok(ppcm(15, 25) == 75 and ppcm(12, 20) == 60, "cours : plus petits multiples communs")
ok(250 // 12 == 20 and 250 % 12 == 10 and (70 // 8) * 8 == 64, "cours : // et %")
ok((3 + 4) % 7 == 0 and 6 % 4 != 0 and (6 % 2, 6 % 6, 6 % 12) == (0, 0, 6) and (1 + 1 + 1) % 2 == 1, "cours : vrai ou faux")
ok(83 == 9 * 9 + 2 and all((n + 3) % 2 == 0 for n in range(-51, 51, 2)), "cours : vrai ou faux (suite)")

# ---------------- nouveau-1 (QCM)
b1 = bloc("7199")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("bcbcbaa"), "QCM : réponses b c b c b a a")
ok(divmod(47, 6) == (7, 5), "QCM Q1")
ok([n for n in (1234, 4512, 7281, 5005) if n % 9 == 0] == [7281] and sum(map(int, "7281")) == 18, "QCM Q2")
ok(all((2 * n + 7) % 2 == 1 for n in range(-50, 50)), "QCM Q3")
ok(len(diviseurs(36)) == 9 and F(48, 72) == F(2, 3) and F(48, 72) == F(24, 36), "QCM Q4-Q5")
ok(max(k for k in range(0, 101, 7)) == 98, "QCM Q6")
ok((15 - 10) % 10 != 0 and all((5 * a - 5 * b) % 5 == 0 for a in range(-10, 10) for b in range(-10, 10)), "QCM Q7")

# ---------------- nouveau-2 (DS)
ok(divmod(250, 12) == (20, 10) and 12 * 20 == 240 and 12 * 21 == 252, "DS Q1")
ok(all((6 * n + 15) % 3 == 0 and (6 * n + 15) % 6 == 3 for n in range(-50, 50)), "DS Q2")
ok(all((n * n + n) % 2 == 0 for n in range(-100, 100)), "DS Q4")
ok(F(210, 294) == F(5, 7) and F(210, 294) == F(105, 147) == F(35, 49) and gcd(210, 294) == 42, "DS Q5")
ok(ppcm(8, 14) == 56 and [k for k in (14, 28, 42, 56) if k % 8 == 0] == [56] and 8 * 14 == 112, "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok(156 == 12 * 13 and 83 == 9 * 8 + 11 and 72 % 8 == 0 and 72 > 70 and 2024 - 9 * 224 == 8, "1916")
ok(72 == 9 * 8 and 65 == 8 * 8 + 1 and 54 // 6 == 9 and 203 == 7 * 29, "1915")
ok(35 == 7 * 5 and 56 == 7 * 8 and 91 == 7 * 13 and 7007 == 7 * 1001 and 140 == 7 * 20, "1914")
ok(90 % 4 != 0 and [a for a in range(10) if (6 + a) % 3 == 0] == [0, 3, 6, 9] and [b for b in range(10) if (8 + b) % 9 == 0] == [1], "1918")
ok(38 == 2 * 19 and 57 == 2 * 28 + 1, "1917")
ok(1 + 2 + 3 == 6 and all(((4 * k + 1) ** 2 - 1) == 8 * k * (2 * k + 1) for k in range(-30, 30)), "1924")
ok(F(45, 60) == F(9, 12) == F(3, 4) and gcd(72, 120) == 24 and F(150, 210) == F(15, 21) == F(5, 7) and F(168, 252) == F(2, 3), "1921")
ok(gcd(84, 126) == 42 and 84 // 42 == 2 and 126 // 42 == 3 and ppcm(12, 18) == 36 and 12 * 18 == 216 and min(k for k in range(100, 1000) if k % 90 == 0) == 180, "1925")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(retires == ["1919", "1920", "1922", "1923"] and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("Division euclidienne" in COURS and "Programme de Seconde 2026" in COURS and "Fraction irréductible" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
