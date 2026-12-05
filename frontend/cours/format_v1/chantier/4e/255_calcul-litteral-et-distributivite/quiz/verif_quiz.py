# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calcul littéral et distributivité » (4e, notion 255).

Tous les calculs refaits par sympy (valeurs, réductions, développements, factorisations, programmes, preuves) ;
chaque écriture LaTeX des choix, étapes et associations est relue et comparée à la bonne expression ; réponses
refusées expliquées ; leurres des QCM tous faux ; tableaux et produits dessinés relus ; figure du contexte sans vert ;
données absentes du cours, des exercices et de la fiche.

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
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_250.txt", "exercices.txt", "fiche_170.txt"))
DN = MF.DONNEES
x, n = sp.symbols("x n")


def ex(t):
    r"""Écriture LaTeX ($2x^2 + 11x + 15$, $5(6x + 16)$, $4x \times 3x$…) → expression sympy."""
    e = t.replace("$", "").replace(r"\times", "*").replace(r"\div", "/").replace("−", "-").replace("{,}", ".").strip()
    e = e.replace("^", "**")
    e = re.sub(r"(\d)([a-z(])", r"\1*\2", e)
    e = re.sub(r"\)\(", ")*(", e)
    e = re.sub(r"([a-z])\(", r"\1*(", e)
    e = re.sub(r"\)([a-z\d])", r")*\1", e)
    return sp.sympify(e, locals={"x": x, "n": n})


def meme(a, b):
    return sp.expand(a - b) == 0


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[4], P[4], P[5], P[5]],
     "épreuve : parties I, II, III, IV, V, V, VI, VI (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_250.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)) and len(P) == 6,
     "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(all(not q.get("figure") for q in V.QUESTIONS) and EXO.get("contexte_figure") == "x_contexte"
     and "otGreen" not in FIG["x_contexte"], "pas de figure d'énoncé ; le contexte de l'épreuve a la sienne, sans réponse")

