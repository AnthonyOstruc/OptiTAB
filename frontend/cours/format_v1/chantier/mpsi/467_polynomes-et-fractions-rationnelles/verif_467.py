# -*- coding: utf-8 -*-
"""Vérifications de la notion 467 « Polynômes et fractions rationnelles » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé
ou une figure : divisions euclidiennes, PGCD, couples de Bézout (chaque ligne des tableaux),
factorisations, interpolations, décompositions en éléments simples (sympy, calcul exact) ;
théorèmes du cours testés sur des familles de polynômes (aléatoires ou exhaustives) ;
programmes Python extraits des fichiers, exécutés, sortie comparée au bloc « console » ;
valeurs des figures relues dans figures/figures.py ; forme du texte (12 exercices, progression,
méthode et résultat dans chaque question, lignes de code courtes, aucun < ou > nu).

Exécution : python verif_467.py   (code de sortie 0 si tout est juste)
"""
import cmath
import importlib.util
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import numpy as np
import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def executer(code):
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        exec(code, {})
    return tampon.getvalue().strip()


X, x, t = sp.symbols("X x t")
xr = sp.symbols("xr", real=True)
I = sp.I


def zero(e):
    return sp.expand(e) == 0


def P_(coeffs):
    """Polynôme sympy depuis [a_n, ..., a_0]."""
    n = len(coeffs) - 1
    return sp.expand(sum(sp.nsimplify(c) * X ** (n - i) for i, c in enumerate(coeffs)))


