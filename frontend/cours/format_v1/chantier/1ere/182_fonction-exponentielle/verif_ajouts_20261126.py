# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : dérivée de t ↦ e^{at}, questions flash, DS complété,
automatismes, erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_exponentielle.py."""
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_170.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_79.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
E = math.e


def ok(c, m):
    N_[0] += 1
    assert c, m


def der(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def proche(a, b, eps=1e-6):
    return abs(a - b) < eps * max(1, abs(b))


# ---------------- cours
ok(all(proche(math.exp(2 * t + 3), math.exp(3) * math.exp(2 * t)) for t in (-1, 0.4, 2)), "cours : e^{at+b} = e^b × e^{at}")
ok(all(proche(der(lambda t: math.exp(-1.5 * t), t), -1.5 * math.exp(-1.5 * t), 1e-5) for t in (-1, 0, 1.2)), "cours : (e^{at})' = a e^{at}")
ok(all(math.exp(x) >= x + 1 for x in [k / 10 for k in range(-50, 51)]), "cours : e^x ≥ x + 1")
ok(proche(E ** 2 * E ** 3, E ** 5) and proche(math.exp(-1.3), 1 / math.exp(1.3)), "cours : vrai / faux")
ok("e^{at+b}$)." not in COURS and "1. On dérive (produit, quotient, $e^{at}$)." in COURS and "## VIII. Automatismes et erreurs fréquentes" in COURS and len(COURS) >= 14000, "cours : programme 2026")
ok("g(ax + b)" not in COURS and "u(ax + b)" not in COURS, "cours : plus de g(ax + b)")
ok("e^{at+b}" not in FICHE, "fiche : dérivée de e^{at}")

# ---------------- questions flash
ok(proche(math.exp(3) * math.exp(-5), math.exp(-2)), "flash Q1")
ok(all(proche(math.exp(2 * x + 1) / math.exp(x), math.exp(x + 1)) for x in (-2, 0.5, 3)), "flash Q2")
ok(all(proche(der(lambda t: math.exp(-3 * t), t), -3 * math.exp(-3 * t), 1e-5) for t in (-0.5, 0, 0.7)), "flash Q3")
ok(math.exp(2 - 2) == 1, "flash Q4")
ok(all(((1 - x) * math.exp(x) > 0) == (x < 1) for x in (-3, 0, 0.9, 1.1, 4)) and (1 - 1) * math.exp(1) == 0, "flash Q5")
ok(proche(der(math.exp, 0), 1) and math.exp(0) == 1, "flash Q6 : y = x + 1")
ok(all(proche(math.exp(0.5 * (n + 1)) / math.exp(0.5 * n), math.exp(0.5)) for n in range(6)) and round(math.exp(0.5), 2) == 1.65, "flash Q7")
f = lambda t: math.exp(2 * t)
ok(proche(der(f, 0), 2) and (3 - 1) / (1 - 0) == 2 and 2 * 1 + 1 == 3, "flash Q8 : k = 2, T passe par A(0 ; 1) et B(1 ; 3)")
ok(all(f(t) >= 2 * t + 1 - 1e-12 for t in [k / 20 for k in range(-32, 15)]) and f(0.72) < 4.3, "schéma flash : courbe au-dessus de T, dans la fenêtre")

# ---------------- DS (1292, partie B)
ok(proche(E ** 5 * E ** -2 / E ** 2, E) and all(proche(math.exp(x) ** 2 * math.exp(-x), math.exp(x)) for x in (-1, 2)), "DS Q7")
ok(2 * 4 - 1 == 4 + 3 and all((math.exp(-x) <= 1) == (x >= 0) for x in (-2, -0.1, 0, 0.1, 3)), "DS Q8")
P = lambda t: 500 * math.exp(0.04 * t)
ok(all(proche(der(P, t), 0.04 * P(t), 1e-5) and proche(0.04 * P(t), 20 * math.exp(0.04 * t)) for t in (0, 10, 50)), "DS Q9")
ok(all(proche(P(n + 1) / P(n), math.exp(0.04)) for n in range(5)) and round(math.exp(0.04), 4) == 1.0408 and round((math.exp(0.04) - 1) * 100, 2) == 4.08, "DS Q10 : +4,08 %")
g = lambda x: (x * x - 3) * math.exp(x)
ok(g(0) == -3 and proche(der(g, 0), -3), "DS Q6 (EF) : f(0) = f'(0) = −3")

# ---------------- erreurs fréquentes (valeurs citées)
ok(round(math.exp(0.1), 5) == 1.10517 and math.exp(-1) < math.exp(-0.5), "1290 Q2, Q4")
ok(all(proche(der(lambda x: 5 * math.exp(0.4 * x) - math.exp(-x), x), 2 * math.exp(0.4 * x) + math.exp(-x), 1e-5) for x in (-1, 0, 2)), "1291 Q4")
ok(all(proche(der(lambda x: (x + 1) * math.exp(x), x), (x + 2) * math.exp(x), 1e-5) for x in (-1, 0, 2)), "1291 Q5")
ok(all(proche(der(lambda x: math.exp(-2 * x + 1), x), -2 * math.exp(-2 * x + 1), 1e-5) for x in (-1, 0, 2)), "1291 Q3")
ok((2 + 3 - 1) - 2 == 2 and -3 + 4 + 1 - 1 == 1, "1289 Q4-Q5 : exposants 2x + 1 et x (coefficients)")
ok(2 * -4 + 1 == -4 - 3 and 3 * 2 - 6 == 0 and abs(4 * (1 / 3) - (1 / 3 + 1)) < 1e-12, "1293 Q1-Q3")
v = lambda n: 3 * math.exp(2 * n + 1)
ok(v(5) <= 1e6 < v(6) and round(E ** 2, 2) == 7.39 and proche(v(0), 3 * E), "1299 B1-B3 : seuil 6")
ok(round(math.exp(-0.5), 3) == 0.607 and round((1 - math.exp(-5)) / (1 - math.exp(-0.5)), 3) == 2.524, "1299 A1-A4")
ok(1.5 ** 2 == 2.25 and round(1.25 ** 4, 3) == 2.441, "1301 Q2-Q3")
A = lambda t: 5000 * math.exp(-0.2 * t)
ok(round(A(5)) == 1839 and A(3) > 2500 >= A(4) and A(11) >= 500 > A(12) and round(math.exp(-0.2), 3) == 0.819, "4941 : 1 839 Bq, seuils 4 et 12 jours")
ok(proche(der(lambda t: math.exp(0.5 * t), 0), 0.5) and math.exp(0) == 1, "1295 Q2-Q3")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok("e^{ax+b}" not in EXOS and "u(ax + b)" not in EXOS, "exercices : programme 2026 (dérivée de e^{at})")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1294", "1296", "1297", "1298", "1300", "4942"] and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
