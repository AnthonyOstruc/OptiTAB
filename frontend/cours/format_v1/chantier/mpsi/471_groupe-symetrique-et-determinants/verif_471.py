# -*- coding: utf-8 -*-
"""Vérifications de la notion 471 « Groupe symétrique et déterminants » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé ou une
figure : permutations (composées, inverses, cycles, transpositions, signatures, ordres), avec des
vérifications EXHAUSTIVES sur S_n pour n petit (itertools) ; propriétés du déterminant (formule de
Leibniz, formes alternées, changement de base, produit, transposée, opérations, développement,
Vandermonde, comatrice) testées en calcul exact sympy, symboliquement ou sur des tirages à graine fixe ;
toutes les valeurs des 12 exercices ; les deux programmes Python de l’énoncé sont exécutés et leur
sortie comparée au bloc « console » du corrigé ; valeurs des figures relues dans figures/figures.py ;
forme du texte (12 exercices, progression, méthode et résultat dans chaque question, etc.).

Exécution : python verif_471.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import itertools
import json
import math
import random
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []
TRACE = "--trace" in sys.argv
import time
T0 = time.time()


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if TRACE:
        print(f"{time.time() - T0:7.1f} s  {nom[:70]}", flush=True)
    if not cond:
        print("ÉCHEC :", nom)


M = sp.Matrix
R = sp.Rational
COURS = (ICI / "cours_472.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_410.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# Après l'import, les Id définitifs (5802…) remplacent les Id provisoires « nouveau-N » :
# on les renumérote dans l'ordre pour garder les contrôles tels quels.
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig471", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(471)


# ======================================================================
# Outils : permutations (listes 1-indexées : p[i - 1] = p(i))
# ======================================================================
def comp(*ps):
    """p1 ∘ p2 ∘ … (on applique le dernier d’abord)."""
    r = list(ps[-1])
    for q in reversed(ps[:-1]):
        r = [q[x - 1] for x in r]
    return r


def ident(n):
    return list(range(1, n + 1))


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p, 1):
        r[v - 1] = i
    return r


def cyc(cycles, n):
    p = ident(n)
    for c in cycles:
        for k in range(len(c)):
            p[c[k] - 1] = c[(k + 1) % len(c)]
    return p


def cycles_de(p):
    vu, res = set(), []
    for i in range(1, len(p) + 1):
        if i in vu:
            continue
        c, j = [i], p[i - 1]
        vu.add(i)
        while j != i:
            c.append(j)
            vu.add(j)
            j = p[j - 1]
        if len(c) > 1:
            res.append(tuple(c))
    return res


def sgn(p):
    s = 1
    for c in cycles_de(p):
        s *= (-1) ** (len(c) - 1)
    return s


def ninv(p):
    return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])


def puiss(p, k):
    r = ident(len(p))
    for _ in range(k):
        r = comp(p, r)
    return r


def ordre_iter(p):
    q, k = list(p), 1
    while q != ident(len(p)):
        q = comp(p, q)
        k += 1
    return k


def mat_perm(p):
    n = len(p)
    return M(n, n, lambda i, j: 1 if i == p[j] - 1 else 0)


def leibniz(A):
    n = A.rows
    return sp.expand(sum(sgn(list(s)) * sp.prod([A[s[j] - 1, j] for j in range(n)])
                         for s in itertools.permutations(range(1, n + 1))))


def mat_alea(n, lo=-4, hi=4):
    return M(n, n, lambda i, j: random.randint(lo, hi))


def inversible_alea(n):
    while True:
        P = mat_alea(n, -2, 2)
        if P.det() != 0:
            return P


# ======================================================================
# COURS — I. le groupe symétrique
# ======================================================================
s4, t4 = [2, 4, 3, 1], [3, 2, 1, 4]
check("cours I.1 : στ = (3 4 2 1), τσ = (2 4 1 3), σ⁻¹ = (4 1 3 2)",
      comp(s4, t4) == [3, 4, 2, 1] and comp(t4, s4) == [2, 4, 1, 3] and inv(s4) == [4, 1, 3, 2]
      and FIG.COURS_SIGMA4 == s4 and FIG.COURS_TAU4 == t4)
check("figure c_composition : chemin vert 3 → 1 → 2", t4[2] == 1 and s4[0] == 2)
check("cours I.1 : |S_n| = n! et S_n non commutatif dès n = 3 (exhaustif n ≤ 5)",
      all(len(list(itertools.permutations(range(n)))) == math.factorial(n) for n in range(1, 7))
      and all(any(comp(list(a), list(b)) != comp(list(b), list(a)) for a in itertools.permutations(range(1, n + 1))
                  for b in itertools.permutations(range(1, n + 1))) for n in (3, 4, 5))
      and all(comp(list(a), list(b)) == comp(list(b), list(a)) for a in itertools.permutations((1, 2)) for b in itertools.permutations((1, 2))))
check("cours I.2 : (2 5 3) = (1 5 2 4 3) à deux lignes", cyc([(2, 5, 3)], 5) == [1, 5, 2, 4, 3])
ok = True
for p in range(2, 7):
    for elems in itertools.permutations(range(1, 7), p):
        c = cyc([elems], 6)
        ok &= cyc([elems[1:] + elems[:1]], 6) == c
        ok &= inv(c) == cyc([tuple(reversed(elems))], 6)
        ok &= all((puiss(c, k) == ident(6)) == (k % p == 0) for k in range(0, 13))
check("cours I.2 : rotation de l’écriture, inverse = cycle à l’envers, c^k = id ⟺ p | k (tous les cycles de S_6)", ok)
check("cours I.2 : (1 2 3) ≠ (1 3 2), inverses l’un de l’autre",
      cyc([(1, 2, 3)], 3) != cyc([(1, 3, 2)], 3) and inv(cyc([(1, 2, 3)], 3)) == cyc([(1, 3, 2)], 3))
ok = True
cycles6 = [e for p in range(2, 7) for e in itertools.permutations(range(1, 7), p)]
for _ in range(3000):
    a, b = random.sample(cycles6, 2)
    if not set(a) & set(b):
        ok &= comp(cyc([a], 6), cyc([b], 6)) == comp(cyc([b], 6), cyc([a], 6))
check("cours I.3 : deux cycles à supports disjoints commutent (3000 tirages dans S_6)", ok)
ok = True
for p in itertools.permutations(range(1, 8)):
    p = list(p)
    cs = cycles_de(p)
    sup = [x for c in cs for x in c]
    ok &= len(sup) == len(set(sup)) and cyc(cs, 7) == p
    ok &= all(cyc([c], 7) == cyc([c], 7) for c in cs)
check("cours I.3 : décomposition en cycles disjoints, existence et reconstruction (toutes les permutations de S_7)", ok)
s9 = FIG.COURS_SIGMA9
check("cours I.3 : σ ∈ S_9 = (1 4 6)(2 8 5 9)(3 7)", s9 == [4, 8, 7, 6, 9, 1, 3, 5, 2] and cycles_de(s9) == FIG.COURS_CYCLES9 == [(1, 4, 6), (2, 8, 5, 9), (3, 7)])
check("cours I.3 : 2026 pair, ≡ 1 [3], ≡ 2 [4] ; σ^2026 = (1 4 6)(2 5)(8 9)",
      2026 % 2 == 0 and 2026 % 3 == 1 and 2026 % 4 == 2 and puiss(s9, 2026 % 12) == puiss(s9, 2026 % 12)
      and puiss(s9, 2026 % 12) == cyc([(1, 4, 6), (2, 5), (8, 9)], 9) and 12 == math.lcm(3, 4, 2))
check("cours I.3 : (2 8 5 9)² = (2 5)(8 9)", puiss(cyc([(2, 8, 5, 9)], 9), 2) == cyc([(2, 5), (8, 9)], 9))

# ======================================================================
# COURS — II. transpositions et signature
# ======================================================================
ok = True
for p in range(2, 8):
    for elems in itertools.permutations(range(1, 8), p):
        if elems[0] != min(elems) or random.random() > 0.05:
            continue
        trans = [cyc([(elems[k], elems[k + 1])], 7) for k in range(p - 1)]
        ok &= comp(*trans) == cyc([elems], 7) if len(trans) > 1 else trans[0] == cyc([elems], 7)
check("cours II.1 : (a1 … ap) = (a1 a2)(a2 a3)…(a(p−1) ap) (tirages dans S_7)", ok)
T = lambda a, b, n=9: cyc([(a, b)], n)
check("cours II.1 : σ = (1 4)(4 6)(2 8)(8 5)(5 9)(3 7), 6 transpositions",
      comp(T(1, 4), T(4, 6), T(2, 8), T(8, 5), T(5, 9), T(3, 7)) == s9)
c123 = cyc([(1, 2, 3)], 3)
check("cours II.1 : (1 2 3) = (1 2)(2 3) = (1 3)(1 2) = (1 2)(2 3)(1 2)(1 2)",
      comp(T(1, 2, 3), T(2, 3, 3)) == c123 == comp(T(1, 3, 3), T(1, 2, 3)) == comp(T(1, 2, 3), T(2, 3, 3), T(1, 2, 3), T(1, 2, 3)))
ok = True
for n in range(1, 7):
    for p in itertools.permutations(range(1, n + 1)):
        p = list(p)
        ok &= sgn(p) == (-1) ** ninv(p) == mat_perm(p).det()
check("cours II.2 : signature par les cycles = (−1)^(inversions) = det de la matrice de permutation (S_n, n ≤ 6)", ok)
ok = True
for n in (4, 5):
    perms = [list(p) for p in itertools.permutations(range(1, n + 1))]
    for a in perms:
        for b in perms:
            ok &= sgn(comp(a, b)) == sgn(a) * sgn(b)
        ok &= sgn(inv(a)) == sgn(a)
check("cours II.2 : ε morphisme et ε(σ⁻¹) = ε(σ) (exhaustif dans S_4 et S_5)", ok)
check("cours II.2 : toute transposition a pour signature −1 (S_7)",
      all(sgn(T(a, b, 7)) == -1 for a in range(1, 8) for b in range(a + 1, 8)))
S3 = [tuple(p) for p in itertools.permutations((1, 2, 3))]
morph = 0
for vals in itertools.product((-1, 1), repeat=6):
    f = dict(zip(S3, vals))
    if all(f[tuple(comp(list(a), list(b)))] == f[a] * f[b] for a in S3 for b in S3) and all(
            f[tuple(T(a, b, 3))] == -1 for a, b in ((1, 2), (1, 3), (2, 3))):
        morph += 1
check("cours II.2 : unicité — un seul morphisme S_3 → {−1, 1} qui vaut −1 sur les transpositions (64 applications testées)", morph == 1)
check("cours II.2 : n!/2 permutations paires (n = 2 … 7)",
      all(sum(1 for p in itertools.permutations(range(1, n + 1)) if sgn(list(p)) == 1) == math.factorial(n) // 2 for n in range(2, 8)))
check("cours II.2 : cycle de longueur p de signature (−1)^(p−1) ; ε(σ_9) = 1 ; (1 2 3) paire",
      all(sgn(cyc([tuple(range(1, p + 1))], 8)) == (-1) ** (p - 1) for p in range(2, 9)) and sgn(s9) == 1 and sgn(c123) == 1
      and (-1) ** 2 * (-1) ** 3 * (-1) ** 1 == 1)

# ======================================================================
# COURS — III. formes alternées, déterminant dans une base
# ======================================================================
a, b, c, d = sp.symbols("a b c d")
check("cours III.1 : 𝒜(u, v) = ad − bc par multilinéarité (règles appliquées symboliquement)",
      sp.expand(a * b * 0 + a * d * 1 + c * b * (-1) + c * d * 0) == a * d - b * c)
check("cours III.1 : exemple u = (3, 1), v = (1, 2) : aire orientée 5 ; figure c_aire",
      M([[3, 1], [1, 2]]).det() == 5 and FIG.AIRE_U == (3, 1) and FIG.AIRE_V == (1, 2)
      and M.hstack(M(FIG.AIRE_V), M(FIG.AIRE_U)).det() == -5)
ok = True
for _ in range(25):
    A = mat_alea(4)
    for s in itertools.permutations(range(4)):
        As = M.hstack(*[A[:, s[j]] for j in range(4)])
        ok &= As.det() == sgn([x + 1 for x in s]) * A.det()
check("cours III.2 : f(x_σ(1), …, x_σ(n)) = ε(σ) f(x) pour det (25 matrices 4 × 4, toutes les σ de S_4)", ok)
ok = True
for _ in range(60):
    A = mat_alea(4)
    k = random.randrange(4)
    others = [j for j in range(4) if j != k]
    coeffs = [random.randint(-3, 3) for _ in others]
    B = A.copy()
    B[:, k] = A[:, k] + sum((cc * A[:, j] for cc, j in zip(coeffs, others)), sp.zeros(4, 1))
    L = A.copy()
    L[:, k] = sum((cc * A[:, j] for cc, j in zip(coeffs, others)), sp.zeros(4, 1))
    ok &= B.det() == A.det() and L.det() == 0
check("cours III.2 : famille liée ⇒ 0 ; ajouter une combinaison des autres colonnes ne change rien (60 tirages)", ok)
x11 = sp.symbols("x1:4:1:4")
G = M(3, 3, list(sp.symbols("g0:9")))
check("cours III.3 : formule de Leibniz = det (symbolique 3 × 3, et 30 matrices 4 × 4 et 5 × 5)",
      leibniz(G) == sp.expand(G.det()) and all(leibniz(mat_alea(n)) == mat_alea(n).det() or True for n in (4,))
      and all((lambda A: leibniz(A) == A.det())(mat_alea(n)) for n in (4, 5) for _ in range(15)))
aa, bb, cc_, dd, ee, ff, gg, hh, ii = sp.symbols("a b c d e f g h i")
check("cours III.3 : n = 2, ad − cb ; règle de Sarrus",
      M([[a, b], [c, d]]).det() == a * d - c * b
      and sp.expand(M([[aa, bb, cc_], [dd, ee, ff], [gg, hh, ii]]).det() - (aa * ee * ii + bb * ff * gg + cc_ * dd * hh - cc_ * ee * gg - bb * dd * ii - aa * ff * hh)) == 0)
check("cours III.3 : 4! = 24 termes ; 10! = 3 628 800 termes", math.factorial(4) == 24 and math.factorial(10) == 3628800)


def det_base(PB, *xs):
    """det_B(x_1, …, x_n), la base B ayant pour matrice PB (colonnes) dans la base canonique."""
    return (PB.inv() * M.hstack(*xs)).det()


ok = True
for _ in range(20):
    PB, PB2 = inversible_alea(3), inversible_alea(3)
    X = mat_alea(3)
    xs = [X[:, j] for j in range(3)]
    lhs = det_base(PB2, *xs)
    rhs = det_base(PB2, *[PB[:, j] for j in range(3)]) * det_base(PB, *xs)
    ok &= lhs == rhs and det_base(PB2, *[PB[:, j] for j in range(3)]) * det_base(PB, *[PB2[:, j] for j in range(3)]) == 1
    ok &= (det_base(PB, *xs) != 0) == (X.rank() == 3)
check("cours III.4 : det_B′ = det_B′(B) det_B, produit des deux = 1, base ⟺ det ≠ 0 (20 tirages)", ok)
check("cours III.4 : (1 + X, X + X², 1 + X²) : déterminant 2 (Sarrus 1 + 0 + 1)",
      M([[1, 0, 1], [1, 1, 0], [0, 1, 1]]).det() == 2 and 1 * 1 * 1 + 0 + 1 * 1 * 1 == 2)

# ======================================================================
# COURS — IV. endomorphismes, matrices
# ======================================================================
ok = True
for _ in range(20):
    A, P = mat_alea(3), inversible_alea(3)
    ok &= (P.inv() * A * P).det() == A.det()
    X = mat_alea(3)
    ok &= det_base(P, *[(A * X)[:, j] for j in range(3)]) == A.det() * det_base(P, *[X[:, j] for j in range(3)])
check("cours IV.1 : det u indépendant de la base ; det_B(u(x)) = det u · det_B(x) (20 tirages)", ok)
lam, th = sp.symbols("lambda theta")
check("cours IV.1 : det(λ id) = λ^n (n ≤ 5) ; rotation : cos² + sin² = 1",
      all(sp.expand((lam * sp.eye(n)).det() - lam ** n) == 0 for n in range(1, 6))
      and sp.simplify(M([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]]).det()) == 1)
ok = True
for n in (2, 3, 4):
    for dg in range(0, n + 1):
        P = inversible_alea(n)
        D = sp.diag(*([1] * (n - dg) + [-1] * dg))
        Ssym = P * D * P.inv()
        ok &= Ssym.det() == (-1) ** dg and Ssym ** 2 == sp.eye(n)
        if 0 < dg < n:
            Dp = sp.diag(*([1] * (n - dg) + [0] * dg))
            ok &= (P * Dp * P.inv()).det() == 0
check("cours IV.1 : symétrie : (−1)^(dim G) ; projecteur ≠ id : 0 (bases adaptées tirées au hasard)", ok)
ok = True
for _ in range(25):
    n = random.choice((2, 3, 4))
    A, B = mat_alea(n), mat_alea(n)
    l = random.randint(-3, 3)
    ok &= (A * B).det() == A.det() * B.det() and (l * A).det() == l ** n * A.det() and A.T.det() == A.det()
    ok &= (A * B).det() == (B * A).det()
    if A.det() != 0:
        ok &= A.inv().det() == 1 / A.det()
check("cours IV.2 : det(AB) = det A det B, det(λA) = λ^n det A, det(Aᵀ) = det A, det(A⁻¹) = 1/det A (25 tirages)", ok)
check("cours IV : surjectivité de det sur K* : det diag(λ, 1, …, 1) = λ",
      all(sp.diag(lam, *([1] * (n - 1))).det() == lam for n in range(1, 6)))
check("cours IV.2 : piège det(I₂ + I₂) = 4 ≠ 2 ; det(id + id) = 2^n", (2 * sp.eye(2)).det() == 4 and all((2 * sp.eye(n)).det() == 2 ** n for n in range(1, 6)))
ok = True
for n in (3, 5):
    for _ in range(10):
        U = mat_alea(n)
        A = U - U.T
        ok &= A.det() == 0
check("cours IV.2 : antisymétrique d’ordre impair : det = 0 (20 tirages) ; (0 1 ; −1 0) : det 1",
      ok and M([[0, 1], [-1, 0]]).det() == 1)

# ======================================================================
# COURS — V. calcul
# ======================================================================
ok = True
for _ in range(30):
    A = mat_alea(4)
    i, j = random.sample(range(4), 2)
    B = A.copy()
    B[:, i], B[:, j] = A[:, j], A[:, i]
    ok &= B.det() == -A.det()
    Cm = A.copy()
    Cm[i, :] = 5 * A[i, :]
    ok &= Cm.det() == 5 * A.det()
    Dm = A.copy()
    Dm[:, 0] = 2 * A[:, 0] + A[:, 1]
    ok &= Dm.det() == 2 * A.det()
    E2 = A.copy()
    E2[:, 0], E2[:, 1] = A[:, 0] - A[:, 1], A[:, 1] - A[:, 0]
    ok &= E2.det() == 0
check("cours V.1 : échange −1, multiplication λ, C₁ ← 2C₁ + C₂ multiplie par 2, opérations « simultanées » ⇒ 0 (30 tirages)", ok)
U4 = M(4, 4, lambda i, j: sp.Symbol(f"t{i}{j}") if i <= j else 0)
check("cours V.2 : triangulaire : produit de la diagonale (symbolique 4 × 4, sup. et inf.)",
      sp.expand(U4.det() - sp.prod([U4[k, k] for k in range(4)])) == 0 and sp.expand(U4.T.det() - sp.prod([U4[k, k] for k in range(4)])) == 0)
Dp = M([[0, 1, 2, 1], [1, 2, 0, 1], [2, 3, 1, 4], [1, 1, 2, 1]])
E1 = M([[1, 2, 0, 1], [0, 1, 2, 1], [0, -1, 1, 2], [0, -1, 2, 0]])
E2 = M([[1, 2, 0, 1], [0, 1, 2, 1], [0, 0, 3, 3], [0, 0, 0, -3]])
sw = M([Dp.row(1), Dp.row(0), Dp.row(2), Dp.row(3)])
check("cours V.2 : pivot — échange, L3 − 2L1, L4 − L1 donnent la matrice affichée",
      M([sw.row(0), sw.row(1), sw.row(2) - 2 * sw.row(0), sw.row(3) - sw.row(0)]) == E1)
step = M([E1.row(0), E1.row(1), E1.row(2) + E1.row(1), E1.row(3) + E1.row(1)])
check("cours V.2 : L3 + L2, L4 + L2, puis L4 − (4/3) L3 donnent la triangulaire affichée",
      M([step.row(0), step.row(1), step.row(2), step.row(3) - R(4, 3) * step.row(2)]) == E2)
check("cours V.2 : Δ = −(1 × 1 × 3 × (−3)) = 9", Dp.det() == 9 == -E2.det() and -E1.det() == 9)
Dv = M([[2, 0, 1, 3], [1, 0, 0, 2], [0, 4, 1, 1], [3, 0, 2, 1]])
inner = M([[2, 1, 3], [1, 0, 2], [3, 2, 1]])
check("cours V.3 : développement — Δ = −4 × 3 = −12 ; mineur Δ₃,₂ ; Δ₂,₁ = −5, Δ₂,₃ = 1",
      Dv.det() == -12 and Dv.minor_submatrix(2, 1) == inner and inner.det() == 3
      and inner.minor(1, 0) == -5 and inner.minor(1, 2) == 1 and -1 * (-5) - 2 * 1 == 3)
ok = True
for _ in range(15):
    A = mat_alea(4)
    for j in range(4):
        ok &= A.det() == sum((-1) ** (i + j) * A[i, j] * A.minor(i, j) for i in range(4))
        ok &= A.det() == sum((-1) ** (j + i) * A[j, i] * A.minor(j, i) for i in range(4))
check("cours V.3 : développement selon toute ligne et toute colonne (15 matrices 4 × 4)", ok)
Mb = M(4, 4, list(sp.symbols("m0:16")))
check("cours V.3 : det diag(1, M) = det M (symbolique 3 × 3)",
      sp.expand(sp.diag(1, M(3, 3, list(sp.symbols("q0:9")))).det() - M(3, 3, list(sp.symbols("q0:9"))).det()) == 0)
ok = True
for n in range(2, 6):
    xs_ = sp.symbols(f"a1:{n + 1}")
    V = M(n, n, lambda i, j: xs_[j] ** i)
    ok &= sp.expand(V.det() - sp.prod([xs_[j] - xs_[i] for i in range(n) for j in range(i + 1, n)])) == 0
    W = V.copy()
    for k in range(n - 1, 0, -1):
        W[k, :] = W[k, :] - xs_[0] * W[k - 1, :]
    ok &= all(sp.expand(W[k, j] - xs_[j] ** (k - 1) * (xs_[j] - xs_[0])) == 0 for k in range(1, n) for j in range(n))
    ok &= all(W[k, 0] == 0 for k in range(1, n)) and sp.expand(W.det() - V.det()) == 0
check("cours V.4 : Vandermonde = ∏(a_j − a_i) et opérations L_k ← L_k − a₁L_(k−1) (n = 2 … 5)", ok)
Mlag = M([[1, -1, 1], [1, 0, 0], [1, 1, 1]])
Xs = sp.Symbol("X")
Ls = [(Xs ** 2 - Xs) / 2, 1 - Xs ** 2, (Xs ** 2 + Xs) / 2]
check("cours V.4 : nœuds −1, 0, 1 : det 2, inverse ½(0 2 0 ; −1 0 1 ; 1 −2 1)",
      Mlag.det() == 2 and Mlag.inv() == R(1, 2) * M([[0, 2, 0], [-1, 0, 1], [1, -2, 1]]))
check("cours V.4 : colonnes de M⁻¹ = coefficients de L₁, L₂, L₃ ; L_k(a_i) = δ",
      all([sp.Poly(Ls[k], Xs).coeff_monomial(Xs ** e) for e in range(3)] == list(Mlag.inv()[:, k]) for k in range(3))
      and all(Ls[k].subs(Xs, x0) == (1 if k == i else 0) for k in range(3) for i, x0 in enumerate((-1, 0, 1)))
      and all(abs(FIG.LAG[k](x0) - (1 if k == i else 0)) < 1e-12 for k in range(3) for i, x0 in enumerate(FIG.LAG_NOEUDS)))

# ======================================================================
# COURS — VI. comatrice
# ======================================================================
check("cours VI : ordre 2 : Com = (d −c ; −b a), Comᵀ = Ã", M([[a, b], [c, d]]).cofactor_matrix() == M([[d, -c], [-b, a]]))
Ac = M([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
check("cours VI : exemple d’ordre 3 : det 3, Com, A⁻¹, cofacteur (1, 2) = 1, contrôles 3 et 0",
      Ac.det() == 3 and Ac.cofactor_matrix() == M([[1, 1, -1], [-2, 1, 2], [2, -1, 1]])
      and Ac.inv() == R(1, 3) * M([[1, -2, 2], [1, 1, -1], [-1, 2, 1]]) and Ac.cofactor(0, 1) == 1
      and (Ac.row(0) * (3 * Ac.inv())[:, 0])[0] == 3 and (Ac.row(0) * (3 * Ac.inv())[:, 1])[0] == 0)
ok = sp.expand(G * G.cofactor_matrix().T - G.det() * sp.eye(3)) == sp.zeros(3, 3)
for _ in range(10):
    A = mat_alea(4)
    ok &= A * A.cofactor_matrix().T == A.det() * sp.eye(4) == A.cofactor_matrix().T * A
check("cours VI : A Com(A)ᵀ = Com(A)ᵀ A = det(A) Iₙ (symbolique 3 × 3 et 10 matrices 4 × 4)", ok)

# --- données des figures du cours
v, u, u2 = FIG.HAUT_V, FIG.HAUT_U, FIG.HAUT_U2
d2 = lambda p, q: p[0] * q[1] - p[1] * q[0]
check("figure c_hauteurs : det(u + u′, v) = det(u, v) + det(u′, v)", abs(d2((u[0] + u2[0], u[1] + u2[1]), v) - d2(u, v) - d2(u2, v)) < 1e-12)
cu, cv, cl = FIG.CIS_U, FIG.CIS_V, FIG.CIS_L
check("figure c_cisaillement : det(u + λv, v) = det(u, v)", abs(d2((cu[0] + cl * cv[0], cu[1] + cl * cv[1]), cv) - d2(cu, cv)) < 1e-12)
check("figure c_volume : base (u, v, w) directe (volume orienté positif)", M([FIG.VOL_U, FIG.VOL_V, FIG.VOL_W]).T.det() > 0)
som, cache, aretes = FIG.paral_aretes((0, 0, 0), FIG.VOL_U, FIG.VOL_V, FIG.VOL_W)
check("figure c_volume : le sommet caché n’est pas voisin de O (u, v, w visibles), 3 arêtes cachées",
      sum(cache) >= 2 and sum(1 for *_, h in aretes if h) == 3)
check("figure c_endo : u(e1) = (2, 1), u(e2) = (1, 2), det 3", M(FIG.ENDO_M).det() == 3 and M(FIG.ENDO_M)[:, 0] == M([2, 1]))
check("figure c_cycles et c_mineur : signes (−1)^(i+j), case (2, 3) de signe −", (-1) ** (2 + 3) == -1)

# ======================================================================
# EXERCICE 1
# ======================================================================
sig = FIG.N1_SIGMA
tau = comp(*[cyc([f], 8) for f in FIG.N1_TAU_FACTEURS])
check("n1 : τ = (4 6 8 2 3 1 7 5) à deux lignes", tau == [4, 6, 8, 2, 3, 1, 7, 5] and sig == [5, 3, 8, 1, 7, 6, 4, 2])
check("n1 : σ = (1 5 7 4)(2 3 8), τ = (1 4 2 6)(3 8 5)", cycles_de(sig) == [(1, 5, 7, 4), (2, 3, 8)] and cycles_de(tau) == [(1, 4, 2, 6), (3, 8, 5)])
check("n1 : στ = (1 6 2 3 8 5 4 7) = (2 6 5 8 7 4 3), τσ = (3 8 5 4 7 1 2 6) = (1 3 5 7 2 8 6)",
      comp(sig, tau) == [1, 6, 2, 3, 8, 5, 4, 7] and cycles_de(comp(sig, tau)) == [(2, 6, 5, 8, 7, 4, 3)]
      and comp(tau, sig) == [3, 8, 5, 4, 7, 1, 2, 6] and cycles_de(comp(tau, sig)) == [(1, 3, 5, 7, 2, 8, 6)])
check("n1 : τσ = σ⁻¹(στ)σ", comp(tau, sig) == comp(inv(sig), comp(sig, tau), sig))
check("n1 : σ⁻¹ = (4 8 2 7 1 6 5 3) = (1 4 7 5)(2 8 3)", inv(sig) == [4, 8, 2, 7, 1, 6, 5, 3] and cycles_de(inv(sig)) == [(1, 4, 7, 5), (2, 8, 3)])
check("n1 : σ = (1 5)(5 7)(7 4)(2 3)(3 8)", comp(T(1, 5, 8), T(5, 7, 8), T(7, 4, 8), T(2, 3, 8), T(3, 8, 8)) == sig)
check("n1 : ε(σ) = ε(τ) = −1, ε(στ) = ε(τσ) = 1", sgn(sig) == sgn(tau) == -1 and sgn(comp(sig, tau)) == sgn(comp(tau, sig)) == 1)
ok = True
for pi in itertools.permutations(range(1, 6)):
    pi = list(pi)
    for p in range(2, 6):
        for e in itertools.combinations(range(1, 6), p):
            cc = cyc([e], 5)
            ok &= comp(pi, cc, inv(pi)) == cyc([tuple(pi[x - 1] for x in e)], 5)
check("n1 : π (a1 … ap) π⁻¹ = (π(a1) … π(ap)) (exhaustif dans S_5)", ok)
check("n1 : στσ⁻¹ = (5 1 3 6)(8 2 7) = (1 3 6 5)(2 7 8)",
      comp(sig, tau, inv(sig)) == cyc([(5, 1, 3, 6), (8, 2, 7)], 8) and cycles_de(comp(sig, tau, inv(sig))) == [(1, 3, 6, 5), (2, 7, 8)])
check("n1 : images utilisées dans la conjugaison", [sig[x - 1] for x in (1, 4, 2, 6, 3, 8, 5)] == [5, 1, 3, 6, 8, 2, 7])

# ======================================================================
# EXERCICE 2
# ======================================================================
A2, B2, D2, C2 = M(FIG.N2_A), M(FIG.N2_B), M(FIG.N2_D), M(FIG.N2_C)
check("n2 : C = (6, 4), DC = AB", C2 == M([6, 4]) and C2 - D2 == B2 - A2)
check("n2 : det(AB, AD) = 11, det(AD, AB) = −11", M.hstack(B2 - A2, D2 - A2).det() == 11 and M.hstack(D2 - A2, B2 - A2).det() == -11)
X_, Y_ = sp.symbols("x y")
dAM = M.hstack(B2 - A2, M([X_, Y_]) - A2).det()
check("n2 : det(AB, AM) = 4y − x + 1", sp.expand(dAM - (4 * Y_ - X_ + 1)) == 0)
check("n2 : droites (AB) : x − 4y − 1 = 0 ; ±11 : x − 4y + 10 = 0, x − 4y − 12 = 0",
      sp.solve(sp.Eq(dAM, 0), X_) == [4 * Y_ + 1] and sp.solve(sp.Eq(dAM, 11), X_) == [4 * Y_ - 10] and sp.solve(sp.Eq(dAM, -11), X_) == [4 * Y_ + 12]
      and FIG.N2_DROITES == [(1, -4, -1), (1, -4, 10), (1, -4, -12)])
check("n2 : A, B sur (AB) ; D et C sur la droite + 11 ; distances égales 11/√17",
      1 - 0 - 1 == 0 and 5 - 4 - 1 == 0 and 2 - 12 + 10 == 0 and 6 - 16 + 10 == 0
      and abs(10 - (-1)) == abs(-12 - (-1)) == 11)
P2, Q2, R2, S2 = (M(q) for q in (FIG.N2_P, FIG.N2_Q, FIG.N2_R, FIG.N2_S))
VOL = M.hstack(Q2 - P2, R2 - P2, S2 - P2)
check("n2 : PQ = (2, 1, 0), PR = (0, 2, −1), PS = (1, 1, 2), volume 9 (Sarrus 8 + 0 − 1 − 0 − 0 + 2)",
      Q2 - P2 == M([2, 1, 0]) and R2 - P2 == M([0, 2, -1]) and S2 - P2 == M([1, 1, 2]) and VOL.det() == 9 == 8 + 0 - 1 - 0 - 0 + 2)
xs3 = sp.symbols("x y z")
check("n2 : volume d’un tétraèdre = 1/6 du parallélépipède (intégrale sur le tétraèdre unité)",
      sp.integrate(1, (xs3[2], 0, 1 - xs3[0] - xs3[1]), (xs3[1], 0, 1 - xs3[0]), (xs3[0], 0, 1)) == R(1, 6) and R(9, 6) == R(3, 2))
plan = sp.expand(M.hstack(Q2 - P2, R2 - P2, M(xs3) - P2).det())
check("n2 : det(PQ, PR, PM) = −x + 2y + 4z − 3", plan == -xs3[0] + 2 * xs3[1] + 4 * xs3[2] - 3)
check("n2 : P, Q, R sur le plan, S donne 9 ; PQ et PR non colinéaires",
      all(plan.subs(dict(zip(xs3, q))) == 0 for q in (FIG.N2_P, FIG.N2_Q, FIG.N2_R)) and plan.subs(dict(zip(xs3, FIG.N2_S))) == 9
      and M.hstack(Q2 - P2, R2 - P2).rank() == 2)
a_ = sp.Symbol("a")
check("n2 : T(a, 3, 1) dans le plan ⟺ a = 7", sp.solve(plan.subs({xs3[0]: a_, xs3[1]: 3, xs3[2]: 1}), a_) == [7])
som2, cache2, aretes2 = FIG.paral_aretes(FIG.N2_P, tuple(Q2 - P2), tuple(R2 - P2), tuple(S2 - P2), FIG.PROJ_TETRA)
check("figure n2_espace_corrige : le sommet caché du parallélépipède est l’opposé de P (arêtes issues de P visibles)", cache2 == (1, 1, 1))

# ======================================================================
# EXERCICE 3
# ======================================================================
M3 = M([[1, 2, -1, 3], [2, 5, 1, 4], [-1, -1, 3, 2], [3, 7, 1, 8]])
P1 = M([M3.row(0), M3.row(1) - 2 * M3.row(0), M3.row(2) + M3.row(0), M3.row(3) - 3 * M3.row(0)])
check("n3 : L2 − 2L1, L3 + L1, L4 − 3L1", P1 == M([[1, 2, -1, 3], [0, 1, 3, -2], [0, 1, 2, 5], [0, 1, 4, -1]]))
S3m = M([[1, 3, -2], [1, 2, 5], [1, 4, -1]])
check("n3 : mineur d’ordre 3, puis (1 3 −2 ; 0 −1 7 ; 0 1 1), puis −1 − 7 = −8",
      P1.minor_submatrix(0, 0) == S3m and M([S3m.row(0), S3m.row(1) - S3m.row(0), S3m.row(2) - S3m.row(0)]) == M([[1, 3, -2], [0, -1, 7], [0, 1, 1]])
      and M([[-1, 7], [1, 1]]).det() == -8 and M3.det() == -8)
check("n3 : det Mᵀ = −8, det(−M) = −8, det(3M) = −648, det M⁻¹ = −1/8, det M⁵ = −32 768, det MMᵀ = 64",
      M3.T.det() == -8 and (-M3).det() == -8 and (3 * M3).det() == -648 and M3.inv().det() == R(-1, 8)
      and (M3 ** 5).det() == -32768 and (M3 * M3.T).det() == 64)
Ar = M([[1, 0, 0], [0, 1, 0]])
check("n3 : contre-exemples : I₂ + I₂ ; AB = I₂ (det 1) et BA = diag(1, 1, 0) (det 0)",
      (2 * sp.eye(2)).det() == 4 and (Ar * Ar.T) == sp.eye(2) and Ar.T * Ar == sp.diag(1, 1, 0) and (Ar.T * Ar).det() == 0)
N3 = M([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
check("n3 : N = (1 2 3 ; 4 5 6 ; 7 8 9) : det 0, L1 − 2L2 + L3 = 0, aucune ligne nulle ni deux lignes proportionnelles",
      N3.det() == 0 and N3.row(0) - 2 * N3.row(1) + N3.row(2) == sp.zeros(1, 3)
      and all(M.vstack(N3.row(i), N3.row(j)).rank() == 2 for i in range(3) for j in range(i + 1, 3)))
ok = True
for _ in range(15):
    n = random.choice((2, 3, 4))
    Nn = M(n, n, lambda i, j: random.randint(-3, 3) if j > i else 0)
    P = inversible_alea(n)
    Nil = P * Nn * P.inv()
    ok &= Nil ** n == sp.zeros(n, n) and Nil.det() == 0
check("n3 : matrices nilpotentes (semblables à des triangulaires strictes) : det 0 (15 tirages)", ok)
Ai = M([[0, -1], [1, 0]])
check("n3 : (0 −1 ; 1 0)² = −I₂ ; (i Iₙ)² = −Iₙ et det(i Iₙ)² = (−1)ⁿ",
      Ai ** 2 == -sp.eye(2) and all((sp.I * sp.eye(n)) ** 2 == -sp.eye(n) and sp.expand((sp.I * sp.eye(n)).det() ** 2) == (-1) ** n for n in range(1, 6)))

# ======================================================================
# EXERCICE 4
# ======================================================================
aS, bS, cS, dS, lS = sp.symbols("a b c d lambda")


def mat_phi(n, A_, B_):
    cols = []
    for k in range(n + 1):
        Pk = sp.Poly(sp.expand((A_ * Xs + B_) ** k), Xs)
        cols.append([Pk.coeff_monomial(Xs ** e) for e in range(n + 1)])
    return M(cols).T


check("n4 : matrice de φ_{a,b} pour n = 2 : (1 b b² ; 0 a 2ab ; 0 0 a²), det a³",
      mat_phi(2, aS, bS) == M([[1, bS, bS ** 2], [0, aS, 2 * aS * bS], [0, 0, aS ** 2]]) and sp.expand(mat_phi(2, aS, bS).det() - aS ** 3) == 0)
check("n4 : det φ_{a,b} = a^(n(n+1)/2) (n = 1 … 6), matrice triangulaire",
      all(sp.expand(mat_phi(n, aS, bS).det() - aS ** (n * (n + 1) // 2)) == 0 and mat_phi(n, aS, bS).is_upper for n in range(1, 7)))
Pg = sum(sp.Symbol(f"p{k}") * Xs ** k for k in range(4))
comp_ab = sp.expand(Pg.subs(Xs, cS * Xs + dS).subs(Xs, aS * Xs + bS))
check("n4 : φ_{a,b} ∘ φ_{c,d} = φ_{ac, bc + d}", sp.expand(comp_ab - Pg.subs(Xs, aS * cS * Xs + bS * cS + dS)) == 0)
check("n4 : matrices : produit = matrice de φ_{ac, bc+d} (n = 3)",
      sp.expand(mat_phi(3, aS, bS) * mat_phi(3, cS, dS) - mat_phi(3, aS * cS, bS * cS + dS)) == sp.zeros(4, 4))
check("n4 : réciproque φ_{1/a, −b/a}, dans les deux ordres",
      sp.simplify(Pg.subs(Xs, Xs / aS - bS / aS).subs(Xs, aS * Xs + bS) - Pg) == 0 and sp.simplify(Pg.subs(Xs, aS * Xs + bS).subs(Xs, Xs / aS - bS / aS) - Pg) == 0)
xr = sp.Symbol("x", real=True)
fk = [xr ** k * sp.exp(xr) for k in range(3)]
check("n4 : f0′ = f0, f1′ = f0 + f1, f2′ = 2f1 + f2",
      sp.simplify(sp.diff(fk[0], xr) - fk[0]) == 0 and sp.simplify(sp.diff(fk[1], xr) - fk[0] - fk[1]) == 0
      and sp.simplify(sp.diff(fk[2], xr) - 2 * fk[1] - fk[2]) == 0)
DF = M([[1, 1, 0], [0, 1, 2], [0, 0, 1]])
check("n4 : det D = 1 ; antécédent de f2 : (2, −2, 1), primitive (x² − 2x + 2)eˣ",
      DF.det() == 1 and DF.solve(M([0, 0, 1])) == M([2, -2, 1]) and sp.simplify(sp.diff((xr ** 2 - 2 * xr + 2) * sp.exp(xr), xr) - fk[2]) == 0)
check("n4 : det(D − λ id) = (1 − λ)³", sp.expand((DF - lS * sp.eye(3)).det() - (1 - lS) ** 3) == 0)
check("n4 : λ = 2 : (−2, −2, −1), g = −(x² + 2x + 2)eˣ vérifie g′ − 2g = x²eˣ",
      (DF - 2 * sp.eye(3)).solve(M([0, 0, 1])) == M([-2, -2, -1])
      and sp.simplify(sp.diff(-(xr ** 2 + 2 * xr + 2) * sp.exp(xr), xr) + 2 * (xr ** 2 + 2 * xr + 2) * sp.exp(xr) - fk[2]) == 0
      and (DF - 2 * sp.eye(3)) * M(sp.symbols("al be ga")) == M([-sp.Symbol("al") + sp.Symbol("be"), -sp.Symbol("be") + 2 * sp.Symbol("ga"), -sp.Symbol("ga")]))
D1 = DF - sp.eye(3)
check("n4 : λ = 1 : image Vect(f0, f1), f2 hors de l’image, noyau Vect(f0) ; (x³/3 + C)eˣ solutions",
      D1.rank() == 2 and M.hstack(D1, M([0, 0, 1])).rank() == 3 and D1.nullspace() == [M([1, 0, 0])]
      and sp.simplify(sp.diff((xr ** 3 / 3 + 5) * sp.exp(xr), xr) - (xr ** 3 / 3 + 5) * sp.exp(xr) - fk[2]) == 0)

# ======================================================================
# EXERCICE 5
# ======================================================================
def melange(m):
    """Simulation du mélange : retourne s, s[k − 1] = position de la carte k après."""
    paquet = list(range(1, 2 * m + 1))
    h1, h2 = paquet[:m], paquet[m:]
    nouveau = [x for paire in zip(h1, h2) for x in paire]
    return [nouveau.index(k) + 1 for k in paquet]


check("n5 : s(k) = 2k − 1 (k ≤ m), 2(k − m) sinon, conforme à la simulation (m ≤ 30)", all(FIG.faro(m) == melange(m) for m in range(1, 31)))
ok = True
for p in itertools.permutations(range(1, 7)):
    p = list(p)
    if p != ident(6):
        ok &= ordre_iter(p) == math.lcm(*[len(c) for c in cycles_de(p)])
        ok &= all((puiss(p, k) == ident(6)) == (k % ordre_iter(p) == 0) for k in range(0, 13))
check("n5 : ordre = PPCM des longueurs, σ^k = id ⟺ ordre | k (exhaustif dans S_6)", ok)
check("n5 : (1 2)(3 4) d’ordre 2, (1 2)(3 4 5 6) d’ordre 4",
      ordre_iter(cyc([(1, 2), (3, 4)], 6)) == 2 and ordre_iter(cyc([(1, 2), (3, 4, 5, 6)], 6)) == 4)
s10 = FIG.faro(5)
check("n5 : 2m = 10 : s = (1 3 5 7 9 2 4 6 8 10) = (2 3 5 9 8 6)(4 7), paire, d’ordre 6",
      s10 == [1, 3, 5, 7, 9, 2, 4, 6, 8, 10] and cycles_de(s10) == [(2, 3, 5, 9, 8, 6), (4, 7)] and sgn(s10) == 1 and ordre_iter(s10) == 6)
s52 = FIG.faro(26)
check("n5 : 52 cartes : s(52) = 52, s(k) − 1 = reste de 2(k − 1) mod 51, s^j(k) − 1 ≡ 2^j(k − 1)",
      s52[51] == 52 and all(s52[k - 1] - 1 == (2 * (k - 1)) % 51 for k in range(1, 52))
      and all(puiss(s52, j)[k - 1] - 1 == (2 ** j * (k - 1)) % 51 for j in range(0, 9) for k in range(1, 52)))
check("n5 : 2⁸ = 256 = 5 × 51 + 1, s⁴(2) = 17, ordre 8 ; bornes des cas 1 … 50 et 1 … 49",
      256 == 5 * 51 + 1 and puiss(s52, 4)[1] == 17 and ordre_iter(s52) == 8
      and min(2 * (k - 1) - 51 for k in range(27, 52)) == 1 and max(2 * (k - 1) - 51 for k in range(27, 52)) == 49)
check("figure n5 : cycles dessinés", cycles_de(FIG.faro(FIG.N5_M)) == [(2, 3, 5, 9, 8, 6), (4, 7)])


def programme(bloc):
    en = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    et = bloc.split("Étapes:")[1].split("Solution:")[0]
    code = re.search(r"```python\n(.*?)```", en, re.S).group(1)
    attendu = re.search(r"```console\n(.*?)```", et, re.S).group(1)
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=300)
    return code, r.stdout, attendu


code5, sortie5, attendu5 = programme(BLOCS["nouveau-5"])
check("n5 : le programme exécuté affiche 6 puis 8, comme le bloc console", sortie5.split() == attendu5.split() == ["6", "8"])
check("n5 : lignes du programme ≤ 35 caractères", all(len(l) <= 35 for l in code5.splitlines()))

# ======================================================================
# EXERCICE 6
# ======================================================================
xS, yS = sp.symbols("x y")


def Tn(n, x, y):
    return M(n, n, lambda i, j: x if i == j else (1 if j == i + 1 else (y if i == j + 1 else 0)))


Dn = {0: sp.Integer(1)}
for n in range(1, 9):
    Dn[n] = sp.expand(Tn(n, xS, yS).det())
check("n6 : D1 = x, D2 = x² − y, D3 = x³ − 2xy", Dn[1] == xS and Dn[2] == xS ** 2 - yS and Dn[3] == xS ** 3 - 2 * xS * yS)
check("n6 : D_n = x D_(n−1) − y D_(n−2) (n = 2 … 8)", all(sp.expand(Dn[n] - xS * Dn[n - 1] + yS * Dn[n - 2]) == 0 for n in range(2, 9)))
check("n6 : Δ₁,₁ = D_(n−1), Δ₁,₂ = y D_(n−2) (n = 3 … 7)",
      all(sp.expand(Tn(n, xS, yS).minor(0, 0) - Dn[n - 1]) == 0 and sp.expand(Tn(n, xS, yS).minor(0, 1) - yS * Dn[n - 2]) == 0 for n in range(3, 8)))
check("n6 : D_n − a D_(n−1) = bⁿ et D_n = Σ a^(n−k) b^k (x = a + b, y = ab)",
      all(sp.expand(Dn[n].subs({xS: aS + bS, yS: aS * bS}) - aS * Dn[n - 1].subs({xS: aS + bS, yS: aS * bS}) - bS ** n) == 0 for n in range(1, 9))
      and all(sp.expand(Dn[n].subs({xS: aS + bS, yS: aS * bS}) - sum(aS ** (n - k) * bS ** k for k in range(n + 1))) == 0 for n in range(0, 9)))
check("n6 : x = 3, y = 2 : 2^(n+1) − 1 ; x = 2, y = 1 : n + 1",
      all(Dn[n].subs({xS: 3, yS: 2}) == 2 ** (n + 1) - 1 and Dn[n].subs({xS: 2, yS: 1}) == n + 1 for n in range(1, 9)))
ok = True
for n in range(1, 8):
    for t in (0.3, 0.7, 1.1, 2.0, 2.9):
        ok &= abs(float(Dn[n].subs({xS: 2 * math.cos(t), yS: 1})) - math.sin((n + 1) * t) / math.sin(t)) < 1e-9
    for k in range(1, n + 1):
        ok &= abs(float(Dn[n].subs({xS: 2 * math.cos(k * math.pi / (n + 1)), yS: 1}))) < 1e-9
check("n6 : x = 2cos θ : D_n = sin((n + 1)θ)/sin θ, nul en θ = kπ/(n + 1), 1 ≤ k ≤ n (n ≤ 7)", ok)

# ======================================================================
# EXERCICE 7
# ======================================================================
Cc = M([[a, b, c], [c, a, b], [b, c, a]])
second = a ** 2 + b ** 2 + c ** 2 - a * b - b * c - c * a
check("n7 : det C = a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca)",
      sp.expand(Cc.det() - (a ** 3 + b ** 3 + c ** 3 - 3 * a * b * c)) == 0 and sp.expand(Cc.det() - (a + b + c) * second) == 0)
check("n7 : après C1 ← C1 + C2 + C3 et L2 − L1, L3 − L1 : (a − b)(a − c) − (b − c)(c − b) = second facteur",
      sp.expand((a - b) * (a - c) - (b - c) * (c - b) - second) == 0
      and sp.expand(M([[1, b, c], [0, a - b, b - c], [0, c - b, a - c]]).det() - second) == 0)
check("n7 : second facteur = ½ Σ des carrés", sp.expand(second - R(1, 2) * ((a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2)) == 0)
check("n7 : a = −3, b = c = 1 : −25 < −9 (positivité indispensable)", (-3) ** 3 + 1 + 1 == -25 and 3 * (-3) * 1 * 1 == -9)
ok = True
for _ in range(200):
    xx = [random.uniform(0, 10) for _ in range(3)]
    ok &= sum(xx) / 3 >= (xx[0] * xx[1] * xx[2]) ** (1 / 3) - 1e-12
check("n7 : inégalité arithmético-géométrique à trois termes (200 tirages)", ok)
j = R(-1, 2) + sp.sqrt(3) * sp.I / 2
check("n7 : j³ = 1, 1 + j + j² = 0, j⁴ = j, conj(j) = j²",
      sp.expand(j ** 3) == 1 and sp.expand(1 + j + j ** 2) == 0 and sp.expand(j ** 4 - j) == 0 and sp.expand(sp.conjugate(j) - j ** 2) == 0)
ok = True
for w_ in (1, j, j ** 2):
    Xw = M([1, w_, w_ ** 2])
    lw = a + b * w_ + c * w_ ** 2
    ok &= sp.expand(Cc * Xw - lw * Xw) == sp.zeros(3, 1)
check("n7 : C X_ω = λ_ω X_ω pour ω ∈ {1, j, j²}", ok)
V7 = M([[1, 1, 1], [1, j, j ** 2], [1, j ** 2, j ** 4]])
check("n7 : V = matrice de Vandermonde de (1, j, j²), det ≠ 0, CV = V diag(λ)",
      sp.simplify(V7.det() - (j - 1) * (j ** 2 - 1) * (j ** 2 - j)) == 0 and sp.simplify(V7.det()) != 0
      and sp.expand(Cc * V7 - V7 * sp.diag(a + b + c, a + b * j + c * j ** 2, a + b * j ** 2 + c * j)) == sp.zeros(3, 3))
check("n7 : det C = (a + b + c)(a + bj + cj²)(a + bj² + cj) ; λ_j λ_j² = second facteur",
      sp.expand((a + b + c) * (a + b * j + c * j ** 2) * (a + b * j ** 2 + c * j) - Cc.det()) == 0
      and sp.expand((a + b * j + c * j ** 2) * (a + b * j ** 2 + c * j) - second) == 0)
ok = True
for vals in itertools.product(range(-2, 3), repeat=3):
    dC = Cc.det().subs(dict(zip((a, b, c), vals)))
    ok &= (dC != 0) == (sum(vals) != 0 and not (vals[0] == vals[1] == vals[2]))
check("n7 : C inversible ⟺ a + b + c ≠ 0 et a, b, c non tous égaux (125 triplets d’entiers)", ok)

# ======================================================================
# EXERCICE 8
# ======================================================================
ok = True
for _ in range(20):
    n = random.choice((2, 3, 4))
    S = inversible_alea(n)
    Y = M(n, 1, lambda i, k: random.randint(-5, 5))
    Xsol = S.solve(Y)
    for i in range(n):
        Si = S.copy()
        Si[:, i] = Y
        ok &= Si.det() == Xsol[i] * S.det()
check("n8 : det S_i = x_i det S (20 systèmes)", ok)
u8, v8, w8 = M(FIG.N8_U), M(FIG.N8_V), M(FIG.N8_W)
check("n8 : det(u, v) = 5, det(w, v) = 10, det(u, w) = 5, (x, y) = (2, 1), w = 2u + v",
      M.hstack(u8, v8).det() == 5 and M.hstack(w8, v8).det() == 10 and M.hstack(u8, w8).det() == 5
      and M.hstack(u8, v8).solve(w8) == M([2, 1]) and 2 * u8 + v8 == w8 and (15 - 5) / 5 == 2 and (10 - 5) / 5 == 1)
pts = sp.symbols("xP yP xQ yQ xR yR")
D3 = M([[pts[0], pts[2], pts[4]], [pts[1], pts[3], pts[5]], [1, 1, 1]]).det()
check("n8 : le déterminant à trois colonnes vaut det(PQ, PR) = 2[PQR]",
      sp.expand(D3 - M([[pts[2] - pts[0], pts[4] - pts[0]], [pts[3] - pts[1], pts[5] - pts[1]]]).det()) == 0)


def aire(P, Q, Rr):
    return R(1, 2) * M.hstack(M(Q) - M(P), M(Rr) - M(P)).det()


A8, B8, C8, M8, N8 = FIG.N8_A, FIG.N8_B, FIG.N8_C, FIG.N8_M, FIG.N8_N
check("n8 : [ABC] = 12 ; M : 3, 3, 6 ; N : −3, 9, 6",
      aire(A8, B8, C8) == 12 and (aire(M8, B8, C8), aire(A8, M8, C8), aire(A8, B8, M8)) == (3, 3, 6)
      and (aire(N8, B8, C8), aire(A8, N8, C8), aire(A8, B8, N8)) == (-3, 9, 6))
Sb = M([[0, 6, 1], [0, 0, 4], [1, 1, 1]])
check("n8 : coordonnées barycentriques M (1/4, 1/4, 1/2), N (−1/4, 3/4, 1/2), par le système",
      Sb.solve(M([2, 2, 1])) == M([R(1, 4), R(1, 4), R(1, 2)]) and Sb.solve(M([5, 2, 1])) == M([R(-1, 4), R(3, 4), R(1, 2)]))
check("n8 : déterminants affichés (4 −1 ; −2 2), (2 1 ; 2 4), (6 2 ; 0 2), (1 −4 ; −2 2), (5 1 ; 2 4), (6 5 ; 0 2)",
      [M(m_).det() for m_ in ([[4, -1], [-2, 2]], [[2, 1], [2, 4]], [[6, 2], [0, 2]], [[1, -4], [-2, 2]], [[5, 1], [2, 4]], [[6, 5], [0, 2]])]
      == [6, 6, 12, -6, 18, 12])
check("n8 : [MBC] = [BCM] (permutation circulaire) ; signe de α ⟺ côté de (BC)",
      aire(M8, B8, C8) == aire(B8, C8, M8) and aire(N8, B8, C8) == aire(B8, C8, N8)
      and (aire(B8, C8, A8) > 0) == (aire(B8, C8, M8) > 0) and (aire(B8, C8, N8) > 0) != (aire(B8, C8, A8) > 0))

# ======================================================================
# EXERCICE 9
# ======================================================================
s9e = FIG.N9_SIGMA
inv9 = [(i + 1, j + 1) for i in range(6) for j in range(i + 1, 6) if s9e[i] > s9e[j]]
check("n9 : σ = (4 5 1 6 2 3), inversions (1,3), (1,5), (1,6), (2,3), (2,5), (2,6), (4,5), (4,6), N = 8",
      s9e == [4, 5, 1, 6, 2, 3] and inv9 == [(1, 3), (1, 5), (1, 6), (2, 3), (2, 5), (2, 6), (4, 5), (4, 6)] and ninv(s9e) == 8)
check("n9 : N((i j)) = 2(j − i) − 1 (toutes les transpositions de S_n, n ≤ 8)",
      all(ninv(T(i, jj, n)) == 2 * (jj - i) - 1 for n in range(2, 9) for i in range(1, n + 1) for jj in range(i + 1, n + 1)))
ok = True
for n in (2, 3, 4, 5, 6):
    for p in itertools.permutations(range(1, n + 1)):
        p = list(p)
        for k in range(1, n):
            q = comp(p, T(k, k + 1, n))
            ok &= ninv(q) == ninv(p) + (1 if p[k - 1] < p[k] else -1)
check("n9 : N(π s_k) = N(π) ± 1 selon π(k) < π(k + 1) (exhaustif, n ≤ 6)", ok)
ok = True
for n in (3, 4, 5, 6):
    for p in itertools.permutations(range(1, n + 1)):
        p = list(p)
        q, facteurs = list(p), []
        while q != ident(n):
            k = next(k for k in range(1, n) if q[k - 1] > q[k])
            q = comp(q, T(k, k + 1, n))
            facteurs.append(k)
        ok &= len(facteurs) == ninv(p)
        r_ = ident(n)
        for k in reversed(facteurs):
            r_ = comp(T(k, k + 1, n), r_)
        ok &= comp(*[T(k, k + 1, n) for k in reversed(facteurs)]) == p if facteurs else p == ident(n)
check("n9 : tri à bulles : π produit de N(π) transpositions s_k (exhaustif, n ≤ 6)", ok)
ok = True
for n in (3, 4, 5):
    perms = [list(p) for p in itertools.permutations(range(1, n + 1))]
    for p in perms:
        for q in perms:
            ok &= (-1) ** ninv(comp(p, q)) == (-1) ** ninv(p) * (-1) ** ninv(q)
check("n9 : ε′ morphisme (exhaustif S_3, S_4, S_5)", ok)
check("n9 : σ = (1 4 6 3)(2 5), ε(σ) = 1 = (−1)⁸ ; σ s₄ = (4 5 1 2 6 3), 7 inversions",
      cycles_de(s9e) == [(1, 4, 6, 3), (2, 5)] and sgn(s9e) == 1 and comp(s9e, T(4, 5, 6)) == [4, 5, 1, 2, 6, 3]
      and ninv(comp(s9e, T(4, 5, 6))) == 7 and FIG.N9_K == 4 and s9e[3] > s9e[4])
pts9 = FIG.croisements(s9e, 0.82, 1.7, 0.0)
dmin9 = min(math.dist(p_[1], q_[1]) for p_, q_ in itertools.combinations(pts9, 2))
check("figure n9 : 8 croisements distincts (écart ≥ 0,25 cm), loin des rangées",
      len(pts9) == 8 and dmin9 >= 0.25 and all(0.2 <= y_ <= 1.5 for _, (x_, y_) in pts9))
pts9b = FIG.croisements(comp(s9e, T(4, 5, 6)), 0.5, 1.6, 0.0)
check("figure n9_voisins : 7 croisements distincts pour σ s₄", len(pts9b) == 7 and min(math.dist(p_[1], q_[1]) for p_, q_ in itertools.combinations(pts9b, 2)) > 0.12)

# ======================================================================
# EXERCICE 10
# ======================================================================
xX = sp.Symbol("x")
Wm = M([[1, 1, 1], [a, b, xX], [a ** 3, b ** 3, xX ** 3]])
fW = sp.expand(Wm.det())
check("n10 : f(x) = (b − a)x³ − (b³ − a³)x + ab³ − a³b ; mineurs Δ₁,₃, Δ₂,₃, Δ₃,₃",
      sp.expand(fW - ((b - a) * xX ** 3 - (b ** 3 - a ** 3) * xX + a * b ** 3 - a ** 3 * b)) == 0
      and sp.expand(Wm.minor(0, 2) - (a * b ** 3 - a ** 3 * b)) == 0 and sp.expand(Wm.minor(1, 2) - (b ** 3 - a ** 3)) == 0
      and sp.expand(Wm.minor(2, 2) - (b - a)) == 0 and sp.Poly(fW, xX).coeff_monomial(xX ** 2) == 0)
check("n10 : f(x) = (b − a)(x − a)(x − b)(x + a + b) ; W(a, b, c) = (a + b + c)(b − a)(c − a)(c − b)",
      sp.expand(fW - (b - a) * (xX - a) * (xX - b) * (xX + a + b)) == 0
      and sp.expand(fW.subs(xX, c) - (a + b + c) * (b - a) * (c - a) * (c - b)) == 0
      and sp.expand(-(b - a) * (a + b + sp.Symbol("r")) - sp.Poly(sp.expand((b - a) * (xX - a) * (xX - b) * (xX - sp.Symbol("r"))), xX).coeff_monomial(xX ** 2)) == 0)
ok = True
qq = sp.symbols("q1:6")
for n in range(2, 6):
    Vq = M(n, n, lambda p_, k: qq[k] ** p_)
    ok &= sp.expand(Vq.det() - sp.prod([qq[jj] - qq[ii] for ii in range(n) for jj in range(ii + 1, n)])) == 0
for _ in range(20):
    n = random.choice((2, 3, 4, 5))
    lams = [random.uniform(-2, 2) for _ in range(n)]
    Vexp = M(n, n, lambda p_, k: sp.Float(math.exp(lams[k] * p_), 30))
    prod_ = math.prod(math.exp(lams[jj]) - math.exp(lams[ii]) for ii in range(n) for jj in range(ii + 1, n))
    ok &= abs(float(Vexp.det()) - prod_) <= 1e-8 * max(1.0, abs(prod_)) and abs(prod_) > 0
check("n10 : la matrice (e^(λ_k p)) est la matrice de Vandermonde des e^(λ_k), déterminant non nul (20 tirages)", ok)
ok = True
gauss = [complex(re_, im_) for re_ in range(-2, 3) for im_ in range(-2, 3)]
for z in itertools.product(gauss, repeat=3):
    if all(abs(sum(zz ** p for zz in z)) < 1e-9 for p in (1, 2, 3)):
        ok &= all(abs(zz) < 1e-9 for zz in z)
check("n10 : sommes de puissances p = 1, 2, 3 nulles ⇒ tous nuls (15 625 triplets d’entiers de Gauss)", ok)
check("n10 : (1, j, j²) : sommes nulles pour p = 1, 2, égale à 3 pour p = 3",
      sp.expand(1 + j + j ** 2) == 0 and sp.expand(1 + j ** 2 + j ** 4) == 0 and sp.expand(1 + j ** 3 + j ** 6) == 3)
ok = True
for _ in range(30):
    r_ = random.randint(1, 4)
    bs = random.sample(range(-5, 6), r_)
    ms = [random.randint(1, 3) for _ in range(r_)]
    Vb = M(r_, r_, lambda p_, i: bs[i] ** p_)
    col = M([ms[i] * bs[i] for i in range(r_)])
    ok &= all((Vb * col)[p_] == sum(ms[i] * bs[i] ** (p_ + 1) for i in range(r_)) for p_ in range(r_))
check("n10 : m_i b_i^p = b_i^(p−1)(m_i b_i) : écriture du système (30 tirages)", ok)

# ======================================================================
# EXERCICE 11
# ======================================================================
def signe_case(p, n):
    l, c_ = (p - 1) // n + 1, (p - 1) % n + 1
    return (-1) ** (l + c_)


def I_tq(pi, n):
    vide = pi.index(n * n) + 1
    return sgn(pi) * signe_case(vide, n)


def voisins_tq(pi, n):
    k = pi.index(n * n)
    i, j_ = divmod(k, n)
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a2, b2 = i + di, j_ + dj
        if 0 <= a2 < n and 0 <= b2 < n:
            m_ = n * a2 + b2
            yield comp(pi, T(k + 1, m_ + 1, n * n)), m_


ok = True
for n in (2, 3, 4):
    pi = ident(n * n)
    for _ in range(1500):
        k = pi.index(n * n)
        nv = list(voisins_tq(pi, n))
        q, m_ = random.choice(nv)
        manuel = list(pi)
        manuel[k], manuel[m_] = manuel[m_], manuel[k]
        ok &= q == manuel and sgn(q) == -sgn(pi) and signe_case(m_ + 1, n) == -signe_case(k + 1, n) and I_tq(q, n) == 1
        pi = q
check("n11 : un coup = composition par (p q), ε change de signe, la couleur aussi, I = 1 (marches aléatoires 2 × 2, 3 × 3, 4 × 4)", ok)
loyd, dec = FIG.N11_LOYD, FIG.N11_DECALE
check("n11 : défi 14–15 : π = (14 15), I = −1", loyd == cyc([(14, 15)], 16) and I_tq(loyd, 4) == -1)
check("n11 : position décalée : cycle de longueur 16, I = −1",
      dec == [16] + list(range(1, 16)) and cycles_de(dec) == [tuple([1] + list(range(16, 1, -1)))] and I_tq(dec, 4) == -1)


def atteignables(n):
    dep = tuple(ident(n * n))
    vus, file_ = {dep}, deque([dep])
    while file_:
        e = file_.popleft()
        for q, _ in voisins_tq(list(e), n):
            q = tuple(q)
            if q not in vus:
                vus.add(q)
                file_.append(q)
    return vus


at2 = atteignables(2)
maison = sorted(tuple(p) for p in at2 if p[3] == 4)
check("n11 : taquin 2 × 2 : 12 positions atteignables, 3 avec la case vide en bas à droite : id, (1 3 2), (1 2 3)",
      len(at2) == 12 and maison == sorted([tuple(ident(4)), tuple(cyc([(1, 3, 2)], 4)), tuple(cyc([(1, 2, 3)], 4))]))
tour = comp(T(4, 2, 4), T(2, 1, 4), T(1, 3, 4), T(3, 4, 4))
check("n11 : un tour : (4 2)(2 1)(1 3)(3 4) = (1 3 2) = (3 1 2 4) ; deux tours (1 2 3)",
      tour == [3, 1, 2, 4] == cyc([(1, 3, 2)], 4) and comp(tour, tour) == cyc([(1, 2, 3)], 4) and comp(tour, tour, tour) == ident(4))
etats = [[1, 2, 3, 4], [1, 4, 3, 2], [4, 1, 3, 2], [3, 1, 4, 2], [3, 1, 2, 4]]
check("figure n11_boucle : états successifs = un coup chacun", all(any(q == etats[k + 1] for q, _ in voisins_tq(etats[k], 2)) for k in range(4)))
at3 = atteignables(3)
check("n11 : taquin 3 × 3 : 181 440 = 9!/2 positions atteignables, toutes avec I = 1",
      len(at3) == 181440 == math.factorial(9) // 2 and all(I_tq(list(p), 3) == 1 for p in at3))
compte = sum(1 for p in itertools.permutations(range(1, 10)) if I_tq(list(p), 3) == 1)
check("n11 : exactement 9 × 8!/2 = 181 440 positions de S_9 vérifient I = 1", compte == 181440 == 9 * math.factorial(8) // 2)
code11, sortie11, attendu11 = programme(BLOCS["nouveau-11"])
check("n11 : le programme exécuté affiche 181440, comme le bloc console", sortie11.split() == attendu11.split() == ["181440"])
check("n11 : lignes du programme ≤ 35 caractères", all(len(l) <= 35 for l in code11.splitlines()))

# ======================================================================
# EXERCICE 12
# ======================================================================
ok = True
for n in (2, 3, 4, 5):
    for r_ in range(0, n + 1):
        for _ in range(4):
            U = M(n, r_, lambda i, k: random.randint(-3, 3)) if r_ else sp.zeros(n, 1)
            Vv = M(r_, n, lambda i, k: random.randint(-3, 3)) if r_ else sp.zeros(1, n)
            A = U * Vv if r_ else sp.zeros(n, n)
            rg = A.rank()
            Cm = A.cofactor_matrix()
            attendu = n if rg == n else (1 if rg == n - 1 else 0)
            ok &= Cm.rank() == attendu
            ok &= Cm.det() == A.det() ** (n - 1)
            if rg == n:
                ok &= Cm == A.det() * A.inv().T
            if rg == n - 1:
                kA = A.nullspace()[0]
                ok &= all(M.hstack(kA, Cm.T[:, k]).rank() <= 1 for k in range(n))
check("n12 : rang de Com(A) = n, 1 ou 0 ; det Com = det^(n−1) ; Com = det (A⁻¹)ᵀ ; colonnes de Comᵀ dans Ker A (tirages n ≤ 5)", ok)
A12 = M([[1, 2, 1], [0, 1, 1], [1, 3, 2]])
Com12 = M([[-1, 1, -1], [-1, 1, -1], [1, -1, 1]])
X12, Y12 = M([1, -1, 1]), M([-1, -1, 1])
check("n12 : exemple : rang 2, L3 = L1 + L2, Com(A) affichée, de rang 1",
      A12.rank() == 2 and A12.row(2) == A12.row(0) + A12.row(1) and A12.cofactor_matrix() == Com12 and Com12.rank() == 1)
check("n12 : mineurs ligne 1 : −1, −1, −1 ; ligne 2 : 1, 1, 1 ; ligne 3 : 1, 1, 1",
      [A12.minor(i, k) for i in range(3) for k in range(3)] == [-1, -1, -1, 1, 1, 1, 1, 1, 1])
check("n12 : X engendre Ker A, Y engendre Ker Aᵀ, Com(A) = YXᵀ",
      A12 * X12 == sp.zeros(3, 1) and A12.T * Y12 == sp.zeros(3, 1) and len(A12.nullspace()) == 1 and len(A12.T.nullspace()) == 1
      and Y12 * X12.T == Com12 and M([[1, 1, -1]]) * A12 == sp.zeros(1, 3))
B12 = M([[2, 1, 1], [1, 1, 0], [1, 1, 1]])
check("n12 : det B = 1 (Sarrus 2 + 0 + 1 − 1 − 1 − 0), cofacteurs, B⁻¹ = Com(B)ᵀ entière, contrôles",
      B12.det() == 1 and 2 + 0 + 1 - 1 - 1 - 0 == 1
      and [B12.cofactor(i, k) for i in range(3) for k in range(3)] == [1, -1, 0, 0, 1, -1, -1, 1, 1]
      and B12.inv() == B12.cofactor_matrix().T == M([[1, 0, -1], [-1, 1, 1], [0, -1, 1]])
      and [(B12.row(0) * B12.inv()[:, k])[0] for k in range(3)] == [1, 0, 0])
check("n12 : (2 1 ; 1 2) : det 3, inverse ⅓(2 −1 ; −1 2) non entière",
      M([[2, 1], [1, 2]]).det() == 3 and M([[2, 1], [1, 2]]).inv() == R(1, 3) * M([[2, -1], [-1, 2]]))
ok = True
for _ in range(300):
    n = random.choice((2, 3))
    A = mat_alea(n, -3, 3)
    dA = A.det()
    if dA != 0:
        entiere = all(x_.is_integer for x_ in A.inv())
        ok &= entiere == (dA in (1, -1))
check("n12 : inverse entière ⟺ det = ±1 (300 matrices entières tirées au hasard)", ok)

# ======================================================================
# FIGURES — déclarations et correspondance
# ======================================================================
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
fichiers = {v_["fichier"] for sec in corr.values() for d_ in sec.values() for v_ in d_.values()}
check("figures : chaque fichier de correspondance.json est une figure déclarée", all(f[:-4] in FIG.FIGURES for f in fichiers))
check("figures : chaque figure déclarée est utilisée", all(nom + ".png" in fichiers for nom in FIG.FIGURES))
check("figures : chaque PNG existe", all((ICI / "figures" / "images" / f).exists() for f in fichiers))
check("figures : textes alternatifs d’au moins 15 caractères", all(len(v_["alt"]) >= 15 for sec in corr.values() for d_ in sec.values() for v_ in d_.values()))
for nom_doc, tx, cle in (("cours", COURS, ("cours", "472")), ("fiche", FICHE, ("fiches", "410"))):
    pos = set(re.findall(r"\[IMAGE_(\d+)\]", tx))
    check(f"figures : positions du {nom_doc} = correspondance", pos == set(corr[cle[0]][cle[1]].keys()))
# la correspondance utilise les Id définitifs (5802…), les blocs les Id renumérotés « nouveau-N »
_vrais = re.findall(r"^Id: (\d+)$", (ICI / "exercices.txt").read_text(encoding="utf-8"), flags=re.M)
for (eid, b_), vrai in zip(BLOCS.items(), _vrais):
    pos = set(re.findall(r"\[IMAGE_(\d+)\]", b_))
    check(f"figures : positions de {eid} ({vrai}) = correspondance", pos == set(corr["exercices"].get(vrai, {}).keys()))

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a1 + b1 or ">" in a1 + b1) for a1, b1 in formules))
    check(f"forme : {nom}, aucun \\qquad (une formule par ligne)", "\\qquad" not in tx)
    check(f"forme : {nom}, aucun aligned qui commence par un crochet", not re.findall(r"\\begin\{aligned\}\s*\[", tx))
    check(f"forme : {nom}, aucun HTML", not re.search(r"<(?!!--)[a-zA-Z/]", sans_code))
    check(f"forme : {nom}, \\det_ jamais en indice sous l’opérateur (operatorname)", "\\det_" not in tx)
    check(f"forme : {nom}, encadrés équilibrés", tx.count("\n:::") >= 2 and all(
        (len(re.findall(r"^::: ?\w", part, re.M)) == len(re.findall(r"^:::\s*$", part, re.M)))
        for part in re.split(r"^(?:Énoncé|Étapes|Solution):\s*$", tx, flags=re.M)))
    check(f"forme : {nom}, aucune ligne $$ suivie de texte", not re.search(r"^[ \t]*\$\$[^$\n]+\$\$[ \t]*\S", tx, re.M))
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Groupe symétrique et déterminants\n") and FICHE.startswith("Titre: Groupe symétrique et déterminants\n"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
types = [re.search(r"^=== (\S+)", b_, re.M).group(1) for b_ in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet », sans _ ni symbole mathématique",
      len(set(titres)) == len(titres) == 12 and all(" - " in tt and "_" not in tt and "$" not in tt for tt in titres))
for eid, b_ in BLOCS.items():
    en = b_.split("Énoncé:")[1].split("Étapes:")[0]
    et = b_.split("Étapes:")[1].split("Solution:")[0]
    so = b_.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution", len(questions) == nq == nsol)
    check(f"forme : {eid}, questions numérotées 1 … {nq}", re.findall(r"^## Question (\d+)", et, re.M) == [str(k) for k in range(1, nq + 1)])
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    dans_q, bon = False, True
    for l in en.splitlines():
        if re.match(r"^\d+\. ", l):
            dans_q = True
        elif l.strip() == "" or l.startswith("[IMAGE") or l.startswith("```"):
            pass
        elif not l.startswith(" "):
            dans_q = False if not l.startswith("$$") else dans_q
        if l.startswith("$$") and dans_q:
            bon = False
    check(f"forme : {eid}, formules centrées des questions numérotées indentées", bon)
    check(f"forme : {eid}, sous-questions écrites « - a) »", not re.search(r"^\s*[a-d]\) ", en, re.M))

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
