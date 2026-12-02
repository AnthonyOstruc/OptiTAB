# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Continuité des fonctions » (notion 83) : 3 quiz de 5 questions + exercice complet.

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
x = sp.symbols("x", real=True)
oo = sp.oo


def L(expr, a, dir="+-"):
    return sp.limit(expr, x, a, dir=dir) if dir != "+-" else sp.limit(expr, x, a)


def pgf(e):
    e = e.replace("^", "**").replace("deg(", "(")   # sin(deg(t)) en degrés = sin(t) en radians
    return sp.sympify(e, locals={"x": x, "exp": sp.exp, "sin": sp.sin, "abs": sp.Abs})


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — courbe continue sur [-2 ; 2]")
fa = sp.Rational(1, 2) * x ** 3 - x
V.ok(sp.simplify(pgf(COURBES["a1_a"][0][0]) - fa) == 0 and COURBES["a1_a"][0][1] == "-2:2", "a1_a : polynôme tracé d'un seul morceau sur [-2 ; 2]")
V.ok(POINTS["a1_b"] == [(k, k) for k in range(-2, 3)], "a1_b : partie entière (sauts aux entiers)")
V.ok(L(x + 1, 0, "-") == 1 and (x ** 2 - 1).subs(x, 0) == -1, "a1_c : saut en 0 (limite à gauche 1, valeur -1)")
V.ok(len(COURBES["a1_d"]) == 2 and L(1 / x, 0, "+") == oo, "a1_d : 1/x non définie en 0")
V.cle(Q["a1"], [n == "a1_a" for n in Q["a1"]["choix_figures"]])

V.titre("a2 — |x| continue non dérivable en 0")
V.ok(L(sp.Abs(x), 0) == 0 and L(sp.Abs(x) / x, 0, "+") == 1 and L(sp.Abs(x) / x, 0, "-") == -1, "taux de variation 1 à droite, -1 à gauche")
V.vf(Q["a2"], False)

V.titre("a3 — raccord x² + a / 3x - 1 en 1")
a = sp.symbols("a")
sol = sp.solve(sp.Eq(1 + a, 3 * 1 - 1), a)
V.ok(sol == [1], f"a = {sol}")
V.saisies(Q["a3"], 1)

V.titre("a4 — fonctions continues sur R")
V.ok(sp.solve(x ** 2 + 1, x) == [] or all(not s.is_real for s in sp.solve(x ** 2 + 1, x)), "x² + 1 ne s'annule pas sur R")
V.cle(Q["a4"], [True, True, True, False, True, False])

V.titre("a5 — prolongement de (x² - 5x + 6)/(x - 2)")
V.ok(sp.factor(x ** 2 - 5 * x + 6) == (x - 3) * (x - 2), "factorisation (x - 2)(x - 3)")
V.ok(L((x ** 2 - 5 * x + 6) / (x - 2), 2) == -1, "limite -1")
V.saisies(Q["a5"], -1)

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — TVI : au moins une solution (ici trois)")
fb = pgf(COURBES["b1_corrige"][0][0])
V.ok(abs(float(fb.subs(x, 0)) + 2) < 1e-9 and abs(float(fb.subs(x, 4)) - 3) < 1e-2, f"f(0) = -2 et f(4) ≈ {float(fb.subs(x, 4)):.4f}")
fn = sp.lambdify(x, fb - 1, "math")
grille = [i / 1000 for i in range(0, 4001)]
changements = sum(1 for u, v in zip(grille, grille[1:]) if fn(u) * fn(v) < 0)
V.ok(changements == 3, f"la courbe tracée coupe y = 1 trois fois ({changements})")
V.ok(abs(float(fb.subs(x, 4)) - 3) < 0.01, "f(4) = 3 à 0,01 près (lecture de la figure)")
V.cle(Q["b1"], [True, False, False, False])

V.titre("b2 — f(u_n) -> f(2) = 5")
V.ok((x ** 2 + 1).subs(x, 2) == 5, "f(2) = 5")
V.saisies(Q["b2"], 5)

V.titre("b3 — 1/x non continue sur [-1 ; 1]")
V.ok(sp.solveset(sp.Eq(1 / x, 0), x, sp.S.Reals) == sp.S.EmptySet, "1/x ne s'annule jamais")
V.vf(Q["b3"], False)

V.titre("b4 — rédaction du corollaire, x³ + 2x - 1")
f4 = x ** 3 + 2 * x - 1
V.ok(sp.diff(f4, x) == 3 * x ** 2 + 2 and f4.subs(x, 0) == -1 and f4.subs(x, 1) == 2, "f'(x) = 3x² + 2, f(0) = -1, f(1) = 2")
V.ok(len([r for r in sp.real_roots(sp.Poly(f4, x)) if 0 <= r <= 1]) == 1, "une seule racine dans [0 ; 1]")

V.titre("b5 — point fixe de 6/(1 + x)")
Lp = sp.symbols("L")
V.ok(sorted(sp.solve(sp.Eq(Lp ** 2 + Lp - 6, 0), Lp)) == [-3, 2], "ℓ² + ℓ - 6 = 0 : -3 et 2")
u = 1.0
for _ in range(200):
    u = 6 / (1 + u)
