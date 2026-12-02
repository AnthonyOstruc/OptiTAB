# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Fonctions sinus et cosinus » (notion 84) : 3 quiz de 5 questions + épreuve de synthèse.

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
t = sp.symbols("t", real=True)
pi, oo = sp.pi, sp.oo
R = sp.S.Reals


def pgf(e):
    """Expression pgfplots (axes otTrig : angles en radians) -> sympy."""
    return sp.sympify(e.replace("^", "**"), locals={"x": x, "sin": sp.sin, "cos": sp.cos, "pi": sp.pi})


def zero(e):
    return sp.simplify(sp.expand_trig(e)) == 0 or sp.simplify(e) == 0


def ensemble_positif(expr, var, a, b):
    """Ensemble où expr >= 0 sur [a ; b] : racines exactes (solveset), puis signe au milieu de chaque morceau.
    (solve_univariate_inequality de sympy perd des morceaux avec les fonctions périodiques.)"""
    racines = sorted(set(sp.solveset(sp.Eq(expr, 0), var, sp.Interval(a, b))) | {a, b}, key=float)
    morceaux = [sp.Interval(u, v) for u, v in zip(racines, racines[1:]) if expr.subs(var, (u + v) / 2) > 0]
    return sp.Union(*morceaux) if morceaux else sp.S.EmptySet


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — coordonnées de M(π/6)")
c6, s6 = sp.cos(pi / 6), sp.sin(pi / 6)
cands = [(sp.sqrt(3) / 2, sp.Rational(1, 2)), (sp.Rational(1, 2), sp.sqrt(3) / 2),
         (sp.sqrt(2) / 2, sp.sqrt(2) / 2), (sp.Rational(1, 2), sp.Rational(1, 2))]
V.cle(Q["a1"], [a == c6 and b == s6 for a, b in cands])
V.ok(abs(POINTS["a1"][0] - float(c6)) < 1e-9 and POINTS["a1"][1] == 0.5, "figure a1 : projections (√3/2 ; 1/2)")
V.ok("otGreenDark" not in FIG["a1_enonce"] and r"\sqrt{3}" not in FIG["a1_enonce"], "énoncé a1 : aucune coordonnée affichée")

V.titre("a2 — sinus impaire")
V.ok(sp.sin(-x) == -sp.sin(x) and sp.sin(-pi / 2) != sp.sin(pi / 2), "sin(-x) = -sin x et sin(-π/2) ≠ sin(π/2)")
V.vf(Q["a2"], False)
V.ok(all(abs(math.sin(a) - b) < 1e-9 for a, b in POINTS["a2"]) and abs(POINTS["a2"][0][1] + POINTS["a2"][1][1]) < 1e-12,
     "figure a2 : points (x ; sin x) et (-x ; -sin x) sur la courbe")
V.ok(pgf(COURBES["a2_corrige"][0][0]) == sp.sin(x), "figure a2 : courbe de sinus")

V.titre("a3 — cos x = 3/5 et x ∈ [-π/2 ; 0]")
X0 = sp.atan2(-sp.Rational(4, 5), sp.Rational(3, 5))
V.ok(sp.cos(X0) == sp.Rational(3, 5) and -pi / 2 <= X0 <= 0, "x = atan2(-4/5, 3/5) ∈ [-π/2 ; 0] et cos x = 3/5")
V.ok(sp.sin(X0) == -sp.Rational(4, 5), "sin x = -4/5")
V.ok(sp.solve(sp.Symbol("s") ** 2 - (1 - sp.Rational(9, 25)), sp.Symbol("s")) == [-sp.Rational(4, 5), sp.Rational(4, 5)], "sin² x = 16/25 : ±4/5")
V.saisies(Q["a3"], -sp.Rational(4, 5))
V.ok(abs(POINTS["a3"][0] - 0.6) < 1e-9 and abs(POINTS["a3"][1] + 0.8) < 1e-9, "figure a3 : M(x) = (0,6 ; -0,8)")

