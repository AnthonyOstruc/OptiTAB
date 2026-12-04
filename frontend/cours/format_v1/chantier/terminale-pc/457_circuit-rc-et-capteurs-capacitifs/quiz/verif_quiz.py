# -*- coding: utf-8 -*-
"""Vérifications du quiz « Circuit RC et capteurs capacitifs » (notion 457).

Toutes les réponses refaites par le calcul (q = I Δt, pente de q(t) et de u(t), C = ε0 S / e, τ = RC, charge
u = E(1 − e^(−t/τ)), décharge U0 e^(−t/τ), τ à partir d'un point, étalonnage affine, capteur de déplacement,
minuterie : τ ln(U0/Us), courant moyen, changement de seuil et de capacité), distracteurs reproduits, programme Python
exécuté, figures relues (valeurs calculées = valeurs affichées), énoncés sans vert, données absentes du cours, des
exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import sys
from math import exp, log
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
EPS0 = 8.85e-12


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_458.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_396.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("25\\ \\mathrm{mA}", "2{,}0\\ \\mathrm{min}", "4{,}5\\ \\mathrm{mC}", "4{,}0\\ \\mathrm{cm^2}", "0{,}050\\ \\mathrm{mm}",
            "82\\ \\mu", "4{,}8", "33\\ \\mathrm{k", "47\\ \\mu", "24\\ \\mathrm{V}", "68e3", "22e-6", "1{,}5\\ \\mu\\mathrm{F}",
            "7{,}2\\ \\mathrm{V}", "5{,}4\\ \\mathrm{V}", "2{,}1\\ \\mathrm{s}", "1{,}5\\ \\mathrm{k", "148", "272",
            "2{,}0\\ \\mathrm{M", "4{,}0\\ \\mathrm{M", "22{,}1", "0{,}40\\ \\mathrm{mm}", "2{,}0\\ \\mathrm{cm^2}", "680",
            "100\\ \\mathrm{k\\Omega}", "3{,}0\\ \\mathrm{V}", "7{,}5\\ \\mathrm{V}", "15\\ \\mathrm{V}", "escalier", "syndic",
            "1\\,360", "120\\ \\mathrm{pF}", "4{,}5\\ \\mathrm{V}", "3{,}0\\ \\mathrm{mA}"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "coteV", "guideV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or q["figure_corrige"] in FIG for q in V.QUESTIONS), "toutes les figures de corrigé existent")

# ====================================================================== quiz 1
V.titre("a1 : charge transportée")
q1 = FM.A1["I"] * FM.A1["dt"]
V.ok(proche(q1, 3.0, 1e-12) and proche(0.025 * 2.0, 0.05), f"a1 : q = {q1} C ; 50 mC = durée laissée en minutes")
V.vf(Q["a1"], proche(q1, 0.050, 1e-9))
V.ok(proche(POINTS["a1"]["q"], q1, 1e-12), "a1 : figure, q final = 3,0 C")

V.titre("a2 : intensité lue sur q(t)")
i2 = FM.A2["q1"] * 1e-3 / FM.A2["t1"]
V.ok(proche(i2, 1.5e-3, 1e-12), f"a2 : i = {i2} A")
V.saisies(Q["a2"], i2 * 1e3, tol=0.05)
V.ok(proche(POINTS["a2"]["i"], i2, 1e-12), "a2 : figure, pente = 1,5 mA")
V.ok("ytick={0,1.5,3,4.5}" in FIG["a2_enonce"], "a2 : figure de l'énoncé graduée jusqu'à 4,5 mC")

V.titre("a3 : capacité d'un condensateur plan")
C3a = EPS0 * 4.0e-4 / 5.0e-5
V.ok(round(C3a * 1e12) == 71, f"a3 : C = {C3a:.4e} F")
d3 = [EPS0 * 4.0 / 5.0e-5, EPS0 * 4.0e-4 / 0.050, EPS0 * 5.0e-5 / 4.0e-4]
V.ok(round(d3[0] * 1e6, 2) == 0.71 and round(d3[1] * 1e12, 3) == 0.071 and round(d3[2] * 1e12, 1) == 1.1,
     "a3 : distracteurs 0,71 µF (cm²), 0,071 pF (mm), 1,1 pF (inverse)")
V.cle(Q["a3"], [True, False, False, False])
V.ok("0{,}050" in FIG["a3_enonce"] and "4{,}0" in FIG["a3_enonce"], "a3 : figure, e et S affichés")

V.titre("a4 : le condensateur")
V.cle(Q["a4"], [False, True, False, True, True])

V.titre("a5 : i = C du/dt")
pente = FM.A5["u1"] / FM.A5["t1"]
i5 = FM.A5["C"] * pente
V.ok(proche(pente, 4.0, 1e-12) and round(i5 * 1e6) == 328, f"a5 : pente {pente} V/s, i = {i5 * 1e6:.1f} µA")
V.ok(round(FM.A5["C"] * FM.A5["u1"] * 1e6) == 394 and round(FM.A5["C"] / 4.0 * 1e6, 1) == 20.5,
     "a5 : distracteurs 394 (C u) et 20,5 (C / pente)")
V.saisies(Q["a5"], i5 * 1e6, tol=4)
V.ok(proche(POINTS["a5"]["i"], i5, 1e-12) and proche(POINTS["a5"]["pente"], pente, 1e-12), "a5 : figure, pente et intensité")

# ====================================================================== quiz 2
V.titre("b1 : charge à t = τ")
tau1 = FM.B1["R"] * FM.B1["C"]
u1 = FM.B1["E"] * (1 - exp(-1))
V.ok(round(tau1, 2) == 1.55 and round(u1, 1) == 15.2 and round(5 * tau1, 1) == 7.8, f"b1 : τ = {tau1:.4f} s, u(τ) = {u1:.3f} V")
V.vf(Q["b1"], proche(u1, FM.B1["E"], 1e-6))
V.ok(proche(POINTS["b1"]["tau"], tau1, 1e-12) and proche(POINTS["b1"]["u1"], u1, 1e-9), "b1 : figure, τ et u(τ)")

V.titre("b2 : ordre de la démonstration")
et = Q["b2"]["etapes"]
V.ok("mailles" in et[0] and "Ohm" in et[1] and "C\\,\\dfrac" in et[2] and "y' = a\\,y + b" in et[3] and "u(0) = 0" in et[4],
     "b2 : mailles → Ohm → i = C du/dt → équation → résolution")

V.titre("b3 : programme Python exécuté")
code = Q["b3"]["enonce"].split("```python")[1].split("```")[0]
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
lignes = tampon.getvalue().strip().splitlines()
V.ok(lignes == ["1.5 2.8", "2.99 3.9", "4.49 4.3"], f"b3 : sortie {lignes}")
V.ok(Q["b3"]["choix"][0] == f"`{lignes[-1]}`", "b3 : bonne réponse = dernière ligne")
tau3 = 68e3 * 22e-6
V.ok(Q["b3"]["choix"][1] == f"`{round(3 * tau3, 2)} {round(4.5 * exp(-3), 1)}`" and Q["b3"]["choix"][2] == "`3 4.3`"
     and Q["b3"]["choix"][3] == f"`{round(3 * tau3, 2)} 4.5`", "b3 : distracteurs = décharge, k au lieu de t, 100 %")
V.cle(Q["b3"], [True, False, False, False])

V.titre("b4 : décharge, τ puis R")
tau4 = FM.B4["R"] * FM.B4["C"]
V.ok(proche(tau4, 18e-3, 1e-12) and proche(POINTS["b4"]["tau_ms"], 18.0, 1e-9), f"b4 : τ = {tau4 * 1e3:.3f} ms")
V.ok(round(POINTS["b4"]["u37"], 1) == 3.7, "b4 : 37 % de 10 V = 3,7 V")
R4 = 18e-3 / 1.5e-6
V.ok(proche(R4, 12e3, 1e-6) and 17e-3 / 1.5e-6 / 1e3 > 11.3 and 19e-3 / 1.5e-6 / 1e3 < 12.7,
     "b4 : R = 12 kΩ ; lectures de 17 à 19 ms dans la tolérance")
V.saisies(Q["b4"], R4 / 1e3, tol=0.7)

V.titre("b5 : τ à partir d'un seul point")
r5 = FM.B5["u"] / FM.B5["E"]
tau5 = FM.B5["t"] / log(1 / (1 - r5))
V.ok(proche(r5, 0.75, 1e-12) and round(tau5, 2) == 1.51, f"b5 : τ = {tau5:.4f} s")
V.ok(round(FM.B5["t"] / log(1 / 0.75), 1) == 7.3 and round(FM.B5["t"] * log(4), 2) == 2.91,
     "b5 : distracteurs 7,3 (e^(−t/τ) = 0,75) et 2,91 (× ln 4)")
V.ok(round(FM.B5["E"] * (1 - exp(-1)), 2) == 4.55 and FM.B5["t"] / tau5 > 1, "b5 : à τ, 4,55 V < 5,4 V : cohérent")
V.saisies(Q["b5"], tau5, tol=0.02)
V.ok(proche(POINTS["b5"]["tau"], tau5, 1e-9), "b5 : figure, τ affiché = calcul")

# ====================================================================== quiz 3
V.titre("c1 : intensité à la fermeture")
I0 = FM.C1["E"] / FM.C1["R"]
V.ok(proche(I0, 3.0e-3, 1e-12) and proche(POINTS["c1"]["I0"], I0 * 1e3, 1e-9), f"c1 : i(0) = {I0 * 1e3} mA")
V.vf(Q["c1"], True)

V.titre("c2 : capteurs ↔ grandeur qui varie")
g, d = Q["c2"]["gauche"], Q["c2"]["droite"]
V.ok("Accéléromètre" in g[0] and "distance" in d[0] and "humidité" in g[1] and "permittivité" in d[1]
     and "glisse" in g[2] and "surface" in d[2] and "résistance" in g[3] and "\\tau" in d[3],
     "c2 : accéléromètre/e, humidité/ε, glissement/S, mesure/τ")

V.titre("c3 : étalonnage du capteur de pression")
C3m = FM.C3["tau"] / FM.C3["R"] * 1e12
k3 = (FM.C3["C7"] - FM.C3["C0"]) / 7
P3 = (C3m - FM.C3["C0"]) / k3
V.ok(proche(C3m, 136, 1e-9) and proche(k3, 4.0, 1e-12) and proche(P3, 4.0, 1e-9), f"c3 : C = {C3m} pF, P = {P3} bar")
V.ok(proche(C3m / k3, 34, 1e-9) and proche(C3m - FM.C3["C0"], 16, 1e-9), "c3 : distracteurs 34 (sans ordonnée) et 16")
V.saisies(Q["c3"], P3, tol=0.1)
V.ok(proche(POINTS["c3"]["P"], P3, 1e-9) and proche(POINTS["c3"]["C"], C3m, 1e-9), "c3 : figure, point (4,0 bar ; 136 pF)")

V.titre("c4 : R doublée et C divisée par 4")
V.ok(proche((2 * 1) * (1 / 4), 0.5), "c4 : τ' = τ / 2")
V.cle(Q["c4"], [True, False, False, False])

V.titre("c5 : capteur de déplacement")
Cr = EPS0 * FM.C5["S"] / FM.C5["e"]
taur = FM.C5["R"] * Cr
C2 = FM.C5["tau2"] / FM.C5["R"]
e2 = EPS0 * FM.C5["S"] / C2 * 1e3
V.ok(proche(Cr * 1e12, 4.425, 1e-6) and round(taur * 1e6, 1) == 17.7 and proche(C2 * 1e12, 5.525, 1e-6) and round(e2, 2) == 0.32,
     f"c5 : C = {Cr * 1e12:.3f} pF, τ = {taur * 1e6:.2f} µs, C' = {C2 * 1e12:.3f} pF, e' = {e2:.4f} mm")
V.ok(round(0.40 - e2, 2) == 0.08, "c5 : déplacement 0,08 mm (distracteur)")
V.saisies(Q["c5"], e2, tol=0.01)
V.ok(proche(POINTS["c5"]["e2_mm"], e2, 1e-6) or proche(POINTS["c5"]["e2_mm"] * 1e3, e2, 1e-6), "c5 : figure, e' affiché = calcul")

# ====================================================================== épreuve
V.titre("Épreuve : la minuterie d'escalier")
U0, C, R, Us, Us2 = FM.EX["U0"], FM.EX["C"], FM.EX["R"], FM.EX["Us"], FM.EX["Us2"]
tau = R * C
q0 = C * U0
V.ok(round(q0, 4) == 0.0102 and round(0.680 * 15, 1) == 10.2 and round(C / U0 * 1e5, 1) == 4.5 and round(U0 / C / 1e4, 1) == 2.2,
     f"x1 : q = {q0} C ; distracteurs 10 C, 4,5e-5 C, 2,2e4 C")
V.cle(Q["x1"], [True, False, False, False])
V.ok(proche(tau, 68, 1e-9) and proche(FM.TAU, tau, 1e-12), f"x2 : τ = {tau} s")
V.saisies(Q["x2"], tau, tol=0.5)
u_tau, i0 = U0 * exp(-1), U0 / R
V.ok(round(u_tau, 1) == 5.5 and round(U0 * (1 - exp(-1)), 1) == 9.5 and proche(i0, 1.5e-4, 1e-12) and proche(5 * tau, 340, 1e-9),
     f"x3 : u(τ) = {u_tau:.2f} V, i(0) = {i0 * 1e3} mA, 5τ = 340 s")
V.cle(Q["x3"], [True, False, True, False, True])
V.ok(proche(POINTS["x3"]["u1"], u_tau, 1e-9), "x3 : figure, point (τ ; 5,5 V)")
ts = tau * log(U0 / Us)
V.ok(round(ts, 1) == 109.4 and proche(U0 * exp(-ts / tau), Us, 1e-9), f"x4 : extinction à {ts:.2f} s")
V.saisies(Q["x4"], ts, tol=2)
V.ok(proche(POINTS["x4"]["ts"], ts, 1e-9), "x4 : figure, extinction à 109 s")
t5 = 2 * R * C * log(U0 / Us)
V.ok(round(t5) == 219 and proche(t5, 2 * ts, 1e-9) and round(2 * R * C) == 136, f"x5 : R = 200 kΩ → τ = 136 s, {t5:.1f} s")
V.cle(Q["x5"], [True, False, False, False])
dq = C * (U0 - Us)
im = dq / ts
V.ok(round(dq * 1e3, 2) == 8.16 and round(im * 1e6, 1) == 74.6 and round(q0 / ts * 1e6, 1) == 93.2
     and round(Us / R * 1e6) == 30 and round(U0 / R * 1e6) == 150, f"x6 : Δq = {dq * 1e3:.2f} mC, i_moy = {im * 1e6:.2f} µA")
V.saisies(Q["x6"], im * 1e6, tol=1.5)
V.ok(proche(POINTS["x6"]["dq"], dq, 1e-12) and proche(POINTS["x6"]["ts"], ts, 1e-9), "x6 : figure, Δq et durée")
t75 = tau * log(U0 / Us2)
V.ok(round(t75) == 47 and round(ts / t75, 2) == 2.32, f"x7 : seuil 7,5 V → {t75:.2f} s, rapport {ts / t75:.3f}")
V.vf(Q["x7"], proche(ts / t75, Us2 / Us, 0.01))
V.ok(proche(POINTS["x7"]["t75"], t75, 1e-9) and proche(POINTS["x7"]["t3"], ts, 1e-9), "x7 : figure, 47 s et 109 s")
t8 = 2 * tau * log(U0 / Us)
V.ok(round(2 * tau) == 136 and round(t8) == 219 and round(2 * C * U0, 4) == 0.0204, f"x8 : τ' = 136 s, {t8:.1f} s, q' = 0,0204 C")
V.cle(Q["x8"], [True, True, True, False, False])
V.ok(proche(POINTS["x8"]["t2"], t8, 1e-9), "x8 : figure, extinction à 219 s avec 2C")

V.fin()
