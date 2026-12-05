# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Équations et résolution de problèmes » (4e, notion 256).

Toutes les équations résolues par sympy ; chaque choix, étape et association relu et comparé à la bonne réponse ;
réponses refusées expliquées ; leurres des QCM tous faux ; tests de solutions, balance, barres et tableaux dessinés
relus ; solutions de l'épreuve dans le domaine du modèle (A non vide) ; figures d'énoncé sans vert ; données
absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV",)  # notes vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_251.txt", "exercices.txt", "fiche_171.txt"))
DN = MF.DONNEES
x = sp.symbols("x")
R = sp.Rational


def ex(t):
    r"""Écriture LaTeX ($9x - 4$, $3(2x - 1)$, $\dfrac{x}{4}$, $0{,}3x$…) → expression sympy."""
    e = t.replace("$", "").replace(r"\times", "*").replace(r"\div", "/").replace("−", "-").replace("{,}", ".").strip()
    e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("^", "**")
    e = re.sub(r"(\d)([a-z(])", r"\1*\2", e)
    e = re.sub(r"\)\(", ")*(", e)
    e = re.sub(r"\)([a-z\d])", r")*\1", e)
    return sp.nsimplify(sp.sympify(e, locals={"x": x}), rational=True)


def eq(t):
    """« G = D » → (G, D)."""
    g, d = t.replace("$", "").rstrip(". ").split("=")
    return ex(g), ex(d)


def sols(t):
    """Ensemble des solutions de l'équation écrite ; 'tous' si identité."""
    g, d = eq(t) if isinstance(t, str) else t
    diff = sp.expand(g - d)
    if diff == 0:
        return "tous"
    return set(sp.solve(sp.Eq(g, d), x))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:4]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[2], P[3], P[3], P[3]],
     "épreuve : parties I, II, III, III, III, IV, IV, IV (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_251.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV"), P)) and len(P) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([q["id"] for q in V.QUESTIONS if q.get("figure")] == ["a4"] and EXO.get("contexte_figure") == "x_contexte"
     and all("otGreen" not in FIG[n] for n in ("a4", "x_contexte")), "figures d'énoncé (a4, contexte) sans vert ni réponse")
