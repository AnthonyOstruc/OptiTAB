# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_349.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : résultats intermédiaires et finaux recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig349", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_tables"] == [3 * 8, 2 * 5, 3 * 8 + 2 * 5] == [24, 10, 34], "cours : chaises")
C.ok(T["cours_tr_partage"] == [18, 6] and 2 * 9 == 18 and 18 // 3 == 6 and 3 * 6 == 18, "cours : billes")
C.ok(T["cours_tr_monnaie"] == [16, 4] and 16 + 4 == 20, "cours : monnaie")
C.ok(T["cours_tr_kit"] == [7, 35] and 5 * 4 + 5 * 3 == 35, "cours : colliers")
C.ok(T["4752_q2"] == [30, 16] and 30 + 16 == 46 and 46 + 3 * 8 == 70, "4752")
C.ok(T["4753_q2"] == [48] and 50 - 48 == 2 and 50 - 4 * 9 == 14, "4753")
C.ok(T["4754_q2"] == [36] and 36 // 4 == 9 and 5 * 12 // 6 == 10, "4754")
C.ok(T["4755_q2"] == [175] and 175 + 18 == 193 and 6 * 25 + 14 == 164, "4755")
C.ok(T["4756_q2"] == [36, 48] and 48 // 6 == 8 and (5 * 8 + 2) // 7 == 6, "4756")
C.ok(T["4757_q1"] == [9] and 5 * 9 == 45 == 5 * 6 + 5 * 3 and 6 * (4 + 2) == 36, "4757")
C.ok(T["4758_q2"] == [24, 27] and 30 - 27 == 3 and 30 - (3 * 7 + 2) == 7, "4758")
C.ok(T["4759_q2"] == [9] and 9 + 3 == 12 and 56 // 7 + 4 == 12, "4759")
C.ok(T["4760_q2"] == [42, 36] and 36 // 4 == 9 and (30 + 15 - 5) // 8 == 5, "4760")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
