# -*- coding: utf-8 -*-
"""Chapitre 571 « Automatismes : évolutions, calcul, graphiques et probabilités » (Première, écrit le 27/11).
Toutes les valeurs du cours et des dix exercices sont recalculées (fractions exactes, sympy pour l’algèbre) ;
la courbe h de l’exercice 3 est lue dans figures.py (même fonction que la figure)."""
import importlib.util
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_573.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
x = sp.symbols("x")


def ok(c, m):
    N_[0] += 1
    assert c, m


spec = importlib.util.spec_from_file_location("fig571", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
B = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)}
ok(len(B) == 10, "10 exercices")

# ================================================================ cours
ok(80 * F("1.15") == 92 and 60 / F("0.8") == 75 and F(20, 250) == F("0.08") and F("0.975") - 1 == F("-0.025"), "cours I : quatre calculs")
ok(F("1.1") * F("0.9") == F("0.99") and F("1.05") ** 2 == F("1.1025") and 1 / F("1.25") == F("0.8"), "cours I : successives, réciproque")
ok(sp.expand((2 * x - 3) ** 2) == 4 * x ** 2 - 12 * x + 9 and sp.expand((x + 5) * (x - 5)) == x ** 2 - 25, "cours II : développer")
ok(sp.expand((3 * x - 2) * (3 * x + 2)) == 9 * x ** 2 - 4 and sp.expand((x + 5) ** 2) == x ** 2 + 10 * x + 25, "cours II : factoriser")
ok(sp.expand(3 * (x - 2) - (x - 4)) == 2 * x - 2, "cours II : réduire")
ok(set(sp.solve((2 * x - 6) * (x + 4), x)) == {3, -4} and set(sp.solve(x ** 2 - 5 * x, x)) == {0, 5}, "cours II : produits nuls")
ok(all(((-2 * t + 6) > 0) == (t < 3) for t in (-5, 0, 2.9, 3.1, 7)), "cours II : signe de -2x + 6")
ok(all(((t - 1) * (t + 3) < 0) == (-3 < t < 1) for t in (-5, -3, -2, 0, 1, 2)), "cours II : signe de (x - 1)(x + 3)")
ok(all((-2 * (t - 1) * (t - 4) > 0) == (1 < t < 4) for t in (0, 1, 2, 3.9, 4, 5)), "cours II : raccourci")
f = lambda t: t * t - 2 * t - 3  # noqa: E731
ok(f(0) == f(2) == -3 and f(-1) == f(3) == 0 and f(-2) == f(4) == 5 and f(1) == -4, "cours III : courbe de f")
ok(all((f(t / 10) < -3) == (0 < t / 10 < 2) for t in range(-20, 41)), "cours III : f(x) < -3 sur ]0 ; 2[")
ok(all((f(t / 10) >= 0) == (t / 10 <= -1 or t / 10 >= 3) for t in range(-20, 41)), "cours III : f(x) ≥ 0")
ok(-F(2, 3) * 3 + 2 == 0 and F(5 - 1, 4 - 2) == 2 and 1 - 2 * 2 == -3 and 2 * 4 - 3 == 5, "cours III : droites")
ok(14 - 8 == 6 and 19 - 4 == 15, "cours IV : boîte")
ok(F(10 + 8 + 32, 4) == F(25, 2), "cours IV : moyenne 12,5")
ok(sp.solve(sp.Eq((26 + 16 * x) / (3 + x), 15), x) == [19] and 10 * 1 + 8 * 2 == 26, "cours IV : x = 19")
ok(F(60, 200) == F(3, 10) and F(60, 100) == F(3, 5) and F(60, 110) == F(6, 11), "cours V : tableau croisé")
pAB = F(2, 5) * F(3, 10)
pB = pAB + F(3, 5) * F(1, 2)
ok(pAB == F(3, 25) and pB == F(21, 50) and pAB / pB == F(2, 7), "cours V : arbre")
ok(F(2, 5) * F(7, 10) == F(7, 25) and F(3, 5) * F(1, 2) == F(3, 10), "cours V : chemins de la figure (0,28 et 0,3)")
ok(F(2, 3) + F(1, 6) == F(5, 6) and 2 * 4 == 8 and 3 + 2 == 5 and F(3, 10) * F(2, 5) == F(3, 25), "cours VI : liste de Seconde")
ok(sp.sqrt(50) == 5 * sp.sqrt(2) and sp.solve(sp.Eq(3 * x - 7, 2 * x + 5), x) == [12], "cours VI : racine, inéquation")
ok(F("1.2") * F("0.8") == F("0.96") and 1 / F("0.8") == F("1.25") and F(5 - 1, 2) == 2, "cours VII : vrai / faux")
ok(len(COURS) >= 14000 and COURS.count("[IMAGE_") == 6, "cours : longueur, six figures")

