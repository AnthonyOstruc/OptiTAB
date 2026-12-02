# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_138.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : cubes, étages, faces, arêtes et sommets recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig138", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["c_faces_aretes"] == (6, 12, 8) and T["c_etages"] == [6, 3, 1], "cours : cube 6/12/8 ; étages 6, 3, 1")
C.ok(T["e3545_q3"] == (6, 12, 8) and T["e3545_q5"] == 3, "3545 : pavé 6/12/8 ; 3 arêtes cachées")
C.ok(T["e3546_q3"] == [6, 4, 2], "3546 : étages 6, 4, 2")
C.ok(T["e3547_q2"] == [6, 8, 8] and T["e3547_q5"] == 8, "3547 : 6, 8, 8 cm³ ; 2 × 2 × 2 = 8")
C.ok(T["e3550_q4"] == 9 and T["e3550_q5"] == (6, 9), "3550 : 9 cubes ; 6 carrés vus de face")
C.ok(T["e3562_q2"] == 9, "3562 : B = 9 cubes")
C.ok(T["e3552_q5"] == (108, 120), "3552 : 108 et 120 cm³")
C.ok(T["e3559_q3"] == (8, 192) and T["e3559_q6"] == (2, 2), "3559 : 8 cm³, 192 cm³ ; 8 = 3 × 2 + 2")
C.ok(T["e3560_q2"] == [8, 6, 4, 2] and T["e3560_q5"] == (21, 42), "3560 : étages 8, 6, 4, 2 ; 21 et 42 cubes")
C.ok(T["e3561_q3"] == (3, 2) and T["e3561_q5"] == [8, 4, 8], "3561 : 3 puis 2 cubes ; étages 8, 4, 8")
C.ok(T["e3565_q2"] == (50, 30) and T["e3565_q5"] == 45 and T["e3565_q6"] == 9, "3565 : 50 × 30 ; 45 L ; 9 seaux")
C.fin()
