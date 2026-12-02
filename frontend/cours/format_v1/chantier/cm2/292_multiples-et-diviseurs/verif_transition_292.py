# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_292.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : listes de diviseurs, restes, critères, multiples communs), recalculés
# ici avec sympy, indépendamment des fonctions de dessin.
import importlib.util as _ilu
import sys
from pathlib import Path

from sympy import divisors

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig292", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def crit(nombres, ds):
    return [tuple(n % d == 0 for d in ds) for n in nombres]


def paires(n):
    return sorted((d, n // d) for d in divisors(n) if d <= n // d)


C.ok(T["cours_test7"] == (0, (12, 2)), "cours : 84 = 7 × 12 ; 86 = 7 × 12 + 2")
C.ok(T["cours_criteres"] == crit([2350, 1275, 408], (2, 5, 10)), "cours : critères de 2 350, 1 275, 408")
C.ok(T["cours_paires36"] == (divisors(36), paires(36)), "cours : diviseurs et paires de 36")
C.ok(T["cours_trousses"] == (2, 3, 16, 24) and max(set(divisors(16)) & set(divisors(24))) == 8, "cours : 8 trousses de 2 + 3")
C.ok(T["cours_bus"] == [30, 60], "cours : bus et tramway ensemble à 30 et 60 min")
C.ok(T["3871_enonce"] == (96, 93, 60) and T["3879_enonce"] == (1240, 1375, 2418) and T["3884_enonce"] == (12, 20, 9, 12, 3450),
     "énoncés : objets, commandes, fête")
C.ok(T["3873_enonce"] == [1, 2, 3, 4, 6, 24] and T["3865_enonce"] == 3, "énoncés : liste de Noé, tableau à compléter")
C.ok(T["3864_q3"] == (4, 1), "3864 : 25 = 4 × 6 + 1")
C.ok(T["3865_q1"] == crit([120, 132, 145], (2, 5, 10)), "3865 : critères de 120, 132, 145")
C.ok(T["3866_q3"] == (divisors(19), (9, 1)), "3866 : 19 n'a que 1 et 19 ; 19 = 2 × 9 + 1")
C.ok(T["3871_q1"] == (96, 0) and T["3871_q2"] == (13, 2), "3871 : 96 = 8 × 12 ; 93 = 7 × 13 + 2")
C.ok(T["3873_q1"] == (divisors(24), paires(24)) and T["3873_q3"] == (divisors(40), paires(40)), "3873 : paires de 24 et de 40")
C.ok(T["3879_q1"] == crit([1240, 1375, 2418], (10, 5, 2)) and T["3879_q2"] == ([0, 5], [0]), "3879 : critères ; unités 0, 5 / 0")
C.ok(T["3881_q3"] == (6, 8, 0, 0), "3881 : 3 sachets de 6 ronds et 8 carrés")
C.ok(T["3882_q3"] == 18 and 18 % 6 == 0 and 18 % 9 == 0, "3882 : 18 cm")
C.ok(T["3884_q1"] == sorted(set(divisors(12)) & set(divisors(20))) and T["3884_q2"] == (3, 5), "3884 : communs 1, 2, 4 ; lots 3 + 5")
for k in ("tr3865_enonce", "tr3871_enonce", "tr3873_enonce", "tr3879_enonce", "tr3884_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
