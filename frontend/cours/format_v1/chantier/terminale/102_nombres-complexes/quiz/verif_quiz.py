# -*- coding: utf-8 -*-
"""Vérifications du quiz « Nombres complexes : point de vue algébrique » (notion 102) : calcul exact sympy (I).

Les choix écrits en LaTeX sont relus (conversion $…$ → sympy) et comparés aux calculs.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp
from sympy import I

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
z = sp.symbols("z")
R = sp.Rational


def cx(tex):
    """Lecture d'un complexe écrit en LaTeX simple : 3 - 2\\mathrm{i}, \\dfrac{a}{b}, \\sqrt{3}, \\tfrac…"""
    s = tex.strip().strip("$")
    s = s.replace(r"\mathrm{i}", "I").replace(r"\,", "").replace(" ", "")
    s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"(\d|\))(I|sqrt|\(|z)", r"\1*\2", s)
    s = s.replace("^", "**")
    return sp.nsimplify(sp.sympify(s, locals={"I": I, "z": z}))


def ensemble(tex):
    s = tex.strip().strip("$").replace(r"\left", "").replace(r"\right", "")
    s = s.replace(r"\{", "").replace(r"\}", "")
    return {sp.simplify(cx(p)) for p in s.split(";")}


def egal(a, b):
    return sp.simplify(sp.expand(a - b)) == 0


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — produit")
p = sp.expand((3 - 2 * I) * (1 + 4 * I))
V.ok(p == 11 + 10 * I, f"(3 - 2i)(1 + 4i) = {p}")
V.cle(Q["a1"], [egal(cx(c), p) for c in Q["a1"]["choix"]])

V.titre("a2 — partie imaginaire")
V.vf(Q["a2"], sp.im(4 - 7 * I) == -7 * I)

V.titre("a3 — binôme")
p3 = sp.expand((2 + I) ** 3)
V.ok(p3 == 2 + 11 * I and sp.expand(sum(sp.binomial(3, k) * 2 ** (3 - k) * I ** k for k in range(4))) == p3, f"(2 + i)³ = {p3} (binôme)")
V.saisies(Q["a3"], sp.im(p3))

V.titre("a4 — conjugué, opposé, inverse")
z0 = 3 + 2 * I
vals = [sp.conjugate(z0), -z0, sp.expand(z0 * sp.conjugate(z0)), sp.simplify(1 / I)]
V.ok(all(egal(v, cx(d)) for v, d in zip(vals, Q["a4"]["droite"])), f"valeurs {vals}")
V.ok(POINTS["a4"] == {"z": 3 + 2j, "zb": 3 - 2j, "mz": -3 - 2j}, "figure a4 : z, conjugué, opposé")

V.titre("a5 — propriétés")
x, y = sp.symbols("x y", real=True)
zz = x + I * y
V.cle(Q["a5"], [
    sp.simplify(sp.expand(zz * sp.conjugate(zz)) - (x ** 2 + y ** 2)) == 0,
    egal(I + sp.conjugate(I), 0) and sp.im(I) == 0,
    egal(5 / (1 + 2 * I), 1 - 2 * I),
    sp.simplify(sp.expand(sp.conjugate(zz ** 3) - sp.conjugate(zz) ** 3)) == 0,
    egal(sp.conjugate(1), -1),
])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — (1 + i)z = 2")
s = sp.solve((1 + I) * z - 2, z)
V.ok(len(s) == 1 and egal(s[0], 1 - I), f"z = {s}")
V.cle(Q["b1"], [egal(cx(c), s[0]) for c in Q["b1"]["choix"]])

V.titre("b2 — z² + 4 = 0")
V.vf(Q["b2"], set(sp.solve(z ** 2 + 4, z)) == {2 * I, -2 * I})

V.titre("b3 — 2z - conj(z) = 3 + 6i")
sol = sp.solve([sp.re(2 * zz - sp.conjugate(zz) - (3 + 6 * I)), sp.im(2 * zz - sp.conjugate(zz) - (3 + 6 * I))], [x, y], dict=True)
V.ok(sol == [{x: 3, y: 2}], f"x = 3, y = 2 ({sol})")
V.saisies(Q["b3"], sol[0][y])

V.titre("b4 — z² - 6z + 13")
D = (-6) ** 2 - 4 * 13
rac = sp.solve(z ** 2 - 6 * z + 13, z)
V.ok(D == -16 and set(rac) == {3 - 2 * I, 3 + 2 * I}, f"Δ = {D}, racines {rac}")
V.ok(set(POINTS["b4"]) == {3 - 2j, 3 + 2j}, "figure b4 : 3 ± 2i")

