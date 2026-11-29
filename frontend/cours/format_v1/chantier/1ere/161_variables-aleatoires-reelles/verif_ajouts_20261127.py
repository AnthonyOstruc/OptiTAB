# -*- coding: utf-8 -*-
"""Valeurs écrites le 27/11 (couverture du programme 2026) : exercice 4935, question 6 (simulation au tableur) et
remarque « fréquence des lettres » du cours. La formule SI emboîtée est rejouée sur les 10 tirages possibles."""
import math
import random
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_162.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def gain(t):            # règle du jeu de 4935
    return 4 if t in (1, 2) else 1 if t in (3, 4, 5) else -1


def si_bonne(a):        # =SI(A1<=2;4;SI(A1<=5;1;-1))
    return 4 if a <= 2 else (1 if a <= 5 else -1)


def si_fausse(a):       # =SI(A1<=5;1;SI(A1<=2;4;-1)) (erreur fréquente)
    return 1 if a <= 5 else (4 if a <= 2 else -1)


ok(all(si_bonne(t) == gain(t) for t in range(1, 11)), "formule SI juste pour les 10 tirages")
ok(si_fausse(1) == 1 != gain(1) and si_fausse(2) == 1 != gain(2) and "Tester d’abord `A1<=5`" in EXOS, "erreur fréquente : 1 et 2 donnent 1 au lieu de 4")
E = sum(gain(t) for t in range(1, 11)) / 10
V = sum(gain(t) ** 2 for t in range(1, 11)) / 10 - E ** 2
s = math.sqrt(V)
ok(abs(E - 0.6) < 1e-12 and abs(V - 3.64) < 1e-12, "E = 0,6 et V = 3,64")
b = 2 * s / math.sqrt(1000)
ok(round(b, 2) == 0.12 and round(E - b, 2) == 0.48 and round(E + b, 2) == 0.72, f"2σ/√1000 = {b}")
# figure : gains écrits pour les tirages 7, 2, 4, 10 et 3
ok([gain(t) for t in (7, 2, 4, 10, 3)] == [-1, 4, 1, -1, 1], "figure : colonne B")
ok('gains = ["-1", "4", "1", "-1", r"$\\vdots$", "1"]' in FIG and 'tirages = ["$7$", "$2$", "$4$", "$10$"' in FIG, "figure : valeurs")
# une simulation de 1 000 parties tombe le plus souvent dans [0,48 ; 0,72] (≈ 95 %)
r = random.Random(27)
dedans = sum(1 for _ in range(400) if abs(sum(gain(r.randint(1, 10)) for _ in range(1000)) / 1000 - 0.6) <= b)
ok(dedans / 400 > 0.9, f"fluctuation : {dedans}/400 dans l’intervalle")
ok(0.48 <= 0.61 <= 0.72, "figure : D1 = 0,61 plausible")
ok("## Question 6 : Simulation au tableur" in EXOS and EXOS.count("`=SI(A1<=2;4;SI(A1<=5;1;-1))`") == 1
   and "```texte\n=SI(A1<=2;4;SI(A1<=5;1;-1))\n```" in EXOS, "4935 Q6")
ok("::: remarque Autre exemple d’algorithme : la fréquence des lettres d’un texte" in COURS, "cours : fréquence des lettres")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
