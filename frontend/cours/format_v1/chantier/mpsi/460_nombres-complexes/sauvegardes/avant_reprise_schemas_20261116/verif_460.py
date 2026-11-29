# -*- coding: utf-8 -*-
"""Vérifications de la notion 460 « Nombres complexes » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Calculs exacts avec sympy (formes algébriques, modules,
arguments, identités trigonométriques, racines, factorisations) ; identités dépendant
d'un entier n vérifiées pour de nombreuses valeurs de n ; propriétés géométriques
(ensembles de points, inégalités) vérifiées sur des échantillons aléatoires ;
coordonnées des figures recalculées à partir de figures/figures.py.

Exécution : python verif_460.py   (code de sortie 0 si tout est juste)
"""
import cmath
import importlib.util
import math
import random
import sys
from math import comb
from pathlib import Path

import sympy as sp
from sympy import I, pi, sqrt, exp, cos, sin, Rational as Q

OK, KO = [], []
random.seed(460)


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    """Nullité d'une expression complexe : exacte (sympy), contrôlée aussi à 40 chiffres pour une constante."""
    e = sp.sympify(e)
    if not e.free_symbols:
        if abs(complex(sp.N(e, 40))) > 1e-30:
            return False
        s_ = sp.simplify(sp.expand_complex(e))
        return s_ == 0 or abs(complex(sp.N(s_, 60))) < 1e-50
    return sp.simplify(sp.expand_complex(sp.expand(e))) == 0


def eq(a, b):
    return zero(sp.sympify(a) - sp.sympify(b))


def ceq(a, b, tol=1e-10):
    return abs(complex(a) - complex(b)) <= tol


def trig0(expr, nvar=None, essais=200):
    """Identité trigonométrique : nulle symboliquement, sinon sur 200 points aléatoires."""
    e = sp.simplify(sp.expand_trig(sp.expand(expr)))
    if e == 0:
        return True
    syms = sorted(expr.free_symbols, key=str)
    f = sp.lambdify(syms, expr, "cmath")
    for _ in range(essais):
        vals = [random.uniform(-6, 6) for _ in syms]
        try:
            if abs(f(*vals)) > 1e-9:
                return False
        except (ZeroDivisionError, ValueError):
            continue
    return True


def forme_trigo(z, r, theta):
    """z (exact) = r e^{i theta} avec r > 0."""
    return sp.simplify(r) > 0 and eq(z, r * (cos(theta) + I * sin(theta)))


def arg_principal(z):
    return sp.simplify(sp.arg(sp.nsimplify(z)))


t, u, a, b, p, q, x, y, th = sp.symbols("t u a b p q x y theta", real=True)
z, w = sp.symbols("z w")
j = exp(2 * I * pi / 3)
J = cmath.exp(2j * math.pi / 3)


def alea():
    return complex(random.uniform(-4, 4), random.uniform(-4, 4))


# =====================================================================
# COURS — I. Forme algébrique, calculs, plan complexe
# =====================================================================
check("cours (3+2i)(1-4i) = 11-10i", eq((3 + 2 * I) * (1 - 4 * I), 11 - 10 * I))
check("cours 1/(3+4i) = 3/25 - 4i/25", eq(1 / (3 + 4 * I), Q(3, 25) - Q(4, 25) * I))
check("cours i^2, i^3, i^4", eq(I ** 2, -1) and eq(I ** 3, -I) and eq(I ** 4, 1))
for qq in range(-3, 6):
    for r in range(4):
        check(f"cours i^(4q+r) = i^r (q={qq}, r={r})", eq(I ** (4 * qq + r), I ** r))
check("cours produit en forme algébrique",
      eq((x + I * y) * (a + I * b), (x * a - y * b) + I * (x * b + a * y)))
check("cours inverse (x - iy)/(x^2+y^2)", sp.simplify((x + I * y) * (x - I * y) / (x ** 2 + y ** 2) - 1) == 0)
check("cours Re(i*i) = -1 et Re(i)Re(i) = 0", sp.re(I * I) == -1 and sp.re(I) * sp.re(I) == 0)
check("cours somme des i^k, k=0..7 = 0", eq(sum(I ** k for k in range(8)), 0))
check("cours (1 - i^8)/(1 - i) = 0", eq((1 - I ** 8) / (1 - I), 0))
dev = [comb(4, k) * I ** k for k in range(5)]
check("cours binôme (1+i)^4 : termes 1, 4i, -6, -4i, 1",
      [sp.simplify(d) for d in dev] == [1, 4 * I, -6, -4 * I, 1])
check("cours (1+i)^4 = -4", eq((1 + I) ** 4, -4))
for _ in range(50):
    zz, zp, lam = alea(), alea(), random.uniform(-3, 3)
    A_, B_ = alea(), alea()
    check("cours affixe du milieu", ceq(((A_ + B_) / 2 - A_), (B_ - A_) / 2))
    check("cours Re additive et réelle-linéaire", abs((zz + zp).real - zz.real - zp.real) < 1e-12
          and abs((lam * zz).real - lam * zz.real) < 1e-12)

# =====================================================================
# COURS — II. Conjugaison, module, inégalité triangulaire, disques
# =====================================================================
for _ in range(100):
    zz, zp = alea(), alea()
    n_ = random.randint(0, 7)
    check("cours conj(z+z')", ceq((zz + zp).conjugate(), zz.conjugate() + zp.conjugate()))
    check("cours conj(zz')", ceq((zz * zp).conjugate(), zz.conjugate() * zp.conjugate()))
    check("cours conj(z^n)", ceq((zz ** n_).conjugate(), zz.conjugate() ** n_, 1e-6))
    check("cours conj(1/z') et conj(z/z')", ceq((1 / zp).conjugate(), 1 / zp.conjugate())
          and ceq((zz / zp).conjugate(), zz.conjugate() / zp.conjugate()))
    check("cours Re = (z + conj z)/2, Im = (z - conj z)/(2i)",
          ceq((zz + zz.conjugate()) / 2, zz.real) and ceq((zz - zz.conjugate()) / 2j, zz.imag))
    Z_ = zz * zp.conjugate() + zz.conjugate() * zp
    check("cours z conj(z') + conj(z) z' réel = 2 Re(z conj z')",
          abs(Z_.imag) < 1e-10 and abs(Z_.real - 2 * (zz * zp.conjugate()).real) < 1e-10)
    check("cours |z|^2 = z conj z", abs(abs(zz) ** 2 - (zz * zz.conjugate()).real) < 1e-9)
    check("cours |zz'| = |z||z'| et |z/z'|", abs(abs(zz * zp) - abs(zz) * abs(zp)) < 1e-9
          and abs(abs(zz / zp) - abs(zz) / abs(zp)) < 1e-9)
    check("cours |Re z| <= |z|, |Im z| <= |z|", abs(zz.real) <= abs(zz) + 1e-12 and abs(zz.imag) <= abs(zz) + 1e-12)
    check("cours inégalité triangulaire", abs(zz + zp) <= abs(zz) + abs(zp) + 1e-12)
    check("cours seconde inégalité triangulaire", abs(abs(zz) - abs(zp)) <= abs(zz - zp) + 1e-12)
    check("cours |z+z'|^2 = |z|^2 + 2Re(z conj z') + |z'|^2",
          abs(abs(zz + zp) ** 2 - (abs(zz) ** 2 + 2 * (zz * zp.conjugate()).real + abs(zp) ** 2)) < 1e-9)
    lam = random.uniform(0, 3)
    check("cours cas d'égalité z = lambda z', lambda >= 0", abs(abs(lam * zp + zp) - (abs(lam * zp) + abs(zp))) < 1e-9)
    w_ = zz * zp.conjugate()
    if abs(w_.imag) > 1e-3:
        check("cours égalité impossible si z conj(z') non réel positif", abs(zz + zp) < abs(zz) + abs(zp) - 1e-9)
check("cours quotient (3+i)/(1-2i) = 1/5 + 7i/5", eq((3 + I) / (1 - 2 * I), Q(1, 5) + Q(7, 5) * I))
check("cours (3+i)(1+2i) = 1 + 7i", eq((3 + I) * (1 + 2 * I), 1 + 7 * I))
check("cours |1+2i| = |2-i| = sqrt(5)", sp.Abs(1 + 2 * I) == sqrt(5) and sp.Abs(2 - I) == sqrt(5))
check("cours |(1+2i)^3/(2-i)^2| = sqrt(5)", sp.simplify(sp.Abs((1 + 2 * I) ** 3 / (2 - I) ** 2) - sqrt(5)) == 0)
check("cours |1+i| = sqrt(2)", sp.Abs(1 + I) == sqrt(2))
check("cours i^2 vs |i|^2", eq(I ** 2, -1) and sp.Abs(I) ** 2 == 1)
check("cours (2+i)/i = 1 - 2i", eq((2 + I) / I, 1 - 2 * I))
check("cours iz + 2 + i = i(z + 1 - 2i)", sp.expand(I * z + 2 + I - I * (z + 1 - 2 * I)) == 0)
for _ in range(200):
    zz = complex(random.uniform(-5, 3), random.uniform(-2, 6))
    check("cours disque |iz + 2 + i| <= 3 <=> |z - (-1+2i)| <= 3",
          (abs(1j * zz + 2 + 1j) <= 3) == (abs(zz - (-1 + 2j)) <= 3))
for _ in range(100):
    A_, B_ = alea(), alea()
    m = (A_ + B_) / 2 + 1j * (B_ - A_) * random.uniform(-2, 2)
    check("cours médiatrice |z-a| = |z-b|", abs(abs(m - A_) - abs(m - B_)) < 1e-9)

# =====================================================================
# COURS — III. U, e^{it}, Euler, Moivre, angle moitié, linéarisation, sommes
# =====================================================================
check("cours e^{i0}=1, e^{i pi/2}=i, e^{i pi}=-1, e^{-i pi/2}=-i",
      eq(exp(0), 1) and eq(exp(I * pi / 2), I) and eq(exp(I * pi), -1) and eq(exp(-I * pi / 2), -I))
check("cours e^{i pi/3} = 1/2 + i sqrt(3)/2", eq(exp(I * pi / 3), Q(1, 2) + I * sqrt(3) / 2))
check("cours e^{i pi} + 1 = 0", eq(exp(I * pi) + 1, 0))
check("cours |e^{it}| = 1", sp.simplify(cos(t) ** 2 + sin(t) ** 2 - 1) == 0)
check("cours e^{i(a+b)} = e^{ia} e^{ib} (développement)",
      trig0(sp.expand((cos(a) + I * sin(a)) * (cos(b) + I * sin(b))) - (cos(a + b) + I * sin(a + b))))
check("cours conj(e^{it}) = e^{-it} = 1/e^{it}",
      sp.simplify(sp.conjugate(exp(I * t)) - exp(-I * t)) == 0 and sp.simplify(exp(I * t) * exp(-I * t) - 1) == 0)
for _ in range(50):
    tt, kk = random.uniform(-7, 7), random.randint(-5, 5)
    check("cours e^{it} = e^{i(t + 2k pi)}", ceq(cmath.exp(1j * tt), cmath.exp(1j * (tt + 2 * kk * math.pi))))
    t2 = tt + random.uniform(0.01, 6.2)
    check("cours e^{it} != e^{it'} si t - t' non multiple de 2pi", abs(cmath.exp(1j * tt) - cmath.exp(1j * t2)) > 1e-6)
check("cours Euler cos", sp.simplify((exp(I * t) + exp(-I * t)) / 2 - cos(t)) == 0
      or trig0(sp.expand_complex((exp(I * t) + exp(-I * t)) / 2) - cos(t)))
check("cours Euler sin", trig0(sp.expand_complex((exp(I * t) - exp(-I * t)) / (2 * I)) - sin(t)))
for n_ in range(-6, 10):
    check(f"cours Moivre n={n_}", trig0(sp.expand_complex((cos(t) + I * sin(t)) ** n_) - (cos(n_ * t) + I * sin(n_ * t))))
check("cours (cos t + i sin t)^2 != cos^2 t + i sin^2 t", not trig0((cos(t) + I * sin(t)) ** 2 - (cos(t) ** 2 + I * sin(t) ** 2)))
check("cours (cos t - i sin t)^n = cos nt - i sin nt (n=5)",
      trig0(sp.expand_complex((cos(t) - I * sin(t)) ** 5) - (cos(5 * t) - I * sin(5 * t))))