# ================================================================ exercice 1
ok(120 * F("1.15") == 138 and 84 / F("0.7") == 120 and 84 * F("1.3") == F("109.2"), "e1 Q1-Q2")
ok(F(672 - 640, 640) == F("0.05") and F("1.2") * F("1.1") == F("1.32"), "e1 Q4-Q5")
ok(1 / F("1.6") == F(5, 8) == F("0.625") and F("1.6") * F("0.4") == F("0.64"), "e1 Q6")
# ================================================================ exercice 2
ok(set(sp.solve((3 * x - 6) * (x + 5), x)) == {-5, 2} and set(sp.solve(x ** 2 - 7 * x, x)) == {0, 7}, "e2 Q1-Q2")
ok(all(((-3 * t + 12) > 0) == (t < 4) for t in (0, 3.9, 4.1, 9)), "e2 Q3")
ok(all(((t - 2) * (t + 1) < 0) == (-1 < t < 2) for t in (-3, -1, 0, 1.9, 2, 3)), "e2 Q4")
ok(sp.expand((2 * x - 1) ** 2 - (x + 3) * (x - 3)) == 3 * x ** 2 - 4 * x + 10, "e2 Q5")
ok(sp.expand((2 * x - 5) * (2 * x + 5)) == 4 * x ** 2 - 25 and sp.expand((x - 4) ** 2) == x ** 2 - 8 * x + 16, "e2 Q6")
# ================================================================ exercice 3 (courbe h de figures.py)
h = FIG.h_e3
xs = [-4 + k / 1000 for k in range(8001)]
ok(abs(h(1) - 3) < 1e-12 and abs(h(-4) - 3) < 1e-12 and max(h(t) for t in xs) <= 3 + 1e-12, "e3 Q1 : h(1) = 3, maximum 3")
ok([t for t in xs if abs(h(t) - 3) < 1e-9] == [-4.0, 1.0], "e3 Q1 : antécédents de 3")
ok(abs(h(-2) + 1) < 1e-12 and abs(h(3) + 1) < 1e-12, "e3 Q2 : h(-2) = h(3) = -1")
sol = [t for t in xs if abs(h(t) + 1) < 1e-9]
ok(sol == [-2.0, 3.0], f"e3 Q2 : seules solutions {sol}")
ok(all((h(t) > -1 + 1e-12) == (t < 3 and abs(t + 2) > 1e-9) for t in xs if abs(t - 3) > 1e-6), "e3 Q3 : h(x) > -1")
ok(all(h(a) >= h(b) for a, b in zip(xs, xs[1:]) if b <= -2) and all(h(a) <= h(b) for a, b in zip(xs, xs[1:]) if -2 <= a and b <= 1)
   and all(h(a) >= h(b) for a, b in zip(xs, xs[1:]) if a >= 1), "e3 Q4 : variations")
