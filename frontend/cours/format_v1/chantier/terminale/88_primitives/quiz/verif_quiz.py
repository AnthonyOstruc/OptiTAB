# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Primitives » (notion 88) : 3 quiz de 5 questions + épreuve de synthèse.

    python verif_quiz.py
"""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, COURBES, POINTS = V.Q, V.FIG, V.FIGM.COURBES, V.FIGM.POINTS
x = sp.symbols("x", real=True)
xp = sp.symbols("xp", positive=True)
t, q = sp.symbols("t q", real=True)
pi, E = sp.pi, sp.E


def eg(a, b):
    return sp.simplify(a - b) == 0


def primitive_de(F, f, var=x):
    return sp.simplify(sp.diff(F, var) - f) == 0


def pgf(e, var=x):
    return sp.sympify(e.replace("^", "**"), locals={"x": var, "exp": sp.exp})


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — x³ + 2x - 7 primitive de 3x² + 2")
V.vf(Q["a1"], primitive_de(x ** 3 + 2 * x - 7, 3 * x ** 2 + 2))

V.titre("a2 — primitive de x⁴")
V.cle(Q["a2"], [primitive_de(F, x ** 4) for F in (x ** 5 / 5, 4 * x ** 3, x ** 5, 5 * x ** 5)])

V.titre("a3 — tableau des primitives")
gauche = [1 / xp ** 2, 1 / sp.sqrt(xp), sp.sin(xp), 1 / xp]
droite = [-1 / xp, 2 * sp.sqrt(xp), -sp.cos(xp), sp.log(xp)]
V.ok(all(primitive_de(F, f, xp) for f, F in zip(gauche, droite)), "chaque primitive est juste (ordre gauche ↔ droite)")
V.ok(all(not primitive_de(F, f, xp) for i, f in enumerate(gauche) for j, F in enumerate(droite) if i != j), "aucune autre association n'est juste")

V.titre("a4 — primitive de 2x - 3 avec F(2) = 5")
C = sp.symbols("C")
F4 = x ** 2 - 3 * x + C
c4 = sp.solve(sp.Eq(F4.subs(x, 2), 5), C)[0]
V.ok(c4 == 7 and F4.subs({C: c4, x: 0}) == 7, f"C = {c4}, F(0) = 7")
V.saisies(Q["a4"], 7)
V.ok(eg(pgf(COURBES["a4_corrige"][0][0]), x ** 2 - 3 * x + 7) and pgf(COURBES["a4_corrige"][0][0]).subs(x, 2) == 5, "figure a4 : courbe verte = C = 7, passe par (2 ; 5)")
V.ok(all(pgf(e).subs(x, 2) != 5 for e, _ in COURBES["a4_famille"]), "figure a4 : les autres courbes de la famille ne passent pas par (2 ; 5)")

V.titre("a5 — primitives de 6x² - 4x + 1")
f5 = 6 * x ** 2 - 4 * x + 1
V.cle(Q["a5"], [primitive_de(F, f5) for F in (2 * x ** 3 - 2 * x ** 2 + x, 2 * x ** 3 - 2 * x ** 2 + x + 10, 12 * x - 4,
                                             6 * x ** 3 - 4 * x ** 2 + x, 2 * x ** 3 - 2 * x ** 2 + x - pi)])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — primitive de e^{3x}")
V.cle(Q["b1"], [primitive_de(F, sp.exp(3 * x)) for F in (sp.exp(3 * x) / 3, 3 * sp.exp(3 * x), sp.exp(3 * x), sp.exp(x) / 3)])

V.titre("b2 — x/(x² + 4)")
V.ok(primitive_de(sp.log(x ** 2 + 4) / 2, x / (x ** 2 + 4)), "une primitive est ½ ln(x² + 4)")
V.vf(Q["b2"], primitive_de(sp.log(x ** 2 + 4), x / (x ** 2 + 4)))

V.titre("b3 — formes composées")
gauche = [3 * xp ** 2 * (xp ** 3 - 1) ** 4, sp.cos(xp) * sp.exp(sp.sin(xp)), 2 * xp / (xp ** 2 + 3) ** 2, 1 / sp.sqrt(2 * xp + 1)]
droite = [(xp ** 3 - 1) ** 5 / 5, sp.exp(sp.sin(xp)), -1 / (xp ** 2 + 3), sp.sqrt(2 * xp + 1)]
V.ok(all(primitive_de(F, f, xp) for f, F in zip(gauche, droite)), "chaque primitive est juste (ordre gauche ↔ droite)")
V.ok(all(not primitive_de(F, f, xp) for i, f in enumerate(gauche) for j, F in enumerate(droite) if i != j), "aucune autre association n'est juste")

V.titre("b4 — primitive de cos(2x) avec F(0) = 1")
F = sp.sin(2 * x) / 2 + 1
V.ok(primitive_de(F, sp.cos(2 * x)) and F.subs(x, 0) == 1, "F(x) = ½ sin(2x) + 1")
V.ok(F.subs(x, pi / 4) == sp.Rational(3, 2), "F(π/4) = 3/2")
V.saisies(Q["b4"], sp.Rational(3, 2))

V.titre("b5 — primitive et intervalle")
xn = sp.symbols("xn", negative=True)
vA = primitive_de(sp.log(x - 2), 1 / (x - 2))
vB = False   # ln x n'est pas défini sur ]-∞ ; 0[
V.ok(primitive_de(sp.log(-xn), 1 / xn, xn), "sur ]-∞ ; 0[, une primitive de 1/x est ln(-x)")
vC = primitive_de(sp.sqrt(x ** 2 + 1), x / sp.sqrt(x ** 2 + 1))
vD = primitive_de(sp.exp(xp ** 2) / (2 * xp), sp.exp(xp ** 2), xp)
vE = primitive_de((2 * x + 1) ** 3 / 6, (2 * x + 1) ** 2)
V.cle(Q["b5"], [vA, vB, vC, vD, vE])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — position à partir de la vitesse")
cands = [t ** 2 + 3 * t, sp.Integer(2), t ** 2 + 3 * t + 5, 2 * t ** 2 + 3 * t]
V.cle(Q["c1"], [primitive_de(X, 2 * t + 3, t) and X.subs(t, 0) == 0 for X in cands])

V.titre("c2 — signe de f, variations de F")
f2 = pgf(COURBES["c2_enonce"][0][0])
V.ok(eg(f2, x ** 2 - 2 * x), "courbe de l'énoncé : f(x) = x² - 2x")
neg = sp.solveset(f2 <= 0, x, sp.S.Reals)
V.ok(neg == sp.Interval(0, 2), f"f ≤ 0 sur {neg}")
V.ok(sp.solveset(sp.diff(f2, x) <= 0, x, sp.S.Reals) == sp.Interval(-sp.oo, 1), "f décroissante sur ]-∞ ; 1] (piège)")
V.cle(Q["c2"], [c == neg for c in (sp.Interval(0, 2), sp.Interval(-sp.oo, 1), sp.Interval(2, sp.oo), sp.S.Reals)])
V.ok("otGreen" not in FIG["c2_enonce"] and COURBES["c2_corrige"][1][1] == "0:2", "énoncé c2 sans réponse ; corrigé : [0 ; 2] en vert")

V.titre("c3 — intégration par parties, x cos x")
u, vp = x, sp.cos(x)
v = sp.integrate(vp, x)
G = sp.integrate(sp.diff(u, x) * v, x)
V.ok(v == sp.sin(x) and eg(G, -sp.cos(x)), "v = sin x, G = -cos x")
V.ok(eg(u * v - G, x * sp.sin(x) + sp.cos(x)) and primitive_de(x * sp.sin(x) + sp.cos(x), x * sp.cos(x)), "F = x sin x + cos x")
V.ok(not primitive_de(x * sp.sin(x) - sp.cos(x), x * sp.cos(x)), "F = uv + G serait faux (erreur fréquente)")

V.titre("c4 — identification (ax + b)e^x")
a, b = sp.symbols("a b")
sol = sp.solve(sp.Poly(sp.expand((sp.diff((a * x + b) * sp.exp(x), x) - (2 * x + 1) * sp.exp(x)) / sp.exp(x)), x).coeffs(), [a, b])
V.ok(sol == {a: 2, b: -1}, f"a = 2, b = -1 : {sol}")
V.saisies(Q["c4"], -1)

V.titre("c5 — vrai ou faux")
vB = eg(x ** 2, x ** 2 + 1)
vE = primitive_de(x * x, 1)                  # f = g = 1, F = G = x
V.ok(primitive_de(x ** 3 + 5, 3 * x ** 2), "y = x³ + C vérifie y' = 3x²")
V.cle(Q["c5"], [True, vB, True, primitive_de(x ** 3, 3 * x ** 2), vE])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — coût marginal Cm(q) = 3q² - 12q + 15")
Cm = 3 * q ** 2 - 12 * q + 15
V.ok(Cm.subs(q, 2) == 3, "Cm(2) = 3")
V.saisies(Q["x1"], 3)
K = sp.symbols("K")
cands = [q ** 3 - 6 * q ** 2 + 15 * q + K, 6 * q - 12 + K, 3 * q ** 3 - 12 * q ** 2 + 15 * q + K]
V.cle(Q["x2"], [primitive_de(c, Cm, q) for c in cands] + [False])
Ct = q ** 3 - 6 * q ** 2 + 15 * q + 10
V.ok(primitive_de(Ct, Cm, q) and Ct.subs(q, 0) == 10, "C(q) = q³ - 6q² + 15q + 10")
V.ok(Ct.subs(q, 3) == 28, "C(3) = 28")
V.saisies(Q["x4"], 28)
V.ok(sp.discriminant(Cm, q) == -36 and sp.solveset(Cm <= 0, q, sp.Interval(0, 6)) == sp.S.EmptySet, "Δ = -36 < 0 : Cm > 0")
V.vf(Q["x5"], True)
qmin = sp.solve(sp.diff(Cm, q), q)
V.ok(qmin == [2] and sp.minimum(Cm, q, sp.Interval(0, 6)) == 3, "Cm minimal en q = 2 (valeur 3)")
V.cle(Q["x6"], [c == qmin[0] for c in (2, 0, 3, 6)])
V.ok(Ct.subs(q, 5) == 60 and 25 * 5 - Ct.subs(q, 5) == 65, "C(5) = 60, B(5) = 65")
V.saisies(Q["x7"], 65)
C2 = sp.diff(Ct, q, 2)
vA = sp.solveset(C2 < 0, q, sp.Interval(2, 6)) == sp.S.EmptySet
vB = C2.subs(q, 1) < 0 < C2.subs(q, 3) and C2.subs(q, 2) == 0
vC = Ct.subs(q, 6) == 100
vD = eg(Ct, Cm + 10)
V.cle(Q["x8"], [vA, vB, vC, vD])
V.ok(Ct.subs(q, 2) == 24 and POINTS["x8"] == (2, 24), "point d'inflexion (2 ; 24) (figure x8)")
V.ok(all(eg(pgf(e, q), Cm) for e, _ in COURBES["x6_corrige"]) and all(eg(pgf(e, q), Ct) for e, _ in COURBES["x8_corrige"]),
     "figures x6 et x8 : courbes de Cm et de C")

V.fin()
