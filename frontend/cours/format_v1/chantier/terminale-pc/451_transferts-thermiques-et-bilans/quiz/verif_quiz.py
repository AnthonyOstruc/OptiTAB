# -*- coding: utf-8 -*-
"""Vérifications du quiz « Transferts thermiques et bilans » (notion 451).

Toutes les réponses refaites par le calcul (R = e/(λS), couches accolées, loi de Newton, τ = mc/(hS) = R C,
Stefan-Boltzmann, albédo, bilans radiatifs), distracteurs reproduits, figures relues dans le code TikZ (parois et
profils à l'échelle, courbes calculées, une seule courbe conforme à la loi de Newton, barres à l'échelle),
énoncés sans vert, données absentes du cours et des exercices.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
SIGMA, CE = 5.67e-8, 4180


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def nombre(txt):
    """« 1{,}75 » -> 1.75 ; « 0{,}040 » -> 0.04."""
    return float(txt.replace("{,}", ".").replace("\\,", ""))


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_452.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("doudoune", "lampe chauffante", "astronaute", "sèche-cheveux", "cuillère", "fer à repasser", "canette",
            "bouillotte", "aluminium", "brasero", "toundra", "Mars", "refuge", "poêle", "4{,}0\\ \\mathrm{mm}",
            "1{,}5\\ \\mathrm{m^2}", "586", "2{,}9 \\times 10^{7}", "2{,}5 \\times 10^{-3}", "-15\\ ^\\circ",
            "250\\ ^\\circ", "8{,}0\\ \\mathrm{min}", "0{,}60\\ \\mathrm{W"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")
VERTS_STYLES = ("legV", "coteV", "boiteV", "recu", "otGreen", "GUIDE_V")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")

# ====================================================================== quiz 1
V.titre("a1 : la doudoune")
V.vf(Q["a1"], True)
V.ok("cellules d’air entre les plumes" in FIG["a1_corrige"] and "faible flux, par conduction" in FIG["a1_corrige"],
     "a1 : corrigé, air emprisonné et faible flux de conduction")

V.titre("a2 : reconnaître le rayonnement")
V.cle(Q["a2"], [True, False, False, True, False])
V.ok("astronaute" in Q["a2"]["choix"][3] and "lampe" in Q["a2"]["choix"][0], "a2 : rayonnement = lampe et astronaute (vide)")

V.titre("a3 : quelle paroi ?")
flux = []
for c in Q["a3"]["choix"]:
    m = re.search(r"\$(\d+)\\ \\mathrm\{(cm|mm)\}\$ \(\$\\lambda = ([\d{},]+)\$\)", c)
    e = int(m.group(1)) * (1e-2 if m.group(2) == "cm" else 1e-3)
    flux.append(nombre(m.group(3)) / e)
V.ok([round(v, 1) for v in flux] == [7.0, 250.0, 3.0, 0.5], f"a3 : λ/e = {[round(v, 2) for v in flux]} W/K")
V.cle(Q["a3"], [v == max(flux) for v in flux])
V.ok(sorted(round(v, 3) for v in POINTS["a3"].values()) == sorted(round(v, 3) for v in flux), "a3 : figure calculée avec les mêmes parois")
V.ok(all(t in FIG["a3_corrige"] for t in ("{$250$ W/K}", "{$7$ W/K}", "{$3$ W/K}", "{$0{,}5$ W/K}")), "a3 : valeurs affichées sur la figure")
V.ok(round(250 / 7, 1) == 35.7 and 0.25 / 0.004 > 60, "a3 : 35 fois plus que le béton, plus de 60 fois plus mince")
lam_beton = re.search(r"béton \$([\d{},]+)\$", cours)
V.ok(lam_beton and nombre(lam_beton.group(1)) == 1.75 and "verre $1{,}0$" in cours and "bois $0{,}15$" in cours
     and "laine de verre $0{,}040$" in cours, "a3 : conductivités identiques à celles du cours")

V.titre("a4 : une vitre simple")
p = POINTS["a4"]
R4 = 0.004 / (1.0 * 1.5)
phi4 = 0.5 / R4
V.ok(proche(phi4, 187.5, 1e-9) and proche(p["phi"], phi4), f"a4 : Φ = {phi4:.1f} W")
V.saisies(Q["a4"], phi4, tol=Q["a4"]["tolerance"])
V.ok(round(0.5 / (0.4 / 1.5), 1) == 1.9 and round(0.5 / (4 / 1.5), 2) == 0.19 and round(0.5 / 0.004) == 125,
     "a4 : distracteurs (cm, mm, surface oubliée)")
V.ok(all(t in Q["a4"]["enonce"] for t in ("1{,}5\\ \\mathrm{m^2}", "4{,}0\\ \\mathrm{mm}", "9{,}0", "8{,}5")) and
     all(t in FIG["a4_enonce"] for t in ("9{,}0", "8{,}5", "1{,}5", "4{,}0")), "a4 : mêmes données dans l'énoncé et la figure")

V.titre("a5 : double vitrage")
a = POINTS["a5"]
Rv, Ra = 0.004 / 1.5, 0.016 / (0.025 * 1.5)
R5 = 2 * Rv + Ra
phi5 = 16 / R5
dTa = Ra * phi5
V.ok(abs(dTa - 15.80) < 0.01 and proche(a["dTa"], dTa) and abs(phi5 - 37.04) < 0.01, f"a5 : Φ = {phi5:.2f} W, ΔT air = {dTa:.3f} K")
V.saisies(Q["a5"], dTa, tol=Q["a5"]["tolerance"])
V.ok(round(16 / 3, 1) == 5.3 and round(Rv * phi5, 1) == 0.1 and round(16 * Ra / (2 * 4 / 1.5 + Ra), 1) == 1.2
     and round(Ra / Rv) == 160, "a5 : distracteurs (tiers, une vitre, vitres en mm) et rapport 160")
X = FM.X5
V.ok(proche((X[2] - X[1]) / (X[1] - X[0]), 4.0) and proche(X[3] - X[2], X[1] - X[0]), "a5 : épaisseurs à l'échelle (16 mm = 4 × 4 mm)")
pr = a["profil"]
V.ok([round(T, 3) for _, T in pr] == [18.0, round(18 - a["dTv"], 3), round(2 + a["dTv"], 3), 2.0], "a5 : profil 18 → 2 °C, chute dans l'air")
V.ok(all(0 < 0.35 + 0.1 * T < 2.4 for _, T in pr), "a5 : profil dans la hauteur des vitres")

# ====================================================================== quiz 2
V.titre("b1 : au bout de τ")
V.vf(Q["b1"], False)
V.ok(proche(POINTS["b1"]["y_tau"], 20 + 40 * math.exp(-1)) and round(math.exp(-1), 2) == 0.37 and math.exp(-5) < 0.01,
     "b1 : 37 % de l'écart à τ, moins de 1 % à 5τ")

V.titre("b2 : la canette")
C = POINTS["b2"]["courbes"]


def g(expr, t):
    return eval(expr.replace("^", "**"), {"exp": math.exp, "x": t})


def newton(expr):
    ok0 = proche(g(expr, 0), 5, 1e-9)
    ok_eq = all(abs((g(expr, t + 1e-5) - g(expr, t - 1e-5)) / 2e-5 - (25 - g(expr, t)) / 12) < 1e-5 for t in (1, 5, 12, 30, 55))
    return ok0 and ok_eq


V.cle(Q["b2"], [newton(C[n]) for n in Q["b2"]["choix_figures"]])
V.ok(g(C["b2_a"], 60) > 25 and abs(g(C["b2_c"], 1e-3) - 5) < 1e-4 and g(C["b2_d"], 60) < g(C["b2_d"], 0),
     "b2 : droite qui dépasse 25 °C, départ à plat, courbe décroissante")
V.ok(proche(g(C["b2_b"], 12), 25 - 20 * math.exp(-1)) and "(axis cs:0,5) -- (axis cs:12,25)" in FIG["b2_corrige"],
     "b2 : tangente à l'origine jusqu'à 25 °C à t = τ = 12 min")

V.titre("b3 : constante de temps de la bouillotte")
tau3 = 1.5 * CE / 0.60
V.ok(proche(tau3, 10450, 1e-9), f"b3 : τ = {tau3:.0f} s = {tau3 / 3600:.3f} h")
V.saisies(Q["b3"], tau3 / 3600, tol=Q["b3"]["tolerance"])
V.ok(round(tau3 / 60) == 174 and round(0.60 / (1.5 * CE), 5) == 0.0001, "b3 : distracteurs (minutes, inverse)")

V.titre("b4 : la bouillotte au bout de 4 h")
T4 = 18 + 52 * math.exp(-4.0 / 2.9)
V.ok(abs(T4 - 31.09) < 0.01 and proche(POINTS["b4"]["T"], T4), f"b4 : T = {T4:.2f} °C")
V.saisies(Q["b4"], T4, tol=Q["b4"]["tolerance"])
V.ok(round(70 * math.exp(-4 / 2.9), 1) == 17.6 and round(18 + 52 * (1 - math.exp(-4 / 2.9)), 1) == 56.9,
     "b4 : distracteurs (écart oublié, mauvaise forme)")
V.ok("2.9" in FIG["b4_corrige"] and "{$4{,}0$ h : $31{,}1\\ ^\\circ$C}" in FIG["b4_corrige"], "b4 : courbe τ = 2,9 h et point affiché")

V.titre("b5 : la pièce en aluminium")
t5 = 8.0 * math.log(180 / 30)
V.ok(abs(t5 - 14.33) < 0.01 and proche(POINTS["b5"]["t"], t5), f"b5 : t = {t5:.3f} min")
V.saisies(Q["b5"], t5, tol=Q["b5"]["tolerance"])
V.ok(round(8 * math.log(4), 1) == 11.1 and round(math.log(6), 1) == 1.8, "b5 : distracteurs (air oublié, τ oublié) ; 48 = 8 × 6")
V.ok(round(20 + 180 * math.exp(-1)) == 86 and round(20 + 180 * math.exp(-2)) == 44, "b5 : contrôle à τ (86 °C) et 2τ (44 °C)")

# ====================================================================== quiz 3
V.titre("c1 : kelvins")
V.vf(Q["c1"], False)
V.ok(round((300 / 27) ** 4, -3) == 15000, "c1 : facteur 1,5 × 10⁴")

V.titre("c2 : neige et toundra")
e = POINTS["c2"]
V.ok(proche(e["abs_neige"], 75, 1e-9) and proche(e["abs_toundra"], 400, 1e-9) and round(400 / 75, 1) == 5.3, "c2 : 75 et 400 W/m², rapport 5,3")
V.cle(Q["c2"], ["multipliée par environ $5$" in c for c in Q["c2"]["choix"]])
V.ok(round(0.85 * 500 / (0.20 * 500), 2) == 4.25 and round(0.85 - 0.20, 2) == 0.65, "c2 : distracteurs (albédo pris pour l'absorbé, 65 %)")

V.titre("c3 : brasero")
P3 = SIGMA * 1.2 * (250 + 273.15) ** 4
V.ok(abs(P3 - 5096) < 1, f"c3 : P = {P3:.0f} W")
V.saisies(Q["c3"], P3 / 1e3, tol=Q["c3"]["tolerance"])
V.ok(round(SIGMA * 1.2 * 250 ** 4 / 1e3, 3) == 0.266 and round(P3 / (SIGMA * 1.2 * 250 ** 4)) == 19, "c3 : distracteur en °C, environ vingt fois trop petit")

V.titre("c4 : effet de serre")
V.cle(Q["c4"], [True, True, False, True, False])
V.ok(round((238 / SIGMA) ** 0.25) == 255 and 288 - 255 == 33, "c4 : 255 K sans effet de serre, 33 K d'écart")

V.titre("c5 : Mars")
m = POINTS["c5"]
T5 = ((1 - 0.25) * 586 / 4 / SIGMA) ** 0.25
V.ok(abs(T5 - 209.8) < 0.05 and proche(m["T"], T5), f"c5 : T = {T5:.2f} K")
V.saisies(Q["c5"], T5, tol=Q["c5"]["tolerance"])
V.ok(round((0.75 * 586 / SIGMA) ** 0.25, 1) == 296.7 and round((586 / 4 / SIGMA) ** 0.25, 1) == 225.5 and round(T5 - 273.15) == -63,
     "c5 : distracteurs (facteur 4, albédo, Celsius)")
V.ok("146{,}5" in FIG["c5_corrige"] and "109{,}9" in FIG["c5_corrige"] and round(0.25 * 146.5, 1) == 36.6
     and "36{,}6" in FIG["c5_corrige"], "c5 : reçu 146,5, réfléchi 36,6, absorbé 109,9")

# ====================================================================== épreuve
V.titre("Épreuve : une nuit au refuge")
x = POINTS["ex"]
ctx = V.QUIZ["quiz"][3]["contexte"]
V.ok(all(t in ctx for t in ("2{,}9 \\times 10^{7}", "2{,}5 \\times 10^{-3}", "18\\ ^\\circ", "-10\\ ^\\circ", "22\\ \\mathrm{h}")),
     "contexte : C, R, 18 °C, −10 °C, 22 h")
V.ok(all(t in FIG["ex_enonce"] for t in ("2{,}5 \\times 10^{-3}", "2{,}9 \\times 10^{7}", "18\\ ^\\circ", "-10\\ ^\\circ")),
     "contexte : mêmes données sur la figure")
V.ok(Q["x1"]["droite"] == ["Conduction", "Convection", "Rayonnement"] and "murs" in Q["x1"]["gauche"][0]
     and "monte" in Q["x1"]["gauche"][1] and "visage" in Q["x1"]["gauche"][2], "x1 : murs/conduction, air/convection, visage/rayonnement")
V.ok(all(t in FIG["x1_corrige"] for t in ("{conduction}", "{convection}", "{rayonnement}")), "x1 : les trois modes sur la figure")
vals = [float(re.search(r"\$(\d+)\\ ", c).group(1)) for c in Q["x2"]["choix"]]
V.ok(vals == [90, 510, 600, 0], f"x2 : choix {vals}")
V.cle(Q["x2"], [proche(v, (1 - 0.85) * 600, 1e-9) for v in vals])
V.ok(proche(x["abs"], 90), "x2 : figure, 90 W/m² absorbés")
phi = 28 / 2.5e-3
V.ok(proche(phi, 11200, 1e-6) and proche(x["phi"], phi), f"x3 : Φ = {phi:.0f} W")
V.saisies(Q["x3"], phi / 1e3, tol=Q["x3"]["tolerance"])
V.ok(round(8 / 2.5e-3 / 1e3, 1) == 3.2 and round(28 * 2.5e-3, 2) == 0.07, "x3 : distracteurs (écart 8 K, produit)")
tau = 2.5e-3 * 2.9e7
V.ok(proche(tau, 72500, 1e-6) and proche(x["tau"], tau), f"x4 : τ = {tau:.0f} s = {tau / 3600:.3f} h")
V.saisies(Q["x4"], tau / 3600, tol=Q["x4"]["tolerance"])
V.ok(round(tau / 60) == 1208, "x4 : distracteur en minutes")
V.ok(len(Q["x5"]["etapes"]) == 5 and "premier principe" in Q["x5"]["etapes"][0] and "condition initiale" in Q["x5"]["etapes"][4],
     "x5 : 5 étapes, du premier principe à la condition initiale")
T7 = -10 + 28 * math.exp(-9 * 3600 / tau)
V.ok(abs(T7 - 7.91) < 0.01 and proche(x["T7"], T7), f"x6 : T(7 h) = {T7:.3f} °C")
V.saisies(Q["x6"], T7, tol=Q["x6"]["tolerance"])
V.ok(round(18 * math.exp(-9 * 3600 / tau), 1) == 11.5 and round(18 - 28 * 9 * 3600 / tau, 1) == 5.5 and round(1 - math.exp(-9 * 3600 / tau), 2) == 0.36,
     "x6 : distracteurs (écart oublié, tangente) ; un peu plus du tiers de l'écart perdu")
E = 2.9e7 * (18 - T7)
V.ok(abs(E - 2.926e8) < 1e5 and proche(-x["Qnuit"], E), f"x7 : énergie cédée {E:.4g} J = {E / 3.6e6:.2f} kWh")
V.saisies(Q["x7"], E / 3.6e6, tol=Q["x7"]["tolerance"])
V.ok(round(phi * 9 / 1e3, 1) == 100.8 and round(2.9e7 * 28 / 3.6e6, 1) == 225.6 and round(E, -5) == 292600000,
     "x7 : distracteurs (flux constant, refroidissement complet, joules)")
M = SIGMA * 258.15 ** 4
V.ok(abs(M - 251.8) < 0.1 and proche(x["M_toit"], M), f"x8 : σT⁴ = {M:.2f} W/m²")
V.saisies(Q["x8"], M, tol=Q["x8"]["tolerance"])
V.ok(round(SIGMA * 15 ** 4, 5) == 0.00287, "x8 : distracteur en °C")
V.ok(f"{x['tau_h']:.4f}" in FIG["x6_corrige"] and "(axis cs:0,18) -- (axis cs:20.139,-10)" in FIG["x6_corrige"],
     "x6 : courbe τ = 20,14 h et tangente à l'origine jusqu'à l'asymptote")

V.fin()
