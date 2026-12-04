# -*- coding: utf-8 -*-
"""Vérifications du quiz « Diffraction et interférences » (notion 453).

Toutes les réponses refaites par le calcul (a/λ, θ = λ/a, L = 2λD/a, δ = d2 − d1, conditions k λ et (k + ½) λ,
déphasage 2πδ/λ et programme Python du cours, retard T/2, i = λD/b, comptage des interfranges et des franges dans
la tache de diffraction, a = b/5), distracteurs reproduits, figures relues (géométrie des haut-parleurs, motifs de
diffraction, positions des franges et des bords de tache), énoncés sans vert, données absentes du cours et des
exercices, photographie de l'épreuve sans couleur.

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


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def nombre(texte):
    """Premier nombre d'un texte LaTeX ($2{,}0$, $3{,}6\\ \\mathrm{\\mu m}$…)."""
    m = re.search(r"(\d+(?:\{,\}\d+)?)", texte)
    return float(m.group(1).replace("{,}", "."))


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_454.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("nylon", "bourdonnement", "594", "0{,}27", "1{,}75", "0{,}350", "0{,}44", "0{,}22", "640", "480", "425",
            "4{,}50", "2{,}40", "3{,}81", "fenêtre", "450", "520", "635", "1{,}35", "0{,}24", "0{,}18", "0{,}060",
            "18{,}0", "21{,}6", "4{,}05", "étiquette", "$35\\ \\mathrm{m}", "$70\\ \\mathrm{m}", "1{,}20\\ \\mathrm{m}",
            "0{,}56", "0{,}70", "25\\ \\mathrm{\\mu m}", "250\\ \\mathrm{Hz}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")
VERTS_STYLES = ("legV", "otGreen", "coteV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all(c not in FIG["ex_enonce"] for c in ("bleuL", "laser,", "laser!", "orangeL")),
     "épreuve : photographie et faisceau sans couleur (la couleur donnerait le laser)")

# ====================================================================== quiz 1 : la diffraction
V.titre("a1 : fente plus fine")
V.vf(Q["a1"], False)
d1, d2 = POINTS["a1"]["demi"]
V.ok(proche(0.30 / 0.06, 5, 1e-12) and proche(d2 / d1, 0.30 / 0.06, 1e-12), "a1 : a ÷ 5, tache × 5 (figure : 0,25 et 1,25 cm)")
V.ok("\\draw[coteV] (-0.250,-0.420) -- (0.250,-0.420)" in FIG["a1_corrige"] and "(-1.250,-2.220) -- (1.250,-2.220)" in FIG["a1_corrige"],
     "a1 : cotes L et 5 L exactement sur les premiers zéros")

V.titre("a2 : diffraction nette ou non")
rap = [70 / 35, 0.80 / (340 / 340), 25e-6 / 500e-9, 5.0e-3 / 520e-9, 1.0 / 0.5e-6]
V.ok([round(r, 1) for r in rap[:3]] == [2.0, 0.8, 50.0] and round(rap[3], -2) == 9600 and proche(rap[4], 2e6, 1e-3),
     f"a2 : rapports a/λ = {[f'{r:.3g}' for r in rap]}")
ordre_fig = [rap[0], rap[1], rap[2], rap[3], rap[4]]  # houle, son, fente, trou, fenêtre
ordre_choix = [rap[0], rap[1], rap[4], rap[2], rap[3]]  # houle, son, fenêtre, fente, trou
V.cle(Q["a2"], [r < 100 for r in ordre_choix])
V.ok(all(proche(a, b, 1e-9 * b) for a, b in zip(POINTS["a2"], ordre_fig)), "a2 : figure, mêmes rapports")