V.titre("a4 — associer fonctions et dérivées")
fonctions = [sp.sin(3 * x), sp.cos(2 * x + 1), x * sp.sin(x), sp.sin(x) ** 2]
derivees = [3 * sp.cos(3 * x), -2 * sp.sin(2 * x + 1), sp.sin(x) + x * sp.cos(x), 2 * sp.sin(x) * sp.cos(x)]
V.ok(all(sp.simplify(sp.diff(f, x) - d) == 0 for f, d in zip(fonctions, derivees)), "chaque dérivée est juste (dans l'ordre gauche ↔ droite)")
V.ok(all(sp.simplify(sp.diff(f, x) - d) != 0 for i, f in enumerate(fonctions) for j, d in enumerate(derivees) if i != j),
     "aucune autre association n'est juste")
V.ok(Q["a4"]["gauche"] == [r"$\sin(3x)$", r"$\cos(2x + 1)$", r"$x\sin x$", r"$\sin^{2} x$"]
     and Q["a4"]["droite"] == [r"$3\cos(3x)$", r"$-2\sin(2x + 1)$", r"$\sin x + x\cos x$", r"$2\sin x\cos x$"], "textes conformes aux expressions vérifiées")

V.titre("a5 — lim sin(3x)/x en 0")
V.ok(sp.limit(sp.sin(3 * x) / x, x, 0) == 3, "limite 3")
V.saisies(Q["a5"], 3)
V.ok(all(pgf(e) == sp.sin(3 * x) / x for e, _ in COURBES["a5_corrige"]), "figure a5 : courbe de sin(3x)/x")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — cos x = 1/2 sur [-π ; π]")
S1 = sp.solveset(sp.Eq(sp.cos(x), sp.Rational(1, 2)), x, sp.Interval(-pi, pi))
V.ok(S1 == sp.FiniteSet(-pi / 3, pi / 3), f"S = {S1}")
V.cle(Q["b1"], [S1 == sp.FiniteSet(*e) for e in ((-pi / 3, pi / 3), (pi / 3, 2 * pi / 3), (pi / 6, 5 * pi / 6), (pi / 3,))])

V.titre("b2 — période de cos(4x + 1)")
f2 = sp.cos(4 * x + 1)
V.ok(zero(f2.subs(x, x + pi / 2) - f2), "f(x + π/2) = f(x)")
V.ok(not zero(f2.subs(x, x + pi / 4) - f2), "π/4 n'est pas une période (la période est bien la plus petite)")
V.saisies(Q["b2"], pi / 2)

V.titre("b3 — sin x ≥ √3/2 sur [0 ; 2π]")
S3 = ensemble_positif(sp.sin(x) - sp.sqrt(3) / 2, x, 0, 2 * pi)
V.ok(S3 == sp.Interval(pi / 3, 2 * pi / 3), f"S = {S3}")
cands3 = [sp.Interval(pi / 3, 2 * pi / 3), sp.Interval.open(pi / 3, 2 * pi / 3), sp.Interval(pi / 6, 5 * pi / 6),
          sp.Union(sp.Interval(0, pi / 3), sp.Interval(2 * pi / 3, 2 * pi))]
V.cle(Q["b3"], [S3 == c for c in cands3])
V.ok("otGreen" not in FIG["b3_enonce"] and r"\pi" not in FIG["b3_enonce"], "énoncé b3 : ni arc solution ni angle")

V.titre("b4 — 2 sin² x - 3 sin x + 1 = 0 sur [0 ; 2π[")
Xs = sp.Symbol("X")
V.ok(sorted(sp.solve(2 * Xs ** 2 - 3 * Xs + 1, Xs)) == [sp.Rational(1, 2), 1] and sp.discriminant(2 * Xs ** 2 - 3 * Xs + 1, Xs) == 1, "Δ = 1 ; X = 1/2 ou 1")
S4 = sp.solveset(2 * sp.sin(x) ** 2 - 3 * sp.sin(x) + 1, x, sp.Interval.Ropen(0, 2 * pi))
V.ok(S4 == sp.FiniteSet(pi / 6, pi / 2, 5 * pi / 6), f"S = {S4}")
V.ok(r"\frac{\pi}{6}\,;\frac{\pi}{2}\,;\frac{5\pi}{6}" in Q["b4"]["etapes"][-1], "dernière étape = ensemble vérifié")

