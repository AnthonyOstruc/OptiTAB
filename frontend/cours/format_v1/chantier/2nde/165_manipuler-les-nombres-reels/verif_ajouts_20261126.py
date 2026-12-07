# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : nature d’un nombre, intervalles et inéquations, réunion,
valeur absolue, troncature et arrondi ; QCM, inéquations, DS ; erreurs fréquentes).
Les calculs plus anciens restent vérifiés par verif_reels.py."""
import re
import sys
from fractions import Fraction as F
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_160.txt").read_text(encoding="utf-8")
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT10 = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def d(x):
    return F(str(x))


GRILLE = [F(k, 100) for k in range(-1000, 1001)]


def decimal(q):
    q = F(q)
    den = q.denominator
    for p in (2, 5):
        while den % p == 0:
            den //= p
    return den == 1


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


def arrondi(x, n):
    return float(F(round(F(str(x)) * 10 ** n), 10 ** n))


# ---------------- cours
ok(F(7, 8) == d(0.875) and decimal(F(7, 8)) and not decimal(F(2, 7)) and F(3, 12) == d(0.25), "cours : nature")
ok(not decimal(F(5, 6)) and F(5, 6) > d(0.8333) and F(3, 2) ** 2 == F(9, 4), "cours : 5/6, racine de 9/4")
ok(F(18, 99) == F(2, 11) and 100 * F(2, 11) - F(2, 11) == 18, "cours : 0,1818… = 2/11")
ok(abs(sqrt(2) - 1.414213562) < 1e-9 and 1.41 < sqrt(2) < 1.42, "cours : valeur approchée de racine de 2")
ok(d(3.2) ** 2 == d(10.24) and F(5, 7) == F(15, 21) and F(2, 3) == F(14, 21), "cours : comparer")
ok([x for x in GRILLE if 3 * x + 2 <= 11] == [x for x in GRILLE if x <= 3], "cours : 3x + 2 <= 11")
ok([x for x in GRILLE if -2 * x + 5 < 1] == [x for x in GRILLE if x > 2], "cours : -2x + 5 < 1")
ok([x for x in GRILLE if abs(x + 1) == 4] == [-5, 3], "cours : |x + 1| = 4")
ok([x for x in GRILLE if abs(x - 2) > 3] == [x for x in GRILLE if x < -1 or x > 5], "cours : |x - 2| > 3")
ok(F(-2 + 6, 2) == 2 and F(6 - (-2), 2) == 4 and [x for x in GRILLE if -2 <= x <= 6] == [x for x in GRILLE if abs(x - 2) <= 4], "cours : centre et rayon")
ok(round(2 / 3, 2) == 0.67 and int(2 / 3 * 100) / 100 == 0.66 and int(pi * 100) == 314, "cours : troncature, arrondi")
ok(arrondi(0.004503, 3) == 0.005 and round(0.004503, 4) == 0.0045, "cours : 0,004 503")
ok(F(157 * 6, 11) == F(942, 11) and round(942 / 11, 3) == 85.636 and round(942 / 11, 1) == 85.6, "cours : vitesse moyenne")
ok(arrondi(2.347, 1) == 2.3, "cours : 2,347 au dixième")
ok(F(1, -1) * -1 == 1 and abs(-(-2)) == 2, "cours : vrai ou faux")
# figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
for nom in ("n165_periodique", "n165_aire_encadrement", "n165_qcm_centre", "n165_inequations", "n165_entiers",
            "n165_ds_inter", "n165_ds_abs"):
    ok(nom in FIG.FIGURES and (ICI / "figures" / "images" / f"{nom}.png").exists(), f"figure {nom}")

# ---------------- nouveau-1 (QCM)
b1 = bloc("7197")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("badcbac"), "QCM : réponses b a d c b a c")
ok(decimal(F(7, 8)) and sqrt(16) == 4 and abs(-5) - abs(3) == 2 and abs(5 - (-2)) == 7, "QCM Q1-Q5")
ok([x for x in GRILLE if abs(x - 4) <= 1] == [x for x in GRILLE if 3 <= x <= 5], "QCM Q6")
ok(round(0.05246, 3) == 0.052, "QCM Q7")

# ---------------- nouveau-2 (inéquations)
S1 = [x for x in GRILLE if 2 * x - 3 <= 5]
S2 = [x for x in GRILLE if -3 * x + 1 < 7]
ok(S1 == [x for x in GRILLE if x <= 4] and S2 == [x for x in GRILLE if x > -2], "N2 Q1-Q2")
ok([x for x in GRILLE if x in S1 and x in S2] == [x for x in GRILLE if -2 < x <= 4], "N2 Q3")
ok(sorted(set(S1) | set(S2)) == GRILLE, "N2 Q4 : réunion = R")
ok([x for x in GRILLE if 5 - 2 * x >= 3 * x + 15] == [x for x in GRILLE if x <= -2], "N2 Q5")
ok([n for n in range(-20, 21) if -3 < 2 * n - 1 <= 6] == [0, 1, 2, 3], "N2 Q6")
ok(-3 * 0 + 1 < 7, "N2 EF")

# ---------------- nouveau-3 (DS)
ok(decimal(d(3.25)) and not decimal(F(22, 7)) and sqrt(49) == 7 and decimal(F(1, 8)) and F(1, 8) == d(0.125), "DS Q1")
ok(F(45, 99) == F(5, 11) and 100 * F(5, 11) - F(5, 11) == 45, "DS Q2")
I = [x for x in GRILLE if -3 <= x < 5]
J = [x for x in GRILLE if 1 < x <= 7]
ok([x for x in I if x in J] == [x for x in GRILLE if 1 < x < 5] and sorted(set(I) | set(J)) == [x for x in GRILLE if -3 <= x <= 7], "DS Q3")
ok([x for x in GRILLE if abs(x + 1) <= d(2.5)] == [x for x in GRILLE if d(-3.5) <= x <= d(1.5)], "DS Q4 a")
ok([x for x in GRILLE if abs(x - 2) > 1] == [x for x in GRILLE if x < 1 or x > 3], "DS Q4 b")
ok(d(2.2) ** 2 == d(4.84) and d(2.3) ** 2 == d(5.29) and 2.2 < sqrt(5) < 2.3 and round(sqrt(5), 2) == 2.24, "DS Q5")
ok(all((2 * 10 ** n) % 3 != 0 for n in range(1, 30)) and not decimal(F(2, 3)), "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok(10 ** -2 == 0.01 and d(1.41) ** 2 == d(1.9881) and d(1.42) ** 2 == d(2.0164) and 1 ** 2 < 3, "1934")
ok(F(243, 99) == F(27, 11) and 1 + F(1, 12) == F(13, 12), "1927")
ok(F(123, 10) == d(12.3) and F(4, 100) == F(1, 25) and F(7, 4) == d(1.75) and F(5, 2) == d(2.5), "1932")
ok(F(8 - 2, 2) == 3 and F(2 + 8, 2) == 5 and abs(-4 - 1) == 5, "1931")
ok(abs(3 - 8) == 5 and abs(d(2.5)) == d(2.5), "1930")
ok(round(3.14159, 3) == 3.142 and int(pi * 100) == 314, "1933")
ok(d(30.31) > d(30.3) and d(30.3) - d(29.7) == d(0.6), "1935")
ok(abs(d(1.75) - d(-1.5)) == d(3.25), "5562")
ok(d(23.35) * d(15.65) >= d(365.4) and d(23.45) * d(15.75) <= d(369.4) and round(sqrt(23.4 ** 2 + 15.7 ** 2), 1) == 28.2, "5563")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("=== DS - ") == 1 and "Type examen" not in EXOS, "étiquettes")
ok("Réunion" in COURS and "Troncature" in COURS and "Méthodes et erreurs fréquentes" in COURS, "cours : compléments")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
