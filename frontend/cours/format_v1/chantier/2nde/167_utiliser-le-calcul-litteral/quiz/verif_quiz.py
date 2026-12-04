# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Utiliser le calcul littéral » (mathématiques Seconde, notion 167).

Tout est recalculé : exposants (règles des puissances), écriture scientifique, racines (sympy exact), fractions
(Fraction), développements et factorisations (sympy.expand), formes de f, équations (sympy.solve), inéquations
(sympy.solveset sur les réels), contre-exemples balayés sur une grille, épreuve du bassin (aires, volume, budget) ;
les valeurs des figures sont relues dans POINTS ; données absentes du cours, des exercices et de la fiche ;
distracteurs = erreurs typiques.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
x, b = sp.symbols("x b", real=True)
R = sp.S.Reals
oo = sp.oo


def meme(e1, e2):
    return sp.simplify(e1 - e2) == 0


def ens(ineq):
    return sp.solveset(ineq, x, R)


GRILLE = [F(n, 4) for n in range(-40, 41)]

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_213.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_135.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
nombres = set(re.findall(r"\d+", tout.replace("\\,", "")))
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les sept parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
for n in ("32", "196", "156", "80", "3000", "216", "66", "64", "84", "120", "247"):
    V.ok(n not in nombres, f"le nombre {n} est absent du cours, des exercices et de la fiche")
for mot in ("bassin", "allée", "trapèze", "budget", "carrelage", "4x^{2}", "(3x - 2)^{2}", "(3x - 1)^{2} - 16",
            "(x + 2)^{2} - 9", "\\sqrt{98}", "\\sqrt{32}", "7^{", "\\sqrt{24}"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "12x", "36", "x^{2}")),
     "ex_enonce : bassin, allée et cotes seulement, sans réponse ni vert")
V.ok("$x + 6$" in FIG["ex_enonce"] and "$3$ m" in FIG["ex_enonce"], "ex_enonce : cotes x + 6 et 3 m")

# ================================================================ quiz 1
V.titre("Quiz 1 : puissances et racines carrées")
exps = [4 + (-9) - (-6), 4 - 9 - 6, 4 + 9 + 6, 4 * 9 * 6]
V.ok(Q["a1"]["choix"] == ["$7$" if e == 1 else f"$7^{{{e}}}$" for e in exps],
     "a1 : choix 7, 7⁻¹¹ (signe de −6 oublié), 7¹⁹ (signes ignorés), 7²¹⁶ (exposants multipliés)")
V.cle(Q["a1"], [sp.Integer(7) ** e == sp.Integer(7) ** 4 * sp.Integer(7) ** -9 / sp.Integer(7) ** -6 for e in exps])
V.ok(POINTS["a1"] == 1, "a1_corrige : exposant 1")
V.vf(Q["a2"], F(4, 1000) * 5 * 10 ** 7 == 2 * 10 ** 5)
V.ok(abs(POINTS["a2"] - 2e5) < 1e-6 and F(4, 1000) * 5 * 10 ** 7 == 20 * 10 ** 4, "a2 : 20 × 10⁴ = 2 × 10⁵")
V.ok(sp.sqrt(98) - sp.sqrt(32) == 3 * sp.sqrt(2) and sp.sqrt(98) == 7 * sp.sqrt(2) and sp.sqrt(32) == 4 * sp.sqrt(2),
     "a3 : √98 − √32 = 7√2 − 4√2 = 3√2")
