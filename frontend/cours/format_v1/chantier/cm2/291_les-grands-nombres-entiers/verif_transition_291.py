# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_291.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : classes, milliers entiers, encadrements, compléments, rangement).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig291", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_lettres"] == (403, 20, 7) and 403 * 10**6 + 20 * 1000 + 7 == 403_020_007, "cours : 403 | 020 | 007")
C.ok(T["cours_cacher"] == (24_306, 81) and 24_306 * 1000 + 81 == 24_306_081, "cours : 24 306 milliers et 81 unités")
C.ok(T["cours_valeur_555"] == (5, 5_000, 500_000_000), "cours : valeurs des 5 de 555 555 555")
C.ok(T["cours_zeros"] == (9_000_052, 9_052) and 9_000_052 != 9_052, "cours : 9 000 052 et non 9 052")
C.ok(T["3846_enonce"] == 5 and T["3854_enonce"] == 7_802_540, "énoncés : cinq nombres A à E ; N = 7 802 540")
C.ok(T["3843_q2"] == [(206, 45, 18), (80, 0, 200)], "3843 : classes de 206 045 018 et 80 000 200")
C.ok(T["3844_q3"] == (406_072, 18), "3844 : 406 072 milliers et 18 unités")
C.ok(T["3845_q1"] == (12, 345, 6), "3845 : classes 12 | 345 | 006")
C.ok(T["3846_q1"] == (7, 8, True), "3846 : 7 chiffres contre 8")
C.ok(T["3854_q1"] == (7_000_000, 8_000_000) and 7_000_000 < 7_802_540 < 8_000_000, "3854 : encadrement au million")
C.ok(T["3856_q2"] == 650 and 2_507_350 + 650 == 2_508_000, "3856 : il manque 650 brochures")
C.ok(T["3861_q1"] == 500 and 9_999_500 + 500 == 10_000_000, "3861 : il manque 500 visites")
C.ok(T["3860_q1"] == "CABDE", "3860 : C, A, B, D, E")
C.fin()
