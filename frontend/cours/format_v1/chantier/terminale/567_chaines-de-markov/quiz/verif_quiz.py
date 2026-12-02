# -*- coding: utf-8 -*-
"""Vérifications du quiz « Chaînes de Markov » (notion 567) : calcul matriciel exact en fractions (sympy),
matrices LaTeX relues depuis le quiz, chemins énumérés, distributions invariantes résolues.

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
Mx, R = sp.Matrix, sp.Rational


def nb(c):
    c = c.strip().replace("{,}", ".")
    m = re.fullmatch(r"\\[dt]?frac\{(\d+)\}\{(\d+)\}", c)
    return R(int(m.group(1)), int(m.group(2))) if m else sp.nsimplify(c)


def lit(tex):
    res = []
    for corps in re.findall(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", tex, re.S):
        res.append(Mx([[nb(c) for c in l.split("&")] for l in corps.split(r"\\")]))
    return res


def invariante(P):
    n = P.shape[0]
    x = sp.symbols(f"x0:{n}")
    pi = Mx([list(x)])
    sol = sp.solve(list(pi * P - pi) + [sum(x) - 1], x, dict=True)
    return Mx([[sol[0][v] for v in x]])


P = Mx([[R(6, 10), R(4, 10)], [R(1, 10), R(9, 10)]])

V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — matrice")
V.cle(Q["a1"], [lit(c)[0] == P for c in Q["a1"]["choix"]])
V.ok(Mx(POINTS["a1"]).applyfunc(sp.nsimplify) == P, "graphe a1 : mêmes poids")

V.titre("a2 — colonnes")
V.vf(Q["a2"], all(sum(P.col(j)) == 1 for j in range(2)))

V.titre("a3 — π1")
pi1 = Mx([[R(1, 2), R(1, 2)]]) * P
V.ok(pi1 == Mx([[R(35, 100), R(65, 100)]]), f"π1 = {pi1.tolist()}")
V.saisies(Q["a3"], pi1[0, 0])

V.titre("a4 — P²")
P2 = P ** 2
V.ok([P2[0, 0], P2[0, 1], P2[1, 0], P2[1, 1]] == [nb(d.strip("$")) for d in Q["a4"]["droite"]], f"P² = {P2.tolist()}")
chemins = {(i, j): sum(P[i, k] * P[k, j] for k in range(2)) for i in range(2) for j in range(2)}
V.ok(all(chemins[(i, j)] == P2[i, j] for i in range(2) for j in range(2)), "P² = somme des chemins de longueur 2")

V.titre("a5 — distribution et chemins")
pi0 = Mx([[1, 0]])
V.cle(Q["a5"], [True, False, P[0, 0] * P[0, 1] == R(24, 100), True, pi0 * P2 == P2.col(0).T])
V.ok(pi0 * P2 == P2.row(0), "π2 = première ligne de P²")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — invariante")
inv = invariante(P)
V.ok(inv == Mx([[R(1, 5), R(4, 5)]]) and inv * P == inv, "π = (0,2 ; 0,8)")
V.cle(Q["b1"], [lit(c)[0] == inv for c in Q["b1"]["choix"]])
V.vf(Q["b2"], True)

V.titre("b3 — p_n")
p = [R(1)]
for _ in range(12):
    p.append(R(1, 2) * p[-1] + R(1, 10))
pis = [pi0 * P ** k for k in range(13)]
V.ok(all(pis[k][0, 0] == p[k] for k in range(13)), "p_n = (π0 P^n)_L (relation de récurrence correcte)")
V.ok(p[:4] == [1, R(6, 10), R(4, 10), R(3, 10)] and POINTS["b3"] == p[:9], "1 ; 0,6 ; 0,4 ; 0,3 (figure aussi)")
V.saisies(Q["b3"], p[3])

V.titre("b4 — méthode")
pp, qq = sp.symbols("p q")
V.ok(sp.solve([R(6, 10) * pp + R(1, 10) * qq - pp, pp + qq - 1], [pp, qq]) == {pp: R(1, 5), qq: R(4, 5)}, "q = 4p, 5p = 1")

V.titre("b5 — long terme")
n = sp.symbols("n", integer=True, nonnegative=True)
p0 = sp.symbols("p0")
formule = R(1, 5) + (p0 - R(1, 5)) * R(1, 2) ** n
V.ok(sp.simplify(formule.subs(n, n + 1) - (R(1, 2) * formule + R(1, 10))) == 0 and formule.subs(n, 0) == p0, "p_n = 0,2 + (p0 - 0,2) 0,5^n")
seuil = next(k for k in range(50) if p[k] <= R(21, 100))
J = Mx([[0, 1], [1, 0]])
osc = [(pi0 * J ** k)[0, 0] for k in range(6)]
V.cle(Q["b5"], [True, True, osc == [1, 0, 1, 0, 1, 0] and False, False, seuil == 7])
V.ok(osc == [1, 0, 1, 0, 1, 0] and seuil == 7, "J : π_n alterne ; seuil n = 7")

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2 — marche aléatoire")
V.cle(Q["c1"], [nb(c.strip("$").replace("\\dfrac", "\\frac")) == R(1, 4) if "frac" in c else False for c in Q["c1"]["choix"]])
V.vf(Q["c2"], True)

V.titre("c3, c4, c5 — carré ABCD et diagonale [AC]")
S = POINTS["c3"]["sommets"]
E = [tuple(e) for e in POINTS["c3"]["aretes"]]
deg = {s: sum(1 for e in E if s in e) for s in S}
adj = lambda u, v: (u, v) in E or (v, u) in E  # noqa: E731
M = Mx([[R(1, deg[u]) if adj(u, v) else 0 for v in S] for u in S])
m = len(E)
piG = Mx([[R(deg[s], 2 * m) for s in S]])
V.ok(m == 5 and [deg[s] for s in S] == [3, 2, 3, 2] and piG * M == piG and sum(piG) == 1, "π_i = d_i / 2m invariante")
V.ok(invariante(M) == piG, "et c'est l'unique distribution invariante")
V.saisies(Q["c3"], piG[0, 0])
vals = [M[0, 1], M[1, 2], M[1, 3], piG[0, 1]]
V.ok(vals == [nb(d.strip("$").replace("\\dfrac", "\\frac")) for d in Q["c4"]["droite"]], f"c4 : {vals}")
V.cle(Q["c5"], [sum(deg.values()) == 10, lit(Q["c5"]["choix"][1])[0] * M == lit(Q["c5"]["choix"][1])[0],
                piG[0, 0] == piG[0, 2], piG[0, 3] == R(2, 5), len(set(piG)) == 1])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — victoires et défaites")
Pv = Mx([[R(7, 10), R(3, 10)], [R(4, 10), R(6, 10)]])
V.ok(Mx(POINTS["ex"]).applyfunc(sp.nsimplify) == Pv, "graphe x1 : mêmes poids")
V.cle(Q["x1"], [lit(c)[0] == Pv for c in Q["x1"]["choix"]])
V.saisies(Q["x2"], Pv[0, 0] * Pv[0, 1])
pv = [R(1)]
for _ in range(20):
    pv.append(R(3, 10) * pv[-1] + R(4, 10))
V.ok(all((pi0 * Pv ** k)[0, 0] == pv[k] for k in range(15)), "p_(n+1) = 0,3 p_n + 0,4 (récurrence correcte)")
V.vf(Q["x3"], pv[2] == R(61, 100))
fx = R(4, 7) + R(3, 7) * R(3, 10) ** n
V.ok(all(fx.subs(n, k) == pv[k] for k in range(20)), "p_n = 4/7 + 3/7 × 0,3^n")
V.saisies(Q["x5"], R(4, 7))
invv = invariante(Pv)
V.cle(Q["x6"], [lit(c)[0] == invv for c in Q["x6"]["choix"]])
V.cle(Q["x7"], [True, all(v >= R(4, 7) for v in pv), all(pv[k + 1] >= pv[k] for k in range(15)), abs(float(R(4, 7)) - 0.57) < 0.005, False])
s8 = next(k for k in range(50) if pv[k] - R(4, 7) < R(1, 1000))
V.ok(s8 == 6 and abs(math.log(0.007 / 3) / math.log(0.3) - 5.03) < 0.005, "seuil n = 6 (ln ≈ 5,03)")
V.saisies(Q["x8"], s8)

V.fin()
