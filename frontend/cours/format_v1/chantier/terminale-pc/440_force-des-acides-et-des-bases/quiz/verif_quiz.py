# -*- coding: utf-8 -*-
"""Vérifications du quiz « Force des acides et des bases » (notion 440).

pH, Ke, pKa, taux d'avancement, pourcentages (distribution), constantes de réaction recalculés ; cohérence du pH
mesuré de l'épreuve avec le pKa ; figures recoupées avec POINTS.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
KE = 1.0e-14


def x_eq(ka, c):
    return (-ka + math.sqrt(ka * ka + 4 * ka * c)) / 2


def pct_acide(ph, pka):
    return 100 / (1 + 10 ** (ph - pka))


def nb(tex):
    return float(re.search(r"-?\d+(?:\{,\}\d+)?", tex).group(0).replace("{,}", "."))


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], abs(-math.log10(1e-3) - (-math.log10(1e-2)) - 1) < 1e-12)

V.titre("a3 — [HO-] à pH 9,5")
ho = KE / 10 ** -9.5
V.ok(abs(ho - 3.162e-5) < 1e-8, f"[HO-] = {ho:.4e}")
V.saisies(Q["a3"], ho, tol=6e-7)

V.titre("a4 — pH de solutions fortes")
ph = [-math.log10(1e-3), 14 + math.log10(1e-3), 7.0, -math.log10(5e-3)]
V.ok(all(abs(nb(d) - round(p, 1)) < 1e-9 for d, p in zip(Q["a4"]["droite"], ph)), f"pH {[round(p, 2) for p in ph]}")
V.ok(len(set(Q["a4"]["droite"])) == 4, "valeurs distinctes")

V.titre("a5")
V.cle(Q["a5"], [abs(-math.log10(1e-2) - 2.0) < 1e-9, abs(14 + math.log10(1e-3) - 10.1) < 1e-9, False, True, True])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)

V.titre("b3 — acide nitreux")
h = 10 ** -2.47
ka = h * h / (2.0e-2 - h)
pka = -math.log10(ka)
V.ok(abs(pka - 3.16) < 0.005, f"Ka = {ka:.3e}, pKa = {pka:.3f}")
V.saisies(Q["b3"], round(pka, 2), tol=0.03)

V.titre("b4 — classement")
pkas = [nb(re.search(r"= ([\d{},]+)\$", e).group(1)) for e in Q["b4"]["etapes"]]
V.ok(pkas == sorted(pkas) and pkas == POINTS["b4"], f"pKa croissants : {pkas}")

V.titre("b5 — HNO2 + NH3")
K = 10 ** (9.2 - 3.2)
tau = h / 2.0e-2
V.ok(abs(K - 1e6) < 1 and abs(tau - 0.169) < 0.001, f"K = {K:.0e} ; τ = {tau:.3f}")
V.cle(Q["b5"], [K > 1e4, 9.2 > 3.2, False, abs(tau - 0.17) < 0.005, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], abs(pct_acide(3.2, 3.2) - 50) < 1e-9)

V.titre("c3 — HNO2 à pH 2,2")
p3 = pct_acide(2.2, 3.2)
V.ok(abs(p3 - 90.91) < 0.01 and POINTS["c3"] == dict(pka=3.2, ph=2.2), f"% HNO2 = {p3:.2f}")
V.saisies(Q["c3"], p3, tol=0.3)

V.titre("c4 — compositions")
att = [pct_acide(1.5, 3.2), 50.0, 100 - pct_acide(4.2, 3.2), 100 - pct_acide(5.0, 3.2)]
lus = [98, 50, 91, 98]
V.ok(all(abs(a - l_) < 0.6 for a, l_ in zip(att, lus)), f"pourcentages {[round(a, 1) for a in att]}")
V.cle(Q["c5"], [True, True, False, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — vitamine C")
ex = POINTS["ex"]
x = x_eq(10 ** -4.1, 1.0e-2)
V.ok(abs(-math.log10(x) - 3.07) < 0.005, f"pH calculé avec pKa 4,1 : {-math.log10(x):.3f} (mesuré 3,07)")
V.cle(Q["x1"], [-math.log10(1e-2) < 3.07, False, False, False])
V.vf(Q["x2"], abs(10 ** -4.1 - 7.9e-5) < 0.05e-5)
t = 10 ** -3.07 / 1e-2
V.ok(abs(t - 0.0851) < 0.0005, f"τ = {t:.4f}")
V.saisies(Q["x3"], t, tol=0.003)
hh = 10 ** -3.07
ka2 = hh * hh / (1e-2 - hh)
V.ok(abs(-math.log10(ka2) - 4.1) < 0.02, f"pKa recalculé : {-math.log10(ka2):.3f}")
V.ok(pct_acide(ex["ph_estomac"], ex["pka"]) > 99, f"estomac : {pct_acide(1.5, 4.1):.2f} % d'acide")
V.cle(Q["x5"], [True, False, False, False])
p6 = 100 - pct_acide(ex["ph_x6"], ex["pka"])
V.ok(abs(p6 - 75.97) < 0.01, f"% A- à pH 4,6 = {p6:.2f}")
V.saisies(Q["x6"], p6, tol=1)
K7 = 10 ** (6.4 - 4.1)
V.ok(abs(K7 - 199.5) < 0.1, f"K = {K7:.1f}")
V.cle(Q["x7"], [True, False, False, False])
ho = KE / hh
V.ok(abs(ho - 1.175e-11) < 0.01e-11, f"[HO-] = {ho:.3e}")
ph_dil = -math.log10(x_eq(10 ** -4.1, 1e-3))
V.ok(ph_dil - 3.07 < 0.9, f"pH après dilution ×10 : {ph_dil:.2f} (hausse < 1)")
V.cle(Q["x8"], [abs(ho - 1.2e-11) < 0.05e-11, abs(ph_dil - 4.07) < 1e-6, True, False, 4.1 < 6.4])

V.fin()