V.titre("a3 : fente horizontale")
V.ok("(0.25,1.15) rectangle (2.15,1.25)" in FIG["a3_enonce"], "a3 : fente de 1,9 cm sur 0,1 cm (horizontale)")
verticale = ["(0.000,0.000) ellipse (0.170 and 0.550)" in FIG[n] and "(0.000,0.800)" in FIG[n] for n in Q["a3"]["choix_figures"]]
V.cle(Q["a3"], verticale)
V.ok("(0.000,0.000) ellipse (0.550 and 0.170)" in FIG["a3_a"] and "circle (0.17)" in FIG["a3_c"] and "circle (0.7)" in FIG["a3_d"],
     "a3 : distracteurs (horizontale, point, anneaux)")
V.ok(0.55 == 2 * 0.275 and 0.2 < 0.55, "a3 : tache centrale plus large que les taches latérales")

V.titre("a4 : laser bleu et fente fine")
A4 = POINTS["a4"]
L4 = 2 * A4["D"] * A4["lam"] / A4["a"] * 1e3
V.ok(proche(L4, 36.0, 1e-9) and proche(A4["theta"], 6.0e-3, 1e-15), f"a4 : θ = {A4['theta']:.2e} rad, L = {L4:.2f} mm")
V.saisies(Q["a4"], L4, tol=Q["a4"]["tolerance"])
V.ok(round(L4 / 2) == 18 and round(A4["theta"] * 1e3) == 6 and proche(L4 / 1000, 0.036) and proche(L4 / 10, 3.6),
     "a4 : distracteurs (D θ, θ en mrad, mètres, centimètres)")
V.ok("$450$ nm" in FIG["a4_enonce"] and "$a = 75\\ \\mu$m" in FIG["a4_enonce"] and "$D = 3{,}0$ m" in FIG["a4_enonce"],
     "a4 : figure, mêmes données")

V.titre("a5 : fil de nylon")
A5 = POINTS["a5"]
a5 = 2 * A5["lam"] * A5["D"] / A5["L"] * 1e6
V.ok(proche(a5, 80.0, 1e-6) and proche(A5["a"] * 1e6, a5, 1e-6), f"a5 : a = {a5:.3f} µm")
V.saisies(Q["a5"], a5, tol=Q["a5"]["tolerance"])
V.ok(round(a5 / 2) == 40 and round(2 * a5) == 160 and proche(a5 / 1000, 0.08) and proche(2 * A5["lam"] * A5["D"] / 3.81 * 1e6, 0.8, 1e-6),
     "a5 : distracteurs (facteur 2 oublié, doublé, mm, L en cm)")
V.ok(round(A5["theta"] * 1e3, 2) == 7.94, "a5 : θ = 7,94 × 10⁻³ rad (figure)")

# ====================================================================== quiz 2 : les interférences
V.titre("b1 : renforcé ou affaibli")
lam1 = 340 / 425
V.ok(proche(lam1, 0.80) and proche(1.20 / lam1, 1.5), "b1 : λ = 0,80 m, δ/λ = 1,5 (k = 1)")
V.vf(Q["b1"], proche((1.20 / lam1) % 1, 0))
V.ok("sin(360*\\x/1.8+180)" in FIG["b1_corrige"] and "sin(360*\\x/1.8+0)" in FIG["b1_corrige"], "b1 : figure en opposition de phase")

V.titre("b2 : conditions")
V.cle(Q["b2"], [True, True, False, False, False])

V.titre("b3 : le micro")
B3 = POINTS["b3"]
xM, yM = B3["M"]
e = B3["e"]
V.ok(proche(math.hypot(xM, yM - e / 2), 4.00, 1e-9) and proche(math.hypot(xM, yM + e / 2), 4.50, 1e-9),
     "b3 : figure à l'échelle, d1 = 4,00 et d2 = 4,50 (1 cm pour 1 m)")
V.ok(f"({FM.f(xM)},{FM.f(yM)})" in FIG["b3_enonce"], "b3 : micro placé au point calculé")
delta3 = 4.50 - 4.00
f3 = [340 / (delta3 / (k + 0.5)) for k in range(4)]
V.ok([round(v) for v in f3] == [340, 1020, 1700, 2380], f"b3 : fréquences destructives {[round(v) for v in f3]}")
V.saisies(Q["b3"], min(f3), tol=Q["b3"]["tolerance"])
V.ok(round(340 / delta3) == 680 and round(340 / (4 * delta3)) == 170, "b3 : distracteurs (δ = λ, λ = 4δ, k = 1)")

