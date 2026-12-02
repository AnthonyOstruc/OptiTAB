# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_315.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : quotients, restes et partages recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig315", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_reste_petit"] == (5, 3) and T["cours_verifier"] == (50, (8, 2)), "cours : reste plus petit, vérification")
C.ok(T["4337_q3"] == ((6, 2), (0, 3)), "4337 : 32 et 3 jetons pour 5")
C.ok(T["4332_q2"] == (7, 2) and T["4332_q3"] == (36, 36, 36), "4332 : 65 par 9, 36 dans trois tables")
C.ok(T["4336_q1"] == ((16, 0), (13, 5)), "4336 : 96 par 6 et par 7")
C.ok(T["4336_q3"] == [[True, False, False], [False, True, False], [True, True, True]], "4336 : pair, de 5, de 10")
C.ok(T["4335_q1"] == (80, 120, True) and T["4335_q3"] == (95, (23, 3)), "4335 : encadrement, égalité d'Alex")
C.ok(T["4341_q3"] == (400, 399), "4341 : estimation et quart exact")
C.ok(T["4342_q3"] == (4, 258, 258), "4342 : œufs à ajouter")
C.ok(T["4343_q3"] == (80, 0), "4343 : 480 en six parts")
C.ok(T["4345_q1"] == [170, 180], "4345 : multiples de 5 pairs")
C.ok(T["4344_q3"] == (2, 4, 11, 8), "4344 : restes après 9 bracelets")
C.ok(divmod(4069, 8) == (508, 5) and divmod(43875, 6) == (7312, 3) and divmod(2345, 5) == (469, 0), "4338 : divisions posées")
C.ok(divmod(170, 7) == (24, 2) and divmod(180, 7) == (25, 5) and divmod(187, 7) == (26, 5), "4345 : restes par 7")
C.ok(min(11, 58 // 6, 47 // 4, 35 // 3) == 9 and min(11, 70 // 6, 47 // 4, 35 // 3) == 11, "4344 : maximum")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
