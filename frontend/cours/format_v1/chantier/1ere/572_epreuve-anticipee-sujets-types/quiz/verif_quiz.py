# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Épreuve anticipée : sujets types » (notion 572).

Réponses refaites en fractions exactes ou avec sympy (inéquation, tangente, cosinus, signe et variations de k) ;
barème et minutages relus dans le cours ; consignes relues dans le tableau du cours ; programme Python de
l'épreuve EXÉCUTÉ avec chacune des quatre conditions proposées ; suite dépliée terme à terme ; distracteurs
reproduits ; figures relues (POINTS) ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
x = sp.symbols("x")


def d(s):
    r"""Fraction exacte depuis « $0{,}375$ », « $12{,}5$ », « 0,25 »."""
    s = str(s).replace("€", "").replace(r"\,", "").replace("$", "").replace("{,}", ".").replace(",", ".").strip()
    return Fr(s)


def proche(a, b, eps=1e-9):
    return abs(float(a) - float(b)) < eps


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_574.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_512.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## IX." not in cours, "parties = titres du cours (I à VIII)")
for mot in ("Léa", "0{,}375", "sqrt{18}", "1{,}02", "x^2 - 36", "18}{45}", "6}{15}", "loyer", "520", "0{,}55", "théâtre",
            "0{,}6u_n + 20", "x^2 - 4x + 1", "5\\pi}{6}", "x^2 - 10x + 21", "14}{21}", "1\\,200", "libre-service",
            "2\\,190", "0{,}9u_n", "0{,}45", "2033", "0{,}64"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "legV")), "figure d'énoncé « ex_enonce » sans vert")

# ================================================================ quiz 1
V.titre("Quiz 1 : le format, le temps, le calcul")
V.ok("| Première partie | $6$ points" in cours and "| Seconde partie | $14$ points" in cours and "$2$ points sur $20$" in cours,
     "a1 : barème lu dans le cours (6 / 14 dont 2 de langue)")
V.cle(Q["a1"], [int(re.search(r"\d+", c).group()) == 6 for c in Q["a1"]["choix"]])
V.ok(POINTS["a1"] == {"partie1": 6, "exercices": 12, "langue": 2} and 6 + 12 + 2 == 20, "a1 : figure 6 + 12 + 2 = 20")
V.ok("**interdite** pour toute l’épreuve" in cours, "a2 : calculatrice interdite pour toute l'épreuve (cours)")
V.vf(Q["a2"], False)
V.ok(POINTS["a2"]["duree_min"] == 2 * 60, "a2 : frise de 120 minutes")
V.saisies(Q["a3"], 120 - (30 + 5 + 15))
V.ok(sum(POINTS["a3"]["durees"]) == 120 and POINTS["a3"]["durees"] == [30, 5, 70, 15], "a3 : figure 30 + 5 + 70 + 15 = 120")
V.ok([int(v) for v in re.findall(r"environ \$(\d+)\$ minutes", cours)[:4]] == [25, 5, 80, 10] and POINTS["a4"]["durees"] == [25, 5, 80, 10],
     "a4 : frise = repères du cours 25 / 5 / 80 / 10")
et = Q["a4"]["etapes"]
V.ok("première partie dans l'ordre" in et[0] and et[1].startswith("Revenir") and et[2].startswith("Lire tous")
     and et[3].startswith("Commencer") and et[4].startswith("Relire"), "a4 : étapes dans l'ordre du plan du cours")
V.ok(cours.index("Partie 1 (environ") < cours.index("Lecture de la partie 2") < cours.index("Exercices (environ") < cours.index("Relecture (environ"),
     "a4 : ordre du plan dans le cours")
