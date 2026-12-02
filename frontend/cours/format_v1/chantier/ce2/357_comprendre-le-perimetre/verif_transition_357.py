# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_357.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : périmètres recalculés indépendamment.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig357", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)


def rect(a, b):
    return 2 * (a + b)


C.ok(T["cours_tr_carre"] == 4 * 8 and T["cours_tr_triangle"] == 8 + 7 + 6 and T["cours_tr_terrain"] == rect(15, 10), "cours : périmètres")
C.ok(T["cours_tr_meme"] == (rect(9, 3), 4 * 6) and rect(9, 3) == 4 * 6, "cours : même périmètre")
C.ok(T["cours_tr_oubli"] == (13, rect(9, 4)) and T["cours_tr_depart"] == (26, 26), "cours : tour complet")
C.ok(T["4824_q1"] == (6, 3) and rect(6, 3) == 18 and rect(8, 3) - rect(6, 3) == 4, "4824")
C.ok(T["4825_q1"] == (4, 5, 6) and T["4825_q3"] == 2 * (4 + 5 + 6) and 3 * 5 == 15, "4825")
C.ok(T["4826_q1"] == 7 and 4 * 7 == 28 and 4 * 9 == 36, "4826")
C.ok(T["4827_q3"] == "même périmètre" and rect(5, 1) == 4 * 3 == 12, "4827")
C.ok(T["4828_q1"] == 80 and T["4828_q3"] == 21 and rect(80, 25) == 210 and rect(60, 15) == 150, "4828")
C.ok(T["4829_q1"] == rect(6, 4) == 20 and T["4829_q3"] == (20, 20) and rect(8, 2) == 20, "4829")
C.ok(T["4830_q1"] == rect(12, 8) and T["4830_q3"] == 40 and rect(12, 8) - 3 == 37, "4830")
C.ok(T["4831_q1"] == 16 and T["4831_q2"] == rect(5, 3) == rect(6, 2) == 16, "4831")
C.ok(T["4832_q1"] == 7 and T["4832_q3"] == (14, 14) and rect(6, 4) == 20, "4832")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
