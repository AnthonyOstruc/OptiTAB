# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_277.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py : longueurs mesurées sur les solides dessinés, volumes et aires recalculés,
# faces opposées du patron vérifiées sur les cases). verif_277_origine.py contrôle déjà les figures d'origine.
import importlib.util as _ilu
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig277", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_unites"] == (1000, 1000000), "cours : 1 dm³ = 1 000 cm³, 1 m³ = 1 000 000 cm³")
C.ok(T["cours_deux_hauteurs"] == (14.0, 140.0, 10.0), "cours : B = 14, V = 140, hauteur du prisme dessinée 10")
C.ok(T["3050_q7"] == (3.0, 3.0, 3.0) and FIG.PR3050[1] == 3.0, "3050 : AD = BE = CF = hauteur du prisme")
C.ok(T["3054_q4"] == (True, 12), "3054 : vue de face inchangée, 12 cubes")
C.ok(T["3047_q4"] == [(1, 3), (2, 4), (5, 6)] and all(T["3047_q4_sep"]), "3047 : faces opposées séparées par un carré")
C.ok(T["3045_q1"] == (3000, 4.5, 2500.0, 0.75), "3045 : quatre conversions de volumes")
C.ok(T["3045_q5"] == sorted(T["3045_q5"]) == [380, 400, 420, 500], "3045 : quantités en mL rangées")
C.ok(T["3055_q5"] == (15.0, 7.0, 105), "3055 : base 15 cm², hauteur dessinée 7, volume 105")
C.ok(T["3051_q2"] == (4.0, 16, 80, 251.3), "3051 : r = 4, B = 16π, V = 80π ≈ 251,3")
C.ok(T["3051_q4"] == ["3", "2", "1"], "3051 : ordre 3, 2, 1")
C.ok(T["3051_q5"] == (45, 80, 45.0), "3051 : moitié du cylindre 1 = 45π, cylindre 2 = 80π")
C.ok(T["3061_q4"] == (24.0, 25.0, 25.0), "3061 : B = 24, longueur dessinée 25 = 600 ÷ 24")
C.ok(T["3061_q5"] == (150, 200, 250, 24.0, 648), "3061 : carton 648 cm²")
C.ok(T["3052_q2"][0] == T["3052_q2"][1] and T["3052_q2"][2] == 31.4, "3052 : étiquette dessinée de longueur 10π")
C.ok(T["3052_q5"] == (864, 14), "3052 : 864 mL, 14 mL vides")
C.ok(T["3059_q4"] == (0.87, 30.9, True), "3059 : l'eau monte de 0,87 cm, à 30,9 cm")
C.ok(T["3041_q2"][0] == 15.7 and T["3041_q2"][1] == 16 and abs(T["3041_q2"][2] - 5 * math.pi) < 1e-5,
     "3041 : rectangle de B dessiné sur 5π, bande de A de 16 cm")
C.fin()
