# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_320.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : comparaisons, encadrements et arrondis recalculés en centièmes.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig320", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def arrondi(c):
    """Arrondi à l'entier d'un nombre donné en centièmes (milieu : entier supérieur)."""
    return (c + 50) // 100


C.ok(T["cours_tr_milieu"] == arrondi(750) == 8 and T["cours_tr_partie"] == (4, arrondi(462)), "cours : milieu, partie entière")
C.ok(T["cours_tr_ordre"] == [9, 75, 80] and T["cours_tr_entiers"] is True, "cours : ordre, parties entières")
C.ok(T["4407_q3"] == (345, 350) and 345 < 350, "4407 : dixièmes")
C.ok(T["4408_q1"] == (True, True) and T["4408_q3"] == (True, True) and F(67, 10) > F(607, 100), "4408 : comparaisons")
C.ok(T["4409_q1"] == (212, 209, 260) and T["4409_q3"] == [90, 120, 140, 200], "4409 : rangements")
C.ok(T["4410_q1"] == [4, 0, 135] and T["4410_q2"] == (6, 6), "4410 : parties entières")
C.ok(T["4412_q3"] == ([530, 545, 580], 20), "4412 : ordre et distance à 6")
C.ok(T["4414_q2"] == (arrondi(1250), arrondi(980)) == (13, 10), "4414 : arrondis 12,5 et 9,8")
C.ok(T["4413_q3"] == 1 and T["4420_q2"] == (arrondi(405), arrondi(450)) == (4, 5), "4413 et 4420")
C.ok(T["4417_q2"] == [arrondi(309), arrondi(345), arrondi(350)] == [3, 3, 4] and T["4421_q1"] is True, "4417 et 4421")
C.ok([arrondi(c) for c in (730, 783, 49, 50, 960, 440, 404, 1245, 1270)] == [7, 8, 0, 1, 10, 4, 4, 12, 13], "arrondis des questions")
C.ok(240 < 245 < 250 and 290 < 295 < 300 and 370 < 375 < 380 and 345 < 348 < 350 and 309 < 325 < 345, "intercalations")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
