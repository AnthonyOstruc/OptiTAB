# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : conditions composées and / or / not, listes et filtres ;
QCM, DS ; erreurs fréquentes). Les programmes eux-mêmes sont exécutés par verif_variables_instructions.py."""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_221.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours
x = 7
ok((x >= 0 and x <= 10, x < 0 or x > 10) == (True, False), "cours : intervalle")
ok(all((not (n >= 10)) == (n < 10) for n in range(-20, 21)), "cours : not (n >= 10) équivaut à n < 10")
ok(all((not (0 <= v <= 10)) == (v < 0 or v > 10) for v in range(-20, 21)), "cours : négation de ET")
ok(all((0 < v < 10) == (v > 0 and v < 10) for v in range(-20, 21)), "cours vrai/faux : 0 < x < 10")
notes5 = [12, 7, 15, 9, 18]
opt = [True, False, True, True, False]
ok(sum(1 for n in notes5 if 10 <= n < 15) == 1 and [n for n in notes5 if n >= 10] == [12, 15, 18] and max(notes5) == 18, "cours : filtres")
croise = [[sum(1 for n, o in zip(notes5, opt) if (n >= 10) == a and o == b) for b in (True, False)] for a in (True, False)]
ok(croise == [[2, 1], [1, 1]], "cours : tableau croisé")
ok(7 / 2 == 3.5 and 7 // 2 == 3 and list(range(1, 5)) == [1, 2, 3, 4], "cours vrai/faux")
ok((1 == 1 or 2) is True and (5 == 1 or 2) == 2, "cours : x == 1 or 2 est toujours « vrai »")

# ---------------- QCM
b1 = bloc("7207")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("bbabbab"), "QCM : réponses b b a b b a b")
x = 4
x = x * 3 - 2
ok(x == 10 and 4 * (3 - 2) == 4, "QCM Q1")
ok(type(7 / 2) is float and type(7 // 2) is int, "QCM Q2")
ok((17 // 5, 17 % 5) == (3, 2), "QCM Q3")
ok(list(range(2, 7)) == [2, 3, 4, 5, 6], "QCM Q4")
a, b = 5, 12
ok((a > 3 and b < 10) is False and (a > 3 or b < 10) is True, "QCM Q5-Q6")
n, tours = 1, 0
while n < 50:
    n, tours = n * 2, tours + 1
ok((n, tours) == (64, 6), "QCM Q7")

# ---------------- DS
notes = [12, 7, 15, 9, 18, 11, 6, 14]
ok((notes[0], notes[3], len(notes)) == (12, 9, 8), "DS Q1")
ok(sum(notes) == 92 and sum(notes) / len(notes) == 11.5, "DS Q2")
ok([v for v in notes if v >= 10 and v <= 15] == [12, 15, 11, 14], "DS Q3")
ok([v for v in notes if v < 8 or v > 16] == [7, 18, 6] and [v for v in notes if v < 8 and v > 16] == [], "DS Q4")
ok([v for v in notes if not (v >= 10)] == [7, 9, 6] == [v for v in notes if v < 10], "DS Q5")
ok(next(i for i, v in enumerate(notes) if v >= 15) == 2, "DS Q6")
try:
    i = 0
    vide = [1, 2]
    while vide[i] < 15:
        i += 1
    ok(False, "DS Q6 : IndexError attendue")
except IndexError:
    ok(True, "DS Q6 : IndexError")

# ---------------- erreurs fréquentes (valeurs citées)
ok(3 + 7 == 10 and 10 * 2 == 20, "1969 Q1")
ok(6 ** 2 + 4 ** 2 == 52 and 7 + 13 / 2 == 13.5 and (7 + 13) / 2 == 10.0, "1970")
ok([v for v in (16,) if v >= 16] == [16], "1971 Q2")
ok(sum(range(1, 5)) == 10 and sum(range(2, 8, 2)) == 12, "1972")
xs, x = [], 100
while x > 1:
    x = x // 2
    xs.append(x)
ok(xs == [50, 25, 12, 6, 3, 1], "1973 Q2")
ok(2 ** 19 < 1_000_000 < 2 ** 20, "1973 Q4")
ok(sum(range(10)) == 45 and sum(range(1, 11)) == 55, "3756 Q3")
ok(50 + 3 * 6 == 68 and 8 * 10 == 50 + 3 * 10 and min(n for n in range(100) if 50 + 3 * n < 8 * n) == 11, "3757")
u, vol = 7, [7]
while u != 1:
    u = u // 2 if u % 2 == 0 else 3 * u + 1
    vol.append(u)
ok(len(vol) - 1 == 16 and max(vol) == 52, "5566 Q3")
ok(6 / 2 == 3.0 and type(6 // 2) is int, "5566 Q2")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10, "un « À retenir » par exercice")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
ok("=== Type examen" not in EXOS and "nombres premiers" not in EXOS.lower(), "types harmonisés, nombres premiers retirés")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 4 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("## VII. Conditions composées" in COURS and "## VIII. Listes" in COURS and "## IX. Méthodes et erreurs fréquentes" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
