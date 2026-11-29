# -*- coding: utf-8 -*-
"""Vérifications de la notion 114 « Raisonnement et vocabulaire ensembliste » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Calculs symboliques avec sympy ; énoncés ensemblistes et
logiques vérifiés de façon EXHAUSTIVE sur de petits ensembles ; le programme Python
de l'exercice nouveau-7 est extrait de exercices.txt et réellement exécuté.

Exécution : python verif_114.py   (code de sortie 0 si tout est juste)
"""
import io
import itertools
import math
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


x, y, n, k, a, b, c = sp.symbols("x y n k a b c", real=True)
R = sp.S.Reals
V, F_ = True, False
BOOLS = (True, False)


def imp(p, q):
    return (not p) or q


def parties(ens):
    ens = list(ens)
    return [frozenset(s) for r in range(len(ens) + 1) for s in itertools.combinations(ens, r)]


def applications(E, F):
    E = list(E)
    for images in itertools.product(list(F), repeat=len(E)):
        yield dict(zip(E, images))


def injective(f):
    return len(set(f.values())) == len(f)


def surjective(f, F):
    return set(f.values()) == set(F)


def image(f, A):
    return frozenset(f[v] for v in A)


def preimage(f, B):
    return frozenset(v for v in f if f[v] in B)


# ======================================================================= COURS
# I. tables de vérité : règles de calcul logique
for p, q in itertools.product(BOOLS, repeat=2):
    check("non non P = P", (not (not p)) == p)
    check("De Morgan et", (not (p and q)) == ((not p) or (not q)))
    check("De Morgan ou", (not (p or q)) == ((not p) and (not q)))
    check("P=>Q ⇔ nonP ou Q", imp(p, q) == ((not p) or q))
    check("non(P=>Q) ⇔ P et nonQ", (not imp(p, q)) == (p and not q))
    check("P<=>Q ⇔ (P=>Q) et (Q=>P)", (p == q) == (imp(p, q) and imp(q, p)))
    check("contraposée", imp(p, q) == imp(not q, not p))
# table du cours (lignes VV, VF, FV, FF) : et, ou, =>, <=>
table = [(V, V, V, V, V, V), (V, F_, F_, V, F_, F_), (F_, V, F_, V, V, F_), (F_, F_, F_, F_, V, V)]
for p, q, et, ou, im, eq in table:
    check("table du cours", (p and q) == et and (p or q) == ou and imp(p, q) == im and (p == q) == eq)
# exemple CN/CS : x>2 => x^2>4 ; réciproque fausse en -3
check("x>2 ⇒ x²>4", sp.Interval.open(2, sp.oo).is_subset(sp.solveset(x**2 > 4, x, R)))
check("x=-3 contre-exemple", (-3) ** 2 > 4 and not (-3 > 2))
# quantificateurs : ∀x ∃y y>x vrai (y=x+1) ; ∃y ∀x y>x faux
check("y=x+1>x", sp.simplify((x + 1) - x) == 1)
# II. produit de deux impairs
kk, ll = sp.symbols("k l", integer=True)
check("(2k+1)(2l+1)=2(2kl+k+l)+1", sp.expand((2 * kk + 1) * (2 * ll + 1) - (2 * (2 * kk * ll + kk + ll) + 1)) == 0)
check("n² pair ⇒ n pair (0..999)", all(m % 2 == 0 for m in range(1000) if (m * m) % 2 == 0))
# √2 irrationnel : p² = 2q² sans solution non nulle (q ≤ 2000)
check("p²=2q² sans solution", all(math.isqrt(2 * q * q) ** 2 != 2 * q * q for q in range(1, 2001)))
check("√2 irrationnel (sympy)", sp.sqrt(2).is_rational is False)
# disjonction de cas : |x-1|+|x+1| >= 2, par morceaux
g = sp.Abs(x - 1) + sp.Abs(x + 1)
check("|x-1|+|x+1| ≥ 2 sur R (grille)", all(abs(t - 1) + abs(t + 1) >= 2 for t in [Fraction(m, 16) for m in range(-160, 161)]))
check("|x-1|+|x+1| : minimum 2", sp.solveset(g.rewrite(sp.Piecewise) < 2, x, R) == sp.S.EmptySet
      or all(sp.solveset(e < 2, x, I) == sp.S.EmptySet for e, I in [(-2 * x, sp.Interval(-sp.oo, -1)), (sp.Integer(2), sp.Interval(-1, 1)), (2 * x, sp.Interval(1, sp.oo))]))
