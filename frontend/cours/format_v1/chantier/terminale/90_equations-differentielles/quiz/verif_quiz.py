# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Équations différentielles » (notion 90) : 3 quiz de 5 questions + épreuve de synthèse.

    python verif_quiz.py
"""
import math
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, COURBES, POINTS = V.Q, V.FIG, V.FIGM.COURBES, V.FIGM.POINTS
x, t = sp.symbols("x t", real=True)
C = sp.symbols("C")
E = sp.E
y = sp.Function("y")


def eg(a, b):
    return sp.simplify(a - b) == 0


def solution(f, a, b_expr, var=x):
    """f est-elle solution de y' = a y + b_expr ?"""
    return sp.simplify(sp.diff(f, var) - (a * f + b_expr)) == 0


def resout(a, b, x0, y0, var=x):
    s = sp.dsolve(sp.Eq(y(var).diff(var), a * y(var) + b), y(var), ics={y(x0): y0})
    return sp.simplify(s.rhs)


def pgf(e, var=x):
    return sp.sympify(e.replace("^", "**"), locals={"x": var, "exp": sp.exp})


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — 5e^{-3x} solution de y' = -3y")
V.vf(Q["a1"], solution(5 * sp.exp(-3 * x), -3, 0))

V.titre("a2 — associer équations et solutions")
sols = [C * sp.exp(-4 * x), C * sp.exp(4 * x), 4 * x + C, C * sp.exp(4 * x) + 2]
eqs = [(-4, 0), (4, 0), (0, 4), (4, -8)]
V.ok(all(solution(s, a, b) for s, (a, b) in zip(sols, eqs)), "chaque famille vérifie son équation (ordre gauche ↔ droite)")
V.ok(all(not solution(s, a, b) for i, s in enumerate(sols) for j, (a, b) in enumerate(eqs) if i != j), "aucune autre association n'est juste")
gen = [sp.dsolve(sp.Eq(y(x).diff(x), a * y(x) + b), y(x)).rhs for a, b in eqs]
V.ok(all(eg(g.subs(sp.Symbol("C1"), 1), s.subs(C, 1)) for g, s in zip(gen, sols)), "dsolve : mêmes familles (contrôle avec C = 1)")

V.titre("a3 — y' = 0,5 y, y(0) = 4 : y(2)")
s3 = resout(sp.Rational(1, 2), 0, 0, 4)
V.ok(eg(s3, 4 * sp.exp(x / 2)) and eg(s3.subs(x, 2), 4 * E), "y(2) = 4e")
V.saisies(Q["a3"], 4 * E)

V.titre("a4 — solutions de y' = y + x")
cands = [-x - 1, sp.exp(x) - x - 1, sp.exp(x), -x, 2 * sp.exp(x) - x - 1]
V.cle(Q["a4"], [solution(f, 1, x) for f in cands])

V.titre("a5 — y' = y, y(2) = 5 : y(0)")
s5 = resout(1, 0, 2, 5)
V.ok(eg(s5, 5 * sp.exp(x - 2)) and eg(s5.subs(x, 0), 5 * sp.exp(-2)), "y(0) = 5e^{-2}")
V.saisies(Q["a5"], 5 * sp.exp(-2))

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — solution constante de y' = 3y - 12")
k = sp.solve(3 * C - 12, C)[0]
V.cle(Q["b1"], [k == c for c in (4, -4, 12, sp.Rational(1, 4))])

V.titre("b2 — 2y' + 6y = 4 ⇔ y' = -3y + 2")
V.ok(sp.solve(sp.Eq(2 * sp.Symbol("yp") + 6 * sp.Symbol("Y"), 4), sp.Symbol("yp"))[0] == -3 * sp.Symbol("Y") + 2, "on isole y'")
V.vf(Q["b2"], True)

V.titre("b3 — y' = -2y + 6, y(0) = 1 : y(ln 2)")
s3b = resout(-2, 6, 0, 1)
V.ok(eg(s3b, 3 - 2 * sp.exp(-2 * x)), "y = 3 - 2e^{-2x}")
V.ok(eg(s3b.subs(x, sp.log(2)), sp.Rational(5, 2)), "y(ln 2) = 5/2")
V.saisies(Q["b3"], sp.Rational(5, 2))
V.ok(eg(pgf(COURBES["b3_corrige"][0][0]), s3b) and all(solution(pgf(e), -2, 6) for e, _ in COURBES["b3_famille"]), "figure b3 : courbes solutions, la verte passe par (0 ; 1)")
V.ok(all(not eg(pgf(e).subs(x, 0), 1) for e, _ in COURBES["b3_famille"]), "les autres courbes ne passent pas par (0 ; 1)")

V.titre("b4 — y' = -y + 2x, solution particulière affine")
al, be = sp.symbols("alpha beta")
sol = sp.solve(sp.Poly(sp.expand(al - (-(al * x + be) + 2 * x)), x).coeffs(), [al, be])
V.ok(sol == {al: 2, be: -2}, f"α = 2, β = -2 : {sol}")
V.ok(solution(2 * x - 2 + C * sp.exp(-x), -1, 2 * x), "2x - 2 + Ce^{-x} solution pour tout C")

