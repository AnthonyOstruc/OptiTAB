# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : linéarité de l'espérance, König-Huygens, simulation au
tableur ; questions flash, questions 4 de 1332 et 1333, solutions de 1334 et 1336 renumérotées, erreurs fréquentes).
Les calculs plus anciens restent vérifiés par verif_variables_aleatoires.py."""
import itertools
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_162.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def E(loi):
    return sum(p * x for x, p in loi)


def V(loi):
    return sum(p * x * x for x, p in loi) - E(loi) ** 2


# ---------------- cours
ok(E([(5, F(1, 6)), (-1, F(5, 6))]) == 0, "cours : tableur, espérance nulle")
ok("::: methode Simuler avec un tableur" in COURS and "Fiche de synthèse dans l’onglet Fiches !" in COURS, "cours : tableur et renvoi à la fiche")

# ---------------- questions flash
ok(1 - F(2, 10) - F(5, 10) == F(3, 10), "flash Q1")
ok(E([(-2, F(1, 2)), (4, F(1, 2))]) == 1, "flash Q2")
X = [(1, F(1, 4)), (5, F(1, 4)), (3, F(1, 2))]
ok(E([(2 * x + 1, p) for x, p in X]) == 2 * E(X) + 1 and 2 * 3 + 1 == 7, "flash Q3 : linéarité")
ok(V([(3 * x - 5, p) for x, p in X]) == 9 * V(X) and 9 * 4 == 36, "flash Q4 : V(3X − 5) = 9 V(X)")
ok(13 - 2 ** 2 == 9, "flash Q5")
L8 = [(-1, F(2, 10)), (0, F(3, 10)), (2, F(4, 10)), (5, F(1, 10))]
ok(sum(p for _, p in L8) == 1 and E(L8) == F(11, 10), "flash Q8 : E(X) = 1,1")

# ---------------- questions 4 ajoutées
q = F(6, 10) / 3
ok(q == F(2, 10) and 2 * q + F(4, 10) + q == 1, "1332 Q4 : loi de T")
X1 = [(-2, F(1, 2)), (3, F(1, 3)), (10, F(1, 6))]
ok(E(X1) == F(5, 3) and E([(2 * x - 3, p) for x, p in X1]) == F(1, 3), "1333 Q4 : E(2X − 3) = 1/3")

# ---------------- erreurs fréquentes (valeurs citées)
P0 = F(4, 6) * F(3, 5)
P1 = F(2, 6) * F(4, 5) + F(4, 6) * F(2, 5)
P2 = F(2, 6) * F(1, 5)
ok(P0 == F(2, 5) and P1 == F(8, 15) and P2 == F(1, 15) and 1 - P0 == F(3, 5) and P1 + 2 * P2 == F(2, 3), "1336 partie A")
Y = [(-1, F(1, 3)), (2, F(1, 2)), (5, F(1, 6))]
ok(E(Y) == F(3, 2) and sum(p * x * x for x, p in Y) == F(13, 2) and V(Y) == F(17, 4), "1336 partie B")
des = list(itertools.product(range(1, 7), repeat=2))
ok(sum(a + b in (7, 11) for a, b in des) == 8 and F(8, 36) == F(2, 9), "1336 C1 : 7 ou 11")
G = [(-5, F(1, 9)), (1, F(2, 3)), (10, F(2, 9))]
ok(sum(p for _, p in G) == 1 and E(G) == F(7, 3), "1336 C2")
ok(F(sum(a * b for a, b in des), 36) == F(49, 4), "1333 Q3 : 12,25")
ok(sum(abs(a - b) == 1 for a, b in des) == 10, "1332 Q3 : Z = 1 pour 10 couples")
a = 8
ok(E([(-4, F(1, 2)), (2, F(1, 3)), (a, F(1, 6))]) == 0 and E([(-4, F(1, 2)), (2, F(1, 3)), (14, F(1, 6))]) == 1, "1334 A3-A4")
Nn = [(-5, F(1, 2)), (1, F(1, 3)), (13, F(1, 6))]
ok(E(Nn) == 0 and V(Nn) == 41, "1334 A5 : σ = √41")
NA = [(-2, F(9, 10)), (8, F(1, 10))]
NC = [(-5, F(85, 100)), (25, F(15, 100))]
ok(E(NA) == -1 and V(NA) == 9 and E(NC) == F(-1, 2) and round(math.sqrt(V(NC)), 2) == 10.71, "1334 partie B")
X33 = [(-5, F(3, 4)), (5, F(1, 5)), (45, F(1, 20))]
ok(sum(p for _, p in X33) == 1 and E(X33) == F(-1, 2), "4933")
X35 = [(4, F(2, 10)), (1, F(3, 10)), (-1, F(5, 10))]
ok(E(X35) == F(6, 10) and sum(p * x * x for x, p in X35) == 4 and round(math.sqrt(V(X35)), 2) == 1.91, "4935 Q1")
D = [(k, F(1, 6)) for k in range(1, 7)]
ok(E(D) == F(7, 2) and V(D) == F(35, 12) and round(2 * math.sqrt(35 / 12) / 10, 3) == 0.342 and 194 / 200 == 0.97, "4936")
A_, B_ = [(-1, F(1, 2)), (2, F(1, 2))], [(-1, F(5, 6)), (8, F(1, 6))]
ok(E(A_) == E(B_) == F(1, 2) and V(A_) == F(9, 4) and round(math.sqrt(V(B_)), 2) == 3.35, "4937")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1 and EXOS.count("::: retenir") >= 10, "10 exercices, un DS")
ok("Variables Aléatoires - " not in EXOS and "=== Type examen" not in EXOS, "titres explicites")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1331", "1335", "1337", "1338", "1339", "1340", "1341"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
