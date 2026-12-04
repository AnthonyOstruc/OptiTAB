# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fonctions d'une variable réelle : limites, continuité, dérivabilité » (MPSI, notion 463).

Limites (à gauche, à droite, en l'infini) par sympy.limit ; dichotomie refaite en fractions exactes ; bijection
x + eˣ (dérivée, limites, racine) ; demi-dérivées de |ln x| ; égalité des accroissements finis pour x³ ; vitesse
de la suite 1 + sin(x)/5 (point fixe par mpmath, rang par puissances exactes) ; encadrement de eˣ ; méthode de
Newton pour eˣ − 3 ; formule de Leibniz par dérivation directe ; e^{3it} ; convexité de ln(1 + x²) ; régularité
de √|x|, x² cos(1/x), x|x|, x²|x| ; inégalités de convexité ; épreuve (x/(eˣ − 1)) : prolongement, limites,
nombre dérivé, numérateur de f', valeurs remarquables, suite récurrente, vitesse, convexité ; valeurs des
figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import mpmath
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
I = sp.I
x = sp.symbols("x", real=True)
t = sp.symbols("t", real=True)
E = sp.E
mpmath.mp.dps = 40


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def nul(e):
    return sp.simplify(sp.expand(e)) == 0


GRILLE = [k / 50 for k in range(-250, 251) if k != 0]

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|dernière proposition|choix [A-E]\b")
V.ok(not [q["id"] for q in V.QUESTIONS if rang.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_464.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_402.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
P9 = V.QUIZ["parties"]
V.ok(len(P9) == 9 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P9)) and "## X." not in cours,
     "parties = titres du cours (I à IX)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P9[0:3], P9[3:6], P9[6:9]], "les trois quiz se partagent les neuf parties (3 + 3 + 3)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == [P9[0], P9[1], P9[3], P9[4], P9[5], P9[8]], "l'épreuve porte sur les parties I, II, IV, V, VI et IX")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "mathrm{i}", "i"), (BS + "mathrm{e}", "e"), (BS + "left", ""), (BS + "right", ""),
                   (BS + ",", ""), (BS + ";", ""), (BS + " ", ""), (BS + "displaystyle", ""), (BS + "lvert", "|"),
                   (BS + "rvert", "|"), (BS + "vert", "|")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["\\dfrac{\\sqrt{9 + x} - 3}{x}", "\\dfrac{\\sin(3x)}{x}", "x^2 - 10", "[3\\,;3{,}5]", "\\lim_{x \\to 3^-}",
           "\\sqrt{x}\\,\\ln x", "\\mathrm{e}^{1/x}", "x + \\mathrm{e}^x", "|\\ln x|", "x^3$ sur $[-1\\,;2]", "1 + \\dfrac{\\sin x}{5}",
           "1 + x\\,\\mathrm{e}^x", "\\mathrm{e}^x - 3", "x^2\\sin x", "\\mathrm{e}^{3\\mathrm{i}t}", "\\ln(1 + x^2)",
           "\\sqrt{|x|}", "x^2\\cos\\dfrac{1}{x}", "x\\,|x|", "x^2\\,|x|", "\\dfrac{2x}{\\pi}", "\\dfrac{x}{\\mathrm{e}^x - 1}",
           "0{,}42"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok(norm("\\ln(1 + 3x)") in norm(exos) and norm("x^3 + x - 1") in norm(cours) and norm("x\\,\\mathrm{e}^{2x}") in norm(cours),
     "sources relevées : ln(1 + 3x) (exercices), x³ + x − 1 et (x e^{2x})⁽ⁿ⁾ (cours) ; le quiz prend d'autres données")

# ================================================================ quiz 1
V.titre("Quiz 1 : limites et continuité")
L1 = sp.limit((sp.sqrt(9 + x) - 3) / x, x, 0)
V.ok(L1 == sp.Rational(1, 6) and sp.limit((sp.sqrt(9 + x) - 3) / x, x, 0, "-") == sp.Rational(1, 6)
     and nul(sp.diff(sp.sqrt(x), x).subs(x, 9) - sp.Rational(1, 6)), "a1 : limite 1/6 des deux côtés = dérivée de √ en 9")
V.cle(Q["a1"], [L1 == sp.Rational(1, 6), L1 == sp.Rational(1, 3), L1 == 0, L1 is sp.nan])
V.ok(POINTS["a1"] == (0.25, 0.125, 1 / 6), "a1 : pentes du schéma 1/4, 1/8 et 1/6")
L2 = sp.limit(sp.sin(3 * x) / x, x, 0)
V.vf(Q["a2"], L2 == 3 and sp.limit(sp.sin(3 * x) / x, x, 0, "-") == 3)
V.ok(all(abs(v - 3) < 1e-9 for v in POINTS["a2"]), "a2 : le schéma passe par (0 ; 3)")
a, b = Fr(3), Fr(7, 2)
bornes = [(a, b)]
k = 0
while b - a > Fr(1, 10 ** 4):
    m = (a + b) / 2
    a, b = (a, m) if m * m > 10 else (m, b)
    bornes.append((a, b))
    k += 1
V.saisies(Q["a3"], k, 0)
V.ok(k == 13 and b - a == Fr(1, 2 ** 14) and a * a < 10 < b * b and 2 ** 13 == 8192 and 2 ** 14 == 16384
     and f"{float(Fr(1, 16384)):.1e}" == "6.1e-05", "a3 : 13 étapes, longueur 1/16 384 ≈ 6,1 × 10⁻⁵, √10 toujours encadré")
V.ok([(float(p), float(q)) for p, q in bornes[:4]] == [(3, 3.5), (3, 3.25), (3.125, 3.25), (3.125, 3.1875)]
     and POINTS["a3"] == [(float(p), float(q)) for p, q in bornes[:4]], "a3 : premiers intervalles (texte et schéma)")
xp = sp.symbols("xp", positive=True)
lims = [sp.limit(sp.floor(x), x, 3, "-"), sp.limit(sp.sqrt(xp) * sp.log(xp), xp, 0, "+"), sp.limit(sp.exp(1 / x), x, 0, "+"),
        sp.limit(sp.Abs(x) / x, x, 0, "-")]
V.ok(lims == [2, 0, sp.oo, -1] and sp.floor(3) == 3, f"a4 : limites {lims} (⌊3⌋ = 3)")
V.ok(Q["a4"]["droite"] == ["$2$", "$0$", "$+\\infty$", "$-1$"] and "3^-" in Q["a4"]["gauche"][0] and "\\sqrt{x}\\,\\ln x" in Q["a4"]["gauche"][1]
     and "1/x" in Q["a4"]["gauche"][2] and "|x|" in Q["a4"]["gauche"][3], "a4 : paires relues dans l'ordre")
V.ok(POINTS["a4"] == (2, 3), "a4 : schéma")
fa = x + sp.exp(x)
al = sp.nsolve(fa, x, -0.5)
v5 = [sp.diff(fa, x) == 1 + sp.exp(x) and sp.limit(fa, x, -sp.oo) == -sp.oo and sp.limit(fa, x, sp.oo) == sp.oo,
      fa.subs(x, -1) < 0 < fa.subs(x, sp.Rational(-1, 2)) and -1 < al < -0.5,
      nul(fa.subs(x, 0) - 1) and nul(fa.subs(x, 1) - (1 + E)),
      False,
      False]
V.ok(f"{float(al):.3f}" == "-0.567" and f"{float(fa.subs(x, -1)):.2f}" == "-0.63" and f"{float(fa.subs(x, -0.5)):.2f}" == "0.11"
     and nul(fa.subs(x, -1) - (-1 + sp.exp(-1))), "a5 : α ≈ −0,567 ; f(−1) ≈ −0,63 ; f(−1/2) ≈ 0,11 ; f(]−1 ; 0[) = ]−1 + e⁻¹ ; 1[ (ouvert)")
V.cle(Q["a5"], v5)
V.ok(abs(POINTS["a5"][0] - float(al)) < 1e-9, "a5 : α du schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : dérivabilité et accroissements finis")
ld = sp.limit(sp.log(x) / (x - 1), x, 1, "+")
lg = sp.limit(-sp.log(x) / (x - 1), x, 1, "-")
V.cle(Q["b1"], [ld == 1 and lg == -1, ld == lg == 0, sp.limit(sp.Abs(sp.log(xp)), xp, 1) != 0, sp.oo in (abs(ld), abs(lg))])
V.ok(abs(POINTS["b1"][0] - 1) < 1e-5 and abs(POINTS["b1"][1] + 1) < 1e-5, "b1 : pentes 1 et −1 (schéma)")
pente = (sp.Integer(2) ** 3 - (-1) ** 3) / 3
sols = [c for c in sp.solve(sp.Eq(3 * x ** 2, pente), x) if -1 < c < 2]
V.vf(Q["b2"], len(sols) == 1)
V.ok(pente == 3 and sols == [1] and POINTS["b2"] == (3.0, [1.0]), "b2 : pente 3, c = 1 seul (c = −1 est une borne)")
g = 1 + sp.sin(x) / 5
ell = sp.nsolve(g - x, x, 1.2)
n3 = min(m for m in range(40) if Fr(1, 5 ** (m + 1)) <= Fr(1, 10 ** 6))
V.saisies(Q["b3"], n3, 0)
u = mpmath.mpf(1)
us = [u]
for _ in range(12):
    u = 1 + mpmath.sin(u) / 5
    us.append(u)
V.ok(n3 == 8 and 5 ** 8 == 390625 and 5 ** 9 == 1953125 and sp.Rational(4, 5) <= ell <= sp.Rational(6, 5) and abs(1 - ell) <= 0.2
     and abs(us[8] - ell) <= 1e-6 and f"{float(ell):.3f}" == "1.185" and f"{5 ** -9:.1e}" == "5.1e-07",
     "b3 : ℓ ≈ 1,185 ∈ [4/5 ; 6/5], |1 − ℓ| ≤ 1/5 ; 5⁻⁹ ≈ 5,1 × 10⁻⁷ : n = 8 (et |u₈ − ℓ| ≤ 10⁻⁶ en vrai)")
V.ok(all(abs(float(a_) - b_) < 1e-12 for a_, b_ in zip(us, POINTS["b3"][0])) and abs(POINTS["b3"][1] - float(ell)) < 1e-9,
     "b3 : escalier du schéma")
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == ["Soit", "L'égalité", "Comme", "On"]
     and all(math.exp(s) - 1 - s > 0 and 1 + s * math.exp(s) - math.exp(s) > 0 for s in [k / 100 for k in range(1, 800)])
     and nul(sp.diff(1 + x * sp.exp(x) - sp.exp(x), x) - x * sp.exp(x)),
     "b4 : étapes dans l'ordre ; 1 + x < eˣ < 1 + x eˣ pour x > 0 (contrôle numérique et dérivée x eˣ)")
