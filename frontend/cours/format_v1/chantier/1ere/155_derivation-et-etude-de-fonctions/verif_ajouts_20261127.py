# -*- coding: utf-8 -*-
"""Valeurs écrites le 27/11 (couverture du programme 2026) : dérivée de x^n pour n entier relatif (cours, exercice
1367 question 5) et méthode de Newton (cours, figure n155_c_newton). Dérivées contrôlées par différences finies."""
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_155.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def derivee(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


# ---------------- (1/x^p)' = -p / x^(p+1), et (x^n)' = n x^(n-1) pour n négatif
for p in range(1, 6):
    for x in (0.5, 1.3, 2.0, -1.7):
        ok(abs(derivee(lambda t: 1 / t ** p, x) + p / x ** (p + 1)) < 1e-5, f"1/x^{p} en {x}")
for x in (0.7, 1.5, 3.0):
    ok(abs(derivee(lambda t: 3 / t ** 2, x) + 6 / x ** 3) < 1e-5, "cours : (3/x^2)'")
    ok(abs(derivee(lambda t: 1 / t ** 4, x) + 4 / x ** 5) < 1e-5, "cours : (1/x^4)'")
    ok(abs(derivee(lambda t: 1 / t, x) + 1 / x ** 2) < 1e-5, "cours : n = -1")
    # exercice 1367, question 5
    ok(abs(derivee(lambda t: 1 / t ** 2, x) + 2 / x ** 3) < 1e-5, "1367 Q5 a")
    ok(abs(derivee(lambda t: 5 / t ** 3 + 2 * t, x) - (2 - 15 / x ** 4)) < 1e-5, "1367 Q5 b")
    ok(abs(derivee(lambda t: t ** 2 + 1 / t ** 2, x) - (2 * x - 2 / x ** 3)) < 1e-5, "1367 Q5 c")
# h'(x) = 0 sur ]0 ; +inf[ seulement pour x = 1 (h' strictement croissante : 2 + 6/x^4 > 0)
ok(2 * 1 - 2 / 1 ** 3 == 0 and all((2 * x - 2 / x ** 3 > 0) == (x > 1) for x in (0.3, 0.9, 0.99, 1.01, 2, 5)), "1367 Q5 c : seule solution 1")
ok("## Question 5 : Puissances d’exposant négatif" in EXOS and "5. a) $f'(x) = -\\dfrac{2}{x^3}$." in EXOS, "1367 Q5 présente")

# ---------------- méthode de Newton sur x^2 - 2, x0 = 3
x0 = F(3)
x1 = x0 - (x0 ** 2 - 2) / (2 * x0)
x2 = x1 - (x1 ** 2 - 2) / (2 * x1)
x3 = x2 - (x2 ** 2 - 2) / (2 * x2)
ok(x1 == F(11, 6) and round(float(x1), 3) == 1.833 and round(float(x2), 3) == 1.462 and round(float(x3), 3) == 1.415, "Newton : x1, x2, x3")
ok(x1 ** 2 - 2 == F(49, 36) and x2 == F(193, 132), "Newton : f(x1) = 49/36, x2 = 193/132")
# tangente en M1 : y = (11/3) x - 193/36, qui s'annule en x2
ok(F(11, 3) * x1 - F(193, 36) == x1 ** 2 - 2 and F(11, 3) * x2 - F(193, 36) == 0, "figure : tangente en M1")
ok(6 * x1 - 11 == 0 and 6 * 3 - 11 == 7, "figure : tangente en M0 y = 6x - 11")
ok("{(11/3)*x-193/36}" in FIG and "domain=1.46212:2.05" in FIG and "domain=1.83333:3.12" in FIG, "figure : tracés")
ok("x_1 = 3 - \\dfrac{7}{6} = \\dfrac{11}{6} \\approx 1{,}833" in COURS and "x_2 \\approx 1{,}462" in COURS
   and "x_3 \\approx 1{,}415" in COURS, "cours : valeurs de Newton")
ok("::: propriete Puissances d’exposant entier relatif" in COURS and "[IMAGE_8]" in COURS, "cours : nouvelles parties")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
