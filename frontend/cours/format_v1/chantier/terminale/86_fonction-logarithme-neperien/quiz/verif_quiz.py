# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Fonction logarithme népérien » (notion 86) : 3 quiz de 5 questions + épreuve de synthèse.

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
x = sp.symbols("x", positive=True)
xr = sp.symbols("xr", real=True)
oo, E, ln = sp.oo, sp.E, sp.log


def pgf(e):
    return sp.sympify(e.replace("^", "**"), locals={"x": x, "ln": sp.log, "exp": sp.exp})


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — e^x = 7")
V.ok(sp.solveset(sp.Eq(sp.exp(xr), 7), xr, sp.S.Reals) == sp.FiniteSet(ln(7)), "S = {ln 7}")
V.saisies(Q["a1"], ln(7))
V.ok(abs(POINTS["a1"][0] - math.log(7)) < 1e-12 and pgf(COURBES["a1_corrige"][0][0]) == sp.exp(x), "figure a1 : point (ln 7 ; 7) sur la courbe de exp")

V.titre("a2 — ln(a + b) ≠ ln a + ln b")
V.ok(ln(1 + 1) != ln(1) + ln(1), "contre-exemple a = b = 1")
V.vf(Q["a2"], False)

V.titre("a3 — écritures avec ln 2")
gauche = [ln(8), ln(sp.Rational(1, 4)), ln(sp.sqrt(2)), ln(12) - ln(3)]
droite = [3 * ln(2), -2 * ln(2), ln(2) / 2, 2 * ln(2)]
V.ok(all(sp.simplify(sp.expand_log(g, force=True) - d) == 0 for g, d in zip(gauche, droite)), "chaque égalité est juste")
V.ok(len({sp.nsimplify(float(d / ln(2))) for d in droite}) == 4, "les quatre valeurs de droite sont distinctes")

V.titre("a4 — e^{2 ln 3}")
V.ok(sp.simplify(sp.exp(2 * ln(3))) == 9, "e^{2 ln 3} = 9")
V.saisies(Q["a4"], 9)

V.titre("a5 — égalités pour x > 0")
verites = [sp.simplify(sp.expand_log(ln(x ** 2), force=True) - 2 * ln(x)) == 0,
           sp.simplify(ln(sp.exp(3 * x)) - 3 * x) == 0,
           sp.simplify(sp.expand_log(ln(x / E), force=True) - (ln(x) - 1)) == 0,
           sp.simplify(sp.expand_log(ln(2 * x), force=True) - 2 * ln(x)) == 0,
           sp.simplify(ln(x) ** 2 - 2 * ln(x)) == 0]
V.cle(Q["a5"], verites)
V.ok((ln(2 * x) - 2 * ln(x)).subs(x, 1) != 0 and (ln(x) ** 2 - 2 * ln(x)).subs(x, E) != 0, "contre-exemples x = 1 et x = e (explication)")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — (ln(x² + 3))'")
d1 = sp.diff(ln(xr ** 2 + 3), xr)
cands = [2 * xr / (xr ** 2 + 3), 1 / (xr ** 2 + 3), 1 / (2 * xr), 2 * xr * ln(xr ** 2 + 3)]
V.cle(Q["b1"], [sp.simplify(d1 - c) == 0 for c in cands])

V.titre("b2 — ln x < 0 sur ]0 ; 1[")
V.ok(sp.solveset(ln(xr) < 0, xr, sp.Interval.open(0, oo)) == sp.Interval.open(0, 1), "ln x < 0 ⇔ 0 < x < 1")
V.vf(Q["b2"], True)
V.ok([d for _, d in COURBES["b2_corrige"]] == ["0.06:1", "1:5.1"] and "otGreenDark" in FIG["b2_corrige"].split("\n")[3], "figure b2 : partie ]0 ; 1[ en vert")

V.titre("b3 — lim (3 ln x + x)/x")
V.ok(sp.limit((3 * ln(x) + x) / x, x, oo) == 1, "limite 1")
V.saisies(Q["b3"], 1)

V.titre("b4 — tangente en e")
tang = ln(E) + sp.diff(ln(x), x).subs(x, E) * (x - E)
V.ok(sp.simplify(tang - x / E) == 0, "y = x/e")
cands4 = [x / E, x - 1, x / E + 1, E * x - E]
V.cle(Q["b4"], [sp.simplify(tang - c) == 0 for c in cands4])
V.ok(abs(float(pgf(COURBES["b4_corrige_tangente"][0][0]).subs(x, 1)) - 1 / math.e) < 1e-5, "figure b4 : tangente de pente 1/e par l'origine")

V.titre("b5 — limites")
lims = [sp.limit(x * ln(x), x, 0, "+"), sp.limit(ln(x - 1), x, 1, "+"), sp.limit(x - ln(x), x, oo), sp.limit(ln(1 + xr) / xr, xr, 0)]
V.ok(lims == [0, -oo, oo, 1], f"limites : {lims}")
V.ok(Q["b5"]["droite"] == [r"$0$", r"$-\infty$", r"$+\infty$", r"$1$"], "associations gauche ↔ droite conformes au calcul")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — ln(3x - 2) = ln(x + 4)")
sol = [s for s in sp.solve(sp.Eq(3 * xr - 2, xr + 4), xr) if 3 * s - 2 > 0 and s + 4 > 0]
V.ok(sol == [3], f"S = {sol}")
V.saisies(Q["c1"], 3)

