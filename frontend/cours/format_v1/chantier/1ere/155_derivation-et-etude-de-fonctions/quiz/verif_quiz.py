# -*- coding: utf-8 -*-
"""Vérifications du quiz « Dérivation, variations et courbes représentatives » (notion 155).

Toutes les réponses refaites par le calcul formel (sympy) : tangente et nombre dérivé, taux de variation et
limite, lecture graphique, dérivées usuelles, produit et quotient, signe de la dérivée et extremums, minimum
sur un intervalle, parité, approximation affine, boîte de volume maximal, lecture de la courbe de f′,
minimum de x² + 16/x ; épreuve des trottinettes (dérivée, variations, maximum, B′(4), tangente,
approximation, seuil de rentabilité). Distracteurs reproduits, figures relues (POINTS = calcul), énoncés
sans vert, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
h = sp.Symbol("h")
R = sp.S.Reals
d = sp.diff


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


def tex(s):
    """Valeur d'un choix numérique écrit en LaTeX ($4{,}96$, $-\\dfrac{1}{2}$…)."""
    s = s.strip("$").replace("{,}", ".").replace("\\dfrac{", "(").replace("}{", ")/(").replace("}", ")")
    return sp.sympify(s, rational=True)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_155.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_72.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V", "VI", "VII"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("-3x + 4", "x^2 - 7x + 8", "2x^2 - x", "0{,}25x^2", "x^6", "1}{x^3}", "x^2(x + 3)", "(3x - 2)(x^2 + 1)",
            "{2x + 1}{x - 3}", "x^3 - 12x", "x^3 - 6x$", "3{,}02", "plaque", "x(12 - 2x)", "(x + 1)(x - 3)", "16}{x}",
            "trottinette", "15x^2", "48x", "24x - 122"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "coteV", "tanV", "borneF", "\\sol{")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
avec = [q["id"] for q in V.QUESTIONS if q.get("figure_corrige")]
V.ok(len(avec) >= 13, f"schémas dans {len(avec)} corrigés (sans schéma : calculs purs a4, b1, b2, b3, c2, x1, x3, x4, x6)")
V.ok(all(q.get("figure") for q in V.QUESTIONS if "(figure)" in q["enonce"]), "énoncés qui citent une figure : figure fournie")

# ================================================================ quiz 1
V.titre("Quiz 1 : nombre dérivé, tangente, dérivées usuelles")
f2_a1, m_a1 = -3 * 2 + 4, -3
V.vf(Q["a1"], f2_a1 == -3)
g1 = x ** 2 - 7 * x + 8
V.ok(g1.subs(x, 2) == f2_a1 and d(g1, x).subs(x, 2) == m_a1 and POINTS["a1"] == {"f2": -2, "pente": -3},
     "a1 : courbe d'exemple tangente à y = −3x + 4 en 2 ; figure")

f = 2 * x ** 2 - x
taux = sp.simplify((f.subs(x, 2 + h) - f.subs(x, 2)) / h)
V.ok(sp.expand(taux - (7 + 2 * h)) == 0 and sp.limit(taux, h, 0) == 7 == d(f, x).subs(x, 2), "a2 : taux 7 + 2h, f′(2) = 7")
V.saisies(Q["a2"], 7 + 2 * h, var=h)
V.ok(POINTS["a2"]["A"] == (2, 6) and POINTS["a2"]["M"] == (3, 15) and 15 - 6 == taux.subs(h, 1),
     "a2 : figure A(2 ; 6), M(3 ; 15), sécante de pente 9")
V.ok("droite(-12, 9" in (Path(FM.__file__).read_text(encoding="utf-8")) and 9 * 2 - 12 == 6 and 9 * 3 - 12 == 15
     and 7 * 2 - 8 == 6, "a2 : sécante y = 9x − 12 par A et M, tangente y = 7x − 8 par A")

