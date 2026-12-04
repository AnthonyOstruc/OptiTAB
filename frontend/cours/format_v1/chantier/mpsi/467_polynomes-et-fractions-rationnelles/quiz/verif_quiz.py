# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Polynômes et fractions rationnelles » (MPSI, notion 467).

Tout est recalculé par sympy : divisions euclidiennes (div, rem), racines exactes et multiplicités (roots),
racines numériques (all_roots), PGCD (gcd), factorisations sur ℚ, ℚ(√2) et ℚ(i, √2), interpolation
(interpolate), formes irréductibles (cancel) et décompositions en éléments simples (apart) ; les énoncés, choix,
paires et étapes sont relus et transformés en polynômes ; valeurs des figures relues dans POINTS ; données
absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
X = sp.Symbol("X")
TR = standard_transformations + (implicit_multiplication_application, convert_xor)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def lire_p(t):
    """« $\\dfrac{X^3 + 2}{X^2 + 1}$ » ou « $(X - 1)^3$ » → expression sympy en X."""
    t = t.strip().strip("$").replace("\\dfrac", "\\frac").replace("\\mathrm{i}", "I").replace("\\left", "")
    t = t.replace("\\right", "").replace("−", "-")
    while "\\frac{" in t:
        i = t.index("\\frac{")
        j, n = i + 6, 1
        while n:
            n += {"{": 1, "}": -1}.get(t[j], 0)
            j += 1
        k, n = j + 1, 1
        while n:
            n += {"{": 1, "}": -1}.get(t[k], 0)
            k += 1
        t = t[:i] + "((" + t[i + 6:j - 1] + ")/(" + t[j + 1:k - 1] + "))" + t[k:]
    return parse_expr(t, local_dict={"X": X, "I": sp.I}, transformations=TR)


def pl(c):
    """Liste de coefficients (degré décroissant) → polynôme sympy."""
    n = len(c) - 1
    return sp.expand(sum(sp.Rational(Fr(a).numerator, Fr(a).denominator) * X ** (n - i) for i, a in enumerate(c)))


def unitaire(p):
    p = sp.Poly(p, X)
    return sp.expand(p.as_expr() / p.LC())


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                  r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction)|"
                  r"\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang.search(q["explication"] + q["enonce"])],
     "aucun choix ni élément d'association cité par son rang (ils sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_468.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_406.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
P9 = V.QUIZ["parties"]
V.ok(len(P9) == 9 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P9)) and "## X." not in cours,
     "parties = titres du cours (I à IX)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P9[0:3], P9[3:6], P9[6:9]], "les trois quiz se partagent les neuf parties (3 + 3 + 3)")
V.ok([bl["duree"] for bl in QZ] == [9, 9, 9], "durées : 9 min par quiz (trois parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == [P9[i] for i in (0, 2, 3, 4, 5, 6, 7, 8)],
     "l'épreuve porte sur huit parties (toutes sauf « Divisibilité et division euclidienne », déjà au quiz 1 et utilisée en x8)")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    "2X^3 - X + 4", "-2X^3 + 5X^2", "X^4 + 7", "2X^3 - 6X^2 + X + 5", "X^3 + 4", "3X^4 - X + 6", "X^3 - 2X^2 + 4",
    "X^2 + 3X + 2", "X^8 - 1", "X^3 - 2X^2 + X - 2", "X^3 + 2X^2 + X + 2", "X^4 + 64", "1 + 2\\mathrm{i}",
    "X^2 - 2X + 5", "X^2 + 2X + 3", "P(0) = 2", "P(2) = 6", "\\frac{X^2 - 9}{X^2 - 5X + 6}",
    "\\frac{3X^2 + 4}{(X - 1)(X + 2)(X - 2)}", "\\frac{X^3 + 2}{X^2 + 1}", "\\frac{2X^2 + 1}{X^2 - 3}",
    "\\frac{X + 5}{X^2 + 4}", "\\frac{X^4 + 1}{X^2 + X}", "(X - 2)^3(X + 1)", "\\frac{1}{X^2(X + 1)}",
    "\\frac{1}{X^3 + X}", "\\frac{1}{(x - 1)^2}", "X^4 - 2X^3 + 2X^2 - 2X + 1", "3X^2 - 4X + 1", "\\frac{X^2 - 1}{P}",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["X^4 + 4", "X^6 - 1", "X^3 - X^2 + X - 1", "X^3 + X^2 + X + 1", "\\frac{X^2 - 4}{X^2 + X - 6}"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "données relevées dans les sources (X⁴ + 4, X⁶ − 1, (X ∓ 1)(X² + 1) développés, (X² − 4)/(X² + X − 6)) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : anneau, division euclidienne, racines")
