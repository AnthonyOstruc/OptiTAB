# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : questions flash, approximation affine, fonctions paires et
impaires, DS remis au programme, erreurs fréquentes, nouveaux schémas). Les calculs plus anciens restent vérifiés par
verif_derivation.py."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_155.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_72.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def der(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def proche(a, b, eps=1e-6):
    return abs(a - b) < eps


# ---------------- cours
ok(proche(1.003 ** 2, 1.006009) and proche(1 + 2 * 0.003, 1.006), "cours : 1,003² ≈ 1,006 (exact 1,006009)")
ok(all((3 * x - 1) ** 2 == 9 * x * x - 6 * x + 1 for x in range(-5, 6)) and proche(der(lambda x: (3 * x - 1) ** 2, 0.7), 18 * 0.7 - 6), "cours : (3x − 1)² développé, dérivée 18x − 6")
p = lambda x: x * x + 2 * x
ok(p(1) == 3 and p(-1) == -1 and p(-1) not in (3, -3), "cours : x² + 2x ni paire ni impaire")
ok(all((-x) ** 3 == -x ** 3 and (-x) ** 2 == x ** 2 and F(1, -x) == -F(1, x) for x in range(1, 6)), "cours : parité des fonctions de référence")
ok("## VI. Fonctions paires et impaires" in COURS and "::: propriete Approximation affine" in COURS and "## VII. Automatismes" in COURS, "cours : nouvelles parties")
ok("::: propriete Dérivée de $x \\mapsto g(ax + b)$" not in COURS and "::: exemple Fonction $x \\mapsto g(ax + b)$" not in COURS, "cours : g(ax + b) passé en « pour aller plus loin »")
ok("g(ax + b)" not in FICHE and "## IV. Approximation affine et parité" in FICHE, "fiche : programme 2026")

# ---------------- questions flash (7233)
f1 = lambda x: x ** 3 - 4 * x + 7
ok(all(proche(der(f1, x), 3 * x * x - 4, 1e-5) for x in (-2, 0.5, 3)), "flash Q1")
ok(proche(der(lambda x: 1 / x, 2), -0.25), "flash Q2 : g'(2) = −1/4")
ok(all(-1 * (x - 2) + 3 == -x + 5 for x in range(-5, 6)), "flash Q3 : y = −x + 5")
h4 = lambda x: (2 * x + 1) * (x - 3)
ok(all(proche(der(h4, x), 4 * x - 5, 1e-5) for x in (-1, 0, 2.5)) and all(h4(x) == 2 * x * x - 5 * x - 3 for x in range(-4, 5)), "flash Q4 : h'(x) = 4x − 5")
ok(all((2 * x - 6 <= 0) == (x <= 3) for x in range(-10, 11)), "flash Q5 : décroissante sur ]−∞ ; 3]")
ok(proche(5 + 3 * 0.01, 5.03), "flash Q6")
f8 = lambda x: -0.5 * x * x + 3 * x + 0.5
ok(f8(1) == 3 and proche(der(f8, 1), 2) and f8(3) == 5 and f8(2) == 4.5, "flash Q8 : f(1) = 3, f'(1) = 2, sommet (3 ; 5)")
ok(all(2 * x + 1 >= f8(x) for x in [k / 10 for k in range(0, 25)]) and 2 * 0 + 1 == 1 and 2 * 2 + 1 == 5, "flash Q8 : T : y = 2x + 1 au-dessus de la courbe, passe par (0 ; 1) et (2 ; 5)")
ok(f8(2) < 5 and f8(2.1) > 4.24 and proche(f8(5.25) - 2.47, 0, 0.01), "schéma flash : triangle de pente lisible, étiquettes hors des tracés")

# ---------------- approximation affine, parité (7234)
ok(math.sqrt(4) == 2 and proche(der(math.sqrt, 4), 0.25) and all(proche(0.25 * (x - 4) + 2, x / 4 + 1) for x in range(0, 9)), "nouveau-2 Q1")
ok(proche(2 + 0.1 / 4, 2.025) and proche(2 - 0.1 / 4, 1.975), "nouveau-2 Q2 : 2,025 et 1,975")
ok(round(math.sqrt(4.1), 5) == 2.02485 and round(math.sqrt(3.9), 5) == 1.97484, "nouveau-2 Q2 : valeurs de la calculatrice")
ok(0 < 2.025 - math.sqrt(4.1) < 0.0002 and 0 < 1.975 - math.sqrt(3.9) < 0.0002, "nouveau-2 Q2 : écarts < 0,0002, valeurs par excès")
ok(proche(2.025 - 2.02485, 0.00015) and proche(1.975 - 1.97484, 0.00016), "nouveau-2 Q2 : écarts affichés")
ok(all(math.sqrt(x) <= x / 4 + 1 + 1e-12 for x in [k / 10 for k in range(0, 93)]), "schéma : tangente au-dessus de la courbe de la racine carrée")
ok(proche(1.02 ** 3, 1.061208) and proche(1 + 3 * 0.02, 1.06) and round(1.02 ** 3 - 1.06, 4) == 0.0012, "nouveau-2 Q3")
u = lambda x: x ** 4 - 3 * x ** 2
v = lambda x: x ** 3 - 5 * x
ok(all(u(-x) == u(x) and v(-x) == -v(x) for x in range(-6, 7)), "nouveau-2 Q4")
w = lambda x: x * x + x
ok(w(1) == 2 and w(-1) == 0, "nouveau-2 Q5")
k = lambda x: -0.5 * x ** 3 + 2.5 * x
ok(k(1) == 2 and k(2) == 1 and k(-1) == -2 and k(-2) == -1 and all(k(-x) == -k(x) for x in (0.3, 1.1, 1.7)), "nouveau-2 Q6 et schémas")