V.titre("b5 — second degré")
r2 = sp.solve(z ** 2 + 2 * z + 5, z)
r3 = sp.solve(z ** 2 - 4 * z + 8, z)
V.cle(Q["b5"], [True, set(r2) == {-1 + 2 * I, -1 - 2 * I}, egal(r3[0] * r3[1], 8), False, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — z³ - 27")
V.ok(cx(Q["c1"]["choix"][0]) == z ** 2 + 3 * z + 9, "lecture des choix : z^2 + 3z + 9")
V.cle(Q["c1"], [egal((z - 3) * cx(c), z ** 3 - 27) for c in Q["c1"]["choix"]])

V.titre("c2 — nombre de racines")
V.vf(Q["c2"], True)

V.titre("c3 — identification")
P = z ** 3 - 5 * z ** 2 + 11 * z - 15
b, g = sp.symbols("beta gamma")
sol = sp.solve(sp.Poly(sp.expand((z - 3) * (z ** 2 + b * z + g)) - P, z).all_coeffs(), [b, g], dict=True)
V.ok(P.subs(z, 3) == 0 and sol == [{b: -2, g: 5}], f"P(3) = 0, β = -2, γ = 5")
V.ok(set(sp.solve(P, z)) == {3, 1 + 2 * I, 1 - 2 * I} and set(POINTS["c3"]) == {3, 1 + 2j, 1 - 2j}, "racines 3, 1 ± 2i (figure aussi)")
V.saisies(Q["c3"], sol[0][g])

V.titre("c4 — ensembles de solutions")
eqs = [z ** 3 + 1, z ** 4 - 1, z ** 4 + 5 * z ** 2 + 4, z ** 4 + 4 * z ** 2]
for e, d in zip(eqs, Q["c4"]["droite"]):
    V.ok({sp.simplify(r) for r in sp.solve(e, z)} == ensemble(d), f"{e} = 0 : {d}")

V.titre("c5 — racines")
V.cle(Q["c5"], [True, sp.expand(I ** 3 + I ** 2 + I + 1) == 0, True, False, len(sp.solve(z ** 4 + 4, z)) == 0])
V.ok(set(sp.solve(z ** 4 + 4, z)) == {1 + I, 1 - I, -1 + I, -1 - I}, "z⁴ = -4 : ±1 ± i")

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — P(z) = z³ - 4z² + 14z - 20")
P = z ** 3 - 4 * z ** 2 + 14 * z - 20
vals = [P.subs(z, v) for v in (2, 1, -2, I)]
V.ok([sp.expand(v) for v in vals] == [0, -9, -72, -16 + 13 * I], f"P(2), P(1), P(-2), P(i) = {[sp.expand(v) for v in vals]}")
V.ok(all(f"${t}$" in Q["x1"]["explication"] or t in Q["x1"]["explication"] for t in ("P(1) = -9", "P(-2) = -72", "P(\\mathrm{i}) = -16 + 13\\mathrm{i}")),
     "valeurs citées dans le corrigé x1")
V.cle(Q["x1"], [sp.expand(P.subs(z, cx(c))) == 0 for c in Q["x1"]["choix"]])
sol = sp.solve(sp.Poly(sp.expand((z - 2) * (z ** 2 + b * z + g)) - P, z).all_coeffs(), [b, g], dict=True)
V.ok(sol == [{b: -2, g: 10}], "β = -2, γ = 10")
V.saisies(Q["x2"], sol[0][g])
V.vf(Q["x3"], sol[0][b] == -2)
rac = sp.solve(z ** 2 - 2 * z + 10, z)
V.ok((-2) ** 2 - 4 * 10 == -36 and set(rac) == {1 + 3 * I, 1 - 3 * I}, "Δ = -36, z = 1 ± 3i")
zA, zB, zC = 2, 1 + 3 * I, 1 - 3 * I
V.ok(POINTS["ex"] == {"A": 2 + 0j, "B": 1 + 3j, "C": 1 - 3j}, "figure : A, B, C")
V.cle(Q["x5"], [sp.conjugate(zB) == zC, all(sp.im(r) == 0 for r in sp.solve(P, z)), sp.expand(zB * zC) == 10,
                sp.expand(P.subs(z, zB)) != 0, sp.expand((z - 2) * (z - zB) * (z - zC) - P) == 0])
q = sp.simplify((zB - zA) / (zC - zA))
V.ok(sp.expand(q) == R(-4, 5) - R(3, 5) * I, f"q = {q}")
V.saisies(Q["x6"], sp.re(q))
qq = sp.simplify(q * sp.conjugate(q))
AB2 = sp.expand((zB - zA) * sp.conjugate(zB - zA))
AC2 = sp.expand((zC - zA) * sp.conjugate(zC - zA))
V.ok(qq == 1 and AB2 == AC2 == 10, "q q̄ = 1, AB² = AC² = 10")
V.cle(Q["x7"], [egal(qq, cx(c)) for c in Q["x7"]["choix"]])
k = sp.symbols("k")
sk = sp.solve(sp.expand((z - 1) ** 2 + k - (z ** 2 - 2 * z + 10)), k)
V.ok(sk == [9], "k = 9")
V.saisies(Q["x8"], sk[0])

V.fin()
