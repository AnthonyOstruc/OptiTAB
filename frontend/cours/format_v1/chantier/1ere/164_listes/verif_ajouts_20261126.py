# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (questions flash sur les listes, partie VII du cours, tableau de suivi de 1064 ramené à
trois colonnes, erreurs fréquentes). Les programmes sont exécutés. Les calculs plus anciens restent vérifiés par
verif_listes.py."""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_152.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def executer(code):
    ns = {}
    exec(code, ns)
    return ns


# ---------------- cours, partie VII
vii = COURS[COURS.index("## VII. Lire un programme qui manipule une liste"):]
code_cours = re.findall(r"```python\n(.*?)```", vii, re.S)
ok(len(code_cours) == 1 and executer(code_cours[0])["L"] == [2, 6, 18, 54], "cours : tableau de suivi [2, 6, 18, 54]")
ok([k ** 2 for k in range(3)] == [0, 1, 4] and len(COURS) >= 14000, "cours : vrai / faux, longueur")

# ---------------- questions flash
L = [4, 7, 1, 9]
ok(L[2] == 1 and len(L) == 4 and L[-1] == 9, "flash Q1-Q3")
M = [1, 2]
M.append(5)
ok(M == [1, 2, 5] and [2 * k for k in range(5)] == [0, 2, 4, 6, 8], "flash Q4-Q5")
flash = next(b for b in EXOS.split("\n===\n") if "Questions flash : lire des listes" in b)
codes = re.findall(r"```python\n(.*?)```", flash.split("\nÉtapes:")[0], re.S)
ok(len(codes) == 2 and executer(codes[0])["s"] == 16 and executer(codes[1])["U"] == [1, 3, 7, 15], "flash Q6, Q8 (programmes exécutés)")
P = [3, 8, 5]
P[1] = 0
ok(P == [3, 0, 5], "flash Q7")

# ---------------- 1064 : tableau de suivi
L4 = [3]
suivi = []
for k in range(4):
    suivi.append((k, L4[-1], L4[-1] + 2 * k))
    L4.append(L4[-1] + 2 * k)
ok(suivi == [(0, 3, 3), (1, 3, 5), (2, 5, 9), (3, 9, 15)], "1064 : tableau de suivi")
ok("| Tour ($k$) | Dernier élément avant | Valeur ajoutée |" in EXOS and "| Tour | $k$ |" not in EXOS, "1064 : tableau à trois colonnes")
u = [3]
for n in range(10):
    u.append(u[-1] + 2 * n)
ok(u[10] == 93, "1064 Q4 : u10 = 93")

# ---------------- erreurs fréquentes (valeurs citées)
v = [5]
for _ in range(5):
    v.append(2 * v[-1] - 3)
ok(v == [5, 7, 11, 19, 35, 67] and sum(v) == 144, "1066")
ok(len([5 * k for k in range(7)]) == 7 and [5 * k for k in range(7)][-1] == 30, "1065 Q1, Q3")
a = [1000 + 60 * n for n in range(31)]
b = [1000 * 1.04 ** n for n in range(31)]
ok(a[1] == 1060 and a[2] == 1120 and round(b[2], 2) == 1081.6 and a[10] == 1600 and round(b[10], 2) == 1480.24 and len(a) == 31, "5570")
syr = [6]
while syr[-1] != 1:
    syr.append(syr[-1] // 2 if syr[-1] % 2 == 0 else 3 * syr[-1] + 1)
ok(syr == [6, 3, 10, 5, 16, 8, 4, 2, 1] and len(syr) - 1 == 8 and max(syr) == 16, "5569 Q1")
ok(round(1 / 6, 3) == 0.167 and abs(0.172 - 1 / 6) < 0.006, "4947 Q3")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("::: retenir") >= 10 and EXOS.count("=== DS - ") == 1, "10 exercices, un DS")
ok(all(len(l) <= 36 for c_ in re.findall(r"```python\n(.*?)```", EXOS + COURS, re.S) for l in c_.split("\n")), "lignes de code ≤ 36 caractères")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["4946", "4947", "4948", "4949"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
