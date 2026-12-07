# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : séries en classes, polygone des fréquences cumulées,
classe médiane, croisement de deux variables qualitatives, proportion ou évolution, ajout d’une valeur ;
erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_stats.py."""
import re
import sys
from fractions import Fraction as F
from math import ceil, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_219.txt").read_text(encoding="utf-8")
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


def rang(L, r):
    return sorted(L)[r - 1]


def mediane(L):
    L = sorted(L)
    n = len(L)
    return L[n // 2] if n % 2 else F(L[n // 2 - 1] + L[n // 2], 2)


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours : tout à partir d’une partie, ajout d’une valeur
ok(12 / d(0.3) == 40 and d(0.3) * 40 == 12, "cours : 12 élèves = 30 % -> 40")
ok(F(55 + 5, 6) == 10 and F(55 - 15, 4) == 10 and 5 * 11 == 55, "cours : ajout de 5, retrait de 15")
# ---------------- cours : série en classes (temps de connexion)
eff = [24, 56, 72, 48]
ok(sum(eff) == 200 and [F(e, 200) for e in eff] == [d(0.12), d(0.28), d(0.36), d(0.24)], "cours : fréquences")
ok(sum(e * c for e, c in zip(eff, [15, 45, 75, 105])) == 13320 and F(13320, 200) == d(66.6), "cours : moyenne 66,6")
cum = [sum(F(e, 200) for e in eff[:k + 1]) for k in range(4)]
ok(cum == [d(0.12), d(0.40), d(0.76), 1], "cours : fréquences cumulées")
me = 60 + 30 * (d(0.5) - d(0.40)) / (d(0.76) - d(0.40))
ok(round(float(me), 1) == 68.3 and int(me) == 68, "cours : Me ~ 68,3")
# ---------------- cours : tableau croisé presse / âge
ok(40 + 150 == 190 and 160 + 150 == 310 and 40 + 160 == 200 and 150 + 150 == 300, "cours : marges")
ok(F(190, 500) == d(0.38) and F(40, 200) == d(0.2) and F(150, 300) == d(0.5), "cours : marginale 0,38 ; conditionnelles 0,2 et 0,5")
ok(round(150 / 190, 2) == 0.79 and round(100 * 150 / 190) == 79, "cours : 150/190 ~ 0,79")
ok(d(0.2) * 200 == 40, "cours : compléter une case 0,2 x 200")
# figures du cours
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
ok(FIG.CLASSES_COURS == ([0, 30, 60, 90, 120], eff) and FIG.TRAJETS == ([0, 10, 20, 30, 40, 50], [30, 70, 80, 45, 25]),
   "figures : données identiques au cours et à l’énoncé")
for nom in ("cours_hist_classes", "cours_polygone", "cours_croise", "e1975_grille", "e1987_batons", "e1988_echelles",
            "n174_hist_trajets", "n174_polygone_trajets", "n174_club", "n174_tri", "n174_qcm_boite", "n174_qcm_boite_corr",
            "n174_qcm_chaine"):
    ok(nom in FIG.FIGURES and (ICI / "figures" / "images" / f"{nom}.png").exists(), f"figure {nom}")

# ---------------- nouveau-1 : trajets
e1 = [30, 70, 80, 45, 25]
ok(sum(e1) == 250 and [F(e, 250) for e in e1] == [d(0.12), d(0.28), d(0.32), d(0.18), d(0.10)], "N1 Q1 fréquences")
c1 = [sum(F(e, 250) for e in e1[:k + 1]) for k in range(5)]
ok(c1 == [d(0.12), d(0.40), d(0.72), d(0.90), 1], "N1 Q1 cumulées")
ok(c1[1] < d(0.5) <= c1[2], "N1 Q3 classe médiane [20 ; 30[")
me1 = 20 + 10 * (d(0.5) - d(0.40)) / (d(0.72) - d(0.40))
ok(me1 == d(23.125) and d(0.72) - d(0.40) == d(0.32), "N1 Q4 Me = 23,125")
# contrôle indépendant : 250 durées réparties uniformément dans chaque classe
vals = []
for a, e in zip([0, 10, 20, 30, 40], e1):
    vals += [a + F(10 * (k + F(1, 2)), e) for k in range(e)]
ok(abs(float(mediane(vals)) - 23.125) < 0.1, "N1 Q4 médiane d’une répartition uniforme ~ 23,1")
ok(sum(e * c for e, c in zip(e1, [5, 15, 25, 35, 45])) == 5900 and F(5900, 250) == d(23.6), "N1 Q5 moyenne 23,6")
ok(sum(e * c for e, c in zip(e1, [10, 20, 30, 40, 50])) == 7150 and F(7150, 250) == d(28.6), "N1 EF bornes droites 28,6")
ok(sum(e * c for e, c in zip(e1, [6, 15, 25, 34, 44])) == 5860 and F(5860, 250) == d(23.44), "N1 Q6 moyenne exacte 23,44")
ok(d(23.6) - d(23.44) == d(0.16) and d(0.16) * 60 == d(9.6), "N1 Q6 écart 0,16 min ~ 10 s")
ok(F(6 + 15 + 25 + 34 + 44, 5) == d(24.8), "N1 EF moyenne des moyennes 24,8")

# ---------------- nouveau-2 : club sportif
ok(400 - 150 - 130 == 120 and d(0.48) * 150 == 72 and 150 - 72 == 78 and 130 - 54 == 76, "N2 Q1 cases")
ok(d(0.42) * 400 == 168 and 400 - 168 == 232 and 168 - 72 - 54 == 42 and 120 - 42 == 78 and 78 + 76 + 78 == 232, "N2 Q1 totaux")
ok(F(168, 400) == d(0.42) and F(120, 400) == d(0.30), "N2 Q2")
ok(round(54 / 130, 3) == 0.415 and F(42, 120) == d(0.35) and F(72, 150) == d(0.48) and round(100 * 54 / 130, 1) == 41.5, "N2 Q3")
ok(F(72, 168) == F(3, 7) and round(3 / 7, 3) == 0.429, "N2 Q4")
ok(F(72, 400) == d(0.18), "N2 Q5 a)")

# ---------------- nouveau-3 : Python (le code de l’énoncé est exécuté)
b3 = bloc("7182")
code = re.search(r"```python\n(.*?)```", b3, re.S).group(1)
env = {}
exec(code, env)
Nl, Cl, compte = env["N"], env["C"], env["compte"]
ok(len(Nl) == len(Cl) == 10 and (Nl[0], Cl[0], Nl[9], Cl[9], Nl[1]) == ("S", 1, "S", 0, "P"), "N3 Q1")
ok(compte(Nl, Cl, "S", 1) == 3, "N3 Q2")
tab = {(a, b): compte(Nl, Cl, a, b) for a in "SPT" for b in (1, 0)}
ok(tab == {("S", 1): 3, ("S", 0): 2, ("P", 1): 1, ("P", 0): 2, ("T", 1): 1, ("T", 0): 1}, f"N3 Q3 {tab}")
ok([i for i in range(10) if Nl[i] == "S"] == [0, 2, 4, 7, 9] and [i for i in range(10) if Cl[i] == 1] == [0, 3, 4, 5, 7], "N3 indices")
ok(F(sum(Cl), 10) == d(0.5) and F(tab[("S", 1)], 5) == d(0.6), "N3 Q4")
env2 = {}
exec(code.replace(" and ", " or "), env2)
ok(env2["compte"](Nl, Cl, "S", 1) == 7 == 5 + 5 - 3, "N3 Q5 avec or : 7")
ok(all(len(l) <= 36 for l in code.splitlines()), "N3 lignes de code courtes")

# ---------------- nouveau-4 : QCM
ok(d(0.15) * 60 == 9 and 1 - d(0.05) == d(0.95) and 12 / d(0.3) == 40, "QCM Q1-Q3")
ok(d(1.2) * d(0.8) == d(0.96) and F(4 * 12 + 17, 5) == 13 and (12 + 17) / 2 == 14.5, "QCM Q4-Q5")
ok(15 - 9 == 6 and 18 - 4 == 14, "QCM Q7 : écart interquartile 6, étendue 14")
b4 = bloc("7183")
ok(b4.count("Réponse **") == 7, "QCM : 7 réponses")

# ---------------- erreurs fréquentes et insertions (valeurs citées)
ok(F(28, 7) == 4 and d(0.075) * 100 == d(7.5) and F(12, 80) == F(3, 20), "1975")
ok(d(0.15) * 500 == 75 and d(0.2) * 500 == 100 and d(0.15) * 100 == 15 and d(0.55) + d(0.40) == d(0.95) and d(0.12) / d(0.40) == d(0.3), "1976")
ok(d(11.8) + d(1.5) == d(13.3) and 6 * 3 == 18 and 9 + 4 == 13 and d(0.8) * 50 == 40, "1988")
ok([round(1.8 * c + 32, 1) for c in (0, 10, 20, 18, 30)] == [32, 50, 68, 64.4, 86], "1988 figure : échelles")
ok(d(0.12) * 50 == 6 and d(0.2) + d(0.1) == d(0.3), "1979")
s1 = [3, 4, 6, 9, 12, 13, 18, 20]
s2 = [14, 2, 9, 5, 18, 11, 7, 3, 10]
s3 = [6, 7, 8, 9, 10, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20]
ok(mediane(s1) == d(10.5) and s2[4] == 18 and mediane(s2) == 9 and ceil(3 * 15 / 4) == 12 and rang(s3, 12) == 17, "1981")
sA = [0, 1, 2, 2, 3, 4, 1, 0, 5, 2, 3, 2, 1, 4, 2, 3, 2, 4, 5, 1, 4, 3, 1, 2, 0, 3, 2, 4, 5, 0]
LB = [8] * 5 + [10] * 12 + [12] * 16 + [14] * 12 + [16] * 5
ok(sum(sA) == 71 and rang(LB, 25) == rang(LB, 26) == 12, "1980")
ok(F(8 + 10 + 12 + 15, 4) == d(11.25) and 4 + 3 + 2 == 9 and 12 + 15 + 8 + 5 == 40, "1987")
ok(50 + 14 * 5 == 60 + 12 * 5 and 7 + 5 == 12 and 2 + 6 == 8 and 11.75 - 10 > 12 - 11.75, "1987 : x = 5 ; lecture du schéma")
ok(round((2 + 1.5 + 3) / 3, 2) == 2.17 and F(7, 28) == F(1, 4), "1987 Q2, 1975 schéma")
t1 = [5, 7, 8, 9, 10, 10, 11, 12, 14, 15, 18, 20]
ok(mediane(t1[:6]) == d(8.5) and rang(t1, 3) == 8 and ceil(10 / 4) == 3 and ceil(2.25) == 3 and 16 - 8 == 8 and 14 - 10 == 4, "1989")
ok(round(40 / 180 * 100, 1) == 22.2, "1978")
n77 = [2, 8, 18, 34, 52, 40, 26, 14, 6]
c77 = [sum(n77[:k + 1]) for k in range(9)]
ok(sum(n77[2:7]) == 170 and c77[3] == 62 and c77[4] == 114 and c77[3] < 100 and c77[4] >= 101, "1977")
ok(round(260 * 0.7) == 182 and round(260 / 1.3) == 200, "1984")
B90 = [18, 20, 22, 24, 24, 26, 28, 30]
B2 = B90[:-1] + [42]
ok(sum(B90) == 192 and F(192, 8) == 24 and sorted(B2)[3] == sorted(B2)[4] == 24 and round(sqrt(14), 2) == 3.74 and F(112, 8) == 14, "1990")
ok(d(0.7) * d(1.3) == d(0.91) and round(1 / 0.7, 3) == 1.429 and round(80 / 420 * 100, 1) == 19.0, "1986")
ok(d(1.05) ** 3 == d(1.157625) and d(0.9) * d(1.1) == d(0.99) and d(0.7) * d(0.8) == d(0.56) and d(1.08) * d(1.12) == d(1.2096), "1985")
ok(21 - 7 + 1 == 15 and F(12 + 14, 2) == 13, "1982")
ok(4 + 5 + 6 + 4 + 2 == 21 and 1 + 2 + 3 == 6 and 16 - 5 == 11 and 32 + 30 == 62, "1983")
ok(800 - 280 == 520 and 112 + 312 == 424 and F(6 + 9, 2) == d(7.5) and 6012 * d(1.05) == d(6312.6), "1992")
sal = [1500, 1550, 1600, 1600, 1700, 1750, 1800, 1900, 2000, 2400, 6400]
ok(F(sum(sal), 11) == 2200 and ceil(3 * 11 / 4) == 9 and rang(sal, 9) == 2000 and F(9700 - 6400, 11) == 300, "3758")
GB = [5, 5, 8, 8, 12, 12, 14, 14, 16, 16]
ok(2 * 8 + 3 * 10 + 3 * 12 + 2 * 14 == 110 and ceil(10 / 4) == 3 and rang(GB, 3) == 8, "3759")

# ---------------- textes
ok("Type examen" not in EXOS and EXOS.count("=== DS - ") == 2, "étiquettes : DS")
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok("polygone des fréquences cumulées" in COURS and "fréquence conditionnelle" in COURS and "Proportion ou évolution" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
