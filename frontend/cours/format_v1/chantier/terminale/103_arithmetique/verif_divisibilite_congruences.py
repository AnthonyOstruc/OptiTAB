# -*- coding: utf-8 -*-
"""Vérification exacte des résultats de la notion 103 « Divisibilité, division euclidienne et congruences »
(option maths expertes, recentrée le 26/11 ; l’ancienne vérification est dans sauvegardes/avant_decoupage_20261126/).

    python verif_divisibilite_congruences.py      → « TOUT EST JUSTE » ou la liste des écarts
"""
import contextlib
import io
import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_109.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)}
ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


def dans(txt, *morceaux):
    for m in morceaux:
        ok(m in txt, f"texte absent : {m[:70]}")


def bloc_titre(debut):
    for b in BLOCS.values():
        if re.search(r"^=== " + re.escape(debut), b, re.M):
            return b
    raise KeyError(debut)


def sols_cong(a, b, n):
    return [x for x in range(n) if (a * x - b) % n == 0]


def sols_div(f, g, borne=500):
    return [n for n in range(borne) if g(n) != 0 and f(n) % g(n) == 0]


def execute(code, extra=""):
    sortie = io.StringIO()
    env = {}
    with contextlib.redirect_stdout(sortie):
        exec(code + "\n" + extra, env)
    return sortie.getvalue(), env


n_ = sp.symbols("n", integer=True)

