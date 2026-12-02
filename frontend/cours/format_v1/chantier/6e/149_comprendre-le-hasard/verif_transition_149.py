# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_149.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : issues comptées, probabilités, fréquences et compositions recalculées).
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig149", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_favorables"] == (3, 8) and T["cours_contraire"] == (3, 5), "cours : 3 rouges sur 8 ; 3/8 + 5/8")
C.ok(T["cours_ecritures"] == (25, 0.25) and T["cours_memoire"] == 0.5, "cours : 25 cases sur 100 ; toujours 1/2")
C.ok(T["3588_enonce"] == 6 and T["3590_enonce"] == 6 and T["3594_enonce"] == 20 and T["3597_enonce"] == 2,
     "énoncés : 6 faces, 20 cartes, pile et face")
C.ok(T["3596_enonce"] == ((3, 5), (5, 8), (6, 10)) and T["3602_enonce"] == (2, 3, 1), "énoncés : sacs A, B, C ; faces de Lina, Tom, relance")
C.ok(T["3588_q2"] == (0, 6) and T["3588_q3"] == (1, 3, 5) and T["3588_q5"] == (1, 5), "3588 : 0 et 6 faces ; 1, 3, 5 ; 1 + 5")
C.ok(T["3589_q2"] == (3, 10) and T["3589_q5"] == 100, "3589 : 3 sur 10 ; 30 + 20 + 50 = 100 %")
C.ok(T["3590_q3"] == (2, 6) and T["3590_q4"] == (5, 2), "3590 : 5 et 6 ; au moins 2 (5 faces), au plus 2 (2 faces)")
C.ok(T["3591_q1"] == (3, 8) and T["3591_q5"] == (5, 8), "3591 : 3/8 rouges ; 5/8 pas bleu")
C.ok(T["3599_q4"] == 20 and T["3599_q5"] == 120, "3599 : environ 20 ; 120°")
C.ok(T["3596_q4"] is True and T["3596_q5"] == (0.6, 0.625, 0.67) and Fr(4, 6) > Fr(5, 8), "3596 : 3/5 = 6/10 ; 4/6 > 5/8")
C.ok(T["3594_q1"] == 4 and T["3594_q4"] == 11, "3594 : 4 multiples de 5 ; 11 cartes à deux chiffres")
C.ok(T["3597_q3"] == 7 and T["3597_q5"] == (497, 0.003), "3597 : 7 pile sur 10 ; 0,497 à 0,003 de 0,5")
C.ok(T["3602_q3"] == (3, 3) and T["3602_q4"] == (3, 6, True), "3602 : 3 faces chacun ; toujours 3 sur 6")
C.ok(T["3600_q1"] == (4, 20, 5) and T["3600_q3"] == (40, 0.215) and T["3600_q5"] == 0.24
     and Fr(1, 5) < Fr(5, 21) < Fr(1, 4), "3600 : 1/5 ; 40 prévus, 0,215 ; 1/5 < 5/21 < 1/4")
C.fin()
