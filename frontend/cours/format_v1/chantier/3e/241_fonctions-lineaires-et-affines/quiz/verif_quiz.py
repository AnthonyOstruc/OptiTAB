# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fonctions linéaires et affines » (3e, notion 241).

Tous les calculs refaits en valeurs exactes (sympy, fractions) : coefficients des fonctions linéaires, coefficients
multiplicateurs des pourcentages, images et antécédents, coefficient directeur et ordonnée à l'origine (formule des
accroissements), points des droites dessinées, équations « tarif 1 = tarif 2 » et comparaisons de part et d'autre ;
chaque choix recalculé ; réponses refusées expliquées ; figures d'énoncé sans vert ni réponse ; données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!22", "flV", "pas")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_236.txt", "exercices.txt", "fiche_156.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return sp.Rational(str(v).replace(",", "."))


def sol(eq):
    """Solutions de eq = 0 (équation du premier degré)."""
    return sp.solve(sp.Eq(eq, 0), x)


def affine_par(x1, y1, x2, y2):
    a = sp.Rational(y2 - y1) / (x2 - x1) if all(isinstance(v, int) for v in (x1, y1, x2, y2)) else (R(y2) - R(y1)) / (R(x2) - R(x1))
    return a, R(y1) - a * R(x1)


def sur_droite(code, expr, pts):
    """Chaque point \\pnt / \\pntv du code (abscisse, ordonnée) est sur la droite y = expr."""
    return all(sp.simplify(expr.subs(x, R(px)) - R(py)) == 0 for px, py in pts)


def points(code):
    return re.findall(r"\\pntv?(?:\[[^\]]*\])?\{([-\d.]+)\}\{([-\d.]+)\}", code)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:3], P[3:5]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_236.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
ENONCES = {"b3", "b5", "x3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : droite b3, trois droites b5, Éclair et Volt x3")
for i in sorted(ENONCES):
    code = FIG[Q[i]["figure"]]
    V.ok(not any(m in code for m in ("otGreen", "lirev", "lirex", "pas]", "noteV", "noteO", r"\pnt")),
         f"{i} : figure d'énoncé sans vert, sans lecture tracée ni point marqué")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")
