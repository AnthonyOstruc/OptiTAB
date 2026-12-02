# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Dérivation et convexité » (notion 87) : 3 quiz de 5 questions + épreuve de synthèse.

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
oo, E = sp.oo, sp.E
R = sp.S.Reals


def pgf(e):
    return sp.sympify(e.replace("^", "**"), locals={"x": x, "ln": sp.log, "exp": sp.exp, "sqrt": sp.sqrt, "abs": sp.Abs})


def signe_change(expr, a, eps=sp.Rational(1, 1000)):
    return expr.subs(x, a - eps) * expr.subs(x, a + eps) < 0


def eg(a, b):
    return sp.simplify(a - b) == 0


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — v∘u")
u, v = 2 * x - 1, lambda t: t ** 2
cands = [(2 * x - 1) ** 2, 2 * x ** 2 - 1, 2 * (x - 1) ** 2, (2 * x - 1) * x ** 2]
V.cle(Q["a1"], [eg(v(u), c) for c in cands])
V.ok("(2x - 1)^{2}" in FIG["a1_corrige"] and "otGreenDark" in FIG["a1_corrige"], "figure a1 : chaîne x → u → v, résultat en vert")

V.titre("a2 — (e^{3x-2})'")
V.ok(eg(sp.diff(sp.exp(3 * x - 2), x), 3 * sp.exp(3 * x - 2)), "f'(x) = 3 e^{3x-2}")
V.saisies(Q["a2"], 3 * sp.exp(3 * x - 2))

V.titre("a3 — associer")
gauche = [sp.sqrt(x ** 2 + 5), sp.exp(-x ** 2), 1 / (3 * x + 1), (1 - x) ** 3]
droite = [x / sp.sqrt(x ** 2 + 5), -2 * x * sp.exp(-x ** 2), -3 / (3 * x + 1) ** 2, -3 * (1 - x) ** 2]
V.ok(all(eg(sp.diff(g, x), d) for g, d in zip(gauche, droite)), "chaque dérivée est juste (ordre gauche ↔ droite)")
V.ok(all(not eg(sp.diff(g, x), d) for i, g in enumerate(gauche) for j, d in enumerate(droite) if i != j), "aucune autre association n'est juste")

V.titre("a4 — (√(x² + 4))'")
V.ok(eg(sp.diff(sp.sqrt(x ** 2 + 4), x), x / sp.sqrt(x ** 2 + 4)), "dérivée x/√(x² + 4)")
V.ok(not eg(sp.diff(sp.sqrt(x ** 2 + 4), x), 1 / (2 * sp.sqrt(x ** 2 + 4))), "l'énoncé est faux")
V.vf(Q["a4"], False)

V.titre("a5 — f'(0) pour √(1 + e^{2x})")
f5 = sp.sqrt(1 + sp.exp(2 * x))
V.ok(eg(sp.diff(f5, x), sp.exp(2 * x) / f5), "f'(x) = e^{2x}/√(1 + e^{2x})")
V.ok(eg(sp.diff(f5, x).subs(x, 0), sp.sqrt(2) / 2), "f'(0) = √2/2")
V.saisies(Q["a5"], sp.sqrt(2) / 2)

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — courbe convexe")
ex = {n: pgf(COURBES[n][0][0]) for n in ("b1_a", "b1_b", "b1_c", "b1_d")}
grille = [sp.Rational(k, 10) for k in range(-20, 21)]
convexe = {n: all(sp.diff(e, x, 2).subs(x, t) >= 0 for t in grille) for n, e in ex.items()}
V.ok(convexe == {"b1_a": True, "b1_b": False, "b1_c": False, "b1_d": False}, f"f'' ≥ 0 sur [-2 ; 2] : {convexe}")
V.cle(Q["b1"], [convexe[n] for n in Q["b1"]["choix_figures"]])
(xa, ya), (xb, yb) = POINTS["b1"]
fa = ex["b1_a"]
V.ok(abs(float(fa.subs(x, xa)) - ya) < 1e-12 and abs(float(fa.subs(x, xb)) - yb) < 1e-12, "figure b1 : extrémités de la sécante sur la courbe")
V.ok(all(fa.subs(x, t) <= ya + (yb - ya) * (t - xa) / (xb - xa) for t in [sp.Rational(k, 10) for k in range(-15, 21)]), "courbe sous la sécante (figure)")

V.titre("b2 — f''(1)")
f2 = x ** 3 - 6 * x ** 2 + 1
V.ok(eg(sp.diff(f2, x, 2), 6 * x - 12) and sp.diff(f2, x, 2).subs(x, 1) == -6, "f''(1) = -6")
V.saisies(Q["b2"], -6)

