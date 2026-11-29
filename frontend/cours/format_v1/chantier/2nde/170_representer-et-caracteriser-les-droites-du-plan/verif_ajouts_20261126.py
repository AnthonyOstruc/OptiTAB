# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : intersection de deux droites sécantes, systèmes en
approfondissement ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_droites.py."""
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_226.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def vec(p, q):
    return (q[0] - p[0], q[1] - p[1])


def det(u, v):
    return u[0] * v[1] - v[0] * u[1]


def pente(p, q):
    return F(q[1] - p[1], q[0] - p[0])


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


def inter(m1, p1, m2, p2):
    x = F(p2 - p1) / (m1 - m2)
    return (x, m1 * x + p1)


# ---------------- cours
ok(inter(2, -1, -1, 5) == (2, 3) and 2 + 3 == 5, "cours : I(2 ; 3)")
ok(-2 * 3 + 4 == -2, "cours : x = 3 et y = -2x + 4")
ok((-(-2), 3) == (2, 3), "cours vrai/faux : vecteur directeur de 3x - 2y + 5 = 0")
ok(all(-2 * c1 == c2 for c1, c2 in zip((2, -1, 1), (-4, 2, -2))), "cours vrai/faux : équations proportionnelles")
ok(pente((1, 1), (3, 5)) == 2 and 1 - 2 * 1 == -1 and 2 * 4 - 1 == 7, "cours : exemple complet")

# ---------------- nouveau-1 (QCM)
b1 = bloc("7205")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("abbbcba"), "QCM : réponses a b b b c b a")
ok(pente((1, 2), (3, 8)) == 3, "QCM Q1")
ok(F(-1, 2) * 0 + 3 == 3 and F(-1, 2) * 2 + 3 == 2 and F(-1, 2) * 6 + 3 == 0, "QCM Q2 : y = -x/2 + 3 (figure)")
ok(det((2, 3), (2, 3)) == 0 and 3 * 2 - 2 * 3 == 0, "QCM Q3 : (2 ; 3) dirige 3x - 2y + 5 = 0")
ok([p for p in ((1, 3), (3, 1), (0, 5), (2, 1)) if 2 * p[0] - 5 == p[1]] == [(3, 1)], "QCM Q4 : un seul point")
ok(inter(1, 1, -1, 5) == (2, 3), "QCM Q7")

# ---------------- nouveau-2 (DS)
A, B, C = (-2, 0), (2, 2), (3, 5)
m = pente(A, B)
p = A[1] - m * A[0]
ok((m, p) == (F(1, 2), 1) and m * B[0] + p == B[1], "DS Q1 : y = x/2 + 1")
# d : det(CM, u) = 0 avec u(1 ; -2) ; on teste trois points
for x in range(-3, 6):
    y = -2 * x + 11
    ok(det(vec(C, (x, y)), (1, -2)) == 0 and 2 * x + y - 11 == 0, f"DS Q2 : point ({x} ; {y})")
ok(det((1, -2), (1, 0)) != 0 and m != -2, "DS Q3 : sécantes")
E = inter(m, p, -2, 11)
ok(E == (4, 3) and -2 * 4 + 11 == 3, "DS Q4 : E(4 ; 3)")
ok(m * 8 + p == 5 and [k for k in range(-20, 21) if -2 * k + 11 == -3] == [7], "DS Q5")
p2 = C[1] - m * C[0]
ok(p2 == F(7, 2) and m * (-1) + p2 == 3, "DS Q6 : d' : y = x/2 + 3,5 passe par (-1 ; 3)")

# ---------------- erreurs fréquentes (valeurs citées)
ok(det((2, 1), (4, 5)) == 6, "2054 Q2")
a, bb, c = 0 - 6, 5 - (-1), (-1) * 6 - 5 * 0
ok((a, bb, c) == (-6, 6, -6), "2054 Q3")
a, bb, c = -1 - 5, 2 - 2, 2 * 5 - 2 * (-1)
ok((a, bb, c) == (-6, 0, 12) and F(-c, a) == 2, "2054 Q5")
ok(vec((-2, 3), (4, -1)) == (6, -4) and F(-2, 3) != F(-2, 5), "2045")
ok(det(vec((-1, 2), (2, 8)), vec((-1, 2), (5, 14))) == 0 and vec((-1, 2), (2, 8)) == (3, 6), "2051 Q1")
ok(all(det((3, 3), (t - 1, 5)) == 18 - 3 * t for t in range(-5, 10)) and 18 - 3 * 6 == 0, "2051 Q3")
ok(2 - 2 * (-1) == 4 and 2 * 7 + 4 == 18, "2051 Q4-Q5")
ok(pente((1, 2), (5, 4)) == F(1, 2) and 2 - F(1, 2) == F(3, 2), "2049 Q1")
ok(1 - (-3) * (-3) == -8, "2049 Q2")
ok(all(det((x - 2, y + 1), (4, -2)) == -2 * x - 4 * y for x in range(-3, 4) for y in range(-3, 4)), "2049 Q3")
ok(-2 + 4 - 2 == 0 and 3 - 1 - 2 == 0, "2049 Q5")
ok(3 * 2 + (-1) - 5 == 0 and inter(-1, 4, 2, -2) == (2, 2), "2052 Q4-Q5")
ok(pente((2, 15), (6, 21)) == F(3, 2) and 15 - F(3, 2) * 2 == 12 and inter(F(3, 2), 12, 3, 0) == (8, 24), "3740")
ok(5 * 4 - 2 * 3 == 14 and 5 * 9 + 3 * 6 == 63 and 2 * 9 + 4 * 6 == 42 and 2 * 9 + 3 * 6 == 36, "3739")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10, "un « À retenir » par exercice")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
ok("=== Algorithmique" not in EXOS and "Approfondissement : tarifs" in EXOS, "types harmonisés, approfondissement signalé")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(len(retires) == 4 and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("## V. Intersection de deux droites sécantes" in COURS and "## VI. Pour aller plus loin : systèmes" in COURS
   and "## VII. Méthodes et erreurs fréquentes" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