V.titre("Données")
for mot in ("2(x + 9)", "3x^2 - 4x", "4x + 3x", r"4x \times 7", "4x + 7", "3x^2 - 5x + 2", "x = -4", "3x^2 - 7x + 5", "6(2x - 5)",
            "-4(x - 7)", "24x - 36", "15x^2 - 10x", "2 - 4(3x", "(x + 5)(x + 2)", "3x + 1 = 4x", "(2x - 3)(x + 4)", "5x + 20",
            "multiples de $5$", "5n + 10", "(2x + 5)(x + 3)", "30x + 80", "6x + 16", "(x + 5)(x + 6)", "2x^2 + 11x + 15", "jardin",
            "clôture", "terrasse"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le jardin rectangulaire")
L, l = 2 * x + 5, x + 3
aire = sp.expand(L * l)
V.ok(DN["contexte"] == {"longueur": "2x + 5", "largeur": "x + 3"} and ex("2x + 5") == L and ex("x + 3") == l, "contexte : 2x + 5 sur x + 3")
a2 = (L * l).subs(x, 2)
V.cle(Q["x1"], [ex(c.split(" ")[0]) == a2 for c in Q["x1"]["choix"]])
V.ok(a2 == 45 and [ex(c.split(" ")[0]) for c in Q["x1"]["choix"][1:]] == [(22 + 5) * 5, 2 * (9 + 5), 9 + 5],
     "x1 : 45 ; leurres 135 (2x lu 22), 28 (périmètre), 14 (demi-périmètre)")
V.ok(DN["x1"] == {"x": 2, "longueur": 9, "largeur": 5, "aire": 45}, "x1 : figure 9 × 5 = 45")
per = 2 * L + 2 * l
V.vf(Q["x2"], meme(per, ex("6x + 16")) and meme(ex("(2x + 5) + (x + 3) + (2x + 5) + (x + 3)"), per))
V.ok(per.subs(x, 2) == 28, "x2 : contrôle 28 pour x = 2")
prix = 5 * per
V.cle(Q["x3"], [meme(ex(c), prix) for c in Q["x3"]["choix"]])
V.ok(meme(ex("5(6x + 16)"), prix) and ex("30x + 16") == 30 * x + 16 and ex("110x") == 110 * x and 30 + 80 == 110, "x3 : 30x + 80 ; leurre 110x = tout additionné")
V.saisies(Q["x4"], sp.Integer(10))
V.ok(meme(10 * (3 * x + 8), prix) and all(not meme(int(r) * (3 * x + 8), prix) for r in Q["x4"]["refusees"]), "x4 : 10(3x + 8) ; refusés 5, 3, 8 faux")
V.cle(Q["x5"], [meme(ex(c), L * l) for c in Q["x5"]["choix"]])
V.ok(aire == 2 * x ** 2 + 11 * x + 15 and aire.subs(x, 2) == 45, "x5 : 2x² + 11x + 15 (45 pour x = 2)")
cel = [[ex(t) for t in ligne] for ligne in DN["x5"]]
V.ok(meme(sum(sum(r, sp.Integer(0)) for r in cel), aire) and cel == [[2 * x ** 2, 5 * x], [6 * x, 15]], "x5 : les quatre aires du modèle (2x², 5x, 6x, 15)")
A = aire - x ** 2
V.cle(Q["x6"], [meme(ex(c.split("=")[1].rstrip(".$ ")), A) if c.startswith("$A =") else A.subs(x, 2) == 41 for c in Q["x6"]["choix"]])
V.ok(sp.expand(A) == x ** 2 + 11 * x + 15 and A.subs(x, 2) == 41 and sp.sympify(DN["x6"]["A"]) == sp.expand(A), "x6 : A = x² + 11x + 15, 41 pour x = 2")
ecart = sp.expand(A - (x + 5) * (x + 6))
V.saisies(Q["x7"], ecart)
V.ok(ecart == -15 and [int(r) for r in Q["x7"]["refusees"]] == [15, 15 + 30, 0], "x7 : −15 ; refusés 15 (signe), 45 (signes non changés), 0")
aires_x = {k: (L * l).subs(x, k) for k in (1, 2, 3)}
V.ok(aires_x == {1: 28, 2: 45, 3: 66} and [r[3] for r in DN["x8"]] == [28, 45, 66], "x8 : aires 28, 45, 66 (tableau)")
V.cle(Q["x8"], [i == 0 for i in range(4)])
V.ok(aires_x[2] % 2 == 1 and "45" in Q["x8"]["choix"][0], "x8 : 45 impair : seul contre-exemple valable parmi les choix")

# ====================================================================== quiz 1
V.titre("Quiz 1 : expressions et réduction")
V.cle(Q["a1"], [meme(ex(c), 2 * (x + 9)) and "(" in c for c in Q["a1"]["choix"]])
V.ok(not meme(ex("2x + 9"), 2 * (x + 9)) and meme(ex(r"2 \times x \times 9"), 18 * x), "a1 : 2x + 9 et 18x ne conviennent pas")
V.vf(Q["a2"], (3 * x ** 2 - 4 * x).subs(x, -5) == 95)
V.ok(-3 * 25 + 20 == -55, "a2 : erreur −5² donne −55")
for g, d in zip(Q["a3"]["gauche"], Q["a3"]["droite"]):
    V.ok(meme(ex(g), ex(d)) if d != "ne se réduit pas" else len(sp.Add.make_args(ex(g))) == 2, f"a3 : {g} → {d}")
V.ok(all(meme(sp.sympify(a), sp.sympify(b)) for a, b in DN["a3"]), "a3 : chaque ligne du tableau est une égalité")
B = 3 * x ** 2 - 5 * x + 2
V.saisies(Q["a4"], B.subs(x, -4))
V.ok(B.subs(x, -4) == 70 and [int(r) for r in Q["a4"]["refusees"]] == [3 * (-16) + 20 + 2, 48 - 20 + 2, 144 + 20 + 2],
     "a4 : 70 ; refusés −26 (−4² = −16), 30 (signe), 166 ((3x)²)")
C = ex("3x^2 - 7x + 5 + x^2 + 2x - 9")
V.cle(Q["a5"], [True, False, meme(C, ex("4x^2 - 5x - 4")), meme(C, -5 * x), C.subs(x, 1) == -5])
V.ok(sp.expand(C) == 4 * x ** 2 - 5 * x - 4, "a5 : C = 4x² − 5x − 4")

# ====================================================================== quiz 2
V.titre("Quiz 2 : développer et factoriser")
V.cle(Q["b1"], [meme(ex(c), 6 * (2 * x - 5)) for c in Q["b1"]["choix"]])
V.vf(Q["b2"], meme(-4 * (x - 7), ex("-4x - 28")))
V.ok(sp.expand(-4 * (x - 7)) == -4 * x + 28, "b2 : −4(x − 7) = −4x + 28")
V.saisies(Q["b3"], sp.gcd(24, 36))
V.ok(sp.gcd(24, 36) == 12 and meme(12 * (2 * x - 3), 24 * x - 36) and all(12 % int(r) == 0 and int(r) < 12 for r in Q["b3"]["refusees"]),
     "b3 : 12 ; refusés 2, 4, 6 : diviseurs communs plus petits")
e4 = Q["b4"]["etapes"]
V.ok(meme(ex(r"5x \times 3x"), 15 * x ** 2) and meme(ex(r"5x \times 2"), 10 * x) and meme(ex("5x(3x - 2)"), 15 * x ** 2 - 10 * x)
     and "5x(3x - 2)" in e4[2] and e4[3].startswith("Contrôle"), "b4 : 15x² − 10x = 5x(3x − 2), étapes dans l'ordre de la méthode")
Bx = ex("2 - 4(3x - 1) + 6x")
V.cle(Q["b5"], [meme(ex("-4(3x - 1)"), ex("-12x + 4")), meme(Bx, ex("2 - 12x - 4 + 6x")), meme(Bx, ex("-6x + 6")),
                meme(Bx, ex("-2(3x - 1) + 6x")), meme(Bx, ex("-6(x - 1)"))])

# ====================================================================== quiz 3
V.titre("Quiz 3 : double distributivité et preuves")
V.cle(Q["c1"], [meme(ex(c), (x + 5) * (x + 2)) for c in Q["c1"]["choix"]])
V.vf(Q["c2"], meme(3 * x + 1, 4 * x))
V.ok((3 * x + 1).subs(x, 2) == 7 and (4 * x).subs(x, 2) == 8 and sp.solve(3 * x + 1 - 4 * x) == [1], "c2 : contre-exemple x = 2 ; égalité vraie seulement pour x = 1")
dev = sp.expand((2 * x - 3) * (x + 4))
V.saisies(Q["c3"], dev.coeff(x, 1))
V.ok(dev == 2 * x ** 2 + 5 * x - 12 and [int(r) for r in Q["c3"]["refusees"]] == [8 + 3, -5, 8], "c3 : b = 5 ; refusés 11, −5, 8")
prog = sp.simplify((5 * x + 20) / 5 - x)
V.cle(Q["c4"], [prog == 4, prog == 20, sp.simplify(prog - (x + 4)) == 0, prog.free_symbols != set()])
s5 = ex("5n") + ex("5n + 5") + ex("5n + 10")
V.cle(Q["c5"], [True, meme(s5, 15 * n + 5), meme(s5, 15 * (n + 1)), False, meme(s5, 3 * (5 * n + 5))])
V.ok([sp.sympify(t) for t in DN["c5"]] == [5 * n, 5 * n + 5, 5 * n + 10] and s5.subs(n, 3) == 60, "c5 : figure 5n, 5n + 5, 5n + 10 ; exemple 60")

V.titre("Tableaux et chaînes des figures")
V.ok(r"{$2x^2$}" in FIG["x5_corrige"] and r"{$15$}" in FIG["x5_corrige"], "x5 : aires écrites dans le modèle")
V.ok("x^2 + 7x + 10" in FIG["c1_corrige"] and "2x^2 + 5x - 12" in FIG["c3_corrige"], "c1, c3 : résultats des tableaux de produits")
V.ok("-6(x - 1)" in FIG["b5_corrige"] and "-15" in FIG["x7_corrige"] and "x + 4 - x = 4" in FIG["c4_corrige"], "b5, x7, c4 : dernières étapes")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
