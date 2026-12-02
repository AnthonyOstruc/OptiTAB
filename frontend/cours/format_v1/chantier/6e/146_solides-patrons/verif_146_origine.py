# -*- coding: utf-8 -*-
"""Vérifications de la notion 146 (6e : Solides et patrons) — pliages calculés et nombres.

    python verif_146.py
"""
import importlib.util
import re
from itertools import product
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig146", ICI / "figures" / "figures.py")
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


def normalise(cases):
    m0 = min(a for a, b in cases)
    m1 = min(b for a, b in cases)
    return frozenset((a - m0, b - m1) for a, b in cases)


def formes(cases):
    """Les 8 images d'un assemblage par rotations et retournements."""
    res = set()
    for sx, sy, sw in product((1, -1), (1, -1), (False, True)):
        pts = [((b, a) if sw else (a, b)) for a, b in cases]
        res.add(normalise([(sx * a, sy * b) for a, b in pts]))
    return res


# ---------------------------------------------------------------- le pliage lui-même : 11 patrons du cube
def hexaminos():
    cour = {frozenset([(0, 0)])}
    for _ in range(5):
        nouv = set()
        for s in cour:
            for (a, b) in s:
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (a + d[0], b + d[1])
                    if q not in s:
                        nouv.add(normalise(list(s) + [q]))
        cour = nouv
    classes = set()
    for s in cour:
        classes.add(min(formes(list(s)), key=lambda z: sorted(z)))
    return classes


H = hexaminos()
verifie(len(H) == 35, "35 hexaminos")
patrons = [h for h in H if fig.est_patron_cube(sorted(h))]
verifie(len(patrons) == 11, "11 patrons du cube (pliage calculé)")
bloc = lambda s: any({(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)} <= set(s) for a, b in s)
aligne5 = lambda s: any(all((a + i, b) in s for i in range(5)) or all((a, b + i) in s for i in range(5)) for a, b in s)
verifie(all(not bloc(p) and not aligne5(p) for p in patrons), "aucun patron n'a de bloc 2×2 ni 5 carrés alignés")
# règle des faces opposées : deux carrés séparés par un seul carré sur une ligne sont opposés
for p in patrons:
    op = fig.opposees(sorted(p))
    verifie(len(op) == 6, "chaque face a une opposée")
    for (a, b) in p:
        for d in ((2, 0), (0, 2)):
            q = (a + d[0], b + d[1])
            m = (a + d[0] // 2, b + d[1] // 2)
            if q in p and m in p:
                verifie(op[(a, b)] == q, "règle « séparés par un carré » vérifiée")

# ---------------------------------------------------------------- cours
verifie([fig.est_patron_cube(c) for c, _ in D["cours_patrons_test"]] == [ok_ for _, ok_ in D["cours_patrons_test"]],
        "cours : verdicts des quatre assemblages")
verifie(fig.est_patron_cube(fig.CROIX), "cours : la croix est un patron")
op = D["cours_faces_opposees"]
verifie(op[(1, 0)] == (1, 2) and op[(1, 1)] == (1, 3) and op[(0, 2)] == (2, 2), "cours : faces opposées de la croix")
verifie(2 * 10 + 2 * 6 + 2 * 15 == 62, "cours : aire 62 cm²")
verifie(40 + 2 * 24 + 2 * 15 == 118, "cours : boîte ouverte 118 cm²")
verifie(2 + 6 == 8 and 6 * 2 == 12 and 6 + 6 + 6 == 18, "cours : prisme hexagonal 8 / 12 / 18")
verifie(6 + 8 - 12 == 2 and 5 + 5 - 8 == 2, "cours : relation d'Euler")

# ---------------------------------------------------------------- 3781
e = D["ex3781"]
verifie(e["pave"] == (6, 12, 8) and e["prisme"] == (5, 9, 6) and e["pyramide"] == (5, 8, 5), "3781 : décomptes")
verifie(all(f_ + s - a == 2 for (f_, a, s) in e.values()), "3781 : Euler")
verifie(7 + 10 - 15 == 2, "3781 : prisme pentagonal")

# ---------------------------------------------------------------- 3786
verifie(D["ex3786"] == [True, True, False, True, False, False], "3786 : verdicts 1, 2, 4 oui")
n86 = fig.NETS86
verifie(bloc(n86[2]) and aligne5(n86[4]) and not bloc(n86[5]) and not aligne5(n86[5]), "3786 : défauts des figures 3, 5, 6")

# ---------------------------------------------------------------- 3797
op = D["ex3797"]["op"]
de = {(1, 2): 1, (0, 2): 2, (1, 3): 3}
for c, v in list(de.items()):
    de[op[c]] = 7 - v
verifie(sorted(de.values()) == [1, 2, 3, 4, 5, 6], "3797 : six nombres différents")
verifie(de[(1, 0)] == 6 and de[(2, 2)] == 5 and de[(1, 1)] == 4, "3797 : 6 en bas, 5 à droite, 4 sous le 1")

# ---------------------------------------------------------------- 3788, 3790
L, h, p = D["ex3788"]
verifie((L, h, p) == (4.0, 3.0, 2.0) and 2 * (L * h + p * h + L * p) == 52, "3788 : aire 52")
verifie(p + L + p + L == 12, "3788 : bande de 12 cm")
e = D["ex3790"]
verifie(e["p"] - e["faux"] == 0.5 and 2 * (6 * 2 + 4 * 2 + 6 * 4) == 88, "3790 : erreur 0,5 cm ; aire 88")

# ---------------------------------------------------------------- 3787
g = sorted(D["ex3787"]["groupes"])
verifie(g == sorted([["A", "B", "H"], ["C", "D", "G"], ["E", "F"], ["K", "L"]]), "3787 : sommets qui se rejoignent")
co = fig.coins_plies(fig.NET87)
verifie(len(set(co.values())) == 8, "3787 : 8 sommets du cube")
verifie(fig.opposees(fig.NET87)[(1, 2)] == (1, 0), "3787 : face opposée au carré central")

# ---------------------------------------------------------------- 3794
verifie((18 - 8, 14 - 8) == (10, 6), "3794 : 10 × 6")
verifie(10 * 6 + 2 * 40 + 2 * 24 == 188 == 18 * 14 - 4 * 16, "3794 : 188 cm² de deux façons")
verifie(10 * 6 * 4 == 240 and 12 * 8 * 3 == 288 and 14 * 10 * 2 == 280, "3794 : volumes")

# ---------------------------------------------------------------- 3799
verifie(D["ex3799"] == {0: 1, 1: 6, 2: 12, 3: 8}, "3799 : 8, 12, 6, 1")

# ---------------------------------------------------------------- 3800
L, h, p = D["ex3800"]
verifie(2 * (L * h + p * h + L * p) == 1300, "3800 : aire 1 300")
verifie(p + L + p + L == 70 and p + h + p == 40, "3800 : patron 70 × 40")
verifie(70 * 50 - 1300 == 2200 and L * p * h == 3000, "3800 : reste 2 200 ; volume 3 000")

# ---------------------------------------------------------------- textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
attendus = ["3780", "3781", "3786", "3797", "3788", "3790", "3787", "3794", "3799", "3800"]
verifie(ids == attendus, "Id dans l'ordre prévu")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "aucune mention du brevet")
types = re.findall(r"^=== (\w+)", ex, re.M)
verifie(set(types) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types autorisés")
for t in ("52", "88", "188", "240", "288", "1\\,300", "2\\,200", "3\\,000", "27"):
    verifie(t in ex, "texte : " + t)

print(f"verif_146 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
