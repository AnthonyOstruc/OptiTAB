# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : répétition de n ≤ 4 épreuves de Bernoulli, questions
flash, solutions de 1305 et 1312 remises en forme, erreurs fréquentes, nouveaux schémas). Les calculs plus anciens
restent vérifiés par verif_probas_conditionnelles.py."""
import itertools
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_171.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_83.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bern(n, p, k):
    """Probabilité d'exactement k succès en n épreuves de Bernoulli indépendantes (somme sur les chemins de l'arbre)."""
    return sum(p ** sum(ch) * (1 - p) ** (n - sum(ch)) for ch in itertools.product((0, 1), repeat=n) if sum(ch) == k)


p = F(7, 10)
# ---------------- cours et exercice de répétition (nouveau-2)
ok(p ** 3 == F(343, 1000) and (1 - p) ** 3 == F(27, 1000), "trois réussites, aucune")
ok(bern(3, p, 1) == F(189, 1000) and bern(3, p, 2) == F(441, 1000) and p ** 2 * (1 - p) == F(147, 1000), "exactement une, exactement deux")
ok(sum(bern(3, p, k) for k in range(4)) == 1 and 1 - (1 - p) ** 3 == F(973, 1000) == bern(3, p, 1) + bern(3, p, 2) + bern(3, p, 3), "au moins une, deux façons")
ok(1 - (1 - p) ** 4 == F(9919, 10000) and (1 - p) ** 4 == F(81, 10000), "quatre lancers")
ok(sorted(F(p ** sum(c) * (1 - p) ** (3 - sum(c))) for c in itertools.product((0, 1), repeat=3)) == sorted([F(343, 1000), F(147, 1000), F(147, 1000), F(63, 1000), F(147, 1000), F(63, 1000), F(63, 1000), F(27, 1000)]), "schéma : probabilités des huit chemins")
ok("## VIII. Répétition d’épreuves de Bernoulli" in COURS and "[IMAGE_9]" in COURS and len(COURS) >= 14000, "cours : partie VIII")
ok("Répétition de $n \\le 4$ épreuves de Bernoulli" in FICHE, "fiche : Bernoulli")

# ---------------- questions flash
ok(F(4, 10) * F(5, 10) == F(2, 10) and F(12, 100) / F(3, 10) == F(4, 10), "flash Q1-Q2")
ok(F(5, 10) * F(6, 10) == F(3, 10) and F(2, 10) * F(5, 10) == F(1, 10), "flash Q3-Q4")
ok(F(1, 2) ** 2 == F(1, 4) and F(9, 10) ** 2 == F(81, 100), "flash Q5-Q6")
ok(54 + 36 == 90 and 66 + 44 == 110 and 54 + 66 == 120 and 36 + 44 == 80 and 90 + 110 == 200, "flash Q8 : tableau cohérent")
ok(F(54, 200) == F(27, 100) and F(54, 90) == F(6, 10) and F(54, 120) == F(45, 100), "flash Q8 : 0,27 ; 0,6 ; 0,45")

# ---------------- 1305 et 1312 (solutions remises en forme, erreurs fréquentes)
pT = F(1, 100) * F(98, 100) + F(99, 100) * F(3, 100)
ok(pT == F(395, 10000) and F(98, 10000) / pT == F(98, 395) and round(float(1 - F(98, 395)), 3) == 0.752, "1305 A2-A4")
ok(round(float(F(99, 100) * F(97, 100) / (1 - pT)), 4) == 0.9998 and F(99, 100) * F(97, 100) == F(9603, 10000), "1305 A5")
ok(980 + 2970 == 3950 and 20 + 96030 == 96050 and 3950 + 96050 == 100000, "1305 B1")
pT2 = F(2, 10) * F(98, 100) + F(8, 10) * F(3, 100)
ok(pT2 == F(22, 100) and F(196, 1000) / pT2 == F(49, 55) and round(49 / 55, 3) == 0.891, "1305 C")
ok(168 + 112 == 280 and 168 + 72 == 240 and 72 + 48 == 120 and 112 + 48 == 160, "1312 A1")
ok(F(280, 400) * F(240, 400) == F(168, 400) and F(72, 120) == F(240, 400), "1312 A3-A4")
pD = F(6, 10) * F(1, 100) + F(4, 10) * F(3, 100)
ok(pD == F(18, 1000) and F(12, 1000) / pD == F(2, 3) and round(float(F(6, 10) * F(99, 100) / (1 - pD)), 3) == 0.605, "1312 B2-B4")
ok(F(18, 1000) ** 2 == F(324, 1000000) and round(float(1 - F(982, 1000) ** 2), 3) == 0.036, "1312 C2-C3")

# ---------------- autres erreurs fréquentes
ok(F(4, 10) * F(15, 100) == F(6, 100) and F(6, 100) + F(6, 10) * F(5, 100) == F(9, 100) and round(float(F(6, 10) * F(95, 100) / F(91, 100)), 3) == 0.626, "1309")
ok(F(4, 10) * F(9, 100) == F(36, 1000), "1309 Q7")
ok(F(3, 10) * F(6, 10) == F(18, 100) and F(15, 100) / F(3, 10) == F(1, 2), "1303 Q2")
issues = list(itertools.product(range(1, 5), repeat=2))
ok(len(issues) == 16 and sum(a == b for a, b in issues) == 4 and sum(a + b == 5 for a, b in issues) == 4 and sum(a * b % 2 == 0 for a, b in issues) == 12, "1307 Q1-Q4")
ok(sum((a + b) % 2 == 0 for a, b in issues) == 8 and sum(a % 2 == 0 and (a + b) % 2 == 0 for a, b in issues) == 4, "1307 Q5, Q7")
ok(120 + 80 == 200 and F(120, 500) == F(24, 100) and F(105, 300) == F(35, 100) and round(195 / 275, 3) == 0.709 and F(200, 500) * F(225, 500) == F(18, 100), "4943")
ok(F(35, 100) * F(6, 10) == F(21, 100) and F(21, 100) + F(65, 100) * F(3, 10) == F(405, 1000) and round(0.14 / 0.595, 3) == 0.235 and round(0.35 * 0.405, 3) == 0.142, "4944")
ok(F(7, 10) * F(8, 10) + F(3, 10) * F(6, 10) == F(74, 100) and round(0.56 / 0.74, 3) == 0.757 and F(7, 10) ** 2 == F(49, 100), "4945")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("=== DS - ") == 1 and EXOS.count("::: retenir") >= 10, "10 exercices, un DS")
ok("Devoir surveillé complet" not in EXOS.split("\n", 1)[0] and not re.search(r"^\d+\. [A-H]\d+ : ", EXOS, re.M), "titres et solutions remis en forme")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1302", "1304", "1306", "1308", "1310", "1311"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