V.saisies(Q["a3"], 3, 0)
V.ok(7 + 4 == 11 and 98 - 32 == 66, "a3 : distracteurs 11 (somme), 66 (√(98 − 32)), 7 et 4")
V.ok(abs(POINTS["a3"][0] - POINTS["a3"][1]) < 1e-12, "a3_corrige : valeurs approchées cohérentes")
att = [sp.sqrt((-6) ** 2), sp.sqrt(sp.Rational(25, 49)), 6 / sp.sqrt(3), sp.sqrt(6) * sp.sqrt(24)]
V.ok([sp.nsimplify(a) for a in att] == [6, sp.Rational(5, 7), 2 * sp.sqrt(3), 12]
     and Q["a4"]["droite"] == ["$6$", "$\\dfrac{5}{7}$", "$2\\sqrt{3}$", "$12$"]
     and Q["a4"]["gauche"] == [g for g, *_ in FM.A4], "a4 : 6, 5/7, 2√3, 12 (dans l'ordre des expressions)")
V.ok(all(abs(float(v) - float(a)) < 1e-12 for v, a in zip(POINTS["a4"], att)), "a4_corrige : valeurs du tableau")
V.cle(Q["a5"], [2 ** 10 * 5 ** 10 == 10 ** 10, 2 ** 3 + 2 ** 3 == 2 ** 4, sp.sqrt(36 + 64) == 14,
                sp.expand((5 * x) ** 2 - 5 * x ** 2) == 0, sp.simplify(2 / sp.sqrt(2) - sp.sqrt(2)) == 0])
V.ok(POINTS["a5"] == [True, True, False, False, True], "a5_corrige : verdicts du tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : fractions, développer, factoriser")
cible = 3 / x - 1 / (x - 2)
nums = [2 * x - 6, sp.Integer(2), 2 * x - 2, 4 * x - 6]
V.cle(Q["b1"], [meme(n / (x * (x - 2)), cible) for n in nums])
V.ok(sp.expand(3 * (x - 2) - x) == 2 * x - 6 and 3 - 1 == 2, "b1 : 3(x − 2) − x = 2x − 6 ; distracteur 3 − 1 = 2")
V.vf(Q["b2"], F(3, 4) / F(9, 8) == F(2, 3))
V.ok(abs(POINTS["b2"] - 2 / 3) < 1e-12 and F(3 * 8, 4 * 9) == F(24, 36) == F(2, 3), "b2 : 24/36 = 2/3")
dev = sp.expand((3 * x - 2) ** 2 - (x + 4) * (x - 4))
V.ok(dev == 8 * x ** 2 - 12 * x + 20, "b3 : (3x − 2)² − (x + 4)(x − 4) = 8x² − 12x + 20")
V.saisies(Q["b3"], dev)
V.ok(sp.expand((3 * x - 2) ** 2 - (x ** 2 + 16)) == 8 * x ** 2 - 12 * x - 12
     and sp.expand(9 * x ** 2 - 12 * x + 4 - x ** 2 - 16) == 8 * x ** 2 - 12 * x - 12,
     "b3 : le distracteur 8x² − 12x − 12 vient du signe oublié devant la parenthèse")
g = (3 * x - 1) ** 2 - 16
V.ok(meme(g, ((3 * x - 1) - 4) * ((3 * x - 1) + 4)) and meme(g, (3 * x - 5) * (3 * x + 3))
     and meme(g, 3 * (3 * x - 5) * (x + 1)), "b4 : chaque étape est une égalité juste")
V.ok(g.subs(x, 0) == -15 == 3 * (-5) * 1 and len(Q["b4"]["etapes"]) == 5
     and "3(3x - 5)(x + 1)" in Q["b4"]["etapes"][3] and "x = 0" in Q["b4"]["etapes"][4], "b4 : 5 étapes, contrôle en x = 0")
V.ok(POINTS["b4"] == [(g.subs(x, v), (3 * (3 * x - 5) * (x + 1)).subs(x, v)) for v in FM.B4]
     and all(u == w for u, w in POINTS["b4"]), "b4_corrige : valeurs égales en 0, 1, 2, −1")
f = (x + 2) ** 2 - 9
V.ok(meme(f, x ** 2 + 4 * x - 5) and meme(f, (x - 1) * (x + 5)), "b5 : les trois formes de f sont égales")
V.cle(Q["b5"], [f.subs(x, 0) == -5, sp.solveset(f, x, R) == sp.FiniteSet(1, -5),
                f.subs(x, -2) == -9 and meme(f + 9, (x + 2) ** 2),
                sp.solveset(f + 5, x, R) == sp.FiniteSet(0), all(f.subs(x, v) >= -5 for v in GRILLE)])