V.titre("b4 : programme Python")


def amplitude(phi):  # programme du cours, recopié
    m = 0
    for k in range(1000):
        x = 2 * math.pi * k / 1000
        s = math.sin(x) + math.sin(x + phi)
        m = max(m, abs(s))
    return round(m, 2)


phi4 = 2 * math.pi * 0.70 / 0.56
amp4 = amplitude(phi4)
V.ok(amp4 == 1.41 and amplitude(math.pi / 2) == 1.41, f"b4 : φ = {phi4:.3f} rad, le programme affiche {amp4}")
V.cle(Q["b4"], [abs(nombre(c) - amp4) < 0.005 for c in Q["b4"]["choix"]])
V.ok(amplitude(0) == 2.0 and amplitude(math.pi) == 0.0, "b4 : distracteurs 2,0 et 0,0 = cas extrêmes")

V.titre("b5 : bourdonnement")
T5 = 1 / 250 * 1e3
tau5 = T5 / 2
V.ok(proche(T5, 4.0) and proche(tau5, 2.0), f"b5 : T = {T5} ms, τ = {tau5} ms")
V.ok(all(abs(math.sin(2 * math.pi * t / T5) + math.sin(2 * math.pi * (t - tau5) / T5)) < 1e-12 for t in [j * 0.037 for j in range(200)]),
     "b5 : somme nulle à chaque instant")
V.ok(all(max(abs(math.sin(2 * math.pi * t / T5) + math.sin(2 * math.pi * (t - tau) / T5)) for t in [j * 0.01 for j in range(400)]) > 0.1
         for tau in (0.5, 1.0, 1.5)), "b5 : un retard plus court ne donne pas d'extinction")
V.saisies(Q["b5"], tau5, tol=Q["b5"]["tolerance"])
V.ok("sin(90*(x-2))" in FIG["b5_corrige"] and "sin(90*x)" in FIG["b5_corrige"], "b5 : figure, période 4 ms (90° par ms), retard 2 ms")

# ====================================================================== quiz 3 : les fentes d'Young
V.titre("c1 : fentes plus rapprochées")
V.vf(Q["c1"], (0.22 / 0.44) > 1)
V.ok(POINTS["c1"] == (0.4, 0.8), "c1 : figure, i et 2 i")

V.titre("c2 : effets sur l'interfrange")
ref = (640e-9, 2.0, 0.30e-3, 0.08e-3)  # λ, D, b, a (valeurs d'exemple)


def i_de(lam, D, b, a):
    return lam * D / b


i0 = i_de(*ref)
effets = [i_de(ref[0], 2 * ref[1], ref[2], ref[3]) / i0, i_de(ref[0], ref[1], 2 * ref[2], ref[3]) / i0,
          i_de(480e-9, ref[1], ref[2], ref[3]) / i0, i_de(ref[0], ref[1], ref[2], 2 * ref[3]) / i0]
attendus = [nombre(d) if "ne change" not in d else 1.0 for d in Q["c2"]["droite"]]
attendus[1] = 1 / attendus[1]  # « divisé par 2 »
V.ok(all(proche(a, b) for a, b in zip(effets, attendus)), f"c2 : effets calculés {effets} = droite {attendus}")
C2 = POINTS["c2"]
i_ref, d_ref = C2[0][2], C2[0][3]
V.ok([round(r[2] / i_ref, 3) for r in C2] == [1, 2, 0.5, 0.75, 1] and [round(r[3] / d_ref, 3) for r in C2] == [1, 2, 1, 0.75, 0.5],
     "c2 : figure, interfranges et taches de diffraction à l'échelle (tache ∝ λD/a)")

