# -*- coding: utf-8 -*-
"""Vérifications du quiz « Électrolyse et stockage de l'énergie » (notion 441).

Équations et demi-équations contrôlées (éléments, charges, électrons) ; loi de Faraday, volumes de gaz, durées,
énergies, rendements et épaisseur recalculés ; programme Python exécuté ; figures recoupées avec POINTS.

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


V.titre("structure")
V.structure()

V.titre("équations et demi-équations")
eqs = []
for q in V.QUIZ["quiz"]:
    for x in q["questions"]:
        eqs += equations(x["enonce"]) + equations(x.get("explication", ""))
        for k in ("choix", "etapes", "gauche", "droite"):
            for t in x.get(k, []):
                eqs += equations(t)
eqs = sorted(set(eqs))
for f in eqs:
    V.ok(equilibree(f), f)
V.ok(len(eqs) >= 10, f"{len(eqs)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2, a3")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)
V.cle(Q["a3"], [True, False, False, False])
V.ok("cathode" not in FIG["a3_enonce"] and "otGreenDark" in FIG["a3_corrige"], "énoncé sans réponse")
V.ok(equilibree("Sn^2+ + 2 Cl- -> Sn + Cl2"), "bilan de l'électrolyse")
V.cle(Q["a5"], [True, False, True, True, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], True)

V.titre("b3 — chromage")
ne = 2.0 * 1800 / F
m = ne / 3 * 52.0
V.ok(abs(m - 0.6466) < 0.001, f"m(Cr) = {m:.4f} g")
V.saisies(Q["b3"], m, tol=0.005)

V.titre("b4 — durée pour 0,50 L de O2")
n_o2 = 0.50 / 24
dt = 4 * n_o2 * F / 1.5
V.ok(abs(dt - 5361) < 1 and abs(dt / 60 - 89.4) < 0.1, f"Δt = {dt:.0f} s = {dt / 60:.1f} min")

V.titre("b5 — électrolyse de l'eau")
b5 = POINTS["b5"]
V.ok(abs(b5["VH2"] - 0.2238) < 0.001 and abs(b5["VO2"] - 0.1119) < 0.001, f"V(H2) = {b5['VH2']:.4f} L ; V(O2) = {b5['VO2']:.4f} L")
V.cle(Q["b5"], [1.5 * 1200 == 1800, abs(b5["VH2"] - 0.22) < 0.01, abs(b5["VO2"] - 0.22) < 0.01, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 à c4")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], True)
V.saisies(Q["c3"], 36 * 10, tol=1)
V.ok(len(set(Q["c4"]["droite"])) == 4, "conversions distinctes")

V.titre("c5 — rendement global")
eta = 1.0
for e in POINTS["c5"]:
    eta *= e
V.ok(abs(eta - 0.371) < 0.001 and "37{,}1" in FIG["c5_corrige"], f"η = {eta:.4f}")
V.cle(Q["c5"], [abs(eta - 0.37) < 0.005, False, True, False, equilibree("2 Cl- + 2 H2O -> Cl2 + H2 + 2 HO-")])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — nickelage")
ex = POINTS["ex"]
V.ok("+" not in re.findall(r"\\node\[signe[^]]*\] at \([^)]*\) \{(.)\}", FIG["ex_enonce"]), "énoncé : générateur sans signes")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.cle(Q["x3"], [True, False, False, False])
ne = 0.80 * 2700 / F
m = ne / 2 * 58.7
V.ok(abs(m - ex["m"]) < 1e-12 and abs(m - 0.657) < 0.001, f"m = {m:.4f} g")
V.saisies(Q["x5"], m, tol=0.005)
e_um = 0.92 * m / (8.9 * 25) * 1e4
V.ok(abs(e_um - 27.16) < 0.05 and abs(e_um - ex["e_um"]) < 1e-9, f"e = {e_um:.2f} µm")
V.saisies(Q["x6"], e_um, tol=0.5)
code = re.search(r"```python\n(.*?)```", Q["x7"]["enonce"], re.S).group(1)
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
sortie = tampon.getvalue().strip()
V.ok(sortie == "0.201 0.604", f"programme exécuté : {sortie}")
V.cle(Q["x7"], [c.strip("`") == sortie for c in Q["x7"]["choix"]])
fausses = [(round(m / 3, 3), round(m, 3)), (round(2 * 0.92 * m / 3, 3), round(2 * 0.92 * m, 3)),
           (round(0.92 * m / 6, 3), round(0.92 * m / 2, 3))]
V.ok([f"`{a} {b}`" for a, b in fausses] == Q["x7"]["choix"][1:], f"distracteurs {fausses}")
E = 2.5 * 0.80 * 2700
V.ok(abs(E - 5400) < 1e-9, f"E = {E} J")
V.cle(Q["x8"], [True, False, abs(E - 5.4e3) < 1, True, False])

V.fin()