g3 = -sp.Rational(1, 4) * x ** 2 + sp.Rational(1, 2) * x + 3
p3 = d(g3, x).subs(x, 2)
V.ok(g3.subs(x, 2) == 3 and p3 == sp.Rational(-1, 2), "a3 : A(2 ; 3), f′(2) = −1/2")
T3 = p3 * (x - 2) + 3
V.ok(T3.subs(x, 0) == 4 and T3.subs(x, 4) == 2 and T3.subs(x, 6) == 1, "a3 : tangente par (0 ; 4), (4 ; 2), (6 ; 1) (nœuds)")
V.cle(Q["a3"], [tex(c) == p3 for c in Q["a3"]["choix"]])
V.ok([tex(c) for c in Q["a3"]["choix"][1:]] == [1 / p3, g3.subs(x, 2), T3.subs(x, 0)], "a3 : distracteurs 1/pente, f(2), ordonnée à l'origine")
V.ok(POINTS["a3"]["A"] == (2, 3) and POINTS["a3"]["pente"] == -0.5, "a3 : figure")

V.cle(Q["a4"], [sp.simplify(d(x ** 6, x) - 6 * x ** 5) == 0,
                sp.simplify(d(1 / x, x) - 1 / x ** 2) == 0,
                sp.simplify(d(sp.sqrt(x), x) - 1 / (2 * sp.sqrt(x))) == 0,
                sp.simplify(d(1 / x ** 3, x) + 3 / x ** 4) == 0,
                sp.simplify(d(x ** 2 + 7, x) - (2 * x + 7)) == 0])

f5 = sp.sqrt(x)
T5 = d(f5, x).subs(x, 4) * (x - 4) + f5.subs(x, 4)
V.ok(sp.expand(T5 - (x / 4 + 1)) == 0, "a5 : T : y = x/4 + 1")
V.saisies(Q["a5"], T5)
V.ok(POINTS["a5"]["A"] == (4, 2) and POINTS["a5"]["pente"] == 0.25, "a5 : figure")

# ================================================================ quiz 2
V.titre("Quiz 2 : règles de calcul, dérivée et variations")
fb1 = x ** 2 * (x + 3)
V.vf(Q["b1"], sp.expand(d(fb1, x) - 2 * x) == 0)
V.ok(sp.expand(d(fb1, x) - (3 * x ** 2 + 6 * x)) == 0, "b1 : f′(x) = 3x² + 6x")

fb2 = (3 * x - 2) * (x ** 2 + 1)
V.ok(sp.expand(d(fb2, x) - (9 * x ** 2 - 4 * x + 3)) == 0, "b2 : f′(x) = 9x² − 4x + 3")
V.saisies(Q["b2"], d(fb2, x))
V.ok(sp.expand(d(3 * x - 2, x) * d(x ** 2 + 1, x) - 6 * x) == 0, "b2 : distracteur u′v′ = 6x")

fb3 = (2 * x + 1) / (x - 3)
cands = [-7 / (x - 3) ** 2, 7 / (x - 3) ** 2, sp.Integer(2), -5 / (x - 3) ** 2]
V.cle(Q["b3"], [sp.simplify(c - d(fb3, x)) == 0 for c in cands])
V.ok(sp.expand((2 * x + 1) - 2 * (x - 3)) == 7 and sp.expand(2 * (x - 3) - (2 * x - 1)) == -5, "b3 : distracteurs +7 et −5")

fps = [-2 * (x - 2), 3 * (x - 2), 3 * (x - 2) ** 2, -(x - 2) ** 2 - 1]


def nature(fp_):
    g, dr = fp_.subs(x, sp.Rational(19, 10)), fp_.subs(x, sp.Rational(21, 10))
    if fp_.subs(x, 2) == 0 and g > 0 > dr:
        return "max"
    if fp_.subs(x, 2) == 0 and g < 0 < dr:
        return "min"
    if sp.solveset(sp.Lt(fp_, 0), x, R) == sp.EmptySet:
        return "croissante"
    if sp.solveset(sp.Ge(fp_, 0), x, R) == sp.EmptySet:
        return "decroissante"
    return "?"


V.ok([nature(p) for p in fps] == ["max", "min", "croissante", "decroissante"], "b4 : appariement recalculé")
V.ok(all(sp.simplify(d(gf(x), x) - p) == 0 for (gf, *_), p in zip(FM.B4, [-2 * (x - 2), 3 * (x - 2), 3 * (x - 2) ** 2, -(x - 2) ** 2 - 1])),
     "b4 : les 4 courbes de la figure ont bien ces dérivées")

