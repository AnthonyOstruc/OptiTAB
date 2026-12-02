# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_337.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : différences et additions de contrôle recalculées.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig337", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_termes"] == T["cours_tr_complement"] == 1443 and T["cours_tr_controle"] == 2764, "cours : 2 764 − 1 321")
C.ok(T["cours_tr_estimer"] == (2200, 2235) and T["cours_tr_milliers"] == 2743 and T["cours_tr_aligner"] == 4673, "cours")
C.ok(T["4644_q2"] == 5867, "4644 : contrôle")
C.ok(T["4645_q1"] == 2500 and T["4645_q3"] == 4325, "4645")
C.ok(T["4647_q1"] == (4000, 4514, 5000) and 4000 < 4514 < 5000, "4647 : encadrement")
C.ok(T["4648_q1"] == [" ", "8", "7", "6"] and T["4648_q3"] == 7041, "4648")
C.ok(T["4649_q3"] == 7305 and T["4651_q3"] == 675, "4649 et 4651")
C.ok(T["4652_q3"] == (4002, 1000) and 3324 + 1678 != 4002, "4652 : erreur d'un millier")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
