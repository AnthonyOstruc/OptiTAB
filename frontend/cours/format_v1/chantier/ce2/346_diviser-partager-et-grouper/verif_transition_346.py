# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_346.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : parts, groupes, restes et centimes recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig346", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_partage36"] == (9, 0) and T["cours_tr_groupes20"] == (4, 0), "cours : divisions exactes")
C.ok(T["cours_tr_reste23"] == (4, 3) and 3 < 5 and T["cours_tr_centimes"] == (200, 0), "cours : reste et centimes")
C.ok(T["4725_q1"] == (8, 6) and T["4726_q1"] == (7, 9, 8), "4725 et 4726")
C.ok(T["4729_q2"] == (1, 4) and 1 < 4, "4729 : reste plus petit que les parts")
C.ok(T["4730_q3"] == (40, 5), "4730 : emplacements vides")
C.ok(T["4731_q2"] == (5, 1), "4731 : il manque une perle")
C.ok(T["4732_q1"] == 960 and T["4732_q2"] == (320, 0), "4732 : centimes")
C.ok(T["4733_q2"] == (7, 5, 2) and 6 * 5 + 7 == 37, "4733")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
