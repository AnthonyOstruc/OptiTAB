# -*- coding: utf-8 -*-
"""Vérifications du quiz « Notion de liste » (notion 99).

Chaque programme imprimé dans un énoncé ou dans le contexte de l'épreuve est EXÉCUTÉ : son affichage et ses
listes sont comparés aux clés. Les instructions écrites dans les choix sont évaluées.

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


def code(texte):
    m = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(m) == 1, "un seul programme attendu"
    return m[0]


def executer(c):
    """Exécute un programme ; renvoie (affichage, variables)."""
    ns, out = {}, io.StringIO()
    with redirect_stdout(out):
        exec(c, ns)
    return out.getvalue().strip(), ns


def sans(s):
    """Texte d'un choix sans les accents graves du code."""
    return s.strip().strip("`")


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — indice 2")
L = [4, 7, 1, 9]
V.ok(POINTS["a1"] == L, "figure a1 : même liste")
V.cle(Q["a1"], [L[2] == 1, L[2] == 7, L[2] == 9, False])

V.titre("a2 — L[4]")
try:
    L[4]
    erreur = False
except IndexError:
    erreur = True
V.ok(erreur, "L[4] provoque IndexError")
V.vf(Q["a2"], not erreur and L[4] == 9)

V.titre("a3 — ajouts successifs")
_, ns = executer(code(Q["a3"]["enonce"]))
V.ok(ns["u"] == [1, 2, 5, 14, 41], f"u = {ns['u']}")
V.saisies(Q["a3"], ns["u"][-1])

V.titre("a4 — listes en compréhension")
V.ok([eval(sans(g)) for g in Q["a4"]["gauche"]] == [eval(sans(d)) for d in Q["a4"]["droite"]], "chaque liste a la valeur associée")

V.titre("a5 — bilan")
E = range(1, 21)
u = [1]
u = u.append(3)
V.cle(Q["a5"], [len([x for x in E if x % 2 == 0 or x % 5 == 0]) == 12, u == [1, 3], True,
                len([k for k in range(3, 10)]) == 7, 5 in range(5)])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — remove")
aff, _ = executer(code(Q["b1"]["enonce"]))
V.cle(Q["b1"], [aff == sans(c) for c in Q["b1"]["choix"]])
L = [5, 2, 8, 2]
L.pop(2)
V.ok(L == [5, 2, 2] and "`[5, 2, 2]`" in Q["b1"]["explication"], "distracteur : pop(2) donne [5, 2, 2]")
V.ok(POINTS["b1"] == [5, 2, 8, 2], "figure b1 : même liste")

V.titre("b2 — pop(1)")
L = [3, 6, 9]
v = L.pop(1)
V.ok(v == 6 and L == [3, 9], "pop(1) retire 6 : [3, 9]")
V.vf(Q["b2"], v == 1)

V.titre("b3 — parcours par les indices")
aff, ns = executer(code(Q["b3"]["enonce"]))
V.ok(aff == "6", f"affichage {aff}")
V.saisies(Q["b3"], int(aff))
V.ok(sum(x for x in ns["L"] if x > 3) == 16, "distracteur : somme des valeurs 16")
V.ok(POINTS["b3"] == ns["L"], "figure b3 : même liste")

V.titre("b4 — tableau d'exécution")
c = code(Q["b4"]["enonce"])
aff, ns = executer(c)
etats, u = [], [2]
etats.append(list(u))
while u[-1] < 50:
    u.append(u[-1] ** 2 - 1)
    etats.append(list(u))
lus = [eval(m) for e in Q["b4"]["etapes"] for m in re.findall(r"`u = (\[[^`]*\])`", e)]
V.ok(lus == etats and ns["u"] == etats[-1], f"états dans l'ordre : {etats}")
V.ok(aff == "3" and "`3`" in Q["b4"]["etapes"][-1], "affichage 3")

V.titre("b5 — seuil 100")
c = code(Q["b5"]["enonce"])
aff, ns = executer(c)
u = ns["u"]
aff_lt, _ = executer(c.replace("<= 100", "< 100"))
V.ok(u == [1, 5, 17, 53, 161] and aff == "4", f"u = {u}, affichage {aff}")
V.ok(POINTS["b5"] == u, "figure b5 : mêmes termes")
V.cle(Q["b5"], [u[-1] > 100 and all(x <= 100 for x in u[:-1]), aff == "4", len(u) == 4, u[-2] <= 100, aff_lt != aff])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — fréquence du 6")
import random as _r
_r.seed(1)
R = [_r.randint(1, 6) for _ in range(1000)]
freq = sum(1 for r in R if r == 6) / len(R)
V.cle(Q["c1"], [eval(sans(ch)) == freq for ch in Q["c1"]["choix"]])

V.titre("c2 — couples")
E = ["a", "b", "c", "d"]
V.vf(Q["c2"], len([[x, y] for x in E for y in E]) == 16)

