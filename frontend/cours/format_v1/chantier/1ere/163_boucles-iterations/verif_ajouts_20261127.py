# -*- coding: utf-8 -*-
"""Valeurs écrites le 27/11 (couverture du programme 2026) : méthode de Newton et méthode de Monte-Carlo (cours,
fiche, deux exercices neufs, figures). Les sorties « console » sont aussi comparées par verif_algorithmes.py."""
import random
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_151.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_61.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


BLOCS = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)}
MC = next(b for b in BLOCS.values() if "Méthode de Monte-Carlo : aire sous une parabole" in b)
NW = next(b for b in BLOCS.values() if "Méthode de Newton : résoudre" in b)

# ---------------- cours : Newton sur x^2 - 2
def newton_c(x, n):
    for _ in range(n):
        x = x - (x ** 2 - 2) / (2 * x)
    return x


ok(round(newton_c(3, 4), 6) == 1.414214 and abs(newton_c(3, 4) - 2 ** 0.5) < 1e-6, "cours : √2 ≈ 1,414214 après 4 tours")
x, c = 1.0, 0
while (x + 0.01) ** 2 < 2:
    x += 0.01
    c += 1
ok(40 <= c <= 45 and round(x, 2) == 1.41, "cours : balayage, une quarantaine de calculs")

# ---------------- exercice Newton : f(x) = x^3 - 2x - 5
f = lambda t: t ** 3 - 2 * t - 5           # noqa: E731
fp = lambda t: 3 * t ** 2 - 2              # noqa: E731
ok(f(F(3)) == 16 and fp(F(3)) == 25 and F(3) - F(16, 25) == F(59, 25) == F(236, 100), "Q3 : x1 = 59/25 = 2,36")
ok(f(F(236, 100)) == F(3424256, 1000000) and fp(F(236, 100)) == F(147088, 10000), "Q3 : f(2,36) = 3,424256 ; f'(2,36) = 14,7088")
x2 = 2.36 - 3.424256 / 14.7088
ok(round(x2, 4) == 2.1272, "Q3 : x2 ≈ 2,1272")
ok(all(fp(2 + k / 100) >= 10 for k in range(101)) and fp(2) == 10, "Q1 : f' ≥ 10 sur [2 ; 3]")
xs = [3.0]
for _ in range(5):
    xs.append(xs[-1] - f(xs[-1]) / fp(xs[-1]))
attendu = ["2{,}36", "2{,}127196780", "2{,}095136036", "2{,}094551673", "2{,}094551481"]
for k in range(1, 6):
    ent = f"{xs[k]:.10f}"[:11].replace(".", "{,}")
    ok(ent.startswith(attendu[k - 1]) or (k == 1 and abs(xs[1] - 2.36) < 1e-12), f"Q5 : tableau ligne {k}")
    ok(f"| ${k}$ | ${attendu[k - 1]}" in NW, f"Q5 : ligne {k} écrite")
alpha = xs[5]
ok(abs(f(alpha)) < 1e-12 and f"{alpha:.6f}" == "2.094551" and str(alpha)[:8] == "2.094551", "Q5 : α ≈ 2,094551")
ok(f(2.09) < 0 < f(2.1) and round(f(2.09), 3) == -0.051 and round(f(2.1), 3) == 0.061, "Q5 : balayage")
ok(abs(alpha - 2.0946) < 0.0001, "figures : α ≈ 2,0946")
ok("{14.7088*(x-2.36)+3.424256}" in FIG and "domain=2.12720:2.47" in FIG and abs(x2 - 2.12720) < 1e-5, "figure : tangente en M1")
ok("{25*x-59}" in FIG and 25 * 2.36 - 59 == 0 and 25 * 3 - 59 == 16, "figure : tangente en M0")

# ---------------- exercice Monte-Carlo
ok(0.3 <= 0.6 ** 2 and 0.4 > 0.5 ** 2, "Q1 : M dans D, N hors de D")
random.seed(2027)


def aire(n):
    nb = 0
    for _ in range(n):
        x = random.random()
        y = random.random()
        if y <= x ** 2:
            nb = nb + 1
    return nb / n


res = [aire(n) for n in (100, 1000, 10000, 100000)]
ok(res == [0.4, 0.318, 0.3363, 0.33463], f"Q3 : tableau d’une exécution réelle (graine 2027) {res}")
for n, v in zip(("$100$", "$1\\,000$", "$10\\,000$", "$100\\,000$"), ("0{,}4", "0{,}318", "0{,}3363", "0{,}33463")):
    ok(f"| {n} | ${v}$ |" in MC, f"Q3 : ligne {n}")
r = random.Random(3)
pts = [(r.random(), r.random()) for _ in range(300)]
k = sum(1 for x, y in pts if y <= x * x)
ok(k == 104 and round(k / 300, 3) == 0.347 and "$104$ points sur $300$" in MC and "$0{,}347$" in MC, "Q3 : nuage 104 / 300")
r = random.Random(8)
pts = [(r.random(), r.random()) for _ in range(300)]
q = sum(1 for x, y in pts if x * x + y * y <= 1)
ok(q == 235 and round(4 * q / 300, 2) == 3.13, "Q4 : nuage 235 / 300")
r = random.Random(5)
pts = [(r.random(), r.random()) for _ in range(300)]
ok(sum(1 for x, y in pts if x * x + y * y <= 1) == 236, "cours : nuage 236 / 300")
s = (1 / 3 * 2 / 3) ** 0.5
ok(round(s, 2) == 0.47 and round(0.94 / 100, 3) == 0.009 and round(0.94 / 100000 ** 0.5, 3) == 0.003
   and round(0.94 / 1000, 4) == 0.0009 and round(10 ** 0.5, 1) == 3.2, "Q5 : 2σ/√n")
ok(round(3.14159 / 4, 3) == 0.785, "Q4 : π/4 ≈ 0,785")
# programmes du corrigé exécutés
for code in re.findall(r"```python\n(.*?)```", MC.split("\nÉtapes:")[1], re.S):
    ns = {}
    exec(code, ns)
    random.seed(1)
    if "aire" in ns:
        ok(abs(ns["aire"](50000) - 1 / 3) < 0.01, "programme aire")
    if "estime_pi" in ns:
        ok(abs(ns["estime_pi"](50000) - 3.14159) < 0.03, "programme estime_pi")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(BLOCS) == 10 and "Id: 4954\n" not in EXOS and "Id: 4955\n" not in EXOS, "10 exercices, 4954 et 4955 retirés")
ok(all(len(l) <= 36 for c_ in re.findall(r"```python\n(.*?)```", EXOS + COURS, re.S) for l in c_.split("\n")), "lignes ≤ 36")
ok("méthode de Newton" in COURS and "### 5. Méthode de Monte-Carlo" in COURS and "[IMAGE_9]" in COURS and "[IMAGE_10]" in COURS, "cours")
ok("**Newton**" in FICHE and "**Monte-Carlo**" in FICHE, "fiche")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
