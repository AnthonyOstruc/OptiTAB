# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : questions flash, évolutions successives, taux réciproque,
liste des termes, factorielle, absence de limite ; erreurs fréquentes). Les calculs plus anciens restent vérifiés
par verif_suites.py. Les blocs Python du cours sont exécutés."""
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_153.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours : blocs Python exécutés
ns = {}
for b in re.findall(r"```python\n(.*?)```", COURS, re.S):
    exec(textwrap.dedent(b), ns)
ok(ns["liste_termes"](3) == [2, 5, 14, 41] and ns["fact"](5) == 120, "cours : liste_termes et fact")
ok(F(11, 10) * F(9, 10) == F(99, 100) and 1 / F(8, 10) == F(5, 4), "cours : évolutions successives, taux réciproque")
ok([n ** 2 - 6 * n + 5 for n in range(6)] == [5, 0, -3, -4, -3, 0] and all((n + 1) ** 2 - 6 * (n + 1) - n ** 2 + 6 * n == 2 * n - 5 for n in range(30)), "cours : suite non monotone")
ok(F(12, 10) * F(8, 10) == F(96, 100), "cours : vrai/faux 1,2 × 0,8")

# ---------------- questions flash (nouveau-1)
ok(7 + 10 * (-2) == -13 and 3 * 2 ** 4 == 48 and (3 * 2) ** 4 == 1296, "flash Q1-Q2")
ok(sum(range(1, 51)) == 1275 == 50 * 51 // 2 and 1 + 3 + 9 + 27 + 81 == 121 == (3 ** 5 - 1) // 2, "flash Q3-Q4")
ok(F(105, 100) ** 2 == F(11025, 10000) and F(8, 10) * F(125, 100) == 1, "flash Q5-Q6")
ok(all((n + 1) ** 2 - 3 * (n + 1) - (n ** 2 - 3 * n) == 2 * n - 2 for n in range(40)), "flash Q7")
ok({(-1) ** n for n in range(10)} == {1, -1}, "flash Q8")

# ---------------- erreurs fréquentes (valeurs citées)
ok(10 - 3 * 3 == 1 and 2 * 4 ** 3 == 128, "1354")
ok(3 ** 2 - 6 * 3 + 5 == -4 and F(2) * F(8, 10) == F(16, 10), "1351 A1, B1")
ok(round(2 * 0.8 ** 13, 2) == 0.11 and round(2 * 0.8 ** 14, 2) == 0.09 and min(n for n in range(50) if 2 * 0.8 ** n < 0.1) == 14, "1351 C2")
ok(F(1, 2) * F(3, 2) + 1 == F(7, 4), "1424")
ok(min(n for n in range(2000) if 3 * n - 5 > 1000) == 336 and 3 ** 12 == 531441 and 3 ** 13 == 1594323, "1355")
ok(all(F(1, n + 2) - F(1, n + 1) == F(-1, (n + 1) * (n + 2)) for n in range(30)), "1348 Q4")
ok(sum(range(1, 21)) == 210 and sum(5 + 3 * k for k in range(11)) == 220 == 11 * (5 + 35) // 2, "1356 Q1-Q2")
ok(sum(2 ** k for k in range(6)) == 63 and sum(3 * 2 ** k for k in range(6)) == 189, "1356 Q3-Q4")
u, U = F(100), [F(100)]
for _ in range(15):
    u = F(8, 10) * u + 40
    U.append(u)
ok(U[3] == F(1488, 10) and min(n for n, x in enumerate(U) if x >= 190) == 11, "1347")
a = [24000 + 1000 * n for n in range(30)]
b = [24000 * F(104, 100) ** n for n in range(30)]
ok(b[3] < a[3] and b[4] > a[4] and min(n for n in range(30) if b[n] >= 40000) == 14 and min(n for n in range(30) if a[n] >= 40000) == 16, "1362")
ok(3 * 50 + 1 == 151 and max(n for n in range(1000) if 3 * n + 1 <= 2026) == 675 and 30 * 29 // 2 == 435, "4602")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok("=== Type examen" not in EXOS, "plus d’étiquette « Type examen »")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 13 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("## VI. Méthodes et erreurs fréquentes" in COURS and "Taux réciproque" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
