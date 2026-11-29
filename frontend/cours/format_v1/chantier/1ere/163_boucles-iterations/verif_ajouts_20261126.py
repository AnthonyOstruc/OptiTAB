# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Première 2026 : questions flash de lecture de programmes, questions 4 de
1059 et 4951, erreurs fréquentes). Les programmes Python des nouveaux exercices sont exécutés. Les calculs plus
anciens restent vérifiés par verif_algorithmes.py."""
import math
import random
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


def executer(code):
    ns = {"random": random.random}
    exec(code, ns)
    return ns


# ---------------- questions flash : on exécute chaque programme de l'énoncé
flash = next(b for b in EXOS.split("\n===\n") if "Questions flash : lire un programme Python" in b)
codes = re.findall(r"```python\n(.*?)```", flash.split("\nÉtapes:")[0], re.S)
ok(len(codes) == 5, "flash : cinq programmes dans l’énoncé")
ok(executer(codes[0])["s"] == 6, "flash Q1 : s = 6")
ok(executer(codes[1])["u"] == 54, "flash Q2 : u = 54")
ok(len(range(1, 10)) == 9, "flash Q3 : 9 passages")
ok(executer(codes[2])["f"](3) == 8, "flash Q4 : f(3) = 8")
ns = executer(codes[3])
ok(ns["n"] == 7 and ns["u"] == 128, "flash Q5 : n = 7")
random.seed(5)
ok(abs(sum(random.random() < 0.3 for _ in range(200000)) / 200000 - 0.3) < 0.01, "flash Q6 : fréquence proche de 0,3")
ok([k ** 2 for k in range(4)] == [0, 1, 4, 9], "flash Q7")
ok(executer(codes[4])["y"] == 2.25, "flash Q8 : y = 2,25")

# ---------------- question 4 de 1059 : le programme du corrigé
c59 = re.findall(r"```python\n(def somme_carres.*?)```", bloc(1059), re.S)
ok(len(c59) == 1 and executer(c59[0])["somme_carres"](10) == 385 == sum(k * k for k in range(1, 11)), "1059 Q4 : 385")

# ---------------- question 4 de 4951 : approximation affine
ok(abs(1 + 3 * 0.1 - 1.3) < 1e-12 and abs(1.1 ** 3 - 1.331) < 1e-12 and abs(1.1 ** 3 - 1.3 - 0.1 * (0.3 + 0.01)) < 1e-12, "4951 Q4")

# ---------------- erreurs fréquentes (valeurs citées)
u = [5]
for _ in range(5):
    u.append(2 * u[-1] - 3)
ok(u == [5, 7, 11, 19, 35, 67] and all(u[n] == 2 ** (n + 1) + 3 for n in range(6)), "1058")
v = [20000]
for _ in range(20):
    v.append(1.03 * v[-1] + 400)
ok(round(v[1]) == 21000 and round(v[2]) == 22030 and min(n for n, x in enumerate(v) if x > 30000) == 9 and min(n for n, x in enumerate(v) if x > 40000) == 16, "1060")
w = [1]
for _ in range(40):
    w.append(0.8 * w[-1] + 3)
ok(abs(w[1] - 3.8) < 1e-12 and abs(w[2] - 6.04) < 1e-12 and min(n for n, x in enumerate(w) if x > 14) == 12 and max(w) < 15, "1061")
ok(all(abs(w[n] - (15 - 14 * 0.8 ** n)) < 1e-9 for n in range(30)), "1061 Q3")
f = lambda x: -x * x + 6 * x - 4
ok(f(0) < 0 < f(1) and f(5) > 0 > f(6) and f(5.23) > 0 > f(5.24) and abs(f(3 + math.sqrt(5))) < 1e-12, "4950")
ok(abs(((1 + 0.01) ** 3 - 1) / 0.01 - 3.0301) < 1e-9, "4951 Q2-Q3")
ok([round(1.5 ** k, 4) for k in range(1, 5)] == [1.5, 2.25, 3.375, 5.0625], "4952 Q2-Q3")
ok(abs(8 * 0.1 + 2 * 0.3 - 2 * 0.6 - 0.2) < 1e-12 and abs(0.1 + 0.3 - 0.4) < 1e-12, "4954")
n, c = 6, 1.0
while n * c / 2 <= 3.14:
    c = math.sqrt(2 - math.sqrt(4 - c * c))
    n *= 2
ok(n * c / 2 < math.pi, "4955 : approximation par défaut de π")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 10 and EXOS.count("::: retenir") >= 10, "10 exercices, un « À retenir » chacun")
ok(all(len(l) <= 36 for c_ in re.findall(r"```python\n(.*?)```", EXOS, re.S) for l in c_.split("\n")), "lignes de code ≤ 36 caractères")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(sorted(retires) == ["1062", "4953", "4954", "4955"] and not any(f"Id: {x}\n" in EXOS for x in retires), "exercices retirés")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