v5 = [d("0,375") == Fr(3, 8), 1 / d("0,8") == d("1,25"), sp.sqrt(18) == 9 * sp.sqrt(2), d("1,02") ** 2 == d("1,0404"), Fr(2, 5) == d("0,25")]
V.cle(Q["a5"], v5)
V.ok(sp.sqrt(18) == 3 * sp.sqrt(2) and Fr(2, 5) == d("0,4") and (1 + d("0,02")) ** 2 == 1 + d("0,04") + d("0,0004"), "a5 : corrections (3√2, 0,4, identité)")
V.ok(proche(POINTS["a5"]["racine"], 3) and proche(POINTS["a5"]["carre"], 1.0404) and proche(POINTS["a5"]["inverse"], 1.25), "a5 : figure")

# ================================================================ quiz 2
V.titre("Quiz 2 : réponses courtes et rédaction")
sol = sp.solve_univariate_inequality(x ** 2 - 36 < 0, x, relational=False)
V.ok(sol == sp.Interval.open(-6, 6), "b1 : x² − 36 < 0 ⟺ x ∈ ]−6 ; 6[ (sympy)")
ens = [sp.Interval.open(-6, 6), sp.Interval(-6, 6), sp.FiniteSet(-6, 6), sp.Union(sp.Interval.open(-sp.oo, -6), sp.Interval.open(6, sp.oo))]
V.cle(Q["b1"], [e == sol for e in ens])
V.ok(POINTS["b1"]["racines"] == [-6, 6] and POINTS["b1"]["min"] == -36, "b1 : figure")
V.ok(Fr(18, 45) == Fr(6, 15) == Fr(2, 5) and math.gcd(6, 15) == 3 and math.gcd(2, 5) == 1 and math.gcd(18, 45) == 9,
     "b2 : 18/45 = 6/15 = 2/5 ; 6/15 non irréductible")
V.vf(Q["b2"], math.gcd(6, 15) == 1)
V.ok(all(proche(v, 0.4) for v in POINTS["b2"]["parts"]), "b2 : figure (même longueur 0,4)")
V.saisies(Q["b3"], Fr(520 - 500, 500) * 100)
V.ok(POINTS["b3"]["cases"] * 20 == 500 and Fr(1, 25) * 100 == 4, "b3 : figure 25 cases de 20 €, 1 case sur 25 = 4 %")
lignes = [li for li in cours.splitlines() if li.startswith("| ")]
attendu4 = {"Montrer que": ("un raisonnement complet", "un raisonnement complet"),
            "En déduire": ("utiliser la question précédente", "utiliser la question précédente"),
            "Conjecturer": ("une observation, sans preuve", "une observation, sans preuve"),
            "Interpréter": ("une phrase dans le contexte, avec l’unité", "une phrase en contexte, avec l'unité")}
for g, dr in zip(Q["b4"]["gauche"], Q["b4"]["droite"]):
    ligne = next((li for li in lignes if g.lower() in li.lower()), "")
    V.ok(attendu4[g][0] in ligne and dr == attendu4[g][1], f"b4 : « {g} » ↔ « {dr} » (tableau du cours : {ligne[:60]})")
delta = (-7) ** 2 - 4 * 1 * 10
V.ok(delta == 9 and set(sp.solve(x ** 2 - 7 * x + 10, x)) == {2, 5}, "b5 : Δ = 9 > 0, deux solutions 2 et 5")
V.ok("« la courbe augmente »" in cours and "jamais entre deux idées" in cours, "b5 : vocabulaire et signe = (cours)")
V.cle(Q["b5"], [True, False, delta > 0 and "deux solutions" in Q["b5"]["choix"][2], False, "55\\,\\%$ des filles" in Q["b5"]["choix"][4]])

# ================================================================ quiz 3
V.titre("Quiz 3 : questions types, copie modèle, pièges")
l = sp.symbols("l")
lim = sp.solve(sp.Eq(l, sp.Rational(6, 10) * l + 20), l)[0]
V.ok(lim == 50, "c1 : ℓ = 0,6ℓ + 20 ⟺ ℓ = 50")
V.cle(Q["c1"], [d(c) == lim for c in Q["c1"]["choix"]])
V.ok(d(Q["c1"]["choix"][2]) == Fr(20) / Fr("1.6") and d(Q["c1"]["choix"][3]) == 20 * Fr("1.6"), "c1 : distracteurs 20/1,6 et 20 × 1,6")
u = [Fr(10)]
for _ in range(8):
    u.append(Fr(6, 10) * u[-1] + 20)
