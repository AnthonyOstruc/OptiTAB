# -*- coding: utf-8 -*-
"""Vérifications du quiz « Schéma de Bernoulli et loi binomiale » (notion 97) : lois exactes (fractions) et énumérations.

    python verif_quiz.py
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from math import comb, log, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, POINTS = V.Q, V.FIGM.POINTS


def b(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def cum(n, p, k):
    return sum(b(n, p, i) for i in range(k + 1))


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — Bernoulli(0,5)")
V.vf(Q["a1"], Fr(1, 2) * Fr(1, 2) == Fr(1, 4))

V.titre("a2 — situation binomiale")
V.cle(Q["a2"], [True, False, False, False])

V.titre("a3 — P(X = 2), B(3 ; 0,4) par l'arbre")
p = Fr(2, 5)
arbre = sum((p if c == "S" else 1 - p) * (p if d == "S" else 1 - p) * (p if e == "S" else 1 - p)
            for c, d, e in product("SE", repeat=3) if (c + d + e).count("S") == 2)
V.ok(arbre == b(3, p, 2) == Fr(288, 1000), "P(X = 2) = 0,288 (somme des chemins de l'arbre)")
V.ok(len(POINTS["a3"]) == 3 and all(ch.count("S") == 2 for ch in POINTS["a3"]), "figure a3 : 3 chemins à 2 succès en vert")
V.saisies(Q["a3"], 0.288)

V.titre("a4 — formule (contrôle sur n = 6)")
pp = Fr(1, 3)
for k in range(7):
    chemins = [ch for ch in product((0, 1), repeat=6) if sum(ch) == k]
    total = sum(pp ** sum(ch) * (1 - pp) ** (6 - sum(ch)) for ch in chemins)
    V.ok(len(chemins) == comb(6, k) and total == b(6, pp, k), f"n = 6, k = {k} : {len(chemins)} chemins = C(6, {k}), somme = formule")

V.titre("a5 — B(5 ; 0,2)")
p = Fr(1, 5)
V.cle(Q["a5"], [b(5, p, 0) == Fr(4, 5) ** 5, b(5, p, 5) == p ** 5, b(5, p, 1) == p * Fr(4, 5) ** 4, len(range(6)) == 6,
                sum(b(5, p, k) for k in range(6)) == 5])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — E(B(40 ; 0,15))")
V.cle(Q["b1"], [40 * Fr(15, 100) == v for v in (6, Fr(15, 100), Fr(51, 10), 40)])

V.titre("b2 — sigma(B(64 ; 0,5))")
V.vf(Q["b2"], sqrt(64 * 0.5 * 0.5) == 4)

V.titre("b3 — diagramme de B(10 ; 0,3)")
P10 = POINTS["b3"]
V.ok(all(abs(P10[k] - float(b(10, Fr(3, 10), k))) < 1e-12 for k in range(11)), "figure b3 : barres exactes de B(10 ; 0,3)")
mode = lambda pp: max(range(11), key=lambda k: b(10, pp, k))
V.ok(mode(Fr(3, 10)) == 3 and mode(Fr(7, 10)) == 7 and mode(Fr(1, 2)) == 5 and mode(Fr(3, 100)) == 0, "pics : 3, 7, 5, 0")
V.cle(Q["b3"], [mode(pp) == P10.index(max(P10)) for pp in (Fr(3, 10), Fr(7, 10), Fr(1, 2), Fr(3, 100))])

V.titre("b4 — P(X ≥ 5) pour B(20 ; 0,3)")
c4 = float(cum(20, Fr(3, 10), 4))
V.ok(abs(c4 - 0.2375) < 0.00005, f"P(X ≤ 4) = {c4:.6f} ≈ 0,2375 (énoncé)")
V.ok(abs((1 - c4) - 0.7625) < 0.00005, "P(X ≥ 5) ≈ 0,7625")
V.saisies(Q["b4"], 0.7625, tol=0.00001)

V.titre("b5 — seuil au moins un succès, p = 0,1, 0,9")
n0 = next(n for n in range(1, 1000) if 1 - 0.9 ** n >= 0.9)
V.ok(n0 == 22 and abs(log(0.1) / log(0.9) - 21.85) < 0.01, f"premier n = {n0} (quotient ≈ 21,85)")
V.saisies(Q["b5"], 22)

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — traduire les mots")
V.ok(Q["c1"]["droite"] == [r"$X \ge 3$", r"$X \le 3$", r"$X \ge 4$", r"$X \le 2$"], "associations dans l'ordre")

V.titre("c2 — probabilités totales")
pc = Fr(7, 10) * Fr(2, 100) + Fr(3, 10) * Fr(5, 100)
V.ok(pc == Fr(29, 1000), "p = 0,029")
V.saisies(Q["c2"], 0.029)

V.titre("c3 — gain 15X - 30, X ~ B(8 ; 0,25)")
EG = sum(b(8, Fr(1, 4), k) * (15 * k - 30) for k in range(9))
V.cle(Q["c3"], [EG == v for v in (0, 30, -30, 15)])

V.titre("c4 — P(2 ≤ X ≤ 4), B(6 ; 0,5)")
pe = sum(b(6, Fr(1, 2), k) for k in range(2, 5))
V.ok(pe == Fr(25, 32) and pe == cum(6, Fr(1, 2), 4) - cum(6, Fr(1, 2), 1), "25/32 = P(X ≤ 4) - P(X ≤ 1)")
V.saisies(Q["c4"], 25 / 32)

V.titre("c5 — vrai ou faux")
vA = sum(b(20, Fr(1, 2), k) for k in range(10, 21)) == Fr(1, 2)
vB = max((pp / 100 for pp in range(1, 100)), key=lambda q: q * (1 - q)) == 0.5
vC = b(8, Fr(1, 2), 4) > b(8, Fr(1, 2), 3)
vE = all(1 - b(n, q, 0) == 1 - (1 - q) ** n for n in (3, 7) for q in (Fr(1, 5), Fr(2, 3)))
V.cle(Q["c5"], [vA, vB, vC, False, vE])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — stylos")
p = Fr(6, 10) * Fr(3, 100) + Fr(4, 10) * Fr(8, 100)
V.ok(p == Fr(1, 20), "p = 0,05")
V.saisies(Q["x1"], 0.05)
V.cle(Q["x2"], [True, False, False, False])
V.ok(20 * p == 1, "E(X) = 1")
V.saisies(Q["x3"], 1)
p0 = float(b(20, p, 0))
V.ok(abs(p0 - 0.95 ** 20) < 1e-15 and round(p0, 3) == 0.358 and abs(POINTS["x4"] - p0) < 1e-12, "P(X = 0) ≈ 0,358 (figure x4 exacte)")
V.saisies(Q["x4"], 0.358, tol=0.0006)
V.vf(Q["x5"], round(1 - p0, 3) == 0.642)
n0 = next(n for n in range(1, 1000) if 1 - 0.95 ** n >= 0.99)
V.ok(n0 == 90 and abs(log(0.01) / log(0.95) - 89.8) < 0.05, f"premier n = {n0}")
V.saisies(Q["x6"], 90)
V.ok(abs((1 - 0.95 ** 89) - 0.9896) < 0.0001 and abs((1 - 0.95 ** 90) - 0.9901) < 0.0001, "contrôle 89 et 90 (explication)")
PD_M2 = Fr(4, 10) * Fr(8, 100) / p
V.cle(Q["x8"], [abs(sqrt(float(20 * p * (1 - p))) - sqrt(0.95)) < 1e-12, cum(20, p, 1) == b(20, p, 0) + 20 * p * (1 - p) ** 19,
                PD_M2 > Fr(1, 2), b(20, p, 20) == Fr(1, 20)])
V.ok(PD_M2 == Fr(16, 25), "P_D(M2) = 0,64")

V.fin()
