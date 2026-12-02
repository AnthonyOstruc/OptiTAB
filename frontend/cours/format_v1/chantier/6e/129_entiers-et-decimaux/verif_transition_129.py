# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_129.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py, nombres exacts en fractions). verif_129_origine.py contrôle déjà les
# réponses, les nombres en lettres et les figures d'origine.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig129", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_lettres"] == ["4", "207", "350", "018"] and T["3167_q2"] == ["6", "052", "708", "300"], "classes lues")
C.ok(T["cours_dixiemes"] == (F(1, 10), F(1, 100)) and T["cours_058"] == 58 and T["cours_pourcent"] == F(7, 100),
     "cours : 1/10, 1/100, 58 carrés, 7 %")
C.ok(T["cours_zeros"] == (True, F(61, 20)), "cours : 3,5 = 3,50 = 3,500 ; 3,05 = 61/20")
C.ok(T["3172_enonce"] == F(17, 5) and T["3173_enonce"] == (1250, 2075, 308) and T["3174_enonce"] == 30.0,
     "énoncés : 3,4 ; quantités ; Neptune 30 fois plus loin que la Terre")
C.ok(T["3167_q3"] == (40605, 3200000, 9018000700) and T["3167_q4"] == (70080, 200000000), "3167 : en chiffres")
C.ok(T["3170_q1"] == (F(1, 10), F(1, 100), F(1, 10)) and T["3170_q4"] == F(145, 100), "3170 : parts, 1,45")
C.ok(T["3169_q1"] == F(2305, 100) and T["3169_q3"] is True, "3169 : 23,05 ; 0,5 = 5/10 = 50/100")
C.ok(T["3168_q3"] == (F(4, 100), F(8, 1000)) and T["3168_q5"] == (F(5207, 100), F(4309, 1000)), "3168 : valeurs, 52,07, 4,309")
C.ok(T["3171_q2"] == (8, 528, 5283) and T["3171_q3"] == (62, 625), "3171 : nombres de dixièmes et de centièmes")
C.ok(T["3172_q5"] == F(35, 100) and T["3177_q4"] == F(326, 100), "3172 : 35 % ; 3177 : 3,26")
C.ok(T["3173_q1"] == (1250, 2075, 308) and T["3173_q4"] == (330, 800) and T["3173_q5"] == (750, F(3, 4)),
     "3173 : conversions")
C.ok(T["3174_q2"] == (4000, 4 * 10 ** 9) and T["3174_q4"] == (2450000, 2450), "3174 : 4 000 millions ; boîtes, cartons")
C.ok(T["3181_q7"] == 340 and T["3181_q8"] == (0, 8), "3181 : 340 centièmes ; 0 contre 8 centièmes")
C.fin()
