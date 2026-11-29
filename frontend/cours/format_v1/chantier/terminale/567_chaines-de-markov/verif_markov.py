# -*- coding: utf-8 -*-
"""Vérification exacte (fractions) des résultats de la notion 567 « Chaînes de Markov ».

    python verif_markov.py      → « TOUT EST JUSTE » ou la liste des écarts
"""
import contextlib
import io
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_569.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = [b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)]
ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


def bloc(debut):
    for b in BLOCS:
        if re.search(r"^=== " + re.escape(debut), b, re.M):
            return b
    raise KeyError(debut)


def d(x):
    return F(str(x))


def mat(L):
    return [[d(x) for x in row] for row in L]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def ligne_fois(pi, P):
    return [sum(pi[i] * P[i][j] for i in range(len(P))) for j in range(len(P))]


def puissance(pi, P, n):
    for _ in range(n):
        pi = ligne_fois(pi, P)
    return pi


def stochastique(P):
    return all(sum(r) == 1 and all(x >= 0 for x in r) for r in P)


def execute(code):
    out = io.StringIO()
    env = {}
    with contextlib.redirect_stdout(out):
        exec(code, env)
    return out.getvalue().strip(), env


# ================================================================ cours
P = mat([[0.8, 0.2], [0.3, 0.7]])
ok(stochastique(P), "cours P stochastique")
ok(puissance([1, 0], P, 1) == [d(0.8), d(0.2)] and puissance([1, 0], P, 2) == [d(0.7), d(0.3)], "cours π1, π2")
ok(mul(P, P) == mat([[0.7, 0.3], [0.45, 0.55]]), "cours P²")
ok(ligne_fois([d(0.6), d(0.4)], P) == [d(0.6), d(0.4)], "cours invariante 0,6 0,4")
ok(all(puissance([F(a0), 1 - F(a0)], P, n)[0] == F(3, 5) + (F(a0) - F(3, 5)) * F(1, 2) ** n for a0 in (0, 1) for n in range(12)), "cours a_n")
P3 = mat([[0.5, 0.5, 0], [0.25, 0.5, 0.25], [0, 0.5, 0.5]])
ok(stochastique(P3) and ligne_fois([d(0.25), d(0.5), d(0.25)], P3) == [d(0.25), d(0.5), d(0.25)], "cours trois états")
progs = re.findall(r"```python\n(.*?)```", COURS, re.S)
ok(len(progs) == 2, f"cours : {len(progs)} programmes")
code0 = progs[0].replace("# affiche [0.7, 0.3]", "")
out, env = execute(code0)
ok(out == "[0.7, 0.3]", f"cours programme distrib : {out}")
ok([round(x, 4) for x in env["distrib"]([1, 0], [[0.8, 0.2], [0.3, 0.7]], 20)] == [0.6, 0.4], "cours distrib n = 20")
out, _ = execute(progs[1])
ok(out == "6", f"cours programme seuil : {out}")
ok(F(3, 5) - F(3, 5) / 32 == d(0.58125) and F(3, 5) - F(3, 5) / 64 == d(0.590625), "cours p5, p6")
# chaîne à deux états, cas général
a, b, n = sp.symbols("a b n", positive=True)
Pg = sp.Matrix([[1 - a, a], [b, 1 - b]])
pi_g = sp.Matrix([[b / (a + b), a / (a + b)]])
ok(sp.simplify(pi_g * Pg - pi_g) == sp.zeros(1, 2), "cours invariante générale")
r = 1 - a - b
for k in range(0, 5):
    Pk = (sp.Matrix([[b, a], [b, a]]) + r ** k * sp.Matrix([[a, -a], [-b, b]])) / (a + b)
    ok(sp.simplify(Pk - Pg ** k) == sp.zeros(2, 2), f"cours formule de P^{k}")
ok(d(0.8) * d(0.8) * d(0.2) == d(0.128), "cours probabilité d’un chemin")
# marche aléatoire (triangle A, B, C et D relié à C)
Pm = [[0, F(1, 2), F(1, 2), 0], [F(1, 2), 0, F(1, 2), 0], [F(1, 3), F(1, 3), 0, F(1, 3)], [0, 0, 1, 0]]
ok(stochastique(Pm) and ligne_fois([F(2, 8), F(2, 8), F(3, 8), F(1, 8)], Pm) == [F(2, 8), F(2, 8), F(3, 8), F(1, 8)], "cours marche aléatoire")
ok(F(3, 8) == d(0.375), "cours 37,5 %")
ok(puissance([1, 0], [[0, 1], [1, 0]], 3) == [0, 1] and ligne_fois([F(1, 2), F(1, 2)], [[0, 1], [1, 0]]) == [F(1, 2), F(1, 2)], "cours vrai ou faux 4")

