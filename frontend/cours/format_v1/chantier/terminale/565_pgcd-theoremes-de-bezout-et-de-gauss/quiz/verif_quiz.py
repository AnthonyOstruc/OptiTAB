# -*- coding: utf-8 -*-
"""Vérifications du quiz « PGCD, théorèmes de Bézout et de Gauss » (notion 565).

Arithmétique entière exacte : math.gcd, balayages exhaustifs des restes et des couples, programmes Python
des énoncés exécutés.

    python verif_quiz.py
"""
import io
import re
import sys
from contextlib import redirect_stdout
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def nb(tex):
    return int(re.search(r"-?\d+", tex).group())


def solutions_cong(a, b, n):
    return [x for x in range(n) if (a * x - b) % n == 0]


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — PGCD(84, 60)")
V.cle(Q["a1"], [nb(c) == gcd(84, 60) for c in Q["a1"]["choix"]])

V.titre("a2 — 21 et 40")
V.ok(21 * 21 - 40 * 11 == 1, "21 × 21 - 40 × 11 = 1")
V.vf(Q["a2"], gcd(21, 40) == 1)

V.titre("a3 — Euclide 437, 323")
etapes, d = POINTS["a3"]
V.ok(d == gcd(437, 323) == 19 and [r for *_, r in etapes] == [114, 95, 19, 0] and 437 == 19 * 23 and 323 == 19 * 17, "restes 114, 95, 19, 0")
V.ok(all(f"{a} &= {b} \\times {q} + {r}" in Q["a3"]["explication"] for a, b, q, r in etapes), "divisions du corrigé = calcul")
V.saisies(Q["a3"], d)

V.titre("a4 — Bézout 17, 5")
V.ok(17 == 5 * 3 + 2 and 5 == 2 * 2 + 1 and 1 == 5 - 2 * (17 - 5 * 3) and 17 * (-2) + 5 * 7 == 1, "1 = 17 × (-2) + 5 × 7")

V.titre("a5 — Bézout et Gauss")
V.cle(Q["a5"], [not any(12 * x + 18 * y == 1 for x in range(-50, 51) for y in range(-50, 51)),
                all(gcd(n, 2 * n + 1) == 1 for n in range(-100, 101) if n != 0),
                all(c % 5 == 0 for c in range(-200, 201) if (3 * c) % 5 == 0),
                all(c % 6 == 0 for c in range(-200, 201) if (4 * c) % 6 == 0),
                gcd(8, 15) != 1])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — inverse de 4 modulo 9")
V.cle(Q["b1"], [(4 * nb(c)) % 9 == 1 for c in Q["b1"]["choix"]])

V.titre("b2 — 6 modulo 15")
V.vf(Q["b2"], any((6 * u) % 15 == 1 for u in range(15)))

V.titre("b3 — 7x ≡ 3 (mod 10)")
s = solutions_cong(7, 3, 10)
V.ok(s == [9] and (7 * 3) % 10 == 1, "x ≡ 9 (mod 10), inverse 3")
V.saisies(Q["b3"], s[0])

V.titre("b4 — congruences")
cas = [(2, 1, 5), (4, 6, 10), (6, 3, 9), (4, 2, 8)]
attendu = [("x", 3, 5), ("x", 4, 5), ("x", 2, 3), None]
for (a, b, n), att, d_ in zip(cas, attendu, Q["b4"]["droite"]):
    sol = [x for x in range(-60, 61) if (a * x - b) % n == 0]
    if att is None:
        V.ok(sol == [] and "aucune" in d_, f"{a}x ≡ {b} ({n}) : aucune solution")
    else:
        _, r, m = att
        V.ok(sol == [x for x in range(-60, 61) if (x - r) % m == 0] and f"x \\equiv {r} \\pmod{{{m}}}" in d_, f"{a}x ≡ {b} ({n}) : x ≡ {r} ({m})")

V.titre("b5 — Bézout, Gauss, Python")
code = re.findall(r"```python\n(.*?)\n```", Q["b5"]["enonce"], re.S)[0]
ns = {}
exec(code, ns)
V.ok(all(ns["pgcd"](a, b) == gcd(a, b) for a in range(0, 60) for b in range(1, 60)), "pgcd(a, b) = gcd (balayage)")
V.cle(Q["b5"], [True, gcd(1, 2) == 3, all(n % 36 == 0 for n in range(-1000, 1001) if n % 4 == 0 and n % 9 == 0),
                ns["pgcd"](437, 323) == 19, False])
