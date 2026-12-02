# -*- coding: utf-8 -*-
"""Vérifications du quiz « Sommes de variables aléatoires » (notion 96) : lois exactes (fractions) et énumérations.

    python verif_quiz.py
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from math import comb, isqrt, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, POINTS = V.Q, V.FIGM.POINTS


def E(loi):
    return sum(p * x for x, p in loi.items())


def Var(loi):
    m = E(loi)
    return sum(p * (x - m) ** 2 for x, p in loi.items())


def loi_affine(loi, a, b):
    out = {}
    for x, p in loi.items():
        out[a * x + b] = out.get(a * x + b, 0) + p
    return out


def loi_somme(l1, l2):
    out = {}
    for (x, p), (y, q) in product(l1.items(), l2.items()):
        out[x + y] = out.get(x + y, 0) + p * q
    return out


def binom(n, p):
    return {k: comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)}


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — P(S = 4) pour deux dés")
de = {k: Fr(1, 6) for k in range(1, 7)}
S = loi_somme(de, de)
V.cle(Q["a1"], [S[4] == v for v in (Fr(1, 12), Fr(1, 36), Fr(4, 36), Fr(1, 6))])
V.ok(sorted(POINTS["a1"]) == sorted((x, y) for x in range(1, 7) for y in range(1, 7) if x + y == 4), "figure a1 : les 3 cases de somme 4")

V.titre("a2 — E(2X + Y + 1)")
X = {0: Fr(1, 2), 4: Fr(1, 2)}          # E(X) = 2
Y = {-3: Fr(1)}                          # E(Y) = -3
V.ok(E(X) == 2 and E(Y) == -3, "lois test : E(X) = 2, E(Y) = -3")
V.ok(E(loi_affine(loi_somme(loi_affine(X, 2, 0), Y), 1, 1)) == 2, "E(2X + Y + 1) = 2 (calcul sur des lois)")
V.saisies(Q["a2"], 2)

V.titre("a3 — V(3X - 2)")
Xt = {1: Fr(1, 3), 2: Fr(1, 3), 6: Fr(1, 3)}
V.ok(Var(loi_affine(Xt, 3, -2)) == 9 * Var(Xt) != 3 * Var(Xt) - 2, "V(3X - 2) = 9 V(X) ≠ 3 V(X) - 2")
V.vf(Q["a3"], False)

V.titre("a4 — V(X - 2Y), indépendantes")
X3 = {-1: Fr(3, 4), 3: Fr(1, 4)}          # variance 3
Y2 = {-1: Fr(2, 3), 2: Fr(1, 3)}          # variance 2
V.ok(Var(X3) == 3 and Var(Y2) == 2, "lois test : V(X) = 3, V(Y) = 2")
V.ok(Var(loi_somme(X3, loi_affine(Y2, -2, 0))) == 11, "V(X - 2Y) = 11 (loi de la somme, indépendance)")
V.saisies(Q["a4"], 11)

V.titre("a5 — règles et pièges")
A = {0: Fr(1, 2), 2: Fr(1, 2)}
sig = lambda l: sqrt(Var(l))
vB = abs(sig(loi_somme(A, A)) - 2 * sig(A)) < 1e-12
vC = Var(loi_somme(A, loi_affine(A, -1, 0))) == 2 * Var(A)
vD = False   # Y = -X : X + Y = 0, variance nulle (≠ 2 V(X) dès que V(X) > 0)
vE = Var(loi_affine(A, -1, 0)) == Var(A)
V.cle(Q["a5"], [True, vB, vC, vD, vE])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2 — B(50 ; 0,2)")
B50 = binom(50, Fr(1, 5))
V.ok(E(B50) == 10 and Var(B50) == 8, "E = 10, V = 8 (loi exacte)")
V.cle(Q["b1"], [E(B50) == v for v in (10, Fr(1, 5), 50, 8)])
V.saisies(Q["b2"], 8)

V.titre("b3 — démonstration (somme de Bernoulli)")
p = Fr(3, 10)
Be = {0: 1 - p, 1: p}
somme = Be
for _ in range(5):
    somme = loi_somme(somme, Be)
V.ok(somme == binom(6, p) and E(somme) == 6 * p and Var(somme) == 6 * p * (1 - p), "6 Bernoulli indépendantes = B(6 ; 0,3)")

V.titre("b4 — sigma(M_36)")
V.ok(6 / sqrt(36) == 1, "σ(M_36) = 6/6 = 1")
V.saisies(Q["b4"], 1)

V.titre("b5 — échantillons")
n = 4
Mn = de
for _ in range(n - 1):
    Mn = loi_somme(Mn, de)
Mn = loi_affine(Mn, Fr(1, n), 0)
V.ok(E(Mn) == E(de) and Var(Mn) == Var(de) / n, "moyenne de 4 dés : E = E(X), V = V(X)/4")
n_min = next(m for m in range(1, 10000) if 10 / sqrt(m) <= 0.5)
V.cle(Q["b5"], [E(Mn) == E(de), Var(Mn) == Var(de) / n, False, n_min == 400, False])
V.ok(abs(sqrt(Var(de) / 16) * 2 - sqrt(Var(de) / 4)) < 1e-12, "n multiplié par 4 : σ(M_n) divisé par 2")

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2 — jeu 4 € (1/5) ou -1 €")
G = {4: Fr(1, 5), -1: Fr(4, 5)}
V.ok(E(G) == 0 and Var(G) == 4, "E(G) = 0, V(G) = 4")
V.saisies(Q["c1"], 0)
V.cle(Q["c2"], [sqrt(Var(G)) == v for v in (2, 4, 0, 16 / 5)])

V.titre("c3 — B(100 ; 0,5)")
B100 = binom(100, Fr(1, 2))
F = loi_affine(B100, Fr(1, 100), 0)
V.ok([E(B100), Var(B100), isqrt(int(Var(B100))), E(F)] == [50, 25, 5, Fr(1, 2)], "50 ; 25 ; 5 ; 0,5")
V.ok(Q["c3"]["droite"] == [r"$50$", r"$25$", r"$5$", r"$0{,}5$"], "droite dans l'ordre")

V.titre("c4 — nombre de 6 en 12 lancers")
N = binom(12, Fr(1, 6))
V.ok(Var(N) == Fr(5, 3) and E(N) == 2, "V(N) = 5/3, E(N) = 2")
V.saisies(Q["c4"], 5 / 3)

V.titre("c5 — sigma(3N - 10)")
Nt = {0: Fr(1, 2), 1: Fr(1, 2)}
k = 2 / float(Var(Nt))                     # on remet à l'échelle pour V(N) = 2
Nt2 = {x * sqrt(k): p for x, p in Nt.items()}
V.ok(abs(float(Var(Nt2)) - 2) < 1e-9 and abs(sqrt(float(Var(loi_affine(Nt2, 3, -10)))) - 3 * sqrt(2)) < 1e-9, "V(N) = 2 ⇒ σ(3N - 10) = 3√2")
V.vf(Q["c5"], True)

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — assurance")
C = {1000: Fr(1, 10), 0: Fr(9, 10)}
V.ok(E(C) == 100, "E(C) = 100")
V.saisies(Q["x1"], 100)
V.cle(Q["x2"], [Var(C) == v for v in (90000, 100, 9000, 900)])
Gc = loi_affine(C, -1, 120)
V.ok(Var(Gc) == 90000 and sqrt(Var(Gc)) == 300 and E(Gc) == 20, "G = 120 - C : E = 20, σ = 300")
V.vf(Q["x3"], sqrt(Var(Gc)) == 300)
V.saisies(Q["x4"], 20)
V.ok(Var(Gc) / 900 == 100 and sqrt(Var(Gc) / 900) == 10, "V(M) = 100, σ(M) = 10")
V.ok(sqrt(900 * Var(Gc)) == 9000 and 900 * E(Gc) == 18000, "σ(T) = 9 000, E(T) = 18 000")
V.saisies(Q["x6"], 9000)
nmin = next(m for m in range(1, 100000) if 300 / sqrt(m) <= 5)
V.cle(Q["x7"], [nmin == v for v in (3600, 1800, 60, 900)])
V.ok(all(abs(300 / sqrt(nn) - s) < 1e-12 for nn, s in POINTS["x7"]), "figure x7 : points (900 ; 10) et (3 600 ; 5)")
V.cle(Q["x8"], [900 * E(Gc) == 18000, min(Gc) == -880, sqrt(900 * Var(Gc)) == 900 * sqrt(Var(Gc)), True])

V.fin()
