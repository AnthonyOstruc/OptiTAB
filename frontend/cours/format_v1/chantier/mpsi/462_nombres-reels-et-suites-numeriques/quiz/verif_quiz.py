# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Nombres réels et suites numériques » (MPSI, notion 462).

Rationalité par sympy ; borne supérieure par fractions exactes et limites ; valeurs décimales approchées par
partie entière exacte ; monotonie par quotients exacts ; rangs explicites par recherche exhaustive en fractions ;
limites par sympy.limit ; suites adjacentes en fractions exactes et ζ(3) ; suites extraites de cos(2nπ/3) ;
suite arithmético-géométrique et récurrence d'ordre 2 en entiers exacts ; suite géométrique complexe ; épreuve
(Héron pour √11) : point fixe, identités par sympy, termes exacts, convergence, vitesse (fractions et mpmath à
60 chiffres), borne inférieure, valeur décimale par racine carrée entière ; valeurs des figures relues dans
POINTS ; données absentes du cours, des exercices et de la fiche.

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
n = sp.symbols("n", positive=True, integer=True)
x = sp.symbols("x", positive=True)
mpmath.mp.dps = 60


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def nul(e):
    return sp.simplify(sp.expand(e)) == 0


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_463.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_401.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
P10 = V.QUIZ["parties"]
V.ok(len(P10) == 10 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P10)) and "## XI." not in cours,
     "parties = titres du cours (I à X)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P10[0:3], P10[3:6], P10[6:10]], "les trois quiz se partagent les dix parties (3 + 3 + 4)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == [P10[1], P10[2], P10[3], P10[4], P10[5], P10[9]], "l'épreuve porte sur les parties II, III, IV, V, VI et X")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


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
DONNEES = ["\\dfrac{2}{9} + \\sqrt{3}", "\\sqrt{48} - 4\\sqrt{3}", "\\dfrac{\\sqrt{45}}{\\sqrt{20}}",
           "\\left(2 + \\sqrt{7}\\right)\\left(2 - \\sqrt{7}\\right)", "\\dfrac{3n}{n + 4}", "\\dfrac{5}{13}", "x^2 \\lt 6",
           "\\dfrac{(-1)^n}{n},", "\\mathbb{Z} \\cap \\left]-\\infty\\,;\\dfrac{5}{2}\\right[", "1 - 3^{-n}",
           "\\left]0{,}001\\,;0{,}002\\right[", "\\dfrac{3^n}{n!}", "u_n \\gt 2{,}9", "\\dfrac{4n - 1}{n + 2}",
           "\\sqrt{4n^2 + n} - 2n", "\\left(1 + \\dfrac{2}{n}\\right)^n", "\\lfloor n\\sqrt{3}\\rfloor", "\\dfrac{n^2 + 2^n}{3^n}",
           "\\dfrac{1}{k^3}", "a_n + \\dfrac{1}{2n^2}", "\\sin\\dfrac{n\\pi}{2} + \\dfrac{1}{n + 1}", "\\dfrac{2}{3}u_n + 1", "5u_{n+1} - 6u_n",
           "\\dfrac{1 + \\mathrm{i}}{3}", "x + \\dfrac{11}{x}", "\\dfrac{79\\,201}{23\\,880}"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok("Héron" not in tout and norm("sqrt{11}") not in norm(tout) and norm("\\sqrt{7}") in norm(exos),
     "épreuve : √11 et la méthode de Héron absents des sources (les exercices approchent √7 autrement)")

# ================================================================ quiz 1
V.titre("Quiz 1 : nombres réels, borne supérieure, densité")
ch1 = [sp.Rational(2, 9) + sp.sqrt(3), sp.sqrt(48) - 4 * sp.sqrt(3), sp.sqrt(45) / sp.sqrt(20), sp.expand((2 + sp.sqrt(7)) * (2 - sp.sqrt(7)))]
V.ok([sp.nsimplify(c) for c in ch1[1:]] == [0, sp.Rational(3, 2), -3] and ch1[0].is_rational is False and sp.sqrt(3).is_rational is False,
     "a1 : √48 − 4√3 = 0, √45/√20 = 3/2, (2 + √7)(2 − √7) = −3 ; 2/9 + √3 irrationnel")
V.cle(Q["a1"], [c.is_rational is False for c in ch1])
V.ok(POINTS["a1"] == (0, -3, Fr(3, 2)), "a1 : valeurs rangées dans le schéma")
A2 = [Fr(3 * k, k + 4) for k in range(5000)]
V.ok(all(a < 3 for a in A2) and all(a < b for a, b in zip(A2, A2[1:])) and sp.limit(3 * n / (n + 4), n, sp.oo) == 3
     and all(Fr(3 * k, k + 4) == 3 - Fr(12, k + 4) for k in range(50)), "a2 : 3n/(n + 4) = 3 − 12/(n + 4) < 3, strictement croissante, de limite 3")
V.vf(Q["a2"], any(a == 3 for a in A2))
V.ok(all(abs(a - float(b)) < 1e-12 for a, b in zip(POINTS["a2"], A2)), "a2 : points du schéma")
d3 = Fr(math.floor(Fr(5000, 13)), 1000)
V.saisies(Q["a3"], d3, 0)
V.ok(d3 == Fr(384, 1000) and 13 * 384 == 4992 and Fr(5000, 13) - 384 == Fr(8, 13) and d3 <= Fr(5, 13) < d3 + Fr(1, 1000)
     and POINTS["a3"][1] == 384, "a3 : ⌊5000/13⌋ = 384 (reste 8/13) ; 0,384 ≤ 5/13 < 0,385")
sup_a4 = [sp.sqrt(6), max(Fr((-1) ** k, k) for k in range(1, 2000)), max(k for k in range(-50, 50) if k < Fr(5, 2)), sp.Integer(1)]
V.ok(sup_a4[1] == Fr(1, 2) and sup_a4[2] == 2 and all(1 - Fr(1, 3 ** k) < 1 for k in range(60)) and sp.limit(1 - 3 ** (-n), n, sp.oo) == 1
     and sp.sqrt(6).is_rational is False and float(sp.sqrt(6)) ** 2 - 6 < 1e-12, "a4 : bornes √6 (non rationnelle), 1/2 (en n = 2), 2, 1 (non atteinte)")
V.ok(Q["a4"]["droite"] == ["$\\sqrt{6}$", "$\\dfrac{1}{2}$", "$2$", "$1$"] and "x^2 \\lt 6" in Q["a4"]["gauche"][0]
     and "(-1)^n" in Q["a4"]["gauche"][1] and "\\mathbb{Z}" in Q["a4"]["gauche"][2] and "3^{-n}" in Q["a4"]["gauche"][3],
     "a4 : paires relues dans l'ordre")
V.ok(abs(POINTS["a4"][0] - math.sqrt(6)) < 1e-12 and POINTS["a4"][1] == 0.5 and POINTS["a4"][2] == 2 and max(POINTS["a4"][3]) < 1,
     "a4 : schéma (√6, 1/2, 2, points < 1)")
irr = sp.Rational(1, 1000) + sp.sqrt(2) / 10000
v5 = [True, True,
      (sp.sqrt(3) + (1 - sp.sqrt(3))).is_rational is not True,
      all((r * sp.sqrt(2)).is_rational is False for r in (sp.Rational(3, 7), sp.Rational(-5, 2), 4)),
      not (irr.is_rational is False and 0.001 < float(irr) < 0.002)]
V.cle(Q["a5"], v5)
V.ok((sp.sqrt(3) + (1 - sp.sqrt(3))) == 1 and irr.is_rational is False and 0.001 < float(irr) < 0.002 and f"{float(irr):.6f}" == "0.001141"
     and abs(POINTS["a5"][0] - float(irr)) < 1e-15 and 0.001 < POINTS["a5"][1] < 0.002,
     "a5 : √3 + (1 − √3) = 1 ; 0,001 + √2/10 000 ≈ 0,001 141 irrationnel dans ]0,001 ; 0,002[ (schéma)")

# ================================================================ quiz 2
V.titre("Quiz 2 : suites, limites, monotonie")
U1 = [Fr(3 ** k, math.factorial(k)) for k in range(80)]
n0 = min(m for m in range(70) if all(U1[k + 1] <= U1[k] for k in range(m, 79)))
V.ok(all(U1[k + 1] / U1[k] == Fr(3, k + 1) for k in range(79)) and U1[2] == U1[3] == Fr(9, 2) and U1[2] > U1[1], "b1 : u_{n+1}/u_n = 3/(n + 1) ; u₂ = u₃ = 9/2 > u₁")
V.ok(Q["b1"]["choix"][:3] == ["$n_0 = 2$", "$n_0 = 3$", "$n_0 = 0$"], "b1 : choix relus")
V.cle(Q["b1"], [n0 == 2, n0 == 3, n0 == 0, False])
V.ok(all(abs(a - float(b)) < 1e-12 for a, b in zip(POINTS["b1"], U1)), "b1 : points du schéma")
ex2, N2 = POINTS["b2"]
V.vf(Q["b2"], all(abs(v - 3) <= 0.05 for v in ex2[N2:]) and 3 - 0.05 > 2.9)
V.ok(N2 == 8 and abs(ex2[7] - 3) > 0.05 and min(ex2[:N2]) < 2.9 and all(abs(v - (3 + 0.44 * (-1) ** k / (k + 1))) < 1e-15 for k, v in enumerate(ex2)),
     "b2 : l'exemple du schéma entre dans la bande au rang 8, et certains premiers termes sont sous 2,9")
U3 = lambda k: Fr(4 * k - 1, k + 2)  # noqa: E731
N3 = min(m for m in range(2000) if all(abs(U3(k) - 4) <= Fr(1, 10) for k in range(m, 20000)))
V.saisies(Q["b3"], N3, 0)
V.ok(N3 == 88 and all(U3(k) - 4 == -Fr(9, k + 2) for k in range(300)) and abs(U3(87) - 4) > Fr(1, 10) and abs(U3(88) - 4) == Fr(1, 10)
     and POINTS["b3"] == (float(U3(87)), float(U3(88))), "b3 : |u_n − 4| = 9/(n + 2) ; rang 88 (égalité), 87 ne convient pas (schéma)")
lims = [sp.limit(sp.sqrt(4 * n ** 2 + n) - 2 * n, n, sp.oo), sp.limit((1 + 2 / n) ** n, n, sp.oo), None,
        sp.limit((n ** 2 + 2 ** n) / 3 ** n, n, sp.oo)]
V.ok(lims[0] == sp.Rational(1, 4) and lims[1] == sp.E ** 2 and lims[3] == 0
     and all(0 <= sp.sqrt(3) - sp.Rational(math.isqrt(3 * m * m), m) < sp.Rational(1, m) for m in (10, 1000, 10 ** 6)),
     "b4 : limites 1/4, e², 0 (sympy) ; ⌊n√3⌋/n à moins de 1/n de √3")
V.ok(Q["b4"]["droite"] == ["$\\dfrac{1}{4}$", "$\\mathrm{e}^2$", "$\\sqrt{3}$", "$0$"] and "4n^2 + n" in Q["b4"]["gauche"][0]
     and "\\dfrac{2}{n}" in Q["b4"]["gauche"][1] and "n\\sqrt{3}" in Q["b4"]["gauche"][2] and "2^n" in Q["b4"]["gauche"][3],
     "b4 : paires relues dans l'ordre")
V.ok(abs(POINTS["b4"][1] - math.e ** 2) < 1e-12 and POINTS["b4"][0] == 0.25, "b4 : tableau du schéma")
a5 = [None, Fr(1)]
for m in range(2, 300):
    a5.append(a5[-1] + Fr(1, m ** 3))
b5 = [None] + [a5[m] + Fr(1, 2 * m * m) for m in range(1, 300)]
z3 = sp.zeta(3)
db = sp.simplify(1 / (n + 1) ** 3 + 1 / (2 * (n + 1) ** 2) - 1 / (2 * n ** 2) + (3 * n + 1) / (2 * n ** 2 * (n + 1) ** 3))
v5b = [all(a5[m + 1] > a5[m] for m in range(1, 299)),
       all(b5[m + 1] >= b5[m] for m in range(1, 299)),
       all(b5[m] > a5[m] for m in range(1, 300)) and all(float(a5[m]) <= float(z3) <= float(b5[m]) for m in range(1, 300)),
       Fr(9, 8) <= Fr(str(float(z3))) <= Fr(5, 4),
       abs(float(z3) - 1.5) < 1e-9]
V.cle(Q["b5"], v5b)
V.ok(db == 0 and a5[2] == Fr(9, 8) and b5[2] == Fr(5, 4) and abs(float(z3) - 1.2020569) < 1e-7
     and all(b5[m] - a5[m] == Fr(1, 2 * m * m) for m in range(1, 50)), "b5 : b_{n+1} − b_n = −(3n + 1)/(2n²(n + 1)³) ; a₂ = 9/8, b₂ = 5/4 ; ℓ = ζ(3) ≈ 1,202")
pa, pb, pl = POINTS["b5"]
V.ok(all(abs(pa[m - 1] - float(a5[m])) < 1e-12 and abs(pb[m - 1] - float(b5[m])) < 1e-12 for m in range(1, 9)) and abs(pl - float(z3)) < 1e-9,
     "b5 : points et limite du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : suites extraites, complexes et récurrentes")
c1v = [sp.sin(k * sp.pi / 2) + sp.Rational(1, k + 1) for k in range(400)]
lim_ext = [sp.limit(sp.sin((4 * n + r) * sp.pi / 2) + 1 / (4 * n + r + 1), n, sp.oo) for r in range(4)]
V.ok(lim_ext == [0, 1, 0, -1] and all(c1v[2 * k] == sp.Rational(1, 2 * k + 1) for k in range(100))
     and all(c1v[4 * k + 1] == 1 + sp.Rational(1, 4 * k + 2) and c1v[4 * k + 3] == -1 + sp.Rational(1, 4 * k + 4) for k in range(50)),
     "c1 : u_{2n} = 1/(2n + 1) → 0, u_{4n+1} → 1, u_{4n+3} → −1 (valeurs exactes, sympy)")
V.cle(Q["c1"], [len(set(lim_ext)) > 1, False, False, False])
V.ok(all(abs(a - float(b)) < 1e-12 for a, b in zip(POINTS["c1"], c1v)), "c1 : points du schéma")
d_c2 = POINTS["c2"]
V.vf(Q["c2"], all(0 <= math.sqrt(3) - v < 10 ** -k for k, v in enumerate(d_c2)))
V.ok([round(v, 6) for v in d_c2[:4]] == [1, 1.7, 1.73, 1.732] and all(math.isqrt(3 * 10 ** (2 * k)) == round(v * 10 ** k) for k, v in enumerate(d_c2)),
     "c2 : d_n = ⌊10ⁿ√3⌋/10ⁿ : 1 ; 1,7 ; 1,73 ; 1,732 (racine carrée entière)")
U5 = [Fr(5)]
for _ in range(60):
    U5.append(Fr(2, 3) * U5[-1] + 1)
n3 = min(k for k in range(61) if abs(U5[k] - 3) <= Fr(1, 100))
V.saisies(Q["c3"], n3, 0)
V.ok(n3 == 14 and all(U5[k] == 3 + 2 * Fr(2, 3) ** k for k in range(61)) and abs(math.log(200) / math.log(1.5) - 13.07) < 0.005
     and f"{2 * (2 / 3) ** 13:.4f}" == "0.0103" and f"{2 * (2 / 3) ** 14:.4f}" == "0.0069",
     "c3 : u_n = 3 + 2(2/3)ⁿ ; n ≥ ln 200 / ln(3/2) ≈ 13,07 ; 0,0103 puis 0,0069")
V.ok(all(abs(float(a) - b) < 1e-12 for a, b in zip(U5[:5], POINTS["c3"][0])) and len(POINTS["c3"][0]) == 5, "c3 : marches de l'escalier du schéma")
U4 = [2, 7]
for _ in range(40):
    U4.append(5 * U4[-1] - 6 * U4[-2])
V.ok(all(U4[k] == 3 ** (k + 1) - 2 ** k for k in range(42)) and set(sp.solve(sp.Symbol("r") ** 2 - 5 * sp.Symbol("r") + 6)) == {2, 3}
     and sp.solve([sp.Symbol("l") + sp.Symbol("m") - 2, 2 * sp.Symbol("l") + 3 * sp.Symbol("m") - 7]) == {sp.Symbol("l"): -1, sp.Symbol("m"): 3},
     "c4 : racines 2 et 3, λ = −1, μ = 3 ; u_n = 3^{n+1} − 2ⁿ pour n ≤ 41")
V.ok([e.split()[0] for e in Q["c4"]["etapes"]] == ["Écrire", "Ses", "Traduire", "Résoudre", "Contrôler"] and U4[2] == 23,
     "c4 : étapes dans l'ordre logique ; contrôle u₂ = 23")
V.ok(POINTS["c4"] == (U4[:5], [3 ** (k + 1) - 2 ** k for k in range(5)]), "c4 : tableau du schéma")
q = (1 + I) / 3
z = [sp.expand(q ** k) for k in range(40)]
v5c = [all(nul(sp.Abs(zk) ** 2 - sp.Rational(2, 9) ** k) for k, zk in enumerate(z[:20])),
       z[4] == sp.Rational(4, 81),
       nul(1 / (1 - q) - (6 + 3 * I) / 5) and abs(complex(sum(z)) - (1.2 + 0.6j)) < 1e-9,
       all(sp.re(z[k + 1]) <= sp.re(z[k]) for k in range(20)) or all(sp.re(z[k + 1]) >= sp.re(z[k]) for k in range(20)),
       float(sp.Abs(z[39])) < 1e-5]
V.cle(Q["c5"], v5c)
V.ok(z[4] == -sp.Rational(4, 81) and [sp.re(z[k]) for k in range(5)] == [1, sp.Rational(1, 3), 0, -sp.Rational(2, 27), -sp.Rational(4, 81)]
     and abs(POINTS["c5"][0] - complex(-4 / 81, 0)) < 1e-15 and abs(POINTS["c5"][1] - (1.2 + 0.6j)) < 1e-3,
     "c5 : z₄ = −4/81 ; Re z_n = 1, 1/3, 0, −2/27, −4/81 ; sommes vers (6 + 3i)/5 (schéma)")

# ================================================================ épreuve
V.titre("Épreuve : méthode de Héron pour √11")
f = (x + 11 / x) / 2
R11 = sp.sqrt(11)
V.ok(sp.solveset(sp.Eq(f, x), x, sp.Interval.open(0, sp.oo)) == sp.FiniteSet(R11), "x1 : f(x) = x a pour seule solution √11 sur ]0 ; +∞[")
V.ok(Q["x1"]["choix"] == ["$\\sqrt{11}$", "$\\dfrac{11}{2}$", "$11$", "$\\dfrac{\\sqrt{11}}{2}$"], "x1 : choix relus")
V.cle(Q["x1"], [nul(c - R11) for c in (R11, sp.Rational(11, 2), sp.Integer(11), R11 / 2)])
V.ok(abs(POINTS["x1"][0] - math.sqrt(11)) < 1e-12 and abs(POINTS["x1"][1] - math.sqrt(11)) < 1e-12, "x1 : point fixe du schéma")
V.vf(Q["x2"], nul(f - R11 - (x - R11) ** 2 / (2 * x)) and sp.solveset(f - R11 < 0, x, sp.Interval.open(0, sp.oo)) == sp.S.EmptySet)
V.ok(POINTS["x2"] >= -1e-12, "x2 : courbe du schéma au-dessus de y = √11")
u = [Fr(3)]
for _ in range(8):
    u.append((u[-1] + Fr(11) / u[-1]) / 2)
V.saisies(Q["x3"], u[2], 0.000001)
V.ok(u[1] == Fr(10, 3) and u[2] == Fr(199, 60) and POINTS["x3"] == u[:3] and f"{float(u[2]):.6f}" == "3.316667"
     and f"{math.sqrt(11):.6f}" == "3.316625" and abs(float(u[2]) - math.sqrt(11) - 4.2e-5) < 0.05e-5,
     "x3 : u₁ = 10/3, u₂ = 199/60 ≈ 3,316 667 ; √11 ≈ 3,316 625 ; écart ≈ 4,2 × 10⁻⁵")
ident = [nul(f - x - (11 - x ** 2) / (2 * x)), nul(f - R11 - (x - R11) ** 2 / (2 * x)), nul(sp.diff(f, x) - (x ** 2 - 11) / (2 * x ** 2)),
         nul(f.subs(x, 11 / x) - f)]
V.ok(all(ident), "x4 : f(x) − x, f(x) − √11, f'(x) et f(11/x) = f(x) vérifiés (sympy)")
V.ok(Q["x4"]["gauche"] == ["$f(x) - x$", "$f(x) - \\sqrt{11}$", "$f'(x)$", "$f\\left(\\dfrac{11}{x}\\right)$"]
     and Q["x4"]["droite"] == ["$\\dfrac{11 - x^2}{2x}$", "$\\dfrac{\\left(x - \\sqrt{11}\\right)^2}{2x}$", "$\\dfrac{x^2 - 11}{2x^2}$", "$f(x)$"],
     "x4 : paires relues dans l'ordre")
V.ok(POINTS["x4"] == (3.75, 3.75) and Fr(2) + Fr(11, 2) == Fr(15, 2), "x4 : f(2) = f(5,5) = 3,75 (schéma)")
s11 = mpmath.sqrt(11)
V.ok(u[0] ** 2 < 11 and all(u[k] ** 2 > 11 for k in range(1, 9)) and all(u[k + 1] < u[k] for k in range(1, 8))
     and all(u[k + 1] - u[k] == (11 - u[k] ** 2) / (2 * u[k]) for k in range(8)),
     "x5 : u₀ < √11 ; u_n > √11 et décroissante à partir du rang 1 ; u_{n+1} − u_n = (11 − u_n²)/(2u_n)")
V.ok([e.split()[0] for e in Q["x5"]["etapes"]] == ["Pour", "Pour", "Décroissante", "$f$", "Donc"]
     and "minorée" in Q["x5"]["etapes"][0] and "décroît" in Q["x5"]["etapes"][1], "x5 : étapes dans l'ordre logique")
V.ok(len(POINTS["x5"]) == 4 and all(abs(float(a) - b) < 1e-12 for a, b in zip(u[:4], POINTS["x5"])), "x5 : escalier du schéma")
e = [mpmath.mpf(v.numerator) / v.denominator - s11 for v in u]
V.ok(all(abs(e[k + 1] - e[k] ** 2 / (2 * (mpmath.mpf(u[k].numerator) / u[k].denominator))) < mpmath.mpf(10) ** -55 for k in range(1, 4))
     and 2 * math.sqrt(11) > 6 and 0 <= e[2] <= mpmath.mpf(10) ** -4, "x6 : e_{n+1} = e_n²/(2u_n), 2√11 > 6, 0 ≤ e₂ ≤ 10⁻⁴")
b3_ = Fr(1, 10 ** 8) / 6
b4_ = b3_ ** 2 / 6
k6 = max(k for k in range(40) if b4_ <= Fr(1, 10 ** k))
V.saisies(Q["x6"], k6, 0)
V.ok(k6 == 18 and b4_ == Fr(1, 10 ** 16 * 216) and f"{float(b4_):.1e}" == "4.6e-19" and f"{float(b3_):.1e}" == "1.7e-09"
     and POINTS["x6"] == (float(b3_), float(b4_)), "x6 : e₃ ≤ 10⁻⁸/6 ≈ 1,7 × 10⁻⁹, e₄ ≤ 10⁻¹⁶/216 ≈ 4,6 × 10⁻¹⁹ : k = 18")
V.ok([mpmath.nstr(e[k], 2) for k in (2, 3, 4)] == ["4.2e-5", "2.6e-10", "1.1e-20"], "x6 : valeurs réelles e₂, e₃, e₄ du tableau")
v7 = [all(isinstance(v, Fr) for v in u),
      all(u[k] ** 2 > 11 for k in range(1, 9)) and abs(e[8]) < mpmath.mpf(10) ** -50,
      R11.is_rational is not False,
      R11.is_rational is not False,
      all(abs(e[k]) < 10 ** -k for k in range(3, 9))]
V.cle(Q["x7"], v7)
V.ok(R11.is_rational is False and POINTS["x7"] == [True, True, False, False, True], "x7 : √11 irrationnel ; verdicts du schéma")
V.ok(u[3] == Fr(79201, 23880) and 0 <= e[3] <= 2 * mpmath.mpf(10) ** -9 and math.isqrt(11 * 10 ** 12) == 3316624
     and f"{float(u[3]):.8f}" == "3.31662479", "x8 : u₃ = 79 201/23 880 ≈ 3,316 624 79 ; 0 ≤ u₃ − √11 ≤ 2 × 10⁻⁹ ; ⌊10⁶√11⌋ = 3 316 624")
ch8 = [Fr(c.replace("$", "").replace("{,}", ".").replace("\\,", "")) for c in Q["x8"]["choix"]]
V.cle(Q["x8"], [c == Fr(3316624, 10 ** 6) for c in ch8])
lo = mpmath.mpf(u[3].numerator) / u[3].denominator - 2 * mpmath.mpf(10) ** -9
V.ok(lo >= mpmath.mpf("3.316624") and mpmath.mpf(u[3].numerator) / u[3].denominator < mpmath.mpf("3.316625")
     and mpmath.nstr(lo, 10) == "3.316624789", "x8 : tout l'encadrement [u₃ − 2 × 10⁻⁹ ; u₃] est dans [3,316 624 ; 3,316 625[")
V.ok(abs(POINTS["x8"][0] - float(u[3])) < 1e-15, "x8 : schéma")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