V.ok([round(float(v), 6) for v in u] == POINTS["c1"]["termes"] and u[1] == 26 and u[2] == d("35,6") and all(u[i] < u[i + 1] < 50 for i in range(8)),
     "c1 : termes 10 ; 26 ; 35,6 … croissants vers 50 (figure)")
fx = x ** 2 - 4 * x + 1
f3, fp3 = fx.subs(x, 3), sp.diff(fx, x).subs(x, 3)
tang = sp.expand(fp3 * (x - 3) + f3)
V.ok(f3 == -2 and fp3 == 2 and tang == 2 * x - 8, "c2 : f(3) = −2, f'(3) = 2, tangente y = 2x − 8")
V.saisies(Q["c2"], tang.subs(x, 0))
V.ok(POINTS["c2"] == {"f3": -2, "fp3": 2, "p": -8}, "c2 : figure")
V.ok(sp.simplify(sp.cos(5 * sp.pi / 6) + sp.sqrt(3) / 2) == 0, "c3 : cos(5π/6) = −√3/2")
V.vf(Q["c3"], sp.simplify(sp.cos(5 * sp.pi / 6) - sp.sqrt(3) / 2) == 0)
V.ok(proche(POINTS["c3"]["cos"], -math.sqrt(3) / 2) and POINTS["c3"]["M"][0] < 0, "c3 : figure (M à gauche)")
kx = x ** 2 - 10 * x + 21
V.ok(kx.subs(x, 3) == 0 and kx.subs(x, 7) == 0 and sp.expand((x - 3) * (x - 7)) == kx, "c4 : racines 3 et 7, factorisation")
V.ok(sp.solve_univariate_inequality(kx < 0, x, relational=False) == sp.Interval.open(3, 7), "c4 : k(x) < 0 sur ]3 ; 7[")
V.ok(sp.diff(kx, x) == 2 * x - 10 and kx.subs(x, 5) == -4, "c4 : k'(x) = 2x − 10, minimum k(5) = −4")
e4 = Q["c4"]["etapes"]
V.ok("k(3) = 0" in e4[0] and "(x - 3)(x - 7)" in e4[1] and "]3\\,;7[" in e4[2] and "2x - 10" in e4[3] and "k(5) = -4" in e4[4],
     "c4 : étapes dans l'ordre racines → factorisation → signe → dérivée → conclusion")
V.ok(POINTS["c4"] == {"racines": [3, 7], "k5": -4, "k0": 21, "k8": 5}, "c4 : figure")
V.ok("Confondre $P_A(B)$ et $P_B(A)$" in cours and "Calculer une valeur approchée trop tôt" in cours, "c5 : pièges cités dans le cours")
V.cle(Q["c5"], [d("1,1") ** 2 != d("1,2"), True, True, not (Fr(14, 21) == Fr(2, 3) and math.gcd(2, 3) == 1), False])
V.ok(proche(POINTS["c5"]["global"], 1.21), "c5 : figure 1,21")

# ================================================================ épreuve
V.titre("Épreuve : les vélos en libre-service")
u0 = Fr(2000)
restent = u0 - Fr(10, 100) * u0 + 300
rel = [Fr(9, 10) * u0 + 300, Fr(11, 10) * u0 + 300, Fr(1, 10) * u0 + 300, Fr(9, 10) * u0 - 300]
V.cle(Q["x1"], [r == restent for r in rel])
U = [u0]
for _ in range(12):
    U.append(Fr(9, 10) * U[-1] + 300)
