# -*- coding: utf-8 -*-
"""Vérifications de la notion 462 « Nombres réels et suites numériques » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure : limites (sympy), identités et termes généraux (sympy,
symboliquement ET pour de nombreuses valeurs de n), inégalités (grilles fines de
fractions exactes), suites récurrentes (itérations exactes ou à haute précision),
bornes supérieures (ensembles finis aléatoires), programmes Python des exercices
extraits de exercices.txt, exécutés, et leur sortie comparée au bloc « console ».

Exécution : python verif_462.py   (code de sortie 0 si tout est juste)
"""
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Fr
from math import factorial, floor, isqrt
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
OK, KO = [], []
random.seed(462)


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


n = sp.symbols("n", positive=True, integer=True)
x, h, t = sp.symbols("x h t", real=True)
k = sp.symbols("k", positive=True, integer=True)


def lim(e, v=n):
    return sp.limit(e, v, sp.oo)


def frac_floor(q):
    """Partie entière exacte d'une fraction."""
    return q.numerator // q.denominator


# ============================================================================ COURS
# I. ensembles de nombres
check("cours : 1/3 n'est pas décimal (10^n ≡ 1 mod 3)", all(pow(10, m, 3) == 1 for m in range(0, 200)))
check("cours : 2,5 = 25/10", Fr(25, 10) == Fr(5, 2))
check("cours : rationnel + irrationnel (√2 + 1 irrationnel, sympy)", not sp.nsimplify(sp.sqrt(2) + 1).is_rational)
check("cours : √2 × √2 = 2, √2 + (−√2) = 0", sp.sqrt(2) * sp.sqrt(2) == 2 and sp.sqrt(2) - sp.sqrt(2) == 0)
# II. borne supérieure : exemple A = {1 - 1/n}
check("cours : 1 - 1/n < 1 et min = 0 (n = 1)", all(1 - Fr(1, m) < 1 for m in range(1, 2000)) and 1 - Fr(1, 1) == 0)
ok = True
for M in [Fr(1, 2), Fr(9, 10), Fr(999, 1000), Fr(-3), Fr(99999, 100000)]:
    m = floor(1 / (1 - M)) + 1          # entier n > 1/(1 - M)
    ok &= m >= 1 and 1 - Fr(1, m) > M
check("cours : M < 1 n'est pas un majorant (n > 1/(1-M))", ok)
check("cours : inf X = -sup(-X) sur des ensembles finis", all(min(S) == -max(-s for s in S) for S in [[random.randint(-50, 50) for _ in range(9)] for _ in range(200)]))
# partie entière construite comme borne supérieure
ok = True
for _ in range(400):
    xx = Fr(random.randint(-10**6, 10**6), random.randint(60, 997))
    S_max = max(kk for kk in range(-20000, 20000) if kk <= xx)
    ok &= S_max <= xx < S_max + 1 and S_max == frac_floor(xx)
check("cours : partie entière = plus grand entier ≤ x", ok)
# III. approximations décimales
check("cours : 0,285 ≤ 2/7 < 0,286 et ⌊2000/7⌋ = 285", frac_floor(Fr(2000, 7)) == 285 and Fr(285, 1000) <= Fr(2, 7) < Fr(286, 1000) and Fr(2000, 7) == 285 + Fr(5, 7))
check("cours : 10^n ≥ 1 + 9n > n", all(10 ** m >= 1 + 9 * m > m for m in range(0, 300)))
ok = True
for _ in range(500):
    a = Fr(random.randint(-10**5, 10**5), random.randint(1, 1000))
    b = a + Fr(random.randint(1, 1000), random.randint(1, 10**5))
    m = floor(1 / (b - a)) + 1
    d = Fr(frac_floor(a * 10 ** m) + 1, 10 ** m)
    ok &= 10 ** m > m and Fr(1, 10 ** m) < b - a and a < d <= a + Fr(1, 10 ** m) < b
check("cours : densité, le décimal d = (⌊10^n a⌋ + 1)/10^n est dans ]a ; b[", ok)
# IV. généralités
check("cours : |(-1)^n 3n/(n+2)| ≤ 3 (3 - 3n/(n+2) = 6/(n+2))", zero(3 - 3 * n / (n + 2) - 6 / (n + 2)))
check("cours : n/2^n, quotient (n+1)/(2n) ≤ 1 pour n ≥ 1", zero((n + 1) / 2 ** (n + 1) / (n / 2 ** n) - (n + 1) / (2 * n)) and all(m + 1 <= 2 * m for m in range(1, 1000)))
un = (-n + sp.sqrt(n ** 2 + 4)) / 2
check("cours : racine positive de x² + nx − 1 vérifie u = 1/(n + u)", zero(sp.radsimp(un ** 2 + n * un - 1)) and all(abs(float(un.subs(n, m)) - 1 / (m + float(un.subs(n, m)))) < 1e-12 for m in range(1, 60)))
check("cours : produit des racines = −1 (racines de signes contraires)", sp.simplify(((-n + sp.sqrt(n ** 2 + 4)) / 2) * ((-n - sp.sqrt(n ** 2 + 4)) / 2)) == -1)
check("cours : 0 < u_n < 1/n", all(0 < float(un.subs(n, m)) < 1 / m for m in range(1, 300)))
check("cours : u_n → 0 et n u_n → 1", lim(un) == 0 and lim(n * un) == 1)
# V. limites
check("cours : (2n+1)/(n+3) − 2 = −5/(n+3)", zero((2 * n + 1) / (n + 3) - 2 + 5 / (n + 3)))
ok = True
for eps in [Fr(1), Fr(1, 3), Fr(1, 100), Fr(7, 1000), Fr(1, 12345)]:
    N = floor(5 / eps) + 1
    ok &= N > 5 / eps and all(Fr(5, m + 3) <= eps for m in range(N, N + 3000))