COURS = (ICI / "cours_468.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_406.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# Après l'import, les Id définitifs (5670…) remplacent les Id provisoires « nouveau-N » :
# on les renumérote dans l'ordre pour garder les contrôles tels quels.
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig467", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(467)
rng = np.random.default_rng(467)


def poly_alea(deg, lo=-5, hi=5, unitaire=False):
    while True:
        c = [random.randint(lo, hi) for _ in range(deg + 1)]
        if unitaire:
            c[0] = 1
        if c[0] != 0:
            return P_(c)


# ======================================================================
# COURS — I. L'anneau K[X]
# ======================================================================
check("cours I : (1 + 2X − X²)(3 − X) = 3 + 5X − 5X² + X³ et c_2 = −5",
      zero((1 + 2 * X - X ** 2) * (3 - X) - (3 + 5 * X - 5 * X ** 2 + X ** 3)) and 0 * (-1) + 2 * (-1) + (-1) * 3 == -5)
ok = True
for _ in range(300):
    p, q = poly_alea(random.randint(0, 5)), poly_alea(random.randint(0, 5))
    dp, dq = sp.degree(p, X), sp.degree(q, X)
    s, pr = sp.expand(p + q), sp.expand(p * q)
    ds = sp.degree(s, X) if s != 0 else -sp.oo
    ok &= ds <= max(dp, dq) and (dp == dq or ds == max(dp, dq))
    ok &= sp.degree(pr, X) == dp + dq and sp.LC(pr, X) == sp.LC(p, X) * sp.LC(q, X)
    if random.random() < 0.3 and sp.degree(q, X) >= 1:
        ok &= sp.degree(sp.expand(p.subs(X, q)), X) == dp * dq
check("cours I : degré d'une somme, d'un produit (coefficient dominant), d'une composée (300 tirages)", ok)
check("cours I : (X² + X) + (1 − X²) = X + 1", zero((X ** 2 + X) + (1 - X ** 2) - (X + 1)))
Pc = X ** 2 - 3 * X + 1
check("cours I : P(X + 1) = X² − X − 1 et P(X²) = X⁴ − 3X² + 1 pour P = X² − 3X + 1",
      zero(Pc.subs(X, X + 1) - (X ** 2 - X - 1)) and zero(Pc.subs(X, X ** 2) - (X ** 4 - 3 * X ** 2 + 1)))
check("cours I : X² ∘ (X + 1) ≠ (X + 1) ∘ X²", sp.expand((X + 1) ** 2) != sp.expand(X ** 2 + 1))

# ======================================================================
# COURS — II. Divisibilité, associés, division euclidienne
# ======================================================================
check("cours II : X − 1 | X² − 1, X² + 1 | X⁴ − 1, X² − 1 = (2X − 2)(X + 1)/2",
      sp.rem(X ** 2 - 1, X - 1, X) == 0 and sp.rem(X ** 4 - 1, X ** 2 + 1, X) == 0
      and zero((2 * X - 2) * (X + 1) / 2 - (X ** 2 - 1)))
ok = True
for _ in range(200):
    a, b = poly_alea(random.randint(0, 6)), poly_alea(random.randint(0, 3))
    q, r = sp.div(a, b, X)
    ok &= zero(a - b * q - r) and (r == 0 or sp.degree(r, X) < sp.degree(b, X))
check("cours II : division euclidienne A = BQ + R, deg R < deg B (200 tirages)", ok)
q, r = sp.div(X ** 4 + 3 * X ** 3 - X + 2, X ** 2 + X - 1, X)
check("cours II : X⁴ + 3X³ − X + 2 = (X² + X − 1)(X² + 2X − 1) + 2X + 1", q == X ** 2 + 2 * X - 1 and r == 2 * X + 1)
A0 = X ** 4 + 3 * X ** 3 - X + 2
r1 = sp.expand(A0 - X ** 2 * (X ** 2 + X - 1))
r2 = sp.expand(r1 - 2 * X * (X ** 2 + X - 1))
r3 = sp.expand(r2 + (X ** 2 + X - 1))
check("cours II : restes partiels 2X³ + X² − X + 2, −X² + X + 2, 2X + 1",
      r1 == 2 * X ** 3 + X ** 2 - X + 2 and r2 == -X ** 2 + X + 2 and r3 == 2 * X + 1)
Qd, Rd, etapes = FIG.DIV_COURS
check("figure c_division : quotient et reste calculés = ceux du texte",
      Qd == {2: 1, 1: 2, 0: -1} and Rd == {1: 2, 0: 1} and len(etapes) == 3)

# ======================================================================
# COURS — III. Horner, racines, multiplicités, Viète, localisation
# ======================================================================
codes_cours = re.findall(r"```python\n(.*?)```", COURS, re.S)
cons_cours = re.findall(r"```console\n(.*?)```", COURS, re.S)
check("cours III : un programme (Horner), une sortie", len(codes_cours) == 1 and len(cons_cours) == 1)
check("cours III : 2x³ − 5x² + 4x − 1 = ((2x − 5)x + 4)x − 1 (3 multiplications au lieu de 3 + 2 + 1 = 6)",
      zero(2 * X ** 3 - 5 * X ** 2 + 4 * X - 1 - (((2 * X - 5) * X + 4) * X - 1)) and 3 + 2 + 1 == 6)
check("cours III : programme de Horner exécuté, sortie = bloc console = ([3, -1, 0], 5)",
      executer(codes_cours[0]) == cons_cours[0].strip() == "([3, -1, 0], 5)")
q, r = sp.div(3 * X ** 3 - 7 * X ** 2 + 2 * X + 5, X - 2, X)
check("cours III : P = (X − 2)(3X² − X) + 5, P(2) = 5", q == 3 * X ** 2 - X and r == 5 and FIG.horner([3, -7, 2, 5], 2) == [3, -1, 0, 5])
ok = True
for _ in range(200):
    n = random.randint(1, 7)
    c = [random.randint(-6, 6) for _ in range(n + 1)]
    if c[0] == 0:
        c[0] = 1
    cc = random.randint(-4, 4)
    b = FIG.horner(c, cc)
    q, r = sp.div(P_(c), X - cc, X)
    ok &= r == b[-1] == P_(c).subs(X, cc) and zero(q - P_(b[:-1]))
check("cours III : Horner donne P(c) et le quotient par X − c (200 tirages)", ok)
P3 = X ** 3 - 2 * X ** 2 - 5 * X + 6
check("cours III : X³ − 2X² − 5X + 6 = (X − 1)(X + 2)(X − 3), Horner en 1 : 1, −1, −6, 0",
      zero(P3 - (X - 1) * (X + 2) * (X - 3)) and FIG.horner([1, -2, -5, 6], 1) == [1, -1, -6, 0])
check("cours III : Viète sur l'exemple : σ1 = 2, σ2 = −5, σ3 = −6",
      1 - 2 + 3 == 2 and 1 * (-2) + 1 * 3 + (-2) * 3 == -5 and 1 * (-2) * 3 == -6)
ok = True
for _ in range(200):
    deg = random.randint(1, 6)
    p = poly_alea(deg, -9, 9)
    rac = sp.Poly(p, X).nroots(n=25, maxsteps=500)
    ok &= len(rac) == deg
    an = sp.LC(p, X)
    coeffs = sp.Poly(p, X).all_coeffs()
    for k in range(1, deg + 1):
        sk = sum(np.prod([complex(rac[i]) for i in comb_]) for comb_ in __import__("itertools").combinations(range(deg), k))
        ok &= abs(sk - (-1) ** k * complex(coeffs[k]) / complex(an)) < 1e-8 * (1 + abs(sk))
check("cours III : formules de Viète σ_k = (−1)^k a_{n−k}/a_n (200 polynômes, toutes les σ_k)", ok)
r5 = [complex(z) for z in sp.Poly(2 * X ** 3 + 3 * X ** 2 - X + 5, X).nroots(n=30)]
check("cours III : racines de 2X³ + 3X² − X + 5 : Σx² = 13/4 et Σ1/x = 1/5",
      abs(sum(z * z for z in r5) - 13 / 4) < 1e-12 and abs(sum(1 / z for z in r5) - 1 / 5) < 1e-12
      and Fraction(9, 4) + 1 == Fraction(13, 4) and Fraction(-1, 2) / Fraction(-5, 2) == Fraction(1, 5))
check("cours III : sin a une infinité de racines kπ (sin(kπ) = 0)", all(abs(math.sin(k * math.pi)) < 1e-9 for k in range(-20, 21)))
# multiplicité : caractérisation par un facteur et racines comptées avec multiplicité
ok = True
for _ in range(150):
    ra = random.sample(range(-4, 5), 3)
    mu = [random.randint(1, 3) for _ in ra]
    p = sp.expand(random.choice([1, -2, 3]) * sp.prod([(X - a) ** m for a, m in zip(ra, mu)]) * (X ** 2 + 1))
    for a, m in zip(ra, mu):
        ok &= sp.rem(p, (X - a) ** m, X) == 0 and sp.rem(p, (X - a) ** (m + 1), X) != 0
        qq = sp.quo(p, (X - a) ** m, X)
        ok &= qq.subs(X, a) != 0
        ok &= [sp.diff(p, X, k).subs(X, a) == 0 for k in range(m + 1)] == [True] * m + [False]
    ok &= sp.rem(p, sp.prod([(X - a) ** m for a, m in zip(ra, mu)]), X) == 0
check("cours III–IV : multiplicité ⇔ facteur (X − a)^m Q, Q(a) ≠ 0 ⇔ dérivées ; produit des (X − a_i)^{m_i} divise P", ok)
# localisation réelle
Pr = X ** 3 - 4 * X + 1
check("cours III : X³ − 4X + 1 : P(−3) = −14, P(−2) = 1, P(0) = 1, P(1) = −2, P(2) = 1",
      [Pr.subs(X, v) for v in (-3, -2, 0, 1, 2)] == [-14, 1, 1, -2, 1])
rr = sorted(float(sp.re(z)) for z in sp.Poly(Pr, X).nroots())
check("cours III : trois racines réelles dans ]−3 ; −2[, ]0 ; 1[, ]1 ; 2[, séparées par ±2/√3",
      -3 < rr[0] < -2 and 0 < rr[1] < 1 and 1 < rr[2] < 2 and rr[0] < -2 / math.sqrt(3) < rr[1] < 2 / math.sqrt(3) < rr[2]
      and sp.solve(sp.diff(Pr, X), X) == [-2 * sp.sqrt(3) / 3, 2 * sp.sqrt(3) / 3])
check("figure c_reelles : racines −2,11 ; 0,25 ; 1,86", [round(v, 2) for v in FIG.RACINES_REEL] == [-2.11, 0.25, 1.86]
      and all(abs(a - b) < 1e-9 for a, b in zip(FIG.RACINES_REEL, rr)))
# disque de Cauchy
ok = True
for _ in range(400):
    deg = random.randint(1, 8)
    c = [1] + [complex(random.uniform(-5, 5), random.uniform(-5, 5)) * random.choice([0, 1]) for _ in range(deg)]
    M = max(abs(v) for v in c[1:])
    ok &= all(abs(z) <= 1 + M + 1e-9 for z in np.roots(c))
check("cours III : disque de Cauchy |z| ≤ 1 + M (400 polynômes complexes unitaires)", ok)
mods = [abs(z) for z in FIG.RACINES_CAUCHY]
check("cours III : X⁵ − 2X⁴ + X − 3 : M = 3, racines dans le disque de rayon 4, et même de rayon 2,1 (max ≈ 2,05)",
      max(mods) <= 2.1 and round(max(mods), 2) == 2.05 and FIG.COEF_CAUCHY == [1, -2, 0, 0, 1, -3])

# ======================================================================
# COURS — IV. Dérivation, Taylor
# ======================================================================
ok = True
for _ in range(150):
    p, q = poly_alea(random.randint(0, 5)), poly_alea(random.randint(0, 5))
    ok &= zero(sp.diff(p * q, X) - sp.diff(p, X) * q - p * sp.diff(q, X))
    n = random.randint(0, 6)
    ok &= zero(sp.diff(p * q, X, n) - sum(comb(n, k) * sp.diff(p, X, k) * sp.diff(q, X, n - k) for k in range(n + 1)))
    a = random.randint(-3, 3)
    d = max(sp.degree(p, X), 0)
    ok &= zero(p - sum(sp.diff(p, X, k).subs(X, a) / factorial(k) * (X - a) ** k for k in range(d + 1)))
check("cours IV : (PQ)′, Leibniz, formule de Taylor polynomiale (150 tirages)", ok)
check("cours IV : (X^n)^(k) = n!/(n−k)! X^{n−k}", all(zero(sp.diff(X ** n, X, k) - sp.Rational(factorial(n), factorial(n - k)) * X ** (n - k))
                                                     for n in range(8) for k in range(n + 1)))
a_ = sp.symbols("a")
Qs = sp.Function("Q")(X)
check("cours IV : ((X − a)^m Q)′ = (X − a)^{m−1}(mQ + (X − a)Q′)",
      all(sp.simplify(sp.diff((X - a_) ** m * Qs, X) - (X - a_) ** (m - 1) * (m * Qs + (X - a_) * sp.diff(Qs, X))) == 0 for m in range(1, 6)))
Pt = X ** 3 - 2 * X + 1
check("cours IV : X³ − 2X + 1 = (X − 1) + 3(X − 1)² + (X − 1)³ ; P(1) = 0, P′(1) = 1, P″(1) = P‴(1) = 6",
      zero(Pt - ((X - 1) + 3 * (X - 1) ** 2 + (X - 1) ** 3)) and [sp.diff(Pt, X, k).subs(X, 1) for k in range(4)] == [0, 1, 6, 6])
Pm = X ** 4 - 2 * X ** 3 + 2 * X - 1
check("cours IV : X⁴ − 2X³ + 2X − 1 = (X − 1)³(X + 1) ; dérivées en 1 : 0, 0, 0, 12 ; P′ = 4X³ − 6X² + 2",
      zero(Pm - (X - 1) ** 3 * (X + 1)) and [sp.diff(Pm, X, k).subs(X, 1) for k in range(4)] == [0, 0, 0, 12]
      and zero(sp.diff(Pm, X) - (4 * X ** 3 - 6 * X ** 2 + 2)) and zero(sp.diff(Pm, X, 2) - (12 * X ** 2 - 12 * X))
      and zero(sp.diff(Pm, X, 3) - (24 * X - 12)) and Pm.subs(X, 0) == -1)

# ======================================================================
# COURS — V. Arithmétique
# ======================================================================
Ae, Be = X ** 4 - X ** 3 + X ** 2 - X, X ** 3 - 1
check("cours V : divisions d'Euclide de l'exemple",
      sp.div(Ae, Be, X) == (X - 1, X ** 2 - 1) and sp.div(Be, X ** 2 - 1, X) == (X, X - 1) and sp.div(X ** 2 - 1, X - 1, X) == (X + 1, 0))
check("cours V : A ∧ B = X − 1 ; A = X(X − 1)(X² + 1), B = (X − 1)(X² + X + 1)",
      sp.gcd(Ae, Be) == X - 1 and zero(Ae - X * (X - 1) * (X ** 2 + 1)) and zero(Be - (X - 1) * (X ** 2 + X + 1)))
check("cours V : −XA + (X² − X + 1)B = X − 1 ; −XA = −X⁵ + X⁴ − X³ + X² ; (X² − X + 1)(X³ − 1) = X⁵ − X⁴ + X³ − X² + X − 1",
      zero(-X * Ae + (X ** 2 - X + 1) * Be - (X - 1)) and zero(-X * Ae - (-X ** 5 + X ** 4 - X ** 3 + X ** 2))
      and zero((X ** 2 - X + 1) * Be - (X ** 5 - X ** 4 + X ** 3 - X ** 2 + X - 1)))


def _lit(c, A, B):
    c = c.strip("$").replace("^", "**")
    if c == "A":
        return A
    if c == "B":
        return B
    return sp.sympify(c, locals={"X": X})


ok = True
for row in FIG.EUCLIDE_COURS:
    R, U, V = (_lit(row[j], Ae, Be) for j in (1, 3, 4))
    ok &= zero(Ae * U + Be * V - R)
quots = [_lit(row[2], Ae, Be) for row in FIG.EUCLIDE_COURS if row[2]]
check("figure c_euclide_etendu : chaque ligne vérifie R = AU + BV ; quotients X − 1, X, X + 1", ok and quots == [X - 1, X, X + 1])
check("cours V : A ∨ B = X(X − 1)(X² + 1)(X² + X + 1) = AB/(X − 1)",
      zero(sp.lcm(Ae, Be) - X * (X - 1) * (X ** 2 + 1) * (X ** 2 + X + 1)) and zero(sp.quo(Ae * Be, X - 1, X) - sp.lcm(Ae, Be)))
ok = True
for _ in range(120):
    a, b = poly_alea(random.randint(1, 5)), poly_alea(random.randint(1, 5))
    s_, t_, h_ = sp.gcdex(a, b, X)
    g = sp.gcd(a, b)
    ok &= zero(s_ * a + t_ * b - h_) and zero(sp.monic(h_, X) - sp.monic(g, X))
    if sp.LC(a, X) == 1 and sp.LC(b, X) == 1:
        ok &= zero(sp.monic(g, X) * sp.lcm(a, b) - a * b)
check("cours V : Bézout AU + BV = A ∧ B, PGCD unitaire, (A ∧ B)(A ∨ B) = AB pour A, B unitaires (120 tirages)", ok)
Aa, Bb, Cc = X * (X - 1), (X - 1) * (X - 2), X * (X - 2)
check("cours V : X(X − 1), (X − 1)(X − 2), X(X − 2) : PGCD deux à deux X − 1, X − 2, X ; A − C = X, B − C = −(X − 2), A + B − 2C = 2",
      sp.gcd(Aa, Bb) == X - 1 and sp.gcd(Bb, Cc) == X - 2 and sp.gcd(Aa, Cc) == X and zero(Aa - Cc - X)
      and zero(Bb - Cc + (X - 2)) and zero(Aa + Bb - 2 * Cc - 2))
a1, b1 = sp.symbols("a1 b1")
check("cours V : (X − a)/(b − a) − (X − b)/(b − a) = 1", sp.simplify((X - a1) / (b1 - a1) - (X - b1) / (b1 - a1) - 1) == 0)
def irreductible_Q(p):
    fl = sp.factor_list(p)[1]
    return len(fl) == 1 and fl[0][1] == 1


check("cours V : (X² + 1)² sans racine réelle mais réductible ; degré 2-3 : irréductible ⇔ pas de racine "
      "(démonstration contrôlée sur ℚ : racines rationnelles)",
      sp.Poly((X ** 2 + 1) ** 2, X).count_roots() == 0 and all(
          (len(sp.roots(p, X, filter="Q")) == 0) == irreductible_Q(p)
          for p in [poly_alea(random.choice([2, 3]), -4, 4, True) for _ in range(150)]))
check("cours V : sur ℝ, degré 2 : irréductible ⇔ Δ < 0 ⇔ pas de racine réelle ; degré 3 : toujours une racine réelle",
      all((sp.Poly(p, X).count_roots() == 0) == (sp.discriminant(p, X) < 0) for p in [poly_alea(2, -5, 5) for _ in range(150)])
      and all(sp.Poly(p, X).count_roots() >= 1 for p in [poly_alea(3, -5, 5) for _ in range(100)]))

# ======================================================================
# COURS — VI. C[X], R[X], X^n − 1
# ======================================================================
ok = True
for n in range(1, 13):
    w = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    for z0 in (0.3 + 0.7j, -1.2 + 0.1j, 2.0):
        ok &= abs(np.prod([z0 - wk for wk in w]) - (z0 ** n - 1)) < 1e-9
    # factorisation réelle
    p = n // 2
    for z0 in (0.37, -1.3, 2.2):
        if n % 2:
            val = (z0 - 1) * np.prod([z0 * z0 - 2 * math.cos(2 * k * math.pi / n) * z0 + 1 for k in range(1, p + 1)])
        else:
            val = (z0 - 1) * (z0 + 1) * np.prod([z0 * z0 - 2 * math.cos(2 * k * math.pi / n) * z0 + 1 for k in range(1, p)])
        ok &= abs(val - (z0 ** n - 1)) < 1e-9
check("cours VI : X^n − 1 = ∏(X − e^{2ikπ/n}) et factorisation réelle (n impair / pair), n ≤ 12", ok)
check("cours VI : X⁶ − 1 = (X − 1)(X + 1)(X² − X + 1)(X² + X + 1)", zero(X ** 6 - 1 - (X - 1) * (X + 1) * (X ** 2 - X + 1) * (X ** 2 + X + 1)))
check("cours VI : X⁴ + 1 = (X² − √2X + 1)(X² + √2X + 1) = (X² + 1)² − 2X²",
      zero(X ** 4 + 1 - (X ** 2 - sp.sqrt(2) * X + 1) * (X ** 2 + sp.sqrt(2) * X + 1)) and zero((X ** 2 + 1) ** 2 - 2 * X ** 2 - X ** 4 - 1))
check("cours VI : racines de X⁴ + 1 : e^{±iπ/4}, e^{±3iπ/4}", all(abs(cmath.exp(1j * math.pi * k / 4) ** 4 + 1) < 1e-12 for k in (1, 3, -1, -3)))
ok = True
for _ in range(100):
    zs = random.sample([complex(a, b) for a in range(-3, 4) for b in range(1, 4)], 2)
    mu = [random.randint(1, 3) for _ in zs]
    p = sp.expand(sp.prod([((X - sp.nsimplify(z.real)) ** 2 + sp.nsimplify(z.imag) ** 2) ** m for z, m in zip(zs, mu)]) * (X - random.randint(-3, 3)))
    for z, m in zip(zs, mu):
        zc = sp.nsimplify(z.real) + I * sp.nsimplify(z.imag)
        for zz in (zc, sp.conjugate(zc)):
            vals = [sp.expand(sp.diff(p, X, k).subs(X, zz)) for k in range(m + 1)]
            ok &= all(v == 0 for v in vals[:m]) and vals[m] != 0
check("cours VI : racines conjuguées d'un polynôme réel de même multiplicité (100 tirages)", ok)
ok = True
for _ in range(200):
    p = poly_alea(random.choice([1, 3, 5, 7]), -6, 6)
    ok &= sp.Poly(p, X).count_roots() >= 1
check("cours VI : un polynôme réel de degré impair a une racine réelle (200 tirages)", ok)
check("cours VI : X² + 1 et X(X² + 1) : pas de racine réelle commune, PGCD X² + 1", sp.gcd(X ** 2 + 1, X * (X ** 2 + 1)) == X ** 2 + 1)
ok = True
for _ in range(100):
    p = poly_alea(random.randint(2, 5), -4, 4)
    ok &= (sp.gcd(p, sp.diff(p, X)).is_number) == (sp.discriminant(p, X) != 0)
check("cours VI : racines toutes simples ⇔ P ∧ P′ = 1 (100 tirages)", ok)

# ======================================================================
# COURS — VII. Lagrange, erreur, Runge
# ======================================================================
xs, ys = FIG.LAG_COURS
Pl = sp.interpolate(list(zip(xs, ys)), X)
check("cours VII : points (−1, 4), (1, 0), (2, 1) → P = (X − 1)² ; dénominateurs 6, −2, 3",
      zero(Pl - (X - 1) ** 2) and (-1 - 1) * (-1 - 2) == 6 and (1 + 1) * (1 - 2) == -2 and (2 + 1) * (2 - 1) == 3
      and zero(sp.Rational(2, 3) * (X ** 2 - 3 * X + 2) + sp.Rational(1, 3) * (X ** 2 - 1) - (X - 1) ** 2))
check("figure c_lagrange_base : L_i(x_j) = δ_ij", all(abs(FIG.lagrange_L(xs, i, xs[j]) - (1 if i == j else 0)) < 1e-12 for i in range(3) for j in range(3)))
ok = True
for _ in range(60):
    n = random.randint(2, 6)
    pts = random.sample(range(-8, 9), n)
    vals = [random.randint(-5, 5) for _ in pts]
    P0 = sp.interpolate(list(zip(pts, vals)), X)
    N = sp.prod([X - p for p in pts])
    Rr = poly_alea(random.randint(0, 2))
    Q = sp.expand(P0 + N * Rr)
    ok &= all(Q.subs(X, p) == v for p, v in zip(pts, vals)) and sp.degree(P0, X) <= n - 1 and zero(sp.rem(Q, N, X) - P0)
check("cours VII : existence, unicité, description P + NR, P = reste de Q par N (60 tirages)", ok)
ok = True
for f, df in ((sp.exp(xr), lambda n: sp.exp(xr)), (sp.sin(xr), lambda n: sp.diff(sp.sin(xr), xr, n)), (sp.log(xr + 2), lambda n: sp.diff(sp.log(xr + 2), xr, n))):
    for n in (2, 3, 4):
        pts = sorted(random.sample([k / 10 for k in range(0, 21)], n))
        P0 = sp.interpolate([(p, f.subs(xr, p)) for p in pts], X)
        Mn = max(abs(float(df(n).subs(xr, v / 100))) for v in range(0, 201))
        for v in [k / 50 for k in range(0, 101)]:
            err = abs(float(f.subs(xr, v) - P0.subs(X, v)))
            ok &= err <= Mn / factorial(n) * abs(np.prod([v - p for p in pts])) * (1 + 1e-6) + 1e-12
check("cours VII : majoration de l'erreur d'interpolation (exp, sin, ln, n = 2, 3, 4)", ok)
n11 = FIG.noeuds_runge(11)
grille = np.linspace(-5, 5, 4001)
P11 = np.array([FIG.lagrange_P(n11, [FIG.runge(v) for v in n11], g) for g in grille])
check("figure c_runge : l'interpolation en 11 points monte à presque 2 près des bords (max entre 1,8 et 2)",
      1.8 < P11.max() < 2.0 and abs(grille[P11.argmax()]) > 4.5)

# ======================================================================
# COURS — VIII et IX. Fractions rationnelles, éléments simples
# ======================================================================
check("cours VIII : (X² − 4)/(X² + X − 6) = (X + 2)/(X + 3)", sp.cancel((X ** 2 - 4) / (X ** 2 + X - 6)) == (X + 2) / (X + 3))
Fc = X ** 3 / (X ** 2 - 1)
check("cours VIII : X³/(X² − 1) irréductible, partie entière X, reste X, = X + (1/2)/(X − 1) + (1/2)/(X + 1)",
      sp.gcd(X ** 3, X ** 2 - 1) == 1 and sp.div(X ** 3, X ** 2 - 1, X) == (X, X)
      and sp.simplify(sp.apart(Fc, X) - (X + sp.Rational(1, 2) / (X - 1) + sp.Rational(1, 2) / (X + 1))) == 0)
check("cours VIII : x/(x² − 1) → 0 en ±∞", sp.limit(x / (x ** 2 - 1), x, sp.oo) == 0 and sp.limit(x / (x ** 2 - 1), x, -sp.oo) == 0)
ok = True
for _ in range(80):
    p, q = poly_alea(random.randint(0, 5)), poly_alea(random.randint(1, 4))
    E, Rr = sp.div(p, q, X)
    G = sp.cancel(Rr / q)
    num, den = sp.fraction(sp.together(G))
    ok &= (Rr == 0) or sp.degree(num, X) < sp.degree(den, X)
    ok &= sp.simplify(p / q - E - Rr / q) == 0
check("cours VIII : partie entière = quotient, F − E de degré < 0 (80 tirages)", ok)
check("cours IX : 1/(x² − 4) = (1/4)(1/(x − 2) − 1/(x + 2))", sp.simplify(1 / (x ** 2 - 4) - sp.Rational(1, 4) * (1 / (x - 2) - 1 / (x + 2))) == 0)
ok = True
for _ in range(80):
    lam = random.sample(range(-5, 6), random.randint(1, 4))
    Q = sp.expand(sp.prod([X - l for l in lam]))
    p = poly_alea(random.randint(0, len(lam) - 1))
    if any(p.subs(X, l) == 0 for l in lam):
        continue
    dec = sp.apart(p / Q, X)
    for l in lam:
        coef = sp.limit((X - l) * dec, X, l)
        ok &= coef == p.subs(X, l) / sp.diff(Q, X).subs(X, l)
check("cours IX : coefficient d'un pôle simple = P(λ)/Q′(λ) (tirages)", ok)
check("cours IX : 1/(X(X − 1)²) = 1/X − 1/(X − 1) + 1/(X − 1)² ; F(2) = 1/2",
      sp.simplify(1 / (X * (X - 1) ** 2) - (1 / X - 1 / (X - 1) + 1 / (X - 1) ** 2)) == 0 and sp.Rational(1, 2) - 1 + 1 == sp.Rational(1, 2))
check("cours IX : X/((X − 1)(X² + 1)) = (1/2)(1/(X − 1) − (X − 1)/(X² + 1)) ; i/(i − 1) = (1 − i)/2",
      sp.simplify(X / ((X - 1) * (X ** 2 + 1)) - sp.Rational(1, 2) * (1 / (X - 1) - (X - 1) / (X ** 2 + 1))) == 0
      and sp.simplify(I / (I - 1) - (1 - I) / 2) == 0)
ok = True
for _ in range(60):
    lam = random.sample(range(-5, 6), random.randint(1, 3))
    mu = [random.randint(1, 3) for _ in lam]
    c = random.choice([1, -2, 3])
    p = c * sp.prod([(X - l) ** m for l, m in zip(lam, mu)])
    ok &= sp.simplify(sp.diff(p, X) / p - sum(m / (X - l) for l, m in zip(lam, mu))) == 0
check("cours IX : P′/P = Σ m_k/(X − λ_k) (60 tirages)", ok)
check("cours IX : Σ 1/(2 − ω_k) = n 2^{n−1}/(2^n − 1), n = 1 … 12",
      all(abs(sum(1 / (2 - cmath.exp(2j * math.pi * k / n)) for k in range(n)) - n * 2 ** (n - 1) / (2 ** n - 1)) < 1e-10 for n in range(1, 13)))
G1 = x ** 2 / 2 + sp.log(x ** 2 - 1) / 2
check("cours IX : primitive de x³/(x² − 1) sur ]1 ; +∞[", sp.simplify(sp.diff(G1, x) - x ** 3 / (x ** 2 - 1)) == 0)
lam_ = sp.symbols("lambda")
check("cours IX : (1/(x − λ))^(k) = (−1)^k k!/(x − λ)^{k+1}, k ≤ 8",
      all(sp.simplify(sp.diff(1 / (x - lam_), x, k) - (-1) ** k * factorial(k) / (x - lam_) ** (k + 1)) == 0 for k in range(9)))
check("cours IX : dérivées k-ièmes de 1/(x² − 1), k ≤ 7",
      all(sp.simplify(sp.diff(1 / (x ** 2 - 1), x, k) - sp.Rational((-1) ** k * factorial(k), 2) * (1 / (x - 1) ** (k + 1) - 1 / (x + 1) ** (k + 1))) == 0 for k in range(8)))
check("cours IX : primitive de (bx + c)/(x² + px + q) : ln(x² + px + q) pour 2x + p",
      sp.simplify(sp.diff(sp.log(x ** 2 + 3 * x + 5), x) - (2 * x + 3) / (x ** 2 + 3 * x + 5)) == 0)

# ======================================================================
# FICHE
# ======================================================================
check("fiche : X⁴ + 1 = (X² − √2X + 1)(X² + √2X + 1)", zero(X ** 4 + 1 - (X ** 2 - sp.sqrt(2) * X + 1) * (X ** 2 + sp.sqrt(2) * X + 1)))
check("fiche : Σx_i² = σ1² − 2σ2", zero((a1 + b1 + X) ** 2 - 2 * (a1 * b1 + a1 * X + b1 * X) - (a1 ** 2 + b1 ** 2 + X ** 2)))
check("fiche : facteur réel X² − 2cos(2kπ/n)X + 1 = (X − ω)(X − ω̄)",
      all(abs((2 - cmath.exp(2j * math.pi * k / 7)) * (2 - cmath.exp(-2j * math.pi * k / 7)) - (4 - 4 * math.cos(2 * k * math.pi / 7) + 1)) < 1e-12 for k in range(1, 4)))

# ======================================================================
# EXERCICE nouveau-1
# ======================================================================
n_ = sp.symbols("n", integer=True, positive=True)
check("n1 Q1 : (X + 1)^n − (X − 1)^n de degré n − 1, coefficient dominant 2n (n ≤ 15)",
      all(sp.degree(sp.expand((X + 1) ** n - (X - 1) ** n), X) == n - 1 and sp.LC(sp.expand((X + 1) ** n - (X - 1) ** n), X) == 2 * n for n in range(1, 16)))
ok = True
for _ in range(100):
    p = poly_alea(random.randint(1, 7))
    d = sp.degree(p, X)
    dd = sp.expand(p.subs(X, X + 1) - p)
    ok &= sp.degree(dd, X) == d - 1 and sp.LC(dd, X) == d * sp.LC(p, X)
check("n1 Q2 : deg(P(X + 1) − P(X)) = d − 1, coefficient dominant d a_d (100 tirages)", ok)
check("n1 Q2 : (X + 1)^k − X^k = kX^{k−1} + R_k, deg R_k < k − 1",
      all(sp.LC(sp.expand((X + 1) ** k - X ** k), X) == k and sp.degree(sp.expand((X + 1) ** k - X ** k - k * X ** (k - 1)), X) < k - 1 for k in range(2, 10)))
ok = True
for _ in range(100):
    p, q = poly_alea(random.randint(0, 5)), poly_alea(random.randint(0, 5))
    ok &= sp.degree(sp.expand(p ** 2), X) % 2 == 0 and sp.degree(sp.expand(X * q ** 2), X) % 2 == 1
check("n1 Q3 : deg P² pair, deg XQ² impair", ok)
aa, bb, cc = sp.symbols("aa bb cc")
sol4 = sp.solve(sp.Poly(sp.expand(aa * (aa * X + bb) + bb - (aa * X + bb)), X).all_coeffs(), [aa, bb], dict=True)
check("n1 Q4 : P∘P = P en degré 1 : seule solution a = 1, b = 0 (a ≠ 0) ; constantes et X conviennent",
      [s for s in sol4 if s[aa] != 0] == [{aa: 1, bb: 0}] and zero(X - X) and all(d * d != d for d in range(2, 10)))
eqs5 = sp.Poly(sp.expand((aa * X ** 4 + bb * X ** 2 + cc) - (X ** 2 + 1) * (aa * X ** 2 + bb * X + cc)), X).all_coeffs()
check("n1 Q5 : 2d = d + 2 ⇒ d = 2 ; b = 0, c = −a ; a(X⁴ − 1) = (X² + 1)a(X² − 1)",
      sp.solve(eqs5, [bb, cc], dict=True) == [{bb: 0, cc: -aa}] and [d for d in range(0, 20) if 2 * d == d + 2] == [2]
      and zero(aa * (X ** 4 - 1) - (X ** 2 + 1) * aa * (X ** 2 - 1)))
check("n1 Q5 : identification : (X² + 1)(aX² + bX + c) = aX⁴ + bX³ + (a + c)X² + bX + c",
      zero((X ** 2 + 1) * (aa * X ** 2 + bb * X + cc) - (aa * X ** 4 + bb * X ** 3 + (aa + cc) * X ** 2 + bb * X + cc)))

# ======================================================================
# EXERCICE nouveau-2
# ======================================================================
A2, B2 = 4 * X ** 4 + 2 * X ** 3 + X ** 2 - X + 3, 2 * X ** 2 - X + 1
q, r = sp.div(A2, B2, X)
check("n2 Q1 : Q = 2X² + 2X + 1/2, R = −(5/2)X + 5/2", q == 2 * X ** 2 + 2 * X + sp.Rational(1, 2) and zero(r - (-sp.Rational(5, 2) * X + sp.Rational(5, 2))))
s1 = sp.expand(A2 - 2 * X ** 2 * B2)
s2 = sp.expand(s1 - 2 * X * B2)
s3 = sp.expand(s2 - B2 / 2)
check("n2 Q1 : 2X²B = 4X⁴ − 2X³ + 2X², restes 4X³ − X² − X + 3, X² − 3X + 3, −(5/2)X + 5/2 ; 2XB, B/2",
      zero(2 * X ** 2 * B2 - (4 * X ** 4 - 2 * X ** 3 + 2 * X ** 2)) and s1 == 4 * X ** 3 - X ** 2 - X + 3
      and zero(2 * X * B2 - (4 * X ** 3 - 2 * X ** 2 + 2 * X)) and s2 == X ** 2 - 3 * X + 3
      and zero(B2 / 2 - (X ** 2 - X / 2 + sp.Rational(1, 2))) and zero(s3 - (-sp.Rational(5, 2) * X + sp.Rational(5, 2))))
Qd2, Rd2, et2 = FIG.DIV_EX2
check("figure n2_division : quotient et reste = texte", Qd2 == {2: 2, 1: 2, 0: Fraction(1, 2)} and Rd2 == {1: Fraction(-5, 2), 0: Fraction(5, 2)})
P2 = X ** 4 - 2 * X ** 3 - 3 * X ** 2 + 4 * X + 5
check("n2 Q2 : Horner en 3 : 1, 1, 0, 4, 17 ; P(3) = 81 − 54 − 27 + 12 + 5 = 17 ; P = (X − 3)(X³ + X² + 4) + 17",
      FIG.horner([1, -2, -3, 4, 5], 3) == [1, 1, 0, 4, 17] and P2.subs(X, 3) == 17 == 81 - 54 - 27 + 12 + 5
      and zero(P2 - (X - 3) * (X ** 3 + X ** 2 + 4) - 17))
check("n2 Q3 : schémas successifs 1, 4, 12 | 40 ; 1, 7 | 33 ; 1 | 10 ; 1",
      FIG.TAYLOR_EX2 == [[1, 1, 0, 4, 17], [1, 4, 12, 40], [1, 7, 33], [1, 10], [1]])
check("n2 Q3 : P = 17 + 40(X − 3) + 33(X − 3)² + 10(X − 3)³ + (X − 3)⁴ ; Taylor : P′(3) = 40, P″(3)/2 = 33, P‴(3)/6 = 10",
      zero(P2 - (17 + 40 * (X - 3) + 33 * (X - 3) ** 2 + 10 * (X - 3) ** 3 + (X - 3) ** 4))
      and [sp.diff(P2, X, k).subs(X, 3) / factorial(k) for k in range(5)] == [17, 40, 33, 10, 1]
      and zero(sp.diff(P2, X) - (4 * X ** 3 - 6 * X ** 2 - 6 * X + 4)) and zero(sp.diff(P2, X, 2) - (12 * X ** 2 - 12 * X - 6))
      and 108 - 54 - 18 + 4 == 40 and (108 - 36 - 6) // 2 == 33)
code2 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-2"], re.S)
cons2 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-2"], re.S)
check("n2 Q3 : programme exécuté, sortie = bloc console = [17, 40, 33, 10, 1]",
      len(code2) == 1 and len(cons2) == 1 and executer(code2[0]) == cons2[0].strip() == "[17, 40, 33, 10, 1]")
ns = {}
exec(code2[0].split("print(")[0], ns)
ok = all(ns["taylor"](sp.Poly(p, X).all_coeffs(), a) == [sp.diff(p, X, k).subs(X, a) / factorial(k) for k in range(sp.degree(p, X) + 1)]
         for p, a in [(poly_alea(random.randint(1, 6)), random.randint(-3, 3)) for _ in range(40)])
check("n2 Q3 : la fonction taylor donne les coefficients de Taylor (40 tirages)", ok)
check("n2 Q4 : reste de X^n par X² − 3X + 2 = (2^n − 1)X + 2 − 2^n, n ≤ 25",
      all(zero(sp.rem(X ** n, X ** 2 - 3 * X + 2, X) - ((2 ** n - 1) * X + 2 - 2 ** n)) for n in range(0, 26)))

# ======================================================================
# EXERCICE nouveau-3
# ======================================================================
r3 = [complex(z) for z in FIG.RACINES_EX3]
a3, b3, c3 = r3
check("n3 Q1 : σ1 = 0, σ2 = −1, σ3 = 1", abs(sum(r3)) < 1e-12 and abs(a3 * b3 + b3 * c3 + c3 * a3 + 1) < 1e-12 and abs(a3 * b3 * c3 - 1) < 1e-12)
check("n3 Q1 : Σa² = 2, Σ1/a = −1, Σa³ = 3",
      abs(sum(z * z for z in r3) - 2) < 1e-12 and abs(sum(1 / z for z in r3) + 1) < 1e-12 and abs(sum(z ** 3 for z in r3) - 3) < 1e-12)
check("n3 Q1 : une seule racine réelle ≈ 1,32 (figure)", sum(1 for z in r3 if abs(z.imag) < 1e-9) == 1
      and round(max(z.real for z in r3 if abs(z.imag) < 1e-9), 2) == 1.32 and sp.Poly(X ** 3 - X - 1, X).count_roots() == 1)
Q3 = X ** 3 - 2 * X ** 2 + X - 1
check("n3 Q2 : X³ − 2X² + X − 1 a pour racines a², b², c² ; Q(x²) = −P(x)P(−x) = (x³ − x)² − 1",
      all(abs(np.polyval([1, -2, 1, -1], z * z)) < 1e-10 for z in r3)
      and zero(Q3.subs(X, X ** 2) + (X ** 3 - X - 1) * ((-X) ** 3 + X - 1)) and zero((X ** 3 - X) ** 2 - 1 - Q3.subs(X, X ** 2)))
check("n3 Q2 : Σa²b² = σ2² − 2σ1σ3 = 1", abs(sum((u * v) ** 2 for u, v in ((a3, b3), (b3, c3), (c3, a3))) - 1) < 1e-12)
xx, yy, zz = sp.symbols("xx yy zz")
sol3 = sp.solve([xx + yy + zz - 2, xx ** 2 + yy ** 2 + zz ** 2 - 6, xx ** 3 + yy ** 3 + zz ** 3 - 8], [xx, yy, zz], dict=True)
perms = {tuple(p) for p in __import__("itertools").permutations((2, 1, -1))}
check("n3 Q3 : solutions = les 6 permutations de (2, 1, −1) ; σ2 = −1, σ3 = −2 ; T³ − 2T² − T + 2 = (T − 2)(T − 1)(T + 1)",
      {(s[xx], s[yy], s[zz]) for s in sol3} == perms and len(sol3) == 6 and 8 == 2 * 6 + 1 * 2 + 3 * (-2)
      and zero(X ** 3 - 2 * X ** 2 - X + 2 - (X - 2) * (X - 1) * (X + 1)))
al, be, la = sp.symbols("alpha beta lam")
sol34 = sp.solve([3 * al + be, 2 * al ** 2 + 3 * al * be + 7, 2 * al ** 2 * be + la], [al, be, la], dict=True)
check("n3 Q4 : α = ±1, β = −3α, λ = 6α³ = ±6", sorted((s[al], s[be], s[la]) for s in sol34) == [(-1, 3, -6), (1, -3, 6)]
      and zero(X ** 3 - 7 * X + 6 - (X - 1) * (X - 2) * (X + 3)) and zero(X ** 3 - 7 * X - 6 - (X + 1) * (X + 2) * (X - 3)))
check("n3 Q4 : relations de Viète pour α, 2α, β : 2α² + 3αβ = σ2", zero(al * 2 * al + al * be + 2 * al * be - (2 * al ** 2 + 3 * al * be)))

# ======================================================================
# EXERCICE nouveau-4
# ======================================================================
check("n4 Q1 : X⁴ + 4 = (X² − 2X + 2)(X² + 2X + 2) = (X² + 2)² − 4X² ; racines ±1 ± i ; Δ = −4",
      zero(X ** 4 + 4 - (X ** 2 - 2 * X + 2) * (X ** 2 + 2 * X + 2)) and zero((X ** 2 + 2) ** 2 - 4 * X ** 2 - X ** 4 - 4)
      and all(zero((s1_ + I * s2_) ** 4 + 4) for s1_ in (1, -1) for s2_ in (1, -1)) and 4 - 8 == -4)
check("n4 Q1 : racines √2 e^{i(π/4 + kπ/2)}", all(abs((math.sqrt(2) * cmath.exp(1j * (math.pi / 4 + k * math.pi / 2))) ** 4 + 4) < 1e-12 for k in range(4)))
check("n4 Q2 : X² + X + 1 | X^{2n} + X^n + 1 ⇔ 3 ∤ n (n ≤ 40), jamais (X² + X + 1)²",
      all((sp.rem(X ** (2 * n) + X ** n + 1, X ** 2 + X + 1, X) == 0) == (n % 3 != 0) for n in range(1, 41))
      and all(sp.rem(X ** (2 * n) + X ** n + 1, (X ** 2 + X + 1) ** 2, X) != 0 for n in range(1, 41)))
jj = sp.exp(2 * sp.pi * I / 3)
check("n4 Q2 : P_n′(j) = n j^{n−1}(2j^n + 1)", all(abs(complex(sp.N(sp.diff(X ** (2 * n) + X ** n + 1, X).subs(X, jj) - n * jj ** (n - 1) * (2 * jj ** n + 1)))) < 1e-10 for n in range(1, 10)))
ok = True
for n in range(2, 16):
    w = [cmath.exp(2j * math.pi * k / n) for k in range(1, n)]
    for z0 in (0.4 + 0.3j, -0.8, 1.7j):
        ok &= abs(np.prod([z0 - wk for wk in w]) - sum(z0 ** k for k in range(n))) < 1e-9
    ok &= abs(np.prod([1 - wk for wk in w]) - n) < 1e-9
    ok &= abs(np.prod([math.sin(k * math.pi / n) for k in range(1, n)]) - n / 2 ** (n - 1)) < 1e-12
    ok &= all(abs(abs(1 - cmath.exp(2j * math.pi * k / n)) - 2 * math.sin(k * math.pi / n)) < 1e-12 for k in range(1, n))
check("n4 Q3 : 1 + X + … + X^{n−1} = ∏(X − ω^k), ∏(1 − ω^k) = n, ∏sin(kπ/n) = n/2^{n−1}, |1 − ω^k| = 2sin(kπ/n), n ≤ 15", ok)
check("n4 Q3 : 1 − e^{2iθ} = −2i sinθ e^{iθ} ; n = 6 : 1·√3·2·√3·1 = 6 ; n = 3 : 3/4",
      all(abs(1 - cmath.exp(2j * th) - (-2j * math.sin(th) * cmath.exp(1j * th))) < 1e-12 for th in (0.3, 1.1, 2.5))
      and abs(1 * math.sqrt(3) * 2 * math.sqrt(3) * 1 - 6) < 1e-12 and abs(math.sin(math.pi / 3) * math.sin(2 * math.pi / 3) - 0.75) < 1e-12)
cordes = [math.dist((1.9, 0), (1.9 * math.cos(k * math.pi / 3), 1.9 * math.sin(k * math.pi / 3))) / 1.9 for k in range(1, 6)]
check("figure n4_cordes : longueurs 1, √3, 2, √3, 1", all(abs(a - b) < 1e-9 for a, b in zip(cordes, [1, math.sqrt(3), 2, math.sqrt(3), 1])))
P4 = (X ** 2 - 2 * X + 2) ** 2 * (X - 2)
check("n4 Q4 : (X² − 2X + 2)² = X⁴ − 4X³ + 8X² − 8X + 4 ; P = X⁵ − 6X⁴ + 16X³ − 24X² + 20X − 8",
      zero((X ** 2 - 2 * X + 2) ** 2 - (X ** 4 - 4 * X ** 3 + 8 * X ** 2 - 8 * X + 4)) and zero(P4 - (X ** 5 - 6 * X ** 4 + 16 * X ** 3 - 24 * X ** 2 + 20 * X - 8)))
check("n4 Q4 : 1 ± i racines exactement doubles, 2 simple ; (X − 1 − i)(X − 1 + i) = X² − 2X + 2",
      all([zero(sp.diff(P4, X, k).subs(X, z)) for k in range(3)] == [True, True, False] for z in (1 + I, 1 - I))
      and P4.subs(X, 2) == 0 and sp.diff(P4, X).subs(X, 2) != 0 and zero((X - 1 - I) * (X - 1 + I) - (X ** 2 - 2 * X + 2)))

# ======================================================================
# EXERCICE nouveau-5
# ======================================================================
ok = True
for n in range(1, 16):
    Pn = n * X ** (n + 1) - (n + 1) * X ** n + 1
    Qn = sum((k + 1) * X ** k for k in range(n))
    ok &= zero(Pn - (X - 1) ** 2 * Qn) and Pn.subs(X, 1) == 0 and sp.diff(Pn, X).subs(X, 1) == 0
    ok &= sp.diff(Pn, X, 2).subs(X, 1) == n * (n + 1) and Qn.subs(X, 1) == n * (n + 1) // 2
    ok &= zero((X - 1) * Qn - (n * X ** n - sum(X ** k for k in range(n))))
    ok &= zero(sp.diff(Pn, X) - n * (n + 1) * X ** (n - 1) * (X - 1)) and zero(sp.diff(Pn, X) - n * (n + 1) * (X ** n - X ** (n - 1)))
    ok &= n * (n + 1) * (n - (n - 1)) == n * (n + 1)
    ok &= zero(sp.diff(Pn, X, 2) - n * (n + 1) * (n * X ** (n - 1) - (n - 1) * X ** (n - 2)))
check("n5 Q1 : P_n = (X − 1)² Q_n, P_n″(1) = n(n + 1), Q_n(1) = n(n + 1)/2, (X − 1)Q_n = nX^n − ΣX^k (n ≤ 15)", ok)
c0, c1_, c2_, c3_ = sp.symbols("c0 c1 c2 c3")
Pg = c3_ * X ** 3 + c2_ * X ** 2 + c1_ * X + c0
sol5 = sp.solve([Pg.subs(X, 1) + 1, sp.diff(Pg, X).subs(X, 1), Pg.subs(X, -1) - 1, sp.diff(Pg, X).subs(X, -1)], [c0, c1_, c2_, c3_], dict=True)
P5 = (X ** 3 - 3 * X) / 2
check("n5 Q2 : unique solution P = (X³ − 3X)/2 ; P + 1 = (X − 1)²(X + 2)/2 ; P − 1 = (X + 1)²(X − 2)/2",
      len(sol5) == 1 and zero(Pg.subs(sol5[0]) - P5) and zero(P5 + 1 - (X - 1) ** 2 * (X + 2) / 2) and zero(P5 - 1 - (X + 1) ** 2 * (X - 2) / 2))
check("figure n5_contacts : P(−1) = 1, P(1) = −1, P(2) = 1, P(−2) = −1", [FIG.P_EX5(v) for v in (-1, 1, 2, -2)] == [1, -1, 1, -1])
ok = True
for n in range(1, 16):
    En = sum(X ** k / sp.factorial(k) for k in range(n + 1))
    ok &= zero(En - sp.diff(En, X) - X ** n / sp.factorial(n)) and sp.gcd(En, sp.diff(En, X)).is_number
    ok &= len(set(np.round(np.roots([float(1 / factorial(k)) for k in range(n, -1, -1)]), 6))) == n
check("n5 Q3 : E_n − E_n′ = X^n/n!, E_n ∧ E_n′ = 1, n racines distinctes (n ≤ 15)", ok)
check("n5 Q3 : E_2 a pour discriminant −1", sp.discriminant(1 + X + X ** 2 / 2, X) == -1)
ok = True
for _ in range(60):
    p = poly_alea(random.randint(1, 6))
    a = random.randint(-3, 3)
    for k in range(0, 5):
        ok &= zero(sp.diff((X - a) * sp.diff(p, X), X, k) - ((X - a) * sp.diff(p, X, k + 1) + k * sp.diff(p, X, k)))
check("n5 Q4 : ((X − a)P′)^(k) = (X − a)P^(k+1) + kP^(k) (Leibniz, 60 tirages)", ok)
ok = True
for n in range(1, 6):
    cs = sp.symbols(f"d0:{n + 1}")
    Pgen = sum(cs[k] * X ** k for k in range(n + 1))
    eqs = sp.Poly(sp.expand(n * Pgen - (X - a_) * sp.diff(Pgen, X)), X).all_coeffs()
    sol = sp.solve(eqs, cs[:n], dict=True)
    ok &= len(sol) == 1 and sp.simplify(Pgen.subs(sol[0]) - cs[n] * (X - a_) ** n) == 0
    ok &= sp.rem(sp.expand((X - a_) ** n), sp.expand(n * (X - a_) ** (n - 1)), X) == 0
check("n5 Q4 : nP = (X − a)P′ ⇔ P = c(X − a)^n (n ≤ 5), et P′ | P pour ces polynômes", ok)

# ======================================================================
# EXERCICE nouveau-6
# ======================================================================
A6, B6 = X ** 5 + 2 * X ** 3 + X ** 2 + X + 1, X ** 4 - X ** 3 + 2 * X ** 2 - X + 1
A61, B61 = X ** 3 + X + 1, X ** 2 - X + 1
check("n6 Q1 : divisions : A = (X + 1)B + X³ + X ; B = (X − 1)(X³ + X) + X² + 1 ; X³ + X = X(X² + 1)",
      sp.div(A6, B6, X) == (X + 1, X ** 3 + X) and sp.div(B6, X ** 3 + X, X) == (X - 1, X ** 2 + 1) and sp.div(X ** 3 + X, X ** 2 + 1, X) == (X, 0)
      and zero((X - 1) * (X ** 3 + X) - (X ** 4 - X ** 3 + X ** 2 - X)))
check("n6 Q1 : A ∧ B = X² + 1", sp.gcd(A6, B6) == X ** 2 + 1)
ok = True
for row in FIG.EUCLIDE_EX6:
    R, U, V = (_lit(row[j], A6, B6) for j in (1, 3, 4))
    ok &= zero(A6 * U + B6 * V - R)
check("figure n6_tableau : chaque ligne vérifie R = AU + BV ; quotients X + 1, X − 1, X",
      ok and [_lit(r[2], A6, B6) for r in FIG.EUCLIDE_EX6 if r[2]] == [X + 1, X - 1, X])
check("n6 Q2 : (1 − X)A = −X⁶ + X⁵ − 2X⁴ + X³ + 1 ; X²B = X⁶ − X⁵ + 2X⁴ − X³ + X² ; somme X² + 1",
      zero((1 - X) * A6 - (-X ** 6 + X ** 5 - 2 * X ** 4 + X ** 3 + 1)) and zero(X ** 2 * B6 - (X ** 6 - X ** 5 + 2 * X ** 4 - X ** 3 + X ** 2))
      and zero((1 - X) * A6 + X ** 2 * B6 - (X ** 2 + 1)))
check("n6 Q2 : ligne 4 : U_4 = X² − X + 1 = B_1, V_4 = −X³ − X − 1 = −A_1, AU_4 + BV_4 = 0",
      zero(1 - X * (1 - X) - (X ** 2 - X + 1)) and zero(-X - 1 - X * X ** 2 - (-X ** 3 - X - 1)) and zero(A6 * B61 - B6 * A61))
w6 = cmath.exp(1j * math.pi / 3)
check("n6 Q3 : A = (X² + 1)A_1, B = (X² + 1)B_1 ; (X + 1)B_1 = X³ + 1 ; A_1(ω) = ω, A_1(ω̄) = ω̄ ; (1 − X)A_1 + X²B_1 = 1",
      zero(A6 - (X ** 2 + 1) * A61) and zero(B6 - (X ** 2 + 1) * B61) and zero((X + 1) * B61 - (X ** 3 + 1))
      and abs(np.polyval([1, -1, 1], w6)) < 1e-12 and abs(np.polyval([1, 0, 1, 1], w6) - w6) < 1e-12
      and abs(np.polyval([1, 0, 1, 1], w6.conjugate()) - w6.conjugate()) < 1e-12 and zero((1 - X) * A61 + X ** 2 * B61 - 1) and sp.gcd(A61, B61) == 1)
check("n6 Q3 : A ∨ B = (X² + 1)(X³ + X + 1)(X² − X + 1)", zero(sp.lcm(A6, B6) - (X ** 2 + 1) * A61 * B61))
ok = True
for _ in range(40):
    K = poly_alea(random.randint(0, 3))
    U, V = 1 - X + K * B61, X ** 2 - K * A61
    ok &= zero(A61 * U + B61 * V - 1) and sp.degree(sp.expand(U), X) >= 2
check("n6 Q4 : (1 − X + KB_1, X² − KA_1) solutions ; deg U ≥ 2 si K ≠ 0 (40 tirages)", ok)
ok = True
for _ in range(40):
    U = poly_alea(random.randint(0, 4))
    V, Rv = sp.div(1 - A61 * U, B61, X)
    if Rv == 0:
        ok &= sp.rem(U - (1 - X), B61, X) == 0
check("n6 Q4 : toute solution vérifie U ≡ 1 − X modulo B_1", ok and sp.rem(1 - X, B61, X) == 1 - X)

# ======================================================================
# EXERCICE nouveau-7
# ======================================================================
pts7 = FIG.PTS_EX7
P7 = sp.interpolate(pts7, X)
check("n7 Q1 : P = (X − 1)²(X + 1) = X³ − X² − X + 1 ; dénominateurs 2 et 6",
      zero(P7 - (X - 1) ** 2 * (X + 1)) and zero(P7 - (X ** 3 - X ** 2 - X + 1)) and (0 + 1) * (0 - 1) * (0 - 2) == 2 and (2 + 1) * 2 * (2 - 1) == 6
      and zero((X ** 2 - 1) * (X - 2) / 2 + 3 * (X + 1) * X * (X - 1) / 6 - P7))
check("figure n7 : P_EX7 passe par les quatre points", all(abs(FIG.P_EX7(a) - b) < 1e-12 for a, b in pts7))
N7 = (X + 1) * X * (X - 1) * (X - 2)
check("n7 Q2 : P + N = (X² − 1)(X² − X − 1)", zero(P7 + N7 - (X ** 2 - 1) * (X ** 2 - X - 1)))
ok = True
for n in range(2, 8):
    pts = random.sample(range(-9, 10), n)
    Ls = [sp.prod([(X - pts[j]) / sp.Integer(pts[i] - pts[j]) for j in range(n) if j != i]) for i in range(n)]
    ok &= zero(sum(Ls) - 1) and zero(sum(p * L for p, L in zip(pts, Ls)) - X)
    if n >= 3:
        ok &= not sp.gcd(sp.numer(sp.together(Ls[0])), sp.numer(sp.together(Ls[1]))).is_number
    else:
        ok &= sp.gcd(sp.numer(sp.together(Ls[0])), sp.numer(sp.together(Ls[1]))).is_number
check("n7 Q3 : ΣL_i = 1, Σx_iL_i = X ; L_1 ∧ L_2 ≠ 1 pour n ≥ 3, = 1 pour n = 2", ok)
check("n7 Q4 : B_k(m) = C(m, k) (0 si k > m)", all(sp.prod([sp.Integer(m - j) for j in range(k)]) / factorial(k) == comb(m, k) for m in range(12) for k in range(14)))
ok = True
for n in range(0, 13):
    Pn = sp.interpolate([(k, 2 ** k) for k in range(n + 1)], X) if n > 0 else sp.Integer(1)
    Sn = sum(sp.prod([(X - j) for j in range(k)]) / factorial(k) for k in range(n + 1))
    ok &= zero(Pn - Sn) and Pn.subs(X, n + 1) == 2 ** (n + 1) - 1
check("n7 Q4 : P = ΣB_k et P(n + 1) = 2^{n+1} − 1 (n ≤ 12)", ok)
check("figure n7_puissances : P = (x³ + 5x + 6)/6 interpole 2^k en 0..3, P(4) = 15",
      all(abs(FIG.P_EX7_PUISS(k) - 2 ** k) < 1e-12 for k in range(4)) and abs(FIG.P_EX7_PUISS(4) - 15) < 1e-12)

# ======================================================================
# EXERCICE nouveau-8
# ======================================================================
F8 = (X ** 5 + X) / (X ** 4 - X ** 2)
check("n8 Q1 : forme irréductible (X⁴ + 1)/(X³ − X), PGCD 1, degré 1",
      sp.cancel(F8) == (X ** 4 + 1) / (X ** 3 - X) and sp.gcd(X ** 4 + 1, X ** 3 - X) == 1 and 4 - 3 == 1
      and zero(X ** 5 + X - X * (X ** 4 + 1)) and zero(X ** 4 - X ** 2 - X ** 2 * (X - 1) * (X + 1)))
check("n8 Q1 : zéros e^{±iπ/4}, e^{±3iπ/4} (simples, non réels), pôles 0, 1, −1 simples",
      sp.Poly(X ** 4 + 1, X).count_roots() == 0 and sp.discriminant(X ** 4 + 1, X) != 0 and sp.discriminant(X ** 3 - X, X) != 0
      and all(abs(cmath.exp(1j * k * math.pi / 4) ** 4 + 1) < 1e-12 for k in (1, -1, 3, -3)))
check("n8 Q2 : X⁴ + 1 = X(X³ − X) + X² + 1 ; Q′ = 3X² − 1 ; a = −1, b = c = 1",
      sp.div(X ** 4 + 1, X ** 3 - X, X) == (X, X ** 2 + 1) and [sp.Rational(v ** 2 + 1, 3 * v ** 2 - 1) for v in (0, 1, -1)] == [-1, 1, 1])
check("n8 Q2 : F = X − 1/X + 1/(X − 1) + 1/(X + 1)", sp.simplify(sp.cancel(F8) - (X - 1 / X + 1 / (X - 1) + 1 / (X + 1))) == 0)
check("n8 Q2 : x(x² + 1)/(x³ − x) → 1 ; F(x) − x → 0 ; signe de x³ − x",
      sp.limit(x * (x ** 2 + 1) / (x ** 3 - x), x, sp.oo) == 1 and sp.limit((x ** 4 + 1) / (x ** 3 - x) - x, x, sp.oo) == 0
      and all((v ** 3 - v > 0) == (-1 < v < 0 or v > 1) for v in (-2, -0.5, 0.5, 2)))
G8 = x ** 2 / 2 + sp.log((x ** 2 - 1) / x)
check("n8 Q3 : G(x) = x²/2 + ln((x² − 1)/x) primitive de F sur ]1 ; +∞[", sp.simplify(sp.diff(G8, x) - (x ** 4 + 1) / (x ** 3 - x)) == 0)
H8 = 1 / (X * (X ** 2 + 1))
check("n8 Q4 : sur C : 1/X − (1/2)/(X − i) − (1/2)/(X + i) ; Q′ = 3X² + 1 ; Q′(±i) = −2",
      sp.simplify(H8 - (1 / X - sp.Rational(1, 2) / (X - I) - sp.Rational(1, 2) / (X + I))) == 0
      and zero(sp.diff(X ** 3 + X, X) - (3 * X ** 2 + 1)) and (3 * X ** 2 + 1).subs(X, I) == -2)
check("n8 Q4 : sur R : 1/X − X/(X² + 1) ; primitive ln x − (1/2)ln(x² + 1) = ln(x/√(x² + 1))",
      sp.simplify(H8 - (1 / X - X / (X ** 2 + 1))) == 0
      and sp.simplify(sp.diff(sp.log(x) - sp.log(x ** 2 + 1) / 2, x) - 1 / (x * (x ** 2 + 1))) == 0
      and sp.simplify(sp.expand_log(sp.log(x / sp.sqrt(x ** 2 + 1)), force=True) - (sp.log(x) - sp.log(x ** 2 + 1) / 2)) == 0)
check("figure n8_courbe : F_ex8 = (x⁴ + 1)/(x³ − x)", all(abs(FIG.F_ex8(v) - (v ** 4 + 1) / (v ** 3 - v)) < 1e-12 for v in (-2.5, -0.5, 0.5, 2.5)))

# ======================================================================
# EXERCICE nouveau-9
# ======================================================================
ok = True
for n in range(1, 8):
    cs = sp.symbols(f"e0:{n + 1}")
    Pg = sum(cs[k] * X ** k for k in range(n + 1))
    ok &= zero((1 - X) * Pg - (cs[0] + sum((cs[k] - cs[k - 1]) * X ** k for k in range(1, n + 1)) - cs[n] * X ** (n + 1)))
check("n9 Q1a : (1 − X)P = a_0 + Σ(a_k − a_{k−1})X^k − a_nX^{n+1} (n ≤ 7)", ok)
ok_c = ok_d = ok_a = True
for _ in range(400):
    n = random.randint(1, 9)
    inc = sorted(random.uniform(0.1, 5) for _ in range(n + 1))       # a_0 ≤ … ≤ a_n
    ok_c &= all(abs(z) <= 1 + 1e-9 for z in np.roots(inc[::-1]))
    dec = inc[::-1]                                                  # a_0 ≥ … ≥ a_n
    ok_d &= all(abs(z) >= 1 - 1e-9 for z in np.roots(dec[::-1]))
    a = [random.uniform(0.1, 5) for _ in range(n + 1)]
    rat = [a[k] / a[k + 1] for k in range(n)]
    ok_a &= all(min(rat) - 1e-9 <= abs(z) <= max(rat) + 1e-9 for z in np.roots(a[::-1]))
check("n9 Q1 : coefficients croissants > 0 ⇒ |z| ≤ 1 (400 tirages)", ok_c)
check("n9 Q2 : coefficients décroissants > 0 ⇒ |z| ≥ 1 (400 tirages)", ok_d)
check("n9 Q3 : α ≤ |z| ≤ β (400 tirages)", ok_a)
check("n9 Q2 : z^n P(1/z) = P*(z) (polynôme renversé)",
      all(abs(z ** 3 * np.polyval([4, 3, 2, 1], 1 / z) - np.polyval([1, 2, 3, 4], z)) < 1e-9 for z in (0.7 + 0.2j, -1.3, 2j)))
m9 = sorted(abs(z) for z in FIG.RACINES_EX9)
rat9 = [Fraction(6, 4), Fraction(4, 3), Fraction(3, 2), Fraction(2, 1)]
check("n9 Q4a : quotients 3/2, 4/3, 3/2, 2 ; α = 4/3, β = 2 ; modules ≈ 1,48 et 1,65 ; Cauchy 7",
      min(rat9) == Fraction(4, 3) and max(rat9) == 2 and FIG.COEF_EX9 == [1, 2, 3, 4, 6] and 4 / 3 <= m9[0] and m9[-1] <= 2
      and round(m9[0], 2) == 1.48 and round(m9[-1], 2) == 1.65 and 1 + max(6, 4, 3, 2) == 7
      and sum(1 for z in FIG.RACINES_EX9 if abs(z.imag) > 1e-9) == 4)
check("n9 Q4b : racines de 1 + X + … + X^n de module 1 (n ≤ 12)", all(all(abs(abs(z) - 1) < 1e-9 for z in np.roots([1] * (n + 1))) for n in range(1, 13)))

# ======================================================================
# EXERCICE nouveau-10
# ======================================================================
ok = True
for a, b in ((0, 1), (-2, 3), (1, 1.01)):
    g = np.linspace(a, b, 20001)
    ok &= abs(np.max(np.abs((g - a) * (g - b))) - (b - a) ** 2 / 4) < 1e-9
check("n10 Q1a : max |(x − a)(x − b)| = (b − a)²/4 au milieu", ok)
ln1005, ln101 = math.log(1.005), math.log(1.01)
check("n10 Q1c : h²/8 = 1,25 × 10⁻⁵ ; ln 1,005 ≈ 0,004 987 54 ; ln 1,01 ≈ 0,009 950 33 ; moyenne ≈ 0,004 975 17 ; erreur ≈ 1,24 × 10⁻⁵",
      abs(1e-4 / 8 - 1.25e-5) < 1e-18 and round(ln1005, 8) == 0.00498754 and round(ln101, 8) == 0.00995033
      and round(ln101 / 2, 8) == 0.00497517 and round((ln1005 - ln101 / 2) * 1e5, 2) == 1.24 and ln1005 - ln101 / 2 < 1.25e-5)
gr = np.linspace(1, 2, 2001)
check("n10 Q1c : |ln″| ≤ 1 sur [1 ; 2] et erreur réelle ≤ h²/8 sur toute la table (échantillon)",
      all(1 / v ** 2 <= 1 for v in gr) and all(
          max(abs(math.log(u) - (math.log(x0) + (math.log(x0 + 0.01) - math.log(x0)) * (u - x0) / 0.01)) for u in np.linspace(x0, x0 + 0.01, 41)) <= 1.25e-5
          for x0 in np.arange(1, 2, 0.05)))
g = np.linspace(-1, 1, 200001)
ok = True
for a in np.linspace(0.05, 1, 40):
    M = np.max(np.abs(FIG.omega(a, g)))
    ok &= abs(M - max(2 * a ** 3 / (3 * math.sqrt(3)), 1 - a ** 2)) < 1e-6
check("n10 Q2a : max|ω_a| = max(2a³/(3√3), 1 − a²) (40 valeurs de a)", ok)
a_star = FIG.A_STAR
best = min(np.linspace(0.01, 1, 9901), key=lambda a: max(2 * a ** 3 / (3 * math.sqrt(3)), 1 - a ** 2))
check("n10 Q2b : a* = √3/2, max = 1/4 ; a = 1 : 2/(3√3) ≈ 0,385 ; gain ≈ 35 %",
      abs(best - math.sqrt(3) / 2) < 2e-4 and abs(2 * a_star ** 3 / (3 * math.sqrt(3)) - 0.25) < 1e-12 and abs(1 - a_star ** 2 - 0.25) < 1e-12
      and round(2 / (3 * math.sqrt(3)), 3) == 0.385 and round(1 - 0.25 / (2 / (3 * math.sqrt(3))), 2) == 0.35
      and sp.nsimplify(2 / (3 * sp.sqrt(3)) * 3 * sp.sqrt(3) / 8) == sp.Rational(1, 4))
check("n10 Q2b : ±√3/2, 0 = cos(5π/6), cos(π/2), cos(π/6)", abs(math.cos(math.pi / 6) - math.sqrt(3) / 2) < 1e-15 and abs(math.cos(5 * math.pi / 6) + math.sqrt(3) / 2) < 1e-15)
ok = True
for a in (1, sp.sqrt(3) / 2, sp.Rational(1, 2)):
    Pa = sp.interpolate([(-a, sp.sin(-a)), (0, 0), (a, sp.sin(a))], X)
    ok &= sp.simplify(Pa - sp.sin(a) / a * X) == 0
check("n10 Q3a : l'interpolé de sin en −a, 0, a est (sin a / a)x", ok)
e1 = max(abs(FIG.erreur_sin(1, v)) for v in g[::10])
e2 = max(abs(FIG.erreur_sin(a_star, v)) for v in g[::10])
check("n10 Q3b : bornes √3/27 ≈ 0,064 et 1/24 ≈ 0,042 ; erreurs réelles ≈ 0,060 et 0,040 ; erreurs ≤ bornes",
      round(math.sqrt(3) / 27, 3) == 0.064 and round(1 / 24, 3) == 0.042 and round(e1, 3) == 0.060 and round(e2, 3) == 0.040
      and e1 <= math.sqrt(3) / 27 and e2 <= 1 / 24 and abs(math.sqrt(3) / 27 - 2 / (3 * math.sqrt(3)) / 6) < 1e-15)

# ======================================================================
# EXERCICE nouveau-11
# ======================================================================
P11 = sp.expand(X * (X - 2) * (X - 2 * I))
D11 = sp.diff(P11, X)
z1 = (2 + sp.sqrt(2)) / 3 + (2 - sp.sqrt(2)) / 3 * I
z2 = (2 - sp.sqrt(2)) / 3 + (2 + sp.sqrt(2)) / 3 * I
check("n11 Q3 : P = X³ − (2 + 2i)X² + 4iX ; P′ = 3X² − (4 + 4i)X + 4i ; Δ = −16i = (2√2(1 − i))²",
      zero(P11 - (X ** 3 - (2 + 2 * I) * X ** 2 + 4 * I * X)) and zero(D11 - (3 * X ** 2 - (4 + 4 * I) * X + 4 * I))
      and zero((4 + 4 * I) ** 2 - 48 * I + 16 * I) and zero((2 * sp.sqrt(2) * (1 - I)) ** 2 + 16 * I) and zero((1 - I) ** 2 + 2 * I))
check("n11 Q3 : racines z1, z2 ; dans le triangle (x, y > 0, x + y = 4/3) ; coefficients (1/3, (2 ± √2)/6, (2 ∓ √2)/6)",
      zero(D11.subs(X, z1)) and zero(D11.subs(X, z2)) and sp.simplify(sp.re(z1) + sp.im(z1) - sp.Rational(4, 3)) == 0
      and all(float(sp.re(z)) > 0 and float(sp.im(z)) > 0 for z in (z1, z2))
      and sp.simplify(sp.Rational(1, 3) * 0 + (2 + sp.sqrt(2)) / 6 * 2 + (2 - sp.sqrt(2)) / 6 * 2 * I - z1) == 0
      and sp.simplify(sp.Rational(1, 3) + (2 + sp.sqrt(2)) / 6 + (2 - sp.sqrt(2)) / 6 - 1) == 0
      and all(abs(complex(sp.N(z)) - complex(a, b)) < 1e-12 for z, (a, b) in zip((z1, z2), FIG.RACINES_EX11)))
check("n11 Q5 : (z1 + z2)/2 = (2 + 2i)/3 = centre de gravité de 0, 2, 2i", sp.simplify((z1 + z2) / 2 - (2 + 2 * I) / 3) == 0)
ok = True
for _ in range(150):
    p_ = random.randint(2, 5)
    ra = random.sample([sp.Integer(a) + I * b for a in range(-3, 4) for b in range(-3, 4)], p_)
    mu = [random.randint(1, 3) for _ in ra]
    pe = sp.expand(sp.prod([(X - r) ** m for r, m in zip(ra, mu)]))
    # racines de P′ qui ne sont pas racines de P : celles de P′/∏(X − a_k)^{m_k − 1} (calcul exact)
    red = sp.quo(sp.diff(pe, X), sp.prod([(X - r) ** (m - 1) for r, m in zip(ra, mu)]), X)
    ok &= sp.rem(sp.diff(pe, X), sp.prod([(X - r) ** (m - 1) for r, m in zip(ra, mu)]), X) == 0
    rac = [complex(z) for z in sp.Poly(red, X).nroots(n=20, maxsteps=500)]
    rak = [complex(r) for r in ra]
    for z in rac:
        if min(abs(z - r) for r in rak) < 1e-9:
            continue
        s = sum(m / (z - r) for r, m in zip(rak, mu))
        ok &= abs(s) < 1e-8 * (1 + sum(m / abs(z - r) for r, m in zip(rak, mu)))
        mus = [m / abs(z - r) ** 2 for r, m in zip(rak, mu)]
        th = [v / sum(mus) for v in mus]
        ok &= abs(sum(tk * r for tk, r in zip(th, rak)) - z) < 1e-8 and all(tk >= 0 for tk in th)
check("n11 Q1–Q2 : Σ m_k/(z − a_k) = 0 et z = Σθ_k a_k, θ_k ≥ 0 (150 polynômes, multiplicités ≤ 3)", ok)
ok = True
for _ in range(150):
    p_ = random.randint(2, 5)
    ra = sorted(random.sample(range(-8, 9), p_))
    mu = [random.randint(1, 3) for _ in ra]
    pr = sp.expand(sp.prod([(X - r) ** m for r, m in zip(ra, mu)]))
    d = sp.diff(pr, X)
    rr_ = sp.real_roots(d)                      # racines réelles comptées avec multiplicité
    ok &= len(rr_) == sum(mu) - 1 == sp.degree(d, X) and all(ra[0] <= v <= ra[-1] for v in rr_)
    for r, m in zip(ra, mu):
        ok &= sum(1 for v in rr_ if v == r) == m - 1
    for k in range(p_ - 1):
        ok &= sum(1 for v in rr_ if ra[k] < v < ra[k + 1]) == 1
check("n11 Q4 : P scindé sur R ⇒ P′ scindé, a_k de multiplicité m_k − 1, une racine par intervalle (150 tirages)", ok)
ok = True
for _ in range(100):
    co = [complex(random.uniform(-4, 4), random.uniform(-4, 4)) for _ in range(random.randint(3, 8))]
    if abs(co[0]) < 0.1:
        continue
    r0, r1 = np.roots(co), np.roots(np.polyder(co))
    ok &= abs(np.mean(r0) - np.mean(r1)) < 1e-7
check("n11 Q5 : même moyenne des racines de P et P′ (100 tirages)", ok)
check("figure n11_rolle : racines de P′ : −0,5 et une dans ]−2 ; −0,5[ et ]−0,5 ; 1,5[",
      len(FIG.RACINES_DERIVEE_EX11) == 3 and abs(FIG.RACINES_DERIVEE_EX11[1] + 0.5) < 1e-9
      and -2 < FIG.RACINES_DERIVEE_EX11[0] < -0.5 and -0.5 < FIG.RACINES_DERIVEE_EX11[2] < 1.5)

# ======================================================================
# EXERCICE nouveau-12
# ======================================================================
check("n12 Q1 : 1/(X² + 1) = (1/(2i))(1/(X − i) − 1/(X + i)) ; coefficients 1/(2i) et −1/(2i)",
      sp.simplify(1 / (X ** 2 + 1) - (1 / (2 * I)) * (1 / (X - I) - 1 / (X + I))) == 0 and 1 / (2 * I) == -1 / (2 * (-I)))
f12 = 1 / (1 + xr ** 2)
ok = True
for n in range(0, 10):
    dn = sp.diff(f12, xr, n)
    ok &= sp.simplify(dn - (-1) ** n * factorial(n) * sp.im(1 / (xr - I) ** (n + 1))) == 0
check("n12 Q1 : f^(n)(x) = (−1)^n n! Im(1/(x − i)^{n+1}) (n ≤ 9)", ok)
ok = True
for n in range(0, 10):
    dn = sp.lambdify(xr, sp.diff(f12, xr, n))
    for th in (0.3, 0.9, 1.5707963, 2.2, 3.0):
        ok &= abs(dn(1 / math.tan(th)) - (-1) ** n * factorial(n) * math.sin(th) ** (n + 1) * math.sin((n + 1) * th)) < 1e-8 * factorial(n)
    ok &= all(abs((1 / math.tan(th) - 1j) - cmath.exp(-1j * th) / math.sin(th)) < 1e-12 for th in (0.3, 1.2, 2.9))
check("n12 Q2 : cotanθ − i = e^{−iθ}/sinθ et f^(n)(cotanθ) = (−1)^n n! sin^{n+1}θ sin((n + 1)θ)", ok)
ok = True
for n in range(1, 11):
    dn = sp.lambdify(xr, sp.diff(f12, xr, n))
    zs = [1 / math.tan(k * math.pi / (n + 1)) for k in range(1, n + 1)]
    ok &= all(abs(dn(zv)) < 1e-9 * factorial(n) for zv in zs) and len(set(round(v, 9) for v in zs)) == n
    gg = np.linspace(-6, 6, 3001)
    ok &= max(abs(dn(v)) for v in gg) <= factorial(n) * (1 + 1e-12)
    if n % 2 == 0:
        ok &= abs(abs(dn(0.0)) - factorial(n)) < 1e-9 * factorial(n)
check("n12 Q3 : zéros cotan(kπ/(n + 1)), distincts ; |f^(n)| ≤ n!, égalité en 0 pour n pair (n ≤ 10)", ok)
ok = True
for n in range(1, 13):
    Pn_txt = (-1) ** n * factorial(n) * sum((-1) ** p * comb(n + 1, 2 * p + 1) * X ** (n - 2 * p) for p in range(n // 2 + 1))
    Pn_vrai = sp.expand(sp.simplify(sp.diff(1 / (1 + X ** 2), X, n) * (1 + X ** 2) ** (n + 1)))
    ok &= zero(Pn_txt - Pn_vrai) and sp.degree(Pn_vrai, X) == n and sp.LC(Pn_vrai, X) == (-1) ** n * factorial(n + 1)
    ok &= sp.Poly(Pn_vrai, X).coeff_monomial(X ** (n - 1)) == 0
    if n >= 2:
        ok &= sp.Poly(Pn_vrai, X).coeff_monomial(X ** (n - 2)) == (-1) ** (n + 1) * factorial(n) * comb(n + 1, 3)
    ok &= zero(sp.expand(sp.im(sp.expand((xr + I) ** (n + 1)))) - sum((-1) ** p * comb(n + 1, 2 * p + 1) * xr ** (n - 2 * p) for p in range(n // 2 + 1)))
    # factorisation
    ok &= all(abs(float(Pn_vrai.subs(X, 1 / math.tan(k * math.pi / (n + 1))))) < 1e-6 * factorial(n + 1) for k in range(1, n + 1))
check("n12 Q4–Q5 : P_n (formule), degré n, coefficient dominant (−1)^n(n + 1)!, X^{n−1} : 0, X^{n−2} : (−1)^{n+1} n! C(n+1, 3), racines cotan (n ≤ 12)", ok)
check("n12 Q5 : P_3 = −24X³ + 24X = −24X(X − 1)(X + 1) ; cotan(π/4, π/2, 3π/4) = 1, 0, −1",
      zero(sp.expand(sp.simplify(sp.diff(1 / (1 + X ** 2), X, 3) * (1 + X ** 2) ** 4)) - (-24 * X ** 3 + 24 * X)) and zero(-24 * X ** 3 + 24 * X + 24 * X * (X - 1) * (X + 1))
      and abs(1 / math.tan(math.pi / 4) - 1) < 1e-12 and abs(math.cos(math.pi / 2) / math.sin(math.pi / 2)) < 1e-12)
check("n12 Q6 : σ2 = −C(n+1, 3)/(n + 1) = −n(n − 1)/6", all(Fraction(comb(n + 1, 3), n + 1) == Fraction(n * (n - 1), 6) for n in range(2, 40)))
check("n12 Q6 : Σcotan(kπ/(n + 1)) = 0 et Σcotan²(kπ/(n + 1)) = n(n − 1)/3 (n ≤ 40)",
      all(abs(sum(1 / math.tan(k * math.pi / (n + 1)) for k in range(1, n + 1))) < 1e-8
          and abs(sum(1 / math.tan(k * math.pi / (n + 1)) ** 2 for k in range(1, n + 1)) - n * (n - 1) / 3) < 1e-6 for n in range(2, 41)))
check("n12 retenir : Σ_{k=1}^{m} cotan²(kπ/(2m + 1)) = m(2m − 1)/3 (m ≤ 30)",
      all(abs(sum(1 / math.tan(k * math.pi / (2 * m + 1)) ** 2 for k in range(1, m + 1)) - m * (2 * m - 1) / 3) < 1e-7 for m in range(1, 31)))
check("figure n12_derivee : f3 = dérivée troisième de 1/(1 + x²), zéros −1, 0, 1, |f3| ≤ 6",
      all(abs(FIG.f3(v) - float(sp.diff(f12, xr, 3).subs(xr, v))) < 1e-12 for v in (-2.3, -0.7, 0.4, 1.9))
      and all(abs(FIG.f3(v)) < 1e-15 for v in (-1, 0, 1)) and max(abs(FIG.f3(v)) for v in np.linspace(-3, 3, 6001)) <= 6)
check("figure n12_cotan : abscisses √3, 1/√3, 0, −1/√3, −√3", all(abs(1 / math.tan(k * math.pi / 6) - v) < 1e-12 for k, v in
                                                                 ((1, math.sqrt(3)), (2, 1 / math.sqrt(3)), (4, -1 / math.sqrt(3)), (5, -math.sqrt(3)))))

# ======================================================================
# FIGURES — autres valeurs dessinées
# ======================================================================
pm = sp.expand((X + sp.Rational(5, 2)) ** 2 * (X + sp.Rational(1, 2)) * (X - sp.Rational(5, 2)) ** 3)
check("figure c_multiplicite : −2,5 double, −0,5 simple, 2,5 triple ; signes (touche / traverse / traverse à plat)",
      [sp.diff(pm, X, k).subs(X, -sp.Rational(5, 2)) == 0 for k in range(3)] == [True, True, False]
      and [sp.diff(pm, X, k).subs(X, -sp.Rational(1, 2)) == 0 for k in range(2)] == [True, False]
      and [sp.diff(pm, X, k).subs(X, sp.Rational(5, 2)) == 0 for k in range(4)] == [True, True, True, False]
      and FIG.P_mult(-2.6) > 0 and FIG.P_mult(-2.4) > 0 and FIG.P_mult(-0.6) > 0 and FIG.P_mult(-0.4) < 0
      and FIG.P_mult(2.4) < 0 and FIG.P_mult(2.6) > 0)
check("figure c_rationnelle : F_cours = x³/(x² − 1)", all(abs(FIG.F_cours(v) - v ** 3 / (v * v - 1)) < 1e-12 for v in (-2, 0.5, 3)))
check("figure n3_courbes : racines 1, 2, −3 et −1, −2, 3", all(v ** 3 - 7 * v + 6 == 0 for v in (1, 2, -3)) and all(v ** 3 - 7 * v - 6 == 0 for v in (-1, -2, 3)))
check("figure n4_x4plus4 : |±1 ± i| = √2 (cercle)", all(abs(abs(complex(a, b)) - math.sqrt(2)) < 1e-12 for a in (1, -1) for b in (1, -1)))
check("figure n10_omega : ω_1 et ω_{a*}", abs(FIG.omega(1, 0.5) - (0.125 - 0.5)) < 1e-12 and abs(FIG.omega(a_star, 0.5) - (0.125 - 0.75 * 0.5)) < 1e-12)

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    blocs = re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S)
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", all(len(l) <= 35 for c in blocs for l in c.splitlines()))
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Polynômes et fractions rationnelles") and FICHE.startswith("Titre: Polynômes et fractions rationnelles"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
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
    nq = len(re.findall(r"^\d+\. ", re.sub(r"```.*?```", "", en, flags=re.S), re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution",
          len(questions) == nq == nsol)
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