AM = [
    ("1 + e^{it} = 2cos(t/2)e^{it/2}", 1 + exp(I * t), 2 * cos(t / 2) * exp(I * t / 2)),
    ("1 - e^{it} = -2i sin(t/2)e^{it/2}", 1 - exp(I * t), -2 * I * sin(t / 2) * exp(I * t / 2)),
    ("e^{ip} + e^{iq}", exp(I * p) + exp(I * q), 2 * cos((p - q) / 2) * exp(I * (p + q) / 2)),
    ("e^{ip} - e^{iq}", exp(I * p) - exp(I * q), 2 * I * sin((p - q) / 2) * exp(I * (p + q) / 2)),
]
for nom, g, d in AM:
    check("cours angle moitié " + nom, trig0(sp.expand_complex(g - d)))
for _ in range(100):
    tt = random.uniform(-9, 9)
    check("cours |1 + e^{it}| = 2|cos(t/2)|", abs(abs(1 + cmath.exp(1j * tt)) - 2 * abs(math.cos(tt / 2))) < 1e-12)
    check("cours |1 - e^{it}| = 2|sin(t/2)|", abs(abs(1 - cmath.exp(1j * tt)) - 2 * abs(math.sin(tt / 2))) < 1e-12)
    if -math.pi < tt < math.pi:
        check("cours t dans ]-pi, pi[ : argument t/2 de 1 + e^{it}", abs(cmath.phase(1 + cmath.exp(1j * tt)) - tt / 2) < 1e-9)
SP = [
    (cos(p) + cos(q), 2 * cos((p + q) / 2) * cos((p - q) / 2)),
    (cos(p) - cos(q), -2 * sin((p + q) / 2) * sin((p - q) / 2)),
    (sin(p) + sin(q), 2 * sin((p + q) / 2) * cos((p - q) / 2)),
    (sin(p) - sin(q), 2 * cos((p + q) / 2) * sin((p - q) / 2)),
]
for k_, (g, d) in enumerate(SP):
    check(f"cours somme en produit n°{k_ + 1}", trig0(g - d))
check("cours e^{ip} - e^{iq} = 2 sin d (-sin m + i cos m)",
      trig0(sp.expand_complex(2 * I * sin(a) * (cos(b) + I * sin(b)) - 2 * sin(a) * (-sin(b) + I * cos(b)))))
check("cours sin 5x - sin x = 2 cos 3x sin 2x", trig0(sin(5 * x) - sin(x) - 2 * cos(3 * x) * sin(2 * x)))
check("cours linéarisation cos^3 = (cos 3t + 3 cos t)/4", trig0(cos(t) ** 3 - (cos(3 * t) + 3 * cos(t)) / 4))
check("cours développement (u+v)^3/8 de cos^3",
      sp.expand((u + 1 / u) ** 3) == sp.expand(u ** 3 + 3 * u + 3 / u + 1 / u ** 3))
check("cours primitive de cos^3", sp.simplify(sp.diff(sin(3 * t) / 12 + 3 * sin(t) / 4, t) - cos(t) ** 3) == 0
      or trig0(sp.diff(sin(3 * t) / 12 + 3 * sin(t) / 4, t) - cos(t) ** 3))
c_, s_ = sp.symbols("c s", real=True)
dev4 = sp.expand((c_ + I * s_) ** 4)
check("cours (c + is)^4 développé", sp.expand(dev4 - (c_ ** 4 + 4 * I * c_ ** 3 * s_ - 6 * c_ ** 2 * s_ ** 2 - 4 * I * c_ * s_ ** 3 + s_ ** 4)) == 0)
check("cours cos 4t = c^4 - 6c^2s^2 + s^4", trig0(cos(4 * t) - (cos(t) ** 4 - 6 * cos(t) ** 2 * sin(t) ** 2 + sin(t) ** 4)))
check("cours sin 4t = 4c^3 s - 4 c s^3", trig0(sin(4 * t) - (4 * cos(t) ** 3 * sin(t) - 4 * cos(t) * sin(t) ** 3)))
check("cours cos 4t = 8c^4 - 8c^2 + 1", trig0(cos(4 * t) - (8 * cos(t) ** 4 - 8 * cos(t) ** 2 + 1)))
check("cours c^4 - 6c^2(1-c^2) + (1-c^2)^2 = 8c^4 - 8c^2 + 1",
      sp.expand(c_ ** 4 - 6 * c_ ** 2 * (1 - c_ ** 2) + (1 - c_ ** 2) ** 2 - (8 * c_ ** 4 - 8 * c_ ** 2 + 1)) == 0)
for n_ in range(0, 13):
    for tt in (0.3, 1.1, 2.0, -0.7, 4.4, 5.9):
        S_ = sum(cmath.exp(1j * k * tt) for k in range(n_ + 1))
        F_ = math.sin((n_ + 1) * tt / 2) / math.sin(tt / 2) * cmath.exp(1j * n_ * tt / 2)
        check(f"cours somme des e^(ikt) n={n_}", ceq(S_, F_, 1e-9))
        check(f"cours somme des cos(kt) n={n_}", abs(S_.real - math.sin((n_ + 1) * tt / 2) * math.cos(n_ * tt / 2) / math.sin(tt / 2)) < 1e-9)
        check(f"cours somme des sin(kt) n={n_}", abs(S_.imag - math.sin((n_ + 1) * tt / 2) * math.sin(n_ * tt / 2) / math.sin(tt / 2)) < 1e-9)
    S0 = sum(cmath.exp(1j * k * 2 * math.pi) for k in range(n_ + 1))
    check(f"cours t = 0 [2pi] : sommes n+1 et 0 (n={n_})", abs(S0.real - (n_ + 1)) < 1e-9 and abs(S0.imag) < 1e-9)
check("cours quotient des exponentielles e^{i(n+1)t/2}/e^{it/2} = e^{int/2}",
      sp.simplify(exp(I * (x + 1) * t / 2) / exp(I * t / 2) - exp(I * x * t / 2)) == 0)

# =====================================================================
# COURS — IV. Forme trigonométrique, arguments, a cos t + b sin t
# =====================================================================
check("cours -sqrt(3) + i = 2 e^{5i pi/6}", forme_trigo(-sqrt(3) + I, 2, 5 * pi / 6))
check("cours -2 e^{i pi/3} = 2 e^{4i pi/3}, argument principal -2pi/3",
      eq(-2 * exp(I * pi / 3), 2 * exp(4 * I * pi / 3)) and sp.simplify(sp.arg(sp.expand_complex(-2 * exp(I * pi / 3))) + 2 * pi / 3) == 0)
for _ in range(100):
    zz, zp = alea(), alea()
    n_ = random.randint(-5, 6)
    d1 = cmath.phase(zz * zp) - cmath.phase(zz) - cmath.phase(zp)
    check("cours arg(zz') = arg z + arg z' [2pi]", abs(math.sin(d1 / 2)) < 1e-9)
    d2 = cmath.phase(zz / zp) - cmath.phase(zz) + cmath.phase(zp)
    check("cours arg(z/z') = arg z - arg z' [2pi]", abs(math.sin(d2 / 2)) < 1e-9)
    d3 = cmath.phase(zz.conjugate()) + cmath.phase(zz)
    check("cours arg(conj z) = -arg z [2pi]", abs(math.sin(d3 / 2)) < 1e-9)
    d4 = cmath.phase(zz ** n_) - n_ * cmath.phase(zz)
    check("cours arg(z^n) = n arg z [2pi]", abs(math.sin(d4 / 2)) < 1e-9)
check("cours -1 + i = sqrt(2) e^{3i pi/4}", forme_trigo(-1 + I, sqrt(2), 3 * pi / 4))
check("cours (-1+i)^6 = 8i", eq((-1 + I) ** 6, 8 * I))
check("cours sqrt(2)^6 e^{18 i pi/4} = 8 e^{9 i pi/2} = 8i", eq(sqrt(2) ** 6 * exp(18 * I * pi / 4), 8 * I))
check("cours (-1+i)^2 = -2i et (-2i)^3 = 8i", eq((-1 + I) ** 2, -2 * I) and eq((-2 * I) ** 3, 8 * I))
check("cours a cos t + b sin t = A cos(t - phi) (général)",
      trig0(sp.re(sp.expand_complex((a - I * b) * (cos(t) + I * sin(t)))) - (a * cos(t) + b * sin(t))))
for _ in range(60):
    aa, bb, tt = random.uniform(-4, 4), random.uniform(-4, 4), random.uniform(-7, 7)
    A_ = math.hypot(aa, bb)
    ph = math.atan2(bb, aa)
    check("cours a cos t + b sin t = A cos(t - phi) (numérique)", abs(aa * math.cos(tt) + bb * math.sin(tt) - A_ * math.cos(tt - ph)) < 1e-9)
check("cours -1 + i = sqrt(2) e^{3i pi/4} et -cos t + sin t = sqrt(2) cos(t - 3pi/4)",
      trig0(-cos(t) + sin(t) - sqrt(2) * cos(t - 3 * pi / 4)))
check("cours maximum de -cos t + sin t en 3pi/4 vaut sqrt(2)", sp.simplify((-cos(t) + sin(t)).subs(t, 3 * pi / 4) - sqrt(2)) == 0)

# =====================================================================
# COURS — V. Équations algébriques
# =====================================================================
check("cours (2i)^2 = (-2i)^2 = -4", eq((2 * I) ** 2, -4) and eq((-2 * I) ** 2, -4))
for _ in range(50):
    R_, al = random.uniform(0.1, 5), random.uniform(-7, 7)
    w0 = math.sqrt(R_) * cmath.exp(1j * al / 2)
    check("cours racine carrée sqrt(R) e^{i alpha/2}", ceq(w0 ** 2, R_ * cmath.exp(1j * al), 1e-9))
check("cours |8 - 6i| = 10", sp.Abs(8 - 6 * I) == 10)
check("cours racines carrées de 8 - 6i : 3 - i et -3 + i", eq((3 - I) ** 2, 8 - 6 * I) and eq((-3 + I) ** 2, 8 - 6 * I))
X_, Y_ = sp.symbols("X Y", real=True)
sol = sp.solve([X_ ** 2 - Y_ ** 2 - 8, X_ ** 2 + Y_ ** 2 - 10, 2 * X_ * Y_ + 6], [X_, Y_], dict=True)
check("cours système des racines carrées de 8 - 6i", {(s[X_], s[Y_]) for s in sol} == {(3, -1), (-3, 1)})
check("cours absurdité sqrt(-1) : i*i = -1", eq(I * I, -1))
A2, B2, C2, D2 = sp.symbols("A2 B2 C2 delta")
canon = A2 * ((z + B2 / (2 * A2)) ** 2 - (B2 ** 2 - 4 * A2 * C2) / (4 * A2 ** 2))
check("cours forme canonique", sp.simplify(sp.expand(canon - (A2 * z ** 2 + B2 * z + C2))) == 0)
fact = A2 * (z + (B2 - D2) / (2 * A2)) * (z + (B2 + D2) / (2 * A2))
check("cours factorisation avec delta^2 = Delta",
      sp.simplify(sp.expand(fact - A2 * ((z + B2 / (2 * A2)) ** 2 - (D2 / (2 * A2)) ** 2))) == 0)
check("cours somme et produit des racines",
      sp.simplify((-B2 - D2) / (2 * A2) + (-B2 + D2) / (2 * A2) + B2 / A2) == 0
      and sp.simplify(((-B2 - D2) / (2 * A2) * (-B2 + D2) / (2 * A2)).subs(D2 ** 2, B2 ** 2 - 4 * A2 * C2) - C2 / A2) == 0
      or sp.simplify(sp.expand((B2 ** 2 - D2 ** 2) / (4 * A2 ** 2)).subs(D2, sp.sqrt(B2 ** 2 - 4 * A2 * C2)) - C2 / A2) == 0)
Dl = (4 + 3 * I) ** 2 - 4 * (1 + 7 * I)
check("cours Delta = 3 - 4i", eq(Dl, 3 - 4 * I))
check("cours 16 + 24i - 9 - 4 - 28i = 3 - 4i", eq(16 + 24 * I - 9 - 4 - 28 * I, 3 - 4 * I))
check("cours |3 - 4i| = 5 ; delta = 2 - i", sp.Abs(3 - 4 * I) == 5 and eq((2 - I) ** 2, 3 - 4 * I))
check("cours solutions 1 + 2i et 3 + i", eq((4 + 3 * I - (2 - I)) / 2, 1 + 2 * I) and eq((4 + 3 * I + (2 - I)) / 2, 3 + I))
for r_ in (1 + 2 * I, 3 + I):
    check("cours racine de z^2 - (4+3i)z + 1 + 7i", eq(r_ ** 2 - (4 + 3 * I) * r_ + 1 + 7 * I, 0))
