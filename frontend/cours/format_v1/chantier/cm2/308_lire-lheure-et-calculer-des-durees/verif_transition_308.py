# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_308.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : heures et durées recalculées en secondes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig308", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

s = FIG.sec
C.ok(T["cours_secondes"] == (60, 3600), "cours : 1 min = 60 s, 1 h = 3 600 s")
C.ok(T["cours_numerique"] == s(14, 5, 30), "cours : affichage 14:05:30")
C.ok(T["cours_regrouper"] == ((1, 30, 0), (0, 1, 15)), "cours : 90 min = 1 h 30 min, 75 s = 1 min 15 s")
C.ok(T["cours_demi_quart"] == (15, 30, 45), "cours : quart, demie, trois quarts")
C.ok(T["4201_q3"] == (20, 20, 15), "4201 : 20:20:15 le soir")
C.ok(T["4200_q2"] == 51 and T["4200_q3"] == (85, 5100) and 24 * 3600 == 86400, "4200 : 51 h, 85 min, 5 100 s, 86 400 s")
C.ok(T["4208_q1"] == 93.0 and 6 * 15 < 93 < 6 * 16, "4208 : grande aiguille entre 15 et 16 min")
C.ok(T["4207_q3"] == (120, 2), "4207 : écart B − D de 120 s")
C.ok(T["4209_q3"] == (2, 34, 39) and FIG.hms(s(8, 47, 36) + s(2, 34, 39)) == (11, 22, 15), "4209 : 2 h 34 min 39 s, contrôle en avançant")
C.ok(T["4219_q1"] == (15, 34, 35) and FIG.hms(s(15, 34, 35) - s(m=10) - s(m=20, s=40)) == (15, 3, 55), "4219 : début et départ")
C.ok(FIG.hms(s(15, 3, 55) - s(m=5)) == (14, 58, 55), "4219 : départ 5 min plus tôt")
C.ok(T["4217_q1"] == 75 and FIG.hms(s(22, 50) + s(2, 30) - s(24)) == (1, 20, 0), "4217 : 1 h 15 min, puis mercredi 1 h 20")
C.ok(T["4214_q1"] == (0, 44, 15) and T["4214_q3"] == (9, 57, 5), "4214 : 44 min 15 s, fin 9 h 57 min 05 s")
C.ok(FIG.hms(s(m=50) - s(m=44, s=15) - s(m=3, s=30)) == (0, 2, 15), "4214 : il reste 2 min 15 s avec la pause")
C.ok(FIG.hms(s(12, 35) + s(1, 35) - s(8, 45)) == (5, 25, 0) and 95 + 95 == 190, "4218 : 5 h 25 min ; 3 h 10 min de car")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