fb5 = x ** 3 - 12 * x + 5
crit = [c for c in sp.solveset(d(fb5, x), x, R) if 0 <= c <= 4]
mini = min([fb5.subs(x, c) for c in crit] + [fb5.subs(x, 0), fb5.subs(x, 4)])
V.ok(crit == [2] and mini == -11, "b5 : point critique 2, minimum −11")
V.saisies(Q["b5"], mini, 0)
V.ok(POINTS["b5"]["min"] == (2, -11) and POINTS["b5"]["bords"] == (5, 21) and (2 ** 3 - 24) == -16, "b5 : figure ; distracteur −16")

# ================================================================ quiz 3
V.titre("Quiz 3 : parité, approximation, optimisation")
fc1 = x ** 3 - 6 * x
V.vf(Q["c1"], sp.expand(fc1.subs(x, -x) + fc1) == 0)
V.ok(POINTS["c1"]["pts"] == [(2, -4), (-2, 4)], "c1 : figure (2 ; −4) et (−2 ; 4)")

approx = 5 + (-2) * sp.Rational(2, 100)
V.cle(Q["c2"], [tex(c) == approx for c in Q["c2"]["choix"]])
V.ok([tex(c) for c in Q["c2"]["choix"][1:]] == [5 + 2 * sp.Rational(2, 100), 5 - sp.Rational(2, 100), 5 - 2 * sp.Rational(2, 10)],
     "c2 : distracteurs signe, sans f′(3), h = 0,2")

Vb = x * (12 - 2 * x) ** 2
V.ok(sp.expand(d(Vb, x) - 12 * (x - 2) * (x - 6)) == 0 and Vb.subs(x, 2) == 128 and Vb.subs(x, 6) == 0, "c3 : V′ = 12(x − 2)(x − 6), V(2) = 128, V(6) = 0")
V.ok(sp.solveset(sp.Gt(d(Vb, x), 0), x, sp.Interval.open(0, 6)) == sp.Interval.open(0, 2), "c3 : V′ > 0 exactement sur ]0 ; 2[")
V.ok(sp.solveset(sp.Gt(12 - 2 * x, 0), x, sp.Interval.open(0, sp.oo)) == sp.Interval.open(0, 6), "c3 : 0 < x < 6")
V.ok(POINTS["c3"] == {"x": 2, "V": 128}, "c3 : figure")

fp = (x + 1) * (x - 3) / 2
V.ok(sp.solveset(fp, x, R) == sp.FiniteSet(-1, 3) and fp.subs(x, 1) == -2, "c4 : f′ s'annule en −1 et 3, f′(1) = −2")
neg = sp.solveset(sp.Lt(fp, 0), x, R)
V.cle(Q["c4"], [neg == sp.EmptySet,
                fp.subs(x, -1.1) > 0 > fp.subs(x, -0.9),
                fp.subs(x, 0.9) < 0 < fp.subs(x, 1.1),
                neg == sp.Interval.open(-1, 3),
                fp.subs(x, 2.9) < 0 < fp.subs(x, 3.1)])
V.ok(POINTS["c4"]["racines"] == (-1, 3) and POINTS["c4"]["fp1"] == -2, "c4 : figure")

gc5 = x ** 2 + 16 / x
crit5 = [c for c in sp.solveset(d(gc5, x), x, R) if c > 0]
V.ok(crit5 == [2] and gc5.subs(x, 2) == 12 and d(gc5, x).subs(x, 1) < 0 < d(gc5, x).subs(x, 3), "c5 : minimum 12 en 2")
V.saisies(Q["c5"], 12, 0)
V.ok(gc5.subs(x, 1) == 17 and gc5.subs(x, 4) == 20, "c5 : distracteurs g(1) = 17, g(4) = 20")
V.ok(POINTS["c5"]["min"] == (2, 12), "c5 : figure")