# ================================================================ 5547
P = mat([[0.9, 0.1], [0.4, 0.6]])
ok(stochastique(P) and puissance([1, 0], P, 2) == [d(0.85), d(0.15)] and mul(P, P) == mat([[0.85, 0.15], [0.6, 0.4]]), "5547 Q1-Q3")
ok(ligne_fois([d(0.8), d(0.2)], P) == [d(0.8), d(0.2)], "5547 Q4")
ok(all(puissance([1, 0], P, k)[0] == d(0.8) + d(0.2) * F(1, 2) ** k for k in range(12)), "5547 b_n (schéma)")

# ================================================================ 1140
P = mat([[0.7, 0.3, 0], [0.2, 0.3, 0.5], [0, 0.3, 0.7]])
ok(stochastique(P) and puissance([1, 0, 0], P, 1) == [d(0.7), d(0.3), 0] and puissance([1, 0, 0], P, 2) == [d(0.55), d(0.3), d(0.15)], "1140 Q1-Q3")
ok(all(row[1] == d(0.3) for row in P), "1140 Q4 colonne B")
ok(ligne_fois([d(0.2), d(0.3), d(0.5)], P) == [d(0.2), d(0.3), d(0.5)], "1140 Q5")

# ================================================================ nouveau-1 : le chat
b1 = bloc("Découverte - Les journées d’un chat")
P = mat([[0.6, 0.3, 0.1], [0.5, 0.2, 0.3], [0.7, 0.3, 0]])
ok(stochastique(P), "chat Q2")
ok(puissance([1, 0, 0], P, 1) == [d(0.6), d(0.3), d(0.1)] and puissance([1, 0, 0], P, 2) == [d(0.58), d(0.27), d(0.15)], "chat Q3")
ok(d(0.6) * d(0.1) + d(0.3) * d(0.3) + d(0.1) * 0 == d(0.15) and mul(P, P)[0] == [d(0.58), d(0.27), d(0.15)], "chat Q4-Q5")
ok(d(0.36) + d(0.15) + d(0.07) == d(0.58) and d(0.18) + d(0.06) + d(0.03) == d(0.27), "chat calculs détaillés")

# ================================================================ nouveau-2 : la machine
P = mat([[0.9, 0.1], [0.2, 0.8]])
p = [F(0)]
for _ in range(15):
    p.append(d(0.7) * p[-1] + d(0.2))
ok(all(p[k] == F(2, 3) - F(2, 3) * d(0.7) ** k for k in range(16)), "machine Q2-Q3")
ok(ligne_fois([F(2, 3), F(1, 3)], P) == [F(2, 3), F(1, 3)], "machine Q4")
ok(min(k for k in range(16) if p[k] > d(0.6)) == 7 and abs(float(p[6]) - 0.588) < 5e-4 and abs(float(p[7]) - 0.612) < 5e-4, "machine Q5")
ok(abs(math.log(0.1) / math.log(0.7) - 6.46) < 0.005 and F(2, 3) - d(0.6) == F(1, 15), "machine Q5 calcul")
ok(d(0.2) - F(2, 3) == -F(7, 15), "machine Q3 étape")

# ================================================================ nouveau-3 : le robot
P = mat([[0.5, 0.5, 0], [0, 0.5, 0.5], [0.5, 0, 0.5]])
ok(puissance([1, 0, 0], P, 1) == [d(0.5), d(0.5), 0] and puissance([1, 0, 0], P, 2) == [d(0.25), d(0.5), d(0.25)] and puissance([1, 0, 0], P, 3) == [d(0.25), d(0.375), d(0.375)], "robot Q2")
ok(mul(P, P) == mat([[0.25, 0.5, 0.25], [0.25, 0.25, 0.5], [0.5, 0.25, 0.25]]), "robot Q3")
ok(ligne_fois([F(1, 3)] * 3, P) == [F(1, 3)] * 3, "robot Q4")

