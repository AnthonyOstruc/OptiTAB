# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_293.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig293", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_parts"] == (True, True) and Fr(3, 8) < Fr(5, 8) and Fr(1, 6) < Fr(1, 3), "cours : 3/8 < 5/8 et 1/6 < 1/3")
C.ok(T["cours_vie"] == (3, 8, 5, 12), "cours : 3/8 de pizza, 5/12 de tablette")
C.ok(T["3893_enonce"] == (6, 12, 8, 15) and T["3895_enonce"] == 5, "énoncés : unités en sixièmes, douzièmes, huitièmes, quinzièmes ; demi-droite 0 à 5")
C.ok(T["3889_q2"] == (1, 1) and Fr(5, 4) == 1 + Fr(1, 4), "3889 : 5/4 = 1 + 1/4")
C.ok(T["3893_q1"] == ((4, 5), (4, 11)) and Fr(29, 6) == 4 + Fr(5, 6) and Fr(59, 12) == 4 + Fr(11, 12), "3893 : 29/6 et 59/12")
C.ok(T["3893_q3"] == (3, 3) and Fr(18, 6) == 3, "3893 : 18/6 = 3 = 2 + 6/6")
C.ok(T["3895_q1"] == (True, 16, 24) and 2 < Fr(23, 8) < 3, "3895 : 2 < 23/8 < 3")
C.ok(T["3895_q3"] == 3 and Fr(36, 12) == 3, "3895 : 36/12 = 3")
C.ok(T["3903_q1"] == Fr(1, 8), "3903 : 1/8 km entre deux balises")
for k in ("tr3893_enonce", "tr3895_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
