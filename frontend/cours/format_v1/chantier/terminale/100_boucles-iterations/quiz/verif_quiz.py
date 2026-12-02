# -*- coding: utf-8 -*-
"""Vérifications du quiz « Algorithmes du programme de Terminale » (notion 100).

Chaque programme imprimé dans un énoncé ou dans le contexte de l'épreuve est EXÉCUTÉ ; les calculs
(seuils, Newton, rectangles, binomiale) sont refaits en valeurs exactes avec sympy quand c'est possible.

    python verif_quiz.py
"""
import io
import math
import re
import sys
from contextlib import redirect_stdout
from math import comb
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
R = sp.Rational


def code(texte):
    m = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(m) == 1, "un seul programme attendu"
    return m[0]


def executer(c, suite=""):
    ns, out = {}, io.StringIO()
    with redirect_stdout(out):
        exec(c + "\n" + suite, ns)
    return out.getvalue().strip(), ns


def sans(s):
    return s.strip().strip("`")


def premier_entier_strict(x):
    """Plus petit entier strictement supérieur à x."""
    return math.floor(x) + 1


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — terme(2)")
_, ns = executer(code(Q["a1"]["enonce"]))
t2 = ns["terme"](2)
V.cle(Q["a1"], [repr(t2) == sans(c) for c in Q["a1"]["choix"]])
V.ok([ns["terme"](k) for k in (1, 3)] == [4.0, 5.5] and ns["terme"](0) == 2, "distracteurs : u1 = 4, u3 = 5,5, u0 = 2")

V.titre("a2 — n + 1 termes")
V.vf(Q["a2"], len(range(0, 5 + 1)) == 5)

V.titre("a3 — seuil(5.9)")
s59 = ns["seuil"](5.9)
V.ok(s59 == 6, f"seuil(5.9) = {s59}")
V.saisies(Q["a3"], s59)
n = sp.symbols("n", integer=True, nonnegative=True)
un = 6 - 4 * R(1, 2) ** n
V.ok(sp.simplify(un.subs(n, n + 1) - (R(1, 2) * un + 3)) == 0 and un.subs(n, 0) == 2, "u_n = 6 - 4 × 0,5^n")
V.ok(premier_entier_strict(math.log(40) / math.log(2)) == 6 and abs(math.log(40) / math.log(2) - 5.32) < 0.005, "ln 40 / ln 2 ≈ 5,32")
V.ok([(k, v) for k, v, _ in POINTS["a3"]] == [(k, float(un.subs(n, k))) for k in range(7)], "figure a3 : tableau d'exécution exact")

V.titre("a4 — seuils par le logarithme")
calc = [premier_entier_strict(math.log(2) / math.log(1.05)), premier_entier_strict(math.log(0.5) / math.log(0.9)),
        premier_entier_strict(math.log(10) / 0.3), premier_entier_strict(math.log(100) / 0.5)]
V.ok(calc == [15, 7, 8, 10], f"plus petits entiers : {calc}")
V.ok([int(re.search(r"= (\d+)", d).group(1)) for d in Q["a4"]["droite"]] == calc, "paires dans l'ordre")
for t, test in ((15, lambda t: 1.05 ** t > 2), (7, lambda t: 0.9 ** t < 0.5), (8, lambda t: math.exp(0.3 * t) > 10),
                (10, lambda t: math.exp(-0.5 * t) < 0.01)):
    V.ok(test(t) and not test(t - 1), f"contrôle direct : {t} convient, {t - 1} non")