check("cours somme et produit 4 + 3i et 1 + 7i", eq((1 + 2 * I) + (3 + I), 4 + 3 * I) and eq((1 + 2 * I) * (3 + I), 1 + 7 * I))
check("cours racines conjuguées (coefficients réels, Delta < 0)", eq(((-2 + 2 * I) / 2) ** 2 + 2 * ((-2 + 2 * I) / 2) + 2, 0))
for n_ in range(1, 8):
    k_ = sp.symbols("k", integer=True)
    fac = (z - w) * sum(w ** jj * z ** (n_ - 1 - jj) for jj in range(n_))
    check(f"cours z^k - a^k factorisé (k={n_})", sp.expand(fac - (z ** n_ - w ** n_)) == 0)
Pz = z ** 3 - 3 * z ** 2 + 4 * z - 2
check("cours P(1) = 0", Pz.subs(z, 1) == 0)
check("cours (z-1)(z^2 + beta z + gamma) développé", sp.expand((z - 1) * (z ** 2 + b * z + a)) ==
      sp.expand(z ** 3 + (b - 1) * z ** 2 + (a - b) * z - a))
check("cours P = (z-1)(z^2 - 2z + 2)", sp.expand((z - 1) * (z ** 2 - 2 * z + 2) - Pz) == 0)
check("cours racines 1, 1 + i, 1 - i", set(sp.solve(Pz, z)) == {1, 1 + I, 1 - I})
check("cours discriminant -4 = (2i)^2", eq((-2) ** 2 - 4 * 2, -4) and eq((2 * I) ** 2, -4))
for n_ in range(1, 6):
    cs = [random.randint(-4, 4) + 1j * random.randint(-4, 4) for _ in range(n_ + 1)]
    aa = alea()
    cs[0] = -sum(cs[k] * aa ** k for k in range(1, n_ + 1))
    Pnum = lambda zz: sum(cs[k] * zz ** k for k in range(n_ + 1))
    # quotient par division synthétique
    dq = [0j] * n_
    dq[n_ - 1] = cs[n_]
    for k in range(n_ - 1, 0, -1):
        dq[k - 1] = cs[k] + aa * dq[k]
    zz = alea()
    check(f"cours P(z) = (z - a)Q(z), coefficient dominant c_n (n={n_})",
          ceq(Pnum(zz), (zz - aa) * sum(dq[k] * zz ** k for k in range(n_)), 1e-6) and dq[n_ - 1] == cs[n_])

# =====================================================================
# COURS — VI. Racines n-ièmes
# =====================================================================
for n_ in range(1, 13):
    pts = [cmath.exp(2j * math.pi * k / n_) for k in range(n_)]
    check(f"cours U_{n_} : z^n = 1", all(ceq(zz ** n_, 1, 1e-9) for zz in pts))
    distincts = all(abs(pts[i_] - pts[j_]) > 1e-6 for i_ in range(n_) for j_ in range(i_ + 1, n_))
    check(f"cours U_{n_} : n points distincts", distincts)
    if n_ >= 2:
        check(f"cours somme des racines {n_}-ièmes = 0", ceq(sum(pts), 0, 1e-9))
    for kk in range(-20, 21):
        mm = kk % n_
        check(f"cours réduction k -> k mod n (n={n_})", ceq(cmath.exp(2j * math.pi * kk / n_), pts[mm], 1e-9))
    if n_ >= 3:
        cotes = {round(abs(pts[(k + 1) % n_] - pts[k]), 9) for k in range(n_)}
        check(f"cours U_{n_} polygone régulier (côtés égaux)", len(cotes) == 1)
check("cours U_2 et U_4", set(sp.solve(z ** 2 - 1, z)) == {1, -1} and set(sp.solve(z ** 4 - 1, z)) == {1, -1, I, -I})
check("cours j = -1/2 + i sqrt(3)/2", eq(j, -Q(1, 2) + I * sqrt(3) / 2))
check("cours j^3 = 1", eq(j ** 3, 1))
check("cours j^2 = conj(j) = 1/j", eq(j ** 2, sp.conjugate(j)) and eq(j ** 2, 1 / j))
check("cours 1 + j + j^2 = 0", eq(1 + j + j ** 2, 0))
Zc = 4 * sqrt(2) * (-1 + I)
check("cours 4 sqrt(2)(-1 + i) = 8 e^{3i pi/4}", forme_trigo(Zc, 8, 3 * pi / 4))
for k_ in range(3):
    zk = 2 * exp(I * (pi / 4 + 2 * k_ * pi / 3))
    check(f"cours racine cubique z_{k_}^3 = Z", eq(zk ** 3, Zc))
check("cours z_0 = sqrt(2) + i sqrt(2)", eq(2 * exp(I * pi / 4), sqrt(2) + I * sqrt(2)))
check("cours z_1 = 2e^{11 i pi/12}, z_2 = 2e^{19 i pi/12}",
      eq(2 * exp(I * (pi / 4 + 2 * pi / 3)), 2 * exp(11 * I * pi / 12)) and eq(2 * exp(I * (pi / 4 + 4 * pi / 3)), 2 * exp(19 * I * pi / 12)))
for _ in range(30):
    n_ = random.randint(1, 9)
    Z_ = alea()
    R_, al = abs(Z_), cmath.phase(Z_)
    sols = [R_ ** (1 / n_) * cmath.exp(1j * (al + 2 * k * math.pi) / n_) for k in range(n_)]
    check("cours racines n-ièmes d'un complexe", all(ceq(s ** n_, Z_, 1e-8) for s in sols))
    check("cours racines n-ièmes = z0 * U_n", all(ceq(sols[k], sols[0] * cmath.exp(2j * math.pi * k / n_), 1e-9) for k in range(n_)))

# =====================================================================
# COURS — VII. Exponentielle complexe
# =====================================================================
for _ in range(100):
    zz, zp = alea(), alea()
    check("cours |e^z| = e^{Re z}", abs(abs(cmath.exp(zz)) - math.exp(zz.real)) < 1e-9 * math.exp(zz.real))
    check("cours Im z argument de e^z", abs(math.sin((cmath.phase(cmath.exp(zz)) - zz.imag) / 2)) < 1e-9)
    check("cours e^{z+z'} = e^z e^{z'}", ceq(cmath.exp(zz + zp), cmath.exp(zz) * cmath.exp(zp), 1e-7))
    check("cours conj(e^z) = e^{conj z}", ceq(cmath.exp(zz).conjugate(), cmath.exp(zz.conjugate()), 1e-8))
    check("cours 1/e^z = e^{-z}", ceq(1 / cmath.exp(zz), cmath.exp(-zz), 1e-7))
    kk = random.randint(-4, 4)
    check("cours e^{z + 2ik pi} = e^z", ceq(cmath.exp(zz + 2j * kk * math.pi), cmath.exp(zz), 1e-8))
check("cours 1 - i sqrt(3) = 2 e^{-i pi/3}", forme_trigo(1 - I * sqrt(3), 2, -pi / 3))
for kk in range(-3, 4):
    zk = complex(math.log(2), -math.pi / 3 + 2 * kk * math.pi)
    check(f"cours solution de e^z = 1 - i sqrt 3 (k={kk})", ceq(cmath.exp(zk), 1 - 1j * math.sqrt(3), 1e-9))

# =====================================================================
# COURS — VIII. Géométrie
# =====================================================================
for _ in range(100):
    A_, B_, C_ = alea(), alea(), alea()
    qv = (C_ - A_) / (B_ - A_)
    check("cours |(c-a)/(b-a)| = AC/AB", abs(abs(qv) - abs(C_ - A_) / abs(B_ - A_)) < 1e-9)
    ang = cmath.phase(C_ - A_) - cmath.phase(B_ - A_)
    check("cours arg (c-a)/(b-a) = (AB, AC)", abs(math.sin((cmath.phase(qv) - ang) / 2)) < 1e-9)
    lam = random.uniform(-3, 3)
    check("cours alignés => quotient réel", abs(((A_ + lam * (B_ - A_)) - A_) / (B_ - A_) - lam) < 1e-9)
    Cp = A_ + 1j * lam * (B_ - A_)
    check("cours perpendiculaires => quotient imaginaire pur", abs(((Cp - A_) / (B_ - A_)).real) < 1e-9)
    Ce = A_ + cmath.exp(1j * math.pi / 3) * (B_ - A_)
    check("cours équilatéral direct <=> quotient = e^{i pi/3}",
          abs(abs(Ce - A_) - abs(B_ - A_)) < 1e-9 and abs(abs(Ce - B_) - abs(B_ - A_)) < 1e-9)
qr = (4 + 2 * I - 2) / (1 + I - 2)
check("cours exemple (c-a)/(b-a) = -2i", eq(qr, -2 * I))
check("cours (2+2i)(-1-i) = -4i et (-1+i)(-1-i) = 2", eq((2 + 2 * I) * (-1 - I), -4 * I) and eq((-1 + I) * (-1 - I), 2))
check("cours exemple AC = 2AB", sp.Abs(4 + 2 * I - 2) == 2 * sp.Abs(1 + I - 2))
for _ in range(50):
    om, zz, kk, tt = alea(), alea(), random.uniform(-3, 3), random.uniform(-6, 6)
    zr = om + cmath.exp(1j * tt) * (zz - om)
    check("cours rotation : distance au centre conservée", abs(abs(zr - om) - abs(zz - om)) < 1e-9)
    check("cours rotation : angle theta", abs(math.sin((cmath.phase((zr - om) / (zz - om)) - tt) / 2)) < 1e-9)
    aa = alea()
    if abs(aa - 1) > 1e-3:
        bb = alea()
        omg = bb / (1 - aa)
        check("cours point fixe b/(1-a)", ceq(aa * omg + bb, omg, 1e-9))
        check("cours f(z) - omega = a(z - omega)", ceq(aa * zz + bb - omg, aa * (zz - omg), 1e-8))
        r_, th_ = abs(aa), cmath.phase(aa)
        rot = lambda v: omg + cmath.exp(1j * th_) * (v - omg)
        hom = lambda v: omg + r_ * (v - omg)
        check("cours similitude = rotation o homothétie = homothétie o rotation",
              ceq(rot(hom(zz)), aa * zz + bb, 1e-8) and ceq(hom(rot(zz)), aa * zz + bb, 1e-8))
        z1, z2, z3 = alea(), alea(), alea()
        f = lambda v: aa * v + bb
        check("cours similitude : distances multipliées par |a|", abs(abs(f(z2) - f(z1)) - abs(aa) * abs(z2 - z1)) < 1e-9)
        check("cours similitude : quotient conservé", ceq((f(z3) - f(z1)) / (f(z2) - f(z1)), (z3 - z1) / (z2 - z1), 1e-8))
    z1, z2, z3 = alea(), alea(), alea()
    q1 = (z3 - z1) / (z2 - z1)
    q2 = (z3.conjugate() - z1.conjugate()) / (z2.conjugate() - z1.conjugate())
    check("cours conjugaison : angles opposés", ceq(q2, q1.conjugate(), 1e-9))
    check("cours -conj(z) : réflexion d'axe imaginaire", ceq(-zz.conjugate(), complex(-zz.real, zz.imag)))
fz = lambda v: 2 * I * v + 1 - 2 * I
check("cours exemple similitude : point fixe 1", eq(fz(1), 1) and eq((1 - 2 * I) / (1 - 2 * I), 1))
check("cours exemple similitude : 2i = 2 e^{i pi/2}", forme_trigo(2 * I, 2, pi / 2))
check("cours exemple f(2) = 1 + 2i", eq(fz(2), 1 + 2 * I))
check("cours exemple f(z) - 1 = 2i(z - 1)", sp.expand(fz(z) - 1 - 2 * I * (z - 1)) == 0)

# =====================================================================
# FICHE (formules non déjà contrôlées)
# =====================================================================
check("fiche -2 e^{i theta} = 2 e^{i(theta + pi)}", trig0(sp.expand_complex(-2 * exp(I * th) - 2 * exp(I * (th + pi)))))
check("fiche cercle |z + 1 - 2i| = 3 : centre -1 + 2i", eq(-(1 - 2 * I), -1 + 2 * I))
check("fiche e^{i pi/3} : équilatéral direct", eq(exp(I * pi / 3), Q(1, 2) + I * sqrt(3) / 2))

