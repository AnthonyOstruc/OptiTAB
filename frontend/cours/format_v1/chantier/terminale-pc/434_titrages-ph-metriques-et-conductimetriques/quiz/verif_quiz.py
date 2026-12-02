# -*- coding: utf-8 -*-
"""Vérifications du quiz « Titrages pH-métriques et conductimétriques » (notion 434).

Les courbes des figures sont recalculées par le modèle chimique du cours (chimie_434.py) : V_E lu par la dérivée,
les tangentes ou l'intersection des droites ; équations contrôlées (éléments et charges, outils/quiz_chimie.py) ;
quantités, concentrations, pureté, indicateurs et incertitudes recalculés.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree, espece  # noqa: E402
import chimie_434 as CH  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def equations(texte):
    """Équations d'un texte ; une équation coupée en deux \\ce{…} (pour le téléphone) est recollée."""
    parts, res = ce(texte), []
    for f in parts:
        if f.lstrip().startswith(("->", "=", "<=>")) and res:
            res[-1] = res[-1] + " " + f
        else:
            res.append(f)
    return [f for f in res if "->" in f]


V.titre("structure")
V.structure()

V.titre("équations écrites dans le quiz (éléments et charges)")
tout = []
for q in V.QUIZ["quiz"]:
    for x in q["questions"]:
        for champ in ("enonce", "explication"):
            tout += equations(x.get(champ, ""))
tout += equations(EXO["contexte"])
for eq in tout:
    V.ok(equilibree(eq), f"{eq}")
V.ok(len(tout) >= 3, f"{len(tout)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)

V.titre("a3 — acide nitrique commercial")
at, z = espece("HNO3")
M = at["H"] * 1.008 + at["N"] * 14.007 + at["O"] * 15.999
V.ok(abs(M - 63.0) < 0.05, f"M(HNO3) = {M:.2f} g/mol")
c0 = 0.65 * 1.40 * 1.00e3 / 63.0
V.ok(abs(c0 - 14.444) < 1e-3, f"c0 = {c0:.3f} mol/L")
V.saisies(Q["a3"], round(c0, 1), tol=0.05)

V.titre("a5 — acide oxalique (a = 1, b = 2)")
c_ox = 0.100 * 12.0 / (2 * 10.0)
V.ok(abs(c_ox - 0.060) < 1e-12, f"c = {c_ox}")
V.cle(Q["a5"], [True, abs(c_ox * 10.0 - 2 * 0.100 * 12.0) < 1e-9, True, False, abs(c_ox - 6.0e-2) < 1e-12])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], True)

V.titre("b3 — acide benzoïque, extremum de la dérivée (courbe recalculée)")
b3 = POINTS["b3"]
ve_th = b3["ca"] * b3["va"] / b3["cb"]
dmax = max(b3["der"], key=lambda t: abs(t[1]))
V.ok(abs(ve_th - 13.0) < 1e-9 and abs(dmax[0] - 13.0) < 0.051, f"VE théorique {ve_th:.3f} ; pic de la dérivée en {dmax[0]}")
phe = CH.ph_acide_par_soude(13.0, b3["va"], b3["ca"], b3["cb"], b3["pka"])
V.ok(7.5 < phe < 8.5 and "8{,}0" in FIG["b3_corrige"], f"pH_E = {phe:.2f} (base faible)")
V.ok(abs(dmax[1] - 17.3) < 0.5, f"hauteur du pic {dmax[1]:.1f} (distracteur 17,3)")
V.saisies(Q["b3"], 13.0, tol=0.15)

V.titre("b4 — indicateurs : chaque pH_E dans une seule zone")
ZONES = {"phénolphtaléine": (8.2, 10.0), "rouge de méthyle": (4.2, 6.2), "bleu de bromothymol": (6.0, 7.6), "hélianthine": (3.1, 4.4)}
phE = [float(re.search(r"(\d+)\{,\}(\d)", g).group(0).replace("{,}", ".")) for g in Q["b4"]["gauche"]]
pe = CH.ph_acide_par_soude(10.0, 10.0, 0.100, 0.100, CH.PKA["CH3COOH"])
pn = CH.ph_base_par_acide(10.0, 10.0, 0.100, 0.100, CH.PKA["NH4+"])
V.ok(abs(pe - 8.7) < 0.06 and abs(pn - 5.3) < 0.06, f"pH_E éthanoïque {pe:.2f}, ammoniac {pn:.2f} (0,10 mol/L)")
for p, d in zip(phE, Q["b4"]["droite"]):
    dans = [n for n, (lo, hi) in ZONES.items() if lo <= p <= hi]
    V.ok(len(dans) == 1 and d.startswith(dans[0]), f"pH_E {p} -> {dans}")

