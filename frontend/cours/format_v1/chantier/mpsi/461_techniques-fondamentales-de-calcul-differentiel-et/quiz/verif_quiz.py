# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Techniques fondamentales de calcul différentiel et intégral » (MPSI, notion 461).

Ensemble de définition par sympy.solveset ; parité sur une grille ; tangente, dérivées (composées, fonctions
usuelles, exponentielle complexe) par sympy.diff et simplify ; bijection réciproque par calcul de l'antécédent ;
Arccos(cos 4π/3) ; nombre de chiffres de 3⁵⁰ par l'entier exact ; intégrales par sympy.integrate ; équations
différentielles par sympy.dsolve et par report dans l'équation ; épreuve : dérivée de e^{−x} sin(4x), équation
y'' + 2y' + 17y = 0, premier maximum, fonction g = e^{(−1+4i)x}, primitive, aires I_n (intégrales exactes de |f|
sur chaque arche), limite des aires, bilan ; valeurs des figures relues dans POINTS ; figure d'énoncé sans vert
ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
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
I, PI, EE = sp.I, sp.pi, sp.E
x = sp.symbols("x", real=True)
xp = sp.symbols("xp", positive=True)
t = sp.symbols("t", real=True)
A_, B_, C_, K_ = sp.symbols("A B C K", real=True)
y = sp.Function("y")


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def nul(e):
    return sp.simplify(sp.expand(e)) == 0


def nul_num(e, var=x, pts=(0.13, 0.41, 0.77, 1.3, 2.2, 3.7)):
    f_ = sp.lambdify(var, e, "mpmath")
    return all(abs(complex(f_(p))) < 1e-9 for p in pts)


