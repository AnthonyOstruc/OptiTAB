# -*- coding: utf-8 -*-
"""Chapitre 570 « Logique et raisonnement » (Première, écrit le 27/11) : valeurs, ensembles et contre-exemples
recalculés (ensembles Python, fractions exactes, sympy) ; les effectifs des figures sont relus dans figures.py."""
import importlib.util
import itertools
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_572.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
x = sp.symbols("x")


def ok(c, m):
    N_[0] += 1
    assert c, m


spec = importlib.util.spec_from_file_location("fig570", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
B = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)}
ok(len(B) == 10, "10 exercices")

# ================================================================ cours
E = set(range(1, 11))
A, Bm = {n for n in E if n % 2 == 0}, {n for n in E if n % 3 == 0}
ok(A & Bm == {6} and A | Bm == {2, 3, 4, 6, 8, 9, 10} and E - A == {1, 3, 5, 7, 9}, "cours I.2 : entiers")
ok(18 + 12 - 7 == 23 and 30 - 23 == 7 and 18 - 7 == 11 and 12 - 7 == 5, "cours I.3 : classe")
ok(3 * 4 == 12 and len(list(itertools.product(range(1, 7), repeat=2))) == 36, "cours I.4 : menus, dés")
ok(sp.solve(sp.Eq(x ** 2, 9), x) == [-3, 3] and F(1, 2) ** 2 < F(1, 2), "cours : x² = 9, contre-exemple 1/2")
ok(sp.solve(sp.Eq(sp.Symbol("m") ** 2 - 36, 0)) == [-6, 6] and sp.solve(x ** 2 - 6 * x + 9, x) == [3]
   and sp.solve(x ** 2 + 6 * x + 9, x) == [-3], "cours V : paramètre m = ±6, solutions 3 et -3")
ok(sp.diff(x ** 3, x).subs(x, 0) == 0 and all(a ** 3 < b ** 3 for a, b in zip(range(-5, 5), range(-4, 6))), "cours : x³")
k = sp.symbols("k", integer=True)
ok(sp.expand((2 * k + 1) ** 2 - 2 * (2 * k ** 2 + 2 * k) - 1) == 0, "cours : (2k + 1)² = 2(2k² + 2k) + 1")
ok(all((n * (n + 1)) % 2 == 0 for n in range(200)), "cours : n(n + 1) pair")
ok(all((4 * a + 6 * b) % 2 == 0 for a in range(-20, 21) for b in range(-20, 21)), "cours : 4a + 6b pair")
ok(len(COURS) >= 14000 and COURS.count("[IMAGE_") == 5, "cours : longueur, 5 figures")

