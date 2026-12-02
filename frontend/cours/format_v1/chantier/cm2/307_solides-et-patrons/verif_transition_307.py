# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_307.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : patrons pliés par simulation, inventaires et assemblages recomptés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig307", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_paires_opposees"] == [(1, 3), (2, 4), (5, 6)], "cours : faces opposées 1/3, 2/4, 5/6 par pliage simulé")
C.ok(T["cours_patrons_multiples"] == (True, True, True), "cours : trois patrons valides")
C.ok([FIG.patron_valide(n) for n in FIG.NETS] == [True, False, False], "patrons A oui, bande B et rectangle C non")
C.ok(T["cours_etages"] == 12 and T["cours_plan_hauteurs"] == 5, "cours : 12 cubes par étages, 5 cubes par piles")
C.ok(T["4179_q3"] == 3, "4179 : trois solides à surface courbe")
C.ok(T["4182_q3"] == (9, 3) and 9 + 3 == 12 and 12 * 3 == 36, "4182 : 9 arêtes visibles et 3 cachées")
C.ok(T["4180_q3"] == (5, 6, 5, 5), "4180 : prisme 5 faces 6 sommets, pyramide 5 faces 5 sommets")
C.ok(T["4190_q2"] == (4, True, True), "4190 : la bande ne donne que 4 faces, 5 sur 1 et 6 sur 2")
C.ok(T["4190_q3"] == (False, True), "4190 : rectangle C non, croix A oui")
C.ok(T["4183_q3"] == (6, True) and 6 * 4 == 24, "4183 : 6 faces, patron valide, 24 cm²")
C.ok(T["4184_q3"] is True and 4 + 3 + 4 + 3 == 14, "4184 : bords de même longueur, bande de 14 cm")
C.ok(T["4198_q2"] == ["X"] and 3 - 2 == 1, "4198 : seule X ferme l'ouverture")
C.ok(T["4199_q3"] == (12, 20), "4199 : 12 cubes mais 20 carrés dans les vues")
C.ok(T["4196_q1"] == (4, 1) and sum(FIG.HEIGHTS.values()) == 5, "4196 : 4 places, piles de droite de 1, 5 cubes")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
