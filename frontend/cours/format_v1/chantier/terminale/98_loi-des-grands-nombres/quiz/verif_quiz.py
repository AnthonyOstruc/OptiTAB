# -*- coding: utf-8 -*-
"""Vérifications du quiz « Concentration, loi des grands nombres » (notion 98) : calculs exacts (fractions).

    python verif_quiz.py
"""
import math
import sys
from fractions import Fraction as Fr
from math import comb, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, POINTS = V.Q, V.FIGM.POINTS
BT = lambda var, d: Fr(var) / Fr(d) ** 2
CONC = lambda var, n, d: Fr(var) / (n * Fr(d) ** 2)


def taille(var, alpha, d):
    return math.ceil(Fr(var) / (Fr(alpha) * Fr(d) ** 2))


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — V = 4, δ = 5")
V.ok(BT(4, 5) == Fr(16, 100), "4/25 = 0,16")
V.saisies(Q["a1"], 0.16)

V.titre("a2 — 3 sigma")
V.vf(Q["a2"], BT(Fr(7) ** 2, 3 * 7) == Fr(1, 9))

V.titre("a3 — P(24 < X < 36), μ = 30, σ = 2")
mino = 1 - BT(4, 6)
V.cle(Q["a3"], [mino == v for v in (Fr(8, 9), Fr(1, 9), Fr(2, 3), Fr(95, 100))])

V.titre("a4 — V(M_48)")
V.ok(Fr(12, 48) == Fr(1, 4), "V(M_48) = 0,25")
V.saisies(Q["a4"], 0.25)

V.titre("a5 — propriétés")
V.cle(Q["a5"], [True, False, True, False, True])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — concentration, 100 lancers")
b1 = CONC(Fr(1, 4), 100, Fr(1, 10))
V.cle(Q["b1"], [b1 == v for v in (Fr(1, 4), Fr(1, 40), Fr(5, 2), Fr(1, 400))])
exact = sum(comb(100, k) for k in range(101) if abs(k - 50) >= 10) / 2 ** 100
V.ok(abs(exact - 0.057) < 0.001, f"valeur exacte ≈ {exact:.4f} (explication)")

V.titre("b2 — la fréquence n'est pas égale à p")
V.vf(Q["b2"], False)

V.titre("b4 — taille, V = 4, δ = 0,5, α = 0,1")
V.ok(taille(4, Fr(1, 10), Fr(1, 2)) == 160, "n = 160")
V.saisies(Q["b4"], 160)

V.titre("b5 — interpréter ; figure de simulation")
traj, alpha = POINTS["b5"]["traj"], POINTS["b5"]["alpha"]
V.ok(all(len(t) == 500 for t in traj) and all(abs(t[-1][1] - 0.5) < 0.1 for t in traj), "trois suites de 500 lancers, fréquences finales proches de 0,5")
dedans = sum(abs(f - 0.5) < sqrt(0.25 / (alpha * n)) for t in traj for n, f in t if n >= 5) / sum(1 for t in traj for n, _ in t if n >= 5)
V.ok(dedans > 0.95, f"les trajectoires restent dans la bande ({dedans:.1%} des points)")
V.cle(Q["b5"], [False, True, True, CONC(Fr(1, 4), 100, Fr(1, 10)) == Fr(1, 4), False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — formules")
V.ok(len(Q["c1"]["droite"]) == 4 and len(set(Q["c1"]["droite"])) == 4, "quatre formules distinctes")

V.titre("c2 — sondage, δ = 0,05, α = 0,1")
V.ok(taille(Fr(1, 4), Fr(1, 10), Fr(1, 20)) == 1000, "n = 1 000")
V.saisies(Q["c2"], 1000)

V.titre("c3 — P(X ≤ 42), μ = 50, V = 16")
V.cle(Q["c3"], [BT(16, 8) == v for v in (Fr(1, 4), Fr(1, 8), Fr(1, 2), 2)])

V.titre("c4 — taille, V = 9, δ = 0,2, α = 0,05")
V.ok(taille(9, Fr(1, 20), Fr(1, 5)) == 4500 and taille(3, Fr(1, 20), Fr(1, 5)) == 1500, "n = 4 500 (1 500 avec l'écart type, erreur)")
V.saisies(Q["c4"], 4500)

V.titre("c5 — δ divisé par 2")
V.vf(Q["c5"], Fr(1, 4) / (Fr(1, 20) * (Fr(1, 10) / 2) ** 2) == 4 * Fr(1, 4) / (Fr(1, 20) * Fr(1, 10) ** 2))

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — paquets de café, μ = 250, σ = 4")
var = 16
V.saisies(Q["x1"], 16)
V.cle(Q["x2"], [BT(var, 10) == v for v in (Fr(16, 100), Fr(4, 10), Fr(16, 1000), Fr(84, 100))])
V.vf(Q["x3"], 1 - BT(var, 10) == Fr(84, 100))
V.cle(Q["x4"], [BT(var, 12) == v for v in (Fr(1, 9), Fr(1, 18), Fr(4, 3), Fr(1, 3))])
V.ok(4 / sqrt(64) == 0.5, "σ(M_64) = 0,5")
V.saisies(Q["x5"], 0.5)
V.ok(taille(var, Fr(1, 20), 1) == 320 and taille(4, Fr(1, 20), 1) == 80, "n = 320 (80 avec l'écart type, erreur)")
V.saisies(Q["x6"], 320)
V.cle(Q["x8"], [CONC(var, 320, 1) <= Fr(1, 20), False, taille(var, Fr(1, 20), Fr(1, 2)) == 4 * 320, False])

V.fin()