V.ok(sorted({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == [(0, 1, 3), (0, 1, 4), (0, 2, 4), (1, 3, 4)],
     "les quatre questions à cocher n'ont pas la même grille de bonnes réponses")

V.titre("Données")
for mot in ("5x + 2 = 3x - 6", "x^2 = 4x + 12", "x - 9 = -4", "-6x = 42", r"\dfrac{x}{4} = -3", "x + 11 = 2", "4x + 6", "x + 21",
            "2x - 7 = 9", "9x - 4 = 5x + 16", "5(x - 4)", "3(2x - 1)", "4(x + 2) + 1", "9 - 4x", "2x - 15", "0{,}3x", "0{,}1x",
            "3x + 8", "x + 2x = 72", "$130$ cm", "ruban", "quadruple", "billes", "théâtre", "12x + 7", "citerne", "200 - 7x",
            "20 + 5x", "50 + 5x", "$x - 13$", "4(x + 9)", "4x + 9", "$302$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : les deux citernes")
A, B = 200 - 7 * x, 20 + 5 * x
V.ok(DN["contexte"] == {"A": (200, -7), "B": (20, 5)} and "(200 - 7x)" in EXO["contexte"] and "(20 + 5x)" in EXO["contexte"],
     "contexte : A = 200 − 7x, B = 20 + 5x (texte et figure)")
vide = sp.solve(A, x)[0]
V.ok(vide == R(200, 7), "A est vide pour x = 200/7 ≈ 28,6")
g10, d10 = A.subs(x, 10), B.subs(x, 10)
V.ok((g10, d10) == (130, 70) and DN["x1"] == (10, 130, 70), "x1 : 130 et 70 (tableau)")
V.cle(Q["x1"], [True, False, False, False])
V.ok("$130$" in Q["x1"]["choix"][0] and "$70$" in Q["x1"]["choix"][0] and (200 - 7) * 10 == 1930 and (20 + 5) * 10 == 250,
     "x1 : seul le premier choix a les bonnes valeurs ; 1 930 et 250 = (200 − 7) × 10 et (20 + 5) × 10")
V.vf(Q["x2"], sp.expand(A + 7 * x) == 200 and sp.expand(B + 7 * x) == 20 + 12 * x)
s3 = sols((A, B))
V.saisies(Q["x3"], sp.Integer(15))
V.ok(s3 == {15} and A.subs(x, 15) == B.subs(x, 15) == 95 and 15 < vide, "x3 : x = 15, 95 L chacune, A pas encore vide")
V.ok(sols((sp.Integer(180), 5 * x - 7 * x)) == {-90} and sols((sp.Integer(180), 7 * x - 5 * x)) == {90} and 12 * 15 == 180,
     "x3 : refusés −90, 90 (signes), 180 (division oubliée)")
V.ok(Q["x3"]["refusees"] == ["-90", "90", "180"], "x3 : liste des réponses refusées")
s4 = sols((B, 2 * A))
V.cle(Q["x4"], [ex(c.split("=")[1]) in s4 for c in Q["x4"]["choix"]])
V.ok(s4 == {20} and A.subs(x, 20) == 60 and B.subs(x, 20) == 120 and 20 < vide, "x4 : x = 20 (60 L et 120 L)")
V.ok(sols((B, 400 - 7 * x)) == {R(95, 3)} and [ex(c.split("=")[1]) for c in Q["x4"]["choix"][1:]] == [15, R(95, 3), 380],
     "x4 : leurres 15 (même volume), 95/3 (distributivité partielle), 380 (division oubliée)")
D = 50 + 5 * x
V.ok(sp.expand((B - 5 * x) - (D - 5 * x)) == -30 and sols((B, D)) == set(), "x5 : 20 = 50, aucune solution")
V.cle(Q["x5"], [eq("20 = 50") == (20, 50), sols((B, D)) == {0}, sols((B, D)) == set(), B.subs(x, 30) == D.subs(x, 30), True])
V.ok(B.subs(x, 30) == 170 and D.subs(x, 30) == 200, "x5 : pour x = 30, 170 et 200")
eq6 = [eq(c) for c in Q["x6"]["choix"]]
V.cle(Q["x6"], [sp.expand((g - d) - (B - (A + 120))) == 0 for g, d in eq6])
V.ok(all(sols(e) != {25} for e in eq6[1:]), "x6 : aucun leurre n'a la même solution que le bon modèle")
s7 = sols(eq6[0])
V.saisies(Q["x7"], sp.Integer(25))
V.ok(s7 == {25} and B.subs(x, 25) - A.subs(x, 25) == 120 and (A.subs(x, 25), B.subs(x, 25)) == (25, 145) and 25 < vide,
     "x7 : x = 25 (25 L et 145 L), A pas encore vide")
V.ok(sols(eq6[1]) == {5} and 12 * 25 == 300 and Q["x7"]["refusees"] == ["5", "300"], "x7 : refusés 5 (équation inversée), 300 (division oubliée)")
V.cle(Q["x8"], [True, False, False, False])
V.ok(DN["x8"] == [(28, 4), (29, -3)] and A.subs(x, 28) == 4 and A.subs(x, 29) == -3 and 28 < vide < 29
     and abs(200 / 7 - 28.6) < .05 and 200 - 7 == 193, "x8 : 200/7 ≈ 28,6, entre la 28e et la 29e minute ; leurre 193")

# ====================================================================== quiz 1
V.titre("Quiz 1 : solutions et balance")
e1 = eq("5x + 2 = 3x - 6")
V.cle(Q["a1"], [e1[0].subs(x, ex(c)) == e1[1].subs(x, ex(c)) for c in Q["a1"]["choix"]])
V.ok(all((e1[0].subs(x, v), e1[1].subs(x, v)) == (g, d) for v, g, d in DN["a1"]) and sols(e1) == {-4}, "a1 : tableau des tests (22 et 6 ; −8 et −12 ; 2 et −6 ; −18 et −18)")
e2 = eq("x^2 = 4x + 12")
V.vf(Q["a2"], e2[0].subs(x, 6) == e2[1].subs(x, 6))
V.ok(sols(e2) == {6, -2} and all((e2[0].subs(x, v), e2[1].subs(x, v)) == (g, d) for v, g, d in DN["a2"]), "a2 : 6 et −2 sont les deux solutions (tableau)")
OPS = {"ajouter $9$": lambda g, d: (g + 9, d + 9), "diviser par $-6$": lambda g, d: (g / -6, d / -6),
       "multiplier par $4$": lambda g, d: (g * 4, d * 4), "soustraire $11$": lambda g, d: (g - 11, d - 11)}
for gch, dr, (e_fig, _, v) in zip(Q["a3"]["gauche"], Q["a3"]["droite"], DN["a3"]):
    g, d = OPS[dr](*eq(gch))
    V.ok(sp.simplify(g) == x and d == v and sols(gch) == {v} and gch == f"${e_fig}$", f"a3 : {gch} → {dr} → x = {v}")
V.ok(DN["a4"] == {"gauche": (4, 6), "droite": (1, 21)}, "a4 : balance de l'énoncé : 4 boîtes + 6 g, 1 boîte + 21 g")
s_a4 = sols((4 * x + 6, x + 21))
V.saisies(Q["a4"], sp.Integer(5))
V.ok(s_a4 == {5} and 3 * 5 == 15 and sols((3 * x, sp.Integer(21 + 6))) == {9} and Q["a4"]["refusees"] == ["15", "9"],
     "a4 : x = 5 ; refusés 15 (trois boîtes), 9 (6 ajouté au lieu d'enlevé)")
s_a5 = sols(eq("2x - 7 = 9"))
V.cle(Q["a5"], [sols(c) == s_a5 for c in Q["a5"]["choix"]])
V.ok(s_a5 == {8}, "a5 : solution 8 ; ×0 donne une identité (tous les nombres)")

# ====================================================================== quiz 2
V.titre("Quiz 2 : résoudre")
s_b1 = sols(eq("9x - 4 = 5x + 16"))
V.cle(Q["b1"], [{ex(c.split("=")[1])} == s_b1 for c in Q["b1"]["choix"]])
V.ok(s_b1 == {5} and sols((4 * x, sp.Integer(16 - 4))) == {3} and sols((14 * x, sp.Integer(12))) == {R(6, 7)}, "b1 : x = 5 ; leurres 3 (signe de 4), 6/7 (9x + 5x)")
V.vf(Q["b2"], sols(eq("5(x - 4) = 5x - 20")) == set())
V.ok(sols(eq("5(x - 4) = 5x - 20")) == "tous", "b2 : identité, tous les nombres sont solutions")
s_b3 = sols(eq("3(2x - 1) = 4(x + 2) + 1"))
V.saisies(Q["b3"], sp.Integer(6))
V.ok(s_b3 == {6} and sols((6 * x - 1, 4 * x + 9)) == {5} and sols((6 * x - 3, 4 * x + 3)) == {3} and Q["b3"]["refusees"] == ["5", "3", "12"],
     "b3 : x = 6 ; refusés 5 et 3 (distributivité partielle), 12 (division oubliée)")
s_b4 = sols(eq("9 - 4x = 2x - 15"))
et = Q["b4"]["etapes"]
V.ok(s_b4 == {4} and [sols(e.split(" : ")[1]) for e in et[:3]] == [s_b4] * 3
     and (9 - 4 * 4, 2 * 4 - 15) == (-7, -7), "b4 : chaque étape garde la solution 4 ; vérification −7 = −7")
V.ok(eq(et[0].split(" : ")[1]) == (9, 6 * x - 15) and eq(et[1].split(" : ")[1]) == (24, 6 * x), "b4 : étapes 9 = 6x − 15 puis 24 = 6x")
e5 = eq("0{,}3x + 1{,}5 = 0{,}1x + 2{,}7")
s_b5 = sols(e5)
V.cle(Q["b5"], [eq(Q["b5"]["choix"][0].split("obtient ")[1]) == (sp.expand(10 * e5[0]), sp.expand(10 * e5[1])),
                eq(Q["b5"]["choix"][1].split("obtient ")[1]) == (sp.expand(10 * e5[0]), sp.expand(10 * e5[1])),
                s_b5 == {R(3, 5)}, s_b5 == {6}, e5[0].subs(x, 6) == e5[1].subs(x, 6) == R(33, 10)])

# ====================================================================== quiz 3
V.titre("Quiz 3 : mettre en équation")
V.cle(Q["c1"], [sp.expand(eq(c)[0] - eq(c)[1] - (3 * x + 8 - 50)) == 0 for c in Q["c1"]["choix"]])
V.ok(sols((3 * x + 8, sp.Integer(50))) == {14}, "c1 : solution 14")
V.vf(Q["c2"], sols((x + 2 * x, sp.Integer(72))) == sols((2 * (x + 2 * x), sp.Integer(72))))
V.ok(sols((2 * (x + 2 * x), sp.Integer(72))) == {12} and 2 * (12 + 24) == 72, "c2 : 6x = 72, x = 12 : 12 cm sur 24 cm")
mor = [ex(m.replace("*", "")) for m in DN["c3"]["morceaux"]]
s_c3 = sols((sum(mor), sp.Integer(130)))
V.saisies(Q["c3"], sp.Integer(25))
V.ok(DN["c3"]["total"] == 130 and s_c3 == {25} and [m.subs(x, 25) for m in mor] == [25, 35, 70], "c3 : 25, 35, 70 cm (barres)")
V.ok(sols((x + (x + 10) + 2 * x, sp.Integer(130))) == {30} and 4 * 25 == 100 and Q["c3"]["refusees"] == ["30", "100"],
     "c3 : refusés 30 (double du premier), 100 (division oubliée)")
ATT = {0: 4 * x + 9, 1: 4 * (x + 9), 2: x - 13, 3: 60 - x}
V.ok(all(sp.expand(ex(d) - ATT[i]) == 0 for i, d in enumerate(Q["c4"]["droite"])), "c4 : chaque phrase associée à sa traduction")
V.ok([ATT[i].subs(x, 20) for i in range(4)] == [89, 116, 7, 40], "c4 : contrôle pour x = 20 : 89, 116, 7, 40")
n, (pa, pe), tot = DN["c5"]["personnes"], DN["c5"]["prix"], DN["c5"]["total"]
eqc5 = (pa * x + pe * (n - x), sp.Integer(tot))
s_c5 = sols(eqc5)
V.ok((n, pa, pe, tot) == (30, 12, 7, 300) and s_c5 == {18} and DN["c5"]["adultes"] == 18 and 18 * 12 + 12 * 7 == 300, "c5 : 18 adultes, 12 enfants")
V.cle(Q["c5"], [True, sp.expand(eqc5[0]) == 5 * x + 210, sols((pa * x + pe * x, sp.Integer(tot))) == s_c5, n - 18 == 18,
                not all(s.is_integer for s in sols((pa * x + pe * (n - x), sp.Integer(302))))])

V.titre("Figures des corrigés")
V.ok("x = 15" not in FIG["x1_corrige"] and r"\dfrac{200}{7}" in FIG["x8_corrige"], "x1 : la figure ne donne pas la solution de x3")
V.ok(all(t in FIG[n] for n, t in (("x3_corrige", "{$15$}"), ("x4_corrige", "{$20$}"), ("x7_corrige", "{$25$}"), ("b1_corrige", "{$5$}"),
                                   ("b3_corrige", "{$6$}"), ("b4_corrige", "{$4$}"), ("b5_corrige", "{$6$}"))), "dernière ligne de chaque résolution")
V.ok("x = 15 \\div 3 = 5" in FIG["a4_corrige"] and "$4x + 30 = 130$" in FIG["c3_corrige"], "a4, c3 : conclusions des figures")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
