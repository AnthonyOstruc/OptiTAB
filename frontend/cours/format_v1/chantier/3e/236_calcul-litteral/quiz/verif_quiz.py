# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calcul littéral » (3e, notion 236).

Tous les calculs refaits avec sympy (valeurs d'expressions, réductions, développements, factorisations, identités
remarquables, programmes de calcul, démonstrations sur les entiers) ; égalités des choix testées comme identités
polynomiales ; réponses refusées expliquées ; données des figures relues ; aucune figure d'énoncé ; données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!16")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_231.txt", "exercices.txt", "fiche_151.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
x, n, a, b, c = sp.symbols("x n a b c")
E = sp.expand


def egal(a, b):
    """Identité polynomiale."""
    return sp.expand(a - b) == 0


def A(t):
    return (t + 9) ** 2 - t ** 2


def B(t):
    return 18 * t + 81


def C(t):
    return (t + 5) * (t + 13)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:5]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_231.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(not any(q.get("figure") for q in V.QUESTIONS), "aucun schéma d'énoncé : il donnerait la réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")

V.titre("Données")
for mot in ("club", "(x + 9)^2", "18x + 81", "9(2x + 9)", "(x + 5)(x + 13)", "x^2 + 18x", "$91$", r"1\,719", "$-9$",
            "4x^2 + 3x", "-(3x - 8)", "5x^2 - 2x", "2x^2 + 6x + 5", "4(2x - 7)", "-5(x - 4)", "x(x - 5)", "(x + 3)(x - 6)",
            "(4x - 1)(x + 3)", "11x - 3", "15x^2", "5x(3x", "(x - 10)^2", "(x + 4)(2x - 1)", "(x + 4)(x + 5)", "49x^2",
            "(7x - 6)", "(4x - 3)^2", "(x + 11)^2", "(x + 12)(x - 12)", "2\\,601", "Ajouter $6$", "Diviser par",
            "(n + 1)^2 - n^2", "(n + 4)^2", "16n", "n(n + 2)", "3(a + b + c)"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : les programmes du club de maths")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("ajouter $9$", "au carré", "soustraire le carré du nombre de départ", "multiplier par $18$", "ajouter $81$",
                            "augmenté de $5$", "augmenté de $13$")), "contexte : programmes A, B et C")
V.cle(Q["x1"], [A(sp.Integer(-5)) == v for v in (-9, 41, 81, 16)])
V.ok(A(sp.Integer(-5)) == -9 and 4 ** 2 + 25 == 41 and (25 + 81) - 25 == 81 and (-5 + 9) ** 2 == 16,
     "x1 : 16 − 25 = −9 ; pièges 16 + 25 = 41, (25 + 81) − 25 = 81, 16 (sans soustraction)")
V.ok(DN["x1"] == {"x": -5, "valeurs": (4, 16, 25, -9)}, "x1 : figure du calcul en colonne")
V.vf(Q["x2"], egal(9 * (2 * x + 9), 18 * x + 9))
V.ok(egal(9 * (2 * x + 9), B(x)) and DN["x2"]["produits"] == ("18x", 81), "x2 : 9(2x + 9) = 18x + 81 (figure)")
V.ok(egal(A(x), B(x)) and sp.Poly(E(A(x)), x).all_coeffs() == [18, 81], "x3 : (x + 9)² − x² = 18x + 81")
V.saisies(Q["x3"], 18)
V.ok([int(r) for r in Q["x3"]["refusees"]] == [9, 0, 81] and egal((x ** 2 + 81) - x ** 2, 81), "x3 : refusées 9 (double produit non doublé), 0 (oublié), 81")
V.ok(A(1) == 99 == B(1), "x3 : contrôle avec x = 1 : 99")
V.ok(DN["x3"] == {"b": 9, "cases": ("9x", "81", "9x")}, "x3 : figure du carré privé de x²")
V.cle(Q["x4"], [egal(C(x), e) for e in (x ** 2 + 18 * x + 65, x ** 2 + 65, x ** 2 + 18 * x + 18, x ** 2 + 13 * x + 65)])
V.ok(C(1) == 84 == 1 + 18 + 65 and DN["x4"]["facteurs"] == (5, 13), "x4 : contrôle 6 × 14 = 84 ; figure du rectangle (x + 13) × (x + 5)")
e5 = Q["x5"]["etapes"]
V.ok("note $x$" in e5[0] and "(x + 9)^2 - x^2$" in e5[1] and "x^2 + 18x + 81 - x^2" in e5[2] and "$18x + 81$" in e5[3] and "B donne" in e5[4]
     and egal(x ** 2 + 18 * x + 81 - x ** 2, B(x)), "x5 : nommer → traduire → développer → réduire → comparer")
