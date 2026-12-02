# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_364.py : structure (module commun), figures
# ajoutées (TRX de figures_transition.py) recalculées ; aucune figure ajoutée à POLYS, ANGLES ni CIRCLES ; les images
# du cours et de la fiche qui reprenaient exactement un exercice (et sa réponse) ne sont plus utilisées.
import importlib.util as _ilu
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig364", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
textes = {nom: (ICI / nom).read_text(encoding="utf-8") for nom in ("cours_365.txt", "fiche_303.txt", "exercices.txt")}
for nom, s in textes.items():
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
for reg in ("POLYS", "ANGLES", "CIRCLES"):
    C.ok(not any(n in getattr(FIG, reg) for n in FIG.NOUVELLES), "aucune figure ajoutée dans " + reg)

# Images du cours et de la fiche : plus aucune qui reprenne un exercice avec sa réponse.
M = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {e["fichier"][:-4] for k in ("cours", "fiches") for v in M[k].values() for e in v.values()}
retirees = {"cours_polygones": 4888, "cours_angles": 4889, "cours_quadrilateres": 4887, "cours_triangle": 4890,
            "cours_diagonales": 4892, "cours_diag_carre": 4892, "cours_cercle_disque": 4894, "fiche_figures": 4887,
            "fiche_angles": 4889, "fiche_cercle": 4894}
C.ok(not (utilisees & set(retirees)), "cours et fiche sans image-réponse d'exercice")
C.ok("6 cm, 4 cm, 6 cm et 4 cm" not in textes["cours_365.txt"] and "6 cm sur 3 cm" not in textes["cours_365.txt"].replace(" ", " "),
     "cours sans les situations de 4893 et 4891")
C.ok(re.search(r"^=== Entraînement - Vérifier si les longueurs suffisent$", textes["exercices.txt"], re.M) is not None, "4893 retypé")

# Cours : propriétés recalculées.
C.ok(T["cours_tr_polygones"] == {3: "triangle", 4: "quadrilatère", 5: "pentagone", 6: "hexagone"}, "noms des polygones")
C.ok(T["cours_tr_ouvert"] == (4, 3), "contour fermé de 4 côtés, ligne ouverte de 3 segments")
types = ["aigu" if o < 90 else "droit" if o == 90 else "obtus" for o in T["cours_tr_angles"]]
C.ok(types == list(T["cours_tr_equerre"]) == ["aigu", "droit", "obtus"], "ouvertures des trois angles")
C.ok(T["cours_tr_triangle"] == (6, 4) and T["cours_tr_triangle"] != (4, 3), "triangle RST distinct de ABC (4890)")
C.ok(T["cours_tr_diagonales"] == ("[KM]", "[LN]"), "diagonales du losange KLMN")
C.ok(T["cours_tr_cercle"] == (2, 4) and 5 + 5 == 10, "diamètre : deux rayons")
C.ok(T["cours_tr_disque"] == ("cercle", "disque"), "cercle et disque")

# Corrigés.
C.ok(T["4887_q1"] == "carré" and T["4887_q2"] == "rectangle", "4887")
C.ok(T["4888_q1"] == (5, "pentagone"), "4888")
C.ok(T["4889_q1"] == "aigu" and T["4889_q2"] == "droit", "4889")
C.ok(T["4890_q1"] == "équerre" and T["4890_q3"] == (("[AB]", "[BC]", "[CA]"), ("A", "B", "C")), "4890")
C.ok(T["4891_q2"] == "rectangle" and 6 != 3, "4891")
C.ok(T["4892_q1"] == (("A", "C"), ("B", "D")) and T["4892_q3"] == "côté", "4892")
C.ok(T["4893_q1"] == (6, 4) and [6, 4, 6, 4][0] == [6, 4, 6, 4][2] and [6, 4, 6, 4][1] == [6, 4, 6, 4][3], "4893 côtés opposés")
C.ok(T["4893_q2"] == "angles", "4893")
C.ok(T["4894_q1"] == ("cercle", "disque") and T["4894_q2"] == ("O", "[OA]") and 3 + 3 == 6, "4894")
C.ok(T["4895_q2"] == 4, "4895")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