# ================================================================ exercice 1
ok(-4 < 0 and F(2, 5) == F("0.4") and math.isqrt(9) ** 2 == 9, "e1 Q1")
ok(F(1, 3).denominator == 3, "e1 Q1 : 1/3 non décimal (dénominateur 3)")
ok([d for d in range(1, 13) if 12 % d == 0] == [1, 2, 3, 4, 6, 12], "e1 Q3")
ok([n for n in range(0, 10) if 2 < n < 3] == [], "e1 Q4")
inter = [t / 100 for t in range(0, 801) if 1 <= t / 100 <= 4 and 3 < t / 100 <= 7]
ok(min(inter) == 3.01 and max(inter) == 4.0, "e1 Q5 : ]3 ; 4]")
# ================================================================ exercice 2 (ensembles de figures.py)
E2, A2, B2 = FIG.E2, FIG.A2, FIG.B2
ok(A2 == {3, 6, 9, 12} and B2 == {2, 4, 6, 8, 10, 12} and A2 & B2 == {6, 12}, "e2 Q1")
ok(A2 | B2 == {2, 3, 4, 6, 8, 9, 10, 12} and E2 - A2 == {1, 2, 4, 5, 7, 8, 10, 11}, "e2 Q2-Q3")
ok(len(A2 | B2) == len(A2) + len(B2) - len(A2 & B2) == 8 and E2 - A2 - B2 == {1, 5, 7, 11}, "e2 Q4-Q5")
ok(12 - 4 - 6 == 2, "e2 : erreur fréquente")
# ================================================================ exercice 3
ok(max(-3, 0) == 0 and min(2, 5) == 2 and 15 + 10 - 4 == 21 and 3 * 5 == 15, "e3 Q1, Q2, Q6")
ok(not (1 ** 2 > 1) and 2 ** 2 > 2 and (2 ** 2 == 4) and (-2) ** 2 == 4, "e3 Q7-Q8")
ok(all(n % 2 == 0 for n in range(0, 100, 4)) and 2 % 4 != 0, "e3 Q5 : multiple de 4 ⇒ pair, réciproque fausse")
# ================================================================ exercice 4
ok(25 + 18 - 9 == 34 and 40 - 34 == 6 and F((25 - 9) + (18 - 9), 40) == F(5, 8), "e4 Q1-Q2")
ok(3 * 10 == 30, "e4 Q3")
des = list(itertools.product(range(1, 7), repeat=2))
ok(len(des) == 36 and sum(1 for a, b in des if a + b == 7) == 6 and sum(1 for a, b in des if a < b) == 15, "e4 Q4-Q5")
ok(F(6, 36) == F(1, 6) and F(15, 36) == F(5, 12) and sum(1 for a, b in des if a == b) == 6, "e4 : probabilités")
# ================================================================ exercice 5
ok(all(((-1 < t <= 4) is not (t <= -1 or t > 4)) for t in (-3, -1, -0.5, 4, 4.5)), "e5 Q1 : négation")
ok(all(t * t + 1 > 0 for t in range(-50, 51)) and math.isqrt(2) ** 2 != 2 and all(n * n != 2 for n in range(-10, 11)), "e5 Q2-Q3")
ok(sp.solve(sp.Eq((x + 1) ** 2, x ** 2 + 1), x) == [0] and (1 + 1) ** 2 == 4 and 1 ** 2 + 1 == 2, "e5 Q4")
# ================================================================ exercice 6
ok(all(t * t > 9 for t in (3.01, 4, 10)) and (-4) ** 2 > 9 and not (-4 > 3), "e6 Q2")
ok(all((t * t <= 9) <= (t <= 3) for t in [s / 10 for s in range(-50, 51)]), "e6 Q3 : contraposée vraie")
ok(25 - 4 * 1 * 6 == 1 and sp.solve(x ** 2 - 5 * x + 6, x) == [2, 3], "e6 Q5 : Δ = 1, a et c positifs")
# ================================================================ exercice 7
ok(all((6 * n) % 2 == 0 for n in range(50)) and 4 % 6 != 0, "e7 Q1")
ok(sp.diff(x ** 3, x) == 3 * x ** 2, "e7 Q2")
ok(set(sp.solve(x ** 2 - x, x)) == {0, 1}, "e7 Q4")
ok(3 ** 2 + 4 ** 2 == 5 ** 2, "e7 Q5 : exemple de Pythagore")
# ================================================================ exercice 8
ok(sp.expand((3 * k + 1) ** 2 - 3 * (3 * k ** 2 + 2 * k) - 1) == 0 and sp.expand((3 * k + 2) ** 2 - 3 * (3 * k ** 2 + 4 * k + 1) - 1) == 0,
   "e8 Q3 : développements")
ok(all((n * n) % 3 in (0, 1) for n in range(300)) and all((n * n) % 3 == 0 for n in range(0, 300, 3)), "e8 Q3 : restes")
ok(all(((n * n) % 3 == 0) <= (n % 3 == 0) for n in range(300)), "e8 Q5")
ok(all((n * n + n + 1) % 2 == 1 for n in range(300)), "e8 Q2")
# ================================================================ exercice 9
r, q = sp.symbols("r q", positive=True)
ok(sp.expand((2 * r) ** 2 - 4 * r ** 2) == 0 and sp.solve(sp.Eq(4 * r ** 2, 2 * q ** 2), q) == [sp.sqrt(2) * r], "e9 Q2")
ok(not sp.sqrt(2).is_rational, "e9 : √2 irrationnel (sympy)")
ok(90 + 90 == 180, "e9 Q5 : deux angles obtus dépassent 180°")
# ================================================================ DS
ok(30 + 25 - 10 == 45 and 120 - 45 == 75 and F(10, 25) == F(2, 5), "DS Q1-Q3")
ok(30 - 10 == 20 and 25 - 10 == 15 and 120 - 30 - 25 == 65, "DS Q4-Q5 et erreur fréquente")
ok(all(((n * n + 2 * n) % 2 == 1) <= (n % 2 == 1) for n in range(-100, 100)), "DS Q7")
ok(sp.expand((2 * k) ** 2 + 2 * 2 * k - 2 * (2 * k ** 2 + 2 * k)) == 0, "DS Q7 : n² + 2n = 2(2k² + 2k)")

# ================================================================ textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10, "un « À retenir » par exercice")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS and "\\forall" not in EXOS and COURS.count("\\forall") == 1,
   "renvoi à la fiche ; ∀ seulement cité comme non exigible")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
