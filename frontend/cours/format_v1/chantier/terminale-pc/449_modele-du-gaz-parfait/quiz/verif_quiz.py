# -*- coding: utf-8 -*-
"""Vérifications du quiz « Modèle du gaz parfait » (notion 449).

Toutes les réponses refaites par le calcul (pV = nRT, deux états, masse molaire, facteur Z, bilan de matière des
ballons), distracteurs reproduits, figures relues dans le code TikZ (nombre de molécules, flèches plus longues au
chaud, forces pressantes à l'échelle, barres en kelvins, cube de 7,0 m³ et bouteille à la même échelle, droite
p(θ) qui coupe l'axe à −273,15 °C), données absentes du cours et des exercices.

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
R = 8.314


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def val(choix):
    """« $4{,}4 \\times 10^{2}\\ \\mathrm{mol}$ » -> 440 ; « $0{,}44\\ \\mathrm{mol}$ » -> 0.44."""
    m = re.search(r"\$(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ ", choix)
    v = float(m.group(1).replace("{,}", "."))
    return v * 10 ** int(m.group(2)) if m.group(2) else v


def fleches(code, style):
    motif = r"\\draw\[" + re.escape(style) + r"\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)"
    return [tuple(map(float, m)) for m in re.findall(motif, code)]


def longueur(fl):
    return math.hypot(fl[2] - fl[0], fl[3] - fl[1])


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_450.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("bocal", "confiture", "football", "chips", "gazéificateur", "propane", "fête",
            "150\\ \\mathrm{bar}", "700\\ \\mathrm{bar}", "85{,}662", "5{,}6\\ \\mathrm{L}", "13\\ \\mathrm{kg}",
            "1{,}05 \\times 10^{5}", "27\\ ^\\circ", "8{,}0\\ \\mathrm{cm}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")

# ====================================================================== quiz 1
V.titre("a1 : masse volumique")
V.vf(Q["a1"], True)
p = POINTS["a1"]
V.ok(p["nB"] == 2 * p["nA"] == 10, f"a1 : {p['nA']} molécules dans A, {p['nB']} dans B")
V.ok(FIG["a1_enonce"].count("\\node[mol]") == 15, "a1 : 15 molécules dessinées (5 + 10)")
V.ok(len(set(FIG["a1_enonce"].split("\\draw[vit]")[1:])) == 15, "a1 : une flèche vitesse par molécule")

V.titre("a2 : interprétations")
V.ok(len(Q["a2"]["gauche"]) == 4, "a2 : 4 paires")
V.ok("chocs" in Q["a2"]["droite"][0] and "agitation" in Q["a2"]["droite"][1] and "unité de volume" in Q["a2"]["droite"][2]
     and "arrêt" in Q["a2"]["droite"][3], "a2 : pression-chocs, température-agitation, ρ-molécules par volume, 0 K-arrêt")

V.titre("a3 : flacon au soleil")
V.cle(Q["a3"], [True, False, True, False, True])
p = POINTS["a3"]
V.ok(p["L_chaud"] > p["L_froid"], "a3 : vitesses plus grandes au soleil (flèches plus longues)")
moities = FIG["a3_corrige"].split("{avant}")
V.ok(moities[0].count("\\node[mol]") == 12, "a3 : mêmes 6 molécules dans les deux boîtes")

V.titre("a4 : bocal")
p = POINTS["a4"]
S = math.pi * (p["d"] / 2) ** 2
F = (p["p_ext"] - p["p_int"]) * S
V.ok(abs(F - 157.33) < 0.01, f"a4 : F = {F:.2f} N")
V.saisies(Q["a4"], F, tol=Q["a4"]["tolerance"])
V.ok(round(313 * S, 2) == 1.57 and round((p["p_ext"] - p["p_int"]) * math.pi * p["d"] ** 2) == 629
     and round(p["p_ext"] * S) == 509 and round(p["p_int"] * S) == 352, "a4 : distracteurs 1,57 / 629 N ; forces 509 et 352 N")
fo, fn = fleches(FIG["a4_corrige"], "vecO"), fleches(FIG["a4_corrige"], "vecN")
x, y = p["lid"]
V.ok(len(fo) == 1 and fo[0][:2] == (x, y) and fo[0][3] < y and proche(longueur(fo[0]), p["le"], 2e-3),
     "a4 : force de l'air extérieur depuis le centre du couvercle, vers le bas, à l'échelle")
V.ok(len(fn) == 1 and fn[0][:2] == (x, y) and fn[0][3] > y and proche(longueur(fn[0]), p["li"], 2e-3),
     "a4 : force de l'air enfermé depuis le centre du couvercle, vers le haut, à l'échelle")
V.ok(abs(longueur(fo[0]) / longueur(fn[0]) - p["p_ext"] / p["p_int"]) < 0.005, "a4 : rapport des flèches = rapport des pressions")
V.ok(fo[0][3] > 1.0, "a4 : la flèche vers le bas reste dans l'air, au-dessus de la confiture")

V.titre("a5 : 27 → 54 °C")
p = POINTS["a5"]
r5 = p["T2"] / p["T1"]
V.ok(abs(r5 - 1.0900) < 1e-3, f"a5 : rapport = {r5:.4f}")
V.saisies(Q["a5"], r5, tol=Q["a5"]["tolerance"])
for T in (p["T1"], p["T2"]):
    V.ok(f"rectangle ({T * p['k']:.3f}," in FIG["a5_corrige"], f"a5 : barre de {T} K à l'échelle")
V.ok(f"({p['T0'] * p['k']:.3f},0.120) -- ({p['T0'] * p['k']:.3f},1.620)" in FIG["a5_corrige"], "a5 : repère 0 °C à 273,15 K")

# ====================================================================== quiz 2
V.titre("b1 : isotherme")
V.vf(Q["b1"], True)
p = POINTS["b1"]
V.ok(proche(p["pV"] / p["V1"], 3.0) and proche(p["pV"] / p["V2"], 1.0) and p["V2"] == 3 * p["V1"], "b1 : 3,0 bar à 2,0 L ; 1,0 bar à 6,0 L")
V.ok("{6.0/x}" in FIG["b1_enonce"], "b1 : courbe p = 6,0 / V")

V.titre("b2 : ballon de football")
n2 = 1.9e5 * 5.6e-3 / (R * 293.15)
V.ok(abs(n2 - 0.4366) < 1e-3, f"b2 : n = {n2:.4f} mol")
vals = [val(c) for c in Q["b2"]["choix"]]
attendus = [round(n2, 2), round(1.9e5 * 5.6 / (R * 293.15), -1), round(1.9e5 * 5.6e-3 / (R * 20), 1), 1.9 * 5.6e-3 / (R * 293.15)]
V.ok(all(abs(v - a) / a < 0.01 for v, a in zip(vals, attendus)), f"b2 : choix {vals} = juste, litres, °C, bars")
V.cle(Q["b2"], [abs(v - n2) / n2 < 0.02 for v in vals])

V.titre("b3 : p(θ)")
V.ok(Q["b3"]["choix_figures"][Q["b3"]["bonne"]] == "b3_b", "b3 : la bonne figure est b3_b")
V.ok("{1.0*(1+x/273.15)}" in FIG["b3_b"], "b3 : b3_b est la droite p = p0 (1 + θ/273,15)")
V.ok("{x/100}" in FIG["b3_a"] and "domain=0:115" in FIG["b3_a"], "b3 : b3_a passe par l'origine (faux)")
V.ok("(axis cs:-273.15,0)" in FIG["b3_corrige"], "b3 : corrigé, prolongement jusqu'à p = 0 en −273,15 °C")
V.ok(proche(1.0 * (1 - 273.15 / 273.15), 0), "b3 : la droite s'annule bien en θ = −273,15 °C")

V.titre("b4 : sachet de chips")
p = POINTS["b4"]
V2 = p["V1"] * p["p1"] / p["p2"] * p["T2"] / p["T1"]
V.ok(abs(V2 - 1.5042) < 1e-3, f"b4 : V2 = {V2:.4f} L")
V.saisies(Q["b4"], V2, tol=Q["b4"]["tolerance"])
V.ok(round(p["V1"] * p["p1"] / p["p2"] * 22 / 25, 2) == 1.34 and round(p["V1"] * p["p2"] / p["p1"] * p["T2"] / p["T1"], 2) == 0.94,
     "b4 : distracteurs °C (1,34) et pressions inversées (0,94)")

V.titre("b5 : masse molaire")
p = POINTS["b5"]
m5 = p["m_plein"] - p["m_vide"]
M5 = m5 * R * p["T"] / (p["p"] * p["V"])
V.ok(proche(m5, 0.450, 1e-9) and abs(M5 - 44.05) < 0.01, f"b5 : m = {m5:.3f} g, M = {M5:.2f} g/mol")
V.saisies(Q["b5"], M5, tol=Q["b5"]["tolerance"])
V.ok(round(m5 * R * 25 / (p["p"] * p["V"]), 1) == 3.7, "b5 : distracteur température en °C (3,7)")
V.ok("85{,}212" in FIG["b5_enonce"] and "85{,}662" in FIG["b5_enonce"], "b5 : masses lues sur les balances")
V.ok(f"({M5 * p['k']:.3f},1.700) -- ({M5 * p['k']:.3f},0.720)" in FIG["b5_corrige"], "b5 : flèche verte à la masse molaire calculée")

# ====================================================================== quiz 3
V.titre("c1 : compression")
V.vf(Q["c1"], False)

V.titre("c2 : le modèle convient-il ?")
V.cle(Q["c2"], [True, True, False, False, True])

V.titre("c3 : réservoir à 700 bar")
p = POINTS["c3"]
n3 = p["m"] / p["M"]
Z3 = p["p"] * p["V"] / (n3 * R * p["T"])
V.ok(abs(Z3 - 1.4726) < 1e-3, f"c3 : Z = {Z3:.4f}")
V.saisies(Q["c3"], Z3, tol=Q["c3"]["tolerance"])
V.ok(round(1 / Z3, 2) == 0.68 and abs(p["m_gp"] - 5.89) < 0.01 and proche(p["m_gp"] / p["m"], Z3, 1e-9),
     "c3 : distracteur 1/Z = 0,68 ; masse prévue 5,9 kg = Z × 4,0 kg")
V.ok(f"rectangle ({p['m_gp'] * p['k']:.3f},1.350)" in FIG["c3_corrige"] and f"rectangle ({p['m'] * p['k']:.3f},0.450)" in FIG["c3_corrige"],
     "c3 : barres de masse à l'échelle")

V.titre("c4 : pourquoi Z > 1")
V.cle(Q["c4"], [True, False, False, False])

V.titre("c5 : propane")
p = POINTS["c5"]
V5 = p["m"] / p["M"] * R * p["T"] / p["p"]
V.ok(abs(V5 - 6.971) < 1e-3, f"c5 : V = {V5:.3f} m³")
V.saisies(Q["c5"], V5, tol=Q["c5"]["tolerance"])
V.ok(proche(p["a"] ** 3, V5, 1e-9) and abs(p["a"] - 1.91) < 0.01, f"c5 : cube de {p['a']:.3f} m de côté, de volume V")
V.ok(round(V5 / 0.0255, -1) == 270 and round(13 / 0.51, 1) == 25.5, "c5 : liquide 25,5 L, rapport ≈ 270")
V.ok(round(p["m"] * 1e-3 / p["M"] * R * p["T"] / p["p"], 3) == 0.007, "c5 : distracteur kg avec g/mol (0,007 m³)")

# ====================================================================== épreuve
V.titre("Épreuve : les ballons de la fête")
p = POINTS["ex"]
RT = R * p["T"]
n0, nf, n1 = p["pb"] * p["Vb"] / RT, p["p1"] * p["Vb"] / RT, p["p1"] * p["V1"] / RT
V.cle(Q["x1"], [True, False, False, False])
V.ok(round(p["pb"] / p["p1"]) == 143, "x1 : rapport des pressions ≈ 143, soit « environ 140 »")
V.ok(abs(n0 - 123.09) < 0.01, f"x2 : n0 = {n0:.3f} mol")
V.saisies(Q["x2"], n0, tol=Q["x2"]["tolerance"])
V.ok(round(150 * p["Vb"] / RT, 5) == 0.00123 and round(p["pb"] * 20 / RT, -3) == 123000 and round(p["pb"] * p["Vb"] / (R * 20)) == 1804,
     "x2 : distracteurs bars, litres, °C")
V.ok(abs(n1 - 0.25849) < 1e-4, f"x3 : n1 = {n1:.5f} mol")
V.saisies(Q["x3"], n1, tol=Q["x3"]["tolerance"])
V.ok(round(1e5 * p["V1"] / RT, 3) == 0.246, "x3 : distracteur p = 1,0 × 10⁵ Pa (0,246 mol)")
V.ok(len(Q["x4"]["etapes"]) == 5, "x4 : 5 étapes")
N = int((n0 - nf) / n1)
V.ok(N == 472 and abs((n0 - nf) / n1 - 472.86) < 0.01 and int(n0 / n1) == 476 and abs(nf - 0.8616) < 1e-3,
     f"x5 : nf = {nf:.4f} mol, {(n0 - nf) / n1:.2f} → {N} ballons ; sans le reste : {int(n0 / n1)}")
V.saisies(Q["x5"], N, tol=Q["x5"]["tolerance"])
V.ok(POINTS["ex"]["N"] == N, "x5 : figure, 472 ballons")
p6 = 150 * p["T2"] / p["T"]
V.ok(abs(p6 - 162.79) < 0.01, f"x6 : p' = {p6:.2f} bar")
V.saisies(Q["x6"], p6, tol=Q["x6"]["tolerance"])
V.ok(f"(axis cs:{p['T2']},{p6:.3f})" in FIG["x6_corrige"], "x6 : point (318,15 K ; 162,8 bar) sur la droite")
nr = n0 / p["Z"]
V.ok(round(nr) == 115 and round(n0 * p["Z"]) == 132 and round(n0 * 0.07, 1) == 8.6, f"x7 : n réel = {nr:.2f} mol ; distracteurs 132 et 8,6")
V.cle(Q["x7"], [abs(val(c) - nr) < 0.6 for c in Q["x7"]["choix"]])
V.ok(int((nr - nf) / n1) == 441 == POINTS["ex"]["Nr"], "x7 : 441 ballons avec l'hélium réel")
V.cle(Q["x8"], [True, True, True, False, False])
V.ok("Stealth" not in FIG["ex_enonce"], "épreuve : figure du contexte sans vecteur ni réponse")

V.fin()
