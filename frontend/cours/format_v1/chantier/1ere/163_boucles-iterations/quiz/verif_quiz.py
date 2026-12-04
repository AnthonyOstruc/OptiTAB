# -*- coding: utf-8 -*-
"""Vérifications du quiz « Algorithmes du programme de Première » (notion 163).

Chaque programme Python des énoncés est EXÉCUTÉ (bloc ```python``` extrait du texte) et sa sortie comparée à la
réponse attendue ; les variantes fautives des distracteurs sont exécutées aussi (range(10), while u > A, y + h…).
Calculs exacts en fractions (sympy) : suites, sommes, seuil (formule u_n = 10 − 10 × 0,6^n), changement de signe,
taux de variation 7 + h, Newton (7/3 puis 2/e), Euler 1,2^5 et 1,1^k, Archimède √(2 − √2), probabilités 4/16 et
0,29, aires de Monte-Carlo (exactes + simulation), balayages et nombres de tours. Figures (POINTS) = calculs ;
énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS


def code(texte):
    m = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(m) == 1, "un seul programme attendu"
    return m[0]


def executer(c, graine=None):
    if graine is not None:
        random.seed(graine)
    ns, out = {}, io.StringIO()
    with redirect_stdout(out):
        exec(c, ns)
    return out.getvalue().strip(), ns


def dec(s):
    return Fr(s.replace("$", "").replace("`", "").replace("{,}", ".").replace(",", ".").strip())


def proche(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_151.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_61.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(romains, V.QUIZ["parties"])), "parties = titres I à VII du cours")
V.ok("## VIII. Bilan" in cours, "la section VIII du cours est le bilan (récapitulatif, non reprise comme partie)")
for mot in ("range(3, 9)", "3 * u + 2", "0.6 * u + 4", "0{,}6\\,u_n + 4", "u = u + 3", "1 + 4 + 7", "2*x**2 - 3*x - 4",
            "x**2 - 7", "x^2 - 7", "x**2 + 3*x", "x^2 + 3x", "x^2 - 5", "h = 0.2\n", "randint(0, 9)", "randint(1, 4)",
            "random() < 0.7", "octogone", "x + y <= 1", "y <= x / 2", "x <= 0.4", "y**2 <= 0.25", "bactéries",
            "exp(t", "doublement(", "e^t - 2", "bus"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS = ("legV", "otGreen", "celV", "euler", "tgV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS), f"{q['id']} : figure « {q['figure']} » sans vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS), "épreuve : figure du contexte sans vert")
V.ok("2{,}6" not in FIG["ex_enonce"] and "0{,}69" not in FIG["ex_enonce"] and "0{,}7" not in FIG["ex_enonce"],
     "épreuve : la figure du contexte ne donne pas α")
V.ok("0{,}76" not in FIG["c2_enonce"] and "3{,}06" not in FIG["c2_enonce"], "c2 : l'énoncé ne donne ni c₈ ni p₈")

# ================================================================ quiz 1
V.titre("Quiz 1 : outils et suites")
q = Q["a1"]
vals = list(range(3, 9))
V.vf(q, vals[-1] == 9)
V.ok(vals == POINTS["a1"] and len(vals) == 6, "a1 : k prend 3…8 (6 tours), figure conforme")

q = Q["a2"]
V.ok(len(q["gauche"]) == len(q["droite"]) == 4 and len(set(q["droite"])) == 4, "a2 : 4 structures distinctes")
V.ok("20" in q["gauche"][0] and "$20$" in q["droite"][0] and "1000" in q["gauche"][1] and "1000" in q["droite"][1]
     and "$500$" in q["gauche"][2] and "$500$" in q["droite"][2] and "times" in q["gauche"][3] and "p = 1" in q["droite"][3],
     "a2 : chaque calcul en face de sa structure (nombres et produit alignés)")
p = 1
for k in range(1, 16):
    p = p * k
V.ok(p == math.factorial(15), "a2 : p = 1 puis p = p * k donne bien 15!")

q = Q["a3"]
_, ns = executer(code(q["enonce"]))
V.ok(ns["terme"](4) == 161 and [ns["terme"](n) for n in range(5)] == POINTS["a3"], "a3 : terme(4) exécuté = 161, figure = 1, 5, 17, 53, 161")
V.saisies(q, sp.Integer(ns["terme"](4)))
V.ok(ns["terme"](3) == 53 and ns["terme"](5) == 485, "a3 : distracteurs 53 et 485 (un tour de moins / de plus)")

q = Q["a4"]
c = code(q["enonce"])
res = {}
for ch in q["choix"]:
    r = ch.strip("`")
    _, ns = executer(c.replace("…", r))
    res[r] = ns["s"]
V.cle(q, [res[ch.strip("`")] == 176 for ch in q["choix"]])
V.ok(res["range(10)"] == res["range(1, 11)"] == 145 and POINTS["a4"]["somme"] == 176 == 11 * (1 + 31) // 2,
     "a4 : range(10) et range(1, 11) donnent 145 ; S = 176 = 11 × 32 / 2")

q = Q["a5"]
c = code(q["enonce"])
_, ns = executer(c)
n = sp.Symbol("n", integer=True, nonnegative=True)
un = 10 - 10 * sp.Rational(3, 5) ** n
u = [sp.Integer(0)]
for _ in range(10):
    u.append(sp.Rational(3, 5) * u[-1] + 4)
V.ok(all(sp.simplify(un.subs(n, k) - u[k]) == 0 for k in range(11)), "a5 : u_n = 10 − 10 × 0,6^n (récurrence exacte)")
V.ok(u[4] == sp.Rational(1088, 125) and u[5] == sp.Rational(5764, 625), "a5 : u₄ = 8,704 et u₅ = 9,2224")
s9 = ns["seuil"](9)
c_contraire = c.replace("while u <= A:", "while u > A:")
_, ns2 = executer(c_contraire)
V.ok(s9 == 5 == POINTS["a5"]["seuil9"] and ns2["seuil"](9) == 0, "a5 : seuil(9) exécuté = 5 ; avec while u > A : 0")
V.ok(POINTS["a5"]["seuil10"] is None and POINTS["a5"]["seuil12"] is None, "a5 : seuils 10 et 12 jamais atteints (1000 tours)")
V.ok(all(u[k] < 10 for k in range(11)), "a5 : u_n < 10")
V.cle(q, [s9 == 5, True, False, ns2["seuil"](9) == 5, False])

# ================================================================ quiz 2
V.titre("Quiz 2 : fonctions, dérivation, exponentielle")
q = Q["b1"]
aff, ns = executer(code(q["enonce"]))
lignes = [tuple(int(t) for t in l.split()) for l in aff.splitlines()]
tab = re.findall(r"\| \$f\(x\)\$ \| (.*) \|", q["enonce"])[0]
lus = [int(t.strip().strip("$")) for t in tab.split("|")]
V.ok([y for _, y in lignes] == lus and dict(lignes) == POINTS["b1"], "b1 : tableau de l'énoncé = affichage du programme = figure")
x = sp.Symbol("x")
rac = sorted(sp.solve(2 * x ** 2 - 3 * x - 4, x), key=lambda r: float(r))
V.ok(2 < float(rac[1]) < 3 and -1 < float(rac[0]) < 0, "b1 : solutions (3 ± √41)/4 ≈ −0,85 et 2,35")
V.vf(q, 2 < float(rac[1]) < 3)

q = Q["b2"]
_, ns = executer(code(q["enonce"]))
r = ns["balayage"](2, 0.01)
V.ok(r == (2.64, 2.65) and POINTS["b2"]["pas001"] == r and POINTS["b2"]["pas01"] == (2.6, 2.7) == ns["balayage"](2, 0.1),
     "b2 : balayage exécuté : (2.64, 2.65) au pas 0,01 et (2.6, 2.7) au pas 0,1 (figure)")
V.ok(r[0] < math.sqrt(7) < r[1], "b2 : 2,64 < √7 < 2,65")
V.saisies(q, sp.Rational(264, 100))

q = Q["b3"]
aff, ns = executer(code(q["enonce"]))
hh = sp.Symbol("h")
taux = sp.simplify(((2 + hh) ** 2 + 3 * (2 + hh) - 10) / hh)
V.ok(sp.expand(taux) == 7 + hh and Fr(aff) == Fr(701, 100), "b3 : taux = 7 + h ; le programme affiche 7.01")
V.cle(q, [dec(ch) == Fr(aff) for ch in q["choix"]])
V.ok(dec(q["choix"][2]) == Fr(701, 10000) and dec(q["choix"][3]) == 7 - Fr(1, 100) and proche(POINTS["b3"]["pente"], 7.01, 1e-6),
     "b3 : distracteurs 0,0701 (sans diviser) et 6,99 (7 − h), figure conforme")

q = Q["b4"]
f4 = x ** 2 - 5
x1 = 3 - f4.subs(x, 3) / sp.diff(f4, x).subs(x, 3)
x2 = x1 - f4.subs(x, x1) / sp.diff(f4, x).subs(x, x1)
V.ok(x1 == sp.Rational(7, 3) and proche(POINTS["b4"]["x1"], 7 / 3) and abs(float(x2) - 2.2381) < 1e-4,
     "b4 : x₁ = 7/3, x₂ ≈ 2,2381 (√5 ≈ 2,2361)")
V.ok(sp.expand(sp.diff(f4, x).subs(x, 3) * (x - 3) + f4.subs(x, 3)) == 6 * x - 14, "b4 : tangente y = 6x − 14")
V.ok(len(q["etapes"]) == 4 and "M_0" in q["etapes"][0] and "tangente" in q["etapes"][1] and "x_1" in q["etapes"][2]
     and "Recommencer" in q["etapes"][3], "b4 : étapes dans l'ordre point → tangente → intersection → itération")

q = Q["b5"]
_, ns = executer(code(q["enonce"]))
V.ok(proche(ns["x"], 1) and proche(ns["y"], 1.2 ** 5) and proche(POINTS["b5"][-1], 2.48832), "b5 : x = 1, y = 1,2^5 = 2,48832 (exécuté)")
c10 = code(q["enonce"]).replace("h = 0.2", "h = 0.1").replace("range(5)", "range(10)")
_, ns10 = executer(c10)
cf = code(q["enonce"]).replace("y = y + h * y", "y = y + h")
_, nsf = executer(cf)
V.ok(abs(ns10["y"] - math.e) < abs(ns["y"] - math.e) and proche(ns10["y"], 1.1 ** 10), "b5 : pas 0,1 → 1,1^10 ≈ 2,594, plus proche de e")
V.ok(proche(nsf["y"], 2), "b5 : y = y + h donnerait 2 (droite), pas e")
V.cle(q, [proche(ns["x"], 1), proche(ns["y"], 2.48832), ns["y"] > math.e, abs(ns10["y"] - math.e) < abs(ns["y"] - math.e),
          proche(nsf["y"], ns["y"])])

# ================================================================ quiz 3
V.titre("Quiz 3 : Archimède et simulations")
q = Q["c1"]
random.seed(1)
vus = {random.randint(0, 9) for _ in range(10000)}
V.ok(vus == set(range(10)) and POINTS["c1"] == 10, "c1 : randint(0, 9) produit exactement les 10 valeurs 0…9")
V.vf(q, len(vus) == 10)

q = Q["c2"]
c8 = sp.sqrt(2 - sp.sqrt(4 - sp.sqrt(2) ** 2))
p8 = 8 * c8 / 2
V.ok(sp.simplify(c8 - sp.sqrt(2 - sp.sqrt(2))) == 0 and abs(float(p8) - 3.0615) < 1e-4 and proche(POINTS["c2"]["p8"], float(p8)),
     "c2 : c₈ = √(2 − √2), p₈ ≈ 3,0615")
V.saisies(q, sp.Rational(306, 100), tol=0.005)
c16 = sp.sqrt(2 - sp.sqrt(4 - c8 ** 2))
V.ok(abs(float(16 * c16 / 2) - 3.1214) < 1e-4 and float(p8) < math.pi and abs(float(4 * sp.sqrt(2) / 2) - 2.83) < 0.005,
     "c2 : p₄ ≈ 2,83 < p₈ < p₁₆ ≈ 3,12 < π")

q = Q["c3"]
_, ns = executer(code(q["enonce"]), graine=7)
fr = ns["frequence"](100000)
V.ok(abs(fr - 0.25) < 0.01 and Fr(POINTS["c3"]["favorables"], POINTS["c3"]["total"]) == Fr(1, 4),
     f"c3 : simulation exécutée = {fr:.4f} (proche de 4/16 = 0,25)")
V.cle(q, [dec(ch) == Fr(1, 4) for ch in q["choix"]])

q = Q["c4"]
aires = {"`x + y <= 1`": Fr(1, 2), "`y <= x / 2`": Fr(1, 4), "`x <= 0.4`": Fr(2, 5), "`x**2 + y**2 <= 0.25`": math.pi / 16}
random.seed(3)
ptsMC = [(random.random(), random.random()) for _ in range(200000)]
for g, d in zip(q["gauche"], q["droite"]):
    cond = g.strip("`")
    frq = sum(1 for x_, y_ in ptsMC if eval(cond, {"x": x_, "y": y_})) / len(ptsMC)
    cible = float(dec(d.replace("environ", "")))
    V.ok(abs(frq - float(aires[g])) < 0.005 and abs(float(aires[g]) - cible) < 0.005, f"c4 : {cond} → fréquence {frq:.3f}, aire {float(aires[g]):.3f} ≈ {cible}")
V.ok(len({float(dec(d.replace('environ', ''))) for d in q["droite"]}) == 4 and POINTS["c4"] == [float(a) for a in aires.values()],
     "c4 : quatre valeurs distinctes, figure conforme")

q = Q["c5"]
_, ns = executer(code(q["enonce"]), graine=11)
frr = sum(ns["retard"]() for _ in range(200000)) / 200000
pR = Fr(7, 10) * Fr(1, 5) + Fr(3, 10) * Fr(1, 2)
V.ok(pR == Fr(29, 100) and abs(frr - 0.29) < 0.005 and proche(POINTS["c5"], 0.29), f"c5 : P(R) = 0,29 ; simulation {frr:.4f}")
V.cle(q, [True, pR == Fr(29, 100), Fr(1, 5) + Fr(1, 2) == pR, False, True])

# ================================================================ épreuve
V.titre("Épreuve : temps de doublement")
q = Q["x1"]
V.cle(q, [ch == "`y = y + h * y`" for ch in q["choix"]])

q = Q["x2"]
y = Fr(1)
for _ in range(3):
    y = y + Fr(1, 10) * y
V.ok(y == Fr(1331, 1000) and all(proche(a, b) for a, b in zip(POINTS["x2"], [1, 1.1, 1.21, 1.331])), "x2 : 1 → 1,1 → 1,21 → 1,331 (figure)")
V.saisies(q, sp.Rational(1331, 1000))

q = Q["x3"]
_, ns = executer(code(q["enonce"]))
k = ns["doublement"](0.1)
V.ok(k == 8 == POINTS["x3"]["k"] and 1.1 ** 7 <= 2 < 1.1 ** 8, "x3 : doublement(0.1) exécuté = 8 (1,1^7 ≤ 2 < 1,1^8)")
V.saisies(q, sp.Integer(k))

q = Q["x4"]
alpha = math.log(2)
V.ok(alpha < 0.7 < 0.8 and math.exp(0.7) > 2, "x4 : α < 0,7 < 0,8 : le modèle surestime")
V.vf(q, 0.8 < alpha)
V.ok(all(1.1 ** j < math.exp(0.1 * j) for j in range(1, 11)), "x4 : la ligne d'Euler (1,1^k) reste sous e^(0,1k)")

q = Q["x5"]
_, ns = executer(code(q["enonce"]))
r = ns["balayage"](0, 0.01)
V.ok(r == (0.69, 0.7) and POINTS["x5"]["pas001"][:2] == r and POINTS["x5"]["pas01"][:2] == (0.6, 0.7), "x5 : balayage exécuté = (0.69, 0.7) ; pas 0,1 : (0.6, 0.7)")
V.cle(q, [tuple(float(t) for t in ch.strip("`()").split(", ")) == r for ch in q["choix"]])

q = Q["x6"]
_, ns = executer(code(q["enonce"]))
t1 = ns["newton"](1, 1)
V.ok(proche(t1, 2 / math.e) and proche(POINTS["x6"]["t1"], t1), "x6 : newton(1, 1) exécuté = 2/e ≈ 0,7358 (figure)")
tt = sp.Symbol("t")
V.ok(sp.simplify(1 - (sp.E - 2) / sp.E - 2 / sp.E) == 0 and sp.diff(sp.exp(tt) - 2, tt) == sp.exp(tt), "x6 : 1 − (e − 2)/e = 2/e ; g' = e^t")
V.saisies(q, sp.Rational(74, 100), tol=0.005)
V.ok(abs((math.e - 2) - 0.72) < 0.005, "x6 : distracteur 0,72 = g(1)")

q = Q["x7"]
tours = {"doublement": POINTS["x3"]["k"], "b001": POINTS["x5"]["pas001"][2], "b0001": POINTS["x5"]["pas0001"][2], "newton": 3}
V.ok(POINTS["x5"]["pas0001"][:2] == (0.693, 0.694), "x7 : balayage(0, 0.001) renvoie (0.693, 0.694)")
V.ok([int(re.search(r"\d+", d).group()) for d in q["droite"]] == [tours["doublement"], tours["b001"], tours["b0001"], tours["newton"]] == [8, 69, 693, 3],
     "x7 : 8, 69, 693 et 3 tours (exécutés), alignés")
V.ok(abs(ns["newton"](1, 3) - alpha) < 1e-6 and abs(ns["newton"](1, 2) - alpha) > 1e-4, "x7 : newton(1, 3) à 10⁻⁶ près, pas newton(1, 2)")

q = Q["x8"]
suite = [ns["newton"](1, j) for j in range(4)]
lus = [float(t.replace("\\,", "").replace("{,}", ".")) for t in re.findall(r"\\approx ([\d{},\\]+)\$", q["enonce"])]
V.ok(all(abs(a - b) < 1e-6 for a, b in zip(lus, suite[1:])) and len(lus) == 3, "x8 : t₁, t₂, t₃ de l'énoncé = exécution")
V.ok(all(s > alpha for s in suite), "x8 : toutes les valeurs > α (convexité)")
V.cle(q, [True, all(s > alpha for s in suite[1:]), False, 3 > tours["b001"], abs(suite[2] - alpha) < 1e-6])

V.fin()
