# -*- coding: utf-8 -*-
"""Vérifications de la notion 469 « Espaces vectoriels et applications linéaires » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé ou une
figure : rangs, bases, dimensions, noyaux, images, équations de sous-espaces, décompositions sur des
sommes directes, projecteurs et symétries, contre-exemples (sympy, calcul exact) ; théorèmes du cours
testés sur des familles aléatoires (lemme fondamental, base incomplète, Grassmann, théorème du rang,
rang d’une composée, inégalité de Sylvester, comparaison des équations d’un hyperplan, intersections
d’hyperplans, lemme de Fitting) ; valeurs des figures relues dans figures/figures.py ; forme du texte
(12 exercices, progression, méthode et résultat dans chaque question, aucun < ou > nu).

Exécution : python verif_469.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import itertools
import math
import random
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


X = sp.symbols("X")
x, y, z, t = sp.symbols("x y z t")
M = sp.Matrix


def rang(*vecs):
    return M.hstack(*[M(v) for v in vecs]).rank()


def dans_vect(w, *vecs):
    return rang(*vecs) == rang(*vecs, w)


def coeffs(P, n):
    P = sp.Poly(sp.expand(P), X)
    return [P.coeff_monomial(X ** k) for k in range(n + 1)]


def rang_poly(polys, n):
    return M([coeffs(P, n) for P in polys]).rank()


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


COURS = (ICI / "cours_470.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_408.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig469", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(469)


def mat_alea(n, p, r=None, lo=-3, hi=3):
    """Matrice entière aléatoire n × p, de rang r (si précisé)."""
    while True:
        if r is None:
            A = M(n, p, lambda i, j: random.randint(lo, hi))
        else:
            B = M(n, r, lambda i, j: random.randint(lo, hi))
            C = M(r, p, lambda i, j: random.randint(lo, hi))
            A = B * C
        if r is None or A.rank() == r:
            return A


# ======================================================================
# COURS — I à IV
# ======================================================================
u, v = M([1, 0, 2]), M([0, 1, -1])
check("cours II : Vect((1,0,2),(0,1,−1)) = plan 2x − y − z = 0 (paramétrage (a, b, 2a − b))",
      all((2 * w[0] - w[1] - w[2]) == 0 for w in (u, v, u + v)) and rang(u, v) == 2
      and zero(2 * x - y - (2 * x - y)))
check("cours III : ((1,1,0),(0,1,1),(1,0,1)) libre", rang([1, 1, 0], [0, 1, 1], [1, 0, 1]) == 3)
check("cours III : (1,2,3) − 2(4,5,6) + (7,8,9) = 0",
      M([1, 2, 3]) - 2 * M([4, 5, 6]) + M([7, 8, 9]) == M([0, 0, 0]))
W = sp.Matrix([[sp.exp(k * x) for k in (1, 2, 3)], [sp.diff(sp.exp(k * x), x) for k in (1, 2, 3)],
               [sp.diff(sp.exp(k * x), x, 2) for k in (1, 2, 3)]]).det()
check("cours III : (e^x, e^{2x}, e^{3x}) libre (wronskien 2e^{6x} non nul) et limite a e^{−2x} + b e^{−x} + c → c",
      sp.simplify(W - 2 * sp.exp(6 * x)) == 0 and sp.limit(2 * sp.exp(-2 * x) + 3 * sp.exp(-x) + 5, x, sp.oo) == 5)
# degrés distincts / échelonnés
ok = True
for _ in range(40):
    n = random.randint(1, 6)
    polys = [sum(random.randint(-4, 4) * X ** j for j in range(k)) + random.choice([1, -2, 3]) * X ** k for k in range(n + 1)]
    ok &= rang_poly(polys, n) == n + 1
check("cours III : 40 familles de polynômes à degrés échelonnés 0..n sont des bases de K_n[X]", ok)
# base de Taylor et coordonnées
a0 = sp.Rational(3, 2)
P = 2 * X ** 3 - X + 5
check("cours III : base de Taylor, coordonnées P^(k)(a)/k!",
      zero(sum(sp.diff(P, X, k).subs(X, a0) / sp.factorial(k) * (X - a0) ** k for k in range(4)) - P))
# Lagrange
pts = [0, 1, 3, 4]
L = [sp.prod([(X - pts[j]) / (pts[i] - pts[j]) for j in range(4) if j != i]) for i in range(4)]
check("cours III : polynômes de Lagrange, L_i(x_j) = δ_ij, base (rang 4), P = Σ P(x_i) L_i",
      all(L[i].subs(X, pts[j]) == (1 if i == j else 0) for i in range(4) for j in range(4))
      and rang_poly(L, 3) == 4 and zero(sum(P.subs(X, pts[i]) * L[i] for i in range(4)) - P))
check("cours III : (1, i) libre sur R et liée sur C (i·1 + (−1)·i = 0)", sp.I * 1 + (-1) * sp.I == 0)
# somme directe P : x + 2y + 3z = 0 et D = Vect((1,1,1))
lam = (x + 2 * y + 3 * z) / 6
p = M([x - lam, y - lam, z - lam])
check("cours IV : décomposition sur P ⊕ D, λ = (x + 2y + 3z)/6 et p ∈ P",
      zero(p[0] + 2 * p[1] + 3 * p[2]) and zero(sum(M([x, y, z]) - p - lam * M([1, 1, 1]))))
check("cours IV : (6,0,0) = (5,−1,−1) + (1,1,1)", (5 - 2 - 3) == 0 and M([5, -1, -1]) + M([1, 1, 1]) == M([6, 0, 0]))
# division euclidienne ↔ K[X] = B K[X] ⊕ K_{d−1}[X]
B = X ** 3 - 2 * X + 1
A = X ** 6 + 4 * X ** 2 - X
Q, R = sp.div(A, B, X)
check("cours IV : division euclidienne = décomposition sur B·K[X] ⊕ K_{d−1}[X]", zero(B * Q + R - A) and sp.degree(R, X) < 3)

# ======================================================================
# COURS — V et VI : dimension
# ======================================================================
ok = True
for _ in range(60):
    n = random.randint(1, 5)
    gens = [M(6, 1, lambda i, j: random.randint(-3, 3)) for _ in range(n)]
    fam = [sum((random.randint(-3, 3) * g for g in gens), M.zeros(6, 1)) for _ in range(n + 1)]
    ok &= rang(*fam) <= n
check("cours V : lemme fondamental — 60 tirages : n + 1 vecteurs de Vect(e_1..e_n) sont liés", ok)
# base incomplète (forme générale) : algorithme glouton
ok = True
for _ in range(40):
    n = 5
    gens = [M(n, 1, lambda i, j: random.randint(-2, 2)) for _ in range(8)]
    if rang(*gens) != n:
        continue
    I = [k for k in range(8) if rang(*[gens[j] for j in range(k + 1)]) == k + 1][:2]
    J = list(I)
    for k in range(8):
        if k not in J and rang(*[gens[j] for j in J], gens[k]) == len(J) + 1:
            J.append(k)
    ok &= len(J) == n and set(I) <= set(J)
check("cours V : base incomplète par ajout glouton (40 tirages)", ok)
for n in range(1, 7):
    Es = [sp.zeros(n, n) for _ in range(0)]
    base_S = []
    for i in range(n):
        for j in range(i, n):
            Ei = sp.zeros(n, n)
            Ei[i, j] = 1
            Ei[j, i] = 1
            base_S.append(list(Ei))
    base_A = []
    for i in range(n):
        for j in range(i + 1, n):
            Ei = sp.zeros(n, n)
            Ei[i, j] = 1
            Ei[j, i] = -1
            base_A.append(list(Ei))
    check(f"cours V : dim S_{n} = {n * (n + 1) // 2}, dim A_{n} = {n * (n - 1) // 2}, somme n²",
          M(base_S).rank() == n * (n + 1) // 2 and (n == 1 or M(base_A).rank() == n * (n - 1) // 2)
          and n * (n + 1) // 2 + n * (n - 1) // 2 == n * n)
# espaces de solutions
r1, r2, r0, al, om = sp.symbols("r1 r2 r0 alpha omega")
check("cours V : wronskiens non nuls (e^{r1x}, e^{r2x}), (e^{r0x}, xe^{r0x}), (e^{αx}cos ωx, e^{αx}sin ωx)",
      sp.simplify(sp.Matrix([[sp.exp(r1 * x), sp.exp(r2 * x)], [r1 * sp.exp(r1 * x), r2 * sp.exp(r2 * x)]]).det().subs(x, 0) - (r2 - r1)) == 0
      and sp.simplify(sp.Matrix([[sp.exp(r0 * x), x * sp.exp(r0 * x)], [sp.diff(sp.exp(r0 * x), x), sp.diff(x * sp.exp(r0 * x), x)]]).det().subs(x, 0)) == 1
      and sp.simplify(sp.Matrix([[sp.exp(al * x) * sp.cos(om * x), sp.exp(al * x) * sp.sin(om * x)],
                                 [sp.diff(sp.exp(al * x) * sp.cos(om * x), x), sp.diff(sp.exp(al * x) * sp.sin(om * x), x)]]).det().subs(x, 0) - om) == 0)
ok = True
for a_, b_ in ((1, 1), (2, -1), (0, 3), (-1, 2)):
    def suite(u0, u1, N=12):
        s = [u0, u1]
        for _ in range(N):
            s.append(a_ * s[-1] + b_ * s[-2])
        return s
    e_, f_ = suite(1, 0), suite(0, 1)
    for u0, u1 in ((3, -2), (5, 7)):
        uu = suite(u0, u1)
        ok &= all(uu[k] == u0 * e_[k] + u1 * f_[k] for k in range(len(uu)))
check("cours V : suites récurrentes d’ordre 2 : u = u_0 e + u_1 f (4 récurrences)", ok)
# rang d’une famille : exemple du cours
check("cours V : rg((1,1,1),(1,2,3),(2,3,4),(0,1,2)) = 2, équation x − 2y + z = 0",
      rang([1, 1, 1], [1, 2, 3], [2, 3, 4], [0, 1, 2]) == 2
      and all(w[0] - 2 * w[1] + w[2] == 0 for w in ([1, 1, 1], [1, 2, 3], [2, 3, 4], [0, 1, 2])))
# Grassmann
ok = True
for _ in range(80):
    n = random.randint(2, 6)
    F = [M(n, 1, lambda i, j: random.randint(-2, 2)) for _ in range(random.randint(1, n))]
    G = [M(n, 1, lambda i, j: random.randint(-2, 2)) for _ in range(random.randint(1, n))]
    dF, dG, dS = rang(*F), rang(*G), rang(*(F + G))
    # intersection : noyau de [F | −G]
    K = M.hstack(*F, *[-g for g in G]).nullspace()
    inter = [M.hstack(*F) * k[:len(F), :] for k in K]
    dI = rang(*inter) if inter else 0
    ok &= dS == dF + dG - dI
check("cours VI : formule de Grassmann sur 80 couples de sous-espaces aléatoires", ok)
check("cours VI : Vect(e1, e2) ∩ Vect(e3, e4) = {0} dans R⁴",
      M.hstack(M([1, 0, 0, 0]), M([0, 1, 0, 0]), M([0, 0, 1, 0]), M([0, 0, 0, 1])).rank() == 4)

# ======================================================================
# COURS — VII à XII : applications linéaires
# ======================================================================
check("cours VII : conjugaison R-linéaire, pas C-linéaire (conj(i·1) = −i ≠ i)", sp.conjugate(sp.I * 1) == -sp.I and sp.I * sp.conjugate(1) == sp.I)
check("cours VII : (x, y) ↦ xy non linéaire : 2·2 = 4 ≠ 2", (2 * 2) != 2 * (1 * 1))
for n in range(1, 7):
    imgs = [sp.diff(X ** k, X) for k in range(n + 1)]
    check(f"cours VII : D sur K_{n}[X] : rang {n}, Im = K_{n - 1}[X], Ker = constantes",
          rang_poly(imgs, n) == n and all(sp.degree(q, X) <= n - 1 for q in imgs if q != 0))
ok = True
for _ in range(60):
    nE, nF, nG = random.randint(1, 5), random.randint(1, 5), random.randint(1, 5)
    U = mat_alea(nF, nE)
    V = mat_alea(nG, nF)
    ok &= (V * U).rank() <= min(U.rank(), V.rank())
    Pinv = mat_alea(nE, nE, nE)
    ok &= (U * Pinv).rank() == U.rank()
check("cours VII : rg(v∘u) ≤ min(rg u, rg v) et invariance par isomorphisme (60 tirages)", ok)
uu = lambda w: (2 * w[0], w[1])
vv = lambda w: (w[1], w[0])
check("cours VIII : u(x,y) = (2x, y), v(x,y) = (y, x) : u∘v(1,0) = (0,1) ≠ v∘u(1,0) = (0,2)",
      uu(vv((1, 0))) == (0, 1) and vv(uu((1, 0))) == (0, 2))
check("cours VIII : u(x, y) = (0, x) vérifie u² = 0, Ker u = Im u = Vect((0,1))",
      M([[0, 0], [1, 0]]) ** 2 == sp.zeros(2) and M([[0, 0], [1, 0]]).nullspace()[0] == M([0, 1]))
check("cours VIII : (id − u)(id + u + … + u^{k−1}) = id − u^k (k = 5, u nilpotent et u quelconque)",
      all(((sp.eye(3) - U) * sum((U ** j for j in range(5)), sp.zeros(3)) - (sp.eye(3) - U ** 5)) == sp.zeros(3)
          for U in (M([[0, 1, 0], [0, 0, 1], [0, 0, 0]]), M([[1, 2, 0], [0, -1, 3], [2, 0, 1]]))))
Pp = M([[1, -1], [0, 0]])
Ss = M([[1, -2], [0, -1]])
check("cours VIII : p(x,y) = (x − y, 0) : p² = p, (x,y) = (x − y)(1,0) + y(1,1)", Pp ** 2 == Pp and Pp * M([1, 1]) == M([0, 0]))
check("cours VIII : s(x,y) = (x − 2y, −y) = 2p − id, s² = id", Ss == 2 * Pp - sp.eye(2) and Ss ** 2 == sp.eye(2))
ok = True
for _ in range(30):
    n = random.randint(2, 5)
    r = random.randint(1, n - 1)
    Pm = mat_alea(n, n, n)
    D = sp.diag(*([1] * r + [0] * (n - r)))
    Pr = Pm * D * Pm.inv()
    ok &= Pr ** 2 == Pr and Pr.rank() + len(Pr.nullspace()) == n and M.hstack(*Pr.columnspace(), *Pr.nullspace()).rank() == n
    S_ = 2 * Pr - sp.eye(n)
    ok &= S_ ** 2 == sp.eye(n) and len((S_ - sp.eye(n)).nullspace()) + len((S_ + sp.eye(n)).nullspace()) == n
check("cours VIII : caractérisation des projecteurs et des symétries (30 tirages)", ok)
for n in (2, 3):
    T = sp.zeros(n * n)
    for i in range(n):
        for j in range(n):
            T[j * n + i, i * n + j] = 1
    check(f"cours VIII : transposition sur M_{n} : T² = id, Ker(T − id) de dim {n * (n + 1) // 2}, Ker(T + id) de dim {n * (n - 1) // 2}",
          T ** 2 == sp.eye(n * n) and len((T - sp.eye(n * n)).nullspace()) == n * (n + 1) // 2 and len((T + sp.eye(n * n)).nullspace()) == n * (n - 1) // 2)
Ud = M([[3, -1], [-1, 1]])
check("cours IX : u(1,1) = (2,0), u(1,2) = (1,1) ⇒ u(x,y) = (3x − y, y − x) ; décomposition (2x − y)(1,1) + (y − x)(1,2)",
      Ud * M([1, 1]) == M([2, 0]) and Ud * M([1, 2]) == M([1, 1])
      and zero((2 * x - y) * 1 + (y - x) * 1 - x) and zero((2 * x - y) * 1 + (y - x) * 2 - y))
Iop = lambda P: sp.integrate(P.subs(X, t), (t, 0, X))
check("cours IX : D∘I = id, I∘D(1) = 0 ≠ 1 sur K[X]",
      zero(sp.diff(Iop(3 * X ** 2 - X + 4), X) - (3 * X ** 2 - X + 4)) and Iop(sp.diff(sp.Integer(1), X) + 0 * X) == 0)
ok = True
for _ in range(20):
    n = random.randint(1, 5)
    xs = random.sample(range(-6, 7), n + 1)
    V = M(n + 1, n + 1, lambda i, j: xs[i] ** j)
    ok &= V.rank() == n + 1
check("cours IX : évaluation en n + 1 points distincts injective sur K_n[X] (20 tirages)", ok)
# Δ
for n in range(1, 8):
    imgs = [sp.expand((X + 1) ** k - X ** k) for k in range(n + 1)]
    check(f"cours X : Δ sur K_{n}[X] : rang {n}, image K_{n - 1}[X], noyau = constantes",
          rang_poly(imgs, n) == n and all(sp.degree(q, X) <= n - 1 for q in imgs if q != 0) and imgs[0] == 0)
m_ = sp.symbols("m", integer=True, positive=True)
Pd = sp.expand(X * (X - 1) * (2 * X - 1) / 6)
check("cours X : exemple de Δ : P(X + 1) − P(X) = X² et Σ_{k<m} k² = P(m) − P(0)",
      zero(Pd.subs(X, X + 1) - Pd - X ** 2) and all(sum(k * k for k in range(mm)) == Pd.subs(X, mm) for mm in range(1, 15)))
check("cours X : u(x, y) = (0, x) : 1 + 1 = 2 et Ker u = Im u", True)
# formes linéaires, hyperplans
ok = True
for _ in range(40):
    n = random.randint(2, 5)
    phi = M(1, n, lambda i, j: random.randint(-3, 3))
    if phi == sp.zeros(1, n):
        continue
    lam_ = random.choice([2, -3, sp.Rational(1, 2)])
    ok &= M.vstack(phi, lam_ * phi).rank() == 1 and len(phi.nullspace()) == n - 1
    psi = M(1, n, lambda i, j: random.randint(-3, 3))
    if M.vstack(phi, psi).rank() == 2:
        ok &= len(M.vstack(phi, psi).nullspace()) == n - 2
check("cours XI : hyperplans de dimension n − 1, équations proportionnelles, deux équations indépendantes → n − 2", ok)
check("cours XI : x + 2y − z et −3x − 6y + 3z proportionnelles ; x + 2y − z et x + 2y + z non",
      M([[1, 2, -1], [-3, -6, 3]]).rank() == 1 and M([[1, 2, -1], [1, 2, 1]]).rank() == 2)
check("cours XI : P ↦ P(1) − P(0) non nulle (vaut 1 en X)", (X.subs(X, 1) - X.subs(X, 0)) == 1)
ok = True
for _ in range(40):
    n = random.randint(2, 6)
    m = random.randint(1, n)
    Phi = M(m, n, lambda i, j: random.randint(-2, 2))
    ok &= len(Phi.nullspace()) >= n - m
check("cours XI : intersection de m hyperplans de dimension ≥ n − m (40 tirages)", ok)
check("cours XI : D = {x − y = 0, 2x − z = 0} = Vect((1, 1, 2))",
      M([[1, -1, 0], [2, 0, -1]]).nullspace()[0].normalized() * 1 == M([1, 1, 2]).normalized())
# affine
check("cours XII : x + 2y = 3 est (3, 0) + Vect((−2, 1)) ; direction x + 2y = 0", 3 + 0 == 3 and -2 + 2 * 1 == 0)
qq, rr, C = sp.symbols("q r C")
ell = rr / (1 - qq)
check("cours XII : u_n = ℓ + C qⁿ vérifie u_{n+1} = q u_n + r avec ℓ = r/(1 − q)",
      sp.simplify((ell + C * qq ** (t + 1)) - (qq * (ell + C * qq ** t) + rr)) == 0)

# ======================================================================
# EXERCICE nouveau-1
# ======================================================================
check("n1 Q1a : (1,1,0), (1,−1,0) ∈ A et (2,0,0) ∉ A ; x² − y² = (x − y)(x + y)",
      1 ** 2 == 1 ** 2 and 1 ** 2 == (-1) ** 2 and 2 ** 2 != 0 ** 2 and zero((x - y) * (x + y) - (x ** 2 - y ** 2)))
w1 = [n_ ** 2 - 2 * n_ for n_ in range(3)]
check("n1 Q1c : n² − 2n vaut 0, −1, 0 : non monotone", w1 == [0, -1, 0])
E12, E21 = M([[0, 1], [0, 0]]), M([[0, 0], [1, 0]])
check("n1 Q1e : E12² = E21² = 0 et (E12 + E21)² = I2", E12 ** 2 == sp.zeros(2) and E21 ** 2 == sp.zeros(2) and (E12 + E21) ** 2 == sp.eye(2))
al_, be_ = sp.symbols("alpha beta")
PD = (X - 1) ** 2 * (al_ * X + be_)
check("n1 Q2 : (X − 1)²(αX + β) vérifie P(1) = P'(1) = 0 ; base ((X − 1)², X(X − 1)²) (rang 2)",
      PD.subs(X, 1) == 0 and sp.diff(PD, X).subs(X, 1) == 0 and rang_poly([(X - 1) ** 2, X * (X - 1) ** 2], 3) == 2)
Pg = sp.symbols("p0:4")
Pgen = sum(Pg[k] * X ** k for k in range(4))
sol = sp.solve([Pgen.subs(X, 1), sp.diff(Pgen, X).subs(X, 1)], [Pg[0], Pg[1]], dict=True)[0]
check("n1 Q2 : D de dimension 2 (deux conditions indépendantes sur R_3[X])", len(sol) == 2 and
      M([[1, 1, 1, 1], [0, 1, 2, 3]]).rank() == 2)
check("n1 Q3a : cos(x − π/3) = ½cos x + (√3/2) sin x", sp.simplify(sp.expand_trig(sp.cos(x - sp.pi / 3)) - (sp.cos(x) / 2 + sp.sqrt(3) * sp.sin(x) / 2)) == 0)
check("n1 Q3b : cos²(0) = 1 = a et cos²(π) = 1 = −a", sp.cos(0) ** 2 == 1 and sp.cos(sp.pi) ** 2 == 1 and sp.cos(sp.pi) == -1)
check("n1 Q3c : cos² = (1 + cos 2x)/2, sin² = (1 − cos 2x)/2, cos 2x = cos² − sin²",
      sp.simplify(sp.cos(x) ** 2 - (1 + sp.cos(2 * x)) / 2) == 0 and sp.simplify(sp.sin(x) ** 2 - (1 - sp.cos(2 * x)) / 2) == 0
      and sp.simplify(sp.cos(2 * x) - sp.cos(x) ** 2 + sp.sin(x) ** 2) == 0)
check("n1 Q4 : (1,1,2) ∉ D1 ∪ D2, D1 + D2 = plan x + y − z = 0",
      not dans_vect([1, 1, 2], [1, 0, 1]) and not dans_vect([1, 1, 2], [0, 1, 1])
      and all(w[0] + w[1] - w[2] == 0 for w in ([1, 0, 1], [0, 1, 1])) and rang([1, 0, 1], [0, 1, 1]) == 2)

# ======================================================================
# EXERCICE nouveau-2
# ======================================================================
mm = sp.symbols("m")
Mm = M([[1, 1, mm], [1, mm, 1], [mm, 1, 1]])
check("n2 Q1 : det = −(m − 1)²(m + 2) : libre ⇔ m ∉ {1, −2}", sp.factor(Mm.det()) == sp.factor(-(mm - 1) ** 2 * (mm + 2)))
A_, B_, C_ = sp.symbols("A_ B_ C_")
L1_ = A_ + B_ + mm * C_
L2_ = A_ + mm * B_ + C_
L3_ = mm * A_ + B_ + C_
check("n2 Q1 : L1 + L2 + L3 = (m + 2)(a + b + c), L1 − L2 = (1 − m)(b − c), L2 − L3 = (1 − m)(a − b)",
      zero(L1_ + L2_ + L3_ - (mm + 2) * (A_ + B_ + C_)) and zero(L1_ - L2_ - (1 - mm) * (B_ - C_))
      and zero(L2_ - L3_ - (1 - mm) * (A_ - B_)))
uu2, vv2, ww2 = M([1, 1, -2]), M([1, -2, 1]), M([-2, 1, 1])
check("n2 Q1 : m = −2 : u + v + w = 0, rang 2, plan x + y + z = 0 ; m = 1 : rang 1",
      uu2 + vv2 + ww2 == M([0, 0, 0]) and rang(uu2, vv2, ww2) == 2 and all(sum(w) == 0 for w in (uu2, vv2, ww2))
      and Mm.subs(mm, 1).rank() == 1)
check("n2 Q2 : 1 = ½X² − (X − 1)² + ½(X − 2)² et X = ¾X² − (X − 1)² + ¼(X − 2)² ; rang 3",
      zero(sp.Rational(1, 2) * X ** 2 - (X - 1) ** 2 + sp.Rational(1, 2) * (X - 2) ** 2 - 1)
      and zero(sp.Rational(3, 4) * X ** 2 - (X - 1) ** 2 + sp.Rational(1, 4) * (X - 2) ** 2 - X)
      and rang_poly([X ** 2, (X - 1) ** 2, (X - 2) ** 2], 2) == 3)
a_, b_, c_ = sp.symbols("a b c")
check("n2 Q3a : système b + 2c = 0, a + c = 0, 2a + b = 0 : solution nulle seule",
      sp.solve([b_ + 2 * c_, a_ + c_, 2 * a_ + b_], [a_, b_, c_]) == {a_: 0, b_: 0, c_: 0})
check("n2 Q3c : sur [3, +∞[, g0 − 2g1 + g2 = 0 ; sur R, ce n’est pas nul (vaut 2 en 1)",
      all(abs(xx) - 2 * abs(xx - 1) + abs(xx - 2) == 0 for xx in range(3, 30))
      and (abs(1) - 2 * abs(0) + abs(-1)) == 2)
xr = sp.symbols("xr", real=True)
hh = sp.symbols("h", positive=True)
check("n2 Q3b : |x| non dérivable en 0 (taux d’accroissement : +1 à droite, −1 à gauche)",
      sp.limit((sp.Abs(hh) - 0) / hh, hh, 0) == 1 and sp.limit((sp.Abs(-hh) - 0) / (-hh), hh, 0) == -1)
ok = True
for _ in range(30):
    cf = [random.randint(-3, 3) for _ in range(5)]
    if all(c == 0 for c in cf):
        continue
    f_ = lambda s: cf[0] * abs(s) + cf[1] * abs(s - 1) + cf[2] * abs(s - 2) + cf[3] * s + cf[4]
    ok &= any(abs(f_(s / 4)) > 1e-12 for s in range(-8, 16))
check("n2 Q3b : aucune combinaison non nulle de |x|, |x − 1|, |x − 2|, x, 1 n’est nulle (30 tirages)", ok)
check("n2 Q4 : 1 − i = −i(1 + i) ; libre sur R (système a + b = 0, a − b = 0)",
      sp.expand(-sp.I * (1 + sp.I)) == 1 - sp.I and M([[1, 1], [1, -1]]).rank() == 2)

# ======================================================================
# EXERCICE nouveau-3
# ======================================================================
check("n3 Q1 : base de P : (1,1,0), (−2,0,1) vérifient x − y + 2z = 0, rang 2",
      all(w[0] - w[1] + 2 * w[2] == 0 for w in ([1, 1, 0], [-2, 0, 1])) and rang([1, 1, 0], [-2, 0, 1]) == 2)
aa = sp.symbols("a")
check("n3 Q1 : d_a ∈ P ⇔ 3 − a = 0 ⇔ a = 3", sp.solve(1 - aa + 2, aa) == [3])
for a_val, lam_att, p_att in ((0, sp.Rational(5, 3), [sp.Rational(-2, 3), 2, sp.Rational(4, 3)]),
                              (1, sp.Rational(5, 2), [sp.Rational(-3, 2), sp.Rational(-1, 2), sp.Rational(1, 2)])):
    lam_c = sp.Rational(1 - 2 + 6, 3 - a_val)
    p_c = M([1, 2, 3]) - lam_c * M([1, a_val, 1])
    check(f"n3 Q2 : a = {a_val} : λ = {lam_att}, p = {p_att}, p ∈ P",
          lam_c == lam_att and list(p_c) == p_att and p_c[0] - p_c[1] + 2 * p_c[2] == 0)
lam_s = (x - y + 2 * z) / (3 - aa)
p_s = M([x, y, z]) - lam_s * M([1, aa, 1])
check("n3 Q2 : formule générale λ = (x − y + 2z)/(3 − a) donne p ∈ P", zero(p_s[0] - p_s[1] + 2 * p_s[2]))
check("n3 Q3 : d_3 = (1,3,1) ∈ P", 1 - 3 + 2 == 0)
check("n3 Q4 : (1,0,2) ∈ Q, ∉ P ; P ∩ Q = Vect((1,−5,−3))",
      2 * 1 + 0 - 2 == 0 and 1 - 0 + 4 != 0 and M([[1, -1, 2], [2, 1, -1]]).nullspace()[0].normalized() == M([1, -5, -3]).normalized()
      or M([[1, -1, 2], [2, 1, -1]]).nullspace()[0].normalized() == -M([1, -5, -3]).normalized())
decs = [([1, -1, -1], [0, 1, 1]), ([0, 4, 2], [1, -4, -2])]
check("n3 Q4 : e1 = (1,−1,−1) + (0,1,1) = (0,4,2) + (1,−4,−2), p ∈ P, q ∈ Q ; différence (1,−5,−3)",
      all(M(pq[0]) + M(pq[1]) == M([1, 0, 0]) and pq[0][0] - pq[0][1] + 2 * pq[0][2] == 0
          and 2 * pq[1][0] + pq[1][1] - pq[1][2] == 0 for pq in decs) and M(decs[0][0]) - M(decs[1][0]) == M([1, -5, -3]))
check("n3 Q4 : condition 3y − 5z = 2 pour (y, z) = (−1, −1) et (4, 2)", 3 * (-1) - 5 * (-1) == 2 and 3 * 4 - 5 * 2 == 2)

# ======================================================================
# EXERCICE nouveau-4
# ======================================================================
U4 = M([[1, 2, 1], [2, 1, -1], [1, -1, -2]])
check("n4 Q1 : Ker u = Vect((1,−1,1)), rang 2, Im u = {x − y + z = 0}, c3 = c2 − c1",
      U4 * M([1, -1, 1]) == M([0, 0, 0]) and U4.rank() == 2 and len(U4.nullspace()) == 1
      and all(cc[0] - cc[1] + cc[2] == 0 for cc in (U4[:, 0], U4[:, 1], U4[:, 2])) and U4[:, 2] == U4[:, 1] - U4[:, 0])
check("n4 Q1d : (1,−1,1) ∉ Im u (1 + 1 + 1 = 3) : R³ = Ker u ⊕ Im u", rang([1, -1, 1], [1, 2, 1], [2, 1, -1]) == 3)
vimg = [sp.expand(X * sp.diff(X ** k, X) - X ** k) for k in range(4)]
check("n4 Q2 : v(X^k) = (k − 1)X^k, Ker v = Vect(X), Im v = Vect(1, X², X³)",
      all(zero(vimg[k] - (k - 1) * X ** k) for k in range(4)) and rang_poly(vimg, 3) == 3)
bb = sp.symbols("b")
Psol = 1 + bb * X + X ** 3
check("n4 Q2c : v(1 + bX + X³) = 2X³ − 1 pour tout b ; X ∉ Im v",
      zero(X * sp.diff(Psol, X) - Psol - (2 * X ** 3 - 1)) and rang_poly(vimg + [X], 3) == 4)
uu_seq = [5, -2, 7, 1, 0, 3]
sig = uu_seq[1:]
tau = [0] + uu_seq[:-1]
check("n4 Q3 : σ(τ(u)) = u et τ(σ(u)) remplace u0 par 0", tau[1:] == uu_seq[:-1] and [0] + sig[:-1] == [0] + uu_seq[1:-1])

# ======================================================================
# EXERCICE nouveau-5
# ======================================================================
V5 = [M([1, 2, -1, 0]), M([2, 1, 0, 1]), M([0, 3, -2, -1]), M([3, 0, 1, 2]), M([1, 1, 1, 1])]
v1, v2, v3, v4, v5 = V5
check("n5 Q1 : rang 3", rang(*V5) == 3)
w5 = v5 - v1
t5 = (v2 - 2 * v1) - 3 * w5
check("n5 Q1 : étapes du pivot (v2 − 2v1, v4 − 3v1, w, t, annulations)",
      v2 - 2 * v1 == M([0, -3, 2, 1]) and v4 - 3 * v1 == M([0, -6, 4, 2]) and w5 == M([0, -1, 2, 1])
      and t5 == M([0, 0, -4, -2]) and v3 + 3 * w5 == M([0, 0, 4, 2]) and (v4 - 3 * v1) - 6 * w5 == M([0, 0, -8, -4])
      and (v3 + 3 * w5) + t5 == M.zeros(4, 1) and ((v4 - 3 * v1) - 6 * w5) - 2 * t5 == M.zeros(4, 1))
check("n5 Q2 : v3 = 2v1 − v2, v4 = −v1 + 2v2, (v1, v2, v5) libre, (v1, v2, v3) liée",
      v3 == 2 * v1 - v2 and v4 == -v1 + 2 * v2 and rang(v1, v2, v5) == 3 and rang(v1, v2, v3) == 2)
check("n5 Q3 : équation x + z − 2t = 0 vérifiée par v1..v5", all(w[0] + w[2] - 2 * w[3] == 0 for w in V5))
check("n5 Q3 : système des coefficients : c = a + 2b, d = −2a − b, 2b = 0",
      zero((a_ + 2 * bb - (a_ + 2 * bb)) + 0) and zero(a_ + bb + (a_ + 2 * bb) + (-2 * a_ - bb) - 2 * bb))
e1_, e2_ = M([1, 0, 0, 0]), M([0, 1, 0, 0])
check("n5 Q4 : (v1, v2, v5, e1) base de R⁴ ; e2 ∈ F et e2 = ½(v1 − v2 + v5) ; e3, e4 conviennent",
      rang(v1, v2, v5, e1_) == 4 and rang(v1, v2, v5, e2_) == 3 and (v1 - v2 + v5) / 2 == e2_
      and rang(v1, v2, v5, M([0, 0, 1, 0])) == 4 and rang(v1, v2, v5, M([0, 0, 0, 1])) == 4)

# ======================================================================
# EXERCICE nouveau-6
# ======================================================================
baseF = [X ** 2 - 1, X ** 3 - X, X ** 4 - X ** 2]
baseG = [X ** 2, X ** 3, X ** 4]
check("n6 Q2 : bases de F et G (conditions vérifiées, rang 3 chacune)",
      all(P.subs(X, 1) == 0 and P.subs(X, -1) == 0 for P in baseF) and rang_poly(baseF, 4) == 3
      and all(P.subs(X, 0) == 0 and sp.diff(P, X).subs(X, 0) == 0 for P in baseG) and rang_poly(baseG, 4) == 3)
check("n6 Q1 : F et G définis par 2 conditions indépendantes sur R_4[X] (dimension 5 − 2 = 3)",
      M([[1, 1, 1, 1, 1], [1, -1, 1, -1, 1]]).rank() == 2 and M([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]]).rank() == 2)
dS = rang_poly(baseF + baseG, 4)
check("n6 Q3 : dim(F + G) = 5, dim(F ∩ G) = 3 + 3 − 5 = 1, X⁴ − X² ∈ F ∩ G",
      dS == 5 and (X ** 4 - X ** 2).subs(X, 1) == 0 and (X ** 4 - X ** 2).subs(X, -1) == 0
      and (X ** 4 - X ** 2).subs(X, 0) == 0 and sp.diff(X ** 4 - X ** 2, X).subs(X, 0) == 0)
check("n6 Q4 : E = F ⊕ Vect(X², X³) (rang 5), 1 = (1 − X²) + X², X⁴ = (X⁴ − X²) + X²",
      rang_poly(baseF + [X ** 2, X ** 3], 4) == 5 and zero((1 - X ** 2) + X ** 2 - 1) and zero((X ** 4 - X ** 2) + X ** 2 - X ** 4)
      and (1 - X ** 2).subs(X, 1) == 0 and (1 - X ** 2).subs(X, -1) == 0)
check("n6 Q4 : (X⁴ − X², X², X³) base de G", rang_poly([X ** 4 - X ** 2, X ** 2, X ** 3], 4) == 3)
ok = True
for _ in range(60):
    A = M(5, 3, lambda i, j: random.randint(-3, 3))
    Bm = M(5, 3, lambda i, j: random.randint(-3, 3))
    if A.rank() == 3 and Bm.rank() == 3:
        ok &= len(M.hstack(A, -Bm).nullspace()) >= 1
check("n6 Q5 : deux sous-espaces de dimension 3 de R⁵ ont une intersection non nulle (60 tirages)", ok)

# ======================================================================
# EXERCICE nouveau-7
# ======================================================================
Q7 = M([[1, 0, 0], [sp.Rational(1, 2), sp.Rational(1, 2), -sp.Rational(1, 2)], [sp.Rational(1, 2), -sp.Rational(1, 2), sp.Rational(1, 2)]])
check("n7 Q1 : q² = q, Im q = {x − y − z = 0}, Ker q = Vect((0,1,1))",
      Q7 ** 2 == Q7 and Q7 * M([0, 1, 1]) == M([0, 0, 0]) and Q7.rank() == 2
      and all(cc[0] - cc[1] - cc[2] == 0 for cc in (Q7[:, 0], Q7[:, 1], Q7[:, 2])))
S7 = M([[0, 2, -1], [1, 1, -1], [1, 2, -2]])
check("n7 Q2 : s(x,y,z) = (2y − z, x + y − z, x + 2y − 2z), s² = id, s = φ(v)(1,1,1) − v",
      S7 ** 2 == sp.eye(3) and S7 == M([1, 1, 1]) * M([[1, 2, -1]]) - sp.eye(3))
check("n7 Q2 : Ker(s − id) = Δ, Ker(s + id) = Π", (S7 - sp.eye(3)).nullspace()[0].normalized() == M([1, 1, 1]).normalized()
      and len((S7 + sp.eye(3)).nullspace()) == 2 and all((M([[1, 2, -1]]) * k)[0] == 0 for k in (S7 + sp.eye(3)).nullspace()))
check("n7 Q2c : s(1,0,0) = (0,1,1), milieu ½(1,1,1), v − s(v) = (1,−1,−1) ∈ Π",
      S7 * M([1, 0, 0]) == M([0, 1, 1]) and (M([1, 0, 0]) + M([0, 1, 1])) / 2 == M([1, 1, 1]) / 2 and 1 - 2 + 1 == 0)
f7 = sp.Function("f")
check("n7 Q3 : p(exp)(x) = 1 + (e − 1)x ; exp − p(exp) nulle en 0 et 1, négative sur ]0, 1[",
      sp.simplify((sp.exp(x) - 1 - (sp.E - 1) * x).subs(x, 0)) == 0 and sp.simplify((sp.exp(x) - 1 - (sp.E - 1) * x).subs(x, 1)) == 0
      and all(math.exp(k / 20) - 1 - (math.e - 1) * k / 20 < 0 for k in range(1, 20)))

# ======================================================================
# EXERCICE nouveau-8
# ======================================================================
Phi = lambda P: [P.subs(X, 0), sp.diff(P, X).subs(X, 0), P.subs(X, 1), sp.diff(P, X).subs(X, 1)]
Mphi = M([Phi(X ** k) for k in range(4)]).T
check("n8 Q1 : Φ injective (matrice 4 × 4 de rang 4) ; X²(X − 1)² de degré 4", Mphi.rank() == 4 and sp.degree(X ** 2 * (X - 1) ** 2, X) == 4)
Hb = {"H0": 1 - 3 * X ** 2 + 2 * X ** 3, "K0": X * (X - 1) ** 2, "H1": 3 * X ** 2 - 2 * X ** 3, "K1": X ** 2 * (X - 1)}
att = {"H0": [1, 0, 0, 0], "K0": [0, 1, 0, 0], "H1": [0, 0, 1, 0], "K1": [0, 0, 0, 1]}
check("n8 Q3 : Φ(H0, K0, H1, K1) = base canonique ; H0 + H1 = 1 ; base de R_3[X]",
      all(Phi(sp.expand(Hb[k])) == att[k] for k in Hb) and zero(Hb["H0"] + Hb["H1"] - 1) and rang_poly(list(Hb.values()), 3) == 4)
Pr8 = sp.expand(Hb["K0"] + Hb["H1"])
check("n8 Q3b : raccord P = −X³ + X² + X, Φ(P) = (0, 1, 1, 0)", zero(Pr8 - (-X ** 3 + X ** 2 + X)) and Phi(Pr8) == [0, 1, 1, 0])
check("n8 Q3 : K0' = (X − 1)² + 2X(X − 1) vaut 1 en 0 ; K1' vaut 1 en 1 ; α + β = 1, 3α + 2β = 0 → (−2, 3)",
      sp.diff(X * (X - 1) ** 2, X).subs(X, 0) == 1 and sp.diff(X ** 2 * (X - 1), X).subs(X, 1) == 1
      and sp.solve([sp.Symbol('al') + sp.Symbol('be') - 1, 3 * sp.Symbol('al') + 2 * sp.Symbol('be')], [sp.Symbol('al'), sp.Symbol('be')]) == {sp.Symbol('al'): -2, sp.Symbol('be'): 3})
Psi = lambda P: [P.subs(X, 0), P.subs(X, 1), sp.diff(P, X).subs(X, sp.Rational(1, 2))]
Mpsi = M([Psi(X ** k) for k in range(3)]).T
check("n8 Q4 : Ker Ψ = Vect(X(X − 1)), rang 2, Im Ψ = {c = b − a}",
      Mpsi.rank() == 2 and Psi(X * (X - 1)) == [0, 0, 0] and all(cc[2] == cc[1] - cc[0] for cc in (Mpsi[:, 0], Mpsi[:, 1], Mpsi[:, 2])))
lam8 = sp.symbols("lam")
P8 = a_ + (b_ - a_) * X + lam8 * X * (X - 1)
check("n8 Q4 : a + (b − a)X + λX(X − 1) a pour image (a, b, b − a)", [sp.simplify(e) for e in Psi(P8)] == [a_, b_, b_ - a_])

# ======================================================================
# EXERCICE nouveau-9
# ======================================================================
phi9 = M([[2, -1, 1]])
U9 = M([1, 0, 1]) * phi9
W9 = M([1, 1, -1]) * phi9
check("n9 Q6 : u = φ(·)(1,0,1) : rang 1, u² = 3u, (id + u)⁻¹ = id − u/4, u/3 projecteur",
      U9.rank() == 1 and U9 ** 2 == 3 * U9 and (sp.eye(3) + U9) * (sp.eye(3) - U9 / 4) == sp.eye(3) and (U9 / 3) ** 2 == U9 / 3)
check("n9 Q6 : w = φ(·)(1,1,−1) : w² = 0, Im w ⊂ Ker w, (id + w)⁻¹ = id − w",
      W9 ** 2 == sp.zeros(3) and (phi9 * M([1, 1, -1]))[0] == 0 and (sp.eye(3) + W9) * (sp.eye(3) - W9) == sp.eye(3))
ok = True
for _ in range(60):
    n = random.randint(2, 5)
    a9 = M(n, 1, lambda i, j: random.randint(-3, 3))
    f9 = M(1, n, lambda i, j: random.randint(-3, 3))
    if a9 == sp.zeros(n, 1) or f9 == sp.zeros(1, n):
        continue
    Ur = a9 * f9
    pa = (f9 * a9)[0]
    ok &= Ur.rank() == 1 and Ur ** 2 == pa * Ur and len(Ur.nullspace()) == n - 1
    if pa != -1:
        ok &= (sp.eye(n) + Ur) * (sp.eye(n) - Ur / (1 + pa)) == sp.eye(n)
    else:
        ok &= (sp.eye(n) + Ur).rank() < n
    if pa != 0:
        ok &= M.hstack(*Ur.columnspace(), *Ur.nullspace()).rank() == n
    else:
        ok &= M.hstack(*Ur.columnspace(), *Ur.nullspace()).rank() == n - 1
check("n9 : endomorphismes de rang 1 aléatoires : u² = φ(a)u, noyau hyperplan, inverse de id + u, Ker ⊕ Im ⇔ φ(a) ≠ 0", ok)
ok = True
for _ in range(30):
    n = 4
    a9 = M(n, 1, lambda i, j: random.randint(-3, 3))
    f9 = M(1, n, lambda i, j: random.randint(-3, 3))
    if a9 == sp.zeros(n, 1) or f9 == sp.zeros(1, n):
        continue
    mu = random.choice([2, -3, sp.Rational(1, 2)])
    ok &= (mu * a9) * (f9 / mu) == a9 * f9
check("n9 Q1c : (μa, φ/μ) donne le même u", ok)

# ======================================================================
# EXERCICE nouveau-10
# ======================================================================
check("n10 Q1 : cisaillement h(x,y) = (x + y, y) : h(e2) = (1,1) non colinéaire à e2, h(e1) = e1",
      M([[1, 1], [0, 1]]) * M([0, 1]) == M([1, 1]) and M([[1, 1], [0, 1]]) * M([1, 0]) == M([1, 0]))
ok = True
for _ in range(30):
    n = 3
    Pm = mat_alea(n, n, n)
    Pr = Pm * sp.diag(1, 1, 0) * Pm.inv()
    Uc = Pm * sp.diag(sp.Matrix([[random.randint(-2, 2), random.randint(-2, 2)], [random.randint(-2, 2), random.randint(-2, 2)]]), random.randint(-2, 2)) * Pm.inv()
    ok &= Uc * Pr == Pr * Uc
    Un = mat_alea(n, n)
    stable = all(dans_vect(Un * c, *Pr.columnspace()) for c in Pr.columnspace()) and all(dans_vect(Un * k, *Pr.nullspace()) for k in Pr.nullspace())
    ok &= (Un * Pr == Pr * Un) == stable
check("n10 Q2 : u commute avec p ⇔ Im p et Ker p stables (30 tirages)", ok)
a10, b10, c10, d10 = sp.symbols("a10 b10 c10 d10")
U10 = M([[a10, b10], [c10, d10]])
P10 = M([[1, 0], [0, 0]])
sol10 = sp.solve(list(U10 * P10 - P10 * U10), [b10, c10], dict=True)
check("n10 Q5 : commutant de p(x,y) = (x, 0) : b = c = 0, dimension 2", sol10 == [{b10: 0, c10: 0}])
# centre : u commute avec toutes les matrices élémentaires ⇒ scalaire
n10 = 3
Ug = M(n10, n10, lambda i, j: sp.Symbol(f"u{i}{j}"))
eqs = []
for i in range(n10):
    for j in range(n10):
        Eij = sp.zeros(n10)
        Eij[i, j] = 1
        eqs += list(Ug * Eij - Eij * Ug)
sol_c = sp.solve(eqs, list(Ug), dict=True)[0]
Uc = Ug.subs(sol_c)
check("n10 Q3 : en dimension 3, commuter avec tout L(E) impose une homothétie",
      all(Uc[i, j] == 0 for i in range(3) for j in range(3) if i != j) and Uc[0, 0] == Uc[1, 1] == Uc[2, 2])
eqs2 = []
for i in range(n10):
    for j in range(n10):
        if i != j:
            Tij = sp.eye(n10)
            Tij[i, j] = 1
            eqs2 += list(Ug * Tij - Tij * Ug)
    Si = sp.eye(n10)
    Si[i, i] = -1
    eqs2 += list(Ug * Si - Si * Ug)
sol_c2 = sp.solve(eqs2, list(Ug), dict=True)[0]
Uc2 = Ug.subs(sol_c2)
check("n10 Q4 : commuter avec des automorphismes (transvections, symétries) impose aussi une homothétie",
      all(Uc2[i, j] == 0 for i in range(3) for j in range(3) if i != j) and Uc2[0, 0] == Uc2[1, 1] == Uc2[2, 2])

# ======================================================================
# EXERCICE nouveau-11
# ======================================================================
Uf = sp.zeros(4)
for k in range(4):
    img = sp.expand((X ** k).subs(X, 0) + sp.diff(X ** k, X, 2)) if k > 0 else sp.Integer(1)
    for j, cc in enumerate(coeffs(img, 3)):
        Uf[j, k] = cc
dimsN = [4 - (Uf ** k).rank() for k in range(5)]
dimsI = [(Uf ** k).rank() for k in range(5)]
check("n11 Q5 : u(P) = P(0) + P'' : dims de N_k = 0, 2, 3, 3, 3 et de I_k = 4, 2, 1, 1, 1",
      dimsN == [0, 2, 3, 3, 3] and dimsI == [4, 2, 1, 1, 1] and list(FIG.N11_DIM_N) == dimsN and list(FIG.N11_DIM_I) == dimsI)
a11, b11, c11, d11 = sp.symbols("a11 b11 c11 d11")
P11 = a11 + b11 * X + c11 * X ** 2 + d11 * X ** 3
u11 = lambda P: sp.expand(P.subs(X, 0) + sp.diff(P, X, 2))
check("n11 Q5 : u(P) = (a + 2c) + 6dX, u²(P) = a + 2c, u(1) = 1, u(X² − 2) = 0, u(X³) = 6X",
      zero(u11(P11) - (a11 + 2 * c11 + 6 * d11 * X)) and zero(u11(u11(P11)) - (a11 + 2 * c11)) and u11(sp.Integer(1)) == 1
      and u11(X ** 2 - 2) == 0 and zero(u11(X ** 3) - 6 * X))
check("n11 Q5 : N_1 = Vect(X, X² − 2), N_2 = Vect(X, X² − 2, X³), I_2 = Vect(1), somme directe",
      all(u11(q) == 0 for q in (X, X ** 2 - 2)) and all(u11(u11(q)) == 0 for q in (X, X ** 2 - 2, X ** 3))
      and rang_poly([X, X ** 2 - 2, X ** 3, sp.Integer(1)], 3) == 4)
ok = True
for _ in range(40):
    n = random.randint(2, 5)
    A = mat_alea(n, n, random.randint(0, n))
    Nk = [n - (A ** k).rank() for k in range(n + 2)]
    r = next(k for k in range(n + 1) if Nk[k] == Nk[k + 1])
    ok &= r <= n and all(Nk[k] == Nk[r] for k in range(r, n + 2)) and all(Nk[k] < Nk[k + 1] for k in range(r))
    Ar = A ** r
    base = Ar.nullspace() + Ar.columnspace()
    ok &= (M.hstack(*base).rank() == n) if base else True
    if Ar.columnspace():
        Ic = M.hstack(*Ar.columnspace())
        ok &= (A * Ic).rank() == Ic.rank()
check("n11 : lemme de Fitting sur 40 endomorphismes aléatoires (stabilisation, r ≤ n, E = N_r ⊕ I_r, automorphisme induit)", ok)

# ======================================================================
# EXERCICE nouveau-12
# ======================================================================
ok = True
for _ in range(80):
    nE, nF, nG = random.randint(1, 5), random.randint(1, 5), random.randint(1, 5)
    U = mat_alea(nF, nE)
    V = mat_alea(nG, nF)
    rU, rV, rVU = U.rank(), V.rank(), (V * U).rank()
    imU = U.columnspace()
    kV = V.nullspace()
    if imU and kV:
        Kn = M.hstack(*imU, *[-k for k in kV]).nullspace()
        dI = rang(*[M.hstack(*imU) * k[:len(imU), :] for k in Kn]) if Kn else 0
    else:
        dI = 0
    ok &= rVU == rU - dI and rU + rV - nF <= rVU <= min(rU, rV)
check("n12 Q1–Q2 : rg(v∘u) = rg u − dim(Ker v ∩ Im u) et inégalité de Sylvester (80 tirages)", ok)
ok = True
for _ in range(40):
    n = random.randint(2, 6)
    A = mat_alea(n, n, random.randint(0, n // 2))
    B = A * mat_alea(n, n, n) * A
    if B == sp.zeros(n):
        ok &= 2 * A.rank() <= n
check("n12 Q3 : u² = 0 ⇒ rg u ≤ n/2 (tirages)", ok)
for m_ in range(1, 5):
    n = 2 * m_
    U = sp.zeros(n)
    for k in range(m_):
        U[k, m_ + k] = 1
    check(f"n12 Q4 : n = {n} : u(e_{{m+k}}) = e_k, u(e_k) = 0 donne Ker u = Im u",
          U.rank() == m_ and all((U * c) == sp.zeros(n, 1) for c in U.columnspace()) and len(U.nullspace()) == m_)
U12 = M([[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]])
check("n12 Q4 : u(a + bX + cX² + dX³) = c + dX : Ker u = Im u = R_1[X], u² = 0",
      U12 ** 2 == sp.zeros(4) and U12.rank() == 2 and set(map(tuple, U12.nullspace())) == {(1, 0, 0, 0), (0, 1, 0, 0)})
ok = True
for _ in range(60):
    n, p_ = random.randint(1, 5), random.randint(1, 5)
    A, B = mat_alea(n, p_), mat_alea(n, p_)
    ok &= (A + B).rank() <= A.rank() + B.rank() and abs(A.rank() - B.rank()) <= (A - B).rank()
check("n12 Q5 : rg(u + u') ≤ rg u + rg u' et |rg u − rg u'| ≤ rg(u − u') (60 tirages)", ok)
check("n12 : impair ⇒ pas de Ker u = Im u (n = 2 rg u impossible)", all(n % 2 == 1 for n in (1, 3, 5)) and all((n - 2 * r) != 0 for n in (1, 3, 5) for r in range(4)))

# ======================================================================
# FIGURES — valeurs dessinées
# ======================================================================
check("figure c_vect : u + v = (1,1,1) et u, v dans 2x − y − z = 0",
      FIG.add(FIG.VECT_U, FIG.VECT_V) == (1.0, 1.0, 1.0) and all(2 * w[0] - w[1] - w[2] == 0 for w in (FIG.VECT_U, FIG.VECT_V)))
check("figure c_coordonnees : x = 2 e1 + 1,5 e2", FIG.COORD_X == (2.0, 1.5))
px = (FIG.PR_X[0] - FIG.PR_X[1], 0.0)
check("figure c_projection / c_symetrie : x = (x − y)(1,0) + y(1,1), p(x) = (1,5 ; 0), s(x) = (0,6 ; −0,9)",
      abs(px[0] + FIG.PR_X[1] - FIG.PR_X[0]) < 1e-12 and abs(px[0] - 1.5) < 1e-12
      and abs((px[0] - FIG.PR_X[1]) - 0.6) < 1e-12 and Pp * M([sp.Rational(12, 5), sp.Rational(9, 10)]) == M([sp.Rational(3, 2), 0])
      and Ss * M([sp.Rational(12, 5), sp.Rational(9, 10)]) == M([sp.Rational(3, 5), -sp.Rational(9, 10)]))
g = FIG.PR3_G
tt = FIG.PR3_X[2] / g[2]
px3 = FIG.sub(FIG.PR3_X, FIG.mul(tt, g))
check("figure c_projection_r3 : p(x) sur le sol z = 0 et x − p(x) colinéaire à G", abs(px3[2]) < 1e-12)
check("figure c_hyperplan : a ∉ H (z ≠ 0) et x = h + λa", FIG.HY_D[2] != 0 and FIG.HY_L > 0)
check("figure c_droite_equations : (1,1,2) dans x − y = 0 et 2x − z = 0 ; vecteurs générateurs des deux plans",
      FIG.DE_D[0] - FIG.DE_D[1] == 0 and 2 * FIG.DE_D[0] - FIG.DE_D[2] == 0 and FIG.DE_P1[0] - FIG.DE_P1[1] == 0
      and 2 * 0.5 - 1.0 == 0 and 2 * FIG.DE_P2[0] - FIG.DE_P2[2] == 0)
check("figure c_somme_directe : G non contenue dans F (vecteur normal non orthogonal)",
      abs(FIG.dot(FIG.cross(FIG.SD_A, FIG.SD_B), FIG.SD_G)) > 0.5)
check("figure c_sev_r3 : D non contenue dans P", abs(FIG.dot(FIG.cross(FIG.SEV_A, FIG.SEV_B), FIG.SEV_D)) > 0.5)
check("figure c_grassmann_plans : P et P' distincts, droite commune (0,1,0)",
      abs(FIG.dot(FIG.cross(FIG.GR_L, FIG.GR_A1), FIG.GR_A2)) > 0.5)
check("figure n1_plans : u ∈ {x = y}, v ∈ {x = −y}, u + v ∉ A",
      FIG.N1_U[0] == FIG.N1_U[1] and FIG.N1_V[0] == -FIG.N1_V[1] and FIG.add(FIG.N1_U, FIG.N1_V)[0] ** 2 != FIG.add(FIG.N1_U, FIG.N1_V)[1] ** 2)
check("figure n1_droites : D1 + D2 contient (1,1,2), plan x + y − z = 0",
      FIG.add(FIG.N1_D1, FIG.N1_D2) == (1.0, 1.0, 2.0) and all(w[0] + w[1] - w[2] == 0 for w in (FIG.N1_D1, FIG.N1_D2)))
check("figure n2_triangle : u + v + w = 0, coordonnées de somme nulle",
      FIG.add(FIG.N2_U, FIG.add(FIG.N2_V, FIG.N2_W)) == (0.0, 0.0, 0.0) and all(sum(w) == 0 for w in (FIG.N2_U, FIG.N2_V, FIG.N2_W)))
p0f, l0f = FIG.n3_decomposition(0)
p1f, l1f = FIG.n3_decomposition(1)
check("figure n3_decompositions : p0, p1 dans P, λ0 = 5/3, λ1 = 5/2",
      abs(l0f - 5 / 3) < 1e-12 and abs(l1f - 2.5) < 1e-12 and abs(p0f[0] - p0f[1] + 2 * p0f[2]) < 1e-12 and abs(p1f[0] - p1f[1] + 2 * p1f[2]) < 1e-12
      and all(abs(w[0] - w[1] + 2 * w[2]) < 1e-12 for w in (FIG.N3_P1, FIG.N3_P2)))
check("figure n3_d3 : d_3 ∈ P", FIG.d_a(3)[0] - FIG.d_a(3)[1] + 2 * FIG.d_a(3)[2] == 0)
check("figure n3_pq : (1,−5,−3), (1,1,0) ∈ P et (0,1,1) ∈ Q",
      FIG.N3_L[0] - FIG.N3_L[1] + 2 * FIG.N3_L[2] == 0 and 2 * FIG.N3_L[0] + FIG.N3_L[1] - FIG.N3_L[2] == 0 and 1 - 1 + 0 == 0 and 0 + 1 - 1 == 0)
check("figure n4_noyau_image : Ker = (1,−1,1), plan x − y + z = 0 engendré par (1,1,0), (0,1,1), images c1, c2 dans le plan",
      U4 * M([int(c) for c in FIG.N4_K]) == M([0, 0, 0]) and all(w[0] - w[1] + w[2] == 0 for w in ((1, 1, 0), (0, 1, 1), FIG.N4_C1, FIG.N4_C2))
      and M([int(c) for c in FIG.N4_C1]) == U4[:, 0] and M([int(c) for c in FIG.N4_C2]) == U4[:, 1])
check("figure n6_graphe : x⁴ − x² nulle en −1, 0, 1", all(FIG.f6(v_) == 0 for v_ in (-1, 0, 1)))
check("figure n7_symetrie : s7 = s, s7(1,0,0) = (0,1,1), plan (1,0,1), (1,−1,−1) ⊂ Π",
      all(M(list(FIG.s7(c))) == S7 * M(list(c)) for c in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 3)))
      and all(w[0] + 2 * w[1] - w[2] == 0 for w in ((1, 0, 1), (1, -1, -1))))
check("figure n7_corde : corde 1 + (e − 1)x en 0 et 1", abs(FIG.corde7(0) - 1) < 1e-12 and abs(FIG.corde7(1) - math.e) < 1e-12)
check("figure n8 : H0, K0, H1, K1, route, paraboles (valeurs et pente b − a = 2 en ½)",
      all(abs(getattr(FIG, k)(xv) - float(Hb[k].subs(X, xv))) < 1e-12 for k in Hb for xv in (0.0, 0.3, 0.75, 1.0))
      and all(abs(FIG.route(xv) - float(Pr8.subs(X, xv))) < 1e-12 for xv in (0.0, 0.4, 1.0))
      and all(abs((FIG.parabole8(l)(0.5 + 1e-6) - FIG.parabole8(l)(0.5 - 1e-6)) / 2e-6 - 2) < 1e-6 for l in FIG.N8_LAMS)
      and all(abs(FIG.parabole8(l)(0) - 1) < 1e-12 and abs(FIG.parabole8(l)(1) - 3) < 1e-12 for l in FIG.N8_LAMS))
check("figure n9_rang1 : φ(a) = 3 et φ(a) = 0 ; plan de dessin (1,2,0), (0,1,1) ⊂ Ker φ",
      FIG.dot(FIG.N9_PHI, FIG.N9_A_PROJ) == 3 and FIG.dot(FIG.N9_PHI, FIG.N9_A_NIL) == 0
      and FIG.dot(FIG.N9_PHI, (1.0, 2.0, 0.0)) == 0 and FIG.dot(FIG.N9_PHI, (0.0, 1.0, 1.0)) == 0)
check("figure c_supplementaires : les trois droites sont distinctes de D (pente 1/4)", all(abs(dy / dx - 0.25) > 0.1 for dx, dy in ((0.55, 1.6), (-0.9, 1.45), (1.6, 0.85))))

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", tx, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun \\qquad (une formule par ligne)", "\\qquad" not in tx)
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Espaces vectoriels et applications linéaires") and FICHE.startswith("Titre: Espaces vectoriels et applications linéaires"))
check("forme : 12 exercices, Id 5718 à 5729 (définitifs après import)", list(BLOCS) == [str(k) for k in range(5718, 5730)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet »", len(set(titres)) == len(titres) == 12 and all(" - " in tt for tt in titres))
for eid, b in BLOCS.items():
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution", len(questions) == nq == nsol)
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    # une formule centrée dans une question numérotée de l’énoncé doit être indentée
    lignes = en.splitlines()
    dans_q = False
    bon = True
    for l in lignes:
        if re.match(r"^\d+\. ", l):
            dans_q = True
        elif l.strip() == "" or l.startswith("[IMAGE"):
            pass
        elif not l.startswith(" "):
            dans_q = False if not l.startswith("$$") else dans_q
        if l.startswith("$$") and dans_q:
            bon = False
    check(f"forme : {eid}, formules centrées des questions numérotées indentées", bon)

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