V.ok(U[1] == 2100 and U[2] == 2190, "x2 : u1 = 2 100, u2 = 2 190")
V.vf(Q["x2"], U[2] == 2190)
lim = sp.solve(sp.Eq(l, sp.Rational(9, 10) * l + 300), l)[0]
V.ok(lim == 3000, "x3 : ℓ = 3 000")
V.saisies(Q["x3"], lim)
V.ok(round(300 / 0.9) == 333, "x3 : distracteur 300/0,9 ≈ 333")
formules = [lambda n: 3000 - 1000 * Fr(9, 10) ** n, lambda n: 2000 * Fr(9, 10) ** n + 300,
            lambda n: 3000 + 1000 * Fr(9, 10) ** n, lambda n: 2000 - 1000 * Fr(9, 10) ** n]
V.cle(Q["x4"], [all(F(n) == U[n] for n in range(13)) for F in formules])
V.ok([round(float(v), 6) for v in U] == POINTS["x4"]["termes"] and U[0] - 3000 == -1000, "x4 : figure (termes, v0 = −1 000)")
code = Q["x5"]["enonce"].split("```python")[1].split("```")[0]
V.ok("while ...:" in code, "x5 : le programme de l'énoncé a une ligne while à compléter")
renvois = []
for c in Q["x5"]["choix"]:
    cond = c.strip("`")
    src = code.replace("while ...:", f"while {cond}:")

    def annee_limitee(src=src):
        # exécution avec garde-fou : au plus 10 000 tours
        src2 = src.replace("        n = n + 1\n", "        n = n + 1\n        if n > 10000:\n            return None\n")
        ns2 = {}
        exec(src2, ns2)
        return ns2["annee"]()
    renvois.append(annee_limitee())
V.ok(renvois[0] == 2033 and renvois[1] == 2026 and renvois[3] == 2026, f"x5 : programmes exécutés : {renvois}")
V.cle(Q["x5"], [r == 2033 for r in renvois])
premier = next(n for n in range(30) if U[n] > 2500)
V.ok(premier == 7 and U[6] <= 2500 < U[7], "x6 : premier rang n = 7 (u6 ≤ 2 500 < u7)")
V.ok(round(0.9 ** 6, 2) == 0.53 and round(0.9 ** 7, 2) == 0.48 and 0.9 ** 6 > 0.5 > 0.9 ** 7, "x6 : aide au calcul 0,53 / 0,48")
V.saisies(Q["x6"], 2026 + premier)
V.ok(round(float(U[7])) == 2522 and "u_7 \\approx 2\\,522" in Q["x6"]["explication"], "x6 : u7 ≈ 2 522")
V.ok(proche(POINTS["x5"]["u7"], float(U[7])) and POINTS["x5"]["u6"] <= 2500 < POINTS["x5"]["u7"], "x5 : tableau de suivi (figure)")
V.ok(all(proche(POINTS["x6"][f"p{n}"], 0.9 ** n) for n in (5, 6, 7, 8)), "x6 : figure 0,9^n")
PE, PEL, PnEL = Fr(8, 10), Fr(2, 10), Fr(45, 100)
PL = PE * PEL + (1 - PE) * PnEL
V.ok(PE * PEL == Fr(16, 100) and (1 - PE) * PnEL == Fr(9, 100) and PL == Fr(1, 4), "x7 : 0,16 + 0,09 = 0,25")
V.saisies(Q["x7"], sp.Rational(1, 4))
V.ok(PEL + PnEL == Fr(65, 100) and (PEL + PnEL) / 2 == Fr(325, 1000), "x7 : distracteurs 0,65 et 0,325")
V.ok(POINTS["epreuve"] == {"PE": 0.8, "PEL": 0.2, "PnEL": 0.45, "u0": 2000} and proche(POINTS["x7"]["EL"], 0.16) and proche(POINTS["x7"]["nEL"], 0.09), "x7 : arbre")
PLE = PE * PEL / PL
V.ok(PLE == Fr(16, 25) == d("0,64"), "x8 : P_L(E) = 0,16/0,25 = 0,64")
V.cle(Q["x8"], [PLE == d("0,64"), PLE * 100 == 64, PEL == d("0,64"), PE * PEL == d("0,2"), PE * PL == PE * PEL])
V.ok(proche(POINTS["x8"]["PLE"], 0.64), "x8 : figure")

V.fin()
