# -*- coding: utf-8 -*-
"""Vérification exacte (sympy) des résultats de la notion 102 « Nombres complexes : point de vue algébrique »
(recentrée le 26/11 ; l'ancien contrôle de tout le chapitre est dans sauvegardes/avant_decoupage_20261126/).

    python verif_algebrique.py      → « TOUT EST JUSTE » ou la liste des écarts
"""
import sympy as sp

ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


I = sp.I
x, y = sp.symbols("x y", real=True)
w = sp.Symbol("w")


def eq(a, b):
    return sp.simplify(sp.expand_complex(a - b)) == 0


def racines(p):
    return {sp.nsimplify(sp.expand_complex(r)) for r in sp.solve(p, w)}


# ---------------------------------------- 954
z1, z2, z3, z4 = 2 + 3 * I, -1 + 4 * I, 5 - 2 * I, 3 * I
ok(z1 + z2 == 1 + 7 * I and z1 - z3 == -3 + 5 * I and sp.expand(z1 * z2) == -14 + 5 * I, "954 Q1-Q3")
ok(sp.expand(z2 * sp.conjugate(z2)) == 17 and sp.Abs(z2) ** 2 == 17 and sp.expand(3 * I * 4 * I) == -12, "954 Q5, EF Q3")
# ---------------------------------------- 955
a, b = 3 + 4 * I, 1 - 2 * I
ok(sp.Abs(a) == 5 and sp.Abs(b) == sp.sqrt(5), "955 Q1")
ok(eq(a / b, -1 + 2 * I) and eq(1 / a, sp.Rational(3, 25) - sp.Rational(4, 25) * I), "955 Q3-Q4")
ok(sp.expand(a * sp.conjugate(a)) == 25 and sp.expand(a ** 2) == -7 + 24 * I, "955 Q5, EF")
# ---------------------------------------- 958
ok(racines(w ** 2 - 2 * w + 5) == {1 - 2 * I, 1 + 2 * I}, "958 Q1")
ok(racines(w ** 2 + 4 * w + 13) == {-2 - 3 * I, -2 + 3 * I} and 16 - 52 == -36, "958 Q2")
ok(racines(2 * w ** 2 - 6 * w + 5) == {sp.Rational(3, 2) - I / 2, sp.Rational(3, 2) + I / 2} and 36 - 40 == -4, "958 Q3")
for p, (aa, bb, cc) in ((w ** 2 - 2 * w + 5, (1, -2, 5)), (w ** 2 + 4 * w + 13, (1, 4, 13)), (2 * w ** 2 - 6 * w + 5, (2, -6, 5))):
    r = sp.solve(p, w)
    ok(eq(r[0] + r[1], sp.Rational(-bb, aa)) and eq(r[0] * r[1], sp.Rational(cc, aa)), f"958 Q4-Q5 {p}")