P1, Q1 = 2 * X ** 3 - X + 4, -2 * X ** 3 + 5 * X ** 2
dS, dP = sp.degree(P1 + Q1, X), sp.degree(sp.expand(P1 * Q1), X)
V.cle(Q["a1"], [(dS, dP) == (2, 6), (dS, dP) == (3, 6), (dS, dP) == (3, 9), (dS, dP) == (2, 9)])
V.ok(POINTS["a1"] == ([5, -1, 4], 6, -4) and pl(POINTS["a1"][0]) == sp.expand(P1 + Q1)
     and sp.Poly(P1 * Q1, X).LC() == -4, "a1 : P + Q = 5X² − X + 4, deg PQ = 6, coefficient dominant −4 ; tableau")
qa2, ra2 = sp.div(X ** 4 + 7, X ** 2 + 2, X)
V.vf(Q["a2"], ra2 == 11)
V.ok(qa2 == X ** 2 - 2 and pl(POINTS["a2"][0]) == qa2 and pl(POINTS["a2"][1]) == ra2, "a2 : quotient X² − 2, reste 11 ; division posée")
Pa3 = 2 * X ** 3 - 6 * X ** 2 + X + 5
num3 = sum(complex(r) ** 2 for r in sp.Poly(Pa3, X).all_roots())
s1, s2 = sp.Rational(6, 2), sp.Rational(1, 2)
V.saisies(Q["a3"], s1 ** 2 - 2 * s2, 0)
V.ok(abs(num3 - 8) < 1e-9 and POINTS["a3"] == (3, Fr(1, 2), 8) and 6 ** 2 - 2 * 1 == 34,
     "a3 : σ₁ = 3, σ₂ = 1/2, Σxᵢ² = 8 (recalculé sur les racines numériques) ; 34 si l'on oublie de diviser par 2")
ga4 = [lire_p(g) for g in Q["a4"]["gauche"]]
da4 = [lire_p(d) for d in Q["a4"]["droite"]]
restes = [sp.rem(X ** 3 + 4, g, X) for g in ga4]
V.ok([sp.expand(r - d) for r, d in zip(restes, da4)] == [0] * 4 and len(set(restes)) == 4
     and [pl(r) for r in POINTS["a4"]] == restes, "a4 : restes 12, 4, −X + 4, X + 4 (paires relues dans l'ordre, distincts) ; tableau")
ex25 = sp.expand((X - 2) * (X - 5) * (X + 7) * X)
v0 = sp.rem(ex25, (X - 2) * (X - 5), X) == 0
v1 = len(sp.roots(X ** 3, X)) == 3
v2 = sp.interpolate([(k, 0) for k in range(5)], X) == 0
prod3 = 1
for r in sp.Poly(3 * X ** 4 - X + 6, X).all_roots():
    prod3 *= complex(r)
v3 = abs(prod3 - (-2)) < 1e-9
rc = [complex(r) for r in sp.Poly(X ** 3 - 2 * X ** 2 + 4, X).all_roots()]
v4 = all(abs(z) <= 5 for z in rc)
V.cle(Q["a5"], [v0, v1, v2, v3, v4])
V.ok(abs(prod3 - 2) < 1e-9 and sp.roots(X ** 3, X) == {0: 3}
     and sorted((round(z.real, 3), round(z.imag, 3)) for z in rc) == sorted(POINTS["a5"][1]) and POINTS["a5"][0] == 4
     and abs(min(rc, key=lambda z: abs(z.imag)).real + 1.13) < 0.005 and abs(abs(rc[1]) - 1.88) < 0.005,
     "a5 : produit des racines 2 ; X³ a la seule racine 0, triple ; racines −1,13 et module 1,88 (schéma)")