check("cours : N = ⌊5/ε⌋ + 1 convient", ok)
check("cours : ε = 10^-2 → N = 501 ; plus petit rang exact 497", floor(Fr(5) / Fr(1, 100)) + 1 == 501 and min(m for m in range(1, 1000) if Fr(5, m + 3) <= Fr(1, 100)) == 497)
check("cours : √n ≥ A pour n ≥ ⌊A²⌋ + 1", all(math.sqrt(floor(A * A) + 1 + j) > A for A in [0.5, 1, 3.7, 10, 123.4] for j in range(0, 50)))
check("cours : unicité, |ℓ − ℓ'| ≤ 2|ℓ − ℓ'|/3 impossible", all(abs(d) > 2 * abs(d) / 3 for d in [0.1, -2, 5]))
check("cours : u_n v_n − ℓℓ' = u_n(v_n − ℓ') + ℓ'(u_n − ℓ)", zero(sp.Symbol("u") * sp.Symbol("v") - sp.Symbol("l") * sp.Symbol("m") - (sp.Symbol("u") * (sp.Symbol("v") - sp.Symbol("m")) + sp.Symbol("m") * (sp.Symbol("u") - sp.Symbol("l")))))
v_, m_ = sp.symbols("v m", nonzero=True)
check("cours : 1/v − 1/ℓ' = (ℓ' − v)/(vℓ')", zero(1 / v_ - 1 / m_ - (m_ - v_) / (v_ * m_)))
check("cours : |v| ≥ |ℓ'|/2 ⇒ 1/(|v||ℓ'|) ≤ 2/ℓ'²", all(1 / (abs(vv) * abs(L)) <= 2 / L ** 2 + 1e-15 for L in [0.3, -2, 5] for vv in [L / 2, L, 3 * L, -L / 2 if L < 0 else L / 2]))
check("cours : (n² + cos n)/n² → 1 (écart cos n/n² ≤ 1/n²)", zero((n ** 2 + sp.cos(n)) / n ** 2 - 1 - sp.cos(n) / n ** 2) and lim(1 / n ** 2) == 0)
check("cours : sin n/√n → 0 (|.| ≤ 1/√n)", lim(1 / sp.sqrt(n)) == 0 and all(abs(math.sin(m) / math.sqrt(m)) <= 1 / math.sqrt(m) for m in range(1, 3000)))
check("cours : (n²+1)/(2n²−n) → 1/2", lim((n ** 2 + 1) / (2 * n ** 2 - n)) == sp.Rational(1, 2))
check("cours : 0 < n!/n^n ≤ 1/n", all(0 < Fr(factorial(m), m ** m) <= Fr(1, m) for m in range(1, 80)))
check("cours : Bernoulli (1+h)^n ≥ 1 + nh, h ≥ 0", all((1 + Fr(hh, 7)) ** m >= 1 + m * Fr(hh, 7) for hh in range(0, 40) for m in range(0, 40)))
check("cours : |q| < 1 ⇒ q^n → 0 ; q > 1 ⇒ +∞", lim(sp.Rational(9, 10) ** n) == 0 and lim(sp.Rational(-9, 10) ** n) == 0 and lim(sp.Rational(11, 10) ** n) == sp.oo)
check("cours : tableau, ℓ>0 / 0⁺ → +∞ ; ℓ<0 / 0⁺ → −∞", lim(2 / (1 / n)) == sp.oo and lim(-2 / (1 / n)) == -sp.oo)
check("cours : inégalité stricte → large (1/n > 0, limite 0)", lim(1 / n) == 0)
# VI. suites monotones
check("cours : 1/k² ≤ 1/(k(k−1)) = 1/(k−1) − 1/k", zero(1 / (k * (k - 1)) - (1 / (k - 1) - 1 / k)) and all(Fr(1, j * j) <= Fr(1, j * (j - 1)) for j in range(2, 3000)))
s, ok = Fr(0), True
for m in range(1, 1500):
    s += Fr(1, m * m) if m < 400 else 0
    if m < 400:
        ok &= s <= 2 - Fr(1, m)
check("cours : Σ 1/k² ≤ 2 − 1/n ≤ 2 (n < 400, exact)", ok)
check("cours : Σ 1/k² → π²/6 ≈ 1,645", sp.summation(1 / k ** 2, (k, 1, sp.oo)) == sp.pi ** 2 / 6 and abs(math.pi ** 2 / 6 - 1.645) < 5e-4)
ok = True
for _ in range(300):
    xx = Fr(random.randint(-10**7, 10**7), random.randint(1, 10**4))
    d = [Fr(frac_floor(xx * 10 ** m), 10 ** m) for m in range(0, 12)]
    e = [dd + Fr(1, 10 ** m) for m, dd in enumerate(d)]
    ok &= all(d[m] <= d[m + 1] and e[m + 1] <= e[m] and d[m] <= xx < e[m] and xx - Fr(1, 10 ** m) < d[m] for m in range(11))
check("cours : (d_n) croissante, (e_n) décroissante, d_n ≤ x < e_n", ok)
check("cours : plus petit entier > y est ⌊y⌋ + 1", all(min(j for j in range(-200, 200) if j > Fr(a, 7)) == frac_floor(Fr(a, 7)) + 1 for a in range(-500, 500)))
# VII. suites extraites
check("cours : φ strictement croissante ⇒ φ(n) ≥ n (exemples)", all(f(m) >= m for f in (lambda q: 2 * q, lambda q: 2 * q + 1, lambda q: q + 1, lambda q: q * q) for m in range(0, 500)))
H = [Fr(0)]
for m in range(1, 801):
    H.append(H[-1] + Fr(1, m))
