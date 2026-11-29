# -*- coding: utf-8 -*-
"""Vérification exacte des résultats de la notion 566 « Nombres premiers et petit théorème de Fermat ».

    python verif_premiers_fermat.py      → « TOUT EST JUSTE » ou la liste des écarts

Chaque valeur est recalculée, les programmes Python du cours et des exercices sont exécutés,
puis on contrôle que les valeurs figurent bien dans le texte publié.
"""
import contextlib
import io
import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_568.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = [b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)]
ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


def dans(txt, *morceaux):
    for m in morceaux:
        ok(m in txt, f"texte absent : {m[:70]}")


def bloc(debut):
    for b in BLOCS:
        if re.search(r"^=== " + re.escape(debut), b, re.M):
            return b
    raise KeyError(debut)


def code_python(txt):
    return re.findall(r"```python\n(.*?)```", txt, re.S)


def execute(code, extra=""):
    sortie = io.StringIO()
    env = {}
    with contextlib.redirect_stdout(sortie):
        exec(code + "\n" + extra, env)
    return sortie.getvalue(), env


premier = sp.isprime
n = sp.symbols("n", integer=True)

# ================================================================ cours
ok(premier(211) and [211 % p for p in (2, 3, 5, 7, 11, 13)] == [1, 1, 1, 1, 2, 3], "cours 211")
ok(2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and premier(59) and premier(509), "cours 30 031")
ok(sp.factorint(360) == {2: 3, 3: 2, 5: 1} and sp.divisor_count(360) == 24, "cours 360")
ok(sp.factorint(84) == {2: 2, 3: 1, 7: 1} and math.gcd(360, 84) == 12 and math.lcm(360, 84) == 2520 and 12 * 2520 == 360 * 84 == 30240, "cours PGCD/PPCM 360, 84")
progs = code_python(COURS)
ok(len(progs) == 2, f"cours : {len(progs)} programmes")
_, env = execute(progs[0])
ok(env["crible"](100) == list(sp.primerange(2, 101)) and len(env["crible"](100)) == 25, "cours programme crible")
_, env = execute(progs[1])
ok(env["facteurs"](360) == [2, 2, 2, 3, 3, 5] and all(math.prod(env["facteurs"](k)) == k for k in range(2, 3000)), "cours programme facteurs")
ok(pow(2, 12, 13) == 1 and 100 == 12 * 8 + 4 and pow(2, 100, 13) == 3 == 16 % 13, "cours 2^100 mod 13")
ok(pow(2, 340, 341) == 1 and 341 == 11 * 31, "cours 341")
ok(all(pow(a, p, p) == a % p for p in sp.primerange(2, 60) for a in range(-30, 31)), "cours Fermat a^p ≡ a")
ok(2025 == 6 * 337 + 3 and pow(5, 2025, 7) == 6 and 125 == 7 * 17 + 6, "cours 5^2025 mod 7")
ok(pow(2, 3, 7) == 1, "cours période de 2 modulo 7")
ok(all((k ** 3 - k) % 6 == 0 for k in range(-300, 300)), "cours n^3 - n")
ok(pow(2, 90, 91) == 64 and 91 == 7 * 13, "cours test de Fermat 91")
dans(COURS, "`pow(2, 90, 91)` renvoie `64`")
# RSA n = 33
ok(3 * 11 == 33 and 2 * 10 == 20 and math.gcd(3, 20) == 1 and 3 * 7 % 20 == 1 and pow(3, -1, 20) == 7, "cours RSA clés")
ok(pow(4, 3, 33) == 31 and 64 == 33 + 31 and pow(31, 7, 33) == 4 and (-2) ** 7 == -128 and -128 + 4 * 33 == 4, "cours RSA chiffrement")
ok(all(pow(pow(m_, 3, 33), 7, 33) == m_ for m_ in range(33)), "cours RSA : tous les messages se déchiffrent")
dans(COURS, "`pow(4, 3, 33)` renvoie `31`", "`pow(31, 7, 33)` renvoie `4`")
# méthodes, vrai ou faux
ok(144 == 2 ** 4 * 3 ** 2 == 12 ** 2 and 72 == 2 ** 3 * 3 ** 2 and math.isqrt(72) ** 2 != 72, "cours carrés")
ok(4 ** 2 + 4 + 1 == 21 == 3 * 7 and 91 == 7 * 13, "cours vrai ou faux")
ok(all(pow(2, p - 1, p) == 1 for p in sp.primerange(3, 500)), "cours vrai ou faux 6")

