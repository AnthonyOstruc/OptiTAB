# -*- coding: utf-8 -*-
"""Vérifications du quiz « Divisibilité, division euclidienne et congruences » (notion 103).

Arithmétique entière exacte (Python) : divisions euclidiennes, balayages exhaustifs des restes et des
entiers, puissances modulaires avec pow, récurrences vérifiées sur de nombreux rangs.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def euclide(a, b):
    q, r = divmod(a, b)
    assert a == b * q + r and 0 <= r < b
    return q, r


def qr(tex):
    m = re.findall(r"-?\d+", tex)
    return int(m[0]), int(m[1])


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — -23 par 5")
e = euclide(-23, 5)
V.ok(e == (-5, 2) and POINTS["a1"] == e, "(-5 ; 2), figure aussi")
V.cle(Q["a1"], [qr(c) == e for c in Q["a1"]["choix"]])

V.titre("a2 — diviseurs de 36")
d36 = [d for d in range(1, 37) if 36 % d == 0]
V.vf(Q["a2"], len(d36) == 9)

V.titre("a3 — n - 1 divise n + 11")
sol = [n for n in range(0, 1000) if (n - 1 != 0 and (n + 11) % (n - 1) == 0)]
V.ok(sol == [0, 2, 3, 4, 5, 7, 13], f"n ∈ {sol} (n = 1 exclu : 0 ne divise pas 12)")
V.saisies(Q["a3"], len(sol))

V.titre("a4 — divisions par 7")
V.ok([euclide(a, 7) for a in (100, -100, 49, 6)] == [qr(d) for d in Q["a4"]["droite"]], "quotients et restes")

V.titre("a5 — règles")
plage = [k for k in range(-30, 31) if k != 0]
r0 = all((3 * b - 2 * c) % a == 0 for a in plage for b in range(-30, 31, 7) for c in range(-30, 31, 5) if b % a == 0 and c % a == 0)
r1 = all((b % a == 0 or c % a == 0) for a in range(1, 13) for b in range(1, 13) for c in range(1, 13) if (b * c) % a == 0)
r2 = any(n % 6 == 6 for n in range(-100, 100))
r3 = all(n % 4 in (1, 3) for n in range(-101, 102, 2))
r4 = all(n % 24 == 0 for n in range(-500, 500) if n % 4 == 0 and n % 6 == 0)
V.cle(Q["a5"], [r0, r1, r2, r3, r4])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — 23 mod 6")
V.cle(Q["b1"], [int(c.strip("$")) == 23 % 6 for c in Q["b1"]["choix"]])
V.ok(all((23 - int(c.strip("$"))) % 6 != 0 for c in Q["b1"]["choix"][1:]), "aucun distracteur n'est congru à 23 modulo 6")

V.titre("b2 — on ne divise pas")
contre = [(a, b) for a in range(9) for b in range(9) if (3 * a - 3 * b) % 9 == 0 and (a - b) % 9 != 0]
V.ok((0, 3) in contre, "contre-exemple (0 ; 3)")
V.vf(Q["b2"], not contre)

V.titre("b3 — 2^2027 mod 9")
restes = [pow(2, k, 9) for k in range(1, 7)]
V.ok(restes == [2, 4, 8, 7, 5, 1] == POINTS["b3"] and 2027 == 6 * 337 + 5, "période 6, 2027 = 6 × 337 + 5")
V.ok(pow(2, 2027, 9) == 5 and pow(2, 2027 % 9, 9) == 4, "2^2027 ≡ 5 (et l'erreur « exposant mod 9 » donne 4)")
V.saisies(Q["b3"], pow(2, 2027, 9))

V.titre("b4 — 3x ≡ 4 (mod 5)")
V.ok([3 * x % 5 for x in range(5)] == [0, 3, 1, 4, 2], "3x mod 5 : 0, 3, 1, 4, 2")
V.ok([x for x in range(5) if 3 * x % 5 == 4] == [3] and all((3 * (3 + 5 * k) - 4) % 5 == 0 for k in range(-20, 20)), "x ≡ 3 (mod 5)")

V.titre("b5 — cas et critères")
V.ok(8096 == 11 * 736 and 6 - 9 + 0 - 8 == -11, "8 096 = 11 × 736")
V.cle(Q["b5"], [all(n * n % 3 in (0, 1) for n in range(-50, 50)), all((n * n + n) % 2 == 0 for n in range(-50, 50)),
                7315 % 9 == 0, 8096 % 11 == 0, any((n * n + 1) % 3 == 0 for n in range(0, 300))])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — unités de 7^2026")
V.ok([pow(7, k, 10) for k in range(1, 5)] == [7, 9, 3, 1], "7, 9, 3, 1")
V.cle(Q["c1"], [int(c.strip("$")) == pow(7, 2026, 10) for c in Q["c1"]["choix"]])

V.titre("c2 — x² = 3y + 2")
V.vf(Q["c2"], not any((x * x - 2) % 3 == 0 for x in range(-300, 300)))

V.titre("c3 — carrés modulo 7")
carres = [x * x % 7 for x in range(7)]
V.ok(carres == POINTS["c3"] == [0, 1, 4, 2, 2, 4, 1], "table de la figure")
V.saisies(Q["c3"], len(set(carres)))

V.titre("c4 — 7 divise 8^n - 1")
V.ok(all(8 ** (n + 1) - 1 == 8 * (8 ** n - 1) + 7 for n in range(60)) and all((8 ** n - 1) % 7 == 0 for n in range(60)),
     "identité d'hérédité et divisibilité (n < 60)")

V.titre("c5 — puissances et Python")
V.cle(Q["c5"], [pow(7, 2026, 10) == 9, all((8 ** n - 1) % 7 == 0 for n in range(40)), pow(3, 100, 10) == 3,
                pow(2, 2027 % 9, 9) == pow(2, 2027, 9), all(pow(10, n, 9) == 1 for n in range(40))])

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — A_n = 3^(2n+1) + 2^(n+2)")
A = lambda n: 3 ** (2 * n + 1) + 2 ** (n + 2)  # noqa: E731
V.ok(A(0) == 7 and A(1) == 35 and A(2) == 259 == 7 * 37 and A(4) == 19747, "A0 = 7, A1 = 35, A2 = 259, A4 = 19 747")
V.cle(Q["x1"], [int(c.strip("$")) == A(1) for c in Q["x1"]["choix"]])
V.ok([3 ** 2 + 2 ** 3, 3 ** 3 + 2 ** 2, 3 ** 2 + 2 ** 2] == [17, 31, 13], "distracteurs : erreurs d'exposants")
V.vf(Q["x2"], (9 - 2) % 7 == 0)
V.ok(3 ** 7 == 2187 == 7 * 312 + 3 and 3 * 2 ** 3 % 7 == 3, "3^7 = 2 187 ≡ 3 ≡ 3 × 2³")
V.saisies(Q["x3"], pow(3, 7, 7))
V.ok(all(A(n) % 7 == 0 and (3 * 2 ** n + 4 * 2 ** n) % 7 == 0 and pow(3, 2 * n + 1, 7) == 3 * pow(2, n, 7) % 7 for n in range(80)),
     "7 divise A_n et 3^(2n+1) ≡ 3 × 2^n (n < 80)")
V.ok(all(A(n) % 3 == (1 if n % 2 == 0 else 2) for n in range(80)), "A_n ≡ (-1)^n (mod 3)")
V.saisies(Q["x5"], A(0) % 3)
V.cle(Q["x6"], [all(A(n) % 7 == 0 for n in range(80)), all(A(n) % 2 == 1 for n in range(80)),
                all(A(n) % 14 == 0 for n in range(80)), all(A(n) % 5 == 0 for n in range(80)), A(2) == 259 == 7 * 37])
V.ok(pow(3, 9, 10) == 3 and pow(2, 6, 10) == 4, "3^9 ≡ 3 et 2^6 ≡ 4 (mod 10)")
V.cle(Q["x7"], [int(c.strip("$")) == A(4) % 10 for c in Q["x7"]["choix"]])
ks = {A(n + 1) - 9 * A(n) for n in range(40)}
V.ok(all((A(n + 1) - 9 * A(n)) == -7 * 2 ** (n + 2) for n in range(40)), "A(n+1) = 9 A(n) - 7 × 2^(n+2)")
V.saisies(Q["x8"], -7)

V.fin()
