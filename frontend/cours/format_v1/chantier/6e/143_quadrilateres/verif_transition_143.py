# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_143.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs, angles, parallélisme et symétries sur les coordonnées tracées).
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig143", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_nommer"] == ("ABCD", "ABDC"), "cours : nom correct / nom croisé")
C.ok(T["cours_paralleles_rect"] == (0, 0) and T["cours_perimetre_rect"] == 22, "cours : (AD) // (BC) ; 2 × (7 + 4) = 22")
C.ok(len(T["cours_quadrillage"]) == 1 and abs(T["cours_quadrillage"][0] - math.sqrt(10)) < 1e-9, "cours : quatre côtés égaux (3 et 1 carreaux)")
C.ok(T["3769_enonce"] == (6, 4) and T["3770_enonce"] == 4.5, "énoncés : données seules")
C.ok(T["3776_q1"] == 4 and T["3776_q4"] == "FGHE", "3776 : quatre côtés ; FGHE")
C.ok(len(set(T["3768_q4"])) == 1, "3768 : figure 6, quatre côtés égaux")
C.ok(T["3778_q2"] == (5, 3) and T["3778_q5"] == (2, 4), "3778 : contre-exemple 5 × 3 ; 2 et 4 axes")
C.ok(T["3769_q4"] == (True, True) and abs(T["3769_q5"] - 20) < 1e-9, "3769 : (AD) // (BC) ; périmètre 20")
C.ok(T["3771_q1"] == (4.0, 4.0, 4.0, 4.0) and T["3771_q5"] is True, "3771 : U et S à 4 cm de R et T ; diagonales perpendiculaires")
C.ok(T["3770_q5"] == (3.0, 18), "3770 : largeur 3 cm, périmètre 18 cm")
C.ok(abs(T["3773_q3"] - 90) < 1e-6 and T["3773_q5"] == 56, "3773 : angle droit en D ; angle en B ≈ 56°")
C.ok(T["3779_q1"] is True and T["3779_q4"] is True, "3779 : (AD) ; cercle par les quatre sommets")
C.ok(T["3775_q1"] == (8, 4) and T["3775_q4"] == 2.9, "3775 : 8 × 4 cm ; PH ≈ 2,9 cm")
C.ok(T["3774_q3"] is True and T["3774_q4"] is True, "3774 : symétries J ↔ L et I ↔ K")
C.fin()