V.ok(abs(u - 2) < 1e-12, f"itération depuis u0 = 1 : {u:.12f}")
V.ok(all(abs(b - 6 / (1 + a)) < 1e-12 for (_, a), (_, b) in zip(POINTS["b5"], POINTS["b5"][1:])), "figure : spirale u_{n+1} = 6/(1+u_n)")
V.saisies(Q["b5"], 2)
V.ok(r"\pnt[otGreenDark]{2}{2}" in FIG["b5_corrige"] and "otGreenDark" not in FIG["b5_enonce"], "point (2;2) au corrigé seulement")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — dichotomie : amplitude divisée par 2")
V.vf(Q["c1"], True)

V.titre("c2 — x² - 2 sur [1 ; 2]")
g2 = x ** 2 - 2
V.ok(g2.subs(x, 1) == -1 and g2.subs(x, sp.Rational(3, 2)) == sp.Rational(1, 4) and 1 < sp.sqrt(2) < sp.Rational(3, 2), "f(1) = -1, f(1,5) = 0,25, √2 ∈ [1 ; 1,5]")
V.cle(Q["c2"], [True, False, False, False])

V.titre("c3 — étapes pour une amplitude < 0,01")
nmin = next(m for m in range(1, 50) if sp.Rational(1, 2 ** m) < sp.Rational(1, 100))
V.ok(nmin == 7, f"premier n avec 1/2^n < 0,01 : {nmin}")
V.saisies(Q["c3"], 7)

V.titre("c4 — nombre de solutions de x³ - 3x = k sur [-2,2 ; 2,2]")
f4c = x ** 3 - 3 * x
V.ok(f4c.subs(x, -1) == 2 and f4c.subs(x, 1) == -2 and abs(float(f4c.subs(x, 2.2)) - 4.048) < 1e-3, "f(-1) = 2, f(1) = -2, f(2,2) ≈ 4,05")
nb = {}
for kk in (5, 3, 2, 0):
    racines = sp.Poly(f4c - kk, x).real_roots()
    nb[kk] = len({sp.nsimplify(r) for r in racines if -2.2 <= float(r) <= 2.2})
V.ok(nb == {5: 0, 3: 1, 2: 2, 0: 3}, f"nombres de solutions : {nb}")
attendu = {r"$f(x) = 5$": "aucune solution", r"$f(x) = 3$": "une solution", r"$f(x) = 2$": "deux solutions", r"$f(x) = 0$": "trois solutions"}
V.ok(all(attendu[g] == d for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"])), "associations gauche ↔ droite")
for kk, xs in POINTS["c4"].items():
    V.ok(all(abs(float(f4c.subs(x, v)) - kk) < 1e-3 for v in xs), f"figure : points d'intersection exacts pour y = {kk}")

V.titre("c5 — strictement croissante de -1 à 3")
V.cle(Q["c5"], [-1 < 0 < 3, False, -1 < 2 < 3, False, -1 < 1 < 3])

# ---------------------------------------------------------------- exercice complet
V.titre("exercice — g(x) = x³ + 3x - 5")
g = x ** 3 + 3 * x - 5
V.ok(sp.diff(g, x) == 3 * x ** 2 + 3, "g'(x) = 3x² + 3")
V.cle(Q["x1"], [c == r"$3x^{2} + 3$" for c in Q["x1"]["choix"]])
V.ok(sp.solveset(sp.diff(g, x) <= 0, x, sp.S.Reals) == sp.S.EmptySet, "g' > 0 sur R")
V.vf(Q["x2"], True)
V.ok(g.subs(x, 1) == -1 and g.subs(x, 2) == 9, "g(1) = -1, g(2) = 9")
V.saisies(Q["x3"], -1)
racines = [r for r in sp.Poly(g, x).real_roots()]
V.ok(len(racines) == 1, "une seule racine réelle")
alpha = float(racines[0])
V.ok(1 < alpha < 2 and abs(alpha - 1.154) < 0.0005, f"α ≈ {alpha:.6f}")
V.ok(abs(float(g.subs(x, 1.1)) + 0.369) < 0.0005 and abs(float(g.subs(x, 1.2)) - 0.328) < 0.0005, "g(1,1) ≈ -0,369 et g(1,2) ≈ 0,328")
V.cle(Q["x5"], [lo < alpha < hi for lo, hi in ((1, 1.1), (1.1, 1.2), (1.2, 1.3), (1.5, 2))])
V.ok(g.subs(x, 0) == -5 and g.subs(x, sp.Rational(3, 2)) == sp.Rational(23, 8), "g(0) = -5, g(1,5) = 2,875")
V.cle(Q["x6"], [True, True, False, float(g.subs(x, 1.5)) < 0])
nx = next(m for m in range(1, 60) if sp.Rational(1, 2 ** m) < sp.Rational(1, 1000))
V.ok(nx == 10, f"étapes pour < 0,001 depuis [1 ; 2] : {nx}")
V.saisies(Q["x7"], 10)
V.ok(sp.simplify((5 - x ** 3) / 3 - x - (-(g) / 3)) == 0, "x = (5 - x³)/3 ⇔ g(x) = 0")
V.vf(Q["x8"], True)
V.ok(sp.simplify(pgf(COURBES["ex_contexte"][0][0]) - g) == 0 and "otGreenDark" not in FIG["ex_contexte"], "figure du contexte : courbe de g, sans la solution")

V.fin()
