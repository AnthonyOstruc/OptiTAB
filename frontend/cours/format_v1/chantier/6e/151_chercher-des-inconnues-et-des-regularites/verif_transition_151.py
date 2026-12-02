# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_151.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : barres, balances, motifs et périodes recalculés depuis DONNEES).
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig151", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_fois_plus"] == (5, 7) and T["cours_de_ou_fois"] == (1, 4), "cours : 5 parts de 7 ; de plus / fois plus")
C.ok(T["cours_balance_etapes"] == 4 and T["cours_triangles"] == (3, 5, 7) and T["cours_croix_regle"] == 13,
     "cours : un sac = 4 kg ; triangles 3, 5, 7 ; croix 13")
C.ok(T["3335_enonce"] == (3, 5, 29) and T["3336_enonce"] == (3, 48) and T["3337_enonce"] == (50, 14), "énoncés : 3335, 3336, 3337")
C.ok(T["3341_enonce"] == (46, 5, 2) and T["3349_enonce"] == (5, 4, 2, 25), "énoncés : 3341, 3349")
C.ok(T["3335_q3"] == 24 and T["3335_q4"] == 8 and T["3335_q5"] == (29, 37), "3335 : 24 ; 8 ; 29 et 37")
C.ok(T["3336_q4"] == (12, 36) and T["3336_q5"] == (24, 12), "3336 : 12 et 36 ; 24 chacun, Léo donne 12")
C.ok(T["3337_q2"] == 36 and T["3337_q4"] == (18, 32), "3337 : 36 ; 18 et 32")
C.ok(T["3338_q3"] == 4 and T["3338_q5"] == (11, 11), "3338 : 4 kg ; 11 kg de chaque côté")
C.ok(T["3339_q4"] == (31, 151) and T["3339_q5"] == 20, "3339 : 31 et 151 ; 20 carrés")
C.ok(T["3340_q4"] == 26 and T["3340_q5"] == 19, "3340 : 26 chaises ; 19 tables")
C.ok(T["3341_q4"] == (10.25, 15.25, 20.5) and T["3341_q5"] == (25.5, 20.5), "3341 : 10,25 ; 15,25 ; 20,50 ; 25,50 > 20,50")
C.ok(T["3349_q2"] == (3, 21) and T["3349_q5"] == (7, 39, 39), "3349 : 3 paquets = 21 ; 7 ; 39 chacun")
C.ok(T["3354_q4"] == (46, 17) and T["3354_q5"] == (True, True), "3354 : 46 ; 17 ; pair contre impair")
C.ok(T["3351_q1"] == (2, "rouge") and T["3351_q5"] == (18, 90, 18), "3351 : 12e rouge ; 18 groupes, 90 perles")
C.fin()
