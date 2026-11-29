# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : chapitre renommé « Trigonométrie », fonctions cosinus et
sinus retirées ; questions flash, questions 4 ajoutées, partie C du DS, méthodes et automatismes du cours).
Les calculs plus anciens restent vérifiés par verif_trigo.py."""
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_157.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_81.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
PI = math.pi
c, s, r = math.cos, math.sin, math.sqrt


def ok(cond, m):
    N_[0] += 1
    assert cond, m


def pr(a, b, eps=1e-9):
    return abs(a - b) < eps


def meme_point(a, b):
    k = (a - b) / (2 * PI)
    return pr(k, round(k))


def solutions(f, a, b, n=240000):
    """Zéros de f sur [a ; b] (changements de signe et zéros exacts), arrondis."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    sol = set()
    for x0, x1 in zip(xs, xs[1:]):
        y0, y1 = f(x0), f(x1)
        if abs(y0) < 1e-12:
            sol.add(round(x0, 4))
        elif y0 * y1 < 0:
            lo, hi = x0, x1
            for _ in range(60):
                mid = (lo + hi) / 2
                if f(lo) * f(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            sol.add(round((lo + hi) / 2, 4))
    if abs(f(b)) < 1e-12:
        sol.add(round(b, 4))
    return sorted(sol)


def archimede(etapes):
    n, cote = 6, 1.0
    for _ in range(etapes):
        cote = r(2 - r(4 - cote * cote))
        n *= 2
    return n, n * cote / 2


# ---------------- cours
ok(meme_point(17 * PI / 6, 5 * PI / 6) and meme_point(-7 * PI / 4, PI / 4), "cours : se ramener à un tour")
ok(pr(c(5 * PI / 6), -r(3) / 2) and pr(s(5 * PI / 6), 0.5), "cours : coordonnées du point image de 5π/6")
ok(pr(8 * s(PI / 6), 4) and pr(8 * c(PI / 6), 4 * r(3)), "cours : triangle rectangle, AC = 4 et AB = 4√3")
ok(pr(c(3 * PI / 4), -r(2) / 2) and pr(s(3 * PI / 4), r(2) / 2), "cours : trois graduations en π/4")
ok(pr(c(5 * PI / 4), -r(2) / 2) and pr(s(11 * PI / 6), -0.5) and pr(c(2 * PI / 3) + s(5 * PI / 6), 0), "cours : valeurs exactes pas à pas")
x = -math.asin(3 / 5)
ok(pr(s(x), -0.6) and pr(c(x), 0.8) and -PI / 2 <= x <= 0, "cours : cosinus connaissant le sinus")
ok(archimede(1)[0] == 12 and round(archimede(1)[1], 4) == 3.1058 and archimede(4)[0] == 96 and round(archimede(4)[1], 4) == 3.1410, "cours : Archimède, 12 et 96 côtés")
ok(pr(c(2 * PI / 3), -0.5) and pr(2 * c(PI / 3), 1) and meme_point(PI / 4, 9 * PI / 4), "cours : vrai / faux")
ok(pr(c(PI + 0.7), -c(0.7)) and pr(s(PI + 0.7), -s(0.7)) and pr(c(PI - 0.7), -c(0.7)), "cours : π + x (origine) et π − x (axe des ordonnées)")
ok(COURS.startswith("Titre: Trigonométrie\n") and FICHE.startswith("Titre: Résumé : Trigonométrie\n"), "titres du cours et de la fiche")
ok("## V. Fonctions cosinus et sinus" not in COURS and "## V. Méthodes et automatismes" in COURS and "Pour aller plus loin : les fonctions cosinus et sinus" in COURS and len(COURS) >= 14000, "cours : programme 2026")
ok("## IV. Fonctions cosinus et sinus" not in FICHE and "## IV. Automatismes (sans calculatrice)" in FICHE and "[IMAGE_3]" not in FICHE, "fiche : programme 2026")

# ---------------- questions flash
ok(pr(150 * PI / 180, 5 * PI / 6) and pr(3 * 180 / 4, 135), "flash Q1-Q2")
ok(pr(4 * PI / 2, 2 * PI) and round(2 * PI, 2) == 6.28, "flash Q3")
ok(pr(c(PI / 3) + s(PI / 6), 1) and pr(c(2 * PI / 3), -0.5) and pr(s(-PI / 4), -r(2) / 2), "flash Q4-Q6")
ok(pr(r(1 - 0.36), 0.8), "flash Q7")
ok(pr(4 * PI / 6, 2 * PI / 3) and pr(c(2 * PI / 3), -0.5) and pr(s(2 * PI / 3), r(3) / 2), "flash Q8")

# ---------------- questions 4 ajoutées
ok(pr(5 * PI / 2 - (-3 * PI / 2), 4 * PI) and meme_point(5 * PI / 2, PI / 2) and meme_point(-3 * PI / 2, PI / 2), "1384 Q4 : même point image J")
ok(pr(c(PI / 6) * s(PI / 3) - s(PI / 6) * c(PI / 3), 0.5), "1386 Q4 : A = 1/2")
ok(solutions(lambda t: 2 * s(t) - 1, 0, 2 * PI) == [round(PI / 6, 4), round(5 * PI / 6, 4)], "1387 Q4 : π/6 et 5π/6")
ok(pr(PI - PI / 6, 5 * PI / 6) and pr(c(5 * PI / 6), -r(3) / 2) and pr(s(5 * PI / 6), 0.5), "1392 Q4 : P image de 5π/6")
ok(round(24 * PI, 1) == 75.4 and pr(PI * 0.5, PI / 2) and round(12 * PI / 2, 1) == 18.8, "1388 Q4 : 24π et 6π")

# ---------------- DS, partie C
ok(pr(5 * 180 / 12, 75) and pr(210 * PI / 180, 7 * PI / 6), "DS 4a")
ok(pr(6 * 5 * PI / 6, 5 * PI) and round(5 * PI, 1) == 15.7 and 6 * 150 == 900, "DS 4b")
M = (c(2 * PI / 3), s(2 * PI / 3))
Mp = (c(2 * PI / 3 + PI), s(2 * PI / 3 + PI))
ok(pr(M[0], -0.5) and pr(M[1], r(3) / 2) and pr(Mp[0], 0.5) and pr(Mp[1], -r(3) / 2), "DS 4c")
ok(pr(math.dist(M, Mp), 2) and pr((M[0] + Mp[0]) / 2, 0) and pr((M[1] + Mp[1]) / 2, 0), "DS 4d")
ok(meme_point(2 * PI / 3 + PI, 5 * PI / 3), "schéma DS : M' placé en 5π/3")

# ---------------- erreurs fréquentes (valeurs citées)
ok(pr(c(5 * PI / 4) + s(7 * PI / 6), (-r(2) - 1) / 2), "1390 Q1")
ok(solutions(lambda t: 2 * s(t) - r(3), 0, 2 * PI) == [round(PI / 3, 4), round(2 * PI / 3, 4)], "1390 Q3")
ok(pr(c(7 * PI / 6), -r(3) / 2) and pr(s(7 * PI / 6), -0.5) and meme_point(13 * PI / 6, PI / 6), "1386 Q1-Q2")
ok(solutions(s, 0, 2 * PI) == [0.0, round(PI, 4), round(2 * PI, 4)], "1387 Q1 : sin x = 0 a trois solutions")
ok(meme_point(11 * PI / 6, -PI / 6) and pr(19 * PI / 3 - PI / 3, 6 * PI), "1387 Q2, 1392 Q2")
cp5 = (1 + r(5)) / 4
ok(pr(c(PI / 5), cp5) and pr(s(6 * PI / 5), -s(PI / 5)) and pr(s(PI / 5), r(10 - 2 * r(5)) / 4), "1391 Q1-Q2")
for t in (0.3, 1.1, 2.5):
    A = c(PI - t) + c(PI + t) + s(PI / 2 - t) + 3 * c(-t)
    B = s(PI - t) + s(-t) + c(PI / 2 - t)
    ok(pr(A, 2 * c(t)) and pr(B, s(t)), f"1391 Q3-Q4 en {t}")
ok(pr(2 * cp5, (1 + r(5)) / 2) and pr(c(PI / 5) + c(2 * PI / 5) + c(3 * PI / 5) + c(4 * PI / 5), 0), "1391 Q5-Q7")
ok(15 + 12 == 27 and all(pr(15 + 12 * s(th - PI / 2), 15 - 12 * c(th)) for th in (0.4, 1.7, 3)), "1388 Q1-Q2")
ok(pr(2 * PI / 6, PI / 3) and pr(r(2 - r(3)), archimede(1)[1] * 2 / 12) and pr(2 * s(PI / 12), r(2 - r(3))), "4606 Q1, Q2, Q5")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok("3\\sin x + 2" not in EXOS and "=== Type examen" not in EXOS and "Fonctions trigonométriques" not in EXOS, "exercices : plus de fonction trigonométrique étudiée")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1389", "4607"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
