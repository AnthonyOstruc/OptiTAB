# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Limites des fonctions » (notion 82), 3 quiz de 5 questions.

    python verif_quiz.py

Chaque bonne réponse est recalculée, chaque distracteur est vérifié faux, les clés
correspondent au calcul, les exemples de saisie ont la valeur attendue, et les courbes
dessinées sont bien celles des fonctions de l'énoncé.
"""
import math
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, COURBES = V.Q, V.FIG, V.FIGM.COURBES
x = sp.symbols("x", real=True)
oo = sp.oo


def L(expr, a, dir="+-"):
    return sp.limit(expr, x, a, dir=dir) if dir != "+-" else sp.limit(expr, x, a)


def pgf(expr_pgf):
    """Expression pgfplots -> sympy (exp, sin, ^)."""
    return sp.sympify(expr_pgf.replace("^", "**"), locals={"x": x, "exp": sp.exp, "sin": sp.sin})


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- q01
V.titre("q01 — lecture de la limite en +oo de (x-1)/(x-3)")
f1 = (x - 1) / (x - 3)
V.ok(L(f1, oo) == 1 and L(f1, -oo) == 1, "asymptote horizontale y = 1")
V.ok(L(f1, 3, "+") == oo and L(f1, 3, "-") == -oo, "asymptote verticale x = 3")
V.ok(all(sp.simplify(pgf(e) - f1) == 0 for e in COURBES["q01_enonce"]), "courbe tracée = (x-1)/(x-3)")
V.cle(Q["q01"], [ch == r"$1$" for ch in Q["q01"]["choix"]])
V.ok(r"$3$" in Q["q01"]["choix"], "distracteur 3 = abscisse de l'asymptote verticale")
V.ok("otGreenDark" not in FIG["q01_enonce"] and "dash pattern" not in FIG["q01_enonce"], "énoncé sans asymptote tracée")

# ---------------------------------------------------------------- q02
V.titre("q02 — limite infinie en 3 : asymptote verticale x = 3")
V.vf(Q["q02"], False)

# ---------------------------------------------------------------- q03
V.titre("q03 — (4x² - x)/(2x² + 5)")
l3 = L((4 * x ** 2 - x) / (2 * x ** 2 + 5), oo)
V.ok(l3 == 2, f"limite = {l3}")
V.saisies(Q["q03"], l3)

# ---------------------------------------------------------------- q04
V.titre("q04 — limites de référence")
verites = [L(1 / x, oo) == 0, L(1 / x, 0, "+") == oo, L(1 / x, 0, "-") == oo, L(x ** 3, -oo) == oo, L(sp.sqrt(x), oo) == oo]
V.cle(Q["q04"], verites)

# ---------------------------------------------------------------- q05
V.titre("q05 — (x+1)/(x-2) en 2 à gauche")
f5 = (x + 1) / (x - 2)
V.ok(L(f5, 2, "-") == -oo and L(f5, 2, "+") == oo, "à gauche -oo, à droite +oo")
V.cle(Q["q05"], [True, False, False, False])
V.ok(all(sp.simplify(pgf(e) - f5) == 0 for e in COURBES["q05_corrige"]), "courbe tracée = (x+1)/(x-2)")

# ---------------------------------------------------------------- q06
V.titre("q06 — (x² - 9)/(x - 3) en 3")
l6 = L((x ** 2 - 9) / (x - 3), 3)
V.ok(l6 == 6 and sp.factor(x ** 2 - 9) == (x - 3) * (x + 3), f"limite = {l6}, factorisation (x-3)(x+3)")
V.saisies(Q["q06"], l6)

# ---------------------------------------------------------------- q07
V.titre("q07 — e^(1/x) en -oo")
V.ok(L(sp.exp(1 / x), -oo) == 1, "limite 1")
V.cle(Q["q07"], [True, False, False, False])

# ---------------------------------------------------------------- q08
V.titre("q08 — comparaison x² + sin x")
V.ok(all(float(v ** 2 + math.sin(v)) >= v ** 2 - 1 for v in [i / 7 for i in range(-300, 300)]), "x² + sin x ≥ x² - 1 (vérifié sur une grille)")
V.ok(L(x ** 2 - 1, oo) == oo, "x² - 1 → +oo")
et = Q["q08"]["etapes"]
V.ok("\\sin x \\ge -1" in et[0] and "x^{2} - 1" in et[1] and "\\lim" in et[2] and "comparaison" in et[3], "ordre : encadrement, minoration, limite du minorant, conclusion")

# ---------------------------------------------------------------- q10
V.titre("q10 — croissances comparées")
verites = [L(sp.exp(x) / x ** 5, oo) == oo, L(x ** 3 * sp.exp(-x), oo) == 0, L(x ** 2 * sp.exp(x), -oo) == oo,
           L(x / sp.exp(x), oo) == 1, L(sp.exp(x) / x, oo) == 0]
V.cle(Q["q10"], verites)

# ---------------------------------------------------------------- q11
V.titre("q11 — associer fonctions et courbes")
attendu = {
    r"$x \mapsto \dfrac{1}{x - 1}$": 1 / (x - 1),
    r"$x \mapsto 2 + \dfrac{1}{x}$": 2 + 1 / x,
    r"$x \mapsto 1 + e^{-x}$": 1 + sp.exp(-x),
    r"$x \mapsto \dfrac{2x}{x + 1}$": 2 * x / (x + 1),
}
for g, d in zip(Q["q11"]["gauche"], Q["q11"]["droite_figures"]):
    V.ok(all(sp.simplify(pgf(e) - attendu[g]) == 0 for e in COURBES[d]), f"{d} = {attendu[g]}")
asy = {k: (L(v, oo), L(v, -oo), tuple(sorted(sp.singularities(v, x)))) for k, v in attendu.items()}
V.ok(len(set(asy.values())) == 4, f"les 4 fonctions ont des asymptotes distinctes : {list(asy.values())}")
V.ok(L(1 / (x - 1), 1, "+") == oo and L(2 + 1 / x, 0, "+") == oo and L(2 * x / (x + 1), -1, "+") == -oo, "asymptotes verticales 1, 0, -1")

# ---------------------------------------------------------------- q12
V.titre("q12 — (e^x - x)/(e^x + 2)")
f12 = (sp.exp(x) - x) / (sp.exp(x) + 2)
V.ok(L(f12, oo) == 1, "limite 1")
V.ok(sp.simplify((1 - x * sp.exp(-x)) / (1 + 2 * sp.exp(-x)) - f12) == 0, "mise en facteur de e^x")
V.saisies(Q["q12"], 1)
V.ok(all(sp.simplify(pgf(e) - f12) == 0 for e in COURBES["q12_corrige"]), "courbe tracée = (e^x - x)/(e^x + 2)")

# ---------------------------------------------------------------- q13
V.titre("q13 — sqrt(x² + x) - x")
f13 = sp.sqrt(x ** 2 + x) - x
V.ok(L(f13, oo) == sp.Rational(1, 2), "limite 1/2")
cand = [sp.Rational(1, 2), 0, oo, 1]
V.cle(Q["q13"], [c == sp.Rational(1, 2) for c in cand])

# ---------------------------------------------------------------- q14
V.titre("q14 — 2 + sin(x)/x coupe y = 2 en kπ")
f14 = 2 + sp.sin(x) / x
V.ok(L(f14, oo) == 2, "limite 2")
V.ok(all(sp.simplify(f14.subs(x, k * sp.pi) - 2) == 0 for k in range(1, 7)), "f(kπ) = 2 pour k = 1..6")
V.vf(Q["q14"], False)
V.ok(all(sp.simplify(pgf(e) - f14) == 0 for e in COURBES["q14_corrige"]), "courbe tracée = 2 + sin(x)/x (radians, otTrig)")
V.ok("otTrig" in FIG["q14_corrige"] and "deg(" not in FIG["q14_corrige"], "repère en radians, sans conversion en degrés")

# ---------------------------------------------------------------- q15
V.titre("q15 — e^((1-2x)/(x+3))")
l15 = L(sp.exp((1 - 2 * x) / (x + 3)), oo)
V.ok(sp.simplify(l15 - sp.exp(-2)) == 0, f"limite = {l15}")
V.saisies(Q["q15"], sp.exp(-2))

# ---------------------------------------------------------------- q16
V.titre("q16 — asymptotes de (3x - 1)/(x + 2)")
f16 = (3 * x - 1) / (x + 2)
V.ok(L(f16, oo) == 3 and L(f16, -oo) == 3, "y = 3")
V.ok(L(f16, -2, "+") == -oo and L(f16, -2, "-") == oo, "x = -2 (le numérateur vaut -7 en -2)")
V.cle(Q["q16"], [True, False, False, False])
V.ok(all(sp.simplify(pgf(e) - f16) == 0 for e in COURBES["q16_corrige"]), "courbe tracée = (3x-1)/(x+2)")

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — f(x) = (2x² - 1)/(x² - 4)")
fx = (2 * x ** 2 - 1) / (x ** 2 - 4)
V.ok(sorted(sp.solve(x ** 2 - 4, x)) == [-2, 2], "valeurs interdites -2 et 2")
V.cle(Q["x1"], [True, False, False, False])
V.ok(L(fx, oo) == 2 and L(fx, -oo) == 2, "limite 2 en ±oo")
V.saisies(Q["x2"], 2)
V.ok(L(fx, 2, "+") == oo and L(fx, 2, "-") == -oo, "en 2 : +oo à droite, -oo à gauche")
V.cle(Q["x3"], [True, False, False, False])
V.vf(Q["x4"], False)
V.ok((2 * x ** 2 - 1).subs(x, 2) == 7, "numérateur 7 en 2 (étape de l'ordre)")
V.ok(L(fx, -2, "-") == oo and L(fx, -2, "+") == -oo and fx.subs(x, 0) == sp.Rational(1, 4), "en -2 aussi infini ; f(0) = 1/4 (pas une asymptote)")
V.cle(Q["x6"], [True, True, True, False, False])
V.ok(sp.simplify(fx - 2 - 7 / (x ** 2 - 4)) == 0, "f(x) - 2 = 7/(x² - 4)")
V.ok(L(x ** 2 * (fx - 2), oo) == 7, "limite 7")
V.saisies(Q["x7"], 7)
V.ok(L(sp.exp(fx), oo) == sp.exp(2), "lim e^{f(x)} = e²")
V.saisies(Q["x8"], sp.exp(2))
V.ok(all(sp.simplify(pgf(e) - fx) == 0 for e in COURBES["x6_corrige"]), "figure x6 : courbe de f")

V.fin()
