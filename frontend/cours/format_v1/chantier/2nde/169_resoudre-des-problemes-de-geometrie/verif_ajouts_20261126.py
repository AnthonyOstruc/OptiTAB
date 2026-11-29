# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (chapitre gardé en approfondissement, programme 2026 ; erreurs fréquentes, méthodes,
vrai/faux). Les calculs plus anciens restent vérifiés par verif_geometrie.py."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_223.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def d2(p, q):
    return (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2


# ---------------- cours
ok(1 - F(8, 10) ** 2 == F(36, 100) and F(6, 10) ** 2 == F(36, 100), "cours : sin 0,8 donne cos 0,6")
ok(F(2, 3) ** 2 == F(4, 9) and F(1, 2) ** 3 == F(1, 8), "cours : k², k³")
ok(32 == 4 ** 2 + 4 ** 2 and math.isclose(math.sqrt(32), 4 * math.sqrt(2)), "cours : racine de 32")
# ---------------- 2057
A, B, C = (-1, 1), (3, 5), (3, 1)
ok((d2(A, C), d2(B, C), d2(A, B)) == (16, 16, 32), "2057 Q1-Q2")
M = (F(A[0] + B[0], 2), F(A[1] + B[1], 2))
ok(M == (1, 3) and (2 * M[0] - C[0], 2 * M[1] - C[1]) == (-1, 5), "2057 Q3-Q4")
# ---------------- 2058
P, Q, Mm, H = (-2, 4), (4, 1), (4, 6), (2, 2)
ok(4 * (-3) - 6 * (-2) == 0 and (H[0] - P[0], H[1] - P[1]) == (4, -2) and (Q[0] - P[0], Q[1] - P[1]) == (6, -3), "2058 Q1")
ok((d2(Mm, H), d2(P, H), d2(Mm, P)) == (20, 20, 40) and (2 - 6) ** 2 == 16, "2058 Q2")
ok(d2(Mm, Q) == 25 and math.sqrt(20) < 5 and math.isclose(math.sqrt(d2(P, Q)) * math.sqrt(20) / 2, 15), "2058 Q4-Q6")
# ---------------- 2060
A, B, C, Dd = (-2, 1), (4, 3), (4, 1), (-2, 3)
Mc = (F(A[0] + B[0], 2), F(A[1] + B[1], 2))
ok(Mc == (1, 2) and d2(A, B) == 40 and F(d2(A, B), 4) == 10, "2060 Q1-Q2")
ok(d2(C, A) + d2(C, B) == d2(A, B) and d2(Dd, A) + d2(Dd, B) == d2(A, B), "2060 Q4")
ok(math.sqrt(d2(A, C)) * math.sqrt(d2(C, B)) == 12, "2060 Q5")
# ---------------- 2055
A, B = (-3, 1), (1, 5)
Mm = (F(A[0] + B[0], 2), F(A[1] + B[1], 2))
ok(Mm == (-1, 3) and (2 * Mm[0], 2 * Mm[1]) == (-2, 6) and (2 * B[0] - A[0], 2 * B[1] - A[1]) == (5, 9), "2055")
ok(d2(A, B) == 32 and d2(A, (5, 9)) == 4 * 32, "2055 Q5 : AA' = 2AB")
# ---------------- 2063
ok(math.isclose(8 * math.sin(math.radians(30)), 4) and math.isclose(8 * math.cos(math.radians(30)), 4 * math.sqrt(3)), "2063 Q2-Q3")
ok(round(4 * math.sqrt(3), 2) == 6.93 and round(math.degrees(math.acos(2 / 8))) == 76, "2063 Q3-Q4")
# ---------------- 2067
k = F(8, 12)
ok(k == F(2, 3) and k * 18 == 12 and k * 15 == 10 and 18 - 12 == 6 and 12 - 8 == 4 and k ** 2 == F(4, 9), "2067")
# ---------------- 2066 (gardé : exercice de démonstration du niveau Seconde)
ok(5 ** 2 - 4 ** 2 == 9 and F(8 * 3, 2) == 12 and round(2 * math.degrees(math.asin(4 / 5))) == 106, "2066")
# ---------------- 2070
ok(F(1, 3) * 9 * 4 == 12 and 9 * 4 == 36 and 5 ** 2 + 12 ** 2 == 13 ** 2 and 20 - 25 < 0, "2070")
# ---------------- 3751
ok(all(x * x + (10 - x) ** 2 == 100 - 2 * x * (10 - x) == 2 * (x - 5) ** 2 + 50 for x in range(0, 11)), "3751 Q2-Q4")
ok(sorted(x for x in range(0, 11) if 2 * (x - 5) ** 2 + 50 == 58) == [3, 7] and min(2 * (F(x, 10) - 5) ** 2 + 50 for x in range(101)) == 50, "3751 Q5-Q6")
# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 10 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("Programme de Seconde 2026 : un chapitre d’approfondissement" in COURS and "## VII. Méthodes et erreurs fréquentes" in COURS, "cours : approfondissement signalé")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