V.ok(sp.solveset(f + 5, x, R) == sp.FiniteSet(-4, 0), "b5 : f(x) = −5 a deux solutions, −4 et 0")
P = POINTS["b5"]
V.ok(P["sommet"] == (-2, -9) and P["racines"] == [-5, 1] and P["f0"] == -5 and P["egal_m5"] == [-4, 0],
     "b5_corrige : sommet, racines, f(0), points d'ordonnée −5")
V.ok(all(FM.fb5(v) == f.subs(x, v) for v in range(-6, 3)), "b5_corrige : la courbe tracée est celle de f")

# ================================================================ quiz 3
V.titre("Quiz 3 : équations, inéquations et réflexes")
sol = sp.solveset(4 * x ** 2 - 9, x, R)
h = sp.Rational(3, 2)
V.cle(Q["c1"], [sol == sp.FiniteSet(-h, h), sol == sp.FiniteSet(h),
                sol == sp.FiniteSet(-sp.Rational(9, 4), sp.Rational(9, 4)), sol == sp.EmptySet])
V.ok(POINTS["c1"] == [-1.5, 1.5], "c1_corrige : intersections en −1,5 et 1,5")
V.vf(Q["c2"], ens(-4 * x <= 12) == sp.Interval(-oo, -3))
V.ok(ens(-4 * x <= 12) == sp.Interval(-3, oo) and POINTS["c2"] == -3 and -4 * 0 <= 12,
     "c2 : solutions x ≥ −3 (sens changé) ; test x = 0 cohérent")
bs = sp.solve(sp.Eq(36, (7 + b) * 6 / 2), b)
V.ok(bs == [5] and POINTS["c3"] == 5, "c3 : 36 = (7 + b) × 6 / 2 donne b = 5")
V.saisies(Q["c3"], 5, 0)
V.ok(36 / 6 - 7 == -1 and 36 - 7 == 29 and 2 * 36 / 6 == 12, "c3 : distracteurs −1 (÷ 2 oublié), 29, 12 (= B + b)")
sols = [ens((x - 1) * (x + 4) < 0), ens((x - 1) * (x + 4) >= 0), ens((x - 1) / (x + 4) >= 0), ens(-3 * x + 3 < 0)]
V.ok(sols == [sp.Interval.open(-4, 1), sp.Union(sp.Interval(-oo, -4), sp.Interval(1, oo)),
              sp.Union(sp.Interval.open(-oo, -4), sp.Interval(1, oo)), sp.Interval.open(1, oo)],
     "c4 : ]−4 ; 1[, ]−∞ ; −4] ∪ [1 ; +∞[, ]−∞ ; −4[ ∪ [1 ; +∞[, ]1 ; +∞[ (dans l'ordre)")
V.ok(POINTS["c4"] == (-4, 1), "c4_corrige : valeurs −4 et 1 du tableau de signes")
paires = [(u, v) for u in GRILLE for v in GRILLE if u < v and u != 0 and v != 0]
V.cle(Q["c5"], [all(1 / u > 1 / v for u, v in paires), all(abs(v) == v for v in GRILLE),
                all((v - 3) ** 2 >= 0 for v in GRILLE), all(u * u < v * v for u, v in paires if u > 0),
                meme((x + 6) / 2, x / 2 + 3)])
