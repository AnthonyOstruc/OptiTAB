# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_348.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : résultats intermédiaires et finaux recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig348", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_jardin"] == (620, 380) and T["cours_tr_billes"] == (82, 146) == T["cours_tr_milieu"], "cours")
C.ok(T["4743_q2"] == 174 and 146 + 174 == 320, "4743")
C.ok(T["4744_q2"] == 168 and 215 + 168 == 383, "4744")
C.ok(T["4745_q2"] == 3325 and 3325 - 1268 == 2057, "4745")
C.ok(T["4746_q1"] == (313, 87) and T["4746_q2"] == 313 and 313 + 87 == 400, "4746")
C.ok(T["4747_q2"] == 423 and 850 - 423 == 427, "4747")
C.ok(T["4748_q2"] == 143 and 143 - 75 == 68, "4748")
C.ok(T["4749_q2"] == 55 and 90 - 55 == 35, "4749")
C.ok(T["4750_q1"] == (1250, 325) and 1250 - 325 == 925, "4750")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
