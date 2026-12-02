# -*- coding: utf-8 -*-
"""Vérifications de la notion 147 (6e : Données et enquêtes) — recomptages exacts.

    python verif_147.py
"""
import importlib.util
import re
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig147", ICI / "figures" / "figures.py")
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
cat, eff = D["TRANSPORT"]
verifie(sum(eff) == 28 and dict(zip(cat, eff))["à pied"] == 9, "cours : transport, total 28")
verifie(Fr(9, 28) < Fr(1, 3), "cours : un peu moins d'un tiers")
verifie((11 + 3, 10 + 4, 11 + 10, 3 + 4, 14 + 14, 21 + 7) == (14, 14, 21, 7, 28, 28), "cours : tableau double entrée")
sorties = {"Musée": (8, 45, False), "Parc animalier": (14, 70, True), "Forêt": (5, 30, True),
           "Planétarium": (11, 50, False), "Lac": (9, 40, True)}
f1 = [s for s, (p, d, a) in sorties.items() if p <= 10]
verifie(f1 == ["Musée", "Forêt", "Lac"], "cours : filtre prix")
verifie([s for s in f1 if sorties[s][1] < 60 and sorties[s][2]] == ["Forêt", "Lac"], "cours : filtre final")
verifie((8 - 4) == 4 * (5 - 4), "cours : barre 4 fois plus haute avec un axe partant de 4")

# 3568
rep = D["REPONSES68"].split()
verifie(len(rep) == 25 and D["ex3568"] == {"F": 8, "B": 5, "N": 6, "D": 4, "T": 2}, "3568 : effectifs")

# 3570
t = {"6e": (34, 12, 14), "5e": (28, 15, 17)}
verifie(all(sum(v) == 60 for v in t.values()), "3570 : totaux des lignes")
verifie((34 + 28, 12 + 15, 14 + 17) == (62, 27, 31) and 62 + 27 + 31 == 120, "3570 : totaux des colonnes")
verifie(62 + 27 == 89 == 120 - 31 and 34 - 28 == 6 and 34 > 30, "3570 : réponses")

# 3573
velos = {"A": (349, 13.5, 26, 21), "B": (429, 12.8, 26, 24), "C": (299, 15.2, 26, 18), "D": (389, 13.9, 27.5, 21),
         "E": (359, 14.0, 26, 21), "F": (279, 12.4, 24, 7), "G": (399, 13.2, 26, 24), "H": (450, 11.9, 27.5, 27)}
f1 = [m for m, v in velos.items() if v[0] <= 400]
f2 = [m for m in f1 if velos[m][1] < 14]
f3 = [m for m in f2 if velos[m][2] == 26]
verifie(f1 == list("ACDEFG") and f2 == list("ADFG") and f3 == list("AG"), "3573 : filtres successifs")
verifie(max(f3, key=lambda m: velos[m][3]) == "G", "3573 : choix G")
g = [m for m, v in velos.items() if v[0] <= 450 and v[1] < 14 and v[2] == 26]
verifie(g == list("ABG"), "3573 : budget 450 €")

# 3575
js, hs = D["HARICOT"]
diff = [round(hs[i + 1] - hs[i], 1) for i in range(len(hs) - 1)]
verifie(diff == [2.3, 3.3, 3.8, 2.0, 1.4] and diff.index(max(diff)) == 2, "3575 : plus forte pousse jours 6-8")
verifie(106 / 10 == 10.6, "3575 : conversion")

# 3577
tr = D["TRAJETS"]
verifie(len(tr) == 24 and D["ex3577"] == [6, 12, 6] and sum(D["ex3577"]) == 24, "3577 : regroupement")
verifie(max(tr) == 35, "3577 : trajet le plus long")

# 3582
gx, fd, ft, ex = 22 - 14, 31 - 14, 31 - 14 + 5, 22 - 14 + 5
verifie((gx, fd, ft, ex) == (8, 17, 22, 13) and 22 + ft == 44 and 31 + ex == 44, "3582 : cases retrouvées")

# 3583
p = [36, 38, 38, 39, 40, 38, 37, 36, 39, 41]
e = {v: p.count(v) for v in sorted(set(p))}
verifie(e == {36: 2, 37: 1, 38: 3, 39: 2, 40: 1, 41: 1} and sum(e.values()) == 10, "3583 : effectifs")
verifie(max(e, key=e.get) == 38 and sum(c for v, c in e.items() if v >= 39) == 4, "3583 : réponses")

# 3581
verifie(Fr(24, 30) == Fr(4, 5) and 120 // 3 == 40 and 42 > 40 and Fr(42, 120) < Fr(1, 2), "3581 : proportions")

# 3579
s1, s2 = [dec(x) for x in D["DECHETS"]["S1"]], [dec(x) for x in D["DECHETS"]["S2"]]
verifie(sum(s1) == dec(20.4) and sum(s2) == dec(21.5) and sum(s1) + sum(s2) == dec(41.9), "3579 : totaux")
tot = [a + b for a, b in zip(s1, s2)]
verifie(tot == [dec(12), dec(9.9), dec(11.9), dec(8.1)] and [float(x) for x in tot] == D["ex3579"], "3579 : par jour")
verifie(sum(1 for x in s1 + s2 if x > 5) == 5, "3579 : 5 jours au-dessus de 5 kg")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3566", "3568", "3570", "3573", "3575", "3577", "3582", "3583", "3581", "3579"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower() and "moyenne" not in ex.lower(), "ni brevet ni moyenne (5e)")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")
verifie(" ".join(rep) in ex, "3568 : liste des réponses recopiée")

print(f"verif_147 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