# ================================================================ nouveau-4 : marche aléatoire sur le carré
P = [[0, F(1, 3), F(1, 3), F(1, 3)], [F(1, 2), 0, F(1, 2), 0], [F(1, 3), F(1, 3), 0, F(1, 3)], [F(1, 2), 0, F(1, 2), 0]]
ok(stochastique(P), "carré Q1")
P2 = mul(P, P)
ok(P2[0][2] == F(1, 3) and P2[0][0] == F(4, 9), "carré Q2")
ok(ligne_fois([d(0.3), d(0.2), d(0.3), d(0.2)], P) == [d(0.3), d(0.2), d(0.3), d(0.2)], "carré Q3")

# ================================================================ nouveau-5 : opérateurs
P = mat([[0.85, 0.15], [0.1, 0.9]])
ok(ligne_fois([d(0.4), d(0.6)], P) == [d(0.4), d(0.6)], "opérateurs Q3")
p = [d(0.7)]
for _ in range(15):
    p.append(d(0.75) * p[-1] + d(0.1))
ok(all(p[k] == d(0.4) + d(0.3) * d(0.75) ** k for k in range(16)), "opérateurs Q4")
progs = re.findall(r"```python\n(.*?)```", bloc("Problème - Deux opérateurs"), re.S)
out, _ = execute(progs[0])
ok(out == "7" and abs(float(p[6]) - 0.453) < 5e-4 and abs(float(p[7]) - 0.440) < 5e-4, f"opérateurs Q5 : {out}")
ok(abs(float(p[12]) - 0.4095) < 5e-5 and p[12] < d(0.41), "opérateurs Q6")

# ================================================================ nouveau-6 : Ehrenfest
P = mat([[0, 1, 0], [0.5, 0, 0.5], [0, 1, 0]])
pis = [puissance([0, 0, 1], P, k) for k in range(5)]
ok(pis[1] == [0, 1, 0] and pis[2] == [d(0.5), 0, d(0.5)] and pis[3] == [0, 1, 0] and pis[4] == [d(0.5), 0, d(0.5)], "Ehrenfest Q2")
ok(ligne_fois([d(0.25), d(0.5), d(0.25)], P) == [d(0.25), d(0.5), d(0.25)], "Ehrenfest Q3")
ok([(x + y) / 2 for x, y in zip(pis[1], pis[2])] == [d(0.25), d(0.5), d(0.25)], "Ehrenfest Q5")

# ================================================================ nouveau-7 : plante
P = mat([[0.95, 0.05], [0.6, 0.4]])
pi1 = ligne_fois([d(0.5), d(0.5)], P)
ok(pi1 == [d(0.775), d(0.225)] and ligne_fois(pi1, P) == [d(0.87125), d(0.12875)], "plante Q2")
p = [d(0.5)]
for _ in range(10):
    p.append(d(0.35) * p[-1] + d(0.6))
ok(all(p[k] == F(12, 13) - F(11, 26) * d(0.35) ** k for k in range(11)), "plante Q4")
ok(ligne_fois([F(12, 13), F(1, 13)], P) == [F(12, 13), F(1, 13)], "plante Q5")
ok(F(12, 13) - d(0.92) == F(1, 325) and F(1, 325) * F(26, 11) == F(2, 275), "plante Q6 calcul")
ok(min(k for k in range(11) if p[k] > d(0.92)) == 5 and abs(float(p[4]) - 0.9167) < 5e-5 and abs(float(p[5]) - 0.9209) < 5e-5, "plante Q6")
ok(abs(math.log(2 / 275) / math.log(0.35) - 4.69) < 0.005, "plante Q6 logarithme")

# ================================================================ nouveau-8 : météo
P = mat([[0.5, 0.4, 0.1], [0.3, 0.4, 0.3], [0.1, 0.4, 0.5]])
ok(mul(P, P)[0][2] == d(0.22), "météo Q2")
ok(ligne_fois([d(0.3), d(0.4), d(0.3)], P) == [d(0.3), d(0.4), d(0.3)], "météo Q3")
progs = re.findall(r"```python\n(.*?)```", bloc("DS - Météo à trois états"), re.S)
out, _ = execute(progs[0])
ok(out == "[0.3, 0.4, 0.3]", f"météo Q4 : {out}")
ok(d(0.3) * 365 == d(109.5), "météo Q5")

# ================================================================ largeur du code
for b_ in [COURS] + BLOCS:
    for code in re.findall(r"```python\n(.*?)```", b_, re.S):
        ok(all(len(l) <= 36 for l in code.splitlines()), "ligne de code trop longue")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
