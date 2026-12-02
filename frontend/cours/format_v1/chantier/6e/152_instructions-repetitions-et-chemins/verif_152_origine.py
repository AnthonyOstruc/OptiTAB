# -*- coding: utf-8 -*-
"""Vérifications de la notion 152 (6e : Instructions, répétitions et chemins).

Les scripts Scratch sont exécutés par scratch.executer ; les chemins sont recalculés.

    python verif_152.py
"""
import importlib.util
import os
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
os.chdir(ICI / "figures")
spec = importlib.util.spec_from_file_location("fig152", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES
ex_ = fig.executer
S = fig.SCRIPTS

ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def fin(cle):
    lu = ex_(S[cle]).lutins["lutin"]
    return round(lu.x, 6), round(lu.y, 6), round(lu.direction, 6) % 360, lu.segments


def longueur(segs):
    return sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in segs)


# cours
verifie(ex_(S["cours_calcul"], entrees=[5]).dits == [25], "cours : programme de calcul (5 → 25)")
a, b = fin("cours_sequence"), fin("cours_repeter")
verifie(a[:3] == b[:3] == (0, 0, 90) and sorted(a[3]) == sorted(b[3]), "cours : séquence et répétition tracent le même carré")
t = fin("cours_triangle")
verifie(t[:2] == (0, 0), "cours : triangle équilatéral (tourner de 120) revient au départ")
verifie(fig.marcher("↑↑→→→→→↑")[-1] == (5, 3) and not set(fig.marcher("↑↑→→→→→↑")) & {(2, 0), (2, 1)}, "cours : chemin")

# 3611
p = fig.marcher(D["CODE11"])
verifie(p[-1] == (6, 1) and not set(p) & set(D["OBST11"]) and len(D["CODE11"]) == 11, "3611 : chemin de 11 instructions")
# plus court chemin (parcours en largeur)
from collections import deque


def plus_court(nx, ny, d, a, obst):
    vu = {d: 0}
    q = deque([d])
    while q:
        c = q.popleft()
        for dx, dy in fig.DIR.values():
            n = (c[0] + dx, c[1] + dy)
            if 0 <= n[0] < nx and 0 <= n[1] < ny and n not in obst and n not in vu:
                vu[n] = vu[c] + 1
                q.append(n)
    return vu.get(a)


verifie(plus_court(7, 5, (0, 0), (6, 1), set(D["OBST11"])) == 11, "3611 : 11 est le minimum")
# 3609
verifie(D["3609"] == {5: [19], 0: [4], 2.5: [11.5], 9: [31]}, "3609 : sorties")
# 3613
x, y, o, segs = fin("3613")
verifie((x, y) == (20, 10) and o == 270 and longueur(segs) == 150, "3613 : arrivée (20 ; 10), regard à gauche, 150 pas")
# 3615 et rectangle
x, y, o, segs = fin("3615")
verifie((x, y, o) == (0, 0, 90) and longueur(segs) == 200, "3615 : carré de 200 pas, retour au départ")
x, y, o, segs = fin("3622")
verifie((x, y, o) == (0, 0, 90) and longueur(segs) == 240, "3615 q5 : rectangle 80 × 40")
# 3616
x, y, o, segs = fin("3616")
verifie((x, y) == (20, 60) and o == 180 and len(segs) == 3, "3616 : carré ouvert, (20 ; 60), regard vers le bas")
x, y, o, segs = fin("3616_corr")
verifie((x, y, o) == (20, 20, 90) and len(segs) == 4, "3616 : correction")
# 3612
verifie(D["3612"] == [30] and 7 * 4 == 28 and 5 * 20 == 100, "3612")
# 3617
x, y, o, segs = fin("3617")
verifie((x, y, o) == (80, 80, 90) and longueur(segs) == 160, "3617 : (80 ; 80), 160 pas")
# 3623
p = fig.marcher(D["CODE23"])
verifie(p[-1] == (8, 4) and D["3623_bloque"] == (6, 2) and p.index((6, 2)) == 8, "3623 : Sami bloqué au 3e tour, 2e flèche")
p2 = fig.marcher(D["CODE23B"])
verifie(p2[-1] == (8, 4) and not set(p2) & set(D["OBST23"]) and len(D["CODE23B"]) == 12, "3623 : programme corrigé")
# 3628
x, y, o, segs = fin("3628")
verifie((x, y, o) == (120, 0, 90) and longueur(segs) == 480 and len(segs) == 15, "3628 : 3 carrés, 480 pas, (120 ; 0)")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [z for z in ex.split("\n===\n") if "Énoncé:" in z]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3608", "3611", "3609", "3613", "3615", "3616", "3612", "3617", "3623", "3628"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "pas de brevet")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_152 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