V.titre("b5 — composition (mmol)")
n0, cb = 0.300, 0.0500
V.ok(abs(n0 / cb - 6.00) < 1e-12, "VE = 6,00 mL")
h4, na4 = max(n0 - cb * 4.00, 0), cb * 4.00
oh8 = max(cb * 8.00 - n0, 0)
V.cle(Q["b5"], [abs(h4 - 0.100) < 1e-12, abs(na4 - 0.200) < 1e-12, abs(oh8 - 0.400) < 1e-12, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2 — pentes (conductivités du cours)")
L = CH.LAMBDA
V.ok(L["K+"] < L["H3O+"] and L["K+"] + L["HO-"] > 0, "K+ moins conducteur que H3O+")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], True)

V.titre("c3 — intersection des droites (points recalculés)")
c3 = POINTS["c3"]
for v, s in c3["pts"]:
    n0, nk = c3["ca"] * c3["va"], c3["cb"] * v
    s2 = sum(L[i] * n for i, n in {"H3O+": max(n0 - nk, 0), "NO3-": n0, "K+": nk, "HO-": max(nk - n0, 0)}.items()) \
        / ((c3["va"] + c3["eau"] + v) / 1000) / 100
    V.ok(abs(s - s2) < 1e-12, f"sigma({v:.0f} mL) = {s:.4f} mS/cm") if v in (0.0, 8.0, 16.0) else None
ve3 = c3["ve"][0]
V.ok(abs(ve3 - 8.4) < 0.01, f"intersection en {ve3:.3f} mL (lecture 8,4)")
V.ok(all(abs(ve3 - v) > 0.3 for v, _ in c3["pts"]), "intersection entre deux mesures")
V.ok(max(s for _, s in c3["pts"]) < 2.0, "points dans le cadre")
cA = 0.100 * 8.4 / 10.0
V.saisies(Q["c3"], cA, tol=0.002)

V.titre("c4 — rôle des ions")
V.ok(Q["c4"]["droite"] == [r"$\ce{H3O+}$", r"$\ce{K+}$", r"$\ce{K+}$ et $\ce{HO-}$", r"$\ce{NO3-}$"], "rôles")
V.ok(len(set(Q["c4"]["droite"])) == 4, "réponses distinctes")

V.titre("c5 — incertitude")
zc = abs(4.85 - 5.00) / 0.06
V.ok(abs(zc - 2.5) < 1e-9, f"z = {zc:.2f}")
ur = lambda a, b, c: math.sqrt(a * a + b * b + c * c)  # noqa: E731
V.ok(ur(0.01, 0.02, 0.0025) < 2 * ur(0.01, 0.01, 0.0025), "doubler u(VE) ne double pas l'incertitude relative")
V.cle(Q["c5"], [True, True, zc <= 2, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — acide sulfamique")
at, z = espece("H2NSO3H")
M = at["H"] * 1.008 + at["N"] * 14.007 + at["S"] * 32.06 + at["O"] * 15.999
V.ok(abs(M - 97.1) < 0.05, f"M(H2NSO3H) = {M:.2f} g/mol")
ex = POINTS["ex"]
T = ex["tang"]
V.ok(abs(T["ve"] - 10.1) < 0.03, f"tangentes : VE = {T['ve']:.3f} mL")
V.ok(abs(T["phe"] - 7.0) < 0.1, f"pH_E = {T['phe']:.2f}")
V.ok(ZONES["bleu de bromothymol"][0] <= 7.0 <= ZONES["bleu de bromothymol"][1], "BBT convient")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.saisies(Q["x3"], 10.1, tol=0.15)
cA = 0.100 * 10.1 / 20.0
V.ok(abs(cA - ex["ca"]) < 1e-12, f"c_A = {cA} (courbe tracée avec la même valeur)")
V.saisies(Q["x5"], cA, tol=0.0003)
ohx = 0.100 * 15.0 - 0.100 * 10.1
V.saisies(Q["x6"], ohx, tol=0.005)
nf = 10 * 0.100 * 10.1e-3
m_ac = nf * 97.1
pct = 100 * m_ac / 1.00
V.ok(abs(pct - 98.07) < 0.01, f"pureté {pct:.2f} %")
vals = [pct, pct / 10, nf * 100, 2 * pct]
V.cle(Q["x7"], [abs(float(c.strip("$").split("\\")[0].replace("{,}", ".")) - pct) < 0.06 for c in Q["x7"]["choix"]])
V.ok(all(abs(float(c.strip("$").split("\\")[0].replace("{,}", ".")) - v) < 0.06 * max(1, v / 50)
         for c, v in zip(Q["x7"]["choix"], vals)), "distracteurs : facteur 10, oubli de M, double")
V.cle(Q["x8"], [True, False, True, T["phe"] > 7.2, True])

V.fin()
