# -*- coding: utf-8 -*-
"""Vérifications de la notion 148 (6e : Statistiques très simples) — calculs exacts.

    python verif_148.py
"""
import importlib.util
import re
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig148", ICI / "figures" / "figures.py")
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


def dec(x):
    return Fr(str(x))


# cours
fr = dict(zip(*D["FRUITS"]))
verifie(sum(fr.values()) == 95 and fr["fraise"] - fr["banane"] == 15 and fr["fraise"] == 4 * fr["orange"], "cours : fruits")
verifie((30 + 15 + 10 + 5) == 60 and Fr(30, 60) == Fr(1, 2) and Fr(15, 60) == Fr(1, 4) and Fr(10, 60) == Fr(1, 6)
        and Fr(5, 60) == Fr(1, 12), "cours : diagramme circulaire")
verifie(22 - 12 == 10 and 18 - 12 == 6 and 21 < 2 * 12, "cours : cigognes")
verifie((100 - 94) == 3 * (96 - 94), "cours : axe tronqué, trois fois")
verifie(Fr(15, 20) == Fr(3, 4) and Fr(12, 24) == Fr(1, 2) and Fr(50, 500) == Fr(10, 100), "cours : proportions")
verifie(12 + 10 == 22 and 12 + 5 + 8 == 25, "cours : tableau des déchets")

# 3804
o = dict(zip(*D["OISEAUX"]))
v = list(o.values())
verifie(v == [35, 20, 15, 25, 10] and sum(v) == 105 and 105 // 3 == 35, "3804")
# 3807
verifie([a for a, _ in D["ARBRES"]] == [40, 20, 10, 10] and sum(a for a, _ in D["ARBRES"]) == 80 and 360 * Fr(10, 80) == 45,
        "3807")
# 3806
t = D["TEMP_PARIS"]
verifie(max(t) == 21 and min(t) == 5 and [i for i, x in enumerate(t) if x > 15] == [4, 5, 6, 7, 8], "3806 : lectures")
h = [t[i + 1] - t[i] for i in range(11)]
verifie(max(h) == 4 and h.index(4) == 3 and min(h) == -5 and h.index(-5) == 9, "3806 : hausse avril-mai, baisse oct-nov")
# 3811
nb, ef = D["LIVRES"]
verifie(sum(ef) == 30 and sum(e for n, e in zip(nb, ef) if n >= 2) == 20 and sum(e for n, e in zip(nb, ef) if n <= 1) == 10,
        "3811 : élèves")
verifie(sum(n * e for n, e in zip(nb, ef)) == 66 and Fr(20, 30) == Fr(2, 3), "3811 : livres et deux tiers")
# 3818
b = [dec(x) for x in D["BANQUISE"][1]]
verifie(b[0] - b[-1] == dec(3.7) and b[2] > b[1] and b[0] / 2 == dec(3.85) and b[-1] > b[0] / 2, "3818")
# 3815
verifie(Fr(12, 24) == Fr(6, 12) and Fr(15, 20) == Fr(9, 12) and Fr(18, 27) == Fr(8, 12), "3815 : sur 12")
verifie(Fr(16, 28) == Fr(4, 7) and Fr(16, 28) < Fr(2, 3), "3815 : nouvelle proportion")
# 3819
a = [x for x, _ in D["ANIMAUX"]]
ang = [360 * Fr(x, 24) for x in a]
verifie(sum(a) == 24 and ang == [180, 90, 45, 45] and sum(ang) == 360, "3819")
# 3816
verifie(100 - 96 == 4 and Fr(4000, 96000) == Fr(1, 24), "3816")
# 3820
p = D["PLUIE"]
saisons = {"hiver": p[11] + p[0] + p[1], "printemps": p[2] + p[3] + p[4], "été": p[5] + p[6] + p[7], "automne": p[8] + p[9] + p[10]}
verifie(saisons == {"hiver": 180, "printemps": 155, "été": 95, "automne": 205}, "3820 : saisons")
verifie(max(p) == p[9] == 80 and p[6] * 4 == 80 and sum(p) == 635 and sum(1 for x in p if x >= 50) == 8, "3820 : affirmations")
# 3821
_, a24, a25 = D["PAPILLONS"]
verifie(sum(a24) == 48 and sum(a25) == 32 and 48 - 32 == 48 // 3, "3821 : totaux, un tiers")
verifie([x - y for x, y in zip(a24, a25)] == [6, 3, 4, 1, 2] and Fr(18, 48) == Fr(12, 32) == Fr(3, 8), "3821 : espèces, 3 sur 8")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3804", "3807", "3806", "3811", "3818", "3815", "3819", "3816", "3820", "3821"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower() and "moyenne arithm" not in ex.lower(), "ni brevet ni moyenne calculée")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_148 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