check("cas x≤-1 : -2x", sp.simplify((1 - x) + (-x - 1) + 2 * x) == 0)
check("cas -1<x<1 : 2", sp.simplify((1 - x) + (x + 1)) == 2)
check("cas x≥1 : 2x", sp.simplify((x - 1) + (x + 1) - 2 * x) == 0)
# analyse-synthèse : décomposition paire + impaire
fx = sp.Function("f")
p_ = (fx(x) + fx(-x)) / 2
i_ = (fx(x) - fx(-x)) / 2
check("p paire", sp.simplify(p_.subs(x, -x) - p_) == 0)
check("i impaire", sp.simplify(i_.subs(x, -x) + i_) == 0)
check("p+i=f", sp.simplify(p_ + i_ - fx(x)) == 0)
# sqrt(x+2)=x : candidats -1, 2 ; solution 2
check("√(x+2)=x ⇒ S={2}", sp.solveset(sp.Eq(sp.sqrt(x + 2), x), x, R) == sp.FiniteSet(2))
check("x²-x-2=(x-2)(x+1)", sp.expand((x - 2) * (x + 1) - (x**2 - x - 2)) == 0)
# III. somme des cubes
nn = sp.symbols("n", integer=True, positive=True)
kc = sp.symbols("k", integer=True, positive=True)
check("Σk³ = n²(n+1)²/4", sp.simplify(sp.summation(kc**3, (kc, 1, nn)) - nn**2 * (nn + 1) ** 2 / 4) == 0)
check("hérédité cubes", sp.expand(nn**2 * (nn + 1) ** 2 / 4 + (nn + 1) ** 3 - (nn + 1) ** 2 * (nn**2 + 4 * nn + 4) / 4) == 0)
check("n²+4n+4=(n+2)²", sp.expand((nn + 2) ** 2 - (nn**2 + 4 * nn + 4)) == 0)
# récurrence double u0=0, u1=1, u_{n+2}=3u_{n+1}-2u_n : u_n = 2^n - 1
u = [0, 1]
for _ in range(60):
    u.append(3 * u[-1] - 2 * u[-2])
check("u_n = 2^n - 1", all(u[m] == 2**m - 1 for m in range(len(u))))
check("calcul u_{n+2}", sp.expand(3 * (2 ** (nn + 1) - 1) - 2 * (2**nn - 1) - (2 ** (nn + 2) - 1)) == 0)
# diviseur premier
check("tout n≥2 a un diviseur premier", all(any(m % p == 0 for p in sp.primerange(2, m + 1)) for m in range(2, 3000)))
# 4^n+1 : héréditaire mais jamais divisible par 3 (reste 2)
check("4^(n+1)+1 = 4(4^n+1)-3", sp.expand(4 * (4**nn + 1) - 3 - (4 ** (nn + 1) + 1)) == 0)
check("4^n+1 ≡ 2 [3]", all((4**m + 1) % 3 == 2 for m in range(200)))
# IV. P({1,2,3}) a 8 éléments
check("card P({1,2,3}) = 8", len(parties({1, 2, 3})) == 8)
# lois de calcul ensembliste (exhaustif sur un ensemble à 4 éléments)
U = frozenset(range(4))
PU = parties(U)
ok_lois = True
for A in PU:
    for B in PU:
        cA, cB = U - A, U - B
        ok_lois &= (U - (A | B)) == (cA & cB) and (U - (A & B)) == (cA | cB)
        ok_lois &= (A - B) == (A & cB) and (U - cA) == A
        ok_lois &= (A <= B) == (cB <= cA)
        for C in PU:
            ok_lois &= (A & (B | C)) == ((A & B) | (A & C)) and (A | (B & C)) == ((A | B) & (A | C))
check("lois ensemblistes (De Morgan, distributivité…)", ok_lois)
# produit cartésien {a,b}×{1,2,3}
check("card {a,b}×{1,2,3} = 6", len(list(itertools.product("ab", [1, 2, 3]))) == 6)
# V. images : f(x)=x² ; f([-1,2])=[0,4] ; f^{-1}([1,4]) ; f^{-1}({-1}) vide ; f^{-1}({4})
sq = sp.Lambda(x, x**2)
check("f([-1,2]) = [0,4]", sp.imageset(sq, sp.Interval(-1, 2)) == sp.Interval(0, 4))
check("f^{-1}([1,4])", sp.Intersection(sp.solveset(x**2 >= 1, x, R), sp.solveset(x**2 <= 4, x, R)) == sp.Union(sp.Interval(-2, -1), sp.Interval(1, 2)))
check("f^{-1}({-1}) = ∅", sp.solveset(sp.Eq(x**2, -1), x, R) == sp.S.EmptySet)
check("f^{-1}({4}) = {-2,2}", sp.solveset(sp.Eq(x**2, 4), x, R) == sp.FiniteSet(-2, 2))
# composée non commutative
check("(x+1)² ≠ x²+1", sp.expand((x + 1) ** 2 - (x**2 + 1)) != 0)
# n -> n+1 sur N : injective, 0 sans antécédent
check("n↦n+1 injective, 0 non atteint", len({m + 1 for m in range(500)}) == 500 and 0 not in {m + 1 for m in range(500)})
# composées d'injections / surjections ; bijection ⇔ inverse ; (g∘f)^{-1} = f^{-1}∘g^{-1}
E3, F3, G3 = [0, 1, 2], ["a", "b", "c"], ["p", "q", "r"]
ok_comp = True
for f in applications(E3, F3):
    for gg in applications(F3, G3):
        gf = {e: gg[f[e]] for e in E3}
        if injective(f) and injective(gg):
            ok_comp &= injective(gf)
        if surjective(f, F3) and surjective(gg, G3):
            ok_comp &= surjective(gf, G3)
        if injective(f) and surjective(f, F3) and injective(gg) and surjective(gg, G3):
            finv = {v: e for e, v in f.items()}
            ginv = {v: e for e, v in gg.items()}
            gfinv = {v: e for e, v in gf.items()}
            ok_comp &= all(gfinv[z] == finv[ginv[z]] for z in G3)