V.titre("b3 — courbe de f' : f convexe où f' croît")
fp = pgf(COURBES["b3_enonce"][0][0])
V.ok(eg(fp, -x ** 2 + 2 * x + 1), "f'(x) = -x² + 2x + 1")
croit = sp.solveset(sp.diff(fp, x) >= 0, x, R)
V.ok(croit == sp.Interval(-oo, 1), f"f' croissante sur {croit}")
V.ok(sp.solveset(fp > 0, x, R) == sp.Interval.open(1 - sp.sqrt(2), 1 + sp.sqrt(2)), "f' > 0 sur ]1 - √2 ; 1 + √2[ (piège)")
V.cle(Q["b3"], [c == croit for c in (sp.Interval(-oo, 1), sp.Interval(1, oo), sp.Interval(1 - sp.sqrt(2), 1 + sp.sqrt(2)), R)])
V.ok("otGreen" not in FIG["b3_enonce"] and COURBES["b3_corrige"][0][1] == "-1.2:1", "énoncé b3 sans réponse ; corrigé : partie croissante en vert")

V.titre("b4 — inflexion de x e^x")
f4 = x * sp.exp(x)
d2 = sp.factor(sp.diff(f4, x, 2))
V.ok(eg(d2, (x + 2) * sp.exp(x)), f"f''(x) = {d2}")
V.ok(sp.solve(d2, x) == [-2] and signe_change(d2, -2), "f'' s'annule en -2 en changeant de signe")
V.saisies(Q["b4"], -2)
V.ok(abs(POINTS["b4"][1] - float(f4.subs(x, -2))) < 1e-12, "figure b4 : point d'inflexion (-2 ; -2/e²)")
tg4 = f4.subs(x, -2) + sp.diff(f4, x).subs(x, -2) * (x + 2)
V.ok(eg(pgf(COURBES["b4_corrige_tangente"][0][0]), tg4), "figure b4 : tangente au point d'inflexion")

V.titre("b5 — vrai ou faux")
vA = not signe_change(sp.diff(x ** 4, x, 2), 0)          # contre-exemple : l'affirmation A est fausse
vB = sp.solveset(sp.diff(x ** 4, x, 2) < 0, x, R) == sp.S.EmptySet
vC = sp.solveset(sp.diff(sp.exp(-x), x, 2) <= 0, x, R) == sp.S.EmptySet
xp = sp.symbols("xp", positive=True)
vD = sp.diff(sp.log(xp), xp, 2).is_nonnegative
vE = signe_change(sp.diff(x ** 3, x, 2), 0)
V.cle(Q["b5"], [not vA, vB, vC, bool(vD), vE])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — convexe n'implique pas croissante")
V.ok(sp.diff(x ** 2, x, 2) == 2 and sp.diff(x ** 2, x).subs(x, -1) < 0, "x² convexe mais décroissante en -1")
V.vf(Q["c1"], False)

V.titre("c2 — √x sous sa tangente en 4")
xs = sp.symbols("xs", positive=True)
tg = sp.sqrt(4) + sp.diff(sp.sqrt(xs), xs).subs(xs, 4) * (xs - 4)
V.ok(eg(tg, xs / 4 + 1), "tangente y = x/4 + 1")
V.ok(sp.simplify(xs / 4 + 1 - sp.sqrt(xs) - (sp.sqrt(xs) - 2) ** 2 / 4) == 0, "x/4 + 1 - √x = (√x - 2)²/4 ≥ 0")
V.cle(Q["c2"], [True, False, False, False])
V.ok(eg(pgf(COURBES["c2_corrige_tangente"][0][0]), x / 4 + 1), "figure c2 : tangente")

V.titre("c3 — position de x³ - 3x et de sa tangente en -1")
f3 = x ** 3 - 3 * x
V.ok(f3.subs(x, -1) == 2 and sp.diff(f3, x).subs(x, -1) == 0, "f(-1) = 2, f'(-1) = 0")
V.ok(sp.factor(f3 - 2) == (x - 2) * (x + 1) ** 2, "d(x) = (x + 1)²(x - 2)")
V.ok(sp.solveset(f3 - 2 > 0, x, R) == sp.Interval.open(2, oo), "au-dessus seulement pour x > 2")
V.ok(all(f3.subs(x, a) == b for a, b in POINTS["c3"]), "figure c3 : points (-1 ; 2) et (2 ; 2) sur la courbe")

