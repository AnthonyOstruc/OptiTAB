# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_274.py : structure (module commun) et grandeurs
# des figures ajoutées (TRX de figures_transition.py, mesurées sur les coordonnées dessinées). verif_274_origine.py
# recalcule déjà chaque résultat du cours, de la fiche et des exercices.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig274", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["2980_q1"] == ["oui", "non", "aplati", "oui"] and T["2980_q5"] == [9], "2980 : triplets et troisième côté")
C.ok(T["2984_q5"] == [60.0, 60.0, 60.0] and T["2984_q6"] == (180, 185, 150), "2984 : équilatéral et cas impossibles")
C.ok(T["2978_q6"] == (100.0, 85.0, 185), "2978 : angles dessinés 100° et 85°")
C.ok(T["2991_q3"] == (5.0, 5.6, 14.0), "2991 : AC = 5, BK = 5,6 mesurés, aire 14")
C.ok(T["2987_q6"] is True, "2987 : EF = EG dessinés")
C.ok(T["2998_q4"] == (68.0, 56.0, 124.0) and 68 + 56 == 124, "2998 : angles dessinés")
C.ok(T["2998_q56"] == (120, 45.0, 135), "2998 : équilatéral et rectangle en A")
C.ok(T["2996_q6"] == (True, 6.75), "2996 : BO = OC et aires")
C.fin()
