# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_147.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : effectifs comptés sur les données, totaux, filtres et masses recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig147", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_qualitatif"] == 2 and T["cours_au_plus"] == (True, True, False, True, False, False),
     "cours : deux sortes de caractères ; au plus 10 € accepte 10 €, moins de 10 € l'exclut")
C.ok(T["cours_double_entree"] == (21, 7, 14, 14, 28), "cours : totaux du tableau à double entrée 21, 7, 14, 14, 28")
C.ok(abs(T["cours_axe_zero"][0] - 4.0) < 1e-9 and abs(T["cours_axe_zero"][1] - 1.6) < 1e-9,
     "cours : axe à partir de 4, la barre 8 paraît 4 fois la barre 5 (au lieu de 1,6 fois)")
C.ok(T["3566_enonce"] == 3 and T["3568_enonce"] == 25 and T["3570_enonce"] == 120, "énoncés : 3 questions, 25 réponses, 120 élèves")
C.ok(T["3573_enonce"] == (400, 14, 26) and T["3575_enonce"] == 6 and T["3577_enonce"] == 24, "énoncés : critères du vélo, 6 mesures, 24 durées")
C.ok(T["3583_enonce"] == 10 and T["3581_enonce"] == (480, 30) and T["3579_enonce"] == 8, "énoncés : 10 pointures, 480 et 30 élèves, 8 jours")
C.ok(T["3566_q1"] == 26 and T["3566_q3"] == ("qualitatif", "quantitatif", "qualitatif") and T["3566_q5"] == 26,
     "3566 : 26 élèves ; qualitatif, quantitatif, qualitatif")
C.ok(T["3568_q2"] == [8, 5, 6, 4, 2] and sum(T["3568_q2"]) == 25 and T["3568_q5"] == 2, "3568 : 8, 5, 6, 4, 2 ; 8 − 6 = 2")
C.ok(T["3570_q3"] == 89 and T["3570_q5"] == (34, 30), "3570 : 89 élèves ; 34 > 30")
C.ok(T["3573_q1"] == ["A", "C", "D", "E", "F", "G"] and T["3573_q4"] == "G", "3573 : A, C, D, E, F, G ; modèle G")
C.ok(abs(T["3575_q2"] - 10.6) < 1e-9 and T["3575_q5"] == ("6-8", 3.8), "3575 : 10,6 cm ; 3,8 cm entre les jours 6 et 8")
C.ok(T["3577_q2"] == [6, 12, 6] and T["3577_q5"][0] == 12 and abs(T["3577_q5"][1] - 12) < 1e-9, "3577 : 6, 12, 6 ; la moitié = 12")
C.ok(T["3582_q2"] == (8, 17) and T["3582_q5"] == (8, 5), "3582 : 8 garçons externes, 17 filles demi-pensionnaires ; 8 contre 5")
C.ok(T["3583_q1"] == (True, True) and T["3583_q2"] == (39, 38), "3583 : 3,9 et 380 impossibles ; corrigés en 39 et 38")
C.ok(T["3581_q2"] == (4, 5) and T["3581_q5"] == (42, 40), "3581 : 4 sur 5 ; 42 > 40")
C.ok(T["3579_q3"] == 5 and T["3579_q4"] == (20.4, 21.5, 41.9), "3579 : 5 jours ; 20,4 + 21,5 = 41,9 kg")
C.fin()
