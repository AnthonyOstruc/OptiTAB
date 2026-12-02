# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_275.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : images calculées par demi-tour ou par symétrie, distances mesurées sur
# les coordonnées dessinées). verif_275_origine.py contrôle déjà les figures d'origine et les réponses.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig275", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

O = (6, 4)
C.ok(T["2999_q1"] == (O[0] + 4, O[1] - 2), "2999 : A' = 4 à droite et 2 en dessous de O")
C.ok(T["2999_q4"] == (O[0] - 4, O[1] - 1), "2999 : H = 4 à gauche et 1 en dessous de O")
C.ok(T["2999_q5"] is True and T["3001_q1"] is True and T["3003_q1"] is True, "milieux et distances égales dessinés")
C.ok(T["3003_q2"] == (True, True), "3003 : RB' = RB et SB' = SB")
C.ok(T["3001_q5"] == (True, 1.5), "3001 : K' symétrique de K, même rayon")
C.ok(T["3006_q4"] == 3.0, "3006 : aire du fanion 3 carreaux")
C.ok(T["3008_q4"] == (4, 2), "3008 : glissement 4 à droite, 2 en haut")
C.ok(T["3005_q3"] == (12.0, 6.0, 4.0) and T["3005_q5"] == 4, "3005 : aires, longueurs conservées, M'B'")
C.ok(T["3019_q5"] == (2.5, 6.25, 75.0) and 12 * 4 == 48 and 3 * 16 == 48, "3019 : 75 cm² et 12/64 = 3/16")
C.fin()