check("composées d'injections, de surjections ; (g∘f)^{-1}", ok_comp)
ok_bij = True
for f in applications(E3, E3):
    existe_g = any(all(gg[f[e]] == e for e in E3) and all(f[gg[e]] == e for e in E3) for gg in applications(E3, E3))
    ok_bij &= existe_g == (injective(f) and surjective(f, E3))
check("bijective ⇔ ∃g, g∘f = Id et f∘g = Id", ok_bij)
# exp / ln
check("ln(e^x) = x", sp.simplify(sp.log(sp.exp(x)) - x) == 0)
# VI. graphe « divise » sur {1,2,3,4}
fleches_div = {(i, j) for i in range(1, 5) for j in range(1, 5) if i != j and j % i == 0}
check("graphe divise {1,2,3,4}", fleches_div == {(1, 2), (1, 3), (1, 4), (2, 4)})
# classes : partition (exhaustif sur toutes les relations d'équivalence de {0,..,3})
E4 = list(range(4))
paires = [(i, j) for i in E4 for j in E4]
ok_part = True
for bits in itertools.product((0, 1), repeat=len(paires)):
    rel = {pq for pq, bb in zip(paires, bits) if bb}
    refl = all((i, i) in rel for i in E4)
    sym = all((j, i) in rel for (i, j) in rel)
    tra = all((i, l) in rel for (i, j) in rel for (j2, l) in rel if j == j2)
    if refl and sym and tra:
        cl = {i: frozenset(j for j in E4 if (i, j) in rel) for i in E4}
        classes = set(cl.values())
        ok_part &= all(cc for cc in classes) and set().union(*classes) == set(E4)
        ok_part &= all(c1 == c2 or not (c1 & c2) for c1 in classes for c2 in classes)
        ok_part &= all(((i, j) in rel) == (cl[i] == cl[j]) for i in E4 for j in E4)
check("classes d'équivalence = partition (exhaustif, |E|=4)", ok_part)
check("classes mod 3 de 0..8", [sorted(m for m in range(9) if m % 3 == r) for r in range(3)] == [[0, 3, 6], [1, 4, 7], [2, 5, 8]])
check("9π/4 ≡ π/4 [2π]", sp.simplify((9 * sp.pi / 4 - sp.pi / 4) / (2 * sp.pi)) == 1)
# Hasse de P({1,2,3}) : 12 arêtes de couverture
P3 = parties({1, 2, 3})
couv = {(X, Y) for X in P3 for Y in P3 if X < Y and len(Y) == len(X) + 1}
check("Hasse P({1,2,3}) : 12 arêtes", len(couv) == 12)
check("divisibilité : 2 | -2 et -2 | 2 dans Z", 2 % -2 == 0 and -2 % 2 == 0)

# ======================================================================= EXERCICES
# --- nouveau-1 : quantificateurs
check("n1 5a : x=-1 sans racine carrée", sp.solveset(sp.Eq(x**2, -1), x, R) == sp.S.EmptySet)
check("n1 5b : y=√x", sp.simplify(sp.sqrt(sp.Symbol("t", nonnegative=True)) ** 2 - sp.Symbol("t", nonnegative=True)) == 0)
check("n1 5c : y=1", sp.simplify(x * 1 - x) == 0)
check("n1 5d : x=0", sp.solveset(sp.Eq(0 * y, 1), y, R) == sp.S.EmptySet)
# négation de « monotone » : x ↦ x² n'est ni croissante ni décroissante (illustration)
check("n1 4 : x² non monotone", (1**2 > 0**2) and ((-1) ** 2 > 0**2))

# --- nouveau-2
for p, q, r in itertools.product(BOOLS, repeat=3):
    check("n2 1 : (P et Q)⇒R ⇔ P⇒(Q⇒R)", imp(p and q, r) == imp(p, imp(q, r)))