ok(abs(h(4) + 2) < 1e-12, "e3 Q4 : h(4) = -2")
z = FIG.zeros_h()
ok(len(z) == 3 and -4 < z[0] < -2 < z[1] < 1 < z[2] < 3, f"e3 Q5 : trois solutions {z}")
ok(h(0) > 0 and round(h(0)) == 2, f"e3 Q5 : h(0) ≈ 2 ({h(0)})")
# ================================================================ exercice 4
ok(2 * 0 - 1 == -1 and 2 * 1 - 1 == 1 and F(-3, 2) * 2 + 3 == 0, "e4 Q1-Q2")
ok(F(-4 - 4, 3 - (-1)) == -2 and 2 * 5 - 1 == 9, "e4 Q3-Q4")
ok(F(1, 2) * (-2) + 2 == 1 and F(1, 2) * 0 + 2 == 2, "e4 Q5 : E et (0 ; 2) sur d3")
ok(F(-3, 2) * F(8, 7) + 3 == 2 * F(8, 7) - 1, "figure : intersection de d1 et d2 en x = 8/7")
# ================================================================ exercice 5
L = FIG.LIVRES
serie = sorted(v for v, n in enumerate(L) for _ in range(n))
ok(L == [3, 6, 9, 6, 3, 3] and sum(L) == 30 and L[3] + L[4] + L[5] == 12 and F(L[0] + L[1], 30) == F(3, 10), "e5 Q1-Q2")
ok(F(sum(v * n for v, n in enumerate(L)), 30) == F(23, 10) and sum(v * n for v, n in enumerate(L)) == 69, "e5 Q3")
ok(F(serie[14] + serie[15], 2) == 2 and serie[7] == 1 and serie[22] == 3, "e5 Q4 : médiane 2, Q1 = 1, Q3 = 3")
ok(F(9, 30) * 360 == 108 and min(serie) == 0 and max(serie) == 5, "e5 Q5 et boîte")
# ================================================================ exercice 6
ok(F(120, 400) == F(3, 10) and F(120, 250) == F(12, 25) == F("0.48") and F(120, 200) == F(3, 5), "e6 Q1-Q3")
pAC = F(1, 4) * F(3, 5)
pC = pAC + F(3, 4) * F(1, 5)
ok(pAC == F(3, 20) and pC == F(3, 10) and pAC / pC == F(1, 2), "e6 Q4-Q6")
ok(F(1, 4) * F(2, 5) == F(1, 10) and F(3, 4) * F(4, 5) == F(3, 5), "e6 : chemins de la figure")
# ================================================================ exercice 7
ok(F(2, 3) - F(1, 4) * 2 == F(1, 6) and F(1, 10) == F("0.1"), "e7 Q1-Q2")
ok(2 * 3 == 6 and 3 - 5 == -2 and sp.sqrt(50) + sp.sqrt(8) == 7 * sp.sqrt(2), "e7 Q3-Q4")
ok(F("0.4") * F("0.25") == F("0.1") and math.isqrt(25 + 144) == 13 and 13 ** 2 == 169, "e7 Q5-Q6")
# ================================================================ exercice 8
Bc = lambda n: 5 + F("1.4") * n  # noqa: E731
ok(Bc(8) == F("16.2") and [n for n in range(0, 11) if Bc(n) < 12] == [0, 1, 2, 3, 4] and Bc(5) == 12, "e8 Q1-Q3")
ok(12 * F("1.25") == 15 and F(10) / F("1.4") == F(50, 7) and [n for n in range(0, 11) if Bc(n) < 15] == list(range(8)), "e8 Q4")
ok(round(50 / 7, 2) == 7.14 and F(12, 15) == F("0.8") and 15 * F("0.75") == F("11.25"), "e8 Q5")
# ================================================================ exercice 9
ok(F(120, 200) == F(3, 5) and F(90, 200) == F(9, 20) and F(90, 120) == F(3, 4) and F(20, 80) == F(1, 4), "e9 Q1-Q2")
ok(F(3, 5) * F(3, 4) == F(9, 20) and F(3, 5) * F(1, 4) == F(3, 20) and F(2, 5) * F(1, 4) == F(1, 10) and F(2, 5) * F(3, 4) == F(3, 10), "e9 Q3 : chemins")
ok(F(90, 110) == F(9, 11) and round(9 / 11, 2) == 0.82, "e9 Q4")
ok(F(110, 200) == F(11, 20) and F(3, 5) * F(11, 20) == F(33, 100) != F(9, 20), "e9 Q5")
# ================================================================ DS
ok(F(3, 4) - F(5, 6) == F(-1, 12) and F("1.08") * F("0.95") == F("1.026") and 150 / F("1.25") == 120, "DS Q1-Q3")
ok(set(sp.solve((x + 4) * (2 * x - 1), x)) == {-4, sp.Rational(1, 2)}, "DS Q4")
ok(all((-2 * (t - 3) * (t + 1) > 0) == (-1 < t < 3) for t in (-2, -1, 0, 2.9, 3, 4)), "DS Q5")
ok(sp.expand((x - 3) ** 2 - (x - 1) * (x + 1)) == -6 * x + 10, "DS Q6")
ok(F(-1 - 5, 4 - 2) == -3, "DS Q7")
k = lambda t: -t * t + 2 * t + 3  # noqa: E731
ok(k(0) == k(2) == 3 and all((k(t / 10) >= 3) == (0 <= t / 10 <= 2) for t in range(-20, 41)), "DS Q8")
ok(F(3, 4) * 4 - 2 == 1 and F(3, 4) * 0 - 2 == -2, "DS Q9")
ok(sp.solve(sp.Eq((24 + 9 + 15 * x) / (3 + x), 13), x) == [3] and F(24 + 9 + 45, 6) == 13, "DS Q10")
ok(F(15, 15 + 9) == F(5, 8) and F(15, 20) == F(3, 4), "DS Q11")
ok(F(3, 10) * F(1, 2) + F(7, 10) * F(1, 5) == F(29, 100) and F(7, 10) * F(4, 5) == F(56, 100), "DS Q12 et chemins")

# ================================================================ textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10, "un « À retenir » par exercice")
ok("QCM" not in EXOS and "brevet" not in EXOS.lower(), "réponses courtes, pas de QCM")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
