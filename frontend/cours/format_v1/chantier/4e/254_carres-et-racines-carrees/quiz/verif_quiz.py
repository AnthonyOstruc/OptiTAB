# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Carrés et racines carrées » (4e, notion 254).

Tous les calculs refaits en nombres exacts (carrés et racines avec sympy, encadrements par les carrés, arrondis
au dixième par comparaison exacte avec les milieux) ; réponses refusées expliquées ; leurres des QCM tous faux ;
nombres dessinés dans les figures relus ; figure du contexte sans vert ; données absentes du cours, des exercices
et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV",)  # notes vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_249.txt", "exercices.txt", "fiche_169.txt"))
DN = MF.DONNEES
R = sp.Rational
rac = sp.sqrt


def d(t):
    """'3,7' → Rational exact."""
    return sp.nsimplify(t.replace("{,}", ".").replace(",", ".").replace(r"\,", "").replace("−", "-"), rational=True)


def arrondi_dixieme(x):
    """Arrondi au dixième d'un réel positif exact (comparaison exacte avec le milieu)."""
    k = sp.floor(10 * x)
    return R(k, 10) if x < R(2 * k + 1, 20) else R(k + 1, 10)


def nombres(c):
    """Nombres d'un choix « Entre $7$ et $8$ » → [7, 8]."""
    return [d(m) for m in re.findall(r"\$(-?[\d{},]+)\$", c)]


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[3], P[4], P[4]],
     "épreuve : parties I, II, III, III, IV, IV, V, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_249.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(all(not q.get("figure") for q in V.QUESTIONS) and EXO.get("contexte_figure") == "x_contexte",
     "pas de figure d'énoncé ; le contexte de l'épreuve a la sienne")