V.ok(0 < POINTS["b4"][1] < 1.2 and abs(math.exp(POINTS["b4"][1]) - (math.exp(1.2) - 1) / 1.2) < 1e-12, "b4 : c du schéma dans ]0 ; x[")
Nn = x - (sp.exp(x) - 3) / sp.exp(x)
x1 = Nn.subs(x, 1)
l3 = sp.log(3)
xs = [mpmath.mpf(1)]
for _ in range(4):
    xs.append(xs[-1] - 1 + 3 * mpmath.exp(-xs[-1]))
err = [abs(v - mpmath.log(3)) for v in xs]
v5 = [nul(x1 - 3 / E), nul(Nn - (x - 1 + 3 * sp.exp(-x))), nul(sp.diff(Nn, x).subs(x, l3)), bool(x1 < l3),
      all(err[k + 1] / err[k] > 0.05 for k in range(3))]
V.cle(Q["b5"], v5)
V.ok(f"{float(x1):.4f}" == "1.1036" and f"{float(l3):.4f}" == "1.0986" and all(err[k + 1] / err[k] ** 2 < 1 for k in range(3))
     and all(abs(float(a_) - b_) < 1e-12 for a_, b_ in zip(xs, POINTS["b5"])),
     "b5 : x₁ ≈ 1,1036 > ln 3 ≈ 1,0986 ; e_{n+1} ≤ e_n² (quadratique) ; tableau du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : classe Cᵏ, fonctions complexes, convexité")