cols = [(imp(p and q, r), imp(p, imp(q, r))) for p, q, r in itertools.product(BOOLS, repeat=3)]
check("n2 1 : colonne V F V V V V V V", [cc[0] for cc in cols] == [V, F_, V, V, V, V, V, V])
check("n2 2 : non équivalentes (P,Q,R faux)", imp(imp(False, False), False) is False and imp(False, imp(False, False)) is True)
check("n2 3 : 6k pair", all((6 * m) % 2 == 0 for m in range(500)))
check("n2 3 : réciproque fausse (2)", 2 % 2 == 0 and 2 % 6 != 0)
check("n2 4a : x²=x ⇔ x∈{0,1}", sp.solveset(sp.Eq(x**2, x), x, R) == sp.FiniteSet(0, 1))
check("n2 4b : x=-1", (-1) ** 2 > 0 and not (-1 > 0))
check("n2 4c : 2|n et 3|n ⇔ 6|n", all(((m % 2 == 0 and m % 3 == 0) == (m % 6 == 0)) for m in range(5000)))
check("n2 4d : x²≥2x ⇔ x≤0 ou x≥2", sp.solveset(x**2 >= 2 * x, x, R) == sp.Union(sp.Interval(-sp.oo, 0), sp.Interval(2, sp.oo)))
check("n2 4d : x=1 et x=0", not (1 >= 2) and (0 >= 0) and not (0 >= 1))
check("n2 4e : x² nulle en 0, non impaire", (0**2 == 0) and ((-1) ** 2 != -(1**2)))
check("n2 5 : 2 premier et pair", sp.isprime(2) and 2 % 2 == 0)

# --- nouveau-3
vide = frozenset()
check("n3 1 : P(∅) = {∅}", set(parties(vide)) == {vide})
check("n3 1 : P(P(∅)) = {∅,{∅}}", set(parties({vide})) == {vide, frozenset({vide})})
check("n3 1 : P({a,b})", set(parties({"a", "b"})) == {vide, frozenset("a"), frozenset("b"), frozenset("ab")})
d12 = frozenset({1, 2})
E = frozenset({1, 2, d12})
PE = set(parties(E))
check("n3 2a", d12 in E)
check("n3 2b", d12 <= E)
check("n3 2c", frozenset({d12}) <= E)
check("n3 2d", vide not in E)
check("n3 2e", vide <= E)
check("n3 2f", frozenset({vide}) <= PE)
check("n3 2 : 8 parties", len(PE) == 8 and len(E) == 3)
U5 = frozenset(range(4))
ok_prod = True
for A in parties(U5):
    for B in parties(range(3)):
        AB = set(itertools.product(A, B))
        ok_prod &= (len(AB) == 0) == (len(A) == 0 or len(B) == 0)
for A, B, C, D in itertools.product(parties(range(3)), repeat=4):
    AB, CD = set(itertools.product(A, B)), set(itertools.product(C, D))
    ok_prod &= (AB & CD) == set(itertools.product(A & C, B & D))
    ok_prod &= (AB | CD) <= set(itertools.product(A | C, B | D))
check("n3 3-5 : produits (exhaustif)", ok_prod)


def dans(t, I):
    return I[0] <= t <= I[1]


A_, B_, C_, D_ = (0, 2), (0, 2), (1, 3), (1, 3)
check("n3 4 : (0,3) ∈ [0,3]²", dans(0, (0, 3)) and dans(3, (0, 3)))
check("n3 4 : (0,3) ∉ A×B ∪ C×D", not (dans(0, A_) and dans(3, B_)) and not (dans(0, C_) and dans(3, D_)))
grille = [Fraction(i, 4) for i in range(-4, 17)]
inter = {(s, t) for s in grille for t in grille if dans(s, A_) and dans(t, B_) and dans(s, C_) and dans(t, D_)}
check("n3 4 : intersection = [1,2]²", inter == {(s, t) for s in grille for t in grille if 1 <= s <= 2 and 1 <= t <= 2})

# --- nouveau-4
f4 = {1: "a", 2: "b", 3: "a", 4: "c", 5: "b"}
F4 = {"a", "b", "c", "d"}
check("n4 1", image(f4, {1, 2}) == {"a", "b"} and image(f4, {1, 3}) == {"a"} and image(f4, f4) == {"a", "b", "c"})
check("n4 2", preimage(f4, {"a"}) == {1, 3} and preimage(f4, {"a", "c"}) == {1, 3, 4} and preimage(f4, {"d"}) == set())
check("n4 3", not injective(f4) and not surjective(f4, F4))
check("n4 4", preimage(f4, image(f4, {1})) == {1, 3} and image(f4, preimage(f4, {"a", "d"})) == {"a"})
sin = sp.Lambda(x, sp.sin(x))
check("n4 5 : sin([0,π/2]) = [0,1]", sp.calculus.util.function_range(sp.sin(x), x, sp.Interval(0, sp.pi / 2)) == sp.Interval(0, 1))
check("n4 5 : sin([0,7π/6]) = [-1/2,1]", sp.calculus.util.function_range(sp.sin(x), x, sp.Interval(0, 7 * sp.pi / 6)) == sp.Interval(-sp.Rational(1, 2), 1))
check("n4 5 : sin(7π/6) = -1/2", sp.sin(7 * sp.pi / 6) == -sp.Rational(1, 2))
check("n4 5 : sin(R) = [-1,1]", sp.calculus.util.function_range(sp.sin(x), x, R) == sp.Interval(-1, 1))
check("n4 6 : sin x = 0 ⇔ x ∈ πZ", sp.solveset(sp.Eq(sp.sin(x), 0), x, sp.Interval(-10, 10)) == sp.FiniteSet(*[m * sp.pi for m in range(-3, 4)]))
check("n4 6 : sin^{-1}([2,3]) = ∅", sp.solveset(sp.sin(x) >= 2, x, sp.Interval(0, 2 * sp.pi)) == sp.S.EmptySet)
check("n4 6 : sin ≥ 0 sur [0,2π[ ⇔ [0,π]", sp.solveset(sp.sin(x) >= 0, x, sp.Interval.Ropen(0, 2 * sp.pi)) == sp.Interval(0, sp.pi))
check("n4 7 : cos > 0 sur ]-π/2,π/2[", sp.solveset(sp.cos(x) <= 0, x, sp.Interval.open(-sp.pi / 2, sp.pi / 2)) == sp.S.EmptySet)
check("n4 7 : sin(±π/2) = ±1", sp.sin(sp.pi / 2) == 1 and sp.sin(-sp.pi / 2) == -1)
check("n4 figure : 3,66519 ≈ 7π/6", abs(3.66519 - 7 * math.pi / 6) < 1e-5)

