# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Équations » (3e, notion 237).

Toutes les équations résolues avec sympy (premier degré, produit nul, x² = a, mises en équation, lectures
graphiques) ; chaque choix de QCM et de « cocher » converti en équation et testé ; chaque résolution en colonne
des figures relue étape par étape (même ensemble de solutions d'une ligne à l'autre) ; réponses refusées
expliquées ; courbes des figures relues ; figures d'énoncé (x6, c5) sans vert ; données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV",)  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_232.txt", "exercices.txt", "fiche_152.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
x, t, c, n = sp.symbols("x t c n")
R = sp.S.Reals
TR = standard_transformations + (implicit_multiplication_application, convert_xor)


def ex(s):
    """Expression LaTeX simple → sympy."""
    s = s.replace("$", "").replace(r"\dfrac", r"\frac").replace(r"\times", "*").replace(r"\left", "").replace(r"\right", "")
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
    return parse_expr(s, local_dict={"x": x, "t": t, "c": c, "n": n, "sqrt": sp.sqrt}, transformations=TR)


def sol(eq, var=x):
    g, d = eq.split("=")
    return sp.solveset(sp.expand(ex(g) - ex(d)), var, domain=R)


def pile_ok(etapes, var=x):
    ens = [sol(e, var) for e in etapes]
    return all(e == ens[0] for e in ens), ens[0]


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_232.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == {"x6", "c5"}, "figures d'énoncé seulement pour les deux courbes à lire (x6, c5)")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")

V.titre("Données")
for mot in ("terrain", "chasuble", "5t(3 - t)", "196", "130", "429", "3x + 7 = 5x - 9", "7 - 2x = 15", "4(x - 3) = x + 9",
            "x - 9 = -3", "-4x = 10", "3x + 4 = x", "frac{x}{6}", "7x - 4 = 3x + 8", "(3x - 12)(x + 5)", "x^2 = -25",
            "4x^2 = 100", "9x^2 - 16", "x^2 = 30", "x^2 = 9x", "(x - 1)(x + 6)", "x(x - 7)", "corde", "consécutifs", "zoo",
            "2(x + 4) + 3x", "-x + 7", "(x - 1)(x - 5)", "$75$", "$43$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le nouveau terrain du club")
ctx = EXO["contexte"]
V.ok("$15$ m" in ctx and "$130$ m" in ctx and "$196$ m²" in ctx and "h(t) = 5t(3 - t)" in ctx, "contexte : 15 m, 130 m, 196 m², h(t) = 5t(3 − t)")
h = 5 * t * (3 - t)
V.ok(sp.diff(h, t).subs(t, 0) == 15 and sp.diff(h, t, 2) == -10 and h.subs(t, sp.Rational(3, 2)) == sp.Rational(45, 4),
     "ballon physiquement juste : h'' = −10 m/s² (g ≈ 10), vitesse initiale 15 m/s, sommet 11,25 m à 1,5 s")
L = sol("2(x + x + 15) = 130")
V.ok(L == sp.FiniteSet(25), "terrain : 2(x + x + 15) = 130 donne x = 25 (25 m sur 40 m)")
V.vf(Q["x1"], 2 * (30 + 45) == 130)
V.ok(DN["x1"]["perimetre"] == 2 * (30 + 45) == 150 and DN["x1"]["dessin"][0] / DN["x1"]["dessin"][1] == 45 / 30, "x1 : figure 30 × 45 à l'échelle, périmètre 150")
V.cle(Q["x2"], [sol(e) == L for e in Q["x2"]["choix"]])
V.ok(DN["x2"]["dessin"][0] / DN["x2"]["dessin"][1] == 40 / 25, "x2 : rectangle dessiné aux proportions 40 × 25")
V.saisies(Q["x3"], 25)
V.ok([sp.nsimplify(r.replace(",", ".")) for r in Q["x3"]["refusees"]] == [25 + 15, list(sol("x + x + 15 = 130"))[0], list(sol("4x + 15 = 130"))[0]],
     "x3 : refusées 40 (la longueur), 57,5 (demi-périmètre pris pour le périmètre), 28,75 (15 non doublé)")
ok3, e3 = pile_ok(DN["x3"]["etapes"])
V.ok(ok3 and e3 == sp.FiniteSet(25), "x3 : figure, chaque ligne de la résolution a la solution 25")
V.cle(Q["x4"], [sp.solveset(c ** 2 - 196, c, R) == s for s in (sp.FiniteSet(14, -14), sp.FiniteSet(14), sp.FiniteSet(98, -98), sp.EmptySet)])
V.ok(DN["x4"]["cote"] ** 2 == DN["x4"]["aire"] == 196, "x4 : figure, 14² = 196")
V.ok(sp.solveset(h, t, R) == sp.FiniteSet(0, 3) and "$t = 0$" in Q["x5"]["etapes"][4] and "3$ s" in Q["x5"]["etapes"][4],
     "x5 : 5t(3 − t) = 0 donne 0 et 3 ; dernière étape = choisir 3 s")