# ================================================================ quiz 2
V.titre("Quiz 2 : dérivation, arithmétique, irréductibles")
Pb1 = sp.expand(2 * (X - 1) ** 2 + (X - 1) ** 3)
ders = [Pb1.subs(X, 1), sp.diff(Pb1, X).subs(X, 1), sp.diff(Pb1, X, 2).subs(X, 1)]
m1 = sp.roots(Pb1, X)[1]
V.cle(Q["b1"], [m1 == 2, m1 == 1, m1 == 3, m1 >= 3])
V.ok(ders == [0, 0, 4] and sp.roots(sp.expand(2 * (X - 1) ** 2), X) == {1: 2} and POINTS["b1"] == [0, 0, 4],
     "b1 : exemple P = 2(X − 1)² + (X − 1)³ : P(1) = P'(1) = 0, P''(1) = 4, racine double ; tableau")
g2 = sp.gcd(X ** 3 + 1, X ** 2 + 3 * X + 2)
V.vf(Q["b2"], g2 == 1)
V.ok(g2 == X + 1 and [pl(c) for c in POINTS["b2"]] == [X ** 3 + 1, X ** 2 + 3 * X + 2, X + 1], "b2 : PGCD X + 1 ; tableau")
fl = sp.factor_list(X ** 8 - 1, X, extension=sp.sqrt(2))[1]
nb = len(fl)
quad = [f for f, _ in fl if sp.degree(f, X) == 2]
V.saisies(Q["b3"], nb, 0)
V.ok(nb == 5 and all(m == 1 for _, m in fl) and all(sp.discriminant(f, X) < 0 for f in quad) and len(quad) == 3
     and sp.factor_list(X ** 8 - 1, X, extension=[sp.sqrt(2), sp.I])[1].__len__() == 8
     and POINTS["b3"][0] == 5 and POINTS["b3"][1] == [1.0] + [0.0] * 7 + [-1.0],
     "b3 : 5 facteurs réels (3 trinômes de discriminant négatif), 8 dans ℂ[X] ; produit des facteurs du schéma = X⁸ − 1")
Pb4, Qb4 = X ** 3 - 2 * X ** 2 + X - 2, X ** 3 + 2 * X ** 2 + X + 2
q1, R1 = sp.div(Pb4, Qb4, X)
q2, R2 = sp.div(Qb4, R1, X)
V.ok(q1 == 1 and R1 == -4 * X ** 2 - 4 and q2 == -X / 4 - sp.Rational(1, 2) and R2 == 0 and sp.gcd(Pb4, Qb4) == X ** 2 + 1
     and [q_.split()[0] for q_ in Q["b4"]["etapes"]] == ["$P", "$Q", "Le", "On"]
     and "R_1 = -4X^2 - 4" in Q["b4"]["etapes"][0] and "X^2 + 1" in Q["b4"]["etapes"][3]
     and [pl(c) for c in POINTS["b4"]] == [q1, R1, q2, R2, X ** 2 + 1],
     "b4 : P = Q + (−4X² − 4), Q = (−X/4 − 1/2)R₁, PGCD X² + 1 ; étapes dans l'ordre ; tableau")
