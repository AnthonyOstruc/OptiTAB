# -*- coding: utf-8 -*-
"""Vérifications du quiz « Cinétique chimique » (notion 435).

Toutes les valeurs sont recalculées à partir du modèle d'ordre 1 des figures (POINTS) ; le programme Python de
l'épreuve est EXÉCUTÉ et son affichage comparé à la clé ; les équations sont contrôlées (quiz_chimie).

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
LN2 = math.log(2)


def nb(tex):
    t = tex.replace("{,}", ".")
    return float(re.search(r"-?\d+(?:\.\d+)?", t).group(0))


V.titre("structure")
V.structure()

V.titre("équations")
eqs = [f for q in V.QUIZ["quiz"] for x in q["questions"] for f in ce(x["enonce"]) if "->" in f]
for f in eqs:
    V.ok(equilibree(f), f)
V.ok(len(eqs) == 2, f"{len(eqs)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)          # aucun ion dans 2 H2O2 -> 2 H2O + O2
V.ok(not any(c in "+-" for c in "2 H2O2 2 H2O O2".replace(" ", "")), "aucune espèce chargée")
V.ok("otGreenDark" in FIG["a2_corrige"] and "capteur de pression" in FIG["a2_corrige"], "a2 : figure du bon capteur")

V.titre("a3 — gaz parfait")
n = 8.0e3 * 0.250e-3 / (8.314 * 298)
V.ok(abs(n * 1e3 - 0.8072) < 1e-3, f"n = {n * 1e3:.4f} mmol")
V.ok("8{,}0" in FIG["a3_enonce"], "figure : Δp = 8,0 kPa")
V.saisies(Q["a3"], n * 1e3, tol=0.005)

V.titre("a4 — tangente à l'origine")
a4 = POINTS["a4"]
v0 = a4["k"] * a4["cf"]
V.ok(abs(v0 - 0.60) < 1e-12 and abs(1 / a4["k"] - 20) < 1e-9, f"v(0) = {v0} ; la tangente atteint {a4['cf']} à t = {1 / a4['k']}")
sec = a4["cf"] * (1 - math.exp(-a4["k"] * 20)) / 20
vals = [v0, sec, 20 / 12, 12]
V.ok(all(abs(nb(c) - v) / v < 0.03 for c, v in zip(Q["a4"]["choix"], vals)), f"distracteurs : sécante {sec:.3f}, inverse, ordonnée")
V.cle(Q["a4"], [abs(nb(c) - v0) < 1e-9 for c in Q["a4"]["choix"]])

V.titre("a5 — 2 N2O5 -> 4 NO2 + O2")
vd = 1.0
V.cle(Q["a5"], [abs(vd / 2 * 4 - 2 * vd) < 1e-12, abs(vd / 2 * 1 - 2 * vd) < 1e-12, True, False, True])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)

V.titre("b3 — t1/2 lu sur la courbe")
b3 = POINTS["b3"]
f = lambda t: b3["cf"] * (1 - math.exp(-b3["k"] * t))  # noqa: E731
V.ok(abs(f(7.5) - 4.5) < 1e-9, f"[P](7,5) = {f(7.5):.4f} = 9,0 / 2")
V.ok(7.5 % 1 != 0, "t1/2 entre deux lignes du quadrillage (minutes entières)")
V.saisies(Q["b3"], 7.5, tol=0.3)

V.titre("b4 — un seul paramètre par comparaison")
V.ok(len(set(Q["b4"]["droite"])) == 4, "4 facteurs distincts")

V.titre("b5 — catalyse")
b5 = POINTS["b5"]
fa = lambda t: b5["cf"] * (1 - 2 ** (-t / b5["t12_avec"]))  # noqa: E731
V.ok(abs(fa(6) - 2.0) < 1e-12 and abs(fa(12) - 3.0) < 1e-12, "avec catalyseur : 2,0 à 6 min, 3,0 à 12 min")
V.cle(Q["b5"], [True, True, abs(fa(6) - 4.0) < 1e-9, abs(fa(12) - 4.0) < 1e-9, True])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — t1/2 = ln 2 / k")
k1 = 0.035
vals = [LN2 / k1, 1 / k1, k1 * LN2, 0.5 / k1]
V.ok(all(abs(nb(c) - v) / v < 0.02 for c, v in zip(Q["c1"]["choix"], vals)), "valeurs et distracteurs")
V.cle(Q["c1"], [True, False, False, False])

V.titre("c2")
V.vf(Q["c2"], False)

V.titre("c3 — pente des points ln")
c3 = POINTS["c3"]
pente = (c3["y"][-1] - c3["y"][0]) / (c3["t"][-1] - c3["t"][0])
V.ok(abs(-pente - 0.040) < 1e-9 and abs(-c3["k"] * 25 + 1.0) < 1e-12, f"k = {-pente:.4f} ; -1,00 à 25 min")
V.saisies(Q["c3"], 0.040, tol=0.002)

V.titre("c4")
V.ok(len(set(Q["c4"]["droite"])) == 4, "4 significations distinctes")

V.titre("c5 — mesures 12,0 ; 8,00 ; 5,33 ; 3,56")
c5 = POINTS["c5"]
quot = [b / a for a, b in zip(c5["c"], c5["c"][1:])]
V.ok(all(abs(q - 2 / 3) < 0.003 for q in quot), f"quotients {[round(q, 4) for q in quot]}")
V.ok(all(abs(c5["c0"] * math.exp(-c5["k"] * t) - c) < 0.006 for t, c in zip(c5["t"], c5["c"])), "mesures = modèle arrondi")
k5 = math.log(1.5) / 10
c40 = 12.0 * (2 / 3) ** 4
V.ok(abs(LN2 / k5 - 17.1) < 0.05, f"t1/2 = {LN2 / k5:.2f} min")
V.cle(Q["c5"], [True, abs(k5 - 0.041) < 0.0006, abs(LN2 / k5 - 25) < 1, False, abs(c40 - 2.37) < 0.005])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — bleu patenté")
ex = POINTS["ex"]
V.ok(abs(ex["A0"] - 0.900) < 1e-12, "A0 = 0,100 x 9,0 = 0,900")
A = lambda t: ex["A0"] * math.exp(-ex["k"] * t)  # noqa: E731
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.ok(round(A(8.5), 3) == 0.325 and ex["A3"] == 0.325, f"A(8,5) = {A(8.5):.4f}")
V.saisies(Q["x3"], 0.325 / ex["kBL"], tol=0.02)
V.ok(abs(ex["t12"] - 5.776) < 1e-3, f"t1/2 = {ex['t12']:.3f} min")
V.saisies(Q["x4"], round(ex["t12"], 1), tol=0.3)
V.ok(ex["ln6"] == [0.0, -0.24, -0.48, -0.72, -0.96], "tableau ln(A/A0)")
V.ok(all(f"{abs(v):.2f}".replace(".", "{,}") in Q["x6"]["enonce"] for v in ex["ln6"][1:]), "valeurs de l'énoncé = modèle")
V.cle(Q["x6"], [True, False, False, False])

V.titre("x7 — programme exécuté")
code = re.search(r"```python\n(.*?)```", Q["x7"]["enonce"], re.S).group(1)
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
sortie = tampon.getvalue().strip()
V.ok(sortie == "12", f"affichage : {sortie}")
V.cle(Q["x7"], [c.strip("$").startswith(sortie) or c.startswith(f"${sortie}$") for c in Q["x7"]["choix"]])
V.ok(abs(2 * ex["t12"] - 11.55) < 0.01, "2 t1/2 = 11,6 min")

V.titre("x8 — 35 °C")
k35 = LN2 / ex["t12_35"]
V.ok(abs(k35 - 0.277) < 0.001, f"k(35 °C) = {k35:.4f}")
V.cle(Q["x8"], [True, abs(k35 - 0.28) < 0.005, False, True, False])

V.fin()
