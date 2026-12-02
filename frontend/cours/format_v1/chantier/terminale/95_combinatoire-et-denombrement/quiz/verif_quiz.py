# -*- coding: utf-8 -*-
"""Vérifications du quiz « Combinatoire et dénombrement » (notion 95) : dénombrements recalculés par énumération.

    python verif_quiz.py
"""
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, perm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, POINTS = V.Q, V.FIGM.POINTS


def anagrammes(mot):
    return len(set(permutations(mot)))


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — menus")
V.ok(len(list(product(range(4), range(5), range(3)))) == 60, "60 menus (énumération)")
V.saisies(Q["a1"], 60)

V.titre("a2 — mots de 3 lettres")
n3 = len(list(product(range(26), repeat=3)))
V.cle(Q["a2"], [n3 == v for v in (26 ** 3, 26 * 25 * 24, comb(26, 3), 78)])

V.titre("a3 — parties d'un ensemble à 6 éléments")
parties = sum(1 for k in range(7) for _ in combinations(range(6), k))
V.vf(Q["a3"], parties == 64)

V.titre("a4 — bureaux parmi 12")
V.ok(len(list(permutations(range(12), 3))) == 1320 and POINTS["a4"] == [12, 11, 10], "1 320 (énumération) ; figure : 12 × 11 × 10")
V.saisies(Q["a4"], 1320)

V.titre("a5 — factorielles et anagrammes")
V.cle(Q["a5"], [anagrammes("NOMBRE") == 720, factorial(0) == 0, all(factorial(n + 1) == (n + 1) * factorial(n) for n in range(15)),
                factorial(5) // factorial(3) == 20, anagrammes("ELLE") == 24])
V.ok(anagrammes("ELLE") == 6, "« ELLE » : 6 anagrammes (explication)")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — C(8,2)")
V.cle(Q["b1"], [comb(8, 2) == v for v in (28, 56, 16, 64)])

V.titre("b2 — symétrie")
V.vf(Q["b2"], comb(12, 9) == comb(12, 3) == 220)

V.titre("b3 — associer")
V.ok([comb(5, 2), comb(6, 3), comb(9, 1), comb(10, 0)] == [10, 20, 9, 1], "10 ; 20 ; 9 ; 1")
V.ok(Q["b3"]["droite"] == [r"$10$", r"$20$", r"$9$", r"$1$"], "droite dans l'ordre")
V.ok(all(POINTS["b3"][(n, k)] == comb(n, k) for (n, k) in POINTS["b3"]), "figure b3 : triangle de Pascal exact")
V.ok(all(POINTS["b3"][(n, k)] == POINTS["b3"][(n - 1, k - 1)] + POINTS["b3"][(n - 1, k)] for (n, k) in POINTS["b3"] if 0 < k < n), "figure b3 : relation de Pascal")

V.titre("b4 — chemins de O(0;0) à A(4;2)")
W, H = POINTS["b4"]["W"], POINTS["b4"]["H"]
chemins = set(p for p in permutations("D" * W + "H" * H))
V.ok(len(chemins) == comb(W + H, H) == 15, f"{len(chemins)} chemins (énumération)")
ch = POINTS["b4"]["chemin"]
V.ok(Counter(ch) == Counter({"D": 4, "H": 2}), "figure b4 : le chemin dessiné va bien de O à A")
V.saisies(Q["b4"], 15)

V.titre("b5 — relation de Pascal")
V.ok(all(comb(n, k) == comb(n - 1, k - 1) + comb(n - 1, k) for n in range(2, 20) for k in range(1, n)), "relation vérifiée pour n < 20")
E = range(7)
a = 0
avec = sum(1 for P in combinations(E, 3) if a in P)
sans = sum(1 for P in combinations(E, 3) if a not in P)
V.ok(avec == comb(6, 2) and sans == comb(6, 3) and avec + sans == comb(7, 3), "double comptage sur un exemple (n = 7, k = 3)")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — reconnaître le modèle")
V.ok(len(list(product(range(10), repeat=3))) == 10 ** 3, "codes : 10³")
V.ok(len(list(permutations(range(7), 3))) == 7 * 6 * 5, "podiums : 7 × 6 × 5")
V.ok(len(list(permutations(range(6)))) == factorial(6), "rangements : 6!")
V.ok(len(list(combinations(range(9), 4))) == comb(9, 4), "équipes : C(9, 4)")

V.titre("c2 — exactement 2 rouges")
urne = ["R"] * 6 + ["V"] * 4
tir = list(combinations(range(10), 3))
fav = sum(1 for T in tir if sum(urne[i] == "R" for i in T) == 2)
p = Fraction(fav, len(tir))
V.ok(p == Fraction(1, 2), f"P = {p} (énumération)")
V.saisies(Q["c2"], Fraction(1, 2).numerator / Fraction(1, 2).denominator)

V.titre("c3 — au moins une femme")
pers = ["H"] * 6 + ["F"] * 5
nb = sum(1 for T in combinations(range(11), 4) if any(pers[i] == "F" for i in T))
V.cle(Q["c3"], [nb == v for v in (315, 330, 600, 15)])

V.titre("c4 — équipes non distinguées")
rep = {frozenset([frozenset(T), frozenset(set(range(8)) - set(T))]) for T in combinations(range(8), 4)}
V.ok(len(rep) == 35, f"{len(rep)} répartitions (énumération)")
V.saisies(Q["c4"], 35)

V.titre("c5 — vrai ou faux")
codes_dist = len(list(permutations(range(10), 3)))
V.cle(Q["c5"], [anagrammes("RADAR") == 30, codes_dist == 9 ** 3, sum(comb(6, k) for k in range(7)) == 64,
                comb(32, 4) == 32 * 31 * 30 * 29, len(list(permutations(range(5), 2))) == 20])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — association de 15 membres (9 F, 6 H)")
membres = ["F"] * 9 + ["H"] * 6
bur = list(permutations(range(15), 3))
V.ok(len(bur) == 2730 and POINTS["x1"] == [15, 14, 13], "2 730 bureaux (énumération) ; figure 15 × 14 × 13")
V.saisies(Q["x1"], 2730)
com = list(combinations(range(15), 4))
V.cle(Q["x2"], [len(com) == v for v in (comb(15, 4), 15 ** 4, 15 * 14 * 13 * 12, 60)])
deux = sum(1 for T in com if sum(membres[i] == "F" for i in T) == 2)
V.ok(deux == 540 and POINTS["x3"] == (36, 15), "540 comités à 2 femmes ; figure 36 × 15")
V.saisies(Q["x3"], 540)
aumoins = sum(1 for T in com if any(membres[i] == "F" for i in T))
V.ok(aumoins == 1350 and comb(6, 4) == 15 and Fraction(aumoins, len(com)) == Fraction(90, 91), "1 350 comités, probabilité 90/91")
V.vf(Q["x5"], comb(15, 4) == comb(15, 11))
V.ok(Fraction(deux, len(com)) == Fraction(36, 91), "P(exactement 2 femmes) = 36/91")
V.saisies(Q["x6"], 36 / 91)
photos = factorial(9) * factorial(6)
V.cle(Q["x7"], [photos == v for v in (factorial(9) * factorial(6), factorial(15), 54, comb(15, 9))])
pres_f = sum(1 for b in bur if membres[b[0]] == "F")
V.cle(Q["x8"], [2 ** 15 == 32768 and sum(comb(15, k) for k in range(16)) == 2 ** 15, comb(14, 3) + comb(14, 4) == comb(15, 4),
                pres_f == 9 * 14 * 13 == 1638, len(com) == 15 ** 4])

V.fin()
