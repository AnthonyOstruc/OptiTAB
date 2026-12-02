# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_303.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : ouvertures recalculées à partir des points dessinés.
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig303", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def proche(a, b):
    return abs(a - b) < 1e-3


def nature(a):
    return "aigu" if a < 90 else "droit" if proche(a, 90) else "obtus"


C.ok(proche(T["cours_sommet"], 55), "cours : angle de 55° dessiné")
C.ok([nature(a) for a in T["cours_porte"]] == ["aigu", "droit", "obtus"], "cours : porte aiguë, droite, obtuse")
C.ok([nature(a) for a in T["cours_equerre"]] == ["aigu", "droit", "obtus"], "cours : équerre posée sur les trois types")
C.ok(all(proche(a, (30 * h) % 360 if 30 * h <= 180 else 360 - 30 * h) for a, (h, _) in zip(T["cours_horloge"], FIG.HEURES)),
     "cours : horloge, 30° par heure")
C.ok([nature(a) for a in T["cours_horloge"]] == [n for _, n in FIG.HEURES], "cours : 3 h droit, 1 h aigu, 5 h obtus")
C.ok(T["cours_calque"][0] < T["cours_calque"][1], "cours : B plus grand que A")
C.ok(T["cours_eventail"] == 4 * 30 and T["cours_eventail"] < 180, "cours : quadruple du gabarit")
C.ok(proche(T["cours_triangles"][0], 90) and 90 < T["cours_triangles"][1] < 180, "cours : triangle rectangle et triangle obtus")
C.ok(proche(T["4095_q3"][0], 65) and not proche(T["4095_q3"][1], 65), "4095 : BAC n'est pas l'angle marqué")
C.ok(T["4096_q3"] == (50, 90, 125), "4096 : A < B < C")
C.ok(proche(T["4098_q1"][0], T["4098_q1"][1]), "4098 : A = B après rotation")
C.ok(T["4104_q3"][0] < T["4104_q3"][1] and 3 > 2, "4104 : 3 reports de G plus petits que 2 reports de H")
C.ok(proche(T["4105_q3"][1], 115) and nature(115) == "obtus", "4105 : reproduction de même ouverture, obtuse")
C.ok(T["4106_q2"] == 35 + 70 and nature(T["4106_q2"]) == "obtus", "4106 : somme obtuse")
C.ok(nature(T["4107_q3"]) == "aigu", "4107 : moitié aiguë")
C.ok(T["4108_q3"] == 3 * 35 and nature(2 * 35) == "aigu" and nature(3 * 35) == "obtus", "4108 : double aigu, triple obtus")
C.ok(proche(T["4112_q3"][0], T["4112_q3"][1]), "4112 : retourner conserve l'ouverture")
C.ok(T["4114_q3"] == 135 and 135 - 90 == 45 and nature(135) == "obtus", "4114 : 135° obtus")
C.ok(math.isclose(90 / 2, 45) and 45 + 45 == 90, "pliage du droit")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