V.ok(sp.solveset(ex(DN["x5"]["produit"]), t, R) == sp.FiniteSet(*DN["x5"]["solutions"]), "x5 : figure du produit nul")
plus10 = sp.solveset(h - 10 > 0, t, R)
V.cle(Q["x6"], [h.subs(t, 1) == 10 and h.subs(t, 2) == 10, sp.solve(sp.diff(h, t), t) == [3],
                plus10 == sp.Interval.open(1, 2) and plus10.measure == 1, len(sp.solveset(h - 12, t, R)) == 2,
                5 * 2 * (3 - 2) == 10])
V.ok("{5*x*(3-x)}" in FIG["x6_enonce"] and "otGreenDark" not in FIG["x6_enonce"] and "seuil" not in FIG["x6_enonce"],
     "x6 : figure d'énoncé = la courbe seule (ni droite h = 10, ni points)")
V.ok("(axis cs:1,10)" in FIG["x6_corrige"] and "(axis cs:2,10)" in FIG["x6_corrige"], "x6 : figure du corrigé, points (1 ; 10) et (2 ; 10)")
V.saisies(Q["x7"], 11)
V.ok(sol("18x + 7 \\times 3x = 429") == sp.FiniteSet(11) and [sp.nsimplify(r.replace(",", ".")) for r in Q["x7"]["refusees"]]
     == [33, 39, sp.Rational(429, 25)], "x7 : 39x = 429 ; refusées 33 (chasubles), 39 (prix d'un lot), 17,16 (429 ÷ 25, chasubles non triplées)")
d7 = DN["x7"]
V.ok(d7["ballon"] + 3 * d7["chasuble"] == d7["lot"] and d7["lot"] * d7["x"] == d7["total"], "x7 : figure du lot à 39 €")
V.cle(Q["x8"], [25 + 15 == 40 and 25 * 40 == 1000, False, sp.solveset(h, t, R) == sp.FiniteSet(0, 3), len(sp.solveset(h, t, R)) == 1, 3 * 11 == 33])
d8 = DN["x8"]
V.ok(d8["largeur"] * d8["longueur"] == d8["aire"] and d8["cote"] ** 2 == 196 and d8["chasubles"] == 3 * 11, "x8 : tableau récapitulatif")

# ====================================================================== quiz 1
V.titre("Quiz 1 : solutions et équations du premier degré")
V.cle(Q["a1"], [sol("3x + 7 = 5x - 9") == sp.FiniteSet(ex(ch)) for ch in Q["a1"]["choix"]])
V.ok(3 * 8 + 7 == 5 * 8 - 9 == 31 and DN["a1"]["membres"] == (31, 31), "a1 : figure, les deux membres valent 31")
V.vf(Q["a2"], sol("7 - 2x = 15") == sp.FiniteSet(-4))
ok2, _ = pile_ok(DN["a2"]["etapes"])
V.ok(ok2, "a2 : figure, résolution en colonne relue")
V.saisies(Q["a3"], 7)
V.ok([int(r) for r in Q["a3"]["refusees"]] == [list(sol("4x - 3 = x + 9"))[0], list(sol("3x = 9 - 12"))[0], 21],
     "a3 : refusées 4 (4 × 3 oublié), −1 (erreur de signe), 21 (division oubliée)")