d5 = sp.diff(x ** 2 * sp.sin(x), x, 5).subs(x, 0)
V.cle(Q["c1"], [d5 == c for c in (-20, 20, 0, -10)])
V.ok(d5 == -20 and sum(POINTS["c1"]) == -20 and POINTS["c1"][2] == -20 and math.comb(5, 2) == 10, "c1 : (x² sin x)⁽⁵⁾(0) = −20 ; seul k = 2 compte")
fz = sp.exp(3 * I * t)
fp = sp.diff(fz, t)
V.vf(Q["c2"], not nul(sp.Abs(fp) - 3))
V.ok(nul(fz.subs(t, 0) - fz.subs(t, 2 * sp.pi / 3)) and nul(sp.simplify(sp.Abs(fp)) - 3)
     and sp.solve(sp.diff(sp.cos(3 * t), t), t) and nul(sp.diff(sp.cos(3 * t), t).subs(t, sp.pi / 3))
     and nul(sp.diff(sp.sin(3 * t), t).subs(t, sp.pi / 6)) and nul(sp.diff(sp.sin(3 * t), t).subs(t, sp.pi / 2))
     and all(abs(v - 3) < 1e-12 for v in POINTS["c2"]),
     "c2 : f(0) = f(2π/3), |f'| = 3 ; Re : c₁ = π/3, Im : c₂ = π/6 ou π/2 (dérivées nulles séparément)")
