# -*- coding: utf-8 -*-
"""Vérifications du quiz « Décroissance radioactive » (notion 437).

Équations nucléaires lues dans le LaTeX (^{A}_{Z}X) : conservation de A et Z, type reconnu automatiquement ;
demi-vies, activités, constantes radioactives, datations et facteurs de protection recalculés ; figures recoupées.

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
LN2 = math.log(2)
Z_ELEM = {"H": 1, "He": 2, "B": 5, "C": 6, "Sr": 38, "Y": 39, "Zr": 40, "Nb": 41, "Mo": 42, "Tc": 43, "Ba": 56,
          "Np": 93, "Am": 95, "Th": 90, "Ra": 88, "Pb": 82}


def noyaux(membre):
    """Liste de (A, Z, symbole) d'un membre LaTeX ; γ compte pour (0, 0)."""
    out = [(int(a), int(z), s) for a, z, s in re.findall(r"\^\{(\d+)\}_\{(-?\d+)\}\\mathrm\{(\w+)\}", membre)]
    out += [(0, 0, "gamma")] * membre.count(r"\gamma")
    return out


def equation(tex):
    g, d = re.split(r"\\to|\\longrightarrow", tex.strip("$"))
    return noyaux(g), noyaux(d)


def conserve(tex):
    g, d = equation(tex)
    return sum(a for a, _, _ in g) == sum(a for a, _, _ in d) and sum(z for _, z, _ in g) == sum(z for _, z, _ in d)


def type_desint(tex):
    g, d = equation(tex)
    (A1, Z1, _), = g
    A2, Z2, _ = d[0]                       # le noyau fils est écrit en premier
    if A2 == A1 - 4 and Z2 == Z1 - 2:
        return r"$\alpha$"
    if A2 == A1 and Z2 == Z1 + 1:
        return r"$\beta^-$"
    if A2 == A1 and Z2 == Z1 - 1:
        return r"$\beta^+$"
    if A2 == A1 and Z2 == Z1:
        return r"$\gamma$"
    return "?"


def symboles_ok(tex):
    return all(Z_ELEM.get(s, z) == z for _, z, s in sum(equation(tex), []) if s not in ("e", "gamma"))


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — strontium 94 sous la vallée")
n, z = POINTS["a1"]
V.ok(n + z == 94 and z == 38, "Sr 94 : N = 56, Z = 38")
import importlib.util  # noqa: E402
V.ok(n > V.FIGM._c.n_stable(z) + 4, f"N = {n} > bord de la vallée ({V.FIGM._c.n_stable(z) + 4:.1f}) : trop de neutrons")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)

V.titre("a3 — thorium 232 (α)")
V.ok(Z_ELEM["Ra"] == 90 - 2, "fils : Z = 88, radium")
V.saisies(Q["a3"], 232 - 4, tol=0.01)

V.titre("a4 — équations et types")
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    V.ok(conserve(g) and symboles_ok(g), f"{g} : A et Z conservés, symboles justes")
    V.ok(type_desint(g) == d, f"type {type_desint(g)}")

V.titre("a5")
eq_sr = re.search(r"\$.*?\$", Q["a5"]["choix"][0]).group(0)
V.ok(conserve(eq_sr) and symboles_ok(eq_sr), "Sr 90 -> Y 90 conservée")
V.ok(232 - 6 * 4 == 208 and 90 - 6 * 2 + 4 == 82, "famille du thorium : 6 α, 4 β-")
V.cle(Q["a5"], [conserve(eq_sr), False, False, True, 232 - 6 * 4 == 208 and 90 - 12 + 4 == 82])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — sodium 24")
b1 = POINTS["b1"]
a45 = b1["a0"] * 2 ** (-45 / b1["t12"])
V.ok(abs(a45 - 100) < 1e-9, f"A(45 h) = {a45}")
V.cle(Q["b1"], [True, False, False, False])
V.ok(all(t % 20 != 0 for t in (15, 30, 45)) and all(b1["a0"] / 2 ** k % 250 != 0 for k in (1, 2, 3)),
     "figure : lectures hors des lignes du quadrillage")
V.vf(Q["b2"], True)

