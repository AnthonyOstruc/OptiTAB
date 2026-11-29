# -*- coding: utf-8 -*-
"""Valeurs écrites le 27/11 (couverture du programme 2026) : méthode de Monte-Carlo dans le cours (partie VII),
figure c171_montecarlo (300 points, graine 5). Le programme du cours est exécuté."""
import random
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_171.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_83.txt").read_text(encoding="utf-8")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


# ---------------- figure : 300 points, graine 5 (même tirage que figures.py)
r = random.Random(5)
pts = [(r.random(), r.random()) for _ in range(300)]
k = sum(1 for x, y in pts if x * x + y * y <= 1)
ok(k == 236 and round(k / 300, 3) == 0.787 and round(4 * k / 300, 2) == 3.15, "figure : 236 points sur 300")
ok("def nuage_montecarlo(n=300, graine=5, c=5.0):" in FIG, "figure : réglages")
ok("$236$ points sur $300$" in COURS and "\\approx 3{,}15$" in COURS, "cours : valeurs de la figure")

# ---------------- programme du cours exécuté (graine fixée pour le test)
vii = COURS[COURS.index("::: exemple Estimer le nombre $\\pi$"):]
code = re.findall(r"```python\n(.*?)```", vii, re.S)[0]
ok(all(len(l) <= 36 for l in code.split("\n")), "lignes de code ≤ 36 caractères")
ns = {}
exec(code, ns)
random.seed(2026)
ns["random"] = random.random
vals = [ns["estime_pi"](100000) for _ in range(5)]
ok(all(3.12 < v < 3.16 for v in vals), f"estime_pi(100000) : {vals}")
ok(abs(3.14159 / 4 - 0.785) < 0.001, "pi/4 ≈ 0,785")

# ---------------- aire sous la parabole : fréquence ≈ 0,33
random.seed(7)
n = 100000
f = sum(1 for _ in range(n) if random.random() ** 2 >= random.random()) / n
ok(abs(f - 1 / 3) < 0.01 and "on trouve environ $0{,}33$" in COURS, f"parabole : {f}")
ok("Méthode de Monte-Carlo" in FICHE and "- Méthode de Monte-Carlo : la fréquence" in COURS and "[IMAGE_12]" in COURS, "fiche, À retenir, image")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
