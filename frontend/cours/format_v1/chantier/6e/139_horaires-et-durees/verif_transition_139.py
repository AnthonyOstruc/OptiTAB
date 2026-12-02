# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_139.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : horaires, durées et conversions recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig139", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_horaire_duree"] == "1 h 10 min", "cours : de 8 h 15 à 9 h 25, 1 h 10 min")
C.ok(T["cours_reculer"] == ("11 h 45", "2 h 20 min"), "cours : 14 h 05 − 2 h 20 min = 11 h 45")
C.ok(T["cours_addition"] == (1, 16, 25) and 3 + T["cours_addition"][0] == 4,
     "cours : 85 s = 1 min 25 s, 76 min = 1 h 16 min, total 4 h 16 min 25 s")
C.ok(T["cours_410"] == (6, 50) and T["cours_jours"] == (4, 4) and T["cours_secondes"] == (1, 23, 20),
     "cours : 6 h 50 min ; 4 jours 4 h ; 1 h 23 min 20 s")
C.ok(T["3419_enonce"] == 2 and T["3428_enonce"] == 135 and T["3429_enonce"] == [72, 85, 58, 99]
     and T["3432_enonce"] == 5 and T["3426_enonce"] == "1,3" and T["3433_enonce"] == 4
     and T["3436_enonce"] == (FIG.hm(8, 25), FIG.hm(16, 35)) and T["3439_enonce"] == FIG.hm(13, 48),
     "énoncés : données reprises du texte, sans réponse")
C.ok(T["3421_q2"] == 16, "3421 : 4 + 12 = 16")
C.ok(T["3419_q2"] == (60, 60, 24, 7) and T["3419_q4"] == (29, 366), "3419 : unités ; 29 et 366 jours")
C.ok(T["3423_q1"] == "45 min" and T["3423_q4"] == (85, (1, 25)), "3423 : 45 min ; 85 s = 1 min 25 s")
C.ok(T["3428_q1"] == ("22 h 50", "2 h 15 min") and T["3428_q4"] == "14 h 25", "3428 : 22 h 50 ; 14 h 25")
C.ok(T["3429_q1"] == (1, 25) and T["3429_q5"] == (17, 314), "3429 : 85 min = 1 h 25 min ; 314 − 297 = 17 s")
C.ok(T["3432_q4"] == (2, 46, 40) and T["3432_q5"] == (2, 6, 20), "3432 : 2 h 46 min 40 s ; 2 sem. 6 j 20 h")
C.ok(T["3426_q5"] == (84, 85, 90), "3426 : 84 < 85 < 90")
C.ok(T["3433_q3"] == "51 min", "3433 : 51 min")
C.ok(T["3436_q2"] == (6, 25) and T["3436_q4"] == (1430, 130, (2, 10)), "3436 : 6 h 25 min ; écart 2 h 10 min")
C.ok(T["3439_q2"] == ("14 h", True), "3439 : Noé à 14 h, après le 703, avant le 705")
C.fin()