impairs = [X ** 3 + X + 1, X ** 5 - 3 * X ** 2 + 7, -2 * X ** 7 + X ** 4 - 9]
w0 = all(len(sp.real_roots(p)) >= 1 for p in impairs)
w1 = sp.expand((X - 1 - 2 * sp.I) * (X - 1 + 2 * sp.I)) == X ** 2 - 2 * X + 5
f64 = sp.factor_list(X ** 4 + 64, X)[1]
w2 = len(f64) == 1 and f64[0][1] == 1
f23 = sp.factor_list(X ** 2 + 2 * X + 3, X, extension=[sp.I, sp.sqrt(2)])[1]
w3 = len(f23) == 1
w4 = (sp.gcd(X ** 2 + 1, X - 1) == 1 and not set(sp.roots(X ** 2 + 1, X)) & set(sp.roots(X - 1, X))
      and sp.gcd(X ** 2 + 1, X ** 3 + X) != 1 and set(sp.roots(X ** 2 + 1, X)) & set(sp.roots(X ** 3 + X, X)))
V.cle(Q["b5"], [w0, w1, w2, w3, bool(w4)])
V.ok(sp.expand((X ** 2 - 4 * X + 8) * (X ** 2 + 4 * X + 8)) == X ** 4 + 64 and pl(POINTS["b5"]) == X ** 4 + 64
     and sp.roots(X ** 4 + 64, X) == {2 + 2 * sp.I: 1, 2 - 2 * sp.I: 1, -2 + 2 * sp.I: 1, -2 - 2 * sp.I: 1},
     "b5 : X⁴ + 64 = (X² − 4X + 8)(X² + 4X + 8), racines ±2 ± 2i (schéma) ; X² + 2X + 3 scindé dans ℂ")

# ================================================================ quiz 3
V.titre("Quiz 3 : interpolation, fractions rationnelles, éléments simples")
L3 = sp.interpolate([(0, 2), (1, 3), (2, 6)], X)
ch1 = [lire_p(c) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [[c.subs(X, x) for x in (0, 1, 2)] == [2, 3, 6] and sp.degree(c, X) <= 2 for c in ch1])
V.ok(sp.expand(L3 - X ** 2 - 2) == 0 and POINTS["c1"] == ([2, 3, 6], [2, 3, 4]),
     "c1 : polynôme interpolateur X² + 2 ; X + 2 vaut 4 en 2 (schéma)")
F2 = (X ** 2 - 9) / (X ** 2 - 5 * X + 6)
F2c = sp.cancel(F2)
poles2 = set(sp.roots(sp.denom(F2c), X))
V.vf(Q["c2"], poles2 == {2, 3})
V.ok(poles2 == {2} and set(sp.roots(sp.numer(F2c), X)) == {-3}
     and [pl(c) for c in POINTS["c2"]] == [X ** 2 - 9, X ** 2 - 5 * X + 6], "c2 : forme irréductible (X + 3)/(X − 2) ; pôle 2, zéro −3")
F3 = (3 * X ** 2 + 4) / ((X - 1) * (X + 2) * (X - 2))
res3 = {p_: sp.cancel((X - p_) * F3).subs(X, p_) for p_ in (2, 1, -2)}
V.saisies(Q["c3"], res3[2], 0)
ap3 = sp.apart(F3, X)
V.ok(sp.simplify(ap3 - sum(c / (X - p_) for p_, c in res3.items())) == 0 and res3[1] == sp.Rational(-7, 3)
     and res3[-2] == sp.Rational(4, 3) and sp.limit(X * F3, X, sp.oo) == sum(res3.values()) == 3
     and POINTS["c3"] == ([4, Fr(-7, 3), Fr(4, 3)], 3), "c3 : coefficients 4, −7/3, 4/3 (apart), somme 3 = lim xF(x) ; tableau")
ga4c = [lire_p(g) for g in Q["c4"]["gauche"]]
da4c = [lire_p(d) for d in Q["c4"]["droite"]]
ents = [sp.div(sp.numer(g), sp.denom(g), X)[0] for g in ga4c]
V.ok([sp.expand(e_ - d) for e_, d in zip(ents, da4c)] == [0] * 4 and len(set(ents)) == 4
     and [(pl(q), pl(r)) for q, r in POINTS["c4"]] == [sp.div(sp.numer(g), sp.denom(g), X) for g in ga4c],
     "c4 : parties entières X, 2, 0, X² − X + 1 (paires relues dans l'ordre) ; tableau des quotients et restes")
