# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_134.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : valeurs recalculées en fractions exactes).
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig134", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
FG = FIG.FIGURES
C = Controle(ICI)
C.structure(nb=10)


def D(s):
    return F(s.replace(",", "."))


C.ok(T["cours_cinema"] == (36, 108) and T["cours_marcheur"] == [0, D("2,5"), 5, D("7,5"), 10, D("12,5")]
     and T["cours_echelle_sens"] == (120, D("2,5")), "cours : 108 € ; 12,5 km ; 120 m et 2,5 cm")
C.ok(all("otGreenDark" not in FG[n] for n in FG if n.startswith("cours_") and n != "cours_parc" or n.endswith("_enonce")),
     "aucun vert (réponse) dans les figures du cours et des énoncés")
C.ok(T["3357_q1"] == [D("3,20"), D("6,40"), D("12,80")] and T["3357_q2"] == (6, 8, 12) and T["3357_q3"] == (2, D("1,28")),
     "3357 : tomates, taxi, taille")
C.ok(T["3359_q4"] == (9, 10) and T["3359_q5"] == (D("5,60"), D("5,40")), "3359 : 9 € = 10 croissants ; 5,40 € et non 5,60 €")
C.ok(T["3362_q1"] == D("2,70") and T["3362_q4"] == (D("29,70"), D("0,30"), D("32,40")), "3362 : 2,70 € ; 11 classeurs, reste 0,30 €")
C.ok(T["3363_q3"] == (D("19,60"), D("19,60")) and T["3363_q5"] == (5, 10), "3363 : 19,60 € de deux façons ; 10 kg")
C.ok(T["3356_q4"] == (15, 5), "3356 : 15 g par personne, 5 personnes")
C.ok(T["3364_q4"] == 7 and T["3364_q5"] == 50000, "3364 : 7 cm ; 50 000 cm")
C.ok(T["3366_q1"] == 2 and T["3366_q5"] == 60, "3366 : 2 m ; 60 m de grillage")
C.ok(T["3376_q1"] == (D("2,60"), D("2,40"), D("2,50")) and T["3376_q3"] == (D("5,20"), D("4,80")), "3376 : prix au kilo ; 5,20 € ≠ 4,80 €")
C.ok(T["3369_q4"] == (75, [0, 4, 8, 12, 16, 20]) and T["3369_q5"] == (28, 45, True) and T["3369_q6"] is True,
     "3369 : 75 min ; 11 h 25 ; 11 h 45")
C.ok(T["3375_q1"] == [48, 36, 720, 9] and T["3375_q2"] == (D("16,20"), D("1,08"), D("17,28"))
     and T["3375_q4"] == (D("18,04"), D("13,04")), "3375 : quantités ; 17,28 € ; 18,04 € et non 13,04 €")
C.ok(T["3357_enonce"] == 3 and T["3359_enonce"] == 4 and T["3362_enonce"] == 5 and T["3363_enonce"] == 7
     and T["3369_enonce"] == 4, "énoncés 3357, 3359, 3362, 3363, 3369")
C.fin()
