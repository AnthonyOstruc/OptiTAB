# -*- coding: utf-8 -*-
"""Vérification du contenu de la notion 568 « Vocabulaire ensembliste et logique » (créée le 26/11).
Ensembles calculés avec les ensembles Python, intervalles et propositions testés sur une grille fine de réels,
dénombrements faits par énumération, données des figures relues."""
import importlib.util
import itertools
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_570.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


GRILLE = [F(k, 8) for k in range(-80, 121)]          # réels de -10 à 15 au pas de 1/8 (bornes comprises)


def dans(x, a, fa, b, fb):
    """x dans l’intervalle (a, b) ; a / b = None pour l’infini ; fa / fb : borne fermée ?"""
    g = True if a is None else (x >= a if fa else x > a)
    d = True if b is None else (x <= b if fb else x < b)
    return g and d


def meme(p, q):
    return all(p(x) == q(x) for x in GRILLE)


spec = importlib.util.spec_from_file_location("fig568", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

# ---------------- cours
I = lambda x: dans(x, -2, True, 3, True)
J = lambda x: dans(x, 1, False, 5, True)
ok(meme(lambda x: I(x) and J(x), lambda x: dans(x, 1, False, 3, True)), "cours : I ∩ J = ]1 ; 3]")
ok(meme(lambda x: I(x) or J(x), lambda x: dans(x, -2, True, 5, True)), "cours : I ∪ J = [-2 ; 5]")
K = lambda x: dans(x, None, False, 1, True)
L4 = lambda x: dans(x, -3, True, 4, True)
ok(meme(lambda x: K(x) and L4(x), lambda x: dans(x, -3, True, 1, True)), "cours : ]-inf ; 1] ∩ [-3 ; 4]")
ok(meme(lambda x: K(x) or L4(x), lambda x: dans(x, None, False, 4, True)), "cours : ]-inf ; 1] ∪ [-3 ; 4]")
E10, A10, B10 = set(range(1, 11)), {2, 4, 6, 8, 10}, {1, 2, 3, 4}
ok(A10 & B10 == {2, 4} and A10 | B10 == {1, 2, 3, 4, 6, 8, 10} and E10 - A10 == {1, 3, 5, 7, 9}, "cours : exemple du II")
ok(len(A10 | B10) == len(A10) + len(B10) - len(A10 & B10) == 7, "cours : 5 + 4 - 2 = 7")
ok(len(list(itertools.product([1, 2, 3], "PF"))) == 6 and 3 * 4 == 12 and 10 * 10 == 100, "cours : produits cartésiens")
ok((12 - 4, 9 - 4, 12 + 9 - 4, 30 - (12 + 9 - 4)) == (8, 5, 17, 13), "cours : la classe de 30 élèves")
ok(F(1, 2) ** 2 < F(1, 2) and all((n * (n + 1)) % 2 == 0 for n in range(200)), "cours : contre-exemple, disjonction")
ok(all((n * n) % 2 == 1 for n in range(1, 200, 2)), "cours : contraposée n impair")
ok(sorted(x for x in range(-10, 11) if x * x == 4) == [-2, 2], "cours : x² = 4")

# ---------------- nouveau-1
nombres = {"5": F(5), "-4": F(-4), "3/4": F(3, 4), "-2,5": F(-5, 2), "2/3": F(2, 3), "racine 9": F(3)}
irrationnels = {"racine 5", "pi/2"}


def decimal(q):
    d = q.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


ok(sorted(k for k, q in nombres.items() if q.denominator == 1 and q >= 0) == ["5", "racine 9"], "1 Q1 : N")
ok(sorted(k for k, q in nombres.items() if q.denominator == 1) == ["-4", "5", "racine 9"], "1 Q1 : Z")
ok(sorted(k for k, q in nombres.items() if decimal(q)) == sorted(["5", "-4", "3/4", "-2,5", "racine 9"]), "1 Q2 : D")
ok([k for k, q in nombres.items() if not decimal(q)] == ["2/3"], "1 Q3")
ok(all(int(5 ** .5) ** 2 != 5 for _ in [0]) and irrationnels == {"racine 5", "pi/2"}, "1 Q4")

# ---------------- nouveau-2
I2 = lambda x: dans(x, -4, True, 2, False)
J2 = lambda x: dans(x, 0, True, None, False)
ok(meme(lambda x: I2(x) and J2(x), lambda x: dans(x, 0, True, 2, False)), "2 Q2")
ok(meme(lambda x: I2(x) or J2(x), lambda x: dans(x, -4, True, None, False)), "2 Q3")
ok(not (I2(2) and J2(2)) and (I2(2) or J2(2)), "2 Q4")
ok(not any(I2(x) and dans(x, 5, False, 8, True) for x in GRILLE), "2 Q5 : intersection vide")
ok(meme(lambda x: not J2(x), lambda x: dans(x, None, False, 0, False)), "2 Q5 : complémentaire")

# ---------------- nouveau-3
E, A, B = FIG.E12, FIG.A12, FIG.B12
ok(E == set(range(1, 13)) and A == {2, 4, 6, 8, 10, 12} and B == {3, 6, 9, 12}, "3 Q1 (figure)")
ok(A & B == {6, 12} == {n for n in E if n % 6 == 0}, "3 Q2")
ok(A | B == {2, 3, 4, 6, 8, 9, 10, 12} and len(A | B) == 6 + 4 - 2 == 8, "3 Q3")
ok(E - A == {1, 3, 5, 7, 9, 11}, "3 Q4")
ok(E - (A | B) == {1, 5, 7, 11} and len((E - A) | (E - B)) == 10, "3 Q5 (et le piège)")

# ---------------- nouveau-4
ok(len(list(itertools.product(range(3), range(4)))) == 12 and len(list(itertools.product(range(3), range(4), range(2)))) == 24, "4 Q1-Q2")
AB = set(itertools.product([1, 2, 3], "ab"))
BA = set(itertools.product("ab", [1, 2, 3]))
ok(len(AB) == len(BA) == 6 and AB != BA, "4 Q3")
AA = list(itertools.product([1, 2, 3], repeat=2))
ok(len(AA) == 9 and [c for c in AA if c[0] < c[1]] == [(1, 2), (1, 3), (2, 3)], "4 Q4")
codes = list(itertools.product(range(10), repeat=2))
ok(len(codes) == 100 and sum(1 for a, b in codes if a != b) == 90 == 10 * 9, "4 Q5")

# ---------------- nouveau-5
ok(meme(lambda x: not (x > 3), lambda x: x <= 3), "5 Q1")
ok(meme(lambda x: not (-1 < x <= 4), lambda x: x <= -1 or x > 4), "5 Q2")
ok(not any(n * n == 2 for n in range(-100, 101)), "5 Q5")

# ---------------- nouveau-6
ok(3 ** 2 == 9 and (-3) ** 2 == 9, "6 Q3")
ok(all(x * x > 4 for x in GRILLE if x > 2) and (-3) ** 2 > 4 and not (-3 > 2), "6 Q4")
ok(meme(lambda x: x * x == 9, lambda x: x == 3 or x == -3), "6 Q5")

# ---------------- nouveau-7 (QCM)
b7 = bloc("7217")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b7) == list("cbbbcbb"), "QCM : réponses c b b b c b b")
ok(F(7, 4) == F(175, 100) and decimal(F(7, 4)) and F(7, 4).denominator != 1, "QCM Q1")
ok(meme(lambda x: dans(x, 1, True, 5, True) and dans(x, 3, False, 8, True), lambda x: dans(x, 3, False, 5, True)), "QCM Q2")
ok(10 + 7 - 3 == 14, "QCM Q3")
ok(meme(lambda x: not dans(x, 2, True, 5, True), lambda x: x < 2 or x > 5), "QCM Q4")
ok(len(list(itertools.product([0, 1], "abc"))) == 6 and not (0 ** 2 > 0), "QCM Q6-Q7")

