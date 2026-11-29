# -*- coding: utf-8 -*-
"""Vérification exacte (sympy) des résultats de la notion 563 « module, argument, forme exponentielle ».

    python verif_module_argument.py      → « TOUT EST JUSTE » ou la liste des écarts
Exercices repris de la notion 102 (956, 957, 960, 961) et exercices nouveaux (titres cités ci-dessous).
"""
import math

import sympy as sp

ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


I, pi = sp.I, sp.pi
E = lambda t: sp.exp(I * t)  # noqa: E731
x, th = sp.symbols("x theta", real=True)


def eq(a, b):
    return sp.simplify(sp.expand_complex(a - b)) == 0


def mod_arg(z, r, t):
    return eq(sp.Abs(z), r) and eq(sp.arg(z), t)


# ---------------------------------------- Module : propriétés (nouveau)
z1, z2 = 3 + 4 * I, 1 - I
ok(sp.Abs(z1) == 5 and sp.Abs(z2) == sp.sqrt(2), "D1 Q1 modules")
ok(eq(sp.Abs(z1 * z2), 5 * sp.sqrt(2)) and eq(sp.Abs(z1 / z2), 5 * sp.sqrt(2) / 2) and sp.expand(z1 * z2) == 7 + I, "D1 Q2")
ok(sp.Abs(z2 ** 8) == 16 and sp.expand(z1 * sp.conjugate(z1)) == 25, "D1 Q3")
u = z1 / 5
ok(sp.Abs(u) == 1 and eq(1 / u, sp.Rational(3, 5) - sp.Rational(4, 5) * I), "D1 Q4")
ok(z1 + z2 == 4 + 3 * I and sp.Abs(z1 + z2) == 5 and abs(float(5 + sp.sqrt(2)) - 6.41) < 0.005, "D1 Q5")

# ---------------------------------------- 956
for z, r, t, nom in ((1 + I, sp.sqrt(2), pi / 4, "z1"), (sp.sqrt(3) + I, 2, pi / 6, "z2"),
                     (-2 + 2 * I, 2 * sp.sqrt(2), 3 * pi / 4, "z3"), (-sp.sqrt(3) + I, 2, 5 * pi / 6, "z4")):
    ok(mod_arg(z, r, t), f"956 {nom}")
ok(eq(-sp.conjugate(sp.sqrt(3) + I), -sp.sqrt(3) + I), "956 EF Q5 : z4 = -conj(z2)")

# ---------------------------------------- 957
a957, b957 = 1 + I, sp.sqrt(3) + I
ok(sp.expand(a957 ** 4) == -4 and sp.expand(a957 ** 8) == 16 and sp.expand(b957 ** 6) == -64, "957 Q2-Q4")
ok(eq(sp.expand((a957 * b957) ** 3), -16 - 16 * I) and eq(sp.Abs(a957 * b957), 2 * sp.sqrt(2)), "957 Q5")
ok(eq((2 * sp.sqrt(2)) ** 3, 16 * sp.sqrt(2)) and eq(sp.arg((a957 * b957) ** 3), -3 * pi / 4), "957 Q5 argument 5π/4 = -3π/4")

# ---------------------------------------- 960
j = E(2 * pi / 3)
ok(eq(j, -sp.Rational(1, 2) + sp.sqrt(3) / 2 * I) and eq(1 + j + j ** 2, 0), "960 Q1-Q3")
ok(eq(1 + I - 1 - I, 0), "960 Q4")
sols = [sp.nsimplify(s) for s in sp.solve(x ** 3 + 8, x)] + [s for s in sp.solve(sp.Symbol("w") ** 3 + 8)]
w = sp.Symbol("w")
S = sp.solve(w ** 3 + 8, w)
ok(sorted([sp.nsimplify(sp.expand_complex(s)) for s in S], key=str) == sorted([-2, 1 - sp.sqrt(3) * I, 1 + sp.sqrt(3) * I], key=str), f"960 Q5 : {S}")

# ---------------------------------------- 961
zc = -1 + sp.sqrt(3) * I
ok(mod_arg(zc, 2, 2 * pi / 3), "961 Q1")
ok(eq(sp.expand(zc ** 10), -512 + 512 * sp.sqrt(3) * I), "961 Q2")
ok(eq(sp.cos(th) ** 3, sp.cos(3 * th) / 4 + 3 * sp.cos(th) / 4), "961 Q3")
ok(eq(sp.expand_trig(sp.sin(3 * th)), 3 * sp.sin(th) - 4 * sp.sin(th) ** 3), "961 Q4")
ok(eq(((1 + I) / (1 - I)) ** 20, 1) and eq((1 + I) / (1 - I), I), "961 Q5")

