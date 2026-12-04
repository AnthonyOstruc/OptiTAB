# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Résoudre des problèmes de géométrie » (mathématiques Seconde, notion 169).

Tout est recalculé en valeurs exactes (Fraction, sympy) : projeté orthogonal et distance (minimum sur la droite),
distance par deux calculs d'aire, rampe (sinus et non tangente), cosinus-sinus-tangente lus sur le triangle,
sin α à partir de cos α, triangle inscrit dans un demi-cercle (angle droit et 35), Thalès, volume du cône,
carré dans un repère (milieux, réciproque de Pythagore, côtés), réduction k², k³, maxima des fonctions
d'optimisation (forme canonique développée, valeurs possibles de x), enclos dans un angle de murs ; épreuve de la
tente (Pythagore, aire, volume du prisme, angle, distance HK, barre de Thalès, porte d'aire maximale, bilan) ;
valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as F
from math import acos, atan, cos, degrees, hypot, isclose, pi, radians, sin, sqrt, tan
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
X = sp.Symbol("x", real=True)


def proche(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("(figure" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_223.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_139.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les sept parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
for mot in ("tente", "cornet", "rampe", "enclos rectangulaire avec $30$", "deux murs", "\\dfrac{7}{25}", "0{,}28",
            "$37$", "7{,}5", "2{,}5", "1{,}6", "1{,}5", "2{,}4", "1{,}7", "(x - 6)^{2}", "(x - 10)^{2}",
            "(2\\,;1)", "(5\\,;2)", "(4\\,;5)", "(1\\,;4)", "(3\\,;3)", "$41$", "$29$", "$21$", "$6°$", "$45$", "rst", "klm"):
    V.ok(mot.lower() not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for nom in ("a1_enonce", "a4_enonce", "b1_enonce", "b4_enonce", "c3_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom], f"{nom} : énoncé sans vert")
V.ok(not any(s in FIG["a1_enonce"] for s in ("$3$", "$5$", "sqrt")), "a1_enonce : aucune longueur (la réponse se lit sur la figure)")
V.ok(not any(s in FIG["a4_enonce"] for s in ("hypot", "adjacent", "opposé")), "a4_enonce : côtés non nommés")
V.ok("$35" not in FIG["b1_enonce"] and "BC" not in FIG["b1_enonce"], "b1_enonce : BC non donné")
V.ok("15" not in FIG["c3_enonce"] and "225" not in FIG["c3_enonce"], "c3_enonce : ni 15 ni 225")
V.ok(not any(s in FIG["ex_enonce"] for s in ("1{,}7", "1{,}2", "2{,}88", "K$", "D$", "0{,}9")), "ex_enonce : données seulement")

# ================================================================ quiz 1
V.titre("Quiz 1 : projeté orthogonal et triangle rectangle")
A1 = FM.A1
M, H = A1["M"], A1["H"]
V.ok(H[1] == 0 and H[0] == M[0], "a1 : H sur d, (MH) perpendiculaire à d")
dist = {n: hypot(A1[n][0] - M[0], A1[n][1] - M[1]) for n in "HNP"}
pts_d = [(x / 10, 0) for x in range(-52, 37)]
V.ok(all(hypot(p[0] - M[0], p[1] - M[1]) >= dist["H"] - 1e-12 for p in pts_d) and dist["N"] == 5 and isclose(dist["P"], sqrt(13)),
     "a1 : MH = 3 est le minimum de la distance de M aux points de d ; MN = 5, MP = √13")
V.cle(Q["a1"], [True, False, False, (dist["N"] + dist["P"]) / 2 == dist["H"]])
ST = sqrt(20 ** 2 + 21 ** 2)
V.ok(ST == 29 and F(20 * 21, 29) == F(420, 29) and isclose(POINTS["a2"]["RK"], 420 / 29), "a2 : ST = 29, RK = 420/29 (figure : projeté calculé)")
K2 = POINTS["a2"]["K"]
V.ok(abs(K2[0] * (-20) + K2[1] * 21) < 1e-9 and isclose(K2[0] / 20 + K2[1] / 21, 1), "a2_corrige : K sur (ST) et (RK) ⟂ (ST)")
V.vf(Q["a2"], F(20 * 21, 29) == F(420, 29))
L3 = 0.5 / sin(radians(6))
V.ok(round(L3, 2) == 4.78 and round(0.5 / tan(radians(6)), 2) == 4.76 and isclose(POINTS["a3"]["L"], L3),
     "a3 : L = 0,5 / sin 6° ≈ 4,78 ; distracteur tangente 4,76")
V.saisies(Q["a3"], round(L3, 2), 0.006)
V.ok(abs(L3 - 4.78) < 0.005, "a3 : 4,78 est l'arrondi au centième")
K4, L4, M4 = FM.K4, FM.L4, FM.M4
KL, LM, KM = L4[0] - K4[0], M4[1] - L4[1], hypot(M4[0] - K4[0], M4[1] - K4[1])
al = atan(LM / KL)
V.ok(L4[1] == K4[1] and L4[0] == M4[0], "a4 : triangle rectangle en L (figure)")
V.ok(isclose(cos(al), KL / KM) and isclose(sin(al), LM / KM) and isclose(tan(al), LM / KL) and isclose(cos(al) ** 2 + sin(al) ** 2, 1),
     "a4 : cos = KL/KM, sin = LM/KM, tan = LM/KL, cos² + sin² = 1")
V.ok(Q["a4"]["droite"] == ["$\\dfrac{KL}{KM}$", "$\\dfrac{LM}{KM}$", "$\\dfrac{LM}{KL}$", "$1$"], "a4 : paires dans l'ordre")
c5 = F(7, 25)
s5 = sp.sqrt(1 - sp.Rational(7, 25) ** 2)
V.ok(s5 == sp.Rational(24, 25), "a5 : sin α = 24/25")
V.cle(Q["a5"], [s5 == sp.Rational(24, 25), s5 / sp.Rational(7, 25) == sp.Rational(24, 7), s5 == sp.Rational(18, 25),
                c5 < F(1, 2), c5 + F(24, 25) == 1])
V.ok(1 - c5 == F(18, 25) and round(degrees(acos(7 / 25)), 1) == 73.7, "a5 : distracteur 1 − cos = 18/25 ; α ≈ 73,7°")

# ================================================================ quiz 2
V.titre("Quiz 2 : configurations, aires et volumes")
B1 = FM.B1
A, B, C = B1["A"], B1["B"], B1["C"]
CA, CB = (A[0] - C[0], A[1] - C[1]), (B[0] - C[0], B[1] - C[1])
V.ok(isclose(POINTS["b1"]["OC"], 18.5) and abs(CA[0] * CB[0] + CA[1] * CB[1]) < 1e-9 and isclose(hypot(*CA), 12)
     and isclose(hypot(*CB), 35), "b1 : C sur le cercle, angle droit en C, AC = 12, BC = 35 (figure)")
V.cle(Q["b1"], [37 ** 2 - 12 ** 2 == 35 ** 2, False, 37 - 12 == 35, 37 + 12 == 35])
V.ok(37 ** 2 + 12 ** 2 == 1513 and 37 ** 2 - 12 ** 2 == 1225, "b1 : distracteur √1 513")
B2 = POINTS["b2"]
V.ok(isclose(hypot(B2["B"][0] - B2["C"][0], B2["B"][1] - B2["C"][1]), 7.5) and isclose(hypot(B2["D"][0] - B2["E"][0], B2["D"][1] - B2["E"][1]), 3),
     "b2_corrige : BC = 7,5 et DE = 3 dans la figure")
V.vf(Q["b2"], F(4, 10) * F(15, 2) == 3)
V.ok(F(4, 6) * F(15, 2) == 5, "b2 : distracteur AD/DB → 5")
Vc = sp.Rational(1, 3) * sp.pi * sp.Rational(5, 2) ** 2 * 12
V.ok(Vc == 25 * sp.pi and round(float(Vc)) == 79 and round(float(3 * Vc)) == 236, "b3 : V = 25π ≈ 79 ; sans le tiers 236")
V.saisies(Q["b3"], round(float(Vc)), 0.5)
T3 = POINTS["b3"]["tangence"]
a3, b3, H3 = 2.5 * FM.KB3, 0.24, 12 * FM.KB3
V.ok(abs(T3[0] ** 2 / a3 ** 2 + (T3[1] - H3) ** 2 / b3 ** 2 - 1) < 1e-9
     and abs((T3[0] / a3 ** 2) * (0 - T3[0]) + ((T3[1] - H3) / b3 ** 2) * (0 - T3[1])) < 1e-9,
     "b3_corrige : génératrices tangentes à l'ellipse de base")
P4 = {n: (F(x), F(y)) for n, (x, y) in POINTS["b4"].items()}


def d2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def mil(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


V.ok(mil(P4["A"], P4["C"]) == mil(P4["B"], P4["D"]) == (3, 3), "b4 : diagonales de même milieu (3 ; 3)")
V.ok(d2(P4["A"], P4["B"]) + d2(P4["B"], P4["C"]) == d2(P4["A"], P4["C"]) == 20 and d2(P4["A"], P4["B"]) == d2(P4["B"], P4["C"]) == 10,
     "b4 : AB² + BC² = 20 = AC², AB = BC = √10")
et = Q["b4"]["etapes"]
V.ok("milieu" in et[0] and "parallélogramme" in et[1] and "20" in et[2] and "rectangle" in et[3] and "carré" in et[4],
     "b4 : parallélogramme → angle droit → rectangle → carré")
V.ok(FIG["b4_corrige"].count("sqrt{10}") == 2 and "I(3" in FIG["b4_corrige"], "b4_corrige : √10 sur [BC] et dans la légende ; I(3 ; 3)")
k5 = F(1, 3)
V.ok(6 * 3 * 3 == 54 and F(54) * k5 ** 3 == 2 == 2 * 1 * 1 and F(18) * k5 ** 2 == 2, "b5 : 54 → 2 cm³ ; face 18 → 2 cm²")
aire_tot = 2 * (6 * 3 + 6 * 3 + 3 * 3)
V.cle(Q["b5"], [k5 ** 2 == F(1, 9), k5 ** 3 == F(1, 27), k5 ** 3 == F(1, 3), F(54) * k5 ** 3 == 2,
                F(2 * (2 + 2 + 1), aire_tot) == F(1, 3)])
V.ok(POINTS["b5"] == {"grand": 54, "petit": 2, "face_grand": 18, "face_petit": 2}, "b5_corrige : valeurs de la figure")

# ================================================================ quiz 3
V.titre("Quiz 3 : optimisation, démarche, réflexes")
A_ = 72 - 2 * (X - 6) ** 2
V.ok(sp.maximum(A_, X, sp.Interval.open(0, 12)) == 72 and sp.solve(sp.Eq(A_, 72), X) == [6], "c1 : maximum 72 pour x = 6")
V.cle(Q["c1"], [True, False, False, False])
V.ok(POINTS["c1"]["sommet"] == (6, 72) and POINTS["c1"]["bords"] == (0, 0), "c1_corrige : sommet (6 ; 72), aire nulle en 0 et 12")
g = 30 - (X - 10) ** 2 / 4
V.ok(sp.maximum(g, X, sp.Interval(0, 8)) == 29 and g.subs(X, 8) == 29 and sp.maximum(g, X, sp.Reals) == 30,
     "c2 : sur [0 ; 8] le maximum vaut 29 (et 30 seulement pour x = 10)")
V.vf(Q["c2"], sp.maximum(g, X, sp.Interval(0, 8)) == 30)
V.ok(POINTS["c2"]["g8"] == 29 and POINTS["c2"]["g0"] == 5 and POINTS["c2"]["sommet"] == (10, 30), "c2_corrige : g(8) = 29, g(0) = 5")
A3 = X * (30 - X)
V.ok(sp.expand(225 - (X - 15) ** 2 - A3) == 0 and sp.maximum(A3, X, sp.Interval.open(0, 30)) == 225, "c3 : x(30 − x) = 225 − (x − 15)², max 225")
V.saisies(Q["c3"], 225, 0)
V.ok(sp.Rational(15, 2) ** 2 == sp.Rational(225, 4) and POINTS["c3"] == {"x": 15, "aire": 225}, "c3 : distracteur 4 côtés grillagés 56,25 ; figure 15 × 15")
V.ok(Q["c4"]["droite"] == ["le théorème de Pythagore", "la trigonométrie", "le théorème de Thalès", r"la formule $h = \dfrac{2\mathcal{A}}{\text{base}}$"],
     "c4 : outils dans l'ordre des situations")
V.ok(all(t in FIG["c4_corrige"] for t in ("Pythagore", "trigonométrie", "Thalès", "2\\mathcal{A}")), "c4_corrige : les quatre outils illustrés")
V.cle(Q["c5"], [True, sp.sqrt(1 - sp.Rational(28, 100) ** 2) == sp.Rational(72, 100), 9 ** 2 + 40 ** 2 == 41 ** 2,
                sp.sqrt(45) == 45, False])
V.ok(sp.sqrt(1 - sp.Rational(28, 100) ** 2) == sp.Rational(96, 100) and round(float(sp.sqrt(45)), 2) == 6.71,
     "c5 : sin α = 0,96 ; √45 ≈ 6,71")
V.ok(POINTS["c5"] == [True, False, True, False, False], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : la tente")
T = FM.TENTE
V.ok(T == {"BC": 1.6, "AH": 1.5, "long": 2.4}, "données de la tente dessinées : 1,6 ; 1,5 ; 2,4")
BH, AH, Lg = F(8, 10), F(15, 10), F(24, 10)
AB2 = BH ** 2 + AH ** 2
V.ok(AB2 == F(289, 100), "x1 : AB² = 2,89, AB = 1,7")
V.cle(Q["x1"], [AB2 == F(17, 10) ** 2, AB2 == F(23, 10) ** 2, False, False])
V.ok(F(16, 10) ** 2 + AH ** 2 == F(481, 100) and AH ** 2 - BH ** 2 == F(161, 100), "x1 : distracteurs √4,81 et √1,61")
aire = F(16, 10) * AH / 2
V.vf(Q["x2"], aire == F(12, 10))
vol = aire * Lg
V.ok(vol == F(288, 100) and vol / 3 == F(96, 100) and F(16, 10) * AH * Lg == F(576, 100), "x3 : V = 2,88 ; tiers 0,96 ; pavé 5,76")
V.saisies(Q["x3"], 2.88, 0.001)
ang = degrees(atan(1.5 / 0.8))
V.ok(round(ang) == 62 and round(degrees(atan(0.8 / 1.5))) == 28 and isclose(POINTS["x4"], ang), "x4 : angle ≈ 61,9° → 62° ; distracteur 28°")
V.saisies(Q["x4"], round(ang), 0)
HK = (BH * AH / 2) * 2 / F(17, 10)
V.ok(HK == F(12, 17) and isclose(POINTS["x5"]["HK"], 12 / 17), "x5 : HK = 12/17 (figure : projeté calculé)")
Kx, Ky = POINTS["x5"]["K"]
V.ok(abs((Kx + 0.8) * 1.5 - Ky * 0.8) < 1e-9 and abs(Kx * 0.8 + Ky * 1.5) < 1e-9, "x5_corrige : K sur (AB) et (HK) ⟂ (AB)")
et5 = Q["x5"]["etapes"]
V.ok("0{,}6" in et5[0] and "HK" in et5[1] and "1{,}2" in et5[2] and "12}{17}" in et5[3], "x5 : étapes dans l'ordre du calcul")
DE = (AH - F(9, 10)) / AH * F(16, 10)
V.ok(DE == F(64, 100) and F(9, 10) / AH * F(16, 10) == F(96, 100) and isclose(POINTS["x6"]["DE"], 0.64), "x6 : DE = 0,64 ; distracteur 0,96")
V.vf(Q["x6"], DE == F(96, 100))
Ap = X * sp.Rational(16, 15) * (sp.Rational(3, 2) - X)
V.ok(sp.expand(Ap - (sp.Rational(3, 5) - sp.Rational(16, 15) * (X - sp.Rational(3, 4)) ** 2)) == 0
     and sp.maximum(Ap, X, sp.Interval.open(0, sp.Rational(3, 2))) == sp.Rational(3, 5),
     "x7 : aire = 0,6 − 16/15 (x − 0,75)², maximum 0,6 pour x = 0,75")
V.ok(sp.Rational(16, 15) * sp.Rational(3, 4) == sp.Rational(4, 5) and POINTS["x7"]["S_sur_AB"] < 1e-9 and isclose(POINTS["x7"]["aire"], 0.6),
     "x7_corrige : porte 0,75 × 0,8, sommet S sur [AB]")
V.saisies(Q["x7"], 0.6, 0.001)
V.cle(Q["x8"], [2 * F(17, 10) * Lg == F(816, 100), 2 * AB2 == F(16, 10) ** 2,
                round(2 * degrees(atan(0.8 / 1.5))) == 56, vol / 8 == F(144, 100), F(16, 10) * Lg == F(384, 100)])
V.ok(vol / 8 == F(36, 100) and vol / 2 == F(144, 100), "x8 : maquette 0,36 m³ (distracteur ÷ 2 = 1,44)")
V.ok(POINTS["x8"] == [True, False, True, False, True], "x8_corrige : verdicts du tableau")
tp = POINTS["tente"]
V.ok(all(isclose(tp[n + "'"][0] - tp[n][0], FM.DPX) and isclose(tp[n + "'"][1] - tp[n][1], FM.DPY) for n in "ABC")
     and isclose(hypot(FM.DPX, FM.DPY), 2.4 * 0.5 * FM.KT), "ex_enonce : prisme droit (translation de 2,4 m × 0,5 en perspective)")
fe = FIG["ex_enonce"]
V.ok(fe.count("dash pattern=on 2.5pt off 1.8pt") == 3, "ex_enonce : trois arêtes cachées en pointillés (BB', B'A', B'C')")

V.fin()
