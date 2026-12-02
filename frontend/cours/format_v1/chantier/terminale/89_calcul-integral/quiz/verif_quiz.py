# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Calcul intégral » (notion 89) : 3 quiz de 5 questions + épreuve de synthèse.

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
n = sp.symbols("n", integer=True, nonnegative=True)
E, pi, oo = sp.E, sp.pi, sp.oo
I = sp.integrate


def eg(a, b):
    return sp.simplify(a - b) == 0


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — aire sous la ligne brisée")
f1 = sp.Piecewise((2, x <= 2), (4 - x, True))
V.ok(POINTS["a1"] == [(0, 2), (2, 2), (4, 0)], "figure : sommets (0 ; 2), (2 ; 2), (4 ; 0)")
V.ok(I(f1, (x, 0, 4)) == 6, "∫_0^4 f = 6")
V.saisies(Q["a1"], 6)
V.ok("otGreen" not in FIG["a1_enonce"], "énoncé a1 sans réponse")

V.titre("a2 — ∫_0^2 (3x² - 1)")
val = I(3 * x ** 2 - 1, (x, 0, 2))
V.cle(Q["a2"], [val == c for c in (6, 10, 12, 8)])

V.titre("a3 — associer intégrales et valeurs")
vals = [I(1 / sp.sqrt(x), (x, 1, 4)), I(sp.cos(x), (x, 0, pi / 2)), I(sp.exp(2 * x), (x, 0, 1)), I(x ** 3, (x, 0, 1))]
attendu = [sp.Integer(2), sp.Integer(1), (E ** 2 - 1) / 2, sp.Rational(1, 4)]
V.ok(all(eg(v, a) for v, a in zip(vals, attendu)), f"valeurs {vals}")
V.ok(len({sp.nsimplify(float(a)) for a in attendu}) == 4, "quatre valeurs distinctes")
V.ok(Q["a3"]["droite"] == [r"$2$", r"$1$", r"$\dfrac{e^{2} - 1}{2}$", r"$\dfrac{1}{4}$"], "droite dans l'ordre des intégrales")

V.titre("a4 — Chasles")
V.vf(Q["a4"], 5 - 2 == 3)

V.titre("a5 — encadrement de ∫_0^1 e^{x²}")
Iv = sp.Integral(sp.exp(x ** 2), (x, 0, 1)).evalf(30)
V.ok(abs(Iv - sp.Float("1.46265174590718")) < 1e-12, f"I ≈ {float(Iv):.6f}")
V.ok(I(1 + x ** 2, (x, 0, 1)) == sp.Rational(4, 3), "∫ (1 + x²) = 4/3")
V.cle(Q["a5"], [Iv >= 1, Iv <= E, Iv >= sp.Rational(4, 3), Iv <= 1, abs(Iv - (E - 1)) < 1e-9])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — ∫_{-2}^{2} x³")
V.cle(Q["b1"], [I(x ** 3, (x, -2, 2)) == c for c in (0, 8, 4, 16)])
V.ok(I(x ** 3, (x, 0, 2)) == 4 and I(sp.Abs(x ** 3), (x, -2, 2)) == 8, "aires +4 et -4 (aire totale 8)")

V.titre("b2 — valeur moyenne de 3x² sur [0 ; 2]")
mu = I(3 * x ** 2, (x, 0, 2)) / 2
V.ok(mu == 4, "μ = 4")
V.saisies(Q["b2"], 4)

V.titre("b3 — aire entre 2x et x²")
V.ok(sp.solveset(2 * x - x ** 2 < 0, x, sp.Interval(0, 2)) == sp.S.EmptySet, "2x ≥ x² sur [0 ; 2]")
A = I(2 * x - x ** 2, (x, 0, 2))
V.cle(Q["b3"], [A == c for c in (sp.Rational(4, 3), -sp.Rational(4, 3), sp.Rational(8, 3), 4)])
V.ok("otGreen" not in FIG["b3_enonce"], "énoncé b3 sans réponse")

V.titre("b4 — ∫_0^π x sin x par parties")
V.ok(I(x * sp.sin(x), (x, 0, pi)) == pi, "valeur π")
V.ok((-x * sp.cos(x)).subs(x, pi) - (-x * sp.cos(x)).subs(x, 0) == pi and I(sp.cos(x), (x, 0, pi)) == 0, "étapes : [−x cos x] = π et ∫ cos = 0")

V.titre("b5 — ∫_1^e x ln x")
val5 = I(x * sp.log(x), (x, 1, E))
V.ok(eg(val5, (E ** 2 + 1) / 4), f"valeur (e² + 1)/4 : {sp.simplify(val5)}")
V.saisies(Q["b5"], (E ** 2 + 1) / 4)

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — F' pour F(x) = ∫_2^x √(1 + t³)")
F = sp.Integral(sp.sqrt(1 + t ** 3), (t, 2, x))
V.ok(eg(sp.diff(F, x), sp.sqrt(1 + x ** 3)), "F'(x) = √(1 + x³)")
V.vf(Q["c1"], True)

