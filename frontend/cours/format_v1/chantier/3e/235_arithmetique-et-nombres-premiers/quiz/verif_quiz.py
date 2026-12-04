# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Arithmétique et nombres premiers » (3e, notion 235).

Tous les calculs refaits en entiers exacts (divisions euclidiennes, primalité, décompositions, plus grand
diviseur commun, plus petit multiple commun, fractions irréductibles, conversions d'heures) ; réponses refusées
expliquées ; nombres dessinés dans les figures relus ; aucune figure d'énoncé ; données absentes du cours,
des exercices et de la fiche.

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
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!25")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_230.txt", "exercices.txt", "fiche_150.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
fi = sp.factorint


def ppcm(a, b):
    return a * b // math.gcd(a, b)


def divs(n):
    return [k for k in range(1, n + 1) if n % k == 0]


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:5]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_230.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(not any(q.get("figure") for q in V.QUESTIONS), "aucun schéma d'énoncé : il donnerait la réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")

V.titre("Données")
for mot in ("marché", "sablé", "guirlande", "$308$", "$396$", "$319$", "$32$ s", "$56$ s", "$224$", r"1\,792", r"1\,800",
            "$158$", "$117$", "$54$", "$161$", "$209$", "$221$", "$323$", "$89$", "$133$", "$203$", r"1\,100", "$65$", "$132$",
            "$306$", "$374$", r"1\,518", "$759$", "$253$", "$588$", "phare", "$46$", "$69$", "$114$", "$190$", "$570$", "navette",
            "$135$", "10 h 15", "jonquille", "trousse", "$44$ sachets", "$22$ sachets", "$147$", r"\dfrac{7}{9}", r"\dfrac{9}{11}",
            "2^5 \\times 7", "3^3 \\times 5 = 135", "$79$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le marché de Noël")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$308$ sablés", "$396$ chocolats", "17 h 00", "toutes les $32$ s", "toutes les $56$ s")),
     "contexte : 308 sablés, 396 chocolats, guirlandes de 32 s et 56 s allumées à 17 h 00")
q1, r1 = divmod(396, 5)
V.ok((q1, r1) == (79, 1) and 5 * 78 + 6 == 396 and 5 * 80 - 4 == 396 and Fr(396, 5) == Fr("79.2"), "x1 : 396 = 5 × 79 + 1 ; 5 × 78 + 6 et 5 × 80 − 4 (pièges) ; 79,2")
V.cle(Q["x1"], [True, False, False, False])
V.ok(DN["x1"]["dividende"] == 396 and (DN["x1"]["quotient"], DN["x1"]["reste"]) == (q1, r1)
     and DN["x1"]["lignes"] == ((39, 35, 4), (46, 45, 1)) and 39 - 35 == 4 and 46 - 45 == 1 and 5 * 7 == 35 and 5 * 9 == 45,
     "x1 : figure de la division posée (39 − 35 = 4, 46 − 45 = 1)")
