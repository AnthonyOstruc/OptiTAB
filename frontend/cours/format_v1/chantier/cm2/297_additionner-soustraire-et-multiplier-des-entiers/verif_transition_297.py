# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_297.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici indépendamment.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig297", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_zeros"] == (3764, 5000) and 3764 + 1236 == 5000, "cours : 5 000 − 1 236 = 3 764, échanges qui gardent 5 000")
C.ok(T["cours_parentheses"] == (100, 68), "cours : 5 × (12 + 8) = 100 ; 5 × 12 + 8 = 68")
C.ok(T["cours_fois10"] == [34, 340, 3400, 34000], "cours : 34 multiplié par 10, 100, 1 000")
C.ok(T["cours_fois5"] == (480, 240, 240) and 48 * 5 == 240, "cours : 48 × 5 = 240")
C.ok(T["3979_enonce"] == 457 and T["3988_enonce"] == (10, 18, 6, 12, 54), "énoncés")
C.ok(T["3969_q1"] == 46400, "3969 : estimation 46 400")
C.ok(T["3970_q3"] == 70200, "3970 : 67 740 + 2 460 = 70 200")
C.ok(T["3971_q3"] == (10400, 182, 10582, 10582), "3971 : 407 × 26 par 400 + 7")
C.ok(T["3979_q3"] == (200, 100, 300), "3979 : regroupements")
C.ok(T["3978_q1"] == (100, 3700, 3700), "3978 : 4 × 37 × 25 = 3 700")
C.ok(T["3980_q1"] == (22, 132), "3980 : A = 132")
C.ok(T["3984_q3"] == (256, 256), "3984 : 256 photos de plus")
C.ok(T["3988_q2"] == [(a, (54 - 10 * a) // 6) for a in range(6) if (54 - 10 * a) % 6 == 0] == [(0, 9), (3, 4)], "3988 : deux commandes")
C.ok(T["3988_q3"] == [9 * 12, 3 * 18 + 4 * 12] == [108, 102], "3988 : 108 € et 102 €")
C.ok(T["3989_q1"] == (72, 78, 2), "3989 : 72 élèves, 78 personnes, 2 places")
C.ok(sorted(FIG.ADDITIONS) == ["affiches", "cours", "q3969", "q3970"] and sorted(FIG.SOUSTRACTIONS) == ["cours", "etiquettes"],
     "dictionnaires du chapitre inchangés")
for k in ("tr3979_enonce", "tr3988_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