V.titre("c3 — parties à 2 éléments")
_, ns = executer(code(Q["c3"]["enonce"]))
V.ok(len(ns["P"]) == comb(6, 2) == 15, "15 = C(6, 2)")
V.saisies(Q["c3"], len(ns["P"]))
V.ok(len([1 for x in ns["E"] for y in ns["E"] if x != y]) == 30, "distracteur : 30 couples distincts")
V.ok(POINTS["c3"] == ns["E"] and FIG["c3_corrige"].count("caseV") == 15, "figure c3 : 15 cases vertes")

V.titre("c4 — lire une simulation")
R = [0, 2, 1, 2, 3, 2, 1, 0, 2, 4]
V.ok([len(R), R.count(2), R.count(2) / len(R), sum(R) / len(R)]
     == [10, sum(1 for r in R if r == 2), 0.4, sum(R) / 10], "instructions évaluées sur une liste d'essai")
V.ok([sans(g) for g in Q["c4"]["gauche"]] == ["len(R)", "R.count(2)", "R.count(2) / len(R)", "sum(R) / len(R)"], "paires dans l'ordre")

V.titre("c5 — simulation de B(4 ; 0,5)")
c = code(Q["c5"]["enonce"])
V.ok(c == V.FIGM.PROG_C5, "programme de l'énoncé = programme de la figure")
_, ns1 = executer(c)
_, ns2 = executer(c)
R = ns1["R"]
f2 = R.count(2) / 10000
V.ok(abs(f2 - comb(4, 2) / 16) < 0.02, f"fréquence de 2 : {f2} ≈ 0,375")
V.ok([R.count(k) / 10000 for k in range(5)] == POINTS["c5_freq"], "figure c5 : mêmes fréquences")
moy = sum(R) / 10000
E5 = [1, 2, 3, 4, 5]
V.cle(Q["c5"], [abs(f2 - 0.375) < 0.02, ns1["R"] != ns2["R"],
                len([[x, y] for x in E5 for y in E5 if x != y]) == 5 * 4, moy == 2,
                len([x for x in R if x >= 3]) / 10000 == sum(1 for x in R if x >= 3) / len(R)])
V.ok(moy != 2 and abs(moy - 2) < 0.05, f"moyenne {moy} proche de 2, pas égale")

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — abonnés")
aff, ns = executer(code(EXO["contexte"]))
u = ns["u"]
V.ok(aff == "11" and len(u) == 12, f"affichage {aff}, {len(u)} termes")
V.ok(POINTS["ex"] == u, "figures : mêmes termes")
V.cle(Q["x1"], [repr(u[:3]) == sans(ch) for ch in Q["x1"]["choix"]])
V.saisies(Q["x2"], u[3])
V.vf(Q["x3"], u[-2] <= 7000 < u[-1])
n = sp.symbols("n", integer=True, nonnegative=True)
un = 8000 - 3000 * sp.Rational(9, 10) ** n
V.ok(sp.simplify(un.subs(n, n + 1) - (sp.Rational(9, 10) * un + 800)) == 0 and un.subs(n, 0) == 5000, "u_n = 8000 - 3000 × 0,9^n vérifie la récurrence")
V.ok(all(abs(float(un.subs(n, k)) - u[k]) < 1e-6 for k in range(len(u))), "formule = termes de la liste")
V.ok(abs(math.log(1 / 3) / math.log(0.9) - 10.43) < 0.005, "ln(1/3)/ln(0,9) ≈ 10,43")
V.saisies(Q["x5"], int(aff))
V.cle(Q["x6"], [len(eval(sans(ch))) == len(u) and all(abs(a - b) < 1e-6 for a, b in zip(eval(sans(ch)), u))
                for ch in Q["x6"]["choix"]])
d = [u[i + 1] - u[i] for i in range(len(u) - 1)]
V.cle(Q["x7"], [len(d) == 11, all(x > 0 for x in d), abs(d[0] - 5300) < 1e-9,
                all(abs(d[i + 1] - 0.9 * d[i]) < 1e-6 for i in range(len(d) - 1)), max(d) == d[-1]])
V.ok(abs(d[0] - 300) < 1e-9, "d[0] = 300")
f = [x for x in u if x > 6000]
V.ok(len(f) == 8 and u[3] <= 6000 < u[4], "8 termes > 6000 (u_4 à u_11)")
V.saisies(Q["x8"], len(f))
for k, v in ((len(u) - 3, "6\\,837{,}74"), (len(u) - 2, "6\\,953{,}96"), (len(u) - 1, "7\\,058{,}57")):
    V.ok(f"${v}$" in FIG["x5_corrige"] and V.FIGM.nombre(u[k]) == v, f"tableau x5 : u_{k} = {v}")
V.ok("x1_corrige" in FIG and all(s in FIG["x1_corrige"] for s in ("5300.0", "5570.0")), "figure x1 : affichage Python")

V.fin()