# ================================================================ nouveau-1 : reconnaître un nombre premier
b1 = bloc("Découverte - Reconnaître un nombre premier")
ok(list(sp.primerange(2, 30)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], "N1 Q1")
ok([k for k in range(9, 31, 3) if k % 2] == [9, 15, 21, 27], "N1 Q1 multiples de 3")
ok(14 ** 2 == 196 and 15 ** 2 == 225 and premier(223), "N1 Q2")
for p in (2, 3, 5, 7, 11, 13):
    q, r = divmod(223, p)
    dans(b1, f"$223 = {p} \\times {q} + {r}$")
ok(221 == 13 * 17 and 221 % 7 == 4 and 221 % 11 == 1 and 1001 == 7 * 143 == 7 * 11 * 13, "N1 Q3")
ok(premier(257) and [257 % p for p in (3, 5, 7, 11, 13)] == [2, 2, 5, 4, 10] and 16 ** 2 == 256, "N1 Q4")
ok(all(not premier(k * k - 1) for k in range(3, 400)) and premier(3), "N1 Q5")

# ================================================================ nouveau-2 : 540
b2 = bloc("Découverte - Décomposition en facteurs premiers")
ok(sp.factorint(540) == {2: 2, 3: 3, 5: 1} and sp.divisor_count(540) == 24, "N2 Q1-Q2")
ok([d for d in sp.divisors(540) if d < 20] == [1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 18], "N2 Q3")
k_min = next(k for k in range(1, 1000) if math.isqrt(540 * k) ** 2 == 540 * k)
ok(k_min == 15 and 540 * 15 == 8100 == 90 ** 2, "N2 Q4")
ok(math.gcd(540, 252) == 36 and math.lcm(540, 252) == 3780 and 36 * 3780 == 136080 == 540 * 252 and 252 % 108 != 0, "N2 Q5")
ok(sp.factorint(252) == {2: 2, 3: 2, 7: 1}, "N2 Q5 décomposition de 252")

# ================================================================ nouveau-3 : restes de puissances
b3 = bloc("Entraînement - Petit théorème de Fermat")
ok(1024 == 11 * 93 + 1 and pow(2, 10, 11) == 1, "N3 Q1")
ok(2026 == 10 * 202 + 6 and pow(2, 2026, 11) == 9 and 64 == 11 * 5 + 9, "N3 Q2")
ok(27 == 2 * 13 + 1 and 2026 == 3 * 675 + 1 == 12 * 168 + 10 and pow(3, 2026, 13) == 3 and pow(3, 10, 13) == 3, "N3 Q3")
ok(all((k ** 13 - k) % 13 == 0 for k in range(-200, 200)), "N3 Q4")
ok(70 == 12 * 5 + 10 == 3 * 23 + 1 and pow(2, 70, 13) == 10 and 1024 == 13 * 78 + 10 and pow(3, 70, 13) == 3, "N3 Q5")
ok((2 ** 70 + 3 ** 70) % 13 == 0, "N3 Q5 somme")
ok([pow(2, k, 11) for k in range(10)] == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6], "N3 figure : cycle de 2 modulo 11")

# ================================================================ nouveau-4 : premiers 4k + 3
b4 = bloc("Entraînement - Une infinité de nombres premiers")
ok(all(p % 4 in (1, 3) for p in sp.primerange(3, 5000)), "N4 Q1")
ok(all((a * b_) % 4 == 1 for a in range(1, 200, 4) for b_ in range(1, 200, 4)) and 9 % 4 == 1, "N4 Q2")
ok(all(any(p % 4 == 3 for p in sp.factorint(k)) for k in range(3, 20000, 4)), "N4 Q3 (jusqu’à 20 000)")
ok(15 % 4 == 3 and not premier(15), "N4 Q3 erreur fréquente")
ok(4 * 3 * 7 * 11 - 1 == 923 == 13 * 71 and premier(71) and 923 % 7 == 6 and 923 % 11 == 10 and 7 * 131 == 917 and 11 * 83 == 913, "N4 Q5")
ok(71 == 4 * 17 + 3 and 13 == 4 * 3 + 1, "N4 Q5 lecture")

