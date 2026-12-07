# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : valeur absolue, optimisation, dichotomie, longueur
approchée d’une courbe ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par
verif_variations.py. Les programmes Python du cours et des exercices sont exécutés."""
import contextlib
import io
import re
import sys
from fractions import Fraction as F
from math import isclose, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_225.txt").read_text(encoding="utf-8")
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


GRILLE = [F(k, 100) for k in range(-800, 2201)]


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


def codes(txt):
    return re.findall(r"```python\n(.*?)```", txt, re.S)


# ---------------- cours : valeur absolue, optimisation, dichotomie, longueur
ok(all(abs(u) > abs(v) for u in range(-5, 0) for v in range(u + 1, 1)) and all(abs(u) < abs(v) for u in range(0, 5) for v in range(u + 1, 6)), "cours : variations de |x|")
P = lambda x: x * (12 - x)  # noqa: E731
ok(all(P(x) == 36 - (x - 6) ** 2 for x in GRILLE) and max(P(x) for x in GRILLE if 0 <= x <= 12) == 36 and P(6) == 36, "cours : produit maximal 36 en 6")
env = {}
exec(next(c for c in codes(COURS) if "def max_dicho" in c), env)
fc = lambda x: -x ** 2 + 4 * x + 1  # noqa: E731
a, b = env["max_dicho"](fc, 0, 5)
ok(round(a, 3) == 1.992 and round(b, 3) == 2.002 and a < 2 < b and b - a <= 0.01, f"cours : dichotomie ({a}, {b})")
# nombre de passages
aa, bb, k = 0, 5, 0
while bb - aa > 0.01:
    mm = (aa + bb) / 2
    if fc(mm) < fc(mm + 0.001):
        aa = mm
    else:
        bb = mm
    k += 1
ok(k == 9, "cours : 9 passages")
ok(all(fc(x) == 5 - (x - 2) ** 2 for x in GRILLE), "cours : f(x) = 5 - (x - 2)^2")
env = {}
exec(next(c for c in codes(COURS) if "def longueur" in c), env)
L = env["longueur"]
ok(isclose(L(lambda x: 2 * x, 0, 3, 1), 3 * sqrt(5)) and isclose(L(lambda x: 2 * x, 0, 3, 50), 3 * sqrt(5)) and round(3 * sqrt(5), 3) == 6.708, "cours : longueur d’une droite exacte")
ok(round(L(lambda x: x * x, 0, 2, 4), 3) == 4.627 and round(L(lambda x: x * x, 0, 2, 1000), 3) == 4.647, "cours : longueur de x^2 sur [0 ; 2]")
ok(F(-1) < F(1) and F(1, -1) < F(1, 1), "cours : vrai ou faux")
# figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
for nom in ("cours_optim", "cours_longueur", "n173_benefice_enonce", "n173_benefice_max", "n173_benefice_rentable",
            "n173_dicho", "n173_longueur", "n173_qcm_courbe", "n173_ds", "n173_signes_3747"):
    ok(nom in FIG.FIGURES and (ICI / "figures" / "images" / f"{nom}.png").exists(), f"figure {nom}")

# ---------------- nouveau-1 : bénéfice
B = lambda x: -2 * x * x + 40 * x - 150  # noqa: E731
ok((B(0), B(5), B(10), B(15), B(20)) == (-150, 0, 50, 0, -150), "N1 Q1, Q4")
ok(all(B(x) == 50 - 2 * (x - 10) ** 2 for x in GRILLE) and max(B(x) for x in GRILLE if 0 <= x <= 20) == 50, "N1 Q2-Q3")
D20 = [x for x in GRILLE if 0 <= x <= 20]
ok(all(B(u) < B(v) for u, v in zip(D20, D20[1:]) if v <= 10) and all(B(u) > B(v) for u, v in zip(D20, D20[1:]) if u >= 10), "N1 Q4 : variations")
ok(all(B(x) == -2 * (x - 5) * (x - 15) for x in GRILLE) and [x for x in D20 if B(x) >= 0] == [x for x in D20 if 5 <= x <= 15], "N1 Q5")
ok(-2 * 5 ** 2 == -50, "N1 EF")

# ---------------- nouveau-2 : dichotomie et longueur
c2 = codes(bloc("7193"))[0]
env = {}
exec(c2, env)
a, b = env["max_dicho"](0, 5)
ok(round(a, 3) == 1.992 and round(b, 3) == 2.002, "N2 Q4 : renvoie (1.992, 2.002)")
f2 = env["f"]
ok(f2(0) == 1 and f2(2) == 5 and f2(5) == -4, "N2 Q1")
ok(isclose(f2(2.5), 4.75) and isclose(f2(2.501), 4.748999) and f2(2.5) > f2(2.501), "N2 Q2")
ok(isclose(f2(1.25), 4.4375) and isclose(f2(1.251), 4.438999) and f2(1.25) < f2(1.251), "N2 Q3")
s1, s2 = sqrt(0.5 ** 2 + 0.25 ** 2), sqrt(0.5 ** 2 + 0.75 ** 2)
ok(round(s1, 3) == 0.559 and round(s2, 3) == 0.901 and round(s1 + s2, 3) == 1.460 and isclose(0.5 ** 2 + 0.25 ** 2, 0.3125) and isclose(0.5 ** 2 + 0.75 ** 2, 0.8125), "N2 Q5")
ok(round(L(lambda x: x * x, 0, 1, 1000), 3) == 1.479 and s1 + s2 < 1.479, "N2 Q6")
ok(all(len(l) <= 36 for l in c2.splitlines()), "N2 : lignes de code courtes")

# ---------------- nouveau-3 : QCM
b3 = bloc("7192")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b3) == list("ccbaabd"), "QCM : réponses c c b a a b d")
ok(-3 * 0 + 7 == 7 and -3 * 2 + 7 == 1 and min((x - 1) ** 2 + 3 for x in GRILLE) == 3, "QCM Q5-Q6")

# ---------------- nouveau-4 : DS
f = lambda x: x * x - 6 * x + 5  # noqa: E731
ok(all(f(x) == (x - 3) ** 2 - 4 for x in GRILLE) and min(f(x) for x in GRILLE) == -4 and f(3) == -4, "DS Q1-Q2")
ok(all(f(v) - f(u) == (v - u) * (v + u - 6) for u in range(-3, 9) for v in range(-3, 9)), "DS Q3 : factorisation")
D7 = [x for x in GRILLE if 0 <= x <= 7]
ok(all(f(u) > f(v) for u, v in zip(D7, D7[1:]) if v <= 3) and all(f(u) < f(v) for u, v in zip(D7, D7[1:]) if u >= 3), "DS Q3 : variations")
ok((f(0), f(3), f(7)) == (5, -4, 12) and max(f(x) for x in D7) == 12, "DS Q4")
ok([x for x in D7 if f(x) <= 5] == [x for x in D7 if x <= 6], "DS Q5")
ok(f(d(1.5)) > f(d(2.5)) and f(4) < f(d(6.5)), "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok(F(4 - 0, 4) == 1 and 4 * (5 - 4) == 4 and 3 * (5 - 3) == 6 and 2 * (5 - 2) == 6, "2024")
ok(all((x - d(2.5)) ** 2 == x * x - 5 * x + d(6.25) for x in GRILLE[:50]), "2024 Q4")
ok(round(sqrt(5), 2) == 2.24, "2015")
p = lambda x: -3 * x + 7  # noqa: E731
ok(p(1) == 4 and p(5) == -8 and p(-2) == 13 and p(0) == 7 and F(p(5) - p(1), 5 - 1) == -3, "2021")
ok((-3) ** 2 == 9 and 2 ** 2 == 4 and F(1, -2) == d(-0.5) and F(1, -5) == d(-0.2) and 1 / F(1, 2) == 2, "2020")
ok(4 - 3 * (-2) == 10 and 4 - 3 * 2 == -2, "2019")
g14 = lambda x: -2 * x * x + 12 * x - 11  # noqa: E731
ok(all(g14(x) == -2 * (x - 3) ** 2 + 7 for x in GRILLE[:100]) and g14(0) == -11 and g14(5) == -1, "2014")
ok((-6 + 3) ** 2 - 1 == 8 and [x for x in GRILLE if -6 <= x <= 2 and (x + 3) ** 2 - 1 <= 8] == [x for x in GRILLE if -6 <= x <= 0], "2013")
h = lambda x: abs(x - 2) + 1  # noqa: E731
ok((h(-1), h(2), h(6)) == (4, 1, 5) and [x for x in GRILLE if -1 <= x <= 6 and h(x) <= 4] == [x for x in GRILLE if -1 <= x <= 5], "2016")
ok(F(1, 9 + 1) == F(1, 10), "2017")
ok([x for x in GRILLE if -1 <= x <= 6 and -(x - 2) ** 2 + 5 >= 1] == [x for x in GRILLE if 0 <= x <= 4], "2022")
ok(all(25 - (x - 5) ** 2 == x * (10 - x) for x in GRILLE[:100]), "2023")
ok(all((v - u) * (v + u + 4) == (v * v + 4 * v) - (u * u + 4 * u) for u in range(-2, 6) for v in range(-2, 6)), "3746")
ok(-2 * (-3) + 3 == 9 and -2 * 3 + 3 == -3 and F(3, 2) == d(1.5) and d(0.5) * (-2) + 1 == 0, "3747")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("Approfondissement :") == 1 and EXOS.count("=== DS - ") == 1 and "Type examen" not in EXOS, "étiquettes")
ok("Problèmes d’optimisation" in COURS and "dichotomie" in COURS and "Longueur approchée" in COURS and "Programme de Seconde 2026" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
