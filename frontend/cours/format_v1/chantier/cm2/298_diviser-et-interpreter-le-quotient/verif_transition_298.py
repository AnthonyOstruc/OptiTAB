# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_298.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici avec divmod et des fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig298", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_paquets"] == divmod(37, 5) == (7, 2), "cours : 37 en paquets de 5")
C.ok(T["cours_vocabulaire"] == (37, True), "cours : 37 = 5 × 7 + 2")
C.ok(T["cours_grandeur"] == (200, 3) and 1258 // 6 == 209, "cours : ordre de grandeur de 1 258 ÷ 6")
C.ok(T["cours_potence75"] == "18,75" and Fr(75, 4) == Fr(1875, 100), "cours : 75 ÷ 4 = 18,75")
C.ok(T["cours_zero"] == divmod(816, 4) == (204, 0), "cours : 816 ÷ 4 = 204")
C.ok(T["cours_verifier"] == (209, 4, 1258), "cours : 1 258 = 6 × 209 + 4")
C.ok(T["cours_interpreter"] == (13, 14, 5) and divmod(83, 6) == (13, 5), "cours : 83 ÷ 6 interprété")
C.ok(T["3990_q1"] == divmod(23, 4) and T["3993_q1"] == divmod(27, 4), "3990 et 3993 : quotients et restes")
C.ok(T["3991_q2"] == (378, 3618) and 9 * 402 == 3618, "3991 : 9 × 42 et 9 × 402")
C.ok(T["3997_q1"] == 10000, "3997 : ordre de grandeur")
C.ok(T["4002_q1"] == [("A", 8 * 62 + 11 == 507), ("B", 8 * 64 - 5 == 507), ("C", 8 * 63 + 2 == 507)]
     and divmod(507, 8) == (63, 3), "4002 : propositions examinées ; 507 = 8 × 63 + 3")
C.ok(T["4000_q1"] is True and 3000 <= 12345 // 4 < 4000, "4000 : quotient entre 3 000 et 4 000")
C.ok(T["4006_q3"] == 8 - 1350 % 8 == 2, "4006 : il manque 2 bouteilles")
C.ok(T["4007_q3"] == 3, "4007 : il manque 3 m")
C.ok(Fr(183, 10) * 4 == Fr(732, 10) and 75 - Fr(732, 10) == Fr(18, 10) and Fr(1875, 100) * 4 == 75, "4010 : 18,3 × 4 = 73,2")
C.ok(T["4004_q2"] == (10, 3, 11) and divmod(83, 8) == (10, 3), "4004 : 11 tables")
C.ok("otGreenDark" not in FIG.FIGURES["tr4002_enonce"], "énoncé 4002 sans réponse")
C.fin()
