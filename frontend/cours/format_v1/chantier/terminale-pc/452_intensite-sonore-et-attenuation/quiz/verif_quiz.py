# -*- coding: utf-8 -*-
"""Vérifications du quiz « Intensité sonore et atténuation » (notion 452).

Toutes les réponses refaites par le calcul (I = P/(4πr²), L = 10 log(I/I0), sommes et différences d'intensités,
atténuations géométriques 20 log(r2/r1) et par absorption, durées d'exposition, émergence, bridage),
distracteurs reproduits, figures relues dans le code TikZ (cône et surfaces, double échelle, courbes calculées,
barres à l'échelle, éolienne à l'échelle), énoncés sans vert, données absentes du cours et des exercices.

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
I0 = 1e-12


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def L(I):
    return 10 * math.log10(I / I0)


def I(L_):
    return I0 * 10 ** (L_ / 10)


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_453.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("alarme", "ventilateur", "bibliothécaire", "coupe-feu", "électrogène", "studio", "batterie", "artifice",
            "chaudronnerie", "éolienne", "nacelle", "cloison testée", "58\\ \\mathrm{dB}", "97\\ \\mathrm{dB}",
            "91\\ \\mathrm{dB}", "84\\ \\mathrm{dB}", "125\\ \\mathrm{dB}", "66{,}5", "0{,}050\\ \\mathrm{W}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")
VERTS_STYLES = ("legV", "otGreen", "GUIDE_V")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")

# ====================================================================== quiz 1
V.titre("a1 : distance doublée")
V.vf(Q["a1"], False)
g = FIG["a1_corrige"]
V.ok("(0,1.2) -- (4.0,2.0)" in g and "(0,1.2) -- (4.0,0.4)" in g and "(2.0,0.8) -- (2.0,1.6)" in g and "(4.0,0.4) -- (4.0,2.0)" in g,
     "a1 : fenêtres de côté a et 2a exactement sur le cône, à 2,0 et 4,0 (3 m et 6 m)")
V.ok("(1.6,-1.9) rectangle (2.4,-1.1)" in g and "(3.2,-2.7) rectangle (4.8,-1.1)" in g, "a1 : vues de face 0,8 et 1,6 de côté (surface × 4)")

V.titre("a2 : intensités et niveaux")
niv = [round(L(float(re.search(r"10\^\{(-?\d+)\}", gch).group(0).replace("10^{", "1e").rstrip("}")))) for gch in Q["a2"]["gauche"]]
dro = [int(re.search(r"\$(\d+)\\", d_).group(1)) for d_ in Q["a2"]["droite"]]
V.ok(niv == dro == [20, 50, 90, 110], f"a2 : niveaux calculés {niv} alignés avec {dro}")
V.ok([L_ for _, L_ in POINTS["a2"]] == dro and all(round(L(10.0 ** e)) == L_ for e, L_ in POINTS["a2"]), "a2 : figure, mêmes couples")
V.ok(round(10 * math.log10(1e-10)) == -100, "a2 : erreur fréquente (I0 oublié : −100 dB)")

V.titre("a3 : trois ventilateurs")
L3 = 58 + 10 * math.log10(3)
V.ok(round(L3, 1) == 62.8, f"a3 : L = {L3:.2f} dB")
vals = [int(re.search(r"\$(\d+)\\", c).group(1)) for c in Q["a3"]["choix"]]
V.cle(Q["a3"], [v == round(L3) for v in vals])
V.ok(vals[1:] == [3 * 58, 58 + 10, 58 + 3], "a3 : distracteurs (niveaux additionnés, ×10, ×2)")

V.titre("a4 : l'alarme")
P4 = 5.0e-3 * 4 * math.pi * 2.0 ** 2
V.ok(abs(P4 - 0.2513) < 1e-4 and proche(POINTS["a4"]["P"], P4), f"a4 : P = {P4:.4f} W")
V.saisies(Q["a4"], P4, tol=Q["a4"]["tolerance"])
V.ok(round(5e-3 * 4) == 0 and round(5e-3 * 2 ** 2, 2) == 0.02 and round(5e-3 * 4 * math.pi * 2, 3) == 0.126
     and round(5e-3 * math.pi * 4, 4) == 0.0628, "a4 : distracteurs (I r², 4πr, πr²)")
V.ok(round(L(5e-3)) == 97 and round(4 * math.pi * 4, 1) == 50.3, "a4 : 97 dB à 2 m, S = 50,3 m²")

V.titre("a5 : la bibliothèque")
n_min = (I(45) - I(35)) / I(30)
n = math.ceil(n_min)
V.ok(abs(n_min - 28.46) < 0.01 and n == 29 == POINTS["a5"]["n"], f"a5 : n ≥ {n_min:.2f}, donc {n}")
V.saisies(Q["a5"], n, tol=0)
V.ok(round(L(I(35) + 28 * I(30)), 1) == 44.9 and round(L(I(35) + 29 * I(30)), 1) == 45.1, "a5 : 28 → 44,9 dB, 29 → 45,1 dB")
V.ok(math.ceil(I(45) / I(30)) == 32, "a5 : distracteur bruit de fond oublié (32)")
V.ok(abs(POINTS["a5"]["x_total"] - POINTS["a5"]["x_cible"] - (I(35) + 29 * I(30) - I(45)) / 1e-9 * 0.15) < 1e-9,
     "a5 : barre à l'échelle, le total dépasse juste la cible")

# ====================================================================== quiz 2
V.titre("b1 : 6 dB par doublement")
V.vf(Q["b1"], False)
V.ok(all(proche(92 - 20 * math.log10(r / 2.5), L_, 0.1) for r, L_ in POINTS["b1"]), "b1 : 92, 86, 80, 74 dB à 2,5, 5, 10, 20 m")
V.ok(round(20 * math.log10(1.1), 1) == 0.8, "b1 : de 10 à 11 m, 0,8 dB seulement")

V.titre("b2 : porte coupe-feu")
V.cle(Q["b2"], ["1\\,000" in c for c in Q["b2"]["choix"]])
V.ok(10 ** (30 / 10) == 1000, "b2 : 30 dB = facteur 1 000")

V.titre("b3 : groupe électrogène")
L3b = 84 - 20 * math.log10(12 / 4.0)
V.ok(abs(L3b - 74.46) < 0.01 and proche(POINTS["b3"]["L2"], L3b), f"b3 : L = {L3b:.2f} dB")
V.saisies(Q["b3"], L3b, tol=Q["b3"]["tolerance"])
V.ok(round(84 - 10 * math.log10(3), 1) == 79.2 and 84 / 3 == 28 and 84 - 6 == 78, "b3 : distracteurs (10 log, division, un doublement)")
V.ok(f"({FM.f(12.0 * FM.K3 - 0.17)},0.0)" in FIG["b3_enonce"] and proche(FM.K3 * 12 / (FM.K3 * 4), 3), "b3 : sonomètres à l'échelle (4 m et 12 m)")

V.titre("b4 : le studio")
L4 = 98 - 20 * math.log10(4.0) - 35
V.ok(abs(L4 - 50.96) < 0.01 and proche(POINTS["b4"]["L"], L4), f"b4 : L = {L4:.2f} dB")
V.saisies(Q["b4"], L4, tol=Q["b4"]["tolerance"])
V.ok(98 - 35 == 63 and round(98 - 10 * math.log10(4) - 35) == 57 and 98 - 6 * 4 == 74, "b4 : distracteurs")
V.ok("{98-20*log10(x)}" in FIG["b4_corrige"] and "{63-20*log10(x)}" in FIG["b4_corrige"], "b4 : courbe, chute de 35 dB à la vitre")

V.titre("b5 : le feu d'artifice")
r5 = 15 * 10 ** (25 / 20)
V.ok(abs(r5 - 266.7) < 0.1 and proche(POINTS["b5"]["r"], r5), f"b5 : r = {r5:.1f} m")
V.saisies(Q["b5"], r5, tol=Q["b5"]["tolerance"])
V.ok(round(15 * 10 ** 2.5) == 4743 and 15 * 25 / 6 == 62.5 and 15 * 25 == 375 and abs(15 * 2 ** (25 / 6) - 269.4) < 0.1,
     "b5 : distracteurs ; règle des 6 dB : 269 m (accepté)")
V.ok(round(20 * math.log10(16), 1) == 24.1 and "xmode=log" in FIG["b5_corrige"], "b5 : 4 doublements = 24 dB ; axe logarithmique")

# ====================================================================== quiz 3
V.titre("c1 : même dose")
V.vf(Q["c1"], True)
V.ok(FM.duree_h(91) == 2 and FM.duree_h(88) == 4 and 10 ** 0.6 > 3.98, "c1 : 2 h à 91 dB ; +6 dB ≈ intensité × 4")

V.titre("c2 : se protéger")
V.cle(Q["c2"], [True, True, False, True, False])

V.titre("c3 : chaudronnerie")
t3 = FM.duree_h(97) * 60
V.ok(t3 == 30 and POINTS["c3"]["duree_min"] == 30, f"c3 : {t3:.0f} min")
V.saisies(Q["c3"], t3, tol=0)
V.ok(8 * 60 / 8 == 60 and 8 * 60 / 12 == 40 and 8 * 60 / 4 == 120, "c3 : distracteurs (÷ 8, ÷ 12, ÷ 4)")
V.ok("{$30$ min}" in FIG["c3_corrige"], "c3 : barre de 30 min")

V.titre("c4 : ventilateur et bruit de fond")
Lv = L(I(52) - I(49))
V.ok(abs(Lv - 48.98) < 0.01 and proche(POINTS["c4"]["L_vent"], Lv), f"c4 : L = {Lv:.2f} dB")
V.cle(Q["c4"], ["49" in c for c in Q["c4"]["choix"]])
V.ok(round(I(52) / 1e-8, 1) == 15.8 and round(I(49) / 1e-8, 1) == 7.9 and round((I(52) - I(49)) / 1e-8, 1) == 7.9, "c4 : barres 15,8 = 7,9 + 7,9")

V.titre("c5 : cloison et bruit de fond")
L2 = L(I(66.5) - I(60.0))
A5 = L(I(92.0) - I(60.0)) - L2
V.ok(abs(L2 - 65.40) < 0.01 and abs(A5 - 26.60) < 0.01 and proche(POINTS["c5"]["A"], 92.0 - L2), f"c5 : L2 = {L2:.2f} dB, A = {A5:.3f} dB")
V.saisies(Q["c5"], A5, tol=Q["c5"]["tolerance"])
V.ok(abs(L(I(92.0) - I(60.0)) - 92.0) < 0.01 and 92.0 - 66.5 == 25.5 and 92 - 60 == 32 and 66.5 - 60 == 6.5,
     "c5 : bruit de fond négligeable sans cloison ; distracteurs")

# ====================================================================== épreuve
V.titre("Épreuve : l'éolienne et la maison")
x = POINTS["ex"]
r = math.hypot(120, 500)
V.ok(abs(r - 514.2) < 0.05 and proche(x["r"], r), f"x2 : r = {r:.2f} m")
V.vf(Q["x1"], False)
V.ok(round(r / 10) == 51 and round((r / 10) ** 2, -2) == 2600, "x1 : 51 fois plus loin, intensité 2 600 fois plus faible")
V.saisies(Q["x2"], r, tol=Q["x2"]["tolerance"])
V.ok(round(math.sqrt(500 ** 2 - 120 ** 2)) == 485, "x2 : distracteurs (620, 500, 485)")
V.ok(len(Q["x3"]["etapes"]) == 5 and "distance" in Q["x3"]["etapes"][0] and "logarithme" in Q["x3"]["etapes"][4], "x3 : 5 étapes")
Ie = 0.050 / (4 * math.pi * r ** 2)
Le = L(Ie)
V.ok(abs(Le - 41.78) < 0.01 and proche(x["L"], Le), f"x4 : I = {Ie:.4g} W/m², L = {Le:.3f} dB")
V.saisies(Q["x4"], Le, tol=Q["x4"]["tolerance"])
V.ok(round(L(0.050)) == 107 and round(L(0.050 / (4 * math.pi * r)), 1) == 68.9 and round(L(0.050 / (math.pi * r ** 2)), 1) == 47.8,
     "x4 : distracteurs (puissance, 4πr, πr²)")
Lt = L(Ie + I(36))
vals = [float(re.search(r"\$(\d+)\{,\}(\d)", c).group(1) + "." + re.search(r"\$(\d+)\{,\}(\d)", c).group(2)) for c in Q["x5"]["choix"]]
V.ok(abs(Lt - 42.79) < 0.01 and vals == [round(Lt, 1), round(Le + 36, 1), round(Le, 1), round((Le + 36) / 2, 1)],
     f"x5 : L = {Lt:.2f} dB ; choix {vals}")
V.cle(Q["x5"], [v == round(Lt, 1) for v in vals])
em = Lt - 36
V.ok(abs(em - 6.79) < 0.01 and proche(x["emergence"], em) and em > 3, f"x6 : émergence {em:.2f} dB > 3 dB")
V.saisies(Q["x6"], em, tol=Q["x6"]["tolerance"])
V.ok(round(Le - 36, 1) == 5.8, "x6 : distracteur (éolienne seule − fond)")
r36 = r * 10 ** ((Le - 36) / 20)
V.ok(abs(r36 - 999.7) < 0.5 and proche(x["r36"], r36), f"x7 : r = {r36:.1f} m")
V.saisies(Q["x7"], r36, tol=Q["x7"]["tolerance"])
V.ok(round(r * 10 ** ((Le - 36) / 10)) == 1944 and round(514 * 10 ** (5.8 / 10)) == 1954 and round(2 * r) == 1028, "x7 : distracteurs (10 log, un doublement)")
Imax = I(39) - I(36)
Pmax = 0.050 * Imax / Ie
V.ok(abs(Pmax - 0.013165) < 1e-5 and proche(x["P_max"], Pmax) and round(Ie / Imax, 1) == 3.8, f"x8 : P_max = {Pmax:.5f} W (÷ {Ie / Imax:.2f})")
V.saisies(Q["x8"], Pmax, tol=Q["x8"]["tolerance"])
em_moitie = L(Ie / 2 + I(36)) - 36
V.ok(em_moitie > 3, f"x8 : diviser P par 2 ne suffit pas (émergence {em_moitie:.1f} dB)")
V.ok(abs(L(I(36) + Imax) - 39) < 1e-9, "x8 : avec P_max, le total vaut exactement 39 dB")
h, d = x["h"] * FM.KX, x["d"] * FM.KX
V.ok(f"(0,{FM.f(h)}) -- ({FM.f(d)},0.0)" in FIG["ex_enonce"] and proche(d / h, 500 / 120), "figure : éolienne et maison à l'échelle (120 m / 500 m)")

V.fin()