V.titre("a5 — seuil avec l'exponentielle")
c = code(Q["a5"]["enonce"])
aff, _ = executer(c)
V.ok(aff == "12", f"affichage {aff}")
infini = all(50 * math.exp(0.2 * t) >= 5 for t in range(0, 200))
V.cle(Q["a5"], [aff == str(premier_entier_strict(5 * math.log(10))), aff == "12", False, infini, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — dichotomie")
V.cle(Q["b1"], [True, False, False, False])
V.ok("if g(a) * g(m) <= 0:" in EXO["contexte"] and "b = m" in EXO["contexte"], "même test que le programme de l'épreuve")

V.titre("b2 — amplitude")
a, b = 0, 1
f = lambda x: x ** 3 + x - 1  # noqa: E731
for _ in range(6):
    m = (a + b) / 2
    if f(a) * f(m) <= 0:
        b = m
    else:
        a = m
V.vf(Q["b2"], b - a == 1 / 2 ** 6)

V.titre("b3 — Newton pour x² - 3")
x = sp.Integer(3)
for _ in range(2):
    x = x - (x ** 2 - 3) / (2 * x)
V.ok(x == R(7, 4) and POINTS["b3"] == (3, 2.0, 1.75), "x1 = 2, x2 = 7/4 (figure aussi)")
V.saisies(Q["b3"], x)

V.titre("b4 — rectangles à gauche, x² + 1 sur [0 ; 2]")
h = R(1, 2)
xs = [k * h for k in range(4)]
haut = [v ** 2 + 1 for v in xs]
S = h * sum(haut)
xx = sp.symbols("x")
I = sp.integrate(xx ** 2 + 1, (xx, 0, 2))
V.ok(xs == [0, R(1, 2), 1, R(3, 2)] and haut == [1, R(5, 4), 2, R(13, 4)] and sum(haut) == R(15, 2) and S == R(15, 4),
     "h = 0,5 ; hauteurs 1 ; 1,25 ; 2 ; 3,25 ; S = 3,75")
V.ok(I == R(14, 3) and S < I and POINTS["b4"] == 3.75, "∫ = 14/3 > S (fonction croissante) ; figure : S = 3,75")

V.titre("b5 — programme des rectangles")
c = code(Q["b5"]["enonce"])
_, ns = executer(c)
g4 = ns["gauche"](1, 3, 4)
I = sp.integrate(xx ** 2, (xx, 1, 3))
droite = lambda a, b, n: sum((b - a) / n * ns["f"](a + k * (b - a) / n) for k in range(1, n + 1))  # noqa: E731
ecart = lambda n: droite(1, 3, n) - ns["gauche"](1, 3, n)  # noqa: E731
V.ok(abs(ecart(4) - 16 / 4) < 1e-9 and abs(ecart(8) - 16 / 8) < 1e-9, "écart = 16/n")
V.cle(Q["b5"], [g4 == 6.75, all(ns["gauche"](1, 3, k) < I for k in (1, 4, 10, 100)), True, g4 > I,
                abs(ecart(8) - 2 * ecart(4)) < 1e-9])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — random() < 0,2")
import random as _r
_r.seed(7)
freq = sum(_r.random() < 0.2 for _ in range(200000)) / 200000
V.ok(abs(freq - 0.2) < 0.005, f"fréquence simulée {freq} ≈ 0,2")
V.cle(Q["c1"], [True, False, False, False])

V.titre("c2 — ligne suivante")
V.vf(Q["c2"], [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1])

V.titre("c3 — seuil binomial")
_, ns = executer(code(Q["c3"]["enonce"]))
k6 = ns["seuil_binom"](8, 0.5, 0.9)
cum = [sum(R(comb(8, j), 256) for j in range(k + 1)) for k in range(9)]
V.ok(k6 == 6 and cum[5] == R(219, 256) and cum[6] == R(247, 256) and cum[5] < R(9, 10) <= cum[6], "k = 6 ; 219/256 < 0,9 ≤ 247/256")
V.ok(POINTS["c3"][1] == 6 and all(abs(a - float(b)) < 1e-12 for a, b in zip(POINTS["c3"][0], cum)), "figure c3 : cumuls exacts, k = 6")
V.saisies(Q["c3"], k6)

V.titre("c4 — suivante")
_, ns = executer(code(Q["c4"]["enonce"]))
V.ok([ns["suivante"](eval(sans(g)[len("suivante("):-1])) for g in Q["c4"]["gauche"]] == [eval(sans(d)) for d in Q["c4"]["droite"]],
     "chaque appel renvoie la valeur associée")

V.titre("c5 — échantillon")
c = code(Q["c5"]["enonce"])
aff, _ = executer(c)
aff2, _ = executer(c)
V.ok(aff == "0.286" and "`0.286`" in Q["c5"]["explication"] and aff2 == aff, f"affichage {aff} (cité dans le corrigé, reproductible)")
_r.seed(11)
grands = [abs(sum(_r.random() < 0.3 for _ in range(100000)) / 100000 - 0.3) for _ in range(5)]
V.ok(max(grands) < abs(float(aff) - 0.3) + 0.01, "n = 100 000 : écarts à 0,3 plus petits")
V.cle(Q["c5"], [True, aff == "0.3", True, True, False])

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — g(x) = e^(-x) - x")
_, ns = executer(code(EXO["contexte"]))
gx = lambda t: sp.exp(-t) - t  # noqa: E731
d = sp.diff(gx(xx), xx)
V.cle(Q["x1"], [sp.simplify(d - e) == 0 for e in (-sp.exp(-xx) - 1, sp.exp(-xx) - 1, -sp.exp(-xx), -sp.exp(-xx) - xx)])
V.ok(gx(0) == 1 and float(gx(1)) < 0 and all(float(d.subs(xx, t / 10)) < 0 for t in range(11)), "g(0) = 1 > 0, g(1) < 0, g' < 0")
V.vf(Q["x2"], True)
# x3 : trace de dichotomie(0, 1, 0.1)
a, b, trace = 0, 1, []
while b - a > 0.1:
    m = (a + b) / 2
    signe = ns["g"](m) > 0
    if ns["g"](a) * ns["g"](m) <= 0:
        b = m
    else:
        a = m
    trace.append((m, signe, a, b))
V.ok(ns["dichotomie"](0, 1, 0.1) == (0.5625, 0.625), "dichotomie(0, 1, 0.1) = (0.5625, 0.625)")
attendu = [(0.5, True, 0.5, 1), (0.75, False, 0.5, 0.75), (0.625, False, 0.5, 0.625), (0.5625, True, 0.5625, 0.625)]
V.ok(trace == attendu, f"trace : {trace}")
for (m, signe, a, b), e in zip(trace, Q["x3"]["etapes"]):
    txt = lambda v: str(v).replace(".", "{,}")  # noqa: E731
    V.ok(f"$m = {txt(m)}$" in e and (("> 0" in e) == signe) and f"[{txt(a)}\\,;{txt(b)}]" in e, f"étape m = {m} conforme")
# x4 : nombre de tours pour 0,001
a, b, tours = 0, 1, 0
while b - a > 0.001:
    m = (a + b) / 2
    if ns["g"](a) * ns["g"](m) <= 0:
        b = m
    else:
        a = m
    tours += 1
V.ok(tours == 10 and 2 ** 9 < 1000 <= 2 ** 10, f"{tours} tours")
V.saisies(Q["x4"], tours)
# x5 : Newton
x1 = 0 - gx(0) / d.subs(xx, 0)
x2 = float(x1 - gx(x1) / d.subs(xx, x1))
alpha = POINTS["alpha"]
V.ok(x1 == R(1, 2) and abs(x2 - 0.566) < 0.0005 and abs(alpha - 0.567) < 0.0005 and abs(ns["g"](alpha)) < 1e-9,
     f"x1 = 1/2, x2 ≈ {x2:.5f}, α ≈ {alpha:.5f}")
V.cle(Q["x5"], [x1 == v for v in (R(1, 2), R(-1, 2), 1, 2)])
V.ok(POINTS["x5"] == 0.5, "figure x5 : x1 = 0,5")
# x6 : rectangles
S4 = sum(0.25 * math.exp(-k / 4) for k in range(4))
s4 = sum(0.25 * math.exp(-k / 4) for k in range(1, 5))
V.ok(round(S4, 3) == 0.714 and abs(POINTS["x6"] - S4) < 1e-12 and round(s4, 3) == 0.556, f"S4 = {S4:.5f}, s4 = {s4:.5f}")
V.saisies(Q["x6"], 0.714, tol=0.0006)
# x7, x8
Iex = sp.integrate(sp.exp(-xx), (xx, 0, 1))
Sn = lambda k: sum(math.exp(-j / k) / k for j in range(k))  # noqa: E731
sn = lambda k: sum(math.exp(-j / k) / k for j in range(1, k + 1))  # noqa: E731
V.cle(Q["x7"], [all(Sn(k) >= float(Iex) for k in (1, 4, 50)), all(sn(k) >= float(Iex) for k in (1, 4, 50)),
                all(abs(Sn(k) - sn(k) - (1 - math.exp(-1)) / k) < 1e-12 for k in (1, 4, 50)),
                sp.simplify(Iex - (1 - sp.exp(-1))) == 0, abs((Sn(4) - sn(4)) - (Sn(8) - sn(8))) < 1e-12])
n64 = next(k for k in range(1, 1000) if (1 - math.exp(-1)) / k <= 0.01)
V.ok(n64 == 64 and Sn(64) - sn(64) <= 0.01 < Sn(63) - sn(63), "n = 64 (63 ne suffit pas)")
V.saisies(Q["x8"], n64)

V.fin()