# =====================================================================
# EXERCICE 1
# =====================================================================
check("ex1 (4-3i)(2+5i) = 23 + 14i", eq((4 - 3 * I) * (2 + 5 * I), 23 + 14 * I))
check("ex1 8 + 20i - 6i - 15i^2 = 23 + 14i", eq(8 + 20 * I - 6 * I - 15 * I ** 2, 23 + 14 * I))
check("ex1 (1-2i)^3 = -11 + 2i", eq((1 - 2 * I) ** 3, -11 + 2 * I))
check("ex1 (2i)^2 = -4, (2i)^3 = -8i", eq((2 * I) ** 2, -4) and eq((2 * I) ** 3, -8 * I))
check("ex1 1 - 6i + 3(-4) - (-8i) = -11 + 2i", eq(1 - 6 * I + 3 * (-4) - (-8 * I), -11 + 2 * I))
check("ex1 (7+i)/(3-i) = 2 + i", eq((7 + I) / (3 - I), 2 + I))
check("ex1 (7+i)(3+i) = 21 + 7i + 3i - 1", eq((7 + I) * (3 + I), 21 + 7 * I + 3 * I - 1))
check("ex1 2027 = 4*506 + 3 et i^2027 = -i", 2027 == 4 * 506 + 3 and eq(I ** 2027, -I))
check("ex1 z/conj z = 3/5 + 4i/5 pour z = 2 + i", eq((2 + I) / (2 - I), Q(3, 5) + Q(4, 5) * I))
check("ex1 (2+i)^2 = 4 + 4i - 1", eq((2 + I) ** 2, 3 + 4 * I))
check("ex1 |z/conj z| = 1", sp.Abs(Q(3, 5) + Q(4, 5) * I) == 1)
a1, b1, c1 = 1 + I, -2 + 2 * I, -1 - 2 * I
check("ex1 AB : b - a = -3 + i", eq(b1 - a1, -3 + I))
check("ex1 I = -i/2", eq((a1 + c1) / 2, -I / 2))
d1 = a1 + c1 - b1
check("ex1 d = 2 - 3i", eq(d1, 2 - 3 * I))
check("ex1 AB = DC", eq(b1 - a1, c1 - d1))
check("ex1 milieu de [BD] = I", eq((b1 + d1) / 2, -I / 2))
check("ex1 AB = CD donnerait -4 - i", eq(b1 + c1 - a1, -4 - I))
check("ex1 symétriques de a", eq(sp.conjugate(a1), 1 - I) and eq(-sp.conjugate(a1), -1 + I) and eq(-a1, -1 - I))
Z1 = (1 + I) ** 5 * (3 - 4 * I) / (sqrt(3) + I) ** 3
check("ex1 |Z| = 5 sqrt(2)/2", sp.simplify(sp.Abs(sp.expand_complex(Z1)) - 5 * sqrt(2) / 2) == 0)
check("ex1 modules sqrt(2), 5, 2 et sqrt(2)^5 = 4 sqrt(2)",
      sp.Abs(1 + I) == sqrt(2) and sp.Abs(3 - 4 * I) == 5 and sp.Abs(sqrt(3) + I) == 2 and sp.simplify(sqrt(2) ** 5 - 4 * sqrt(2)) == 0)
solz = sp.solve([x ** 2 - y ** 2 - x, 2 * x * y + y], [x, y], dict=True)
check("ex1 système z^2 = conj z : 4 solutions",
      {(s[x], s[y]) for s in solz} == {(0, 0), (1, 0), (-Q(1, 2), sqrt(3) / 2), (-Q(1, 2), -sqrt(3) / 2)})
for s_ in (0, 1, -Q(1, 2) + I * sqrt(3) / 2, -Q(1, 2) - I * sqrt(3) / 2):
    check("ex1 solution de z^2 = conj z", eq(sp.sympify(s_) ** 2, sp.conjugate(s_)))
    if s_ != 0:
        check("ex1 solutions non nulles : z^3 = 1", eq(sp.sympify(s_) ** 3, 1))
check("ex1 1/4 - y^2 = -1/2 <=> y^2 = 3/4", sp.solve(Q(1, 4) - y ** 2 + Q(1, 2), y) == [-sqrt(3) / 2, sqrt(3) / 2])

# =====================================================================
# EXERCICE 2
# =====================================================================
z1, z2, z3 = -2 + 2 * I, -1 - I * sqrt(3), -5 * I
z4 = -3 * exp(I * pi / 6)
check("ex2 z1 = 2 sqrt(2) e^{3i pi/4}", forme_trigo(z1, 2 * sqrt(2), 3 * pi / 4))
check("ex2 z2 = 2 e^{-2i pi/3}", forme_trigo(z2, 2, -2 * pi / 3))
check("ex2 z3 = 5 e^{-i pi/2}", forme_trigo(z3, 5, -pi / 2))
check("ex2 z4 = 3 e^{7i pi/6} = 3 e^{-5i pi/6}", eq(z4, 3 * exp(7 * I * pi / 6)) and eq(z4, 3 * exp(-5 * I * pi / 6)))
check("ex2 argument principal de z4 = -5pi/6", sp.simplify(sp.arg(sp.expand_complex(z4)) + 5 * pi / 6) == 0)
check("ex2 z5 = e^{i(pi/2 - theta)}", trig0(sp.expand_complex(sin(th) + I * cos(th) - exp(I * (pi / 2 - th)))))
Z2 = z1 ** 4 / z2 ** 3
check("ex2 |Z| = 8", sp.simplify(sp.Abs(sp.expand_complex(Z2))) == 8)
check("ex2 Z = -8", eq(Z2, -8))
check("ex2 4*3pi/4 - 3*(-2pi/3) = 5pi", sp.simplify(4 * 3 * pi / 4 - 3 * (-2 * pi / 3) - 5 * pi) == 0)
check("ex2 z1^2 = -8i, z1^4 = -64", eq(z1 ** 2, -8 * I) and eq(z1 ** 4, -64))
check("ex2 z2^2 = -2 + 2i sqrt 3, z2^3 = 8", eq(z2 ** 2, -2 + 2 * I * sqrt(3)) and eq(z2 ** 3, 8))
check("ex2 1 - i sqrt 3 = 2 e^{-i pi/3}", forme_trigo(1 - I * sqrt(3), 2, -pi / 3))
for n_ in range(0, 40):
    wn = sp.expand_complex((1 - I * sqrt(3)) ** n_)
    re_, im_ = sp.simplify(sp.re(wn)), sp.simplify(sp.im(wn))
    check(f"ex2 (1 - i sqrt 3)^{n_} réel <=> 3 | n", (im_ == 0) == (n_ % 3 == 0))
    check(f"ex2 (1 - i sqrt 3)^{n_} réel > 0 <=> 6 | n", (im_ == 0 and re_ > 0) == (n_ % 6 == 0))
    check(f"ex2 (1 - i sqrt 3)^{n_} jamais imaginaire pur", re_ != 0)
check("ex2 (1 - i sqrt 3)^3 = -8 et ^6 = 64", eq((1 - I * sqrt(3)) ** 3, -8) and eq((1 - I * sqrt(3)) ** 6, 64))
check("ex2 3 - i sqrt 3 = 2 sqrt 3 e^{-i pi/6}", forme_trigo(3 - I * sqrt(3), 2 * sqrt(3), -pi / 6))
check("ex2 3/(2 sqrt 3) = sqrt 3/2", sp.simplify(3 / (2 * sqrt(3)) - sqrt(3) / 2) == 0)
fe2 = 3 * cos(t) - sqrt(3) * sin(t)
check("ex2 f(t) = 2 sqrt 3 cos(t + pi/6)", trig0(fe2 - 2 * sqrt(3) * cos(t + pi / 6)))
check("ex2 f(0) = 3", fe2.subs(t, 0) == 3)
check("ex2 f(-pi/6) = 2 sqrt 3", sp.simplify(fe2.subs(t, -pi / 6) - 2 * sqrt(3)) == 0)
check("ex2 f(5pi/6) = -2 sqrt 3", sp.simplify(fe2.subs(t, 5 * pi / 6) + 2 * sqrt(3)) == 0)
grille = [k * 0.001 for k in range(-7000, 7000)]
vals = [3 * math.cos(v) - math.sqrt(3) * math.sin(v) for v in grille]
check("ex2 max et min numériques de f", abs(max(vals) - 2 * math.sqrt(3)) < 1e-5 and abs(min(vals) + 2 * math.sqrt(3)) < 1e-5)

# =====================================================================
# EXERCICE 3
# =====================================================================
for _ in range(200):
    zz, zp = alea(), alea()
    check("ex3 identité du parallélogramme",
          abs(abs(zz + zp) ** 2 + abs(zz - zp) ** 2 - 2 * (abs(zz) ** 2 + abs(zp) ** 2)) < 1e-8)
for _ in range(400):
    zz = complex(random.uniform(-4, 6), random.uniform(-5, 5))
    check("ex3 E2 : |2z + 2 - 4i| < 2 <=> |z - (-1+2i)| < 1", (abs(2 * zz + 2 - 4j) < 2) == (abs(zz - (-1 + 2j)) < 1))
    check("ex3 E5 : |conj z - 1 - i| <= 1 <=> |z - (1 - i)| <= 1", (abs(zz.conjugate() - 1 - 1j) <= 1) == (abs(zz - (1 - 1j)) <= 1))
    check("ex3 E1 : |z - 2 + i| = distance à 2 - i", abs(abs(zz - 2 + 1j) - abs(zz - (2 - 1j))) < 1e-12)
check("ex3 E3 : médiatrice y = -3x + 4",
      sp.expand((x - 3) ** 2 + y ** 2 - x ** 2 - (y + 1) ** 2 - (-6 * x + 9 - 2 * y - 1)) == 0
      and sp.solve(-6 * x + 9 - 2 * y - 1, y) == [4 - 3 * x])
for xx in (-1, 0, 0.5, 1.5, 2, 3):
    zz = complex(xx, -3 * xx + 4)
    check("ex3 E3 : points de la droite équidistants", abs(abs(zz - 3) - abs(zz + 1j)) < 1e-9)
check("ex3 E3 : milieu de [AB] sur la droite", abs(-3 * 1.5 + 4 - (-0.5)) < 1e-12)
check("ex3 conj(conj z - 1 - i) = z - 1 + i", sp.simplify(sp.conjugate(sp.conjugate(z) - 1 - I) - (z - 1 + I)) == 0)
for _ in range(500):
    zz = complex(random.uniform(-3, 3), random.choice([0, random.uniform(-2, 2)]))
    sur = abs(zz.imag) < 1e-12 and -1 <= zz.real <= 1
    check("ex3 |z-1| + |z+1| = 2 <=> z dans [-1, 1]", (abs(abs(zz - 1) + abs(zz + 1) - 2) < 1e-12) == sur)
for lam in [k / 10 for k in range(0, 200)]:
    zz = (1 - lam) / (1 + lam)
    check("ex3 z = (1 - lambda)/(1 + lambda) dans ]-1, 1]", -1 < zz <= 1 and abs(zz - (-1 + 2 / (1 + lam))) < 1e-12)
w2 = sp.symbols("w2")
for _ in range(400):
    tt = random.uniform(-math.pi, math.pi)
    zz = 2 * cmath.exp(1j * tt)
    m_ = abs(zz ** 2 + 1)
    check("ex3 |z| = 2 : 3 <= |z^2 + 1| <= 5", 3 - 1e-12 <= m_ <= 5 + 1e-12)
    ww = zz ** 2
    check("ex3 |w + 1|^2 = 17 + 2 Re w", abs(abs(ww + 1) ** 2 - (17 + 2 * ww.real)) < 1e-9)
    check("ex3 |1/(z^2+1)| <= 1/3", abs(1 / (zz ** 2 + 1)) <= 1 / 3 + 1e-12)
for zz, val in ((2, 5), (-2, 5), (2 * I, 3), (-2 * I, 3)):
    check(f"ex3 égalité en z = {zz}", sp.Abs(sp.expand(sp.sympify(zz) ** 2 + 1)) == val)
check("ex3 z^2 = 4 <=> z = ±2 ; z^2 = -4 <=> z = ±2i",
      set(sp.solve(z ** 2 - 4, z)) == {2, -2} and set(sp.solve(z ** 2 + 4, z)) == {2 * I, -2 * I})

