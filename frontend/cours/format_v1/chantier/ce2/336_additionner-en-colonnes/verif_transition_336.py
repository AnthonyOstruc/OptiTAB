# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_336.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : sommes, estimations et sauts recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig336", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_termes"] == 3559 and T["cours_tr_zeros"] == 5075, "cours : sommes")
C.ok(T["cours_tr_estimer"] == (4300, 4243) and abs(4300 - 4243) < 100, "cours : estimation proche")
C.ok(T["cours_tr_mental"] == [3999, 4000] and T["cours_tr_sens"] == "UDCM", "cours : de tête et sens")
C.ok(T["4635_q3"] == 3559 + 10, "4635 : dix de plus")
C.ok(T["4636_q1"] == 6200 and T["4636_q3"] == 6225 == 3678 + 2547, "4636")
C.ok(T["4637_q1"] == [" ", "8", "7", "5"] and T["4637_q3"] == (4806, 4881, 4906), "4637")
C.ok(T["4638_q3"] == 3524 and 3524 + 276 == 1485 + 276 + 2039, "4638")
C.ok(T["4639_q2"] == "9000", "4639")
C.ok(T["4640_q1"] == (8000, 5500) and T["4640_q3"] == (5100, 5103), "4640")
C.ok(T["4641_q1"] == 4253 and 4253 + 747 == 5000, "4641")
C.ok(T["4642_q1"] == 5700 and T["4642_q3"] == (5600, 100), "4642")
C.ok(T["4643_q3"] == [3486, 3536, 3543] and 3486 + 57 == 3543, "4643")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
