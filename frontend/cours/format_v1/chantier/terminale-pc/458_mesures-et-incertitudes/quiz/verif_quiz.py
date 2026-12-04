# -*- coding: utf-8 -*-
"""Vérifications du quiz « Mesures et incertitudes » (notion 458).

Toutes les réponses refaites par le calcul (moyenne d'un histogramme, type A s/√n, type B graduation/√12 et a/√3,
différences et quotients, arrondis par excès, écarts normalisés simple et à deux mesures, programme de Monte-Carlo
exécuté, épreuve des fentes d'Young : valeur aberrante, moyenne, écart-type, λ = a i / D, incertitude composée,
compatibilité), distracteurs reproduits, figures relues (valeurs calculées = valeurs affichées), énoncés sans vert,
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import math
import sys
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def excès(x, decimales):
    """Arrondi par excès à la décimale donnée."""
    k = 10 ** decimales
    return math.ceil(x * k - 1e-9) / k


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_459.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_397.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("0{,}4\\ \\mathrm{g}", "25{,}0", "43{,}6", "872", "14{,}62", "0{,}24\\ \\mathrm{mL}", "0{,}40\\ \\mathrm{s}", "52{,}37",
            "77{,}42", "12{,}437", "1{,}2846", "0{,}0172", "18{,}4", "31{,}7", "0{,}12\\ \^\circ\mathrm{C}", "6{,}12", "48{,}5", "4{,}05",
            "4{,}18", "20{,}4", "19{,}6", "focale", "ultrasons", "337{,}2", "343{,}2", "chariot", "650", "632", "fentes", "47{,}45",
            "52{,}4", "laser", "interfrange", "lanceur", "calorimétrie", "4{,}745", "0.250", "3.20"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "coteV", "guideV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or q["figure_corrige"] in FIG for q in V.QUESTIONS), "toutes les figures de corrigé existent")

# ====================================================================== quiz 1
V.titre("a1 : erreur systématique")
V.ok(proche(POINTS["a1"]["moy"], 25.4, 1e-9) and POINTS["a1"]["n"] == 20, f"a1 : figure, 20 pesées de moyenne {POINTS['a1']['moy']:.3f} g")
V.ok(proche(POINTS["a1"]["moy"] - FM.A1["vraie"], 0.4, 1e-9), "a1 : décalage de la moyenne = 0,4 g")
V.vf(Q["a1"], False)

V.titre("a2 : moyenne d'après l'histogramme")
cl = FM.A2["classes"]
n2 = sum(c for _, c in cl)
s2 = sum(x * c for x, c in cl)
V.ok(n2 == 20 and s2 == 872 and proche(s2 / n2, 43.6, 1e-12), f"a2 : {s2} / {n2} = {s2 / n2}")
V.ok(round(s2 / 6, 1) == 145.3 and max(cl, key=lambda t: t[1])[0] == 43, "a2 : distracteurs 145,3 (÷ 6 barres) et 43 (mode)")
V.saisies(Q["a2"], s2 / n2, tol=0.05)
V.ok(proche(POINTS["a2"]["moy"], 43.6, 1e-12) and POINTS["a2"]["n"] == 20, "a2 : figure, moyenne marquée à 43,6 cm")

V.titre("a3 : type A")
u3 = 0.24 / sqrt(16)
V.ok(proche(u3, 0.06, 1e-12) and proche(0.24 / 16, 0.015) and proche(0.24 * 4, 0.96), "a3 : 0,06 ; distracteurs 0,015 et 0,96")
V.cle(Q["a3"], [True, False, False, False])
V.ok(proche(POINTS["a3"]["u"], u3, 1e-12) and proche(FM.A3["moy"], 14.62) and proche(FM.A3["s"], 0.24), "a3 : figure, ± s et ± s/√16")

V.titre("a4 : choisir l'évaluation")
V.ok(round(2 / sqrt(12), 2) == 0.58 and round(0.05 / sqrt(3), 3) == 0.029 and proche(0.40 / sqrt(25), 0.08, 1e-12)
     and round(0.01 / sqrt(12), 3) == 0.003, "a4 : 0,58 mL ; 0,029 mm ; 0,08 s ; 0,003 s ≪ temps de réaction")
g, d = Q["a4"]["gauche"], Q["a4"]["droite"]
V.ok("éprouvette" in g[0] and "\\sqrt{12}" in d[0] and "pied à coulisse" in g[1] and "\\sqrt{3}" in d[1]
     and "25" in g[2] and "\\sqrt{25}" in d[2] and "main" in g[3] and "réaction" in d[3], "a4 : couples dans l'ordre")

V.titre("a5 : masse par différence")
u1 = 0.05 / sqrt(3)
u5 = sqrt(2) * u1
V.ok(round(u1, 3) == 0.029 and round(u5, 3) == 0.041 and round(77.42 - 52.37, 2) == 25.05, f"a5 : u(m1) = {u1:.4f}, u(m) = {u5:.4f} g")
V.ok(round(2 * u1, 3) == 0.058, "a5 : distracteur 0,058 (somme simple)")
V.saisies(Q["a5"], u5, tol=0.003)
V.ok(proche(POINTS["a5"]["u"], u5, 1e-12) and "52{,}37" in FIG["a5_enonce"] and "77{,}42" in FIG["a5_enonce"], "a5 : figure, affichages et u(m)")

# ====================================================================== quiz 2
V.titre("b1 : chiffres significatifs")
V.ok(round(12.437, 1) == 12.4, "b1 : 12,437 → 12,4")
V.vf(Q["b1"], False)

V.titre("b2 : arrondir l'incertitude")
V.ok(proche(excès(0.0172, 2), 0.02) and round(1.2846, 2) == 1.28 and round(0.0172, 2) == 0.02 and math.floor(0.0172 * 100) / 100 == 0.01,
     "b2 : u → 0,02 par excès ; valeur → 1,28 ; 0,01 = arrondi par défaut")
V.cle(Q["b2"], [True, False, False, False])

V.titre("b3 : ordre de l'écriture")
et = Q["b3"]["etapes"]
V.ok("aberrante" in et[0] and "écart-type" in et[1] and "\\sqrt{n}" in et[2] and "par excès" in et[3] and "même décimale" in et[4],
     "b3 : aberrante → x̄, s → s/√n → arrondi de u → écriture")

V.titre("b4 : incertitude sur une différence")
u4 = sqrt(0.12 ** 2 + 0.12 ** 2)
V.ok(round(u4, 2) == 0.17 and proche(excès(u4, 1), 0.2) and round(0.12 ** 2 * 2, 4) == 0.0288 and round(31.7 - 18.4, 1) == 13.3,
     f"b4 : u = {u4:.4f} °C ; 0,2 par excès ; Δθ = 13,3 °C")
V.saisies(Q["b4"], u4, tol=0.03)
V.ok(proche(POINTS["b4"]["uc"], u4, 1e-12) and proche(FM.B4["u"], 0.12), "b4 : figure, hypoténuse = 0,17 °C")

V.titre("b5 : incertitude sur un quotient")
U, uU, I, uI = 6.12, 0.03, 48.5e-3, 0.6e-3
R = U / I
rR = sqrt((uU / U) ** 2 + (uI / I) ** 2)
V.ok(round(R, 1) == 126.2 and round(uU / U * 100, 2) == 0.49 and round(uI / I * 100, 2) == 1.24 and round(rR * 100, 2) == 1.33,
     f"b5 : R = {R:.2f} Ω ; 0,49 % ; 1,24 % ; {rR * 100:.3f} %")
V.ok(round(rR * R, 1) == 1.7 and round((uU / U + uI / I) * R, 1) == 2.2 and round((uU / U + uI / I) * 100, 2) == 1.73,
     f"b5 : u(R) = {rR * R:.3f} Ω ; distracteur 2,2 Ω (somme des relatives)")
V.saisies(Q["b5"], rR * R, tol=0.1)
V.ok(proche(POINTS["b5"]["rR"], rR * 100, 1e-9), "b5 : figure, barres 0,49 / 1,24 / 1,33 %")

# ====================================================================== quiz 3
V.titre("c1 : capacité thermique de l'eau")
z1 = abs(4.05 - 4.18) / 0.08
V.ok(round(z1, 1) == 1.6 and round(4.05 - 0.16, 2) == 3.89 and round(4.05 + 0.16, 2) == 4.21, f"c1 : z = {z1:.3f} ; intervalle [3,89 ; 4,21]")
V.vf(Q["c1"], z1 <= 2)
V.ok(proche(POINTS["c1"]["z"], z1, 1e-9), "c1 : figure, z affiché = calcul")

V.titre("c2 : interpréter et améliorer")
V.ok(proche(1 / sqrt(4), 0.5) and proche(1 / sqrt(16), 0.25) and proche(1 / sqrt(100), 0.1), "c2 : 4 fois plus → ÷ 2 ; 100 fois plus → ÷ 10")
V.cle(Q["c2"], [False, True, False, True, True])

V.titre("c3 : deux méthodes")
z3 = abs(20.4 - 19.6) / sqrt(0.3 ** 2 + 0.4 ** 2)
V.ok(proche(z3, 1.6, 1e-9) and proche(0.8 / 0.4, 2.0, 1e-9) and round(0.8 / 0.3, 1) == 2.7 and round(0.8 / 0.7, 1) == 1.1,
     f"c3 : z = {z3:.4f} ; distracteurs 2,0 / 2,7 / 1,1")
V.saisies(Q["c3"], z3, tol=0.05)
V.ok(proche(POINTS["c3"]["z"], z3, 1e-9), "c3 : figure, z = 1,6")

V.titre("c4 : programme de Monte-Carlo exécuté")
code = Q["c4"]["enonce"].split("```python")[1].split("```")[0]
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
lignes = tampon.getvalue().strip().splitlines()
V.ok(lignes == ["1.28 0.04"], f"c4 : sortie {lignes}")
V.ok(Q["c4"]["choix"][0] == f"`{lignes[-1]}`", "c4 : bonne réponse = ligne affichée")
Ec = 0.5 * 0.250 * 3.20 ** 2
rE = sqrt((0.001 / 0.250) ** 2 + (2 * 0.05 / 3.20) ** 2)
V.ok(round(Ec, 2) == 1.28 and round(rE * Ec, 2) == 0.04 and round(sqrt((0.001 / 0.25) ** 2 + (0.05 / 3.2) ** 2) * Ec, 2) == 0.02
     and round((0.001 / 0.25 + 2 * 0.05 / 3.2) * Ec, 2) == 0.05, f"c4 : relation {rE * Ec:.4f} J ; distracteurs 0,02 (v non doublée) et 0,05 (somme)")
V.ok(round(rE * 100, 1) == 3.2 and round(2 * 0.05 / 3.2 * 100, 1) == 3.1, "c4 : 3,1 % pour v², 3,2 % au total")
V.cle(Q["c4"], [True, False, False, False])

V.titre("c5 : écart-type ou incertitude-type")
u5c = 3.0 / sqrt(9)
z5 = abs(337.2 - 343.2) / u5c
V.ok(proche(u5c, 1.0) and round(z5, 6) == 6.0 and round(abs(337.2 - 343.2) / 3.0, 6) == 2.0, f"c5 : u = 1,0 ; z = {z5:.3f} ; avec s : 2,0")
V.saisies(Q["c5"], z5, tol=0.1)
V.ok(proche(POINTS["c5"]["z"], z5, 1e-9), "c5 : figure, z = 6,0")

# ====================================================================== épreuve
V.titre("Épreuve : la longueur d'onde d'un laser")
L = FM.EX["L"]
ret = [x for x in L if x != 52.4]
V.ok(len(L) == 9 and len(ret) == 8 and min(abs(52.4 - x) for x in ret) > 4 and round(52.4 / 11, 2) == 4.76, "x1 : 52,4 isolée ; 52,4/11 = 4,76 mm")
V.ok(all(f"{v_:.1f}".replace(".", "{,}") in V.QUIZ["quiz"][3]["contexte"] for v_ in L), "x1 : les 9 mesures figurent dans l'énoncé")
V.cle(Q["x1"], [True, False, False, False])
Lm = mean(ret)
V.ok(proche(sum(ret), 379.6, 1e-9) and proche(Lm, 47.45, 1e-9) and proche(mean(L), 48.0, 1e-9) and proche(sum(L), 432.0, 1e-9),
     f"x2 : moyenne {Lm} mm ; avec la valeur aberrante {mean(L)} mm")
V.saisies(Q["x2"], Lm, tol=0.02)
V.ok(proche(POINTS["x2"]["moy"], Lm, 1e-9), "x2 : figure, moyenne 47,45 mm")
ua = 0.005 / sqrt(3)
uD = 0.01 / sqrt(12)
V.ok(round(ua, 4) == 0.0029 and round(uD, 3) == 0.003, f"x3 : u(a) = {ua:.5f} mm ; u(D) = {uD:.5f} m")
s = stdev(ret)
uL = s / sqrt(8)
V.ok(round(s, 2) == 0.41 and round(uL, 3) == 0.145 and proche(excès(uL / 10, 3), 0.015) and round(0.41 / 10, 3) == 0.041
     and round(0.41 / 8 / 10, 4) == 0.0051, f"x4 : s = {s:.4f} mm, u(L) = {uL:.4f} mm, u(i) = {uL / 10:.5f} → 0,015 mm")
V.cle(Q["x4"], [True, False, False, False])
i = Lm / 10
lam = 0.200e-3 * i * 1e-3 / 1.500 * 1e9
V.ok(proche(i, 4.745, 1e-12) and round(lam, 1) == 632.7 and round(lam * 10) == 6327, f"x5 : λ = {lam:.3f} nm")
V.saisies(Q["x5"], lam, tol=1)
ra, ri, rD = 0.0029 / 0.200, 0.015 / i, 0.003 / 1.500
rl = sqrt(ra ** 2 + ri ** 2 + rD ** 2)
ul = rl * lam
V.ok(round(ra * 100, 2) == 1.45 and round(ri * 100, 2) == 0.32 and round(rD * 100, 2) == 0.20 and round(rl * 100, 2) == 1.50
     and round(ul, 2) == 9.47, f"x6 : {ra * 100:.3f} / {ri * 100:.3f} / {rD * 100:.3f} % → {rl * 100:.3f} %, u(λ) = {ul:.3f} nm")
V.ok(round((ra + ri + rD) * 100, 2) == 1.97 and round((ra + ri + rD) * lam, 1) == 12.4, "x6 : distracteur somme des relatives 12,4 nm")
V.saisies(Q["x6"], ul, tol=0.6)
V.ok(proche(POINTS["x6"]["ul"], ul, 1e-9) and proche(POINTS["x6"]["lam"], lam, 1e-9), "x6 : figure, barres et u(λ)")
V.ok(proche(excès(ul, 1), 9.5) and round(lam, 1) == 632.7 and round(lam, 2) == 632.67, "x7 : 9,47 → 9,5 par excès ; 632,7 nm")
V.cle(Q["x7"], [True, False, False, False])
z8 = abs(632.7 - 650) / 9.5
V.ok(round(z8, 1) == 1.8 and round(632.7 - 19, 1) == 613.7 and round(632.7 + 19, 1) == 651.7, f"x8 : z = {z8:.3f} ; intervalle [613,7 ; 651,7]")
V.vf(Q["x8"], z8 <= 2)
V.ok(round(POINTS["x8"]["z"], 1) == 1.8, "x8 : figure, z ≈ 1,8")
u_sans_i = sqrt(ra ** 2 + (ri / sqrt(2)) ** 2 + rD ** 2) * lam
u_fentes = sqrt((0.001 / sqrt(3) / 0.200) ** 2 + ri ** 2 + rD ** 2) * lam
z9 = abs(lam - 650) / (ul / 3)
V.ok(round(u_sans_i, 1) == 9.4 and round(u_fentes) == 3 and round(z9, 1) == 5.5, f"x9 : 2× plus de L → {u_sans_i:.2f} nm ; fentes ± 0,001 → {u_fentes:.2f} nm ; z = {z9:.2f}")
V.cle(Q["x9"], [True, False, True, True, False])
V.ok(round(POINTS["x9"]["z3"], 1) == 5.5, "x9 : figure, z ≈ 5,5 avec u/3")

V.fin()
