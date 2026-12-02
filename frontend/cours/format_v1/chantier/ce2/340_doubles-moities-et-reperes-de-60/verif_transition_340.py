# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_340.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : doubles, moitiés, repères de 25 et de 60 recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig340", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_double16"] == 32 and T["cours_tr_moitie130"] == (50, 15, 65) and T["cours_tr_double450"] == 900, "cours")
C.ok(T["cours_tr_vingtcinq"] == (100, 150) and T["cours_tr_ordre60"] == (60, 60) and T["cours_tr_verifier"] == 130, "cours")
C.ok(T["4671_q2"] == (70, 120, 150) and T["4671_q3"] == (72, 2), "4671")
C.ok(T["4672_q3"] == (150, 150), "4672 : même total, parts différentes")
C.ok(T["4673_q2"] == (400, 100, 500) and T["4673_q3"] == (450, 500), "4673")
C.ok(T["4674_q2"] == (3, 4) and T["4674_q3"] == (50, 25), "4674")
C.ok(T["4675_q1"] == [30, 20, 15, 12, 10] and T["4675_q3"] == (63, 3), "4675")
C.ok(T["4677_q3"] == (150, 50), "4677")
C.ok(T["4678_q3"] == (200, 400), "4678")
C.ok(T["4679_q1"] == 400 and T["4679_q3"] == (False, True, True), "4679")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