# =====================================================================
# EXERCICE 4
# =====================================================================
check("ex4 |-15 + 8i| = 17", sp.Abs(-15 + 8 * I) == 17)
sol = sp.solve([X_ ** 2 - Y_ ** 2 + 15, X_ ** 2 + Y_ ** 2 - 17, 2 * X_ * Y_ - 8], [X_, Y_], dict=True)
check("ex4 racines carrées de -15 + 8i : ±(1 + 4i)", {(s[X_], s[Y_]) for s in sol} == {(1, 4), (-1, -4)})
check("ex4 (1 + 4i)^2 = -15 + 8i et (1 - 4i)^2 = -15 - 8i", eq((1 + 4 * I) ** 2, -15 + 8 * I) and eq((1 - 4 * I) ** 2, -15 - 8 * I))
sol = sp.solve([X_ ** 2 - Y_ ** 2, X_ ** 2 + Y_ ** 2 - 2, 2 * X_ * Y_ + 2], [X_, Y_], dict=True)
check("ex4 racines carrées de -2i : ±(1 - i)", {(s[X_], s[Y_]) for s in sol} == {(1, -1), (-1, 1)})
check("ex4 sqrt(2) e^{-i pi/4} = 1 - i", eq(sqrt(2) * exp(-I * pi / 4), 1 - I) and forme_trigo(-2 * I, 2, -pi / 2))
D4 = (3 + I) ** 2 - 4 * (4 + 3 * I)
check("ex4 Delta = -8 - 6i", eq(D4, -8 - 6 * I) and eq(9 + 6 * I - 1 - 16 - 12 * I, -8 - 6 * I))
check("ex4 |Delta| = 10, delta = 1 - 3i", sp.Abs(-8 - 6 * I) == 10 and eq((1 - 3 * I) ** 2, -8 - 6 * I))
r1, r2 = (3 + I + (1 - 3 * I)) / 2, (3 + I - (1 - 3 * I)) / 2
check("ex4 solutions 2 - i et 1 + 2i", eq(r1, 2 - I) and eq(r2, 1 + 2 * I))
for r_ in (2 - I, 1 + 2 * I):
    check("ex4 racine de l'équation", eq(r_ ** 2 - (3 + I) * r_ + 4 + 3 * I, 0))
check("ex4 somme et produit", eq((2 - I) + (1 + 2 * I), 3 + I) and eq((2 - I) * (1 + 2 * I), 4 + 3 * I))
check("ex4 Delta = -4 sin^2 = (2i sin)^2", trig0(4 * cos(th) ** 2 - 4 + 4 * sin(th) ** 2) and eq((2 * I) ** 2, -4))
check("ex4 z^2 - 2cos(theta) z + 1 = (z - e^{i theta})(z - e^{-i theta})",
      trig0(sp.expand_complex(sp.expand((z - exp(I * th)) * (z - exp(-I * th))) - (z ** 2 - 2 * cos(th) * z + 1)).subs(z, 0.7 + 0.3 * I)))
for _ in range(50):
    tt = random.uniform(-7, 7)
    for s_ in (cmath.exp(1j * tt), cmath.exp(-1j * tt)):
        check("ex4 e^{±i theta} racines", abs(s_ ** 2 - 2 * math.cos(tt) * s_ + 1) < 1e-10)
P4 = z ** 3 + (1 - 2 * I) * z ** 2 + (1 - 2 * I) * z - 2 * I
Piy = sp.expand(P4.subs(z, I * y))
check("ex4 Re P(iy) = -y^2 + 2y", sp.simplify(sp.re(Piy) - (-y ** 2 + 2 * y)) == 0)
check("ex4 Im P(iy) = -y^3 + 2y^2 + y - 2", sp.simplify(sp.im(Piy) - (-y ** 3 + 2 * y ** 2 + y - 2)) == 0)
check("ex4 seule racine imaginaire pure : 2i",
      set(sp.solve(-y ** 2 + 2 * y, y)) & set(sp.solve(-y ** 3 + 2 * y ** 2 + y - 2, y)) == {2})
check("ex4 Im P(i0) = -2", (-y ** 3 + 2 * y ** 2 + y - 2).subs(y, 0) == -2)
check("ex4 développement (z - 2i)(z^2 + bz + c)",
      sp.expand((z - 2 * I) * (z ** 2 + b * z + a) - (z ** 3 + (b - 2 * I) * z ** 2 + (a - 2 * I * b) * z - 2 * I * a)) == 0)
check("ex4 P = (z - 2i)(z^2 + z + 1)", sp.expand((z - 2 * I) * (z ** 2 + z + 1) - P4) == 0)
check("ex4 solutions 2i, j, j^2", set(sp.solve(P4, z)) == {2 * I, -Q(1, 2) + sqrt(3) * I / 2, -Q(1, 2) - sqrt(3) * I / 2})

# =====================================================================
# EXERCICE 5
# =====================================================================
check("ex5 1 - e^{it} = 2 sin(t/2) e^{i(t-pi)/2}", trig0(sp.expand_complex(1 - exp(I * t) - 2 * sin(t / 2) * exp(I * (t - pi) / 2))))
check("ex5 -i = e^{-i pi/2}", eq(exp(-I * pi / 2), -I))
for _ in range(200):
    tt = random.uniform(1e-3, 2 * math.pi - 1e-3)
    m_ = cmath.exp(1j * tt)
    check("ex5 IM = 2 sin(t/2) > 0", abs(abs(1 - m_) - 2 * math.sin(tt / 2)) < 1e-12 and math.sin(tt / 2) > 0)
    check("ex5 argument de 1 - e^{it} = (t - pi)/2", abs(cmath.phase(1 - m_) - (tt - math.pi) / 2) < 1e-9)
    z1p = 1 + m_
    if tt < math.pi - 1e-6:
        check("ex5 t < pi : module 2cos(t/2), argument t/2",
              abs(abs(z1p) - 2 * math.cos(tt / 2)) < 1e-12 and abs(math.sin((cmath.phase(z1p) - tt / 2) / 2)) < 1e-9)
    elif tt > math.pi + 1e-6:
        check("ex5 t > pi : module -2cos(t/2), argument t/2 + pi",
              abs(abs(z1p) + 2 * math.cos(tt / 2)) < 1e-12 and abs(math.sin((cmath.phase(z1p) - tt / 2 - math.pi) / 2)) < 1e-9)
        Wt = (m_ + 1) / (m_ - 1)
    if abs(tt - math.pi) > 1e-6:
        Wt = (m_ + 1) / (m_ - 1)
        check("ex5 W imaginaire pur", abs(Wt.real) < 1e-9)
        check("ex5 W = -i cot(t/2)", ceq(Wt, -1j * math.cos(tt / 2) / math.sin(tt / 2), 1e-8))
        check("ex5 conj W = -W", ceq(Wt.conjugate(), -Wt, 1e-9))
        check("ex5 (-1-z)/(1-z) = W", ceq((-1 - m_) / (1 - m_), Wt, 1e-9))
        check("ex5 angle droit en M (produit scalaire nul)",
              abs(((-1 - m_) * (1 - m_).conjugate()).real) < 1e-9)
check("ex5 1 + e^{i 3pi/2} : module sqrt 2 = -2cos(3pi/4)", sp.simplify(sp.Abs(sp.expand_complex(1 + exp(3 * I * pi / 2))) - sqrt(2)) == 0
      and sp.simplify(2 * cos(3 * pi / 4) + sqrt(2)) == 0)
Z5 = I + exp(I * pi / 4)
check("ex5 Z = 2 cos(pi/8) e^{3i pi/8}", eq(Z5, 2 * cos(pi / 8) * exp(3 * I * pi / 8)))
check("ex5 forme algébrique de Z", eq(Z5, sqrt(2) / 2 + (1 + sqrt(2) / 2) * I))
check("ex5 |Z|^2 = 2 + sqrt 2", sp.simplify(sp.Abs(sp.expand_complex(Z5)) ** 2 - (2 + sqrt(2))) == 0)
check("ex5 1/2 + 1 + sqrt2 + 1/2 = 2 + sqrt 2", sp.simplify(Q(2, 4) + (1 + sqrt(2) / 2) ** 2 - (2 + sqrt(2))) == 0)
check("ex5 cos(pi/8) = sqrt(2 + sqrt 2)/2", sp.simplify(cos(pi / 8) - sqrt(2 + sqrt(2)) / 2) == 0
      or abs(float(cos(pi / 8) - sqrt(2 + sqrt(2)) / 2)) < 1e-15)
check("ex5 tan(3pi/8) = 1 + sqrt 2", sp.simplify(sp.tan(3 * pi / 8) - 1 - sqrt(2)) == 0 or abs(float(sp.tan(3 * pi / 8) - 1 - sqrt(2))) < 1e-14)
check("ex5 (1 + sqrt2/2)/(sqrt2/2) = sqrt 2 + 1", sp.simplify((1 + sqrt(2) / 2) / (sqrt(2) / 2) - sqrt(2) - 1) == 0)
check("ex5 argument de Z = 3pi/8", abs(cmath.phase(1j + cmath.exp(1j * math.pi / 4)) - 3 * math.pi / 8) < 1e-12)

# =====================================================================
# EXERCICE 6
# =====================================================================
uu, vv = sp.symbols("uu vv")
check("ex6 (u - v)^4 avec uv = 1", sp.expand(((uu - vv) ** 4).subs(vv, 1 / uu) - (uu ** 4 + uu ** -4 - 4 * (uu ** 2 + uu ** -2) + 6)) == 0)
check("ex6 (2i)^4 = 16", eq((2 * I) ** 4, 16))
check("ex6 sin^4 = (cos 4t - 4 cos 2t + 3)/8", trig0(sin(t) ** 4 - (cos(4 * t) - 4 * cos(2 * t) + 3) / 8))
check("ex6 (2cos4t - 8cos2t + 6)/16 = 3/8 - cos2t/2 + cos4t/8", trig0((2 * cos(4 * t) - 8 * cos(2 * t) + 6) / 16 - (Q(3, 8) - cos(2 * t) / 2 + cos(4 * t) / 8)))
F6 = 3 * t / 8 - sin(2 * t) / 4 + sin(4 * t) / 32
check("ex6 primitive F' = sin^4", trig0(sp.diff(F6, t) - sin(t) ** 4))
check("ex6 I = 3pi/16", sp.simplify(sp.integrate(sin(t) ** 4, (t, 0, pi / 2)) - 3 * pi / 16) == 0)
check("ex6 F(pi/2) - F(0) = 3pi/16", sp.simplify(F6.subs(t, pi / 2) - F6.subs(t, 0) - 3 * pi / 16) == 0)
check("ex6 aire = rectangle 3/8 * pi/2", sp.simplify(Q(3, 8) * pi / 2 - 3 * pi / 16) == 0)
check("ex6 2^2 (2i)^3 = -32i", eq(4 * (2 * I) ** 3, -32 * I))
check("ex6 2i/(-32i) = -1/16", eq(2 * I / (-32 * I), -Q(1, 16)))
check("ex6 -N/16 = (2 sin t + sin 3t - sin 5t)/16", trig0(-(sin(5 * t) - sin(3 * t) - 2 * sin(t)) / 16 - (2 * sin(t) + sin(3 * t) - sin(5 * t)) / 16))
num = sp.expand(((uu + vv) ** 2 * (uu - vv) ** 3).subs(vv, 1 / uu))
check("ex6 (u+v)^2(u-v)^3 = (u^5-v^5) - (u^3-v^3) - 2(u-v)",
      sp.expand(num - ((uu ** 5 - uu ** -5) - (uu ** 3 - uu ** -3) - 2 * (uu - 1 / uu))) == 0)
check("ex6 (u+v)^2(u-v)^2 = (u^2 - v^2)^2", sp.expand((uu + vv) ** 2 * (uu - vv) ** 2 - (uu ** 2 - vv ** 2) ** 2) == 0)
check("ex6 cos^2 sin^3 = (2 sin t + sin 3t - sin 5t)/16", trig0(cos(t) ** 2 * sin(t) ** 3 - (2 * sin(t) + sin(3 * t) - sin(5 * t)) / 16))
check("ex6 contrôle en pi/4 : sqrt 2/8", sp.simplify((cos(t) ** 2 * sin(t) ** 3).subs(t, pi / 4) - sqrt(2) / 8) == 0
      and sp.simplify(((2 * sin(t) + sin(3 * t) - sin(5 * t)) / 16).subs(t, pi / 4) - sqrt(2) / 8) == 0)
