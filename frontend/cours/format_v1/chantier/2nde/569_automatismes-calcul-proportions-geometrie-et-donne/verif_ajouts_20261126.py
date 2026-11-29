# -*- coding: utf-8 -*-
"""Vérification du contenu de la notion 569 « Automatismes » (créée le 26/11) : tous les résultats du cours et des
exercices recalculés en fractions exactes ; développements testés sur plusieurs valeurs ; quartiles calculés avec la
définition du programme ; données des figures relues."""
import importlib.util
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_571.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def meme_polynome(p, q):
    return all(p(F(x)) == q(F(x)) for x in range(-6, 7))


def quartiles(serie):
    s = sorted(serie)
    n = len(s)
    return s[math.ceil(n / 4) - 1], s[math.ceil(3 * n / 4) - 1]


def mediane(serie):
    s = sorted(serie)
    n = len(s)
    return s[n // 2] if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)


spec = importlib.util.spec_from_file_location("fig569", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

# ---------------- cours
ok(F(2, 3) + F(1, 4) == F(11, 12) and F(3, 4) / F(9, 8) == F(2, 3), "cours : fractions")
ok(5 - 3 * (4 - 6) ** 2 == -7 and 3_200_000 == F(32, 10) * 10 ** 6 and F(72, 100_000) == F(72, 10) * F(1, 10 ** 4), "cours : priorités, écriture scientifique")
ok(50 == 25 * 2 and F(11, 10) * 60 == 66 and 99 * 7 == 693 and F(3) / F(1, 2) == 6, "cours : calcul mental")
ok(meme_polynome(lambda x: (x + 4) ** 2, lambda x: x * x + 8 * x + 16), "cours : (x + 4)²")
ok(meme_polynome(lambda x: (2 * x - 1) * (x + 3), lambda x: 2 * x * x + 5 * x - 3), "cours : (2x - 1)(x + 3)")
ok(meme_polynome(lambda x: 5 * x * x + 10 * x, lambda x: 5 * x * (x + 2)) and meme_polynome(lambda x: x * x - 9, lambda x: (x - 3) * (x + 3)), "cours : factorisations")
ok([x for x in range(-20, 21) if 4 * x - 7 == 2 * x + 5] == [6], "cours : équation")
ok({F(3), F(-1, 2)} == {x for x in (F(3), F(-1, 2), F(0), F(1)) if (x - 3) * (2 * x + 1) == 0}, "cours : produit nul")
ok(meme_polynome(lambda x: (x - 5) ** 2, lambda x: x * x - 10 * x + 25) and meme_polynome(lambda x: 4 * x * x - 25, lambda x: (2 * x - 5) * (2 * x + 5)), "cours : identités")
ok(F(12, 32) == F(375, 1000) and F(15, 100) * 240 == 36 and F(90 - 120, 120) == F(-1, 4), "cours : proportions")
ok(F(8, 10) * F(12, 10) == F(96, 100) and F(100) / F(125, 100) == 80 and F(450) * F(2, 3) == 300, "cours : évolutions, ratio")
ok(F(15) * F(36, 10) == 54 and F(72) / F(36, 10) == 20 and F(75, 100) * 60 == 45 and 90 * F(1, 2) == 45, "cours : conversions")
ok(math.isclose(math.pi * 9 * 10, 282.74, abs_tol=.01) and 6 ** 2 + 8 ** 2 == 10 ** 2 and 5 ** 2 + 12 ** 2 == 13 ** 2, "cours : géométrie")
ok(12 * F(1, 2) == 6 and F(42, 10) * F(5, 3) == 7 and math.hypot(3, 4) == 5, "cours : trigonométrie, Thalès, distance")
g = lambda x: -(x - 2) ** 2 + 4
ok(g(1) == 3 and g(0) == 0 and g(4) == 0 and max(g(F(k, 10)) for k in range(-10, 51)) == 4 == g(2), "cours : courbe de lecture")
ok(3 * (-2) ** 2 - 1 == 11, "cours : point sur une courbe")
serie = [2, 4, 5, 7, 8, 9, 11, 13, 16]
ok(mediane(serie) == 8 and quartiles(serie) == (5, 11), "cours : médiane et quartiles")
ok(F(12 * 2 + 9 * 1 + 15 * 3, 6) == 13 and F(2, 6) == F(1, 3) and F(5, 8) == F(625, 1000), "cours : moyenne pondérée, probabilités")

# ---------------- nouveau-1 : calcul
ok(F(5, 6) * F(9, 10) == F(3, 4) and 2 ** 3 * 2 ** 4 == 2 ** 7 == 128 and 10 ** 5 // 10 ** 2 == 1000, "1")
ok(F(2 + 1, 3 + 4) == F(3, 7) < F(2, 3), "1 : l’erreur fréquente donne moins que 2/3")
# ---------------- nouveau-2 : calcul littéral
ok(meme_polynome(lambda x: 3 * (2 * x - 5), lambda x: 6 * x - 15), "2 Q1")
ok(4 * 6 - 7 == 17 == 2 * 6 + 5, "2 Q6")
# ---------------- nouveau-3 : pourcentages
ok(F(10, 100) * 240 + F(5, 100) * 240 == 36 and 80 * F(105, 100) == 84 and F(30, 90) > F(1, 4), "3")
ok(450 // 3 * 2 == 300, "3 Q6")
# ---------------- nouveau-4 : conversions
ok(F(25, 10) * 1000 == 2500 and F(35, 10) == 3.5 and 3 * 100 * 100 == 30000 and F(15, 10) * 1000 == 1500 and 2 * 1000 == 2000, "4 Q1-Q3")
ok(F(45, 60) == F(3, 4) and F(4, 10) * 60 == 24, "4 Q5")
# ---------------- nouveau-5 : géométrie
ok((F(6, 10), F(8, 10), F(8, 6)) == (F(3, 5), F(4, 5), F(4, 3)), "5 Q2")
ok(F(3, 5) * 10 == 6 and F(3, 5) * F(75, 10) == F(45, 10), "5 Q4")
ok(math.hypot(4 - 1, 6 - 2) == 5 and (F(1 + 4, 2), F(2 + 6, 2)) == (F(5, 2), 4), "5 Q6")
# ---------------- nouveau-6 : lecture graphique (courbe de la figure)
f = FIG.fexo
ok((f(0), f(4), f(-2)) == (-3, 5, 5), "6 Q1, Q5")
ok([x for x in range(-2, 5) if f(x) == 0] == [-1, 3] and [x for x in range(-2, 5) if f(x) == -3] == [0, 2], "6 Q2-Q3")
ok(all((f(F(k, 10)) < 0) == (-1 < F(k, 10) < 3) for k in range(-20, 41)), "6 Q4")
ok(min(f(F(k, 100)) for k in range(-200, 401)) == -4 == f(1), "6 Q5 : minimum")
# ---------------- nouveau-7 : statistiques
notes = [8, 9, 10, 10, 11, 12, 12, 13, 14, 15, 18]
ok(F(sum(notes), len(notes)) == 12 and mediane(notes) == 12 and quartiles(notes) == (10, 14), "7 Q1-Q3")
ok(max(notes) - min(notes) == 10 and sum(1 for n in notes if n >= 12) == 6, "7 Q4-Q5")
ok([k for k in range(1, 7) if k % 3 == 0] == [3, 6], "7 Q6")
# ---------------- nouveau-8 : chambre
ok(4 * 3 == 12 and 2 * (4 + 3) == 14 and F(12) * F(11, 10) * 25 == 330 and 330 * F(8, 10) == 264, "8 Q1-Q3")
ok(math.hypot(4, 3) == 5 and F(4 * 3 * 25, 10) == 30, "8 Q4-Q5")
litres = F((14 * F(25, 10) - 3) * 2, 8)
ok(litres == 8 and math.ceil(litres / F(25, 10)) == 4, "8 Q6")
# ---------------- nouveau-9 : forfaits
b = lambda x: F(1, 2) * x + 5
ok(b(10) == 10 and b(20) == 15 and 15 * F(108, 100) == F(162, 10), "9 Q1-Q4")
ok(F(162, 10) - 5 == F(112, 10) and F(112, 10) / F(1, 2) == F(224, 10), "9 Q5")
# ---------------- nouveau-10 : DS
ok(F(7, 3) - F(1, 2) == F(11, 6) and F(56 - 50, 50) == F(12, 100) and F(8, 10) * 60 == 48, "DS Q1, Q3, Q4")
ok(F(4 + 7 + 7 + 9 + 13, 5) == 8 and mediane([4, 7, 7, 9, 13]) == 7, "DS Q7")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS, un À retenir chacun")
for k in range(1, 5):
    ok(f"[IMAGE_{k}]" in COURS, f"cours : figure {k}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
