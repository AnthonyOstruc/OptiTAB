# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_335.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : rangs décisifs, pas, encadrements et intercalations recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig335", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)


def rang(a, b):
    sa, sb = str(a).zfill(4), str(b).zfill(4)
    return next(i for i in range(4) if sa[i] != sb[i])


C.ok(T["cours_tr_rang"] == (2, True) and rang(5182, 5128) == 2, "cours : dizaines décident")
C.ok(T["cours_tr_chiffres"] == (5, 4) and T["cours_tr_ordre"] == [4999, 5182, 5218], "cours : chiffres et ordre")
C.ok(T["cours_tr_intervalles"] == (6, 5, 10) and T["cours_tr_placer"] == 3, "cours : intervalles et placement")
C.ok(T["4626_q2"] == (5, 3800) and T["4626_q3"] == (3400, 3500) and 3400 < 3450 < 3500, "4626")
C.ok(T["4627_q2"] == (rang(4098, 4108), rang(7060, 7006)) == (1, 2) and T["4627_q3"] == 2, "4627")
C.ok(T["4628_q3"] == (6239, 6243) and 6239 < 6240 < 6243, "4628 : intercaler 6 240")
C.ok(T["4629_q2"] == ((3700, 3800), (3000, 4000)) and T["4629_q3"] == 3700, "4629")
C.ok(T["4630_q3"] == (5000, 5003), "4630")
C.ok(T["4631_q1"] == (10, 100) and T["4631_q2"] == (6500, 6400), "4631")
C.ok(T["4632_q3"] == ([2408], []), "4632 : bornes exclues")
C.ok(T["4633_q1"] == 7000 and T["4633_q3"] == (4, 4000), "4633")
C.ok(T["4634_q1"] == (1, 700, 80) and T["4634_q3"] == (True, 613) and 4700 - 4087 == 613, "4634")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
