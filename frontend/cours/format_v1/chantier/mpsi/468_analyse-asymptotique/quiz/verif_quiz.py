# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Analyse asymptotique » (MPSI, notion 468).

Tout est recalculé : limites et développements limités par sympy (limit, series), équivalents par limite du
quotient, intégrales de Wallis (integrate), vitesses de convergence par les dérivées au point fixe et par
itération numérique, Stirling et la suite xₙ (f(xₙ) = n) par mpmath ; les énoncés, choix, paires et étapes sont
relus et transformés en expressions ; valeurs des figures relues dans POINTS ; données absentes du cours, des
exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import mpmath as mp
import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
x, n, h, y, en, un = sp.symbols("x n h y en un")
oo = sp.oo
TR = standard_transformations + (implicit_multiplication_application, convert_xor)
mp.mp.dps = 40


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def _accolade(t, i):
    """Indice qui suit l'accolade fermante correspondant à t[i] == '{'."""
    j, k = i + 1, 1
    while k:
        k += {"{": 1, "}": -1}.get(t[j], 0)
        j += 1
    return j


def lire(t):
    """Expression LaTeX simple (fractions, racines, ln, exposants) → expression sympy."""
    t = t.strip().strip("$").replace("−", "-")
    t = re.sub(r"\s*\+\s*o\\left\(.*$", "", t)
    for a, b in (("\\left", ""), ("\\right", ""), ("\\,", " "), ("\\dfrac", "\\frac"), ("\\times", "*"),
                 ("\\mathrm{e}", "E"), ("\\pi", "pi"), ("e_n", "en"), ("u_n", "un"),
                 ("\\operatorname{sh}", "sinh"), ("\\cos", "cos"), ("\\sin", "sin"), ("\\tan", "tan")):
        t = t.replace(a, b)
    while "\\frac{" in t:
        i = t.index("\\frac{")
        j = _accolade(t, i + 5)
        k = _accolade(t, j)
        t = t[:i] + "((" + t[i + 6:j - 1] + ")/(" + t[j + 1:k - 1] + "))" + t[k:]
    while "\\sqrt{" in t:
        i = t.index("\\sqrt{")
        j = _accolade(t, i + 5)
        t = t[:i] + "sqrt(" + t[i + 6:j - 1] + ")" + t[j:]
    t = t.replace("\\ln", "log ").replace("{", "(").replace("}", ")")
    return parse_expr(t, local_dict={"x": x, "n": n, "h": h, "y": y, "en": en, "un": un, "E": sp.E, "pi": sp.pi,
                                     "log": sp.log, "sqrt": sp.sqrt}, transformations=TR)