V.titre("b5 — périodes et parité")
fa, fb_, fc, fe = sp.sin(x / 3), sp.cos(2 * x), sp.cos(3 * x), sp.cos(pi * x)
vA = zero(fa.subs(x, x + 6 * pi) - fa) and not zero(fa.subs(x, x + 3 * pi) - fa)
vB = sp.simplify(fb_.subs(x, -x) - fb_) == 0
vC = zero(fc.subs(x, x + pi / 3) - fc)
zeros = [math.sqrt(k * math.pi) for k in range(1, 40)]
ecarts = [b - a for a, b in zip(zeros, zeros[1:])]
vD = not all(e2 < e1 for e1, e2 in zip(ecarts, ecarts[1:]))   # écarts strictement décroissants : pas de période
vE = zero(fe.subs(x, x + 2) - fe) and not zero(fe.subs(x, x + 1) - fe)
V.ok(sp.simplify(fc.subs(x, x + pi / 3) + fc) == 0, "cos(3x + π) = -cos(3x)")
V.cle(Q["b5"], [vA, vB, vC, vD, vE])
V.ok(all(abs(math.sin(z * z)) < 1e-9 for z in POINTS["b5"]) and pgf(COURBES["b5_corrige"][0][0]) == sp.sin(x ** 2),
     "figure b5 : flèches entre zéros exacts de sin(x²)")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — cos(π - x)")
V.ok(sp.cos(pi - x) == -sp.cos(x) and sp.sin(pi - x) == sp.sin(x), "cos(π - x) = -cos x, sin(π - x) = sin x")
V.vf(Q["c1"], False)
(a1_, b1_), (a2_, b2_) = POINTS["c1"]
V.ok(abs(a1_ + a2_) < 1e-12 and abs(b1_ - b2_) < 1e-12, "figure c1 : M(π - x) symétrique de M(x) par rapport à l'axe des ordonnées")

V.titre("c2 — variations de cos(2x) sur [0 ; π]")
d2 = sp.diff(sp.cos(2 * x), x)
V.ok(d2 == -2 * sp.sin(2 * x), "f'(x) = -2 sin(2x)")
I = sp.Interval(0, pi)
pos = sp.solveset(d2 > 0, x, I)
neg = sp.solveset(d2 < 0, x, I)
V.ok(pos == sp.Interval.open(pi / 2, pi) and neg == sp.Interval.open(0, pi / 2), f"f' > 0 sur {pos}, f' < 0 sur {neg}")
V.cle(Q["c2"], [c == sp.Interval(pi / 2, pi) for c in (sp.Interval(pi / 2, pi), sp.Interval(0, pi / 2), sp.Interval(pi / 4, 3 * pi / 4), I)])
V.ok(all(pgf(e) == sp.cos(2 * x) for e, _ in COURBES["c2_corrige"]) and COURBES["c2_corrige"][1][1] == "1.5708:3.1416",
     "figure c2 : partie verte = [π/2 ; π]")

V.titre("c3 — lim (2x + cos x)/x en +∞")
V.ok(sp.limit((2 * x + sp.cos(x)) / x, x, oo) == 2, "limite 2")
V.saisies(Q["c3"], 2)

V.titre("c4 — cos x ≥ 1 - x pour x ≥ 0")
dd = sp.cos(x) - 1 + x
V.ok(sp.diff(dd, x) == 1 - sp.sin(x) and dd.subs(x, 0) == 0, "d'(x) = 1 - sin x et d(0) = 0")
V.ok(min(math.cos(i / 100) - 1 + i / 100 for i in range(0, 2001)) >= 0, "contrôle numérique : d(x) ≥ 0 sur [0 ; 20]")
V.ok(pgf(COURBES["c4_corrige"][0][0]) == sp.cos(x) and "{1-x}" in FIG["c4_corrige"], "figure c4 : cos x et 1 - x")

