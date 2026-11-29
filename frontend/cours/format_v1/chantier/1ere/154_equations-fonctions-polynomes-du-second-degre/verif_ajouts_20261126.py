# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : questions flash, automatismes, lecture graphique,
problème d’aire, erreurs fréquentes, nouveaux schémas). Les calculs plus anciens restent vérifiés par
verif_second_degre.py."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_154.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_71.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def racines(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return []
    r = math.sqrt(d)
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def proche(x, y):
    return abs(x - y) < 1e-9


# ---------------- cours
ok((lambda x: x * x + 6 * x)(1.7) - ((1.7 + 3) ** 2 - 9) < 1e-12, "cours : x² + 6x = (x + 3)² − 9")
ok(all(proche(x * (x - 5), 0) for x in (0, 5)) and racines(1, -5, 0) == [0, 5], "cours : x² = 5x")
ok(2 + 3 - 5 == 0 and racines(2, 3, -5) == [-2.5, 1.0], "cours : racine évidente de 2x² + 3x − 5, autre racine −5/2")
f = lambda x: 2 * (x - 1) * (x - 4)
ok(f(0) == 8 and all(f(x) == 2 * x * x - 10 * x + 8 for x in range(-5, 6)), "cours : 2(x − 1)(x − 4) = 2x² − 10x + 8")
ok(all(m * m - 16 == 0 for m in (4, -4)) and racines(1, 4, 4) == [-2.0] and racines(1, -4, 4) == [2.0], "cours : x² + mx + 4, racine double")
ok(all((x + 2) ** 2 - x * x == 4 * x + 4 for x in range(-5, 9)), "cours : aire de l’allée 4x + 4")
ok(16 + 16 == 32 and proche(math.sqrt(32), 4 * math.sqrt(2)), "cours : Δ = 32, √32 = 4√2")
r = racines(1, -4, -4)
ok(proche(r[0], 2 - 2 * math.sqrt(2)) and proche(r[1], 2 + 2 * math.sqrt(2)) and r[0] < 0 and round(r[1], 2) == 4.83, "cours : 2 ± 2√2, on garde ≈ 4,83")
ok(racines(1, 0, -9) == [-3.0, 3.0] and racines(1, -5, 6) == [2.0, 3.0], "cours : vrai/faux")
ok("## VI. Automatismes et méthodes rapides" in COURS and "## VII. Méthodes et erreurs fréquentes" in COURS and len(COURS) >= 14000, "cours : parties VI et VII, longueur")
ok("## IV. Automatismes (sans calculatrice)" in FICHE and "## V. Les pièges à éviter" in FICHE, "fiche : automatismes")

# ---------------- questions flash (7232)
ok(racines(2, 7, -15) == [-5.0, 1.5], "flash Q1 : (2x − 3)(x + 5) = 2x² + 7x − 15")
ok((-6) ** 2 - 4 * 1 * 5 == 16, "flash Q2")
ok(racines(1, -7, 0) == [0.0, 7.0], "flash Q3")
ok(all(x * x + 4 * x + 1 == (x + 2) ** 2 - 3 for x in range(-6, 7)), "flash Q4")
g = lambda x: 2 * (x - 1) ** 2 + 3
ok(g(1) == 3 and all(g(x) > 3 for x in (0, 0.5, 1.5, 2)), "flash Q5 : sommet (1 ; 3), minimum")
ok(4 + 5 == 9 and 4 * 5 == 20 and racines(1, -9, 20) == [4.0, 5.0], "flash Q6")
ok(3 - 5 + 2 == 0 and racines(3, -5, 2) == [2 / 3, 1.0] and F(2, 3) == F(2, 3), "flash Q7")
h = lambda x: -(x - 1) * (x - 4)
ok(h(1) == 0 == h(4) and all(h(1 + k / 10) > 0 for k in range(1, 30)) and h(2.5) == 2.25, "flash Q8 : positif entre 1 et 4, sommet (2,5 ; 2,25)")
ok(h(2.5) > h(3) > h(3.5) > 0, "flash Q8 : f décroît sur [2,5 ; 4] tout en restant positive")