V.ok(any((4 * u) % 9 == 1 for u in range(9)), "contre-exemple : 4 (non premier) a un inverse modulo 9")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — 6x + 9y = 5")
V.cle(Q["c1"], [not any(6 * x + 9 * y == 5 for x in range(-60, 61) for y in range(-60, 61)), False, False, False])

V.titre("c2 — (2 ; 1)")
V.vf(Q["c2"], 4 * 2 - 5 * 1 == 3)

V.titre("c3 — solutions avec 0 ≤ x ≤ 30, y ≥ 0")
sol = [(x, y) for x in range(0, 31) for y in range(0, 100) if 4 * x - 5 * y == 3]
V.ok(sol == POINTS["c3"] and len(sol) == 6 and sol[0] == (2, 1) and sol[-1] == (27, 21), f"{len(sol)} solutions (figure aussi)")
V.ok(all((2 + 5 * k, 1 + 4 * k) in sol for k in range(6)) and all(4 * x - 5 * y == 3 for x, y in sol), "forme x = 2 + 5k, y = 1 + 4k")
V.saisies(Q["c3"], len(sol))

V.titre("c4 — 7x + 3y = 2")
sol = {(x, y) for x in range(-40, 41) for y in range(-100, 101) if 7 * x + 3 * y == 2}
V.ok(sol == {(-1 + 3 * k, 3 - 7 * k) for k in range(-13, 14) if -40 <= -1 + 3 * k <= 40 and -100 <= 3 - 7 * k <= 100}, "solutions (-1 + 3k ; 3 - 7k)")

V.titre("c5 — billets")
sol = [(x, y) for x in range(0, 11) for y in range(0, 3) if 5 * x + 20 * y == 50]
V.cle(Q["c5"], [all((5 * x + 20 * y == 50) == (x + 4 * y == 10) for x in range(-30, 31) for y in range(-30, 31)),
                len(sol) == 3, any(5 * x + 20 * y == 52 for x in range(0, 20) for y in range(0, 5)),
                all((x - 4) + 4 * (y + 1) == 10 for x, y in [(10 - 4 * k, k) for k in range(-5, 6)]),
                False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — N ≡ 2 (5), N ≡ 3 (7)")
cond = lambda N: N % 5 == 2 and N % 7 == 3  # noqa: E731
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], cond(17))
V.ok(5 * 3 + 7 * (-2) == 1, "Bézout 5 × 3 + 7 × (-2) = 1")
V.saisies(Q["x3"], [u for u in range(7) if (5 * u) % 7 == 1][0])
V.ok(all(cond(N) == ((N - 17) % 35 == 0) for N in range(0, 2000)), "N ≡ 17 (mod 35) ⟺ les deux conditions")
V.ok(all(((5 * k + 2) % 7 == 3) == (k % 7 == 3) for k in range(0, 200)), "5k + 2 ≡ 3 (7) ⟺ k ≡ 3 (7)")
dans = [N for N in range(100, 151) if cond(N)]
V.ok(dans == [122] and POINTS["ex"] == [N for N in range(0, 201) if cond(N)], "entre 100 et 150 : 122 ; figure : 17, 52, …, 192")
V.saisies(Q["x5"], dans[0])
V.cle(Q["x6"], [all(cond(N) == ((N - 17) % 35 == 0) for N in range(2000)), all(cond(N) == ((N - 17) % 12 == 0) for N in range(2000)),
                all(cond(N) == ((N - 2) % 35 == 0) for N in range(2000)), [N for N in range(2000) if cond(N)] == [17]])
V.cle(Q["x7"], [gcd(5, 7) == 1 and any((5 * u) % 7 == 1 for u in range(7)),
                all((a - b) % 35 == 0 for a in range(300) for b in range(300) if cond(a) and cond(b)),
                any(N % 4 == 1 and N % 6 == 2 for N in range(1000)), cond(122), cond(37)])
V.saisies(Q["x8"], len([N for N in range(1, 1001) if cond(N)]))

V.fin()
