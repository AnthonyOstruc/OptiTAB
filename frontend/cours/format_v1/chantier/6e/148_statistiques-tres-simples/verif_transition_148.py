# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_148.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : lectures, différences, parts, angles et proportions recalculés).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig148", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_pas"] == (5, 12.5) and T["cours_plus_fois"] == (30, 4), "cours : pas 5, environ 12,5 ; 30 de plus, 4 fois plus")
C.ok(T["cours_reperes_disque"] == (180, 90, 45) and T["cours_lire_courbe"] == (6, 5), "cours : 180°, 90°, 45° ; 6 kg à 3 mois, 10 kg à 5 mois")
C.ok(T["3815_enonce"] == (12, 15, 18) and T["3819_enonce"] == 24 and T["3821_enonce"] == 2, "énoncés : 12, 15, 18 inscrits ; 24 élèves ; deux années")
C.ok(T["3804_q3"] == (20, 2) and T["3804_q5"] == (105, 35, 35), "3804 : 20 de plus, 2 fois plus ; 105 ÷ 3 = 35")
C.ok(T["3807_q4"] == (20, 10) and T["3807_q5"] == (8, 45), "3807 : 20 puis 10 tilleuls ; un huitième, 45°")
C.ok(T["3806_q2"] == 16 and T["3806_q4"] == ("avr.-mai", 4) and T["3806_q5"] == ("oct.-nov.", 5), "3806 : écart 16 ; +4 avril-mai ; −5 octobre-novembre")
C.ok(T["3811_q4"] == 66 and T["3811_q5"] == (20, 20), "3811 : 66 livres ; 20 = deux tiers de 30")
C.ok(abs(T["3818_q2"] - 3.7) < 1e-9 and T["3818_q4"] == (3.85, True), "3818 : 3,7 ; moitié 3,85 < 4,0")
C.ok(T["3815_q2"] == ((1, 2), (3, 4), (2, 3)) and T["3815_q5"] == (True, True), "3815 : 1/2, 3/4, 2/3 ; 16 sur 28 sous les deux tiers, 18 sur 27 dessus")
C.ok(T["3819_q3"] == (15, 180, 90, 45, 45), "3819 : 15° par élève ; 180, 90, 45, 45")
C.ok(T["3816_q3"] == 3 and T["3816_q4"] == 94, "3816 : 3 fois plus haute ; axe coupé à 94")
C.ok(T["3820_q2"] == 4 and T["3820_q3"] == (180, 155, 95, 205), "3820 : 4 fois ; saisons 180, 155, 95, 205")
C.ok(T["3821_q2"] == (48, 32, 16) and T["3821_q3"] == ("piéride", ("paon du jour", "citron"))
     and T["3821_q5"] == ((3, 8), (3, 8)), "3821 : 48, 32, baisse 16 ; piéride, paon du jour et citron ; 3 sur 8")
C.fin()