f3 = sp.log(1 + x ** 2)
d2 = sp.simplify(sp.diff(f3, x, 2))
conv = sp.solveset(d2 >= 0, x, sp.S.Reals)
V.ok(nul(d2 - 2 * (1 - x ** 2) / (1 + x ** 2) ** 2) and conv == sp.Interval(-1, 1), f"c3 : f'' = 2(1 − x²)/(1 + x²)², f'' ≥ 0 sur {conv}")
V.saisies(Q["c3"], conv.sup, 0)
V.ok(POINTS["c3"][0] == 0 and POINTS["c3"][1] == 0 and POINTS["c3"][2] > 0 > POINTS["c3"][3], "c3 : changement de signe de f'' en 1 (schéma)")
r1 = sp.limit(sp.sqrt(xp) / xp, xp, 0, "+")
r2 = sp.limit(xp * sp.cos(1 / xp), xp, 0, "+")
osc = [2 * s * math.cos(1 / s) + math.sin(1 / s) for s in (1 / (math.pi / 2 + 2 * 50 * math.pi), 1 / (3 * math.pi / 2 + 2 * 50 * math.pi))]
c4a = sp.diff(x * x, x), sp.diff(-x * x, x)
V.ok(r1 == sp.oo and r2 == 0 and osc[0] > 0.99 and osc[1] < -0.99, "c4 : √|x| tangente verticale ; x² cos(1/x) : f'(0) = 0 mais f' oscille entre ±1")
V.ok(c4a == (2 * x, -2 * x) and sp.diff(x ** 3, x, 2) == 6 * x and sp.diff(-x ** 3, x, 2) == -6 * x
     and sp.diff(x ** 3, x, 3) == 6 and sp.diff(-x ** 3, x, 3) == -6,
     "c4 : (x|x|)' = 2|x| (pentes 2 et −2 en 0) ; (x²|x|)'' = 6|x| (pentes 6 et −6 en 0)")
V.ok(Q["c4"]["gauche"] == ["$x \\mapsto \\sqrt{|x|}$", "$x \\mapsto x^2\\cos\\dfrac{1}{x}$", "$x \\mapsto x\\,|x|$", "$x \\mapsto x^2\\,|x|$"]
     and "non dérivable" in Q["c4"]["droite"][0] and "pas de classe $\\mathcal{C}^1$" in Q["c4"]["droite"][1]
     and "$\\mathcal{C}^1$" in Q["c4"]["droite"][2] and "$\\mathcal{C}^2$" in Q["c4"]["droite"][3], "c4 : paires relues dans l'ordre")