# ---------------------------------------- Quotient et cos(π/12) (nouveau)
a, b = 1 + sp.sqrt(3) * I, 1 + I
q = a / b
ok(mod_arg(a, 2, pi / 3) and mod_arg(b, sp.sqrt(2), pi / 4) and mod_arg(q, sp.sqrt(2), pi / 12), "E4 Q1-Q2")
ok(eq(q, (1 + sp.sqrt(3)) / 2 + (sp.sqrt(3) - 1) / 2 * I), "E4 Q3")
ok(eq(sp.cos(pi / 12), (sp.sqrt(2) + sp.sqrt(6)) / 4) and eq(sp.sin(pi / 12), (sp.sqrt(6) - sp.sqrt(2)) / 4), "E4 Q4")
ok(eq((1 + sp.sqrt(3)) / (2 * sp.sqrt(2)), (sp.sqrt(2) + sp.sqrt(6)) / 4), "E4 Q4 rationalisation")
ok(f"{float((sp.sqrt(2) + sp.sqrt(6)) / 4):.3f}" == "0.966" and f"{float((sp.sqrt(6) - sp.sqrt(2)) / 4):.3f}" == "0.259", "E4 Q4 valeurs")
ok(eq(sp.expand(q ** 12), -64) and eq(sp.expand(q ** 24), 4096), "E4 Q5")
ok(next(n for n in range(1, 100) if eq(sp.im(sp.expand(q ** n)), 0) and sp.re(sp.expand(q ** n)) > 0) == 24, "E4 Q5 plus petit n = 24")

# ---------------------------------------- cos(4θ) et cos(π/8) (nouveau)
c, s = sp.symbols("c s", real=True)
dev = sp.expand((c + I * s) ** 4)
ok(eq(sp.re(dev), c ** 4 - 6 * c ** 2 * s ** 2 + s ** 4) and eq(sp.im(dev), 4 * c ** 3 * s - 4 * c * s ** 3), "P1 Q1-Q2")
ok(sp.expand((c ** 4 - 6 * c ** 2 * s ** 2 + s ** 4).subs(s ** 2, 1 - c ** 2).subs(s ** 4, (1 - c ** 2) ** 2)) == 8 * c ** 4 - 8 * c ** 2 + 1 or
   sp.expand(c ** 4 - 6 * c ** 2 * (1 - c ** 2) + (1 - c ** 2) ** 2) == 8 * c ** 4 - 8 * c ** 2 + 1, "P1 Q3")
ok(eq(sp.expand_trig(sp.cos(4 * th)), 8 * sp.cos(th) ** 4 - 8 * sp.cos(th) ** 2 + 1), "P1 Q3 (trigonométrie)")
X = sp.Symbol("X")
ok(sorted(sp.solve(8 * X ** 2 - 8 * X + 1, X), key=float) == sorted([(2 - sp.sqrt(2)) / 4, (2 + sp.sqrt(2)) / 4], key=float), "P1 Q5 racines")
ok(eq(sp.cos(pi / 8) ** 2, (2 + sp.sqrt(2)) / 4) and eq(sp.cos(3 * pi / 8) ** 2, (2 - sp.sqrt(2)) / 4), "P1 Q5 choix de la racine")
ok(eq(sp.cos(pi / 8), sp.sqrt(2 + sp.sqrt(2)) / 2) and f"{float(sp.cos(pi / 8)):.3f}" == "0.924", "P1 Q5 valeur")
ok(abs(float((2 - sp.sqrt(2)) / 4) - 0.15) < 0.005 and abs(float((2 + sp.sqrt(2)) / 4) - 0.85) < 0.005, "P1 Q5 approximations")

