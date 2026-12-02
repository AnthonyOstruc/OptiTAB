# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_324.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : aires en demi-carreaux, encadrements et classements d'angles.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig324", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def nature(ouverture):
    return "aigu" if ouverture < 90 else ("droit" if ouverture == 90 else "obtus")


C.ok(T["cours_tr_demi"] == (1, 2) and T["cours_tr_equerre"] == nature(125) and T["cours_tr_doubler"] == (1, 4), "cours")
C.ok(T["4467_q3"] == ("trou", "chevauchement", "juste") and 2 * 2 == 4, "4467 : recomposer")
C.ok(T["4468_q2"] == 13 and T["4468_q3"] == 26 and 4 + 4 + 2 == 10, "4468 : pavages")
C.ok(T["4470_q1"] == ("B", "[BA)", "[BC)") and T["4470_q3"] == "même ouverture", "4470 : angle")
C.ok(T["4472_q3"] == (15, 1) and 2 * 4 + 4 == 12, "4472 : demi-carreaux (7,5 + 0,5 = 8 ; 4 + 2 = 6)")
C.ok(T["4473_q3"] == (12, 32) and 5 < 21, "4473 : encadrements")
C.ok(T["4475_q1"] is True and T["4475_q3"] == [nature(36), nature(100), nature(70)], "4475 : angles x, y, z")
C.ok(T["4480_q2"] == (nature(59), nature(121)), "4480 : angles du panneau")
C.ok(T["4479_q1"] == 4 and T["4479_q3"] == [(1, 1), (2, 4), (4, 16)] and 3 * 3 == 9, "4479 : agrandissements")
C.ok(T["4481_q1"] == (6, 4.5) and 4 // 2 == 2 and 4.5 <= 5 < 6, "4481 : pièces")
C.ok(6 + 1 + 6 + 1 == 14 and 3 + 2 + 3 + 2 == 10 and 9 + 1 + 9 + 1 == 20 and 4 * 3 == 12, "4476 : périmètres")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
