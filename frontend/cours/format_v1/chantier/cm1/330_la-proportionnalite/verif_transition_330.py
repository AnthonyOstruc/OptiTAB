# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_330.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : prix en centimes, quantités et liens multiplicatifs recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig330", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_tableau"] == [180, 360, 540, 720] and all(p == 180 * k for k, p in zip((1, 2, 3, 4), T["cours_tr_tableau"])), "cours : tableau 1,80 euro le kg")
C.ok(T["cours_tr_unite"] == (250, 1500) and 250 * 4 == 1000 and 250 * 6 == 1500, "cours : un cahier puis six")
C.ok(T["cours_tr_addition"] == (2500, 5) and 1500 // 3 == 1000 // 2, "cours : deux achats au même tarif")
C.ok(T["cours_tr_triple"] == 1500 and T["cours_tr_vitesse"] == 180, "cours : triples")
C.ok(T["4557_q1"] == 500 and T["4557_q2"] == (220, 140) and 220 != 140, "4557 : boîtes et contre-exemple âge-taille")
C.ok(T["4558_q1"] == 3 and T["4558_q3"] == (1080, 760) and 1080 // 3 == 360 and 360 // 2 == 180, "4558 : pommes")
C.ok(T["4559_q1"] == (3, 6) and T["4559_q3"] == 75 and (150 * 3, 25 * 2) == (450, 50), "4559 : recette")
C.ok(T["4562_q3"] == (900, 600) and 900 // 2 == 450 and 1800 > 900, "4562 : cerises")
C.ok(T["4564_q3"] == (6, 36) and 18 * 3 == 54 and 18 * 5 == 90, "4564 : train et arrêt")
C.ok(T["4566_q2"] == (1200, 1800, 2400) and 1800 != 2400 and T["4566_q3"] == (600, 1200) and 600 + 9 * 200 == 2400, "4566 : piscine")
C.ok(T["4567_q3"] == (8,) and 24 * 3 == 72 and 6 * 3 == 18 and 6 * 2 == 12, "4567 : pompe et réservoir")
C.ok(T["4569_q1"] == 1800 and 1800 - 1740 == 60 and 900 * 3 == 2700, "4569 : offres de pain")
C.ok(T["4570_q1"] == (800, 10) and 20 * 10 == 200 and 200 // 2 == 100, "4570 : ruban")
C.ok((2 * 4, 4 * 4, 2 * 2, 4 * 4) == (8, 16, 4, 16) and (3 * 4, 6 * 4, 3 * 3, 6 * 6) == (12, 24, 9, 36), "4571 : contours et surfaces")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
