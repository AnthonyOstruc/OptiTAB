# -*- coding: utf-8 -*-
"""Vérifications de la notion 149 (6e : Comprendre le hasard) — probabilités exactes (fractions).

    python verif_149.py
"""
import importlib.util
import re
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig149", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES

ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def P(issues, cond):
    return Fr(sum(1 for i in issues if cond(i)), len(issues))


de = range(1, 7)
# cours
sac = [c for c, n in D["SAC_COURS"] for _ in range(n)]
verifie(len(sac) == 8 and P(sac, lambda c: c == "rouge") == Fr(3, 8) and P(sac, lambda c: c == "bleu") == Fr(1, 2), "cours : sac")
verifie(P(sac, lambda c: c == "rouge") + P(sac, lambda c: c != "rouge") == 1, "cours : contraire")
roue6 = ["rouge", "bleu", "jaune", "rouge", "bleu", "vert"]
verifie(P(roue6, lambda c: c == "rouge") == Fr(1, 3) and P(roue6, lambda c: c == "vert") == Fr(1, 6), "cours : roue")
verifie(Fr(2, 5) > Fr(3, 10), "cours : sac A meilleur")
n, p = D["SIMU_COURS"]
verifie(Fr(p[0], n[0]) == Fr(3, 5) and Fr(p[-1], n[-1]) == Fr(503, 1000), "cours : simulation")
verifie(Fr(1, 4) == Fr(25, 100), "cours : 25 %")

# 3588
verifie(P(de, lambda x: x == 7) == 0 and P(de, lambda x: 1 <= x <= 6) == 1, "3588 : impossible, certain")
verifie(P(de, lambda x: x == 6) == Fr(1, 6) and P(de, lambda x: x % 2 == 0) == Fr(1, 2) and P(de, lambda x: x > 1) == Fr(5, 6), "3588 : B C D")
verifie([v for _, v in fig.EV88] == [0, 1 / 6, 1 / 2, 5 / 6, 1], "3588 : figure")
# 3589
s = [c for c, k in D["SAC89"] for _ in range(k)]
verifie(len(s) == 10 and P(s, lambda c: c == "rouge") == Fr(3, 10) and P(s, lambda c: c == "bleu") == Fr(1, 5)
        and P(s, lambda c: c == "vert") == Fr(1, 2) and P(s, lambda c: c in ("rouge", "bleu")) == Fr(1, 2), "3589")
# 3590
verifie(P(de, lambda x: x % 3 == 0) == P(de, lambda x: x > 4) == Fr(1, 3) and P(de, lambda x: x >= 2) == Fr(5, 6), "3590")
# 3591
r = D["ROUE91"]
num = range(1, 9)
verifie(P(r, lambda c: c == "rouge") == Fr(3, 8) and P(r, lambda c: c == "jaune") == Fr(1, 4), "3591 : couleurs")
verifie([i + 1 for i, c in enumerate(r) if c == "rouge"] == [1, 3, 6] and [i + 1 for i, c in enumerate(r) if c == "bleu"] == [2, 5, 7],
        "3591 : numéros")
verifie(Fr(sum(1 for i, c in enumerate(r) if c == "rouge" and (i + 1) % 2 == 0), 8) == Fr(1, 8), "3591 : rouge et pair")
verifie(P(r, lambda c: c != "bleu") == Fr(5, 8), "3591 : pas bleu")
# 3599
verifie(Fr(180, 360) == Fr(1, 2) and Fr(90, 360) == Fr(1, 4) and 360 // 3 == 120, "3599")
# 3596
pa, pb, pc = Fr(3, 5), Fr(5, 8), Fr(6, 10)
verifie(float(pa) == 0.6 and float(pb) == 0.625 and pc == pa and pb > pa, "3596 : comparaisons")
verifie(Fr(4, 6) == Fr(2, 3) and Fr(2, 3) > pb, "3596 : sac A amélioré")
# 3594
c20 = range(1, 21)
verifie(P(c20, lambda x: x % 5 == 0) == Fr(1, 5) and P(c20, lambda x: x % 2 == 0) == Fr(1, 2)
        and P(c20, lambda x: x % 3 == 0) == Fr(3, 10) and P(c20, lambda x: x >= 10) == Fr(11, 20)
        and P(c20, lambda x: x % 15 == 0) == Fr(1, 20), "3594")
# 3597
n, p = D["PIECE"]
verifie([Fr(b, a) for a, b in zip(n, p)] == [Fr(7, 10), Fr(58, 100), Fr(46, 100), Fr(506, 1000), Fr(497, 1000)], "3597")
# 3602
verifie(P(de, lambda x: x <= 2) == Fr(1, 3) and P(de, lambda x: x >= 4) == Fr(1, 2) and P(de, lambda x: x <= 3) == Fr(1, 2), "3602")
# 3600
u = [c for c, k in D["URNE00"] for _ in range(k)]
verifie(P(u, lambda c: c == "or") == Fr(1, 5) and 200 // 5 == 40 and Fr(43, 200) == Fr(215, 1000), "3600 : départ")
u2 = [c for c, k in D["URNE00B"] for _ in range(k)]
verifie(P(u2, lambda c: c == "or") == Fr(1, 4) and 16 - 12 == 4, "3600 : une chance sur quatre")
verifie(Fr(1, 5) < Fr(5, 21) < Fr(1, 4) and round(5 / 21, 2) == 0.24, "3600 : une dorée de plus")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3588", "3589", "3590", "3591", "3599", "3596", "3594", "3597", "3602", "3600"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "pas de brevet")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_149 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