# ---------------- erreurs fréquentes et DS (valeurs citées)
ok(proche((3.1 ** 2 - 9) / 0.1, 6.1) and proche(3.1 ** 2, 9.61) and (16 - 9) / (4 - 3) == 7, "1366 Q1-Q2")
s = lambda t: -t * t + 6 * t + 2
ok(proche(der(s, 3), 0) and s(3) == 11, "1373 Q3")
ok(all(20 - x == (40 - 2 * x) / 2 for x in range(0, 21)), "1373 Q1 : demi-périmètre 20")
ok(proche(der(lambda x: 1 / x + x, 2), 1 - 1 / 4), "1367 Q1 : h'(x) = 1 − 1/x²")
fq = lambda x: x * x - 4 * x + 3
ok(fq(2) == -1 and proche(der(fq, 2), 0), "1367 Q2 : tangente y = −1")
ok(all(3 * x * x - 12 * x + 9 == 3 * (x - 1) * (x - 3) for x in range(-5, 6)), "1368 Q1")
d = lambda x: x ** 3 - 3 * x + 2
ok(d(-2) == 0 and d(1) == 0 and proche(der(lambda x: x ** 3, 1), 3) and 1 ** 3 == 1, "4603 Q1, Q3")
ok(all(d(x) >= 0 for x in [j / 10 for j in range(-20, 60)]), "4603 Q4")
f4 = lambda x: x + 4 / x
ok(all(proche(der(f4, x), (x - 2) * (x + 2) / x ** 2, 1e-5) for x in (1.5, 3, 5)) and f4(2) == 4 and F(6) + F(4, 6) == F(20, 3), "4604 Q1")
ok(abs(0.1) / 0.1 == 1 and abs(-0.1) / -0.1 == -1, "4604 Q4")
ok(all(proche(-1 * (x - 0) + 2, -x + 2) for x in range(-3, 4)), "4605 Q4 : T : y = −x + 2")
kk = lambda x: 3 / x - 4 * math.sqrt(x)
ok(all(proche(der(kk, x), -3 / x ** 2 - 2 / math.sqrt(x), 1e-5) for x in (0.5, 1, 4)), "1374 question 7 (ex-B4)")
fc = lambda x: x ** 3 - 3 * x * x + 4
ok(fc(0) == 4 and fc(2) == 0 and fc(1) == 2 and proche(der(fc, 1), -3), "1374 Partie C")
r0 = (250 / math.pi) ** (1 / 3)
ok(round(r0, 2) == 4.30 and proche(500 / (math.pi * r0 ** 2), 2 * r0) and round(2 * r0, 2) == 8.60, "1374 Partie D")
ok(all(proche(4 * math.pi * r - 1000 / r ** 2, 4 * (math.pi * r ** 3 - 250) / r ** 2) for r in (1, 3, 6)), "1374 question 14")

# ---------------- questions 4 ajoutées (1367, 1373, 1368)
f7 = lambda x: x * x - 3 * x
ok(proche(der(f7, 2), 1) and f7(2) == -2 and all(1 * (x - 2) - 2 == x - 4 for x in range(-3, 4)), "1367 Q4 : point (2 ; −2), tangente y = x − 4")
B = lambda x: -x ** 3 + 3 * x * x + 9 * x
ok(all(-3 * x * x + 6 * x + 9 == -3 * (x - 3) * (x + 1) for x in range(-4, 6)) and B(0) == 0 and B(3) == 27 and B(5) == -5, "1373 Q4 : B'(x) factorisé, B(3) = 27, B(5) = −5")
ok(max(B(j / 100) for j in range(0, 501)) == 27, "1373 Q4 : maximum 27 en x = 3 sur [0 ; 5]")
f68 = lambda x: x ** 3 - 6 * x * x + 9 * x + 1
ok(f68(0) == 1 and proche(der(f68, 0), 9) and proche(f68(0.01), 1.089401) and round(1.09 - f68(0.01), 4) == 0.0006, "1368 Q4 : T : y = 9x + 1, f(0,01) ≈ 1,09")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok("g(ax + b)" not in EXOS and "=== Type examen" not in EXOS, "plus de g(ax + b) ni d’étiquette « Type examen »")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1365", "1369", "1370", "1371", "1372"] and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok(all(f"Id: {i}\n" in EXOS for i in ("1368", "1374")), "exercices de démonstration conservés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