# ---------------------------------------- racines cinquièmes et cos(2π/5) (nouveau)
om = E(2 * pi / 5)
ok(eq(om ** 5, 1) and eq(sum(om ** k for k in range(5)), 0), "P2 Q1")
ok(eq(om ** 4, sp.conjugate(om)) and eq(om ** 3, sp.conjugate(om ** 2)), "P2 Q2")
A_, B_ = om + om ** 4, om ** 2 + om ** 3
ok(eq(A_, 2 * sp.cos(2 * pi / 5)) and eq(B_, 2 * sp.cos(4 * pi / 5)), "P2 Q3")
ok(eq(A_ + B_, -1) and eq(sp.expand(A_ * B_), -1), "P2 Q4")
ok(eq(sp.cos(2 * pi / 5), (sp.sqrt(5) - 1) / 4) and eq(sp.cos(4 * pi / 5), -(1 + sp.sqrt(5)) / 4), "P2 Q5")
ok(f"{float((sp.sqrt(5) - 1) / 4):.3f}" == "0.309", "P2 Q5 valeur")

# ---------------------------------------- spirale (nouveau)
qq = (1 + I) / 2
ok(mod_arg(qq, sp.sqrt(2) / 2, pi / 4), "DS1 Q1")
zs = [sp.Integer(4)]
for _ in range(25):
    zs.append(sp.expand(qq * zs[-1]))
ok(all(eq(zs[n], 4 * (sp.sqrt(2) / 2) ** n * E(n * pi / 4)) for n in range(12)), "DS1 Q2")
ok(eq(-qq / (1 - qq), -I) and eq((1 + I) / (1 - I), I), "DS1 Q4")
ok(all(eq((0 - zs[n + 1]) / (zs[n] - zs[n + 1]), -I) for n in range(10)), "DS1 Q4 pour n ≤ 9")
r = lambda n: 4 * (math.sqrt(2) / 2) ** n  # noqa: E731
ok(next(n for n in range(100) if r(n) < 0.01) == 18 and abs(r(17) - 0.011) < 0.0005 and abs(r(18) - 0.0078) < 0.00005, "DS1 Q5")
ok(abs(math.log(0.0025) / math.log(math.sqrt(2) / 2) - 17.29) < 0.01, "DS1 Q5 seuil 17,3")
ok([n for n in range(25) if eq(sp.im(zs[n]), 0) and sp.re(zs[n]) > 0] == [0, 8, 16, 24] and sp.re(zs[4]) < 0, "DS1 Q6")

# ---------------------------------------- linéarisation et intégrales (nouveau)
ok(eq(sp.expand((E(x) + E(-x)) ** 4), E(4 * x) + 4 * E(2 * x) + 6 + 4 * E(-2 * x) + E(-4 * x)), "DS2 Q1 binôme")
ok(eq(sp.cos(x) ** 4, sp.cos(4 * x) / 8 + sp.cos(2 * x) / 2 + sp.Rational(3, 8)), "DS2 Q1")
F = sp.sin(4 * x) / 32 + sp.sin(2 * x) / 4 + 3 * x / 8
ok(eq(sp.diff(F, x), sp.cos(x) ** 4), "DS2 Q2")
Iv = sp.integrate(sp.cos(x) ** 4, (x, 0, pi / 2))
ok(eq(Iv, 3 * pi / 16) and f"{float(Iv):.3f}" == "0.589", "DS2 Q3")
ok(eq((2 * I) ** 4, 16) and eq(sp.sin(x) ** 4, sp.cos(4 * x) / 8 - sp.cos(2 * x) / 2 + sp.Rational(3, 8)), "DS2 Q4")
ok(eq(sp.integrate(sp.sin(x) ** 4, (x, 0, pi / 2)), 3 * pi / 16), "DS2 Q5 J")
ok(eq(sp.cos(x) ** 4 - sp.sin(x) ** 4, sp.cos(2 * x)), "DS2 Q5 différence")

# ---------------------------------------- cours (exemples propres à ce chapitre)
ok(eq(sp.Abs((3 + 4 * I) * (1 - I)), 5 * sp.sqrt(2)) and sp.Abs((1 + I) ** 10) == 32, "cours : exemple module")
ok(eq(sp.expand((1 + I) ** 8), 16) and eq(E(pi / 3) + E(-pi / 3), 1), "cours : vrai ou faux")
ok(eq((1 + sp.sqrt(3) * I) / (1 - I), sp.sqrt(2) * E(7 * pi / 12)), "cours : exemple quotient 7π/12")
ok(eq(sp.cos(pi / 12), (sp.sqrt(2) + sp.sqrt(6)) / 4), "cours : cos(π/12)")
ok(eq(sp.expand_trig(sp.cos(3 * th)), 4 * sp.cos(th) ** 3 - 3 * sp.cos(th)), "cours : cos(3θ)")
ok(eq(2 * sp.sin(pi / 6), 1), "cours : côté de l'hexagone")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