V.titre("Données")
for mot in ("(-9)^2", "0{,}7^2", "-4^2", "(-4)^2", r"2 \times 4^2", r"(2 \times 4)^2", "sqrt{1{,}69}", "sqrt{-25}", "sqrt{0{,}81}",
            "144 + 25", "sqrt{11}", "sqrt{57}", "sqrt{53}", "7{,}3", "sqrt{150}", "12{,}2", "sqrt{40}", "6{,}3", "39{,}69", "40{,}96",
            "sqrt{28}", "5{,}29", "x^2 = 81", "x^2 = -16", "5x^2 = 320", "841", "37{,}21", "1{,}6", "2{,}56", "sqrt{14}", "13{,}69",
            "14{,}44", "7{,}29", "2{,}7", "162", "11{,}56", "sqrt{23}", "potager"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : les potagers carrés du collège")
A_c, B_a, C_a = R(16, 10), 9, 14
V.ok(DN["contexte"] == {"A": 1.6, "B": 9, "C": 14} and "otGreen" not in FIG["x_contexte"], "contexte : A côté 1,6 ; B 9 m² ; C 14 m² ; aucune réponse")
aA = A_c ** 2
V.cle(Q["x1"], [d(c.split("$")[1]) == aA for c in Q["x1"]["choix"]])
V.ok(aA == R(256, 100) and [d(c.split("$")[1]) for c in Q["x1"]["choix"][1:]] == [2 * A_c, aA / 10, aA * 10],
     "x1 : 2,56 m² ; leurres 3,2 (double), 0,256 et 25,6 (virgule)")
V.ok(1 + R(6, 10) + R(6, 10) + R(36, 100) == aA and DN["x1"]["morceaux"] == (1, 0.6, 0.6, 0.36), "x1 : figure 1 + 0,6 + 0,6 + 0,36 = 2,56")
V.vf(Q["x2"], rac(B_a) == R(45, 10))
V.ok(rac(B_a) == 3 and R(9, 2) == R(45, 10) and R(45, 10) ** 2 == R(2025, 100), "x2 : √9 = 3 ; 4,5 = 9 ÷ 2 ; 4,5² = 20,25")
V.cle(Q["x3"], [nombres(c)[0] < rac(C_a) < nombres(c)[1] and nombres(c)[1] - nombres(c)[0] == 1 for c in Q["x3"]["choix"]])
V.ok(3 ** 2 < C_a < 4 ** 2 and R(C_a, 2) == 7, "x3 : 9 < 14 < 16 ; leurre 7 = 14 ÷ 2")
r14 = arrondi_dixieme(rac(C_a))
V.saisies(Q["x4"], r14)
V.ok(r14 == R(37, 10) and R(37, 10) ** 2 == R(1369, 100) and R(38, 10) ** 2 == R(1444, 100) and R(375, 100) ** 2 > C_a,
     "x4 : 3,7² = 13,69 < 14 < 14,44 = 3,8² ; 3,75² > 14 donc arrondi 3,7")
V.ok([d(r) for r in Q["x4"]["refusees"]] == [R(C_a, 2), C_a ** 2, R(38, 10)], "x4 : refusés 7 (moitié), 196 (carré), 3,8 (mauvais arrondi)")
V.ok(R(374, 100) ** 2 == R(139876, 10000) and R(375, 100) ** 2 == R(140625, 10000), "x4 : 3,74² = 13,987 6 et 3,75² = 14,062 5")
aD = R(729, 100)
sol = sp.solve(sp.Symbol("x") ** 2 - aD)
V.ok(sorted(sol) == [R(-27, 10), R(27, 10)], "x5 : x² = 7,29 a pour solutions −2,7 et 2,7")
V.cle(Q["x5"], [c == r"$c = 2{,}7$" for c in Q["x5"]["choix"]])
V.ok(aD / 2 == R(3645, 1000) and aD ** 2 == R(531441, 10000), "x5 : leurres 3,645 (moitié) et 53,144 1 (carré)")
c6 = sp.solve(2 * sp.Symbol("c", positive=True) ** 2 - 162)
V.saisies(Q["x6"], c6[0])
V.ok(c6 == [9] and [d(r) for r in Q["x6"]["refusees"]] == [R(162, 2), -9, R(81, 2)] and DN["x6"] == {"cote": 9, "nb": 2, "aire": 162},
     "x6 : c = 9 ; refusés 81 (sans racine), −9 (négatif), 40,5 (moitié)")
aG = aA + B_a
V.cle(Q["x7"], [aG == R(1156, 100), A_c + 3 == rac(aG), rac(aG) == R(34, 10), aG / 2 == rac(aG), R(34, 10) ** 2 == aG])
V.ok(A_c + 3 == R(46, 10) and R(46, 10) ** 2 == R(2116, 100) and DN["x7"]["cotes"] == (1.6, 3, 3.4), "x7 : 4,6² = 21,16 ≠ 11,56 ; figure 1,6, 3, 3,4")
aH = B_a + C_a
V.ok(aH == 23 and 4 ** 2 < aH < 5 ** 2 and arrondi_dixieme(rac(23)) == R(48, 10) and arrondi_dixieme(3 + rac(14)) == R(67, 10),
     "x8 : √23 ≈ 4,8 ; 3 + √14 ≈ 6,7")
V.cle(Q["x8"], [r"\sqrt{23}" in c for c in Q["x8"]["choix"]])
V.ok([d(c.split("$")[1]) for c in Q["x8"]["choix"][2:]] == [R(aH, 2), aH], "x8 : leurres 11,5 (moitié) et 23 (aire)")
V.ok(DN["x8"]["aires"] == (9, 14, 23), "x8 : figure 9 + 14 = 23")

# ====================================================================== quiz 1
V.titre("Quiz 1 : carré et racine carrée")
V.cle(Q["a1"], [d(c.strip("$")) == (-9) ** 2 for c in Q["a1"]["choix"]])
V.ok([d(c.strip("$")) for c in Q["a1"]["choix"][1:]] == [-81, -18, 18], "a1 : leurres −81 (−9²), −18 et 18 (double)")
V.vf(Q["a2"], R(7, 10) ** 2 == R(49, 100))
vals = [sp.sympify(e) for _, e in DN["a3"]]
V.ok(vals == [-16, 16, 32, 64] and [v for v, _ in DN["a3"]] == vals, "a3 : −4² = −16, (−4)² = 16, 2 × 4² = 32, (2 × 4)² = 64 (évalués)")
V.ok(Q["a3"]["droite"] == [f"${v}$" for v in vals] and len(set(vals)) == 4, "a3 : associations dans l'ordre, valeurs distinctes")
V.saisies(Q["a4"], rac(R(169, 100)))
V.ok(rac(R(169, 100)) == R(13, 10) and [d(r) for r in Q["a4"]["refusees"]] == [R(169, 200), 13, R(-13, 10)], "a4 : 1,3 ; refusés 0,845, 13, −1,3")
V.cle(Q["a5"], [not sp.sqrt(-25).is_real, rac(R(81, 100)) == R(9, 100), rac(144 + 25) == 13, rac(144) + rac(25) == 13, rac(11) ** 2 == 11])

# ====================================================================== quiz 2
V.titre("Quiz 2 : encadrer et approcher")
V.cle(Q["b1"], [nombres(c)[0] < rac(57) < nombres(c)[1] for c in Q["b1"]["choix"]])
V.ok(R(57, 2) == R(285, 10) and 28 ** 2 == 784, "b1 : leurre 28 et 29 (moitié 28,5)")
V.vf(Q["b2"], rac(53) > R(73, 10))
V.ok(R(73, 10) ** 2 == R(5329, 100), "b2 : 7,3² = 53,29 > 53")
r150 = arrondi_dixieme(rac(150))
V.saisies(Q["b3"], r150)
V.ok(r150 == R(122, 10) and R(122, 10) ** 2 == R(14884, 100) and R(123, 10) ** 2 == R(15129, 100) and R(1225, 100) ** 2 == R(1500625, 10000),
     "b3 : 12,2² = 148,84 ; 12,3² = 151,29 ; 12,25² = 150,062 5 > 150")
V.ok([d(r) for r in Q["b3"]["refusees"]] == [12, 75, R(123, 10)], "b3 : refusés 12, 75 (moitié), 12,3 (mauvais arrondi)")
e4 = Q["b4"]["etapes"]
V.ok(6 ** 2 == 36 and 7 ** 2 == 49 and R(63, 10) ** 2 == R(3969, 100) and R(64, 10) ** 2 == R(4096, 100) and R(63, 10) < rac(40) < R(64, 10),
     "b4 : 36 < 40 < 49 ; 39,69 < 40 < 40,96 ; 6,3 < √40 < 6,4")
V.ok(e4 == [r"$6^2 = 36 < 40 < 49 = 7^2$", r"$6 < \sqrt{40} < 7$", r"$6{,}3^2 = 39{,}69 < 40 < 40{,}96 = 6{,}4^2$", r"$6{,}3 < \sqrt{40} < 6{,}4$"],
     "b4 : ordre entier puis dixième, chaque fois carrés puis racines")
V.ok(DN["b4"] == {"entiers": (6, 7), "dixiemes": (6.3, 6.4)}, "b4 : figure 6,3 < √40 < 6,4")
V.cle(Q["b5"], [rac(28) > 5, rac(28) == R(529, 100), rac(28) < R(53, 10), rac(28) > rac(29),
                sp.Abs(rac(28) - R(529, 100)) < R(5, 1000)])
V.ok(R(529, 100) ** 2 == R(279841, 10000) and DN["b5"]["carres"] == (25, 27.9841, 28.09), "b5 : 5,29² = 27,984 1 ≠ 28 ; tableau des carrés")

# ====================================================================== quiz 3
V.titre("Quiz 3 : équations et sommes d'aires")
s81 = sorted(sp.solve(sp.Symbol("x") ** 2 - 81))
V.cle(Q["c1"], [c == "$9$ et $-9$" for c in Q["c1"]["choix"]])
V.ok(s81 == [-9, 9] and DN["c1"]["solutions"] == (-9, 9), "c1 : solutions −9 et 9")
V.vf(Q["c2"], sp.solve(sp.Symbol("x", real=True) ** 2 + 16) == [])
s3 = sp.solve(5 * sp.Symbol("x", positive=True) ** 2 - 320)
V.saisies(Q["c3"], s3[0])
V.ok(s3 == [8] and [d(r) for r in Q["c3"]["refusees"]] == [R(320, 5), R(320, 10), -8], "c3 : 8 ; refusés 64 (sans racine), 32, −8")
egal = [(a ** 2 + b ** 2 == c ** 2) for (a, b, c), _ in DN["c4"]]
V.ok(egal == [True, False] and [e for _, e in DN["c4"]] == egal and 20 ** 2 + 21 ** 2 == 841 and 6 ** 2 + 7 ** 2 == 85, "c4 : 400 + 441 = 841 = 29² ; 36 + 49 = 85 ≠ 81")
V.cle(Q["c4"], [egal == [True, False], egal == [False, True], all(egal), not any(egal)])
a1_, a2_ = R(11, 10) ** 2, 36
V.cle(Q["c5"], [a1_ == R(121, 100), R(11, 10) + 6 == rac(a1_ + a2_), a1_ + a2_ == R(3721, 100) and rac(a1_ + a2_) == R(61, 10),
                rac(a1_) + rac(a2_) == rac(a1_ + a2_), R(61, 10) ** 2 == a1_ + a2_])
V.ok(DN["c5"]["cotes"] == (1.1, 6, 6.1), "c5 : figure 1,1 ; 6 ; 6,1")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