# ================================================================ nouveau-5 : factoriser
b5 = bloc("Entraînement - Factoriser pour conclure")
ok({(x, y) for x in range(0, 50) for y in range(0, 50) if x * x - y * y == 15} == {(8, 7), (4, 1)}, "N5 Q1")
ok(sp.expand((n ** 2 + 2 * n + 2) * (n ** 2 - 2 * n + 2) - (n ** 4 + 4)) == 0, "N5 Q2 identité")
ok([k for k in range(0, 300) if premier(k ** 4 + 4)] == [1], "N5 Q2 seul n = 1")
P = [k * k + k + 41 for k in range(41)]
ok(P[:3] == [41, 43, 47] and all(premier(v) for v in P[:40]) and P[40] == 1681 == 41 ** 2, "N5 Q3")
ok(36 % 4 == 0 and 6 % 4 != 0, "N5 Q4 contre-exemple")
ok(all(a % p == 0 for p in sp.primerange(2, 50) for a in range(1, 300) if (a * a) % p == 0), "N5 Q4")

# ================================================================ nouveau-6 : 42 divise n^7 - n
b6 = bloc("Problème - Pour tout entier n, 42 divise")
ok(sp.factorint(42) == {2: 1, 3: 1, 7: 1}, "N6 Q1")
ok(all((k ** 7 - k) % 42 == 0 for k in range(-300, 300)), "N6 Q2-Q4")
ok(2 ** 7 - 2 == 126 and sp.factorint(126) == {2: 1, 3: 2, 7: 1} and 3 ** 7 - 3 == 2184 and sp.factorint(2184) == {2: 3, 3: 1, 7: 1, 13: 1}, "N6 Q5 valeurs")
ok(math.gcd(126, 2184) == 42 and 126 % 63 == 0 and 2184 % 63 != 0, "N6 Q5 PGCD")
g = 0
for k in range(2, 60):
    g = math.gcd(g, k ** 7 - k)
ok(g == 42, "N6 Q5 : 42 est le meilleur diviseur")
ok(126 == 5 * 25 + 1 and 8 % 5 == 3, "N6 Q6")

# ================================================================ nouveau-7 : Mersenne
b7 = bloc("DS - Nombres de Mersenne")
M = {k: 2 ** k - 1 for k in range(2, 21)}
ok([M[k] for k in range(2, 8)] == [3, 7, 15, 31, 63, 127] and [k for k in range(2, 8) if premier(M[k])] == [2, 3, 5, 7], "N7 Q1")
ok(127 == 7 * 18 + 1 == 11 * 11 + 6 and 15 == 3 * 5 and 63 == 7 * 9, "N7 Q1 justifications")
ok(all((2 ** (a * b_) - 1) % (2 ** a - 1) == 0 for a in range(2, 12) for b_ in range(2, 12)), "N7 Q2")
ok(M[11] == 2047 == 23 * 89 and premier(23) and premier(89), "N7 Q3")
ordre = {p: next(k for k in range(1, p) if pow(2, k, p) == 1) for p in (23, 89)}
ok(ordre == {23: 11, 89: 11} and all((p - 1) % 22 == 0 for p in (23, 89)), "N7 Q4")
ok(23 == 22 * 1 + 1 and 89 == 22 * 4 + 1 and [22 * j + 1 for j in range(1, 3)] == [23, 45] and not premier(45) and math.isqrt(2047) == 45, "N7 Q4 intérêt")
progs = code_python(b7)
ok(len(progs) == 2, "N7 : deux programmes")
out, _ = execute(progs[0] + "\n" + progs[1])
ok(out.strip() == "[2, 3, 5, 7, 13, 17, 19]", f"N7 Q5 sortie {out.strip()}")
ok([k for k in range(2, 21) if premier(M[k])] == [2, 3, 5, 7, 13, 17, 19], "N7 Q5 contrôle")
dans(b7, "[2, 3, 5, 7, 13, 17, 19]")
ok(all(len(l) <= 36 for p_ in progs for l in p_.splitlines()), "N7 programmes : lignes courtes")

