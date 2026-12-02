# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_286.py : structure (module commun) et valeurs
# des figures et du texte ajoutés. Les configurations emboîtées des nouvelles figures (CONTROLES de figures.py) sont
# déjà vérifiées par verif_286_origine.py ; on contrôle ici que leurs rapports sont ceux du texte.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig286", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
C = Controle(ICI)
C.structure(nb=10, retires=[3630, 3632, 3634, 3635, 3637, 3638, 3639, 3642, 3643, 3646, 3649])

# rapports dessinés = rapports du texte
for nom, r in (("tr3629_q5", .45), ("tr3631_q3", F(3, 5)), ("tr3633_q6", F(4, 10)), ("tr3641_q2", F(3, 5)),
               ("tr3644_q1", F(3, 75, ) * 10), ("tr3644_q5", F(45, 75)), ("tr3647_q4", F(8, 20)), ("tr3647_q6", F(5, 20))):
    C.ok(nom in FIG.CONTROLES and abs(FIG.CONTROLES[nom][5]["r"] - float(r)) < 1e-9, nom + " : rapport dessiné")
# 3631 (3 ; 5 ; 10 ; 8) et la question 7 ajoutée
C.ok(F(3 * 10, 5) == 6 and 10 - 6 == 4 and F(3 * 8, 5) == F(24, 5), "3631 AN, NC, MN")
C.ok(F(5, 3) * 6 == 10 and F(5, 3) * F(24, 5) == 8, "3631 agrandissement 5/3")
C.dans(r"7. Par $\dfrac{5}{3}$", "3631 solution 7")
C.dans(r"$AN \times \dfrac{5}{3} = 6 \times \dfrac{5}{3} = 10 = AC$", "3631 contrôle")
# 3633, 3640, 3641
C.ok(4 + 6 == 10, "3633 AB")
C.ok(F(2, 6) == F(3, 9) == F(1, 3) and 9 * 2 == 3 * 2 + 12, "3640 x = 2")
C.ok(F(5 * F(15, 2), 3) == F(25, 2) > F(15, 2) and F(3 * F(15, 2), 5) == F(9, 2) and F(15, 2) - F(9, 2) == 3, "3641 Sami")
# 3636 : Pythagore dans SBM
C.ok(2 ** 2 + F(3, 2) ** 2 == F(25, 4) and F(5, 2) ** 2 == F(25, 4), "3636 SM = 2,5")
# 3644 : échelle et nouvelle clôture
C.ok([x * 10 for x in (F(15, 2), 9, 6)] == [75, 90, 60] and F(75 * 36, 60) == 45 and F(4500, 1000) == F(9, 2), "3644")
# 3645 : trajets
C.ok(48 + 52 == 100 and 100 - 60 == 40, "3645 trajets")
# 3647 : chaîne réglée
C.ok(F(8, 10) * F(16, 10) / 2 == F(64, 100) and F(5, 10) * F(15, 10) / 2 == F(375, 1000), "3647 chaînes")
# 3648 : pentes
C.ok(F(6, 10) / 12 == F(5, 100) and F(8, 10) / F(5, 100) == 16, "3648 pentes")
# cours
C.ok(F(5, 2) + F(3, 2) == 4, "cours : morceaux")
C.fin()