V.cle(Q["x6"], [egal(B(x), 9 * (2 * x + 9)), egal(B(x), 9 * (2 * x + 81)), egal(A(x), (x + 9 - x) * (x + 9 + x)) and egal(A(x), 9 * (2 * x + 9)),
                egal(B(x), 18 * (x + 81)), egal(x ** 2 + 18 * x, x * (x + 18))])
V.ok(egal(9 * (2 * x + 81), 18 * x + 729) and egal(18 * (x + 81), 18 * x + 1458), "x6 : 9(2x + 81) = 18x + 729 ; 18(x + 81) = 18x + 1 458")
V.ok(DN["x6"]["facteur"] == 9 and "$9(2x + 81) = 18x + 729$" in FIG["x6_corrige"], "x6 : figure du rectangle 9 × (2x + 9)")
V.ok(A(91) == 100 ** 2 - 91 ** 2 == (100 - 91) * (100 + 91) == 9 * 191 == 1719 == B(91) and 91 * 18 == 1638, "x7 : 100² − 91² = 9 × 191 = 1 719 = B(91)")
V.saisies(Q["x7"], 1719)
V.ok([int(r) for r in Q["x7"]["refusees"]] == [(100 - 91) ** 2, 91 ** 2, 100 ** 2], "x7 : refusées 81 ((a − b)²), 8 281 (91²), 10 000 (100²)")
V.ok(DN["x7"] == {"a": 100, "b": 91, "produit": (9, 191), "resultat": 1719}, "x7 : figure du calcul en colonne")
ents = range(-50, 51)
V.cle(Q["x8"], [egal(A(x), B(x)), all(A(t) >= 0 for t in ents), all(A(t) % 9 == 0 for t in ents), all(A(t) % 2 == 1 for t in ents), False])
V.ok(egal(B(n), 9 * (2 * n + 9)) and egal(B(n), 2 * (9 * n + 40) + 1) and A(-5) == -9, "x8 : 18n + 81 = 9(2n + 9) = 2(9n + 40) + 1 ; A(−5) = −9")
V.ok(DN["x8"]["A"] == tuple(A(t) for t in DN["x8"]["n"]), "x8 : figure, valeurs de A pour −5, 0, 1, 2")