ok3, _ = pile_ok(DN["a3"]["etapes"])
V.ok(ok3, "a3 : figure, résolution en colonne relue")
V.ok(all(sol(g) == sp.FiniteSet(ex(d)) for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"])), "a4 : chaque équation a la solution associée")
V.ok(len({sp.nsimplify(ex(d)) for d in Q["a4"]["droite"]}) == 4, "a4 : quatre solutions différentes, appariement unique")
V.ok(all(sol(g.replace("*", " ")) == sp.FiniteSet(sp.sympify(d)) for g, d in DN["a4"]["paires"]), "a4 : figure, tableau des solutions")
V.cle(Q["a5"], [3 in sol("7x - 4 = 3x + 8"), 0 in sol("7x - 4 = 3x + 8"), sp.expand(ex("7x - 4 - 3x") - ex("4x - 4")) == 0,
                sol("10x = 4") == sol("7x - 4 = 3x + 8"), len(sol("7x - 4 = 3x + 8")) == 1])
ok5, _ = pile_ok(DN["a5"]["etapes"])
V.ok(ok5, "a5 : figure, résolution en colonne relue")

# ====================================================================== quiz 2
V.titre("Quiz 2 : produit nul et équations x² = a")
S1 = sol("(3x - 12)(x + 5) = 0")
V.cle(Q["b1"], [S1 == sp.FiniteSet(4, -5), S1 == sp.FiniteSet(-4, 5), S1 == sp.FiniteSet(12, -5), S1 == sp.FiniteSet(4)])
V.ok(sp.solveset(ex(DN["b1"]["produit"]), x, R) == sp.FiniteSet(*DN["b1"]["solutions"]), "b1 : figure du produit nul")
V.vf(Q["b2"], sol("x^2 = -25") == sp.FiniteSet(5, -5))
V.ok(sol("x^2 = -25") == sp.EmptySet and sol("x^2 = 25") == sp.FiniteSet(5, -5), "b2 : figure, y = −25 sous la courbe, y = 25 coupe en ±5")
V.saisies(Q["b3"], 5)
V.ok(sol("4x^2 = 100") == sp.FiniteSet(5, -5) and [int(r) for r in Q["b3"]["refusees"]] == [25, 10, 50],
     "b3 : refusées 25 (x² pris pour x), 10 (√100 sans diviser), 50 (100 ÷ 2)")
V.ok(all(sol(e) == sp.FiniteSet(5, -5) for e in DN["b3"]["etapes"]), "b3 : figure, résolution en colonne relue")
V.ok(sp.expand((3 * x - 4) * (3 * x + 4)) == 9 * x ** 2 - 16 and sol("9x^2 - 16 = 0") == sp.FiniteSet(sp.Rational(4, 3), -sp.Rational(4, 3))
     and "Contrôle" in Q["b4"]["etapes"][4], "b4 : 9x² − 16 = (3x − 4)(3x + 4), solutions ±4/3, contrôle en dernier")
V.ok(sp.expand(ex(DN["b4"]["produit"]) - ex(DN["b4"]["developpe"])) == 0, "b4 : figure")
V.cle(Q["b5"], [sol("x^2 = 30") == sp.FiniteSet(sp.sqrt(30), -sp.sqrt(30)), len(sol("x^2 = 0")) == 2,
                sol("x^2 = 9x") == sol("x = 9"), sol("(x - 1)(x + 6) = 0") == sol("x^2 + 5x - 6 = 0"),
                sol("x(x - 7) = 8") == sp.FiniteSet(8, 15)])
V.ok(sol("x(x - 7) = 8") == sp.FiniteSet(8, -1) and 15 * (15 - 7) == 120 and sol("x^2 = 9x") == sp.FiniteSet(0, 9),
     "b5 : x(x − 7) = 8 a pour solutions 8 et −1 (15 donne 120) ; x² = 9x a pour solutions 0 et 9")

# ====================================================================== quiz 3
V.titre("Quiz 3 : mise en équation et lecture graphique")
V.cle(Q["c1"], [sol(e) == sp.FiniteSet(14) for e in Q["c1"]["choix"]])
V.ok(14 + 36 == 50 and 36 == 2 * 14 + 8 and DN["c1"]["morceaux"] == (14, 36), "c1 : morceaux 14 m et 36 m (le double plus 8)")
V.vf(Q["c2"], sp.solveset(n + (n + 1) + (n + 2) - 75, n, R) == sp.FiniteSet(24))
V.ok(sum(DN["c2"]["entiers"]) == 75 and DN["c2"]["entiers"] == (24, 25, 26), "c2 : figure, 24 + 25 + 26 = 75")
V.saisies(Q["c3"], 7)
V.ok([sp.nsimplify(r.replace(",", ".")) for r in Q["c3"]["refusees"]] == [11, sp.Rational(43, 5), list(sol("2x + 4 + 3x = 43"))[0]],
     "c3 : refusées 11 (l'entrée adulte), 8,6 (43 ÷ 5), 7,8 (2x + 4 au lieu de 2(x + 4))")
V.ok(sol(DN["c3"]["equation"].replace("*", "")) == sp.FiniteSet(7) and 2 * 11 + 3 * 7 == 43, "c3 : figure, 2 × 11 + 3 × 7 = 43")
V.ok(sol("2x + 1 = -x + 7") == sp.FiniteSet(2) and 2 * 2 + 1 == 5 == -2 + 7 and "Contrôle" not in Q["c4"]["etapes"][0],
     "c4 : intersection (2 ; 5), solution 2")
V.ok("{2*x+1}" in FIG["c4_corrige"] and "{-x+7}" in FIG["c4_corrige"] and r"\fill[otGreenDark] (axis cs:2,5)" in FIG["c4_corrige"],
     "c4 : figure, les deux droites et le point commun (2 ; 5)")
fx, gx = (x - 1) * (x - 5), 2 * x - 7
V.cle(Q["c5"], [sp.solveset(fx, x, R) == sp.FiniteSet(1, 5), sp.solveset(fx - gx, x, R) == sp.FiniteSet(-3, 5),
                sp.solveset(fx - gx, x, R) == sp.FiniteSet(2, 6), len(sp.solveset(fx + 4, x, R)) == 2, sp.solveset(fx + 5, x, R) == sp.EmptySet])
V.ok(gx.subs(x, 2) == -3 == fx.subs(x, 2) and gx.subs(x, 6) == 5 == fx.subs(x, 6) and sp.solveset(fx + 4, x, R) == sp.FiniteSet(3),
     "c5 : points communs (2 ; −3) et (6 ; 5), sommet (3 ; −4)")
V.ok("{(x-1)*(x-5)}" in FIG["c5_enonce"] and "{2*x-7}" in FIG["c5_enonce"] and "-4)" not in FIG["c5_enonce"],
     "c5 : figure d'énoncé = la parabole et la droite seules")
V.ok(all(MF.XLAB["c5_enonce"][i][0] == i + 1 for i in range(7)), "c5 : graduations 1 à 7 placées du côté libre des courbes")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