V.vf(Q["x2"], sp.isprime(319))
V.ok(fi(319) == {11: 1, 29: 1} and 17 ** 2 == 289 <= 319 < 19 ** 2 and 319 % 7 == 4 and 319 // 7 == 45, "x2 : 319 = 11 × 29 ; tests jusqu'à 17 ; 319 = 7 × 45 + 4")
V.ok(DN["x2"]["essais"] == [(p, 319 // p, 319 % p) for p in (2, 3, 5, 7, 11)], "x2 : figure des essais 2, 3, 5, 7, 11 (quotients et restes)")
V.ok(fi(396) == {2: 2, 3: 2, 11: 1} and max(fi(396)) == 11, "x3 : 396 = 2² × 3² × 11")
V.saisies(Q["x3"], 11)
V.ok([int(r) for r in Q["x3"]["refusees"]] == [99, 33, 9] and not any(sp.isprime(int(r)) for r in Q["x3"]["refusees"]),
     "x3 : refusées 99, 33, 9 (aucun n'est premier)")
V.ok(DN["x3"]["etapes"] == [(2, 198), (2, 99), (3, 33), (3, 11)] and all(p * q in (396, 198, 99, 33) for p, q in DN["x3"]["etapes"]),
     "x3 : figure de l'arbre de 396")
V.ok(math.gcd(308, 396) == 44 and fi(308) == {2: 2, 7: 1, 11: 1} and Fr(308, 396) == Fr(7, 9), "x4 : 308 = 2² × 7 × 11 ; pgcd 44 ; 308/396 = 7/9")
V.cle(Q["x4"], [True, False, False, False])
V.ok(all(Fr(a, b) == Fr(7, 9) and math.gcd(a, b) > 1 for a, b in ((154, 198), (77, 99), (14, 18))), "x4 : 154/198, 77/99, 14/18 égales mais non irréductibles")
V.ok(sorted(DN["x4"]["num"]) == sorted(sp.factorint(308, multiple=True)) and sorted(DN["x4"]["den"]) == sorted(sp.factorint(396, multiple=True)),
     "x4 : figure des facteurs de 308 et 396")
V.ok(308 // 44 == 7 and 396 // 44 == 9 and math.gcd(7, 9) == 1, "x5 : 44 sachets de 7 sablés et 9 chocolats")
V.ok(DN["x5"] == {"sachets": 44, "par_sachet": (7, 9)}, "x5 : figure des 44 sachets")
communs = [k for k in divs(396) if 308 % k == 0]
V.ok(communs == divs(44) == [1, 2, 4, 11, 22, 44], "x6 : diviseurs communs = diviseurs de 44")
V.cle(Q["x6"], [308 // 22 == 14 and 396 // 22 == 18 and 308 % 22 == 0 and 396 % 22 == 0, 36 in communs, 88 in communs, True, 7 + 9 == 16])
V.ok(396 % 36 == 0 and 308 % 36 != 0 and Fr(308, 88) == Fr("3.5"), "x6 : 36 divise 396 mais pas 308 ; 308 ÷ 88 = 3,5")
V.ok(DN["x6"]["lignes"] == (44, 22, 36, 88), "x6 : figure des nombres de sachets testés")
V.ok(ppcm(32, 56) == 224 == 2 ** 5 * 7 and fi(32) == {2: 5} and fi(56) == {2: 3, 7: 1} and 32 * 56 == 1792, "x7 : 32 = 2⁵, 56 = 2³ × 7 ; ppcm 224 ; 32 × 56 = 1 792")
V.saisies(Q["x7"], 224)
V.ok([int(r) for r in Q["x7"]["refusees"]] == [32 * 56, math.gcd(32, 56), 32 + 56], "x7 : refusées 1 792 (produit), 8 (pgcd), 88 (somme)")
V.ok(DN["x7"] == {"periodes": (32, 56), "fin": 224} and 224 // 32 == 7 and 224 // 56 == 4, "x7 : figure, 7 cycles et 4 cycles")
V.ok(divmod(224, 60) == (3, 44) and 1800 // 224 == 8 and 1800 - 224 * 8 == 8, "x8 : 224 s = 3 min 44 s ; 1 800 = 224 × 8 + 8")
V.cle(Q["x8"], [fi(224) == {2: 5, 7: 1}, divmod(224, 60) == (3, 44), 1800 // 224 == 8, ppcm(32, 56) == 1792, 224 // 32 == 4])
V.ok(DN["x8"] == {"periode": 224, "duree": 1800, "points": 8} and r"$1\,800 = 224 \times 8 + 8$" in FIG["x8_corrige"],
     "x8 : figure de la frise, 8 rencontres")

# ====================================================================== quiz 1
V.titre("Quiz 1 : diviseurs et nombres premiers")
V.cle(Q["a1"], [11 * 14 + 4 == 158 and 0 <= 4 < 11, 11 * 13 + 15 == 158 and 15 < 11, 11 * 15 - 7 == 158 and False, 12 * 13 + 2 == 158 and False])
V.ok(divmod(158, 11) == (14, 4) and 11 * 13 + 15 == 158 and 11 * 15 - 7 == 158 and 12 * 13 + 2 == 158, "a1 : 158 = 11 × 14 + 4 ; les trois pièges sont des égalités justes mais pas la division euclidienne")
V.ok(DN["a1"] == {"pas": 11, "bonds": 14, "fin": 158}, "a1 : figure de 14 bonds de 11")
V.vf(Q["a2"], sp.isprime(117))
V.ok(117 == 9 * 13 and DN["a2"] == {"longueur": 13, "largeur": 9}, "a2 : 117 = 9 × 13 ; figure rectangle 13 × 9")
V.ok(divs(54) == [1, 2, 3, 6, 9, 18, 27, 54] and fi(54) == {2: 1, 3: 3} and (1 + 1) * (3 + 1) == 8, "a3 : 54 a 8 diviseurs")
V.saisies(Q["a3"], 8)
V.ok([int(r) for r in Q["a3"]["refusees"]] == [6, 4, 7], "a3 : refusées 6, 4 (moitié des diviseurs), 7")
V.ok(DN["a3"]["diviseurs"] == divs(54), "a3 : figure des diviseurs de 54 en paires")
for n, (p, q) in zip((161, 209, 221, 323), ((7, 23), (11, 19), (13, 17), (17, 19))):
    V.ok(p * q == n and sp.isprime(p) and sp.isprime(q), f"a4 : {n} = {p} × {q}, deux nombres premiers")
V.ok(Q["a4"]["droite"] == [r"$7 \times 23$", r"$11 \times 19$", r"$13 \times 17$", r"$17 \times 19$"]
     and DN["a4"]["lignes"] == [(161, 7, 23), (209, 11, 19), (221, 13, 17), (323, 17, 19)], "a4 : associations dans l'ordre (et figure)")
V.cle(Q["a5"], [sp.isprime(89), sp.isprime(1), sp.isprime(133), 203 % 7 == 0, 11 ** 2 > 89 and all(89 % p for p in (2, 3, 5, 7))])
V.ok(133 == 7 * 19 and 203 == 7 * 29, "a5 : 133 = 7 × 19 ; 203 = 7 × 29")
V.ok(DN["a5"]["essais"] == [(p, 89 // p, 89 % p) for p in (2, 3, 5, 7)], "a5 : figure des essais pour 89")

# ====================================================================== quiz 2
V.titre("Quiz 2 : décomposition et fractions irréductibles")
V.ok(fi(1100) == {2: 2, 5: 2, 11: 1}, "b1 : 1 100 = 2² × 5² × 11")
V.cle(Q["b1"], [True, False, False, 2 ** 3 * 5 ** 2 * 11 == 1100])
V.ok(4 * 25 * 11 == 1100 and 4 * 5 * 55 == 1100 and 2 ** 3 * 25 * 11 == 2200, "b1 : 4 × 25 × 11 et 2² × 5 × 55 justes mais pas en facteurs premiers ; 2³ × 5² × 11 = 2 200")
V.ok(DN["b1"]["etapes"] == [(2, 550), (2, 275), (5, 55), (5, 11)], "b1 : figure de l'arbre de 1 100")
V.vf(Q["b2"], math.gcd(65, 132) == 1)
V.ok(fi(65) == {5: 1, 13: 1} and fi(132) == {2: 2, 3: 1, 11: 1} and DN["b2"] == {"num": [5, 13], "den": [2, 2, 3, 11]}, "b2 : 65 = 5 × 13 et 132 = 2² × 3 × 11 (figure)")
V.ok(Fr(306, 374) == Fr(9, 11) and math.gcd(306, 374) == 34, "b3 : 306/374 = 9/11 (pgcd 34)")
V.saisies(Q["b3"], 11)
V.ok([int(r) for r in Q["b3"]["refusees"]] == [374 // 2, 22, 374] and Fr(306 // 2, 374 // 2) == Fr(153, 187), "b3 : refusées 187 (simplifié par 2 seulement), 22, 374")
V.ok(sorted(DN["b3"]["num"]) == sorted(sp.factorint(306, multiple=True)) and sorted(DN["b3"]["den"]) == sorted(sp.factorint(374, multiple=True)),
     "b3 : figure des facteurs de 306 et 374")
V.ok(1518 == 2 * 759 and 759 == 3 * 253 and 253 == 11 * 23 and all(253 % p for p in (3, 5, 7)) and fi(1518) == {2: 1, 3: 1, 11: 1, 23: 1}
     and 6 * 253 == 1518 and 7 + 5 + 9 == 21, "b4 : 1 518 = 2 × 759 = 2 × 3 × 253 = 2 × 3 × 11 × 23")
V.ok(DN["b4"]["etapes"] == [(2, 759), (3, 253), (11, 23)], "b4 : figure de l'arbre de 1 518")
N = 2 ** 2 * 3 * 7 ** 2
V.cle(Q["b5"], [N == 588, N % 14 == 0, N % 9 == 0, N % 147 == 0, False])
V.ok(147 == 3 * 7 ** 2 and N // 147 == 4 and N // 14 == 42, "b5 : 588 = 147 × 4 = 14 × 42 ; 4 et 49 ne sont pas premiers")
V.ok(DN["b5"] == {"facteurs": [2, 2, 3, 7, 7], "diviseurs": (14, 147)}, "b5 : figure des facteurs de N, 14 et 147")

# ====================================================================== quiz 3
V.titre("Quiz 3 : partages et rencontres")
V.cle(Q["c1"], [ppcm(16, 20) == v for v in (80, 320, 4, 36)])
V.ok(16 * 20 == 320 and math.gcd(16, 20) == 4 and 16 + 20 == 36, "c1 : refusés 320 (produit), 4 (pgcd), 36 (somme)")
V.ok(DN["c1"] == {"periodes": (16, 20), "fin": 80}, "c1 : figure des rencontres à 80 s")
V.vf(Q["c2"], math.gcd(46, 69) == 23)
V.ok(46 // 23 == 2 and 69 // 23 == 3 and DN["c2"] == {"trousses": 23, "par_trousse": (2, 3)}, "c2 : 23 trousses de 2 crayons et 3 gommes (figure)")
V.ok(math.gcd(114, 190) == 38 and 114 // 38 == 3 and 190 // 38 == 5, "c3 : pgcd(114 ; 190) = 38 : massifs de 3 tulipes et 5 jonquilles")
V.saisies(Q["c3"], 38)
V.ok([int(r) for r in Q["c3"]["refusees"]] == [2, 19, ppcm(114, 190)], "c3 : refusées 2, 19 (un seul facteur commun), 570 (ppcm)")
V.ok(sorted(DN["c3"]["a"]) == sorted(sp.factorint(114, multiple=True)) and sorted(DN["c3"]["b"]) == sorted(sp.factorint(190, multiple=True)),
     "c3 : figure des facteurs de 114 et 190")
V.ok(ppcm(27, 45) == 135 and fi(27) == {3: 3} and fi(45) == {3: 2, 5: 1} and divmod(135, 60) == (2, 15) and (8 * 60 + 135) == 10 * 60 + 15,
     "c4 : ppcm(27 ; 45) = 135 min = 2 h 15 ; 8 h 00 + 2 h 15 = 10 h 15")
V.ok(DN["c4"] == {"periodes": (27, 45), "fin": 135}, "c4 : figure des départs communs")
A, B = 2 ** 4 * 3 ** 2 * 5, 2 ** 3 * 3 * 5 ** 2 * 7
V.cle(Q["c5"], [math.gcd(A, B) == 2 ** 3 * 3 * 5, math.gcd(A, B) == 2 ** 3 * 3 * 5 * 7, ppcm(A, B) == 2 ** 4 * 3 ** 2 * 5 ** 2 * 7, ppcm(A, B) == A * B,
                Fr(A, B) == Fr(2 * 3, 5 * 7)])
V.ok(DN["c5"] == {"A": (4, 2, 1, 0), "B": (3, 1, 2, 1)} and A == math.prod(p ** e for p, e in zip((2, 3, 5, 7), DN["c5"]["A"]))
     and B == math.prod(p ** e for p, e in zip((2, 3, 5, 7), DN["c5"]["B"])), "c5 : figure du tableau des exposants")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")
    V.ok(not re.search(r"(choix|réponse|proposition) (n° ?)?[1-5A-E]\b|\b(première|deuxième|troisième|quatrième|cinquième) (réponse|proposition|affirmation)",
                       q["explication"]), f"{q['id']} : aucun choix cité par son rang")

V.fin()