def grille(a, b, n=2000):
    return [a + (b - a) * i / n for i in range(n + 1)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_462.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_400.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P7[0:2], P7[2:4], P7[4:7]], "les trois quiz se partagent les sept parties (2 + 2 + 3)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == [P7[1], P7[3], P7[4], P7[6]], "l'épreuve porte sur les parties II, IV, V et VII")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok(Q["x6"].get("figure") == "x6_enonce", "x6 : l'énoncé montre les arches (schéma neutre)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "mathrm{i}", "i"), (BS + "mathrm{e}", "e"), (BS + "left", ""), (BS + "right", ""),
                   (BS + ",", ""), (BS + ";", ""), (BS + " ", ""), (BS + "displaystyle", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["\\dfrac{\\ln\\left(4 - x^2\\right)}{\\sqrt{x + 1}}", "\\ln\\left(\\dfrac{3 - x}{3 + x}\\right)",
           "\\ln\\left(2 + x^2\\right)", "\\sqrt{x^2 + 4}", "\\ln(\\cos x)", "\\mathrm{e}^{\\sqrt{x}}",
           "\\dfrac{1}{1 + \\mathrm{e}^x}", "x + \\mathrm{e}^x", "\\cos\\dfrac{4\\pi}{3}", "x^{\\ln 2}", "3^{50}",
           "\\operatorname{Arccos}(2x)", "\\operatorname{Arctan}\\sqrt{x}", "\\ln(\\operatorname{ch} x)", "2^{3x}",
           "\\mathrm{e}^{(1 + 2\\mathrm{i})t}", "\\sin x\\,\\cos^2 x", "y' - 3y = 6", "\\int_1^{\\mathrm{e}} x\\ln x",
           "y' + y = x\\,\\mathrm{e}^{-x}", "y'' - 6y' + 9y = 18", "\\mathrm{e}^{-x}\\sin(4x)", "y'' + 2y' + 17y = 0",
           "\\mathrm{e}^{(-1 + 4\\mathrm{i})x}"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok(norm("y'' + 2y' + 10y = 0") in norm(cours) and norm("y''+2y'+17y=0") not in norm(tout),
     "épreuve : équation différente de celle du cours (y'' + 2y' + 10y = 0)")

# ================================================================ quiz 1
V.titre("Quiz 1 : étude de fonctions et dérivation")
dom1 = sp.solveset(4 - x ** 2 > 0, x, sp.S.Reals) & sp.solveset(x + 1 > 0, x, sp.S.Reals)


def intervalle(c):
    m = re.fullmatch(r"\$\\left([\[\]])(-?\d+)\\,;(-?\d+|\+\\infty)\\right([\[\]])\$", c)
    assert m, c
    a = int(m.group(2))
    b = sp.oo if "infty" in m.group(3) else int(m.group(3))
    return sp.Interval(a, b, m.group(1) == "]", m.group(4) == "[" or b == sp.oo)


ch1 = [intervalle(c) for c in Q["a1"]["choix"]]
V.ok(ch1 == [sp.Interval.open(-1, 2), sp.Interval.open(-2, 2), sp.Interval.Ropen(-1, 2), sp.Interval.open(-1, sp.oo)], "a1 : choix relus")
V.cle(Q["a1"], [c == dom1 for c in ch1])
V.ok(POINTS["a1"] == [(-2, 2), (-1, None), (-1, 2)] and sp.sqrt(-1 + 1) == 0, "a1 : intervalles du schéma ; √(x + 1) s'annule en −1")
fa2 = lambda u: math.log((3 - u) / (3 + u))  # noqa: E731
V.vf(Q["a2"], all(abs(fa2(-u) + fa2(u)) < 1e-12 for u in grille(-2.999, 2.999)))
V.ok(abs(POINTS["a2"][0] + math.log(9)) < 1e-12 and abs(POINTS["a2"][1] - math.log(9)) < 1e-12 and Fr(3 - Fr(12, 5)) / Fr(3 + Fr(12, 5)) == Fr(1, 9),
     "a2 : f(2,4) = ln(0,6/5,4) = −ln 9 et f(−2,4) = ln 9 (schéma et corrigé)")
fa3 = sp.log(2 + x ** 2)
pente3 = sp.diff(fa3, x).subs(x, 1)
b3 = sp.simplify(fa3.subs(x, 1) - pente3)
V.saisies(Q["a3"], b3, 0.001)
V.ok(pente3 == sp.Rational(2, 3) and b3 == sp.log(3) - sp.Rational(2, 3) and abs(POINTS["a3"][2] - float(b3)) < 1e-12
     and abs(POINTS["a3"][0] - math.log(3)) < 1e-12, "a3 : pente 2/3, b = ln 3 − 2/3 ≈ 0,432 (schéma)")
paires4 = [(sp.sqrt(xp ** 2 + 4), xp / sp.sqrt(xp ** 2 + 4)), (sp.log(sp.cos(xp)), -sp.tan(xp)),
           (sp.exp(sp.sqrt(xp)), sp.exp(sp.sqrt(xp)) / (2 * sp.sqrt(xp))), (1 / (1 + sp.exp(xp)), -sp.exp(xp) / (1 + sp.exp(xp)) ** 2)]
V.ok(all(nul(sp.diff(g_, xp) - d_) for g_, d_ in paires4), "a4 : les quatre dérivées recalculées (sympy) correspondent dans l'ordre")
V.ok(Q["a4"]["gauche"][1] == "$x \\mapsto \\ln(\\cos x)$" and "-\\tan x" in Q["a4"]["droite"][1] and "x^2 + 4" in Q["a4"]["droite"][0]
     and "2\\sqrt{x}" in Q["a4"]["droite"][2] and "\\left(1 + \\mathrm{e}^x\\right)^2" in Q["a4"]["droite"][3], "a4 : énoncés relus")
V.ok(abs(POINTS["a4"][0] + math.log(2) / 2) < 1e-12 and abs(POINTS["a4"][1] + 1) < 1e-12, "a4 : ln(cos π/4) = −ln 2/2, pente −1 (schéma)")
fa5 = x + sp.exp(x)
dfa5 = sp.diff(fa5, x)
v5 = [fa5.subs(x, 0) == 1,
      nul(sp.Rational(1, 1) / dfa5.subs(x, 0) - 1 / (1 + EE)),
      nul(1 / dfa5.subs(x, 0) - sp.Rational(1, 2)),
      sp.solveset(dfa5 <= 0, x, sp.S.Reals) == sp.S.EmptySet,
      all(abs(FM.g_a5(u) - FM.f_a5(-u)) < 1e-9 for u in grille(-3, 3, 60))]
V.cle(Q["a5"], v5)
V.ok(POINTS["a5"] == (1.0, POINTS["a5"][1], 0.5) and abs(POINTS["a5"][1]) < 1e-9 and dfa5.subs(x, 0) == 2,
     "a5 : f(0) = 1, g(1) = 0, f'(0) = 2 et g'(1) = 1/2 (schéma)")

# ================================================================ quiz 2
V.titre("Quiz 2 : fonctions usuelles et fonctions à valeurs complexes")


def frac_pi(c):
    m = re.fullmatch(r"\$(-?)\\dfrac\{(\d*)\\pi\}\{(\d+)\}\$", c)
    assert m, c
    return (-1 if m.group(1) else 1) * sp.Rational(int(m.group(2) or 1), int(m.group(3))) * PI


r1 = sp.acos(sp.cos(4 * PI / 3))
ch_b1 = [frac_pi(c) for c in Q["b1"]["choix"]]
V.ok(ch_b1 == [2 * PI / 3, 4 * PI / 3, -2 * PI / 3, PI / 3], "b1 : choix relus")
V.cle(Q["b1"], [nul(c - r1) for c in ch_b1])
V.ok(r1 == 2 * PI / 3 and sp.cos(4 * PI / 3) == -sp.Rational(1, 2) and abs(POINTS["b1"][0] + 0.5) < 1e-12
     and abs(POINTS["b1"][1] + 0.5) < 1e-12 and abs(POINTS["b1"][2] - 2 * math.pi / 3) < 1e-12, "b1 : cos(4π/3) = cos(2π/3) = −1/2 (schéma)")
V.vf(Q["b2"], sp.expand_log(sp.log(xp ** sp.log(2)) - sp.log(2 ** sp.log(xp)), force=True) == 0)
V.ok(all(abs(u ** math.log(2) - 2 ** math.log(u)) < 1e-12 * max(1, u) for u in grille(0.01, 30))
     and all(abs(a - v) < 1e-12 and abs(b - v) < 1e-12 for (_, a, b), v in zip(POINTS["b2"], (1, 2, 4))),
     "b2 : égalité sur une grille ; 1, 2 et 4 en 1, e et e² (schéma)")
n3 = len(str(3 ** 50))
V.saisies(Q["b3"], n3, 0)
V.ok(n3 == 24 and 10 ** 23 <= 3 ** 50 < 10 ** 24 and math.floor(50 * math.log10(3)) == 23 and POINTS["b3"][1] == 24
     and abs(POINTS["b3"][0] - 50 * math.log10(3)) < 1e-12 and f"{3 ** 50 / 1e23:.1f}" == "7.2",
     "b3 : 10²³ ≤ 3⁵⁰ < 10²⁴ (entier exact) ; ⌊50 log₁₀ 3⌋ = 23 ; 3⁵⁰ ≈ 7,2 × 10²³ (schéma)")
u4 = sp.symbols("u4", positive=True)
paires_b4 = [(sp.acos(2 * u4), -2 / sp.sqrt(1 - 4 * u4 ** 2)), (sp.atan(sp.sqrt(u4)), 1 / (2 * sp.sqrt(u4) * (1 + u4))),
             (sp.log(sp.cosh(u4)), sp.tanh(u4)), (2 ** (3 * u4), 3 * sp.log(2) * 2 ** (3 * u4))]
V.ok(all(nul((sp.diff(g_, u4) - d_).rewrite(sp.exp)) for g_, d_ in paires_b4), "b4 : les quatre dérivées recalculées (sympy) correspondent dans l'ordre")
V.ok("\\operatorname{th} x" in Q["b4"]["droite"][2] and "3\\ln 2" in Q["b4"]["droite"][3] and "1 - 4x^2" in Q["b4"]["droite"][0]
     and "(1 + x)" in Q["b4"]["droite"][1], "b4 : énoncés relus")
V.ok(all(abs(a - b) < 1e-12 for a, b in zip(POINTS["b4"], (math.pi, math.pi / 2, 0.0))), "b4 : Arccos(2x) vaut π, π/2, 0 en −1/2, 0, 1/2 (schéma)")
phi = sp.exp((1 + 2 * I) * t)
phi_c = sp.expand_complex(phi)
dphi = sp.diff(phi, t)
v5b = [nul(dphi - (1 + 2 * I) * phi),
       nul(sp.re(phi_c) ** 2 + sp.im(phi_c) ** 2 - sp.exp(2 * t)),
       nul(sp.diff(sp.re(phi_c), t) - sp.exp(t) * (sp.cos(2 * t) - 2 * sp.sin(2 * t))),
       nul(sp.Abs(1 + 2 * I) ** 2 * sp.exp(2 * t) - sp.exp(2 * t)),
       nul(phi.subs(t, PI) + sp.exp(PI))]
V.cle(Q["b5"], v5b)
V.ok(POINTS["b5"][0] == (1.0, 0.0) and POINTS["b5"][1] == (1.0, 2.0) and abs(POINTS["b5"][2] - math.sqrt(5)) < 1e-12
     and nul(phi.subs(t, PI) - sp.exp(PI)), "b5 : φ(0) = 1, φ'(0) = 1 + 2i, |1 + 2i| = √5 (schéma) ; φ(π) = e^π")

# ================================================================ quiz 3
V.titre("Quiz 3 : primitives et équations différentielles")


def frac(c):
    m = re.fullmatch(r"\$(-?)\\dfrac\{(\d+)\}\{(\d+)\}\$", c)
    assert m, c
    return (-1 if m.group(1) else 1) * sp.Rational(int(m.group(2)), int(m.group(3)))


i1 = sp.integrate(sp.sin(x) * sp.cos(x) ** 2, (x, 0, PI / 3))
ch_c1 = [frac(c) for c in Q["c1"]["choix"]]
V.ok(ch_c1 == [sp.Rational(7, 24), -sp.Rational(7, 24), sp.Rational(7, 8), sp.Rational(1, 24)], "c1 : choix relus")
V.cle(Q["c1"], [c == i1 for c in ch_c1])
mx1 = 2 / (3 * math.sqrt(3))
V.ok(i1 == sp.Rational(7, 24) and abs(POINTS["c1"][0] - 7 / 24) < 1e-12 and abs(POINTS["c1"][1] - mx1) < 1e-5 and mx1 < 0.39
     and abs(math.pi / 3 * 0.39 - 0.41) < 0.005 and 7 / 24 < 0.41, "c1 : 7/24 ; maximum 2/(3√3) ≈ 0,385 < 0,39 ; majorant π/3 × 0,39 ≈ 0,41 (schéma)")
sol2 = sp.dsolve(sp.Eq(y(x).diff(x) - 3 * y(x), 6), y(x)).rhs
cst2 = [s for s in sol2.free_symbols if s != x][0]
V.vf(Q["c2"], nul(sol2 - (cst2 * sp.exp(3 * x) - 2)) and nul(sp.diff(C_ * sp.exp(3 * x) - 2, x) - 3 * (C_ * sp.exp(3 * x) - 2) - 6))
V.ok(all(abs(v - (C * math.exp(0.6) - 2)) < 1e-12 for C, v in POINTS["c2"]) and not nul(sp.diff(sp.exp(-3 * x), x) - 3 * sp.exp(-3 * x)),
     "c2 : courbes C e^{3x} − 2 du schéma ; e^{−3x} n'est pas solution de y' = 3y")
i3 = sp.integrate(x * sp.log(x), (x, 1, EE))
V.saisies(Q["c3"], i3, 0.001)
V.ok(nul(i3 - (EE ** 2 + 1) / 4) and abs(POINTS["c3"] - float((EE ** 2 + 1) / 4)) < 1e-12 and abs(float(i3) - 2.097) < 5e-4,
     "c3 : (e² + 1)/4 ≈ 2,097 (schéma)")
sol4 = sp.dsolve(sp.Eq(y(x).diff(x) + y(x), x * sp.exp(-x)), y(x)).rhs
yp4 = x ** 2 / 2 * sp.exp(-x)
fam4 = (x ** 2 / 2 + K_) * sp.exp(-x)
cst4 = [s for s in sol4.free_symbols if s != x][0]
V.ok(nul(sol4 - fam4.subs(K_, cst4)) and nul(sp.diff(yp4, x) + yp4 - x * sp.exp(-x)), "c4 : solutions (x²/2 + K) e^{−x} (dsolve) ; y_p vérifie (E)")
a4_, b4_ = sp.symbols("a b")
essai = (a4_ * x + b4_) * sp.exp(-x)
et4 = Q["c4"]["etapes"]
V.ok([e.split()[0] for e in et4] == ["Résoudre", "Chercher", "Reporter", "Choisir", "Conclure"]
     and nul(sp.diff(essai, x) + essai - a4_ * sp.exp(-x)), "c4 : étapes dans l'ordre logique ; un essai (ax + b) e^{−x} donne a e^{−x}")
V.ok(all(abs(v - (0.5 + K) / math.e) < 1e-12 for v, K in zip(POINTS["c4"], (-1, 0, 1))), "c4 : courbes K = −1, 0, 1 du schéma")
L5 = lambda u: sp.diff(u, x, 2) - 6 * sp.diff(u, x) + 9 * u - 18  # noqa: E731
r5 = sp.roots(sp.Poly(sp.Symbol("r") ** 2 - 6 * sp.Symbol("r") + 9))
yc5 = (1 - 3 * x) * sp.exp(3 * x) + 2
v5c = [r5 == {3: 2} and nul(L5((A_ * x + B_) * sp.exp(3 * x) + 2)),
       nul(L5(2 + sp.exp(3 * x))),
       nul(L5(A_ * sp.exp(3 * x) + B_ * sp.exp(-3 * x) + 2)),
       nul(L5(yc5)) and yc5.subs(x, 0) == 3 and sp.diff(yc5, x).subs(x, 0) == 0,
       nul(L5(sp.Integer(18)))]
V.cle(Q["c5"], v5c)
sol5 = sp.dsolve(sp.Eq(y(x).diff(x, 2) - 6 * y(x).diff(x) + 9 * y(x), 18), y(x), ics={y(0): 3, y(x).diff(x).subs(x, 0): 0}).rhs
V.ok(nul(sol5 - yc5) and abs(POINTS["c5"][0] - 3) < 1e-12 and abs(POINTS["c5"][1]) < 1e-5,
     "c5 : dsolve avec y(0) = 3, y'(0) = 0 redonne (1 − 3x) e^{3x} + 2 ; tangente horizontale (schéma)")

# ================================================================ épreuve
V.titre("Épreuve : f(x) = e^{−x} sin(4x)")
f = sp.exp(-x) * sp.sin(4 * x)
df = sp.diff(f, x)
d2f = sp.diff(f, x, 2)
c4x, s4x = sp.cos(4 * x), sp.sin(4 * x)
ch_x1 = [sp.exp(-x) * (4 * c4x - s4x), sp.exp(-x) * (c4x - s4x), sp.exp(-x) * (s4x - 4 * c4x), -4 * sp.exp(-x) * c4x]
V.ok(["4\\cos(4x) - \\sin(4x)" in Q["x1"]["choix"][0], "\\cos(4x) - \\sin(4x)" in Q["x1"]["choix"][1],
      "\\sin(4x) - 4\\cos(4x)" in Q["x1"]["choix"][2], "-4\\,\\mathrm{e}^{-x}\\cos(4x)" in Q["x1"]["choix"][3]] == [True] * 4, "x1 : choix relus")
V.cle(Q["x1"], [nul(df - c) for c in ch_x1])
V.ok(df.subs(x, 0) == 4 and f.subs(x, 0) == 0 and abs(POINTS["x1"][0]) < 1e-12 and abs(POINTS["x1"][1] - 4) < 1e-6
     and all(abs(FM.fE(u) - float(f.subs(x, u))) < 1e-12 for u in (0.2, 0.9, 1.7)), "x1 : f(0) = 0, f'(0) = 4 ; fonction des figures = f")
V.vf(Q["x2"], nul(d2f + 2 * df + 17 * f))
r2 = sp.solve(sp.Symbol("r") ** 2 + 2 * sp.Symbol("r") + 17, sp.Symbol("r"))
coef = lambda e: tuple(sp.expand(sp.simplify(e * sp.exp(x))).coeff(fn) for fn in (c4x, s4x))  # noqa: E731
V.ok(set(r2) == {-1 + 4 * I, -1 - 4 * I} and nul(d2f - sp.exp(-x) * (-8 * c4x - 15 * s4x))
     and POINTS["x2"][0] == {"17f": coef(17 * f), "2f'": coef(2 * df), "f''": coef(d2f)} and POINTS["x2"][1] == (0, 0),
     "x2 : racines −1 ± 4i ; f'' = e^{−x}(−8 cos 4x − 15 sin 4x) ; tableau des coefficients du schéma")
x0 = math.atan(4) / 4
V.saisies(Q["x3"], sp.Integer(4), 0)
dfn = sp.lambdify(x, df)
V.ok(abs(float(df.subs(x, x0))) < 1e-12 and all(dfn(u) > 0 for u in grille(0, x0 - 1e-6, 500)) and float(d2f.subs(x, x0)) < 0
     and abs(math.tan(4 * x0) - 4) < 1e-12 and x0 < math.pi / 8 and f"{x0:.3f}" == "0.331",
     "x3 : f' > 0 sur [0 ; x₀[, f'(x₀) = 0, f''(x₀) < 0 : premier maximum en x₀ = Arctan(4)/4 ≈ 0,331 < π/8")
V.ok(abs(POINTS["x3"][0] - x0) < 1e-12 and abs(POINTS["x3"][1] - 4) < 1e-9 and abs(POINTS["x3"][3] - math.exp(-math.pi / 8)) < 1e-12,
     "x3 : valeurs du schéma")
g = sp.exp((-1 + 4 * I) * x)
gc = sp.expand_complex(g)
G = -(1 + 4 * I) / 17 * g
V.ok(nul(sp.diff(g, x) - (-1 + 4 * I) * g) and nul(sp.re(gc) ** 2 + sp.im(gc) ** 2 - sp.exp(-2 * x)) and nul(sp.im(gc) - f)
     and nul(sp.diff(G, x) - g) and nul(1 / (-1 + 4 * I) + (1 + 4 * I) / 17), "x4 : g' = (−1 + 4i) g, |g| = e^{−x}, Im g = f, G' = g (sympy)")
d4 = Q["x4"]["droite"]
V.ok(Q["x4"]["gauche"] == ["$g'(x)$", "$|g(x)|$", "$\\operatorname{Im} g(x)$", "une primitive de $g$"]
     and d4[0].startswith("$(-1 + 4\\mathrm{i})") and d4[1] == "$\\mathrm{e}^{-x}$" and d4[2] == "$f(x)$"
     and d4[3].startswith("$-\\dfrac{1 + 4\\mathrm{i}}{17}"), "x4 : paires relues dans l'ordre")
V.ok(abs(POINTS["x4"][1] - math.exp(-0.3)) < 1e-12 and abs(POINTS["x4"][2] - POINTS["x4"][0][1]) < 1e-12, "x4 : |g(0,3)| = e^{−0,3}, ordonnée = f(0,3) (schéma)")
F = -sp.exp(-x) * (s4x + 4 * c4x) / 17
ch_x5 = [F, -F, -sp.exp(-x) * (4 * s4x + c4x) / 17, -sp.exp(-x) * c4x / 4]
V.cle(Q["x5"], [nul(sp.diff(c, x) - f) for c in ch_x5])
V.ok(nul(F - sp.im(sp.expand_complex(G))) and nul(sp.diff(ch_x5[3], x) - (f + sp.exp(-x) * c4x / 4)) and F.subs(x, 0) == -sp.Rational(4, 17)
     and abs(POINTS["x5"][0] + 4 / 17) < 1e-12 and POINTS["x5"][1] < 1e-6
     and all(abs(FM.FE(u) - float(F.subs(x, u))) < 1e-12 for u in (0.2, 0.9, 1.7)),
     "x5 : F = Im G ; la dernière proposition a pour dérivée f + e^{−x} cos(4x)/4 ; F(0) = −4/17 ; F des figures")
q = sp.exp(-PI / 4)
I0 = 4 * (1 + q) / 17
In = [sp.simplify((-1) ** m * sp.integrate(f, (x, m * PI / 4, (m + 1) * PI / 4))) for m in range(4)]
V.ok(all(nul(v - I0 * q ** m) for m, v in enumerate(In)) and nul(F.subs(x, PI / 4) - sp.Rational(4, 17) * q),
     "x6 : I₀ … I₃ calculés exactement (sympy) : Iₙ = e^{−nπ/4} I₀ avec I₀ = 4(1 + e^{−π/4})/17")
fn_ = sp.lambdify(x, f)
V.ok(all(fn_(u) * (-1) ** m >= -1e-15 for m in range(6) for u in grille(m * math.pi / 4, (m + 1) * math.pi / 4, 200))
     and nul(sp.sin(4 * t + sp.Symbol("n", integer=True) * PI) - (-1) ** sp.Symbol("n", integer=True) * sp.sin(4 * t)),
     "x6 : sin(4x) a le signe de (−1)ⁿ sur chaque arche ; sin(4t + nπ) = (−1)ⁿ sin(4t)")
et6 = Q["x6"]["etapes"]
V.ok([e.split()[0] for e in et6] == ["Sur", "Changer", "En", "Calculer"] and abs(float(I0) - 0.343) < 5e-4 and abs(float(q) - 0.46) < 5e-3,
     "x6 : étapes dans l'ordre logique ; I₀ ≈ 0,343 ; e^{−π/4} ≈ 0,46")
V.ok(all(abs(a - float(v)) < 1e-12 for a, v in zip(POINTS["x6"], In)), "x6 : aires du schéma")
tx6 = " ".join(textes(FIG["x6_enonce"]))
V.ok(not vert(FIG["x6_enonce"]) and not any(m in tx6 for m in ("0{,}343", "\\mathrm{e}^{-\\pi/4}", "17")), "x6 : énoncé sans vert ni valeur d'aire")
lim7 = I0 / (1 - q)
V.saisies(Q["x7"], lim7, 0.001)
V.ok(nul((sp.Rational(4, 17) * sp.coth(PI / 8) - lim7).rewrite(sp.exp)) and abs(float(lim7) - 0.630) < 5e-4
     and all(abs(a - float(sum(In[:m]))) < 1e-12 for m, a in zip(range(1, 5), POINTS["x7"][0]))
     and abs(POINTS["x7"][1] - float(lim7)) < 1e-12 and abs(POINTS["x7"][2] - 4 / 17) < 1e-12,
     "x7 : limite I₀/(1 − q) = (4/17) coth(π/8) ≈ 0,630 ; A₁ … A₄ = sommes des Iₙ (schéma)")
maxi = [x0 + kk * math.pi / 2 for kk in range(4)]
mini = [x0 + math.pi / 4 + kk * math.pi / 2 for kk in range(3)]
v8 = [nul(d2f + 2 * df + 17 * f) and f.subs(x, 0) == 0 and df.subs(x, 0) == 4,
      nul_num(f.subs(x, x + PI / 2) - f),
      all(abs(fn_(u)) <= math.exp(-u) + 1e-15 for u in grille(0, 12, 6000)),
      all(abs(fn_(maxi[kk + 1]) / fn_(maxi[kk]) - math.exp(-math.pi / 4)) < 1e-9 for kk in range(3)),
      nul(sp.integrate(f, (x, 0, sp.oo)) - sp.Rational(4, 17))]
V.cle(Q["x8"], v8)
V.ok(nul(f.subs(x, x + PI / 2) - sp.exp(-PI / 2) * f) and all(fn_(u) < 0 for u in mini)
     and all(abs(fn_(maxi[kk + 1]) / fn_(maxi[kk]) - math.exp(-math.pi / 2)) < 1e-9 for kk in range(3))
     and all(abs(float(df.subs(x, u))) < 1e-12 for u in maxi + mini),
     "x8 : f(x + π/2) = e^{−π/2} f(x) ; extremums tous les π/4, minimums entre deux maximums, rapport e^{−π/2}")
V.ok(POINTS["x8"] == v8 and (1 + 16) ** 0.5 / 17 <= 5 / 17, "x8 : verdicts du schéma ; |F(x)| ≤ (√17/17) e^{−x} ≤ (5/17) e^{−x}")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted([f"{q['id']}_corrige" for q in V.QUESTIONS] + ["x6_enonce"]), f"{len(FIG)} figures : un corrigé par question et l'énoncé de x6")

V.fin()
