# -*- coding: utf-8 -*-
"""Vérifications de la notion 466 « Calcul matriciel et systèmes linéaires » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Méthodes :
- calcul exact avec sympy : produits, inverses, puissances (formules générales
  testées sur de nombreux exposants), systèmes (solutions, échelonnement, conditions
  de compatibilité), identités symboliques sur des matrices génériques ;
- vérifications EXHAUSTIVES sur les petites tailles : E_{i,j}E_{k,l} pour toutes les
  tailles ≤ 3, effet de chaque matrice d’opération élémentaire (à gauche et à droite),
  inverses de ces matrices, tests aléatoires (graine fixée) des théorèmes généraux ;
- valeurs des figures relues dans figures/figures.py (importé) ;
- contrôles de forme du texte (12 exercices, rubriques, aucun « on voit facilement »,
  aucun < ou > nu dans une formule, titres officiels).

Exécution : python verif_466.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import itertools
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []
random.seed(466)
M = sp.Matrix
R = sp.Rational
I2, I3, I4 = sp.eye(2), sp.eye(3), sp.eye(4)


def check(nom, cond):
    cond = bool(cond)
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def eq(A, B):
    A, B = M(A), M(B)
    return A.shape == B.shape and sp.simplify(A - B) == sp.zeros(*A.shape)


def E(i, j, n, p=None):
    p = p or n
    Z = sp.zeros(n, p)
    Z[i - 1, j - 1] = 1
    return Z


def delta(i, j):
    return 1 if i == j else 0


def T(i, j, lam, n):
    return sp.eye(n) + lam * E(i, j, n)


def Dil(i, lam, n):
    return sp.eye(n) + (lam - 1) * E(i, i, n)


def Pe(i, j, n):
    return sp.eye(n) - E(i, i, n) - E(j, j, n) + E(i, j, n) + E(j, i, n)


def gen(n, p, nom):
    return M(n, p, lambda i, j: sp.Symbol(f"{nom}{i + 1}{j + 1}"))


def rand_mat(n, p, a=-4, b=4):
    return M(n, p, lambda i, j: random.randint(a, b))


# figures (valeurs dessinées)
spec = importlib.util.spec_from_file_location("fig466", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

# ======================================================================= COURS
# I. Définitions, combinaisons, matrices élémentaires
Aex = M([[1, 0, -2], [3, sp.I, 5]])
check("cours : a_{2,1} = 3, a_{1,3} = -2", Aex[1, 0] == 3 and Aex[0, 2] == -2 and Aex.shape == (2, 3))
for (n, p) in ((2, 3), (3, 2), (3, 3)):
    G = gen(n, p, "a")
    S = sum((G[i, j] * E(i + 1, j + 1, n, p) for i in range(n) for j in range(p)), sp.zeros(n, p))
    check(f"cours : décomposition sur les E_ij ({n}x{p})", eq(S, G))
    for (i, j) in itertools.product(range(1, n + 1), range(1, p + 1)):
        Eij = E(i, j, n, p)
        check(f"cours : [E_{i}{j}]_kl = δ_ik δ_jl ({n}x{p})",
              all(Eij[k - 1, l - 1] == delta(i, k) * delta(j, l) for k in range(1, n + 1) for l in range(1, p + 1)))
check("cours : exemple de décomposition", eq(4 * E(1, 1, 2, 3) - E(1, 2, 2, 3) + 2 * E(2, 2, 2, 3) + 7 * E(2, 3, 2, 3), [[4, -1, 0], [0, 2, 7]]))
x = sp.symbols("x1:6")
check("cours : Σ δ_ik x_k = x_i", all(sum(delta(i, k) * x[k - 1] for k in range(1, 6)) == x[i - 1] for i in range(1, 6)))
check("cours : E11, E12, E21, E22 affichées", eq(E(1, 2, 2), [[0, 1], [0, 0]]) and eq(E(2, 1, 2), [[0, 0], [1, 0]]))

# II. Produit
A = M(FIG.COLONNES_A)
X = M(FIG.COLONNES_X)
check("cours : AX = (1, 5)", eq(A * X, [1, 5]))
check("cours : AX = 1 C1 + 2 C2", eq(A * X, 1 * A[:, 0] + 2 * A[:, 1]))
check("cours : (1, 2) unique solution de 3x − y = 1, x + 2y = 5", sp.solve([3 * sp.Symbol("x") - sp.Symbol("y") - 1, sp.Symbol("x") + 2 * sp.Symbol("y") - 5]) == {sp.Symbol("x"): 1, sp.Symbol("y"): 2})
for (n, p) in ((2, 3), (3, 4), (4, 2)):
    G = gen(n, p, "a")
    Xg = M(sp.symbols(f"y1:{p + 1}"))
    check(f"cours : AX combinaison des colonnes ({n}x{p})", eq(G * Xg, sum((Xg[k] * G[:, k] for k in range(p)), sp.zeros(n, 1))))
Bi = M([[1, 2], [3, -1]])
Ai = M([[2, 1], [1, -1]])
check("cours : composition des substitutions AB = (5 3 ; −2 3)", eq(Ai * Bi, [[5, 3], [-2, 3]]))
x1, x2 = sp.symbols("x_1 x_2")
y1, y2 = x1 + 2 * x2, 3 * x1 - x2
z1, z2 = sp.expand(2 * y1 + y2), sp.expand(y1 - y2)
check("cours : z1 = 5x1 + 3x2, z2 = −2x1 + 3x2", z1 == 5 * x1 + 3 * x2 and z2 == -2 * x1 + 3 * x2)
check("cours : 5 = 2×1 + 1×3 et 3 = 2×2 + 1×(−1)", 2 * 1 + 1 * 3 == 5 and 2 * 2 + 1 * (-1) == 3)
Ap = M([[1, 2, 0], [-1, 1, 3]])
Bp = M([[2, 1], [0, -1], [1, 4]])
check("cours : AB (rectangulaires)", eq(Ap * Bp, [[2, -1], [1, 10]]))
check("cours : BA (3x3)", eq(Bp * Ap, [[1, 5, 3], [1, -1, -3], [-3, 6, 12]]))
check("cours : [AB]_22 = 10", (-1) * 1 + 1 * (-1) + 3 * 4 == 10)
Rq, Dq = M(FIG.R_QUART), M(FIG.D_ETIRE)
check("cours : R = quart de tour", eq(Rq, [[0, -1], [1, 0]]) and eq(Rq * M([1, 0]), [0, 1]) and eq(Rq * M([0, 1]), [-1, 0]))
check("cours : DR = (0 −2 ; 1 0)", eq(Dq * Rq, [[0, -2], [1, 0]]))
check("cours : RD = (0 −1 ; 2 0)", eq(Rq * Dq, [[0, -1], [2, 0]]))
check("cours : DR ≠ RD", not eq(Dq * Rq, Rq * Dq))
# propriétés du produit (matrices génériques)
Ag, Ag2 = gen(2, 3, "a"), gen(2, 3, "c")
Bg, Bg2 = gen(3, 2, "b"), gen(3, 2, "d")
Cg = gen(2, 4, "e")
lam, mu = sp.symbols("lambda mu")
check("cours : bilinéarité à droite", eq(Ag * (lam * Bg + mu * Bg2), lam * Ag * Bg + mu * Ag * Bg2))
check("cours : bilinéarité à gauche", eq((lam * Ag + mu * Ag2) * Bg, lam * Ag * Bg + mu * Ag2 * Bg))
check("cours : associativité (2x3)(3x2)(2x4)", eq((Ag * Bg) * Cg, Ag * (Bg * Cg)))
check("cours : I_n A = A = A I_p", eq(sp.eye(2) * Ag, Ag) and eq(Ag * sp.eye(3), Ag))
check("cours : [I_n]_ij = δ_ij", all(sp.eye(4)[i, j] == delta(i, j) for i in range(4) for j in range(4)))
Xg3 = M(sp.symbols("t1:3"))
check("cours : A(BX) = (AB)X", eq(Ag * (Bg * Xg3), (Ag * Bg) * Xg3))
# colonnes et lignes d’un produit
check("cours : colonne j de AB = A × colonne j de B", all(eq((Ag * Bg)[:, j], Ag * Bg[:, j]) for j in range(2)))
check("cours : ligne i de AB = combinaison des lignes de B", all(eq((Ag * Bg)[i, :], sum((Ag[i, k] * Bg[k, :] for k in range(3)), sp.zeros(1, 2))) for i in range(2)))
# E_ij E_kl = δ_jk E_il, toutes tailles ≤ 3
ok = True
for n, p, q in itertools.product(range(1, 4), repeat=3):
    for i, j, k, l in itertools.product(range(1, n + 1), range(1, p + 1), range(1, p + 1), range(1, q + 1)):
        if not eq(E(i, j, n, p) * E(k, l, p, q), delta(j, k) * E(i, l, n, q)):
            ok = False
check("cours : E_ij E_kl = δ_jk E_il (toutes tailles ≤ 3, exhaustif)", ok)
check("cours : E12 E23 = E13 et E23 E12 = 0 dans M3", eq(E(1, 2, 3) * E(2, 3, 3), E(1, 3, 3)) and eq(E(2, 3, 3) * E(1, 2, 3), sp.zeros(3)))
# E_ij A et A E_ij
G34 = gen(3, 4, "g")
ok_l, ok_r = True, True
for i, j in itertools.product(range(1, 4), repeat=2):
    P_ = E(i, j, 3) * G34
    for r in range(1, 4):
        attendu = G34[j - 1, :] if r == i else sp.zeros(1, 4)
        ok_l &= eq(P_[r - 1, :], attendu)
for i, j in itertools.product(range(1, 5), repeat=2):
    P_ = G34 * E(i, j, 4)
    for c in range(1, 5):
        attendu = G34[:, i - 1] if c == j else sp.zeros(3, 1)
        ok_r &= eq(P_[:, c - 1], attendu)
check("cours : E_ij A a pour seule ligne non nulle la ligne j de A, en position i", ok_l)
check("cours : A E_ij a pour seule colonne non nulle la colonne i de A, en position j", ok_r)
# E_ij X dépose x_j en position i
Xg4 = M(sp.symbols("u1:5"))
check("cours : E_ij X = x_j en position i", all(eq(E(i, j, 4) * Xg4, Xg4[j - 1] * sp.eye(4)[:, i - 1]) for i in range(1, 5) for j in range(1, 5)))

# III. Transposée
check("cours : transposée de l’exemple", eq(Ap.T, [[1, -1], [2, 1], [0, 3]]))
check("cours : (A^T)^T = A, linéarité", eq(Ag.T.T, Ag) and eq((lam * Ag + mu * Ag2).T, lam * Ag.T + mu * Ag2.T))
check("cours : (AB)^T = B^T A^T (générique)", eq((Ag * Bg).T, Bg.T * Ag.T))
check("cours : (AB)^T = (2 1 ; −1 10) = B^T A^T", eq((Ap * Bp).T, [[2, 1], [-1, 10]]) and eq(Bp.T * Ap.T, [[2, 1], [-1, 10]]))
check("cours : A^T B^T est 3x3", (Ap.T * Bp.T).shape == (3, 3))
check("cours : (1, 0, 2)^T est une colonne", M([[1, 0, 2]]).T.shape == (3, 1))
xr = M(sp.symbols("r1:5", real=True))
check("cours : X^T X = somme des carrés", sp.expand((xr.T * xr)[0]) == sum(v ** 2 for v in xr))

# IV. Anneau
check("cours : (λI)A = λA = A(λI)", eq((lam * I3) * gen(3, 3, "m"), lam * gen(3, 3, "m")) and eq(gen(3, 3, "m") * (lam * I3), lam * gen(3, 3, "m")))
for n in (2, 3, 4):
    check(f"cours : E12E21 = E11, E21E12 = E22, E12² = 0 (n = {n})",
          eq(E(1, 2, n) * E(2, 1, n), E(1, 1, n)) and eq(E(2, 1, n) * E(1, 2, n), E(2, 2, n)) and eq(E(1, 2, n) ** 2, sp.zeros(n)))
Z1, Z2 = M(FIG.COMPAT_A), M([[2, -4], [-1, 2]])
check("cours : (1 2 ; 2 4)(2 −4 ; −1 2) = 0", eq(Z1 * Z2, sp.zeros(2)))
check("cours : produit dans l’autre ordre = (−6 −12 ; 3 6)", eq(Z2 * Z1, [[-6, -12], [3, 6]]))
check("cours : AB = AC sans B = C (C = 0)", eq(Z1 * Z2, Z1 * sp.zeros(2)) and Z2 != sp.zeros(2))
Ag3, Bg3 = gen(3, 3, "a"), gen(3, 3, "b")
check("cours : (A+B)² = A² + AB + BA + B²", eq((Ag3 + Bg3) ** 2, Ag3 ** 2 + Ag3 * Bg3 + Bg3 * Ag3 + Bg3 ** 2))
check("cours : (A+B)² ≠ A² + 2AB + B² en général", not eq((E(1, 1, 2) + E(1, 2, 2)) ** 2, E(1, 1, 2) ** 2 + 2 * E(1, 1, 2) * E(1, 2, 2) + E(1, 2, 2) ** 2))
check("cours : A^k A^l = A^(k+l), (A^k)^l = A^(kl)", eq(Z2 ** 2 * Z2 ** 3, Z2 ** 5) and eq((Z2 ** 2) ** 3, Z2 ** 6))
# binôme : A = 2I + N
Nb = M([[0, 2, 0], [0, 0, 1], [0, 0, 0]])
Ab = M([[2, 2, 0], [0, 2, 1], [0, 0, 2]])
check("cours : A = 2I3 + N", eq(Ab, 2 * I3 + Nb))
check("cours : N² = (0 0 2 ; 0 0 0 ; 0 0 0) et N³ = 0", eq(Nb ** 2, [[0, 0, 2], [0, 0, 0], [0, 0, 0]]) and eq(Nb ** 3, sp.zeros(3)))
for m in range(0, 15):
    form = M([[2 ** m, m * 2 ** m, sp.Rational(m * (m - 1) * 2 ** m, 4)], [0, 2 ** m, sp.Rational(m * 2 ** m, 2)], [0, 0, 2 ** m]])
    check(f"cours : A^m (formule, m = {m})", eq(Ab ** m, form))
    if m >= 2:
        check(f"cours : binôme à trois termes (m = {m})",
              eq(Ab ** m, 2 ** m * I3 + m * sp.Rational(2) ** (m - 1) * Nb + sp.binomial(m, 2) * sp.Rational(2) ** (m - 2) * Nb ** 2))
# diagonales et triangulaires
a_, b_ = sp.symbols("a1:4"), sp.symbols("b1:4")
check("cours : diag(a) diag(b) = diag(ab)", eq(sp.diag(*a_) * sp.diag(*b_), sp.diag(*[a_[i] * b_[i] for i in range(3)])))
check("cours : diag(a)^m = diag(a^m), m = 5", eq(sp.diag(*a_) ** 5, sp.diag(*[v ** 5 for v in a_])))
T1 = M([[1, 2, -1], [0, 3, 1], [0, 0, 2]])
T2 = M([[2, 0, 1], [0, -1, 4], [0, 0, 1]])
check("cours : exemple de produit triangulaire", eq(T1 * T2, [[2, -2, 8], [0, -3, 13], [0, 0, 2]]))
ok_t, ok_n, ok_k = True, True, True
for essai in range(60):
    n = random.randint(2, 5)
    U1 = M(n, n, lambda i, j: random.randint(-5, 5) if i <= j else 0)
    U2 = M(n, n, lambda i, j: random.randint(-5, 5) if i <= j else 0)
    Pr = U1 * U2
    ok_t &= all(Pr[i, j] == 0 for i in range(n) for j in range(n) if i > j) and all(Pr[i, i] == U1[i, i] * U2[i, i] for i in range(n))
    L1, L2 = U1.T, U2.T
    PrL = L1 * L2
    ok_t &= all(PrL[i, j] == 0 for i in range(n) for j in range(n) if i < j)
    Ns = M(n, n, lambda i, j: random.randint(-5, 5) if i < j else 0)
    ok_n &= Ns ** n == sp.zeros(n)
    for m in range(1, n + 1):
        Pm = Ns ** m
        ok_k &= all(Pm[i, j] == 0 for i in range(n) for j in range(n) if j - i < m)
check("cours : produit de triangulaires (sup. et inf.), diagonale (60 essais)", ok_t)
check("cours : triangulaire supérieure stricte ⇒ N^n = 0 (60 essais)", ok_n)
check("cours : [N^m]_ij = 0 si j − i < m (récurrence, 60 essais)", ok_k)
# symétriques, antisymétriques
Ms = M([[1, 2, 0], [4, 3, -1], [2, 5, 0]])
Ss, Ts = (Ms + Ms.T) / 2, (Ms - Ms.T) / 2
check("cours : S de l’exemple", eq(Ss, [[1, 3, 1], [3, 3, 2], [1, 2, 0]]))
check("cours : T de l’exemple", eq(Ts, [[0, -1, -1], [1, 0, -3], [1, 3, 0]]))
check("cours : S symétrique, T antisymétrique, S + T = A", eq(Ss.T, Ss) and eq(Ts.T, -Ts) and eq(Ss + Ts, Ms))
check("cours : s_12 = (2 + 4)/2 = 3", Ss[0, 1] == 3)
check("cours : exemples S2 et A2", eq(M([[1, 3], [3, 2]]).T, M([[1, 3], [3, 2]])) and eq(M([[0, -5], [5, 0]]).T, -M([[0, -5], [5, 0]])))
Gq = gen(3, 3, "q")
Sg, Tg = (Gq + Gq.T) / 2, (Gq - Gq.T) / 2
check("cours : décomposition générique", eq(Sg + Tg, Gq) and eq(Sg.T, Sg) and eq(Tg.T, -Tg))
check("cours : diagonale d’une antisymétrique nulle", all(Tg[i, i] == 0 for i in range(3)))
# inversibles
ok_inv = True
for essai in range(40):
    n = random.randint(2, 4)
    Ar = rand_mat(n, n)
    if Ar.det() == 0:
        continue
    ok_inv &= eq(Ar.T.inv(), Ar.inv().T)
check("cours : (A^T)^(-1) = (A^(-1))^T (40 essais)", ok_inv)
Ar, Br = M([[1, 2], [3, 4]]), M([[0, 1], [1, 1]])
check("cours : (AB)^(-1) = B^(-1) A^(-1)", eq((Ar * Br).inv(), Br.inv() * Ar.inv()) and not eq((Ar * Br).inv(), Ar.inv() * Br.inv()))
check("cours : GL_n non stable par addition", I2.det() != 0 and (-I2).det() != 0 and (I2 + (-I2)).det() == 0)
Ac = M([[1, 0, 3], [2, 0, 5], [4, 0, 6]])
check("cours : colonne nulle ⇒ AX = 0 avec X = e_j", eq(Ac * M([0, 1, 0]), [0, 0, 0]))
Ae = M([[1, 1, 3], [2, 2, 5], [4, 4, 6]])
check("cours : deux colonnes égales ⇒ AX = 0 avec X = e_j − e_k", eq(Ae * M([1, -1, 0]), [0, 0, 0]))
check("cours : (1 2 ; 2 4) non inversible", Z1.det() == 0 and eq(Z1 * Z2[:, 0], [0, 0]))
dd = sp.symbols("d1:4", nonzero=True)
check("cours : diag(d)^(-1) = diag(1/d)", eq(sp.diag(*dd) * sp.diag(*[1 / v for v in dd]), I3))
a, b, c, d = sp.symbols("a b c d")
A2, At = M([[a, b], [c, d]]), M([[d, -b], [-c, a]])
check("cours : A Ã = Ã A = (ad − bc) I2", eq(A2 * At, (a * d - b * c) * I2) and eq(At * A2, (a * d - b * c) * I2))
check("cours : formule de l’inverse 2x2", eq(A2.inv(), At / (a * d - b * c)))

# V. Opérations élémentaires
check("cours : T21(−2)", eq(T(2, 1, -2, 3), [[1, 0, 0], [-2, 1, 0], [0, 0, 1]]))
check("cours : D3(5)", eq(Dil(3, 5, 3), sp.diag(1, 1, 5)))
check("cours : P13", eq(Pe(1, 3, 3), [[0, 0, 1], [0, 1, 0], [1, 0, 0]]))
Gop = gen(3, 4, "o")
ok_g, ok_d = True, True
for i, j in itertools.permutations(range(1, 4), 2):
    Lg = T(i, j, lam, 3) * Gop
    att = Gop.copy()
    att[i - 1, :] = Gop[i - 1, :] + lam * Gop[j - 1, :]
    ok_g &= eq(Lg, att)
    Pg = Pe(i, j, 3) * Gop
    att2 = Gop.copy()
    att2[i - 1, :], att2[j - 1, :] = Gop[j - 1, :], Gop[i - 1, :]
    ok_g &= eq(Pg, att2)
for i in range(1, 4):
    att = Gop.copy()
    att[i - 1, :] = lam * Gop[i - 1, :]
    ok_g &= eq(Dil(i, lam, 3) * Gop, att)
for i, j in itertools.permutations(range(1, 5), 2):
    Rd = Gop * T(i, j, lam, 4)
    att = Gop.copy()
    att[:, j - 1] = Gop[:, j - 1] + lam * Gop[:, i - 1]
    ok_d &= eq(Rd, att)
    att2 = Gop.copy()
    att2[:, i - 1], att2[:, j - 1] = Gop[:, j - 1], Gop[:, i - 1]
    ok_d &= eq(Gop * Pe(i, j, 4), att2)
for i in range(1, 5):
    att = Gop.copy()
    att[:, i - 1] = lam * Gop[:, i - 1]
    ok_d &= eq(Gop * Dil(i, lam, 4), att)
check("cours : à gauche, opérations sur les lignes (exhaustif, n = 3)", ok_g)
check("cours : à droite, opérations sur les colonnes (exhaustif, p = 4)", ok_d)
ok_i = True
lnz = sp.Symbol("l", nonzero=True)
for n in (2, 3, 4):
    for i, j in itertools.permutations(range(1, n + 1), 2):
        ok_i &= eq(T(i, j, lam, n) * T(i, j, -lam, n), sp.eye(n)) and eq(T(i, j, -lam, n) * T(i, j, lam, n), sp.eye(n))
        ok_i &= eq(Pe(i, j, n) ** 2, sp.eye(n)) and eq(E(i, j, n) ** 2, sp.zeros(n))
    for i in range(1, n + 1):
        ok_i &= eq(Dil(i, lnz, n) * Dil(i, 1 / lnz, n), sp.eye(n))
check("cours : inverses des matrices d’opérations (n ≤ 4)", ok_i)
check("cours : D3(5) T21(−2) A = opérations successives", eq(Dil(3, 5, 3) * T(2, 1, -2, 3) * Gop,
      M.vstack(Gop[0, :], Gop[1, :] - 2 * Gop[0, :], 5 * Gop[2, :])))
ok_p = True
for essai in range(40):
    Ar = rand_mat(3, 3)
    Ep = T(2, 1, random.randint(-3, 3), 3) * Dil(3, random.choice([-2, 2, 3]), 3) * Pe(1, 2, 3)
    ok_p &= ((Ep * Ar).det() == 0) == (Ar.det() == 0) and ((Ar * Ep).det() == 0) == (Ar.det() == 0)
check("cours : les opérations élémentaires préservent l’inversibilité (40 essais)", ok_p)

# VI. Systèmes
As = M([[1, 2, 0, 1], [2, 4, 1, 4], [1, 2, 1, 3]])
bs = M([1, 4, 3])
Aug = As.row_join(bs)
Et1 = T(2, 1, -2, 3) * Aug
Et1 = T(3, 1, -1, 3) * Et1
check("cours : après L2 − 2L1, L3 − L1", eq(Et1, [[1, 2, 0, 1, 1], [0, 0, 1, 2, 2], [0, 0, 1, 2, 2]]))
Et2 = T(3, 2, -1, 3) * Et1
check("cours : après L3 − L2", eq(Et2, [[1, 2, 0, 1, 1], [0, 0, 1, 2, 2], [0, 0, 0, 0, 0]]))
check("cours : pivots en colonnes 1 et 3", As.rref()[1] == (0, 2))
X0s, Y1s, Y2s = M([1, 0, 2, 0]), M([-2, 1, 0, 0]), M([-1, 0, -2, 1])
check("cours : X0 solution, Y1 et Y2 homogènes", eq(As * X0s, bs) and eq(As * Y1s, [0, 0, 0]) and eq(As * Y2s, [0, 0, 0]))
s2, s4 = sp.symbols("s2 s4")
Xgen = X0s + s2 * Y1s + s4 * Y2s
sol = sp.solve(list(As * M(sp.symbols("w1:5")) - bs), sp.symbols("w1 w3"), dict=True)[0]
check("cours : solutions x3 = 2 − 2x4, x1 = 1 − 2x2 − x4",
      sp.simplify(sol[sp.Symbol("w3")] - (2 - 2 * sp.Symbol("w4"))) == 0 and sp.simplify(sol[sp.Symbol("w1")] - (1 - 2 * sp.Symbol("w2") - sp.Symbol("w4"))) == 0)
check("cours : X0 + x2 Y1 + x4 Y2 solutions pour tous x2, x4", eq(As * Xgen, bs))
bb = M(sp.symbols("b1:4"))
Eg = T(3, 2, -1, 3) * T(3, 1, -1, 3) * T(2, 1, -2, 3)
check("cours : dernière ligne b1 − b2 + b3", sp.expand((Eg * bb)[2] - (bb[0] - bb[1] + bb[2])) == 0)
check("cours : chaque colonne vérifie 2e = 1er + 3e", all(As[1, j] == As[0, j] + As[2, j] for j in range(4)))
check("cours : compatible ⟺ b2 = b1 + b3 (rang)", (As.row_join(M([1, 2, 1]))).rank() == 2 and (As.row_join(M([1, 0, 1]))).rank() == 3)
C1c, C2c = Z1[:, 0], Z1[:, 1]
check("cours : C2 = 2 C1", eq(C2c, 2 * C1c))
check("cours : (3, 6) = 3 C1 compatible", eq(M(FIG.COMPAT_B1), 3 * C1c) and Z1.row_join(M(FIG.COMPAT_B1)).rank() == 1)
check("cours : (3, 2) incompatible", Z1.row_join(M(FIG.COMPAT_B2)).rank() == 2)
check("cours : X0 = (1, 1) solution de x + 2y = 3", eq(Z1 * M(FIG.STRUCT_X0), FIG.COMPAT_B1))
check("cours : Y = (−2, 1) homogène", eq(Z1 * M(FIG.STRUCT_Y), [0, 0]))
tt = sp.Symbol("t")
check("cours : X0 + tY solutions", eq(Z1 * (M(FIG.STRUCT_X0) + tt * M(FIG.STRUCT_Y)), FIG.COMPAT_B1))
Eq_ = sp.Symbol("e")
check("cours : E(A | B) = (EA | EB)", eq(Eg * As.row_join(bb), (Eg * As).row_join(Eg * bb)))

# VII. Inverse
ok_c = True
for essai in range(80):
    n = random.randint(2, 4)
    Ar = rand_mat(n, n, -2, 2)
    inv = Ar.det() != 0
    ok_c &= inv == (len(Ar.nullspace()) == 0) == (Ar.rref()[0] == sp.eye(n))
check("cours : inversible ⟺ AX = 0 ⇒ X = 0 ⟺ A se ramène à I_n (80 essais)", ok_c)
check("cours : (1 0)(1 ; 0) = I1, autre ordre = E11", eq(M([[1, 0]]) * M([1, 0]), sp.eye(1)) and eq(M([1, 0]) * M([[1, 0]]), E(1, 1, 2)))
Ainv = M([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
u, v, w = sp.symbols("u v w")
solx = sp.solve([sp.Symbol("x") + sp.Symbol("y") - u, sp.Symbol("y") + sp.Symbol("z") - v, sp.Symbol("x") + sp.Symbol("z") - w], sp.symbols("x y z"), dict=True)[0]
check("cours : x = (u − v + w)/2", sp.simplify(solx[sp.Symbol("x")] - (u - v + w) / 2) == 0)
check("cours : y = (u + v − w)/2", sp.simplify(solx[sp.Symbol("y")] - (u + v - w) / 2) == 0)
check("cours : z = (−u + v + w)/2", sp.simplify(solx[sp.Symbol("z")] - (-u + v + w) / 2) == 0)
check("cours : 2z = v + w − u après substitutions", sp.expand(2 * solx[sp.Symbol("z")] - (v + w - u)) == 0)
Ainv_att = R(1, 2) * M([[1, -1, 1], [1, 1, -1], [-1, 1, 1]])
check("cours : A^(-1) = ½(1 −1 1 ; 1 1 −1 ; −1 1 1)", eq(Ainv.inv(), Ainv_att))
Tab = Ainv.row_join(I3)
Tab = T(3, 1, -1, 3) * Tab
Tab = T(3, 2, 1, 3) * Tab
check("cours : Gauss-Jordan, tableau intermédiaire", eq(Tab, [[1, 1, 0, 1, 0, 0], [0, 1, 1, 0, 1, 0], [0, 0, 2, -1, 1, 1]]))
Tab = T(1, 2, -1, 3) * T(2, 3, -1, 3) * Dil(3, R(1, 2), 3) * Tab
check("cours : Gauss-Jordan, tableau final (I3 | A^(-1))", eq(Tab, I3.row_join(Ainv_att)))
ok_tri = True
for essai in range(50):
    n = random.randint(2, 5)
    U1 = M(n, n, lambda i, j: (random.choice([-3, -2, -1, 1, 2, 3]) if i == j else random.randint(-4, 4)) if i <= j else 0)
    Ui = U1.inv()
    ok_tri &= all(Ui[i, j] == 0 for i in range(n) for j in range(n) if i > j) and all(Ui[i, i] == 1 / U1[i, i] for i in range(n))
    U0 = U1.copy()
    k0 = random.randint(0, n - 1)
    U0[k0, k0] = 0
    ok_tri &= U0.det() == 0 and len(U0.nullspace()) > 0
check("cours : triangulaire inversible ⟺ diagonale sans zéro, inverse triangulaire de diagonale 1/t_ii (50 essais)", ok_tri)
a_nz, d_nz = sp.symbols("a d", nonzero=True)
check("cours : inverse d’une triangulaire 2x2", eq(M([[a_nz, b], [0, d_nz]]).inv(), M([[1 / a_nz, -b / (a_nz * d_nz)], [0, 1 / d_nz]])))

# ======================================================================= FIGURES
check("figure c_colonnes : C1 = (3, 1), C2 = (−1, 2)", eq(M(FIG.COLONNES_A)[:, 0], [3, 1]) and eq(M(FIG.COLONNES_A)[:, 1], [-1, 2]))
check("figure c_colonnes : AX = (1, 5)", FIG.mat_vec(FIG.COLONNES_A, FIG.COLONNES_X) == [1, 5])
check("figure c_composition : images", eq(Dq * Rq, [[0, -2], [1, 0]]) and eq(Rq * Dq, [[0, -1], [2, 0]]))
check("figure c_transposee : matrice de l’exemple", FIG.TRANSPOSEE_A == [[1, 2, 0], [-1, 1, 3]])
check("figure c_compatibilite : B1 sur D, B2 hors de D", FIG.COMPAT_B1[1] == 2 * FIG.COMPAT_B1[0] and FIG.COMPAT_B2[1] != 2 * FIG.COMPAT_B2[0])
X0f, Yf = FIG.STRUCT_X0, FIG.STRUCT_Y
check("figure c_structure : X0 et X0 + Y sur x + 2y = 3, Y sur x + 2y = 0",
      X0f[0] + 2 * X0f[1] == 3 and (X0f[0] + Yf[0]) + 2 * (X0f[1] + Yf[1]) == 3 and Yf[0] + 2 * Yf[1] == 0)
piv = [ligne.find("p") for ligne in FIG.ECHELON]
check("figure c_echelonnee : pivots en colonnes 1, 3, 4 et ligne nulle", piv == [0, 2, 3, -1])
ech = M([[1 if ch == "p" else (2 if ch == "*" else 0) for ch in ligne] for ligne in FIG.ECHELON])
check("figure c_echelonnee : la matrice dessinée est échelonnée", ech.rref()[1] == (0, 2, 3))
for nom, Mx in FIG.EX1.items():
    check(f"figure e1 : matrice {nom} conforme à l’énoncé", eq(Mx, {"P": [[1, 0], [0, 0]], "S": [[0, 1], [1, 0]], "C": [[1, 1], [0, 1]], "N": [[0, 1], [0, 0]]}[nom]))
check("figure e1 : image du carré par C = (0,0),(1,0),(2,1),(1,1)",
      M(FIG.EX1["C"]) * M([1, 0]) == M([1, 0]) and M(FIG.EX1["C"]) * M([1, 1]) == M([2, 1]) and M(FIG.EX1["C"]) * M([0, 1]) == M([1, 1]))
AXf = FIG.mat_vec(FIG.EX4_A, FIG.EX4_X)
check("figure e4 : AX = (−2, 4) orthogonal à X", AXf == [-2, 4] and AXf[0] * FIG.EX4_X[0] + AXf[1] * FIG.EX4_X[1] == 0)
Ag5 = M(4, 4, lambda i, j: 1 if ((i + 1, j + 1) in FIG.EX5_ARETES or (j + 1, i + 1) in FIG.EX5_ARETES) else 0)
G5 = M([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 0]])
check("figure e5 : arêtes = matrice d’adjacence de l’énoncé", eq(Ag5, G5))
tri = [t for t in itertools.combinations(range(1, 5), 3) if all(G5[p - 1, q - 1] for p, q in itertools.combinations(t, 2))]
check("figure e5 : triangles {1,2,3} et {2,3,4}", tri == [(1, 2, 3), (2, 3, 4)])
check("figure e10 : P3 et son inverse", eq(M(FIG.PASCAL_3).inv(), FIG.PASCAL_3_INV))
check("figure e12 : orbite de e1 par Ω", FIG.orbite(FIG.OMEGA, [1, 0], 4) == [[1, 0], [0, 1], [-1, 0], [0, -1], [1, 0]])
check("figure e12 : orbite de e1 par X1", FIG.orbite(FIG.EX12_X1, [1, 0], 4) == [[1, 0], [1, 1], [-1, 0], [-1, -1], [1, 0]])
check("figure e12 : image du carré par A = M(1, 1)", FIG.mat_vec(FIG.EX12_A, [1, 0]) == [1, 1] and FIG.mat_vec(FIG.EX12_A, [0, 1]) == [-1, 1])

# ======================================================================= EXERCICES
# --- nouveau-1
P_, S_, C_, N_ = (M(FIG.EX1[k]) for k in "PSCN")
xx, yy = sp.symbols("x y")
Xs = M([xx, yy])
check("ex1 Q1 : PX, SX, CX, NX", eq(P_ * Xs, [xx, 0]) and eq(S_ * Xs, [yy, xx]) and eq(C_ * Xs, [xx + yy, yy]) and eq(N_ * Xs, [yy, 0]))
check("ex1 Q1 : Me1, Me2", eq(P_ * M([1, 0]), [1, 0]) and eq(P_ * M([0, 1]), [0, 0]) and eq(N_ * M([1, 0]), [0, 0]) and eq(N_ * M([0, 1]), [1, 0]))
check("ex1 Q2 : PS = N", eq(P_ * S_, N_))
check("ex1 Q2 : SP = (0 0 ; 1 0)", eq(S_ * P_, [[0, 0], [1, 0]]) and not eq(P_ * S_, S_ * P_))
check("ex1 Q2 : SP X = (0, x)", eq(S_ * P_ * Xs, [0, xx]))
check("ex1 Q3 : P² = P, S² = I, N² = 0", eq(P_ ** 2, P_) and eq(S_ ** 2, I2) and eq(N_ ** 2, sp.zeros(2)))
aa, bb_, cc, dd_ = sp.symbols("a b c d")
Rr = M([[aa, bb_], [cc, dd_]])
check("ex1 Q4 : PR = (a b ; 0 0)", eq(P_ * Rr, [[aa, bb_], [0, 0]]))
check("ex1 Q4 : RP = (0 0 ; c 0) pour R = (0 0 ; c d)", eq(M([[0, 0], [cc, dd_]]) * P_, [[0, 0], [cc, 0]]))
R0 = M([[0, 0], [1, 0]])
check("ex1 Q4 : R = SP : PR = 0, RP = R ≠ 0", eq(R0, S_ * P_) and eq(P_ * R0, sp.zeros(2)) and eq(R0 * P_, R0))
check("ex1 Q5 : S^(-1) = S, C^(-1) = (1 −1 ; 0 1)", eq(S_.inv(), S_) and eq(C_.inv(), [[1, -1], [0, 1]]) and eq(C_ * M([[1, -1], [0, 1]]), I2))
check("ex1 Q5 : P et N non inversibles (det 0)", P_.det() == 0 and N_.det() == 0 and C_.det() == 1)
# --- nouveau-2
A2e = M([[2, 0, -1], [0, 3, 0], [4, 0, 1]])
check("ex2 Q1a : décomposition", eq(2 * E(1, 1, 3) - E(1, 3, 3) + 3 * E(2, 2, 3) + 4 * E(3, 1, 3) + E(3, 3, 3), A2e))
check("ex2 Q1b : E21E13 = E23, E13E21 = 0", eq(E(2, 1, 3) * E(1, 3, 3), E(2, 3, 3)) and eq(E(1, 3, 3) * E(2, 1, 3), sp.zeros(3)))
check("ex2 Q1b : E32E23 = E33, E23E32 = E22", eq(E(3, 2, 3) * E(2, 3, 3), E(3, 3, 3)) and eq(E(2, 3, 3) * E(3, 2, 3), E(2, 2, 3)))
for n in range(2, 8):
    Nd = sum((E(i, i + 1, n) for i in range(1, n)), sp.zeros(n))
    Xn = M(sp.symbols(f"x1:{n + 1}"))
    check(f"ex2 Q2a : NX décale (n = {n})", eq(Nd * Xn, list(Xn[1:]) + [0]))
    for k in range(1, n):
        check(f"ex2 Q2b : N^{k} = Σ E_(i,i+k) (n = {n})", eq(Nd ** k, sum((E(i, i + k, n) for i in range(1, n - k + 1)), sp.zeros(n))))
    check(f"ex2 Q2c : N^(n−1) = E_1n ≠ 0, N^n = 0 (n = {n})", eq(Nd ** (n - 1), E(1, n, n)) and eq(Nd ** n, sp.zeros(n)))
    check(f"ex2 Q3 : N^T = Σ E_(i+1,i) (n = {n})", eq(Nd.T, sum((E(i + 1, i, n) for i in range(1, n)), sp.zeros(n))))
    check(f"ex2 Q3 : N N^T = I − E_nn, N^T N = I − E_11 (n = {n})", eq(Nd * Nd.T, sp.eye(n) - E(n, n, n)) and eq(Nd.T * Nd, sp.eye(n) - E(1, 1, n)))
check("ex2 Q2a : N pour n = 4", eq(sum((E(i, i + 1, 4) for i in range(1, 4)), sp.zeros(4)), [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]))
check("ex2 : E_ij^T = E_ji", all(eq(E(i, j, 3).T, E(j, i, 3)) for i in range(1, 4) for j in range(1, 4)))
# --- nouveau-3
A3 = M([[0, 2, 4], [1, 1, 1], [3, 1, 0]])
Q1, Q2, Q3, Q4 = Pe(1, 2, 3), T(3, 1, -3, 3), Dil(2, R(1, 2), 3), T(3, 2, 2, 3)
check("ex3 Q1 : matrices affichées", eq(Q1, [[0, 1, 0], [1, 0, 0], [0, 0, 1]]) and eq(Q2, [[1, 0, 0], [0, 1, 0], [-3, 0, 1]])
      and eq(Q3, sp.diag(1, R(1, 2), 1)) and eq(Q4, [[1, 0, 0], [0, 1, 0], [0, 2, 1]]))
check("ex3 Q1 : étapes de l’échelonnement", eq(Q1 * A3, [[1, 1, 1], [0, 2, 4], [3, 1, 0]]) and eq(Q2 * Q1 * A3, [[1, 1, 1], [0, 2, 4], [0, -2, -3]])
      and eq(Q3 * Q2 * Q1 * A3, [[1, 1, 1], [0, 1, 2], [0, -2, -3]]))
U3 = M([[1, 1, 1], [0, 1, 2], [0, 0, 1]])
Mx3 = Q4 * Q3 * Q2 * Q1
check("ex3 Q1 : U", eq(Mx3 * A3, U3))
check("ex3 Q2 : M", eq(Mx3, [[0, 1, 0], [R(1, 2), 0, 0], [1, -3, 1]]))
check("ex3 Q2 : 3e ligne de MA = (0,2,4) − 3(1,1,1) + (3,1,0) = (0,0,1)", eq(A3[0, :] - 3 * A3[1, :] + A3[2, :], [[0, 0, 1]]))
check("ex3 Q2 : Q1Q2Q3Q4 ≠ M", not eq(Q1 * Q2 * Q3 * Q4, Mx3))
check("ex3 Q3 : inverses des Q_k", eq(Q1.inv(), Q1) and eq(Q2.inv(), T(3, 1, 3, 3)) and eq(Q3.inv(), Dil(2, 2, 3)) and eq(Q4.inv(), T(3, 2, -2, 3)))
Minv3 = M([[0, 2, 0], [1, 0, 0], [3, -2, 1]])
check("ex3 Q3 : M^(-1)", eq(Mx3.inv(), Minv3) and eq(Q1.inv() * Q2.inv() * Q3.inv() * Q4.inv(), Minv3))
check("ex3 Q3 : contrôle ligne 3 de M × colonne 1 de M^(-1) = 0", (Mx3[2, :] * Minv3[:, 0])[0] == 0)
check("ex3 Q3 : A = M^(-1) U", eq(Minv3 * U3, A3))
check("ex3 Q4 : U^(-1)", eq(U3.inv(), [[1, -1, 1], [0, 1, -2], [0, 0, 1]]))
A3inv = M([[R(1, 2), -2, 1], [R(-3, 2), 6, -2], [1, -3, 1]])
check("ex3 Q4 : A^(-1) = U^(-1) M", eq(U3.inv() * Mx3, A3inv) and eq(A3.inv(), A3inv))
check("ex3 Q4 : contrôle 0×½ + 2×(−3/2) + 4×1 = 1", 0 * R(1, 2) + 2 * R(-3, 2) + 4 * 1 == 1)
check("ex3 Q5 : A T12(−1) = C2 ← C2 − C1", eq(A3 * T(1, 2, -1, 3), [[0, 2, 4], [1, 0, 1], [3, -2, 0]]))
check("ex3 Q5 : A P23 = C2 ↔ C3", eq(A3 * Pe(2, 3, 3), [[0, 4, 2], [1, 1, 1], [3, 0, 1]]))
# --- nouveau-4
A4 = M([[1, 0, 2], [0, 1, -1]])
check("ex4 Q1 : A A^T", eq(A4 * A4.T, [[5, -2], [-2, 2]]))
check("ex4 Q1 : A^T A", eq(A4.T * A4, [[1, 0, 2], [0, 1, -1], [2, -1, 5]]))
Gr = gen(3, 4, "h")
check("ex4 Q1 : AA^T, A^TA symétriques (générique)", eq((Gr * Gr.T).T, Gr * Gr.T) and eq((Gr.T * Gr).T, Gr.T * Gr))
S1, S2 = sp.diag(1, 2), M([[0, 1], [1, 0]])
check("ex4 Q2 : S1 S2 = (0 1 ; 2 0) non symétrique", eq(S1 * S2, [[0, 1], [2, 0]]) and not eq((S1 * S2).T, S1 * S2))
sa, sb, sc, sd, se, sf = sp.symbols("sa sb sc sd se sf")
Sg1, Sg2 = M([[sa, sb], [sb, sc]]), M([[sd, se], [se, sf]])
check("ex4 Q2 : (SS')^T = S'S", eq((Sg1 * Sg2).T, Sg2 * Sg1))
ag = M([[0, -sa, -sb], [sa, 0, -sc], [sb, sc, 0]])
Xr3 = M(sp.symbols("v1:4"))
check("ex4 Q3a : X^T A X = 0 (antisymétrique générique 3x3)", sp.expand((Xr3.T * ag * Xr3)[0]) == 0)
check("ex4 Q3c : A² symétrique", eq((ag ** 2).T, ag ** 2))
A4b = M(FIG.EX4_A)
check("ex4 Q3b : AX = (−2, 4), produit scalaire nul", eq(A4b * M(FIG.EX4_X), [-2, 4]) and 2 * (-2) + 1 * 4 == 0)
ccs = sp.Symbol("c")
Ac2 = M([[0, -ccs], [ccs, 0]])
check("ex4 Q3b : AX = (−cy, cx) et X^T A X = 0", eq(Ac2 * Xs, [-ccs * yy, ccs * xx]) and sp.expand((Xs.T * Ac2 * Xs)[0]) == 0)
check("ex4 Q3b : AX = rotation d’un quart de tour de X, longueur ×c", eq(Ac2, ccs * Rq))
Mq = M([[1, 4], [0, 3]])
Sq = (Mq + Mq.T) / 2
check("ex4 Q4 : X^T M X = x² + 4xy + 3y²", sp.expand((Xs.T * Mq * Xs)[0]) == xx ** 2 + 4 * xx * yy + 3 * yy ** 2)
check("ex4 Q4 : S = (1 2 ; 2 3) et X^T S X identique", eq(Sq, [[1, 2], [2, 3]]) and sp.expand((Xs.T * Sq * Xs)[0] - (Xs.T * Mq * Xs)[0]) == 0)
check("ex4 Q4 : SX = (x + 2y, 2x + 3y)", eq(Sq * Xs, [xx + 2 * yy, 2 * xx + 3 * yy]))
Gm = gen(3, 3, "k")
check("ex4 Q4 : X^T M X = X^T S X (générique)", sp.expand((Xr3.T * Gm * Xr3)[0] - (Xr3.T * ((Gm + Gm.T) / 2) * Xr3)[0]) == 0)
check("ex4 Q5 : S^(-1) = (−3 2 ; 2 −1)", eq(Sq.inv(), [[-3, 2], [2, -1]]) and Sq.det() == -1)
check("ex4 Q5 : A^(-1) = (0 ½ ; −½ 0)", eq(A4b.inv(), [[0, R(1, 2)], [R(-1, 2), 0]]) and A4b.det() == 4)
ok45 = True
for essai in range(30):
    Br_ = rand_mat(3, 3)
    Ss_ = Br_ + Br_.T
    if Ss_.det() != 0:
        ok45 &= eq(Ss_.inv().T, Ss_.inv())
    Aa_ = rand_mat(4, 4)
    Aa_ = Aa_ - Aa_.T
    if Aa_.det() != 0:
        ok45 &= eq(Aa_.inv().T, -Aa_.inv())
check("ex4 Q5 : inverse de symétrique / antisymétrique (30 essais)", ok45)
# --- nouveau-5
A5 = G5
check("ex5 Q1 : symétrique, diagonale nulle, degrés (2, 3, 3, 2)", eq(A5.T, A5) and all(A5[i, i] == 0 for i in range(4)) and [sum(A5[i, :]) for i in range(4)] == [2, 3, 3, 2])
check("ex5 Q2 : A²", eq(A5 ** 2, [[2, 1, 1, 2], [1, 3, 2, 1], [1, 2, 3, 1], [2, 1, 1, 2]]))
check("ex5 Q4 : A³", eq(A5 ** 3, [[2, 5, 5, 2], [5, 4, 5, 5], [5, 5, 4, 5], [2, 5, 5, 2]]))


def chemins(i, j, k):
    return [ch for ch in itertools.product(range(1, 5), repeat=k - 1)
            if all(A5[a - 1, b - 1] for a, b in zip((i,) + ch, ch + (j,)))]


ok5 = True
for k in range(1, 6):
    Ak = A5 ** k
    for i, j in itertools.product(range(1, 5), repeat=2):
        ok5 &= Ak[i - 1, j - 1] == len(chemins(i, j, k))
check("ex5 Q3 : [A^k]_ij = nombre de chemins (énumération, k ≤ 5)", ok5)
check("ex5 Q2 : chemins de longueur 2 de 1 à 4 : par 2 et par 3", chemins(1, 4, 2) == [(2,), (3,)])
check("ex5 Q4 : chemins 1-2-3-4 et 1-3-2-4", chemins(1, 4, 3) == [(2, 3), (3, 2)])
check("ex5 Q4 : 2×0 + 1×1 + 1×1 + 2×0 = 2", ((A5 ** 2)[0, :] * A5[:, 3])[0] == 2)
check("ex5 Q5 : diagonale de A³ = (2, 4, 4, 2), trace 12, 2 triangles", [(A5 ** 3)[i, i] for i in range(4)] == [2, 4, 4, 2] and (A5 ** 3).trace() == 12 and len(tri) == 2)
check("ex5 Q5 : [A³]_ii = 2 × triangles contenant i", all((A5 ** 3)[i - 1, i - 1] == 2 * sum(1 for t in tri if i in t) for i in range(1, 5)))
check("ex5 Q6 : [A⁴]_11 = 10 = 4 + 1 + 1 + 4", (A5 ** 4)[0, 0] == 10 == sum((A5 ** 2)[0, k] ** 2 for k in range(4)) and len(chemins(1, 1, 4)) == 10)
# --- nouveau-6
M6 = M([[1, 0, 0, -1, 1], [-1, 1, 0, 0, 0], [0, -1, 1, 0, -1], [0, 0, -1, 1, 0]])
ok6 = True
for r, (dep, arr) in FIG.EX6_RUES.items():
    col = M6[:, r - 1]
    ok6 &= col["ABCD".index(dep)] == 1 and col["ABCD".index(arr)] == -1 and sum(col) == 0
check("ex6 Q1 : matrice d’incidence conforme au réseau de la figure", ok6)
fA, fB, fC, fD = sp.symbols("f_A f_B f_C f_D")
F6 = M([fA, fB, fC, fD])
Ech6 = T(4, 3, 1, 4) * T(3, 2, 1, 4) * T(2, 1, 1, 4) * M6.row_join(F6)
check("ex6 Q2b : échelonnée affichée", eq(Ech6, M([[1, 0, 0, -1, 1, fA], [0, 1, 0, -1, 1, fA + fB], [0, 0, 1, -1, 0, fA + fB + fC], [0, 0, 0, 0, 0, fA + fB + fC + fD]])))
check("ex6 Q2a : colonnes de somme nulle", all(sum(M6[:, j]) == 0 for j in range(5)))
check("ex6 Q2 : compatible ⟺ somme nulle (rang)", M6.rank() == 3 and M6.row_join(M([1, 0, 0, 0])).rank() == 4 and M6.row_join(M([1, -1, 0, 0])).rank() == 3)
Fv = M([FIG.EX6_F[k] for k in "ABCD"])
check("ex6 Q3 : données 600, −200, −100, −300 de somme nulle", list(Fv) == [600, -200, -100, -300] and sum(Fv) == 0)
X06 = M([FIG.EX6_X0[r] for r in range(1, 6)])
Y16 = M([FIG.EX6_Y1[r] for r in range(1, 6)])
Y26 = M([FIG.EX6_Y2[r] for r in range(1, 6)])
check("ex6 Q3a : X0 solution", eq(M6 * X06, Fv) and list(X06) == [600, 400, 300, 0, 0])
check("ex6 Q3b : Y1, Y2 homogènes", eq(M6 * Y16, [0] * 4) and eq(M6 * Y26, [0] * 4))
x4s, x5s = sp.symbols("x4 x5")
sol6 = sp.solve(list(M6 * M(sp.symbols("x1:6")) - Fv), sp.symbols("x1 x2 x3"), dict=True)[0]
check("ex6 Q3a : x3 = 300 + x4, x2 = 400 + x4 − x5, x1 = 600 + x4 − x5",
      sp.expand(sol6[sp.Symbol("x3")] - (300 + x4s)) == 0 and sp.expand(sol6[sp.Symbol("x2")] - (400 + x4s - x5s)) == 0
      and sp.expand(sol6[sp.Symbol("x1")] - (600 + x4s - x5s)) == 0)
check("ex6 Q3b : C1 + C2 + C3 + C4 = 0 et −C1 − C2 + C5 = 0", eq(M6[:, 0] + M6[:, 1] + M6[:, 2] + M6[:, 3], [0] * 4) and eq(-M6[:, 0] - M6[:, 1] + M6[:, 4], [0] * 4))
# positivité : grille
mini, x5max = None, None
for v4 in range(0, 401, 5):
    for v5 in range(0, 1001, 5):
        Xv = X06 + v4 * Y16 + v5 * Y26
        if all(t >= 0 for t in Xv):
            mini = Xv[2] if mini is None else min(mini, Xv[2])
            if v4 == 0:
                x5max = v5 if x5max is None else max(x5max, v5)
check("ex6 Q4a : débit minimal sur C → D = 300", mini == 300)
check("ex6 Q4b : x4 = 0 ⇒ 0 ≤ x5 ≤ 400", x5max == 400)
check("ex6 : la seule rue qui arrive en D est C → D", [r for r, (dep, arr) in FIG.EX6_RUES.items() if arr == "D"] == [3])
# --- nouveau-7
for n in range(2, 7):
    J = sp.ones(n, n)
    U = sp.ones(n, 1)
    check(f"ex7 Q1 : J² = nJ, J^k = n^(k−1) J (n = {n})", eq(J ** 2, n * J) and all(eq(J ** k, n ** (k - 1) * J) for k in range(1, 7)))
    Xn = M(sp.symbols(f"x1:{n + 1}"))
    check(f"ex7 Q1 : JX = sU (n = {n})", eq(J * Xn, sum(Xn) * U))
    for (av, bv) in ((2, 3), (-1, 1), (R(1, 2), -R(1, 3)), (3, -1)):
        Mm = av * sp.eye(n) + bv * J
        for k in range(0, 7):
            check(f"ex7 Q2 : M^k (n = {n}, a = {av}, b = {bv}, k = {k})",
                  eq(Mm ** k, av ** k * sp.eye(n) + (sp.Rational(av + n * bv) ** k - sp.Rational(av) ** k) / n * J))
        if av != 0 and av + n * bv != 0:
            Minv = (sp.eye(n) - sp.Rational(bv) / (av + n * bv) * J) / av
            check(f"ex7 Q3a : M^(-1) (n = {n}, a = {av}, b = {bv})", eq(Mm * Minv, sp.eye(n)) and eq(Mm.inv(), Minv))
            check(f"ex7 Q3c : formule pour k = −1 (n = {n}, a = {av}, b = {bv})",
                  eq(Mm.inv(), sp.Rational(1) / av * sp.eye(n) + (sp.Rational(1) / (av + n * bv) - sp.Rational(1) / av) / n * J))
av_, bv_ = sp.symbols("a b")
n_ = sp.Symbol("n", positive=True)
sig, ss = sp.symbols("sigma s")
check("ex7 Q3a : en sommant, (a + nb)s = σ", sp.expand(n_ * (av_ * ss / n_ + bv_ * ss) - (av_ + n_ * bv_) * ss) == 0)
check("ex7 Q3a : réciproque (somme des x_i)", sp.simplify((1 / av_) * (sig - n_ * bv_ * sig / (av_ + n_ * bv_)) - sig / (av_ + n_ * bv_)) == 0)
check("ex7 Q3c : (1/(a+nb) − 1/a)/n = −b/(a(a+nb))", sp.simplify((1 / (av_ + n_ * bv_) - 1 / av_) / n_ + bv_ / (av_ * (av_ + n_ * bv_))) == 0)
check("ex7 remarque : coefficient de J nul", sp.simplify(-bv_ / (av_ * (av_ + n_ * bv_)) * (av_ + n_ * bv_) + bv_ / av_) == 0)
for n in range(2, 6):
    J = sp.ones(n, n)
    check(f"ex7 Q3b : a = 0 ou a + nb = 0 ⇒ non inversible (n = {n})", (3 * J).det() == 0 and (-n * sp.eye(n) + J).det() == 0)
J4 = sp.ones(4, 4)
B7 = M([15, 16, 17, 18])
check("ex7 Q4 : (J − I)^(-1) = J/3 − I", eq((J4 - I4).inv(), J4 / 3 - I4))
check("ex7 Q4 : X = 22U − B = (7, 6, 5, 4)", eq((J4 - I4).inv() * B7, [7, 6, 5, 4]) and sum(B7) == 66)
check("ex7 Q4 : les quatre sommes", [6 + 5 + 4, 7 + 5 + 4, 7 + 6 + 4, 7 + 6 + 5] == [15, 16, 17, 18])
# --- nouveau-8
tt8 = sp.Symbol("t")
Mt = M([[0, 1, 2], [1, 1, 0], [1, 2, tt8]])
M1 = Mt.subs(tt8, 1)
M1inv = M([[1, 3, -2], [-1, -2, 2], [1, 1, -1]])
check("ex8 Q1 : M1^(-1)", eq(M1.inv(), M1inv) and eq(M1 * M1inv, I3))
Tb = M1.row_join(I3)
Tb = Pe(1, 2, 3) * Tb
Tb = T(3, 1, -1, 3) * Tb
check("ex8 Q1 : tableau après L1 ↔ L2, L3 − L1", eq(Tb, [[1, 1, 0, 0, 1, 0], [0, 1, 2, 1, 0, 0], [0, 1, 1, 0, -1, 1]]))
Tb = Dil(3, -1, 3) * T(3, 2, -1, 3) * Tb
check("ex8 Q1 : tableau après L3 − L2, −L3", eq(Tb, [[1, 1, 0, 0, 1, 0], [0, 1, 2, 1, 0, 0], [0, 0, 1, 1, 1, -1]]))
Tb = T(1, 2, -1, 3) * T(2, 3, -2, 3) * Tb
check("ex8 Q1 : tableau final", eq(Tb, I3.row_join(M1inv)))
check("ex8 Q1 : contrôles 0 − 1 + 2 = 1 et 3 − 4 + 1 = 0", (M1[0, :] * M1inv[:, 0])[0] == 1 and (M1[2, :] * M1inv[:, 1])[0] == 0)
check("ex8 Q2 : X1 = (1, 2, 1), X2 = (−2, 1, 0)", eq(M1inv * M([4, 3, 6]), [1, 2, 1]) and eq(M1inv * M([1, -1, 0]), [-2, 1, 0]))
check("ex8 Q2 : contrôle M1 X1 = B1", eq(M1 * M([1, 2, 1]), [4, 3, 6]))
check("ex8 Q3 : (M1^T)^(-1)", eq(M1.T.inv(), [[1, -1, 1], [3, -2, 1], [-2, 2, -1]]))
check("ex8 Q3 : (M1²)^(-1)", eq((M1 ** 2).inv(), [[-4, -5, 6], [3, 3, -4], [-1, 0, 1]]) and 1 - 3 - 2 == -4)
Ech8 = T(3, 2, -1, 3) * T(3, 1, -1, 3) * Pe(1, 2, 3) * Mt
check("ex8 Q4 : échelonnée (1 1 0 ; 0 1 2 ; 0 0 t − 2)", eq(Ech8, [[1, 1, 0], [0, 1, 2], [0, 0, tt8 - 2]]))
check("ex8 Q4 : inversible ⟺ t ≠ 2", sp.factor(Mt.det()) in (2 - tt8, -(tt8 - 2)) and sp.solve(Mt.det(), tt8) == [2])
M2 = Mt.subs(tt8, 2)
check("ex8 Q5a : noyau engendré par (2, −2, 1)", len(M2.nullspace()) == 1 and eq(M2 * M([2, -2, 1]), [0, 0, 0]))
check("ex8 Q5a : 2C1 − 2C2 + C3 = 0", eq(2 * M2[:, 0] - 2 * M2[:, 1] + M2[:, 2], [0, 0, 0]))
yv = M(sp.symbols("y1:4"))
Eop = T(3, 2, -1, 3) * T(3, 1, -1, 3) * Pe(1, 2, 3)
check("ex8 Q5b : dernière ligne 0 = y3 − y1 − y2", sp.expand((Eop * yv)[2] - (yv[2] - yv[0] - yv[1])) == 0 and eq((Eop * M2)[2, :], [[0, 0, 0]]))
check("ex8 Q5b : L3 = L1 + L2", eq(M2[2, :], M2[0, :] + M2[1, :]))
check("ex8 Q5b : compatible ⟺ y3 = y1 + y2 (rangs)", M2.row_join(M([1, 0, 1])).rank() == 2 and M2.row_join(M([1, 0, 0])).rank() == 3)
check("ex8 Q5c : solutions (−1, 1, 0) + x3(2, −2, 1)", eq(M2 * (M([-1, 1, 0]) + tt8 * M([2, -2, 1])), [1, 0, 1]))
# --- nouveau-9
lams = sp.symbols("l1:5")
for n in (2, 3, 4):
    Dn = sp.diag(*lams[:n])
    Gn = gen(n, n, "m")
    check(f"ex9 Q1a : [DM − MD]_ij = (λi − λj) m_ij (n = {n})", eq(Dn * Gn - Gn * Dn, M(n, n, lambda i, j: (lams[i] - lams[j]) * Gn[i, j])))
    check(f"ex9 Q1a : [DM]_ij = λi m_ij, [MD]_ij = m_ij λj (n = {n})", eq(Dn * Gn, M(n, n, lambda i, j: lams[i] * Gn[i, j])) and eq(Gn * Dn, M(n, n, lambda i, j: lams[j] * Gn[i, j])))
D3 = sp.diag(1, 2, 3)
G3 = gen(3, 3, "m")
solc = sp.solve(list(D3 * G3 - G3 * D3), list(G3), dict=True)[0]
check("ex9 Q1b : commutant de diag(1,2,3) = diagonales", all(solc.get(G3[i, j], None) == 0 for i in range(3) for j in range(3) if i != j))
D113 = sp.diag(1, 1, 2)
solc2 = sp.solve(list(D113 * G3 - G3 * D113), list(G3), dict=True)[0]
check("ex9 Q1c : commutant de diag(1,1,2)", all(solc2.get(G3[i, j], None) == 0 for (i, j) in ((0, 2), (1, 2), (2, 0), (2, 1)))
      and all(G3[i, j] not in solc2 for (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 2))))
for n in (2, 3, 4):
    Gz = gen(n, n, "z")
    eqs = []
    for i, j in itertools.product(range(1, n + 1), repeat=2):
        eqs += list(Gz * E(i, j, n) - E(i, j, n) * Gz)
    solz = sp.solve(eqs, list(Gz), dict=True)[0]
    Zs = Gz.subs(solz)
    check(f"ex9 Q2 : centre = matrices scalaires (n = {n})", eq(Zs, Zs[0, 0] * sp.eye(n)))
    zz = sp.symbols("z1:5")[:n]
    Zd = sp.diag(*zz)
    check(f"ex9 Q2b : Z E_1j = z1 E_1j, E_1j Z = zj E_1j (n = {n})", all(eq(Zd * E(1, j, n), zz[0] * E(1, j, n)) and eq(E(1, j, n) * Zd, zz[j - 1] * E(1, j, n)) for j in range(2, n + 1)))
check("ex9 Q3 : E_ij = T_ij(1) − I, E_ii = D_i(2) − I", all(eq(E(i, j, 3), T(i, j, 1, 3) - I3) for i, j in itertools.permutations(range(1, 4), 2)) and all(eq(E(i, i, 3), Dil(i, 2, 3) - I3) for i in range(1, 4)))
check("ex9 Q3 : T_ij(1), D_i(2) inversibles", T(1, 2, 1, 3).det() != 0 and Dil(2, 2, 3).det() != 0)
Ag4, Bg4 = gen(3, 3, "a"), gen(3, 3, "b")
check("ex9 Q4a : tr(AB) = tr(BA)", sp.expand((Ag4 * Bg4).trace() - (Bg4 * Ag4).trace()) == 0)
check("ex9 Q4a : linéarité de la trace", sp.expand((lam * Ag4 + mu * Bg4).trace() - lam * Ag4.trace() - mu * Bg4.trace()) == 0)
check("ex9 Q4b : tr(I_n) = n ≠ 0", all(sp.eye(n).trace() == n for n in range(1, 6)))
check("ex9 Q4c : E12E21 − E21E12 = E11 − E22", eq(E(1, 2, 3) * E(2, 1, 3) - E(2, 1, 3) * E(1, 2, 3), E(1, 1, 3) - E(2, 2, 3)))
# --- nouveau-10
for n in range(1, 8):
    Pn = M(n + 1, n + 1, lambda i, j: sp.binomial(j, i))
    Qn = M(n + 1, n + 1, lambda i, j: (-1) ** (j - i) * sp.binomial(j, i) if i <= j else 0)
    check(f"ex10 Q1 : P_{n} triangulaire supérieure, diagonale de 1", all(Pn[i, j] == 0 for i in range(n + 1) for j in range(n + 1) if i > j) and all(Pn[i, i] == 1 for i in range(n + 1)))
    check(f"ex10 Q3 : P_{n} Q_{n} = I et Q_{n} = P_{n}^(-1)", eq(Pn * Qn, sp.eye(n + 1)) and eq(Pn.inv(), Qn))
    av = M([sp.Symbol(f"a{i}") for i in range(n + 1)])
    bv = Pn.T * av
    check(f"ex10 Q4a : b_j = Σ C(j,i) a_i ⟺ B = P^T A (n = {n})", all(sp.expand(bv[j] - sum(sp.binomial(j, i) * av[i] for i in range(j + 1))) == 0 for j in range(n + 1)))
    check(f"ex10 Q4b : A = Q^T B (n = {n})", eq(Qn.T * bv, av))
    b3 = M([3 ** j for j in range(n + 1)])
    check(f"ex10 Q4c : a_j = 2^j (n = {n})", eq(Qn.T * b3, [2 ** j for j in range(n + 1)]))
check("ex10 Q1 : P3", eq(M(4, 4, lambda i, j: sp.binomial(j, i)), FIG.PASCAL_3))
check("ex10 Q2 : P3^(-1)", eq(M(FIG.PASCAL_3).inv(), FIG.PASCAL_3_INV))
ys = sp.symbols("y0:4")
xs3 = ys[3]
xs2 = ys[2] - 3 * ys[3]
xs1 = ys[1] - 2 * xs2 - 3 * xs3
xs0 = ys[0] - xs1 - xs2 - xs3
check("ex10 Q2 : remontée", sp.expand(xs1 - (ys[1] - 2 * ys[2] + 3 * ys[3])) == 0 and sp.expand(xs0 - (ys[0] - ys[1] + ys[2] - ys[3])) == 0)
check("ex10 Q2 : (P3 X = Y) résolu", eq(M(FIG.PASCAL_3) * M([xs0, xs1, xs2, xs3]), ys))
ok10 = True
for j in range(0, 12):
    for k in range(0, j + 1):
        for i in range(0, k + 1):
            ok10 &= sp.binomial(j, k) * sp.binomial(k, i) == sp.binomial(j, i) * sp.binomial(j - i, k - i)
check("ex10 Q3a : C(j,k)C(k,i) = C(j,i)C(j−i,k−i) (j ≤ 11, exhaustif)", ok10)
jj, ii, kk = sp.symbols("j i k", integer=True, nonnegative=True)
check("ex10 Q3a : identité avec les factorielles", sp.simplify(sp.factorial(jj) / (sp.factorial(kk) * sp.factorial(jj - kk)) * sp.factorial(kk) / (sp.factorial(ii) * sp.factorial(kk - ii))
                                                         - sp.factorial(jj) / (sp.factorial(ii) * sp.factorial(jj - ii)) * sp.factorial(jj - ii) / (sp.factorial(kk - ii) * sp.factorial(jj - kk))) == 0)
check("ex10 Q3b : Σ C(m,l)(−1)^(m−l) = δ_m0", all(sum(sp.binomial(m, l) * (-1) ** (m - l) for l in range(m + 1)) == (1 if m == 0 else 0) for m in range(0, 15)))
check("ex10 Q4c : Σ C(j,i) 2^i = 3^j", all(sum(sp.binomial(j, i) * 2 ** i for i in range(j + 1)) == 3 ** j for j in range(15)))
# --- nouveau-11
S11 = M(FIG.MARKOV_S)
U3c = sp.ones(3, 1)
check("ex11 : S conforme au graphe (lignes 1/2 1/2 0 ; 1/4 1/2 1/4 ; 0 1/2 1/2)", eq(S11, [[R(1, 2), R(1, 2), 0], [R(1, 4), R(1, 2), R(1, 4)], [0, R(1, 2), R(1, 2)]]))
check("ex11 Q4 : S stochastique (SU = U)", eq(S11 * U3c, U3c) and all(v >= 0 for v in S11))
Gs = gen(3, 3, "s")
check("ex11 Q1 : [SU]_i = somme de la ligne i", all(sp.expand((Gs * U3c)[i] - sum(Gs[i, :])) == 0 for i in range(3)))
ok11 = True
for essai in range(30):
    def stoch():
        Mr = M(3, 3, lambda i, j: random.randint(0, 5))
        Mr = Mr + sp.ones(3, 3) * 0
        return M(3, 3, lambda i, j: R(Mr[i, j] + 1, sum(Mr[i, :]) + 3))
    Sa, Sb = stoch(), stoch()
    Pr = Sa * Sb
    ok11 &= eq(Pr * U3c, U3c) and all(v >= 0 for v in Pr) and eq(Sa ** 4 * U3c, U3c)
check("ex11 Q2 : produits et puissances de matrices stochastiques (30 essais)", ok11)
Sc = M([[1, 0], [R(1, 2), R(1, 2)]])
check("ex11 Q3 : contre-exemple S^(-1) = (1 0 ; −1 2)", eq(Sc.inv(), [[1, 0], [-1, 2]]) and eq(Sc.inv() * sp.ones(2, 1), sp.ones(2, 1)) and Sc.det() == R(1, 2))
p_, q_, r_ = sp.symbols("p q r")
L = M([[p_, q_, r_]])
check("ex11 Q4 : probabilités totales", eq(L * S11, [[p_ / 2 + q_ / 4, p_ / 2 + q_ / 2 + r_ / 2, q_ / 4 + r_ / 2]]))
P11 = M([[1, 1, 1], [1, 0, -1], [1, -1, 1]])
Q11 = M([[1, 2, 1], [2, 0, -2], [1, -2, 1]])
check("ex11 Q5 : PQ = 4 I3", eq(P11 * Q11, 4 * I3))
check("ex11 Q5 : P^(-1) = Q/4", eq(P11.inv(), Q11 / 4))
D11 = sp.diag(1, R(1, 2), 0)
check("ex11 Q6 : SV1 = V1, SV2 = V2/2, SV3 = 0", eq(S11 * P11[:, 0], P11[:, 0]) and eq(S11 * P11[:, 1], P11[:, 1] / 2) and eq(S11 * P11[:, 2], [0, 0, 0]))
check("ex11 Q6 : SP = (1 ½ 0 ; 1 0 0 ; 1 −½ 0) = PD", eq(S11 * P11, [[1, R(1, 2), 0], [1, 0, 0], [1, R(-1, 2), 0]]) and eq(S11 * P11, P11 * D11))
check("ex11 Q6 : S = P D P^(-1)", eq(P11 * D11 * P11.inv(), S11))
W11 = R(1, 4) * M([[1, 2, 1]] * 3)
K11 = M([[1, 0, -1], [0, 0, 0], [-1, 0, 1]])
for k in range(1, 16):
    check(f"ex11 Q7 : S^{k} = W + K/2^(k+1)", eq(S11 ** k, W11 + R(1, 2 ** (k + 1)) * K11))
    check(f"ex11 Q7 : S^{k} = P D^{k} P^(-1)", eq(S11 ** k, P11 * D11 ** k * P11.inv()))
tsym = sp.Symbol("t")
check("ex11 Q7 : P D^k = (1 t 0 ; 1 0 0 ; 1 −t 0)", eq(P11 * sp.diag(1, tsym, 0), [[1, tsym, 0], [1, 0, 0], [1, -tsym, 0]]))
check("ex11 Q7 : (P D^k) Q / 4 affiché", eq(P11 * sp.diag(1, tsym, 0) * Q11 / 4, R(1, 4) * M([[1 + 2 * tsym, 2, 1 - 2 * tsym], [1, 2, 1], [1 - 2 * tsym, 2, 1 + 2 * tsym]])))
check("ex11 Q7 : faux pour k = 0 (coefficient 3/4)", not eq(W11 + R(1, 2) * K11, I3) and (W11 + R(1, 2) * K11)[0, 0] == R(3, 4))
check("ex11 Q7 : k = 1 redonne S", eq(W11 + R(1, 4) * K11, S11))
for k in range(1, 12):
    Lk = markov_L = FIG.markov_L(k)
    check(f"ex11 Q8 : p_k, q_k, r_k (k = {k})", [Fr(v) for v in Lk] == [Fr(1, 4) + Fr(1, 2 ** (k + 1)), Fr(1, 2), Fr(1, 4) - Fr(1, 2 ** (k + 1))])
check("ex11 Q8 : L1 = (½, ½, 0), L2 = (3/8, ½, 1/8)", FIG.markov_L(1) == [Fr(1, 2), Fr(1, 2), 0] and FIG.markov_L(2) == [Fr(3, 8), Fr(1, 2), Fr(1, 8)])
check("ex11 Q8 : L0 = (1, 0, 0)", FIG.markov_L(0) == [1, 0, 0])
a11, b11, c11 = sp.symbols("a b c")
L0 = M([[a11, b11, c11]])
Lam = M([[R(1, 4), R(1, 2), R(1, 4)]])
check("ex11 Q9 : L0 W = Λ si a + b + c = 1", eq((L0 * W11).subs(c11, 1 - a11 - b11), Lam))
check("ex11 Q9 : L0 K = (a − c, 0, c − a)", eq(L0 * K11, [[a11 - c11, 0, c11 - a11]]))
check("ex11 Q9 : Λ S = Λ", eq(Lam * S11, Lam))
check("ex11 Q9 : Λ S, détail 1/8 + 1/8 et 1/8 + 1/4 + 1/8", R(1, 8) + R(1, 8) == R(1, 4) and R(1, 8) + R(1, 4) + R(1, 8) == R(1, 2))
# --- nouveau-12
a1, b1, c1, d1 = sp.symbols("a b c d", real=True)


def Mab(p, q):
    return M([[p, -q], [q, p]])


check("ex12 Q1 : somme", eq(Mab(a1, b1) + Mab(c1, d1), Mab(a1 + c1, b1 + d1)))
check("ex12 Q1 : produit (forme développée)", eq(Mab(a1, b1) * Mab(c1, d1), [[a1 * c1 - b1 * d1, -a1 * d1 - b1 * c1], [b1 * c1 + a1 * d1, -b1 * d1 + a1 * c1]]))
check("ex12 Q1 : produit = M(ac − bd, ad + bc), commutatif", eq(Mab(a1, b1) * Mab(c1, d1), Mab(a1 * c1 - b1 * d1, a1 * d1 + b1 * c1)) and eq(Mab(a1, b1) * Mab(c1, d1), Mab(c1, d1) * Mab(a1, b1)))
Om = M(FIG.OMEGA)
check("ex12 Q1 : Ω = M(0, 1), Ω² = −I", eq(Om, Mab(0, 1)) and eq(Om ** 2, -I2))
check("ex12 Q2 : (a + ib)(c + id) = (ac − bd) + i(ad + bc)", sp.expand((a1 + sp.I * b1) * (c1 + sp.I * d1) - ((a1 * c1 - b1 * d1) + sp.I * (a1 * d1 + b1 * c1))) == 0)
check("ex12 Q2 : φ(z̄) = φ(z)^T", eq(Mab(a1, -b1), Mab(a1, b1).T))
check("ex12 Q3 : M M^T = (a² + b²) I", eq(Mab(a1, b1) * Mab(a1, b1).T, (a1 ** 2 + b1 ** 2) * I2))
check("ex12 Q3 : inverse M(a, −b)/(a² + b²)", eq(Mab(a1, b1) * Mab(a1, -b1) / (a1 ** 2 + b1 ** 2), I2))
al, be, th = sp.symbols("alpha beta theta", real=True)


def Rot(t):
    return Mab(sp.cos(t), sp.sin(t))


check("ex12 Q4 : R(α)R(β) = R(α + β)", eq(sp.simplify(Rot(al) * Rot(be) - Rot(al + be)).applyfunc(sp.expand_trig).applyfunc(sp.simplify), sp.zeros(2)))
check("ex12 Q4 : R(θ)^T = R(−θ) = R(θ)^(-1)", eq(Rot(th).T, Rot(-th)) and eq(sp.simplify(Rot(th) * Rot(-th)), I2))
check("ex12 Q4 : R(θ)^k = R(kθ), k = −4..6", all(eq(sp.simplify(Rot(th) ** k - Rot(k * th)).applyfunc(lambda e: sp.simplify(sp.expand_trig(e))), sp.zeros(2)) for k in range(-4, 7)))
A12 = M(FIG.EX12_A)
check("ex12 Q6 : A = √2 R(π/4)", eq(A12, sp.sqrt(2) * Rot(sp.pi / 4)))
check("ex12 Q6 : A² = 2Ω, A⁴ = −4I, A⁸ = 16I", eq(A12 ** 2, 2 * Om) and eq(A12 ** 4, -4 * I2) and eq(A12 ** 8, 16 * I2))
check("ex12 Q6 : 2026 = 8 × 253 + 2", 2026 == 8 * 253 + 2)
check("ex12 Q6 : A^2026 = 2^1013 Ω (puissance exacte)", eq(A12 ** 2026, 2 ** 1013 * Om))
check("ex12 Q6 : (1 + i)^2026 = 2^1013 i", sp.expand((1 + sp.I) ** 2026) == 2 ** 1013 * sp.I)
check("ex12 Q6 : A^k = √2^k R(kπ/4), k ≤ 16", all(eq(A12 ** k, sp.sqrt(2) ** k * Rot(k * sp.pi / 4)) for k in range(0, 17)))
check("ex12 Q7 : z² = −1 ⟺ z = ±i", set(sp.solve(sp.Symbol("z") ** 2 + 1)) == {sp.I, -sp.I})
check("ex12 Q7 : solutions dans C : ±Ω", sp.solve(list(Mab(a1, b1) ** 2 + I2), [a1, b1], dict=True) in ([{a1: 0, b1: -1}, {a1: 0, b1: 1}], [{a1: 0, b1: 1}, {a1: 0, b1: -1}]))
Xg = M([[a1, b1], [c1, d1]])
check("ex12 Q8 : X² développé", eq(Xg ** 2, [[a1 ** 2 + b1 * c1, b1 * (a1 + d1)], [c1 * (a1 + d1), b1 * c1 + d1 ** 2]]))
sols12 = sp.solve(list(Xg ** 2 + I2), [a1, b1, c1, d1], dict=True)
check("ex12 Q8 : toute solution vérifie d = −a et a² + bc = −1",
      len(sols12) > 0 and all(sp.simplify((a1 + d1).subs(s)) == 0 and sp.simplify((a1 ** 2 + b1 * c1 + 1).subs(s)) == 0 for s in sols12))
check("ex12 Q8 : réciproque (d = −a, bc = −1 − a²)", eq((M([[a1, b1], [c1, -a1]]) ** 2).subs(b1 * c1, -1 - a1 ** 2), -I2))
ok12 = True
for av in range(-3, 4):
    for bv in (-3, -2, -1, 1, 2, 3):
        cv = -R(1 + av ** 2, bv)
        ok12 &= eq(M([[av, bv], [cv, -av]]) ** 2, -I2)
check("ex12 Q8 : famille (a, b ; −(1 + a²)/b, −a) solutions (42 cas)", ok12)
X1 = M(FIG.EX12_X1)
check("ex12 Q8 : X1² = −I, X1 ∉ C", eq(X1 ** 2, -I2) and X1[0, 0] != X1[1, 1])
check("ex12 Q8 : a + d ≠ 0 et b = c = 0 impossible (a² = −1 sans solution réelle)", sp.solve(a1 ** 2 + 1, a1) == [])
e1 = M([1, 0])
check("ex12 Q9 : orbite de e1 par X1", eq(X1 * e1, [1, 1]) and eq(X1 ** 2 * e1, [-1, 0]) and eq(X1 ** 3 * e1, [-1, -1]) and eq(X1 ** 4 * e1, e1))
check("ex12 Q9 : orbite de e1 par Ω", eq(Om * e1, [0, 1]) and eq(Om ** 2 * e1, [-1, 0]) and eq(Om ** 3 * e1, [0, -1]) and eq(Om ** 4, I2))
check("ex12 Q9 : X1 et Ω ne commutent pas, (X1 − Ω)(X1 + Ω) ≠ X1² + I", not eq(X1 * Om, Om * X1) and not eq((X1 - Om) * (X1 + Om), X1 ** 2 + I2))
check("ex12 Q9 : X1⁴ = I", eq(X1 ** 4, I2))

# ======================================================================= FORME DU TEXTE
txt_ex = (ICI / "exercices.txt").read_text(encoding="utf-8")
txt_c = (ICI / "cours_467.txt").read_text(encoding="utf-8")
txt_f = (ICI / "fiche_405.txt").read_text(encoding="utf-8")
blocs = [b for b in re.split(r"^===[ \t]*$", txt_ex, flags=re.M) if b.strip()]
check("forme : 12 exercices", len(blocs) == 12)
ids = [re.search(r"^Id:\s*(\S+)", b, re.M).group(1) for b in blocs]
check("forme : Id 5682 à 5693 (Id définitifs après import)", ids == [str(k) for k in range(5682, 5694)])
diffs = [re.search(r"^Difficulté:\s*(\S+)", b, re.M).group(1) for b in blocs]
check("forme : difficultés 4 easy, 4 medium, 4 hard", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
types = [b.strip().splitlines()[0].replace("===", "").strip().split(" - ")[0] for b in blocs]
check("forme : progression des types", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2)
titres = [b.strip().splitlines()[0] for b in blocs]
check("forme : titres uniques", len(set(titres)) == 12)
check("forme : aucun symbole mathématique dans les titres", not any(re.search(r"[\$\\−⊤∈]", t) for t in titres))
for b, i in zip(blocs, ids):
    etapes = b[b.find("Étapes:"):b.find("Solution:")]
    questions = re.split(r"^## Question", etapes, flags=re.M)[1:]
    check(f"forme {i} : chaque question a méthode et résultat", all("::: methode" in q and "::: resultat" in q for q in questions) and len(questions) >= 3)
    check(f"forme {i} : au moins un « attention », « retenir » ou « remarque »", any(t in etapes for t in ("::: attention", "::: retenir", "::: remarque")))
    check(f"forme {i} : rubriques présentes", all(r in b for r in ("Énoncé:", "Étapes:", "Solution:")))
    enonce = b[b.find("Énoncé:"):b.find("Étapes:")]
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    check(f"forme {i} : autant de questions dans l’énoncé que de « ## Question »", nq == len(questions))
    ouv = len(re.findall(r"^::: [a-z]", b, re.M))
    ferm = len(re.findall(r"^:::\s*$", b, re.M))
    check(f"forme {i} : encadrés équilibrés", ouv == ferm)
interdits = ["on voit facilement", "évident", "clairement", "trivial"]
for nom, t in (("cours", txt_c), ("fiche", txt_f), ("exercices", txt_ex)):
    check(f"forme {nom} : aucune formule paresseuse", not any(m in t.lower() for m in interdits))
    formules = re.findall(r"\$\$?(.+?)\$\$?", t, re.S)
    nus = [f for f in formules if re.search(r"(?<!\\)[<>]", f)]
    check(f"forme {nom} : aucun < ou > nu dans une formule", not nus)
    if nus:
        print("   ", nus[:3])
    check(f"forme {nom} : dollars appariés", t.count("$") % 2 == 0)
    # \begin{aligned}[…] ou \begin{cases}[…] : le crochet serait lu comme option de placement par MathJax
    check(f"forme {nom} : aucun environnement aligned/cases qui commence par un crochet",
          not re.search(r"\\begin\{(aligned|cases)\}\s*\[", t))
check("forme : titre du cours et de la fiche = intitulé officiel",
      txt_c.startswith("Titre: Calcul matriciel et systèmes linéaires") and txt_f.startswith("Titre: Calcul matriciel et systèmes linéaires"))
for nom, t in (("cours", txt_c), ("fiche", txt_f)):
    ouv = len(re.findall(r"^::: [a-z]", t, re.M))
    ferm = len(re.findall(r"^:::\s*$", t, re.M))
    check(f"forme {nom} : encadrés équilibrés", ouv == ferm)
check("forme cours : notations officielles", all(s in txt_c for s in (r"\mathcal{M}_{n,p}(\mathbb{K})", r"\delta_{i,j}", r"A^\top", r"\mathcal{S}_n(\mathbb{K})", r"\mathcal{A}_n(\mathbb{K})", r"\mathrm{GL}_n(\mathbb{K})", "I_n")))

# ======================================================================= bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