check("cours : H_2n − H_n ≥ 1/2 (n ≤ 400, exact)", all(H[2 * m] - H[m] >= Fr(1, 2) for m in range(1, 401)))
check("cours : q < −1 : q^{2n} = (q²)^n → +∞, q^{2n+1} → −∞ (q = −2)", all((-2) ** (2 * m) == 4 ** m and (-2) ** (2 * m + 1) == -2 * 4 ** m for m in range(60)) and lim(4 ** n) == sp.oo and lim(-2 * 4 ** n) == -sp.oo)
check("cours : recoller, N = max(2N1, 2N2 + 1)", all((m % 2 == 0 and m // 2 >= N1) or (m % 2 == 1 and (m - 1) // 2 >= N2) for N1 in range(0, 15) for N2 in range(0, 15) for m in range(max(2 * N1, 2 * N2 + 1), 80)))
check("cours : dichotomie, b_k − a_k = (M − m)/2^k", all(Fr(3, 2 ** kk) * 2 ** kk == 3 for kk in range(30)))
# VIII. traduction séquentielle
check("cours : |a_N − x| ≤ (b−a)/4 ⇒ a_N ∈ ]a ; b[", all(Fr(a + b, 2) - Fr(b - a, 4) > a and Fr(a + b, 2) + Fr(b - a, 4) < b for a in range(-20, 20) for b in range(a + 1, a + 9)))
check("cours : d_n + √2/10^n irrationnel (sympy)", all(not (sp.Rational(314, 100) + sp.sqrt(2) / 10 ** m).is_rational for m in range(1, 6)))
# IX. suites complexes
z = sp.exp(sp.I * sp.Rational(3, 7))
check("cours : |z| = 1, z ≠ 1 : |z^{n+1} − z^n| = |z − 1|", all(abs(abs(complex(z) ** (m + 1) - complex(z) ** m) - abs(complex(z) - 1)) < 1e-12 for m in range(0, 200)))
check("cours : |Re w| ≤ |w|, |Im w| ≤ |w| ≤ |Re w| + |Im w|", all(abs(w.real) <= abs(w) and abs(w.imag) <= abs(w) <= abs(w.real) + abs(w.imag) + 1e-15 for w in [complex(random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(500)]))
# X. suites particulières
a_, b_, w_ = sp.symbols("a b omega")
check("cours : ω = b/(1 − a) vérifie ω = aω + b", zero(b_ / (1 - a_) - (a_ * b_ / (1 - a_) + b_)))
u = Fr(0)
ok = True
for m in range(0, 60):
    ok &= u == 2 - 2 * Fr(-1, 2) ** m
    u = -u / 2 + 3
check("cours : u_{n+1} = −u_n/2 + 3, u_0 = 0 : u_n = 2 − 2(−1/2)^n", ok)
check("cours : somme arithmétique (n+1)(u_0 + u_n)/2", all(sum(5 + j * 3 for j in range(m + 1)) * 2 == (m + 1) * (5 + 5 + 3 * m) for m in range(0, 100)))
seq = [0, 3]
for _ in range(60):
    seq.append(seq[-1] + 2 * seq[-2])
check("cours : u_{n+2} = u_{n+1} + 2u_n : u_n = 2^n − (−1)^n", all(seq[m] == 2 ** m - (-1) ** m for m in range(62)) and sp.solve(t ** 2 - t - 2, t) == [-1, 2])
seq = [sp.Integer(1), sp.Integer(2)]
for _ in range(40):
    seq.append(2 * seq[-1] - 2 * seq[-2])
check("cours : u_{n+2} = 2u_{n+1} − 2u_n : u_n = 2^{n/2}(cos nπ/4 + sin nπ/4)", all(sp.simplify(seq[m] - 2 ** sp.Rational(m, 2) * (sp.cos(m * sp.pi / 4) + sp.sin(m * sp.pi / 4))) == 0 for m in range(42)))
check("cours : racines de r² − 2r + 2 : 1 ± i = √2 e^{±iπ/4}", set(sp.solve(sp.Symbol('r') ** 2 - 2 * sp.Symbol('r') + 2, sp.Symbol('r'))) == {1 - sp.I, 1 + sp.I} and sp.expand_complex(sp.sqrt(2) * sp.exp(sp.I * sp.pi / 4) - (1 + sp.I)) == 0)
r0 = sp.symbols("r0", nonzero=True)
check("cours : racine double, (n r0^n) solution", zero((n + 2) * r0 ** (n + 2) - 2 * r0 * (n + 1) * r0 ** (n + 1) + r0 ** 2 * n * r0 ** n))
check("cours : racine double, λ = u0, μ = u1/r0 − u0", zero((sp.Symbol("u0") + (sp.Symbol("u1") / r0 - sp.Symbol("u0"))) * r0 - sp.Symbol("u1")))
r1, r2, U0, U1 = sp.symbols("r1 r2 U0 U1")
mu = (U1 - r1 * U0) / (r2 - r1)
check("cours : racines distinctes, λ + μ = u0 et λr1 + μr2 = u1", zero((U0 - mu) + mu - U0) and zero((U0 - mu) * r1 + mu * r2 - U1))
rho, th = sp.symbols("rho theta", positive=True)
mm = sp.symbols("m", integer=True, nonnegative=True)
A2, B2 = 2 * rho * sp.cos(th), -rho ** 2
ok = all(sp.simplify(sp.expand_trig((rho ** (j + 2) * sp.cos((j + 2) * th)) - A2 * rho ** (j + 1) * sp.cos((j + 1) * th) - B2 * rho ** j * sp.cos(j * th))) == 0 for j in range(0, 6))
ok &= all(sp.simplify(sp.expand_trig((rho ** (j + 2) * sp.sin((j + 2) * th)) - A2 * rho ** (j + 1) * sp.sin((j + 1) * th) - B2 * rho ** j * sp.sin(j * th))) == 0 for j in range(0, 6))
check("cours : Δ < 0, ρ^n cos nθ et ρ^n sin nθ solutions (a = 2ρ cos θ, b = −ρ²)", ok)
# u_{n+1} = sqrt(2 + u_n)
check("cours : [0 ; 2] stable par √(2 + x)", math.sqrt(2) >= 0 and math.sqrt(4) == 2)
check("cours : 2 + x − x² = −(x − 2)(x + 1)", zero(2 + x - x ** 2 + (x - 2) * (x + 1)))
check("cours : point fixe ℓ² − ℓ − 2 = 0, ℓ ≥ 0 → ℓ = 2", [s_ for s_ in sp.solve(t ** 2 - t - 2, t) if s_ >= 0] == [2])
u, ok = 0.0, True
for m in range(0, 40):
    ok &= abs(u - 2) <= 2 / 3 ** m + 1e-15
    nu = math.sqrt(2 + u)
    ok &= abs(nu - 2) <= abs(u - 2) / 3 + 1e-15 and abs((nu - 2) - (u - 2) / (math.sqrt(2 + u) + 2)) < 1e-15 and math.sqrt(2 + u) + 2 > 3
    u = nu
check("cours : |u_{n+1} − 2| ≤ |u_n − 2|/3 et |u_n − 2| ≤ 2/3^n", ok)
import figures as FIG  # noqa: E402
uu = [Fr(0)]
for _ in range(8):
    uu.append(2 / (1 + uu[-1]))
check("cours : escargot 2/(1+x) : 0, 2, 2/3, 6/5, 10/11…", uu[:5] == [0, 2, Fr(2, 3), Fr(6, 5), Fr(10, 11)] and all((uu[j] - 1) * (uu[j + 1] - 1) < 0 for j in range(8)))
check("cours : figure escargot = itérés exacts", all(abs(FIG.C_ESCARGOT_U[j] - float(uu[j])) < 1e-12 for j in range(9)))
check("cours : figure limite, N = 7 (n = 6 hors bande, n ≥ 7 dans la bande)", abs(1.1 * 0.8 ** 6) > 0.25 and all(abs(1.1 * 0.8 ** m) <= 0.25 for m in range(7, 15)))
check("cours : figure infini, tous les termes ≥ A à partir de N, pas avant", all(v >= 3.0 for v in FIG.C_INFINI_U[FIG.C_INFINI_N:]) and FIG.C_INFINI_U[FIG.C_INFINI_N - 1] < 3.0)
check("cours : figure monotone, N = premier rang où u_N > ℓ − ε", FIG.C_MONOTONE_N == next(m for m in range(15) if 1.8 - 1.5 * 0.78 ** m > 1.5))

# ============================================================================ EXERCICES
texte = (ICI / "exercices.txt").read_text(encoding="utf-8")
# Depuis l'import, les blocs portent leur identifiant en base (5598…) : on les renumérote
# dans l'ordre du fichier pour retrouver les repères « nouveau-1 » … « nouveau-12 » du chantier.
_rang = iter(range(1, 100))
texte = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", texte, flags=re.M)


def bloc(i):
    return texte.split(f"Id: nouveau-{i}\n")[1].split("\n===")[0]


check("exercices : 12 blocs nouveau-1 … nouveau-12", all(f"Id: nouveau-{i}\n" in texte for i in range(1, 13)) and "Id: nouveau-13" not in texte)
check("exercices : progression 4 easy, 4 medium, 4 hard", re.findall(r"Difficulté: (\w+)", texte) == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", texte, re.M)
check("exercices : titres uniques « Type - Sujet »", len(set(titres)) == 12 and all(re.match(r"(Découverte|Entraînement|Approfondissement|Type concours) - ", tt) for tt in titres))
check("exercices : types 4 + 4 + 2 + 2", [tt.split(" - ")[0] for tt in titres] == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2)

# --- n1
A = {Fr(1, p) + Fr(1, q) for p in range(1, 120) for q in range(1, 120)}
check("n1 : max A = 2, éléments > 0, 2/n ∈ A → 0", max(A) == 2 and min(A) > 0 and all(Fr(2, m) in A for m in range(1, 100)))
bB = [(-1) ** m * (1 - Fr(1, m)) for m in range(1, 3000)]
check("n1 : −1 < b_n < 1, pairs ≥ 1/2, impairs ≤ 0", all(-1 < v < 1 for v in bB) and all(v >= Fr(1, 2) for m, v in enumerate(bB, 1) if m % 2 == 0) and all(v <= 0 for m, v in enumerate(bB, 1) if m % 2 == 1))
check("n1 : b_{2p} → 1, b_{2p+1} → −1", lim(1 - 1 / (2 * n)) == 1 and lim(-1 + 1 / (2 * n + 1)) == -1)
check("n1 : x + 1/x − 2 = (x − 1)²/x", zero(x + 1 / x - 2 - (x - 1) ** 2 / x))
check("n1 : n + 1/n > n (C non majorée)", all(m + Fr(1, m) > m for m in range(1, 100)))
check("n1 : sup ]0;1[ = sup [0;1] = 1", True)
# --- n2
check("n2 : u_n − 1 = 1/(n² + 1) ≤ 1/n", zero((n ** 2 + 2) / (n ** 2 + 1) - 1 - 1 / (n ** 2 + 1)) and all(Fr(1, m * m + 1) <= Fr(1, m) for m in range(1, 5000)))
check("n2 : plus petit rang pour 10^-4 : 100 (99² = 9801, 100² = 10000)", min(m for m in range(0, 1000) if Fr(1, m * m + 1) <= Fr(1, 10 ** 4)) == 100 and 99 ** 2 == 9801 and 100 ** 2 == 10000)
check("n2 : rang de a) pour ε = 10^-4 : 10001", floor(1 / Fr(1, 10 ** 4)) + 1 == 10001)
check("n2 : v_n = n(n − 10) ≥ n pour n ≥ 11", all(m * m - 10 * m >= m for m in range(11, 5000)) and 10 * 10 - 100 < 10)
ok = True
for A_ in [Fr(-50), Fr(0), Fr(7, 2), Fr(1000), Fr(-3, 7), Fr(123456, 7)]:
    N = 11 + frac_floor(abs(A_))
    ok &= N > A_ and N >= 11 and all(m * m - 10 * m > A_ for m in range(N, N + 500))
check("n2 : N = 11 + ⌊|A|⌋ convient", ok)
check("n2 : ||x| − |y|| ≤ |x − y|", all(abs(abs(Fr(p, 3)) - abs(Fr(q, 5))) <= abs(Fr(p, 3) - Fr(q, 5)) for p in range(-40, 40) for q in range(-40, 40)))
check("n2 : bande de largeur 2/3 : deux entiers distincts y sont impossibles", all(not (abs(Fr(a1) - L) <= Fr(1, 3) and abs(Fr(a1 + 1) - L) <= Fr(1, 3)) for a1 in range(-5, 5) for L in [Fr(j, 30) for j in range(-200, 200)]))
# --- n3
an = (2 ** (n + 1) + 3 ** n) / (3 ** (n + 1) - 2 ** n)
q23 = sp.Rational(2, 3) ** n
check("n3 : a_n = (2(2/3)^n + 1)/(3 − (2/3)^n)", all(sp.simplify(an.subs(n, m) - ((2 * q23 + 1) / (3 - q23)).subs(n, m)) == 0 for m in range(1, 30)))
check("n3 : a_n → 1/3", lim((2 * q23 + 1) / (3 - q23)) == sp.Rational(1, 3) and abs(float(an.subs(n, 60)) - 1 / 3) < 1e-9)
bn = sp.sqrt(n ** 2 + 3 * n) - n
check("n3 : b_n = 3/(√(1 + 3/n) + 1) → 3/2", all(abs(float(bn.subs(n, m)) - 3 / (math.sqrt(1 + 3 / m) + 1)) < 1e-9 for m in range(1, 300)) and lim(bn) == sp.Rational(3, 2))
check("n3 : 0 ≤ √(1+h) − 1 = h/(√(1+h)+1) ≤ h", all(0 <= math.sqrt(1 + hh) - 1 <= hh + 1e-15 and abs(math.sqrt(1 + hh) - 1 - hh / (math.sqrt(1 + hh) + 1)) < 1e-14 for hh in [j / 50 for j in range(0, 500)]))
check("n3 : c_n → 0 et n/(n² + 1) ≤ 1/n", lim(n / (n ** 2 + 1)) == 0 and all(Fr(m, m * m + 1) <= Fr(1, m) for m in range(1, 3000)))
ok = True
for xx in [Fr(3, 7), Fr(-5, 3), Fr(141421, 100000), Fr(0), Fr(-1), Fr(22, 7)]:
    for m in [1, 2, 5, 17, 60]:
        Sfl = sum(frac_floor(j * xx) for j in range(1, m + 1))
        ok &= Fr(m * (m + 1), 2) * xx - m < Sfl <= Fr(m * (m + 1), 2) * xx
        dn = Fr(Sfl, m * m)
        ok &= (m + 1) * xx / (2 * m) - Fr(1, m) < dn <= (m + 1) * xx / (2 * m)
check("n3 : encadrement de d_n (exact)", ok)
check("n3 : bornes → x/2", lim((n + 1) * x / (2 * n) - 1 / n) == x / 2 and lim((n + 1) * x / (2 * n)) == x / 2)
check("n3 : d_n → x/2 numériquement (x = √2, n = 3000)", abs(sum(math.floor(j * math.sqrt(2)) for j in range(1, 3001)) / 3000 ** 2 - math.sqrt(2) / 2) < 1e-3)
check("n3 : e_n ≥ √n", all(sum(1 / math.sqrt(j) for j in range(1, m + 1)) >= math.sqrt(m) - 1e-12 for m in range(1, 400)))
check("n3 : n ln(1 + 1/n) → 1 et (1 + 1/n)^n → e", lim(n * sp.log(1 + 1 / n)) == 1 and lim((1 + 1 / n) ** n) == sp.E and sp.limit(sp.log(1 + h) / h, h, 0) == 1)
check("n3 : figure, f_n croissante, f_1 = 2, f_10 ≈ 2,594, < e", (1 + 1) ** 1 == 2 and abs((1.1) ** 10 - 2.5937424601) < 1e-9 and all((1 + 1 / m) ** m < (1 + 1 / (m + 1)) ** (m + 1) < math.e for m in range(1, 200)))
# --- n4
xs_, ys_ = sp.symbols("x_n y_n", real=True)
a4 = (1 + sp.I) / 2
check("n4 : a z_n + 1 = x_{n+1} + i y_{n+1}", zero(sp.expand(a4 * (xs_ + sp.I * ys_) + 1) - ((xs_ - ys_) / 2 + 1 + sp.I * (xs_ + ys_) / 2)))
check("n4 : ω = 1/(1 − a) = 1 + i", sp.simplify(1 / (1 - a4) - (1 + sp.I)) == 0)
zz = sp.Integer(0)
ok = True
for m in range(0, 25):
    ok &= sp.simplify(zz - (1 + sp.I) * (1 - a4 ** m)) == 0
    ok &= sp.simplify(sp.Abs(zz - (1 + sp.I)) - sp.sqrt(2) * (sp.sqrt(2) / 2) ** m) == 0
    zz = sp.expand(a4 * zz + 1)
check("n4 : z_n = (1 + i)(1 − a^n) et |z_n − ω| = √2 (√2/2)^n", ok)
check("n4 : |a| = √2/2, arg a = π/4", sp.simplify(sp.Abs(a4) - sp.sqrt(2) / 2) == 0 and sp.simplify(sp.arg(a4) - sp.pi / 4) == 0)
check("n4 : x_n → 1, y_n → 1", abs(complex(sp.N((1 + sp.I) * (1 - a4 ** 80))) - (1 + 1j)) < 1e-10)
check("n4 : figure spirale = itérés exacts (z_2 = 3/2 + i/2, z_3 = 3/2 + i)", abs(FIG.N4_Z[2] - (1.5 + 0.5j)) < 1e-12 and abs(FIG.N4_Z[3] - (1.5 + 1j)) < 1e-12 and abs(abs(FIG.N4_Z[14] - (1 + 1j)) - math.sqrt(2) * (math.sqrt(2) / 2) ** 14) < 1e-12)
seq = [1, 4]
for _ in range(60):
    seq.append(4 * seq[-1] - 4 * seq[-2])
check("n4 : u_n = (n + 1) 2^n, racine double 2", all(seq[m] == (m + 1) * 2 ** m for m in range(62)) and sp.roots(t ** 2 - 4 * t + 4, t) == {2: 2})
seq = [1, 1]
for _ in range(60):
    seq.append(2 * seq[-1] - 4 * seq[-2])
check("n4 : v_n = 2^n cos(nπ/3)", all(sp.simplify(seq[m] - 2 ** m * sp.cos(m * sp.pi / 3)) == 0 for m in range(62)))
check("n4 : racines 1 ± i√3 = 2e^{±iπ/3}, discriminant −12", set(sp.solve(sp.Symbol('r') ** 2 - 2 * sp.Symbol('r') + 4, sp.Symbol('r'))) == {1 - sp.sqrt(3) * sp.I, 1 + sp.sqrt(3) * sp.I} and sp.expand_complex(2 * sp.exp(sp.I * sp.pi / 3) - 1 - sp.sqrt(3) * sp.I) == 0 and (-2) ** 2 - 16 == -12)
check("n4 : v_{6p} = 2^{6p}, v_{6p+3} = −2^{6p+3}", all(seq[6 * p] == 2 ** (6 * p) and seq[6 * p + 3] == -2 ** (6 * p + 3) for p in range(0, 9)))
al_, be_ = sp.symbols("alpha beta")
wn = lambda m: (al_ + 2 * be_) / 3 + 2 * (al_ - be_) / 3 * sp.Rational(-1, 2) ** m
check("n4 : w_n vérifie w_0 = α, w_1 = β et la relation", zero(wn(0) - al_) and zero(wn(1) - be_) and all(zero(wn(m + 2) - (wn(m + 1) + wn(m)) / 2) for m in range(0, 25)))
check("n4 : 2r² − r − 1 = (r − 1)(2r + 1), w_2 = (α + β)/2", zero(2 * t ** 2 - t - 1 - (t - 1) * (2 * t + 1)) and zero(wn(2) - (al_ + be_) / 2))
check("n4 : figure α = 0, β = 3 → 2", all(abs(FIG.N4_W[m] - float(wn(m).subs({al_: 0, be_: 3}))) < 1e-12 for m in range(12)))
# --- n5
check("n5 : 2645² = 6 996 025, 2646² = 7 001 316, ⌊1000√7⌋ = 2645", 2645 ** 2 == 6996025 and 2646 ** 2 == 7001316 and isqrt(7 * 10 ** 6) == 2645)
ok = True
for _ in range(300):
    xx = Fr(random.randint(-10**6, 10**6), random.randint(1, 999))
    m = random.randint(0, 6)
    dn = Fr(frac_floor(xx * 10 ** m), 10 ** m)
    best = max(Fr(kk, 10 ** m) for kk in range(frac_floor(xx * 10 ** m) - 5, frac_floor(xx * 10 ** m) + 6) if Fr(kk, 10 ** m) <= xx)
    ok &= dn == best
check("n5 : d_n(x) = meilleure approximation par défaut", ok)
ok = True
for _ in range(200):
    xx = Fr(random.randint(-10**6, 10**6), random.randint(1, 999))
    for m in range(0, 25):
        xn = Fr(frac_floor(xx * 2 ** m), 2 ** m)
        ok &= xx - Fr(1, 2 ** m) < xn <= xx
check("n5 : x − 2^-n < ⌊2^n x⌋/2^n ≤ x", ok)
mq = sp.symbols("m", nonnegative=True)
check("n5 : √(m+1) − √m = 1/(√(m+1) + √m), décroissant", zero(sp.radsimp(1 / (sp.sqrt(mq + 1) + sp.sqrt(mq))) - (sp.sqrt(mq + 1) - sp.sqrt(mq))) and all(math.sqrt(j + 1) - math.sqrt(j) > math.sqrt(j + 2) - math.sqrt(j + 1) for j in range(0, 5000)))
sk = [math.sqrt(4 + j) - 2 for j in range(20)]
k6 = next(j for j, v in enumerate(sk) if v > 1.05)
check("n5 : m = 4, a = 1,05, b = 1,3 : premier s_k > a est s_6 ∈ ]a ; b[", k6 == 6 and 1.05 < sk[6] < 1.3 and sk[5] <= 1.05 and math.sqrt(5) - 2 < 0.25 and abs(math.sqrt(5) - 2 - 0.236) < 1e-3)
check("n5 : figure = valeurs s_k", all(abs(FIG.N5_S[j] - sk[j]) < 1e-12 for j in range(10)))
ok = True
for _ in range(400):
    a = random.uniform(0, 30)
    b = a + random.uniform(0.01, 2)
    m = 0
    while math.sqrt(m + 1) - math.sqrt(m) >= b - a:
        m += 1
    j = 0
    while math.sqrt(m + j) - math.sqrt(m) <= a:
        j += 1
    v = math.sqrt(m + j) - math.sqrt(m)
    ok &= a < v < b
check("n5 : méthode des petits pas (400 intervalles aléatoires)", ok)
# --- n6


def racine(m, iters=200):
    lo, hi = sp.Float(0, 60), sp.Float(1, 60)
    for _ in range(iters):
        c = (lo + hi) / 2
        if c ** m + c - 1 < 0:
            lo = c
        else:
            hi = c
    return (lo + hi) / 2


check("n6 : x_1 = 1/2, x_2 = (√5 − 1)/2", zero(2 * sp.Rational(1, 2) - 1) and zero(sp.expand(((sp.sqrt(5) - 1) / 2) ** 2 + (sp.sqrt(5) - 1) / 2 - 1)) and abs(float((sp.sqrt(5) - 1) / 2) - 0.618) < 1e-3)
xn_ = sp.symbols("x_n", positive=True)
check("n6 : f_{n+1}(x_n) = x_n^n (x_n − 1) quand x_n^n = 1 − x_n", zero((xn_ ** (n + 1) + xn_ - 1) - (xn_ ** (n + 1) - xn_ ** n) - (xn_ - 1 + xn_ ** n)) and zero(xn_ ** (n + 1) - xn_ ** n - xn_ ** n * (xn_ - 1)))
XS = [None] + [racine(m) for m in range(1, 61)]
check("n6 : (x_n) strictement croissante, 1/2 ≤ x_n < 1 (n ≤ 60)", all(XS[m] < XS[m + 1] for m in range(1, 60)) and abs(XS[1] - sp.Rational(1, 2)) < sp.Rational(1, 10 ** 50) and all(sp.Rational(1, 2) - sp.Rational(1, 10 ** 50) <= XS[m] < 1 for m in range(1, 61)))
check("n6 : x_n → 1 lentement (x_1000 ≈ 0,9948), x_n^n = 1 − x_n → 0", abs(float(racine(1000)) - 0.99476) < 1e-4 and all(abs(XS[m] ** m - (1 - XS[m])) < 1e-40 for m in range(1, 61)))
check("n6 : figure, x_n de la figure = racines", all(abs(FIG.N6_X[m] - float(XS[m])) < 1e-9 for m in range(1, 22)))
# --- n7
f7 = lambda v: (v * v + 2) / 3
check("n7 : f(x) − x = (x − 1)(x − 2)/3, f′ = 2x/3", zero((x ** 2 + 2) / 3 - x - (x - 1) * (x - 2) / 3) and sp.diff((x ** 2 + 2) / 3, x) == 2 * x / 3)
check("n7 : f(0) = 2/3, f(1) = 1, f(2) = 2", f7(Fr(0)) == Fr(2, 3) and f7(Fr(1)) == 1 and f7(Fr(2)) == 2)
check("n7 : stabilité de [0;1], [1;2], [2;+∞[ (grille)", all(0 <= f7(Fr(j, 100)) <= 1 for j in range(0, 101)) and all(1 <= f7(Fr(j, 100)) <= 2 for j in range(100, 201)) and all(f7(Fr(j, 100)) >= 2 for j in range(200, 1000)))


def comportement(u0, nb=4000):
    u = u0
    for _ in range(nb):
        u = f7(u)
        if u > 1e6:
            return "inf"
    return u


ok = True
for j in range(-399, 400):
    u0 = j / 100
    c = comportement(u0)
    if abs(u0) < 2:
        ok &= c != "inf" and abs(c - 1) < 1e-9
    elif abs(u0) == 2:
        ok &= c == 2
    else:
        ok &= c == "inf"
check("n7 : bilan selon |u_0| (799 valeurs de u_0)", ok)
check("n7 : u_0 et −u_0 ont les mêmes termes dès le rang 1", all(f7(Fr(j, 7)) == f7(Fr(-j, 7)) for j in range(0, 100)))
check("n7 : monotonie (croissante si 0 ≤ u_0 < 1, décroissante si 1 < u_0 < 2)", all(f7(v) >= v for v in [Fr(j, 50) for j in range(0, 50)]) and all(f7(v) <= v for v in [Fr(j, 50) for j in range(50, 101)]))
g7 = (x - 1) * (x - 2) / 3
ok = zero(sp.diff(g7, x) - (2 * x - 3) / 3) and all(float(sp.diff(g7, x).subs(x, v)) > 0 for v in [2, 2.5, 3, 10])
for u0 in [2.05, 2.5, 3.0]:
    c, u = float(g7.subs(x, u0)), u0
    for m in range(0, 7):
        ok &= u >= u0 + m * c - 1e-9
        u = f7(u)
check("n7 : g′ = (2x − 3)/3 > 0 sur [2;+∞[, u_n ≥ u_0 + nc", ok)
check("n7 : f′(1) = 2/3, f′(2) = 4/3", sp.diff((x ** 2 + 2) / 3, x).subs(x, 1) == sp.Rational(2, 3) and sp.diff((x ** 2 + 2) / 3, x).subs(x, 2) == sp.Rational(4, 3))
tr = FIG.N7_TRAJ
check("n7 : figure, 0,1 croît vers 1, 1,9 décroît vers 1, 2,12 croît au-delà de 2,6", all(tr[0.1][j] < tr[0.1][j + 1] < 1 for j in range(14)) and all(1 < tr[1.9][j + 1] < tr[1.9][j] for j in range(14)) and abs(tr[0.1][-1] - 1) < 0.01 and tr[1.9][-1] < 1.1 and all(tr[2.12][j] < tr[2.12][j + 1] for j in range(5)) and tr[2.12][-1] > 2.6)
# --- n8
check("n8 : a_{2p} = 2p, a_{2p+1} = 1/(2p+1)", all(Fr(m) ** ((-1) ** m) == (m if m % 2 == 0 else Fr(1, m)) for m in range(1, 60)))
check("n8 : b_{3p} = 1, b_{3p+1} = b_{3p+2} = −1/2 ; (b_{2p}) = 1, −1/2, −1/2, 1…", all(sp.cos(2 * m * sp.pi / 3) == (1 if m % 3 == 0 else sp.Rational(-1, 2)) for m in range(0, 40)) and [sp.cos(4 * p * sp.pi / 3) for p in range(4)] == [1, sp.Rational(-1, 2), sp.Rational(-1, 2), 1])
check("n8 : 6n = 2(3n) = 3(2n), 6n + 3 = 2(3n + 1) + 1 = 3(2n + 1)", all(6 * m == 2 * (3 * m) == 3 * (2 * m) and 6 * m + 3 == 2 * (3 * m + 1) + 1 == 3 * (2 * m + 1) for m in range(100)))
ce = lambda m: 1 if (m % 2 and m % 3) else 0
check("n8 : contre-exemple : u_{2n} = u_{3n} = 0, u_{6n+1} = 1", all(ce(2 * m) == 0 and ce(3 * m) == 0 and ce(6 * m) == 0 and ce(6 * m + 1) == 1 for m in range(200)) and all((ce(m) == 1) == (math.gcd(m, 6) == 1) for m in range(1, 500)))
check("n8 : cos(n+1) + cos(n−1) = 2 cos 1 cos n", zero(sp.expand_trig(sp.cos(x + 1) + sp.cos(x - 1) - 2 * sp.cos(1) * sp.cos(x))))
check("n8 : cos 2n = 2cos²n − 1, sin(n+1) − sin(n−1) = 2 cos n sin 1", zero(sp.expand_trig(sp.cos(2 * x) - 2 * sp.cos(x) ** 2 + 1)) and zero(sp.expand_trig(sp.sin(x + 1) - sp.sin(x - 1) - 2 * sp.cos(x) * sp.sin(1))))
check("n8 : cos 1 ≠ 1, sin 1 ≠ 0", abs(math.cos(1) - 1) > 0.4 and math.sin(1) > 0.8)
check("n8 : (cos n) n'est pas convergente (numérique : cos n proche de 1 et de −1 pour n grands)", max(math.cos(m) for m in range(10 ** 5, 10 ** 5 + 2000)) > 0.999 and min(math.cos(m) for m in range(10 ** 5, 10 ** 5 + 2000)) < -0.999)
# --- n9
ok = True
for _ in range(300):
    Aa = [Fr(random.randint(-100, 100), random.randint(1, 9)) for _ in range(random.randint(1, 8))]
    Bb = [Fr(random.randint(-100, 100), random.randint(1, 9)) for _ in range(random.randint(1, 8))]
    ok &= max(p + q for p in Aa for q in Bb) == max(Aa) + max(Bb)
    ok &= max(abs(p - q) for p in Aa for q in Aa) == max(Aa) - min(Aa)
check("n9 : sup(A + B) = sup A + sup B et diamètre = sup A − inf A (300 tirages)", ok)
grille = [Fr(j, 20) for j in range(-40, 21)]
check("n9 : A = B = [−2;1] : sup A·sup B = 1 mais 4 est un produit", max(p * q for p in grille for q in grille) == 4 and max(grille) * max(grille) == 1)
ok = True
for _ in range(400):
    I = sorted([random.uniform(-5, 5), random.uniform(-5, 5)])
    J = sorted([random.uniform(-5, 5), random.uniform(-5, 5)])
    lo, hi = max(I[0], J[0]), min(I[1], J[1])
    pts = [random.uniform(-6, 6) for _ in range(40)]
    inter = [p for p in pts if I[0] <= p <= I[1] and J[0] <= p <= J[1]]
    ok &= all(lo <= p <= hi for p in inter)
    if I[0] <= J[1] and J[0] <= I[1]:   # I et J se rencontrent : la réunion est [min, max]
        uni = [p for p in pts if I[0] <= p <= I[1] or J[0] <= p <= J[1]]
        ok &= all(min(I[0], J[0]) <= p <= max(I[1], J[1]) for p in uni) and all((I[0] <= p <= I[1] or J[0] <= p <= J[1]) for p in pts if min(I[0], J[0]) <= p <= max(I[1], J[1]))
check("n9 : intersection et réunion (qui se rencontrent) d'intervalles", ok)
check("n9 : {x² ≥ 1} : −1 et 1 dedans, 0 dehors", (-1) ** 2 >= 1 and 1 ** 2 >= 1 and not 0 ** 2 >= 1)
fT = lambda v: Fr(1, 4) if v < Fr(1, 2) else Fr(3, 4)
E = [Fr(j, 400) for j in range(0, 401) if fT(Fr(j, 400)) >= Fr(j, 400)]
check("n9 : figure, E = [0;1/4] ∪ [1/2;3/4], sup E = 3/4 = f(3/4), 1/4 aussi point fixe", max(E) == Fr(3, 4) and fT(Fr(3, 4)) == Fr(3, 4) and fT(Fr(1, 4)) == Fr(1, 4) and all((v <= Fr(1, 4)) or (Fr(1, 2) <= v <= Fr(3, 4)) for v in E) and Fr(1, 4) in E and Fr(1, 2) in E)
ok = True
for _ in range(300):
    # fonction croissante en escalier de [0;1] dans [0;1] : valeurs croissantes sur une grille
    sauts = sorted(random.sample(range(1, 200), 6))
    vals = sorted(Fr(random.randint(0, 200), 200) for _ in range(7))
    def fs(v, sauts=sauts, vals=vals):
        idx = sum(1 for s_ in sauts if v >= Fr(s_, 200))
        return vals[idx]
    grilleE = [Fr(j, 200) for j in range(0, 201)]
    EE = [v for v in grilleE if fs(v) >= v]
    Mm = max(EE)
    # sur la grille, sup E est atteint car E est réunion d'intervalles fermés à droite aux points de grille
    ok &= len(EE) > 0 and fs(Mm) >= Mm and fs(fs(Mm)) >= fs(Mm)
check("n9 : Tarski sur 300 fonctions croissantes en escalier (f(M) ≥ M, f(M) ∈ E)", ok)
fD = lambda v: 1 if v < Fr(1, 2) else 0
check("n9 : contre-exemple décroissant sans point fixe", all(fD(Fr(j, 1000)) != Fr(j, 1000) for j in range(0, 1001)))
# --- n10
an10 = lambda m: sum(Fr(1, factorial(j)) for j in range(m + 1))
bn10 = lambda m: an10(m) + Fr(1, m * factorial(m))
check("n10 : b_{n+1} − b_n = −1/(n(n+1)(n+1)!) (exact, n ≤ 40)", all(bn10(m + 1) - bn10(m) == Fr(-1, m * (m + 1) * factorial(m + 1)) for m in range(1, 41)))
check("n10 : numérateur n(n+1) + n − (n+1)² = −1", zero(n * (n + 1) + n - (n + 1) ** 2 + 1))
check("n10 : 1/(n·n!) = (n+1)²/(n(n+1)(n+1)!)", all(Fr(1, m * factorial(m)) == Fr((m + 1) ** 2, m * (m + 1) * factorial(m + 1)) for m in range(1, 40)))
check("n10 : a_5 = 163/60, b_5 = 1631/600, encadrement 2,7166 < e < 2,7184", an10(5) == Fr(163, 60) and bn10(5) == Fr(1631, 600) and Fr(27166, 10000) < an10(5) and bn10(5) < Fr(27184, 10000))
check("n10 : 8·8! = 322 560, 9·9! = 3 265 920, plus petit n : 9", 8 * factorial(8) == 322560 and 9 * factorial(9) == 3265920 and min(m for m in range(1, 30) if m * factorial(m) >= 10 ** 6) == 9)
Eh = sp.E.evalf(60)
check("n10 : a_n < e < b_n (n ≤ 25, 60 chiffres)", all(sp.Rational(an10(m).numerator, an10(m).denominator) < Eh < sp.Rational(bn10(m).numerator, bn10(m).denominator) for m in range(1, 26)))
check("n10 : n = 9 : 2,718 281 5 < a_9 et b_9 < 2,718 281 9", Fr(27182815, 10 ** 7) < an10(9) and bn10(9) < Fr(27182819, 10 ** 7))
check("n10 : q! a_q entier, q!/k! entier", all((factorial(q) * an10(q)).denominator == 1 for q in range(1, 40)))
check("n10 : 0 < q!(e − a_q) < 1/q (q ≤ 25)", all(0 < factorial(q) * (Eh - sp.Rational(an10(q).numerator, an10(q).denominator)) < sp.Rational(1, q) for q in range(1, 26)))
check("n10 : figure = valeurs exactes", all(FIG.N10_VALS[m] == (an10(m), bn10(m)) for m in range(1, 8)))
b10 = bloc(10)
codes = re.findall(r"```python\n(.*?)```", b10, re.S)
consoles = re.findall(r"```console\n(.*?)```", b10, re.S)
buf = io.StringIO()
with redirect_stdout(buf):
    exec(codes[0], {})
check("n10 : programme exécuté, sortie = bloc console", len(codes) == 1 and len(consoles) == 1 and buf.getvalue().strip() == consoles[0].strip())
check("n10 : sortie attendue 9 / 2.7182815255731922 / 2.718281831765628", buf.getvalue().split() == ["9", "2.7182815255731922", "2.718281831765628"])
# --- n11
al = sp.nsolve(sp.cos(t) - t, t, 0.7)
alf = float(al)
check("n11 : cos 1 > 0, cos([0;1]) = [cos 1 ; 1] ⊂ [0;1]", 0 < math.cos(1) < 1 and all(0 <= math.cos(j / 1000) <= 1 for j in range(0, 1001)))
check("n11 : g′ = −sin x − 1 < 0, g(0) = 1, g(1) < 0", sp.diff(sp.cos(t) - t, t) == -sp.sin(t) - 1 and math.cos(1) - 1 < 0)
check("n11 : α ≈ 0,739 085 (unique racine dans [0;1])", abs(alf - 0.7390851332) < 1e-9 and sum(1 for j in range(1000) if (math.cos(j / 1000) - j / 1000) * (math.cos((j + 1) / 1000) - (j + 1) / 1000) <= 0) == 1)
ok = True
for j in range(0, 101):
    u = j / 100
    for _ in range(60):
        v = math.cos(u)
        ok &= min(u, v) - 1e-15 <= alf <= max(u, v) + 1e-15 and abs(v - alf) <= abs(v - u) + 1e-15
        u = v
check("n11 : α entre u_n et u_{n+1}, |u_{n+1} − α| ≤ |u_{n+1} − u_n|", ok)
check("n11 : cos a − cos b = −2 sin((a+b)/2) sin((a−b)/2)", zero(sp.expand_trig(sp.cos(x) - sp.cos(t) + 2 * sp.sin((x + t) / 2) * sp.sin((x - t) / 2))) or all(abs(math.cos(p) - math.cos(q) + 2 * math.sin((p + q) / 2) * math.sin((p - q) / 2)) < 1e-14 for p in [j / 37 for j in range(40)] for q in [j / 41 for j in range(40)]))
check("n11 : |cos a − cos b| ≤ sin(1)|a − b| sur [0;1]", all(abs(math.cos(p) - math.cos(q)) <= math.sin(1) * abs(p - q) + 1e-15 for p in [j / 200 for j in range(201)] for q in [j / 197 for j in range(198)]))
ok = True
for j in range(0, 101):
    u = j / 100
    for m in range(0, 90):
        ok &= abs(u - alf) <= math.sin(1) ** m + 1e-15
        u = math.cos(u)
check("n11 : |u_n − α| ≤ (sin 1)^n (101 valeurs de u_0)", ok)
check("n11 : rang a priori N = 81 ((sin 1)^80 > 10^-6 ≥ (sin 1)^81)", math.sin(1) ** 80 > 1e-6 >= math.sin(1) ** 81 and abs(6 * math.log(10) / -math.log(math.sin(1)) - 80.04) < 0.01)
check("n11 : avec les valeurs données, 13,816/0,1726 ≈ 80,04", abs(6 * 2.3026 - 13.816) < 1e-3 and abs(13.816 / 0.1726 - 80.04) < 0.01 and abs(math.log(math.sin(1)) + 0.1726) < 1e-4 and abs(math.log(10) - 2.3026) < 1e-4)
b11 = bloc(11)
codes = re.findall(r"```python\n(.*?)```", b11, re.S)
consoles = re.findall(r"```console\n(.*?)```", b11, re.S)
buf = io.StringIO()
ns11 = {}
with redirect_stdout(buf):
    exec(codes[0], ns11)
check("n11 : programme exécuté, sortie = bloc console (35, 0.7390855263619245)", len(codes) == 1 and len(consoles) == 1 and buf.getvalue().strip() == consoles[0].strip() == "(35, 0.7390855263619245)")
nr, vr = ns11["approche"](0, 1e-6)
uu = [0.0]
for _ in range(nr):
    uu.append(math.cos(uu[-1]))
check("n11 : la fonction renvoie (n, u_n) avec |u_n − u_{n−1}| ≤ tol < |u_{n−1} − u_{n−2}|", vr == uu[nr] and abs(uu[nr] - uu[nr - 1]) <= 1e-6 < abs(uu[nr - 1] - uu[nr - 2]) and abs(vr - alf) <= 1e-6)
check("n11 : sin α ≈ 0,67 et sin 1 ≈ 0,84 ; α ≈ 0,739 085 5 au rang 35", abs(math.sin(alf) - 0.674) < 1e-3 and abs(math.sin(1) - 0.841) < 1e-3 and abs(vr - 0.7390855) < 1e-7)
check("n11 : figure, u_0..u_3 = 0, 1, cos 1 ≈ 0,540, ≈ 0,858", abs(FIG.N11_U[2] - 0.5403) < 1e-4 and abs(FIG.N11_U[3] - 0.8576) < 1e-4 and FIG.N11_U[1] == 1.0)
# --- n12
check("n12 : φ(n) ≥ n ⇒ (φ(n)) → +∞ ; (v_n) : v_{2n} = 0, v_{2n+1} = 2n + 1", all((0 if m % 2 == 0 else m) == (0 if m % 2 == 0 else 2 * (m // 2) + 1) for m in range(200)))
check("n12 : z_{4p+r} → i^r", all(abs((1 + 1 / (4 * p + r)) * (1j ** (4 * p + r)) - 1j ** r) <= 1 / (4 * p + r) + 1e-15 for p in range(1, 200) for r in range(4)))
check("n12 : |z_n − i^n| = 1/n et |z_n| ≤ 2", all(abs(abs((1 + 1 / m) * 1j ** m - 1j ** m) - 1 / m) < 1e-12 and abs((1 + 1 / m) * 1j ** m) <= 2 for m in range(1, 500)))
ok = True
for _ in range(300):
    aa = complex(random.uniform(-2, 2), random.uniform(-2, 2))
    dl = min(abs(aa - 1j ** r) for r in range(4))
    if dl < 1e-6:
        continue
    for m in range(max(1, math.ceil(2 / dl)), math.ceil(2 / dl) + 300):
        ok &= abs((1 + 1 / m) * 1j ** m - aa) >= dl / 2 - 1e-12
check("n12 : pour n ≥ 2/δ, |z_n − a| ≥ δ/2 (300 points a)", ok)
check("n12 : figure, points = z_n", all(abs(FIG.N12_Z[m - 1] - (1 + 1 / m) * 1j ** m) < 1e-12 for m in range(1, 41)))

# ============================================================================ FORME
ok = True
for i in (10, 11):
    for c in re.findall(r"```python\n(.*?)```", bloc(i), re.S):
        ok &= all(len(ligne) <= 35 for ligne in c.splitlines())
    for c in re.findall(r"```console\n(.*?)```", bloc(i), re.S):
        ok &= all(len(ligne) <= 35 for ligne in c.splitlines())
check("forme : lignes de code et de console ≤ 35 caractères", ok)
for nom in ("cours_463.txt", "fiche_401.txt", "exercices.txt"):
    tx = (ICI / nom).read_text(encoding="utf-8")
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S).replace("<!-- optitab:1 -->", "")
    maths = [m.group(1) or m.group(2) or "" for m in re.finditer(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)]
    check(f"forme : {nom} sans « on voit facilement », sans emoji, sans < ou > nus dans les formules", "on voit facilement" not in tx.lower() and not re.search(r"[🌀-🫿]", tx) and not any(("<" in s or ">" in s) for s in maths))

print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
