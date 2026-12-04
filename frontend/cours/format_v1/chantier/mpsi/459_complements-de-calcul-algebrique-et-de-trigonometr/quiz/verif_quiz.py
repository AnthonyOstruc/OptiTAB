# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Compléments de calcul algébrique et de trigonométrie » (MPSI, notion 459).

Les sommes sont recalculées avec sympy (formes closes) et en entiers sur de nombreux rangs ; les systèmes sont résolus
par sympy ; l'inéquation rationnelle et l'inéquation trigonométrique par sympy et par balayage fin ; les identités
trigonométriques par simplification symbolique ; les équations sur [0 ; 2π[ par solveset ; la majoration
|f(x) − f(y)| ≤ √2 |x − y| sur des milliers de couples ; valeurs des figures relues dans POINTS ; figures d'énoncé
sans vert ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
x, y, a, b, k, j, n = sp.symbols("x y a b k j n")
PI = sp.pi
I02 = sp.Interval.Ropen(0, 2 * PI)


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def ens_pi(t):
    """Ensemble de multiples de π écrit « $\\left\\{\\dfrac{\\pi}{4}, \\dfrac{5\\pi}{4}\\right\\}$ » (0, π acceptés)."""
    m = re.search(r"\\left\\\{(.*)\\right\\\}", t)
    morceaux = [c.strip() for c in m.group(1).split(", ")]
    res = set()
    for c in morceaux:
        if c == "0":
            res.add(sp.Integer(0))
            continue
        mm = re.fullmatch(r"\\dfrac\{(\d*)\\pi\}\{(\d+)\}", c)
        if mm:
            res.add(sp.Rational(int(mm.group(1) or 1), int(mm.group(2))) * PI)
        else:
            assert c == "\\pi", c
            res.add(PI)
    return res


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_460.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_398.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P4[0:1], P4[1:3], P4[3:4]], "les trois quiz se partagent les quatre parties (1 + 2 + 1)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + ",", ""), (BS + ";", ""), (BS + " ", ""), (BS + "displaystyle", "")):
        t = t.replace(p_, q_)
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["\\frac{1}{k + 2}", "13^n + 2^n", "(2x + 1)^5", "(4k - 1)", "\\sum_{k=1}^{n} 3^k", "\\binom{n}{k} 2^k",
           "\\ln\\frac{k}{k - 1}", "2^i", "x + 2y = 7", "3x - y = 7", "2x - 3y = 4", "-4x + 6y = 1", "2x - y + z = 5",
           "x + 2y - z = -3", "\\frac{x + 1}{x - 2} \\le 2", "\\lfloor x + 3 \\rfloor", "\\lfloor -3{,}2 \\rfloor",
           "|x - 4| \\le 1", "\\frac{23\\pi}{6}", "\\cos(\\pi - x) = \\cos x", "\\sin a = \\frac{1}{3}",
           "\\cos x = -\\frac{\\sqrt{3}}{2}", "\\sin x = -\\frac{\\sqrt{2}}{2}", "\\tan x = 1", "\\cos(2x) = -1",
           "\\left]0\\,;1\\right]", "f\\left(\\frac{\\pi}{4}\\right) = 0", "\\cos x - \\sin x",
           "\\sqrt{2}\\cos\\left(x + \\frac{\\pi}{4}\\right)", "\\sum_{k=0}^{42}", "\\frac{k\\pi}{4}"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok("\\sqrt{3}\\cos x + \\sin x" in exos and "\\sqrt{3}" not in EXO["contexte"] and "-\\frac{1}{2}" not in norm(Q["x5"]["enonce"]),
     "épreuve : fonction et seuil différents de l'exercice 5593 (√3 cos x + sin x, cos x ≥ −1/2)")

# ================================================================ quiz 1
V.titre("Quiz 1 : sommes et produits")
choix1 = []
for nn in range(0, 12):
    s0 = sum(sp.Rational(1, kk + 2) for kk in range(nn + 1))
    choix1.append((s0 == sum(sp.Rational(1, jj) for jj in range(2, nn + 3)), s0 == sum(sp.Rational(1, jj) for jj in range(2, nn + 1))))
c1a = Q["a1"]["choix"]
V.ok("sum_{j=2}^{n+2}" in c1a[0] and "sum_{j=0}^{n}" in c1a[1] and "sum_{j=2}^{n}" in c1a[2] and "sum_{j=-2}^{n-2}" in c1a[3],
     "a1 : bornes des quatre choix relues")
V.cle(Q["a1"], [all(v[0] for v in choix1), False, all(v[1] for v in choix1), False])
V.ok(POINTS["a1"] == [2, 3, 4], "a1 : schéma : j = k + 2 pour k = 0, 1, 2 ; les choix 2 et 4 contiennent 1/0")

V.vf(Q["a2"], all((13 ** m + 2 ** m) % 11 == 0 for m in range(1, 200)))
V.ok((13 + 2) % 11 == 4 and all((13 ** m - 2 ** m) % 11 == 0 for m in range(1, 200))
     and POINTS["a2"][0] == (1, 15, 4, 11, 0), "a2 : contre-exemple n = 1 (reste 4) ; 11 divise 13ⁿ − 2ⁿ ; schéma")

coef3 = sp.Poly(sp.expand((2 * x + 1) ** 5), x).coeff_monomial(x ** 3)
V.saisies(Q["a3"], coef3, 0)
V.ok(coef3 == 80 and POINTS["a3"] == [sp.Poly(sp.expand((2 * x + 1) ** 5), x).coeff_monomial(x ** i) for i in range(6)]
     and sum(POINTS["a3"]) == 243, "a3 : 80 ; coefficients du schéma ; somme 3⁵ = 243")

s4 = [sp.summation(4 * k - 1, (k, 1, n)), sp.summation(3 ** k, (k, 1, n)),
      None, None]
V.ok(sp.simplify(s4[0] - n * (2 * n + 1)) == 0 and sp.simplify(s4[1] - (3 ** (n + 1) - 3) / 2) == 0,
     "a4 : Σ(4k − 1) = n(2n + 1) et Σ3^k = (3^(n+1) − 3)/2 (sympy)")
V.ok(all(sum(math.comb(m, i) * 2 ** i for i in range(m + 1)) == 3 ** m for m in range(30))
     and all(abs(sum(math.log(i / (i - 1)) for i in range(2, m + 1)) - math.log(m)) < 1e-9 for m in range(2, 200)),
     "a4 : binôme (3ⁿ) et télescopage (ln n) sur de nombreux rangs")
g4, d4 = Q["a4"]["gauche"], Q["a4"]["droite"]
V.ok("(4k - 1)" in g4[0] and d4[0] == "$n(2n + 1)$" and "3^k" in g4[1] and "3^{n+1} - 3" in d4[1]
     and "binom{n}{k} 2^k" in g4[2] and d4[2] == "$3^n$" and "ln" in g4[3] and d4[3] == "$\\ln n$",
     "a4 : sommes et valeurs associées dans l'ordre")
V.ok(all(t[0] == m * (2 * m + 1) and t[1] == (3 ** (m + 1) - 3) // 2 and t[2] == 3 ** m and abs(t[3] - math.log(m)) < 1e-9
         for m, t in zip(range(2, 12), POINTS["a4"])), "a4 : valeurs numériques du schéma")


def a5_vals(m):
    r = range(1, m + 1)
    return [sum(1 for i in r for jj in r if i <= jj) == m * (m + 1) // 2,
            sum(i + jj for i in r for jj in r) == m * m * (m + 1),
            sum(1 for i in r for jj in r if i < jj) == m * (m + 1) // 2,
            sum(2 ** i for i in r for jj in r) == m * (2 ** (m + 1) - 2),
            sum(1 for i in range(m + 1) for jj in range(m + 1) if i <= jj) == m * (m + 1) // 2]


V.cle(Q["a5"], [all(a5_vals(m)[i] for m in range(1, 25)) for i in range(5)])
V.ok(POINTS["a5"] == (6, 4) and not vert(FIG["a5_enonce"]), "a5 : 6 couples i < j et 4 sur la diagonale (n = 4) ; énoncé sans vert")

# ================================================================ quiz 2
V.titre("Quiz 2 : systèmes et inégalités")
X_, Y_ = sp.symbols("X_ Y_")
s1 = sp.solve([X_ + 2 * Y_ - 7, 3 * X_ - Y_ - 7], [X_, Y_])
cands1 = [(3, 2), (2, 3), (1, 3), (2, -1)]
V.ok([c for c in Q["b1"]["choix"]] == [f"$({p}, {q})$" for p, q in cands1], "b1 : choix relus")
V.cle(Q["b1"], [s1 == {X_: p, Y_: q} for p, q in cands1])
V.ok(POINTS["b1"] == (3, 2) and (1 + 6 == 7) and (6 + 1 == 7), "b1 : (3, 2) ; (1, 3) et (2, −1) ne vérifient qu'une équation")

s2 = sp.linsolve([2 * X_ - 3 * Y_ - 4, -4 * X_ + 6 * Y_ - 1], [X_, Y_])
V.vf(Q["b2"], s2 != sp.EmptySet and len(s2.free_symbols) > 0)
V.ok(s2 == sp.EmptySet and POINTS["b2"][4] == sp.Rational(3, 2), "b2 : aucune solution ; écart vertical 3/2")

Z_ = sp.symbols("Z_")
s3 = sp.solve([X_ + Y_ + Z_ - 2, 2 * X_ - Y_ + Z_ - 5, X_ + 2 * Y_ - Z_ + 3], [X_, Y_, Z_])
V.saisies(Q["b3"], s3[Z_], 0)
L1, L2, L3 = X_ + Y_ + Z_ - 2, 2 * X_ - Y_ + Z_ - 5, X_ + 2 * Y_ - Z_ + 3
V.ok(sp.expand(L2 - 2 * L1 - (-3 * Y_ - Z_ - 1)) == 0 and sp.expand(L3 - L1 - (Y_ - 2 * Z_ + 5)) == 0
     and sp.expand(3 * (Y_ - 2 * Z_ + 5) + (-3 * Y_ - Z_ - 1) - (-7 * Z_ + 14)) == 0,
     "b3 : étapes du pivot (−3y − z = 1, y − 2z = −5, −7z = −14)")
V.ok(s3 == {X_: 1, Y_: -1, Z_: 2} and POINTS["b3"] == [(1, -1, 2)], "b3 : solution (1, −1, 2) ; schéma")

sol4 = sp.solveset((x + 1) / (x - 2) <= 2, x, sp.S.Reals)
V.ok(sol4 == sp.Union(sp.Interval.open(-sp.oo, 2), sp.Interval(5, sp.oo)), f"b4 : S = ]−∞ ; 2[ ∪ [5 ; +∞[ (sympy : {sol4})")
V.ok(sp.simplify((x + 1) / (x - 2) - 2 - (5 - x) / (x - 2)) == 0, "b4 : (x + 1)/(x − 2) − 2 = (5 − x)/(x − 2)")
et4 = Q["b4"]["etapes"]
V.ok("x \\ne 2" in et4[0] and "- 2 \\le 0" in et4[1] and "5 - x" in et4[2] and "tableau de signes" in et4[3] and "S =" in et4[4],
     "b4 : étapes dans l'ordre logique")
V.ok(POINTS["b4"] == [True, True, False, False, True, True, True], "b4 : signes du schéma")
grille5 = [Fr(i, 10) for i in range(-80, 81)]
V.cle(Q["b5"], [all(math.floor(t + 3) == math.floor(t) + 3 for t in grille5), math.floor(Fr(-32, 10)) == -3,
                all((abs(t - 4) <= 1) == (3 <= t <= 5) for t in grille5 + [Fr(i, 10) for i in range(0, 90)]),
                sp.Interval.Lopen(0, 1).inf in sp.Interval.Lopen(0, 1),
                all(abs(p - q) >= abs(p) - abs(q) for p in grille5[::7] for q in grille5[::5])])
V.ok(POINTS["b5"][0] == -4 and POINTS["b5"][1][0] == 3.0 and POINTS["b5"][1][-1] == 5.0, "b5 : ⌊−3,2⌋ = −4 ; [3 ; 5] (schéma)")

# ================================================================ quiz 3
V.titre("Quiz 3 : trigonométrie")
v1 = sp.cos(sp.Rational(23, 6) * PI)
c1v = [sp.sqrt(3) / 2, -sp.sqrt(3) / 2, sp.Rational(1, 2), -sp.Rational(1, 2)]
V.ok(Q["c1"]["choix"] == ["$\\dfrac{\\sqrt{3}}{2}$", "$-\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{1}{2}$", "$-\\dfrac{1}{2}$"], "c1 : choix relus")
V.cle(Q["c1"], [sp.simplify(v1 - c) == 0 for c in c1v])
V.ok(sp.simplify(sp.cos(sp.Rational(5, 6) * PI) + sp.sqrt(3) / 2) == 0 and abs(POINTS["c1"][0] + math.pi / 6) < 1e-12,
     "c1 : retirer 3π donnerait cos(5π/6) = −√3/2 (erreur fréquente) ; schéma en −π/6")
V.vf(Q["c2"], sp.simplify(sp.cos(PI - x) - sp.cos(x)) == 0)
V.ok(sp.simplify(sp.cos(PI - x) + sp.cos(x)) == 0 and sp.simplify(sp.sin(PI - x) - sp.sin(x)) == 0, "c2 : cos(π − x) = −cos x, sin(π − x) = sin x")
sa = sp.Rational(1, 3)
c2a = 1 - 2 * sa ** 2
V.saisies(Q["c3"], c2a, 0.001)
V.ok(c2a == sp.Rational(7, 9) and [sp.Rational(v.numerator, v.denominator) for v in POINTS["c3"]] == [c2a, c2a, c2a, sp.Rational(8, 9)],
     "c3 : 7/9 par les trois formules ; 1 − sin²a = 8/9 (erreur)")
eq4 = [sp.Eq(sp.cos(x), -sp.sqrt(3) / 2), sp.Eq(sp.sin(x), -sp.sqrt(2) / 2), sp.Eq(sp.tan(x), 1), sp.Eq(sp.cos(2 * x), -1)]
sols4 = [set(sp.solveset(e, x, I02)) for e in eq4]
V.ok([ens_pi(d) for d in Q["c4"]["droite"]] == sols4, f"c4 : ensembles calculés et associés dans l'ordre {sols4}")
V.ok("sqrt{3}" in Q["c4"]["gauche"][0] and "sqrt{2}" in Q["c4"]["gauche"][1] and "tan" in Q["c4"]["gauche"][2]
     and "cos(2x)" in Q["c4"]["gauche"][3], "c4 : équations relues")
V.ok([{sp.Rational(q.numerator, q.denominator) * PI for q in sols} for sols in POINTS["c4"]] == sols4, "c4 : points du schéma")
ab = sp.symbols("aa bb")
aa, bb = ab
V.cle(Q["c5"], [sp.simplify(sp.cos(2 * x) - (1 - 2 * sp.sin(x) ** 2)) == 0,
                sp.simplify(sp.sin(aa + bb) - sp.sin(aa) - sp.sin(bb)) == 0,
                sp.simplify(sp.expand_trig(2 * sp.sin(aa) * sp.cos(bb) - sp.sin(aa + bb) - sp.sin(aa - bb))) == 0,
                sp.simplify(sp.tan(x + PI) - sp.tan(x)) == 0,
                sp.simplify(sp.cos(x - PI / 2) + sp.sin(x)) == 0])
V.ok(POINTS["c5"] == [True, False, True, True, False], "c5 : verdicts du schéma")

# ================================================================ épreuve
V.titre("Épreuve : f(x) = a cos x + b sin x")
sab = sp.solve([a * sp.cos(PI / 4) + b * sp.sin(PI / 4), a * sp.cos(3 * PI / 4) + b * sp.sin(3 * PI / 4) + sp.sqrt(2)], [a, b])
F = sab[a] * sp.cos(x) + sab[b] * sp.sin(x)
cx1 = [(1, -1), (-1, 1), (sp.sqrt(2) / 2, -sp.sqrt(2) / 2), (1, 1)]
V.cle(Q["x1"], [sp.simplify(sab[a] - p) == 0 and sp.simplify(sab[b] - q) == 0 for p, q in cx1])
V.ok(sab == {a: 1, b: -1} and POINTS["x1"] == (1, -1), "x1 : (a, b) = (1, −1) ; schéma")
s_err = sp.solve([a + b, -a + b + sp.sqrt(2)], [a, b])
V.ok(s_err == {a: sp.sqrt(2) / 2, b: -sp.sqrt(2) / 2}
     and sp.simplify((s_err[a] * sp.cos(3 * PI / 4) + s_err[b] * sp.sin(3 * PI / 4)) + 1) == 0,
     "x1 : l'erreur fréquente donne (√2/2, −√2/2) et f(3π/4) = −1")
V.vf(Q["x2"], sp.simplify(F - sp.sqrt(2) * sp.cos(x + PI / 4)) == 0)
V.ok(sp.simplify(sp.expand_trig(F - sp.sqrt(2) * sp.cos(x - PI / 4))) != 0 and abs(POINTS["x2"][0] - math.sqrt(2)) < 1e-12
     and abs(POINTS["x2"][1] + math.pi / 4) < 1e-12, "x2 : ce n'est pas √2 cos(x − π/4) ; vecteur (1, −1) de longueur √2, angle −π/4")
fx = sp.lambdify(x, F, "math")
pas = [2 * math.pi * i / 20000 for i in range(20001)]
vmax = max(fx(t) for t in pas)
V.saisies(Q["x3"], sp.sqrt(2), 0.01)
V.ok(abs(vmax - math.sqrt(2)) < 1e-6 and sp.simplify(F.subs(x, 7 * PI / 4) - sp.sqrt(2)) == 0 and vmax < 2 - 0.5
     and abs(POINTS["x3"][0] - math.sqrt(2)) < 1e-6, "x3 : maximum √2 atteint en 7π/4 ; 2 jamais atteint")
gx4 = Q["x4"]["gauche"]
niveaux = [sp.sqrt(2), 1, 0, -1]
V.ok(gx4 == ["$f(x) = \\sqrt{2}$", "$f(x) = 1$", "$f(x) = 0$", "$f(x) = -1$"], "x4 : équations relues")
sols_x4 = [set(sp.solveset(sp.Eq(sp.sqrt(2) * sp.cos(x + PI / 4), c), x, I02)) for c in niveaux]
V.ok([ens_pi(d) for d in Q["x4"]["droite"]] == sols_x4, f"x4 : ensembles calculés et associés dans l'ordre {sols_x4}")
V.ok(all({sp.Rational(q.numerator, q.denominator) * PI for q in POINTS["x4"][kk]} == s
         for kk, s in zip([FM.R2, 1, 0, -1], sols_x4)), "x4 : points du schéma")
# x5 : f(x) ≥ 1 sur [0 ; 2π[, balayage fin et bords exacts
N5 = 72000
pts5 = [2 * math.pi * i / N5 for i in range(N5)]


def dans(t, choix):
    e = 1e-9
    return [abs(t) < e or 3 * math.pi / 2 - e <= t < 2 * math.pi,
            3 * math.pi / 2 - e <= t < 2 * math.pi,
            -e <= t <= 3 * math.pi / 2 + e,
            -math.pi / 2 - e <= t <= e][choix]


vrai5 = [fx(t) >= 1 - 1e-12 for t in pts5]
V.cle(Q["x5"], [all(dans(t, c) == v for t, v in zip(pts5, vrai5)) for c in range(4)])
V.ok(sp.simplify(F.subs(x, 0) - 1) == 0 and sp.simplify(F.subs(x, 3 * PI / 2) - 1) == 0 and fx(0.01) < 1
     and POINTS["x5"] and all(dans(t, 0) for t in POINTS["x5"]), "x5 : f(0) = f(3π/2) = 1 ; juste après 0, f < 1 (0 est isolé) ; schéma")
V.ok(sp.solveset(F >= 1, x, I02) == sp.Union(sp.FiniteSet(0), sp.Interval.Ropen(3 * PI / 2, 2 * PI)),
     f"x5 : solveset donne {sp.solveset(F >= 1, x, I02)}")
X, Y = sp.symbols("X Y")
V.ok(sp.simplify(sp.expand_trig(sp.cos(X) - sp.cos(Y) + 2 * sp.sin((X + Y) / 2) * sp.sin((X - Y) / 2))) == 0,
     "x6 : cos X − cos Y = −2 sin((X+Y)/2) sin((X−Y)/2)")
random.seed(459)
couples = [(random.uniform(-20, 20), random.uniform(-20, 20)) for _ in range(20000)]
couples += [(t, t + 1e-4) for t in pas[::50]]
V.ok(all(abs(fx(p) - fx(q)) <= math.sqrt(2) * abs(p - q) + 1e-12 for p, q in couples)
     and all(abs(math.sin(u)) <= abs(u) + 1e-15 for u in [i / 100 for i in range(-2000, 2001)]),
     "x6 : |f(x) − f(y)| ≤ √2 |x − y| sur 20 000 couples ; |sin u| ≤ |u|")
d6 = sp.diff(F, x).subs(x, 5 * PI / 4)
V.ok(sp.simplify(d6 - sp.sqrt(2)) == 0 and F.subs(x, 5 * PI / 4) == 0 and abs(POINTS["x6"][1] - math.sqrt(2)) < 1e-12,
     "x6 : en A(5π/4, 0), la pente vaut √2 (la constante est optimale)")
et6 = Q["x6"]["etapes"]
V.ok(et6[0].startswith("Poser $X") and "-2\\sin" in et6[1] and et6[2].startswith("Majorer") and et6[3].startswith("Conclure"),
     "x6 : étapes dans l'ordre logique")
S7 = sum(sp.simplify(F.subs(x, kk * PI / 4) ** 2) for kk in range(43))
V.saisies(Q["x7"], S7, 0)
V.ok(S7 == 42 and [sp.simplify(F.subs(x, kk * PI / 4) ** 2) for kk in range(8)] == [1, 0, 1, 2, 1, 0, 1, 2]
     and abs(POINTS["x7"][1] - 42) < 1e-9, "x7 : S = 42 ; paquet de 8 de somme 8 ; schéma")
V.ok([sp.simplify(F.subs(x, kk * PI / 4)) for kk in range(8)] == [1, 0, -1, -sp.sqrt(2), -1, 0, 1, sp.sqrt(2)]
     and FM.VAL7 == ["1", "0", "-1", "-\\sqrt{2}", "-1", "0", "1", "\\sqrt{2}"], "x7 : valeurs f(kπ/4) du schéma")
v8 = [sp.Matrix([[1, 1], [-1, 1]]).det() != 0, vmax >= 2 - 1e-9, sp.simplify(F.subs(x, 7 * PI / 4) - sp.sqrt(2)) == 0,
      all(abs(fx(p) - fx(q)) <= math.sqrt(2) * abs(p - q) + 1e-12 for p, q in couples),
      sp.simplify(F.subs(x, x + PI) - F) == 0]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == v8 and sp.simplify(F.subs(x, x + PI) + F) == 0, "x8 : verdicts du schéma ; f(x + π) = −f(x)")

# ================================================================ figures
V.titre("Figures")
tex = " ".join(textes(FIG["ex_enonce"]))
V.ok(not any(s in tex for s in ("(1, -1)", "7\\pi", "\\sqrt{2}\\cos", "a =", "b =")) and not vert(FIG["ex_enonce"]),
     "ex_enonce : aucune réponse dans le schéma du contexte")
V.ok(POINTS["ex"] == [(round(math.cos(math.pi / 4), 6), round(math.sin(math.pi / 4), 6)),
                      (round(math.cos(3 * math.pi / 4), 6), round(math.sin(3 * math.pi / 4), 6))], "ex_enonce : coordonnées des points")
larg = [nom for nom, code in FIG.items() for t in textes(code) if "\\lt" in t or "\\gt" in t]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(abs(FM.f_ep(1.234) - float(F.subs(x, 1.234))) < 1e-12, "les figures tracent bien f(x) = cos x − sin x")

V.fin()