V.titre("c2 — ln(x - 1) < 2")
S2 = sp.solveset(ln(xr - 1) < 2, xr, sp.Interval.open(1, oo))
V.ok(S2 == sp.Interval.open(1, 1 + E ** 2), f"S = {S2}")
cands2 = [sp.Interval.open(1, 1 + E ** 2), sp.Interval.open(-oo, 1 + E ** 2), sp.Interval.open(1, 3), sp.Interval.open(1 + E ** 2, oo)]
V.cle(Q["c2"], [S2 == c for c in cands2])
V.ok(abs(POINTS["c2"] - (1 + math.e ** 2)) < 1e-12, "figure c2 : borne 1 + e²")

V.titre("c3 — seuil 0,85^n < 0,01")
q = math.log(0.01) / math.log(0.85)
nmin = next(m for m in range(1, 200) if 0.85 ** m < 0.01)
V.ok(abs(q - 28.3) < 0.05 and nmin == 29, f"ln 0,01 / ln 0,85 ≈ {q:.3f} ; premier rang {nmin}")
V.ok(abs(0.85 ** 28 - 0.0106) < 0.00005 and abs(0.85 ** 29 - 0.0090) < 0.00005, "contrôle 0,85^28 ≈ 0,0106 et 0,85^29 ≈ 0,0090")

V.titre("c4 — minimum de x - ln x")
g = x - ln(x)
V.ok(sp.solve(sp.diff(g, x), x) == [1] and g.subs(x, 1) == 1, "f'(1) = 0 et f(1) = 1")
V.ok(sp.minimum(g, x, sp.Interval.open(0, oo)) == 1, "minimum 1 sur ]0 ; +∞[")
V.cle(Q["c4"], [c == 1 for c in (1, 0, E - 1, -1)])
V.ok(pgf(COURBES["c4_corrige"][0][0]) == g, "figure c4 : courbe de x - ln x")

V.titre("c5 — vrai ou faux du bac")
d = x - 1 - ln(x)
vA = sp.minimum(d, x, sp.Interval.open(0, oo)) == 0
vB = sp.solveset(sp.Eq(ln(xr), -5), xr, sp.Interval.open(0, oo)) == sp.S.EmptySet
vC = all(sp.simplify(ln(v ** 2) - 2 * ln(abs(v))) == 0 for v in (-3, -sp.Rational(1, 2), 2, 7))
vD = sp.diff(ln(x), x, 2).is_positive
vE = sp.minimum(x - ln(x), x, sp.Interval.open(0, oo)) > 0
V.cle(Q["c5"], [vA, vB, vC, bool(vD), vE])
V.ok(sp.diff(ln(x), x, 2) == -1 / x ** 2, "ln'' = -1/x² < 0 (concave)")

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — f(x) = x ln x - x")
f = x * ln(x) - x
V.ok(sp.simplify(f.subs(x, E ** 2) - E ** 2) == 0, "f(e²) = e²")
V.saisies(Q["x1"], E ** 2)
fp = sp.diff(f, x)
V.ok(sp.simplify(fp - ln(x)) == 0, "f'(x) = ln x")
V.cle(Q["x2"], [sp.simplify(fp - c) == 0 for c in (ln(x), ln(x) + 1, 1 / x - 1, x * ln(x))])
V.ok(sp.solveset(sp.diff(f, x) > 0, x, sp.Interval.Lopen(0, 1)) == sp.S.EmptySet
     and sp.solveset(sp.diff(f, x) < 0, x, sp.Interval(1, oo)) == sp.S.EmptySet, "f' ≤ 0 sur ]0 ; 1], f' ≥ 0 sur [1 ; +∞[")
V.vf(Q["x3"], True)
V.ok(f.subs(x, 1) == -1 and sp.minimum(f, x, sp.Interval.open(0, oo)) == -1, "minimum f(1) = -1")
V.saisies(Q["x4"], -1)
V.ok(sp.limit(f, x, 0, "+") == 0, "limite 0 en 0+")
V.cle(Q["x5"], [c == 0 for c in (0, -oo, -1, oo)])
V.ok(sp.limit(f, x, oo) == oo and sp.simplify(f - x * (ln(x) - 1)) == 0, "f(x) = x(ln x - 1) → +∞")
S7 = sp.solveset(sp.Eq(f, 0), x, sp.Interval.open(0, oo))
V.ok(S7 == sp.FiniteSet(E), f"f(x) = 0 : {S7}")
V.saisies(Q["x7"], E)
tg = f.subs(x, E) + fp.subs(x, E) * (x - E)
nb = lambda k: len([r for r in (POINTS["x8"] if k == -0.5 else []) if abs(r * math.log(r) - r - k) < 1e-9])
vA = sp.solveset(f < 0, x, sp.Interval.open(0, E)) == sp.Interval.open(0, E)
vB = sp.simplify(tg - (x - E)) == 0
vC = False   # en 1 : minimum (f' change de signe de - à +)
vD = sp.minimum(f, x, sp.Interval.open(0, oo)) <= -2
racines = [sp.nsolve(f + sp.Rational(1, 2), x, a) for a in (0.2, 2.1)]
vE = len({round(float(r), 9) for r in racines}) == 2 and sp.minimum(f, x, sp.Interval.open(0, oo)) < -sp.Rational(1, 2)
V.ok(all(abs(float(r) - p) < 1e-8 for r, p in zip(racines, POINTS["x8"])), f"f(x) = -0,5 : x ≈ {float(racines[0]):.4f} et {float(racines[1]):.4f} (points de la figure)")
V.cle(Q["x8"], [vA, vB, vC, vD, vE])
V.ok(all(pgf(e) == f for nom in ("x4_corrige", "x8_corrige") for e, _ in COURBES[nom]), "figures x4 et x8 : courbe de f")
V.ok(abs(float(pgf(COURBES["x8_corrige_tangente"][0][0]).subs(x, 3)) - (3 - math.e)) < 1e-5, "figure x8 : tangente y = x - e")

V.fin()
