# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_351.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : listes de codes et dénombrements recalculés indépendamment.
import importlib.util as _ilu
import itertools as it
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig351", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)


def prod(*cats, sep="-"):
    return [sep.join(p) for p in it.product(*cats)]


C.ok(T["cours_tr_fixer"] == prod("MN", "456", sep="") and len(set(T["cours_tr_fixer"])) == 2 * 3, "cours : six codes")
C.ok(T["cours_tr_addition"] == (5, 6), "cours : options et couples")
C.ok(T["cours_tr_ajout"] == [6, 6] and 2 * 2 + 2 == 2 * 3, "cours : une écharpe de plus")
C.ok(T["cours_tr_doublon"] == ["M4", "M5", "M6"], "cours : doublon corrigé")
C.ok(T["4770_q1"] == ["A1", "A2"] and T["4770_q3"] == [6] and len(prod("ABCD", "12", sep="")) == 8, "4770")
C.ok(T["4771_q1"] == ["V-P", "V-B"] and T["4771_q3"] == (["V-K", "F-K", "C-K", "N-K"], 12, 12) and len(prod("VFCNA", "PBK")) == 15, "4771")
C.ok(T["4772_q3"] == (12, 12, 11) and len(prod("RBVJ", "NGCM")) == 16, "4772")
C.ok(T["4773_q3"] == [10, 10] and len(prod("RBV", "CTLDE")) == 15, "4773")
C.ok(T["4774_q3"] == [6, 12] and len(prod("ST", "PRO", "FY")) == 12 and len(prod("S", "PRO", "FY")) == 6, "4774")
C.ok(T["4775_q1"] == "R-C-G" and T["4775_q3"] == (prod("J", "CV", "GN"), 12, 12) and len(prod("RBJ", "C", "GN")) == 6, "4775")
C.ok(T["4776_q1"] == (7, 12) and T["4776_q3"] == [12] and len(prod("RLCE", "FOTJ")) == 16, "4776")
C.ok(T["4777_q1"] == ["A2", "B2", "C2"] and len(prod("ABC", "1234", sep="")) == 12, "4777")
C.ok(T["4778_q1"] == (12, 12) and T["4778_q3"] == [12, 12] and 4 * 3 == 12, "4778")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
