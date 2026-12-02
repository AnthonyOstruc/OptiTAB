# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_312.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : valeurs des chiffres, regroupements et comparaisons recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig312", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_zero"] == (6, 3) and T["cours_valeur"] == (7, 257), "cours : 60 300 et 25 734")
C.ok(T["cours_lettres"] == (240, 300) and T["cours_suivant"] == 40000, "cours : 240 300 ; 39 999 + 1")
C.ok(T["cours_ranger"] is True, "cours : nombres rangés dans l'ordre croissant")
C.ok(T["4287_q2"] == (0, 0) and T["4287_q3"] == (True, True), "4287 : 70 040 ; 402 708 différent de 40 278")
C.ok(T["4288_q3"] == 5587, "4288 : 4 milliers et 15 centaines font 5 587")
C.ok(T["4290_q1"] == (6, 60000) and T["4290_q3"] == (3685, 14), "4290 : 60 000 ; 3 685 centaines et 14")
C.ok(T["4296_q1"] == (True, "4", "0") and T["4296_q3"] is True, "4296 : comparaisons")
C.ok(T["4292_q3"] == (29475, 29475), "4292 : 29 475")
C.ok(T["4295_q3"] == (89998, 90000), "4295 : 89 998 et 90 000")
C.ok(T["4300_q3"] == (24679, 5), "4300 : 024679 vaut 24 679")
C.ok(T["4301_q1"] == (5, 50000) and T["4301_q3"] == (105000, 105400), "4301 : 50 000 ; encadrements")
C.ok(150048 - 99508 == 50540 and 278460 + 540 == 279000, "écarts des corrigés")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
