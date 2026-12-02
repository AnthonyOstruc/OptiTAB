# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_300.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig300", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_non_prop"] == (6, 8, 12) and 8 != 12, "cours : frais fixes, 8 € et non 12 €")
C.ok(T["cours_age"] == (85, 100, 170) and 100 != 170, "cours : âge et taille non proportionnels")
C.ok(T["cours_ajouter"] == (5, Q(35, 2)) and Q(7, 2) == Q(21, 2) / 3, "cours : même prix au kilogramme, 5 kg 17,50 €")
C.ok(T["cours_barres"] == [8, 16, 24, 32], "cours : 8 € par place")
C.ok(T["cours_debit"] == (4, 20) and T["cours_moitie"] == Q(7, 2) and T["cours_dix"] == 25, "cours : débit, moitié, fois dix")
C.ok(T["4032_enonce"] == 4 and T["4039_enonce"] == [(3, 6), (6, 12), (9, 17)], "énoncés")
C.ok(T["4032_q2"] == (Q(7, 5), 2) and Q(7, 5) != 2, "4032 : 1,40 m et non 2 m")
C.ok(T["4032_q3"] == (6, 8, 12), "4032 : livraison non proportionnelle")
C.ok(T["4033_q2"] == 540 and T["4035_q1"] == (8, 16) and T["4035_q3"] == 2, "4033 et 4035")
C.ok(T["4036_q3"] == 70 and T["4039_q3"] == 24, "4036 et 4039")
C.ok(T["4042_q1"] == 6 and T["4042_q2"] == 30 and Q(24, 160) == Q(6, 40) == Q(30, 200), "4042 : même épaisseur par feuille")
C.ok(T["4048_q1"] == (5, 25) and Q(15, 6) * 10 == 25, "4048 : 10 carnets 25 €")
C.ok(T["4045_q1"] == (120, 600) and Q(240, 6) * 15 == 600, "4045 : 600 g")
C.ok(T["4051_q1"] == 24 and T["4052_q1"] == 14, "4051 et 4052")
for k in ("tr4032_enonce", "tr4039_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