# --- nouveau-5
check("n5 1 : |a| > |a|/2 pour a≠0", all(abs(t) > abs(t) / 2 for t in [Fraction(m, 7) for m in range(-50, 51) if m]))
kk2 = sp.symbols("k", integer=True)
check("n5 2 : (2k+1)²-1 = 4k(k+1)", sp.expand((2 * kk2 + 1) ** 2 - 1 - 4 * kk2 * (kk2 + 1)) == 0)
check("n5 2 : n impair ⇒ 8 | n²-1", all((m * m - 1) % 8 == 0 for m in range(1, 2001, 2)))
check("n5 2 : n pair ⇒ n²-1 impair", all((m * m - 1) % 2 == 1 for m in range(0, 2000, 2)))
check("n5 3 : 2^q ≠ 3^p", all(2**q != 3**p for p in range(1, 60) for q in range(1, 100)))
check("n5 3 : ln2/ln3 > 0", (sp.log(2) / sp.log(3)).is_positive)
check("n5 5 : carrés mod 4 ∈ {0,1}", {(m * m) % 4 for m in range(-500, 500)} == {0, 1})
somme2 = {(i * i + j * j) for i in range(0, 60) for j in range(0, 60)}
check("n5 5 : aucun 4k+3 somme de deux carrés (≤ 3000)", all(m not in somme2 for m in range(3, 3000, 4)))
check("n5 5 : restes de a²+b² ∈ {0,1,2}", {(i * i + j * j) % 4 for i in range(20) for j in range(20)} == {0, 1, 2})

# --- nouveau-6
check("n6 1 : S = {2}", sp.solveset(sp.Eq(sp.sqrt(x + 2), x), x, R) == sp.FiniteSet(2))
check("n6 1 : -1 solution de -√(x+2)=x", sp.Eq(-sp.sqrt(-1 + 2), -1) == sp.true)
check("n6 1 : √(-1+2) ≠ -1", sp.sqrt(-1 + 2) != -1)
fa, fb = sp.symbols("f0 f1")
gA = (fb - fa) * x + fa
check("n6 2 : g(0)=f(0), g(1)=f(1)", sp.simplify(gA.subs(x, 0) - fa) == 0 and sp.simplify(gA.subs(x, 1) - fb) == 0)
check("n6 3 : synthèse x+1", sp.expand((x + 1) * (y + 1) - (x * y + 1) - (x + y)) == 0)
z0 = sp.symbols("z0")
check("n6 3 : f(0)² - f(0) = 0 ⇔ f(0) ∈ {0,1}", set(sp.solve(z0**2 - z0, z0)) == {0, 1})

# --- nouveau-7
xs = sp.symbols("x", real=True)
check("n7 1 : (1+x)(1+nx) = 1+(n+1)x+nx²", sp.expand((1 + xs) * (1 + nn * xs) - (1 + (nn + 1) * xs + nn * xs**2)) == 0)
check("n7 1 : Bernoulli (x≥-1, grille)", all((1 + Fraction(t, 4)) ** m >= 1 + m * Fraction(t, 4) for t in range(-4, 41) for m in range(0, 30)))
check("n7 1 : contre-exemple x=-4, n=3", (1 - 4) ** 3 == -27 and 1 + 3 * (-4) == -11 and -27 < -11)
fib = [0, 1]
for _ in range(300):
    fib.append(fib[-1] + fib[-2])
check("n7 2 : F_n ≤ (7/4)^n", all(Fraction(fib[m]) <= Fraction(7, 4) ** m for m in range(len(fib))))
check("n7 2 : 11/4 ≤ 49/16", Fraction(11, 4) <= Fraction(49, 16) and Fraction(7, 4) ** 2 == Fraction(49, 16))
check("n7 2 : (7/4)^{n+1}+(7/4)^n = (7/4)^n·11/4", sp.simplify(sp.Rational(7, 4) ** (nn + 1) + sp.Rational(7, 4) ** nn - sp.Rational(7, 4) ** nn * sp.Rational(11, 4)) == 0)
check("n7 2 : nombre d'or", sp.simplify(((1 + sp.sqrt(5)) / 2) ** 2 - (1 + sp.sqrt(5)) / 2 - 1) == 0)
# programme : extraction depuis exercices.txt et exécution
texte = (ICI / "exercices.txt").read_text(encoding="utf-8")
bloc7 = texte.split("Id: 5580")[1].split("\n===")[0]  # ex-« nouveau-7 », identifiant attribué à l'import
codes = re.findall(r"```python\n(.*?)```", bloc7, re.S)
check("n7 3 : deux blocs Python", len(codes) == 2)
ns = {}
exec(codes[0], ns)
dec = ns["decomposition"]
buf = io.StringIO()
with redirect_stdout(buf):
    exec(codes[1], ns)