# ================================================================ 1149
b8 = bloc("Entraînement - Primalité et décomposition")
ok(premier(97) and 97 == 7 * 13 + 6, "1149 Q1")
ok(sp.factorint(2023) == {7: 1, 17: 2} and 2023 == 7 * 289, "1149 Q2")
ok(sp.divisors(2023) == [1, 7, 17, 119, 289, 2023], "1149 Q3")
ok(44 ** 2 == 1936 and 45 ** 2 == 2025 and math.isqrt(2023) == 44, "1149 Q5")

# ================================================================ 1154 : RSA 391
b9 = bloc("Problème - Principe du chiffrement RSA")
ok(premier(17) and premier(23) and 17 * 23 == 391 and 16 * 22 == 352 and math.gcd(16, 22) == 2, "1154 Q1-Q2")
ok(math.gcd(3, 352) == 1 and 352 == 3 * 117 + 1 and -117 + 352 == 235 and 3 * 235 == 705 == 2 * 352 + 1, "1154 Q3-Q4")
ok(10000 == 391 * 25 + 225 and 22500 == 391 * 57 + 213 and pow(100, 3, 391) == 213, "1154 Q5")
ok(pow(213, 235, 391) == 100 and 704 == 16 * 44 == 22 * 32 and pow(100, 705, 17) == 100 % 17 and pow(100, 705, 23) == 100 % 23, "1154 Q7")
ok(pow(100, 16, 17) == 1 and pow(100, 22, 23) == 1, "1154 Q7 Fermat")
dans(b9, "`pow(213, 235, 391)` renvoie `100`", "## Question 7 : Le déchiffrement")
ok("Pour aller plus loin : le déchiffrement" not in b9, "1154 : ancienne remarque retirée")

# ================================================================ 1155 : DS de synthèse
b10 = bloc("DS - Synthèse d’arithmétique")
ok(len(re.findall(r"^## Question \d+ :", b10, re.M)) == 12 and "**A1.**" not in b10 and "Type examen" not in EXOS, "1155 numérotation")
ok(all((k * (k + 1) * (k + 2)) % 6 == 0 for k in range(0, 500)), "1155 Q1")
ok(math.gcd(252, 180) == 36 and 252 * (-2) + 180 * 3 == 36, "1155 Q2-Q3")
ok(2024 == 6 * 337 + 2 and pow(3, 2024, 7) == 2, "1155 Q4")
ok(5 * 8 % 13 == 1 and [x for x in range(13) if (5 * x - 7) % 13 == 0] == [4], "1155 Q5")
ok([x for x in range(30) if (12 * x - 18) % 30 == 0] == [4, 9, 14, 19, 24, 29], "1155 Q6")
ok(sp.factorint(2024) == {2: 3, 11: 1, 23: 1} and sp.divisor_count(2024) == 16, "1155 Q7-Q8")
ok(all((p * p - 1) % 24 == 0 for p in sp.primerange(5, 3000)) and (2 * 2 - 1) % 24 and (3 * 3 - 1) % 24, "1155 Q9")
ok(all((7 ** (2 * k) + 2 * 7 ** k - 3) % 6 == 0 for k in range(0, 60)), "1155 Q10")
ok(all(8 * (2 + 15 * k) + 15 * (-1 - 8 * k) == 1 for k in range(-20, 21)) and {(x, y) for x in range(-60, 61) for y in range(-60, 61) if 8 * x + 15 * y == 1} == {(2 + 15 * k, -1 - 8 * k) for k in range(-4, 4)}, "1155 Q11")
ok([x for x in range(105) if x % 3 == 1 and x % 5 == 2 and x % 7 == 4] == [67], "1155 Q12")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