# ---------------- erreurs fréquentes (valeurs citées)
ok(racines(1, 1, -6) == [-3.0, 2.0] and (-6) ** 2 - 4 * 9 == 0 and racines(1, -6, 9) == [3.0], "1313 Q2-Q3")
ok(25 - 24 == 1 and racines(1, -5, 6) == [2.0, 3.0], "1313 Q4")
ok((-8) ** 2 - 4 * 2 * 6 == 16 and racines(2, -8, 6) == [1.0, 3.0] and (8 - 4) / 4 == 1 and (8 + 4) / 4 == 3, "1324 A1-A2")
ok(all(2 * x * x - 8 * x == 2 * (x - 2) ** 2 - 8 for x in range(-5, 6)), "1324 A4 et 1317 Q2")
ok(all(x * (8 - x) == -(x - 4) ** 2 + 16 for x in range(0, 9)) and max(x * (8 - x) for x in range(9)) == 16, "1324 B1-B3")
ok(all((m + 2) ** 2 - 8 * m == (m - 2) ** 2 for m in range(-6, 7)), "1324 C1")
ok(all(x * x - 4 * x == (x - 2) ** 2 - 4 for x in range(-5, 6)) and all(-x * x + 6 * x == -(x - 3) ** 2 + 9 for x in range(-5, 6)), "1317 Q1, Q3")
ok(all(-x * x + 4 * x - 4 == -(x - 2) ** 2 for x in range(-5, 6)) and 2 ** 2 - 4 * 3 < 0, "1318 Q2-Q3")
ok(-3 + 6 - 3 == 0, "1318 Q5 : m(1) = 0")
ok(racines(1, -7, 12) == [3.0, 4.0] and F(-8, 2) / F(6, 2) == F(-4, 3), "1319 Q1, Q4 (S/P)")
ok(all(m * m - 36 == 0 for m in (6, -6)) and 5 - 3 - 2 == 0 and F(-2, 5) == F(-2, 5), "1319 Q5-Q6")
ok(all((x - 2) * (x + 3) == 0 for x in (2, -3)), "1319 Q3 et schéma : la famille passe par (−3 ; 0) et (2 ; 0)")
ok(all(4 * x * x - 12 * x + 9 == (2 * x - 3) ** 2 for x in range(-5, 6)), "1316 Q2")
ok(all(3 * x * x + 6 * x - 9 == 3 * (x - 1) * (x + 3) for x in range(-5, 6)), "1316 Q5")
ok(proche(racines(1, -2, -4)[1], 1 + math.sqrt(5)) and proche(math.sqrt(20), 2 * math.sqrt(5)), "1316 Q6")
ok(1 - 4 == -3 and racines(1, 1, 1) == [], "1316 Q7")
q = lambda x: x * x + x + 1
ok(q(-0.5) == 0.75 and all(q(x / 10) >= 0.75 for x in range(-40, 40)), "schéma 1316 : sommet (−0,5 ; 0,75)")
ok(all((x - 3) ** 2 > 0 for x in (0, 1, 2, 4, 5)) and (3 - 3) ** 2 == 0, "schéma 1313 : un seul point sur l’axe")
ok(22 * 23 == 506 and racines(1, 1, -506) == [-23.0, 22.0], "1323 Q1 : n(n + 1) = 506")
ok(racines(-5, 30, -40) == [2.0, 4.0], "1323 Q2 : 30t − 5t² > 40 pour 2 < t < 4")
ok(racines(2, -14, 24) == [3.0, 4.0] and 8 * 3 == 24 and 10 * 4 == 40 and 6 * 4 == 24 and 8 * 5 == 40, "1320 Q4 : deux jardins (8 × 3 et 6 × 4)")
ok(proche(-3 / (2 * -(4 + math.pi) / 8), 12 / (4 + math.pi)) and round(12 / (4 + math.pi), 2) == 1.68, "1323 Q4 : 12/(4 + π)")
ok(all((20 - x) * (300 + 25 * x) == -25 * x * x + 200 * x + 6000 for x in range(21)), "1320 Q3 : recette R(x)")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 13 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