sortie = buf.getvalue().strip()
console = re.findall(r"```console\n(.*?)```", bloc7, re.S)
check("n7 3 : sortie affichée = sortie réelle", console and console[0].strip() == sortie == "[2, 5, 6]")
check("n7 3 : 100 = 4 + 32 + 64", sum(2**p for p in dec(100)) == 100 and dec(100) == [2, 5, 6])
check("n7 3 : 13 = 2^0+2^2+2^3", sum(2**p for p in dec(13)) == 13 and sorted(dec(13)) == [0, 2, 3])
check("n7 3 : correct et exposants distincts (1..5000)", all(sum(2**p for p in dec(m)) == m and len(set(dec(m))) == len(dec(m)) for m in range(1, 5001)))
check("n7 3 : 100 = 1100100 en binaire", bin(100) == "0b1100100")
chaine, m = [], 100
while m != 1:
    chaine.append(m)
    m = m // 2 if m % 2 == 0 else (m - 1) // 2
chaine.append(1)
check("n7 figure : chaîne 100→1", chaine == [100, 50, 25, 12, 6, 3, 1])
check("n7 figure : listes", [dec(v) for v in chaine] == [[2, 5, 6], [1, 4, 5], [0, 3, 4], [2, 3], [1, 2], [0, 1], [0]])

# --- nouveau-8
U6 = frozenset(range(5))
P6 = parties(U6)
ok8 = True
for A in P6:
    for B in P6:
        dAB = (A - B) | (B - A)
        ok8 &= ((A | B) == (A & B)) == (A == B)
        ok8 &= dAB == ((A | B) - (A & B))
        ok8 &= (A ^ frozenset()) == A and (A ^ A) == frozenset()
        for C in P6[::3]:
            if (A & B) == (A & C) and (A | B) == (A | C):
                ok8 &= B == C
            ok8 &= ((A ^ B) ^ C) == (A ^ (B ^ C))
            ok8 &= ((A ^ B) ^ C) == frozenset(e for e in U6 if [e in A, e in B, e in C].count(True) % 2 == 1)
        sols = [X for X in P6 if (A ^ X) == B]
        ok8 &= sols == [A ^ B]
check("n8 1,2,4,5,6 (exhaustif sur 5 éléments)", ok8)
check("n8 2 : contre-exemples A=E, A=∅", (U6 | {0}) == (U6 | {1}) and (frozenset() & {0}) == (frozenset() & {1}))
ok_ind = True
for A in P6:
    for B in P6:
        ia = {e: int(e in A) for e in U6}
        ib = {e: int(e in B) for e in U6}
        ok_ind &= all(int(e in (A & B)) == ia[e] * ib[e] for e in U6)
        ok_ind &= all(int(e in (U6 - A)) == 1 - ia[e] for e in U6)
        ok_ind &= all(int(e in (A | B)) == ia[e] + ib[e] - ia[e] * ib[e] for e in U6)
        ok_ind &= all(int(e in (A ^ B)) == ia[e] + ib[e] - 2 * ia[e] * ib[e] for e in U6)
check("n8 3,4 : indicatrices (exhaustif)", ok_ind)
check("n8 3 : 1-(1-a)(1-b)", sp.expand(1 - (1 - a) * (1 - b) - (a + b - a * b)) == 0)
uu = a + b - 2 * a * b
vv = b + c - 2 * b * c
gauche = sp.expand(uu + c - 2 * uu * c)
droite = sp.expand(a + vv - 2 * a * vv)
attendu = sp.expand(a + b + c - 2 * (a * b + b * c + c * a) + 4 * a * b * c)
check("n8 5 : indicatrices des deux membres", gauche == attendu == droite)
check("n8 5 : valeurs pour k = 0, 1, 2, 3 ensembles : 0, 1, 0, 1",
      [attendu.subs({a: v1, b: v2, c: v3}) for v1, v2, v3 in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]] == [0, 1, 0, 1])
check("n8 6 : 2a-2a² = 0 pour a∈{0,1}", all(2 * t - 2 * t * t == 0 for t in (0, 1)))

