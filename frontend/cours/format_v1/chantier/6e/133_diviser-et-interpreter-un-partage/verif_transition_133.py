# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_133.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : divisions euclidiennes et quotients recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig133", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_encadrement"] == (4, 5), "cours : 29 = 6 × 4 + 5")
C.ok(T["cours_criteres"] == ([0, 2, 4, 6, 8], [0, 5], [0]), "cours : critères par 2, 5, 10")
C.ok(T["cours_reste_unite"] == (4.17, True), "cours : 25/6 ≈ 4,17 (au-delà de 4,165)")
C.ok(T["3251_enonce"] == 4 and T["3256_enonce"] == 3 and T["3258_enonce"] == 9 and T["3260_enonce"] == 12,
     "énoncés 3251, 3256, 3258, 3260")
C.ok(T["3262_enonce"] == 5 and T["3261_enonce"] == 8 and T["3267_enonce"] == 232 and T["3268_enonce"] == 3
     and T["3271_enonce"] == 400, "énoncés 3262, 3261, 3267, 3268, 3271")
C.ok(T["3253_q4"] == (47, True, (7, 5)), "3253 : 6 × 6 + 11 = 47, 11 ≥ 6")
C.ok(T["3256_q3"] == (172, 1432), "3256 : 7 × 24 + 4 = 172 ; 7 × 204 + 4 = 1 432")
C.ok(T["3258_q4"] == (120, 40), "3258 : 7 000 = 58 × 120 + 40")
C.ok(T["3260_q4"] == (8, 20), "3260 : 500 = 60 × 8 + 20")
C.ok(T["3262_q4"] == [(2, 18), (3, 12), (4, 9), (6, 6), (9, 4)], "3262 : équipes de 36")
C.ok(T["3261_q1"] == ((5, 3), 5.75), "3261 : 23 = 4 × 5 + 3 ; 23 ÷ 4 = 5,75")
C.ok(T["3267_q3"] == (23, 7), "3267 : 214 = 9 × 23 + 7")
C.ok(T["3268_q2"] == [140] and T["3268_q4"] == ((13, 2), 10), "3268 : 140 ; 158 = 12 × 13 + 2, manque 10")
C.ok(T["3271_q2"] == (52, 4) and T["3271_q5"] == [(3, 15), (5, 9)], "3271 : 420 = 8 × 52 + 4 ; équipes de 45")
C.fin()