V.ok(not any(re.search(r"(proposition|réponse|choix) (n°|[A-D]\b|\d)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa position")

V.titre("Données")
for mot in ("0{,}6x", "2{,}4x", "f(5) = 12", "$52$", "35\\,\\%", "8\\,\\%", "80\\,\\%", "1{,}08", "0{,}92", "-4x", "f(-3)", "5 - 0{,}5x",
            "3x + 4", "2x - 5", "2x - 1", "2x + 2", "-1{,}5x", "(2\\ ;\\ 7)", "(6\\ ;\\ 19)", "3x + 1", "21 + 2n", "piscine", "manteau",
            "taxi", "1{,}8x", "12{,}2", "9n", "60 + 4n", "$108$", "Liberté", "kWh", "voiture", "Éclair", "Volt", "Zen", "0{,}45",
            "0{,}4x", "0{,}36", "14{,}40", "1{,}25"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("hausse de $20\\,\\%$" in SOURCES and "baisse de $20\\,\\%$" not in SOURCES and "Éclair baisse son prix par kWh de $20\\,\\%$" in Q["x6"]["enonce"],
     "le cours traite une hausse de 20 % ; l'épreuve, une baisse de 20 % d'un autre prix")
V.ok("2x + 5" in SOURCES and "g(4) = 13" in SOURCES, "l'exemple du cours (2x + 5, g(2) et g(4)) n'est pas repris : ici h(x) = 3x + 4, h(1) et h(3)")

V.titre("Quiz 1 : fonctions linéaires et pourcentages")
fa1 = [R("0.6") * x, R("0.6") * x + 1, 6 * x ** 2, 6 / x]
V.cle(Q["a1"], [g.is_polynomial(x) and sp.degree(g, x) == 1 and g.subs(x, 0) == 0 for g in fa1])  # linéaire : ax, rien d'autre
V.ok([Q["a1"]["choix"][i] for i in range(4)] == [r"$f(x) = 0{,}6x$", r"$g(x) = 0{,}6x + 1$", r"$h(x) = 6x^2$", r"$k(x) = \dfrac{6}{x}$"],
     "a1 : expressions des choix relues")
a = sp.solve(sp.Eq(5 * sp.Symbol("a"), 12))[0]  # f(5) = 5a = 12
V.vf(Q["a2"], a == R("2.4"))
V.ok(sp.Rational(5, 12) != R("2.4"), "a2 : l'erreur 5/12 ≠ 2,4")
k3 = 1 - sp.Rational(35, 100)
V.saisies(Q["a3"], 52 / k3)
V.ok(52 / k3 == 80 and 80 * k3 == 52 and [R(r) for r in Q["a3"]["refusees"]] == [52 * (1 + sp.Rational(35, 100)), 52 * k3, 52 + 35],
     "a3 : 52 ÷ 0,65 = 80 ; refusées 70,2 (+ 35 % de 52), 33,8 (− 35 % de 52), 87 (52 + 35)")
attendus = [1 + sp.Rational(8, 100), 1 - sp.Rational(8, 100), 1 + sp.Rational(80, 100), 1 - sp.Rational(80, 100)]
lus = [R(re.search(r"\$([\d{},]+)\$", d).group(1).replace("{,}", ".")) for d in Q["a4"]["droite"]]
V.ok(lus == attendus and [g.split("$")[1] for g in Q["a4"]["gauche"]] == ["8\\,\\%", "8\\,\\%", "80\\,\\%", "80\\,\\%"]
     and [g.split()[0] for g in Q["a4"]["gauche"]] == ["Augmenter", "Diminuer", "Augmenter", "Diminuer"],
     "a4 : chaque évolution face à son coefficient (1,08 ; 0,92 ; 1,8 ; 0,2)")
V.ok(len(set(lus)) == 4, "a4 : quatre coefficients différents, appariement unique")
a5 = sp.Rational(12, -3)
f5 = a5 * x
V.cle(Q["a5"], [a5 == -4, sol(f5 - 28) == [7], f5.subs(x, 2) == -8, f5.subs(x, 3) == 12, f5.subs(x, 5) == f5.subs(x, 2) + f5.subs(x, 3)])
V.ok(sol(f5 - 28) == [-7] and DN["a5"]["ys"] == [f5.subs(x, v) for v in DN["a5"]["xs"]], "a5 : antécédent de 28 = −7 ; tableau de la figure = −4x")

V.titre("Quiz 2 : fonctions affines et droites")
g1 = 5 - R("0.5") * x
coef, ordo = sp.Poly(g1, x).all_coeffs()
V.cle(Q["b1"], [c == r"$a = -0{,}5$ et $b = 5$" and coef == R("-0.5") and ordo == 5 for c in Q["b1"]["choix"]])
V.ok(sur_droite(FIG["b1_corrige"], g1, points(FIG["b1_corrige"])) and "5-0.5*x" in FIG["b1_corrige"], "b1 : figure, points (0 ; 5), (2 ; 4), (4 ; 3) sur la droite")
h = 3 * x + 4
V.vf(Q["b2"], h.subs(x, 3) == 3 * h.subs(x, 1))
V.ok(h.subs(x, 1) == 7 and h.subs(x, 3) == 13, "b2 : h(1) = 7 et h(3) = 13, et non 21")
f3 = R("0.5") * x - 2
V.saisies(Q["b3"], R("0.5"))
V.ok([R(r) for r in Q["b3"]["refusees"]] == [2, -2, R("-0.5")] and f3.subs(x, 0) == -2 and f3.subs(x, 2) == -1,
     "b3 : refusées 2 (déplacements inversés), −2 (b), −0,5 (signe) ; points (0 ; −2) et (2 ; −1)")
V.ok("0.5*x-2" in FIG["b3_enonce"] and sur_droite(FIG["b3_corrige"], f3, points(FIG["b3_corrige"])), "b3 : figure, la droite et les points lus")
f4 = 2 * x - 5
e4 = Q["b4"]["etapes"]
V.ok(f4.subs(x, 0) == -5 and f4.subs(x, 3) == 1 and f4.subs(x, 1) == -3 and r"(0\ ;\ -5)" in e4[0] and "= 1" in e4[1]
     and r"(3\ ;\ 1)" in e4[2] and "Tracer" in e4[3] and r"(1\ ;\ -3)" in e4[4], "b4 : (0 ; −5) → f(3) = 1 → (3 ; 1) → tracé → contrôle (1 ; −3)")
V.ok(sur_droite(FIG["b4_corrige"], f4, points(FIG["b4_corrige"])), "b4 : figure, les trois points sont sur la droite")
d1, d2, d3 = 2 * x - 1, 2 * x + 2, R("-1.5") * x
V.ok(all(t in FIG["b5_enonce"] for t in ("{2*x-1}", "{2*x+2}", "{-1.5*x}")), "b5 : figure, les trois droites 2x − 1, 2x + 2 et −1,5x")
V.cle(Q["b5"], [sp.diff(d1, x) == sp.diff(d2, x), d3.subs(x, 0) == 0, d1.subs(x, 0) == 1, sp.diff(d3, x) > 0, d2.subs(x, 1) == 4])
V.ok(sp.diff(d1, x) == 2 and d1.subs(x, 0) == -1 and d2.subs(x, 0) == 2, "b5 : a = 2 pour les deux droites parallèles ; b = −1 et b = 2")
V.ok(all(any(sp.simplify(d.subs(x, R(px)) - R(py)) == 0 for d in (d1, d2, d3)) for px, py in points(FIG["b5_corrige"])),
     "b5 : figure, chaque point marqué est sur une des trois droites")

V.titre("Quiz 3 : déterminer une fonction affine, comparer des tarifs")
a1_, b1_ = affine_par(2, 7, 6, 19)
fc1 = a1_ * x + b1_
choix_c1 = [3 * x + 1, 3 * x + 7, -3 * x + 13, x / 3 + sp.Rational(19, 3)]
V.cle(Q["c1"], [sp.expand(c - fc1) == 0 for c in choix_c1])
V.ok((19 - 7) / sp.Integer(2 - 6) == -3 and 7 + 3 * 2 == 13 and sp.Rational(4, 12) * 2 + sp.Rational(19, 3) == 7,
     "c1 : distracteurs −3x + 13 (ordres de soustraction différents), x/3 + 19/3 (rapport inversé), 3x + 7 (b = ordonnée de A)")
V.ok(sur_droite(FIG["c1_corrige"], fc1, points(FIG["c1_corrige"])), "c1 : figure, A, B et (0 ; 1) sur la droite")
n = x
A, B = 21 + 2 * n, 5 * n
V.vf(Q["c2"], A.subs(n, 10) < B.subs(n, 10))
V.ok(A.subs(n, 10) == 41 and B.subs(n, 10) == 50, "c2 : 41 € contre 50 €")
V.saisies(Q["c3"], sol(A - B)[0])
V.ok(sol(A - B) == [7] and A.subs(n, 7) == 35 and [R(r) for r in Q["c3"]["refusees"]] == [sp.Rational(21, 2 + 5), sp.Rational(21, 5), sp.Rational(21, 2)],
     "c3 : n = 7 (35 €) ; refusées 3 (21 ÷ 7), 4,2 (21 ÷ 5), 10,5 (21 ÷ 2)")
V.ok(sur_droite(FIG["c3_corrige"], A, points(FIG["c3_corrige"])) and sur_droite(FIG["c3_corrige"], B, points(FIG["c3_corrige"])),
     "c3 : figure, le point marqué est sur les deux droites")
a4_, b4_ = affine_par("4", "12.2", "10", "23")
e4c = Q["c4"]["etapes"]
V.ok(a4_ == R("1.8") and b4_ == 5 and (a4_ * x + b4_).subs(x, 10) == 23 and "1{,}8" in e4c[0] and "12{,}2" in e4c[1]
     and "b = 5" in e4c[2] and "1{,}8x + 5" in e4c[3] and "Contrôle" in e4c[4], "c4 : a = 1,8 → équation en b → b = 5 → f(x) = 1,8x + 5 → contrôle")
L, C = 9 * n, 60 + 4 * n
V.cle(Q["c5"], [L.subs(n, 10) < C.subs(n, 10), sol(L - C) == [12] and L.subs(n, 12) == 108, all(C.subs(n, k) < L.subs(n, k) for k in range(0, 30)),
                C.subs(n, 15) == 120, L.subs(n, 0) != 0])
V.ok(sur_droite(FIG["c5_corrige"], L, points(FIG["c5_corrige"])) and sur_droite(FIG["c5_corrige"], C, points(FIG["c5_corrige"])),
     "c5 : figure, le point marqué (12 ; 108) est sur les deux droites")

V.titre("Épreuve : la recharge de la voiture électrique")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$0{,}45$ € par kWh", "abonnement de $6$ €", "$0{,}30$ € par kWh", "$20$ kWh lui a coûté $11$ €", "$50$ kWh, $23$ €")),
     "contexte : Éclair, Volt et les deux factures de Zen")
E, Vv = R("0.45") * x, R("0.3") * x + 6
az, bz = affine_par(20, 11, 50, 23)
Z = az * x + bz
V.ok(az == R("0.4") and bz == 3, "Zen : Z(x) = 0,4x + 3")
V.ok(DN["tarifs"] == {"E": (0.45, 0), "V": (0.3, 6), "Z": (0.4, 3), "E2": (0.36, 0)}, "figures : coefficients des quatre tarifs")
choix_x1 = [R("0.45") * x, x + R("0.45"), 45 * x, x / R("0.45")]
V.cle(Q["x1"], [sp.expand(c - E) == 0 for c in choix_x1])
V.vf(Q["x2"], Vv.subs(x, 0) == 0)
V.ok(Vv.subs(x, 0) == 6 and Vv.subs(x, 10) == 9 and Vv.subs(x, 20) == 12, "x2 : V(0) = 6, V(10) = 9, V(20) = 12 ≠ 2 × 9")
V.ok("{0.45*x}" in FIG["x3_enonce"] and "{0.3*x+6}" in FIG["x3_enonce"], "x3 : figure, (d₁) = Éclair, (d₂) = Volt")
V.cle(Q["x3"], [Vv.subs(x, 0) == 6, False, False, Vv.subs(x, 10) == R("4.5")])
V.ok(E.subs(x, 10) == R("4.5") and Vv.subs(x, 10) == 9 and sp.diff(E, x) > sp.diff(Vv, x),
     "x3 : (10 ; 4,5) est sur la droite d'Éclair ; Éclair monte plus vite, mais n'est pas Volt")
xe = sol(E - Vv)
V.saisies(Q["x4"], xe[0])
V.ok(xe == [40] and E.subs(x, 40) == 18 and [R(r) for r in Q["x4"]["refusees"]] == [18, 6 / R("0.3"), 6 / (R("0.45") + R("0.3"))],
     "x4 : 40 kWh (18 €) ; refusées 18 (le prix), 20 (6 ÷ 0,3), 8 (6 ÷ 0,75)")
e5 = Q["x5"]["etapes"]
V.ok(sp.Rational(23 - 11, 50 - 20) == R("0.4") and R("0.4") * 20 == 8 and Z.subs(x, 50) == 23 and R(11) / 20 == R("0.55")
     and "Z(20) = 11" in e5[0] and r"\dfrac{12}{30}" in e5[1] and "8 + b = 11" in e5[2] and "0{,}4x + 3" in e5[3] and "Z(50)" in e5[4],
     "x5 : données → a = 12/30 = 0,4 → 8 + b = 11 → Z(x) = 0,4x + 3 → contrôle ; erreur 11 ÷ 20 = 0,55")
V.ok(sur_droite(FIG["x5_corrige"], Z, points(FIG["x5_corrige"])), "x5 : figure, les factures et (0 ; 3) sur la droite de Zen")
k = 1 - sp.Rational(20, 100)
p2 = R("0.45") * k
V.cle(Q["x6"], [p2 == R("0.36"), True, p2 * (1 + sp.Rational(20, 100)) == R("0.45"), p2 * 40 == R("14.4"), R("0.45") - R("0.2") == p2])
V.ok(p2 * sp.Rational(5, 4) == R("0.45") and p2 * R("1.2") == R("0.432") and R("0.45") - p2 == R("0.09"),
     "x6 : retour × 1,25 ; × 1,2 donne 0,432 ; la baisse vaut 0,09 € par kWh")
E2 = p2 * x
x7 = sol(E2 - Vv)
V.saisies(Q["x7"], x7[0])
V.ok(x7 == [100] and E2.subs(x, 100) == 36 == Vv.subs(x, 100) and [R(r) for r in Q["x7"]["refusees"]] == [xe[0], 6 / R("0.3"), E2.subs(x, 100)],
     "x7 : 100 kWh (36 €) ; refusées 40 (ancienne réponse), 20 (6 ÷ 0,3), 36 (le prix)")
xz = sol(Z - Vv)
V.cle(Q["x8"], [xz == [30] and Z.subs(x, 30) == 15, Z.subs(x, 20) < Vv.subs(x, 20), sp.diff(Z, x) == sp.diff(Vv, x), Z.subs(x, 0) == 0,
                Vv.subs(x, 60) < Z.subs(x, 60)])
V.ok(sur_droite(FIG["x8_corrige"], Z, points(FIG["x8_corrige"])) and sur_droite(FIG["x8_corrige"], Vv, points(FIG["x8_corrige"])),
     "x8 : figure, le point (30 ; 15) est sur les deux droites")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
