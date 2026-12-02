# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_334.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : quantités conservées, groupes entiers et restes recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig334", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)


def tot(m, c, d, u):
    return 1000 * m + 100 * c + 10 * d + u


C.ok(T["cours_tr_valeurs"] == (10, 10, 10), "cours : dix groupes")
C.ok(T["cours_tr_conserver"] == (1234, 1234) == (tot(1, 2, 3, 4), tot(1, 1, 13, 4)), "cours : quantité conservée")
C.ok(T["cours_tr_grouper"] == (divmod(2506, 100), divmod(2506, 10)) == ((25, 6), (250, 6)), "cours : 2 506 groupé")
C.ok(T["cours_tr_boites"] == (5, 3) and 4 * 10 < 47 <= 5 * 10, "cours : boîtes de dix")
C.ok(T["4617_q2"] == 4256 and T["4617_q3"] == (425, 6), "4617")
C.ok(T["4618_q2"] == (6082, 6082) and T["4618_q3"] == ((60, 82), (608, 2)), "4618")
C.ok(T["4619_q3"] == (4700, 4700), "4619 : 47 centaines = 4 milliers 7 centaines")
C.ok(T["4620_q1"] == (4, 400) and T["4620_q3"] == (746, 2) and 746 * 10 + 2 == 7462, "4620")
C.ok(T["4621_q1"] == 5018 and T["4621_q3"] == (5018, (501, 8)), "4621")
C.ok(T["4622_q1"] == (8, 80, 800) and T["4622_q3"] == (7990, 8000), "4622")
C.ok(T["4623_q3"] == (13, 0), "4623 : besoin rond")
C.ok(T["4624_q2"] == (2648, 2648) and T["4624_q3"] == (2848, (28, 48)), "4624")
C.ok(T["4625_q3"] == (3405, (340, 5)) and tot(3, 4, 0, 5) == 3405, "4625")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
