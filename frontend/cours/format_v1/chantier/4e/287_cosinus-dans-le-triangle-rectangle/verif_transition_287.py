# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_287.py : structure (module commun) et valeurs
# des figures (TR de figures_transition.py) et des textes ajoutés, recalculées ici indépendamment.
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig287", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
TR = FIG.TR
C = Controle(ICI)
C.structure(nb=10, retires=[3651, 3655, 3656, 3658, 3659, 3660, 3661, 3665, 3666, 3667, 3670])
deg = math.radians


def proche(a, b, e=1e-9):
    return abs(a - b) < e


C.ok(round(10 * math.cos(deg(35)), 1) == 8.2 and proche(TR["3652_AB"], 10 * math.cos(deg(35))), "3652 AB ≈ 8,2")
C.ok(round(6 / math.cos(deg(52)), 1) == 9.7 and TR["3653_BC"] > 6, "3653 BC ≈ 9,7 > 6")
C.ok(f"{math.degrees(math.acos(4 / 7)):.8f}" == "55.15009542" and round(TR["3654_B"]) == 55, "3654 écran 55,15009542")
C.ok(round(math.degrees(math.acos(4 / 7)), 0) == 55 and round(math.sqrt(33), 2) == 5.74, "3654 angles et AC")
C.ok(math.cos(deg(35)) > math.cos(deg(55)) and math.sqrt(33) / 7 > 4 / 7, "3654 Q7 cos 35 > cos 55")
C.ok(round(math.acos(4 / 7), 2) == 0.96, "3654 mode radians ≈ 0,96")
C.ok(round(TR["3657_ang2"]) == 66, "3657 pied à 2 m : 66°")
C.ok(TR["3657_d75"] == 1.30 and TR["3657_d65"] == 2.11, "3657 zone sûre 1,30 – 2,11 m")
C.ok(math.degrees(math.acos(1.30 / 5)) <= 75 and math.degrees(math.acos(2.11 / 5)) >= 65, "3657 zone sûre : angles dans l'intervalle")
C.ok(math.degrees(math.acos(1.29 / 5)) > 75, "3657 à 1,29 m l'angle dépasse 75°")
C.ok(f"{TR['3662_deg']:.7f}" == "67.3801351" and f"{TR['3662_rad']:.7f}" == "1.1760052", "3662 écrans DEG et RAD")
C.ok(round(math.degrees(math.acos(.4)), 1) == 66.4, "3662 arrondi trop tôt : 66,4°")
C.ok(round(TR["3664_ang2"], 1) == 20.5, "3664 second câble ≈ 20,5°")
C.ok(round(math.degrees(math.acos(.9 / 1.2)), 1) == 41.4 and proche(TR["3668_ang"], math.degrees(math.acos(.75))), "3668 41,4°")
C.ok(round(TR["3669_AH"], 2) == 3.82 and round(3.82 + 2, 2) == 5.82 < 7, "3669 emplacement")
C.ok(9 / math.cos(deg(28)) > 9 and round(6 * math.cos(deg(52)), 1) == 3.7, "erreurs fréquentes 3663 et 3653")
C.dans(r"7. $\cos 35^\circ > \cos 55^\circ$", "3654 solution 7")
C.fin()