# ================================================================ cours (parties I à III reprises)
ok(42 == (-7) * (-6), "cours 42")
ok(sp.divisors(12) == [1, 2, 3, 4, 6, 12], "cours diviseurs de 12")
ok(sols_div(lambda n: n + 5, lambda n: n + 1) == [0, 1, 3], "cours n + 1 divise n + 5")
ok(sp.divisors(90) == [1, 2, 3, 5, 6, 9, 10, 15, 18, 30, 45, 90], "cours diviseurs de 90")
ok(742 == 16 * 46 + 6 and -17 == 4 * (-5) + 3 and (-17 // 4, -17 % 4) == (-5, 3), "cours divisions euclidiennes")
ok(17 % 5 == 2 and 11 % 7 == 4 and -3 % 7 == 4, "cours congruences")
ok([pow(3, k, 7) for k in range(1, 7)] == [3, 2, 6, 4, 5, 1] and 100 == 6 * 16 + 4 and pow(3, 100, 7) == 4, "cours 3^100 mod 7")
ok([k * k % 4 for k in range(4)] == [0, 1, 0, 1] and 2027 % 4 == 3, "cours carrés modulo 4")
ok(all((a * a + b * b) % 4 != 3 for a in range(40) for b in range(40)), "cours sommes de deux carrés")
ok(7 + 3 + 2 + 6 == 18 and 7326 == 9 * 814 and 1 - 3 + 3 - 1 == 0 and 1331 == 11 * 121, "cours critères 9 et 11")
ok(2 * 1 % 6 == 2 * 4 % 6 and 1 % 6 != 4 % 6, "cours on ne divise pas")
# ajouts du 26/11
ok(sols_cong(4, 3, 7) == [6] and [4 * x % 7 for x in range(7)] == [0, 4, 1, 5, 2, 6, 3] and 24 == 3 * 7 + 3, "cours 4x ≡ 3 (7)")
ok(all((4 ** k - 1) % 3 == 0 for k in range(80)) and all(4 ** (k + 1) - 1 == 4 * (4 ** k - 1) + 3 for k in range(30)), "cours 4^n - 1")
ok([pow(2, k, 10) for k in range(1, 6)] == [2, 4, 8, 6, 2] and 2026 == 4 * 506 + 2 and pow(2, 2026, 10) == 4, "cours unités de 2^2026")
progs = re.findall(r"```python\n(.*?)```", COURS, re.S)
ok(len(progs) == 2, "cours : deux programmes")
out, _ = execute(progs[0])
ok(out.strip() == "-5 3", f"cours programme division euclidienne : {out.strip()}")
_, env = execute(progs[1])
ok(env["reste_puissance"](2, 2026, 10) == 4 and all(env["reste_puissance"](a, k, m) == pow(a, k, m) for a in range(2, 9) for k in range(0, 40) for m in range(2, 15)), "cours programme reste_puissance")
dans(COURS, "`reste_puissance(2, 2026, 10)` renvoie `4`")
ok(all(k * k + 1 == (k - 2) * (k + 2) + 5 for k in range(-20, 20)) and sols_div(lambda k: k * k + 1, lambda k: k - 2) == [1, 3, 7], "cours n - 2 divise n² + 1")
ok(all((x * x) % 4 in (0, 1) for x in range(100)), "cours x² = 4y + 3 impossible")
ok((-7 - 3) % 5 == 0, "cours vrai ou faux")

# ================================================================ 1143, 1145
ok(84 == 60 * 1 + 24 and sp.divisors(84) == [1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84] and sp.divisors(60) == [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60], "1143")
ok(84 == 60 * 2 - 36, "1143 erreur fréquente")
ok(17 - 2 == 15 and 23 == 5 * 4 + 3 and (7 + 9) % 5 == 1 and 63 == 5 * 12 + 3 and 7 * 9 % 5 == 3 and 2 * 4 == 8 and 8 % 5 == 3, "1145")

# ================================================================ 1156
b = BLOCS["1156"]
ok([x % 6 for x in (18, 47, 89, 124, 203)] == [0, 5, 5, 4, 5] and 47 == 6 * 7 + 5, "1156 Q1")
ok([x % 9 for x in (27, 64, 91, 145)] == [0, 1, 1, 1] and [sum(map(int, str(x))) % 9 for x in (27, 64, 91, 145)] == [0, 1, 1, 1], "1156 Q2")
alt = lambda x: sum(int(c) * (-1) ** i for i, c in enumerate(reversed(str(x))))
ok([x % 11 for x in (33, 78, 156, 234)] == [0, 1, 2, 3] and [alt(x) for x in (33, 78, 156, 234)] == [0, 1, 2, 3] and 156 == 11 * 15 - 9, "1156 Q3")
ok([3 * k * k + 2 * k + 1 for k in range(6)] == [1, 6, 17, 34, 57, 86] and [(3 * k * k + 2 * k + 1) % 6 for k in range(6)] == [1, 0, 5, 4, 3, 2], "1156 Q4")
ok([4 * k - 3 for k in range(8)] == [-3, 1, 5, 9, 13, 17, 21, 25] and [(4 * k - 3) % 8 for k in range(8)] == [5, 1] * 4, "1156 Q5")
ok([k ** 3 - k + 2 for k in range(5)] == [2, 2, 8, 26, 62] and [(k ** 3 - k + 2) % 5 for k in range(5)] == [2, 2, 3, 1, 2], "1156 Q6")
ok(all((k ** 3 - k + 2) % 5 != 0 for k in range(-500, 500)), "1156 Q6 pour tout entier")

# ================================================================ 1147
ok(pow(2, 100, 7) == 2 and 100 == 3 * 33 + 1, "1147 Q1")
ok(sols_cong(5, 3, 11) == [5] and [5 * x % 11 for x in range(11)] == [0, 5, 10, 4, 9, 3, 8, 2, 7, 1, 6], "1147 Q2")
ok(sols_cong(6, 9, 15) == [4, 9, 14] and sols_cong(2, 3, 5) == [4] and [2 * x % 5 for x in range(5)] == [0, 2, 4, 1, 3] and 54 == 3 * 15 + 9, "1147 Q3")
ok(len(sols_cong(2, 3, 15)) == 1, "1147 Q3 erreur fréquente")
ok(all((k ** 3 - k) % 6 == 0 for k in range(-200, 200)), "1147 Q4")
dans(BLOCS["1147"], "## Question 1 :", "[IMAGE_1]")

# ================================================================ 1158
ok(pow(15, 20, 13) == 9 and pow(8, 15, 13) == 5 and pow(25, 18, 13) == 1, "1158 Q1")
ok(2025 == 4 * 506 + 1 and pow(7, 2025, 10) == 7, "1158 Q2")
ok(pow(3, 1234, 8) == 1 and 1234 == 2 * 617, "1158 Q3")
ok(2026 == 4 * 506 + 2 and pow(2, 2026, 5) == 4 and pow(3, 2026, 5) == 4 and (pow(2, 2026, 5) + pow(3, 2026, 5)) % 5 == 3, "1158 Q4")

# ================================================================ 1159
ok(all((4 ** (2 * k + 1) + 3 ** (k + 2)) % 13 == 0 for k in range(60)) and 16 % 13 == 3, "1159 Q1-Q2")
ok(all(4 ** (2 * k + 3) + 3 ** (k + 3) == 13 * 4 ** (2 * k + 1) + 3 * (4 ** (2 * k + 1) + 3 ** (k + 2)) for k in range(20)), "1159 hérédité")
ok(all((2 ** (4 * k + 3) + 5 * 3 ** k) % 13 == 0 for k in range(60)), "1159 Q3")
ok(27 == 2 * 13 + 1 and [pow(4, 2 * k + 1, 13) for k in range(6)] == [4, 12, 10] * 2 and 64 == 4 * 13 + 12 and 36 == 2 * 13 + 10, "1159 Q4")

# ================================================================ 1151
ok(all((3 ** (2 * k) + 4 * 3 ** k - 5) % 8 == 0 for k in range(1, 60)), "1151 Q1")
ok(3 ** 8 + 4 * 3 ** 4 - 5 == 6880 == 8 * 860 and 3 ** 10 + 4 * 3 ** 5 - 5 == 60016 == 8 * 7502, "1151 Q2")
ok(all(pow(3, k, 8) == (1 if k % 2 == 0 else 3) for k in range(60)) and 12 % 8 == 4, "1151 Q3")
ok(sp.expand((3 ** n_ - 1) * (3 ** n_ + 5) - (3 ** (2 * n_) + 4 * 3 ** n_ - 5)) == 0, "1151 Q4 factorisation")
ok(all((3 ** (2 * k) + 4 * 3 ** k - 5) % 16 == 0 for k in range(1, 60)) and (3 ** 2 + 12 - 5) % 32 != 0, "1151 Q4 : 16 et pas 32")

# ================================================================ 1157
ok([4 * r ** 3 + 2 * r for r in range(6)] == [0, 6, 36, 114, 264, 510] and all(v % 6 == 0 for v in (0, 6, 36, 114, 264, 510)), "1157 Q1")
ok([r ** 4 for r in range(1, 5)] == [1, 16, 81, 256] and all(pow(k, 4, 5) == 1 for k in range(200) if k % 5), "1157 Q2")
ok(all(k ** 5 - k == (k - 1) * k * (k + 1) * (k * k + 1) for k in range(-50, 50)) and all((k ** 5 - k) % 10 == 0 for k in range(500)), "1157 Q3")
ok(all(pow(k, 5, 10) == k % 10 for k in range(1000)), "1157 Q3 chiffre des unités")
ok(10 % 3 == 1 and all(((k ** 5 - k) // 10) % 3 == 0 for k in range(500)) and 2 ** 5 - 2 == 30 and 3 ** 5 - 3 == 240 == 30 * 8, "1157 Q4")

# ================================================================ 1150
ok(sols_div(lambda k: k * k + 5, lambda k: k - 4) == [1, 3, 5, 7, 11, 25], "1150 Q1")
ok([d + 4 for d in (-21, -7, -3, -1, 1, 3, 7, 21)] == [-17, -3, 1, 3, 5, 7, 11, 25], "1150 schéma")
ok(sols_div(lambda k: k * k - 7, lambda k: k - 4) == [1, 3, 5, 7, 13], "1150 Q2")
ok(sols_div(lambda k: k * k + 2, lambda k: k + 3) == [8], "1150 Q3")
ok(sols_div(lambda k: k * k + 3 * k - 10, lambda k: k - 5) == [0, 2, 3, 4, 6, 7, 8, 10, 11, 15, 20, 35], "1150 Q4")
ok(all((k - 5) * (k + 8) == k * k + 3 * k - 40 for k in range(-20, 20)), "1150 Q4 erreur fréquente")

# ================================================================ 1161
ok([pow(3, k, 10) for k in range(1, 7)] == [3, 9, 7, 1, 3, 9] and 87 == 4 * 21 + 3 and pow(3, 87, 10) == 7, "1161 Q1-Q3")
ok([pow(7, r, 11) for r in range(11)] == [1, 7, 5, 2, 3, 10, 4, 6, 9, 8, 1], "1161 Q4")
ok(456 == 10 * 45 + 6 and pow(7, 456, 11) == 4 and 456 == 11 * 41 + 5 and pow(7, 5, 11) == 10, "1161 Q5")

# ================================================================ DS
b = bloc_titre("DS - Congruences")
ok([pow(7, k, 10) for k in range(1, 5)] == [7, 9, 3, 1] and 2026 == 4 * 506 + 2 and pow(7, 2026, 10) == 9, "DS Q1")
progs = re.findall(r"```python\n(.*?)```", b, re.S)
ok(len(progs) == 1 and all(len(l) <= 36 for l in progs[0].splitlines()), "DS programme")
_, env = execute(progs[0])
ok(env["periode"](7, 10) == 4 and env["periode"](3, 13) == 3, "DS Q2")
ok(all(pow(2, k, 10) != 1 for k in range(1, 200)), "DS Q2 : periode(2, 10) ne s’arrête pas")
ok([x * x % 8 for x in range(8)] == [0, 1, 4, 1, 0, 1, 4, 1], "DS Q3")
ok({(a + b_ + c) % 8 for a in (0, 1, 4) for b_ in (0, 1, 4) for c in (0, 1, 4)} == {0, 1, 2, 3, 4, 5, 6}, "DS Q4")
ok(2023 == 8 * 252 + 7 and not any(x * x + y * y + z * z == 2023 for x in range(45) for y in range(x, 45) for z in range(y, 45)), "DS Q4 2023")


def critere(N):
    return N // 10 - 2 * (N % 10)


ok(all((N % 7 == 0) == (critere(N) % 7 == 0) for N in range(0, 20000)), "DS Q5")
ok(critere(2023) == 196 and critere(196) == 7 and 2023 == 7 * 289, "DS Q6 2023")
ok(critere(2026) == 190 and critere(190) == 19 and 2026 == 7 * 289 + 3 and (202 + 6) % 7 != 0, "DS Q6 2026")
ok(all((3 ** (2 * k + 1) + 2 ** (k + 2)) % 7 == 0 for k in range(80)), "DS Q7")
ok(all(3 ** (2 * k + 3) + 2 ** (k + 3) == 7 * 3 ** (2 * k + 1) + 2 * (3 ** (2 * k + 1) + 2 ** (k + 2)) for k in range(30)), "DS Q7 hérédité")

# ================================================================ figures nouvelles
ok(all(pow(k, 5, 10) == k for k in range(10)), "figure unités de n^5")
ok(pow(2, 6, 13) == 12 and pow(2, 12, 13) == 1 and 64 == 13 * 5 - 1, "1158 Q1 sans Fermat")
for eid, b_ in BLOCS.items():
    for mot in ("d’après Fermat", "le petit théorème de Fermat donne", "Bézout", "inverse de", "théorème de Gauss donne"):
        ok(mot not in b_, f"{eid} : notion d’un chapitre suivant utilisée ({mot})")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