def premiers_mots(q):
    return [e_.split()[0] for e_ in q["etapes"]]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                  r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction)|"
                  r"\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang.search(q["explication"] + q["enonce"])],
     "aucun choix ni élément d'association cité par son rang (ils sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_469.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_407.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P5[0:1], P5[1:3], P5[3:5]], "les trois quiz se partagent les cinq parties (1 + 2 + 2)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (une ou deux parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5 and {q["partie"] for q in EXO["questions"]} == set(P5) and len(EXO["questions"]) == 8,
     "l'épreuve porte sur les cinq parties, chacune avec au moins une question (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    "\\operatorname{sh}(2x)\\tan(3x)", "1 - \\cos(4x)", "\\frac{\\ln x}{\\sqrt{x} - 1}", "(\\ln x)^5", "x^{1/10}",
    "\\mathrm{e}^{4x} - 1", "\\sqrt{1 + 4x} - 1", "\\ln\\left(1 + 4x^2\\right)", "\\lfloor 3x \\rfloor", "x^2 + 5x",
    "x^2\\cos\\frac{1}{x}", "\\mathrm{e}^{x/10}", "\\mathrm{e}^x\\cos x", "2 - 3x + 5x^2", "\\ln(1 + x) - \\sin x",
    "(x + 2)\\,\\mathrm{e}^{1/x}", "2 - h + 3h^2", "1 + 2h^3", "\\cos x + \\frac{x^2}{2}", "(\\ln n)^{20}",
    "3^n \\ll n!", "\\sqrt{n^2 + 1} - n", "W_5", "\\frac{u_n}{2} + \\frac{2}{u_n}", "\\frac{2}{1 + u_n}",
    "\\sqrt{2 + u_n}", "3 - \\frac{2}{u_n}", "x - x^3", "\\frac{n^n}{n!}", "x + \\ln\\left(1 + x^2\\right)",
    "n\\,f\\left(\\frac{1}{n}\\right) - 1", "y - y^2 + c\\,y^3", "n - 2\\ln n", "\\frac{4\\ln n}{n}",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["x^2 + 3x", "\\frac{n!}{n^n}", "\\sqrt{x^2 + x}", "\\sqrt{n + 1} - \\sqrt{n}", "1 - \\cos(3x)", "x + x^3"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "données relevées dans les sources (x² + 3x, n!/nⁿ, √(x² + x), √(n + 1) − √n, 1 − cos 3x, x + x³) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : relations de comparaison (fonctions)")
L1 = sp.limit(sp.sinh(2 * x) * sp.tan(3 * x) / (1 - sp.cos(4 * x)), x, 0)
V.cle(Q["a1"], [lire(c) == L1 for c in Q["a1"]["choix"]])
V.ok(L1 == sp.Rational(3, 4) and sp.limit((1 - sp.cos(4 * x)) / x ** 2, x, 0) == 8 and POINTS["a1"] == (2, 3, 8, sp.Rational(3, 4))
     and sp.Rational(6, 16) in [lire(c) for c in Q["a1"]["choix"]],
     "a1 : 1 − cos 4x ∼ 8x², limite 3/4 ; 3/8 (carré oublié) parmi les choix ; tableau")
t = sp.Symbol("t", positive=True)
seuil = mp.findroot(lambda s: 5 * mp.log(s) - s / 10, 280)
V.vf(Q["a2"], sp.limit(t ** 5 * sp.exp(-t / 10), t, oo) == 0 and 100 ** 5 > math.exp(10))
V.ok(abs(seuil - 282) < 0.5 and "282" in Q["a2"]["explication"] and "4{,}5 \\times 10^5" in Q["a2"]["explication"]
     and abs(POINTS["a2"][2] - 4.54e5) < 1e3 and POINTS["a2"][1] == max(POINTS["a2"]) and POINTS["a2"][-1] < 1e-4,
     "a2 : quotient t⁵e^(−t/10) ≈ 4,5·10⁵ en t = 100, maximal vers t = 50, sous 1 vers t ≈ 282, tend vers 0")
L3 = sp.limit(sp.log(x) / (sp.sqrt(x) - 1), x, 1)
V.saisies(Q["a3"], L3)
V.ok(L3 == 2 and abs(POINTS["a3"][0] - 2) < 0.01, "a3 : limite 2 (√(1 + h) − 1 ∼ h/2)")
ga4 = [lire(g) for g in Q["a4"]["gauche"]]
da4 = [lire(d) for d in Q["a4"]["droite"]]
mat = [[sp.limit(g / d, x, 0, "+") for d in da4] for g in ga4]
V.ok(all(mat[i][j] == (1 if i == j else mat[i][j]) and (i == j or mat[i][j] != 1) for i in range(4) for j in range(4))
     and all(mat[i][i] == 1 for i in range(4)), "a4 : chaque fonction est équivalente à son image, et à elle seule (paires relues dans l'ordre)")
a5 = [sp.limit((3 * x - 1) / (3 * x), x, oo) == 1 and math.floor(3 * 1e6 + 0.4) / (3e6 + 0.4) > 0.999999,
      sp.limit(sp.exp(x ** 2 + 5 * x) / sp.exp(x ** 2), x, oo) == 1,
      all(abs(math.cos(2 * k * math.pi)) == 1 for k in range(1, 4)),
      sp.limit((x + 1) - x, x, oo) == 0,
      sp.limit(x ** 10 / sp.exp(x / 10), x, oo) == 0]
V.cle(Q["a5"], a5)
V.ok(POINTS["a5"] == [0, 1, 3, 5], "a5 : partie entière lue sur le schéma (⌊0,3⌋ = 0, ⌊1,5⌋ = 1, ⌊3⌋ = 3, ⌊5,7⌋ = 5)")

# ================================================================ quiz 2
V.titre("Quiz 2 : développements limités, étude locale")
s1 = sp.series(sp.exp(x) * sp.cos(x), x, 0, 4).removeO()
V.cle(Q["b1"], [sp.expand(lire(c) - s1) == 0 for c in Q["b1"]["choix"]])
V.ok(s1 == 1 + x - x ** 3 / 3 and POINTS["b1"] == [1, 1, 0, sp.Rational(-1, 3)], "b1 : eˣ cos x = 1 + x − x³/3 + o(x³) ; produits par degré")
V.vf(Q["b2"], 2 * 5 == 5)
V.ok(POINTS["b2"] == [2, -3, 10], "b2 : f(0) = 2, f'(0) = −3, f''(0) = 2 × 5 = 10")
L3b = sp.limit((sp.log(1 + x) - sp.sin(x)) / x ** 2, x, 0)
V.saisies(Q["b3"], L3b)
V.ok(L3b == sp.Rational(-1, 2) and POINTS["b3"] == [0, sp.Rational(-1, 2), sp.Rational(1, 2)],
     "b3 : ln(1 + x) − sin x = −x²/2 + x³/2 + o(x³) ; limite −1/2")
s4 = sp.series((1 / h + 2) * sp.exp(h), h, 0, 2).removeO()
V.ok(sp.expand(s4 - (1 / h + 3 + 5 * h / 2)) == 0 and premiers_mots(Q["b4"]) == ["Développer", "Multiplier", "Lire", "Conclure"]
     and "x + 3 + \\dfrac{5}{2x}" in Q["b4"]["etapes"][1] and abs(POINTS["b4"][0] - POINTS["b4"][1]) < 1e-3
     and sp.diff((x + 2) * sp.exp(1 / x), x).subs(x, 2) == 0,
     "b4 : (x + 2)e^(1/x) = x + 3 + 5/(2x) + o(1/x) ; étapes dans l'ordre ; minimum en 2 (pied de la flèche)")
s5 = sp.series(sp.cos(x) + x ** 2 / 2, x, 0, 6).removeO()
b5 = [3 > 0, False, False, s5 == 1 + x ** 4 / 24, sp.series(sp.sin(x) - x, x, 0, 5).removeO() == -x ** 3 / 6]
V.cle(Q["b5"], b5)
V.ok(sp.diff(x ** 4, x).subs(x, 0) == 0 and sp.diff(x ** 4, x, 2).subs(x, 0) == 0
     and abs(POINTS["b5"][0] - POINTS["b5"][1]) < 1e-4,
     "b5 : 1 + 2h³ (degré impair) sans extremum ; x⁴ : f' = f'' = 0 et minimum ; cos x + x²/2 = 1 + x⁴/24 + o(x⁴)")

# ================================================================ quiz 3
V.titre("Quiz 3 : suites, développements asymptotiques")
noms = {"(\\ln n)^{20}": sp.log(n) ** 20, "n^5": n ** 5, "3^n": 3 ** n, "n!": sp.gamma(n + 1)}
vrai = ["(\\ln n)^{20}", "n^5", "3^n", "n!"]
V.ok(sp.limit(sp.log(n) ** 20 / n ** 5, n, oo) == 0 and sp.limit(n ** 5 / 3 ** n, n, oo) == 0
     and sp.limit(3 ** n / sp.gamma(n + 1), n, oo) == 0, "c1 : (ln n)²⁰ = o(n⁵), n⁵ = o(3ⁿ), 3ⁿ = o(n!)")
V.cle(Q["c1"], [[m.strip() for m in c.strip("$").split("\\ll")] == vrai for c in Q["c1"]["choix"]])
V.ok(all(set(m.strip() for m in c.strip("$").split("\\ll")) == set(noms) for c in Q["c1"]["choix"])
     and abs(POINTS["c1"][0][0] - math.log10(math.log(10) ** 20)) < 1e-9 and 10 ** POINTS["c1"][0][0] > math.factorial(10)
     and abs(10 ** POINTS["c1"][0][0] / 1.8e7 - 1) < 0.05 and abs(math.factorial(10) / 3.6e6 - 1) < 0.02,
     "c1 : choix = permutations des quatre termes ; pour n = 10, (ln n)²⁰ ≈ 1,8·10⁷ dépasse 10! ≈ 3,6·10⁶")
V.vf(Q["c2"], sp.limit((sp.sqrt(n ** 2 + 1) - n) * 2 * n, n, oo) == 1)
V.ok(abs(POINTS["c2"][1] - 0.99751) < 1e-5 and "0{,}997\\,5" in Q["c2"]["explication"], "c2 : quotient 0,997 5 pour n = 10")
tt = sp.Symbol("tt")
W = {k: sp.integrate(sp.sin(tt) ** k, (tt, 0, sp.pi / 2)) for k in range(6)}
V.saisies(Q["c3"], W[5])
V.ok(W[5] == sp.Rational(8, 15) and W[3] == sp.Rational(2, 3) and sp.simplify(5 * W[5] * W[4] - sp.pi / 2) == 0
     and W[4] == 3 * sp.pi / 16 and POINTS["c3"] == (sp.Rational(2, 3), sp.Rational(8, 15)),
     "c3 : W₃ = 2/3, W₅ = 8/15, W₄ = 3π/16 et 5W₅W₄ = π/2")
fc4 = [x / 2 + 2 / x, 2 / (1 + x), sp.sqrt(2 + x), 3 - 2 / x]
lc4 = [2, 1, 2, 2]
pred = []
for f_, l_ in zip(fc4, lc4):
    d1 = sp.diff(f_, x).subs(x, l_)
    pred.append(d1 * en if d1 != 0 else sp.diff(f_, x, 2).subs(x, l_) / 2 * en ** 2)
gc4 = [lire(g.split(",")[0].split("=")[1]) for g in Q["c4"]["gauche"]]
lus = [int(g.split("\\ell = ")[1].rstrip("$")) for g in Q["c4"]["gauche"]]
dc4 = [lire(d) for d in Q["c4"]["droite"]]
V.ok([sp.simplify(g - f_.subs(x, un)) == 0 for g, f_ in zip(gc4, fc4)] == [True] * 4 and lus == lc4
     and all(sp.simplify(f_.subs(x, l_) - l_) == 0 for f_, l_ in zip(fc4, lc4))
     and [sp.expand(p - d) for p, d in zip(pred, dc4)] == [0] * 4 and len(set(dc4)) == 4,
     "c4 : suites relues ; ℓ point fixe ; équivalents e²/4, −e/2, e/4, e/2 (paires relues dans l'ordre)")
num = []
for f_, l_, p in zip(fc4, lc4, pred):
    g = sp.lambdify(x, f_, "mpmath")
    u = mp.mpf(l_) + mp.mpf("0.3")
    for _ in range(4 if p.has(en ** 2) else 40):
        u0, u = u, g(u)
    num.append(float((u - l_) / sp.lambdify(en, p, "mpmath")(u0 - l_)))
V.ok(all(abs(r - 1) < 0.01 for r in num) and POINTS["c4"] == ((0, 0.5), (-0.5,), (0.25,), (0.5,)),
     f"c4 : itérations numériques, e(n+1)/équivalent ≈ 1 ({[round(r, 4) for r in num]}) ; tableau")
N = mp.mpf(10) ** 6
st = [abs(mp.loggamma(N + 1) - (N * mp.log(N) - N)) / mp.log(N) < 1,
      mp.exp(mp.loggamma(N + 1) - N * (mp.log(N) - 1)) < 2,
      None,
      abs(mp.exp(N * mp.log(N) - mp.loggamma(N + 1)) * mp.sqrt(2 * mp.pi * N) / mp.exp(N) - 1) < 1e-5,
      -math.log10(1 / 10) == 2]
b_ = sp.Symbol("b_")
gg = y + b_ * y ** 3
st[2] = sp.solve(sp.series(gg - gg ** 3, y, 0, 4).removeO().coeff(y, 3), b_) == [1]
V.cle(Q["c5"], st)
V.ok(all(abs(a / b - 1) < 0.02 and a > 5 for a, b in POINTS["c5"]) and POINTS["c5"][-1][0] > POINTS["c5"][0][0],
     "c5 : n!/(n/e)ⁿ croît comme √(2πn) (tableau) ; un équivalent sans √(2πn) est faux")

# ================================================================ épreuve
V.titre("Épreuve : f(x) = x + ln(1 + x²)")
f = x + sp.log(1 + x ** 2)
V.ok(norm("f(x) = x + \\ln\\left(1 + x^2\\right)") in norm(EXO["contexte"])
     and sp.simplify(sp.diff(f, x) - (1 + x) ** 2 / (1 + x ** 2)) == 0 and sp.limit(f, x, -oo) == -oo,
     "contexte : f' = (1 + x)²/(1 + x²) ≥ 0, nulle seulement en −1 ; limites ±∞ : bijection")
V.cle(Q["x1"], [sp.limit(sp.log(1 + x ** 2) / lire(c), x, oo) == 1 for c in Q["x1"]["choix"]])
V.ok(abs(POINTS["x1"][0] - 1) < 1e-4, "x1 : ln(1 + x²) ∼ 2 ln x (quotient ≈ 1 en x = 100)")
V.vf(Q["x2"], sp.limit(n * (n * f.subs(x, 1 / n) - 1), n, oo) == 1)
V.ok(abs(POINTS["x2"][1] - 0.995) < 1e-3 and "0{,}995" in Q["x2"]["explication"], "x2 : quotient ≈ 0,995 pour n = 10")
d4 = sp.diff(f, x, 4).subs(x, 0)
V.saisies(Q["x3"], d4)
V.ok(d4 == -12 and sp.series(f, x, 0, 5).removeO() == x + x ** 2 - x ** 4 / 2
     and [sp.diff(f, x, k).subs(x, 0) for k in range(5)] == [0, 1, 2, 0, -12]
     and [float(v) for v in POINTS["x3"][1]] == [0, 1, 2, 0, -12], "x3 : f = x + x² − x⁴/2 + o(x⁴), f⁽⁴⁾(0) = 24 × (−1/2) = −12")
sm1 = sp.series(f.subs(x, -1 + h), h, 0, 4).removeO()
V.ok(sp.simplify(sm1 - (sp.log(2) - 1 + h ** 3 / 6)) == 0
     and sp.expand(1 + (-1 + h) ** 2 - 2 * (1 - h + h ** 2 / 2)) == 0
     and sp.series(sp.log(1 - h + h ** 2 / 2), h, 0, 4).removeO() == -h + h ** 3 / 6
     and premiers_mots(Q["x4"]) == ["Poser", "Développer", "Ajouter", "Conclure"]
     and POINTS["x4"][1] < 0 < POINTS["x4"][2],
     "x4 : f(−1 + h) = ln 2 − 1 + h³/6 + o(h³) ; étapes dans l'ordre ; l'écart change de signe (schéma)")
x5 = [sp.series(f - x, x, 0, 3).removeO() == x ** 2,
      False,
      sp.diff(f, x).subs(x, -1) == 0 and sp.simplify(sp.diff(f, x, 2).subs(x, -1)) == 0,
      sp.diff(f, x, 2).subs(x, 0) == 1,
      sp.limit(f - x, x, oo) not in (oo, -oo)]
V.cle(Q["x5"], x5)
V.ok(sp.simplify(sp.diff(f, x, 3).subs(x, -1)) != 0 and POINTS["x5"][0] > 0 and POINTS["x5"][1] > 0,
     "x5 : f'''(−1) ≠ 0 (inflexion, pas d'extremum) ; f(x) − x > 0 de part et d'autre de 0")
a_, b2_, c_ = sp.symbols("a_ b2_ c_")
gx = a_ * y + b2_ * y ** 2 + c_ * y ** 3
ide = sp.expand(sp.series(f.subs(x, gx), y, 0, 4).removeO())
sol = sp.solve([ide.coeff(y, 1) - 1, ide.coeff(y, 2), ide.coeff(y, 3)], [a_, b2_, c_], dict=True)
V.saisies(Q["x6"], sol[0][c_])
V.ok(sol == [{a_: 1, b2_: -1, c_: 2}] and POINTS["x6"] == (1, -1, 2)
     and sp.expand(ide.coeff(y, 3) - (c_ + 2 * a_ * b2_)) == 0,
     "x6 : coefficient de y³ dans f(g(y)) = c + 2ab ; a = 1, b = −1, c = 2")


def xn(N):
    return mp.findroot(lambda s: s + mp.log(1 + s * s) - N, N)


G = [mp.mpf(10) ** k for k in (4, 8, 12)]
X_ = [xn(N) for N in G]
x7 = [all(v <= N for v, N in zip(X_, G)),
      all(abs(v / N - 1) < 1e-2 for v, N in zip(X_, G)) and abs(X_[-1] / G[-1] - 1) < 1e-10,
      all(abs(v - N) < 1e-3 for v, N in zip(X_, G)),
      all(abs(v - N + 2 * mp.log(N)) < 4 * mp.log(N) / N * 1.1 for v, N in zip(X_, G)),
      all(abs((v - N + mp.log(N)) / mp.log(N)) < 0.1 for v, N in zip(X_, G))]
V.cle(Q["x7"], x7)
V.ok([round(float(v), 6) for v in POINTS["x7"]] == [round(float(xn(N)), 6) for N in (10, 100, 1000)],
     "x7 : x₁₀, x₁₀₀, x₁₀₀₀ du tableau recalculés par mpmath")
T = [X_[k] - G[k] + 2 * mp.log(G[k]) for k in range(3)]
x8 = [all(abs(T[k] / lire(c).subs(n, G[k]).evalf(30) - 1) < 1e-3 for k in range(1, 3)) for c in Q["x8"]["choix"]]
V.cle(Q["x8"], x8)
V.ok(abs(POINTS["x8"][2] - 1.0049) < 1e-3 and "1{,}005" in Q["x8"]["explication"] and float(T[2] * G[2] / mp.log(G[2])) > 3.99,
     "x8 : tₙ/(4 ln n/n) ≈ 1,005 pour n = 1 000, → 1 (n = 10¹²)")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
