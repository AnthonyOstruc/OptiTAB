# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : projeté orthogonal renforcé, parabole retirée ; questions
flash, questions 4 de 1407 et 1410, partie D du DS 1422, partie IV du cours, erreurs fréquentes, nouveaux schémas).
Les calculs plus anciens restent vérifiés par verif_geometrie.py."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_159.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_84.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
r = math.sqrt


def ok(c, m):
    N_[0] += 1
    assert c, m


def ps(u, v):
    return u[0] * v[0] + u[1] * v[1]


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def projete(M, a, b, c):
    """Projeté orthogonal de M sur ax + by + c = 0 (fractions exactes)."""
    t = F(-(a * M[0] + b * M[1] + c), a * a + b * b)
    return (M[0] + a * t, M[1] + b * t)


def sur(P, a, b, c):
    return a * P[0] + b * P[1] + c == 0


# ---------------- cours
ok(sur((1, 3), 2, 1, -5) and ps(vec((-1, 2), (3, 4)), (1, -2)) == 0, "cours : médiatrice 2x + y − 5 = 0")
ok(sur((1, 3), 3, 1, -6) and ps(vec((-1, -1), (5, 1)), (1, -3)) == 0, "cours : hauteur 3x + y − 6 = 0")
for x, y in ((3 + 2 * r(2), 0), (3, 2 * r(2)), (1, 2), (5, -2)):
    ok(abs((1 - x) * (5 - x) + (2 - y) * (-2 - y)) < 1e-9 and abs((x - 3) ** 2 + y * y - 8) < 1e-9, f"cours : cercle de diamètre [AB] en ({x:.2f} ; {y:.2f})")
ok(ps(vec((1, 1), (4, 2)), vec((1, 1), (0, 4))) == 0 and ps(vec((4, 2), (0, 4)), vec((4, 2), (0, 4))) == 20, "cours : triangle rectangle en A, BC² = 20")
ok(all(x * x + (x + 1) ** 2 == 25 for x in (3, -4)), "cours : intersection droite / cercle")
ok(projete((5, 0), 1, 2, 0) == (4, -2) and ps(vec((5, 0), (4, -2)), vec((5, 0), (4, -2))) == 5, "cours : distance pas à pas, √5")
ok(all((x + 1) ** 2 + (y - 2) ** 2 == x * x + y * y + 2 * x - 4 * y + 5 for x, y in ((0, 0), (3, -1), (2, 5))), "cours : (x + 1)² + (y − 2)² = 0")
ok(all((x - 1) ** 2 + y * y + 5 == x * x + y * y - 2 * x + 6 for x, y in ((0, 0), (3, -1))), "cours : ensemble vide")
ok(ps((2, -4), (4, 2)) == 0, "cours : (DI) ⊥ (AJ) dans le carré")
ok(projete((0, 0), 0, 1, -2) == (0, 2), "cours : tangence de y = 2 au cercle de rayon 2")
ok(1 * 2 + 2 * (-1) == 0, "cours : vrai / faux, perpendiculaires")
ok("## IV. Parabole" not in COURS and "## IV. Méthodes et configurations" in COURS and "Pour aller plus loin : la parabole" in COURS and len(COURS) >= 14000, "cours : programme 2026")
ok("Parabole" not in FICHE and "## IV. Automatismes (sans calculatrice)" in FICHE, "fiche : parabole retirée")

# ---------------- questions flash
ok(ps((3, -2), (2, 3)) == 0, "flash Q1 : normal (3 ; −2), directeur (2 ; 3)")
ok(sur((1, -2), 2, 3, 4), "flash Q2 : 2x + 3y + 4 = 0")
ok((0 + 2) ** 2 + 0 ** 2 == 4 and 1 + 1 - 2 == 0, "flash Q4-Q5")
ok(ps((2, -1), (1, 2)) == 0, "flash Q7")
H8 = projete((1, 5), 1, -1, 0)
ok(H8 == (3, 3) and ps(vec((1, 5), H8), vec((1, 5), H8)) == 8, "flash Q8 : H(3 ; 3), MH = 2√2")

