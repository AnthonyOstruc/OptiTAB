# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_350.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : résultats intermédiaires et finaux recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig350", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_choix"] == ("+", "×", "−", "÷"), "cours : quatre opérations")
C.ok(T["cours_tr_ruban"] == [16] and 16 + 4 == 20, "cours : ruban")
C.ok(T["cours_tr_verif"] == [20, 4] and 5 * 4 == 20, "cours : vérification")
C.ok(T["4761_q3"] == [3, 7] and 7 + 3 == 10 and 3 * 7 == 21, "4761")
C.ok(T["4762_q1"] == 4 and 4 * 12 == 48 and 3 * 15 == 45, "4762")
C.ok(T["4763_q1"] == 7 and T["4763_q3"] == [56] and 56 // 7 == 8, "4763")
C.ok(T["4764_q1"] == ("rouge", 6) and T["4764_q3"] == [18] and 18 - 6 == 12, "4764")
C.ok(T["4765_q3"] == [36, 33] and 36 // 3 == 12 and 40 // 4 == 10, "4765")
C.ok(T["4766_q1"] == 4 and 4 * 250 == 1000 == 8 * 125, "4766")
C.ok(T["4767_q3"] == [32] and 32 // 4 == 8 and 45 // 5 == 9, "4767")
C.ok(T["4768_q1"] == [17] != [30] and T["4768_q3"] == [15, 30] and 36 - 12 == 24, "4768")
C.ok(T["4769_q1"] == ("Léo", 8) and 8 + 4 == 12 and 4 * 8 == 32, "4769")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
