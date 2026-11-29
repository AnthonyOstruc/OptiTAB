# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : représentants, combinaison de deux vecteurs non colinéaires,
milieu, proportionnalité ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_vecteurs.py."""
import re
from fractions import Fraction as F
from math import isclose, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_224.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def vec(p, q):
    return (q[0] - p[0], q[1] - p[1])


def det(u, v):
    return u[0] * v[1] - v[0] * u[1]


def norme2(u):
    return u[0] ** 2 + u[1] ** 2


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours
ok((1 + 3, 2 - 1) == (4, 1), "cours : représentant d’origine A")
ok((2 * 1 + 3, 2 * 2 - 1) == (5, 3) and det((1, 2), (3, -1)) != 0, "cours : w = 2u + v, u et v non colinéaires")
ok([(a, b) for a in range(-5, 6) for b in range(-5, 6) if a + 3 * b == 5 and 2 * a - b == 3] == [(2, 1)], "cours : unicité (a ; b)")
ok((-3 * 2, -3 * -3) == (-6, 9) and det((2, -3), (-6, 9)) == 0, "cours : proportionnalité")
ok(sqrt(9 + 16) == 5 and 3 + 4 == 7, "cours : norme d’une somme")
ok(det((5, 0), (0, 0)) == 0, "cours : vecteur nul colinéaire")

# ---------------- nouveau-1 (QCM)
b1 = bloc("7203")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("bcababb"), "QCM : réponses b c a b a b b")
ok(vec((1, -2), (4, 2)) == (3, 4) and sqrt(norme2((3, 4))) == 5, "QCM Q1-Q2")
ok(det((2, -3), (-4, 6)) == 0 and (-4, 6) == (-2 * 2, -2 * -3), "QCM Q4")
ok(((-2 + 4) / 2, (5 + 1) / 2) == (1, 3) and det((1, 2), (3, 5)) == -1, "QCM Q5-Q6")

# ---------------- nouveau-2 (DS)
A, B, C = (-1, 2), (3, 4), (5, 0)
AB, BC, AC = vec(A, B), vec(B, C), vec(A, C)
ok((AB, BC, AC) == ((4, 2), (2, -4), (6, -2)), "DS Q1 : coordonnées")
ok((norme2(AB), norme2(BC), norme2(AC)) == (20, 20, 40) and norme2(AB) + norme2(BC) == norme2(AC), "DS Q1-Q2")
Dp = (A[0] + BC[0], A[1] + BC[1])
ok(Dp == (1, -2) and vec(Dp, C) == AB, "DS Q3 : D(1 ; -2)")
ok(AB[0] * BC[0] + AB[1] * BC[1] == 0 and norme2(AB) == norme2(BC), "DS Q3 : carré (angle droit et côtés égaux)")
ok((F(A[0] + C[0], 2), F(A[1] + C[1], 2)) == (2, 1) == (F(B[0] + Dp[0], 2), F(B[1] + Dp[1], 2)), "DS Q4")
ok(det(AB, vec(A, (9, 6))) == -4, "DS Q5 : E non aligné")
ok([y for y in range(-20, 21) if det(AB, vec(A, (9, y))) == 0] == [7], "DS Q5 : y = 7")
ok((AB[0] + vec(A, Dp)[0], AB[1] + vec(A, Dp)[1]) == AC, "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok((3 - 2, -1 + 4) == (1, 3) and (6, -2) == (2 * 3, 2 * -1) and isclose(sqrt(40), 2 * sqrt(10)), "1966")
ok(vec((-4, 1), (-1, 3)) == (3, 2) and isclose(sqrt(13), sqrt(9 + 4)), "3734")
ok(vec((6, 3), (4, -1)) == (-2, -4) and ((2 + 4) / 2, (1 - 1) / 2) == (3, 0), "1964")
ok(norme2(vec((1, -3), (7, 1))) == 52 and isclose(sqrt(52), 2 * sqrt(13)) and ((1 + 7) / 2, (-3 + 1) / 2) == (4, -1), "1965")
ok(det((2, 3), (4, 6)) == 0, "3735")
ok(vec((-1, 1), (2, 3)) == (3, 2) and det((3, 2), vec((-1, 1), (4, 0))) == -13 and det((3, 2), vec((4, 0), (1, -2))) == 0, "1962")
ok(vec((-1, 1), (-7, -3)) == (-6, -4) and det((3, 2), (-6, -4)) == 0, "1962 : P(-7 ; -3)")
ok(F(4, 3) == 2 * F(2, 3) and F(2, 3) == 2 * F(1, 3), "1958")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 6 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("Combinaison de deux vecteurs non colinéaires" in COURS and "représentants" in COURS and "Proportionnalité des coordonnées" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
