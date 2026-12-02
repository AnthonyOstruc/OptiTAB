# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01-02/12), lancés par verif_345.py : structure (module commun) et
# figures ajoutées (TRX de figures_transition.py) : lignes intermédiaires et produits recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig345", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)

C.ok(T["cours_tr_36_14"] == (144, 360, 504) and T["cours_tr_213_12"] == (426, 2130, 2556), "cours : produits posés")
C.ok(T["cours_tr_x30"] == (645, 6450) and T["cours_tr_encadre"] == (360, 504, 720), "cours : × 30 et encadrement")
C.ok(T["4716_q2"] == (46, 230) and 46 + 230 == 23 * 12, "4716")
C.ok(T["4717_q2"] == (92, 920) and 138 + 920 == 46 * 23, "4717")
C.ok(T["4719_q1"] == (1540, 6160) and T["4719_q3"] == (40, 4), "4719")
C.ok(T["4721_q1"] == 0, "4721")
C.ok(T["4724_q1"] == (34, 340) and 68 + 340 == 34 * 12, "4724")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