Pc5 = (X - 2) ** 3 * (X + 1)
u0 = all(sp.cancel((X - p_) * F3).subs(X, p_) == (3 * X ** 2 + 4).subs(X, p_) / sp.diff((X - 1) * (X + 2) * (X - 2), X).subs(X, p_)
         for p_ in (2, 1, -2))
u1 = sp.simplify(sp.apart(sp.diff(Pc5, X) / Pc5, X) - (3 / (X - 2) + 1 / (X + 1))) == 0
ap5 = sp.apart(1 / (X ** 2 * (X + 1)), X)
u2 = sp.simplify(ap5 - (1 / X ** 2 + 1 / (X + 1))) == 0
u3 = sp.simplify(1 / (X ** 3 + X) - (1 / X - X / (X ** 2 + 1))) == 0
x_ = sp.Symbol("x")
u4 = sp.simplify(sp.diff(sp.log((x_ - 1) ** 2), x_) - 1 / (x_ - 1) ** 2) == 0
V.cle(Q["c5"], [u0, u1, u2, u3, u4])
V.ok(sp.simplify(ap5 - (1 / X ** 2 - 1 / X + 1 / (X + 1))) == 0 and sp.diff(-1 / (x_ - 1), x_) == 1 / (x_ - 1) ** 2
     and POINTS["c5"] == ([0, 0, 0, 0], [0, 0, 0]), "c5 : 1/(X²(X + 1)) = 1/X² − 1/X + 1/(X + 1) ; primitive −1/(x − 1) ; schéma")

# ================================================================ épreuve
V.titre("Épreuve : P = X⁴ − 2X³ + 2X² − 2X + 1")
P = X ** 4 - 2 * X ** 3 + 2 * X ** 2 - 2 * X + 1
V.ok(norm("P = X^4 - 2X^3 + 2X^2 - 2X + 1") in norm(EXO["contexte"]), "contexte : le polynôme P de l'énoncé est celui des calculs")
V.cle(Q["x1"], [P.subs(X, lire_p(c)) == 0 for c in Q["x1"]["choix"]])
V.ok(POINTS["x1"] == ([[1, -1, 1, -1, 0], [1, -3, 5, -7, 8], [1, 0, 2, 2, 5]], 1)
     and [P.subs(X, c) for c in (1, -1, 2, 0)] == [0, 8, 5, 1] and sp.quo(P, X - 1, X) == X ** 3 - X ** 2 + X - 1,
     "x1 : tableau de Horner (P(1) = 0, P(−1) = 8, P(2) = 5), quotient X³ − X² + X − 1")
dP = sp.diff(P, X)
V.vf(Q["x2"], P.subs(X, 1) == 0 and dP.subs(X, 1) == 0)
V.ok(sp.diff(P, X, 2).subs(X, 1) == 4 and sp.roots(P, X)[1] == 2 and POINTS["x2"] == (0, 0, 4),
     "x2 : P(1) = P'(1) = 0, P''(1) = 4 : racine exactement double ; courbe")
D3 = sp.expand(P.subs(X, X ** 2) - P ** 2)
V.saisies(Q["x3"], sp.degree(D3, X), 0)
V.ok(sp.Poly(D3, X).LC() == 4 and POINTS["x3"] == ([1, 0, -2], [1, -4, 8], 7)
     and sp.Poly(sp.expand(P ** 2), X).all_coeffs()[:3] == [1, -4, 8], "x3 : P(X²) − P² = 4X⁷ + … ; tableau des termes dominants")
V.ok(sp.expand((X - 1) ** 2 * (X ** 2 + 1) - P) == 0 and sp.expand((X - 1) ** 2 * (X - sp.I) * (X + sp.I) - P) == 0
     and sp.discriminant(X ** 2 + 1, X) == -4 and [q_.split()[0] for q_ in Q["x4"]["etapes"]] == ["$P(1)", "Division", "$X^2", "Dans"]
     and pl(POINTS["x4"][0]) == P and POINTS["x4"][1] == 4,
     "x4 : P = (X − 1)²(X² + 1) = (X − 1)²(X − i)(X + i), discriminant −4 ; étapes dans l'ordre ; schéma")