# ====================================================================== quiz 1
V.titre("Quiz 1 : expressions et développement")
f1 = 4 * x ** 2 + 3 * x
V.cle(Q["a1"], [f1.subs(x, -4) == v for v in (52, -76, 244, 76)])
V.ok(4 * (-16) - 12 == -76 and (4 * -4) ** 2 - 12 == 244 and 64 + 12 == 76, "a1 : pièges −4² = −16 (−76), (4 × (−4))² (244), signe de 3 × (−4) (76)")
V.ok(DN["a1"]["valeurs"] == (16, 64, -12, 52), "a1 : figure du calcul en colonne")
V.vf(Q["a2"], egal(-(3 * x - 8), -3 * x + 8))
V.ok(DN["a2"] == {"avant": ("3x", -8), "apres": ("-3x", 8)}, "a2 : figure des signes changés")
r3 = E(5 * x ** 2 - 2 * x + 9 - 3 * x ** 2 + 8 * x - 4)
V.ok(r3 == 2 * x ** 2 + 6 * x + 5, "a3 : réduction 2x² + 6x + 5")
V.saisies(Q["a3"], r3.coeff(x, 1))
V.ok([int(r) for r in Q["a3"]["refusees"]] == [2 + 8, -2 - 8, 8], "a3 : refusées 10 (signe oublié), −10, 8 (−2x oublié)")
V.ok(sum(DN["a3"]["x2"]) == 2 and sum(DN["a3"]["x"]) == 6 and sum(DN["a3"]["n"]) == 5, "a3 : figure des jetons par type")
g4 = [4 * (2 * x - 7), -5 * (x - 4), x * (x - 5), (x + 3) * (x - 6)]
d4 = [8 * x - 28, -5 * x + 20, x ** 2 - 5 * x, x ** 2 - 3 * x - 18]
V.ok(all(egal(a, b) for a, b in zip(g4, d4)) and len({sp.srepr(E(e)) for e in d4}) == 4, "a4 : quatre développements justes, formes distinctes")
V.ok(Q["a4"]["droite"] == [r"$8x - 28$", r"$-5x + 20$", r"$x^2 - 5x$", r"$x^2 - 3x - 18$"] and DN["a4"]["lignes"][3] == (r"$(x + 3)(x - 6)$", r"$x^2 - 3x - 18$"),
     "a4 : associations dans l'ordre (et figure)")
p5 = (4 * x - 1) * (x + 3)
V.cle(Q["a5"], [[4 * x ** 2, 12 * x, -x, -3] == [4 * x * x, 4 * x * 3, -1 * x, -1 * 3], egal(p5, 4 * x ** 2 - 3), egal(p5, 4 * x ** 2 + 11 * x - 3),
                p5.subs(x, 1) == 12 == (4 * x ** 2 + 11 * x - 3).subs(x, 1), egal(p5, 4 * x ** 2 + 13 * x - 3)])
V.ok(DN["a5"]["produits"] == (4, 12, -1, -3), "a5 : figure des quatre flèches et des quatre produits")

# ====================================================================== quiz 2
V.titre("Quiz 2 : factorisation et identités remarquables")
V.cle(Q["b1"], [egal(15 * x ** 2 + 10 * x, e) for e in (5 * x * (3 * x + 2), 5 * x * (3 * x + 10), 15 * x * (x + 10), 5 * x * (3 * x ** 2 + 2 * x))])
V.ok(egal(5 * x * (3 * x + 10), 15 * x ** 2 + 50 * x) and egal(15 * x * (x + 10), 15 * x ** 2 + 150 * x) and egal(5 * x * (3 * x ** 2 + 2 * x), 15 * x ** 3 + 10 * x ** 2),
     "b1 : les autres choix redonnent 15x² + 50x, 15x² + 150x, 15x³ + 10x²")
V.ok(DN["b1"]["cotes"] == ("3x", 2) and DN["b1"]["facteur"] == "5x", "b1 : figure du rectangle 5x × (3x + 2)")
V.vf(Q["b2"], egal((x - 10) ** 2, x ** 2 - 100))
V.ok(egal((x - 10) ** 2, x ** 2 - 20 * x + 100) and ((x - 10) ** 2).subs(x, 0) == 100 and (x ** 2 - 100).subs(x, 0) == -100
     and DN["b2"]["valeurs"] == (100, -100), "b2 : contre-exemple x = 0 : 100 et −100 (figure)")
e3 = (x + 4) * (2 * x - 1) - (x + 4) * (x - 6)
V.ok(egal(e3, (x + 4) * (x + 5)), "b3 : E = (x + 4)(x + 5)")
V.saisies(Q["b3"], 5)
V.ok([int(r) for r in Q["b3"]["refusees"]] == [-1 - 6, -5, 7] and E((2 * x - 1) - x - 6) == x - 7, "b3 : refusées −7 (signes non changés), −5, 7")
V.ok(DN["b3"]["b"] == 5, "b3 : figure du calcul en colonne")
e4 = Q["b4"]["etapes"]
V.ok(egal(49 * x ** 2 - 36, (7 * x - 6) * (7 * x + 6)) and egal((7 * x) ** 2, 49 * x ** 2) and 6 ** 2 == 36 and "(7x - 6)(7x + 6)" in e4[3]
     and "Contrôle" in e4[4], "b4 : 49x² − 36 = (7x − 6)(7x + 6) ; ordre carrés → identité → résultat → contrôle")