# ---------------------------------------- équations du premier degré (nouveau)
ok(eq((3 - I) / (1 + I), 1 - 2 * I), "E1 Q1")
ok(eq(I / (1 - 3 * I), -sp.Rational(3, 10) + I / 10) and sp.expand(2 - (1 + 3 * I)) == 1 - 3 * I, "E1 Q2")
zz = x + I * y
s3 = sp.solve([sp.re(sp.expand_complex(zz + 2 * sp.conjugate(zz) - (6 - I))), sp.im(sp.expand_complex(zz + 2 * sp.conjugate(zz) - (6 - I)))], [x, y], dict=True)
ok(s3 == [{x: 2, y: 1}], f"E1 Q3 {s3}")
e4 = sp.expand_complex(2 * zz + I * sp.conjugate(zz) - 3)
s4 = sp.solve([sp.re(e4), sp.im(e4)], [x, y], dict=True)
ok(s4 == [{x: 2, y: -1}] and eq(2 * (2 - I) + I * (2 + I), 3), f"E1 Q4 {s4}")
ok(sp.im(sp.expand_complex(zz + sp.conjugate(zz))) == 0, "E1 Q5 z + conj(z) réel")
# ---------------------------------------- puissances de i et binôme (nouveau)
ok(I ** 2 == -1 and I ** 3 == -I and I ** 4 == 1 and I ** 2026 == -1 and 2026 % 4 == 2, "E2 Q1")
ok(sp.expand((1 + I) ** 2) == 2 * I and sp.expand((1 + I) ** 8) == 16, "E2 Q2")
ok(sp.expand((2 * I) ** 1013) == 2 ** 1013 * I and 1013 % 4 == 1, "E2 Q2 puissance 2026")
ok(sp.expand((2 - I) ** 3) == 2 - 11 * I and sp.expand((1 + I) ** 5) == -4 - 4 * I, "E2 Q3-Q4")
ok([sp.binomial(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1], "E2 Q4 coefficients")
S = sum(I ** k for k in range(2027))
ok(eq(S, I) and eq((1 - I ** 2027) / (1 - I), I) and 2027 % 4 == 3, "E2 Q5")
# ---------------------------------------- équations se ramenant au second degré (nouveau)
ok(racines(w ** 4 + 3 * w ** 2 - 4) == {1, -1, 2 * I, -2 * I}, "E3 Q1")
ok(racines(w ** 2 - w + 1) == {(1 - sp.sqrt(3) * I) / 2, (1 + sp.sqrt(3) * I) / 2}, "E3 Q2")
ok(sp.expand((w - 2) * (w ** 2 + 2 * w + 4)) == w ** 3 - 8 and racines(w ** 3 - 8) == {2, -1 - sp.sqrt(3) * I, -1 + sp.sqrt(3) * I}, "E3 Q3")
ok(racines((w ** 2 + 1) * (w ** 2 - 2 * w + 2)) == {I, -I, 1 + I, 1 - I}, "E3 Q4")
ok(sp.solve(w ** 2 + 9 - 6 * w, w) == [3], "E3 Q5")
# ---------------------------------------- polynôme de degré 3 (nouveau)
P = w ** 3 - 4 * w ** 2 + 9 * w - 10
ok(P.subs(w, 2) == 0 and sp.expand((w - 2) * (w ** 2 - 2 * w + 5)) == P, "P1 Q1-Q2")
r = racines(P)
ok(r == {2, 1 + 2 * I, 1 - 2 * I} and eq(sum(r), 4) and eq(sp.prod(list(r)), 10), "P1 Q3-Q4")
ok(sp.Abs(1 + 2 * I - 2) == sp.sqrt(5) and sp.Abs(1 - 2 * I - 2) == sp.sqrt(5) and sp.Abs(4 * I) == 4, "P1 Q5")
# ---------------------------------------- racines conjuguées et j (nouveau)
a0, a1, a2, a3 = sp.symbols("a0:4", real=True)
zc = x + I * y
Pg = a3 * zc ** 3 + a2 * zc ** 2 + a1 * zc + a0
ok(eq(sp.conjugate(Pg), a3 * sp.conjugate(zc) ** 3 + a2 * sp.conjugate(zc) ** 2 + a1 * sp.conjugate(zc) + a0), "P2 Q1")
ok(sp.expand((w - 1) * (w ** 2 + w + 1)) == w ** 3 - 1, "P2 Q2")
j = -sp.Rational(1, 2) + sp.sqrt(3) / 2 * I
ok(racines(w ** 3 - 1) == {1, j, sp.conjugate(j)}, "P2 Q3")
ok(eq(j ** 3, 1) and eq(j ** 2, sp.conjugate(j)) and eq(1 + j + j ** 2, 0), "P2 Q4")
ok(eq(j ** 3, 1) and 2026 == 3 * 675 + 1 and eq(j ** (2026 % 3), j) and eq((1 + j) ** 3, -1), "P2 Q5 (j^2026 = (j^3)^675 × j)")
ok(abs(complex(sp.N(j)) ** 2026 - complex(sp.N(j))) < 1e-9, "P2 Q5 contrôle numérique de j^2026")
# ---------------------------------------- z^4 + 4 (nouveau)
ok(sp.expand((w ** 2 - 2 * w + 2) * (w ** 2 + 2 * w + 2)) == w ** 4 + 4, "DS1 Q1")
ok(racines(w ** 4 + 4) == {1 + I, 1 - I, -1 + I, -1 - I}, "DS1 Q2-Q3")
ok(sp.expand((1 + I) ** 4) == -4, "DS1 Q4")
A_, B_, C_, D_ = 1 + I, -1 + I, -1 - I, 1 - I
ok(eq((A_ + C_) / 2, 0) and eq((B_ + D_) / 2, 0) and sp.Abs(C_ - A_) == 2 * sp.sqrt(2) and sp.Abs(D_ - B_) == 2 * sp.sqrt(2), "DS1 Q5 diagonales")
ok((-2) * 2 + (-2) * (-2) == 0, "DS1 Q5 produit scalaire AC.BD")
# ---------------------------------------- vrai ou faux (nouveau)
ok(sp.expand((x + I * y) * (x - I * y)) == x ** 2 + y ** 2, "DS2 A1")
ok(racines(w ** 2 + 2 * w + 5) == {-1 + 2 * I, -1 - 2 * I}, "DS2 A2")
ok(I + sp.conjugate(I) == 0, "DS2 A3 contre-exemple")
ok(sp.expand((1 - I) ** 10) == -32 * I and sp.expand((1 - I) ** 2) == -2 * I, "DS2 A4")
ok(sp.expand((w + 1) * (w ** 2 - w + 2)) == w ** 3 + w + 2 and racines(w ** 2 - w + 2) == {(1 + sp.sqrt(7) * I) / 2, (1 - sp.sqrt(7) * I) / 2}, "DS2 A5")
# ---------------------------------------- cours (exemples ajoutés)
ok(sp.expand((w ** 2 + 2) ** 2 - (2 * w) ** 2) == w ** 4 + 4 and I ** 2026 == -1, "cours : exemples des méthodes")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
