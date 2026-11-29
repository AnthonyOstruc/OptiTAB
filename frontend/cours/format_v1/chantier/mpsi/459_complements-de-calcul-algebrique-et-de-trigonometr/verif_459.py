# -*- coding: utf-8 -*-
"""Vérifications de la notion 459 « Compléments de calcul algébrique et de trigonométrie » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Calculs symboliques avec sympy (sommes, identités,
systèmes, inéquations, valeurs trigonométriques, limites, dérivées) ; formules
dépendant d'un entier n vérifiées symboliquement ET pour de nombreuses valeurs
de n ; inégalités vérifiées sur des grilles fines de réels (fractions exactes
quand c'est possible).

Exécution : python verif_459.py   (code de sortie 0 si tout est juste)
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr
from math import comb, factorial, floor

import sympy as sp

import time

OK, KO = [], []
random.seed(459)
_T = [time.time()]


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)
    dt = time.time() - _T[0]
    if "--profil" in sys.argv and dt > 1:
        print(f"  ({dt:.1f} s) {nom}")
    _T[0] = time.time()


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


def trig0(expr):
    """Identité trigonométrique : nulle symboliquement (ou numériquement sur 200 points)."""
    e = sp.simplify(sp.expand_trig(expr))
    if e == 0:
        return True
    f = sp.lambdify(sorted(expr.free_symbols, key=str), expr, "math")
    nb = len(expr.free_symbols)
    for _ in range(200):
        vals = [random.uniform(-6, 6) for _ in range(nb)]
        try:
            if abs(f(*vals)) > 1e-9:
                return False
        except (ZeroDivisionError, ValueError):
            continue
    return True


def C(n, k):
    """Coefficient binomial avec la convention du programme (0 hors de 0 <= k <= n)."""
    return comb(n, k) if 0 <= k <= n else 0


def racines_num(f, a, b, n=200000):
    """Racines de f sur [a, b[ : changements de signe sur une grille fine, affinés par dichotomie."""
    xs = [a + (b - a) * q / n for q in range(n)]
    ys = [f(v) for v in xs]
    out = []
    for q in range(n - 1):
        if ys[q] == 0:
            out.append(xs[q])
        elif ys[q] * ys[q + 1] < 0:
            lo, hi = xs[q], xs[q + 1]
            for _ in range(60):
                mi = (lo + hi) / 2
                if f(lo) * f(mi) <= 0:
                    hi = mi
                else:
                    lo = mi
            out.append((lo + hi) / 2)
    return out


def equation_trig(expr, a, b, attendues):
    """Les solutions de expr = 0 dans [a, b[ sont exactement `attendues` (contrôle exact + numérique)."""
    exact = all(sp.simplify(sp.expand_trig(expr.subs(x, v))) == 0 or abs(float(expr.subs(x, v))) < 1e-12 for v in attendues)
    f = sp.lambdify(x, expr, "math")
    num = racines_num(f, float(a), float(b))
    att = sorted(float(v) for v in attendues)
    return exact and len(num) == len(att) and all(abs(p1 - q1) < 1e-7 for p1, q1 in zip(sorted(num), att))


def inequation_trig(pred, a, b, dedans, bornes, n=100000):
    """Sur [a, b], pred(x) vaut exactement dedans(x), sauf à moins de 1e-7 des bornes annoncées."""
    for q in range(n + 1):
        v = a + (b - a) * q / n
        if any(abs(v - w) < 1e-7 for w in bornes):
            continue
        if pred(v) != dedans(v):
            return False
    return True


x, y, z, t, u, a, b, c, h, m = sp.symbols("x y z t u a b c h m", real=True)
n = sp.symbols("n", integer=True, positive=True)
k, j, i, p = sp.symbols("k j i p", integer=True)
R = sp.S.Reals
pi = sp.pi
GRILLE = [Fr(q, 64) for q in range(-640, 641)]  # réels de -10 à 10, pas 1/64


# ======================================================================= COURS
# --- I.1 notations, règles de calcul
check("somme vide = 0", sum(v for v in range(1, 1)) == 0)
check("produit vide = 1", math.prod(v for v in range(1, 1)) == 1)
check("nombre de termes de p à n", all(len(range(pp, nn + 1)) == nn - pp + 1 for pp in range(-5, 6) for nn in range(pp, pp + 10)))
check("attention : somme k*k (2) = 5, (somme k)^2 = 9", sum(v * v for v in (1, 2)) == 5 and sum((1, 2)) ** 2 == 9)
for nn in range(1, 7):
    aa = sp.symbols(f"a1:{nn + 1}")
    check(f"prod(3 a_k) = 3^n prod a_k (n={nn})", sp.expand(math.prod(3 * s for s in aa) - 3**nn * math.prod(aa)) == 0)
    lam, mu = sp.symbols("lam mu")
    bb = sp.symbols(f"b1:{nn + 1}")
    check(f"linéarité (n={nn})", sp.expand(sum(lam * s + mu * r for s, r in zip(aa, bb)) - lam * sum(aa) - mu * sum(bb)) == 0)
check("Chasles (p <= m <= n, morceau vide compris)", all(sum(range(pp, nn + 1)) == sum(range(pp, mm + 1)) + sum(range(mm + 1, nn + 1))
                     for pp in range(0, 4) for mm in range(pp, 8) for nn in range(mm, 12)))
# --- I.2 changements d'indice, regroupements
check("translation : somme 1/(k-1), k=2..n+1 = somme 1/j", all(sum(Fr(1, kk - 1) for kk in range(2, nn + 2)) == sum(Fr(1, jj) for jj in range(1, nn + 1)) for nn in range(1, 30)))
check("somme alternée (-1)^k k, k=1..2n = n", all(sum((-1) ** kk * kk for kk in range(1, 2 * nn + 1)) == nn for nn in range(1, 80)))
check("somme alternée (sympy)", sp.simplify(sp.summation((-1) ** k * k, (k, 1, 2 * n)) - n) == 0)
# --- I.3 télescopage
for _ in range(20):
    seq = [Fr(random.randint(-50, 50), random.randint(1, 9)) for _ in range(15)]
    pp, nn = sorted(random.sample(range(0, 14), 2))
    check("télescopage somme", sum(seq[kk + 1] - seq[kk] for kk in range(pp, nn + 1)) == seq[nn + 1] - seq[pp])
    seqnz = [s if s != 0 else Fr(1) for s in seq]
    check("télescopage produit", math.prod(seqnz[kk + 1] / seqnz[kk] for kk in range(pp, nn + 1)) == seqnz[nn + 1] / seqnz[pp])
check("1/(k(k+1)) = 1/k - 1/(k+1)", zero(1 / (k * (k + 1)) - (1 / k - 1 / (k + 1))))
check("somme 1/(k(k+1)) = n/(n+1)", sp.simplify(sp.summation(1 / (k * (k + 1)), (k, 1, n)) - n / (n + 1)) == 0)
check("produit (1+1/k) = n+1", all(math.prod(Fr(kk + 1, kk) for kk in range(1, nn + 1)) == nn + 1 for nn in range(1, 40)))
# --- I.4 sommes de référence
check("somme k", sp.simplify(sp.summation(k, (k, 1, n)) - n * (n + 1) / 2) == 0)
check("somme k^2", sp.simplify(sp.summation(k**2, (k, 1, n)) - n * (n + 1) * (2 * n + 1) / 6) == 0)
for nn in range(0, 12):
    check(f"somme géométrique (n={nn})", sp.simplify(sum(x**kk for kk in range(nn + 1)) - (1 - x ** (nn + 1)) / (1 - x)) == 0)
check("somme de 1^k = n+1", all(sum(1**kk for kk in range(nn + 1)) == nn + 1 for nn in range(20)))
check("Gauss : 2S = n(n+1)", all(sum(kk + (nn + 1 - kk) for kk in range(1, nn + 1)) == nn * (nn + 1) for nn in range(1, 50)))
check("Gauss figure : 2(1+...+5) = 5*6 = 30", 2 * sum(range(1, 6)) == 30 == 5 * 6)
check("(k+1)^3 - k^3 = 3k^2 + 3k + 1", zero((k + 1) ** 3 - k**3 - (3 * k**2 + 3 * k + 1)))
nn_ = sp.symbols("N", positive=True)
lhs = (nn_ + 1) ** 3 - (nn_ + 1) - 3 * nn_ * (nn_ + 1) / 2
check("démo somme k^2, ligne 1 : (n+1)^3 - 1 - 3n(n+1)/2 - n", zero(((nn_ + 1) ** 3 - 1 - 3 * nn_ * (nn_ + 1) / 2 - nn_) - lhs))
check("démo somme k^2, ligne 2", zero(lhs - (nn_ + 1) * (nn_**2 + 2 * nn_ - sp.Rational(3, 2) * nn_)))
check("démo somme k^2, ligne 3", zero(lhs - nn_ * (nn_ + 1) * (2 * nn_ + 1) / 2))
check("(1-x) somme x^k télescope", all(sp.expand((1 - x) * sum(x**kk for kk in range(nn + 1)) - (1 - x ** (nn + 1))) == 0 for nn in range(10)))
check("exemple : somme 1/2^k = 2 - 1/2^n", all(sum(Fr(1, 2**kk) for kk in range(nn + 1)) == 2 - Fr(1, 2**nn) for nn in range(30)))
check("somme de p à n = x^p somme de 0 à n-p", all(sp.expand(sum(x**kk for kk in range(pp, nn + 1)) - x**pp * sum(x**jj for jj in range(nn - pp + 1))) == 0 for pp in range(5) for nn in range(pp, 9)))
# --- I.5 a^n - b^n
for nn in range(1, 12):
    check(f"a^n - b^n factorisation (n={nn})", sp.expand((a - b) * sum(a ** (nn - 1 - kk) * b**kk for kk in range(nn)) - (a**nn - b**nn)) == 0)
    ck = [a ** (nn - kk) * b**kk for kk in range(nn + 1)]
    check(f"a^n - b^n télescopage c_k (n={nn})", sp.expand(sum(ck[kk] - ck[kk + 1] for kk in range(nn)) - (a**nn - b**nn)) == 0)
check("a^2 - b^2", zero(a**2 - b**2 - (a - b) * (a + b)))
check("a^3 - b^3", zero(a**3 - b**3 - (a - b) * (a**2 + a * b + b**2)))
check("x^n - 1", all(sp.expand((x - 1) * sum(x**kk for kk in range(nn)) - (x**nn - 1)) == 0 for nn in range(1, 12)))
check("5 divise 7^n - 2^n", all((7**nn - 2**nn) % 5 == 0 for nn in range(1, 200)))
check("a^3 + b^3 = (a+b)(a^2 - ab + b^2)", zero(a**3 + b**3 - (a + b) * (a**2 - a * b + b**2)))
check("n impair : a^n + b^n = a^n - (-b)^n", all(sp.expand(a**nn + b**nn - (a**nn - (-b) ** nn)) == 0 for nn in range(1, 15, 2)))
# --- I.6 sommes doubles
for _ in range(10):
    nn, pp = random.randint(1, 6), random.randint(1, 6)
    A = [[random.randint(-9, 9) for _ in range(pp)] for _ in range(nn)]
    check("somme double : lignes = colonnes", sum(sum(r) for r in A) == sum(sum(A[ii][jj] for ii in range(nn)) for jj in range(pp)))
    av = [random.randint(-9, 9) for _ in range(nn)]
    bv = [random.randint(-9, 9) for _ in range(pp)]
    check("produit de deux sommes", sum(av) * sum(bv) == sum(ai * bj for ai in av for bj in bv))
    check("carré d'une somme", sum(av) ** 2 == sum(s * s for s in av) + 2 * sum(av[ii] * av[jj] for ii in range(nn) for jj in range(ii + 1, nn)))
    T = [[random.randint(-9, 9) for _ in range(nn)] for _ in range(nn)]
    tot = sum(T[ii][jj] for ii in range(nn) for jj in range(ii, nn))
    check("somme triangulaire : par colonnes", tot == sum(T[ii][jj] for jj in range(nn) for ii in range(jj + 1)))
    check("somme triangulaire : par lignes", tot == sum(T[ii][jj] for ii in range(nn) for jj in range(ii, nn)))
check("exemple : somme_{i<=j} j = n(n+1)(2n+1)/6", all(sum(jj for jj in range(1, nn + 1) for ii in range(1, jj + 1)) == nn * (nn + 1) * (2 * nn + 1) // 6 for nn in range(1, 40)))
# --- I.7 factorielle, coefficients binomiaux
check("0! = 1 = produit vide", factorial(0) == 1 == math.prod([]))
check("(n+1)! = (n+1) n!", all(factorial(nn + 1) == (nn + 1) * factorial(nn) for nn in range(30)))
check("binomial = n!/(k!(n-k)!)", all(comb(nn, kk) == factorial(nn) // (factorial(kk) * factorial(nn - kk)) for nn in range(25) for kk in range(nn + 1)))
check("C(n,0) = C(n,n) = 1, C(n,1) = n", all(C(nn, 0) == 1 == C(nn, nn) and (nn == 0 or C(nn, 1) == nn) for nn in range(30)))
check("symétrie (k dans Z)", all(C(nn, kk) == C(nn, nn - kk) for nn in range(0, 25) for kk in range(-5, nn + 6)))
check("Pascal (k dans Z, convention)", all(C(nn, kk) == C(nn - 1, kk - 1) + C(nn - 1, kk) for nn in range(1, 25) for kk in range(-5, nn + 6)))
check("pion (k dans Z, convention)", all(kk * C(nn, kk) == nn * C(nn - 1, kk - 1) for nn in range(1, 25) for kk in range(-5, nn + 6)))
nS, kS = sp.symbols("nS kS", positive=True, integer=True)
pascal_demo = sp.factorial(nS - 1) * (kS + (nS - kS)) / (sp.factorial(kS) * sp.factorial(nS - kS)) - sp.factorial(nS) / (sp.factorial(kS) * sp.factorial(nS - kS))
check("démo Pascal : (n-1)!(k + n - k) = n!", sp.simplify(sp.combsimp(pascal_demo)) == 0)
check("triangle de Pascal (figures) lignes 0 à 6", [[comb(r, q) for q in range(r + 1)] for r in range(7)][5:] == [[1, 5, 10, 10, 5, 1], [1, 6, 15, 20, 15, 6, 1]])
check("figure Pascal : C(5,2)+C(5,3) = C(6,3) = 20", comb(5, 2) + comb(5, 3) == comb(6, 3) == 20)
# --- I.8 binôme
for nn in range(0, 11):
    check(f"binôme (n={nn})", sp.expand((a + b) ** nn - sum(comb(nn, kk) * a**kk * b ** (nn - kk) for kk in range(nn + 1))) == 0)
    check(f"(a-b)^n signes alternés (n={nn})", sp.expand((a - b) ** nn - sum(comb(nn, kk) * a**kk * (-b) ** (nn - kk) for kk in range(nn + 1))) == 0)
    # démonstration : S1 + S2 avec indices étendus et Pascal
    S1 = sum(C(nn, jj - 1) * a**jj * b ** (nn + 1 - jj) for jj in range(0, nn + 2))
    S2 = sum(C(nn, jj) * a**jj * b ** (nn + 1 - jj) for jj in range(0, nn + 2))
    check(f"démo binôme : S1 + S2 = (a+b)^(n+1) (n={nn})", sp.expand(S1 + S2 - (a + b) ** (nn + 1)) == 0)
check("somme C(n,k) = 2^n", all(sum(comb(nn, kk) for kk in range(nn + 1)) == 2**nn for nn in range(40)))
check("somme (-1)^k C(n,k) = 0 (n>=1)", all(sum((-1) ** kk * comb(nn, kk) for kk in range(nn + 1)) == 0 for nn in range(1, 40)))
check("(a+b)^2 != a^2 + b^2", sp.expand((a + b) ** 2 - a**2 - b**2) != 0)
# --- II systèmes
X, Y, Z = sp.symbols("X Y Z")
check("exemple pivot : solution (1,2,3)", sp.solve([X + Y + Z - 6, X + 2 * Y + 3 * Z - 14, 2 * X + Y - Z - 1], [X, Y, Z]) == {X: 1, Y: 2, Z: 3})
L1, L2, L3 = sp.Matrix([1, 1, 1, 6]), sp.Matrix([1, 2, 3, 14]), sp.Matrix([2, 1, -1, 1])
L2b, L3b = L2 - L1, L3 - 2 * L1
check("exemple pivot : L2 - L1 = (0,1,2 | 8)", list(L2b) == [0, 1, 2, 8])
check("exemple pivot : L3 - 2L1 = (0,-1,-3 | -11)", list(L3b) == [0, -1, -3, -11])
check("exemple pivot : L3 + L2 = (0,0,-1 | -3)", list(L3b + L2b) == [0, 0, -1, -3])
check("remontée : z=3, y=8-2z=2, x=6-y-z=1", (3, 8 - 2 * 3, 6 - 2 - 3) == (3, 2, 1))
check("vérification : 1+2+3=6, 1+4+9=14, 2+2-3=1", (1 + 2 + 3, 1 + 4 + 9, 2 + 2 - 3) == (6, 14, 1))
# opérations simultanées interdites : L1-L2 et L2-L1 opposées
check("attention : L1 - L2 = -(L2 - L1)", list(L1 - L2) == list(-(L2 - L1)))
# --- III inégalités
check("attention : 3<=4 et 1<=4 mais 3-1 <= 4-4 faux", 3 <= 4 and 1 <= 4 and not (3 - 1 <= 4 - 4))
check("attention : -3 <= 2 mais 9 > 4", -3 <= 2 and (-3) ** 2 > 2**2)
ok_prod = True
for _ in range(2000):
    a1, b1 = sorted(Fr(random.randint(0, 100), random.randint(1, 9)) for _ in range(2))
    c1, d1 = sorted(Fr(random.randint(0, 100), random.randint(1, 9)) for _ in range(2))
    ok_prod &= a1 * c1 <= b1 * d1
    if a1 > 0:
        ok_prod &= Fr(1) / b1 <= Fr(1) / a1 if b1 > 0 else True
check("produit et inverse d'inégalités entre positifs", ok_prod)
check("démo inverse : 1/a - 1/b = (b - a)/(ab)", zero(1 / a - 1 / b - (b - a) / (a * b)))
check("|x - a| <= b <=> a-b <= x <= a+b (grille)", all((abs(xx - aa) <= bb) == (aa - bb <= xx <= aa + bb) for xx in GRILLE[::7] for aa in (Fr(-3), Fr(1, 2), Fr(2)) for bb in (Fr(0), Fr(1), Fr(5, 2))))
check("|x - a| > b <=> x < a-b ou x > a+b (grille)", all((abs(xx - aa) > bb) == (xx < aa - bb or xx > aa + bb) for xx in GRILLE[::7] for aa in (Fr(-3), Fr(1, 2)) for bb in (Fr(1), Fr(3))))
check("démo triangulaire : (|x|+|y|)^2 - |x+y|^2 = 2(|xy| - xy)", all((abs(p1) + abs(q1)) ** 2 - abs(p1 + q1) ** 2 == 2 * (abs(p1 * q1) - p1 * q1) for p1 in GRILLE[::40] for q1 in GRILLE[::37]))
check("inégalité triangulaire et cas d'égalité", all((abs(p1 + q1) <= abs(p1) + abs(q1)) and ((abs(p1 + q1) == abs(p1) + abs(q1)) == (p1 * q1 >= 0)) for p1 in GRILLE[::23] for q1 in GRILLE[::29]))
check("| |x| - |y| | <= |x - y|", all(abs(abs(p1) - abs(q1)) <= abs(p1 - q1) for p1 in GRILLE[::23] for q1 in GRILLE[::29]))
check("|somme| <= somme des |.|", all(abs(sum(v)) <= sum(abs(w) for w in v) for v in ([random.randint(-9, 9) for _ in range(6)] for _ in range(300))))
check("[0,1[ sans max : M < (M+1)/2 < 1", all(M < (M + 1) / 2 < 1 for M in (Fr(q, 1000) for q in range(0, 1000))))
check("partie bornée : K = max(|m|,|M|)", all(-max(abs(m1), abs(M1)) <= m1 and M1 <= max(abs(m1), abs(M1)) for m1 in range(-5, 6) for M1 in range(m1, 7)))
# partie entière
check("floor : n <= x < n+1 (grille)", all(floor(xx) <= xx < floor(xx) + 1 for xx in GRILLE))
check("floor : x - 1 < floor(x) <= x", all(xx - 1 < floor(xx) <= xx for xx in GRILLE))
check("floor(x) = x <=> x entier", all((floor(xx) == xx) == (xx.denominator == 1) for xx in GRILLE))
check("floor(x + m) = floor(x) + m", all(floor(xx + mm) == floor(xx) + mm for xx in GRILLE[::5] for mm in range(-6, 7)))
check("floor croissante", all(floor(GRILLE[q]) <= floor(GRILLE[q + 1]) for q in range(len(GRILLE) - 1)))
check("floor(2,7) = 2, floor(-1,2) = -2, floor(5) = 5", (floor(Fr(27, 10)), floor(Fr(-12, 10)), floor(Fr(5))) == (2, -2, 5))
check("attention : floor(0,5+0,5) = 1, floor(0,5)+floor(0,5) = 0", floor(Fr(1, 2) + Fr(1, 2)) == 1 and 2 * floor(Fr(1, 2)) == 0)
# majorer un quotient, une somme
q_expr = (x**2 + 1) / (x + 2)
check("encadrement : 2 <= x^2+1 <= 10 et 3 <= x+2 <= 5 sur [1,3]", all(2 <= xx**2 + 1 <= 10 and 3 <= xx + 2 <= 5 for xx in (Fr(q, 100) for q in range(100, 301))))
check("encadrement : 2/5 <= (x^2+1)/(x+2) <= 10/3 sur [1,3]", all(Fr(2, 5) <= (xx**2 + 1) / (xx + 2) <= Fr(10, 3) for xx in (Fr(q, 100) for q in range(100, 301))))
check("encadrement S_n = somme n/(n^2+k)", all(Fr(nn * nn, nn * nn + nn) <= sum(Fr(nn, nn * nn + kk) for kk in range(1, nn + 1)) <= Fr(nn * nn, nn * nn + 1) for nn in range(1, 60)))
check("bornes de S_n -> 1", sp.limit(n**2 / (n**2 + n), n, sp.oo) == 1 and sp.limit(n**2 / (n**2 + 1), n, sp.oo) == 1)
check("x/(x-1) - 2 = (2-x)/(x-1)", zero(x / (x - 1) - 2 - (2 - x) / (x - 1)))
check("x/(x-1) >= 2 : ]1,2]", sp.solveset(x / (x - 1) >= 2, x, R) == sp.Interval.Lopen(1, 2))
check("tableau de signes exemple (2-x)/(x-1)", all(((2 - xx) / (xx - 1) >= 0) == (1 < xx <= 2) for xx in GRILLE if xx != 1))
check("attention : x = 0 vérifie x <= 2 mais pas x/(x-1) >= 2", Fr(0) <= 2 and not (Fr(0) / (Fr(0) - 1) >= 2))
# --- IV trigonométrie
check("cos^2 + sin^2 = 1", trig0(sp.cos(t) ** 2 + sp.sin(t) ** 2 - 1))
check("17pi/3 = 6pi - pi/3", sp.simplify(17 * pi / 3 - (6 * pi - pi / 3)) == 0)
check("cos(17pi/3) = 1/2", sp.cos(17 * pi / 3) == sp.Rational(1, 2))
check("-pi/3 dans ]-pi, pi]", -pi < -pi / 3 <= pi)
assoc = [(-x, sp.cos(x), -sp.sin(x)), (pi - x, -sp.cos(x), sp.sin(x)), (pi + x, -sp.cos(x), -sp.sin(x)),
         (pi / 2 - x, sp.sin(x), sp.cos(x)), (pi / 2 + x, -sp.sin(x), sp.cos(x))]
for ang, cc, ss in assoc:
    check(f"angle associé {ang} : cos", trig0(sp.cos(ang) - cc))
    check(f"angle associé {ang} : sin", trig0(sp.sin(ang) - ss))
check("pi/2 + x = pi - (pi/2 - x)", sp.simplify(pi / 2 + x - (pi - (pi / 2 - x))) == 0)
vals = {0: (1, 0), pi / 6: (sp.sqrt(3) / 2, sp.Rational(1, 2)), pi / 4: (sp.sqrt(2) / 2, sp.sqrt(2) / 2),
        pi / 3: (sp.Rational(1, 2), sp.sqrt(3) / 2), pi / 2: (0, 1)}
for ang, (cc, ss) in vals.items():
    check(f"valeur usuelle cos({ang})", sp.simplify(sp.cos(ang) - cc) == 0)
    check(f"valeur usuelle sin({ang})", sp.simplify(sp.sin(ang) - ss) == 0)
check("tan usuelles", [sp.simplify(sp.tan(v) - w) for v, w in ((0, 0), (pi / 6, sp.sqrt(3) / 3), (pi / 4, 1), (pi / 3, sp.sqrt(3)))] == [0, 0, 0, 0])
check("quadrant : sqrt(1 - 1/4) = sqrt(3)/2", sp.sqrt(1 - sp.Rational(1, 4)) == sp.sqrt(3) / 2)
check("2 cos^2(pi/4) = 1", sp.simplify(2 * sp.cos(pi / 4) ** 2 - 1) == 0)
check("5pi/6 : cos = -sqrt3/2, sin = 1/2", sp.cos(5 * pi / 6) == -sp.sqrt(3) / 2 and sp.sin(5 * pi / 6) == sp.Rational(1, 2))
check("intro addition : cos(pi) = -1, cos(pi/2)+cos(pi/2) = 0", sp.cos(pi) == -1 and 2 * sp.cos(pi / 2) == 0)
check("cos(a-b)", trig0(sp.cos(a - b) - (sp.cos(a) * sp.cos(b) + sp.sin(a) * sp.sin(b))))
check("cos(a+b)", trig0(sp.cos(a + b) - (sp.cos(a) * sp.cos(b) - sp.sin(a) * sp.sin(b))))
check("sin(a+b)", trig0(sp.sin(a + b) - (sp.sin(a) * sp.cos(b) + sp.cos(a) * sp.sin(b))))
check("sin(a-b)", trig0(sp.sin(a - b) - (sp.sin(a) * sp.cos(b) - sp.cos(a) * sp.sin(b))))
check("démo : produit scalaire u.v = cos(a - b)", trig0(sp.cos(a) * sp.cos(b) + sp.sin(a) * sp.sin(b) - sp.cos(a - b)))
check("démo : sin(a+b) = cos((pi/2 - a) - b)", trig0(sp.sin(a + b) - sp.cos((pi / 2 - a) - b)))
check("duplication sin", trig0(sp.sin(2 * a) - 2 * sp.sin(a) * sp.cos(a)))
check("duplication cos (3 formes)", trig0(sp.cos(2 * a) - (sp.cos(a) ** 2 - sp.sin(a) ** 2)) and trig0(sp.cos(2 * a) - (2 * sp.cos(a) ** 2 - 1)) and trig0(sp.cos(2 * a) - (1 - 2 * sp.sin(a) ** 2)))
check("linéarisation cos^2, sin^2", trig0(sp.cos(a) ** 2 - (1 + sp.cos(2 * a)) / 2) and trig0(sp.sin(a) ** 2 - (1 - sp.cos(2 * a)) / 2))
check("cos(pi/12) = (sqrt2 + sqrt6)/4", sp.simplify(sp.cos(pi / 12) - (sp.sqrt(2) + sp.sqrt(6)) / 4) == 0)
check("pi/12 = pi/3 - pi/4", sp.simplify(pi / 12 - (pi / 3 - pi / 4)) == 0)
check("cos(pi/12) détail : 1/2*sqrt2/2 + sqrt3/2*sqrt2/2", sp.simplify(sp.Rational(1, 2) * sp.sqrt(2) / 2 + sp.sqrt(3) / 2 * sp.sqrt(2) / 2 - (sp.sqrt(2) + sp.sqrt(6)) / 4) == 0)
check("attention : sin(2a) != 2 sin a", sp.sin(2 * pi / 2) != 2 * sp.sin(pi / 2))
check("cos a cos b", trig0(sp.cos(a) * sp.cos(b) - (sp.cos(a - b) + sp.cos(a + b)) / 2))
check("sin a sin b", trig0(sp.sin(a) * sp.sin(b) - (sp.cos(a - b) - sp.cos(a + b)) / 2))
check("sin a cos b", trig0(sp.sin(a) * sp.cos(b) - (sp.sin(a + b) + sp.sin(a - b)) / 2))
check("exemple sin3x cos x", trig0(sp.sin(3 * x) * sp.cos(x) - (sp.sin(4 * x) + sp.sin(2 * x)) / 2))
check("cos p + cos q = 2 cos((p+q)/2) cos((p-q)/2)", trig0(sp.cos(a) + sp.cos(b) - 2 * sp.cos((a + b) / 2) * sp.cos((a - b) / 2)))
xs_ = [q / 1000 for q in range(0, 1571)]
check("sin x <= x <= tan x sur [0, pi/2[", all(math.sin(v) <= v <= math.tan(v) for v in xs_))
check("1 < pi/2", 1 < math.pi / 2)
check("|sin x| <= |x| (grille)", all(abs(math.sin(float(v))) <= abs(float(v)) + 1e-15 for v in GRILLE))
check("aire du secteur : x/2 (proportion de pi pour 2 pi)", sp.simplify(pi * x / (2 * pi) - x / 2) == 0)
check("Thalès : T = (1, sin/cos)", all(abs(math.sin(v) / math.cos(v) - math.tan(v)) < 1e-12 for v in xs_[1:]))
check("1 - cos x = 2 sin^2(x/2)", trig0(1 - sp.cos(x) - 2 * sp.sin(x / 2) ** 2))
check("1 - cos x <= x^2/2 (grille)", all(1 - math.cos(float(v)) <= float(v) ** 2 / 2 + 1e-15 for v in GRILLE))
check("lim sin x / x = 1", sp.limit(sp.sin(x) / x, x, 0) == 1)
check("lim (cos x - 1)/x = 0", sp.limit((sp.cos(x) - 1) / x, x, 0) == 0)
check("cos x <= sin x / x <= 1 sur ]0, pi/2[", all(math.cos(v) <= math.sin(v) / v <= 1 for v in xs_[1:]))
check("démo dérivée sin : décomposition du taux", trig0((sp.sin(x + h) - sp.sin(x)) / h - (sp.sin(x) * (sp.cos(h) - 1) / h + sp.cos(x) * sp.sin(h) / h)))
check("démo dérivée cos : décomposition du taux", trig0((sp.cos(x + h) - sp.cos(x)) / h - (sp.cos(x) * (sp.cos(h) - 1) / h - sp.sin(x) * sp.sin(h) / h)))
check("sin' = cos, cos' = -sin", sp.diff(sp.sin(x), x) == sp.cos(x) and sp.diff(sp.cos(x), x) == -sp.sin(x))
check("tableau sin sur [0,2pi] : valeurs", [sp.sin(v) for v in (0, pi / 2, 3 * pi / 2, 2 * pi)] == [0, 1, -1, 0])
check("tableau sin : signe de cos (+, -, +)", all((math.cos(v) > 0) == (v < math.pi / 2 or v > 3 * math.pi / 2) for v in [q / 100 for q in range(0, 629)] if min(abs(v - math.pi / 2), abs(v - 3 * math.pi / 2)) > 1e-3))
check("tableau cos sur [0,2pi] : valeurs et signe de -sin (-, +)", [sp.cos(v) for v in (0, pi, 2 * pi)] == [1, -1, 1] and all((-math.sin(v) < 0) == (v < math.pi) for v in [q / 100 for q in range(1, 628)] if abs(v - math.pi) > 1e-3))
check("tan impaire, pi-périodique", trig0(sp.tan(-x) + sp.tan(x)) and trig0(sp.tan(x + pi) - sp.tan(x)))
check("tan(pi - x) = -tan x, tan(pi + x) = tan x", trig0(sp.tan(pi - x) + sp.tan(x)) and trig0(sp.tan(pi + x) - sp.tan(x)))
check("tan(pi/6) = 1/sqrt3 = sqrt3/3", sp.simplify(sp.Rational(1, 2) / (sp.sqrt(3) / 2) - sp.sqrt(3) / 3) == 0)
check("tan' = 1 + tan^2 = 1/cos^2", trig0(sp.diff(sp.tan(x), x) - (1 + sp.tan(x) ** 2)) and trig0(sp.diff(sp.tan(x), x) - 1 / sp.cos(x) ** 2))
check("lim tan en pi/2- = +oo", sp.limit(sp.tan(x), x, pi / 2, dir="-") == sp.oo)
check("lim tan en -pi/2+ = -oo", sp.limit(sp.tan(x), x, -pi / 2, dir="+") == -sp.oo)
check("tableau tan : tan(pi/4) = 1", sp.tan(pi / 4) == 1)
check("tan(a+b)", trig0(sp.tan(a + b) - (sp.tan(a) + sp.tan(b)) / (1 - sp.tan(a) * sp.tan(b))))
check("tan(a-b)", trig0(sp.tan(a - b) - (sp.tan(a) - sp.tan(b)) / (1 + sp.tan(a) * sp.tan(b))))
check("tan(2a)", trig0(sp.tan(2 * a) - 2 * sp.tan(a) / (1 - sp.tan(a) ** 2)))
check("1 - tan a tan b = cos(a+b)/(cos a cos b)", trig0(1 - sp.tan(a) * sp.tan(b) - sp.cos(a + b) / (sp.cos(a) * sp.cos(b))))
uu = sp.tan(t / 2)
check("cos t = (1-u^2)/(1+u^2)", trig0(sp.cos(t) - (1 - uu**2) / (1 + uu**2)))
check("sin t = 2u/(1+u^2)", trig0(sp.sin(t) - 2 * uu / (1 + uu**2)))
check("tan t = 2u/(1-u^2)", trig0(sp.tan(t) - 2 * uu / (1 - uu**2)))
check("démo angle moitié : c^2 = 1/(1+u^2)", trig0(sp.cos(t / 2) ** 2 - 1 / (1 + uu**2)))
# équations
def solutions_num(f, lo=-10, hi=10, pas=1e-3):
    xs = [lo + q * pas for q in range(int((hi - lo) / pas) + 1)]
    return xs, [f(v) for v in xs]


def congru(v, base, mod):
    r = (v - base) / mod
    return abs(r - round(r)) < 1e-6


ok_eq = True
for aa in (0.3, 1.1, 2.5, -0.7):
    for v in [q / 37 for q in range(-370, 371)]:
        ok_eq &= (abs(math.cos(v) - math.cos(aa)) < 1e-12) == (congru(v, aa, 2 * math.pi) or congru(v, -aa, 2 * math.pi)) or abs(math.cos(v) - math.cos(aa)) < 1e-9
        ok_eq &= (abs(math.sin(v) - math.sin(aa)) < 1e-12) == (congru(v, aa, 2 * math.pi) or congru(v, math.pi - aa, 2 * math.pi)) or abs(math.sin(v) - math.sin(aa)) < 1e-9
check("cos x = cos a, sin x = sin a : familles de solutions (contrôle numérique)", ok_eq)
check("cos x = cos a : les deux familles sont solutions", trig0(sp.cos(a + 2 * pi * 3) - sp.cos(a)) and trig0(sp.cos(-a + 2 * pi) - sp.cos(a)))
check("sin x = sin a : pi - a solution", trig0(sp.sin(pi - a) - sp.sin(a)))
check("tan x = tan a : a + pi solution", trig0(sp.tan(a + pi) - sp.tan(a)))
check("exemple cos(2x - pi/3) = cos x : solutions dans [0, 2pi[",
      equation_trig(sp.cos(2 * x - pi / 3) - sp.cos(x), 0, 2 * pi, [pi / 9, pi / 3, 7 * pi / 9, 13 * pi / 9]))
check("pi/3 n'est pas de la forme pi/9 + 2k pi/3", sp.simplify((pi / 3 - pi / 9) / (2 * pi / 3)) == sp.Rational(1, 3))
check("sin x >= 1/2 sur [0, 2pi[ : [pi/6, 5pi/6]",
      inequation_trig(lambda v: math.sin(v) >= 0.5, 0, 2 * math.pi - 1e-9, lambda v: math.pi / 6 <= v <= 5 * math.pi / 6, [math.pi / 6, 5 * math.pi / 6]))
check("3x = pi/3 [2pi] : trois points pi/9, 7pi/9, 13pi/9", sorted(float((pi / 3 + 2 * kk * pi) / 3) for kk in range(3)) == sorted(float(v) for v in (pi / 9, 7 * pi / 9, 13 * pi / 9)))

# ======================================================================= FICHE
check("fiche : tan(pi +- x) = +- tan x", trig0(sp.tan(pi + x) - sp.tan(x)) and trig0(sp.tan(pi - x) + sp.tan(x)))
check("fiche : cos(a +- b), sin(a +- b) (signes)", trig0(sp.cos(a - b) - (sp.cos(a) * sp.cos(b) + sp.sin(a) * sp.sin(b))) and trig0(sp.sin(a - b) - (sp.sin(a) * sp.cos(b) - sp.cos(a) * sp.sin(b))))
check("fiche : tan(pi/2) non défini (cos nul)", sp.cos(pi / 2) == 0)
check("fiche : 3x = b [2pi] <=> x = b/3 [2pi/3]", all(congru(3 * ((0.7 + 2 * kk * math.pi) / 3), 0.7, 2 * math.pi) for kk in range(-5, 6)))

# ======================================================================= EXERCICES
# --- nouveau-1
check("n1 1a : somme (2k-1) = n^2", sp.simplify(sp.summation(2 * k - 1, (k, 1, n)) - n**2) == 0)
check("n1 1a : 2 n(n+1)/2 - n = n^2", zero(n * (n + 1) - n - n**2))
check("n1 1a figure : 1+3+5+7+9 = 25", sum(2 * q - 1 for q in range(1, 6)) == 25)
check("n1 1b : somme k de n à 2n = 3n(n+1)/2", all(sum(range(nn, 2 * nn + 1)) == 3 * nn * (nn + 1) // 2 for nn in range(0, 60)))
check("n1 1b : n+1 termes", all(len(range(nn, 2 * nn + 1)) == nn + 1 for nn in range(1, 30)))
check("n1 1b : changement d'indice", all(sum(range(nn, 2 * nn + 1)) == sum(nn + jj for jj in range(nn + 1)) for nn in range(30)))
check("n1 1b : n(n+1) + n(n+1)/2 = 3n(n+1)/2", zero(n * (n + 1) + n * (n + 1) / 2 - 3 * n * (n + 1) / 2))
check("n1 1c : somme k(n-k) = (n-1)n(n+1)/6", sp.simplify(sp.summation(k * (n - k), (k, 1, n)) - (n - 1) * n * (n + 1) / 6) == 0)
check("n1 1c : étapes", zero(n**2 * (n + 1) / 2 - n * (n + 1) * (2 * n + 1) / 6 - n * (n + 1) * (3 * n - (2 * n + 1)) / 6) and zero(n * (n + 1) * (n - 1) / 6 - (n - 1) * n * (n + 1) / 6))
check("n1 1c : contrôle n=3 → 4", sum(q * (3 - q) for q in range(1, 4)) == 4 == (2 * 3 * 4) // 6)
check("n1 2 : formules en n = 0", (0 == 0**2) and sum(range(0, 1)) == 0 == 3 * 0 * 1 // 2 and Fr((0 - 1) * 0 * 1, 6) == 0)
for xv in (Fr(0), Fr(1, 3), Fr(2), Fr(-3, 2), Fr(5)):
    for nn in range(0, 8):
        check(f"n1 3 : T (x={xv}, n={nn})", sum(xv ** (2 * q) for q in range(nn + 1)) == (1 - xv ** (2 * nn + 2)) / (1 - xv**2))
check("n1 3 : T = n+1 pour x = ±1", all(sum(xv ** (2 * q) for q in range(nn + 1)) == nn + 1 for xv in (1, -1) for nn in range(20)))
check("n1 3 : U = 3^(n+1) - 2^(n+1)", all(sum(2**q * 3 ** (nn - q) for q in range(nn + 1)) == 3 ** (nn + 1) - 2 ** (nn + 1) for nn in range(0, 40)))
check("n1 3 : étapes U", zero(3**n * (1 - sp.Rational(2, 3) ** (n + 1)) / (1 - sp.Rational(2, 3)) - (3 ** (n + 1) - 2 ** (n + 1))))
check("n1 4a : x^5 - 32", zero((x - 2) * (x**4 + 2 * x**3 + 4 * x**2 + 8 * x + 16) - (x**5 - 32)))
check("n1 4a : x^3 + 8", zero((x + 2) * (x**2 - 2 * x + 4) - (x**3 + 8)))
check("n1 4a : discriminant x^2 - 2x + 4 < 0", (-2) ** 2 - 4 * 4 < 0)
ok14 = True
for _ in range(3000):
    bb, aa = sorted(Fr(random.randint(0, 300), random.randint(1, 20)) for _ in range(2))
    nn = random.randint(1, 9)
    ok14 &= aa**nn - bb**nn <= nn * aa ** (nn - 1) * (aa - bb)
    ok14 &= all(0 <= aa ** (nn - 1 - q) * bb**q <= aa ** (nn - 1) for q in range(nn))
check("n1 4b : a^n - b^n <= n a^(n-1)(a-b)", ok14)
check("n1 4b : 1 - y^n <= n(1-y) sur [0,1]", all(1 - yy**nn <= nn * (1 - yy) for yy in (Fr(q, 50) for q in range(51)) for nn in range(1, 15)))
check("n1 4b attention : (-2)^2 > 1^2", (-2) ** 2 > 1**2)
check("n1 5 : P1 = 2^n n!", all(math.prod(2 * q for q in range(1, nn + 1)) == 2**nn * factorial(nn) for nn in range(0, 25)))
check("n1 5 : P2 = (2n)!/(2^n n!)", all(math.prod(2 * q - 1 for q in range(1, nn + 1)) * 2**nn * factorial(nn) == factorial(2 * nn) for nn in range(0, 25)))
check("n1 5 : contrôle n=3 → 15 = 720/48", 1 * 3 * 5 == 15 == 720 // (8 * 6))
check("n1 5 : P3 = 2^(n(n+1)/2)", all(math.prod(2**q for q in range(1, nn + 1)) == 2 ** (nn * (nn + 1) // 2) for nn in range(0, 30)))

# --- nouveau-2
check("n2 1 : C(7,3) = 35, C(10,8) = 45, C(5,7) = 0", (comb(7, 3), comb(10, 8), C(5, 7)) == (35, 45, 0))
check("n2 1 : C(10,2) = 10*9/2", comb(10, 2) == 10 * 9 // 2)
check("n2 1 : C(n,2) = C(n,n-2) = n(n-1)/2", all(comb(nn, 2) == comb(nn, nn - 2) == nn * (nn - 1) // 2 for nn in range(2, 60)))
check("n2 1 attention : n!/(n-2)! = n(n-1)", all(factorial(nn) // factorial(nn - 2) == nn * (nn - 1) for nn in range(2, 30)))
check("n2 2 : lignes 5 et 6", [comb(5, q) for q in range(6)] == [1, 5, 10, 10, 5, 1] and [comb(6, q) for q in range(7)] == [1, 6, 15, 20, 15, 6, 1])
check("n2 2 : (2x-1)^5", sp.expand((2 * x - 1) ** 5) == 32 * x**5 - 80 * x**4 + 80 * x**3 - 40 * x**2 + 10 * x - 1)
check("n2 2 : produits 5*16, 10*8, 10*4, 5*2", (5 * 16, 10 * 8, 10 * 4, 5 * 2) == (80, 80, 40, 10))
check("n2 2 : contrôle x = 1", 32 - 80 + 80 - 40 + 10 - 1 == 1)
check("n2 3 : exposant k - 2(6-k) = 3k - 12", zero(k - 2 * (6 - k) - (3 * k - 12)))
check("n2 3 : terme constant 60", sp.expand((x + 2 / x**2) ** 6).as_independent(x)[0] == 60 and comb(6, 4) * 2**2 == 60)
A2 = sp.expand((1 + sp.sqrt(2)) ** 5 + (1 - sp.sqrt(2)) ** 5)
check("n2 4 : A = 82", A2 == 82 and 2 * (comb(5, 0) + comb(5, 2) * 2 + comb(5, 4) * 4) == 82)
check("n2 4 : (1-sqrt2)^5 = -(sqrt2-1)^5", sp.expand((1 - sp.sqrt(2)) ** 5 + (sp.sqrt(2) - 1) ** 5) == 0)
check("n2 4 : 0 < (sqrt2 - 1)^5 < 1", 0 < float((sp.sqrt(2) - 1) ** 5) < 1)
check("n2 4 : floor((1+sqrt2)^5) = 82, valeur 82,012", sp.floor((1 + sp.sqrt(2)) ** 5) == 82 and abs(float((1 + sp.sqrt(2)) ** 5) - 82.012) < 5e-4)
check("n2 5a : quotient (n-k)/(k+1)", all(Fr(comb(nn, kk + 1), comb(nn, kk)) == Fr(nn - kk, kk + 1) for nn in range(1, 40) for kk in range(nn)))
check("n2 5b : C(n,k) < C(n,k+1) <=> k < (n-1)/2", all((comb(nn, kk) < comb(nn, kk + 1)) == (2 * kk < nn - 1) for nn in range(1, 40) for kk in range(nn)))
check("n2 5c : max ligne 10 = C(10,5) = 252", max(comb(10, q) for q in range(11)) == 252 == comb(10, 5) and [comb(10, q) for q in range(11)].index(252) == 5)
check("n2 5c : 10*9*8*7*6/120 = 252", 10 * 9 * 8 * 7 * 6 // 120 == 252)
check("n2 retenir : maximum au milieu (pair / impair)", all(max(comb(nn, q) for q in range(nn + 1)) == comb(nn, nn // 2) for nn in range(1, 40)) and all(comb(nn, (nn - 1) // 2) == comb(nn, (nn + 1) // 2) for nn in range(1, 40, 2)))

# --- nouveau-3
check("n3 1a : (1,2)", sp.solve([2 * X + 3 * Y - 8, 5 * X - 2 * Y - 1], [X, Y]) == {X: 1, Y: 2})
check("n3 1a : 2L2 - 5L1 → -19y = -38", sp.expand(2 * (5 * X - 2 * Y - 1) - 5 * (2 * X + 3 * Y - 8)) == -19 * Y + 38)
check("n3 1b : aucune solution", sp.solve([4 * X - 6 * Y - 2, -6 * X + 9 * Y - 5], [X, Y]) == [])
check("n3 1b : 2L2 + 3L1 → 0 = 16", sp.expand(2 * (-6 * X + 9 * Y) + 3 * (4 * X - 6 * Y)) == 0 and 2 * 5 + 3 * 2 == 16)
check("n3 1b : (-6, 9) = -3/2 (4, -6), 5 != -3/2 * 2", (Fr(-3, 2) * 4, Fr(-3, 2) * -6) == (-6, 9) and Fr(-3, 2) * 2 != 5)
check("n3 1c : solutions (3 + 2t, t)", sp.solve([X - 2 * Y - 3, -3 * X + 6 * Y + 9], [X, Y]) == {X: 2 * Y + 3})
check("n3 1c : L2 + 3L1 → 0 = 0", sp.expand((-3 * X + 6 * Y + 9) + 3 * (X - 2 * Y - 3)) == 0)
check("n3 2 : solution (2,-1,3)", sp.solve([2 * Y + Z - 1, X + Y + Z - 4, 2 * X - Y + 3 * Z - 14], [X, Y, Z]) == {X: 2, Y: -1, Z: 3})
M1, M2, M3 = sp.Matrix([1, 1, 1, 4]), sp.Matrix([0, 2, 1, 1]), sp.Matrix([2, -1, 3, 14])
M3b = M3 - 2 * M1
check("n3 2 : L3 - 2L1 = (0,-3,1 | 6)", list(M3b) == [0, -3, 1, 6])
check("n3 2 : 2L3 + 3L2 = (0,0,5 | 15)", list(2 * M3b + 3 * M2) == [0, 0, 5, 15])
check("n3 2 : vérifications", (2 * -1 + 3, 2 - 1 + 3, 4 + 1 + 9) == (1, 4, 14))
sol3 = sp.solve([X + Y - Z - 1, 2 * X + 3 * Y + Z - 4, X + 2 * Y + 2 * Z - 3], [X, Y, Z], dict=True)
check("n3 3a : x = -1 + 4z, y = 2 - 3z", sol3 == [{X: 4 * Z - 1, Y: 2 - 3 * Z}])
N1, N2, N3 = sp.Matrix([1, 1, -1, 1]), sp.Matrix([2, 3, 1, 4]), sp.Matrix([1, 2, 2, 3])
check("n3 3a : L2 - 2L1 = L3 - L1 = (0,1,3 | 2)", list(N2 - 2 * N1) == [0, 1, 3, 2] == list(N3 - N1))
check("n3 3a : L3 = L2 - L1", list(N3) == list(N2 - N1))
check("n3 3a : paramétrage vérifié", all(sp.simplify(e.subs({X: -1 + 4 * t, Y: 2 - 3 * t, Z: t})) == 0 for e in (X + Y - Z - 1, 2 * X + 3 * Y + Z - 4, X + 2 * Y + 2 * Z - 3)))
check("n3 3b : second membre 4 → aucune solution", sp.solve([X + Y - Z - 1, 2 * X + 3 * Y + Z - 4, X + 2 * Y + 2 * Z - 4], [X, Y, Z]) == [])
check("n3 3b : L3 - L1 = (0,1,3 | 3)", list(sp.Matrix([1, 2, 2, 4]) - N1) == [0, 1, 3, 3])
check("n3 3b : (4,-3,1) vérifie les trois équations homogènes", (4 - 3 - 1, 8 - 9 + 1, 4 - 6 + 2) == (0, 0, 0))
nor = [sp.Matrix([1, 1, -1]), sp.Matrix([2, 3, 1]), sp.Matrix([1, 2, 2])]
check("n3 3b : aucun plan parallèle à un autre (normales non colinéaires)", all(nor[q].cross(nor[r]) != sp.zeros(3, 1) for q in range(3) for r in range(q + 1, 3)))
check("n3 figures : droites a) passent par (1,2)", 2 * 1 + 3 * 2 == 8 and 5 * 1 - 2 * 2 == 1)
check("n3 figures : b) mêmes pentes 2/3", Fr(4, 6) == Fr(6, 9) == Fr(2, 3))

# --- nouveau-4
t1, t2, t3, t4 = 25 * pi / 6, -13 * pi / 4, 2026 * pi / 3, -17 * pi / 6
def mes_principale(v):
    r = sp.Mod(v + pi, 2 * pi) - pi
    return pi if r == -pi else r
check("n4 1 : mesures principales", [sp.simplify(mes_principale(v)) for v in (t1, t2, t3, t4)] == [pi / 6, 3 * pi / 4, -2 * pi / 3, -5 * pi / 6])
check("n4 1 : décompositions", sp.simplify(t1 - (4 * pi + pi / 6)) == 0 and sp.simplify(t2 - (-4 * pi + 3 * pi / 4)) == 0 and sp.simplify(t3 - (338 * 2 * pi - 2 * pi / 3)) == 0 and sp.simplify(t4 - (-2 * pi - 5 * pi / 6)) == 0)
check("n4 1 : 2026 = 6*338 - 2", 6 * 338 - 2 == 2026)
check("n4 1 attention : 4pi/3 = -2pi/3 [2pi] et 4pi/3 > pi", sp.simplify(4 * pi / 3 - (-2 * pi / 3) - 2 * pi) == 0 and 4 * pi / 3 > pi)
table4 = {t1: (sp.sqrt(3) / 2, sp.Rational(1, 2), sp.sqrt(3) / 3), t2: (-sp.sqrt(2) / 2, sp.sqrt(2) / 2, -1),
          t3: (-sp.Rational(1, 2), -sp.sqrt(3) / 2, sp.sqrt(3)), t4: (-sp.sqrt(3) / 2, -sp.Rational(1, 2), sp.sqrt(3) / 3)}
for v, (cc, ss, tt) in table4.items():
    check(f"n4 2 : cos, sin, tan de {v}", sp.simplify(sp.cos(v) - cc) == 0 and sp.simplify(sp.sin(v) - ss) == 0 and sp.simplify(sp.tan(v) - tt) == 0)
A4 = sp.sin(x + 5 * pi / 2) + sp.cos(x - 3 * pi) + sp.sin(7 * pi / 2 - x)
check("n4 3 : A(x) = -cos x", trig0(A4 + sp.cos(x)))
check("n4 3 : termes de A", trig0(sp.sin(x + 5 * pi / 2) - sp.cos(x)) and trig0(sp.cos(x - 3 * pi) + sp.cos(x)) and trig0(sp.sin(7 * pi / 2 - x) + sp.cos(x)))
check("n4 3 : 3pi/2 - x = pi + (pi/2 - x)", sp.simplify(3 * pi / 2 - x - (pi + (pi / 2 - x))) == 0)
check("n4 3 : B(x) = 2 tan x", trig0(sp.tan(x + 3 * pi) - sp.tan(5 * pi - x) - 2 * sp.tan(x)))
c8, s8 = sp.sqrt(2 + sp.sqrt(2)) / 2, sp.sqrt(2 - sp.sqrt(2)) / 2
check("n4 4 : valeurs admises cos(pi/8), sin(pi/8)", sp.simplify(sp.cos(pi / 8) - c8) == 0 and sp.simplify(sp.sin(pi / 8) - s8) == 0)
check("n4 4 : cos(7pi/8) = -c8", sp.simplify(sp.cos(7 * pi / 8) + c8) == 0)
check("n4 4 : sin(5pi/8) = c8", sp.simplify(sp.sin(5 * pi / 8) - c8) == 0)
check("n4 4 : cos(3pi/8) = s8", sp.simplify(sp.cos(3 * pi / 8) - s8) == 0)
check("n4 4 : sin(9pi/8) = -s8", sp.simplify(sp.sin(9 * pi / 8) + s8) == 0)

# --- nouveau-5
check("n5 1 : k k! = (k+1)! - k!", all(q * factorial(q) == factorial(q + 1) - factorial(q) for q in range(0, 30)))
check("n5 1 : S_n = (n+1)! - 1", all(sum(q * factorial(q) for q in range(1, nn + 1)) == factorial(nn + 1) - 1 for nn in range(1, 30)))
check("n5 1 : contrôle n=2 → 5", 1 * 1 + 2 * 2 == 5 == factorial(3) - 1)
check("n5 2 : (sqrt(k+1)+sqrt k)(sqrt(k+1)-sqrt k) = 1", all(sp.expand((sp.sqrt(q + 1) + sp.sqrt(q)) * (sp.sqrt(q + 1) - sp.sqrt(q))) == 1 for q in range(0, 30)))
check("n5 2 : T_n = sqrt(n+1)", all(abs(sum(1 / (math.sqrt(q) + math.sqrt(q + 1)) for q in range(nn + 1)) - math.sqrt(nn + 1)) < 1e-9 for nn in range(0, 200)))
check("n5 2 : T_n exact (sympy, n=0..12)", all(sp.simplify(sum(1 / (sp.sqrt(q) + sp.sqrt(q + 1)) for q in range(nn + 1)) - sp.sqrt(nn + 1)) == 0 for nn in range(0, 13)))
check("n5 3 : 1 - 1/k^2 = (k-1)/k (k+1)/k", zero(1 - 1 / k**2 - (k - 1) / k * (k + 1) / k))
check("n5 3 : P_n = (n+1)/(2n)", all(math.prod(1 - Fr(1, q * q) for q in range(2, nn + 1)) == Fr(nn + 1, 2 * nn) for nn in range(2, 60)))
check("n5 3 : produits partiels 1/n et (n+1)/2", all(math.prod(Fr(q - 1, q) for q in range(2, nn + 1)) == Fr(1, nn) and math.prod(Fr(q + 1, q) for q in range(2, nn + 1)) == Fr(nn + 1, 2) for nn in range(2, 50)))
check("n5 3 : limite 1/2", sp.limit((n + 1) / (2 * n), n, sp.oo) == sp.Rational(1, 2))
check("n5 4 : décomposition, a = 1/2", zero(1 / (k * (k + 1) * (k + 2)) - sp.Rational(1, 2) * (1 / (k * (k + 1)) - 1 / ((k + 1) * (k + 2)))))
check("n5 4 : différence = 2/(k(k+1)(k+2))", zero(1 / (k * (k + 1)) - 1 / ((k + 1) * (k + 2)) - 2 / (k * (k + 1) * (k + 2))))
check("n5 4 : U_n", all(sum(Fr(1, q * (q + 1) * (q + 2)) for q in range(1, nn + 1)) == Fr(1, 4) - Fr(1, 2 * (nn + 1) * (nn + 2)) for nn in range(1, 60)))
check("n5 4 : étape (1/2)(1/2 - 1/((n+1)(n+2)))", zero(sp.Rational(1, 2) * (sp.Rational(1, 2) - 1 / ((n + 1) * (n + 2))) - (sp.Rational(1, 4) - 1 / (2 * (n + 1) * (n + 2)))))
check("n5 4 : limite 1/4, contrôle U_1 = 1/6", sp.limit(sp.Rational(1, 4) - 1 / (2 * (n + 1) * (n + 2)), n, sp.oo) == sp.Rational(1, 4) and Fr(1, 6) == Fr(1, 4) - Fr(1, 12))
check("n5 5 : 2 sin(x/2) cos(kx) = sin((2k+1)x/2) - sin((2k-1)x/2)", all(trig0(2 * sp.sin(x / 2) * sp.cos(q * x) - (sp.sin((2 * q + 1) * x / 2) - sp.sin((2 * q - 1) * x / 2))) for q in range(-3, 6)))
check("n5 5 : sin((1-2k)x/2) = -sin((2k-1)x/2)", trig0(sp.sin((1 - 2 * 3) * x / 2) + sp.sin((2 * 3 - 1) * x / 2)))
ok55 = True
for nn in range(0, 15):
    for xv in [q / 7 for q in range(-60, 61)]:
        if abs(math.sin(xv / 2)) < 1e-6:
            continue
        Cn = sum(math.cos(q * xv) for q in range(nn + 1))
        ok55 &= abs(Cn - (0.5 + math.sin((2 * nn + 1) * xv / 2) / (2 * math.sin(xv / 2)))) < 1e-9
        ok55 &= abs(Cn - math.sin((nn + 1) * xv / 2) * math.cos(nn * xv / 2) / math.sin(xv / 2)) < 1e-9
check("n5 5 : formule de C_n (et forme produit)", ok55)
check("n5 5 : x = 0 [2pi] → C_n = n+1", all(abs(sum(math.cos(q * 2 * math.pi * 3) for q in range(nn + 1)) - (nn + 1)) < 1e-9 for nn in range(20)))

# --- nouveau-6
tab = [[min(ii, jj) for jj in range(1, 5)] for ii in range(1, 5)]
check("n6 figure : tableau des min", tab == [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3], [1, 2, 3, 4]])
check("n6 1a : sommes des lignes 4, 7, 9, 10 ; A_4 = 30", [sum(r) for r in tab] == [4, 7, 9, 10] and sum(map(sum, tab)) == 30)
check("n6 1b : somme d'une ligne", all(sum(min(ii, jj) for jj in range(1, nn + 1)) == ii * (ii + 1) // 2 + (nn - ii) * ii for nn in range(1, 30) for ii in range(1, nn + 1)))
check("n6 1c : développement", zero(i * (i + 1) / 2 + (n - i) * i - ((n + sp.Rational(1, 2)) * i - i**2 / 2)))
check("n6 1c : (n+1/2) n(n+1)/2 = n(n+1)(2n+1)/4", zero((n + sp.Rational(1, 2)) * n * (n + 1) / 2 - n * (n + 1) * (2 * n + 1) / 4))
check("n6 1c : A_n = n(n+1)(2n+1)/6", all(sum(min(ii, jj) for ii in range(1, nn + 1) for jj in range(1, nn + 1)) == nn * (nn + 1) * (2 * nn + 1) // 6 for nn in range(1, 40)))
check("n6 1c : 1/4 - 1/12 = 1/6", Fr(1, 4) - Fr(1, 12) == Fr(1, 6))
check("n6 retenir : cases min >= k forment un carré de côté n-k+1", all(sum(1 for ii in range(1, nn + 1) for jj in range(1, nn + 1) if min(ii, jj) >= kk) == (nn - kk + 1) ** 2 for nn in range(1, 15) for kk in range(1, nn + 1)))
check("n6 2 : B_n", all(sum(ii * jj for ii in range(1, nn + 1) for jj in range(ii + 1, nn + 1)) == (nn - 1) * nn * (nn + 1) * (3 * nn + 2) // 24 for nn in range(1, 40)))
check("n6 2 : étapes", zero(n**2 * (n + 1) ** 2 / 4 - n * (n + 1) * (2 * n + 1) / 6 - n * (n + 1) * (3 * n * (n + 1) - 2 * (2 * n + 1)) / 12) and zero(3 * n**2 - n - 2 - (n - 1) * (3 * n + 2)))
check("n6 2 : 3n(n+1) - 2(2n+1) = 3n^2 - n - 2", zero(3 * n * (n + 1) - 2 * (2 * n + 1) - (3 * n**2 - n - 2)))
check("n6 2 : contrôle n=3 → 11", 1 * 2 + 1 * 3 + 2 * 3 == 11 == (2 * 3 * 4 * 11) // 24)
check("n6 3 : C_n = n", all(sum(Fr(1, jj) for kk in range(1, nn + 1) for jj in range(kk, nn + 1)) == nn for nn in range(1, 40)))
check("n6 3 figure : colonne j=4 : 4 termes 1/4", sum(Fr(1, 4) for kk in range(1, 5)) == 1)
check("n6 4 : D_n = 2^(n+1) - 1", all(sum(comb(jj, ii) for jj in range(nn + 1) for ii in range(jj + 1)) == 2 ** (nn + 1) - 1 for nn in range(0, 40)))

# --- nouveau-7
check("n7 1a : |2x-3| <= 5 → [-1,4]", sp.solveset(sp.Abs(2 * x - 3) <= 5, x, R) == sp.Interval(-1, 4))
check("n7 1a : |2x-3| = 2|x-3/2|", all(abs(2 * xx - 3) == 2 * abs(xx - Fr(3, 2)) for xx in GRILLE[::9]))
check("n7 1a : 3/2 ± 5/2", (Fr(3, 2) - Fr(5, 2), Fr(3, 2) + Fr(5, 2)) == (-1, 4))
check("n7 1b : |x+1| > 3", sp.solveset(sp.Abs(x + 1) > 3, x, R) == sp.Union(sp.Interval.open(-sp.oo, -4), sp.Interval.open(2, sp.oo)))
f7 = sp.Abs(x - 1) + sp.Abs(x + 2)
check("n7 2 : expressions par morceaux", all(abs(xx - 1) + abs(xx + 2) == (-2 * xx - 1 if xx <= -2 else (3 if xx <= 1 else 2 * xx + 1)) for xx in GRILLE))
check("n7 2 : S = [-3, 2]", sp.solveset(f7 <= 5, x, R) == sp.Interval(-3, 2))
check("n7 2 : interprétation : f = 3 + 2 d(x, [-2,1])", all(abs(xx - 1) + abs(xx + 2) == 3 + 2 * max(0, -2 - xx, xx - 1) for xx in GRILLE))
check("n7 3 : réduction", zero((2 * x - 1) / (x + 2) - (x - 1) - (-x**2 + x + 1) / (x + 2)))
S73 = sp.Union(sp.Interval.Lopen(-2, (1 - sp.sqrt(5)) / 2), sp.Interval(((1 + sp.sqrt(5)) / 2), sp.oo))
check("n7 3 : solutions", sp.solveset((2 * x - 1) / (x + 2) <= x - 1, x, R) == S73)
check("n7 3 : racines (1±sqrt5)/2 ≈ -0,62 ; 1,62 et > -2", abs(float((1 - sp.sqrt(5)) / 2) + 0.618) < 1e-3 and abs(float((1 + sp.sqrt(5)) / 2) - 1.618) < 1e-3 and float((1 - sp.sqrt(5)) / 2) > -2)
check("n7 3 : discriminant 5", (-1) ** 2 - 4 * 1 * (-1) == 5)
check("n7 3 : N(-2) = 5 > 0", (-2) ** 2 - (-2) - 1 == 5)
check("n7 3 : sur ]-oo,-2[, N > 0, D < 0, Q < 0", all(xx * xx - xx - 1 > 0 and xx + 2 < 0 for xx in GRILLE if xx < -2))
check("n7 3 : tableau de signes de Q = N/(x+2)", all(((xx * xx - xx - 1) / (xx + 2) >= 0) == (-2 < xx <= (1 - 5**0.5) / 2 or xx >= (1 + 5**0.5) / 2) for xx in GRILLE if xx != -2))
check("n7 4 : S = [-3, 1[", sp.solveset(sp.sqrt(x + 3) > x + 1, x, R) == sp.Interval.Ropen(-3, 1))
check("n7 4 : x^2 + x - 2 = (x+2)(x-1)", zero(x**2 + x - 2 - (x + 2) * (x - 1)) and zero((x + 1) ** 2 - (x + 3) - (x**2 + x - 2)))
check("n7 4 attention : carré sans précaution → ]-2,1[ ; x = -2,5 solution", sp.solveset(x + 3 > (x + 1) ** 2, x, R) == sp.Interval.open(-2, 1) and math.sqrt(0.5) > -1.5)
check("n7 5a : floor(x) + floor(-x)", all(floor(xx) + floor(-xx) == (0 if xx.denominator == 1 else -1) for xx in GRILLE))
check("n7 5b : floor(x) + floor(x + 1/2) = floor(2x)", all(floor(xx) + floor(xx + Fr(1, 2)) == floor(2 * xx) for xx in [Fr(q, 960) for q in range(-9600, 9601)]))
check("n7 5b : cas theta < 1/2 et theta >= 1/2", all((floor(xx + Fr(1, 2)), floor(2 * xx)) == ((floor(xx), 2 * floor(xx)) if xx - floor(xx) < Fr(1, 2) else (floor(xx) + 1, 2 * floor(xx) + 1)) for xx in GRILLE))

# --- nouveau-8
check("n8 1 : solutions dans [0, 2pi[ : pi/6, pi/2, 5pi/6, 3pi/2",
      equation_trig(sp.sin(2 * x) - sp.cos(x), 0, 2 * pi, [pi / 6, pi / 2, 5 * pi / 6, 3 * pi / 2]))
check("n8 1a : factorisation", trig0(sp.sin(2 * x) - sp.cos(x) - sp.cos(x) * (2 * sp.sin(x) - 1)))
check("n8 1b : famille pi/6 [2pi/3] → pi/6, 5pi/6, 3pi/2", [sp.simplify(pi / 6 + q * 2 * pi / 3) for q in range(3)] == [pi / 6, 5 * pi / 6, 3 * pi / 2])
check("n8 1b : pi - (pi/2 - x) = pi/2 + x", sp.simplify(pi - (pi / 2 - x) - (pi / 2 + x)) == 0)
check("n8 1 : les points vérifient l'équation", all(sp.simplify(sp.sin(2 * v) - sp.cos(v)) == 0 for v in (pi / 6, pi / 2, 5 * pi / 6, -pi / 2)))
check("n8 2 : solutions ±pi/3", equation_trig(2 * sp.sin(x) ** 2 - 3 * sp.cos(x), -pi, pi, [-pi / 3, pi / 3]))
check("n8 2 : 2c^2 + 3c - 2 = (2c-1)(c+2)", zero(2 * c**2 + 3 * c - 2 - (2 * c - 1) * (c + 2)))
check("n8 3 : sqrt3 cos x + sin x = 2 cos(x - pi/6)", trig0(sp.sqrt(3) * sp.cos(x) + sp.sin(x) - 2 * sp.cos(x - pi / 6)))
check("n8 3 : solutions 5pi/12 et -pi/12", equation_trig(sp.sqrt(3) * sp.cos(x) + sp.sin(x) - sp.sqrt(2), -pi, pi, [-pi / 12, 5 * pi / 12]))
check("n8 3 : pi/6 ± pi/4", (sp.simplify(pi / 6 + pi / 4), sp.simplify(pi / 6 - pi / 4)) == (5 * pi / 12, -pi / 12))
check("n8 3 retenir : image de sqrt3 cos + sin = [-2, 2]", abs(max(math.sqrt(3) * math.cos(v / 100) + math.sin(v / 100) for v in range(0, 629)) - 2) < 1e-3)
check("n8 4 : cos x >= -1/2 sur ]-pi,pi]",
      inequation_trig(lambda v: math.cos(v) >= -0.5, -math.pi + 1e-9, math.pi, lambda v: -2 * math.pi / 3 <= v <= 2 * math.pi / 3, [-2 * math.pi / 3, 2 * math.pi / 3]))
check("n8 4 : bornes ±2pi/3 solutions de cos x = -1/2", sp.cos(2 * pi / 3) == -sp.Rational(1, 2) and sp.cos(-2 * pi / 3) == -sp.Rational(1, 2))
check("n8 5 : 2s^2 + s - 1 = (2s-1)(s+1)", zero(2 * c**2 + c - 1 - (2 * c - 1) * (c + 1)))
check("n8 5 : [0, pi/6] ∪ [5pi/6, 2pi[",
      inequation_trig(lambda v: 2 * math.sin(v) ** 2 + math.sin(v) - 1 <= 0, 0, 2 * math.pi - 1e-9,
                      lambda v: v <= math.pi / 6 or v >= 5 * math.pi / 6, [math.pi / 6, 5 * math.pi / 6]))
check("n8 5 : bornes pi/6 et 5pi/6 : égalité", all(sp.simplify(2 * sp.sin(v) ** 2 + sp.sin(v) - 1) == 0 for v in (pi / 6, 5 * pi / 6)))

# --- nouveau-9
check("n9 1a : |x| <= (1+x^2)/2 (grille)", all(abs(xx) <= (1 + xx * xx) / 2 for xx in GRILLE))
check("n9 1a : (|x|-1)^2 = x^2 - 2|x| + 1", all((abs(xx) - 1) ** 2 == xx * xx - 2 * abs(xx) + 1 for xx in GRILLE[::5]))
check("n9 1a : égalité ssi |x| = 1", all((abs(xx) == (1 + xx * xx) / 2) == (abs(xx) == 1) for xx in GRILLE))
check("n9 1b : x/(1+x^2) dans [-1/2, 1/2]", all(Fr(-1, 2) <= xx / (1 + xx * xx) <= Fr(1, 2) for xx in GRILLE))
check("n9 1b : max 1/2 en 1, min -1/2 en -1", Fr(1, 2) == Fr(1, 1 + 1) and Fr(-1, 2) == Fr(-1, 1 + 1))
fq = x / (1 + x**2)
check("n9 1b : sympy : maximum et minimum", sp.maximum(fq, x, R) == sp.Rational(1, 2) and sp.minimum(fq, x, R) == -sp.Rational(1, 2))
bseq = {nn: (-1) ** nn + Fr(1, nn) for nn in range(1, 3001)}
check("n9 2a : b_n <= 3/2, max = b_2", max(bseq.values()) == Fr(3, 2) == bseq[2])
check("n9 2a : pairs <= 3/2, impairs <= 0", all(v <= Fr(3, 2) for q, v in bseq.items() if q % 2 == 0) and all(v <= 0 for q, v in bseq.items() if q % 2 == 1))
check("n9 2b : b_n > -1", all(v > -1 for v in bseq.values()))
check("n9 2b : b_{2p+1} < b_p pour tout p", all((-1) ** (2 * pp + 1) + Fr(1, 2 * pp + 1) < (-1) ** pp + Fr(1, pp) for pp in range(1, 2000)))
check("n9 figure : b_1 = 0, b_2 = 3/2", bseq[1] == 0 and bseq[2] == Fr(3, 2))
check("n9 3a : k(n+1-k) - n = (k-1)(n-k)", zero(k * (n + 1 - k) - n - (k - 1) * (n - k)))
check("n9 3a : ((n+1)/2)^2 - k(n+1-k) = (k-(n+1)/2)^2", zero(((n + 1) / 2) ** 2 - k * (n + 1 - k) - (k - (n + 1) / 2) ** 2))
check("n9 3a : n <= k(n+1-k) <= ((n+1)/2)^2", all(nn <= kk * (nn + 1 - kk) <= Fr(nn + 1, 2) ** 2 for nn in range(1, 60) for kk in range(1, nn + 1)))
check("n9 3b : (n!)^2 = prod k(n+1-k)", all(factorial(nn) ** 2 == math.prod(kk * (nn + 1 - kk) for kk in range(1, nn + 1)) for nn in range(1, 40)))
check("n9 3b : n^n <= (n!)^2 <= ((n+1)/2)^(2n)", all(nn**nn <= factorial(nn) ** 2 <= Fr(nn + 1, 2) ** (2 * nn) for nn in range(1, 60)))
check("n9 3b : n^(n/2) <= n! <= ((n+1)/2)^n", all(nn ** (nn / 2) <= factorial(nn) * (1 + 1e-12) and factorial(nn) <= ((nn + 1) / 2) ** nn * (1 + 1e-12) for nn in range(1, 60)))
check("n9 3 contrôle n=4 : 16 <= 24 <= 39,06", 4**2 == 16 and factorial(4) == 24 and abs(2.5**4 - 39.0625) < 1e-12)
hh = sp.sin(x) - x + x**3 / 6
kf = 1 - x**2 / 2 + x**4 / 24 - sp.cos(x)
check("n9 4a : h' = cos x - 1 + x^2/2", zero(sp.diff(hh, x) - (sp.cos(x) - 1 + x**2 / 2)))
check("n9 4b : k' = h", zero(sp.diff(kf, x) - hh))
check("n9 4 : h(0) = k(0) = 0, k paire", hh.subs(x, 0) == 0 and kf.subs(x, 0) == 0 and zero(kf.subs(x, -x) - kf))
xs9 = [q / 200 for q in range(0, 4001)]
check("n9 4a : sin x >= x - x^3/6 sur [0, 20]", all(math.sin(v) >= v - v**3 / 6 - 1e-15 for v in xs9))
check("n9 4b : cos x <= 1 - x^2/2 + x^4/24 sur [-20, 20]", all(math.cos(v) <= 1 - v**2 / 2 + v**4 / 24 + 1e-15 for v in xs9 + [-w for w in xs9]))
check("n9 4c : 0,099 83 <= sin(0,1) <= 0,1", 0.09983 <= 0.1 - 0.001 / 6 <= math.sin(0.1) <= 0.1)
check("n9 4c : 0,995 <= cos(0,1) <= 0,995 005", 0.995 <= math.cos(0.1) <= 0.995 + 0.0001 / 24 <= 0.995005)
check("n9 4c : amplitudes 1,7e-4 et 4,2e-6", abs(0.001 / 6 - 1.7e-4) < 5e-6 and abs(0.0001 / 24 - 4.2e-6) < 5e-8)

# --- nouveau-10
c, s = sp.cos(a), sp.sin(a)
check("n10 1 : cos 3a = 4c^3 - 3c", trig0(sp.cos(3 * a) - (4 * c**3 - 3 * c)))
check("n10 1 : sin 3a = 3s - 4s^3", trig0(sp.sin(3 * a) - (3 * s - 4 * s**3)))
check("n10 1 : étapes cos", trig0((2 * c**2 - 1) * c - 2 * s**2 * c - (4 * c**3 - 3 * c)))
check("n10 1 : étapes sin", trig0(2 * s * c**2 + (1 - 2 * s**2) * s - (3 * s - 4 * s**3)))
th = pi / 5
check("n10 2a : sin 3θ = sin 2θ", sp.simplify(sp.sin(3 * th) - sp.sin(2 * th)) == 0)
cc = sp.symbols("cc")
check("n10 2b : 3 - 4(1 - c^2) = 2c <=> 4c^2 - 2c - 1 = 0", zero(3 - 4 * (1 - cc**2) - 2 * cc - (4 * cc**2 - 2 * cc - 1)))
check("n10 2b : racines (1 ± sqrt5)/4", set(sp.solve(4 * cc**2 - 2 * cc - 1, cc)) == {(1 + sp.sqrt(5)) / 4, (1 - sp.sqrt(5)) / 4})
check("n10 2b : cos(pi/5) = (1+sqrt5)/4", sp.simplify(sp.cos(th) - (1 + sp.sqrt(5)) / 4) == 0 and float((1 - sp.sqrt(5)) / 4) < 0)
check("n10 2b : 4c^2 - 2c - 1 = 0 pour c = cos(pi/5)", sp.simplify(4 * sp.cos(th) ** 2 - 2 * sp.cos(th) - 1) == 0)
check("n10 2c : c^2 = (6 + 2sqrt5)/16", sp.expand(((1 + sp.sqrt(5)) / 4) ** 2 - (6 + 2 * sp.sqrt(5)) / 16) == 0)
check("n10 2c : cos(2pi/5) = (sqrt5 - 1)/4", sp.simplify(sp.cos(2 * th) - (sp.sqrt(5) - 1) / 4) == 0)
check("n10 2c : (2sqrt5 - 2)/8 = (sqrt5-1)/4", sp.simplify((2 * sp.sqrt(5) - 2) / 8 - (sp.sqrt(5) - 1) / 4) == 0)
check("n10 2c : différence 1/2, produit 1/4", sp.simplify(sp.cos(th) - sp.cos(2 * th) - sp.Rational(1, 2)) == 0 and sp.simplify(sp.cos(th) * sp.cos(2 * th) - sp.Rational(1, 4)) == 0)
check("n10 2c : cos(3pi/5) = -cos(2pi/5)", sp.simplify(sp.cos(3 * th) + sp.cos(2 * th)) == 0)
check("n10 2c : (1+sqrt5)(sqrt5-1)/16 = 1/4", sp.expand((1 + sp.sqrt(5)) * (sp.sqrt(5) - 1) / 16) == sp.Rational(1, 4))
check("n10 retenir : cos(pi/5) = phi/2, cos(4pi/5) = -cos(pi/5)", sp.simplify((1 + sp.sqrt(5)) / 4 - (1 + sp.sqrt(5)) / 2 / 2) == 0 and sp.simplify(sp.cos(4 * th) + sp.cos(th)) == 0)
ta = sp.Rational(1, 5)
t2a = 2 * ta / (1 - ta**2)
t4a = 2 * t2a / (1 - t2a**2)
check("n10 3 : 1 - tan^2 a = 24/25, tan 2a = 5/12", 1 - ta**2 == sp.Rational(24, 25) and t2a == sp.Rational(5, 12))
check("n10 3 : 1 - tan^2 2a = 119/144, tan 4a = 120/119", 1 - t2a**2 == sp.Rational(119, 144) and t4a == sp.Rational(120, 119))
check("n10 3 : tan(4a - pi/4) = 1/239", (t4a - 1) / (1 + t4a) == sp.Rational(1, 239))
aM = math.atan(1 / 5)
check("n10 3 : numérique tan(2a), tan(4a)", abs(math.tan(2 * aM) - 5 / 12) < 1e-12 and abs(math.tan(4 * aM) - 120 / 119) < 1e-12)
check("n10 3 : cos(x - pi/4) = sqrt2/2 cos x (1 + tan x)", trig0(sp.cos(x - pi / 4) - sp.sqrt(2) / 2 * sp.cos(x) * (1 + sp.tan(x))))
check("n10 4a : 0 < a < pi/4, 0 < 2a < pi/4, 0 < 4a < pi/2", 0 < aM < math.pi / 4 and 0 < 2 * aM < math.pi / 4 and 0 < 4 * aM < math.pi / 2)
check("n10 4b : formule de Machin", sp.simplify(4 * sp.atan(sp.Rational(1, 5)) - sp.atan(sp.Rational(1, 239)) - pi / 4) == 0 or abs(4 * aM - math.atan(1 / 239) - math.pi / 4) < 1e-15)
check("n10 4b : 4a - pi/4 dans ]-pi/4, pi/4[", -math.pi / 4 < 4 * aM - math.pi / 4 < math.pi / 4)
check("n10 figure : abscisses de A1 et A2", abs(math.cos(2 * math.pi / 5) - (math.sqrt(5) - 1) / 4) < 1e-12 and abs(math.cos(4 * math.pi / 5) + (1 + math.sqrt(5)) / 4) < 1e-12)

# --- nouveau-11
sol11 = sp.solve([m * X + Y + Z - 1, X + m * Y + Z - m, X + Y + m * Z - m**2], [X, Y, Z], dict=True)
check("n11 2 : solution générale", len(sol11) == 1 and sp.simplify(sol11[0][X] + (m + 1) / (m + 2)) == 0 and sp.simplify(sol11[0][Y] - 1 / (m + 2)) == 0 and sp.simplify(sol11[0][Z] - (m + 1) ** 2 / (m + 2)) == 0)
E1, E2, E3 = sp.Matrix([1, 1, m, m**2]), sp.Matrix([1, m, 1, m]), sp.Matrix([m, 1, 1, 1])
E2b, E3b = E2 - E1, E3 - m * E1
check("n11 1 : L2 - L1 = (0, m-1, 1-m | m - m^2)", [sp.expand(v) for v in E2b] == [0, m - 1, 1 - m, sp.expand(m - m**2)])
check("n11 1 : m - m^2 = -m(m-1)", zero(m - m**2 + m * (m - 1)))
check("n11 1 : L3 - mL1 = (0, 1-m, 1-m^2 | 1-m^3)", [sp.expand(v) for v in E3b] == [0, 1 - m, sp.expand(1 - m**2), sp.expand(1 - m**3)])
E3c = E3b + E2b
check("n11 1 : L3 + L2 : y éliminé, z : (1-m)(m+2), second membre (1-m)(1+m)^2", sp.expand(E3c[1]) == 0 and zero(E3c[2] - (1 - m) * (m + 2)) and zero(E3c[3] - (1 - m) * (1 + m) ** 2))
check("n11 1 : (1+m) - m^2(1+m) = (1-m)(1+m)^2", zero((1 + m) - m**2 * (1 + m) - (1 - m) * (1 + m) ** 2) and zero(1 - m**3 + m - m**2 - ((1 + m) - m**2 * (1 + m))))
check("n11 2 : y = ((m+1)^2 - m(m+2))/(m+2) = 1/(m+2)", zero((m + 1) ** 2 - m * (m + 2) - 1))
check("n11 2 : x = (m^2(m+2) - 1 - m(m+1)^2)/(m+2) = -(m+1)/(m+2)", zero(m**2 * (m + 2) - 1 - m * (m + 1) ** 2 + m + 1))
check("n11 2 : m = 0 → (-1/2, 1/2, 1/2)", sp.solve([Y + Z - 1, X + Z, X + Y], [X, Y, Z]) == {X: -sp.Rational(1, 2), Y: sp.Rational(1, 2), Z: sp.Rational(1, 2)})
check("n11 3 : m = 1 → plan x + y + z = 1", sp.solve([X + Y + Z - 1] * 3, [X, Y, Z], dict=True) == [{X: -Y - Z + 1}])
check("n11 3 : m = -2 → aucune solution, 0 = 3", sp.solve([-2 * X + Y + Z - 1, X - 2 * Y + Z + 2, X + Y - 2 * Z - 4], [X, Y, Z]) == [] and (1 - (-2)) * ((-2) + 1) ** 2 == 3)
P1, P2, P3 = -2 * X + Y + Z - 1, X - 2 * Y + Z + 2, X + Y - 2 * Z - 4
check("n11 4b : D12 = (t, t+1, t)", all(sp.simplify(e.subs({X: t, Y: t + 1, Z: t})) == 0 for e in (P1, P2)) and sp.simplify(P3.subs({X: t, Y: t + 1, Z: t})) != 0)
check("n11 4b : D13 = (t, t+2, t-1)", all(sp.simplify(e.subs({X: t, Y: t + 2, Z: t - 1})) == 0 for e in (P1, P3)) and sp.simplify(P2.subs({X: t, Y: t + 2, Z: t - 1})) != 0)
check("n11 4b : D23 = (t, t, t-2)", all(sp.simplify(e.subs({X: t, Y: t, Z: t - 2})) == 0 for e in (P2, P3)) and sp.simplify(P1.subs({X: t, Y: t, Z: t - 2})) != 0)
check("n11 4b : différences des équations", sp.expand(P1 - P2) == -3 * X + 3 * Y - 3 and sp.expand(P1 - P3) == -3 * X + 3 * Z + 3 and sp.expand(P2 - P3) == -3 * Y + 3 * Z + 6)
check("n11 4b : normales orthogonales à (1,1,1)", all(sum(v) == 0 for v in ((-2, 1, 1), (1, -2, 1), (1, 1, -2))))
check("n11 4b : plans non parallèles deux à deux", all(sp.Matrix(p_).cross(sp.Matrix(q_)) != sp.zeros(3, 1) for p_, q_ in itertools.combinations(((-2, 1, 1), (1, -2, 1), (1, 1, -2)), 2)))

# --- nouveau-12
g = sp.tan(t / 2)
check("n12 1 : g' = (1 + tan^2(t/2))/2", trig0(sp.diff(g, t) - (1 + sp.tan(t / 2) ** 2) / 2))
check("n12 1 : limites ±oo", sp.limit(g, t, pi, dir="-") == sp.oo and sp.limit(g, t, -pi, dir="+") == -sp.oo)
check("n12 1 : g(0) = 0, g(±pi/2) = ±1", g.subs(t, 0) == 0 and g.subs(t, pi / 2) == 1 and g.subs(t, -pi / 2) == -1)
xM = (1 - u**2) / (1 + u**2)
yM = 2 * u / (1 + u**2)
check("n12 3 : M_u sur le cercle", zero(xM**2 + yM**2 - 1))
check("n12 3 : M_u sur D_u", zero(yM - u * (xM + 1)))
check("n12 3 : factorisation de l'équation", zero(x**2 + u**2 * (x + 1) ** 2 - 1 - (x + 1) * ((x - 1) + u**2 * (x + 1))))
check("n12 3 : (x-1) + u^2(x+1) = 0 <=> (1+u^2)x = 1 - u^2", zero((x - 1) + u**2 * (x + 1) - ((1 + u**2) * x - (1 - u**2))))
check("n12 3 : M_u != A", sp.solve(sp.Eq(xM, -1), u) == [])
check("n12 3 : x + 1 = 2/(1+u^2)", zero(xM + 1 - 2 / (1 + u**2)))
check("n12 4a : M_{tan(t/2)} = M(t)", trig0(xM.subs(u, sp.tan(t / 2)) - sp.cos(t)) and trig0(yM.subs(u, sp.tan(t / 2)) - sp.sin(t)))
check("n12 4b : réciproque y/(x+1) = u", zero(yM / (xM + 1) - u))
check("n12 4b : M(pi) = A", (sp.cos(pi), sp.sin(pi)) == (-1, 0))
check("n12 retenir : tan(t/2) = sin t/(1 + cos t)", trig0(sp.tan(t / 2) - sp.sin(t) / (1 + sp.cos(t))))
pq = sp.symbols("pq qq", integer=True)
P_, Q_ = pq
check("n12 5b : (q^2-p^2)^2 + (2pq)^2 = (q^2+p^2)^2", zero((Q_**2 - P_**2) ** 2 + (2 * P_ * Q_) ** 2 - (Q_**2 + P_**2) ** 2))
check("n12 5b : M_{p/q} = (a/c, b/c)", zero(xM.subs(u, P_ / Q_) - (Q_**2 - P_**2) / (Q_**2 + P_**2)) and zero(yM.subs(u, P_ / Q_) - 2 * P_ * Q_ / (Q_**2 + P_**2)))
trip = [((1, 2), (3, 4, 5)), ((2, 3), (5, 12, 13)), ((1, 4), (15, 8, 17))]
check("n12 5c : triplets (3,4,5), (5,12,13), (15,8,17)", all((qq * qq - pp * pp, 2 * pp * qq, qq * qq + pp * pp) == tr and tr[0] ** 2 + tr[1] ** 2 == tr[2] ** 2 for (pp, qq), tr in trip))
check("n12 5a : u rationnel → M_u rationnel (exemples exacts)", all(isinstance(Fr(1) - Fr(q, 7) ** 2, Fr) and ((1 - Fr(q, 7) ** 2) / (1 + Fr(q, 7) ** 2)) ** 2 + (2 * Fr(q, 7) / (1 + Fr(q, 7) ** 2)) ** 2 == 1 for q in range(-30, 31)))
# formule d'Euclide : tout triplet primitif provient de (q^2-p^2, 2pq, q^2+p^2) (contrôle exhaustif c <= 300)
prim = {(aa, bb, cc_) for cc_ in range(1, 301) for aa in range(1, cc_) for bb in range(aa, cc_) if aa * aa + bb * bb == cc_ * cc_ and math.gcd(aa, bb) == 1}
gen = set()
for qq in range(2, 20):
    for pp in range(1, qq):
        A_, B_, Cc = qq * qq - pp * pp, 2 * pp * qq, qq * qq + pp * pp
        gg = math.gcd(A_, B_)
        A_, B_, Cc = A_ // gg, B_ // gg, Cc // gg
        gen.add((min(A_, B_), max(A_, B_), Cc))
check("n12 retenir : triplets primitifs (c <= 300) obtenus par la formule", prim <= gen)
# figure n12 : u = 0,6, t = 2 arctan(0,6)
T12 = 2 * math.atan(0.6)
check("n12 figure : M_u = M(t) pour u = 0,6", abs((1 - 0.36) / 1.36 - math.cos(T12)) < 1e-12 and abs(1.2 / 1.36 - math.sin(T12)) < 1e-12)

# ======================================================================= FIGURES (cours)
check("figure valeurs usuelles : sqrt2/2 et sqrt3/2 distincts", abs(math.sqrt(2) / 2 - math.sqrt(3) / 2) > 0.15)
check("figure inéquation : cos(pi/6) = sqrt3/2 (abscisse des points)", abs(math.cos(math.pi / 6) - math.sqrt(3) / 2) < 1e-15)
check("figure cos x = cos a : M(-a) symétrique", abs(math.cos(-0.95) - math.cos(0.95)) < 1e-15)
check("figure courbe tan : bornes des branches |tan| <= 3,3", abs(math.tan(1.277)) < 3.31 and abs(math.tan(-4.418 + math.pi)) < 3.31)

# ======================================================================= bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
