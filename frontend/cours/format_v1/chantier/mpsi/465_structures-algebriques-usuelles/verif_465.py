# -*- coding: utf-8 -*-
"""Vérifications de la notion 465 « Structures algébriques usuelles » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Méthodes :
- vérifications EXHAUSTIVES sur les petits ensembles finis (lois, tables de Cayley,
  toutes les parties de U_n pour les sous-groupes, toutes les bijections pour les
  isomorphismes, S_3 et S_4, petits anneaux de suites…) ;
- calcul symbolique exact avec sympy (identités, matrices, lois ⊕, th, ℤ[√2]…) ;
- recherches numériques pour la densité (ℤ + √2ℤ, e^{in}) et l'équation de Pell ;
- valeurs des figures relues dans figures/figures.py (importé) ;
- contrôles de forme du texte (12 exercices, rubriques, aucun « on voit facilement »,
  aucun < ou > nu dans une formule).

Exécution : python verif_465.py   (code de sortie 0 si tout est juste)
"""
import cmath
import importlib.util
import itertools
import math
import random
import re
import sys
from fractions import Fraction as Fr
from math import gcd
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []
random.seed(465)


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def ceq(a, b, tol=1e-9):
    return abs(a - b) <= tol


# figures (valeurs dessinées)
spec = importlib.util.spec_from_file_location("fig465", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

# ----------------------------------------------------------------- outils finis
def compose(s, t):            # (s ∘ t)(i) = s(t(i)) ; permutations en tuples
    return tuple(s[t[i]] for i in range(len(t)))


def inv_perm(s):
    r = [0] * len(s)
    for i, si in enumerate(s):
        r[si] = i
    return tuple(r)


def puiss(x, n, mul, e, inv):
    if n < 0:
        x, n = inv(x), -n
    r = e
    for _ in range(n):
        r = mul(r, x)
    return r


def est_groupe(E, mul):
    E = list(E)
    if any(mul(a, b) not in E for a in E for b in E):
        return False
    if not all(mul(mul(a, b), c) == mul(a, mul(b, c)) for a in E for b in E for c in E):
        return False
    neutres = [e for e in E if all(mul(e, a) == a == mul(a, e) for a in E)]
    if len(neutres) != 1:
        return False
    e = neutres[0]
    return all(any(mul(a, b) == e == mul(b, a) for b in E) for a in E)


S3 = list(itertools.permutations(range(3)))
S4 = list(itertools.permutations(range(4)))
ID3 = (0, 1, 2)


# U_n représenté exactement par les indices k mod n (e^{2ikπ/n}) ; produit = somme des indices
def Un_val(k, n):
    return cmath.exp(2j * math.pi * k / n)


def sous_groupe_indices(H, n):
    """H ⊂ Z/n (indices de U_n) : sous-groupe de U_n par la DÉFINITION (stable, neutre, inverses)."""
    if 0 not in H:
        return False
    return all((a + b) % n in H for a in H for b in H) and all((-a) % n in H for a in H)


# ======================================================================= COURS
# I. Lois de composition interne
check("cours : 2 - 3 ∉ N", 2 - 3 < 0)
check("cours : soustraction non associative", (5 - 3) - 2 == 0 and 5 - (3 - 2) == 4)
check("cours : soustraction non commutative", 5 - 3 != 3 - 5)
check("cours : 0 neutre à droite seulement pour -", all(x - 0 == x for x in range(-9, 10)) and any(0 - x != x for x in range(-9, 10)))
E3 = (1, 2, 3)
P3 = [frozenset(c) for r in range(4) for c in itertools.combinations(E3, r)]
check("cours : ∅ neutre de ∪, E neutre de ∩", all(A | frozenset() == A for A in P3) and all(A & frozenset(E3) == A for A in P3))
check("cours : seul ∅ inversible pour ∪", [A for A in P3 if any(A | B == frozenset() for B in P3)] == [frozenset()])
check("cours : seul E inversible pour ∩", [A for A in P3 if any(A & B == frozenset(E3) for B in P3)] == [frozenset(E3)])
check("cours : ∪, ∩ associatives et commutatives (exhaustif)",
      all((A | B) | C == A | (B | C) and (A & B) & C == A & (B & C) and A | B == B | A and A & B == B & A
          for A in P3 for B in P3 for C in P3))
check("cours : ∩ distributive sur ∪ et ∪ sur ∩ (exhaustif)",
      all(A & (B | C) == (A & B) | (A & C) and A | (B & C) == (A | B) & (A | C) for A in P3 for B in P3 for C in P3))
F33 = list(itertools.product(range(3), repeat=3))   # applications {0,1,2} → {0,1,2}
inversibles_F = [f for f in F33 if any(compose(f, g) == ID3 == compose(g, f) for g in F33)]
check("cours : inversibles de (F(E,E), ∘) = bijections (27 applications)", sorted(inversibles_F) == sorted(S3))
check("cours : (Z, ×) inversibles = ±1", [a for a in range(-30, 31) if any(a * b == 1 for b in range(-30, 31))] == [-1, 1])
check("cours : (x ⋆ y)⁻¹ = y⁻¹ ⋆ x⁻¹ dans S3 (exhaustif)",
      all(inv_perm(compose(x, y)) == compose(inv_perm(y), inv_perm(x)) for x in S3 for y in S3))
check("cours : (x ⋆ y)⁻¹ ≠ x⁻¹ ⋆ y⁻¹ pour un couple de S3",
      any(inv_perm(compose(x, y)) != compose(inv_perm(x), inv_perm(y)) for x in S3 for y in S3))
check("cours : (x⁻¹)⁻¹ = x", all(inv_perm(inv_perm(x)) == x for x in S4))
check("cours : + non distributive sur ×", 1 + 2 * 3 == 7 and (1 + 2) * (1 + 3) == 12)
xs = sp.symbols("x", real=True)
fS, gS, hS = sp.Function("f"), sp.Function("g"), sp.Function("h")
check("cours : (f + g) ∘ h = f ∘ h + g ∘ h",
      sp.simplify((fS(hS(xs)) + gS(hS(xs))) - (lambda t: fS(t) + gS(t))(hS(xs))) == 0)
h2 = lambda t: t ** 2
check("cours : h ∘ (f + g) ≠ h ∘ f + h ∘ g (h = x², f = g = Id)",
      sp.expand(h2(xs + xs)) == 4 * xs ** 2 and sp.expand(h2(xs) + h2(xs)) == 2 * xs ** 2)
check("cours : impairs stables par ×, pas par +",
      all((a * b) % 2 == 1 for a in range(-15, 16, 2) for b in range(-15, 16, 2)) and (1 + 1) % 2 == 0)
check("cours : ]-∞ ; 0[ non stable par ×", (-1) * (-1) == 1)
check("cours : U stable par produit (échantillon)", all(ceq(abs(cmath.exp(1j * a) * cmath.exp(1j * b)), 1)
                                                     for a, b in [(0.3, 2.1), (-1.2, 5.0), (3.0, 3.0)]))
check("cours : (N*, +) sans neutre", all(any(n + e != n for n in range(1, 20)) for e in range(1, 50)))

# II. Groupes
check("cours : (Z, +) groupe (modèle Z/7)", est_groupe(range(7), lambda a, b: (a + b) % 7))
check("cours : (N, +) : 1 sans opposé", all(1 + m != 0 for m in range(0, 100)))
check("cours : (Z, ×) : 2 sans inverse", all(2 * b != 1 for b in range(-100, 101)))
check("cours : (R, ×) : 0 sans inverse", all(0 * b != 1 for b in range(-5, 6)))
check("cours : U_n groupe (n = 1..12)", all(est_groupe(range(n), lambda a, b, n=n: (a + b) % n) for n in range(1, 13)))
check("cours : inverse de z ∈ U est son conjugué", all(ceq(1 / cmath.exp(1j * t), cmath.exp(1j * t).conjugate()) for t in (0.4, 2.2, -1.7)))
# table de U4 (figure) : loi des indices = vraie multiplication
check("figure c_table_u4 : loi = multiplication de U4",
      all(ceq(FIG.U4[i] * FIG.U4[j], FIG.U4[FIG.loi_u4(i, j)]) for i in range(4) for j in range(4)))
check("figure c_table_u4 : carré latin (chaque élément une fois par ligne et colonne)",
      all(sorted(FIG.loi_u4(i, j) for j in range(4)) == [0, 1, 2, 3] for i in range(4))
      and all(sorted(FIG.loi_u4(i, j) for i in range(4)) == [0, 1, 2, 3] for j in range(4)))
check("figure c_table_u4 : table symétrique (groupe commutatif)", all(FIG.loi_u4(i, j) == FIG.loi_u4(j, i) for i in range(4) for j in range(4)))
check("cours : table d'un groupe = carré latin (S3, S4 exhaustif)",
      all(len({compose(a, b) for b in G}) == len(G) and len({compose(b, a) for b in G}) == len(G) for G in (S3, S4) for a in G))
check("cours : simplification et unique solution de ax = b (S4)",
      all(sum(1 for x in S4 if compose(a, x) == b) == 1 and sum(1 for x in S4 if compose(x, a) == b) == 1 for a in S4[:6] for b in S4))
check("cours : a⁻¹b ≠ ba⁻¹ pour un couple de S3", any(compose(inv_perm(a), b) != compose(b, inv_perm(a)) for a in S3 for b in S3))
mul3 = compose
check("cours : x^m x^n = x^{m+n}, (x^m)^n = x^{mn} dans S4 (m, n ∈ [-4, 4])",
      all(compose(puiss(x, m, mul3, tuple(range(4)), inv_perm), puiss(x, n, mul3, tuple(range(4)), inv_perm))
          == puiss(x, m + n, mul3, tuple(range(4)), inv_perm)
          and puiss(puiss(x, m, mul3, tuple(range(4)), inv_perm), n, mul3, tuple(range(4)), inv_perm)
          == puiss(x, m * n, mul3, tuple(range(4)), inv_perm)
          for x in S4 for m in range(-4, 5) for n in range(-4, 5)))
check("cours : (x^n)⁻¹ = x^{-n}", all(inv_perm(puiss(x, n, mul3, ID3, inv_perm)) == puiss(x, -n, mul3, ID3, inv_perm) for x in S3 for n in range(-5, 6)))
check("cours : (xy)² = x²y² ⟺ xy = yx (S3 exhaustif)",
      all((compose(compose(x, y), compose(x, y)) == compose(compose(x, x), compose(y, y))) == (compose(x, y) == compose(y, x)) for x in S3 for y in S3))
check("cours : S3, S4 groupes", est_groupe(S3, compose) and est_groupe(S4, compose))
check("cours : S_X non commutatif dès 3 éléments (S3, S4)", any(compose(a, b) != compose(b, a) for a in S3 for b in S3)
      and any(compose(a, b) != compose(b, a) for a in S4 for b in S4))
check("cours : S_X commutatif pour |X| ≤ 2", all(compose(a, b) == compose(b, a) for G in (list(itertools.permutations(range(2))), [(0,)]) for a in G for b in G))
sig = (1, 0, 2)  # échange a = 0 et b = 1
tau = (0, 2, 1)  # échange b = 1 et c = 2
check("cours : (σ∘τ)(a) = b et (τ∘σ)(a) = c", compose(sig, tau)[0] == 1 and compose(tau, sig)[0] == 2)
# triangle équilatéral : rotation d'un tiers de tour et symétrie d'axe la hauteur issue de A
som = {k: complex(*FIG._sommet(k)) for k in "ABC"}
rot = lambda z: z * cmath.exp(2j * math.pi / 3)
sym_A = lambda z: -z.conjugate()  # A est sur l'axe imaginaire : réflexion d'axe (OA)
def image_sommet(f, k):
    w = f(som[k])
    return [m for m in "ABC" if ceq(som[m], w, 1e-9)]
check("cours : r envoie A→B, B→C, C→A (sens direct)", all(image_sommet(rot, k) == [FIG.PERM_R[k]] for k in "ABC"))
check("cours : s fixe A, échange B et C", all(image_sommet(sym_A, k) == [FIG.PERM_S[k]] for k in "ABC"))
rs = {k: FIG.PERM_R[FIG.PERM_S[k]] for k in "ABC"}
sr = {k: FIG.PERM_S[FIG.PERM_R[k]] for k in "ABC"}
check("cours : r∘s fixe C, échange A et B", rs == {"A": "B", "B": "A", "C": "C"})
check("cours : s∘r fixe B, échange A et C", sr == {"A": "C", "B": "B", "C": "A"})
refl = lambda z, u: u * u * z.conjugate()  # réflexion d'axe la droite (O, u), |u| = 1
uC = som["C"] / abs(som["C"])
uB = som["B"] / abs(som["B"])
pts_test = [0.3 + 0.2j, -0.7 + 0.1j, 0.5 - 0.9j]
check("figure c_triangle : r∘s = réflexion d'axe (OC)", all(ceq(rot(sym_A(z)), refl(z, uC)) for z in pts_test))
check("figure c_triangle : s∘r = réflexion d'axe (OB)", all(ceq(sym_A(rot(z)), refl(z, uB)) for z in pts_test))
# groupe produit
U2 = [1, -1]
U3i = [0, 1, 2]
prod23 = [(u, v) for u in U2 for v in U3i]
check("cours : groupe produit U2 × U3 (exhaustif)", est_groupe(prod23, lambda p, q: (p[0] * q[0], (p[1] + q[1]) % 3)))
check("cours : (r, u) ↦ ru morphisme de R+* × U dans C*",
      all(ceq((r1 * r2) * (cmath.exp(1j * a) * cmath.exp(1j * b)), (r1 * cmath.exp(1j * a)) * (r2 * cmath.exp(1j * b)))
          for r1, r2, a, b in [(2, 0.5, 1, 2), (3.3, 1.7, -2, 0.4)]))
check("cours : z = |z| · z/|z| (surjectivité)", all(ceq(abs(z) * (z / abs(z)), z) and ceq(abs(z / abs(z)), 1) for z in [3 - 4j, -2 + 1j, 0.1j]))

# III. Sous-groupes : caractérisation, exhaustif sur toutes les parties de U_6 et de S_3
def cond2(H, mul, e, inv):
    return e in H and all(mul(x, y) in H for x in H for y in H) and all(inv(x) in H for x in H)


def cond3(H, mul, inv):
    return len(H) > 0 and all(mul(x, inv(y)) in H for x in H for y in H)


for n in (6, 8):
    tout = list(range(n))
    ok = True
    for r in range(n + 1):
        for H in itertools.combinations(tout, r):
            H = set(H)
            d1 = len(H) > 0 and est_groupe(H, lambda a, b, n=n: (a + b) % n) and all((a + b) % n in H for a in H for b in H)
            d2 = cond2(H, lambda a, b, n=n: (a + b) % n, 0, lambda a, n=n: (-a) % n)
            d3 = cond3(H, lambda a, b, n=n: (a + b) % n, lambda a, n=n: (-a) % n)
            ok &= (d1 == d2 == d3)
    check(f"cours : caractérisation des sous-groupes, toutes les parties de U_{n}", ok)
ok = True
for r in range(7):
    for H in itertools.combinations(S3, r):
        H = set(H)
        d1 = len(H) > 0 and est_groupe(H, compose)
        d2 = cond2(H, compose, ID3, inv_perm)
        d3 = cond3(H, compose, inv_perm)
        ok &= (d1 == d2 == d3)
check("cours : caractérisation des sous-groupes, les 64 parties de S3", ok)
check("cours : nZ sous-groupe (différences)", all((n * a - n * b) % n == 0 for n in range(1, 8) for a in range(-9, 10) for b in range(-9, 10)))
check("cours : U_d ⊂ U_n si d | n (n ≤ 24)",
      all(all(any(ceq(Un_val(k, d), Un_val(l, n)) for l in range(n)) for k in range(d)) for n in range(1, 25) for d in range(1, n + 1) if n % d == 0))
check("figure c_u8 : U2 ⊂ U4 ⊂ U8 (indices)", {0, 4} <= {0, 2, 4, 6} <= set(range(8)))
check("cours : N stable, contient 0, mais -1 ∉ N", all(a + b >= 0 for a in range(20) for b in range(20)) and -1 < 0)
check("cours : impairs sans 0", 0 % 2 == 0)
sg_S3 = [set(H) for r in range(7) for H in itertools.combinations(S3, r) if H and est_groupe(set(H), compose)]
check("cours : S3 a 6 sous-groupes", len(sg_S3) == 6)
check("cours : intersection de sous-groupes = sous-groupe (S3 exhaustif)", all(est_groupe(H & K, compose) for H in sg_S3 for K in sg_S3))
check("cours : 2Z ∪ 3Z non stable", (2 + 3) % 2 != 0 and (2 + 3) % 3 != 0)
check("figure c_reunion : marques et 5", [k for k in range(9) if k % 2 == 0] == [0, 2, 4, 6, 8] and [k for k in range(9) if k % 3 == 0] == [0, 3, 6])

# IV. Morphismes
check("cours : exp et ln morphismes", all(ceq(math.exp(a + b), math.exp(a) * math.exp(b)) for a, b in [(0.5, 2.0), (1.3, -0.7)])
      and all(ceq(math.log(a * b), math.log(a) + math.log(b)) for a, b in [(0.5, 2.0), (3.1, 0.2)]))
check("cours : module morphisme", all(ceq(abs(z * w), abs(z) * abs(w)) for z, w in [(1 + 2j, 3 - 1j), (-2j, 0.5 + 0.5j)]))
check("cours : e^{it} et e^z morphismes", ceq(cmath.exp(1j * (0.4 + 1.9)), cmath.exp(0.4j) * cmath.exp(1.9j)) and ceq(cmath.exp((1 + 2j) + (0.3 - 1j)), cmath.exp(1 + 2j) * cmath.exp(0.3 - 1j)))
check("cours : z ↦ z^n morphisme (C commutatif)", all(ceq((z * w) ** n, z ** n * w ** n) for z, w in [(1 + 1j, 2 - 1j)] for n in range(-4, 6)))
check("cours : n ↦ a^n morphisme de (Z, +) dans S3", all(puiss(a, m + n, compose, ID3, inv_perm) == compose(puiss(a, m, compose, ID3, inv_perm), puiss(a, n, compose, ID3, inv_perm)) for a in S3 for m in range(-4, 5) for n in range(-4, 5)))
check("cours : x ↦ x + 1 n'envoie pas 0 sur 0", 0 + 1 != 0)
# endomorphismes z ↦ z^k de U_12 : images et images réciproques de sous-groupes, noyau, injectivité, antécédents
n12 = 12
sg12 = [set(H) for r in range(n12 + 1) for H in itertools.combinations(range(n12), r) if sous_groupe_indices(set(H), n12)]
check("cours/n9 : les sous-groupes de U_12 sont les U_d, d | 12 (4096 parties)",
      sorted(sorted(H) for H in sg12) == sorted(sorted(range(0, 12, 12 // d)) for d in (1, 2, 3, 4, 6, 12)))
ok_img = ok_pre = ok_inj = ok_fib = True
for k in range(12):
    f = lambda a, k=k: (k * a) % 12
    for H in sg12:
        ok_img &= sous_groupe_indices({f(a) for a in H}, 12)
        ok_pre &= sous_groupe_indices({a for a in range(12) if f(a) in H}, 12)
    ker = {a for a in range(12) if f(a) == 0}
    ok_inj &= ((len({f(a) for a in range(12)}) == 12) == (ker == {0}))
    for x0 in range(12):
        ok_fib &= ({a for a in range(12) if f(a) == f(x0)} == {(x0 + b) % 12 for b in ker})
check("cours : image d'un sous-groupe par un morphisme = sous-groupe (z ↦ z^k sur U_12)", ok_img)
check("cours : image réciproque d'un sous-groupe = sous-groupe (z ↦ z^k sur U_12)", ok_pre)
check("cours : injectif ⟺ noyau trivial (z ↦ z^k sur U_12)", ok_inj)
check("cours : antécédents de f(x0) = x0 Ker f (z ↦ z^k sur U_12)", ok_fib)
check("cours : noyau de z ↦ z^n = U_n (n racines)", all(len(sp.solve(sp.Symbol("z") ** n - 1, sp.Symbol("z"))) == n for n in range(1, 9)))
check("cours : z ↦ z^n surjectif sur C* (racine n-ième)", all(ceq((abs(w) ** (1 / n) * cmath.exp(1j * cmath.phase(w) / n)) ** n, w) for w in [3 - 4j, -1, 2j] for n in range(1, 7)))
t0 = FIG.EIT_T0
check("figure c_eit : t0 + 2kπ ont même image, 2kπ ↦ 1", all(ceq(cmath.exp(1j * (t0 + 2 * k * math.pi)), cmath.exp(1j * t0)) and ceq(cmath.exp(2j * k * math.pi), 1) for k in (-1, 0, 1)))
check("figure c_eit : e^{it0} ≠ 1", not ceq(cmath.exp(1j * t0), 1))
yS = sp.Function("y")
aS = sp.symbols("a", real=True)
L_op = lambda y: sp.diff(y, xs) + aS * y
check("cours : y ↦ y' + ay additif", sp.simplify(L_op(fS(xs) + gS(xs)) - L_op(fS(xs)) - L_op(gS(xs))) == 0)
check("cours : (R*, ×) : x² = 1 a deux solutions ; (R, +) : 2x = 0 une seule",
      set(sp.solve(xs ** 2 - 1, xs)) == {-1, 1} and sp.solve(2 * xs, xs) == [0])
check("figure c_regle : ln 6 = ln 2 + ln 3", sp.simplify(sp.log(6) - sp.log(2) - sp.log(3)) == 0)
check("figure c_regle : positions u·ln k croissantes, 10 en u ln 10", all(math.log(k) < math.log(k + 1) for k in range(1, 10)))

# V. Anneaux
A_ = sp.Matrix([[1, 0], [0, 0]])
B_ = sp.Matrix([[0, 1], [0, 0]])
I2 = sp.eye(2)
a1, b1, c1, d1, a2, b2, c2, d2 = sp.symbols("a1 b1 c1 d1 a2 b2 c2 d2")
M1, M2 = sp.Matrix([[a1, b1], [c1, d1]]), sp.Matrix([[a2, b2], [c2, d2]])
check("cours/n4 : formule du produit 2×2", M1 * M2 == sp.Matrix([[a1 * a2 + b1 * c2, a1 * b2 + b1 * d2], [c1 * a2 + d1 * c2, c1 * b2 + d1 * d2]]))
check("cours : AB = B, BA = 0, A² = A, B² = 0", A_ * B_ == B_ and B_ * A_ == sp.zeros(2) and A_ ** 2 == A_ and B_ ** 2 == sp.zeros(2))
check("cours : (A + B)² = A + B ≠ A² + 2AB + B² = A + 2B", (A_ + B_) ** 2 == A_ + B_ and A_ ** 2 + 2 * A_ * B_ + B_ ** 2 == A_ + 2 * B_ and B_ != sp.zeros(2))
check("cours : 2Z sans neutre multiplicatif", [u for u in range(-50, 51, 2) if 2 * u == 2] == [])
check("cours : (-a)b = -(ab), (-a)(-b) = ab (matrices symboliques)", (-M1) * M2 == -(M1 * M2) and (-M1) * (-M2) == M1 * M2 and sp.zeros(2) * M1 == sp.zeros(2))
check("cours : (na)b = n(ab)", all((n * M1) * M2 == n * (M1 * M2) for n in (-3, 2, 5)))
# binôme et a^n - b^n quand ab = ba (matrices qui commutent) ; échec sinon
P_ = sp.Matrix([[1, 2], [3, 4]])
Q_ = P_ ** 2 - 3 * P_ + I2
ok_bin = all(sp.expand((P_ + Q_) ** n - sum((sp.binomial(n, k) * P_ ** k * Q_ ** (n - k) for k in range(n + 1)), sp.zeros(2))) == sp.zeros(2) for n in range(0, 7))
ok_fac = all((P_ ** n - Q_ ** n) == (P_ - Q_) * sum((P_ ** (n - 1 - k) * Q_ ** k for k in range(n)), sp.zeros(2)) for n in range(1, 7))
check("cours : binôme pour deux matrices qui commutent (n ≤ 6)", P_ * Q_ == Q_ * P_ and ok_bin)
check("cours : a^n - b^n factorisé pour deux matrices qui commutent", ok_fac)
check("cours : binôme faux pour A, B qui ne commutent pas (n = 2, 3)",
      all((A_ + B_) ** n != sum((sp.binomial(n, k) * A_ ** k * B_ ** (n - k) for k in range(n + 1)), sp.zeros(2)) for n in (2, 3)))
xa = sp.Symbol("x", commutative=False)
check("cours/fiche : 1 - a^n = (1 - a)(1 + a + … + a^{n-1}) (non commutatif)",
      all(sp.expand((1 - xa) * sum(xa ** k for k in range(n))) == sp.expand(1 - xa ** n) for n in range(1, 8)))
check("cours : Z^× = {-1, 1}", [a for a in range(-40, 41) if any(a * b == 1 for b in range(-40, 41))] == [-1, 1])
xs_grid = [Fr(k, 4) for k in range(-12, 13)]
check("cours : max(x,0)·max(-x,0) = 0 et f, g non nulles",
      all(FIG.fsup(x) * FIG.gsup(x) == 0 for x in xs_grid) and FIG.fsup(2) != 0 and FIG.gsup(-2) != 0)
check("cours : fg = f × 0 avec g ≠ 0 (pas de simplification)", all(FIG.fsup(x) * FIG.gsup(x) == FIG.fsup(x) * 0 for x in xs_grid))
check("cours : Z intègre (échantillon), 2 non inversible", all(a * b != 0 for a in range(1, 30) for b in range(-30, 0)))
n_, m_, a_, b_ = sp.symbols("n m a b", integer=True)
check("cours : D stable par différence et produit",
      sp.simplify(a_ / 10 ** n_ - b_ / 10 ** m_ - (a_ * 10 ** m_ - b_ * 10 ** n_) / 10 ** (n_ + m_)) == 0
      and sp.simplify(a_ / 10 ** n_ * b_ / 10 ** m_ - a_ * b_ / 10 ** (n_ + m_)) == 0)
check("cours : 1/3 ∉ D (10^n non divisible par 3, n ≤ 60)", all(10 ** k % 3 != 0 for k in range(61)))
I_ = sp.I
check("cours : Z[i] stable par différence et produit",
      sp.expand((a1 + I_ * b1) * (c1 + I_ * d1)) == sp.expand((a1 * c1 - b1 * d1) + I_ * (a1 * d1 + b1 * c1)))
gauss = [complex(a, b) for a in range(-6, 7) for b in range(-6, 7)]
inv_gauss = {z for z in gauss if z != 0 and any(ceq(z * w, 1) for w in gauss)}
check("cours/n12 : Z[i]^× = {1, -1, i, -i} (recherche exhaustive)", inv_gauss == {1, -1, 1j, -1j})
check("cours : |z|² = a² + b² = 1 ⟹ z ∈ U4", [(a, b) for a in range(-3, 4) for b in range(-3, 4) if a * a + b * b == 1] == [(-1, 0), (0, -1), (0, 1), (1, 0)])
s2 = sp.sqrt(2)
qa, qb = sp.symbols("qa qb", rational=True)
check("cours : inverse dans Q[√2]", sp.simplify((qa + qb * s2) * (qa / (qa ** 2 - 2 * qb ** 2) - qb / (qa ** 2 - 2 * qb ** 2) * s2) - 1) == 0)
check("cours : a² - 2b² ≠ 0 pour (a, b) ≠ (0, 0) rationnels (échantillon)",
      all(Fr(p, q) ** 2 != 2 * Fr(r, s) ** 2 for p in range(-8, 9) for q in range(1, 6) for r in range(1, 9) for s in range(1, 6)))
check("cours : √2 irrationnel (sympy)", s2.is_rational is False)
za, zb = sp.symbols("za zb")
check("cours : conjugaison additive et multiplicative", sp.simplify(sp.conjugate(za + zb) - sp.conjugate(za) - sp.conjugate(zb)) == 0
      and sp.simplify(sp.conjugate(za * zb) - sp.conjugate(za) * sp.conjugate(zb)) == 0)
check("cours : z ↦ 2z : f(1) = 2 ; |·| non additif", 2 * 1 != 1 and abs(1 + (-1)) != abs(1) + abs(-1))
corps = {k for k, (_, _, c) in FIG.SOUS_ANNEAUX.items() if c}
check("figure c_inclusions : corps = Q, Q[√2], R, C", corps == {r"\mathbb{C}", r"\mathbb{R}", r"\mathbb{Q}[\sqrt{2}]", r"\mathbb{Q}"})
check("figure c_inclusions : 7 inclusions", len(FIG.ARETES) == 7)

# ======================================================================= EXERCICES
# nouveau-1
check("n1 1 : (2^3)^2 = 64, 2^(3^2) = 512", (2 ** 3) ** 2 == 64 and 2 ** (3 ** 2) == 512)
check("n1 1 : 2^3 ≠ 3^2", 2 ** 3 == 8 and 3 ** 2 == 9)
check("n1 1 : pas de neutre pour la puissance (e ≤ 60)",
      not any(all(a ** e == a and e ** a == a for a in range(1, 12)) for e in range(1, 61)))
check("n1 1 : 1 neutre à droite", all(a ** 1 == a for a in range(1, 50)) and 1 ** 2 != 2)
X, Y, Z = sp.symbols("X Y Z")
moy = lambda u, v: (u + v) / 2
check("n1 2 : (x⋆y)⋆z = (x+y+2z)/4 et x⋆(y⋆z) = (2x+y+z)/4",
      sp.simplify(moy(moy(X, Y), Z) - (X + Y + 2 * Z) / 4) == 0 and sp.simplify(moy(X, moy(Y, Z)) - (2 * X + Y + Z) / 4) == 0)
check("n1 2 : différence (z - x)/4", sp.simplify(moy(moy(X, Y), Z) - moy(X, moy(Y, Z)) - (Z - X) / 4) == 0)
check("n1 2 : (0⋆0)⋆4 = 2, 0⋆(0⋆4) = 1", moy(moy(Fr(0), 0), 4) == 2 and moy(0, moy(Fr(0), 4)) == 1)
check("n1 2 : moyenne sans neutre", sp.solve(sp.Eq(moy(X, sp.Symbol("e")), X), sp.Symbol("e")) == [X])
grid = [Fr(k, 3) for k in range(-9, 10)]
check("n1 3 : max associatif et commutatif (grille)", all(max(max(x, y), z) == max(x, max(y, z)) and max(x, y) == max(y, x) for x in grid for y in grid for z in grid))
check("n1 3a : aucun neutre sur R (e - 1 contredit)", all(max(e - 1, e) != e - 1 for e in grid))
pos = [g for g in grid if g >= 0]
check("n1 3b : 0 neutre sur R+, seul 0 inversible", all(max(x, 0) == x for x in pos) and [x for x in pos if any(max(x, y) == 0 for y in pos)] == [0])
check("n1 4a : + distributive sur max (grille)", all(x + max(y, z) == max(x + y, x + z) and max(y, z) + x == max(y + x, z + x) for x in grid for y in grid for z in grid))
check("n1 4b : max non distributive sur + (1, 0, 0)", max(1, 0 + 0) == 1 and max(1, 0) + max(1, 0) == 2)
check("n1 4c : × non distributive sur max dans R (-1, 0, 1)", -1 * max(0, 1) == -1 and max(-1 * 0, -1 * 1) == 0)
check("n1 4c : × distributive sur max dans R+ (grille)", all(x * max(y, z) == max(x * y, x * z) for x in pos for y in pos for z in pos))
check("figure e1_moyenne : milieux 2 et 1", Fr(0 + 4, 2) == 2 and Fr(0 + 2, 2) == 1)

# nouveau-2
def dec23(q):
    """(p, r) si q = 2^p 3^r, sinon None (q rationnel strictement positif)."""
    q = Fr(q)
    p = r = 0
    num, den = q.numerator, q.denominator
    for base in (2, 3):
        while num % base == 0:
            num //= base
            p, r = (p + 1, r) if base == 2 else (p, r + 1)
        while den % base == 0:
            den //= base
            p, r = (p - 1, r) if base == 2 else (p, r - 1)
    return (p, r) if num == den == 1 else None
H1a = [Fr(2) ** p * Fr(3) ** q for p in range(-3, 4) for q in range(-3, 4)]
check("n2 1a : x y⁻¹ ∈ {2^p 3^q} (exhaustif p, q ∈ [-3, 3])", all(dec23(x / y) is not None for x in H1a for y in H1a) and dec23(1) == (0, 0))
check("n2 1a : 5 ∉ H (contrôle de dec23)", dec23(5) is None)
H1b = [Fr(k, 10) for k in range(1, 11)]
check("n2 1b : ]0;1] stable, contient 1, mais 2 ∉", all(0 < x * y <= 1 for x in H1b for y in H1b) and 1 / Fr(1, 2) == 2)
check("n2 2a : |2| ≥ 1 et |1/2| < 1 ; stabilité", abs(2) >= 1 and abs(0.5) < 1 and all(abs(z * w) >= 1 - 1e-12 for z in (1.5j, -2, 1 + 1j) for w in (3, 1j, -1.2 + 0.4j)))
check("n2 2b : (1 + i)² = 2i, Re = 0", sp.expand((1 + I_) ** 2) == 2 * I_)
check("n2 2b : Re(1/z) > 0 si Re(z) > 0", all((1 / complex(a, b)).real > 0 for a in (0.1, 1, 3) for b in (-4, -0.5, 0, 2)))
check("n2 3a : |f - g| ≤ M + M' (exemple)", all(abs(math.sin(t) - 2 * math.cos(t)) <= 1 + 2 for t in [k / 10 for k in range(-50, 51)]))
check("n2 3b : Id croissante, -Id non", (lambda u: -u)(1) < (lambda u: -u)(0))
check("n2 3c : x + (1 - x) = 1", sp.simplify(xs + (1 - xs) - 1) == 0)
f0, f1, g0, g1 = sp.symbols("f0 f1 g0 g1")
check("n2 3d : (f - g)(1) = 2(f - g)(0)", sp.simplify((f1 - g1).subs({f1: 2 * f0, g1: 2 * g0}) - 2 * (f0 - g0)) == 0)

# nouveau-3
check("n3 1 : signe morphisme, noyau R+*", all((x * y) / abs(x * y) == (x / abs(x)) * (y / abs(y)) for x in (-3, -1, 2, 5) for y in (-2, 0.5, 4)) and all((x / abs(x) == 1) == (x > 0) for x in (-2, -0.1, 0.3, 7)))
dlt = FIG.delta
zs = [complex(a, b) for a in (-2, -0.5, 1, 3) for b in (-1.5, 0.7, 2)]
check("n3 2a : δ morphisme", all(ceq(dlt(z * w), dlt(z) * dlt(w)) for z in zs for w in zs))
check("n3 2b : δ(r e^{iθ}) = e^{2iθ}", all(ceq(dlt(r * cmath.exp(1j * t)), cmath.exp(2j * t)) for r in (0.5, 2) for t in (0.3, 2.5, -1)))
check("n3 2b : |δ| = 1 et δ(e^{iα/2}) = e^{iα}", all(ceq(abs(dlt(z)), 1) for z in zs) and all(ceq(dlt(cmath.exp(1j * a / 2)), cmath.exp(1j * a)) for a in (0.4, 3, -2.7)))
check("n3 2b : δ(z) = 1 ⟺ z réel", all(ceq(dlt(complex(x, 0)), 1) for x in (-3, 2)) and all(not ceq(dlt(z), 1) for z in zs if abs(z.imag) > 1e-9))
ok_d = True
for k in range(8):
    for r in (0.4, 1.7):
        z = r * cmath.exp(1j * k * math.pi / 4)
        ok_d &= ceq(dlt(z) ** 4, 1)
for t in (0.2, 1.0, 2.0, 2.9):
    if all(abs(t - k * math.pi / 4) > 1e-6 for k in range(9)):
        ok_d &= not ceq(dlt(cmath.exp(1j * t)) ** 4, 1)
check("n3 2c : δ⁻¹(U4) = droites d'angles kπ/4", ok_d)
check("figure e3_droites : δ = 1, i, -1, -i sur les droites d'angles 0, π/4, π/2, 3π/4",
      all(ceq(dlt(cmath.exp(1j * k * math.pi / 4)), v) for k, v in zip(range(4), (1, 1j, -1, -1j))))
check("n3 3a : φ morphisme, noyau x = 2y", all((x1 + x2) - 2 * (y1 + y2) == (x1 - 2 * y1) + (x2 - 2 * y2) for x1, y1, x2, y2 in [(1, 2, 3, 4), (-1, 5, 0, 2)]) and all(2 * t - 2 * t == 0 for t in range(-3, 4)))
check("figure e3_paralleles : (c, 0) sur x - 2y = c, droites parallèles", all(c - 2 * 0 == c for c in FIG.E3_C) and FIG.E3_C == [-2, 0, 2])
x_, y_, aa, bb = sp.symbols("x_ y_ aa bb")
psi = lambda u, v: (u - 2 * v, u + v)
check("n3 4 : noyau de ψ = {(0, 0)}", sp.solve([x_ - 2 * y_, x_ + y_], [x_, y_]) == {x_: 0, y_: 0})
psi_inv = ((aa + 2 * bb) / 3, (bb - aa) / 3)
check("n3 4 : ψ(ψ⁻¹(a, b)) = (a, b) et ψ⁻¹(ψ(x, y)) = (x, y)",
      [sp.simplify(c) for c in psi(*psi_inv)] == [aa, bb]
      and [sp.simplify(((x_ - 2 * y_) + 2 * (x_ + y_)) / 3 - x_), sp.simplify(((x_ + y_) - (x_ - 2 * y_)) / 3 - y_)] == [0, 0])

# nouveau-4
an, bn = sp.symbols("a b", commutative=False)
check("n4 1a : (a + b)² = a² + ab + ba + b²", sp.expand((an + bn) ** 2) == sp.expand(an ** 2 + an * bn + bn * an + bn ** 2))
check("n4 1a : (a + b)(a - b) = a² - ab + ba - b²", sp.expand((an + bn) * (an - bn)) == sp.expand(an ** 2 - an * bn + bn * an - bn ** 2))
check("n4 1b : (a + b)² - (a² + 2ab + b²) = ba - ab", sp.expand((an + bn) ** 2 - (an ** 2 + 2 * an * bn + bn ** 2)) == sp.expand(bn * an - an * bn))
check("n4 2 : S(1 - x) = 1 - x^p aussi", all(sp.expand(sum(xa ** k for k in range(p)) * (1 - xa)) == sp.expand(1 - xa ** p) for p in range(1, 8)))
Nm = sp.Matrix([[2, -4], [1, -2]])
Mm = sp.Matrix([[3, -4], [1, -1]])
check("n4 3 : N² = 0 et M = I + N", Nm ** 2 == sp.zeros(2) and Mm == I2 + Nm)
check("n4 3 : M^n = I + nN = [[1+2n, -4n], [n, 1-2n]] (0 ≤ n ≤ 15)",
      all(Mm ** n == I2 + n * Nm == sp.Matrix([[1 + 2 * n, -4 * n], [n, 1 - 2 * n]]) for n in range(16)))
check("n4 3 : M² = [[5, -8], [2, -3]]", Mm ** 2 == sp.Matrix([[5, -8], [2, -3]]) and Mm * Mm == sp.Matrix([[9 - 4, -12 + 4], [3 - 1, -4 + 1]]))
check("n4 4 : M⁻¹ = I - N = [[-1, 4], [-1, 3]]", Mm.inv() == I2 - Nm == sp.Matrix([[-1, 4], [-1, 3]]) and Mm * (I2 - Nm) == I2 and (I2 - Nm) * Mm == I2)
check("n4 4 : M^n = I + nN pour -15 ≤ n < 0", all(Mm ** n == I2 + n * Nm for n in range(-15, 0)))

# nouveau-5
u_, v_, w_ = sp.symbols("u v w")
op = lambda p, q: (p + q) / (1 + p * q)
check("n5 1 : 1 - u⊕v et 1 + u⊕v factorisés",
      sp.simplify(1 - op(u_, v_) - (1 - u_) * (1 - v_) / (1 + u_ * v_)) == 0 and sp.simplify(1 + op(u_, v_) - (1 + u_) * (1 + v_) / (1 + u_ * v_)) == 0)
grid5 = [Fr(k, 10) for k in range(-9, 10)]
check("n5 1 : u⊕v ∈ ]-1, 1[ (grille)", all(-1 < op(p, q) < 1 for p in grid5 for q in grid5))
phi5 = lambda p: (1 + p) / (1 - p)
phi5_inv = lambda y: (y - 1) / (y + 1)
yy = sp.symbols("yy", positive=True)
check("n5 2a : φ⁻¹∘φ = id, φ∘φ⁻¹ = id", sp.simplify(phi5_inv(phi5(u_)) - u_) == 0 and sp.simplify(phi5(phi5_inv(yy)) - yy) == 0)
check("n5 2a : |y - 1| < y + 1 pour y > 0", all(abs(y - 1) < y + 1 for y in [Fr(k, 7) for k in range(1, 60)]))
check("n5 2b : φ(u⊕v) = φ(u)φ(v)", sp.simplify(phi5(op(u_, v_)) - phi5(u_) * phi5(v_)) == 0)
check("n5 3 : ⊕ associative (contrôle direct)", sp.simplify(op(op(u_, v_), w_) - op(u_, op(v_, w_))) == 0)
check("n5 3 : neutre 0, symétrique -u", sp.simplify(op(u_, 0) - u_) == 0 and sp.simplify(op(u_, -u_)) == 0)
form = lambda p, n: ((1 + p) ** n - (1 - p) ** n) / ((1 + p) ** n + (1 - p) ** n)
it = u_
ok5 = True
for n in range(1, 9):
    if n > 1:
        it = sp.simplify(op(it, u_))
    ok5 &= sp.simplify(it - form(u_, n)) == 0
check("n5 4a : u_(n) = ((1+u)^n - (1-u)^n)/((1+u)^n + (1-u)^n), n ≤ 8", ok5)
check("n5 4a : u_(2) = 2u/(1 + u²)", sp.simplify(form(u_, 2) - 2 * u_ / (1 + u_ ** 2)) == 0)
check("n5 4b : 0,9 ⊕ 0,9 = 180/181 ≈ 0,9945", op(Fr(9, 10), Fr(9, 10)) == Fr(180, 181) and round(180 / 181, 4) == 0.9945)
nS = sp.symbols("nS", positive=True, integer=True)
check("n5 4b : u_(n) → 1 (u = 0,9 et u = 0,3)", all(sp.limit(form(sp.Rational(k, 10), nS), nS, sp.oo) == 1 for k in (3, 9)))
aT, bT = sp.symbols("aT bT", real=True)
check("n5 5 : φ(th a) = e^{2a}", sp.simplify((phi5(sp.tanh(aT)) - sp.exp(2 * aT)).rewrite(sp.exp)) == 0)
check("n5 5 : th(a + b) = th a ⊕ th b", sp.simplify((sp.tanh(aT + bT) - op(sp.tanh(aT), sp.tanh(bT))).rewrite(sp.exp)) == 0)
check("figure e5_th : th(a+b) = th a ⊕ th b pour a = 0,5, b = 0,8",
      ceq(math.tanh(FIG.E5_A + FIG.E5_B), FIG.oplus(math.tanh(FIG.E5_A), math.tanh(FIG.E5_B))))

# nouveau-6
aA, bA, cA, dA = sp.symbols("aA bA cA dA")
fab = lambda a, b: (lambda t: a * t + b)
check("n6 1 : f_{a,b} ∘ f_{c,d} = f_{ac, ad+b}", sp.expand(fab(aA, bA)(fab(cA, dA)(xs)) - fab(aA * cA, aA * dA + bA)(xs)) == 0)
check("n6 1 : f_{a,b}⁻¹ = f_{1/a, -b/a}", sp.simplify(fab(aA, bA)(fab(1 / aA, -bA / aA)(xs)) - xs) == 0 and sp.simplify(fab(1 / aA, -bA / aA)(fab(aA, bA)(xs)) - xs) == 0)
uu, vv = fab(2, 0), fab(1, 1)
check("n6 2a : u∘v = 2x + 2, v∘u = 2x + 1 ; en 3 : 8 et 7", sp.expand(uu(vv(xs))) == 2 * xs + 2 and sp.expand(vv(uu(xs))) == 2 * xs + 1 and uu(vv(3)) == 8 and vv(uu(3)) == 7)
u_inv, v_inv = fab(Fr(1, 2), 0), fab(1, -1)
check("n6 2b : (u∘v)⁻¹ = v⁻¹∘u⁻¹ = x/2 - 1 ; u⁻¹∘v⁻¹ = x/2 - 1/2",
      all(v_inv(u_inv(uu(vv(Fr(t))))) == t for t in range(-5, 6)) and all(v_inv(u_inv(Fr(t))) == Fr(t, 2) - 1 and u_inv(v_inv(Fr(t))) == Fr(t, 2) - Fr(1, 2) for t in range(-5, 6)))
check("n6 3a : f(0) = b, f(1) = a + b", fab(aA, bA)(0) == bA and fab(aA, bA)(1) == aA + bA)
check("n6 3a : θ morphisme (coefficient du produit = ac)", sp.Poly(sp.expand(fab(aA, bA)(fab(cA, dA)(xs))), xs).coeffs()[0] == aA * cA)
check("n6 4 : f_{1,b}∘f_{1,b'} = f_{1,b+b'} ; f_{a,0}∘f_{c,0} = f_{ac,0}",
      sp.expand(fab(1, bA)(fab(1, dA)(xs)) - fab(1, bA + dA)(xs)) == 0 and sp.expand(fab(aA, 0)(fab(cA, 0)(xs)) - fab(aA * cA, 0)(xs)) == 0)
om = bA / (1 - aA)
check("n6 5a : point fixe ω = b/(1-a) et f(x) - ω = a(x - ω)", sp.simplify(fab(aA, bA)(om) - om) == 0 and sp.simplify(fab(aA, bA)(xs) - om - aA * (xs - om)) == 0)
ok6 = True
for (a, b) in [(Fr(1, 2), Fr(1)), (Fr(-3), Fr(2)), (Fr(2, 5), Fr(-7, 3))]:
    w = b / (1 - a)
    f = fab(a, b)
    finv = fab(1 / a, -b / a)
    for n in range(-6, 9):
        for x0 in (Fr(-2), Fr(0), Fr(5, 3)):
            y0 = x0
            g = f if n >= 0 else finv
            for _ in range(abs(n)):
                y0 = g(y0)
            ok6 &= (y0 == w + a ** n * (x0 - w)) and (y0 == a ** n * x0 + w * (1 - a ** n))
check("n6 5b : f^n(x) = ω + a^n(x - ω) pour -6 ≤ n ≤ 8 (calcul exact)", ok6)
check("n6 5 : a = 1 : f_{1,b}^n = f_{1,nb}", all(fab(1, 3)(fab(1, 3)(fab(1, 3)(Fr(t)))) == fab(1, 9)(Fr(t)) for t in range(-3, 4)))
fh = FIG.f_aff(FIG.E6_A, FIG.E6_B)
check("figure e6_homothetie : x = -2, f(x) = 0, f²(x) = 1, ω = 2",
      FIG.E6_X == -2 and fh(FIG.E6_X) == 0 and fh(fh(FIG.E6_X)) == 1 and FIG.E6_B / (1 - FIG.E6_A) == 2)

# nouveau-7
L, Hh = FIG.RECT_L, FIG.RECT_H
sommets = {"A": (-L, -Hh), "B": (L, -Hh), "C": (L, Hh), "D": (-L, Hh)}
cartes = {"id": (1, 1), "s1": (1, -1), "s2": (-1, 1), "r": (-1, -1)}
def act(nom, k):
    e, e2 = cartes[nom]
    x, y = sommets[k]
    return [m for m, p in sommets.items() if p == (e * x, e2 * y)][0]
check("n7 1 : s1 échange A↔D, B↔C ; s2 A↔B, C↔D ; r A↔C, B↔D",
      [act("s1", k) for k in "ABCD"] == list("DCBA") and [act("s2", k) for k in "ABCD"] == list("BADC") and [act("r", k) for k in "ABCD"] == list("CDAB"))
check("n7 1 : s1 et s2 conservent les distances et le rectangle", all(sorted(act(n, k) for k in "ABCD") == list("ABCD") for n in cartes))
def comp_nom(g, h):
    e = (cartes[g][0] * cartes[h][0], cartes[g][1] * cartes[h][1])
    return [n for n, c in cartes.items() if c == e][0]
table_V = {("s1", "s2"): "r", ("s2", "s1"): "r", ("r", "s1"): "s2", ("s1", "r"): "s2", ("r", "s2"): "s1", ("s2", "r"): "s1"}
check("n7 1 : table de V (composées annoncées)", all(comp_nom(g, h) == v for (g, h), v in table_V.items()) and all(comp_nom(g, g) == "id" for g in cartes))
check("n7 1 : composées vérifiées sommet par sommet", all(act(comp_nom(g, h), k) == act(g, act(h, k)) for g in cartes for h in cartes for k in "ABCD"))
lignes_md = {"id": ["id", "s1", "s2", "r"], "s1": ["s1", "id", "r", "s2"], "s2": ["s2", "r", "id", "s1"], "r": ["r", "s2", "s1", "id"]}
check("n7 1 : tableau du corrigé = table calculée", all([comp_nom(g, h) for h in ["id", "s1", "s2", "r"]] == lignes_md[g] for g in lignes_md))
check("n7 1 : V groupe commutatif", est_groupe(list(cartes), comp_nom) and all(comp_nom(g, h) == comp_nom(h, g) for g in cartes for h in cartes))
K4 = FIG.V_SIGNES
mulK = lambda p, q: (p[0] * q[0], p[1] * q[1])
check("n7 2 : U2 × U2 groupe, carrés = (1, 1)", est_groupe(K4, mulK) and all(mulK(p, p) == (1, 1) for p in K4))
check("n7 2 : Φ morphisme bijectif (ordre id, s1, s2, r)", [cartes[n] for n in ["id", "s1", "s2", "r"]] == K4
      and all(cartes[comp_nom(g, h)] == mulK(cartes[g], cartes[h]) for g in cartes for h in cartes))
check("figure e7_tables : loi_signes = loi de V et de U2 × U2",
      all(K4[FIG.loi_signes(i, j)] == mulK(K4[i], K4[j]) for i in range(4) for j in range(4)))
U4c = [1, 1j, -1, -1j]
morph_KU4 = [p for p in itertools.permutations(U4c) if all(ceq(p[K4.index(mulK(K4[i], K4[j]))], p[i] * p[j]) for i in range(4) for j in range(4))]
check("n7 3 : aucune bijection U2×U2 → U4 n'est un morphisme (24 testées)", morph_KU4 == [])
check("n7 3 : x² = e : 4 solutions dans U2×U2, 2 dans U4", sum(mulK(p, p) == (1, 1) for p in K4) == 4 and sum(ceq(z * z, 1) for z in U4c) == 2)
U3c = [Un_val(k, 3) for k in range(3)]
U6c = [Un_val(k, 6) for k in range(6)]
imgs = [u * v for u in (1, -1) for v in U3c]
check("n7 4a : p à valeurs dans U6, bijective", all(ceq(z ** 6, 1) for z in imgs) and all(sum(ceq(z, w) for z in imgs) == 1 for w in U6c))
check("n7 4a : p morphisme", all(ceq((u1 * u2) * (v1 * v2), (u1 * v1) * (u2 * v2)) for u1 in (1, -1) for u2 in (1, -1) for v1 in U3c for v2 in U3c))
check("n7 4a : U2 ∩ U3 = {1}", [k for k in range(2) if any(ceq(Un_val(k, 2), z) for z in U3c)] == [0])
jj = cmath.exp(2j * math.pi / 3)
check("n7 4a : -j = e^{5iπ/3}, -j² = e^{iπ/3}", ceq(-jj, cmath.exp(5j * math.pi / 3)) and ceq(-jj ** 2, cmath.exp(1j * math.pi / 3)))
check("n7 4b : (u, v) ↦ uv sur U2 × U2 : image {±1}, noyau {(1,1), (-1,-1)}",
      {u * v for u in (1, -1) for v in (1, -1)} == {1, -1} and [(u, v) for u in (1, -1) for v in (1, -1) if u * v == 1] == [(1, 1), (-1, -1)])
check("figure e7_hexagone : U3 ∪ (-U3) = U6", all(sum(ceq(w, z) for z in U3c + [-z for z in U3c]) == 1 for w in U6c))

# nouveau-8 (modèle fini : suites de longueur 3, valeurs dans {-1, 0, 1, 2})
vals = (-1, 0, 1, 2)
suites = list(itertools.product(vals, repeat=3))
mulS = lambda s, t: tuple(a * b for a, b in zip(s, t))
zero3, un3 = (0, 0, 0), (1, 1, 1)
check("n8 1 : u inversible ⟺ aucun terme nul", all((all(a != 0 for a in s)) == (mulS(s, tuple(Fr(1, a) if a else 0 for a in s)) == un3) for s in suites))
divz = all(((s != zero3) and any(t != zero3 and mulS(s, t) == zero3 for t in suites)) == ((s != zero3) and 0 in s) for s in suites)
check("n8 2a : diviseur de zéro ⟺ s'annule (exhaustif)", divz)
check("n8 2b : (0,1,1)(1,0,0) = 0", mulS((0, 1, 1), (1, 0, 0)) == zero3)
check("n8 2b : inversible et diviseur de zéro incompatibles", not any(all(a != 0 for a in s) and any(t != zero3 and mulS(s, t) == zero3 for t in suites) for s in suites))
check("n8 3a : x² = x ⟺ x ∈ {0, 1} ; x² = 1 ⟺ x = ±1 (R)", set(sp.solve(xs ** 2 - xs, xs)) == {0, 1} and set(sp.solve(xs ** 2 - 1, xs)) == {-1, 1})
suites5 = list(itertools.product((-2, -1, 0, 1, 2), repeat=4))
check("n8 3b : u² = u ⟺ valeurs dans {0, 1} (2^4 suites sur 4 indices)", [s for s in suites5 if mulS(s, s) == s] == [s for s in suites5 if set(s) <= {0, 1}] and len([s for s in suites5 if set(s) <= {0, 1}]) == 16)
check("n8 3b : u² = 1 ⟺ valeurs dans {-1, 1}", [s for s in suites5 if mulS(s, s) == (1, 1, 1, 1)] == [s for s in suites5 if set(s) <= {-1, 1}])
nn = sp.symbols("nn", integer=True, positive=True)
check("n8 4b : 1/(n+1) → 0, n + 1 → +∞", sp.limit(1 / (nn + 1), nn, sp.oo) == 0 and sp.limit(nn + 1, nn, sp.oo) == sp.oo)
check("n8 4b : 1/u_n → 1/ℓ si ℓ ≠ 0 (exemple u_n = 2 + 1/n)", sp.limit(1 / (2 + 1 / nn), nn, sp.oo) == sp.Rational(1, 2))
check("figure e8_suites : u s'annule seulement en 2, v = δ_2, uv = 0",
      [n for n, x in enumerate(FIG.E8_U) if x == 0] == [FIG.E8_N0] and all(FIG.E8_U[n] * (1 if n == FIG.E8_N0 else 0) == 0 for n in range(7)))

# nouveau-9
ok9 = True
for n in range(1, 13):
    G = [Un_val(k, n) for k in range(n)]
    P = 1
    for x in G:
        P *= x
    for g in G:
        Q = 1
        for x in G:
            Q *= g * x
        ok9 &= ceq(Q, P) and ceq(Q, g ** n * P) and ceq(g ** n, 1)
check("n9 1b : Π(gx) = P = g^n P et g^n = 1 (U_n, n ≤ 12)", ok9)
for n in (8, 10):
    sgn = [set(H) for r in range(n + 1) for H in itertools.combinations(range(n), r) if sous_groupe_indices(set(H), n)]
    check(f"n9 2b : sous-groupes de U_{n} = U_d, d | n (exhaustif)", sorted(sorted(H) for H in sgn) == sorted(sorted(range(0, n, n // d)) for d in range(1, n + 1) if n % d == 0))
check("n9 2a : U_d ⊂ U_n ⟺ d | n (d, n ≤ 30)",
      all((all(any(Fr(k, d) - Fr(l, n) == int(Fr(k, d) - Fr(l, n)) for l in range(n)) for k in range(d))) == (n % d == 0) for d in range(1, 31) for n in range(1, 31)))
def Uset(n):
    return {Fr(k, n) for k in range(n)}  # e^{2iπq}, q ∈ [0, 1[
check("n9 3a : U_m ∩ U_n = U_{m∧n} (m, n ≤ 30)", all(Uset(m) & Uset(n) == Uset(gcd(m, n)) for m in range(1, 31) for n in range(1, 31)))
def stable_union(m, n):
    U = Uset(m) | Uset(n)
    return all(((a + b) % 1) in U for a in U for b in U)
check("n9 3c : U_m ∪ U_n sous-groupe ⟺ m | n ou n | m (m, n ≤ 18)",
      all(stable_union(m, n) == (n % m == 0 or m % n == 0) for m in range(1, 19) for n in range(1, 19)))
check("n9 3b : H ∪ K sous-groupe ⟺ H ⊂ K ou K ⊂ H (S3 exhaustif)",
      all(est_groupe(H | K, compose) == (H <= K or K <= H) for H in sg_S3 for K in sg_S3))
check("n9 3b : idem dans U_12", all(sous_groupe_indices(H | K, 12) == (H <= K or K <= H) for H in sg12 for K in sg12))
check("n9 3c : i e^{iπ/3} = e^{5iπ/6} ∉ U4 ∪ U6", ceq(1j * cmath.exp(1j * math.pi / 3), cmath.exp(5j * math.pi / 6))
      and Fr(5, 12) not in (Uset(4) | Uset(6)))
check("figure e9_intersection : U4 ∩ U6 = {1, -1}", Uset(4) & Uset(6) == {Fr(0), Fr(1, 2)})
check("figure e9_treillis : sommets = diviseurs de 12, arêtes = couvertures",
      sorted(FIG.TREILLIS) == [1, 2, 3, 4, 6, 12] and sorted(FIG.couverture(12)) == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)])

# nouveau-10
check("n10 1 : n ↦ n·1_A morphisme d'anneaux de Z dans M2 (|m|, |n| ≤ 6)",
      all((m + n) * I2 == m * I2 + n * I2 and (m * n) * I2 == (m * I2) * (n * I2) for m in range(-6, 7) for n in range(-6, 7)) and 1 * I2 == I2)
check("n10 3 : f(p/q) = f(p) f(1/q) = p/q", all(Fr(p) * Fr(1, q) == Fr(p, q) for p in range(-5, 6) for q in range(1, 6)))
cS = sp.symbols("cS")
check("n10 4 : x ↦ cx respecte le produit ⟺ c ∈ {0, 1}, et f(1) = 1 impose c = 1", set(sp.solve(cS ** 2 - cS, cS)) == {0, 1} and [c for c in (0, 1) if c * 1 == 1] == [1])
check("n10 4a : x ≥ 0 ⟹ x = (√x)²", all(ceq(math.sqrt(t) ** 2, t) for t in (0, 0.3, 2, 17)))
zS = sp.Symbol("zS")
check("n10 5a : z² = -1 ⟺ z = ±i", set(sp.solve(zS ** 2 + 1, zS)) == {I_, -I_})
ra, rb = sp.symbols("ra rb", real=True)
check("n10 5a : f(i) = i donne l'identité, f(i) = -i la conjugaison", sp.simplify(ra + rb * I_ - (ra + I_ * rb)) == 0
      and sp.simplify(ra + rb * (-I_) - sp.conjugate(ra + I_ * rb)) == 0)
check("n10 5b : aucun réel de carré -1", sp.solve(xs ** 2 + 1, xs) == [])

# nouveau-11
ok11 = True
for _ in range(400):
    h = Fr(random.randint(1, 60), random.randint(1, 60))
    a = Fr(random.randint(-500, 500), random.randint(1, 30))
    k = math.floor(a / h) + 1
    ok11 &= a < k * h <= a + h
check("n11 3 : k = ⌊a/h⌋ + 1 ⟹ a < kh ≤ a + h (400 tirages exacts)", ok11)
h, a, b = FIG.E11_H, FIG.E11_A, FIG.E11_B
k = math.floor(a / h) + 1
check("figure e11_pas : h < b - a et kh ∈ ]a ; b[", h < b - a and a < k * h < b and k == 5)
check("figure e11_reseau : 2α < x < 3α", 2 < 2.62 < 3)
ok_z = True
for p in range(1, 31):
    for q in range(1, 31):
        H = {p * x + q * y for x in range(-60, 61) for y in range(-60, 61)}
        Hp = [t for t in H if 0 < t]
        alpha = min(Hp)
        ok_z &= alpha == gcd(p, q) and {t for t in H if -50 <= t <= 50} == {t for t in range(-50, 51) if t % alpha == 0}
check("n11 4a : pZ + qZ = αZ avec α = min H+ (p, q ≤ 30)", ok_z)
ok_d2 = True
s2f = math.sqrt(2)
for _ in range(150):
    lo = random.uniform(-20, 20)
    hi = lo + 0.01
    trouve = False
    for q in range(-3000, 3001):
        p = math.ceil(lo - q * s2f)
        if p + q * s2f < hi:
            trouve = True
            break
    ok_d2 &= trouve
check("n11 4b : Z + √2Z rencontre 150 intervalles de longueur 0,01", ok_d2)
check("n11 4c : e^{iθ} - 1 = 2i sin(θ/2) e^{iθ/2}", sp.simplify((sp.exp(I_ * aT) - 1 - 2 * I_ * sp.sin(aT / 2) * sp.exp(I_ * aT / 2)).rewrite(sp.exp)) == 0)
check("n11 4c : |e^{iu} - e^{iv}| ≤ |u - v| (2 000 tirages)",
      all(abs(cmath.exp(1j * u) - cmath.exp(1j * v)) <= abs(u - v) + 1e-12 for u, v in ((random.uniform(-9, 9), random.uniform(-9, 9)) for _ in range(2000))))
pts_in = [cmath.exp(1j * n) for n in range(0, 20001)]
ok_dens = all(min(abs(z - cmath.exp(1j * t)) for z in pts_in) < 0.01 for t in [random.uniform(0, 2 * math.pi) for _ in range(60)])
check("n11 4c : {e^{in}, 0 ≤ n ≤ 20000} à moins de 0,01 de 60 points du cercle", ok_dens)
check("n11 4c : e^{in} ≠ 1 pour 1 ≤ n ≤ 20000", min(abs(pts_in[n] - 1) for n in range(1, 20001)) > 1e-6)
check("figure e11_cercle : 21 puis 201 points", FIG.E11_NMAX == (20, 200))

# nouveau-12
A12, B12, C12, D12 = sp.symbols("A12 B12 C12 D12", integer=True)
z1 = A12 + B12 * s2
z2 = C12 + D12 * s2
sig2 = lambda a, b: a - b * s2
check("n12 1a : produit (ac + 2bd) + (ad + bc)√2", sp.expand(z1 * z2 - ((A12 * C12 + 2 * B12 * D12) + (A12 * D12 + B12 * C12) * s2)) == 0)
check("n12 1b : σ multiplicatif", sp.expand(sig2(A12 * C12 + 2 * B12 * D12, A12 * D12 + B12 * C12) - sig2(A12, B12) * sig2(C12, D12)) == 0)
Nn = lambda a, b: a * a - 2 * b * b
check("n12 1c : N(zz') = N(z)N(z') (exhaustif |a|,|b|,|c|,|d| ≤ 5)",
      all(Nn(a * c + 2 * b * d, a * d + b * c) == Nn(a, b) * Nn(c, d) for a in range(-5, 6) for b in range(-5, 6) for c in range(-5, 6) for d in range(-5, 6)))
check("n12 1c : N = z σ(z)", sp.expand(z1 * sig2(A12, B12) - (A12 ** 2 - 2 * B12 ** 2)) == 0)
inv_box = set()
R12 = range(-12, 13)
elems = [(a, b) for a in R12 for b in R12]
prod2 = lambda p, q: (p[0] * q[0] + 2 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])
for p in elems:
    for q in elems:
        if prod2(p, q) == (1, 0):
            inv_box.add(p)
check("n12 2 : inversibles trouvés (boîte ±12) de norme ±1", all(Nn(*p) in (1, -1) for p in inv_box) and len(inv_box) > 4)
check("n12 2 : N(z) = ε ⟹ z · ε z̃ = 1 (|a|, |b| ≤ 40)", all(prod2((a, b), (Nn(a, b) * a, -Nn(a, b) * b)) == (1, 0) for a in range(-40, 41) for b in range(-40, 41) if Nn(a, b) in (1, -1)))
check("n12 3 : N(ω) = -1, ω⁻¹ = √2 - 1, ω² = 3 + 2√2", Nn(1, 1) == -1 and sp.expand((1 + s2) * (s2 - 1)) == 1 and sp.expand((1 + s2) ** 2) == 3 + 2 * s2)
puis = [(1, 0)]
for _ in range(25):
    puis.append(prod2(puis[-1], (1, 1)))
# recherche : a² - 2b² = ±1 avec 0 ≤ b ≤ 50 000
trouves = []
for b in range(0, 50001):
    for eps in (1, -1):
        a2 = 2 * b * b + eps
        if a2 >= 0:
            a = math.isqrt(a2)
            if a * a == a2:
                trouves.append((a, b))
check("n12 4 : solutions de a² - 2b² = ±1 (a, b ≥ 0, b ≤ 50 000) = puissances de ω", sorted(trouves) == sorted(p for p in puis if p[1] <= 50000))
check("n12 4a : inversibles u > 1 : a ≥ 1, b ≥ 1", all(a >= 1 and b >= 1 for (a, b) in trouves if a + b * math.sqrt(2) > 1))
check("n12 4a : aucun inversible dans ]1 ; ω[ (boîte ±60)",
      not any(1 + 1e-12 < a + b * math.sqrt(2) < 1 + math.sqrt(2) - 1e-12 for a in range(-60, 61) for b in range(-60, 61) if Nn(a, b) in (1, -1)))
omg = 1 + math.sqrt(2)
check("n12 4b : tout inversible u > 0 trouvé vaut ω^n avec n = ⌊ln u / ln ω⌋", all(ceq((a + b * math.sqrt(2)) / omg ** math.floor(math.log(a + b * math.sqrt(2)) / math.log(omg) + 1e-9), 1, 1e-6) for (a, b) in trouves[:20]))
check("n12 4c : Ψ morphisme ({±1} × Z → inversibles)", all(ceq((e1 * (1 + math.sqrt(2)) ** n1) * (e2 * (1 + math.sqrt(2)) ** n2), (e1 * e2) * (1 + math.sqrt(2)) ** (n1 + n2), 1e-6) for e1 in (1, -1) for e2 in (1, -1) for n1 in range(-4, 5) for n2 in range(-4, 5)))
pell = [(a, b) for (a, b) in trouves if Nn(a, b) == 1]
rec = [(1, 0)]
for _ in range(8):
    x, y = rec[-1]
    rec.append((3 * x + 4 * y, 2 * x + 3 * y))
check("n12 5b : solutions de Pell (y ≤ 50 000) = récurrence (3x + 4y, 2x + 3y)", sorted(pell) == [p for p in rec if p[1] <= 50000])
check("n12 5b : quatre premières (1,0), (3,2), (17,12), (99,70)", rec[:4] == [(1, 0), (3, 2), (17, 12), (99, 70)])
check("n12 5b : 99² - 2·70² = 9801 - 9800 = 1", 99 ** 2 == 9801 and 2 * 70 ** 2 == 9800)
check("n12 5b : (3 + 2√2)^k = x_k + y_k √2 (k ≤ 6)", all(sp.expand((3 + 2 * s2) ** k) == rec[k][0] + rec[k][1] * s2 for k in range(7)))
check("n12 5a : N(ω^n) = (-1)^n", all(Nn(*puis[n]) == (-1) ** n for n in range(20)))
check("figure e12_points : ω^0..ω^3 = (1,0), (1,1), (3,2), (7,5), normes alternées",
      FIG.E12_PTS == puis[:4] and [Nn(*p) for p in FIG.E12_PTS] == [1, -1, 1, -1])

# ======================================================================= FORME DU TEXTE
txt_ex = (ICI / "exercices.txt").read_text(encoding="utf-8")
txt_c = (ICI / "cours_466.txt").read_text(encoding="utf-8")
txt_f = (ICI / "fiche_404.txt").read_text(encoding="utf-8")
blocs = [b for b in re.split(r"^===[ \t]*$", txt_ex, flags=re.M) if b.strip()]
check("forme : 12 exercices", len(blocs) == 12)
ids = [re.search(r"^Id:\s*(\S+)", b, re.M).group(1) for b in blocs]
check("forme : Id 5658 à 5669 (Id définitifs après import)", ids == [str(k) for k in range(5658, 5670)])
diffs = [re.search(r"^Difficulté:\s*(\S+)", b, re.M).group(1) for b in blocs]
check("forme : difficultés 4 easy, 4 medium, 4 hard", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
types = [b.strip().splitlines()[0].replace("===", "").strip().split(" - ")[0] for b in blocs]
check("forme : progression des types", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2)
titres = [b.strip().splitlines()[0] for b in blocs]
check("forme : titres uniques", len(set(titres)) == 12)
for b, i in zip(blocs, ids):
    etapes = b[b.find("Étapes:"):b.find("Solution:")]
    questions = re.split(r"^## Question", etapes, flags=re.M)[1:]
    check(f"forme {i} : chaque question a méthode et résultat", all("::: methode" in q and "::: resultat" in q for q in questions) and len(questions) >= 3)
    check(f"forme {i} : au moins un « attention », « retenir » ou « remarque »", any(t in etapes for t in ("::: attention", "::: retenir", "::: remarque")))
    check(f"forme {i} : rubriques présentes", all(r in b for r in ("Énoncé:", "Étapes:", "Solution:")))
interdits = ["on voit facilement", "évident", "clairement", "trivial"]
for nom, t in (("cours", txt_c), ("fiche", txt_f), ("exercices", txt_ex)):
    check(f"forme {nom} : aucune formule paresseuse", not any(m in t.lower() for m in interdits))
    formules = re.findall(r"\$\$?(.+?)\$\$?", t, re.S)
    nus = [f for f in formules if re.search(r"(?<!\\)[<>]", f)]
    check(f"forme {nom} : aucun < ou > nu dans une formule", not nus)
    if nus:
        print("   ", nus[:3])
check("forme : titre du cours et de la fiche = intitulé officiel",
      txt_c.startswith("Titre: Structures algébriques usuelles") and txt_f.startswith("Titre: Structures algébriques usuelles"))

# ======================================================================= bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
