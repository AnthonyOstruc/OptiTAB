# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Automatismes » (notion 571).

Toutes les réponses refaites en fractions exactes (évolutions, moyennes, probabilités) ou avec sympy
(factorisations, produit nul, signes testés point par point, courbe de g, bénéfice B) ; série de l'épreuve
dépliée valeur par valeur pour la médiane ; distracteurs reproduits ; figures relues (POINTS) ;
énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path
from statistics import median

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
x = sp.symbols("x")


def d(s):
    r"""Fraction exacte depuis « $50{,}40$ € », « $+25\,\%$ », « 0,35 »."""
    s = str(s).replace("€", "").replace(r"\,\%", "").replace("$", "").replace("{,}", ".").replace(",", ".").strip()
    return Fr(s)


def ex(s):
    """Expression sympy depuis l'écriture LaTeX simple du quiz."""
    s = s.strip("$").replace(r"\,", "").replace("^", "**")
    s = re.sub(r"(\d)\s*([x(])", r"\1*\2", s)
    s = re.sub(r"\)\s*\(", ")*(", s)
    s = re.sub(r"x\s*\(", "x*(", s)
    return sp.sympify(s)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_573.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_511.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VIII." not in cours, "parties = titres du cours (I à VII)")
for mot in ("casque", "trottinette", "x^2 - 49", "14x + 49", "(x + 2)(5 - x)", "= 9x", "A(-2\\,;7)", "trajet",
            "sixième note", "zoo", "0{,}35", "vélo", "deux fois de", "escalade", "2\\,500", "(x - 8)(x - 20)", "1{,}3$"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for nom in ("b1_enonce", "b4_enonce", "c2_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[nom] for s in ("otGreen", "legV")), f"figure d'énoncé « {nom} » sans vert")

# ================================================================ quiz 1
V.titre("Quiz 1 : évolutions et calcul")
p1 = 45 * d("1.12")
V.ok(p1 == d("50.40") and [45 + 12, 45 * d("0.12"), 45 * d("0.88")] == [57, d("5.40"), d("39.60")], "a1 : 50,40 € ; distracteurs 57 ; 5,40 ; 39,60")
V.cle(Q["a1"], [d(c) == p1 for c in Q["a1"]["choix"]])
V.ok(abs(POINTS["a1"]["apres"] - 50.4) < 1e-9, "a1 : figure")
c2 = d("0.6") * d("1.4")
V.ok(c2 == d("0.84") and 1 - c2 == d("0.16") and [round(v, 6) for v in (100, 60, 84)] == POINTS["a2"]["valeurs"], "a2 : 0,6 × 1,4 = 0,84 (−16 %) ; figure 100 → 60 → 84")
V.vf(Q["a2"], c2 == 1)
p3 = Fr(255) / d("0.85")
V.ok(p3 == 300 and p3 * d("0.85") == 255, "a3 : 255 ÷ 0,85 = 300")
V.saisies(Q["a3"], 300)
V.ok([255 * d("1.15"), 255 * d("0.85"), 255 + 15, 255 - 15] == [d("293.25"), d("216.75"), 270, 240], "a3 : distracteurs 293,25 ; 216,75 ; 270 ; 240")
for g, dr in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    V.ok(sp.expand(ex(dr) - ex(g)) == 0, f"a4 : {g} = {dr}")
V.ok(len({sp.srepr(ex(dr)) for dr in Q["a4"]["droite"]}) == 4, "a4 : quatre formes distinctes")
pts = [sp.Rational(k, 4) for k in range(-60, 61)]
s0 = sorted(sp.solve((x + 2) * (5 - x), x)) == [-2, 5]
s1 = sp.solve(x ** 2 - 9 * x, x) == [9]
s2 = all((-4 * t + 8 > 0) == (t < 2) for t in pts)
s3 = all((((t - 1) * (t - 6)) < 0) == (1 < t < 6) for t in pts)
s4 = all((-(t + 3) * (t - 2) > 0) == (t < -3 or t > 2) for t in pts)
V.ok(sorted(sp.solve(x ** 2 - 9 * x, x)) == [0, 9], "a5 : x² = 9x a deux solutions, 0 et 9")
V.cle(Q["a5"], [s0, s1, s2, s3, s4])
V.ok(POINTS["a5"]["signes"]["produit"] == "".join("+" if (t - 1) * (t - 6) > 0 else "-" for t in (0, 3, 7)), "a5 : figure (tableau de signes)")

# ================================================================ quiz 2
V.titre("Quiz 2 : graphiques et statistiques")
gx = x ** 2 + 2 * x - 1
sol = sorted(sp.solve(sp.Eq(gx, 2), x))
V.ok(sol == [-3, 1] and POINTS["b1"]["solutions"] == [-3, 1], "b1 : g(x) = 2 ⇔ x = −3 ou x = 1 ; figure")
chb = [set(int(t) for t in re.findall(r"-?\d+", c)) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [c == set(sol) for c in chb])
V.ok(sp.solve(sp.diff(gx, x), x) == [-1] and gx.subs(x, -1) == -2 and gx.subs(x, -4) == 7 and gx.subs(x, 2) == 7,
     "b1 : minimum −2 en −1 ; g(−4) = g(2) = 7 (courbe dans le quadrillage)")
croiss = all(sp.diff(gx, x).subs(x, t) >= 0 for t in [sp.Rational(-1) + sp.Rational(k, 20) for k in range(21)])
negat = all(gx.subs(x, t) < 0 for t in [sp.Rational(-1) + sp.Rational(k, 20) for k in range(21)])
V.vf(Q["b2"], croiss and negat)
V.ok(POINTS["b2"] == {"g(-1)": -2, "g(0)": -1}, "b2 : figure (de −2 à −1)")
m3 = Fr(-2 - 7, 4 - (-2))
V.ok(m3 == Fr(-3, 2) and POINTS["b3"] == {"A": (-2, 7), "B": (4, -2), "dx": 6, "dy": -9}, "b3 : m = −9/6 = −3/2 ; figure")
V.saisies(Q["b3"], sp.Rational(-3, 2))
V.ok([-m3, 1 / m3, Fr(-2 + 7, 4 - 2), -9] == [Fr(3, 2), Fr(-2, 3), Fr(5, 2), -9], "b3 : distracteurs 1,5 ; −2/3 ; 5/2 ; −9")
q4 = POINTS["b4"]
V.ok(q4 == {"min": 5, "Q1": 12, "Me": 20, "Q3": 28, "max": 45}, "b4 : valeurs du diagramme")
V.cle(Q["b4"], [q4["Me"] == 20, q4["Q3"] - q4["Q1"] == 16, True, q4["max"] - q4["min"] == 45, False])
V.ok(q4["max"] - q4["min"] == 40, "b4 : étendue 40")
moy = Fr(11 * 5 + 17, 6)
V.ok(moy == 12 and POINTS["b5"]["notes"] == [11] * 5 + [17] and Fr(sum(POINTS["b5"]["notes"]), 6) == 12, "b5 : (55 + 17) ÷ 6 = 12 ; figure")
V.saisies(Q["b5"], 12)
V.ok(Fr(11 + 17, 2) == 14, "b5 : distracteur 14 = moyenne de 11 et 17")

# ================================================================ quiz 3
V.titre("Quiz 3 : probabilités, Seconde, réponses courtes")
T = {"AT": 30, "AnT": 70, "nAT": 20, "nAnT": 130}
nT, nA, tot = T["AT"] + T["nAT"], T["AT"] + T["AnT"], sum(T.values())
V.ok((nT, nA, tot) == (50, 100, 250) and POINTS["c1"] == {"AT": 30, "T": 50, "A": 100, "total": 250}, "c1 : tableau cohérent ; figure")
for t in ("$30$", "$70$", "$20$", "$130$", "$50$", "$200$", "$100$", "$150$", "$250$"):
    V.ok(t in Q["c1"]["enonce"], f"c1 : {t} dans le tableau")
V.cle(Q["c1"], [d(c) == Fr(T["AT"], nT) for c in Q["c1"]["choix"]])
V.ok([d(c) for c in Q["c1"]["choix"][1:]] == [Fr(30, 100), Fr(30, 250), Fr(50, 250)], "c1 : distracteurs P_A(T), P(A ∩ T), P(T)")
pB = d("0.8") * d("0.35") + d("0.2") * d("0.1")
V.ok(pB == d("0.3") and POINTS["c2"] == {"PA": 0.8, "PAB": 0.35, "PAbB": 0.1}, "c2 : P(B) = 0,28 + 0,02 = 0,3 ; figure")
for t in ("0{,}8", "0{,}2", "0{,}35", "0{,}65", "0{,}1", "0{,}9"):
    V.ok(t in FIG["c2_enonce"], f"c2 : {t} sur l'arbre de l'énoncé")
V.saisies(Q["c2"], sp.Rational(3, 10))
V.ok([d("0.35") + d("0.1"), d("0.28"), (d("0.35") + d("0.1")) / 2, d("0.02")] == [d("0.45"), d("0.28"), d("0.225"), d("0.02")], "c2 : distracteurs")
pr = d("0.35") * d("0.6")
V.cle(Q["c3"], [d(c) == pr * 100 for c in Q["c3"]["choix"]])
V.ok(pr == d("0.21") and round(float(Fr(35, 60)) * 100, 1) == 58.3, "c3 : 0,35 × 0,6 = 0,21 ; distracteur 35/60 ≈ 58,3 %")
c4 = d("1.1") * d("1.1") * d("0.8")
V.ok(c4 == d("0.968") and c4 - 1 == d("-0.032") and POINTS["c4"]["valeurs"] == [100, 110, 121, 96.8], "c4 : 1,1² × 0,8 = 0,968 ; −3,2 % ; figure")
V.ok("0{,}968" in Q["c4"]["etapes"][2] and "3{,}2" in Q["c4"]["etapes"][4] and "coefficient" in Q["c4"]["etapes"][1], "c4 : étapes dans l'ordre")
rejet = [d("1.3") > 1, 50 * d("0.7") != 65 and 65 > 50, Fr(8 + 11 + 14, 3) != 11, Fr(2 - 5, 3 - 0) != 1 and Fr(2 - 5, 3) < 0, (-4) ** 2 != 16]
V.cle(Q["c5"], rejet)
V.ok(POINTS["c5"]["m"] == -1, "c5 : figure (m = −1)")

# ================================================================ épreuve
V.titre("Épreuve : la salle d'escalade")
t1 = Fr(15 - 12, 12)
V.ok(t1 == Fr(1, 4), "x1 : (15 − 12)/12 = 25 %")
V.cle(Q["x1"], [d(c.replace("+", "")) == t1 * 100 for c in Q["x1"]["choix"]])
V.ok(Fr(3, 15) * 100 == 20, "x1 : distracteur 3/15 = 20 %")
t2 = 1 - Fr(12, 15)
V.ok(t2 == Fr(1, 5) and Fr(1) / Fr(5, 4) == Fr(4, 5), "x2 : 12/15 = 0,8 = 1/1,25 : baisse de 20 %")
V.saisies(Q["x2"], 20)
v3 = 2500 * d("1.08") ** 2
V.ok(v3 == 2916 and 2500 * d("1.08") == 2700 and POINTS["x3"]["valeurs"][:2] == [2500, 2700], "x3 : 2 500 → 2 700 → 2 916")
V.saisies(Q["x3"], 2916)
V.ok(2500 * d("1.16") == 2900, "x3 : distracteur 2 900 (taux ajoutés)")
serie = [v for v, e in zip(POINTS["epreuve"]["seances"], POINTS["epreuve"]["effectifs"]) for _ in range(e)]
V.ok(len(serie) == 50 and median(serie) == 3 and Fr(sum(serie), 50) == d("3.12"), "x4 : série dépliée : médiane 3, moyenne 3,12")
V.cle(Q["x4"], [d(c) == median(serie) for c in Q["x4"]["choix"]])
f5 = Fr(sum(1 for v in serie if v >= 4), 50)
V.ok(f5 == Fr(2, 5), "x5 : 20/50 = 40 %")
V.saisies(Q["x5"], 40)
pS = d("0.4") * d("0.6") + d("0.6") * d("0.1")
V.ok(pS == d("0.3"), "x6 : P(S) = 0,24 + 0,06 = 0,3")
V.cle(Q["x6"], [d(c) == pS for c in Q["x6"]["choix"]])
V.ok([d(c) for c in Q["x6"]["choix"][1:]] == [d("0.6") + d("0.1"), d("0.24"), (d("0.6") + d("0.1")) / 2], "x6 : distracteurs 0,7 ; 0,24 ; 0,35")
pSC = d("0.4") * d("0.6") / pS
V.ok(pSC == d("0.8") and POINTS["x7"] == {"CS": 24, "nCS": 6} and Fr(24, 30) == pSC, "x7 : P_S(C) = 0,24/0,3 = 0,8 ; figure (24 sur 30)")
V.saisies(Q["x7"], sp.Rational(4, 5))
Bx = -(x - 8) * (x - 20)
racines = sorted(sp.solve(Bx, x))
pos = all((Bx.subs(x, t) > 0) == (8 < t < 20) for t in [sp.Rational(k, 4) for k in range(20, 101)])
V.cle(Q["x8"], [racines == [8, 20], pos, all(Bx.subs(x, t) > 0 for t in range(5, 8)),
                sp.expand(Bx - (-x ** 2 + 28 * x - 160)) == 0, Bx.subs(x, 12) == 48])
V.ok(Bx.subs(x, 12) == 32 and POINTS["x8"] == {"racines": [8, 20], "B12": 32}, "x8 : B(12) = 32 ; figure")

V.fin()
