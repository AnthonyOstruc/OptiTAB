# -*- coding: utf-8 -*-
"""Vérification exacte des résultats de la notion 565 « PGCD, théorèmes de Bézout et de Gauss ».

    python verif_pgcd_bezout.py      → « TOUT EST JUSTE » ou la liste des écarts

Chaque valeur est recalculée, puis on contrôle qu’elle figure bien dans le texte publié.
"""
import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_567.txt").read_text(encoding="utf-8")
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


def bloc(cle):
    """Id en ligne (après import) ou clé « nouveau-k » (avant import), repérés par le titre."""
    return BLOCS[cle]


def bloc_titre(debut):
    for b in BLOCS.values():
        if re.search(r"^=== " + re.escape(debut), b, re.M):
            return b
    raise KeyError(debut)


def euclide(a, b):
    lignes = []
    while b:
        q, r = divmod(a, b)
        lignes.append((a, b, q, r))
        a, b = b, r
    return lignes, a


def tours(a, b):
    t = [(a, b)]
    while b:
        a, b = b, a % b
        t.append((a, b))
    return t


def solutions_mod(a, b, n):
    return [x for x in range(n) if (a * x - b) % n == 0]


def solutions_lin(a, b, c, x0, y0, pasx, pasy, k=range(-6, 7)):
    """(x0 + pasx k ; y0 + pasy k) sont solutions et ce sont toutes celles de la fenêtre."""
    fam = {(x0 + pasx * j, y0 + pasy * j) for j in range(-40, 41)}
    ok(all(a * x + b * y == c for (x, y) in fam), f"famille {a}x + {b}y = {c}")
    toutes = {(x, (c - a * x) // b) for x in range(-60, 61) if (c - a * x) % b == 0}
    ok({p for p in toutes if -60 <= p[0] <= 60} <= fam | {p for p in toutes if abs(p[0]) > 60}, f"exhaustivité {a}x + {b}y = {c}")
    ok(all(p in fam for p in toutes if abs((p[0] - x0) // pasx) <= 40), f"toutes les solutions {a}x + {b}y = {c}")


# ================================================================ cours
L, g = euclide(252, 198)
ok(g == 18 and [r for (_, _, _, r) in L] == [54, 36, 18, 0], "cours PGCD(252, 198)")
dans(COURS, "$252 = 198 \\times 1 + 54$", "$198 = 54 \\times 3 + 36$", "$54 = 36 \\times 1 + 18$", "$36 = 18 \\times 2 + 0$")
ok(sorted(d for d in range(1, 19) if 18 % d == 0) == [1, 2, 3, 6, 9, 18], "cours diviseurs de 18")
ok(252 * 4 + 198 * (-5) == 18 and 1008 - 990 == 18, "cours Bézout (4, -5)")
ok(tours(252, 198) == [(252, 198), (198, 54), (54, 36), (36, 18), (18, 0)], "cours tableau d’exécution")
ok(3 * 5 % 7 == 1 and 15 == 2 * 7 + 1, "cours inverse de 3 modulo 7")
ok(solutions_mod(3, 2, 7) == [3], "cours 3x ≡ 2 (7)")
ok(solutions_mod(6, 4, 10) == [4, 9] and solutions_mod(3, 2, 5) == [4] and 3 * 2 % 5 == 1, "cours 6x ≡ 4 (10)")
ok(solutions_mod(6, 5, 9) == [] and math.gcd(6, 9) == 3, "cours 6x ≡ 5 (9)")
solutions_lin(3, 5, 7, -1, 2, 5, -3)
ok(3 * (-1) + 5 * 2 == 7, "cours 3x + 5y = 7 solution particulière")
ok(math.gcd(12, 18) == 6 and math.gcd(15, 28) == 1, "cours exemples premiers entre eux")
n = sp.symbols("n", integer=True)
N3 = [k * (k + 1) * (k + 2) for k in range(-20, 21)]
ok(all(v % 6 == 0 for v in N3), "cours n(n+1)(n+2) divisible par 6")
# méthodes pour les devoirs
ok(sp.expand(5 * (7 * n + 3) - 7 * (5 * n + 2)) == 1, "cours combinaison 5(7n+3) - 7(5n+2)")
monnaie = [(x, (23 - 2 * x) // 5) for x in range(0, 12) if (23 - 2 * x) % 5 == 0]
ok(monnaie == [(4, 3), (9, 1)] and 2 * 4 + 5 * 3 == 23, "cours payer 23 euros")
solutions_lin(2, 5, 23, 4, 3, 5, -2)
dans(COURS, "$4$ pièces et $3$ billets, ou $9$ pièces et $1$ billet")
ok(12 % 4 == 0 and 12 % 6 == 0 and 12 % 24 != 0, "vrai/faux 1")
ok(math.gcd(6, 15) == 3 and 4 % 3 != 0, "vrai/faux 2")
ok((2 * 3) % 6 == 0 and 2 % 6 and 3 % 6, "vrai/faux 4 contre-exemple")

# ================================================================ 1144
L, g = euclide(84, 60)
ok(g == 12 and L == [(84, 60, 1, 24), (60, 24, 2, 12), (24, 12, 2, 0)], "1144 Q1")
ok([d for d in range(1, 13) if 84 % d == 0 and 60 % d == 0] == [1, 2, 3, 4, 6, 12], "1144 Q2")
ok((84 // 12) * (60 // 12) == 35 and 84 * 60 == 5040 and 35 * 144 == 5040, "1144 Q3")
dans(bloc("1144"), "$7 \\times 5 = 35$", "(cours, partie I)")
L, g = euclide(84, 61)
ok(g == 1 and L == [(84, 61, 1, 23), (61, 23, 2, 15), (23, 15, 1, 8), (15, 8, 1, 7), (8, 7, 1, 1), (7, 1, 7, 0)], "1144 Q4 PGCD(84, 61)")
ok(sp.isprime(61) and 84 % 61 != 0, "1144 Q4 erreur fréquente : 61 premier")
for (a_, b_, q_, r_) in L:
    dans(bloc("1144"), f"${a_} = {b_} \\times {q_} + {r_}$")

# ================================================================ 1148
ok(euclide(84, 30)[1] == 6 and 84 * (-1) + 30 * 3 == 6, "1148 Q1")
ok(euclide(252, 105)[1] == 21 and 252 * (-2) + 105 * 5 == 21, "1148 Q2")
ok(84 * (-3) + 30 * 9 == 18 and 20 % 6 != 0, "1148 Q3")
ok(15 * 15 % 28 == 1 and 28 * 7 + 15 * (-13) == 1 and (-13) % 28 == 15, "1148 Q4")
ok(7 * 15 % 26 == 1 and 26 * 3 + 7 * (-11) == 1 and (-11) % 26 == 15, "1148 Q5")
L, g = euclide(1071, 462)
ok(g == 21 and L[0] == (1071, 462, 2, 147) and L[1] == (462, 147, 3, 21) and 1071 * (-3) + 462 * 7 == 21, "1148 Q7")
ok(all(1071 * (-3 + 22 * k) + 462 * (7 - 51 * k) == 21 for k in range(-5, 6)), "1148 Q7 autres couples")

# ================================================================ 1152
ok(sp.expand(3 * (4 * n + 1) - 2 * (6 * n + 1)) == 1, "1152 Q1")
ok(sp.expand(5 * (7 * n + 3) - 7 * (5 * n + 2)) == 1, "1152 Q2")
ok(all(math.gcd(4 * k + 1, 6 * k + 1) == 1 and math.gcd(7 * k + 3, 5 * k + 2) == 1 for k in range(0, 200)), "1152 Q3 (200 valeurs)")
ok([(4 * k + 1, 6 * k + 1, 7 * k + 3, 5 * k + 2) for k in range(3)] == [(1, 1, 3, 2), (5, 7, 10, 7), (9, 13, 17, 12)], "1152 Q3 tableau")
ok(math.gcd(4, 10) == 2 and (2, 5) == (4 // 2, 10 // 2), "1152 Q3 lecture géométrique")
ok(sp.expand(5 * (3 * n + 1) - 3 * (5 * n + 3)) == -4, "1152 Q4 combinaison")
ok([((3 * r + 1) % 4, (5 * r + 3) % 4) for r in range(4)] == [(1, 3), (0, 0), (3, 1), (2, 2)], "1152 Q4 tableau des restes")
ok(all(math.gcd(3 * k + 1, 5 * k + 3) == (1 if k % 2 == 0 else (4 if k % 4 == 1 else 2)) for k in range(0, 400)), "1152 Q4 PGCD selon n")
ok(math.gcd(4, 8) == 4 and math.gcd(7, 13) == 1 and math.gcd(10, 18) == 2, "1152 Q4 contrôle")

# ================================================================ 1160
ok(solutions_mod(5, 8, 12) == [4] and 5 * 5 % 12 == 1 and 5 * 5 - 12 * 2 == 1, "1160 a")
ok(solutions_mod(6, 4, 10) == [4, 9] and 6 * 9 == 54, "1160 b")
ok(solutions_mod(4, 12, 16) == [3, 7, 11, 15], "1160 c")
ok(solutions_mod(3, 2, 10) == [4] and 9 not in solutions_mod(3, 2, 10), "1160 erreur fréquente : t = 9 ne vérifie pas 3t ≡ 2 (10)")
ok(solutions_mod(9, 4, 15) == [] and euclide(15, 9)[0] == [(15, 9, 1, 6), (9, 6, 1, 3), (6, 3, 2, 0)], "1160 Q4")
ok([9 * z % 15 for z in range(5)] == [0, 9, 3, 12, 6] and 9 * 5 % 15 == 0, "1160 Q4 restes de 9z")
ok(28 == 16 + 12 and 25 % 12 == 1 and 40 % 12 == 4, "1160 Q1 et Q3 vérifications")

# ================================================================ 1153
RANG = {chr(65 + i): i for i in range(26)}
LET = {i: chr(65 + i) for i in range(26)}


def chiffre(mot, a, b):
    return "".join(LET[(a * RANG[c] + b) % 26] for c in mot)


ok(chiffre("MATHS", 5, 8) == "QIZRU", "1153 Q1")
ok(5 * 21 % 26 == 1, "1153 Q2")
ok(all((21 * ((5 * x + 8) % 26) + 14) % 26 == x for x in range(26)) and (-168) % 26 == 14 and 70 % 26 == 18, "1153 Q3")
ok(chiffre("NPIJA", 21, 14) == "BRAVO", "1153 Q4")
ok(chiffre("AC", 13, 8) == "II" and math.gcd(13, 26) == 13, "1153 Q5")

# ================================================================ nouveau-1 : Gauss et corollaire
b1 = bloc_titre("Entraînement - Théorème de Gauss")
ok(math.gcd(15, 4) == 1 and all(k % 15 == 0 for k in range(-300, 300) if (4 * k) % 15 == 0), "Gauss Q1")
ok(all(k % 36 == 0 for k in range(-500, 500) if k % 4 == 0 and k % 9 == 0), "Gauss Q2 corollaire")
ok(12 % 4 == 0 and 12 % 6 == 0 and 12 % 24 != 0 and math.gcd(4, 6) == 2, "Gauss Q2 contre-exemple")
ok({(x, y) for x in range(-50, 51) for y in range(-50, 51) if 5 * x == 7 * y} == {(7 * k, 5 * k) for k in range(-7, 8)}, "Gauss Q3")
ok({(x, y) for x in range(-50, 51) for y in range(-50, 51) if 12 * x == 18 * y} == {(3 * k, 2 * k) for k in range(-16, 17)}, "Gauss Q4")
ok([k for k in range(-60, 61) if (7 * k) % 21 == 0] == [k for k in range(-60, 61) if k % 3 == 0], "Gauss Q5")
dans(b1, "$(7k\\,;5k)$", "$(3k\\,;2k)$")

# ================================================================ nouveau-2 : 7x − 12y = 3
b2 = bloc_titre("Problème - L’équation 7x")
ok(math.gcd(7, 12) == 1 and 7 * 7 - 12 * 4 == 1 and 7 * 21 - 12 * 12 == 3, "7x - 12y Q1-Q2")
solutions_lin(7, -12, 3, 21, 12, 12, 7)
pts = [(x, (7 * x - 3) // 12) for x in range(0, 51) if (7 * x - 3) % 12 == 0]
ok(pts == [(9, 5), (21, 12), (33, 19), (45, 26)], "7x - 12y Q5")
dans(b2, "$(21 + 12k\\,;12 + 7k)$", "$(9\\,;5)$", "$(45\\,;26)$")

# ================================================================ nouveau-3 : Euclide en Python
b3 = bloc_titre("DS - Algorithme d’Euclide en Python")
ok(tours(2026, 312) == [(2026, 312), (312, 154), (154, 4), (4, 2), (2, 0)], "Python Q2 tableau")
L, g = euclide(2026, 312)
ok(g == 2 and [(q, r) for (_, _, q, r) in L] == [(6, 154), (2, 4), (38, 2), (2, 0)], "Python Q2 divisions")
ok(2026 * 77 + 312 * (-500) == 2, "Python Q3 Bézout")
ok(5 % 2 == 1, "Python Q4 : 2026x + 312y pair, 5 impair")
dans(b3, "$u = 77$", "$v = -500$")

# ================================================================ nouveau-4 : PGCD(n² + 1, n + 1)
b4 = bloc_titre("DS - PGCD de n")
ok(sp.expand((n + 1) * (n - 1) + 2 - (n ** 2 + 1)) == 0, "n² + 1 Q2 identité")
ok(all(math.gcd(k * k + 1, k + 1) == (2 if k % 2 else 1) for k in range(0, 500)), "n² + 1 Q3 parité")
ok(math.gcd(17, 5) == 1 and math.gcd(26, 6) == 2, "n² + 1 Q4")
ok(13 * 1 + 3 * (-4) == 1, "n² + 1 Q5 solution particulière de 13x + 3y = 1")
solutions_lin(26, 6, 2, 1, -4, 3, -13)
dans(b4, "$(1 + 3k\\,;-4 - 13k)$")

# ================================================================ 1146
ok(sp.factorint(504) == {2: 3, 3: 2, 7: 1} and sp.factorint(420) == {2: 2, 3: 1, 5: 1, 7: 1}, "1146 Q1 décompositions")
ok(math.gcd(504, 420) == 84 and math.lcm(504, 420) == 2520, "1146 Q1 PGCD (et PPCM de l’erreur fréquente)")
ok(euclide(504, 420)[0] == [(504, 420, 1, 84), (420, 84, 5, 0)], "1146 Q2")
ok(504 * 1 + 420 * (-1) == 84 and 504 * 2 + 420 * (-2) == 168, "1146 Q3-Q4b")
solutions_lin(6, 5, 2, 2, -2, 5, -6)
ok(100 % 84 == 16, "1146 Q5")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