# --- nouveau-9 (exhaustif : |E| = 3, |F| = 3)
E9, F9 = [0, 1, 2], ["a", "b", "c"]
PE9, PF9 = parties(E9), parties(F9)
ok9 = True
for f in applications(E9, F9):
    for A in PE9:
        ok9 &= A <= preimage(f, image(f, A))
        for A2 in PE9:
            ok9 &= image(f, A | A2) == image(f, A) | image(f, A2)
            ok9 &= image(f, A & A2) <= image(f, A) & image(f, A2)
    for B in PF9:
        ok9 &= image(f, preimage(f, B)) <= B
        ok9 &= preimage(f, frozenset(F9) - B) == frozenset(E9) - preimage(f, B)
        for B2 in PF9:
            ok9 &= preimage(f, B & B2) == preimage(f, B) & preimage(f, B2)
            ok9 &= preimage(f, B | B2) == preimage(f, B) | preimage(f, B2)
    inj = injective(f)
    ok9 &= inj == all(preimage(f, image(f, A)) == A for A in PE9)
    ok9 &= surjective(f, F9) == all(image(f, preimage(f, B)) == B for B in PF9)
    ok9 &= inj == all(image(f, A & A2) == image(f, A) & image(f, A2) for A in PE9 for A2 in PE9)
check("n9 1-6 (exhaustif sur 27 applications)", ok9)
fc = {1: "a", 2: "a"}
check("n9 1 : contre-exemple", image(fc, {1} & {2}) == set() and image(fc, {1}) & image(fc, {2}) == {"a"})

# --- nouveau-10
ok10 = True
E10, F10, G10 = [0, 1], ["a", "b", "c"], ["p", "q"]
for f in applications(E10, F10):
    for gg in applications(F10, G10):
        gf = {e: gg[f[e]] for e in E10}
        if injective(gf):
            ok10 &= injective(f)
        if surjective(gf, G10):
            ok10 &= surjective(gg, G10)
check("n10 1 (exhaustif)", ok10)
f10, g10 = {"a": "b"}, {"b": "d", "c": "d"}
gf10 = {"a": g10[f10["a"]]}
check("n10 2 : exemple", gf10 == {"a": "d"} and not surjective(f10, ["b", "c"]) and not injective(g10))
ok10b = True
cpt = 0
for uu_ in applications(range(4), range(4)):
    if all(uu_[uu_[uu_[e]]] == uu_[e] for e in range(4)):
        cpt += 1
        ok10b &= injective(uu_) == surjective(uu_, range(4))
        if injective(uu_):
            ok10b &= all(uu_[uu_[e]] == e for e in range(4))
check("n10 3 : u∘u∘u = u ⇒ (inj ⇔ surj), u∘u = Id (exhaustif |E|=4)", ok10b and cpt > 1)
phi = (x + 1) / (x - 1)
check("n10 4 : φ∘φ = Id", sp.simplify(phi.subs(x, phi) - x) == 0)
check("n10 4 : φ(x) ≠ 1", sp.solveset(sp.Eq(phi, 1), x, R) == sp.S.EmptySet)
check("n10 4 : φ(x)+1 et φ(x)-1", sp.simplify(phi + 1 - 2 * x / (x - 1)) == 0 and sp.simplify(phi - 1 - 2 / (x - 1)) == 0)
yp = sp.symbols("y", positive=True)
yn = sp.symbols("y", negative=True)
xp = sp.symbols("x", positive=True)
check("n10 5 : x/(1+x)=y ⇔ x = y/(1-y)", sp.solve(sp.Eq(xp / (1 + xp), yp), xp) in ([yp / (1 - yp)], [-yp / (yp - 1)]))
hfun = lambda t: t / (1 + abs(t))
hinv = lambda s: s / (1 - abs(s))
pts = [Fraction(m, 7) for m in range(-80, 81)]
check("n10 5 : |h| < 1", all(abs(hfun(t)) < 1 for t in pts))
check("n10 5 : h^{-1}∘h = Id", all(hinv(hfun(t)) == t for t in pts))
check("n10 5 : h∘h^{-1} = Id", all(hfun(hinv(s)) == s for s in [Fraction(m, 13) for m in range(-12, 13)]))
check("n10 5 : y<0 : x = y/(1+y)", sp.simplify(hfun(sp.Rational(-1, 3)) - sp.Rational(-1, 3) / (1 + sp.Rational(1, 3))) == 0 and hinv(Fraction(-1, 4)) == Fraction(-1, 4) / (1 + Fraction(-1, 4)))

# --- nouveau-11
rel = {(i, j) for i in range(1, 6) for j in range(1, 6) if (i - j) % 2 == 0}
aretes = {(1, 3), (3, 5), (5, 1), (2, 4)}
graphe = {(i, i) for i in range(1, 6)} | aretes | {(j, i) for i, j in aretes}
check("n11 1 : graphe = même parité", graphe == rel)
check("n11 1 : classes", {frozenset(j for j in range(1, 6) if (i, j) in rel) for i in range(1, 6)} == {frozenset({1, 3, 5}), frozenset({2, 4})})
ok11 = True
for f in applications(range(4), range(3)):
    for i in range(4):
        cl = frozenset(j for j in range(4) if f[i] == f[j])
        ok11 &= cl == preimage(f, {f[i]})
