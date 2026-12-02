# -*- coding: utf-8 -*-
"""Vérifications du quiz « Nombres premiers et petit théorème de Fermat » (notion 566).

Arithmétique entière exacte (sympy.isprime, factorint, divisor_count ; pow modulaire) ; Fermat et les divisibilités
testés sur de nombreux entiers ; RSA testé sur tous les messages 0 ≤ m < n.

    python verif_quiz.py
"""
import re
import sys
from math import gcd, prod
from pathlib import Path

from sympy import divisor_count, factorint, isprime

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def facteurs(tex):
    """Facteurs d'une écriture LaTeX « 2^2 \\times 3 \\times 5 » : liste de (base, exposant)."""
    s = tex.strip("$ ")
    res = []
    for f in s.split(r"\times"):
        f = f.strip()
        m = re.fullmatch(r"(\d+)(?:\^(\d+))?", f)
        res.append((int(m.group(1)), int(m.group(2) or 1)))
    return res


def est_decomposition(tex, n):
    f = facteurs(tex)
    return prod(b ** e for b, e in f) == n and all(isprime(b) for b, _ in f) and len({b for b, _ in f}) == len(f)


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — premier")
V.cle(Q["a1"], [isprime(int(c.strip("$"))) for c in Q["a1"]["choix"]])

V.titre("a2 — 323")
V.ok(323 == 17 * 19 and int(323 ** 0.5) == 17, "√323 ≈ 17,97 ; 323 = 17 × 19")
V.vf(Q["a2"], True)

V.titre("a3 — diviseurs de 252")
V.ok(factorint(252) == {2: 2, 3: 2, 7: 1} and POINTS["a3"] == [(252, 2), (126, 2), (63, 3), (21, 3), (7, 7)], "252 = 2² × 3² × 7 (figure aussi)")
V.saisies(Q["a3"], divisor_count(252))

V.titre("a4 — décompositions")
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    V.ok(est_decomposition(d, int(g.strip("$"))), f"{g} = {d}")

V.titre("a5 — premiers et décomposition")
V.cle(Q["a5"], [all(n % 7 == 0 for n in range(-300, 301) if (3 * n) % 7 == 0),
                all(not isprime(n * n - 1) for n in range(3, 500)),
                gcd(252, 180) == 2 ** 2 * 3 ** 2 * 5 * 7, 441 == 21 ** 2 and factorint(441) == {3: 2, 7: 2}, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — 3^10 mod 11")
V.cle(Q["b1"], [int(c.strip("$")) == pow(3, 10, 11) for c in Q["b1"]["choix"]])

V.titre("b2 — hypothèse")
V.vf(Q["b2"], all(pow(a, 12, 13) == 1 for a in range(0, 100)))
V.ok(all(pow(a, 13, 13) == a % 13 for a in range(0, 200)), "a^13 ≡ a (mod 13) pour tout a")

V.titre("b3 — 3^2026 mod 11")
V.ok(POINTS["b3"] == [pow(3, k, 11) for k in range(1, 11)] and pow(3, 5, 11) == 1 and 2026 == 10 * 202 + 6 and 729 == 11 * 66 + 3, "table et calculs")
V.saisies(Q["b3"], pow(3, 2026, 11))

V.titre("b4 — 3^100 mod 17")
V.ok(isprime(17) and pow(3, 16, 17) == 1 and 100 == 16 * 6 + 4 and 81 % 17 == 13 == pow(3, 100, 17), "3^100 ≡ 13 (mod 17)")

V.titre("b5 — test de Fermat")
V.ok(pow(2, 340, 341) == 1 and 341 == 11 * 31 and pow(2, 14, 15) == 4, "2^340 ≡ 1 (341 composé) ; pow(2, 14, 15) = 4")
V.cle(Q["b5"], [isprime(341), pow(2, 14, 15) != 1 and not isprime(15),
                all((n ** 7 - n) % 7 == 0 for n in range(-200, 201)),
                all(pow(a, p, p) == a % p for p in (2, 3, 5, 7, 11, 13) for a in range(0, 60)),
                min(k for k in range(1, 7) if pow(2, k, 7) == 1) == 6])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2 — clés")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], 5 * 11 == 55 and 4 * 10 == 40)

V.titre("c3 — d = inverse de 3 modulo 40")
d = [x for x in range(1, 40) if (3 * x) % 40 == 1]
V.ok(d == [27] and 40 == 3 * 13 + 1, "d = 27 (Bézout 40 - 3 × 13 = 1)")
V.saisies(Q["c3"], d[0])

V.titre("c4 — pow")
appels = []
for g in Q["c4"]["gauche"]:
    a, k, n = map(int, re.findall(r"\d+", g))
    appels.append(pow(a, k, n))
V.ok(appels == [int(sans.strip("`")) for sans in Q["c4"]["droite"]], f"valeurs {appels}")
n_rsa, e, dd, m, c = POINTS["rsa"]
V.ok((n_rsa, e, dd, m, c) == (55, 3, 27, 2, 8) and all(pow(pow(x, 3, 55), 27, 55) == x for x in range(55)), "RSA (55, 3, 27) : tous les messages déchiffrés")

V.titre("c5 — pourquoi RSA marche")
V.cle(Q["c5"], [all((gcd(ee, 40) == 1) == any((ee * x) % 40 == 1 for x in range(40)) for ee in range(1, 40)),
                False, all(pow(x, 3 * 27, 55) == x for x in range(55)), pow(2, 3, 55) == 8, gcd(4, 40) == 1])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — 2730 divise n^13 - n")
V.cle(Q["x1"], [est_decomposition(c, 2730) for c in Q["x1"]["choix"]])
V.ok(prod(int(x) for x in (2, 5, 7, 39)) == 2730 and 2 * 3 * 5 * 91 == 2730, "distracteurs : bons produits mais facteurs non premiers")
V.vf(Q["x2"], all((n ** 13 - n) % 13 == 0 for n in range(-300, 301)))
V.ok(2 ** 13 - 2 == 8190 == 3 * 2730, "2^13 - 2 = 3 × 2730")
V.saisies(Q["x3"], (2 ** 13 - 2) // 2730)
V.ok(all(pow(n, 13, 7) == pow(n, 7, 7) == n % 7 for n in range(0, 300)), "x4 : n^13 ≡ n^7 ≡ n (mod 7)")
V.ok(POINTS["ex"] == [(2, True), (3, True), (5, True), (7, True), (11, False), (13, True)], "figure x5 : p - 1 | 12")
V.cle(Q["x5"], [all(pow(n, 13, 5) == n % 5 for n in range(0, 300) if n % 5), all((n ** 13 - n) % 11 == 0 for n in range(0, 300)),
                all(gcd(a, b) == 1 for a in (2, 3, 5, 7, 13) for b in (2, 3, 5, 7, 13) if a != b),
                all((n ** 13 - n) % 2730 == 0 for n in range(-500, 501)), all((n ** 13 - n) % 11 == 0 for n in range(0, 300))])
V.ok(8190 == 11 * 744 + 6, "8190 = 11 × 744 + 6")
V.saisies(Q["x6"], pow(7, 13, 10))
V.cle(Q["x7"], [all((n ** 13 - n) % 10 == 0 for n in range(0, 500)), False, False, isprime(10)])
V.saisies(Q["x8"], divisor_count(2730))

V.fin()
