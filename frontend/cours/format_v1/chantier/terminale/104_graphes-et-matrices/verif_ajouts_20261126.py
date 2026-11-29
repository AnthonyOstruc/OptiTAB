# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (erreurs fréquentes, lectures de schémas, figures f104_*) de la notion 104.
Les calculs des énoncés et des corrigés restent vérifiés par verif_graphes_matrices.py."""
import re
from pathlib import Path

from sympy import Matrix, Rational as R, eye

ICI = Path(__file__).resolve().parent
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
COURS = (ICI / "cours_112.txt").read_text(encoding="utf-8")
N = [0]


def ok(c, m):
    N[0] += 1
    assert c, m


A = Matrix([[3, 2], [1, 4]])
C = Matrix([[2, 1], [4, 2]])
ok(A.det() == 10 and C.det() == 0 and 3 * 4 - 2 * 1 == 10, "1135 déterminants")
ok(A * Matrix([[4, -2], [-1, 3]]) == 10 * eye(2), "1135 Q5 : 10 I2")
ok(Matrix([[2, 3], [1, 4]]) * Matrix([[1, 2, 3], [4, 5, 6]]) == Matrix([[14, 19, 24], [17, 22, 27]]), "1134 Q5 taille 2 × 3")
T = Matrix([[3, 1], [0, 2]])
ok([(T ** k)[0, 1] for k in range(1, 5)] == [1, 5, 19, 65] == [3 ** k - 2 ** k for k in range(1, 5)], "1141 figure")
ok(all(T ** k == Matrix([[3 ** k, 3 ** k - 2 ** k], [0, 2 ** k]]) for k in range(0, 12)), "1141 formule")
J = Matrix([[2, 1], [0, 2]])
ok([(J ** k)[0, 1] for k in range(1, 5)] == [1, 4, 12, 32] == [k * 2 ** (k - 1) for k in range(1, 5)], "1137 figure")
ok((J ** 2)[0, 1] == 4, "1137 Q1 erreur fréquente")
ok(all(2 * (J ** k * Matrix([1, 1]))[0] == (k + 2) * 2 ** k for k in range(0, 12)), "1137 Q5")
ok(Matrix([[0, -1], [1, 0]]) * Matrix([2, 3]) == Matrix([-3, 2]), "1139 Q4")
ok(3 * Matrix([[1, 0], [0, -1]]) * Matrix([1, -2]) == Matrix([3, 6]), "1139 Q5")
ok(2 + 3 + 3 + 3 + 1 == 12 == 2 * 6, "5548 Q1 degrés")
A5 = Matrix([[R(6, 10), R(2, 10)], [R(2, 10), R(6, 10)]])
L = (eye(2) - A5).inv() * Matrix([8, 2])
ok(L == Matrix([30, 20]), "5549 L")
ok("Markov" not in COURS.split("## I. Matrices")[1] or "chapitre suivant" in COURS, "104 : plus de partie Markov")
ok("## VIII. Chaînes de Markov" not in COURS and "Type examen" not in EXOS, "104 : découpage")
print(f"TOUT EST JUSTE ({N[0]} contrôles)")
