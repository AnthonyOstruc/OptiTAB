# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_338.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : détours, corrections et vérifications recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig338", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_argent"] == 45 + 19 and T["cours_tr_centaine"] == 495 + 8 and T["cours_tr_millier"] == 2996 + 9, "cours : ajouts")
C.ok(T["cours_tr_retrait8"] == 732 - 18 and T["cours_tr_retrait39"] == 5020 - 39 and T["cours_tr_verifier"] == 5020, "cours : retraits")
C.ok(T["cours_tr_famille"] == {8: -2, 9: -1}, "cours : deux familles")
C.ok(T["4653_q3"] == 37 + 19, "4653")
C.ok(T["4654_q3"] == (3238, 3234, 4) and 3206 + 28 == 3234, "4654")
C.ok(T["4655_q3"] == 9960 + 39, "4655")
C.ok(T["4656_q1"] == 3207 - 19 and T["4656_q3"] == 4001, "4656")
C.ok(T["4657_q3"] == 3420, "4657")
C.ok(T["4658_q3"] == (29, 29), "4658")
C.ok(T["4659_q3"] == 3487 + 38, "4659")
C.ok(T["4660_q3"] == (2585, 2584), "4660")
C.ok(T["4661_q1"] == (1419, 31) and T["4661_q3"] == (2, 1450) and 1450 - 29 == 1421, "4661")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
