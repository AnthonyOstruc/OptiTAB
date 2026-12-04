# -*- coding: utf-8 -*-
"""Vérifications du quiz « Photons et effet photoélectrique » (notion 456).

Toutes les réponses refaites par le calcul (E = hc/λ en J et en eV, N = P/E, seuils λ_s = hc/W_ext, bilan
hν = W_ext + E_c,max, vitesse √(2E_c/m), I = N_e e, rendement U I / (éclairement × S), gap), distracteurs reproduits,
programme Python exécuté, droite E_c,max(ν) relue (pente h, abscisse ν_s, ordonnée −W_ext), figures relues (spectres et
barres à l'échelle, sens des électrons), énoncés sans vert, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import sys
from math import sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
h, c, e, me = 6.63e-34, 3.00e8, 1.60e-19, 9.11e-31


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def ej(lam_nm):
    return h * c / (lam_nm * 1e-9)


def eev(lam_nm):
    return ej(lam_nm) / e


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_457.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_395.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("410", "680", "405", "520", "3{,}0\\ \\mathrm{mW}", "5{,}92", "589", "magnésium", "690", "lithium",
            "rubidium", "aluminium", "200\\ \\mathrm{nm}", "530", "3{,}0 \\times 10^{13}", "1{,}2\\ \\mathrm{m^2}",
            "800\\ \\mathrm{W", "5{,}6\\ \\mathrm{A}", "GaAs", "1{,}42", "nickel", "flamme", "220", "2{,}0\\ \\mathrm{nW}",
            "290", "185", "260", "310", "40\\ \\%", "17{,}5", "875", "249", "3{,}7\\ \\mathrm{eV}", "2{,}9\\ \\mathrm{eV}",
            "2{,}2\\ \\mathrm{eV}", "4{,}1\\ \\mathrm{eV}", "5{,}0\\ \\mathrm{eV}", "baryum", "2{,}5\\ \\mathrm{eV}", "497",
            "1\\,200", "300\\ \\mathrm{nm}", "chaufferie", "brûleur", "lampe spectrale"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "coteV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or q["figure_corrige"] in FIG for q in V.QUESTIONS), "toutes les figures de corrigé existent")

# ====================================================================== quiz 1
V.titre("a1 : énergie et longueur d'onde")
ev, er = eev(410), eev(680)
V.ok(round(ev, 2) == 3.03 and round(er, 2) == 1.83 and round(ev / er, 2) == 1.66,
     f"a1 : violet {ev:.3f} eV, rouge {er:.3f} eV, rapport {ev / er:.2f}")
V.ok(round(1.99e-25 / 410e-9 * 1e19, 2) == 4.85 and round(1.99e-25 / 680e-9 * 1e19, 2) == 2.93, "a1 : 4,85 et 2,93 × 10⁻¹⁹ J (hc = 1,99e-25)")
V.vf(Q["a1"], er > ev)
V.ok(proche(POINTS["a1"]["e1"], 1243.125 / 410, 1e-6), "a1 : figure, point violet sur E = hc/λ")

V.titre("a2 : photon de 405 nm")
e2 = eev(405)
V.ok(round(ej(405) * 1e19, 2) == 4.91 and round(e2, 2) == 3.07, f"a2 : {ej(405):.3e} J = {e2:.4f} eV")
V.saisies(Q["a2"], e2, tol=0.02)
V.ok(proche(POINTS["a2"]["E"], e2, 1e-6), "a2 : figure, valeur affichée = calcul")

V.titre("a3 : flux de photons d'un laser")
E3 = 1.99e-25 / 520e-9
N3 = 3.0e-3 / E3
V.ok(round(E3 * 1e19, 2) == 3.83 and f"{N3:.1e}" == "7.8e+15", f"a3 : E = {E3:.3e} J, N = {N3:.3e}")
dist = [N3, 3.0e-3 / (1.99e-25 / 520), 3.0 / E3, E3 / 3.0e-3]
V.ok([f"{d:.1e}" for d in dist] == ["7.8e+15", "7.8e+24", "7.8e+18", "1.3e-16"], "a3 : les 4 choix reproduits (bon, nm, W, inverse)")
V.cle(Q["a3"], [True, False, False, False])

V.titre("a4 : propriétés du photon")
V.ok(round(eev(300), 2) == 4.14 and round(eev(1200), 2) == 1.04 and proche(eev(300) / eev(1200), 4.0, 1e-9),
     "a4 : 300 nm = 4,14 eV, 1 200 nm = 1,04 eV, rapport 4")
V.cle(Q["a4"], [True, False, True, eev(1200) > eev(300), True])

V.titre("a5 : longueur d'onde à partir de P et N")
E5 = 2.0e-3 / 5.92e15
l5 = 1.99e-25 / E5 * 1e9
V.ok(round(E5 * 1e19, 2) == 3.38 and round(l5) == 589 and round(E5 / e, 2) == 2.11, f"a5 : E = {E5:.3e} J, λ = {l5:.1f} nm")
V.saisies(Q["a5"], l5, tol=2)
V.ok(abs(POINTS["a5"]["lam"] - l5) < 0.5, "a5 : figure, repère à 589 nm")

# ====================================================================== quiz 2
V.titre("b1 : magnésium sous lumière rouge")
e1 = 1.99e-25 / 690e-9
V.ok(round(e1 * 1e19, 2) == 2.88 and round(e1 / e, 2) == 1.80, f"b1 : {e1:.3e} J = {e1 / e:.3f} eV")
V.ok(round(1243.125 / 3.7) == 336, "b1 : seuil du magnésium 336 nm (UV)")
V.vf(Q["b1"], e1 / e >= 3.7)
V.ok(round(POINTS["b1"]["eph"], 2) == 1.80, "b1 : figure, barre de 1,80 eV")

V.titre("b2 : observations ↔ interprétations")
g, d = Q["b2"]["gauche"], Q["b2"]["droite"]
V.ok("seuil" in g[0] and "un seul photon" in d[0] and "délai" in g[1] and "paquets" in d[1]
     and "nombre" in g[2] and "plus de photons" in d[2] and "fréquence" in g[3] and "E_{\\mathrm{c,max}}" in d[3],
     "b2 : couples seuil/un photon, délai/paquets, nombre/photons, fréquence/bilan")

V.titre("b3 : programme Python exécuté")
code = Q["b3"]["enonce"].split("```python")[1].split("```")[0]
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
lignes = tampon.getvalue().strip().splitlines()
V.ok(lignes == ["300 1.24", "380 0.37", "460 pas d'effet"], f"b3 : sortie {lignes}")
V.ok(Q["b3"]["choix"][0] == f"`{lignes[-1]}`", "b3 : bonne réponse = dernière ligne")
V.ok(Q["b3"]["choix"][1] == f"`460 {round(eev(460) - 2.9, 2)}`" and Q["b3"]["choix"][2] == f"`460 {round(eev(460), 1)}`"
     and Q["b3"]["choix"][3] == f"`{lignes[0]}`", "b3 : distracteurs = sans test, énergie du photon, première ligne")
V.ok(round(1243.125 / 2.9) == 429, "b3 : seuil du lithium 429 nm")
V.cle(Q["b3"], [True, False, False, False])

V.titre("b4 : droite E_c,max(ν) du rubidium")
a = h * 1e14 / e
nus = h * 0 + 2.2 / a
V.ok(proche(FM.B4["W"], 2.2) and round(nus, 1) == 5.3, f"b4 : ν_s = {nus:.3f} × 10¹⁴ Hz")
V.ok([round(y, 2) for y in POINTS["b4"]["ecs"]] == [0.29, 0.70, 1.11, 1.53], f"b4 : points {POINTS['b4']['ecs']}")
pente = (POINTS["b4"]["ecs"][3] - POINTS["b4"]["ecs"][0]) / 3e14 * e
V.ok(proche(pente, h, 1e-40), f"b4 : pente des mesures = {pente:.3e} J·s = h")
W4 = h * 5.3e14 / e
V.ok(round(h * 5.3e14 * 1e19, 1) == 3.5 and round(W4, 1) == 2.2, f"b4 : W = h ν_s = {W4:.3f} eV")
V.saisies(Q["b4"], 2.2, tol=0.06)
V.ok(round((1.53 - 0.29) / 3e14, 16) == 4.1e-15 or round((1.53 - 0.29) / 3e14 * 1e15, 1) == 4.1, "b4 : pente lue 4,1 × 10⁻¹⁵ eV·s")

V.titre("b5 : vitesse des électrons (aluminium, 200 nm)")
E5b = ej(200)
ec5 = E5b / e - 4.1
v5 = sqrt(2 * ec5 * e / me)
V.ok(proche(E5b * 1e19, 9.945, 1e-9) and round(E5b / e, 2) == 6.22 and round(ec5, 2) == 2.12, f"b5 : {E5b:.3e} J, E_c = {ec5:.4f} eV")
V.ok(round(2.12 * 1.60, 2) == 3.39 and abs(ec5 * e * 1e19 - 3.39) < 0.01 and round(v5 / 1e3) == 862, f"b5 : E_c = {ec5 * e:.3e} J, v = {v5:.0f} m/s")
V.saisies(Q["b5"], v5 / 1e3, tol=6)
V.ok(round(sqrt(2 * E5b / me) / 1e3) == 1478 and round(sqrt(ec5 * e / me) / 1e3) == 610,
     "b5 : distracteurs 1 478 (photon entier) et 610 (sans le 2) km/s")
V.ok(abs(POINTS["b5"]["v"] - v5) < 1, "b5 : figure, vitesse = calcul")

# ====================================================================== quiz 3
V.titre("c1 : rubidium à 530 nm, intensité doublée")
e1c = eev(530)
V.ok(round(ej(530) * 1e19, 2) == 3.75 and round(e1c, 2) == 2.35 and round(e1c - 2.2, 2) == 0.15, f"c1 : {e1c:.4f} eV")
V.vf(Q["c1"], e1c >= 2.2)
V.ok("bend" in FIG["c1_enonce"] and "otGreen" not in FIG["c1_enonce"], "c1 : figure de l'énoncé sans électrons ni vert")

V.titre("c2 : fonctionnement d'une cellule")
et = Q["c2"]["etapes"]
V.ok("cathode" in et[0] and "anode" in et[1] and "circuit extérieur" in et[2] and "microampèremètre" in et[3],
     "c2 : photon → anode attire → retour → mesure")
# sens des électrons dans le fil anode → µA (vers +x) et polarité du générateur (+ côté µA donc anode)
cor = FIG["c2_corrige"]
V.ok("(0.8,-1.4) -- (1.45,-1.4)" in cor, "c2 : électrons de l'anode vers le microampèremètre (sens réel)")
V.ok("(0.73,-2.12) -- (0.73,-2.68)" in cor and "{$+$}" in cor, "c2 : grande plaque (+) du côté de l'anode")

V.titre("c3 : courant d'une cellule")
I3 = 0.40 * 3.0e13 * e
V.ok(proche(I3, 1.92e-6, 1e-15), f"c3 : I = {I3:.3e} A")
V.saisies(Q["c3"], I3 * 1e6, tol=0.02)
V.ok(proche(POINTS["c3"]["I"], I3, 1e-15), "c3 : figure, intensité affichée = calcul")

V.titre("c4 : rendement d'un panneau")
Pl, Pe = 800 * 1.2, 30 * 5.6
V.ok(proche(Pl, 960) and proche(Pe, 168) and proche(Pe / Pl, 0.175) and proche(Pl - Pe, 792), f"c4 : {Pe}/{Pl} = {Pe / Pl}")
dist = [Pe / Pl, Pe / 800, Pe / (1000 * 1.2), (Pl - Pe) / Pl]
V.ok([round(100 * x, 1) for x in dist] == [17.5, 21.0, 14.0, 82.5], "c4 : choix reproduits (bon, sans surface, 1 000 W/m², pertes)")
V.cle(Q["c4"], [True, False, False, False])
V.ok(proche(POINTS["c4"]["Pel"], 168) and proche(POINTS["c4"]["Plum"], 960), "c4 : figure, barres 168 et 960 W")

V.titre("c5 : gap du GaAs")
l5c = h * c / (1.42 * e) * 1e9
V.ok(round(1.42 * e * 1e19, 2) == 2.27 and round(l5c) == 875, f"c5 : λmax = {l5c:.2f} nm")
V.saisies(Q["c5"], l5c, tol=3)
V.ok(abs(1240 / 1.42 - l5c) < 3, "c5 : la valeur approchée hc ≈ 1 240 eV·nm est acceptée")

# ====================================================================== épreuve de synthèse
V.titre("x1 : Soleil sous le seuil du nickel")
es = eev(290)
V.ok(round(ej(290) * 1e19, 2) == 6.86 and round(es, 2) == 4.29 and es < 5.0, f"x1 : photon de 290 nm = {es:.3f} eV < 5,0 eV")
V.cle(Q["x1"], [es < 5.0, False, False, False])
V.ok(round(POINTS["x1"]["esol"], 2) == 4.29, "x1 : figure, barre de 4,29 eV")

V.titre("x2 : seuil du nickel")
ls = h * c / (5.0 * e) * 1e9
V.ok(round(ls) == 249 and proche(5.0 * e, 8.0e-19, 1e-30), f"x2 : λ_s = {ls:.2f} nm")
V.saisies(Q["x2"], ls, tol=2)

V.titre("x3 : radiations détectées")
lams = [185, 220, 240, 260, 310]
V.ok([round(eev(x), 2) for x in lams] == [6.72, 5.65, 5.18, 4.78, 4.01], "x3 : énergies 6,72 / 5,65 / 5,18 / 4,78 / 4,01 eV")
V.cle(Q["x3"], [x <= ls for x in lams])
V.ok(proche(POINTS["x3"]["ls"], 1243.125 / 5.0, 1e-6), "x3 : figure, seuil à 249 nm")

V.titre("x4 : énergie cinétique à 220 nm")
e4 = eev(220)
V.ok(round(ej(220) * 1e19, 2) == 9.04 and round(e4, 2) == 5.65 and round(e4 - 5.0, 2) == 0.65
     and round((e4 - 5.0) * e * 1e19, 2) == 1.04, f"x4 : {e4:.4f} eV, E_c = {e4 - 5.0:.4f} eV")
V.saisies(Q["x4"], e4 - 5.0, tol=0.02)

V.titre("x5 : photons reçus par seconde")
N5 = 2.0e-9 / ej(220)
dist = [N5, 2.0e-9 / (h * c / 220), 2.0e-6 / ej(220), ej(220) / 2.0e-9]
V.ok([f"{x:.1e}" for x in dist] == ["2.2e+09", "2.2e+18", "2.2e+12", "4.5e-10"], "x5 : choix reproduits (bon, nm, µW, inverse)")
V.cle(Q["x5"], [True, False, False, False])

V.titre("x6 : courant détecté")
I6 = 0.10 * N5 * e
V.ok(round(I6 * 1e12, 1) == 35.4 and round(2.2e8 * e * 1e11, 1) == 3.5, f"x6 : I = {I6:.3e} A")
V.saisies(Q["x6"], I6 * 1e12, tol=0.6)
V.ok(round(N5 * e * 1e12) == 354, "x6 : distracteur sans les 10 % = 354 pA")
V.ok(proche(POINTS["x6"]["I"], I6, 1e-18), "x6 : figure, courant = calcul")

V.titre("x7 : cathode de baryum")
lba = h * c / (2.5 * e) * 1e9
V.ok(round(lba) == 497 and lba > 400, f"x7 : λ_s(baryum) = {lba:.1f} nm, dans le visible")
V.vf(Q["x7"], lba < 290)
V.ok(round(POINTS["x7"]["lcs"]) == 497 and round(POINTS["x7"]["lni"]) == 249, "x7 : figure, seuils 249 et 497 nm")

V.titre("x8 : flamme deux fois plus intense")
V.ok(round(2 * I6 * 1e12) == 71, "x8 : courant doublé ≈ 71 pA")
V.cle(Q["x8"], [True, True, True, False, False])

V.fin()
