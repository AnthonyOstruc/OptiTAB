# -*- coding: utf-8 -*-
"""Vérifications du quiz « Probabilités conditionnelles et succession d'épreuves » (notion 179) : calculs exacts (fractions).

    python verif_quiz.py
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
d = lambda s: Fr(s)          # Fraction depuis une chaîne décimale


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — P_A(B)")
V.ok(d("0.2") / d("0.5") == d("0.4"), "0,2 / 0,5 = 0,4")
V.saisies(Q["a1"], 0.4)

V.titre("a2 — branche du second niveau")
V.vf(Q["a2"], False)

V.titre("a3 — probabilités totales")
PA, PAB, PAbB = d("0.3"), d("0.6"), d("0.2")
PB = PA * PAB + (1 - PA) * PAbB
V.ok(PB == d("0.32") and POINTS["a3"] == {"PA": 0.3, "PAB": 0.6, "PAbB": 0.2}, "P(B) = 0,32 (données de la figure)")
V.cle(Q["a3"], [PB == v for v in (d("0.32"), d("0.8"), d("0.18"), d("0.4"))])
V.ok("otGreen" not in FIG["a3_enonce"], "énoncé a3 sans réponse")

V.titre("a4 — test de dépistage")
PM, PMT, PMbT = d("0.05"), d("0.9"), d("0.15")
PT = PM * PMT + (1 - PM) * PMbT
V.ok(PM * PMT == d("0.045") and PT == d("0.1875") and PM * PMT / PT == d("0.24"), "0,045 ; 0,1875 ; 0,24")

V.titre("a5 — P_B(A)")
V.ok(PA * PAB / PB == Fr(9, 16), "P_B(A) = 9/16")
V.saisies(Q["a5"], 9 / 16)

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — indépendance")
V.cle(Q["b1"], [d("0.4") * d("0.5") == d("0.2"), d("0.2") == 0, d("0.4") + d("0.5") == 1, False])

V.titre("b2 — incompatibles")
V.vf(Q["b2"], False)

V.titre("b3 — P(Abar ∩ B)")
V.ok((1 - d("0.3")) * d("0.6") == d("0.42"), "0,7 × 0,6 = 0,42")
V.saisies(Q["b3"], 0.42)

V.titre("b4 — univers produit")
urne = {"R": d("0.4"), "B": d("0.6")}
roue = {1: d("0.5"), 2: d("0.25"), 3: d("0.25")}
issues = {(u, r): urne[u] * roue[r] for u, r in product(urne, roue)}
V.ok(sum(issues.values()) == 1, "somme des six issues = 1")
V.ok([issues[("R", 1)], issues[("B", 2)], issues[("R", 3)], issues[("B", 1)]] == [d("0.2"), d("0.15"), d("0.1"), d("0.3")], "0,2 ; 0,15 ; 0,1 ; 0,3")
V.ok(len(set(Q["b4"]["droite"])) == 4, "valeurs distinctes")

V.titre("b5 — trois tirs")
p = d("0.7")
chemins = {c: 1 for c in product("SE", repeat=3)}
proba = {c: (p if c[0] == "S" else 1 - p) * (p if c[1] == "S" else 1 - p) * (p if c[2] == "S" else 1 - p) for c in chemins}
deux = sum(v for c, v in proba.items() if c.count("S") == 2)
V.ok(deux == 3 * p ** 2 * (1 - p) == d("0.441"), "exactement 2 : 3 × 0,7² × 0,3 = 0,441")
V.ok(len(POINTS["b5"]) == 3 and all(ch.count("S") == 2 for ch in POINTS["b5"]), "figure b5 : 3 chemins verts")
V.ok(p ** 2 * (1 - p) == d("0.147"), "chaque chemin vert : 0,147 (figure)")
V.cle(Q["b5"], [p ** 3 == d("0.343"), 1 - (1 - p) ** 3 == d("0.973"), deux == p ** 2 * (1 - p), True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — traduire")
V.cle(Q["c1"], [True, False, False, False])

V.titre("c2 — P_O(F)")
V.ok(Fr(90, 90 + 60) == d("0.6") and Fr(90, 200) == d("0.45"), "P_O(F) = 0,6 (et non P_F(O) = 0,45)")
V.saisies(Q["c2"], 0.6)

V.titre("c3, c4 — suite p_{n+1} = 0,7 p_n + 0,1")
pn = d("0.5")
for _ in range(3):
    nxt = d("0.8") * pn + d("0.1") * (1 - pn)
    V.ok(nxt == d("0.7") * pn + d("0.1"), f"probabilités totales : p = {float(pn):.4f} → {float(nxt):.4f}")
    pn = nxt
V.cle(Q["c3"], [True, False, False, False])
l = d("0.1") / (1 - d("0.7"))
V.ok(l == Fr(1, 3), "ℓ = 1/3")
pn = d("0.9")
for _ in range(80):
    pn = d("0.7") * pn + d("0.1")
V.ok(abs(float(pn) - 1 / 3) < 1e-10, "la suite tend vers 1/3")
V.saisies(Q["c4"], 1 / 3)

V.titre("c5 — vrai ou faux")
V.cle(Q["c5"], [False, True, 1 - Fr(1, 2) ** 4 == Fr(15, 16), d("0.5") * d("0.4") == d("0.25"), True])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — site marchand")
PO, POA, PTA = d("0.6"), d("0.05"), d("0.03")
PA_ = PO * POA + (1 - PO) * PTA
V.ok(PO * POA == d("0.03"), "P(O ∩ A) = 0,03")
V.saisies(Q["x1"], 0.03)
V.cle(Q["x2"], [PA_ == v for v in (d("0.042"), d("0.04"), d("0.08"), d("0.03"))])
V.vf(Q["x3"], PO * PA_ == PO * POA)
V.ok((1 - PO) * PTA / PA_ == Fr(2, 7), "P_A(T) = 2/7")
V.saisies(Q["x4"], 2 / 7)
V.cle(Q["x5"], [PO * POA / PA_ == v for v in (Fr(5, 7), d("0.6"), d("0.05"), Fr(2, 7))])
pa = 1 - (1 - PA_) ** 10
V.ok(round(float(pa), 3) == 0.349, f"1 - 0,958^10 = {float(pa):.5f}")
V.saisies(Q["x6"], 0.349, tol=0.0006)
V.cle(Q["x8"], [PO * POA / PA_ + (1 - PO) * PTA / PA_ == 1, PA_ == (POA + PTA) / 2, PO * POA / PA_ > (1 - PO) * PTA / PA_, POA == PO * POA / PA_])

V.fin()