V.ok(DN["b4"] == {"a": 7, "b": 6}, "b4 : figure")
V.cle(Q["b5"], [egal((4 * x - 3) ** 2, 16 * x ** 2 - 9), egal((4 * x - 3) ** 2, 16 * x ** 2 - 24 * x + 9), egal((x + 11) ** 2, x ** 2 + 22 * x + 121),
                egal((x + 12) * (x - 12), x ** 2 - 24 * x - 144), 51 ** 2 == (50 + 1) ** 2 == 2601])
V.ok(DN["b5"]["cote"] == 11 and DN["b5"]["cases"] == ("x^2", "11x", "11x", "121") and 11 ** 2 == 121, "b5 : figure du carré (x + 11)²")

# ====================================================================== quiz 3
V.titre("Quiz 3 : démontrer")
prog = sp.Rational(1, 2) * (4 * x + 6) - 2 * x
V.cle(Q["c1"], [egal(prog, e) for e in (sp.Integer(3), sp.Integer(6), 2 * x + 3, x + 3)])
V.ok(egal((4 * x + 6) / 2, 2 * x + 3) and (2 * x + 6 - 2 * x) == 6 and prog.subs(x, 10) == 3, "c1 : (4x + 6) ÷ 2 = 2x + 3 ; piège 2x + 6 → 6 ; contrôle avec 10")
V.ok(DN["c1"]["etapes"][-1] == 3, "c1 : figure du programme")
V.vf(Q["c2"], egal((n + 1) ** 2 - n ** 2, 2 * n + 1) and all(((t + 1) ** 2 - t ** 2) % 2 == 1 for t in range(-30, 31)))
V.ok(8 ** 2 - 7 ** 2 == 15 and 5 ** 2 - 4 ** 2 == 9 == 2 * DN["c2"]["n"] + 1, "c2 : 8² − 7² = 15 ; figure n = 4 : 9 cases orange")
V.ok(egal((n + 4) ** 2 - (n - 4) ** 2, 16 * n), "c3 : (n + 4)² − (n − 4)² = 16n")
V.saisies(Q["c3"], 16)
V.ok([int(r) for r in Q["c3"]["refusees"]] == [0, 8, 32] and E((n ** 2 + 8 * n + 16) - n ** 2 - 8 * n + 16 - 32) == 0,
     "c3 : refusées 0 (signes non changés), 8, 32")
V.ok(5 ** 2 - (-3) ** 2 == 16 and DN["c3"]["k"] == 16, "c3 : contrôle n = 1")
V.ok(egal(n * (n + 2) + 1, (n + 1) ** 2) and 5 * 7 + 1 == 36 == 6 ** 2, "c4 : n(n + 2) + 1 = (n + 1)² ; 5 × 7 + 1 = 6²")
d4c = DN["c4"]
V.ok(d4c["rectangle"][0] * d4c["rectangle"][1] + 1 == d4c["carre"] ** 2 and d4c["rectangle"] == (5, 7), "c4 : figure, 35 cases + 1 = 36 cases")
V.cle(Q["c5"], [((x + 1) ** 2).subs(x, 1) == 4 and (x ** 2 + 1).subs(x, 1) == 2, False, all((t + t + 1) % 2 == 0 for t in range(10)),
                egal(3 * a + 3 * b + 3 * c, 3 * (a + b + c)), all((t + 1) % 2 == 1 for t in range(10))])
V.ok(DN["c5"] == {"x": 1, "valeurs": (4, 2)}, "c5 : figure du contre-exemple et de la démonstration")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")
    V.ok(not re.search(r"(choix|réponse|proposition) (n° ?)?[1-5A-E]\b|\b(première|deuxième|troisième|quatrième|cinquième) (réponse|proposition|affirmation)",
                       q["explication"]), f"{q['id']} : aucun choix cité par son rang")

V.fin()
