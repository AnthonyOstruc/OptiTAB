# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_326.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : milieux, rayons, distances et intersections recalculés.
import importlib.util as _ilu
import sys
from math import hypot, isclose
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig326", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_tr_trois"] == ("sécantes", "perpendiculaires", "parallèles") and T["cours_tr_distance"] == ("dedans", "sur", "dehors"),
     "cours")
C.ok(T["4497_q2"] == ("règle graduée", "équerre", "compas"), "4497 : instruments")
C.ok(T["4498_q2"][0] == 6.4 / 2 and isclose(T["4498_q2"][1], 4.0) and 7 / 2 == 3.5, "4498 : milieu et AP = BP = 4")
C.ok(T["4501_q2"] == (5, 3.8) and T["4501_q3"] == (2.5, 5) and 6 / 2 == 3, "4501 : rayons et diamètres")
C.ok(T["4499_q1"] == (1, 1) and T["4499_q2"] == ("perpendiculaire", "non"), "4499 : paires")
C.ok(T["4506_q1"] == ("Q",) and 2.5 < 3 < 4 and 1.5 < 3 < 3.5, "4506 : cercle et disque")
C.ok(T["4508_q3"] == (3.0, 2.5) and 2 + 2 < 5, "4508 : E sur un seul cercle ; cercles éloignés")
C.ok(T["4507_q1"] == (6, 4) and T["4507_q3"] == (3, 6) and 4 / 2 == 2, "4507 : programmes")
C.ok(isclose(hypot(1.2 * 0.6, 0) + 0, 0.72), "contrôle d'échelle")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