V.titre("c2 — rectangles à gauche, x² sur [0 ; 1], n = 4")
g = sum(sp.Rational(1, 4) * (sp.Rational(k, 4)) ** 2 for k in range(4))
d = sum(sp.Rational(1, 4) * (sp.Rational(k, 4)) ** 2 for k in range(1, 5))
V.ok(g == sp.Rational(7, 32) and float(g) == 0.21875 and float(d) == 0.46875, f"gauche {float(g)}, droite {float(d)}")
V.cle(Q["c2"], [abs(float(g) - c) < 1e-12 for c in (0.21875, 0.46875, 1 / 3, 0.25)])

V.titre("c3 — minimum de F(x) = ∫_0^x (t - 1)e^t")
Fx = I((t - 1) * sp.exp(t), (t, 0, x))
V.ok(eg(sp.diff(Fx, x), (x - 1) * sp.exp(x)), "F'(x) = (x - 1)e^x")
V.ok(eg(Fx.subs(x, 1), 2 - E), "F(1) = 2 - e")
V.ok(sp.solveset(sp.diff(Fx, x) < 0, x, sp.Interval(0, oo)) == sp.Interval.Ropen(0, 1), "F' < 0 sur [0 ; 1[")
V.cle(Q["c3"], [True, False, False, False])

V.titre("c4 — rectangles pour 1/x sur [1 ; 2]")
gg = sp.Rational(1, 2) * (1 + sp.Rational(2, 3))
dd = sp.Rational(1, 2) * (sp.Rational(2, 3) + sp.Rational(1, 2))
V.ok(gg == sp.Rational(5, 6) and dd == sp.Rational(7, 12), "gauche 5/6, droite 7/12")
V.ok(dd <= sp.log(2) <= gg, "7/12 ≤ ln 2 ≤ 5/6")
V.cle(Q["c4"], [gg == sp.Rational(5, 6), gg >= sp.log(2), dd <= sp.log(2) <= gg, dd >= sp.log(2)])

V.titre("c5 — lim ∫_0^x t e^{-t²}")
G = I(t * sp.exp(-t ** 2), (t, 0, x))
V.ok(eg(G, sp.Rational(1, 2) - sp.exp(-x ** 2) / 2), "G(x) = 1/2 - e^{-x²}/2")
V.ok(sp.limit(G, x, oo) == sp.Rational(1, 2), "limite 1/2")
V.saisies(Q["c5"], sp.Rational(1, 2))

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — I_n = ∫_0^1 x^n e^{-x}")
In = [I(x ** k * sp.exp(-x), (x, 0, 1)) for k in range(12)]
V.ok(eg(In[0], 1 - 1 / E), "I_0 = 1 - 1/e")
V.saisies(Q["x1"], 1 - 1 / E)
V.ok(all(v > 0 for v in In), "I_n > 0 (n ≤ 11)")
V.vf(Q["x2"], True)
V.ok(all(eg(In[k + 1], (k + 1) * In[k] - 1 / E) for k in range(11)), "I_{n+1} = (n + 1) I_n - 1/e (n ≤ 10)")
V.ok(eg(In[1], 1 - 2 / E), "I_1 = 1 - 2/e")
V.saisies(Q["x4"], 1 - 2 / E)
V.ok(all(In[k + 1] < In[k] for k in range(11)), "(I_n) décroissante")
V.vf(Q["x5"], True)
enc = all(1 / (E * (k + 1)) <= In[k] <= sp.Rational(1, k + 1) for k in range(12))
V.ok(enc, "1/(e(n+1)) ≤ I_n ≤ 1/(n+1) (n ≤ 11)")
fauxB = all(sp.Rational(1, k + 1) <= In[k] for k in range(12))
fauxC = all(eg(In[k], sp.Rational(1, k + 1)) for k in range(12))
fauxD = all(1 / E <= In[k] <= 1 for k in range(12))
V.cle(Q["x6"], [enc, fauxB, fauxC, fauxD])
V.ok(float(In[11]) < 0.09, f"I_11 ≈ {float(In[11]):.4f} (vers 0)")
V.saisies(Q["x7"], 0)
vA = eg(In[2], 2 - 5 / E)
# (n + 1) I_n - 1/e = I_{n+1} (relation) et I_{n+1} -> 0 (encadrement) : la limite de (n + 1) I_n est 1/e
vC = all(eg((k + 1) * In[k] - 1 / E, In[k + 1]) for k in range(11)) and enc
V.cle(Q["x8"], [vA, all(v > 0 for v in In), vC, all(In[k + 1] > In[k] for k in range(11)), eg(In[1], sp.Rational(1, 2))])
V.ok(all(sp.sympify(e.replace("^", "**"), locals={"x": x, "exp": sp.exp}) in (sp.exp(-x), x * sp.exp(-x), x ** 3 * sp.exp(-x))
         for e, _ in COURBES["x5_corrige"]), "figure x5 : courbes de e^{-x}, x e^{-x}, x³ e^{-x}")

V.fin()