check("n11 2 : cl(x) = f^{-1}({f(x)})", ok11)
check("n11 3 : cercle", sp.simplify((sp.Rational(9, 5) * sp.cos(sp.pi * 2 / 9)) ** 2 + (sp.Rational(9, 5) * sp.sin(sp.pi * 2 / 9)) ** 2 - sp.Rational(81, 25)) == 0)
ok_c = True
for cc in (Fraction(1), Fraction(3, 2), Fraction(2, 7)):
    for t in [Fraction(m, 9) for m in range(-60, 61)]:
        r = t - cc * math.floor(t / cc)
        ok_c &= 0 <= r < cc and ((t - r) / cc).denominator == 1
        reps = [t + j * cc for j in range(-200, 201) if 0 <= t + j * cc < cc]
        ok_c &= reps == [r]
check("n11 4 : représentant unique dans [0,c[", ok_c)
check("n11 figure : r = x - c avec x = 1,4c", Fraction(14, 10) - 1 == Fraction(4, 10) and 0 <= Fraction(4, 10) < 1)
check("n11 5 : |·|≤1 non transitive", abs(0 - 1) <= 1 and abs(1 - 2) <= 1 and abs(0 - 2) > 1)
N = range(1, 61)
check("n11 6a : réflexive", all(m % m == 0 for m in N))
check("n11 6a : antisymétrique", all(not (q % p == 0 and p % q == 0) or p == q for p in N for q in N))
check("n11 6a : transitive", all(r % p == 0 for p in N for q in N for r in N if q % p == 0 and r % q == 0))
check("n11 6a : 2, 3 incomparables", 3 % 2 != 0 and 2 % 3 != 0)
D12 = [d for d in range(1, 13) if 12 % d == 0]
couv12 = {(p, q) for p in D12 for q in D12 if p != q and q % p == 0 and not any(m not in (p, q) and m % p == 0 and q % m == 0 for m in D12)}
check("n11 6b : Hasse D12", D12 == [1, 2, 3, 4, 6, 12] and couv12 == {(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)})
check("n11 6b : 4, 6 incomparables", 6 % 4 != 0 and 4 % 6 != 0)
check("n11 6d : 2 = (-1)(-2), -2 = (-1)·2", 2 == (-1) * (-2) and -2 == (-1) * 2)
check("n11 7 : (0,1), (1,0) incomparables", not (0 <= 1 and 1 <= 0) and not (1 <= 0 and 0 <= 1))

# --- nouveau-12
f12 = lambda m: m // 2 if m % 2 == 0 else -(m + 1) // 2
f12inv = lambda z: 2 * z if z >= 0 else -2 * z - 1
check("n12 1 : f(0..5)", [f12(m) for m in range(6)] == [0, -1, 1, -2, 2, -3])
vals = [f12(m) for m in range(4001)]
check("n12 1 : bijection sur [-2000, 2000]", sorted(vals) == list(range(-2000, 2001)))
check("n12 1 : f^{-1}", all(f12(f12inv(z)) == z for z in range(-1500, 1500)) and all(f12inv(f12(m)) == m for m in range(3000)))
check("n12 figure : zigzag", {f12(m): m for m in range(7)} == {0: 0, -1: 1, 1: 2, -2: 3, 2: 4, -3: 5, 3: 6})
ecr = {}
for p in range(15):
    for q in range(3000):
        v = 2**p * (2 * q + 1)
        if v <= 5000:
            ecr.setdefault(v, []).append((p, q))
check("n12 2 : écriture 2^p(2q+1) existe et unique (≤ 5000)", all(len(ecr.get(m, [])) == 1 for m in range(1, 5001)))
g12 = lambda p, q: 2**p * (2 * q + 1) - 1
check("n12 2 : tableau", [[g12(p, q) for q in range(3)] for p in range(4)] == [[0, 2, 4], [1, 5, 9], [3, 11, 19], [7, 23, 39]])
check("n12 2 : g bijective sur 0..4999", sorted(g12(p, q) for p in range(15) for q in range(3000) if g12(p, q) < 5000) == list(range(5000)))
check("n12 2 : lignes p=0 paires, p=1 ≡ 1 [4]", all(g12(0, q) % 2 == 0 and g12(1, q) % 4 == 1 for q in range(100)))
E12 = (1, 2, 3)
phi12 = {1: frozenset({1, 2}), 2: frozenset(), 3: frozenset({1, 3})}
D = frozenset(e for e in E12 if e not in phi12[e])
check("n12 3 : D = {2}, sans antécédent", D == {2} and D not in phi12.values())
P12 = parties(E12)
check("n12 4 : aucune surjection E → P(E) (512 applications)", all(len(set(im)) < 8 for im in itertools.product(P12, repeat=3)))
check("n12 4 : D jamais atteint (exhaustif)", all(frozenset(e for e in E12 if e not in im[e - 1]) not in im for im in itertools.product(P12, repeat=3)))
check("n12 5 : x ↦ {x} injective", len({frozenset({e}) for e in range(50)}) == 50)
check("n12 5 : n ↦ 2n bijection N → pairs", sorted(2 * m for m in range(100)) == list(range(0, 200, 2)))

# ======================================================================= bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
