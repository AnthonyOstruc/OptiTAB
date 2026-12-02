# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_273.py : structure (module commun) et figures
# ajoutées. Chaque arc mesuré des nouvelles figures est déjà recalculé à partir des points dessinés par
# verif_273_origine.py (DONNEES) ; on vérifie ici que les nouvelles figures y figurent bien, avec les bonnes mesures.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig273", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
D = FIG.DONNEES
C = Controle(ICI)
C.structure(nb=10)


def mesures(nom):
    return sorted(v for (_, _, _, v) in D[nom]["angles"])


ATTENDU = {
    "tr2959_q2": [34, 56], "tr2959_q3": [34, 146], "tr2959_q4": [18, 72, 72, 108],
    "tr2957_q1": [38, 38], "tr2957_q2": [38, 142],
    "tr2962_q1": [62, 118], "tr2962_q3": [62, 62], "tr2962_q4": [118, 118],
    "tr2974_q2": [68, 112], "tr2965_q3": [56, 124], "tr2965_q4": [34, 56],
    "tr2971_q1": [48, 48], "tr2971_q2": [67, 67], "tr2972_q4": [73], "tr2972_q5": [73, 107],
    "cours_types": [50, 130, 180], "cours_compl_suppl": [28, 28, 62, 152], "cours_pas_paralleles": [75, 78],
}
for nom, att in ATTENDU.items():
    C.ok(nom in D and mesures(nom) == att, "%s : arcs %s" % (nom, mesures(nom) if nom in D else "absents"))
C.ok(34 + 56 == 90 and 34 + 146 == 180 and 72 + 18 == 90 and 72 + 108 == 180, "2959 calculs")
C.ok(180 - 38 == 142 and 38 + 142 + 38 + 142 == 360 and 360 // 4 == 90, "2957 calculs")
C.ok(180 - 118 == 62 and 180 - 112 == 68 and 180 - 56 == 124 and 90 - 56 == 34, "2962, 2974, 2965 calculs")
C.ok(180 - 48 - 67 == 65 and 42 + 31 == 73 and 180 - 73 == 107 and 90 - 42 == 48, "2971, 2972 calculs")
C.ok(D["cours_pas_paralleles"]["secantes"] and D["tr2962_q3"]["paralleles"], "parallèles et sécantes déclarées")
C.fin()
