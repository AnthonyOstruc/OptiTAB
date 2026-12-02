# -*- coding: utf-8 -*-
"""Vérifications du quiz « Nombres complexes : module, argument et forme exponentielle » (notion 563).

Calcul exact sympy (I, pi) ; les nombres écrits en LaTeX dans les choix sont relus (forme algébrique,
trigonométrique ou exponentielle) et comparés aux calculs.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp
from sympy import I, pi, sqrt, exp, cos, sin

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
j = exp(2 * I * pi / 3)


def cx(tex):
    """Complexe écrit en LaTeX simple (i, \\sqrt, \\frac, \\pi, e^{i…}, \\cos, \\sin, \\left/\\right)."""
    s = tex.strip().strip("$")
    for a, b in ((r"\left", ""), (r"\right", ""), (r"\,", ""), (r"\mathrm{e}", "E"), (r"\mathrm{i}", "I"), (r"\pi", "pi"),
                 (r"\cos", "cos"), (r"\sin", "sin"), (" ", "")):
        s = s.replace(a, b)
    s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"E\^\{([^{}]*)\}", r"exp(\1)", s)
    s = re.sub(r"(cos|sin)((?:pi|\d)[^+\-)]*)", r"\1(\2)", s)        # \cos\pi -> cos(pi)
    s = s.replace("j^2", "j**2").replace("^", "**").replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d|\)|I|pi)(sqrt|I|exp|pi|cos|sin|\(|j)", r"\1*\2", s)
    s = re.sub(r"(\d|\)|I|pi)(sqrt|I|exp|pi|cos|sin|\(|j)", r"\1*\2", s)
    return sp.sympify(s, locals={"I": I, "pi": pi, "E": sp.E, "j": j})


def egal(a, b):
    return sp.simplify(sp.expand_complex(a - b)) == 0


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — module")
V.cle(Q["a1"], [egal(cx(c), sp.Abs(5 - 12 * I)) for c in Q["a1"]["choix"]])

V.titre("a2 — module d'une puissance")
V.vf(Q["a2"], sp.Abs(sp.expand((2 - I) ** 4)) == 25)

V.titre("a3 — argument de -√3 - i")
z = -sqrt(3) - I
V.ok(sp.Abs(z) == 2 and sp.arg(z) == -5 * pi / 6, f"|z| = {sp.Abs(z)}, arg = {sp.arg(z)}")
V.ok(abs(POINTS["a3"][0] - 2) < 1e-12 and abs(POINTS["a3"][1] + 5 * float(pi) / 6) < 1e-12, "figure a3 : r = 2, θ = -5π/6")
V.saisies(Q["a3"], -5 * pi / 6)

V.titre("a4 — formes trigonométriques")
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    V.ok(egal(cx(g), cx(d)), f"{g} = {d}")

V.titre("a5 — module et argument")
w = R = sp.Rational
zz = sp.Symbol("x", real=True) + I * sp.Symbol("y", real=True)
forme = -3 * (cos(pi / 4) + I * sin(pi / 4))
V.ok(egal(forme, 3 * (cos(5 * pi / 4) + I * sin(5 * pi / 4))), "-3(cos π/4 + i sin π/4) = 3(cos 5π/4 + i sin 5π/4)")
V.cle(Q["a5"], [sp.Abs(R(5, 13) + R(12, 13) * I) == 1,
                all(egal(sp.arg(sp.conjugate(c)), -sp.arg(c)) for c in (1 + I, -2 + 3 * I, 4 - 5 * I)),
                False, sp.arg(-2) == pi, sp.Abs(1) == sp.Abs(-1) and 1 == -1])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — e^(iπ) e^(iπ/2)")
p = exp(I * pi) * exp(I * pi / 2)
V.cle(Q["b1"], [egal(cx(c), p) for c in Q["b1"]["choix"]])

V.titre("b2 — formule d'Euler pour sin")
th = sp.Symbol("theta", real=True)
V.vf(Q["b2"], egal((exp(I * th) - exp(-I * th)) / 2, sin(th)))
V.ok(egal((exp(I * th) - exp(-I * th)) / (2 * I), sin(th)), "la bonne formule divise par 2i")

V.titre("b3 — (√3 + i)^6")
b3 = sp.expand((sqrt(3) + I) ** 6)
V.ok(b3 == -64 and sp.Abs(sqrt(3) + I) == 2 and sp.arg(sqrt(3) + I) == pi / 6, "(√3 + i)^6 = -64 ; 2 e^(iπ/6)")
V.saisies(Q["b3"], b3)

V.titre("b4 — linéarisation de sin²")
V.ok(egal(((exp(I * th) - exp(-I * th)) / (2 * I)) ** 2, (exp(2 * I * th) - 2 + exp(-2 * I * th)) / (-4)), "étape 2")
V.ok(egal(sin(th) ** 2, (1 - cos(2 * th)) / 2), "sin² = (1 - cos 2θ)/2")

V.titre("b5 — quotient")
zb = (1 + I) / (sqrt(3) + I)
V.ok(sp.simplify(sp.Abs(zb) - sqrt(2) / 2) == 0 and sp.simplify(sp.arg(sp.nsimplify(zb)) - pi / 12) == 0
     or abs(complex(zb) - complex(sqrt(2) / 2 * exp(I * pi / 12))) < 1e-12, "z = (√2/2) e^(iπ/12)")
z12 = sp.nsimplify(sp.expand_complex(zb ** 12))
V.ok(sp.simplify(z12 + R(1, 64)) == 0, f"z^12 = {z12}")
V.cle(Q["b5"], [sp.simplify(sp.Abs(zb) - sqrt(2) / 2) == 0, abs(complex(zb) - complex(sqrt(2) / 2 * exp(I * pi / 12))) < 1e-12,
                abs(complex(zb) - complex(sp.Abs(zb) * exp(5 * I * pi / 12))) < 1e-12, sp.simplify(z12 + R(1, 64)) == 0,
                sp.simplify(z12 - R(1, 64)) == 0])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — z^6 = 1")
zs = sp.Symbol("z")
V.cle(Q["c1"], [int(re.search(r"\d+", c).group()) == len(sp.solve(zs ** 6 - 1, zs)) for c in Q["c1"]["choix"]])

V.titre("c2 — racine cinquième")
V.vf(Q["c2"], egal(exp(2 * I * pi / 5) ** 5, 1))

V.titre("c3 — côté du carré")
U4 = [exp(2 * I * pi * k / 4) for k in range(4)]
cote = sp.Abs(sp.expand_complex(U4[1] - U4[0]))
V.ok(cote == sqrt(2) and egal(2 * sin(pi / 4), sqrt(2)), "côté √2 = 2 sin(π/4)")
V.ok(all(abs(complex(a) - b) < 1e-12 for a, b in zip(U4, POINTS["c3"])), "figure c3 : U4")
V.saisies(Q["c3"], sqrt(2))

V.titre("c4 — le nombre j")
vals = [1 + j + j ** 2, j ** 3, sp.conjugate(j), sp.Abs(sp.expand_complex(j - 1))]
V.ok(all(egal(v, cx(d)) for v, d in zip(vals, Q["c4"]["droite"])), "0 ; 1 ; j² ; √3")
V.ok(all(abs(complex(exp(2 * I * pi * k / 3)) - b) < 1e-12 for k, b in enumerate(POINTS["c4"])), "figure c4 : 1, j, j²")

V.titre("c5 — racines de l'unité")
w7 = exp(2 * I * pi / 7)
V.cle(Q["c5"], [abs(complex(sum(w7 ** k for k in range(7)))) < 1e-12,
                set(sp.solve(zs ** 4 - 16, zs)) == {2, -2, 2 * I, -2 * I},
                egal(exp(I * pi / 4) ** 4, 1), True, len(sp.solve(zs ** 5 - 1, zs)) == 1])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — z³ = 8i")
V.cle(Q["x1"], [egal(cx(c), 8 * I) and "\\mathrm{i}\\," not in c for c in Q["x1"]["choix"]])
sols = sp.solve(zs ** 3 - 8 * I, zs)
V.ok(len(sols) == 3 and all(sp.Abs(s) == 2 for s in sols), "3 solutions de module 2")
V.saisies(Q["x2"], 2)
z0, z1, z2 = 2 * exp(I * pi / 6), 2 * exp(5 * I * pi / 6), 2 * exp(3 * I * pi / 2)
V.vf(Q["x3"], egal(z0 ** 3, 8 * I))
V.ok({sp.nsimplify(sp.expand_complex(s)) for s in (z0, z1, z2)} == {sp.nsimplify(s) for s in sols}, "les 3 solutions de x4 sont celles de sympy")
for g, d in zip(Q["x5"]["gauche"], Q["x5"]["droite"]):
    val = z0 * z1 if "times" in g else cx(g.split("=")[1])
    V.ok(egal(val, cx(d)), f"{g} → {d}")
V.ok(all(abs(complex(a) - b) < 1e-12 for a, b in zip((z0, z1, z2), POINTS["ex"])), "figure : z0, z1, z2")
AB = sp.Abs(sp.expand_complex(z1 - z0))
cotes = [sp.simplify(sp.Abs(sp.expand_complex(a - b))) for a, b in ((z1, z0), (z2, z0), (z2, z1))]
V.ok(AB == 2 * sqrt(3) and all(c == 2 * sqrt(3) for c in cotes), "triangle équilatéral de côté 2√3")
V.saisies(Q["x6"], 2 * sqrt(3))
V.cle(Q["x7"], [egal(cx(c), z0 + z1 + z2) for c in Q["x7"]["choix"]])
V.cle(Q["x8"], [all(c == 2 * sqrt(3) for c in cotes) and egal((z0 + z1 + z2) / 3, 0),
                egal(z1, z0 * exp(2 * I * pi / 3)), egal(sp.conjugate(z0) ** 3, 8 * I),
                egal(z0 ** 6, -64), sp.arg(sp.expand_complex(z2)) == 3 * pi / 2])
V.ok(sp.arg(sp.expand_complex(z2)) == -pi / 2, "argument principal de z2 : -π/2")

V.fin()