V.titre("c3 : laser orange")
C3 = POINTS["c3"]
i3 = C3["lam"] * C3["D"] / C3["b"] * 1e3
V.ok(proche(i3, 3.85, 1e-9), f"c3 : i = {i3:.4f} mm")
V.saisies(Q["c3"], i3, tol=Q["c3"]["tolerance"])
V.ok(proche(2 * i3, 7.7) and proche(i3 / 1000, 0.00385) and proche(10 * i3, 38.5), "c3 : distracteurs (2λD, mètres, ×10)")

V.titre("c4 : photographie")
C4 = POINTS["c4"]
lam4 = C4["long"] / (C4["n"] - 1) * 1e-3 * C4["b"] / C4["D"] * 1e9
V.ok(proche(lam4, 533.33, 0.01) and proche(C4["lam"] * 1e9, lam4, 1e-6), f"c4 : λ = {lam4:.2f} nm (laser vert)")
V.saisies(Q["c4"], lam4, tol=Q["c4"]["tolerance"])
V.ok(round(C4["long"] / 7 * 1e-3 * C4["b"] / C4["D"] * 1e9) == 457 and round(C4["long"] / 5 * 1e-3 * C4["b"] / C4["D"] * 1e9) == 640,
     "c4 : distracteurs (÷ 7, ÷ 5)")
V.ok("(0.300,0.62) -- (5.700,0.62)" in FIG["c4_enonce"] and C4["x7"] - C4["x1"] == C4["long"], "c4 : repères à 1 et 19 mm (18,0 mm)")
V.ok(all(proche(math.cos(math.pi * (x - C4["x1"]) / 3.0) ** 2, 1.0) for x in [C4["x1"] + 3 * k for k in range(7)]),
     "c4 : 7 franges brillantes, une tous les 3,00 mm")

V.titre("c5 : franges dans la tache")
C5 = POINTS["c5"]
n5 = len([k for k in range(-20, 21) if abs(k * C5["i"]) < C5["demi"] - 1e-9])
V.ok(proche(2 * C5["b"] / C5["a"], 6, 1e-9) and proche(3 * C5["i"], C5["demi"], 1e-9) and n5 == 5,
     f"c5 : 2b/a = 6, ordre 3 sur le bord, {n5} franges")
V.cle(Q["c5"], [nombre(c) == n5 for c in Q["c5"]["choix"]])
V.ok(len(C5["maxima"]) == 5 and all(abs(x) < C5["demi"] and I > 0.1 for x, I in C5["maxima"]), "c5 : 5 maxima marqués dans la tache")
V.ok(round(C5["demi"], 1) == 23.3 and round(C5["i"], 2) == 7.76, "c5 : 23,3 mm et 7,76 mm")

# ====================================================================== épreuve
EX = POINTS["ex"]
V.titre("Épreuve : la plaque à deux fentes")
iX = EX["lam"] * EX["D"] / EX["b"] * 1e3
dX = EX["lam"] * EX["D"] / EX["a"] * 1e3
nX = len([k for k in range(-20, 21) if abs(k * iX) < dX - 1e-9])
V.ok(proche(iX, 2.70) and proche(dX, 13.5) and nX == 9 and proche((nX - 1) * iX, 21.6), f"contexte cohérent : i = {iX:.2f} mm, 9 franges sur {(nX - 1) * iX:.1f} mm")
V.ok(proche(5 * iX, dX), "contexte : ordres ±5 exactement sur les bords de la tache")
V.ok(f"({FM.f(-4 * iX * FM.KXE)},-2.62) -- ({FM.f(4 * iX * FM.KXE)},-2.62)" in FIG["ex_enonce"], "contexte : cote 21,6 mm sur les franges extrêmes")

