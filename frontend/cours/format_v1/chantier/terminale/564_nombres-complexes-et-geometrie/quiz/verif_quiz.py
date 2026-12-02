# -*- coding: utf-8 -*-
"""Vérifications du quiz « Nombres complexes et géométrie » (notion 564).

Calcul exact sympy (I, pi) ; nombres LaTeX des choix relus et comparés ; ensembles de points testés par
balayage d'une grille de points ; transformations testées sur plusieurs points.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp
from sympy import I, pi, sqrt, exp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
R = sp.Rational
z = sp.Symbol("z")


def cx(tex):
    s = tex.strip().strip("$")
    for a, b in ((r"\left", ""), (r"\right", ""), (r"\,", ""), (r"\mathrm{e}", "E"), (r"\mathrm{i}", "I"), (r"\pi", "pi"), (" ", "")):
        s = s.replace(a, b)
    s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"E\^\{([^{}]*)\}", r"exp(\1)", s)
    s = s.replace("^", "**").replace("{", "(").replace("}", ")")
    for _ in range(2):
        s = re.sub(r"(\d|\)|I|pi)(sqrt|I|exp|pi|\(|z)", r"\1*\2", s)
    return sp.sympify(s, locals={"I": I, "pi": pi, "E": sp.E, "z": z})


def egal(a, b):
    return sp.simplify(sp.expand_complex(a - b)) == 0


GRILLE = [complex(x / 4, y / 4) for x in range(-24, 25) for y in range(-24, 25)]

V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — milieu")
a, b = 2 - I, -4 + 3 * I
V.cle(Q["a1"], [egal(cx(c), (a + b) / 2) for c in Q["a1"]["choix"]])

V.titre("a2 — distance")
V.vf(Q["a2"], sp.Abs((4 + 5 * I) - (1 + I)) == 5)

V.titre("a3 — cercle")
ok = all((abs(abs(2 * w + 4 - 6j) - 10) < 1e-9) == (abs(abs(w - (-2 + 3j)) - 5) < 1e-9) for w in GRILLE)
V.ok(ok, "|2z + 4 - 6i| = 10 ⟺ |z - (-2 + 3i)| = 5 (balayage)")
V.saisies(Q["a3"], 5)

V.titre("a4 — ensembles")
import cmath
import math
tests = [
    (lambda w: abs(abs(w - 2j) - 3) < 1e-9, lambda w: abs(math.hypot(w.real, w.imag - 2) - 3) < 1e-9),
    (lambda w: abs(abs(w + 1) - abs(w - 3)) < 1e-9, lambda w: abs(w.real - 1) < 1e-9),
    (lambda w: w != 1 and abs(cmath.phase(w - 1) - math.pi / 2) < 1e-9, lambda w: abs(w.real - 1) < 1e-9 and w.imag > 0),
    (lambda w: abs(w - 1 + 1j) <= 2 + 1e-12, lambda w: math.hypot(w.real - 1, w.imag + 1) <= 2 + 1e-12),
]
for k, (cond, ens) in enumerate(tests):
    V.ok(all(cond(w) == ens(w) for w in GRILLE), f"a4 : condition {k + 1} = ensemble associé (balayage)")

V.titre("a5 — parallélogramme")
A, B, C = 1, 3 + I, 2 + 4 * I
D = A + C - B
V.ok(D == 3 * I and egal(B - A, C - D), "D(3i) : AB = DC")
V.ok({k: complex(v) for k, v in POINTS["a5"].items()} == {"A": 1, "B": 3 + 1j, "C": 2 + 4j, "D": 3j}, "figure a5")
V.cle(Q["a5"], [True, D == 3 * I,
                all((abs(abs(w + 2 - 1j) - 1) < 1e-9) == (abs(abs(w - (2 - 1j)) - 1) < 1e-9) for w in GRILLE),
                False,
                all((abs(abs(w - 1j) - abs(w + 1j)) < 1e-9) == (abs(w.imag) < 1e-9) for w in GRILLE)])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2 — interprétations")
V.cle(Q["b1"], [True, False, False, False])
a_, b_ = 0, 1
c_ = exp(I * pi / 3)
V.vf(Q["b2"], egal(sp.Abs(c_ - b_), 1) and egal(sp.Abs(c_ - a_), 1) and egal(sp.Abs(b_ - a_), 1))

V.titre("b3 — angle (AB, AC)")
A, B, C = 1 + I, 3 + I, -1 + 3 * I
q = sp.simplify((C - A) / (B - A))
V.ok(egal(q, -1 + I) and sp.arg(q) == 3 * pi / 4 and sp.Abs(q) == sqrt(2), f"q = {q} = √2 e^(3iπ/4)")
V.ok(sp.arg(sp.simplify((B - A) / (C - A))) == -3 * pi / 4, "quotient inversé : -3π/4")
V.saisies(Q["b3"], 3 * pi / 4)

V.titre("b4 — rectangle isocèle")
A, B, C = 1, 4 + I, 3 * I
V.ok(B - A == 3 + I and C - A == -1 + 3 * I and egal((C - A) / (B - A), I) and sp.expand((-1 + 3 * I) * (3 - I)) == 10 * I, "q = 10i/10 = i")
V.ok({k: complex(v) for k, v in POINTS["b4"].items()} == {"A": 1, "B": 4 + 1j, "C": 3j}, "figure b4")

V.titre("b5 — quotient")
A, B, C = 0, 1, 2
V.cle(Q["b5"], [True, False, True, egal((C - A) / (B - A), 2), egal(sp.Abs((exp(I * pi / 2) * 1 - 0) / 1), 1) and False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2 — translation, homothétie")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], egal(-2 * (z - 0) + 0, -2 * z))

V.titre("c3 — centre de l'homothétie")
w = sp.solve(sp.Eq(z, 3 * z - 4 + 2 * I), z)[0]
V.ok(w == 2 - I and egal((3 * z - 4 + 2 * I) - w, 3 * (z - w)), "Ω(2 - i), rapport 3")
V.saisies(Q["c3"], sp.re(w))

V.titre("c4 — écritures complexes")
transfo = [lambda t: exp(I * pi / 2) * t, lambda t: exp(I * pi) * (t - 1) + 1, lambda t: 3 * (t - I) + I, lambda t: t + 2 - I]
for f_, d in zip(transfo, Q["c4"]["droite"]):
    expr = cx(d.split("=")[1])
    V.ok(egal(sp.expand(f_(z)), expr), f"{d}")

V.titre("c5 — rotation")
f_ = lambda t: -I * t + 2 + 2 * I  # noqa: E731
wc = sp.solve(sp.Eq(z, f_(z)), z)[0]
V.ok(wc == 2 and egal(f_(z) - wc, exp(-I * pi / 2) * (z - wc)), "rotation de centre 2, d'angle -π/2")
V.cle(Q["c5"], [wc == 2, egal(f_(0), 2 + 2 * I), all(egal(sp.Abs(f_(p) - f_(q_)), sp.Abs(p - q_)) for p, q_ in ((0, 3), (I, 1 + 2 * I))),
                wc == 2 + 2 * I, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — carré par rotation")
W, A = 1 + 2 * I, 3 + 2 * I
r = lambda t: exp(-I * pi / 2) * (t - W) + W  # noqa: E731
V.ok(egal(sp.expand(r(z)), -I * z - 1 + 3 * I), "z' = -iz - 1 + 3i")
V.cle(Q["x1"], [egal(cx(c.split("=")[1]), sp.expand(r(z))) for c in Q["x1"]["choix"]])
B = sp.expand(r(A))
C = sp.expand(r(B))
D = sp.expand(r(C))
V.ok([B, C, D] == [1, -1 + 2 * I, 1 + 4 * I], f"B, C, D = {B}, {C}, {D}")
V.ok({k: complex(v) for k, v in POINTS["ex"].items()} == {"Omega": 1 + 2j, "A": 3 + 2j, "B": 1, "C": -1 + 2j, "D": 1 + 4j}, "figures : mêmes points")
V.saisies(Q["x2"], sp.re(B))
V.vf(Q["x3"], egal(C, 2 * W - A))
V.ok(sp.Abs(B - A) == 2 * sqrt(2), "AB = 2√2")
V.saisies(Q["x4"], 2 * sqrt(2))
qq = sp.simplify((D - A) / (B - A))
V.ok(egal(qq, -I) and egal(A + C, B + D) and sp.expand((-2 + 2 * I) ** 2) == -8 * I, "q = -i ; a + c = b + d")
V.cle(Q["x6"], [egal(cx(c), (A + C) / 2) for c in Q["x6"]["choix"]])
dist = [sp.Abs(P - W) for P in (A, B, C, D)]
V.cle(Q["x7"], [all(d_ == 2 for d_ in dist), all(egal(sp.Abs(P - (1 + 2 * I)), 2) for P in (A, B, C, D)),
                all(egal(r(r(p)), 2 * W - p) for p in (0, I, 3 - I)), egal(r(W), 0), egal(sp.im((B - W) / (A - W)), 0)])
V.saisies(Q["x8"], sp.Abs(B - A) ** 2)

V.fin()