V.ok(not (F(-1) ** -1 > F(2) ** -1) and abs(-2) != -2, "c5 : contre-exemples a = −1, b = 2 et x = −2")
V.ok(POINTS["c5"] == [False, False, True, True, True], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : le bassin et son allée")
allee = sp.expand((x + 6) ** 2 - x ** 2)
V.ok(allee == 12 * x + 36, "aire de l'allée : (x + 6)² − x² = 12x + 36")
V.cle(Q["x1"], [meme(e, allee) for e in (12 * x + 36, sp.Integer(36), x ** 2 + 36, 12 * x + 6)])
V.ok(all(u == w for u, w in POINTS["x1"]) and 4 * 3 == 12 and 4 * 9 == 36, "x1_corrige : 4 bandes 3 × x et 4 coins de 9 m²")
V.vf(Q["x2"], sp.solve(allee - 156, x) == [10])
V.ok(POINTS["x2"] == 10 and 12 * 10 + 36 == 156, "x2 : 12x = 120, x = 10 ; contrôle 156")
V.ok(sp.sqrt(80) == 4 * sp.sqrt(5) and 16 * 5 == 80, "x3 : √80 = √(16 × 5) = 4√5")
V.saisies(Q["x3"], 4, 0)
V.ok(abs(POINTS["x3"][0] - POINTS["x3"][1]) < 1e-12 and 80 // 2 == 40 and 80 // 4 == 20,
     "x3 : distracteurs 16 (sans racine), 40, 20, 2")
vol = F(80) * F(3, 2) * 1000
mant = [(F(12, 10), 5), (F(12, 10), 4), (F(12), 4), (F(12, 10), 6)]
V.ok(vol == 120000 and POINTS["x4"] == 120000, "x4 : 80 × 1,5 = 120 m³ = 120 000 L")
V.cle(Q["x4"], [m * 10 ** e == vol and 1 <= m < 10 for m, e in mant])
V.ok(F(12) * 10 ** 4 == vol, "x4 : 12 × 10⁴ a la bonne valeur mais n'est pas une écriture scientifique")
rap = (12 * x + 36) / x ** 2
V.cle(Q["x5"], [meme(e, rap) for e in (12 / x + 36 / x ** 2, 12 + 36 / x ** 2, 48 / x, 48 / x ** 2)])
V.ok(all(abs(u - w) < 1e-12 for u, w in POINTS["x5"]) and rap.subs(x, 6) == 3, "x5 : avec x = 6, le rapport vaut 3")
budget = sp.Intersection(ens(25 * (12 * x + 36) <= 3000), sp.Interval.open(0, oo))
V.cle(Q["x6"], [budget == I for I in (sp.Interval.Lopen(0, 7), sp.Interval(7, oo), sp.Interval.Lopen(0, 247),
                                      sp.Interval.Lopen(0, 10))])
V.ok(POINTS["x6"] == 7 and F(3000 - 36, 12) == 247 and F(120, 12) == 10, "x6 : x ≤ 7 ; distracteurs 247 (÷ 25 oublié), 10")
V.cle(Q["x7"], [meme((x + 6) ** 2, x ** 2 + 36), meme(12 * x + 36, 12 * (x + 3)),
                sp.solveset(x ** 2 - 80, x, R) == sp.FiniteSet(-4 * sp.sqrt(5), 4 * sp.sqrt(5)),
                ens(12 * x <= 84) == sp.Interval(-oo, 7), meme(sp.sqrt(x ** 2 + 36), x + 6)])
V.ok(sp.sqrt(8 ** 2 + 36) == 10 and 8 + 6 == 14, "x7 : contre-exemple x = 8 : 10 ≠ 14")
V.ok(POINTS["x7"] == [False, True, True, True, False], "x7_corrige : verdicts du tableau")
s8 = sp.solveset((x + 6) ** 2 - 196, x, R)
V.ok(s8 == sp.FiniteSet(-20, 8) and POINTS["x8"] == [8, -20], "x8 : (x + 6)² = 196 donne x = 8 ou x = −20")
V.cle(Q["x8"], [[v for v in s8 if v > 0] == [8], False, False, False])
V.ok(sp.sqrt(196) == 14 and 196 - 36 == 160, "x8 : distracteurs 14 (= x + 6) et √160 (carré mal développé)")

V.fin()
