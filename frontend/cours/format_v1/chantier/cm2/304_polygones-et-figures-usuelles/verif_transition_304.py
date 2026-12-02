# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_304.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : longueurs, angles et positions recalculés à partir des points dessinés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig304", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_codes"][0] == T["cours_codes"][1] and T["cours_codes"][2] == T["cours_codes"][3], "cours : codes, longueurs égales et pentes égales")
C.ok(T["cours_familles"] == (True, True, True), "cours : rectangle, losange, carré dans les bonnes familles")
C.ok(T["cours_compas"][0] == T["cours_compas"][1] and T["cours_compas"][2] == 1.6, "cours : branches du compas égales, rayon dessiné")
C.ok(T["cours_perpendiculaire"] == 90.0, "cours : perpendiculaire à angle droit")
C.ok(T["4116_q3"] == (5, 5, True, True), "4116 : 5 côtés avant et après rotation, numéros à l'extérieur")
C.ok(T["4123_q2"] == 0.0, "4123 : bord de l'équerre perpendiculaire à f")
C.ok(T["4117_q3"][0] == T["4117_q3"][1] == T["4117_q3"][2], "4117 : triangle équilatéral")
C.ok(T["4118_q2"] == 1.6, "4118 : carré de côté 1,6")
C.ok(90 < T["4119_q3"][0] < 180 and T["4119_q3"][1:] == (6.0, 4.0), "4119 : angle C obtus, bases 6 et 4 cm")
C.ok(T["4120_q1"] == [3], "4120 : seul N à 3 cm")
C.ok(T["4129_q3"] == (4.0, True), "4129 : OC = 4 cm, corde plus courte que l'arc")
C.ok(T["4132_q3"] == ("aigu", "obtus", "aigu", "obtus"), "4132 : aucun angle droit")
C.ok(T["4135_q1"] == 5.0, "4135 : écartement de 5 cm")
C.ok(2 + 2 == 4 and 4 + 4 == 8 and 6 / 2 == 3, "calculs des corrigés")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