V.titre("b3 — gallium 68")
b3 = POINTS["b3"]
V.ok(abs(b3["a0"] * 2 ** (-68 / b3["t12"]) - 70) < 1e-9 and 68 % 10 != 0 and 70 % 20 != 0, "A(68) = 70, hors des lignes")
V.saisies(Q["b3"], 68, tol=3)

V.titre("b5 — sodium 24, N0 = 3,0e15")
lam = LN2 / (15 * 3600)
A0 = lam * 3.0e15
V.ok(abs(lam - 1.28e-5) < 0.005e-5 and abs(A0 - 3.85e10) < 0.01e10, f"λ = {lam:.4e} s-1 ; A0 = {A0:.3e} Bq")
V.cle(Q["b5"], [True, abs(A0 - 3.9e10) / 3.9e10 < 0.02, abs(3.0e15 / 4 - 1.5e15) < 1, abs(2 ** (-10 / 15) - 0.63) < 0.005, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], False)

V.titre("c3 — carbone 14")
c3 = POINTS["c3"]
t = 5700 / LN2 * math.log(0.23 / 0.16)
V.ok(abs(t - c3["t"]) < 1e-6 and abs(t - 2984) < 1, f"t = {t:.1f} ans")
V.ok(0.16 > 0.23 / 2 and t < 5700, "moins d'une demi-vie")
V.saisies(Q["c3"], t, tol=30)

V.titre("c4 — protection")
V.ok([2, 3 ** 2, 2 ** 3, 2 ** 4] == [2, 9, 8, 16], "facteurs 2, 9, 8, 16")
V.ok(all(str(f) in d for f, d in zip((2, 9, 8, 16), Q["c4"]["droite"])), "réponses de l'associer")

V.titre("c5 — samarium 147")
tr = 1.06e11 / LN2 * math.log(1.030)
V.ok(abs(tr - 4.52e9) < 0.01e9, f"t = {tr:.3e} ans")
V.cle(Q["c5"], [abs(tr - 4.5e9) < 0.1e9, False, True, False, True])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — technétium 99m")
ex = POINTS["ex"]
eqs = [re.search(r"\$.*\$", c).group(0) for c in Q["x1"]["choix"]]
V.cle(Q["x1"], [conserve(e) and type_desint(e) == r"$\beta^-$" and "{-1}" in e for e in eqs])
V.ok(symboles_ok(eqs[0]), "Tc : Z = 43")
V.vf(Q["x2"], False)
a11 = 600 * 2 ** (-11 / 6)
V.ok(abs(a11 - ex["a"]) < 1e-9 and abs(a11 - 168.4) < 0.05, f"A(11 h) = {a11:.2f} MBq")
V.ok(11 % 5 != 0 and int(a11) // 100 * 100 != a11, "lecture hors des lignes")
V.saisies(Q["x3"], a11, tol=2)
lam = LN2 / (6 * 3600)
V.ok(abs(lam - 3.209e-5) < 0.001e-5, f"λ = {lam:.4e} s-1")
V.saisies(Q["x4"], lam, tol=2e-7)
N0 = 600e6 / lam
vals = [N0, 600e6 * lam, 600e6 / (LN2 / 6), 600e6 / (LN2 / 360)]
lus = [float(re.search(r"(\d+)\{,\}(\d+)", c).group(0).replace("{,}", ".")) * 10 ** int(re.search(r"10\^\{(\d+)\}", c).group(1))
       for c in Q["x5"]["choix"]]
V.ok(all(abs(l_ - v) / v < 0.005 for l_, v in zip(lus, vals)), f"N0 = {N0:.3e} ; distracteurs {[f'{v:.3e}' for v in vals[1:]]}")
V.cle(Q["x5"], [True, False, False, False])
V.saisies(Q["x6"], 0.50 * math.sqrt(16), tol=0.05)
t1 = math.log(100) / LN2 * 6
V.ok(abs(t1 - 39.9) < 0.1, f"t(1 %) = {t1:.2f} h")
V.cle(Q["x7"], [True, False, False, False])
V.cle(Q["x8"], [True, False, True, True, False])

V.fin()