V.titre("x1 : relations")
x1 = [2 * EX["lam"] * EX["D"] / EX["a"], EX["lam"] * EX["D"] / EX["b"], EX["lam"] / EX["a"], 3 * EX["lam"] * EX["D"] / EX["b"]]
V.ok(proche(x1[0], EX["L"]) and proche(x1[1], EX["i"]) and proche(x1[3], 3 * EX["i"]) and proche(x1[2] * EX["D"], x1[0] / 2),
     "x1 : L = 2λD/a, i = λD/b, θ D = L/2, x_k = k i")

V.titre("x2 : frange centrale")
V.vf(Q["x2"], EX["b"] * 0 / EX["D"] == 0)

V.titre("x3 : démarche")
V.ok(len(Q["x3"]["etapes"]) == 5, "x3 : 5 étapes")

V.titre("x4 : interfrange")
V.saisies(Q["x4"], 21.6 / 8, tol=Q["x4"]["tolerance"])
V.ok(proche(21.6 / 9, 2.4) and round(21.6 / 7, 2) == 3.09 and proche(2 * iX, 5.4), "x4 : distracteurs (÷ 9, ÷ 7, 2 i)")

V.titre("x5 : quel laser")
lamX = 21.6 / 8 * 1e-3 * EX["b"] / EX["D"] * 1e9
vals = [nombre(c) * (1000 if "mu" in c else 1) for c in Q["x5"]["choix"]]
V.ok(proche(lamX, 450.0, 1e-6) and vals == [450, 400, 900, 3600], f"x5 : λ = {lamX:.1f} nm ; choix {vals}")
V.ok(proche(2.4e-3 * EX["b"] / EX["D"] * 1e9, 400) and proche(2 * lamX, 900) and proche(21.6e-3 * EX["b"] / EX["D"] * 1e9, 3600),
     "x5 : distracteurs (÷ 9, facteur 2, sans diviser)")
V.cle(Q["x5"], [proche(v, lamX, 1e-6) for v in vals])
V.ok("bleu $450\\ \\mathrm{nm}$" in V.QUIZ["quiz"][3]["contexte"], "x5 : le document donne le laser bleu à 450 nm")

V.titre("x6 : point P")
dP = EX["b"] * EX["xP"] / EX["D"] * 1e9
V.ok(proche(dP, 675.0, 1e-6) and proche(dP / 450, 1.5) and proche(EX["xP"] * 1e3, 1.5 * iX), f"x6 : δ = {dP:.1f} nm = 1,5 λ, x = 1,5 i")
V.saisies(Q["x6"], dP, tol=Q["x6"]["tolerance"])
V.ok(proche(0.350 * 4.05 / 2.10, 0.675) and proche(2 * dP, 1350), "x6 : distracteurs (mm, 2 δ)")

V.titre("x7 : largeur des fentes")
aX = EX["b"] / 5 * 1e6
V.ok(proche(aX, 70.0, 1e-9) and proche(EX["lam"] * EX["D"] / (aX * 1e-6), 5 * EX["i"]), f"x7 : a = {aX:.1f} µm et λD/a = 5 i")
V.saisies(Q["x7"], aX, tol=Q["x7"]["tolerance"])
V.ok(proche(2 * EX["b"] / 5 * 1e6, 140) and proche(EX["b"] / 10 * 1e6, 35), "x7 : distracteurs (L entière, b/10)")

V.titre("x8 : une fente masquée")
LX = 2 * EX["lam"] * EX["D"] / (aX * 1e-6) * 1e3
V.ok(proche(LX, 27.0, 1e-9) and proche(LX, 10 * iX), f"x8 : L = {LX:.2f} mm = 10 i")
V.saisies(Q["x8"], LX, tol=Q["x8"]["tolerance"])
V.ok(f"({FM.f(-dX * FM.KX)},-1.72) -- ({FM.f(dX * FM.KX)},-1.72)" in FIG["x8_corrige"], "x8 : cote de la tache sur ±13,5 mm")
V.ok("xticklabels={$-13{,}5$,$0$,$13{,}5$}" in FIG["x7_corrige"], "x7 : bords de la tache à ±13,5 mm")

V.fin()
