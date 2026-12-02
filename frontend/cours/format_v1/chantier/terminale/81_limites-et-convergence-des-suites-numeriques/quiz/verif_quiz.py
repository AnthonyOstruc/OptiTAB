# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Suites : récurrence, limites et convergence » (notion 81).

    python verif_quiz.py

Chaque bonne réponse est recalculée, chaque distracteur est vérifié faux, les clés
(bonne / bonnes / reponse / ordre) correspondent au calcul, les exemples de saisie ont
la valeur attendue, et les points dessinés sur les figures sont les vrais termes.
"""
import math
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, TERMES = V.Q, V.FIG, V.FIGM.TERMES
n = sp.symbols("n", integer=True, positive=True)
oo = sp.oo


def lim(expr):
    return sp.limit(expr, n, oo)


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- q02
V.titre("q02 — laquelle converge vers 2")
suites = {
    "q02_a": 2 - sp.Rational(3, 2) / (n + 1),
    "q02_b": sp.Rational(35, 100) * n,
    "q02_d": 3 - 2 / (n + 1),
}
limites = {k: lim(v) for k, v in suites.items()}
V.ok(limites["q02_a"] == 2 and limites["q02_b"] == oo and limites["q02_d"] == 3, f"limites : {limites}")
c = TERMES["q02_c"]
V.ok(all(abs(u - (2.8 if k % 2 == 0 else 1.2)) < 1e-9 for k, u in c), "q02_c alterne 2,8 et 1,2 : pas de limite")
V.cle(Q["q02"], [nom == "q02_a" for nom in Q["q02"]["choix_figures"]])
for nom, expr in suites.items():
    V.ok(all(abs(u - float(expr.subs(n, k))) < 1e-9 for k, u in TERMES[nom] if k >= 1), f"{nom} : points exacts")

# ---------------------------------------------------------------- q03
V.titre("q03 — (2n²-1)/(5n²+n)")
l3 = lim((2 * n ** 2 - 1) / (5 * n ** 2 + n))
V.ok(l3 == sp.Rational(2, 5), f"limite = {l3}")
V.saisies(Q["q03"], l3)

# ---------------------------------------------------------------- q04
V.titre("q04 — 0,9^n")
V.ok(lim(sp.Rational(9, 10) ** n) == 0, "lim 0,9^n = 0")
V.cle(Q["q04"], [ch == r"$0$" for ch in Q["q04"]["choix"]])
V.ok(all(abs(u - 0.9 ** k) < 1e-9 for k, u in TERMES["q04_corrige"]), "figure : points 0,9^n")

# ---------------------------------------------------------------- q05
V.titre("q05 — formes indéterminées")
# vérification par exemples : deux couples de suites de même forme et de limites différentes => indéterminée
fi = {
    0: (lim(n - n) != lim(2 * n - n)),                       # oo - oo : 0 et +oo
    1: False,                                                 # oo + oo = +oo
    2: (lim((1 / n) * n) != lim((1 / n) * n ** 2)),           # 0 * oo : 1 et +oo
    3: (lim(n / n) != lim(n ** 2 / n)),                       # oo/oo : 1 et +oo
    4: False,                                                 # 2/oo = 0
    5: (lim((1 / n) / (1 / n)) != lim((1 / n ** 2) / (1 / n))),  # 0/0 : 1 et 0
}
V.ok(lim(n + n ** 2) == oo and lim(2 / n) == 0, "oo + oo = +oo et 2/oo = 0 (pas indéterminées)")
V.cle(Q["q05"], [fi[i] for i in range(6)])

# ---------------------------------------------------------------- q06
V.titre("q06 — sqrt(n+1) - sqrt(n)")
u6 = sp.sqrt(n + 1) - sp.sqrt(n)
V.ok(sp.simplify(u6 - 1 / (sp.sqrt(n + 1) + sp.sqrt(n))) == 0, "quantité conjuguée : 1/(√(n+1)+√n)")
V.ok(lim(u6) == 0, "limite 0")
V.ok(lim(sp.sqrt(4 * n) - sp.sqrt(n)) == oo, "contre-exemple de l'erreur fréquente : √(4n) - √n → +oo")
V.saisies(Q["q06"], 0)

# ---------------------------------------------------------------- q07
V.titre("q07 — gendarmes cos n / n")
V.ok(lim(-1 / n) == 0 and lim(1 / n) == 0, "les deux gendarmes tendent vers 0")
V.ok(all(-1 / k <= math.cos(k) / k <= 1 / k for k in range(1, 500)), "encadrement vrai pour n = 1..499")
V.cle(Q["q07"], [True, False, False, False])
V.ok(all(abs(u - math.cos(k) / k) < 1e-9 for k, u in TERMES["q07_corrige"]), "figure : points cos(n)/n")

# ---------------------------------------------------------------- q08
V.titre("q08 — comparaison u_n >= n^2")
V.ok(lim(n ** 2) == oo, "lim n² = +oo : théorème de comparaison")
V.vf(Q["q08"], True)

# ---------------------------------------------------------------- q09
V.titre("q09 — récurrence 2^n >= n + 1")
V.ok(2 ** 0 >= 0 + 1, "initialisation P(0)")
kk = sp.symbols("kk", integer=True, nonnegative=True)
V.ok(sp.simplify((2 * kk + 2) - (kk + 2) - kk) == 0, "2k + 2 - (k + 2) = k ≥ 0")
V.ok(all(2 ** m >= m + 1 for m in range(60)), "propriété vraie pour n = 0..59")
et = Q["q09"]["etapes"]
V.ok(et[0].startswith("On note") and et[1].startswith("Initialisation") and et[2].startswith("Hérédité")
     and et[3].startswith("Alors") and et[4].startswith("Conclusion"), "ordre : propriété, initialisation, hérédité, calcul, conclusion")

# ---------------------------------------------------------------- q10
V.titre("q10 — u_{n+1} = 0,5 u_n + 3")
u = [sp.Integer(5)]
for _ in range(10):
    u.append(sp.Rational(1, 2) * u[-1] + 3)
V.ok(all(u[m] == 6 - sp.Rational(1, 2) ** m for m in range(11)), "u_n = 6 - 0,5^n (vérifié pour n = 0..10)")
ell = sp.solve(sp.Eq(sp.Symbol("l"), sp.Rational(1, 2) * sp.Symbol("l") + 3))[0]
V.ok(ell == 6 and lim(6 - sp.Rational(1, 2) ** n) == 6, "équilibre ℓ = 6 et limite 6")
V.saisies(Q["q10"], 6)
V.ok(all(abs(uu - (6 - 0.5 ** m)) < 1e-9 for m, uu in TERMES["q10_corrige"]), "figure : points 6 - 0,5^n")

# ---------------------------------------------------------------- q11
V.titre("q11 — associer q et nuages")
attendu = {r"$q = 1{,}2$": 1.2, r"$q = 0{,}7$": 0.7, r"$q = -0{,}7$": -0.7, r"$q = -1{,}2$": -1.2}
for g, d in zip(Q["q11"]["gauche"], Q["q11"]["droite_figures"]):
    qv = attendu[g]
    V.ok(all(abs(uu - qv ** m) < 1e-9 for m, uu in TERMES[d]), f"{g} ↔ {d} : points q^n")
V.ok(lim(sp.Rational(6, 5) ** n) == oo and lim(sp.Rational(7, 10) ** n) == 0 and lim((-sp.Rational(7, 10)) ** n) == 0,
     "limites : 1,2^n → +oo, 0,7^n → 0, (-0,7)^n → 0")
V.ok(abs((-1.2) ** 20) > 30 and (-1.2) ** 21 < 0, "(-1,2)^n alterne et grandit : pas de limite")
V.ok(max(abs(uu) for nom in Q["q11"]["droite_figures"] for _, uu in TERMES[nom]) < 4.6, "tous les points tiennent dans le cadre")

# ---------------------------------------------------------------- q12
V.titre("q12 — croissante majorée par 5")
w = 1 - 1 / (n + 1)
V.ok(lim(w) == 1 and all((1 - 1 / (m + 2)) > (1 - 1 / (m + 1)) for m in range(50)), "contre-exemple 1 - 1/(n+1) : croissant, majoré par 5, limite 1")
V.cle(Q["q12"], [True, False, False, False])

# ---------------------------------------------------------------- q13
V.titre("q13 — u_{n+1} = sqrt(u_n + 6)")
L = sp.symbols("L", real=True)
sols = sp.solve(sp.Eq(L ** 2 - L - 6, 0), L)
V.ok(sorted(sols) == [-2, 3], f"ℓ² - ℓ - 6 = 0 : {sols}")
V.ok(sp.sqrt(3 + 6) == 3 and sp.sqrt(-2 + 6) != -2, "seule ℓ = 3 vérifie √(ℓ+6) = ℓ")
uu = 0.0
for _ in range(60):
    uu = math.sqrt(uu + 6)
V.ok(abs(uu - 3) < 1e-12, f"itération numérique depuis u0 = 0 : {uu:.12f}")
V.saisies(Q["q13"], 3)
V.ok(all(abs(b - math.sqrt(a + 6)) < 1e-12 for (_, a), (_, b) in zip(TERMES["q13"], TERMES["q13"][1:])), "figure : escalier u_{n+1} = √(u_n + 6)")
V.ok("(3,3)" not in FIG["q13_enonce"].replace(" ", "") and r"\pnt[otGreenDark]{3}{3}" in FIG["q13_corrige"], "point (3;3) au corrigé seulement")

# ---------------------------------------------------------------- q15
V.titre("q15 — algorithme de seuil 0,9^n < 0,1")
p, m = 1.0, 0
while p >= 0.1:
    p, m = 0.9 * p, m + 1
V.ok(m == 22, f"la boucle Python renvoie {m}")
V.ok(sp.Rational(9, 10) ** 21 >= sp.Rational(1, 10) and sp.Rational(9, 10) ** 22 < sp.Rational(1, 10), "0,9^21 ≥ 0,1 et 0,9^22 < 0,1 (exact)")
V.ok(abs(0.9 ** 21 - 0.109) < 0.0005 and abs(0.9 ** 22 - 0.098) < 0.0005, "valeurs approchées de l'explication")
V.saisies(Q["q15"], 22)

# ---------------------------------------------------------------- q16
V.titre("q16 — u_{n+1} = 0,8 u_n + 2, v_n = u_n - 10")
u = [sp.Integer(0)]
for _ in range(12):
    u.append(sp.Rational(4, 5) * u[-1] + 2)
formes = [10 - 10 * sp.Rational(4, 5) ** n, 10 * sp.Rational(4, 5) ** n, 2 * sp.Rational(4, 5) ** n, 10 + 10 * sp.Rational(4, 5) ** n]
V.cle(Q["q16"], [all(f.subs(n, m) == u[m] for m in range(13)) for f in formes])
V.ok(all(u[m + 1] - 10 == sp.Rational(4, 5) * (u[m] - 10) for m in range(12)), "(v_n) géométrique de raison 0,8")
V.ok(lim(formes[0]) == 10, "limite 10")
V.ok(all(abs(uu - (10 - 10 * 0.8 ** m)) < 1e-9 for m, uu in TERMES["q16_corrige"]), "figure : points 10 - 10 × 0,8^n")

# ---------------------------------------------------------------- q17
V.titre("q17 — décroissante minorée par 0 : limite pas forcément 0")
w17 = 1 + 1 / (n + 1)
V.ok(lim(w17) == 1, "contre-exemple 1 + 1/(n+1) : limite 1")
V.ok(all((1 + 1 / (m + 2)) < (1 + 1 / (m + 1)) for m in range(50)) and all(1 + 1 / (m + 1) > 0 for m in range(50)),
     "décroissante et minorée par 0")
V.vf(Q["q17"], False)
V.ok(all(abs(uu - (1 + 1 / (m + 1))) < 1e-9 for m, uu in TERMES["q17_corrige"]), "figure : points 1 + 1/(n+1)")

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — abonnés u_{n+1} = 0,85 u_n + 450, u_0 = 1 200")
uu = [sp.Integer(1200)]
for _ in range(30):
    uu.append(sp.Rational(85, 100) * uu[-1] + 450)
V.ok(uu[1] == 1470, f"u_1 = {uu[1]}")
V.saisies(Q["x1"], 1470)
V.ok(uu[1] != sp.Rational(85, 100) * uu[0], "pas géométrique (u_1 ≠ 0,85 u_0)")
V.vf(Q["x2"], False)
ell = sp.solve(sp.Eq(sp.Symbol("l"), sp.Rational(85, 100) * sp.Symbol("l") + 450))[0]
V.ok(ell == 3000, f"ℓ = {ell}")
V.saisies(Q["x3"], 3000)
V.ok(all(uu[m + 1] - 3000 == sp.Rational(85, 100) * (uu[m] - 3000) for m in range(30)), "v_{n+1} = 0,85 v_n")
V.ok(sp.Rational(85, 100) * 3000 == 2550, "0,85 × 3 000 = 2 550 (étape de l'ordre)")
formes = [3000 - 1800 * sp.Rational(85, 100) ** n, 1200 * sp.Rational(85, 100) ** n,
          3000 + 1800 * sp.Rational(85, 100) ** n, 3000 - 1200 * sp.Rational(85, 100) ** n]
V.cle(Q["x5"], [all(f.subs(n, m) == uu[m] for m in range(31)) for f in formes])
V.ok(lim(formes[0]) == 3000, "limite 3 000")
V.saisies(Q["x6"], 3000)
rang = next(m for m in range(200) if uu[m] > 2900)
V.ok(rang == 18, f"premier rang avec u_n > 2 900 : {rang}")
V.ok(abs(0.85 ** 17 - 0.063) < 0.0005 and abs(0.85 ** 18 - 0.054) < 0.0005, "0,85^17 ≈ 0,063 et 0,85^18 ≈ 0,054 (énoncé)")
V.saisies(Q["x7"], 18)
V.ok(all(abs(u - (3000 - 1800 * 0.85 ** m)) < 1e-6 for m, u in TERMES["x7_corrige"]), "figure x7 : points exacts")
V.cle(Q["x8"], [all(uu[m + 1] > uu[m] for m in range(30)), all(uu[m] < 3000 for m in range(31)), False, False])

V.fin()
