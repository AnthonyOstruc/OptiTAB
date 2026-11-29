# -*- coding: utf-8 -*-
"""Vérifications de la notion 470 « Matrices » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé ou une
figure : matrices d’applications linéaires, produits, inverses, noyaux, images, rangs, matrices de
passage, formules de changement de bases, formes J_r, matrices extraites, opérations élémentaires,
similitudes et traces (sympy, calcul exact) ; théorèmes du cours testés sur des tirages aléatoires à
graine fixe (Y = AX et composée dans des bases quelconques, A′ = Q⁻¹AP, invariance du rang, rang de la
transposée, rang = taille maximale d’une extraite inversible, opérations élémentaires, tr(AB) = tr(BA),
critère triangulaire, inverse d’un seul côté) ; valeurs des figures relues dans figures/figures.py ;
forme du texte (12 exercices, progression, méthode et résultat dans chaque question, aucun < ou > nu,
aucun aligned qui commence par un crochet).

Exécution : python verif_470.py   (code de sortie 0 si tout est juste)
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


M = sp.Matrix
I2, I3, I4 = sp.eye(2), sp.eye(3), sp.eye(4)
X = sp.symbols("X")
x, y, z, t = sp.symbols("x y z t")
R = sp.Rational


def coeffs(P, n):
    P = sp.Poly(sp.expand(P), X)
    return [P.coeff_monomial(X ** k) for k in range(n + 1)]


def mat_poly(f, n_dep, n_arr):
    """Matrice, dans les bases canoniques, de f : R_{n_dep}[X] -> R_{n_arr}[X]."""
    return M([coeffs(f(X ** k), n_arr) for k in range(n_dep + 1)]).T


def J(r, n, p):
    return M(n, p, lambda i, j: 1 if (i == j and i < r) else 0)


def E(i, j, n, p=None):
    p = p or n
    return M(n, p, lambda a, b: 1 if (a, b) == (i, j) else 0)


def mat_alea(n, p, r=None, lo=-3, hi=3):
    """Matrice entière aléatoire de taille n×p (de rang r si demandé)."""
    while True:
        if r is None:
            A = M(n, p, lambda i, j: random.randint(lo, hi))
            return A
        U = M(n, r, lambda i, j: random.randint(lo, hi))
        V = M(r, p, lambda i, j: random.randint(lo, hi))
        A = U * V
        if A.rank() == r:
            return A


def inversible_alea(n):
    while True:
        P = M(n, n, lambda i, j: random.randint(-2, 2))
        if P.det() != 0:
            return P


def mineurs_max(A):
    """Plus grande taille d’une matrice carrée extraite inversible (exhaustif)."""
    n, p = A.shape
    best = 0
    for s in range(1, min(n, p) + 1):
        for L in itertools.combinations(range(n), s):
            for C in itertools.combinations(range(p), s):
                if A.extract(list(L), list(C)).det() != 0:
                    best = s
                    break
            if best == s:
                break
    return best


COURS = (ICI / "cours_471.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_409.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig470", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(470)

# ======================================================================
# COURS — introduction : la symétrie s
# ======================================================================
A = M([[-1, 1], [0, 1]])
u1, u2 = M([1, 2]), M([1, 0])
check("cours intro : matrice de s(x, y) = (−x + y, y)", A * M([x, y]) == M([-x + y, y]))
check("cours intro : s(u1) = u1 et s(u2) = −u2", A * u1 == u1 and A * u2 == -u2)
P = M.hstack(u1, u2)
check("cours intro : P = (1 1 ; 2 0), P⁻¹ = ½(0 1 ; 2 −1)", P == M([[1, 1], [2, 0]]) and P.inv() == R(1, 2) * M([[0, 1], [2, -1]]))
check("cours intro : AP = (1 −1 ; 2 0) et P⁻¹AP = diag(1, −1)", A * P == M([[1, -1], [2, 0]]) and P.inv() * A * P == sp.diag(1, -1))
check("cours intro : A² = I2 (symétrie), tr A = 0 = 1 − 1", A ** 2 == I2 and A.trace() == 0)
check("figure c_intro : x = u1 + u2 = (2, 2), s(x) = u1 − u2 = (0, 2), milieu u1 ∈ D1",
      M(FIG.INTRO_X) == u1 + u2 and A * M(FIG.INTRO_X) == u1 - u2 and M(FIG.INTRO_A) == A
      and (M(FIG.INTRO_X) + A * M(FIG.INTRO_X)) / 2 == u1)

# ======================================================================
# COURS — I. matrice d’un vecteur, d’une application linéaire
# ======================================================================
Pp = 3 - X + 2 * X ** 2
a_, b_, c_ = sp.symbols("a b c")
sol = sp.solve(sp.Poly(sp.expand(a_ + b_ * (1 + X) + c_ * (1 + X + X ** 2) - Pp), X).all_coeffs(), [a_, b_, c_])
check("cours I.1 : 3 − X + 2X² a pour coordonnées (4, −3, 2) dans (1, 1 + X, 1 + X + X²)", sol == {a_: 4, b_: -3, c_: 2})
D32 = mat_poly(lambda P: sp.diff(P, X), 3, 2)
check("cours I.2 : matrice de D : R3[X] → R2[X]", D32 == M([[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3]]))
check("cours I.3 : D(1 + 2X − X² + X³) = 2 − 2X + 3X² (Y = AX)",
      D32 * M([1, 2, -1, 1]) == M([2, -2, 3]) and sp.expand(sp.diff(1 + 2 * X - X ** 2 + X ** 3, X)) == 2 - 2 * X + 3 * X ** 2)
aa, bb, th, rr = sp.symbols("a b theta r", real=True)
zc = (aa + sp.I * bb)
img1, imgi = sp.expand(zc * 1), sp.expand(zc * sp.I)
Mm = M([[sp.re(img1), sp.re(imgi)], [sp.im(img1), sp.im(imgi)]])
check("cours I.2 : matrice de z ↦ (a + ib)z dans (1, i) = (a −b ; b a)", Mm == M([[aa, -bb], [bb, aa]]))
Mr = Mm.subs({aa: rr * sp.cos(th), bb: rr * sp.sin(th)})
check("cours I.2 : pour a + ib = r e^{iθ}, r fois la matrice de rotation", sp.simplify(Mr - rr * M([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])) == sp.zeros(2))
check("cours V.3 : trace de la similitude = 2a", Mm.trace() == 2 * aa)
D21 = mat_poly(lambda P: sp.diff(P, X), 2, 1)
check("cours I.5 : dérivée seconde R3 → R1 : (0 1 0 ; 0 0 2)(D) = (0 0 2 0 ; 0 0 0 6)",
      D21 == M([[0, 1, 0], [0, 0, 2]]) and D21 * D32 == M([[0, 0, 2, 0], [0, 0, 0, 6]])
      and D21 * D32 == mat_poly(lambda P: sp.diff(P, X, 2), 3, 1))
# id + D sur R2[X]
Au = mat_poly(lambda P: P + sp.diff(P, X), 2, 2)
N = mat_poly(lambda P: sp.diff(P, X), 2, 2)
check("cours I.6 : matrice de P ↦ P + P′ et de D sur R2[X]", Au == M([[1, 1, 0], [0, 1, 2], [0, 0, 1]]) and N == M([[0, 1, 0], [0, 0, 2], [0, 0, 0]]))
check("cours I.6 : N² et A⁻¹ = I − N + N² = (1 −1 2 ; 0 1 −2 ; 0 0 1)",
      N ** 2 == M([[0, 0, 2], [0, 0, 0], [0, 0, 0]]) and Au.inv() == I3 - N + N ** 2 == M([[1, -1, 2], [0, 1, -2], [0, 0, 1]]) and N ** 3 == sp.zeros(3))
Q_ = X ** 2
P_ = Q_ - sp.diff(Q_, X) + sp.diff(Q_, X, 2)
check("cours I.6 : P + P′ = X² pour P = X² − 2X + 2", sp.expand(P_) == X ** 2 - 2 * X + 2 and sp.expand(P_ + sp.diff(P_, X)) == X ** 2)
# tests aléatoires : Y = AX, composée, isomorphisme, dans des bases quelconques
for k in range(12):
    n, p, q = random.randint(1, 4), random.randint(1, 4), random.randint(1, 4)
    Mu = mat_alea(n, p)          # u dans les bases canoniques
    Mv = mat_alea(q, n)
    PB, PC, PD = inversible_alea(p), inversible_alea(n), inversible_alea(q)
    Au_ = PC.inv() * Mu * PB      # Mat_{B,C}(u)
    Av_ = PD.inv() * Mv * PC
    Xc = M(p, 1, lambda i, j: random.randint(-3, 3))
    check(f"cours I.3 (tirage {k}) : coordonnées de u(x) dans C = A × coordonnées de x dans B",
          PC.inv() * (Mu * Xc) == Au_ * (PB.inv() * Xc))
    check(f"cours I.5 (tirage {k}) : Mat_{{B,D}}(v ∘ u) = Mat_{{C,D}}(v) Mat_{{B,C}}(u)", PD.inv() * (Mv * Mu) * PB == Av_ * Au_)
for k in range(6):
    n = random.randint(1, 4)
    Mu = inversible_alea(n)
    PB, PC = inversible_alea(n), inversible_alea(n)
    Au_ = PC.inv() * Mu * PB
    check(f"cours I.6 (tirage {k}) : Mat_{{C,B}}(u⁻¹) = Mat_{{B,C}}(u)⁻¹", PB.inv() * Mu.inv() * PC == Au_.inv())

# ======================================================================
# COURS — II. noyau, image, rang ; systèmes
# ======================================================================
A34 = M([[1, 1, 0, 2], [0, 1, 1, -1], [2, 1, -1, 5]])
check("cours II : la matrice 3 × 4 est celle des figures", A34 == M(FIG.COURS_A34))
check("cours II : rg A = 2 et L3 = 2L1 − L2", A34.rank() == 2 and A34.row(2) == 2 * A34.row(0) - A34.row(1))
k1, k2 = M([1, -1, 1, 0]), M([-3, 1, 0, 1])
check("cours II : Ker A = Vect((1, −1, 1, 0), (−3, 1, 0, 1)) (dimension 2)",
      A34 * k1 == sp.zeros(3, 1) and A34 * k2 == sp.zeros(3, 1) and M.hstack(k1, k2).rank() == 2 and len(A34.nullspace()) == 2)
check("cours II : x = z − 3t, y = −z + t résout les deux premières équations",
      sp.simplify((A34[0:2, :] * M([z - 3 * t, -z + t, z, t])) - sp.zeros(2, 1)) == sp.zeros(2, 1))
C = [A34.col(j) for j in range(4)]
check("cours II : C1 − C2 + C3 = 0, −3C1 + C2 + C4 = 0, C1 et C2 non colinéaires",
      C[0] - C[1] + C[2] == sp.zeros(3, 1) and -3 * C[0] + C[1] + C[3] == sp.zeros(3, 1) and M.hstack(C[0], C[1]).rank() == 2)
check("cours II : les colonnes vérifient y3 = 2y1 − y2", all(c[2] == 2 * c[0] - c[1] for c in C))
check("figure c_image_plan : C4 = 3C1 − C2 et C3 = C2 − C1", C[3] == 3 * C[0] - C[1] and C[2] == C[1] - C[0])
Bok, Bko = M(FIG.COURS_B_OK), M(FIG.COURS_B_KO)
check("cours II.4 : B = (2, 1, 3) compatible, X0 = (1, 1, 0, 0) solution, B = C1 + C2",
      Bok == M([2, 1, 3]) and A34 * M([1, 1, 0, 0]) == Bok and Bok == C[0] + C[1] and Bok[2] == 2 * Bok[0] - Bok[1])
check("cours II.4 : B′ = (1, 0, 0) incompatible (rang de la matrice augmentée 3)",
      Bko == M([1, 0, 0]) and M.hstack(A34, Bko).rank() == 3 and Bko[2] != 2 * Bko[0] - Bko[1])
check("cours II.4 : 4 − 2 = 2 paramètres", A34.shape[1] - A34.rank() == 2)
# caractérisations, inverse d’un seul côté, triangulaires
for k in range(30):
    n = random.randint(1, 4)
    T = M(n, n, lambda i, j: random.randint(-2, 2) if j >= i else 0)
    check(f"cours II.3 (tirage {k}) : triangulaire inversible ⇔ diagonale sans zéro",
          (T.det() != 0) == all(T[i, i] != 0 for i in range(n)))
for k in range(10):
    n = random.randint(1, 4)
    A_ = inversible_alea(n)
    B_ = A_.inv()
    check(f"cours II.3 (tirage {k}) : AB = I ⇒ BA = I", (A_ * B_ == sp.eye(n)) and (B_ * A_ == sp.eye(n)))
U23 = mat_alea(3, 2)
V23 = mat_alea(2, 3)
check("cours II.3 : un produit (3 × 2)(2 × 3) est de rang ≤ 2, jamais I3", (U23 * V23).rank() <= 2)

# ======================================================================
# COURS — III. changements de bases
# ======================================================================
Pc = M([[2, 1], [1, 2]])
check("cours III : P = (2 1 ; 1 2), P⁻¹ = ⅓(2 −1 ; −1 2)", Pc.inv() == R(1, 3) * M([[2, -1], [-1, 2]]))
check("cours III : X′ = P⁻¹(4, 5) = (1, 2) et 1·(2, 1) + 2·(1, 2) = (4, 5)",
      Pc.inv() * M([4, 5]) == M([1, 2]) and M([2, 1]) + 2 * M([1, 2]) == M([4, 5]))
check("figure c_meme_vecteur : données de la figure", M(FIG.PASSAGE_E1) == M([2, 1]) and M(FIG.PASSAGE_E2) == M([1, 2])
      and M(FIG.PASSAGE_X) == M([4, 5]) and M(FIG.PASSAGE_XP) == M([1, 2]))
# P_{B→B''} = P_{B→B'} P_{B'→B''} ; A′ = Q⁻¹AP ; A′ = P⁻¹AP
for k in range(8):
    n = random.randint(1, 4)
    B1, B2, B3 = inversible_alea(n), inversible_alea(n), inversible_alea(n)   # bases (colonnes dans la base canonique)
    P12, P23, P13 = B1.inv() * B2, B2.inv() * B3, B1.inv() * B3
    check(f"cours III.1 (tirage {k}) : P_{{B→B″}} = P_{{B→B′}} P_{{B′→B″}} et P_{{B′→B}} = P_{{B→B′}}⁻¹", P13 == P12 * P23 and P12.inv() == B2.inv() * B1)
    Xn = M(n, 1, lambda i, j: random.randint(-3, 3))
    check(f"cours III.2 (tirage {k}) : X = PX′", B1.inv() * Xn == P12 * (B2.inv() * Xn))
    p = random.randint(1, 4)
    Mu = mat_alea(n, p)
    E1, E2, F1, F2 = inversible_alea(p), inversible_alea(p), B1, B2
    A_ = F1.inv() * Mu * E1
    A2 = F2.inv() * Mu * E2
    Pd, Qd = E1.inv() * E2, F1.inv() * F2
    check(f"cours III.3 (tirage {k}) : A′ = Q⁻¹AP", A2 == Qd.inv() * A_ * Pd)
    Mn = mat_alea(n, n)
    check(f"cours III.4 (tirage {k}) : A′ = P⁻¹AP et AP = PA′",
          (B2.inv() * Mn * B2) == P12.inv() * (B1.inv() * Mn * B1) * P12 and (B1.inv() * Mn * B1) * P12 == P12 * (B2.inv() * Mn * B2))
An = M([[2, -4], [1, -2]])
Pn = M([[2, 1], [1, 0]])
check("cours III.5 : A² = 0, u(1, 0) = (2, 1), P⁻¹AP = (0 1 ; 0 0)", An ** 2 == sp.zeros(2) and An * M([1, 0]) == M([2, 1])
      and Pn.inv() * An * Pn == M([[0, 1], [0, 0]]))

# ======================================================================
# COURS — IV. équivalence, J_r, transposée, extraites, opérations
# ======================================================================
for k in range(15):
    n, p = random.randint(1, 4), random.randint(1, 4)
    r = random.randint(0, min(n, p))
    A_ = mat_alea(n, p, r) if r > 0 else sp.zeros(n, p)
    Q_, P_ = inversible_alea(n), inversible_alea(p)
    check(f"cours IV.2 (tirage {k}) : rg(QAP) = rg A", (Q_ * A_ * P_).rank() == A_.rank() == r)
    check(f"cours IV.3 (tirage {k}) : rg Aᵀ = rg A", A_.T.rank() == r)
    check(f"cours IV.1 (tirage {k}) : rg J_r = r et J_rᵀ est le J_r transposé", J(r, n, p).rank() == r and J(r, n, p).T == J(r, p, n))
    if n * p <= 12:
        check(f"cours IV.4 (tirage {k}) : rg A = plus grande extraite carrée inversible", mineurs_max(A_) == r)
    G = inversible_alea(p)
    H = inversible_alea(n)
    imA = M.hstack(*A_.columnspace()) if r else None
    if r:
        check(f"cours IV.5 (tirage {k}) : Im(AG) = Im A (colonnes)", M.hstack(imA, *(A_ * G).columnspace()).rank() == r)
    kerA = A_.nullspace()
    check(f"cours IV.5 (tirage {k}) : Ker(HA) = Ker A (lignes)", all((H * A_) * v == sp.zeros(n, 1) for v in kerA) and len((H * A_).nullspace()) == len(kerA))
Ech = M([[1, 0, -1, 3], [0, 1, 1, -1], [0, 0, 0, 0]])
L = A34.copy()
L[2, :] = L[2, :] - 2 * L[0, :]
L[2, :] = L[2, :] + L[1, :]
L[0, :] = L[0, :] - L[1, :]
check("cours IV.5 : L3 ← L3 − 2L1, L3 ← L3 + L2, L1 ← L1 − L2 donnent la forme échelonnée", L == Ech)
Cc = L.copy()
Cc[:, 2] = Cc[:, 2] + Cc[:, 0] - Cc[:, 1]
Cc[:, 3] = Cc[:, 3] - 3 * Cc[:, 0] + Cc[:, 1]
check("cours IV.5 : C3 ← C3 + C1 − C2 et C4 ← C4 − 3C1 + C2 donnent J_2", Cc == J(2, 3, 4))
check("cours IV.4 : extraite (1 1 ; 0 1) des lignes 1, 2 et colonnes 1, 2, inversible",
      A34.extract([0, 1], [0, 1]) == M([[1, 1], [0, 1]]) and A34.extract([0, 1], [0, 1]).det() != 0
      and tuple(FIG.EXTRAITE_LIGNES) == (0, 1) and tuple(FIG.EXTRAITE_COLS) == (0, 1))
A11 = M([[1, 1], [1, 1]])
L11 = M([[1, 1], [0, 0]])
check("cours IV.5 (attention) : L2 ← L2 − L1 change l’image de (1 1 ; 1 1)",
      M.hstack(*A11.columnspace()) == M([1, 1]) and M.hstack(*L11.columnspace()) == M([1, 0]))
for (n, p) in ((2, 2), (2, 3), (3, 2)):
    rangs = {M(n, p, list(bits)).rank() for bits in itertools.product((0, 1), repeat=n * p)}
    check(f"cours IV.2 : {min(n, p) + 1} classes d’équivalence dans M_{n},{p} (rangs atteints {sorted(rangs)})", rangs == set(range(min(n, p) + 1)))

# ======================================================================
# COURS — V. similitude, trace
# ======================================================================
T11 = M([[1, 1], [0, 1]])
check("cours V.1 : (1 1 ; 0 1) et I2 : même rang et même trace", T11.rank() == I2.rank() and T11.trace() == I2.trace())
check("cours V.1 : P⁻¹ I2 P = I2 pour P inversible (tirages)", all((lambda P_: P_.inv() * I2 * P_ == I2)(inversible_alea(2)) for _ in range(10)))
for k in range(8):
    n = random.randint(1, 4)
    A_ = mat_alea(n, n)
    P_ = inversible_alea(n)
    B_ = P_.inv() * A_ * P_
    lam = random.randint(-3, 3)
    check(f"cours V.1 (tirage {k}) : invariants de similitude (Bᵏ, B − λI, rang, trace)",
          B_ ** 3 == P_.inv() * A_ ** 3 * P_ and (B_ - lam * sp.eye(n)) == P_.inv() * (A_ - lam * sp.eye(n)) * P_
          and B_.rank() == A_.rank() and B_.trace() == A_.trace())
for k in range(8):
    n, p = random.randint(1, 4), random.randint(1, 4)
    A_, B_ = mat_alea(n, p), mat_alea(p, n)
    check(f"cours V.2 (tirage {k}) : tr(AB) = tr(BA)", (A_ * B_).trace() == (B_ * A_).trace())
    C_ = mat_alea(n, n) if n == p else mat_alea(n, n)
check("cours V.2 : tr(I2 I2) = 2 et tr(I2) tr(I2) = 4", (I2 * I2).trace() == 2 and I2.trace() ** 2 == 4)
check("cours V.2 : E11 E12 E21 = E11 (trace 1) et E12 E11 E21 = 0",
      E(0, 0, 2) * E(0, 1, 2) * E(1, 0, 2) == E(0, 0, 2) and E(0, 1, 2) * E(0, 0, 2) * E(1, 0, 2) == sp.zeros(2))
for n in range(1, 6):
    Dn = mat_poly(lambda P: sp.diff(P, X), n, n)
    check(f"cours V.3 : trace de la dérivation sur R{n}[X] nulle (triangulaire stricte)", Dn.trace() == 0 and all(Dn[i, j] == 0 for i in range(n + 1) for j in range(n + 1) if j <= i))
Ap = M([[2, -1], [2, -1]])
check("cours V.4 : (2 −1 ; 2 −1) est un projecteur, de trace 1 = rang, d’image Vect((1, 1))",
      Ap ** 2 == Ap and Ap.trace() == 1 == Ap.rank() and M.hstack(*Ap.columnspace(), M([1, 1])).rank() == 1)
for k in range(10):
    n = random.randint(1, 4)
    r = random.randint(0, n)
    P_ = inversible_alea(n)
    Pi = P_ * J(r, n, n) * P_.inv()
    S_ = P_ * sp.diag(*([1] * r + [-1] * (n - r))) * P_.inv()
    check(f"cours V.4 (tirage {k}) : projecteur : tr = rg ; symétrie : tr = dim F − dim G",
          Pi ** 2 == Pi and Pi.trace() == Pi.rank() == r and S_ ** 2 == sp.eye(n) and S_.trace() == r - (n - r))
check("figure c_projecteur : π(e1) = e1, π(e2) = e2, π(e3) = 0 ; trace 2", sp.diag(1, 1, 0).trace() == 2 and FIG.PROJ_E1 == (1.0, 0.0, 0.0)
      and FIG.PROJ_E2 == (0.0, 1.0, 0.0) and FIG.PROJ_E3[2] != 0)

# ======================================================================
# EXERCICE nouveau-1
# ======================================================================
A1 = M([[1, 1, -1], [2, -1, 1]])
check("n1 : matrice de u(x, y, z) = (x + y − z, 2x − y + z)", A1 * M([x, y, z]) == M([x + y - z, 2 * x - y + z]))
check("n1 : u(1, −1, 2) = (−2, 5)", A1 * M([1, -1, 2]) == M([-2, 5]))
k_ = M([0, 1, 1])
check("n1 : Ker u = Vect((0, 1, 1)), rg u = 2", A1 * k_ == sp.zeros(2, 1) and len(A1.nullspace()) == 1 and A1.rank() == 2)
P1 = M([[1, 0, 0], [0, 1, 1], [0, 0, 1]])
Q1 = M([[1, 1], [2, -1]])
check("n1 : B′ et C′ sont des bases (det ≠ 0, ad − bc = −3)", P1.det() != 0 and Q1.det() == -3)
check("n1 : Q⁻¹ = ⅓Q et Q² = 3I2", Q1.inv() == R(1, 3) * Q1 and Q1 ** 2 == 3 * I2)
check("n1 : AP = (1 1 0 ; 2 −1 0)", A1 * P1 == M([[1, 1, 0], [2, -1, 0]]))
check("n1 : Q⁻¹AP = J2", Q1.inv() * A1 * P1 == J(2, 2, 3))
C1 = M([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
check("n1 : matrice de c(x, y, z) = (z, x, y)", C1 * M([x, y, z]) == M([z, x, y]))
check("n1 : C² = (0 1 0 ; 0 0 1 ; 1 0 0) et C³ = I3", C1 ** 2 == M([[0, 1, 0], [0, 0, 1], [1, 0, 0]]) and C1 ** 3 == I3)
check("n1 : AC = (1 −1 1 ; −1 1 2) et u(c(x, y, z)) = (z + x − y, 2z − x + y)",
      A1 * C1 == M([[1, -1, 1], [-1, 1, 2]]) and A1 * C1 * M([x, y, z]) == M([z + x - y, 2 * z - x + y]))
check("n1 : colonnes de AC = colonnes 2, 3, 1 de A", (A1 * C1).col(0) == A1.col(1) and (A1 * C1).col(1) == A1.col(2) and (A1 * C1).col(2) == A1.col(0))

# ======================================================================
# EXERCICE nouveau-2
# ======================================================================
v1, v2 = M(FIG.N2_V1), M(FIG.N2_V2)
P2 = M.hstack(v1, v2)
check("n2 : v1 = (1, 1), v2 = (1, 2) ; P = (1 1 ; 1 2), P⁻¹ = (2 −1 ; −1 1)",
      v1 == M([1, 1]) and v2 == M([1, 2]) and P2.det() == 1 and P2.inv() == M([[2, -1], [-1, 1]]))
check("n2 : X′ = P⁻¹(3, 4) = (2, 1) et PX = (7, 11)", P2.inv() * M([3, 4]) == M([2, 1]) == M(FIG.N2_XP) and P2 * M([3, 4]) == M([7, 11])
      and M(FIG.N2_X) == M([3, 4]))
D2 = sp.diag(1, 3)
A2 = P2 * D2 * P2.inv()
check("n2 : PD = (1 3 ; 1 6) et A = PDP⁻¹ = (−1 2 ; −4 5)", P2 * D2 == M([[1, 3], [1, 6]]) and A2 == M([[-1, 2], [-4, 5]]))
check("n2 : Av1 = v1 et Av2 = (3, 6) = 3v2", A2 * v1 == v1 and A2 * v2 == M([3, 6]) == 3 * v2)
Afaux = P2.inv() * D2 * P2
check("n2 (attention) : P⁻¹DP = (−1 −4 ; 2 5) envoie v1 sur (−5, 7)", Afaux == M([[-1, -4], [2, 5]]) and Afaux * v1 == M([-5, 7]))
check("n2 : f(3, 4) = (5, 8) = 2v1 + 3v2 ; D(2, 1) = (2, 3)", A2 * M([3, 4]) == M([5, 8]) == 2 * v1 + 3 * v2 == M(FIG.N2_FX)
      and D2 * M([2, 1]) == M([2, 3]))
check("n2 : PD⁻¹ = (1 ⅓ ; 1 ⅔) et A⁻¹ = ⅓(5 −2 ; 4 −1) ; A × (5 −2 ; 4 −1) = 3I",
      P2 * D2.inv() == M([[1, R(1, 3)], [1, R(2, 3)]]) and A2.inv() == R(1, 3) * M([[5, -2], [4, -1]]) and A2 * M([[5, -2], [4, -1]]) == 3 * I2)
kk = sp.symbols("k", integer=True)
Ak = M([[2 - 3 ** kk, 3 ** kk - 1], [2 - 2 * 3 ** kk, 2 * 3 ** kk - 1]])
check("n2 : PD^k = (1 3^k ; 1 2·3^k)", P2 * sp.diag(1, 3 ** kk) == M([[1, 3 ** kk], [1, 2 * 3 ** kk]]))
check("n2 : formule de A^k pour k = −6 … 8", all(Ak.subs(kk, k) == (A2 ** k if k >= 0 else A2.inv() ** (-k)) for k in range(-6, 9)))

# ======================================================================
# EXERCICE nouveau-3
# ======================================================================
a3 = M(FIG.N3_A)
A3 = M([[0, -2, 2], [2, 0, -1], [-2, 1, 0]])
w = M([x, y, z])
check("n3 : u(x, y, z) = (2z − 2y, 2x − z, y − 2x) = a ∧ w et matrice A", A3 * w == a3.cross(w) == M([2 * z - 2 * y, 2 * x - z, y - 2 * x]))
check("n3 : Aᵀ = −A", A3.T == -A3)
check("n3 : Ker A = Vect(a), rg A = 2", A3 * a3 == sp.zeros(3, 1) and len(A3.nullspace()) == 1 and A3.rank() == 2)
Cs = [A3.col(j) for j in range(3)]
Ls = [A3.row(i) for i in range(3)]
check("n3 : C1 + 2C2 + 2C3 = 0 ; C2, C3 non colinéaires", Cs[0] + 2 * Cs[1] + 2 * Cs[2] == sp.zeros(3, 1) and M.hstack(Cs[1], Cs[2]).rank() == 2
      and Cs[1] == M([-2, 0, 1]) and Cs[2] == M([2, -1, 0]))
check("n3 : L1 + 2L2 + 2L3 = 0 et (0, −2, 2) + (4, 0, −2) + (−4, 2, 0) = 0", Ls[0] + 2 * Ls[1] + 2 * Ls[2] == sp.zeros(1, 3)
      and 2 * Ls[1] == M([[4, 0, -2]]) and 2 * Ls[2] == M([[-4, 2, 0]]))
check("n3 : Im A est le plan y1 + 2y2 + 2y3 = 0", all((a3.T * c)[0] == 0 for c in Cs))
b3 = M(FIG.N3_B)
check("n3 : b = (2, 0, −1) compatible (2 + 0 − 2 = 0)", b3 == M([2, 0, -1]) and (a3.T * b3)[0] == 0 and M.hstack(A3, b3).rank() == 2)
check("n3 : (x, 2x − 1, 2x) solution pour tout x", A3 * M([x, 2 * x - 1, 2 * x]) == b3 and M([x, 2 * x - 1, 2 * x]) == M(FIG.N3_W0) + x * a3)
check("n3 : b = (1, 0, 0) incompatible", M.hstack(A3, M([1, 0, 0])).rank() == 3)
check("n3 : A² = (−8 2 2 ; 2 −5 4 ; 2 4 −5) = aaᵀ − 9I", A3 ** 2 == M([[-8, 2, 2], [2, -5, 4], [2, 4, -5]]) == a3 * a3.T - 9 * I3)
check("n3 : A³ = −9A", A3 ** 3 == -9 * A3)
w0 = -R(1, 9) * A3 * b3
check("n3 : Ab = (−2, 5, −4), w0 = (2, −5, 4)/9, Aw0 = b", A3 * b3 == M([-2, 5, -4]) and w0 == R(1, 9) * M([2, -5, 4]) and A3 * w0 == b3)
check("n3 : w0 − (0, −1, 0) = (2/9) a ; w0 = (b ∧ a)/‖a‖²", w0 - M([0, -1, 0]) == R(2, 9) * a3 and w0 == b3.cross(a3) / 9 and (a3.T * a3)[0] == 9)
check("figure n3 : base du plan orthogonale à a, (0, −1, 0) solution",
      abs(FIG.dot(FIG.N3_Q1, FIG.N3_A)) < 1e-12 and abs(FIG.dot(FIG.N3_Q2, FIG.N3_A)) < 1e-12 and A3 * M(FIG.N3_W0) == b3)

# ======================================================================
# EXERCICE nouveau-4
# ======================================================================
A4 = M([[2, 1, 4], [1, 3, 7], [0, 1, 2]])
check("n4 : C3 = C1 + 2C2, Ker A = Vect((1, 2, −1)), rg A = 2, diagonale 2, 3, 2",
      A4.col(2) == A4.col(0) + 2 * A4.col(1) and A4 * M([1, 2, -1]) == sp.zeros(3, 1) and A4.rank() == 2
      and len(A4.nullspace()) == 1 and [A4[i, i] for i in range(3)] == [2, 3, 2])
fam = [1 + X ** 2, X - X ** 2, 1 + X + X ** 2]
M4 = M([coeffs(P, 2) for P in fam]).T
check("n4 : matrice de la famille (1 + X², X − X², 1 + X + X²)", M4 == M([[1, 0, 1], [0, 1, 1], [1, -1, 1]]))
check("n4 : Ker M = {0} : base", M4.nullspace() == [] and M4.det() != 0)
T4 = M([[2, 1, 3], [0, 0, 5], [0, 0, 1]])
check("n4 : T non inversible, C1 = 2C2, (1, −2, 0) ∈ Ker T", T4.det() == 0 and T4.col(0) == 2 * T4.col(1) and T4 * M([1, -2, 0]) == sp.zeros(3, 1))
B4 = M([[1, 2, 0], [1, 0, 0], [0, 0, 2]])
check("n4 : B² = (3 2 0 ; 1 2 0 ; 0 0 4), B² − B = 2I3", B4 ** 2 == M([[3, 2, 0], [1, 2, 0], [0, 0, 4]]) and B4 ** 2 - B4 == 2 * I3)
check("n4 : B⁻¹ = ½(B − I3) = ½(0 2 0 ; 1 −1 0 ; 0 0 1)", B4.inv() == R(1, 2) * (B4 - I3) == R(1, 2) * M([[0, 2, 0], [1, -1, 0], [0, 0, 1]]))
U4 = M([[1, 0], [0, 1], [0, 0]])
V4 = M([[1, 0, 0], [0, 1, 0]])
check("n4 : VU = I2 et UV = diag(1, 1, 0)", V4 * U4 == I2 and U4 * V4 == sp.diag(1, 1, 0))
for k in range(10):
    U_, V_ = mat_alea(3, 2), mat_alea(2, 3)
    check(f"n4 (tirage {k}) : rg(UV) ≤ 2 et Im(UV) ⊂ Im U", (U_ * V_).rank() <= 2 and M.hstack(U_, U_ * V_).rank() == U_.rank())

# ======================================================================
# EXERCICE nouveau-5
# ======================================================================
def u5(P):
    return sp.expand(P.subs(X, 1 - X))


A5 = mat_poly(u5, 2, 2)
check("n5 : A = (1 1 1 ; 0 −1 −2 ; 0 0 1)", A5 == M([[1, 1, 1], [0, -1, -2], [0, 0, 1]]))
check("n5 : A² = I3 ; coefficient (1, 3) : 1 − 2 + 1 = 0 ; A⁻¹ = A", A5 ** 2 == I3 and A5.inv() == A5)
check("n5 : u(a + bX + cX²) = (a + b + c) − (b + 2c)X + cX²",
      sp.expand(u5(a_ + b_ * X + c_ * X ** 2) - ((a_ + b_ + c_) - (b_ + 2 * c_) * X + c_ * X ** 2)) == 0)
check("n5 : F = Ker(A − I) = Vect(1, X − X²), dim 2", len((A5 - I3).nullspace()) == 2
      and (A5 - I3) * M(coeffs(1 + 0 * X, 2)) == sp.zeros(3, 1) and (A5 - I3) * M(coeffs(X - X ** 2, 2)) == sp.zeros(3, 1))
check("n5 : G = Ker(A + I) = Vect(1 − 2X), dim 1", len((A5 + I3).nullspace()) == 1 and (A5 + I3) * M(coeffs(1 - 2 * X, 2)) == sp.zeros(3, 1))
P5 = M([coeffs(1 + 0 * X, 2), coeffs(X - X ** 2, 2), coeffs(1 - 2 * X, 2)]).T
check("n5 : P = (1 0 1 ; 0 1 −2 ; 0 −1 0), inversible", P5 == M([[1, 0, 1], [0, 1, -2], [0, -1, 0]]) and P5.det() != 0)
D5 = sp.diag(1, 1, -1)
check("n5 : AP = (1 0 −1 ; 0 1 2 ; 0 −1 0) = PA′ et P⁻¹AP = diag(1, 1, −1)",
      A5 * P5 == M([[1, 0, -1], [0, 1, 2], [0, -1, 0]]) == P5 * D5 and P5.inv() * A5 * P5 == D5)
check("n5 (attention) : PA ≠ A′P ; premières lignes (1, 1, 2) et (1, 0, 1)",
      P5 * A5 != D5 * P5 and (P5 * A5).row(0) == M([[1, 1, 2]]) and (D5 * P5).row(0) == M([[1, 0, 1]]))
check("n5 : tr A = tr A′ = 1 = 2 − 1", A5.trace() == D5.trace() == 1)
Pp5 = (I3 + A5) / 2
check("n5 : matrice de p dans B : (1 ½ ½ ; 0 0 −1 ; 0 0 1), p² = p, tr p = 2 = rg p",
      Pp5 == M([[1, R(1, 2), R(1, 2)], [0, 0, -1], [0, 0, 1]]) and Pp5 ** 2 == Pp5 and Pp5.trace() == 2 == Pp5.rank()
      and (I3 + D5) / 2 == sp.diag(1, 1, 0))
for n in range(1, 11):
    An = mat_poly(u5, n, n)
    Tn = M([coeffs((X - R(1, 2)) ** k, n) for k in range(n + 1)]).T
    check(f"n5 : u_{n} est diagonale dans la base des (X − ½)^k, coefficients (−1)^k",
          Tn.inv() * An * Tn == sp.diag(*[(-1) ** k for k in range(n + 1)]))
    check(f"n5 : tr(u_{n}) = {1 if n % 2 == 0 else 0} ; coefficient de X^k dans (1 − X)^k = (−1)^k",
          An.trace() == (1 if n % 2 == 0 else 0) and all(An[k, k] == (-1) ** k for k in range(n + 1)))
    check(f"n5 : dimensions ⌊n/2⌋ + 1 et ⌊(n + 1)/2⌋ pour n = {n}",
          len((An - sp.eye(n + 1)).nullspace()) == n // 2 + 1 and len((An + sp.eye(n + 1)).nullspace()) == (n + 1) // 2)
check("figure n5 : u(X²) = (1 − X)² ; X − X² ∈ F ; 1 − 2X ∈ G",
      all(abs(FIG.N5_UP(v) - FIG.N5_P(1 - v)) < 1e-12 and abs(FIG.N5_F(1 - v) - FIG.N5_F(v)) < 1e-12
          and abs(FIG.N5_G(1 - v) + FIG.N5_G(v)) < 1e-12 for v in (-0.7, -0.2, 0.3, 0.9, 1.6)))

# ======================================================================
# EXERCICE nouveau-6
# ======================================================================
for n in range(2, 9):
    An = M(n, n, lambda i, j: (i + 1) + (j + 1))
    Bn = M(n, n, lambda i, j: min(i + 1, j + 1))
    U = M([1] * n)
    W = M(list(range(1, n + 1)))
    check(f"n6 : colonnes de A_{n} : C_j = W + jU", all(An.col(j) == W + (j + 1) * U for j in range(n)))
    check(f"n6 : U = C2 − C1 et W = 2C1 − C2 (n = {n})", U == An.col(1) - An.col(0) and W == 2 * An.col(0) - An.col(1))
    check(f"n6 : rg A_{n} = 2", An.rank() == 2)
    Z = [M(n, 1, lambda i, _j, jj=j: {jj: 1, jj + 1: -2, jj + 2: 1}.get(i, 0)) for j in range(n - 2)]
    check(f"n6 : les Z_j forment une base de Ker A_{n}", all(An * zz == sp.zeros(n, 1) for zz in Z)
          and (n == 2 or M.hstack(*Z).rank() == n - 2) and len(An.nullspace()) == n - 2)
    Tn = Bn.copy()
    for i in range(n - 1, 0, -1):
        Tn[i, :] = Tn[i, :] - Bn[i - 1, :]
    check(f"n6 : opérations de bas en haut sur B_{n} : triangulaire de 1, rg B_{n} = {n}",
          Tn == M(n, n, lambda i, j: 1 if j >= i else 0) and Bn.rank() == n)
    Tfaux = Bn.copy()
    for i in range(1, n):
        Tfaux[i, :] = Tfaux[i, :] - Tfaux[i - 1, :]
    if n >= 3:
        check(f"n6 (attention) : de haut en bas, le résultat est différent (n = {n})", Tfaux != Tn)
    Cn = M(n, n, lambda i, j: sp.cos(i + j + 2))
    Cnum = M(n, n, lambda i, j: math.cos(i + j + 2))
    sv = sorted(abs(s) for s in __import__("numpy").linalg.svd(__import__("numpy").array(Cnum.tolist(), dtype=float), compute_uv=False))
    check(f"n6 : rg C_{n} = 2 (valeurs singulières)", sv[-2] > 1e-6 and (n == 2 or sv[-3] < 1e-9))
    Gam = M(n, 1, lambda i, _j: sp.cos(i + 1))
    Sig = M(n, 1, lambda i, _j: sp.sin(i + 1))
    check(f"n6 : colonne j de C_{n} = cos(j)Γ − sin(j)Σ", all(sp.simplify(sp.expand_trig(Cn.col(j) - (sp.cos(j + 1) * Gam - sp.sin(j + 1) * Sig))) == sp.zeros(n, 1) for j in range(n)))
check("n6 : B4 écrite", M(4, 4, lambda i, j: min(i + 1, j + 1)) == M([[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3], [1, 2, 3, 4]]))
check("n6 : extraite (2 3 ; 3 4) de nombre −1", M([[2, 3], [3, 4]]).det() == -1)
expr = sp.cos(2) * sp.cos(4) - sp.cos(3) ** 2 - (sp.cos(2) - 1) / 2
check("n6 : cos 2 cos 4 − cos² 3 = (cos 2 − 1)/2 ≠ 0", abs(sp.N(expr, 50)) < 1e-40 and abs(sp.N((sp.cos(2) - 1) / 2)) > 0.1)
A63 = M([[2, 3, 4], [3, 4, 5], [4, 5, 6]])
Q6 = M([[-1, 1, 0], [3, -2, 0], [1, -2, 1]])
P6 = M([[1, -1, 1], [0, 1, -2], [0, 0, 1]])
Lq = I3.copy()
for op in ("L3-L2", "L2-L1", "L3-L2", "L1-2L2", "swap"):
    if op == "L3-L2":
        Lq[2, :] = Lq[2, :] - Lq[1, :]
    elif op == "L2-L1":
        Lq[1, :] = Lq[1, :] - Lq[0, :]
    elif op == "L1-2L2":
        Lq[0, :] = Lq[0, :] - 2 * Lq[1, :]
    else:
        Lq.row_swap(0, 1)
check("n6 : Q = produit des opérations sur les lignes appliquées à I3", Lq == Q6)
check("n6 : QA3 = (1 1 1 ; 0 1 2 ; 0 0 0), contrôle de la première ligne", Q6 * A63 == M([[1, 1, 1], [0, 1, 2], [0, 0, 0]]))
Cp = I3.copy()
Cp[:, 1] = Cp[:, 1] - Cp[:, 0]
Cp[:, 2] = Cp[:, 2] - Cp[:, 0]
Cp[:, 2] = Cp[:, 2] - 2 * Cp[:, 1]
check("n6 : P = produit des opérations sur les colonnes appliquées à I3", Cp == P6)
check("n6 : QA3P = J2, Q et P inversibles", Q6 * A63 * P6 == J(2, 3, 3) and Q6.det() != 0 and P6.det() != 0)
check("n6 : Ker A3 = Ker(QA3) = Vect((1, −2, 1)) ; Ker J2 = Vect(E3) ≠ Ker A3",
      A63 * M([1, -2, 1]) == sp.zeros(3, 1) and (Q6 * A63).nullspace()[0] == M([1, -2, 1]) and J(2, 3, 3).nullspace()[0] == M([0, 0, 1]))
check("figure n6 : colonnes j = 1, 2, 3 de A5 (points (i, i + j))", FIG.N6_N == 5 and tuple(FIG.N6_J) == (1, 2, 3))

# ======================================================================
# EXERCICE nouveau-7
# ======================================================================
A7 = sp.diag(2, 2, 1)
B7 = M([[2, 1, 0], [0, 2, 0], [0, 0, 1]])
C7 = M([[1, 0, 0], [0, 2, 0], [0, 1, 2]])
M7 = M([[3, 1, 0], [-1, 1, 0], [0, 0, 1]])
check("n7 : tr A = tr B = tr M = 5 ; rangs 3", A7.trace() == B7.trace() == M7.trace() == C7.trace() == 5 and A7.rank() == B7.rank() == M7.rank() == 3)
check("n7 : rg(A − 2I) = 1, rg(B − 2I) = 2", (A7 - 2 * I3).rank() == 1 and (B7 - 2 * I3).rank() == 2)
check("n7 : rg(M − 2I) = 2, rg(M − I) = 2 = rg(B − I)", (M7 - 2 * I3).rank() == 2 and (M7 - I3).rank() == 2 == (B7 - I3).rank())
check("n7 : M − 2I et M − I écrites", M7 - 2 * I3 == M([[1, 1, 0], [-1, -1, 0], [0, 0, -1]]) and M7 - I3 == M([[2, 1, 0], [-1, 0, 0], [0, 0, 0]]))
f1, f2, f3 = M([1, -1, 0]), M([1, 0, 0]), M([0, 0, 1])
P7 = M.hstack(f1, f2, f3)
check("n7 : Mf1 = 2f1, Mf2 = f1 + 2f2, Mf3 = f3", M7 * f1 == 2 * f1 and M7 * f2 == f1 + 2 * f2 and M7 * f3 == f3)
check("n7 : (M − 2I)(x, y, z) = (x + y, −x − y, −z)", (M7 - 2 * I3) * M([x, y, z]) == M([x + y, -x - y, -z]))
check("n7 : P inversible, P⁻¹MP = B, colonnes de MP = (2, −2, 0), (3, −1, 0), (0, 0, 1) = PB",
      P7.det() != 0 and P7.inv() * M7 * P7 == B7 and M7 * P7 == P7 * B7 == M([[2, 3, 0], [-2, -1, 0], [0, 0, 1]]))
P71 = M([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
P72 = M([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
check("n7 : base (e3, e2, e1) : P1⁻¹BP1 = C", P71.inv() * B7 * P71 == C7)
check("n7 : base (e2, e1, e3) : Bᵀ", P72.inv() * B7 * P72 == B7.T == M([[2, 0, 0], [1, 2, 0], [0, 0, 1]]))
ok7 = True
for d in itertools.product(range(-3, 6), repeat=3):
    Dd = sp.diag(*d)
    if all((Dd - lam * I3).rank() == (B7 - lam * I3).rank() for lam in range(-3, 6)) and Dd.trace() == 5:
        ok7 = False
check("n7 : aucune diagonale (coefficients −3 … 5) n’a les invariants de B", ok7 and not B7.is_diagonalizable())
check("figure n7 : bloc (3 1 ; −1 1) ; f1 = (1, −1), f2 = (1, 0)", M(FIG.N7_M2) == M7[0:2, 0:2] and M(FIG.N7_F1) == f1[0:2, :] and M(FIG.N7_F2) == f2[0:2, :])

# ======================================================================
# EXERCICE nouveau-8
# ======================================================================
def dim_conditions(n, PF, p, QG, q):
    """Dimension de {u ∈ L(K^n) : u(F) ⊂ G}, F = Vect(p premières colonnes de PF), G = idem avec QG."""
    us = sp.symbols(f"m0:{n * n}")
    U = M(n, n, us)
    eqs = []
    Gmat = QG[:, :q] if q else None
    for j in range(p):
        img = U * PF[:, j]
        if q == 0:
            eqs += list(img)
        else:
            # img ∈ G ⇔ les coordonnées de img dans la base QG sur les vecteurs q+1..n sont nulles
            co = QG.inv() * img
            eqs += [co[i] for i in range(q, n)]
    if not eqs:
        return n * n
    Aeq = M([[sp.diff(e, v) for v in us] for e in eqs])
    return n * n - Aeq.rank()


for n in range(2, 5):
    for p in range(1, n):
        PF = inversible_alea(n)
        check(f"n8 : dim 𝒦 = n(n − p) (n = {n}, p = {p})", dim_conditions(n, PF, p, PF, 0) == n * (n - p))
        check(f"n8 : dim 𝒮 = n² − p(n − p) (n = {n}, p = {p})", dim_conditions(n, PF, p, PF, p) == n * n - p * (n - p))
        check(f"n8 : dim ℐ = np (n = {n}, p = {p})", dim_conditions(n, sp.eye(n), n, PF, p) == n * p)
        for q in range(0, n + 1):
            QG = inversible_alea(n)
            check(f"n8 : dim{{u(F) ⊂ G}} = n² − p(n − q) (n = {n}, p = {p}, q = {q})", dim_conditions(n, PF, p, QG, q) == n * n - p * (n - q))
# composée de deux éléments de K ∩ I : nulle (matrices à bloc haut-droit)
for k in range(5):
    n, p = 4, 2
    U1 = M(n, n, lambda i, j: random.randint(-3, 3) if (i < p and j >= p) else 0)
    U2 = M(n, n, lambda i, j: random.randint(-3, 3) if (i < p and j >= p) else 0)
    check(f"n8 (tirage {k}) : produit de deux éléments de 𝒦 ∩ ℐ nul", U1 * U2 == sp.zeros(n))
check("n8 : dim 𝒦 ∩ ℐ = p(n − p)", all(sum(1 for i in range(n) for j in range(n) if i < p and j >= p) == p * (n - p) for n in range(2, 6) for p in range(1, n)))
D8 = mat_poly(lambda P: sp.diff(P, X), 3, 3)
T8 = mat_poly(lambda P: X ** 2 * sp.diff(P, X, 2), 3, 3)
R8 = mat_poly(lambda P: P.subs(X, 0) + sp.diff(P, X).subs(X, 0) * X, 3, 3)


def dans_K(Mx):
    return Mx[:, 0:2] == sp.zeros(4, 2)


def dans_I(Mx):
    return Mx[2:4, :] == sp.zeros(2, 4)


def dans_S(Mx):
    return Mx[2:4, 0:2] == sp.zeros(2, 2)


check("n8 : matrices de D, T, R", D8 == M([[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]]) and T8 == sp.diag(0, 0, 2, 6) and R8 == sp.diag(1, 1, 0, 0))
check("n8 : D ∈ 𝒮 seulement", dans_S(D8) and not dans_K(D8) and not dans_I(D8))
check("n8 : T ∈ 𝒦 ∩ 𝒮, T ∉ ℐ", dans_K(T8) and dans_S(T8) and not dans_I(T8))
check("n8 : R ∈ ℐ ∩ 𝒮, R ∉ 𝒦 ; R projecteur", dans_I(R8) and dans_S(R8) and not dans_K(R8) and R8 ** 2 == R8)
check("figure n8 : n = 4, p = 2 ; dimensions 8, 8, 12", FIG.N8_N == 4 and FIG.N8_P == 2 and 4 * (4 - 2) == 8 and 4 * 2 == 8 and 16 - 2 * 2 == 12)

# ======================================================================
# EXERCICE nouveau-9
# ======================================================================
def base_E(n):
    return [(i, j) for i in range(n) for j in range(n)]


def mat_endo(phi, n):
    base = base_E(n)
    cols = []
    for (i, j) in base:
        img = phi(E(i, j, n))
        cols.append([img[k, l] for (k, l) in base])
    return M(cols).T


for n in (2, 3):
    As = M(n, n, sp.symbols(f"a0:{n * n}"))
    Bs = M(n, n, sp.symbols(f"b0:{n * n}"))
    LA = mat_endo(lambda Mx: As * Mx, n)
    RB = mat_endo(lambda Mx: Mx * Bs, n)
    AMB = mat_endo(lambda Mx: As * Mx * Bs, n)
    TT = mat_endo(lambda Mx: Mx.T, n)
    check(f"n9 : tr(L_A) = n tr(A) (n = {n})", sp.expand(LA.trace() - n * As.trace()) == 0)
    check(f"n9 : tr(R_B) = n tr(B) (n = {n})", sp.expand(RB.trace() - n * Bs.trace()) == 0)
    check(f"n9 : tr(M ↦ AMB) = tr A tr B (n = {n})", sp.expand(AMB.trace() - As.trace() * Bs.trace()) == 0)
    check(f"n9 : tr(M ↦ AM − MA) = 0 (n = {n})", sp.expand(LA.trace() - mat_endo(lambda Mx: Mx * As, n).trace()) == 0)
    check(f"n9 : tr(T) = n (n = {n})", TT.trace() == n)
    check(f"n9 : coefficient (i, j) de A E_ij = a_ii (n = {n})", all((As * E(i, j, n))[i, j] == As[i, i] for i in range(n) for j in range(n)))
    check(f"n9 : A E_ij = Σ_k a_ki E_kj (n = {n})", all(As * E(i, j, n) == sum((As[k, i] * E(k, j, n) for k in range(n)), sp.zeros(n)) for i in range(n) for j in range(n)))
a11, a12, a21, a22 = sp.symbols("a11 a12 a21 a22")
A9 = M([[a11, a12], [a21, a22]])
LA2 = mat_endo(lambda Mx: A9 * Mx, 2)
check("n9 : matrice de L_A pour n = 2 dans (E11, E12, E21, E22)",
      LA2 == M([[a11, 0, a12, 0], [0, a11, 0, a12], [a21, 0, a22, 0], [0, a21, 0, a22]]))
check("n9 : AE11 = a11 E11 + a21 E21, AE12, AE21, AE22",
      A9 * E(0, 0, 2) == a11 * E(0, 0, 2) + a21 * E(1, 0, 2) and A9 * E(0, 1, 2) == a11 * E(0, 1, 2) + a21 * E(1, 1, 2)
      and A9 * E(1, 0, 2) == a12 * E(0, 0, 2) + a22 * E(1, 0, 2) and A9 * E(1, 1, 2) == a12 * E(0, 1, 2) + a22 * E(1, 1, 2))
for n in range(1, 7):
    S = sum(1 for i in range(n) for j in range(n) if i <= j)
    Aa = n * (n - 1) // 2
    check(f"n9 : dim S_{n} = n(n + 1)/2, dim A_{n} = n(n − 1)/2, différence n, somme n²",
          S == n * (n + 1) // 2 and S - Aa == n and S + Aa == n * n)
for n in (2, 3):
    cs = sp.symbols(f"c0:{n * n}")
    def f9(Mx, cs=cs, n=n):
        return sum(cs[i * n + j] * Mx[i, j] for i in range(n) for j in range(n))
    eqs = []
    for (i, j) in base_E(n):
        for (k, l) in base_E(n):
            eqs.append(f9(E(i, j, n) * E(k, l, n)) - f9(E(k, l, n) * E(i, j, n)))
    solc = sp.solve(eqs, cs, dict=True)[0]
    fsol = M([solc.get(c, c) for c in cs])
    check(f"n9 : les f telles que f(MN) = f(NM) sont les c tr (n = {n})",
          len(fsol.free_symbols) == 1 and all(fsol[i * n + j] == (fsol[0] if i == j else 0) for i in range(n) for j in range(n)))
check("n9 : E_ii E_ij = E_ij et E_ij E_ii = 0 (i ≠ j) ; E_ij E_ji = E_ii",
      all(E(i, i, 3) * E(i, j, 3) == E(i, j, 3) and E(i, j, 3) * E(i, i, 3) == sp.zeros(3) and E(i, j, 3) * E(j, i, 3) == E(i, i, 3)
          for i in range(3) for j in range(3) if i != j))

# ======================================================================
# EXERCICE nouveau-10
# ======================================================================
for (n, p, r) in [(3, 4, 2), (4, 3, 2), (3, 3, 1), (2, 5, 2), (4, 4, 3), (1, 3, 1)]:
    Jr, Jp = J(r, n, p), J(r, p, n)
    check(f"n10 : J_r J′_r, J′_r J_r diagonales à r coefficients 1, J_r J′_r J_r = J_r ({n}, {p}, {r})",
          Jr * Jp == J(r, n, n) and Jp * Jr == J(r, p, p) and Jr * Jp * Jr == Jr and Jp * Jr * Jp == Jp and Jp == Jr.T)
    Q_, P_ = inversible_alea(n), inversible_alea(p)
    A_ = Q_ * Jr * P_
    G_ = P_.inv() * Jp * Q_.inv()
    check(f"n10 : AGA = A, GAG = G ({n}, {p}, {r})", A_ * G_ * A_ == A_ and G_ * A_ * G_ == G_)
    check(f"n10 : AG, GA projecteurs de trace r ({n}, {p}, {r})", (A_ * G_) ** 2 == A_ * G_ and (G_ * A_) ** 2 == G_ * A_
          and (A_ * G_).trace() == r == (G_ * A_).trace() and (A_ * G_).rank() == r)
    if n == p:
        if r < n:
            Nn = P_.inv() * E(n - 1, n - 1, n) * Q_.inv()
            check(f"n10 : N = P⁻¹E_nn Q⁻¹ ≠ 0 et AN = NA = 0 ({n}, {r})", Nn != sp.zeros(n) and A_ * Nn == sp.zeros(n) and Nn * A_ == sp.zeros(n)
                  and Jr * E(n - 1, n - 1, n) == sp.zeros(n))
        Pi = P_.inv() * Jr * P_
        check(f"n10 : A = (QP)(P⁻¹J_rP), Π² = Π ({n}, {r})", (Q_ * P_) * Pi == A_ and Pi ** 2 == Pi and (Q_ * P_).det() != 0)
A10 = M([[1, 2], [-1, -2]])
Q10, P10 = M([[1, 0], [-1, 1]]), M([[1, 2], [0, 1]])
check("n10 : A = QJ1P (colonne 1 de Q fois ligne 1 de P)", Q10 * J(1, 2, 2) * P10 == A10 == Q10.col(0) * P10.row(0))
check("n10 : P⁻¹ = (1 −2 ; 0 1), Q⁻¹ = (1 0 ; 1 1)", P10.inv() == M([[1, -2], [0, 1]]) and Q10.inv() == M([[1, 0], [1, 1]]))
G10 = P10.inv() * J(1, 2, 2) * Q10.inv()
check("n10 : G = E11, AG = (1 0 ; −1 0), (AG)² = AG, tr = 1, AGA = A, GAG = G",
      G10 == E(0, 0, 2) and A10 * G10 == M([[1, 0], [-1, 0]]) and (A10 * G10) ** 2 == A10 * G10 and (A10 * G10).trace() == 1
      and A10 * G10 * A10 == A10 and G10 * A10 * G10 == G10)
N10 = P10.inv() * E(1, 1, 2) * Q10.inv()
check("n10 : N = (−2 −2 ; 1 1), AN = NA = 0, A(−2, 1) = 0, (1, 1)A = 0",
      N10 == M([[-2, -2], [1, 1]]) and A10 * N10 == sp.zeros(2) and N10 * A10 == sp.zeros(2)
      and A10 * M([-2, 1]) == sp.zeros(2, 1) and M([[1, 1]]) * A10 == sp.zeros(1, 2))
Pi10 = P10.inv() * J(1, 2, 2) * P10
check("n10 : QP = (1 2 ; −1 −1), Π = (1 2 ; 0 0), Π² = Π, (QP)Π = A",
      Q10 * P10 == M([[1, 2], [-1, -1]]) and Pi10 == M([[1, 2], [0, 0]]) and Pi10 ** 2 == Pi10 and Q10 * P10 * Pi10 == A10)
Gp = -R(1, 2) * E(1, 1, 2)
check("n10 (remarque) : G′ = −½E22 vérifie AG′A = A et G′AG′ = G′", A10 * Gp * A10 == A10 and Gp * A10 * Gp == Gp and Gp != G10)

# ======================================================================
# EXERCICE nouveau-11
# ======================================================================
def strict_dom(Mx):
    n = Mx.shape[0]
    return all(abs(Mx[i, i]) > sum(abs(Mx[i, j]) for j in range(n) if j != i) for i in range(n))


cnt = 0
for k in range(60):
    n = random.randint(2, 4)
    Mx = M(n, n, lambda i, j: random.randint(-4, 4) + random.randint(-4, 4) * sp.I)
    for i in range(n):
        Mx[i, i] = sum(abs(Mx[i, j]) for j in range(n) if j != i) + random.randint(1, 3)
    if strict_dom(Mx):
        cnt += 1
        check(f"n11 (tirage {k}) : diagonale strictement dominante ⇒ inversible", sp.simplify(Mx.det()) != 0)
check("n11 : au moins 50 tirages testés", cnt >= 50)
check("n11 : (1 1 ; 1 1) : égalité, non inversible, (1, −1) dans le noyau",
      M([[1, 1], [1, 1]]).det() == 0 and M([[1, 1], [1, 1]]) * M([1, -1]) == sp.zeros(2, 1))
check("n11 : (1 2 ; 0 1) inversible et non dominante", M([[1, 2], [0, 1]]).det() != 0 and not strict_dom(M([[1, 2], [0, 1]])))
for n in range(2, 11):
    T3 = M(n, n, lambda i, j: 3 if i == j else (-1 if abs(i - j) == 1 else 0))
    T2 = M(n, n, lambda i, j: 2 if i == j else (-1 if abs(i - j) == 1 else 0))
    check(f"n11 : tridiag(−1, 3, −1) strictement dominante et inversible (n = {n})", strict_dom(T3) and T3.det() != 0)
    check(f"n11 : tridiag(−1, 2, −1) non strictement dominante mais inversible, det = n + 1 (n = {n})",
          (n == 2 or not strict_dom(T2)) and T2.det() == n + 1)
d_ = sp.symbols("d")
check("n11 : suite arithmétique x_k = kd nulle en 0 et en n + 1 ⇒ d = 0", sp.solve((10 + 1) * d_, d_) == [0])
M11 = M([[4, 1, -1], [1, -3, 1], [0, 1, 5]])
disques = [(M11[i, i], sum(abs(M11[i, j]) for j in range(3) if j != i)) for i in range(3)]
check("n11 : disques de M : (4, 2), (−3, 2), (5, 1) = données de la figure", disques == [(4, 2), (-3, 2), (5, 1)] == [tuple(d) for d in FIG.N11_DISQUES])
lams = [complex(sp.N(e)) for e in M11.eigenvals()]
check("n11 : les λ tels que M − λI non inversible sont dans les disques et de module ≥ 1",
      all(any(abs(l - c) <= r_ + 1e-9 for c, r_ in disques) for l in lams) and all(abs(l) >= 1 for l in lams))
check("n11 : 4 − 1 > 2, 3 − 1 ≥ 2, 5 − 1 > 1 (marges sur |λ| < 1)", 4 - 1 > 2 and 3 - 1 >= 2 and 5 - 1 > 1)
check("n11 : M inversible ; M − 4I inversible (4 est le centre de 𝒟1)", M11.det() != 0 and (M11 - 4 * I3).det() != 0)
N11 = M([[3, 2, 0], [1, 4, 3], [1, 1, 4]])
check("n11 : N non dominante par lignes (ligne 2 : 4 = 1 + 3), dominante par colonnes, inversible",
      not strict_dom(N11) and strict_dom(N11.T) and N11.det() != 0)

# ======================================================================
# EXERCICE nouveau-12
# ======================================================================
for k in range(15):
    n, p = random.randint(1, 4), random.randint(1, 4)
    r = random.randint(1, min(n, p))
    A_ = mat_alea(n, p, r)
    AtA = A_.T * A_
    check(f"n12 (tirage {k}) : rg(AᵀA) = rg(AAᵀ) = rg A", AtA.rank() == (A_ * A_.T).rank() == r)
    check(f"n12 (tirage {k}) : Ker(AᵀA) = Ker A", all(AtA * v == sp.zeros(p, 1) for v in A_.nullspace()) and len(AtA.nullspace()) == len(A_.nullspace()))
    check(f"n12 (tirage {k}) : Im(AᵀA) = Im(Aᵀ)", M.hstack(*A_.T.columnspace(), *AtA.columnspace()).rank() == r)
    Bv = M(n, 1, lambda i, j: random.randint(-3, 3))
    check(f"n12 (tirage {k}) : système normal compatible", M.hstack(AtA, A_.T * Bv).rank() == AtA.rank())
    compat = M.hstack(A_, Bv).rank() == A_.rank()
    fred = all((Y.T * Bv)[0] == 0 for Y in A_.T.nullspace())
    check(f"n12 (tirage {k}) : AX = B compatible ⇔ YᵀB = 0 pour Y ∈ Ker Aᵀ", compat == fred)
Ac = M([1, sp.I])
check("n12 : A = (1, i)ᵀ : AᵀA = 0 alors que rg A = 1", (Ac.T * Ac)[0] == 0 and Ac.rank() == 1)
A12 = M([[1, 0], [1, 1], [1, 2]])
B12 = M([1, 2, 4])
check("n12 : points de la figure (0, 1), (1, 2), (2, 4)", [tuple(pt) for pt in FIG.N12_POINTS] == [(0, 1), (1, 2), (2, 4)]
      and A12 == M([[1, xx] for xx, _ in FIG.N12_POINTS]) and B12 == M([yy for _, yy in FIG.N12_POINTS]))
check("n12 : Ker Aᵀ = Vect((1, −2, 1))", len(A12.T.nullspace()) == 1 and A12.T * M([1, -2, 1]) == sp.zeros(2, 1))
check("n12 : b1 − 2b2 + b3 = 1 ≠ 0 : incompatible", B12[0] - 2 * B12[1] + B12[2] == 1 and M.hstack(A12, B12).rank() == 3)
check("n12 : AᵀA = (3 3 ; 3 5), AᵀB = (7, 10)", A12.T * A12 == M([[3, 3], [3, 5]]) and A12.T * B12 == M([7, 10]))
sol12 = (A12.T * A12).solve(A12.T * B12)
check("n12 : α = 5/6, β = 3/2 ; 3α = 7 − 9/2 = 5/2", sol12 == M([R(5, 6), R(3, 2)]) and 7 - R(9, 2) == R(5, 2)
      and sol12 == M([FIG.N12_ALPHA, FIG.N12_BETA]))
res = B12 - A12 * sol12
check("n12 : écarts 1/6, −1/3, 1/6 ; somme nulle ; Σ x_k écart_k = 0", res == M([R(1, 6), R(-1, 3), R(1, 6)]) and sum(res) == 0 and (A12.T * res) == sp.zeros(2, 1))
check("n12 (moindres carrés) : la solution minimise la somme des carrés (tests)", all(
    sum(e ** 2 for e in (B12 - A12 * sol12)) <= sum(e ** 2 for e in (B12 - A12 * (sol12 + M([R(a, 7), R(b, 5)])))) for a in range(-3, 4) for b in range(-3, 4)))

# ======================================================================
# FIGURES — valeurs diverses
# ======================================================================
check("figures : 24 figures déclarées (12 du cours, 12 des exercices)", len(FIG.FIGURES) == 24
      and sum(1 for f in FIG.FIGURES if f.startswith("c_")) == 12)
import json
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
fichiers = {v["fichier"] for sec in corr.values() for d in sec.values() for v in d.values()}
check("figures : chaque fichier de correspondance.json est une figure déclarée", all(f[:-4] in FIG.FIGURES for f in fichiers))
check("figures : chaque figure déclarée est utilisée", all(nom + ".png" in fichiers for nom in FIG.FIGURES))
for nom_doc, tx, cle in (("cours", COURS, ("cours", "471")), ("fiche", FICHE, ("fiches", "409"))):
    pos = set(re.findall(r"\[IMAGE_(\d+)\]", tx))
    check(f"figures : positions du {nom_doc} = correspondance", pos == set(corr[cle[0]][cle[1]].keys()))
for eid, b in BLOCS.items():
    pos = set(re.findall(r"\[IMAGE_(\d+)\]", b))
    check(f"figures : positions de {eid} = correspondance", pos == set(corr["exercices"].get(eid, {}).keys()))

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", tx, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun \\qquad (une formule par ligne)", "\\qquad" not in tx)
    mauvais = re.findall(r"\\begin\{aligned\}\s*\[", tx)
    check(f"forme : {nom}, aucun aligned qui commence par un crochet", not mauvais)
    check(f"forme : {nom}, aucun emoji ni HTML", not re.search(r"<(?!!--)[a-zA-Z/]", tx))
    check(f"forme : {nom}, encadrés équilibrés", tx.count("\n:::") >= 2 and all(
        (len(re.findall(r"^::: ?\w", part, re.M)) == len(re.findall(r"^:::\s*$", part, re.M)))
        for part in re.split(r"^(?:Énoncé|Étapes|Solution):\s*$", tx, flags=re.M)))
check("forme : titres officiels du cours et de la fiche", COURS.startswith("Titre: Matrices\n") and FICHE.startswith("Titre: Matrices\n"))
check("forme : 12 exercices, Id 5754 à 5765 (définitifs après import)", list(BLOCS) == [str(k) for k in range(5754, 5766)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet », sans _ ni ∧", len(set(titres)) == len(titres) == 12
      and all(" - " in tt and "_" not in tt and "∧" not in tt for tt in titres))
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
    check(f"forme : {eid}, questions numérotées 1 … {nq}", re.findall(r"^## Question (\d+)", et, re.M) == [str(k) for k in range(1, nq + 1)])
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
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
    check(f"forme : {eid}, sous-questions écrites « - a) »", not re.search(r"^\s*[a-d]\) ", en, re.M))

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