# ---------------- questions 4 ajoutées
ok(sur((1, 1), 2, -3, 1) and ps(vec((3, -2), (-1, 4)), (3, 2)) == 0 and (3 - 1) / 2 == 1 and (-2 + 4) / 2 == 1, "1407 Q4 : médiatrice 2x − 3y + 1 = 0")
ok((5 - 2) ** 2 + (-3 + 3) ** 2 == 9 < 16 and (2 - 2) ** 2 + (1 + 3) ** 2 == 16, "1410 Q4")

# ---------------- DS 1422, partie D
Om, A, E = (0, 1), (-1, 5), (3, 6)
ok(vec(Om, A) == (-1, 4) and sur(A, 1, -4, 21) and sur(E, 1, -4, 21), "DS D1 : T : x − 4y + 21 = 0 passe par A et E")
ok(ps(vec(Om, A), vec(A, E)) == 0 and ps(vec(Om, A), vec(Om, A)) == 17, "DS D1 : T ⊥ (ΩA), A sur le cercle")
ok(ps(vec(Om, E), vec(Om, E)) == 34 > 17, "DS D2 : E extérieur")

# ---------------- erreurs fréquentes (valeurs citées)
ok(sur((-2, 0), 2, 5, 4) and sur((3, -2), 2, 5, 4) and sur((1, 2), 4, 3, -10) and ps((4, 3), (3, -4)) == 0, "1407 Q2-Q3")
ok(projete((3, 1), 1, -2, 4) == (2, 3) and ps(vec((3, 1), (2, 3)), vec((3, 1), (2, 3))) == 5, "1409 Q2-Q4")
ok(F(13, 13) == 1 and projete((0, 0), 5, 12, -13) == (F(65, 169), F(156, 169)) and F(65, 169) ** 2 + F(156, 169) ** 2 == 1, "1409 Q5 : distance 1")
Ac, Bc, Cc = (-1, 5), (1, -3), (4, 0)
ok(ps(vec(Cc, Ac), vec(Cc, Bc)) == 0 and ps(vec(Cc, Ac), vec(Cc, Ac)) == 50 and ps(vec(Cc, Bc), vec(Cc, Bc)) == 18, "1422 A1-A2")
ok(projete(Cc, 4, 1, -1) == (F(8, 17), F(-15, 17)) and ps((F(-60, 17), F(-15, 17)), (F(-60, 17), F(-15, 17))) == F(3825, 289) and 225 * 17 == 3825, "1422 C2-C3")
ok(ps((2, -8), (4, 1)) == 0, "1422 C1")
ok((5 - 2) ** 2 + (3 + 1) ** 2 == 25 and sur((9, 0), 3, 4, -27) and (7 - 2) ** 2 + (4 + 1) ** 2 == 50, "1414")
ok(projete((4, 1), 2, 3, -6) == (F(42, 13), F(-2, 13)) and sur((3, 0), 2, 3, -6) and sur((0, 2), 2, 3, -6), "1413")
Hc = projete((1, 2), 1, 1, -6)
ok(Hc == (F(5, 2), F(7, 2)) and ps(vec((1, 2), Hc), vec((1, 2), Hc)) == F(9, 2) < 9, "1417 Q2-Q3")
ok(ps(vec((1, 3), (5, 1)), vec((1, 3), (5, 1))) == 20 == ps(vec((1, 3), (3, -1)), vec((1, 3), (3, -1))), "1420 Q1")
Oc = (F(8, 3), F(4, 3))
ok(all(ps(vec(Oc, P), vec(Oc, P)) == F(50, 9) for P in ((1, 3), (5, 1), (3, -1))), "1420 Q4")
ok(sur((1, 1), 5, -3, -2) and sur((4, 6), 5, -3, -2) and projete((5, 2), 5, -3, -2) == (F(5, 2), F(7, 2)), "1419 Q2-Q3")
ok(ps(vec((5, 2), (0, 5)), vec((5, 2), (0, 5))) == 34 == ps(vec((1, 1), (4, 6)), vec((1, 1), (4, 6))), "1419 Q5 : aire 34 / 2 = 17")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1 and EXOS.count("::: retenir") >= 10, "10 exercices, un DS")
ok("parabole" not in EXOS.lower() and "=== Type examen" not in EXOS, "exercices : plus de parabole")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == sorted(["1406", "1408", "1411", "1412", "1415", "1416", "1418", "1421", "1423", "4932"]) and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
