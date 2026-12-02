# -*- coding: utf-8 -*-
"""Vérifications du quiz « Méthodes physiques d'analyse » (notion 433).

Beer-Lambert, Kohlrausch (table du cours), gaz parfait, nombres d'onde (table IR du cours), dilution et
concentration en masse : chaque valeur est recalculée ; les figures sont recoupées avec POINTS.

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


def nb(tex):
    """« $2{,}5 \\times 10^{-3}\\ \\mathrm{S}$ » -> 0.0025 (premier nombre, puissance de 10 éventuelle)."""
    t = tex.replace("{,}", ".").replace(r"\,", "")
    m = re.search(r"(-?\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{(-?\d+)\})?", t)
    return float(m.group(1)) * (10 ** int(m.group(2)) if m.group(2) else 1)


V.titre("structure")
V.structure()

# Table du cours (cours_434.txt)
LAMBDA = {"H3O+": 35.0, "HO-": 19.9, "SO4^2-": 16.0, "Ca^2+": 11.9, "Mg^2+": 10.6, "Cl-": 7.63, "K+": 7.35,
          "NH4+": 7.35, "NO3-": 7.14, "Na+": 5.01, "HCO3-": 4.45, "CH3COO-": 4.09}
IR = {"OH_acide": (2500, 3200), "CO_ester": (1700, 1740), "CH_aldehyde": (2650, 2800), "NH": (3100, 3500),
      "OH_lie": (3200, 3400), "CO_aldcet": (1650, 1730), "CH": (2800, 3100)}
COURS = (Path(__file__).resolve().parents[1] / "cours_434.txt").read_text(encoding="utf-8")
for ion, v in LAMBDA.items():
    V.ok(f"$\\ce{{{ion}}}$ | ${str(v).replace('.', '{,}')}" in COURS.replace("{,}0$", "{,}0$"), f"table : λ({ion}) = {v}")

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — couleur perçue (cercle du cours : bleu 430-490 nm opposé au jaune)")
V.ok("bleu" in FIG["a1_enonce"] and "430 – 490 nm" in FIG["a1_enonce"] and "jaune" in FIG["a1_enonce"], "cercle du cours")
V.ok(430 <= 450 <= 490, "450 nm dans le bleu")
V.cle(Q["a1"], [True, False, False, False])

V.titre("a2 — A = 1")
V.vf(Q["a2"], abs(10 ** -1 - 0.10) < 1e-12)

V.titre("a3 — étalonnage")
k, As = POINTS["a3"]
c = As / k
V.ok(abs(c - 0.275) < 1e-12 and "0{,}275" in FIG["a3_corrige"], f"c = {c:.4f} mmol/L (figure)")
V.ok(0.1 <= c <= 0.5 and all(abs(c - g) > 0.02 for g in (0.1, 0.2, 0.3, 0.4, 0.5)), "lecture dans la gamme, hors des étalons")
V.saisies(Q["a3"], c, tol=0.0005)

V.titre("a5 — Beer-Lambert")
A5 = 1.5e4 * 1.00 * 3.0e-5
V.ok(abs(A5 - 0.45) < 1e-12, f"A = {A5}")
V.cle(Q["a5"], [abs(A5 - 0.45) < 1e-12, False, True, abs(0.8 / 4 - 0.8 * 0.25) < 1e-12, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — conductance")
G = 2.5e-3 / 1.00
V.cle(Q["b1"], [abs(nb(ch) - G) < 1e-12 for ch in Q["b1"]["choix"]])
V.ok(abs(1.00 / 2.5e-3 - 400) < 1e-9, "R = 400 ohms (distracteur 4,0 × 10²)")

V.titre("b2 — tension alternative")
V.vf(Q["b2"], True)

V.titre("b3 — Kohlrausch, KCl 1,50 mmol/L")
sig = (LAMBDA["K+"] + LAMBDA["Cl-"]) * 1.50
V.ok(abs(sig - 22.47) < 1e-9, f"sigma = {sig:.3f} mS/m")
V.saisies(Q["b3"], sig, tol=0.05)

V.titre("b4 — conversions")
conv = [1.0e5, 250e-6, 25 + 273.15, 1013 * 100]
V.ok(all(abs(nb(d) - v) / v < 1e-9 for d, v in zip(Q["b4"]["droite"], conv)), "conversions SI")

V.titre("b5 — gaz et Kohlrausch")
autres = [v for i, v in LAMBDA.items() if i not in ("H3O+", "HO-")]
V.ok(max(autres) == 16.0, "16,0 au plus pour les autres ions")
R = 8.314
Vm = R * 293.15 / 1.013e5
V.ok(abs(Vm * 1e3 - 24.1) < 0.05, f"Vm = {Vm * 1e3:.2f} L/mol (indépendant du gaz)")
V.cle(Q["b5"], [True, False, True, min(35.0, 19.9) > max(autres), False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — spectre IR de l'alcool")
bandes = POINTS["c1"]
large = [b for b in bandes if b[1] >= 100]
V.ok(len(large) == 1 and IR["OH_lie"][0] <= large[0][0] <= IR["OH_lie"][1], "une seule bande large, dans O-H lié")
V.ok(not any(1650 <= b[0] <= 1750 and b[2] >= 40 for b in bandes), "pas de bande C=O")
V.cle(Q["c1"], [True, False, False, False])

V.titre("c2 — axe orienté vers la gauche")
V.vf(Q["c2"], True)

V.titre("c3 — nombre d'onde")
sigma = 1 / 5.80e-4
V.ok(round(sigma) == 1724 and IR["CO_ester"][0] <= sigma <= IR["CO_ester"][1], f"sigma = {sigma:.2f} cm-1, domaine C=O")
V.saisies(Q["c3"], round(sigma), tol=0.6)

V.titre("c4 — table IR")
attendu = [IR["OH_acide"], IR["CO_ester"], IR["CH_aldehyde"], IR["NH"]]
for d, (lo, hi) in zip(Q["c4"]["droite"], attendu):
    t = d.replace(r"\,", "")
    V.ok(f"${lo}$ à ${hi}" in t, f"{lo}-{hi} cm-1")

V.titre("c5")
V.cle(Q["c5"], [True, False, True, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — E124")
k, AS = POINTS["ex"]
V.ok(abs(k * 1e6 / 1.00 - 2.60e4) < 1e-6, "epsilon = 2,60 × 10⁴ L/mol/cm (ordre de grandeur réel du E124)")
gamme = [5, 10, 15, 20, 25, 30]
V.ok(max(k * g for g in gamme) <= 1.5, "gamme dans le domaine de validité")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], 620 <= 507 <= 750)  # « absorbe surtout le rouge » : faux
cS = AS / k
V.ok(abs(cS - 18.0) < 1e-9 and "18{,}0" in FIG["x3_corrige"], f"c_S = {cS:.4f} µmol/L (figure)")
V.ok(min(gamme) <= cS <= max(gamme) and all(abs(cS - g) > 1 for g in gamme), "lecture dans la gamme, hors des étalons")
V.saisies(Q["x3"], cS, tol=0.05)
F = 50.0 / 2.00
V.ok(F == 25, "F = 25")
csir = F * cS
V.saisies(Q["x5"], csir, tol=0.5)
V.cle(Q["x6"], [F == 25, abs(F * AS - 11.7) < 1e-9 and F * AS > 1.5, False, True, False])
cm = csir * 1e-6 * 604
vals = [cm, cS * 1e-6 * 604, csir * 1e-6 / 604, cm * 25]
V.ok(abs(cm - 0.2718) < 1e-4, f"c_m = {cm:.4f} g/L")
V.cle(Q["x7"], [abs(nb(ch) * (1e-3 if "mg" in ch else 1) - cm) / cm < 0.01 for ch in Q["x7"]["choix"]])
V.ok(all(abs(nb(ch) * (1e-3 if "mg" in ch else 1) - v) / v < 0.01 for ch, v in zip(Q["x7"]["choix"], vals)),
     "distracteurs : c_S, division par M, double dilution")
A20 = k * csir / 20
V.ok(abs(A20 - 0.585) < 1e-9 and A20 <= max(k * g for g in gamme), f"A = {A20:.4f}, dans la gamme")
V.saisies(Q["x8"], A20, tol=0.002)

V.titre("schémas ajoutés (énoncés et corrigés)")
lm, am = POINTS["e124"]
V.ok(abs(lm - 507) <= 1 and "507" in FIG["x1_corrige"], f"spectre E124 : λmax = {lm} nm")
V.ok("2{,}5$ mA" in FIG["b1_enonce"] and "1{,}00$ V" in FIG["b1_enonce"], "b1 : mesures de l'énoncé sur le montage")
V.ok(all((lo, hi) == IR[k] for (_, lo, hi), k in zip(POINTS["zir"], ("OH_acide", "NH", "CH_aldehyde", "CO_ester"))),
     "zones IR du schéma = table du cours")
V.ok("0{,}10" in FIG["a2_corrige"] and "10\\ \\%" in FIG["a2_corrige"], "a2 : 10 % transmis")

V.fin()
