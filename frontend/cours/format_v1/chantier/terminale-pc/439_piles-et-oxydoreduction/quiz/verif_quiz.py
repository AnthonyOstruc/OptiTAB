# -*- coding: utf-8 -*-
"""Vérifications du quiz « Piles et oxydoréduction » (notion 439).

Équations et demi-équations contrôlées (éléments et charges, électrons compris) ; capacités, réactif limitant,
loi de Faraday et énergies recalculés ; polarités déduites du signe de l'affichage ; programme Python exécuté.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
F = 96500


def equations(texte):
    parts, res = ce(texte), []
    for f in parts:
        if f.lstrip().startswith(("->", "=", "<=>")) and res:
            res[-1] = res[-1] + " " + f
        else:
            res.append(f)
    return [f for f in res if "->" in f or "=" in f]


def pole_plus(borne_V, borne_COM, affichage):
    return borne_V if affichage > 0 else borne_COM


V.titre("structure")
V.structure()

V.titre("équations et demi-équations (éléments et charges)")
eqs = []
for q in V.QUIZ["quiz"]:
    for x in q["questions"]:
        eqs += equations(x["enonce"]) + equations(x.get("explication", ""))
        for k in ("etapes", "gauche", "droite"):
            for t in x.get(k, []):
                eqs += equations(t)
eqs = sorted(set(eqs))
for f in eqs:
    V.ok(equilibree(f), f)
V.ok(len(eqs) >= 8, f"{len(eqs)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)

V.titre("a3 — NO3-/NO")
n = 3
V.ok(equilibree(f"NO3- + 4 H+ + {n} e- = NO + 2 H2O"), "n = 3 : charges +3 - 3 = 0")
V.ok(not equilibree("NO3- + 4 H+ + 2 e- = NO + 2 H2O"), "n = 2 faux")
V.saisies(Q["a3"], n, tol=0.01)

V.titre("a4 — cuivre et acide nitrique")
V.ok(equilibree("3 Cu + 2 NO3- + 8 H+ -> 3 Cu^2+ + 2 NO + 4 H2O"), "bilan équilibré")
V.ok(-2 + 8 == 6 == 3 * 2, "charge +6 de chaque côté")

V.titre("a5")
V.ok(12 - 2 == 10, "Mg2+ : 10 électrons, comme le néon")
V.cle(Q["a5"], [True, True, False, True, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)

V.titre("b3 — pile fer-cuivre")
b3 = POINTS["b3"]
V.ok(pole_plus("Cu", "Fe", b3["U"]) == "Cu", "affichage positif : V (cuivre) sur le pôle +")
V.ok("COM" in FIG["b3_enonce"] and "+0{,}78" in FIG["b3_enonce"], "figure : bornes et affichage")
V.ok("électrons" not in FIG["b3_corrige"], "voltmètre : pas de courant dessiné")
V.cle(Q["b3"], [True, False, False, False])
V.ok(equilibree("Fe + Cu^2+ -> Fe^2+ + Cu"), "équation de fonctionnement")
V.cle(Q["b5"], [True, True, False, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], 1 * 3600 == 3600)

V.titre("c3 — capacité")
qc = 2 * 0.25 * 0.0400 * F
V.ok(abs(qc - 1930) < 1e-6, f"Q = {qc} C ({qc / 3600:.2f} A.h)")
V.saisies(Q["c3"], qc, tol=10)

V.titre("c5 — Faraday")
q5 = 0.10 * 1800
ne = q5 / F
mcu, mfe = ne / 2 * 63.5, ne / 2 * 55.8
V.ok(q5 == 180 and abs(ne - 1.87e-3) < 0.01e-3, f"n(e-) = {ne:.3e}")
V.ok(abs(mcu - 0.0592) < 0.001 and abs(mfe - 0.0520) < 0.001, f"m(Cu) = {mcu:.4f} g ; m(Fe) = {mfe:.4f} g")
V.cle(Q["c5"], [q5 == 180, abs(ne - 1.9e-3) < 0.05e-3, abs(mcu - 0.12) < 0.01, abs(mfe * 1000 - 52) < 1, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — pile étain-argent")
ex = POINTS["ex"]
V.ok(pole_plus("Sn", "Ag", ex["U"]) == "Ag", "affichage négatif : COM (argent) sur le pôle +")
V.ok("électrons" not in FIG["x1_corrige"] and "otMuted!22" in FIG["ex_enonce"], "voltmètre sans courant ; électrode d'argent grise")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.cle(Q["x3"], [equilibree(e) and "e-" not in e and e.startswith("Sn +") for c in Q["x3"]["choix"] for e in ce(c)])
nsn = ex["m_Sn"] / ex["M_Sn"]
nag = ex["c_Ag"] * ex["V"]
xmax = min(nsn / 1, nag / 2)
V.ok(xmax == nag / 2 and abs(xmax - 2.0e-3) < 1e-12, f"Ag+ limitant : x_max = {xmax:.2e} mol (Sn : {nsn:.4e})")
qx = 2 * xmax * F
V.ok(abs(qx - 386) < 0.5, f"Q = {qx:.1f} C")
V.saisies(Q["x5"], qx, tol=3)
code = re.search(r"```python\n(.*?)```", Q["x6"]["enonce"], re.S).group(1)
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
sortie = tampon.getvalue().strip()
V.ok(sortie == "386 0.11 21.4", f"programme exécuté : {sortie}")
V.cle(Q["x6"], [c.strip("`") == sortie for c in Q["x6"]["choix"]])
fausses = [2 * nsn * F, 2 * nag * F, nag / 2 * F]
V.ok([round(v) for v in fausses] == [1951, 772, 193], "distracteurs : étain limitant, coefficient oublié, n oublié")
q7 = ex["I"] * ex["duree_h"] * 3600
m7 = q7 / F * ex["M_Ag"] * 1000
V.ok(abs(q7 - 36) < 1e-9 and abs(m7 - 40.25) < 0.05, f"m(Ag) = {m7:.2f} mg")
V.saisies(Q["x7"], m7, tol=1)
E = qx * 0.94
V.ok(abs(E - 363) < 1, f"E = {E:.0f} J")
V.cle(Q["x8"], [True, abs(E - 3.6e2) < 10, False, True, False])

V.fin()
