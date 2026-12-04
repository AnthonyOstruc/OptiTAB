# -*- coding: utf-8 -*-
"""Vérifications du quiz « Équations, fonctions polynômes du second degré » (notion 154).

Toutes les réponses refaites par le calcul formel (sympy) : sommets et formes canoniques, discriminants, racines
exactes, formes factorisées, racine évidente et produit, trinôme de racines données, ensembles de solutions des
inéquations (solveset), signe d'un produit et entiers solutions, mise en équation du cadre photo, lecture de la
parabole ; épreuve de l'enclos (aire, forme canonique, maximum, équation, inéquation, 48 m, cas général L).
Distracteurs reproduits, figures relues (POINTS = calcul), énoncés sans vert, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
x, L = sp.symbols("x L", real=True)
R = sp.S.Reals


def sommet(expr):
    a, b, _ = sp.Poly(sp.expand(expr), x).all_coeffs()
    al = -b / (2 * a)
    return al, sp.simplify(expr.subs(x, al)), a


def delta(expr):
    a, b, c = sp.Poly(sp.expand(expr), x).all_coeffs()
    return b * b - 4 * a * c


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_154.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_71.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V", "VI", "VII"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("(x + 2)^2 + 5", "2x^2 - 12x + 13", "(x - 1)^2 + 4", "x^2 - 8x + 13", "4x^2 + 4x + 1", "2x^2 - 3x + 5",
            "-x^2 + 3x + 7", "x^2 - 6x + 4", "2x^2 - 10x + 12", "5x^2 - 13x + 6", "-2x^2 + 8x + 10", "x^2 - 16",
            r"x^2 + 4 \gt", r"(x - 4)^2 \le 0", r"2x^2 + 3x \le", "4x^2 - 9x + 5", "16x - 30", "(x - 4)^2 + 2", "816", "photo", "bordure",
            "0{,}5x^2", "(3 - x)(2x + 5)", "enclos", "grillage", "40 - 2x", "168", "48 - 2x", "éleveur"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "flecheV", "guideV", "coteV", "borneF", "borneO", "\\sol{")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
V.ok(sum(1 for q in V.QUESTIONS if q.get("figure_corrige")) >= 14, "schémas dans au moins 14 corrigés")

# ================================================================ quiz 1
V.titre("Quiz 1 : formes d'un trinôme et équations")
f1 = -3 * (x + 2) ** 2 + 5
al, be, a = sommet(f1)
V.ok((al, be, a) == (-2, 5, -3), "a1 : sommet (−2 ; 5), a = −3")
V.vf(Q["a1"], (al, be) == (2, 5))
V.ok(f1.subs(x, 2) == -43 and POINTS["a1"]["S"] == (-2, 5), "a1 : f(2) = −43 ; figure S(−2 ; 5)")

f2 = 2 * x ** 2 - 12 * x + 13
al, be, a = sommet(f2)
V.ok((al, be) == (3, -5) and a > 0 and sp.expand(2 * (x - 3) ** 2 - 5 - f2) == 0, "a2 : 2(x − 3)² − 5, minimum")
V.saisies(Q["a2"], be, 0)
V.ok(f2.subs(x, 6) == 13 and f2.subs(x, -3) == 67 and f2.subs(x, 0) == 13, "a2 : distracteurs 13 (α = 6 ou f(0)) et 67 (α = −3)")
V.ok(POINTS["a2"]["S"] == (3, -5), "a2 : figure S(3 ; −5)")

f3 = -(x - 1) ** 2 + 4
pts3 = [(-1, 0), (0, 3), (1, 4), (2, 3), (3, 0)]
V.ok(POINTS["a3"]["pts"] == pts3 and all(f3.subs(x, u) == v for u, v in pts3), "a3 : points de la parabole de l'énoncé")
cands = [-(x - 1) ** 2 + 4, (x - 1) ** 2 + 4, -(x + 1) ** 2 + 4, -2 * (x - 1) ** 2 + 4]
V.cle(Q["a3"], [all(g.subs(x, u) == v for u, v in pts3) for g in cands])
V.ok(cands[3].subs(x, 0) == 2 and sommet(cands[3])[:2] == (1, 4), "a3 : distracteur −2(x − 1)² + 4 de même sommet, f(0) = 2")

eqs4 = [x ** 2 - 8 * x + 13, 4 * x ** 2 + 4 * x + 1, 2 * x ** 2 - 3 * x + 5, -x ** 2 + 3 * x + 7, x ** 2 + 5]
V.ok([delta(e) for e in eqs4] == [12, 0, -31, 37, -20], "a4 : discriminants 12, 0, −31, 37, −20")
V.cle(Q["a4"], [len(sp.solveset(e, x, R)) == 2 for e in eqs4])

sol5 = sorted(sp.solveset(x ** 2 - 6 * x + 4, x, R), key=float)
V.ok(sol5 == [3 - sp.sqrt(5), 3 + sp.sqrt(5)], "a5 : solutions 3 ± √5")
V.saisies(Q["a5"], sol5[0])
V.ok(all(proche(u, v) for u, v in zip(POINTS["a5"]["racines"], sol5)), "a5 : racines de la figure")
V.ok(delta(x ** 2 - 6 * x + 4) == 20, "a5 : Δ = 20")

# ================================================================ quiz 2
V.titre("Quiz 2 : factorisation, signe et inéquations")
g1 = 2 * x ** 2 - 10 * x + 12
V.ok(set(sp.solveset(g1, x, R)) == {2, 3} and sp.expand(2 * (x - 2) * (x - 3) - g1) == 0, "b1 : racines 2 et 3, f = 2(x − 2)(x − 3)")
V.vf(Q["b1"], sp.expand((x - 2) * (x - 3) - g1) == 0)

g2 = 5 * x ** 2 - 13 * x + 6
s2 = sp.solveset(g2, x, R)
V.ok(g2.subs(x, 2) == 0 and set(s2) == {2, sp.Rational(3, 5)}, "b2 : racines 2 et 3/5")
V.saisies(Q["b2"], sp.Rational(3, 5))

cands = [-2 * x ** 2 + 8 * x + 10, 2 * x ** 2 - 8 * x - 10, x ** 2 - 4 * x - 5, -2 * x ** 2 - 8 * x + 10]
V.cle(Q["b3"], [g.subs(x, -1) == 0 and g.subs(x, 5) == 0 and g.subs(x, 0) == 10 for g in cands])
V.ok(sp.expand(-2 * (x + 1) * (x - 5) - cands[0]) == 0, "b3 : −2(x + 1)(x − 5) = −2x² + 8x + 10")
V.ok(all(cands[0].subs(x, u) == v for u, v in POINTS["b3"]["pts"]), "b3 : points de la figure")

ineq = [sp.Lt(x ** 2 - 16, 0), sp.Le(-x ** 2 + 16, 0), sp.Gt(x ** 2 + 4, 0), sp.Le((x - 4) ** 2, 0)]
attendus = [sp.Interval.open(-4, 4), sp.Union(sp.Interval(-sp.oo, -4), sp.Interval(4, sp.oo)), R, sp.FiniteSet(4)]
V.ok(all(sp.solveset(i, x, R) == s for i, s in zip(ineq, attendus)), "b4 : ensembles de solutions dans l'ordre d'association")
V.ok(Q["b4"]["gauche"][0].startswith("$x^2 - 16") and Q["b4"]["droite"][3] == r"$\{4\}$", "b4 : textes alignés")
V.ok(POINTS["b4"]["n"] == 4 and all(s in FIG["b4_corrige"] for s in ("]-4\\,;4[", "\\mathbb{R}", "\\{4\\}")), "b4 : figure à 4 cas")

s5 = sp.solveset(sp.Le(2 * x ** 2 + 3 * x, x ** 2 + 10), x, R)
cands = [sp.Interval(-5, 2), sp.Union(sp.Interval(-sp.oo, -5), sp.Interval(2, sp.oo)), sp.Interval(-2, 5), sp.Interval.open(-5, 2)]
V.cle(Q["b5"], [c == s5 for c in cands])
V.ok(delta(x ** 2 + 3 * x - 10) == 49 and POINTS["b5"]["racines"] == (-5, 2), "b5 : Δ = 49, racines −5 et 2")

# ================================================================ quiz 3
V.titre("Quiz 3 : choisir la forme, automatismes, méthodes")
h1 = 4 * x ** 2 - 9 * x + 5
V.ok(4 - 9 + 5 == 0 and set(sp.solveset(h1, x, R)) == {1, sp.Rational(5, 4)}, "c1 : racines 1 et 5/4")
V.vf(Q["c1"], h1.subs(x, 1) == 0)
V.ok(sp.expand((x - 1) * (4 * x - 5) - h1) == 0, "c1 : (x − 1)(4x − 5)")

formes = [-2 * x ** 2 + 16 * x - 30, -2 * (x - 4) ** 2 + 2, -2 * (x - 3) * (x - 5)]
V.ok(all(sp.expand(g - formes[0]) == 0 for g in formes), "c2 : les trois formes sont égales")
al, be, a = sommet(formes[0])
V.cle(Q["c2"], [(al, be) == (4, 2) and a < 0, False, False, (al, be) == (4, 2) and a > 0])
V.ok(POINTS["c2"] == {"S": (4, 2), "racines": (3, 5), "f0": -30}, "c2 : figure")

eq3 = sp.expand((20 + 2 * x) * (30 + 2 * x) - 816)
V.ok(sp.expand(eq3 - 4 * (x ** 2 + 25 * x - 54)) == 0 and delta(x ** 2 + 25 * x - 54) == 841 == 29 ** 2, "c3 : x² + 25x − 54 = 0, Δ = 841")
V.ok(set(sp.solveset(eq3, x, R)) == {2, -27} and POINTS["c3"] == {"x": 2, "aire": 816}, "c3 : x = 2 ou −27 ; figure")
V.ok(len(Q["c3"]["etapes"]) == 5 and "Choisir l'inconnue" in Q["c3"]["etapes"][0] and "Trier" in Q["c3"]["etapes"][4],
     "c3 : étapes dans l'ordre de la méthode du cours")

h4 = -sp.Rational(1, 2) * x ** 2 + 2 * x - 4
a4, b4, c4 = sp.Poly(h4, x).all_coeffs()
al, be, _ = sommet(h4)
V.ok(all(proche(h4.subs(x, u), v) for u, v in POINTS["c4"]["pts"]), "c4 : points de la parabole de l'énoncé")
V.cle(Q["c4"], [a4 < 0, delta(h4) > 0, c4 < 0, sp.solveset(sp.Ge(h4, 0), x, R) == sp.EmptySet, al == -2])
V.ok((al, be) == (2, -2) and delta(h4) == -4, "c4 : sommet (2 ; −2), Δ = −4")

h5 = (3 - x) * (2 * x + 5)
s5 = sp.solveset(sp.Ge(h5, 0), x, R)
V.ok(s5 == sp.Interval(sp.Rational(-5, 2), 3) and sp.Poly(h5, x).LC() == -2, "c5 : S = [−5/2 ; 3], a = −2")
entiers = [n for n in range(-10, 11) if h5.subs(x, n) >= 0]
V.ok(entiers == list(range(-2, 4)) == POINTS["c5"]["entiers"], f"c5 : entiers {entiers}")
V.saisies(Q["c5"], len(entiers), 0)

# ================================================================ épreuve
V.titre("Épreuve : l'enclos contre un mur")
A = x * (40 - 2 * x)
V.cle(Q["x1"], [True, False, False, False])
V.ok(sp.solveset(sp.Gt(40 - 2 * x, 0), x, R) == sp.Interval.open(-sp.oo, 20), "x1 : côté parallèle > 0 ⟺ x < 20")
cands = [-2 * (x - 10) ** 2 + 200, -2 * (x + 10) ** 2 + 200, 2 * (x - 10) ** 2 + 200, -2 * (x - 10) ** 2 - 200]
V.cle(Q["x2"], [sp.expand(c - A) == 0 for c in cands])
al, be, a = sommet(A)
V.ok((al, be) == (10, 200) and POINTS["x2"]["S"] == (10, 200), "x2 : sommet (10 ; 200) ; figure")
V.saisies(Q["x3"], be, 0)
V.ok(POINTS["x3"] == {"x": 10, "aire": 200} and A.subs(x, 20) == 0 and (x * (40 - x)).subs(x, 20) == 400, "x3 : figure ; distracteur 400")
s4 = sp.solveset(A - 150, x, R)
V.ok(set(s4) == {5, 15} and POINTS["x4"]["x"] == [5, 15] and delta(x ** 2 - 20 * x + 75) == 100, "x4 : solutions 5 et 15, Δ = 100")
V.ok(sp.expand(-(A - 150) / 2 - (x ** 2 - 20 * x + 75)) == 0, "x4 : A = 150 ⟺ x² − 20x + 75 = 0")
V.cle(Q["x4"], [True, set(s4) == {5, 15}, all(u < 10 for u in s4 if 0 < u < 20) and len(s4) == 1, 40 - 2 * 15 == 10,
                len(s4) == 0])
s5 = sp.solveset(sp.Ge(A, 168), x, sp.Interval.open(0, 20))
cands = [sp.Interval(6, 14), sp.Union(sp.Interval.Lopen(0, 6), sp.Interval.Ropen(14, 20)), sp.Interval.open(6, 14), sp.Interval(4, 16)]
V.cle(Q["x5"], [c == s5 for c in cands])
V.ok(delta(x ** 2 - 20 * x + 84) == 64 and POINTS["x5"]["bornes"] == (6, 14), "x5 : Δ = 64, bornes 6 et 14")
A48 = x * (48 - 2 * x)
al48, be48, _ = sommet(A48)
V.ok((al48, be48) == (12, 288) and POINTS["x6"] == {"max40": 200, "max48": 288}, "x6 : maximum 288 en 12 ; figure")
V.saisies(Q["x6"], be48 - be, 0)
AL = x * (L - 2 * x)
alL, beL, aL = sommet(AL)
V.vf(Q["x7"], sp.simplify(alL - L / 4) == 0 and aL < 0 and sp.simplify((L - 2 * alL) - 2 * alL) == 0)
V.ok(sp.simplify(beL - L ** 2 / 8) == 0, "x7 : aire maximale L²/8 (200 pour 40, 288 pour 48)")

V.fin()