xx_ = sp.symbols("xx")
for n_ in range(0, 13):
    Tn = sum((-1) ** pp * comb(n_, 2 * pp) * xx_ ** (n_ - 2 * pp) * (1 - xx_ ** 2) ** pp for pp in range(n_ // 2 + 1))
    check(f"ex6 T_{n_} = polynôme de Tchebychev", sp.expand(Tn - sp.chebyshevt(n_, xx_)) == 0)
    cn = sum((-1) ** pp * comb(n_, 2 * pp) * cos(t) ** (n_ - 2 * pp) * sin(t) ** (2 * pp) for pp in range(n_ // 2 + 1))
    check(f"ex6 cos({n_}t) = somme des termes pairs", trig0(cn - cos(n_ * t)))
    if n_ >= 1:
        check(f"ex6 coefficient dominant de T_{n_} = 2^{n_ - 1}", sp.Poly(sp.expand(Tn), xx_).LC() == 2 ** (n_ - 1))
        check(f"ex6 somme des C(n, 2p) = 2^(n-1) (n={n_})", sum(comb(n_, 2 * pp) for pp in range(n_ // 2 + 1)) == 2 ** (n_ - 1))
        racs = [math.cos((2 * k + 1) * math.pi / (2 * n_)) for k in range(n_)]
        Tf = sp.lambdify(xx_, Tn)
        check(f"ex6 racines de T_{n_}", all(abs(Tf(r_)) < 1e-9 for r_ in racs))
        check(f"ex6 racines distinctes dans ]-1, 1[ (n={n_})", all(-1 < r_ < 1 for r_ in racs) and all(racs[k] > racs[k + 1] for k in range(n_ - 1)))
T5 = 16 * xx_ ** 5 - 20 * xx_ ** 3 + 5 * xx_
check("ex6 T_5 = 16x^5 - 20x^3 + 5x", sp.expand(xx_ ** 5 - 10 * xx_ ** 3 * (1 - xx_ ** 2) + 5 * xx_ * (1 - xx_ ** 2) ** 2 - T5) == 0)
check("ex6 T_5(1/2) = 1/2 = cos(5pi/3)", T5.subs(xx_, Q(1, 2)) == Q(1, 2) and sp.simplify(cos(5 * pi / 3) - Q(1, 2)) == 0)
check("ex6 16/32 - 20/8 + 5/2 = 1/2", Q(16, 32) - Q(20, 8) + Q(5, 2) == Q(1, 2))
check("ex6 i^(2p) = (-1)^p, i^(2p+1) = (-1)^p i", all(eq(I ** (2 * pp), (-1) ** pp) and eq(I ** (2 * pp + 1), (-1) ** pp * I) for pp in range(8)))

# =====================================================================
# EXERCICE 7
# =====================================================================
for n_ in range(1, 15):
    for tt in (0.4, 1.3, 2.2, -0.9, 3.0, 4.7, 6.0):
        sc = sum(comb(n_, k) * cmath.exp(1j * k * tt) for k in range(n_ + 1))
        check(f"ex7 (1 + e^{{it}})^n = binôme (n={n_})", ceq(sc, (1 + cmath.exp(1j * tt)) ** n_, 1e-7))
        val = 2 ** n_ * math.cos(tt / 2) ** n_
        check(f"ex7 C_n (n={n_})", abs(sc.real - val * math.cos(n_ * tt / 2)) < 1e-7)
        check(f"ex7 S_n (n={n_})", abs(sc.imag - val * math.sin(n_ * tt / 2)) < 1e-7)
for n_ in range(1, 41):
    alt = sum((-1) ** pp * comb(n_, 2 * pp) for pp in range(n_ // 2 + 1))
    check(f"ex7 somme alternée = sqrt2^n cos(n pi/4) (n={n_})", sp.simplify(sqrt(2) ** n_ * cos(n_ * pi / 4) - alt) == 0)
    check(f"ex7 somme C(n,k)cos(k pi/2) = somme alternée (n={n_})", sum(comb(n_, k) * round(math.cos(k * math.pi / 2)) for k in range(n_ + 1)) == alt)
    check(f"ex7 = Re (1 + i)^n (n={n_})", sp.re(sp.expand((1 + I) ** n_)) == alt)
check("ex7 n = 4 : -4", 1 - comb(4, 2) + comb(4, 4) == -4 and sp.simplify(sqrt(2) ** 4 * cos(pi)) == -4)
check("ex7 2^n (sqrt2/2)^n = sqrt2^n", all(sp.simplify(2 ** n_ * (sqrt(2) / 2) ** n_ - sqrt(2) ** n_) == 0 for n_ in range(1, 10)))
for n_ in range(0, 15):
    for tt in (0.3, 1.0, 2.5, -1.2, 4.0):
        Un = sum(math.cos(k * tt) ** 2 for k in range(n_ + 1))
        check(f"ex7 U_n (n={n_})", abs(Un - ((n_ + 1) / 2 + math.sin((n_ + 1) * tt) * math.cos(n_ * tt) / (2 * math.sin(tt)))) < 1e-9)
for n_ in range(1, 25):
    sx = sum(cos(k * pi / (n_ + 1)) ** 2 for k in range(n_ + 1))
    check(f"ex7 somme des cos^2(k pi/(n+1)) = (n+1)/2 (n={n_})", abs(float(sx) - (n_ + 1) / 2) < 1e-12)
check("ex7 contrôle n = 2 : 3/2", sp.simplify(1 + cos(pi / 3) ** 2 + cos(2 * pi / 3) ** 2 - Q(3, 2)) == 0)
check("ex7 (1 + e^{i pi/3})^4 = 9 e^{2i pi/3}", eq((1 + exp(I * pi / 3)) ** 4, 9 * exp(2 * I * pi / 3)))
check("ex7 2cos(pi/6) = sqrt 3", sp.simplify(2 * cos(pi / 6) - sqrt(3)) == 0)

# =====================================================================
# EXERCICE 8
# =====================================================================
check("ex8 cas d'égalité des points", set(sp.solve(z ** 2 - 1, z)) == {1, -1} and set(sp.solve(z ** 2 - z, z)) == {0, 1})
check("ex8 (z^2 - 1)/(z - 1) = z + 1", sp.simplify((z ** 2 - 1) / (z - 1) - (z + 1)) == 0)
check("ex8 (z^2 - z)/(1 - z) = -z", sp.simplify((z ** 2 - z) / (1 - z) + z) == 0)
check("ex8 (z - z^2)/(1 - z^2) = z/(1 + z)", sp.simplify((z - z ** 2) / (1 - z ** 2) - z / (1 + z)) == 0)
zc = x + I * y
check("ex8 Re(z/(1+z)) = 0 <=> x + x^2 + y^2 = 0",
      sp.simplify(sp.numer(sp.together(sp.re(sp.expand_complex(zc / (1 + zc))))) - (x + x ** 2 + y ** 2)) == 0
      or sp.simplify(sp.re(sp.expand_complex(zc / (1 + zc))) * ((1 + x) ** 2 + y ** 2) - (x + x ** 2 + y ** 2)) == 0)
check("ex8 x + x^2 + y^2 = (x + 1/2)^2 + y^2 - 1/4", sp.expand((x + Q(1, 2)) ** 2 + y ** 2 - Q(1, 4) - (x + x ** 2 + y ** 2)) == 0)


def angle_droit(P, A1, A2):
    return abs(((A1 - P) * (A2 - P).conjugate()).real) < 1e-9


for _ in range(300):
    # rectangle en A : x = -1
    zz = complex(-1, random.uniform(-3, 3))
    if abs(zz + 1) > 1e-3:
        check("ex8 x = -1 : rectangle en A", angle_droit(1, zz, zz ** 2))
    zz = complex(0, random.uniform(-3, 3))
    if abs(zz) > 1e-3:
        check("ex8 axe imaginaire : rectangle en M", angle_droit(zz, 1, zz ** 2))
    tt = random.uniform(0.01, 2 * math.pi - 0.01)
    zz = -0.5 + 0.5 * cmath.exp(1j * tt)
    if abs(zz) > 1e-3 and abs(zz + 1) > 1e-3:
        check("ex8 cercle Gamma : rectangle en N", angle_droit(zz ** 2, 1, zz))
    zz = alea()
    if abs(zz.imag) > 1e-2:
        check("ex8 z non réel : non alignés", abs(((zz ** 2 - 1) / (zz - 1)).imag) > 1e-9)
    zz = random.uniform(-4, 4)
    if min(abs(zz - 1), abs(zz), abs(zz + 1)) > 1e-3:
        check("ex8 z réel : alignés", abs(((zz ** 2 - 1) / (zz - 1)).imag) < 1e-12)
    zz = alea()
    if abs(zz.real + 1) > 1e-2 and abs(zz.real) > 1e-2 and abs(abs(zz + 0.5) - 0.5) > 1e-2:
        check("ex8 hors des trois ensembles : pas d'angle droit",
              not angle_droit(1, zz, zz ** 2) and not angle_droit(zz, 1, zz ** 2) and not angle_droit(zz ** 2, 1, zz))
for zz in (J, J ** 2):
    A_, M_, N_ = 1, zz, zz ** 2
    check("ex8 z = j, j^2 : triangle équilatéral",
          abs(abs(M_ - A_) - abs(N_ - A_)) < 1e-12 and abs(abs(N_ - M_) - abs(M_ - A_)) < 1e-12)
check("ex8 z + 1 = e^{±i pi/3} donne j et j^2",
      eq(exp(I * pi / 3) - 1, j) and eq(exp(-I * pi / 3) - 1, j ** 2))
check("ex8 j^4 = j", eq(j ** 4, j))

# =====================================================================
# EXERCICE 9
# =====================================================================
Z9 = -8 + 8 * I * sqrt(3)
check("ex9 |Z| = 16 et Z = 16 e^{2i pi/3}", sp.Abs(Z9) == 16 and forme_trigo(Z9, 16, 2 * pi / 3))
check("ex9 sqrt(64 + 192) = 16", sqrt(64 + 192) == 16)
attendus = [sqrt(3) + I, -1 + I * sqrt(3), -sqrt(3) - I, 1 - I * sqrt(3)]
for k_ in range(4):
    zk = 2 * exp(I * (pi / 6 + k_ * pi / 2))
    check(f"ex9 z_{k_} forme algébrique", eq(zk, attendus[k_]))
    check(f"ex9 z_{k_}^4 = Z", eq(attendus[k_] ** 4, Z9))
check("ex9 arguments 2pi/3, 7pi/6, 5pi/3", eq(2 * exp(I * (pi / 6 + pi / 2)), 2 * exp(2 * I * pi / 3))
      and eq(2 * exp(I * (pi / 6 + pi)), 2 * exp(7 * I * pi / 6)) and eq(2 * exp(I * (pi / 6 + 3 * pi / 2)), 2 * exp(5 * I * pi / 3)))
check("ex9 (sqrt3 + i)^2 = 2 + 2i sqrt3, (2 + 2i sqrt 3)^2 = -8 + 8i sqrt 3",
      eq((sqrt(3) + I) ** 2, 2 + 2 * I * sqrt(3)) and eq((2 + 2 * I * sqrt(3)) ** 2, Z9))
check("ex9 i (sqrt 3 + i) = -1 + i sqrt 3", eq(I * (sqrt(3) + I), -1 + I * sqrt(3)))
for n_ in range(2, 13):
    om = cmath.exp(2j * math.pi / n_)
    for p_ in range(-30, 31):
        s_ = sum(om ** (k * p_) for k in range(n_))
        check(f"ex9 somme des omega^(kp) (n={n_}, p={p_})", ceq(s_, n_ if p_ % n_ == 0 else 0, 1e-8))
for k_ in range(-12, 13):
    check(f"ex9 1 + j^k + j^2k (k={k_})", ceq(1 + J ** k_ + J ** (2 * k_), 3 if k_ % 3 == 0 else 0, 1e-9))
check("ex9 1 + j = e^{i pi/3} = 2cos(pi/3) e^{i pi/3}", eq(1 + j, exp(I * pi / 3)) and sp.simplify(2 * cos(pi / 3) - 1) == 0)
check("ex9 1 + j^2 = e^{-i pi/3}", eq(1 + j ** 2, exp(-I * pi / 3)))
for m_ in range(1, 41):
    s3 = sum(comb(m_, k) for k in range(0, m_ + 1, 3))
    check(f"ex9 multisection m={m_}", sp.simplify((2 ** m_ + 2 * cos(m_ * pi / 3)) / 3 - s3) == 0)
    check(f"ex9 2^m + (1+j)^m + (1+j^2)^m = 3 somme (m={m_})",
          ceq(2 ** m_ + (1 + J) ** m_ + (1 + J ** 2) ** m_, 3 * s3, 1e-6 * 2 ** m_))
check("ex9 contrôle m = 4 : 5", comb(4, 0) + comb(4, 3) == 5 and sp.simplify((16 + 2 * cos(4 * pi / 3)) / 3) == 5)
check("ex9 w^2 + w + 1 = 0 : j et j^2", set(sp.solve(w ** 2 + w + 1, w)) == {-Q(1, 2) + sqrt(3) * I / 2, -Q(1, 2) - sqrt(3) * I / 2})
check("ex9 (z^3 - 1)(z^6 + z^3 + 1) = z^9 - 1", sp.expand((z ** 3 - 1) * (z ** 6 + z ** 3 + 1) - (z ** 9 - 1)) == 0)
sols9 = [cmath.exp(2j * math.pi * k / 9) for k in (1, 2, 4, 5, 7, 8)]
check("ex9 six solutions de z^6 + z^3 + 1 = 0", all(abs(s_ ** 6 + s_ ** 3 + 1) < 1e-10 for s_ in sols9))
check("ex9 les k multiples de 3 ne sont pas solutions", all(abs(cmath.exp(2j * math.pi * k / 9) ** 6 + cmath.exp(2j * math.pi * k / 9) ** 3 + 1) > 1 for k in (0, 3, 6)))
args1 = sorted((2 * math.pi / 9 + 2 * k * math.pi / 3) for k in range(3))
args2 = sorted((4 * math.pi / 9 + 2 * k * math.pi / 3) for k in range(3))
check("ex9 arguments 2pi/9, 8pi/9, 14pi/9", all(abs(a_ - b_ * math.pi / 9) < 1e-12 for a_, b_ in zip(args1, (2, 8, 14))))
check("ex9 arguments 4pi/9, 10pi/9, 16pi/9", all(abs(a_ - b_ * math.pi / 9) < 1e-12 for a_, b_ in zip(args2, (4, 10, 16))))
check("ex9 z^3 = j et z^3 = j^2 donnent les 6 solutions",
      all(ceq(cmath.exp(1j * a_) ** 3, J, 1e-9) for a_ in args1) and all(ceq(cmath.exp(1j * a_) ** 3, J ** 2, 1e-9) for a_ in args2))
check("ex9 sp.solve z^6 + z^3 + 1 a 6 racines simples", sp.degree(z ** 6 + z ** 3 + 1, z) == 6
      and sp.gcd(z ** 6 + z ** 3 + 1, sp.diff(z ** 6 + z ** 3 + 1, z)) == 1)

# =====================================================================
# EXERCICE 10
# =====================================================================
for _ in range(300):
    xx, yy = random.uniform(-3, 3), random.uniform(-10, 10)
    ez = cmath.exp(complex(xx, yy))
    check("ex10 e^z réel <=> y multiple de pi", (abs(ez.imag) < 1e-12 * abs(ez)) == (abs(math.sin(yy)) < 1e-12))
    check("ex10 |e^z| = 1 <=> x = 0", (abs(abs(ez) - 1) < 1e-12) == (abs(xx) < 1e-12))
for kk in range(-5, 6):
    yy = kk * math.pi
    ez = cmath.exp(complex(0.3, yy))
    check("ex10 y = k pi : e^z réel, > 0 ssi k pair", abs(ez.imag) < 1e-9 and ((ez.real > 0) == (kk % 2 == 0)))
for kk in range(-6, 7):
    zk = complex(math.log(2), math.pi / 6 + 2 * kk * math.pi / 3)
    check(f"ex10 e^(3z) = 8i (k={kk})", ceq(cmath.exp(3 * zk), 8j, 1e-8))
    check(f"ex10 e^z racine cubique de 8i (k={kk})", ceq(cmath.exp(zk) ** 3, 8j, 1e-8))
check("ex10 ln 8 = 3 ln 2", sp.simplify(sp.log(8) - 3 * sp.log(2)) == 0)
check("ex10 8i = 8 e^{i pi/2}", forme_trigo(8 * I, 8, pi / 2))
check("ex10 w^2 - 2w + 2 : 1 ± i", set(sp.solve(w ** 2 - 2 * w + 2, w)) == {1 + I, 1 - I})
check("ex10 1 ± i = sqrt2 e^{±i pi/4}", forme_trigo(1 + I, sqrt(2), pi / 4) and forme_trigo(1 - I, sqrt(2), -pi / 4))
for kk in range(-4, 5):
    for sg in (1, -1):
        zk = complex(math.log(2) / 2, sg * math.pi / 4 + 2 * kk * math.pi)
        check("ex10 solution de e^(2z) - 2e^z + 2 = 0", abs(cmath.exp(2 * zk) - 2 * cmath.exp(zk) + 2) < 1e-9)
check("ex10 ln sqrt2 = ln2/2", sp.simplify(sp.log(sqrt(2)) - sp.log(2) / 2) == 0)
for aa in (-math.log(2), 0, math.log(2), 1.3):
    for yy in [random.uniform(-20, 20) for _ in range(20)]:
        check("ex10 image de D_a : cercle de rayon e^a", abs(abs(cmath.exp(complex(aa, yy))) - math.exp(aa)) < 1e-12)
for bb in (-math.pi / 2, 0, math.pi / 4, math.pi / 2, math.pi, 2.0):
    for xx in [random.uniform(-5, 5) for _ in range(20)]:
        e_ = cmath.exp(complex(xx, bb))
        check("ex10 image de H_b : demi-droite d'angle b", abs((e_ / cmath.exp(1j * bb)).imag) < 1e-12 and (e_ / cmath.exp(1j * bb)).real > 0)
for _ in range(300):
    w_ = alea()
    z0 = complex(math.log(abs(w_)), cmath.phase(w_))
    check("ex10 antécédent dans la bande", -math.pi < z0.imag <= math.pi and ceq(cmath.exp(z0), w_, 1e-9))
    kk = random.choice([k for k in range(-4, 5) if k != 0])
    z1_ = z0 + 2j * kk * math.pi
    check("ex10 unicité : les autres antécédents sortent de la bande", not (-math.pi < z1_.imag <= math.pi))

# =====================================================================
# EXERCICE 11
# =====================================================================
f1 = lambda v: 3 * v - 2 - 2 * I
f2 = lambda v: -I * v + 1 + I
f3 = lambda v: (1 + I * sqrt(3)) * v - sqrt(3)
check("ex11 f1 : centre 1 + i", eq(f1(1 + I), 1 + I) and eq((-2 - 2 * I) / (1 - 3), 1 + I))
check("ex11 f1 : homothétie de rapport 3", sp.expand(f1(z) - (1 + I) - 3 * (z - (1 + I))) == 0)
check("ex11 f2 : -i = e^{-i pi/2}, centre 1", eq(exp(-I * pi / 2), -I) and eq(f2(1), 1) and eq((1 + I) / (1 + I), 1))
check("ex11 f2 : rotation", sp.expand(f2(z) - 1 - (-I) * (z - 1)) == 0)
check("ex11 f3 : 1 + i sqrt 3 = 2 e^{i pi/3}", forme_trigo(1 + I * sqrt(3), 2, pi / 3))
check("ex11 f3 : centre -i", eq(f3(-I), -I) and eq(-sqrt(3) / (1 - (1 + I * sqrt(3))), -I) and eq(1 / I, -I))
g11 = sp.expand(f2(f1(z)))
check("ex11 g(z) = -3iz - 1 + 3i", sp.expand(g11 - (-3 * I * z - 1 + 3 * I)) == 0)
check("ex11 -3i = 3 e^{-i pi/2}", forme_trigo(-3 * I, 3, -pi / 2))
om11 = (-1 + 3 * I) / (1 + 3 * I)
check("ex11 centre de g : 4/5 + 3i/5", eq(om11, Q(4, 5) + Q(3, 5) * I) and eq(g11.subs(z, Q(4, 5) + Q(3, 5) * I), Q(4, 5) + Q(3, 5) * I))
check("ex11 (-1+3i)(1-3i) = 8 + 6i", eq((-1 + 3 * I) * (1 - 3 * I), 8 + 6 * I))
check("ex11 -2i + 2i^2 ... ", eq(-I * (3 * z - 2 - 2 * I) + 1 + I - (-3 * I * z + 2 * I + 2 * I ** 2 + 1 + I), 0))
check("ex11 e^{i pi/3} = -j^2", eq(exp(I * pi / 3), -j ** 2) and eq(exp(I * pi) * exp(4 * I * pi / 3), exp(I * pi / 3)))
check("ex11 1 + j^2 = -j", eq(1 + j ** 2, -j))
A, B, C = sp.symbols("A B C")
crit = sp.expand(C - A + j ** 2 * (B - A))
check("ex11 c - a + j^2(b - a) = c + j^2 b + j a", sp.simplify(sp.expand_complex(crit - (C + j ** 2 * B + j * A))) == 0)
check("ex11 j^2 (c + j^2 b + j a) = a + j b + j^2 c", sp.simplify(sp.expand_complex(sp.expand(j ** 2 * (C + j ** 2 * B + j * A)) - (A + j * B + j ** 2 * C))) == 0)
for _ in range(200):
    A_, B_ = alea(), alea()
    Ce = A_ + cmath.exp(1j * math.pi / 3) * (B_ - A_)
    check("ex11 équilatéral direct => a + jb + j^2 c = 0", ceq(A_ + J * B_ + J ** 2 * Ce, 0, 1e-9))
    Ci = A_ + cmath.exp(-1j * math.pi / 3) * (B_ - A_)
    check("ex11 équilatéral indirect => a + jb + j^2 c != 0", abs(A_ + J * B_ + J ** 2 * Ci) > 1e-6)
    C_ = alea()
    if abs((C_ - A_) / (B_ - A_) - cmath.exp(1j * math.pi / 3)) > 1e-3:
        check("ex11 non équilatéral direct => a + jb + j^2 c != 0", abs(A_ + J * B_ + J ** 2 * C_) > 1e-9)
check("ex11 a' = -j^2 b - j c", sp.simplify(sp.expand_complex(-(B + j ** 2 * C) / j - (-j ** 2 * B - j * C))) == 0)
for _ in range(300):
    a_, b_, c_ = alea(), alea(), alea()
    if ((c_ - a_) / (b_ - a_)).imag <= 1e-3:
        continue  # triangle direct seulement
    ap, bp, cp = -J ** 2 * b_ - J * c_, -J ** 2 * c_ - J * a_, -J ** 2 * a_ - J * b_
    check("ex11 BA'C équilatéral direct", ceq(b_ + J * ap + J ** 2 * c_, 0, 1e-9)
          and abs(abs(ap - b_) - abs(c_ - b_)) < 1e-9 and abs(abs(ap - c_) - abs(c_ - b_)) < 1e-9)
    s_ap = ((ap - b_) / (c_ - b_)).imag
    s_a = ((a_ - b_) / (c_ - b_)).imag
    check("ex11 A' de l'autre côté de (BC) que A (extérieur)", s_ap * s_a < 0)
    p_, q_, r_ = (b_ + c_ + ap) / 3, (c_ + a_ + bp) / 3, (a_ + b_ + cp) / 3
    check("ex11 p = ((1 - j^2) b + (1 - j) c)/3", ceq(p_, ((1 - J ** 2) * b_ + (1 - J) * c_) / 3, 1e-9))
    check("ex11 p + jq + j^2 r = 0", ceq(p_ + J * q_ + J ** 2 * r_, 0, 1e-9))
    check("ex11 PQR équilatéral", abs(abs(p_ - q_) - abs(q_ - r_)) < 1e-9 and abs(abs(q_ - r_) - abs(r_ - p_)) < 1e-9)
    check("ex11 P, Q, R distincts", min(abs(p_ - q_), abs(q_ - r_), abs(r_ - p_)) > 1e-9)
    check("ex11 même centre de gravité", ceq(p_ + q_ + r_, a_ + b_ + c_, 1e-9))
    check("ex11 3(p - r) = (1 - j^2)(b - a) + (1 - j)(c - b)", ceq(3 * (p_ - r_), (1 - J ** 2) * (b_ - a_) + (1 - J) * (c_ - b_), 1e-9))
check("ex11 coefficient de a : j(1-j) + j^2(1-j^2) = 0", eq(j * (1 - j) + j ** 2 * (1 - j ** 2), 0))
check("ex11 coefficient de b : (1-j^2) + j^2(1-j) = 0", eq((1 - j ** 2) + j ** 2 * (1 - j), 0))
check("ex11 coefficient de c : (1-j) + j(1-j^2) = 0", eq((1 - j) + j * (1 - j ** 2), 0))
check("ex11 1 - j^2 = (1-j)(1+j) et -(1+j) = j^2", eq(1 - j ** 2, (1 - j) * (1 + j)) and eq(-(1 + j), j ** 2))
check("ex11 -j = e^{-i pi/3}", eq(-j, exp(-I * pi / 3)))
check("ex11 (1 - j^2) + (1 - j) = 3", eq((1 - j ** 2) + (1 - j), 3))
check("ex11 p = q => r = p (via 1 + j = -j^2)", eq(1 + j, -j ** 2))
for _ in range(100):
    a_, b_ = alea(), alea()
    c_ = b_ + J ** 2 * (b_ - a_)
    check("ex11 c - b = j^2(b - a) => (AB, AC) = -pi/3", abs(cmath.phase((c_ - a_) / (b_ - a_)) + math.pi / 3) < 1e-9)

# =====================================================================
# EXERCICE 12
# =====================================================================
om7 = exp(2 * I * pi / 7)
S12 = om7 + om7 ** 2 + om7 ** 4
T12 = om7 ** 3 + om7 ** 5 + om7 ** 6
check("ex12 omega^7 = 1", eq(om7 ** 7, 1))
check("ex12 somme des omega^k = 0", abs(complex(sp.N(sum(om7 ** k for k in range(7)), 40))) < 1e-30)
check("ex12 S + T = -1", abs(complex(sp.N(S12 + T12 + 1, 40))) < 1e-30)
termes = [1 + 3, 1 + 5, 1 + 6, 2 + 3, 2 + 5, 2 + 6, 4 + 3, 4 + 5, 4 + 6]
check("ex12 exposants du produit : 4,6,7,5,7,8,7,9,10", termes == [4, 6, 7, 5, 7, 8, 7, 9, 10])
check("ex12 réduction modulo 7 : trois 1 et chaque omega^k une fois", sorted(e % 7 for e in termes) == [0, 0, 0, 1, 2, 3, 4, 5, 6])
check("ex12 ST = 2", abs(complex(sp.N(S12 * T12 - 2, 40))) < 1e-30)
check("ex12 T = conj S", abs(complex(sp.N(T12 - sp.conjugate(S12), 40))) < 1e-30)
check("ex12 conj(omega^k) = omega^(7-k)", all(abs(complex(sp.N(sp.conjugate(om7 ** k) - om7 ** (7 - k), 30))) < 1e-25 for k in range(7)))
check("ex12 sin(8pi/7) = -sin(pi/7)", sp.simplify(sin(8 * pi / 7) + sin(pi / 7)) == 0)
check("ex12 Im S > 0", float(sp.N(sp.im(sp.expand_complex(S12)))) > 0)
check("ex12 sin(2pi/7) > sin(pi/7), sin(4pi/7) > 0", float(sin(2 * pi / 7) - sin(pi / 7)) > 0 and float(sin(4 * pi / 7)) > 0)
check("ex12 X^2 + X + 2 : solutions (-1 ± i sqrt 7)/2", set(sp.solve(z ** 2 + z + 2, z)) == {-Q(1, 2) + sqrt(7) * I / 2, -Q(1, 2) - sqrt(7) * I / 2})
check("ex12 S = (-1 + i sqrt 7)/2", abs(complex(sp.N(S12 - (-1 + I * sqrt(7)) / 2, 40))) < 1e-30)
check("ex12 somme des sinus = sqrt 7/2", abs(float(sp.N(sin(2 * pi / 7) + sin(4 * pi / 7) + sin(8 * pi / 7) - sqrt(7) / 2, 40))) < 1e-30)
check("ex12 somme des cosinus = -1/2", abs(float(sp.N(cos(2 * pi / 7) + cos(4 * pi / 7) + cos(6 * pi / 7) + Q(1, 2), 40))) < 1e-30)
check("ex12 cos(8pi/7) = cos(6pi/7)", sp.simplify(cos(8 * pi / 7) - cos(6 * pi / 7)) == 0)
U, V_, W_ = sp.symbols("U V_ W_")
check("ex12 u^2 = omega^2 + 2 + omega^{-2}", sp.expand((U + 1 / U) ** 2 - (U ** 2 + 2 + U ** -2)) == 0)
check("ex12 u^3 = omega^3 + 3 omega + 3 omega^{-1} + omega^{-3}", sp.expand((U + 1 / U) ** 3 - (U ** 3 + 3 * U + 3 / U + U ** -3)) == 0)
expr12 = sp.expand((U + 1 / U) ** 3 + (U + 1 / U) ** 2 - 2 * (U + 1 / U) - 1)
check("ex12 u^3 + u^2 - 2u - 1 = somme des omega^k pour k = -3..3",
      sp.expand(expr12 - sum(U ** k for k in range(-3, 4))) == 0)
uval = complex(sp.N(om7 + om7 ** 6, 30))
check("ex12 u = 2 cos(2pi/7)", abs(uval - 2 * math.cos(2 * math.pi / 7)) < 1e-14)
check("ex12 u^3 + u^2 - 2u - 1 = 0", abs(uval ** 3 + uval ** 2 - 2 * uval - 1) < 1e-12)
vval = complex(sp.N(om7 ** 2 + om7 ** 5, 30))
wval = complex(sp.N(om7 ** 3 + om7 ** 4, 30))
check("ex12 u + v + w = -1", abs(uval + vval + wval + 1) < 1e-14)
check("ex12 u^2 = v + 2", abs(uval ** 2 - vval - 2) < 1e-13)
check("ex12 u^3 = w + 3u", abs(uval ** 3 - wval - 3 * uval) < 1e-13)
check("ex12 omega^{-2} = omega^5, omega^{-3} = omega^4", eq(om7 ** -2, om7 ** 5) and eq(om7 ** -3, om7 ** 4))
check("ex12 (w + 3u) + (v + 2) - 2u - 1 = u + v + w + 1", sp.expand((W_ + 3 * U) + (V_ + 2) - 2 * U - 1 - (U + V_ + W_ + 1)) == 0)
check("ex12 polynôme minimal de cos(2pi/7)", sp.expand(sp.minimal_polynomial(cos(2 * pi / 7), xx_) - (8 * xx_ ** 3 + 4 * xx_ ** 2 - 4 * xx_ - 1)) == 0)
for kk in (2, 3):
    cval = math.cos(2 * kk * math.pi / 7)
    check(f"ex12 cos({2 * kk}pi/7) racine aussi", abs(8 * cval ** 3 + 4 * cval ** 2 - 4 * cval - 1) < 1e-12)
check("ex12 |S| = sqrt 2", abs(abs(complex(sp.N(S12, 30))) - math.sqrt(2)) < 1e-14)

# =====================================================================
# FIGURES : valeurs recalculées
# =====================================================================
ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig460", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
check("figures : 53 figures définies", len(fig.FIGURES) == 53)
corr = __import__("json").loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
fichiers = {v["fichier"] for g in corr.values() for d in g.values() for v in d.values()}
check("figures : chaque figure définie est utilisée", {n + ".png" for n in fig.FIGURES} == fichiers)
check("figures : chaque PNG existe", all((ICI / "figures" / "images" / f).exists() for f in fichiers))
# c_somme_vecteurs : sommets sur un cercle de centre 1/(1 - e^{it})
cc = 1 / (1 - cmath.exp(1j * fig.T10))
pts = [sum(cmath.exp(1j * k * fig.T10) for k in range(m)) for m in range(fig.N10 + 2)]
check("figure c_somme_vecteurs : sommets cocycliques", all(abs(abs(pp - cc) - abs(cc)) < 1e-12 for pp in pts))
check("figure c_somme_vecteurs : S = formule du cours", ceq(pts[-1], math.sin(6 * fig.T10 / 2) / math.sin(fig.T10 / 2) * cmath.exp(1j * 5 * fig.T10 / 2), 1e-12))
# c_angle_moitie : diagonale d'argument t/2
check("figure c_angle_moitie : argument t/2", abs(cmath.phase(1 + cmath.exp(1j * fig.T9)) - fig.T9 / 2) < 1e-12)
# c_similitude : images du triangle
fsim = lambda v: 2j * v + 1 - 2j
check("figure c_similitude : M(2) -> 1 + 2i", ceq(fsim(2), 1 + 2j))
check("figure c_racines_cubiques : cubes = 8 e^{3i pi/4}",
      all(ceq((2 * cmath.exp(1j * (math.pi / 4 + 2 * k * math.pi / 3))) ** 3, 8 * cmath.exp(3j * math.pi / 4), 1e-9) for k in range(3)))
check("figure c_exp_solutions : abscisse ln 2", abs(fig.L2 - math.log(2)) < 1e-15)
check("figure c_acos_bsin : max en 3pi/4 = sqrt 2", abs(math.sin(2.3562) - math.cos(2.3562) - math.sqrt(2)) < 1e-4)
check("figure c_rectangle : angle droit", abs(((1 + 1j - 2) * (4 + 2j - 2).conjugate()).real) < 1e-12)
check("figure e1 : points A, B, C", fig._E1 == {"A": 1 + 1j, "B": -2 + 2j, "C": -1 - 2j})
check("figure e2 : z4 = 3 e^{7i pi/6} = -3 e^{i pi/6}", ceq(3 * cmath.exp(7j * math.pi / 6), -3 * cmath.exp(1j * math.pi / 6), 1e-12))
check("figure e2_courbe : extremums", abs(2 * math.sqrt(3) * math.cos(-0.5236 + math.pi / 6) - 3.4641) < 1e-3
      and abs(2 * math.sqrt(3) * math.cos(2.618 + math.pi / 6) + 3.4641) < 1e-3)
check("figure e3_majoration : cercle de centre 1 et de rayon 4 entre 3 et 5", abs(abs(1 + 4) - 5) < 1e-12 and abs(abs(1 - 4) - 3) < 1e-12)
check("figure e5_losange : argument 3pi/8 = 67,5°", abs(math.degrees(3 * math.pi / 8) - 67.5) < 1e-12)
check("figure e6_tchebychev : racines", all(abs(16 * r_ ** 5 - 20 * r_ ** 3 + 5 * r_) < 1e-12 for r_ in fig._T5_RAC))
pts7 = [0j]
for k in range(5):
    pts7.append(pts7[-1] + comb(4, k) * cmath.exp(1j * k * math.pi / 3))
check("figure e7_ligne : extrémité 9 e^{2i pi/3}", ceq(pts7[-1], 9 * cmath.exp(2j * math.pi / 3), 1e-12))
check("figure e8_config : z^2 = -0,17 + 1,44i", ceq(fig.Z8 ** 2, -0.17 + 1.44j, 1e-12))
check("figure a9_carre : sommets", all(ceq((2 * cmath.exp(1j * (math.pi / 6 + k * math.pi / 2))) ** 4, -8 + 8j * math.sqrt(3), 1e-9) for k in range(4)))
check("figure a10 : rayons 1/2, 1, 2", [round(math.exp(v), 12) for v in fig._A10] == [0.5, 1.0, 2.0])
a_, b_, c_, ap, bp, cp, p_, q_, r_ = fig._napoleon_pts()
check("figure t11 : ABC direct", ((c_ - a_) / (b_ - a_)).imag > 0)
check("figure t11 : PQR équilatéral et même centre", abs(abs(p_ - q_) - abs(q_ - r_)) < 1e-9 and abs(abs(q_ - r_) - abs(r_ - p_)) < 1e-9
      and ceq(p_ + q_ + r_, a_ + b_ + c_, 1e-9))
check("figure t11 : triangles extérieurs", all(((x_ - y1) / (z1_ - y1)).imag * ((w_ - y1) / (z1_ - y1)).imag < 0
                                              for x_, y1, z1_, w_ in ((ap, b_, c_, a_), (bp, c_, a_, b_), (cp, a_, b_, c_))))
o1 = 3 * 0 - 2 - 2j
o2 = -1j * o1 + 1 + 1j
check("figure t11_composee : f1(O) = -2 - 2i, g(O) = -1 + 3i", ceq(o1, -2 - 2j) and ceq(o2, -1 + 3j) and ceq(-3j * 0 - 1 + 3j, o2))
check("figure t12 : S = -1/2 + i sqrt7/2", ceq(sum(cmath.exp(2j * math.pi * k / 7) for k in (1, 2, 4)), complex(-0.5, math.sqrt(7) / 2), 1e-12))

# =====================================================================
print(f"{len(OK)} contrôles, {len(KO)} échec(s)")
sys.exit(1 if KO else 0)
