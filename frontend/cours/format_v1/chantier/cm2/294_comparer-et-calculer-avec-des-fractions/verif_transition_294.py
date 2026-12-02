# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_294.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig294", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

ATTENDU = {
    "cours_regrouper": [Fr(2, 3), Fr(2, 3)],
    "cours_demi": [Fr(3, 8), Fr(4, 7)],
    "cours_meme_den": [Fr(5, 12), Fr(7, 12)],
    "cours_dixiemes": [Fr(2, 10), Fr(3, 10), Fr(2, 10) + Fr(3, 10)],
    "cours_retirer": [Fr(9, 10), Fr(2, 5), Fr(9, 10) - Fr(2, 5)],
    "tr3909_q3_corrige": [Fr(3, 4), 2 * Fr(3, 4)],
    "tr3906_q2_corrige": [Fr(5, 8), Fr(3, 8), Fr(5, 8) - Fr(3, 8)],
    "tr3907_q2_corrige": [Fr(7, 6), Fr(7, 12)],
    "tr3910_q3_corrige": [Fr(5, 6), Fr(7, 9)],
    "tr3912_q1_corrige": [Fr(3, 8), Fr(2, 8), Fr(5, 8)],
    "tr3912_q2_corrige": [Fr(11, 8), Fr(7, 8), Fr(11, 8) - Fr(7, 8)],
    "tr3919_q2_corrige": [Fr(5, 6), Fr(1, 12), Fr(5, 6) - Fr(1, 12)],
    "tr3921_q2_corrige": [Fr(5, 8), Fr(1, 2), Fr(5, 8) - Fr(1, 2)],
    "tr3922_q2_corrige": [Fr(11, 12), 1 - Fr(11, 12)],
    "tr3924_q3_corrige": [Fr(3, 5), 1 - Fr(3, 5)],
    "tr3926_q1_corrige": [Fr(3, 8), Fr(1, 2), Fr(3, 8) + Fr(1, 2)],
    "tr3926_q3_corrige": [Fr(7, 8), Fr(11, 12)],
}
for k, v in ATTENDU.items():
    C.ok(T[k] == v, f"{k} : quantités dessinées exactes")
    unites, lignes = FIG.TRANS[k]
    C.ok(all(0 <= n <= unites * d for n, d, _ in lignes), f"{k} : chaque quantité tient dans la fenêtre")
C.ok(Fr(3, 8) < Fr(1, 2) < Fr(4, 7) and Fr(7, 12) < 1 < Fr(7, 6) and Fr(7, 9) < Fr(5, 6) and Fr(7, 8) < Fr(11, 12),
     "comparaisons montrées par les figures")
C.ok(T["cours_temps"] == (Fr(3, 4), 45), "cours : 1/4 h + 1/2 h = 3/4 h = 45 min")
C.ok(T["3910_enonce"] == [20, 60, 18] and "otGreenDark" not in FIG.FIGURES["tr3910_enonce"], "énoncé 3910 : partages communs, sans réponse")
C.fin()