# ---------------- nouveau-8
ok(F(1, 2) ** 2 == F(1, 4) < F(1, 2), "8 Q1")
ok(all((n * n + n + 1) % 2 == 1 for n in range(500)), "8 Q4")
ok(all(abs(x) >= x for x in GRILLE), "8 Q5")

# ---------------- nouveau-9
ok(all(((2 * k + 1) ** 2 - 1) // 2 == 2 * k * k + 2 * k for k in range(200)), "9 Q2")
ok(all(a + b <= 10 for a in GRILLE for b in GRILLE if a <= 5 and b <= 5), "9 Q3")
ok(all(pow(10, n, 3) == 1 for n in range(60)) and all(F(1, 3) * 10 ** n != int(F(1, 3) * 10 ** n) for n in range(30)), "9 Q5")

# ---------------- nouveau-10 (DS)
ok((FIG.FOOT, FIG.NAT, FIG.DEUX, FIG.TOTAL) == (12, 9, 4, 30), "DS : données de la figure")
ok(12 + 9 - 4 == 17 and 30 - 17 == 13 and 12 - 4 == 8 and 9 - 4 == 5, "DS Q1-Q2, Q4-Q5")
eleves = range(30)
ok(sum(1 for a, b in itertools.product(eleves, eleves) if a != b) == 870 == 30 * 29, "DS Q3")
ok(all(x * x <= 4 for x in GRILLE if 0 <= x <= 2) and (-1) ** 2 <= 4, "DS Q6")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS, un À retenir chacun")
for k in range(1, 5):
    ok(f"[IMAGE_{k}]" in COURS, f"cours : figure {k}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
