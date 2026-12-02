# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_311.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : programmes exécutés, suites et trajets recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig311", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_ordre"] == ([5, 6, 12], [5, 10, 11]), "cours : l'ordre change la sortie")
C.ok(T["cours_inverse"] == ([12, 24, 29], [29, 24, 12]), "cours : le retour redonne l'entrée")
C.ok(T["cours_suite_produit"] == [2, 6, 18, 54], "cours : suite multipliée par 3")
C.ok(T["cours_orientations"] == (90, -90, 180), "cours : quarts de tour et demi-tour")
C.ok(T["4263_q1"] == (327, 4000), "4263 : 327 et 4 000")
C.ok(T["4265_q1"] == [5, 8, 11, 14, 17, 20, 23] and 5 + 9 * 3 == 32, "4265 : suite A et rang 10")
C.ok(T["4267_q2"] == ([6, 8, 32, 29], [6, 24, 26, 23]), "4267 : 29 et 23")
C.ok(FIG.executer(18, [("+", 2), ("*", 4), ("-", 3)])[-1] == 77 and FIG.executer(2, [("+", 2), ("*", 4), ("-", 3)])[-1] == 13, "4267 : 18 donne 77, 2 donne 13")
C.ok(T["4273_q2"] == (41, 401) and (33 - 1) // 4 == 8 and (50 - 1) % 4 != 0, "4273 : 41, 401, étape 8, pas de 50")
C.ok(T["4275_q1"] == (5, 2, True) and 15 * 5 + 2 == 77, "4275 : fois 5 plus 2 ; 15 donne 77")
C.ok(T["4278_q1"] == (6, 25) and 4 * 25 + 25 + 36 == 161 and (167 - 11) // 6 == 26, "4278 : 6 parts, 25 vertes ; 26 pour 167")
C.ok(T["4279_q1"] == [50, 59, 56, 65, 62, 71, 68, 77, 74], "4279 : alternance +9 −3")
C.ok(T["4283_q2"] == (5, False, True), "4283 : retour de 5 cases, sans obstacle, par C4")
C.ok(T["4282_q2"] == ([45, 40, 20], [20, 40, 45]), "4282 : 45 € pour 20 lots")
C.ok(T["4282_q3"] == (22, 49, 51) and 30 * 2 + 5 == 65, "4282 : 22 lots au plus ; 30 lots 65 €")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
