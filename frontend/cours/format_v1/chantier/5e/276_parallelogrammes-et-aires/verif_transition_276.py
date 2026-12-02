# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_276.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs mesurées sur les coordonnées dessinées, angles mesurés sur les
# arcs tracés, aires recalculées). verif_276_origine.py contrôle déjà les figures d'origine et les réponses.
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig276", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["3020_q2"] == (8.0, 5.0, 26), "3020 : CD = 8, BC = 5 mesurés, périmètre 26")
C.ok(T["3020_q5"] == [60.0, 60.0, 120.0, 120.0], "3020 : arcs tracés 60°, 60°, 120°, 120°")
C.ok(T["3026_q4"] == (3.5, 5.0, 70.0, 70.0), "3026 : AD = 3,5, CD = 5, angles de 70° en B et D")
C.ok(T["3024_q1"] is True, "3024 : diagonales de même milieu O dessinées")
C.ok(T["3031_q1"] == (5.0, 3.0), "3031 : côtés opposés 5 cm et 3 cm")
C.ok(T["3021_q2"] == (5.0, 4.0, 24), "3021 : côté oblique 5, hauteur 4, aire 24")
C.ok(T["3021_q5"] == (2400, 0.24, 1200, 0.12), "3021 : conversions d'aires")
C.ok(T["3040_q2"] == (2500, 0.25) and 18 / 0.25 == 72, "3040 : dalle 0,25 m², 72 dalles")
C.ok(round(T["3040_q4"][0], 6) == 79.2 and T["3040_q4"][1:] == (80, 200.0), "3040 : marge 79,2 → 80 dalles, 200 €")
C.ok(T["3038_q2"] == 368.5 and round(5400 + 900 * math.pi, 1) == 8227.4, "3038 : tour 368,5 m, aire 8 227,4 m²")
C.ok(T["3022_q2"] == 84 and T["3022_q5"] == 21.0 and 21 * 100 / 50 == 42, "3022 : 84 m², 21 m² par parcelle, 42 sachets")
C.ok(T["3023_q4"] == (12.0, 8.86) and math.floor(886 / 25) == 35 and math.ceil(2 * math.pi / 0.5) == 13,
     "3023 : partie plantée 8,86 m², 35 fleurs, 13 éléments")
C.fin()
