# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_146.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : faces, arêtes et sommets comptés sur les solides dessinés, patrons pliés,
# aires et volumes recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig146", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_compter"] == (6, 12, 8) and T["cours_prisme_hexa"] == (8, 12, 18), "cours : pavé 6/12/8 ; prisme hexagonal 8/12/18")
C.ok(T["cours_aire_patron"] == 62 and T["cours_boite_ouverte"] == 118, "cours : 62 cm² ; 118 cm²")
C.ok(T["3788_enonce"] == (4, 3, 2), "3788 : données du pavé")
C.ok(T["3780_q2"] == (3, 3) and T["3780_q5"] == (2, 3), "3780 : 3 polyèdres, 3 solides ronds ; 2 triangles et 3 rectangles")
C.ok(T["3781_q3"] == (5, 8, 5) and T["3781_q5"] == (7, 10, 15), "3781 : pyramide 5/8/5 ; prisme pentagonal 7/10/15")
C.ok(T["3786_q1"] == (True, 5) and T["3786_q4"] is False, "3786 : bloc 2 × 2 ; 5 alignés ; figure 6 pas un patron")
C.ok(T["3797_q1"] == (1, 0) and T["3797_q5"] == 1, "3797 : face opposée au 1 ; 1 dessus")
C.ok(T["3788_q1"] == 6 and T["3788_q5"] == 52, "3788 : 6 faces ; 52 cm²")
C.ok(abs(T["3790_q3"] - 0.5) < 1e-9 and T["3790_q5"] == 88, "3790 : il manque 0,5 cm ; 88 cm²")
C.ok(T["3787_q2"] == (True, True) and T["3787_q5"] is True, "3787 : L sur K, E sur F ; [HG] sur [BC]")
C.ok(T["3794_q3"] == (188, 188) and T["3794_q5"] == (288, 240), "3794 : 188 cm² ; 288 et 240 cm³")
C.ok((T["3799_q2"], T["3799_q3"], T["3799_q4"]) == (8, 12, 6), "3799 : 8, 12, 6")
C.ok(T["3800_q2"] == 1300 and T["3800_q4"] == 2200, "3800 : 1 300 et 2 200 cm²")
C.fin()