v5c = [all(math.log((a_ + b_) / 2) >= (math.log(a_) + math.log(b_)) / 2 - 1e-15 for a_ in (0.1, 1, 3, 7) for b_ in (0.2, 2, 5, 40)),
       POINTS["c5"] >= -1e-12,
       sp.diff(x ** 3, x, 2).subs(x, -1) >= 0,
       True,
       sp.diff(x * x ** 2, x, 2).subs(x, -1) >= 0]
V.cle(Q["c5"], v5c)
V.ok(sp.diff(x, x, 2) == 0 and sp.diff(x ** 2, x, 2) == 2 and sp.diff(sp.sin(x), x, 2).subs(x, sp.pi / 4) < 0,
     "c5 : x et x² convexes, leur produit x³ non ; sin concave sur [0 ; π/2] ; « convexe et majorée sur ℝ ⇒ constante » (théorème du cours admis)")

# ================================================================ épreuve
V.titre("Épreuve : la fonction x/(eˣ − 1)")
Fx = x / (sp.exp(x) - 1)
V.cle(Q["x1"], [sp.limit(Fx, x, 0) == c for c in (1, 0, E)] + [False])
V.ok(sp.limit(Fx, x, 0, "-") == 1 and all(abs(v - 1) < 1e-5 for v in POINTS["x1"]), "x1 : limite 1 des deux côtés (schéma)")
V.vf(Q["x2"], sp.limit(Fx, x, sp.oo) == 0 and sp.limit(Fx, x, -sp.oo) == sp.oo)
V.ok(sp.limit(Fx + x, x, -sp.oo) == 0 and nul(Fx + x - x * sp.exp(x) / (sp.exp(x) - 1)) and abs(POINTS["x2"][0]) < 1e-9
     and abs(POINTS["x2"][1]) < 1e-9, "x2 : f(x) + x = x eˣ/(eˣ − 1) → 0 en −∞ (asymptote y = −x)")
d0 = sp.limit((Fx - 1) / x, x, 0)
V.saisies(Q["x3"], d0, 0)
V.ok(d0 == sp.Rational(-1, 2) and sp.limit((Fx - 1) / x, x, 0, "-") == d0 and abs(POINTS["x3"][0] + 0.5) < 1e-4
     and nul(sp.series(sp.exp(x), x, 0, 3).removeO() - (1 + x + x ** 2 / 2)), "x3 : f'(0) = −1/2 des deux côtés")
Nx = sp.exp(x) - 1 - x * sp.exp(x)
V.ok(nul(sp.diff(Fx, x) - Nx / (sp.exp(x) - 1) ** 2) and nul(sp.diff(Nx, x) + x * sp.exp(x)) and Nx.subs(x, 0) == 0
     and all(float(Nx.subs(x, s)) < 0 for s in GRILLE[::10]) and max(POINTS["x4"]) <= 1e-15,
     "x4 : f' = N/(eˣ − 1)², N' = −x eˣ, N(0) = 0, N < 0 ailleurs")
V.ok([e.split()[0] for e in Q["x4"]["etapes"]] == ["Pour", "$N'(x)", "$N(0)", "Donc"], "x4 : étapes dans l'ordre logique")
L2_ = sp.log(2)
V.ok(nul(Fx.subs(x, L2_) - L2_) and nul(Fx.subs(x, -L2_) - 2 * L2_) and nul(sp.diff(Fx, x).subs(x, L2_) - (1 - 2 * L2_))
     and nul(Fx + x / 2 - x / 2 * (sp.exp(x) + 1) / (sp.exp(x) - 1)) and nul((Fx + x / 2).subs(x, -x) - (Fx + x / 2))
     and f"{float(1 - 2 * L2_):.3f}" == "-0.386", "x5 : f(ln 2) = ln 2, f(−ln 2) = 2 ln 2, f'(ln 2) = 1 − 2 ln 2 ≈ −0,386 ; f + x/2 paire")