# ================================================================ épreuve
V.titre("Épreuve : la location de trottinettes")
B = -x ** 3 + 15 * x ** 2 - 48 * x - 10
Bp = d(B, x)
cands = [-3 * x ** 2 + 30 * x - 48, -3 * x ** 2 + 30 * x - 58, -x ** 2 + 15 * x - 48, -3 * x ** 2 + 15 * x - 48]
V.cle(Q["x1"], [sp.expand(c - Bp) == 0 for c in cands])
V.ok(sp.expand(Bp + 3 * (x - 2) * (x - 8)) == 0, "x1 : B′(x) = −3(x − 2)(x − 8)")

I = sp.Interval(1, 12)
neg = sp.solveset(sp.Lt(Bp, 0), x, I)
pos = sp.solveset(sp.Gt(Bp, 0), x, I)
V.ok(neg == sp.Union(sp.Interval.Ropen(1, 2), sp.Interval.Lopen(8, 12)) and pos == sp.Interval.open(2, 8), "x2 : signe de B′ sur [1 ; 12]")
V.cle(Q["x2"], [sp.Interval.Ropen(1, 2).is_subset(neg), sp.Interval.open(2, 8).is_subset(pos),
                Bp.subs(x, 1.9) > 0 > Bp.subs(x, 2.1), sp.Interval.Lopen(8, 12).is_subset(neg),
                sp.Interval.Ropen(1, 2).is_subset(pos)])
V.ok(B.subs(x, 2) == -54 and B.subs(x, 8) == 54 and POINTS["x2"] == {"min": (2, -54), "max": (8, 54)}, "x2 : figure")

valeurs = {c: B.subs(x, c) for c in (1, 2, 8, 12)}
V.ok(max(valeurs.values()) == 54 and valeurs[1] == -44 and valeurs[12] == -154, "x3 : maximum 54 (B(1) = −44, B(12) = −154)")
V.saisies(Q["x3"], 54, 0)

V.ok(Bp.subs(x, 4) == 24 and (30 * 4 - 48) == 72 and B.subs(x, 4) == -26 and (144 + 120 - 48) == 216, "x4 : B′(4) = 24 ; distracteurs 72, −26, 216")
V.saisies(Q["x4"], 24, 0)

T = Bp.subs(x, 4) * (x - 4) + B.subs(x, 4)
V.ok(sp.expand(T - (24 * x - 122)) == 0, "x5 : T : y = 24x − 122")
V.saisies(Q["x5"], T)
V.ok(POINTS["x5"]["A"] == (4, -26) and POINTS["x5"]["pente"] == 24, "x5 : figure")

ap = T.subs(x, sp.Rational(41, 10))
V.cle(Q["x6"], [tex(c) == ap for c in Q["x6"]["choix"]])
V.ok(ap == sp.Rational(-236, 10) and B.subs(x, sp.Rational(41, 10)) == sp.Rational(-23571, 1000), "x6 : −23,6 ; exact −23,571")
V.ok([tex(c) for c in Q["x6"]["choix"][1:]] == [-26 - sp.Rational(24, 10), -26 - sp.Rational(1, 10), -26 + 24 * sp.Rational(41, 10)],
     "x6 : distracteurs signe, h seul, 24 × 4,1")

pos7 = sp.solveset(sp.Ge(B, 0), x, I)
r = 5 + 3 * sp.sqrt(3)
V.vf(Q["x7"], B.subs(x, 5) == 0 and pos7 == sp.Interval(5, r))
V.ok(sp.expand(B + (x - 5) * (x ** 2 - 10 * x - 2)) == 0 and proche(r, 10.196152422706632)
     and sp.N(100 * r) > 1019 and sp.N(100 * r) < 1020.5, "x7 : factorisation, 5 + 3√3 ≈ 10,2 (≈ 1 020 trottinettes)")
V.ok(proche(POINTS["x7"]["bornes"][0], 5) and proche(POINTS["x7"]["bornes"][1], r), "x7 : figure")
V.ok(all(proche(sp.N(B.subs(x, v)), 0) for v in (5, r)) and B.subs(x, 10) > 0 > B.subs(x, 11), "x7 : racines et signe autour")

V.fin()