V.titre("c4 — |x² - 4| non dérivable en ±2")
g4 = sp.Abs(x ** 2 - 4)
pentes = {a: (sp.limit((g4 - g4.subs(x, a)) / (x - a), x, a, "-"), sp.limit((g4 - g4.subs(x, a)) / (x - a), x, a, "+")) for a in (-2, 0, 2, 4)}
V.ok(pentes[-2] == (-4, 4) and pentes[2] == (-4, 4), f"demi-pentes en -2 et 2 : {pentes[-2]}, {pentes[2]}")
V.ok(pentes[0][0] == pentes[0][1] and pentes[4][0] == pentes[4][1], "dérivable en 0 et en 4")
V.cle(Q["c4"], [True, False, False, False])
V.ok(eg(pgf(COURBES["c4_corrige"][0][0]), g4), "figure c4 : courbe de |x² - 4|")

V.titre("c5 — x³ - 3x²")
f5 = x ** 3 - 3 * x ** 2
d1, d2 = sp.diff(f5, x), sp.diff(f5, x, 2)
vA = sp.solveset(d2 > 0, x, sp.Interval(-oo, 1)) == sp.S.EmptySet
vB = d1.subs(x, -sp.Rational(1, 2)) > 0 and d1.subs(x, sp.Rational(1, 2)) < 0
vC = signe_change(d2, 1) and f5.subs(x, 1) == -2
vD = sp.solveset(d2 < 0, x, R) == sp.S.EmptySet
vE = signe_change(d2, 2)
V.cle(Q["c5"], [vA, vB, vC, vD, vE])
V.ok(eg(pgf(COURBES["c5_corrige_tangente"][0][0]), f5.subs(x, 1) + d1.subs(x, 1) * (x - 1)), "figure c5 : tangente au point d'inflexion")

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — L(x) = x e^{x-1}")
L = x * sp.exp(x - 1)
V.ok(L.subs(x, 1) == 1 and L.subs(x, 0) == 0, "L(0) = 0 et L(1) = 1")
V.saisies(Q["x1"], 1)
L1 = sp.diff(L, x)
V.cle(Q["x2"], [eg(L1, c) for c in ((x + 1) * sp.exp(x - 1), sp.exp(x - 1), x * sp.exp(x - 1), (x - 1) * sp.exp(x - 1))])
V.ok(sp.solveset(L1 <= 0, x, sp.Interval(0, 1)) == sp.S.EmptySet, "L' > 0 sur [0 ; 1]")
V.vf(Q["x3"], True)
L2 = sp.diff(L, x, 2)
V.ok(eg(L2, (x + 2) * sp.exp(x - 1)) and eg(L2.subs(x, 0), 2 / E), "L''(x) = (x + 2)e^{x-1}, L''(0) = 2/e")
V.saisies(Q["x4"], 2 / E)
V.ok(sp.solveset(L2 <= 0, x, sp.Interval(0, 1)) == sp.S.EmptySet, "L'' > 0 sur [0 ; 1] : convexe, pas d'inflexion")
V.cle(Q["x5"], [True, False, False, False])
xs_ = [sp.Rational(k, 100) for k in range(0, 101)]
V.ok(all(L.subs(x, t) <= t for t in xs_), "L(x) ≤ x sur [0 ; 1] (contrôle sur 101 points)")
V.ok(sp.solveset(sp.Eq(L, x), x, sp.Interval(0, 1)) == sp.FiniteSet(0, 1), "L(x) = x seulement en 0 et en 1")
V.cle(Q["x6"], [True, False, False, False])
tg1 = L.subs(x, 1) + L1.subs(x, 1) * (x - 1)
V.ok(eg(tg1, 2 * x - 1), "tangente en 1 : y = 2x - 1")
V.ok(all(L.subs(x, t) >= 2 * t - 1 for t in xs_), "L(x) ≥ 2x - 1 sur [0 ; 1]")
V.ok(abs(float(L.subs(x, sp.Rational(1, 2))) - 0.3033) < 0.0005, f"L(0,5) ≈ {float(L.subs(x, sp.Rational(1, 2))):.4f}")
V.cle(Q["x8"], [round(float(L.subs(x, sp.Rational(1, 2))), 2) == 0.30, all(L.subs(x, t) <= t for t in xs_), False,
                any(L.subs(x, t) < tg1.subs(x, t) for t in xs_)])
V.ok(eg(pgf(COURBES["x6_corrige"][0][0]), L) and eg(pgf(COURBES["x7_corrige"][0][0]), L)
     and eg(pgf(COURBES["x7_corrige_tangente"][0][0]), 2 * x - 1), "figures x6 et x7 : courbe de L et tangente y = 2x - 1")
V.ok("otGreen" not in FIG["ex_contexte"] and "exp" not in FIG["ex_contexte"], "figure du contexte : sans la courbe de L (pas de réponse)")

V.fin()