gx5 = [dP if g == "$P'$" else lire_p(g) for g in Q["x5"]["gauche"]]
dx5 = [lire_p(d) for d in Q["x5"]["droite"]]
pg = [unitaire(sp.gcd(P, g)) for g in gx5]
V.ok([sp.expand(a - b) for a, b in zip(pg, dx5)] == [0] * 4 and len({sp.expand(d) for d in dx5}) == 4
     and [pl(c) for c in POINTS["x5"][0]] == [sp.expand(p_) for p_ in pg]
     and sp.expand(pl(POINTS["x5"][1]) - dP) == 0 and sp.expand(2 * (X - 1) * (2 * X ** 2 - X + 1) - dP) == 0,
     "x5 : PGCD X − 1, X² + 1, 1, (X − 1)² (paires relues dans l'ordre) ; P' = 2(X − 1)(2X² − X + 1)")
rx6 = sp.roots(P, X)
somme6 = sp.nsimplify(sp.simplify(sum(m / (2 - z) for z, m in rx6.items())))
V.saisies(Q["x6"], somme6)
V.ok(somme6 == sp.Rational(14, 5) == dP.subs(X, 2) / P.subs(X, 2) and rx6 == {1: 2, sp.I: 1, -sp.I: 1}
     and 1 + sp.Rational(4, 5) == sp.Rational(9, 5) and POINTS["x6"] == ((2.8, 0.0), 14, 5),
     "x6 : Σ 1/(2 − z) = P'(2)/P(2) = 14/5 ; 9/5 si la racine double compte une fois ; tableau")
F7 = (X ** 2 - 1) / P
F7c = sp.cancel(F7)
ch7 = Q["x7"]["choix"]
y0 = sp.simplify(F7c - lire_p("\\dfrac{X + 1}{(X - 1)(X^2 + 1)}")) == 0 and sp.gcd(sp.numer(F7c), sp.denom(F7c)) == 1
y1 = sp.roots(sp.denom(F7c), X).get(1, 0) == 2
y2 = F7c.subs(X, -1) == 0
y3 = sp.degree(sp.numer(F7c), X) - sp.degree(sp.denom(F7c), X) == -2
E5 = sp.div(X ** 5, P, X)[0]
y4 = sp.expand(E5 - (X - 2)) == 0
V.cle(Q["x7"], [y0, y1, y2, y3, y4])
V.ok(E5 == X + 2 and sp.div(X ** 5, P, X)[1] == 2 * X ** 3 - 2 * X ** 2 + 3 * X - 2 and "X + 1}{(X - 1)(X^2 + 1)}" in ch7[0]
     and pl(POINTS["x7"][0][0]) == E5 and pl(POINTS["x7"][1]) == P,
     "x7 : F = (X + 1)/((X − 1)(X² + 1)), pôle 1 simple, zéro −1, degré −2 ; partie entière de X⁵/P : X + 2")
Rx8 = sp.rem(P, X * (X - 1) * (X - 2), X)
V.cle(Q["x8"], [sp.expand(lire_p(c) - Rx8) == 0 for c in Q["x8"]["choix"]])
V.ok(Rx8 == sp.interpolate([(0, 1), (1, 0), (2, 5)], X) and sp.expand(P - Rx8 - X * (X - 1) * (X - 2) * (X + 1)) == 0
     and all(lire_p(c).subs(X, 0) == 1 and lire_p(c).subs(X, 1) == 0 for c in Q["x8"]["choix"])
     and pl(POINTS["x8"][1]) == Rx8 and POINTS["x8"][2] == POINTS["x8"][3] == [1, 0, 5],
     "x8 : reste 3X² − 4X + 1 = polynôme de Lagrange en 0, 1, 2 ; P − R = X(X − 1)(X − 2)(X + 1) ; les autres trinômes ne valent pas 5 en 2")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