V.titre("c5 — primitives, intégrales, suites")
n = sp.symbols("n", positive=True, integer=True)
vA = sp.integrate(sp.cos(x), (x, 0, pi / 2)) == 1
vB = sp.simplify(sp.diff(-sp.cos(2 * x) / 2, x) - sp.sin(2 * x)) == 0
vC = sp.limit(sp.cos(1 / n), n, oo) == 1
vD = len({sp.sin(k * pi / 2) for k in range(8)}) == 1          # elle ne converge que si elle est constante (suite périodique)
vE = sp.integrate(sp.cos(x), (x, 0, 2 * pi)) == 2
V.ok([sp.sin(k * pi / 2) for k in range(4)] == [0, 1, 0, -1], "sin(nπ/2) : 0, 1, 0, -1, … (périodique non constante)")
V.cle(Q["c5"], [vA, vB, vC, vD, vE])
V.ok(sp.integrate(sp.Abs(sp.cos(x)), (x, 0, 2 * pi)) == 4, "aire entre la courbe de cos et l'axe sur [0 ; 2π] : 4 (erreur fréquente)")

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — h(t) = 4 + 2 cos(πt/6)")
h = 4 + 2 * sp.cos(pi * t / 6)
V.ok(h.subs(t, 0) == 6, "h(0) = 6")
V.saisies(Q["x1"], 6)
V.ok(zero(h.subs(t, t + 12) - h) and not zero(h.subs(t, t + 6) - h), "période 12 (6 ne convient pas)")
V.saisies(Q["x2"], 12)
dh = sp.diff(h, t)
choix3 = [-pi / 3 * sp.sin(pi * t / 6), -2 * sp.sin(pi * t / 6), pi / 3 * sp.sin(pi * t / 6), -pi / 3 * sp.cos(pi * t / 6)]
V.cle(Q["x3"], [sp.simplify(dh - c) == 0 for c in choix3])
V.ok(sp.solveset(dh > 0, t, sp.Interval(0, 6)) == sp.S.EmptySet, "h' ≤ 0 sur [0 ; 6]")
V.vf(Q["x4"], True)
V.ok(sp.solveset(dh < 0, t, sp.Interval(6, 12)) == sp.S.EmptySet, "h' ≥ 0 sur [6 ; 12]")
mini = min(h.subs(t, k) for k in range(0, 25))
V.ok(mini == 2 and h.subs(t, 6) == 2 and h.subs(t, 18) == 2, "minimum 2 en t = 6 et t = 18")
V.ok(sp.minimum(h, t, sp.Interval(0, 24)) == 2, "minimum de h sur [0 ; 24] : 2")
V.saisies(Q["x5"], 2)
S6 = ensemble_positif(h - 5, t, 0, 12)
V.ok(S6 == sp.Union(sp.Interval(0, 2), sp.Interval(10, 12)), f"h ≥ 5 sur [0 ; 12] : {S6}")
cands6 = [sp.Union(sp.Interval(0, 2), sp.Interval(10, 12)), sp.Interval(2, 10), sp.Interval(0, 2),
          sp.Union(sp.Interval(0, 4), sp.Interval(8, 12))]
V.cle(Q["x6"], [S6 == c for c in cands6])
S7 = ensemble_positif(h - 5, t, 0, 24)
V.ok(S7 == sp.Union(sp.Interval(0, 2), sp.Interval(10, 14), sp.Interval(22, 24)), f"h ≥ 5 sur [0 ; 24] : {S7}")
V.ok(S7.measure == 8, f"durée totale {S7.measure} h")
V.saisies(Q["x7"], 8)
maxs = [k for k in range(1, 25) if h.subs(t, k) == 6]
vA = zero(h.subs(t, t + 12) - h)
vB = maxs[0] == 12
vC = h.subs(t, 3) == 4
vD = sp.maximum(h, t, sp.Interval(0, 24)) > 6
vE = dh.subs(t, 6) != 0
fdh = sp.lambdify(t, sp.Abs(dh), "math")
V.ok(dh.subs(t, 6) == 0 and abs(dh.subs(t, 3)) == pi / 3 and max(fdh(i / 1000) for i in range(12001)) <= float(pi / 3) + 1e-12,
     "h'(6) = 0 ; |h'| maximal (π/3) en t = 3")
V.cle(Q["x8"], [vA, vB, vC, vD, vE])
V.ok(all(sp.simplify(pgf(e).subs(x, t) - h) == 0 for nom in ("x5_corrige", "x6_corrige") for e, _ in COURBES[nom]), "figures x5 et x6 : courbe de h")
V.ok(all(h.subs(t, a) == b for a, b in POINTS["x6"]), "figure x6 : points (2 ; 5) et (10 ; 5)")
V.ok(r"\pnt[otGreenDark]{6}{2}" in FIG["x5_corrige"], "figure x5 : minimum (6 ; 2)")
V.ok("otGreen" not in FIG["ex_contexte"], "figure du contexte : aucune réponse")

V.fin()