V.ok(Q["x5"]["droite"] == ["$\\ln 2$", "$2\\ln 2$", "$1 - 2\\ln 2$", "$\\dfrac{x}{2} \\times \\dfrac{\\mathrm{e}^x + 1}{\\mathrm{e}^x - 1}$"]
     and Q["x5"]["gauche"][:3] == ["$f(\\ln 2)$", "$f(-\\ln 2)$", "$f'(\\ln 2)$"], "x5 : paires relues dans l'ordre")
V.ok(abs(POINTS["x5"][0] - math.log(2)) < 1e-12 and abs(POINTS["x5"][1] - 2 * math.log(2)) < 1e-12
     and abs(POINTS["x5"][2] - (1 - 2 * math.log(2))) < 1e-6, "x5 : schéma")
Fp = sp.diff(Fx, x)
Fpp = sp.diff(Fx, x, 2)
V.ok(all(float(Fpp.subs(x, s)) > 0 for s in GRILLE[::5]) and float(Fx.subs(x, sp.Rational(1, 2))) <= 1 and float(Fx.subs(x, 1)) >= 0.5
     and abs(float(Fp.subs(x, sp.Rational(1, 2)))) <= 0.42 and abs(float(Fp.subs(x, 1))) <= 0.42
     and f"{float(Fp.subs(x, sp.Rational(1, 2))):.4f}" == "-0.4174",
     "x6 : f'' > 0 (f' croissante) ; f([1/2 ; 1]) ⊂ [1/2 ; 1] ; |f'| ≤ |f'(1/2)| ≈ 0,4174 ≤ 0,42")
mpF = lambda s: s / mpmath.expm1(s)  # noqa: E731
uu = [mpmath.mpf(1)]
for _ in range(60):
    uu.append(mpF(uu[-1]))
dl = [v - mpmath.log(2) for v in uu]
alt = all(dl[k] * dl[k + 1] < 0 for k in range(40))
V.cle(Q["x6"], [alt and abs(dl[60]) < 1e-20, all(uu[k + 1] < uu[k] for k in range(40)), abs(uu[60] - 1) < 1e-6, False])
V.ok([f"{float(v):.3f}" for v in uu[1:4]] == ["0.582", "0.737", "0.676"] and all(abs(float(a_) - b_) < 1e-12 for a_, b_ in zip(uu, POINTS["x6"])),
     "x6 : u₁ ≈ 0,582, u₂ ≈ 0,737, u₃ ≈ 0,676 ; escargot du schéma")
c7 = 1 - math.log(2)
n7 = min(m for m in range(60) if 0.42 ** m * c7 <= 1e-6)
V.saisies(Q["x7"], n7, 0)
V.ok(n7 == 15 and f"{math.log(1e-6 / c7) / math.log(0.42):.2f}" == "14.56" and f"{0.42 ** 14 * c7:.1e}" == "1.6e-06"
     and f"{0.42 ** 15 * c7:.1e}" == "6.8e-07" and f"{-math.log10(0.42):.2f}" == "0.38" and POINTS["x7"][2][0] == 15,
     "x7 : n ≥ 14,56 ; 0,42¹⁴(1 − ln 2) ≈ 1,6 × 10⁻⁶ ; 0,42¹⁵(1 − ln 2) ≈ 6,8 × 10⁻⁷ ; 0,38 décimale par pas")
s8 = Fx.subs(x, 1) + Fx.subs(x, -1)
v8 = [all(float(Fx.subs(x, s)) >= 1 - s / 2 for s in GRILLE[::5]),
      all(float(Fx.subs(x, (p + q) / 2)) <= (float(Fx.subs(x, p)) + float(Fx.subs(x, q))) / 2 + 1e-12 for p in (-3, -1, 0.5) for q in (-2, 1, 4) if p != -q),
      all(float(Fpp.subs(x, s)) > 0 for s in GRILLE[::5]),
      False,
      bool(s8 <= 2)]
V.cle(Q["x8"], v8)
V.ok(nul(s8 - (E + 1) / (E - 1)) and f"{float(s8):.2f}" == "2.16" and abs(POINTS["x8"][2] - float(s8) / 2) < 1e-12,
     "x8 : f(1) + f(−1) = (e + 1)/(e − 1) ≈ 2,16 > 2 ; milieu de la corde du schéma")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
