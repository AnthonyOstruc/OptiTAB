# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : rapport et variation multiplicative, somme d’inégalités,
première puissance, écriture scientifique ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent
vérifiés par verif_calcul_litteral.py ; le programme Python du cours est exécuté."""
import re
from fractions import Fraction as F
from math import isclose, pi, sqrt
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_213.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
x, a, b = sp.symbols("x a b")


def ok(c, m):
    N_[0] += 1
    assert c, m


def eq(u, v):
    return sp.simplify(u - v) == 0


def d(t):
    return F(str(t))


def bloc(ident):
    return next(bl for bl in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", bl, re.M))


# ---------------- cours
env = {}
exec(re.search(r"```python\n(def premiere_puissance.*?)```", COURS, re.S).group(1), env)
ok(env["premiere_puissance"](1.05, 2) == 15 and round(1.05 ** 14, 2) == 1.98 and round(1.05 ** 15, 2) == 2.08, "cours : première puissance")
ok(d(4.5) * d(10) ** -4 == d(0.00045) and d(3.82) * 10 ** 5 == 382000 and 3 * 10 ** 5 * 2 * d(10) ** -3 == 600, "cours : écriture scientifique")
ok(eq(1 / x + 2 / (x + 1), (3 * x + 1) / (x * (x + 1))), "cours : fractions")
ok(isclose(1 / sqrt(2), sqrt(2) / 2) and round(sqrt(2) / 2, 3) == 0.707, "cours : 1/racine de 2")
ok(eq(x * (x - 4) + 3 * (x - 4), (x - 4) * (x + 3)) and sp.solve(x * (x - 4) + 3 * (x - 4), x) == [-3, 4], "cours : facteur commun")
m_, v_, E_ = sp.symbols("m v E", positive=True)
ok(eq(sp.sqrt(2 * (m_ * v_ ** 2 / 2) / m_), v_), "cours : v = racine(2E/m)")
ok(2 + 5 == 7 and 3 + 7 == 10 and 2 - 7 == -5 and 3 - 5 == -2, "cours : somme d’inégalités")
ok(2 * (d(3.1) + d(1.9)) == 10 and 2 * (d(3.2) + 2) == d(10.4), "cours : périmètre")
ok(sp.solve(sp.Rational(1, 2) * x - 30 - sp.Rational(1, 5) * x, x) == [100], "cours : location 100 km")
ok(50 - 40 == 10 and F(50, 40) == d(1.25) and F(40, 50) == d(0.8), "cours : abonnement 40 -> 50")
ok(2 ** 10 == 1024 and F(1024, 1000) == d(1.024), "cours : 2^10 et 10^3")
ok((1 + 1) ** 2 == 4 and sqrt(25) == 5 and 2 ** -3 == 0.125 and F(1, 3) + F(1, 6) == F(1, 2) and eq((2 * x) ** 3, 8 * x ** 3), "cours : vrai ou faux")

# ---------------- nouveau-1 (QCM)
b1 = bloc("7201")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("bacbcbb"), "QCM : réponses b a c b c b b")
ok(2 ** 5 * F(2) ** -3 == 4 and isclose(sqrt(18), 3 * sqrt(2)) and eq((x - 3) ** 2, x ** 2 - 6 * x + 9), "QCM Q1-Q3")
ok(F(1, 3) + F(1, 6) == F(1, 2) and sorted(sp.solve((x - 2) * (x + 5), x)) == [-5, 2], "QCM Q4-Q5")
ok(-3 * 4 == -12 and F(25, 20) == d(1.25), "QCM Q6-Q7")

# ---------------- nouveau-2 (DS)
V, r, h = sp.symbols("V r h", positive=True)
ok(eq(sp.solve(sp.Eq(V, sp.pi * r ** 2 * h / 3), h)[0], 3 * V / (sp.pi * r ** 2)), "DS Q1")
ok(F(3) ** 5 * F(3) ** -2 / F(3) ** 4 == F(1, 3) and isclose(sqrt(48) - 2 * sqrt(3), 2 * sqrt(3)), "DS Q2")
ok(eq((2 * x + 1) ** 2 - 9, (2 * x - 2) * (2 * x + 4)) and sorted(sp.solve((2 * x + 1) ** 2 - 9, x)) == [-2, 1], "DS Q3")
G = [F(k, 10) for k in range(-100, 101)]
ok([t for t in G if t != -3 and (2 * t - 2) / (t + 3) <= 0] == [t for t in G if -3 < t <= 1], "DS Q4")
ok(eq((x + 4) ** 2 - (x ** 2 + 16), 8 * x), "DS Q5")
ok(660 - 600 == 60 and F(660, 600) == d(1.1), "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok(eq(2 * (x - 3) - 4 * (x + 2), -2 * x - 14) and eq(5 * a - 2 * (3 * a - 4) + a, 8) and eq((x + 1) ** 2, x ** 2 + 2 * x + 1), "1900")
ok(F(3) ** 4 == 81 and F(2) ** 4 == 16 and eq((2 * x ** 3) ** 2, 4 * x ** 6), "1901")
ok(eq((3 * x - 4) ** 2 - 9 * x ** 2, -24 * x + 16) and eq((x - 2) * (x + 2) - (x ** 2 - 3), -1) and F(3 ** 20, 2 ** 30) == F(9, 8) ** 10, "1907")
ok(eq((x + 1) ** 2 - (x ** 2 + 3), 2 * x - 2), "1907 Q1")
ok(sp.solve(2 * (1 - x) - 3 * x - 4, x) == [sp.Rational(-2, 5)] and sp.solve(2 * (x - 3) - (x + 1), x) == [7], "1908")
ok(isclose(-3 * sqrt(50) + 2 * sqrt(8) + sqrt(72), -5 * sqrt(2)) and isclose(sqrt(972), 18 * sqrt(3)) and 12 * 27 * 3 == 972, "1912")
ok(25 - 24 == 1 and isclose(20 * sqrt(45) / (12 * sqrt(5)), 5), "1912 Q4-Q5")
ok(sorted(sp.solve((3 * x - 6) * (x + 4), x)) == [-4, 2], "3736")
ok(eq((x - 1) ** 2 - 4, x ** 2 - 2 * x - 3), "3738")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 9 and not any(f"Id: {r_}\n" in EXOS for r_ in retires), "exercices retirés")
ok("variation multiplicative" in COURS and "Somme d’inégalités" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
