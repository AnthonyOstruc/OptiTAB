# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_150.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : programmes appliqués et remontés en fractions exactes).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig150", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_inverses"] is True and T["cours_parentheses"] == (16, 13), "cours : inverses ; (5 + 3) × 2 = 16 et 5 × 2 + 3 = 13")
C.ok(T["cours_essais"] == (19, 28, 25), "cours : essais 19, 28, 25")
C.ok(T["cours_abonnement"] == ([16, 20, 24, 28], [10, 20, 30, 40]), "cours : abonnement 16, 20, 24, 28 ; sans 10, 20, 30, 40")
C.ok(T["3822_enonce"] == 3 and T["3823_enonce"] == (2, 2) and T["3825_enonce"] == 2 and T["3828_enonce"] == 4,
     "énoncés : nombres d'étapes des programmes")
C.ok(T["3829_enonce"] == (4, 4) and T["3827_enonce"] == (3, 1.5, 2) and T["3831_enonce"] == 9 and T["3842_enonce"] == (2, 2),
     "énoncés : 4 programmes et 4 écritures ; taxis ; résultat 9 ; deux programmes")
C.ok(T["3822_q2"] == (2, 14) and T["3822_q4"] == (34, 14) and T["3822_q5"] == 0.75, "3822 : 2 et 14 ; 34 (14 sans parenthèses) ; 0,75")
C.ok(T["3823_q3"] == (35, 19) and T["3823_q5"] == (20, 4, 16), "3823 : 35 et 19 ; écart 20 − 4 = 16")
C.ok(T["3825_q2"] == (12, 17, 37) and T["3825_q5"] == 1.5, "3825 : 12, 17, 37 ; 1,5")
C.ok(T["3824_q2"] is True and T["3824_q5"] == 5, "3824 : inverses ; 5")
C.ok(T["3826_q1"] == (12, 20) and T["3826_q5"] == 19, "3826 : de 12 à 20 ; 19")
C.ok(T["3828_q2"] == (8, 2.5) and T["3828_q5"] == 8, "3828 : 8 et 2,5 ; nombre + 3 = 8")
C.ok(T["3829_q1"] == ((("1", "b"), ("2", "c"), ("3", "d"), ("4", "a")), True) and T["3829_q4"] == (18, 20),
     "3829 : 1-b, 2-c, 3-d, 4-a ; 18 et 20")
C.ok(T["3827_q3"] == 14 and T["3827_q5"] == (6, [9, 10.5, 12, 13.5], [8, 10, 12, 14]), "3827 : 14 km ; égalité à 6 km")
C.ok(T["3831_q3"] == (29.4, 7) and T["3831_q5"] == 4, "3831 : Léa 29,4, juste 7 ; 4 redonne 4")
C.ok(T["3842_q4"] == (2, 3, [1]) and T["3842_q5"] == (8, 7.5), "3842 : + 2 et + 3, égalité pour 1 ; 8 et 7,5")
C.fin()
