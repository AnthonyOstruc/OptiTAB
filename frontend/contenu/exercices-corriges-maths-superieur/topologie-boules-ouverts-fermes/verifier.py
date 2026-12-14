# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de topologie : boules ouvertes et fermées, ouverts et fermés ».

    python -X utf8 contenu/exercices-corriges-maths-superieur/topologie-boules-ouverts-fermes/verifier.py

1. Inventaire : chaque formule de la page qui contient un nombre et une relation
   (=, <, >, ⩽, ⩾, ≈, ≠) doit figurer dans le registre ci-dessous, où elle est
   recalculée ou contrôlée (valeurs exactes avec sympy, inégalités entre normes
   et raisonnements sur les boules testés sur des milliers de points, avec
   plusieurs normes, intégrales recalculées). Une formule modifiée, ajoutée ou
   retirée est donc signalée.
2. Les résultats de chaque exercice sont recalculés indépendamment (intérieur,
   adhérence et frontière avec sympy, suites, approximations décimales,
   normes de fonctions).
3. Les figures sont faites avec les données de la page (points, rayons, suites,
   fonctions), et leurs textes alternatifs donnent les bonnes valeurs sans
   donner, dans les énoncés, les réponses.
4. Référencement et forme de la page (4 exercices, supérieur).
"""
import json
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp
from functools import cache

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi=""):
    ok(fragment in CORPS, f"absent du texte : {quoi or fragment}")


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

rng = random.Random(20261214)
R2 = math.sqrt(2)
ts, tn = sp.symbols("t n", positive=True)


# ---------------------------------------------------------------- normes de test
def n1(u):
    return sum(abs(c) for c in u)


def n2(u):
    return math.sqrt(sum(c * c for c in u))


def ninf(u):
    return max(abs(c) for c in u)


def npond(u):
    """Une norme « quelconque » de plus : 3|u₁| + |u₂ − u₁| (+ |u₃|)."""
    return 3 * abs(u[0]) + abs(u[1] - u[0]) + sum(abs(c) for c in u[2:])


NORMES = (n1, n2, ninf, npond)


def vec(dim=2, amp=4.0):
    return tuple(rng.uniform(-amp, amp) for _ in range(dim))


def plus(u, v, k=1.0):
    return tuple(a + k * b for a, b in zip(u, v))


def moins(u, v):
    return tuple(a - b for a, b in zip(u, v))


def fois(k, u):
    return tuple(k * a for a in u)


EPS = 1e-12
N_ECH = 3000


def pour_tout(pred, n=N_ECH, dim=2, amp=4.0):
    return all(pred(vec(dim, amp)) for _ in range(n))


# ---------------------------------------------------------------- raisonnements testés sur des points
@cache
def boule_ouverte_ouverte():
    """Ex1 q4 : pour x ∈ B(a, r) et ρ = r − ‖x − a‖, B(x, ρ) ⊂ B(a, r) (4 normes, dimensions 2 et 3)."""
    for N in NORMES:
        for dim in (2, 3):
            for _ in range(300):
                a, r = vec(dim), rng.uniform(0.2, 3)
                x = plus(a, vec(dim, r))
                if N(moins(x, a)) >= r:
                    continue
                rho = r - N(moins(x, a))
                for _ in range(10):
                    d = vec(dim, 1)
                    y = plus(x, fois(rng.uniform(0, 0.999) * rho / max(N(d), EPS), d))
                    if not N(moins(y, a)) < r + EPS:
                        return False
    return True


@cache
def boule_fermee_fermee():
    """Ex1 q4 : pour ‖x − a‖ > r et ρ = ‖x − a‖ − r, B(x, ρ) ne rencontre pas B_f(a, r)."""
    for N in NORMES:
        for dim in (2, 3):
            for _ in range(300):
                a, r = vec(dim), rng.uniform(0.2, 3)
                x = plus(a, vec(dim, 3 * r))
                if N(moins(x, a)) <= r:
                    continue
                rho = N(moins(x, a)) - r
                for _ in range(10):
                    d = vec(dim, 1)
                    y = plus(x, fois(rng.uniform(0, 0.999) * rho / max(N(d), EPS), d))
                    if not N(moins(y, a)) > r - EPS:
                        return False
    return True


@cache
def exemple_rho():
    """Ex1 q4 : ‖y − x‖₂ < 2 − √2 donne ‖y‖₂ < 2 pour x = (1, 1), et ρ = 2 ne convient pas."""
    x = FIG.X_Q4
    for _ in range(N_ECH):
        d = vec(2, 1)
        y = plus(x, fois(rng.uniform(0, 0.999) * FIG.RHO_Q4 / max(n2(d), EPS), d))
        if not n2(y) < 2:
            return False
    return n2(moins((2, 2), x)) < 2 < n2((2, 2))


@cache
def b_xn_yn():
    """Ex3 q4 : x_n ∈ B(a, r), y_n ∉ B_f(a, r), ‖x_n − x‖ = ‖y_n − x‖ = r/n (4 normes)."""
    for N in NORMES:
        for dim in (2, 3):
            for _ in range(200):
                a, r = vec(dim), rng.uniform(0.3, 3)
                d = vec(dim, 1)
                x = plus(a, fois(r / max(N(d), EPS), d))
                for n in (1, 2, 3, 10, 100):
                    xn = plus(a, fois(1 - 1 / n, moins(x, a)))
                    yn = plus(a, fois(1 + 1 / n, moins(x, a)))
                    if n > 1 and not N(moins(xn, a)) < r:
                        return False
                    if not (abs(N(moins(xn, a)) - (1 - 1 / n) * r) < 1e-9 and abs(N(moins(yn, a)) - (1 + 1 / n) * r) < 1e-9
                            and N(moins(yn, a)) > r and abs(N(moins(xn, x)) - r / n) < 1e-9 and abs(N(moins(yn, x)) - r / n) < 1e-9):
                        return False
    return True


def dans_U(x, y):
    return x * x - 1 < y < 1


@cache
def u_fg():
    """Ex2 q1 : U = {f > 0} ∩ {g > 0} avec f = y − x² + 1 et g = 1 − y."""
    return pour_tout(lambda p: dans_U(*p) == ((p[1] - p[0] ** 2 + 1 > 0) and (1 - p[1] > 0)), amp=2.5)


@cache
def intersection_boules():
    """Ex2 q4 : ‖x‖ < 1 + 1/n pour tout n ⩾ 1 ⟺ ‖x‖ ⩽ 1 ; si ‖x‖ > 1, un n convient."""
    for s in [k / 1000 for k in range(0, 2001)] + [1.0]:
        tous = all(s < 1 + 1 / n for n in range(1, 5001))
        if s <= 1 and not tous:
            return False
        if s > 1.00021 and tous:
            return False
        if s > 1:
            n = math.floor(1 / (s - 1)) + 1
            if not (1 / n < s - 1 and not s < 1 + 1 / n):
                return False
    return True


@cache
def reunion_boules():
    """Ex2 q4 : ∃ n ⩾ 2, ‖x‖ ⩽ 1 − 1/n ⟺ ‖x‖ < 1."""
    for s in [k / 1000 for k in range(0, 1500)]:
        existe = any(s <= 1 - 1 / n for n in range(2, 5001))
        if s < 0.9997 and not existe:
            return False
        if s >= 1 and existe:
            return False
        if s < 1:
            n = max(2, math.ceil(1 / (1 - s)))
            if not (1 / n <= 1 - s and s <= 1 - 1 / n):
                return False
    return True


@cache
def adherence_B():
    """Ex3 q2 : un réel hors de B ∪ {0} est à distance > 0 de B ; d(0, B) = 0 ; ]1/(n+1), 1/n[ ne rencontre pas B."""
    pts = [Fr(1, n) for n in range(1, 5001)]
    for _ in range(400):
        z = Fr(rng.randint(-3000, 3000), rng.randint(1, 2000))
        if z == 0 or (z > 0 and z.numerator == 1):
            continue
        d = min(abs(z - p) for p in pts)
        if z > 0 and z <= 1:
            n = math.floor(1 / z)
            if not (Fr(1, n + 1) < z < Fr(1, n)):
                return False
        if d == 0:
            return False
    milieux = all((Fr(1, n + 1) + Fr(1, n)) / 2 not in set(pts) and ((Fr(1, n + 1) + Fr(1, n)) / 2).numerator != 1 for n in range(1, 400))
    return milieux and min(pts) == Fr(1, 5000)


@cache
def interieur_Q():
    """Ex3 q3 : q + √2/n est irrationnel et dans ]q − ρ, q + ρ[ dès que √2/n < ρ."""
    q = sp.Rational(3, 7)
    for n in (1, 5, 50):
        v = q + sp.sqrt(2) / n
        if v.is_rational is not False:
            return False
    return sp.simplify(tn * (q + sp.sqrt(2) / tn) - tn * q - sp.sqrt(2)) == 0


def fonctions_test():
    """Quelques fonctions continues sur [0, 1] (polynômes et trigonométriques)."""
    fs = [lambda t: math.sin(7 * t) - 0.3, lambda t: t ** 3 - 2 * t + 0.5, lambda t: math.cos(3 * t) * t, lambda t: 1 - 3 * t,
          lambda t: math.exp(t) - 2]
    for _ in range(25):
        c = [rng.uniform(-3, 3) for _ in range(5)]
        fs.append(lambda t, c=c: c[0] + c[1] * t + c[2] * t ** 2 + c[3] * math.sin(5 * t) + c[4] * math.cos(9 * t))
    return fs


GRILLE = [i / 4000 for i in range(4001)]


def norme_inf(f):
    return max(abs(f(t)) for t in GRILLE)


def norme_1(f, n=4000):
    h = 1 / n
    return h * sum(abs(f((i + 0.5) * h)) for i in range(n))


@cache
def n1_inf():
    """Ex4 q1 : ‖f‖₁ ⩽ ‖f‖∞ et |f(0) − g(0)| ⩽ ‖f − g‖∞."""
    fs = fonctions_test()
    if not all(norme_1(f) <= norme_inf(f) + 1e-9 for f in fs):
        return False
    return all(abs(f(0) - g(0)) <= norme_inf(lambda t: f(t) - g(t)) + 1e-12 for f in fs[:8] for g in fs[8:16])


@cache
def bande():
    """Ex4 q3 : |g − h| < |h(0)| sur [0, 1] et g(0) > 0 ; si |g(0) − h(0)| < |h(0)|, g(0) ≠ 0."""
    h0 = FIG.h_bande(0)
    logique = all((abs(g0 - h0_) < abs(h0_)) <= (g0 != 0) for g0, h0_ in ((rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(N_ECH)) if h0_ != 0)
    return (abs(h0 - FIG.DEMI_BANDE) < 1e-15 and max(abs(FIG.g_bande(t) - FIG.h_bande(t)) for t in GRILLE) < FIG.DEMI_BANDE
            and FIG.g_bande(0) > 0 and logique)


def quadrant(cond_norme, cond_xy):
    return pour_tout(lambda p: cond_norme(p) == cond_xy(p), amp=1.6)


def quart(cond_norme, cond_xy):
    """Équivalence dans le quart de plan x ⩾ 0, y ⩾ 0."""
    return all(cond_norme(p) == cond_xy(p) for p in ((rng.uniform(0, 1.6), rng.uniform(0, 1.6)) for _ in range(N_ECH)))


def q_dec(n, x=sp.sqrt(2)):
    return sp.floor(10 ** n * x) / sp.Integer(10) ** n


def approx(v, s):
    """« ≈ s » : la valeur arrondie au nombre de décimales de s."""
    dec = len(s.split(",")[1]) if "," in s else 0
    return f"{float(v):.{dec}f}".replace(".", ",") == s


VRAI = "hypothèse"   # définition, notation ou hypothèse d'un raisonnement (contrôlée ailleurs quand elle porte un nombre)
A, B = FIG.PT_A, FIG.PT_B
AB = moins(B, A)
UQ = (Fr(3, 5), Fr(3, 5))
t = sp.symbols("t", real=True)
INT_SIN = sp.integrate(sp.sin(sp.pi * t), (t, 0, 1))
PRIM_SIN = -sp.cos(sp.pi * t) / sp.pi
INT_TN = sp.integrate(ts ** tn, (ts, 0, 1), conds="none")
INT_GN = sp.integrate(1 - tn * ts, (ts, 0, 1 / tn))
PRIM_GN = ts - tn * ts ** 2 / 2
A_SP = sp.Union(sp.Interval.Ropen(0, 1), sp.FiniteSet(2))

# ---------------------------------------------------------------- 1. Registre des formules
REGISTRE = {
    # rappel
    r"N(x) = 0": VRAI, r"x = 0": VRAI, r"\rho > 0": VRAI, r"a > 0": VRAI, r"b > 0": VRAI, r"r > 0": VRAI,
    # exercice 1
    r"u = (x, y) \in \mathbb{R}^2": VRAI,
    r"\|u\|_1 = |x| + |y|": all(n1(p) == abs(p[0]) + abs(p[1]) for p in ((1, -2), (-3, 0.5))),
    r"\|u\|_2 = \sqrt{x^2 + y^2}": n2((3, 4)) == 5,
    r"D_k(r) = \left\{u \in \mathbb{R}^2 : \|u\|_k \leqslant r\right\}": VRAI,
    r"A = (-1, 3)": A == (-1, 3),
    r"B = (2, -1)": B == (2, -1),
    r"\|u\|_\infty \leqslant \|u\|_2 \leqslant \|u\|_1 \leqslant 2\|u\|_\infty":
        pour_tout(lambda p: ninf(p) <= n2(p) + EPS and n2(p) <= n1(p) + EPS and n1(p) <= 2 * ninf(p) + EPS),
    r"B - A = \left(2 - (-1), -1 - 3\right) = (3, -4)": AB == (2 - (-1), -1 - 3) == (3, -4),
    r"\begin{aligned} \|B - A\|_1 &= |3| + |-4| = 7 \\ \|B - A\|_2 &= \sqrt{3^2 + (-4)^2} \\ &= \sqrt{25} = 5 \\ \|B - A\|_\infty &= \max(3, 4) = 4 \end{aligned}":
        n1(AB) == abs(3) + abs(-4) == 7 and n2(AB) == math.sqrt(3 ** 2 + (-4) ** 2) == math.sqrt(25) == 5 and ninf(AB) == max(3, 4) == 4,
    r"d_1(A, B) = 7": n1(AB) == 7, r"d_2(A, B) = 5": n2(AB) == 5, r"d_\infty(A, B) = 4": ninf(AB) == 4,
    r"4 \leqslant 5 \leqslant 7": ninf(AB) <= n2(AB) <= n1(AB) and (ninf(AB), n2(AB), n1(AB)) == (4, 5, 7),
    r"3 + (-4) = -1": 3 + (-4) == -1,
    r"|3| + |-4| = 3 + 4 = 7": abs(3) + abs(-4) == 3 + 4 == 7,
    r"\{u : \|u\| \leqslant 1\}": VRAI, r"x \geqslant 0": VRAI, r"y \geqslant 0": VRAI,
    r"\|u\|_1 \leqslant 1": VRAI,
    r"x + y \leqslant 1": quart(lambda p: n1(p) <= 1, lambda p: p[0] + p[1] <= 1),
    r"x + y = 1": VRAI,
    r"\|u\|_2 \leqslant 1": VRAI,
    r"x^2 + y^2 \leqslant 1": quadrant(lambda p: n2(p) <= 1, lambda p: p[0] ** 2 + p[1] ** 2 <= 1),
    r"\|u\|_\infty \leqslant 1": VRAI,
    r"|x| \leqslant 1": quadrant(lambda p: ninf(p) <= 1, lambda p: abs(p[0]) <= 1 and abs(p[1]) <= 1),
    r"|y| \leqslant 1": VRAI,
    r"\|(1, 1)\|_\infty = 1": ninf((1, 1)) == 1,
    r"\|(1, 1)\|_1 = 2 > 1": n1((1, 1)) == 2 > 1,
    r"N'(u) \leqslant 1": VRAI, r"N(u) \leqslant 1": VRAI,
    r"\begin{aligned} \|u\|_\infty^2 &= \max\left(x^2, y^2\right) \\ &\leqslant x^2 + y^2 = \|u\|_2^2 \end{aligned}":
        pour_tout(lambda p: abs(ninf(p) ** 2 - max(p[0] ** 2, p[1] ** 2)) < 1e-9 and max(p[0] ** 2, p[1] ** 2) <= p[0] ** 2 + p[1] ** 2
                  and abs(p[0] ** 2 + p[1] ** 2 - n2(p) ** 2) < 1e-9),
    r"\|u\|_\infty \leqslant \|u\|_2": pour_tout(lambda p: ninf(p) <= n2(p) + EPS),
    r"\begin{aligned} \|u\|_1^2 &= x^2 + y^2 + 2|x|\,|y| \\ &\geqslant x^2 + y^2 = \|u\|_2^2 \end{aligned}":
        pour_tout(lambda p: abs(n1(p) ** 2 - (p[0] ** 2 + p[1] ** 2 + 2 * abs(p[0]) * abs(p[1]))) < 1e-9 and 2 * abs(p[0]) * abs(p[1]) >= 0),
    r"\|u\|_2 \leqslant \|u\|_1": pour_tout(lambda p: n2(p) <= n1(p) + EPS),
    r"\|u\|_1 = |x| + |y| \leqslant 2\|u\|_\infty": pour_tout(lambda p: n1(p) <= 2 * ninf(p) + EPS),
    r"\|u\|_2 \leqslant \|u\|_1 \leqslant 1": pour_tout(lambda p: n1(p) > 1 or n2(p) <= 1 + EPS, amp=1.2),
    r"\|u\|_1 \leqslant 2": pour_tout(lambda p: ninf(p) > 1 or n1(p) <= 2 + EPS, amp=1.2),
    r"u = (1, 0)": n1((1, 0)) == n2((1, 0)) == ninf((1, 0)) == 1,
    r"u = (1, 1)": n1((1, 1)) == 2 * ninf((1, 1)),
    r"\|u\|_1 = 2 = 2\|u\|_\infty": n1((1, 1)) == 2 == 2 * ninf((1, 1)),
    r"u = \left(\tfrac{3}{5}, \tfrac{3}{5}\right)": UQ == (Fr(3, 5), Fr(3, 5)),
    r"\|u\|_2 = \tfrac{3\sqrt{2}}{5} \approx 0{,}85 \leqslant 1":
        abs(n2((0.6, 0.6)) - 3 * R2 / 5) < 1e-12 and approx(3 * R2 / 5, "0,85") and 3 * R2 / 5 <= 1,
    r"\|u\|_1 = \tfrac{6}{5} > 1": sum(UQ) == Fr(6, 5) > 1,
    r"x = (1, 1)": FIG.X_Q4 == (1, 1),
    r"\|x\|_2 = \sqrt{2} < 2": n2(FIG.X_Q4) == R2 and R2 < FIG.R_Q4 == 2,
    r"\rho = 2 - \sqrt{2} > 0": abs(FIG.RHO_Q4 - (2 - R2)) < 1e-15 and FIG.RHO_Q4 > 0,
    r"\|y - x\|_2 < \rho": VRAI,
    r"\begin{aligned} \|y\|_2 &\leqslant \|y - x\|_2 + \|x\|_2 \\ &< \left(2 - \sqrt{2}\right) + \sqrt{2} = 2 \end{aligned}":
        exemple_rho() and sp.simplify((2 - sp.sqrt(2)) + sp.sqrt(2) - 2) == 0,
    r"\rho = r - \|x - a\| > 0": boule_ouverte_ouverte(),
    r"\rho = \|x - a\| - r > 0": boule_fermee_fermee(),
    r"\rho = 2 - \sqrt{2} \approx 0{,}59": approx(2 - R2, "0,59"),
    r"\rho = 2": VRAI,
    r"\|(2, 2) - (1, 1)\|_2 = \sqrt{2} < 2": n2(moins((2, 2), (1, 1))) == R2 < 2,
    r"\|(2, 2)\|_2 = 2\sqrt{2} \approx 2{,}83 > 2": abs(n2((2, 2)) - 2 * R2) < 1e-12 and approx(2 * R2, "2,83") and 2 * R2 > 2,
    # exercice 2
    r"U = \left\{(x, y) \in \mathbb{R}^2 : x^2 - 1 < y < 1\right\}": VRAI,
    r"H = \left\{(x, y) \in \mathbb{R}^2 : xy = 1\right\}": all(n * y == 1 for n, y in FIG.H_N),
    r"S = \left[0, 1\right[ \times \left[0, 1\right[": VRAI,
    r"B_n = B\left(0, 1 + \tfrac{1}{n}\right)": FIG.RAYONS_INTER == [1 + Fr(1, n) for n in range(1, 6)],
    r"n \geqslant 1": VRAI, r"n \geqslant 2": VRAI,
    r"f(x, y) = y - x^2 + 1": u_fg(),
    r"g(x, y) = 1 - y": u_fg(),
    r"U = f^{-1}\left(\left]0, +\infty\right[\right) \cap g^{-1}\left(\left]0, +\infty\right[\right)": u_fg(),
    r"u_n = \left(0, 1 - \tfrac{1}{n}\right)": FIG.U_N == [1 - Fr(1, n) for n in range(2, 8)],
    r"0^2 - 1 < 1 - \tfrac{1}{n} < 1": all(0 ** 2 - 1 < 1 - Fr(1, n) < 1 for n in range(2, 5000)) and not dans_U(0, 1),
    r"y = 1": VRAI,
    r"\left\{(x, y) : x^2 - 1 \leqslant y < 1\right\}":
        (0 - 1 <= -1 < 1) and all(not (0 - 1 <= -1 - 1 / k) for k in range(1, 100)) and all(0 - 1 <= 1 - 1 / n < 1 for n in range(2, 100)),
    r"H = p^{-1}\left(\{1\}\right)": VRAI,
    r"x_n y_n = 1": VRAI, r"xy = 1": VRAI,
    r"\left(1 + \tfrac{\rho}{2}\right) \times 1 \neq 1": all((1 + r / 2) * 1 != 1 and r / 2 < r for r in (0.001, 0.3, 2.0)),
    r"s_n = \left(1 - \tfrac{1}{n}, \tfrac{1}{2}\right)":
        FIG.S_N == [1 - Fr(1, n) for n in range(2, 8)] and all(0 <= 1 - Fr(1, n) < 1 for n in range(2, 1000)) and not (0 <= 1 < 1),
    r"\|x\| < 1 + \tfrac{1}{n}": intersection_boules(),
    r"\|x\| \leqslant 1": VRAI, r"\|x\| > 1": VRAI,
    r"\tfrac{1}{n} < \|x\| - 1": intersection_boules(),
    r"e = (1, 0)": n2((1, 0)) <= 1 and all(n2((1 + 1 / k, 0)) > 1 for k in range(1, 100)),
    r"\|x\| \leqslant 1 - \tfrac{1}{n}": reunion_boules(),
    r"\|x\| < 1": VRAI,
    r"\tfrac{1}{n} \leqslant 1 - \|x\|": reunion_boules(),
    # exercice 3
    r"A = \left[0, 1\right[ \cup \{2\}": VRAI,
    r"0 < x < 1": VRAI,
    r"\rho = \min(x, 1 - x)": all(x - min(x, 1 - x) >= 0 and x + min(x, 1 - x) <= 1 and min(x, 1 - x) > 0
                                   for x in (rng.uniform(1e-6, 1 - 1e-6) for _ in range(N_ECH))),
    r"\mathring{A} = \left]0, 1\right[": A_SP.interior == sp.Interval.open(0, 1),
    r"\overline{A} = [0, 1] \cup \{2\}": A_SP.closure == sp.Union(sp.Interval(0, 1), sp.FiniteSet(2)),
    r"\mathrm{Fr}(A) = \{0, 1, 2\}": A_SP.boundary == sp.FiniteSet(0, 1, 2),
    r"\begin{aligned} \mathrm{Fr}(A) &= \left([0, 1] \cup \{2\}\right) \setminus \left]0, 1\right[ \\ &= \{0, 1, 2\} \end{aligned}":
        sp.Complement(A_SP.closure, A_SP.interior) == sp.FiniteSet(0, 1, 2) == A_SP.boundary,
    r"B = \left\{\tfrac{1}{n} : n \in \mathbb{N}^*\right\}": FIG.B_POINTS == [Fr(1, n) for n in range(1, 11)],
    r"x = \tfrac{1}{n}": VRAI,
    r"\begin{aligned} &\left]-\infty, 0\right[ \cup \left]1, +\infty\right[ \\ &\cup \bigcup_{n \geqslant 1} \left]\tfrac{1}{n + 1}, \tfrac{1}{n}\right[ \end{aligned}": adherence_B(),
    r"\overline{B} = B \cup \{0\}": adherence_B(),
    r"\mathrm{Fr}(B) = \overline{B} \setminus \emptyset = B \cup \{0\}": adherence_B(),
    r"\overline{B} = \mathrm{Fr}(B) = B \cup \{0\}": adherence_B(),
    r"n > \tfrac{1}{\rho}": all(Fr(1, n) < Fr(1, 1000) for n in range(1001, 1010)),
    r"\rho = 0{,}001": Fr(1, 1001) < Fr(1, 1000) and 1001 > 1 / Fr(1, 1000),
    r"q_n = \dfrac{\lfloor 10^n x \rfloor}{10^n}": VRAI,
    r"\lfloor 10^n x \rfloor \leqslant 10^n x < \lfloor 10^n x \rfloor + 1":
        all(math.floor(10 ** n * x) <= 10 ** n * x < math.floor(10 ** n * x) + 1 for x in (rng.uniform(-50, 50) for _ in range(500)) for n in range(5)),
    r"0 \leqslant x - q_n < \dfrac{1}{10^n}":
        all(0 <= sp.sqrt(2) - q_dec(n) < sp.Rational(1, 10 ** n) and 0 <= sp.pi - q_dec(n, sp.pi) < sp.Rational(1, 10 ** n) for n in range(8)),
    r"x = \sqrt{2}": VRAI,
    r"q_1 = 1{,}4": q_dec(1) == sp.Rational(14, 10) and FIG.Q_DEC[1] == 1.4,
    r"q_2 = 1{,}41": q_dec(2) == sp.Rational(141, 100) and FIG.Q_DEC[2] == 1.41,
    r"q_3 = 1{,}414": q_dec(3) == sp.Rational(1414, 1000) and FIG.Q_DEC[3] == 1.414,
    r"\tfrac{\sqrt{2}}{n} < \rho": interieur_Q(),
    r"\sqrt{2} = n\left(q + \tfrac{\sqrt{2}}{n}\right) - nq": interieur_Q(),
    r"n = 100": VRAI,
    r"\tfrac{\sqrt{2}}{100} \approx 0{,}014": approx(R2 / 100, "0,014"),
    r"x_n = a + \left(1 - \tfrac{1}{n}\right)(x - a)": b_xn_yn(),
    r"\|x_n - a\| = \left(1 - \tfrac{1}{n}\right)r < r": b_xn_yn(),
    r"y_n = a + \left(1 + \tfrac{1}{n}\right)(x - a)": b_xn_yn(),
    r"\|y_n - a\| = \left(1 + \tfrac{1}{n}\right)r > r": b_xn_yn(),
    r"d(x, y) = 1": VRAI,
    r"d(0, 5) = 1 \leqslant 1": (1 if 0 != 5 else 0) == 1 <= 1,
    # exercice 4
    r"E = \mathcal{C}([0, 1], \mathbb{R})": VRAI,
    r"\|f\|_\infty = \max\limits_{t \in [0, 1]} |f(t)|": VRAI,
    r"\|f\|_1 = \displaystyle\int_0^1 |f(t)|\,\mathrm{d}t": VRAI,
    r"F = \{f \in E : f(0) = 0\}": VRAI,
    r"\|f\|_1 \leqslant \|f\|_\infty": n1_inf(),
    r"g_n(t) = \min(nt, 1)": all(FIG.g_n(n, x) == min(n * x, 1) for n in FIG.NS_GN for x in GRILLE[::50]),
    r"\begin{aligned} \|f\|_1 &= \int_0^1 |f(t)|\,\mathrm{d}t \\ &\leqslant \int_0^1 \|f\|_\infty\,\mathrm{d}t = \|f\|_\infty \end{aligned}": n1_inf(),
    r"\sin(\pi t) \geqslant 0": all(math.sin(math.pi * x) >= 0 for x in GRILLE),
    r"t = \tfrac{1}{2}": sp.solve(sp.diff(sp.sin(sp.pi * t), t), t)[0] == sp.Rational(1, 2),
    r"\|f\|_\infty = 1": abs(norme_inf(FIG.f_sin) - 1) < 1e-12,
    r"\begin{aligned} \|f\|_1 &= \int_0^1 \sin(\pi t)\,\mathrm{d}t \\ &= \left[-\dfrac{\cos(\pi t)}{\pi}\right]_0^1 = \dfrac{2}{\pi} \end{aligned}":
        INT_SIN == 2 / sp.pi and sp.simplify(sp.diff(PRIM_SIN, t) - sp.sin(sp.pi * t)) == 0
        and PRIM_SIN.subs(t, 1) - PRIM_SIN.subs(t, 0) == 2 / sp.pi and abs(norme_1(FIG.f_sin) - 2 / math.pi) < 1e-6,
    r"\|g - f\|_1 \leqslant \|g - f\|_\infty < r": n1_inf(),
    r"\|f\|_1 = \dfrac{2}{\pi} \approx 0{,}64": INT_SIN == 2 / sp.pi and approx(2 / math.pi, "0,64"),
    r"\tfrac{2}{\pi} < 1": 2 / math.pi < 1,
    r"C > 0": VRAI,
    r"1^n = 1": all(1 ** n == 1 for n in range(1, 50)),
    r"\|f_n\|_\infty = 1": all(abs(norme_inf(lambda x, n=n: x ** n) - 1) < 1e-12 for n in range(1, 30)),
    r"\begin{aligned} \|f_n\|_1 &= \int_0^1 t^n\,\mathrm{d}t \\ &= \left[\dfrac{t^{n + 1}}{n + 1}\right]_0^1 = \dfrac{1}{n + 1} \end{aligned}":
        sp.simplify(INT_TN - 1 / (tn + 1)) == 0 and sp.simplify(sp.diff(ts ** (tn + 1) / (tn + 1), ts) - ts ** tn) == 0,
    r"\|f\|_\infty \leqslant C\|f\|_1": VRAI,
    r"1 \leqslant \dfrac{C}{n + 1}": sp.simplify(sp.Symbol("C") * INT_TN - sp.Symbol("C") / (tn + 1)) == 0,
    r"n + 1 \leqslant C": VRAI,
    r"\dfrac{\|f_n\|_\infty}{\|f_n\|_1} = n + 1": sp.simplify(1 / INT_TN - (tn + 1)) == 0,
    r"\tfrac{1}{n + 1} < r": VRAI,
    r"\|f_n\|_1 = \dfrac{1}{n + 1}": all(abs(norme_1(lambda x, n=n: x ** n) - 1 / (n + 1)) < 1e-6 for n in (1, 2, 5, 20)),
    r"n = 99": VRAI,
    r"\|f_{99}\|_1 = 0{,}01": sp.integrate(ts ** 99, (ts, 0, 1)) == sp.Rational(1, 100),
    r"\|f_{99}\|_\infty = 1": 1 ** 99 == 1,
    r"F = \varphi^{-1}\left(\{0\}\right)": VRAI,
    r"h(0) \neq 0": VRAI,
    r"\|g - h\|_\infty < |h(0)|": bande(),
    r"|g(0) - h(0)| < |h(0)|": bande(),
    r"g(0) \neq 0": bande(),
    r"h(t) = 0{,}6 + t - t^2": all(abs(FIG.h_bande(x) - (0.6 + x - x ** 2)) < 1e-15 for x in GRILLE[::100]),
    r"g(0) > 0": bande(),
    r"\begin{aligned} |\varphi(f) - \varphi(g)| &= |f(0) - g(0)| \\ &\leqslant \max_{t \in [0, 1]} |f(t) - g(t)| \\ &= \|f - g\|_\infty \end{aligned}": n1_inf(),
    r"|f(0) - g(0)| \leqslant \|f - g\|_\infty": n1_inf(),
    r"|f(0)| \leqslant \|f\|_\infty": all(abs(f(0)) <= norme_inf(f) for f in fonctions_test()),
    r"f(t) = 3t - 2": VRAI,
    r"|f(0)| = 2 = \|f\|_\infty": abs(3 * 0 - 2) == 2 == norme_inf(lambda x: 3 * x - 2),
    r"g_n(0) = \min(0, 1) = 0": all(FIG.g_n(n, 0) == min(0, 1) == 0 for n in FIG.NS_GN),
    r"\begin{aligned} \|g_n - 1\|_1 &= \int_0^{1/n} (1 - nt)\,\mathrm{d}t \\ &= \left[t - \dfrac{nt^2}{2}\right]_0^{1/n} = \dfrac{1}{2n} \end{aligned}":
        sp.simplify(INT_GN - 1 / (2 * tn)) == 0 and sp.simplify(sp.diff(PRIM_GN, ts) - (1 - tn * ts)) == 0
        and sp.simplify(PRIM_GN.subs(ts, 1 / tn) - 1 / (2 * tn)) == 0,
    r"\|g_n - 1\|_1 = \dfrac{1}{2n}": all(abs(norme_1(lambda x, n=n: FIG.g_n(n, x) - 1, 20000) - 1 / (2 * n)) < 1e-6 for n in (1, 2, 4, 10)),
    r"1 \neq 0": VRAI,
    r"\|g_n - 1\|_\infty = |g_n(0) - 1| = 1": all(norme_inf(lambda x, n=n: FIG.g_n(n, x) - 1) == abs(FIG.g_n(n, 0) - 1) == 1 for n in (2, 4, 10, 1000)),
    r"n = 10": VRAI,
    r"\tfrac{1}{20} = 0{,}05": Fr(1, 2 * 10) == Fr(1, 20) == Fr(5, 100),
}

blocs = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)
sans_blocs = re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S)
en_ligne = re.findall(r"\$([^$]+)\$", sans_blocs)
RELATION = re.compile(r"=|<|>|\\leqslant|\\geqslant|\\approx|\\neq")
formules = [" ".join(b.split()) for b in blocs] + [" ".join(i.split()) for i in en_ligne]
a_controler = {f for f in formules if re.search(r"\d", f) and RELATION.search(f)}
for f in sorted(a_controler):
    ok(f in REGISTRE, f"formule non contrôlée (modifiée ou nouvelle) : {f[:90]}")
for f, verdict in REGISTRE.items():
    ok(f in a_controler, f"formule du registre absente de la page : {f[:90]}")
    ok(verdict is True or verdict is VRAI, f"formule fausse : {f[:90]}")
nb_formules = len(a_controler)
nb_calculees = sum(1 for v in REGISTRE.values() if v is True)

# ---------------------------------------------------------------- 2. Phrases et résultats clés
for frag in (
    r"$\mathring{A} = \left]0, 1\right[$, $\overline{A} = [0, 1] \cup \{2\}$ et $\mathrm{Fr}(A) = \{0, 1, 2\}$",
    r"$\mathring{B} = \emptyset$ et $\overline{B} = \mathrm{Fr}(B) = B \cup \{0\}$",
    r"$\overline{\mathbb{Q}} = \mathbb{R}$ : $\mathbb{Q}$ est dense dans $\mathbb{R}$. De plus, $\mathring{\mathbb{Q}} = \emptyset$ et $\mathrm{Fr}(\mathbb{Q}) = \mathbb{R}$",
    r"$\overline{B(a, r)} = B_f(a, r)$, l’intérieur de $B_f(a, r)$ est $B(a, r)$",
    r"$D_1(1) \subset D_2(1) \subset D_\infty(1) \subset D_1(2)$",
    r"$H$ est un fermé de $\mathbb{R}^2$, qui n’est ni ouvert ni borné",
    r"$U$ est un ouvert de $\mathbb{R}^2$, mais il n’est pas fermé",
    r"L’intersection des boules ouvertes $B\left(0, 1 + \tfrac{1}{n}\right)$ est $B_f(0, 1)$, qui n’est pas ouvert",
    r"la réunion des boules fermées $B_f\left(0, 1 - \tfrac{1}{n}\right)$ est $B(0, 1)$, qui n’est pas fermé",
    r"$F$ est fermé pour $\|\cdot\|_\infty$, mais pas pour $\|\cdot\|_1$",
    r"Les deux normes ne sont pas équivalentes",
    r"le point $\left(-\tfrac{\rho}{2}, \tfrac{1}{2}\right)$ est dans la boule",
    r"le point $\left(1 + \tfrac{\rho}{2}, 1\right)$, qui n’est pas dans $H$",
    r"$\|x_n - x\| = \tfrac{r}{n}$", r"$\|y_n - x\| = \tfrac{r}{n}$",
    r"le point $\tfrac{1}{1001}$ convient",
    r"$\left]-\tfrac{1}{n}, \tfrac{1}{n}\right[$ ont pour intersection le singleton $\{0\}$",
):
    ecrit(frag)
# l'intérieur des parties de l'exercice 3 et les classements de l'exercice 2, recalculés autrement
ok(sp.Interval.Ropen(0, 1).interior == sp.Interval.open(0, 1) and sp.Interval.Ropen(0, 1).closure == sp.Interval(0, 1), "[0, 1[")
ok(sp.Interval.Lopen(-1, 3).interior == sp.Interval.open(-1, 3) and sp.Interval.Lopen(-1, 3).boundary == sp.FiniteSet(-1, 3), "FAQ : ]−1, 3]")
ok(sp.Interval.Ropen(2, 5).boundary == sp.FiniteSet(2, 5) and 5 - 1 / 10 ** 6 < 5, "FAQ : [2, 5[")
# un point du bord de U (droite y = 1 ou parabole) n'est pas dans U ; un point intérieur a une boule dans U
ok(not dans_U(0.5, 1) and not dans_U(1.2, 1.2 ** 2 - 1) and all(dans_U(0.3 + d[0], 0.2 + d[1]) for d in ((rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)) for _ in range(200))),
   "ex2 : bords de U")

# ---------------------------------------------------------------- 3. Figures
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(FIG.R_Q4 == 2 and FIG.RHO_Q4 == 2 - math.sqrt(2), "figure : boule B(0, 2) et rayon 2 − √2")
ok(abs(n2((FIG.R_Q4 / R2, FIG.R_Q4 / R2)) - FIG.R_Q4) < 1e-12 and abs(n2(moins((FIG.R_Q4 / R2,) * 2, FIG.X_Q4)) - FIG.RHO_Q4) < 1e-12,
   "figure : la petite boule touche la grande en (√2, √2)")
ok(all(abs(n * y - 1) < 1e-15 for n, y in FIG.H_N), "figure : points (n, 1/n) sur l'hyperbole")
ok(FIG.RHO_H / 2 < FIG.RHO_H and (1 + FIG.RHO_H / 2) * 1 != 1, "figure : point rouge de la boule autour de (1, 1) hors de H")
ok(not (0 <= -FIG.RHO_S / 2) and FIG.RHO_S / 2 < FIG.RHO_S, "figure : point rouge de la boule autour de (0, 1/2) hors de S")
ok(FIG.RAYONS_UNION == [1 - Fr(1, n) for n in range(2, 7)], "figure : rayons de la réunion")
ok(FIG.Q_DEC == [1.0, 1.4, 1.41, 1.414] and FIG.RACINE2 == R2, "figure : approximations décimales de √2")
ok(FIG.ANGLE_X == 25 and FIG.R_BOULE == 2 and list(FIG.NS_BOULE) == [2, 3, 4, 5, 6], "figure : boule de l'exercice 3")
ok(FIG.NS_PUISSANCES == (1, 2, 5, 20) and FIG.NS_GN == (2, 4, 10), "figure : fonctions tracées de l'exercice 4")
ok([sp.Rational(1, n + 1) for n in FIG.NS_PUISSANCES] == [sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 6), sp.Rational(1, 21)],
   "figure : aires 1/2, 1/3, 1/6, 1/21")
ok(abs(norme_1(lambda x: FIG.g_n(4, x) - 1, 20000) - 1 / 8) < 1e-6, "figure : aire du triangle de g₄ = 1/8")
ok(all(abs(FIG.f_enonce(x) - (1 - 3 * x)) < 1e-15 for x in GRILLE[::200]) and abs(norme_inf(FIG.f_enonce) - 2) < 1e-12,
   "figure : f(t) = 1 − 3t et sa hauteur 2")


# géométrie réellement dessinée : on relit le TikZ produit par figures.py (une commande par ligne)
def traces(nom):
    """Liste (commande, style, points, rayon de cercle ou None) des \\draw / \\fill de la figure nom."""
    out = []
    for ligne in FIG.FIGURES[nom].splitlines():
        m = re.match(r"\s*\\(draw|fill|filldraw)\[", ligne)
        if not m:
            continue
        i, prof = m.end(), 1
        while prof:
            prof += {"[": 1, "]": -1}.get(ligne[i], 0)
            i += 1
        style, reste = ligne[m.end():i - 1], ligne[i:]
        pts = [(float(a), float(b)) for a, b in re.findall(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)", reste)]
        ray = re.search(r"circle \((-?\d+\.\d+)\)", reste)
        out.append((m.group(1), style, pts, float(ray.group(1)) if ray else None))
    return out


def formes(nom):
    """Formes des boules unités : ('carré', r), ('losange', r), ('cercle', r) par couleur, centrées en 0."""
    res = []
    for cmd, style, pts, ray in traces(nom):
        if cmd != "draw":
            continue
        coul = style.split(",")[0].strip()
        if "rectangle" in FIG.FIGURES[nom] and len(pts) == 2 and ray is None and pts[0] == (-pts[1][0], -pts[1][1]) and abs(pts[1][0]) == abs(pts[1][1]):
            res.append((coul, "carré", pts[1][0]))
        elif len(pts) == 4 and ray is None and all(abs(abs(x) + abs(y) - abs(pts[0][0] + pts[0][1])) < 1e-9 for x, y in pts) and all(x * y == 0 for x, y in pts):
            res.append((coul, "losange", abs(pts[0][0] + pts[0][1])))
        elif ray is not None and len(pts) == 1 and pts[0] == (0.0, 0.0):
            res.append((coul, "cercle", ray))
    return sorted(res)


F3, F4, F8 = (list(FIG.FIGURES)[k] for k in (2, 3, 7))
ok(formes(F3) == sorted([(FIG.NI, "carré", 1.0), (FIG.N2, "cercle", 1.0), (FIG.N1, "losange", 1.0)]),
   f"figure {F3} : carré, disque et losange de rayon 1 exactement ({formes(F3)})")
ok(formes(F4) == sorted([(FIG.N1, "losange", 2.0), (FIG.NI, "carré", 1.0), (FIG.N2, "cercle", 1.0), (FIG.N1, "losange", 1.0)]),
   f"figure {F4} : D₁(2) ⊃ D∞(1) ⊃ D₂(1) ⊃ D₁(1) exactement ({formes(F4)})")
courbes_h = [(style, pts) for cmd, style, pts, _ in traces(F8) if cmd == "draw" and len(pts) > 20]
ok(len(courbes_h) == 2 and all(style.startswith("otNavy") for style, _ in courbes_h)
   and all(abs(x * y - 1) < 2e-3 for _, pts in courbes_h for x, y in pts),
   f"figure {F8} : exactement deux branches bleues, sur xy = 1")
ok(not any(cmd == "draw" and FIG.ROUGE in style for cmd, style, _, _ in traces(F8)), f"figure {F8} : le rouge ne sert qu'au point hors de H")
for frag, quoi in (("losange(1, f\"{N1}", "losange D₁(1)"), ("carre(1, f\"{NI}", "carré D∞(1)"), ("cercle(0, 0, 1, f\"{N2}", "disque D₂(1)"),
                   ("losange(2, f\"{N1}", "losange D₁(2)"), ("cercle(0, 0, R_Q4, f\"{N2}, {POINTILLE}", "B(0, 2) ouverte en pointillés"),
                   ("cercle(xx, xy, RHO_Q4", "B(x, ρ)"), ("(x0 + (x1 - x0) * i / n) ** 2 - 1", "parabole y = x² − 1"), ("p(x, 1 / x)", "hyperbole y = 1/x"),
                   (r"\draw[otNavy, {PLEIN}] (0,1) -- (0,0) -- (1,0);", "bords de S dans S"),
                   (r"\draw[otNavy, {POINTILLE}] (1,0) -- (1,1) -- (0,1);", "bords de S hors de S"),
                   ("cercle(0, 0, 1, f\"{NI}, {PLEIN}", "B_f(0, 1) en trait plein"), ("cercle(0, 0, 1, f\"{NI}, {POINTILLE}", "B(0, 1) en pointillés"),
                   ("seg_cm(0, 1, 2.6, e, NI)", "intérieur ]0, 1["), ("ptv_cm(0, 2.6, e, NI)", "0 exclu de l'intérieur"),
                   ("(axis cs:0.25,1)", "triangle de g₄"), ("return min(n * t, 1)", "g_n"), ("return sin(pi * t)", "sin(πt)"),
                   ("return 0.6 + t - t ** 2", "h"), ("lambda t, n=n: t ** n", "tⁿ")):
    ok(frag in src, f"figures.py : {quoi} ({frag})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
tous_alts = " ".join(alts.values())
for valeur in ("A(−1, 3)", "B(2, −1)", "d₁(A, B) = 3 + 4 = 7", "d₂(A, B) = 5", "d∞(A, B) = max(3, 4) = 4", "D₁(1) ⊂ D₂(1) ⊂ D∞(1) ⊂ D₁(2)",
               "‖u‖₁ = 2 = 2‖u‖∞", "ρ = 2 − √2 ≈ 0,59", "(√2, √2)", "u_n = (0, 1 − 1/n)", "(n, 1/n)", "n = 2, 3 et 4",
               "s_n = (1 − 1/n, 1/2)", "rayons 2, 3/2, 4/3, 5/4 et 6/5", "rayons 1/2, 2/3, 3/4, 4/5 et 5/6", "l’intérieur ]0, 1[",
               "l’adhérence [0, 1] ∪ {2}", "la frontière {0, 1, 2}", "q₁ = 1,4, q₂ = 1,41 et q₃ = 1,414", "0 ⩽ √2 − qₙ < 10⁻ⁿ",
               "x_n = a + (1 − 1/n)(x − a)", "y_n = a + (1 + 1/n)(x − a)", "2/π ≈ 0,64", "1/2, 1/3, 1/6 et 1/21", "1/(n + 1)",
               "h(t) = 0,6 + t − t²", "h(0) = 0,6", "]0, 1,2[", "g_n(t) = min(nt, 1)", "vaut 1/8", "1/(2n)"):
    ok(valeur in tous_alts, f"textes des images : « {valeur} » absent")
# les schémas des énoncés ne donnent pas les réponses
noms = list(alts)
for i in (0, 5, 10, 15):
    ok(noms[i] in re.findall(r"^    \"([^\"]+)\": ex\d_enonce\(\),", src, re.M), f"figure d’énoncé {i + 1} : {noms[i]}")
ok(not re.search(r"= 7|= 5|= 4|losange|disque|\bcarré\b", alts[noms[0]]), "énoncé 1 : l’image donne une réponse")
ok(not re.search(r"ouvert|fermé|born|pointillé|trait plein", alts[noms[5]]), "énoncé 2 : l’image donne une réponse")
ok(not re.search(r"intérieur|adhéren|frontière|rouge|0 est|vers 0", alts[noms[10]]), "énoncé 3 : l’image donne une réponse")
ok(not re.search(r"π|1/\(n|sin|tⁿ|= 2|vaut", alts[noms[15]]), "énoncé 4 : l’image donne une réponse")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type concours"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "analyse" and INFO["niveaux"] == ["Supérieur"] and INFO["theme"] == INFO["titreCourt"], "thème, niveau, nom")
ok(len(INFO["motsCles"]) == 12 and len(set(INFO["motsCles"])) == 12, "12 mots-clés différents")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")
mjs = (FRONT / "scripts" / "ressources" / "formulaires.mjs").read_text(encoding="utf-8")
bloc_maths = mjs.split("RUBRIQUES.superieurMaths = rubriqueSuperieur(", 1)[1].split("})", 1)[0]
ok(f"['{INFO['section']}'," in bloc_maths, "le thème doit être une section de la rubrique maths du supérieur")
autres = [json.loads(p.read_text(encoding="utf-8").split("---")[1]) for p in (ICI.parent).glob("*/formulaire.md") if p.parent != ICI]
ok(all(o.get("ordre") != INFO["ordre"] for o in autres), "ordre déjà pris dans la rubrique")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
ok(all(t_.endswith("{Supérieur}") for t_ in re.findall(r"^## Exercice \d+ :.*$", CORPS, re.M)), "pastille {Supérieur}")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} · \d+ minutes\*$", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    ok(co.count("[FIN_CORRECTION]") == 1, f"Ex{k} : fin de correction")
    for q in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(q.count(boite) == 1, f"Ex{k} « {titre} » : il faut un {boite}")
        ok(q.count("::: etape ") >= 2, f"Ex{k} « {titre} » : au moins deux étapes")
        ok(q.index("[IMAGE_") < q.index("::: resultat"), f"Ex{k} « {titre} » : le schéma avant le résultat")
        attention = q.split("::: attention Erreur fréquente", 1)[1].split("\n:::", 1)[0]
        ok(len(attention) >= 120 and re.search(r"[.:;] ", attention), f"Ex{k} « {titre} » : erreur fréquente trop courte")
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {titre} » : l’erreur fréquente sans exemple chiffré")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("formulaires/suites", "formulaires/methodes-d-integration", "formulaires/produit-scalaire"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges-maths-superieur/topologie-boules-ouverts-fermes" in retour.get("liees", []), f"lien retour absent : {chemin}")
liens = re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)
ok(len(liens) == 3, f"{len(liens)} liens dans le texte (3 attendus)")
for lien in liens:
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_math = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_math, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets « » dans le texte")
ok("brevet" not in TEXTE.lower() and "sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "mots interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
for m in re.finditer(r"\$([^$]+)\$", CORPS):
    ok(not re.search(r"(?<![\\A-Za-z])(frac|dfrac|tfrac|leqslant|geqslant|infty|sqrt|left|right|mathbb|subset|notin|rho|cup|mathring|overline|max|min)\b", m.group(1)),
       f"commande LaTeX sans antislash : {m.group(1)[:40]}")
# FAQ : questions uniques sur le site, exemples justes et différents de ceux des exercices
questions = {q for q, _ in INFO["faq"]}
for p in FRONT.joinpath("contenu").glob("*/*/formulaire.md"):
    if p.parent == ICI:
        continue
    try:
        autre = json.loads(p.read_text(encoding="utf-8").split("---")[1])
    except (ValueError, IndexError):
        continue
    ok(not questions & {q for q, _ in autre.get("faq", [])}, f"question de FAQ déjà posée dans {p.parent.name}")
faq = " ".join(r for _, r in INFO["faq"])
ok(n2((5, 12)) == 13, "FAQ : (5, 12) à la distance 13")
ok(all(((x + 2 * y > 3) == (x + 2 * y > 3)) for x, y in ((1, 1.5), (0, 0))) and 1 + 2 * 1.5 > 3, "FAQ : x + 2y > 3")
ok(3 ** 2 + 0 ** 2 == 9, "FAQ : cercle x² + y² = 9")
ok(abs(n2((1, 1, 1)) - math.sqrt(3)) < 1e-12 and ninf((1, 1, 1)) == 1 and approx(math.sqrt(3), "1,73")
   and pour_tout(lambda p: ninf(p) <= n2(p) + EPS and n2(p) <= math.sqrt(3) * ninf(p) + EPS, dim=3), "FAQ : R³, √3 ≈ 1,73")
for ex_faq in ("le point (5, 12) est à la distance 13", "x + 2y > 3", "]3, +∞[", "x² + y² = 9", "{9}", "[2, 5[", "5 − 1/n",
               "]−1, 3], l’intérieur est ]−1, 3[, l’adhérence est [−1, 3]", "−1 et 3", "√3 fois la norme infinie", "elles valent 1 et √3 ≈ 1,73"):
    ok(ex_faq in faq, f"FAQ : « {ex_faq} » absent")
for deja in ("(5, 12)", "2y", "y^2 = 9", "[2, 5[", "]-1, 3]"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")

print(f"{controles} contrôles ({nb_formules} formules inventoriées, dont {nb_calculees} recalculées), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
