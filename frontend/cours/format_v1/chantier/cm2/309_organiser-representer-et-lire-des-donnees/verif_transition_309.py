# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_309.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : effectifs, totaux et écarts recalculés à partir des données du chapitre.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig309", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_enquete"] == ((5, 4, 3), 12) and sum(T["cours_enquete"][0]) == 12, "cours : bâtons 5, 4, 3, total 12")
C.ok(T["cours_graduation"] == 25 and T["cours_ecart"] == 20, "cours : barre de 25, écart 35 − 15 = 20")
C.ok(T["cours_moitie"] == (6, 16, True), "cours : 6 sur 16, moins de la moitié")
C.ok(T["cours_axe_tronque"] == ((5, 10), (45, 50)), "cours : hauteurs 5 et 10 depuis 40, valeurs 45 et 50")
C.ok(T["cours_quel_graphique"] == 360, "cours : disque complet")
C.ok(T["4226_q3"] == (5, 6), "4226 : pied 5, moitié 6")
C.ok(T["4222_q2"] == 23 and 14 + 10 + 9 + 15 == 48, "4222 : musée 23, total 48")
C.ok(T["4223_q1"] == (5, 7) and sum(FIG.BAR_VALUES) == 95, "4223 : 5 et 7 graduations, total 95")
C.ok(T["4230_q3"] == (20, 8, 10), "4230 : total 20, chat 8, moitié 10")
C.ok(T["4231_q3"] == (0, 6, 2), "4231 : accroissements de B 0, 6, 2")
C.ok(T["4232_q3"] == ([20, 10, 5, 5], 10), "4232 : 20, 10, 5, 5 ; bus et voiture 10")
C.ok(T["4236_q3"] == (264, 233, 264) and 313 - 184 == 129, "4236 : mardi 264, lundi 233, 129 pains de plus")
C.ok(T["4241_q2"] == ((10, 20), False), "4241 : hauteurs 10 et 20, 70 n'est pas le double de 60")
C.ok(T["4240_q3"] == (-1, 2) and sum(FIG.REMAIN) == 16, "4240 : il manque 1 BD ; 16 livres restants")
C.ok(T["4238_q3"] == (60, 20) and sum(FIG.CLIMATE_RAIN) == 140, "4238 : 60 mm, 20 mm manquent ; 140 mm")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
