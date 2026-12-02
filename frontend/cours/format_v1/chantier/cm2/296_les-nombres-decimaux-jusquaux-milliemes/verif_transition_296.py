# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_296.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en millièmes entiers et en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig296", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def encadrements(v):
    """Bornes consécutives aux unités, dixièmes, centièmes (en millièmes)."""
    return [(v // p * p, v // p * p + p) for p in (1000, 100, 10)]


def groupes(v):
    return [v // 10 ** k for k in (3, 2, 1, 0)]


C.ok(T["cours_usuelles"] == [True, True, True] and Fr(3, 4) == Fr(75, 100), "cours : 1/2, 1/4, 3/4 en centièmes")
C.ok(T["cours_valeur5"] == [5000, 500, 50, 5], "cours : 5 ; 0,5 ; 0,05 ; 0,005")
C.ok(T["cours_237"] == 237 and 2 + Fr(37, 100) == Fr(237, 100), "cours : 2,37 = 237 centièmes")
C.ok(T["cours_encadrer"] == encadrements(4736) and all(a < 4736 < b for a, b in encadrements(4736)), "cours : encadrements de 4,736")
C.ok(T["cours_groupes"] == groupes(3047), "cours : groupes de 3,047")
C.ok(T["cours_intercaler"] == [n for n in range(4306, 4309)], "cours : millièmes entre 4,305 et 4,309")
C.ok(T["3965_enonce"] == (3205, 3250, 3209, 3210) and T["3958_enonce"] == 5 and T["3954_enonce"] == 4, "énoncés")
C.ok(T["3949_q1"] == 2370, "3949 : 2,37")
C.ok(T["3950_q3"] == groupes(12305) == [12, 123, 1230, 12305], "3950 : groupes de 12,305")
C.ok(T["3954_q1"] == [3000, 3100, 3200] and T["3954_q3"] == [1000, 1001, 1002], "3954 : suites après le passage de l'unité")
C.ok(T["3965_q2"] == ["Lou"] and 3250 > 3210 > 3209 > 3205, "3965 : seule Lou bat le record")
C.ok(T["3966_q1"] == encadrements(1996) and all(a < 1996 < b for a, b in encadrements(1996)), "3966 : encadrements de 1,996")
for k in ("tr3958_enonce", "tr3954_enonce", "tr3965_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
