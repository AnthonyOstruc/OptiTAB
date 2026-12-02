# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_347.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : données, inconnues et calculs recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig347", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_partie"] == 880 and T["cours_tr_tout"] == 1200, "cours : tout et partie")
C.ok(T["cours_tr_ecart"] == 170 and T["cours_tr_petite"] == 250, "cours : comparaisons")
C.ok(T["4734_q2"] == 2121 and T["4735_q2"] == (3175, 1825) and 3175 > 2500, "4734 et 4735")
C.ok(T["4736_q1"] == 724 and T["4736_q3"] == (3524, 3480) and 3524 > 3480, "4736")
C.ok(T["4737_q2"] == 1655 and T["4738_q3"] == 457, "4737 et 4738")
C.ok(T["4739_q3"] == 1680 and T["4740_q3"] == 1250, "4739 et 4740")
C.ok(T["4741_q1"] == (840, 125) and 840 + 125 == 965, "4741 : prix en centimes")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
