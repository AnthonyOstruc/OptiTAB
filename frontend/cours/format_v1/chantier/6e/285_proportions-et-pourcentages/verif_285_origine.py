# -*- coding: utf-8 -*-
"""Vérifications de la notion 285 (6e : Proportions et pourcentages) — calculs exacts.

    python verif_285.py
"""
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def pc(t, n):
    return F(t, 100) * n


def prop(a, b):
    return F(a, b) * 100


# cours
verifie(F(35, 100) == F("0.35") and F(20, 100) == F(1, 5) and prop(3, 5) == 60 and F("0.07") * 100 == 7, "cours : écritures")
verifie(pc(40, 10) == 4 and pc(40, 200) == 80, "cours : 40 % de 10 et de 200")
verifie(prop(15, 25) == 60 and prop(10, 40) == 25, "cours : proportions")
verifie((pc(10, 70), pc(50, 36), pc(25, 80), pc(75, 40), pc(20, 45), pc(1, 300)) == (7, 18, 20, 30, 9, 3), "cours : calcul mental")
verifie(pc(30, 60) == 18 and 60 - 18 == 42 == pc(70, 60), "cours : remise")
verifie(pc(4, 125) == 5, "cours : yaourt")
verifie(prop(45, 150) == 30 and prop(28, 80) == 35, "cours : deux écoles")
verifie(prop(20 + 9, 50) == 58 and pc(50, 40) == 20 and pc(90, 10) == 9, "cours : clubs réunis")
verifie(pc(25, 500) == 125 and pc(25, 240) == 60, "cours : théâtre")
verifie(prop(7, 8) == F("87.5") and prop(6, 24) == 25 and round(float(prop(7, 24))) == 29, "cours : division")
verifie(pc(35, 240) == 84 and F("2.4") * 35 == 84, "cours : trois façons")
verifie(pc(30, 60) == 18 and pc(15, 80) == 12, "cours : tableau et contrôle")
verifie(prop(14, 40) == 35 and 40 - 14 == 26 and prop(26, 40) == 65, "cours : billes")
verifie((prop(30, 300), prop(36, 200), prop(40, 500)) == (10, 18, 8), "cours : trois collèges")
verifie(F(60, 100) == F(3, 5) and prop(9, 25) == 36 and prop(90, 200) == 45, "cours : écritures 2")
verifie(pc(15, 70) == F("10.5") and pc(5, 70) == F("3.5") and pc(80, 45) == 36 and pc(85, 400) == 340, "corrigés : ajouts")

# 3315
verifie(prop(2, 5) == 40 and prop(3, 20) == 15 and F("0.08") * 100 == 8 and F("0.6") * 100 == 60, "3315")
verifie(sorted([F(1, 4), F(30, 100), F("0.2"), F(1, 2)]) == [F("0.2"), F(1, 4), F(30, 100), F(1, 2)], "3315 : rangement")
# 3320
verifie((pc(10, 90), pc(50, 46), pc(25, 60), pc(75, 120), pc(20, 35), pc(30, 70), pc(1, 500), pc(5, 500), pc(15, 600))
        == (9, 23, 15, 90, 7, 21, 5, 25, 90), "3320")
# 3317
verifie((prop(12, 25), prop(9, 20), prop(3, 4), prop(7, 50), prop(18, 30)) == (48, 45, 75, 14, 60), "3317")
# 3314
e = {"voiture": 90, "bus": 50, "vélo": 30, "à pied": 30}
verifie(sum(e.values()) == 200 and [prop(v, 200) for v in e.values()] == [45, 25, 15, 15] and 100 - 45 == 55, "3314")
# 3322
verifie((prop(18, 40), prop(14, 28), prop(33, 60)) == (45, 50, 55), "3322")
# 3327
verifie(80 - pc(30, 80) == 56 and prop(15, 60) == 25 and 45 - pc(20, 45) == 36 and prop(120 - 90, 120) == 25, "3327")
# 3321
verifie((pc(35, 600), pc(40, 30), pc(12, 250), pc(5, 18)) == (210, 12, 30, F("0.9")), "3321")
# 3333
parts = [35, 20, 15, 10]
verifie(100 - sum(parts) == 20 and [pc(t, 2000) for t in parts + [20]] == [700, 400, 300, 200, 400], "3333 : budget")
verifie(400 - pc(15, 400) == 340 and 200 < 340 < 400, "3333 : téléviseur")
# 3323
verifie(prop(15, 20) == 75 and prop(18, 30) == 60 and prop(33, 50) == 66 and F(75 + 60, 2) == F("67.5"), "3323")
# 3324
verifie(100 - 35 - 20 - 15 == 30 and [pc(t, 400) for t in (35, 20, 15, 30)] == [140, 80, 60, 120], "3324 : masses")
verifie(prop(160, 500) == 32 and 120 - pc(25, 120) == 90, "3324 : novembre et objectif")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3315", "3320", "3317", "3314", "3322", "3327", "3321", "3333", "3323", "3324"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "pas de brevet")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_285 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
