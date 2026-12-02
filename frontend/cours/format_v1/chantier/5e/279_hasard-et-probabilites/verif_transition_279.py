# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_279.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : probabilités en fractions exactes, recalculées par dénombrement sur les
# mêmes DONNEES que les énoncés). verif_279_origine.py contrôle déjà les réponses et les figures d'origine.
import importlib.util as _ilu
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig279", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

EX = (ICI / "exercices.txt").read_text(encoding="utf-8")
serie = " ".join(re.findall(r"^\*\*([PF ]+)\*\*$", EX, re.M)).split()

C.ok(T["cours_de_pair"] == F(1, 2) and T["cours_quadrillage"] == F(1, 4), "cours : pair 3/6, quadrillage 25/100")
C.ok(T["cours_sac_proba"] == F(5, 8) and T["cours_sans_memoire"] == F(1, 6), "cours : rouge 5/8, P(6) = 1/6")
C.ok(T["3084_q4"] == (1, 0) and T["3084_q6"] == (3, 2), "3084 : D certain, E impossible, A 3 issues, C 2")
C.ok(T["3087_q2"] == (F(1, 2), F(1, 6), F(3, 4)) and T["3087_q6"] == (True, True), "3087 : 1/2, 1/6, 3/4 ; F et G")
C.ok(T["3083_q2"] == F(3, 5) and T["3083_q4"] == (F(9, 10), 0), "3083 : rouge 6/10, pas jaune 9/10")
C.ok(T["3096_q2"] == {"B": F(1, 3), "D": F(1, 4)} and T["3096_q2_listes"] == ((3, 6, 9, 12), (10, 11, 12)),
     "3096 : B = 1/3, D = 1/4, listes recalculées")
C.ok(T["3096_q6"] == F(5, 11), "3096 : 5/11 après retrait du 12")
C.ok(T["3103_q5"] == (F(3, 8), F(1, 2)) and T["3103_q6"] == (F(1, 4), F(1, 4)), "3103 : rouge 3/8 et 1/2 ; bleu 1/4")
C.ok(T["3089_q2"] == (8, 12) and serie.count("P") == 8 and len(serie) == 20, "3089 : 8 pile et 12 face, relus dans l'énoncé")
C.ok(T["3089_q6"] == F(1, 2), "3089 : toujours 1/2")
C.ok(T["3101_q2"] == [F(3, 8), F(7, 16), F(1, 2)], "3101 : 6/16, 7/16, 8/16")
C.ok(T["3101_q5"] == F(1, 2) and T["3101_q6"] == F(1, 2) and T["3101_ajouts"] == ([2], [2]),
     "3101 : 2 jaunes ajoutés (A), 2 bleus retirés (B), seules solutions")
C.ok(T["3094_q2"] == (0.17, 0.3), "3094 : fréquences 0,17 et 0,30")
C.ok(T["3092_q2"] == F(3, 20) and T["3092_q3"] == F(1, 3), "3092 : 3/20 et 1/3")
C.ok(T["3102_q1"] == (F(1, 3), F(2, 3)) and T["3102_q6"] == (F(1, 3), F(1, 3)), "3102 : règles 1 et 3")
C.fin()
