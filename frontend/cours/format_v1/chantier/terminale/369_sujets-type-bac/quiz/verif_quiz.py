# -*- coding: utf-8 -*-
"""Vérifications du quiz « Sujets type bac » (notion 369) : 3 quiz de 5 questions + épreuve de synthèse.

    python verif_quiz.py
Calculs exacts (sympy, Fraction), courbes et points des figures recalculés, énoncés sans réponse, données absentes
du cours, des sujets et de la fiche, aucune réponse d'une question donnée avant elle.
"""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
COURBES, POINTS = FM.COURBES, FM.POINTS
x = sp.symbols("x", real=True)
ICI = Path(__file__).resolve().parent
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_370.txt", "exercices.txt", "fiche_308.txt"))


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


def expr(e):
    return sp.sympify(e.replace("^", "**").replace("ln(", "log("), locals={"x": x, "exp": sp.exp, "log": sp.log})


V.titre("structure")
V.structure()
V.ok(not any("brevet" in texte(i).lower() for i in Q), "jamais le mot « brevet »")
vf = [Q[i]["reponse"] for i in Q if Q[i]["type"] == "vf"]
V.ok(sorted(vf) == [False, False, True, True], f"vrai/faux : 2 vrais et 2 faux ({vf})")
grilles = [tuple(Q[i]["bonnes"]) for i in Q if Q[i]["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des questions à cocher toutes différentes ({grilles})")
for i in Q:
    if Q[i]["type"] == "multi":
        res = Q[i]["explication"].split("::: resultat")[1]
        V.ok(res.strip().startswith("Vraies :"), f"{i} : résultat qui commence par « Vraies : »")
    e = Q[i]["explication"]
    V.ok(bool(re.search(r"^1\. \*\*", e, re.M)) and "\n2. **" in e and "\n3. **" in e and "::: attention Erreur fréquente" in e,
         f"{i} : correction 1. / 2. / 3., résultat, erreur fréquente")
    V.ok(Q[i].get("figure_corrige") is not None, f"{i} : figure de correction")
EXO = V.QUIZ["quiz"][3]
niv = [q["niveau"][0] for q in EXO["questions"]]
V.ok(niv == list("DDEEEAAA"), f"épreuve : niveaux D D E E E A A A ({niv})")
P = V.QUIZ["parties"]
ordre = [P.index(q["partie"]) for q in EXO["questions"]]
V.ok(ordre == sorted(ordre) and set(ordre) == set(range(6)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({ordre})")
V.ok(EXO["duree"] == 25 and len(EXO["questions"]) == 8, "épreuve : 25 min, 8 questions")
for b, bloc in enumerate(V.QUIZ["quiz"][:3], 1):
    n = [q["niveau"][0] for q in bloc["questions"]]
    V.ok(n == (list("DDEEA") if b == 1 else list("DEEEA")), f"quiz {b} : niveaux {''.join(n)}")
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "découpage des parties [0:2] [2:4] [4:6]")

# ---------------------------------------------------------------- figures : énoncés sans réponse
for nom in ("b1_enonce", "x_contexte"):
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
V.ok("conjecture" not in FIG["b1_enonce"] and "guide" not in FIG["b1_enonce"], "b1 : la figure d'énoncé ne donne pas la réponse")
V.ok("langue" not in FIG["x_contexte"] and "12" not in re.sub(r"[\d.]+,[\d.-]+", "", FIG["x_contexte"]) and "5{,}01" not in FIG["x_contexte"],
     "contexte : ni la langue (x1), ni le temps (x2), ni le seuil")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [8 + 4 == h for h in (12, 11, 11.5, 13)])
V.vf(Q["a2"], False)
V.saisies(Q["a3"], 7 * 12)
V.ok(len(Q["a4"]["etapes"]) == 4 and "Lire tout le sujet" in Q["a4"]["etapes"][0] and "Relire" in Q["a4"]["etapes"][3], "a4 : lecture d'abord, relecture à la fin")
V.ok(8 > 5, "a5 : 8 min > 5 min, il faut passer")
V.cle(Q["a5"], [False, True, True, False, True])
V.ok(FIG["a3_corrige"].count("rectangle") == 7, "a3 : 7 cases de 12 min")

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
fb1 = sp.nsimplify(expr(COURBES["b1"][0][0]))
V.ok(all(sp.nsimplify(expr(e)) == fb1 for e, _ in COURBES["b1"]), "b1 : même courbe dans l'énoncé et la correction")
d = sp.diff(fb1, x)
V.ok(sp.solve(d, x) == [2] and d.subs(x, 1) < 0 and d.subs(x, 3) > 0, "b1 : décroissante sur [0 ; 2], croissante sur [2 ; 4]")
V.ok(POINTS["b1"] == [(2, 1)] and fb1.subs(x, 2) == 1, "b1 : minimum (2 ; 1)")
V.cle(Q["b1"], [True, False, False, False])
V.ok(Q["b2"]["gauche"] == ["Justifier", "En déduire", "Interprèter".replace("è", "é"), "Donner"], "b2 : quatre consignes")
V.ok("résultat de la question précédente" in Q["b2"]["droite"][1] and "sans justification" in Q["b2"]["droite"][3], "b2 : droite dans l'ordre")
g = x + sp.log(x)
V.ok(sp.simplify(sp.diff(g, x) - (1 + 1 / x)) == 0 and all(sp.diff(g, x).subs(x, v) > 0 for v in (1, 2, 4)), "b3 : g' = 1 + 1/x > 0")
V.ok(g.subs(x, 1) == 1 and abs(float(g.subs(x, 4)) - 5.39) < 0.005, "b3 : g(1) = 1, g(4) ≈ 5,39")
al = sp.nsolve(g - 3, x, 2)
V.ok(abs(float(al) - FM.DONNEES["alpha"]) < 1e-9 and 1 < al < 4, f"b3 : α ≈ {float(al):.4f} tracé")
V.ok(expr(COURBES["b3"][0][0]) == g, "b3 : courbe de x + ln x")
V.cle(Q["b3"], [True, False, False, False])
V.vf(Q["b4"], False)
V.ok(sp.limit(4 / (x + 1), x, sp.oo) == 0 and expr(COURBES["b4"][0][0]) == 4 / (x + 1), "b4 : h(x) = 4/(x + 1) tend vers 0")
V.ok(sp.limit(x ** 3 / sp.exp(x), x, sp.oo) == 0, "b5 : lim x³/e^x = 0")
V.cle(Q["b5"], [True, True, False, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [True, False, False, False])
V.ok(sp.simplify(sp.log(8) - sp.log(2) - 2 * sp.log(2)) == 0 and abs(2 * math.log(2) - 1.386) < 0.0005, "c2 : ln 8 - ln 2 = 2 ln 2 ≈ 1,386")
V.vf(Q["c2"], True)
p0 = Fraction(4, 5) ** 5
V.ok(p0 == Fraction(32768, 100000) and 1 - p0 == Fraction(67232, 100000), "c3 : 0,8^5 = 0,32768 ; 1 - 0,8^5 = 0,67232")
V.ok(all(abs(POINTS["c3"][k] - math.comb(5, k) * 0.2 ** k * 0.8 ** (5 - k)) < 1e-12 for k in range(6)), "c3 : barres de B(5 ; 0,2)")
V.saisies(Q["c3"], sp.Rational(67232, 100000))
mu = sp.integrate(3 * x ** 2, (x, 0, 2)) / 2
V.ok(mu == 4 and sp.integrate(3 * x ** 2, (x, 0, 2)) == 8, "c4 : intégrale 8, valeur moyenne 4")
V.ok(expr(COURBES["c4"][0][0]) == 3 * x ** 2 and "rectangle (axis cs:2,4)" in FIG["c4_corrige"], "c4 : rectangle de hauteur 4")
V.saisies(Q["c4"], 4)
fc = (2 - x) * sp.exp(x)
f1, f2 = sp.diff(fc, x), sp.diff(fc, x, 2)
V.ok(sp.simplify(f1 - (1 - x) * sp.exp(x)) == 0 and sp.simplify(f2 + x * sp.exp(x)) == 0, "c5 : f' = (1 - x)e^x, f'' = -x e^x")
V.ok(f1.subs(x, 2) < 0, "c5 : f'(2) < 0, donc f n'est pas croissante sur [0 ; +∞[")
V.ok(all(f2.subs(x, v) <= 0 for v in (0, 0.5, 1, 3)) and f2.subs(x, -1) > 0, "c5 : concave sur [0 ; +∞[, f'' change de signe en 0")
V.ok(f2.subs(x, 1) != 0, "c5 : pas d'inflexion en 1 (f''(1) = -e)")
V.ok(sp.limit(fc, x, -sp.oo) == 0, "c5 : limite 0 en -∞")
V.ok(all(expr(e) == fc for e, _ in COURBES["c5"]) and POINTS["c5"] == [(0, 2), (1, math.e)], "c5 : courbe, I(0 ; 2), maximum (1 ; e)")
V.cle(Q["c5"], [True, False, True, False, True])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [20 - (4 + 4 + 5 + 5) == 2, False, False, False])
V.vf(Q["x2"], 5 * 12 == 60)
V.cle(Q["x3"], [True, False, False, False])
u = [Fraction(8)]
for _ in range(60):
    u.append(Fraction(3, 5) * u[-1] + 2)
V.ok(u[1] == Fraction(34, 5), "u_1 = 6,8")
V.ok(all(v >= 5 for v in u) and all(u[k + 1] <= u[k] for k in range(60)), "u_n ≥ 5 et (u_n) décroissante (n ≤ 60)")
V.ok(all(u[k + 1] - u[k] == Fraction(-2, 5) * u[k] + 2 for k in range(60)), "x4 : u_{n+1} - u_n = -0,4 u_n + 2")
V.ok(Q["x4"]["etapes"][0].startswith("D’après la question 2") and Q["x4"]["etapes"][3].startswith("Par conséquent"), "x4 : annoncer … conclure")
V.cle(Q["x5"], [True, False, False, False])
v = [w - 5 for w in u]
V.ok(all(v[k + 1] == Fraction(3, 5) * v[k] for k in range(60)) and v[0] == 3, "x6 : (v_n) géométrique de raison 0,6, v_0 = 3")
V.ok(all(u[k] == 3 * Fraction(3, 5) ** k + 5 for k in range(61)), "x6 : u_n = 3 × 0,6^n + 5")
V.cle(Q["x6"], [True, v[0] == 8, True, -1 < 0.6 < 1, False])
V.ok(all(abs(y - float(u[k])) < 1e-9 for k, y in POINTS["x6"]) and all(abs(y - float(u[k])) < 1e-9 for k, y in POINTS["x5"]),
     "x5, x6 : termes tracés exacts")
seuil = math.log(1 / 300) / math.log(0.6)
V.ok(abs(seuil - 11.166) < 0.001, f"x7 : ln(1/300)/ln 0,6 ≈ {seuil:.3f}")
V.ok(all((u[k] <= Fraction(501, 100)) == (k >= seuil) for k in range(61)), "x7 : u_n ≤ 5,01 ⟺ n ≥ ln(1/300)/ln 0,6")
V.cle(Q["x7"], [True, False, False, False])
nmin = min(k for k in range(61) if u[k] <= Fraction(501, 100))
V.ok(nmin == 12 and u[11] > Fraction(501, 100), f"x8 : plus petit n = {nmin} ; u_11 ≈ {float(u[11]):.4f}, u_12 ≈ {float(u[12]):.4f}")
V.ok(abs(float(u[11]) - 5.011) < 0.0005 and abs(float(u[12]) - 5.007) < 0.0005, "x8 : u_11 ≈ 5,011 et u_12 ≈ 5,007 (correction)")
V.ok(all(abs(y - float(u[k])) < 1e-9 for k, y in POINTS["x8"]), "x8 : points tracés exacts")
V.saisies(Q["x8"], 12)

# ---------------------------------------------------------------- aucune réponse donnée avant sa question
V.titre("révélations")
V.ok("11{,}17" not in texte("x7") and "12" not in re.sub(r"u_\{n\+1\}|0\{,\}6", "", texte("x7")), "x7 : ni 11,17 ni 12 avant x8")
V.ok("3 \\times 0{,}6^n" not in texte("x1", "x2", "x3", "x4", "x5") and "v_0 = 3" not in texte("x1", "x2", "x3", "x4", "x5"),
     "x1 → x5 : ni u_n = 3 × 0,6^n + 5 ni v_0 = 3 avant x6")
V.ok("3 \\times 0{,}6^n" not in FIG["x5_corrige"] and "v_n" not in FIG["x5_corrige"], "figure x5 : pas la suite (v_n)")
V.ok("12" not in texte("x1") or "maîtrise" in Q["x1"]["choix"][0], "x1 : pas le repère des 12 minutes avant x2")
V.ok("maîtrise" not in FIG["x_contexte"], "contexte : la langue n'apparaît pas")

# ---------------------------------------------------------------- données absentes des sources
V.titre("données nouvelles")
for jeton in ("Inès", "Hugo", "Lucas", "Camille", "0{,}138", "x + \\ln x", "4 + \\ln 4", "(2 - x)e^x", "40\\,;0{,}15", "\\mathcal{Q}",
              "x^3}{e^x", "\\ln 8", "5\\,;0{,}2", "0{,}67232", "0{,}32768", "u_0 = 8", "0{,}6u_n + 2", "5{,}01", "1}{300}",
              "-0{,}4u_n", "v_n = u_n - 5", "7 \\times 12"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des sujets et de la fiche")

V.fin()
