# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (chapitre gardé en approfondissement, programme 2026 ; erreurs fréquentes, méthodes,
taille d’échantillon, vrai/faux). Les calculs plus anciens restent vérifiés par verif_echantillonnage.py."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_216.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def ecart(n):
    return 1 / math.sqrt(n)


def nmin(e):
    n = 1
    while ecart(n) > e + 1e-12:
        n += 1
    return n


# ---------------- cours
ok(F(72, 200) == F(36, 100) and F(11, 20) == F(55, 100) and F(8, 20) == F(4, 10), "cours : fréquences")
ok([round(k / n, 3) for k, n in ((9, 10), (66, 100), (642, 1000), (6196, 10000))] == [0.9, 0.66, 0.642, 0.62], "cours : punaise")
ok(F(236, 400) == F(59, 100) and ecart(400) == 0.05 and abs(F(59, 100) - F(1, 2)) == F(9, 100), "cours : pièce, 0,09 > 0,05")
ok(F(256, 1600) == F(16, 100) and ecart(1600) == 0.025 and F(16, 100) + F(25, 1000) < F(20, 100), "cours : estimation, 0,20 peu plausible")
ok((nmin(0.05), nmin(0.01), nmin(0.03)) == (400, 10000, 1112) and math.isclose(1 / 0.03 ** 2, 1111.11, abs_tol=.01), "cours : tailles")
ok(math.isclose(ecart(1000), 0.0316, abs_tol=1e-4) and math.floor((0.52 - ecart(1000)) * 1000) / 1000 == 0.488 and math.ceil((0.52 + ecart(1000)) * 1000) / 1000 == 0.552, "cours : sondage serré")
ok((ecart(100), ecart(400), ecart(10000)) == (0.1, 0.05, 0.01) and F(47, 50) == F(94, 100), "cours : écart lent, nuage")
# ---------------- exercices (valeurs citées dans les erreurs fréquentes)
ok(F(3, 50) == F(6, 100) and F(375, 1000) * 80 == 30, "2004")
ok(F(6196, 10000) == F(6196, 10000) and round(6196 / 10000 - .01, 4) == .6096 and round(6196 / 10000 + .01, 4) == .6296, "3752")
ok(F(62, 100) * 50 == 31, "2009 Q3")
ok(500 * 100 == 50000 and ecart(100) == 0.1 and F(966, 1000) * 500 == 483, "2010")
ok(ecart(1600) == 0.025 and F(2, 25) - F(1, 5) < 0 and F(2, 25) + F(1, 5) == F(28, 100), "2007")
ok(ecart(400) == .05 and abs(.39 - .3) <= ecart(100) and ecart(2500) == .02 and .15 > .12 + .02, "2006 Q1-Q3")
ok(math.floor((.65 - 1 / 15) * 1000) / 1000 == .583 and math.ceil((.65 + 1 / 15) * 1000) / 1000 == .717, "2006 Q4")
ok(abs(F(52, 400) - F(1, 10)) == F(3, 100) <= F(5, 100) and abs(F(30, 100) - F(52, 100)) > F(1, 10), "2005 Q1, Q3")
ok(abs(F(1290, 2500) - F(1, 2)) == F(16, 1000) <= F(2, 100), "2005 Q4")
ok([nmin(e) for e in (.1, .05, .03, .02, .01)] == [100, 400, 1112, 2500, 10000] and nmin(.01) // nmin(.05) == 25, "2008")
ok((F(16, 25), F(236, 400)) == (F(64, 100), F(59, 100)) and abs(F(64, 100) - F(1, 2)) <= F(1, 5) and abs(F(59, 100) - F(1, 2)) > F(1, 20), "2011")
ok(F(2, 5) == F(4, 10) and F(50 - 3, 50) == F(94, 100) and abs(F(55, 100) - F(4, 10)) == F(15, 100) > F(1, 10), "3753")
# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10 and len(re.findall(r"^Id: ", EXOS, re.M)) == 10, "10 exercices, un À retenir chacun")
ok("Programme de Seconde 2026 : un chapitre d’approfondissement" in COURS and "## VI. Choisir la taille" in COURS and "## VII. Méthodes et erreurs fréquentes" in COURS, "cours : approfondissement signalé")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
