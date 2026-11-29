# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : coordonnées par produits scalaires, ‖u − v‖², questions
flash, question 6 de 1395, automatismes, erreurs fréquentes, nouveaux schémas). Les calculs plus anciens restent
vérifiés par verif_produit_scalaire.py."""
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_158.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_82.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
r = math.sqrt


def ok(c, m):
    N_[0] += 1
    assert c, m


def ps(u, v):
    return u[0] * v[0] + u[1] * v[1]


def nm(u):
    return r(ps(u, u))


def pr(a, b, eps=1e-9):
    return abs(a - b) < eps


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


# ---------------- cours
i, j = (1, 0), (0, 1)
u = (-2, 5)
ok(ps(u, i) == -2 and ps(u, j) == 5 and pr(nm(u), r(29)) and ps(u, (1, -1)) == -7, "cours : coordonnées par produits scalaires")
for (a, b) in (((3, 1), (-1, 2)), ((0.5, -4), (2, 2))):
    w = (a[0] - b[0], a[1] - b[1])
    ok(pr(ps(w, w), ps(a, a) - 2 * ps(a, b) + ps(b, b)), "cours : ‖u − v‖²")
ok("::: propriete Coordonnées et produit scalaire" in COURS and "## VI. Automatismes et erreurs fréquentes" in COURS and len(COURS) >= 14000, "cours : programme 2026")
ok("x = \\vec{u} \\cdot \\vec{i}" in FICHE, "fiche : coordonnées par produits scalaires")

# ---------------- questions flash
ok(ps((3, -1), (2, 4)) == 2 and nm((-3, 4)) == 5, "flash Q1-Q2")
ok(ps((2, 1), (3, -6)) == 0, "flash Q3 : m = 1")
ok(pr(4 * 5 * math.cos(math.pi / 3), 10) and 9 - 2 * 1 + 4 == 11, "flash Q4-Q5")
ok(pr(3 ** 2 + 5 ** 2 - 2 * 3 * 5 * math.cos(math.pi / 3), 19), "flash Q7 : BC² = 19")
A, B, C = (0, 0), (4, 0), (4, 4)
ok(ps(vec(A, B), vec(A, C)) == 16 and ps(vec(B, C), vec(A, B)) == 0, "flash Q8 : carré, projeté de C en B")

# ---------------- question 6 de 1395 et schémas
ok(nm((3, -4)) == 5 and 2 * 3 + (-4) == 2, "1395 Q6")
V = (1.5, 1.5 * r(3))
ok(pr(nm(V), 3) and pr(ps((5, 0), V), 7.5) and pr(3 * math.cos(math.pi / 3), 1.5), "schéma 1395 : OH = 1,5 et u · v = 7,5")
uu, vv = (4, 0), (1.2, 3)
s, d = (uu[0] + vv[0], uu[1] + vv[1]), (uu[0] - vv[0], uu[1] - vv[1])
ok(pr(ps(s, s) + ps(d, d), 2 * (ps(uu, uu) + ps(vv, vv))), "schéma 1396 : identité du parallélogramme")

# ---------------- erreurs fréquentes (valeurs citées)
U, Vv, W = (3, 4), (2, -1), (-2, 5)
ok(ps(U, Vv) == 2 and nm(U) == 5 and ps((6, 8), Vv) == 4 and ps((5, 3), W) == 5 == ps(U, W) + ps(Vv, W), "1393")
ok(ps((3, 4), (-4, 3)) == 0 and ps((2, 3), (6, -4)) == 0 and ps((5, 2), (2, -5)) == 0 and ps((1, 2), (4, -1)) == 2 and ps((1.5, 3), (2, -1)) == 0, "1394")
Ar, Br, Cr, Dr, Ir = (0, 0), (6, 0), (6, 4), (0, 4), (3, 4)
ok(ps(vec(Ar, Br), vec(Ar, Cr)) == 36 and ps(vec(Ar, Br), vec(Ar, Dr)) == 0 and ps(vec(Ar, Dr), vec(Ar, Cr)) == 16 and ps(vec(Ar, Cr), vec(Ar, Cr)) == 52 and ps(vec(Ar, Br), vec(Ar, Ir)) == 18, "1401 partie A")
Ac, Bc, Cc, Dc = (0, 0), (4, 0), (4, 4), (0, 4)
Ic, Jc = (2, 0), (4, 2)
ok(ps(vec(Dc, Ac), vec(Ac, Bc)) == 0 and ps(vec(Dc, Ac), vec(Bc, Jc)) == -8 and ps(vec(Ac, Ic), vec(Ac, Bc)) == 8 and ps(vec(Ac, Ic), vec(Bc, Jc)) == 0 and ps(vec(Dc, Ic), vec(Ac, Jc)) == 0, "1401 partie B")
ok(pr(5 * 3 * 0.5, 7.5) and 4 * 6 * -1 == -24 and pr(6 / 12, 0.5) and pr(r(25 + 4), r(29)), "1395 Q1-Q4")
ok(25 + 49 - 35 == 39 and 6 ** 2 + 8 ** 2 == 10 ** 2 and round(math.degrees(math.acos((16 + 25 - 36) / 40)), 1) == 82.8, "1398 Q1-Q3")
ok(9 + 10 + 16 == 35 and 25 - 12 + 4 == 17 and (64 - 36 - 16) / 2 == 6, "1396 Q1, Q2, Q4")
A0, B0, C0 = (1, 2), (5, 4), (3, 6)
ok(ps(vec(A0, B0), vec(A0, C0)) == 16 and ps(vec(B0, A0), vec(B0, C0)) == 4 and ps(vec(C0, A0), vec(C0, B0)) == 4, "1400 Q1")
ok(16 + 12 + 9 == 37 and 12 + 16 == 28 and pr(r(28), 2 * r(7)), "1400 Q2, Q4")
ok(pr(9 + 25 - 2 * 3 * 5 * math.cos(2 * math.pi / 3), 49) and round(math.degrees(math.acos(33 / 42)), 1) == 38.2, "4940 Q1-Q2")
ok(pr(5 * 3 * math.cos(2 * math.pi / 3), -7.5) and pr(7.5 / 5, 1.5) and round(3 * math.sin(math.pi / 3), 1) == 2.6, "4940 Q4")
ok(6 * 3 == 18, "4938 Q6 : 6 × 3")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") >= 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok("Produit Scalaire - " not in EXOS and "=== Type examen" not in EXOS, "titres d’exercices explicites")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1397", "1399", "1402", "1403", "1404", "1405", "4939"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