V.titre("b5 — vrai ou faux")
f, g = sp.exp(-x), 3 * sp.exp(-x)
vA = solution(f + g, -1, 0)
vB = solution(sp.Integer(3) + 3, -1, 3)
vC = all(sp.limit(resout(-sp.Rational(1, 2), 1, 0, y0), x, sp.oo) == 2 for y0 in (-5, 0, 2, 7))
vD = all(sp.limit(resout(2, -4, 0, y0), x, sp.oo) == 2 for y0 in (0, 2, 5))
vE = solution(C * sp.exp(3 * x) - 1, 3, 3)
V.cle(Q["b5"], [vA, vB, vC, vD, vE])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — N' = 0,03 N")
V.ok(solution(7 * sp.exp(sp.Rational(3, 100) * t), sp.Rational(3, 100), 0, t), "N0 e^{0,03t} vérifie N' = 0,03 N")
V.cle(Q["c1"], [True, False, False, False])

V.titre("c2 — refroidissement")
T = resout(-sp.Rational(1, 5), 5, 0, 85, t)
V.ok(eg(T, 25 + 60 * sp.exp(-t / 5)), "T(t) = 25 + 60 e^{-0,2t}")
V.ok(eg(T.subs(t, 5), 25 + 60 / E), "T(5) = 25 + 60/e")
V.saisies(Q["c2"], 25 + 60 / E)
V.ok(abs(POINTS["c2"][1] - float(25 + 60 / E)) < 1e-9 and eg(pgf(COURBES["c2_corrige"][0][0], t), T), "figure c2 : courbe et point (5 ; T(5))")

V.titre("c3 — un pas d'Euler pour y' = -y + 1")
V.ok(0 + sp.Rational(1, 2) * (-0 + 1) == sp.Rational(1, 2), "y_1 = 0,5")
V.vf(Q["c3"], True)
V.ok(all(abs(b - (POINTS["c3"][i][1] + 0.5 * (1 - POINTS["c3"][i][1]))) < 1e-12 for i, (_, b) in enumerate(POINTS["c3"][1:])), "figure c3 : points d'Euler y_{n+1} = y_n + 0,5(1 - y_n)")
V.ok(eg(pgf(COURBES["c3_corrige"][0][0]), resout(-1, 1, 0, 0)), "figure c3 : solution exacte 1 - e^{-x}")

V.titre("c4 — deux pas d'Euler pour y' = 2y")
yv = sp.Integer(1)
for _ in range(2):
    yv = yv + sp.Rational(1, 10) * 2 * yv
V.ok(yv == sp.Rational(144, 100), "y_2 = 1,44")
V.saisies(Q["c4"], sp.Rational(144, 100))

V.titre("c5 — z = 1/y pour y' = y(2 - y)")
Y = sp.Function("Y")(x)
z = 1 / Y
zp = sp.diff(z, x).subs(sp.Derivative(Y, x), Y * (2 - Y))
V.ok(eg(zp, -2 * z + 1), "z' = -2z + 1")
V.cle(Q["c5"], [eg(zp, -2 * z + 1), eg(zp, 2 * z - 1), eg(zp, -z + 2), False])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — Q' = -0,25 Q + 5, Q(0) = 0")
a, b = -sp.Rational(1, 4), 5
V.cle(Q["x1"], [sp.solve(a * C + b, C)[0] == c for c in (20, -20, 5, sp.Rational(5, 4))])
Qt = resout(a, b, 0, 0, t)
V.ok(eg(Qt, 20 - 20 * sp.exp(-t / 4)), "Q(t) = 20 - 20 e^{-0,25t}")
cands = [20 - 20 * sp.exp(-t / 4), 20 * sp.exp(-t / 4), 20 + 20 * sp.exp(-t / 4), 5 - 5 * sp.exp(-t / 4)]
V.cle(Q["x2"], [eg(Qt, c) for c in cands])
V.ok(eg(sp.diff(Qt, t), 5 * sp.exp(-t / 4)), "Q'(t) = 5 e^{-0,25t} > 0")
V.vf(Q["x3"], True)
V.ok(sp.limit(Qt, t, sp.oo) == 20, "limite 20")
V.saisies(Q["x4"], 20)
V.ok(eg(Qt.subs(t, 4), 20 - 20 / E), "Q(4) = 20 - 20/e")
V.saisies(Q["x5"], 20 - 20 / E)
t0 = sp.solve(sp.Eq(Qt, 15), t)
V.ok(len(t0) == 1 and eg(t0[0], 4 * sp.log(4)), f"Q(t) = 15 ⇔ t = 4 ln 4 : {t0}")
V.saisies(Q["x6"], 4 * sp.log(4))
V.ok(sp.solveset(Qt >= 15, t, sp.Interval(0, sp.oo)) == sp.Interval(4 * sp.log(4), sp.oo), "Q ≥ 15 ⇔ t ≥ 4 ln 4")
V.ok(abs(POINTS["x6"][0] - float(4 * sp.log(4))) < 1e-12, "figure x6 : t0 = 4 ln 4")
Q1 = 0 + 1 * (a * 0 + b)
vB = sp.solve(a * C + 10, C)[0] == 40
vC = sp.solveset(Qt > 20, t, sp.Interval(0, sp.oo)) != sp.S.EmptySet
vD = sp.solveset(Qt >= 20, t, sp.Interval(0, sp.oo)) == sp.S.EmptySet
V.cle(Q["x8"], [Q1 == 5, vB, vC, vD])
V.ok(all(eg(pgf(e, t), Qt) for nom in ("x4_corrige", "x6_corrige") for e, _ in COURBES[nom]), "figures x4 et x6 : courbe de Q")
V.ok("otGreen" not in FIG["ex_contexte"], "figure du contexte : sans réponse")

V.fin()
